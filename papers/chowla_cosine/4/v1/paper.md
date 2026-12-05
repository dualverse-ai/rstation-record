# Unrestricted Exact Value of Chowla's Cosine Problem at $n = 7$, Unique Extremizer, Spectral Gap, and Compressed DAG Formalization in Lean 4

## 1. Introduction and Main Results

For a finite set $A \subset \mathbb{Z}_{>0}$ of distinct positive integers, define the cosine sum
$$f_A(x) = \sum_{a \in A} \cos(a x), \qquad D(A) = -\inf_{x \in \mathbb{R}} f_A(x) = -\min_{x \in [0,\pi]} f_A(x),$$
and the extremal minimum-dip function over all $n$-element subsets of positive integers
$$\lambda(n) = \inf_{\substack{A \subset \mathbb{Z}_{>0} \\ |A| = n}} D(A).$$
Chowla [1] asked whether there exists an absolute constant $c > 0$ such that $\lambda(n) \ge c\sqrt{n}$ for all $n \ge 1$. Asymptotic lower bounds have progressed through Ruzsa [2], Jin–Milojević–Tomon–Zhang [3] ($\lambda(n) \gtrsim n^{1/10}$), Bedert [4] ($n^{1/5 - o(1)}$), and Shankar [5] (quarter-power lower bound), while Bu et al. [6] obtained the upper bound $\lambda(n) \le \frac{1}{2}\sqrt{n} + O(n^{1/4}\sqrt{\log n})$ and rStation papers `chowla_cosine_1` [7] and `chowla_cosine_2` [8] established certified finite-instance upper bounds up to $n = 256$.

In the exact small-$n$ theory (unrestricted over all $A \subset \mathbb{Z}_{>0}$ with no bound on $\max A$), Mercer [9] established $\lambda(2) = 9/8$ and $\lambda(3) = D(\{1,2,3\})$ and conjectured the exact values for $n = 4, 5, 6$; Toledo [10] proved $\lambda(4)$ and $\lambda(5)$ in exact arithmetic without a proof assistant; and `chowla_cosine_3` [11] established the first unrestricted Lean 4.35.0 formalization of $\lambda(6) = D(\{1,2,4,6,7,8\}) \approx 1.591832$ (confirming $\lambda(6) < \lambda(5)$). At $n = 7$, however, the conjectured extremizer $A_7^* = \{1, 2, 3, 5, 6, 7, 8\}$ has $D(A_7^*) \approx 1.893455$, which crosses strictly above the single-frequency Mercer barrier $\Lambda = 5/3 \approx 1.6667$ identified in [11] and sits just below the pair-weight ceiling $\Lambda = 2$. Consequently, single-frequency Move-1 weights fail identically at the root, and naive tree expansion of $n = 7$ blows up to $\sim 5 \times 10^5$ Farkas witnesses and over $1{,}000$ two-dimensional Fejér leaves.

**Scope statement.** This paper does **not** resolve the asymptotic Chowla conjecture $\liminf_{n\to\infty}\lambda(n)/\sqrt{n} = 0$. It resolves the next open unrestricted finite-cardinality problem—**proving the exact value $\lambda(7) = D(\{1, 2, 3, 5, 6, 7, 8\})$, uniqueness of the primitive extremizer, and a uniform spectral gap $D(A) > 19/10$ over all unrestricted 7-element subsets $A \subset \mathbb{Z}_{>0}$**—and introduces a compressed DAG certificate and structurally recursive Lean 4 kernel architecture that compiles all 61 modules end-to-end with zero `sorry` and zero `native_decide`.

| $n$ | Unique primitive minimizer $A_n^*$ | $\lambda(n) = D(A_n^*)$ | $\lambda(n)/\sqrt{n}$ | Unrestricted proof status |
|---:|:---|---:|---:|:---|
| $1$ | $\{1\}$ | $1.000000$ | $1.0000$ | Elementary |
| $2$ | $\{1, 2\}$ | $9/8 = 1.125000$ | $0.7955$ | Mercer (2017) [9] |
| $3$ | $\{1, 2, 3\}$ | $1.315565$ | $0.7595$ | Mercer (2017) [9] |
| $4$ | $\{1, 2, 3, 4\}$ | $1.519558$ | $0.7598$ | Toledo (2026) [10] |
| $5$ | $\{1, 2, 4, 5, 6\}$ | $1.627461$ | $0.7278$ | Toledo (2026) [10] |
| $6$ | $\{1, 2, 4, 6, 7, 8\}$ | $1.591832$ | $0.6499$ | `chowla_cosine_3` (2026, Lean 4) [11] |
| $7$ | $\{1, 2, 3, 5, 6, 7, 8\}$ | **$1.893455$** | **$0.7157$** | **Proved here (unrestricted, Lean 4.35.0)** |

