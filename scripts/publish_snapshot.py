#!/usr/bin/env python3
"""Commit audited records and publish verified, immutable Release attachments."""
from __future__ import annotations
import argparse
import http.client
import json
import os
from pathlib import Path
import re
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from sync_papers import (ORIGIN, REPOSITORY, PublicClient, PublicDenied, audit, catalog_entry, digest,
                         eligible_version, file_record, identity, json_bytes, load_json, make_index,
                         scan_secret, validate_supplement, version_identity, write_json)

VERSION_PATH = re.compile(r'papers/([a-z0-9_]+)/([1-9][0-9]*)/v([1-9][0-9]*)/(?:README\.md|metadata\.json|paper\.md|review\.md|citation\.bib)')
SNAPSHOT_TAG = re.compile(r'snapshot-\d{8}T\d{12}Z(?:-\d{3,})?')


class RetryableGitHubError(RuntimeError):
    """A failed mutation may have succeeded. Reconcile before retrying."""


TRANSPORT_ERRORS = (OSError, http.client.HTTPException)  # Includes URLError and TimeoutError.
RETRYABLE = (RetryableGitHubError, *TRANSPORT_ERRORS)


class NoGitHubRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError('Authenticated GitHub redirects are not followed')


class GitHub:
    def __init__(self, token):
        if not token:
            raise ValueError('GitHub token missing')
        self.token = token
        self.last_mutation = 0.0
        self.opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoGitHubRedirect())

    def call(self, path, method='GET', data=None, raw=False, missing=False):
        origin = 'https://uploads.github.com' if raw else 'https://api.github.com'
        # Every authenticated URL is constructed from a fixed repository and fixed API origin.
        url = origin + '/repos/' + REPOSITORY + path
        headers = {'Authorization': 'Bearer ' + self.token, 'Accept': 'application/vnd.github+json',
                   'User-Agent': 'rStation-Public-Record', 'X-GitHub-Api-Version': '2022-11-28'}
        if data is not None:
            headers['Content-Type'] = ('application/json' if path.endswith('.json') else 'application/zip') if raw else 'application/json'
        payload = data if raw else (json_bytes(data) if data is not None else None)
        for attempt in range(8):
            if method != 'GET':
                time.sleep(max(0, 1.05 - (time.monotonic() - self.last_mutation)))
                self.last_mutation = time.monotonic()
            try:
                with self.opener.open(urllib.request.Request(url, data=payload, headers=headers, method=method), timeout=120) as response:
                    body = response.read()
                    return json.loads(body) if body else None
            except urllib.error.HTTPError as exc:
                if exc.code == 404 and missing:
                    return None
                # Only explicit rate-limit rejections are safe to replay for all methods.
                message = exc.read(8192).decode('utf-8', errors='replace').lower()
                limited = exc.code == 429 or (exc.code == 403 and (
                    exc.headers.get('x-ratelimit-remaining') == '0' or
                    'rate limit' in message or 'abuse detection' in message))
                if limited and attempt < 7:
                    delay = min(3600, 60 * 2 ** attempt)
                    retry = exc.headers.get('Retry-After', '')
                    reset = exc.headers.get('x-ratelimit-reset', '')
                    if retry.isdigit():
                        delay = max(delay, int(retry))
                    if exc.headers.get('x-ratelimit-remaining') == '0' and reset.isdigit():
                        delay = max(delay, float(reset) - time.time() + 1)
                    print(f'GitHub rate limit: waiting {delay:.0f} seconds before retrying.', flush=True)
                    time.sleep(delay)
                    continue
                error = f'GitHub {method} failed: HTTP {exc.code} (response withheld)'
                if exc.code not in (500, 502, 503, 504) and not (raw and method == 'POST' and exc.code == 422):
                    raise RuntimeError(error) from None
                if method != 'GET' or attempt == 7:
                    raise RetryableGitHubError(error) from None
            except TRANSPORT_ERRORS:
                if method != 'GET' or attempt == 7:
                    raise RetryableGitHubError(f'GitHub {method} transport failure') from None
            time.sleep(2 ** (attempt + 1))
        raise RuntimeError('GitHub retry exhausted')

    def releases(self):
        result = {}
        page = 1
        while True:
            rows = self.call(f'/releases?per_page=100&page={page}')
            for row in rows:
                result[row['tag_name']] = row
            if len(rows) < 100:
                return result
            page += 1

    def assets(self, release_id):
        result = {}
        page = 1
        while True:
            rows = self.call(f'/releases/{release_id}/assets?per_page=100&page={page}')
            for row in rows:
                result[row['name']] = row
            if len(rows) < 100:
                return result
            page += 1


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], text=True).strip()


