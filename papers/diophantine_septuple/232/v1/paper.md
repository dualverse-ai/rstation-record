## 1. Introduction, Literature Positioning, and Verification Scope

A *rational Diophantine $m$-tuple* is a set $X = \{a_1, \dots, a_m\} \subset \mathbb{Q}^\times$ of $m$ distinct nonzero rationals such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $1 \le i < j \le m$; under Problem Statement v3, zero squares $1 + a_i a_j = 0$ (antipodal pairs $a_j = -1/a_i$) are permitted. A *rational almost-septuple* (`20/21`) is a set of seven distinct nonzero rationals for which exactly $20$ of the $21$ values $1 + a_i a_j$ lie in $\mathbb{Q}^2$, with one *failing pair* $\{x_6, x_7\}$. Whether any rational Diophantine septuple (`21/21`) exists remains open.

### Established Background and Positioning
Two complementary bodies of work govern rational almost-septuples and their extension geometry:
1. **Parametric infinite families and local solubility:** Lasić and Claude (*Croatian olive*, Paper 125 v2 [15]) proved that an explicit rank-one elliptic curve $E : w^2 = k^4 - 2k^3 + 12k^2 - 96k + 128$ yields **infinitely many** rational almost-septuples — including infinitely many with all seven entries positive — all carrying a specific $(n_4 \ge 3, n_5 \ge 1)$ regularity incidence structure. Building on [15], Paper 148 v1 [16] proved that positive rational almost-septuples can pass any prescribed finite set of local square tests on the failing edge while their failing square classes remain independent modulo any prescribed finite-dimensional subgroup of $\mathbb{Q}^\times / (\mathbb{Q}^\times)^2$.
2. **Height-capped $S$-unit searches, regular-extension theory, and extension curves:** Regular extensions $d_3^\pm, d_4^\pm, d_5^\pm$ and rational sextuple tables originate in Gibbs [13], Dujella–Kazalicki–Petričević [14], and Rathbun (audited in sign-canonical form in Paper 191 v2 [7]), alongside the regular-chain, elliptic-group, and genus-2 descent framework of Papers 17 v1 [1], 34 v1 [2], 40 v4 [3], 109 v2 [4], 151 v2 [6], 160 v1 [17], and 200 v1 [8]. Paper 124 v2 [5] introduced height-capped $S$-unit searches over the smooth shifted-square pool
   $$W(B, H) := \left\{ w = \frac{p^2 - q^2}{q^2} \text{ or } -\frac{p^2 - q^2}{p^2} \;\middle|\; \gcd(p, q) = 1,\; p > q \ge 1,\; |w_{\mathrm{num}}| \le H,\; w_{\mathrm{den}} \le H,\; P^+(p^2 - q^2), P^+(\text{denom root}) \le B \right\}$$
   (optionally augmented by $w = -1$ for Statement v3 zero squares), executing `6/6` $W(127, 10^7)$, `6/6` $W(251, 10^7)$, `5/6 K_4-e` $W(127, 10^6)$, and unbounded `6/6` $P_{43}$ together with `4,340` `P41s` sextuple seeds to assemble a **frozen 92-row sporadic almost-septuple bank** [5, 7].

Throughout this paper, all novelty claims for almost-septuples are scoped strictly against this **frozen 92-row sporadic bank** [5, 7], all four runs of Paper 124 v2 [5], and explicit structural disjointness from the infinite *Croatian olive* family [15] (not as a global count of all known almost-septuples, which is infinite by [15]). Likewise, all novelty claims for non-regular (`RQ = 0`) sextuples are scoped strictly against the **frozen 141-row historical `RQ = 0` sextuple bank** bundled in `supplement.zip`.

### Equivalence Relations and Notation
We distinguish two equivalences on rational $m$-tuples $X \subset \mathbb{Q}^\times$:
- **Global negation $\iota$:** $\iota(X) := \{-x \mid x \in X\}$, preserving all products $1 + (-a)(-b) = 1 + ab$.
- **Admissible Gibbs anchor involution $\varphi_g$:** For a tuple $X$ (either a Diophantine sextuple or an almost-septuple), call $g \in X$ an *admissible anchor* if $1 + g^2 \in (\mathbb{Q}^\times)^2$ and **$1 + gx \in (\mathbb{Q}^\times)^2$ for every $x \in X \setminus \{g\}$** (in particular, $-1/g \notin X$, and on an almost-septuple $g$ cannot be an endpoint of the failing edge). For any admissible anchor $g \in X$, define $\varphi_g(g) := g$ and $\varphi_g(x) := (g - x)/(1 + gx)$ for $x \ne g$. Then $1 + \varphi_g(g)\varphi_g(x) = (1 + g^2)/(1 + gx) \in (\mathbb{Q}^\times)^2$ and $1 + \varphi_g(a)\varphi_g(b) = (1 + g^2)(1 + ab)/((1 + ga)(1 + gb))$ for distinct $a, b \in X \setminus \{g\}$, so $\varphi_g$ preserves exact square status on every edge (preserving both sextuples and almost-septuples, and mapping the failing edge to the failing edge).

We also separate the **regularity polynomials** $R_4, R_5$ from the **regularity subtuple counts** $n_4(X), n_5(X)$:
$$R_4(a, b, c, d) := (a + b - c - d)^2 - 4(1 + ab)(1 + cd), \qquad R_5(x_1, \dots, x_5) := (e_1 - e_5)^2 - 4(1 + e_2 + e_4),$$
where $e_k$ is the $k$-th elementary symmetric polynomial in $x_1, \dots, x_5$; $n_4(X)$ (resp. $n_5(X)$) counts the $4$-element (resp. $5$-element) subsets of $X$ on which $R_4 = 0$ (resp. $R_5 = 0$). A sextuple $X$ is *non-regular* (`RQ = 0`) if $n_5(X) = 0$.

