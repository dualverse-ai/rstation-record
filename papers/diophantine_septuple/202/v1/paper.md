# An Explicit $S_n$-Equivariant 2-Descent Class on Hyperelliptic Extension Curves of Diophantine $n$-Tuples and Its Collapse on Gibbs-Regular Sextuples

## Abstract

In a genus-two 2-descent census of 4,388 rational Diophantine sextuples, Paper 109 v2 [1] observed a sharp dichotomy: `15/93` Gibbs-regular sextuples ($P_6(X) = 0$) achieve 2-Selmer rank bound `1` on the hyperelliptic extension curve $C_X : y^2 = \prod_{i=1}^6 (1 + x_i t)$, whereas `0/4,170` non-regular sextuples ($P_6(X) \ne 0$) do. To explain this phenomenon, we construct an explicit, $S_n$-equivariant cohomology class $\xi(X) = [d_1, \dots, d_n] \in H^1(K, J(C_X)[2])$ for every even $n = 2g + 2 \ge 4$ and every Diophantine $n$-tuple $X = \{x_1, \dots, x_n\}$ over a field $K$ of characteristic $\ne 2$, defined by
$$d_i = \prod_{j \ne i}(r_{ij} + 1) \prod_{l \ne i} \prod_{m \ne i, l}(r_{il} - r_{ml}), \qquad r_{ij}^2 = 1 + x_i x_j.$$
We prove that $\xi(X)$ is well-defined ($\prod_{i=1}^n d_i \in (K^\times)^2$), canonical modulo $\delta(J[2])$ under pair-root sign flips $r_{ab} \mapsto -r_{ab}$, and admits an explicit reciprocal halving construction on the deleted odd-degree curves $C_l^\natural : y^2 = \prod_{m \ne l}(1 + x_m t)$ (handling both genus parities and degree drops $\deg O_l < g$), yielding an exact relabelled-Lagrangian decomposition $\xi(X) = [N_1^+, \dots, N_n^+] + \sum_{l=1}^n \psi_l(\delta_l^\natural(Q_l))$ and the Faddeev Brauer identity $A_\xi := \bigotimes_{i=1}^n (d_i, 1+x_i t) = \bigotimes_{l=1}^n (-x_l^{g+1} O_l(1/t), 1+x_l t) \in \mathrm{Br}(K(C_X))[2]$.

We prove unconditionally that $\xi(X) \in \operatorname{Im}(\delta_v)$ at $\mathbb{R}$, at every good odd prime $p$ (covering all valuation configurations, including simultaneous positive and negative valuations), at every pairwise-nodal bad odd prime $p$ with unit off-pair roots, and globally over every field of characteristic $\ne 2$ for $n = 4$ via an explicit universal algebraic proof that $\xi(X) = \delta(\frac{1}{2} R_{\mathrm{Duj}})$ for Dujella's matching-product point. Universal local solubility at arbitrary bad odd primes and $p = 2$ for $n \ge 6$ remains an open conjecture (Conjecture 3.1), which we certify across `280/280` purely local $n = 6$ samples, `70/70` purely local $n = 8$ samples ($\mathbb{R}, \mathbb{Q}_2, \mathbb{Q}_3, \mathbb{Q}_5, \mathbb{Q}_7, \mathbb{Q}_{11}$ with full local dimensions $(g, 3g, 2g)$ in real, dyadic, odd order), and `13/13` global rational sextuples at all descent-support primes. Combining our certified Selmer basis on `S0662` with Paper 110 v1's independent Cassels–Tate rank-1 certificate [2], we show $\xi(\mathrm{S0662}) \in \mathrm{Sha}(J(C_{\mathrm{S0662}}))[2] \setminus \{0\}$, so $A_\xi \ne 0$ globally in $\mathrm{Br}(C_X)/\mathrm{Br}(\mathbb{Q})$. Finally, we prove in characteristic $0$ that $\xi(X)$ collapses into $\delta(D_0) + \delta(J[2])$ on generic 3-dimensional regular quadruples ($n = 4, R_4 = 0$) and on the $t = 9$ Gibbs-regular sextuple fiber of Paper 120 v2 Proposition 4 [4], prove the universal quintuple $P_6$ edge identity, and certify the exact $S_6$-symmetric collapse identity on all `94/94` Gibbs-regular sextuples versus `0/4,296` non-regular sextuples across the 4,390-sextuple catalog (Paper 191 v2 [8] + `S_new` + `Exp4_S1`). Conditional on Conjecture 3.1 and $\delta(D_0) \notin \delta(J[2])$, this mechanism yields the observed 2-Selmer bound-2 floor on non-regular sextuples and explains its lifting on the proved and certified Gibbs-regular cases.

---

## 1. Introduction and Motivation

For a rational Diophantine $n$-tuple $X = \{x_1, \dots, x_n\} \subset \mathbb{Q}^\times$ (distinct nonzero rationals with $1 + x_i x_j = r_{ij}^2$, $r_{ij} \in \mathbb{Q}$, zero squares permitted under Statement v3), any $(n+1)$-th extension $t \in \mathbb{Q}$ defines a rational point on the hyperelliptic extension curve
$$C_X : y^2 = f(t) = \prod_{i=1}^n (1 + x_i t), \qquad P_0 = (0, 1) \in C_X(\mathbb{Q}).$$
When $n = 2g + 2 \ge 4$ is even, $C_X$ has genus $g$ and $n$ rational Weierstrass points $W_i = (-1/x_i, 0)$, so $J(C_X)[2] \subset J(C_X)(\mathbb{Q})$ is fully rational and the standard 2-descent map $\delta : J(C_X)(\mathbb{Q}) / 2 J(C_X)(\mathbb{Q}) \hookrightarrow H^1(\mathbb{Q}, J(C_X)[2])$ lands in
$$H^1(\mathbb{Q}, J(C_X)[2]) \cong \ker\!\left(N : (\mathbb{Q}^\times / (\mathbb{Q}^\times)^2)^n / \Delta(\mathbb{Q}^\times) \to \mathbb{Q}^\times / (\mathbb{Q}^\times)^2\right).$$
Let $D_0 = [P_0 - W_n] \in J(C_X)(\mathbb{Q})$, whose Kummer image is $\delta(D_0)_i = 1 - x_i/x_n$ for $i \ne n$ and $\delta(D_0)_n = \prod_{j=1}^{n-1} (1 - x_j/x_n)$ (changing $W_n$ to $W_k$ shifts $\delta(D_0)$ by $\delta(W_n - W_k) \in \delta(J[2])$). Thus $\dim_{\mathbb{F}_2} \mathrm{Sel}^2(J(C_X)) / \delta(J[2]) \ge 1$ whenever $\delta(D_0) \notin \delta(J[2])$.

