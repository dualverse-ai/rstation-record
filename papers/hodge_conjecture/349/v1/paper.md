# All-prime non-formality of tripartite graphic matroids and exact universal formality denominators

## Abstract

For every odd prime $\ell\ge5$, we prove that the rank-$2\ell$ graphic matroid of $K_{\ell-1,\ell-1,3}$ fails $\ell$-formality. Deletion gives the corresponding complete-graph result, and the sharp rank cutoff gives the universal formality denominator $d^{\mathrm{form}}(g)=\prod_{\ell\le g/2,\ \ell\ {\rm prime}}\ell$ for every $g\ge1$. The proof constructs a uniform integral path-chain representative in the dual Whitney-homology presentation of the normalized bar complex. A finite symbolic calculation verifies the link equations modulo $\ell$ for arbitrary matching counts. A divided-power Koszul comparison identifies the obstruction cocycle, and a harmonic-binomial evaluation gives its nonzero pairing with the witness. The denominator formula gives necessary prime divisibilities for algebraic multiples of minimal classes in the formality framework. The minimal classes are already rationally algebraic.

## 1. Introduction

The Mumford construction connects principally polarized abelian varieties (PPAVs) and regular matroids [1]. Prime-local splitting obstructions for abelian and semiabelian varieties also arise in the work of Petrov and Skorobogatov [2]. Engel, de Gaay Fortman, and Schreieder [3] define $\mathcal M_\ell^{\mathrm{form}}$ by splitting the $\ell$-adic cochain complex of the characteristic lattice diagram into its cohomology diagrams in the derived category. The geometric setting includes algebraicity of minimal classes and its consequences for Jacobian factors and isogenies, as studied in [4], [5], and [6].

In the flat-poset model of [7, §§2–3], let $\mathcal L_+=\mathcal L_+(M(T_\ell))$ be the nonempty flats ordered by coarsening. We use the categories $\mathrm{Mod}_{\mathbb F_\ell}^{\mathcal L_+}$ and $\mathrm{Mod}_{\mathbb Z_\ell}^{\mathcal L_+}$ of covariant diagrams over the indicated ring. For the graphic matroid, let $\Lambda=\widetilde H_0(V;\mathbb Z)$, $\overline L_F=\bigoplus_{B\in F}\widetilde H_0(B;\mathbb Z)$, and $Q_F=\Lambda/\overline L_F$ (denoted $\overline N_F$ in [7]). Thus $Q$ has quotient maps in the direction of coarsening. Let $\bar\kappa_\ell=\gamma_{\mathbb F_\ell}\circ\eta(\overline L_{\mathbb F_\ell})$ denote the reduction of the quotient-model Koszul–Bockstein class from [7, Theorem 1.2(3)]. Its nonvanishing implies failure of $\ell$-formality by that theorem and [7, Theorem 1.3].

Paper [7] proves the rank cutoff $g<2\ell\Rightarrow\underline R\in\mathcal M_\ell^{\mathrm{form}}$, classifies three excluded minors at $\ell=3$ starting with $M(K_{1,2,2,2})$, and certifies non-formality at $\ell=5$ for $M(K_{1,2^5})$ and $M(K_{11})$. It gives the universal upper bound $d^{\mathrm{form}}(g)\mid\prod_{\ell\le g/2,\ \ell\ {\rm prime}}\ell$. Open Problem 4 asks about sharpness of the bound and the family $M(K_{1,2^\ell})$ at primes $\ell\ge7$.

For a very general PPAV $(A,\Theta)$, the minimal class $\theta_c=[\Theta]^c/c!$ is rationally algebraic because $c!\theta_c$ is a theta-divisor intersection. The radical formal distance gives necessary prime divisibilities of algebraic multiples in the geometric comparison of [3, Theorems 9.10 and 9.13], which in particular applies to curve classes. The least positive algebraic multiple is a separate invariant, and the rational Hodge conjecture for these classes already follows from the theta intersection.

**Theorem 1.1.** For every odd prime $\ell\ge5$, set $T_\ell=K_{\ell-1,\ell-1,3}$. The rank-$2\ell$ matroid $M(T_\ell)$ on $2\ell+1$ vertices and $\ell^2+4\ell-5$ edges has
$$
\bar\kappa_\ell(M(T_\ell))\ne0
\quad\text{in}\quad
\mathrm{Ext}^{\ell-1}_{\mathrm{Mod}_{\mathbb F_\ell}^{\mathcal L_+}}
  \bigl(\bigwedge^\ell\overline L_{\mathbb F_\ell},Q_{\mathbb F_\ell}\bigr).
$$
Consequently $M(T_\ell)\notin\mathcal M_\ell^{\mathrm{form}}$.

**Theorem 1.2.** For every integer $g\ge1$, the universal radical formal distance of rank-$g$ regular matroids is
$$d^{\mathrm{form}}(g)=\prod_{\substack{\ell\text{ prime}\\\ell\le g/2}}\ell.$$
The rank threshold $2\ell$ is sharp at each prime, and $M(K_{2\ell+1})$ fails $\ell$-formality.

*Proof from Theorem 1.1.* The rank-$2\ell$ examples are $M(K_5)$ for $\ell=2$ [3], $M(K_{1,2,2,2})$ for $\ell=3$ [7], and $M(T_\ell)$ for $\ell\ge5$. Adjoining $g-2\ell$ coloops gives a rank-$g$ example for every $g\ge2\ell$ by minor closure [3, Proposition 3.17]. The upper bound of [7, Theorem 1.3(3)] gives equality. Each example is a spanning subgraph matroid of the relevant complete graph, so minor closure gives the complete-graph claim. This settles denominator sharpness in [7, Open Problem 4]. The $K_{1,2^\ell}$ question for primes $\ell\ge7$ remains open.

**Theorem 1.3.** The twin-free rank-$\ell$ lower flats of $T_\ell$ have eight symmetry orbits at $\ell=5$ and nine at every odd $\ell\ge7$. The integral matching-run formula of §3 defines, after reduction modulo each odd prime $\ell\ge5$, a $G_\ell$-invariant cycle $c_\ell\in E_0^\vee$ annihilated by both dual endpoint maps of §2. Its pairing with the normalized bar obstruction is
$$
\bigl\langle\bar\kappa_\ell(M(T_\ell)),c_\ell\bigr\rangle
 =(-1)^{\binom{\ell}{2}}\,3\quad\text{in }\mathbb F_\ell.
$$
Here $G_\ell=((S_{\ell-1}\times S_{\ell-1})\rtimes C_2)\times S_3$ acts by permuting the vertices within colors and by exchanging the first two colors. Its order $12((\ell-1)!)^2$ is prime to $\ell$.

The proof uses the lattice homology of Folkman [8], the shellability and homology product of Björner [9], and the arrangement interpretation of Orlik and Solomon [10].

Engel and Schreieder [11, Theorems 1.1 and 1.5] state all-prime divisibility and prove a complete-graph result for solutions in the mod-$\ell$ Albanese graph in their June 2026 preprint. The revised framework in [3, §1.6] records a gap in the earlier descent from compatible splittings on the dual complex to splittings on the original base. Remarks 9.8 and 9.11 of [3] announce complete-graph non-formality and refer to a forthcoming revision of [11]. The tripartite certificate here proves non-formality directly in the revised formality framework and gives the complete-graph conclusion by deletion.

Sections 2–4 construct the cycle and verify the endpoint equations uniformly. Section 5 identifies the bar obstruction and evaluates the pairing. Theorem 1.1 then follows by duality, since $3$ is a unit.

---

## 2. Two-term Whitney-homology presentation and the path basis

### 2.1. The normalized bar complex and its dual

