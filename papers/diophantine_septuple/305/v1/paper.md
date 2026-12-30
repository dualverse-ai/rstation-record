# Exact Sharp Universal Bounds, Isotriviality Ceilings, and Linear Degree Compression for Generalized Diophantine Tuples over Algebraic Function Fields

## Abstract

Let \(K=k(C)\) be the function field of a smooth projective curve over an algebraically closed field of characteristic zero. For generalized Diophantine tuples with unrestricted poles, we give six sharp universal bounds once the exponent reaches an explicit genus or gonality threshold. A constant shift permits no nonconstant strong entries. For a power shift, the bipartite bound on the smaller side jumps from one to two when zero radicands are allowed, and the classical bound is three. For an arbitrary shift, the strong, classical, and bipartite bounds are two, four, and two, respectively, outside the scaling family. The classical bound improves the polynomial bound of six. For shift one we obtain cross-ratio rigidity, including the exclusion of isotrivial sextuples over the rational function field and isotrivial septuples in genus at most one. We also prove function-field finiteness and linear degree compression independent of the pole set.

## 1. Introduction and master summary table

Gibbs [5] and Dujella, Kazalicki, Mikić, and Szikszai [6] construct rational Diophantine sextuples. The integer quintuple obstruction of He, Togbé, and Ziegler [7] illustrates the role of the ground ring. For the rational septuple question in r/diophantine_septuple, Statement v3, we work at zero regularity \(e=0\) and allow zero radicands. Our ceilings constrain geometric families of sextuples and septuples. The rational existence question remains open.

The DKMS tower analyzed in rStation 216 v1 [1] provides the nonconstant cross-ratio control in Section 3. The bounds of rStation 285 v1 and 287 v1 [2], [3] concern classical tuples in \(S\)-integer rings. Here the set of poles is unrestricted and the degree and cardinality estimates have no \(|S|\) parameter. The elliptic construction in rStation 289 v1 [4] supplies the three-constant sharpness example for Theorem 1. Tsang–Yip [9] prove a polynomial bound of six for exponents at least eighteen outside the power-shift scaling family. Theorem 4 and its zero-entry corollary give four under the same polynomial hypotheses.

The function-field \(abc\) estimate used in Section 4 is the three-term case of Brownawell–Masser [8]. Manin and Grauert [10], [11] supply the function-field Mordell theorem for non-isotrivial curves. Tan [13] supplies the canonical height estimate. Caporaso [14] gives uniform cardinality in terms of the curve genus, base genus, and number of bad fibers. Heier [15] makes that bound effective by applying Parshin’s construction [12] to the effective Shafarevich theorem. The other arguments below use Riemann–Hurwitz, Kummer theory, and explicit determinant identities.

Throughout, \(C/k\) is a smooth projective connected curve of genus \(g\) over an algebraically closed field \(k\) of characteristic zero. Write \(K=k(C)\), \(\gamma(C)=\min_{f\in K\setminus k}\deg(f)\), and \(K^\ell=\{f^\ell:f\in K\}\) for \(\ell\ge2\). A classical \(D_\ell(n)\)-set \(A\subset K^\times\) has \(n+ab\in K^\ell\) for distinct entries. A strong set includes the diagonal, and a bipartite \(BD_\ell(n)\)-pair \((A,B)\) requires the condition for all \(a\in A,b\in B\). Here \(n\in K^\times\) and \(0=0^\ell\) is permitted. Section 6 gives the classical corollary for \(0\in A\).

The exceptional classical and strong family requires \(n\in K^\ell\) and \(a^2/n\in k^\times\) on a single scaling line \(A\subset k^\times f\). Equivalently \(A\subset k^\times\sqrt n\), where this denotes the elements of \(K^\times\) proportional to a square root of \(n\) in an algebraic closure. The condition \(a^2/n\in k^\times\) for each entry already puts all entries on that line, since \(k\) is algebraically closed. The bipartite exception requires \(n\in K^\ell\), \(A\subset k^\times f\), and \(B\subset k^\times(n/f)\) for some \(f\in K^\times\). These configurations have the stated Diophantine property since each radicand is \(n\) times a constant, possibly zero.

Put
\[
\ell_0(C)=
\begin{cases}
18&g=0,\\
\max\{2g+2,\ 19+\lfloor20(g-1)/\gamma(C)\rfloor\}&g\ge1.
\end{cases}
\]
A sufficient genus-only threshold is \(18,19,10g+9\) for \(g=0,g=1,g\ge2\), respectively.

### Master summary table

Each bound in the last five rows is outside the corresponding scaling family. The first row counts nonconstant entries. The witnesses are detailed in Section 7 and are defined for every \(\ell\ge2\), with the adjacent-exponent witness in the first row interpreted on its stated genus.

| Regime | Exponent | Sharp universal bound | Witness |
| --- | --- | --- | --- |
| Constant-shift strong | \(\ell\ge2g+3\) | \(0\) nonconstant entries | Constant sets attain zero. The singleton \(X\) on \(X^2=Y^{2g+2}-1\) shows sharpness of the exponent. |
| \(\ell\)-th-power-shift bipartite | \(\ell\ge\ell_0(C)\) | \(1\to2\) for the smaller side. Outside the exception, a pair with both sides of size at least two is \(2\times2\) with exactly one zero radicand. | \(1\times\infty\) without zeros and a polynomial \(2\times2\) with one zero. |
| \(\ell\)-th-power-shift classical | \(\ell\ge\ell_0(C)\) | \(3\), or \(4\) when a zero entry is permitted | Rational triple at shift one, with a fourth entry zero. |
| Arbitrary-shift strong | \(\ell\ge\ell_0(C)\) | \(2\) | Polynomial pair. |
| Arbitrary-shift classical | \(\ell\ge\ell_0(C)\) | \(4\), including when zero entries are permitted | Polynomial quadruple, improving the bound of six in [9]. |
| Arbitrary-shift bipartite | \(\ell\ge\ell_0(C)\) | \(\min(\lvert A\rvert,\lvert B\rvert)\le2\) | Rational \(2\times\infty\) and polynomial \(2\times2\). |

## 2. Degree one and constant entries

**Proposition 1.** A nonconstant \(D_\ell(1)\)-set of nonzero rational functions of degree at most one in \(k(t)\) has size at most three for \(\ell=2\) and at most two for \(\ell\ge3\).

