# Thaddeus Wall-Crossing, Macdonald Unimodular Bases, Exact Tautological Indices, and the All-Degrees Integral Hodge Conjecture for Moduli Spaces of Rank-2 Bundles on Curves

## 1. Introduction

Let $C$ be a smooth projective complex curve of genus $g\ge 2$ and let $N_g=M_C(2,\mathcal L)$ parametrize stable rank-two bundles with fixed odd determinant $\mathcal L$.
This is a smooth projective Fano variety of dimension $D=3g-3$ and admits a universal bundle.
We use the usual description of its cohomology and characteristic classes [1, 14, 15].
Tensoring by a line bundle $A$ changes the determinant to $\mathcal L\otimes A^2$.
The degree map and surjectivity of multiplication by two on $\operatorname{Pic}^0(C)$ give independence of the odd determinant up to isomorphism.

Write $\operatorname{Hdg}^{2k}(X,\mathbb Z)$ for the integral classes of Hodge type $(k,k)$.
The integral Hodge conjecture (IHC) here means surjectivity of the cycle class map onto this group.
We prove IHC for every $C$ in codimension or dimension at most five.
This covers all degrees for genera two through four.
For genus five the only unresolved degree for arbitrary curves is the middle degree, and the rational conjecture holds for all curves of that genus.
For full symplectic Hodge group we prove IHC in every degree at every genus.
We also compute the discriminants of the symplectic invariant lattices and measure the defects of three integral tautological rings.
The methods use stable-pair wall crossing [16], the symmetric-product presentation [10], and integral intersection theory [6].
The rational motivic precedents are [2, 3, 9].

### Contribution and Attribution

Prior motivic decompositions of $N_g$ by del Baño [2, 3] and Lee [9] work with rational coefficients, while Atiyah–Bott [1], Newstead [14], Thaddeus [15, 16], Zagier [18], and King–Newstead [8] establish the cohomology ring, Verlinde pairings, and stable-pair wall crossing, and Macdonald [10] and Beckmann–de Gaay Fortman [4] analyze symmetric-product cohomology and integral 1-cycles on abelian varieties.
What is new here is: (i) an explicit integral ($\mathbb{Z}$-coefficient) Chow-motive decomposition across every Thaddeus flip, proving all-curves IHC in codimension or dimension at most five and all-degrees IHC for $g \in \{2, 3, 4\}$ together with a sharp genus-five middle-degree reduction (Theorems 1–2); (ii) a Boolean-lattice Möbius unimodularity proof establishing all-degrees, arbitrary-even-level IHC at every genus $g \ge 2$ whenever $\operatorname{Hg}(J(C)) = \operatorname{Sp}_{2g}$, illustrated by six certified arithmetic curves of genera $2$ through $7$ via Zarhin [19] and Hall [7] (Theorem 3); and (iii) closed-form multiplicative invariant discriminants $\Delta_{g,k}$ together with exact Smith-normal-form defects measuring the failure of classical tautological rings versus Thaddeus–Macdonald cycles (Theorem 4).

## 2. Integral wall crossing and unconditional degrees

**Theorem 1.** For every $C$, the degree-$2g-1$ last stable-pair space admits an integral Chow-motive decomposition
$$
h(M_{g-1})\cong h(\mathbb P^{3g-3})\oplus
\bigoplus_{i=1}^{g-1}\ \bigoplus_{s=i}^{3g-2i-3}h(\operatorname{Sym}^{i}C)(s).
$$
The forgetful map to $N_g$ is birational and exhibits $h(N_g)$ as an integral direct summand.
Consequently IHC holds for every $C$ on $N_g$ in codimension $k\le 5$ or dimension $D-k\le 5$.

### 2.1. Pair spaces and centers

Let $d>0$ be odd. We use the chambers of [16], starting with $M_0$ near $\sigma=d/2$ and ending with $M_{(d-1)/2}$ near $\sigma=0$.
For a saturated line subbundle $B$ of $E$, stability requires $\deg B<d/2-\sigma$ if $s$ lies in $B$ and $\deg B<d/2+\sigma$ otherwise.
In the first chamber the section spans a copy of $\mathcal O_C$ and the extensions of $\mathcal L$ by $\mathcal O_C$ are parametrized up to scalar by
$M_0=\mathbb P H^1(C,\mathcal L^{-1})=\mathbb P^{d+g-2}$ [16].
We use the projectivization of lines throughout.

For a pair with rigidified determinant the deformation complex in degrees zero and one is
$$
\mathcal C^\bullet=[\operatorname{End}_0(E)\xrightarrow{A\mapsto A s} E].
$$
In Čech coordinates a first-order variation consists of trace-free transition variations and variations of the local section.
The overlap equation couples them by $A\mapsto As$. A change of frame adds a total coboundary.
For a square-zero extension the defects in the cocycle and section-gluing equations form a total degree-two cocycle with coefficients in the square-zero ideal.
Changing the tentative lifts adds a coboundary, so its hypercohomology class is the obstruction.
Passing to unrigidified determinant amounts to dividing by the action that rescales the section.
Stability gives simplicity for pairs [16, (1.6)]. The rigidified rescaling action has kernel $\mu_2$ and the effective action is free, so smoothness descends.

On a curve, the obstruction group is the cokernel of the map on $H^1$.
Serre duality and the trace pairing identify its dual with the kernel of
$$
H^0(C,E^\vee\otimes K_C)\longrightarrow H^0(C,\operatorname{End}_0(E)\otimes K_C),
\qquad \alpha\longmapsto s\otimes\alpha-\tfrac12\alpha(s)\operatorname{id}.
$$
Where $s$ is nonzero the rank of $s\otimes\alpha$ is at most one, whereas a nonzero scalar endomorphism has rank two.
Thus an element of the kernel vanishes on a dense open set and is zero.
The obstruction group vanishes on every stable chamber for every smooth $C$.

At the $i$-th wall the graded factors associated to $D_i\in S=\operatorname{Sym}^i C$ are $\mathcal O_C(D_i)$ with its canonical section and $\mathcal L(-D_i)$ with zero section.
Thaddeus identifies the two centers with $\mathbb P_S(F_-)$ and $\mathbb P_S(F_+)$, with normal bundles $\pi_-^*F_+\otimes\mathcal O_{W_-}(-1)$ and $\pi_+^*F_-\otimes\mathcal O_{W_+}(-1)$, respectively [16, §3].
The positive extensions have space $H^1(\mathcal L^{-1}(2D_i))$.
Its dimension is $d+g-2i-1$ by Riemann–Roch, since $\deg\mathcal L^{-1}(2D_i)<0$.
For the other extensions, the map $\mathcal L(-2D_i)\to \mathcal L(-D_i)$ has quotient $\mathcal L(-D_i)|_{D_i}$, of length $i$.
The universal divisor is finite flat of degree $i$ over $S$, so these fiber spaces give $F_-$ of rank $i$. Cohomology and base change give the bundle $F_+$.
Both centers are smooth, with fiber dimensions $i-1$ and $d+g-2i-2$.
We use the common blowup of [16, §3] with maps $\mu_-$ and $\mu_+$ to $M_{i-1}$ and $M_i$.

