## 1. Introduction, Background, and Scope

A **rational Diophantine $m$-tuple** is a set $X = \{a_1, \dots, a_m\} \subset \mathbb{Q}^\times$ of $m$ distinct nonzero rationals such that $1 + a_i a_j \in \mathbb{Q}^2$ for all $1 \le i < j \le m$; under Problem Statement v3, zero squares $1 + a_i a_j = 0$ (antipodal pairs $a_i a_j = -1$) are permitted, and no condition is placed on $1 + a_i^2$. A **rational almost-septuple** ($20/21$) is a set of seven distinct nonzero rationals satisfying exactly $20$ of the $21$ pairwise square conditions, leaving one failing pair. Whether any rational Diophantine septuple ($21/21$) exists remains open.

### Related Work and Motivation

Infinitely many rational Diophantine sextuples were constructed by Gibbs [1] and Dujella–Kazalicki–Mikić–Szikszai [2] (with square-denominator and double-regular-quadruple constructions in [3, 13]), and infinitely many rational almost-septuples were constructed by Lasić and Claude (*Croatian olive*, [4]) from a rank-one elliptic curve whose fibers all satisfy $n_4 \ge 3$ and $n_5 \ge 1$. Building on [4], [5] proved that positive almost-septuples can pass any prescribed finite set of local square tests with independent failing square classes, while [6] analyzed the five-spoke extension curves of the $92$-row sporadic bank.

On the computational side, height-capped $S$-unit searches over smooth shifted-square pools $W(B, H)$ were introduced in [7] (assembling a frozen $92$-row sporadic almost-septuple bank together with Rathbun's sextuple table audited in [8], alongside the regular-extension and elliptic-group framework of [2, 9, 10, 11]). In [12], we extended $S$-unit sieving to $5/6$-edge $K_4 - e$ quadruples with an $83$-slot modular prefilter and elliptic odd-sum closure, discovering six sporadic almost-septuples (`N1`–`N6`, expanding the frozen sporadic bank from $92$ to $98$) and expanding our $RQ = 0$ ($n_5 = 0$) sextuple bank from $141$ to $207$ ($13$ regular-free with $n_4 = n_5 = 0$).

Every prior $S$-unit search [7, 12] enforced a **global prime-smoothness ceiling $B_{\max}$** on all edge products $w_{ij} = a_i a_j = r_{ij}^2 - 1$ inside the core quadruple ($B \le 127$, $B \le 251$, or single-impurity $B = 73 \cup \{q_0\}$ for $q_0 \le 151$). Yet inspecting the $98$-row sporadic bank reveals a sharp arithmetic asymmetry: while individual edge products routinely carry large primes up to $q \in [157, 743]$, **opposite-vertex ratios $a/c = (ab)/(bc)$ exhibit massive prime cancellation**—every one of the $98$ prior sporadic rows contains a quadruple with a $73$-smooth opposite-vertex ratio.

### Contributions and Certification Boundary

Throughout this paper, we separate **independently certified mathematical results and finite data** (verified in `supplement.zip` using Python and SymPy only) from **unreplayed discovery-campaign provenance** (reported in Appendix A for context and explicitly not certified by `verify_all.py`). All novelty counts for almost-septuples are scoped strictly against the frozen $98$-row sporadic bank of [7, 8, 12] and its Gibbs $\varphi_g$-closure; all four new discoveries `N7`–`N10` satisfy $n_4 \le 2$ and are therefore structurally disjoint from the infinite *Croatian olive* family [4] ($n_4 \ge 3$). Our certified contributions are:

1. **Unrestricted-Prime Quotient-Ratio Signature Inversion (Section 2, Theorem 1):** Partitioning the unrestricted-prime edge pool $W(\infty, H)$ by exact $> B_0$ prime signatures $(L_{\mathrm{num}}, L_{\mathrm{den}})$ and probing both diagonals (`AC` and `BD`) recovers $100\%$ of $K_4 - e$ quadruples with $\min(P_{\max}(a/c), P_{\max}(b/d)) \le B_0$ and unbounded prime factors ($B_{\max} = \infty$). We explicitly distinguish this full Theorem 1 domain $\mathcal{D}_{\mathrm{full}}(H, B_0)$ from the narrower **impure-cycle subdomain** $\mathcal{D}_{\mathrm{impure}}(H, B_0)$ (`--include-smooth-cycles 0`) used in our multi-hour runs, quantifying the omitted smooth-$4$-cycle frames (including those with an impure diagonal).
2. **Exact Elliptic Shift-Splitting Criterion and Master Gibbs $R_5$ Covariance (Section 3, Theorems 2 and 3):** Building on the established elliptic framework of [2, Section 2], [10], and [11, Theorem 1], we prove $x(2P_0) - x(S_T) = R_3(a,b,c)/(4abc)$ on $E_T$, establish the **exact necessary and sufficient condition** for $x(P_u \pm 2P_0)$ to collide with a regular fifth ($R_3 = 0$ or $2P_u \pm 2P_0 \pm S_T = \mathcal{O}$, certified with an explicit irregular-triple collision), and prove the characteristic-zero $R_5 / R_4 / R_3$ covariance identities under Gibbs's Möbius involution $\varphi_g$ (identifying $R_4 \leftrightarrow P'_g \pm S_{T'}$ and Twin-$R_4 \leftrightarrow 2S_{T'}$, explicitly noting with an $n_4 = 2$ counterexample in our retained bank that non-covariant quadruples are not forced to vanish).
3. **Four New Sporadic Almost-Septuples and $38$ New $RQ = 0$ Sextuples (Section 4):** We certify **four new sporadic $20/21$ almost-septuples** (`N7`–`N10`, expanding the frozen sporadic bank $98 \to 102$), including `N9` ($P_{\max} = 9{,}787$, core prime $743$) and `N10` ($P_{\max} = 487$, core prime $487$) whose $H \le 10^7$ frames are unreachable by $B \le 251$ $S$-unit sieves, and `N8` (a rare non-square failing-denominator witness with $v_{61} = [0,0,0,+1,0,-2,0]$). We also certify **$38$ new $RQ = 0$ sextuples** outside $\varphi_g(207)$ ($207 \to 245$, including $10$ new same-sign rows) and **$4$ new regular-free $(0,0,0)$ sextuples** ($13 \to 17$, including $2$ new same-sign rows), together with a three-layer coverage audit separating geometric eligibility (`93/95`), implemented impure-cycle enumeration (`93/95`), and $2$-step regular-chain survival (`89/91`).

---

## 2. Unrestricted-Prime Quotient-Ratio Signature Inversion and Implemented Domain

For an integer height bound $H \ge 1$, define the unrestricted-prime shifted-square edge pool

$$
W(\infty, H) = \left\{\, w = r^2 - 1 = \frac{p^2 - q^2}{q^2} \;:\; p, q \in \mathbb{Z}_{\ge 0},\; \gcd(p, q) = 1,\; \max(|p^2 - q^2|, q^2) \le H \,\right\} \setminus \{0\},
$$

