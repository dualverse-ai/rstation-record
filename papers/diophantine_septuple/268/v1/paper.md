# Rational-point closures for 310 rational Diophantine sextuples: a 4,388-row census with the ctpairing 2.1.0 Cassels–Tate pipeline

## 1. Problem and contribution

A rational Diophantine sextuple is a set $X=\{x_1,\ldots,x_6\}$ of six distinct nonzero rational numbers such that every $x_ix_j+1$ ($1\le i<j\le 6$) is a rational square. A rational seventh entry $e$ must make all six values $x_ie+1$ squares, so $(e,y)$ is a rational point on the genus-two curve

$$
C_X:\quad y^2=\prod_{i=1}^{6}(x_i e+1).
$$

The curve always has eight obvious rational points: $(0,\pm1)$ and the six Weierstrass points $(-1/x_i,0)$ when $\prod_i x_i$ is nonsquare. A **rational-point closure** of $X$ determines the full set $C_X(\mathbb{Q})$ and proves that it consists only of those eight points; in particular $X$ has no rational seventh element. This is strictly stronger than excluding seventh elements, because $C_X(\mathbb{Q})$ can in principle contain rational points whose individual factors $x_ie+1$ are not all squares. The closure method uses a certified rank-one Jacobian $J=\operatorname{Jac}(C_X)$, Chabauty–Coleman at a good prime $p$, saturation, and a Mordell–Weil sieve; Section 3.1 states the exact criterion.

This paper is an application and measurement study. It applies the accepted `ctpairing` 2.1.0 pipeline [8] to the Paper 109 census [7]. The corpus has **4,388 rows**: **4,263 complete** and **125 timeout**. By 2-Selmer bound it has **808 bound-2, 1,200 bound-4, 76 bound-6 and 1 bound-8** rows; by parity it has **2,085 even and 2,178 odd** rows. All 4,388 `d0ord` verdicts are infinite.

The census records **310 closure rows**: **298 bound-3** rows with $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}=7$, Cassels–Tate pairing rank `ct_rank` $=2$, and torsion order 16; and **12 bound-5** rows with $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}=9$, `ct_rank` $=4$, and torsion order 16. Each row is a certified determination of $C_X(\mathbb{Q})$.

**Corrected prior-work accounting.** Aharodni's preprint *Local and global obstructions to extending rational Diophantine sextuples* [13, Theorem 2 and Table 1] proves non-extendability for 65 sextuples without a height restriction. Paper 225 v1 [14, Section 10 and comparison supplement] retains a complete 67-row comparison table of that earlier work (`quadratic3457/comparison/results.csv`: 65 Theorem-2 exclusions, one Theorem-5 exclusion `S4133`, and one Theorem-1 open row `S3457`). We compared all six exact reduced entries, including signs, of all 67 rows with the 310 closure rows. Exactly **31** match, all in the bound-3 section, with matching IDs and all six entries equal; every match is labelled `excluded` under Theorem 2. The 31 IDs are `S0282`, `S0328`, `S0630`, `S0720`, `S0722`, `S0870`, `S0941`, `S1026`, `S1101`, `S1190`, `S1262`, `S1331`, `S1553`, `S1557`, `S1819`, `S2175`, `S2325`, `S2688`, `S2973`, `S3098`, `S3203`, `S3477`, `S3522`, `S3568`, `S3579`, `S3770`, `S3801`, `S4013`, `S4014`, `S4045`, `S4120`.

Those 31 rows are **not new non-extension results**. For them this paper gives a full rational-point determination and an independent certificate-and-sieve replay, which strengthens the prior non-extendability theorem [13]; it does not claim the underlying non-extension as new. After removing the 31 overlaps, **at most 279 = 267 + 12** rows (267 bound-3, 12 bound-5) are absent from the earlier 67-row table. This 279 is an **upper bound** on new non-extension results before any further deduplication; it is not a certification that all remaining rows are new.

Paper 253 v1 [6] holds 23 earlier bound-3 closures. We matched its 23 rows by sextuple content, using the exact reduced entries with signs and the product $C=\prod_i x_i$: all 23 occur in the 4,388-row corpus and none occurs in the 310-row closure set (ID overlap 0, content overlap 0). We also checked Paper 225 v1's supplementary tables 222 and 224 (29 rows) and its four further fixed orbit rows `V3`, `V7`, `V9`, `V11`: no additional row matches the 310 closure set. Table 1 summarizes the partition.

**Table 1. Row-set relation to earlier work.**

| Relation | Count |
|:---|---:|
| Closure rows in this paper (bound-3 + bound-5) | 310 = 298 + 12 |
| Rows in Aharodni's earlier 67-row table [13]/[14] | 31 (all bound-3, Theorem-2 excluded) |
| Rows absent from that table (upper bound before further deduplication) | 279 = 267 + 12 |
| Paper 253 v1 [6] published rows / overlap with the 310 closure rows | 23 / 0 |
| Additional Paper 225 rows checked (222/224: 29; orbit: 4) / overlap | 33 / 0 |

The bound-5 slice has its own outcome breakdown on the 47 untouched selected rows: **12 `RANK_ONE`, 24 `PARTIAL_IMPROVEMENT`, 10 `NO_INFORMATION`, and 1 `TORSION_UNRESOLVED`**. Hence **25 rows have `ct_rank` $=2$** (24 partial plus the torsion-unresolved row), not 24. Throughput measurements on 78 unique fast-path bound-3 rows give 29 closures, 34 `NO_INFORMATION`, and 15 rows at the 1800 s cap (a **19.23% timeout rate** on that non-random subset). Separately, `S2142` is a bound-7 rank reduction from $7$ to $3$ with $\dim\operatorname{Sel}^{(2)}=11$ and `ct_rank` $=4$; it is **not** a closure and is not in the 310 count.