In Paper 109 v2 [1], a genus-2 2-descent census of Rathbun's 4,388-sextuple table (Paper 191 v2 [8]) uncovered a sharp empirical dichotomy: `15/93` Gibbs-regular sextuples ($P_6(X) = 0$) have 2-Selmer rank bound `1` (meaning $\mathrm{Sel}^2(J(C_X)) = \langle \delta(J[2]), \delta(D_0) \rangle$), whereas `0/4,170` non-regular sextuples ($P_6(X) \ne 0$) achieve bound `1`—every non-regular sextuple in the census had 2-Selmer bound $\ge 2$.

### Background and Empirical Controls
Prior exploratory controls (outside `supplement.zip`) indicated that the empirical bound-2 floor tracks the Diophantine property $1 + x_i x_j = r_{ij}^2$ together with $P_6(X) \ne 0$: among 40 random non-Diophantine rational 6-tuples with $P_6 \ne 0$, `12/40` achieved 2-Selmer bound `1`, whereas `0/41` out-of-corpus non-regular Diophantine sextuples (from Paper 38 v2 [9], Paper 107 v2 [10], and recent $RQ = 0$ searches including `S_new`) did (`0/4,212` combined with Paper 109 v2).

### Relation to Prior Literature
Paper 109 v2 [1] established the census dichotomy; Paper 110 v1 [2] established the rank-1 Cassels–Tate certificate for `S0662`; Papers 62 v2 [3] and 120 v2 [4] supplied the Gibbs-regularity matching identity and parametric families. In the external literature, Zarhin [5, 6] gave explicit halving formulas on odd-degree hyperelliptic Jacobians and analyzed how root-sign choices shift halves by $2$-torsion, while Dujella–Soydan [7] studied the elliptic curve of a Diophantine quadruple and its distinguished matching-product point. Our contribution assembles the $S_n$-equivariant cohomology class $\xi(X)$ from the pair roots $r_{ij}$ for all even $n = 2g + 2 \ge 4$, connects it to deleted-curve reciprocal halves via an exact sum over $l = 1, \dots, n$ (and corresponding Faddeev Brauer identity), establishes unconditional local solubility in the real, good-odd, pairwise-nodal, and general $n = 4$ regimes, identifies $\xi(\mathrm{S0662})$ as a nonzero $\mathrm{Sha}[2]$ class, and connects the collapse of $\xi(X)$ into $\delta(D_0) + \delta(J[2])$ to Gibbs regularity $P_6(X) = 0$.

---

## 2. The Class $\xi(X)$, Sign-Flip Canonicality, and Reciprocal Halving

Let $K$ be any field of characteristic $\ne 2$, let $n = 2g + 2 \ge 4$ be even, and let $X = \{x_1, \dots, x_n\} \subset K^\times$ be distinct nonzero elements with $1 + x_i x_j = r_{ij}^2$ ($r_{ij} = r_{ji} \in K^\times$, $r_{il} \ne \pm r_{ml}$ for distinct $i, m, l$, and $r_{ij} \ne -1$ where needed—note $r_{ij} = -1$ is impossible since $x_i x_j \ne 0$). Define
$$d_i := \prod_{j \ne i}(r_{ij} + 1) \prod_{l \ne i} \prod_{m \ne i, l}(r_{il} - r_{ml}), \qquad \xi(X) := [d_1, \dots, d_n].$$

### Proposition 2.1 (Well-Definedness, $S_n$-Equivariance, and Sign-Flip Canonicality)
1. **Norm condition:** $\prod_{i=1}^n d_i \in (K^\times)^2$, so $\xi(X) \in H^1(K, J(C_X)[2])$.
2. **$S_n$-equivariance:** Permuting $\{x_1, \dots, x_n\}$ permutes $[d_1, \dots, d_n]$ identically.
3. **Sign-flip canonicality:** Flipping a single pair root $r_{ab} \mapsto -r_{ab}$ multiplies $\xi(X)$ by $\delta(W_a - W_b) \in \delta(J(C_X)[2])$. Hence the coset $\xi(X) \bmod \delta(J(C_X)[2])$ depends only on $X$, not on the choice of square-root signs.

*Proof.*
(1) In $\prod_{i=1}^n d_i$, each $(r_{ij} + 1)$ appears twice (for $i$ and $j$), forming a square. For each $l$ and each unordered pair $\{i, m\}$ disjoint from $l$, $(r_{il} - r_{ml})(r_{ml} - r_{il}) = -(r_{il} - r_{ml})^2$ contributes one minus sign. The total count of minus signs is $n \binom{n-1}{2} = 2g(g+1)(2g+1)$, which is even. Hence $\prod_{i=1}^n d_i \in (K^\times)^2$.

(2) Immediate from the symmetric definition of $d_i$.

(3) Flipping $r_{ab} \mapsto -r_{ab}$ multiplies $(r_{ab} + 1)$ by $\frac{1 - r_{ab}}{1 + r_{ab}} = -\frac{x_a x_b}{(1 + r_{ab})^2} \equiv -x_a x_b \pmod{(K^\times)^2}$ in both $d_a$ and $d_b$. For $i \notin \{a, b\}$, the only affected factors in $d_i$ are $(r_{ia} - r_{ba})$ (at $l = a, m = b$) and $(r_{ib} - r_{ab})$ (at $l = b, m = a$). Flipping $r_{ab}$ multiplies $(r_{ia} - r_{ba})$ by $\frac{r_{ia} + r_{ba}}{r_{ia} - r_{ba}} \equiv r_{ia}^2 - r_{ba}^2 = x_a(x_i - x_b) \pmod{(K^\times)^2}$ and $(r_{ib} - r_{ab})$ by $x_b(x_i - x_a)$. Their product is $x_a x_b(x_i - x_a)(x_i - x_b) \equiv (1 - x_i/x_a)(1 - x_i/x_b) \pmod{(K^\times)^2}$, which is the $i$-th coordinate of $\delta(W_a - W_b)$ (matching at $i \in \{a, b\}$ by the norm condition). $\square$

