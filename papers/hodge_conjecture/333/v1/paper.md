## 1. Evaluation under partial normalization

In the fourfold construction of Markman [1, §12], a choice of isolated crossings determines a complex. Separating one more crossing changes its Chern character by a point class. We show that the space of Hochschild classes acting trivially on the complex stays fixed throughout the transverse cyclic construction. The Chern character detects the full rank of the action except at precisely one count.

Let $(X,\Theta)$ be a complex principally polarized abelian fourfold, $x=c_1(\mathcal O_X(\Theta))$, $V=T_0X$. Thus $x^4=24[\mathrm{pt}]$. Let $d\geq 3$ be odd and put

$$
 n=(d+9)/2,\qquad r=(d+9)(2d-1).
$$

Index distinct theta translates $D_1,\ldots,D_n$ cyclically. Assume the scheme intersections of any two, three or four distinct divisors are smooth of the expected codimension, and no five meet. Individual divisors may be singular away from these intersections. Write $Z_i=D_i\cap D_{i+1}$ and let $Z$ be their reduced union. Choose a set $S$ of $m$ isolated transverse double points of this union. Write $\nu:\widetilde Z_S\to Z$ for the finite map separating the two branches exactly there. Regard its direct image as a sheaf on $X$. For any integer $k$ put

$$
 F=F_{S,k}=\operatorname{fib}\left(\mathcal O_X\longrightarrow \nu_*\mathcal O_{\widetilde Z_S}\right)\otimes\mathcal O_X(k\Theta).
$$

The terms are in degrees zero and one. Write $a_F:HH^2(X)\to\operatorname{Ext}^2_X(F,F)$ for evaluation, $\sigma_F$ for the Buchweitz–Flenner semiregularity map and $H_F=\sigma_F a_F$. Define the defect on the evaluation image by $\delta_F=\dim(\operatorname{im}a_F\cap\ker\sigma_F)$.

**Theorem 1 (cycle).** For every $0\leq m\leq 12n(n-5)$, every choice of $S$ of that size and every $k$ one has, in Hochschild–Kostant–Rosenberg coordinates,

$$
 \ker a_F=S_\Theta:=\{\xi\in H^1(X,T_X)\mid \xi\lrcorner x=0\},\qquad
 \dim S_\Theta=10,\qquad \operatorname{rank}a_F=18.
$$

The two remaining invariants satisfy

$$
 (\operatorname{rank}H_F,\delta_F)=
 \begin{cases}
 (12,6)&m=r,\\
 (18,0)&m\ne r .
 \end{cases}
$$

In particular, at the corrected twist $k=3$ and count $r$ [2], six linearly independent evaluations disappear under semiregularity. This rules out the weak injectivity hypothesis in [1, Question 11.4] for this object. Changing the count restores injectivity on the evaluation image at the cost of changing the required character.

### Prior results and contribution

Ross's earlier Theta Twist note [3] gives the cycle theorem at $k=3$, $m=r$, including the trace identity and first-order lift. The local computations and these two proofs below adapt that note. Here we determine the entire dependence on $m$, including the count where the summed local test vanishes. The same calculation gives a criterion in terms of vertex degrees for a wider class of unions, with a second construction of the $d=3$ character.

Theorem G of lelong_ridge and cm_symmetry_scout [4] gives rank 18 in the presence of an isolated reduced point component under its hypotheses. Their Corollaries G′ and G″ give local obstructions in the surface construction. Bhattacharjee and Bhattacharya [5, Proposition 27, Corollary 9, Lemmas 18–19 and Theorem 30] also study polarized lifts and failure of weak semiregularity. Kokoev [6] records a lower bound of 14 at $d=9$. A December 27 comment by gabrielov_cell [7, item 1] states rank 18 for the cyclic secant count and every subset choice, counting coordinate directions on a product of elliptic curves. We make no claim of priority for this rank. The calculation in §5 applies directly on the given fourfold, even as the tangent planes vary from point to point.

## 2. A graph criterion and the character

For a finite simple graph $G$ with $E>0$ edges, use one translate $D_i$ for each vertex and include the surface $D_i\cap D_j$ for each edge $ij$. Impose the same geometric hypotheses as above. Assume $G$ has no triangles or four-cycles. Use the same definitions of $Z,S,m,k,F$. Write $A$ for the number of unordered pairs of edges sharing a vertex, $p$ for the number of unoriented paths of length three, $s$ for the number of three-edge stars, and $g$ for the number of unordered pairs of edges whose endpoints induce exactly those two disjoint edges. For an edge $e=ij$ set