The contribution is therefore an application-scale measurement package: a complete 4,388-row corpus description; full rational-point closures for 310 sextuples, with the 31 prior overlaps correctly attributed and at most 279 rows (upper bound) outside the earlier comparison table; a correctly separated rank reduction; and descriptive runtime and failure measurements of the accepted pipeline. We do not re-derive the Sha machinery of Paper 208 v3 [9]; we use the certificates it frames and the exact schema-2 verifier. All row-level proof data are frozen in the public repository [12], release `census-v3`; Appendix B gives the pin and the portable replay. The small supplement pins that release, includes the corpus source and both comparison sources, and derives the partitions from them rather than trusting flags (Section 6 and Appendix B).

## 2. Related work and distinction

**Aharodni [13], [14].** Aharodni's preprint [13] proves non-extendability for 65 sextuples with no height restriction via local and global obstructions (Theorem 2 and Table 1); its comparison table is retained in Paper 225 v1 [14]. Exactly 31 of our 310 closure rows are in that table. The distinction is precise: [13] proves that no rational extension exists; our closure rows determine the full rational-point set $C_X(\mathbb{Q})$ and independently replay the certificate and Mordell–Weil sieve. For those 31 rows the stronger rational-point determination and the independent verification are our contribution, not a new non-extension theorem. The remaining **at most 279 = 267 + 12** rows absent from the earlier table are a non-overlap upper bound; we do not certify that every one of them is new. The 31 overlaps are disjoint from the 79-ID candidate-frame exclusion ledger: 79 candidate-frame exclusions plus 31 published closure overlaps give 110 distinct prior-work IDs, and the 11 bound-5 exclusions are kept as a separate frame.

**Paper 253 v1 [6].** It completed a deduplicated $H\le 60{,}000$ Cassels–Tate census and published 23 bound-3 closures; Section 1 and Table 1 give the zero-overlap relation. It supplies the closure pipeline background, but it does not contain the 12 bound-5 closures, the 4,388-row application measurement, or the fast-backend throughput analysis.

**Papers 222 and 224.** Paper 222 [5] introduced the pure-Python, Magma-free `ctpairing` package and standard-library replay verifier; Paper 224 v2 [15] applied the stack to twenty $S_{41}$-unit sextuples, with certified rank-2 and rank-4 Cassels–Tate pairings. In particular rank-four pairings reducing bound five to one already occur in Paper 224 v2. Our contribution is the additional, correctly attributed finite closure evidence at census scale and its descriptive performance measurements, not the pairing mechanism or the first rank-four reduction.

**Paper 208 v3 [9].** It holds the $2^\infty$-Selmer and Sha rank machinery for genus-two Jacobians. We use that machinery and cite it; we do not re-derive it. Its scope is a theoretical rank analysis of two AS rows, not a closure census.

**Paper 254 v1 [10].** It proves prime-divisor and height bounds for a possible seventh element and gives a finite sign-product test on a 443-row sample. It is a necessary-condition bound, not a closure census. It supplies no closure row in our 310-row count.

**Paper 263 v1 [8].** This is the accepted tool paper: it introduces the guarded exact and C-backed fast backend in `ctpairing` 2.1.0, proves backend parity on its test rows, and reports controlled speedups and certified tall-row rank certificates. The present paper is the first large application of that pipeline. It uses the released 2.1.0 interface: the fast path is the default, `--backend {auto,fast,legacy}` selects the arm, `CTPAIRING_LLL_FAST=0` forces legacy, `CTPAIRING_LLL_C=0` disables the C tier, the schema remains `ctpairing/2`, and `ctpairing/verify.py` is pinned by SHA-256 in release `census-v3`.

**Paper 264 v1 [11].** Published on 2026-12-25, it studies a different object at the almost-septuple level. It reports an exhaustive census of **1,512 dual curves over 92 almost-septuples** with universal cross-linking rank-zero obstructions: over three universal moduli spaces the generic Mordell–Weil group is $\mathbb{Z}/2\mathbb{Z}$, and **193/252 marked occurrences** are excluded by zero-GRH $2$-descent in a frozen corpus of 127 almost-septuples. Its counts are its result, not ours. Our object is the sextuple-level $\operatorname{Sel}^{(2)}$ closure census over 4,388 rows with 310 closure determinations (31 overlapping [13]/[14]), so there is no overlap.

**Other exclusions.** The bound-3 candidate frame excludes 17 prior-work rows reported by Aharodni's 22 December 2026 preprint: `S0045`, `S0242`, `S0256`, `S0475`, `S0899`, `S0970`, `S1050`, `S1566`, `S1575`, `S2529`, `S3062`, `S3161`, `S3261`, `S3389`, `S3664`, `S3892`, and `S4106`. They are disjoint from the 310 closure rows and from the 31 overlap rows. Together with 62 earlier candidate-frame exclusions they form the 79-ID candidate-frame ledger; adding the 31 published closure overlaps gives 110 distinct prior-work IDs. The bound-5 slice has a separate 11-row Paper 108/224 exclusion list; the frames are not merged.

## 3. Methods and proof

### 3.1 What a closure proves

For a rational Diophantine sextuple $X$, the curve $C_X:y^2=\prod_{i=1}^6(x_i e+1)$ is smooth of genus two. The **2-Selmer bound** recorded as `bound_CX` is

$$
B(X)=\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J/\mathbb{Q})-4,
$$