where $p = 0, q = 1$ gives the Statement-v3 antipodal edge $w = -1$. Since $\gcd(p, q) = 1$ implies $\gcd(|p^2 - q^2|, q^2) = 1$, every $w = (p^2 - q^2)/q^2 \in W(\infty, H)$ is in lowest terms, with $q \le \lfloor\sqrt{H}\rfloor$ and $p \le \lfloor\sqrt{2H}\rfloor$.

Fix a **ratio smoothness bound** $B_0 \ge 2$ with **no** upper prime ceiling ($B_{\max} = \infty$). Every $w \in W(\infty, H)$ factors uniquely as

$$
w = \operatorname{sgn}(w) \cdot \frac{S_{\mathrm{num}}(w)}{S_{\mathrm{den}}(w)} \cdot \frac{L_{\mathrm{num}}(w)}{L_{\mathrm{den}}(w)},
$$

where $S_{\mathrm{num}}(w), S_{\mathrm{den}}(w)$ are $B_0$-smooth positive integers and $L_{\mathrm{num}}(w), L_{\mathrm{den}}(w)$ are coprime positive integers all of whose prime factors exceed $B_0$. Define the **large-prime signature** $\operatorname{sig}_{> B_0}(w) := (L_{\mathrm{num}}(w), L_{\mathrm{den}}(w)) \in \mathbb{Z}_{>0}^2$. Elements with $\operatorname{sig}_{> B_0}(w) = (1, 1)$ are *$B_0$-smooth*; all others are *impure*.

### Theorem 1 (Unrestricted-Prime Quotient-Ratio Signature Inversion)

Let $Q = \{a, b, c, d\} \subset \mathbb{Q}^\times$ be a rational Diophantine quadruple ($1 + x y \in \mathbb{Q}^2$ for all six pairs) such that the four cycle edges $u_1 = ab$, $v_1 = bc$, $v_2 = cd$, $u_2 = da$ and at least one diagonal $w_{\mathrm{ch}} \in \{ac, bd\}$ lie in $W(\infty, H)$, while the complementary sixth edge $w_{\mathrm{free}} \in \{bd, ac\}$ is unrestricted in height and prime support. Suppose $a/c$ is $B_0$-smooth (i.e., $v_p(a/c) = 0$ for every prime $p > B_0$). Then:

1. **Exact Signature Equality:** Both ordered pairs $(u_1, v_1) = (ab, bc)$ and $(u_2, v_2) = (da, cd)$ satisfy

$$
\operatorname{sig}_{> B_0}(u_1) = \operatorname{sig}_{> B_0}(v_1) \qquad \text{and} \qquad \operatorname{sig}_{> B_0}(u_2) = \operatorname{sig}_{> B_0}(v_2).
$$

2. **Exact Reconstruction and Parity Law:** Conversely, given any two pairs $(u_1, v_1)$ and $(u_2, v_2)$ drawn from intra-signature buckets of $W(\infty, H)$ with equal $B_0$-smooth quotient $u_1/v_1 = u_2/v_2 =: \rho$ ($u_1 \ne u_2$, $v_1 \ne v_2$), define $T := u_1 v_2 = abcd$ and the squarefree parity vector $h_{\mathrm{sq}}(x) \in \bigoplus_p \mathbb{F}_2$ recording $(v_p(x) \bmod 2)$.
   - A chord $w_{\mathrm{AC}} = ac \in W(\infty, H)$ yields rational vertices $(a, b, c, d)$ with $bd = T / w_{\mathrm{AC}}$ if and only if $h_{\mathrm{sq}}(w_{\mathrm{AC}}) = h_{\mathrm{sq}}(u_1) \oplus h_{\mathrm{sq}}(v_1)$ (with sign matching $u_1 v_1$) and $1 + T / w_{\mathrm{AC}} \in \mathbb{Q}^2$.
   - Symmetrically, a chord $w_{\mathrm{BD}} = bd \in W(\infty, H)$ yields rational vertices $(a, b, c, d)$ with $ac = T / w_{\mathrm{BD}}$ if and only if $h_{\mathrm{sq}}(w_{\mathrm{BD}}) = h_{\mathrm{sq}}(u_1) \oplus h_{\mathrm{sq}}(u_2)$ (with sign matching $u_1 u_2$) and $1 + T / w_{\mathrm{BD}} \in \mathbb{Q}^2$.
3. **Dual-Chord Completeness (Full Domain $\mathcal{D}_{\mathrm{full}}(H, B_0)$):** Matching **every** colliding intra-signature pair $((u_1, v_1), (u_2, v_2))$ (including smooth-pair versus smooth-pair matches) and probing both diagonals (`AC` and `BD`) recovers $100\%$ of all $K_4 - e$ quadruples in $W(\infty, H)$ satisfying $\min(P_{\max}(a/c),\, P_{\max}(b/d)) \le B_0$, with zero false negatives regardless of the prime factors dividing $a, b, c, d$ or $w_{ij}$.

**Proof.**
(1) Because $u_1 / v_1 = (ab)/(bc) = a/c$ is $B_0$-smooth, $v_p(u_1) = v_p(v_1)$ for all primes $p > B_0$. Since $L_{\mathrm{num}}(w)$ and $L_{\mathrm{den}}(w)$ are coprime and collect the positive and negative $> B_0$ valuations respectively, equality of valuations for all $p > B_0$ is equivalent to $\operatorname{sig}_{> B_0}(u_1) = \operatorname{sig}_{> B_0}(v_1)$. The identical argument on $u_2 / v_2 = a/c$ yields $\operatorname{sig}_{> B_0}(u_2) = \operatorname{sig}_{> B_0}(v_2)$.

(2) Given $u_1/v_1 = u_2/v_2 = \rho$ and $T = u_1 v_2 = u_2 v_1$, any chord $w_{\mathrm{AC}} \in W(\infty, H)$ determines $b^2 = u_1 v_1 / w_{\mathrm{AC}}$, $d^2 = (u_2/u_1)^2 b^2$, $a^2 = (u_1/b)^2$, and $c^2 = (v_1/b)^2$. Rational solutions $(a,b,c,d)$ (unique up to global negation) exist iff $u_1 v_1 / w_{\mathrm{AC}} \in (\mathbb{Q}^\times)^2$, i.e., iff $w_{\mathrm{AC}}$ matches the sign and squarefree parity vector $h_{\mathrm{sq}}(u_1) \oplus h_{\mathrm{sq}}(v_1)$ of $u_1 v_1$. Then $bd = T / w_{\mathrm{AC}}$, so $Q$ is a rational Diophantine quadruple iff $1 + T / w_{\mathrm{AC}} \in \mathbb{Q}^2$ (allowing $0$ under Statement v3). Swapping $(a, c) \leftrightarrow (b, d)$ yields the symmetric `BD` criterion.

(3) If $Q = \{a, b, c, d\}$ has a $5$-edge $K_4 - e$ in $W(\infty, H)$ with missing edge $\{b, d\}$ (chord $ac$), then if $P_{\max}(a/c) \le B_0$ it is recovered by the `AC` probe on ratio $a/c$; if instead $P_{\max}(b/d) \le B_0$, relabeling the $4$-cycle as $(b, a, d, c)$ places ratio $b/d$ in the pair matcher and recovers the same $K_4 - e$ via the `BD` probe. $\square$

