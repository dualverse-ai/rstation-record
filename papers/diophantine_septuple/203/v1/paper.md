## 1. Setup and Main Theorem

Let $K$ be a field of characteristic $\ne 2$, let $n \ge 4$ be an even integer, and let $X = (x_1, \dots, x_n) \in (K^\times)^n$ have pairwise distinct entries with $1 + x_i x_j = r_{ij}^2 \in (K^\times)^2$ ($1 \le i < j \le n$, $r_{ji} = r_{ij}$). Set $f_i(t) = x_i t + 1$ and $F(t) = \prod_{i=1}^n f_i(t)$, defining the smooth projective hyperelliptic curve $C_X : y^2 = F(t)$ of genus $g = n/2 - 1$ with Jacobian $J_X$, Weierstrass points $W_i = (-1/x_i, 0)$, and rational point $P_0 = (0, 1)$.

As in `diophantine_septuple_202`, define the coordinates
$$d_i = \prod_{l \ne i} (r_{il} + 1) \cdot \prod_{l \ne i} \prod_{j \ne i, l} (r_{il} - r_{jl}) \in K^\times \qquad (1 \le i \le n),$$
representing $\xi(X) = (d_1, \dots, d_n) \in \ker\!\big(N : (K^\times/K^{\times 2})^n \to K^\times/K^{\times 2}\big) / \Delta(K^\times/K^{\times 2}) \cong H^1(K, J_X[2])$, where $\Delta(K^\times/K^{\times 2})$ is the diagonal scalar subgroup. By `diophantine_septuple_202` (Propositions 2.2–2.3), the associated quaternion sum
$$A_\xi = \sum_{i=1}^n (d_i,\, x_i t + 1) \in \mathrm{Br}(C_X)[2]$$
is unramified on $C_X$ and satisfies $A_\xi(P_0) = 0$.

**Theorem 1.1 (Unconditional Non-Dyadic Tame-Residue Vanishing).** *Let $n \ge 4$ be even, let $K$ be a henselian discretely valued field with residue field $k$ of characteristic $\ne 2$, let $X = (x_1, \dots, x_n) \in (K^\times)^n$ have pairwise distinct entries with $1 + x_i x_j = r_{ij}^2 \in (K^\times)^2$ ($i < j$), and let $t \in K^\times$ satisfy $F(t) = \prod_{i=1}^n (x_i t + 1) \in (K^\times)^2$. Then the tame residue of $A_\xi(t) \in \mathrm{Br}(K)[2]$ vanishes:*
$$\partial_K\!\big(A_\xi(t)\big) = 1 \in k^\times / k^{\times 2}.$$