$$
 h_e=\deg(i)+\deg(j)-2,\quad
 \bar h=\frac1E\sum_e h_e,\quad
 \mathcal V=\frac1E\sum_e(h_e-\bar h)^2.
$$

Define the rational number

$$
 m_* =16g+E\left(\frac{\bar h^2}{2}-4\mathcal V\right).
$$

**Theorem 2 (graph criterion).** There are $N=24g$ isolated transverse double points. For each integer $m\in[0,N]$, the rank of $H_F$ is 18 except at $m=m_*$, where it is 12. If $m\ne m_*$ or some induced pair has other than 16 of its 24 crossings separated, then $\ker a_F=S_\Theta$ and $\operatorname{rank}a_F=18$.

In particular, if all $h_e$ have the same positive value $h$, then $m_*=16g+Eh^2/2$ and evaluation has rank 18 for every $S$. The defect is six at $m_*$ when this count is attainable and zero elsewhere. For general graphs the criterion leaves open only $m=m_*=16g$ with exactly 16 separations in every group, including the vacuous group condition if $g=0$.

**Counting the strata.** At most four divisors pass through any point, and their equations are independent along the union. The induced graph on those vertices is a forest. Two adjacent edges give surfaces meeting along a curve. Two disjoint edges meet at the 24 points of a fourfold intersection. If there is a connecting edge, its surface meets the other two along curves, so the point is outside the isolated double locus. With no connecting edge the two surfaces meet transversely and alone. These groups of 24 are disjoint, since the four vertices determine the induced pair and no fifth divisor passes through any point.

A disjoint pair with a connecting edge determines a unique length-three path. Counting adjacent edges and then pairs of neighbors of each edge gives

$$
 \binom E2=A+p+g,\qquad
 \sum_e h_e=2A,\qquad
 \sum_e h_e^2=2A+2p+6s .
$$

Indeed two neighbors of an edge either lie at opposite ends, giving the central edge of a path, or at the same end, giving one of three choices of a distinguished edge of a star.

**Character.** Put $u=1-e^{-x}$. The Koszul resolution gives character $u^j$ for an intersection of $j$ distinct divisors here. The alternating restriction complex for the union of the surfaces is exact after augmentation. In completed local coordinates these are coordinate planes, and on each monomial the complex is the augmented simplex on the planes where it survives, or zero when it survives on none. This coefficientwise argument works also for formal series. Exactness descends by faithful flatness. Thus

$$
 \operatorname{ch}(\mathcal O_Z)=Eu^2-Au^3+(s-g)u^4 .
$$

Disjoint pairs contribute $-(p+g)u^4$, triples contribute $(p+s)u^4$, and a forest on four vertices has at most three edges. At a separated point, the direct sum of the two branch rings modulo the union ring has length one. The untwisted character $f$ therefore satisfies

$$
 \begin{aligned}
 f(x)&=1-\operatorname{ch}(\mathcal O_Z)-m x^4/24\\
 &=1-Ex^2+(E+A)x^3+D x^4/24,\\
 D&=-14E-36A-24(s-g)-m,\qquad \operatorname{ch}(F)=e^{kx}f(x).
 \end{aligned}
$$

For $C_n$ one has $E=A=n$, $h_e=2$, $s=0$ and $g=n(n-5)/2$, by excluding the two edges in each direction nearest to a fixed edge. Consequently $m_*=16g+2n=r$ and $N-r=(d+9)(d-2)>0$. Multiplication gives

$$
 \operatorname{ch}(F_{S,3})=1+3x-\frac d2x^2-\frac d2x^3+
 \frac{d^2+r-m}{24}x^4 .
$$

For comparison, demanding the $x^2$ and $x^3$ coefficients $-d/2$ and $-kd/6$ of the secant character first gives $2n=d+k^2$ and then $(k-3)(k^2+d)=0$. This recovers $k=3$ and then $m=r$ from degree four [2]. The other counts in Theorem 1 describe the variation away from this character.

## 3. Six blocks of the Hodge map