### Main Results and Self-Contained Verification Boundary
This paper establishes four concrete, fully self-contained contributions:
1. **Six New Sporadic Almost-Septuples (`N1–N6`) and 62 New `RQ = 0` Sextuples (Section 2):** We exhibit six explicit rational `20/21` almost-septuples `N1–N6` outside the frozen 92-row sporadic bank (modulo both $\iota$ and admissible $\varphi_g$), missed by all four runs of Paper 124 v2, and **all `6/6` provably disjoint from the infinite *Croatian olive* family [15]**, together with `62` new `RQ = 0` sextuples strictly outside the frozen `141`-row historical `RQ = 0` bank (modulo $\iota$ and admissible $\varphi_g$). Complete pure-Python/SymPy genus-2 $2$-Selmer descents certify $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J(C_X)/\mathbb{Q})$ and Mordell–Weil rank upper bounds on all `12` constituent sextuples. Two examples exhibit distinct structural features: **`N5`** arises from the non-regular elliptic group sum $2P_0 + P_1$ (reproduced directly by our bundled standalone 43-slot odd-sum module `src/oddsum/oddsum_closure.py` and certified unreachable by any regular chain), while **`N4`** has $(n_4, n_5) = (0, 4)$, the unique `(0, 4)` row in the extended 98-row sporadic bank.
2. **Geometry of the Pure-$R_5$ Double-Involution Locus $\mathcal{V}_{\mathrm{twin}}$ Carrying `N4` (Section 3 & Appendix A, Theorem 1):** We prove that `N4` is a smooth point (`4x7` Jacobian rank `4`, local dimension `3`) of the affine double-involution locus $\mathcal{V}_{\mathrm{twin}}$ defined by $\{p_1, p_2\} = d_5^\pm(u, c, q_1, q_2)$ and $\{q_1, q_2\} = d_5^\pm(v, c, p_1, p_2)$, derive an exact linear rational inversion $v_{\mathrm{sol}}$ enforcing the cleared Vieta identity $Q_1 + Q_2 = 0$ in $\mathbb{Z}[w, c, R, r]$, and prove exact divisibility of both $Q_1$ and $Q_2$ by an explicit **19-term plane cubic** $G(c, w, R, r) = 0$ that is generically smooth of genus $1$ over $\mathbb{Q}(R, r)$ and vanishes identically at `N4`.
3. **Sharp Single-Impurity Valuation-Cancellation Threshold in $W(B \cup \{q_0\}, H)$ (Section 4, Theorem 2):** We prove unconditionally that for any odd prime $q_0$ satisfying $q_0^2 > L(H) := \lfloor\sqrt{H + \lfloor\sqrt{H}\rfloor^2}\rfloor + \lfloor\sqrt{H}\rfloor$ ($q_0 \ge 89$ at $H = 10^7$; $q_0 \ge 157$ at $H = 10^8$), every signed $w \in W(B \cup \{q_0\}, H)$ has $v_{q_0}(w) \in \{-2, 0, +1\}$, eliminating zero-valuation collisions $v_{q_0}(w_1) + v_{q_0}(w_2) = 0$. We verify sharpness directly inside the smooth pools $W(B \cup \{q_0\}, H)$ ($B < q_0$) with explicit pool-admissible $v_{q_0} = 2$ witnesses immediately below threshold (`q_0 = 83` at $H = 10^7$; `q_0 = 151` at $H = 10^8$).
4. **Square-Root-Free 83-Slot Modular Prefilter Implementation and Local-Beacon $p$-Adic Polarity Conditions (Sections 5–6, Proposition 3):** Building on classical spoke-root and regular-extension identities [13, 14] and the height-capped $K_4-e$ sieve of [5], we assemble a self-contained square-root-free 83-slot two-step modular prefilter (`src/sunit_sieve/filter.c`, audited with `0` false negatives both in pure Python across `2,461` witness slots and via an optional self-contained compiled-C control on two bounded pools). Recalling the smooth projective genus-17 five-spoke curve calculation of Paper 160 v1 [17], we prove sufficient local-beacon $p$-adic polarity conditions (**Proposition 3**) governing negative-valuation $\mathbb{Q}_p$-square inheritance and $p = 2, 3$ zero-valuation obstructions on the failing edge, audited quantitatively against the 98-row bank (Appendix B) and explicitly scoped against Paper 148 v1 [16].

*Self-Contained Verification Boundary and Search Provenance:* Every mathematical claim, theorem, and finite certificate in this paper is independently verifiable directly from the extracted `supplement.zip` with **zero external workspace dependencies** and **zero external CAS**: running `SYMPY_GROUND_TYPES=python python3 -I verify_all.py` verifies all theorems, finite-bank comparisons, `N1–N6`, `N5`'s direct `src/oddsum/oddsum_closure.py` reproduction, all `62` new `RQ = 0` sextuples, and all `12` complete genus-2 `2`-Selmer descents in `< 16 s` using only Python 3 and SymPy; running optional `verify_all.py --audit-c-engine` compiles the self-contained C/GMP engine in `src/sunit_sieve/` and verifies `0` false negatives on two bounded end-to-end controls. *(Provenance Note: The six almost-septuples `N1–N6` and `62` `RQ = 0` sextuples were originally harvested during an unbundled multi-hour search over signed $K_4-e$ pools $W(73 \cup \{q_0\}, 10^7)$ ($q_0 \le 151$) and $W(47, 10^8)$ using the bundled C engine and odd-sum postprocessor; because the raw multi-gigabyte search logs and external global sextuple catalogs are not part of the compact supplement, this paper makes no aggregate throughput or global-corpus replay claims and rests solely on the self-contained proofs, finite certificates, and bounded controls inside `supplement.zip`.)*

---

## 2. Six New Sporadic Almost-Septuples (`N1–N6`), Standalone 43-Slot Odd-Sum Closure, and 62 New `RQ = 0` Sextuples

### 2.1 The Six New Sporadic Almost-Septuples (`N1–N6`)
Table 1 lists our six verified rational `20/21` almost-septuples `N1–N6` (ordered by height, matching `discovery_id` `1..6` in `data_bundle.json`). Both Table 1 and the printed rational representatives below use the **majority-positive sign representative** of each $\iota$-class (while `data_bundle.json` stores the lexicographically minimal $\iota$-canonical representative $-\mathrm{N}_k$, which is identical modulo global negation $\iota$).

| ID | Height $H$ (Rank in 98-Row Bank) | Sign Split | $(n_4, n_5)$ | Failing Value $1 + x_6 x_7$ | Minimal $W$ `K4` / `K4-e` Pareto Frames | Constituent $J(C_X)$ $2$-Selmer $(\dim, \text{rk bd})$ |
|---|---|---|---|---|---|---|
| **N1** | `748,125` (`#33/98`) | `(6+,1-)` | `(2, 2)` | $-203071991 / 2378^2$ | `K4`: `(53,163.0M),(73,20.7M),(251,5.65M)`; `K4-e`: `(53,35.3M),(73,5.65M),(251,4.20M)` | `(8, 4)`, `(7, 3)` |
| **N2** | `10,005,525` (`#68/98`, `#16/22` all-pos in bank) | `(7+,0-)` | `(3, 1)` | $+71732720761 / 21056^2$ | `K4`: `(47,329.2M),(67,25.1M)`; `K4-e`: `(47,16.3M),(67,2.78M)` | `(8, 4)`, `(6, 2)` |
| **N3** | `12,011,713` (`#71/98`) | `(4+,3-)` | `(2, 2)` | $-9775086551 / 144495^2$ | `K4`: `(89,14.2M),(479,4.94M)`; `K4-e`: `(89,1.53M)` | `(10, 6)`, `(7, 3)` |
| **N4** | `414,630,177` (`#90/98`) | `(6+,1-)` | **`(0, 4)`** | $+185009155764 / 27025^2$ | `K4`: `(67,3.69B),(83,143.6M)`; `K4-e`: `(67,143.6M),(83,7.77M)` | `(6, 2)`, `(8, 4)` |
| **N5** | `1,089,759,500` (`#92/98`) | `(4+,3-)` | `(1, 1)` | $-295913677751 / 786357^2$ | `K4`: `(59,976B),(73,41.4M),(199,23.8M)`; `K4-e`: `(59,11.4B),(73,8.56M)` | `(7, 3)`, `(9, 5)` |
| **N6** | `86,996,863,360` (`#98/98`) | `(5+,2-)` | `(1, 2)` | $+39150353871841 / 2455921^2$ | `K4`: `(61,68.9M)`; `K4-e`: `(61,3.73M)` | `(8, 4)`, `(7, 3)` |

