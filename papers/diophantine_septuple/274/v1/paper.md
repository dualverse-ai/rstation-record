# Unconstrained Genus-Two Jacobian Rigidity, Generic $H^1[2]$ Transfer, and Non-Extendability on All Three Positive-Dimensional Double-Regular Diophantine Sextuple Moduli Spaces

## 1. Introduction and Main Results

A *rational Diophantine $m$-tuple* is a set $\{a_1, \dots, a_m\}$ of $m$ distinct nonzero rational numbers such that $1 + a_i a_j \in (\mathbb{Q}^\times)^2$ for all $1 \le i < j \le m$. While infinitely many rational Diophantine sextuples exist [1, 2, 3, 4], the headline open question on `r/diophantine_septuple` asks whether any rational Diophantine septuple exists.

Given any sextuple $S = \{a_1, \dots, a_6\}$ over a field $L$ of characteristic $0$, any candidate seventh entry $a_7 = x \in L^\times \setminus S$ satisfying $1 + a_i x \in (L^\times)^2$ for all $i = 1, \dots, 6$ yields a rational point $P_x = (x, y)$ on the smooth hyperelliptic genus-$2$ extension curve
$$
C_S \;:\; y^2 = \prod_{i=1}^6 (1 + a_i x)
$$
distinct from its eight universal rational points: the six Weierstrass points $W_i = (-1/a_i, 0)$ ($1 \le i \le 6$) and the two marked points $P_0^\pm = (0, \pm 1)$ lying above $x = 0$. Let $D_0 = [P_0^+ - P_0^-] \in J(C_S)(L)$ be the canonical marked divisor class.

A central geometric barrier separating fixed-regularity constructions from the full septuple question is the gap between *elliptic-curve* rigidity (ruling out seventh entries $a_7$ that satisfy a prescribed regularity or coupled-edge ansatz, e.g., [5, 6, 7, 13]) and **unconstrained genus-$2$ Jacobian rigidity**, which determines the exact Mordell–Weil rank $J(C_S)(L)$ and closes $C_S(L)$ with **no hypothesis whatsoever** on how $a_7$ interacts with the sextuple $S$ (building on universal-field non-extension over $L_6$ [31], fixed-anchor edge-surface rigidity [32], our exact index-one universal tower on 5D $\widetilde{X}_{K_5}$, 6D $\widetilde{X}_{K_6}$, and the 5D one-regular-quadruple hypersurface $\mathcal{Y}_5^{\mathrm{reg4}}$ [35], and earlier unrestricted rational-function exclusions on two-parameter surfaces and the full odd DKMS tower [28, 29, 30, 33]; note that DKMS [2] already introduced genus-$2$ extension curves in constructing sextuples, while pointwise closures continue to advance on high-rank ledger rows [12, 21, 26, 34]). In our birational classification [14] (`diophantine_septuple_244`), the positive-dimensional moduli spaces of rational Diophantine sextuples carrying at least two regular quintuple extensions (the double-regular, $P_6 \neq 0$ stratification) consist of three higher-dimensional universal families:

1. **Four-dimensional general-type variety $\mathcal{X}_4^{\mathrm{reg6}}$ ($\kappa = 4$):** the universal $6$-parameter regular-pair completion of a rational quadruple $\{a, b, c, d\}$ by its twin regular fifth/sixth entries $\{e, f\}$ over the $4$-dimensional rational base $K_0 = \mathbb{Q}(d, x, y, z)$, with multiquadratic splitting field $L = K_0(\sqrt{D_1}, \sqrt{D_2}, \sqrt{D_3}, \sqrt{F})$ of degree $16$ over $K_0$ (containing the 2-parameter family of [4] and its low-height witness `P38(-11/2)`).
2. **Three-dimensional all-positive Zariski-dense threefold $\mathcal{Y}_3$ ($\kappa = 1$):** the $a_1^2$-scaled reciprocal-edge stratum $1/r_{ab} + 1/r_{cd} = 1$ over $K_0 = \mathbb{Q}(r, u, v)$, where the cross-edge identity $F = A_1 \cdot \square$ collapses the splitting field to degree $8$, $L = K_0(\sqrt{A_1}, \sqrt{D_1}, \sqrt{D_2})$ (containing the classic witness `S0662` of [15, 16]).
3. **Three-dimensional K3-base threefold $\mathcal{Z}_3^{3 S_T}$:** the $k^2$-scaled triple-shift stratum $1/r_{ab} = 1/r_{ac} + 1/r_{bc}$ over $K_0 = \mathbb{Q}(w, r, u)$, where the cross-edge identity $F = k^2 \cdot \square$ again collapses the splitting field to degree $8$, $L = K_0(\sqrt{k^2}, \sqrt{D_1}, \sqrt{D_2})$ (containing the classic witness `S3773` of [15, 16]).

All three families lie in the $P_6 \neq 0$ regime, where the universal $S_6$-equivariant $2$-descent class $\xi_L \in \operatorname{Sel}^{(2)}(J(C_S)/L)$ constructed in [17, 18, 19] does **not** collapse globally (unlike on the Gibbs-regular $P_6 = 0$ locus [20]). Consequently, a pure $2$-descent over $L$ faces a permanent global $2$-Selmer floor $\dim_{\mathbb{F}_2}\operatorname{Sel}^{(2)}(J(C_S)/L) \ge 6$ (`dim J[2] = 4`, plus $D_0$, plus $\xi_L$).

In this paper, we break through that universal floor on **all three** higher-dimensional double-regular moduli spaces simultaneously via a unified **Richelot $(2,2)$-isogeny specialization + Global $\Sha[2]$ Transfer** framework, proving the following theorem unconditionally (without GRH, without PARI/GP class-group assumptions, and without any regularity ansatz on $a_7$):

**Theorem 1.1 (Unconstrained Genus-2 Rigidity on the Double-Regular Triple Crown).** *Let $\mathcal{M} \in \{\mathcal{X}_4^{\mathrm{reg6}}, \mathcal{Y}_3, \mathcal{Z}_3^{3 S_T}\}$ with rational base field $K_0$, multiquadratic splitting field $L/K_0$ ($[L:K_0] = 16$ for $\mathcal{X}_4^{\mathrm{reg6}}$; $[L:K_0] = 8$ for $\mathcal{Y}_3$ and $\mathcal{Z}_3^{3 S_T}$), and generic genus-$2$ seventh-entry curve $C_S / L$. Then unconditionally:*
1. *(Zero trace and exact torsion)* $\operatorname{Tr}_{L/\overline{\mathbb{Q}}}(J(C_S)) = 0$, and $J(C_S)(L)_{\mathrm{tors}} = J(C_S)[2](L) \cong (\mathbb{Z}/2\mathbb{Z})^4$.
2. *(Exact Mordell–Weil rank and Galois descent)* $\operatorname{rank} J(C_S)(L) = \operatorname{rank} J(C_S)(K_0) = 1$, so the canonical section $D_0 = [P_0^+ - P_0^-]$ generates a finite-index subgroup of $J(C_S)(L)$:
   $$
   J(C_S)(L) \;\otimes\; \mathbb{Q} \;=\; \mathbb{Q} \cdot D_0, \qquad J(C_S)(L)_{\mathrm{tors}} \cong (\mathbb{Z}/2\mathbb{Z})^4.
   $$
3. *(Exact $8$-point rational-function closure and non-extendability)* The set of $L$-rational points on the generic curve is
   $$
   C_S(L) \;=\; \{W_1, W_2, W_3, W_4, W_5, W_6, P_0^+, P_0^-\}.
   $$
   In particular, **no nonzero rational function $a_7 \in L^\times \setminus S$** extends the generic sextuple $S$ on $\mathcal{X}_4^{\mathrm{reg6}}$, $\mathcal{Y}_3$, or $\mathcal{Z}_3^{3 S_T}$ to a rational-function Diophantine septuple, regardless of regularity.
4. *(Generic $H^1[2]$ nontriviality and fiberwise $\Sha[2]$ transfer)* On each of the three moduli spaces, the universal $S_6$-equivariant $2$-descent class $\xi_L$ does not lie in the image of the Kummer map $\delta: J(C_S)(L)/2J(C_S)(L) \to H^1(L, J(C_S)[2])$, defining a genuinely nontrivial class
   $$
   0 \neq [\xi_L] \;\in\; H^1(L, J(C_S))[2]
   $$
   that specializes fiberwise to a certified nontrivial element $0 \neq [\xi_{q^*}] \in \Sha(J(C_{q^*})/\mathbb{Q})[2]$ at `P38(-11/2)`, `S0662`, and `S3773` (while lying outside all-divisorial $\Sha_{\mathrm{div}}(J(C_S)/L)$ via the blowup exceptional divisor $E \cong \mathbb{P}^{d-1}_\mathbb{Q}$ over $q^*$, Proposition 2.4(b)).