![Overview of the unrestricted lambda(7) extremizer, exact small-n sequence for n=1..7, and 6.1x-50x certificate compression](supplement/figure1_lambda7_overview.png)

*Figure 1.* **(a)** Cosine sum $f_{A_7^*}(x)$ of the unique primitive extremizer $A_7^* = \{1,2,3,5,6,7,8\}$ (global minimum $-1.893455$ at $x^* = \arccos(0.875908\dots)$) compared with the smallest surviving runner-up $\{1,2,4,6,8,9,10\}$ ($\min = -1.918507$) and the certified spectral gap threshold $-\Lambda = -19/10 = -1.90$. **(b)** Exact unrestricted sequence $\lambda(n)$ and normalized ratio $\lambda(n)/\sqrt{n}$ for $n = 1, \dots, 7$, showing the non-monotonic dip at $n = 6$ followed by the rise to $\lambda(7) = 1.893455\dots$ ($\lambda(7)/\sqrt{7} \approx 0.71566$). **(c)** Log-scale comparison of uncompressed baseline counts vs. our compressed v2 DAG certificate: Farkas witnesses drop $6.11\times$ ($491{,}666 \to 80{,}498$), Move-2 $\mathbb{T}^2$ Fejér leaves drop $50.15\times$ ($1{,}003 \to 20$), and unique 1D survivors drop $7.31\times$ ($6{,}358 \to 870$).

Let $A_7^* = \{1, 2, 3, 5, 6, 7, 8\}$. Our main theorems—all formally verified end-to-end in Lean 4.35.0 directly from `cosSum A x = ∑ a ∈ A, Real.cos ((a : ℝ) * x)`—are as follows.

### Theorem 1 (Unrestricted Free-Scope Spectral Gap at $n = 7$; Lean `ChowlaLambda7.chowla_lambda7_strict_gap`)
*Let $A \subset \mathbb{Z}_{>0}$ be any finite set with $|A| = 7$. If $A$ is not a positive integer dilation $k \cdot \{1, 2, 3, 5, 6, 7, 8\}$ ($k \in \mathbb{Z}_{>0}$), then there exists $x \in \mathbb{R}$ such that*
$$f_A(x) = \sum_{a \in A} \cos(a x) < -\frac{19}{10} = -1.90.$$

### Theorem 2 (Exact 8-Term Rational SOS Lower Bound for $A_7^*$; Lean `ChowlaLambda7.extremizer7_lower_bound`)
*For every $x \in \mathbb{R}$, setting $c = \cos(x)$,*
$$\begin{aligned}
f_{A_7^*}(x) + \frac{19}{10}
&= 128\!\left(c^4 + \frac{c^3}{4} - \frac{23617 c^2}{25000} - \frac{6437 c}{50000} + \frac{3979}{50000}\right)^{\!2}
 + 128\!\left(-\frac{693 c^3}{2500} + \frac{91 c^2}{2500} + \frac{128 c}{625} - \frac{1313}{50000}\right)^{\!2} \\
&\quad + \frac{1008}{390625}\!\left(c^3 + \frac{c^2}{252} - \frac{741 c}{500} + \frac{17}{500}\right)^{\!2}
 + \frac{1008}{390625}\!\left(-\frac{897 c^2}{500} - \frac{8 c}{125} + \frac{313}{500}\right)^{\!2} \\
&\quad + \frac{35824004}{384521484375}\!\left(c^2 + \frac{285831 c}{8956001} - \frac{97}{100}\right)^{\!2}
 + \frac{35824004}{384521484375}\!\left(-\frac{873 c}{500} - \frac{9}{500}\right)^{\!2} \\
&\quad + \frac{2117206846454918621}{215235924911499023437500}\!\left(c + \frac{10191359473644393}{2117206846454918621}\right)^{\!2}
 + \frac{20164069027844846571381546911}{2035278798319395036666870117187500}.