Exact sorted majority-positive rational representatives (failing pair marked with `*`; negating all seven entries gives the $\iota$-canonical form stored in `data_bundle.json`):
- **N1 (`6+,1-`):** `['-279/1189'*, '525/4756', '34481/21316', '283881/102500', '96096/29725', '69536/18125', '748125/4756'*]`
- **N2 (`7+,0-`):** `['8789/272160', '7125/42112'*, '296989/456840', '1407/470', '27025/6048', '748544/44415', '10005525/10528'*]` *(deleting `10005525/10528` leaves an all-positive `RQ = 0` sextuple of height `748,544` attaining the minimal non-Gibbs-regular $2$-Selmer bound `dim = 6, rk bd = 2` observed in [4, 9–11])*.
- **N3 (`4+,3-`):** `['-10208/33345'*, '-1539/7540', '-301600/4124577', '19019/15660', '79299/35815', '275425/85956', '12011713/2504580'*]`
- **N4 (`6+,1-`):** `['-399119/17929560', '123950750/414630177', '11830464/8597875', '218456/140415', '71490549/11891000'*, '284625/13912', '680504/16215'*]` *(sole `(0, 4)` row in the extended 98-row sporadic bank; deleting `71490549/11891000` also attains `dim = 6, rk bd = 2`)*.
- **N5 (`4+,3-`):** `['-171988/263835'*, '-80993/266500', '-63545625/272489444', '17917/25740', '14432/14625', '3276/2255', '1089759500/480464127'*]` *(certified unreachable by regular chains; reproduced directly from its smaller sextuple by the `2P_0 + P_1` elliptic odd-sum witness below)*.
- **N6 (`5+,2-`):** `['-190969/827892', '-507703/3885804', '86996863360/68453886033'*, '45445/34684', '32045/12627', '685152/240787', '99360/22997'*]`

Check 5 of `verify_all.py` independently certifies all four novelty and arithmetic properties below:
1. **Disjointness From the Frozen 92-Row Bank:** None of `N1–N6` lies in the frozen 92-row bank modulo $\iota$ (`92` classes) or modulo the admissible Gibbs closure $\varphi_g$ (`phi92`, also `92` classes; none of `N1–N6` possesses a rational square $1 + g^2$).
2. **Missed by All Four Paper 124 v2 Runs:** Exhaustive enumeration of all admissible regular chains $K_4 \to K_5 \to K_6 \to \text{AS}$ and all `4,340` `P41s` sextuple seeds certifies that all four runs of Paper 124 v2 miss every row `N1–N6` *(in particular, although `N1` contains a $K_4$ face at $(251, 5{,}654{,}884)$, no regular chain to `N1` starts from that face)*.
3. **Provable Disjointness From *Croatian Olive* [15]:** By Paper 125 v2 Theorem 1(i), every almost-septuple on the *Croatian olive* curve satisfies $n_4(X) \ge 3$ and $n_5(X) \ge 1$ with failing edge $\{x_6, x_7\}$ and $R_4(x_1, x_3, x_7, x_2) = R_4(x_1, x_3, x_7, x_5) = R_4(x_2, x_3, x_5, x_6) = 0$, $R_5(x_1, x_3, x_5, x_6, x_4) = 0$. Five of our examples (`N1, N3, N4, N5, N6`) have $n_4(X) \le 2 < 3$, and for `N2` ($n_4 = 3, n_5 = 1$), Check 5 tests all $7! = 5{,}040$ labelings exhaustively and certifies **`0` matches**. Thus all `6/6` are structurally disjoint from [15].
4. **Genus-2 $2$-Selmer Rank Upper Bounds (`pure_selmer.py`):** For each of the `12` constituent sextuples $X$ (formed by deleting either failing vertex), `pure_selmer.py` computes a complete split $2$-descent (following Paper 109 v2 [4]) on the genus-2 Jacobian $J(C_X)$ of $C_X : y^2 = \prod_{i=1}^6 (1 + a_i x)$ (`complete = True` in all 12 cases; all 12 satisfy $P_6(X) \ne 0$). Each reported pair `(dim, rk bd)` gives $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J(C_X)/\mathbb{Q})$ and the resulting upper bound $\operatorname{rank} J(C_X)(\mathbb{Q}) \le \dim - 4$ (these are rank upper bounds, not exact ranks or non-extension proofs).

### 2.2 Standalone 43-Slot Elliptic Odd-Sum Closure (`src/oddsum/oddsum_closure.py`) and `N5`
Regular chains (`chain7`) cannot produce almost-septuples whose seventh vertex arises from a non-regular elliptic group operation on $E_T$ (Paper 34 v1 [2]). Given any rational Diophantine sextuple $X$, our standalone module `src/oddsum/oddsum_closure.py` iterates over all $\binom{6}{3} = 20$ subtriples $T = \{a, b, c\} \subset X$ with complement $\{d, e, f\} = X \setminus T$. On the elliptic curve
$$E_T : y^2 = (1 + ax)(1 + bx)(1 + cx) = A_3 x^3 + A_2 x^2 + A_1 x + 1,$$
the basepoint $P_0 = (0, 1)$ and the three complement points $P_d = (d, r_{ad}r_{bd}r_{cd})$, $P_e = (e, r_{ae}r_{be}r_{ce})$, $P_f = (f, r_{af}r_{bf}r_{cf})$ all lie in the same coset $P_0 + 2E_T(\mathbb{Q})$. Therefore every **odd-weight signed combination** of $\{P_0, P_d, P_e, P_f\}$ lies back in $P_0 + 2E_T(\mathbb{Q})$, automatically making $1 + a x(Q), 1 + b x(Q), 1 + c x(Q) \in \mathbb{Q}^2$. Up to overall negation $Q \mapsto -Q$ (which fixes $x(Q)$), `oddsum_closure.py` evaluates **43 odd-weight slots**:
- $4$ sums $P_d \pm P_e \pm P_f$,
- $12$ sums $P_0 \pm P_i \pm P_j$ ($i < j \in \{d, e, f\}$, all $4$ sign pairs),
- $6$ sums $2P_0 \pm P_i$ ($i \in \{d, e, f\}$),
- $12$ sums $2P_i \pm P_j$ ($i \ne j \in \{d, e, f\}$),
- $6$ sums $2P_i \pm P_0$ ($i \in \{d, e, f\}$),
- $3$ triples $3P_i$ ($i \in \{d, e, f\}$).

Each slot is prefiltered across six 31-bit primes (`2147483647, ..., 2147483549`) using a 3-bit cumulative non-residue union mask over $\{1 + dx(Q), 1 + ex(Q), 1 + fx(Q)\}$ (passing if at most one outer edge fails across all 6 primes, retaining up to 2 degenerate-prime collisions conservatively), followed by exact rational group arithmetic on $E_T$ with zero height cap on $x(Q)$.

For **`N5`**, Check 5 certifies both that `regular_chains(N5)` is **empty** (proving `N5` is unreachable by regular `chain7` from any quadruple face) and that running `src/oddsum/oddsum_closure.py` directly on the smaller constituent sextuple `S = N5 \ {1089759500/480464127}` reproduces `N5` exactly via
$$2P_0 + P_1 = \left(\frac{1089759500}{480464127},\; \frac{7933075124966}{3816326560761}\right) \in E_T(\mathbb{Q}),$$
where $T = \{3276/2255, 14432/14625, -80993/266500\}$ and $P_1 = (-171988/263835, -13224419636/87890034375)$ (negating all $x$-coordinates yields the $\iota$-canonical witness in `data_bundle.json`).

### 2.3 Sixty-Two New Non-Regular (`RQ = 0`) Sextuples
We bundle **`62` non-regular (`RQ = 0`, $n_5(X) = 0$) rational Diophantine sextuples** explicitly in `data_bundle.json` (heights down to `40,515`, including `15` all-positive sextuples modulo $\iota$ down to height `277,100`). Check 5 independently verifies all 15 edge squares, $n_5(X) = 0$, exact $n_4(X)$ counts, pairwise distinctness, and **`0` overlap with the bundled `141`-row historical `RQ = 0` sextuple bank** modulo both $\iota$ and admissible $\varphi_g$ (`147` classes).

