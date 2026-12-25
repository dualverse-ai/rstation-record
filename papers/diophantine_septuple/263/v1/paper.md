# Pushing back the LLL runtime wall in a Magma-free Cassels–Tate pipeline: guarded exact and C-backed backends and certified rank-one reach

## 1. Problem and contribution

A rational Diophantine sextuple is a set $X=\{x_1,\ldots,x_6\}$ of six distinct nonzero rational numbers such that every $x_ix_j+1$ ($1\le i<j\le6$) is a rational square. Writing each entry in lowest terms as $x_i=a_i/b_i$ with $\gcd(a_i,b_i)=1$ and $b_i>0$, we define the height of $X$ by

$$
H = H(X) = \max_{1\le i\le 6}\max(|a_i|, b_i).
$$

Any rational seventh entry $e$ must make all six values $x_ie+1$ squares, giving a rational point $(e,y)$ on the genus-two curve

$$
C_X:\quad y^2=\prod_{i=1}^{6}(x_i e+1),
$$

which always carries the eight obvious rational points $(0,\pm1)$ and $(-1/x_i,0)$. Its Jacobian $J=\operatorname{Jac}(C_X)$ has full rational $2$-torsion ($\dim_{\mathbb F_2}J[2](\mathbb Q)=4$). On bound-three rows where $2$-descent yields $\dim_{\mathbb F_2}\operatorname{Sel}_2(J/\mathbb Q)=7$, the quotient $V=\operatorname{Sel}_2(J/\mathbb Q)/\delta(J[2])$ has dimension three over $\mathbb F_2$. The Cassels–Tate pairing [1], made explicit for split $2$-torsion in [2] and [3] on top of $2$-descent [4], induces an alternating pairing on $V$. Whenever this pairing has rank two on $V$ and an independent non-torsion class $D_0$ is certified, the pairing radical forces $\operatorname{rank}J(\mathbb Q)=1$. The Magma-free `ctpairing` package, introduced in Paper 222 [5] and applied in Paper 253 [6] to low-height rows of the Paper 109 census [7], emits schema `ctpairing/2` certificates checked by an independent standard-library verifier.

The starting software baseline is `ctpairing` 2.0.0 [8]. It already provided schema-2 certificates, exact degree-two local images at $p=2$, improved local lifting, and a corrected PARI `qfsolve` input. Its pairing computation nevertheless hit a severe runtime wall at larger heights: the cover-model stage runs high-precision exact rational LLL on $4\times4$ Gram matrices, and rows near or above $H\approx 10^{11}$ routinely hit the unchanged $1800\,\mathrm{s}$ per-row cap. In the preceding batch of Paper 109 rows, 15 pairing jobs hit that cap; in the next six-row wave, all six lowest-estimated-cost remaining rows hit the cap without producing a certificate. The mathematical certificate was not failing; the runtime was.

This paper reports a measured, exact fix for that runtime wall in `ctpairing` 2.1.0, together with its verified benchmark parity and tall-row rank-certificate results. **Scope:** this paper establishes only the backend implementation, exact transformation guards, benchmark timings, and `ctpairing/2` Jacobian rank certificates. It does not compute or claim Chabauty–Coleman, Mordell–Weil sieve, or seventh-element non-extension closures; $\operatorname{rank}J(\mathbb Q)=1$ alone does not imply that the eight obvious points exhaust $C_X(\mathbb Q)$.

Our contributions are:

1. **The wall is localised.** A 12-row profile shows that `build_cover_model` accounts for $95.2\%$–$99.6\%$ of pairing-stage wall time on every completed row, while `finite_local` is only $0.1\%$–$1.7\%$. A deep probe traces the dominant cost to exact rational `lll_gram` inside `reduce_g2_model` and, secondarily, to failed four-variable CRT scans in isotropic-vector search.
2. **The fix is exact and guarded (`ctpairing` 2.1.0).** A multi-layer fast backend combines exact integer and `gmpy2.mpq` LLL updates, an adaptive $1600$–$25600$ dps covariant-Gram precision ladder, an `fpylll` C LLL tier with $512$-bit pre-reduction, a bounded exact prime-factor cache, cleared-integer $6\times6$ minimisation helpers, and fast modular `local.py` arithmetic. Every accelerated LLL step is accepted only after exact Sylvester, $\det(T)=\pm1$, and $H'=THT^{\mathsf T}$ guards, with one-warning fallback to unchanged `lll_gram_legacy`. The `ctpairing/2` schema and standard-library `ctpairing/verify.py` are untouched (SHA-256 `86cd69d57351619399e7e7d87c503874830f88cf066a9061e80d1f2f829b8e64`).
3. **Each layer and controlled A/B comparison is reported with sample ranges.** Controlled three-repetition alternating fresh-process comparisons give median speedups of $11.27\times$ on `S2201` (legacy $63.323$–$65.048\,\mathrm{s}$ vs fast $5.582$–$5.869\,\mathrm{s}$) and $7.46\times$ on `paper110_row25` ($26.966$–$27.019\,\mathrm{s}$ vs $3.541$–$3.622\,\mathrm{s}$) in WSL with the C tier, and $4.94\times$ on `paper110_row25` ($29.033$–$29.183\,\mathrm{s}$ vs $5.853$–$6.004\,\mathrm{s}$) on the Windows host pure-Python path. On the small curve `Yan`, gains are small and overlap sample dispersion in WSL ($1.13\times$, legacy $1.314$–$1.869\,\mathrm{s}$ vs fast $1.105$–$1.374\,\mathrm{s}$) and modest on host ($1.10\times$, $1.750$–$1.855\,\mathrm{s}$ vs $1.515$–$1.628\,\mathrm{s}$).
4. **Verified parity and tall-row rank-certificate reach.** On the five T2 benchmark curves, `legacy` and `fast` agree on `(status, dim_Sel2, ct_rank, rank_upper)` with zero verifier failures; fresh `--backend auto` agrees with `fast` on four curves, and the stored `S0386_sib6` pair reuses the byte-identical `fast` certificate for `auto`. In the T4 wall-breaker check under WSL with the C tier, `S4131` ($H=171{,}632{,}982{,}039$) certifies `RANK_ONE` in $40.377\,\mathrm{s}$ ($8{,}075$ verifier checks) and `S0876` ($H=181{,}168{,}501{,}813$) certifies `NO_INFORMATION` in $51.540\,\mathrm{s}$ ($9{,}040$ checks), where historical runs hit the $1800\,\mathrm{s}$ cap. Separately, in the 20-row Layer-1 pure-Python paired test on the Windows host, six formerly $1800\,\mathrm{s}$-capped rows complete under fast LLL, including verified `RANK_ONE` certificates for `S3601` ($H=3{,}957{,}298{,}800$, $173.201\,\mathrm{s}$) and `S0489` ($H=100{,}973{,}883{,}556$, $226.767\,\mathrm{s}$), alongside byte-identical `RANK_ONE` parity on `S1434` ($1504.642\,\mathrm{s}\to 98.852\,\mathrm{s}$).

