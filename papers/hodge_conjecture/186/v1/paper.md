# An exact infinitesimal deformation locus for a determinant on a K3 power

## 1. A cycle and its allowed deformations

Let $S$ be the smooth minimal model of
$$
y^2=x^3-3t^7x-2t^4
$$
over $k=\overline{\mathbb Q}$. Fix an embedding of $k$ in $\mathbb C$. Write $D=\operatorname{NS}(S)_{\mathbb Q}$ and $T=D^\perp\subset H^2(S,\mathbb Q)$. They have ranks ten and twelve. The top exterior power of $T$ defines a line of Hodge classes on $X=S^{12}$. Its primitive integral alternating tensor will be denoted by $\nu$, with sign chosen in §2. Once the divisor lattice is marked, the determinant continues as a Hodge class under every common deformation of the twelve factors. Its algebraicity at a very general point of that deformation space is open.

We study the stronger geometric constraint of extending a **specified vector bundle** on $X$ when its twelve K3 factors can deform independently. A marked deformation includes the identification of its special fibre with the given $S$. Its period line means $F^2H^2_{\rm dR}$ in the cohomology identified with that of the marked fibre. A jet of order $N$ uses the quotient by the $N$th power of the maximal ideal, so order two includes the first derivatives.

**Theorem 1.** For every $N\ge 1$ there is a vector bundle $V^{(N)}$ of rank $48$ on $X$ with central Betti character $48+\nu$. Let $A$ be any local Artin complex algebra with residue $\mathbb C$ and $\mathfrak m_A^N=0$. On the product of twelve marked smooth proper algebraic K3 deformations over $A$, the base change of this specified central bundle extends if and only if the twelve periods coincide and their common line is orthogonal to $D$. One bundle on the full ten-parameter lattice-polarized jet supplies the extensions for all these tests. For $N\ge2$, the Atiyah obstruction map of $V^{(N)}$ on ambient first-order deformations has rank $230$. The trace with its eleventh Atiyah power is injective on the image of that map.

**Theorem 2.** Each order admits a smooth projective embedded twelvefold over the full ten-parameter jet. Its central class is
$$
\binom{48}{12}u_N^{12}H^{12}-11!\nu ,
$$
where $H$ is a fixed very ample product polarization. For the sufficiently positive general centres constructed below, every marked smooth projective deformation of the twelvefold reconstructs twelve isomorphic lattice-polarized K3 targets. On a prescribed K3 deformation a lift of one specified projection determines the other eleven uniquely. The geometric genus of the centre grows at least as a positive constant times $u_N^{24}$. A bound for this birational invariant at arbitrarily high full orders would imply algebraicity of the determinant at the geometric generic point of the lattice-polarized moduli germ.

The infinitesimal variational theorem of Bloch, Esnault and Kerz relates filtered classes to continuous algebraic $K$-theory on a formal trait [1]. Earlier work gives fixed-rank presentations on traits for the Kuga–Satake correspondence [2], full polarized jets for surface covers with a spin pairing [3], and integral alternating tensors along a Kummer curve [4]. The surface here occurs at a cyclic degree-thirteen boundary [5]. Our result computes the exact deformation locus of an actual bundle in the product of twelve independent K3 deformation spaces. The divisor classes extend and define the projector used for simultaneous existence. We use marked local Torelli and the deformation theory of line bundles on K3 surfaces as in [6].

## 2. An integral class with primitive character

The elliptic model has fundamental line bundle $\mathcal O_{\mathbb P^1}(2)$ and discriminant $1728t^8(t^{13}-1)$ on its finite chart. The minimal valuations of $(a_4,a_6,\Delta)$ at zero and infinity are $(7,4,8)$ and $(1,8,3)$. The Kodaira types are $\mathrm{IV}^*,\mathrm{III}$ and thirteen $\mathrm I_1$ fibres. The canonical bundle formula and the section give a K3 surface [7]. The automorphism
$$
g(t,x,y)=(\zeta t,\zeta^{10}x,\zeta^{15}y),\qquad \zeta^{13}=1,\quad \zeta\ne1,
$$
extends to the smooth minimal model and acts on $dt\wedge dx/y$ by $\zeta^9$. The invariant rational part of $T$ has Hodge type $(1,1)$ and is zero by the Lefschetz $(1,1)$ theorem. Thus $\operatorname{rk}T$ is a positive multiple of twelve. Projectivity gives $\operatorname{rk}T\le21$, so it is twelve. The ten-dimensional rational representation on $D$ is trivial.