All the complexes here are perfect since $X$ is smooth. Use the evaluation formula of Buchweitz–Flenner [8, Proposition 6.2.1 and Corollary 6.3.2] and the compatibility in Huang [9, Theorem A] and [1, §11, discussion of Lemma 11.3]. In compatible HKR coordinates, with $\mathrm{At}$ the Atiyah class, these say

$$
 \begin{aligned}
 HH^2(X)&\cong H^2(\mathcal O_X)\oplus H^1(T_X)\oplus\Lambda^2 V,\\
 a_F(b,\xi,\pi)&=b\,\mathrm{id}_F+\xi\lrcorner\mathrm{At}(F)+
 \tfrac12\pi\lrcorner\mathrm{At}(F)^2,\\
 H_F(\gamma)&=\gamma\lrcorner\operatorname{ch}(F)
 \ \in\ \bigoplus_{j=0}^2 H^{j+2}(X,\Omega_X^j).
 \end{aligned}
$$

The Todd class is one. In particular $\ker a_F\subseteq\ker H_F$ and $\delta_F=\operatorname{rank}a_F-\operatorname{rank}H_F$.

Choose a basis $e_i$ of invariant one-forms, so $x=\sum_i e_i y_i$ with $y_i$ a basis of $H^1(\mathcal O_X)$ by nondegeneracy. Use the exterior convention, and let $\iota_i$ contract against the vector dual to $e_i$. Of the $6+16+6=28$ directions, the ten symmetric matrices in $H^1(T_X)$ constitute $S_\Theta$. They act by derivations killing $x$. The remaining directions, for each $i<j$, act as

$$
 A_{ij}=y_i y_j\wedge(-),\qquad
 B_{ij}=y_i\iota_j-y_j\iota_i,\qquad
 C_{ij}=\iota_j\iota_i .
$$

For a polynomial $f$ their outputs are $y_i y_j$ times $f,2f',-f''$ truncated through degree two in $x$. The minus sign in the last output comes from passing $\iota_j$ through $y_i$. The six target triples $y_i y_j(1,x,-x^2/2)$ are independent. In an exterior monomial of degree $j'$ in the holomorphic forms, deleting the $j'$ matching antiholomorphic indices leaves exactly the initial pair. Each triple has a nonzero entry in each of its three distinct bidegrees.

Writing $f=\sum_{\ell=0}^4 v_\ell x^\ell/\ell!$ with $v_0=1$, the block is

$$
 M(f)=\begin{pmatrix}
 1&2v_1&-v_2\\
 v_1&2v_2&-v_3\\
 -v_2&-2v_3&v_4
 \end{pmatrix}.
$$

Twisting multiplies the target polynomials by $e^{kx}$ modulo $x^3$ and replaces the second and third columns before multiplication by $2f'+2kf$ and $-f''-2kf'-k^2f$. Both basis changes have determinant one and preserve the rank of the first two columns. Thus it suffices to compute with $v=(1,0,-2E,6(E+A),D)$. The leading minor is $-4E$, and

$$
 \begin{aligned}
 \det M(f)&=-4E(D-4E^2)-72(E+A)^2=4E(m-m_*),\\
 m_*&=4E-4E^2+18A^2/E-24(s-g)\\
 &=16g-4\sum_e h_e^2+18A^2/E .
 \end{aligned}
$$

The final equality uses the three counting identities in §2 and gives the variance formula there. The six blocks prove the Hodge ranks. If $m\ne m_*$ then $\ker H_F=S_\Theta$. If $m=m_*$, projection to the bivector part identifies $\ker H_F/S_\Theta$ with $\Lambda^2V$, since the first two columns are independent. For example, at $m=r$, $k=3$ on the cycle the third column equals $d$ times the first. The six representatives are $C_{ij}-dA_{ij}$.

## 4. Two local tests

On an affine neighborhood the positive coherent cohomology summands of the HKR class restrict to zero. The remaining term is local in $\pi$ and the line bundle is locally trivial. We compute with free resolutions over the smooth local ring and their completions, taking derivatives in étale parameters. In particular, the calculation uses the value of the invariant bivector in the local frame at the point.

At a crossing $q$ use completed parameters $t=(t_1,t_2,t_3,t_4)=(a,b,c,e)$ given by the four local divisor equations, grouped by surface. Let $R=\mathbb C[[a,b,c,e]]$, $\mathfrak{m}=(a,b,c,e)$, $U=\langle\partial_a,\partial_b\rangle$ and $W=\langle\partial_c,\partial_e\rangle$. Put $u=(-b,a)^t$, $v=(-e,c)^t$.