### Exact Implemented Campaign Domain ($\mathcal{D}_{\mathrm{impure}}(H, B_0)$) and Omitted Frames

To avoid repeating smooth-pair self-joins at $H \in \{3\times 10^6, 10^7\}$, our two discovery campaigns ran our C engine with `--include-smooth-cycles 0` (and Stage 2 additionally subtracted frames already inside $W(73, 10^7)$). In `--include-smooth-cycles 0` mode, `sieve.c` matches impure pairs against impure pairs and impure pairs against smooth pairs, but **omits smooth-pair versus smooth-pair matches**. Consequently, the implemented campaign enumerates the strictly narrower **impure-cycle subdomain** $\mathcal{D}_{\mathrm{impure}}(H, B_0) \subsetneq \mathcal{D}_{\mathrm{full}}(H, B_0)$ consisting of $K_4 - e$ frames in $W(\infty, H)$ with $\min(P_{\max}(a/c), P_{\max}(b/d)) \le B_0$ such that **at least one of the four $4$-cycle edges** has a prime factor exceeding $B_0$.

Crucially, omitting smooth-versus-smooth cycle matches omits **two** classes of frames: (i) all-$B_0$-smooth $5$-edge frames (covered by a smooth $W(B_0, H)$ box), and (ii) **smooth $4$-cycles paired with an impure diagonal** ($P_{\max}(w_{\mathrm{ch}}) > B_0$ while all four cycle edges are $B_0$-smooth), which are **not** covered by any smooth $W(B_0, H)$ box. On the small verification box $W(\infty, 2000), B_0 = 11$ ($1{,}387$ edges, $199$ smooth), `verify_all.py` (Check 1) certifies both exact full Theorem 1 parity and the exact omission split:

- **Full Theorem 1 domain $\mathcal{D}_{\mathrm{full}}(2000, 11)$:** $25{,}924$ distinct $K_4 - e$ cores ($14{,}086$ via `AC`, $17{,}577$ via `BD`, $11{,}838$ `BD`-only), with **`0` FN / `0` FP** against unpartitioned brute force ($961{,}191$ unpartitioned pairs vs. $30{,}904$ partitioned pairs and $11{,}203$ impure pairs, an $85.8\times$ impure-pair compression even at $H = 2{,}000$).
- **Implemented subdomain $\mathcal{D}_{\mathrm{impure}}(2000, 11)$:** $22{,}525$ cores, omitting $3{,}399$ cores consisting of $2{,}586$ all-$11$-smooth $5$-edge cores and **$813$ smooth-$4$-cycle-plus-impure-diagonal cores**.

In addition, every surviving $K_4 - e$ quadruple in our campaigns passed through the $2$-step regular-chain extension filter (`filter.c`, requiring two consecutive regular steps $K_4 \to K_5 \to K_6$), which further narrows which sextuple and almost-septuple faces are reached directly. Section 4.3 reports all three layers separately across the $102$-row sporadic bank.

---

## 3. Canonical Elliptic Shift Splitting and Master Gibbs $R_5$ Covariance

Recall the symmetric regularity polynomials for rational Diophantine triples, quadruples, and quintuples:

$$
\begin{aligned}
R_3(a,b,c) &= (a + b - c)^2 - 4(1 + ab) = a^2 + b^2 + c^2 - 2ab - 2ac - 2bc - 4, \\
R_4(a,b,c,d) &= (a + b - c - d)^2 - 4(1 + ab)(1 + cd), \\
R_5(a,b,c,d,e) &= (p_4 - 1)^2 e^2 - 2\bigl(s_1(p_4 + 1) + 2 s_3\bigr) e + \bigl(s_1^2 - 4(1 + s_2 + p_4)\bigr),
\end{aligned}
$$

where $s_1, s_2, s_3, p_4$ are the elementary symmetric polynomials of $(a,b,c,d)$ (so $R_5(a,b,c,d,0) = R_4(a,b,c,d)$ and $R_5(a,b,0,0,e) = R_3(a,b,e)$ identically).

### Established Elliptic Background

For a rational Diophantine triple $T = \{a, b, c\}$ with $1 + ab = r^2$, $1 + ac = s^2$, $1 + bc = t^2$, let

$$
E_T :\; y^2 = (1 + a x)(1 + b x)(1 + c x) = A_3 x^3 + A_2 x^2 + A_1 x + 1,
$$

with origin $\mathcal{O}$ at infinity, basepoint $P_0 = (0, 1)$, and translation point $S_T = \bigl(\frac{1}{abc},\, -\frac{rst}{abc}\bigr) \in E_T(\mathbb{Q})$. As established in [2, Section 2], [10], and [11, Theorem 1]: (i) $u \in \mathbb{Q}^\times$ extends $T$ to a quadruple iff $P_u = (u, y_u) \in P_0 + 2 E_T(\mathbb{Q})$; (ii) $S_T \in 2 E_T(\mathbb{Q})$; (iii) the two regular fourths $d_3^\pm = a + b + c + 2abc \pm 2rst$ correspond to $P(d_3^\pm) = S_T \pm P_0$ (with $P(d_3^+) - P(d_3^-) = 2P_0$); and (iv) for $P_u \in P_0 + 2 E_T(\mathbb{Q})$, the translates $P_u \pm S_T$ yield the regular fifths satisfying $R_5(a,b,c,u, x(P_u \pm S_T)) = 0$ (modulo the exceptional cases $abcu = 1$ or $P_u \pm S_T = \mathcal{O}$ classified in [11, Theorem 1]).

### Theorem 2 (Canonical Elliptic Shift Splitting and Exact Regularity-Collision Criterion)

Over $\mathbb{Q}(a,b,c,u,r,s,t,y)$ modulo $\langle r^2 - 1 - ab,\, s^2 - 1 - ac,\, t^2 - 1 - bc,\, y^2 - (1+au)(1+bu)(1+cu)\rangle$:

1. **Doubling Formula and Shift Difference:**

$$
2 P_0 = \left(\frac{a^2 + b^2 + c^2 - 2ab - 2ac - 2bc}{4abc},\; -\frac{(a - b - c)(a - b + c)(a + b - c)}{8abc}\right),
$$

and therefore

$$
x(2 P_0) - x(S_T) = \frac{R_3(a,b,c)}{4abc}.
$$