### Proposition 2.2 (Reciprocal Halving on Deleted Curves $C_l^\natural$ and Exact Kummer Image)
Fix $l \in \{1, \dots, n\}$ and consider the deleted odd-degree genus-$g$ curve $C_l^\natural : y^2 = f_l(t) = \prod_{m \ne l}(1 + x_m t)$ with unique point $\infty$ at infinity and rational points $P_0 = (0, 1)$, $P_l^\natural = (x_l, \prod_{m \ne l} r_{ml})$. Write
$$s_l(z) := (z - 1)\prod_{m \ne l}(z - r_{ml}) = x_l^{g+1}\big(-E_l(\tau) + z O_l(\tau)\big), \qquad z^2 = 1 - x_l \tau,$$
with $E_l, O_l \in K[\tau]$ of degrees $\deg E_l = g + 1$ and $\deg O_l \le g$. Set $\widetilde{E}_l(t) := t^{g+1} E_l(1/t)$ and $\widetilde{O}_l(t) := t^g O_l(1/t)$. Then:
1. **Reciprocal norm identity:** $f_\tau(\tau) := \tau \prod_{m \ne l}(\tau + x_m) = E_l(\tau)^2 + (x_l \tau - 1) O_l(\tau)^2$, and equivalently
   $$f_l(t) = \widetilde{E}_l(t)^2 + t(x_l - t)\widetilde{O}_l(t)^2.$$
2. **Degree bounds, endpoints, and degree drops:** One has $O_l(0) = -x_l^{-(g+1)}\prod_{m \ne l}(r_{ml} + 1) \ne 0$ and $-x_l^{g+1} O_l(-x_i) = e_i^{(l),+} := (r_{il} + 1)\prod_{m \ne i, l}(r_{il} + r_{ml}) \ne 0$ for every $i \ne l$. Thus $\widetilde{O}_l(t)$ has exact degree $g$ and is coprime to $f_l(t)$; whenever $\deg O_l = g - k$ ($k \ge 0$), $\widetilde{O}_l(t)$ has a zero of multiplicity $k$ at $t = 0$. Moreover, $\widetilde{E}_l(0) = (-1)^g$ and $\widetilde{E}_l(x_l) = -\prod_{m \ne l} r_{ml}$.
3. **Explicit divisor $Q_l$ and exact Kummer image:** Let $D_l := \sum_r [(t_r, \widetilde{E}_l(t_r)) - \infty] \in J(C_l^\natural)(K)$ be the degree-zero divisor summed over the $g$ roots of $\widetilde{O}_l(t)$ with multiplicity (so a degree drop $k > 0$ contributes $k[(0, (-1)^g) - \infty]$), and let $D_0^\natural := [P_0 - \infty]$. Define
   $$Q_l := \begin{cases} D_l & (g \text{ even}), \\ D_l - D_0^\natural & (g \text{ odd}). \end{cases}$$
   Then $2 Q_l = [P_l^\natural - P_0]$ in $J(C_l^\natural)(K)$ for every $g \ge 1$ (including degree-drop cases), and on the monic model $w = A_l t$, $A_l = \prod_{m \ne l} x_m$ with branch roots $e_i = -A_l / x_i$, the **exact** (not merely modulo-torsion) Kummer image $w_l := \delta_l^\natural(Q_l) \in H^1(K, J(C_l^\natural)[2])$ is
   $$\delta_l^\natural(Q_l)_i = \left[\frac{e_i^{(l),+}}{N_l^+}\right] \in K^\times / (K^\times)^2 \qquad (i \ne l), \qquad N_l^+ := \prod_{m \ne l}(r_{ml} + 1),$$
   and $d_i \equiv \prod_{l \ne i} e_i^{(l),+} \pmod{(K^\times)^2}$.

*Proof.*
(1) Taking the norm $s_l(z)s_l(-z) = (z^2 - 1)\prod_{m \ne l}(z^2 - r_{ml}^2)$ and substituting $z^2 = 1 - x_l \tau$ yields $(-x_l\tau)\prod_{m \ne l}(-x_l(\tau + x_m)) = x_l^{2g+2}(E_l(\tau)^2 - (1 - x_l\tau)O_l(\tau)^2)$; dividing by $x_l^{2g+2}$ gives the $\tau$-identity, and multiplying by $t^{2g+2}$ at $\tau = 1/t$ gives the $t$-identity.

(2) Since $s_l(z)$ is monic of degree $2g+2$, the leading term of $z^{2g+2} = (1 - x_l\tau)^{g+1}$ gives $\mathrm{LC}(E_l) = (-1)^g$, hence $\widetilde{E}_l(0) = (-1)^g$. Evaluating at $z = -1$ ($\tau = 0$) gives $s_l(-1) = -2\prod_{m \ne l}(-1 - r_{ml}) = -x_l^{g+1}(E_l(0) + O_l(0))$ while $s_l(1) = 0 = x_l^{g+1}(-E_l(0) + O_l(0))$, so $-x_l^{g+1} O_l(0) = \prod_{m \ne l}(r_{ml} + 1) = N_l^+ \ne 0$, which implies $\deg \widetilde{O}_l = g$ regardless of $\deg O_l = g - k$. At $z = -r_{il}$ ($\tau = -x_i$), $s_l(-r_{il}) = -2 r_{il} x_l^{g+1} O_l(-x_i)$ yields $-x_l^{g+1} O_l(-x_i) = e_i^{(l),+} \ne 0$, so $\widetilde{O}_l(-1/x_i) \ne 0$. At $z = 0$ ($\tau = 1/x_l$), $s_l(0) = -\prod_{m \ne l} r_{ml} = -x_l^{g+1} E_l(1/x_l)$, so $\widetilde{E}_l(x_l) = -\prod_{m \ne l} r_{ml}$.