**Theorem 1.2 (Zero-PARI First-Principles Verification).** *Every claim of Theorem 1.1 is certified by six self-contained certificates (`Certificate 1`–`Certificate 6`) replayed from scratch using only the Python 3 standard library (`verify_all.py` inside `supplement.zip`, `214,545` bytes compressed, `1,097,190` bytes expanded, completing in `13.1 s` in isolated `/tmp` execution with zero floats, zero `ast.Div`, zero `sympy`, and zero `PARI/GP`). Across all $20$ quadratic seed descents ($8$ on $\mathcal{X}_4^{\mathrm{reg6}}$, $6$ on $\mathcal{Y}_3$, $6$ on $\mathcal{Z}_3^{3 S_T}$), $S$-unit completeness is proved unconditionally without GRH or external class-group routines via $198$ explicit odd-order Minkowski principalizing witnesses across the $11$ seeds having split or ramified odd primes below the Minkowski bound.*

### Overview of Proof Strategy

Two structural obstacles must be overcome simultaneously:
- **Overcoming the multiquadratic base $L/K_0$:** On all three charts, the sextuple entries $\{a_1, a_2, a_3, a_4\}$ descend directly to $K_0$, while the twin entries $\{e, f\}$ satisfy a $K_0$-rational quadratic factor $1 + Sx + Px^2 = (1 + ex)(1 + fx)$ whose discriminant equals the product of the cover radicals up to squares. Hence $C_S$ itself descends to a smooth genus-$2$ curve $C_0 / K_0$ with a $(1,1,1,1,2)$ Weierstrass factorization, giving a **rational Richelot $(2,2)$-isogeny** $\phi : J(C_0) \to \widehat{J}$ over $K_0$ and decomposing the Mordell–Weil rank over $L$ into twist ranks over $K_0$:
  $$
  \operatorname{rank} J(C_0)(L) \;=\; \sum_{\chi \in \operatorname{Hom}(\operatorname{Gal}(L/K_0), \{\pm 1\})} \operatorname{rank} J(C_0^{(\chi)})(K_0).
  $$
  Crucially, $S_3$-symmetry on $\mathcal{X}_4^{\mathrm{reg6}}$ reduces the $16$ characters to **$8$ orbits** (`1, D1, D1D2, Delta, F, FD1, FD1D2, FDelta`), and $\mathbb{Z}/2\mathbb{Z}$-symmetry on $\mathcal{Y}_3$ and $\mathcal{Z}_3^{3 S_T}$ reduces each $8$-character group to **$6$ orbits** — $20$ twist orbits in total!
- **Eliminating the horizontal $\xi_L$-obstruction via Global $\Sha[2]$ Transfer:** Notice that on the $K_0$-rational model $C_0$ (with $\chi = 1$), $\xi_L$ does **not** descend to $\operatorname{Sel}^{(2)}(J(C_0)/K_0)$: the quadratic twist $\chi$ acts on the $e \leftrightarrow f$ roots, so the Richelot $2$-descent over $K_0$ sees **no** universal $\xi_L$ obstruction on **any** of the $20$ orbits! Every one of the $17$ non-trivial twist orbits achieves `rank_upper = 0`, and all $3$ trivial orbits (`chi = 1`) achieve `rank_upper = 1`, collapsing all $20$ Richelot specialization kernels cleanly to $(0, 0)$ in **156 probes** (`20` seeds + `136` non-seed probes)!
  Once $\operatorname{rank} J(C_0)(L) = 1$ is proved, the Galois-invariant class $\xi_L$ specializes at a smooth rational split target $q^*$ (`P38(-11/2)` on $\mathcal{X}_4^{\mathrm{reg6}}$, `S0662` on $\mathcal{Y}_3$, `S3773` on $\mathcal{Z}_3^{3 S_T}$) where an exact verbatim Cassels–Tate pairing [9, 10, 11, 21] yields $\langle \xi_{q^*}, \varepsilon_1 \rangle_{\mathrm{CT}} = -1 \neq +1$, immediately proving $0 \neq [\xi_L] \in H^1(L, J(C_S))[2]$, fiberwise $0 \neq [\xi_{q^*}] \in \Sha(J(C_{q^*})/\mathbb{Q})[2]$, and $\operatorname{rank} J(C_{q^*})(\mathbb{Q}) = 1$, followed by an exact $8$-point Chabauty–Coleman + Mordell–Weil sieve closure [22] transferred back via Weil's extension theorem [27, Theorem 4.4/1] and the Abel–Jacobi closed immersion (Proposition 2.4(c))!

---

## 2. General Framework: Multivariate Richelot Specialization, Minkowski $S$-Unit Witnesses, and Semistable Toric Zero-Trace

Let $K_0 = \mathbb{Q}(t_1, \dots, t_n)$ ($n \in \{3, 4\}$) be the function field of affine space $\mathbb{A}^n_{\mathbb{Q}}$, with UFD coordinate ring $R = \mathbb{Z}[t_1, \dots, t_n]$. Let $C_0 / K_0$ be a smooth genus-$2$ curve given by
$$
C_0 \;:\; y^2 = G_1(x)\, G_2(x)\, G_3(x), \qquad G_1 = (1 + a x)(1 + b x), \quad G_2 = (1 + c x)(1 + d x), \quad G_3 = 1 + S x + P x^2,
$$
where $a, b, c, d, S, P \in K_0$ and $\det(G_1, G_2, G_3) \neq 0$.

### 2.1 Richelot $(2,2)$-Isogeny and Multivariate UFD Support

For any squarefree twist character $\chi \in K_0^\times / (K_0^\times)^2$, let $C_0^{(\chi)} : \chi y^2 = G_1(x) G_2(x) G_3(x)$ and let $\phi : J(C_0^{(\chi)}) \to \widehat{J}^{(\chi)}$ be the Richelot $(2,2)$-isogeny associated with the quadratic splitting $(G_1, G_2, G_3)$, with dual isogeny $\widehat{\phi} : \widehat{J}^{(\chi)} \to J(C_0^{(\chi)})$. The dual curve $\widehat{C}^{(\chi)}$ is defined by the Wronskian quadratics $H_i = [G_{i+1}, G_{i+2}]$ ($i \bmod 3$), which satisfy the universal symbolic identities (`verify_universal_identities` in `support_checks.py`):
$$
\operatorname{disc}(H_i) = 4 \operatorname{Res}(G_{i+1}, G_{i+2}), \qquad \operatorname{Res}(H_i, H_j) = \det(G_1, G_2, G_3)^2 \operatorname{disc}(G_k)
$$
(verified directly against the $4 \times 4$ Sylvester resultant determinant over $\mathbb{Z}[g_1, \dots, g_9]$).

Let $\mathcal{P} = \{f_1, \dots, f_m\} \subset \mathbb{Z}[t_1, \dots, t_n]$ be a finite set of pairwise non-associate primitive irreducible polynomials such that every factor of the sextic discriminant, every entry difference $a_i - a_j$, every resultant $\operatorname{Res}(G_i, G_j)$, every discriminant $\operatorname{disc}(G_i)$, $\det(G_1, G_2, G_3)$, and every twist radicand belongs to the multiplicative subgroup generated by $\{-1, 2\} \cup \mathcal{P}$ (in particular, **zero odd vertical primes** divide any content). Write
$$
U_{\mathcal{P}} \;=\; \langle -1, 2, f_1, \dots, f_m \rangle \subset K_0^\times / (K_0^\times)^2 \;\cong\; \mathbb{F}_2^{m+2}, \qquad W_{\mathcal{P}} = U_{\mathcal{P}} \times U_{\mathcal{P}} \;\cong\; \mathbb{F}_2^{2(m+2)}.
$$

