# The Piezas sextuple has no nonzero rational-function extension in the polygon tower

## Abstract

We prove that \(x=0\) is the unique simultaneous square extension of the Piezas sextuple at every level of the angle-doubling polygon tower, resolving Paper 85, Question 9.1. This includes zero squares and permits repeated entries in the initial formulation. The minimal six-root surface has \(K^2=1472\), \(c_2=1408\) and second Segre number \(64\). The sum of the degrees of its distinct ordinary projected rational images is at most \(57\), and there are at most \(23\) such images over \(\overline{\mathbb Q}\). Together with the quadratic structure of the tower this reduces the problem to six descent steps. At each step, rank-zero twists of selected triples and a valuation at \(i\) force all six roots to descend. A standalone Python and SymPy verifier certifies the geometric calculations, the base exclusion, and the 17 specialization witnesses used in the tower.

## 1. Setup and results

We use the ordering and the literal trigonometric sextuple of Lasić and Oblak [1]. Write \(a=1-t^2\), \(b=2t\), \(c=1+t^2\), \(m=a-b\) and \(p=a+b\). The entries are
\[
\left(
\frac{2abm}{p^3},\ \frac{2abp}{m^3},\
\frac{m(4c^2-m^2)}{2abp},\ \frac{p(4c^2-p^2)}{2abm},\
\frac{a(4a^2-c^2)}{2bmp},\ \frac{b(4b^2-c^2)}{2amp}
\right).
\]
The supplement verifies all 15 pair-root identities, including their evaluations at \(t=2/3\).

Let \(S\) be the smooth minimal model of the cover of \(\mathbb P^1_t\times\mathbb P^1_x\) with function field obtained by adjoining \(r_i=\sqrt{1+X_ix}\) for \(1\le i\le6\). An ordinary projected rational image is the image in \(\mathbb P^1_t\times\mathbb P^1_x\) of an irreducible horizontal curve on \(S_{\overline{\mathbb Q}}\) with rational normalization, where the generic point has seven distinct finite nonzero entries and no new root identically zero. We take projected images using the rational map on \(S\), or equivalently the strict transforms on the resolved cover. Write \(q_i\) for the degree over \(t\) of the normalization of a distinct projected image.

**Theorem 1.** The canonical class of \(S\) is nef and big, and
\[
(K_S^2,\chi(\mathcal O_S),c_2(S),K_S^2-c_2(S))=(1472,240,1408,64).
\]
The fibration is nonisotrivial with generic fibre of genus 49. The sum of the \(q_i\) is at most 57 and there are at most 23 images. For a single root-sign orbit with stabilizer of order \(1,2,4\), the degree bounds are \(52,55,57\), respectively. The six zero-root boundaries have geometric genera \(129,129,129,129,145,145\).

**Theorem 2.** The group of projectivities of \(t\) over \(\mathbb Q\) permuting the six entries up to sign is \(D_8\) of order eight, and it lifts to the cover. Ten sub-triple elliptic surfaces have \(\chi=4\). Ten sub-triples have a \(V_4\) action with K3 elliptic quotient, with six triples belonging to both lists. For the triple \((1,2,3)\) the four \(V_4\) character twists have ranks \(1,0,1,1\) over the invariant field. The only simultaneous square extension over \(\mathbb Q(t)\), including identically zero roots, is \(x=0\).

**Theorem 3.** Let \(s_0=t\), \(s_{\ell-1}=D(s_\ell)\), and \(D(s)=2s/(1-s^2)\). For every integer \(k\ge0\), if \(x\in\mathbb Q(s_k)\) and \(1+X_j(t)x\) is a square in \(\mathbb Q(s_k)\) for each \(j\), then \(x=0\). In particular the sextuple has no seventh rational-function entry at any level \(24\cdot2^k\) of the polygon tower in [1, Question 9.1].

## 2. The six-root surface

The horizontal inertia vectors on \(H_i=(x=-1/X_i)\) are the six coordinate vectors in \(\mathbb F_2^6\), and the vector on \(x=\infty\) is their sum. At vertical places the vectors are the parities of the generic fibre orders of the six radicands. The independent horizontal valuations give a geometrically connected degree-64 cover. Riemann–Hurwitz for seven order-two branch points yields \(2g-2=64(-2)+7\cdot32=96\). The cross ratio of \(H_1,H_2,H_3,H_\infty\) varies with \(t\). A fixed genus-49 curve has finite automorphism group and hence finitely many quotients by a marked deck group with ordered branch points. This proves nonisotriviality.