### 2.2. An integral isomorphism for a standard flip

Use the notation $X_-=M_{i-1}$, $X_+=M_i$, $m=\operatorname{rk}F_-$ and $l=\operatorname{rk}F_+$.
Let $m\le l$, let $\iota_\pm$ be the center embeddings, and write $\xi_\pm=c_1(\mathcal O_{W_\pm}(1))$.
The exceptional divisor $j:E\hookrightarrow\widetilde X$ is $W_-\times_S W_+$ with projections $p_\pm$ and $q:E\to S$.
Its normal line is $\mathcal O_E(-1,-1)$, so $j^*j_*(-)=(-\xi_--\xi_+)(-)$.
Classes on the factors will also denote their pullbacks.
With Chow groups of integral coefficients, put
$$
\Phi_0=\mu_{+*}\mu_-^*,\qquad \Phi_s(\eta)=\iota_{+*}(\xi_+^{s-m}\pi_+^*\eta),\quad m\le s\le l-1.
$$
All maps and computations below also apply on products with an arbitrary smooth projective $T$, using the pulled-back bundles.

Let $Q$ be the quotient of $q^*F_+\otimes\mathcal O_E(-1,0)$ by $\mathcal O_E(-1,-1)$.
By excess intersection [6], $\mu_-^*\iota_{-*}b=j_*(c_{l-1}(Q)p_-^*b)$.
Modulo terms with positive Chow degree from the base, $c(Q)$ is $(1-\xi_-)^l/(1-\xi_--\xi_+)$.
The identity of formal graded series
$$
\frac{(1-\xi_-)^{l}}{1-\xi_--\xi_+}
=\frac{\xi_+^{l}}{1-\xi_--\xi_+}+\sum_{j=0}^{l-1}\xi_+^j(1-\xi_-)^{l-1-j}
$$
follows by factoring the difference of the two $l$-th powers in the numerator.
Its degree-$l-1$ part is $\sum_{j=0}^{l-1}(-1)^{l-1-j}\xi_-^{l-1-j}\xi_+^j$.
All other terms of $c_{l-1}(Q)$ have smaller total degree in the two hyperplane classes.

For $0\le a<m$, pushing to $W_+$ integrates over $\mathbb P^{m-1}$ on the minus side.
For a term $\xi_-^u\xi_+^v$, it vanishes if $u+a<m-1$, and the pushforward of the minus power is one if $u+a=m-1$.
Hence
$$
\Phi_0\iota_{-*}(\xi_-^a\pi_-^*\eta)
=(-1)^{m-1-a}\iota_{+*}(\xi_+^{l-m+a}\pi_+^*\eta)
+\sum_{b<l-m+a}\iota_{+*}(\xi_+^b\pi_+^*\eta_b).
$$
Larger minus powers contribute only to the lower terms, by the projective bundle formula.
Localization on the common open complement reduces surjectivity to classes supported on $W_+$.
The maps $\Phi_s$ supply the powers with $0\le b<l-m$.
The displayed identity successively supplies all remaining powers up to $l-1$, over the integers.

For injectivity put $\Psi_0=\mu_{-*}\mu_+^*$.
The reversed excess bundle $Q'$ has rank $m-1$.
For $\Psi_0\Phi_s$ the plus degree in its exceptional-divisor expression is at most $(m-1)+(s-m)=s-1<l-1$, so $\Psi_0\Phi_s=0$.
The reversed leading-term calculation sends a supported class with plus power $b$ to one of minus power at most $b-(l-m)$, with sign $(-1)^{l-1-b}$ at the highest power.
When $b<l-m$ it vanishes. At $b=l-m+a$ the two signs multiply to one.
Filter the image of $\iota_{-*}$ by the maximum exponent $a$ of $\xi_-$ used in a representative.
The difference $L=\Psi_0\Phi_0-1$ lowers this filtration, even if the pushforward from the center has a kernel.
Moreover $L$ sends the full Chow group into this support image by localization.
Thus $L^{m+1}=0$, and $1+L$ has an integral inverse given by a finite geometric series.