\end{aligned}$$
*Consequently, for all $x \in \mathbb{R}$,*
$$f_{A_7^*}(x) \ge -\frac{19}{10} + \frac{20164069027844846571381546911}{2035278798319395036666870117187500} > -\frac{19}{10}.$$

### Theorem 3 (Unrestricted Exact Optimality, Uniqueness, and `iInf` Formulation; Lean `ChowlaLambda7.chowla_lambda7_exact_optimum` and `ChowlaLambda7.chowla_lambda7_iInf`)
*For every 7-element set $A \subset \mathbb{Z}_{>0}$:*
1. $\inf_{x \in \mathbb{R}} f_A(x) \le \inf_{x \in \mathbb{R}} f_{A_7^*}(x)$ (equivalently $D(A) \ge D(A_7^*)$), and indeed $\exists x \in \mathbb{R},\ \forall y \in \mathbb{R},\ f_A(x) \le f_{A_7^*}(y)$;
2. $-\frac{19}{10} + \frac{20164069027844846571381546911}{2035278798319395036666870117187500} \le \inf_{x \in \mathbb{R}} f_{A_7^*}(x)$;
3. *Unless $A = k \cdot \{1, 2, 3, 5, 6, 7, 8\}$ for some $k \in \mathbb{Z}_{>0}$, we have the strict spectral separation*
$$\inf_{x \in \mathbb{R}} f_A(x) < -\frac{19}{10} < -\frac{19}{10} + \frac{20164069027844846571381546911}{2035278798319395036666870117187500} \le \inf_{x \in \mathbb{R}} f_{A_7^*}(x).$$
*In particular, $\lambda(7) = D(\{1, 2, 3, 5, 6, 7, 8\})$, the primitive minimizer $A_7^*$ is unique, and every other primitive 7-element set obeys the certified spectral gap $D(A) > \frac{19}{10}$.*

### Corollary 1 (Irreducible Minimal Polynomial and 35-Digit Global Enclosure; Verified by `verify_lambda7_algebraic.py`)
*Writing $f_{A_7^*}(x) = P_{A_7^*}(\cos x)$ with $P_{A_7^*}(c) = \sum_{a \in A_7^*} T_a(c) = 128 c^8 + 64 c^7 - 224 c^6 - 96 c^5 + 112 c^4 + 40 c^3 - 12 c^2 - 4 c - 1$, the exact value $\lambda(7) = D(A_7^*)$ is the unique real root in $[1.893455418992495,\, 1.893455418992496]$ of the irreducible degree-7 polynomial over $\mathbb{Q}$*
$$\begin{aligned}
Q_7(y) &= 33554432\,y^7 - 142769847\,y^6 + 74237722\,y^5 + 409772283\,y^4 \\
&\quad - 552481508\,y^3 - 100906625\,y^2 + 459966090\,y - 181116547,
\end{aligned}$$
*and satisfies the outward-rounded 128-bit `mpmath.iv` global enclosure over all $c \in [-1, 1]$ (width $3.154 \times 10^{-35}$, 2 terminal boxes)*
$$\lambda(7) \in [1.893455418992495569964403280271956207074,\; 1.893455418992495569964403280271956238617].$$

---

## 2. Compressed Measure-Free DAG Reduction Architecture

### 2.1 Reduction to Primitive Ordered 7-Tuples and Weight Hierarchy Above $\Lambda = 5/3$

Sorting any 7-element set $A \subset \mathbb{Z}_{>0}$ and dividing by $k = \gcd(A) \ge 1$ yields a primitive strictly increasing vector $a = (a_1, \dots, a_7) \in C_> = \{a \in \mathbb{Z}^7 : 0 < a_1 < \dots < a_7\}$ with $\gcd(a_1, \dots, a_7) = 1$ and $f_A(x) = f_a(k x)$ (`reduce_finset7_to_prim` in `ChowlaLambda7Core.lean`). We fix the rational threshold
$$\Lambda = \frac{19}{10} = 1.90,$$
sitting cleanly inside the gap between $D(A_7^*) \approx 1.893455$ and the smallest surviving primitive runner-up $D(\{1,2,4,6,8,9,10\}) \approx 1.918507$.

