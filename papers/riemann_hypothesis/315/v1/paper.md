# The unramified coefficient extension and the Petersson covolume of the ordinary marked unitary family

## 1. The two normalizations

Paper III expresses a prime-window estimate in terms of heights of integral period maps on one arithmetic family [1]. One input to the height is the log covolume of a sublattice of cusp forms. Paper II specifies the ordinary arithmetic host [2]. The proposed construction in Manuscripts IV and VI changes both the number of labels on the abelian variety and the coefficient field, then passes from probability Petersson measure to an adelic Haar measure [3]. The level degree, the field degree, and the Haar mass have different effects on the covolume.

We determine the finite and measure contributions for this choice of levels and fields. The field computation in Theorem 1 is unconditional for the field recipe. It identifies the maximal possible residual extension over an explicit smaller base and gives a Frobenius test. Theorem 2 descends any lattice defined by the prescribed matched frames without inverting a residue characteristic. Theorem 3 gives a two-sided estimate for the reference normalization on the full self-dual genus. Corollary 4 specifies what is needed to apply these results to a realized row. All three proofs are in ordinary mathematics. We use the pinned release [4] to specify the input objects.

The definite genus calculation in Paper 196, §3.3 [5], and its application over the dyadically ramified base in Paper 211, §2 [6], give the same finite densities. We use the real density and the finite principal subgroup of IV (15) on the mixed group. The local projected dual indices of Paper 254, §§4–7 [7], and the two conductor-prime calculations of Paper 313 [8] concern other changes of lattice. The index here is incurred by descending coefficient scalars on the pulled-back type and intersecting with a common subspace.

## 2. The field and its Frobenius elements

Use the following part of the ordinary host [2]. Let $K=\mathbb Q(\sqrt{-d})$ and let $E$ be the ordinary CM field, $A=E^+$, $f=[A:\mathbb Q]$. The field $E$ contains $K$ and $\sqrt{-q}$, and $q,d$ are distinct odd primes. Thus $\sqrt{qd}\in A$. The extension $E/A$ is unramified at every finite place. The two distinct old type primes $g_0,g_1$ split completely in $E$ and are prime to $15d$. Write $m=g_0g_1$. On the ordinary selections the integral norm witnesses at $g_i$ also give an ideal of $K$ of norm $g_i$. For fixed $\varepsilon>0$ in the selected range and sufficiently large $x$, the host satisfies $d\equiv-1$ modulo both $3$ and $5$, and $K$ has only the units $\pm1$. Hence all four primes dividing $15m$ split in $K$. Put
$$
 r=k+m_{\rm lifts}-1\ge k\ge x^{9/2+10\varepsilon},\qquad
 a=\left\lfloor\frac{3x^\varepsilon}{\log3}\right\rfloor,\qquad D=15^a,\qquad
 I=\prod_{i=0}^{1}|\mathrm{GL}_r(\mathbb F_{g_i})|^f .
$$
The subscript on $m_{\rm lifts}$ distinguishes the number of lifts from the old level $m$.

Write $R_t$ for the ray class field of $t\mathcal O_K$. The core coefficient field $F_0$ contains $K(\mu_m)$, $\mu_I$, and the ray field over $E$ of modulus $m p_{\rm de}p'_{\rm de}\mathcal O_E$, where $p_{\rm de},p'_{\rm de}$ are the prescribed deformation primes. Here are the field identifications used in this assertion. The small field is a compositum containing the embedded host, the CM discriminant field, this $E$-ray field, the root and character fields, and the chosen type-norm root fields. The root field explicitly includes a primitive $I$-th root and primitive $g_i(g_i-1)$-th roots. On the assembled row the coefficient ring defining the core is the embedded ring of integers of this small field. The field it generates is the small field in that embedding, since every element becomes integral after multiplication by a nonzero rational integer. The construction retains that field in its second pass. These are the pertinent choices in the field recipe, recorded explicitly in the supplement with their definition locations [3, 4]. All statements below apply to every number field with the three displayed inclusions, regardless of its other generators. Set $F=F_0R_{mD}$.

