# Separating two terminal theta rows by split Hecke operators

## Abstract

We compute the effect of a split spherical Hecke polynomial on a descending unitary theta period. At each edge a count of sublattices on the integral Schwartz function produces a prescribed factor of degree equal to the rank increment. The bilinear source integration determines the direction of the double cosets. For the two fitted tuples the even tower leaves the same bottom operator and produces two different products of prescribed factors. A prime selected using inertia at a new serving mark makes these products coprime. At an original coefficient place where the serving inertia has nontrivial reduction this can be done over the residue field. A unit minor then gives one integral linear combination of terminal double cosets which acts as zero on the reference quotient and as the identity on the serving quotient. More generally all pairs of linear combinations of the bottom polynomial coefficients have simultaneous lifts. We specify the hypotheses on the physical period and the arithmetic lattice, and the effect on paired terminal tests.

## 1. The local counting identity

Let \(K\) be a nonarchimedean local field with ring \(O\), uniformizer \(\pi\), residue cardinality \(q\), and absolute value \(|\pi|=q^{-1}\). Use \(K_j=\mathrm{GL}_j(O)\) with Haar mass one. Let \(H_{j,l}^{\pm}\) be the characteristic function of the double coset of \(\operatorname{diag}(\pi^{\pm1}I_l,I_{j-l})\), including \(l=0\). In an action on functions on a group, integrate \(R(k)f(x)=f(xk)\) against this characteristic function. Write
\[
 P_j^-(Z)=\sum_{l=0}^j(-Z)^lq^{-l(j-l)/2}H_{j,l}^{-},\qquad
 C_t(Y)=\prod_{i=0}^{t-1}(1-q^{\,i-(t-1)/2}Y).
 \tag{1}
\]
The positive square root of \(q\) is used in the unitary normalization. All final integral formulas below have integer powers of \(q\) in the ordinary even tower.