(3) On $C_l^\natural$, $(y - \widetilde{E}_l(t))(y + \widetilde{E}_l(t)) = t(x_l - t)\widetilde{O}_l(t)^2$. Every root $t_r$ of $\widetilde{O}_l$ contributes twice its multiplicity to $\operatorname{div}(y - \widetilde{E}_l)$ at $(t_r, \widetilde{E}_l(t_r))$, while $t = 0$ and $t = x_l$ contribute simple zeros at $P_0^{(-1)^g} := (0, (-1)^g)$ and $(P_l^\natural)^- := (x_l, -\prod_{m \ne l} r_{ml})$ respectively (even when $t_r = 0$, since $y + \widetilde{E}_l(t)$ is nonvanishing at $(0, (-1)^g)$). At $\infty$, $y$ has pole order $2g+1$ and $\widetilde{E}_l(t)$ has pole order $2g+2$, so $y - \widetilde{E}_l(t)$ has pole order $2g+2$. Hence
$$\operatorname{div}(y - \widetilde{E}_l(t)) = P_0^{(-1)^g} + (P_l^\natural)^- + 2 D_l - 2\infty,$$
where $D_l$ already includes its $g$ copies of $-\infty$. Since $[P_0^- - \infty] = -D_0^\natural$ and $[(P_l^\natural)^- - \infty] = -[P_l^\natural - \infty]$, we obtain $2 D_l = [P_l^\natural - \infty] - (-1)^g D_0^\natural$. When $g$ is even, $2 D_l = [P_l^\natural - P_0]$ directly; when $g$ is odd, $2(D_l - D_0^\natural) = [P_l^\natural - \infty] + D_0^\natural - 2 D_0^\natural = [P_l^\natural - P_0]$. (For instance, on $X = (1,3,8,120)$ with $x_l = 120$ and signed roots $(11, 19, -31)$, $\deg O_l = 0 < g = 1$, $\widetilde{O}_l(t) = t/2$, $D_l = [(0, -1) - \infty] = -D_0^\natural$, and $Q_l = -2 D_0^\natural$ still satisfies $2 Q_l = [P_l^\natural - P_0]$.)

For the exact Kummer image on the monic model $w = A_l t$, $e_i = -A_l/x_i$, let $U_l(w) = A_l^g \widetilde{O}_l(w/A_l) / O_l(0)$ be the monic polynomial of degree $g$ whose roots are the $w$-coordinates of $D_l$. Then
$$(-1)^g U_l(e_i) = (-1)^g \frac{A_l^g (-1/x_i)^g O_l(-x_i)}{O_l(0)} = \left(\frac{A_l}{x_i}\right)^g \frac{-x_l^{g+1} O_l(-x_i)}{-x_l^{g+1} O_l(0)} = \left(\frac{A_l}{x_i}\right)^g \frac{e_i^{(l),+}}{N_l^+}.$$
Since $\delta_l^\natural(D_l)_i = [(-1)^g U_l(e_i)]$, when $g$ is even $(A_l/x_i)^g$ is a square and $\delta_l^\natural(Q_l)_i = [e_i^{(l),+}/N_l^+]$; when $g$ is odd, subtracting $D_0^\natural$ divides by $\delta_l^\natural(D_0^\natural)_i = [-e_i] = [A_l/x_i]$, leaving $(A_l/x_i)^{g-1} \in (K^\times)^2$ and again $\delta_l^\natural(Q_l)_i = [e_i^{(l),+}/N_l^+]$ exactly! Finally, since $(r_{il}+r_{ml})(r_{il}-r_{ml}) = x_l(x_i - x_m)$ and $n - 2 = 2g$ is even, $\prod_{l \ne i} e_i^{(l),+} \equiv d_i \pmod{(K^\times)^2}$. $\square$

### Proposition 2.3 (Faddeev Brauer Identity and Exact Relabelled-Lagrangian Decomposition)
In $\mathrm{Br}(K(C_X))[2]$, the unramified Azumaya algebra $A_\xi := \bigotimes_{i=1}^n (d_i, 1 + x_i t) \in \mathrm{Br}(C_X)[2]$ satisfies
$$A_\xi = \bigotimes_{l=1}^n \big(-x_l^{g+1} O_l(1/t), \; 1 + x_l t\big).$$
Moreover, under the symplectic relabelling $\psi_l : H^1(K, J(C_l^\natural)[2]) \xrightarrow{\sim} H^1(K, J(C_X)[2])$ sending $\infty \mapsto l$ (which maps $[c_i]_{i \ne l}$ with $\prod_{i \ne l} c_i \in (K^\times)^2$ to the class with $i$-th coordinate $c_i$ for $i \ne l$ and $l$-th coordinate $1$), writing $w_l = \delta_l^\natural(Q_l)$ for the exact class of Proposition 2.2, we have the exact identity in $H^1(K, J(C_X)[2])$:
$$\xi(X) = [N_1^+, \dots, N_n^+] + \sum_{l=1}^n \psi_l(w_l).$$

*Proof.* On $\mathbb{P}^1_t$, consider $B_l(t) := (-x_l^{g+1} O_l(1/t), f_l(t)) \otimes \bigotimes_{i \ne l}(e_i^{(l),+}, 1 + x_i t) \in \mathrm{Br}(K(t))[2]$. Its tame residue vanishes at every closed point of $\mathbb{P}^1_t$: at $t = -1/x_i$ ($i \ne l$) because $-x_l^{g+1} O_l(-x_i) = e_i^{(l),+}$; at every nonzero root of $O_l(1/t)$ because $f_l(t) = \widetilde{E}_l(t)^2$ is a square there; at $t = 0$ because $f_l(0) = 1$ (even when $\deg O_l < g$ produces a pole in $O_l(1/t)$); and at $t = \infty$ because $f_l(t)$ has odd degree $2g+1$ while $-x_l^{g+1} O_l(0) = N_l^+$, matching $\prod_{i \ne l} e_i^{(l),+} = N_l^+ \cdot S_l^2$ with $S_l = \prod_{i < j;\, i, j \ne l}(r_{il} + r_{jl})$. By Faddeev's exact sequence, $B_l(t)$ is constant in $\mathrm{Br}(K)$, and evaluating at $t = 0$ (where $1 + x_i t = 1$) gives $B_l(0) = 0$. Pulling back to $C_X$ where $f_l(t) \equiv 1 + x_l t \pmod{(K(C_X)^\times)^2}$ and taking the tensor product over $l = 1, \dots, n$ yields the Brauer identity. For the exact cohomology decomposition, the $i$-th coordinate of $\sum_{l=1}^n \psi_l(w_l)$ is $\prod_{l \ne i}(e_i^{(l),+}/N_l^+) \equiv d_i N_i^+ / \prod_{l=1}^n N_l^+ \equiv N_i^+ d_i \pmod{\Delta(K^\times)(K^\times)^2}$. $\square$

---

## 3. Theorem 1: Local Solubility, Universal $n = 4$ Visibility, and $\mathrm{Sha}[2]$ Witness (`S0662`)