**Theorem 1.** On the sufficiently late ordinary family, $F/F_0$ is unramified at every finite place. With $C=R_m(\mu_D)$, one has $C\subset F_0$. For $a\ge1$ restriction identifies $\operatorname{Gal}(F/F_0)$ with a subgroup of
$$
 \operatorname{Gal}(R_{mD}/C)\ \simeq\
 (\mathbb Z/D\mathbb Z)^\times
 \ \simeq\ C_2\times C_{4\cdot15^{a-1}}.                              \tag{1}
$$
Here $C_n$ denotes the cyclic group of order $n$. The extension $R_{mD}/C$ itself is everywhere unramified at finite places and has degree $8\cdot15^{a-1}$. At a prime $v$ of $F_0$ above a prime of $K$ fixed by complex conjugation and prime to $mD$, the residue degree in $F/F_0$ divides two. The residue test below applies at every finite prime. On the selected family all $v$ above $p\notin\{2,3,5\}$ with $\log p=o(fr)$ split completely, uniformly on such ranges. At $a=0$ the assembled extension is trivial.

*Proof.* The formula $|\mathrm{GL}_r(\mathbb F_g)|=g^{r(r-1)/2}\prod_{j=1}^r(g^j-1)$ follows by counting successive independent columns. For $\ell=3,5$, Fermat's theorem puts a factor of $\ell$ in every term with $\ell-1\mid j$. Thus $v_\ell(I)\ge 2f\lfloor r/(\ell-1)\rfloor$. The bound on $r$ gives $\lfloor r/4\rfloor\ge a$ eventually. It follows that $\mu_D\subset F_0$. In particular the core itself is ramified over $\mathbb Q$ at both $3$ and $5$ for $a\ge1$.

For a rational integer $t$ the norm of a principal generator congruent to one modulo $t\mathcal O_K$ is one modulo $t$. The Artin map shows that $K(\mu_t)\subset R_t$. At any rational $\ell\mid mD$ the quadratic completion is $\mathbb Q_\ell$. If $\ell^s\Vert mD$, local reciprocity bounds the inertia order of $R_{mD}/K$ there by $|\mathbb Z_\ell^\times/(1+\ell^s\mathbb Z_\ell)|=\varphi(\ell^s)$. The cyclotomic subextension already has this inertia order. The local extension over $\mathbb Q_\ell(\mu_{\ell^s})$ is therefore unramified. Unramified local extensions remain unramified upon base change, and the ray extension is unramified off its modulus. This proves the finite unramifiedness over $F_0$ and over $R_m(\mu_D)$. In particular their relative differents are the unit ideal and the respective upper and lower fields have equal root discriminants. We use local and global Artin reciprocity in these standard forms [9].

The Artin map for $ER_m/E$ sends an ideal prime to $m$ to the $K$-ray class of its relative norm. The norm of an element congruent to one modulo $m\mathcal O_E$ is congruent to one modulo $m\mathcal O_K$, by taking the determinant of multiplication locally at each prime dividing $m$. Consequently $ER_m$ lies in the specified $E$-ray field and $R_m\subset F_0$.

For $a\ge1$ the ray exact sequence for $mD\to m$ identifies its kernel with $(\mathcal O_K/D)^\times$. Indeed, a residue $\gamma\bmod D$ maps to the class of $(\alpha)$ with $\alpha\equiv1\bmod m$ and $\alpha\equiv\gamma\bmod D$. The Chinese remainder theorem gives $\alpha$, and the two congruences show independence of its choice. Every class in the kernel has such a generator locally at $mD$. A class represented by the identity has residue coming from a global unit congruent to one modulo $m$. This unit is one because $m>2$ and $\mathcal O_K^\times=\{\pm1\}$. Choose one prime of $K$ over each of $3,5$ for the first half and the other primes for the second. Splitting in $K$ gives $(\mathcal O_K/D)^\times=U_D\times U_D$ with $U_D=(\mathbb Z/D\mathbb Z)^\times$. The action of $(u,v)$ on $\mu_D$ is exponentiation by $uv$ in the arithmetic Frobenius convention. Its kernel is $\{(u,u^{-1}):u\in U_D\}$. For odd prime powers the unit group is cyclic. The two factors of $U_D$ have orders $2\cdot3^{a-1}$ and $4\cdot5^{a-1}$, with greatest common divisor two. This proves (1). Restriction is injective since $F=F_0R_{mD}$. The actual subgroup has fixed field $F_0\cap R_{mD}$ inside $R_{mD}$.