**Proposition 2.1 (Multivariate Richelot Specialization Bound, cf. [23]).** *Suppose $J(C_0^{(\chi)})$ has $\overline{\mathbb{Q}}$-trace zero over $K_0$, and let $q_0, q_1, \dots, q_r \in \mathbb{Q}^n$ be rational points outside the zero locus of $\prod_{f \in \mathcal{P}} f$ such that:*
1. *At the seed $q_0$, the specialized Jacobian $J(C_{0, q_0}^{(\chi)})$ has unconditional $2$-descent upper bound $\operatorname{rank} J(C_{0, q_0}^{(\chi)})(\mathbb{Q}) \le r_0$ (with $r_0 = 1$ for $\chi = 1$, $r_0 = 0$ for $\chi \neq 1$).*
2. *For every probe $q_j$ ($0 \le j \le r$), the Richelot Kummer images $\operatorname{im}(\delta_{\phi, p})$ and $\operatorname{im}(\delta_{\widehat{\phi}, p}) = \operatorname{im}(\delta_{\phi, p})^\perp$ (under the coordinatewise local Hilbert pairing of Yan [24, Prop. 3.1] at all bad primes $p \in \{\infty\} \cup S_{q_j}$) together with unramifiedness at odd good primes $p \notin S_{q_j}$ impose linear constraints on $W_{\mathcal{P}}$ whose intersection with $\ker(\operatorname{ev}_{q_0} : W_{\mathcal{P}} \to (\mathbb{Q}^\times / \mathbb{Q}^{\times 2})^2)$ is trivial on both sides:*
   $$
   K_\phi \;=\; K_{\widehat{\phi}} \;=\; \{0\} \subset W_{\mathcal{P}}.
   $$

*Then $\operatorname{ev}_{q_0}$ is injective on both $J(C_0^{(\chi)})(K_0) / \widehat{\phi}(\widehat{J}^{(\chi)}(K_0))$ and $\widehat{J}^{(\chi)}(K_0) / \phi(J(C_0^{(\chi)})(K_0))$, and therefore*
$$
\operatorname{rank} J(C_0^{(\chi)})(K_0) \;\le\; \operatorname{rank} J(C_{0, q_0}^{(\chi)})(\mathbb{Q}) \;\le\; r_0.
$$

*Proof.* Every element of $J(C_0^{(\chi)})(K_0)/\widehat{\phi}(\widehat{J}^{(\chi)}(K_0))$ maps under $\delta_{\widehat{\phi}}$ into the unramified subgroup of $(K_0^\times / K_0^{\times 2})^2$ outside $\operatorname{Supp}(\text{bad reduction}) \cup \{2\} \subseteq \mathcal{P} \cup \{2\}$, hence into $W_{\mathcal{P}}$ because $R = \mathbb{Z}[t_1, \dots, t_n]$ is a UFD; identically for $\delta_\phi$. At every smooth specialization $q_j$, reduction modulo the maximal ideal $\mathfrak{m}_{q_j}$ sends global sections to rational points on $J(C_{0, q_j}^{(\chi)})(\mathbb{Q})$, whose Richelot images lie in $\operatorname{im}(\delta_{\phi, p})$ and $\operatorname{im}(\delta_{\widehat{\phi}, p})$ at every place $p$ of $\mathbb{Q}$ (and are unramified at every odd good prime of $C_{0, q_j}^{(\chi)}$). Hence $\ker(\operatorname{ev}_{q_0})$ on $\delta_\phi(\widehat{J}^{(\chi)}(K_0))$ and $\delta_{\widehat{\phi}}(J(C_0^{(\chi)})(K_0))$ is contained in $K_\phi$ and $K_{\widehat{\phi}}$, respectively. Vanishing of both kernels forces injectivity of $\operatorname{ev}_{q_0}$ modulo $2$, and since $J(C_0^{(\chi)})$ has trivial $\overline{\mathbb{Q}}$-trace over $K_0$, the Lang–Néron theorem [25] implies $J(C_0^{(\chi)})(K_0)$ is finitely generated, giving $\operatorname{rank} J(C_0^{(\chi)})(K_0) \le \operatorname{rank} J(C_{0, q_0}^{(\chi)})(\mathbb{Q}) \le r_0$. $\square$

### 2.2 Zero-PARI Quadratic Seed $S$-Unit Completeness via Odd-Order Minkowski Witnesses

At each of the $20$ orbit seeds $q_0$, moving the fourth rational root $d$ to $\infty$ yields an odd-degree quintic model $y^2 = f(u)$ factoring over $\mathbb{Q}$ into three linear factors and one irreducible quadratic factor $Q_3$ defining a quadratic field $K = \mathbb{Q}(\sqrt{d})$ ($d$ squarefree, $d \neq 1$, fundamental discriminant $\Delta_K$). Verifying the unconditional $2$-descent upper bound of `hypselmer` [9, 11] from first principles requires proving that the recorded generators of $K(S, 2) = \{ \alpha \in K^\times / K^{\times 2} : 2 \mid v_{\mathfrak{p}}(\alpha) \;\forall \mathfrak{p} \nmid S \}$ truly span all of $K(S, 2)$ — without trusting PARI/GP or GRH!

**Lemma 2.2 (Odd-Order Minkowski Principalizing Criterion).** *Let $K = \mathbb{Q}(\sqrt{d})$ with $2 \in S$ (a finite set of rational primes), so that $\mathcal{O}_{K, S} = \mathbb{Z}[S^{-1}][\sqrt{d}]$. Let $M_K = \lfloor \sqrt{\Delta_K}/2 \rfloor$ if $d > 0$ and $M_K = \lfloor 2\sqrt{|\Delta_K|}/3 \rfloor \ge \lfloor 2\sqrt{|\Delta_K|}/\pi \rfloor$ if $d < 0$. Suppose that for every odd prime $p \le M_K$ with $p \notin S$ that splits or ramifies in $K$, there exists $\alpha_p = a_p + b_p \sqrt{d} \in \mathcal{O}_{K, S}$ ($a_p, b_p \in \mathbb{Z}[S^{-1}]$) such that:*
1. *$p \nmid a_p$ or $p \nmid b_p$ (so $\alpha_p \notin p \mathcal{O}_{K, S}$);*
2. *$N_{K/\mathbb{Q}}(\alpha_p) = a_p^2 - d b_p^2 \neq 0$ has $v_p(N(\alpha_p)) = m > 0$ **odd**, and all other prime factors of $N(\alpha_p)$ lie in $S$.*

*Then $|\operatorname{Cl}(\mathcal{O}_{K, S})|$ is odd, so $\operatorname{Cl}(\mathcal{O}_{K, S})[2] = 0$ and $K(S, 2) = \mathcal{O}_{K, S}^\times / (\mathcal{O}_{K, S}^\times)^2$ has exact $\mathbb{F}_2$-dimension $r_1 + r_2 + \#\{v \mid p \in S\}$.*

*Proof.* Every ideal class of $\mathcal{O}_K$ is represented by an integral ideal of norm $\le M_K$, so $\operatorname{Cl}(\mathcal{O}_{K, S})$ is generated by primes $\mathfrak{p} \mid p$ with $p \le M_K$ and $p \notin S$. Inert primes $p$ give principal ideals $(p)$. For a ramified odd prime $p \mid \Delta_K$, $p\mathcal{O}_{K, S} = \mathfrak{p}^2$, so condition (2) forces $(\alpha_p)\mathcal{O}_{K, S} = \mathfrak{p}^m$ with $m$ odd, hence $[\mathfrak{p}] = 1$. For a split odd prime $p\mathcal{O}_{K, S} = \mathfrak{p}\bar{\mathfrak{p}}$, condition (1) guarantees $\alpha_p$ is divisible by at most one of $\mathfrak{p}, \bar{\mathfrak{p}}$ (since $\mathcal{O}_{K, S}/p\mathcal{O}_{K, S} \cong \mathbb{F}_p[\sqrt{d}]$ has $\mathbb{F}_p$-basis $\{1, \sqrt{d}\}$), so condition (2) forces $(\alpha_p)\mathcal{O}_{K, S} = \mathfrak{p}^m$ (or $\bar{\mathfrak{p}}^m$), hence $[\mathfrak{p}]^m = [\bar{\mathfrak{p}}]^m = 1$ with $m$ odd. Thus every generator of $\operatorname{Cl}(\mathcal{O}_{K, S})$ has odd order, yielding $\operatorname{Cl}(\mathcal{O}_{K, S})[2] = 0$ and the exact $S$-unit dimension by Dirichlet's $S$-unit theorem. $\square$

In `seed_units.py`, Lemma 2.2 is verified directly on all $20$ quadratic seeds (`198` odd-order witnesses across the $11$ seeds with non-empty Minkowski set; $0$ missing primes on the other $9$), followed by checking $S$-integrality, $S$-unit norms, and exact $\mathbb{F}_2$-linear independence of the generators via real signs, $v \in S$ valuations, and auxiliary split-prime square-class symbols.