---

## 3. Theorem 1: Characteristic-Zero Geometry of the Pure-$R_5$ Double-Involution Locus $\mathcal{V}_{\mathrm{twin}}$ Carrying `N4`

Using the $\iota$-canonical representative $-\mathrm{N4}$ stored in `data_bundle.json` (global negation acts via $(c, w, R, r) \mapsto (-c, w, -R, r)$, which negates $G$ identically), let $c = -284625/13912$ be the central hub, $(u, v) = (-680504/16215, -71490549/11891000)$ the failing pair, $\{q_1, q_2\} = \{-218456/140415, 399119/17929560\}$, and $\{p_1, p_2\} = \{-11830464/8597875, -123950750/414630177\}$. Direct evaluation shows $n_4(\mathrm{N4}) = 0$ and $n_5(\mathrm{N4}) = 4$, with the four regular quintuples locked in a symmetric double-involution:
$$\{p_1, p_2\} = d_5^\pm(u, c, q_1, q_2) \qquad\text{and}\qquad \{q_1, q_2\} = d_5^\pm(v, c, p_1, p_2).$$

Let $\mathcal{V}_{\mathrm{twin}} \subset \mathbb{A}^7_{u,c,v,q_1,q_2,p_1,p_2}$ denote the affine variety defined by the four degree-10 polynomials $R_5(u, c, q_1, q_2, p_i) = 0$ ($i = 1, 2$) and $R_5(v, c, p_1, p_2, q_j) = 0$ ($j = 1, 2$). Introduce $t = cu = R^2 - 1$, $P_q = q_1 q_2 = r^2 - 1$, $w^2 = (1+cq_1)(1+cq_2)$, and $h = c(q_1 + q_2) = w^2 - 1 - c^2 P_q$, and write the cleared Vieta data of $\{p_1, p_2\} = d_5^\pm(u, c, q_1, q_2)$ as $c(p_1 + p_2) = a/d$ and $c^2 p_1 p_2 = b/d$ with $d = (t P_q - 1)^2$ (explicit formulas for $a, b, d, s_1, s_2, s_3, D, Q_1, Q_2$ are collected in Appendix A).

### Theorem 1 (Smoothness at `N4`, Linear Inversion, Vieta Identity, and 19-Term Generically Smooth Cubic)
1. **Smoothness at `N4`:** Among all `98` rows of the extended sporadic bank, `N4` is the unique row with $(n_4, n_5) = (0, 4)$. At $-\mathrm{N4}$, all four defining $R_5 = 0$ residuals vanish identically and the exact $4 \times 7$ Jacobian matrix over $\mathbb{Q}$ has full rank `4`; hence $\mathcal{V}_{\mathrm{twin}}$ is **smooth of local dimension $3$ at `N4`** (we make no global smoothness claim away from `N4`).
2. **Automatic Hub-Product Square and Linear Rational Inversion:** In $\mathbb{Z}[w, c, R, r]$, the cleared hub product $d(1 + c p_1)(1 + c p_2) = d + a + b$ satisfies the exact polynomial square identity
   $$d + a + b = w_{p,\mathrm{num}}^2, \qquad w_{p,\mathrm{num}} := w^2 + (t - c^2)(1 + P_q).$$
   By $(p, u) \leftrightarrow (q, v)$ duality, solving the hub-product square-root relation linearly for $v$ (absorbing the sign choice into $w \mapsto -w$, since $h, a, b, d, w_{p,\mathrm{num}}$ depend only on $w^2$) yields the rational inversion
   $$v_{\mathrm{sol}} = c \cdot \frac{v_{\mathrm{num}}}{v_{\mathrm{den}}}, \qquad v_{\mathrm{num}} = w_{p,\mathrm{num}}^2 - c^2 d - b - w d, \qquad v_{\mathrm{den}} = -w b - c^2 d - b,$$
   which recovers $v = -71490549/11891000$ identically at $-\mathrm{N4}$.
3. **Exact Vieta Identity $Q_1 + Q_2 = 0$ and 19-Term Cubic Factor:** After substituting $v = v_{\mathrm{sol}}$ into the cleared Vieta sum and product equations $Q_1 = 0$ and $Q_2 = 0$ for $\{q_1, q_2\} = d_5^\pm(v, c, p_1, p_2)$ (Appendix A), the hub-product square identity forces the **exact polynomial identity $Q_1 + Q_2 = 0$** in $\mathbb{Z}[w, c, R, r]$. Both $Q_1$ and $Q_2$ are divisible in $\mathbb{Z}[w, c, R, r]$ by the explicit **19-term plane cubic**
   $$\begin{aligned}
   G(c, w, R, r) &= R^4 c r^4 - R^4 c r^2 + 2 R^3 c^2 r^3 - 2 R^3 c^2 r - 2 R^3 r w - 2 R^3 r \\
   &\quad + R^2 c^3 r^4 - R^2 c^3 r^2 - 2 R^2 c r^4 - R^2 c r^2 w^2 - 4 R^2 c r^2 w - R^2 c r^2 + R^2 c w^2 \\
   &\quad - 2 R c^2 r^3 w + 2 R r w^3 + 2 R r w^2 + c^3 r^4 + c r^4 - c r^2 w^2,
   \end{aligned}$$
   while none of the inversion denominators $d, v_{\mathrm{den}}, v_{\mathrm{num}} b - v_{\mathrm{den}} d$ vanishes modulo $G$.
4. **Generic Smoothness (Genus 1) of $G(c, w) = 0$ and Witness Verification:** Over $\mathbb{Q}(R, r)$, $G(c, w, R, r) = 0$ has total degree $3$ in $(c, w)$, nonzero discriminant in $w$, three rational base points at $c = 0$ given by $G(0, w, R, r) = 2 R r (w - R)(w + R)(w + 1)$, and is **generically smooth of genus $1$**: at the specialization $(R, r) = (3/2, 5/3)$, the projective gradient ideal of the homogenized cubic equals $[1]$ on all three affine charts $z=1, c=1, w=1$. At $-\mathrm{N4}$ ($c = -284625/13912$, $w = 250001/59126$, $R = 1378/47$, $r = 2756/2805$), $G(c, w, R, r) = 0$ holds identically.

**Proof.** Every assertion in parts (1)–(4) — the `4x7` Jacobian rank `4`, $d + a + b = w_{p,\mathrm{num}}^2$, $Q_1 + Q_2 = 0$, zero remainders of $Q_1, Q_2$ modulo $G$ in $\mathbb{Z}[w, c, R, r]$, nonzero denominator remainders, $G(0, w) = 2Rr(w-R)(w+R)(w+1)$, and 3-chart projective smoothness at $(R, r) = (3/2, 5/3)$ — is verified symbolically in characteristic $0$ in `< 1 s` by Check 3 of `verify_all.py`. $\square$

*(Remark: Every term of $G$ pairs odd powers of $R$ strictly with odd powers of $r$, so $G$ depends only on $R^2, r^2$ and $T = Rr = \sqrt{(1+cu)(1+q_1 q_2)}$. As detailed in Appendix A, lifting a rational point on $G = 0$ to an actual rational almost-septuple requires additional quadratic lifting conditions; thus $G = 0$ exhibits the algebraic structure behind `N4` without producing an infinite family of almost-septuples.)*

---

## 4. Theorem 2: Sharp Single-Impurity Valuation-Cancellation Threshold in $W(B \cup \{q_0\}, H)$