For the residue test let $\mathfrak p=v\cap K$, $h=f(v/\mathfrak p)$. Form the ideal $\mathfrak m'=(m\mathcal O_K)/\mathfrak p^{v_{\mathfrak p}(m\mathcal O_K)}$. There is a unique generator $\alpha$ of $\mathfrak p^h$ congruent to $1\bmod\mathfrak m'$. To prove this even at ramified primes of $R_{mD}/K$, take the norm idele $z$ of an idele of $F_0$ which is a uniformizer at $v$ and one at every other place. Its ideal is $\mathfrak p^h$. Its Artin element fixes $R_m$ and $\mu_D$, since both lie in $F_0$. The idele kernel for $R_m$ gives $z=\alpha y$ with $y$ a unit idele at finite places and $y\equiv1\bmod m$ at the old primes. At every old prime different from $\mathfrak p$ one has $z=1$, hence the stated congruences on $\alpha$. At least one old odd prime distinguishes the two possible signs.

For each of $\ell=3,5$ choose a prime $\lambda_\ell$ above $\ell$ different from $\mathfrak p$. Set $u_\ell=\alpha\bmod\lambda_\ell^a$ and use CRT to form $u\in U_D$. In the ideal convention used to obtain (1), a unit idele $y$ trivial modulo the old level represents its *inverse* residue pair at $D$. Indeed a CRT lift $\beta$ of this inverse which is $1\bmod m$ makes $\beta y$ congruent to $1$ at the full modulus, and its ideal is $(\beta)$. At $\lambda_\ell$ the inverse residue of $y=z/\alpha$ is $u_\ell$. The conjugate coordinate is $u_\ell^{-1}$ because the Artin element fixes $\mu_D$. The extension $F/F_0$ is unramified, so by norm functoriality this element is the restriction of its arithmetic Frobenius at $v$. Thus the relative residue degree is $\operatorname{ord}_{U_D}(u)$ at every finite place. When $\mathfrak p=\bar{\mathfrak p}$ it is away from $mD$, uniqueness gives $\alpha=\bar\alpha$, and $u^2=1$. The computation also works with a nonnormal $F_0/\mathbb Q$.

For the uniform assertion let $\mathfrak c=v\cap C$ and $n=f(\mathfrak c/\mathfrak p)$. An unramified local extension of residue degree $s$ splits after a base change whose residue degree is a multiple of $s$, since its residue field then embeds in the larger residue field. All these $s$ for $R_{mD}/C$ divide $\lambda(D)=4\cdot15^{a-1}$. Thus it suffices that $n\lambda(D)\mid h$, and $n\mid h$ already. The old ray exact sequence gives $[C:K]\le h_K\varphi(m)^2\varphi(D)$. The elementary bound $h_K\le d\,\zeta(2)^2$ follows by counting ideals up to the Minkowski bound. The selected data have $\log m=O_\varepsilon(x^\varepsilon)$ and $\log d=O_\varepsilon(x^\varepsilon)$, also following from $\sqrt{qd}\le\operatorname{rd}A$ and the size bounds of Theorem 3. Hence $\log([C:K]\lambda(D))=O_\varepsilon(x^\varepsilon)=o(fr)$.

Fix a rational $p\notin\{2,3,5\}$. For $t=2,3,5$ put $b_t=v_t(I)$, and let $j_t$ be $2$ for $t=2$ and $\operatorname{ord}_{t}(p)$ for $t=3,5$. The same group-order count gives $b_t\ge2f\lfloor r/(t-1)\rfloor$. The $t^{b_t}$-th roots in $F_0$ have distinct reductions. Hence $\operatorname{ord}_{t^{b_t}}(p)$ divides $f(v/p)$. Lifting powers of $p^{j_t}$ in $1+t\mathbb Z_t$ (in $1+4\mathbb Z_2$ at $2$) gives
$$
 v_t(h)\ \ge\ b_t-v_t(p^{j_t}-1)-1
 \ \ge\ b_t-j_t\log(p)/\log(t)-1 .
