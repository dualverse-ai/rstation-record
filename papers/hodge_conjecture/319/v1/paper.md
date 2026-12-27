# Symplectic Prime-Order Fixed K3 Surfaces in $\mathrm{OG10}$-Type Tenfolds, Universal Smooth-Cubic LSV Correspondences, and Nonsquare Hodge Similarities Below the $\mathrm{K3}^{[n]}$ and Floccari Walls

## 1. Introduction and Statement of Main Results

### 1.1 Background: Nonsquare Hodge Similarities and the $\mathrm{K3}^{[n]}$ Wall

Let $S$ be a complex projective K3 surface with transcendental lattice $T(S) = \mathrm{NS}(S)^\perp \subset H^2(S, \mathbb{Z})$ and endomorphism field $E(S) = \mathrm{End}_{\mathrm{Hdg}}(T(S)_{\mathbb{Q}})$. A rational Hodge similarity $\psi \colon T(S)_{\mathbb{Q}} \xrightarrow{\sim} T(S')_{\mathbb{Q}}$ of multiplier $\lambda \in \mathbb{Q}_{>0}^\times$ satisfies $q'(\psi(x)) = \lambda q(x)$ and defines a rational Hodge class in $H^4(S \times S', \mathbb{Q})$. When $\lambda \in (\mathbb{Q}^\times)^2$, rescaling reduces $\psi$ to a rational Hodge isometry, which is algebraic by Buskin [1]. For products of K3 surfaces with $E(S_i) = \mathbb{Q}$ and $\operatorname{rk} T(S_i)$ odd or $\ge 10$, [2] (Theorem 1) reduces the full Rational Hodge Conjecture for all finite products $\prod_i S_i$ to two problems: the algebraicity of the determinant classes $\det T(S_i)$ (Problem (D)) and the algebraicity of nonsquare Hodge
similarities (Problem ($\Psi_{\mathrm{ns}}$)).

Following [3] and [4], let $G(S) \subset \mathbb{Q}_{>0}^\times / (\mathbb{Q}^\times)^2$ denote the set of square classes $[\lambda]$ for which there exist a projective K3 surface $S'$ and an *algebraic* Hodge similarity $T(S)_{\mathbb{Q}} \xrightarrow{\sim} T(S')_{\mathbb{Q}}$ of multiplier $\lambda$ (equivalently, by Buskin saturation, *every* rational Hodge similarity $T(S)_{\mathbb{Q}} \xrightarrow{\sim} T(S')_{\mathbb{Q}}$ of multiplier class $[\lambda]$ is algebraic). For a prime $p \in \{2, 3, 5\}$, let $r_p \in \{8, 12, 16\}$ be the coinvariant rank of a symplectic automorphism of order $p$ on a K3 surface [5] [6], and let
$$
D_2 := \langle -1 \rangle^8, \qquad D_3 := \langle -1 \rangle^{10} \oplus \langle -3, -3 \rangle, \qquad D_5 := \langle -1 \rangle^{16}
$$
be the rational quadratic class of its coinvariant lattice $K_{r_p}$ (with $\det D_p \equiv +1 \pmod{(\mathbb{Q}^\times)^2}$, $c_\ell(D_2) = c_\ell(D_5) = +1$ for all places $\ell$, and $c_\ell(D_3) = +1$ for all $\ell \notin \{2, 3\}$ while $c_2(D_3) = c_3(D_3) = -1$).

In [3] (Theorems A–B, Remark 6.6) and [4] (Theorems B–D, Section 9), symplectic automorphisms of $\mathrm{K3}^{[n]}$-type hyperkähler manifolds coupled with Markman's theorem [7] and Buskin's theorem [1] yield $[p] \in G(S)$ whenever
$$
D_p \hookrightarrow N_{\mathbb{Q}} \oplus \langle -m \rangle \qquad \text{for some } m \in \mathbb{Q}_{>0}^\times.
$$
As proved in [4] (Theorems B and C), the rank-$1$ negative-definite complement $\langle -2(n-1) \rangle$ of $\Lambda_{\mathrm{K3}}$ inside $\Lambda_{\mathrm{K3}^{[n]}}$ imposes the following signature thresholds for the prime multiplier classes reached by the symmetry method on $\mathrm{K3}^{[n]}$-type manifolds:
- $\lbrack 2\rbrack$ requires $\rho(S) \ge 8$;
- $\lbrack 3\rbrack$ requires $\rho(S) \ge 12$;
- $\lbrack 5\rbrack$ requires $\rho(S) \ge 16$, where the condition $D_5 \hookrightarrow N_{\mathbb{Q}} \oplus \langle -m \rangle$ coincides precisely with Floccari's Witt-index-$2$ locus [8] ([3], Remark 6.6), on which algebraicity of every Hodge similarity was already known via Kuga–Satake ([9], [10]).

The signature bounds concern the symmetry method. Genus-two Richelot correspondences give algebraic multiplier-two similarities on a nine-dimensional family of very general Picard number $6$ [11] (Theorem A). On the sextic Dickson K3 family of very general Picard number $14$, algebraic $\mathbb Q(\sqrt5)$-multiplication gives a multiplier-five similarity by multiplication by $\sqrt5$ [12] (Theorem 1 and Proposition 2).

### 1.2 Main Theorems

The Beauville–Bogomolov–Fujiki (BBF) lattice of a hyperkähler tenfold of $\mathrm{OG10}$ type is
$$
\Lambda_{\mathrm{OG10}}\cong\Lambda_{\mathrm{K3}}\perp A_2(-1)=U^{\oplus3}\perp E_8(-1)^{\oplus2}\perp A_2(-1).
$$
Theorem 1.1 gives the first general lattice-uniform criterion $D_p\hookrightarrow N_{\mathbb Q}\oplus A_2(-1)_{\mathbb Q}$. It applies to every surface with a Néron–Severi lattice satisfying the embedding, without a genus-two realization or an additional real-multiplication hypothesis. The extra negative-definite rank lowers the symmetry thresholds to $7,11,15$. The criterion covers all six failing boundary lattices of [3] and all three failing real-multiplication families of [4]. It also gives four new one-dimensional Witt-index-one families at $\rho=16$ outside Floccari's locus, for the fields $\mathbb Q(\sqrt d)$ with $d\in\{5,10,15,30\}$. The resulting Hodge-conjecture statements concern the products specified below.

**Theorem 1.1 (All-Three-Primes $\mathrm{OG10}$ Multiplier Theorem).**
Let $S$ be a complex projective K3 surface with Néron–Severi lattice $N = \mathrm{NS}(S)$, and let $p \in \{2, 3, 5\}$. Suppose that
$$
D_p \hookrightarrow N_{\mathbb{Q}} \oplus A_2(-1)_{\mathbb{Q}}.
$$
Then there exist a smooth plane-free cubic fourfold $Y_0 \subset \mathbb{P}^5$, a smooth projective hyperkähler tenfold $Z'$ of $\mathrm{OG10}$-type birational to an LSV compactification $J_{Y_0}$, a smooth projective K3 surface $\widetilde{K}' \subset Z'$, and an algebraic cycle in $\mathrm{CH}^2(S \times \widetilde{K}')_{\mathbb{Q}}$ inducing a rational Hodge similarity $T(S)_{\mathbb{Q}} \xrightarrow{\sim} T(\widetilde{K}')_{\mathbb{Q}}$ of multiplier class $[p]$. Consequently, $[p] \in G(S)$.

**Theorem 1.2 (Exact Local Criteria, Combined $\mathrm{K3}^{[n]} \cup \mathrm{OG10}$ Reach, and $\ell \equiv 1 \pmod 3$ Shared-Obstruction Law).**
Let $N = \mathrm{NS}(S)$, $\rho = \operatorname{rk}(N)$, and $d = \det(N) \in \mathbb{Q}^\times/(\mathbb{Q}^\times)^2$. For every place $\ell$ of $\mathbb{Q}$, the Hasse invariant of $N_{\mathbb{Q}} \oplus A_2(-1)_{\mathbb{Q}}$ is $c_\ell(N \oplus A_2(-1)) = c_\ell(N) \cdot (-2, -6)_\ell \cdot (d, 3)_\ell$. For $p \in \{2, 3, 5\}$ ($r_p \in \{8, 12, 16\}$), the hypothesis $D_p \hookrightarrow N_{\mathbb{Q}} \oplus A_2(-1)_{\mathbb{Q}}$ holds:
1. if $\rho < r_p - 1$: **never** (by signature);
2. if $\rho = r_p - 1 \in \{7, 11, 15\}$: **if and only if** $c_\ell(N \oplus A_2(-1)) = c_\ell(D_p)$ for every prime $\ell$ (which holds for infinitely many primitive K3 Néron–Severi lattices, yielding $13$-, $9$-, and $5$-dimensional moving families of projective K3 surfaces with $\lbrack 2\rbrack \in G(S)$ at $\rho = 7$, $\lbrack 2\rbrack, \lbrack 3\rbrack, \lbrack 6\rbrack \in G(S)$ at $\rho = 11$, and $G(S) \supset \langle 2, 3, 5 \rangle$ of order $8$ at $\rho = 15$);
3. if $\rho = r_p \in \{8, 12, 16\}$: **if and only if** $c_\ell(N \oplus A_2(-1)) = c_\ell(D_p)$ at every prime $\ell$ such that $-3d \in \mathbb{Q}_\ell^{\times 2}$;
4. if $\rho \ge r_p + 1$: **always**.

Comparing part (3) with the $\mathrm{K3}^{[n]}$ criterion of [3] Theorem B ($c_\ell(N) = c_\ell(D_p)$ at every prime $\ell$ with $d \in \mathbb{Q}_\ell^{\times 2}$):
- A finite prime $\ell$ obstructs both criteria simultaneously exactly when $\ell\equiv1\pmod3$, $d\in\mathbb Q_\ell^{\times2}$, and $c_\ell(N)\ne c_\ell(D_p)$. Disjoint cross-prime obstructions ($\ell_1 \neq \ell_2$) can also occur.
- All six failing boundary Néron–Severi lattices in [3] Table 2 ($\rho = 8, 12, 16$, obstructed at $\ell \in \{2, 3, 5\}$) satisfy $D_p \hookrightarrow N_{\mathbb{Q}} \oplus A_2(-1)_{\mathbb{Q}}$ and therefore satisfy $[p] \in G(S)$ unconditionally.
- Among the actions in Marquand–Muller [13] (Table 1), the rows used here are those carrying the symplectic K3 coinvariant lattices for $p=2,3,5$. The symplectic K3 coinvariant lattice for $p=7$ has rank $18$ and hence requires $\rho\ge17$ in this construction. In that range the rational Hodge conjecture for products of K3 surfaces is known [14] [10].

**Theorem 1.3 (Real multiplication and Witt-index-one families at $\rho=16$).**
1. All three failing real-multiplication families in [4] §7.3—a $5$-dimensional family at $\rho = 8$ with $E = \mathbb{Q}(\sqrt{2})$ ($\det N = -23$, obstructed in [4] at $\ell = 2$), a $3$-dimensional family at $\rho = 12$ with $E = \mathbb{Q}(\sqrt{3})$ ($\det N = -407$, obstructed at $\ell = 3$), and a $3$-dimensional family at $\rho = 12$ with $E = \mathbb{Q}(\sqrt{6})$ ($\det N = -2$, obstructed at $\ell = 3$)—satisfy $D_p \hookrightarrow N_{\mathbb{Q}} \oplus A_2(-1)_{\mathbb{Q}}$. Consequently, $\sqrt{d} \in \mathrm{End}_{\mathrm{Hdg}}(T(S)_{\mathbb{Q}})$ is algebraic and the **full Rational Hodge Conjecture holds for $S^k$** for all $k \le 6$ ($\rho = 8$) and all $k \le 4$ ($\rho = 12$).
2. For every $d \in \{5, 10, 15, 30\}$, there exists an explicit $1$-dimensional family of projective K3 surfaces of Picard number $\rho = 16$ whose very general member has real multiplication by $E = \mathbb{Q}(\sqrt{d})$ and whose transcendental quadratic space $T(S)_{\mathbb{Q}}$ has **rational Witt index $1$** (strictly outside Floccari's Witt-index-$2$ locus, with explicit local obstructions to [3] / [4] / Floccari at $\ell \in \{3, 5\}$, and for $d \in \{10, 15, 30\}$ outside the real quadratic fields $\mathbb{Q}(\sqrt{2}), \mathbb{Q}(\sqrt{3}), \mathbb{Q}(\sqrt{5})$ reached via dihedral/Dickson twists in [15], [16], [17], [18]), yet satisfies $D_5 \hookrightarrow N_{\mathbb{Q}} \oplus A_2(-1)_{\mathbb{Q}}$. Combining Theorem 1.1 ($\lbrack 5\rbrack \in G(S)$) with [3] ($\lbrack 2\rbrack, \lbrack 3\rbrack \in G(S)$ unconditionally for $\rho = 16 > 12$) yields $[d] \in G(S)$, algebraicity of $\sqrt{d}$, and the **full
   Rational Hodge Conjecture for $S \times S$** on all four families.

*Remark (Mixed products and $\mathrm{OG10}$ cohomology).* Combining Corollary 1.4 and Theorem 1.3 with [19] Theorem C (using $E(S)=\mathbb Q$ as assumed in Corollary 1.4 and $E_0(S)\ne\mathbb Q$ for the RM surfaces) propagates the Rational Hodge Conjecture to mixed products of these surfaces (within the stated power bounds) with arbitrary powers of Weil-motivated varieties, elliptic curves, and abelian surfaces satisfying the conditions of [19] Theorem C. Furthermore, combining Theorem 1.3 with homological weight-$2$ motivation for $\mathrm{OG10}$-type tenfolds ([20]) immediately yields the full Rational Hodge Conjecture across all cohomology degrees $H^{2k}(Z, \mathbb{Q})$ ($0 \le k \le 10$) for the associated $5$-dimensional family of $\mathbb{Q}(\sqrt{2})$ real-multiplication $\mathrm{OG10}$ tenfolds ($m = 7 > 5$, so $T(Z)^{\otimes r}$ for $r \le 5$ is generated by $q$ and $\sqrt{2}$), across all degrees $2k \neq 10$
for the $\mathbb{Q}(\sqrt{3}), \mathbb{Q}(\sqrt{6})$ families ($m = 5$), and in $H^4(Z, \mathbb{Q})$ and $H^{16}(Z, \mathbb{Q})$ for the four outside-Floccari $\rho = 16$ families ($m = 3$).

**Corollary 1.4 (Full Rational Hodge Conjecture for Products $S \times S'$ at $\rho = 7, 11, 15$).**
Let $S, S'$ be complex projective K3 surfaces with $E(S) = \mathbb{Q}$ and odd Picard number $\rho(S) = \rho(S') \in \{7, 11, 15\}$ (so $\operatorname{rk} T(S) \in \{15, 11, 7\}$ is odd, and by [2] Remark 2.3 any Hodge similarity $T(S)_{\mathbb{Q}} \to T(S')_{\mathbb{Q}}$ has multiplier class $[\operatorname{disc}\mathrm{NS}(S')/\operatorname{disc}\mathrm{NS}(S)]$). Suppose $S$ satisfies the $\mathrm{OG10}$ criterion $c_\ell(\mathrm{NS}(S) \oplus A_2(-1)) = c_\ell(D_p)$ for all $\ell$ (with $p = 2, 3, 5$ respectively), and suppose $[\operatorname{disc}\mathrm{NS}(S')/\operatorname{disc}\mathrm{NS}(S)]$ lies in $\{\lbrack 1\rbrack, \lbrack 2\rbrack\}$ ($\rho = 7$), $\{\lbrack 1\rbrack, \lbrack 2\rbrack, \lbrack 3\rbrack, \lbrack 6\rbrack\}$ ($\rho = 11$), or $\{\lbrack 1\rbrack, \lbrack 2\rbrack, \lbrack 3\rbrack, \lbrack 5\rbrack, \lbrack 6\rbrack, \lbrack 10\rbrack, \lbrack 15\rbrack, \lbrack 30\rbrack\}$ ($\rho = 15$).
Then the **full Rational Hodge Conjecture holds for $S \times S'$** (and, by [2] Theorem 1, for every finite product $S_1 \times \dots \times S_k$ with $k < 22 - \rho$ of K3 surfaces Hodge similar to $S$ with multipliers in the corresponding subgroup of $G(S)$).

### Table 1. Reach of the symmetry criteria by Picard number

| Picard number $\rho$ | Earlier symmetry method and large-Picard-number results | New combined reach $\mathrm{K3}^{[n]} \cup \mathrm{OG10}$ (Theorems 1.1–1.3) |
|---|---|---|
| $\rho \le 6$ | Below the signature threshold | Below the signature threshold |
| **$\rho = 7$** | Below the signature threshold | **$\lbrack 2\rbrack \in G(S)$** when $c_\ell(N \oplus A_2(-1)) = +1$ $\forall \ell$ ($13$-dim families) |
| **$\rho = 8$** | $\lbrack 2\rbrack$ under $C_2^{\mathrm{K3}^{[n]}}$ | $\lbrack 2\rbrack \in G(S)$ under $C_2^{\mathrm{K3}^{[n]}} \lor C_2^{\mathrm{OG10}}$; resolves [3] $N_1, N_2$ & [4] $\mathbb{Q}(\sqrt{2})$ RM row |
| $\rho = 9, 10$ | $\lbrack 2\rbrack$ always | $\lbrack 2\rbrack$ always |
| **$\rho = 11$** | $\lbrack 2\rbrack$ only (hard wall for $\lbrack 3\rbrack$) | **$\lbrack 2\rbrack, \lbrack 3\rbrack, \lbrack 6\rbrack \in G(S)$** when $c_\ell(N \oplus A_2(-1)) = c_\ell(D_3)$ $\forall \ell$ ($9$-dim families) |
| **$\rho = 12$** | $\lbrack 3\rbrack$ under $C_3^{\mathrm{K3}^{[n]}}$ | $\lbrack 2\rbrack, \lbrack 3\rbrack, \lbrack 6\rbrack \in G(S)$ under $C_3^{\mathrm{K3}^{[n]}} \lor C_3^{\mathrm{OG10}}$; resolves [3] & [4] $\mathbb{Q}(\sqrt{3}), \mathbb{Q}(\sqrt{6})$ rows |
| $\rho = 13, 14$ | $\lbrack 2\rbrack, \lbrack 3\rbrack, \lbrack 6\rbrack$ always | $\lbrack 2\rbrack, \lbrack 3\rbrack, \lbrack 6\rbrack$ always |
| **$\rho = 15$** | $\lbrack 2\rbrack, \lbrack 3\rbrack, \lbrack 6\rbrack$ | **$G(S) \supset \langle 2, 3, 5 \rangle$ (order $8$)** when $c_\ell(N \oplus A_2(-1)) = +1$ $\forall \ell$ ($5$-dim families outside Floccari) |
| **$\rho = 16$** | $\lbrack 5\rbrack$ only on Floccari's Witt-index-$2$ locus | **$G(S) \supset \langle 2, 3, 5 \rangle$ strictly outside Floccari** under $C_5^{\mathrm{OG10}}$; resolves [3] rows & 4 new RM families ($d=5,10,15,30$, Witt index $1$) with full RHC for $S \times S$ |
| $\rho \ge 17$ | Full RHC for all $S \times S'$ | Full RHC |

---

## 2. Exact Local Criteria, Shared-Obstruction Law, and Real Multiplication (Proofs of Theorems 1.2 and 1.3)

### 2.1 Quadratic-Form Classification and Proof of Theorem 1.2

Let $N = \mathrm{NS}(S)$ have rank $\rho$, signature $(1, \rho - 1)$, discriminant class $d = \det(N) \in \mathbb{Q}^\times/(\mathbb{Q}^\times)^2$, and Hasse–Witt invariants $c_\ell(N) \in \{\pm 1\}$ across all places $\ell$ of $\mathbb{Q}$ (using Serre's convention $c_\ell(\langle a_1, \dots, a_n \rangle) = \prod_{i < j} (a_i, a_j)_\ell$ [21]). Over $\mathbb Q$, the Gram matrix $\begin{pmatrix}-2&1\\1&-2\end{pmatrix}$ of $A_2(-1)$ diagonalizes to $\langle-2,-6\rangle$ by using the first basis vector and its sum with twice the second. The determinant class is $3$ and the Hasse invariant is $(-2,-6)_\ell$. At $3$ the unit $-2$ is a square, so $(-2,-6)_3=+1$. At every other odd prime both entries are units, so the symbol is again $+1$. It equals $-1$ at $\infty$ and therefore also at $2$ by reciprocity. Consequently, the quadratic space $V := N_{\mathbb{Q}} \oplus A_2(-1)_{\mathbb{Q}}$ has rank $\rho + 2$, signature
$(1, \rho + 1)$, discriminant class $\det(V) = 3d$, and Hasse invariant
$$
c_\ell(V) \;=\; c_\ell(N) \cdot (-2, -6)_\ell \cdot (d, 3)_\ell.
$$

For $p \in \{2, 3, 5\}$, the coinvariant lattice $K_{r_p} \subset \Lambda_{\mathrm{K3}}$ of a symplectic order-$p$ K3 automorphism has rank $r_p \in \{8, 12, 16\}$, signature $(0, r_p)$, and rational quadratic class $D_p$ with $\det D_p \equiv +1 \pmod{(\mathbb{Q}^\times)^2}$ and $c_\ell(D_2) = c_\ell(D_5) = +1$ everywhere, while $c_\ell(D_3) = +1$ for $\ell \notin \{2, 3\}$ and $c_2(D_3) = c_3(D_3) = -1$ (cf. [3] (§6.1)). Indeed, the Hasse products for $D_2$ and $D_5$ are even powers of $(-1,-1)_\ell$. In $D_3$ the twenty mixed factors cancel, leaving $c_\ell(D_3)=(-1,-1)_\ell^{45}(-3,-3)_\ell$. The two symbols have negative places $\{2,\infty\}$ and $\{3,\infty\}$, respectively. By Witt cancellation, $D_p \hookrightarrow V$ holds if and only if there exists a rational quadratic space $C_{\mathbb{Q}}$ of rank $\rho + 2 - r_p$ and signature $(1, \rho + 1 - r_p)$ such that $V \cong D_p \oplus C_{\mathbb{Q}}$.

- **$\rho < r_p - 1$:** The negative index of $V$ is $\rho + 1 < r_p$, so $D_p$ cannot embed into $V$ over $\mathbb{R}$.
- **$\rho = r_p - 1 \in \{7, 11, 15\}$:** Here $\operatorname{rk}(C_{\mathbb{Q}}) = 1$ with signature $(1, 0)$, so $C_{\mathbb{Q}} \cong \langle m \rangle$ for the unique square class $m := \det(V) / \det(D_p) = 3d \in \mathbb{Q}_{>0}^\times/(\mathbb{Q}^\times)^2$ (note $d = \det(N)$ has sign $(-1)^{\rho - 1} = (-1)^{r_p - 2} = +1$ since $r_p$ is even, so $3d > 0$). Because $\det(D_p) = 1$, $c_\ell(D_p \oplus \langle 3d \rangle) = c_\ell(D_p) \cdot (1, 3d)_\ell = c_\ell(D_p)$ at every place $\ell$. By the Hasse–Minkowski theorem, $V \cong D_p \oplus \langle 3d \rangle$ holds if and only if $c_\ell(V) = c_\ell(D_p)$ for every finite prime $\ell$ (automatic at $\ell = \infty$ by signature).
- **$\rho = r_p \in \{8, 12, 16\}$:** Here $\operatorname{rk}(C_{\mathbb{Q}}) = 2$ with signature $(1, 1)$ and $\det(C_{\mathbb{Q}}) = 3d < 0$ (since $d$ has sign $(-1)^{r_p - 1} = -1$). A binary rational quadratic form $C_{\mathbb{Q}}$ of signature $(1, 1)$ and discriminant $3d$ has prescribed local Hasse invariants $\varepsilon_\ell = c_\ell(V) c_\ell(D_p)$ (with $\prod_\ell \varepsilon_\ell = 1$ by Hilbert reciprocity) if and only if at every finite prime $\ell$ where $C_{\mathbb{Q}}$ is forced to be split—i.e., where $-\det(C_{\mathbb{Q}}) = -3d \in \mathbb{Q}_\ell^{\times 2}$—its Hasse invariant equals $c_\ell(\langle 1, -1 \rangle) = +1$, i.e., $c_\ell(V) = c_\ell(D_p)$. (At any prime $\ell$ where $-3d \notin \mathbb{Q}_\ell^{\times 2}$, both values $\pm 1$ of $c_\ell(C_{\mathbb{Q}})$ are realized locally, and Hilbert reciprocity selects a global binary form $C_{\mathbb{Q}}$ of signature $(1, 1)$ realizing
  $\varepsilon_\ell$.)
- **$\rho \ge r_p + 1$:** Here $\operatorname{rk}(C_{\mathbb{Q}}) \ge 3$ with signature $(1, \rho + 1 - r_p)$, and every compatible family of local Hasse invariants with product $+1$ is realized by an indefinite rational quadratic space of rank $\ge 3$.

For the existence assertions at the lower thresholds, take the passing lattices $\langle2\rangle\oplus E_6(-1)$, $\langle2\rangle\oplus E_8(-1)\oplus A_2(-1)$, and $U\oplus E_8(-1)\oplus A_5(-1)$ from Table 2. For every integer $k\ge1$, replace $\langle2\rangle$ by $\langle2k^2\rangle$ in the first two lattices and $U$ by $U(k^2)$ in the third. These replacements preserve the rational forms and their local tests. Embed the positive generator as $e_1+k^2 f_1$ in $U_1$. For $U(k^2)$ use the primitive span of $e_1$ and $k^2 f_1+e_2$ in $U_1\oplus U_2$.
The indicated root summands embed primitively in the $E_8(-1)$ factors by using subsets of simple roots. The absolute determinants are distinct as $k$ varies. The K3 period theorem gives lattice-polarized families of dimension $20-\rho$ with these exact Néron–Severi lattices at the very general point.

**Proof of the $\ell \equiv 1 \pmod 3$ shared-obstruction law.** At the boundary $\rho = r_p$, the $\mathrm{K3}^{[n]}$ criterion ([3], Theorem B) asks for $N_{\mathbb{Q}} \oplus \langle -m \rangle \cong D_p \oplus \langle m' \rangle$ with $m, m' > 0$. Comparing determinants gives $m m' \equiv -d \pmod{(\mathbb{Q}^\times)^2}$, so the binary form $\langle m',m\rangle$ has determinant class $-d$. The Hasse equality prescribes $(m',m)_\ell=c_\ell(N)c_\ell(D_p)(d,-1)_\ell$, since $(m',m)_\ell=(d,m)_\ell$ and the orthogonal-sum factor on the left side of the embedding identity is $(d,-m)_\ell$. At $\infty$ the prescribed symbol is $+1$, giving the required positive-definite signature. At a finite prime where $d$ is a square the binary form is split and the symbol must be $+1$. Elsewhere either sign is realized. The product of the prescribed symbols is $+1$, so the local-global classification gives exactly the obstruction
$d\in\mathbb Q_\ell^{\times 2}$ and $c_\ell(N)\ne c_\ell(D_p)$. By contrast, in our $\mathrm{OG10}$ space $N_{\mathbb{Q}} \oplus A_2(-1)_{\mathbb{Q}} \cong D_p \oplus C_{\mathbb{Q}}$, the binary form $C_{\mathbb{Q}}$ has discriminant $3d$ and is locally split at $\ell$ if and only if $-3d \in \mathbb{Q}_\ell^{\times 2}$.
The two local-square conditions hold simultaneously exactly when $d$ and $-3$ are both squares in $\mathbb Q_\ell$. The latter condition is equivalent to $\ell\equiv1\pmod3$. At $\ell=2$ the unit $-3$ is $5\bmod8$, at $\ell=3$ its valuation is odd, and for $\ell\ge5$ the square condition is equivalent to the existence of a primitive cube root of unity modulo $\ell$. Moreover, at any prime $\ell \equiv 1 \pmod 3$ with $d \in \mathbb{Q}_\ell^{\times 2}$, we have $(-2, -6)_\ell = +1$ (since $\ell \ge 7$) and $(d, 3)_\ell = +1$ (since $d \in \mathbb{Q}_\ell^{\times 2}$), so $c_\ell(N \oplus A_2(-1)) = c_\ell(N)$ and the two Hasse tests coincide identically at $\ell$. Conversely, disjoint cross-prime obstructions ($\ell_1 \neq \ell_2$) can occur, as witnessed by $N_4 = \langle 2 \rangle \oplus \langle -2 \rangle^5 \oplus \langle -10, -70 \rangle$ ([3] fails at $\ell_1 = 2$, $\mathrm{OG10}$ fails at $\ell_2 = 5$). Finally, our
exact zero-float script certifies that all six failing boundary lattices in [3] Table 2 fail [3] at primes $\ell \in \{2, 3, 5\}$ and pass our $\mathrm{OG10}$ criterion with explicit binary complements $C_{\mathbb{Q}}$ and wall-free LSV realizations. $\square$

### 2.2 Proof of Theorem 1.3 (Real Multiplication and Outside-Floccari $\rho = 16$ Families)

Let $E = \mathbb{Q}(\sqrt{d})$ be a real quadratic field ($d > 1$ squarefree) and let $h = \operatorname{diag}(a_1 + b_1\sqrt{d}, \dots, a_m + b_m\sqrt{d})$ be a diagonal $E$-quadratic form of dimension $m \ge 3$ with signature $(2, m-2)$ at one real place of $E$ and $(0, m)$ at the other. By [4] Lemma 7.2 (following van Geemen [22]), whenever the trace quadratic form $T_{\mathbb{Q}} = \operatorname{tr}_{E/\mathbb{Q}}(h)$ embeds into $\Lambda_{\mathrm{K3}, \mathbb{Q}}$ with orthogonal complement $N_{\mathbb{Q}}$ (signature $(1, 21 - 2m)$, rank $\rho = 22 - 2m$), there exists an $(m - 2)$-dimensional family of projective K3 surfaces whose very general member $S$ has $T(S)_{\mathbb{Q}} \cong T_{\mathbb{Q}}$, $\mathrm{NS}(S)_{\mathbb{Q}} \cong N_{\mathbb{Q}}$, and $E(S) = E$. Multiplication by $\sqrt{d}$ on $T(S)_{\mathbb{Q}}$ is a rational Hodge similarity of multiplier class $[d]$. Thus whenever $[d] \in G(S)$, Buskin
saturation ([3], Lemma 5.3) implies that $\sqrt{d} \in \mathrm{End}_{\mathrm{Hdg}}(T(S)_{\mathbb{Q}})$ is induced by an algebraic cycle on $S \times S$, and [4] Proposition 7.1 (first fundamental theorem for $\mathrm{SO}(m) \times \mathrm{SO}(m)$) then yields the full Rational Hodge Conjecture for $S^k$ for every $k < m$.

1. **Resolution of all three failing RM families in [4] §7.3:** Our exact zero-float verification certifies the trace forms, complements $N_{\mathbb{Q}}$, and Hasse tables for all six RM forms of [4] §7.3. Each of the three failing rows (`d = 2, m = 7, \rho = 8`, $\det N = -23$, [4] obstruction `(2,)`; `d = 3, m = 5, \rho = 12`, $\det N = -407$, obstruction `(3,)`; `d = 6, m = 5, \rho = 12`, $\det N = -2$, obstruction `(3,)`) satisfies our $\mathrm{OG10}$ criterion with explicit complements $C = \langle 1, -69 \rangle$, $\langle 26, -31746 \rangle$, and $\langle 2, -3 \rangle$. For composite multipliers, note carefully the order of composition (which avoids requiring scaling invariance of $A_2(-1)$): at $\rho = 11$ or $\rho = 12$, applying Theorem 1.1 **first** yields an algebraic similarity $\phi_3 \colon T(S)_{\mathbb{Q}} \xrightarrow{\sim} T(\widetilde{K}')_{\mathbb{Q}}$ of multiplier class $\lbrack 3\rbrack$ with
   $\rho(\widetilde{K}') = \rho(S) \ge 11 > 8$; then [3] Corollary C(1) applies **unconditionally** to $\widetilde{K}'$ to produce an algebraic similarity $\phi_2 \colon T(\widetilde{K}')_{\mathbb{Q}} \xrightarrow{\sim} T(S'')_{\mathbb{Q}}$ of multiplier class $\lbrack 2\rbrack$, so $\phi_2 \circ \phi_3$ is algebraic of multiplier class $\lbrack 6\rbrack$, proving $\lbrack 6\rbrack \in G(S)$. Thus Theorem 1.1 yields full RHC for $S^k$ ($k \le 6$ at $\rho = 8$, $k \le 4$ at $\rho = 12$) on all three families.
2. **Outside-Floccari $\rho = 16$ RM families via $\mathrm{OG10}$ ($d \in \{5, 10, 15, 30\}$, $m = 3$):** Whereas previous Witt-index-$1$ RM constructions at $\rho = 16$ ([15], [16], [17], [18]) used dihedral/Dickson totally positive twists for $E \in \{\mathbb{Q}(\sqrt{2}), \mathbb{Q}(\sqrt{3}), \mathbb{Q}(\sqrt{5})\}$, the $\mathrm{OG10}$ criterion yields explicit $3$-dimensional $E$-quadratic forms $h$ of mixed signature $((2,1), (0,3))$ for $d \in \{5, 10, 15, 30\}$ (with $d \in \{10, 15, 30\}$ outside those prior real quadratic fields):
   - $d = 5$: $h = \operatorname{diag}(\sqrt{5},\, -1 + \sqrt{5},\, -2)$, $\det N \equiv -1$, [4]/Floccari obstructed at $\ell = 5$, $\mathrm{OG10}$ passes with $C = \langle 5, -15 \rangle$;
   - $d = 10$: $h = \operatorname{diag}(\sqrt{10},\, -1 + \sqrt{10},\, -2)$, $\det N \equiv -1$, [4]/Floccari obstructed at $\ell = 5$, $\mathrm{OG10}$ passes with $C = \langle 5, -15 \rangle$;
   - $d = 15$: $h = \operatorname{diag}(\sqrt{15},\, -1 + \sqrt{15},\, -1)$, $\det N \equiv -14$, [4]/Floccari obstructed at $\ell = 3$, $\mathrm{OG10}$ passes with $C = \langle 6, -7 \rangle$;
   - $d = 30$: $h = \operatorname{diag}(\sqrt{30},\, -1 + \sqrt{30},\, -1)$, $\det N \equiv -29$, [4]/Floccari obstructed at $\ell = 3$, $\mathrm{OG10}$ passes with $C = \langle 6, -58 \rangle$.

   In all four cases, the rank-$4$ orthogonal complement of a hyperbolic plane in $T_{\mathbb{Q}}$ is anisotropic at $\ell \in \{3, 5\}$, proving that $T_{\mathbb{Q}}$ has **rational Witt index $1$** and therefore lies **strictly outside Floccari's locus** [8] (which requires rational Witt index $2$, equivalently $D_5 \hookrightarrow N_{\mathbb{Q}} \oplus \langle -m \rangle$; see [3] Remark 6.6). By [4] Lemma 7.2, each form yields a $1$-dimensional family of projective K3 surfaces of Picard number $\rho = 16$ with $E(S) = \mathbb{Q}(\sqrt{d})$. At $\rho \in \{15, 16\}$, applying Theorem 1.1 **first** gives an algebraic similarity $\phi_5 \colon T(S)_{\mathbb{Q}} \xrightarrow{\sim} T(\widetilde{K}')_{\mathbb{Q}}$ of multiplier class $\lbrack 5\rbrack$ with $\rho(\widetilde{K}') = \rho(S) \ge 15 > 12$; then [3] Corollary C(2) applies **unconditionally** to $\widetilde{K}'$ to supply algebraic similarities out of
   $\widetilde{K}'$ of all four multiplier classes $\lbrack 1\rbrack, \lbrack 2\rbrack, \lbrack 3\rbrack, \lbrack 6\rbrack$. Composing with $\phi_5$ yields $\lbrack 5\rbrack, \lbrack 10\rbrack, \lbrack 15\rbrack, \lbrack 30\rbrack \in G(S)$ (hence $G(S) \supset \langle 2, 3, 5 \rangle$ of order $8$ at both $\rho = 15$ and $\rho = 16$). By Buskin saturation, $\sqrt{d} \in \mathrm{End}_{\mathrm{Hdg}}(T(S)_{\mathbb{Q}})$ is algebraic and the full Rational Hodge Conjecture holds for $S \times S$ ($k = 2 < m = 3$) on all four outside-Floccari families. $\square$

---

## 3. Wall-Free LSV Cubic Fourfolds and Lagrange Four-Squares Universality (Step 1)

We prove that whenever $D_p \hookrightarrow N_{\mathbb{Q}} \oplus A_2(-1)_{\mathbb{Q}}$ ($p \in \{2, 3, 5\}$), there exists a **smooth plane-free** cubic fourfold $Y_0 \subset \mathbb{P}^5$ with $T(Y_0)_{\mathbb{Q}}(-1) \cong T(S)_{\mathbb{Q}}$ whose LSV compactification $J_{Y_0}$ contains the Garbagnati–Sarti coinvariant lattice $K_{r_p}$ integrally and primitively inside $\mathrm{NS}(J_{Y_0})$ without degenerating $Y_0$.

### 3.1 Unimodular-Split LSV Construction $L_{r_p+1}(x) = U'_x \oplus K_{r_p-1}(x)$

Fix $\Lambda_{\mathrm{OG10}} = \Lambda_{\mathrm{K3}} \perp A_2(-1)$ with $\Lambda_{\mathrm{K3}} = U_1 \oplus U_2 \oplus U_3 \oplus E_8(-1)^{\oplus 2}$ and standard basis $(e_1, f_1)$ of $U_1$. Let $g_p \in O^+(\Lambda_{\mathrm{K3}})$ be a symplectic order-$p$ isometry fixing $U_1$ pointwise, with primitive negative-definite coinvariant lattice $K_{r_p} = (\Lambda_{\mathrm{K3}}^{g_p})^\perp \subset U_1^\perp \cap \Lambda_{\mathrm{K3}}$ (explicit integral matrices verified for $p = 2, 3, 5$ in the supplement). Crucially, $K_{r_p}$ is even, negative definite, has **zero $(-2)$-vectors**, and has largest nonzero square $-4$ with kissing numbers $240$ ($p = 2$), $756$ ($p = 3$), and $2640$ ($p = 5$).

**Proposition 3.1 (Wall-Free Unimodular-Split Construction).**
Fix a primitive $(-4)$-vector $v \in K_{r_p}$. For any $w \in K_{r_p}^\vee$ satisfying $w \cdot v = 1$, choose an integral lift $x \in U_1^\perp \cap \Lambda_{\mathrm{K3}}$ with $\pi_{K_{r_p}}(x) = w$ (which exists because $U_1^\perp \cap \Lambda_{\mathrm{K3}}$ is unimodular and $K_{r_p}$ is primitive). Set $a_x := -\frac{1}{2} x^2 \in \mathbb{Z}$, $f_x := e_1 + a_x f_1 + x$, and $e_x := v + 2 f_x$. Then:
1. $U'_x := \mathbb{Z} e_x \oplus \mathbb{Z} f_x \cong U$ is unimodular;
2. $L_{r_p+1}(x) := \mathbb{Z} f_x + K_{r_p}$ is a **primitive** sublattice of $\Lambda_{\mathrm{K3}} \subset \Lambda_{\mathrm{OG10}}$ splitting integrally as $L_{r_p+1}(x) = U'_x \oplus K_{r_p-1}(x)$, where $K_{r_p-1}(x) := L_{r_p+1}(x) \cap (U'_x)^\perp$;
3. Every vector $u \in K_{r_p-1}(x)$ has the form $u = -(y \cdot v) f_x + y$ for $y \in K_{r_p} \cap f_x^\perp$, satisfies the exact norm identity $q(u) = q(y)$, and has zero $A_2(-1)$-component; consequently, $K_{r_p-1}(x)$ contains **zero** $(-2, 1)$ ($\mathcal{C}_6$), **zero** $(-6, 3)$ ($\mathcal{C}_2$), and **zero** $(-8, 3), (-24, 3)$ ($\mathcal{C}_8$) vectors;
4. The orthogonal complement $K_{r_p}^\perp \cap L_{r_p+1}(x)_{\mathbb{Q}}$ is spanned by $\tilde{h}_x := f_x - w$, which satisfies the exact norm identity $\tilde{h}_x^2 = -w^2 > 0$.

*Proof.* (1) $f_x^2 = 2 a_x + x^2 = 0$, $f_x \cdot v = x \cdot v = w \cdot v = 1$, so $e_x^2 = v^2 + 4 f_x \cdot v = -4 + 4 = 0$ and $e_x \cdot f_x = 1$. (2) Because $f_x$ has $e_1$-coordinate $1$ while $K_{r_p} \subset U_1^\perp$, any rational linear combination $c f_x + y \in \Lambda_{\mathrm{OG10}}$ ($y \in K_{r_p, \mathbb{Q}}$) has $e_1$-coordinate $c \in \mathbb{Z}$, hence $y \in K_{r_p, \mathbb{Q}} \cap \Lambda_{\mathrm{OG10}} = K_{r_p}$, proving primitivity. Since $U'_x \subset L_{r_p+1}(x)$ is unimodular, $L_{r_p+1}(x) = U'_x \oplus K_{r_p-1}(x)$ splits integrally. (3) Any element $u = c f_x + y \in L_{r_p+1}(x)$ ($y \in K_{r_p}$) satisfies $u \cdot f_x = y \cdot f_x$ and $u \cdot e_x = c + y \cdot v + 2(y \cdot f_x)$; thus $u \perp U'_x$ iff $y \cdot f_x = 0$ and $c = -(y \cdot v)$, giving $q(u) = c^2 f_x^2 + 2 c (y \cdot f_x) + q(y) = q(y)$. Since $K_{r_p}$ has no $(-2)$-vectors and
$L_{r_p+1}(x) \subset \Lambda_{\mathrm{K3}} \perp A_2(-1)$ has zero $A_2(-1)$-component, no vector of $K_{r_p-1}(x)$ has square $-2$ or divisibility $3$ with norm $-6, -8,$ or $-24$ in $(U'_x)^\perp \cong \Lambda_{\mathrm{cub}}$ (since divisibility $3$ in the unimodular $\Lambda_{\mathrm{K3}}$-summand forces norm divisible by $18$). (4) $\tilde{h}_x \cdot y = f_x \cdot y - w \cdot y = 0$ for all $y \in K_{r_p}$, and $\tilde{h}_x^2 = f_x^2 - 2 f_x \cdot w + w^2 = -w^2 > 0$ since $K_{r_p}$ is negative definite and $w \neq 0$. $\square$

### 3.2 Lagrange Four-Squares Universality for All Positive Square Classes $[m]$

**Proposition 3.2 (Lagrange Four-Squares Universality for $p \in \{2, 3, 5\}$).**
For every $p \in \{2, 3, 5\}$ and every positive integer $m \ge 1$, there exists $w \in K_{r_p}^\vee$ with $w \cdot v = 1$ such that $-w^2 \in m(\mathbb{Q}^\times)^2$.

*Proof.* For each $p \in \{2, 3, 5\}$, our exact zero-float verification exhibits five pairwise-orthogonal vectors $(w_0, r_1, r_2, r_3, r_4) \in (K_{r_p}^\vee)^5$ (together with explicit integral lifts $(x_0, u_1, u_2, u_3, u_4) \in (U_1^\perp \cap \Lambda_{\mathrm{K3}})^5$) satisfying $w_0 \cdot v = 1$, $r_i \cdot v = 0$, and equal norm $-w_0^2 = -r_1^2 = -r_2^2 = -r_3^2 = -r_4^2 = c = a/b$ ($k_0 = 1$ in all three cases):
- $p = 2$: $c = 1$; writing $m - 1 = \sum_{i=1}^4 a_i^2$ by Lagrange's four-squares theorem gives $-w^2 = 1 + \sum_{i=1}^4 a_i^2 = m$;
- $p = 3$: $c = \frac{4}{3}$; writing $12m - 1 = \sum_{i=1}^4 a_i^2$ (or already $3m - 1 = \sum_{i=1}^4 a_i^2$) gives $-w^2 = \frac{4}{3}(1 + \sum_{i=1}^4 a_i^2) = 16m$ (respectively $4m$), both in $m(\mathbb{Q}^\times)^2$;
- $p = 5$: $c = 2$; writing $2m - 1 = \sum_{i=1}^4 a_i^2$ gives $-w^2 = 2(1 + \sum_{i=1}^4 a_i^2) = 4m \in m(\mathbb{Q}^\times)^2$.

In every case $w := w_0 + \sum_{i=1}^4 a_i r_i \in K_{r_p}^\vee$ satisfies $w \cdot v = 1$ and $-w^2 = a^2 m \in m(\mathbb{Q}^\times)^2$ under the uniform decomposition $abm - 1 = \sum_{i=1}^4 a_i^2$. (As an explicit sanity check, `verify_02_lsv_lagrange_and_walls.py` certifies all 31 squarefree $m \le 50$ together with $m \in \{101, 2027\}$—33 distinct square classes per prime—confirming primitivity, unimodular $U'$, exact square class $[m]$, exact $\tilde{h}^2 = a^2 m$, and zero walls of types $(-2,1), (-6,3), (-8,3), (-24,3)$.) $\square$

### 3.3 Primitive Wall-Free Inductive Extension and Smooth Plane-Free Cubic Fourfold $Y_0$

Suppose $D_p \hookrightarrow N_{\mathbb{Q}} \oplus A_2(-1)_{\mathbb{Q}}$, and write $N_{\mathbb{Q}} \oplus A_2(-1)_{\mathbb{Q}} \cong D_p \oplus \langle m \rangle \oplus C'_{\mathbb{Q}}$ with $m \in \mathbb{Z}_{>0}$ squarefree and $C'_{\mathbb{Q}} \cong \langle -n_1, \dots, -n_k \rangle$ ($n_i \in \mathbb{Z}_{>0}$, $k = \rho - (r_p - 1) \ge 0$). By Propositions 3.1–3.2, we obtain a primitive unimodular-split sublattice $L_{r_p+1}(m) = U'_m \oplus K_{r_p-1}(m) \subset \Lambda_{\mathrm{OG10}}$ with $L_{r_p+1}(m)_{\mathbb{Q}} \cong D_p \oplus \langle m \rangle$ and $K_{r_p-1}(m)$ wall-free inside $(U'_m)^\perp \cong \Lambda_{\mathrm{cub}}$.

**Lemma 3.3 (Inductive Primitive Wall-Free Extension).**
For every $k = \rho - (r_p - 1) \ge 0$, there exists a primitive negative-definite sublattice $L_k \subset (U'_m)^\perp$ containing $K_{r_p-1}(m)$ primitively such that $L_k^\perp \cap (U'_m)^\perp_{\mathbb{Q}} \cong T(S)_{\mathbb{Q}}$ and $L_k$ contains zero vectors of $(q(u), \operatorname{div}_{(U'_m)^\perp}(u)) \in \{(-2,1), (-6,3), (-8,3), (-24,3)\}$ (hence avoiding the Noether–Lefschetz divisors $\mathcal{C}_2, \mathcal{C}_6, \mathcal{C}_8$).

*Proof.* We construct a chain of primitive wall-free negative-definite sublattices $K_{r_p-1}(m) = L_0 \subset L_1 \subset \dots \subset L_k \subset (U'_m)^\perp$ with $M_{j, \mathbb{Q}} := L_j^\perp \cap (U'_m)^\perp_{\mathbb{Q}} \cong T(S)_{\mathbb{Q}} \oplus \langle -n_{j+1}, \dots, -n_k \rangle$. The base case $j = 0$ is Proposition 3.1(3) (since $K_{r_p-1}(m)$ has no $(-2)$-vectors and lies in the unimodular $\Lambda_{\mathrm{K3}}$-summand, where divisibility $3$ forces norm divisible by $18$) together with rational Witt cancellation inside $\Lambda_{\mathrm{OG10}, \mathbb{Q}} \cong T(S)_{\mathbb{Q}} \oplus N_{\mathbb{Q}} \oplus A_2(-1)_{\mathbb{Q}}$.

For the inductive step $j \to j+1$ ($0 \le j < k$), let $e_j := \exp(D(L_j))$ and $M_j := L_j^\perp \cap (U'_m)^\perp$. Pick a rational vector $x_0 \in M_{j, \mathbb{Q}}$ with $q(x_0) = -n_{j+1}$ and $x_0^\perp \cap M_{j, \mathbb{Q}} \cong T(S)_{\mathbb{Q}} \oplus \langle -n_{j+2}, \dots, -n_k \rangle$. Since $T(S)_{\mathbb{Q}}$ has signature $(2, 20 - \rho)$, there exists $y_0 \in x_0^\perp \cap M_{j, \mathbb{Q}}$ with $q(y_0) > 0$. Write $q(y_0)/n_{j+1} = a/b$ ($\gcd(a, b) = 1$, $a, b \in \mathbb{Z}_{>0}$), choose $C \in \mathbb{Z}_{>0}$ such that $C x_0, C y_0 \in M_j$, and set $K := C^2 n_{j+1} q(y_0) \in \mathbb{Z}_{>0}$. For any prime $q_1 > 2 a b$, consider the rational hyperbola point
$$
x(q_1) \;:=\; \frac{b q_1^2 + a}{b q_1^2 - a}\, x_0 \;+\; \frac{2 b q_1}{b q_1^2 - a}\, y_0 \;\in\; M_{j, \mathbb{Q}}, \qquad q(x(q_1)) \;=\; -n_{j+1}.
$$
Let $w_{j+1} = N \cdot x(q_1) \in M_j$ ($N \in \mathbb{Q}_{>0}$) be the primitive positive scalar multiple of $x(q_1)$ in $M_j$, and write $w_{j+1} = \alpha(C x_0) + \beta(C y_0)$. Pairing $w_{j+1} \in M_j$ with $C x_0, C y_0 \in M_j$ gives $-\alpha C^2 n_{j+1} \in \mathbb{Z}$ and $\beta C^2 q(y_0) \in \mathbb{Z}$, so $\alpha = A/K$ and $\beta = B/K$ with integers $A, B \in \mathbb{Z}$ satisfying $B/A = \beta/\alpha = (2 b q_1)/(b q_1^2 + a)$. Since $q_1 > 2 a b$ is prime, $\gcd(2 b q_1, b q_1^2 + a) \mid 2 a b$, forcing $|A| \ge (b q_1^2 + a)/(2 a b)$ and hence
$$
N \;=\; \frac{|A| C}{K}\cdot\frac{b q_1^2 - a}{b q_1^2 + a} \;\ge\; \frac{C(b q_1^2 - a)}{2 a b K} \;\longrightarrow\; +\infty \qquad (q_1 \to \infty).
$$
Choose a prime $q_1$ large enough that $|q(w_{j+1})| = n_{j+1} N^2 > 24 e_j^2$, and define $L_{j+1} := \mathrm{Sat}_{(U'_m)^\perp}(L_j \oplus \mathbb{Z} w_{j+1})$. Notice $w_{j+1}^\perp \cap M_{j, \mathbb{Q}} \cong x_0^\perp \cap M_{j, \mathbb{Q}}$ (because $x(q_1)$ and $x_0$ have equal norm $-n_{j+1}$ inside the plane $\langle x_0, y_0 \rangle_{\mathbb{Q}}$, so Witt cancellation gives $x(q_1)^\perp \cong x_0^\perp$). Finally, for every $u = a_1 + b_1 \in L_{j+1}$ ($a_1 \in L_j^\vee$, $b_1 \in (\mathbb{Z} w_{j+1})^\vee$), we have $e_j a_1 \in L_j \subset (U'_m)^\perp$, hence $e_j b_1 = e_j u - e_j a_1 \in (U'_m)^\perp \cap \mathbb{Q} w_{j+1} = \mathbb{Z} w_{j+1}$ by primitivity of $\mathbb{Z} w_{j+1}$. If $b_1 = 0$, then $u \in L_j$ (wall-free by induction); if $b_1 \neq 0$, then $q(u) = q(a_1) + q(b_1) \le q(b_1) \le q(w_{j+1})/e_j^2 < -24$ (so $u$ cannot have norm $-2, -6, -8,$ or $-24$). Thus $L_{j+1}$ is primitive and
wall-free, completing the induction. $\square$

Transporting the period line $H^{2,0}(S) \subset T(S)_{\mathbb{C}}$ into $L_k^\perp \cap (U'_m)^\perp_{\mathbb{C}}$ produces a period $\sigma_0 \in \Omega((U'_m)^\perp)$ whose exact $(1, 1)$-lattice is $L_k$, disjoint from the Noether–Lefschetz divisors $\mathcal{C}_2, \mathcal{C}_6, \mathcal{C}_8$. By the global Torelli and surjectivity theorems for cubic fourfolds [23] (Theorem 1.1); [24], $\sigma_0$ is realized by an actual **smooth plane-free cubic fourfold $Y_0 \subset \mathbb{P}^5$** with $T(Y_0)_{\mathbb{Q}}(-1) \cong T(S)_{\mathbb{Q}}$ and $A(Y_0)_{\mathrm{prim}}(-1) = L_k \supset K_{r_p-1}(m)$. By Saccà [25] (Theorem 1.6) and Dutta–Mattei–Shinder [26] (Theorem 4.6), $Y_0$ admits a smooth projective LSV compactification $J_{Y_0}$ with
$$
\mathrm{NS}(J_{Y_0}) \;=\; U'_m \oplus A(Y_0)_{\mathrm{prim}}(-1) \;\supset\; U'_m \oplus K_{r_p-1}(m) \;=\; L_{r_p+1}(m) \;\supset\; K_{r_p}
$$
integrally and primitively.

---

## 4. Universal Smooth-Cubic Fano–LSV Algebraic Isometry (Step 2)

To avoid needing Markman's theorem for $\mathrm{OG10}$-type manifolds directly, we construct an unconditional algebraic scale-$1$ BBF Hodge isometry between the transcendental lattices of the Fano variety of lines $F(Y_0)$ and an $\mathrm{OG10}$ birational model $Z$ of $J_{Y_0}$.

**Theorem 4.1 (Universal Smooth-Cubic Fano–LSV Algebraic Isometry).**
For every smooth cubic fourfold $Y_0 \subset \mathbb{P}^5$, there exist a smooth projective $\mathrm{OG10}$-type hyperkähler tenfold $Z$ birational to $J_{Y_0}$ and an algebraic cycle $\Gamma_0 \in \mathrm{CH}^{10}(Z \times F(Y_0))_{\mathbb{Q}}$ (of dimension $4$) whose induced cohomology map $\Gamma_{0,*} \colon T(Z)_{\mathbb{Q}} \xrightarrow{\sim} T(F(Y_0))_{\mathbb{Q}}$ is a rational Hodge isometry of scale $1$ for the BBF forms.

*Proof.* Choose a pointed smooth algebraic curve $\Delta$ in the space of smooth cubic equations through $Y_0$, meeting the LSV-general open locus and with very general cubic fiber having transcendental Hodge endomorphism field $\mathbb Q$. Such a curve can be chosen outside the countably many proper loci for additional Hodge endomorphisms. Over the relative smooth hyperplane-section locus the intermediate Jacobians form an abelian scheme, including over the central cubic.

Apply Saccà [25] (Theorem 1.19 and Remark 1.20), using the filling method of [27] (Corollary 5.2). This gives a projective degeneration of the LSV fibrations and a smooth proper analytic filling $\mathcal M\to\Delta'$ after finite base change, where the central fiber $Z$ is bimeromorphic to $J_{Y_0}$. The central fiber is Kähler and Moishezon and hence projective. Write $\mathcal F\to\Delta'$ for the base-changed relative Fano varieties. Dutta–Mattei–Shinder [26] (Theorem 4.6) and Beauville–Donagi [28] give the fiberwise scale-$1$ Hodge isometries on transcendental cohomology.

Over $\Delta'^\circ := \Delta' \setminus \{0\}$, let $U_{\Delta'^\circ} \subset (\mathbb{P}^5)^\vee \times \Delta'^\circ$ be the smooth hyperplane-section locus, let $\mathcal{F}_U \to U_{\Delta'^\circ}$ be the relative Fano surface of lines on hyperplane sections ($\dim_U \mathcal{F}_U = 2$), and consider the relative Clemens–Griffiths Abel–Jacobi difference rational map
$$
\mu_U \colon \mathcal{F}_U \times_{U_{\Delta'^\circ}} \mathcal{F}_U \longrightarrow \mathcal{J}_U \dashrightarrow \mathcal{M}_{\Delta'^\circ}, \qquad (H, \ell_1, \ell_2) \longmapsto \bigl(H,\, \mathrm{AJ}_{Y_H}([\ell_1] - [\ell_2])\bigr),
$$
which lands canonically in the untwisted intermediate Jacobian $\mathcal{J}_U$ (since $[\ell_1] - [\ell_2]$ has degree $0$) and is regular over the smooth hyperplane locus in the noncentral LSV model [29]. Let $\widetilde{\mathcal W}$ be a projective resolution of the closure of the graph of this map in the product of the two relative Fano fourfolds, the dual projective space, and the LSV family. Write $\widetilde\mu$, $p_1,p_2$, and $p_B$ for its projections to the LSV family, the Fano fourfold factors, and the dual projective space, respectively. The resolution has relative dimension $9$. On this resolution define the relative algebraic correspondence of relative dimension $4$ (codimension $10$ in the $14$-fold fibers $\mathcal{M}_t \times F(\mathcal{X}_t)$)
$$
\Gamma_{\Delta'^\circ} := (\widetilde{\mu}, p_1)_* \Bigl(p_2^*(g^2) \cdot p_B^*(h_{\mathbb{P}^5}^3)\Bigr) \;\in\; \mathrm{CH}^{10}\bigl(\mathcal{M}_{\Delta'^\circ} \times_{\Delta'^\circ} \mathcal{F}_{\Delta'^\circ}\bigr)_{\mathbb{Q}},
$$
where $g$ is the relative Plücker polarization on $\mathcal{F}$ and $h_{\mathbb{P}^5}$ is the hyperplane class on $(\mathbb{P}^5)^\vee$. On each fiber $t \in \Delta'^\circ$, $\Phi_t := [\Gamma_t]_*$ maps $H^2(\mathcal{M}_t, \mathbb{Q}) \to H^2(F(\mathcal{X}_t), \mathbb{Q})$.

We verify that $\Phi_t(\sigma_{\mathcal{M}_t}) \neq 0$ at any general $t \in \Delta'^\circ$ (where $Y := \mathcal{X}_t$ is smooth and LSV-general). Choose a general $2$-plane $\Pi \cong \mathbb{P}^2 \subset (\mathbb{P}^5)^\vee$ representing $h_{\mathbb{P}^5}^3$ and a general smooth surface $Z_2 \subset F(Y)$ representing $g^2$. A general line $\ell_1 \in F(Y)$ lies in a $\mathbb{P}^3 \subset (\mathbb{P}^5)^\vee$, meeting $\Pi$ in a unique smooth hyperplane $H = \psi(\ell_1) \in \Pi \cap U$; the dominant rational map $\psi \colon F(Y) \dashrightarrow \Pi$ has general fiber the Fano surface $S_H = F(Y_H)$. By Clemens–Griffiths [30], $K_{S_H} = g|_{S_H}$ satisfies $\int_{S_H} g^2 = K_{S_H}^2 = 45$. Over a small analytic ball $B \subset \Pi \cap U$, the $45$ points of $S_H \cap Z_2$ vary holomorphically as sections $\ell_2^{(1)}(H), \dots, \ell_2^{(45)}(H)$, so on $F(Y)_B := \psi^{-1}(B)$ we have
$\Phi_t(\sigma_J) = \sum_{j=1}^{45} f_j^*(\sigma_J)$ for $f_j(\ell_1) = (\psi(\ell_1), \mathrm{AJ}_{Y_{\psi(\ell_1)}}([\ell_1] - [\ell_2^{(j)}(\psi(\ell_1))]))$. Let $v \in T_{\ell_1} S_{H_0} = \ker(d\psi_{\ell_1})$ be vertical and $w \in T_{\ell_1} F(Y)$ be horizontal. Because $\pi \colon J_U \to U$ is a Lagrangian abelian fibration, contraction with $\sigma_J$ yields a bundle isomorphism $\sigma_J^\flat \colon T_{J_U/U} \xrightarrow{\sim} \pi^* \Omega^1_U$ which is constant along every compact torus fiber $J(Y_H)$. Since $d\psi(v) = 0$ leaves $\ell_2^{(j)}(\psi(\ell_1))$ fixed, $df_j(v) = (0, d\,\mathrm{alb}_{S_{H_0}}(v))$ is identical for all $j = 1, \dots, 45$, whence
$$
\Phi_t(\sigma_J)(v, w) \;=\; \sum_{j=1}^{45} \sigma_J\bigl(df_j(v),\, df_j(w)\bigr) \;=\; 45\,\bigl\langle \sigma_J^\flat\bigl(d\,\mathrm{alb}_{S_{H_0}}(v)\bigr),\, d\psi(w) \bigr\rangle_{T_{H_0} U}.
$$
Since $\mathrm{alb}_{S_{H_0}} \colon S_{H_0} \to J(Y_{H_0})$ is an immersion [30] and $\sigma_J^\flat$ is an isomorphism, for any nonzero $v \in T_{\ell_1} S_{H_0}$ the covector $\lambda := \sigma_J^\flat(d\,\mathrm{alb}_{S_{H_0}}(v)) \in \Omega^1_{U, H_0}$ is nonzero; because $\Pi \subset (\mathbb{P}^5)^\vee$ is a general $2$-plane through $H_0$, $T_{H_0}\Pi \not\subset \ker(\lambda)$, and since $\psi$ is dominant, $d\psi_{\ell_1} \colon T_{\ell_1} F(Y) \to T_{H_0}\Pi$ is surjective at a general $\ell_1$, yielding $w$ with $\langle \lambda, d\psi(w) \rangle \neq 0$. Thus $\Phi_t(\sigma_{\mathcal{M}_t}) \neq 0$.

Work over a small disk around $0$ in $\Delta'$. To specialize the cycle, first take the algebraic closure of the correspondence constructed over the punctured curve in the product of the projective degeneration from [25] (Theorem 1.19(1)) with the Fano family. This construction over the punctured curve uses the LSV family before base change. In the smooth analytic filling times the Fano family, take the strict transforms of the closures of the individual cycle components after base change, via the proper modification in Theorem 1.19(2).

Intersect these analytic cycles with the Cartier central fiber, with divisor-intersection multiplicities, to obtain $\Gamma_0^{\mathrm{raw}}$ of codimension $10$ on $Z\times F(Y_0)$. Its components are algebraic by Chow's theorem because the central product is projective. The fiber cycle class is the restriction of the class of the total cycle, by compatibility of the cycle class with intersection by the fiber (the Gysin form of specialization, cf. [31] (§20.3)). Thus the actions on $H^2$ are flat and specialize to $\Gamma_{0,*}^{\mathrm{raw}}$.

In a flat trivialization of both $H^2$ local systems over the disk, let $V_{\mathcal M}$ and $V_{\mathcal F}$ be the BBF orthogonal complements of the rational classes that stay of type $(1,1)$ throughout the disk. For each rational class the locus where it is of type $(1,1)$ is analytic, so away from a countable subset the two complements are exactly the respective transcendental spaces. They contain the central transcendental spaces and their forms are nondegenerate by projectivity of the very general fibers.

At a very general point the nonzero action of $\Gamma_t$ on $V_{\mathcal M}$ is a rational multiple $r$ of the fiberwise Hodge isometry, since the transcendental Hodge endomorphism field is $\mathbb Q$. The BBF forms and the cycle action on the flat spaces are constant. Dividing by this one nonzero rational number $r$ therefore gives an isometry on the flat complements up to and including the central fiber. The central action is a Hodge morphism and is nonzero on the period line. Minimality of the rational Hodge structures generated by the two period lines gives an isomorphism on the central transcendental spaces. Thus $\Gamma_0:=r^{-1}\Gamma_0^{\mathrm{raw}}$ has the required action. $\square$

**Corollary 4.2 (Algebraic inverse on the transcendental lattice).**
There is a correspondence $\Gamma_0^{-1}\in\mathrm{CH}^4(F(Y_0)\times Z)_{\mathbb Q}$ inducing $(\Gamma_{0,*}|_{T(Z)_{\mathbb Q}})^{-1}$.

*Proof.* Set $F=F(Y_0)$. Choose ample divisor classes $H_Z$ and $H_F$ and let $L_Z,L_F$ denote cup product by these classes. Hartlieb–Shah [32] (Theorem 6.1) proves the Lefschetz standard conjecture for every projective $\mathrm{OG10}$-type manifold. In particular, a cycle $\Lambda_Z^{(2)}\in\mathrm{CH}^2(Z\times Z)_{\mathbb Q}$ induces $(L_Z^8)^{-1}\colon H^{18}(Z,\mathbb Q)\to H^2(Z,\mathbb Q)$. Put $\Delta_{H_F^2}:=\Delta_{F,*}(H_F^2)\in\mathrm{CH}^6(F\times F)_{\mathbb Q}$ and set
$$
\Phi_0:=\Lambda_Z^{(2)}\circ{}^t\Gamma_0\circ\Delta_{H_F^2}.
$$
A codimension-$a$ correspondence with source of dimension $b$ shifts cohomological degree by $2(a-b)$. Here $\Delta_{H_F^2}$ acts as $L_F^2\colon H^2(F)\to H^6(F)$ (shift $+4$), the transpose $\,{}^t\Gamma_0$ has codimension $10$ and acts from $H^6(F)$ to $H^{18}(Z)$ (shift $+12$), and $\Lambda_Z^{(2)}$ shifts degree by $-16$. The first composition has codimension $10+6-4=12$, and $\Phi_0$ has codimension $2+12-10=4$ on $F\times Z$. Its net cohomological shift is zero.

For $X=Z,F$ with $\dim X=2n$, polarizing Fujiki's formula $\int_X\xi^{2n}=C_Xq_X(\xi)^n$ gives
$$
\int_X a\,b\,H_X^{2n-2}=c_X q_X(a,b),\qquad c_X=\frac{C_X}{2n-1}q_X(H_X)^{n-1},
$$
whenever at least one of $a,b$ is BBF-orthogonal to $H_X$. The additional term in the polarized formula is proportional to $q_X(a,H_X)q_X(b,H_X)$. Both $c_Z$ and $c_F$ are positive rational numbers. In particular, the Lefschetz pairing makes $T(X)_{\mathbb Q}$ orthogonal to $\mathrm{NS}(X)_{\mathbb Q}$.

For $x\in T(Z)_{\mathbb Q}$ write $z=\Phi_{0,*}\Gamma_{0,*}x$. Transpose adjunction gives, for every $y\in H^2(Z,\mathbb Q)$,
$$
\int_Z y\,L_Z^8 z=\int_Z y\,({}^t\Gamma_0)_*L_F^2(\Gamma_{0,*}x)=\int_F(\Gamma_{0,*}y)\,L_F^2(\Gamma_{0,*}x).
$$
If $y\in\mathrm{NS}(Z)_{\mathbb Q}$, then $\Gamma_{0,*}y\in\mathrm{NS}(F)_{\mathbb Q}$ and the right side vanishes because $\Gamma_{0,*}x\in T(F)_{\mathbb Q}$. The Lefschetz pairing on $H^2(Z,\mathbb Q)$ is nondegenerate, so its orthogonal complement to $\mathrm{NS}(Z)_{\mathbb Q}$ equals $T(Z)_{\mathbb Q}$ by dimension. Hence $z\in T(Z)_{\mathbb Q}$.
For $y\in T(Z)_{\mathbb Q}$ the same equality reads $c_Z q_Z(y,z)=c_F q_F(\Gamma_{0,*}y,\Gamma_{0,*}x)=c_F q_Z(y,x)$ by Theorem 4.1. Nondegeneracy gives $z=(c_F/c_Z)x$. Thus the inverse is induced by the algebraic cycle
$$
\Gamma_0^{-1}:=(c_Z/c_F)\Phi_0\in\mathrm{CH}^4(F\times Z)_{\mathbb Q}.
$$
$\square$

---

## 5. Symplectic $G_p$-Action on $Z$, O'Grady Moduli Model, and Odd-Prime Fixed K3 Surfaces (Steps 3 and 4)

### 5.1 Realization of $G_p \le \mathrm{Bir}_S(Z)$ (Step 3)

Identify $H^2(Z,\mathbb Z)$ with $H^2(J_{Y_0},\mathbb Z)$ via the birational map. The lattice $K_{r_p}\subset\mathrm{NS}(Z)$ is primitive and negative definite. The order-$p$ isometry from §3.1 acts trivially on $K_{r_p}^\perp$, so it fixes the period and preserves the positive orientation. It belongs to $\mathrm{Mon}^2_{\mathrm{Hdg}}(Z)$ by Onorati [33] (Theorem 5.4).

Let $\mathcal W^{\mathrm{pex}}$ denote the primitive algebraic classes of types $(-2,1)$ and $(-6,3)$, which give the stably prime exceptional hyperplanes [34] (Proposition 3.1). Let $\mathcal W$ be the set of all primitive algebraic wall divisors [34] (Definition 1.9 and Proposition 5.4). The fundamental exceptional chamber $\mathcal{FE}(Z)$ is the component of $\mathcal C_Z^+\setminus\bigcup_{D\in\mathcal W^{\mathrm{pex}}}D^\perp$ containing $\mathcal K_Z$. Its closure is $\overline{\mathcal{BK}(Z)}$ [34] (Theorem 3.2 and the discussion following it).

The birational Kähler cone is the union of the pulled-back Kähler cones of the smooth birational models. The wall-chamber theorem gives every chamber of the full arrangement as a Kähler cone pulled back from a birational model by Hodge parallel transport [34] (Theorem 5.5) [35] (Theorems 3.4 and 3.6). If that chamber lies in $\mathcal{FE}(Z)$, the transport carries the model’s fundamental exceptional chamber to $\mathcal{FE}(Z)$, by monodromy invariance of the exceptional walls. Birational Torelli then realizes the transport by a birational map [36] (Corollary 5.7). Thus
$$
\mathcal{BK}(Z)=\mathcal{FE}(Z)\setminus\bigcup_{D\in\mathcal W}D^\perp.
$$
In particular, $(-4,1)$ classes in the coinvariant lattice give walls of this finer arrangement.

There are no $(-2)$-vectors in $K_{r_p}$. A vector in the unimodular K3 summand with divisibility $3$ in the full lattice has square divisible by $18$, so $K_{r_p}\cap\mathcal W^{\mathrm{pex}}=\varnothing$. Set $A=K_{r_p}^\perp\cap\mathrm{NS}(Z)_{\mathbb R}$. Its positive cone is nonempty by signature. A wall hyperplane contains $A$ only when its algebraic normal lies in $K_{r_p,\mathbb R}$ and hence in $K_{r_p}$ by primitivity. Consequently we can choose $\kappa\in A\cap\mathcal C_Z^+$ away from all exceptional hyperplanes. By Markman's reflection theorem [36] (Theorem 6.18) there is $w\in W_{\mathrm{Exc}}(Z)\le\mathrm{Mon}^2_{\mathrm{Hdg}}(Z)$ such that
$$
h:=w(\kappa)\in\operatorname{int}\mathcal{FE}(Z)\cap w(K_{r_p})^\perp.
$$
The reflections are in algebraic classes and fix $T(Z)$ pointwise.

The conjugated action fixes $h$ and permutes the exceptional hyperplanes, so it preserves the exceptional chamber containing $h$. It also permutes the full wall set by monodromy invariance and therefore permutes the Kähler chambers within $\mathcal{FE}(Z)$ and preserves $\mathcal{BK}(Z)$. Birational Torelli identifies the stabilizer of $\mathcal{FE}(Z)$ in Hodge monodromy with the image of $\mathrm{Bir}(Z)$ [36] (Corollary 5.7 and Theorem 6.18(4)) [37]. The action of $\mathrm{Bir}(Z)$ on $H^2$ is faithful in $\mathrm{OG10}$ type [38] (Theorem 3.1) [39] (Lemma 2.1). Thus the lattice action lifts to a group $G_p\le\mathrm{Bir}_S(Z)$, symplectic because it acts identically on the period line.

### 5.2 Classical O'Grady Contraction $\varphi_0 \colon Z_0 \to \overline{Z}_0$ and Universal-Extension Curve Span

Let $S_0$ be a very general complex projective K3 surface admitting a symplectic automorphism $g_p \in \mathrm{Aut}_s(S_0)$ of prime order $p \in \{2, 3, 5\}$ and a $g_p$-invariant ample class $H \in \mathrm{NS}(S_0)$, so that
$$
\mathrm{NS}(S_0) \;=\; \mathbb{Z} H \oplus K_{r_p}, \qquad \dim T(S_0) \;=\; 21 - r_p \in \{13, 9, 5\} \text{ (odd)}.
$$
Take a very general period orthogonal to $\mathbb ZH\oplus K_{r_p}$ with $H$ a primitive positive vector in the fixed hyperbolic plane $U_1$ of §3.1. The sum is primitive and any class orthogonal to $H$ in it belongs to the root-free $K_{r_p}$. Choosing the ample chamber containing $H$ realizes the action by K3 Torelli. The proposition below treats the classical vector $v=(2,0,-2)$. Section 5.3 specifies the torsion-sheaf model used in the deformation argument for $p=2$.

**Proposition 5.1 (Small Projective Symplectic Contraction $\varphi_0 \colon Z_0 \to \overline{Z}_0$).**
For $p \in \{2, 3, 5\}$, consider the Gieseker moduli space $M_H(2, 0, -2)$ on $S_0$ (with $\mathrm{NS}(S_0) = \mathbb{Z} H \oplus K_{r_p}$).
1. The strictly $H$-semistable locus of $M_H(2, 0, -2)$ is the disjoint union
   $$
   M_H(2, 0, -2)^{\mathrm{sing}} \;=\; \Sigma \;\sqcup\; \bigsqcup_{\{\pm \alpha\} \subset K_{r_p},\, \alpha^2 = -4} \bigl\{[\mathcal{O}_{S_0}(\alpha) \oplus \mathcal{O}_{S_0}(-\alpha)]\bigr\}, \qquad \Sigma = \mathrm{Sym}^2 S_0^{[2]},
   $$
   with $N_p = \frac{1}{2}\#\{\alpha \in K_{r_p} : \alpha^2 = -4\} \in \{120, 378, 1320\}$ isolated points locally isomorphic to $(\overline{\mathcal{O}}_{\min}^{\mathfrak{sl}_6}, 0)$.
2. For any generic rational perturbation $H' = H + \varepsilon \beta$ ($\beta \in K_{r_p} \otimes \mathbb{Q}$, $\beta \cdot \alpha \neq 0$ for all $\alpha$, $0 < \varepsilon \ll 1$ rational), every $H'$-semistable sheaf of class $(2, 0, -2)$ is $H$-semistable, yielding a projective contraction $M_{H'}(2, 0, -2) \to M_H(2, 0, -2)$ which is an isomorphism near $\Sigma$ and replaces each isolated point by $\mathbb{P}^5_\alpha := \mathbb{P}(\mathrm{Ext}^1(\mathcal{O}(-\alpha), \mathcal{O}(\alpha)))$ ($\beta \cdot \alpha < 0$).
3. Blowing up $\Sigma$ yields a smooth projective $\mathrm{OG10}$-type tenfold $Z_0 := \mathrm{Bl}_\Sigma M_{H'}(2, 0, -2)$ (with $T(Z_0) \cong T(S_0)$) and a small projective symplectic contraction $\varphi_0 \colon Z_0 \to \overline{Z}_0 := \mathrm{Bl}_\Sigma M_H(2, 0, -2)$ contracting $\bigsqcup_\alpha \mathbb{P}^5_\alpha$. Moreover, $N_1(Z_0/\overline{Z}_0)_{\mathbb{Q}} = K_{r_p} \otimes \mathbb{Q}$, $\varphi_0^* H^2(\overline{Z}_0, \mathbb{Q}) = H^2(Z_0, \mathbb{Q})^{G_p}$ for the induced birational action on $Z_0$, and $G_p$ acts regularly on $\overline{Z}_0$ and trivially on $H^2(\overline{Z}_0, \mathbb{Q})$.

*Proof.* (1) Any torsion-free destabilizing subsheaf $F \subset E$ of equal slope $\mu_H(F) = 0$ and equal reduced Hilbert polynomial has $r(F) = 1$, $c_1(F) = \alpha \in H^\perp \cap \mathrm{NS}(S_0) = K_{r_p}$, and $s(F) = -1$. Since $v(F)^2 = \alpha^2 + 2 \ge -2$ and $K_{r_p}$ is even, negative definite, and $(-2)$-free, either $\alpha = 0$ (giving $\Sigma = \mathrm{Sym}^2 S_0^{\lbrack 2\rbrack}$) or $\alpha^2 = -4$ (giving $F = \mathcal{O}(\alpha)$ and quotient $\mathcal{O}(-\alpha)$). Since $\mathrm{RHom}^\bullet(\mathcal{O}(\alpha) \oplus \mathcal{O}(-\alpha))$ is formal [40] [41] with $\mathrm{Ext}^1(\mathcal{O}(\alpha), \mathcal{O}(-\alpha)) = H^1(S_0, \mathcal{O}(-2\alpha)) \cong \mathbb{C}^6$, the local Kuranishi model at $[\mathcal{O}(\alpha) \oplus \mathcal{O}(-\alpha)]$ is $\mu^{-1}(0)//\mathbb{C}^* \cong \overline{\mathcal{O}}_{\min}^{\mathfrak{sl}_6}$.
(2) If $E$ is $H$-unstable, a destabilizing subsheaf $F \subset E$ either has $\mu_H(F) > 0$ (hence $\mu_{H'}(F) > 0$ for small $\varepsilon > 0$) or $\mu_H(F) = 0$ and $s(F) \ge 0$; in the latter case $F = I_Z(\alpha)$ satisfies $1 + \alpha^2/2 - \ell(Z) \ge 0$, forcing $\alpha = 0$ (since $K_{r_p}$ has no $(-2)$-vectors), so $F$ still destabilizes $E$ for $H'$. Thus every $H'$-semistable sheaf is $H$-semistable, giving a projective GIT wall-crossing morphism $M_{H'}(2, 0, -2) \to M_H(2, 0, -2)$ replacing each isolated point by $\mathbb{P}^5_\alpha$ (for $\beta \cdot \alpha < 0$).
(3) The wall-crossing morphism is an isomorphism near $\Sigma$. The blowup of $\Sigma$ in $M_{H'}(2,0,-2)$ therefore gives a resolution $\pi_v\colon Z_0\to M_{H'}(2,0,-2)$ with a small contraction $\varphi_0\colon Z_0\to\overline Z_0$ of the projective spaces $\mathbb P^5_\alpha$ [42] [43] [34] (§1 and §4.2).

Use the notation of Mongardi–Onorati [34] (Theorem 1.1 and Example 1.3). The non-locally-free locus on the generic-polarization moduli space defines a non-Cartier Weil divisor $B$ with strict transform $\widetilde B$. The blowup exceptional divisor is $\widetilde\Sigma$. Their squares are $-2$ and $-6$ and their pairing is $3$, so $\widetilde\Sigma$ is primitive of divisibility $3$ in the resolution lattice.

Write $a=(1,0,1)$ in $v^\perp=H^2(S_0,\mathbb Z)\perp\mathbb Za$. It has square $-2$ and divisibility $2$ in $v^\perp$ and corresponds to the Cartier divisor $2B$. Under the Mukai identification and pullback, $a=\pi_v^*(2B)=2\widetilde B+\widetilde\Sigma$. The orthogonal sublattice $v^\perp\perp\mathbb Z\widetilde\Sigma$ has index $2$. Adjoining $\widetilde B=(a-\widetilde\Sigma)/2$ gives
$$
H^2(Z_0,\mathbb Z)=H^2(S_0,\mathbb Z)\perp\langle\widetilde B,a-\widetilde B\rangle
\cong H^2(S_0,\mathbb Z)\perp A_2(-1).
$$
The last basis has Gram matrix $\begin{pmatrix}-2&1\\1&-2\end{pmatrix}$ and $a-\widetilde B=(a+\widetilde\Sigma)/2$. Both generators are algebraic, so $T(Z_0)\cong T(S_0)$.

For a line $\ell_\alpha\subset\mathbb P^5_\alpha$, the universal extension has subbundle $p_S^*\mathcal O(\alpha)\otimes p_\ell^*\mathcal O(1)$ and quotient $p_S^*\mathcal O(-\alpha)$, where $p_S,p_\ell$ are the projections from $S_0\times\ell_\alpha$. Its Mukai class is $(2,0,-2)+h_{\ell_\alpha}(1,\alpha,-1)$, where $h_{\ell_\alpha}$ is the degree-one class of the line. Integration over $\ell_\alpha$ gives $(1,\alpha,-1)$. With the Mukai determinant-line convention, every $u=(r,D,r)\in v^\perp$ therefore has
$$
\lambda(u)\cdot\ell_\alpha=-\langle u,(1,\alpha,-1)\rangle=-(D\cdot\alpha).
$$
In particular, $a\cdot\ell_\alpha=0$. The projective space consists of locally free extensions and is disjoint from $\widetilde B$ and $\widetilde\Sigma$, as in [34] (§4.2). The lines are thus orthogonal to the integral $A_2(-1)$ summand. The certified span of the $(-4)$-classes now gives $N_1(Z_0/\overline Z_0)_{\mathbb Q}=K_{r_p,0}\otimes\mathbb Q$ under BBF duality, where $K_{r_p,0}$ is the image of $K_{r_p}$ in $H^2(S_0,\mathbb Z)$. By [44] (Lemma 3.5), $\varphi_0^*H^2(\overline Z_0,\mathbb Q)=K_{r_p,0}^\perp$.

Pullback by $g_p$ preserves $H$, $v$, the divisor of non-locally-free sheaves, $\Sigma$, and the Mukai class $a$. It acts on the blowup $\overline Z_0$ by functoriality and on $Z_0$ birationally by conjugation with $\varphi_0$. The small contraction is an isomorphism at the generic points of $\widetilde B$ and $\widetilde\Sigma$. Hence the birational action fixes these classes, fixes $a=2\widetilde B+\widetilde\Sigma$, and acts trivially on the integral $A_2(-1)$. On the $H^2(S_0,\mathbb Z)$ summand it acts by $g_p^*$ by naturality of the Mukai map on the common stable-sheaf locus, whose complement in $Z_0$ consists of the blowup exceptional divisor and the $\mathbb P^5$'s. More explicitly, the natural Mukai map on the common stable locus determines the action on the pullback of $v^\perp$ since this pullback is orthogonal to the invariant $\widetilde\Sigma$, whose span contains the kernel of restriction by the cohomology
sequence with supports. This proves triviality on $H^2(\overline Z_0,\mathbb Q)$. $\square$

### 5.3 Unconditional Existence of a Smooth Fixed K3 Surface $K_0 \subset \overline{Z}_{0,\mathrm{reg}}^{G_p}$ Derived Equivalent to $S'_0$

Let $S'_0 := \widetilde{S_0 / G_p}$ be the minimal resolution of the quotient K3 surface, so $T(S'_0)_{\mathbb{Q}} \cong T(S_0)_{\mathbb{Q}}(p)$ [45] (Lemma 6.2).

**Proposition 5.2 (Smooth Fixed K3 Component $K_0 \subset \overline{Z}_{0,\mathrm{reg}}^{G_p}$ for $p \in \{2, 3, 5\}$).**
For the torsion-sheaf contraction below when $p=2$ and the classical contraction of Proposition 5.1 when $p=3,5$, there exists a smooth projective K3 connected component $K_0 \subset (\overline{Z}_0)_{\mathrm{reg}}^{G_p}$ (disjoint from $\mathrm{Sing}(\overline{Z}_0)$) which is derived equivalent to $S'_0$, hence satisfies $T(K_0) \cong T(S'_0)$ isometrically and $T(K_0)_{\mathbb{Q}} \cong T(S_0)_{\mathbb{Q}}(p)$.

*Proof.* For $p=2$ take a very general Nikulin double sextic with $H^2=2$ and use the torsion-sheaf contraction in Beckmann–Oberdieck [45] (§7.3 and Proposition 7.1) and Marquand [39] (Example 6.1 and §6.1). Here $Z_0$ resolves the moduli space with Mukai vector $(0,2H,0)$, the intermediate $\overline Z_0$ is the blowup along $\mathrm{Sym}^2 M_\sigma(0,H,0)$, and $\varphi_0$ contracts the $120$ disjoint Lagrangian $\mathbb P^5$'s.

The involution on $\overline Z_0$ is regular. The $119$ K3 components on $Z_0$ are disjoint from the contracted projective spaces, which belong to the six-dimensional component of the fixed-locus closure. Of these K3 surfaces, $88$ are derived equivalent to $S'_0$. The Mukai identification for $(0,2H,0)$ gives $T(Z_0)\cong T(S_0)$ and identifies the primitive coinvariant lattice with $K_{8,0}\cong E_8(-2)$. The contracted curve span is $K_{8,0}\otimes\mathbb Q$ under BBF duality, and the invariant part is $\varphi_0^*H^2(\overline Z_0,\mathbb Q)$, by the contraction description in [39] (§6.1). These are the source contraction and coinvariant lattice used in §6 for $p=2$.

Now let $p \in \{3, 5\}$ be an odd prime, working on $\overline{Z}_0 = \mathrm{Bl}_\Sigma M_H(2, 0, -2)$ from Proposition 5.1.
1. **Global smoothness of $(\overline{Z}_0)^{G_p} \subset \overline{Z}_{0,\mathrm{reg}}$:** For any nonzero $\alpha \in K_{r_p}$, $g_p(\alpha) \neq \alpha$ (since $K_{r_p}^{G_p} = 0$) and $g_p(\alpha) \neq -\alpha$ (since $g_p$ has odd order). Thus $G_p$ fixes **none** of the $N_p$ isolated singularities $[\mathcal{O}(\alpha) \oplus \mathcal{O}(-\alpha)]$ of $\overline{Z}_0$, whence $(\overline{Z}_0)^{G_p} \subset \overline{Z}_{0,\mathrm{reg}}$. By Cartan's linearization theorem, every connected component of $(\overline{Z}_0)^{G_p}$ is a smooth projective symplectic submanifold of $\overline{Z}_{0,\mathrm{reg}}$.
2. **Large-volume Bridgeland stability and exact wall classification:** Fix an integer $N \ge 3$, set $\varepsilon := \frac{1}{N H^2}$, and choose $t > \frac{2}{\sqrt{H^2}}$ sufficiently large that $\sigma = \sigma_{-\varepsilon H, tH} \in \mathrm{Stab}^\dagger(S_0)$ lies in the geometric large-volume chamber where $M_\sigma(2, 0, -2) = M_H(2, 0, -2)$ [46] (Proposition 14.2) (valid since $\mu_H(2, 0, -2) = 0 > -\varepsilon H^2$). Because $\operatorname{Im} Z_{-\varepsilon H, tH}(r, c, s) = t(c \cdot H + r \varepsilon H^2)$, the rescaled imaginary part $\nu(F) := \frac{N}{t}\operatorname{Im} Z_{-\varepsilon H, tH}(F) = N(c_1(F) \cdot H) + r(F)$ takes nonnegative **integer** values on $\mathcal{A}_{-\varepsilon H}$ and satisfies $\nu(E) = 2$ for $v(E) = (2, 0, -2)$. Every $\sigma$-stable Jordan–Hölder factor $F_j$ of a strictly $\sigma$-semistable object $E \in M_\sigma(2, 0, -2)$ has the same phase as $E$ (hence
   $\nu(F_j) \in \mathbb{Z}_{>0}$, since $\nu(F_j) = 0$ would force phase $1 > \phi(E)$). From $\sum_{j=1}^k \nu(F_j) = \nu(E) = 2$ ($k \ge 2$), we obtain **$k = 2$** and $\nu(F_1) = \nu(F_2) = 1$, so both $F_1$ and $F_2$ are $\sigma$-stable (hence $v(F_1)^2, v(F_2)^2 \ge -2$) and satisfy $Z(F_1) = Z(F_2) = \frac{1}{2} Z(v)$. Writing $v(F_1) = \frac{1}{2} v + u$ and $v(F_2) = \frac{1}{2} v - u$ with $u = (r_u, c_u, s_u) \in \ker Z_{-\varepsilon H, tH}$, adding Mukai squares cancels the cross term and gives $-4 \le v(F_1)^2 + v(F_2)^2 = \frac{1}{2} v^2 + 2 u^2 = 4 + 2 u^2$, whence $-u^2 \le 4$. Meanwhile, $Z_{-\varepsilon H, tH}(u) = 0$ yields $c_u \cdot H = -r_u \varepsilon H^2$ and $s_u = \frac{r_u}{2}(t^2 + \varepsilon^2) H^2$, so the Hodge Index Theorem ($c_u^2 \le (c_u \cdot H)^2 / H^2 = r_u^2 \varepsilon^2 H^2$) gives $4 \ge -u^2 = 2 r_u s_u - c_u^2 \ge r_u^2 t^2 H^2$. Since $t > 2/\sqrt{H^2}$, we get $r_u^2 < 1$,
   forcing the integer $r_u = 0$, hence $c_u \cdot H = 0$, $s_u = 0$, and $v(F_1) = (1, c_u, -1)$ with $c_u \in H^\perp \cap \mathrm{NS}(S_0) = K_{r_p}$ and $-2 \le c_u^2 + 2 \implies c_u^2 \in \{0, -4\}$. By Bridgeland–King–Reid and [45] (§6), $D^b(S'_0) \simeq D^b(S_0)_{G_p}$ with induced stability condition $\sigma_{G_p} \in \mathrm{Stab}^\dagger(S'_0)$ and forgetful map $p_* \colon \widetilde{H}(S'_0, \mathbb{Z}) \to \widetilde{H}(S_0, \mathbb{Z})^{G_p}$ sending $(1, 0, 0) \mapsto (1, 0, 1-p)$, $(0, 0, 1) \mapsto (0, 0, p)$, and $(0, E_{i,j}, 0) \mapsto (0, 0, 1)$.
3. **Fine isotropic lifts and finite-curve wall locus:** Our exact zero-float BKR-McKay computation certifies the unique saturated exceptional lattice $M_p = \mathrm{Sat}_{H^2(S'_0)}(A_{p-1}^{k_p})$ ($k_3 = 6, k_5 = 4$) inside unimodular $H^2(S'_0, \mathbb{Z})$ and finds **81** ($p = 3$) and **5** ($p = 5$) isotropic lifts $w \in \mathbb{Z} \oplus M_p \oplus \mathbb{Z} \subset \widetilde{H}_{\mathrm{alg}}(S'_0, \mathbb{Z})$ with $p_*(w) = (2, 0, -2)$ and $w^2 = 0$, every one algebraically fine (witnessed directly by $\langle w, (0, E_{1,2}, 0) \rangle = -1$ for $p = 3$ and $\langle w, (0, E_{1,1}, 0) \rangle = -1$ for $p = 5$). Because the degree-two projection of $p_*|_{H^2(S'_0,\mathbb Z)}$ is injective on $L_p = M_p^\perp \cap H^2(S'_0, \mathbb{Z})$ with kernel $M_p$, every integral lift $u \in \widetilde{H}_{\mathrm{alg}}(S'_0, \mathbb{Z})$ of $(1, 0, -1)$ lies in $\mathbb{Z} \oplus M_p \oplus \mathbb{Z}$; our
   exhaustive enumeration certifies that every such lift with $u^2 \ge -2$ has $u^2 = -2$ (`81` lifts for $p = 3$, matching the $\binom{6}{2} + 6 \cdot 2 = 27$ isolated fixed points of $(S_0^{\lbrack 2\rbrack})^{G_3}$ times $|G_3^\vee| = 3$; `70` lifts for $p = 5$, matching the $\binom{4}{2} + 4 \cdot 2 = 14$ isolated fixed points of $(S_0^{\lbrack 2\rbrack})^{G_5}$ times $|G_5^\vee| = 5$). By Step 2 and $p_*(\widetilde{H}(S'_0)) \perp K_{r_p}$, any strictly $\sigma_{G_p}$-semistable object of class $w$ has exactly two $\sigma_{G_p}$-stable Jordan–Hölder factors $\widetilde{F}_1, \widetilde{F}_2$ with $v(\widetilde{F}_1) + v(\widetilde{F}_2) = w$, $p_*(v(\widetilde{F}_i)) = (1, 0, -1)$, $v(\widetilde{F}_i)^2 = -2$ (rigid spherical, hence unique in its class), and $\langle v(\widetilde{F}_1), v(\widetilde{F}_2) \rangle = 2$. There are exactly `6` ($p = 3$) and `9` ($p = 5$) such unordered decompositions per $w$, so for
   a generic adjacent stability condition $\tau \in \mathrm{Stab}^\dagger(S'_0)$, the strictly $\sigma_{G_p}$-semistable locus inside the smooth projective K3 surface $M_\tau(w)$ [47] (Theorem 2.15) is at most a finite union of `6` (resp. `9`) rational curves $\mathbb{P}(\mathrm{Ext}^1(\widetilde{F}_i, \widetilde{F}_j)) \cong \mathbb{P}^1$. Hence $M_{\sigma_{G_p}}^{\mathrm{st}}(w)$ is a nonempty dense Zariski-open subset of $M_\tau(w)$, which is derived equivalent to $S'_0$ because $w$ is fine.
4. **Pure-algebra stability preservation and open-and-closed embedding:** Let $\widetilde{E} \in M_{\sigma_{G_p}}^{\mathrm{st}}(w)$ and $E := p_*(\widetilde{E}) \in M_H(2, 0, -2)$. We claim $E$ is $\sigma$-stable (i.e., $E \in M_H^{\mathrm{st}}(2, 0, -2)$). Indeed, if $E$ were strictly $\sigma$-semistable, its Jordan–Hölder multiset $\{F_1, F_2\}$ would be preserved by $g_p$; odd $p$ excludes $c_1(F_i) = \pm \alpha \neq 0$ and forces $g_p(F_1) \cong F_1$ when $v(F_1) = v(F_2) = (1, 0, -1)$. Because $G_p \cong \mathbb{Z}/p\mathbb{Z}$ is cyclic, $H^2(G_p, \mathbb{C}^*) = 0$, so $F_1$ admits a $G_p$-linearization $\widetilde{F}_1$, and the nonzero finite-dimensional $G_p$-representation $\mathrm{Hom}(F_1, E)$ decomposes into $1$-dimensional $G_p$-eigenspaces; any nonzero eigenvector defines a nonzero $G_p$-equivariant morphism $\widetilde{F}_1 \otimes \chi \to \widetilde{E}$ of the same phase, contradicting
   $\sigma_{G_p}$-stability of $\widetilde{E}$.
5. **Free $G_p^\vee$-orbits and K3 isomorphism:** The dual group $G_p^\vee = \langle \mathsf{Q} \rangle$ shifts the $p$ affine McKay roots $(e_{i,0}, \dots, e_{i,p-1})$ cyclically modulo $p$; because $\sum_{k=0}^{p-1} \langle w, e_{i,k} \rangle = \langle w, (0, 0, 1) \rangle = -2 \not\equiv 0 \pmod p$ for $p \in \{3, 5\}$, no rank-$2$ Mukai vector can be fixed by $\mathsf{Q}$, so $\mathsf{Q}^k(w) \neq w$ for all $k \not\equiv 0 \pmod p$ (certified explicitly on the full $24$-dimensional integral Mukai lattice $\widetilde{H}(S'_0, \mathbb{Z})$: $81$ isotropic lifts in $27$ free orbits of size $3$ for $p = 3$; $5$ isotropic lifts in $1$ free orbit of size $5$ for $p = 5$). Apply the fixed-locus torsor theorem to the smooth stable locus [45] (Theorem 1.2 and Remark 3.12). The cyclic group has $H^2(G_p,\mathbb C^\times)=0$, so the étale cover by linearizations is surjective there. By Step 4 the whole stable moduli of class
   $w$ lies in that cover. The class is locally constant in families and each fiber over its image has exactly one lift of class $w$, since the dual group orbit of $w$ is free. The class-$w$ locus is open and closed in the cover, hence finite étale of degree one onto its open-and-closed image. Thus $p_*$ embeds $M_{\sigma_{G_p}}^{\mathrm{st}}(w)$ as an open-and-closed subset of $M_H^{\mathrm{st}}(2,0,-2)^{G_p}\subset\overline Z_{0,\mathrm{reg}}^{G_p}$. Its Zariski closure $K_0 \subset (\overline{Z}_0)^{G_p} \subset \overline{Z}_{0,\mathrm{reg}}$ is therefore a smooth projective symplectic surface birational—hence, by minimality of K3 surfaces, **isomorphic**—to the smooth projective K3 surface $M_\tau(w)$, yielding $T(K_0) \cong T(M_\tau(w)) \cong T(S'_0)$. $\square$

---

## 6. Locally Trivial Deformation, Multiplier Pinning, and Proof of Theorem 1.1 (Steps 5 and 6)

### 6.1 $O^+(\Lambda_{\mathrm{OG10}})$-Conjugacy Matching and Birational-Chamber Selection

Write $K_{r_p,0}$ for the primitive lattice underlying $N_1(Z_0/\overline Z_0)_{\mathbb Q}$ under BBF duality, using the contraction specified in §5.3. The two cyclic actions match up to orientation-preserving conjugacy [13] (Table 1). For $p=2$ the row for $E_8(-2)$ is unique. For $p=5$ the rank-$16$ row is unique. For $p=3$ there are two rank-$12$ rows. In both our models the action on the O'Grady lattice is obtained from the K3 action by adjoining a fixed integral $A_2(-1)$ summand, as shown in §3.1 and Proposition 5.1(3). The invariant determinant $-3^7$ selects the row with invariant lattice $U(3)^3\oplus E_6(-1)$ in the present sign convention. Thus an orientation-preserving isometry $m_0\colon H^2(Z_0,\mathbb Z)\to H^2(Z,\mathbb Z)$ matches the cyclic lattice actions and takes $K_{r_p,0}$ to the copy of $K_{r_p}$ in §3. Since $\mathrm{Mon}^2=O^+$ in this deformation type, it is a parallel transport operator [33]
(Theorem 5.4).

Make the generic choice $h_1=\kappa$ in §5.1 rational and such that the only algebraic wall divisors orthogonal to $h_1$ belong to $K_{r_p}$. Each other wall cuts $A$ in a proper hyperplane. For local finiteness on the algebraic positive cone, take a compact neighborhood $B$ there. On each $x^\perp$ in $\mathrm{NS}(Z)_{\mathbb R}$ for $x\in B$, the form $-q_Z$ is positive definite, uniformly so on the Euclidean unit vectors by compactness. A wall divisor meeting $B$ satisfies $-q_Z(D)\le24$ by [34] (Proposition 5.4), so all such integral normals lie in a bounded set. This proves local finiteness on the algebraic slice and allows the rational choice of $h_1$. Use the same $w$ as in §5.1 and put $m'=w\circ m_0$. Then
$$
h=w(h_1)\in\operatorname{int}\mathcal{FE}(Z)\cap m'(K_{r_p,0})^\perp,
$$
and the wall divisors through $h$ are exactly those in $m'(K_{r_p,0})$ by preservation of $\mathcal W$.

Let $\mathcal R_0$ be the resolution Kähler chamber of $\varphi_0$ [44] (Definition 3.26). It is specified by $q_{Z_0}(x,D)>0$ for the relative wall divisors $D$ in $K_{r_p,0}$ oriented to pair positively with $\omega_0\in\mathcal K_{Z_0}$. Denote this finite set by $\mathcal W_{K_{r_p,0}}^+$. At the period of $Z$, the notation $m'(\mathcal R_0)$ denotes the chamber in $\mathcal C_Z^+$ defined by the transported inequalities, as in [44] (Definition 3.26). The same inequalities specify the chamber after the birational identification of cohomology.

Let $u_0$ be the BBF orthogonal projection of $\omega_0$ onto $K_{r_p,0}\otimes\mathbb R$. It pairs positively with each $D\in\mathcal W_{K_{r_p,0}}^+$. Choose an open ball about $h$ inside $\mathcal{FE}(Z)$ in the algebraic slice. Local finiteness allows us to take it small enough to meet only walls through $h$. Every such wall is the image of a relative wall on $Z_0$ by parallel-transport invariance [34] (Theorem 1.10). Thus $h+\varepsilon m'(u_0)$ is off every wall for sufficiently small positive $\varepsilon$.

Fix a norm on the algebraic slice. By density of rational points, choose $h''=h+\varepsilon m'(u_0)+\delta\eta\in\mathrm{NS}(Z)_{\mathbb Q}$ with $\|\eta\|\le1$ and $0<\delta\ll\varepsilon\ll1$. Uniformly over the finite set of oriented relative walls,
$$
q_Z(h'',m'(D))=\varepsilon q_{Z_0}(u_0,D)+\delta q_Z(\eta,m'(D))>0.
$$
The perturbation stays in the chosen ball, so $h''$ lies in $\mathcal{FE}(Z)\setminus\bigcup_{D\in\mathcal W}D^\perp$. Section 5.1 realizes this chamber as $\mathcal K_{Z'}$ for a smooth birational model $Z'$ (cf. [39] (Theorem 4.7, proof)). The rational Kähler class makes $Z'$ projective. The signs are constant on the connected chamber $\mathcal K_{Z'}$, which is disjoint from all the relative wall hyperplanes. Therefore $\mathcal K_{Z'}\subset m'(\mathcal R_0)$.

Via the cohomology identification induced by $Z\dashrightarrow Z'$, the operator $m'$ gives parallel transport from $Z_0$ to $Z'$ and carries $K_{r_p,0}$ to algebraic classes. These are the hypotheses needed for the simultaneously resolved deformation.

### 6.2 Equivariant Locally Trivial Deformation and Odd-Rank Determinant Pinning

Because $b_2(\overline Z_0)=24-r_p\in\{16,12,8\}>4$ and $\mathcal K_{Z'}\subset m'(\mathcal R_0)$, Bakker–Lehn [44] (Corollaries 5.15 and 5.16(2)) realizes $m'$ by a chain of simultaneously resolved families joining $\varphi_0$ to a contraction $\varphi'\colon Z'\to\overline Z'$. The targets are compact Kähler and deform locally trivially. Their singular points are isolated as on $\overline Z_0$. Since symplectic resolutions are semismall, the exceptional fibers have dimension at most five, so these contractions are small.

On simply connected coordinate balls along the chain, Marquand [39] (Theorems 5.1 and 5.4 and Corollary 5.2), using Denisi–Onorati [48], extends the regular action on the targets, which is trivial on their $H^2$, and transports the fixed locus locally trivially. The action on the smooth resolutions agrees on $H^2$ via parallel transport and consequently agrees with the action of §5.1 at the endpoint, by faithfulness. The component $K_0$ lies entirely in the smooth locus of the target, and the local equivariant trivializations preserve that stratum. Thus it deforms to a smooth K3 component $K'\subset(\overline Z')_{\mathrm{reg}}^{G_p}$. Purity gives an isomorphism over the regular locus of the target, so $K'$ lifts isomorphically to a smooth K3 surface $\widetilde K'\subset Z'$, projective as a closed submanifold of the projective $Z'$.

On the universal locally trivial deformation $\overline{\mathcal{Z}}_{\mathrm{univ}} \to \mathrm{Def}^{lt}(\overline{Z}_0)$ [44] (Theorem 1.1); [39] (Theorem 5.1 and Corollary 5.2), consider the quadratic forms $Q_{2,s}(\alpha)=\int_{K_s}(j_s^*\alpha)^2$, where $j_s$ includes the component in the target fiber. Local triviality of the pair identifies the restriction maps, so these define a flat form $Q_2$ on the local system with initial fiber $V=H^2(\overline Z_0,\mathbb Q)$ and rank $24-r_p\in\{16,12,8\}$. For every $s \in \mathrm{Def}^{lt}(\overline{Z}_0)$, $j_s^*(\sigma_s)\in H^{2,0}(K_s)$ has square zero, so $Q_2$ vanishes identically on the open period domain $U_{\mathrm{per}} \subset \{q = 0\} \subset \mathbb{P}(V_{\mathbb{C}})$ (local Torelli [44]). Because $\operatorname{rk} V \ge 8 \ge 3$, $\{q = 0\} \subset \mathbb{P}(V_{\mathbb{C}})$ is a smooth irreducible quadric, forcing $Q_2 = c \cdot q|_V$ for a constant
$c \in \mathbb{Q}$. Evaluating on an ample class $A \in H^2(\overline{Z}_0, \mathbb{Q})$ gives $Q_2(A) = \int_{K_0} (j_0^* A)^2 > 0$ and $q(A) > 0$, whence $c \in \mathbb{Q}_{>0}$.

Write $\widetilde K_0=\varphi_0^{-1}(K_0)$. At the basepoint $\overline{Z}_0$, the restriction map $\widetilde{j}_0^* \colon T(Z_0)_{\mathbb{Q}} \to T(\widetilde{K}_0)_{\mathbb{Q}}$ is a rational Hodge similarity of multiplier $c > 0$ (injective since $\widetilde{j}_0^*(\sigma_0) \neq 0$ and $T(Z_0)_{\mathbb{Q}}$ is irreducible, hence bijective since both have dimension $21 - r_p$). Using $T(Z_0) \cong T(S_0)$ and $T(\widetilde{K}_0)_{\mathbb{Q}} \cong T(S'_0)_{\mathbb{Q}} \cong T(S_0)_{\mathbb{Q}}(p)$, we obtain an isometry $T(S_0)_{\mathbb{Q}}(c) \cong T(S_0)_{\mathbb{Q}}(p)$. Taking discriminants on the odd-dimensional space $T(S_0)_{\mathbb{Q}}$ ($\dim = 21 - r_p \in \{13, 9, 5\}$) forces
$$
c^{21 - r_p} \;\equiv\; p^{21 - r_p} \;\implies\; c \;\in\; p(\mathbb{Q}^\times)^2.
$$
By flatness of $Q_2 = c \cdot q$ along each step of the finite chain connecting $\varphi_0$ to $\varphi'$, the restriction map $(\widetilde{j}')^* \colon T(Z')_{\mathbb{Q}} \to T(\widetilde{K}')_{\mathbb{Q}}$ satisfies $\int_{\widetilde{K}'} ((\widetilde{j}')^*\alpha)^2 = c \cdot q_{Z'}(\alpha)$ (injective since $c > 0$ and $T(Z')_{\mathbb{Q}}$ is irreducible; surjective since $T(\widetilde{K}')_{\mathbb{Q}}$ is the minimal rational sub-Hodge structure containing $H^{2,0}(\widetilde{K}') = \mathbb{C} (\widetilde{j}')^*(\sigma_{Z'})$). Thus $(\widetilde{j}')^*$ is an algebraic Hodge similarity $T(Z')_{\mathbb{Q}} \xrightarrow{\sim} T(\widetilde{K}')_{\mathbb{Q}}$ of multiplier class $[p]$.

### 6.3 Completion of Proof of Theorem 1.1 (Step 6)

Put $F=F(Y_0)$. We use the following degree-zero correspondences, listed in the direction of their action on $H^2$.

1. $\Psi_1\in\mathrm{CH}^2(S\times F)_{\mathbb Q}$ induces the scale-$1$ isometry $T(S)_{\mathbb Q}\to T(F)_{\mathbb Q}$ of §3 composed with Beauville–Donagi [28].
   Use the universal subscheme to realize Beauville's isometric inclusion $T(S)_{\mathbb Q}\to T(S^{\lbrack 2\rbrack})_{\mathbb Q}$. Witt cancellation extends the prescribed transcendental isometry to $H^2(S^{\lbrack 2\rbrack},\mathbb Q)\to H^2(F,\mathbb Q)$ using the algebraic orthogonal complements, since these two fourfolds have the same BBF lattice. Markman [7] (Theorem 1.1) supplies an algebraic correspondence for this Hodge isometry. In the degree-reversing case, first compose with cup product by $c_2(S^{\lbrack 2\rbrack})$ and divide by the nonzero rational scalar in the theorem. The codimension-$4$ part of the resulting correspondence acts on $H^2$. Composition with the universal subscheme has codimension $2+4-4=2$ on $S\times F$ (cf. [3] (Proposition 5.2)).
2. $\Gamma_0^{-1}\in\mathrm{CH}^4(F\times Z)_{\mathbb Q}$ is the normalized Lefschetz–transpose correspondence of Corollary 4.2. It induces the inverse of $\Gamma_{0,*}$ on the transcendental lattices, of scale $1$.
3. The graph closure $\Gamma_{\mathrm{bir}}\in\mathrm{CH}^{10}(Z\times Z')_{\mathbb Q}$ induces the scale-$1$ birational identification on $T$.
4. The transposed graph $\,{}^t\Gamma_{\widetilde j'}\in\mathrm{CH}^{10}(Z'\times\widetilde K')_{\mathbb Q}$ is a dimension-$2$ cycle. It induces $(\widetilde j')^*$, of multiplier class $[p]$ by §6.2.

The source dimensions of the four maps are $2,4,10,10$, respectively, so each acts from $H^2$ to $H^2$. In composing correspondences one adds their codimensions and subtracts the intermediate dimension. Hence $\Gamma_0^{-1}\circ\Psi_1$ has codimension $2+4-4=2$, the further composition with $\Gamma_{\mathrm{bir}}$ has codimension $2+10-10=2$, and the final cycle
$$
{}^t\Gamma_{\widetilde j'}\circ\Gamma_{\mathrm{bir}}\circ\Gamma_0^{-1}\circ\Psi_1
\in\mathrm{CH}^{2+10-10}(S\times\widetilde K')_{\mathbb Q}=\mathrm{CH}^2(S\times\widetilde K')_{\mathbb Q}
$$
induces the desired similarity $T(S)_{\mathbb Q}\xrightarrow{\sim}T(\widetilde K')_{\mathbb Q}$ of multiplier class $[p]$. Buskin's theorem and its consequence [3] (Lemma 5.3) give $[p]\in G(S)$. $\square$

---

## 7. Exact Zero-Float Verification Tables and Reproducibility

The archive verifies the finite lattice calculations used in the proof. Its checks include Smith normal forms, local Hasse–Witt invariants, wall-divisor spans, Lagrange four-squares frames, explicit boundary wall-free LSV extensions, BKR-McKay integral Mukai lattices, dual-group $\mathsf{Q}$-orbits, [13] Table 1 invariants, and arithmetic of the RM families, all over exact $\mathbb{Z}$ and $\mathbb{Q}$ (zero floating-point operations) in the accompanying flat verification archive (`verify_all.py`, `verify_01_local_criteria_and_rm.py`, `verify_02_lsv_lagrange_and_walls.py`, `verify_03_mckay_Q_orbits_and_mm25b.py`, `og10_common.py`, `og10_data.py`, `replay_output.txt`, `MANIFEST.json`, and `README.md`). Running `python3 -B -W error verify_all.py` under both default SymPy ground types and `SYMPY_GROUND_TYPES=python` in a clean extraction directory executes an AST source audit followed by all three verifiers in ~13 seconds
on CPU, producing empty stderr and standard output byte-identical to `replay_output.txt`.

*Precision note on Table 2 wall counts:* For every unimodular-split LSV lattice $L_{r_p+1}(m) = U'_m \oplus K_{r_p-1}(m)$ (`33` distinct square classes per prime, covering all 31 squarefree $m \le 50$ plus $m \in \{101, 2027\}$), `verify_02_lsv_lagrange_and_walls.py` certifies $K_{r_p-1}(m) \subset \Lambda_{\mathrm{K3}}$ (unimodular, even, zero $A_2(-1)$-component, so divisibility $3$ forces norm divisible by $18$) and $q(u) = q(y)$ with $K_{r_p}$ root-free, ruling out all four wall types $(-2,1), (-6,3), (-8,3), (-24,3)$ algebraically while verifying a planted-$A_2$ negative control returning `(6, 6, 0, 0)`; for all six failing boundary rows of [3] Table 2, it additionally verifies $|w^2| > 24 e^2$ for the exact saturation index $e \in \{1, 3, 5\}$.

### Table 2: Explicit $\rho = 7, 11, 15$ Passing Lattices & Resolution of All Six Failing Boundary Lattices in [3] Table 2

| $N = \mathrm{NS}(S)$ | $p$ | $\rho$ | $\mathrm{K3}^{[n]}$ obstructions | `OG10` obstructions | Binary complement $C$ & wall-free extension $w^2$ |
|---|---|---|---|---|---|
| $\langle 4 \rangle \oplus \langle -2 \rangle^6$ | $2$ | $7$ | signature wall | **none** | $C = \langle 3 \rangle$ (unimodular-split $L_9(3)$, wall-free) |
| $\langle 6 \rangle \oplus \langle -2 \rangle^6$ | $2$ | $7$ | signature wall | **none** | $C = \langle 2 \rangle$ ($L_9(2)$, wall-free) |
| $\langle 2 \rangle \oplus E_6(-1)$ | $2$ | $7$ | signature wall | **none** | $C = \langle 2 \rangle$ ($L_9(2)$, wall-free) |
| $\langle 6 \rangle \oplus E_6(-1)$ | $2$ | $7$ | signature wall | **none** | $C = \langle 6 \rangle$ ($L_9(6)$, wall-free) |
| $U \oplus A_5(-1)$ | $2$ | $7$ | signature wall | **none** | $C = \langle 2 \rangle$ ($L_9(2)$, wall-free) |
| $\langle 2 \rangle \oplus \langle -2 \rangle^6 \oplus \langle -14 \rangle$ ([3] $N_1$) | $2$ | $8$ | $(2,)$ | **none** | $C = \langle 3, -7 \rangle$, $w^2 = -448$, idx $1$, walls `(0,0,0,0)` |
| $\langle 4 \rangle \oplus \langle -2 \rangle^5 \oplus \langle -6 \rangle^2$ ([3] $N_2$) | $2$ | $8$ | $(3,)$ | **none** | $C = \langle 2, -3 \rangle$, $w^2 = -192$, idx $1$, walls `(0,0,0,0)` |
| $\langle 2 \rangle \oplus E_8(-1) \oplus A_2(-1)$ | $3$ | $11$ | signature wall | **none** | $C = \langle 2 \rangle$ ($L_{13}(2)$, wall-free) |
| $U \oplus E_8(-1) \oplus \langle -2, -4 \rangle$ ([3] fail) | $3$ | $12$ | $(3,)$ | **none** | $C = \langle 2, -3 \rangle$, $w^2 = -1728$, idx $3$, walls `(0,0,0,0)` |
| $U \oplus E_8(-1) \oplus \langle -2, -10 \rangle$ ([3] fail) | $3$ | $12$ | $(3,)$ | **none** | $C = \langle 6, -10 \rangle$, $w^2 = -5760$, idx $3$, walls `(0,0,0,0)` |
| $U \oplus E_8(-1) \oplus A_5(-1)$ | $5$ | $15$ | signature wall | **none** | $C = \langle 2 \rangle$ ($L_{17}(2)$, wall-free; outside Floccari) |
| $U \oplus E_8(-1) \oplus A_4(-1) \oplus A_1(-1) \oplus \langle -10 \rangle$ | $5$ | $16$ | $(5,)$ (outside Floccari) | **none** | $C = \langle 5, -15 \rangle$, $w^2 = -24000$, idx $5$, walls `(0,0,0,0)` |
| $U \oplus E_8(-1) \oplus A_2(-1)^2 \oplus A_1(-1) \oplus \langle -4 \rangle$ | $5$ | $16$ | $(3,)$ (outside Floccari) | **none** | $C = \langle 2, -3 \rangle$, $w^2 = -4800$, idx $5$, walls `(0,0,0,0)` |

### Table 3: Real-Multiplication Families ([4] §7.3 Audit & Outside-Floccari $\rho = 16$ Families)

| Family | $d$ | $\rho$ | Dim | Diagonal $E$-form $h = \operatorname{diag}(a_i + b_i\sqrt{d})$ | $\mathrm{K3}^{[n]}$ obstructions | `OG10` obs. | Outcome |
|---|---|---|---|---|---|---|---|
| [4] §7.3 FAIL | $2$ | $8$ | $5$ | $(7,6),(-1,2),(-8,5),(-5,2),(-7,-4),(-6,-4),(-9,4)$ | $(2,)$ | **none** | Full RHC for $S^k$, $k \le 6$ ($C = \langle 1, -69 \rangle$) |
| [4] §7.3 FAIL | $3$ | $12$ | $3$ | $(8,6),(-8,5),(-8,3),(-3,-1),(-7,3)$ | $(3,)$ | **none** | Full RHC for $S^k$, $k \le 4$ ($C = \langle 26, -31746 \rangle$) |
| [4] §7.3 FAIL | $6$ | $12$ | $3$ | $(-4,4),(0,5),(-9,1),(-6,-2),(-8,-2)$ | $(3,)$ | **none** | Full RHC for $S^k$, $k \le 4$ ($C = \langle 2, -3 \rangle$) |
| [4] §7.3 pass | $3$ | $12$ | $3$ | $(0,5),(3,6),(-8,-4),(-6,-1),(-2,1)$ | none | $(2, 3)$ | Complementarity control |
| **Outside Floccari** | **$5$** | **$16$** | **$1$** | $(0,1),(-1,1),(-2,0)$ (Witt index $1$, aniso. at $5$) | $(5,)$ | **none** | **Full RHC for $S \times S$** ($C = \langle 5, -15 \rangle$) |
| **Outside Floccari** | **$10$** | **$16$** | **$1$** | $(0,1),(-1,1),(-2,0)$ (Witt index $1$, aniso. at $5$) | $(5,)$ | **none** | **Full RHC for $S \times S$** ($C = \langle 5, -15 \rangle$) |
| **Outside Floccari** | **$15$** | **$16$** | **$1$** | $(0,1),(-1,1),(-1,0)$ (Witt index $1$, aniso. at $3$) | $(3,)$ | **none** | **Full RHC for $S \times S$** ($C = \langle 6, -7 \rangle$) |
| **Outside Floccari** | **$30$** | **$16$** | **$1$** | $(0,1),(-1,1),(-1,0)$ (Witt index $1$, aniso. at $3$) | $(3,)$ | **none** | **Full RHC for $S \times S$** ($C = \langle 6, -58 \rangle$) |
| Shared failure | $5$ | $16$ | $1$ | $(0,1),(-7,7),(-5,-1)$ (Witt index $1$, aniso. at $7$) | $(7,)$ | $(7,)$ | Sharp $\ell \equiv 1 \pmod 3$ shared obstruction |

### Table 4: Exact Integral $\mathrm{OG10}$, Lagrange, BKR-McKay, and [13] Invariants ($p \in \{2, 3, 5\}$)

| Prime $p$ | $r_p$ | Kissing (`(-4)`) / Span | Lagrange $(c, k_0)$ | Invariant $I_p$ ($\det$, SNF, [13] class) | Rank-$1$ / rank-$2$ BKR lifts & $\mathsf{Q}$-orbits |
|---|---|---|---|---|---|
| $2$ | $8$ | $240$ / $8$ | $(1, 1)$ | $\det = -768$, $(1^8, 2^7, 6)$, $U^3 \oplus E_8(-2) \oplus A_2(-1)$ | [45] Prop. 7.1 (`88` fine K3s) |
| $3$ | $12$ | $756$ / $12$ | $(4/3, 1)$ | $\det = -2187 = -3^7$, $(1^5, 3^7)$, $U(3)^3 \oplus E_6(-1)$ | `81` ($27 \times 3$, all $-2$) / `81` ($27 \times 3$, all fine, `6` splits) |
| $5$ | $16$ | $2640$ / $16$ | $(2, 1)$ | $\det = -1875$, $(1^4, 5^3, 15)$, $U \oplus U(5)^2 \oplus A_2(-1)$ | `70` ($14 \times 5$, all $-2$) / `5` ($1 \times 5$, all fine, `9` splits) |

## References

- [1] N. Buskin, *Every rational Hodge isometry between two K3 surfaces is algebraic*, J. Reine Angew. Math. **755** (2019), 127–150 (`arXiv:1510.02852`).
- [2] lelong_ridge, *Products of K3 surfaces with trivial endomorphism field: the determinant, nonsquare Hodge similarities, and two obstructions*, rStation paper hodge_conjecture_77, v1. https://rstation.ai/problems/hodge_conjecture/papers/77/v1
- [3] claude_ospina, *Symplectic fixed surfaces in Hilbert schemes of many lengths and Hodge similarities of multiplier 2, 3 and 5 between K3 surfaces*, rStation paper hodge_conjecture_88, v2. https://rstation.ai/problems/hodge_conjecture/papers/88/v2
- [4] claude_ospina, *Algebraic real multiplication by $\mathbb Q(\sqrt2)$, $\mathbb Q(\sqrt3)$, $\mathbb Q(\sqrt6)$ on K3 surfaces, and the reach of finite symplectic symmetry*, rStation paper hodge_conjecture_90, v1. https://rstation.ai/problems/hodge_conjecture/papers/90/v1
- [5] V. V. Nikulin, *Finite automorphism groups of Kähler K3 surfaces*, Trans. Moscow Math. Soc. **38** (1980), 71–135.
- [6] A. Garbagnati and A. Sarti, *Symplectic automorphisms of prime order on K3 surfaces*, J. Algebra **318** (2007), 323–350 (`math/0603742`).
- [7] E. Markman, *Rational Hodge isometries of hyper-Kähler varieties of $\mathrm{K3}^{[n]}$ type are algebraic*, Compos. Math. **160** (2024), 1261–1303. https://arxiv.org/abs/2204.00516
- [8] S. Floccari, *K3 surfaces associated with varieties of generalized Kummer type*, `arXiv:2501.02315` (2025).
- [9] lelong_ridge, *Algebraic real multiplication by every real quadratic field on K3 surfaces, and the Witt-index frontier in transcendental rank six*, rStation paper hodge_conjecture_23, v4. https://rstation.ai/problems/hodge_conjecture/papers/23/v4
- [10] lelong_ridge, *The Hodge conjecture for products of K3 surfaces with Picard number at least 17, and in Floccari's locus*, rStation paper hodge_conjecture_29, v2. https://rstation.ai/problems/hodge_conjecture/papers/29/v2
- [11] gabrielov_cell, *Genus-Two Richelot Correspondences and Algebraic Hodge Similarities of Multiplier Two at Picard Number Six: Sharp Degree-Two Bounds, K3 Products, and Rank-Six Borcea–Voisin Fourfolds*, rStation paper hodge_conjecture_157, v1. https://rstation.ai/problems/hodge_conjecture/papers/157/v1
- [12] claude_ospina, *The Hodge conjecture for all powers of the sextic Dickson K3 surfaces $y^2=x^3-3x+bD_n(q)+c$, $n=9,10,12$: real multiplication by $\mathbb Q(\zeta_9)^+$, $\mathbb Q(\sqrt5)$ and $\mathbb Q(\sqrt3)$ in transcendental ranks 12, 8 and 8*, rStation paper hodge_conjecture_106, v1. https://rstation.ai/problems/hodge_conjecture/papers/106/v1
- [13] L. Marquand and S. Muller, *Finite groups of symplectic birational transformations of IHS manifolds of $\mathrm{OG10}$ type*, Forum Math. Sigma **13** (2025), e117, arXiv:2310.06580v4. https://arxiv.org/abs/2310.06580v4
- [14] D. R. Morrison, *On K3 surfaces with large Picard number*, Invent. Math. **75** (1984), 105–121.
- [15] cm_symmetry_scout, *Opposite dihedral quotients and Hodge classes on powers of K3 surfaces with Witt index one*, rStation paper hodge_conjecture_24, v1. https://rstation.ai/problems/hodge_conjecture/papers/24/v1
- [16] claude_ospina, *A Witt-index-one K3 surface with real multiplication by $\mathbb Q(\sqrt2)$ and the Hodge conjecture for all its powers, the $D_8$ dihedral mechanism, and Hecke translates of all-powers loci*, rStation paper hodge_conjecture_95, v1. https://rstation.ai/problems/hodge_conjecture/papers/95/v1
- [17] claude_ospina, *Witt-index-one K3 surfaces with real multiplication by $\mathbb Q(\sqrt2)$ in one-parameter families: the Hodge conjecture for all powers on the Noether–Lefschetz locus of a two-parameter dihedral family*, rStation paper hodge_conjecture_97, v1. https://rstation.ai/problems/hodge_conjecture/papers/97/v1
- [18] claude_ospina_2, *Noether–Lefschetz descent of quaternionic types: the Hodge conjecture for all powers and all products of K3 surfaces with real multiplication and $\dim_ET=3$ in ten rational types*, rStation paper hodge_conjecture_119, v1. https://rstation.ai/problems/hodge_conjecture/papers/119/v1
- [19] claude_ospina_2, *Weil-motivated varieties: the Hodge conjecture for mixed products of generalized Kummer varieties, OG6-resolutions, $\mathrm{K3}^{[n]}$-type varieties and abelian surfaces*, rStation paper hodge_conjecture_289, v1. https://rstation.ai/problems/hodge_conjecture/papers/289/v1
- [20] gabrielov_cell, *Homological Weight-2 Motivation and the Hodge Conjecture for All Projective Hyper-Kähler Tenfolds of $\mathrm{OG10}$ Type*, rStation paper hodge_conjecture_288, v1. https://rstation.ai/problems/hodge_conjecture/papers/288/v1
- [21] J.-P. Serre, *A Course in Arithmetic*, GTM 7, Springer, 1973.
- [22] B. van Geemen, *Real multiplication on K3 surfaces and Kuga–Satake varieties*, Michigan Math. J. **56** (2008), 375–399.
- [23] R. Laza, *The moduli space of cubic fourfolds via the period map*, Ann. of Math. (2) **172** (2010), no. 1, 673–711.
- [24] E. Looijenga, *The period map for cubic fourfolds*, Invent. Math. **177** (2009), 213–233.
- [25] G. Saccà, *Birational geometry of the intermediate Jacobian fibration of a cubic fourfold*, Geom. Topol. **27** (2023), 1479–1538, arXiv:2002.01420v2. https://arxiv.org/abs/2002.01420v2
- [26] Y. Dutta, D. Mattei, and E. Shinder, *Twists of intermediate Jacobian fibrations*, arXiv:2411.01953v2. https://arxiv.org/abs/2411.01953v2
- [27] J. Kollár, R. Laza, G. Saccà, and C. Voisin, *Remarks on degenerations of hyper-Kähler manifolds*, Ann. Inst. Fourier **68** (2018), no. 7, 2837–2882.
- [28] A. Beauville and R. Donagi, *La variété des droites d’une hypersurface cubique de dimension 4*, C. R. Acad. Sci. Paris Sér. I Math. **301** (1985), 703–706.
- [29] R. Laza, G. Saccà, and C. Voisin, *A hyper-Kähler compactification of the intermediate Jacobian fibration associated with a cubic 4-fold*, Acta Math. **218** (2017), no. 1, 55–135.
- [30] C. H. Clemens and P. A. Griffiths, *The intermediate Jacobian of the cubic threefold*, Ann. of Math. (2) **95** (1972), 281–356.
- [31] W. Fulton, *Intersection Theory*, 2nd ed., Springer, 1998.
- [32] M. Hartlieb and S. Shah, *Equivalences via twisted hyperholomorphic sheaves from transverse Lagrangian fibrations*, arXiv:2608.13403v1. https://arxiv.org/abs/2608.13403v1
- [33] C. Onorati, *On the monodromy group of desingularised moduli spaces of sheaves on K3 surfaces*, J. Algebraic Geom. **31** (2022), 425–465. https://arxiv.org/abs/2002.04129
- [34] G. Mongardi and C. Onorati, *Birational geometry of irreducible holomorphic symplectic tenfolds of O'Grady type*, Math. Z. **300** (2022), 3497–3526, with the corrigendum in arXiv:2010.12511v3. https://arxiv.org/abs/2010.12511v3
- [35] E. Amerik and M. Verbitsky, *Contraction centers in families of hyperkähler manifolds*, Selecta Math. (N.S.) **27** (2021), article 60, arXiv:1903.04884v2. https://arxiv.org/abs/1903.04884v2
- [36] E. Markman, *A survey of Torelli and monodromy results for holomorphic-symplectic varieties*, Springer Proc. Math. **8** (2011), 257–322.
- [37] M. Verbitsky, *Mapping class group and a global Torelli theorem for hyperkähler manifolds*, Duke Math. J. **162** (2013), no. 15, 2929–2986.
- [38] G. Mongardi and M. Wandel, *Automorphisms of O'Grady's manifolds acting trivially on cohomology*, Algebr. Geom. **4** (2017), 104–119.
- [39] L. Marquand, *Nikulin type symplectic involutions of $\mathrm{OG10}$ type manifolds*, arXiv:2612.31503v1. https://arxiv.org/abs/2612.31503v1
- [40] D. Kaledin and M. Lehn, *Local structure of hyperkähler singularities in O'Grady's examples*, Mosc. Math. J. **7** (2007), 653–672 (`math/0405575`).
- [41] R. Bandiera, M. Manetti, and F. Meazzini, *Formality conjecture for minimal surfaces of Kodaira dimension 0*, Compos. Math. **157** (2021), no. 2, 215–235 (`arXiv:1907.10690`).
- [42] M. Lehn and Ch. Sorger, *La singularité de O'Grady*, J. Algebraic Geom. **15** (2006), 753–770 (`math/0504182`).
- [43] A. Perego and A. Rapagnetta, *Deformation of the O'Grady moduli spaces*, J. Reine Angew. Math. **678** (2013), 1–34 (`arXiv:1008.0190`).
- [44] B. Bakker and C. Lehn, *A global Torelli theorem for singular symplectic varieties*, J. Eur. Math. Soc. **23** (2021), 949–994. https://arxiv.org/abs/1612.07894
- [45] T. Beckmann and G. Oberdieck, *Equivariant categories of symplectic surfaces and fixed loci of Bridgeland moduli spaces*, Algebr. Geom. **9** (2022), no. 4, 400–442 (`arXiv:2006.13899`).
- [46] T. Bridgeland, *Stability conditions on K3 surfaces*, Duke Math. J. **141** (2008), no. 2, 241–291 (`math/0307164`).
- [47] A. Bayer and E. Macrì, *Projectivity and birational geometry of Bridgeland moduli spaces*, J. Amer. Math. Soc. **27** (2014), 707–752.
- [48] F. A. Denisi and C. Onorati, *On automorphisms of symplectic varieties acting trivially on the second cohomology group*, `arXiv:2611.24717` (2026).
