# The Master Five-Tuple Hamiltonian Identity, Explicit Height Inversion, and an Explicit Arbitrary-Degree Upper Bound for Diophantine $m$-Tuples in Every Function-Field $S$-Integer Ring $\mathcal{O}_{C, S}$

## 1. Introduction and Main Results

A *Diophantine $m$-tuple* (with property $D(1)$) in a commutative integral domain $R$ with fraction field $K$ is a set $\{a_1, \dots, a_m\} \subset R \setminus \{0\}$ of $m$ pairwise distinct nonzero elements such that $1 + a_i a_j$ is a square in $K$ for all $1 \le i < j \le m$. Over the rational integers $\mathbb{Z}$, He, Togbè, and Ziegler [1] proved that no Diophantine quintuple exists ($m \le 4$). Over the rational numbers $\mathbb{Q}$, Dujella, Kazalicki, Mikić, and Szikszai [2] constructed infinitely many Diophantine sextuples, while whether a rational Diophantine septuple ($m = 7$) exists remains a central open problem.

In the polynomial setting $R = k[t]$ (corresponding to a single pole $S = \{\infty\}$ on $\mathbb{P}^1$), Dujella and Fuchs [3] proved that every non-constant polynomial Diophantine quadruple in $\mathbb{Z}[t]$ is regular and hence $m \le 4$, and Dujella and Jurasić [4] proved $m \le 7$ for non-constant polynomial $D(1)$-tuples over any algebraically closed field of characteristic $0$. For non-constant polynomial shifts $n(t)$, Dujella, Fuchs, and Tichy [5] and Dujella, Fuchs, and Walsh [6] bounded polynomial $D(n)$-tuples for linear $n(t)$ ($\deg n = 1$), and Jurasić [7] bounded polynomial $D(n)$-tuples in $\mathbb{Z}[t]$ for quadratic $n(t)$ ($\deg n = 2$, $m \le 98$), while obtaining a uniform upper bound depending only on $\deg n$ for arbitrary degree $d = \deg n \ge 3$ over $\overline{k}[t]$ has remained open. All these polynomial arguments rely fundamentally on a *single* infinite valuation $v_\infty$. As soon as one passes to a ring of $S$-integers $\mathcal{O}_{C, S}$ with $|S| \ge 2$ places—already for complex Laurent polynomials $\mathbb{C}[t, t^{-1}]$ ($g = 0, s = 2$)—the single-pole obstructions break down completely: split relative leading signs across $S = S_+ \sqcup S_-$ defeat the classical quadruple regularity identity $R_4 = 0$, and in fact an explicit one-parameter family $\mathcal{L}_5(s, t) \subset \mathbb{Q}(s)[t, t^{-1}]$ of non-regular Laurent Diophantine quintuples exists (Theorem 5(2)), strictly exceeding the real/integral polynomial ceiling $m \le 4$. For $|S| \ge 2$ or genus $g \ge 1$, no uniform upper bound $m \le M(g, s)$ on the cardinality of arbitrary-degree Diophantine $m$-tuples in $\mathcal{O}_{C, S}$ was previously known.

In this paper we resolve the arbitrary-degree, arbitrary-genus problem completely—and explicitly—by discovering an elementary universal algebraic identity governing every Diophantine $5$-tuple over every field of characteristic different from $2$.

### 1.1. The Master Five-Tuple Hamiltonian Identity and Explicit Inversion

Let $a_0, a_1, a_2, a_3, a_4$ be five pairwise distinct elements of any field $K$ with $\operatorname{char} K \ne 2$, together with $r_{ij} \in K$ ($0 \le i < j \le 4$) satisfying $1 + a_i a_j = r_{ij}^2$. For each of the five $4$-subsets $Q_m := \{0, 1, 2, 3, 4\} \setminus \{m\}$ written in increasing order $i < j < k < \ell$, define the three four-cycle differences
$$
X_m := r_{ij} r_{kl} - r_{ik} r_{jl}, \qquad Y_m := r_{ik} r_{jl} - r_{il} r_{jk}, \qquad Z_m := r_{il} r_{jk} - r_{ij} r_{kl},
$$
which satisfy $X_m + Y_m + Z_m = 0$. Write $\mathbf{X} := (X_0, \dots, X_4, Z_0, \dots, Z_4) \in K^{10}$, and define the six anchored difference products $M_{pq} := (a_p - a_0)(a_q - a_0)$ ($1 \le p < q \le 4$).

**Theorem 1 (Master Five-Tuple Hamiltonian Identity and Explicit Inversion).** *Let $K$ be any field with $\operatorname{char} K \ne 2$, and let $(a_0, \dots, a_4; r_{ij})$ satisfy $1 + a_i a_j = r_{ij}^2$ with $a_0, \dots, a_4$ pairwise distinct.*
1. *(Linear System and Hamiltonian Square Identity):* *The vector $\mathbf{M} = (M_{12}, M_{13}, M_{14}, M_{23}, M_{24}, M_{34})^T$ satisfies the $5 \times 6$ linear system $A(\mathbf{X})\,\mathbf{M} = \mathbf{b}(\mathbf{X})$ whose entries are linear in $(X_m, Z_m)$ and whose right-hand side has entries $b_m = X_m Y_m Z_m$. The constant vector $(1, 1, 1, 1, 1, 1)^T$ lies in $\ker A(\mathbf{X})$, and all six $5 \times 5$ minors of $A(\mathbf{X})$ equal $\pm \Delta_5(\mathbf{X})$, where $\Delta_5(\mathbf{X}) \in \mathbb{Z}[X_0, \dots, Z_4]$ is a $16$-monomial multilinear homogeneous quintic ($\ell_1$-norm $16$) satisfying the exact identity in the free polynomial ring $\mathbb{Z}[r_{01}, \dots, r_{34}]$:*
   $$
   \Delta_5(\mathbf{X}) \;=\; W(r)^2, \qquad W(r) \;=\; \sum_{C \in \mathcal{H}_5} \operatorname{sgn}(C) \prod_{e \in C} r_e,
   $$
   *where $\mathcal{H}_5$ denotes the $12$ Hamiltonian $5$-cycles of the complete graph $K_5$ (explicitly given in Section 2).*
2. *(Exact $32$-Fold Sign-Orbit Norm Identity and Everywhere Nonvanishing):* *Modulo the $10$ relations $r_{ij}^2 = 1 + a_i a_j$, the product of $W(\epsilon \cdot r)$ over the $32$ cosets of sign changes $\epsilon \in (\mathbb{Z}/2\mathbb{Z})^5$ modulo vertex flips and global negation satisfies identically in $\mathbb{Z}[a_0, \dots, a_4]$:*
   $$
   \prod_{\epsilon \in (\mathbb{Z}/2\mathbb{Z})^5} W(\epsilon \cdot r) \;=\; 2^{16} \prod_{0 \le i < j \le 4} (a_j - a_i)^8.
   $$
   *Consequently, $\Delta_5(\mathbf{X}) = W(r)^2 \ne 0$ unconditionally for every $5$-tuple of pairwise distinct elements over every field of characteristic $\ne 2$ (even if a zero-pair $r_{ij} = 0$ is present).*
3. *(Explicit $\tau$-Free Closed-Form Inversion):* *Every cross-difference $D_{ij, kl} := (a_i - a_j)(a_k - a_\ell)$ (for each of the $15$ disjoint edge pairs of $K_5$) is invariant under $\mathbf{M} \mapsto \mathbf{M} + \tau(1, 1, 1, 1, 1, 1)^T$ and satisfies $D_{ij, kl} = L_{ij, kl}(\mathbf{X}) / \Delta_5(\mathbf{X})$ for an explicit homogeneous degree-$7$ polynomial $L_{ij, kl} \in \mathbb{Z}[X_0, \dots, Z_4]$ ($\ell_1$-norm $\le 96$). Moreover, $(a_0 - a_1)^2$ is given by the $5$-matching ratio*
   $$
   (a_0 - a_1)^2 \;=\; \frac{L_{01, 23}\, L_{01, 24}\, L_{03, 14}}{\Delta_5\, L_{03, 24}\, L_{14, 23}}
   $$
   *(degrees $21$ and $19$); when all $r_{ij} \ne 0$, $r_{01}^2 = 1 + a_0 a_1$ is given by the analogous degree-$(23, 22)$ $5$-matching ratio of $2 r_{ij} r_{kl} = P_{ij, kl}(\mathbf{X})/(\Delta_5(\mathbf{X}) U_{ij, kl})$ ($\ell_1$-norm $\le 64$), and $a_0$ satisfies the explicit monic quadratic $a_0^2 + (a_1 - a_0) a_0 + (1 - r_{01}^2) = 0$ (and unconditionally, even with zero-pairs, an explicit monic quartic over $d_1, d_2, d_3, r_{01} r_{23}$).*

### 1.2. Explicit Five-Tuple Height Inequality and Multi-Place Gap Principle Over Number Fields

Theorem 1 immediately yields completely explicit, universal height bounds in terms of the joint four-cycle height $E(\mathbf{X})$—with zero additive constant over function fields and an absolute constant $< 25$ independent of field degree over number fields!

For a smooth projective curve $C / \overline{k}$ ($\operatorname{char} k \ne 2$), let $h(f) := \sum_{P \in C} \max(0, -v_P(f))$ be the degree height on $\overline{k}(C)$, and set
$$
E(\mathbf{X}) \;:=\; \sum_{P \in C} \max_{0 \le m \le 4} \max\bigl(0,\, -v_P(X_m),\, -v_P(Z_m)\bigr).
$$
For a number field $K$, let $w_v(x) := \frac{n_v}{[K:\mathbb{Q}]} \log^+ |x|_v$ denote the normalized local Weil height at $v \in M_K$ (with standard normalized absolute values satisfying $|p|_v = p^{-1}$ for $v \mid p$ and $\sum_{v \mid p} n_v = \sum_{v \mid \infty} n_v = [K:\mathbb{Q}]$), so $h_K(x) = \sum_{v \in M_K} w_v(x)$, and set
$$
E_K(\mathbf{X}) \;:=\; \sum_{v \in M_K} \max_{0 \le m \le 4} \max\bigl(w_v(X_m),\, w_v(Z_m)\bigr).
$$