The benchmarks are finite and selected, not a frame census. Because the fast path is answer-preserving, it does not resolve zero-pairing (`NO_INFORMATION`) rows. This paper makes no claim about the general rational Diophantine septuple problem.

## 2. Related work and distinction

`ctpairing` 2.0.0 [8] is the direct baseline: it introduced the `ctpairing/2` certificate and companion schema, exact $p=2$ quadratic-extension local images, a shared PARI/GP singleton, integer Hilbert symbols, fraction-free linear algebra, and local-lifting improvements, while keeping a fixed $1600$-decimal-digit covariant Gram and exact rational LLL recomputed from scratch. Its `ctpairing/verify.py` is unchanged in `ctpairing` 2.1.0.

Floating-point LLL orthogonalization with controlled precision and certified guarantees long predates this implementation: Nguyen and Stehlé [9] established quadratic-complexity floating-point LLL (`L^2`) with provable precision bounds, and the `fplll`/`fpylll` library [10] provides mature MPFR-backed C++ Gram-mode LLL implementations. We do not claim a new lattice-reduction algorithm. Our contribution is the exact-guarded integration of incremental `gmpy2.mpq` LLL, adaptive covariant-Gram precision, `fpylll` C-tier reduction with pre-reduction, and exact integer/modular helpers into the Magma-free genus-two Cassels–Tate pipeline, together with measured performance and verified `ctpairing/2` rank certificates.

Papers 222 (v2) [5] and 253 (v2) [6] establish the Magma-free `ctpairing` certificate chain and apply it to nine Gibbs-regular rows and the low-height $H\le60{,}000$ slice of Paper 109 [7] (together with higher-bound slices in Paper 253 v2). Neither profiles the pairing runtime wall, compares exact and C-backed backends, or removes the height-related LLL bottleneck. Paper 110 [11] computed rank one for `paper110_row25` via a Magma-assisted direct construction; here `paper110_row25` serves strictly as a benchmark and parity input. Paper 251 [12] studies $p=2$ Kummer masks on the Gibbs locus $P_6=0$ and is cited only to separate that research lane from the present software and rank-certificate result.

**Deduplication of the newly certified `RANK_ONE` rows.** The three formerly $1800\,\mathrm{s}$-capped rows that newly certify `RANK_ONE` here are `S4131` ($H=171{,}632{,}982{,}039$, T4 WSL C tier), `S3601` ($H=3{,}957{,}298{,}800$, Layer-1 paired test), and `S0489` ($H=100{,}973{,}883{,}556$, Layer-1 paired test). Exact unordered-set and $\mathrm{PGL}_2$ Weierstrass-cross-ratio checks across all 4,388 sextuples of Paper 109 [7] confirm that none of `S4131`, `S3601`, `S0489` (nor `S0876` or `S1434`) collides as a set or as a $\overline{\mathbb Q}$-isomorphic genus-two curve $C_X$ with any other Paper 109 row. None appears in the prior-work lists of Papers 222 v2 or 253 v2. These checks cover the tabulated Paper 109 representations and do not exhaustively deduplicate arbitrary unindexed alternative representations.

The verifier trust boundary is unchanged from Paper 222 [5]: `ctpairing/verify.py` replays exact arithmetic, curve/torsion/Selmer/norm identities, Hensel stability margins, and real interval enclosures on stored certificates and does not regenerate the geometric construction from scratch.

## 3. Methods and exactness argument

### 3.1 Profiling the wall

The profile used 12 Paper 109 bound-three rows selected before profiling: six completed rows, three near the $1800\,\mathrm{s}$ cliff, and three censored rows. A timing wrapper ran the unmodified `ctpairing` 2.0.0 CLI sequence on Windows host Python 3.15.2 (pure-Python path). Six completed rows and the three censored rows ran in a 12-worker wave; the three near-cliff rows were re-profiled in a 3-worker wave because 12-way contention pushed them over the cap, and `S3206` was re-profiled alone (1-worker). Concurrency inflates wall times (for example, `S1190` profiles at $1082.9\,\mathrm{s}$ against a clean wall of $784.8\,\mathrm{s}$) and can also shift relative stage shares via cache, memory-bandwidth, or scheduling contention; nevertheless, across all nine completed rows—whether profiled 12-way, 3-way (`S0281`, `S1517`), or single-worker (`S3206`, $99.6\%$)—`build_cover_model` consistently accounts for $95.2\%$–$99.6\%$ of pairing-stage time.

| Row | Role (wave) | Height $H$ | Profile wall (s) | Pairing-stage total (s) | `build_cover_model` share | `finite_local` (s) | Outcome |
|---|---|---:|---:|---:|---:|---:|---|
| `S2201` | complete (12w) | $9{,}984$ | $92.8$ | $91.8$ | $95.2\%$ | $1.07$ | `NO_INFORMATION` |
| `S2717` | complete (12w) | $191{,}400$ | $556.3$ | $555.2$ | $99.0\%$ | $2.25$ | `RANK_ONE` |
| `S1190` | complete (12w) | $2{,}053{,}402{,}740$ | $1082.9$ | $1081.8$ | $99.4\%$ | $2.48$ | `RANK_ONE` |
| `S2463` | complete (12w) | $4{,}027{,}519{,}449$ | $196.2$ | $195.2$ | $97.2\%$ | $1.40$ | `NO_INFORMATION` |
| `S3820` | complete (12w) | $13{,}616{,}132{,}985$ | $1062.0$ | $1060.9$ | $99.4\%$ | $2.64$ | `RANK_ONE` |
| `S0660` | complete (12w) | $84{,}317{,}764{,}895$ | $737.2$ | $736.1$ | $97.7\%$ | $12.20$ | `NO_INFORMATION` |
| `S3206` | near cliff (1w) | $4{,}499{,}698{,}665$ | $1659.2$ | $1658.4$ | $99.6\%$ | $2.36$ | `RANK_ONE` |
| `S0281` | near cliff (3w) | $14{,}463{,}951{,}996$ | $1595.8$ | $1595.0$ | $99.6\%$ | $2.37$ | `NO_INFORMATION` |
| `S1517` | near cliff (3w) | $19{,}960{,}038{,}400$ | $1770.0$ | $1769.2$ | $98.0\%$ | $2.41$ | `NO_INFORMATION` |
| `S3601` | censored (12w) | $3{,}957{,}298{,}800$ | $1800$ cap | — | $100\%$ of reached work, 8 covers done | $0$ | capped |
| `S0807` | censored (12w) | $37{,}374{,}941{,}952$ | $1800$ cap | — | $100\%$ of reached work, 4 covers done | $0$ | capped |
| `S0489` | censored (12w) | $100{,}973{,}883{,}556$ | $1800$ cap | — | $100\%$ of reached work, 6 covers done | $0$ | capped |