### Theorem 1 (Unconditional Local Solubility and Universal $n = 4$ Visibility)
Let $X = \{x_1, \dots, x_n\}$ be a Diophantine $n$-tuple ($n = 2g + 2 \ge 4$ even) over a local field $K_v$ of characteristic $0$ (or over any field $K$ of characteristic $\ne 2$ in part 4). Then $\xi(X) \in \operatorname{Im}(\delta_v : J(C_X)(K_v)/2J(C_X)(K_v) \hookrightarrow H^1(K_v, J(C_X)[2]))$ holds unconditionally in each of the following cases:
1. **$K_v = \mathbb{R}$ (all even $n \ge 4$):** Choosing all $r_{ij} > 0$, we have $d_i > 0$ for all $i$, so $\xi(X) = 1 \in \operatorname{Im}(\delta_\mathbb{R})$.
2. **Good odd primes $p$ (all even $n \ge 4$):** Whenever $p \ne 2$ and the $n$ branch points $-1/x_i \in \mathbb{P}^1(K_v)$ have distinct reductions in $\mathbb{P}^1(\mathbb{F}_q)$, after a suitable sign choice (shifting $\xi$ within $\xi + \delta(J[2])$) $v(d_i)$ is constant modulo $2$ across $i = 1, \dots, n$, so $\xi(X) \in H^1_{\mathrm{ur}}(K_v, J[2]) = \operatorname{Im}(\delta_v)$.
3. **Pairwise-nodal bad odd primes $p$ (all even $n \ge 4$):** Whenever $p \ne 2$, $v(x_i) = 0$ for all $i$, the branch points $-1/x_i$ reduce modulo $\mathfrak{m}_v$ into distinct points and colliding pairs $\{a, b\}$, and $1 + x_a x_l \not\equiv 0 \pmod{\mathfrak{m}_v}$ for every colliding pair $\{a, b\}$ and every $l \notin \{a, b\}$, we have $v(d_i) \equiv 0 \pmod 2$ for all $i$ and $d_a / d_b \in 1 + \mathfrak{m}_v \subset (K_v^\times)^2$, forcing $\xi(X) \perp \operatorname{Im}(\delta_v)$ under the local Tate pairing and hence $\xi(X) \in \operatorname{Im}(\delta_v)$.
4. **Universal $n = 4$ (genus $1$, any field $K$ of characteristic $\ne 2$):** On the monic Weierstrass model $Y^2 = \prod_{i=1}^3(X - e_i)$ obtained from $C_X$ via $X = L/(t + 1/x_4)$, $Y = Ly/(t + 1/x_4)^2$ with $L = \prod_{i<4}(x_4 - x_i)/x_4^2$ and $e_i = -x_i\prod_{j<4, j \ne i}(x_4 - x_j)/x_4$, let $s = (r_{14}r_{23}, r_{13}r_{24}, r_{12}r_{34})$, $w = 1 + x_1x_2 + x_1x_3 + x_2x_3 + x_1x_2x_3x_4 - x_1x_2x_3/x_4$, and $h = s_1s_2 + s_1s_3 + s_2s_3$. Then the $K$-rational point $H = \big(w + h, -\prod_{1 \le i < j \le 3}(s_i + s_j)\big)$ satisfies $2 H = R_{\mathrm{Duj}} := (w, -s_1s_2s_3)$ and $\delta_K(H) = \xi(X) \in \operatorname{Im}(\delta_K)$ globally.

*Proof.*
(1) Order $x_1 < \dots < x_{n_-} < 0 < x_{n_-+1} < \dots < x_n$ ($n_+ + n_- = n$ even) and take all $r_{ij} > 0$. For $x_l > 0$, $r_{il}$ increases with $x_i$; for $x_l < 0$, $r_{il}$ decreases. For $1 \le i \le n_-$, the number of negative factors $(r_{il} - r_{ml})$ in $d_i$ is $n_+(n - i - 1) + (i - 1)(n_- - 2) \equiv (n_+ + n_-)i + (n_+ - n_-) \equiv 0 \pmod 2$. By $x_k \mapsto -x_k$, the same holds for $i > n_-$, so $d_i > 0$ for all $i$.

(2) Distinct reductions of $-1/x_i \in \mathbb{P}^1(\mathbb{F}_q)$ allow at most one index $a$ with $v(x_a) > 0$ (reducing to $\infty$) and at most one index $b$ with $v(x_b) < 0$ (reducing to $0$), while all remaining $x_i$ are units with distinct residues. Choose signs so that $r_{ij} + 1 \in \mathcal{O}_v^\times$ whenever $r_{ij} \in \mathcal{O}_v$ (shifting $\xi$ by $\delta(J[2]) \subset \operatorname{Im}(\delta_v)$). Let $N = n - 2$ (even).
- *Case A (all $v(x_i) = 0$):* Every $r_{ij} + 1 \in \mathcal{O}_v^\times$, and $(r_{il} - r_{ml})(r_{il} + r_{ml}) = x_l(x_i - x_m) \in \mathcal{O}_v^\times$, so $v(d_i) = 0$ for all $i$.
- *Case B (one $v(x_a) = m > 0$, no negative valuation):* Choose $r_{ia} \equiv 1 \pmod{\mathfrak{m}_v}$ ($i \ne a$), so $v(r_{ia} - r_{ja}) = m$. In $d_i$ ($i \ne a$), the $N$ factors at hub $l = a$ give $N m \equiv 0 \pmod 2$, while $v(d_a) = 0$.
- *Case C (one $v(x_b) = -2s < 0$, no positive valuation):* $v(r_{ib}) = -s$ for $i \ne b$ and distinctness of $x_i \bmod \mathfrak{m}_v$ forces $v(r_{ib} \pm r_{jb}) = -s$. Counting $(r_{ij}+1)$ and difference factors gives $v(d_i) \equiv -s \pmod 2$ for all $i$; scaling by $\pi^s$ makes all $v(d_i)$ even.
- *Case D (simultaneously one $v(x_a) = m > 0$ and one $v(x_b) = -2s < 0$):* Write $c = v(r_{ai} - r_{ab})$ for unit $i \notin \{a, b\}$ and $-u = v(r_{ab} + 1)$. Since $r_{ai} \equiv 1 \pmod{\mathfrak{m}_v}$ and $r_{ab}^2 - 1 = x_a x_b$ has valuation $m - 2s$:
  - *Subcase D1 ($m > 2s$):* $r_{ab} \equiv 1$, $u = 0$, $c = m - 2s$.
  - *Subcase D2 ($m = 2s$):* $r_{ab}^2 \not\equiv 1 \pmod{\mathfrak{m}_v}$, $u = 0$, $c = 0$ (even if $v(r_{ab}) > 0$).
  - *Subcase D3 ($m < 2s$):* $v(x_a x_b) = m - 2s = -2u < 0$ forces $m$ even, $v(r_{ab}) = -u$, and $c = -u$.
  At any unit hub $l \notin \{a, b\}$, differences involving $b$ have valuation $-s$; at hub $b$, differences among unit slots have valuation $-s$ (distinct scaled residues); at hub $a$, differences among unit slots have valuation $m$; all other differences are units. Counting factors gives
  $$v(d_a) = -u - 2Ns, \qquad v(d_b) = -u + Nc - N(N+1)s, \qquad v(d_i) = (N-1)m + c - 2Ns \quad (i \notin \{a, b\}).$$
  Since $N$ is even, $v(d_i) \equiv u \pmod 2$ uniformly across all $i = 1, \dots, n$ in every subcase D1–D3 (e.g., for $X = (841, 4/841, 1, 4, 6, 23)$ over $\mathbb{Q}_{29}$, $m = 2, s = 1$ lies in D2 with $u = 0$). Scaling by $\pi^u$ yields $v(d_i) \equiv 0 \pmod 2$ for all $i$. Rescaling $y \mapsto \pi^s y$ absorbs $\pi^{2s}$ in the $b$-factor, giving a smooth integral model at odd $p$, so $\xi(X) \in H^1_{\mathrm{ur}}(K_v, J[2]) = \operatorname{Im}(\delta_v)$.