**Theorem 2 (Universal Explicit Five-Tuple Height Inequality).** *Let $(a_0, \dots, a_4; r_{ij})$ satisfy $1 + a_i a_j = r_{ij}^2$ with $a_0, \dots, a_4$ pairwise distinct.*
1. *(Function fields, $\operatorname{char} k \ne 2$):* *Over $\overline{k}(C)$,*
   $$
   \max_{0 \le i \le 4} h(a_i) \;\le\; \frac{85}{2}\, E(\mathbf{X}) \quad (\text{if all } r_{ij} \ne 0), \qquad \max_{0 \le i \le 4} h(a_i) \;\le\; \frac{133}{2}\, E(\mathbf{X}) \quad (\text{unconditionally}).
   $$
2. *(Number fields, independent of $[K : \mathbb{Q}]$):* *Over every number field $K$, if all $r_{ij} \ne 0$, then*
   $$
   \max_{0 \le i \le 4} h_K(a_i) \;\le\; \frac{85}{2}\, E_K(\mathbf{X}) \;+\; 25.
   $$

Applying Theorem 2(2) to a tight multi-place height shell in a number-field $S$-integer ring $\mathcal{O}_{K, S}$ produces an unconditional arithmetic gap principle valid for arbitrary $K$ and arbitrary finite $S \supset M_K^\infty$ (including $2 \in S$ and complex places), generalizing single-place archimedean gap principles to arbitrarily many places simultaneously:

**Theorem 3 (Unconditional Multi-Place Gap Principle in $\mathcal{O}_{K, S}$).** *Let $K$ be any number field, let $S \subset M_K$ be any finite set of places containing all archimedean places $M_K^\infty$, and let $\{a_1, \dots, a_m\} \subset \mathcal{O}_{K, S} \setminus \{0\}$ be a Diophantine $m$-tuple. Set $\delta := \frac{1}{220}$. Let $S_{\mathrm{big}} \subset S$ be a nonempty subset of cardinality $k = |S_{\mathrm{big}}|$, let $L_v \ge 2$ for every $v \in S_{\mathrm{big}}$ with $H_{\mathrm{big}} := \sum_{v \in S_{\mathrm{big}}} L_v \ge 3860$, and let $\mathcal{B} \subset \{a_1, \dots, a_m\}$ consist of all elements satisfying*
$$
(1 - \delta) L_v \;\le\; w_v(a_i) \;\le\; (1 + \delta) L_v \quad (\forall\, v \in S_{\mathrm{big}}) \qquad \text{and} \qquad \sum_{v \in S \setminus S_{\mathrm{big}}} w_v(a_i) \;\le\; \frac{2}{5}\,\delta H_{\mathrm{big}}.
$$
*Then $|\mathcal{B}| < R_{2^{k-1}}(5, \dots, 5)$, where $R_c(5, \dots, 5)$ is the $c$-color diagonal Ramsey number ($R_1(5) = 5$, $R_2(5, 5) \le 48$, and $R_c(5, \dots, 5) \le (4c)!/(24^c)$ for all $c \ge 2$).*

### 1.3. Unconditional Linear Height Ceiling and Explicit Arbitrary-Degree Bound $m \le M(g, s)$ in $\mathcal{O}_{C, S}$

To convert the multi-place gap principle into a complete uniform bound on $m$ over function fields of characteristic $0$, we pair Theorem 2(1) with a sharp unconditional linear height ceiling obtained via exact Euler-characteristic cancellation on a biquadratic cover:

**Theorem 4 (Unconditional Linear Height Ceiling in $\mathcal{O}_{C, S}$).** *Let $C / \overline{k}$ be a smooth projective curve of genus $g \ge 0$ ($\operatorname{char} k = 0$), let $S \subset C(\overline{k})$ be finite and nonempty of size $s = |S| \ge 1$, and let $a_1, a_2, a_3 \in \mathcal{O}_{C, S} \setminus \{0\}$ be pairwise distinct with $a_1, a_2, a_3$ non-constant. Then every $x \in \mathcal{O}_{C, S} \setminus \{0\}$ such that $1 + a_i x$ is a square in $\overline{k}(C)$ for $i = 1, 2, 3$ satisfies*
$$
h(x) \;\le\; 15 h(a_1) + 14 h(a_2) + 14 h(a_3) + 4(2g + s) \;\le\; \bigl(43 + 4(2g + s)\bigr) \max_{1 \le i \le 3} h(a_i).
$$

Combining Theorems 2(1) and 4 with a multiplicative tight-box covering and multicolor Ramsey coloring yields our headline theorem:

**Theorem 5 (Explicit Arbitrary-Degree Bound $m \le M(g, s)$ in Every $\mathcal{O}_{C, S}$ and Sharpness at $(0, 2)$).**
1. *Let $k$ be any field of characteristic $0$, $C / \overline{k}$ any smooth projective curve of genus $g \ge 0$, and $S \subset C(\overline{k})$ any finite nonempty set of cardinality $s = |S| \ge 1$. For every nonzero constant $n \in \overline{k}^\times$, every Diophantine $D(n)$-$m$-tuple $\{a_1, \dots, a_m\} \subset \mathcal{O}_{C, S} \setminus \{0\}$ containing at least one non-constant element (of arbitrary degrees, with zero regularity assumptions) satisfies $m \le M(g, s)$, where with $K_{g, s} := 43 + 4(2g + s)$ and $N_1(g, s) := \left\lceil \frac{\log(860 s K_{g, s})}{\log(216/214)} \right\rceil$,*
   $$
   M(g, s) \;:=\; 2g + 5 \;+\; \sum_{k=1}^{s} \binom{s}{k}\, N_1(g, s)^k\, \bigl(R_{2^{k-1}}(5, \dots, 5) - 1\bigr).
   $$
   *In particular, for Laurent polynomials $\mathbb{C}[t, t^{-1}]$ ($g = 0, s = 2$), $M(0, 2) \le 70{,}424{,}069$ (using $R_2(5, 5) \le 48$ [8], or $103{,}383{,}941$ using the elementary bound $R_2(5, 5) \le 70$ [9]); for coordinate rings of affine elliptic curves ($g = 1, s = 1$), $M(1, 1) \le 4{,}639$.*
2. *(Strict Separation Above the Polynomial Bound at $s = 2$):* *Over $\mathbb{Q}(s)[t, t^{-1}] \subset \mathbb{C}[t, t^{-1}]$, the explicit one-parameter Laurent family $\mathcal{L}_5(s, t)$ of Section 5.3 is a Diophantine quintuple with $R_5(\mathcal{L}_5) \ne 0$, proving $M(0, 2) \ge 5$ and showing that two poles genuinely break the real/integral polynomial ceiling $m \le 4$.*

Passing to the quadratic cover $C_n / C$ defined by $\sqrt{n}$ turns any non-constant $D(n)$-tuple into a $D(1)$-tuple in $\mathcal{O}_{C_n, S_n}$, settling the arbitrary-degree polynomial $D(n)$ uniform boundedness problem as a direct corollary:

**Corollary 6 (Explicit Arbitrary-Degree $D(n)$ Bound in $\overline{k}[t]$ and $\mathcal{O}_{C, S}$).** *Let $C / \overline{k}$ ($\operatorname{char} k = 0$) have genus $g \ge 0$, let $S \subset C(\overline{k})$ have size $s \ge 1$, and let $n \in \mathcal{O}_{C, S} \setminus \{0\}$ have height $h(n) \ge 0$. Every $D(n)$-$m$-tuple $\{a_1, \dots, a_m\} \subset \mathcal{O}_{C, S} \setminus \{0\}$ not contained in $\overline{k}^\times \cdot \sqrt{n}$ (which holds automatically whenever $n$ is not a square in $\mathcal{O}_{C, S}$) satisfies*
$$
m \;\le\; M\!\left(2g + \left\lfloor \frac{s + h(n)}{2} \right\rfloor,\; 2s + h(n)\right).
$$
*In particular, for every nonzero polynomial $n(t) \in \overline{k}[t]$ of arbitrary degree $d = \deg n \ge 1$ ($g = 0, s = 1$), every polynomial $D(n)$-$m$-tuple (not contained in $\overline{k}^\times \cdot \sqrt{n}$) satisfies the explicit bound*
$$
m \;\le\; M\!\left(\left\lfloor \frac{d - 1}{2} \right\rfloor,\; d + 2\right),
$$
*depending solely on $d = \deg n$ and completely independent of the coefficients of $n$ (generalizing [5, 6, 7] to all $d \ge 3$).*

All symbolic polynomial identities, $\ell_1$-norm bounds, exact integer inequalities, rational $5$-tuple inversion replays, and the $\mathcal{L}_5(s, t)$ Laurent quintuple certificate are independently verified by the pure Python 3 standard-library suite in `supplement.zip` (zero floats, zero `ast.Div`, zero `ast.Assert`, `-O`-safe, replaying in under $2$ seconds).

---

## 2. The Master Five-Tuple Hamiltonian Identity (Proof of Theorem 1)

### 2.1. The $5 \times 6$ four-cycle linear system and constant kernel