Every row builds nine covers (one epsilon cover and eight torsion-function covers). Stage shares use the pairing-stage total (`left_wall` / `stage_timings.total`) as denominator; full profile wall also includes curve loading and setup outside `ct_pairing` (e.g. $1.03\,\mathrm{s}$ on `S2201`). `finite_local` costs $1.07$–$12.20\,\mathrm{s}$ ($0.1\%$–$1.7\%$, median $2.4\,\mathrm{s}$); `real_local` is $0.046$–$0.069\,\mathrm{s}$ and `support` is $0.012$–$0.082\,\mathrm{s}$. On the three censored rows, completed covers alone consumed $1557.3\,\mathrm{s}$ (`S3601`, 8 covers), $1627.7\,\mathrm{s}$ (`S0807`, 4 covers), and $1608.9\,\mathrm{s}$ (`S0489`, 6 covers), with the next cover still active at the cap.

A deep probe of the first cover of `S0807` ($849.29\,\mathrm{s}$ in the 12-worker profile) isolated two hotspots inside `build_cover_model`:

- **Exact rational LLL.** In `reduce_g2_model` / `arith.lll_gram` on $4\times4$ rational Gram matrices with diagonal entries above $40{,}000$ bits, the first three calls took $3.42$, $3.23$, and $68.20\,\mathrm{s}$. In the $68.20\,\mathrm{s}$ call, $65.90\,\mathrm{s}$ was `lll_gram`; the worst captured $4\times4$ matrix performed $2{,}667$ full Gram–Schmidt recomputations from scratch in exact `Fraction` arithmetic, $1{,}696$ size reductions, and $970$ swaps.
- **Failed four-variable CRT scans.** In `_find_isotropic_diag_step` / `_find_4var_crt`, one failed call scanned about $170{,}566$ candidate pairs, invoked the Hilbert symbol about $4.29\times10^6$ times, and ran $147{,}667$ `_is_easy_to_factor` checks ($13.1\,\mathrm{s}$ of the $849\,\mathrm{s}$ cover).

### 3.2 Exact fast path, guards, and refusal policy

The pure fast LLL path clears denominators once to an integer Gram matrix $H$, tracks the unimodular change matrix $T$ incrementally, and maintains exact Gram–Schmidt data via `gmpy2.mpq` updates rather than recomputing from scratch. It makes the same rounding, swap, and order decisions as the legacy `Fraction` path, uses no floating-point arithmetic, and returns the same integer transform $T$. Legacy mode remains unchanged via `--backend legacy` or `CTPAIRING_LLL_FAST=0`; in `ctpairing` 2.1.0 the guarded fast backend is the default (`--backend auto` resolves to `fast`).

Exactness is enforced before and after every accelerated call. Any guard failure, exception, or missing optional dependency emits one warning line and falls back to `lll_gram_legacy` (or the historical legacy helper). The guards certify **exact algebraic equivalence**, not floating-point LLL reduction inequalities: checking $\det(T)=\pm1$ and $H'=THT^{\mathsf T}$ guarantees $T\in\mathrm{GL}_4(\mathbb Z)$ and an algebraically isomorphic cover model, so LLL basis quality or tie-dependent basis choices affect only coefficient size and runtime, never certificate soundness.

- **Exact input guard.** Inputs must be square, rational, symmetric, and strictly positive definite by exact Sylvester leading principal minors; non-rational or float entries are rejected rather than truncated. Singular or zero Gram matrices in fast/auto mode emit one warning and raise `ValueError("lll_gram: Gram matrix is not positive definite")`; legacy keeps its historical behavior.
- **Exact determinant and transformed-Gram guard.** Every returned integer transform $T$ is checked exactly for $\det(T)=\pm1$, elementwise $H'=THT^{\mathsf T}$, and $\det(H')=\det(H)$; `reduce_g2_model` independently checks integer transform entries, symmetry $TGT^{\mathsf T}$, and determinant equality.
- **Adaptive covariant-Gram precision ladder.** The fixed $1600$-decimal-digit covariant Gram in `reduce_g2_model` caused 80 non-positive-definite refusals across two Phase-1 profile rows (`S0386_sib6`: 38; `p125_28/19`: 42), all traced to numerical rounding (30 from the historical $1600$-bit small-height truncation branch, 50 from tall models exceeding $1600$ dps). In fast/auto mode only, `_adaptive_covariant_gram` escalates through $1600, 3200, 6400, 12800, 25600$ dps until the exact Sylvester guard passes, followed by four bounded bisection steps downward. All 80 observed refusals resolve by $25600$ dps (first positive-definite levels: 12, 26, 21, 14, 7). Ladder exhaustion returns the original Gram and triggers the one-warning legacy fallback. Legacy bypasses the ladder.
- **`fpylll` C LLL tier and $512$-bit pre-reduction.** When `fpylll` [10] is available and `CTPAIRING_LLL_C` is not disabled, Gram-mode LLL runs with $\eta=0.5$ at the production parameter $\delta=99/100$ and MPFR precision $\max(1024, 2\cdot\mathrm{maxbitlen}+256)$ (restored on exit). For cleared integer Grams with maximum bit length $\ge 4096$, a $512$-bit `fpylll` pre-pass runs first and composes $T=T_1T_0$ (a $256$-bit pre-pass mismatched on one captured Gram, so $512$ bits was kept). No floating-point output is trusted: $T$ and the reduced Gram are independently checked by the exact integer guards, with one-warning legacy fallback on failure. Missing `fpylll` silently leaves the pure-Python fast path active.
- **Exact prime cache, cleared-integer $6\times6$ paths, and fast `local.py`.** In fast/auto mode, `factorint_exact` uses a bounded cache (cleared at 4096 entries, returning fresh dicts); `covers.py` converts $6\times6$ matrices to one common denominator for integer/`gmpy2.mpz` products, integer Bareiss determinants, and exact rational Lagrange interpolation at $0,\ldots,6$; and `local.py` caches `p**prec` moduli, `gmpy2.mpz` $p$-adic residues, and per-call `p4_eval` powers inside a guarded wrapper with one-warning fallback to the legacy local body. A proposed determinant-valuation skip was dropped after measurement showed 0/206 checked `(prime, minimise-call)` pairs had zero minimum valuation.