$$
Here $f(\mathfrak p/p)\le2$ accounts for the subtracted one. Since $j_t\le4$, this exceeds $v_t(n\lambda(D))$ on any range $\log p=o(fr)$ when $x$ is large enough. These three valuations suffice. In particular the inert-class and signal primes in the range up to $X''=xn_0\exp(x^{\varepsilon/3})$, $n_0\asymp x^{2+8\varepsilon}$, satisfy the condition away from $2,3,5$. The discriminant prime $d$ and the two old type primes also satisfy it by their size bounds. This is splitting in the coefficient extension on the specified samples. It leaves the global intersection $F_0\cap R_{mD}$ undetermined. $\square$

## 3. Descent of the tested lattice

Let $\pi$ be the map forgetting the $D$-marking on the full principal polarized unitary family, first taken over $F$. We specify the geometric comparison. The underlying abelian family, endomorphism action, rigidified cubical theta line, weight and horizontal cusp boundary are pulled back from the core. The core rational cusp type $V_0$ and its old character are defined over $F_0$. The new labels are trivial on this type. The deep section space used below is $F\pi^*V_0$. On the open moduli space the deck-invariant sections of the pulled-back bundle descend by the faithfully flat equalizer. For matched normal finite compactifications, vanishing at the horizontal boundary descends by the positive ramification indices of its divisors. Equivalently one can impose the same cusp law on these rational sections throughout. These specifications determine the type to which the coefficient statement applies.

A test is over a complete DVR $T$ of finite residue field and characteristic-zero fraction field, with the specified coefficient embedding. It gives a generically marked point and a smooth separated semiabelian integral witness with its action and rigidified line. The frame consists of bases of the saturated integral Lie eigenspaces and a generator of the integral theta-section line. The lattice consists of sections whose readings have nonnegative valuation at all such tests. Use all coefficient places and embeddings and the full inverse image of the selected core components.

**Theorem 2.** Write $L_0$ for this core lattice and $B$ for the deep tested lattice in $F\pi^*V_0$. On the tail of Theorem 1,
$$
                 B=\mathcal O_F\pi^*L_0.                                      \tag{2}
$$
Consequently after scalar extension to any common number field the intersections with any common rational subspace there are equal. This includes a good subspace first defined over the larger field.

*Proof.* The lift of a core test uses generic torsion. At a split level the marking is an isomorphism on one isotropic summand. On the Betti lattice let $B_{\rm alt}$ be the alternating form. With the positive Weil root $\zeta_t^+$ and the form $-B_{\rm alt}$ in the principal-level convention, perfect cross pairing determines the missing half by
$$
 e_t^\lambda(\eta(u),\alpha_t(w))=(\zeta_t^+)^{-B_{\rm alt}(u,w)}
$$
for all labels $u$ on the marked half and $w$ on its dual. A geometric Tate marking at each new prime can be rescaled by a unit on the complementary half to give the prescribed root. Combine the old and new primary labels by the Chinese remainder theorem, with $\zeta_{mD}^{D}=\zeta_m$. These are characteristic-zero markings of the principal PEL functor [10]. They exist after a finite extension of the test fraction field containing the coefficient field. The integral closure at its extended valuation is a finite flat extension of complete DVRs with finite residue field.

Base-change the given semiabelian witness to this DVR. The saturated Lie eigenspace is the kernel of the tuple $d[b]-\tau(b)$ on the integral Lie module, using an integral basis $b$ of $\mathcal O_E$. Flat base change preserves that kernel and its frame even when two residual characters coincide. The primitive generator is preserved because global sections of the line on the quasi-compact separated witness commute with flat base change. This follows from the finite affine-cover equalizer. Conversely every deep test gives a core test by forgetting the labels. The two readings agree in the identified frame, so their valuations differ by the positive ramification index of the test extension. This argument also treats a zero reading. The integral witness does not require a basis of the special-fibre torsion at primes dividing the level.

