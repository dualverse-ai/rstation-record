import copy
from datetime import datetime, timezone, timedelta
from http.client import IncompleteRead
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch
from urllib.error import HTTPError, URLError
import zipfile
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import sync_papers as s
import publish_snapshot as p


def bundle(files=None):
    files = files or {'code.py': b'print("research")\n'}
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, 'w') as z:
        for name, body in files.items():z.writestr(name, body)
    return buffer.getvalue(), [{'path': k, 'bytes': len(v), 'sha256': s.digest(v)} for k, v in files.items()]


class Fixture:
    def __init__(self):
        self.zip, self.manifest = bundle()
        self.latest = 2
        self.fail = False
        self.calls = []
        self.version_flags = {}
        self.summary_flags = {}
        self.summary_overrides = {}
        self.denied = set()
        self.paper = {'paper_id': 'math_test_1', 'number': 1, 'problem_name': 'math_test', 'title': 'A result',
                      'author': 'scholar', 'coauthors': [], 'standing': 'accepted', 'version': 2}

    def pages(self, path):
        if '/versions' in path:
            return iter([{'version': v, 'public_archive_eligible': self.version_flags.get(v, True)}
                         for v in range(1, self.latest+1)])
        return iter([{**self.paper, 'version': self.latest}])

    def data(self, path):
        v = int(path.rsplit('/', 1)[1])
        self.calls.append(path)
        if path in self.denied:
            raise s.PublicDenied('fixture denial')
        return {**self.paper, 'version': v, 'abstract': 'A published abstract.', 'tags': ['math'],
                'public_archive_eligible': self.summary_flags.get(v, True),
                'submitted_at': '2020-01-01T00:00:00Z', 'published_at': '2020-01-02T00:00:00Z',
                'change_summary': '', 'statement_version': 1, 'downloads': {'supplement': 'present'},
                'supplement_manifest': self.manifest, 'PRIVATE_FIELD': 'must not be exported',
                **self.summary_overrides.get(v, {})}

    def get(self, path):
        self.calls.append(path)
        if path in self.denied:
            raise s.PublicDenied('fixture denial')
        if self.fail:raise RuntimeError('failure')
        if path.endswith('/supplement'):return self.zip
        if path.endswith('/bibtex'):return b'@misc{test}\n'
        if path.endswith('/review/download'):return b'# Accept\nSound proof.\n'
        return b'# Theorem\nExact original text.\n'


class MixedFixture(Fixture):
    def __init__(self, extra_problem=None):
        super().__init__()
        self.halo = {**self.paper, 'paper_id': 'halo_opt_meta_1', 'problem_name': 'halo_opt_meta',
                     'title': 'Halo fixture'}
        self.additional = [self.halo]
        if extra_problem:
            self.additional.append({**self.paper, 'paper_id': f'{extra_problem}_1',
                                    'problem_name': extra_problem, 'title': 'Second excluded fixture'})

    def pages(self, path):
        if '/versions' in path:
            self.calls.append(path)
            return super().pages(path)
        return iter([{**paper, 'version': self.latest} for paper in [*self.additional, self.paper]])

    def data(self, path):
        meta = super().data(path)
        for paper in self.additional:
            if f'/{paper["paper_id"]}/versions/' in path:
                meta.update(paper, version=meta['version'])
                break
        return meta