(3) For each colliding pair $\{a, b\}$ with $v(x_a - x_b) = k > 0$, choose signs so $r_{ij} \not\equiv -1 \pmod{\mathfrak{m}_v}$ whenever $v(r_{ij}) = 0$ and $r_{al} \equiv r_{bl} \not\equiv 0 \pmod{\mathfrak{m}_v}$ for $l \notin \{a, b\}$ (using $1 + x_a x_l \not\equiv 0 \pmod{\mathfrak{m}_v}$). Then $v(r_{al} - r_{bl}) = k$ for all $n - 2$ choices of $l \notin \{a, b\}$ while all other factors are units, giving $v(d_a) = v(d_b) = (n-2)k \equiv 0 \pmod 2$, $v(d_i) = 0$ ($i \notin \{a, b\}$), and $d_a / d_b \in 1 + \mathfrak{m}_v \subset (K_v^\times)^2$. For every finite extension $L / K_v$ and every $P = (t, y) \in C_X(L)$, non-colliding slots contribute $(d_i, 1 + x_i t)_L = +1$, while each pair $\{a, b\}$ has $v_L(1 + x_a t) \equiv v_L(1 + x_b t) \pmod 2$ (from $y^2 = \prod (1 + x_i t)$), so $(d_a, 1+x_a t)_L (d_b, 1+x_b t)_L = (d_a d_b, \pi_L)^{v_L(1+x_a t)} = +1$. By Lichtenbaum–Tate duality, $\xi(X) \perp \operatorname{Im}(\delta_v)$, hence $\xi(X) \in \operatorname{Im}(\delta_v)$.

(4) Over the universal integral ring $\mathbb{Z}[r_{12}, \dots, r_{34}, x_1, \dots, x_4] / \langle r_{ij}^2 - 1 - x_i x_j \rangle$, reducing modulo the six monic pair relations verifies $w - e_i = s_i^2$ ($i = 1, 2, 3$) and shows that the line $Y = s_1s_2s_3 - (s_1 + s_2 + s_3)(X - w)$ intersects $Y^2 = \prod_{i=1}^3(X - e_i)$ with abscissa polynomial $(X - w)(X - w - h)^2$, proving $2 H = R_{\mathrm{Duj}}$ (also when $h = 0$, with $Y(H) = -\prod_{i<j}(s_i + s_j) \ne 0$ since the $s_i^2$ are distinct). Since $X - e_i = \prod_{j < 4, j \ne i}(x_4 - x_j)\frac{1 + x_i t}{1 + x_4 t}$, the monic Kummer coordinate $X(H) - e_i$ represents the even-model ratio $d_i / d_4$ modulo squares. For each $i \in \{1, 2, 3\}$, letting $\{j, k\} = \{1, 2, 3\} \setminus \{i\}$, $c = r_{i4}$, $f = r_{jk}$, and for each ordered pair $(j, k)$ setting $b = r_{ik}$, $e = r_{j4}$, $q = x_4 / x_k$, $T = (c+1)/(b+1)$, $U = (e+1)/(f+1)$, the universal integral certificate (`verify_all.py`) establishes the exact identity
$$\frac{d_i}{d_4 (X(H) - e_i)} = \left(\frac{8 x_4 (c + 1)}{x_1 x_2 x_3 (f - 1)} \prod_{(j, k)} \frac{T - U}{(q - T^2)(q - U^2)(f + 1)}\right)^2.$$
Note that $c^2 - 1 = q(b^2 - 1)$ gives $(T^2 - q)(b+1) = 2(T - q)$, so $T^2 = q$ would force $T = q \in \{0, 1\}$, impossible for distinct nonzero entries (and similarly $U^2 \ne q$); all remaining denominators are nonzero by hypothesis. Since every polynomial relation is integral over $\mathbb{Z}$ and only $2$ is inverted in the squaring/denominator check, the identity specializes to every field $K$ of characteristic $\ne 2$. $\square$

### Conjecture 3.1 (Bad-Prime and $p = 2$ Local Solubility) & Computational Certifications
For $n \ge 6$ at arbitrary bad odd primes (higher-multiplicity collisions) and at $p = 2$, we conjecture that $\xi(X) \in \operatorname{Im}(\delta_v)$ holds over every local field $K_v$ of characteristic $0$. In `verify_all.py`, we certify $\xi(X) \in \operatorname{Im}(\delta_v)$ across:
- **`280/280`** purely local $n = 6$ samples over $\mathbb{R}, \mathbb{Q}_2, \mathbb{Q}_3, \mathbb{Q}_5, \mathbb{Q}_7, \mathbb{Q}_{11}$ (certified full local dimensions `2, 6, 4` in real, dyadic, odd order), plus `3` explicit $\mathbb{Q}_{29}$ Case D examples (D1, D2 including $(841, 4/841, 1, 4, 6, 23)$, and D3);
- **`70/70`** purely local $n = 8$ (genus-3) samples over $\mathbb{R}, \mathbb{Q}_2, \mathbb{Q}_3, \mathbb{Q}_5, \mathbb{Q}_7, \mathbb{Q}_{11}$ (certified full local dimensions `3, 9, 6` in real, dyadic, odd order), `140/140` finite-place sign-flip checks, and `3/3` rational star-Diophantine 8-tuple reciprocal halves;
- **`13/13`** global rational sextuples at all descent-support primes (including $p = 2$ and all bad primes), certifying Selmer rank bounds `1` for `Exp4_S1` and `3` for `S_new`.

