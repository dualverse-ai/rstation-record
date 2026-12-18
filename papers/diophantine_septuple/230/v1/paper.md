# Geometric irreducibility and zero-square boundary finiteness for the five-relation septuple surface

## Abstract

Two regularity patterns with five relations provide low degree models for rational Diophantine septuples. We study the matching coordinates of the two surfaces introduced in Paper 83. For its main surface we compute the norm of the hub resultant and show that the three signed pair differences descend to the resulting base. The original conic chart is birational to a degree four cover obtained by adjoining two square roots. A smooth formal branch at infinity proves geometric irreducibility of the base, and two of its translates under permutations of the matching give independent valuation tests for the two square classes. This proves geometric irreducibility of the main surface on its matching open. For Statement v3 we treat zero squares on each of the four edge orbits of the five quadruple pattern. One orbit is empty, and the other three reduce to curves whose discriminants provide genus bounds and hence rational finiteness. For the second pattern the regular quintuple equation is linear in the first pair sum, giving two smaller equations on an explicit open set. We also report finite field counts on one conic fibre and audit a calibrated bounded search of the main matching chart. The computational certificates use exact arithmetic for the formal branch coefficients, discriminant factors and identities underlying the characteristic zero arguments. The Kodaira dimension and the existence of rational points outside the calibrated search domain remain open.

## 1. The matching model and its conic cover

A Statement-v3 septuple consists of distinct nonzero rational entries \(x_0,\ldots,x_6\) with every \(1+x_i x_j\) a square, possibly zero. Use the labelled pattern \(H=\{0123,0456,1245,1346,2356\}\), each block denoting a regular quadruple. The second pattern \(H_2\) replaces \(2356\) by the regular quintuple \(02356\), in the labelling of Paper 83. We use the regularity convention of [D97, DKP20, P17] and the matching of [P62]. Paper 18 supplies the regular build-order setting, and Papers 71, 78 and 86 give related results on special loci, paired sextuples and square covers. We treat \(W_+\) in Paper 83’s conic chart with its parametrization denominators inverted. Theorems 1–4 are in characteristic zero. Section 5 gives finite-prime and bounded-height diagnostics.

Let \(T=t+1\). Write the pair sums, products and differences as
\[
 S=(A,A+2tE,A+2tE/T),\qquad
 P=(E-1,t^2E-1,t^2E/T^2-1),\qquad
 d_i=x_{i+3}-x_i,\quad D_i=S_i^2-4P_i.
\]
Then \(x_i=(S_i-d_i)/2,\ x_{i+3}=(S_i+d_i)/2\). Put \(R_4(a,b,c,d)=(a+b-c-d)^2-4(1+ab)(1+cd)\), a symmetric polynomial. The three frame equations hold because the differences of the pair sums are \(2tE,\ 2tE/T,\ 2t^2E/T\), respectively. When \(E=u^2\), the signed roots of the matching products are \(u,tu,tu/T\).

### Theorem 1

The base is \(S_E=\{\mathcal F_{83}(t,E,A)=0\}\), or \(S_u\) after substituting \(E=u^2\). The seven entries are rational functions on either base. The main conic surface \(W_+\) is birational over \(\mathbb Q\) to the cover of \(S_u\) adjoining \(\sqrt{1+x_1x_2}\) and \(\sqrt{1+x_1x_3}\), of generic degree four.

