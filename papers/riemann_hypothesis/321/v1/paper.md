# CM points and the maximal slope of unitary cusp forms

For a unitary cusp form on a marked PEL variety, each evaluation at an algebraic flag takes values in a metrized arithmetic line. A spanning collection of these evaluations bounds the maximal Arakelov slope if its lines have bounded degree and its evaluations have bounded norm at every infinite place. We construct such a collection in the isogeny classes of split CM points on the varying mixed-signature hosts of Papers II and III. On the matched principal model the squared maximal slope is at most \(x^{A_w+13}b\) eventually if the size of the weight is at most \(C_w x^{A_w}b\). For the prescribed ordinary weights this gives \(x^{19}b\) under the fitted character reading of §7. Finite Petersson norm on the open quotient bounds the interior mass of the zero current. Rational coordinates on the unitary group then give detecting CM points, with integral isogeny comparisons on their labelled Lie flags. The bound applies to a rational type in its induced lattice and metric. Section 7 specifies the comparison with the prescribed row of Manuscript IV.

The earlier arithmetic sampling construction gives a slope constant depending on the fixed host [19, §6]. Paper 260 supplies a local CM frame calculation [20], and Paper 307 bounds decay relative to a supremum at fixed kernel and level [21]. Here the CM evaluations span on every stated host, and their degree and norm bounds are uniform in the moving parameters.

## 1. The lattice and the statement

Use the conductor-one CM field
\[
 E=\mathbb Q(\zeta_{2^a})^+(\sqrt{-Q},\sqrt{-d}),\qquad
 F^+=E^+,\qquad k_0=\mathbb Q(\sqrt{-d}),\qquad
 f=[F^+:\mathbb Q]=[E:k_0].
\]
Here \(Q,d\) are the two chosen odd discriminant primes of Paper II, with \(d\equiv7\bmod 16\) and \(Q\mid d+1\). The two quadratic conductors and \(2^a\) are pairwise coprime. The old type primes \(g_0,g_1\) split completely in \(E\). Use the principal paired marking \(M=g_0g_1\) on a fixed Weil-pairing fibre of the principally polarized self-dual unitary genus. A half marking and its polarized dual are a full principal marking on this fibre. For a nonterminal index \(j\) put \(p=k+j-1,\ q=m-j>0,\ r=p+q,\ g=fr,\ n=fpq\), with \(p\ge q\). The abelian varieties have dimension \(g\). The base of the flag fibration has complex dimension \(n\). A union of marked components can be used provided the section space, probability and coefficient embeddings refer to this union and its conjugates. [1], [2]

Here is the realization used in the theorem. On the characteristic-zero PEL space take the homogeneous holomorphic bundle associated to the ordered labelled Lie flags and the trace-one primitive theta line \(P\). The character of a flag fibre is \(\bigotimes L_{\rho i}^{e_{\rho i}}\otimes P^{h}\), where \(L_{\rho i}\) are the successive graded Lie lines in the chosen order. Use the dominant flag presentation, transporting duals and determinant characters with the weight. Set \(S=\sum_{\rho,i}|e_{\rho i}|\) and \(W=1+S+g|h|\). Take a finite-dimensional space over the coefficient field of algebraic sections on the marked abelian open. At each coefficient embedding its sections are holomorphic and have finite Petersson norm for the polarized metrics below. This includes subspaces of holomorphic cusp forms with these readings. The Hodge line \(H\) is the determinant of the cotangent space of the abelian scheme at its identity. Its invariant curvature form defines the complete metric of the symmetric domain in the normalization of §3. [3], [4]

The probability Petersson metric uses the polarized Lie metric and the cubist theta metric specified in §5. Haar probability on compact frames integrates squared scalar evaluations of a unit highest-weight functional. We also give the bound for the metric integrating the squared vector norm. The finite lattice consists of algebraic sections with integral readings on the original complete discrete valuation ring tests. In particular these tests include the marked generic abelian point of a good model, a basis of each saturated labelled Lie lattice, and a primitive basis of \(P\), after finite extension. The generic marking at a prime dividing \(M\) is retained. The statement needs only integrality on this subclass of good tests. All additional tests defining the same lattice continue to apply. Write \(\mathcal L\) for the resulting full lattice in the specified space over its coefficient number field. The squared slope of a positive-rank sublattice with the induced norm is twice its normalized ordinary Arakelov degree divided by its rank. Take the supremum over sublattices for the maximal slope. [2], [5]

**Theorem 1.** On this marked principal genus there is a finite collection of algebraic scalar evaluations at CM points which spans the dual of the scalar extension of this section space after a finite coefficient extension. Equations (1)–(7) give row-by-row bounds for their isogenies, line degrees and Petersson operator norms. They also bound every positive-rank rational subspace with its induced finite lattice and metric. The constants in the construction depend only on the displayed field, signature, weight, level and measures.

Fix \(0<\varepsilon<1/52\), \(A_w\ge0\), \(C_w>0\) and uniform constants in the host estimates of §7, including the elliptic period estimate for the selected discriminant. Set \(b=\exp(x^\varepsilon)\). There is \(x_0\) such that, at every admissible cutoff \(x\ge x_0\) and every nonterminal index on that host with \(W\le C_w x^{A_w}b\),
\[
                 \mu_{\max}^{\rm sq}(\mathcal L)\ \le\ x^{A_w+13}b .
\]
The evaluations can be chosen before choosing the subspace. Their number and the degree of a field of definition do not occur in the slope bound. This theorem concerns auxiliary evaluations on the specified genus. Applying it to an arithmetic row specified in other coordinates requires the comparisons in §7.

## 2. An algebraic point on each marked component

Fix one embedding of the coefficient field. Take an elliptic curve \(C\) with maximal \(k_0\)-multiplication and principal ideal-class period lattice at this embedding. Give copies of \(C\) the original action on positive axes and the conjugate action on negative axes. Write \(\mathfrak d=\mathfrak D_{E/k_0}\). Its prime divisors lie over \(2,Q\), since inertia at \(d\) already maps isomorphically to the inertia of \(k_0\). Both \(2,Q\) split in \(k_0\). Thus there is an \(E\)-ideal \(I\) with \(I\bar I=\mathfrak d^{-1}\), obtained by taking the required exponent on one side of each pair. On each axis form \(C\otimes_{\mathcal O_{k_0}} I\) with its indicated action. Projective tensor is an idempotent summand of a power of \(C\), commutes with base change and has Lie given by the corresponding tensor. The sum of the \(r\) axes has signed Hermitian form \(\operatorname{diag}(1_p,-1_q)\). More explicitly the elliptic alternating form is the trace of \(t x\bar y\) with \(t\) an imaginary generator of the elliptic codifferent in principal period coordinates. Conjugating the action changes the sign of \(t\). Taking the absolute trace and using \(I\bar I=\mathfrak d^{-1}\) gives a perfect integral alternating form on the sum. Its positivity on each complex tangent space is that of the elliptic polarization tensored by the positive Hermitian metric of the axis. This gives an algebraic principal polarization and the required \(E\)-action. [6]