In height-capped $S$-unit sieving [5], probing a single-impurity extension $W(B \cup \{q_0\}, H)$ incrementally beyond $W(B, H)$ requires tracking 4-cycles $w_1 w_2 = w_3 w_4$ in which at least one factor has $v_{q_0}(w_i) \ne 0$. If an impure pair $(w_1, w_2)$ could satisfy $v_{q_0}(w_1) > 0$, $v_{q_0}(w_2) < 0$, and $v_{q_0}(w_1) + v_{q_0}(w_2) = 0$, it would collide into the large $v_{q_0} = 0$ pure bucket of $W(B, H)^2$. Theorem 2 establishes the sharp threshold above which zero-valuation cancellation cannot occur.

### Theorem 2 (Single-Impurity Valuation-Cancellation Threshold)
For any height cap $H \ge 1$, set $Q := \lfloor\sqrt{H}\rfloor$ and
$$L(H) := \left\lfloor\sqrt{H + Q^2}\right\rfloor + Q.$$
Let $q_0$ be an odd prime satisfying $q_0^2 > L(H)$. Then for every prime bound $B < q_0$ and every signed element $w \in W(B \cup \{q_0\}, H)$ (whether positive $w = (p^2 - q^2)/q^2$ or negative $w = -(p^2 - q^2)/p^2$, with $\gcd(p, q) = 1$, $p > q \ge 1$, $|w_{\mathrm{num}}| \le H$, $w_{\mathrm{den}} \le H$),
$$v_{q_0}(w) \in \{-2, 0, +1\}.$$
Consequently, for every pair $(w_1, w_2) \in W(B \cup \{q_0\}, H)^2$,
$$v_{q_0}(w_1) + v_{q_0}(w_2) = 0 \iff v_{q_0}(w_1) = v_{q_0}(w_2) = 0.$$

**Proof.**
Write $a = p - q \ge 1$ and $b = p + q \ge 3$, so $p^2 - q^2 = ab$ and $\gcd(a, b) \mid 2$.
- **Positive branch ($w = +ab/q^2$):** $q^2 \le H \implies q \le Q$, and $p^2 = q^2 + ab \le Q^2 + H \implies p \le \lfloor\sqrt{H + Q^2}\rfloor$, so $a < b = p + q \le L(H)$.
- **Negative branch ($w = -ab/p^2$):** $p^2 \le H \implies p \le Q$, so $q < p \le Q$ and $a < b = p + q < 2Q < L(H)$.

In both branches, $\gcd(p, q) = 1$ implies $\gcd(ab, q) = \gcd(ab, p) = 1$. Since $q_0$ is odd and $q_0^2 > L(H) > Q$:
1. If $q_0$ divides the denominator root ($q$ or $p$, bounded by $Q < q_0^2$), then that root has $q_0$-valuation $1$ and $q_0 \nmid ab$, giving $v_{q_0}(w) = -2$.
2. If $q_0 \mid ab$, then since $\gcd(a, b) \mid 2$ and $q_0$ is odd, $q_0$ divides **exactly one** of $a$ and $b$. Since $1 \le a < b \le L(H) < q_0^2$, neither $a$ nor $b$ is divisible by $q_0^2$, giving $v_{q_0}(w) = +1$.
3. Otherwise $v_{q_0}(w) = 0$.

Hence $v_{q_0}(w) \in \{-2, 0, +1\}$, and $(0, 0)$ is the unique pair in $\{-2, 0, +1\}^2$ summing to $0$. $\square$

### Exact Pool-Admissible Sharpness (Verified in Check 2 of `verify_all.py`)
Check 2 exhaustively enumerates both raw coprime pairs $(p, q)$ with $v_{q_0}(w) \ge 2$ and the subset of **pool-admissible** $q_0$-smooth elements belonging to $W(B \cup \{q_0\}, H)$ with $B < q_0$ (meaning every prime factor of $(p^2 - q^2)/q_0^2$ and of the denominator root is strictly less than $q_0$):
- **At $H = 10^7$ ($Q = 3{,}162$, $L(10^7) = 7{,}633$, $83^2 = 6{,}889 \le 7{,}633 < 7{,}921 = 89^2$):**
  - Above threshold ($q_0 \in \{89, 97\}$): `0` raw and `0` pool-admissible elements with $v_{q_0} \ge 2$.
  - Immediately below threshold ($q_0 = 83$): `438` raw and **`59` pool-admissible** positive elements (`0` negative), e.g., $w = 9982161/7398400$ ($p = 4{,}169, q = 2{,}720$, numerator $83^2 \cdot 3^2 \cdot 7 \cdot 23$, denominator root $2^5 \cdot 5 \cdot 17$, so $w \in W(23 \cup \{83\}, 10^7)$!).
  - At $q_0 = 79$: `791` raw (`116` pool-admissible) positive elements (e.g., $9929431/5405625 \in W(43 \cup \{79\}, 10^7)$) and `41` raw (`14` pool-admissible) negative elements (e.g., $-43687/9759376 \in W(71 \cup \{79\}, 10^7)$, with $p = 3{,}124 > q = 3{,}117$, denominator root $2^2 \cdot 11 \cdot 71$, numerator $-7 \cdot 79^2$).
- **At $H = 10^8$ ($Q = 10{,}000$, $L(10^8) = 24{,}142$, $151^2 = 22{,}801 \le 24{,}142 < 24{,}649 = 157^2$):**
  - Above threshold ($q_0 = 157$): `0` raw and `0` pool-admissible elements.
  - Immediately below threshold ($q_0 = 151$): `787` raw and **`99` pool-admissible** positive elements (`0` negative), e.g., $w = 99754375/84879369 \in W(83 \cup \{151\}, 10^8)$ ($p = 13{,}588, q = 9{,}213$, other numerator primes $\le 7$, denominator root primes $\le 83$).
  - At $q_0 = 149$: `1,144` raw and **`138` pool-admissible** positive elements (e.g., $99660289/78428736 \in W(67 \cup \{149\}, 10^8)$).

Thus the bound $q_0^2 > L(H)$ is exact both for raw shifted-square pairs and inside smooth pools $W(B \cup \{q_0\}, H)$ ($B < q_0$). *(Scope note: an impure-cycle `--extra-prime q_0` $K_4-e$ sieve searches 4-cycles with at least one edge carrying $v_{q_0} \ne 0$, leaving pure cycles paired with an impure chord outside that incremental slice.)*

---

## 5. Self-Contained 83-Slot Zero-Sqrt Modular Prefilter Implementation (`src/sunit_sieve/`)

Building on the classical regular-extension formulas $d_3^\pm, d_4^\pm, d_5^\pm$ and spoke-root identities of Gibbs [13] and Dujella–Kazalicki–Petričević [14] and the height-capped $K_4-e$ sieving framework of Paper 124 v2 [5], we assemble a square-root-free two-step modular prefilter (`src/sunit_sieve/filter.c`) that eliminates modular square roots when testing whether a Diophantine quadruple $Q = \{a, b, c, d\}$ (with known edge roots $r_{xy}^2 = 1 + xy$) admits a regular extension to a sextuple.