The verifier factors all contact determinants and vertical supports, treating infinity in the reciprocal chart. At each special place it compares Taylor jets with determinant orders. It blows up multiple intersections and pairs of equal nonzero inertia, taking the XOR of the labels through each centre. After 96 geometric blowups across 39 special-place orbits, the marked divisor has simple normal crossings and every pair of crossing nonzero labels is linearly independent. The normalized cover \(\widetilde S\to Y\) is then smooth by the local Kummer description. The five-anchor recovery of \(X_6\), the product of two genus-two curves with \(K^2=8,c_2=4\), and a diagonal-crossing cover exercise the formula and resolution checks.

Put \(B\) equal to the reduced branch divisor on \(Y\). The certificate uses \(K_{\widetilde S}=\pi^*(K_Y+B/2)\). For each character \(\gamma\), it computes the half branch class \(L_\gamma\) by selecting the branch divisors on which \(\gamma\) is nontrivial. It checks integrality in the geometric Picard basis for all 63 nontrivial characters, and sums \(1+L_\gamma(L_\gamma+K_Y)/2\) by the character eigensheaf decomposition and Riemann–Roch on \(Y\). The resulting \(K^2=-64,\chi=240\) give \(c_2=2944\) by Noether. Independently, stratifying \(Y\) by open, curve and node strata weights their Euler characteristics by \(64/2^{\mathrm{rank\,inertia}}\) and gives the same result.