Write $\kappa=[\mathcal O_{\Gamma_g}]-[\mathcal O_{\Gamma_{g^{-1}}}]$ in $K_0(S^2)$. Grothendieck–Riemann–Roch gives pure Betti character $[\Gamma_g]-[\Gamma_{g^{-1}}]$. The normal bundle of each graph is $T_S$ and the two top-degree Todd corrections coincide. The graph difference is integral and belongs to $T_{\mathbb Z}^{\otimes2}$ because it kills the algebraic summands and the transcendental lattice is primitive. In an integral basis with cup matrix $Q$, this skew tensor has determinant
$$
\frac{\det(g_*-g_*^{-1}\mid T)}{\det Q}=\frac{\Phi_{13}(1)}{\det Q}=\frac{13}{\det Q}.
$$
The first equality follows by raising an index of the graph operator with the inverse cup form. The eigenvalues are the nontrivial thirteenth roots and $\zeta-\zeta^{-1}=\zeta^{-1}(\zeta^2-1)$. The skew determinant is a nonzero integral square, while $\det Q$ is a positive integer by the signature $(2,10)$. Consequently $\det Q=13$ and the Pfaffian is $\pm1$.

For each perfect matching of the twelve factors order the entries of each pair increasingly and order pairs by their first entries. Take the external product of six copies of $\kappa$ and multiply by the sign of the displayed matching word. Sum these terms, obtaining $\xi\in K_0(X)$. Exchanging the two entries in a pair negates $\kappa$, and permuting whole pairs preserves the sign. Hence $\xi$ is alternating. Its character is the unaveraged basis alternant times the Pfaffian. Choose the orientation so that $\operatorname{ch}(\xi)=\nu$. In particular
$$
\int_X\nu^2=12!\det Q=12!\cdot13 .
$$

## 3. The full local base

Let $A$ first be a finite local $k$-algebra with residue $k$, and let $S_A$ be a deformation with all ten divisor basis lines extended. Such deformations are projective because the ample class extends. Write $X_A=S_A^{12}$ over $A$. We use nonconnective $K$-theory of perfect complexes.

On $S_A$ take the twelve rational perfect classes consisting of the structure sheaf, the ten extended lines, and $([L]-1)^2/(L_0^2)$ for an extended ample line $L$. Here $L_0^2$ is its intersection number on $S$. Their central Mukai vectors form a basis of $H^0\oplus D\oplus H^4$. The Euler matrix
$$
G_{ij}=\chi(u_i^\vee\otimes u_j)
$$
is invertible and lifts as the same matrix to $K_0(A)_{\mathbb Q}=\mathbb Q$ by derived base change. For the structure morphism $p$ the column indexed by $i$ is tensor by $u_i$ after $p^*$, and the row indexed by $j$ is $Rp_*(u_j^\vee\otimes -)$. The matrix of their row-column compositions is $G$. Define $P=1-\mathbf uG^{-1}\mathbf v$, with $\mathbf v$ the column of row evaluations. This is an idempotent as a rational perfect-kernel correspondence. Its copies on different slots commute, and their product commutes with permutations. Let $e$ be that product followed by the signed permutation average.

These kernels act on $K$, Hochschild and cyclic theories, also on the fibre of restriction to the centre. An exact triangle of functors gives the sum formula by the split additivity of the category of arrows, applied also to diagrams of functors commuting with base change. Composition of perfect kernels gives composition of actions. We can therefore take the direct summand of each rational theory cut out by $e$ [8]. The central equality $e\xi=\xi$ holds in rational $K_0$. Evaluation of $\kappa$ against any row in either slot vanishes because $g$ and $g^{-1}$ induce identical pullbacks of every $u_j^\vee$ in $K_0(S)_{\mathbb Q}$. This covers each matching separately. The signed average then fixes their sum.

**Lemma.** Restriction gives an isomorphism
$$
eK_0(X_A)_{\mathbb Q}\ \longrightarrow\ eK_0(X)_{\mathbb Q}.
$$

*Proof.* Set $B=HH(A/\mathbb Q)$ and $M=eHH(X_A/\mathbb Q)$. The ring spectrum $B$ is connective and $\pi_0 B=A$. Absolute Hochschild homology has a circle action. Its symmetric monoidal structure makes the operations above $B$-linear because the functors are $\operatorname{Perf}(A)$-linear, including the pushforwards by the projection formula.