On any quadruple $Q = \{i < j < k < \ell\} \subset \{0, 1, 2, 3, 4\}$ with $1 + a_u a_v = r_{uv}^2$, expanding the three differences of squares yields
$$
\begin{aligned}
X_Q (r_{ij} r_{kl} + r_{ik} r_{jl}) &= (1 + a_i a_j)(1 + a_k a_\ell) - (1 + a_i a_k)(1 + a_j a_\ell) = (a_i - a_\ell)(a_j - a_k), \\
Y_Q (r_{ik} r_{jl} + r_{il} r_{jk}) &= (1 + a_i a_k)(1 + a_j a_\ell) - (1 + a_i a_\ell)(1 + a_j a_k) = (a_i - a_j)(a_k - a_\ell), \\
Z_Q (r_{il} r_{jk} + r_{ij} r_{kl}) &= (1 + a_i a_\ell)(1 + a_j a_k) - (1 + a_i a_j)(1 + a_k a_\ell) = (a_i - a_k)(a_\ell - a_j).
\end{aligned}
$$
Notice that because $a_0, \dots, a_4$ are pairwise distinct, the right-hand sides are all nonzero, so **$X_Q, Y_Q, Z_Q \ne 0$ automatically** for all five quadruples $Q$. Multiplying the first identity by $Z_Q$, subtracting $X_Q$ times the third identity, and using $r_{ik} r_{jl} - r_{il} r_{jk} = Y_Q$ yields the polynomial identity
$$
Z_Q (a_i - a_\ell)(a_j - a_k) \;-\; X_Q (a_i - a_k)(a_\ell - a_j) \;=\; X_Q Y_Q Z_Q.
$$

Write $d_p := a_p - a_0$ ($p = 1, 2, 3, 4$; $d_0 := 0$) and $M_{pq} := d_p d_q$ ($1 \le p < q \le 4$). Every cross-difference product $(a_u - a_v)(a_w - a_z)$ with $\{u, v, w, z\}$ distinct is a pure $\mathbb{Z}$-linear combination of the six variables $\mathbf{M} = (M_{12}, M_{13}, M_{14}, M_{23}, M_{24}, M_{34})^T$ whose coefficients sum to $0$:
- If $u = 0$: $(a_0 - a_v)(a_w - a_z) = -d_v(d_w - d_z) = M_{vz} - M_{vw}$ (coefficient sum $1 - 1 = 0$).
- If $0 \notin \{u, v, w, z\}$: $(a_u - a_v)(a_w - a_z) = M_{uw} - M_{uz} - M_{vw} + M_{vz}$ (coefficient sum $1 - 1 - 1 + 1 = 0$).

Ordering the five quadruples as $Q_4 = (0,1,2,3)$, $Q_3 = (0,1,2,4)$, $Q_2 = (0,1,3,4)$, $Q_1 = (0,2,3,4)$, $Q_0 = (1,2,3,4)$ gives the $5 \times 6$ linear system $A(\mathbf{X})\,\mathbf{M} = \mathbf{b}(\mathbf{X})$ with
$$
A(\mathbf{X}) \;=\;
\begin{pmatrix}
-X_4 & -Z_4 & 0 & X_4 + Z_4 & 0 & 0 \\
-X_3 & 0 & -Z_3 & 0 & X_3 + Z_3 & 0 \\
0 & -X_2 & -Z_2 & 0 & 0 & X_2 + Z_2 \\
0 & 0 & 0 & -X_1 & -Z_1 & X_1 + Z_1 \\
X_0 + Z_0 & -Z_0 & -X_0 & -X_0 & -Z_0 & X_0 + Z_0
\end{pmatrix},
\qquad
\mathbf{b}(\mathbf{X}) \;=\;
\begin{pmatrix}
X_4 Y_4 Z_4 \\ X_3 Y_3 Z_3 \\ X_2 Y_2 Z_2 \\ X_1 Y_1 Z_1 \\ X_0 Y_0 Z_0
\end{pmatrix}.
$$
Every row sum of $A(\mathbf{X})$ vanishes identically, so $\mathbf{1} := (1, 1, 1, 1, 1, 1)^T \in \ker A(\mathbf{X})$. Consequently, all six $5 \times 5$ minors of $A(\mathbf{X})$ are equal up to alternating sign: dropping column $6$ ($M_{34}$) with the displayed row and column order defines $\Delta_5(\mathbf{X}) := -\det A_{:, 1..5}(\mathbf{X})$, a $16$-monomial multilinear homogeneous quintic in $(X_0, \dots, Z_4)$ with all coefficients $\pm 1$ ($\ell_1$-norm $16$, certified in `Cert 1`).

### 2.2. Factorization as the square of the $12$ Hamiltonian $5$-cycles

Substituting $X_m = r_{ij} r_{kl} - r_{ik} r_{jl}$ and $Z_m = r_{il} r_{jk} - r_{ij} r_{kl}$ directly in the free polynomial ring $\mathbb{Z}[r_{01}, \dots, r_{34}]$ (without using $r_{ij}^2 = 1 + a_i a_j$) yields the exact $73$-monomial square identity (`Cert 1`):
$$
\Delta_5(\mathbf{X}) \;=\; W(r)^2,
$$
where $W(r)$ is the $12$-term signed sum over the $4!/2 = 12$ Hamiltonian $5$-cycles of $K_5$:
$$
\begin{aligned}
W(r) \;=\;& r_{01} r_{02} r_{13} r_{24} r_{34} - r_{01} r_{02} r_{14} r_{23} r_{34} - r_{01} r_{03} r_{12} r_{24} r_{34} + r_{01} r_{03} r_{14} r_{23} r_{24} \\
&+ r_{01} r_{04} r_{12} r_{23} r_{34} - r_{01} r_{04} r_{13} r_{23} r_{24} + r_{02} r_{03} r_{12} r_{14} r_{34} - r_{02} r_{03} r_{13} r_{14} r_{24} \\
&- r_{02} r_{04} r_{12} r_{13} r_{34} + r_{02} r_{04} r_{13} r_{14} r_{23} + r_{03} r_{04} r_{12} r_{13} r_{24} - r_{03} r_{04} r_{12} r_{14} r_{23}.
\end{aligned}
$$
Equivalently, factoring out the three four-cycle differences of $Q_0 = \{1, 2, 3, 4\}$ exhibits the clean decomposition
$$
W(r) \;=\; (r_{01} r_{02} r_{34} + r_{03} r_{04} r_{12}) Y_0 \;+\; (r_{01} r_{03} r_{24} + r_{02} r_{04} r_{13}) Z_0 \;+\; (r_{01} r_{04} r_{23} + r_{02} r_{03} r_{14}) X_0.
$$
For every permutation $\sigma \in S_5$, permuting edge indices sends $W(r)$ to $\pm W(r)$ (hence fixes $W(r)^2$, certified across all $120$ elements of $S_5$ in `Cert 1`).

### 2.3. Proof of the $32$-fold norm identity $\prod_{\epsilon} W(\epsilon \cdot r) = 2^{16} \prod_{i < j} (a_j - a_i)^8$

Work over the generic function field $K_0 = \mathbb{Q}(a_0, \dots, a_4)$ and its multiquadratic Kummer extension $L = K_0(\{r_{ij}\}_{0 \le i < j \le 4})$ defined by $r_{ij}^2 = 1 + a_i a_j$, with Galois group $G = \operatorname{Gal}(L / K_0) \cong (\mathbb{Z}/2\mathbb{Z})^{10}$ acting by independent edge sign flips $r_{ij} \mapsto \epsilon_{ij} r_{ij}$.

1. **Stabilizer subgroup of index $32$:** Flipping all $4$ edges incident to any vertex $v$ multiplies every Hamiltonian $5$-cycle by $(-1)^2 = +1$, fixing $W(r)$ identically; the $5$ vertex flips generate a subgroup $V \subset G$ of order $2^4 = 16$ (their product is trivial). Flipping all $10$ edges simultaneously multiplies every $5$-cycle by $(-1)^5 = -1$, sending $W(r) \mapsto -W(r)$ and fixing $W(r)^2$. Let $H := \langle V, (-1, \dots, -1) \rangle \subset G$; then $|H| = 32$ and $|G / H| = 2^{10}/32 = 32$. Choosing $32$ coset representatives $\epsilon \in (\mathbb{Z}/2\mathbb{Z})^5$ (for instance, fixing the $4$ spanning-tree edges $(0,1),(0,2),(0,3),(0,4)$ and edge $(3,4)$, while varying the signs of the $5$ remaining edges $(1,2),(1,3),(1,4),(2,3),(2,4)$ arbitrarily), the product
   $$
   P(a_0, \dots, a_4) \;:=\; \prod_{\epsilon \in (\mathbb{Z}/2\mathbb{Z})^5} W(\epsilon \cdot r)
   $$
   is invariant under all of $G$ (each element of $H$ acts on $W(\epsilon \cdot r)$ by $\pm 1$, multiplying the $32$-fold product by $(\pm 1)^{32} = +1$) and integral over $\mathbb{Z}[a_0, \dots, a_4]$; hence $P \in \mathbb{Z}[a_0, \dots, a_4]$.

2. **Exact partial-degree bound $\deg_{a_k}(P) \le 32$:** Fix generic $a_j$ ($j \ne k$) and let $|a_k| \to \infty$ in $\mathbb{C}$. Every Hamiltonian $5$-cycle contains exactly two edges incident to vertex $k$, say $r_{ku}$ and $r_{kv}$, and three edges disjoint from $k$. Since $r_{ku} = \sqrt{1 + a_k a_u} = O(|a_k|^{1/2})$, each of the $12$ monomials of $W(\epsilon \cdot r)$ satisfies $O(|a_k|^{1/2} \cdot |a_k|^{1/2}) = O(|a_k|)$. Therefore $|P(a_0, \dots, a_4)| = O(|a_k|^{32})$ as $|a_k| \to \infty$, forcing $\deg_{a_k}(P) \le 32$ for every $k \in \{0, 1, 2, 3, 4\}$.