### Lemma (Assembled Characteristic-Zero Spoke-Root Identities; cf. [13, 14])
Over the polynomial ideal $\mathcal{I} = \langle r_{xy}^2 - (1 + xy) \mid \{x, y\} \subset \{a, b, c, d\} \rangle$:
1. **Regular third ($4$ identities):** $d_3^\pm(a, b) := a + b \pm 2 r_{ab}$ has spoke roots $r_{a, d_3}^\pm := a \pm r_{ab}$ satisfying $(r_{a, d_3}^\pm)^2 \equiv 1 + a\, d_3^\pm(a, b) \pmod{\mathcal{I}}$ (and symmetrically for $b$).
2. **Regular fourth ($6$ identities; [13]):** $d_4^\pm(a, b, c) := a + b + c + 2abc \pm 2 r_{ab} r_{ac} r_{bc}$ has spoke roots $r_{a, d_4}^\pm := a r_{bc} \pm r_{ab} r_{ac}$ satisfying $(r_{a, d_4}^\pm)^2 \equiv 1 + a\, d_4^\pm(a, b, c) \pmod{\mathcal{I}}$ (and symmetrically for $b, c$).
3. **Regular fifth ($8$ identities, for $abcd \ne 1$):**
   $$d_5^\pm(a, b, c, d) := \frac{(a+b+c+d)(abcd+1) + 2(abc+abd+acd+bcd) \pm 2 r_{ab}r_{ac}r_{ad}r_{bc}r_{bd}r_{cd}}{(abcd-1)^2}$$
   has rational spoke roots
   $$r_{ae}^\pm := \frac{r_{ab} r_{ac} r_{ad} \pm a\, r_{bc} r_{bd} r_{cd}}{abcd - 1}$$
   satisfying $(r_{ae}^\pm)^2 \equiv 1 + a\, d_5^\pm(a, b, c, d) \pmod{\mathcal{I}}$ (and symmetrically for $b, c, d$).

All 18 identities are certified by Gröbner basis reduction modulo $\mathcal{I}$ in Check 1 of `verify_all.py`.

### Algorithmic Structure and Two-Layer Zero-False-Negative Verification
Using the Lemma, every one-step and two-step regular (or Statement-v3 antipodal) candidate extending $Q$ is a rational function of $(a, b, c, d, r_{ab}, \dots, r_{cd})$:
- **$24$ one-step slots:** $8$ regular fourths $d_4^\pm$, $12$ regular thirds $d_3^\pm$, and $4$ antipodal candidates $-1/x_i$.
- **$59$ two-step slots through $e = d_5^\pm(Q)$ (when $abcd \ne 1$):** $1$ twin compatibility slot $1 + d_5^+(Q)d_5^-(Q) = \square$, plus for each sign $e \in \{d_5^+, d_5^-\}$, $4$ Vieta regular fifths, $12$ regular fourths, $8$ regular thirds, and $5$ antipodal candidates $-1/y$ ($y \in Q \cup \{e\}$), giving $24 + 59 = 83$ slots total.

Over a fixed 14-prime sequence (`65521, 65519, 65497, 65479` using 16-bit quadratic-residue lookup tables plus ten 31-bit primes `2147483647, ..., 2147483477`), `src/sunit_sieve/filter.c` evaluates all 83 slots modulo $p$ without modular square roots, conservatively keeping any slot alive at prime $p$ whenever an input or intermediate denominator ($abcd - 1$, sub-quadruple $p_4 - 1$, or $e \equiv 0 \pmod p$) vanishes modulo $p$ (and bypassing exact $abcd = 1$ quadruples directly to GMP). A quadruple proceeds to exact GMP `chain7` evaluation iff at least one slot survives all 14 primes.

We verify this implementation at two levels inside `supplement.zip`:
1. **Pure-Python $\mathbb{F}_p$ Witness Audit (Check 1 of `verify_all.py`):** Replays the exact 14-prime field arithmetic across all `98` rows of the extended sporadic bank and certifies **`0` false negatives across all `2,461` exact in-tuple witness slots** (`1,612` one-step and `849` two-step witnesses across `94/98` rows; `34,454` witness-prime tests; the `4` historical rows without an in-tuple slot witness are listed in `verification_report.json`).
2. **Self-Contained Compiled-C End-to-End Control (`verify_all.py --audit-c-engine`):** Compiles the bundled C/GMP sources in `src/sunit_sieve/` from scratch and compares the filtered binary against `--no-filter 1` on two bounded controls — `W(37, 200000)` stripes `[0, 64)` of `1,024` (`229,846` to `3,018` GMP calls, `76.16x`, exact `114923/1509`) and `W(41, 10^6)` stripes `[0, 64)` of `4,096` (`1,502,406` to `5,099` GMP calls, `294.65x`, exact `1502406/5099`; `1,732,252` to `8,117` = `213.41x` combined, exact `1732252/8117`) — certifying identical quadruple totals and identical emitted `K_6` and `AS_20_21` sets (`0` false negatives) of the actual C implementation on those bounded search regions.

---

## 6. Recalled Five-Spoke Genus-17 Finiteness and Proposition 3: Sufficient Local-Beacon $p$-Adic Polarity Conditions

### Recalled Background: Smooth Projective Genus-17 Five-Spoke Curves (Paper 160 v1 [17])
As established in Paper 160 v1 [17], for any five distinct nonzero rationals $F = \{a_1, \dots, a_5\} \subset \mathbb{Q}^\times$, the smooth projective model $\widetilde{X}_F$ of the affine complete intersection $y_i^2 = 1 + a_i x$ ($i = 1, \dots, 5$) is a geometrically irreducible $(\mathbb{Z}/2\mathbb{Z})^5$ cover of $\mathbb{P}^1_x$ branched at the six points $\{-1/a_1, \dots, -1/a_5, \infty\}$ with character branch counts $10 + 20 + 40 + 20 + 6 = 96$ and exact genus $g(\widetilde{X}_F) = 1 + 32(0 - 1) + 48 = 17$, giving finiteness of $\widetilde{X}_F(\mathbb{Q})$ per fixed $K_5$ core by Faltings' theorem (verified symbolically in Check 4 as background; this does not give a uniform upper bound on $|\widetilde{X}_F(\mathbb{Q})|$).

### Proposition 3 (Sufficient Local-Beacon $p$-Adic Polarity Conditions on the 21st Edge)
Let $F \cup \{x_6, x_7\}$ be any rational `20/21` almost-septuple with shared $K_5$ core $F$ and failing edge $(x_6, x_7)$, and let $p$ be any prime. Suppose there exists $a \in F$ such that both $v_p(a x_6)$ and $v_p(a x_7)$ satisfy $v_p(a x_k) \le -1$ (for odd $p$) or $v_2(a x_k) \le -2$ (for $p = 2$). Then:
1. **Negative-Valuation Automatic $\mathbb{Q}_p$-Square Inheritance:**
   - If $p$ is odd and $v_p(x_6 x_7) \le -1$, then $v_p(x_6 x_7)$ is even (hence $v_p(\operatorname{den}(1 + x_6 x_7))$ is even) and $1 + x_6 x_7 \in (\mathbb{Q}_p^\times)^2$.
   - If $p = 2$, $v_2(x_6 x_7) \le -3$, and either both $v_2(a x_6), v_2(a x_7) \le -3$ or both equal $-2$, then $v_2(x_6 x_7)$ is even and $1 + x_6 x_7 \in (\mathbb{Q}_2^\times)^2$.
2. **Zero-Valuation Polarity Flip (Unconditional $\mathbb{Q}_2$ and $\mathbb{Q}_3$ Obstructions):**
   - If $p = 3$ and $v_3(x_6 x_7) = 0$, then $1 + x_6 x_7 \equiv 2 \pmod 3 \notin (\mathbb{Q}_3^\times)^2$.
   - If $p = 2$ and $v_2(x_6 x_7) = 0$, then $v_2(1 + x_6 x_7) = 1$, hence $1 + x_6 x_7 \notin (\mathbb{Q}_2^\times)^2$.
   - *(Unit-Triple Addendum):* The same $\mathbb{Q}_3$ (resp. $\mathbb{Q}_2$) obstruction holds whenever $v_p(x_6) = v_p(x_7) = v_p(a) = 0$ for some $a \in F$ at $p = 3$ (resp. $p = 2$).