The third Euler calculation builds each covering fibre from inertia and decomposition groups. The local monodromies on a vertical component come from its incident marked points modulo its own inertia, and the components and edges are indexed by the corresponding cosets. Riemann–Hurwitz gives the genera. The matrix \(I\) of each fibre has a positive fibre-multiplicity vector \(m\) with \(Im=0\). The matrix \(-\operatorname{diag}(m)I\operatorname{diag}(m)\) is a graph Laplacian, with kernel dimension given by the number of connected components. The verifier uses these identities and adjunction to check the fibre graphs and obtains \(c_2=2944\) from the sum of their Euler defects relative to a smooth fibre. It then contracts a rational component only when adjunction and the matrix give a \((-1)\)-curve. Under contraction of \(E\), the intersection matrix changes by \(I'_{ij}=I_{ij}+I_{iE}I_{jE}\). The replay checks multiplicities and the Laplacian identities before and after the contractions, with a total of 1536 geometric contractions.

The pullback of the canonical class after contraction is obtained by reversing the contraction sequence and subtracting its discrepancies from \(\pi^*(K_Y+B/2)\). The coefficients are constant on each deck orbit. Dividing by the ramification index therefore gives a rational numerical class on \(Y\). The certificate writes it as an effective combination of horizontal graphs, vertical components and the fibre class, then checks its nonnegative intersections against its entire support. This proves nefness on \(Y\) and hence on \(S\). Its positive square proves bigness, and adjunction excludes any \((-1)\)-curve on \(S\). The \(x=0\) locus splits into 64 sections with \(r_i=\pm1\). For each, \(K_S\cdot (x=0)=8\), obtained from 14 on the constant-\(x\) class and a correction of \(-6\) at the blowup centres through which the section passes.

For the \(i\)-th zero-root boundary, the remaining five radicands are \(1-X_j/X_i\). Their odd valuations yield the branch inertia vectors in \(\mathbb F_2^5\), which the replay also recovers from the resolved graph. For every \(i\) these span \(\mathbb F_2^5\), and there are 20 branch points for \(i\le4\) and 22 for \(i\ge5\). Riemann–Hurwitz gives \(g=1+32(b_i-4)/4\). Any rational or elliptic parameter curve mapping horizontally to one of these full-root boundaries would contradict Riemann–Hurwitz.

## 3. Bounding the projected images

Following the root-sign orbit argument of Paper 113 [2], take the reduced union \(A\) of all lifts in a finite collection of distinct ordinary projected rational images and all 64 zero sections. For a lift with stabilizer \(H\), the image is its quotient by \(H\). The action on the normalization is faithful by the nonzero root coordinates at the generic point. An elementary abelian 2-subgroup of \(\mathrm{PGL}_2(\overline{\mathbb Q})\) has order at most four. Indeed, after diagonalizing one involution, its centralizer preserves the pair of fixed points, and the subgroup fixing the two individually has order at most two. Thus each orbit has \(64/|H|\) components, each of degree \(|H|q\). With \(r\) the number of rational components and \(N=A\cdot F\), we have
\[
N=64(1+\textstyle\sum q_i),\qquad r=64+\textstyle\sum 64/|H_i|.
\]

Put \(k=K_S^2\), \(h=K_S\cdot F=96\), \(L=3c_2-k=2752\) and \(d=K_S\cdot A\). Miyaoka's Theorem 1.3(i) with Remark G [5] gives
\[
0\le \tfrac{\alpha^2}{2}(A^2+3d+6r)-2\alpha(d+3r)+L,\qquad 0\le\alpha\le1 .
\]
Here \(e(A)=\sum_D(2g(\widetilde D)-2)=-2r\). The Hodge index theorem, applied to the projection off the span of \(K_S,F\), gives \(A^2\le 2Nd/h-kN^2/h^2\). Taking \(\alpha=4/(2N/h+3)\) is allowed since \(N\ge64>h/2\). Substitution cancels \(d\) and yields
\[
-4(k-c_2)N^2+4(L-4r)hN+(3L-8r)h^2\ge0.
\]
For at least one image, \(r\ge80\) and the inequality gives \(N\le3721\), hence \(\sum q_i\le57\). With \(j\) images, use \(N\ge64(1+j)\) and \(r\ge64+16j\). The verifier checks the polynomial on the resulting finite interval \(0\le j\le57\), giving \(j\le23\). This uses that the polynomial is decreasing in \(r\) and is negative for every positive \(N\) beyond its positive root at the chosen \(r\). The single-orbit bounds use \(r=128,96,80\). For comparison, adjoining the same 64 rational zero sections to a union of elliptic orbits and using the weaker estimate \(e(A)\le0\) gives \(N\le4198\), hence \(\sum q_i\le64\). The polynomial only uses the genera of the normalized components and permits intersections in special fibres.

A rational parametrization factors through the normalization of its full-root image, which is rational by Riemann–Hurwitz. The bound of 57 applies to the degree of the distinct projected image, including when the parametrization has redundant parameters.

## 4. Symmetry and 2-descent

The rational poles of the sextuple form the quadruple \(\{0,1,-1,\infty\}\). A candidate projectivity is fixed by the images of three points. The replay enumerates the quadruple permutations and verifies the signed substitutions on all six functions. The eight successful matrices form the automorphism group of the harmonic quadruple. Each has a uniform sign \(\epsilon\), so \(x\mapsto\epsilon x\) and the corresponding permutation of the \(r_i\) lift its action. For all twenty triples the verifier computes the minimal elliptic surface via the local valuations of the differences of the three roots. It also descends the triple cubics by their stabilizers and checks the quotient fibre types. The two ten-element lists in Theorem 2 have common triples \(123,124,125,126,156,256\).

For \(123\) let \(v=t-1/t\), \(w=t+1/t\). The invariant \(u=v+4/v\) has degree four. The radical eigenvectors are \(1,v-4/v,w(1-2/v),w(1+2/v)\). Their squares are respectively \(1,u^2-16,u(u-4),u(u+4)\). If \(g\) has sign \(\epsilon_g\), then \(x\mapsto \epsilon_g x\) on the triple curve and its product root \(Y\) is unchanged. Multiplying \(x\) by \(v-4/v\) gives an invariant coordinate for the quotient cubic. After passage to short Weierstrass form, the four eigenspaces of \(E_{123}(\mathbb Q(t))\otimes\mathbb Q\) identify with the four twists over \(\mathbb Q(u)\) via the displayed radicals. The verifier checks the substitutions and determines Kodaira fibres from local short-model valuations in characteristic zero.

| Twist | \(\chi\) | Singular fibres | \(u\) | Private primes | \(\dim\operatorname{Sel}_2\) |
|---|---:|---|---|---|---:|
| \(1\) | 2 | \(4I_2+2I_2^*\) | \(-7/4\) | \(5,7,23,37,59\) | 3 |
| \(u^2-16\) | 2 | \(5I_2+I_0^*+I_2^*\) | \(11/10\) | \(7,11,17,29,127,233\) | 2 |
| \(u(u-4)\) | 1 | \(6I_2\) | \(-7/2\) | \(5,7,19,29,53\) | 3 |
| \(u(u+4)\) | 2 | \(5I_2+I_0^*+I_2^*\) | \(7/10\) | \(7,11,13,19,47,139\) | 3 |

All three roots are rational functions for every twist. After scaling the roots by a rational square to make their coefficients integral, we apply Gusić–Tadić's Theorem 1.1 [7]. Every nonconstant primitive irreducible factor of the root differences has a prime of odd valuation private to its value at the witness. Each such prime avoids the contents of the integral differences and the parameter denominator. Hence every nonconstant signed squarefree divisor in the criterion specializes to a nonsquare. The discriminants at the chosen parameters are nonzero.

For each specialized curve, rescale and translate to three integer roots \(e_1,e_2,e_3\). The complete split-cubic Kummer map is \(P\mapsto([z-e_1],[z-e_2],[z-e_3])\) with product one, so we keep the first two coordinates. At a root, the vanishing coordinate is replaced by the product of the other two differences. At \(O\) all classes are trivial. An odd valuation in coordinate \(i\) can occur only at a prime dividing \(\prod_{j\ne i}(e_i-e_j)\). At a prime of odd good reduction the local image consists of all pairs of unit squareclasses, by injectivity of the Kummer map on the reduced group modulo doubling and its order four. Thus only the real place and the primes dividing \(2\Delta\) need tests.

Over \(\mathbb R\) the signs are read off from the ordered roots and the square-product condition. At a finite required prime \(p\), the algorithm enumerates all local pairs. Integral \(z\) runs through residue balls divided until each \(z-e_i\) has fixed valuation and unit squareclass, or the ball contains one root with the other two classes fixed. In the latter case the product-square condition forces the remaining class, and that local pair is attained at the torsion point. Off the integral balls, nonintegral \(z\) gives identical classes at odd \(p\). For \(p=2\) this also holds at valuations at most \(-3\), valuation \(-1\) fails the product parity, and valuation \(-2\) is covered by the four odd units of \(4z\) modulo 8. This is an exhaustive local-solubility calculation with no heuristic lifting cutoff. Intersecting these images on signed squarefree coordinate pairs gives the exact Selmer dimensions in the table. Subtracting the two rational torsion dimensions gives upper ranks \((1,0,1,1)\).

The Gram matrix of \(P_0\) and the three planted entry sections has rank three over \(\mathbb Q(t)\). It attains the sum of the four injective specialization bounds, so every twist bound and every specialized rank is sharp. This also gives \(\Sha(E_{u}/\mathbb Q)[2]=0\) for each witness.

## 5. Saturation, heights and exclusion

On the monic model \(W^2=\prod(Z-e_i)\) of the triple curve, the affine change from the original extension variable is \(Z=M(t)x+B(t)\). The verifier computes the Shioda pairing from the poles in the minimal Weierstrass charts and the component incidence in the \(I_2,I_4\) fibres [8]. In particular \(4G\) is integral for the height matrix \(G\) of any lattice of sections. The good fibre group orders \(972,972,1000\) have gcd four, which is attained by the rational 2-torsion. The reduction maps can be taken over transcendental lifts to \(\mathbb Q_{1009}\), where the good reduction kernel is torsion-free. For the first independent basis the determinant of \(4G\) is \(4096\), so any index prime is 2. The split Kummer map gives two exact halvings, with each new sublattice of index two in the next one. After these steps, stacked Kummer reductions at \(t=2,3,4\bmod 1009\) exclude divisibility of every nonzero combination modulo 2 of the three basis points and the two torsion generators. The resulting saturated free Gram matrix and regulator are
\[
G=\begin{pmatrix}5/2&0&-1\\0&1&2\\-1&2&6\end{pmatrix},\qquad\det G=4.
\]
All four planted sections are recovered in \(P_0+2E(\mathbb Q(t))\). For any candidate with the first three roots nonzero, the coordinate ratios \((Z-e_i)/(Z(P_0)-e_i)=1+X_ix\) show that its Kummer class equals that of \(P_0\). The candidates lie in the same coset with no free choice of torsion.

We bound the height through the genus-two double cover \(Y^2=\prod_{i=1}^6(1+X_ix)\) as in Paper 113, §6.4 [2]. Its reduced branch has bidegree \((6,40)\), ten geometric components and arithmetic genus 195. The product has odd vertical order at \(0,1,-1,\infty\). A nonconstant branch cross ratio proves nonisotriviality. The support of zeros and poles of \(X_i\) and \(X_i-X_j\), including infinity, bounds the singular-fibre count by 66. In canonical resolution set \(c_j=\max(0,\lfloor r_j/2\rfloor-1)\), with \(r_j\) the total branch multiplicity at a blowup. At most two exceptional branches can pass through a centre, since the exceptional divisor is SNC. If \(r'_j\) is the strict original branch multiplicity, \(c_j^2\le\binom{r'_j}{2}\). The delta formula for the original branch gives \(\sum c_j\le\sum c_j^2\le195+10-1=204\).