If a tuple is in the kernel of $\Phi$, application of $\Psi_0$ first kills its $X_-$ component.
On the remaining images apply, for each $s$, the map $\pi_{+*}(\xi_+^{l-1-s}\iota_+^*(-))$.
The self-intersection formula gives a factor $c_m(\pi_+^*F_-\otimes\mathcal O(-1))$, led by $(-1)^m\xi_+^m$.
For the input from $\Phi_{s'}$ the maximum plus power is $l-1+s'-s$.
This is below the pushforward threshold for $s'<s$ and yields $(-1)^m\eta$ for $s'=s$.
The resulting triangular system has unit diagonal entries up to sign, proving injectivity for every $T$.
The maps are induced by integral correspondences (graphs and powers of divisor classes).
Manin's identity principle, applied in every degree and on every $T$, therefore gives [11]
$$
h(X_+)\cong h(X_-)\oplus\bigoplus_{s=m}^{l-1}h(S)(s).
$$
Here $h(S)(s)$ shifts cohomological degrees by $2s$ and bidegrees by $(s,s)$.
For $m=l$ the sum is empty. For $m>l$ the proof applies after interchanging the two sides.

### 2.3. The degree-$2g-1$ forgetful map

For $d=2g-1$ and $1\le i\le g-1$ one has $m=i<l=3g-2i-2$.
Iterating the flip isomorphism gives the decomposition in Theorem 1.
For $0<\sigma<1/2$, the pair inequalities are equivalent to stability of the underlying bundle.
The forgetful morphism $\pi:M_{g-1}\to N_g$ has fibers $\mathbb P H^0(C,E)$, all nonempty since $\chi(E)=1$.

To exhibit a one-point fiber choose a general $L_1\in\operatorname{Pic}^{g-1}(C)$ and put $L_2=\mathcal L\otimes L_1^{-1}$.
Both $H^1(L_1)$ and $H^1(L_2)$ vanish: by duality their special loci are translates or inverses of images of symmetric products of dimension less than $g$.
There are nonsplit extensions of $L_2$ by $L_1$ since $\deg(L_1L_2^{-1})=-1$ and $h^1(L_1L_2^{-1})=g$.
A destabilizing line of degree at least $g$ must map nontrivially to $L_2$ and then isomorphically, which would split the extension.
The extension is stable and has $h^1(E)=0$ and $h^0(E)=1$.
The moduli space is irreducible as the image of the last chamber, which is birational to $M_0$. Over the open set with $h^0=1$, cohomology and base change identify the pair space with the projectivization of a line bundle.
This proves birationality.

Both spaces are smooth of dimension $D$. The projection formula and $\pi_*[M_{g-1}]=[N_g]$ give $\pi_*\pi^*=1$, including on products with test varieties [6].
The projector $\pi^*\pi_*$ realizes the asserted summand.
The argument also yields torsion-free cohomology of $N_g$, since the ambient motive has a Betti realization built from free integral cohomology of symmetric products [10].
If every symmetric-product term with $0\le k-s\le i$ has algebraic integral Hodge classes in degree $2(k-s)$, the pullback of a Hodge class on $N_g$ is algebraic and its pushforward recovers the class.

### 2.4. Divisors, one-cycles, and the degree bounds

Fix $p_0\in C$ and write $C^{(n)}=\operatorname{Sym}^n C$.
Adding $(n-2)p_0$ gives a closed embedding $f:C^{(2)}\hookrightarrow C^{(n)}$ for $n\ge 2$.
The degree-two integral basis of [10] consists of the point divisor class and pullbacks of the exterior pairs in $H^1(C,\mathbb Z)$.
Adding fixed points preserves each generator: this follows for the degree-one generators by the Abel–Jacobi map and for the divisor class by using a point distinct from $p_0$.
Thus $f^*$ is an integral Hodge isomorphism in degree two.
Universal coefficients, freeness [10], and Poincaré duality identify its transpose with the homology pushforward on $H_2$.
In cohomology this is $f_*:H^2(C^{(2)},\mathbb Z)\xrightarrow{\sim}H^{2n-2}(C^{(n)},\mathbb Z)$ with the Tate shift $(n-2,n-2)$.
By Lefschetz $(1,1)$ on the surface, the preimage of every integral Hodge class is a divisor class [17].
Its pushforward is an algebraic one-cycle. For related Jacobian one-cycle questions see [4, 17].

For $C^{(i)}$ the degrees $2p$ with $p=0,1,i-1,i$ are therefore covered by the fundamental class, divisors, one-cycles and points.
Let $p=k-s$ with $0\le p\le i$ and $i\le s\le D-2i$.
If $k\le5$ and $p\ge2$, then $i\le s\le k-2\le3$, so all $p$ are covered.
If $c=D-k\le5$, then $p\ge2i-c$ and hence $i-p\le c-i$.
When $i-p\ge2$ this forces $i\le3$, with all $p$ covered again.
The other cases are within the indicated divisor or one-cycle bounds. This proves Theorem 1.

## 3. All curves in low genus

**Theorem 2.** For $g=2,3,4$ the integral Hodge conjecture on $N_g$ holds in every degree for every $C$.
For $g=5$ it holds in all degrees except possibly $H^{12}(N_5,\mathbb Z)$, where it suffices to prove the algebraicity of $u_4^*\operatorname{Hdg}^4(J(C),\mathbb Z)$ on $C^{(4)}$.
The rational Hodge conjecture on $N_5$ holds in every degree for every $C$.

Indeed, $D-5\le 6$ for $g\le4$, so the two ranges of Theorem 1 cover all degrees.
At $g=5$, $D=12$ and only $k=6$ is left.
An uncovered term requires $i=4$ and $2\le p\le i-2$, hence $(i,s,p)=(4,4,2)$.
With $u_n:C^{(n)}\to J(C)$ the Abel–Jacobi map based at $p_0$ and $\eta$ the point divisor class, Macdonald's basis gives
$$
H^4(C^{(4)},\mathbb Z)
=\mathbb Z\eta^2\ \oplus\ \eta\,u_4^*H^2(J(C),\mathbb Z)\ \oplus\ u_4^*H^4(J(C),\mathbb Z).
$$
Each summand, after the indicated Tate shift, is an integral Hodge substructure.
The first two have algebraic Hodge classes by the point divisor and Lefschetz $(1,1)$ on $J(C)$.
This proves the reduction, a sufficient criterion for the middle degree.

More generally, the degree-$2k$ basis in [10] groups by exterior length to give a direct sum of Hodge substructures $\eta^{k-r}u_n^*H^{2r}(J(C),\mathbb Q)$ for $0\le r\le\min(k,n-k,g)$.
Thus RHC for $J(C)$ implies RHC for every $C^{(n)}$ and then for $N_g$.
For abelian fivefolds, [13, Theorem (0.2) and §2] gives generation by divisor classes and pullbacks of Weil classes from abelian fourfolds.
In the exceptional product cases (e) and (f) the Weil classes come from the fourfold quotients described there, and in case (g) divisors suffice.
In the remaining cases the elementary factors have divisor-generated rings or reduce to the fourfold case.
Markman's Corollary 1.6.1 [12] proves algebraicity of the required rational fourfold classes for every Weil discriminant.
These classes and their pullbacks suffice for RHC on a fivefold. This proves the last assertion.

## 4. Macdonald's basis and curves with full symplectic Hodge group

**Theorem 3.** If $\operatorname{Hg}(J(C))=\operatorname{Sp}(H^1(C,\mathbb Q))$, all integral Hodge classes on $C^{(n)}$ and $N_g$ are algebraic for every $n\ge1$ and $g\ge2$.
The symmetric-product classes have the integral generators given below by point divisors and Brill–Noether cycles.
The genus-$2$ through genus-$7$ curves in Table 3 have full symplectic Hodge group.

### 4.1. The integral basis and the disjointness pairing

Take a symplectic basis of $H^1(C,\mathbb Z)$ and write $\xi_j,\xi'_j$ for its pullbacks and $\sigma_j=\xi_j\xi'_j$.
Macdonald's additive basis in degree $2k$ consists of [10]
$$
\xi_I\xi'_J\sigma_K\eta^q,\qquad I,J,K\ \text{pairwise disjoint},\quad
|I|+|J|+2|K|+2q=2k,\quad |I|+|J|+2|K|+q\le n.
$$
The sign-change group independently negates each pair $\xi_j,\xi'_j$, fixing $\eta$.
The block it fixes has $I=J=\varnothing$ and basis $e_K=\sigma_K\eta^{k-|K|}$ for $|K|\le R=\min(k,n-k,g)$.
The complementary degree has the same index set.
A repeated index in $K,L$ gives zero by exteriority. Otherwise the top product integrates to one.
Indeed, after pulling back to $C^n$ the degree-one generators are sums over factors and $\eta$ is the sum of point classes.
Each symplectic pair in a contributing term occupies a single factor.
Different pairs occupy distinct factors, and the remaining factors are occupied by the point classes.
For $a$ distinct pairs there are $n!/(n-a)!$ assignments and $(n-a)!$ orders for point classes.
The quotient map has degree $n!$, so the top intersection is one.

Ordered by increasing cardinality, the lattice of subsets of size at most $R$ has the inclusion matrix $U_{K,S}=\mathbf1_{S\subseteq K}$, which is unit lower triangular.
In complementary degrees the disjointness pairing is
$$
M_{K,L}=\sum_{S\subseteq K\cap L}(-1)^{|S|}
=\mathbf1_{K\cap L=\varnothing},\qquad
M=U\operatorname{diag}((-1)^{|S|})U^{\mathsf T}.
$$
In particular $\det M=\prod_{j=0}^R(-1)^{j\binom gj}$.
For a block with singleton sets $I,J$, a nonzero complementary product requires precisely the opposite singletons $J,I$.
After pairing these singleton generators, the same disjointness argument works on the $g-|I|-|J|$ remaining indices, with cutoff $\min(k-a,n-k-a,g-2a)$ where $2a=|I|+|J|$.
The sign from the singleton factors is independent of $K,L$, so these paired blocks are also unimodular.

### 4.2. Integral invariants and their cycles

The Hodge group acts on the exterior factors of the Macdonald decomposition and fixes $\eta$.
It acts on $H^{2k}$ via its natural action on degree one because the relations are symplectic invariant and the summands by exterior length are Hodge substructures.
For full Hodge group the class of type $(k,k)$ is fixed by the symplectic group, hence by the sign changes and simultaneous permutations of the symplectic pairs.
The first action removes singleton terms from its integral basis expansion, and the second identifies the coefficients at subsets of equal size.
Thus every integral Hodge class is an integral combination of
$$
v_r=\eta^{k-r}e_r(\sigma_1,\ldots,\sigma_g)
=\eta^{k-r}u_n^*[W_{g-r}(C)],\qquad 0\le r\le R,
$$
where $e_r$ is the elementary symmetric polynomial and $W_{g-r}$ is the image of $C^{(g-r)}$ in $J(C)$.
The last identity is Poincaré's formula for the effective minimal class $[W_{g-r}]=\Theta^r/r!$ [10].
Conversely these classes are fixed by the full symplectic group since the polarization class is.
The class $\eta$ comes from $C^{(n-1)}$ with an added point and the Abel–Jacobi pullback is the Chow pullback for a morphism between smooth varieties [6].
Consequently the displayed generators are integral algebraic classes.
Theorem 1 then gives integral cycles on $N_g$ by composing the symmetric-product correspondences with $\pi_*$.
These cycles span the integral Hodge lattice with index one.

For very general curves the symplectic Hodge group is full.
One way to see this is to trivialize the rational tensor local systems on the marked cover of the moduli space.
For each rational weight-zero tensor, its locus of type $(0,0)$ is either proper or the entire cover, by the holomorphic Hodge filtration and reality of the tensor.
There are countably many rational tensors, so a generic fiber has precisely the persistent Hodge tensors.
In each tensor space the persistent integral tensors form a lattice with positive definite polarization, since they have type $(0,0)$.
Monodromy has finite image on that lattice, and the symplectic monodromy is Zariski dense and connected in its closure.
It fixes all persistent tensors. The characterization of the Hodge group by tensors [5] now gives the assertion.

### 4.3. Arithmetic curves

For each polynomial in Table 3 the three primes are odd and do not divide the discriminant.
The factorizations at the first two primes exhibit a full cycle and a cycle fixing one point and permuting all other points.
The Galois group is transitive from the first cycle, and the stabilizer of the fixed point is transitive on the other roots from the second.
It is therefore doubly transitive.
The odd least common multiple of the odd parts at the third prime kills the odd cycles and preserves the two-cycle.
Conjugations produce all transpositions, so the group is $S_{2g+1}$.
Zarhin's theorem [19] gives geometric endomorphism ring $\mathbb Z$ for the Jacobian.

At $q=3$, the reduction is $x^2h(x)$ with $h(0)\ne0$ and $h$ squarefree.
Over the algebraic closure of the residue field the curve is irreducible since $h$ has odd degree and is squarefree, and the only affine singularity, at $(0,0)$, is a node.
The chart at infinity uses $u=1/x$ and $v=y/x^{g+1}$, with equation $v^2=u(1+\cdots)$, and is smooth at infinity.
At the node the constant coefficient has valuation one, and the defining equation is outside the square of the ambient maximal ideal $(q,x,y)$.
It thus cuts out a regular local ring. The special fiber has irreducible normalization and one node, so its dual graph has first Betti number one.
The connected Picard group of the nodal fiber is an extension of the Jacobian of its normalization by a one-dimensional torus, as follows by gluing the two fibers at the points over the node.
The Jacobian has semistable reduction of toric rank one after splitting the node.
Together with the endomorphism ring, this verifies Hall's hypotheses [7], giving full $\operatorname{GSp}$ image modulo all sufficiently large primes $\ell$.

For clarity, the passage to the Hodge group uses the following lifting argument.
The closed commutator of the $\ell$-adic image lies in $\operatorname{Sp}(\mathbb Z_\ell)$ and surjects onto $\operatorname{Sp}(\mathbb F_\ell)$ for sufficiently large $\ell$.
The latter group is generated by transvections, each of which is obtained as a commutator with a symplectic element scaling its direction by a scalar whose square differs from one.
A lift of a transvection can be written $(1+N)(1+\ell B)$ with $N^2=0$ for an integral lift of the direction and transvection parameter.
Its $\ell$-th power is $1+\ell N\bmod\ell^2$ for $\ell\ge5$.
Indeed the correction term is a sum over the conjugates of $B$ by $(1+N)^j$, whose coefficients are polynomials of degree at most two in $j$ and sum to zero modulo $\ell$.
The matrices $N$ span the symplectic Lie algebra over $\mathbb F_\ell$: under the symplectic identification with symmetric tensors they are the squares of vectors, which span in odd characteristic.
Thus the closed subgroup surjects on the first congruence quotient. Raising to the $\ell$-th power transports each such elementary quotient to the next.
Completeness gives the full congruence kernel and therefore $\operatorname{Sp}(\mathbb Z_\ell)$.
Deligne's absoluteness of Hodge tensors for abelian varieties [5] places the connected algebraic $\ell$-adic monodromy group inside the Mumford–Tate group after base change.
Its derived symplectic subgroup is then contained in the Hodge group, which already preserves the polarization.
This proves Theorem 3 for the certified curves.

## 5. Discriminants and tautological indices

**Theorem 4.** In complementary degrees, the absolute determinant on the full symplectic invariant lattices of $N_g$ is given for every $g$ by the multiplicative recursion below.
It is the integral Hodge discriminant when the Jacobian has full symplectic Hodge group.
Table 2 gives the Smith forms and index products of the three specified integral tautological rings in the invariant lattices for genera two through five.

### 5.1. The orbit-sum pairing

The orbit sum $v_r=\sum_{|K|=r}e_K$ in the Macdonald basis pairs with $v_s$ in the other degree by
$G_{r,s}=\binom gr\binom{g-r}s$.
For each fixed $S$ of size $j$, summing $U_{K,S}$ over $|K|=r$ gives $T_{r,j}=\binom{g-j}{r-j}$, with a zero entry for $r<j$.
The Boolean factorization hence gives
$$
G=T\operatorname{diag}\bigl((-1)^j\binom gj\bigr)_{j=0}^R T^{\mathsf T},\qquad
\det G=(-1)^{\binom{R+1}{2}}\prod_{j=0}^R\binom gj.
$$
Here $\det T=1$. This argument holds for every $0\le R\le g$, including empty-subset degree.
The orbit sums are the full integral symplectic invariant basis by the proof of Theorem 3, whether or not the fiber has full Hodge group.
Thus the symmetric-product discriminant in codimension $p$ is $\prod_{j=0}^{\min(p,i-p,g)}\binom gj$ on $C^{(i)}$, with the value one for degrees outside the range.

### 5.2. Multiplicativity on the integral invariant lattices

Use the monodromy over the family of pointed curves with determinant chosen as $\mathcal O_C(dp_0)$.
The mapping class group of the pointed curve acts on $H^1(C,\mathbb Z)$ through the full integral symplectic group, generated by the transvections induced by Dehn twists.
All relative Chow correspondences used in the wall formulas are compatible with this family, as are the relative hyperplane and normal bundle classes.
Changing determinant on the fiber by tensoring identifies the resulting moduli with $N_g$ for any odd determinant.
The two projective bundles on the centers come from the universal divisor. The pair spaces and their common blowups are relative constructions [16].
The universal bundle in the final projective-bundle construction can be normalized relatively.
On the stack of stable bundles the determinant of cohomology and the determinant at $p_0$ have scalar weights $\chi(E)$ and $2$.
Since $\chi(E)$ is odd, their powers give a line of weight one. Twisting by its inverse gives a bundle of weight zero and descends it.
In particular the relative hyperplane class and the Chern classes needed in the projective bundle formula are monodromy invariant.

The kernel of the action on $H^1(C,\mathbb Z)$ acts trivially on the symmetric products by Macdonald's presentation.
The initial pair space has trivial action on its hyperplane powers.
The equivariant integral flip isomorphisms in §2.2 and the projective bundle formula then show that the action on all pair spaces, and on $N_g$, factors through the symplectic group $G_{\mathrm{mon}}=\operatorname{Sp}_{2g}(\mathbb Z)$.
In rational cohomology this action comes from algebraic symplectic representations: at each flip the realizations are related by direct sums of symmetric-product representations, and a monodromy-equivariant projection onto a summand is equivariant for the rational symplectic action by density.
The projective bundle decomposition gives the same conclusion for $N_g$.
The invariants have a nondegenerate rational pairing since the Poincaré pairing is perfect and the rational representations of the symplectic group are semisimple.
Write $\Delta_{X,k}$ for the absolute complementary pairing determinant on the integral invariants, with value one on zero lattices.

For a projective bundle $\rho:\mathbb P_X(V)\to X$ of rank $r$, the projective bundle decomposition is integral and equivariant, and hence remains a direct sum on invariants.
If the left and right blocks have exponents $j,j'$ in the hyperplane class, their pairings vanish for $j+j'<r-1$.
For $j+j'=r-1$, $\rho_*\xi^{r-1}=1$ gives the pairing of the corresponding base summands.
After reversing the column block order the matrix is block triangular and its diagonal blocks are square complementary pairings on the base.
Thus
$$
\Delta_{\mathbb P_X(V),k}=\prod_{j=0}^{r-1}\Delta_{X,k-j}.
$$
For a blowup $\mu:\widetilde X=\operatorname{Bl}_Z X\to X$ of codimension $c$, let $\lambda=c_1(\mathcal O_{\mathbb P(N_{Z/X})}(1))$.
The integral equivariant decomposition consists of $\mu^*$ and the exceptional blocks $j_*(\lambda^{a-1}p^*(-))$, $1\le a<c$.
The exceptional blocks are orthogonal to $\mu^*$ because $a-1<c-1$. The base block pairs as on $X$ by $\mu_*\mu^*=1$.
Two exceptional classes with exponents $a-1$ and $b-1$ pair through $-\lambda^{a+b-1}$ by self-intersection.
They give zero for $a+b<c$ and minus the complementary pairing on $Z$ for $a+b=c$.
Again the reversed block order gives a triangular matrix, so
$$
\Delta_{\widetilde X,k}=\Delta_{X,k}\prod_{a=1}^{c-1}\Delta_{Z,k-a}.
$$
These calculations require only invariance of the bundle data and the integral direct-sum decompositions [6, 11].

Now set $d=4g-3$. For a stable $E$ every line quotient has degree at least $2g-1$.
A nonzero homomorphism $E\to K_C$ would give a line quotient of degree at most $2g-2$.
Serre duality and Riemann–Roch give $h^1(E)=0$ and $h^0(E)=2g-1$, so $M_{2g-2}$ is $\mathbb P_{N_g}(\mathcal V)$ for $\mathcal V=\pi_{N*}\mathcal E$, where $\pi_N:C\times N_g\to N_g$.
For the two blowups at wall $i$, the powers of the symmetric-product determinants come from the $m$ and $l$ projective-bundle powers and the $l-1$ and $m-1$ exceptional shifts, respectively.
If $P_r(t)=1+\cdots+t^{r-1}$, the difference of their multiplicity polynomials is
$$
P_m(t)(P_l(t)-1)-P_l(t)(P_m(t)-1)=P_l(t)-P_m(t).
$$
Consequently, with $m=i$, $l=5g-4-2i$, the change in $\Delta_{M_i,k}$ across the wall multiplies the previous value by
$$
\prod_{s=\min(m,l)}^{\max(m,l)-1}
\Delta_{C^{(i)},k-s}^{\operatorname{sgn}(l-m)}.
$$
This includes the reversed flips and an empty product at equal rank.
Start at the projective space with all discriminants one. The final projective bundle formula determines $\Delta_{g,k}=\Delta_{N_g,k}$ in ascending order from $\prod_{j=0}^{2g-2}\Delta_{g,k-j}=\Delta_{M_{2g-2},k}$.
This proves the recursion over the integers in every genus.

On the symmetric products, the exterior decomposition gives the rational Hodge group action compatible with the rational symplectic action.
Every correspondence in the flip proof and projective-bundle formulas preserves Hodge structures after its Tate shift.
Their equivariant decompositions show that, when $\operatorname{Hg}(J(C))$ is full, the fixed rational subspaces are exactly the Tate subspaces of Hodge classes.
Intersecting with the integral cohomology gives equality of the integral lattices.
For a smaller Hodge group, $\Delta_{g,k}$ here still refers to the symplectic invariant lattice. Additional Hodge classes on such a fiber may change the discriminant of its full Hodge lattice.

### 5.3. Integral generators and exact index products

Use the universal-bundle normalization and signs of the intersection formula [15, 18], with $\alpha=c_1(\mathcal E_{p_0})$ and $\beta=\alpha^2-4c_2(\mathcal E_{p_0})$.
The degree-three Künneth classes $\psi_j,\psi'_j$ of the universal characteristic class in this normalization are integral [14, 15].
One has $\gamma=-2\sum_{j=1}^g\psi_j\psi'_j$ in a symplectic basis.
In the torsion-free ring their squares vanish by odd degree, so the divided powers $\delta_p=(\gamma/2)^p/p!$ are signed elementary symmetric sums of integral classes.
They are symplectic invariant, as are $\alpha$, $\beta$, the universal restriction Chern class, and the tangent classes.
These statements give inclusions of integral lattices for the nested rings
$$
R_{\mathrm{raw}}=\mathbb Z[\alpha,\beta,\gamma],\qquad
R_{\mathrm{Chern}}=\mathbb Z[\alpha,c_2(\mathcal E_{p_0}),\delta_p],\qquad
R_{\mathrm{Chern}+T}=\mathbb Z[\alpha,c_2(\mathcal E_{p_0}),\delta_p,c_j(TN_g)].
$$
By the presentation due to Zagier, with the invariant-ring formulation in [8, 18], the rational invariant ring is generated by $\alpha,\beta,\gamma$ with relations $R_g,R_{g+1},R_{g+2}$.
In the chosen convention $R_0=1$, $R_1=\alpha$ and $R_{r+1}=\alpha R_r+r^2\beta R_{r-1}+2r(r-1)\gamma R_{r-2}$.
The three rings therefore have full rank in each invariant degree.
The regular sequence of relations gives Hilbert series $\prod_{j=0}^2(1-t^{g+j})/(1-t^{j+1})$ and total rank $\binom{g+2}{3}$ by specialization at $t=1$.

In top degree, for $a+2b+3c=D$ and $u=g-1-b-c\ge0$, the Bernoulli pairing formula of [15, 18] in these signs is
$$
\int_{N_g}\alpha^a\beta^b\gamma^c
=(-1)^{b+u+1}\frac{g!\,a!}{(g-c)!\,(2u)!}\,
2^{2g-2-c}(2^{2u}-2)B_{2u}.
$$
The value is zero when $u<0$. Here $B_m$ is defined by $x/(e^x-1)=\sum_m B_m x^m/m!$.
This specifies every product pairing of polynomials of complementary degrees.

The tangent bundle is $R^1\pi_{N*}\operatorname{End}_0(\mathcal E)$ by stability and deformation theory.
For Grothendieck–Riemann–Roch let the formal roots of the traceless endomorphism bundle be $0,z,-z$.
In curve-first Künneth order write $z^2=\beta-4\psi-2\alpha[\mathrm{pt}]$, where $\psi^2=\gamma[\mathrm{pt}]$ in these signs.
In $(z^2)^j$ the component along $[\mathrm{pt}]$ is $-2j\alpha\beta^{j-1}+16\binom j2\gamma\beta^{j-2}$.
Multiplying by $\operatorname{td}(C)=1+(1-g)[\mathrm{pt}]$ and pushing forward with the negative sign from $R^1$ gives tangent power sums
$$
s_{2j}=2(g-1)\beta^j,\qquad
s_{2j-1}=2\alpha\beta^{j-1}-8(j-1)\gamma\beta^{j-2}.
$$
For $j=1$ the last term is omitted. Newton's identities give $r c_r=\sum_{j=1}^r(-1)^{j-1}c_{r-j}s_j$.
The power sums give $c_1=2\alpha$ and, on forming the Pontryagin series, $p(TN_g)=(1+\beta)^{2g-2}$, recovering Newstead's formulas [14].
Indeed the logarithm of the Pontryagin series is $\sum_{j\ge1}(-1)^{j-1}s_{2j}/j$ by taking the squares of the roots.
The odd part of $\log(x/(1-e^{-x}))$ is $x/2$, and the remaining part is even. The resulting Todd class is
$$
\operatorname{td}(N_g)=e^\alpha
\left(\frac{\sqrt\beta/2}{\sinh(\sqrt\beta/2)}\right)^{2g-2}.
$$
These series are expanded in the graded ring, with rational coefficients. The Chern classes themselves are integral.

For each ring and degree, the verifier generates products of ring generators with the previous integral bases of matching degree.
It evaluates these products on all raw monomials in the complementary degree.
The evaluation map is injective on the rational invariant ring because the rational invariants pair perfectly and the raw monomials span.
Integer Euclidean row operations on the evaluations, carried along on their polynomials, replace the generated row lattice with a basis.
It then pairs the two integral bases using the top-degree formula and diagonalizes the resulting matrix by presentation-preserving integer row and column operations.
A pivot becomes a divisor of every trailing entry by Euclidean reduction: if the cleared pivot fails to divide an entry, add its row to the pivot row and reduce the pivot by the resulting residue.
Each nonzero residue decreases the absolute pivot. Induction supplies the Smith form with successive entries dividing one another.

Let $A_k$ be the pairing matrix of bases of the two ambient invariant lattices and $B_k,B_{D-k}$ the integer inclusions of the ring bases.
The pairing of the ring bases has matrix $P=B_k^{\mathsf T}A_kB_{D-k}$.
Taking absolute determinants proves
$$
\frac{|\det P|}{\Delta_{g,k}}=[H^{2k}(N_g,\mathbb Z)^{G_{\mathrm{mon}}}:R^k]\,[H^{2D-2k}(N_g,\mathbb Z)^{G_{\mathrm{mon}}}:R^{D-k}].
$$
When $k=D-k$ this product is the square of the single index.
Table 2 shows, for $g=4$, $k=3$, the change from $384$ to $128$ after adjoining the tangent classes.
For $g=5$, $k=6$, the single index drops from $768=3\cdot2^8$ to $256=2^8$.
In the middle degree the raw indices for genera $3$ and $5$ are $8$ and $1572864=3\cdot2^{19}$, while the enlarged ring still has indices $2$ and $256$.
These are indices in the invariant lattice. On the full-Hodge-group locus Theorem 3 supplies integral cycles spanning that lattice with index one.

## 6. Exact data and verification

The Hodge polynomial in [3] can be written
$$
H(N_g;u,v)=
\frac{(1+u^2v)^g(1+uv^2)^g-(uv)^g(1+u)^g(1+v)^g}
{(1-uv)(1-u^2v^2)}.
$$
To get the total Betti number, substitute $u=v=t$ and expand at $t=1$.
The constant and linear terms of the numerator cancel. Its quadratic coefficient is $2g4^g$ and the denominator has quadratic coefficient $8$, yielding $g4^{g-1}$.
The even Hodge level is $2\lfloor(g-1)/2\rfloor$.
The upper bound follows from the degree-$2g-1$ decomposition, since $i\le g-1$, the highest difference on $C^{(i)}$ is $i$, and the difference in even degree is even.
For $m=2\lfloor(g-1)/2\rfloor$, the coefficient of $u^{2m}v^m$ in the displayed polynomial is $\binom gm$.
Indeed the first numerator term at difference $m$ has smallest second exponent $m$ and the second numerator term has second exponent at least $g$.
The denominator inverse only increases the two exponents together.
This gives the matching lower bound and unbounded even Hodge level in Theorem 3.

**Table 1. Hodge census and invariant discriminants.** The discriminant list runs from codimension zero to $D$. The last row records the additional genus-eight census.

| $g$ | Total Betti | Even Hodge level | Hodge witness | Invariant rank (total) | $\Delta_{g,k}$ |
| ---: | ---: | ---: | --- | ---: | --- |
| 2 | 8 | 0 | $h^{1,1}=1$ (diagonal) | 4 | [1, 1, 1, 1] |
| 3 | 48 | 2 | $h^{4,2}=3$ | 10 | [1, 1, 1, 3, 1, 1, 1] |
| 4 | 256 | 2 | $h^{5,3}=6$ | 20 | [1, 1, 1, 4, 4, 4, 4, 1, 1, 1] |
| 5 | 1280 | 4 | $h^{8,4}=5$ | 35 | [1, 1, 1, 5, 5, 25, 50, 25, 5, 5, 1, 1, 1] |
| 6 | 6144 | 4 | $h^{9,5}=15$ | 56 | [1, 1, 1, 6, 6, 36, 540, 540, 540, 540, 36, 6, 6, 1, 1, 1] |
| 7 | 28672 | 6 | $h^{12,6}=7$ | 84 | [1, 1, 1, 7, 7, 49, 1029, 7203, 21609, 252105, 21609, 7203, 1029, 49, 7, 7, 1, 1, 1] |
| 8 | 131072 | 6 | $h^{13,7}=28$ | 120 | — |

**Table 2. Smith forms and index products.** Each cell is a Smith diagonal followed by the index product and, in the middle degree, the single index. The row for $D-k$ has the same data by transposition.

| $g$ | $k$ | $R_{\mathrm{raw}}$ | $R_{\mathrm{Chern}}$ | $R_{\mathrm{Chern}+T}$ |
| ---: | ---: | --- | --- | --- |
| 2 | 0 | [4] / 4 | [2] / 2 | [2] / 2 |
| 2 | 1 | [4] / 4 | [2] / 2 | [2] / 2 |
| 3 | 0 | [8] / 8 | [1] / 1 | [1] / 1 |
| 3 | 1 | [8] / 8 | [2] / 2 | [2] / 2 |
| 3 | 2 | [8, 32] / 256 | [2, 8] / 16 | [2, 8] / 16 |
| 3 | 3 | [8, 24] / 64 / **8** | [2, 6] / 4 / **2** | [2, 6] / 4 / **2** |
| 4 | 0 | [64] / 64 | [4] / 4 | [4] / 4 |
| 4 | 1 | [64] / 64 | [4] / 4 | [4] / 4 |
| 4 | 2 | [64, 128] / 8192 | [4, 16] / 64 | [4, 16] / 64 |
| 4 | 3 | [64, 64, 384] / 393216 | [4, 8, 48] / 384 | [4, 8, 16] / 128 |
| 4 | 4 | [64, 128, 128] / 262144 | [8, 16, 16] / 512 | [8, 16, 16] / 512 |
| 5 | 0 | [128] / 128 | [1] / 1 | [1] / 1 |
| 5 | 1 | [128] / 128 | [4] / 4 | [4] / 4 |
| 5 | 2 | [128, 256] / 32768 | [4, 16] / 64 | [4, 16] / 64 |
| 5 | 3 | [128, 128, 3840] / 12582912 | [4, 4, 240] / 768 | [4, 4, 80] / 256 |
| 5 | 4 | [128, 256, 256, 30720] / 51539607552 | [4, 16, 16, 960] / 196608 | [4, 16, 16, 320] / 65536 |
| 5 | 5 | [128, 256, 1280, 3840] / 6442450944 | [4, 16, 80, 240] / 49152 | [4, 16, 80, 80] / 16384 |
| 5 | 6 | [128, 128, 256, 3840, 7680] / 2473901162496 / **1572864** | [2, 8, 16, 240, 480] / 589824 / **768** | [2, 8, 16, 80, 160] / 65536 / **256** |

**Table 3. Certified arithmetic curves.** The polynomials are expanded from the exact coefficient arrays in the report. Each prime is followed by the complete factor degree list.

| $g$ | $f_g(x)$ | Full cycle | Cycle fixing one point | Transposition witness | $q$ / $v_q(\operatorname{disc}(f_g))$ | $D$ / even level |
| ---: | --- | --- | --- | --- | ---: | ---: |
| 2 | $x^{5}-4x^{4}-x^{3}-4x^{2}+3x-3$ | 5 [5] | 13 [1, 4] | 41 [2, 3] | 3 / 1 | 3 / 0 |
| 3 | $x^{7}-4x^{6}-2x^{5}+x^{4}+5x^{3}+5x^{2}+3$ | 13 [7] | 11 [1, 6] | 5 [2, 5] | 3 / 1 | 6 / 2 |
| 4 | $x^{9}-2x^{8}-x^{7}+2x^{6}-5x^{5}+4x^{4}+x^{3}+4x^{2}-3x+3$ | 67 [9] | 7 [1, 8] | 13 [2, 7] | 3 / 1 | 9 / 2 |
| 5 | $x^{11}-2x^{10}+5x^{9}+x^{8}-5x^{7}+3x^{6}+5x^{5}-5x^{4}-5x^{3}-5x^{2}-3$ | 89 [11] | 61 [1, 10] | 17 [2, 9] | 3 / 1 | 12 / 4 |
| 6 | $x^{13}+3x^{12}-4x^{10}-x^{9}+5x^{8}-3x^{7}-4x^{6}+5x^{5}+3x^{4}+x^{3}-5x^{2}+3$ | 5 [13] | 17 [1, 12] | 109 [2, 11] | 3 / 1 | 15 / 4 |
| 7 | $x^{15}+2x^{14}-5x^{13}+2x^{12}+x^{10}+3x^{9}-3x^{8}-4x^{7}+3x^{6}+5x^{5}+2x^{4}-4x^{3}+2x^{2}-3$ | 41 [15] | 71 [1, 14] | 107 [2, 13] | 3 / 1 | 18 / 6 |

### Scope and verification

The all-curve degree range, the motivic comparison, the full-Hodge-group theorem, and the discriminant recursion have all-genus proofs.
The supplement is a separate finite exact computation with 4,998/4,998 checks passed.
Its tests include the Hodge census, both signed wall identities, Macdonald determinant identities and the degree bounds.
On the intersection side it evaluates the Zagier relations on complementary monomials and checks ranks and exact projective bundle division.
At levels $0,1,2,3,5$ it compares Hirzebruch–Riemann–Roch using the Todd class with the Verlinde sum [15, 16].
The small-level sine squares lie in the rationals or the quadratic fields used by the verifier, so the comparison uses rational pairs with exact quadratic multiplication.
It also verifies the Chern and Pontryagin identities, the Todd identity in the ring, $c(TN_2)=1+2\alpha+3\alpha^2$, and the vanishing topological Euler characteristic in the tested tangent cases.
It then computes Smith forms and certifies the six seed-one curves using resultants, reductions and finite-field polynomial gcds.
The JSON contains exact input and result records for these checks. The archive README specifies the reproducibility comparison.

## References
- [1] M. F. Atiyah and R. Bott, *The Yang–Mills equations over Riemann surfaces*, Philos. Trans. Roy. Soc. London Ser. A **308** (1983), no. 1505, 523–615.
- [2] S. del Baño, *On the Chow motive of some moduli spaces*, J. Reine Angew. Math. **532** (2001), 105–132.
- [3] S. del Baño, *On the motive of moduli spaces of rank two vector bundles over a curve*, Compositio Math. **131** (2002), no. 1, 1–30.
- [4] T. Beckmann and O. de Gaay Fortman, *Integral Fourier transforms and the integral Hodge conjecture for one-cycles on abelian varieties*, Compositio Math. **159** (2023), no. 6, 1188–1213.
- [5] P. Deligne, *Hodge cycles on abelian varieties* (notes by J. S. Milne), in *Hodge Cycles, Motives, and Shimura Varieties*, Lecture Notes in Math., Vol. 900, Springer-Verlag, Berlin, 1982, pp. 9–100.
- [6] W. Fulton, *Intersection Theory*, 2nd ed., Ergebnisse der Mathematik und ihrer Grenzgebiete (3), Vol. 2, Springer-Verlag, Berlin, 1998.
- [7] C. Hall (with an appendix by E. Kowalski), *An open-image theorem for a general class of abelian varieties*, Bull. Lond. Math. Soc. **43** (2011), no. 4, 703–711.
- [8] A. D. King and P. E. Newstead, *On the cohomology ring of the moduli space of rank 2 vector bundles on a curve*, Topology **37** (1998), no. 2, 407–418.
- [9] K.-S. Lee, *Remarks on motives of moduli spaces of rank 2 vector bundles on curves*, arXiv:1806.11101 (2018).
- [10] I. G. Macdonald, *Symmetric products of an algebraic curve*, Topology **1** (1962), no. 4, 319–343.
- [11] Yu. I. Manin, *Correspondences, motifs and monoidal transformations*, Math. USSR-Sb. **6** (1968), no. 4, 439–470.
- [12] E. Markman, *Cycles on abelian $2n$-folds of Weil type from secant sheaves on abelian $n$-folds*, arXiv:2502.03415 (2025).
- [13] B. J. J. Moonen and Yu. G. Zarhin, *Hodge classes on abelian varieties of low dimension*, Math. Ann. **315** (1999), 711–733.
- [14] P. E. Newstead, *Characteristic classes of stable bundles of rank 2 over an algebraic curve*, Trans. Amer. Math. Soc. **169** (1972), 337–345.
- [15] M. Thaddeus, *Conformal field theory and the cohomology of the moduli space of stable bundles*, J. Differential Geom. **35** (1992), no. 1, 131–149.
- [16] M. Thaddeus, *Stable pairs, linear systems and the Verlinde formula*, Invent. Math. **117** (1994), no. 2, 317–354.
- [17] C. Voisin, *Hodge Theory and Complex Algebraic Geometry, I* & *II*, Cambridge Studies in Advanced Mathematics, Vols. 76–77, Cambridge University Press, Cambridge, 2002–2003.
- [18] D. Zagier, *On the cohomology of moduli spaces of rank two vector bundles over curves*, in *The Moduli Space of Curves* (Texel Island, 1994), Progr. Math., Vol. 129, Birkhäuser, Boston, 1995, pp. 533–563.
- [19] Yu. G. Zarhin, *Hyperelliptic Jacobians without complex multiplication*, Math. Res. Lett. **7** (2000), no. 1, 123–132.