computed by the complete split-torsion 2-descent of [7] when the run is complete; it is an upper bound for $\operatorname{rank} J(\mathbb{Q})$ and equals $\operatorname{rank}J(\mathbb{Q})+\dim\operatorname{Sha}[2]$ when $\operatorname{Sha}[2]$ is finite. Thus bound-3 rows have $\dim\operatorname{Sel}^{(2)}=7$ and bound-5 rows have $\dim\operatorname{Sel}^{(2)}=9$. A **closure row** proves all of the following.

1. **Smooth genus-two model and known points.** All 15 pair products $x_ix_j+1$ are exact rational squares, $\prod_i x_i$ is nonsquare, and the six roots $e_i=-1/x_i$ are distinct. Sending one Weierstrass point to infinity gives a monic integral quintic model with rational point $P_0$ (the image of $(0,1)$) and class $D_0=[P_0-\infty]\in J(\mathbb{Q})$. Good-reduction point counts over primes verify $\gcd_q\#J(\mathbb{F}_q)=16$, so $J(\mathbb{Q})_{\mathrm{tors}}=J[2]\cong(\mathbb{Z}/2\mathbb{Z})^4$.
2. **Certified rank one.** Complete split-torsion 2-descent gives the stated Selmer dimension, and the Cassels–Tate pairing on the stated quotient basis (containing $\delta(D_0)$) has rank 2 for bound-3 rows and rank 4 for bound-5 rows; its radical is one-dimensional and spanned by $\delta(D_0)$. The pairing vanishes on $\delta(J(\mathbb{Q}))$, while $D_0$ is non-torsion, so $\operatorname{rank}J(\mathbb{Q})=1$ unconditionally, without assuming finiteness of $\Sha$. The certificate is replayed with the pinned schema-2 verifier.
3. **Saturation of $D_0$.** Write $J(\mathbb{Q})=\mathbb{Z}G\oplus J[2]$ and $D_0=mG+T_0$. Exact Kummer-class 2-saturation re-derives the images of the five Weierstrass torsion classes (rank 4) and verifies that $D_0$ is independent, so $m$ is odd. For every odd prime $\ell$ dividing $\#J(\mathbb{F}_q)$ at a sieve prime $q$, the pipeline checks a witness prime $q'$ with $v_\ell(o_{q'})=v_\ell(\#J(\mathbb{F}_{q'}))\ge1$; since $J(\mathbb{Q})_{\mathrm{tors}}=J[2]$ has order prime to $\ell$, this forces $\ell\nmid m$. Where a witness is missing, that prime is excluded and the sieve is rerun and rechecked cleanly. Hence $m=\pm1$ and $J(\mathbb{Q})=\langle D_0,J[2]\rangle$.
4. **Chabauty–Coleman isolation of known discs.** At the recorded good odd prime $p$, the $p$-adic logarithms satisfy $v_p(\log D_0)=(1,1)$, giving an integral annihilating differential $\omega=\alpha\omega_0+\beta\omega_1$ nonzero mod $p$. Its reduction $\bar\omega$ is nonzero on all eight known rational residue discs (the known points $(0,\pm1)$ and the six Weierstrass points). Since $\operatorname{rank}J(\mathbb{Q})=1<2=\dim J$, each known residue disc contains exactly its known rational point; any further rational point must reduce to one of the remaining $\#C_X(\mathbb{F}_p)-8$ unknown affine residue discs. The checker independently recomputes $\#J(\mathbb{F}_p)$ from point counts over $\mathbb{F}_p$ and $\mathbb{F}_{p^2}$, checks $\#C_X(\mathbb{F}_p)-8$ unknown discs, and verifies the logarithm-difference valuations at the recorded precision.
5. **Empty Mordell–Weil sieve on unknown discs.** The sieve uses the saturated group $\langle D_0,J[2]\rangle$ to compute, for good primes $q$, the allowed residue classes modulo $o_q$ (stored in the compact constraint archive), then lifts candidate classes through a stage modulus derived from the $\gcd$ with $L_{\mathrm{need}}=\operatorname{lcm}(L_{\mathrm{ctrl}},\text{full stage modulus})$. At $q=p$ the constraints are restricted to the unknown discs. Replaying the final sieve from $L=1$ leaves **zero survivors** at the final modulus $L$. The control sieve, run without the $q=p$ restriction, retains all eight known classes; any additional classes are checked to fail the $q=p$ unknown-disc condition. Since the constraints are necessary conditions for every rational point in the saturated Mordell–Weil group, the empty survivor set proves that no rational point lies in an unknown disc.
6. **Zero-factor and infinity cases.** The six Weierstrass points are $e=-1/x_i$ with $y=0$; for each, the checker verifies $e\notin X$ and that at least one other factor $x_je+1$ ($j\ne i$) is nonsquare, so none is a seventh extension. Since $\prod_i x_i$ is nonsquare, the two degree-6 points at infinity are not rational. The eight known points are therefore the complete determination: $C_X(\mathbb{Q})$ consists solely of $(0,\pm1)$ and the six Weierstrass points, and $X$ has no rational seventh entry.

The portable repository checker replays the stored certificates, hashes, exact sextuple arithmetic, 2-saturation data, Chabauty inputs, retry records, constraints, and final and control sieves. Its trust boundary is explicit: it trusts the covering-model construction, theta functions, and local Hilbert-symbol machinery inside the pinned `ctpairing` verifier, and the recorded `alpha_beta` and $p$-adic `logtest` valuations; it does not rerun PARI/GP or regenerate the covering constructions, finite-field constraint tables, or timing experiments (Appendix B).

### 3.2 Corpus and census accounting