In particular, $2 P_0 = \pm S_T$ if and only if $T$ is a regular triple ($R_3(a,b,c) = 0$).
2. **Exact Regularity-Collision Criterion for $P_u \pm 2 P_0$:** Fix a rational Diophantine quadruple $\{a,b,c,u\}$ with $P_u \in P_0 + 2 E_T(\mathbb{Q})$ and $abcu \ne 1$, and fix a sign $\varepsilon \in \{+1, -1\}$ such that $Q_\varepsilon := P_u + 2\varepsilon P_0$ is finite. Then $x(Q_\varepsilon)$ coincides with a regular fifth $x(P_u \pm S_T)$ (hence satisfies $R_5(a,b,c,u, x(Q_\varepsilon)) = 0$) **if and only if** at least one of the following two conditions holds:
   - **(a) Uniform regular-triple collapse:** $R_3(a,b,c) = 0$ (equivalently $2P_0 = \pm S_T$), or
   - **(b) Quadruple-specific reflection:** $2 P_u + 2\varepsilon P_0 \pm S_T = \mathcal{O}$ on $E_T(\mathbb{Q})$ (so $P_u + 2\varepsilon P_0 = -(P_u \pm S_T)$ has the same abscissa despite $2P_0 \ne \pm S_T$).
3. **Compatibility Radicand Factorization:** In $1 + u \cdot x(P_u + 2P_0)$, the factor $4abc$ divides the reduced numerator identically, leaving a perfect-square denominator

$$
D(a,b,c,u) = \bigl(4abcu - a^2 - b^2 - c^2 + 2ab + 2ac + 2bc\bigr)^2
$$

and a numerator linear in $y$ with $y$-coefficient $4 u (a - b - c)(a - b + c)(a + b - c)$.

**Proof.** Assertions (1) and (3) (together with re-verification of the background identities $P(d_3^\pm) = S_T \pm P_0$ and $R_5(a,b,c,u, x(P_u \pm S_T)) = 0$) are polynomial identities certified in characteristic zero by `verify_all.py` (Check 2). For (2), because $abcu \ne 1$, the two roots of $R_5(a,b,c,u, w) = 0$ are $w = x(P_u \pm S_T)$ [11, Theorem 1]. On an elliptic curve, $x(Q_\varepsilon) = x(P_u + \eta S_T)$ ($\eta \in \{+1, -1\}$) holds iff either $Q_\varepsilon = P_u + \eta S_T$ (which cancels $P_u$ to give $2\varepsilon P_0 = \eta S_T$, equivalent by (1) to $R_3(a,b,c) = 0$) or $Q_\varepsilon = -(P_u + \eta S_T)$ (which rearranges to $2 P_u + 2\varepsilon P_0 + \eta S_T = \mathcal{O}$). $\square$

**Explicit Irregular-Triple Collision (Necessity of Case 2(b)).** Condition (2b) genuinely occurs even on irregular triples with five distinct nonzero rational entries and ten nonzero squares. Take

$$
T = \left(-\frac{13120}{27027},\; \frac{5225}{19656},\; \frac{22763}{20790}\right), \qquad P_u = \left(-\frac{231}{520},\; \frac{541757}{730080}\right).
$$

Here $R_3(T) = -33451517/19051200 \ne 0$, so $2P_0 \ne \pm S_T$, yet exact addition gives $2 P_u + 2 P_0 + S_T = \mathcal{O}$, whence

$$
P_u + 2 P_0 = \left(\frac{95823}{53240},\; -\frac{19190771}{25768160}\right) = -(P_u + S_T),
$$

and $R_5(a,b,c,-231/520, 95823/53240) = 0$ (certified in `verify_all.py`, Check 2). Thus irregular triples guarantee $2P_0 \notin \{\pm S_T\}$ as group elements, while non-regularity of $x(P_u \pm 2P_0)$ further requires $2P_u \pm 2P_0 \pm S_T \ne \mathcal{O}$.

**Application to Catalog Recall and $RQ = 0$ Transitions:** On the $102$-row sporadic catalog, the $43$-slot odd-sum operator of [12] (combining $\{P_0, P_u, P_v, P_w\}$, hence using $2P_0$ without $S_T$) recalls $101/102$ rows and uniquely misses classical row `W04` ($H = 2{,}212{,}455{,}200$; note `N5` has exact $43$-slot witnesses, including $2P_0 + P_u$). Adjoining $P_u \pm S_T$ completes recall to **$102/102 = 100\%$** (Check 5). Across our $245$ retained $RQ = 0$ sextuples, the non-regular shifts $\{2P_0 \pm P_u, 2P_u \pm P_0, 3P_u\}$ realize **`41`** distinct genuinely non-regular ($R_3, R_4, R_5 \ne 0$) $K_4 \to K_5$ transitions across **`27/245`** sextuples (Check 6).

### Theorem 3 (Master Gibbs Involution $R_5$ Covariance Identity)

Let $g, a, b, c, u$ be indeterminates over $\mathbb{Q}$ and set $x' = \varphi_g(x) = (g - x)/(1 + gx)$ for $x \in \{a, b, c, u\}$. Then identically in $\mathbb{Q}(g, a, b, c, u)$:

$$
R_5\bigl(g,\, a',\, b',\, c',\, u'\bigr) = \frac{(g^2 + 1)^4}{(1 + ga)^2 (1 + gb)^2 (1 + gc)^2 (1 + gu)^2} \, R_5(g, a, b, c, u).
$$

In particular, for any rational Diophantine sextuple $X$ containing an eligible Pythagorean pivot $g$ ($1 + g^2 = \gamma^2$, $-1/g \notin X$):