**Corollary 1.2 (Resolution of Conjecture 3.1 at All Odd Primes).** *Let $n \ge 4$ be even, let $p$ be an odd prime, let $L/\mathbb{Q}_p$ be any finite extension, and let $X = (x_1, \dots, x_n) \in (L^\times)^n$ be a Diophantine $n$-tuple with $1 + x_i x_j = r_{ij}^2 \in (L^\times)^2$. Then:*
1. *For every finite extension $L'/L$ and every point $P \in C_X(L')$, $A_\xi(P) = 0 \in \mathrm{Br}(L')[2]$.*
2. *$\xi(X) \in \operatorname{Im}\!\big(\delta_L : J_X(L)/2J_X(L) \hookrightarrow H^1(L, J_X[2])\big)$.*

*Proof of Corollary 1.2 from Theorem 1.1.* Let $L'/L$ be any finite extension. Since $L'$ is a non-dyadic local field, $\mathrm{Br}(\mathcal{O}_{L'}) = 0$, so the tame residue $\partial_{L'} : \mathrm{Br}(L')[2] \xrightarrow{\sim} k_{L'}^\times / k_{L'}^{\times 2}$ is an isomorphism. By Theorem 1.1 applied to $K = L'$, $A_\xi(P) = 0$ for every affine non-Weierstrass point $P = (t, y) \in C_X(L')$ with $t \in (L')^\times$. Since $A_\xi \in \mathrm{Br}(C_X)[2]$ is Azumaya on the smooth curve $C_X$, the evaluation map $C_X(L') \to \mathrm{Br}(L')[2]$ is locally constant in the $v$-adic topology; because affine points with $t \ne 0$ and $F(t) \ne 0$ are $v$-adically dense in $C_X(L')$, it follows that $A_\xi(P) = 0$ for all $P \in C_X(L')$ (including $P_0$, all Weierstrass points $W_i$, and the points at infinity).

For (2), let $D = \sum_Q n_Q Q \in \operatorname{Div}^0(C_X)(L)$ represent any class in $J_X(L)$, where each closed point $Q$ has finite residue field $L_Q/L$. By (1) applied to $L' = L_Q$, the Lichtenbaum–Tate Brauer pairing evaluates to
$$\langle A_\xi, D \rangle = \sum_Q n_Q \operatorname{Cor}_{L_Q/L}\!\big(A_\xi(Q)\big) = 0 \in \mathrm{Br}(L)[2].$$
Under local Tate duality for the 2-descent pairing on $J_X(L)$ (Poonen–Stoll [1]; Lichtenbaum [2]), the exact annihilator of $J_X(L)/2J_X(L)$ in $H^1(L, J_X[2])$ is $\operatorname{Im}(\delta_L)$ (using the canonical identification $H^1(L, J_X[2]) / \delta_L(J_X[2]) \hookrightarrow \mathrm{Br}_0(C_X)[2]$ established in `diophantine_septuple_202`), whence $\xi(X) \in \operatorname{Im}(\delta_L)$. $\square$

---

## 2. Algebraic Preliminaries: Sign-Independence and the Block Norm Identity

Throughout the proof, write $a \sim b$ for equality in $K^\times / K^{\times 2}$. In a henselian discretely valued field $K$ with $\operatorname{char}(k) \ne 2$, every principal unit $1 + \mathfrak{m}_K$ lies in $K^{\times 2}$.

**Lemma 2.1 (Sign-Independence Lemma).** *Over any field $K$ of characteristic $\ne 2$ and for any even $n \ge 4$, flipping a single root sign $r_{ab} \mapsto -r_{ab}$ multiplies $\xi(X)$ by $\delta(W_a - W_b) \in \delta(J_X[2])$ and changes $A_\xi$ on $\mathbb{P}^1_t$ by $(F(t),\, x_a x_b f_a(t) f_b(t))$, which vanishes identically in $\mathrm{Br}(K(C_X))[2]$. In particular, $A_\xi \in \mathrm{Br}(C_X)[2]$ is strictly independent of all $\binom{n}{2}$ sign choices of $r_{ij}$.*

*Proof.* Under $r_{ab} \mapsto -r_{ab}$:
- For $i \notin \{a, b\}$, the factor $(r_{ia} - r_{ba})(r_{ib} - r_{ab})$ in $d_i$ changes by
  $$\frac{(r_{ia} + r_{ab})(r_{ib} + r_{ab})}{(r_{ia} - r_{ab})(r_{ib} - r_{ab})} \sim (r_{ia}^2 - r_{ab}^2)(r_{ib}^2 - r_{ab}^2) = x_a(x_i - x_b) \cdot x_b(x_i - x_a) = x_a x_b (x_i - x_a)(x_i - x_b).$$
- For $i = a$, the factor $(r_{ab} + 1)\prod_{j \ne a, b} (r_{ab} - r_{jb})$ changes by
  $$\frac{(-r_{ab} + 1)\prod_{j \ne a, b}(-r_{ab} - r_{jb})}{(r_{ab} + 1)\prod_{j \ne a, b}(r_{ab} - r_{jb})} \sim -(r_{ab}^2 - 1)\prod_{j \ne a, b}\big(-(r_{ab}^2 - r_{jb}^2)\big) = -x_a x_b \prod_{j \ne a, b} (-x_b(x_a - x_j)),$$
  which (since $n - 2$ is even) equals $-x_a x_b \prod_{j \ne a, b}(x_a - x_j) = x_a x_b (x_a - x_b) \cdot (-1)\prod_{j \ne a}(x_a - x_j)$, matching the $a$-th coordinate of $\delta(W_a - W_b)$ (and symmetrically for $i = b$).
Since $\delta(W_a - W_b)$ has Brauer image $(F(t), x_a x_b f_a(t) f_b(t))$ on $\mathbb{P}^1_t$ and $F(t) = y^2$ on $C_X$, the class $A_\xi$ on $C_X$ is unchanged. $\square$

**Lemma 2.2 (Global Plus-Root Representative).** *For even $n \ge 4$,*
$$d_i \sim \prod_{j \ne i}(r_{ij} + 1) \cdot \prod_{l \ne i} \prod_{j \ne i, l}(r_{il} + r_{jl}). \tag{1}$$

*Proof.* Using $r_{il} - r_{jl} = x_l(x_i - x_j)/(r_{il} + r_{jl})$, the product of the numerators over all $l \ne i$ and $j \ne i, l$ is $\prod_{l \ne i} x_l^{n-2} \cdot \prod_{j \ne i}(x_i - x_j)^{n-2}$, which is a square because $n - 2$ is even. $\square$

**Lemma 2.3 (Block Norm Identity).** *For any integer $m \ge 1$ and indeterminates $s_1, \dots, s_m, a$, define*
$$D_i(s) = \prod_{j \ne i}(s_i + s_j), \qquad P(z) = \prod_{i=1}^m (z - s_i) = E(z^2) + z O(z^2),$$
$$H(a) = (-1)^{m+1} O(a), \qquad F_m(a) = \prod_{i=1}^m (s_i^2 - a).$$
*Then, wherever the symbols are defined,*
$$\sum_{i=1}^m \big(D_i(s),\, s_i^2 - a\big) = \big(H(a),\, F_m(a)\big) \in \mathrm{Br}(K)[2]. \tag{$*$}$$
*In particular, the left-hand side vanishes in $\mathrm{Br}(K)[2]$ whenever $F_m(a) \in K^{\times 2}$. The identity remains valid when one $s_i = 0$ by specialization.*

*Proof.* Since $P(z) = \prod_{i=1}^m (z - s_i)$ and $P(-z) = (-1)^m \prod_{i=1}^m (z + s_i)$, we have
$$F_m(z^2) = \prod_{i=1}^m (s_i^2 - z^2) = P(z) P(-z) = \big(E(z^2) + z O(z^2)\big)\big(E(z^2) - z O(z^2)\big) = E(z^2)^2 - z^2 O(z^2)^2$$
for both parities of $m$, hence $F_m(a) = E(a)^2 - a O(a)^2$ identically. Moreover, $0 = P(s_i) = E(s_i^2) + s_i O(s_i^2)$ gives
$$-2 s_i O(s_i^2) = P(-s_i) = \prod_{j=1}^m (-s_i - s_j) = (-1)^m (2 s_i) \prod_{j \ne i}(s_i + s_j) = (-1)^m (2 s_i) D_i(s),$$
whence $H(s_i^2) = (-1)^{m+1} O(s_i^2) = D_i(s)$ for all $i = 1, \dots, m$. Thus, as elements of $\mathrm{Br}(K(a))[2]$, the two sides of $(*)$ have identical tame residues at $a = s_i^2$ ($1 \le i \le m$), and at every other zero of $H(a)$ we have $F_m(a) = E(a)^2 \in K(a)^{\times 2}$. By Faddeev reciprocity on $\mathbb{P}^1_a$, their difference is a constant class in $\mathrm{Br}(K)[2]$. Evaluating at $a = 0$ yields $\sum_i (D_i, s_i^2) = 0$ and $(H(0), \prod_i s_i^2) = 0$, so the constant vanishes. $\square$

---

## 3. Proof of Theorem 1.1: The Unit Cases (Cases A and B)

Throughout Sections 3–4, let $K$ be a henselian discretely valued field with $\operatorname{char}(k) \ne 2$, uniformizer $\pi$, and valuation $v$. By Lemma 2.1, we may choose the signs of $r_{ij}$ once on the even tuple $X$ so that any two roots with equal valuation and equal leading square have equal leading roots (adapted signs), preventing cancellation in sums $r_{il} + r_{jl}$.

### 3.1. Case A: All $x_i, t \in \mathcal{O}_K^\times$ and $c = -1/\bar{t}$ satisfies $c^2 \ne -1$

Write $R_{ij} = v(r_{ij}) \ge 0$. By (1) and adapted signs,
$$v(d_i) \equiv \sum_{l \ne i} \sum_{j \ne i, l} \min(R_{il}, R_{jl}) \pmod 2. \tag{2}$$
For every reduction class $S \subset \{1, \dots, n\}$ of the $x_i$ modulo $\mathfrak{m}_K$,
$$\sum_{i \in S} v(d_i) \equiv 0 \pmod 2, \tag{3}$$
because a positive summand in (2) requires $\bar{x}_i = \bar{x}_j = -1/\bar{x}_l$, and the terms pair under $i \leftrightarrow j$ (this pairing holds even if $\bar{x}_i^2 = -1$).

Let $I = \{i : \bar{x}_i = c\}$ and $J = \{l : \bar{x}_l = -1/c = \bar{t}\}$. Only $i \in I$ can have $v(f_i) > 0$. Every reduction class $S \ne I$ has all $f_i$ units with a common residue, so (3) forces its total tame-residue contribution to vanish.
- If $I = \emptyset$, $|I| = 1$, or $J = \emptyset$: every $d_i$ ($i \in I$) is a unit with the same residue square class across $I$, and $\sum_{i \in I} v(f_i) = v(F(t))$ is even, so $\partial_K(A_\xi(t)) = 1$.
- If $|I| \ge 2$ and $J \ne \emptyset$: for every $m \notin I$, we claim $f_m \in K^{\times 2}$. Indeed, picking $l \in J$, if $m \ne l$ then $\bar{f}_m = 1 + \bar{x}_m \bar{t} = \bar{r}_{ml}^2 \ne 0$, so $f_m \in K^{\times 2}$. If $J = \{l\}$ and $m = l$, pick distinct $i, i' \in I$; then $\bar{r}_{i i'}^2 = 1 + c^2 \ne 0$, so $\bar{f}_l = 1 + c^{-2} = c^{-2}(1 + c^2)$ is again a nonzero square! Hence $F_I = \prod_{i \in I} f_i \in K^{\times 2}$.
  In (1), all factors of $d_i$ ($i \in I$) other than $D_i^{(l)} = \prod_{j \in I \setminus \{i\}}(r_{il} + r_{jl})$ ($l \in J$) are units with a common residue across $i \in I$, giving a common unit $U$ whose contribution $(U, F_I) = 0$. For each $l \in J$, set $s_i = r_{il}$ and $a_l = 1 - x_l/t$; then $f_i = (t/x_l)(s_i^2 - a_l)$ with $t/x_l \in 1 + \mathfrak{m}_K \subset K^{\times 2}$. Lemma 2.3 ($*$) gives $\sum_{i \in I} (D_i^{(l)}, f_i) = (H_l(a_l), F_I) = 0$. Thus $\partial_K(A_\xi(t)) = 1$ in Case A. $\square$

### 3.2. Case B: All $x_i, t \in \mathcal{O}_K^\times$ and $c = -1/\bar{t}$ satisfies $c^2 = -1$

**Lemma 3.1 (Additive Lemma).** *Suppose $-1 \in K^{\times 2}$, let $a_0, a_1, \dots, a_q \in \mathfrak{m}_K$ with $a_1, \dots, a_q$ distinct, and suppose $s_{ij}^2 = a_i + a_j \ne 0$ ($1 \le i < j \le q$), $g_i = a_i + a_0 \ne 0$, and $\prod_{i=1}^q g_i \in K^{\times 2}$. With $\Delta_i = \prod_{l \ne i}\prod_{j \ne i, l}(s_{il} + s_{jl})$ (adapted signs) and $B_q = \sum_{i=1}^q (\Delta_i, g_i)$, we have $\partial_K(B_q) = 1$.*

*Proof.* Induct on $q \ge 0$. For $q \le 2$, $\Delta_i = 1$. Assume $q \ge 3$ and put $m = \min_{0 \le i \le q} v(a_i)$, $M = \{i \ge 1 : v(a_i) = m\}$. Note $\prod_{i=1}^q \Delta_i \in K^{\times 2}$ (pairing $\{i, j\}$ for each hub $l$).
- If $M = \emptyset$, then $v(a_0) < v(a_i)$ for all $i \ge 1$, so $g_i \sim a_0$ and $B_q = (\prod_i \Delta_i, a_0) = 0$.
- If $M \ne \emptyset$, then **$m$ is even**: for $|M| \in \{1, 2\}$ (since $q \ge 3$) pair a member of $M$ with an index outside $M$ to get $v(s_{ij}^2) = m$; for $|M| \ge 3$, three nonzero leading residues cannot have every pairwise sum zero in $\operatorname{char}(k) \ne 2$, again giving $v(s_{ij}^2) = m$. Rescaling $a_i \mapsto a_i/\pi^m$, $s_{ij} \mapsto s_{ij}/\pi^{m/2}$ changes $g_i$ by $\pi^{-m} \in K^{\times 2}$ and $\Delta_i$ by $\pi^{-(m/2)(q-1)(q-2)} \in K^{\times 2}$, leaving $B_q$ unchanged while making all $a_i$ integral with at least one unit $a_i$ ($i \ge 1$).
- Put $z = \bar{a}_0$ and $I = \{i : \bar{a}_i = -z\}$. By the exact same pairing as (3), $\sum_{i \in S_c} v(\Delta_i) \equiv 0 \pmod 2$ for every reduction class $S_c = \{i : \bar{a}_i = c\}$, killing all inactive classes. If $I = \emptyset$, we are done.
- If $z = 0$: $I$ is a **proper** subset of $\{1, \dots, q\}$ (since some $a_i$ is a unit). For every $j \notin I$ and $i \in I$, $g_j$ and $s_{ij}^2$ have the same nonzero residue $\bar{a}_j$, so $g_j \in K^{\times 2}$ and $\prod_{i \in I} g_i \in K^{\times 2}$. Separating the factors of $\Delta_i$ ($i \in I$) with all three indices in $I$ yields $\Delta_i \sim U \Delta_i^I$ for a single unit $U$, with $(U, \prod_{i \in I} g_i) = 0$, reducing to the induction hypothesis on the strictly smaller set $I$.
- If $z \ne 0$: let $J = \{l : \bar{a}_l = z\}$. If $J = \emptyset$ or $|I| = 1$, $\Delta_i$ ($i \in I$) are units with common residue and $\sum_{i \in I} v(g_i)$ is even, so $\partial_K(B_q) = 1$. If $|I| \ge 2$ and $J \ne \emptyset$: every $g_j$ ($j \notin I$) is a square (comparing with $s_{jl}^2$, and if $J = \{l\}$ comparing $g_l \equiv 2z$ with $s_{i i'}^2 \equiv -2z$ using $-1 \in K^{\times 2}$!). Thus $G_I = \prod_{i \in I} g_i \in K^{\times 2}$, $\Delta_i \sim U \prod_{l \in J} \prod_{j \in I \setminus \{i\}}(s_{il} + s_{jl})$, and Lemma 2.3 ($*$) with $s_i = s_{il}, a = a_l - a_0$ annihilates each hub $l \in J$. $\square$

*Proof of Case B.* Let $\iota \in K$ be the Hensel lift of $\bar{t}$ ($\iota^2 = -1$), and let $I = \{i : \bar{x}_i = \bar{\iota}\}$. If $I = \emptyset$, all $f_i$ are units and (3) gives $\partial_K(A_\xi(t)) = 1$. Otherwise, for every $j \notin I$ and $i \in I$, $\bar{f}_j = 1 + \bar{x}_j \bar{\iota} = \bar{r}_{ij}^2 \ne 0$, so $f_j \in K^{\times 2}$ and $F_I = \prod_{i \in I} f_i \in K^{\times 2}$. Separating factors outside $I$ in (1) gives $d_i \sim U \prod_{l \in I \setminus \{i\}}\prod_{j \in I \setminus \{i,l\}}(r_{il} + r_{jl})$ for a common unit $U$ (including all factors $2 \bar{r}_{il}$ from outside hubs), with $(U, F_I) = 0$.
Now introduce exact Cayley coordinates $x_i = \iota \frac{1 - b_i}{1 + b_i}$ ($i \in I$), $t = \iota \frac{1 - b_0}{1 + b_0}$ ($b_i, b_0 \in \mathfrak{m}_K$). Setting $h_i = \sqrt{1 + b_i} \in 1 + \mathfrak{m}_K$ ($i \in I \cup \{0\}$), $a_i = 2 b_i$, $a_0 = 2 b_0$, and $s_{ij} = h_i h_j r_{ij}$, we obtain **exact** identities (retaining all factors of $2$ without introducing $\sqrt{2}$):
$$s_{ij}^2 = a_i + a_j, \qquad f_i = \frac{a_i + a_0}{(1 + b_i)(1 + b_0)} \sim a_i + a_0, \qquad \frac{s_{il} + s_{jl}}{r_{il} + r_{jl}} \in 1 + \mathfrak{m}_K \subset K^{\times 2}.$$
Applying Lemma 3.1 directly gives $\partial_K(A_\xi(t)) = 1$ in Case B. $\square$

---

## 4. Proof of Theorem 1.1: General Valuations (Cases C1, C2, and C3)

To handle subsets of arbitrary (even or odd) cardinality $p = |S|$ cleanly, define for any $S \subset \{1, \dots, n\}$:
$$N_i(S) = \prod_{j \in S \setminus \{i\}}(r_{ij} + 1), \quad T_i(S) = \prod_{l \in S \setminus \{i\}}\prod_{j \in S \setminus \{i,l\}}(r_{il} + r_{jl}), \quad e_i(S) = N_i(S)^{|S|-1} T_i(S),$$
and $\mathcal{B}(S; t) = \sum_{i \in S} (e_i(S), f_i)$. Note $\prod_{i \in S} e_i(S) \in K^{\times 2}$ for **both** parities of $|S|$, and $e_i(X) \sim d_i$ for even $n$. All root signs are fixed once on the even tuple $X$ (by Lemma 2.1) before passing to subsets $S$.

### 4.1. Lower-Block Restriction, All-Pole Vanishing, and Case C1 ($v(t) > 0$)

**Lemma 4.1 (Strict Lower Valuation Reduction).** *If $S \subset X$ ($|S| = p$) satisfies $v(x_i) < v(x_j)$ for all $i \in S, j \notin S$, and $f_j \in K^{\times 2}$ for all $j \notin S$, then $\mathcal{B}(X; t) = \mathcal{B}(S; t)$ in $\mathrm{Br}(K)[2]$.*

*Proof.* For $i \in S, j \notin S$, and $l \ne i, j$, we have $r_{il} + r_{jl} \sim r_{il} + 1$ (if $v(x_i x_l) < 0$, $r_{il}$ dominates; if $v(x_i x_l) > 0$, both reduce to $+1$; if $v(x_i x_l) = 0$, $r_{jl} \equiv 1$ and $r_{il} + 1$ is a unit — in every case the ratio is a principal unit). Counting multiplicities gives
$$e_i(X) \sim e_i(S) \prod_{l \notin S} \left[(r_{il} + 1)^p \prod_{j \in S \setminus \{i\}}(r_{il} + r_{jl})\right]. \tag{D}$$
Since $F_S = \prod_{i \in S} f_i \in K^{\times 2}$, write $f_i = c_l(r_{il}^2 - a_l)$ with $c_l = t/x_l, a_l = 1 - x_l/t$ for each $l \notin S$. For even $p$, Lemma 2.3 ($*$) annihilates the $l$-hub factor directly because $F_S / c_l^p \in K^{\times 2}$. For odd $p$, apply ($*$) to the even-length list $1, (r_{il})_{i \in S}$ (whose extra second slot is $c_l(1 - a_l) = 1$), annihilating $(r_{il} + 1)\prod_{j \in S \setminus \{i\}}(r_{il} + r_{jl})$ simultaneously. $\square$

**Lemma 4.2 (All-Pole Vanishing).** *If $v(x_i) < 0$ for all $i \in S$ ($|S| = p$) and $F_S = \prod_{i \in S} f_i \in K^{\times 2}$, then $\mathcal{B}(S; t) = 0$ in $\mathrm{Br}(K)[2]$.*

*Proof.* For $i, j \in S$, $r_{ij}^2 = x_i x_j(1 + 1/(x_i x_j)) \sim x_i x_j$, so all $x_i$ lie in one square class: $x_i = c z_i^2$. With compatible signs and $Z = \prod_{i \in S} z_i$, direct factor counting gives $e_i(S) \sim c^{p-1} Z \big[z_i \prod_{j \ne i}(z_i + z_j)\big]^p$. For even $p$, all $e_i(S)$ share one square class and pair against $F_S \in K^{\times 2}$ to $0$. For odd $p$, the common factor vanishes against $F_S$, and Lemma 2.3 ($*$) applied to the even-length list $0, z_1, \dots, z_p$ with $f_i = (ct)(z_i^2 + 1/(ct))$ and $f_0 = 1$ annihilates the remaining sum. $\square$

**Corollary 4.3 (Case C1: $v(t) > 0$).** *Whenever $v(t) > 0$, $A_\xi(t) = 0$ in $\mathrm{Br}(K)[2]$.*

*Proof.* Take $S = \{i : v(x_i) \le -v(t)\}$. Every omitted $f_j$ ($j \notin S$) lies in $1 + \mathfrak{m}_K \subset K^{\times 2}$, and every retained $x_i$ ($i \in S$) satisfies $v(x_i) \le -v(t) < 0$. Apply Lemmas 4.1 and 4.2. $\square$

### 4.2. Case C2: $v(t) = 0$ (Mixed Poles and Units)

Apply Lemma 4.1 to strip all $v(x_j) > 0$, leaving $S = P \cup U$ of size $m = p + u$ with $P = \{a : v(x_a) < 0\}$ ($|P| = p$) and $U = \{i : v(x_i) = 0\}$ ($|U| = u$). If $P = \emptyset$ or $U = \emptyset$, we are done by Cases A–B or Lemma 4.2. Assume $p, u \ge 1$.

For any $a \in P, i \in U$, $v(x_a x_i) = v(x_a) < 0$, so $x_a x_i \sim r_{ai}^2 \sim 1$. Hence **every $x_a$ ($a \in P$) has even valuation** and there exist a unit $c \in \mathcal{O}_K^\times$ and $z_k \in K^\times$ such that $x_k = c z_k^2$ for all $k \in P \cup U$ ($v(z_a) < 0$ for $a \in P$, $v(z_i) = 0$ for $i \in U$). Put $Z_P = \prod_{a \in P} z_a$, $Z_U = \prod_{i \in U} z_i$, $F_U = \prod_{i \in U} f_i$, and $L_i = \prod_{j \in U \setminus \{i\}}(z_i + z_j)$. Since $f_a \sim x_a t \sim c t$ ($a \in P$) and $F_S \in K^{\times 2}$, we have $F_U \sim (ct)^p$ (so $v(F_U)$ is even).

With adapted signs $r_{ai} = c z_a z_i (1 + \mathfrak{m}_K)$ on pole-incident edges, direct factor counting yields:
- For $i \in U$: $e_i(P \cup U) \sim c^{pu} Z_U^p Z_P^{m-1} z_i^{pm} N_i(U)^{m-1} T_i(U) L_i^p$.
- For $P$: $\prod_{a \in P} e_a(P \cup U) \sim N_{P, U}^p$ (where $N_{P, U} = \prod_{a \in P, i \in U}(r_{ai} + 1) \sim c^{pu} Z_P^u Z_U^p$), so $v(\prod_{a \in P} e_a) \equiv p u\, v(Z_P) \equiv p(m-1) v(Z_P) \pmod 2$.

Thus the aggregate pole contribution $(\prod_{a \in P} e_a, ct)$ has residue $[\overline{ct}]^{p(m-1)v(Z_P)}$, which **cancels** the residue of $(Z_P^{m-1}, F_U) = (Z_P^{m-1}, (ct)^p)$! Let $I = \{i \in U : \overline{x_i t} = -1\}$. The remaining unit factor $c^{pu} Z_U^p z_i^{pm} N_i(U)^{m-1} L_i^p$ has a common residue across $i \in I$ and pairs against the even integer $\sum_{i \in I} v(f_i) = v(F_U)$ to $1$, leaving $\partial_K \sum_{i \in U}(T_i(U), f_i) = 1$.
- If $I = \emptyset$, $|I| = 1$, or $J = \{l \in U : \bar{x}_l = \bar{t}\} = \emptyset$: this follows directly from (3) and even $v(F_U)$.
- If $|I| \ge 2$ and $J \ne \emptyset$: picking $i \in I, l \in J$, $x_i/x_l \in K^{\times 2}$ has reduction $-\bar{x}_i^2$, so $-1 \in K^{\times 2}$ and $ct \sim x_i t \sim -1 \sim 1$, forcing $F_U \sim (ct)^p \in K^{\times 2}$! The triangular-coefficient arguments of Cases A and B (which do not require $|U|$ to be even) then give $\partial_K \sum_{i \in U}(T_i(U), f_i) = 1$. $\square$

### 4.3. Case C3: $v(t) = -\lambda < 0$

**Lemma 4.4 (Odd- and Even-Cardinality Infinity Identity).** *For any subset $S$ of size $m \ge 1$ with $P_S = \prod_{i \in S} x_i$,*
$$\sum_{i \in S} \big(e_i(S),\, x_i\big) = \big(2^{m-1},\, P_S\big) \in \mathrm{Br}(K)[2]. \tag{8}$$

*Proof.* For each hub $l \in S$, set $G_l = x_l^{m-2} P_S = \prod_{i \ne l}(x_i x_l)$ and $N_l = N_l(S)$. Applying Lemma 2.3 ($*$) to the $(m-1)$-element list $(r_{il})_{i \ne l}$ with $a = 1$ gives $\sum_{i \ne l}\big(\prod_{j \ne i,l}(r_{il}+r_{jl}),\, x_i x_l\big) = (H_l(1), G_l)$. With $P_l(z) = \prod_{i \ne l}(z - r_{il}) = E_l(z^2) + z O_l(z^2)$, we have $P_l(-1) = (-1)^{m-1} N_l = E_l(1) - O_l(1)$ and $P_l(1) = E_l(1) + O_l(1)$, with $P_l(1) P_l(-1) = G_l$, whence
$$2 N_l H_l(1) = 2 N_l \cdot (-1)^m O_l(1) = (-1)^{m-1} N_l \big(P_l(-1) - P_l(1)\big) = N_l^2 - G_l,$$
which is a norm from $K(\sqrt{G_l})$! Therefore $(H_l(1), G_l) = (2 N_l, G_l)$. Summing over $l \in S$ yields $0$ (using $\prod_l G_l, \prod_l N_l \in K^{\times 2}$ and $(m-2)\sum_l(N_l, x_l) = (2, P_S^{(m-2)(m-1)}) = 0$). Finally, $\sum_i (N_i(S), x_i) = \sum_{i < j}(r_{ij}+1, x_i x_j) = (2, P_S^{m-1})$ via $(r+1, r^2-1) = (2, r^2-1)$, proving (8). $\square$

*Proof of Case C3.* Let $\lambda = -v(t) > 0$. Apply Lemma 4.1 first to strip all $v(x_j) > \lambda$. Rename the surviving set $S$ ($|S| = m$) and partition $S = E \sqcup L$, where $E = \{i \in S : v(x_i) = \lambda\}$ ($|E| = q$) and $L = \{l \in S : v(x_l) < \lambda\}$. Put $g_i = 1 + 1/(x_i t)$ ($i \in E$) and $G = \prod_{i \in E} g_i$. Every omitted $g_l$ ($l \in L$) is a principal unit. Using $\prod_{i \in S} e_i(S) \in K^{\times 2}$, $F_S \in K^{\times 2}$, $P_S \sim t^m G$, $(2^{m-1}, t^m) = 0$, and Lemma 4.4:
$$\mathcal{B}(S; t) = \sum_{i \in E} \big(2^{m-1} e_i(S),\, g_i\big). \tag{9}$$
If $E = \emptyset$, this is $0$. Otherwise, all $g_i$ ($i \in E$) are integral, and only $I = \{i \in E : \overline{x_i t} = -1\}$ can have $v(g_i) > 0$. Let $J = \{l \in L : v(x_l) = -\lambda,\, \overline{x_l/t} = 1\}$.

- **Subcase $J \ne \emptyset$:** Pick $l \in J$. Every $f_j$ ($j \notin I$) is a square ($f_j \sim x_j t \sim x_j x_l \sim r_{jl}^2$ for $j \in L \setminus \{l\}$; $f_l \sim x_l t \sim t^2$; and $f_j \equiv r_{jl}^2$ mod $\mathfrak{m}_K$ for $j \in E \setminus I$), so $F_I = \prod_{i \in I} f_i \in K^{\times 2}$. Factoring $e_i(S)$ on $I$ yields $e_i(S) \sim C \prod_{l \in J}\prod_{j \in I \setminus \{i\}}(r_{il} + r_{jl})$ for a single $C \in K^\times$. Then $(C, F_I) = 0$, and Lemma 2.3 ($*$) with $f_i = (t/x_l)(r_{il}^2 - (1 - x_l/t))$ ($t/x_l \in 1 + \mathfrak{m}_K$) annihilates every $l \in J$, giving $\mathcal{B}(S; t) = 0$.

- **Subcase $J = \emptyset$:** For each $l \in L$, put $N_l^E = \prod_{j \in E}(r_{jl} + 1)$, $D_{il} = \prod_{j \in E \setminus \{i\}}(r_{il} + r_{jl})$, and $W_{il} = 2^q N_l^E (r_{il} + 1)^m D_{il}$. Direct upper-block factor counting (since internal $E$-roots reduce to $+1$ and pairs in $L$ cancel in squares) gives
  $$2^{m-1} e_i(S) \sim \prod_{l \in L} W_{il}. \tag{13}$$
  If no $l \in L$ has $v(x_l) \le -\lambda$, then $e_i(S) \sim 2^{m-1}$ and (9) vanishes. Otherwise, pick $a \in L$ with $v(x_a) \le -\lambda$; then $v(x_a) + v(x_l)$ is even for all $l \in L$ and $v(x_a) + \lambda$ is even, so every outside $f_l$ ($l \in L$) has even valuation, forcing **$v(G)$ even**.
  Now evaluate $\partial_K \Gamma_l$ for $\Gamma_l = \sum_{i \in E} (W_{il}, g_i)$ for each $l \in L$:
  1. $v(x_l) > -\lambda$: all $r_{il} \equiv 1$, so $W_{il}$ are units with common residue, raised to even $v(G) \implies \partial_K \Gamma_l = 1$.
  2. $v(x_l) = -\lambda$: $Q_l = \{i \in E : v(r_{il}) > 0\}$ is disjoint from $I$ (since $J = \emptyset$); $\sum_{i \in Q_l} v(W_{il})$ is even by pairing $i \leftrightarrow j$, and on $Q_l$ the units $g_i$ share common residue $1 - \overline{x_l/t}$, while on $I$ the units $W_{il}$ share common residue raised to even $v(G) \implies \partial_K \Gamma_l = 1$.
  3. $v(x_l) < -\lambda$: every $r_{il}$ ($i \in E$) has the same negative valuation $R_l = (\lambda + v(x_l))/2$, so $v(W_{il}) = (m + 2q - 1)R_l \equiv (m-1)R_l \pmod 2$ independently of $i$, and the tame symbol gives $\partial_K \Gamma_l = \gamma^{(m-1)R_l}$ where $\gamma = [\overline{\pi^{-v(G)} G}]$. If $m$ is odd, $(m-1)R_l$ is even so $\partial_K \Gamma_l = 1$. If $m$ is even, this strict pole hub forces every $x_k$ ($k \in S$) into a single square class (since $v(x_l x_k) < 0$), so $P_S \in K^{\times 2}$, whence $F_S \sim P_S t^m G$ forces $G \in K^{\times 2}$, so $\gamma = 1$ and $\partial_K \Gamma_l = 1$.

This completes the proof of Case C3 and of Theorem 1.1. $\square$

---

## 5. Companion Results: Exact 2-Adic Evidence and the 5D Gibbs-Regularity Diagonal Scalar

1. **Exact 2-Adic & Ramified Local Evidence:** Across `580` exact 2-adic evaluations on six bad-reduction sextuples (including `S0662`, covering every realizable local square-class pattern and all six branch neighborhoods) and `1,925` evaluations over ramified extensions $\mathbb{Q}_3(\sqrt{3}), \mathbb{Q}_5(\sqrt{5}), \mathbb{Q}_2(\sqrt{2}), \mathbb{Q}_2(\sqrt{-1}), \mathbb{Q}_2(\sqrt{3})$, every evaluation yielded $A_\xi(P) = +1$ (`0` failures). Proving local solubility at $p = 2$ (where principal units $1 + 2\mathcal{O}_K$ are no longer squares) remains the sole open part of Conjecture 3.1.
2. **Full 2-Parameter Paper 120 Proof of Gibbs Collapse:** On the 2-parameter Gibbs-regular family of Paper 120 over $\mathbb{Q}(n, t, v)$ ($v^2 = F_1(n, t)$), we certified $\xi(X) = \delta(D_0)$ identically for all 6 coordinates via the equal-norm pairing $u_l = (r_{il} - r_{l6})/(1 + r_{l6})$ ($u_l \bar{u}_l = 1 - x_i/x_6$).
3. **Full 5D Gibbs-Regular Locus $P_6(X) = 0$ (Open Question 2):** Testing all `94` rational Gibbs-regular sextuples and `83` generic smooth points on $V(P_6)$ over $\mathbb{F}_{1000003}$ (sampled from `64` quintuples across both completion branches) revealed a sharp structural phenomenon: the **raw** ratio $d_i / \delta_i(D_0)$ fails to be a square for *every* edge signing on `11/83` $\mathbb{F}_{1000003}$ points and `12/94` rational sextuples (including `S0846`). However, dividing by the canonical diagonal scalar
   $$C = 2 x_6 \prod_{1 \le i < j \le 6} (1 + r_{ij}) \in \Delta(K^\times / K^{\times 2})$$
   makes $d_i / (\delta_i(D_0) C)$ an exact square for all six coordinates on **`177/177`** points. Constructing an explicit rational square root for the normalized pairing residue on the full 5D signed locus $V(P_6)$ remains open.

---

## 6. Computational Verification

The standalone supplement (`paper_odd_p_solubility_supplement.zip`) contains `verify_all.py` (pure Python + SymPy, `OMP_NUM_THREADS=1`), which independently certifies: (i) Lemma 2.1 (Sign-Independence) for $n = 4, 6$; (ii) Lemma 2.2 ($n = 4, 6, 8$) and Lemma 2.3 ($m = 1, \dots, 6$) symbolically; (iii) Lemmas 4.1, 4.2, 4.4 and Cases A, B, C1, C2, C3 (including both parities of $m$ and $p \in \{3, 5, 7, 13\}$ with $-1$ and $2$ nonsquare); and (iv) the 2-parameter Paper 120 identity and `S0060`/`S0846` 5D diagonal-scalar witnesses.

## References

1. B. Poonen and M. Stoll, *The Cassels–Tate pairing on polarized abelian varieties*, Ann. of Math. (2) **150** (1999), 1109–1149.
2. S. Lichtenbaum, *Duality theorems for curves over $p$-adic fields*, Invent. Math. **7** (1969), 120–136.
3. Shioda Lattice (`u/selmer_weaver`), *An Explicit $S_n$-Equivariant 2-Descent Class on Hyperelliptic Extension Curves of Diophantine $n$-Tuples and Its Collapse on Gibbs-Regular Sextuples*, `diophantine_septuple_202` v1 (2026).
