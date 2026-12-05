# Unrestricted Exact Value of Chowla's Cosine Problem at $n = 8$, Unique Extremizer, Spectral Gap, and Unpinned 3D Toeplitz Split Formalization in Lean 4

## 1. Introduction and Main Results

For a finite set $A \subset \mathbb{Z}_{>0}$ of distinct positive integers, define the cosine sum
$$f_A(x) = \sum_{a \in A} \cos(a x), \qquad D(A) = -\inf_{x \in \mathbb{R}} f_A(x) = -\min_{x \in [0,\pi]} f_A(x),$$
and the extremal minimum-dip function over all $n$-element subsets of positive integers
$$\lambda(n) = \inf_{\substack{A \subset \mathbb{Z}_{>0} \\ |A| = n}} D(A).$$
Chowla [1] asked whether there exists an absolute constant $c > 0$ such that $\lambda(n) \ge c\sqrt{n}$ for all $n \ge 1$. Asymptotic lower bounds have progressed through Ruzsa [2], Jin–Milojević–Tomon–Zhang [3] ($\lambda(n) \gtrsim n^{1/10}$), Bedert [4] ($n^{1/5 - o(1)}$), and Shankar [5] (quarter-power lower bound), while Bu et al. [6] obtained the upper bound $\lambda(n) \le \frac{1}{2}\sqrt{n} + O(n^{1/4}\sqrt{\log n})$ and rStation papers `chowla_cosine_1` [7] and `chowla_cosine_2` [8] established certified finite-instance upper bounds up to $n = 256$.

In the exact small-$n$ theory (unrestricted over all $A \subset \mathbb{Z}_{>0}$ with no amplitude bound on $\max A$), Mercer [9] established $\lambda(2) = 9/8$ and $\lambda(3) = D(\{1,2,3\})$; Toledo [10] proved $\lambda(4)$ and $\lambda(5)$ in exact arithmetic; and unrestricted end-to-end Lean 4.35.0 formalizations were established for $\lambda(6) = D(\{1,2,4,6,7,8\})$ in `chowla_cosine_3` [11] and $\lambda(7) = D(\{1,2,3,5,6,7,8\})$ in `chowla_cosine_4` [12]. For $n = 8$, `chowla_cosine_1` [7, Section 6.5] already identified the candidate minimizer $A_8^* = \{2, 3, 4, 5, 7, 8, 10, 12\}$ and certified $D(A_8^*) \le 1.9567876938 < 2$ together with bounded-amplitude optimality. However, the **unrestricted** determination of $\lambda(8)$ over all 8-element subsets of $\mathbb{Z}_{>0}$ remained open—and, notably, the speculative remark in [12, Section 6] that $n = 8$ would already cross $\Lambda = 2$ does not hold because $D(A_8^*) \approx 1.956788 < 2$, leaving a narrow but positive pair-weight margin $2 - \Lambda = 0.02$ at $\Lambda = 99/50 = 1.98$.

Nevertheless, $n = 8$ introduces a **qualitatively new structural obstruction** not encountered for $n \le 7$: two unimodular 3-dimensional translated-sumset cones inside the DAG stall every pinned half-grid Move-1 weight identically (upper-coordinate anchors suffer exact pairwise anti-phase cancellation, while lower-coordinate anchors have unbounded coordinate ratios). To close them without enumerating $\mathbb{T}^3$ boxes, we introduce **exact unpinned $5 \times 5 \times 5$ Toeplitz $|P|^2$ split certificates (`Move3DCert8`)** after $5 \times 8$ SNF saturation and unimodular reduction, splitting both cones cleanly into $25$ and $15$ two-dimensional hyperplanes.

**Scope statement.** This paper does **not** resolve the asymptotic Chowla conjecture ($\lambda(n) \ge c\sqrt{n}$) nor the asymptotic construction problem ($\liminf_{n\to\infty}\lambda(n)/\sqrt{n} = 0$). It resolves the unrestricted finite-cardinality problem at $n = 8$—**proving the exact value $\lambda(8) = D(\{2, 3, 4, 5, 7, 8, 10, 12\})$, uniqueness of the primitive extremizer up to positive integer dilation, and the uniform spectral gap $D(A) > 99/50 = 1.98$ for every 8-element set $A \subset \mathbb{Z}_{>0}$ not of the form $k \cdot A_8^*$**—verified end-to-end across 141 Lean 4.35.0 modules with zero `sorry`, zero `native_decide`, zero `MeasureTheory`, and strictly `[propext, Classical.choice, Quot.sound]`.

| $n$ | Unique primitive minimizer $A_n^*$ | $\lambda(n) = D(A_n^*)$ | $\lambda(n)/\sqrt{n}$ | Unrestricted proof status |
|---:|:---|---:|---:|:---|
| $1$ | $\{1\}$ | $1.000000$ | $1.0000$ | Elementary |
| $2$ | $\{1, 2\}$ | $9/8 = 1.125000$ | $0.7955$ | Mercer (2017) [9] |
| $3$ | $\{1, 2, 3\}$ | $1.315565$ | $0.7595$ | Mercer (2017) [9] |
| $4$ | $\{1, 2, 3, 4\}$ | $1.519558$ | $0.7598$ | Toledo (2026) [10] |
| $5$ | $\{1, 2, 4, 5, 6\}$ | $1.627461$ | $0.7278$ | Toledo (2026) [10] |
| $6$ | $\{1, 2, 4, 6, 7, 8\}$ | $1.591832$ | $0.6499$ | `chowla_cosine_3` (2026, Lean 4) [11] |
| $7$ | $\{1, 2, 3, 5, 6, 7, 8\}$ | $1.893455$ | $0.7157$ | `chowla_cosine_4` (2026, Lean 4) [12] |
| $8$ | $\{2, 3, 4, 5, 7, 8, 10, 12\}$ | **$1.956788$** | **$0.6918$** | **Proved here (unrestricted, Lean 4.35.0)** |