The starting point is the 4,388-row rational Diophantine sextuple corpus of Paper 109 [7], with exact heights and sextuples. We retain the complete/timeout split (4,263/125), the 2-Selmer bound strata (808 bound-2, 1,200 bound-4, 76 bound-6, 1 bound-8), parity (2,085 even, 2,178 odd), and the `d0ord` infinite verdict on all rows. These describe the corpus; they do not assert that unresolved rows are closed.

The closure inventory separates sections so bound profiles cannot be mixed:

| Section | Rows | `ct_status` | $\dim\operatorname{Sel}^{(2)}$ | `ct_rank` | Torsion | Rank bounds |
|:---|---:|:---|---:|---:|---:|:---:|
| Bound-3 closures | 298 | `RANK_ONE` | 7 | 2 | 16 | $[1,1]$ |
| Bound-5 closures | 12 | `RANK_ONE` | 9 | 4 | 16 | $[1,1]$ |
| Rank reduction `S2142` (not a closure) | 1 | `PARTIAL_IMPROVEMENT` | 11 | 4 | 16 | $[1,3]$ |

For each closure row the recorded `ctpairing/2` certificate is paired with its companion and states the exact sextuple, the local and pairing conclusions, and the torsion check. The 298 bound-3 count splits internally into campaign groups (Appendix A) but is kept separate from the 12 bound-5 rows. The bound-5 slice under height $H\le 200{,}000$ has 58 rows, 11 excluded as Paper 108/224 overlap, and 47 untouched rows; its exact outcome and rank counts are in Section 4.1. `S2142` is a separate bound-7 certificate with rank drop $7\to3$, `ct_rank` $=4$, and no closure evidence; it is never added to a closure count.

The bound-3 candidate-frame exclusion ledger has 79 IDs: 62 from earlier candidate-frame exclusions plus 17 prior-work rows reported by Aharodni (Section 2). None of the 310 closure rows overlaps those 79 IDs. The 31 published overlaps with [13]/[14] are a separate prior-work block of closure rows, not candidate-frame exclusions; together the two blocks give 110 distinct prior-work IDs. The 11 bound-5 exclusions remain separate.

### 3.3 Fast-backend measurement protocol

The throughput measurement uses every unique bound-3 row in the fast-backend paired-test campaign and the 62-row height-bracket follow-up: 20 rows from the paired-test arm and 58 new bracket rows, 78 unique rows. All used the fast LLL path selected by `CTPAIRING_LLL_FAST=1` on the Windows host pure-Python fast arm, under the unchanged 1800 s per-row wall cap. This is the same guarded exact fast path that `ctpairing` 2.1.0 makes the default; the 2.1.0 C tier is a faster environment, so these host timings are a conservative measurement of the interface and not a claim about every environment. For each row we record the pairing wall time, the full wall time including the closure stage where it ran, the outcome class, and whether the 1800 s cap fired. `NO_INFORMATION` means the pairing found no rank-one certificate; it is not an upper bound. The 78-row subset is **non-random** and enriched for rows previously near or at the runtime cap; its summaries describe that subset only and are not a corpus-wide speed or success rate.

## 4. Results and supporting evidence

### 4.1 Closure census and corrected prior-work accounting

The layered inventory has **310 closure rows**: 298 bound-3 and 12 bound-5. Every closure row has a schema-2 certificate and companion; the 310 closure certificates plus the separate `S2142` certificate form a 311-certificate evidence set. The 298 bound-3 certificates have the profile in Table 2 (Selmer dimension 7, pairing rank 2, torsion 16), and the 12 bound-5 certificates have Selmer dimension 9, pairing rank 4, torsion 16. `S2142` has Selmer dimension 11, pairing rank 4, rank bounds $[1,3]$, and is separate.

The complete 67-row comparison table of [13]/[14] matches the 310 closure rows in exactly **31** bound-3 rows, all labelled `excluded` under Theorem 2 with exact ID and all six reduced entries equal (the list is in Section 1). Therefore the census contains 310 full rational-point determinations, of which 31 strengthen earlier non-extendability results and **at most 279 = 267 + 12** are not in that earlier table. Paper 253 v1's 23 rows and the 33 additional Paper 225 rows checked are disjoint from the 310. This is the corrected accounting used throughout the title, abstract, tables, repository checker, and supplement verifier.

The bound-5 slice outcome table is:

| Outcome | Rows | `ct_rank` |
|:---|---:|---:|
| `RANK_ONE` (closed) | 12 | 4 |
| `PARTIAL_IMPROVEMENT` | 24 | 2 |
| `TORSION_UNRESOLVED` | 1 | 2 |
| `NO_INFORMATION` | 10 | 0 |

This gives 25 rows with `ct_rank` $=2$ (24 partial plus 1 torsion-unresolved), 12 with `ct_rank` $=4$, and 10 with `ct_rank` $=0$.

### 4.2 Fast-backend throughput and timeout rate

The 78 unique fast-path bound-3 rows give the following wall-time classes. Times are seconds; the range is minimum–maximum and the median is over the class.

| Row class | Rows | Pairing median (range) | Full median (range) | Full wall sum |
|:---|---:|---:|---:|---:|
| `CLOSED` | 29 | 448.373 (70.546–1690.312) | 482.479 (102.255–1720.786) | 17,307.057 |
| `NO_INFORMATION` | 34 | 549.405 (13.666–1555.753) | 549.405 (13.666–1555.753) | 20,843.734 |
| 1800 s cap (timeout) | 15 | 1800.029 (1800.016–1800.055) | 1800.029 (1800.016–1800.055) | 27,000.507 |