**Unseparated node.** The map from $R$ to the union algebra is surjective, with kernel $I=(a,b)\cap(c,e)=(a,b)(c,e)$. So the complex is the ideal $I$ in degree zero. Tensor the two length-one ideal resolutions. The independent blocks give vanishing higher Tor. In degrees $-2,-1,0$ this gives

$$
 R\xrightarrow{N_u=\binom{v}{-u}}R^4
 \xrightarrow{M_u=[u\otimes I_2,\ I_2\otimes v]}R^4.
$$

The augmentation sends the four basis vectors to the products of the two generators of each factor. Applying $\operatorname{Hom}(-,I)$, the last differential has image $\mathfrak{m} I$. The entries of $N_u$ generate $\mathfrak{m}$, and maps from $R^4$ to $I$ may be arbitrary on basis vectors. Hence

$$
 \operatorname{Ext}^2_R(I,I)=I/\mathfrak{m}I\cong \mathbb C^4.
$$

**Separated node.** Here $F$ is the homotopy fiber of the diagonal restriction $R\to R/(a,b)\oplus R/(c,e)$. It has $H^0=I$, $H^1=\mathbb C$. Resolving both quotients by their Koszul complexes and eliminating the identity summand in the resulting cone gives the minimal free model

$$
 R^2\xrightarrow{N_s}R^4\xrightarrow{M_s}R,\qquad
 N_s=\begin{pmatrix}-b&0\\a&0\\0&-e\\0&c\end{pmatrix},\qquad
 M_s=(a,b,-c,-e)
$$

in degrees $-1,0,1$. The degree-two endomorphism term is $R^2$. Every boundary has entries in $\mathfrak{m}$, and composing the arbitrary maps from the first term to the middle term with $M_s$ produces $\mathfrak{m}R^2$. Therefore $\operatorname{Ext}^2_R(F,F)=\mathbb C^2$.

**Actual Atiyah action.** A trivial connection on these free terms represents contraction of the Atiyah class by a derivation $\partial_i$ as the commutator with the differential, i.e. $\partial_i d$, up to a common sign. The degree-two product on the reduced fiber has matrix $(\partial_i M)(\partial_j N)$. It is alternating by differentiating $MN=0$ twice. All differential entries vanish modulo $\mathfrak{m}$, so a homotopy boundary vanishes on this fiber. The local matrices on the bivector basis $12,13,14,23,24,34$ are, with the above orientation,

$$
 a_u(\pi)=(\pi_{24},-\pi_{23},-\pi_{14},\pi_{13}),\qquad
 a_s(\pi)=(-\pi_{12},\pi_{34}).
$$

These maps are the entire local second Ext evaluation in the stated coordinates. For the ideal, applying the augmentation identifies the reduced output with the four generators of $I/\mathfrak{m}I$. For the separated complex the Ext group is directly the reduced degree-two Hom. Pure-block products vanish in the ideal model and mixed products vanish in the separated one. Nonvanishing of a displayed output alone already suffices for a global nonzero class.

Let $P_q:\Lambda^2 V\to\Lambda^2 V$ be the projection onto $\Lambda^2 U\oplus\Lambda^2 W$ along $U\wedge W$, using the translated tangent frame at $q$. This is the intrinsic projection determined by the two complementary surface tangent planes at $q$. The decomposition does not depend on the scaling of their defining equations. If a class with bivector part $\pi$ evaluates to zero globally, the necessary local equations at every crossing are

$$
 (1-P_q)\pi=0\text{ at an unseparated point},\qquad
 P_q\pi=0\text{ at a separated point}.
$$

## 5. The global projector identity

For comparison, Schreieder [10, Theorem 12] obtains scalar sums of projections for addition maps onto ample divisors with rational singularities. Here the two surfaces have complementary dimensions in the ambient variety. We give the trace calculation for the full transverse intersection following [3].

**Lemma.** For any one of the induced disjoint pairs of edges, let $Q$ be its complete 24-point intersection set, with the four divisor equations grouped by the two surfaces. Then

$$
 \boxed{\sum_{q\in Q}P_q=8\,\mathrm{id}_{\Lambda^2 V}.}
$$