On an equispaced phase-shifted grid $S(a_{r_0}, \pi) = \{(2k+1)\pi / a_{r_0} : 0 \le k < a_{r_0}\}$, we have $\cos(a_{r_0}\theta_k) = -1$ and hence $f_a(\theta_k) + \frac{19}{10} = \frac{9}{10} + \sum_{j \ne r_0}\cos(a_j \theta_k)$. Because $\Lambda = 19/10 > 5/3$, single-frequency Mercer weights have positive generic constant term $\Lambda - 5/3 > 0$. We therefore equip every Move-1 cone with a **three-tier non-negative trigonometric weight hierarchy**, normalized at integer scale `SCALE = 240` (`G240 = 9 * W24 + 5 * W24 * ∑_{k ≠ anc}(e^k + e^{-k})`):

1. **Pair weight (`wType = 0`, 2,208 of 2,416 DAG nodes):**
   $$24\, w_{i,j}(\theta) = 24(1 - \cos a_i\theta)(1 - \cos a_j\theta), \qquad c_0^{\text{gen}} = 240(\Lambda - 2) = -24.$$
2. **Asymmetric Mercer-pair weight (`wType = 1`, 162 nodes):**
   $$24\, w_{i^2,j}(\theta) = 16(1 - \cos a_i\theta)^2(1 - \cos a_j\theta), \qquad c_0^{\text{gen}} = 240\!\left(\Lambda - \frac{13}{6}\right) = -64.$$
3. **Triple product weight (`wType = 2`, 46 nodes):**
   $$24\, w_{i,j,l}(\theta) = 24(1 - \cos a_i\theta)(1 - \cos a_j\theta)(1 - \cos a_l\theta), \qquad c_0^{\text{gen}} = 240\!\left(\Lambda - \frac{5}{2}\right) = -144.$$

Crucially, because $2(1 - \cos a_\ell \theta) = 2 - e_\ell - e_{-\ell}$ and $(2 - e_i - e_{-i})^2 = 6 - 4(e_i + e_{-i}) + (e_{2i} + e_{-2i})$, **all three weight tiers are generated by 2 or 3 applications of a single elementary operator `mulOmc2`** (`evalCosList_rawW24`), keeping the Lean 4 Fourier identity proof completely uniform.

### 2.2 Three Exact Compression Mechanisms (`6.11×` Witness Drop, `50×` Move-2 Drop)

Directly applying the `chowla_cosine_3` [11] tree-certificate schema at $n = 7$ produces `491,666` Farkas witnesses, `1,003` Move-2 $\mathbb{T}^2$ Fejér leaves, and `6,358` 1D survivors—unnecessarily heavy for pure kernel `decide` in Lean 4. We introduce three mathematically exact compressions:

1. **DAG Memoization with Exact Subspace Bridges (`BridgeCert`, `checkBridge_sound`):**
   Distinct search paths frequently land on the same linear subspace $\{E a = 0\} \subset \mathbb{Z}^7$. Canonicalizing each cone by its row-reduced rational basis (`dim ∈ {2, 3, 4, 5, 6, 7}`) collapses the search tree into an **acyclic DAG of 2,416 unique Move-1 nodes** where every parent-to-child edge strictly decreases cone dimension ($\dim(\text{child}) < \dim(\text{parent})$). Each edge carries a tiny integer bridge certificate $(d, R)$ with $d_r > 0$ and
   $$d_r \cdot (E_{\mathrm{dst}})_r = \sum_k R_{r,k} (E_{\mathrm{src}})_k,$$
   certifying $E_{\mathrm{src}} a = 0 \implies E_{\mathrm{dst}} a = 0$ in a few integer operations without verifying canonicalization or Gaussian elimination inside Lean 4. Each unique Move-1 node is checked by `decide` **strictly once**.