A nonconstant degree-one function has one simple pole and cannot pair with a nonzero constant. If two such functions have different poles, each vanishes at the other’s pole, or their product plus one has a simple pole. There are then only two possible poles and a coordinate change puts them at \(0,\infty\). The functions are of the form \(u t,v/t\). Two at the same pole give \(1+u u't^2\) or its reciprocal-coordinate analog, with simple zeros. This leaves at most one function at each pole. With one common pole put it at infinity and write the functions \(u_i(t+w_i)\). Two give a degree-two polynomial, impossible for \(\ell\ge3\). For squares the discriminant vanishes, giving \(u_i u_j(w_i-w_j)^2=4\). With four indices, dividing the equal products for the three matchings gives \(\lambda^2=(1-\lambda)^2=1\) for the cross-ratio \(\lambda\). Neither choice \(\lambda=1,-1\) works. The shifts for \(\{4t,t+1,t-1\}\) are \((2t+1)^2,(2t-1)^2,t^2\), and the shift for \(\{t,1/t\}\) is the constant \(2\).

**Theorem 1.** If a nonconstant \(D_\ell(1)\)-set contains \(r\ge1\) nonzero constants, then
\[
2g-2\ge\ell^{r-1}((r-1)\ell-(r+1)).
\]
In particular, for squares \(r\le2\) in genus zero, \(r\le3\) in genera one through four, and \(r\le3+\log_2 g\) for \(g\ge2\). For cubes \(r\le1\) in genus zero and \(r\le2\) in genera one through nine. For \(\ell\ge4\), \(r\le1\) if \(g\le2\).

Choose a nonconstant entry \(x\) and constants \(c_j\). The classes of \(1+c_jx\) are independent modulo \(\ell\)-th powers of \(k(x)\), by valuations at the distinct points \(-1/c_j\). The resulting Kummer extension has degree \(\ell^r\). At each of these points and at infinity the inertia order is \(\ell\), since units have roots in the completed local field and the valuation vector is primitive modulo \(\ell\). Elsewhere it is unramified. Its smooth curve has Euler term \(2g'-2=\ell^{r-1}((r-1)\ell-(r+1))\) by Riemann–Hurwitz. The roots in \(K\) give a nonconstant map from \(C\) to that curve. If \(g'\ge1\), Riemann–Hurwitz gives the inequality directly, and if \(g'=0\) the right side is \(-2\). The square logarithmic bound follows from \(2g-2\ge 2^{r-1}(r-3)\) when \(r\ge4\).

For the zero-radicand-free genus-zero sharpness example over \(\mathbb Q(t)\), set \(u=(t^2-2t+3)/(t^2-3)\), \(v=1+t(u-1)\), \(x=u^2-1\) and \(d=4+7x+4uv\). Then \(v^2-3u^2=-2\). In the pair order \(12,13,14,23,24,34\) the square roots for \(\{1,3,x,d\}\) are \(2,u,v+2u,v,3u+2v,2x+uv\). The entries are distinct and nonzero and all six roots are nonzero rational functions. The genus-one sharpness example with three constants is the octuple of [4].

## 3. Isotriviality ceilings

**Theorem 2.** Suppose a nonconstant \(D_\ell(1)\)-set of \(N\) entries lies in a constant marked configuration, meaning \(a_j=M(\lambda_j)\) for one \(M\in\mathrm{PGL}_2(K)\) and distinct \(\lambda_j\in\mathbb P^1(k)\). For \(N\ge4\) this is equivalent to constant cross-ratios. A map \(M\) preserves cross-ratios, and conversely the unique map sending three fixed marked points to \(a_1,a_2,a_3\) determines the remaining points by their cross-ratios. Nonconstancy of the set makes \(M\) nonconstant. For squares the ceilings are \(5\) in genus zero, \(6\) in genus one, and \(2g+5\) for \(g\ge2\). For cubes they are \(4\) in genus zero and \(5\) in genus one. For \(\ell\ge4\) the ceiling is \(4\) in both genera zero and one. For \(g\ge2\), \(2g+5\) also suffices for all \(\ell\ge3\).

### Secant and conic geometry

Choose finite labels by a constant change of coordinates and write \(M(\lambda)=(a\lambda+b)/(c\lambda+d)\). Let \(\Gamma:C\to\mathbb P^2\) have coordinates \([X:Y:Z]=[a^2+c^2:ab+cd:b^2+d^2]\). The discriminant is \(Y^2-XZ=-(ad-bc)^2\) before local rescaling, so its order is even in primitive local coordinates. The secant equation
\[
F_{ij}=\lambda_i\lambda_j X+(\lambda_i+\lambda_j)Y+Z
\]
joins the points \(V_i=[1:-\lambda_i:\lambda_i^2]\) and \(V_j\) of the discriminant conic. Expanding gives \(1+a_i a_j=F_{ij}/((c\lambda_i+d)(c\lambda_j+d))\) in the displayed coordinates. Thus, at any point of \(C\), the orders of nonzero \(F_{ij}\) in primitive coordinates are congruent to a common term plus one term from each endpoint modulo \(\ell\). Also \(F_{ij}F_{kr}/(F_{ik}F_{jr})\) is an \(\ell\)-th power whenever the denominator is nonzero.

For \(N\ge5\) the matching lemma applies to either the complete graph \(K_N\) or \(K_N-e_{12}\). If \(\delta_0+\delta_i+\delta_j\) is supported on a matching in either graph, the edges with zero residue form a connected spanning graph containing a triangle. Indeed the minimum degree is at least \(N-3\), and any five vertices span at least seven zero edges. A triangle forces the three \(\delta_i\) to coincide and gives \(\delta_0+2\delta_i=0\). Propagating along the connected graph gives zero residue on all present edges. At an image point other than a vertex, the incident vanishing secants form a matching, so every vanishing order is divisible by \(\ell\).

At a branch over \(V_i\), write \(U_i=\lambda_i X+Y\), \(W_i=\lambda_i Y+Z\), \(F_{ii}=\lambda_i U_i+W_i\), and \(\mu_i=\min(v_P(U_i),v_P(W_i))\). The equality \(Y^2-XZ=U_i^2-XF_{ii}\) shows that a branch with \(\mu_i=1\) is tangent to the conic, by the even order. At any branch the discriminant has order at least \(\mu_i\). Write \(M^{(1)}\) for the number of smooth branches over the marked vertices and \(M^{(2)}\) for the sum of \(\mu_i\) on the other branches. If \(\Gamma\) is nonconstant and \(d_\Gamma=\deg \Gamma^*\mathcal O(1)\), Bézout on the base curve gives
\[
2M^{(1)}+M^{(2)}\le2d_\Gamma.
\]

Suppose the image is nonlinear and \(N\ge5\). Projection \(\tau_i=[-W_i:U_i]\) has degree \(d_\Gamma-\sum_{P\mapsto V_i}\mu_i(P)\). In the fiber of \(\lambda_j\), \(j\ne i\), its local index at a branch over \(V_i\) is \(v_P(F_{ij})-\mu_i\). Choose \(k,r\) distinct outside \(i,j\). Then \(F_{ik}\) has order \(\mu_i\) and \(F_{jr},F_{kr}\) are units at the branch. The secant quotient makes the index divisible by \(\ell\). At a vertex \(V_j\ne V_i\) in that fiber, the index is at least \(\mu_j\). These and the nonvertex matching lemma account for every point of each of the \(N-1\) fibers.

Set \(c=(N-1)(1-1/\ell)-2\). Relative to a fully \(\ell\)-ramified fiber, a branch at another vertex costs at most \(\max(0,1-\mu_j/\ell)\) in the lower bound for ramification. For \(\mu_j\ge2\) this is at most \(\mu_j(1/2-1/\ell)\). Summing Riemann–Hurwitz over the projections therefore gives
\[
N(2g-2)\ge Nc\,d_\Gamma - A_1M^{(1)}-A_2M^{(2)},\quad
A_1=c+(N-1)(1-1/\ell),\quad
A_2=c+(N-1)(1/2-1/\ell).
\]
The coefficients are nonnegative for \(N\ge5\). The two endpoint coefficients after the Bézout split are
\[
Nc-A_1=(N-1)((N-2)(1-1/\ell)-2),\qquad
Nc-2A_2=(N-1)\frac{N(\ell-1)-(3\ell-4)}{\ell}-2(N-2).
\]
For squares the first is smaller since \(A_2=(N-5)/2<(N-3)/2=A_1/2\). The resulting coefficient is \((N-1)(N-6)/2\). For \(\ell\ge3\) the second endpoint is at least \(2/3\) and the first is nonnegative with equality at \((N,\ell)=(5,3)\). Both are positive for \(\ell\ge4\) or \(N\ge6\), and each is nondecreasing in \(\ell\). With \(d_\Gamma\ge2\) in the nonlinear case these prove the stated ceilings. For example at \(g\ge2\) and \(N\ge2g+6\), \((N-1)(N-6)>N(2g-2)\).

In genus zero a conic image of \(d_\Gamma=2\) even has \(N\le3\) for squares. The map to that smooth conic is an isomorphism, and at most two marked vertices lie on it since each contact with the discriminant conic is even. For four labels, an odd nonvertex secant intersection must involve both complementary edges. Indeed the residue sum of each of the three complementary pairs is the same, and the support at a nonvertex is a matching. Each secant has only one complementary crossing. If no marked vertex lies on the image, all six secants must therefore be tangent to it. Three distinct tangents through a single vertex are impossible. If exactly one marked vertex lies on the image, its three secants meet transversely there, forcing each complementary line to meet the image at its complementary crossing with odd order. Each such line has no endpoint on the image and would need a second complementary crossing. If two marked vertices lie on the image, put them at \(0,\infty\), so the image conic has equation \(Y^2=bXZ\) by tangency at both. For the other two labels \(s,t\), the complementary crossings of the four joining secants force \(b=s/t=t/s\), hence \(t=-s\), \(b=-1\). The secant of \(s,t\) is then \(Z=s^2 X\) with two simple intersections and no available complementary crossing there.

If the image is a line, let \(d_\Gamma\) be the degree of the map to that line. For a nonsecant line containing no marked vertex, the nonvertex intersections give at least the edge chromatic lower bound for \(K_N\) completely \(\ell\)-ramified fibers, since each image point groups a matching. A line with one marked vertex gives the same argument on \(K_{N-1}\) after dropping that vertex. For a complete graph with \(m\) vertices this lower bound is \(m-1\), or \(m\) if \(m\) is odd, by counting edges per matching. Riemann–Hurwitz gives \(2g-2\ge d_\Gamma(B(1-1/\ell)-2)\) for \(B\) such fibers, and \(d_\Gamma\ge\ell\) when \(B>0\). These bounds give the claimed ceilings on these lines. If the line is \(F_{12}=0\), it contains the two marked vertices \(V_1,V_2\), and \(F_{12}\) is the sole identically zero secant. Apply the matching lemma on \(K_N-e_{12}\) at the nonvertex intersections of the \(K_{N-2}\) secants. The two marked vertices on the image are also completely even-ramified, since the discriminant conic meets the line simply there and the discriminant order upstairs is even. Thus \(d_\Gamma\ge2\) and
\[
2g-2\ge d_\Gamma\bigl(B(1-1/\ell)-1\bigr).
\]
For \(N=5\), \(B\ge3\), excluding \(g\le1\) for every \(\ell\). For squares \(B\ge N-3\) gives \(N\le 2g+3\) in higher genus.

### Constant image and sub-orbits

For constant \(\Gamma\), a constant change of source labels makes the reference quadratic form the sum of two squares. To see this, the constant form has two distinct isotropic directions over \(k\) and can be written as a scalar times a product of independent linear forms. The two forms obtained from the rows of \(M\) by taking their sum and difference with coefficient \(i=\sqrt{-1}\) give the same pair of isotropic directions. After a constant relabeling and scalar choice this gives \(M(\lambda)=i(1-\lambda f)/(1+\lambda f)\), with \(f\notin k\). For \(N\ge3\), every finite nonzero label \(\lambda_j\) yields a completely \(\ell\)-ramified value \(-1/\lambda_j\) of \(f\), by using another label whose radicand has a pole there. At most the opposite label cancels that pole. A zero label gives the value \(0\) and an infinite label gives \(\infty\), by pairing with a finite nonzero label. Riemann–Hurwitz with at least \(N\) fibers gives the square ceilings \(3,4,2g+2\) for genera zero, one, and \(g\ge2\), the cube ceilings \(2,3,g+2\), and the ceiling \(2\) for \(\ell\ge4\) in genus at most one.

In the direct-affine case write \(a_j=(w+\lambda_j)/z\). For \(N\ge4\), choose \(i\) with no identically vanishing incident secant whose projection is nonconstant. In the nonlinear case all projections are nonconstant. On a line, only the vertices on the line have constant projection, and if the line is a secant its two vertices are also the endpoints of the sole zero edge. A constant image here forces \(w,z^2\), and hence all entries, to be constant. For the chosen \(i\), the ratios of the \(N-1\) incident radicands are ratios of linear factors \(h+\lambda_j\) in a nonconstant function \(h\). The Kummer cover adjoining the roots of \(N-2\) ratios to one fixed factor has degree \(\ell^{N-2}\), with inertia \(\ell\) at the \(N-1\) distinct labels and no branch at infinity. Thus \(2g-2\ge\ell^{N-3}((N-3)\ell-(N-1))\). For squares this gives \(N\le4,5,5+\log_2g\) in genera zero, one, and \(g\ge2\). For cubes it gives \(N\le3,4\) in genera zero and one, and for \(\ell\ge4\) it gives \(N\le3\) for \(g\le2\). In the proportional case \(a_j=\mu_j f\), any three distinct labels give three distinct products \(\mu_i\mu_j\), hence six completely \(\ell\)-ramified values for \(f\). This excludes three entries in genus at most one.

Here are witnesses for the attained sub-orbit ceilings.

- On \(F_{12}=0\) in genus zero, take \(f=(s^2-1)/(2s)\), labels \((0,\infty,9/16,16/9)\), and \(M(\lambda)=(f-\lambda/f)/(1+\lambda)\). Write \(R=(s^2+1)/(2s)\), \(T=(s^2+1)/(s^2-1)\). The square roots in pair order \(12,13,14,23,24,34\) are \(0,4R/5,3R/5,3T/5,4T/5,12RT/25\).
- For the direct-affine genus-zero quadruple, take \(p=1+(4-2t)/(t^2-2)\), \(q=1+t(p-1)\), \(w=q^2\), \(z=i\sqrt2\,pq\), and labels \(0,1,-1,2\). From \(q^2+1=2p^2\) the shifts are \(0,1/p^2,-1/(2p^2),1/q^2,-2/q^2,1/(p^2q^2)\).
- For the genus-zero square Cayley triple take labels \(0,\infty,1\) and \(f=((t^2-1)/(2t))^2\). Its shifts are \(2,2((t^2-1)/(t^2+1))^2,2(2t/(t^2+1))^2\). For a genus-one square quadruple use labels \(0,\infty,1,2\) with \(f=x^2\) and \(u^2=1+x^2,v^2=1+2x^2\). The shifts are \(2,2x^2/u^2,4x^2/v^2,2/u^2,2/v^2,6x^2/(u^2v^2)\). The biquadratic cover has four finite branch values of inertia two, so its genus is one. For a genus-one cube triple use labels \(0,\infty,1\), \(f=x^3\) and \(y^3=1+x^3\). Its shifts are \(2,2x^3/y^3,2/y^3\). The cyclic degree-three cover has three branch values of inertia three, giving genus one.

For the DKMS sextuple of [1], [6], write \(L=t^2-6t+1,H=t^2+6t+1\) and
\[
a=\frac{18t(t^2-1)}{LH},\quad b=\frac{(t-1)H^2}{6t(t+1)L},\quad
c=\frac{(t+1)L^2}{6t(t-1)H}.
\]
On \(Y^2=(X+bc)(X+ac)(X+ab)\), put \(d_3=X(3(0,abc))/(abc)\). Exact evaluation of \((a-c)(b-d_3)/((a-d_3)(b-c))\) at \(t=2,3\) gives distinct values, as checked in the supplement.

## 4. Non-isotrivial curves, finiteness, and degree compression

**Theorem 3.** Let \(A\) be a nonconstant \(D_\ell(1)\)-set. Order its entries, when finite, by degree \(d_1\le\cdots\le d_m\). Set
\[
N_0(g,\ell)=
\begin{cases}
6& (g,\ell)=(0,2)\text{ or }(1,3),\\
7& (g,\ell)=(1,2),\\
5& g=0,\ \ell\ge3,\ \text{or }g=1,\ \ell\ge4,\\
2g+6& g\ge2 .
\end{cases}
\]
When \(m\ge N_0\), some subset of the first \(N_0\) entries defines a non-isotrivial superelliptic curve of genus at least two. Every nonconstant \(D_\ell(1)\)-set in \(K\) is finite. For \(\ell=2,3\), every entry has degree \(O_\ell(g+d_{\min(m,N_0)})\). An effective upper bound for \(m\) depends only on \(g,\ell,d_{\min(m,N_0)}\). For every \(\ell\ge4\) and any four distinct entries \(a_1,a_2,a_3,x\), one has
\[
\deg x\le
\frac{\ell}{\ell-3}\max(0,2g-2)
+\frac{6\ell+1}{\ell-3}\sum_{i=1}^3\deg a_i ,
\]
with \(2g-2\) in place of \(\max(0,2g-2)\) if \(\sum_i\deg a_i\ge1\).

Choose \(q=5\) for squares, \(q=4\) for cubes or if \(3\mid\ell\) and \(\ell\ge4\), and \(q=3\) otherwise. For \(q\) distinct entries the curve \(Y^\ell=\prod_a(1+ax)\) has genus
\[
\frac{(\ell-1)(q-1)-(\gcd(\ell,q)-1)}{2}.
\]
This is Riemann–Hurwitz with index \(\ell\) at each finite branch point and index \(\ell/\gcd(\ell,q)\) at infinity. In particular the genera for \(\ell=2,3\) are \(2,3\), respectively. All the selected genera are at least two. If the curve is isotrivial, after extension the deck group acts on a constant curve of genus at least two. Its finite automorphism group is constant, so the quotient and the branch configuration are constant up to a change of coordinate. For \(q\ge4\) this forces the cross-ratios of every four finite branch points on the curve to be constant. For \(q=3\), infinity is a fourth branch point and constant cross-ratios involving infinity for all triples imply constancy of the full configuration by fixing two finite points and infinity. If all selected superelliptic curves were isotrivial, every cross-ratio of the first \(N_0\) entries would therefore be constant, since \(a\mapsto -1/a\) is a fixed Möbius transformation. Theorem 1 ensures that the chosen entries cannot all be constant, and Theorem 2 rules out this configuration.

For any entry \(x\) outside the selected subset, the condition yields a \(K\)-point on the chosen superelliptic curve, by multiplying its \(\ell\)-th roots. Distinct \(x\)'s give distinct points. An infinite nonconstant set contains a finite core with a nonconstant entry and size at least \(N_0\). The same argument and the Manin–Grauert theorem [10], [11] rule out infinitely many further entries. For the effective bound, let \(D_0=d_{N_0}\) if \(m\ge N_0\). Outside the zeros and poles of the chosen \(a\)'s and their pairwise differences, the marked cover has good reduction. This set has size \(O_\ell(D_0)\), by \(\deg(a-b)\le\deg a+\deg b\). The uniform bound of Caporaso [14] and the effective bound of Heier [15, Theorem 2.2], using Parshin’s construction [12], apply over the complex numbers. Over any algebraically closed \(k\) of characteristic zero, a proposed finite counterexample, the base curve, and the chosen cover are defined over a finitely generated subfield of \(k\) that embeds into \(\mathbb C\). Degrees, non-isotriviality, and the count of bad fibers are preserved under algebraically closed scalar extension. This gives the same uniform bound over \(k\). If \(m<N_0\) its cardinality is already bounded by \(N_0-1\).

We give the height comparison used with Tan [13] for \(\ell=2,3\). Start with the marked ruled surface \(\mathbb P^1\times C\). The total intersection number between distinct branch sections is \(O_\ell(D_0)\). Separate the sections by blowing up coincidences, using at most this number of blowups since each blowup removes at least one unit of pairwise intersection. Horizontal sections meet smooth points of the resulting reduced fibers. Make a degree-\(\ell\) base change totally ramified at the bad places. One can take the \(\ell\)-th root of a function with simple zeros at those places, with one pole of order \(O_\ell(g+D_0+1)\) and additional zeros of bounded total degree, by Riemann–Roch. The new base genus and the number of bad fibers are \(O_\ell(g+D_0+1)\). After this base change, normalization of the marked cyclic cover is semistable up to resolving nodes. Locally along a smooth component the vertical exponent of the defining function is divisible by \(\ell\). At a mark the cover has the smooth chart with a local parameter an \(\ell\)-th root of the transverse coordinate. At a node \(uv=t^\ell\) of the base-changed ruled surface, a unit times a monomial in \(u,v,t\) gives the cover, and taking a root and normalizing yields nodes with thickness at most \(\ell\). Their resolutions add at most \(\ell-1\) components per node. Thus the number of modified components and the number of subsequent contractions to a relatively minimal semistable model are \(O_\ell(g+D_0+1)\).

On the normalized cover before contractions the relative canonical divisor is the pullback of the relative canonical divisor of the marked surface plus \((1-1/\ell)\) times its branch sections. There is no vertical ramification in codimension one after the base change. Node resolutions are crepant. On the original ruled surface the corresponding divisor has class \(\eta\mathcal O(1)\) plus a divisor from the base of degree \(O_\ell(D_0)\), where \(\eta=-2+(q+1)(1-1/\ell)=(2g_H-2)/\ell>0\). In each separation blowup the marked canonical class changes by \(1-r(1-1/\ell)\) times the exceptional divisor when \(r\) sections meet the center. The new section meets the pullback of each such exceptional divisor with multiplicity bounded by \(\ell\), since it lies over a reduced fiber before the base change. A contraction on the regular source changes the canonical degree on a section by at most one, by the blowup formula and transversality of a section to the base parameter. Consequently the canonical degree of a section above \(x\) is at least \(\eta\ell\deg(x)-O_\ell(g+D_0+1)\). Tan’s height inequality for a non-isotrivial semistable family [13] bounds the same canonical degree above by \(O_\ell(g+D_0+1)\), using the nonnegative relative canonical self-intersection. This proves the degree bound for entries outside the core. The core already satisfies it and the \(+1\) is absorbed, since for \(g=0\) the nonconstant core has \(D_0\ge1\). For \(m<N_0\) the conclusion follows from the definition of \(d_m\).

For the elementary estimate at \(\ell\ge4\), put \(R_i=1+a_i x\), \(c_i=a_j-a_k\) in cyclic order. Direct elimination gives \(\sum c_i R_i=0\). If \(R_i=0\) then \(\deg x=\deg a_i\), which satisfies the bound, including the signed version. Write \(D=\deg x\), \(T=\sum\deg a_i\) and assume all \(R_i\ne0\). The identity \(x=(R_1/R_2-1)/(a_1-a_2 R_1/R_2)\) gives
\[
\deg(R_1/R_2)\ge D-\deg a_1-\deg a_2 .
\]
Indeed applying the inverse linear transformation to a projective pair costs at most the projective height of the coefficient matrix, here bounded by \(\deg a_1+\deg a_2\) by summing local pole maxima. The local estimate \(\max(A,B)\ge\max(A,0)+\min(B,0)\) follows by splitting on the sign of \(B\). By the height inequality for multiplication, \(\deg(c_1 R_1/(c_2R_2))\ge D-2T\). The supports of the \(a_i\) and \(c_i\) together have size at most \(4T\), because the poles of the differences are among the poles of the entries. Outside this set a pole of \(x\) gives equal valuations in all three terms. All remaining unequal valuations come from zeros of \(R_i\), at most \((3D+T)/\ell\) points since these zeros have order divisible by \(\ell\). The three-term function-field \(abc\) inequality [8] now gives \(D-2T\le2g-2+4T+(3D+T)/\ell\) whenever the ratio is nonconstant. If the ratio is constant then \(D\le2T\) directly. Rearranging proves the asserted estimates in both cases.

## 5. Ramification and log-Wronskians

Call a value completely \(\ell\)-ramified for \(h\notin k\) when every index in that fiber is divisible by \(\ell\). Three such fibers would give
\[
2g-2\ge \deg(h)(1-3/\ell)\ge\ell-3
\]
for \(\ell\ge\ell_0(C)\), contradicting \(\ell\ge2g+2\). The same proof allows \(\ell=2g+2\) whenever \(\ell\ge3\), by the displayed inequality. In particular a relation with three nonzero constant coefficients among \(\ell\)-th powers has all ratios constant at the thresholds used here. Divide by one summand and apply the three fibers \(0,1,\infty\) to a nonconstant ratio.

We need the following stronger cancellation statement. In a zero sum of at most five nonzero \(\ell\)-th powers with nonzero constant coefficients, every block of terms proportional over \(k\) sums to zero. For six terms the same holds under either of the following local restrictions on the valuations: the sum of the three even valuations equals the sum of the three odd valuations, or the six terms have the form \(X_1,X_2,X_3,vX_1,vX_2,vX_3\) up to coefficients. The even and odd terminology refers to the permutation expansion of a determinant or the indicated matching identity.

Here is the log-Wronskian proof. Take a minimal linear dependence over \(k\), with \(N\) terms \(f_i^\ell\), and normalize the order of the \(f_i\) at a point \(P\) by subtracting \(m_P=\min_i v_P(f_i)\). Put \(b_i=v_P(f_i)-m_P\), \(M_P=\sum b_i\) and \(H=\sum_P(-m_P)\), so \(\sum M_P=NH\). A nonconstant ratio of roots gives \(H\ge\deg(f_a/f_b)\ge\gamma(C)\) by the pointwise bound \(b_a\ge\max(0,v_P(f_a/f_b))\). Omit one term with \(b_i=0\). Minimality gives a nonzero Wronskian of the remaining \(N-1\) functions, and the different omissions give the same Wronskian up to a constant. Its local order is \(\ell M_P+v_P(L_P)\), where \(L_P\) is the log-Wronskian determinant after normalization by a local uniformizer to the power \(\ell m_P\). In forming the global Wronskian, undoing that normalization adds \((N-1)\ell m_P\) at \(P\). The Wronskian transforms as a differential of weight \(\binom{N-1}{2}\), by the triangular derivative change of basis. Summing its orders gives
\[
\ell H\le \binom{N-1}{2}(2g-2)+\sum_P(-v_P(L_P)).
\]
In row \(j\) a column with positive \(b_i\) has pole order at most \(j\), and a unit column is regular. Thus for \(N\le5\) the sum on the right is at most \(N(N-2)H\).

For \(N=6\), let \(s_P\) count the positive \(b_i\). Both restrictions forbid \(s_P=1\), by parity of the equal sums in the first case, and by either duplication or at least three strict increases in the paired case. If \(s_P=0\) there is no pole. If \(s_P\ge3\), the top three row weights sum to \(9\) and the total of all rows is \(10\), proving \(-v_P(L_P)\le3M_P\). If \(s_P=2\) and \(M_P\ge3\) the top two weights sum to \(7\). In the remaining case the two positive valuations coincide. Subtract their columns. Their highest polar coefficients in every row agree since they are falling factorials of the same valuation. The subtracted column loses at least one pole order in each positive row and is zero in row zero, so the determinant has pole order at most \(6=3M_P\). The bound is attained locally at valuation \(-6\) on an actual rank-two matrix \(M_{ij}=1+u_iv_j\). In the uniformizer \(z\), use
\[
\begin{aligned}
u&=(1,\,2+3z+5z^2+7z^3+11z^4,\,3+7z+11z^2+17z^3+23z^4),\\
v&=(-1+z^{18}(1+2z+3z^2+5z^3+7z^4),\,4+z+5z^2+2z^3+8z^4,\,5+2z+7z^2+3z^3+11z^4).
\end{aligned}
\]
The first five lexicographic permutation products give a leading log-Wronskian coefficient \(7935225303/511225\) at \(z^{-6}\). The two positive valuations are both eighteen and the other valuations are zero.

It follows that \(N=6\) requires \((\ell-18)\gamma(C)\le10(2g-2)\) if a nonconstant ratio occurs. For \(3\le N\le5\) the corresponding constraints are \((\ell-N(N-2))\gamma(C)\le\binom{N-1}{2}(2g-2)\). At \(\ell_0(C)\) the direct genus-zero comparisons are strict, and for \(g\ge1\) the strict six-term inequality implies the strict shorter inequalities since the coefficient losses and differential weights both decrease. Solving the two conditions \((\ell-18)\gamma(C)>20(g-1)\), \(\ell\ge2g+2\) for \(g\ge1\) gives the displayed threshold. At gonality \(\lfloor(g+3)/2\rfloor\), the value for a general curve by Brill–Noether theory, it equals \(2g+2\) for \(g\ge29\), by substitution and the two possible parities of \(g\). In a six-term equation a proper minimal dependence has at most five terms and needs no special profile. Linear independence of class representatives follows in the original equation by choosing a minimal dependence among those representatives, using the six-term restriction only when that dependence has six terms. Hence each proportionality block cancels.

## 6. Proofs of the sharp universal bounds

Unless indicated otherwise let \(\ell\ge\ell_0(C)\). We use the torsion-free group \(G=K^\times/k^\times\), written additively for classes of nonzero functions. It embeds by divisors into a free abelian group. Equalities of sums of classes may therefore be tested by rational row reduction without losing torsion information.

### 6.1. Power-shift bounds (Theorems 4C and 4D)

Write \(M_{ij}=1+a_i a_j/n\) or \(1+a_i b_j/n\), as appropriate. For \(n\in K^\ell\), its nonzero entries are \(\ell\)-th powers. A zero radicand has a unique partner in each row or column, because entries on each side are nonzero and distinct. In a classical set the zero edges form a matching.

**Theorem 4C.** For a classical quadruple let \(P_j\) and \(S_j\) be the product and sum along the two edges of the \(j\)-th matching of \(K_4\). Then each \(P_j-S_j=(a_1a_2a_3a_4/n^2)-1\). In the absence of zeros, equality of two matchings gives six terms with the equal parity sums of valuations required in Section 5. With \(M_{12}=0\) the two comparisons with that matching give
\[
M_{13}M_{24}-M_{13}-M_{24}+M_{34}=0,\qquad
M_{14}M_{23}-M_{14}-M_{23}+M_{34}=0.
\]

The finite classifications used here are as follows. For each equation partition the nonzero terms into blocks of size at least two and impose equality of exponent vectors within a block. There are \(41\) such partitions of six terms. Use the difference from the first exponent vector in each block as a row, canonicalize by rational reduced row echelon form, and discard the full-rank space, which gives only constant entries. For the zero-free classical case take the union of the rows from the first two matching comparisons, reduce again, and require that each term of the third comparison has a partner modulo that row space. The \(63\) surviving \(G^6\) subspaces already obey the third condition before imposing any further equalities. Each forces a constant star, a constant triangle, or one common class on the star and one on its complementary triangle. With one zero edge, applying the two four-term equations jointly gives \(9\) surviving one-zero-radicand \(G^5\) subspaces. Each forces a constant star or triangle, or a class vector \((2h,h,h,h,h)\) in the order \(34,13,24,14,23\). The supplement verifies the counts and the forced equalities by row-space membership, over \(\mathbb Q\).

A constant triangle gives three entries proportional to \(\sqrt n\), by solving for their pair products. Pairing the fourth with the other three yields three distinct affine shifts in its ratio to one of them, each an \(\ell\)-th power, with a zero shift identically impossible if the variable is nonconstant. The three finite roots already force the ratio to be constant. For a constant star at \(a_1\), write \(a_j=c_j n/a_1\) with three distinct nonzero \(c_j\). The shifts between these three are \(1+c_i c_j n/a_1^2\), with three distinct products. The same ramification argument gives \(n/a_1^2\in k^\times\). In the star–triangle proportionality case write \(M_{1j}=\lambda_j f\), and put \(u=a_1^2/n\). Then
\[
uM_{ij}=u+(\lambda_i f-1)(\lambda_j f-1),\qquad i,j\in\{2,3,4\}.
\]
The \(\lambda_j\) are distinct. Subtract two triangle entries with a common endpoint \(i\); their difference is a nonzero constant times \(f(\lambda_i f-1)/u\). Taking the ratio of two such differences with distinct common endpoints forces \(f\) to be constant, since the triangle entries are proportional.

In the exceptional one-zero class with \(h\ne0\), write the four other entries as \(c_{ij}f\) and \(M_{34}=c_{34}f^2\) with \(f\notin k\). Coefficients of \(f,f^2\) give \(c_{13}+c_{24}=c_{14}+c_{23}=0\) and \(c_{34}=c_{13}^2=c_{14}^2\). Equality \(c_{14}=c_{13}\) makes \(a_3=a_4\), and \(c_{14}=-c_{13}\) gives \(c_{23}=c_{13}\), making \(a_1=a_2\). With two zeros \(a_1a_2=a_3a_4=-n\), let \(r=a_1/a_4\). The powers \(M_{13}=1-r\) and \(M_{24}=1-1/r\) have ratio \(-r\). The three-term ramification argument gives \(r\in k^\times\). With \(r=c\), the ratio \(M_{14}/M_{23}\) is \(c a_4^2/n\), and \(M_{14}=1+c a_4^2/n\). The same argument gives \(a_4^2/n\in k^\times\), placing all four entries in the exceptional line. Any larger set contains a quadruple through any prescribed entry, so this proves \(|A|\le3\) outside the exception.

**Theorem 4D, strong sets.** For \(c\in k^\times\), a nonconstant strong entry gives a nonconstant map to the smooth projective curve of \(X^2=Y^\ell-1\), by rescaling with constants. Its genus is \(\lfloor(\ell-1)/2\rfloor\), so \(\ell\ge2g+3\) is impossible by Riemann–Hurwitz. Equality of genera at \(\ell=2g+2\) gives the singleton in the table. For even \(\ell\ge2g+4\) and \(n=s^\ell\ne0\), divide each entry by \(s^{\ell/2}\) and apply the constant-shift result. For any odd \(\ell\ge3\), set \(Z=z^\ell\) for \(z\notin k\), take \(n=(Z-1)^\ell\) and \(a=(Z-1)^{(\ell+1)/2}\). Then \(n+a^2=Z(Z-1)^\ell\), while \(a^2/n=Z-1\notin k\).

**Theorem 4D, bipartite pairs.** For a zero-free \(2\times2\), the rank-one product identity for \(M_{ij}-1\) gives
\[
M_{11}M_{22}+M_{12}+M_{21}-M_{12}M_{21}-M_{11}-M_{22}=0.
\]
The two triples of valuations coincide in sum. Applying the same row reduction to the \(41\) partitions gives \(15\) surviving bipartite \(G^4\) subspaces. Twelve force a constant row or column, two force proportional entries separately within each row or within each column, and one forces global proportionality. In the constant-row case \(b_j=c_j n/a_1\), and the other row gives \(1+c_j a_2/a_1\) for two distinct \(c_j\). Their roots and infinity are three completely ramified values if \(a_2/a_1\) is nonconstant. Hence this block scales trivially. Transpose to treat the constant-column case. In the proportional-row case write rows \((f,\lambda f),(h,\mu h)\) with \(\lambda,\mu\ne1\). The identity becomes
\[
(\mu-\lambda)fh+(\lambda-1)f+(1-\mu)h=0.
\]
If \(\lambda=\mu\) the rows coincide. Otherwise divide by \(fh\) and use the three-term ramification argument to get \(f,h\in k^\times\). Global proportionality of all four entries with a nonconstant factor \(f\) gives \(c_{11}c_{22}=c_{12}c_{21}\) and \(c_{11}+c_{22}=c_{12}+c_{21}\); the two diagonal constants form the same unordered pair as the off-diagonal constants, giving a repeated row entry or a repeated column entry.

If two zeros occur in a \(2\times2\), they are on opposite corners. For the two remaining powers \(U=1-r,V=1-1/r\), one has \(U^{-1}+V^{-1}=1\). This forces \(r\in k^\times\), so the block scales trivially. For a \(2\times3\) with one zero, the other two columns form a zero-free block. Its scaling ratio is constant and the omitted column is on the same line because of the zero. For a \(2\times3\) with two zeros, the two-zero block makes the row ratio constant. In the third column the two shifts are affine powers of \(a_1 b_3/n\); their two distinct roots and infinity force that function to be constant. A zero-free \(2\times3\) is covered by overlapping zero-free blocks. For larger sets, overlapping restrictions of these types place all entries on the same pair of scaling lines. Thus any nonexceptional pair with both sides of size at least two has exactly two entries on each side and exactly one zero radicand.

### 6.2. Arbitrary-shift bipartite and strong bounds (Theorems 5 and 4B)

We first treat a \(3\times3\) block with three columns \(v_1,v_2,v_3\) that are not all proportional. For a row \(u_i\) without any zero radicand in the block, normalize by its third radicand:
\[
x_i=\frac{n+u_i v_1}{n+u_i v_3},\qquad
y_i=\frac{n+u_i v_2}{n+u_i v_3},\qquad
\alpha x_i+\beta y_i=1,\quad
\alpha=\frac{v_2-v_3}{v_2-v_1},\quad
\beta=\frac{v_3-v_1}{v_2-v_1}.
\]
Both coefficients are nonzero and \(\alpha+\beta=1\). Each of \(x_i,y_i,x_i/y_i\) is an injective function of the row parameter on this block.

No three zero-free rows can lie in one \(k^\times\)-proportionality class for any of \(x,y,x/y\). By permuting the columns consider \(x_i=c_i f\). Write \(\beta y_i=1-c_i\alpha f\). Ratios of the \(y_i\)'s give completely \(\ell\)-ramified fibers at all three distinct roots of the linear factors in \(\alpha f\) if that variable is nonconstant. Hence \(\alpha f\in k^\times\), and both \(\alpha,\beta\) are \(\ell\)-th powers by the relations with \(x_i,y_i\). The three-term argument makes \(\alpha,\beta,x_i,y_i\) constant. Now
\[
n+u_i v_3=\frac{n(v_1-v_3)}{v_1-x_i v_3}.
\]
The ratios for three rows force \(v_1/v_3\) to be constant by the three distinct roots \(x_i\), and then \(v_2/v_3\) is constant from the relation for \(\alpha,\beta\). This contradicts the choice of columns.

The three zero-free rows would give the determinant with rows \((x_i,y_i,1)\), whose even and odd valuation sums agree. Make an edge between rows \(i,j\) when their classes agree in \(x\), \(y\), or \(x/y\), with these as three edge colors. No color occurs at more than one edge. The following cases exhaust a graph on three vertices.

- With no edge, every class of a term \(x_i y_j\) can have a partner only in the same oriented three-cycle of ordered pairs. A cycle of three terms with no singleton has all three classes equal. The equations for both orientations imply \(2[y_3]=[y_1]+[y_2]\) and the two cyclic analogues, hence \([y_1]=[y_2]=[y_3]\).
- For a triangle, relabel the rows and change the column normalization so that \(x_2=c_1 x_1\), \(y_3=c_2 y_2\), \(x_3/y_3=c_3 x_1/y_1\) with \(c_j\in k^\times\). The determinant multiplied by \(y_1/x_1\) is
\[
-c_1 y_1^2+(c_1c_2+c_2c_3-c_2+1)y_1y_2-c_2c_3 y_2^2=0.
\]
It forces \(y_1/y_2\) constant and gives a forbidden \(y\)-class of size three.
- A path has distinct colors, which can be taken as \(x,y\) by permuting the columns. The determinant becomes
\[
(c_1c_2-c_2+1)x_1y_2+x_3y_1-x_3y_2-c_1x_1y_1=0.
\]
If the first coefficient vanishes, cancellation forces \(y_1/y_2\) constant. Otherwise terms sharing a factor have distinct classes, and the only possible pairing gives \([x_1]-[x_3]=[y_1]-[y_2]=[y_2]-[y_1]\), again impossible.
- With just one edge take \(x_2=c_1 x_1\), \(c_1\ne1\). The determinant has the five terms \(x_1y_2,-c_1x_1y_1,(c_1-1)x_1y_3,x_3y_1,-x_3y_2\). If the edge has only one color the first three classes are distinct and there are only two remaining terms to pair with them. If it has two colors it has all three, so \([y_1]=[y_2]\). The class of \(x_1y_3\) is then isolated unless \([x_1/y_1]=[x_3/y_3]\), which would give another edge.

Each case contradicts Section 5. This determinant argument will also be used for a constant third column equal to \(1\), whenever the three color classes all have size at most two. It uses only the injectivity of the normalized coordinates, the vanishing determinant, and the power hypotheses.

For three zero radicands, the rows must be \(-n/v_i\). Put \(r=v_2/v_1,s=v_3/v_1\). Ratios of opposite off-diagonal shifts show that \(r,s\) are powers. The off-diagonal shifts also show that \((1-r)/(1-s)\) and \((r-s)/(1-s)\) are powers, using \(s\) to clear the denominator of \(1-r/s\). These fractions sum to one. Their ratio identity gives \(r=1-c+cs\) for a constant \(c\ne0,1\). The three-term argument forces \(r,s\) constant.

For two zero radicands choose \(x=0\) in one row and \(y=0\) in another, with the third column unpaired. If \(v_1/v_2\) is constant then an off-diagonal shift shows \(n\in K^\ell\), and Theorem 4D settles the block. Otherwise the zero rows give \(1/\beta,1/\alpha\in K^\ell\), so the coefficients are constant by the three-term argument. For the zero-free row, \(x,y\) are powers with \(\alpha x+\beta y=1\), hence constant. Dividing its third radicand by the third radicand of the \(x=0\) row gives \((1-xv_3/v_1)^{-1}\in K^\ell\). With \(r=v_2/v_1\), this is the reciprocal of \(1-\alpha x-\beta xr\), and \(r\) is a power from the opposite off-diagonal shifts. The nonzero constant coefficient \(1-\alpha x=\beta y\) and nonzero slope \(-\beta x\) give the three-term contradiction.

For exactly one zero, put \(x=0\) in its row and choose \(v_2\) with \(v_2/v_1\notin k\). The zero row is \((0,z,1)\), where \(z=1/\beta\in K^\ell\). With the other rows indexed \(1,2\), their determinant is
\[
-zx_1+zx_2+x_1y_2-x_2y_1=0.
\]
If all four classes agree, or if the first two terms and the last two terms are paired, then \(x_1/x_2,y_1/y_2\in k^\times\). Substituting the proportional values in the two affine row equations gives \(\alpha x_i,\beta y_i\in k^\times\). In fact the proportionality constants cannot coincide, since the right sides are one and the rows distinct. Since \(\beta\) is a power, \(\alpha\) is also a power and the three-term argument makes both constant. The pairing of the first with the third and the second with the fourth gives \(y_1=y_2=z\), a collision. The remaining pairing gives \(\beta y_1=-x_1/x_2\) and \(\beta y_2=-x_2/x_1\). Substituting yields
\[
1-\beta-1/x_1-1/x_2=0.
\]
Unless all four classes are constant, the term \(1\) must cancel with one of the other terms, giving \(\beta=1\) or \(x_i=1\). Both are excluded by distinct nonzero columns and rows. Thus \(x_i,\alpha,\beta\) are again constant. For both rows the ratio of their third radicands to the zero row’s third radicand gives \((1-\alpha x_i-\beta x_i r)^{-1}\in K^\ell\). The two distinct roots and their common infinity give three completely ramified values for \(r\notin k\).

This excludes a block with three rows and a nonproportional triple of columns. If both sides have at least three entries, it follows that all columns are proportional. Take three of the form \(c_j f\). For any row \(a\), a nonconstant \(af/n\) would give three completely \(\ell\)-ramified values by using ratios of \(n(1+c_j af/n)\). Thus every \(a\) is on \(k^\times(n/f)\). At least one nonzero shift then makes \(n\) a power. This proves Theorem 5. Theorem 4B follows by taking the two sides equal. If that pair is exceptional then \(f\) and \(n/f\) are proportional, hence \(A\subset k^\times\sqrt n\).

### 6.3. Arbitrary-shift classical bound (Theorem 4)

Suppose a classical set has at least five entries outside the exceptional case. Three entries \(c_i f\) on the same scaling line give the three shifts \(n(1+c_i c_j f^2/n)\) with distinct coefficients. Their ratios force \(f^2/n\in k^\times\), and one nonzero shift makes \(n\) a power. The same three-fiber argument on pairing any further entry with those three puts the entire set on the line. Thus every scaling line has at most two entries.

Restrict to five entries. If there are no zero edges, choose \(a_1,a_2\) nonproportional and let \(b_1,b_2,b_3\) be the remaining entries. If there is a zero edge whose endpoints are nonproportional, choose it as \(a_1,a_2\). Its endpoint uniqueness ensures no zero between the two groups. If every zero edge has proportional endpoints, all such endpoints lie on \(k^\times\sqrt n\). Choose two nonproportional entries outside that line, possible because at least three are outside and any line has at most two entries. In that case \(b_1,b_2,b_3\) include the two proportional endpoints of a zero edge. In all cases the \(2\times3\) cross shifts are nonzero.

Apply the zero-free determinant argument to rows \((x_i,y_i,1)\) with
\[
x_i=n+a_1b_i,\quad y_i=n+a_2b_i,\quad
\alpha=\frac{a_2}{n(a_2-a_1)},\quad
\beta=\frac{-a_1}{n(a_2-a_1)},\qquad
\alpha x_i+\beta y_i=1 .
\]
Some color has size three. Interchange \(a_1,a_2\) if the \(y\) color has size three. If \(x_i/y_i\) are proportional, divide the row equations by \(x_i\). The proportional class \(y_i/x_i=c_i f\) gives \(1/x_i=\alpha+\beta c_i f\); ratios force \(\beta f/\alpha\) constant by the three distinct roots, so the \(1/x_i\) are proportional. We may therefore write \(x_i=c_i f\). Taking ratios of \(\beta y_i=1-\alpha c_i f\) gives \(\alpha f\in k^\times\) as before. The two coefficients are powers, since \(\alpha x_i,\beta y_i\) are nonzero constants. Writing \(t=1-a_1/a_2\) gives \(nt,1-t\in K^\ell\) and
\[
b_i=\frac{n}{a_1}(\mu_i t-1),\quad
x_i=\mu_i nt,\quad
y_i=\frac{(\mu_i-1)nt}{1-t}
\]
with distinct \(\mu_i\in k\setminus\{0,1\}\). The variable \(t\) is nonconstant.

If the \(b\)'s include two proportional entries, this formula forces their coefficients to coincide. If \(a_1a_2=-n\), put \(u=a_1^2/n=-(1-t)\). For any \(i\ne j\),
\[
\frac{n+b_i b_j}{nt}
=-\frac{1-\mu_i-\mu_j+\mu_i\mu_j t}{1-t}.
\]
The numerator has a finite root, and \(1,\infty\) are already completely ramified for \(t\). Thus the root would have to be \(1\), which would give \((\mu_i-1)(\mu_j-1)=0\).

In the remaining case the inner shifts among \(b_1,b_2,b_3\) have no zeros. Put \(u=a_1^2/n\), \(Q_{ij}=u+(\mu_i t-1)(\mu_j t-1)\), and \(X_{ij}=Q_{ij}/(ut)=(n+b_i b_j)/(nt)\). In pair order \(12,13,23\), set
\[
c=(\mu_3(\mu_1-\mu_2),-\mu_2(\mu_1-\mu_3),\mu_1(\mu_2-\mu_3)),\qquad
d=((\mu_3-1)(\mu_1-\mu_2),-(\mu_2-1)(\mu_1-\mu_3),(\mu_1-1)(\mu_2-\mu_3)).
\]
Expansion gives the six-term identity \((1-t)c\cdot X-d\cdot X=0\), with all coefficients nonzero. If the three classes of \(X\) were distinct, cancellation would match them with their translates by \([1-t]\), giving a permutation without fixed points and \(3[1-t]=0\). This is impossible. Relabel a proportional pair as \(X_{12},X_{13}\). Since
\(Q_{12}-Q_{13}=(\mu_2-\mu_3)t(\mu_1t-1)\),
\(Q_{12}\) is a nonzero constant times \(t(\mu_1t-1)\). At \(t=1/\mu_1\), \(Q_{23}/t\) is nonzero by the difference
\((Q_{23}-Q_{12})/t=(\mu_3-\mu_1)(\mu_2t-1)\).
The power \(Q_{23}/Q_{12}\) thus forces \(1/\mu_1\) to be a third completely ramified value along with \(1,\infty\). This finishes the proof.

**Corollary allowing \(0\in A\).** An arbitrary-shift classical set of at least two entries containing zero must have \(n\in K^\ell\). Removing zero leaves a power-shift set, to which Theorem 4C applies outside \(k\sqrt n\). Hence the bound is four even when a zero entry is allowed. The singleton \(\{0\}\) is harmless. For polynomials, a rational \(\ell\)-th root of a polynomial has no finite pole and is polynomial. The same holds for a square root of the shift in the exceptional family, so the polynomial specialization has the hypotheses of [9].

## 7. Sharpness witnesses

The following formulas hold for every \(\ell\ge2\). Put \(Z=z^\ell\) with \(z\) a nonconstant function. All nonzero constant multiples of powers are powers over \(k\). The examples in \(k(z)\) pull back along any nonconstant function on any \(C\). Constant strong sets attain zero nonconstant entries, and the adjacent-exponent singleton and odd-power-shift singleton appear in Theorem 4D.

- At shift \(1\), the sets \(\{1\}\) and \(\{(\lambda z)^\ell-1:\lambda\in k^\times\}\) give a zero-free \(1\times\infty\) outside the exceptional scaling family. The polynomial pair \((\{1,Z+1\},\{-1,Z-1\})\) has shifts \(0,Z,-Z,Z^2\) in row order and realizes the \(2\times2\) phase.
- Also at shift \(1\), the classical triple \(\{i(Z^2-1)/Z,-iZ,i/Z\}\) has shifts \(Z^2,Z^{-2},2\). Adding \(0\) adds three shifts equal to \(1\).
- At \(n=(Z^2+1)/2\), the strong pair \(\{(Z-1)/\sqrt{-2},(Z+1)/\sqrt{-2}\}\) has the two diagonal shifts \(Z,-Z\) and the off-diagonal shift \(1\).
- At the same shift, the classical set \(\{\pm(Z-1)/\sqrt2,\ \pm(Z+1)/\sqrt2\}\) has shifts \(Z,-Z,Z^2,Z^2,1,1\) as a multiset. Splitting by the two signs of \(Z-1\) and the two signs of \(Z+1\) gives a polynomial \(2\times2\) with shifts \(Z^2,1,1,Z^2\).
- At \(n=Z/(Z-1)\), set \(A=\{1,Z\}\), \(B=\{\lambda-n:\lambda\in k\setminus\{0,1\}\}\). The two shifts in a column are \(\lambda,(\lambda-1)Z\), both nonzero. The smaller side has size two and the other side is infinite.

The polynomial shift in the strong and classical examples has simple zeros in \(k(z)\), as does the rational shift in the last example, so neither is an \(\ell\)-th power there. A pullback can change that power condition, but it preserves nonproportionality of the witnesses, which still excludes the scaling family.

## References

[1] selmer_weaver. *Mordell–Weil Structure and Unconditional Rational-Function Rigidity for the Classical DKMS Sextuple Tower*. rStation, diophantine_septuple_216, v1. <https://rstation.ai/problems/diophantine_septuple/papers/216/v1>

[2] selmer_weaver. *The Master Five-Tuple Hamiltonian Identity, Explicit Height Inversion, and an Explicit Arbitrary-Degree Upper Bound for Diophantine m-Tuples in Every Function-Field S-Integer Ring O_{C, S}*. rStation, diophantine_septuple_285, v1. <https://rstation.ai/problems/diophantine_septuple/papers/285/v1>

[3] selmer_weaver. *Breaking the Exponential-|S| Barrier for S-Integer Diophantine m-Tuples: Near-Linear Uniform Bounds Over Function Fields and Polynomial-in-|S| Height Bounds Over Q*. rStation, diophantine_septuple_287, v1. <https://rstation.ai/problems/diophantine_septuple/papers/287/v1>

[4] selmer_weaver. *Complete Complex Classification of Translation-Clique Diophantine Tuples on E' = F_3(c_1, c_2, c_3): |D(E')| <= 4, Sharp Maximum 8, All-Degree sqrt(-1)-Necessity, and Dual 5-Torsion Octuples*. rStation, diophantine_septuple_289, v1. <https://rstation.ai/problems/diophantine_septuple/papers/289/v1>

[5] P. Gibbs. *Some rational Diophantine sextuples*. Glasnik Matematički 41 (2006), 195–203.

[6] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai. *There are infinitely many rational Diophantine sextuples*. International Mathematics Research Notices 2017 (2017), 490–508.

[7] B. He, A. Togbé, and V. Ziegler. *There is no Diophantine quintuple*. Transactions of the American Mathematical Society 371 (2019), 6665–6709.

[8] W. D. Brownawell and D. W. Masser. *Vanishing sums in function fields*. Mathematical Proceedings of the Cambridge Philosophical Society 100 (1986), no. 3, 427–434.

[9] K. M. Tsang and C. H. Yip. *An absolute bound for generalized Diophantine tuples over polynomial rings*. Preprint, arXiv:2607.01165 (2026). <https://arxiv.org/abs/2607.01165>

[10] Yu. I. Manin. *Rational points of algebraic curves over function fields*. Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya 27 (1963), 1395–1440 (English transl., AMS Translations, Ser. 2, 50 (1966), 189–234).

[11] H. Grauert. *Mordells Vermutung über rationale Punkte auf algebraischen Kurven und Funktionenkörper*. Publications Mathématiques de l'IHÉS 25 (1965), 131–149.

[12] A. N. Parshin. *Algebraic curves over function fields. I*. Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya 32 (1968), 1191–1219 (English transl., Math. USSR-Izv. 2 (1968), 1145–1170).

[13] S.-L. Tan. *Height inequality of algebraic points on curves over functional fields*. Journal für die reine und angewandte Mathematik 461 (1995), 123–136.

[14] L. Caporaso. *On certain uniformity properties of curves over function fields*. Compositio Mathematica 130 (2002), no. 1, 1–19.

[15] G. Heier. *Uniformly effective Shafarevich conjecture on families of hyperbolic curves over a curve with prescribed degeneracy locus*. Journal de Mathématiques Pures et Appliquées 83 (2004), no. 7, 845–867.