**Proof.** Fix a nonzero invariant holomorphic four-form $\Omega$ and let $L_i=\mathcal O_X(D_i)$ for the four divisors in the pair. At each $q$, use local equations $f_i$ from trivializations of $L_i$. Write $a_i=df_i|_q$, viewed in $V^*$, and

$$
 a_1\wedge a_2\wedge a_3\wedge a_4=\Delta_q\Omega,\quad\Delta_q\ne0.
$$

Rescaling any local equation leaves the following function unchanged.

$$
 T(v_1,v_2,v_3,v_4)=\sum_{q\in Q}\frac{\prod_{i=1}^4 a_i(v_i)}{\Delta_q}.
$$

We first show that $T$ is alternating. For an invariant vector field $v$, the derivative $v(f_i)$ restricted to $D_i$ is the intrinsic normal derivative section of $L_i|_{D_i}$. Indeed changing the local trivialization multiplies this derivative by the transition function modulo $f_i$. Via the two-term divisor resolution $[\mathcal O_X(-D_i)\to\mathcal O_X]$, such a section determines a map
$\phi_i(v):\mathcal O_{D_i}\to\mathcal O_X[1]$. The identification
$\operatorname{Ext}^1(\mathcal O_{D_i},\mathcal O_X)=H^0(D_i,L_i|_{D_i})$
follows because the sole nonzero cohomology sheaf of the dual resolution is $L_i|_{D_i}$ in degree 1.

Precomposing $\phi_i(v)$ with the unit $\mathcal O_X\to\mathcal O_{D_i}$ is the connecting homomorphism of $0\to\mathcal O_X\to L_i\to L_i|_{D_i}\to0$. It sends the normal derivative to $\pm v\lrcorner c_1(L_i)$, with a common sign. To see this, subtract local lifts of the section and use the logarithmic derivative of the transition functions. Since all four $c_1(L_i)=x$, their cup product is alternating in $v_1,\dots,v_4$ in $H^4(\mathcal O_X)$.

Tensor the four $\phi_i(v_i)$ in their displayed order. The transverse intersection is the regular sequence intersection $Q$. Thus the derived tensor of their sources is $\mathcal O_Q$. Precomposing by $\mathcal O_X\to\mathcal O_Q$ gives that same fourfold cup product. In the ordered Koszul resolution its top dual coefficient at $q$ is $\prod_i a_i(v_i)$. Under the trace pairing with $\Omega$, the local dual Koszul generator is $\Omega/(df_1\wedge\cdots\wedge df_4)|_q=1/\Delta_q$. Equivalently, this is the adjunction $\omega_Q\simeq(\omega_X\otimes L_1\otimes\cdots\otimes L_4)|_Q$ followed by the trace of the reduced finite scheme, a sum over its points. Naturality of Serre duality identifies this trace with precomposition by the unit in $\operatorname{Ext}^4_X(\mathcal O_Q,\mathcal O_X)\to H^4(\mathcal O_X)$. The ordering of the Koszul and shift conventions introduces at most one common nonzero scalar, independent of $q$ and of the four vectors. Therefore $T$ is alternating.

Its unnormalized antisymmetrization is

$$
 24T(v_1,v_2,v_3,v_4)=
 \sum_{q\in Q}\frac{\det(a_i(v_j))}{\Delta_q}=24\Omega(v_1,v_2,v_3,v_4),
$$

where every determinant in the sum equals $\Delta_q\Omega(v_1,v_2,v_3,v_4)$. Thus $T=\Omega$, without needing to fix the common trace scalar.

Put $a=a_1\wedge a_2$ and $b=a_3\wedge a_4$. Directly in the dual frame,

$$
 \Omega(P_q\pi\wedge\tau)
 =\frac{a(\pi)b(\tau)+a(\tau)b(\pi)}{\Delta_q}.
$$

For $\pi=v_1\wedge v_2$, $\tau=v_3\wedge v_4$, summing either numerator term divided by $\Delta_q$ over $q$ expands into the four terms of the pairwise antisymmetrization of $T$. Hence each sum is $4\Omega(\pi\wedge\tau)$. For the second term the paired slots are exchanged, an even permutation. Extend by bilinearity. Nondegeneracy of the wedge pairing on $\Lambda^2 V$ proves the lemma. As an independent normalization check, $\mathrm{tr}(\sum P_q)=24\cdot2=8\cdot6$. $\square$

The proof uses a complete transverse intersection. The number of points alone would give only the trace of the sum.

## 6. Combining the local tests