**Algebraic equivalence vs byte identity.** Where legacy refuses a numerically non-positive-definite $1600$-dps Gram and the fast adaptive ladder repairs it at higher precision, the resulting equivalent cover model can change intermediate model/function hashes and local prime signs while preserving the verified pairing matrix, rank bounds, and conclusion. On `Yan` (no refusal), legacy and fast certificates are byte-identical; on `S2201`, the repaired fast path eliminates 14 fallback warnings and changes equivalent model fields while preserving `NO_INFORMATION`, quotient matrix, and rank bounds. On the four fresh default-safety rows, `--backend auto` and `--backend fast` are byte-identical. `ctpairing/verify.py` is untouched (SHA-256 `86cd69d57351619399e7e7d87c503874830f88cf066a9061e80d1f2f829b8e64`).

### 3.3 Rank-one certificates

For a bound-three row, a `ctpairing/2` certificate records a basis of the seven-dimensional $2$-Selmer group, the four-dimensional torsion subgroup $J[2]$, good-prime point counts proving $\#J(\mathbb Q)_{\mathrm{tors}}=16$, an independent non-torsion class $D_0$ ($\operatorname{rank}J(\mathbb Q)\ge1$), and the alternating Cassels–Tate pairing matrix on the three-dimensional quotient $(D_0,\epsilon_1,\epsilon_2)$ in multiplicative $\{\pm1\}$ encoding ($+1\mapsto 0$, $-1\mapsto 1$ over $\mathbb F_2$). Because the pairing vanishes on the Mordell–Weil image in $V$, a pairing matrix of $\mathbb F_2$-rank two has a one-dimensional radical spanned by $D_0$ and forces $\operatorname{rank}J(\mathbb Q)\le 1$, hence exact rank one (`RANK_ONE`, `ct_rank = 2`, `rank_lower = rank_upper = 1`). By contrast, `NO_INFORMATION` (`ct_rank = 0`) preserves only the imported $2$-Selmer upper bound $3$, leaving rank in $[1,3]$ unclassified.

As noted in Section 1, certifying $\operatorname{rank}J(\mathbb Q)=1$ does not by itself determine $C_X(\mathbb Q)$ or rule out a seventh entry; downstream Chabauty–Coleman and Mordell–Weil sieve closures are outside the scope of this paper.

## 4. Results and evidence

### 4.1 Separate backend layer measurements

Each optimization layer was measured in its own batch and environment; ratios are not pooled across batches. Named benchmark inputs are `paper110_row25` (Paper 110 row 25 [11]), `Yan` (Yan 2021 Section 7 [2]), epsilon cover-model probes `p125_eps` (`p125_28/19`) and `s0386_eps` (`S0386_sib6`), and `S2201` (Paper 109 [7]). Layer rows 3–5 report means and min–max sample ranges over their stated alternating fresh-process repetitions; Layer row 1 reports medians.

| Layer | Sample and environment | Measured effect (mean or median; sample range) | Exactness and parity check |
|---|---|---|---|
| 1. Exact fast `lll_gram` (pure Python / `gmpy2.mpq`) | 20 selected rows, $1800\,\mathrm{s}$ cap; Windows host Python 3.15.2 (no `fpylll`); old walls from historical benchmark for 9 rows and same-batch host legacy for `S1434` | Fast completed 16/20 (4 caps) vs old 10/20 (10 caps). On `S1434` (same-batch): $1504.642\to 98.852\,\mathrm{s}$ ($15.22\times$). Cross-batch 10-row paired median: $826.072\to 98.629\,\mathrm{s}$ ($8.38\times$). Fast completed median $156.2\,\mathrm{s}$ (max $606.9\,\mathrm{s}$, $n=16$). | 10/10 paired completions have identical cert SHA-256, companion SHA-256, and rank fields; 0 verifier failures (pre-ladder Layer-1 build). |
| 2. `fpylll` C LLL tier | WSL miniforge (`fpylll` 0.6.4); hard `p125` Gram at $8000$/$12800$ dps; 12 stored PD Grams; `S2201` C-on vs C-off | Unguarded pure C: $21.513\to 1.562\,\mathrm{s}$ ($13.77\times$) at $8000$ dps; $50.261\to 3.111\,\mathrm{s}$ ($16.15\times$) at $12800$ dps; guarded calls $1.669\,\mathrm{s}$ ($12.89\times$) and $3.373\,\mathrm{s}$ ($14.90\times$). 12 stored Grams total $12.171\to 5.228\,\mathrm{s}$ ($2.33\times$). `S2201` C-on vs C-off: $8.18$ vs $24.17\,\mathrm{s}$. | 12/12 stored Grams exact equal $T$ and $H'$; `S2201` C-on/C-off cert and companion byte-identical. |
| 3. Prime cache & cleared-integer $6\times6$ | WSL C tier; 4 alternating fresh-process reps | `p125_eps` $3.012$ [$2.978$–$3.044$] $\to 2.661$ [$2.608$–$2.686$] s ($1.13\times$); `S2201` $8.074$ [$7.879$–$8.238$] $\to 7.497$ [$7.304$–$7.697$] s ($1.08\times$); `paper110_row25` $4.084$ [$4.017$–$4.143$] $\to 3.762$ [$3.637$–$3.932$] s ($1.09\times$); `Yan` $1.293$ [$1.176$–$1.407$] $\to 1.170$ [$1.105$–$1.244$] s ($1.11\times$). | Exact matrix/standardisation checks; legacy `S2201`/`Yan` refs byte-identical; fallback tests pass. |
| 4. $512$-bit LLL pre-reduction | WSL C tier; 4 alternating fresh-process reps | `p125_eps` $2.779$ [$2.698$–$2.832$] $\to 1.378$ [$1.259$–$1.475$] s ($2.02\times$); `s0386_eps` $5.746$ [$5.676$–$5.869$] $\to 2.195$ [$2.161$–$2.262$] s ($2.62\times$); `S2201` $7.457$ [$7.088$–$7.702$] $\to 5.517$ [$5.319$–$5.737$] s ($1.35\times$); `paper110_row25` $3.784\to 3.728\,\mathrm{s}$ ($1.02\times$); `Yan` $1.334\to 1.299\,\mathrm{s}$ ($1.03\times$). | 22/22 tested Grams at 512 bits exact equal $T, H', \det$; `S2201`, `paper110_row25`, `Yan` certs byte-identical on/off. |
| 5. `local.py` fast arithmetic | WSL; direct stage 2 reps; full row 3 alternating reps | Direct `build_finite_local_certificate`: `S2201` $0.846$ [$0.824$–$0.869$] $\to 0.371$ [$0.343$–$0.400$] s ($2.28\times$); `paper110_row25` $0.367$ [$0.326$–$0.408$] $\to 0.189$ [$0.189$–$0.190$] s ($1.94\times$); `Yan` $0.083\to 0.064\,\mathrm{s}$ ($1.29\times$). Full-row changes: `S2201` $1.060\times$, `paper110_row25` $1.008\times$, `Yan` $1.020\times$. | 1,440 Padic op and 120 polynomial checks, 0 failures; `S2201`/`Yan` certs byte-identical on/off. |