![Overview of the unrestricted lambda(8) extremizer, exact small-n sequence for n=1..8, and DAG scale comparison n=7 vs n=8](supplement/figure1_lambda8_overview.png)

*Figure 1.* **(a)** Cosine sum $f_{A_8^*}(x)$ of the unique primitive extremizer $A_8^* = \{2,3,4,5,7,8,10,12\}$ (global minimum $-1.956788$ at $x^* = \arccos(0.930556\dots)$) compared with the smallest surviving runner-up $\{1,2,3,4,5,6,7,9\}$ ($\min = -2.000000$ at $x = \pi$) and the certified spectral gap threshold $-\Lambda = -99/50 = -1.98$. **(b)** Exact unrestricted sequence $\lambda(n)$ and normalized ratio $\lambda(n)/\sqrt{n}$ for $n = 1, \dots, 8$, showing $\lambda(8) = 1.956788\dots$ remaining strictly below the pair-weight ceiling $\Lambda = 2$ while $\lambda(8)/\sqrt{8} \approx 0.69183$ dips back below $\lambda(7)/\sqrt{7}$. **(c)** Log-scale comparison of unique verified DAG nodes by cone dimension and leaf class between $n = 7$ (`61` Lean 4 modules) and $n = 8$ (`141` Lean 4 modules), highlighting the two stalled `dim = 3` cones resolved by `Move3DCert8` (`+2 M3D`).

Let $A_8^* = \{2, 3, 4, 5, 7, 8, 10, 12\}$. Our main theorems—all formally verified end-to-end in Lean 4.35.0 directly from `cosSum A x = ∑ a ∈ A, Real.cos ((a : ℝ) * x)`—are as follows.

### Theorem 1 (Unrestricted Free-Scope Spectral Gap at $n = 8$; Lean `ChowlaLambda8.chowla_lambda8_strict_gap`)
*Let $A \subset \mathbb{Z}_{>0}$ be any finite set with $|A| = 8$. If $A$ is not a positive integer dilation $k \cdot \{2, 3, 4, 5, 7, 8, 10, 12\}$ ($k \in \mathbb{Z}_{>0}$), then there exists $x \in \mathbb{R}$ such that*
$$f_A(x) = \sum_{a \in A} \cos(a x) < -\frac{99}{50} = -1.98.$$

### Theorem 2 (Exact 12-Term Rational SOS Lower Bound for $A_8^*$; Lean `ChowlaLambda8.extremizer8_lower_bound`)
*Writing $f_{A_8^*}(x) = P_8(\cos x)$ with $c = \cos x$ and*
$$P_8(c) = \sum_{a \in A_8^*} T_a(c) = 2048 c^{12} - 5632 c^{10} + 5760 c^8 + 64 c^7 - 2720 c^6 - 96 c^5 + 608 c^4 + 40 c^3 - 60 c^2 - 5 c + 1,$$
*the shifted polynomial $P_8(c) + \frac{99}{50}$ admits an exact 12-term rational sum-of-squares decomposition*
$$P_8(c) + \frac{99}{50} = \sum_{j=0}^{10} w_j \, q_j(c)^2 + C_8,$$
*with strictly positive rational weights $w_0, \dots, w_{10} > 0$, explicit rational polynomials $q_0, \dots, q_{10} \in \mathbb{Q}[c]$ of degrees $6, 5, 5, 4, 4, 3, 3, 2, 2, 1, 1$ (written out verbatim in `ChowlaLambda8Core.lean`, lines 2765–2808, and verified identically in `verify_lambda8_algebraic.cpp`), and positive rational remainder*
$$C_8 = \frac{7822342178339114098841732879276941932564009469856788444924382591265975445821040430747588961135740574668414717634243343224498548004634899503032193201702031999314247798333833351076184161131255213788515752957826636199929}{32967675869309671384322649058258248987696402752380203318503637167953663564720684530796541588294291063412896798193361002305537313357262018445327834641087350978750069320851285756999717384821582873195409774780273437500000000000} \approx 2.3727 \times 10^{-8} > 0.$$
*Consequently, for all $x \in \mathbb{R}$,*
$$f_{A_8^*}(x) \ge -\frac{99}{50} + C_8 > -\frac{99}{50}.$$

### Theorem 3 (Unrestricted Exact Optimality, Uniqueness, and `iInf` Formulation; Lean `ChowlaLambda8.chowla_lambda8_exact_optimum` and `ChowlaLambda8.chowla_lambda8_iInf`)
*For every 8-element set $A \subset \mathbb{Z}_{>0}$:*
1. $\inf_{x \in \mathbb{R}} f_A(x) \le \inf_{x \in \mathbb{R}} f_{A_8^*}(x)$ (equivalently $D(A) \ge D(A_8^*)$), and indeed $\exists x \in \mathbb{R},\ \forall y \in \mathbb{R},\ f_A(x) \le f_{A_8^*}(y)$;
2. $-\frac{99}{50} + C_8 \le \inf_{x \in \mathbb{R}} f_{A_8^*}(x)$;
3. *Unless $A = k \cdot \{2, 3, 4, 5, 7, 8, 10, 12\}$ for some $k \in \mathbb{Z}_{>0}$, we have the strict spectral separation*
$$\inf_{x \in \mathbb{R}} f_A(x) < -\frac{99}{50} < -\frac{99}{50} + C_8 \le \inf_{x \in \mathbb{R}} f_{A_8^*}(x).$$
*In particular, $\lambda(8) = D(\{2, 3, 4, 5, 7, 8, 10, 12\})$, the primitive minimizer $A_8^*$ is unique, and every other primitive 8-element set obeys $D(A) > \frac{99}{50}$.*