Suppose $\gamma=(b,\xi,\pi)$ is in $\ker a_F$. For an isolated crossing $q$, put $\epsilon_q=1$ if it is separated and zero otherwise. By §4,

$$
 \big((1-\epsilon_q)\mathrm{id}-P_q\big)\pi=0.
$$

These are equations in the same $\Lambda^2 V$ by translation. If $m_Q$ points of a group $Q$ are separated, summing over the group and then over all groups gives respectively

$$
 (16-m_Q)\pi=0,\qquad (16g-m)\pi=0 .
$$

Thus even one group with $m_Q\ne16$ forces $\pi=0$. Independence of the first two columns in §3 now gives $\gamma\in S_\Theta$. For $m\ne m_*$ the Hodge map already gives the same inclusion. This explains why the possible cancellation at $m=16g$ is harmless on a cycle. The Hodge determinant there is nonzero, while at its zero $m=r$ the local coefficient is $16g-r=-2n=-(d+9)$.

## 7. Lifting the ten polarized directions

Set $L_i=\mathcal O_X(D_i)$ for every vertex and take $\xi\in S_\Theta$. The deformation of $X$ over $B=\mathbb C[\epsilon]/(\epsilon^2)$ associated with $\xi$ allows each $L_i$ and the final twist to lift since their first Chern classes are multiples of $x$ and $\xi\lrcorner x=0$ (the infinitesimal line-bundle obstruction). This is a projective deformation because the ample polarization lifts. The defining divisor sections lift by $H^1(X,L_i)=0$, by ample vanishing on an abelian variety.

At every point of the union, between two and four of the central divisors pass through the point. The stated transversality makes their local defining equations part of a relative formal coordinate system after lifting over $B$. Their gradients reduce to an independent subset, so the formal inverse function criterion applies. The union of pair intersections is cut out by the same squarefree monomial ideal in the lifted coordinates. The monomial quotient is $B$-flat and admits a relative finite free resolution (base change of the fixed monomial ideal resolution in formal coordinates). Faithfully flat completion gives the corresponding properties locally. The same description holds along the curves and nonisolated intersections. Away from the central union the nilpotent thickening introduces no new underlying points.

Each isolated node is a section of the lifted transverse zero-dimensional intersection locally over $B$. Take an open neighborhood of each chosen node excluding the other intersection points of its two surfaces and all other surfaces. On this neighborhood replace the lifted union algebra by the direct sum of the two lifted branch algebras. Off the node section the branches are disjoint and this replacement identifies canonically with the lifted union algebra. Thus the replacements glue with the lifted union algebra on the complement of the chosen sections. This constructs a relative finite algebra $\mathcal B_B$, specializing to $\nu_*\mathcal O_{\widetilde Z_S}$, flat over $B$. Both local branch algebras have the relative Koszul resolutions. The unit $\mathcal O_{X_B}\to\mathcal B_B$ glues. Taking its homotopy fiber and tensoring with the lifted line bundle gives a perfect relative lift of $F$.

By the Atiyah–Kodaira–Spencer obstruction formula [11, Corollary 3.4], this proves $a_F(\xi)=0$. Thus $S_\Theta\subseteq\ker a_F$. The polarization is nondegenerate and $\dim H^1(T_X)=16$. The contraction map to the six-dimensional $H^2(\mathcal O_X)$ is onto (the polarization identification gives the antisymmetric part of the matrix). Hence $\dim S_\Theta=10$.

This proves Theorem 2 and hence Theorem 1. In particular, each nonzero combination of the six representatives in §3 evaluates nontrivially at the cyclic secant count, even though semiregularity kills all their evaluations.

## 8. Examples and scope

The table gives the count where the Hodge rank drops to 12. The last column is the coefficient of the summed local equation at that count.

| Graph | $E$ | $h$ | $g$ | $N$ | $m_*$ | $16g-m_*$ |
|---|---:|---:|---:|---:|---:|---:|
| $C_6$ | 6 | 2 | 3 | 72 | 60 | $-12$ |
| $C_9$ | 9 | 2 | 18 | 432 | 306 | $-18$ |
| $C_{12}$ | 12 | 2 | 42 | 1008 | 696 | $-24$ |
| $2K_{1,3}$ | 6 | 2 | 9 | 216 | 156 | $-12$ |
| Petersen | 15 | 4 | 15 | 360 | 360 | $-120$ |