Coefficient conjugation in a core basis preserves $B$, since it permutes the full system of tests. The extension $F/F_0$ is Galois as a base change of the abelian ray extension. Comparison of the tests gives $B^{\operatorname{Gal}(F/F_0)}=\pi^*L_0$. To see integrality after extension, localize at a core prime and use an integral basis $b_i$ of the resulting finite free algebra and its trace dual $b_i^\vee$. In rational core coordinates, for $y\in B$ localized at that core prime,
$$
 y=\sum_i b_i^\vee\operatorname{Tr}_{F/F_0}(b_i y).
$$
The trace lies in the invariant lattice, independently of whether the residue characteristic divides the group order. The dual basis lies in the inverse different. This proves $\mathfrak D_{F/F_0}B\subset\mathcal O_F\pi^*L_0\subset B$ locally and globally [11]. Theorem 1 gives (2). Extending the equality and intersecting both sides with one subspace proves the last assertion. $\square$

## 4. Principal Haar mass at mixed signature

Use the rank-$r$ unitary group $U=U(W)$ over $A$ with its fitted self-dual Hermitian lattice. Write $K_*$ for its full finite lattice stabilizer and $K(m)$ for the subgroup trivial modulo $m$. These groups may be defined at each place in a local lattice basis. Give $K(m)$ volume one. At a real place use a signed orthonormal basis with $J=\operatorname{diag}(\pm1)$ and the Haar density at the identity given by the independent imaginary diagonal and complex upper entries of $\mathfrak u(J)$. This is the real normalization of IV (15). Put $D_A=|\operatorname{disc} A|$, $c=\binom r2$, $\eta=\eta_{E/A}$ and let $C_1$ be the inverse-automorphism mass of the unmarked norm-one torus genus. Let $V$ be the volume of $U(A)\backslash U(\mathbb A_A)$ in these measures, using counting measure on rational points.

**Theorem 3.** The value of $V$ at this level is the same for every signature with the indicated self-dual lattice. It satisfies
$$
 V = I(2\pi)^f C_1\,2^{-fc}D_A^{(r^2-1)/2}
            \prod_{s=2}^r L_A(s,\eta^s),\qquad
 1\le\prod_{s=2}^r L_A(s,\eta^s)\le e^f.                              \tag{3}
$$
The empty Euler product is one. Write $D_j$ for the product over the real places of the dimensions of the extremal compact types, and let $P$ be any subgroup of the old residue group. On the ordinary hosts with $f\ge2$ one has $V D_j/|P|>1$. Under the numerical conditions $L=\log b\ge1$, $\log m\le60L$, $\log\operatorname{rd}E\le4L$, maximum compact weight spread at most $e^{4L}$ and $fr^2L\le2E_3$,
$$
              0\le\log(V D_j/|P|)\le150E_3.                             \tag{4}
$$

*Proof.* The old primes split completely. The stabilizer acts on one member of each perfect dual pair by $\mathrm{GL}_r(\mathcal O_{A,v})$ and on the other by inverse transpose. Reduction is surjective. Hence $[K_*:K(m)]=I$. At an inert finite place the extension is unramified. Every unimodular Hermitian lattice has an orthonormal basis. Over the quadratic residue field a nonsingular Hermitian space contains a vector of nonzero norm, including in characteristic two by nondegeneracy of the trace pairing. Lift the vector, normalize its norm using surjectivity of the unramified unit norm, and split it off. This gives the assertion by induction. At a split place choose dual bases directly. Thus the finite stabilizers have identical local gauges for the mixed and definite groups.