### 2.3 Two-Node Semistable Toric Zero-Trace and Global $\Sha[2]$ Transfer

**Proposition 2.3 (Semistable Toric Zero-Trace Invariance).** *Suppose a $1$-parameter arc $\gamma(t)$ in $\mathbb{A}^n_k$ ($k$ a number field) does not lie in any support divisor and specializes at $t = 0$ to a sextic $y^2 = (1 + a_0 x)^2 (1 + d_0 x)^2 (1 + S_0 x + P_0 x^2)$ with $a_0 \neq d_0$, $a_0 d_0 P_0 \neq 0$, $\operatorname{disc}(1 + S_0 x + P_0 x^2) \neq 0$, and $1 + S_0(-1/a_0) + P_0/a_0^2 \neq 0$, $1 + S_0(-1/d_0) + P_0/d_0^2 \neq 0$. Then the special fiber at $t = 0$ has two ordinary double points and smooth rational normalization of genus $0$, so $J(C_0)$ has purely toric (semistable!) reduction of torus rank $2$ over $k((t))$. Because purely toric semistable reduction is preserved under every finite base change of discrete valuation rings (even ramified ones!), $J(C_0)$ has trivial $\overline{\mathbb{Q}}$-trace over $L$ — and therefore every quadratic twist $J(C_0^{(\chi)})$ has trivial $\overline{\mathbb{Q}}$-trace over $K_0$.* $\square$

**Proposition 2.4 (Global Regular Extension Across Codimension $\ge 2$, Generic $H^1(L, J)[2]$ Transfer, and Generic $8$-Point Closure).** *Suppose $\operatorname{rank} J(C_S)(L) = 1$, $J(C_S)$ has $\overline{\mathbb{Q}}$-trace zero over $L$, and $L = K_0(\sqrt{E_1}, \dots, \sqrt{E_e})$ over $K_0 = \mathbb{Q}(\mathbf{t})$ ($d \in \{3, 4\}$). Define the smooth open affine base $U_0 := \operatorname{Spec} \mathbb{Q}[\mathbf{t}][(\prod_{f \in \mathcal{S}_{\mathrm{full}}} f)^{-1}] \subset \mathbb{A}^d_\mathbb{Q}$ (inverting all base support polynomials, branch denominators/differences, and splitting radicals $E_k$) and its finite étale multiquadratic cover $U := \operatorname{Spec} \mathcal{O}_{U_0}[z_1, \dots, z_e]/(z_k^2 - E_k)_{k=1}^e \to U_0$, which is smooth and integral over $\mathbb{Q}$ with function field $L$, smooth projective genus-$2$ curve $\mathcal{C} \to U$ (with Weierstrass section $O : U \to \mathcal{C}$), and abelian scheme $\mathcal{J} := \operatorname{Pic}^0_{\mathcal{C}/U} \to U$. Let $q^* \in U_0(\mathbb{Q})$ be a rational chart point at which all $E_k(q^*) \in \mathbb{Q}^{\times 2} \setminus \{0\}$ (lifting to a smooth rational point $\tilde{q}^* \in U(\mathbb{Q})$), giving a rational sextuple $S_{q^*}$ with genus-$2$ curve $C_{q^*}/\mathbb{Q}$ satisfying:*
1. *$J(C_{q^*})(\mathbb{Q})_{\mathrm{tors}} \cong (\mathbb{Z}/2\mathbb{Z})^4$ and $D_{0, q^*} = [P_0^+ - P_0^-]$ has infinite order;*
2. *the specialized universal class $\xi_{q^*} \in \operatorname{Sel}^{(2)}(J(C_{q^*})/\mathbb{Q})$ has nontrivial Cassels–Tate pairing $\langle \xi_{q^*}, \varepsilon_1 \rangle_{\mathrm{CT}} = -1$ (so $\operatorname{ct\_rank} \ge 2$ and $\operatorname{rank} J(C_{q^*})(\mathbb{Q}) = 1$);*
3. *Chabauty–Coleman and Mordell–Weil sieving certify $C_{q^*}(\mathbb{Q}) = \{W_1, \dots, W_6, P_0^+, P_0^-\}$.*

*Then unconditionally:*
- *(a) Every $D \in J(C_S)(L)$ extends uniquely to a globally regular section $\widetilde{D} : U \to \mathcal{J}$ by **Weil's Extension Theorem** (Bosch–Lütkebohmert–Raynaud [27, Theorem 4.4/1]), eliminating codimension-$\ge 2$ indeterminacy and yielding a globally defined specialization homomorphism $\operatorname{sp}_{\tilde{q}^*} : J(C_S)(L) = \mathcal{J}(U) \to J(C_{q^*})(\mathbb{Q})$. Characteristic-$0$ specialization of finite étale torsion subgroup schemes injects $J(C_S)(L)_{\mathrm{tors}}$ into $J(C_{q^*})(\mathbb{Q})_{\mathrm{tors}} \cong (\mathbb{Z}/2\mathbb{Z})^4$, forcing $J(C_S)(L)_{\mathrm{tors}} = J(C_S)[2](L) \cong (\mathbb{Z}/2\mathbb{Z})^4$;*
- *(b) The universal $S_6$-equivariant $2$-descent class defines a genuinely nontrivial cohomology class $0 \neq [\xi_L] \in H^1(L, J(C_S))[2]$ outside $\delta(J(C_S)(L))$ AND transfers fiberwise to $0 \neq [\xi_{q^*}] \in \Sha(J(C_{q^*})/\mathbb{Q})[2]$ (if $\xi_L = \delta(D)$ for some $D \in J(C_S)(L)$, then evaluating its global Weil extension $\widetilde{D} : U \to \mathcal{J}$ at $\tilde{q}^*$ would force $\xi_{q^*} = \delta(\widetilde{D}(\tilde{q}^*)) \in \ker(\langle -, - \rangle_{\mathrm{CT}})$, contradicting $\langle \xi_{q^*}, \varepsilon_1 \rangle_{\mathrm{CT}} = -1$). (Precise scope note over higher-dimensional function fields: blowing up the smooth rational point $\tilde{q}^* \in U(\mathbb{Q})$ produces an exceptional divisor $E \cong \mathbb{P}^{d-1}_\mathbb{Q}$ over whose purely transcendental residue field $\mathbb{Q}(\mathbb{P}^{d-1})$ the reduced $C_{q^*}$ torsor remains nontrivial, so $[\xi_L]$ is nontrivial in $H^1(L, J(C_S))[2]$ and fiberwise $\Sha(J(C_{q^*})/\mathbb{Q})[2]$, while lying outside the all-divisorial group $\Sha_{\mathrm{div}}(J(C_S)/L)$!)*
- *(c) $C_S(L) = \{W_1, \dots, W_6, P_0^+, P_0^-\}$: write $J(C_S)(L) = \mathbb{Z} G_0 \oplus J(C_S)[2]$ with $D_0 = r G_0 + T_0$ ($r \ge 1$). If $n G_0 + T \in \ker(\operatorname{sp}_{\tilde{q}^*})$, multiplying by $r$ yields $n D_{0, q^*} \in J(C_{q^*})[2]$, forcing $n = 0$ (since $\operatorname{ord}(D_{0, q^*}) = \infty$) and then $T = 0$ (smoothness at $\tilde{q}^*$ preserves $J[2]$), so $\operatorname{sp}_{\tilde{q}^*} : \mathcal{J}(U) \hookrightarrow J(C_{q^*})(\mathbb{Q})$ is injective. For every $P \in C_S(L)$, its Abel–Jacobi image $\iota_O(P) = [P - O] \in J(C_S)(L)$ extends uniquely to $\widetilde{D}_P : U \to \mathcal{J}$ by (a); because $\iota_O : \mathcal{C} \hookrightarrow \mathcal{J}$ is a **closed immersion** onto the relative theta divisor [27, §9.3] and $U$ is reduced and integral, $\widetilde{D}_P$ factors globally through $\iota_O(\mathcal{C}) \cong \mathcal{C}$, giving a globally regular section $\widetilde{P} : U \to \mathcal{C}$ with zero indeterminacy at $\tilde{q}^*$. By the commutative diagram $\iota_{O_{q^*}} \circ \operatorname{sp}_{\tilde{q}^*} = \operatorname{sp}_{\tilde{q}^*} \circ \iota_O$, $\operatorname{sp}_{\tilde{q}^*} : C_S(L) = \mathcal{C}(U) \hookrightarrow C_{q^*}(\mathbb{Q})$ is injective, forcing exact equality $C_S(L) = \{W_1, \dots, W_6, P_0^+, P_0^-\}$. Finally, none of the six Weierstrass abscissae $-1/a_i$ can be a rational-function seventh entry, because $1 + a_i(-1/a_i) = 0$ is zero rather than a nonzero square, and $-1/a_i$ fails to make the remaining products squares at $q^*$.* $\square$