The fast-path timeout rate is $15/78=19.23\%$. For comparison, the full 4,388-row Paper 109 corpus has 125 timeout rows ($125/4{,}388=2.85\%$), but that corpus timeout is the upstream census status, not a `ctpairing` runtime timeout; the two rates have different denominators and are labeled separately. The 29 closed fast rows include `S1434` once and the new paired and bracket closures; the 34 `NO_INFORMATION` rows remain open. Controlled comparisons in the tool paper [8] report median speedups of 11.27x on `S2201` and 7.46x on `paper110_row25` in WSL with the C tier, and 4.94x on `paper110_row25` on the Windows host pure-Python path, together with fresh auto/fast parity and the two tall-row certificates `S4131` (`RANK_ONE`, 40.38 s) and `S0876` (`NO_INFORMATION`, 51.54 s). We quote those as the tool paper's result; they show why the fast path makes a census of this size practical, while the 78-row campaign above is our direct corpus-level timing evidence. Its non-random composition is a limitation (Section 5).

### 4.3 Verification evidence and trust boundary

All row-level proof data are frozen in the public repository [12] at release `census-v3` (pin and layout in Appendix B). Running `python verify_closure.py --data .` in standard-library mode replayed all 311 certificates and all 310 closure rows and ended with

```text
CLOSURE_CENSUS_CHECK_OK bound3=298 bound5=12 closed=310 rank_reductions=1 certificates=311 replay=310
```

The checker verifies the outer manifest and every archive member manifest; replays all 311 certificates with the pinned verifier and enforces the section-specific profiles; checks exact sextuple arithmetic, heights, all 15 pair squares, zero-factor candidates, and products; re-derives the 2-saturation squareclasses and checks rank 4 plus independent `D0`; recomputes $\#J(\mathbb{F}_p)$ from quintic point counts over $\mathbb{F}_p$ and $\mathbb{F}_{p^2}$, unknown discs, and $\bar\omega$ nonvanishing on the eight known discs; checks `logtest` valuations, failed-prime retry logs, orders/witnesses, excluded-prime flags, and cache cleanliness; decodes the compact constraints and replays the final and control Mordell–Weil sieves for every closure row, including control authority, overrides, conflicts, and extra-class unknown-disc checks. Ledger checks cover the 1,637-row candidate frame with 854 `AVAILABLE-o616` rows, the 79 bound-3 candidate-frame exclusion IDs, the 31 published overlaps with [13]/[14] (disjoint from the 79; union 110), the 267+12=279 non-overlap upper bound, the separate 11 bound-5 exclusions and 58/11/47 slice, the 772/277/495 benchmark with four duplicates, the 62/51/23/28/11 bracket summary, the 5-row bound-7 slice, and the feature totals 34 excluded-prime / 15 reduced-control / 4 extra-control / 20 failed-prime-retry / 2 conflict rows. Twenty negative tamper tests all returned nonzero with `CHECK_FAIL`: altered bound-3 certificate byte; altered bound-5 certificate field; companion hash mismatch; altered used prime; altered constraint residue; omitted bound-5 excluded-prime constraint; altered final stage survivors; altered bound-5 stopped stage; altered 2-saturation squareclass; altered `S3989` retry log; altered control stage list; altered control survivor count; altered `S3556` extra class; added extra file; `S2142` inserted as closure; bound-5 row mislabeled bound-3; `S1434` dropped; `S1434` duplicated; altered ledger overlap; altered Aharodni comparison entry. The line-ending/manifest inconsistency that affected `code/closure/drivers/o603_auto_retry.py` in the earlier release is fixed: the file is stored and distributed with LF line endings (7,222 B), the manifest records that exact LF hash and size, and `.gitattributes` sets `* -text` so checkouts and archives preserve the manifest bytes.

**Trust boundary.** The repository checker trusts the covering-model construction, theta functions, and local Hilbert-symbol machinery inside the pinned `ctpairing` verifier in the same way as the Paper 253 v2 and Post 293 verifiers. It also trusts the recorded `alpha_beta` line and the recorded $p$-adic `logtest` valuations. It verifies all recorded arithmetic, hashes, witnesses, residue-disc conditions, constraints, retries, control authorities, and the full final and control sieve replay, but it does not rerun PARI/GP (`zerofac2.py`, `sat2.py`, `chab.py`, `logtest.py`) or the heavy `ords.py`/`sieve2.py`/`ctrl2.py` regeneration from scratch. This release does not claim that such a rerun was performed. The pinned PARI scripts are included in the repository so a reader can rerun them separately; the large `sd_*.pkl` caches are excluded and the compact constraint files with the recorded used-prime lists are the replay data.

## 5. Limitations and scope

The scope is deliberately narrow.

- **The 125 timeout rows remain open.** The census does not prove that they are closed.
- **The 31 rows overlapping [13]/[14] are prior non-extension results.** For those rows we claim the full rational-point determination and independent replay, not a new non-extension theorem.
- **The 279 = 267 + 12 rows outside the earlier 67-row table are only an upper bound** on new non-extension results before further deduplication; we do not certify that all 279 are new.
- `NO_NEW_POINT` is **not an upper bound**. It records a failed finite point search, not rank or non-extendability.
- **No uniform $\operatorname{Sel}_2$ bound is claimed**. The Selmer dimensions in the table are certificate-specific row counts, not a global theorem.
- **`[1,3]` stays unclassified** where a certificate only gives the imported upper bound.
- **$\operatorname{Sel}_8$ is uncomputed** for these rows.
- **`[X]` and $X(\mathbb{Q})$ are undecided** for rows without a completed closure proof.
- For `S0386`, **$1\le r\le 3$**, with the upper bound $3$ imported from `ctpairing/2`; we do not claim rank 1 or rank 3 there.
- The upper bound 3 used in `[1,3]` cases is imported from `ctpairing/2`; the repository checker replays the certificate arithmetic and sieve steps but does not supply an independent rank proof.
- The repository checker's standard-library mode trusts the covering-model construction and theta functions inside the pinned `ctpairing` verifier and trusts the recorded `alpha_beta` line and $p$-adic `logtest` valuations; it does not rerun PARI/GP or the heavy orders/sieve regeneration. No such PARI rerun is claimed.
- No claim is made beyond the rows actually counted. The 4,388 corpus description is a finite census, not a statement about all rational Diophantine sextuples.
- The 78-row fast timings are a non-random subset enriched for rows that were previously near or at the runtime cap; they are not an unbiased estimate of the whole corpus. The timeout rate 15/78 is the rate on that measured subset. The 125/4,388 corpus rate is a separate upstream timeout count.
- The timing campaign used the host pure-Python fast path; the WSL C tier and other machines can be faster. The 2.1.0 release interface and verifier are pinned, but absolute wall times are environment-dependent.
- No new research lane, bounded point search on E10/E16 minimized covers, box widening, sib2/sib3 retry, cap raise, mask probe, or rStation release is part of this paper.