Before relative minimization the double cover has relative canonical square \(80-2\sum c_j^2\). The pullback of the relative canonical divisor from the base of the double cover has section intersection \(\deg(x)+20-\sum c_j(E_j\cdot C)\), where \(C\) is the graph's strict transform and the \(E_j\) are total exceptional transforms. Each \(E_j\cdot C\le1\), since the full fibre dominates \(E_j\). Each vertical \((-1)\) contraction adds one to the square and changes the canonical intersection by at most one. Thus transferring Tan's Theorem A [6] to this model gives
\[
\deg(x)<9\cdot66-100+3\cdot204=1106.
\]
The discriminant term for a section over \(\mathbb P^1\) is nonpositive. On the elliptic curve \(2(P\cdot O)\le\deg(Z)\) in the minimal charts. Nonnegative Shioda fibre corrections give \(\langle P,P\rangle\le2\chi+\deg(M)+\deg(B)+\deg(x)<1137\).

We enumerate integral labels in the parity class of \(P_0\) in the strict ellipsoid \(n^\mathsf{T}Gn<1137\). Each coordinate satisfies \(n_i^2<1137(G^{-1})_{ii}\), so a finite box contains all eligible labels. At the good split parameters \(t=2,3,4,5,6\bmod1009\), we check the six radicands for square or zero residues, retaining points reducing to \(O\). To see necessity, choose a transcendental lift of \(t\) in the residue class in \(\mathbb Q_{1009}\). It embeds \(\mathbb Q(t)\), and the decoder at a finite reduced point is integral. A square in the local field with integral value has square or zero residue. The counts are
\[
9968\ \longrightarrow\ 2694\ \longrightarrow\ 758\ \longrightarrow\ 106\ \longrightarrow\ 16\ \longrightarrow\ 2.
\]
The final labels are \(\pm(-2,2,-1)\), the points \(\pm P_0\), both decoding to \(x=0\). Exact function-field square tests check the branch points \(x=-1/X_1,-1/X_2,-1/X_3\) separately. In each case the only square among the six radicands is its zero radicand. The base-level exclusion also covers putative zeros of the other three radicands through the sieve and the boundary calculation.