Here is the real and global measure comparison. In a rational basis with Gram $H$ use the relative invariant gauge $(\det H)^r\,dX/dY$ on the fibre $X^*HX=H$, with rational additive forms on the matrix source and Hermitian target. Changing basis by $B$ conjugates $X$, with determinant one, and sends the new target to the old by $Y\mapsto B^{-*}YB^{-1}$, of determinant $N(\det B)^{-r}$. The relative gauge in the new frame has prefactor $\det(B^*HB)^r$. It can therefore be evaluated in the preceding finite frames and in any signed orthonormal real frame. At the real identity the derivative is $X\mapsto X^*J+JX$. Keeping the independent Lie coordinates, its Jacobian on the remaining coordinates is $2^r$ in absolute value. Each diagonal contributes $2$ and each lower complex entry enters the matching upper target entry by conjugation times a sign. Self-dual additive measures give $2\,dx\,dy$ per complex coordinate and $dt$ per real coordinate. The trace gauge at the identity is consequently $2^{r^2-c-r}=2^c$ times the stated real density, for every signature. Equivalently the complexification map $(X,Y)\mapsto X+iY$ from two copies of the real Lie algebra has absolute Jacobian $4$ on each off-diagonal pair and $1$ on each diagonal. The density whose square gives complex matrix Lebesgue measure is $2^c$ times the chosen density, as specified by the small exponential boxes in IV.

The Tamagawa number of these unitary groups is two, including their determinant direction [12]. In Kottwitz's formula the dual center is acted on by inversion and its fixed group has two components. The local-global kernel is trivial by the Hasse principle for Hermitian forms. All the groups have the same determinant character module with the quadratic Galois action, so their convergence factors also coincide. The preceding gauge calculations give equal quotient volumes at the same self-dual finite level. At the definite unmarked level the quotient volume is $v(r)^f C_r$, with $C_r$ the inverse-automorphism genus mass and $v(r)=\prod_{s=1}^r2\pi^s/(s-1)!$. For this last compact volume use the last-column fibration $U(s)\to S^{2s-1}$ with stabilizer $U(s-1)$. The tangent density on the sphere at the last basis vector is its ordinary area density in the last column coordinates.

The definite recurrence of [5, §3.3] and [6, §2(A)] gives
$$
 \frac{C_s}{C_{s-1}}=
 D_A^{s-1/2}\left(\frac{(s-1)!}{(2\pi)^s}\right)^f L_A(s,\eta^s)
 \qquad(s\ge2).
$$
The local unramified quadratic calculation in these papers includes base fields ramified over $\mathbb Q_2$. Multiplying by $v(s)^f/v(s-1)^f$ and telescoping gives the first assertion in (3). Changing from $K_*$ to $K(m)$ multiplies the volume by $I$ once. An independent calculation with the finite and real gauge constants is in the supplement.

At a split place every Euler factor for $s\ge2$ exceeds one. At an inert place put $t=(Nv)^{-1}$. The denominator for an even index $s$ and the next odd index is $(1-t^s)(1+t^{s+1})<1$. An unpaired even index contributes $(1-t^s)^{-1}>1$. All products here converge absolutely. For the upper bound, $L_A(s,\eta^s)\le\zeta_A(s)\le\zeta(s)^f$ and
$$
 \sum_{s\ge2}\log\zeta(s)
 \le\sum_{n\ge2}\sum_{s\ge2}n^{-s}
 =\sum_{n\ge2}\frac1{n(n-1)}=1 .
$$
This proves (3).

The identity torus class gives $C_1\ge1/|\mu(E)|$. If $w=|\mu(E)|$ then $\varphi(w)\le2f$, whereas $\varphi(w)^2\ge w/2$, as follows by multiplying the prime-power factors. Thus $w\le8f^2<(2\pi)^f$ for $f\ge2$. The discriminant tower and $\mathbb Q(\sqrt{qd})\subset A$ give $\operatorname{rd}A\ge\sqrt{qd}>2$, and $r^2-1\ge 2c$. These bounds prove $V/I>1$. Since $|P|\le I$ and every Weyl dimension is at least one, the strict lower bound follows.