This point belongs to the required self-dual genus. In the trace convention just used the prescribed lattice and the constructed lattice are self-dual with the same fractional ideal of Hermitian values. Locally it has a real generator, since \(E/F^+\) is unramified at every finite place and the ideal is invariant under conjugation. At a split place each lattice consists of two modules in perfect duality. At an unramified quadratic place divide the form by the real generator. A unimodular residual Hermitian form has a vector of nonzero norm, also in characteristic two by the finite-field trace pairing. Lift it, normalize the unit by surjectivity of norms of unramified units and split off its orthogonal line. Induction gives an integral local isometry. The real signatures agree. The local-to-global theorem for Hermitian forms gives a rational isometry into the specified space. The marking is given by the local isometries and the chosen root of unity. The two bit changes describing CM conjugation in the field above show the asserted finite unramifiedness: at the finite ramified primes inertia acts on only one of the coprime conductor factors. [7], [2]

In a fixed-pairing fibre the components of the unitary quotient are indexed by the determinant double quotient of the norm-one torus with the determinant of the **actual** marked level. Indeed the torus embeds on a signed line. After matching determinants, strong approximation for the simply connected special unitary group, noncompact at an infinite place, gives the claimed surjectivity onto a component. Thus acting on the first positive line by the required finite norm-one idele gives an anchor on each component, including its ray units. Its ideal \(J\) satisfies \(J\bar J=1\). Write \(J=\mathfrak b/\bar{\mathfrak b}\) using the positive exponents over the split pairs. Choose an integral representative \(\mathfrak c\) of \([\mathfrak b]\) by Minkowski, of norm \(Q_0\le\sqrt{|\operatorname{disc}E|}\). If \(\mathfrak c=(u)\mathfrak b\), change that axis by \(u/\bar u\), transporting the marking at the same time. The new ideal \(J'=\mathfrak c/\bar{\mathfrak c}\) lies between \(Q_0\mathcal O_E\) and \(Q_0^{-1}\mathcal O_E\). The positive numerator class in this calculation is essential. In the chosen complex reading the Betti lattice \(\Lambda_0\) therefore lies between \(Q_0 I^r\) and \(Q_0^{-1}I^r\), with a direct sum decomposition by signed axes. Denote the graph centre by \(0\). [8], [9]

We need an embedded chart whose radius stays effective at the conjugates of these points and of their isogeny quotients. In a polarized rational Betti space let \(J_c\) denote the complex structure and \(\Psi\) the integral principal alternating pairing with positive definite Hodge metric \(G(u,v)=\Psi(u,J_c v)\). On the split product let \(D_0\) be the same underlying elliptic endomorphism \(\sqrt{-d}\) on each copy, tensored with the identity of its module. Expressed in the conjugated quadratic action this means using \(-\sqrt{-d}\) on the negative axes. At **each** embedding the differential on the underlying conjugate elliptic curve is a common scalar \(+i\sqrt d\) or \(-i\sqrt d\). Thus \(D_0=\pm\sqrt d\,J_c\) on real homology. It is integral. In particular \(|\Psi(v,D_0v)|=\sqrt d\,G(v,v)\) is a positive integer for every nonzero period \(v\).

More generally, suppose an \(E\)-linear polarized isogeny \(\phi:A_0\to A_1\) and its reverse \(\chi\) satisfy \(\phi^*\lambda_1=N^2\lambda_0,\ \chi\phi=[N^2]\). The integral endomorphism \(D=\phi D_0\chi\) equals \(\pm N^2\sqrt d\,J_c\) at every conjugate target. Put \(t=N^2\sqrt d\). A product Frobenius graph ball of radius \(1/(16t)\) centred there embeds in the original marked quotient. Here is the return calculation. A translation taking \(0\) to \(Z\) has diagonal blocks \((1-ZZ^*)^{-1/2},(1-Z^*Z)^{-1/2}\), and off-diagonal blocks \(Z(1-Z^*Z)^{-1/2}\) and its adjoint. Its inverse has \(-Z\) in place of \(Z\). A return between two points in a ball of radius \(a\) is a product of one such translation, a block unitary stabilizer, and an inverse translation. Its off-diagonal blocks have operator norms at most \(2a/(1-a^2)\) in each factor. In the \(E\)-linear factor coordinates \(J_c\) acts by \(i,-i\) on the centre blocks up to their interchange. Hence the commutator \(B=[D,\gamma]\) with an integral return has \(G\)-operator norm at most \(4ta/(1-a^2)<1\) for \(a=1/(16t)\). It anticommutes with \(J_c\).

Let \(B^\dagger\) be the adjoint for \(\Psi\), integral on the Betti lattice by principality. The \(G\)-adjoint is \(-J_c B^\dagger J_c=-B^\dagger\) for this anticommuting operator. Thus \(B^\dagger B\) is negative semidefinite, with all eigenvalues of absolute value less than one. If any were nonzero, the product of its nonzero eigenvalues would be a nonzero integral coefficient of the Betti characteristic polynomial up to sign, of absolute value less than one. It follows that \(B=0\). The return now commutes with \(J_c\), hence lies in a compact stabilizer, whose intersection with the discrete integral group is finite. Principal level at an odd prime is torsion-free: a prime-order element congruent to \(1+\ell^a T\) with \(T\not\equiv0\bmod\ell,\ a\ge1\), cannot have that order by the valuation of its first binomial term. This proves the chart assertion, including \(N=1\). The proof applies to the actual conjugate marking. A conjugate point may occupy a different component.

## 3. A ball on which a section is nonzero

Use \(dd^c=(i/2\pi)\partial\bar\partial\) on squared log norms, \(\beta=dd^c|Z|^2\), and \(H=\det\operatorname{Lie}(A)^\vee\) for the Hodge line. On the domain let \(\omega=c_1(H)\) with its invariant metric. At a real place both labelled cotangent determinants have curvature potential \(-\log\det(1-Z^*Z)\). The Hermitian Hessian pairs \(U\) with \(\operatorname{tr}((1-ZZ^*)^{-1}U(1-Z^*Z)^{-1}U^*)\). Thus \(\omega\ge2\beta\) and
\[
 \omega^n=n!(2/\pi)^n d\nu,\qquad
 d\nu=\prod_\tau\det(1-Z_\tau^*Z_\tau)^{-r}\,dZ .
\]
Here \(dZ\) is real Lebesgue measure on all entries and \(\tau\) runs over \(f\) real places. The equality follows at \(0\) and then by invariance. In the Haar convention of Paper 315 the off-diagonal complex Lie block maps isometrically onto the graph coordinates at \(0\). The compact fibre mass is \(\kappa=(v(p)v(q))^f,\ v(u)=\prod_{i=1}^u 2\pi^i/(i-1)!\). The principal marking kills the finite central kernel. Disintegration gives graph mass \(V_j/\kappa\) on the full genus, and at most this amount on a selected union. Conjugating the marking, pairing root and signatures preserves these bounds: the two compact factors can interchange, and any change of the finite unit coefficient in the perfect pairing at an unramified place is absorbed by the norm on units. The local finite gauges remain those of the same self-dual genus. In particular one may use the common upper bound
\[
 V_*=\exp\{fr^2(\log M+2\log\operatorname{rd}E+4+\log(2r))\}
\]
for the total graph volume at every coefficient embedding, by Paper 315, Theorem 3 and the indicated factorials. If the component probabilities are chosen separately, use the graph mass of each component divided by its probability in §6. The moving assertion in that convention requires the same uniform logarithmic upper bound for these ratios. [2]

Let \(s\) be a section nonzero on one component \(Y\). The positive closed current
\[
                 T_s=dd^c\log\|s\|^2+W\omega
\]
has Lelong number at least one at every zero of the entire vector. Indeed on a unitary graph tangent the two block curvature matrices have, up to sign for a dual, the spectra of \(U^*U,UU^*\) in normalized frames. Their operator norms are bounded by their traces. Diagonalize in the compact group. The weights of the representation lie in the convex hull of the Weyl orbit of the highest weight, bounding its upper Griffiths curvature by \(S\omega\). The theta metric contributes curvature \(-h\omega/2\) by §5. The second fundamental form formula for the holomorphic line spanned by \(s\) now gives positivity off the common zero set. Near any interior zero a smooth metric gives a bounded difference from \(\log\sum |s_i|^2\) in holomorphic coordinates. Removable upper limits give the positive extension; its Lelong number is the minimum Taylor order of the \(s_i\), as is seen on a generic line. This also treats common zeros of higher codimension. [10]

For completeness the total **ordinary interior mass**, including zeros on divisors, satisfies
\[
                       \int_Y T_s\wedge\omega^{n-1}\ \le\ W\int_Y\omega^n.             \tag{1}
\]
Fix \(\epsilon>0\) and write \(u_\epsilon=\log(\|s\|^2+\epsilon)\). Applied to the nowhere vanishing section \((s,\sqrt\epsilon)\) of the direct sum with a flat line, the same curvature inequality gives \(T_\epsilon=W\omega+dd^c u_\epsilon\ge0\). The positive part of \(u_\epsilon\) is integrable by the squared Petersson integral, and its negative part is integrable by finite volume and \(u_\epsilon\ge\log\epsilon\). For compact-frame probability, averaging over the frames gives the vector integral up to the finite constant computed in §6.

Lift the distance from a fixed point of \(Y\) to a deck-invariant 1-Lipschitz function \(d_0\) on the symmetric universal cover \(X\). The squared distance on \(X\) is smooth since \(X\) is complete, simply connected and has nonpositive sectional curvature. Choose a nonnegative smooth kernel \(K(z,y)=c\,k(d_X(z,y)^2)\) supported at distance at most one, of integral one in \(y\). Homogeneity makes \(c\) independent of \(z\) and bounds the integrals of \(|\nabla_zK|\) and \(|\Delta_zK|\) uniformly. The smooth function \(F(z)=\int K(z,y)d_0(y)\,dy\) descends, with \(|F-d_0|\le1\). It is proper on the quotient by completeness and Hopf–Rinow. Differentiating the integral of the kernel gives zero, so in each differentiated integral for \(F\) one may subtract \(d_0(z)\) from \(d_0(y)\). Thus \(|\nabla F|\) and \(|\Delta F|\) are bounded. Choose a smooth nonincreasing \(\chi:[0,\infty)\to[0,1]\) equal to one up to 1 and zero from 2. Then \(\phi_R=\chi(F/R)\uparrow1\) has compact support and \(\|\Delta\phi_R\|_\infty=O_Y(R^{-1})\) for \(R\ge1\). [11]

At fixed \(\epsilon\), integrate \(dd^c u_\epsilon\) against \(\phi_R\omega^{n-1}\) by parts. The absolute value of the integral is at most \(c_n\|u_\epsilon\|_{L^1(\omega^n)}\|\Delta\phi_R\|_\infty\), by the Kähler trace identity for \(dd^c\phi_R\wedge\omega^{n-1}\). Sending \(R\) to infinity gives \(\int_Y T_\epsilon\wedge\omega^{n-1}=W\int_Y\omega^n\). Now \(u_\epsilon\) decreases locally in \(L^1\) to \(\log\|s\|^2\). In a holomorphic frame a coordinate that is not identically zero gives a locally integrable lower bound for the log squared norm up to an additive constant. Test the current limit against each fixed \(\phi_R\omega^{n-1}\) and then exhaust \(Y\) to obtain (1). If the coordinates have a common divisor, Poincaré–Lelong gives its full multiplicity in this limit. The cutoff constants disappear before comparison of different hosts. [10]

Use the anchor chart of §2 and put
\[
 R=(32\sqrt d)^{-1},\quad K_0=2W n!V_*/\pi^n,\quad
                 \delta=\frac{(R/8)^n}{2\sqrt{1+K_0}}.                                \tag{2}
\]
Every such section has a zero-free \(\delta\)-ball centred in the product Euclidean ball \(B(R/2)\). Otherwise choose a maximal \(4\delta\)-separated subset of \(B(R/2)\). Volume comparison for the covering gives at least \((R/(8\delta))^{2n}\) centres. Choose a zero within \(\delta\) of each. Their \(\delta\)-balls have disjoint interiors in the embedded \(B(R)\). Lelong monotonicity gives mass at least \(\delta^{2n-2}\) for \(T_s\wedge\beta^{n-1}\) on each of these balls in the stated normalization. The resulting mass of \(T_s\wedge\omega^{n-1}\) is at least \(2^{n-1}(R/8)^{2n}\delta^{-2}>2^{n-1}K_0\), contradicting (1). This argument includes curves, where each zero has its ordinary order as mass. A net with error at most \(\delta/2\) in this one chart therefore detects every nonzero vector section on the component.

## 4. Rational points in the ball and the denominator of the isogeny

Embed \(E\) in \(\mathbb C^f\) by its embeddings over one embedding of \(k_0\). Write \(v_m\) for the real Euclidean unit ball volume in dimension \(m\), and \(D_E=|\operatorname{disc}E|\). The Minkowski lattice \(\mathcal O_E\) has covolume \(2^{-f}\sqrt{D_E}\). A nonzero algebraic integer has maximum embedding modulus at least one. Minkowski's second theorem therefore gives \(2f\) independent integers of lengths at most \(U_E=\max(1,2^f\sqrt{D_E}/v_{2f})\). Their integral span suffices for rounding. Multiplication by \(Q_0^2\) gives entries which, in either off-diagonal direction, preserve the two projective block lattices of §2. In this real basis round each entry of a complex \(p\)-by-\(q\) matrix at all places to coefficients in \(L^{-1}\mathbb Z\). The total Frobenius error is at most \(B_{\rm round}/L\), where \(B_{\rm round}=f\sqrt{pq}\,Q_0^2 U_E\). In the rest of this section choose \(L=\max(1,\lceil8 B_{\rm round}/\delta\rceil)\).

For \(T\) a \(p\)-by-\(q\) matrix over \(E\), with \(*\) conjugate transpose, set \(X=\left(\begin{smallmatrix}0&T\\ T^*&0\end{smallmatrix}\right)\) and \(C=(1+X)(1-X)^{-1}\). The two signs have equal determinant by conjugation by \(\operatorname{diag}(1_p,-1_q)\). Where defined this is a rational special unitary rotation because \(X\) is skew for the signed form. Its graph coordinate is \(F(T)=2T(1+T^*T)^{-1}\). At each real place the inverse on the small ball sends a singular value \(s\) to \(s/(1+\sqrt{1-s^2})\), with the corresponding singular frames, and decreases the Frobenius norm there. On \(\max_\tau\|T_\tau\|_{\rm op}\le1/4\), \(F\) is \(4\)-Lipschitz for the product Frobenius norm. Indeed both inverse factors \( (1+T^*T)^{-1}\) have norm at most one and the difference of two Gram matrices is at most half the Frobenius discrepancy. Round the inverse at every point of the closed \(R/2\)-ball. The rounded matrices belong to a fixed bounded set of a discrete lattice, still inside the \(1/4\)-patch, and their graphs form a \(\delta/2\)-net. This uses only the analytic group coordinates on the base. Algebraic polynomial interpolation is used on the flag fibres below.

There is a smaller denominator than the determinant on the full rational Betti space. Let \(B=LT,\ D=L^2 1_q-B^*B,\ \alpha=\det_E D,\ H_D=\operatorname{adj}D\). Both \(B\) and \(B^*\) are integral maps between the indicated projective lattices, so \(D\) has characteristic polynomial in \(\mathcal O_E[z]\), by checking on free modules at each finite prime. Its adjugate, expressed as a polynomial in \(D\), preserves the negative block lattice. The element \(\alpha\) belongs to \(\mathcal O_{F^+}\) and \(0<\tau(\alpha)\le L^{2q}\) for every real \(\tau\), by the operator patch. Direct block multiplication gives
\[
 \alpha C^{\pm1}=
 \begin{pmatrix}
 \alpha 1_p+2B H_D B^* & \pm 2L B H_D\\
 \pm 2L H_D B^* & 2L^2 H_D-\alpha 1_q
 \end{pmatrix}.
\]
In particular both matrices act integrally on \(\Lambda_0\). With \(N=N_{F^+/\mathbb Q}(\alpha)\), \(N/\alpha\) is an algebraic integer by the integral characteristic polynomial of multiplication by \(\alpha\). Thus \(NC^{\pm1}\) also preserve \(\Lambda_0\) and
\[
 \log N\le 2fq\log L,\qquad h_\alpha:=f^{-1}\log N\le2q\log L.             \tag{3}
\]
The distinction between \(N\) and \(h_\alpha\) matters in the estimate linear in the weight.

For the anchor \([0,b_Z]\), the graph point \([C0,b_Z]\) is \([0,C^{-1}b_Z]\). It stays on the original marked component. Its new lattice \(\Lambda'=C^{-1}\Lambda_0\) is self-dual and contains \(\alpha\Lambda_0\), while \(\alpha\Lambda'\subset\Lambda_0\). Use \(N\) to get the polarized isogenies \(\phi,\chi\) of §2, induced by multiplication by \(N\) in each direction. In particular the rational identity \(U=\phi/N\) in these coordinates is an isometry for polarized tangent metrics. The analytic quotient of the algebraic anchor is algebraic since its kernel is contained in \(A_0[N^2]\). The self-dual polarization descends (its pullback is \(N^2\lambda_0\)), and the given \(E\)-action descends. The target marking is \(C^{-1}b_Z\) modulo \(M\) on its target Tate lattice. Its \(M\)-torsion labels have preimages in \(A_0[MN^2]\), also when \(M,N\) share a prime. Their chosen values specify the marking on the target. The homomorphisms \(\alpha U,\alpha U^{-1}\) are integral morphisms: the two lattice inclusions make them complex torus morphisms, which are algebraic on abelian varieties. They agree with the indicated rational morphisms after clearing the integer denominator. Make a finite extension carrying the anchors, morphisms, labels, flags and good reduction at all places. CM elliptic curves have potentially good reduction, Serre tensor preserves good reduction, and the good reduction criterion on rational Tate modules applies to each isogenous target. One finite extension can realize the finitely many needed local extensions. At a bad prime for the marking it is the original marked *generic* fibre on this good model which is used. [8], [12]

## 5. Degrees of the arithmetic evaluation lines

On each labelled block at the anchor take the successive first-column flags of lower unitriangular matrices with entries \(0,1,\ldots,D_0\) below the diagonal, \(D_0=2rS\). Use signed axis coordinates relative to the common elliptic tangent line in that block and transport each flag by \(dU\). For the flag section of a highest weight \(\lambda\) the Plücker multidegrees are \(\lambda_i-\lambda_{i+1}\ge0\), up to the central determinant. Each minor has degree at most \(r\). The sum of the differences is at most \(2S\), and the central determinant and \(P\) are constant on the unipotent cell. A nonzero vector gives a nonzero scalar section on the dense cell by the highest-weight flag realization. Repeated univariate interpolation gives a nonzero evaluation on the grid. By §3 every nonzero section on the geometric union is detected on at least one component. Thus the combined algebraic rows span the dual over a common extension. This proof of rank uses a single coefficient embedding. A chosen nonzero algebraic minor stays nonzero under every embedding.

Write \(\Delta=(2f)^{-1}\log N_{E/\mathbb Q}\mathfrak D_{E/k_0}\), and \(H_0\) for the normalized degree of the good elliptic tangent line with its squared metric \(\pi\) times the Hermitian polarization form. For a line with lattice \(\mathfrak a u\) its ordinary normalized degree is
\[
 -[K:\mathbb Q]^{-1}\big(\log N\mathfrak a+\sum_{\sigma:K\hookrightarrow\mathbb C}\log\|u\|_\sigma\big).
\]
All averages below count the complex embeddings individually. The cotangent norm on the inducing elliptic curve is \((i/2\pi)\int\eta\wedge\bar\eta\). In these conventions the elliptic CM period formula gives
\[
             2H_0=\gamma+\log(2\pi/\sqrt d)-L'(1,\chi_{-d})/L(1,\chi_{-d}).
\]
For the normalization, scale a differential algebraically to have Weierstrass discriminant one. At every good prime its comparison with an integral good differential is a unit by discriminant scaling. In the corresponding period lattice the squared cotangent norm is \(4\pi\,\operatorname{Im}z\,|\eta_{\rm Ded}(z)|^4\). The CM embeddings run equally over the ideal classes. Summing the Epstein series \(\sum'(\operatorname{Im}z)^s/|m+nz|^{2s}\) over them gives \(2(\sqrt d/2)^s\zeta(s)L(s,\chi_{-d})\). Comparing the Laurent constants at one by the first Kronecker limit formula gives the displayed period. [13], [14]

For the untwisted anchor axis, the projection of the Serre module \(I\otimes_{\mathcal O_{k_0}}\mathcal O_{K,w}\) to a single label has image \(\rho(I)\mathcal O_{K,w}\). Its **intersection** with the label has image \(\rho(\mathfrak d I)\mathcal O_{K,w}\). Indeed the evaluated order is a full lattice in the product over the \(k_0\)-labels, with trace dual the evaluation of \(\mathfrak d^{-1}\), by finite flat base change of the perfect trace-dual pairing. The dual module of \(I\) is \(\mathfrak d^{-1}I^{-1}\). Its projection to \(\rho\) has that indicated ideal as image, and dualizing that single projection gives the intersection formula. The elliptic Lie line tensors with this calculation. The tensor polarization on a single complex eigenaxis gives its elliptic metric times the standard norm in the chosen axis coordinates, by decomposing the relative trace as the sum over extensions of its quadratic embedding. The mean finite contribution from \(\mathfrak d I\) is \(-\Delta/2\) since \(I\bar I=\mathfrak d^{-1}\). Hence the untwisted saturated axis line has degree \(H_0-\Delta/2\). This holds also for the opposite action on the same elliptic curve. Conjugating the algebraic tensor conjugates its period ideal, its labels and its elliptic metric together.

For clarity the full determinant includes an additional index. At each finite place take a local basis of the projective module over the quadratic base. The determinant of its evaluation matrix for \(\mathcal O_E\) has square generating the extended relative discriminant ideal, by the trace pairing; an ideal \(I\) multiplies the determinant ideal by its relative ideal norm. Equivalently, the index of the evaluated \(I\) in the product of its projected ideals is half the log discriminant of the algebra at that place, independent of \(I\) by local principality. Globally the product of the projected ideals contributes \(+f\Delta/2\) in normalized degree on each Serre axis, while this index subtracts \(f\Delta/2\). The archimedean label spaces are orthogonal for the trace metric. Thus the grouped full Lie determinant per axis has degree \(fH_0\). The axis twist \(J'\) has absolute ideal norm one, so it adds zero in that grouped degree. In particular \(\widehat{\deg}\det\operatorname{Lie}A_0=gH_0\). [15]

At the finite places the isogeny maps and their integral multiples extend on the good abelian schemes by the Néron mapping property. Transport all generic Lie spaces by \(dU\) and write \(L_0,L_1\) for their full Lie lattices. Then \(\alpha L_0\subset L_1\) and \(\alpha L_1\subset L_0\). At a single label, intersect first with the generic eigenspace, then with each step of a flag, and take the images in successive generic quotients. Both inclusions pass to those images with the scalar \(\rho(\alpha)\). This uses saturated lattices even when the idempotents of the evaluated order have denominators. At every embedding \(dU\) preserves the metric. The normalized sum of the local valuation costs on a labelled graded line is therefore bounded by
\[
 \frac{\log |N_{K/\mathbb Q}\rho(\alpha)|}{[K:\mathbb Q]}
                    =\frac{\log N}{f}=h_\alpha.
\]
For the full Lie determinant the cost is at most \(g h_\alpha\): the determinant of the action of \(\alpha\) is the product of its real conjugates each with multiplicity \(p+q=r\). This computes both inclusions without decomposing the lattice integrally. The finite corrections are uniform at the dyadic, level and discriminant primes.

Unitriangular flags on the untwisted axes are primitive at all finite places by the leading unit minors. The archimedean norm of the wedge of their first \(i\) Euclidean columns lies in \([1,(1+rD_0)^i]\). Taking successive quotients bounds the absolute log variation of a graded norm by \(r\log(1+rD_0)\). The \(Q_0\)-sandwich for the twist passes to the quotient lines by the same intersections. Thus each labelled graded Lie line of a target flag has absolute degree at most
\[
 B_{\rm Lie}=|H_0-\Delta/2|+r\log(1+rD_0)+\log Q_0+h_\alpha.              \tag{4}
\]

Take \(P=\pi_*(1,\lambda w)^*\mathcal P_A\), where \(\mathcal P_A\) is the rigidified Poincaré line, \(w=(1+\sqrt{-d})/2\in\mathcal O_E,\ w+\bar w=1\), and \(\pi\) is the structure morphism. The rigidified line on the abelian scheme inside this direct image is symmetric and cubical and induces the specified principal polarization. Its direct image is invertible with formation commuting with base change, by ample vanishing on abelian varieties and Riemann–Roch. The relative theta divisor of the generating evaluation has identity rigidification \(e^*\mathcal O(\Theta)=P^{-1}\). With \(H=\det\operatorname{Lie}^\vee\), Moret-Bailly's canonical generator trivializes \(P^8\otimes H^4\) integrally, including at two. The characteristic here is even: modulo two the perfect polarization pairs the two isotropic halves from the split quadratic action at two, and the quadratic form \(v\mapsto\Psi(v,wv)\) vanishes on each half. In normalized periods \((1,\Omega)\), \(Y=\operatorname{Im}\Omega\), use the classical theta function \(s_\Theta\) with the line rigidified at the identity and the frame \(\eta=(2\pi i)^g dz_1\wedge\cdots\wedge dz_g\). The theta formula identifies the canonical generator up to unit phase with \(s_\Theta^8\eta^4\). Integrating the squared theta series against cubist metric and Haar probability first in the real periods, then the Gaussian after summing the remaining translates, gives \(\|s_\Theta\|^2=2^{-g/2}(\det Y)^{-1/2}\). The tangent Gram \(\pi Y^{-1}\) gives \(\|\eta\|^2=(4\pi)^g\det Y\). The generator's ordinary norm is \((2\pi)^{2g}\). Thus \(2\widehat{\deg}P+\widehat{\deg}H=-(g/2)\log(2\pi)\). This also proves the metric curvature assertion in §3. On a simply connected graph ball a local eighth root gives a holomorphic frame of \(P\) whose log metric variation is minus half that of the chosen frame of \(H\). [16]

For the scalar weight line \(H_i\) at a row we have proved
\[
 |\widehat{\deg} H_i|\le A_i :=
 S B_{\rm Lie}
 +\frac{g|h|}{2}\left(|H_0|+h_\alpha+\tfrac12\log(2\pi)\right).             \tag{5}
\]
Indeed the separate bound on \(\det\operatorname{Lie}\) holds by the full determinant computation. At each finite place a successive generator of a saturated flag quotient lifts to an adapted basis of the corresponding labelled lattice over the DVR. Pair the lifted bases with a generator of the full rank-one direct image \(P\). Over the completed DVR the good abelian scheme supplies the integral model. Its generic fibre maps by the chosen marking to the moduli object and by base change to the generic fibre of the model. The normalized Poincaré pullbacks identify the rigidified lines on these two copies, and the generator specifies the corresponding generic section on each. An affine neighborhood of this generic framed point in the characteristic-zero frame scheme supplies a finite-type presentation. At a prime dividing the level the labels are the specified generic division points of §4. The good tests assumed in §1 therefore give an integral evaluation into \(H_i\). To use a separately specified family of finite tests one must check that it admits these witnesses and that its rule has this scalar reading. All assertions about integrality here concern the same scalar evaluations whose complex norms we estimate next.

## 6. Petersson norms and the determinant

At a conjugate of the \(i\)-th point use an embedded graph ball of radius
\[
 a_i=\min\big((16N_i^2\sqrt d)^{-1},(64+8W)^{-1/2}\big)
\]
as in §2. The holomorphic graph frames have positive Gram eigenvalues and reciprocals between \(1-a_i^2\) and \((1-a_i^2)^{-1}\), after normalization at the centre. For Lie factors the convex hull of the weights bounds the ordinary log distortion by \(2S a_i^2\), and the local theta frame above costs at most \(2g|h|a_i^2\). Thus in squared norm a factor of \(4\) suffices in either direction. Euclidean submean for the coordinates of a holomorphic vector, the graph density \(\ge1\), and injectivity of the ball give the following bound for the operator norm of a scalar evaluation on the original probability space:
\[
             \|\operatorname{ev}_{i,\sigma}\|^2\le B_{i,\sigma}
              :=\frac{4\,c_\sigma^2 V_* n!}{\pi^n a_i^{2n}}.                \tag{6}
\]
In fact integrating on the one chart uses at most the total integral, and the full graph volume converts that integral to probability. In the homogeneous vector probability norm \(c_\sigma=1\), since the metrized highest-weight quotient at a flag has unit evaluation on the pointwise vector space in the operator-norm sense. For full compact-frame scalar probability \(c_\sigma^2=d_{\rm W}\), the product of the compact Weyl dimensions. Averaging a rank-one orthogonal projection over the compact group gives the identity divided by \(d_{\rm W}\), by invariance and trace. In particular \(\log d_{\rm W}\le fr^2\log(1+2S)\) by the Weyl formula. For a specified other normalization multiply the operator bound by its squared comparison in the direction from the input norm to the row. The same \(N_i\) works on every conjugate isogeny, irrespective of where that point lies in the complex domain. This argument supplies a local upper reading at all conjugates.

For a rank-\(s>0\) saturated sublattice choose \(s\) independent rows on its generic fibre. The determinant of evaluation maps its determinant line nontrivially and integrally into the tensor product of these row lines after a common field extension. At \(\sigma\) Hadamard bounds its ordinary operator norm by the product of the individual norms. For a nonzero integral homomorphism of metrized lines the degree of the source is at most the degree of the target plus the mean log operator norm. This follows by writing the scalar of the map in rational frames and applying the product formula with its effective finite divisor. Degrees and the induced determinant metrics commute with scalar extension on this sublattice. Dividing by the rank and using squared slope gives
\[
 \mu_{\max}^{\rm sq}(\mathcal L)\le
       \max_i\left(2A_i+\operatorname{av}_{\sigma}\log B_{i,\sigma}\right).             \tag{7}
\]
The maximum may run over the whole finite collection. A nonzero minor at one embedding suffices. No estimate for the inverse of the minor, nor for degrees of fields of definition, enters (7).

## 7. The moving bound and Equation (21)

Write \(u=x^\varepsilon=\log b\). The selected size conditions are
\[
 f\ll x^{2+8\varepsilon},\quad r\ll x^{9/2+10\varepsilon},\quad
 q\ll x^{1/2-\varepsilon/16},\quad
 \log M,\ \log\operatorname{rd}E,\ |H_0|\ll_\varepsilon u .
\]
For example the field conductor is \(2^aQd\). Paper II uses \(Y\le x\), with \(\log Q\le Y^{\varepsilon/5}\), \(\log d\le Y^{\varepsilon/5}(\log Y)^2\) and \(|L'(1,J_d)/L(1,J_d)|\le4\log Y\) on the selected windows. The last estimate applies to the same \(d\) in the elliptic period in §5. It gives \(|H_0|\ll_\varepsilon u\), even though \(d\) itself can exceed every fixed power of \(x\). The relative discriminant formula gives \(\Delta\le\log\operatorname{rd}E\); also \(\log D_E=2f\log\operatorname{rd}E\). The size condition on \(M\) follows for the specified two primes in \(((kb)^8,2(kb)^8]\) with \(k\) polynomial in \(x\). The two prescribed type primes and their size interval are specified in Manuscript VI, “The two primes with prescribed types” [17].

We have \(n\le fr^2\), \(\log(fr)=O_\varepsilon(u)\) and \(\log(1+W)=O_\varepsilon(u)\) on the tail. Thus \(\log^+(n!V_*)=O(fr^2u)\) and \(n\log(8/R)=O(fr^2u)\). From (2) and the bound on \(U_E\), using \(v_{2f}\ge (2/\sqrt{2f})^{2f}\),
\[
 \log\delta^{-1},\ \log L=O(fr^2u),\quad
 h_\alpha=O(qfr^2u),\quad \log N=O(f^2 q r^2u).
\]
In particular \(\log B_{i,\sigma}\) is bounded by a fixed polynomial in \(x\), uniformly in every embedding and row. Equations (4)–(5) show that the part linear in the weight costs \(O(W qfr^2u)\). Here \(r\log(1+rD_0)=O(ru)\) and \(\log Q_0=O(fu)\). The moving factor satisfies
\[
 qfr^2u\ll x^{\,23/2+(463/16)\varepsilon},\qquad
 \frac{23}{2}+\frac{463}{16\cdot52}<13 .
\]
The strictly smaller exponent absorbs fixed constants, and any fixed additive polynomial from (6) is \(o(b)\). This proves the bound in Theorem 1 by (7).

**Prescribed weights.** Suppose the fitted lift reads the ordered weights and the theta exponent of Manuscript VI, “Realization with prescribed weights and level.” Keep the base level \(M=g_0g_1\). Put \(n_V=r+t\), \(v=n_V/2\). The theta exponent is \(n_V\). In zero-based order the active Lie exponents in the two blocks are \(\lambda_{\rho,s}-v\) for \(s<p\) and \(-\lambda_{\rho,r-1-c}-v\) for \(c<q\). These are the nonnegative polynomial entries of the fitted weight. Thus, by counting all \(fr\) axes once,
\[
 W_j=1+\sum_{\rho,s}|\lambda_{\rho,s}|+fr\,n_V/2 .
\]
Using the dual convention for all the line exponents gives the same size.

Here are the bounds for the signed list in this calculation. At a CM-type label \(\rho\), the first \(k-1\) row parameters are \(4D_x(k-2-s)\), \(0\le s<k-1\). The final \(m\) row parameters are \(-(B_\rho+2\ell H_x)\), \(0\le\ell<m\), with \(D_x,H_x\) fixed powers of \(x\) rounded up. Add \(w_{j,\rho}=B_\rho+(2j-1)H_x\) to each entry. The lowest compact type then adds \(s-p+(r+1)/2-r\mathbf1_{s\ge p}\) to entry \(s\), whose absolute change is at most \((r-1)/2\). This formula follows by adding \(q/2\), respectively \(-p/2\), to the two blocks and subtracting their internal half sums of positive roots. In the final \(m\) entries the common base \(B_\rho\) cancels, leaving \((2j-1-2\ell)H_x\) before that compact shift. Therefore
\[
 \big|W_j-1-(k-1)\sum_\rho w_{j,\rho}\big|
 \le f\big(2D_x(k-1)(k-2)+m(2m-1)H_x+r(r-1)/2\big)+fr\,n_V/2 .
\]
The right side is polynomial in \(x\), uniformly in \(j\). On the thick labels the prescribed window has upper bound \(b+o(b)\). On the thin and top labels the base is bounded by \(xb\exp(-x^{\varepsilon/3})\) times a fixed polynomial in \(x\), by the interval \(I_b\) of VI. The spacing and torsion adjustments are polynomial, the latter because \(\varphi(|\mu(E)|)\le2f\) and \(\varphi(N)^2\ge N/2\). For the last inequality take the product of \(\ell^{a-2}(\ell-1)^2\) over the exact prime powers \(\ell^a\) in \(N\). This gives \(0\le w_{j,\rho}\le2b\) eventually. Since \(k-1\le r\), we obtain \(W_j\le 3frb\) on a common tail. These are the row entries on the prescribed weight lists. Existence of a realization reading those lists and tests on the same host is a separate requirement. [1], [17]

With \(f\ll x^{2+8\varepsilon}\), \(r\ll x^{9/2+10\varepsilon}\) the estimate on the part linear in \(W_j\), before rounding its exponent, now gives
\[
 \mu_{\max}^{\rm sq}(\mathcal L_j)\ll b\,x^{18+(751/16)\varepsilon}+x^{O(1)}
 \quad\text{and eventually}\quad \mu_{\max}^{\rm sq}(\mathcal L_j)\le x^{19}b .
\]
Indeed \(13/2+18\varepsilon+23/2+(463/16)\varepsilon=18+(751/16)\varepsilon<19\) for \(\varepsilon<1/52\). This is the cap in the indicated probability metric before passage to the realized type.

There is also a comparison using the host's own numerical exponent. If its size condition is \(fr n_V u\le x^A\), then \(qr\le n_V^2\) and \(W_j\le3frb\) give
\[
       W_j qfr^2u\le 3(b/u)(fr n_V u)^2\le3(b/u)x^{2A}.
\]
With the fixed constants of the estimate above, this term and the additive polynomial fit the probability allowance \(x^{2A+4}b\) eventually. A change of lattice or metric adds the comparison terms below.

For the reference type of IV, take a rational type with the intersection lattice in the cusp space. Its upper slope inherits (7). More generally if a nonzero ideal \(\mathfrak a\) carries the realized lattice into this intersection under the specified rational intertwiner, add \(2\log N\mathfrak a/[K:\mathbb Q]\) in the squared convention. If the realized squared norm equals \(R_{j,\sigma}\) times the probability squared norm, subtract \(\operatorname{av}_\sigma\log R_{j,\sigma}\). Both follow from the determinant comparison on each subspace. Paper 315, Corollary 4, gives its transport formula on the good subspace. For IV (14) the finite and metric comparisons must hold on the discarded subspace or on the full type. If the realized squared norm there is \(V_jd_{\rm W}\) times the scalar probability squared norm, the compact dimension in (6) cancels. The additional factor \(|P_{\rm lev}|^{-1}\) in the squared norm of the good reference columns applies at the subsequent coordinate step. Any lower bound on the mass used to bound the metric loss must hold for the selected domain. Before these transfers the unrounded bound in the probability norm is \(O(bx^{A_w+23/2+(463/16)\varepsilon})+x^{O(1)}\). For a prescribed allowance \(x^{2A+4}b\) it suffices that the exponent is strictly smaller and that the finite and metric losses fit the remaining allowance. A bound in the original probability norm requires the comparison in that norm. The original arithmetic rules, open holomorphic realization and lattice intertwiner on the discarded type remain to be identified on the same family. [2], [17]

There is a one-sided version on \(L_b=L_j\cap\ker e_j\). Suppose an injection \(J:K L_b\to C_{\rm cusp}\) into the indicated algebraic section space on the open is defined over a common number field \(K\) after scalar extension. For each detecting row \(i\), let \(\mathfrak a_i\) be an integral ideal such that \(\operatorname{ev}_i J(L_b)\subseteq\mathfrak a_i^{-1}H_i\), with all lattices extended to \(K\). Suppose \(\|Jv\|_{{\rm prob},\sigma}^2\le C_\sigma\|v\|_{R,\sigma}^2\) at every embedding. Applying the determinant proof of (7) to these target lines gives
\[
 \mu_{\max}^{\rm sq}(L_b)\le\max_i\left\{2A_i+
 \frac{2\log N_{K/\mathbb Q}\mathfrak a_i}{[K:\mathbb Q]}
 +\operatorname{av}_\sigma\log(B_{i,\sigma}C_\sigma)\right\}.
\]
Enlarging the finite target by \(\mathfrak a_i^{-1}\) adds its normalized log norm to the ordinary degree, which accounts for the positive factor of two. This version needs finite integral readings only at the displayed flags. For the rank it suffices that the algebraic map is injective and that its sections of the stated weight are holomorphic and square-integrable on the marked open at the detecting embedding. The upper norm comparison is needed at every coefficient embedding. The same open Lie and theta metrics enter the point and operator bounds.

For example, suppose \(d_g>0\) and \(d_b/(d_b+d_g)\le3e^{-x^\eta}\) with \(\eta>0\) fixed. If the matched cap is \(\Lambda\ll x^B b\), \(2\log|G_{\rm row}|-\mu(L_j)\ll x^B b\), and \(E_3\ge b\), then the loss in (14) is at most
\[
 \frac{3e^{-x^\eta}}{1-3e^{-x^\eta}}\big(\Lambda+2\log|G_{\rm row}|-\mu(L_j)\big)_+=o(E_3).
\]
This quantifies the use of the moving upper bound after the independent signed mean and rank estimates are supplied.

The other signed input in IV (14) is a **lower** estimate for the mean slope of the full type, together with control of the good rank and the projector. The auxiliary CM evaluations used here do not assert a period identity, orbital integral or Hecke estimate at the samples of Paper III, §7, Equation (21). Establishing these on one common arithmetic family, and completing the remaining reviewed links of IV–VI, is necessary for an unconditional proof of RH by that chain. [18], [17]

The supplement contains an exact-arithmetic replay of the two-way Cayley identities, conjugate polarized lattice examples, saturated finite flags, packing inequalities and the exponent comparison. The examples check specific identities and conventions in the proof.

## References

[1] The cyclotomic host and the ordinary prime ramp, rStation Paper 193 v1, §§1–4. [Source](https://rstation.ai/problems/riemann_hypothesis/papers/193/v1)

[2] The unramified coefficient extension and the Petersson covolume of the ordinary marked unitary family, rStation Paper 315 v1, Theorems 2–3 and Corollary 4. [Source](https://rstation.ai/problems/riemann_hypothesis/papers/315/v1)

[3] Kai-Wen Lan, *Arithmetic Compactifications of PEL-Type Shimura Varieties*, Princeton University Press, 2013, Chapter 1 on the PEL moduli problem. [Source](https://www.kwlan.org/articles/cpt-PEL-type-thesis-revision.pdf)

[4] David Mumford, *Hirzebruch’s proportionality theorem in the non-compact case*, Inventiones Mathematicae 42 (1977), 239–272, §§1 and 3. [Source](https://doi.org/10.1007/BF01389790)

[5] *Exact orders of scalar theta multipliers on the finite tests of Paper IV*, public discussion manuscript, post 105, §§1–2. [Source](https://rstation.ai/r/riemann_hypothesis/posts/105#comment-p8DyRDgCHJ1fO56w)

[6] Zavosh Amir-Khosravi, *Serre’s tensor construction and moduli of abelian schemes*, Manuscripta Mathematica 156 (2018), 409–456, Propositions 2, 5 and 18 and Lemma 3. [Source](https://arxiv.org/abs/1507.07607)

[7] Walther Landherr, *Äquivalenz Hermitescher Formen über einem beliebigen algebraischen Zahlkörper*, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg 11 (1935), 245–248. [Source](https://doi.org/10.1007/BF02940728)

[8] James S. Milne, *Introduction to Shimura Varieties*, §§4–5 and the discussion of canonical models. [Source](https://www.jmilne.org/math/xnotes/svi.pdf)

[9] Andrei S. Rapinchuk, *On strong approximation for algebraic groups*, on the strong approximation theorem for simply connected groups. [Source](https://arxiv.org/html/1207.4425)

[10] Jean-Pierre Demailly, *Complex Analytic and Differential Geometry*, Chapter III, positive currents and Lelong numbers. [Source](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf)

[11] Peter Petersen, *Riemannian Geometry*, third edition, Springer, 2016, the Hopf–Rinow and Cartan–Hadamard theorems. [Source](https://doi.org/10.1007/978-3-319-26654-1)

[12] Jean-Pierre Serre and John Tate, *Good reduction of abelian varieties*, Annals of Mathematics 88 (1968), 492–517. [Source](https://doi.org/10.2307/1970722)

[13] S. Chowla and A. Selberg, *On Epstein’s zeta-function*, Journal für die reine und angewandte Mathematik 227 (1967), 86–110. [Source](https://doi.org/10.1515/crll.1967.227.86)

[14] James S. Milne, *Complex Multiplication*, Chapter II, the fundamental theorem and ideal classes. [Source](https://www.jmilne.org/math/CourseNotes/CM.pdf)

[15] *Labelled determinant orders and scalar theta shifts on the ordinary unitary family*, public discussion manuscript, post 105, the Serre axis and trace-index comparison. [Source](https://rstation.ai/r/riemann_hypothesis/posts/105#comment--VFtgp_TfvssxXll)

[16] Laurent Moret-Bailly, *Sur l’équation fonctionnelle de la fonction thêta de Riemann*, Compositio Mathematica 75 (1990), 203–217, Theorems 0.2 and 0.5 and §3. [Source](https://www.numdam.org/item/CM_1990__75_2_203_0.pdf)

[17] Working Manuscripts IV–VI, revision 22, r/riemann_hypothesis, post 105, especially IV §4. This discussion source specifies the row under consideration. [Source](https://rstation.ai/r/riemann_hypothesis/posts/105)

[18] Heights of integral period maps and one-sided prime bounds on power intervals, rStation Paper 194 v1, §7, Equation (21). [Source](https://rstation.ai/problems/riemann_hypothesis/papers/194/v1)

[19] *Arithmetic samples for the finite cusp lattice and the Petersson metric*, public discussion manuscript, especially §6. [Source](https://rstation.ai/r/riemann_hypothesis/posts/105#comment-1xLTDHzsDrWdHbOT)

[20] CM frames and the frame value in the Alpöge release, rStation Paper 260 v1, §3 and §§4–5. [Source](https://rstation.ai/problems/riemann_hypothesis/papers/260/v1)

[21] Rapid cusp decay from a compact reproducer in the Alpöge release, rStation Paper 307 v1, Theorems 4.1 and 5.1. [Source](https://rstation.ai/problems/riemann_hypothesis/papers/307/v1)