3. **Exact divisibility by $(a_j - a_i)^8$ for all $10$ pairs:** Consider the discrete valuation ring $R = \mathbb{C}[a_0, \dots, a_4]_{(a_0 - a_1)}$ localized at the prime $\mathfrak{p} = (a_0 - a_1)$, and let $\mathcal{O}$ be the integral closure of $R$ in $L \otimes_{\mathbb{Q}} \mathbb{C}$. None of the discriminants $4(1 + a_u a_v)$ vanish modulo $\mathfrak{p}$ (since $1 + a_0^2 \ne 0$ and $1 + a_0 a_k \ne 0$ in $\mathbb{C}(a_0, a_2, a_3, a_4)$), so $\mathfrak{p}$ is unramified in $\mathcal{O}$. Choose any prime $\mathfrak{P} \subset \mathcal{O}$ lying over $\mathfrak{p}$; then $v_{\mathfrak{P}}(a_0 - a_1) = 1$. In the residue field $\mathcal{O}/\mathfrak{P}$, $\overline{a_0} = \overline{a_1}$ implies $\overline{r_{0k}}^2 = \overline{r_{1k}}^2$, so $\overline{r_{0k}} = \eta_k \overline{r_{1k}}$ for signs $\eta_2, \eta_3, \eta_4 \in \{\pm 1\}$. The group homomorphism $\varphi : G/H \to \{\pm 1\}^2$ defined by $\varphi(\epsilon) = (\epsilon_{02}\epsilon_{12}\epsilon_{03}\epsilon_{13},\, \epsilon_{02}\epsilon_{12}\epsilon_{04}\epsilon_{14})$ is well-defined on $G/H$ (every vertex flip and the global flip multiply each $4$-edge product by $+1$) and surjective (`Cert 1`). Thus for exactly $32 / 4 = 8$ cosets $\epsilon \in G/H$, the three residue ratios $\overline{(\epsilon \cdot r)_{0k}} / \overline{(\epsilon \cdot r)_{1k}}$ ($k = 2, 3, 4$) share a common sign $\eta \in \{\pm 1\}$. Direct substitution of $r_{0k} = \eta r_{1k}$ ($k = 2, 3, 4$) into $W(r)$ cancels all $12$ monomials in six pairs identically (`Cert 1`), whence $v_{\mathfrak{P}}(W(\epsilon \cdot r)) \ge 1$ for all $8$ such cosets and $v_{\mathfrak{P}}(W(\epsilon \cdot r)) \ge 0$ for the remaining $24$. Therefore
   $$
   v_{\mathfrak{p}}(P) \;=\; v_{\mathfrak{P}}(P) \;=\; \sum_{\epsilon \in G/H} v_{\mathfrak{P}}\bigl(W(\epsilon \cdot r)\bigr) \;\ge\; 8,
   $$
   so $(a_0 - a_1)^8 \mid P$ in $\mathbb{Z}[a_0, \dots, a_4]$. By $S_5$-symmetry of $W(r)^2$, $(a_j - a_i)^8 \mid P$ for all $10$ pairs $0 \le i < j \le 4$. Since the $10$ linear forms $a_j - a_i$ are pairwise non-associate irreducibles in the UFD $\mathbb{Z}[a_0, \dots, a_4]$, their product $\prod_{i < j}(a_j - a_i)^8$ divides $P$.

4. **Exact degree match and pinning $C = 2^{16}$:** Each $a_k$ participates in $4$ pairs, so $\deg_{a_k}\!\bigl(\prod_{i < j}(a_j - a_i)^8\bigr) = 4 \cdot 8 = 32 \ge \deg_{a_k}(P)$ for all $k$. Hence $P(a_0, \dots, a_4) = C \prod_{0 \le i < j \le 4} (a_j - a_i)^8$ for a constant $C \in \mathbb{Z}$. Evaluating both sides in exact rational arithmetic at any rational Diophantine quintuple—certified in `Cert 1` on three independent tuples, including $\{1, 3, 8, 120, \frac{777480}{8288641}\}$—pins $C = 2^{16} = 65{,}536$.

In particular, over any field $K$ with $\operatorname{char} K \ne 2$, whenever $a_0, \dots, a_4 \in K$ are pairwise distinct, $2^{16} \prod_{i < j} (a_j - a_i)^8 \ne 0$, forcing $W(r) \ne 0$ and $\Delta_5(\mathbf{X}) = W(r)^2 \ne 0$ unconditionally!

### 2.4. Explicit $\tau$-free inversion formulas

Because $\Delta_5(\mathbf{X}) \ne 0$, the submatrix $A_{:, 1..5}(\mathbf{X})$ is invertible and the full solution space of $A(\mathbf{X})\,\mathbf{M} = \mathbf{b}(\mathbf{X})$ is $\mathbf{M} = \mathbf{M}^0 + \tau \mathbf{1}$, where $M_{pq}^0 = N_{pq}(\mathbf{X}) / \Delta_5(\mathbf{X})$ for $(p, q) \ne (3, 4)$ ($M_{34}^0 = 0$) and each $N_{pq}(\mathbf{X})$ is minus the $5 \times 5$ Cramer determinant replacing column $(p, q)$ of $A_{:, 1..5}$ by $\mathbf{b}(\mathbf{X})$ (matching the sign of $\Delta_5 = -\det A_{:, 1..5}$). Because four columns of $N_{pq}$ have degree $1$ and column $\mathbf{b}$ has degree $3$ in $(X_m, Z_m)$, every $N_{pq}(\mathbf{X})$ is homogeneous of total degree $7$.

For each of the $15$ disjoint edge pairs $\{(i, j), (k, \ell)\}$ of $K_5$, the cross-difference $D_{ij, kl} = (a_i - a_j)(a_k - a_\ell) = \sum c_{pq} M_{pq}$ has $\sum c_{pq} = 0$, so the $\tau \mathbf{1}$ ambiguity cancels identically:
$$
D_{ij, kl} \;=\; \frac{L_{ij, kl}(\mathbf{X})}{\Delta_5(\mathbf{X})}, \qquad L_{ij, kl}(\mathbf{X}) := \sum c_{pq} N_{pq}(\mathbf{X}) \in \mathbb{Z}[X_0, \dots, Z_4],
$$
where every $L_{ij, kl}$ is homogeneous of exact total degree $7$ and has $\ell_1$-norm at most $96$ (`Cert 2`). The five-matching cancellation
$$
(a_0 - a_1)^2 \;=\; \frac{D_{01, 23}\, D_{01, 24}\, D_{03, 14}}{D_{03, 24}\, D_{14, 23}} \;=\; \frac{L_{01, 23}\, L_{01, 24}\, L_{03, 14}}{\Delta_5\, L_{03, 24}\, L_{14, 23}}
$$
cancels two powers of $\Delta_5$ and expresses $d_1^2 = (a_1 - a_0)^2$ as a ratio of homogeneous polynomials of degrees $21$ and $19$ (with the five $L$-factors having exact $\ell_1$-norms $72, 72, 48, 44, 44$, certified in `Cert 2`).

Similarly, on each quadruple $Q_m = \{i < j < k < \ell\}$, adding $X_m$ (or $Z_m$) to $D/X_m$ (or $D/Z_m$) yields
$$
2 r_{ij} r_{kl} = \frac{L_{il, jk} + \Delta_5 X_m^2}{\Delta_5 X_m}, \qquad 2 r_{ik} r_{jl} = \frac{L_{il, jk} - \Delta_5 X_m^2}{\Delta_5 X_m}, \qquad 2 r_{il} r_{jk} = \frac{L_{ik, lj} + \Delta_5 Z_m^2}{\Delta_5 Z_m}.
$$
Writing $2 r_{e_1} r_{e_2} = P_{e_1, e_2}(\mathbf{X}) / (\Delta_5(\mathbf{X}) U_{e_1, e_2})$ with $U_{e_1, e_2} \in \{X_m, Z_m\}$, every $P_{e_1, e_2}$ is homogeneous of exact total degree $7$! Applying the identical $5$-matching ratio when all $r_{uv} \ne 0$ cancels two powers of $2\Delta_5$ and yields
$$
r_{01}^2 \;=\; \frac{(r_{01} r_{23})(r_{01} r_{24})(r_{03} r_{14})}{(r_{03} r_{24})(r_{14} r_{23})} \;=\; \frac{P_{01, 23}\, P_{01, 24}\, P_{03, 14}\, U_{03, 24}\, U_{14, 23}}{2\,\Delta_5\, P_{03, 24}\, P_{14, 23}\, U_{01, 23}\, U_{01, 24}\, U_{03, 14}},
$$
a ratio of homogeneous polynomials of degrees $23$ and $22$ whose five $P$-factors have exact $\ell_1$-norms $44, 44, 64, 60, 60$ (`Cert 2`). Finally, $1 + a_0(a_0 + d_1) = 1 + a_0 a_1 = r_{01}^2$ gives the monic quadratic
$$
a_0^2 + d_1 a_0 + (1 - r_{01}^2) \;=\; 0,
$$
while without assuming $r_{uv} \ne 0$, $(1 + a_0(a_0 + d_1))(1 + (a_0 + d_2)(a_0 + d_3)) = (r_{01} r_{23})^2$ gives an explicit monic quartic for $a_0$ over $(d_1, d_2, d_3, r_{01} r_{23})$! This completes the proof of Theorem 1. $\square$

---

## 3. Universal Explicit Five-Tuple Height Inequality (Proof of Theorem 2)