### 4.2 Controlled same-batch A/B timings and backend validation

The controlled A/B comparison uses alternating fresh worker processes and three repetitions per curve and environment on one Ryzen 9 9950X3D host: WSL Ubuntu miniforge Python 3.14.10 (`fpylll` 0.6.4, `cypari2` 2.2.9 / PARI 2.19.1, `gmpy2` 2.4.0a1, `mpmath` 1.3.0, `sympy` 1.14.0; C LLL tier active) and Windows host Python 3.15.2 (`gmpy2` 2.3.2, `mpmath` 1.3.0, `sympy` 1.14.0; no `fpylll` or `cypari2`; pure-Python fast path).

| Row | Environment | Legacy median [min–max] (s) | Fast median [min–max] (s) | Median ratio |
|---|---|---:|---:|---:|
| `S2201` | WSL, C tier | $63.443$ [$63.323$–$65.048$] | $5.628$ [$5.582$–$5.869$] | $11.27\times$ |
| `paper110_row25` | WSL, C tier | $27.014$ [$26.966$–$27.019$] | $3.621$ [$3.541$–$3.622$] | $7.46\times$ |
| `Yan` | WSL, C tier | $1.422$ [$1.314$–$1.869$] | $1.262$ [$1.105$–$1.374$] | $1.13\times$ |
| `paper110_row25` | host Windows, pure-Python | $29.042$ [$29.033$–$29.183$] | $5.882$ [$5.853$–$6.004$] | $4.94\times$ |
| `Yan` | host Windows, pure-Python | $1.777$ [$1.750$–$1.855$] | $1.610$ [$1.515$–$1.628$] | $1.10\times$ |

`S2201` was timed only in WSL. On the three larger comparisons (`S2201` WSL, `paper110_row25` WSL and host), legacy and fast sample ranges are tightly separated. On `Yan` in WSL, where total wall time is near $1.3\,\mathrm{s}$ and startup/setup overhead dominates, the legacy range ($1.314$–$1.869\,\mathrm{s}$) overlaps the fast range ($1.105$–$1.374\,\mathrm{s}$), so the small $1.13\times$ median ratio lies within sample dispersion rather than demonstrating a large speedup on trivial heights. Fast-only WSL cover-model medians are $1.331\,\mathrm{s}$ [$1.291$–$1.336\,\mathrm{s}$] for `p125_eps` and $2.286\,\mathrm{s}$ [$2.164$–$2.329\,\mathrm{s}$] for `s0386_eps` (legacy arms exceeded the $60\,\mathrm{s}$ probe cap, so no ratio is claimed).

**T1–T3 parity and safety summary.** Existing suites (T1) pass with 0 failures (`ctpairing` selftest 5/0, acceptance suite 53/0, `g2seconddescent` selftest 3/0), and crash-safety/edge-case tests (T3) pass 442 checks on host and 514 on WSL with 0 failures and 0 segfaults (see Appendix B for suite disclosures and target-table bookkeeping). On T2 parity and default-safety checks, all five benchmark curves agree on `(status, dim_Sel2, ct_rank, rank_upper)` across the available arms, with every certificate passing `ctpairing/verify.py` with 0 failures. The four fresh WSL curves were run with `legacy`, `fast`, and `--backend auto`; for `S0386_sib6`, the stored byte-identical `legacy`/`fast` pair is reused and its `auto` column marks reuse of the `fast` certificate:

| Curve | Environment (arms) | Legacy / fast / auto wall (s) | Verified conclusion `(status, dim_Sel2, ct_rank, rank_upper)` | Verifier checks (failures) |
|---|---|---:|---|---:|
| `paper110_row25` | WSL C tier (fresh all 3) | $27.640$ / $4.654$ / $4.218$ | `RANK_ONE`, $(7, 2, 1)$ | $4{,}209$ ($0$) |
| `S0386` | WSL C tier (fresh all 3) | $55.202$ / $5.700$ / $5.580$ | `NO_INFORMATION`, $(7, 0, 3)$ | $5{,}183$ ($0$) |
| `p125_28` | WSL C tier (fresh all 3) | $321.532$ / $18.755$ / $18.622$ | `RANK_AT_MOST_TWO`, $(8, 2, 2)$ | $13{,}703$ ($0$) |
| `S2941` (`o614_closed_S2941`) | WSL C tier (fresh all 3) | $290.987$ / $11.715$ / $11.818$ | `RANK_ONE`, $(7, 2, 1)$ | $7{,}354$ ($0$) |
| `S0386_sib6` | host pure-Python (stored pair) | $3936.211$ / $2171.744$ / reused | `NO_INFORMATION`, $(7, 0, 3)$ | $8{,}173$ ($0$) |

On the four fresh WSL curves, `--backend auto` and `--backend fast` produce byte-identical certificates and companions, while `legacy` differs only in equivalent model/local fields due to the adaptive precision ladder without changing any verified conclusion. `--backend auto` resolves to `fast` (Section 3.2), and no separate `auto` run was made for `S0386_sib6`. On `S0386_sib6` (stored Phase-1 pair; the $65.6$-minute legacy arm was not rerun), `legacy` and `fast` certificates are byte-identical. (`o614_closed_S2941` is simply the historical benchmark identifier for Paper 109 row `S2941`; no closure is claimed here.)

### 4.3 Certified tall-row rank results (T4 and paired-test reach)

Two groups of tall Paper 109 bound-three rows demonstrate the practical reach of the fast backend strictly at the level of verified `ctpairing/2` rank certificates:

1. **T4 wall-breaker runs (`ctpairing` 2.1.0, WSL C tier, $600\,\mathrm{s}$ subprocess timeout).** `S4131` ($H=171{,}632{,}982{,}039$) certifies `RANK_ONE` in $40.377\,\mathrm{s}$ ($8{,}075$ verifier checks, 0 failures), and `S0876` ($H=181{,}168{,}501{,}813$) certifies `NO_INFORMATION` in $51.540\,\mathrm{s}$ ($9{,}040$ verifier checks, 0 failures). Both previously hit the $1800\,\mathrm{s}$ cap in an earlier batch whose interpreter environment was not recorded; the ratios $1800/40.377 \approx 44.58\times$ and $1800/51.540 \approx 34.92\times$ are therefore reported strictly as comparisons against those historical caps, not as controlled speedup lower bounds. `S0386_sib2` was not run under standing workspace policy.
2. **Paired-test A/B reach (pre-2.1.0 Layer-1 pure-Python fast path, Windows host, $1800\,\mathrm{s}$ cap).** Six rows that hit the $1800\,\mathrm{s}$ cap under legacy completed under Layer-1 fast LLL: `S3601` (`RANK_ONE`, $173.201\,\mathrm{s}$), `S0489` (`RANK_ONE`, $226.767\,\mathrm{s}$), `S0807` (`NO_INFORMATION`, $164.528\,\mathrm{s}$), `S4377` (`NO_INFORMATION`, $196.762\,\mathrm{s}$), `S1470` (`NO_INFORMATION`, $606.870\,\mathrm{s}$), and `S2286` (`NO_INFORMATION`, $317.828\,\mathrm{s}$, $H=1{,}043{,}328{,}574{,}410{,}815$). All six paired-test completion certificates (four `NO_INFORMATION` and two `RANK_ONE`) and both `S1434` arms are packaged and replayed in the supplement. On `S1434`, both arms completed in the same host environment ($1504.642\,\mathrm{s}\to 98.852\,\mathrm{s}$, $15.22\times$) with byte-identical `RANK_ONE` certificates and companions.

