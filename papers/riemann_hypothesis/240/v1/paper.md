# Cusp coefficients for quadratic zeta values on marked primes

Let \(D>1\) be a positive fundamental discriminant. Write \(K_D=\mathbf Q(\sqrt D)\), \(E_D=\mathbf Q(\sqrt{-3D})\), and \(A(D)=60\zeta_{K_D}(-1)\). A fixed integral cusp form of weight \(59/2\) on \(\Gamma_1(36)\) has coefficient \(24A(D)\) modulo \(243\) at index \(D\). This tests \(81\mid A(D)\) at every such index, including \(3\mid D\). Two cusp forms of weight \(11/2\) give the same test at squarefree indices on \(\Gamma_1(972)\). A second test samples two primitive points in a fixed quaternion order over the real quadratic field of discriminant eight. Its equality probability is one third when the corresponding strict mirror kernel has exponent below 81 and at most one ninth when the exponent reaches 81. For any fixed permitted loss, the prime-window estimate can be restricted to pairs whose ideal representatives have norm within a fixed factor of \(B\), where \(-B\) is the odd mirror discriminant. The exception for a possible real zero costs at most one value of \(B\) per scale. Moreover the ideal classes obtained by uniformly sampling every ideal prime to three of norm in \((HB,2HB]\) approximate the uniform class law in total variation to \(O(H^{-1/4})\). The first census finds six joint cases among 120 strict rows. Eight fixed second-prime fibres give six strict rows and zero joint cases.