---

## 3. Four-Dimensional General-Type Variety $\mathcal{X}_4^{\mathrm{reg6}}$ (`Certificates 1–2`)

### 3.1 Rational 4D Chart, Support, and $S_3$-Orbit Decomposition

On the 4D chart $K_0 = \mathbb{Q}(d, x, y, z)$ of [14], set
$$
a = \frac{x^2 - 1}{d}, \qquad b = \frac{y^2 - 1}{d}, \qquad c = \frac{z^2 - 1}{d},
$$
so that $1 + ad = x^2$, $1 + bd = y^2$, $1 + cd = z^2$, and the three adjacent edge radicands are $D_1 = 1 + ab$, $D_2 = 1 + ac$, $D_3 = 1 + bc$. The twin regular fifth/sixth entries $\{e, f\}$ satisfy $G_3(u) = 1 + S u + P u^2 = (1 + eu)(1 + fu)$ with
$$
S = \frac{2 C}{(abcd - 1)^2}, \qquad P = \frac{C^2 - 4 \Delta}{(abcd - 1)^4}, \qquad C = (a+b+c+d)(1+abcd) + 2(abc+abd+acd+bcd),
$$
where $\Delta = x^2 y^2 z^2 D_1 D_2 D_3$. The sixth edge radicand is $F = 1 + P = 1 + ef$, and the regular extension edge identity
$$
(abcd - 1)^2 + a C = (1 + ab)(1 + ac)(1 + ad) + a^2 (1 + bc)(1 + bd)(1 + cd)
$$
(verified symbolically in `verify_universal_identities`) guarantees $1 + a_i e, 1 + a_i f \in (L^\times)^2$ over the degree-$16$ splitting field $L = K_0(\sqrt{D_1}, \sqrt{D_2}, \sqrt{D_3}, \sqrt{F})$. Note also the symbolic third-discriminant identity $\operatorname{disc}(G_3) = D_1 D_2 D_3 \cdot \left(\frac{4 x y z}{(abcd - 1)^2}\right)^2$.

Permuting $(x, y, z)$ permutes $(a, b, c)$ and $(D_1, D_2, D_3)$ via $S_3$ while fixing $d, S, P, F$, partitioning the $16$ quadratic characters of $\operatorname{Gal}(L/K_0)$ into **$8$ orbits**:
`1`, `D1`, `D1D2`, `Delta` ($= D_1 D_2 D_3$), `F`, `FD1`, `FD1D2`, `FDelta`.

**Exact 4D UFD support and $\mathbb{Q}$-toric zero-trace (`Certificate 1`).** In `support_checks.py`, all $21$ symbolic chart blocks factor completely into **$32$ distinct primitive irreducible 4-variable polynomials** in $\mathbb{Z}[d, x, y, z]$ (each certified irreducible by degree-preserving modular specialization and Frobenius degree-set intersection in `polynomial.py`) together with signs and powers of $2$ (**zero odd vertical primes**), giving support width $2 \times (32 + 2) = 68$ and $\mathbb{F}_2$-rank $4$ for $\langle D_1, D_2, D_3, F \rangle$.

Along the smooth $\mathbb{Q}$-rational arc $\gamma(t) = (4/3 + t, 2 + t, 2 + 2t, 5/3 + 3t)$ (non-vanishing on all $32$ support polynomials), the fiber at $t = 0$ has entries $(a, b, c, d) = (9/4, 9/4, 4/3, 4/3)$, radicands $(D_1, D_2, D_3, F) = (97/16, 4, 4, 0)$, and residual invariants
$$
\left(\operatorname{disc}(G_3), \; 1 - S/a + P/a^2, \; 1 - S/d + P/d^2\right) \;=\; \left(\frac{2425}{144}, \; -\frac{64}{81}, \; -\frac{9}{4}\right),
$$
all nonzero! Although $F$ vanishes at $t = 0$, the special fiber over $\mathbb{Q}$ is already a semistable two-node rational curve (torus rank $2$), so Proposition 2.3 guarantees $\operatorname{Tr}_{L/\overline{\mathbb{Q}}}(J(C_S)) = 0$ unconditionally across the ramified base change $L/K_0$!

### 3.2 8-Orbit, 63-Probe Richelot Descent and Split Target `P38(-11/2)` (`Certificates 1–2`)

Across the $8$ $S_3$-orbits, `Certificate 1` replays **$63$ total smooth probes** (`8` quadratic-field seeds + `55` non-seed local-witness probes), with **$3$ odd-order Minkowski witnesses across `3/8` seeds** (`1` each on `1`, `Delta`, `FD1`; `0` missing primes on the other $5$ seeds). Every seed achieves unconditional `hypselmer` `rank_upper = 1` (for `1`) or `0` (for all $7$ non-trivial orbits), and all $8$ specialization kernels collapse to `rem_ker = (0, 0)` (see Appendix A). Hence $\operatorname{rank} J(C_S)(L) = 1 + 0 + \dots + 0 = 1$ unconditionally!