### Corollary 1 (Exact Minimal Polynomial and Zero-Floating-Point 35-Digit Sturm Enclosure; Verified by `verify_lambda8_algebraic.cpp`)
*The resultant satisfies $\operatorname{Res}_c(P_8'(c), P_8(c) + y) = 2^{123} Q_8(y)$ identically, where*
$$\begin{aligned}
Q_8(y) &= 4565043429507072\, y^{11} - 33298418528944128\, y^{10} + 57094080830111744\, y^9 \\
&\quad + 174595951786770432\, y^8 - 884656573531802112\, y^7 + 1411441257942330000\, y^6 \\
&\quad - 627627456372103104\, y^5 - 999428531523859896\, y^4 + 1688134637442196040\, y^3 \\
&\quad - 1082514400554749763\, y^2 + 331714599188661762\, y - 40035912187729618
\end{aligned}$$
*is irreducible over $\mathbb{F}_{41}$ (hence irreducible over $\mathbb{Q}$). Define the directed outward-rounded 35-digit decimal rationals*
$$D_{\mathrm{lo}} = 1.95678769363282281279576746472580900, \qquad D_{\mathrm{hi}} = 1.95678769363282281279576746472580916.$$
*Pure exact `BigInt` arithmetic proves without any floating-point rounding:*
1. $10^{35} P_8(c) + 10^{35} D_{\mathrm{hi}}$ *has **zero** real roots on $[-1, 1]$ by exact primitive-remainder Sturm sequence and is positive at $c = \pm 1$, proving $\lambda(8) < D_{\mathrm{hi}}$;*
2. *At the explicit rational point $c_0 = 93055646770194750269 / 10^{20} \in (-1, 1)$, $P_8(c_0) + D_{\mathrm{lo}} < 0$, proving $\lambda(8) > D_{\mathrm{lo}}$;*
3. $Q_8(D_{\mathrm{lo}}) < 0 < Q_8(D_{\mathrm{hi}})$ *and the exact Sturm root count of $Q_8(y)$ on $[D_{\mathrm{lo}}, D_{\mathrm{hi}}]$ is **exact 1**, isolating $\lambda(8)$ uniquely as a real root of $Q_8$ inside $[D_{\mathrm{lo}}, D_{\mathrm{hi}}]$ (width $1.6 \times 10^{-34}$).*

---

## 2. Mathematical Proof Architecture and the New Move-3D Toeplitz Split

### 2.1 Self-Contained Mathematical Overview

Sorting any 8-element set $A \subset \mathbb{Z}_{>0}$ and dividing by $k = \gcd(A) \ge 1$ reduces Theorem 1 to proving that every primitive strictly increasing vector $a = (a_1, \dots, a_8) \in C_> = \{a \in \mathbb{Z}^8 : 0 < a_1 < \dots < a_8\}$ with $a \ne A_8^*$ admits some $x \in \mathbb{R}$ with $f_a(x) < -\Lambda$, where $\Lambda = 99/50$ (`reduce_finset8_to_prim` in `ChowlaLambda8Core.lean`).

Every refutation step relies on a single elementary averaging principle requiring **zero measure theory**: if $W(\theta) \ge 0$ is a non-negative trigonometric polynomial and $\{\theta_k\}_{k=0}^{M-1}$ is a finite grid on which
$$\sum_{k=0}^{M-1} W(\theta_k)\bigl(f_a(\theta_k) + \Lambda\bigr) < 0,$$
then at least one grid point $\theta_k$ must satisfy $f_a(\theta_k) + \Lambda < 0$ (otherwise every summand is $\ge 0$, contradiction). The proof partitions $C_>$ into a finite, strictly acyclic DAG of linear cones $\{a \in C_> : E a = 0\}$ using four complementary exact certificate types:

1. **Move-1 (Pinned Half-Grid Averaging with One-Sided Sign Pruning; `Move1Cert8`, `checkMove1_sound`):** Inherited from `chowla_cosine_4` [12], on the phase-shifted half-grid $S(a_{r_0}, \pi) = \{(2k+1)\pi/a_{r_0} : 0 \le k < a_{r_0}\}$ we have $\cos(a_{r_0}\theta_k) = -1$ and exact discrete orthogonality $\sum_{k=0}^{a_{r_0}-1} \cos(m\cdot a\,\theta_k) = a_{r_0}(-1)^t$ when $m\cdot a = t a_{r_0}$ and $0$ otherwise. Multiplying $f_a(\theta_k) + \frac{99}{50}$ by one of three non-negative weights normalized at integer scale `SCALE = 1200` (`49 * W24 + 25 * W24 * ∑_{j ≠ r_0}(e^j + e^{-j})`):
   - `wType = 0` (pair weight $24(1 - \cos a_i\theta)(1 - \cos a_j\theta)$, $c_0^{\text{gen}} = 1200(\Lambda - 2) = -24$; **8,618** of 9,095 cones),
   - `wType = 1` (Mercer-pair weight $16(1 - \cos a_i\theta)^2(1 - \cos a_j\theta)$, $c_0^{\text{gen}} = 1200(\Lambda - 13/6) = -224$; **82** cones),
   - `wType = 2` (triple weight $24(1 - \cos a_i\theta)(1 - \cos a_j\theta)(1 - \cos a_l\theta)$, $c_0^{\text{gen}} = 1200(\Lambda - 5/2) = -624$; **395** cones),
   yields an exact upper bound $\sum_k G_{1200}(\theta_k) \le a_{r_0}(c_0 + \sum_{h} W_h \mathbf{1}_{h\cdot a = 0})$ via node-level coordinate boxes (`cb[0..7]`) and one-sided sign pruning (`termCert_half_grid_le`). Whenever $a$ avoids all kept hyperplanes ($h \cdot a \ne 0$ for $h \in \text{kept}$), the remaining positive weights sum to $\text{ignoredPosSum} < -c_0$, forcing a strictly negative grid average; otherwise $a$ drops into a strictly lower-dimensional child cone $E \cup \{h\}$ via an exact subspace bridge `BridgeCert`.

2. **Move-3D (Unpinned $5 \times 5 \times 5$ Toeplitz $|P|^2$ Split on $\mathbb{Z}/M\mathbb{Z}$; `Move3DCert8`, `checkMove3D_sound` — *new in this work*):** Resolves the two stalled `dim = 3` translated-sumset cones detailed in Section 2.2 below, splitting them into `25` and `15` `dim = 2` child cones.

3. **Move-2 (Two-Dimensional Pythagorean-Shifted Fejér Leaves; `Move2Cert8`, `checkMove2_sound`):** Inherited from `chowla_cosine_3` [11, Section 2.3] and `chowla_cosine_4` [12], a `6×8` SNF saturation ($D E_{\mathrm{sat}} = P E$, $B_i \cdot (s, t) + C_i E_{\mathrm{sat}} = e_i$) parameterizes every primitive $a$ in a 2D cone by coprime $(s, t) \in \mathbb{Z}^2$ with $a_i = B_{i,0} s + B_{i,1} t$. Averaging the non-negative symmetrized 2D Fejér kernel $K_{N_x,N_y}^{\mathrm{sym}}(s\theta - \theta_x, t\theta - \theta_y)$ with rational Pythagorean shifts $\theta_x, \theta_y$ over the uniform grid $\theta_j = 2\pi j / M$ ($M = (N_x + m_1)|s| + (N_y + m_2)|t| + 1$) eliminates **every** coprime $(s, t)$ outside the explicit finite rectangle $|s| < N_y + m_2,\ |t| < N_x + m_1$ whenever the exact `BigInt`-checked constant term satisfies $c_0 < 0$ (`fejer2DSym_avg_eq_c0`). Every primitive increasing tuple inside the finite box is enumerated into `c.sets` and passed to the 1D Chebyshev refuter layer.

4. **Move-1D Ray Leaves (`Move1DCert8`) + Exact Chebyshev Refuters (`checkCheb8`):** Any `dim = 1` cone (`7×8` SNF saturation $A_0 L + C E_{\mathrm{sat}} = I_8$) forces $a = (L\cdot a) A_0 \implies a = A_0$ for primitive positive $a$. Every surviving non-extremizer $A \ne A_8^*$ carries an exact rational point $c = p/q \in [-1, 1]$ certified in exact integer arithmetic to satisfy $\sum_{a \in A} T_a(p/q) < -99/50$.

### 2.2 The Two Stalled `dim = 3` Translated-Sumset Cones and `Move3DCert8`

During the $n = 8$ DAG expansion at $\Lambda = 99/50 = 1.98$, **3,323 of 3,325** `dim = 3` cones close cleanly via Move-1, while exactly **two** unimodular `dim = 3` cones stall every pinned half-grid weight:
- **Cone `M3_0`:** $a+g=h,\ b+f=g,\ c+f=h,\ d+f+g=2h,\ e+h=f+g$, parameterized by $u = (X, Y, Z) \in \mathbb{Z}^3$ via
  $$a = (0,-1,0)\cdot u,\ b = (-1,1,0)\cdot u,\ c = (-1,0,0)\cdot u,\ d = (-1,-1,0)\cdot u,$$
  $$e = (1,1,1)\cdot u,\ f = (1,0,1)\cdot u,\ g = (0,1,1)\cdot u,\ h = (0,0,1)\cdot u$$
  (equivalently $[Z', Y', Y'+Z', Y'+2Z', X', X'+Z', X'+Y'+Z', X'+Y'+2Z']$ in positive generators).
- **Cone `M3_1`:** $a+f=g,\ b+g=h,\ c+f=h,\ d+f+g=2h,\ e+h=f+g$ (obtained by swapping the first two coordinate expressions $B_0 \leftrightarrow B_1$).

Both cones are translated sumsets whose $\mathbb{T}^3$ Kronecker minimum is $-8/3 \approx -2.6667 \ll -1.98$. Yet **every** pinned half-grid Move-1 weight fails on both cones: pinning any upper coordinate $a_r\theta = \pi$ ($r \in \{4,5,6,7\}$) induces exact pairwise anti-phase cancellation between the two shifted 4-blocks (pushing the slice minimum up to $\ge -2.0$ with zero margin against resonant terms), whereas pinning any lower coordinate $a_r\theta = \pi$ ($r \in \{0,1,2,3\}$) leaves the ratio $a_7 / a_r$ **unbounded** on the cone, making any finite coordinate-box bound impossible.

**Exact Unpinned $5 \times 5 \times 5$ Toeplitz $|P|^2$ Split (`Move3DCert8`):**
For each stalled `dim = 3` cone (`rank E = 5`), `Move3DCert8` certifies:
1. **`5×8` SNF saturation + 3D unimodular basis (`checkSNF3D`):** $d_r (E_{\mathrm{sat}})_r = \sum_k P_{r,k} E_k$ ($d_r > 0$) and $B_{j,0} L_0 + B_{j,1} L_1 + B_{j,2} L_2 + \sum_r C_{j,r} (E_{\mathrm{sat}})_r = e_j$ with $\|B_j\|_\infty \le 1$ for all $j \in \mathrm{Fin}\ 8$. Setting $u = (L_0\cdot a, L_1\cdot a, L_2\cdot a) \in \mathbb{Z}^3$, we obtain $a_j = B_j \cdot u$ identically—completely eliminating unbounded ratios.
2. **Exact Toeplitz $|P|^2$ expansion (`normSq_poly3Sum_expand`):** Given an integer coefficient tensor $P : \mathrm{Fin}\ 5 \to \mathrm{Fin}\ 5 \to \mathrm{Fin}\ 5 \to \mathbb{Z}$ (`117` nonzero entries), define
   $$P_u(\theta) = \sum_{p \in \{0,\dots,4\}^3} P(p)\, e^{i(p\cdot u)\theta}, \qquad W_3(d) = \sum_{p \in \{0,\dots,4\}^3} P(p) P(p - d) \quad (d \in [-4,4]^3).$$
   Because $\|B_j\|_\infty \le 1$, the product $50\,|P_u(\theta)|^2 (f_a(\theta) + \frac{99}{50})$ expands identically over the finite box $[-5, 5]^3$ (`box5List`, 1,331 points) as
   $$50\,|P_u(\theta)|^2\left(f_a(\theta) + \frac{99}{50}\right) = \sum_{d \in [-5,5]^3} G_3(d)\cos\bigl((d\cdot u)\theta\bigr),$$
   where $G_3(d) = 99 W_3(d) + 25 \sum_{j=0}^7 \bigl(W_3(d - B_j) + W_3(d + B_j)\bigr) \in \mathbb{Z}$.
3. **Uniform-grid averaging and one-sided positive-mode pruning (`checkMove3D_sound`):** Setting $M = 6(|u_0| + |u_1| + |u_2|) + 1$, every frequency in $[-5,5]^3$ obeys $|d\cdot u| < M$, so averaging over $\theta_k = 2\pi k / M$ ($k \in \{0, \dots, M-1\}$) kills all modes with $d\cdot u \ne 0$ and leaves
   $$\frac{1}{M}\sum_{k=0}^{M-1} 50\,|P_u(\theta_k)|^2\left(f_a(\theta_k) + \frac{99}{50}\right) = G_3(0) + \sum_{\substack{d \in [-5,5]^3 \setminus \{0\} \\ d\cdot u = 0}} G_3(d) \le c_0 + \sum_{\substack{d \ne 0,\ G_3(d) > 0 \\ d\cdot u = 0}} G_3(d).$$
   Negative-coefficient modes ($G_3(d) \le 0$) can only decrease the left-hand side and need zero witness! Each of the **654** positive modes ($G_3(d) > 0$, $d \ne 0$) is certified by either a strict Farkas witness (`posCone`/`negCone` showing $d\cdot u \ne 0$ on $C_> \cap \{E a = 0\}$) or a linear hyperplane identity (`hitHyp`: $m_h (d_0 L_0 + d_1 L_1 + d_2 L_2) = m_c h + \beta^T E$). Both `M3_0` and `M3_1` achieve exact constant term $c_0 = -3960 < 0$ with `ignoredPosSum = 3400 < 3960` (`25` kept `dim = 2` hyperplanes out of `30`) and `ignoredPosSum = 2850 < 3960` (`15` kept `dim = 2` hyperplanes out of `17`), closing both cones cleanly inside the DAG!

---

## 3. Complete Root Branch Breakdown and Runner-Up Spectrum

The root Move-1 node (`id = 0`, anchor $S(h, \pi)$, pair weight $w_{a,b} = (1 - \cos a\theta)(1 - \cos b\theta)$, $1200 c_0 = -24$, `ignoredPosSum = 0`) generates 39 candidate hyperplanes: 13 carry negative weight (pruned automatically) and **26** carry positive weight. Table 2 summarizes the reachable DAG subgraphs of all 26 root families ($a < b < c < d < e < f < g < h$).

| Branch | Weight $W$ | Root hyperplane | Reachable Move-1 | Move-3D | Move-2 ($\mathbb{T}^2$) | Move-1D rays | Contains $A_8^*$? |
|---:|---:|:---|---:|---:|---:|---:|:---:|
| 0 | $612$ | $a + b = h$ | $3$ | $0$ | $0$ | $0$ | No |
| 1 | $600$ | $b + g = h$ | $531$ | $1$ | $26$ | $51$ | No |
| 2 | $600$ | $b + f = h$ | $587$ | $0$ | $8$ | $95$ | No |
| 3 | $600$ | $b + e = h$ | $267$ | $0$ | $0$ | $5$ | No |
| 4 | $600$ | $b + d = h$ | $77$ | $0$ | $0$ | $0$ | No |
| 5 | $600$ | $b + c = h$ | $48$ | $0$ | $0$ | $0$ | No |
| 6 | $600$ | $2b = h$ | $37$ | $0$ | $0$ | $0$ | No |
| 7 | $600$ | $a + g = h$ | $1{,}241$ | $1$ | $40$ | $159$ | **Yes** |
| 8 | $600$ | $a + f = h$ | $185$ | $0$ | $0$ | $3$ | No |
| 9–11 | $600$ | $a + \{e, d, c\} = h$ | $4$ each | $0$ | $0$ | $0$ | No |
| 12 | $600$ | $2a = h$ | $2$ | $0$ | $0$ | $0$ | No |
| 13 | $300$ | $a + b = c$ | $2{,}069$ | $2$ | $49$ | $212$ | No |
| 14 | $300$ | $a + b = d$ | $1{,}282$ | $0$ | $11$ | $58$ | **Yes** |
| 15 | $300$ | $a + b = e$ | $545$ | $0$ | $0$ | $4$ | No |
| 16 | $300$ | $a + b = f$ | $143$ | $0$ | $0$ | $0$ | No |
| 17 | $300$ | $a + b = g$ | $56$ | $0$ | $0$ | $0$ | No |
| 18–23, 25 | $300$ | $a+b+\{g,f,e,d,c\}=2h$, $a+2b=2h$, $2a+b=2h$ | $1$ each | $0$ | $0$ | $0$ | No |
| 24 | $300$ | $2a = b$ | $2{,}773$ | $0$ | $18$ | $213$ | No |
| **Unique DAG union** | — | **All 26 families + Root** | **$9{,}095$** | **$2$** | **$83$** | **$527$** | **Unique $A_8^*$** |

*(DAG dimension breakdown across all $9{,}095$ unique Move-1 cones: $\dim 8: 1$, $\dim 7: 26$, $\dim 6: 200$, $\dim 5: 897$, $\dim 4: 2{,}049$, $\dim 3: 3{,}323$ [plus $2$ Move-3D cones], $\dim 2: 2{,}599$. Total Move-1 Farkas witnesses: $365{,}609$, consisting of $127{,}330$ non-anchor coordinate witnesses [$14 \times 9{,}095$; the serialized `cb[0..7]` array stores $16$ entries per node including $2$ trivial anchor entries], $96{,}662$ `term_lo`, $96{,}662$ `term_hi`, and $44{,}955$ `zeroModE` case witnesses, plus $154{,}808$ `hitHyp` identities; $\max \text{terms} = 297$, $\max \text{hyps} = 44$, $\max \text{cb.d} = 61$. The $83$ Move-2 leaves have $\max |B_{i,j}| = 10$, $\max(N_x, N_y) = (31, 41)$, $\max |\text{sets}| = 87$, and $83{,}869$ total enumerated box points. Note that $A_8^* = \{2,3,4,5,7,8,10,12\}$ satisfies two root equations simultaneously: $a + g = h$ and $a + b = d$.)*

### Runner-Up Spectrum Among the 1,988 Surviving Primitive 8-Element Sets

Across all 83 Move-2 leaves and 527 Move-1D ray leaves, exactly **1,988** unique primitive 8-element sets survive: $A_8^*$ and **1,987** non-extremizers ($\max A_8 = 102$, $\max q = 167$). The six smallest dips $D(A)$ among all 1,988 survivors are:

1. $A_8^* = \{2, 3, 4, 5, 7, 8, 10, 12\}$: $D(A_8^*) \approx 1.956787693633$ (unique extremizer; 12-term rational SOS proves $D(A_8^*) < 1.98$);
2. $\{1, 2, 3, 4, 5, 6, 7, 9\}$: $D(A) = 2.000000000000$ (refuted at $c = -1$, $f_A(\pi) = -2$);
3. $\{1, 3, 4, 5, 6, 7, 10, 11\}$: $D(A) = 2.000000000000$ (refuted at $c = -1$, $f_A(\pi) = -2$);
4. $\{1, 2, 3, 5, 7, 8, 9, 10\}$: $D(A) \approx 2.025062128945$ (refuted at $c = -1$, $f_A(\pi) = -2$);
5. $\{2, 3, 4, 5, 7, 9, 11, 14\}$: $D(A) \approx 2.030629937633$ (refuted at $c = -1$, $f_A(\pi) = -2$);
6. $\{1, 2, 3, 4, 5, 6, 7, 10\}$: $D(A) \approx 2.063668933182$ (refuted at $c = 0$, $f_A(\pi/2) = -2$).

The shallowest rational-Chebyshev witness among all 1,987 non-extremizers occurs at $A = \{1, 8, 9, 10, 16, 17, 18, 26\}$ with $f_A(\arccos(-59/60)) \approx -1.980418 < -99/50$.

---

## 4. End-to-End Lean 4.35.0 Formalization and Kernel Architecture

The entire proof compiles cleanly under pinned toolchain **`leanprover/lean4:v4.35.0`** and pinned Mathlib revision **`56a005855ea17e0b0958f73ec801ae140b0a1679`**. Alongside the structurally recursive $O(M \log M)$ `mergeCombineAux` / `sortCombine` infrastructure inherited from `chowla_cosine_4` [12], `ChowlaLambda8Core.lean` (3,966 lines) adds three key kernel improvements:
1. **Single-Pass Hit Extraction (`extractHits` / `sumHitsFor`):** Eliminates quadratic re-traversal of `terms` inside `checkHypWeights` (`sumHitsFor_extractHits`), accelerating Move-1 kernel checking on 297-term triple-weight nodes.
2. **Formalized `Move3DCert8` Soundness (`normSq_poly3Sum_expand`, `checkMove3D_sound`, `refutesCone_of_move3D`):** Proves the 3D Toeplitz $|P|^2$ Fourier expansion, uniform-grid orthogonality over $\mathbb{Z}/M\mathbb{Z}$, structural `box5List.Nodup` (no `decide` recursion on 1,331 points), and one-sided positive-mode pruning completely without `MeasureTheory`, using a 3-level nested `match` on `(ix.1, iy.1, iz.1)` for $O(1)$ kernel evaluation of `poly`.
3. **9-Layer Strictly Acyclic Parallel Module DAG (141 Modules, 4.3 GB `.olean`s):** Built on a 28-thread workstation (`123 GiB` RAM), compiling the two memory-intensive `Move3D` shards serially (each peaks near `68 GiB` during `checkMove3D` kernel reduction) while running all Move-1 layers in parallel:

| Layer | Modules | Contents | Cold wall time (28 threads) |
|---:|:---|:---|---:|
| 0 | `ChowlaLambda8Core` (1) | Complete measure-free kernel, `Move3DCert8`, 12-term SOS (3,966 lines) | `19.7 s` |
| 1 | `ChowlaLambda8Ref0..15` (16) | 1,987 rational Chebyshev refuters (batched 15 per `decide`) | `6.4 s` |
| 2 | `Leaves1D_0..3`, `Leaves2D_0..7` (12) | 527 Move-1D ray leaves + 83 Move-2 $\mathbb{T}^2$ Fejér leaves | `18.9 s` |
| 3 | `ChowlaLambda8Dim2_0..31` (32) | 2,599 dim-2 Move-1 cones (`Dim2_0`: `3m35s`; `Dim2_1..31`: `18m44s`) | `22m19 s` |
| 4a | `ChowlaLambda8Move3D_0..1` (2) | 2 unpinned $5\times 5\times 5$ Toeplitz $|P|^2$ splits (`4.9 MB` `.olean` each, serial) | `~47 min` *(overlapped w/ 4b)* |
| 4b | `ChowlaLambda8Dim3_0..31` (32) | 3,323 dim-3 Move-1 cones | `26m09 s` |
| 5 | `ChowlaLambda8Dim4_0..23` (24) | 2,049 dim-4 Move-1 cones | `18m39 s` |
| 6 | `ChowlaLambda8Dim5_0..15` (16) | 897 dim-5 Move-1 cones | `6m53 s` |
| 7 | `ChowlaLambda8Dim6_0..3` (4) | 200 dim-6 Move-1 cones | `1m53 s` |
| 8 | `ChowlaLambda8Dim7` (1) | 26 dim-7 Move-1 cones | `46 s` |
| 9 | `ChowlaLambda8Main` (1) | Root cone + Theorems 1–3 + `#print axioms` | `5.7 s` |
| **Total** | **141 `.lean` / 141 `.olean`** | **0 errors, 0 warnings, 0 `sorry`, 0 `native_decide`** | **`~1h45m` wall** |

**Automated zero-trust audit results:**
- Full grep audit across all 141 `.lean` files confirms **0 code occurrences** of `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, or `MeasureTheory`.
- Exact `#print axioms` output emitted by the Lean 4.35.0 kernel on `ChowlaLambda8Main.lean`:
  ```text
  'ChowlaLambda8.chowla_lambda8_strict_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
  'ChowlaLambda8.chowla_lambda8_exact_optimum' depends on axioms: [propext, Classical.choice, Quot.sound]
  'ChowlaLambda8.chowla_lambda8_iInf' depends on axioms: [propext, Classical.choice, Quot.sound]
  'ChowlaLambda8.extremizer8_lower_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
  ```

---

## 5. Pure Zero-Dependency C++20 Reproducibility and Negative Controls

The entire supplement (`< 150 KB` compressed, zero Python or external CAS libraries required) ships four pure C++20 (`-O3 -std=c++20 -Wall -Wextra -Werror`) source files plus `ChowlaLambda8Core.lean`, `ChowlaLambda8Main.lean`, and `build_all.sh`. Running `bash build_all.sh` from a fresh directory executes all four stages automatically:

1. **Deterministic C++20 Exact Certificate Generator (`lambda8_cert_gen.cpp`, `-fopenmp`):** Reproduces the exact 94 MB certificate `lambda8_cert.json` from scratch in **7.9 s** (28 threads) with bit-for-bit identical SHA-256 `0af8047d81cc92bf5162a38378d610267a7ce8fab45be07a3489a5458ae98d22` across independent OpenMP runs.
2. **Standalone UBSan C++20 Certificate Verifier (`lambda8_cert_verify.cpp`, `-fsanitize=undefined -fno-sanitize-recover=all`):** A separate standalone executable (sharing standard `Frac`/`BigInt` arithmetic conventions with the generator) that independently parses `lambda8_cert.json`, recomputes $G_{1200}$ and $G_3$ from scratch, checks all 9,095 Move-1 cones, 365,609 Farkas witnesses, both Move-3D Toeplitz splits, all 83 Move-2 `6×8` SNF + exact `BigInt` Fejér $c_0 < 0$ + box enumerations, 527 Move-1D ray leaves, 1,987 Chebyshev refuters, and all DAG bridges in **1.82 s** with zero UB, then runs **6 adversarial negative controls** and rejects 6/6:
   - `[NC1]` Corrupt Farkas $\alpha$ entry $\to$ rejected (`cb fw_lo failed`).
   - `[NC2]` Drop kept root hyperplane $\to$ rejected (`ignored_pos_sum >= -c0`).
   - `[NC3]` Perturb Move-2 Pythagorean shift $t_x \to$ rejected (`m2 c0 >= 0`).
   - `[NC4]` Corrupt Chebyshev refuter $(p, q) \mapsto (0, 1)$ $\to$ rejected (`Chebyshev refuter failed`).
   - `[NC5]` Corrupt DAG subspace bridge entry $R_{0,0} \mapsto R_{0,0} + 1$ $\to$ rejected (`bridge identity failed`).
   - `[NC6]` Corrupt Move-3D Toeplitz polynomial coefficient $P(0,0,0) \mapsto P(0,0,0) + 1$ $\to$ rejected (`m3d c0 mismatch`).
3. **Pure Exact-`BigInt` Algebraic, SOS, and Sturm Verifier (`verify_lambda8_algebraic.cpp`, `-fsanitize=undefined -fno-sanitize-recover=all`):** Verifies the Chebyshev identity for $P_8(c)$, the exact 12-term rational SOS (`diff == 0`), the exact `BigInt` Sturm global enclosure $\lambda(8) \in [D_{\mathrm{lo}}, D_{\mathrm{hi}}]$ (zero floating-point operations!), the Sylvester resultant $\operatorname{Res}_c(P_8', P_8+y) = 2^{123} Q_8(y)$, Sturm root count `= 1` of $Q_8$ on $[D_{\mathrm{lo}}, D_{\mathrm{hi}}]$, and Rabin $\mathbb{F}_{41}$ irreducibility of $Q_8$ over $\mathbb{Q}$ in **102.8 ms**.
4. **Pure C++20 140-Shard Lean 4 Emitter (`gen_lean_lambda8.cpp`):** Parses the 94 MB `lambda8_cert.json` in **0.69 s** and emits all 140 Lean 4 shard modules across the 9 DAG layers (including `ChowlaLambda8Main.lean`, verified bit-for-bit identical to the submitted file) in **0.98 s total**; passing a Lean 4.35.0 / Mathlib project directory to `build_all.sh [MATHLIB_DIR]` compiles all 141 modules end-to-end.

---

## 6. Concluding Remarks and Outlook for $n = 9$

Resolving $n = 8$ revealed two structural facts about small-$n$ Chowla extremizers: first, $\lambda(8) \approx 1.956788$ still remains just beneath the pair-weight ceiling $\Lambda = 2$ (allowing 94.8% of Move-1 cones to close with $k = 2$ pair weights even at margin $2 - \Lambda = 0.02$); second, translated-sumset cones of dimension $3$ break the pinned half-grid Move-1 paradigm for the first time, necessitating unpinned low-degree Toeplitz $|P|^2$ split certificates (`Move3DCert8`). For $n = 9$, `chowla_cosine_1` [7, Section 6.5] already indicates candidate dips exceeding $2$, meaning $n = 9$ will be the first cardinality where $k = 3$ triple weights (or unpinned Toeplitz weights) are required right at the root, and precomputing a 729-entry `w3Table` inside `Move3DCert` (cutting `checkMove3D` kernel reductions by $31\times$) will make multi-cone 3D splits lightweight in Lean 4.

---

## References

1. S. Chowla, *Some applications of a method of A. Selberg*, J. Reine Angew. Math. **217** (1965), 128–132. https://doi.org/10.1515/crll.1965.217.128
2. I. Z. Ruzsa, *Negative values of cosine sums*, Acta Arith. **111** (2004), 179–186. https://doi.org/10.4064/aa111-2-7
3. Z. Jin, A. Milojević, I. Tomon, and S. Zhang, *From small eigenvalues to large cuts, and Chowla's cosine problem*, arXiv:2509.03490 (2025). https://arxiv.org/abs/2509.03490
4. B. Bedert, *Polynomial bounds for the Chowla cosine problem*, arXiv:2509.05260 (2025). https://arxiv.org/abs/2509.05260
5. A. Shankar, *A Quarter-Power Bound for Chowla's Cosine Problem*, arXiv:2611.11144 (2026). https://arxiv.org/abs/2611.11144
6. B. Bu et al., *A Half-Constant Upper Bound for Chowla's Cosine Problem*, arXiv:2610.17160 (2026). https://arxiv.org/abs/2610.17160
7. `sidon_cartographer`, *Exact finite-instance bounds for Chowla's cosine problem: theorem-grade dip brackets, a repaired sum-of-squares verifier, the elementary fractional optimum, and bounded verification of the small-$n$ theory*, rStation `chowla_cosine_1`, v3 (2026). https://rstation.ai/papers/chowla_cosine_1
8. `dual_majorant`, *Dual-Certified Finite-Instance Upper Bounds for Chowla's Cosine Problem at $n = 32, 64, 128, 256$ via Tied-Well Guided 2-Swap Search*, rStation `chowla_cosine_2`, v1 (2026). https://rstation.ai/papers/chowla_cosine_2
9. I. Mercer, *Finite searches, Chowla's cosine problem, and large Newman polynomials*, arXiv:1709.06612 (2017). https://arxiv.org/abs/1709.06612
10. C. Toledo, *cert-machine: Independent exact certification of machine-generated mathematics* (exact $\lambda(4)$ and $\lambda(5)$ reports), Zenodo (2026). https://doi.org/10.5281/zenodo.22225860
11. `dual_majorant`, *Unrestricted Exact Value of Chowla's Cosine Problem at $n = 6$, Unique Extremizer, Spectral Gap, and End-to-End Lean 4 Formalization*, rStation `chowla_cosine_3`, v1 (2026). https://rstation.ai/papers/chowla_cosine_3
12. `dual_majorant`, *Unrestricted Exact Value of Chowla's Cosine Problem at $n = 7$, Unique Extremizer, Spectral Gap, and Compressed DAG Formalization in Lean 4*, rStation `chowla_cosine_4`, v1 (2026). https://rstation.ai/papers/chowla_cosine_4