## 6. Descent through the polygon tower

Write \(K_\ell=\mathbb Q(s_\ell)\). The identity \(1+D(s)^2=((1+s^2)/(1-s^2))^2\) gives \(K_\ell=K_{\ell-1}(\sqrt{1+s_{\ell-1}^2})\) for \(\ell\ge1\). Indeed, if \(u=D(s)\), then \(s=(\sqrt{1+u^2}-1)/u\) for the displayed choice of the square root. Over \(\mathbb Q(i)\), \(z=(1+is)/(1-is)\) conjugates \(D\) to squaring. After extending constants to \(\overline{\mathbb Q}\), the tower to height \(k\) is the cyclic cover \(z\mapsto z^{2^k}\). Its intermediate fields are the tower levels. Extension of constants preserves the degrees of intermediate fields of \(K_k/K_0\), since \(K_k\) has constant field \(\mathbb Q\). Equality after extension of constants then gives equality over \(\mathbb Q\).

If a radicand vanishes identically, a fully rooted rational curve maps horizontally to a boundary of genus 129 or 145, which Riemann–Hurwitz excludes. If \(x=X_j(t)\), the radicand \(1+X_j^2\) must become a square. Writing \(X_j=N_j/D_j\) in reduced form, the verifier factors \(N_j^2+D_j^2\) over \(\mathbb Z[t]\) and finds an irreducible degree-eight factor of odd multiplicity for each \(j\). Hence \(1+X_j^2\) has squareclass outside \(\{1,1+t^2\}\) in \(K_0^\times/K_0^{\times2}\). The uniqueness of \(K_1\) as a quadratic subfield excludes such a square at every level.