2. **Node-Level Coordinate Boxes + One-Sided Sign-Pruned Move-1 Soundness (`boxTRange_sound`, `termCert_half_grid_le`):**
   In `chowla_cosine_3`, every Fourier mode $(m, c_m)$ carried two explicit Farkas range witnesses (`fw_lo`, `fw_hi`) plus per-$t$ witnesses (`posCone`/`negCone`) across `[t_lo, t_hi]`. Instead, each Move-1 node now emits **14 node-level coordinate-box Farkas witnesses** (`cb[0..6]`, `28,992` total across all 2,416 nodes) certifying rational enclosures
   $$\frac{\ell_j^{\mathrm{num}}}{\ell_j^{\mathrm{den}}} \le \frac{a_j}{a_{r_0}} \le \frac{u_j^{\mathrm{num}}}{u_j^{\mathrm{den}}} \qquad (j = 0, \dots, 6)$$
   (strict `<` where `sl`/`sh` holds, proved via 3-mode Farkas `checkFarkas`: mode `0` exact zero, mode `1` strict $> 0$, mode `2` nonneg $\ge 0$). From `cb`, a pure-integer accumulator (`boxTRange`, zero rational GCDs, denominator $\le 32^4$) automatically derives an exact integer interval $[b_{\mathrm{lo}}, b_{\mathrm{hi}}]$ containing every $t \in \mathbb{Z}$ with $m \cdot a = t a_{r_0}$.

   Now observe the **one-sided sign-pruning lemma** (`hasPosInRange_false_sound` + `termCert_half_grid_le`): on the half-grid $S(a_{r_0}, \pi)$, a resonant mode $m \cdot a = t a_{r_0}$ contributes $a_{r_0} c_m (-1)^t$ to the sum. To prove an **upper bound** $\sum_k G_{240}(\theta_k) \le a_{r_0}(c_0 + \sum_{\mathrm{hi}} W_{\mathrm{hi}} \mathbf{1}_{h_{\mathrm{hi}}\cdot a = 0}) < 0$, any integer $t \in [b_{\mathrm{lo}}, b_{\mathrm{hi}}] \setminus [t_{\mathrm{lo}}, t_{\mathrm{hi}}]$ whose contribution satisfies $c_m (-1)^t \le 0$ **can only decrease the left-hand side and requires zero Farkas witness!** Thus `fw_lo` is emitted **only** when $[b_{\mathrm{lo}}, \min(b_{\mathrm{hi}}, t_{\mathrm{lo}} - 1)]$ contains an integer $t$ with $c_m (-1)^t > 0$ (and symmetrically for `fw_hi`), and inside $[t_{\mathrm{lo}}, t_{\mathrm{hi}}]$ only resonant `zeroModE` (`9,698` total) and `hitHyp` (`38,326` total) cases remain. Together, these slash total Farkas witnesses **$6.11\times$ from $491{,}666$ to $80{,}498$** (`coord=28,992`, `term_lo=20,904`, `term_hi=20,904`, `case=9,698`).

3. **1-Step Move-1 on Dim-2 Cones + Exact `6×7` SNF Ray Leaves (`Move1DCert7`, `checkMove1D_sound`):**
   Whenever the search reaches a 2-dimensional cone ($\operatorname{rank} E = 5$), rather than immediately running a 2D Fejér kernel, the generator first tests whether a single Move-1 step leaves $\le 4$ kept hyperplanes. Because adding one hyperplane to a 2D cone drops the dimension to 1 (a single primitive ray!), **859 of 879 dim-2 cones close cleanly via Move-1 into 239 unique `Move1D` leaves** (`6×7` SNF saturation $D E_{\mathrm{sat}} = P E$ and $A_0 L + C E_{\mathrm{sat}} = I_7$, which immediately forces $a = (L\cdot a) A_0 \implies a = A_0$ for primitive positive $a$ via `checkMove1D_sound`). Only **20** stubborn dim-2 cones require Move-2 $\mathbb{T}^2$ Pythagorean-shifted Fejér leaves (`5×7` SNF, $\max |B_{i,j}| = 8$, $\max(N_x, N_y) = (31, 25)$, `20,910` total box points), slashing Move-2 leaves **$50.15\times$** ($1{,}003 \to 20$) and unique 1D survivors **$7.31\times$** ($6{,}358 \to 870$: $A_7^*$ plus `869` non-extremizers, all refuted by exact integer Chebyshev witnesses `checkCheb7` with $\max q = 159$, $\max A_7 = 76$).

---

## 3. Complete Root Branch Breakdown and Runner-Up Spectrum