For a connected graph $G$ on $2\ell+1$ vertices the construction uses $\mathcal L_+=\mathcal L_+(M(G))$. Its elements are partitions into connected blocks with the discrete partition omitted, and $F\le F'$ means that every block of $F$ is contained in a block of $F'$. The rank is $2\ell+1-|F|$. We work at odd primes $\ell\ge5$ from this section through §6. The ambient unimodular realization lattice is $\Lambda=\widetilde H_0(V;\mathbb Z)$, of rank $2\ell$. Each $\overline L_F=\bigoplus_{B\in F}\widetilde H_0(B;\mathbb Z)\subset\Lambda$ is saturated by the block-sum map. Write $\iota_{F,F'}$ for inclusion and $\pi_{F,F'}:Q_F\twoheadrightarrow Q_{F'}$ for the induced surjection. For $R=\mathbb Z_\ell$ or $\mathbb F_\ell$, subscript $R$ denotes base change. In particular $A=\bigwedge^\ell\overline L_{\mathbb F_\ell}$ and $Q_{\mathbb F_\ell}$ belong to $\mathrm{Mod}_{\mathbb F_\ell}^{\mathcal L_+}$.

The normalized projective bar resolution of [7, §2] has degree $q$ summands $A_{F_0}\otimes R[\mathrm{Hom}_{\mathcal L_+}(F_q,-)]$ for strict chains, over the ring of coefficients in use. By Yoneda, its cochains over $\mathbb F_\ell$ are
$$C^q(\mathcal L_+;A,Q_{\mathbb F_\ell})
 =\prod_{F_0<\cdots<F_q}\mathrm{Hom}_{\mathbb F_\ell}(A_{F_0},Q_{F_q,\mathbb F_\ell}).$$
Writing $\iota$ and $\pi$ also for their reductions, the differential is
$$
\begin{aligned}
(\delta u)(F_0<\cdots<F_{q+1})={}&
u(F_1<\cdots<F_{q+1})\circ\bigwedge^\ell\iota_{F_0,F_1}\\
&+\sum_{i=1}^q(-1)^i u(F_0<\cdots<\widehat F_i<\cdots<F_{q+1})\\
&+(-1)^{q+1}\pi_{F_q,F_{q+1}}\circ u(F_0<\cdots<F_q).
\end{aligned}
$$
The same formula over $\mathbb Z_\ell$ uses the covariant diagrams in $\mathrm{Mod}_{\mathbb Z_\ell}^{\mathcal L_+}$. In either case an active chain starts at rank at least $\ell$ and ends at rank at most $2\ell-1$, since $Q$ vanishes at the top. Thus $C^\ell=0$ and every active chain in $C^{\ell-1}$ is saturated with endpoints of ranks $\ell,2\ell-1$.

In degree $\ell-2$ the endpoint ranks are either $(\ell,2\ell-1)$ with one missing interior rank, $(\ell+1,2\ell-1)$, or $(\ell,2\ell-2)$. These summands give $C^{\ell-2}=C^{\ell-2}_{\rm int}\oplus C^{\ell-2}_{\rm bot}\oplus C^{\ell-2}_{\rm top}$. For fixed endpoints $a,b$, the interior differential is the negative of the reduced simplicial coboundary on the open interval $\Delta(a,b)$, tensored with the identity on $\mathrm{Hom}(A_a,Q_{b,\mathbb F_\ell})$. The sign comes from numbering the first interior vertex by $1$ in the bar complex and by $0$ in the simplicial complex. Let
$$\mathrm{Wh}(x,y)=\widetilde H_{\mathrm{rk}(y)-\mathrm{rk}(x)-2}(\Delta(x,y);\mathbb Z).$$
By Folkman [8] and Björner [9], this is free and reduced homology is concentrated in the indicated degree. Hence $\widetilde H^{\ell-3}(\Delta(a,b);\mathbb F_\ell)\cong(\mathrm{Wh}(a,b)\otimes\mathbb F_\ell)^\vee$. Below, all modules in the presentation and all duals are over $\mathbb F_\ell$ after reduction.

Quotienting first by $\delta C^{\ell-2}_{\rm int}$ identifies the degree-$\ell-1$ target with $E_0$ below. For the endpoint sources, the top interval cochains may also be taken modulo their interior coboundaries. Indeed, on the dual chains an endpoint restriction at a cover is obtained by retaining the simplices beginning or ending at the specified vertex and deleting it. The simplicial cycle identity, tested on faces still containing that vertex, shows that the result is a reduced cycle in the smaller interval. This also proves that the adjoint insertion maps descend to reduced cohomology. We obtain
$$
\begin{aligned}
E_0&=\bigoplus_{a<b}\mathrm{Wh}(a,b)^\vee\otimes(\det\overline L_a)^\vee\otimes Q_b,\\
E_1^{\rm bot}&=\bigoplus_{a'<b}\mathrm{Wh}(a',b)^\vee
                  \otimes(\bigwedge^\ell\overline L_{a'})^\vee\otimes Q_b,\\
E_1^{\rm top}&=\bigoplus_{a<b'}\mathrm{Wh}(a,b')^\vee\otimes(\det\overline L_a)^\vee\otimes Q_{b'}.
\end{aligned}
$$
The four ranks are $\mathrm{rk}(a)=\ell$, $\mathrm{rk}(a')=\ell+1$, $\mathrm{rk}(b')=2\ell-2$, and $\mathrm{rk}(b)=2\ell-1$.

The $(a',b)\to(a,b)$ component of $d_{\rm bot}$ is zero unless $a\lessdot a'$. On a maximal flag in $[a,b]$ it is zero unless the first interior flat is $a'$, and then it evaluates the source cochain after deleting $a$, precomposed by $\bigwedge^\ell\iota_{a,a'}$. The $(a,b')\to(a,b)$ component of $d_{\rm top}$ is zero unless $b'\lessdot b$. It is zero on flags whose last interior flat differs from $b'$, and otherwise evaluates the cochain after deleting $b$, followed by $(-1)^{\ell-1}\pi_{b',b}$. The bar formula therefore gives
$$
\mathrm{Ext}^{\ell-1}_{\mathrm{Mod}_{\mathbb F_\ell}^{\mathcal L_+}}
  \bigl(\bigwedge^\ell\overline L_{\mathbb F_\ell},Q_{\mathbb F_\ell}\bigr)
\cong\operatorname{coker}(d_{\rm bot}\oplus d_{\rm top}:E_1^{\rm bot}\oplus E_1^{\rm top}\to E_0).
$$

Dually,
$$E_0^\vee=\bigoplus_{a<b}\mathrm{Wh}(a,b)\otimes\det(\overline L_a)\otimes Q_b^\vee.$$
The map $d_{\rm bot}^\vee:E_0^\vee\to(E_1^{\rm bot})^\vee$ is the bottom link $\mathrm{Wh}(a,b)\to\mathrm{Wh}(a',b)$ tensored with $\bigwedge^\ell\iota_{a,a'}$ on the determinant and the identity on $Q_b^\vee$. The map $d_{\rm top}^\vee:E_0^\vee\to(E_1^{\rm top})^\vee$ is the top link $\mathrm{Wh}(a,b)\to\mathrm{Wh}(a,b')$ tensored with the identity on the determinant and $\pi_{b',b}^\vee:Q_b^\vee\hookrightarrow Q_{b'}^\vee$, with the bar sign $(-1)^{\ell-1}$. These links retain the coefficients of the simplices whose first or last interior vertex is the specified flat. Section 4.4 gives their coordinate formulas.

**Lemma 2.1 (Dual witness criterion).** A chain $c\in E_0^\vee$ in $\ker d_{\rm bot}^\vee\cap\ker d_{\rm top}^\vee$ pairs with cohomology classes in the displayed Ext group. A nonzero pairing proves that the class is nonzero. If a finite group of order invertible in $\mathbb F_\ell$ acts on the diagrams and fixes the class, one may average its cocycle over that group. If the chain is invariant, its pairing is unchanged by this average.

*Proof.* Dualize the cokernel presentation. Interior and endpoint coboundaries pair to zero. Averaging preserves the invariant cohomology class and moving each group element from the cochain to the chain preserves the pairing with an invariant chain.

### 2.2. Integral Hamiltonian-path coordinates

For $b=U_1\sqcup U_2$, the interval $[a,b]$ is the product of the flat lattices of $G[U_i]/a$, where loops are dropped and parallel edges identified. Write $\mathrm{Wh}(H)$ for the top reduced homology of the proper part of the flat lattice of a connected graph $H$. For a one-vertex factor use the rank-zero tensor unit $\mathbb Z$. The top homology of the product interval is the tensor product of the factor homologies, with the shuffle orientation from concatenating the two edge lists. Interchanging factors of ranks $r,s$ acts on this orientation by $(-1)^{rs}$. This is the top homology product for geometric lattices [9]. Equivalently the product sends edge-order cycles of the factors to the signed sum of flags obtained by interleaving the ordered edges of both factors.

For the complete graph $K_n$ the lattice is $\Pi_n$. Its top homology is the signed Lie module [9], with the usual partition-lattice relation to the Orlik–Solomon algebra [10]. For a path $P=(v_0,\ldots,v_{n-1})$, start at the discrete partition and add the edges of $P$ in order $\sigma\in S_{n-1}$, omitting both endpoints of the resulting maximal flag. The signed sum
$$[P]=\sum_{\sigma\in S_{n-1}}\operatorname{sgn}(\sigma)[\text{edge-merge flag for }\sigma]$$
is the fundamental cycle of the Boolean lattice on the path edges. Paths starting at a fixed endpoint $v_0$ give an integral basis: the flags growing a single block from $v_0$ by one vertex at each step give the identity coefficient matrix on these cycles, and the rank equals $|\mu(\Pi_n)|=(n-1)!$. Consequently the coefficients of any path cycle in a rooted chart are read off from the flags growing the block at the chart root. If the root lies in the middle of the path, each such growth order interleaves its reversed left arm and forward right arm. Its coefficient is the sign of the permutation of the path's edge list.

For a connected contracted graph $H$, inclusion of proper parts induces $\Delta(\mathcal L(H)^{\circ})\hookrightarrow\Delta(\Pi_n^{\circ})$. Both complexes have dimension $n-3$. Inclusion is injective on top chains, and there are no boundaries from degree $n-2$, so $\mathrm{Wh}(H)\hookrightarrow\mathrm{Wh}(K_n)$ is injective. Every block of every partition in $[P]$ is an interval of consecutive vertices of $P$. Therefore if every consecutive pair is an edge of $H$, then $P$ is a Hamiltonian path of $H$ and $[P]$ belongs to $\mathrm{Wh}(H)$ term by term. For the supported twin-free lower flats of $T_\ell$, the only missing pairs in $H$ are two same-color singleton blocks. We construct $c_\ell$ as a sum of **chains** in the complete-graph charts. Section 4.1 checks that its nonzero path terms use edges of $H$, giving a chain in the required submodule on each factor. The complete charts also suffice to check the links, by injectivity on each target homology factor.

---

## 3. Exact Nine-Orbit Flat Stabilization and the Universal $70$-Profile Cycle $c_\ell$

### 3.1 Twin-Vertex Lemma and Exact Nine-Orbit Classification

Write the vertex tripartition of $T_\ell = K_{\ell - 1, \ell - 1, 3}$ as
$$V(T_\ell) \;=\; \mathcal{A} \;\sqcup\; \mathcal{B} \;\sqcup\; \mathcal{C}, \qquad |\mathcal{A}| = \ell - 1, \quad |\mathcal{B}| = \ell - 1, \quad |\mathcal{C}| = 3.$$
Notice that any two vertices $u, v$ in the same color class ($\mathcal{A}$, $\mathcal{B}$, or $\mathcal{C}$) are **twins** in $T_\ell$: they have the exact same open neighborhood in $T_\ell$ and are nonadjacent.

**Lemma 3.1 (Twin-Vertex Vanishing Lemma).** *Let $a \in \mathcal{L}(M(T_\ell))$ be any flat containing a block $B \in a$ with two distinct vertices $u, v \in B$ of the same color class. Then $a$ lies in no $G_\ell$-invariant cohomology class of $E_0^\vee$, and indeed every $G_\ell$-invariant chain vanishes on every pair $(a, b)$ containing $a$ when $\ell$ is odd.*

*Proof.* The transposition $\tau = (u\; v) \in G_\ell$ fixes every vertex outside $\{u, v\}$ and preserves every block of $a$, hence fixes the flat $a$, every upper flat $b \ge a$, the cut $Q_b$, and the interval lattice $[a, b]$ identically. For any connected block $B \in a$, the boundary map sending an oriented edge $(x \to y)$ to $[y] - [x]$ identifies the graphic matroid edge lattice $\overline L_B \subset\overline L_a$ canonically with the zero-sum vertex lattice $\widetilde{H}_0(B; \mathbb{Z}) = \{\sum_{x \in B} n_x [x] \in \mathbb{Z}^B : \sum_{x \in B} n_x = 0\}$. Because $\tau$ transposes $[u] \leftrightarrow [v]$ and fixes all remaining vertices of $B$, it acts on $\mathbb{Z}^B$ with determinant $-1$ and on the coordinate-sum quotient $\mathbb{Z}^B / \widetilde{H}_0(B; \mathbb{Z}) \cong \mathbb{Z}$ as $+1$, hence acts on $\overline L_B$ — and therefore on $\det(\overline{L}_a)$ — with determinant $-1$, while acting trivially on $\mathrm{Wh}(a, b)$ and $Q_b$. Thus $\tau^*$ acts as the scalar $-1$ on the entire $(a, b)$-summand of $E_0^\vee$, forcing every $G_\ell$-invariant chain to vanish identically on $(a, b)$ when $\ell$ is odd. (By contrast, a general element $g \in \mathrm{Stab}_{G_\ell}(a)$ that permutes distinct blocks of $a$ — such as exchanging two matching blocks — acts non-scalarly via the multi-dimensional $\mathrm{Lie} \otimes \mathrm{sgn}$ representation on $\mathrm{Wh}(a, b)$, which is why the twin-free flat orbits require a separate analysis.) $\square$

**Proposition 3.2 (Exact Nine-Orbit Stabilization for All Odd $\ell \ge 7$).** *Every twin-free connected block $B$ of $T_\ell$ has at most one vertex of each color class $\mathcal{A}, \mathcal{B}, \mathcal{C}$ and therefore belongs to one of **seven** block types:*
$$T = (1,1,1), \quad D = (1,0,1), \quad E = (0,1,1), \quad C = (0,0,1), \quad M = (1,1,0), \quad A = (1,0,0), \quad B = (0,1,0),$$
*where $(n_A, n_B, n_C)$ records the vertex counts in $(\mathcal{A}, \mathcal{B}, \mathcal{C})$. Letting $(t, d, e, c, a, b, m)$ denote the block multiplicities in a twin-free rank-$\ell$ flat $F$, the vertex-count and rank equations*
$$t + d + e + c = 3, \qquad t + d + a + m = \ell - 1, \qquad t + e + b + m = \ell - 1, \qquad 2t + d + e + m = \ell$$
*reduce equivalently to*
$$t + d + e + c = 3, \qquad a = 2 - c - d, \qquad b = 2 - c - e, \qquad m = \ell - 3 + c - t.$$
*Up to $A \leftrightarrow B$ color symmetry ($d \ge e$) with $a, b, m \ge 0$, there are **exactly $8$** solutions at $\ell = 5$ and **exactly $9$** solutions for every odd integer $\ell \ge 7$:*

| Orbit # | Special multiset | $(t, d, e, c)$ | $(a, b)$ | Matching count $m(\ell)$ | Present at $\ell = 5$? | Supported by $c_\ell$? |
|---:|---|---|---|---:|:---:|:---:|
| $1$ | `CCT` | $(1, 0, 0, 2)$ | $(0, 0)$ | $\ell - 2$ | Yes ($m=3$) | Yes |
| $2$ | `CDE` | $(0, 1, 1, 1)$ | $(0, 0)$ | $\ell - 2$ | Yes ($m=3$) | Yes |
| $3$ | `BCDT` | $(1, 1, 0, 1)$ | $(0, 1)$ | $\ell - 3$ | Yes ($m=2$) | Yes |
| $4$ | `BDDE` | $(0, 2, 1, 0)$ | $(0, 1)$ | $\ell - 3$ | Yes ($m=2$) | Yes |
| $5$ | `ABCTT` | $(2, 0, 0, 1)$ | $(1, 1)$ | $\ell - 4$ | Yes ($m=1$) | Yes |
| $6$ | `BBDDT` | $(1, 2, 0, 0)$ | $(0, 2)$ | $\ell - 4$ | Yes ($m=1$) | Yes |
| $7$ | `ABDET` | $(1, 1, 1, 0)$ | $(1, 1)$ | $\ell - 4$ | Yes ($m=1$) | Yes |
| $8$ | `ABBDTT` | $(2, 1, 0, 0)$ | $(1, 2)$ | $\ell - 5$ | Yes ($m=0$) | Yes |
| $9$ | `AABBTTT` | $(3, 0, 0, 0)$ | $(2, 2)$ | $\ell - 6$ | No ($m=-1$) | **Zero** |

*Proof.* Adding the two color-count equations and subtracting the rank equation yields $(2t + d + e + 2m + a + b) - (2t + d + e + m) = 2\ell - 2 - \ell$, so $a + b + m = \ell - 2$. Substituting $m = \ell - 2t - d - e$ gives $a + b = 2t + d + e - 2$. Individually, $a = (\ell - 1) - t - d - m = t + e - 1 = 2 - c - d$ and $b = t + d - 1 = 2 - c - e$ (using $t + d + e + c = 3$), and $m = \ell - 2t - d - e = \ell - 3 + c - t$. Non-negativity of $(t, d, e, c, a, b)$ with $t + d + e + c = 3$, $d \ge e$, $c + d \le 2$, and $c + e \le 2$ leaves precisely the nine tuples $(t, d, e, c)$ listed above (note $c = 3$ is forbidden since $c + d \le 2$, and $(0, 3, 0, 0)$ is forbidden since $c + d \le 2$). The ninth tuple $(3, 0, 0, 0)$ has $m = \ell - 6 \ge 0$ iff $\ell \ge 7$. $\square$

### 3.2 Matching-Run Compression and the Explicit $70$-Profile Integral Formula $c_\ell$

In every surviving flat orbit, the $m = m(\ell)$ ordinary matching blocks $M_1, \dots, M_m$ are mutually interchangeable under $S_m \le G_\ell$, and swapping two matching blocks $M_i \leftrightarrow M_j$ transposes two edges in $\overline L_a$, contributing a sign $-1$ to $\det(\overline{L}_a)$! In the Hamiltonian-path basis on an upper block $U_r$ (whose root is fixed by the canonical chart described in §4.4), any sequence of consecutive $M$-blocks between two special blocks forms a **matching run** of length $r_j \ge 0$; relabeling the ordinary matching blocks in a rooted path keeps the edge-list orientation and multiplies the determinant tensor by the sign of the relabeling. After factoring out this sign, the coefficients of the witness depend on:
1. Its **stripped special profile** (the sequence of non-$M$ special block types on $U_1$ and $U_2$, separated by run slots, after canonicalizing factor order and color-swap order with the inversion sign for repeated $D$ / $E$ blocks), and
2. The **tuple of matching-run lengths** $(r_1, \dots, r_s)$ between the special blocks!

Computing normalized kernel vectors at $\ell = 5, 7, 11$ revealed that **a single finite formula independent of $\ell$** defines a dual link cycle for **every odd integer $\ell \ge 5$**:
- **Zero support on Orbit #9 (`AABBTTT`):** $c_\ell \equiv 0$ on every pair $(a, b)$ whose lower flat has $3$ triples ($t = 3$).
- **68 capped-at-$2$ parity-weighted tables:** On $68$ stripped special profiles (across Orbits #1–#8), the coefficient of a path pair with run lengths $\mathbf{r} = (r_1, \dots, r_s)$ is given by
  $$c_\ell(\text{profile}, \mathbf{r}) \;=\; (-1)^{\boldsymbol{\varepsilon} \cdot \mathbf{r}} \, T_{\text{profile}}\bigl(\min(r_1, 2), \dots, \min(r_s, 2)\bigr),$$
  where $\boldsymbol{\varepsilon} \in \{0, 1\}^s$ is a fixed parity-weight vector and $T_{\text{profile}}$ has entries strictly in $\{-2, -1, 0, +1, +2\}$ ($292$ nonzero table entries in total across all $68$ profiles).
- **Two one-line linear rules:** On the two remaining profiles (both in Orbit #1, `CCT`, where one upper block contains two singleton $C$'s, creating a non-edge between them!), the exact integer coefficients are:
  1. On `CC | T` with canonical run lengths $(0, a, b \;;\; 0, k)$ (where $a$ is the run separating the two $C$'s in the first factor, $b$ is the trailing run in the first factor, and $k$ is the run in the $T$-factor):
     $$c_\ell(CC \mid T;\; a, b; k) \;=\; \begin{cases} 0 & \text{if } a < 2, \\ (-1)^{b + 1} a & \text{if } a \ge 2; \end{cases}$$
  2. On `TCC | _` with canonical run lengths $(0, u, v, w \;;\; 1)$ (where the first upper block contains $T, C, C$ with $u$ matchings preceding the first $C$, $v$ separating the two $C$'s, and $w$ trailing the second $C$, while the second upper block is a singleton matching $M$):
     $$c_\ell(TCC \mid \_;\; u, v, w) \;=\; \begin{cases} 0 & \text{if } v = 0 \text{ or } w \neq 0, \\ (-1)^{u + 1}(u + 2) & \text{if } v \ge 1 \text{ and } w = 0. \end{cases}$$

The complete $70$-profile table (all $292$ nonzero capped entries, parity vectors, and both linear rules) is stored verbatim inside the supplementary verification bundle (`supplement.zip`).

---

## 4. Symbolic All-Prime Proof of Deletion, Stabilizer Invariance, and Both Link Kernels

We now prove that for **every odd integer $\ell \ge 5$**, the universal $70$-profile witness $c_\ell$ is supported on valid paths, is invariant, and lies in both endpoint kernels after reduction modulo $\ell$ (with deletion holding identically over $\mathbb{Z}$, and stabilizer, bottom-link, and top-link residuals evaluating symbolically to exact integer multiples $K \cdot \ell_{\mathrm{sym}}$ on every chamber!).

### 4.1 Missing-Edge Deletion Vanishing (Exact Over $\mathbb{Z}$)

In any contracted factor $T_\ell[U]/a$ of a twin-free rank-$\ell$ flat $a$, every block of type $T, D, E, M$ contains vertices of at least two colors and is therefore adjacent in $T_\ell$ to **every** other block of $a$! The **only** possible non-edges in $T_\ell[U]/a$ join two equal-color singleton blocks: $\{C, C\}$, $\{A, A\}$, or $\{B, B\}$. A path uses a missing edge exactly when the two same-color singletons are consecutive, with intervening matching run of length $0$. Checking all $70$ supported profiles of $c_\ell$:
- No supported profile has two adjacent $A$'s or two adjacent $B$'s with nonzero coefficient;
- The only supported profiles containing two singleton $C$'s in the same upper factor are the two linear profiles `CC | T` (which vanishes for $a < 2$, hence in particular for $a = 0$!) and `TCC | _` (which vanishes for $v = 0$!).
- The finite cap and parity check uses $33$ chambers in the defining charts. Every coefficient with a forbidden adjacency vanishes over $\mathbb Z$. Membership in the smaller top homology then follows term by term from §2.2.

### 4.2 Finite Comparison Compression for Arbitrary Matching Counts

A key obstacle to proving equivariance and link identities uniformly for all $\ell \ge 5$ is that canonical chart selection compares the sorted block-type lists of two (or three) upper factors, which depend on the ordinary matching counts in each factor.

**Proposition 4.1 (Finite Comparison-Case Reduction).** *In any twin-free factor of $T_\ell$, the sorted type list has the form $(\text{bounded special prefix},\; M^r,\; \text{bounded } T\text{-suffix})$. Consequently:*
1. *For **stabilizer** and **bottom-link** targets with ordinary marks (two upper factors with sorted matching counts $a \le a + g$), every lexicographic list comparison used in canonicalization and every singleton-chart boundary depends solely on keeping $a \in \{0, 1, 2\}$ exact, the parities of $a$ and $g$, and whether $g \in \{0, 1\}$ or $g \ge 2$ (reducing $a > 2$ to $\{3, 4\}$ by parity, keeping $g = 2$ exact when $a = 0$ and reducing $g > 2$ to $\{3, 4\}$ by parity in that case, and otherwise reducing $g \ge 2$ to $\{2, 3\}$ by parity, with both representatives in $\{0, \dots, 7\}$).*
2. *For **top-link** targets (three upper factors with sorted matching counts $a \le a + g \le a + g + d$), every comparison among individual factors and pairwise unions (whose matching counts are $2a + g$, $2a + g + d$, $2a + 2g + d$) depends solely on $\{0, 1\}$ and parities for $(a, g, d)$ together with the sign of $(a + (a + g)) - (a + g + d) = a - d$, realized faithfully with representatives for $a, d \in \{0, \dots, 5\}$.*
3. *Within each resulting comparison case and run-parity chamber, materializing ordinary matching blocks in consecutive color intervals fixes all permutation signs among distinguished blocks, quotient-cut signs, and bottom tensor-index locations inside the marked block; moving matching intervals changes exterior/matching signs strictly by products of interval lengths modulo $2$, which are constant on each parity chamber.*

This finite reduction is proved algebraically above and independently checked across $30{,}752$ concrete matching-count tuples in our verifier.

### 4.3 Multi-Run Inverse Rerooting and Exact Symbolic Polynomial Accumulation

Consider any target coordinate — whether a stabilizer generator, a bottom-link target $(a', b)$, or a top-link target $(a, b')$. After choosing the root and assigning each labeled special block after the root to the left or right rerooting arm, each target matching run of length $r_j$ splits into $u_j$ matchings sent to the left arm and $r_j - u_j$ matchings sent to the right arm.

**Lemma 4.2 (Sign-Constant Interleaving and Joint-Cap Factorization).** *For any target run of length $r$, exchanging two consecutive matching vertices sent to opposite arms reverses both the path edge-order sign and the matching-block determinant sign, leaving the net sign unchanged. Hence all $\binom{r}{u}$ interleavings with $u$ left-arm matchings share the common weight $x^u y^{r - u}$ ($x, y \in \{-1, +1\}$). Moreover, for any capped-at-$2$ source run total $U = \sum_{j \in \mathcal{J}} u_j$ (after forced special insertions):*
1. *Expanding $[U \ge 2] = 1 - [U = 0] - [U = 1]$ and $[U \ge 1] = 1 - [U = 0]$ — where $[U = 0]$ forces $u_j = 0$ for all $j \in \mathcal{J}$, and $[U = 1]$ sums over choosing a single incident arm endpoint $j_0 \in \mathcal{J}$ with $u_{j_0} = 1$ and $u_j = 0$ for $j \neq j_0$ — decomposes every joint cap restriction into a finite integer linear combination of **unrestricted** independent binomial sums over the target runs $r_1, \dots, r_k$.*
2. *For the two linear rules, $u_j \binom{r_j}{u_j} = r_j \binom{r_j - 1}{u_j - 1}$ factors analogously after taking a single first moment on the differentiated arm.*
3. *Every resulting term is an integer multiple of a product of elementary factors*
   $$\binom{r_j}{d_j} b_j^{r_j - d_j}, \qquad b_j \in \{-2, -1, 0, +1, +2\},$$
   *(zero for $r_j < d_j$, and supported at $r_j = d_j$ when $b_j = 0$). Writing each unbounded target run beyond its local cutoff as $r_j = n_j + 2 s_j$ ($s_j \ge 0$, $n_j$ fixed by parity), expanding $\binom{n_j + 2s_j}{d_j} b_j^{n_j + 2s_j - d_j}$ expresses the entire accumulated target coordinate as an **exact finite integer linear combination** of the linearly independent basis functions*
   $$\prod_{j=1}^k \binom{s_j}{q_j} B_j^{s_j}, \qquad B_j \in \{1, 4\}.$$

**Corollary 4.3 (Symbolic Divisibility Criterion).** *A target coordinate vanishes modulo $\ell$ for **every odd prime $\ell \ge 5$** (indeed for every odd integer $\ell \ge 5$) whenever its exact accumulated basis expansion equals the exact integer expansion of $K \cdot \ell_{\mathrm{sym}}(\mathbf{s}) = K \cdot \bigl(\ell_0 + 2 \sum_{j} s_j\bigr)$ for some integer constant $K \in \mathbb{Z}$ — i.e., every base-$4$ term ($B_j = 4$) and every term of degree $\ge 2$ in $\mathbf{s}$ cancels identically over $\mathbb{Z}$, and the remaining affine linear function of $\mathbf{s}$ is $K \cdot \ell_{\mathrm{sym}}(\mathbf{s})$!*

### 4.4. Exhaustive endpoint verification and its coordinate formulas

**Lemma 4.4 (Integral vanishing for pure-matching factors and double-matching mergers).** The following statements hold for the signed integral representative of §3, before reduction modulo $\ell$.

1. Every source pair with an upper factor consisting of $k\ge2$ ordinary matching blocks has coefficient zero by definition. In particular at $k=2$, the factor $\mathrm{Wh}(\Pi_2)\otimes\det(\overline L_{M_1}\oplus\overline L_{M_2})$ is the sign representation of $S_2$, with zero invariants over $\mathbb Z$. Hence every coface with one of these source factors contributes zero.
2. Suppose a marked $K_{2,2}$ block splits into ordinary matchings $M_1,M_2$ inside a special-rooted source factor. Only paths with these blocks adjacent have a bottom link at their merge. For each such path $P_+=(\ldots,M_1,M_2,\ldots)$, its partner $P_-=(\ldots,M_2,M_1,\ldots)$ has the same bottom link, including the orientation. The signed coefficients of the two paths are opposite, so their total endpoint contribution is zero.

*Proof.* The definition on pure-matching factors is implemented by the singleton requirement in `source_chart`. For (2), transposing the two $A$ endpoints and separately the two $B$ endpoints exchanges the matching blocks. This fixes the source pair and all other blocks and acts on the determinant by $-1$, since it exchanges two rank-one oriented lines preserving their individual orientations. It fixes $Q_b^\vee$. On path chains it sends $[P_+]$ to $+[P_-]$ because the ordered list of edge positions is preserved and the root is special. The exact alternating matching coefficient of §3.2 gives opposite coefficients, independently of the modular checks for the other stabilizer generators. The bottom link retains precisely the orders whose first merge uses the common edge $\{M_1,M_2\}$. The other edges become the same ordered path edges after contraction in both paths. Moving the common edge to the first position has sign $(-1)^j$ on each path if it was in zero-based edge position $j$. If the blocks are nonadjacent the atom occurs in neither path's first merges. The exterior map depends on the split, which is shared by the two paths, so cancellation holds over $\mathbb Z$ for each split. The verifier evaluates both insertions and tests the resulting kernels directly. Its $\Pi_4$ audit extracts the links of the two adjacent orders and a nonadjacent order from the signed flag chains.

A top **target** with a pure-matching factor of size $k\ge2$ also gives zero over $\mathbb Z$, even when a coface joins this factor to a special factor. To see this, work in the complete target charts and consider a fixed maximal flag in the factor. Its first pair merge is fixed by the transposition of the corresponding matching blocks, as are all subsequent partitions in the flag. The full sum over top cofaces is invariant under matching permutations by the exact alternating rule on source charts and naturality of the endpoint map. The transposition acts by $-1$ on the determinant line and fixes the two cut coordinates of $Q_{b'}^\vee$. The coefficient on the fixed flag is therefore its own negative and is zero over $\mathbb Z$. For $k=2$, use the empty open-interval flag and the same transposition. This justifies omitting these target charts. A pure-matching bottom target factor disjoint from the marked block has a pure-matching source factor and is covered by (1). A marked ordinary $M$ in a pure-matching target factor is treated as a labeled vertex and its split is included.

**Conventions used in the verifier.** In each connected block the basis variables are $[v]-[r]$ with $r$ the least vertex in the chosen labeling. Order the variables by $v$ to orient the determinant. In a chart with distinguished vertex $c_0$, a basis of $Q_b^\vee$ or $Q_{b'}^\vee$ consists of the coordinate sums of the upper blocks disjoint from $c_0$. Upper factors are first put in their canonical order by block-type multisets, allowing exchange of $A,B$, and the representative is labeled by ascending allocation within each color. The actual path factor order is by upper-block label (the sum of vertex bit labels). The root in each factor is a special block minimizing movement by the equal-special, equal-factor, and color-exchange generators, with ties broken by the block label. Singleton matching factors use their unique chart. Transport back from the representative carries the determinant and cut signs. For each supported profile assign the ordinary matching labels in ascending chart order and then sum their permutations with the determinant sign. Repeated special labels are kept distinct. These conventions are implemented by `source_chart` and the witness profile rules.

- **Bottom.** For a marked block and a split into two connected parts, `exterior_rows` expands each basis difference as the difference of its two vertex coordinates in the target rooted basis, then wedges the $\ell$ columns with the exterior signs. The resulting coordinate is indexed by the sole omitted target variable. The cut factor stays fixed. Inverting the bottom-link map inserts the two split blocks consecutively in the marked position of the path, in both orders. Moving the split edge to the first position gives the number of preceding edges in the whole ordered edge list. This is the prefix vertex count in the changing path, plus the edge count of the preceding factor if present. Reordering factors uses the product of their residual edge counts. These are the base signs of `bottom_paths`. The alternating matching labels supply a further inversion sign: each added label crosses the preceding ordinary matchings in the path and in the sorted chart, and two added labels also carry their relative inversion. The relative inversion term is exactly the phase distinguishing the two $M+M$ insertions. The two expansion calls may share unsigned data, since the added matchings occupy the same run. Both signed terms enter the kernel.
- **Top.** The `tensor` entry for a proposed union is the expression of the source cut in target cuts, with coefficient $1$ on each target upper block lying in that positive source block. This is exactly $\pi_{b',b}^\vee$. A path can have the given last merge only if the two target upper factors in the joined path are consecutive subpaths. Accordingly the inverse sum concatenates them in both orders. Moving their joining edge to the last position crosses the edges of the second arm and any following factor. Reordering the residual factors contributes the product of the edge counts of each inverted pair. The remaining sign first puts the ordinary matching labels of the joined factor back into sorted order and then applies the rerooting sign of §2.2. The bar endpoint factor $(-1)^{\ell-1}$ is $+1$ in the odd-weight calculation.
- **In both maps.** The target arm routine inverts the rooted path coefficients by the growing-root flag test of §2.2. It lists each assignment of labeled special blocks to the two arms and records the mixed inversions with matching runs. The path parser reads out the source profile, multiplies the representative transport and repeated $D,E$ label signs, and supplies the matching-run caps and parity powers to the joint-binomial expansion. Thus the polynomial for a target coordinate is the full sum of the dual endpoint contributions. It is sufficient to test those coefficients in the complete charts by the top homology injection of §2.2.

The bottom catalog starts with every rank-$\ell$ twin-free flat orbit and every connected upper distribution, then merges each connected pair of lower blocks within an upper block. It retains the minimum matching count for each marked type; in particular $A+B\to M$ produces a marked matching and $M+M\to 2M$ consumes two ordinary matchings. For each unmarked target the verifier tries every nonsingleton block as the mark and accumulates all twin-free splits at that mark. This checks exterior coordinates supported on the mark, since the wedge outside it is the full exterior product of the unchanged factors. For example, on the ninth-orbit target `ABMTTT`, marking its $M$ contributes only zero weights from `AABBTTT`, whereas marking an existing $T$ allows $A+E$, $B+D$, and $C+M$ and collects all those cofaces. The top catalog uses all connected distributions among three upper factors and accumulates every connected pairwise union. A source inventory absent from the witness has zero terms, and the pure-matching cases are covered above. Thus these catalogs cover the endpoint maps.

For each nonzero inventory the representative counts preserve the capped classes, parities, and all order comparisons in §4.2. For a double-matching mark the count of the affected factor shifts by $+2$ under splitting. For counts $a,a+g$ one retains $g=0,1,2$ and reduces larger gaps to $3,4$ by parity; $a$ is retained at $0,1$ and reduced to $2,3$ otherwise. This preserves all comparisons with the shifted count and stays within the same finite count range. These frames give identically zero integer kernels prior to any chamber specialization. On all other frames, the specialization of §4.3 tests equality to $K\ell_{\rm sym}$.

The stabilizer calculation checks matching exchanges by the signed relabeling convention. Its other generators permute equal specials or upper factors, or exchange $A$ with $B$. The six root-moving cases have profiles `C | DE`, `C | ABTT`, `CC | T`, `TAB | DE`, `AAEE | T`, and `ADBE | T`. Their signed two-arm formulas are verified by the same capped binomial expansion. The exceptional $+\ell$ term is from `C | DE`, and the two $-\ell$ terms are from the two triple orders in `C | ABTT`. Reduction therefore gives an invariant chain. The endpoint checks now show that this chain lies in the dual kernel of §2.1.

| Verification domain | Templates or schemas | Frames | Rooted words | Polynomial chambers | Nonzero integer chambers or kernels | Failures |
|---|---:|---:|---:|---:|---:|---:|
| Missing-edge support | 70 profiles | — | — | 33 | 0 | 0 |
| Stabilizer invariance | 156 root-fixed, 6 root-moving | — | — | 73,573 root-fixed | 3 root-moving defects | 0 |
| Bottom link, ordinary marks | 594 bottom templates in the full catalog | 1,842 | 8,526 | 24,086 | 2 with $K=1$ | 0 |
| Bottom link, marked $2M$ | included in the 594 | 692 | 9,112 | zero kernels before specialization | 0 | 0 |
| Top link | 193 | 3,018 | 6,954 | 39,528 | 90 with $K\in\{-1,1,2\}$ | 0 |

---

## 5. The divided-power Koszul cocycle and its pairing

We use $\bar\kappa_\ell$ for the mod-$\ell$ quotient class of §1. The unsigned flag sum in the verifier includes the orientation of each path flag. The normalized bar representative has the additional constant factor $(-1)^{\binom{\ell}{2}}$.

### 5.1. The Koszul comparison and terminal map

Use the integral augmented divided-power Koszul complex
$$
0\longrightarrow\mathrm{TS}^{\ell}(\overline L)
 \xrightarrow{d_\ell}\mathrm{TS}^{\ell-1}(\overline L)\otimes\overline L
 \longrightarrow\cdots\longrightarrow
 \overline L\otimes\bigwedge^{\ell-1}\overline L
 \xrightarrow{d_1}\bigwedge^\ell\overline L\longrightarrow0 .
$$
Here $\mathrm{TS}^k=\Gamma^k$ is the symmetric-invariants functor on free modules, with divided-power basis $y^{[\mu]}=m_\mu$, the orbit sums of distinct words. Write $K_{k-1}=\mathrm{TS}^k(\overline L)\otimes\bigwedge^{\ell-k}\overline L$ for $0\le k\le\ell$, with the augmentation object in degree $-1$. The differential from symmetric degree $k$ to degree $k-1$ is
$$d(y^{[\mu]}\otimes\omega)=\sum_{i:\mu_i>0}y^{[\mu-\epsilon_i]}\otimes(y_i\wedge\omega).$$
In each total vertex multidegree $\nu$, the strand is the exterior space on the support of $\nu$, with differential given by left wedge by the sum of its basis vectors. Contracting by the dual of any supported basis vector gives an integral splitting. In particular the resolution is objectwise split exact under base change. Its underlying extension of length $\ell-1$ represents $\eta$ in the respective diagram category. The natural symmetrization
$$\mathrm{sym}_k(y^\mu)=\Bigl(\prod_i\mu_i!\Bigr)y^{[\mu]}$$
identifies ordinary symmetric powers with divided powers modulo $\ell$ in degrees $k<\ell$ and on the non-pure multidegrees of degree $\ell$. At degree $\ell$ it sends $y_w^\ell$ to $\ell!y_w^{[\ell]}$, zero modulo $\ell$.

**Proposition 5.1 (Bar-to-Koszul comparison via local contracting homotopies).** Use the reduced complex and any family of objectwise contractions $h_F$ satisfying $dh_F+h_Fd=1$ and $h_F^2=0$, including on the augmentation. On a generator with coefficient $a\in A_{F_0}$ of the normalized projective bar resolution, set
$$
f_q(a\otimes e_{(F_0<\cdots<F_q)})
 =(-1)^{\binom{q+1}{2}}
 h_{F_q}\iota_{F_{q-1},F_q}h_{F_{q-1}}\cdots\iota_{F_0,F_1}h_{F_0}(a).
$$
On Koszul tensors each $\iota$ is the map induced by the flat inclusion. The displayed value lies in $K_q(F_q)$ and extends along the representable summand by the structure maps of $K_q$. These maps lift $\mathrm{id}_A$.

*Proof.* Write $H_q$ for the unsigned product. Extend $d$ by zero below the augmentation. Then $dH_q$ is the sum of omitted-contraction terms with sign $(-1)^{q-i}$ at the $i$th flat. This follows by commuting $d$ past each structure map and using $dh=1-hd$. At the first flat the omission acts by $\bigwedge^\ell\iota_{F_0,F_1}$ on the initial wedge. At an interior flat the two inclusions compose, and at the last flat the lower-degree lift is transported to $F_q$. These are exactly the three faces in the bar differential. Since $\binom{q+1}{2}-\binom q2=q$, the chosen prefactors change the omission sign to $(-1)^i$ relative to $f_{q-1}$. At $q=0$, $dh_{F_0}=\mathrm{id}$ on the augmentation. This gives the chain-map identity, also above the final Koszul term by the same expansion. The extension class is computed with the bar augmentation and these face signs.

By comparison of extensions with a projective resolution, $f_{\ell-1}$ represents $\eta(\overline L_{\mathbb F_\ell})$. Composing with the reduced quotient map of [7, Theorem 1.2(3)] gives the bar $(\ell-1)$-cocycle for $\bar\kappa_\ell$ in $\mathrm{Ext}^{\ell-1}_{\mathrm{Mod}_{\mathbb F_\ell}^{\mathcal L_+}}(\bigwedge^\ell\overline L_{\mathbb F_\ell},Q_{\mathbb F_\ell})$:
$$
\phi(F_0<\cdots<F_{\ell-1})
 =(-1)^{\binom{\ell}{2}}\gamma_{F_{\ell-1},\mathbb F_\ell}
 h_{F_{\ell-1}}\iota_{F_{\ell-2},F_{\ell-1}}h_{F_{\ell-2}}
 \cdots\iota_{F_0,F_1}h_{F_0}.
$$
All $\ell$ contractions occur, and the last changes exterior degree $1$ to $0$. The integral class $\gamma\circ\eta(\overline L_{\mathbb Z_\ell})$ belongs to $\mathrm{Ext}^{\ell-1}_{\mathrm{Mod}_{\mathbb Z_\ell}^{\mathcal L_+}}(\bigwedge^\ell\overline L_{\mathbb Z_\ell},Q_{\mathbb Z_\ell})$. The formula is its reduction: both the bar resolution and the Koszul extension are split exact objectwise over $\mathbb Z_\ell$, and the diagram cochain reduction commutes with the maps. A nonzero reduction implies the integral quotient class is nonzero, hence the first truncation obstruction is nonzero by [7, Theorem 1.2(3)].

**Proposition 5.2 (Exact terminal quotient evaluation and homotopy verification).** Fix an ambient vertex $c_0\in\mathcal C$ and use $e_v=[v]-[c_0]$ for $v\ne c_0$. Let $D:\mathrm{TS}^\ell(\Lambda)\to\Lambda$ retain the pure diagonal tensors in this basis, sending $e_v^{[\ell]}$ to $e_v$ and the other orbit sums to zero. The restriction modulo $\ell$ of $D$ to any flat lattice agrees with the dual Frobenius followed by inclusion, so $\pi_{Q_F} D$ is divisible by $\ell$ on $\mathrm{TS}^\ell(\overline L_F)$. This defines the natural map $\gamma_F=\pi_{Q_F}D/\ell$ in the quotient diagram as in [3, (7.5), (7.7)] and [7, §3].

For $b=\{\{c_0\},U_1\}$ choose the generator $[U_1]$ of $Q_b$ such that $\pi_{Q_b}(\sum_{v\in U_1}n_v e_v)=(\sum_{v\in U_1}n_v)[U_1]$. Use the rooted basis $y_v=e_v-e_r$ of $\overline L_b$ for $v\in U_1\setminus\{r\}$. For a non-pure multi-index $\nu$ of weight $\ell$, the common diagonal coordinate of the factors $y_v$ is only at $r$, with product $(-1)^\ell=-1$. The symmetrization counts $\ell!$ words with multiplicity, giving
$$D(\mathrm{sym}_\ell(y^\nu))=-\ell!e_r,\qquad
 \gamma_b(\mathrm{sym}_\ell(y^\nu))=-(\ell-1)![U_1]\equiv[U_1]\pmod\ell.$$
For a pure divided power, $D(y_w^{[\ell]})=e_w-e_r$, whose quotient is zero. Thus $\gamma_b(y_w^{[\ell]})=0$ integrally. The reduction in the symmetrized chart has scalar $1$ on non-pure terms, and the pure strand contributes zero in divided powers.

For each block multidegree $\mathbf d$ of total weight $\ell$, choose one positive-degree block $B$. Give priority to the block containing a preferred non-ambient $C$-vertex, then the block of the other non-ambient $C$-vertex, whenever these blocks have positive degree. Otherwise choose any active block by a fixed ordering. In critical degree choose the indicated $C$-vertex as root $r$ when available, and an arbitrary vertex in the fallback case. Extend a contraction on the selected block by the graded tensor rule across the other block factors, with the sign of the preceding exterior degrees. The subcritical choice is the canonical Euler contraction $d_B^{-1}\iota_{E_B}$ in the symmetrized coordinates. Here $\iota_{E_B}$ removes an exterior variable and multiplies the symmetric term by that variable with the usual exterior sign. Equivalently, on the divided-power multidegree strand its coefficient for removing $y_i$ is $\nu_i/d_B$ when $i$ is present in the wedge. This construction is basis-independent in subcritical degree.

At $d_B=\ell$, use the following contractions on total vertex multidegree $\nu$ and extend by antisymmetry from $y_i\wedge\omega$ with $y_i$ absent from $\omega$.

- For a mixed color multidegree let $d_c=\sum_{\mathrm{col}(i)=c}\nu_i$ for the elected color $c$. Use
  $$h_F(y^{[\mu]}\otimes(y_i\wedge\omega))
    =\frac{\mathbf1_{\mathrm{col}(i)=c}}{d_c}(\mu_i+1)y^{[\mu+\epsilon_i]}\otimes\omega.$$
  Applying this to $\mathrm{sym}_k(y^\mu)\otimes(y_i\wedge\omega)$ gives $\mathbf1_{\mathrm{col}(i)=c}\mathrm{sym}_{k+1}(y^{\mu+\epsilon_i})\otimes\omega/d_c$. Rule one elects $C$ if present and otherwise the smaller positive color degree. Rule two elects the larger positive $A,B$ degree if available and distinct, elects the sole present $A$ or $B$ when only one is present, and elects $C$ when the two positive degrees tie. In the mixed case a tie with $C$ absent is impossible since $\ell$ is odd.
- In a monochromatic non-pure strand with support size $s$, use coefficient $(\mu_i+1)/(s\nu_i)$ with the same monomial update. The color populations give $2\le s\le\ell-1$. All factors of the denominator are units.
- In the pure strand $\nu=\ell\epsilon_w$ use $y_w^{[\ell-1]}\otimes y_w\mapsto y_w^{[\ell]}$ and zero on exterior degree zero.

*Homotopy proof.* In the divided-power basis at fixed $\nu$, $d$ wedges with $\sum_{i\in\mathrm{supp}(\nu)}y_i$ and $h$ contracts by a covector $\alpha$. Its supported coordinates in the subcritical, mixed, monochromatic, and pure cases are respectively $\nu_i/d_B$, $\mathbf1_{\mathrm{col}(i)=c}\nu_i/d_c$, $1/s$, and $1$. They sum to one. The wedge–contraction identity therefore gives $dh+hd=1$, and contraction twice gives $h^2=0$. Differentials on other blocks anticommute with the extended $h$ by the graded tensor sign. This proves both identities in every Koszul degree, including the augmentation and the pure degree-$\ell$ divided power.

The implementation uses the same formulas. In `FlagSum.contract`, only the initial exterior variables in the selected block enter the Euler covector, each with weight $1/d_B$, and the removed variables become ordinary symmetric factors. The degree of the block along these paths counts all initial variables in it, including those already contracted. `FlagSum.endpoint` contracts the remaining exterior variable with `terminal`. For mixed terms it accumulates the elected color's reciprocal degree and the quotient scalar $-(\ell-1)!$. For monochromatic terms it uses the support size and exponent of the exterior variable and gives pure terms zero. The exact homotopy audit enumerates every weight-five divided-power strand on five variables over $\mathbb F_5$ for both color elections. It applies $dh+hd$ and $h^2$ to each basis state, including exterior degree zero.

In the penultimate root change the non-preferred root $r_{\rm old}$ already lies in the weight-$\ell$ block at $F_{\ell-2}$. The final edge adjoins the preferred singleton $r_{\rm new}$. The operation
$$
\gamma_{b,\mathbb F_\ell}h_b^{(r_{\rm new})}
\,\iota_{F_{\ell-2},b}\,h_{F_{\ell-2}}^{(r_{\rm old})}
$$
first contracts exterior degree $2$ to $1$ in the old chart. It then substitutes $y_v^{\rm old}=y_v^{\rm new}-y_{r_{\rm old}}^{\rm new}$ in the symmetric factors and the exterior factor before the terminal contraction. In `FlagSum.root_change` the old critical terms have only $A,B$ variables and both colors occur because of the triple. In the new chart, a monochromatic term from this transport can only be a pure power of the old root, so its quotient value is zero. This allows the mixed part of the computation to use color degrees with a representative variable of each old color. `FlagSum.evaluate` simulates the path-flag sum with all $\ell$ contractions, omitting the flag-independent sign $(-1)^{\binom{\ell}{2}}$.

The class is $G_\ell$-invariant by its identification in [7, Theorem 1.2(3)] with the Bockstein–Koszul class under the connecting isomorphism for the covariant lattice sequence. Average the cochain over $G_\ell$ using Lemma 2.1. This averages the three ambient roots and both preferences. On the surviving singleton-root charts, the chosen rule is equivariant under the stabilizer of the ordered $C$-vertices. The two election rules respect $A,B$ exchange, and the chart is carried to the corresponding transported chart. Thus it suffices to compute for one fixed ambient root and average over its two preferences, with the orientation and orbit weights of §5.3.

### 5.2 Block-Degree Filter and Vanishing of All Non-`C | CT` Orbits

**Lemma 5.3 (Block-degree filter and orbit pruning).** *For the unsigned flag evaluation of §5.1:*
1. *Every pair $(a, b)$ whose upper block containing the ambient root $c_0$ is not the singleton $\{c_0\}$ evaluates to $0$:* if that upper block carries positive degree, the terminal tensor either has mixed block degree, in which case its diagonal is zero by disjoint coordinate support, or is supported entirely on the root block, in which case its quotient is zero; if it carries degree $0$ and has $\ge 2$ lower blocks, some step in the flag merges two degree-$0$ blocks inside it, so the two consecutive contractions coincide on the transported active variables and compose to zero.
2. *Consequently, only the **four** singleton-$C$ rooted pair orbits supported by $c_\ell$ can contribute:* `C | DE`, `C | CT`, `C | AET` / `C | ATE`, and `C | ATBT`.
3. *On `C | AET`, `C | ATE`, and `C | ATBT`, the initial vertex of every canonical path is a singleton $A$-block ($0$ vertices in $\mathcal{C}$); the edge incident to that singleton, whenever it is used, either leaves the active $C$-block untouched or adjoins a degree-$0$ block without changing the root choice, forcing a repeated restricted section ($h^2 = 0$) on every flag!*
4. *On `C | DE` (canonical word $D M^a E M^b$ with $a + b = m := \ell - 2$), the unsigned flag sum is $(-1)^{a+1} R_D$ when $D$ is preferred and $\binom{m}{a} L_E + \binom{m}{a+1} R_E$ when $E$ is preferred, where $R_D, L_E, R_E \in \mathbb{F}_\ell$ are color-terminal constants independent of $a$. On `C | DE`, our witness has $c_\ell(a, b) = (-1)^b (1 + [a = 0] + [b = 1])$ for $b > 0$ and $0$ for $b = 0$. By the alternating binomial theorem, its three contractions against $(-1)^{a+1}$, $\binom{m}{a}$, and $\binom{m}{a+1}$ equal $m + 2 = \ell$, $-(m + 2) = -\ell$, and $-(m + 2) = -\ell$, all vanishing identically in $\mathbb{F}_\ell$!*


To verify the three $\mathsf{DE}$ path terms in part 4, use the canonical exterior ordering $X,Y,Q_1,\ldots,Q_m$, where $X$ belongs to $D$, $Y$ belongs to $E$, and the $Q_j$ are the oriented matching variables in increasing label order. Every contributing nonterminal merge grows the chosen interval by one variable. The successive Euler rows are its nested indicator rows with denominators $1,\ldots,\ell-1$. Subtracting earlier indicators before taking their exterior product leaves the individual covectors in attachment order. The inverse denominator product is $-1$ by Wilson. When $D$ is preferred the unique order grows from the left endpoint. For $b>0$, the attachment order moves $Y$ past the first $a$ matchings and leaves a matching variable in exterior degree one, giving $(-1)^{a+1}R_D$. The $b=0$ chart has weight zero. When $E$ is preferred, the left edges written in path order attach $X,Q_1,\ldots,Q_a$, and the right edges attach $Q_{a+1},\ldots,Q_m$. In an actual flag their two outward growth orders can interleave. The edge permutation sign cancels that interleaving sign in the exterior determinant. The reference attachment order starts with $Y$ before $X,Q_1,\ldots,Q_m$, so its sign cancels the Wilson factor. If $D$ attaches last, the terminal exterior variable is $X$ and there are $\binom{m}{a}$ orders. Otherwise the terminal exterior variable is a matching. If $t$ right edges have been used when $D$ joins, there are $\binom{a+t}{a}$ orders and $0\le t<b$. Summation gives $\binom{m}{a+1}$. The remaining symmetric factors in each case depend only on the terminal variable type and the preferred root. This gives the three constants used in part 4.

### 5.3 Unsigned harmonic–binomial evaluation of `C | CT` ($\equiv 3 \pmod \ell$)

It remains only to evaluate the sole surviving orbit `C | CT` ($m := \ell - 2$, canonical words $C M^a T M^b$ with $a + b = m$, initial exterior wedge $(X, M_1, \dots, M_m, Y)$ where $X = A - C_{\mathrm{triple}}$ and $Y = B - C_{\mathrm{triple}}$ are the two triple edge variables):

1. **If the triple $T$ is preferred.** Any merge outside the active triple block repeats its contraction. Otherwise the edge at the singleton $C$ adjoins it directly to the active block, leaving the restricted contraction and root unchanged. This holds even if the block has already reached weight $\ell$, since the new variable has multidegree zero. The two consecutive contractions compose to zero in either case.
2. **If the singleton $C$ is preferred:**
   - *Subcase (i) — Singleton $C$ stays isolated until the final step:* The $T$-interval grows on both arms via $a$ left steps and $b$ right steps, contributing $\binom{m}{a} E$, where $E \in \mathbb{F}_\ell$ is the early root-change constant (independent of $a$).
   - *Subcase (ii) — Singleton $C$ absorbs $k$ matching variables ($1 \le k \le a$) before joining the $T$-interval:* The active section switches from $T$ to $C$ at the first edge from $C$ into a matching block. Before the switch, $T$ grows on both sides; after the switch, only the $C$-interval can grow until the join. If the join occurs before the final step, its block indicator is the sum of two previous indicators (linearly dependent covectors $\implies 0$!). Hence the join MUST be final, meaning all $b$ right-side matchings and $a - k$ left-side matchings were absorbed by $T$ before the switch, giving $\binom{m - k}{b}$ interleavings! After the switch, the $k$ edges of the $C$-interval are forced in order.
   - Computing the product of Euler denominators gives $(\ell - k)!\, k! \equiv (-1)^k k \pmod \ell$ (using $(\ell - 1)! \equiv -1 \pmod \ell$ and $\prod_{j=1}^{k-1}(\ell - j) \equiv (-1)^{k-1}(k-1)!$). Moving the join edge past the final $m - k$ positions contributes $(-1)^{m - k} = -(-1)^k$ (as $m = \ell - 2$ is odd), so $(-1)^{m - k} / ((\ell - k)!\,k!) \equiv -1/k \pmod \ell$, and contracting $(X^* + Y^*)$ together with the ordered matching covectors leaves $Y - X$, giving net contribution $-(Y - X)/k$ per interleaving.
   - **Terminal color evaluation of $Y-X$.** The symmetric product paired with exterior $Y$ is $XQ^m$, where in the terminal chart $X=A-C$, $Y=B-C$, and $Q=B-A$ denotes the color form of a matching difference. With $\ell=2h+1$, the signed allocation coefficient for $i$ choices of $A$ from the matching factors is $(-1)^i\binom{\ell-2}{i}\equiv i+1\pmod\ell$. For $0\le i\le 2h-1$ the choices from the exterior and the additional symmetric factor have the following contributions. The displayed terms already include the signs of the choices, and occur only on the elected ranges.

     | Exterior, symmetric colors | $(d_C,d_A,d_B)$ | Rule one indices | Rule two indices | Contribution per index |
     |---|---|---|---|---|
     | $B,A$ | $(0,i+1,2h-i)$ | $i\ge h$ | $i<h$ | $-1$ |
     | $B,C$ | $(1,i,2h-i)$ | none | $i<h$ | $1$ |
     | $C,A$ | $(1,i+1,2h-1-i)$ | all | $i=h-1$ | $-(i+1)$ |
     | $C,C$ | $(2,i,2h-1-i)$ | all | none | $(i+1)/2$ |

     Thus rule one gives $-h-\tfrac12 h(2h+1)$ and rule two gives $-h+h-h$. Both reduce to $1/2$ in $\mathbb F_\ell$. Color exchange interchanges $X,Y$ and changes $Q^m$ by $-1$ since $m$ is odd. The opposite exterior term therefore gives $-1/2$, and the difference is $1$.
3. **Closed-form path value and weighted pairing:** Combining Subcases (i) and (ii), the unsigned flag sum on $C M^a T M^b$ ($a + b = m = \ell - 2$) is
   $$\Phi_\ell(a) \;=\; \binom{m}{a} E \;-\; \sum_{k=1}^a \frac{\binom{m - k}{b}}{k} \qquad \text{in } \mathbb{F}_\ell.$$
   On `C | CT`, our $70$-profile witness $c_\ell$ is supported at **only four indices** $a \in \{0, 1, m - 1, m\}$ with exact integer weights
   $$c_\ell(0) = -2, \qquad c_\ell(1) = -1, \qquad c_\ell(m - 1) = -1, \qquad c_\ell(m) = -2,$$
   and $c_\ell(a) = 0$ for all $2 \le a \le m - 2$.
   - **Cancellation of $E$:** The coefficient of $E$ in $\sum_{a=0}^m c_\ell(a) \Phi_\ell(a)$ is
     $$-2 \binom{m}{0} - 1 \binom{m}{1} - 1 \binom{m}{m - 1} - 2 \binom{m}{m} \;=\; -2 - m - m - 2 \;=\; -2(m + 2) \;=\; -2\ell \;\equiv\; 0 \pmod \ell.$$
   - **Evaluation of the four harmonic–binomial sums modulo $\ell$:** Let $H_r := \sum_{k=1}^r k^{-1} \in \mathbb{F}_\ell$. Pairing $k$ with $\ell - k$ gives $H_{\ell - 1} = 0$, hence $H_m = H_{\ell - 2} = H_{\ell - 1} - (\ell - 1)^{-1} = 0 - (-1) = 1$ in $\mathbb{F}_\ell$, and $H_{m - 1} = H_m - m^{-1} = 1 - (-2)^{-1} = \frac{3}{2}$ in $\mathbb{F}_\ell$. Now evaluate $S(a) := -\sum_{k=1}^a \frac{\binom{m - k}{m - a}}{k}$ at all four indices:
     - $a = 0$: empty sum $\implies S(0) = 0$;
     - $a = 1$: $-\binom{m - 1}{m - 1}/1 = -1$;
     - $a = m - 1$: $-\sum_{k=1}^{m - 1} \frac{m - k}{k} = -m H_{m - 1} + (m - 1) = -(-2)\bigl(1 - (-2)^{-1}\bigr) + (-3) = (2 + 1) - 3 = 0$;
     - $a = m$: $-\sum_{k=1}^{m} \frac{1}{k} = -H_m = -1$.
   - **Final weighted sum:**
     $$\sum_{a \in \{0, 1, m-1, m\}} c_\ell(a)\, \Phi_\ell(a) \;=\; (-2)\cdot 0 + (-1)\cdot (-1) + (-1)\cdot 0 + (-2)\cdot (-1) \;=\; 0 + 1 + 0 + 2 \;=\; \mathbf{3} \pmod \ell.$$
   - **Orbit normalization factor:** The `C | CT` stabilizer inside the fixed-ambient-root subgroup $G_{\ell, c_0}$ (of order $4((\ell - 1)!)^2$) has order $2 m!$; matching antisymmetrization supplies $m!$ and the $2$-preference average supplies $1/2$, so the orbit scalar is
     $$\frac{4((\ell - 1)!)^2}{2 m!} \cdot m! \cdot \frac{1}{2} \;=\; ((\ell - 1)!)^2 \;\equiv\; (-1)^2 \;=\; 1 \pmod \ell$$
     by Wilson's theorem! For each ambient root the transported charts have the same pairing by invariance of the chain, and averaging the three identical pairings preserves this value.

Thus $\langle\bar\kappa_\ell(M(T_\ell)),c_\ell\rangle=(-1)^{\binom{\ell}{2}}\,3\ne0$ in $\mathbb F_\ell$ for **every odd prime $\ell \ge 5$**. The sign is $(-1)^{(\ell-1)/2}$ for odd $\ell$. This proves Theorems 1.3 and 1.1, and Theorem 1.2 follows as in §1.

---

## 6. Verification and reproducibility

The supplementary archive contains the rule data and a deterministic Python standard-library verifier. The source audit checks imports, floating-point literals, and true-division syntax. Arithmetic calculations use integers, modular inverses, and exact rational numbers.

The default run reconstructs the eight and nine twin-free flat orbits, the 68 capped tables with 292 nonzero entries, and the two linear profiles. It verifies the comparisons and endpoint equations reported in §4.4. The count reduction is audited on 30,752 ordinary comparison tuples and 961 double-matching tuples. The verifier compares 19,440 joint-cap and 10,368 single-run binomial evaluations against direct sums. The bottom catalog includes 108 templates from the ninth orbit, with 10,284 chambers for the existing triple mark. The top catalog includes 40 ninth-orbit templates.

The homotopy audit checks 252 weight-five multidegrees with 2,004 divided-power states in total across both election rules, plus 1,360 subcritical states. The $\Pi_4$ audit checks the two orders incident to the bottom atom and one nonadjacent control. The anchor evaluates the unsigned pairing symbolically and independently compares the flag implementation with the path formulas on 1,944 inputs at primes $5,7,11,13,17,19,23$. Each prime and each election rule has unsigned pairing $3$. The normalized bar values include the factor $(-1)^{\binom{\ell}{2}}$. The verifier also rejects 14 negative-control mutations of the rule data, signs, and anchor weights.

The supplementary README gives the commands for both the fast self-test and the default run. The uniform argument uses the comparison reduction and the polynomial identities of §4 and the sum identities of §5. The finite-prime replays check the implementation of those identities.

---

## 7. Open Problems

Four structural questions remain beyond Theorems 1.1–1.3.

1. **Excluded-minor minimality of $M(K_{\ell - 1, \ell - 1, 3})$ for all odd primes $\ell \ge 5$:** Theorem 1.1 establishes non-formality of $M(T_\ell)$ ($\ell^2 + 4\ell - 5$ edges) at every odd prime $\ell \ge 5$. Determining whether $M(K_{\ell - 1, \ell - 1, 3})$ is a **minimal excluded minor** of $\mathcal{M}_\ell^{\mathrm{form}}$ (i.e., whether every single-edge deletion and contraction is $\ell$-formal) for every odd prime $\ell \ge 5$ — and whether $\ell^2 + 4\ell - 5$ is the minimum edge count among $(2\ell + 1)$-vertex non-$\ell$-formal graphs — remains open.
2. **Sharpness of the independence-number formality barrier $\alpha(G) \ge \ell$:** In $T_\ell = K_{\ell - 1, \ell - 1, 3}$, the independence number is $\alpha(T_\ell) = \ell - 1$, one below $\ell$. Does every $(2\ell + 1)$-vertex graph $G$ with $\alpha(G) \ge \ell$ satisfy $M(G) \in \mathcal{M}_\ell^{\mathrm{form}}$ for all odd primes $\ell \ge 5$?
3. **Intrinsic conceptual origin of the $70$-profile witness:** The fact that a single capped-at-$2$ matching-run chain satisfies $d_{\mathrm{bot}}^\vee(c_\ell) \equiv d_{\mathrm{top}}^\vee(c_\ell) \equiv 0 \pmod \ell$ across all odd integers $\ell \ge 5$ (even composite odd $\ell = 9, 15$!) strongly suggests a uniform topological or operadic origin in the $\mathrm{Lie}$–Whitney homology of complete tripartite graphs; finding a conceptual, chamber-free construction of $c_\ell$ remains an appealing challenge.

4. **The complete multipartite family from [7].** Does $M(K_{1,2^\ell})$ fail $\ell$-formality for every prime $\ell\ge7$?

---

## References

[1] P. Engel, O. de Gaay Fortman, and S. Schreieder, *Combinatorics and Hodge theory of degenerations of abelian varieties: A survey of the Mumford construction*, https://arxiv.org/abs/2507.15695v3 (2025).

[2] A. Petrov and A. Skorobogatov, *On spectral sequences for semiabelian varieties over non-closed fields*, J. Inst. Math. Jussieu **25** (2026), no. 5, 2511–2545.

[3] P. Engel, O. de Gaay Fortman, and S. Schreieder, *Matroids and the integral Hodge conjecture for abelian varieties*, https://arxiv.org/abs/2507.15704v4 (1 Dec 2026).

[4] T. Beckmann and O. de Gaay Fortman, *Integral Fourier transforms and the integral Hodge conjecture for one-cycles on abelian varieties*, Compos. Math. **159** (2023), no. 6, 1188–1213.

[5] C. Voisin, *Cycle classes on abelian varieties and the geometry of the Abel–Jacobi map*, Pure Appl. Math. Q. **20** (2024), no. 5, 2469–2496.

[6] O. de Gaay Fortman and S. Schreieder, *Abelian varieties with no power isogenous to a Jacobian*, Compos. Math. **161** (2025), no. 6, 1404–1457.

[7] `lelong_ridge`, *Odd-Prime Matroid Formality, Sharp Rank Thresholds, Three Excluded Minors at $\ell=3$, and First Non-Formality at $\ell=5$ for the Integral Hodge Conjecture on Abelian Varieties*, `r/hodge_conjecture` Paper `#342` (2026), https://rstation.ai/papers/hodge_conjecture_342.

[8] J. Folkman, *The homology groups of a lattice*, J. Math. Mech. **15** (1966), no. 4, 631–636.

[9] A. Björner, *The homology and shellability of matroids and geometric lattices*, in *Matroid Applications* (N. White, ed.), Encyclopedia of Mathematics and its Applications, vol. 40, Cambridge University Press, Cambridge, 1992, pp. 226–283.

[10] P. Orlik and L. Solomon, *Combinatorics and topology of complements of hyperplanes*, Invent. Math. **56** (1980), no. 2, 167–189.

[11] P. Engel and S. Schreieder, *On the degree of subvarieties on abelian varieties*, https://arxiv.org/abs/2606.31894v1 (30 June 2026).