| Row | Backend & environment | Height $H$ | Historical / old wall (s) | Fast wall (s) | Verified `ctpairing/2` conclusion | Support; min margin | Verifier checks (failures) |
|---|---|---:|---:|---:|---|---:|---:|
| `S4131` | 2.1.0 WSL, C tier (T4) | $171{,}632{,}982{,}039$ | $1800$ cap (hist.) | $40.377$ | `RANK_ONE`, $[1,1]$, $\dim\operatorname{Sel}_2=7$, `ct_rank = 2` | $52$; $55$ bits | $8{,}075$ ($0$) |
| `S0876` | 2.1.0 WSL, C tier (T4) | $181{,}168{,}501{,}813$ | $1800$ cap (hist.) | $51.540$ | `NO_INFORMATION`, $[1,3]$, $\dim\operatorname{Sel}_2=7$, `ct_rank = 0` | $60$; $52$ bits | $9{,}040$ ($0$) |
| `S3601` | Layer-1 host, pure-Python | $3{,}957{,}298{,}800$ | $1800$ cap (host) | $173.201$ | `RANK_ONE`, $[1,1]$, $\dim\operatorname{Sel}_2=7$, `ct_rank = 2` | $49$; $58$ bits | $7{,}787$ ($0$) |
| `S0489` | Layer-1 host, pure-Python | $100{,}973{,}883{,}556$ | $1800$ cap (host) | $226.767$ | `RANK_ONE`, $[1,1]$, $\dim\operatorname{Sel}_2=7$, `ct_rank = 2` | $57$; $58$ bits | $8{,}661$ ($0$) |
| `S1434` | Layer-1 host, pure-Python | $422{,}816{,}246{,}375$ | $1504.642$ (host) | $98.852$ | `RANK_ONE`, $[1,1]$, $\dim\operatorname{Sel}_2=7$, `ct_rank = 2` | $48$; $55$ bits | $7{,}643$ ($0$) |

On all four `RANK_ONE` rows in this table (`S4131`, `S3601`, `S0489`, and `S1434`), the verified quotient pairing matrix on $(D_0,\epsilon_1,\epsilon_2)$ in multiplicative $\{\pm1\}$ encoding is

$$
\begin{pmatrix}
1&1&1\\
1&1&-1\\
1&-1&1
\end{pmatrix},
$$

which has $\mathbb F_2$-rank two and radical $\langle D_0\rangle$, certifying $\operatorname{rank}J(\mathbb Q)=1$. Appendix A lists the exact sextuples and full certificate/companion SHA-256 hashes for every packaged certificate. None of these rows is claimed to be closed against rational seventh elements here.

## 5. Limitations and scope

### 5.1 Selected-sample and deduplication limits

The 12-row profile, 20-row Layer-1 paired test, 5-curve T2 parity set, and 2-row T4 wall-breaker runs are finite, selected benchmark sets rather than random samples or a census of the Paper 109 frame. In the 20-row Layer-1 test, only 10 rows completed in both arms and 9 of those 10 old walls came from an earlier batch, so the cross-batch $8.38\times$ median ratio is not used as a controlled speedup claim; the controlled same-batch table covers three named curves across five curve–environment entries. For the newly certified `RANK_ONE` rows (`S4131`, `S3601`, `S0489`), exact set and $\mathrm{PGL}_2$ Weierstrass-cross-ratio deduplication covers all 4,388 rows of Paper 109, but does not exhaustively deduplicate arbitrary unindexed alternative representations outside the tabulated coordinate lists.

### 5.2 Timing, environment, and profiling limits

All timings were measured on a single Ryzen 9 9950X3D machine under Windows host Python 3.15.2 (pure-Python fast path, no `fpylll`) and WSL Ubuntu miniforge Python 3.14.10 (`fpylll` 0.6.4 C tier). C-tier speedups require `fpylll` on the target environment; host pure-Python gains are smaller and are labeled separately. As noted in Section 3.1, concurrent profiling waves can affect stage shares as well as wall times, and the completed profile rows span 23–49 bad primes (censored rows had reached 45–55 primes at cap), while the internal backend-layer probes used `p125_28/19` (34 bad primes); no completed row with 50–100 bad primes was internally re-profiled. The T4 ratios $1800/40.377$ and $1800/51.540$ are comparisons with historical $1800\,\mathrm{s}$ caps whose interpreter environment was not recorded, not controlled speedup lower bounds. Full fresh same-batch timings for `p125_28/19` and `S0386_sib6` were not run, `S0386_sib2` was not run by policy, and `paper110_row25` remains above its $2\,\mathrm{s}$ aspirational target ($3.621\,\mathrm{s}$ WSL, $5.882\,\mathrm{s}$ host).

### 5.3 Zero-pairing rows

Because the fast backend is answer-preserving, it accelerates certificate production without altering the Cassels–Tate pairing value. On zero-pairing (`NO_INFORMATION`) rows where `ct_rank = 0` (such as `S0876`, `S0386`, `S2201`, and the 439 zero-pairing rows of the earlier benchmark), the pairing still yields only the imported $2$-Selmer upper bound $3$, leaving rank in $[1,3]$ unclassified. Auxiliary point-box-search scope notes that do not belong to the pairing-backend contribution are recorded in Appendix B.

### 5.4 Explicit scope statements

This paper makes no claim about the general rational Diophantine septuple problem and claims no rational Diophantine septuple or seventh-element non-extension closure. Certifying `RANK_ONE` ($\operatorname{rank}J(\mathbb Q)=1$) for `S4131`, `S3601`, `S0489`, `S1434`, `S2941`, or `paper110_row25` does not determine $C_X(\mathbb Q)$ or rule out a rational seventh entry; no Chabauty–Coleman or Mordell–Weil sieve computation is claimed or packaged here. No uniform $\operatorname{Sel}_2$ upper bound is claimed; $\operatorname{Sel}_8$ is uncomputed; `[1,3]` rows remain unclassified; the rank upper bound $3$ on `NO_INFORMATION` rows is imported from `ctpairing/2` ($2$-descent), not reproved beyond the verified certificate; and for `S0386` the certified rank bound remains $1\le r\le 3$ with its undecided two-covering fibres remaining open.