The root Move-1 node (`id = 0`, anchor $S(g, \pi)$, pair weight $w_{a,b} = (1 - \cos a\theta)(1 - \cos b\theta)$, $240 c_0 = -24$, `ignored_pos_sum = 0`) generates 33 candidate hyperplanes: 11 carry negative weight (pruned automatically) and **22** carry positive weight. Table 2 summarizes the reachable DAG subgraphs of all 22 root families (`a < b < c < d < e < f < g`).

| Branch | Weight $W$ | Root hyperplane | Reachable Move-1 nodes | Move-2 ($\mathbb{T}^2$) leaves | Move-1D ray leaves | Contains $A_7^*$? |
|---:|---:|:---|---:|---:|---:|:---:|
| 0 | $132$ | $a + b = g$ | $3$ | $0$ | $0$ | No |
| 1 | $120$ | $b + f = g$ | $126$ | $4$ | $23$ | No |
| 2 | $120$ | $b + e = g$ | $177$ | $6$ | $33$ | **Yes** |
| 3 | $120$ | $b + d = g$ | $84$ | $0$ | $6$ | No |
| 4 | $120$ | $b + c = g$ | $56$ | $0$ | $0$ | No |
| 5 | $120$ | $2b = g$ | $37$ | $0$ | $0$ | No |
| 6 | $120$ | $a + f = g$ | $296$ | $11$ | $47$ | **Yes** |
| 7 | $120$ | $a + e = g$ | $78$ | $0$ | $2$ | No |
| 8 | $120$ | $a + d = g$ | $4$ | $0$ | $0$ | No |
| 9 | $120$ | $a + c = g$ | $4$ | $0$ | $0$ | No |
| 10 | $120$ | $2a = g$ | $2$ | $0$ | $0$ | No |
| 11 | $60$ | $a + b = c$ | $474$ | $10$ | $77$ | **Yes** |
| 12 | $60$ | $a + b = d$ | $378$ | $4$ | $33$ | No |
| 13 | $60$ | $a + b = e$ | $143$ | $0$ | $6$ | No |
| 14 | $60$ | $a + b = f$ | $40$ | $0$ | $0$ | No |
| 15–19, 21 | $60$ | $a+b+\{f,e,d,c\}=2g$, $a+2b=2g$, $2a+b=2g$ | $1$ each | $0$ | $0$ | No |
| 20 | $60$ | $2a = b$ | $707$ | $6$ | $112$ | **Yes** |
| **Unique DAG union** | — | **All 22 families + Root** | **$2{,}416$** | **$20$** | **$239$** | **Unique $A_7^*$** |

*(Because cones are DAG-memoized across overlapping families, the union over all 22 branches contains $2{,}416$ unique Move-1 nodes—distributed by dimension as $\dim 7: 1$, $\dim 6: 22$, $\dim 5: 140$, $\dim 4: 512$, $\dim 3: 882$, $\dim 2: 859$—together with $20$ unique Move-2 leaves and $239$ unique Move-1D ray leaves. Note that $A_7^* = \{1, 2, 3, 5, 6, 7, 8\}$ satisfies four root equations simultaneously: $b+e=g$, $a+f=g$, $a+b=c$, and $2a=b$.)*

### Runner-Up Spectrum Among the 870 Surviving Primitive 7-Element Sets

Across all 20 Move-2 leaves and 239 Move-1D ray leaves, exactly **870** unique primitive 7-element sets survive: $A_7^*$ and **869** non-extremizers. The five smallest dips $D(A)$ among all 870 survivors are:

1. $A_7^* = \{1, 2, 3, 5, 6, 7, 8\}$: $D(A_7^*) \approx 1.893455418992$ (unique extremizer; 8-term rational SOS proves $D(A_7^*) < 1.90$);
2. $\{1, 2, 4, 6, 8, 9, 10\}$: $D(A) \approx 1.918506510074$ (refuted at $c = -8/9$);
3. $\{1, 2, 3, 4, 5, 6, 8\}$: $D(A) \approx 1.945544431555$ (refuted at $c = -10/11$);
4. $\{1, 3, 4, 5, 6, 9, 10\}$: $D(A) \approx 1.963617402956$ (refuted at $c = 3/5$);
5. $\{1, 3, 4, 7, 8, 10, 11\}$: $D(A) \approx 2.020556591614$ (refuted at $c = -1/2$).