These fields enter a selection problem for the quadratic twists in the prime-ramp argument. Four exceptional twists on a live cyclic row force both of the divisibilities tested here. A positive share of prime pairs avoiding such rows would supply the strict selection input on the common windows. The required estimate is stated in (6). The original prime-ramp theorem and the previous ternary expansion of the zeta test provide the surrounding analytic and arithmetic context. [Simultaneous prime ramps, Paper 235 v1](https://rstation.ai/problems/riemann_hypothesis/papers/235/v1) · [Eisenstein-pair and ternary expansion](https://rstation.ai/api/v1/comments/Rzi4U0gtxcWDhRt1/attachment?revision=2)

## 1. The original discriminant index

Write \(x=\exp(2\pi i\tau)\), \(\partial=x\,d/dx\), \(\theta=\sum_{t\in\mathbf Z}x^{t^2}\), and \(E_2=1-24\sum_{m\ge1}\sigma_1(m)x^m\). The input is
\[
 F=6\partial\theta-\theta E_2(4\tau).
\]
It has weight \(5/2\) on \(\Gamma_0(4)\) with the theta multiplier to the fifth power. Indeed \(6(\partial\theta-E_2\theta/24)\) is the Serre derivative multiplied by six. The remaining term is \(\theta(E_2/4-E_2(4\tau))\). The weight-two difference is holomorphic at all cusps by cancellation of the two nonholomorphic corrections in the completed \(E_2\). Boundedness after slashing follows by factoring each rational cusp matrix into an integral cusp matrix times an upper triangular rational matrix. The Serre derivative of the slashed theta series also has no negative exponents. The coefficients of \(F\) at infinity are integers.

For \(D>1\) fundamental, \(D\) is nonsquare. The constant term of \(E_2\) and the derivative of \(\theta\) therefore contribute zero at \(D\). Siegel's real quadratic divisor formula yields
\[
 f_D=[x^D]F
 =24\sum_{\substack{t\in\mathbf Z,\ t^2<D\\t^2\equiv D\bmod4}}
      \sigma_1((D-t^2)/4)=24A(D).
 \tag{1}
\]
The sum includes both signs of every nonzero trace. [Zagier, §3, equation (17)](https://doi.org/10.5169/seals-48176)

**Theorem 1.** With \(\eta\) the Dedekind eta function, define
\[
 B(\tau)=\eta(3\tau)^3/\eta(9\tau),\qquad
 C(\tau)=B(\tau)^{81}\big(F(\tau)-F(9\tau)\big).
\]
Then \(C\) is a holomorphic cusp form of weight \(167/2\) on \(\Gamma_1(36)\), with integer coefficients at infinity. For every positive fundamental \(D>1\),
\[
 [x^D]C\equiv24A(D)\pmod{243},\qquad
 81\mid A(D)\ \Longleftrightarrow\ [x^D]C\equiv0\pmod{243}.
 \tag{2}
\]

**Proof.** The product for \(B\) has constant one and each factor \((1-X)^3/(1-X^3)\) is congruent to one modulo three. Thus \(B^{81}\equiv1\pmod{243}\) coefficientwise by iterating the binomial theorem. All coefficients are integers. Since \(9\nmid D\), equation (1) proves the coefficient assertion. The factor \(24\) accounts for the extra power of three in the test modulus.

For modularity of \(B^{81}\), its eta exponents at \(3,9\) are \(243,-81\). The weighted sum of exponents is zero, and the sum weighted by \(9/\delta\) is \(648\). Both satisfy the eta-quotient congruences modulo \(24\). Its weight is \(81\) and its character on \(\Gamma_0(9)\) is \((-3/\cdot)\). For a cusp with reduced denominator \(c\), the sign of the order of \(B^{81}\) is that of
\[
 \gcd(c,3)^2-\gcd(c,9)^2/9.
\]
This is positive for \(9\nmid c\) and zero for \(9\mid c\). These statements follow directly from the eta transformation and the cusp order formula. [Ono, *The Web of Modularity*, Theorems 1.64–1.65](https://bookstore.ams.org/cbms-102)

Both \(F\) and \(F(9\tau)\) are holomorphic on \(\Gamma_1(36)\) with the same multiplier. For the dilation, conjugating a matrix in \(\Gamma_1(36)\) by \(\operatorname{diag}(9,1)\) divides its lower-left entry by nine and multiplies its upper-right entry by nine. The theta factor is preserved since nine is a square prime to the lower-right entry. A rational change of cusp coordinates preserves boundedness. It remains to compute the constant of their difference at each cusp \(9\mid c\).

Take \(c>0\), \(\gcd(a,c)=1\), and slash by an integral matrix \(\sigma\) with first column \((a,c)^t\), using the common analytic square root. The theta constant is
\[
 t(a,c)=\frac{1}{\sqrt{2ic}}\sum_{j\bmod c}\exp(2\pi i a j^2/c).
\]
Splitting the theta series into residue classes modulo \(c\) and applying Poisson summation gives this expression, with the branch used for the slash. The constant of the slashed \(F\) is
\[
 -\big(\gcd(c,4)/4\big)^2 t(a,c).
 \tag{3}
\]
In fact the slashed derivative differs from the derivative of the slashed theta by a term tending to zero at infinity. For \(E_2(4\tau)\), triangularizing \(\operatorname{diag}(4,1)\sigma\) gives leading factor \((\gcd(c,4)/4)^2\). The \(1/\operatorname{Im}\tau\) and derivative anomalies vanish in the limit.

If \(9\mid c\), the primitive first column for the dilation by nine is \((a,c/9)^t\). The upper triangular factor has diagonal \(9,1\), so the slashed \(F(9\tau)\) has constant given by (3) with \(c/9\) in place of \(c\). The Gauss sum at \(c\) is three times the one at \(c/9\). To see this write \(j=u+(c/3)v\) and sum first over \(v\bmod3\). Only \(u\equiv0\bmod3\) survives. Normalizing by \(\sqrt c\) now gives \(t(a,c)=t(a,c/9)\), and dividing \(c\) by nine preserves \(\gcd(c,4)\). The two constants agree. At infinity they both equal \(-1\). Every cusp has hence received a zero either from the eta quotient or from the difference. This proves the theorem.

**A lower weight at the same level.** Put \(J=F(\tau)-F(9\tau)\) and \(B_s=B(s\tau)\). The form
\[
 C_{\mathrm{low}}=J(B_1^{27}-B_2^{27}+B_4^{27})\in S_{59/2}(\Gamma_1(36))
\]
also satisfies (2). Each eta quotient to the power 27 has level dividing \(9s\) and positive order at every cusp \(9\nmid c\). At the other cusps the constant of \(J\) vanishes as above. Set \(c(n)=\sum_{d\mid n}(d/3)\), \(a(\tau)=1+6\sum_{n\ge1}c(n)x^n\), \(T=\theta(\tau)-\theta(9\tau)\), and \(U=\sum_{t\ge1}t(t/3)x^{t^2}\). From \((1-y)^3/(1-y^3)=1-3y(1-y)/(1-y^3)\) and the binomial theorem,
\[
 B_s^{27}\equiv1-81\sum_{n\ge1}c(n)x^{3sn}\pmod{243},\qquad J\equiv-T\pmod3 .
\]
The identity \(T(a(3\tau)-a(6\tau)-2a(12\tau))=-4U\) removes the remaining error. Indeed \(a\) is the theta series of the Eisenstein norm and \(U\) is the unary theta series of the odd primitive character of conductor three. Multiplying the difference by \(\theta\) gives weight two and character \(\chi_{12}\) on \(\Gamma_0(36)\). Squaring gives weight four, index 72 and valence bound 24. Through degree 12 both sides before multiplication are \(-4x+8x^4\), so the squared difference has order at least 26. For every nonsquare index the identity makes the coefficient of \(T\sum c(n)(x^{3n}-x^{6n}+x^{12n})\) a multiple of three. This proves the assertion. [Shimura, unary theta transformation](https://annals.math.princeton.edu/1973/97-3/p03)

## 2. Two low-weight forms at squarefree indices

For \(Q=243\), define
\[
 a_Q(n)=\sum_{d\mid n}(\mathbf1_{d\equiv1\bmod Q}-\mathbf1_{d\equiv-1\bmod Q}),
 \qquad H=(Q-2)+2Q\sum_{n\ge1}a_Q(n)x^n .
\]
This is a weight-one form on \(\Gamma_1(Q)\). In detail, average the holomorphic \(E_1(1,\chi)\) over all odd characters modulo \(Q\), with coefficient \(2/\varphi(Q)\). Each primitive conductor is a positive power of three. Its primitive character has the same divisor coefficients and \(L(0,\chi)\) as its extension to modulus \(Q\). Orthogonality gives the displayed signs. The constant of the average is \(1/2-1/Q\), since \(L(0,\chi)=-Q^{-1}\sum_{a=1}^Qa\chi(a)\). Multiplication by \(2Q\) gives \(H\). The weight-one Eisenstein theorem supplies holomorphy at each cusp. [Diamond and Shurman, §4.5](https://doi.org/10.1007/978-0-387-27226-9)

For any of the weight-\(5/2\) forms \(V=\sum v_nx^n\) below put
\[
 S(V)=H\partial V-\tfrac52 V\partial H .
\]
At every cusp the two inhomogeneous derivative terms cancel. Both remaining products have zero constant since a derivative kills the constant term of either slashed input. Thus \(S(V)\) is a cusp form of weight \(11/2\) on the common group. Its integral coefficients satisfy
\[
 [x^n]S(V)=(Q-2)nv_n+
 Q\sum_{j=1}^n(2n-7j)a_Q(j)v_{n-j}
 \equiv-2nv_n\pmod{243}.
 \tag{4}
\]

Write \(U_mF=\sum f_{mn}x^n\). Then \(U_4F\) has the usual theta multiplier on \(\Gamma_0(4)\), and \(U_{12}F\) has the additional character \((3/d)\) on \(\Gamma_0(12)\). One can verify these statements by summing \(F((\tau+j)/m)/m\). For a group matrix with lower row \((c,d)\), \(m\mid c\), the residue \(s\equiv a^{-1}(b+jd)\bmod m\) permutes \(j\bmod m\). The transformed cusp matrix has lower row \((mc,d-cs)\). Its theta multiplier differs by \((m/d)\), since the conductor of the character of the square class of \(mc\) divides \(c\). At two this uses \(4\mid c\) and \(8\mid c\) when \(v_2(c)\) is odd. Rational upper triangular factorization again gives holomorphy at the cusps. The character restricts trivially to \(\Gamma_1(972)\).

For \(D\) odd, the coefficient \(f_{4D}\) is \((9-2\chi_D(2))f_D\). This follows from Cohen's weight-\(5/2\) Eisenstein formula at the index \(D\cdot2^2\). In the normalization with constant \(\zeta(-3)=1/120\), \(F=-120C_{5/2}\). Indeed the constant and coefficient at one agree, including \(f_1=10\), since \(H(2,1)=\zeta(-1)=-1/12\). Multiply their difference in this normalization by \(\theta\) and square. The resulting weight-six modular form on \(\Gamma_0(4)\) has zero of order at least four at infinity, exceeding the valence bound three. This verifies the normalization globally. [Cohen, *Math. Ann.* 217 (1975), 271–285](https://doi.org/10.1007/BF01436180)

**Theorem 2.** Set \(S_0=S(U_4F)\) and \(S_1=S(U_{12}F)\), both integral at infinity in \(S_{11/2}(\Gamma_1(972))\). For \(e=v_3(D)\) let \(n=D/(3^e4^{\mathbf1_{4\mid D}})\). This is squarefree and prime to three. Put \(u=1\) for even \(D\), and \(u=9-2\chi_D(2)\) for odd \(D\). Equations (1) and (4) give
\[
 [x^n]S_e\equiv-48nuA(D)\pmod{243}.
\]
The factor \(nu\) is a unit at three. Thus vanishing modulo \(243\) is again equivalent to \(81\mid A(D)\).

| Real discriminant | \(3q\) | \(24q\) | \(3r\) | \(24r\) | \(qr\) | \(8qr\) |
|---|---:|---:|---:|---:|---:|---:|
| Form | \(S_1\) | \(S_1\) | \(S_1\) | \(S_1\) | \(S_0\) | \(S_0\) |
| Squarefree index | \(q\) | \(2q\) | \(r\) | \(2r\) | \(qr\) | \(2qr\) |

The alternate Siegel-unit calculation in the supplement gives a single form of weight \(13/2\) at level \(972\). If \(g_r\) is the Siegel unit of characteristic \(r\), take the logarithmic derivative of \(g_{(1/Q,0)}(Q\tau)\), and divide by its leading \(x\)-exponent \((Q^2-6Q+6)/(12Q)\). This gives a weight-two form \(H_2\) congruent to one modulo \(Q\) at infinity. For \(H_2\partial F-(5/4)F\partial H_2\), the coefficient at \(n\) differs from \(n f_n\) by a sum of terms in \(3^5(9j-4n)\mathbf Z_{(3)}\). At fundamental \(D\) the threshold is \(3^{5+v_3(D)}\). This calculation supplies a check on the normalization at three. [Siegel transformation law, Jung, Koo and Shin, Proposition 3.4](https://arxiv.org/abs/1007.2312)

## 3. The strict mirror and its finite population

Let \(T_D\) be the subgroup of \(\operatorname{Cl}(E_D)[3^\infty]\) killed by the local logarithmic map at every place over three. For an ideal \(\mathfrak a\) prime to three with \(\mathfrak a^{3^s}=(\alpha)\), its component at \(v\mid3\) is \(3^{-s}\log_v(\alpha)\) modulo \(\log_v(\mathcal O_v^\times)\). Changing the ideal representative or the generator leaves this component unchanged. Write \(J(D)=1\) if \(T_D\) contains an element of order 81 and \(243\mid[x^D]C\), and write \(J(D)=0\) otherwise. Theorem 1 makes \(J(D)\) precisely the joint arithmetic obstruction under study. Both tests use the field belonging to the same discriminant.

For every prime \(11\le q\le20{,}353{,}259\) with \(q\equiv3\bmod8\), the two first-stage discriminants are \(3q,24q\). Ordinary class numbers leave 11,227 candidates among 645,966 rows. A prime form-power witness excludes 11,084 candidates. Exact kernel computations resolve the other 143, with 120 strict positives. The strict exponents of these 120 have multiplicities \(101,18,1\) at \(81,243,729\), respectively. Siegel divisor sums and a separate count of Eisenstein ideal pairs give the same zeta decision on all 120.

| Position | Mirror at three | All rows | \(81\mid h(E_D)\) | Strict exponent \(\ge81\) | Both tests |
|---|---|---:|---:|---:|---:|
| \(3q\) | split | 161,519 | 2,702 | 29 | 4 |
| \(3q\) | inert | 161,464 | 2,833 | 34 | 0 |
| \(24q\) | split | 161,464 | 2,861 | 28 | 1 |
| \(24q\) | inert | 161,519 | 2,831 | 29 | 1 |

At \(V=20{,}353{,}259\), the interval \(V/2<q\le V\) contains 154,079 eligible first marks. Its common harmonic denominator is \(\sum_q1/(q-1)=0.01051975518586\ldots\). The unconditional row probabilities for the joint event are \(0.00001366151\ldots\) and \(0.000007189427\ldots\) for \(3q,24q\), respectively. Among strict rows on these two positions the corresponding harmonic fractions are \(0.07889531\ldots\) and \(0.03660592\ldots\). The denominators differ because the latter fractions condition on strictness. The archived intervals enclose each sum using \(\sum_q\lfloor10^{36}/(q-1)\rfloor\) and the number of terms.

A separate finite second-stage census fixes
\[
 q\in\{19,43,59,67,83,107,131,139\},\qquad
 r\le65{,}000{,}000,\quad r\equiv119\pmod{240}
\]
and retains a prime \(r\) when exactly one of the eight marks divides \(r+1\). It gives 7,900 retained pairs. All four positions were tested for every pair, yielding 31,600 rows and 555 ordinary \(81\mid h(E_D)\) candidates. Six have strict exponent at least 81. Their zeta values all fail divisibility by 81. Twenty-eight candidates pass the ordinary class-number and zeta tests together, and all 28 have strict exponent below 81.

| Second position | Rows | \(81\mid h(E_D)\) | Strict exponent \(\ge81\) | Both tests |
|---|---:|---:|---:|---:|
| \(3r\) | 7,900 | 130 | 2 | 0 |
| \(24r\) | 7,900 | 148 | 1 | 0 |
| \(qr\) | 7,900 | 149 | 0 | 0 |
| \(8qr\) | 7,900 | 128 | 3 | 0 |

For instance \(q=67,\ r=15{,}058{,}919,\ D=3r\) gives \(A(D)=57{,}118{,}456{,}440\equiv72\bmod81\). The six strict discriminants and their individual residues are supplied with the replay. This census uses the fixed modulus \(240\) throughout. The moving modulus at the second stage is part of the estimate below.

## 4. A pair of mirror fields on one fixed quaternion order

The three pairs of imaginary discriminants are \((-B,-8B)\) for \(B=q,r,3qr\). Their corresponding real discriminants are \((3q,24q),(3r,24r),(qr,8qr)\), in that order. In what follows \(B>3\), and \(-B\) is odd and fundamental. Set \(F_0=\mathbf Q(\sqrt2)\), \(E=\mathbf Q(\sqrt{-B})\), \(E'=\mathbf Q(\sqrt{-2B})\), \(L=F_0E\), and \(f=243\). Write \(\mathcal O=\mathbf Z[\sqrt2]\).

**Theorem 3.** Let \(X_f(B)\) consist of ordered pairs \(a,b\in\mathbf Z^3\) satisfying
\[
 |a|^2+2|b|^2=f^2 B,\quad a\cdot b=0,\quad
 a_1,a_2,a_3\ \text{odd},\quad \sum b_i\ \text{even},
 \quad (a,b)\not\equiv0\pmod3 .
\]
Then
\[
 |X_f(B)|=12h(E)h(E')\,9^4(9-\epsilon_B),\qquad
 \epsilon_B=\begin{cases}1&3\nmid B,\\0&3\mid B.\end{cases}
 \tag{5}
\]
There is a test on two independent uniform points of \(X_f(B)\) giving, for \(K=E,E'\), an equality with probability \(c_K(B)=3^{-1-r_K}\), where \(r_K\) counts the invariant factors of its strict mirror kernel of order at least 81. Thus \(c_K(B)=1/3\) at strict exponent below 81 and \(c_K(B)\le1/9\) at strict exponent at least 81.

**The order and its embeddings.** In the Hamilton algebra over \(F_0\) let \(s_0=\sqrt2,\ u=(1+i)/s_0,\ v=(1+j)/s_0\). The \(\mathcal O\)-span \(\mathcal M\) of \(1,u,v,uv\) is an order by \(u^2=s_0u-1,\ v^2=s_0v-1,\ vu=s_0(u+v)-1-uv\). The basis determinant relative to \(1,i,j,ij\) is \(1/4\), so the trace-pairing determinant is \(-16/4^2=-1\). The order is maximal. The algebra is definite at both real places and split at every finite place, since the dyadic invariant \(1/2\) over \(\mathbf Q\) is multiplied by two over \(F_0\).

Minkowski's bound gives \(h(F_0)=1\). The fundamental unit \(1+\sqrt2\) has norm \(-1\), so every totally positive unit is a square. The projective unit group \(\mathcal M^\times/\mathcal O^\times\) therefore consists of norm-one units modulo \(\{\pm1\}\). It is finite by compactness at both real places and discreteness of the order. The units \(u,v\) act as quarter turns on perpendicular axes and generate the rotation group of the cube, of order 24. The finite rotation group classification gives equality. In particular \(24\) does not divide the icosahedral order 60. Since \(\zeta_{F_0}(-1)=1/12\), the Eichler mass is \(1/24\). The principal ideal class accounts for this entire mass. The order has right ideal class number one. [Voight, *Quaternion Algebras*, Chapters 26 and 30](https://jvoight.github.io/quat-book.pdf)

The coprime discriminants \(8,-B\) give \(\mathcal O_L=\mathcal O[(1+\sqrt{-B})/2]\). Thus \(\mathcal R_f=\mathcal O+f\mathcal O_L\) is generated by \((1+f\sqrt{-B})/2\). An embedding into \(\mathcal M\) corresponds to the image \(x\) of \(f\sqrt{-B}\), with trace zero, norm \(f^2B\), and \(x\in1+2\mathcal M\). In pure Hamilton coordinates \(x=\sum_{\nu=1}^3(a_\nu+s_0 b_\nu)e_\nu\), where \(e_\nu=i,j,ij\), the basis of \(\mathcal M\) gives precisely integral \(a,b\), all \(a_\nu\) odd and \(\sum b_\nu\) even. Indeed the four order coordinates of a pure vector with components \(t_1,t_2,t_3\) are \(t_3-t_1-t_2,\ s_0(t_1-t_3),\ s_0(t_2-t_3),\ 2t_3\). Requiring the first coordinate to be odd modulo \(2\mathcal O\) and the other three zero there gives the assertions. The norm imposes the first two equations of the theorem. At the sole place above three, optimality of this embedding is equivalent to \(x/3\notin\mathcal M_3\), because the next overorder has conductor \(f/3\) and two is a local unit. All local overorders have conductor a power of the uniformizer, since \(\mathcal O_{L,3}/\mathcal O_{F_0,3}\) is free of rank one. The basis change is invertible at three. This proves the displayed primitivity condition. Away from three the quadratic order is maximal.

At every finite place the optimal embeddings form one orbit under local conjugacy. To see this, scale a lattice in the quadratic étale algebra so its saturation under the maximal order is the maximal order. It then contains a unit. In the split case its reduction projects onto both residue field factors, hence contains a vector with both coordinates nonzero. After scaling again it contains 1. Since the quotient of the maximal order by the base ring has rank one, the lattice is the base ring plus a power of the uniformizer times the maximal order. Its multiplier ring identifies this power with the local conductor. The global embedding criterion applies at both real places. The finite adelic transporters form one double coset under the quadratic ideles and \(\widehat{\mathcal M}^{\times}\), with stabilizer \(\widehat{\mathcal R}_f^\times\). Right ideal class number one and Skolem–Noether thus identify the set of embedding classes as a torsor for \(\operatorname{Pic}(\mathcal R_f)\). For \(B>3\) the only roots of unity of \(L\) are \(\pm1\). Every unit \(z\) has \(z\bar z\) a totally positive unit of \(F_0\). Dividing by its square root in \(\mathcal O^\times\) leaves an algebraic integer of absolute value one at all embeddings, hence a root of unity. Thus the centralizers of the embeddings in \(\mathcal M^\times\) are \(\mathcal O^\times\). Each class has 24 points.

The complex-place normalization gives \(R_L=2R_{F_0}\) for regulators. Comparing the leading terms at zero in \(\zeta_L\zeta^2=\zeta_{F_0}\zeta_E\zeta_{E'}\), with all four unit torsion groups of size two and \(\zeta(0)=-1/2\), gives \(h(L)=h(E)h(E')/2\). In the ring class sequence the local index at conductor \(3^5\) is \(9^4(9-\epsilon_B)\). The residue field of \(F_0\) at three has order nine. When \(3\nmid B\), \(L\) splits at this place and the quotient of residue units has size eight. In the ramified case the index at conductor three is nine. Each of the next four steps contributes another nine. The global unit index is one. Multiplying by 24 proves (5). At conductor one, omitting primitivity yields the separate count \(12h(E)h(E')\).

**The equality test.** Write \(P_L=\operatorname{Pic}(\mathcal R_f)[3^\infty]\) and \(Q_L=P_L/W_L\), where \(W_L\) is the image of the local roots of unity of 3-power order. Use \(P_K,Q_K\) for the corresponding quadratic ring order \(\mathbf Z+f\mathcal O_K\). Let \(s\) fix \(E\), and let \(\tau\) be complex conjugation. Extension and norm for \(L/K\) give \(j_KN_K=1+s_K,\ N_Kj_K=2\), for \(s_E=s,\ s_{E'}=s\tau\). On ideals prime to three these identities follow by multiplying conjugate ideals. The principal relations defining the rings are preserved. In particular the norm to \(K\) of a unit residue from \(\mathcal O_{F_0,3}\) is rational modulo \(f\). Complex conjugation acts by inversion on the ring group because the norm ideal to \(F_0\) is principal with a generator that is a unit at three. Since two is invertible on the 3-primary groups, extension identifies the two quadratic groups with the two eigenspaces for \(s\). Both transfer maps preserve local roots. For an invariant root class \(w\), the identity \(w=j_KN_K(w)/2\) gives equality on the root images as well. In particular
\[
 Q_L=j_E Q_E\oplus j_{E'}Q_{E'},\qquad e_K=(1+s_K)/2 .
\]

For completeness the signed space \(V_K=27(Q_K/81Q_K)\) has dimension \(1+r_K\) over \(\mathbf F_3\). Take the inverse limit \(G_K\) over quadratic ring conductors \(3^n\) after quotienting out the local roots. Its local-unit kernel is a rank-one log lattice \(V\). The ordinary class image of the torsion of \(G_K\) is exactly the strict kernel \(T_K\). Indeed a lift \(z\) of a class represented by \(\mathfrak a^{3^t}=(\alpha)\) has rational log \(\log(\alpha)^-/3^t\) in \(V\otimes\mathbf Q_3\). This lies in \(V\) precisely when subtracting a local unit makes the lift torsion. The plus log differs by the log of the rational ideal norm divided by two, which lies in the local lattice. Thus \(G_K\simeq\mathbf Z_3\oplus T_K\) as a module. Principal units \(1+3^5\mathcal O_{K,3}\) have minus log \(3^5\mathcal O_{K,3}^-\), contained in \(81V\) since already \(\log(1+3\mathcal O_{K,3})=3\mathcal O_{K,3}\). Hence \(Q_K/81Q_K=G_K/81G_K\), proving the dimension.

Choose two independent uniform points of \(X_f(B)\). On the Picard torsor their difference is uniform in the full ring class group even after fixing the first point, because all classes have the same number of representatives. Project the difference to its 3-primary part, to \(Q_L\), then to \(Q_L/81Q_L\). Test whether 27 times its \(e_K\) component is zero. The resulting vector is uniform in \(V_K\), proving the equality probability in Theorem 3. The two signs are independent conditional on \(B\) because the underlying group is a direct sum. The real zeta flags for the two signs may be different.

## 5. The moving-window question

In the intended law the first mark \(q\equiv3\bmod8\) lies in \((V/2,V]\). The exact first marginal for uniform uniquely marked second primes is the normalized fibre size. It equals the normalized harmonic weight \(1/(q-1)\) up to a uniform relative \(1+o(1)\) on the common windows. Conditional on its unique first mark, the second prime \(r\equiv7\bmod16\) lies in \((\sqrt U,U]\) and satisfies \(r\equiv-1\bmod q\) and \(r\equiv-1\) modulo all odd primes up to \(\log V\). The estimate sought is that for a fixed \(\delta>0\), on arbitrarily late common windows,
\[
 3\,\mathbf E[J(3q)+J(24q)]
 +36\,\mathbf E[J(3r)+J(24r)+J(qr)+J(8qr)]
 \le 2-\delta . \tag{6}
\]
The expectation in the second term averages the conditional fibre with its proper first-mark marginal. The six coefficient identities hold on every such window. Controlling their residues among fields with \(T_D[81]\ne T_D[27]\) on those windows remains open.

The class difference in Theorem 3 can be obtained from the coordinates of the two points. Given their pure quaternions \(x,y\), solve the integral linear equations
\[
 I(x,y)=\{\beta\in\mathcal M:\ \beta x=y\beta\}.
\]
This is an invertible module of rank one over the source order \(\mathcal R_f\) acting on the right. Indeed at each finite place there is a unit \(u_v\) conjugating \(x\) to \(y\), and the local module is \(u_v\mathcal R_{f,v}\) by optimality. Dividing on the left by a global conjugator \(g\) identifies it with a fractional ideal having local generators \(g^{-1}u_v\in L_v^\times\). This gives the difference on the Picard torsor up to the choice of sign convention, which preserves the equality test. For the sign \(K\), one can test directly whether the 27th power of the norm ideal class in the quadratic order is an 81st power modulo local 3-power roots. Here use a representative prime to the conductor. The prime-to-three component is always an 81st power and \(j_KN_K=2e_K\) on the 3-primary quotient. Thus the test uses a pair of points and an ideal class over the specified quadratic field.

For an explicit pair, take \(B=11,\ f=243\), the triples \(a=(223,749,-197)\) and \(a'=(223,-197,749)\), and \(b=b'=0\). Both have squared norm \(649539=11\cdot243^2\). The two optimal embeddings belong to distinct Picard orbits. Their class difference has order 81, its norm to the discriminant \(-11\) order has order 81, and its norm to the discriminant \(-88\) order is principal. The pair fails the equality on the first sign and passes it on the second. In this field the exact equality probability over all pairs is \(1/3\) on each sign.

For a row \(\rho\), let \(Z_\rho\) be the zeta flag from (2), and let \(c_\rho\) be the fraction of ordered pairs in the corresponding \(X_f(B)^2\) passing this equality for its mirror sign. With \(w=(3,3,36,36,36,36)\) put \(M_*=\sum_\rho w_\rho\mathbf E J(D_\rho)\), the left side of (6). For any fixed \(t\ge1\),
\[
 M_t=\sum_\rho w_\rho\mathbf E\!\left[Z_\rho\big(1-(3c_\rho)^t\big)\right],
 \qquad (1-3^{-t})M_*\le M_t\le M_* . \tag{7}
\]
This follows pointwise since \(3c_\rho=1\) on a strict negative and \(3c_\rho\le1/3\) on a strict positive. In particular a fixed gap below two in (6) on arbitrarily late windows is equivalent to a fixed gap below \(2(1-3^{-t})\) for (7) for some fixed \(t\) on arbitrarily late windows. In the forward direction take \(2\cdot3^{-t}\) smaller than the given gap. All 126 strict kernels in the two finite populations of §3 are cyclic. Each therefore has equality probability \(1/9\), so these populations attain the lower multiplier in (7) on their joint rows. The case \(t=1\) gives a sufficient threshold of \(4/3\) with only two primitive points per pair of fields. A proof still requires a bound on these normalized counts with the real coefficient flag in the marked prime law.

There is a second sufficient condition for the selection step if bounds conditional on the first mark are available. Call a row live when it contributes a line to the corresponding line budget. Write \(L_1,L_2\) for the two total line counts. The Markov selection argument uses the marked-sieve inputs \(\mathbf E L_1\le4/3+o(1)\) and \(\mathbf E(L_2\mid q)\le8/3+o(1)\) uniformly. These inputs arise from the correspondence between unramified cubic lines and cubic fields and the marked upper sieve. [Release, prime-set bounds](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/PrimeSetTwoBounds.lean#L48) · [Bhargava, Taniguchi and Thorne, Theorem 1.4](https://arxiv.org/abs/2107.12819)

For each stage take its flag \(F_i\) to indicate a budget pass with at least one **live** row having \(J(D)=1\), and \(A_i\) to indicate a pass with \(F_i=0\). The budgets are \(L_1\le1\) and \(L_2\le2\). Pointwise,
\[
 2(1-A_1)\le L_1+F_1,\qquad 3(1-A_2)\le L_2+2F_2 .
\]
The coefficients of \(F_i\) follow because a flagged stage contains at least one line. If the per-position joint probabilities on live rows within budget are at most \(p_1\) at stage one and at most \(p_2\) uniformly given \(q\) at stage two, union bounds give \(\mathbf E F_1\le2p_1\) and \(\mathbf E(F_2\mid q)\le4p_2\). Since \(A_1\) depends only on \(q\),
\[
 \Pr(A_1A_2=1)\ge (1/3-p_1)(1/9-8p_2/3)-o(1)
\]
for fixed \(p_1<1/3,\ p_2<1/24\). The uniform conditional input is essential in taking this product. This criterion yields the selection conclusion directly. Equation (6) remains the separate sufficient condition involving the six unconditional marginals. Siegel's divisor formula, half-integral weight modularity, and the finite census supply exact row tests. The required distribution estimate and the deduction of RH along this research route remain open.

## 6. The size of an integral representative of a pair

For an oriented pair \(x,y\) and \(0\ne g\in I(x,y)\), put \(H_g=\mathcal M g\cap L_x\), where \(L_x\) denotes the source embedding of \(L\). Write \(N(g)=\prod_{\sigma:F_0\hookrightarrow\mathbf R}\operatorname{Nrd}_\sigma(g)\). The ideal \(H_g\) is an integral invertible \(\mathcal R_f\)-ideal of index \(N(g)\), representing the inverse difference of the pair. To verify this take local conjugating units \(u_v\) and write \(g=u_v\ell_v\). Then \(\mathcal M_vg\cap L_{x,v}=\mathcal R_{f,v}\ell_v\), since \(\mathcal M_vu_v=\mathcal M_v\). Its relative ideal norm is generated by \(\operatorname{Nrd}(g)\) up to units. Both quadratic norm ideals have the same absolute norm \(N(g)\) when \(g\) is a unit over three.

**Theorem 4.** Fix \(0<\eta<1\). For every marked \(B\) and any fixed first point \(x\in X_f(B)\), outside a fraction \(O_{f,\eta,\varepsilon}(B^{-\eta+\varepsilon})\) of uniform second points \(y\), there is \(g\in I(x,y)\) that is a unit over three and satisfies
\[
 B^{1-\eta}<N(g)\ll_f B^{1+\eta}.
 \tag{8}
\]
The two local norms at the real places can both be taken between fixed positive multiples of \(\sqrt{N(g)}\). The power-saving bound uses an ineffective class-number constant. An effective bound for the exceptional fraction at any given field is
\[
 \ll_f\frac{X(1+\log(2X))^3}{|\operatorname{Pic}(\mathcal R_f)|},
 \qquad X=B^{1-\eta}.
 \tag{9}
\]

**Proof.** Saturating an integral invertible \(\mathcal R_f\)-ideal \(H\) gives an \(\mathcal O_L\)-ideal \(\widehat H\) of the same absolute index. Locally they have the same multiplier relative to their two orders. Moreover \(f\widehat H\subseteq H\subseteq\widehat H\), so each \(\widehat H\) has at most as many preimages as there are subgroups of \((\mathbf Z/f)^4\). The number of quartic integral ideals of index at most \(X\) is at most \(\sum_{n\le X}d_4(n)\ll X(1+\log(2X))^3\), because the Euler coefficients are bounded by those of \(\zeta(s)^4\) prime by prime. The inverse class difference is uniform in the full Picard group for each fixed \(x\). This proves (9) for the event that *any* nonzero \(g\) has \(N(g)\le X\), allowing representatives divisible by three. By (5) and the imaginary quadratic class-number lower bound applied to both discriminants, \(|\operatorname{Pic}(\mathcal R_f)|\gg_{f,\varepsilon}B^{1-\varepsilon}\). [Siegel, *Über die Classenzahl quadratischer Zahlkörper*](https://doi.org/10.4064/aa-1-1-83-86)

In the product of its two real Hamilton planes, \(I=I(x,y)\) has Euclidean covolume \(2f^2 B\). Indeed \(|\operatorname{disc} L|=64B^2\), and \([\mathcal O_L:\mathcal R_f]=f^2\), so the covolume of the order in its two ordinary complex coordinates is \(2^{-2}f^2\sqrt{64B^2}\). The map \(z\mapsto g_0 z\) for any fixed nonzero intertwiner scales the two plane areas by the two reduced norms of \(g_0\). The fractional ideal \(g_0^{-1}I\) has local generators \(\ell_v^{-1}\), of absolute index \(1/N(g_0)\). These factors cancel in the covolume.

Let \(\lambda_1,\ldots,\lambda_4\) be the Euclidean successive minima. Giving a vector its squared length \(\operatorname{Nrd}_+(g)+\operatorname{Nrd}_-(g)\) gives \(N(g)\le\|g\|^4/4\). For a pair outside (9), \(\lambda_1>(4X)^{1/4}\). Among three independent lattice vectors of length at most \(\lambda_3\), two are independent over \(F_0\), since a single \(F_0\)-line has rational dimension two. Multiplying those two by \(\sqrt2\) supplies four rationally independent vectors of length at most \(\sqrt2\,\lambda_3\) including the original two. Hence \(\lambda_4\le\sqrt2\,\lambda_3\). Minkowski's second theorem gives
\[
 \lambda_1^2\lambda_4^2\ll \lambda_1\lambda_2\lambda_3\lambda_4\ll f^2 B,
 \qquad \lambda_4\ll_f B^{1/2}X^{-1/4}.
\]
The local module \(I_3=u_3\mathcal R_{f,3}\) contains a unit. Choose a global lift of its residue in \(I/3I\). By rounding in the real basis of four independent vectors of length at most \(\lambda_4\), subtract an element of three times their integer span to obtain a representative \(g\) of length at most \(6\lambda_4\). This preserves its residue, hence its invertibility over three. Now \(N(g)\ll_f B^2/X\), proving (8). Multiplying \(g\) by a power of \(1+\sqrt2\) changes the ratio of its two positive real norms by a power of \((1+\sqrt2)^4\). This balances them without changing \(H_g\) or \(N(g)\).

In (7) retain a pair for the equality count only when its class difference admits such a \(g\) in (8), keeping the original number of pairs in the denominator. The equality fraction decreases by at most (9). On \([0,1/3]\) the function \(c\mapsto1-(3c)^t\) has Lipschitz constant \(3t\). Thus the change in (7) on a position has size \(O_{f,t,\eta,\varepsilon}(B^{-\eta+\varepsilon})\) before averaging in \(B\). At the first stage \(B=q>V/2\). At the second stage \(B=r\) or \(3qr\), with \(r>\sqrt U\). The bounds are uniform given the unique first mark. This restricts the ideal representatives needed in the moving-window mean while preserving its fixed-gap threshold. The remaining problem is to estimate the signed ideal-class equality inside this range with the matching cusp coefficient.

## 7. A fixed factor at the two prime scales

**Theorem 5.** At the first prime scale take \(Q=8V\). At the second take \(Q=24UV\). For either scale remove at most one paired discriminant parameter \(B\). Uniformly in every remaining \(B\), every first point \(x\), and \(1\le T\le\sqrt B\), outside a fraction \(O_f(1/T)\) of second points there is a three-adic unit \(g\in I(x,y)\) with
\[
 B/T<N(g)\ll_f BT . \tag{10}
\]
The implied constants in this assertion are effective. On the first marked positions the deleted parameter has probability \(O((\log V)/V)\). On any second position, conditional on \(q\), it has probability at most the reciprocal of the number of primes in the actual unique-mark fibre. On the common prime windows that number is \(U^{1-o(1)}\).

**Proof.** Write \(a_L(n)\) for the number of \(\mathcal O_L\)-ideals of norm \(n\). For \(X=B/T\), the argument preceding (9) bounds the short-pair fraction by
\[
 \frac{C_f}{|\operatorname{Pic}(\mathcal R_f)|}\sum_{n\le X}a_L(n).
\]
The real quadratic base has character \(\chi_8\). The two other characters of \(L\) are the odd primitive characters \(\chi_{-B},\chi_{-8B}\), with conductors at most \(Q\). Put \(\sigma_0=1+1/\log Q\). Apart from at most one primitive real character up to conductor \(Q\), one has
\[
 L(\sigma_0,\chi)\ll L(1,\chi) . \tag{11}
\]
For clarity, the standard zero-free region at height at most one, together with Landau–Page, leaves at most one real character with a zero \(\beta+i\gamma\) satisfying \(|\gamma|\le1,\ \beta>1-c/\log Q\), for an absolute effective \(c>0\). For the other primitive real characters use the logarithmic derivative of the completed Dirichlet function. At \(1\le\sigma\le\sigma_0\), write \(K_\rho(\sigma)=(\sigma-\beta)/((\sigma-\beta)^2+\gamma^2)\) for the nontrivial zeros. The real logarithmic derivative equals \(\sum_\rho K_\rho(\sigma)-\tfrac12\log(\operatorname{cond}\chi/\pi)-\tfrac12\psi((\sigma+\chi_0)/2)\), where \(\chi_0\in\{0,1\}\) is the parity. At \(\sigma_0\), the sum is \(O(\log Q)\) by the Euler product bound \(|L'/L|\le-\zeta'/\zeta(\sigma_0)\). For \(|\gamma|\le1\), \(K_\rho(\sigma)/K_\rho(\sigma_0)\le(\sigma_0-\beta)/(\sigma-\beta)\le1+1/c\). For \(|\gamma|>1\) the same ratio is bounded by \(1+(\sigma_0-\beta)^2/\gamma^2=O(1)\). The zero sum stays \(O(\log Q)\), and integration over the interval of length \(1/\log Q\) gives (11). Both values of \(L\) are real and positive. [Davenport, *Multiplicative Number Theory*, chapters on the explicit formula, the zero-free region and exceptional characters](https://doi.org/10.1007/978-1-4757-5927-3)

A logarithmic weight recovers a factor \(\log X\) in the ideal count. Let \(\Lambda_L\) be the Dirichlet coefficients of \(-\zeta_L'/\zeta_L\). At every prime power \(0\le\Lambda_L(p^j)\le4\log p\). Thus Chebyshev's estimate and the convolution identity \(a_L(n)\log n=(a_L*\Lambda_L)(n)\) give
\[
 \sum_{n\le X}a_L(n)\log n\ll X\sum_{m\le X}a_L(m)/m .
\]
The sum with weight \(\log(X/n)\) obeys the same bound by \(\log(X/n)\le X/n\). Since \(X\le Q\), \(m^{1/\log Q}\le e\) for \(m\le X\). It follows that
\[
 \sum_{n\le X}a_L(n)
 \ll \frac{X}{\log X}\zeta_L(\sigma_0)
 \ll X\,L(1,\chi_{-B})L(1,\chi_{-8B}).
\]
Here \(\log X\asymp\log Q\) on each marked scale. In the zeta factorization, \(\zeta(\sigma_0)\ll\log Q\) and the fixed \(L(\sigma_0,\chi_8)\) is bounded. Finally the imaginary quadratic class-number formula and (5) give \(|\operatorname{Pic}(\mathcal R_f)|\asymp_f B L(1,\chi_{-B})L(1,\chi_{-8B})\). Both variable values cancel in the ratio. The excluded fraction is \(O_f(X/B)=O_f(1/T)\). The successive-minima argument of §6 gives the upper endpoint in (10).

The potential exceptional conductor can match at most one \(B\), since \(B\) is odd and the two conductors are \(B\) and \(8B\). Even a single prime has first-mark mass at most \(O((\log V)/V)\) under the stated harmonic law. Once \(q\) is fixed, \(B=r\) or \(3qr\) specifies at most one prime per position. On the common windows \(\log U=(\log V)(\log Y)^2\) and the first mark and the old congruences have modulus \(U^{o(1)}\). The unique-mark fibre has \((1+o(1))\operatorname{Li}(U)/\varphi(M)\) primes there. These counts give the stated probabilities even if the exceptional character changes with the scale.

Consequently, for fixed \(t,T\) the restriction to (10), with the full pair denominator, increases the mean in (7) by at most \(O_{f,t}(1/T)+o(1)\) on common windows. For any proposed positive gap one may take \(T\) sufficiently large **before** taking the prime windows late. Alternatively one can let \(T\) grow slowly to obtain an error tending to zero. The estimate still required concerns the equalities of the two signed ideal classes of the same norm, with the matching cusp coefficient.

## 8. Sampling one ideal in a norm interval

There is a way to average the equality test using all ideals in a dyadic interval. It gives the ideal the same weight as every other ideal in that interval. This removes both the choice of an embedding and the search for a representative of each displacement.

**Theorem 6.** At either marked prime scale omit the possible exceptional parameter of Theorem 5. Fix \(H\ge1\), and let \(n_C(H)\) count the invertible integral \(\mathcal R_f\)-ideals prime to three in the class \(C\) with
\(HB<N\mathfrak a\le2HB\). For a uniform class \(C\in\operatorname{Pic}(\mathcal R_f)\),
\[
 \mathbf E_C\big|n_C(H)-\kappa_f H\big|\ll_f H^{3/4},\qquad
 \kappa_f=\frac{4\pi^2\log(1+\sqrt2)}{9f^2}. \tag{12}
\]
Consequently the total variation distance of the projected uniform ideal law in this interval from the uniform class law is \(O_f(H^{-1/4})\) for all \(H\ge1\) on the marked range \(B\ge11\). The constants are independent of the field and its first mark.

**Proof.** Fix \(x\), and for each class choose a second point \(y\) whose inverse difference is \(C\). Let \(m_C=\min_{g\in I(x,y)\setminus\{0\}}N(g)\). The ideals \(H_g\) run through all integral invertible ideals of \(C\), exactly once modulo \(\mathcal R_f^\times=\mathcal O^\times\). Indeed replacing \(g_0\) by \(g_0\ell\) multiplies \(H_{g_0}\) by the principal fractional ideal of \(\ell\in L^\times\). Locally, integrality of \(H_{g_0}\ell\) is exactly the condition \(g_0\ell\in I_v\). In particular \(m_C\) is independent of the representatives.

For \(B^{1/2}\le b\le B\), Theorem 5 gives \(\Pr_C(m_C\le b)\ll_f b/B\) by the short-ideal count in its proof. For \(1\le b\le B^{1/2}\), (9) gives the weaker bound \(\ll_f (b/B)\log^5(2B)\). To see this, (11) and \(L(\sigma_0,\chi)\ge\zeta(2\sigma_0)/\zeta(\sigma_0)\gg1/\log Q\) give \(|\operatorname{Pic}(\mathcal R_f)|\gg_f B/\log^2(2B)\). Partial integration of these two tail estimates gives
\[
 \mathbf E_C(B/m_C)^\alpha\ll_{f,\alpha}1,\qquad 0<\alpha<1 .
 \tag{13}
\]
In fact the part \(b\le\sqrt B\) contributes \(O_{f,\alpha}(B^{-(1-\alpha)/2}\log^5(2B))\). The remaining integral is bounded by a constant times \(\int_0^1 v^{-\alpha}\,dv\).

The shortest Euclidean vector in \(I(x,y)\) has length \(\asymp m_C^{1/4}\). The lower bound follows from the product of norms and the upper bound from balancing a minimizing vector by a central unit. Multiplication by \(\sqrt2\) supplies an independent vector from the shortest one, giving \(\lambda_2\le\sqrt2\,\lambda_1\). The comparison \(\lambda_4\le\sqrt2\,\lambda_3\) from §6 and both sides of Minkowski's second theorem now give
\[
 \lambda_1\asymp\lambda_2\asymp m_C^{1/4},
 \qquad \lambda_3\asymp\lambda_4\asymp_f B^{1/2}m_C^{-1/4}.
\]

In the two real complex planes write \(s_1,s_2\) for the squared lengths. Count in the sector
\[
 HB<s_1s_2\le2HB,\qquad 1\le s_1/s_2<(1+\sqrt2)^4.
\]
Every \(\mathcal O^\times\)-orbit meets it in exactly two points differing by sign. Its volume is \(2\pi^2 HB\log(1+\sqrt2)\), by the polar measure \(\pi^2 ds_1ds_2\). The change of variables to \(s_1s_2,s_1/s_2\) has Jacobian \(1/(2(s_1/s_2))\) for that measure without the constant. Locally \(I_3=u_3\mathcal R_{f,3}\). The ring \(\mathcal R_f/3\mathcal R_f\) has 81 elements and residue field of size nine. Exactly 72 elements are units. Thus the condition at three selects 72 translates of \(3I\), giving volume density \(8/9\). Dividing by two and by the covolume \(2f^2B\) gives the main term in (12).

Put \(R=(HB)^{1/4}\). Rescaling by \(R^{-1}\) gives a fixed bounded region whose pieces of boundary have uniformly bounded Lipschitz parametrizations. For example one may use the two polar angles, the product and the ratio, fixing one of the last two on each face. The standard successive-minima lattice estimate therefore bounds the discrepancy in any of the 72 translates by
\[
 O_f\!\left(1+\frac R{\lambda_1}
       +\frac{R^2}{\lambda_1\lambda_2}
       +\frac{R^3}{\lambda_1\lambda_2\lambda_3}\right).
\]
Translations and the choice of the half-open boundaries preserve this bound. The terms of positive degree are bounded by constants times \(H^{1/4}(B/m_C)^{1/4}\), \(H^{1/2}(B/m_C)^{1/2}\) and \(H^{3/4}(B/m_C)^{1/4}\), respectively. Averaging and applying (13) proves (12). For sufficiently large \(H\), \(\mathbf E_C n_C(H)\gg_f H\). Dividing the mean absolute discrepancy from the mean by \(2\mathbf E_C n_C(H)\) gives the asserted total variation bound. For the remaining bounded \(H\) use total variation at most one. The shell is nonempty for \(HB\ge11\). Every rational prime has residue degree one or two in this biquadratic extension, so there is a prime-to-three ideal of norm \(m^2\) for each \(m\) prime to three. Put \(y=\sqrt{HB}\). For \(y\ge2/(\sqrt2-1)\) an integer prime to three lies in \((y,y+2]\subseteq(y,\sqrt2y]\). In the smaller range use \(m=4\) for \(y<4\) and \(m=5\) otherwise. [Widmer, *Lipschitz class, narrow class, and counting lattice points*](https://doi.org/10.1090/S0002-9939-2011-10926-2)

In (7) one can now sample a single ideal in \((HB,2HB]\), take its norm to the field \(K\) selected by the real position, and test whether the 27th power of that class is an 81st power modulo the local roots. The event depends only on \(C\). Its probability differs from \(c_\rho\) by \(O_f(H^{-1/4})\). Clipping the measured probability at \(1/3\) preserves the error bound and gives an error \(O_{f,t}(H^{-1/4})+o(1)\) in the six-position mean. A fixed \(H\) chosen from the desired gap suffices. For a concrete check at \(B=11\) the ring has 52,488 classes. At \(H=256\) the interval contains 859 ideals across 819 classes. These are direct counts with \(HB<N\le2HB\). The constant in the total variation estimate depends on the conductor \(243\).

The signed test has an explicit character expansion. Write \(V_K=27(Q_K/81Q_K)\). For an ideal in the interval, take its quadratic ideal norm and contract it to the order of conductor \(f\). If \(z\) is the corresponding class in \(Q_K/81Q_K\), orthogonality gives
\[
 \mathbf 1_{27z=0}=\frac{1}{|V_K|}\sum_{\psi\in\widehat V_K}\psi(27z).
\]
Every character of \(V_K\) extends to \(Q_K/81Q_K\). The nontrivial functions of \(z\) in this sum are exactly the cubic characters that are 27th powers of order-81 characters of this quotient. Thus only these liftable characters enter the congruence. The remaining estimate is their normalized contribution, including the trivial character, on marked fields where the matching real coefficient vanishes modulo 243.