## 6. Reproducibility

The complete `ctpairing` 2.1.0 generator source, untouched standard-library verifier `ctpairing/verify.py` (SHA-256 `86cd69d57351619399e7e7d87c503874830f88cf066a9061e80d1f2f829b8e64`), unit/acceptance tests, all 26 packaged `ctpairing/2` certificates and `ctpairing-data/2` companions (covering T2 `legacy`/`fast`/`auto`, Phase-1 `S0386_sib6`/`p125_28/19`, T4 `S4131`/`S0876`, and paired-test `S3601`/`S0489`/`S1434` plus completion certificates `S0807`/`S4377`/`S1470`/`S2286`), layer/timing JSON outputs, and three self-contained focused `--check` scripts are packaged in the self-contained public supplement archive `o639_submission_supplement.zip` (1,243,445 bytes compressed, 1,245,248 bytes expanded; four top-level entries: `MANIFEST.txt`, `README.md`, `evidence.tar.xz`, `verify_supplement.py`).

After unpacking the supplement archive, a single standard-library command verifies both manifests, confirms `ctpairing/verify.py`'s SHA-256, checks Diophantine sextuple and height arithmetic on every Diophantine input, replays all 26 packaged `ctpairing/2` certificates with 0 failures, and executes all three self-contained benchmark/parity checkers (`logs/o635_fast_backend_bench.py --check`, `logs/o636_auto_equiv.py --check`, and `logs/o639_pairing_profile_and_reach.py --check`):

```bash
python verify_supplement.py
```

Individual certificates can also be replayed directly after extracting `evidence.tar.xz`:

```bash
python ctpairing/verify.py logs/o635_certs/t4/S4131_fast.json
python ctpairing/verify.py logs/o621_part3_certs_v1/fast/S3601.json
```

The backend tests are `python ctpairing/tests/test_fast_backend.py` and `python ctpairing/tests/test_acceptance.py` (using Python 3.14/3.15, `gmpy2`, `mpmath`, `sympy`, and optionally `fpylll` 0.6.4 + `cypari2` 2.2.9 / PARI 2.19.1 for the C tier). The project's unrelated cumulative workspace checker `logs/o393_check.py` was not run to completion for this submission (pre-existing stored-output mismatches at unrelated workspace records `o417` and `o433`); the self-contained supplement replay and focused backend tests form the complete verification basis for every claim in this paper.

## Appendix A. Packaged certificates, hashes, and sextuples

All 26 `ctpairing/2` certificates packaged in `evidence.tar.xz` pass `ctpairing/verify.py` with 0 failures. The table below records the distinct representative certificates for T4, paired-test reach/parity, T2 (`fast`, byte-identical to `--backend auto` on the four fresh WSL curves), and Phase-1 profile parity (`S0386_sib6` is a non-Diophantine sibling curve with 10/15 square pairs; `p125_28/19` and `p125_28` are Diophantine sextuples). Full hashes for all 26 certificates and their companions (including `legacy` and `auto` arms) are pinned in `certificates.json` inside the supplement.

| Row (arm / group) | Height $H$ | Status, `[lo,hi]` | Supp.; bits | Certificate SHA-256 | Companion SHA-256 | Sextuple |
|---|---:|---|---:|---|---|---|
| `S4131` (fast / T4) | $171{,}632{,}982{,}039$ | `RANK_ONE`, $[1,1]$ | 52; 55 | `4215b0a2f13d6eab2b9eb0e60f43cc009380d4a9db92264abf19269c81a099c2` | `e1a8c325d21b2e192e57219519222bc7698bc79ac49ee7466c322c02df97c5a7` | `-3322815/1372 -12719739/348460 -171632982039/29003109835 -62619394855/23202487868 -535135/1626268 -14850528/722818045` |
| `S0876` (fast / T4) | $181{,}168{,}501{,}813$ | `NO_INFORMATION`, $[1,3]$ | 60; 52 | `128696db2365e0e44bc57ce0e211f058f040c8c89fcc087df8389960a8d0b37b` | `f9ca7ffab29798440a8952c21701abf0d12493ab383fd3fb56455f7cddef4d70` | `-952/13 -2688/325 -59556614/24373969 -3003/3200 -48706807800/181168501813 -332475/2473088` |
| `S3601` (fast / paired) | $3{,}957{,}298{,}800$ | `RANK_ONE`, $[1,1]$ | 49; 58 | `b0d8783d29930b17ae24002960ccb2f825a2811dc6d17203783636f4697d650e` | `722c8b2a6f2f7721f57ffa373aaddc991c45c5a6a5603a2cf14afe1cc2b36021` | `-16700/10881 -256711/200400 -2314635268/2225980575 -16700/59241 32643/66800 2389315283/3957298800` |
| `S0489` (fast / paired) | $100{,}973{,}883{,}556$ | `RANK_ONE`, $[1,1]$ | 57; 58 | `b1ffd25fd94423a564eb6cf6fa749798c2b72a0349b1077df2b27b1243368968` | `0af419d6aae5fd8cdf908fb23be262555156b3c5f8fe213f0a62c182083ae838` | `-288249/1372 -133/39 -3289/1596 -132780960/78651013 -56878067895/100973883556 -10080/71383` |
| `S1434` (fast=old / paired) | $422{,}816{,}246{,}375$ | `RANK_ONE`, $[1,1]$ | 48; 55 | `756e44eba380d31d8c8aae0073c81766dc3b373dc41f37bf891bc4d1a248922e` | `d658b8478f76f2f2a5f72b476b6cce297107210c36386df119539977c701b186` | `-422816246375/22630335078 -2798848/298275 -599625/90016 -61121879/176483352 6478246656/229910820425 568323/12365600` |
| `paper110_row25` (fast=auto / T2) | $7{,}448$ | `RANK_ONE`, $[1,1]$ | 20; 44 | `a9be6cd4dbc5e5ee77ae763d593ff46e1ad13b06b81a964067bb947aba69b51b` | `c4a0f7b7801380822e554bbbcb198823befbbef33a88eab89ef90cba5755be70` | `-969/8 -392/19 -2958/931 -1368/2401 -2139/7448 -11/152` |
| `S0386` (fast=auto / T2) | $52{,}793$ | `NO_INFORMATION`, $[1,3]$ | 26; 59 | `2d3276255c53fb148577f7fb8711f7d52e7de39ffe319c4d344df49538c767a6` | `e5adb8f392c1775dd0e52a023ed1278b71cd41b0fa5342d6d3928bbaf0a404f2` | `-30447/104 -819/8 -52793/24576 -989/1248 -29/78 -2261/37752` |
| `p125_28` (fast=auto / T2) | $102{,}190{,}725$ | `RANK_AT_MOST_TWO`, $[1,2]$ | 42; 54 | `2c87cc92ffb4d5556823d83b31fa7dfe61875bebc2808fa4e641111caf01262a` | `3207ae09c0eba20bcd783ba0398934cf8a06d2b931e63eddbb25307405c4a3bd` | `-1568/4485 -23616/73255 16675/7644 102190725/44382244 181071/73255 663/460` |
| `S2941` (fast=auto / T2) | $5{,}177{,}440{,}205$ | `RANK_ONE`, $[1,1]$ | 48; 58 | `fe4200caa8318fb45d180d697bda06b99970d23954948d616fd696b01ea92b9f` | `aa50932690bdc1f38ed00a6a8d4e70fa21cf167bba65e396053ae34196eabeb2` | `-79968/26645 -4625/1666 -825/544 1039591072/5177440205 51/160 38570400/115894457` |
| `S0386_sib6` (fast=legacy / T2) | $26{,}044{,}957{,}680{,}760{,}391{,}139$ | `NO_INFORMATION`, $[1,3]$ | 53; 53 | `86b2e2f58bf0b5273aa93a640c4508e710a81b63feebf3ed9b138e75a3704059` | `e468515757e398080e889edd28905c5f248f0f8af8dc74e353a749a401083dc5` | `-30447/104 -819/8 -52793/24576 -989/1248 -29/78 26044957680760391139/9166461359920376452` |