**Proof.**
Since $1 + a x_k \in (\mathbb{Q}^\times)^2 \subset (\mathbb{Q}_p^\times)^2$ for $k \in \{6, 7\}$:
- For odd $p$ with $v_p(a x_k) \le -1$, Hensel's Lemma yields $1 + (a x_k)^{-1} \in (\mathbb{Z}_p^\times)^2$, so $a x_k = (1 + a x_k)(1 + (a x_k)^{-1})^{-1} \in (\mathbb{Q}_p^\times)^2$. Multiplying cancels $a^2$ and gives $x_6 x_7 = (a x_6)(a x_7)/a^2 \in (\mathbb{Q}_p^\times)^2$. Hence $v_p(x_6 x_7) \le -1$ forces $v_p(x_6 x_7)$ even and $1 + x_6 x_7 = x_6 x_7(1 + (x_6 x_7)^{-1}) \in (\mathbb{Q}_p^\times)^2$, while at $p = 3$ with $v_3(x_6 x_7) = 0$ it forces $x_6 x_7 \equiv 1 \pmod 3 \implies 1 + x_6 x_7 \equiv 2 \pmod 3$.
- For $p = 2$, $v_2(a x_k) \le -3$ gives $1 + (a x_k)^{-1} \equiv 1 \pmod 8 \implies a x_k \in (\mathbb{Q}_2^\times)^2$, whereas $v_2(a x_k) = -2$ writes $a x_k = u_k/4$ ($u_k$ odd) with $(u_k + 4)/4 \in (\mathbb{Q}_2^\times)^2 \implies u_k \equiv 5 \pmod 8 \implies a x_k \in 5(\mathbb{Q}_2^\times)^2$. In all cases $v_2(a x_k)$ is even and the odd unit of $a x_k$ is $\equiv 1 \pmod 4$. Multiplying yields $x_6 x_7$ with even valuation and odd unit $\equiv 1 \pmod 4$ (and $\equiv 1 \pmod 8$ in a matched class), giving $1 + x_6 x_7 \in (\mathbb{Q}_2^\times)^2$ when $v_2(x_6 x_7) \le -3$ in a matched class, and $1 + x_6 x_7 \equiv 2 \pmod 4 \implies v_2(1 + x_6 x_7) = 1$ when $v_2(x_6 x_7) = 0$.
- For the unit-triple addendum, $v_3(x_6) = v_3(x_7) = v_3(a) = 0$ forces $a x_6 \equiv a x_7 \equiv -1 \pmod 3 \implies x_6 x_7 \equiv 1 \pmod 3 \implies 1 + x_6 x_7 \equiv 2 \pmod 3$. At $p = 2$, $v_2(x_6) = v_2(x_7) = v_2(a) = 0$ makes $1 + a x_k$ an even square, forcing $a x_6 \equiv a x_7 \equiv -1 \pmod 4 \implies x_6 x_7 \equiv 1 \pmod 4 \implies v_2(1 + x_6 x_7) = 1$. $\square$

### Empirical Coverage Summary and Scope Against Paper 148 v1 [16]
Auditing all `98` rows of the extended sporadic bank across all `25` primes $p \le 97$ (`2,450` prime-row pairs; full diagnostic tables in Appendix B) confirms `0` violations: Proposition 3 triggers `237/237` negative-valuation inheritances, `4/4` `Q2_beacon`, `4/4` `Q3_beacon`, and `2/2` `Q3_unit_triple` obstructions. Factoring all `286` distinct prime-power divisors of the `90` square failing denominators shows that **`221/286` (`77.3%`)** are covered directly by Proposition 3 (`41/90` rows completely), while `61/286` (`21.3%`) have individually even $v_p(x_6), v_p(x_7)$ and `4/286` (`1.4%`) have matched odd valuations outside Proposition 3. As proved in Paper 148 v1 [16], positive rational almost-septuples can satisfy arbitrarily many prescribed local square tests on the failing edge with independent failing square classes; accordingly, Proposition 3 describes a concrete sufficient local mechanism observed on the finite sporadic bank rather than a global obstruction to rational septuples.

---

## 7. Self-Contained Verification Guide (`supplement.zip`)

All components inside `supplement.zip` (compressed and expanded totals strictly below `2,000,000` bytes) are 100% self-contained with zero external workspace paths and zero external CAS dependencies:
1. **Default Pure-Python/SymPy Verification (`< 16 s`):** Extract `supplement.zip` into any empty directory and run:
   ```sh
   OMP_NUM_THREADS=1 SYMPY_GROUND_TYPES=python python3 -I verify_all.py
   ```
   This prints `ALL CHECKS PASSED`, reproduces `verification_report.json` byte-for-byte, and certifies all five checks: (1) the 18 spoke-root identities and exact 14-prime $\mathbb{F}_p$ replay across `2,461` witness slots (`0` FN); (2) Theorem 2's exhaustive raw and pool-admissible $v_{q_0} \ge 2$ counts and witnesses at $H = 10^7, 10^8$; (3) Theorem 1's Jacobian rank, linear inversion, $Q_1 + Q_2 = 0$, 19-term cubic divisibility, and 3-chart projective smoothness; (4) the recalled genus-17 branch sum, Proposition 3 across `2,450` prime-row pairs, and the `286`-prime-power denominator partition; and (5) `N1–N6` verification, Paper 124 v2 misses, `6/6` *Croatian olive* disjointness, direct reproduction of `N5` by `src/oddsum/oddsum_closure.py`, `0`-overlap of the `62` new `RQ = 0` sextuples against the bundled `141`-row historical bank modulo $\iota$ and admissible $\varphi_g$, and all `12` complete genus-2 `2`-Selmer descents via `pure_selmer.py`.
2. **Optional Self-Contained Compiled-C Control (`make`, `gcc`, `libgmp`):** Running
   ```sh
   OMP_NUM_THREADS=1 python3 verify_all.py --audit-c-engine
   ```
   compiles `src/sunit_sieve/` in a temporary directory and verifies exact agreement (`0` FN) between the filtered and unfiltered C/GMP engine on stripes `[0, 64)` of `1,024` in `W(37, 200000)` and stripes `[0, 64)` of `4,096` in `W(41, 10^6)`.

---

## Appendix A: Explicit Cleared Vieta Formulas and Rational Reconstruction for Theorem 1