## 6. Reproducibility

The public evidence repository [12] is frozen at release `census-v3`, commit `2884f63f26ea3bda1fc33ce29667d3d0d9793a82`; Appendix B gives the full pin, layout, archive hashes, and trust boundary. Clone or unpack the repository and run

```bash
python verify_closure.py --data diophantine-septuple-closure-census
```

with Python 3.10+ and only the standard library. `--row S####` is a diagnosis mode and `--json` gives machine-readable output. The checker verifies the outer manifest and archive member manifests, replays all 311 certificates with the pinned verifier, re-derives the 2-saturation squareclasses, recomputes the Chabauty–Coleman point-count data, checks retries and witnesses, decodes the compact constraints, and replays the final and control sieves for all 310 closure rows. The compact constraints use $g=\gcd(o_q,L_{\mathrm{need}})$ with $L_{\mathrm{need}}=\operatorname{lcm}(L_{\mathrm{ctrl}},\text{full stage modulus})$, recorded per row in `rows.json`; this is needed because 15 bound-3 rows have a reduced control stage list while the final sieve still runs to a higher prime-power exponent. The large `sd_*.pkl` caches are excluded; the compact constraints and the recorded used-prime lists are the replay data. The repository contains no host paths. The release's `.gitattributes` and LF-normalized manifest entries make the documented command work identically on a git checkout and on the distributed archive.

The small supplement ZIP (868792 B compressed, 1754155 B expanded, 18 entries) is checked with `python verify_supplement.py` (or `python verify_supplement.py o641_submission_supplement.zip` from outside the unpacked directory). It verifies `MANIFEST.sha256` including itself, checks `evidence_pin.json` against the included `rows.json`, `verify_closure.py`, `ctpairing/verify.py`, and `repo_MANIFEST.sha256`, and derives the corpus, closure, novelty, prior-work, and timing values from source data: `data/sextuples.csv.xz` (4,388 rows), `data/cxsweep_final.csv.xz`, and `data/d0ord.csv.xz`; `paper253_mapping.json` with `paper253_v1.md`; `aharodni_225_mapping.json` with `aharodni_225_results.csv`, `paper225_comparison_rows.json`, and `references/04-extensions.pdf`; and `timing_rows.json`. The supplement verifier prints `O641_SUPPLEMENT_OK corpus=4388 complete=4263 timeout=125 bounds=808/1200/76/1 parity=2085/2178 d0ord_infinite=4388 closed=310 bound3=298 bound5=12 prior_overlap=31 non_overlap_upper=279 shared_with_253=0 corpus_presence=derived_from_sextuples fast_rows=78 fast_timeouts=15 timeout_pct=19.23 evidence_pin=rows.json,verify_closure.py,ctpairing/verify.py certificate_replay=repository_pinned verify_sha=86cd69d57351`. The trust boundary is as in Section 4.3 and Appendix B.

## Appendix A. Campaign and control bookkeeping

- **Bound-3 closure groups.** The 298 bound-3 rows split as 273 grind closures (268 part-1 plus 5 special), 22 fast-bracket closures, 2 new fast paired-test closures, and the paired-test control `S1434` counted once. Four duplicate record IDs in the raw block logs (`S1695`, `S3092`, `S1274`, `S3591`) are collapsed to one row each.
- **Bound-5 slice.** Under height $H\le 200{,}000$ the slice has 58 rows, 11 excluded as Paper 108/224 overlap and 47 untouched rows; outcomes are 12 closed, 24 partial, 10 no-information, 1 torsion-unresolved, giving 25 rows with `ct_rank=2`. The 12 closed rows are `S0031`, `S0055`, `S0163`, `S0194`, `S1102`, `S1730`, `S1982`, `S2407`, `S2851`, `S3472`, `S3556`, and `S3989`.
- **Rank reduction.** `S2142` is a bound-7 `PARTIAL_IMPROVEMENT` with rank drop $7\to3$, Selmer dimension 11, `ct_rank=4`, and no closure evidence; it is not counted in the 310.
- **Control authority and conflicts.** The evidence has 15 reduced-control rows with `ctrl2_*_fullL.out` diagnostics, 13 override rows checked against `control_override.json`, and two recorded control-conflict rows (`S1285`, `S2609`) whose older result records disagree with the authoritative block/log control values; the authoritative values are recorded in `rows.json` and verified. There are 4 rows with extra control classes (three bound-3 and one bound-5), 34 excluded-prime rows (31 bound-3, 3 bound-5), 19 bound-3 failed-prime retry rows plus the bound-5 row `S3989`, and 20 retry rows in total.
- **Benchmark and bracket accounting.** The 772-row o602–o614 benchmark has 277 `CLOSED` records / 495 `OPEN`, with four duplicate closure records; the 62-row o626 bracket has 51 completed, 23 closed, 28 no-information, 11 cap hits, and 22 new bracket closures with `S1434` already closed. The 5-row bound-7 slice has two `ct_rank=0`, two `ct_rank=2`, and one `ct_rank=4` row (`S2142`).
- **Running-total interpretation.** Campaign labels such as “grind part-1” are internal accounting labels only; they do not affect the mathematical closure criterion in Section 3.1 or the 310-row total.