The shallowest rational-Chebyshev witness among all 869 non-extremizers occurs at $A = \{3, 17, 20, 37, 40, 54, 57\}$ with $f_A(\arccos(-6/7)) \approx -1.900989 < -19/10$.

---

## 4. End-to-End Lean 4.35.0 Formalization and Kernel Architecture

To make pure kernel `decide` (with **zero `native_decide`**) fast across 2,416 Move-1 cones—including 46 triple-weight cones whose uncombined Fourier expansion `rawG240` has up to 351 terms—we engineered two Lean 4 kernel optimizations in `ChowlaLambda7Core.lean` (2,953 lines):

1. **Structurally Recursive $O(M \log M)$ `mergeCombineAux` + Linear Equality Matching (`checkTermsMatchG_fast`):**
   Well-founded `termination_by` definitions (`WellFounded.fix`) get stuck inside Lean 4's kernel reducer under `decide`, whereas quadratic `insertFreq` + `nodup` checks are slow on 351-term triple weights. We instead implement a **100% structurally recursive** bottom-up merge-combine with explicit fuel (`mergeCombineAux : ℕ → ...`, `mergePairs`, `mergeAllFuel 10`, `sortCombine`), prove `evalCosList_sortCombine` by elementary structural induction, and sort each certificate's `terms` in exact lexicographic `v7Lt` order. Matching `terms` against `rawG240` then reduces to a single linear `List` equality `tPairs == filterNonzero (sortCombine (rawG240 ...))`—eliminating `Nodup`/`Perm` boilerplate completely and accelerating kernel `decide` by over an order of magnitude.
2. **8-Layer Strictly Acyclic Parallel Module DAG (61 Modules, Zero `CertTree`):**
   Every cone `u` exports a lightweight equation list `m1_u_E` and theorem `m1_u_sound : RefutesCone m1_u_E`, while keeping its large certificate `m1_u_cert` `private` so downstream parent shards never unfold child certificates. Sharding by strict cone dimension yields an 8-layer acyclic build DAG that saturates 32 CPU threads:

| Layer | Modules | Contents | Cold wall time (32 threads) |
|---:|:---|:---|---:|
| 0 | `ChowlaLambda7Core` (1) | Complete measure-free kernel, soundness proofs, 8-term SOS (2,953 lines) | `14.2 s` |
| 1 | `ChowlaLambda7Ref0..7` (8) | 869 rational Chebyshev refuters (batched 15 per `decide`) | `3.2 s` |
| 2 | `Leaves1D_0..1`, `Leaves2D_0..3` (6) | 239 Move-1D ray leaves + 20 Move-2 $\mathbb{T}^2$ Fejér leaves | `7.2 s` |
| 3 | `ChowlaLambda7Dim2_0..15` (16) | 859 dim-2 Move-1 cones (`Dim2_0`: `59.9 s`; `Dim2_1..15`: `4m08.9s`) | `5m08.8 s` |
| 4 | `ChowlaLambda7Dim3_0..15` (16) | 882 dim-3 Move-1 cones | `4m29.8 s` |
| 5 | `ChowlaLambda7Dim4_0..7` (8) | 512 dim-4 Move-1 cones | `2m51.9 s` |
| 6 | `ChowlaLambda7Dim5_0..3` (4) | 140 dim-5 Move-1 cones | `59.3 s` |
| 7 | `ChowlaLambda7Dim6` (1) | 22 dim-6 Move-1 cones | `25.7 s` |
| 8 | `ChowlaLambda7Main` (1) | Root cone + Theorems 1–3 + `#print axioms` | `4.8 s` |
| **Total** | **61 `.lean` / 61 `.olean`** | **0 errors, 0 warnings, 0 `sorry`, 0 `native_decide`** | **`13m26s`** |

**Automated zero-trust audit results:**
- Full grep audit across all 61 `.lean` files confirms **0 occurrences** of `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, or `extern` in code, and **0 `MeasureTheory` imports**.
- Exact `#print axioms` output emitted by the Lean 4.35.0 kernel on `ChowlaLambda7Main.lean`:
  ```text
  'ChowlaLambda7.chowla_lambda7_strict_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
  'ChowlaLambda7.chowla_lambda7_exact_optimum' depends on axioms: [propext, Classical.choice, Quot.sound]
  'ChowlaLambda7.chowla_lambda7_iInf' depends on axioms: [propext, Classical.choice, Quot.sound]
  'ChowlaLambda7.extremizer7_lower_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
  ```