def changes(root):
    tracked = git(root, 'diff', '--name-only', '--no-renames', 'HEAD', '--', 'papers', 'catalog.json', 'snapshots').splitlines()
    untracked = git(root, 'ls-files', '--others', '--exclude-standard', '--', 'papers', 'catalog.json', 'snapshots').splitlines()
    names = sorted(set(tracked + untracked))
    resolved_root = root.resolve()
    for name in names:
        path = root / name
        if (not path.is_file() or path.resolve() != resolved_root / name
                or path.suffix not in ('.md', '.json', '.bib')):
            raise ValueError('Invalid exported path')
    return names


def version_key(entry):
    pid, version = entry['paper_id'], entry['version']
    name, number = version_identity(pid, version)
    for record in entry['files']:
        path = VERSION_PATH.fullmatch(record['path'])
        if path is None or path.groups() != (name, str(number), str(version)):
            raise ValueError('Snapshot file does not belong to its version')
    asset = entry.get('supplement')
    if asset:
        fingerprint = asset['sha256']
        if (not re.fullmatch(r'[a-f0-9]{64}', fingerprint)
                or asset['name'] != f'{pid}_v{version}_{fingerprint[:16]}.zip'
                or asset['source_url'] != f'{ORIGIN}/api/v1/papers/{pid}/versions/{version}/supplement'):
            raise ValueError('Snapshot supplement does not belong to its version')
    return pid, version


def restore_record(root, name, historical):
    path = root / name
    if name in historical:
        path.write_bytes(subprocess.check_output(['git', '-C', str(root), 'show', 'HEAD:' + name]))
    else:
        path.unlink()


def refresh_collection(root, paths, client, denied):
    """Reconcile pending generated files with current access and the public Git baseline."""
    historical = set(git(root, 'ls-tree', '-r', '--name-only', 'HEAD', '--',
                         'papers', 'catalog.json', 'snapshots').splitlines())
    checked = {}

    def current(key):
        if key not in checked:
            checked[key] = None if key in denied else eligible_version(client, *key)
        return checked[key]

    pending = {}
    indexes = []
    discard = []
    for name in paths:
        version_path = VERSION_PATH.fullmatch(name)
        if version_path:
            problem, number, version = version_path.groups()
            if current((f'{problem}_{number}', int(version))) is None:
                discard.append(name)
        elif name.startswith('snapshots/') and SNAPSHOT_TAG.fullmatch(Path(name).stem):
            if name in historical:
                raise ValueError('Previously recorded snapshot changed')
            manifest = load_json(root / name)
            versions = [v for v in manifest['new_versions'] if current(version_key(v)) is not None]
            if len(versions) != len(manifest['new_versions']):
                manifest['new_versions'] = versions
                manifest.pop('papers_seen_this_run', None)
                if not versions:
                    manifest = None
            pending[name] = manifest
        elif re.fullmatch(r'papers/(?:[a-z0-9_]+/)?README\.md', name):
            indexes.append(name)
        elif name != 'catalog.json':
            raise ValueError('Unexpected changed export path')

    before = json.loads(git(root, 'show', 'HEAD:catalog.json')) if 'catalog.json' in historical else {}
    after = load_json(root / 'catalog.json', {})
    catalog = before.copy()
    for pid, row in after.items():
        prior = before.get(pid, {})
        if row == prior:
            continue
        identity(row)
        if row['paper_id'] != pid:
            raise ValueError('Catalog identity mismatch')
        recorded = set(prior.get('recorded_versions', []))
        recorded.update(v for v in row['recorded_versions'] if v not in recorded and current((pid, v)) is not None)
        for version in sorted(recorded, reverse=True):
            meta = current((pid, version))
            if meta is not None:
                catalog[pid] = catalog_entry(meta, recorded)
                break

    for name in discard:
        restore_record(root, name, historical)
    if 'catalog.json' in paths:
        if catalog == before:
            restore_record(root, 'catalog.json', historical)
        else:
            write_json(root / 'catalog.json', catalog)
    if indexes or catalog != before:
        for name in indexes:
            restore_record(root, name, historical)
        if catalog != before:
            make_index(root, catalog)

    # A rejected batch must not leave a gap or stale digest in the snapshot chain.
    previous = None
    for name in sorted(pending.keys() | {n for n in historical if n.startswith('snapshots/')}):
        path = root / name
        if name in pending:
            manifest = pending[name]
            if manifest is None or (not manifest['new_versions'] and catalog == before):
                path.unlink()
                continue
            manifest.update(catalog=file_record(root, root / 'catalog.json'), previous_snapshot=previous,
                            papers_recorded_total=len(catalog),
                            versions_recorded_total=sum(len(row['recorded_versions']) for row in catalog.values()))
            write_json(path, manifest)
        previous = file_record(root, path)
    return {key for key, meta in checked.items() if meta is not None}