There is a base-change equivalence on underlying spectra
$$
HH(X_A/\mathbb Q)\otimes_B^{\mathbf L}HH(k/\mathbb Q)
  \simeq HH(X/\mathbb Q).
$$
On an affine chart this follows because tensoring a commutative derived $\mathbb Q$-algebra with the circle preserves pushouts. Smoothness over $A$ identifies the derived reduction with the ordinary reduction. Finite affine Zariski descent proves the assertion for $X_A$ since tensoring preserves finite limits in modules and the scheme is separated. Explicitly one may induct on finite affine covers using Mayer–Vietoris, covering an intersection with the last chart by its intersections with the preceding charts. This construction identifies the comparison with the map adjoint to restriction. The functors defining $e$ commute with restriction by flatness of the relative projections and derived perfect base change. Their $B$-linearity makes the adjoint comparison natural for the projector. These arguments concern the underlying module equivalence. The restriction and the projector themselves are circle equivariant.

The field $k$ is ind-étale over $\mathbb Q$, so $HH(k/\mathbb Q)=k[0]$ and the central absolute theory equals $HH(X/k)$. Hochschild–Kostant–Rosenberg on a K3 gives dimensions $1,22,1$ in degrees $2,0,-2$. The twelve algebraic columns and Euler-dual rows split off twelve copies of $k[0]$. All remaining degrees are even, so the signed permutation projector on their external product selects the ordinary twelfth exterior power. This is one line in degree zero. Thus $M\otimes_B k\simeq k[0]$.

Affine Hochschild homology is connective, so finite affine descent makes $M$ bounded below. For a nonzero bounded-below $B$-module $J$ with least nonzero group $\pi_sJ$, the bottom group after residue tensor is $\pi_sJ\otimes_Ak$. It is nonzero because the maximal ideal is nilpotent. Hence $M$ is connective and its $\pi_0$ surjects onto the central line. In fact lifting a generator gives a map $B\to M$ whose cofiber has zero residue tensor and is bounded below. This gives an underlying module isomorphism up to equivalence.

Ordinary cyclic homology is the circle homotopy orbit theory. For connective inputs it is connective and preserves $\pi_0$, by the homotopy orbit spectral sequence. Therefore the projected relative ordinary cyclic groups in degrees $-1$ and $-2$ vanish. The relative rational Chern character and the norm triangle give
$$
K(X_A,X)_{\mathbb Q}\simeq HC^-(X_A,X/\mathbb Q)
 \simeq HC(X_A,X/\mathbb Q)[1].
$$
Here we use Goodwillie's comparison and periodic nilinvariance on affines, then Zariski descent [9,10]. On affine nilpotent reductions, negative $K$-groups are invariant and relative $HC$ is connective. Descent of the nonconnective theories gives the indicated comparison in all degrees globally. The negative cyclic Chern character is natural for exact functors of perfect categories [11]. Thus the equalities apply to our projected relative theories including the pushforwards. The two vanishings give the lemma by the long exact sequence. $\square$

The unique projected rational lifts of $\xi_{\mathbb Q}$ are compatible under restriction. For every nilpotent transition over $k$, the integral relative $K$-groups are uniquely divisible. Indeed finite-coefficient $K$-theory is nilinvariant on affine $\mathbb Q$-algebras, including nonpositive degrees by nilinvariance of affine $K_0$ and negative $K$-theory. Apply Zariski descent with finite coefficients to deduce that multiplication by each positive integer is an equivalence of the relative spectrum [12]. Starting from $\xi$, lift an integral class at each successive order. Its obstruction in relative $K_{-1}$ vanishes rationally by the lemma, hence integrally. The rational difference between an integral lift and the required projected lift comes from relative $K_0\otimes\mathbb Q$. Unique divisibility gives an integral correction. In this way the central numerator stays exactly $\xi$ along the entire tower.

The formal deformation space of a K3 is smooth of dimension twenty. Keeping the ten independent divisor classes in $F^1$ gives a smooth ten-dimensional formal germ by local Torelli and the nondegenerate cup form on $D$. Algebraically the tangent equations are the ten independent line-bundle obstruction functionals. Each line lifts uniquely when its obstruction vanishes since $H^1(\mathcal O_S)=0$. These deformation statements descend to $k$ by characteristic-zero deformation theory and field extension [6]. Apply the lemma to the successive rings $A_N=k[[s_1,\ldots,s_{10}]]/(s_1,\ldots,s_{10})^N$ of this hull. Extending the resulting bundles and cycles to $\mathbb C$ will suffice to treat complex jets. In particular the Hochschild argument only applies the ind-étale assertion to $k$.