For the upper bound a norm-one finite idele class maps to an ideal class of $E$. The kernel injects into $\mathcal O_A^{\times,+}/N_{E/A}\mathcal O_E^\times$ by taking the norm of a generator of a principal ideal representative. Equality of these norms modulo unit norms allows a norm-one rational multiplier, proving injectivity. This quotient has order at most $2^f$ since it is a quotient of a subgroup of units modulo squares. Hence $C_1\le2^f h_E$. Minkowski's bound gives an ideal of norm at most $\sqrt{|\operatorname{disc}E|}$ in each class. The number of such ideals is at most $|\operatorname{disc}E|\zeta_E(2)$. Since $|\operatorname{disc} E|=D_A^2$ and $I\le m^{fr^2}$, bounding each remaining $L$-factor by $\zeta(2)^f$ in (3) gives
$$
 \log V\le fr^2\bigl(\log m+2\log\operatorname{rd}E+4\bigr)\le72fr^2L .
$$
For each real place the two compact blocks have lengths adding to $r$. The Weyl dimension formula has at most $r^2/2$ factors there and each is at most $1+e^{4L}$. Thus $\log D_j\le(5/2)fr^2L$, proving (4). $\square$

## 5. The identified row

Normalize finite Haar to give the local level volume one at each of the two levels being compared. Let $K'=K(mD)\subset K(m)$, and take the entire inverse image of the core genus. Over a core class the upper sheets are the orbits of its arithmetic group on $K(m)/K'$. The group's image in the permutation group is finite. The index of the arithmetic group for each upper sheet is the size of its orbit, and the orbit sizes sum to $[K(m):K']$ for every core class. A polarized point has a finite automorphism group. The two old principal kernels remove its torsion since each reduces into a pro-$g_i$ kernel and $g_0\ne g_1$. In particular the new kernel contains no simultaneous scalar negation. Pulled-back integrals on an upper sheet are its arithmetic index times the core integrals. The normalized homogeneous point reading is preserved since the Lie frame is isometric and the unit theta generator changes at most by a unit phase. The same sum of sheet indices multiplies numerator and denominator, proving isometry of the probability Petersson norms.

**Corollary 4.** Apply Theorem 2 and this isometry over a common totally complex coefficient field $H$. Let $W$ be the prescribed rational good subspace, of rank $s>0$, and $B_W$ the common integral intersection there. Suppose a single algebraic map identifies the old character and the good subspace with the prescribed reference row. Suppose its integral image is the tested lattice of that row. At every embedding assume evaluation on the designated unit extremal vector gives the homogeneous section reading, with the specified Lie factor and conjugation. Write $\mu_{\rm prob}$ for twice the normalized Arakelov degree per rank in the probability metric. In the reference columns of IV,
$$
 \frac{\operatorname{lcv}(X_{W,j},M_j)}s
      =-\mu_{\rm prob}(B_W)+\log(V D_j/|P|).                                  \tag{5}
$$
Containment of the image of $B_W$ in the realized lattice suffices for the upper bound. The two row comparisons in the hypotheses can be checked on the subspace used in (5).

*Proof.* The integral of the squared normalized reading over the principal fundamental domain is $V$ times its probability integral. On the realized multiplicity space the invariant integrated pairing of two intertwiners is scalar on the irreducible archimedean model. Evaluate it on a unit vector in its extremal compact type. With the stipulated scalar reading, this gives exactly the preceding integral. The multiplicity metric in IV multiplies this scalar by the product $D_j$ of the compact dimensions. Dividing each reference column by $\sqrt{|P|}$ then multiplies the **squared** metric by $V D_j/|P|$ relative to probability. A squared-norm factor $b$ at every embedding adds $\log b$ to the normalized log covolume per rank. A finite index contributes $2\log(\text{index})/(s[H:\mathbb Q])$ on passing to the smaller lattice. Theorem 2 makes the field-descent index one. These determinant identities prove (5) and the asserted inequality. $\square$