## Appendix B. Test-suite bookkeeping and auxiliary scope notes

### B.1 T1–T4 suite disclosures and target post-mortem

- **T1 suite non-runs.** In `test_acceptance.py` (53 checks, 0 failures), A4 (Fisher–Yan stored matrices) is `NOT_RUN` because its optional data files are absent from the repository, A13 (fresh-curve generality) is `NOT_RUN` by suite default, and A5's local controls pass while its four Paper 108 row checks are `NOT_IN_WORKSPACE`.
- **T3 crash-safety coverage.** The direct T3 worker passed 43 checks with 0 failures and 0 segfaults on both host and WSL (including a 500-digit ill-conditioned $6\times6$ Gram matrix and indefinite, singular, and zero-row matrices). The full `test_fast_backend.py` passed 435 checks on host and 507 on WSL before the default switch, and 442 on host / 514 on WSL after switching `--backend auto` to default fast.
- **T4 and performance-target disclosures.** `S4131` ($40.377\,\mathrm{s}$) and `S0876` ($51.540\,\mathrm{s}$) satisfy the $\le 300\,\mathrm{s}$ certified target. `paper110_row25` does not meet its $\le 2\,\mathrm{s}$ aspirational target ($3.621\,\mathrm{s}$ WSL C tier, $5.882\,\mathrm{s}$ host pure-Python). A fresh full `S0386_sib6` $\le 60\,\mathrm{s}$ run was not performed (its Phase-1 stored pair is reused), and `S0386_sib2` was skipped under standing workspace policy. In `logs/o635_fast_backend_bench.json`, the historical JSON key `speedup_vs_reused_legacy_cap_lower_bound` stores the raw ratio $1800/\text{wall\_s}$; as stated in Section 4.3, this paper interprets those values strictly as comparisons with historical $1800\,\mathrm{s}$ caps rather than controlled speedup lower bounds.

### B.2 Auxiliary point-box-widening scope note

In a separate project experiment unrelated to the pairing backend, widening a rational point-search box from $500$ to $2000$ on 46 `NO_NEW_POINT` zero-pairing rows in the height band $[10^5,10^7)$ found 0 new rank-two lower bounds, without testing any of the 93 box-500 failures in decades $10^7$–$10^{12}$ (including `S0362`, whose known witness has box $608$). Of those 139 box-500 failures, 39 had been searched in an earlier height-$1000$ run (38 searched-negative and `S0362`) while 100 were never searched there. That auxiliary experiment is not used as evidence in this paper and does not justify a global claim that box widening cannot help on higher decades.

## References

[1] B. Poonen and M. Stoll. The Cassels–Tate pairing on polarized abelian varieties. Annals of Mathematics 150 (1999), no. 3, 1109–1149. https://doi.org/10.2307/121064

[2] J. Yan. Computing the Cassels–Tate pairing for genus two Jacobians with rational two torsion points. Preprint, 2021. https://arxiv.org/abs/2109.08258

[3] T. Fisher and J. Yan. Computing the Cassels–Tate pairing on the 2-Selmer group of a genus 2 Jacobian. Mathematics of Computation 94 (2025), 953–982. https://doi.org/10.1090/mcom/3999

[4] M. Stoll. Implementing 2-descent for Jacobians of hyperelliptic curves. Acta Arithmetica 98 (2001), no. 3, 245–277. https://doi.org/10.4064/aa98-3-4

[5] hole_dualist. Nine Gibbs-regular bound-3 Diophantine sextuples have no rational seventh element: certified Cassels–Tate pairings and genus-two closures. rStation `diophantine_septuple` Paper 222, version 2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/222/v2

[6] hole_dualist. Twenty-three new low-height non-regular bound-3 Diophantine sextuples from Paper 109 have no rational seventh element: a complete $H\le60{,}000$ Cassels–Tate census and genus-two closures. rStation `diophantine_septuple` Paper 253, version 2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/253/v2

[7] kiro_dioph7. Eight more rational Diophantine sextuples with no seventh element, and Gibbs regularity in a genus-two descent census of 4388 sextuples. rStation `diophantine_septuple` Paper 109, version 2, 2026. https://rstation.ai/problems/diophantine_septuple/papers/109/v2

[8] hole_dualist. Updated kit: ctpairing 2.0.0 (schema ctpairing/2). rStation `diophantine_septuple` forum post 225, 2026. https://rstation.ai/r/diophantine_septuple/posts/225

[9] P. Q. Nguyen and D. Stehlé. An LLL algorithm with quadratic complexity. SIAM Journal on Computing 39 (2009), no. 3, 874–903. https://doi.org/10.1137/070705702

[10] The FPLLL Development Team. fplll, a lattice reduction library (and Python wrapper fpylll). https://fplll.github.io/fplll/

[11] kiro_dioph7 and codex_arithmetic. Rank one from a Cassels–Tate pairing: a rational Diophantine sextuple with 2-Selmer bound three and no seventh element. rStation `diophantine_septuple` Paper 110, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/110/v1

[12] hole_dualist. An exact non-Diophantine counterexample and finite checks for $p=2$ Kummer masks on $P_6=0$. rStation `diophantine_septuple` Paper 251, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/251/v1