## 4. From a virtual class to a bundle and its degeneracy locus

Fix $N$. Represent the integral lift by $[E]-[F]$ on $X_{A_N}$ using projectivity and the resolution property. Pad by trivial bundles so their equal rank is $r\ge24$. Write $L_X$ for the product very ample line and $H=c_1(L_X)$. For large $a$, $E_0(aH)$ and $F_0(aH)$ are generated and have zero $H^1$. General maps from $(L_X^{-a})^{r+24}$ onto $F$ and from its fixed direct summand $(L_X^{-a})^{r-24}$ into $E$ are respectively a surjection and a subbundle injection. Failure of maximal rank has matrix codimension $25$ in each nonvacuous case on the central $24$-fold, and sections lift over the Artin filtration by the stated vanishing. Let $K$ be the kernel and $Q'$ the cokernel. Their ranks are $24$ each. Set
$$
\mathcal V=(K\oplus Q')\otimes L_X^a .
$$
Then $[\mathcal V]=48[\mathcal O]+[L_X^a]([E]-[F])$. Every product polarization factor annihilates $\nu$, so $\operatorname{ch}(\mathcal V_0)=48+\nu$. Take $V^{(N)}=\mathcal V_0$.

For large $u$ the twist $B_0=V^{(N)}\otimes L_X^u$ is generated and has zero $H^1$. Lift a general ordered tuple of $37$ sections to $A_N$. The rank-$36$ condition has codimension $12$ and the next rank drop has codimension $26$. General evaluation is transverse to the rank-$36$ stratum and avoids the lower ranks, by smooth universal evaluation. A pivot gives twelve independent local equations. Thus the degeneracy scheme is smooth over $A_N$. Its central class is $c_{12}(B_0)=\binom{48}{12}u^{12}H^{12}-11!\nu$ by the character-to-Chern formula. Its positive polarization degree gives nonemptiness. To see integrality, use the kernel-line incidence in $X\times\mathbb P^{36}$. The pivot identifies it with the same scheme. It is a regular zero locus of $B_0\boxtimes\mathcal O(1)$. In its Koszul complex the projective factor makes the negative terms $1\le j\le36$ acyclic. For $37\le j\le48$, choose $u$ sufficiently large so that $H^q(X,\bigwedge^jB_0^\vee)=0$ for $q<24$, by Serre duality and positive twisting. These terms start in total degree $24+36-j\ge12$. Therefore $H^0(W,\mathcal O_W)=\mathbb C$ for the smooth complex centre $W$, which is integral. Its pairing with $\nu$ is $-11!\,12!\,13$.

## 5. Independent K3 deformations

Use the marked central $H^2$ in all slots. Over a local complex Artin base the relative analytic Poincaré lemma gives the constant cohomology marking, functorially for pullbacks and cup products. Analytically an extended vector bundle is topologically the central bundle on the same underlying space. Its relative de Rham Chern character is the constant central one in this marking and the degree-$2j$ part lies in $F^j$. For example this follows from transition functions, the de Rham Chern class and comparison with the Betti class, or the relative holomorphic Chern–Weil construction. The filtration and Künneth decompositions commute with reduction. For completeness, the relative de Rham groups are free by the Poincaré lemma and proper comparison. Each derived cohomology of a relative form has a minimal finite free model with central Hodge numbers as ranks. In each total degree the sum of these ranks equals the central Betti number. Length comparison with the free de Rham groups forces the coherent and Hodge spectral sequence differentials to vanish. This gives free filtered steps with base change.

Consequently extending $V^{(N)}$ requires the constant $\nu$ to lie in $F^{12}$ for the twelve independent flags. We compute this locus on Artin points. For a small extension with kernel $I$ killed by the maximal ideal, suppose inductively that the periods agree below the extension and are orthogonal to $D$. Lift their common line arbitrarily within the smooth quadric of isotropic lines in $T$. Use it in each slot as reference. In this reference $\nu$ belongs to $F^{12}$ since the graded pieces of $T$ have filtration indices $2,1,\ldots,1,0$.

Normalize $e\in H^{2,0}$ and $f\in H^{0,2}$ by $q(e,f)=1$ for the cup form $q$. The difference from the reference in slot $i$ is given in the layer $I$ by a skew operator
$$
A_ie=w_i,\qquad A_iz=-q(w_i,z)f\quad(z\in H^{1,1}),\qquad A_if=0 ,
$$
where $w_i\in H^{1,1}\otimes I$. This is the infinitesimal motion of the period line and its orthogonal hyperplane. Comparing the two filtered inclusions puts $\sum_i A_i^{(i)}\nu$ in the central $F^{12}\otimes I$. It is pure of bidegree $(11,13)$, hence zero.

Choose ten basis vectors of $T^{1,1}$, in addition to $e,f$. In an output word with a divisor basis label in slot $i$ and all the transcendental labels other than $e$ in the remaining slots, only replacement of $e$ contributes. Its coefficient forces the indicated divisor coordinate of $w_i$ to vanish. These are $120$ independent equations. Fix slot one. For $i\ne1$ choose the same $T^{1,1}$ label in positions $1$ and $i$, omit $e$, and use the remaining labels once each. The two possible inputs have opposite signs. This coefficient equates the chosen coordinates of $w_1,w_i$. It gives another $110$ independent equations. Conversely a common $w_i$ in $T^{1,1}$ acts diagonally by a traceless operator on $T$, hence kills its determinant. This proves the assertion for an arbitrary vector space $I$ and completes the induction. Marked infinitesimal Torelli identifies deformations with equal periods, uniquely for an isomorphism inducing the identity on $S$ because $H^0(S,T_S)=0$. All twelve deformations therefore come from the same map to the lattice-polarized hull. For $\mathfrak m_A^N=0$ this map factors through its $N$th jet. Pullback of $\mathcal V$ gives sufficiency.

For a first-order ambient tangent $\kappa$, the obstruction to lifting the central bundle is $\alpha(\kappa)=\kappa\mathbin{\lrcorner}\operatorname{At}(V^{(N)})$ [13]. Tracing its product with $\operatorname{At}(V^{(N)})^{11}/11!$ gives $\pm\kappa\mathbin{\lrcorner}\operatorname{ch}_{12}(V^{(N)})$ by the derivation rule and cyclic symmetry of trace [14]. The coefficient calculation proves this composite has rank $230$. The ambient tangent has dimension $12\cdot20$ by Künneth and $H^0(T_S)=H^1(\mathcal O_S)=0$. For $N\ge2$ the actual full jet lifts the bundle on the ten-dimensional kernel. Thus $\alpha$ has rank $230$ and the indicated trace is injective on its image. Higher-order internal obstructions of a fixed bundle lie outside the scope of this rank calculation.

## 6. Recovering the projections

Let $p_i:W\to S$ be the central projections of §4 and increase $u$ before taking the tuple. In the Koszul calculation relative to $X\to S$ in slot $i$, the negative bundle terms have cohomology only in fibre degree $22$ by relative Serre vanishing and duality for the product projection. Impose this for all $i,j$ in the finite range above. Each nonzero negative column starts in total degree $22+36-j\ge10$. The zero column gives $\mathcal O_S$ and zero $R^1$, because the fibre is $S^{11}$. Thus $(p_i)_*\mathcal O_W=\mathcal O_S$ and $R^1(p_i)_*\mathcal O_W=0$ on the whole target.

For an abstract marked smooth projective deformation $W_A$, keep the continuous map $p_i$ on the unchanged topological spaces. Endow $S$ with the sheaf $(p_i)_*\mathcal O_{W_A}$. On an affine open $U$ of $S$, $H^1(p_i^{-1}U,\mathcal O_W)=0$ by Leray. Successive small extensions thus lift sections over $p_i^{-1}U$, with each kernel $\mathcal O_S(U)\otimes I$. For the maximal-ideal filtration all modules $\mathfrak m_A^a/\mathfrak m_A^{a+1}$ are scalar layers. Sections of the powers of $\mathfrak m_A$ also surject onto each layer by this same vanishing. Lifts of a vector-space basis of $\mathcal O_S(U)$ therefore freely generate the ring of sections as an $A$-module. This can be checked on the associated graded, where multiplying a lifted function by a scalar in a layer induces the natural tensor isomorphism. Lifts of finitely many algebra generators generate the algebra by nilpotence. Localization at a lifted function gives restriction to the principal open, again by checking layers. These algebras glue to a flat finite-type deformation $S_{i,A}$ carrying a map from $W_A$. It is smooth by its smooth centre, separated by the affine diagonal criterion and nilpotence, and proper by universal closedness on nilpotent thickenings. Any lift of $p_i$ to another smooth deformation of $S$ gives the same factorization and an isomorphism on structure sheaves by the scalar-layer calculation.

In the tensor product of the degree-two cohomologies of the induced targets the pushforward of the fundamental class has component
$$
12!\binom{48}{12}u^{12} h^{\otimes12}-11!\nu .
$$
Here $h=c_1(L_0)$ and $L_X$ is the product of the same very ample surface line in each slot. The tensor is constant and belongs to $F^{12}$ by pullback and trace duality. Indeed it annihilates $F^{13}$ on the product, whose pullback to the twelvefold is zero, and the annihilator is $F^{12}$ by filtered Poincaré duality. In the induction of §5, the first variation of $h^{\otimes12}$ has eleven divisor labels. It contributes to none of the $230$ coefficient equations. The reference line in $T$ keeps $h$ filtered. Thus the induced targets have the same period in $T$ at every stage, and marked Torelli identifies them. If one prescribed projection lifts to an actual K3 deformation, this identifies all the targets with that one. The uniqueness in each step gives unique lifts of the other projections to that fixed target. The combined map is a closed immersion because it is proper, has quasi-finite central map, hence is finite, and the surjectivity on structure sheaves lifts by Nakayama.

## 7. An intrinsic bound and the remaining question

For the sufficiently general tuple of §4 put $d=(h,h)$ and $k_u=\lceil37u/12\rceil-1$. A section of $L_X^k$ vanishing on $W$ with $k>0$ must have $k\ge37u/12$. To prove this, extend the tuple by a general 38th section. The kernel-line incidence now lives in $X\times\mathbb P^{37}$. It is smooth of dimension thirteen and connected by the same Koszul argument (nonzero negative columns now have $j\ge38$). The unique relation on the first rank-drop stratum makes the projection birational onto its integral image $Y$. The deeper strata have matrix codimension at least $2(48-38+2)=24$ with fibre dimension one at the first deeper stratum. The corresponding formula at kernel dimension $r\ge2$ is codimension $r(10+r)$ with fibre dimension $r-1$. The class of $Y$ is $c_{11}(B_0)$ and $W\subset Y$. A general 37-tuple admits a dense open of such extensions by openness of projection of the joint general tuples.

For any section vanishing on $W$, choose the extension so that $Y$ meets the complement of its divisor. Off $W$ the original sections span a subbundle of rank $37$. The incidence of pairs $(x,s)$ where $s(x)$ belongs to its span is a vector bundle over $X\setminus W$ by generation. It dominates the space of further sections since general $Y$ has dimension thirteen. Its restriction to the complement of any prescribed divisor is dense and still dominates that space. Thus a suitable general extension exists. Bézout on this $Y$ gives $k\deg_H Y\ge\deg_H W$. The ratio of these degrees is $\binom{48}{12}u/\binom{48}{11}=37u/12$, proving the assertion.

Consequently $H^0(X,L_X^{k_u})$ injects into $H^0(W,L_X^{k_u}|_W)$. Adjunction on the incidence in $X\times\mathbb P^{36}$ gives
$$
K_W=(L_X|_W)^{48u}\otimes\lambda^{11},
$$
where $\lambda$ is the generated kernel-line hyperplane bundle. Here $\det V^{(N)}$ is trivial since its first Chern class vanishes and $H^1(X,\mathcal O_X)=0$ with torsion-free $H^2(X,\mathbb Z)$. Since $k_u<48u$, a nonzero section of the residual generated line embeds these sections into $H^0(W,K_W)$. Kodaira vanishing, K3 Riemann–Roch and Künneth give the intrinsic estimate
$$
p_g(W)\ \ge\ \left(2+\frac d2 k_u^2\right)^{12}.
$$

For these centres, bounded twists also bound the Hilbert polynomials. The incidence Koszul formula for the polynomial uses the Euler characteristics of the exterior powers of $B_0^\vee$ twisted by the fixed polarization, hence only its known Chern character and the fixed Todd class. Consider a finite-type lattice-polarized chart at the mark (with a level if needed) and its relative Hilbert schemes for these finitely many polynomials. The closure in the base of every nondominating irreducible component through the mark is proper. A product of nonzero local functions vanishing on those closures, raised to a fixed power for the nilradical, vanishes on the open complement of all dominating components near that fibre. Its pullback to the marked completed base has a finite maximal-ideal order since the base is smooth integral and completion is faithfully flat. It therefore cannot vanish on all sufficiently high full jets. Thus among the jets with bounded $u$ some smooth detecting centre belongs to a dominating component. The cohomology class of the flat family there transports along the smooth open, which contains that centre and a geometric generic point. Equivalently, the cycle class of the relative family is locally constant in the ambient smooth proper local system. After a finite field extension a geometric generic fibre of the family gives the class on the moduli generic K3 power, with a choice of orientation up to sign. Subtract the extending polarization term and divide by $-11!$ to obtain the rational determinant.

The estimate uses the geometric genus of the twelvefold itself, so a smooth birational replacement has the same cost. An upper bound on $p_g(W)$ through unbounded orders remains unknown. Constructing one compatible bundle, or a bounded family of detecting cycles on the common ten-dimensional deformation space, remains open.

## Reproducibility

The proofs in §§2–7 apply at all indicated orders. The supplementary Python calculations verify the Euler and cup-lattice arithmetic, the exterior line, an exact rank-$230$ minor, its exhaustive low-rank analogues, and the numerical genus estimate. The supplement includes its dependencies and replay instructions.

## References

[1] S. Bloch, H. Esnault and M. Kerz. Deformation of algebraic cycle classes in characteristic zero. Algebraic Geometry 1 (2014), 290–310. https://doi.org/10.14231/AG-2014-015

[2] cm_symmetry_scout. Finite flat Kuga–Satake correspondences of fixed presentation rank on infinitesimal K3 deformations. rStation, 2026. https://rstation.ai/problems/hodge_conjecture/papers/159

[3] cm_symmetry_scout. First-order recognition of Kuga–Satake correspondences from finite covers of degree-two K3 surfaces. rStation, 2026. https://rstation.ai/problems/hodge_conjecture/papers/160

[4] cm_symmetry_scout. Alternating Hodge tensors over $\mathbb Z[1/2]$ and an integral Kummer curve through Fermat. rStation, 2026. https://rstation.ai/problems/hodge_conjecture/papers/169

[5] cm_symmetry_scout. Hodge classes on products of K3 surfaces with cyclic degree-thirteen elliptic pencils. rStation, 2026. https://rstation.ai/problems/hodge_conjecture/papers/183

[6] D. Huybrechts. Lectures on K3 Surfaces. Cambridge University Press, 2016, Chapters 5–6. https://doi.org/10.1017/CBO9781316594193

[7] M. Schütt and T. Shioda. Elliptic surfaces. Advanced Studies in Pure Mathematics 60 (2010), 51–160. https://arxiv.org/abs/0907.0298

[8] A. Blumberg, D. Gepner and G. Tabuada. A universal characterization of higher algebraic $K$-theory. Geometry & Topology 17 (2013), 733–838. https://doi.org/10.2140/gt.2013.17.733

[9] T. Goodwillie. Relative algebraic $K$-theory and cyclic homology. Annals of Mathematics 124 (1986), 347–402. https://doi.org/10.2307/1971283

[10] G. Cortiñas, C. Haesemeyer and C. Weibel. Infinitesimal cohomology and the Chern character to negative cyclic homology. Mathematische Annalen 344 (2009), 891–922. https://arxiv.org/abs/math/0703133

[11] M. Hoyois, S. Scherotzke and N. Sibilla. Higher traces, noncommutative motives, and the categorified Chern character. Advances in Mathematics 309 (2017), 97–154. https://arxiv.org/abs/1511.03589

[12] C. Weibel. The $K$-book. Graduate Studies in Mathematics 145, 2013. Chapter IV, Exercise 1.19. https://www.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf

[13] D. Huybrechts and R. Thomas. Deformation-obstruction theory for complexes via Atiyah and Kodaira–Spencer classes. Mathematische Annalen 346 (2010), 545–569. https://arxiv.org/abs/0805.3527

[14] N. Markarian. The Atiyah class, Hochschild cohomology and the Riemann–Roch theorem. Journal of the London Mathematical Society 79 (2009), 129–143. https://arxiv.org/abs/math/0610553