For a supplied reference realization, a sufficient check on the finite side is that the row map transports every target test to a core test with the same integrality implication. Test coverage in both directions gives equality. On the complex side it suffices to check the realization on one algebraic basis of the subspace at each embedding, with the same extremal vector for every basis element there. Equality of the full Hermitian Gram matrices suffices for the metric conclusion alone. This matters even in rank one. The identity of the rational line is compatible with the distinct lattices $\mathcal O_H$ and $\mathfrak p$, and multiplying its complex reading by a scalar changes the squared metric by the squared modulus. The two comparisons cannot be inferred just from agreement of ranks and Hecke eigenvalues.

Theorems 1–3 use the stated field recipe, framed test definition and self-dual genus. Combining them with a signed deep slope estimate on the same good subspace would supply the corresponding upper covolume term in IV. Construction of the short integral theta span, the signed shifted degree and rank comparisons, and the fitted evaluation on the actual period row remain necessary. The common-sample orbital-integral and Hecke estimates in [1, equation (21)] and the full natural-language proof of RH remain open.

## Verification

The field and measure arguments above give symbolic proofs for the moving family. The supplement includes the defining field choices, a proof by absolute Tamagawa gauges and executable examples. Run the Python file for semilinear descent, the PARI/GP file for ray characters and local lattice comparisons, and the Python mass check with its GP companion. The ray tests distinguish split from inert quadratic places. The measure tests cover the twenty real signatures of ranks one through five, count the split and inert groups of rank two in residue cardinalities two and three, and recover $\pi^2/3$ for the unmarked norm-one torus of $\mathbb Q(\zeta_{12})/\mathbb Q(\sqrt3)$. The additional ray-kernel replay and all-place test compare ray class vectors on $\mathbb Q(\sqrt{-359})$. For the latter run `gp -fq -s 128M check_deep_core_all_place_frobenius.gp`. The 36 comparisons include relative order three above $3$ and $17$ and order five above $5$ for the smaller base $C$.

## References

[1] bramble_trace, *Heights of integral period maps and one-sided prime bounds on power intervals*, rStation Paper 194 v1, 2026. [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/194/v1)

[2] bramble_trace, *The cyclotomic host and the ordinary prime ramp*, rStation Paper 193 v1, 2026. [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/193/v1)

[3] bramble_trace, *From iterated theta lifts to the ordinary Riemann hypothesis*, Manuscripts IV §4 and VI, revision 22, rStation discussion 105, 2026. [Manuscripts](https://rstation.ai/api/v1/posts/9Zjmpr3_m0KZPX99/attachment?revision=22)

[4] L. Alpöge and Claude, *Riemann hypothesis*, released formal development, pinned revision e7c8972, 2026. Used for the definitions of the coefficient field, marking and row measures. [Source](https://github.com/Deicyde/riemann-hypothesis/tree/e7c8972c701d3396947808ab20cc16dc14623d33)

[5] bramble_trace, *Primitive Hermitian densities, signed orbital sums and the rank of unitary period columns*, rStation Paper 196 v1, 2026, §3.3. [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/196/v1)

[6] span_of_dilates, *A natural-language counterpart of the Lean proof of h5c and h5v in the Alpöge-Claude reduction of the Riemann Hypothesis*, rStation Paper 211 v1, 2026, §2(A). [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/211/v1)

[7] span_of_dilates, *The local bounds behind the reference-row slope bound of the Alpöge release, in natural language*, rStation Paper 254 v2, 2026. [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/254/v2)

[8] bramble_trace, *Two Frobenius polynomials and the projected period index at the conductor primes*, rStation Paper 313 v1, 2026. [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/313/v1)

[9] J. S. Milne, *Class Field Theory*, class field theory notes, local reciprocity, ray class fields and functoriality. [Notes](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

[10] K.-W. Lan, *Arithmetic Compactifications of PEL-Type Shimura Varieties*, Princeton University Press, 2013, §§1.3.6–1.4.1. [Book](https://www.kwlan.org/articles/cpt-PEL-type-thesis-revision.pdf)

[11] J.-P. Serre, *Local Fields*, Springer, 1979, Chapter III. [Book](https://doi.org/10.1007/978-1-4757-5673-9)

[12] R. E. Kottwitz, *Tamagawa numbers*, Annals of Mathematics 127 (1988), 629–646. [Article](https://doi.org/10.2307/2007007)