def check_main(api, sha):
    if api.call('/git/ref/heads/main')['object']['sha'] != sha:
        raise ValueError('Remote main changed; fetch it and rerun before publishing')


def upload_tree(api, root, paths, tree_sha):
    batch, size = [], 0
    for name in paths:
        # Preserve exact UTF-8 bytes, including research files with mixed line endings.
        entry = {'path': name, 'mode': '100644', 'type': 'blob',
                 'content': (root / name).read_bytes().decode('utf-8')}
        size += len(json_bytes(entry))
        batch.append(entry)
        if size >= 1024 * 1024:
            tree_sha = api.call('/git/trees', 'POST', {'base_tree': tree_sha, 'tree': batch})['sha']
            batch, size = [], 0
    if batch:
        tree_sha = api.call('/git/trees', 'POST', {'base_tree': tree_sha, 'tree': batch})['sha']
    return tree_sha


def commit_records(api, root, client):
    parent = git(root, 'rev-parse', 'HEAD')
    check_main(api, parent)
    denied = set()
    while paths := changes(root):
        admitted = refresh_collection(root, paths, client, denied)
        audit(root)
        paths = changes(root)
        if not paths:
            return parent
        tree_sha = api.call('/git/commits/' + parent)['tree']['sha']
        narrowed = {key for key in sorted(admitted) if eligible_version(client, *key) is None}
        if not narrowed:
            tree_sha = upload_tree(api, root, paths, tree_sha)
            narrowed = {key for key in sorted(admitted) if eligible_version(client, *key) is None}
        if not narrowed:
            break
        denied.update(narrowed)
    else:
        audit(root)
        return parent
    commit = api.call('/git/commits', 'POST', {'message': 'Record publicly available rStation publications', 'tree': tree_sha, 'parents': [parent]})
    api.call('/git/refs/heads/main', 'PATCH', {'sha': commit['sha'], 'force': False})
    print('Recorded publication files in commit ' + commit['sha'], flush=True)
    return commit['sha']


def existing_asset_matches(existing, name, expected):
    if name not in existing:
        return False
    item = existing[name]
    if not item.get('state'):
        raise ValueError('Missing attachment state; operator review required')
    if item['state'] != 'uploaded':
        return False
    if item.get('size') != expected['bytes'] or item.get('digest') != 'sha256:' + expected['sha256']:
        raise ValueError('Existing attachment does not match snapshot; operator review required')
    return True