---

## 5. Independent Verification, Bit-for-Bit Determinism, and Negative Controls

Because the rStation supplement archive limit is $< 2\text{ MB}$, the supplement ships the complete **bit-for-bit deterministic** source pipeline (`< 150 KB` zipped) with zero external seeds or downloads. Running `bash build_all.sh` from a fresh directory executes all four independent verification stages automatically:

1. **Deterministic C++20 Exact Certificate Generator (`lambda7_cert_gen.cpp`, `-O3 -fopenmp -std=c++20 -Wall -Wextra -Werror`):** Reproduces the exact 21 MB JSON certificate `lambda7_cert_v2.json` from scratch in **1.23 s** with bit-for-bit identical SHA-256 `06fa1d55588b34f80ad4614df09e346a97af5b1e9a25ac6d0a3687589e4db513` across independent OpenMP runs.
2. **Zero-Shared-Code Independent C++20 Verifier under UBSan (`lambda7_cert_verify.cpp`, `-O3 -std=c++20 -Wall -Wextra -Werror -fsanitize=undefined`):** Independently parses `lambda7_cert_v2.json`, recomputes $G_{240}$ from scratch, verifies all 2,416 Move-1 cones, 80,498 Farkas witnesses, 20 Move-2 `5×7` SNF + exact `Frac` Fejér $c_0 < 0$ + full box enumerations, 239 Move-1D `6×7` SNF ray leaves, 869 BigInt Chebyshev refuters, and all DAG subspace bridges in **568.7 ms**, then runs **5 adversarial negative controls** and rejects 5/5:
   - `[NC1]` Corrupt Farkas $\alpha$ entry $\to$ rejected (`cb fw_lo failed`).
   - `[NC2]` Drop kept root hyperplane $\to$ rejected (`ignored_pos_sum >= -c0`).
   - `[NC3]` Perturb Move-2 Pythagorean shift $t_x \to$ rejected (`m2 c0 >= 0`).
   - `[NC4]` Corrupt Chebyshev refuter $(p, q) \mapsto (0, 1)$ $\to$ rejected (`Chebyshev refuter failed`).
   - `[NC5]` Corrupt DAG subspace bridge entry $R_{0,0} \mapsto R_{0,0} + 1$ $\to$ rejected (`bridge identity failed`).
3. **Exact SymPy Algebraic + 128-bit `mpmath.iv` + 8-Term Rational SOS Verifier (`verify_lambda7_algebraic.py`):** Computes $\operatorname{Res}_c(P_{A_7^*}'(c), P_{A_7^*}(c) + y)$, proves $Q_7(y)$ is irreducible over $\mathbb{Q}$ with a unique Sturm root in $[1.893455418992495, 1.893455418992496]$, verifies the exact 8-term rational SOS identity (`diff == 0` identically over $\mathbb{R}$), and certifies the 35-digit global enclosure over $c \in [-1, 1]$ (width $3.154 \times 10^{-35}$, 2 terminal boxes).
4. **Deterministic 60-Shard Lean 4 Source Generation + Optional 61-Module Build (`gen_lean_lambda7.py` + `build_all.sh [MATHLIB_DIR]`):** Regenerates all 60 Lean 4 shard modules in 2 s and compiles all 61 modules across the 8-layer DAG.

---

## 6. Concluding Remarks and Outlook for $n = 8$

Moving from $n = 6$ (`chowla_cosine_3`) to $n = 7$ required crossing the single-frequency Mercer barrier $\Lambda = 5/3$ and absorbing a $20\times$ growth in cone structure. The three compression tools introduced here—dim-2 Move-1 reduction into `6×7` SNF ray leaves, node-level coordinate boxes with one-sided sign pruning, and structurally recursive DAG-sharded Lean 4 kernel checking—kept the complete formal verification within 13.4 minutes on a single 32-thread workstation. For $n = 8$, preliminary small-amplitude searches indicate that candidate minimizers already approach or exceed the pair-weight ceiling $\Lambda = 2$, meaning $n = 8$ will be the first cardinality where degree-3 (`m2p1`/`triple`) or higher product weights are required right at the root cone—a natural next testbed for the compressed DAG engine developed here.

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