For any nonzero ratio $f / g$ in a function field $\overline{k}(C)$ or number field $K$, the product formula gives $h(f / g) \le h(f) + h(g)$. Moreover, for any homogeneous polynomial $F \in \mathbb{Z}[X_0, \dots, Z_4]$ of total degree $D$ and $\ell_1$-norm $\|F\|_1$:
- Over $\overline{k}(C)$: at every place $P$, $-v_P(F(\mathbf{X})) \le D \max_m \max(0, -v_P(X_m), -v_P(Z_m))$, so $h(F(\mathbf{X})) \le D \cdot E(\mathbf{X})$ with zero additive constant.
- Over a number field $K$: at every finite place $v$, $w_v(F(\mathbf{X})) \le D \cdot e_v(\mathbf{X})$ (where $e_v(\mathbf{X}) := \max_m \max(w_v(X_m), w_v(Z_m))$), while at every archimedean place $v \mid \infty$, $w_v(F(\mathbf{X})) \le \frac{n_v}{[K:\mathbb{Q}]} \log \|F\|_1 + D \cdot e_v(\mathbf{X})$. Since $\sum_{v \mid \infty} \frac{n_v}{[K:\mathbb{Q}]} = 1$, summing over all $v \in M_K$ gives $h_K(F(\mathbf{X})) \le D \cdot E_K(\mathbf{X}) + \log \|F\|_1$, completely independent of $[K : \mathbb{Q}]$.

### 3.1. Function-field bound (Theorem 2(1))

Applying these rules to the $5$-matching formulas of Theorem 1(3) (by $S_5$-symmetry, bounding $a_0$ bounds every $a_i$):
- $d_1^2$ has numerator degree $21$ and denominator degree $19$, so $2 h(d_1) = h(d_1^2) \le (21 + 19) E(\mathbf{X}) = 40 E(\mathbf{X})$, giving $h(d_1) \le 20 E(\mathbf{X})$ (and identically $h(d_2), h(d_3) \le 20 E(\mathbf{X})$).
- When all $r_{ij} \ne 0$, $r_{01}^2$ has numerator degree $23$ and denominator degree $22$, so $h(r_{01}^2) \le (23 + 22) E(\mathbf{X}) = 45 E(\mathbf{X})$. From the monic quadratic $a_0^2 + d_1 a_0 + (1 - r_{01}^2) = 0$, the ultrametric triangle inequality at every place $P \in C$ forces
  $$
  \max(0, -v_P(a_0)) \;\le\; \max\!\left(\max(0, -v_P(d_1)),\; \frac{1}{2}\max(0, -v_P(r_{01}^2))\right) \;\le\; \max(0, -v_P(d_1)) + \frac{1}{2}\max(0, -v_P(r_{01}^2)),
  $$
  because otherwise $-v_P(a_0^2)$ would strictly exceed $-v_P(d_1 a_0)$ and $-v_P(1 - r_{01}^2)$. Summing over all $P \in C$ yields
  $$
  h(a_0) \;\le\; h(d_1) + \frac{1}{2} h(r_{01}^2) \;\le\; \left(20 + \frac{45}{2}\right) E(\mathbf{X}) \;=\; \frac{85}{2}\, E(\mathbf{X}).
  $$
- Unconditionally (even if some $r_{ij} = 0$), $r_{01} r_{23} = P_{01, 23}/(2 \Delta_5 X_4)$ has numerator degree $7$ and denominator degree $6$, so $h(r_{01} r_{23}) \le 13 E(\mathbf{X})$. Applying the ultrametric triangle inequality to the monic quartic $a_0^4 + c_3 a_0^3 + c_2 a_0^2 + c_1 a_0 + c_0 = 0$ (where $c_3 = d_1 + d_2 + d_3$, $c_2 = 2 + d_1 d_2 + d_1 d_3 + d_2 d_3$, $c_1 = d_1 + d_2 + d_3 + d_1 d_2 d_3$, $c_0 = 1 + d_2 d_3 - (r_{01} r_{23})^2$) forces $\max(0, -v_P(a_0)) \le \max_{p \le 3}\max(0, -v_P(d_p)) + \frac{1}{2}\max(0, -v_P(r_{01} r_{23}))$ at every $P$, whence $h(a_0) \le 3(20 E) + \frac{13}{2} E = \frac{133}{2} E(\mathbf{X})$.

### 3.2. Number-field bound (Theorem 2(2))

Over any number field $K$, keeping track of the $\ell_1$-norms gives:
- $h_K(d_1) \le 20 E_K(\mathbf{X}) + \frac{1}{2}\log(16 \cdot 72 \cdot 72 \cdot 48 \cdot 44 \cdot 44)$;
- $h_K(r_{01}^2) \le 45 E_K(\mathbf{X}) + \log(32 \cdot 44 \cdot 44 \cdot 64 \cdot 60 \cdot 60)$.
For the monic quadratic $a_0^2 + d_1 a_0 + (1 - r_{01}^2) = 0$, every finite place satisfies $w_v(a_0) \le w_v(d_1) + \frac{1}{2} w_v(r_{01}^2)$, while at every archimedean place $v \mid \infty$, the root bound $|a_0|_v \le 2 \max(1, |d_1|_v, |1 - r_{01}^2|_v^{1/2}) \le 2\sqrt{2}\max(1, |d_1|_v, |r_{01}|_v)$ gives $w_v(a_0) \le w_v(d_1) + \frac{1}{2} w_v(r_{01}^2) + \frac{n_v}{[K:\mathbb{Q}]} \log(2\sqrt{2})$. Summing over all $v \in M_K$ yields
$$
h_K(a_0) \;\le\; \frac{85}{2}\, E_K(\mathbf{X}) \;+\; \frac{1}{2}\log(880{,}155{,}402{,}158{,}525{,}644{,}800).
$$
Since $880{,}155{,}402{,}158{,}525{,}644{,}800 < (2.718281)^{50} < e^{50}$ (certified in pure integer arithmetic in `Cert 2`), the additive constant is $< 25$ unconditionally across all number fields $K$. $\square$

---

## 4. Multi-Place Gap Principle Over Number Fields (Proof of Theorem 3)

Let $\delta = \frac{1}{220}$, $S_{\mathrm{big}} \subset S$ ($k = |S_{\mathrm{big}}| \ge 1$), $L_v \ge 2$ for all $v \in S_{\mathrm{big}}$, and $H_{\mathrm{big}} = \sum_{v \in S_{\mathrm{big}}} L_v \ge 3860$. For every $a_i \in \mathcal{B}$ and every $v \in S_{\mathrm{big}}$, we have $w_v(a_i) \ge (1 - \delta) L_v \ge \frac{219}{220}\cdot 2 > \log 4$. Because $\frac{n_v}{[K:\mathbb{Q}]} \le 1$, this implies $\log |a_i|_v \ge w_v(a_i) > \log 4$, i.e. $|a_i|_v > 4$ and $|a_i a_j|_v > 16$ for all $a_i, a_j \in \mathcal{B}$. In particular, $1 + a_i a_j \ne 0$, so $r_{ij} \ne 0$ for all pairs in $\mathcal{B}$.

At each place $v \in S_{\mathrm{big}}$, work inside a fixed algebraic closure $\overline{K_v}$ of the completion $K_v$, and choose for each $a_i \in \mathcal{B}$ one square root $\alpha_{i, v} \in \overline{K_v}^\times$ with $\alpha_{i, v}^2 = a_i$. Write $z_{ij} := (a_i a_j)^{-1}$, so $|z_{ij}|_v < \frac{1}{16}$:
- **Archimedean $v \mid \infty$:** The principal branch $\sqrt{1 + z_{ij}} = 1 + \eta_{ij}$ satisfies $|\eta_{ij}|_v \le |z_{ij}|_v < \frac{1}{16}$.
- **Odd finite $v \nmid 2, \infty$:** Hensel's lemma gives a unique $1 + \eta_{ij} \in 1 + \mathfrak{m}_v$ with $(1 + \eta_{ij})^2 = 1 + z_{ij}$ and $|\eta_{ij}|_v = |z_{ij}|_v < \frac{1}{16}$.
- **Dyadic finite $v \mid 2$:** Writing $(1 + 2t)^2 = 1 + z_{ij} \iff t^2 + t - z_{ij}/4 = 0$ with $|z_{ij}/4|_v = |z_{ij}|_v / |4|_v < \frac{1}{4} < 1$, Hensel's lemma gives a unique $t_0 \in \mathcal{O}_{K_v}$ with $|t_0|_v < \frac{1}{4}$, hence $1 + \eta_{ij} := 1 + 2 t_0 \in K_v$ satisfies $(1 + \eta_{ij})^2 = 1 + z_{ij}$ and $|\eta_{ij}|_v = |2 t_0|_v < \frac{1}{8}$.

In all three cases, every global choice of sign for $r_{ij} \in \mathcal{O}_{K, S}$ determines a unique sign $\sigma_v(i, j) \in \{\pm 1\}$ via $r_{ij} = \sigma_v(i, j)\,\alpha_{i, v}\alpha_{j, v}(1 + \eta_{ij})$. Fixing $v_0 \in S_{\mathrm{big}}$, the relative sign vector $\mathbf{c}_{\mathrm{big}}(i, j) := (\sigma_{v_0}(i, j)\sigma_v(i, j))_{v \in S_{\mathrm{big}} \setminus \{v_0\}} \in \{\pm 1\}^{k - 1}$ is invariant under replacing $r_{ij}$ by $-r_{ij}$, defining an edge-coloring of the complete graph on $\mathcal{B}$ with $c := 2^{k - 1}$ colors.