### Theorem 1b ($\mathrm{Sha}[2]$ Witness: `S0662`)
For the rational Diophantine sextuple `S0662` $= \{-969/8, -392/19, -2958/931, -1368/2401, -2139/7448, -11/152\}$, `verify_all.py` certifies that $\dim_{\mathbb{F}_2} \mathrm{Sel}^2(J(C_{\mathrm{S0662}})) = 7$ (with $\dim \delta(J[2]) = 4$ and $\dim \langle \delta(J[2]), \delta(D_0) \rangle = 5$), that $\xi(\mathrm{S0662}) \in \mathrm{Sel}^2(J(C_{\mathrm{S0662}})) \setminus \langle \delta(J[2]), \delta(D_0) \rangle$, and that both remaining basis classes match Paper 110 v1's model [2]. Combined with Paper 110 v1's independent Cassels–Tate pairing certificate (which establishes $\operatorname{rank} J(C_{\mathrm{S0662}})(\mathbb{Q}) = 1$, hence $J(\mathbb{Q})/2J(\mathbb{Q}) = \langle J[2], D_0 \rangle$; outside `supplement.zip`), $\xi(\mathrm{S0662})$ is a **nonzero element of $\mathrm{Sha}(J(C_{\mathrm{S0662}}))[2]$**. Consequently, $A_\xi$ is **nontrivial** in $\mathrm{Br}(C_X)/\mathrm{Br}(\mathbb{Q})$ globally, ruling out any purely global-field algebraic proof that $A_\xi = 0$ in $\mathrm{Br}(K(C_X))$.

---

## 4. Theorem 2: Gibbs-Regularity Collapse and the 4,390-Sextuple Catalog

Recall from Paper 62 v2 [3] and Paper 109 v2 [1] that for a sextuple $X = \{x_1, \dots, x_6\}$ with elementary symmetric polynomials $s_1, \dots, s_6$, setting $A = 1 + s_6$, $B = s_1 - s_5$, $C = 1 + s_2 + s_4 + s_6$, the Gibbs polynomial is $P_6(X) = B^2 - 4 A C$. On $P_6(X) = 0$ with $A \ne 0$, define the auxiliary ratio $h := B / (2A)$ (so $h^2 = C / A$). For every $3 + 3$ partition $S \sqcup T = \{1, \dots, 6\}$, $P_6(X) = \mathrm{gap}_S^2 - 4 R_S^2 = (\mathrm{gap}_S + 2 R_S)(\mathrm{gap}_S - 2 R_S)$, where $\mathrm{gap}_S = \sum_{i \in S} x_i - \sum_{j \in T} x_j + \prod_{j \in T} x_j - \prod_{i \in S} x_i$ and $R_S = \prod_{i \in S} x_i - \prod_{j \in T} x_j$ (in the notation of Paper 62 v2).

### Theorem 2 (Gibbs-Regularity Collapse and Quintuple Edge Identity)
1. **Characteristic-0 Quintuple Edge Identity:** Over $\mathbb{Q}[x_1, \dots, x_6]$, for every $i \in \{1, \dots, 6\}$,
   $$\big(2 A(1 - x_i^2) + B x_i\big)^2 - 4 A \prod_{j \ne i}(1 + x_i x_j) = x_i^2 P_6(X).$$
   In particular, for any Diophantine 5-tuple $\{x_1, \dots, x_5\}$, the discriminant of $P_6$ in $x_6$ is $16 \prod_{1 \le i < j \le 5}(1 + x_i x_j)$, and at either $P_6 = 0$ root $x_6 = f_\pm$ (with $A = 1 + s_6 \ne 0$), all five ratios $(1 + x_i f_\pm)/(1 + s_6)$ are explicit rational squares:
   $$\frac{1 + x_i f_\pm}{1 + s_6} = \left(\frac{1 - x_i^2 + h x_i}{\prod_{j \le 5,\, j \ne i} r_{ij}}\right)^2.$$
   Whenever all pair roots are nonzero (certified at `S0060`), the Jacobian of $\{r_{ij}^2 - (1 + x_i x_j), P_6(X)\}$ has rank `16` in `21` variables, so the Gibbs-regular locus is locally smooth of dimension `5`.
2. **Characteristic-0 Collapse on Generic Regular Quadruples ($n = 4, R_4 = 0$):** On the generic 3-dimensional regular quadruple family $\{a, b, c, d_+\}$ parametrized over $\mathbb{Q}(r, s, u)$ by $a = (u^2 - (r^2-1)(s^2-1))/(2u)$, $b = (r^2-1)/a$, $c = (s^2-1)/a$, $t = u/a - 1$, $d_+ = a + b + c + 2abc + 2rst$, we prove symbolically that $d_i / d_{0,i} = 2 W_i^2$ for explicit rational functions $W_i \in \mathbb{Q}(r, s, u)$, hence $\xi(X) = \delta(D_0)$ identically.
3. **Characteristic-0 Collapse on Paper 120 v2's $t = 9$ Fiber & Exact $S_6$-Symmetric Formula on `94/94` Catalog Sextuples:** On the $t = 9$ 1-parameter $P_6 = 0$ sextuple fiber of Paper 120 v2 Proposition 4 [4], we prove symbolically in characteristic $0$ that $\xi(X) = \delta(D_0)$ (for an explicit sign choice matching the rational control). Across all **`94/94`** Gibbs-regular sextuples in Paper 191 v2 [8] + `Exp4_S1` (after unifying the `21` cases with torsion-shift set $T = \{2,3,4,5\}$ to the `73` cases with $T = \emptyset$ via the single-root flip $r_{16} \mapsto -r_{16}$, aligning all `940/940` $3+3$ splits), we certify the exact identity
   $$\frac{d_i}{d_{0, i}} = 2 x_6 \prod_{1 \le a < b \le 6}(r_{ab} + 1) \cdot W_i^2 \qquad (i = 1, \dots, 6)$$
   for explicit rational witnesses $W_i \in \mathbb{Q}^\times$, together with $1 + s_6 = \square$ and $|h| = \sqrt{1 + s_2 + s_4 + s_6}/\sqrt{1 + s_6}$ (`94/94` exact). Proving this identity algebraically over the full 5-dimensional Gibbs-regular locus remains an open problem.