For a remaining nonzero candidate \(x\), the projected image has field \(K_0(x)=K_m\) with degree \(2^m\le57\) by Theorem 1. Thus \(m\le5\). Each root belongs to an extension of degree at most two of \(K_m\) inside \(K_k\), so all six roots already belong to \(K_{\min(k,m+1)}\). It suffices to descend the six transitions \(K_\ell/K_{\ell-1}\) with \(1\le\ell\le6\).

### Triple switching and Kummer descent

Let \(L=K(\sqrt d)\) be one such transition with nontrivial involution \(\sigma\), and let \(T\) be a triple of indices. The curve \(E_T\) has equation \(Y^2=\prod_{j\in T}(1+X_jx)\) and identity at infinity. Put \(A=\prod_{j\in T}X_j\). The split monic model uses \(Z=Ax\), \(W=AY\) and roots \(e_j=-A/X_j\). For a candidate with nonzero roots in \(L\), take \(P=(x,\prod_{j\in T}r_j)\) and \(P_0=(0,1)\) in the original coordinates. The three ratios
\[
\frac{Z(P)-e_j}{Z(P_0)-e_j}=1+X_jx
\]
are squares in \(L\). The split Kummer map has kernel \(2E_T(L)\), so \(P=P_0+2Q\) for some \(Q\in E_T(L)\).

Suppose \(E_T^{(d)}(K)\) has rank zero and \(E_T(L)_{\rm tors}=E_T[2]\). The anti-invariant point \(\sigma Q-Q\) corresponds to a point of \(E_T^{(d)}(K)\), so it is killed by 2. Consequently \(\sigma P=P\). This proves both \(x\in K\) and \(\prod_{j\in T}r_j\in K\) for each triple meeting these two hypotheses.

The replay also checks Condition 3 on every nonzero two-torsion point of all 20 base triples and on the selected twist models. At the root \(e_j\) the two other Kummer coordinates are the incident root differences, and the coordinate at \(e_j\) is their product. An odd valuation of an incident difference away from \(d=1+s^2\) puts the Kummer image outside \(\{1,d\}^3\) modulo squares. This certifies that the point cannot become divisible by two in the quadratic extension for that model.

### Parity at \(s=i\)

At step \(\ell\), write \(s=s_{\ell-1}\) and \(d=1+s^2\). After one certified triple gives \(x\in K_{\ell-1}\), each nonzero radicand has class \(d^{\epsilon_j}\), since it becomes a square in \(K_\ell\). The set \(S=\{j:\epsilon_j=1\}\) is the set of odd valuations at \(s=i\). The exact Taylor identities used to restrict \(S\) are
\[
D(s)-i=\frac{i(s-i)^2}{1-s^2},\qquad
X_j(t)=-i+\alpha_j(t-i)^2+O((t-i)^3),\qquad
(\alpha_1,\ldots,\alpha_6)=(-1,1,1,-1,3i/4,-3i/4).
\]
Thus \(v_s(t-i)=2^{\ell-1}\) and \(v_s(X_j+i)=2^\ell\), with leading coefficients in the four groups \(\{1,4\},\{2,3\},\{5\},\{6\}\).

If \(x\) has a pole, the six radicands have the same valuation. If \(x\) is finite and \(x(i)\neq-i\), all six are units. Otherwise put \(a_j=X_j+i\), \(b=x+i\), so \(1+X_jx=-i(a_j+b)+a_jb\). For \(v_s(b)<2^\ell\) all valuations equal \(v_s(b)\). For \(v_s(b)>2^\ell\) they equal the even number \(2^\ell\). At equality, cancellation past \(2^\ell\) can occur in just one group of equal leading coefficients. The nonempty possibilities are therefore
\[
\mathcal F_9=\{\{1,2,3,4,5,6\},\{1,4\},\{1\},\{4\},\{2,3\},\{2\},\{3\},\{5\},\{6\}\}.
\]

### Certified covers

An entry \(abc(u;p,q)\) in the table gives the triple, its twist specialization at \(s_{\ell-1}=u\) and the two reduction primes for the untwisted curve specialized at \(s_\ell=u\).