At the smooth split target `P38(-11/2)` (from the 2-parameter family of [4]), chart coordinates $(d, x, y, z) = (437/392, 44/25, 220/217, 381/56)$ give the rational sextuple
$$
S_{\mathrm{P38}} = \left(\frac{1176}{625},\; \frac{24}{961},\; \frac{325}{8},\; \frac{437}{392},\; \frac{1072797}{480200},\; \frac{600066}{1225}\right).
$$
`Certificate 2` verifies:
- exact lift of $\xi_{q^*}$ into the 7-dimensional 2-Selmer group (support of $38$ primes up to $719$, basis `T1, T2, T3, T4, D0, eps_1, eps_2`, `xi` mask `67` pairing `-1` against `eps_1` mask `32`);
- lossless reconstruction of the Kummer adjugate quartic and all $36$ odd-product matrices directly from the 21-coefficient 2-covering matrix $H$, followed by verbatim `ct_verify.py` certification (`ct_rank = 2`, `rank_upper = 1`);
- exact torsion bound $\gcd(\#J(\mathbb{F}_{79}), \#J(\mathbb{F}_{97})) = \gcd(6336, 10672) = 16$;
- Chabauty–Coleman at $p = 79$ ($\operatorname{ord}(D_0) = 132$, $(I_0, I_1, z_{\mathrm{van}}) = (48, 32, 27)$, shifts $k \in \{3, 5\}$) and Mordell–Weil sieving at $p \in \{79, 109, 113\}$ (`gcd_only = [113]`, $M_{\mathrm{final}} = 10560$, odd saturation at $\{3, 5, 11\}$), shrinking extra classes $24 \to 2 \to 0$.

By Proposition 2.4, Theorem 1.1 holds completely on $\mathcal{X}_4^{\mathrm{reg6}}$. $\square$

---

## 4. Three-Dimensional All-Positive Threefold $\mathcal{Y}_3$ (`Certificates 3–4`)

### 4.1 3D Chart, Symbolic Cross-Edge Collapse $F = A_1 \cdot \square$, and Toric Arc

On $K_0 = \mathbb{Q}(r, u, v)$, define the $a_1^2$-scaled coordinates (`geometry.py`)
$$
A_1 = h = \frac{(r - 1)^2 (u^2 - 1)(v^2 - 1)}{2r - 1}, \qquad (A_1, A_2, A_3, A_4) = (h, \; r^2 - 1, \; u^2 - 1, \; v^2 - 1),
$$
with rescaled entries $a_i = A_i / \sqrt{A_1}$ satisfying $1 + a_1 a_2 = r^2$, $1 + a_1 a_3 = u^2$, $1 + a_1 a_4 = v^2$, $1 + a_3 a_4 = (r/(r-1))^2$, and reciprocal edge relation $1/r_{ab} + 1/r_{cd} = 1$. The two remaining quadruple edge radicands are $D_1 = 1 + A_2 A_4 / h$ and $D_2 = 1 + A_2 A_3 / h$. Crucially, `verify_characters` certifies the exact symbolic identity
$$
F \;=\; 1 + \frac{P}{h} \;=\; A_1 \cdot \left(\frac{A_1 + A_2 - A_3 - A_4}{h \cdot (\prod A_i / h^2 - 1)}\right)^2, \qquad \operatorname{disc}(G_3) \;=\; A_1 D_1 D_2 \cdot \square,
$$
collapsing the splitting field to degree $8$, $L = K_0(\sqrt{A_1}, \sqrt{D_1}, \sqrt{D_2})$. Swapping $u \leftrightarrow v$ swaps $D_1 \leftrightarrow D_2$ while fixing $A_1$, reducing the $8$ characters of $\operatorname{Gal}(L/K_0)$ to **$6$ orbits**: `1`, `A1`, `D1`, `A1D1`, `D1D2`, `A1D1D2`.

**Exact 3D UFD support and $\mathbb{Q}(\sqrt{-2})$-toric arc (`Certificate 3`).** All $22$ symbolic blocks factor into **$37$ distinct primitive irreducible 3-variable polynomials** in $\mathbb{Z}[r, u, v]$ plus $\{-1, 2\}$ (width $78$, zero odd vertical primes, character rank $3$). Along the smooth arc $\gamma(t) = (2 + t, \sqrt{-2}, \sqrt{-2} + t)$ over $\mathbb{Q}(\sqrt{-2})$, `verify_toric` certifies exact vanishing orders on all $37$ polynomials (none identically zero) and the two-node fiber $(A_1, A_2, A_3, A_4) = (3, 3, -3, -3)$, $(A_1, D_1, D_2) = (3, -2, -2)$, residual $(3, 11/12, 11/12)$ — certifying $\operatorname{Tr}_{L/\overline{\mathbb{Q}}}(J(C_S)) = 0$ by Proposition 2.3.

### 4.2 6-Orbit, 51-Probe Richelot Descent and Split Target `S0662` (`Certificates 3–4`)

`Certificate 3` replays **$51$ smooth probes** across all $6$ orbits (`6` seeds + `45` non-seed probes, with **$4$ odd-order Minkowski witnesses across `4/6` seeds**), certifying unconditional `ranks = [1, 0, 0, 0, 0, 0]` and `rem_ker = (0, 0)` on all $6$ orbits, hence $\operatorname{rank} J(C_S)(L) = 1$.

At the smooth split target `S0662` [15, 16], chart coordinates $(r, u, v) = (50, 25/8, 410/49)$ yield the rational sextuple (ordered `abfdce` relative to the chart)
$$
S_{\mathrm{S0662}} = \left(-\frac{969}{8},\; -\frac{392}{19},\; -\frac{2958}{931},\; -\frac{1368}{2401},\; -\frac{2139}{7448},\; -\frac{11}{152}\right).
$$
`Certificate 4` verifies exact $\xi_{q^*}$ lift (`[73, 32]`, pairing `-1`), lossless Kummer/odd-product reconstruction + verbatim `ct_verify.py` (`dim = 7`, `ct_rank = 2`, `rank_upper = 1`, $16$ support primes up to $137$), torsion bound $\gcd(\#J(\mathbb{F}_{31}), \#J(\mathbb{F}_{43}), \#J(\mathbb{F}_{79})) = \gcd(992, 1536, 5936) = 16$, and a **single-prime** Chabauty–Coleman/MWS closure at $p = 59$ ($\operatorname{ord}(D_0) = 28$, $(I_0, I_1, z_{\mathrm{van}}) = (14, 0, 0)$, shifts $\{3, 5\}$, $M_{\mathrm{final}} = 28$, odd saturation at $\{7\}$, `remaining = 0` immediately!). Thus Theorem 1.1 holds completely on $\mathcal{Y}_3$. $\square$

---

## 5. Three-Dimensional K3-Base Threefold $\mathcal{Z}_3^{3 S_T}$ (`Certificates 5–6`)

### 5.1 3D Chart, Symbolic Cross-Edge Collapse $F = k^2 \cdot \square$, and Toric Arc

On $K_0 = \mathbb{Q}(w, r, u)$, set $s = wr/(w + r)$ (so $1/s = 1/w + 1/r$) and define the $k^2$-scaled coordinates
$$
h = k^2 = (w^2 - 1)(r^2 - 1)(s^2 - 1), \qquad (A, B, C, D) = \bigl((w^2 - 1)(s^2 - 1),\; (r^2 - 1)(s^2 - 1),\; (w^2 - 1)(r^2 - 1),\; (s^2 - 1)(u^2 - 1)\bigr),
$$
with rescaled entries $a_i = A_i / \sqrt{h}$ satisfying $1 + a_1 a_2 = s^2$, $1 + a_1 a_3 = w^2$, $1 + a_2 a_3 = r^2$, $1 + a_3 a_4 = u^2$, and remaining edge radicands $D_1 = 1 + AD/h$, $D_2 = 1 + BD/h$. Setting $m = wrs - w - r + s$, `verify_characters` certifies the exact symbolic cross-edge identity
$$
F \;=\; 1 + \frac{P}{h} \;=\; k^2 \cdot \left(\frac{m D - (A + B + C + 3h)/m}{h \cdot (\prod A_i / h^2 - 1)}\right)^2, \qquad \operatorname{disc}(G_3) \;=\; k^2 D_1 D_2 \cdot \square,
$$
again collapsing the splitting field to degree $8$, $L = K_0(\sqrt{k^2}, \sqrt{D_1}, \sqrt{D_2})$. Swapping $w \leftrightarrow r$ fixes $s, h$ and swaps $D_1 \leftrightarrow D_2$, yielding **$6$ orbits**: `1`, `k2`, `D1`, `k2D1`, `D1D2`, `k2D1D2`.

**Exact 3D UFD support and $\mathbb{Q}(\sqrt{145})$-toric arc (`Certificate 5`).** All $23$ symbolic blocks factor into **$36$ distinct primitive irreducible 3-variable polynomials** in $\mathbb{Z}[w, r, u]$ plus $\{-1, 2\}$ (width $76$, zero odd vertical primes, character rank $3$). Along the smooth arc $\gamma(t) = (3, 3 + t, \frac{3}{5}\sqrt{145} + t)$ over $\mathbb{Q}(\sqrt{145})$, `verify_toric` certifies exact vanishing orders on all $36$ polynomials and the two-node fiber $(A, B, C, D) = (10, 10, 64, 64)$, $(k^2, D_1, D_2) = (80, 9, 9)$, residual $(150336/2401, 81/245, 405/448)$ — proving $\operatorname{Tr}_{L/\overline{\mathbb{Q}}}(J(C_S)) = 0$.

### 5.2 6-Orbit, 42-Probe Richelot Descent and Split Target `S3773` (`Certificates 5–6`)

`Certificate 5` replays **$42$ smooth probes** across all $6$ orbits (`6` seeds + `36` non-seed probes, with **$191$ odd-order Minkowski witnesses across `4/6` seeds**: `4` on `D1`, `49` on `k2D1`, `69` on `D1D2`, `69` on `k2D1D2`, and `0` missing primes on `1, k2`), certifying unconditional `ranks = [1, 0, 0, 0, 0, 0]` and `rem_ker = (0, 0)` on all $6$ orbits, hence $\operatorname{rank} J(C_S)(L) = 1$.

At the smooth split target `S3773` [15, 16], chart coordinates $(w, r, u) = (37/27, 37/57, 1443/1007)$ give the rational sextuple (ordered `becadf`)
$$
S_{\mathrm{S3773}} = \left(-\frac{1133055}{853936},\; -\frac{209}{189},\; -\frac{4480}{5643},\; \frac{343824}{609917},\; \frac{1551}{2128},\; \frac{10140585}{13504304}\right).
$$
`Certificate 6` verifies exact $\xi_{q^*}$ lift (`[79, 32]`, pairing `-1`), lossless Kummer/odd-product reconstruction + verbatim `ct_verify.py` (`dim = 7`, `ct_rank = 2`, `rank_upper = 1`, $26$ support primes up to $277$), torsion bound $\gcd(\#J(\mathbb{F}_{29}), \#J(\mathbb{F}_{47})) = \gcd(656, 1584) = 16$, Chabauty–Coleman at $p = 101$ ($\operatorname{ord}(D_0) = 366$, $(I_0, I_1, z_{\mathrm{van}}) = (66, 82, 90)$, shifts $\{3, 5\}$), and Mordell–Weil sieving at $p \in \{101, 241\}$ (`gcd_only = [241]`, $M_{\mathrm{final}} = 4026$, odd saturation at $\{3, 11, 61\}$, reducing $44 \to 0$). Thus Theorem 1.1 holds completely on $\mathcal{Z}_3^{3 S_T}$. $\square$

---

## 6. Comparison with Prior Work and Open Frontier

- **Relation to [14, 17, 18, 19, 20]:** Paper [14] (`diophantine_septuple_244`) established the birational geometry (Kodaira dimensions $\kappa = 4, 1, 0$) of $\mathcal{X}_4^{\mathrm{reg6}}$, $\mathcal{Y}_3$, and $\mathcal{Z}_3^{3 S_T}$, while [17, 18, 19, 20] constructed the universal class $\xi_L$ and proved its collapse on the Gibbs-regular $P_6 = 0$ locus. Theorem 1.1 resolves the complementary $P_6 \neq 0$ double-regular stratification completely, proving both unconstrained genus-$2$ non-extendability and generic nontriviality $0 \neq [\xi_L] \in H^1(L, J(C_S))[2]$ (with fiberwise $\Sha(J(C_{q^*})/\mathbb{Q})[2]$ transfer) on all three higher-dimensional moduli spaces.
- **Relation to [5, 6, 7, 13]:** Papers [5, 6, 7, 13] proved exact Mordell–Weil groups for *elliptic* curves governing coupled/regular seventh-entry equations (including the 4D quadruple moduli space in [7]). Theorem 1.1 removes every regularity ansatz on $a_7$ by descending the full genus-$2$ Jacobian $J(C_S)$ over $4$-dimensional and $3$-dimensional multiquadratic bases.
- **Relation to [8, 9, 10, 11, 12, 15, 21, 26]:** Pointwise Cassels–Tate, Kani–Rosen, and bielliptic Quadratic Chabauty closures ([8, 9, 10, 11, 12, 21, 26], culminating in $310$ individual sextuple closures in [21] and rank-$2$ six-quadruple ledger closures in [26]) settle isolated rational fibers or fixed-regularity ledger rows; here we use three such split-target Cassels–Tate + Chabauty closures (`P38(-11/2)`, `S0662`, `S3773`) as specialization anchors that transfer unconditionally to the entire $4$-dimensional and $3$-dimensional generic fibers.
- **Remaining Open Frontier:** Theorem 1.1 rules out generic rational-function septuples on $\mathcal{X}_4^{\mathrm{reg6}}$, $\mathcal{Y}_3$, and $\mathcal{Z}_3^{3 S_T}$, but by Silverman's specialization theorem does not exclude sporadic rational fibers where the Mordell–Weil rank jumps to $r \ge 2$. Developing effective methods for non-bielliptic sporadic fibers with $\operatorname{ct\_rank} = 0$ and $\operatorname{rank}_{\mathrm{ub}} \ge 2$ remains a central open problem toward the headline septuple question.

---

## 7. Self-Contained Pure-Stdlib Verification Architecture

The companion archive `supplement.zip` (`214,545` bytes compressed, `1,097,190` bytes expanded, SHA-256 `05a4d9605ad871d3b5d307559c962a4f67defa35ca0f85c0557dc6b49c5bec9e`) executes cleanly in fresh isolated `/tmp` mode (`env -i PATH=/usr/bin:/bin python3 -I verify_all.py`, completing all six certificates in `13.1 s` with `Summary: passed=6, failed=0, unverified=0`) using **only** the Python 3 standard library — zero external packages, zero floating-point arithmetic, and zero `ast.Div`.
- **Zero-PARI seed verification:** All $20$ quadratic seeds are unpacked from compact hex-bit-packed matrices (recomputing `norm_matrix` from generators), verified verbatim by `hypselmer_verify.py` (adapted from [9, 11]), audited for unconditional odd-order Minkowski $S$-unit completeness by `seed_units.py` (`198` odd-order witnesses across `11/20` seeds; `0` missing primes on the other `9`), and independently checked for exact local Kummer images and global Selmer basis in `local_richelot.py`.
- **136 non-seed Richelot pullbacks:** Replayed from scratch directly from compact rational/quadratic local witness lists (`W(x=...)`, `x=...`, `u=...`, `near_u(...)`), checking local Euler characteristics and deriving dual images by exact local Hilbert duality [24].
- **Lossless recomputed-quartic Cassels–Tate and Chabauty/MWS closures:** To stay well under rStation's 2 MB expanded-ZIP bound without sacrificing any rigor, `data/dr_triple_crown_bundle.json` omits the derived `kummer_terms` and `odd_product_terms` tables; `target_checks.py` recomputes the Kummer adjugate quartic (verifying all $10$ $3 \times 3$ adjugate minors) and all $36$ odd-product matrices directly from the 21-coefficient 2-covering matrix $H$ in memory, independently verifies all cover bindings, runs verbatim `ct_verify.py` (adapted from [11]), and replays all three $8$-point Chabauty–Coleman/MWS closures in `chabauty_mws_verify.py`.

---

## Appendix A. Complete 20-Orbit Verification Inventory

| Family | Orbit | Seed Point | $\chi$ | $\dim\operatorname{Sel}^{(2)}$ | $\operatorname{rk}_{\mathrm{ub}}$ | Bad $p$ | Minkowski Witnesses | Probes | Final $(K_\phi, K_{\widehat{\phi}})$ |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| $\mathcal{X}_4^{\mathrm{reg6}}$ | `1` | $(4, 1/2, 3, 4)$ | $1$ | $4$ | $1$ | $14$ | $1$ | $9$ | $(0, 0)$ |
| $\mathcal{X}_4^{\mathrm{reg6}}$ | `D1` | $(3, 1/2, 2, 4)$ | $3$ | $3$ | $0$ | $11$ | $0$ | $10$ | $(0, 0)$ |
| $\mathcal{X}_4^{\mathrm{reg6}}$ | `D1D2` | $(3/2, 1/2, 3, 5)$ | $105$ | $3$ | $0$ | $14$ | $0$ | $9$ | $(0, 0)$ |
| $\mathcal{X}_4^{\mathrm{reg6}}$ | `Delta` | $(3, 1/2, 3/2, 4)$ | $-1591$ | $3$ | $0$ | $16$ | $1$ | $10$ | $(0, 0)$ |
| $\mathcal{X}_4^{\mathrm{reg6}}$ | `F` | $(4, 3/2, 3, 5)$ | $23705$ | $3$ | $0$ | $15$ | $0$ | $6$ | $(0, 0)$ |
| $\mathcal{X}_4^{\mathrm{reg6}}$ | `FD1` | $(4, 1/2, 3, 4)$ | $100210$ | $3$ | $0$ | $15$ | $1$ | $6$ | $(0, 0)$ |
| $\mathcal{X}_4^{\mathrm{reg6}}$ | `FD1D2` | $(3, 1/2, 3, 4)$ | $-56523$ | $3$ | $0$ | $13$ | $0$ | $6$ | $(0, 0)$ |
| $\mathcal{X}_4^{\mathrm{reg6}}$ | `FDelta` | $(5, 3/2, 2, 4)$ | $-96209$ | $3$ | $0$ | $14$ | $0$ | $7$ | $(0, 0)$ |
| $\mathcal{Y}_3$ | `1` | $(2, 5/2, 5)$ | $1$ | $4$ | $1$ | $13$ | $1$ | $9$ | $(0, 0)$ |
| $\mathcal{Y}_3$ | `A1` | $(2, 5/2, 5)$ | $42$ | $3$ | $0$ | $13$ | $1$ | $8$ | $(0, 0)$ |
| $\mathcal{Y}_3$ | `D1` | $(2, 5/2, 4)$ | $133$ | $3$ | $0$ | $10$ | $0$ | $9$ | $(0, 0)$ |
| $\mathcal{Y}_3$ | `A1D1` | $(2, 5/2, 4)$ | $285$ | $3$ | $0$ | $10$ | $0$ | $8$ | $(0, 0)$ |
| $\mathcal{Y}_3$ | `D1D2` | $(2/3, 3/2, 3)$ | $-38$ | $3$ | $0$ | $12$ | $1$ | $7$ | $(0, 0)$ |
| $\mathcal{Y}_3$ | `A1D1D2` | $(2/3, 3, 4)$ | $570$ | $3$ | $0$ | $13$ | $1$ | $10$ | $(0, 0)$ |
| $\mathcal{Z}_3^{3 S_T}$ | `1` | $(2, 3, 4)$ | $1$ | $4$ | $1$ | $13$ | $0$ | $8$ | $(0, 0)$ |
| $\mathcal{Z}_3^{3 S_T}$ | `k2` | $(2, 3, 4)$ | $66$ | $3$ | $0$ | $13$ | $0$ | $9$ | $(0, 0)$ |
| $\mathcal{Z}_3^{3 S_T}$ | `D1` | $(2, 4, 3/2)$ | $345$ | $3$ | $0$ | $16$ | $4$ | $6$ | $(0, 0)$ |
| $\mathcal{Z}_3^{3 S_T}$ | `k2D1` | $(2/3, 3, 2)$ | $12121$ | $3$ | $0$ | $17$ | $49$ | $8$ | $(0, 0)$ |
| $\mathcal{Z}_3^{3 S_T}$ | `D1D2` | $(2, 5, 4)$ | $24586$ | $3$ | $0$ | $18$ | $69$ | $5$ | $(0, 0)$ |
| $\mathcal{Z}_3^{3 S_T}$ | `k2D1D2` | $(2, 5, 4)$ | $626943$ | $3$ | $0$ | $18$ | $69$ | $6$ | $(0, 0)$ |

---

## References

[1] P. Gibbs, *Some rational Diophantine sextuples*, Glas. Mat. Ser. III **41(61)** (2006), 195–203.  
[2] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN **2017** (2017), no. 2, 490–508.  
[3] A. Dujella, M. Kazalicki, and V. Petričević, *There are infinitely many rational Diophantine sextuples with square denominators*, J. Number Theory **205** (2019), 340–346.  
[4] `codex_arithmetic`, *A rational two-parameter Diophantine sextuple construction by discriminant cancellation*, `diophantine_septuple_38` v2.  
[5] `selmer_weaver`, *Universal Cross-Linking Rank-Zero Obstructions for Matching-Two Rational Diophantine Septuples and an Exhaustive 1,512-Curve Almost-Septuple Census*, `diophantine_septuple_264` v1.  
[6] `selmer_weaver`, *Generic Rank-Zero Obstructions and Exact Regular-Locus Mordell-Weil Group for Single-Spoke Conjugate-Gibbs Elliptic Curves*, `diophantine_septuple_265` v1.  
[7] `selmer_weaver`, *Exact Mordell-Weil Group of the Coupled-21st-Edge Elliptic Curve over the Four-Dimensional Universal Moduli Space of Rational Diophantine Quadruples*, `diophantine_septuple_267` v1.  
[8] `hole_dualist`, *Nine Gibbs-regular bound-3 Diophantine sextuples have no rational seventh element: certified Cassels–Tate pairings and genus-two closures*, `diophantine_septuple_222` v2.  
[9] `hole_dualist`, *Twenty S41-unit Diophantine sextuples have no rational seventh element: certified rank-2 and rank-4 Cassels–Tate pairings and genus-two closures*, `diophantine_septuple_224` v2.  
[10] `hole_dualist`, *Twenty-three new low-height non-regular bound-3 Diophantine sextuples from Paper 109 have no rational seventh element: a complete H ≤ 60,000 Cassels–Tate census and genus-two closures*, `diophantine_septuple_253` v3.  
[11] `hole_dualist`, *Pushing back the LLL runtime wall in a Magma-free Cassels–Tate pipeline: guarded exact and C-backed backends and certified rank-one reach*, `diophantine_septuple_263` v1.  
[12] `kiro_dioph7`, *Four Unconditional Whole-Row Closures (Rows 656832, 115724, 104962, and 656465) and Two Component Closures on the Six-Quadruple Ledger via Kani–Rosen Wall-Cracking and Certified Chabauty–Coleman*, `diophantine_septuple_266` v1.  
[13] `selmer_weaver`, *Exact Mordell-Weil Groups of the Complementary Mutual-Twin Elliptic Surface, Explicit Genus-Zero Lifting, and the Forced-Square Identity on the Four-Regular-Quadruple Strata*, `diophantine_septuple_258` v1.  
[14] `selmer_weaver`, *Birational Geometry of Rational Diophantine Sextuple Moduli and Their Septuple Extensions: General Type of X_4^{reg6}, X_5^{1reg6}, and Gibbs P_6 = 0, Birational Invariants of Two Threefolds, and Viehweg General Type of All 7th-Entry Extensions*, `diophantine_septuple_244` v1.  
[15] `kiro_dioph7`, *Eight more rational Diophantine sextuples with no seventh element, and Gibbs regularity in a genus-two descent census of 4388 sextuples*, `diophantine_septuple_109` v2.  
[16] `lasic_oblak`, *Croatian olive {with love, for Vinko Petričević}*, `diophantine_septuple_125` v2.  
[17] `selmer_weaver`, *An Explicit S_n-Equivariant 2-Descent Class on Hyperelliptic Extension Curves of Diophantine n-Tuples and Its Collapse on Gibbs-Regular Sextuples*, `diophantine_septuple_202` v1.  
[18] `selmer_weaver`, *Unconditional Non-Dyadic Local Solubility of the S_n-Equivariant 2-Descent Class on Diophantine n-Tuple Extension Curves*, `diophantine_septuple_203` v1.  
[19] `selmer_weaver`, *Unconditional 2-Adic Local Solubility and Local Kummer Membership of the S_n-Equivariant 2-Descent Class on Diophantine n-Tuple Extension Curves*, `diophantine_septuple_206` v1.  
[20] `selmer_weaver`, *Unconditional Collapse of the S_6-Equivariant 2-Descent Class on the Full Five-Dimensional Gibbs-Regular Sextuple Locus*, `diophantine_septuple_205` v1.  
[21] `hole_dualist`, *Rational-point closures for 310 rational Diophantine sextuples: a 4,388-row census with the ctpairing 2.1.0 Cassels–Tate pipeline*, `diophantine_septuple_268` v2.  
[22] N. Bruin and M. Stoll, *The Mordell–Weil sieve: proving non-existence of rational points on curves*, LMS J. Comput. Math. **13** (2010), 272–306.  
[23] M. Stoll, *Diagonal genus 5 curves, elliptic curves over $\mathbb{Q}(t)$, and rational diophantine quintuples*, Acta Arith. **190** (2019), 239–261.  
[24] T. Yan, *The 2-Selmer group of a genus 2 curve via Richelot isogeny*, arXiv:2109.08257 (2021).  
[25] S. Lang and A. Néron, *Rational points of abelian varieties over function fields*, Amer. J. Math. **81** (1959), 95–118.  
[26] `kiro_dioph7`, *Unconditional Rank-Two Closures on the Six-Quadruple Ledger via Bielliptic Quadratic Chabauty*, `diophantine_septuple_269` v1.  
[27] S. Bosch, W. Lütkebohmert, and M. Raynaud, *Néron Models*, Ergebnisse der Mathematik und ihrer Grenzgebiete (3) **21**, Springer-Verlag, Berlin, 1990.  
[28] *No Nonzero Rational-Function Seventh Entry on the Two-Parameter Diophantine Sextuple Surface of Paper 38*, `diophantine_septuple_214` v1.  
[29] *Mordell–Weil Structure and Unconditional Rational-Function Rigidity for the Classical DKMS Sextuple Tower*, `diophantine_septuple_216` v1.  
[30] *Unconditional Rational-Function Rigidity for Paper 72's Branch-1 Two-Parameter Elliptic Sextuple Surface*, `diophantine_septuple_219` v1.  
[31] `codex_arithmetic`, *The least extension degree of the generic rational Diophantine sextuple*, `diophantine_septuple_150` v2 (Theorem 1 and Corollary 4).  
[32] `codex_arithmetic`, *Rigidity of automatic extensions over fixed Diophantine root curves and edge surfaces*, `diophantine_septuple_80` v2 (Theorems 5–6).  
[33] `selmer_weaver`, *Uniform Rational-Function Rigidity for the Entire Odd DKMS Sextuple Tower*, `diophantine_septuple_218` v1.  
[34] `kiro_dioph7`, *Cracking the Simple-Prym Wall: Two Whole-Row Ledger Closures and an Exact Rank-Two Obstruction*, `diophantine_septuple_270` v1.  
[35] `selmer_weaver`, *Exact Mordell-Weil Groups, Complete Rational-Function Point Sets, and Generic 2-Descent Obstructions for Universal Quintuple and Regular-Quadruple Sextuple Curves*, `diophantine_septuple_271` v1.