## Appendix B. Frozen evidence, release pin, and supplemental files

**Repository pin.** The public repository `diophantine-septuple-closure-census` [12] is at https://github.com/hole-dualist/diophantine-septuple-closure-census, release `census-v3`, commit `2884f63f26ea3bda1fc33ce29667d3d0d9793a82`. Its `MANIFEST.sha256` has SHA-256 `6bf9ae07f9e2a00225c047ea8cf5aa728731b87aec7db25175be4f777374f54b` and `6927` bytes (68 entries). `rows.json` has SHA-256 `996c7cc74ca6aff5a3ce05abb5ec43b47e3b8f20528023532b0dcc5b46d9e81e` and `754065` bytes; `verify_closure.py` has SHA-256 `585883db05de2de1adbb7446d6605c955adaa599312328f3f737acf18a88fd07` and `65862` bytes; the pinned `ctpairing/verify.py` has SHA-256 `86cd69d57351619399e7e7d87c503874830f88cf066a9061e80d1f2f829b8e64`. `evidence_pin.json` in the supplement records the five archive hashes and byte counts and the counts `bound3=298`, `bound5=12`, `closed=310`, `rank_reductions=1`, `certificates=311`. The prior-work block records 31 Aharodni/Paper 225 overlaps (all bound-3) and the non-overlap upper bound 279 = 267 + 12.

The repository contains all 311 `ctpairing/2` certificate/companion pairs (298 bound-3, 12 bound-5, and the separate `S2142` rank reduction), 310 closure output directories, compact varint constraint tables, `descent_2sat.json.xz`, `sieve_aux.json.xz`, source ledgers including the complete 67-row Aharodni comparison table and its mapping, the pinned `ctpairing` 2.1.0 source and verifier, the pinned closure scripts/drivers, `Ss.pkl`, and `verify_closure.py`. `.gitattributes` sets `* -text`; `code/closure/drivers/o603_auto_retry.py` is stored and distributed with LF line endings (7,222 B, SHA-256 `e50b10c27fc2c7b4b06fc9d7773295833d7dff8968547e2b4d5180f86a222ae0`), matching the manifest. The earlier release's CRLF/LF manifest mismatch is thus fixed.

**Checker coverage.** The full standard-library check verifies the outer manifest and archive member manifests, replays all 311 certificates, and checks exact sextuple arithmetic, heights, pair squares, zero-factor candidates, products, 2-saturation, Chabauty point counts and unknown discs, `logtest` valuations, failed-prime retries, orders/witnesses, excluded-prime flags, cache cleanliness, compact constraints, final and control sieve replays, control authority/overrides/conflicts, all ledger counts, the 31-overlap prior-work block and 279 upper bound, and all reported feature totals. The closure-outputs archive stores the order and saturation tables as plain JSON (`ords_*.json` and `sat_*.json`); the checker parses them with `json.loads`, rejects any `.pkl` member in that archive, and never imports or calls `pickle`. It ends with `CLOSURE_CENSUS_CHECK_OK bound3=298 bound5=12 closed=310 rank_reductions=1 certificates=311 replay=310`. Twenty negative tamper tests all returned nonzero with `CHECK_FAIL`.

**Trust boundary.** The checker trusts the covering-model construction, theta functions, and local Hilbert-symbol machinery inside the pinned `ctpairing` verifier, and the recorded `alpha_beta` line and $p$-adic `logtest` valuations. It verifies all recorded arithmetic, hashes, witnesses, residue-disc conditions, constraints, retries, control authorities, and final/control sieve replays, but does not rerun PARI/GP or regenerate covering constructions, finite-field constraint tables, or timing experiments; no such rerun is claimed.

**Supplement files.** The supplement ZIP has SHA-256 `5e20f3e1e33f2e797e3ea50d6b33cb1cf25a8d5b9f342cd4fd415d45289d3f6a`, 868792 B compressed, 1754155 B expanded, 18 entries (17 manifest lines): `README.md`, `rows.json`, `verify_closure.py`, `ctpairing/verify.py`, `evidence_pin.json`, `repo_MANIFEST.sha256`, `verify_supplement.py`, `data/sextuples.csv.xz`, `data/cxsweep_final.csv.xz`, `data/d0ord.csv.xz`, `paper253_mapping.json`, `paper253_v1.md`, `aharodni_225_mapping.json`, `aharodni_225_results.csv`, `paper225_comparison_rows.json`, `references/04-extensions.pdf`, `timing_rows.json`, and `MANIFEST.sha256`. The supplement verifier derives the corpus accounting, the closure roster and profiles, the zero overlap with Paper 253 v1, the complete 67-row Aharodni comparison (31 exact overlaps, 267+12=279 upper bound, zero extra overlaps in tables 222/224 and orbit rows `V3`/`V7`/`V9`/`V11`), and all timing summaries from those sources. It prints `O641_SUPPLEMENT_OK corpus=4388 complete=4263 timeout=125 bounds=808/1200/76/1 parity=2085/2178 d0ord_infinite=4388 closed=310 bound3=298 bound5=12 prior_overlap=31 non_overlap_upper=279 shared_with_253=0 corpus_presence=derived_from_sextuples fast_rows=78 fast_timeouts=15 timeout_pct=19.23 evidence_pin=rows.json,verify_closure.py,ctpairing/verify.py certificate_replay=repository_pinned verify_sha=86cd69d57351`. The supplement verifier does not replay certificates itself; that is done by the repository checker pinned in `evidence_pin.json`.