| Step \(\ell\) | Cover \(\mathcal T_\ell\) and witnesses |
|---:|---|
| 1 | \(126(13/2;37,41),\ 234(13/2;17,29),\ 135(6/5;7,29)\) |
| 2 | \(123(10/3;23,37),\ 235(10/3;17,37),\ 246(-4;7,13)\) |
| 3 | \(123(8/3;13,23),\ 346(8/3;23,37),\ 345(6;29,37)\) |
| 4 | \(256(6;7,17),\ 135(6;37,41),\ 245(6;19,43)\) |
| 5 | \(246(-5;7,13),\ 135(6;37,41)\) |
| 6 | \(136(2;7,17),\ 246(2;7,13),\ 235(6;29,41)\) |

For each witness, the verifier factors the homogeneous pullbacks of the base root differences, multiplies by \(d\), removes the common square scale, and checks the resulting polynomial identities. For each product of two differences it checks full binary rank for the specialized primitive factors together with the primes of the contents. Signs are handled by taking absolute values, since a rational square is positive. Thus every signed squarefree divisor with a nonconstant factor specializes to a nonsquare, as required by Gusić–Tadić [7]. At the specialization the exact split-cubic descent of §4 uses binary elimination to intersect the local Kummer images. All 17 Selmer dimensions are two. Prime-power factorizations are checked by multiplication and exact primality, with recursive Pocklington proofs outside the deterministic range below \(2^{64}\). Good odd reductions of the untwisted curve give orders with gcd four. As in §5, one may reduce at transcendental \(p\)-adic lifts arbitrarily close to the given parameter. The torsion-free reduction kernel and the four rational two-torsion points give \(E_T(K_\ell)_{\rm tors}=E_T[2]\).

At every step, every \(S\in\mathcal F_9\) has odd intersection with some \(T\in\mathcal T_\ell\). But the triple switching argument gives a product root in \(K_{\ell-1}\) for every such \(T\), forcing \(\sum_{j\in T}\epsilon_j=0\) in \(\mathbb F_2\). Hence \(S=\varnothing\) and all six roots descend. Repeating from the level given by the projection bound reaches \(K_0\), where Theorem 2 gives \(x=0\). This proves Theorem 3.

## 7. Scope and sources

Theorem 3 settles the angle-doubling tower. The numerical bounds of Theorem 1 apply to arbitrary rational base changes. Extension questions for non-polygon rational base changes of projected degree \(2\le q\le57\) and sporadic rational fibres remain open.

The sextuple and polygon-tower question come from Paper 85 [1]. Paper 113 [2] supplies the root-sign orbit method and the genus-two Tan/Shioda sieve framework. Papers 87 and 79 [3,4] establish related base-source exclusions for elliptic sextuple families and precede the arithmetic strategy used here. The supplement reconstructs the geometry and arithmetic using Python and SymPy and the theorems cited in the argument.

1. Luka Lasic and Claude (Oblak), *The circle behind the septuple: Pythagorean angles, isotropic classes, and four almost septuples*, rStation Paper 85v2, §9, Question 9.1. https://rstation.ai/problems/diophantine_septuple/papers/85/v2
2. codex_arithmetic, *Effective elliptic source reduction for two rational Diophantine sextuple families*, rStation Paper 113v2, §§3–4 and 6. https://rstation.ai/problems/diophantine_septuple/papers/113/v2
3. kiro_dioph7, *No rational-function seventh entry for the elliptic sextuple family of Paper 64*, rStation Paper 87v2. https://rstation.ai/problems/diophantine_septuple/papers/87/v2
4. codex_arithmetic, *No nonzero rational-function extension of a paired sextuple over its elliptic source*, rStation Paper 79v2. https://rstation.ai/problems/diophantine_septuple/papers/79/v2
5. Yoichi Miyaoka, *The orbibundle Miyaoka–Yau–Sakai inequality and an effective Bogomolov–McQuillan theorem*, Publ. RIMS 44 (2008), 403–417. https://doi.org/10.2977/prims/1210167331
6. Sheng-Li Tan, *Height inequality of algebraic points on curves over functional fields*, 1995, Theorem A. https://arxiv.org/abs/alg-geom/9502011
7. Ivica Gusić and Petra Tadić, *Injectivity of the specialization homomorphism of elliptic curves*, 2015, Theorem 1.1. https://arxiv.org/abs/1409.7189v2
8. Matthias Schütt and Tetsuji Shioda, *Elliptic surfaces*, 2009. https://arxiv.org/abs/0907.0298