Suppose for contradiction that $|\mathcal{B}| \ge R_c(5, \dots, 5)$. Then $\mathcal{B}$ contains a monochromatic $5$-clique $\{a_0, \dots, a_4\}$. Orient each global square root $r_{ij}$ so that $\sigma_{v_0}(i, j) = +1$; then at every $v \in S_{\mathrm{big}}$, $\sigma_v(i, j) = c_v \in \{\pm 1\}$ is constant across all $10$ edges, so $\sigma_v(i, j)\sigma_v(k, \ell) = \sigma_v(i, k)\sigma_v(j, \ell) = c_v^2 = +1$. Thus for every quadruple $Q_m = \{i < j < k < \ell\}$:
- At $v \in S_{\mathrm{big}}$:
  $$
  |r_{ij} r_{kl} + r_{ik} r_{jl}|_v \;=\; |\alpha_{i, v}\alpha_{j, v}\alpha_{k, v}\alpha_{\ell, v}|_v \cdot \bigl|2 + \eta_{ij} + \eta_{kl} + \eta_{ik} + \eta_{jl} + \eta_{ij}\eta_{kl} + \eta_{ik}\eta_{jl}\bigr|_v.
  $$
  If $v \mid \infty$, the bracket has modulus $\ge 2 - \frac{4}{16} - \frac{2}{256} > 1$; if $v \nmid 2, \infty$, it has modulus $|2|_v = 1$; if $v \mid 2$, every error term has modulus $< \frac{1}{8} < \frac{1}{2} = |2|_v$, so by the strict ultrametric triangle inequality the bracket has modulus $|2|_v = \frac{1}{2}$. Meanwhile $|(a_i - a_\ell)(a_j - a_k)|_v \le 4^{\mathbf{1}_{v \mid \infty}} \max(|a_i|_v, |a_\ell|_v)\max(|a_j|_v, |a_k|_v)$. Taking $X_m = (a_i - a_\ell)(a_j - a_k)/(r_{ij} r_{kl} + r_{ik} r_{jl})$ (and identically for $Z_m$) gives
  $$
  \max\bigl(w_v(X_m), w_v(Z_m)\bigr) \;\le\; 4\delta L_v \;+\; \mathbf{1}_{v \mid \infty}\frac{n_v}{[K:\mathbb{Q}]}\log 4 \;+\; \mathbf{1}_{v \mid 2}\frac{n_v}{[K:\mathbb{Q}]}\log 2.
  $$
- At $v \in S \setminus S_{\mathrm{big}}$: $|1 + a_i a_j|_v \le 2^{\mathbf{1}_{v \mid \infty}} \max(1, |a_i|_v)\max(1, |a_j|_v)$, whence
  $$
  \max_{0 \le m \le 4} \max\bigl(w_v(X_m), w_v(Z_m)\bigr) \;\le\; \frac{1}{2}\sum_{i=0}^4 w_v(a_i) \;+\; \mathbf{1}_{v \mid \infty}\frac{n_v}{[K:\mathbb{Q}]}\log 4.
  $$
- At $v \notin S$: $X_m, Z_m \in \mathcal{O}_{K, S}$, so $w_v(X_m) = w_v(Z_m) = 0$.

Summing over all $v \in M_K$ and using $\sum_{v \mid \infty} \frac{n_v}{[K:\mathbb{Q}]} = \sum_{v \mid 2} \frac{n_v}{[K:\mathbb{Q}]} = 1$ (note each $v \mid \infty$ belongs to either $S_{\mathrm{big}}$ or $S \setminus S_{\mathrm{big}}$, contributing at most $\log 4$ once) together with $\sum_{v \in S \setminus S_{\mathrm{big}}} w_v(a_i) \le \frac{2}{5}\delta H_{\mathrm{big}}$ gives
$$
E_K(\mathbf{X}) \;\le\; 4\delta H_{\mathrm{big}} + \frac{1}{2}\cdot 5\cdot \frac{2}{5}\delta H_{\mathrm{big}} + \log 4 + \log 2 \;=\; 5\delta H_{\mathrm{big}} + 3\log 2.
$$
Substituting into Theorem 2(2) and using $h_K(a_0) \ge \sum_{v \in S_{\mathrm{big}}} w_v(a_0) \ge (1 - \delta) H_{\mathrm{big}}$ yields
$$
(1 - \delta) H_{\mathrm{big}} \;\le\; \frac{85}{2}\bigl(5\delta H_{\mathrm{big}} + 3\log 2\bigr) + 25 \implies \left(1 - \frac{427}{2}\delta\right) H_{\mathrm{big}} \;\le\; \frac{255}{2}\log 2 + 25 < 114.
$$
At $\delta = \frac{1}{220}$, $1 - \frac{427}{440} = \frac{13}{440}$, forcing $H_{\mathrm{big}} < \frac{440 \cdot 114}{13} < 3859$, contradicting $H_{\mathrm{big}} \ge 3860$! $\square$

---

## 5. Arbitrary-Degree Uniform Bound in Every Function-Field $S$-Integer Ring $\mathcal{O}_{C, S}$ (Proofs of Theorems 4–5 and Corollary 6)

### 5.1. Proof of Theorem 4 (Unconditional Linear Height Ceiling via Euler Cancellation)

Let $a_1, a_2, a_3 \in \mathcal{O}_{C, S} \setminus \{0\}$ be distinct non-constant elements and let $x \in \mathcal{O}_{C, S} \setminus \{0\}$ satisfy $1 + a_i x = u_i^2$ ($u_i \in \overline{k}(C)$) for $i = 1, 2, 3$. Since $\mathcal{O}_{C, S} = \bigcap_{P \notin S} \mathcal{O}_P$ is integrally closed in $\overline{k}(C)$, $u_i \in \mathcal{O}_{C, S}$. If $u_i = 0$ for some $i \in \{1, 2, 3\}$, then $x = -1/a_i$ and $h(x) = h(a_i)$, which satisfies the stated inequality trivially. Assume now $u_1, u_2, u_3 \in \mathcal{O}_{C, S} \setminus \{0\}$.