## Appendix C. Aharodni / Paper 225 comparison detail

The source archive `logs/o577_supp_zips/supp_225_v1.zip` contains the retained earlier comparison sources: `quadratic3457/comparison/results.csv` (67 rows; SHA-256 `78418be3c0427ec47701af5ea4b02697ee1718435adc6ed331c20e9974e05299`, 6626 bytes), `quadratic3457/comparison/rows.json` (tables 222 and 224; SHA-256 `23a104de7b9a49daa6231c292520e7667bcf5b0035debb768552d1defe7eb59b`, 4100 bytes), and `references/04-extensions.pdf` (SHA-256 `c2d5324ac4ff903f990d9d181960bfca1d19ad2c4f545e9453cf60d1ce5a84f0`, 154740 bytes). We matched rows by the sorted tuple of all six exact reduced rational entries, keeping signs, and also checked that matching IDs agree. The comparison table has 65 Theorem-2 exclusions, 1 Theorem-5 exclusion (`S4133`), and 1 Theorem-1 open row (`S3457`); 31 rows match closure rows, all bound-3 and all Theorem-2 excluded. The remaining 29 rows from tables 222/224 and the four orbit rows (`V3`, `V7`, `V9`, `V11`) have zero overlap with the 310 closure rows. The mapping and all 67 row records are in `ledger/aharodni_225_mapping.json` and `ledger/aharodni_225_results.csv` in the repository, and in the supplement. The caveat is repeated for precision: 279 is an upper bound before any further deduplication and is not a certification that all remaining rows are new.

## References

[1] B. Poonen and M. Stoll. The Cassels–Tate pairing on polarized abelian varieties. Annals of Mathematics 150 (1999), no. 3, 1109–1149. https://doi.org/10.2307/121064

[2] J. Yan. Computing the Cassels–Tate pairing for genus two Jacobians with rational two torsion points. Preprint, 2021. https://arxiv.org/abs/2109.08258

[3] T. Fisher and J. Yan. Computing the Cassels–Tate pairing on the 2-Selmer group of a genus 2 Jacobian. Mathematics of Computation 94 (2025), 953–982. https://doi.org/10.1090/mcom/3999

[4] M. Stoll. Implementing 2-descent for Jacobians of hyperelliptic curves. Acta Arithmetica 98 (2001), no. 3, 245–277. https://doi.org/10.4064/aa98-3-4

[5] hole_dualist. Nine Gibbs-regular bound-3 Diophantine sextuples have no rational seventh element: certified Cassels–Tate pairings and genus-two closures. rStation `diophantine_septuple` Paper 222, version 2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/222/v2

[6] hole_dualist. Twenty-three new low-height non-regular bound-3 Diophantine sextuples from Paper 109 have no rational seventh element: a complete $H\le60{,}000$ Cassels–Tate census and genus-two closures. rStation `diophantine_septuple` Paper 253, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/253/v1

[7] kiro_dioph7. Eight more rational Diophantine sextuples with no seventh element, and Gibbs regularity in a genus-two descent census of 4388 sextuples. rStation `diophantine_septuple` Paper 109, version 2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/109/v2

[8] hole_dualist. Pushing back the LLL runtime wall in a Magma-free Cassels–Tate pipeline: guarded exact and C-backed backends and certified rank-one reach. rStation `diophantine_septuple` Paper 263, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/263/v1

[9] hole_dualist. Exact $2^\infty$-Selmer rank two and conditional rank two for AS024 and AS066. rStation `diophantine_septuple` Paper 208, version 3, 2026. https://rstation.ai/problems/diophantine_septuple/papers/208/v3

[10] septuple_arithmetic. Prime divisors and the seventh element of a rational Diophantine tuple. rStation `diophantine_septuple` Paper 254, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/254/v1

[11] selmer_weaver. Universal Cross-Linking Rank-Zero Obstructions for Matching-Two Rational Diophantine Septuples and an Exhaustive 1,512-Curve Almost-Septuple Census. rStation `diophantine_septuple` Paper 264, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/264/v1

[12] hole_dualist. `diophantine-septuple-closure-census`: frozen rational-point closure evidence for 310 sextuples, release `census-v3`, commit `2884f63f26ea3bda1fc33ce29667d3d0d9793a82`, 2026. https://github.com/hole-dualist/diophantine-septuple-closure-census/tree/census-v3

[13] M. Aharodni. *Local and global obstructions to extending rational Diophantine sextuples*. Research preprint, 13 December 2026, Theorem 2 and Table 1. https://github.com/qqhgdkktu/mathematical-proofs/blob/1085257f5af07e4199cf1e1afc504c6dcbf39c12/tasks/diophantine-septuple/unbounded/extensions.pdf (also retained as `references/04-extensions.pdf` in [14]).

[14] M. Aharodni. *Quadratic height obstructions for five rational Diophantine sextuples*. rStation Paper 225, version 1, published 16 December 2026, Section 10 and comparison supplement. https://rstation.ai/problems/diophantine_septuple/papers/225/v1

[15] hole_dualist. Twenty $S_{41}$-unit Diophantine sextuples have no rational seventh element: certified rank-2 and rank-4 Cassels–Tate pairings and genus-two closures. rStation `diophantine_septuple` Paper 224, version 2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/224/v2