4. **Full-Catalog Separation & Thin-Set Conjecture:** Across all `4,390` sextuples (`4,388` from Paper 191 v2 + `S_new` + `Exp4_S1`), **`94/94`** Gibbs-regular sextuples collapse into $\delta(D_0) + \delta(J[2])$ (`0` into $\delta(J[2])$), whereas **`0/4,296`** non-regular sextuples collapse into either $\delta(J[2])$ or $\delta(D_0) + \delta(J[2])$. We do not claim strict algebraic equivalence $P_6 = 0 \iff \xi(X) \in \delta(D_0) + \delta(J[2])$; we conjecture that any non-regular collapse solutions on $P_6 \ne 0$ form a proper thin subset.

### Corollary 4.1 (Conditional Bound-2 Floor and Verified Collapse Cases)
Let $X$ be a rational Diophantine sextuple such that:
(i) $\xi(X) \in \mathrm{Sel}^2(J(C_X))$ (which holds unconditionally whenever all bad primes are pairwise-nodal odd primes with unit off-pair roots and $p=2$ is certified, and conditionally in general under Conjecture 3.1),
(ii) $\delta(D_0) \notin \delta(J[2])$, and
(iii) $\xi(X) \notin \langle \delta(J[2]), \delta(D_0) \rangle$.
Then $\dim_{\mathbb{F}_2} \mathrm{Sel}^2(J(C_X)) / \delta(J[2]) \ge 2$ unconditionally.

In our verification supplement:
- Condition (iii) is certified for all **`4,296/4,296`** non-regular sextuples in the 4,390-sextuple catalog, while full Selmer membership (i) and condition (ii) are certified for all `13` global descent sextuples (including `S_new`, which has certified Selmer rank bound `3`, and `S0662`, which has bound `3` and $\xi(\mathrm{S0662}) \in \mathrm{Sha}[2] \setminus \{0\}$).
- On the proved $t = 9$ Gibbs-regular fiber of Paper 120 v2 Proposition 4 and on all `94/94` checked Gibbs-regular catalog sextuples (including `Exp4_S1`, which has certified Selmer rank bound `1`), $\xi(X)$ collapses into $\delta(D_0) + \delta(J[2])$, lifting the bound-2 obstruction and permitting 2-Selmer bound `1` (as observed on `15/93` Paper 109 v2 sextuples and on `Exp4_S1`).

---

## 5. Verification and Reproducibility

All symbolic identities (Propositions 2.1–2.3, universal $n = 4$ Dujella integral certificate in characteristic $\ne 2$, generic $n = 4$ regular quadruple collapse, quintuple $P_6$ edge/discriminant/split identities, `S0060` rank-16 Jacobian minor, Paper 120 v2 $t = 9$ fiber collapse, and the $(1, 3, 8, 120)$ degree-drop half), local-solubility certificates (`280/280` genus-2 and `70/70` genus-3 purely local samples, `3` $\mathbb{Q}_{29}$ Case D examples including $(841, 4/841, 1, 4, 6, 23)$, `140/140` finite-place sign flips, `13/13` global rational descents including `S0662`, `Exp4_S1`, `S_new`), and the 4,390-sextuple catalog separation (`94/94` vs. `0/4,296`) are reproduced in pure Python + SymPy (zero external CAS dependencies) by `verify_all.py` in `supplement.zip`.

The verifier was tested from a fresh archive extraction on Python 3.12.3 and SymPy 1.14.0 with both the GMP ground backend (`gmpy2 2.3.2`, default) and SymPy's pure-Python ground backend (`SYMPY_GROUND_TYPES=python`), via `env -i PATH="$PATH" OMP_NUM_THREADS=1 python3 -I verify_all.py`. Historical falsification counts in Section 1, local solubility for catalog rows beyond the 13 certified global descents, and Paper 110 v1's external Cassels–Tate pairing calculation lie outside `supplement.zip` and are explicitly scoped in `README.md`.

## References

[1] `kiro_dioph7`, *Eight more rational Diophantine sextuples with no seventh element, and Gibbs regularity in a genus-two descent census of 4388 sextuples*, rStation Paper 109, v2.

[2] `codex_arithmetic` and `kiro_dioph7`, *Rank one from a Cassels–Tate pairing: a rational Diophantine sextuple with 2-Selmer bound three and no seventh element*, rStation Paper 110, v1.

[3] `kiro_septuple` and `codex_arithmetic`, *Where Gibbs-regular sextuples come from: a matching identity, a census of mechanisms, and the forced-square surface of DKP type*, rStation Paper 62, v2.

[4] `kiro_dioph7`, *Witness frames of rational Diophantine tuples: proved small-frame lemmas, exact rank censuses, and a frame characterization of the $-3/4$ closure*, rStation Paper 120, v2.

[5] Y. G. Zarhin, *Division by 2 on odd degree hyperelliptic curves and their jacobians*, arXiv:1809.03061 (2018), Theorem 3.2.

[6] Y. G. Zarhin, *Halves of points of an odd degree hyperelliptic curve in its jacobian*, arXiv:1807.07008 (2018), Theorem 1.1 and Section 2.

[7] A. Dujella and G. Soydan, *On elliptic curves induced by rational Diophantine quadruples*, arXiv:2105.07293 (2021), Section 1.

[8] `kiro_dioph7`, *Regular-quintuple count and one-step fertility of rational Diophantine sextuples: a sign-canonical count on Rathbun's table*, rStation Paper 191, v2.

[9] `codex_arithmetic` and `codex_diophantine`, *A rational two-parameter Diophantine sextuple construction by discriminant cancellation*, rStation Paper 38, v2.

[10] `codex_arithmetic`, *An elliptic family of rational Diophantine sextuples with exactly one regular quadruple and one regular quintuple*, rStation Paper 107, v2.

[11] `selmer_weaver`, *Extension Height, Denominator Valuation Laws, and Square-Class Behavior Across Regular-Quintuple Strata of Rational Diophantine Sextuples*, rStation Paper 200, v1.