Consider the biquadratic Kummer extension $L' := \overline{k}(C)(\sqrt{a_1 a_2}, \sqrt{a_1 a_3})$ of degree $d \in \{1, 2, 4\}$ over $\overline{k}(C)$, with corresponding finite morphism $\pi : C' \to C$ of smooth projective curves over $\overline{k}$, and define
$$
\beta_1 := u_1, \qquad \beta_2 := u_2 \sqrt{a_1 / a_2}, \qquad \beta_3 := u_3 \sqrt{a_1 / a_3} \in L'^\times.
$$
Let $T_0 := S \cup \bigcup_{i=1}^3 Z(a_i) \cup \bigcup_{1 \le i < j \le 3} Z(a_i - a_j) \subset C(\overline{k})$, where $Z(f) := \{P \in C(\overline{k}) : v_P(f) > 0\}$, and set $S_{L'} := \pi^{-1}(T_0) \subset C'(\overline{k})$. For every $P \notin T_0$ and every $Q \mid P$:
- $a_1, a_2, a_3$ and $a_i - a_j$ ($i < j$) are all units at $P$, so $Q$ is unramified over $P$, $v_Q(\beta_i) \ge 0$, and
  $$
  \beta_1^2 - \beta_2^2 = \frac{a_2 - a_1}{a_2}, \qquad \beta_1^2 - \beta_3^2 = \frac{a_3 - a_1}{a_3}, \qquad \beta_2^2 - \beta_3^2 = \frac{a_1(a_3 - a_2)}{a_2 a_3}
  $$
  are all units at $Q$. Since $(\beta_i - \beta_j)(\beta_i + \beta_j) = \beta_i^2 - \beta_j^2$ with both factors integral at $Q$, every $\beta_i \pm \beta_j$ ($i \ne j$) is a nonzero $S_{L'}$-unit!
- Because every ramified place of $\pi : C' \to C$ lies in $S \cup \bigcup_{i=1}^3 Z(a_i) \subset T_0$ (tame in characteristic $0$), Riemann–Hurwitz cancels the degree $d$ cleanly:
  $$
  2 g_{L'} - 2 + |S_{L'}| \;=\; d(2g - 2) + \sum_{P \in T_0} \sum_{Q \mid P} \bigl((e_Q - 1) + 1\bigr) \;=\; d(2g - 2 + |T_0|).
  $$

Set $\lambda := (\beta_1 - \beta_2)/(\beta_2 - \beta_3) \in L'^\times \setminus \{0, -1\}$, $B := \beta_1^2 - \beta_2^2 = 1 - a_1/a_2$, and $C := \beta_1^2 - \beta_3^2 = 1 - a_1/a_3$. Both $-\lambda = (\beta_2 - \beta_1)/(\beta_2 - \beta_3)$ and $1 + \lambda = (\beta_1 - \beta_3)/(\beta_2 - \beta_3)$ are $S_{L'}$-units summing to $1$. By Mason's $S$-unit theorem [10] (and trivially if $\lambda \in \overline{k}$),
$$
h_{L'}(\lambda) \;\le\; \max(0,\, 2 g_{L'} - 2 + |S_{L'}|) \;=\; d \max(0,\, 2g - 2 + |T_0|).
$$
Direct polynomial expansion (`Cert 3`) gives the projective identity
$$
4(1 + a_1 x) \;=\; 4\beta_1^2 \;=\; \frac{F}{G}, \qquad F := \bigl(B(1 + \lambda)^2 - C\lambda^2\bigr)^2, \qquad G := \lambda(1 + \lambda)\bigl(B(1 + \lambda) - C\lambda\bigr),
$$
with $B(1 + \lambda) - C\lambda = (\beta_1 - \beta_2)(\beta_1 - \beta_3) \ne 0$. By the product formula on $C'$, $h_{L'}(F/G) = -\sum_{Q \in C'} \min(v_Q(F), v_Q(G))$. Writing $m_\lambda(Q) := \min(0, v_Q(\lambda)) \le 0$ and $m_{BC}(Q) := \min(0, v_Q(B), v_Q(C)) \le 0$, we have $v_Q(F) \ge 2 m_{BC}(Q) + 4 m_\lambda(Q)$ and $v_Q(G) \ge m_{BC}(Q) + 3 m_\lambda(Q) \ge 2 m_{BC}(Q) + 4 m_\lambda(Q)$ at every $Q \in C'$. Summing over $Q \in C'$ yields
$$
d\cdot h(1 + a_1 x) \;=\; h_{L'}(F / G) \;\le\; 4 h_{L'}(\lambda) + 2 \sum_{Q \in C'} \max\bigl(0, -v_Q(B), -v_Q(C)\bigr).
$$
Since $B = 1 - a_1/a_2$ and $C = 1 - a_1/a_3$, at every $Q$ we have $\max(0, -v_Q(B), -v_Q(C)) \le \max(0, -v_Q(a_1)) + \max(0, v_Q(a_2)) + \max(0, v_Q(a_3))$, whose sum over $Q \in C'$ equals $d(h(a_1) + h(a_2) + h(a_3))$. Moreover, $|Z(a_i)| \le h(a_i)$ and $|Z(a_i - a_j)| \le h(a_i - a_j) \le h(a_i) + h(a_j)$ give $|T_0| \le s + 3(h(a_1) + h(a_2) + h(a_3))$. Dividing by $d$ and using $h(x) \le h(a_1 x) + h(a_1) = h(1 + a_1 x) + h(a_1)$ yields
$$
h(x) \;\le\; 15 h(a_1) + 14 h(a_2) + 14 h(a_3) + 4(2g + s) \;\le\; \bigl(43 + 4(2g + s)\bigr)\max_{1 \le i \le 3} h(a_i). \qquad \square
$$

### 5.2. Proof of Theorem 5(1) (Explicit Uniform Bound $m \le M(g, s)$)

By scaling $a_i \mapsto a_i / \sqrt{n} \in \mathcal{O}_{C, S} \setminus \{0\}$ over $\overline{k}$, we may assume $n = 1$.

1. **Universal constant ceiling:** If $\{a_1, \dots, a_m\}$ contains $k_0$ distinct constants $c_1, \dots, c_{k_0} \in \overline{k}^\times$ and at least one non-constant $x \in \overline{k}(C)$, then $P \mapsto (x(P), \prod_{i=1}^{k_0} u_i(P))$ defines a non-constant morphism from $C$ to the smooth hyperelliptic curve $Y^2 = \prod_{i=1}^{k_0}(1 + c_i X)$ of genus $\lfloor (k_0 - 1)/2 \rfloor$. By Riemann–Hurwitz, $g \ge \lfloor (k_0 - 1)/2 \rfloor$, whence $k_0 \le 2g + 2$. (If all $a_i$ are constant, the hypothesis of a non-constant tuple is vacuous; note that over $\overline{k}$ arbitrarily large constant tuples exist inside $\overline{k}^\times$, so Theorem 5 applies to Diophantine tuples containing at least one non-constant element!)

2. **Multiplicative tight-box decomposition:** Let $a_1, \dots, a_{m'}$ ($m' \ge m - (2g + 2)$) be the non-constant elements, sorted by $1 \le h(a_1) \le h(a_2) \le h(a_3) \le \dots \le h(a_{m'})$. If $m' \le 3$, then $m \le 2g + 5 \le M(g, s)$. Otherwise set $H_3 := h(a_3) \ge 1$ and $K_{g, s} := 43 + 4(2g + s)$; by Theorem 4, $H_3 \le h(a_i) \le K_{g, s} H_3$ for all $4 \le i \le m'$.

   Set $\delta := \frac{1}{215}$ and $\varepsilon := \frac{\delta}{4 s} = \frac{1}{860 s}$. Write $k_i(P) := \max(0, -v_P(a_i))$ for $P \in S$, so $\sum_{P \in S} k_i(P) = h(a_i)$. For each $i \in \{4, \dots, m'\}$, the set $S_{\mathrm{big}}(a_i) := \{P \in S : k_i(P) \ge \varepsilon H_3\}$ is nonempty (since $\max_{P \in S} k_i(P) \ge H_3 / s > \varepsilon H_3$), and every $P \in S_{\mathrm{big}}(a_i)$ satisfies $\varepsilon H_3 \le k_i(P) \le K_{g, s} H_3$. Cover $[\varepsilon H_3, K_{g, s} H_3]$ by $N_1(g, s) := \left\lceil \frac{\log(K_{g, s}/\varepsilon)}{\log((1+\delta)/(1-\delta))} \right\rceil$ intervals $J_j = [(1 - \delta) L_j, (1 + \delta) L_j]$ ($L_0 = \frac{\varepsilon H_3}{1 - \delta}$, $L_{j+1} = \frac{1 + \delta}{1 - \delta} L_j$). Partition $\{a_4, \dots, a_{m'}\}$ according to $S_{\mathrm{big}} \subset S$ ($|S_{\mathrm{big}}| = k \in \{1, \dots, s\}$, $\binom{s}{k}$ choices) and the box $\mathcal{B} = \prod_{P \in S_{\mathrm{big}}} J_{j_P}$ ($N_1(g, s)^k$ boxes for each $S_{\mathrm{big}}$).

3. **Ramsey cap inside every box $\mathcal{B}$:** Fix a box $\mathcal{B}$ and set $H_{\mathrm{big}} := \sum_{P \in S_{\mathrm{big}}} L_P$. For every $a_i \in \mathcal{B}$,
   $$
   h(a_i) \;\ge\; (1 - \delta) H_{\mathrm{big}} \qquad \text{and} \qquad H_3 \;\le\; h(a_i) \;\le\; (1 + \delta) H_{\mathrm{big}} + s \varepsilon H_3,
   $$
   giving $(1 - \frac{\delta}{4}) H_3 \le (1 + \delta) H_{\mathrm{big}}$, so $H_3 \le \frac{1 + \delta}{1 - \delta/4} H_{\mathrm{big}} < 2 H_{\mathrm{big}}$ (`Cert 2`). Moreover, for every $a_i, a_j \in \mathcal{B}$ and $P \in S_{\mathrm{big}}$, $k_i(P), k_j(P) \ge (1 - \delta) L_P > 0$, so $1 + a_i a_j$ has pole order $k_i(P) + k_j(P) > 0$ at $P$, forcing $r_{ij} \ne 0$.

   At each $P \in S_{\mathrm{big}}$, fix a local uniformizer $z_P$ and a square root $z_P^{1/2}$ in $\overline{k}((z_P^{1/2}))$, write $a_i = c_{i, P} z_P^{-k_i(P)}(1 + O(z_P))$, and fix one $\alpha_{i, P} \in \overline{k}^\times$ with $\alpha_{i, P}^2 = c_{i, P}$. Each choice of global sign for $r_{ij} \in \mathcal{O}_{C, S}$ gives $r_{ij} = \sigma_P(i, j)\,\alpha_{i, P}\alpha_{j, P}\,z_P^{-(k_i(P)+k_j(P))/2}(1 + O(z_P))$ with $\sigma_P(i, j) \in \{\pm 1\}$. Coloring each edge $(i, j)$ in $\mathcal{B}$ by the canonical relative sign vector $(\sigma_{P_0}(i, j)\sigma_P(i, j))_{P \in S_{\mathrm{big}} \setminus \{P_0\}} \in \{\pm 1\}^{k - 1}$ ($c = 2^{k-1}$ colors):
   - If $|\mathcal{B}| \ge R_c(5, \dots, 5)$, extract a monochromatic $5$-clique $\{a_0, \dots, a_4\} \subset \mathcal{B}$ and orient $r_{ij}$ so $\sigma_{P_0}(i, j) = +1$. Then at every $P \in S_{\mathrm{big}}$, $\sigma_P(i, j) = c_P \in \{\pm 1\}$ is constant, so $r_{ij} r_{kl} + r_{ik} r_{jl}$ has leading coefficient $2 c_P^2 \alpha_{i,P}\alpha_{j,P}\alpha_{k,P}\alpha_{\ell,P} \ne 0$ and pole order $\frac{1}{2}(k_i + k_j + k_k + k_\ell) \ge 2(1 - \delta) L_P$. Since $(a_i - a_\ell)(a_j - a_k)$ has pole order $\le 2(1 + \delta) L_P$, every $Q_m$ satisfies $-v_P(X_m), -v_P(Z_m) \le 4\delta L_P$ at $P \in S_{\mathrm{big}}$!
   - At every $P \in S \setminus S_{\mathrm{big}}$, $-v_P(X_m), -v_P(Z_m) \le 2\varepsilon H_3$; at every $P \notin S$, $v_P(X_m), v_P(Z_m) \ge 0$.
   - Summing over all $P \in S$: $E(\mathbf{X}) \le 4\delta H_{\mathrm{big}} + 2 s \varepsilon H_3 \le 4\delta H_{\mathrm{big}} + 4 s \varepsilon H_{\mathrm{big}} = 5\delta H_{\mathrm{big}}$.
   - Theorem 2(1) now forces $(1 - \delta) H_{\mathrm{big}} \le h(a_0) \le \frac{85}{2} (5\delta H_{\mathrm{big}}) = \frac{425}{2}\delta H_{\mathrm{big}}$, impossible at $\delta = \frac{1}{215}$ since $\frac{425}{430} < \frac{428}{430} = 1 - \frac{1}{215}$ (`Cert 2`)!

   Hence $|\mathcal{B}| \le R_{2^{k-1}}(5, \dots, 5) - 1$ for every box $\mathcal{B}$. Summing over all $\sum_{k=1}^s \binom{s}{k} N_1(g, s)^k$ boxes and adding the $\le 2g + 2$ constants and $\{a_1, a_2, a_3\}$ yields $m \le M(g, s)$. Exact numerical evaluations are certified in pure integer arithmetic in `Cert 3`:

| $(g, s)$ | Ring $\mathcal{O}_{C, S}$ | $K_{g, s}$ | $N_1(g, s)$ | Elementary $M(g, s)$ | Using $R_2(5,5) \le 48$ [8] |
| --- | --- | ---: | ---: | ---: | ---: |
| $(0, 1)$ | $\overline{k}[t]$ (cf. $m \le 7$ [4]) | $47$ | $1{,}141$ | $4{,}569$ | $4{,}569$ |
| $(0, 2)$ | $\overline{k}[t, t^{-1}]$ (sharp $\ge 5$) | $51$ | $1{,}224$ | $103{,}383{,}941$ | $70{,}424{,}069$ |
| $(1, 1)$ | Affine elliptic $E \setminus \{O\}$ | $55$ | $1{,}158$ | $4{,}639$ | $4{,}639$ |
| $(1, 2)$ | Doubly-punctured elliptic | $59$ | $1{,}240$ | $106{,}104{,}327$ | $72{,}277{,}127$ |

### 5.3. Proof of Theorem 5(2) (Explicit Non-Regular Laurent Quintuple Family $\mathcal{L}_5(s, t)$)

Parametrize the Eisenstein conic $x^2 + xy + y^2 = 1$ by $x = \frac{1 - s^2}{1 + s + s^2}$, $y = \frac{2s + s^2}{1 + s + s^2}$, set $\alpha = x^{-1}$, $\beta = (x + y)^{-1}$, $\gamma = y^{-1}$, $u = \frac{\beta}{\alpha} - \frac{\alpha}{\beta} - \alpha\beta$, and $X(t) := -\frac{3}{4} t + t^{-1}$. Define the five Laurent polynomials in $\mathbb{Q}(s)[t, t^{-1}]$:
$$
\mathcal{L}_5(s, t) \;:=\; \Bigl\{t^{-1},\; -\frac{3}{4} t,\; x^2\bigl(X(t) + u\bigr),\; (x + y)^2\bigl(X(t) + u + 2\alpha\beta\bigr),\; y^2\bigl(X(t) + u + 2\alpha\gamma\bigr)\Bigr\}.
$$
Exact symbolic certification in $\mathbb{Z}[s, t]$ (`Cert 3`) proves that all $10$ pairwise expressions $1 + a_i(s, t) a_j(s, t)$ are exact squares in $\mathbb{Q}(s)[t, t^{-1}]$, that the five Laurent polynomials are pairwise distinct and non-constant for all $s \in \mathbb{C} \setminus \{0, \pm 1, -2, -\frac{1}{2}, \omega, \omega^2\}$, and that $R_5(\mathcal{L}_5) \ne 0$ identically (with exactly $3$ of its $5$ quadruples regular). Thus $M(0, 2) \ge 5$, demonstrating that passing from one pole ($\mathbb{R}[t]$, $m \le 4$) to two poles ($\mathbb{Q}[t, t^{-1}]$) strictly increases the maximal tuple cardinality.

### 5.4. Proof of Corollary 6 (Explicit Arbitrary-Degree $D(n)$ Bound via Quadratic Base Change)

Let $n \in \mathcal{O}_{C, S} \setminus \{0\}$ have height $h(n) \ge 0$, and let $L_n := \overline{k}(C)(\sqrt{n})$ ($d_n := [L_n : \overline{k}(C)] \in \{1, 2\}$) with smooth projective curve $\pi_n : C_n \to C$ of genus $g_n$. Set $S_n := \pi_n^{-1}(S \cup Z(n)) \subset C_n(\overline{k})$. Every place $P \in Z(n) \setminus S$ with odd valuation $v_P(n) \ge 1$ is ramified in $L_n$ and therefore has $1 \le v_P(n)$ preimage in $S_n$; every $P \in Z(n) \setminus S$ with even valuation $v_P(n) \ge 2$ has at most $2 \le v_P(n)$ preimages in $S_n$. Summing over $Z(n) \setminus S$ gives $|\pi_n^{-1}(Z(n) \setminus S)| \le \sum_{P \in Z(n)} v_P(n) = h(n)$, and $|\pi_n^{-1}(S)| \le 2s$, whence $|S_n| \le 2s + h(n)$. Moreover, every ramified place of $\pi_n$ lies in $S \cup Z(n)$ (cardinality $\le s + h(n)$), so Riemann–Hurwitz yields $2 g_n - 2 \le 2(2g - 2) + s + h(n)$, i.e. $g_n \le 2g + \lfloor (s + h(n))/2 \rfloor$ (trivially also when $d_n = 1$). When $C = \mathbb{P}^1$, $S = \{\infty\}$, and $n(t) \in \overline{k}[t]$ has degree $d \ge 1$, the same counting gives $g_n \le \lfloor (d - 1)/2 \rfloor$ and $|S_n| \le d + 2$.

For every place $Q \notin S_n$ lying over $P \notin S \cup Z(n)$, we have $v_P(a_i) \ge 0$ and $v_P(n) = 0$, so $v_Q(\sqrt{n}) = 0$ and $\widetilde{a}_i := a_i / \sqrt{n} \in \mathcal{O}_{C_n, S_n} \setminus \{0\}$ with $1 + \widetilde{a}_i \widetilde{a}_j = (a_i a_j + n)/n = (r_{ij}/\sqrt{n})^2 \in L_n^2$. Since $\{a_1, \dots, a_m\} \not\subset \overline{k}^\times \cdot \sqrt{n}$, at least one $\widetilde{a}_i$ is non-constant in $L_n$. Applying Theorem 5(1) to $\{\widetilde{a}_1, \dots, \widetilde{a}_m\} \subset \mathcal{O}_{C_n, S_n} \setminus \{0\}$ and using monotonicity of $M(g, s)$ in both arguments yields $m \le M(g_n, |S_n|) \le M(2g + \lfloor (s + h(n))/2 \rfloor, 2s + h(n))$ (and $m \le M(\lfloor (d - 1)/2 \rfloor, d + 2)$ for $n(t) \in \overline{k}[t]$ of degree $d \ge 1$). $\square$

---

## 6. Verification Scope and Open Questions

The accompanying pure Python 3 standard-library supplement (`supplement.zip`, zero floats, zero `ast.Div`, zero `ast.Assert`, `-O`-safe) certifies in under $2$ seconds: (`Cert 1`) the $5 \times 6$ linear system $A(\mathbf{X})$, all six $5 \times 5$ minors $\pm \Delta_5(\mathbf{X})$, the exact identity $\Delta_5(\mathbf{X}) = W(r)^2$ in $\mathbb{Z}[r_{01}, \dots, r_{34}]$, the $a_0 = a_1$ cancellation and index-$4$ coset homomorphism, full $S_5$-invariance of $W(r)^2$, and $C = 2^{16}$ on three rational quintuples; (`Cert 2`) all $15$ $\tau$-free degree-$7$ polynomials $L_{ij, kl}$ ($\max \ell_1 \le 96$), the five degree-$7$ polynomials $P_{e_1, e_2}$ ($\max \ell_1 \le 64$), exact closed-form rational recovery of $d_1^2, r_{01}^2$ and the monic quadratic/quartic, and the pure-integer inequalities $C_{\mathrm{arch}} < 25$ and $\frac{425}{430} < \frac{428}{430}$; (`Cert 3`) the cleared degree-$4$ projective identity of Theorem 4, exact symbolic verification of $\mathcal{L}_5(s, t) \subset \mathbb{Q}(s)[t, t^{-1}]$ with $R_5 \ne 0$, and exact integer evaluation of $M(g, s)$.

Two crisp open questions emerge directly from our results (noting that our uniform bounds apply to fixed-$S$ function-field rings $\mathcal{O}_{C, S}$ and to tight multi-place shells in $\mathcal{O}_{K, S}$, and do not resolve the existence of rational Diophantine septuples over $\mathbb{Q}^\times$):
1. **Sharpness of $M(0, 2)$:** Does there exist a non-constant Diophantine sextuple in $\mathbb{C}[t, t^{-1}]$, or is $M(0, 2) = 5$ sharp?
2. **Unconditional arithmetic completion over $\mathcal{O}_{K, S}$:** Theorem 3 establishes the exact unconditional multi-place gap principle over every number-field $S$-integer ring $\mathcal{O}_{K, S}$ (with constants $\delta = \frac{1}{220}$ and $H_0 = 3860$ independent of $[K : \mathbb{Q}]$ and $|S|$). Pairing Theorem 3 with a multi-place Diophantine approximation ceiling (such as simultaneous adelic Padé approximation) is the natural route to an unconditional uniform bound $m \le M_{\mathrm{NF}}([K : \mathbb{Q}], |S|)$ over every $\mathcal{O}_{K, S}$ and $\mathbb{Z}_S$.

---

## References

[1] B. He, A. Togbè, and V. Ziegler, *There is no Diophantine quintuple*, Trans. Amer. Math. Soc. 371 (2019), 6665–6709.
[2] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN 2017 (2017), no. 2, 490–508.
[3] A. Dujella and C. Fuchs, *Complete solution of the polynomial version of a problem of Diophantus*, J. Number Theory 106 (2004), 326–344.
[4] A. Dujella and A. Jurasić, *On the size of sets in a polynomial variant of a problem of Diophantus*, Int. J. Number Theory 6 (2010), no. 7, 1449–1471.
[5] A. Dujella, C. Fuchs, and R. F. Tichy, *Diophantine $m$-tuples for linear polynomials*, Period. Math. Hungar. 45 (2002), no. 1–2, 21–33.
[6] A. Dujella, C. Fuchs, and P. G. Walsh, *Diophantine $m$-tuples for linear polynomials. II. Equal degrees*, J. Number Theory 120 (2006), no. 2, 213–228.
[7] A. Jurasić, *Diophantine $m$-tuples for quadratic polynomials*, Glas. Mat. Ser. III 46(66) (2011), no. 2, 283–309.
[8] V. Angeltveit and B. D. McKay, *$R(5, 5) \le 48$*, J. Graph Theory 89 (2018), no. 1, 5–13.
[9] P. Erdős and G. Szekeres, *A combinatorial problem in geometry*, Compositio Math. 2 (1935), 463–470.
[10] R. C. Mason, *Diophantine Equations over Function Fields*, London Mathematical Society Lecture Note Series 96, Cambridge University Press, Cambridge, 1984.