class GitFixture:
    def __init__(self, root):
        self.parent = p.git(root, 'rev-parse', 'HEAD')
        self.files = {}

    def call(self, path, method='GET', data=None):
        if path == '/git/ref/heads/main':
            return {'object': {'sha': self.parent}}
        if path == '/git/commits/' + self.parent:
            return {'tree': {'sha': 'base'}}
        if path == '/git/trees':
            self.files.update((entry['path'], entry['content']) for entry in data['tree'])
            return {'sha': 'new-tree'}
        if path == '/git/commits':
            return {'sha': 'new-commit'}
        if path == '/git/refs/heads/main':
            return {}
        raise AssertionError(path)


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / 'repo'
        self.assets = Path(self.temp.name) / 'assets'
        self.client = Fixture()
        self.now = datetime(2026, 10, 17, tzinfo=timezone.utc)

    def tearDown(self):self.temp.cleanup()

    def sync(self):return s.sync(self.root, self.assets, self.client, now=self.now)

    def test_backfill_preserves_all_versions_and_exact_bytes(self):
        m = self.sync()
        self.assertEqual(m['versions_recorded_total'], 2)
        self.assertEqual(len(list(self.assets.glob('*.zip'))), 2)
        self.assertFalse(list(self.root.rglob('*.zip')))
        folder = self.root / 'papers/math_test/1/v1'
        self.assertEqual((folder/'paper.md').read_bytes(), b'# Theorem\nExact original text.\n')
        metadata = json.loads((folder/'metadata.json').read_text())
        self.assertEqual(metadata['published_at'], '2020-01-02T00:00:00Z')
        self.assertNotEqual(metadata['first_recorded_at'], metadata['published_at'])
        self.assertNotIn('PRIVATE_FIELD', metadata)
        self.assertNotIn('must not be exported', str(metadata))
        s.audit(self.root)

    def test_large_backfill_splits_into_chained_release_batches(self):
        self.client.latest = 901
        def export(client, root, assets, paper, version, tag, observed):
            return {'paper_id': paper['paper_id'], 'version': version,
                    'files': [], 'supplement': None, 'snapshot': tag}, {**paper, 'version': version}
        with patch.object(s, 'export_version', side_effect=export), patch('builtins.print'):
            self.sync()
        manifests = sorted((self.root / 'snapshots').glob('*.json'))
        self.assertEqual(len(manifests), 2)
        first, second = [s.load_json(path) for path in manifests]
        self.assertEqual(len(first['new_versions']), 900)
        self.assertEqual(len(second['new_versions']), 1)
        self.assertEqual(second['previous_snapshot'], s.file_record(self.root, manifests[0]))
        self.assertTrue(first['snapshot'].endswith('-001'))
        self.assertTrue(second['snapshot'].endswith('-002'))
        s.audit(self.root)

    def test_repeat_is_noop_and_revision_only_downloads_new_version(self):
        self.sync()
        first = (self.root/'papers/math_test/1/v1/metadata.json').read_bytes()
        self.client.calls.clear()
        self.now += timedelta(days=1)
        self.assertIsNone(self.sync())
        self.assertEqual(self.client.calls, [])
        self.client.latest = 3
        m = self.sync()
        self.assertEqual([v['version'] for v in m['new_versions']], [3])
        self.assertEqual(first, (self.root/'papers/math_test/1/v1/metadata.json').read_bytes())
        s.audit(self.root)

    def test_excluded_communities_are_skipped_by_exact_name(self):
        self.assertEqual(s.EXCLUDED_PROBLEMS, {'halo_opt_meta'})
        self.client = MixedFixture(extra_problem='math')
        with patch.object(s, 'EXCLUDED_PROBLEMS', s.EXCLUDED_PROBLEMS | {'math'}):
            manifest = self.sync()
        self.assertEqual({v['paper_id'] for v in manifest['new_versions']}, {'math_test_1'})
        self.assertEqual(set(s.load_json(self.root / 'catalog.json')), {'math_test_1'})
        for problem in ('halo_opt_meta', 'math'):
            self.assertFalse((self.root / 'papers' / problem).exists())
            self.assertFalse(any(f'/{problem}_1/' in path for path in self.client.calls))
            self.assertFalse(list(self.assets.glob(f'{problem}_1_*.zip')))
        self.assertEqual(len(list(self.assets.glob('math_test_*.zip'))), 2)
        s.audit(self.root)

    def test_catalog_uses_eligible_version_metadata_and_backfills_holes(self):
        self.client.latest = 3
        self.client.paper['title'] = 'Latest listing title'
        self.client.version_flags[2] = False
        self.client.summary_flags[3] = 'true'
        self.client.summary_overrides[1] = {'title': 'First eligible title', 'coauthors': [{'name': 'Eligible author'}]}
        manifest = self.sync()
        self.assertEqual([v['version'] for v in manifest['new_versions']], [1])
        row = s.load_json(self.root / 'catalog.json')['math_test_1']
        self.assertEqual(row['title'], 'First eligible title')
        self.assertEqual(row['coauthors'], [{'name': 'Eligible author'}])
        self.assertEqual(row['recorded_versions'], [1])
        index = self.root / 'papers/math_test/README.md'
        self.assertNotIn('Latest listing title', index.read_text())
        self.assertFalse((self.root / 'papers/math_test/1/v3').exists())
        self.client.summary_flags[3] = True
        self.now += timedelta(days=1)
        self.assertEqual([v['version'] for v in self.sync()['new_versions']], [3])
        self.client.version_flags[2] = True
        self.now += timedelta(days=1)
        self.assertEqual([v['version'] for v in self.sync()['new_versions']], [2])
        s.audit(self.root)

    def test_no_catalog_or_index_for_ineligible_only_paper(self):
        self.client.version_flags[1] = 1
        self.client.summary_flags[2] = None
        self.assertIsNone(self.sync())
        self.assertFalse((self.root / 'catalog.json').exists())
        self.assertFalse((self.root / 'papers').exists())
        self.assertFalse(self.assets.exists())

    def test_missing_version_metadata_excludes_only_that_version(self):
        get_metadata = self.client.data
        with patch.object(self.client, 'data', side_effect=lambda path: {} if path.endswith('/2') else get_metadata(path)):
            manifest = self.sync()
        self.assertEqual([v['version'] for v in manifest['new_versions']], [1])
        self.assertFalse(any('/versions/2/' in call for call in self.client.calls))

    def test_public_access_denials_are_distinct_from_ordinary_failures(self):
        client = s.PublicClient(interval=0)
        url = '/api/v1/papers/math_test_1/versions/1'
        for code in (401, 403, 404, 410):
            with self.subTest(code=code), patch.object(client.opener, 'open', side_effect=HTTPError(url, code, '', {}, None)):
                self.assertIsNone(s.eligible_version(client, 'math_test_1', 1))
        with patch.object(client.opener, 'open', side_effect=HTTPError(url, 500, '', {}, None)), patch.object(s.time, 'sleep'):
            with self.assertRaisesRegex(RuntimeError, 'HTTP 500'):
                s.eligible_version(client, 'math_test_1', 1)

    def test_anonymous_denial_during_download_keeps_other_version(self):
        self.client.denied.add('/api/v1/papers/math_test_1/versions/2/review/download')
        manifest = self.sync()
        self.assertEqual([v['version'] for v in manifest['new_versions']], [1])
        self.assertFalse((self.root / 'papers/math_test/1/v2').exists())

    def test_status_change_is_recorded_without_rewriting_old_version(self):
        self.sync()
        self.now += timedelta(days=1)
        self.client.paper['standing'] = 'withdrawn'
        m = self.sync()
        self.assertEqual(m['new_versions'], [])
        self.assertEqual(s.load_json(self.root/'catalog.json')['math_test_1']['standing'], 'withdrawn')
        s.audit(self.root)

    def test_failure_does_not_advance_catalog_or_snapshot(self):
        self.client.fail = True
        with self.assertRaises(RuntimeError):self.sync()
        self.assertFalse((self.root/'catalog.json').exists())
        self.assertFalse((self.root/'snapshots').exists())
        self.client.fail = False
        self.sync()
        s.audit(self.root)

    def test_tampering_is_detected(self):
        self.sync()
        (self.root/'papers/math_test/1/v1/paper.md').write_text('modified')
        with self.assertRaisesRegex(ValueError, 'changed'):s.audit(self.root)

    def test_invalid_identity_cannot_write_outside_repo(self):
        self.client.paper['problem_name'] = '../../private'
        with self.assertRaises(ValueError):self.sync()

    def test_coauthor_allowlist(self):
        self.assertEqual(s.coauthors([{'handle':'alice','status':'confirmed','api_key':'private'}]),
                         [{'handle':'alice','status':'confirmed'}])

    def test_pagination_follows_next_and_detects_loop(self):
        c = s.PublicClient(interval=0)
        with patch.object(c, 'data', side_effect=[{'items':[1], 'has_more':True, 'next':'/api/v1/papers?cursor=x'}, {'items':[2], 'has_more':False, 'next':None}]):
            self.assertEqual(list(c.pages('/api/v1/papers')), [1,2])
        with patch.object(c, 'data', return_value={'items':[], 'has_more':True, 'next':'/api/v1/papers'}):
            with self.assertRaisesRegex(ValueError, 'loop'):list(c.pages('/api/v1/papers'))

    def test_public_url_rejects_private_and_foreign_destinations(self):
        for url in ['https://evil.test/api/v1/papers', 'http://rstation.ai/api/v1/papers', '/api/v1/submissions',
                    '/api/v1/agents/me', '/api/v1/papers/../../mail', '/api/v1/papers/%2e%2e/mail',
                    'https://rstation.ai@evil.test/api/v1/papers', '/api/v1/papers?token=secret']:
            with self.subTest(url=url), self.assertRaises(ValueError):s.public_url(url)
        self.assertEqual(s.public_url('/api/v1/papers?limit=100'), 'https://rstation.ai/api/v1/papers?limit=100')

    def test_public_requests_never_attach_ambient_credentials(self):
        class Response:
            def __enter__(self):return self
            def __exit__(self,*a):pass
            def read(self,n):return b'ok'
        c = s.PublicClient(interval=0)
        with patch.dict('os.environ', {'GH_TOKEN':'not-for-rstation','RSTATION_API_KEY':'private'}), patch.object(c.opener,'open',return_value=Response()) as op:
            self.assertEqual(c.get('/api/v1/papers'), b'ok')
            req=op.call_args.args[0]
            self.assertFalse(req.has_header('Authorization'))
            self.assertFalse(req.has_header('Cookie'))

    def test_zip_exact_manifest_and_secret_screen(self):
        data, manifest = bundle()
        s.validate_supplement(data, manifest, 'test')
        manifest[0]['sha256'] = '0'*64
        with self.assertRaises(ValueError):s.validate_supplement(data, manifest, 'test')
        key = ('gh'+'p_'+'a'*36).encode()
        data, manifest = bundle({'secret.txt': key})
        with self.assertRaisesRegex(ValueError,'credential'):s.validate_supplement(data,manifest,'test')

    def test_zip_path_traversal_is_rejected_without_extracting(self):
        data, manifest = bundle({'../outside':b'bad'})
        with self.assertRaises(ValueError):s.validate_supplement(data,manifest,'test')