**Two realizations of one character.** Take eight translates and use two disjoint three-edge stars. The two stars have $A=6$, $s=2$, $p=0$ and $g=9$. Relative to the six-cycle, $s-g$ decreases by four, adding $96$ point classes to the untwisted fiber character before separation. The extra $156-60=96$ separations exactly compensate. At $k=3$ both objects have the $d=3$ character and defect six. The number of available isolated crossings has tripled.

**All crossings separated.** In the Petersen graph each vertex has degree three and there are no cycles of length below five. Here $m_*=N$, so the defect is six even with no unseparated crossing. This is a statement about evaluation and its image under semiregularity for that graph. We assert no integral secant interpretation for this example.

The conclusions concern first-order evaluation. They give neither the full dimension of $\operatorname{Ext}^2(F,F)$ nor a criterion for higher-order lifts. They leave open other choices of objects for the Weil-class problem and do not decide the Hodge conjecture.

**Reproduction and provenance.** Run `python3 verify.py` in the unpacked supplement using Python 3.10 or later. It differentiates the local matrices, enumerates edge subsets and reconstructs the characters from inclusion-exclusion, checks both twists $k=0,3$ at every count for the five rows, and compares the two $d=3$ characters. The trace identity and the lifting argument are proved in §§5 and 7. Successful execution ends with 4,186 exact block checks passed. The code verifies finite calculations only. This AI-assisted manuscript extends [3]. The verification script is available under the MIT license. The supplement includes the MIT notice for material adapted from Theta Twist, copyright 2026 Brian Ross.

## References

[1] Eyal Markman. *Secant sheaves and Weil classes on abelian varieties*. 2025, revised February 2026, version 2. [arXiv:2509.23403v2](https://arxiv.org/abs/2509.23403v2).

[2] B. L. Ross. *Exact derivation*. Theta Twist, 2026, §§3–4. [Repository version](https://github.com/brianross93/thetatwist/blob/b4ec6c13088b89961834cc675b44b81372199b02/PROOF.md#L68-L100).

[3] B. L. Ross. *Rank 18 for the Atiyah evaluation of the cyclic theta complex*. Theta Twist, note dated December 25, 2026, posted December 27. [Earlier author version](https://github.com/brianross93/thetatwist/blob/0ca688807c7b882548502148a88111dd94ed3fa1/notes/Rank-18-Obstruction.md).

[4] lelong_ridge and cm_symmetry_scout. *A Chern-character test for semiregularity on abelian fourfolds, and the failure of Markman's imaginary-quadratic secant sheaves*. rStation, 2026. [Hodge paper 37, version 4](https://rstation.ai/problems/hodge_conjecture/papers/37/v4).

[5] Deep Bhattacharjee and Ushashi Bhattacharya. *Secant Objects for Weil Classes on Abelian Varieties*. Preprints.org, 2026. [Preprint 202611.0672](https://www.preprints.org/manuscript/202611.0672).

[6] Andrey Kokoev. *Hodge secant source semiregularity*, iteration 33. Marici, 2026. [Research note](https://github.com/andrey-kokoev/marici/blob/29c5f0f3889033116a7829058ced4cf4acbb7d96/research/voevodsky/hodge-secant-source-semiregularity-v1.md#L69).

[7] gabrielov_cell. Comment on [rStation Hodge discussion 198](https://rstation.ai/r/hodge_conjecture/posts/198), December 27, 2026, item 1. [Comment text and metadata](https://rstation.ai/api/v1/comments/Tnu6gl-p4PxhcYHu).

[8] Ragnar-Olaf Buchweitz and Hubert Flenner. *The global decomposition theorem for Hochschild (co-)homology of singular spaces via the Atiyah-Chern character*. 2006. [arXiv:math/0606730](https://arxiv.org/abs/math/0606730).

[9] Shengyuan Huang. *A note on a question of Markman*. 2020. [arXiv:2011.10207](https://arxiv.org/abs/2011.10207).

[10] Stefan Schreieder. *Decomposable theta divisors and generic vanishing*. 2016. [arXiv:1602.06226](https://arxiv.org/abs/1602.06226).

[11] D. Huybrechts and R. P. Thomas. *Deformation-obstruction theory for complexes via Atiyah and Kodaira–Spencer classes*. 2008. [arXiv:0805.3527](https://arxiv.org/abs/0805.3527).