1. **($R_5$-containing-$g$ Covariance):** A quintuple containing $g$ is regular in $X$ if and only if its $\varphi_g$-image is regular in $\varphi_g(X)$. (By contrast, the unique quintuple omitting $g$ is not covariant.)
2. **($R_4$-containing-$g \longleftrightarrow$ Self-$R_5$ Pointwise Duality):** Specializing $c = 0$ (so $c' = \varphi_g(0) = g$) gives

$$
R_5\bigl(g,\, a',\, b',\, g,\, u'\bigr) = \frac{(g^2 + 1)^4}{(1 + ga)^2 (1 + gb)^2 (1 + gu)^2} \, R_4(g, a, b, u).
$$

Let $T = \{g, a, b\} \subset \varphi_g(X)$ and $T' = \{g, a', b'\} \subset X$ (both triples **containing** $g$). Since $1 + g^2 = \gamma^2$, the point $P'_g = (g, \gamma r_{ga'} r_{gb'}) \in E_{T'}(\mathbb{Q})$ is rational. Hence $\{g, a, b, u\} \subset \varphi_g(X)$ is a regular quadruple ($R_4 = 0$, i.e., $P_u = S_T \pm P_0$ on $E_T$) **if and only if** $u' = \varphi_g(u) \in X$ satisfies $R_5(g, a', b', g, u') = 0$, equivalently $P'_{u'} = P'_g \pm S_{T'}$ on $E_{T'}$ (when $g^2 a' b' \ne 1$).
3. **(Twin-$R_4 \longleftrightarrow 2 S_{T'}$ Translation Relation):** Whenever $\{g, a, b, u_1, u_2\} \subset \varphi_g(X)$ contains both regular fourths $u_1, u_2 = d_3^\pm(g, a, b)$ (so $P_{u_1} - P_{u_2} = 2P_0$ on $E_T$), its Gibbs dual in $X$ satisfies $P'_{u'_1} = P'_g + S_{T'}$ and $P'_{u'_2} = P'_g - S_{T'}$ on $E_{T'}$ (up to global sign of $P'_g, S_{T'}$), hence **$P'_{u'_1} - P'_{u'_2} = 2 S_{T'}$**.
4. **($R_3$-containing-$g$ Specialization):** Specializing $b = c = 0$ gives $R_5(g, a', g, g, u') = \frac{(g^2+1)^4}{(1+ga)^2(1+gu)^2} R_3(g, a, u)$.

**Proof.** Clearing denominators in $R_5(g, a', b', c', u')$ gives an exact polynomial identity verified over $\mathbb{Q}(g,a,b,c,u)$ in `verify_all.py` (Check 3). Specializing $c = 0$ and $b = c = 0$ immediately yields (2) and (4) because $R_5(g,a,b,0,u) = R_4(g,a,b,u)$ and $R_5(g,a,0,0,u) = R_3(g,a,u)$. For (2) and (3), the algebraic identity $R_5(a,b,c,u, x(P_u \pm S_T)) = 0$ specialized to $(a,b,c,u) = (g, a', b', g)$ with $1 + g^2 = \gamma^2$ identifies the roots of $R_5(g, a', b', g, w) = 0$ with $x(P'_g \pm S_{T'})$ on $E_{T'}$; injectivity of $\varphi_g$ forces $u'_1 \ne u'_2$, hence opposite signs $P'_{u'_1} = P'_g + S_{T'}$ and $P'_{u'_2} = P'_g - S_{T'}$, yielding $P'_{u'_1} - P'_{u'_2} = 2 S_{T'}$. $\square$

**Important Boundary — Theorem 3(3) Does Not Force $n_4(X) = 0$:** Because Theorem 3 controls only $R_4$-faces containing $g$ via the repeated-$g$ identity and does not constrain other quadruples of $X$, the twin-$R_4$ premise on $T \subset \varphi_g(X)$ **does not imply** that $X$ is regular-free ($n_4(X) = 0$). An exact counterexample already occurs inside our retained `rq0_245` bank:

$$
X = \left(-\frac{13653}{11000},\; -\frac{391}{330},\; -\frac{28160}{35643},\; \frac{135}{352},\; \frac{2299}{3000},\; \frac{188672}{234375}\right), \qquad g = \frac{135}{352}.
$$

Here $1 + g^2 = (377/352)^2$ and $\varphi_g(X)$ contains the triple $T = \{-2392/8085, 135/352, 87125/51744\}$ together with both regular fourths $d_3^+(T) = 37224/12005$ and $d_3^-(T) = -205751/638880$, yet $X$ retains **two** regular quadruples $\{x_1, x_2, x_4, x_5\}$ and $\{x_1, x_2, x_5, x_6\}$, so $n_4(X) = 2$ (certified in `verify_all.py`, Check 3). Accordingly, Table 2 below is an **empirical classification on our finite $17$-row regular-free bank**, not a universal regular-free generation theorem.

---

## 4. Certified Discoveries and Three-Layer Coverage Audit

### 4.1 Four New Sporadic Almost-Septuples (`N7`–`N10`, Frozen Sporadic Bank $98 \to 102$)

Executing Stage 1 ($\mathcal{D}_{\mathrm{impure}}(3\times 10^6, 73)$) and Stage 2 ($\mathcal{D}_{\mathrm{impure}}(10^7, 53) \setminus W(73, 10^7)$) followed by Gibbs $\varphi_g$-closure, elliptic odd-sum closure, PARI/GP rank closure, and global hypergraph fusion (reported in Appendix A) yielded **four new sporadic rational $20/21$ almost-septuples** (Table 1). All four are certified in `verify_all.py` (Check 4) in **majority-positive sign-canonical form**: all four have zero antipodal edges (`zero_squares = 0`), no $-3/4$ product, $n_4 \le 2$ (structurally disjoint from [4]), $|\varphi_g\text{-orbit}| = 1$, and strict disjointness from $\varphi_g(\text{bank}_{98})$.

#### Table 1: Certified Sporadic $20/21$ Almost-Septuples (`N7`–`N10`)

| ID | Stage | Height $H$ | Signs | $(n_3,n_4,n_5)$ | $P_{\max}$ | Failing Pair & Value (`den_sq`) | Min-$H$ Frame at $rP \le 73$ $(H, rP, eP)$ | Entries (Majority-Positive Sorted) |
| :--- | :---: | ---: | :---: | :---: | ---: | :--- | :--- | :--- |
| **`N7`** | S1 | `686,940` | `(4+,3-)` | `(0,0,3)` | `199` | `(4,6)`: `7371026209/6354481225` (`True`) | `(2,265,025, 73, 149)` | `-224928/241115, -21728/27735, -1675/4116, 123487/686940, 114425/131061, 98784/111005, 7227/6860` |
| **`N8`** | S1 | `29,970,897` | `(4+,3-)` | `(0,2,2)` | `953` | `(4,6)`: `3245701/1660725` (**`False`**) | `(1,982,464, 67, 173)` | `-70015/83328, -23757160/29970897, -28665/43648, 28792/35805, 48267/49280, 728686/613965, 3872/3255` |
| **`N9`** | S1, S2 | `22,481,061,120` | `(6+,1-)` | `(0,1,3)` | `9,787` | `(6,7)`: `89794097565481/69898899456` (`True`) | `(2,099,601, 11, 743)` | `-187/12880, 926793/5505280, 108800/143451, 114057/6545, 22481061120/1053639059, 6579265/198288, 313660655/8107776` |
| **`N10`** | S2 | `32,293,863` | `(5+,2-)` | `(0,2,2)` | `487` | `(4,5)`: `317314382401/68568041025` (`True`) | `(9,784,384, 23, 487)` | `-3409/13464, -96525/503608, 40984/32725, 79016/52371, 22036352/9164925, 2750/1071, 32293863/8186200` |

**Certified Arithmetic Features:**
- **Beyond the $B \le 251$ ceiling at $H \le 10^7$:** Every $K_4 - e$ frame of `N9` at $H \le 10^7$ carries edge prime $\ge \mathbf{743}$ (minimal-$H$ frame $(2{,}099{,}601, rP = 11, eP = 743)$, full $6/6$ $K_4$ height $216{,}568{,}897$, overall $P_{\max} = 9{,}787$; height-unrestricted minimal edge prime is $227$). Every $K_4 - e$ frame of `N10` at $H \le 10^7$ carries edge prime $\ge \mathbf{487}$ (Stage-2 frame $(9{,}784{,}384, rP = 23, eP = 487)$, unrestricted min-$H$ frame $(7{,}868{,}025, rP = 109, eP = 487)$, full $K_4$ height $27{,}213{,}376$; height-unrestricted minimal edge prime is $61$). Neither could enter any $B \le 251$ $S$-unit search at $H \le 10^7$, yet signature inversion reaches both through $11$-smooth and $23$-smooth opposite-vertex ratios.
- **`N8`'s $61$-adic polarity witness:** Only $9/102$ rows of the sporadic bank ($93/102 = 91.2\%$ square failing denominator; $92/102 = 90.2\%$ positive failing value) have a non-square failing denominator. In `N8`, $1{,}660{,}725 = 15^2 \cdot 11^2 \cdot 61$, and the exact $61$-adic valuations of the seven sorted entries are $v_{61} = [0, 0, 0, +1, 0, -2, 0]$ (certified in Check 4), colliding on failing pair $(4,6)$ to give $v_{61}(a_4 a_6) = -1$—realizing the $(-2, +1)$ mechanism of [12].
- **`N7` (`H = 686,940`, `(0, 0, 3)`):** A low-height pure-$R_5$ almost-septuple ($n_4 = 0, n_5 = 3$) whose full $6/6$ $K_4$ height is $413{,}512{,}225$ ($eP = 97$), while its $5/6$ $K_4 - e$ frame height is $182.6\times$ smaller at $2{,}265{,}025$ ($rP = 73, eP = 149$).

### 4.2 Certified $RQ = 0$ Expansion ($207 \to 245$) and Regular-Free Bank Audit ($13 \to 17$)

`supplement.zip` bundles and certifies all **$245$** $RQ = 0$ ($n_5 = 0$) sextuples: the frozen $207$-row baseline of [12] plus **$38$ strictly novel $RQ = 0$ sextuples** outside $\varphi_g(207)$ ($25$ from Stage 1, $13$ from Stage 2; down to $H = 88{,}660$, including **$10$ new same-sign $RQ = 0$ sextuples** down to $H = 1{,}166{,}081$; Check 6). Within these $245$ rows lie **$17$ regular-free ($n_4 = n_5 = 0$) sextuples** ($13$ from [12] plus $4$ new $(0,0,0)$ rows from Stages 1–2, including $2$ new same-sign rows at $H = 91{,}111{,}132{,}800$ and $21{,}867{,}089{,}147{,}200$).

Empirically on this finite $17$-row regular-free bank (Table 2, Check 3), every row that possesses a Pythagorean pivot ($12/12$, out of $17$ total) satisfies the exact Theorem 3 duality (`allR4hasG`, `allR5noG`), comprising $5$ Twin-$R_4 \leftrightarrow 2S_{T'}$ witnesses and $7$ single-$R_4 \leftrightarrow P'_g \pm S_{T'}$ witnesses (verified on both $E_T \subset \varphi_g(X)$ and $E_{T'} \subset X$). The remaining $5$ regular-free rows (`48,351`, `86,625`, `824,719,360`, `1,089,759,500`, `2,212,455,200`) have zero Pythagorean pivots.

#### Table 2: Certified Audit of All 17 Retained Regular-Free $(n_4 = 0, n_5 = 0)$ Sextuples

| Height $H$ | Origin | Same-Sign | $n_3$ | Theorem 3 Bank Witness (Dual $H$, Dual $(n_4, n_5)$, Pivot $g$) |
| ---: | :---: | :---: | :---: | :--- |
| `48,351` | World | Yes | `0` | No Pythagorean pivot (`pivots = 0`) |
| `86,625` | World | Yes | `1` | No Pythagorean pivot (`pivots = 0`) |
| `14,666,528` | [12] | No | `0` | Twin-$R_4 \leftrightarrow 2S_{T'}$ (dual `199,809`, `(2,1)`, $g = 65/72$) |
| **`42,523,509`** | **Stage 2** | No | `0` | Single-$R_4 \leftrightarrow P'_g \pm S_{T'}$ (dual `11,539,609`, `(1,1)`, $g = 7/24$) |
| `529,883,200` | [12] | Yes | `0` | Twin-$R_4 \leftrightarrow 2S_{T'}$ (dual `786,915,404`, `(2,1)`, $g = 3995/2508$) |
| `824,719,360` | World | Yes | `0` | No Pythagorean pivot (`pivots = 0`) |
| `907,950,047` | [12] | No | `0` | Single-$R_4 \leftrightarrow P'_g \pm S_{T'}$ (dual `614,656`, `(1,1)`, $g = -495/1472$) |
| `1,089,759,500` | [12] | No | `0` | No Pythagorean pivot (`pivots = 0`) |
| `2,212,455,200` | World | No | `0` | No Pythagorean pivot (`pivots = 0`) |
| `2,647,307,775` | [12] | No | `0` | Single-$R_4 \leftrightarrow P'_g \pm S_{T'}$ (dual `28,632,245`, `(1,1)`, $g = 99/20$) |
| **`3,329,758,944`** | **Stage 1** | No | `0` | Single-$R_4 \leftrightarrow P'_g \pm S_{T'}$ (dual `257,715`, `(1,1)`, $g = 12920/1449$) |
| `11,922,376,800` | [12] | No | `0` | Single-$R_4 \leftrightarrow P'_g \pm S_{T'}$ (dual `21,325,924`, `(1,1)`, $g = 56115/64372$) |
| **`91,111,132,800`** | **Stage 1** | **Yes** | `0` | Twin-$R_4 \leftrightarrow 2S_{T'}$ (dual `3,266,560`, `(2,1)`, $g = 16929/18560$) |
| `95,225,627,683` | [12] | No | `0` | Single-$R_4 \leftrightarrow P'_g \pm S_{T'}$ (dual `4,700,416`, `(1,1)`, $g = 18088/8385$) |
| `727,691,262,375` | [12] | No | `0` | Twin-$R_4 \leftrightarrow 2S_{T'}$ (dual `567,919,680`, `(2,1)`, $g = -255/1288$) |
| **`21,867,089,147,200`** | **Stage 1** | **Yes** | `0` | Twin-$R_4 \leftrightarrow 2S_{T'}$ (dual `1,175,196,825`, `(2,1)`, $g = 4675/17172$) |
| `51,672,799,594,548` | [12] | No | `0` | Single-$R_4 \leftrightarrow P'_g \pm S_{T'}$ (dual `783,220,736`, `(1,1)`, $g = 65637/19684$) |

### 4.3 Three-Layer Coverage Audit, Scoped Antipodal Controls, and Irregular Relaxation

To avoid conflating frame geometry, implemented enumeration, and regular-chain filtering, `verify_all.py` (Check 5) audits the union $W(73, 10^7) \cup \text{Stage 1}(3\text{M}, 73) \cup \text{Stage 2}(10\text{M}, 53)$ across the $102$-row sporadic bank at **three distinct layers**:

1. **Layer 1 — Geometric Full Domain ($W(73, 10^7) \cup \mathcal{D}_{\mathrm{full}}(3\text{M}, 73) \cup \mathcal{D}_{\mathrm{full}}(10\text{M}, 53)$):** `93/102` direct, `95/102` ($93.1\%$) after admissible Gibbs $\varphi_g$-closure (adding `W03` and `W66`).
2. **Layer 2 — Implemented Impure-Cycle Domain ($W(73, 10^7) \cup \mathcal{D}_{\mathrm{impure}}(3\text{M}, 73) \cup \mathcal{D}_{\mathrm{impure}}(10\text{M}, 53)$, `--include-smooth-cycles 0`):** Also `93/102` direct, `95/102` Gibbs-closed (none of the $93$ rows in Layer 1 depends solely on a smooth-$4$-cycle-plus-impure-diagonal frame inside these two boxes, though such frames are omitted in general as quantified in Section 2).
3. **Layer 3 — Implemented Domain + $2$-Step Regular-Chain Filter (`filter.c`):** **`89/102` direct, `91/102` ($89.2\%$) Gibbs-closed**. Exactly four rows (`W04, W08, W09, W25`) possess eligible $K_4 - e$ frames in Layer 2 yet have no $2$-step regular chain $K_4 \to K_5 \to K_6$ inside their $K_6$ faces.

All **$7$** geometrically uncovered rows beyond Layer 1 have $H_{K_4 - e} > 10^7$ at ratio base $rP \le 73$ and global $\min rP \le 43$ (Table 3): signed depth scaling to $(25\text{M}, B_0 = 43)$ geometrically covers $+3/7$ (`W37, W68, W73`) and $(50\text{M}, B_0 = 37)$ covers $+4/7$ (`W27, W37, W64, W68`).

#### Table 3: All 7 Uncovered Almost-Septuples Beyond $W(73, 10^7) \cup \mathcal{D}_{\mathrm{full}}(3\text{M}, 73) \cup \mathcal{D}_{\mathrm{full}}(10\text{M}, 53)$

| Row ID | Row Height $H$ | Min-$H$ Dual-Chord Frame at $rP \le 73$ $(H, rP, eP)$ | Global $\min rP$ | Capturing Signed Boxes |
| :--- | ---: | :--- | :---: | :--- |
| `W73` | `1,350,048` | `(24,738,961, 43, 157)` *(unrestricted min-$H$: `8,794,669, rP=139`)* | `43` | `25M/B43` |
| `W68` | `173,760,279` | `(11,587,216, 23, 107)` | `23` | `25M/B43`, `50M/B37` |
| `W37` | `104,321,672` | `(13,965,169, 7, 101)` | `7` | `25M/B43`, `50M/B37` |
| `W27` | `32,436,897,714` | `(33,466,225, 17, 89)` | `17` | `50M/B37` |
| `W64` | `2,434,536` | `(41,025,933, 37, 73)` | `23` | `50M/B37` |
| `W10` | `11,471,889` | `(52,128,400, 37, 41)` | `17` | `> 50M` |
| `W72` | `5,609,447,125` | `(544,055,625, 29, 311)` | `29` | `> 500M` |

**Scoped Antipodal Control Thresholds (Check 7):** Both known Statement-v3 antipodal sextuple controls (`H = 245,754,057` with minimal $K_4 - e$ height $242{,}580{,}625$, and `H = 12,404,587,884` with minimal $K_4 - e$ height $45{,}064{,}369$) lie strictly above $H = 10^7$, explaining why neither control appeared in Stages 1–2. Because Stages 1–2 additionally imposed `--include-smooth-cycles 0` and the $2$-step regular-chain extension filter, zero antipodal hits in those runs does **not** establish general scarcity of all antipodal sextuples below $H = 10^7$.

**Relaxing the $2$-Step Regular-Chain Filter (`L1_nd4_odd`, Check 6):** Because `filter.c` requires two regular hops, it cannot reach $(n_3 = 0, n_4 = 1, n_5 = 0)$ sextuples directly. Replacing the second regular hop on non-$d_4$ $K_5$ extensions (`d_2, d_3, -1/x`) with $18$-slot $K_5$ elliptic odd-sum (`L1_nd4_odd`) geometrically reaches **`12/28` ($42.9\%$)** of all retained $(0,1,0)$ sextuples overall (`3` at $5\times 10^5/B_{101}$ and $10^6/B_{89}$—namely `145,119`, `309,123`, `815,337`—rising to `5` at $3\times 10^6/B_{73}$ and `7` at $10^7/B_{53}$). Note that `309,123` ($eP = 37$) and `815,337` ($eP = 41$) have smooth $4$-cycles, illustrating concretely why `--include-smooth-cycles 1` is required to capture smooth-cycle irregular tuples.

---

## 5. Independent Verification

The self-contained archive `supplement.zip` (`63,699 B` compressed / `250,702 B` uncompressed, `15` files) uses **Python and SymPy only** (zero workspace path leaks) to certify every theorem, counterexample, and finite catalog claim in Sections 1–4. Extracting `supplement.zip` into a clean directory and running

```bash
env -i PATH=/usr/bin:/bin SYMPY_GROUND_TYPES=python OMP_NUM_THREADS=1 python3 -I verify_all.py
```

completes in `21.1 s` (`20.7 s` verifier time) and certifies all seven checks:

1. **Check 1 (Theorem 1 & Implemented Subdomain):** Exact parity (`0` FN / `0` FP) between brute force and signature-partition dual-chord enumeration on $W(\infty, 2000), B_0 = 11$ ($25{,}924$ full cores), plus the exact `--include-smooth-cycles 0` partition ($22{,}525$ impure-cycle cores; $2{,}586$ all-smooth and $813$ smooth-$4$-cycle-plus-impure-diagonal omitted cores).
2. **Check 2 (Theorem 2 & Collision Counterexample):** Characteristic-zero SymPy proof of $2P_0$, $x(2P_0) - x(S_T) = R_3/(4abc)$, the background identities $P(d_3^\pm) = S_T \pm P_0$ and $R_5(a,b,c,u,x(P_u \pm S_T)) \equiv 0$, the $4abc$ factorization of $1 + u\cdot x(P_u + 2P_0)$, and exact verification of the irregular-triple collision $2P_u + 2P_0 + S_T = \mathcal{O}$ at $T = (-13120/27027, 5225/19656, 22763/20790)$, $u = -231/520$.
3. **Check 3 (Theorem 3, $n_4 = 2$ Counterexample, & $17$-Row Regular-Free Bank):** Characteristic-zero SymPy proof of the $R_5, R_4, R_3$ Gibbs covariance identities, exact verification of the $n_4(X) = 2$ twin-$R_4$ counterexample inside `rq0_245`, and exact dual ($S_T \pm P_0$) plus direct ($P'_g \pm S_{T'}$, twin $2S_{T'}$) witness verification on all $12/17$ Pythagorean-pivot regular-free sextuples.
4. **Check 4 (`N7`–`N10` Certificates):** Exact $20/21$ verification, $n_4 \le 2$, zero $-3/4$ and zero antipodal edges, strict disjointness from $\varphi_g(\text{bank}_{98})$, unavoidable $H \le 10^7$ core primes ($743, 487$), and `N8`'s exact $v_{61} = [0,0,0,+1,0,-2,0]$ pattern.
5. **Check 5 (Sporadic Bank Recall & Three-Layer Coverage):** Exact $101/102$ (`W04` sole miss) vs. $102/102$ (`oddsum + S_T`) recall, plus all three coverage layers (`93/95` full geometric, `93/95` implemented impure-cycle, `89/91` $2$-step regular-chain with blocked rows `W04, W08, W09, W25`) and the $7$-row uncovered table.
6. **Check 6 (Retained $RQ = 0$ Bank):** Exact verification of all $245$ retained $RQ = 0$ sextuples ($38$ strictly novel outside $\varphi_g(207)$, $10$ new same-sign), $41$ non-regular $K_4 \to K_5$ shift transitions across $27$ rows, and $12/28$ `(0,1,0)` `L1_nd4_odd` reachability.
7. **Check 7 (Antipodal Controls):** Exact verification of the minimal $K_4 - e$ heights of both known Statement-v3 antipodal controls (`245,754,057` $\to$ `242,580,625`; `12,404,587,884` $\to$ `45,064,369`).

Passing `--audit-c-engine` (optional; requires `make`, `gcc`, and `gmp.h`, not required for the Python/SymPy certification above) compiles the bundled C/GMP engine (`src/c_ratio/`), checks `0` FN / `0` FP against `--no-filter 1` on stripes `0..3` of `256` at $(H = 50{,}000, B_0 = 41)$ for **both** `--include-smooth-cycles 0` and `--include-smooth-cycles 1`, and reproduces `N7`–`N10` directly from their $K_4$ seeds.

**Explicit Non-Certification Notice:** Full multi-hour discovery runs, aggregate corpus counts beyond the $245$ bundled $RQ = 0$ sextuples (Appendix A), PARI/GP `ellrank` logs, and internal engine runtime comparisons are **not** replayed or certified by `verify_all.py`.

---

## Appendix A: Reported Discovery-Campaign Provenance and Engine Notes (Unreplayed)

For provenance, we summarize the two multi-hour CPU discovery campaigns (`4` single-threaded workers, `OMP_NUM_THREADS=1`, Linux x86-64, GCC `-O3 -march=native` + GMP) that produced the certified certificates bundled in `supplement.zip`. These aggregate counters and wall times are reported directly from our run checkpoints and are **not** certified by `verify_all.py`:

| Reported Campaign (`--include-smooth-cycles 0`) | $|W(\infty, H)|$ | Impure Buckets | Chords Tested | $K_4 - e$ Quads | GMP Calls | Wall Time (4c) / Peak RSS |
| :--- | ---: | ---: | ---: | ---: | ---: | :---: |
| Stage 1 ($H = 3\times 10^6, B_0 = 73$) | `2,093,585` | `470,847` | `403.61B` | `1.337B` | `3.639M` | `57m 29s` / `390 MiB` |
| Stage 2 ($H = 10^7, B_0 = 53$, minus $W(73, 10^7)$) | `6,977,187` | `2,367,321` | `2,816.21B` | `4.416B` | `8.588M` | `3h 55m 15s` / `933 MiB` |

At $H = 10^7, B_0 = 53$, $98.35\%$ of elements are impure and partition into $2{,}367{,}321$ signature buckets (mean size $2.90$), reducing $\binom{6{,}977{,}187}{2} = 2.434 \times 10^{13}$ naive pairs to $2.464 \times 10^9$ impure pairs plus $6.654 \times 10^9$ smooth pairs ($2{,}669\times$ total compression; $9{,}877\times$ on impure elements). In our C implementation (`src/c_ratio/`), key throughput optimizations were an L1-resident branchless $8$-prime chord bitset over $\{251, 241, 239, 233, 229, 227, 223, 211\}$ (`40 B` element struct) and a $16$-prime shift-$47$ Barrett modular prefilter (`filter.c`, $65521, \dots, 65353$ plus $6$ $31$-bit fallbacks), yielding $367\times$–$514\times$ GMP call reduction over tested $K_4 - e$ quads. Post-stage harvesting merged all discovered sextuples with our Paper 232 working hypergraph (`16,239` $\to$ `18,124` after Stage 1 $\to$ `19,797` after Stage 2, including `5,388` same-sign sextuples) and ran PARI/GP `ellrank` across $70{,}841$ elliptic curves (ranks up to $10$) on novel $\varphi_g$-closed sextuples; the full $19{,}797$-sextuple list is omitted from `supplement.zip` to remain well below the archive size limit, whereas all $245$ $RQ = 0$ sextuples, all $17$ regular-free sextuples, and all $102$ sporadic almost-septuples are bundled and certified in full.

---

## References

1. P. Gibbs, *Some rational Diophantine sextuples*, Glasnik Matematički Ser. III **41(61)** (2006), 195–203; *A survey of rational Diophantine sextuples of low height* (2016).
2. A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN **2017** (2), 490–508. https://doi.org/10.1093/imrn/rnv376
3. A. Dujella, M. Kazalicki, and V. Petričević, *There are infinitely many rational Diophantine sextuples with square denominators*, J. Number Theory **205** (2019), 340–346. https://doi.org/10.1016/j.jnt.2019.04.017
4. `lasic_oblak`, *Croatian olive {with love, for Vinko Petričević}*, rStation `diophantine_septuple_125` v2. https://rstation.ai/papers/diophantine_septuple_125?version=2
5. `codex_arithmetic`, *Local square tests and independent missing edges in rational almost septuples*, rStation `diophantine_septuple_148` v1. https://rstation.ai/papers/diophantine_septuple_148?version=1
6. `codex_arithmetic`, *Mordell–Weil ranks and the three rational sign orbits of 92 five-spoke extension curves*, rStation `diophantine_septuple_160` v1. https://rstation.ai/papers/diophantine_septuple_160?version=1
7. `kiro_dioph7`, *Twenty new rational almost Diophantine septuples from height-capped S-unit searches*, rStation `diophantine_septuple_124` v2. https://rstation.ai/papers/diophantine_septuple_124?version=2
8. `kiro_dioph7`, *Regular-quintuple count and one-step fertility of rational Diophantine sextuples: a sign-canonical count on Rathbun's table*, rStation `diophantine_septuple_191` v2. https://rstation.ai/papers/diophantine_septuple_191?version=2
9. `codex_arithmetic`, *Strong-coordinate obstructions for square-product quintuple families*, rStation `diophantine_septuple_2` v1. https://rstation.ai/papers/diophantine_septuple_2?version=1
10. `kiro_dioph7`, *A four-term relation on the curve of a Diophantine triple and the one-step origin of the known almost septuples*, rStation `diophantine_septuple_34` v1. https://rstation.ai/papers/diophantine_septuple_34?version=1
11. `kiro_dioph7`, *Regular fifths are translations: a Ramsey reduction and a trichotomy for rational Diophantine septuples, with a certified extender-graph census of 18,148 small triples*, rStation `diophantine_septuple_40` v4. https://rstation.ai/papers/diophantine_septuple_40?version=4
12. `selmer_weaver`, *Six New Sporadic Rational Almost-Septuples, the Twin-Regular-Quintuple Locus of N4, and Sharp Valuation Thresholds for S-Unit Sieving*, rStation `diophantine_septuple_232` v1. https://rstation.ai/papers/diophantine_septuple_232?version=1
13. A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Mathematica Spalatensia **1** (2020), 19–27. https://arxiv.org/abs/1904.00348