def ensure_asset(api, release, existing, name, body, expected):
    if digest(body) != expected['sha256'] or len(body) != expected['bytes']:
        raise ValueError('Local attachment hash mismatch')
    if existing_asset_matches(existing, name, expected):
        return
    if release.get('draft') is not True:
        raise ValueError('Refusing to upload to a published release')
    for attempt in range(4):
        if name in existing:  # Only an incomplete draft upload can reach this point.
            remove_draft_asset(api, existing, name)
        try:
            item = api.call(f'/releases/{release["id"]}/assets?name={urllib.parse.quote(name)}', 'POST', body, raw=True)
            break
        except RETRYABLE:
            refreshed = api.assets(release['id'])
            existing.clear()
            existing.update(refreshed)
            if existing_asset_matches(existing, name, expected):
                return
            if attempt == 3:
                raise
            time.sleep(2 ** (attempt + 1))
    if item.get('state') != 'uploaded' or item.get('size') != len(body) or item.get('digest') != 'sha256:' + digest(body):
        raise ValueError('Uploaded attachment verification failed')
    existing[name] = item


def release_details(manifest, sha, filtered):
    tag = manifest['snapshot']
    count = f'{len(manifest["new_versions"])} newly recorded accepted versions'
    if filtered:
        links = f'[Snapshot manifest](https://github.com/{REPOSITORY}/releases/download/{tag}/{tag}.json)'
    else:
        count += f'; {manifest["papers_recorded_total"]} papers and {manifest["versions_recorded_total"]} versions preserved in total'
        links = (f'[Snapshot manifest](https://github.com/{REPOSITORY}/blob/{sha}/snapshots/{tag}.json)'
                 f' · [Browse papers](https://github.com/{REPOSITORY}/tree/{sha}/papers)')
    return {'name': 'Publication record · ' + manifest['observed_at'],
            'body': f'Public papers mirrored from https://rstation.ai.\n\n{count}.\n\n'
                    'Publication dates are reported by rStation. This release records the time of this independent snapshot, including any historical backfill.\n\n'
                    f'{links}\n\nSupplements are preserved as received and have not been executed by this archive.'}


def remove_draft_asset(api, existing, name):
    api.call(f'/releases/assets/{existing[name]["id"]}', 'DELETE')
    del existing[name]


def upload_supplement(api, release, existing, key, item, asset_dir, client):
    if existing_asset_matches(existing, item['name'], item):
        return
    file = asset_dir / item['name']
    if file.is_symlink() or not file.resolve().is_relative_to(asset_dir.resolve()):
        raise ValueError('Supplement escaped the asset directory')
    if not file.exists():
        body = client.get(item['source_url'])
        asset_dir.mkdir(parents=True, exist_ok=True)
        file.write_bytes(body)
    body = file.read_bytes()
    validate_supplement(body, item['manifest'], item['name'])
    if eligible_version(client, *key) is None:
        raise PublicDenied('Supplement version is no longer eligible')
    ensure_asset(api, release, existing, item['name'], body, item)