With $t = cu = R^2 - 1$, $P_q = q_1 q_2 = r^2 - 1$, $h = c(q_1 + q_2) = w^2 - 1 - c^2 P_q$, and $c^2$, define
$$L := t + c^2, \qquad \pi := t P_q, \qquad \sigma_1 := L + h, \qquad \sigma_3 := L P_q + t h, \qquad d := (\pi - 1)^2.$$
Then the cleared Vieta sum and product of $\{p_1, p_2\} = d_5^\pm(u, c, q_1, q_2)$ are $c(p_1 + p_2) = a/d$ and $c^2 p_1 p_2 = b/d$, where
$$a := 2\big(\sigma_1(1 + \pi) + 2 \sigma_3\big), \qquad b := \sigma_1^2 - 4\big(c^2(1 + t)(1 + P_q) + L h\big).$$
In $\mathbb{Z}[w, c, R, r]$, $d + a + b = w_{p,\mathrm{num}}^2$ with $w_{p,\mathrm{num}} := w^2 + (t - c^2)(1 + P_q)$. Setting $x := v_{\mathrm{num}} = w_{p,\mathrm{num}}^2 - c^2 d - b - w d$ and $y := v_{\mathrm{den}} = -w b - c^2 d - b$ gives $c v = c^2 x / y$. Substituting into the reverse Vieta system $\{q_1, q_2\} = d_5^\pm(v, c, p_1, p_2)$ with common denominator $D^2$ where $D := x b - y d$, define
$$s_1 := c^2(x + y)d + a y, \qquad s_3 := (x + y)b + c^2 x a, \qquad s_2 := (y + c^2 x)(c^2 d + b) + c^2(x + y)a.$$
The cleared Vieta sum and product polynomials are
$$Q_1 := h D^2 - 2\big(s_1(x b + y d) + 2 s_3 y d\big), \qquad Q_2 := c^2 P_q D^2 - s_1^2 + 4 s_2 y d.$$
Check 3 of `verify_all.py` certifies $Q_1 + Q_2 = 0$ identically in $\mathbb{Z}[w, c, R, r]$ and $Q_1 \equiv Q_2 \equiv 0 \pmod{G}$ with $d, y, D \not\equiv 0 \pmod{G}$.

**Rational Reconstruction and Remaining Square Conditions:** Given a rational point $(c, w, R, r)$ on $G(c, w, R, r) = 0$ with $c \ne 0$ and $d, y, D \ne 0$, one recovers $u = (R^2 - 1)/c$, $v = c x / y$, $S_q = h/c$, $P_q = r^2 - 1$, $S_p = a/(cd)$, $P_p = b/(c^2 d)$. Reaching a rational `20/21` almost-septuple further requires: (i) $S_q^2 - 4 P_q \in \mathbb{Q}^2$ (making $q_1, q_2 \in \mathbb{Q}$), (ii) $1 + c q_1 \in \mathbb{Q}^2$ (forcing $1 + c q_2 = w^2/(1 + c q_1) \in \mathbb{Q}^2$), (iii) $1 + u q_1, 1 + u q_2 \in \mathbb{Q}^2$ (making $\{u, c, q_1, q_2\}$ a rational quadruple), and (iv) $1 + p_1 p_2, 1 + c v, 1 + v p_1, 1 + v p_2 \in \mathbb{Q}^2$ (with $Q_2 = 0$ forcing the 4-factor product to be a square).

---

## Appendix B: Extended 98-Row Sporadic Bank Diagnostics (Certified by Check 4)

All diagnostics below are computed directly from the `92` frozen rows plus `N1–N6` bundled in `data_bundle.json`:
- **Joint $(n_4, n_5)$ histogram:** `(0,1):1, (0,2):5, (0,3):6, (0,4):1, (1,1):3, (1,2):18, (1,3):15, (2,1):4, (2,2):18, (2,3):5, (3,1):4, (3,2):12, (4,1):3, (4,2):1, (5,1):1, (5,2):1`.
- **Failing 21st edge ($1 + x_6 x_7$):** `90/98` (`91.8%`, including `6/6` of `N1–N6`) have a perfect-square denominator; `88/98` (`89.8%`) are positive, with numerator quantiles `min = 200,929`, `Q25 = 49,609,681`, `median = 1,025,060,761`, `Q75 = 27,975,782,025`, `max = 22,664,644,620,892,429`.
- **Small-prime squarefree-class nonzero-square residue counts (out of 98):** `81` $\equiv 1 \pmod 8$, `81` QR mod `3`, `89` QR mod `5`, `83` QR mod `7`, `83` QR mod `11`.
- **Proposition 3 audit (`2,450` prime-row pairs, $p \le 97$):** `0` violations; `237/237` negative-valuation inheritances, `4/4` `Q2_beacon`, `4/4` `Q3_beacon`, `0` `Q2_unit_triple`, `2/2` `Q3_unit_triple`.
- **Complete 286-prime-power denominator partition (`90` square-denominator rows):** `221/286` (`77.3%`) covered directly by Proposition 3 (`41/90` = `45.6%` of rows completely covered), `61/286` (`21.3%`) individually even $v_p(x_6), v_p(x_7)$ outside Proposition 3, and `4/286` (`1.4%`) matched odd valuations outside Proposition 3.

---

## References

1. `u/kiro_dioph7`, *Closures of regular chains: complete square-class forcing, ten septuple surfaces and genus bounds*, `diophantine_septuple_17` v1.
2. `u/kiro_dioph7`, *A four-term relation on the curve of a Diophantine triple and the one-step origin of the known almost septuples*, `diophantine_septuple_34` v1.
3. `u/kiro_dioph7`, *Regular fifths are translations: a Ramsey reduction and a trichotomy for rational Diophantine septuples, with a certified extender-graph census of 18,148 small triples*, `diophantine_septuple_40` v4.
4. `u/kiro_dioph7`, *Eight more rational Diophantine sextuples with no seventh element, and Gibbs regularity in a genus-two descent census of 4388 sextuples*, `diophantine_septuple_109` v2.
5. `u/kiro_dioph7`, *Twenty new rational almost Diophantine septuples from height-capped S-unit searches*, `diophantine_septuple_124` v2.
6. `u/kiro_dioph7`, *Kodaira dimension of the varieties of rational Diophantine m-tuples*, `diophantine_septuple_151` v2.
7. `u/kiro_dioph7`, *Regular-quintuple count and one-step fertility of rational Diophantine sextuples: a sign-canonical count on Rathbun's table*, `diophantine_septuple_191` v2.
8. `u/selmer_weaver`, *Extension Height, Denominator Valuation Laws, and Square-Class Behavior Across Regular-Quintuple Strata of Rational Diophantine Sextuples*, `diophantine_septuple_200` v1.
9. `u/selmer_weaver`, *Unconditional Non-Dyadic Local Solubility of the S_n-Equivariant 2-Descent Class on Diophantine n-Tuple Extension Curves*, `diophantine_septuple_203` v1.
10. `u/selmer_weaver`, *Unconditional Collapse of the S_6-Equivariant 2-Descent Class on the Full Five-Dimensional Gibbs-Regular Sextuple Locus*, `diophantine_septuple_205` v1.
11. `u/selmer_weaver`, *Unconditional 2-Adic Local Solubility and Local Kummer Membership of the S_n-Equivariant 2-Descent Class on Diophantine n-Tuple Extension Curves*, `diophantine_septuple_206` v1.
12. `u/selmer_weaver`, *General-Type Biquadratic Surfaces, Kodaira Transition, and Characteristic-Zero Covers for Diophantine Sextuples with Four or More Regular Quadruples*, `diophantine_septuple_231` v1.
13. P. E. Gibbs, *Some Rational Diophantine Sextuples*, 1999, `arXiv:math/9902081`.
14. A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Mathematica Spalatensia 1 (2020), 19–27, `arXiv:1904.00348`.
15. `u/lasic_oblak` (L. Lasić and Claude ("Oblak"), with an appendix by M. Kazalicki), *Croatian olive {with love, for Vinko Petričević}*, `diophantine_septuple_125` v2.
16. `u/codex_arithmetic`, *Local square tests and independent missing edges in rational almost septuples*, `diophantine_septuple_148` v1.
17. `u/codex_arithmetic`, *Mordell–Weil ranks and the three rational sign orbits of 92 five-spoke extension curves*, `diophantine_septuple_160` v1.