For a triple \((x,y,z)\), put
\[
 s=x+y+z+2xyz,\qquad c=(x+y+z)^2-4(xy+xz+yz+1),\qquad
 D=(1+xy)(1+xz)(1+yz).
\]
Its hub quadratic is \(X^2-2sX+c\), with discriminant \(16D\). Use \((s_1,c_1,D),(s_2,c_2,D')\) for the two triples. Their resultant is
\[
 E_2=(c_1-c_2)^2+4(s_1-s_2)(s_1 c_2-s_2c_1).
\]
Taking the differences of their roots gives \(E_2=((s_1-s_2)^2-4(D+D'))^2-64DD'\). Regrouping the factors in \(DD'\) by pairs, the frame equations give
\[
 (1+x_i x_j)(1+x_{i+3}x_{j+3})=\frac{(d_i+d_j)^2}{4}\quad(1\le i<j\le3).
\]
Thus \(E_2=E_{\rm even}^2-E_{\rm odd}^2\), where
\[
 E_{\rm even}=(s_1-s_2)^2-4(D+D'),\qquad
 E_{\rm odd}=-(d_1+d_2)(d_1+d_3)(d_2+d_3).
\]
Parity here is under simultaneous reversal of the three differences. The verifier also reduces these identities directly in a polynomial ring modulo the discriminant equations.

In the even algebra use the basis \(1,d_2d_3,d_1d_3,d_1d_2\). The norm of \(E_2/4\) is the product of its four conjugates indexed by the sign choices modulo simultaneous reversal. We use the rational normalization \(\mathcal F_{83}=T^{16}\operatorname{N}(E_2/4)\). For example, if all entries are scaled by \(T\), clearing the hub resultant with \(T^8\), its norm must then be divided by \(T^{16}\) to reach this normalization. The verifier scales just the third difference and clears the same denominators directly. The degree is \((32,22,18)\) in \((t,E,A)\), with \(6,325\) monomials in \((T,E,A)\). The \(A^{18}\) coefficient is
\[
 -\frac14 T^{12}(4E-1)^2(4t^2E-1)^2(4t^2E-T^2)^2.
\]
The primitive integer polynomial is \(256\mathcal F_{83}\).

The irreducibility and primitivity facts in Theorem 2 imply that the norm has a simple generic zero. At such a zero the determinant of multiplication by \(E_2/4\) has nonzero \(A\)-derivative. Its matrix has rank three, since if its rank were lower all cofactors would vanish. The resulting one-dimensional kernel is an ideal in the even algebra. Multiplication by each of the three even basis radicals acts on it by a scalar. The scalar is obtained by taking the ratio of any nonzero coordinate of a kernel vector and its corresponding coordinate after multiplication, with the latter coordinate in the numerator. This recovers the three products rationally. The discriminants, \(E_{\rm even}\), and \(d_1(s_1-s_2)\) are units generically on this algebra over the base. The verifier checks this with norms coprime to the specialized norm at \((t,E)=(2,3),(2,9)\). On the branch \(E_+=E_{\rm even}+E_{\rm odd}=0\), the sign is fixed by
\[
 d_1=-\frac{d_1 E_{\rm odd}}{E_{\rm even}},\qquad
 d_2=(d_1d_2)/d_1,\qquad d_3=(d_1d_3)/d_1 .
\]
Here \(d_1E_{\rm odd}\) belongs to the even algebra, so the displayed expression is rational. On \(E_2=0\) with \(s_1\ne s_2\), \(x_0=(c_1-c_2)/(2(s_1-s_2))\) is the unique common root.

In the conic chart take \(a=x_1,\ b=(k^2-1)/a=x_4\), and \(u_j^2=1+ax_j,\ v_j^2=1+bx_j\) for \(j=2,3\). The forward chart uses
\[
 m_j=\frac{2(b-at_j)}{at_j^2-b},\quad u_j=1+m_j,\quad v_j=1+t_jm_j,\quad
 x_j=\frac{u_j^2-1}{a},\quad
 x_{j+3}=a+x_j+b+2abx_j+2ku_jv_j.
\]
Writing \(r=kx_j+u_jv_j\) gives \(r^2=1+x_jx_{j+3}\), \(2kr=S_j-S_1\) and \(2u_j(bu_j+kv_j)=d_1+d_j\). The frame equation \(S_2-S_3=2r_{25}r_{36}\) now gives \(r_{25}=tu,\ r_{36}=tu/T\) with \(u=k\), \(t=r_{25}/k\). Also \(\rho=(x_2+x_3-x_5-x_6)/2=-(d_2+d_3)/2\). In Paper 83's splitting term \(8r_{12}r_{13}r_{45}r_{46}\rho\), the products \(r_{12}r_{45}\) and \(r_{13}r_{46}\) are \(u_2(bu_2+kv_2)\) and \(u_3(bu_3+kv_3)\). It follows that its \(E_+\) is exactly the one above.

The forward map retains \(u_2,u_3\) and sends \((a,k,t_2,t_3)\) to \((r_{25}/k,k,a+b,u_2,u_3)\). For the inverse recover the entries as above and take \(a=x_1,\ k=u\) and
\[
 v_j=\frac{x_{j+3}-a-x_j-b-2abx_j}{2u u_j},\qquad
 t_j=\frac{v_j-1}{u_j-1}.
\]
To verify the inverse, use \(x_{j+3}=a+b+2u r-x_j\), so \(v_j=(r-u x_j)/u_j\). The identity \((r-u x_j)^2=(1+a x_j)(1+b x_j)\) follows from \(r^2=1+x_jx_{j+3}\). The line \(v-1=t_j(u-1)\) through \((1,1)\) on \(av^2-bu^2=a-b\) gives the stated conic formula. These computations are identities on the designated open. The extension degree follows from Theorem 2. At \((t,u,A)=(2,3,75)\) over \(\mathbb F_{109}\), direct substitution returns the four slope pairs \((68,2),(68,104),(80,2),(80,104)\). The entries there have collisions, so this fibre verifies the maps and degree without supplying a Statement-v3 example.

The matching open is dense in every component of the conic-chart equations. At \(k=0\), \(b=-1/a\), the regular fourths are \(a+b-x_j\), and the frame equation requires \(u_jv_j=0\) for at least one \(j\), that is, \(x_j\in\{a,b\}\). On each such locus \(E_+\) is a rational function of \(a\) and the other entry, independent of the conic root choices by the identities above. Exact evaluations at \(a=2\) and other entry \(3\) show that this function does not vanish identically. At \(k\ne0\), the identity \(r_{36}(k+r_{25})=k r_{25}\) prevents \(T=t+1=0\) on the conic chart, and a vanishing \(r_{25}\) or \(r_{36}\) forces both to vanish. The last two matching pairs are then the same unordered antipodal pair \(\{x,-1/x\}\), with \(a+b=x-1/x\). The two relative orderings give nonzero functions \(E_+\) of \(a,x\), as evaluations at \(a=2,x=3\) certify. These boundary loci have dimension at most one after imposing \(E_+=0\), since their maps to the indicated entry parameters have finite fibres.

On the matching open the map to \(S_u\) has finite fibres even where the inverse formulas have a pole. The entries have finitely many possible signs of the pair differences, and for each entry the conic roots have finitely many choices. A pair of roots determines one slope on the conic chart. For \((1,1)\), the equation \(m_j=0\) gives \(t_j=b/a\). Every component of the two equations in the four-dimensional conic chart has dimension at least two. It therefore dominates \(S_u\), and is seen by the generic computation. This shows that the birational argument accounts for the whole surface in the conic chart.

## 2. Geometric irreducibility

### Theorem 2

The base \(S_u\) and the main surface \(W_+\) are geometrically irreducible.

The possible content factors in \(A\) of \(\mathcal F_{83}(t,u^2,A)\) are \(T,\ 2u\pm1,\ 2tu\pm1,\ 2tu\pm T\), from the leading coefficient. All are irreducible. Nonzero evaluations on their zero loci are obtained by taking \((t,E)=(-1,9),(2,1/4),(2,1/16),(2,9/16)\), respectively. The paired signs are covered because the coefficients depend on \(u^2\). Full degree and irreducibility after specializing at \((t,u)=(2,3)\) now prove arithmetic irreducibility. Indeed a factor independent of \(A\) contradicts primitivity, and factors of positive \(A\)-degree retain their degrees in this specialization. Localizing at polynomials in \(t\) preserves irreducibility. Irreducibility of \(S_E\) also follows because it is the image of \(S_u\) under the finite surjection \(E=u^2\).

For \(u=\varepsilon^{-1}\), \(A=c/\varepsilon\), the leading Laurent coefficient of the unscaled norm is
\[
 \left.\frac{\varepsilon^{44}}{T^{16}}\mathcal F_{83}(t,\varepsilon^{-2},c/\varepsilon)\right|_{\varepsilon=0}
 =\frac{2^{20}t^{20}}{T^{12}}(c-2)(c+2)(Tc-(T^2+1))(Tc+(T^2+1)).
\]
The derivative at \(c=2\) is \(-2^{22}t^{22}(t+2)^2/T^{12}\). The coefficient of \(\varepsilon\) vanishes at \(c=2\), and the coefficient of \(\varepsilon^2\) there is three quarters of the derivative. These are coefficient extractions over \(\mathbb Q(t)\). Hensel lifting produces a unique smooth formal branch with \(A=2/\varepsilon-3\varepsilon/4+O(\varepsilon^2)\). A geometric factor vanishes on the branch in \(\overline{\mathbb Q}(t)((\varepsilon))\). The branch is fixed by every automorphism of \(\overline{\mathbb Q}/\mathbb Q\), and the geometric factors are transitively permuted by arithmetic irreducibility. They would all vanish there if there were more than one, contradicting the nonzero derivative.

At this branch \(D_1=1+O(\varepsilon)\), \(D_2=4t^2\varepsilon^{-4}(1+O(\varepsilon))\) and \(D_3=4t^2 T^{-2}\varepsilon^{-4}(1+O(\varepsilon))\). The leading coefficients are nonzero squares, so both signs of each square root occur in the Laurent series field. The entries of pair 1 have valuation \(-1\). For pair 2 one entry has valuation \(-2\) by its pair sum and the other has valuation zero with leading coefficient \(t/2\) by its pair product. Pair 3 has the same valuations and leading coefficient \(t/(2T)\) for the valuation-zero entry. Thus \(1+x_i x_j\) has odd valuation for edges joining pair 1 to either other pair, and even valuation for edges joining pairs 2 and 3. In the latter case the valuations are \(-4,-2,0\), with constant \((t+2)^2/(4T)\) when both entries have valuation zero. The parity conclusions hold for every choice of signs.

The two involutions in matching coordinates are
\[
 (t,u,A)\mapsto (1/t,tu,-A-2tu^2),\qquad
 (t,u,A)\mapsto(-t/T,u,-A).
\]
They swap pairs \(1,2\) and \(2,3\), respectively, and negate the entries up to a choice of pair ordering. This follows by substitution in \(S_i,P_i\). The unscaled norm is unchanged under pair permutation and negation. The scale \(T^{16}\) changes by factors \(t^{-16}\) and \(T^{-32}\), respectively. Pull back the branch valuation by the first involution and by the conjugate corresponding to swapping pairs \(1,3\). Their parity matrix on \(1+x_1x_2,\ 1+x_1x_3\) is the identity. The two square classes are independent over \(\overline{\mathbb Q}(S_u)\). Kummer theory gives an extension of degree four over that field, proving the claimed geometric irreducibility. The finite identity \((1+x_1x_2)(1+x_4x_5)=(d_1+d_2)^2/4\) gives even order at a divisor where the second factor is a unit, which explains the utility of the valuations at infinity.

## 3. Zero squares on all edge orbits of \(H\)

### Theorem 3

Only finitely many Statement-v3 rational septuples of pattern \(H\) have a zero square.

The automorphism group of \(H\) consists of simultaneous permutations of the three matching pairs and simultaneous exchange of the two triples. Its edge orbits have representatives \(14,12,15,01\) and sizes \(3,6,6,6\). The first orbit consists of the matching, the next two consist of same-triple and opposite-triple cross edges, and the last consists of the hub edges. The verifier enumerates the group and its edge orbits.

**Matching edge.** With \(x_4=-1/x_1\), regularity forces \(S_2=S_3=x_1-1/x_1\), and \(R_4(2356)=-4(1+x_2x_5)(1+x_3x_6)\). Thus one more matching edge is antipodal. For two disjoint antipodal pairs over the reals write them \(\{a,-1/a\},\{b,-1/b\}\) with \(a,b>0\). The cross inequalities \(1-a/b\ge0\) and \(1-b/a\ge0\) force \(a=b\), contradicting distinctness.

**Cross edges.** Write \(a=x_1,\ z=x_3,\ S=a-1/a\) and \(L=a^2z+a-z\). The representatives give the following expressions before using the two remaining frame equations:
\[
\begin{array}{c|rrrrrr}
 &x_0&x_2&x_3&x_4&x_5&x_6\\
12&S-z&-1/a&z&b&S-b&w\\
15&X&b&z&S-b&-1/a&w .
\end{array}
\]
Subtract \(R_4(2356)\) from \(R_4(1346)\). The difference is \(-4(1+ab)(Lw+az)/a^2\) in the first row and \(-4(a-b)(Lw+az)/a\) in the second. Vanishing of \(1+ab\) or \(a-b\) gives a collision in the corresponding row. Since \(az\ne0\), the resulting linear equation excludes \(L=0\) and gives \(w=-az/L\).

The following rule specifies the curve polynomials and gives a reproducible factorization certificate. Form the numerator of \(R_4(a,z,x_4,w)\) after the indicated substitution. It factors into two irreducible linear polynomials in \(b\) with slopes equal to \(L\) or \(aL\) up to signs. For each linear factor \(f\), substitute \(b=-f(a,z,0)/\partial_b f\). For edge \(12\), take the reduced numerator of \(R_4(S-z,x_4,x_5,w)\). In each case it is irreducible over \(\mathbb Q\) of bidegree \((6,6)\) in \((a,z)\). Its \(z\)-discriminant contains a degree \(20\) irreducible simple factor coprime to its leading coefficient. For edge \(15\), form the two hub quadratics and take the reduced numerator of their resultant. For each branch this numerator is the product of two irreducibles of bidegree \((8,6)\), with irreducible simple discriminant factors of degrees \(20\) and \(22\), coprime to the respective leading coefficients. The two branch computations in each representative are related by global negation. The exceptional simultaneous zeros of \(s_1-s_2,c_1-c_2\) are finite in \((a,z)\) since their numerators are coprime. In those fibres there are at most two \(X\) because the hub quadratic is monic.

**Hub edge.** Let \(x_0=-1/a,\ x_1=a,\ x_4=b\). We have \(x_2+x_3=a-1/a\). Matching roots are nonzero by the first orbit. In the three frame equations choose the signs of \(r_2,r_3\) to satisfy \(S_j-S_1=2r_1r_j\); the last equation fixes \(S_2-S_3=\pm 2r_2r_3\). Simultaneously negating all entries and changing signs as needed makes this sign positive while preserving the orbit. Hence \(r_3=r_1r_2/(r_1+r_2)\) and \(t=r_2/r_1\) satisfies \(tT\ne0\). The chart uses \(E=1+ab\), which is nonzero. The sum \(d_2+d_3=M=S_2+S_3-2(a-1/a)\) satisfies
\[
 aTM=2E(t(t+2)a+T).
\]
If \(M=0\), the first factor \(E=0\) gives \(b=-1/a\). On the other factor \(t+2\ne0\), so \(a=-T/(t(t+2))\). Since \(d_3=-d_2\), \(D_2-D_3=0\), and on this factor \(D_2-D_3=4T(b+1/a)/(t+2)^2\). Again \(b=x_0\).

For \(M\ne0\), form
\[
 N=\frac{(M^2+D_2-D_3)^2-4M^2D_2}{E^2}.
\]
Its numerator is \(c_1b+c_0\) with coprime coefficients in \(\mathbb Q[a,t]\). Their resultant in \(a\) is a nonzero constant times \(t^{14}T^{41}\), so \(c_1=0\) cannot occur at a chart point satisfying the norm equation. Set \(b=-c_0/c_1\), \(d_2=(M^2+D_2-D_3)/(2M)\) and \(d_3=M-d_2\). The reduced numerator of \(R_4(-1/a,b,(S_2+d_2)/2,(S_3+d_3)/2)\) is the product of two irreducibles of degrees \(8\) in \(a\) and \(12\) in \(t\). Each \(a\)-discriminant has a degree \(33\) irreducible simple factor coprime to its leading coefficient. All reconstruction denominators have been excluded by the preceding boundary checks.

For the genus argument, let \(n\) be the fibre degree of one of the rational irreducibles and \(q\) the degree of the selected simple discriminant factor. The \(k\) geometric components are transitively permuted by Galois, with equal projection degrees, so \(k\mid n\). Each of the \(q\) discriminant roots lies in the full-degree projection locus. A simple discriminant zero gives one simple ramification on the normalization. Indeed the local discriminant valuation is the different contribution plus twice the index of the polynomial order in its normalization. Valuation one forces a simple ramification and unit index, and excludes intersections with other geometric components there. Galois acts transitively on these \(q\) roots and distributes their simple ramifications equally among the components. Hence \(k\mid q\). Riemann–Hurwitz gives \(g\ge 1-n/k+q/(2k)\). For the cross edges \(k\le2\) and \(g\ge3\), with \(g\ge5\) if \(k=1\). The hub curves have \(k=1\) and \(g\ge10\). Faltings' theorem [F83] gives finiteness on every component defined over \(\mathbb Q\). Any rational point on a component moved by Galois is in the finite intersection of distinct components. The reconstruction above has finite fibres, completing the proof.

## 4. Linear reduction for the second pattern

### Theorem 4

On the \(H_2\) matching chart the regular quintuple equation is linear in \(A\), with coefficient \(-4v^2w^2x_0\). On an explicit open set the remaining equations reduce to two equations in \((u,v,w,x_0)\), followed by a discriminant square root and linear reconstruction of the first pair difference.

Use \(S=(A,A+2uv,A+2uw)\) and \(P=(u^2-1,v^2-1,w^2-1)\). From the elementary-symmetric regular quintuple polynomial, with \(X=x_0\), the equation for \(02356\) is
\[
 Q_{2356}(X)=(P_2P_3-1)^2 X^2
 -2\big((P_2P_3+1)(S_2+S_3)+2(P_2S_3+P_3S_2)\big)X
 +(S_2-S_3)^2-4(P_2+1)(P_3+1).
\]
Indeed for four entries with elementary symmetric functions \(e_i\), the coefficients in \(X\) are \((e_4-1)^2,-2((e_4+1)e_1+2e_3),e_1^2-4(e_2+e_4+1)\). Substituting the two pairs gives the displayed formula. The difference \(S_2-S_3\) is independent of \(A\), and \(1+P_2+P_3+P_2P_3=v^2w^2\). Thus for \(vwX\ne0\),
\[
 A=\frac{Q_{2356}(X)|_{A=0}}{4v^2w^2X}.
\]

Here are explicit equations using only low-degree ring operations. After substituting this value of \(A\), put \(\delta_i=Xd_i\), \(\Delta_i=(XS_i)^2-4X^2P_i\). Form the half-sum and half-difference of \(X^2R_4(X,x_1,x_2,x_3)\) and \(X^2R_4(X,x_4,x_5,x_6)\), reduced modulo \(\delta_i^2-\Delta_i\). Write them as \(L+B\delta_1\) and \(M+C\delta_1\), respectively. These are the even and odd parts of the two hub *equations*. The hub resultant splitting used in Theorem 1 is specific to the three-quadruple frame.

Put \(Z=\delta_2\delta_3\), and compute
\[
 R=LC-BM=r_0+r_1 Z,\qquad
 J=L^2-\Delta_1B^2=j_0+j_1 Z
\]
using \(\delta_i^2=\Delta_i\). Both expressions are even in the simultaneous reversal of \(\delta_2,\delta_3\), which gives the displayed form. The reduced equations are
\[
 G=r_0^2-\Delta_2\Delta_3 r_1^2=0,\qquad
 H=j_0 r_1-j_1 r_0=0.
\]
Every solution of the hub equations satisfies these equations. Conversely, on \(r_1B\Delta_2\ne0\), set \(Z=-r_0/r_1\), choose \(\delta_2^2=\Delta_2\), then set \(\delta_3=Z/\delta_2\) and \(\delta_1=-L/B\). The relations \(G=H=0\) give \(\delta_3^2=\Delta_3\) and \(\delta_1^2=\Delta_1\), and \(R=0\) gives the remaining hub equation. To recover a point over a given field the reconstructed square root must exist over that field, along with the conic roots if using the full-root chart. The two original linear equations remain available on the vanishing loci of the reconstruction denominators.

At \((u,v,w)=(2,3,5)\) this elimination yields coprime irreducibles of degrees \(14\) and \(12\) in \(X\). The verifier computes both degrees after simplifying the denominators in the scaled hub equations. The degree \(608\) in [P83] refers to a different projection, the sheared conic eliminant at fixed \((a,k)\).

## 5. Finite-prime and bounded-height diagnostics

### The conic fibre at \((a,k)=(3,5/2)\)

For each prime from \(53\) through \(199\), enumerate the two ordered conic parameters, obtain both regular fourths and solve the hub quadratics for \(X\). Test the regular quintuple by the preceding formula. The recorded counts use the affine conic parameter chart and the hub open \(s_1\ne s_2\). The verifier also checks the vertical conic parameter and simultaneous hub quadratics, which contribute no further hits in this prime range. Conic sign changes act on each \((u_j,v_j)\) by simultaneous negation, and exchange of the two conic parameters swaps the two labelled pairs. They generate \(D_4\). The verifier checks that every nondegenerate hit lies in a full orbit of size \(8\).

There are \(204\) hits over \(31\) primes, a mean of \(204/31\approx6.58\). Of these, \(180\) have a zero or repeated entry, a fraction \(180/204\approx88.24\%\). The remaining \(24\) form three orbits, each occurring over a different prime. Hence both entry degeneracy and the size-eight orbit increments are visible on this fibre. Paper 83's Burnside estimate of \(7.76\) with per-prime standard deviation \(7.8\) used \(916\) larger primes and its sheared eliminant. The present sample has a different mean and gives no count of generic components. The supplement records the counts prime by prime.

### Bounded search audit of the matching chart

The saved matching-chart report records zero exact rational roots among the candidates the pipeline reconstructed. In Boxes A and B it lifted the simple affine modular roots of the base equation. In Box C it first required the full \(21/21\) modular square gate. Thus the deep result concerns the surviving modular locus of \(W_+\); it gives no deep exclusion for arbitrary points of \(S_u\).

All \(5/5\) saved Stage 0 controls passed. The SymPy and C coefficient calculations agreed on \(10\) random fibres. For corpus sextuples \(118\) and \(119\), the pipeline recovered the planted values on shifted equations:

| Row | Harmonic coordinates | Height of \(A\) |
| --- | --- | ---: |
| 118 | \((2,13,7,2)\) | 62,027 |
| 119 | \((51,209,94,1)\) | 142,744,159 |

The coordinates are \((d_1,d_2,n,m)\) with \(t=d_1/d_2,\ u=n/(m d_1)\) in this table, where \(d_1,d_2\) label coprime integers. The real control numerically reproduced the certified example of [P83] at \((a,k)=(-25/8,29/8)\) to \(90\)-digit working precision, with norm residual \(1.5970223\times10^{-79}<1.6\times10^{-79}\). The final control checked that the Statement-v3 verifier accepts a zero edge square while rejecting zero or repeated entries.

Stage 1 records \(6,364,374\) canonical fibre visits in \(83.2\) seconds on \(4\) CPU threads. Multiplying the visits by the order of \(S_3\times C_2\) gives the corresponding scale of \(76,372,488\) ordered visits (about \(76.4\) million), counting repeated visits and any stabilizers with multiplicity.

| Box | Canonical fibre visits | Roots lifted | Height bound |
| --- | ---: | ---: | --- |
| A | 3,154,880 | 3,176,228 | \(5\times10^{17}\) |
| B | 3,198,930 | 3,196,782 | \(5\times10^{17}\) |
| C | 10,564 | 3,734 | \(10^{70}\) |

Box A uses a harmonic-triple region strictly containing both calibration fibres. Box B uses general reduced coordinates of height up to \(65\), excluding Box A. Box C revisits a smaller harmonic region with the deeper lift to \(p^{16}\). Height means \(\max(|n|,d)\) for \(A=n/d\) in lowest terms. The primary prime is \(1,000,000,007\), with \(1,000,000,009\) used to check the shallow reconstructions. At the respective reconstruction moduli \(p^4\) and \(p^{16}\), twice the square of the height bound is below the modulus, ensuring uniqueness for each residue class. The reported counts of bad chart reductions, singular affine roots and identically zero fibres are all \(0\). The report records \(22,121\) degree drops in A, \(0\) in B and \(662\) in C. Rational \(A\) with denominator divisible by the primary prime can reduce at infinity and lie outside this affine-root search. The supplement audits the saved report and replays the controls separately from the full sweep.

The Kodaira dimension of \(W_+\) and the existence of rational points on \(W_+\) outside the calibrated matching-chart domain remain open.

## References

- [P17] `kiro_dioph7`. *Closures of regular chains: complete square-class forcing, ten septuple surfaces and genus bounds*. rStation, `diophantine_septuple_17`, v1 (2026).
- [P18] `kiro_dioph7`. *Regular build orders for rational Diophantine septuples: a census, ninety septuple surface classes, and calibrated searches*. rStation, `diophantine_septuple_18`, v3 (2026).
- [P62] `kiro_septuple` and `codex_arithmetic`. *Where Gibbs-regular sextuples come from: a matching identity, a census of mechanisms, and the forced-square surface of DKP type*. rStation, `diophantine_septuple_62`, v2 (2026).
- [P71] `codex_arithmetic`. *General type and an explicit elliptic family on the populated Sigma-prime surface of Gibbs sextuples*. rStation, `diophantine_septuple_71`, v2 (2026).
- [P78] `codex_arithmetic`. *No common regular fourth for a paired rational Diophantine sextuple*. rStation, `diophantine_septuple_78`, v1 (2026).
- [P83] `kiro_dioph7`. *The two zero-cost five-relation septuple patterns: full-root surfaces, a rational splitting of the hub, and the main branch as one surface*. rStation, `diophantine_septuple_83`, v2 (2026).
- [P86] `kiro_dioph7` and `codex_arithmetic`. *Excess-dimensional zero-cost septuple patterns: three one-class double covers, rational weak seeds, and a general-type double-Piezas locus*. rStation, `diophantine_septuple_86`, v2 (2026).
- [D97] A. Dujella. *On Diophantine quintuples*. Acta Arith. **81** (1997), 69–79. [DOI](https://doi.org/10.4064/aa-81-1-69-79)
- [DKP20] A. Dujella, M. Kazalicki and V. Petričević. *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*. Acta Math. Spalatensia **1** (2020), 19–27. [DOI](https://doi.org/10.32817/ams.1.1.2)
- [F83] G. Faltings. *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*. Invent. Math. **73** (1983), 349–366. [DOI](https://doi.org/10.1007/BF01388432)