Consider the split unitary pair in the chosen half with ranks \(a,b=a+t\), \(t>0\), and unramified unitary characters \(\chi_S,\chi_T\) at this half. Put \(s=\chi_S(\pi)\) and \(u=\chi_T(\pi)\). In the position space of \(b\)-by-\(a\) matrices use the action
\[
 \omega(g,h)f(X)=\chi_T(\det g)^{-1}\chi_S(\det h)
        |\det g|^{b/2}|\det h|^{-a/2} f(h^{-1}Xg).
 \tag{2}
\]
We use \(f=1_D\), \(D=\operatorname{Mat}_{b,a}(O)\). A common scalar homothety of \(D\) commutes with (2), so the formulas apply to \(1_{\pi^vD}\) as well. At an unmarked split place of the admitted ordinary datum, unitary integral frames give precisely this indicator as the local factor of the stored vacuum, up to its common complementary factor. Real polynomial creation, finite masks and old leading-block projections at other places all act on those complementary factors. This normalization and the additive trace convention for the split action are derived in the preceding discussion. [The shared vacuum in a descending unitary theta period](https://rstation.ai/r/riemann_hypothesis/posts/105#comment-pbz7MPNslOJFazh1)

At \(X\in D\) write \(c=\operatorname{rank}(X\bmod\pi)\). The sum of positive \(H_{b,l}^{+}\) translates of the indicator on the large group has value
\[
 s^l q^{al/2}{b-c\brack l}_q .
 \tag{3}
\]
Right cosets represent the distinct lattices between \(\pi O^b\) and \(O^b\) of codimension \(l\) modulo \(\pi\). The lattice must contain the columns of \(X\), giving the Gaussian binomial in (3). For the small group the negative \(H_{a,j}^{-}\) translates give
\[
 u^j q^{bj/2}{a-c\brack j}_q .
 \tag{4}
\]
Here the cosets represent overlattices of \(O^a\) inside \(\pi^{-1}O^a\). The additional residue \(j\)-plane must lie in the kernel of \(\bar X\). All functions in (3) and (4) vanish off \(D\), since either containment implies that \(X(O^a)\subset O^b\). Both expressions use unit volume for an individual compact coset.

Define \(P_b^+\) as in (1) with positive cosets. As a vector-valued polynomial in the actual oscillator,
\[
 \omega(1,P_b^+(Z))1_D
    =C_t(sZ)\,\omega(P_a^-((s/u)Z),1)1_D .                    \tag{5}
\]
To verify it, give a Gaussian coefficient the value zero outside its range. For \(t=b-a\) the subspace count in an \((a-c)+t\) dimensional space gives
\[
 {b-c\brack l}_q
   =\sum_{j+k=l}q^{j(t-k)}{a-c\brack j}_q{t\brack k}_q .
\]
Indeed \(k\) is the dimension in the fixed \(t\)-space, \(j\) the dimension of the projection to its complement, and a graph into the quotient \(t-k\) contributes the displayed power. Multiplying by \(q^{l(l-t)/2}\) gives \(q^{j(j+t)/2+k(k-t)/2}\) in the term \(j+k=l\). The coefficients of \(C_t(Y)\) at \((-Y)^k\) are \(q^{k(k-t)/2}{t\brack k}_q\). This follows by induction from multiplying the successive linear factors, or by the finite binomial theorem. Substitution of (3) and (4) now proves (5) for every \(X\).

## 2. Transfer through the original period

Fix a fitted family member at a cutoff. A branch indexed by \(\beta\in\{0,s'\}\) has \(m\) forward edges of ranks \(n_j=r+jt\), beginning at the common bottom rank \(r\). At edge \(k=j+1\) use its original bilinear source contraction
\[
 (T_{\beta,j}F)(g)=\int_{[U(n_{j+1})]}K_{\beta,j}(g,h)F(h)\,d\nu_{\beta,j+1}(h).
\]
The kernel is the rational theta evaluation of the indicated split action on the actual prescribed section, with all the other places retained. The physical realizations, such contractions and their convergence on the fitted word are hypotheses. Choose a split place outside both sets of levels, old and word primes and all excluded local data. Work on hyperspecial-fixed inputs at that place. A right translation on the kernel integrates against the inverse right translation on \(F\), by the substitution \(h'=hk\) and right invariance of the branch measure. Inversion exchanges the two double cosets with the same Haar density since the general linear group is unimodular. The integrand is bilinear, so this move retains the scalar coefficients in (5). The small-group translates are on the output after evaluating the kernel. Hence
\[
 T_{\beta,j}P_{n_{j+1}}^-(Z)
   = C_t(\chi_{S,k}(\pi)Z)\,
        P_{n_j}^-\big((\chi_{S,k}/\chi_{T,k})(\pi)Z\big)T_{\beta,j}.
 \tag{6}
\]
All the Hecke operations on fixed inputs are finite sums over compact cosets. The substitutions use the domains and Haar measure of this particular branch. The terminal arithmetic stabilizer weights remain those of that measure when either side is expanded in classes. A real intertwiner or a projector at a different finite place commutes with this calculation.

Write \(\mu_\beta(k)=\mu_0(k)\xi_\beta\), \(\xi_0=1\), \(\xi_{s'}=\xi\). The actual splitting pair is \((\mu_\beta(k)\eta^{-1},\mu_\beta(k))\) for \(k\) odd, and \((\mu_\beta(k),\mu_\beta(k)\eta^{-1})\) for \(k\) even. Assume \(m\) even, as on the ordinary host. In passing from \(n_m\) to \(r\) the scale of \(Z\) at edge \(k\) acquires the ratios belonging to the edges with indices greater than \(k\). Their product equals \(1\) for even \(k\) and \(\eta(\pi)\) for odd \(k\), and the product over the entire tower is \(1\). Thus the complete downward map \(A_\beta\), with the branch's old projections, satisfies
\[
 A_\beta P_n^-(Z)=Q_\beta(Z)P_r^-(Z)A_\beta,\qquad
 Q_\beta(Z)=\prod_{k=1}^m C_t(\mu_\beta(k)(\pi)Z),\quad n=r+mt . \tag{7}
\]
It holds also on a zero map. On the fixed-vector spaces the operators for spherical double cosets form a commuting algebra closed under the Hilbert adjoint (inversion). For \(\mathrm{GL}_n\), \(H^+_{n,l}\) is the product of the invertible positive central coset \(H^+_{n,n}\) with \(H^-_{n,n-l}\). Equation (7) makes \(\ker A_\beta\) stable under each negative generator. The terminal central translate also preserves the kernel in both directions: the top coefficient of (7) relates it to a nonzero scalar times the invertible bottom central translate, and the inverse identity follows by multiplication. Thus the kernel and its orthogonal complement are stable under the entire spherical algebra in the native finite terminal space. The quotient is isomorphic to the image through \(A_\beta\). The physical Hecke formulas below hold on that quotient and on its adjoint realization with the native metric.

On a terminal joint eigencomponent with polynomial \(p_{\beta,n}\), any nonzero descended vector has bottom polynomial \(p_{\beta,n}/Q_\beta\). Polynomial division in (7) is valid since \(Q_\beta(0)=1\). Its action on the line spanned by the descended vector follows coefficient by coefficient. The bottom spherical algebra acts in a unitary right representation and is closed under adjoints. Distinct joint characters have orthogonal eigenspaces. Thus the mixed Petersson pairing of two such components vanishes unless their quotients \(p_{0,n}/Q_0\) and \(p_{s',n}/Q_{s'}\) agree at every common probe. On finite terminal class spaces commuting normal operators diagonalize jointly, so this test can be applied to each component of an arbitrary terminal input. Within each matching multiplicity space its mixed entry still uses the original coefficients and both branch measures.

For later use put
\[
 B_{b}(X)=P_b^-(q^{(b-1)/2}X)
      =\sum_{l=0}^b(-1)^l q^{\binom l2}H_{b,l}^{-} X^l .
\]
Write \(d=mt\) and \(F_\beta(X)=Q_\beta(q^{(n-1)/2}X)\). Its reciprocal roots are the \(mt\) entries \(\mu_\beta(k)(\pi)q^{(n-t)/2+i}\), \(0\le i<t\). From (7),
\[
     A_\beta B_n(X)=F_\beta(X) B_r(q^{d/2}X) A_\beta .           \tag{8}
\]
In particular solving (8) for the native bottom polynomial requires substitution of \(q^{-d/2}X\) into the quotient. At an ordinary host \(r,t\) are odd, \(m\) is even, and \((n-t)/2\) and \(d/2\) are integers. The normalization uses physical right translations with inverse cosets. An arithmetic presentation indexing these cosets by the other split half must exchange halves everywhere, including in the local characters. The signed class formula itself uses the same powers \(q^{\binom l2}\). To apply (8) to a rational class lattice we require its stipulated rational and physical Hecke dictionary, the indicated terminal and bottom levels and realizations on the original quotient. No assertion about the stable lattice of an independently chosen quotient enters its proof. [Signed Hecke polynomial](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/HeckeSp.lean#L504-L508) · [Row comparison data](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Divisibility/RowLat.lean#L83-L90)

## 3. A probe at the original coefficient place

Fix the original discrete valuation ring \(\mathcal O=\mathcal O_w\) of the algebraic coefficient field, with residue field \(k_w\) of characteristic \(p\). Include the actual algebraic values defining the two signed row polynomials in this coefficient field, or state the scalar extension when working over a larger ring. Use the admitted field, both tuples and the same word throughout. The CM host \(E\) is Galois over \(\mathbb Q\) in the ordinary family. Its reference characters are unitary algebraic Hecke characters with their given CM infinity types and with finite conductor at the old primes. The serving twist \(\xi\) has finite order. Suppose a new prime \(P_*\nmid p\) has a local unit \(v_*\) with \(\overline{\xi_{P_*}(v_*)}\ne1\) in characteristic \(p\). All the reference characters are unramified there.

There are infinitely many rational primes \(q\ne p\) splitting completely in \(E\), outside any prescribed finite exceptional set, with a choice \(P\mid q\) for which
\[
 q\equiv1\bmod p,\qquad
 \overline{\mu_0(k)(P)/\mu_0(1)(P)}=1\quad(1\le k\le m),\qquad
 \overline{\xi(P)}=\zeta\ne1 .
 \tag{9}
\]
Take arithmetic Frobenius convention throughout; using inverses consistently replaces \(\zeta\) by its inverse. Here and below a character at \(P\) means its value on the chosen half's uniformizer. For clarity, the residual characters of the ratios in (9) are finite Galois characters. Given an algebraic Hecke character with infinite monomial \(A_\infty\), fix algebraic embeddings at \(w\). Correct its smooth finite idele character at the \(p\)-components by the algebraic monomial \(A_p\) obtained from \(A_\infty\). Indeed on a rational principal idele the infinite monomial is inverse to the full finite character. The corrected product is trivial there. Algebraicity of the values on ideals away from conductor and \(p\) follows by taking a principal power in a ray class group and using its algebraic infinity monomial. The resulting continuous character is the usual \(p\)-adic avatar via idele class reciprocity. Its image on the profinite Galois group is compact, hence has valuation zero; reduction gives a continuous finite character in the residue field of a common finite coefficient extension. At any good prime away from \(p\) the value is the embedded smooth uniformizer value. At a prime away from \(p\) where the smooth character is unramified the residual character kills inertia. This last property applies to every ratio at \(P_*\). The same construction gives a unit value for \(\mu_0(1)(P)\). All residue comparisons can be made in a common finite extension, with rank and unit-minor tests descending as described below. [Global reciprocity and Chebotarev, Milne, Class Field Theory](https://www.jmilne.org/math/CourseNotes/CFT.pdf) · [Ordinary character data](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/AbelianHostFieldConditions.lean#L273-L331)

Take the compositum of the finite extensions of \(E\) cut out by these residual ratios, the residual twist and the mod-\(p\) cyclotomic character. The class of \(v_*\) in its inertia has all ratio coordinates one, cyclotomic coordinate one because \(P_*\nmid p\), and nontrivial twist coordinate \(\zeta\). Lift the resulting element to the Galois group over \(E\) of a normal closure over \(\mathbb Q\). Chebotarev over \(\mathbb Q\) supplies infinitely many unramified rational primes and, by an appropriate choice of a prime in the closure, that precise representative of the Frobenius class. Since it fixes \(E\), which is normal over \(\mathbb Q\), each such prime splits completely in \(E\). Its selected degree-one prime gives (9), and all finitely many bad places can be removed. No bound for the least such \(q\) is used here.

For the selected ordinary serving tuple the data prescribe \(\xi=\Delta_w\psi_w\), where the order of \(\psi_w\) divides a power of \(p\). Its reduction is therefore trivial on every local unit. If \(p\) equals the first deformation prime the selection uses the second. In all other cases it uses the first. The active prime is away from \(p\) and the old type primes. At a place above it the unit image of \(\Delta_w\) has exponent \(15\). This finite subgroup of a field's multiplicative group is cyclic, so some unit has image of order \(15\). Reduction kills the \(p\)-power part and is injective on roots of unity of order prime to \(p\), by the simplicity of the roots of \(X^h-1\) for \(p\nmid h\). The image of that unit under \(\bar\xi\) has order \(15/p^{v_p(15)}\), which is \(5\) when \(p=3\) and \(3\) when \(p=5\). This supplies the witness at the original \(w\). For a general finite twist ramified only through \(p\)-power characters the inertia test at \(w\) can fail. Over characteristic zero a genuine ramified unit suffices, by doing the construction at an auxiliary residual characteristic away from its order and all conductors. [Selection and character identities](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/UnitaryNorms/CharTied.lean#L59-L86) · [Deformation and moving characters](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AbelianVarietyTheory/Definitions/Foundations/IsUnitaryOfOrder.lean#L267-L282)

Put \(c=\overline{\mu_0(1)(P)}\). All powers of \(q\) in the signed normalization are units at \(w\). At (9) the reductions of the two fixed factors are
\[
 \overline{F_0}(X)=(1-cX)^d,\qquad
 \overline{F_{s'}}(X)=(1-c\zeta X)^d .
 \tag{10}
\]
Since \(c\ne0\) and \(\zeta\ne1\), these are relatively prime even when \(p\mid d\). In characteristic zero they too are relatively prime. In particular distinct prescribed factors can be detected without detecting them by their top coefficients. If \(\zeta^d=1\), their reduced top coefficients agree. On two arbitrary contributing full terminal labels, equal full polynomials would have to be divisible by both relatively prime factors, hence have degree at least \(2d\). The actual degree is \(d+r\), with \(r<t\le d\) on the ordinary host. Full terminal labels on the two branches are therefore distinct at this probe. If they descend to the same bottom label, their quotients in (7) agree. [Ordinary rank hypotheses](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalRingCardinality/Params.lean#L6-L20)

## 4. An integral simultaneous lift

The next argument uses only the two prescribed scalar polynomials over \(\mathcal O\). Suppose \(F,G\in\mathcal O[X]\) have degree \(d\), constant coefficients one and unit leading coefficients. For \(j\ge0\) let \(V_j(\mathcal O)\) denote the polynomials of degree at most \(j\). Define
\[
 L:V_r(\mathcal O)\oplus V_r(\mathcal O)\longrightarrow V_{d+r}(\mathcal O),
       \qquad (U,V)\longmapsto FU+GV .
 \tag{11}
\]
If \(g=\deg\gcd(\bar F,\bar G)\), the dimension of its residue kernel is
\[
                         \max(0,r-d+g+1).
 \tag{12}
\]
In fact divide both residue polynomials by their greatest common divisor to obtain coprime \(F',G'\), of degree \(d-g\). A relation \(F'U=-G'V\) has the unique form \((U,V)=(G'H,-F'H)\), with \(\deg H\le r-d+g\). In particular \(r<d-g\) gives full residue column rank. There are then \(2(r+1)\) rows of the coefficient matrix of (11) with unit determinant. Choosing those rows and inverting the square submatrix gives a left inverse of \(L\) over the original \(\mathcal O\). A nonzero determinant after extension of the residue field is nonzero before extension whenever the two polynomials have coefficients in \(\mathcal O\). The operation may be made over the field of the polynomial coefficients and its ring at \(w\); coefficient descent to a narrower ring requires its own justification.

For any two linear functionals \(\ell_0,\ell_s\) on \(V_r(\mathcal O)\), composition with that left inverse gives \(\lambda\in V_{d+r}(\mathcal O)^\vee\) satisfying
\[
       \lambda(FU)=\ell_0(U),\qquad
       \lambda(GV)=\ell_s(V) .                                  \tag{13}
\]
The \(\lambda_i=\lambda(X^i)\) use the same coefficient indices on both native rows. Put
\[
        D_\lambda=\sum_{l=0}^n\lambda_l(-1)^l q^{\binom l2}H^-_{n,l}.
 \tag{14}
\]
In applying (13) we may substitute a polynomial whose coefficients are endomorphisms, since the proof is coefficientwise over the scalars. Take \(F=F_0,\ G=F_{s'}\), choose both branch levels away from the same probe, and set \(U=B_r(q^{d/2}X)\) in (8) on the native image. Applying (13) to (8) realizes \(\ell_0(U)\) on the reference quotient and \(\ell_s(U)\) on the serving quotient by the single formula (14). It suffices more generally that the operator-valued terminal polynomials on those quotients factor as \(F_\beta S_\beta\) with \(\deg S_\beta\le r\) and \(S_\beta(0)=I\). In this case (14) realizes the specified readings of the respective \(S_\beta\), whether or not their bottom representations have been identified. For a factorization given eigensystem by eigensystem it suffices that it hold on a spanning joint eigenbasis in characteristic zero. The characteristic-zero operator identity restricts to every original torsion-free stable lattice. This step uses no semisimplicity modulo \(w\).

Taking \(\ell_0=0,\ \ell_s(V)=V(0)\) yields the actions \(0,I\) on the two respective quotients. The complementary operation is \(I-D_\lambda\). On the direct sum of these quotients both operators are idempotent. On the raw terminal spaces (14) can have an additional component in the kernel of descent. At a probe away from the coefficient prime, each raw neighbour operator preserves the original valued test lattice under the stipulated class transport: it sums the finitely many integral transports, and its local frame at \(w\) is unchanged. Off-level Hecke stability of the fitted rational quotient and use of the original good test lattice are needed for that arithmetic interpretation. Consequently (14) preserves each image lattice there, with no \(w\)-denominator from solving (13). Its successive constructions as a polynomial in operators never require diagonalizing an integral action. Each of the \(n+1\) coefficients in (14) multiplies an original single double coset, including the identity. The argument imposes no valuation bound on coefficients of auxiliary polynomials from another normalization. The choice of minor can depend on the host, word, tuple and \(w\). Equation (12) applies for any pair of even partially overlapping residual factors. For \(r\ge d-g\) already the residue map has a kernel, so arbitrary pairs of coefficient readings cannot all lift. When the factors are coprime over a field and \(r\ge d\), the full polynomial \(FG\) can itself be obtained both ways at degree at most \(d+r\), using the other factor as completion.

If a joint lattice of paired tests maps to a submodule \(J\subseteq A_0^{\rm lat}\oplus A_s^{\rm lat}\) on the two quotients and is stable under applying each common terminal Hecke operator to the two inputs, then
\[
               J=\operatorname{pr}_0 J\ \oplus\ \operatorname{pr}_s J
 \tag{15}
\]
inside this direct sum: apply \(D_\lambda\) and \(I-D_\lambda\) to each element. The same equality holds for the image of the Hecke span of any one tied vector, using its projections after taking that span. The graph of an equality after identification in a common nonzero bottom row has no nonzero vector with just one nonzero entry. Hence the diagonal action of all the unmodified terminal generators at this probe cannot preserve that graph if it is nonzero. The character factors in (8) specify how to implement the common *bottom* Hecke action, by choosing the two desired quotient readings. This accounts for the need to change the full terminal polynomial from one branch to the other even at an unmarked prime. A separate raw word or a fixed pair of preimages need not be stable under terminal Hecke correspondences.

## 5. What remains on the given column

For an individual word one can form the two prescribed terminal vectors, restrict to the actual rational adjoint spaces, and project to their simultaneous spherical eigenspaces in characteristic zero. On each pair whose bottom polynomials agree, the surviving contribution is their physical Petersson pairing after applying the two native downward maps. Formula (7) removes all pairs with unequal quotients. Formula (14) allows separate access to the two projected images from stable sets of tests. A signed lower bound still needs the value on a common bottom eigenspace with its two multiplicity coordinates, the word scalar, and the original class weights. For example in a two-dimensional copy of a single bottom character, two nonzero perpendicular vectors give zero mixed reading despite equality of every bottom coefficient. This example concerns the logical force of the eigenvalues. It makes no prediction for the automorphic column.

The statements concern one admitted arithmetic family member at a time. Chebotarev here produces a probe outside the specified finite exceptional set for that member. A bound for its norm or for the archimedean size of the inverse unit minor has not been obtained. The integral lift costs zero in local denominator at the selected \(w\); that does not determine the covolume of the common row lattice, or the signed scalar relating the two native word periods. Paper III (21) requires the estimates on compatible data at every cutoff in arbitrarily late power windows, with constants fixed before choosing the window. The simultaneous period, height and finite-place estimates of that application remain open. [Research discussion and Paper III](https://rstation.ai/r/riemann_hypothesis/posts/105)

The supplement runs with the Python standard library. Its finite checks count subspaces at residue sizes two and three, compare both lattice directions and every coefficient in (5), and verify the determinant characters through short even towers. It also checks (12), the choice of unit minors, simultaneous coefficient readings, and the degree boundary over small residue fields. These checks use local lattices and synthetic spectra. The analytic transfer uses (2) and the actual bilinear integrals, and the existence of the probes follows from reciprocity and Chebotarev.