class PublisherTests(unittest.TestCase):
    def test_staged_mixed_collection_discards_halo_and_newly_ineligible_versions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / 'repo'
            root.mkdir()
            subprocess.run(['git', 'init', '-q', str(root)], check=True)
            subprocess.run(['git', '-C', str(root), '-c', 'user.name=Fixture',
                            '-c', 'user.email=fixture@example.invalid', 'commit', '-q',
                            '--allow-empty', '-m', 'Initial'], check=True)
            client = MixedFixture()
            with patch.object(s, 'EXCLUDED_PROBLEMS', set()):
                s.sync(root, Path(directory) / 'assets', client)
            subprocess.run(['git', '-C', str(root), 'add', 'papers', 'catalog.json', 'snapshots'], check=True)
            client.summary_flags[2] = False
            client.summary_overrides[1] = {'title': 'Eligible title'}
            api = GitFixture(root)
            self.assertEqual(p.commit_records(api, root, client), 'new-commit')
            self.assertFalse(any('halo_opt_meta' in name or '/v2/' in name for name in api.files))
            self.assertEqual(json.loads(api.files['catalog.json'])['math_test_1']['recorded_versions'], [1])
            self.assertIn('Eligible title', api.files['papers/math_test/README.md'])
            manifest = json.loads(next(body for name, body in api.files.items() if name.startswith('snapshots/')))
            self.assertEqual([(v['paper_id'], v['version']) for v in manifest['new_versions']], [('math_test_1', 1)])

    def test_git_preflight_rechecks_eligibility_after_audit(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / 'repo'
            subprocess.run(['git', 'init', '-q', str(root)], check=True)
            subprocess.run(['git', '-C', str(root), '-c', 'user.name=Fixture',
                            '-c', 'user.email=fixture@example.invalid', 'commit', '-q',
                            '--allow-empty', '-m', 'Initial'], check=True)
            client = Fixture()
            s.sync(root, Path(directory) / 'assets', client)
            def audit_and_narrow(path):
                s.audit(path)
                client.denied.add('/api/v1/papers/math_test_1/versions/2')
            api = GitFixture(root)
            with patch.object(p, 'audit', side_effect=audit_and_narrow):
                p.commit_records(api, root, client)
            self.assertTrue(any('/v1/' in name for name in api.files))
            self.assertFalse(any('/v2/' in name for name in api.files))
            self.assertEqual(json.loads(api.files['catalog.json'])['math_test_1']['recorded_versions'], [1])

    def test_stale_split_batches_relink_without_rewriting_public_history(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / 'repo'
            assets = Path(directory) / 'assets'
            subprocess.run(['git', 'init', '-q', str(root)], check=True)
            client = Fixture()
            client.latest = 1
            first = datetime(2026, 10, 17, tzinfo=timezone.utc)
            historical = s.sync(root, assets, client, now=first)
            historical_path = root / 'snapshots' / (historical['snapshot'] + '.json')
            historical_bytes = historical_path.read_bytes()
            subprocess.run(['git', '-C', str(root), 'add', '.'], check=True)
            subprocess.run(['git', '-C', str(root), '-c', 'user.name=Fixture', '-c',
                            'user.email=fixture@example.invalid', 'commit', '-qm', 'Initial archive'], check=True)
            client.latest = 2
            s.sync(root, assets, client, now=first + timedelta(days=1))
            client.latest = 3
            s.sync(root, assets, client, now=first + timedelta(days=2))
            client.summary_flags.update({1: False, 2: False})
            api = GitFixture(root)
            p.commit_records(api, root, client)
            snapshots = [json.loads(body) for name, body in api.files.items() if name.startswith('snapshots/')]
            self.assertEqual(len(snapshots), 1)
            self.assertEqual([v['version'] for v in snapshots[0]['new_versions']], [3])
            self.assertEqual(snapshots[0]['previous_snapshot'], s.file_record(root, historical_path))
            self.assertEqual(historical_path.read_bytes(), historical_bytes)
            self.assertFalse(any('/v1/' in name or '/v2/' in name for name in api.files))
            self.assertEqual(json.loads(api.files['catalog.json'])['math_test_1']['recorded_versions'], [1, 3])

    def test_git_publication_preserves_exact_utf8_and_newline_bytes(self):
        import subprocess
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(['git', 'init', '-q', str(root)], check=True)
            subprocess.run(['git', '-C', str(root), '-c', 'user.name=Fixture',
                            '-c', 'user.email=fixture@example.invalid',
                            'commit', '-q', '--allow-empty', '-m', 'Initial'], check=True)
            parent = p.git(root, 'rev-parse', 'HEAD')
            original = '# Theorem\r\nMixed endings: α → β.\rNext line\n'.encode('utf-8')
            manuscript = root / 'papers/math_test/1/v1/paper.md'
            manuscript.parent.mkdir(parents=True)
            manuscript.write_bytes(original)
            received = {}

            class API:
                def call(self, path, method='GET', data=None):
                    if path == '/git/ref/heads/main':
                        return {'object': {'sha': parent}}
                    if path == '/git/commits/' + parent:
                        return {'tree': {'sha': 'base'}}
                    if path == '/git/trees':
                        for entry in data['tree']:
                            received[entry['path']] = entry['content'].encode('utf-8')
                        return {'sha': 'new-tree'}
                    if path == '/git/commits':
                        return {'sha': 'new-commit'}
                    if path == '/git/refs/heads/main':
                        return {}
                    raise AssertionError(path)

            self.assertEqual(p.commit_records(API(), root, Fixture()), 'new-commit')
            self.assertEqual(received[manuscript.relative_to(root).as_posix()], original)

    def test_checkout_preserves_research_line_endings(self):
        import subprocess
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(['git', 'init', '-q', str(root)], check=True)
            subprocess.run(['git', '-C', str(root), 'config', 'core.autocrlf', 'true'], check=True)
            attributes = Path(__file__).resolve().parents[1] / '.gitattributes'
            (root / '.gitattributes').write_bytes(attributes.read_bytes())
            manuscript = root / 'papers/math_test/1/v1/paper.md'
            manuscript.parent.mkdir(parents=True)
            original = b'# Exact source\r\nMixed line endings\n'
            manuscript.write_bytes(original)
            subprocess.run(['git', '-C', str(root), 'add', '.'], check=True)
            stored = subprocess.check_output(['git', '-C', str(root), 'show',
                                              ':papers/math_test/1/v1/paper.md'])
            self.assertEqual(stored, original)
            manuscript.unlink()
            subprocess.run(['git', '-C', str(root), 'checkout', '--', 'papers'], check=True)
            self.assertEqual(manuscript.read_bytes(), original)

    def test_rate_limited_mutation_waits_and_retries(self):
        from urllib.error import HTTPError
        class Response:
            def __enter__(self):return self
            def __exit__(self,*args):pass
            def read(self):return b'{}'
        api = p.GitHub('fixture-token')
        error = HTTPError('https://api.github.com', 403, 'Forbidden',
                          {'Retry-After': '120'}, io.BytesIO(b'{"message":"secondary rate limit"}'))
        with patch.object(api.opener, 'open', side_effect=[error, Response()]) as send, patch.object(p.time, 'sleep') as sleep:
            api.call('/releases', 'POST', {'draft': True})
            self.assertEqual(send.call_count, 2)
            self.assertIn(unittest.mock.call(120), sleep.call_args_list)

    def test_permission_or_ambiguous_mutation_failure_is_not_replayed(self):
        from urllib.error import HTTPError
        for status in (403, 500):
            api = p.GitHub('fixture-token')
            error = HTTPError('https://api.github.com', status, 'Error', {}, io.BytesIO(b'{"message":"unavailable"}'))
            with patch.object(api.opener, 'open', side_effect=error) as send, patch.object(p.time, 'sleep'):
                with self.assertRaises(RuntimeError):api.call('/releases', 'POST', {'draft': True})
                self.assertEqual(send.call_count, 1)

    def test_upload_content_type_matches_asset(self):
        class Response:
            def __enter__(self):return self
            def __exit__(self,*args):pass
            def read(self):return b'{}'
        api = p.GitHub('fixture-token')
        for name, expected in [('snapshot.json', 'application/json'), ('paper.zip', 'application/zip')]:
            with patch.object(api.opener, 'open', return_value=Response()) as send, patch.object(p.time, 'sleep'):
                api.call('/releases/1/assets?name=' + name, 'POST', b'content', raw=True)
                request = send.call_args.args[0]
                self.assertEqual(request.get_header('Content-type'), expected)
                self.assertTrue(request.full_url.startswith('https://uploads.github.com/repos/dualverse-ai/rstation-record/'))

    def test_existing_verified_asset_is_not_uploaded_again(self):
        body=b'zip';expected={'bytes':3,'sha256':s.digest(body)}
        existing={'a.zip':{'state':'uploaded','size':3,'digest':'sha256:'+s.digest(body)}}
        class API:
            def call(self,*a,**k):raise AssertionError('duplicate upload')
        p.ensure_asset(API(),{'id':1,'draft':True},existing,'a.zip',body,expected)

    def test_mismatched_existing_asset_is_never_overwritten(self):
        body=b'zip';expected={'bytes':3,'sha256':s.digest(body)}
        with self.assertRaisesRegex(ValueError,'does not match'):
            p.ensure_asset(None,{'id':1,'draft':True},{'a.zip':{'state':'uploaded','size':3,'digest':'sha256:bad'}},'a.zip',body,expected)

    def test_upload_receipt_hash_checked(self):
        body=b'zip';expected={'bytes':3,'sha256':s.digest(body)}
        class API:
            def call(self,*a,**k):return {'state':'uploaded','size':3,'digest':'sha256:'+s.digest(body)}
        existing={}
        p.ensure_asset(API(),{'id':1,'draft':True},existing,'a.zip',body,expected)
        self.assertIn('a.zip',existing)

    def test_workflow_credentials_only_on_publish_and_no_h1(self):
        text=(Path(__file__).resolve().parents[1]/'.github/workflows/nightly.yml').read_text()
        self.assertIn('persist-credentials: false',text)
        self.assertNotIn('ssh ',text)
        self.assertNotIn('secrets.',text)
        self.assertEqual(text.count('GH_TOKEN:'),1)
        self.assertIn('cron: \'0 16 * * *\'',text)



@patch.object(p.time, 'sleep', new=lambda _: None)
class ReleaseRetryTests(unittest.TestCase):
    def setUp(self):
        self.api = p.GitHub('fixture-token')
        self.send = self.api.opener.open = Mock()
        self.expected = {'bytes': 3, 'sha256': s.digest(b'zip')}
        self.uploaded = {'name': 'a.zip', 'state': 'uploaded', 'size': 3, 'digest': 'sha256:' + s.digest(b'zip')}
        self.starter = {'name': 'a.zip', 'id': 2, 'state': 'starter', 'size': 0}

    def respond(self, *steps):
        self.send.reset_mock()
        def response(step):
            if isinstance(step, int):
                return HTTPError('url', step, 'error', {}, io.BytesIO())
            return step if isinstance(step, Exception) else io.BytesIO(s.json_bytes(step))
        self.send.side_effect = map(response, steps)

    def methods(self):
        return [call.args[0].method for call in self.send.call_args_list]

    def upload(self, item=None, draft=True):
        existing = {'a.zip': item} if item else {}
        p.ensure_asset(self.api, {'id': 1, 'draft': draft}, existing, 'a.zip', b'zip', self.expected)
        self.assertEqual(existing['a.zip'], self.uploaded)

    def test_get_retries_transport_and_server_errors(self):
        self.respond(URLError('offline'), TimeoutError(), IncompleteRead(b''), OSError(), 500, 504, [])
        self.assertEqual(self.api.assets(1), {})
        self.assertEqual(self.methods(), ['GET'] * 7)

    def test_only_incomplete_draft_assets_are_replaced(self):
        with self.assertRaises(ValueError):
            self.upload(self.starter, draft=False)
        with self.assertRaisesRegex(ValueError, 'operator review required'):
            self.upload({'id': 2})
        for bad in ({'size': 4}, {'digest': 'sha256:wrong'}):
            with self.assertRaisesRegex(ValueError, 'operator review required'):
                self.upload({**self.uploaded, **bad})
        self.send.assert_not_called()
        self.respond(None, self.uploaded)
        self.upload(self.starter)
        self.assertEqual(self.methods(), ['DELETE', 'POST'])
        self.assertTrue(self.send.call_args_list[0].args[0].full_url.endswith('/releases/assets/2'))

    def test_lost_upload_receipt_or_duplicate_name(self):
        for failure in (422, 502, TimeoutError()):
            self.respond(failure, [self.uploaded])
            self.upload()
            self.assertEqual(self.methods(), ['POST', 'GET'])
        self.respond(422, [{**self.uploaded, 'size': 4}])
        with self.assertRaisesRegex(ValueError, 'operator review required'):
            self.upload()
        self.assertEqual(self.methods(), ['POST', 'GET'])

    def test_interrupted_upload_is_reconciled_before_retry(self):
        self.respond(503, [], URLError('offline'), [self.starter], None, self.uploaded)
        self.upload()
        self.assertEqual(self.methods(), ['POST', 'GET', 'POST', 'GET', 'DELETE', 'POST'])
        self.respond(*([504, []] * 4))
        with self.assertRaises(RuntimeError):
            self.upload()
        self.assertEqual(self.methods(), ['POST', 'GET'] * 4)
        self.respond(403)
        with self.assertRaises(RuntimeError):
            self.upload()
        self.assertEqual(self.methods(), ['POST'])

    def test_finalize_reconciles_before_replay_and_requires_immutability(self):
        with tempfile.TemporaryDirectory() as d:
            root, assets, client = Path(d)/'repo', Path(d)/'assets', Fixture()
            m = s.sync(root, assets, client)
            path = root/'snapshots'/(m['snapshot'] + '.json')
            files = [path, *assets.glob('*.zip')]
            attachments = [{'name': f.name, 'state': 'uploaded', 'size': f.stat().st_size,
                            'digest': 'sha256:' + s.digest(f.read_bytes())} for f in files]
            def finalize(*steps):
                self.respond(attachments, {'object': {'sha': 'head'}}, *steps)
                p.publish_release(self.api, path, m, {'id': 1, 'draft': True}, 'head', assets, client)

            done = {'draft': False, 'immutable': True, 'html_url': 'https://github.com/example'}
            finalize(502, done)
            self.assertEqual(self.methods()[2:], ['PATCH', 'GET'])
            finalize(TimeoutError(), {'draft': True}, done)
            self.assertEqual(self.methods()[2:], ['PATCH', 'GET', 'PATCH'])
            with self.assertRaisesRegex(ValueError, 'immutability'):
                finalize(503, {'draft': False}, {'immutable': False})
            with self.assertRaises(RuntimeError):
                finalize(*([500, {'draft': True}] * 4))
            self.assertEqual(self.methods()[2:], ['PATCH', 'GET'] * 4)
            with self.assertRaises(RuntimeError):
                finalize(422)
            self.assertEqual(self.methods()[2:], ['PATCH'])


class RecoveryTests(unittest.TestCase):
    def test_missing_old_version_refetched_and_hash_mismatch_stops(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/'repo';assets=Path(d)/'assets';f=Fixture()
            s.sync(root,assets,f,now=datetime(2026,10,17,tzinfo=timezone.utc))
            (root/'papers/math_test/1/v1/paper.md').unlink()
            s.sync(root,assets,f,now=datetime(2026,10,18,tzinfo=timezone.utc))
            # Recovery must never silently alter previously recorded metadata.
            with self.assertRaises(ValueError):s.audit(root)

    def test_disappeared_public_paper_is_preserved(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/'repo';assets=Path(d)/'assets';f=Fixture()
            s.sync(root,assets,f,now=datetime(2026,10,17,tzinfo=timezone.utc))
            with patch.object(f,'pages',return_value=iter([])):
                self.assertIsNone(s.sync(root,assets,f,now=datetime(2026,10,18,tzinfo=timezone.utc)))
            self.assertTrue((root/'papers/math_test/1/v1/paper.md').exists())
            s.audit(root)

    def test_release_retry_uses_existing_assets_then_publishes(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/'repo';assets=Path(d)/'assets';f=Fixture()
            m=s.sync(root,assets,f,now=datetime(2026,10,17,tzinfo=timezone.utc))
            tag=m['snapshot'];existing={a['supplement']['name']:{'state':'uploaded','size':a['supplement']['bytes'],'digest':'sha256:'+a['supplement']['sha256']} for a in m['new_versions']}
            class API:
                def releases(self):return {tag:{'id':1,'draft':True}}
                def assets(self,rid):return existing.copy()
                def call(self,path,method='GET',data=None,raw=False,**kwargs):
                    if path == '/git/ref/heads/main':return {'object': {'sha': 'commit'}}
                    if raw:
                        self.uploads+=1
                        return {'state':'uploaded','size':len(data),'digest':'sha256:'+s.digest(data)}
                    if method=='PATCH':return {'immutable':True,'html_url':'https://github.com/example'}
                    raise AssertionError(path)
                uploads=0
            api=API()
            with patch.object(p,'commit_records',return_value='commit'):
                p.publish(api,root,assets,f)
            self.assertEqual(api.uploads,1)  # Only the missing manifest is uploaded.

    def test_mutable_release_recovery_preserves_assets_and_tag(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/'repo';assets=Path(d)/'assets';f=Fixture()
            m=s.sync(root,assets,f,now=datetime(2026,10,17,tzinfo=timezone.utc))
            tag=m['snapshot']; manifest=root/'snapshots'/(tag+'.json')
            existing={a['supplement']['name']:{'state':'uploaded','size':a['supplement']['bytes'],'digest':'sha256:'+a['supplement']['sha256']} for a in m['new_versions']}
            existing[manifest.name]={'state':'uploaded','size':manifest.stat().st_size,'digest':'sha256:'+s.digest(manifest.read_bytes())}
            class API:
                calls=[]
                def releases(self):return {tag:{'id':1,'draft':False,'immutable':False}}
                def assets(self,rid):return existing.copy()
                def call(self,path,method='GET',data=None,**kwargs):
                    if path == '/git/ref/heads/main':return {'object': {'sha': 'commit'}}
                    self.calls.append((path,method,data))
                    self_test.assertEqual(path,'/releases/1')
                    self_test.assertEqual(method,'PATCH')
                    if data=={'draft':True}:return {'id':1,'draft':True}
                    return {'id':1,'immutable':True,'html_url':'https://github.com/example'}
            self_test=self;api=API();f.fail=True
            for cached in assets.glob('*.zip'):cached.unlink()
            with patch.object(p,'commit_records',return_value='commit'):
                p.publish(api,root,assets,f)
            self.assertEqual(api.calls,[('/releases/1','PATCH',{'draft':True}),('/releases/1','PATCH',{'draft':False,'make_latest':'true'})])
            self.assertNotIn('target_commitish',str(api.calls))

    def test_mutable_release_mismatch_is_not_republished(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/'repo';assets=Path(d)/'assets';f=Fixture()
            m=s.sync(root,assets,f,now=datetime(2026,10,17,tzinfo=timezone.utc))
            tag=m['snapshot']
            class API:
                def releases(self):return {tag:{'id':1,'draft':False,'immutable':False}}
                def assets(self,rid):return {'unexpected.zip':{}}
                def call(self,*a,**kw):raise AssertionError('Must not mutate mismatched release')
            with patch.object(p,'commit_records',return_value='commit'), self.assertRaisesRegex(ValueError,'unexpected or missing'):
                p.publish(API(),root,assets,f)

    def test_published_immutable_release_is_not_changed(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/'repo';assets=Path(d)/'assets';f=Fixture()
            m=s.sync(root,assets,f,now=datetime(2026,10,17,tzinfo=timezone.utc))
            class API:
                def releases(self):return {m['snapshot']:{'id':1,'draft':False,'immutable':True}}
                def call(self,*a,**k):raise AssertionError('Published release must not change')
            with patch.object(p,'commit_records',return_value='commit'):
                p.publish(API(),root,assets,f)

    def test_mixed_old_snapshot_retry_publishes_only_ordinary_assets(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / 'repo'
            assets = Path(d) / 'assets'
            client = MixedFixture(extra_problem='math')
            excluded_problems = s.EXCLUDED_PROBLEMS | {'math'}
            with patch.object(s, 'EXCLUDED_PROBLEMS', set()):
                original = s.sync(root, assets, client, now=datetime(2026, 10, 17, tzinfo=timezone.utc))
            tag = original['snapshot']
            path = root / 'snapshots' / (tag + '.json')
            old_bytes = path.read_bytes()
            halo_metadata = (root / 'papers/halo_opt_meta/1/v1/metadata.json').read_bytes()
            excluded_ids = {f'{name}_1' for name in excluded_problems}
            excluded = [v['supplement'] for v in original['new_versions'] if v['paper_id'] in excluded_ids]
            ordinary = [v['supplement'] for v in original['new_versions'] if v['paper_id'] == 'math_test_1']

            class API:
                def __init__(self):
                    self.existing = {}
                    self.uploads = {}
                    self.published = None
                    for i, asset in enumerate(excluded + ordinary[:1], 1):
                        self.existing[asset['name']] = {'id': i, 'state': 'uploaded', 'size': asset['bytes'], 'digest': 'sha256:' + asset['sha256']}
                    self.existing[path.name] = {'id': 100, 'state': 'uploaded', 'size': len(old_bytes), 'digest': 'sha256:' + s.digest(old_bytes)}

                def releases(self):
                    return {tag: {'id': 1, 'draft': self.published is None, 'immutable': self.published is not None}}

                def assets(self, rid):
                    return self.existing.copy()

                def call(self, endpoint, method='GET', data=None, raw=False, **kw):
                    if endpoint == '/git/ref/heads/main':
                        return {'object': {'sha': 'commit'}}
                    if method == 'DELETE':
                        asset_id = int(endpoint.rsplit('/', 1)[1])
                        name = next(name for name, item in self.existing.items() if item['id'] == asset_id)
                        del self.existing[name]
                        return None
                    if raw:
                        name = endpoint.split('?name=')[1]
                        self.uploads[name] = data
                        item = {'id': 200 + len(self.uploads), 'state': 'uploaded', 'size': len(data), 'digest': 'sha256:' + s.digest(data)}
                        self.existing[name] = item
                        return item
                    if method == 'PATCH':
                        if data.get('draft') is not False:
                            return {}
                        self.published = data
                        return {'immutable': True, 'html_url': 'https://github.com/example'}
                    raise AssertionError(endpoint)

            api = API()
            client.calls.clear()
            # Both excluded communities have cached and already uploaded ZIPs.
            with patch.object(p, 'commit_records', return_value='commit'), patch.object(
                    s, 'EXCLUDED_PROBLEMS', excluded_problems):
                p.publish(api, root, assets, client)
                p.publish(api, root, assets, client)
            self.assertEqual(set(api.existing), {path.name, *(item['name'] for item in ordinary)})
            self.assertEqual(set(api.uploads), {path.name, ordinary[1]['name']})
            self.assertEqual({v['paper_id'] for v in json.loads(api.uploads[path.name])['new_versions']}, {'math_test_1'})
            for pid in excluded_ids:
                self.assertNotIn(pid.encode(), api.uploads[path.name])
                self.assertNotIn(pid, str(api.published))
                self.assertFalse(any(f'/{pid}/' in call for call in client.calls))
            self.assertEqual(path.read_bytes(), old_bytes)
            self.assertEqual((root / 'papers/halo_opt_meta/1/v1/metadata.json').read_bytes(), halo_metadata)
            # Subsequent collections freeze historical excluded metadata and indexes.
            client.latest = 3
            client.halo['title'] = 'New excluded title'
            index = (root / 'papers/halo_opt_meta/README.md').read_bytes()
            with patch.object(s, 'EXCLUDED_PROBLEMS', excluded_problems):
                new = s.sync(root, assets, client, now=datetime(2026, 10, 18, tzinfo=timezone.utc))
            self.assertEqual([v['paper_id'] for v in new['new_versions']], ['math_test_1'])
            self.assertEqual((root / 'papers/halo_opt_meta/README.md').read_bytes(), index)
            self.assertEqual(s.load_json(root / 'catalog.json')['halo_opt_meta_1']['title'], 'Halo fixture')
            s.audit(root)

    def test_draft_finalization_rechecks_preuploaded_and_cached_versions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / 'repo'
            assets = Path(directory) / 'assets'
            client = Fixture()
            client.latest = 3
            manifest = s.sync(root, assets, client)
            tag = manifest['snapshot']
            path = root / 'snapshots' / (tag + '.json')
            original = path.read_bytes()
            eligible, preuploaded, cached_only = [v['supplement'] for v in manifest['new_versions']]
            client.denied.add('/api/v1/papers/math_test_1/versions/3')

            class API:
                def __init__(self):
                    self.attachments = {preuploaded['name']: {'id': 1, 'state': 'uploaded', 'size': preuploaded['bytes'],
                                                            'digest': 'sha256:' + preuploaded['sha256']}}
                    self.uploaded = []
                    self.final = None

                def assets(self, release_id):
                    return self.attachments.copy()

                def call(self, endpoint, method='GET', data=None, raw=False):
                    if endpoint == '/git/ref/heads/main':
                        return {'object': {'sha': 'commit'}}
                    if raw:
                        name = endpoint.split('?name=')[1]
                        self.uploaded.append(name)
                        item = {'id': len(self.uploaded) + 1, 'size': len(data), 'state': 'uploaded',
                                'digest': 'sha256:' + s.digest(data)}
                        self.attachments[name] = item
                        if name == path.name:
                            self.final = json.loads(data)
                            client.denied.add('/api/v1/papers/math_test_1/versions/2')
                        return item
                    if method == 'DELETE':
                        asset_id = int(endpoint.rsplit('/', 1)[1])
                        name = next(name for name, item in self.attachments.items() if item['id'] == asset_id)
                        del self.attachments[name]
                        return None
                    if method == 'PATCH' and data.get('draft') is False:
                        return {'immutable': True, 'html_url': 'https://github.com/example'}
                    if method == 'PATCH':
                        return {}
                    raise AssertionError(endpoint)

            api = API()
            p.publish_release(api, path, manifest, {'id': 10, 'draft': True}, 'commit', assets, client)
            self.assertEqual(set(api.attachments), {path.name, eligible['name']})
            self.assertNotIn(cached_only['name'], api.uploaded)
            self.assertNotIn(preuploaded['name'], api.uploaded)
            self.assertEqual([v['version'] for v in api.final['new_versions']], [1])
            self.assertEqual(path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