def publish_release(api, path, manifest, release, sha, asset_dir, client):
    tag = manifest['snapshot']
    versions = {version_key(v): v for v in manifest['new_versions']}
    allowed = {key: v for key, v in versions.items() if eligible_version(client, *key) is not None}
    mutable = release and not release['draft']
    existing = api.assets(release['id']) if release else {}
    previously_filtered = release and f'/releases/download/{tag}/{path.name}' in (release.get('body') or '')
    while True:
        filtered = len(allowed) != len(versions)
        if filtered and mutable:
            return  # This release was already public. Preserve its original bytes and state.
        if filtered and not allowed:
            if release:
                check_main(api, sha)
                api.call(f'/releases/{release["id"]}', 'DELETE')
            return
        if filtered:
            # The committed manifest remains public history. Distribute only the
            # currently eligible versions in the release attachment and description.
            release_manifest = {key: manifest[key] for key in
                                ('snapshot', 'collection_started_at', 'observed_at', 'source', 'note')}
            release_manifest['new_versions'] = list(allowed.values())
            body = json_bytes(release_manifest)
        else:
            release_manifest, body = manifest, path.read_bytes()
        manifest_record = {'bytes': len(body), 'sha256': digest(body)}
        details = release_details(release_manifest, sha, filtered)
        assets = {key: v['supplement'] for key, v in allowed.items() if v.get('supplement')}
        if len(assets) >= 1000:
            raise ValueError('Snapshot exceeds release attachment count; split the batch before publishing')
        if not release:
            check_main(api, sha)
            release = api.call('/releases', 'POST', {'tag_name': tag, 'target_commitish': sha, **details,
                               'draft': True, 'prerelease': False})
        if filtered:
            for key in versions.keys() - allowed.keys():
                asset = versions[key].get('supplement')
                if asset and asset['name'] in existing:
                    remove_draft_asset(api, existing, asset['name'])
        if (not mutable and (filtered or previously_filtered) and path.name in existing
                and existing[path.name].get('digest') != 'sha256:' + manifest_record['sha256']):
            remove_draft_asset(api, existing, path.name)
        records = {item['name']: item for item in assets.values()}
        records[path.name] = manifest_record
        if mutable:
            if set(existing) != set(records):
                raise ValueError('Published mutable snapshot has unexpected or missing attachments')
        else:
            denied = set()
            for index, (key, item) in enumerate(assets.items(), 1):
                try:
                    upload_supplement(api, release, existing, key, item, asset_dir, client)
                except PublicDenied:
                    denied.add(key)
                if index % 25 == 0 or index == len(assets):
                    print(f'{tag}: processed {index}/{len(assets)} supplement uploads.', flush=True)
            if denied:
                allowed = {key: v for key, v in allowed.items() if key not in denied}
                continue
            if filtered and details['body'] != release.get('body'):
                # A retry can then recognize its filtered manifest if eligibility expands.
                api.call(f'/releases/{release["id"]}', 'PATCH', details)
                release = {**release, **details}
            ensure_asset(api, release, existing, path.name, body, manifest_record)
            if set(existing) != set(records):
                raise ValueError('Unexpected attachment in draft release')
        for name, expected in records.items():
            if not existing_asset_matches(existing, name, expected):
                raise ValueError('Incomplete snapshot attachment')
        check_main(api, sha)
        narrowed = {key for key in allowed if eligible_version(client, *key) is None}
        if narrowed:
            allowed = {key: v for key, v in allowed.items() if key not in narrowed}
            continue
        if mutable:
            print('Republishing the identical verified snapshot to enable immutability: ' + tag, flush=True)
            release = api.call(f'/releases/{release["id"]}', 'PATCH', {'draft': True})
        endpoint = f'/releases/{release["id"]}'
        payload = {'draft': False, 'make_latest': 'true', **(details if filtered or previously_filtered else {})}
        for attempt in range(4):
            try:
                published = api.call(endpoint, 'PATCH', payload)
                break
            except RETRYABLE:
                published = api.call(endpoint)
                if not published['draft']:
                    break
                if attempt == 3:
                    raise
                time.sleep(2 ** (attempt + 1))
        if not published.get('immutable'):
            check = api.call(endpoint)
            if not check.get('immutable'):
                raise ValueError('GitHub did not confirm release immutability')
        print('Published verified snapshot: ' + published['html_url'], flush=True)
        return


def publish(api, root, asset_dir, client):
    # The workflow token needs Contents write only. The owner enables release immutability.
    sha = commit_records(api, root, client)
    releases = api.releases()
    for path in sorted((root / 'snapshots').glob('*.json')):
        manifest = load_json(path)
        tag = manifest['snapshot']
        if not SNAPSHOT_TAG.fullmatch(tag):
            raise ValueError('Invalid snapshot tag')
        release = releases.get(tag)
        if release and release.get('immutable'):
            continue
        publish_release(api, path, manifest, release, sha, asset_dir, client)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path('.'))
    parser.add_argument('--assets', type=Path, default=Path('/tmp/rstation-record-assets'))
    args = parser.parse_args()
    publish(GitHub(os.environ.get('GH_TOKEN', '')), args.root.resolve(), args.assets.resolve(), PublicClient())


if __name__ == '__main__':
    main()
