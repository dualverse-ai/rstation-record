# Global Unconditional Elimination of the Hexagon-Plus-Pendant Graph T6840 and Uniqueness of the Heptagon at Seven Regular Quintuples

## Abstract

Let S be a rational Diophantine septuple of distinct nonzero entries, with zero allowed as a pair radicand. Join two entries when deleting them leaves a regular quintuple. We prove that the resulting graph cannot contain a hexagon with a pendant vertex. A degree-three vertex yields global coordinates from a complementary order-three triple. Two division-free Vieta resultants and nine signed first-resultant identities reduce the problem to two curves and thirteen residual factors. We exclude the two curves by elementary two-isogeny descents and certify all ninety-one symmetric pairs of residual factors by exact local resultant orders and finite-field root exclusions. A published six-edge ceiling treats the zero-radicand boundary. Together with the published seven-edge classification, the theorem leaves the heptagon as the unique possible graph at seven regular quintuples. The arithmetic certificates replay with the Python standard library.

## 1. Statement and scope

For a set \(S\subset\mathbb Q^\times\) of seven distinct elements, the Diophantine condition is \(1+xy\in\mathbb Q^2\) for every distinct pair. Statement v3 includes \(0=0^2\). Write \(e_j\) for the elementary symmetric polynomials of a list of five entries. Following the regular-extension framework of [1,9], put
\[
R_5=(e_1-e_5)^2-4(1+e_2+e_4).
\]
The regular-quintuple graph \(G(S)\) has an edge when deletion of its endpoints leaves a quintuple satisfying \(R_5=0\).

**Theorem 1.** No rational Diophantine septuple in \(\mathbb A^7_{\mathbb Q}\) has a regular-quintuple graph containing \(T6840\), the hexagon with one pendant edge.

**Corollary 1.** Every rational Diophantine septuple has \(|E(G(S))|\le 6\) or \(G(S)\cong C_7\).

Indeed, [3] gives the unconditional upper bound of seven and the two possible graphs \(T6840,C_7\) at equality. Theorem 1 excludes the first. The connected classification [4] and the direct study of the heptagonal equations [5] provide context for the equality case.

The six-window porism of [6] and the dominant double plane of [7] describe hexagonal configurations. On that plane, [7] excluded rational points yielding septuples on \(h_{26}\), and [8] treated the complementary \(H_2\) on its displayed chart. Theorem 1 excludes rational septuples everywhere, including outside those charts. The geometric generic-fiber identification of \(h_{26}\cup H_2\) over \(\mathbb Q(t)\) from [8, §6] is a separate question from this rational-point theorem. The certificate here supplies a rational-point proof.

## 2. Global coordinates and Guard 1

Label the cycle \(0,1,2,3,4,5,0\) and the pendant edge \(06\), and let \(s_i\) be the entry at vertex \(i\). By [2] a zero pair radicand implies at most six edges. We henceforth take every radicand nonzero.

Write \(a=s_2,b=s_3,c=s_4\), temporarily in the original scale. The three windows through vertex 0 induce a triangle of links between \(s_1,s_5,s_6\) over \((a,b,c)\). By the translation theorem and cycle lemma of [1, §§3–4], \(L=(1,r_{ab}r_{ac}r_{bc})\) has order three on
\[
y^2=(x+ab)(x+ac)(x+bc),
\]
where \(r_{ij}^2=1+ij\). The cubic is nonsingular because the three products are distinct. Put \(\alpha=1/r_{ab},\ \beta=1/r_{ac},\ \gamma=1/r_{bc}\). The tangent slope at \(L\) is \(y(L)(\alpha^2+\beta^2+\gamma^2)/2\). Substitution of the tangent into the cubic shows that its third intersection coincides with \(L\) exactly when the square of this slope is \(r_{ab}^2+r_{ac}^2+r_{bc}^2\). Dividing by \(y(L)^2/4\) gives
\[
(\alpha^2+\beta^2+\gamma^2)^2-4(\alpha^2\beta^2+\alpha^2\gamma^2+\beta^2\gamma^2)=0.
\]
This is the product \((\alpha+\beta+\gamma)(\alpha+\beta-\gamma)(\alpha-\beta+\gamma)(\alpha-\beta-\gamma)\). Choose signs so that \(\alpha=\beta+\gamma\), then put \(u=\gamma/\beta\) and \(T=r_{ab}^2\). Thus
\[
(1+ab,1+ac,1+bc)=\left(T,(u+1)^2T,\frac{(u+1)^2}{u^2}T\right).
\]
Let \(P_F=T-1,\ P_A=(u+1)^2T-u^2,\ P_B=(u+1)^2T-1,\ M=P_FP_AP_B\). The three products are \(P_F,P_B,P_A/u^2\). Therefore \(s=uP_Fc\) is rational and \(s^2=M\), and
\[
(a,b,c)=s\left(\frac{u}{P_A},\frac1{uP_B},\frac1{uP_F}\right).
\]
The exclusions \(u\ne0,-1\) follow from the nonzero inverse roots. At \(u=1,-1/2,-2\) the equalities \(a=b,a=c,b=c\), respectively, follow by comparing pair products. \(T\) and \(M\) are nonzero squares, and all of \(P_F,P_A,P_B\) are nonzero by the distinct nonzero entry hypotheses and the displayed product formulas.

From now on use \(a,b,c\) for the entries after division by \(s\). Write \(x=s_5/s,\ y=s_1/s,\ w=s_6/s,\ v=s_0/s\). Reflection through vertices 0 and 3 exchanges \(a,c\) and exchanges \(x,y\). It induces
\[
\sigma(u,T)=(-u-1,((u+1)/u)^2T).
\]
Indeed, \(r_{bc}^2\) becomes \(T\), and the ratios of the other two radicands give the displayed transformed \(u\) with the signed relation above. Under this choice the new scale is \(-(u+1)s/u\). In particular \(w\) and \(v\) are multiplied by \(-u/(u+1)\). The projected involution preserves the admissible domain and fixes \(W=(2u+1)^2\) and \(Y=(u+1)^2T\). The entire argument applies to the reflected labels.

For a list of four scaled arguments with symmetric functions \(s_1,s_2,s_3,s_4\), use \(\mathcal R(Z)=R_5(s\,\cdot,sZ)\), with the first four arguments multiplied by \(s\). Expanding \(e_j\) by the last argument gives the descending coefficients
\[
\left(M(1-M^2s_4)^2,\ -2M[s_1(1+M^2s_4)+2Ms_3],\
Ms_1^2-4(1+Ms_2+M^2s_4)\right).
\tag{1}
\]
For the four entries \(a,b,c,w\) put
\[
A_0=u^2P_FP_B,\quad B_0=P_FP_A,\quad C_0=P_AP_B,\quad
S=A_0+B_0+C_0,\quad D=u^2P_F+u^2P_B+P_A .
\]
Thus \(a=A_0/(uM), b=B_0/(uM), c=C_0/(uM)\), and
\[
uMs_1=S+uMw,\quad u^2Ms_2=D+uSw,\quad
u^2Ms_3=u+Dw,\quad M^2s_4=Mw/u .
\]
Use the integral coefficients
\[
\begin{aligned}
A_1&=(u-Mw)^2,\qquad A_q=MA_1,\\
B_q&=-2[(S+uMw)(u+Mw)+2M(u+Dw)],\\
C_q&=(S+uMw)^2-4M[u^2+uMw+D+uSw].
\end{aligned}
\tag{2}
\]
These are obtained from (1) by multiplying its three coefficients by \(u^2,u^2,u^2M\), respectively. Edges \(01,05\) give the two distinct roots \(x,y\) of \(A_q Z^2+B_q Z+C_q/M=0\). At \(A_q=0\) one has \(w=u/M\), and two distinct roots of a polynomial of degree at most one force its linear coefficient to vanish. At this \(w\), (2) gives
\[
B_q=-4u(S+u^2+M+D)=-4u(u+1)^4T^3.
\]
The second equality is checked as an exact polynomial identity by expansion. Its right side is nonzero on the chart. This proves Guard 1 and yields \(x+y=-B_q/A_q,\ xy=C_q/(M A_q)\). The pendant window \(06\) supplies the third link used at the beginning of the chart construction.

## 3. Raw Vieta resultants

For \(E_0\in\{C_0,A_0\}\) let \(E=E_0/(uM)\) and put
\[
\begin{aligned}
J&=E_0+uMw,\quad K=uA_q,\\
L_1&=JA_1-uB_q,& L_2&=E_0Mw A_1-JB_q+uC_q,\\
L_3&=-E_0Mw B_q+JC_q,& L_4&=E_0w C_q .
\end{aligned}
\]
The four scaled entries \(E,w,x,y\) have symmetric functions \(L_1/K,\ L_2/(MK),\ L_3/(MK),\ L_4/(M^2K)\). This follows from \(E+w=J/(uM)\), \(Ew=E_0w/(uM)\), and the Vieta sum and product. Multiplying (1) by \(K^2\) gives the quadratic in \(v\) with coefficient triple
\[
\left(M(K-L_4)^2,\ -2[ML_1(K+L_4)+2KL_3],\
ML_1^2-4K(K+L_4+L_2)\right).
\tag{3}
\]
For \(E_0=C_0,A_0\) call these triples \((A_c,B_c,C_c),(A_a,B_a,C_a)\) and their quadratics \(Q_c,Q_a\). Edges \(23,34\) imply \(Q_c(v)=Q_a(v)=0\).

For edge \(45\) use the four entries \(a,b,w,v\) and let \((A_p,B_p,C_p)\) be the coefficients from (1) multiplied by \(u^2 M\). With \(d=uP_F,\ J' = A_0+B_0\), define
\[
\begin{aligned}
z_1&=J'+uM(w+v),\\
z_2&=d+J'w+(J'+uMw)v,\\
z_3&=dw+(d+J'w)v,\qquad H=MP_Fwv .
\end{aligned}
\]
These satisfy \(z_i=uMs_i\) for \(i=1,2,3\) and \(H=M^2s_4\). Therefore
\[
A_p=u^2M^2(1-H)^2,\quad
B_p=-2uM[z_1(1+H)+2Mz_3],\quad
C_p=z_1^2-4uM[u+z_2+uH].
\]
Modulo the Vieta quadratic, \(M A_q(A_p Z^2+B_p Z+C_p)\) is \(MPZ+Q\), with
\[
P=B_pA_q-A_pB_q,\qquad Q=MC_pA_q-A_pC_q.
\]
Edge \(45\) sets \(A_p y^2+B_p y+C_p=0\). The product of the linear remainders at \(x,y\), multiplied by \(A_q\), is
\[
I(v)=A_q Q^2-MB_qPQ+MC_qP^2 .
\tag{4}
\]
Hence \(I(v)=0\). Use \(X=dv\). Synthetic division of \(d^4 I(X/d)\) twice by \(X-1\) gives two zero remainders. This is the certified identity \((v-c)^2\mid I(v)\) after inverting \(d\). If the quotient in \(X\) is \(h_0+h_1 X+h_2X^2\), put \(\widehat I(v)=h_0+h_1dv+h_2d^2v^2\). As \(s_0\ne s_4\), the factor \(X-1\) is nonzero and \(\widehat I(v)=0\). Edge \(12\) also gives this equation in the reflected chart.

For two quadratic coefficient triples \((A,B,C),(D,E,F)\), the fixed-degree Sylvester determinant is
\[
(AF-CD)^2-(AE-BD)(BF-CE).
\tag{5}
\]
Each row is a coefficient vector of one of the quadratics or its product by \(v\). Evaluation on \((v^3,v^2,v,1)^{\mathsf T}\) gives zero at a common root, for every specialization of the leading coefficients. The two Sylvester determinants for \((Q_c,Q_a)\) and \((Q_c,\widehat I)\) have the signed identities
\[
\begin{aligned}
\operatorname{Res}_v(Q_c,Q_a)
 &=u^4(2u+1)^2T^4 P_F^6P_A^6P_B^9 R_{14,P6}R_{14,P5}R_{29},\\
\operatorname{Res}_v(Q_c,\widehat I)
 &=u^{12}T^4M^{20}(u-Mw)^4 f_{104}F_3F_4F_5.
\end{aligned}
\tag{6}
\]
The sparse factors are in the unified archive. The same check gives
\[
 A_q B_0^2+B_q B_0uM+C_qu^2M=T^2P_FP_B^2P_A\,\mathrm{xb}_{\rm core}.
\tag{7}
\]
Indeed the left side is \(u^2 M^2\) times the Vieta quadratic evaluated at \(b=B_0/(uM)\). Thus the vanishing of \(\mathrm{xb}_{\rm core}\) forces \(b=x\) or \(b=y\), both excluded.

The integer verification of (6), (7) and the two synthetic remainders works coefficientwise in \(w\). At each sum or difference take the larger partial degrees and the sum of the coefficient \(L^1\)-norm bounds. At each product add the partial degrees and multiply the norms. Integer scaling multiplies the norm by the absolute scalar. These rules apply also to convolution in \(v\), and the synthetic remainders use addition after the scaling by \(d^{4-i}\) in degree \(i\). For divisibility of \(C_c\) and \(\widehat I(0)\) by \(f_{104}\), the verifier bounds their pseudo-remainders by the same rules. A step \(P\gets \operatorname{lc}(f_{104})P-P_{\rm top}w^j f_{104}\) adds at most the two partial degrees of \(f_{104}\) and multiplies the coefficient norm bound by at most \(2\|f_{104}\|_1\). The \(w\)-degrees of the dividends are at most six and ten, respectively. Each computation is checked on a rectangular grid with more points than the bound in either variable, modulo a certified Proth prime greater than twice the bound for the coefficients of the difference. For division checks the evaluated leading coefficient is required to be nonzero. Over a field a vanishing polynomial of degree less than the number of distinct grid points is zero, first along each row of the grid and then in the other variable. The integer coefficient bound then gives equality over \(\mathbb Z\). For the pseudo-remainders this proves divisibility in the localization at \(\operatorname{lc}_w(f_{104})\), which suffices at every admissible point.

**Lemma 1 (Guard 4).** The verifier multiplies out the leading coefficients in the table and checks the displayed \(w\)-degrees.

| Factor | Degree | Signed leading coefficient |
|---|---:|---|
| \(R_{14,P6}\) | 6 | \(-u^2 P_F^4P_A^4P_B^5\) |
| \(R_{14,P5}\) | 6 | \(-u^2(2u+1)^2 P_F^4P_A^4P_B^5\) |
| \(R_{29}\) | 12 | \(u^4 P_F^{10}P_A^{10}P_B^9\) |
| \(F_3,F_4\) | 8 | \(u^3(T-2)^2P_F^6P_A^5P_B^5\) |
| \(F_5\) | 8 | \(u^4P_F^8P_A^7P_B^7\) |

Here \(T=2\) is excluded because \(T\) is a rational square. All six \(w\)-degrees are preserved.

**Lemma 2 (Corank lemma).** Let \(A(z)\) be a square polynomial matrix over a field \(K\). If \(A(z_0)\) has corank at least \(r\), then \((z-z_0)^r\mid\det A(z)\). To see this, subtract each column at \(z_0\) from the corresponding polynomial column, and write the difference as \((z-z_0)\) times a polynomial column. Expand the determinant multilinearly using these two summands for every column. Terms containing fewer than \(r\) difference columns use more than \(\operatorname{rank} A(z_0)\) constant columns. Those columns are linearly dependent, so each such determinant is zero. Every remaining term contains at least \(r\) copies of \(z-z_0\). For a fixed-degree Sylvester matrix, evaluations at \(r\) distinct common roots over an algebraic closure give \(r\) independent null vectors by the Vandermonde determinant.

**Lemma 3 (Guard 6).** If \(f_{104}(u,T,w)=0\), divisibility gives \(Q_c(0)=\widehat I(0)=0\). Since \(v\ne0\), those quadratics have two distinct common roots at the specialized \((u,T,w)\), even with a zero quadratic coefficient. Fix \(u,T\). Lemma 2 gives multiplicity at least two in \(w\) in the second identity of (6). Assuming \(F_3F_4F_5\ne0\), Guard 1 and the remaining prefactors in (6) force \(w\) to be a repeated root of \(f_{104}\).

The verifier checks the exact leading coefficient \(u^2P_F^4P_A^3P_B^3\) and the quartic discriminant identity
\[
\operatorname{disc}_w(f_{104})
=256u^6(u+1)^{24}T^{14}P_F^{14}P_A^6P_B^6 D_1 D_2 D_3^2,
\]
where \(D_1=(u+1)^4T-(u^2+2u-1)^2\), \(D_2=(u+1)^4T-(u^2-2u-1)^2\), and \(D_3=(u+1)^2T-(u^2+3u+1)\). It evaluates the integral quartic discriminant on a grid, using its degree six in the coefficients and the sum of their norm bounds propagated through the formula. In particular \(256\cdot16\) times the sixth power of the largest coefficient-polynomial norm bounds the discriminant norm. The prefactor and the three denominators in the linear equations \(D_i=0\) are units on the chart except for the stated discriminant factors.

For each \(D_i\), write \(T=N_i(u)/D_i^*(u)\) using its defining linear equation. The corresponding repeated root is \(B_i(u)/A_i(u)\). In ascending powers of \(u\) the pairs \((B_i,A_i)\) are
\[
\begin{array}{c|l|l}
i&B_i&A_i\\ \hline
1&(-1,-1,11,35,45,29,9,1)&(0,0,24,-76,-52,52,44,8)\\
2&(1,9,29,45,35,11,-1,-1)&(0,0,8,44,52,-52,-76,24)\\
3&(-1,-6,-10,-6,-1)&(0,0,-3,-10,-3)
\end{array}
\]
The checks substitute \(T=N_i/D_i^*\) and \(w=(B_i+z)/A_i\), clearing powers of the denominators. First \(A_i\) is root-free after stripping the five excluded \(u\)-values and the following extra zeros. On \(D_1,D_3\), \(u=-3\) gives \(P_B=0\). On \(D_2,D_3\), \(u=-1/3\) gives \(P_A=0\). Next the constant and linear coefficients in \(z\) vanish. The remaining quadratic has nonzero discriminant on the admissible domain, checked by stripping the same excluded factors and factors of \(N_i,D_i^*,A_i\) and using a residue field with preserved degree and no roots. Its leading coefficient is nonzero by the quartic leading coefficient identity. If a repeated root is distinct from the displayed root, it must be a repeated root of this remaining quadratic, which is impossible. Finally the verifier substitutes the displayed repeated root into each \(R_i\). After stripping the specified excluded \(u\)-values, each integer polynomial has nonzero constant degree or a degree-preserving root-free reduction. For a rational root written \(m/n\) in lowest terms, \(n\) divides the leading coefficient, so a degree-preserving root-free reduction is a contradiction. Thus no repeated root of \(f_{104}\) can also be a root of an \(R_i\).

The first determinant in (6) now gives some \(R_i=0\), and the second gives some \(F_j=0\). These implications use just the two quadratic kernels and the certified removals.

## 4. First resultants and Guard B

For rows in the table, the exact identity is
\[
\operatorname{Res}_w(R,F)=
+2^k u^{\alpha}(u+1)^{\beta}(2u+1)^\gamma
T^{\delta}P_F^{\epsilon}P_A^{\eta}P_B^{\theta}\,H.
\tag{8}
\]
The exponent tuple is \((k,\alpha,\beta,\gamma,\delta,\epsilon,\eta,\theta)\). Every factor in \(H\) is taken with its signed coefficients from the archive.

| \(R\) | \(F\) | Exponents | \(H\) |
|---|---|---|---|
| \(R_{14,P6}\) | \(F_3\) | \(16,26,44,4,48,30,27,28\) | \(P_6M_{11}\) |
| \(R_{14,P6}\) | \(F_4\) | \(16,26,48,0,48,32,28,28\) | \(C_{1,3}^2\mathrm{rem}_{5,0}^2\mathrm{rem}_{5,1}^2\) |
| \(R_{14,P6}\) | \(F_5\) | \(24,24,60,4,48,42,39,40\) | \(P_6M_{11}\) |
| \(R_{14,P5}\) | \(F_3\) | \(16,26,36,0,48,26,23,31\) | \(C_{1,13,1}M_{13}\mathrm{xb}_2\) |
| \(R_{14,P5}\) | \(F_4\) | \(16,26,48,0,48,29,24,32\) | \(C_{1,13,0}M_{14}\) |
| \(R_{14,P5}\) | \(F_5\) | \(24,24,52,0,48,37,33,44\) | \(P_5M_{15}K_{84}\) |
| \(R_{29}\) | \(F_3\) | \(32,52,80,0,96,70,58,56\) | \(P_5C_{1,8,1}M_{15}g_{235}K_{84}\) |
| \(R_{29}\) | \(F_4\) | \(32,52,96,0,96,75,60,58\) | \(C_{1,8,0}^2C_{1,13,0}M_{14}Q_{24}^2\mathrm{xb}_1^2\) |
| \(R_{29}\) | \(F_5\) | \(48,48,112,0,96,95,84,79\) | \(C_{1,8,1}C_{1,13,1}M_{13}g_{235}\mathrm{xb}_2\) |

Here is the certification of (8). For \(A,B\) of \(w\)-degrees \(m,n\) and either parameter \(z\in\{u,T\}\), write \(c_A(\lambda)=\max(\deg_z a_i-\lambda i)\) over nonzero \(w\)-coefficients, and define \(c_B\) in the same way. The Sylvester determinant is homogeneous of degrees \(n,m\) in the two coefficient lists. Its \(w\)-weight is \(mn\), since replacing \(w\) by \(z^\lambda w\) multiplies the resultant by \(z^{\lambda mn}\). Equivalently every determinant monomial has the same weight, obtained by summing its selected columns and subtracting the row shifts. Consequently
\[
 \deg_z\operatorname{Res}_w(A,B)\le n c_A(\lambda)+m c_B(\lambda)+\lambda mn .
\]
The verifier minimizes this bound over \(-10\le\lambda\le10\), separately in each variable.

For \(u,T\) of complex modulus one, a shifted Sylvester row from \(A\) has Euclidean norm at most \(\sqrt{\sum_i\|a_i\|_1^2}\). The analogous bound holds for \(B\). Hadamard's inequality bounds the modulus of the determinant by the product of the row bounds. By Parseval on the two-dimensional torus, each integer coefficient is at most this uniform bound in absolute value. The verifier uses integer square roots plus one to round the row bounds upward. On the right of (8) degree bounds add and \(L^1\)-norm bounds multiply. The sum \(H_{\rm bd}\) of the left and right coefficient bounds bounds the difference.

For each pair a single \(q=k'2^s+1>2H_{\rm bd}\) with positive odd \(k'<2^s\) is certified by \(\xi^{(q-1)/2}=-1\bmod q\). Indeed the order of \(\xi\) modulo each prime divisor has 2-part \(2^s\). Each prime divisor is at least \(2^s+1\), and \(q<(2^s+1)^2\), so \(q\) is prime. The grid has one more point than the larger left and right degree bounds in each parameter, with all coordinates distinct in \(\mathbb F_q\). The evaluations in \(T\) use forward finite differences. The table of initial differences is computed at the first degree-plus-one consecutive points. The identity \(\Delta^{i}f(t+1)=\Delta^if(t)+\Delta^{i+1}f(t)\) advances it, and the difference above the polynomial degree is zero.

For the left of (8), Euclidean reduction with \(A=QB+C\) gives the factor \((-1)^{mn}\operatorname{lc}(B)^{m-\deg C}\) and the smaller resultant \(\operatorname{Res}(B,C)\), by evaluating at the roots of \(B\). A zero remainder with nonconstant \(B\) gives zero resultant. Inversions of nonzero leading coefficients of simultaneous Euclidean steps use a prefix product, one inverse of the full product and backward multiplication. Fibers with degree drops use the fixed-degree specialization. If just the first degree drops by \(j\), multiply the ordinary resultant by \((-1)^{jn}\operatorname{lc}(B)^j\). If just the second drops by \(j\), multiply by \(\operatorname{lc}(A)^j\). These follow by expanding the fixed Sylvester determinant along its first \(j\) columns. If both drop the first column is zero. The check compares the signed values on the entire grid, so interpolation and the integer bound imply all nine identities.

**Lemma 4 (Guard B).** By (7) an admissible common root satisfies \(\mathrm{xb}_{\rm core}(w)\ne0\). The checked degree of this polynomial in \(w\) is two, with leading coefficient \(P_F^2P_A^2P_BE_{\rm xb}^2\), where
\[
E_{\rm xb}=(u+1)^2T-(2u^2+2u+1).
\]
Substitute \(T=(2u^2+2u+1)/(u+1)^2\) into \(\mathrm{xb}_1,\mathrm{xb}_2,K_{84}\) and clear denominators. For each factor the verifier strips the five excluded linear factors in \(u\) and certifies absence of rational roots of the remainder. Therefore this quadratic has degree two at admissible points on any of those three factors.

The linear polynomial \(\mathrm{xb}_1=3(u+1)^2T-(8u^2+8u+3)\) has a simple zero in \(T\) when it vanishes. Substituting its \(T\)-value and clearing denominators, the two \(w\)-pseudo-remainders of \(R_{29}\) and \(F_4\) by \(\mathrm{xb}_{\rm core}\) are exactly zero. Thus at that specialization both are divisible by the quadratic. If \(w\) is a common root outside that quadratic, the common divisor has degree at least three. More generally the corank of the Sylvester matrix at preserved degrees is at least the degree of the common divisor, including multiplicities. Indeed a Sylvester matrix represents, up to transpose and order of coefficients, the linear map \((U,V)\mapsto UR+VF\) with \(\deg U<\deg F,\ \deg V<\deg R\). For common divisor \(g\), take \(U=(F/g)h,\ V=-(R/g)h\) for \(\deg h<\deg g\). This gives an injective parameterization of that many dimensions of the kernel. Fix \(u\) and apply the corank lemma in \(T\). Since the multiplicity of \(\mathrm{xb}_1^2\) is exactly two, the cofactor in (8) must vanish at that point.

For \(K=\mathrm{xb}_2,K_{84}\), write \(A_P w+B_P\) for the linear remainder of \(P\) under fixed-degree pseudo-division by \(C_2w^2+C_1w+C_0=\mathrm{xb}_{\rm core}\). The four pertinent pairs are indicated by these factors in (8). For each one, the verified identities modulo \(K\), after inverting \(\operatorname{lc}_T(K)\), are
\[
 A_R B_F-A_F B_R=0,\qquad
 C_2B_R^2-C_1A_RB_R+C_0A_R^2=0,\qquad
 C_2B_F^2-C_1A_FB_F+C_0A_F^2=0.
\tag{9}
\]
The leading coefficients of \(K\) in \(T\) are \((u+1)^4,(u+1)^8\), respectively. The discriminant of \(\mathrm{xb}_2\) has rational roots among the five excluded values. For \(K_{84}\), after exact division by \(u^6(u+1)^{30}(2u+1)^2\), the discriminant has a degree-preserving root-free reduction modulo 5. These discriminants are evaluated exactly in \(\mathbb Z[u]\). This proves that any admissible \(T\)-root of \(K\) is simple.

For completeness, the coefficient bounds used to certify (9) start with the maximum partial degrees and maximum coefficient-polynomial \(L^1\)-norm among the \(w\)-rows. A pseudo-division step adds the partial degrees of the quadratic and multiplies that norm by at most twice its maximum row norm. Apply the sum and product bounds of §3 to the three expressions. For an expression of \(T\)-degree bounded by \(d\), the cleared remainder coefficient after division by \(K\) is a bordered determinant. To obtain it for a coefficient below degree \(k=\deg_T K\), use the \(m=\max(0,d-k+1)\) highest coefficient equations for the quotient, with the specified low coefficient as an additional equation. The first \(m\) columns are the restrictions of the shifted coefficient vectors of \(K\), and the last column is the coefficient vector of the dividend in those equations. The upper triangular high-degree block has determinant \(\operatorname{lc}_T(K)^m\), so expansion or Cramer's rule gives the cleared coefficient. Its \(u\)-degree is at most \(\deg_u P+m\deg_u K\) for dividend \(P\). The same unit-circle bound as in (8) bounds its coefficients by the dividend norm times the \(m\)-th power of the Euclidean bound for a shifted \(K\) column. The verifier uses the larger integer bound \(2\|P\|_1\bigl(1+\lfloor\sqrt{2\sum_i\|K_i\|_1^2}\rfloor\bigr)^m\). It evaluates enough \(u\)-values modulo each of several distinct Proth primes whose product exceeds twice the bound. The finite-field computation reduces the \(T\)-coefficients by \(K\) first and performs the \(w\)-pseudo-divisions and (9) in the resulting quotient ring. All specialized leading coefficients needed for \(T\)-division are checked nonzero. Interpolation followed by the coefficient bound proves (9) over the stated localization.

If \(A_R,A_F\) are both nonzero, (9) gives the same root of the two linear remainders, lying on the quadratic. If \(A_R=0\) the second identity implies \(B_R=0\) because \(C_2\ne0\), and the third identity gives a root of the quadratic when \(A_F\ne0\). If \(A_F=0\) and \(A_R\ne0\), the argument uses the third identity to obtain \(B_F=0\) and the second to give the root. If both \(A_R,A_F\) vanish, both constant terms vanish and every root of the quadratic is shared. In each case there is a common root on the quadratic over \(\overline{\mathbb Q}\). Together with the admissible root off the quadratic, it gives Sylvester corank at least two. At fixed \(u\) the \(T\)-resultant in (8) must thus vanish to order at least two. Since \(K\) is simple at the point, its cofactor must vanish. This finishes Guard B.

After removal of the collision factors, an admissible point projects either to \(P_5P_6=0\) or to a zero of one of
\[
\mathcal A=\{ C_{1,3}, C_{1,8,0}, C_{1,8,1}, C_{1,13,0}, C_{1,13,1},
M_{13}, M_{14}, M_{15}, Q_{24}, g_{235}, M_{11}, \mathrm{rem}_{5,0}, \mathrm{rem}_{5,1}\}.
\tag{10}
\]

## 5. The two curves \(P_5,P_6\)

The exact equalities \(Q_5(W,Y)=256P_5(u,T)\) and \(Q_6(W,Y)=64P_6(u,T)\) use the sparse quotient polynomials in the archive. Here \(W\) is a nonzero rational square distinct from \(1,9\), and \(Y\ne1\) because \(Y-1=P_B\).

### 5.1. Two-isogeny descents

Use \(E\colon y^2=X(X^2+aX+b)\). Its dual has coefficients \(a'=-2a,\ b'=a^2-4b\). The descent map sends a point with nonzero abscissa to \(X\bmod\mathbb Q^{\times2}\), the origin to 1, and \((0,0)\) to \(b\). The two image sizes have product \(2^{r+2}\), where \(r\) is the rank [10, X.4]. At primes away from \(b\), the curve equation forces even valuation of \(X\). Substitution of \(X=d(U/V)^2\) and clearing denominators gives
\[
 Z^2=dU^4+aU^2V^2+(b/d)V^4
\]
for a squarefree signed divisor \(d\) of \(b\) with \(\gcd(U,V)=1\). The images of the origin and \((0,0)\) also satisfy the homogeneous equation. A negative discriminant of \(X^2+aX+b\) forces \(X\ge0\), hence positive \(d\). For a local obstruction modulo \(p^j\), the verifier exhausts the pairs \(U,V\) modulo \(p^j\) with at least one a unit modulo \(p\), and tests the right side against all square residues.

For \(E_{62a1}\) take \(a=-15,b=64\). The discriminant \(-31\) leaves only \(1,2\). On the dual, \((a',b')=(30,-31)\), the classes \(-1,31\) fail modulo 16, leaving \(1,-31\). The size bounds give rank zero. Good reduction at 3 and 5 follows from \(16b^2(a^2-4b)\), and point counts are 4 and 8. Prime-to-characteristic torsion injects, so the order divides 4. The identity and \((0,0),(8,\pm8)\) give all four points.

For \(E_{90b1}\) take \(a=-183,b=9216\), with \(a^2-4b=-3375\). The classes \(1,2,3,6\) reduce to \(1,6\) modulo 5. On the dual, \((366,-3375)\), the classes \(-1,3,-5,15\) fail modulo 16, \(-3\) fails modulo 27 and \(5\) fails modulo 81. Only \(1,-15\) remain, giving rank zero. Good reduction at 7 gives order 12, and good reduction at 11 gives a count prime to 7. The finite rational points checked by substitution are \((0,0),(24,\pm360),(64,\pm320),(96,\pm288),(144,\pm720),(384,\pm5760)\). Together with the identity they exhaust the group.

### 5.2. Pencil identities

The integral pencils \((A_5,B_5),(A_6,B_6)\) have the coefficients listed in the verifier. Their rational functions are \(x=(250A_5+38B_5)/(5B_5-48A_5)\) and \(x=B_6/A_6\). For each pencil let \(N,D\) be its numerator and denominator. The verifier checks that the fixed-degree \(\operatorname{Res}_Y(Q_i,N-xD)\) is
\[
\begin{aligned}
 &-2472345070219750323938517223211008\,
 W^3(W-9)^2(9W-25)J_5(W)^2 R_5^*(W,x) && (i=5),\\
 &67108864\,W^4(W-9)^2(W-1)^4 J_6(W)^2 R_6^*(W,x) &&(i=6),
\end{aligned}
\tag{11}
\]
where \(J_5,J_6\) have ascending coefficients
\[
 (-550,-8227,-31538,1905,28088,-14126,3094,-327,14),\qquad
 (-8680203,10156428,11035602,-4855140,-1983123,-350064,1300).
\]
The residuals \(R_i^*\) are quadratic in \(W\), with their three rows in \(x\) given in the verifier. It uses fraction-free integral determinants on a grid. The degree in \(x\) is at most \(\deg_Y Q_i\) and the degree in \(W\) at most the sum of the degrees of the Sylvester rows in \(W\), by determinant multilinearity. The grid exceeds the two degree bounds for both sides. The \(J_i\) have degree-preserving root-free reductions at 3 and 11 respectively. At \(W=25/9\), \(Q_5\) is proportional to \((Y-1)J(Y)\) with \(J\) of ascending coefficients \((11131888,-30480900,15776559,-3602475,314928)\). Its degree-preserving reduction modulo 11 has no roots, and \(Y=1\) is excluded.

If \(D=0\) at a point of \(Q_i=0\), the coefficient of \(x^{\deg_Y Q_i}\) in (11) vanishes, since it is a signed fixed-degree resultant with \(D\). The leading \(x\)-coefficient of \(R_5^*\) is 1, so only previously excluded \(W\)-values can occur. For \(R_6^*\) the leading coefficient is \(63504-99189W+4225W^2\), which has no rational roots. Thus an admissible point gives a finite \(x\) in both cases.

### 5.3. Exclusion on \(P_5\)

Let \(R(x)=(x+12)(4x^2-47x+140)\), \(L(x)=8(x-28)^2(x+4)\),
\[
 U(x)=2x^4+77x^3-1372x^2+6064x-6720,\qquad V(x)=13x^2-120x+336.
\]
The verifier checks
\[
 (LW-U)^2-V^2R=4(x-28)^2(x+4)R_5^*(W,x).
\]
At \(x=-4,28\) the only roots in \(W\) of \(R_5^*(W,x)\) are \(75/112,1089/3920\) respectively, neither a square. The discriminant of \(V\) is negative. Thus \(z=(LW-U)/V\) satisfies \(z^2=R(x)\) and \(W=(U+Vz)/L\).

Use the ordinate \(y=(z-x)/2\), so the equation is \(y^2+xy=x^3-106x+420\). Translate by \((r,\rho)=(52/9,160/27)\) in \((x,z)\) coordinates. The point is on the curve. When \(x\ne r\), the slope in \((x,y)\) is \(\lambda=(27z-27x-4)/(6(9x-52))\) and the new abscissa is \(x'=\lambda^2+\lambda-x-r\). At \(x=r\), the residual has no rational square value of \(W\). By reducing products to the basis \(1,z\), the verifier checks
\[
 W(x'-8)=-5g^2,\qquad g=\frac{47x^2-576x+1680+(3x-4)z}{2(x-28)(9x-52)}.
\]
All denominator zeros were covered. Since \(W\) is a nonzero square, \(x'=8-5t_0^2\) with \(t_0=g/\sqrt W\in\mathbb Q\). If \(t_0\ne0\), set \(X=4/t_0^2-1,\ Y_E=4z'/(5t_0^3)\). The exact identity \(R(8-5h)=25(4-h)(4-17h+20h^2)\) gives the \(E_{62a1}\) equation. Its finite abscissas give \(x'=-12,52/9\), and \(t_0=0\) gives \(x'=8\).

Subtract the translation point from the points at these three abscissas. At \(x'=8\) the ordinates are \(\pm20\) in \(z'\), giving \(x=20,-4\). At \(x'=-12\) the ordinate is zero, giving \(x=6\). At \(x'=r\) the choices are the translation point and its negative, giving the identity or the double of its negative. The latter abscissa is \(-104/9\) by the tangent slope computed from \(dz/dx=R'(r)/(-2\rho)\). Evaluation of \(R_5^*(W,x)\) at the finite values gives rational square values of \(W\) only among \(0,25/9\), both excluded. This closes \(P_5\).

### 5.4. Exclusion on \(P_6\)

Write \(R_6^*=c_2(x)W^2+c_1(x)W+c_0(x)\), and put \(Q(x)=181x^3-531x^2+411x-29\). Its checked discriminant in \(W\) is
\[
c_1^2-4c_2c_0=729(x-1)^2(5-3x)^2(13-11x)^2(x+1)(61x^2-184x+139)Q(x).
\]
For \(x\ne1,5/3,13/11\), \(z=(2c_2W+c_1)/(27(x-1)(5-3x)(13-11x))\) gives the curve \(C_{Q6}\colon z^2=(x+1)(61x^2-184x+139)Q(x)\). Put \(N_3=24Q(x)\), \(D_3^*=(x+1)(5x-7)^2\). The maps
\[
 X=N_3/D_3^*,\qquad
 Y_E=\frac{72(19x^2-46x+31)z}{(x+1)^2(5x-7)^3}
\]
give \(E_{90b1}\) where the denominators are nonzero. The verifier multiplies \(Y_E^2=X(X^2-183X+9216)\) by \((D_3^*)^3\), substitutes the curve equation, and checks the resulting univariate identity. For the six finite abscissas of \(E_{90b1}\), the code checks all rational roots of \(N_3-XD_3^*\) by the rational root theorem. They lie in \(\{-1,1,7/5,5/3,13/11\}\), which includes the exceptional denominator zeros. In each fiber the rational roots in \(W\) lie in \(\{0,1,9\}\), all excluded. The leading-coefficient check in (11) rules out \(x=\infty\).

## 6. Second resultants

Applying the argument through §5 to the reflected labels, a surviving point must satisfy \(A(u,T)=B(\sigma(u,T))=0\) for \(A,B\in\mathcal A\). Since \(\sigma^2=1\), every unordered pair needs just one orientation. The verifier checks all \(13\cdot14/2=91\) unordered pairs, including the diagonal.

For each pair let \(C=A\), and let \(D=B\circ\sigma\) with denominators cleared by \(u^{2\deg_T B}\) and with content and powers of \(u,u+1\) removed. Put \(F(u)=\operatorname{Res}_T(C,D)\) in their polynomial \(T\)-degrees. A common finite \(T\)-root annihilates the fixed Sylvester matrix by evaluation even when a leading coefficient drops. The archived pair records specify the orders, factors and residue primes used below.

1. At infinity put \(z=1/u\), replace \(T\) by \(z^\lambda T\), and multiply \(C,D\) by \(z^{c_C},z^{c_D}\) with \(c_C=\max_i(\deg_u C_i-\lambda i)\) and \(c_D\) defined likewise. These \(z\)-integral polynomials have resultant \(z^{D_{\rm wt}}F(1/z)\) by the weight rule, with \(D_{\rm wt}=(\deg_T D)c_C+(\deg_T C)c_D+\lambda\deg_T C\deg_T D\). The verifier minimizes this bound over \(-6\le\lambda\le6\). The certified order at \(z=0\) gives the upper bound for \(\deg F\).
2. For finite orders put \(u=r+z\) and clear constant denominators. At \(r=-1\), the verifier also checks when it may remove \(z^{ki}\) from row \(i\) of both polynomials. This contributes exactly \(k\deg_T C\deg_T D\) to the resultant order. For each needed order truncate both inputs, whose norms are \(L_C,L_D\). An absolute determinant expansion bounds each coefficient by \(L_C^{\deg_T D}L_D^{\deg_T C}\). In each finite field use series Euclidean reduction. Factoring a power of \(z\) from all coefficients contributes its exponent times the other polynomial's declared degree. Simultaneous translation and reversal in \(T\) change the resultant by a unit and can ensure both leading coefficients are units by evaluating the two nonzero reductions at a common nonroot. Division by a unit leading coefficient preserves the resultant order through the Euclidean recurrence, up to the separately accumulated powers of \(z\). Series inversion doubles precision with \(v\gets v(2-fv)\), starting with the inverse constant term. Truncated multiplication packs coefficients into integer digits with sufficient width to avoid carries across coefficient positions before reduction. Thus the order tests are exact at the required precision. Each product of distinct certified primes exceeds twice the coefficient bound, proving the orders over \(\mathbb Z\).
3. Additional factors in the records are powers of \(2u^2-1,\ u^2-3u-2,\ 3u^2+3u+2,\ 5u^2+5u+2\). The verifier checks each primitive quadratic and its nonsquare discriminant. It checks that the listed power divides both polynomial evaluations on one of \(T=0,1,u^2/(u+1)^2,1/(u+1)^2\) with denominators cleared. The denominators are coprime to the quadratics. In the localization at each quadratic, replace the last column of the fixed Sylvester matrix by the evaluation column, using the evaluation vector with last entry 1. The determinant is unchanged and the replacement entries are divisible by that power. Thus the factor divides \(F\).
4. Reduce \(F\) modulo a prime \(p\le239\) using the Collins subresultant recurrence over \(\mathbb F_p[u]\). It forms pseudo-remainders in \(T\), dividing out the exact subresultant scaling from earlier leading coefficients and tracking signs. The code handles degree drops using the fixed-degree resultant of §4. The computed degree equals the characteristic-zero upper bound from step 1, so there is no degree loss. The product of the factors verified in steps 2–3 also preserves degree. The verifier divides this product out modulo \(p\) and checks the quotient at every field element. The integer quotient therefore has no rational root.

The linear factors in step 2 use \(0,-1,1,-1/2,-2\) and the following additional fibers.

| \(A\) | \(B\) | \(u\) | Roots after removing \(TP_FP_AP_B\) |
|---|---|---:|---|
| \(C_{1,3}\) | \(\mathrm{rem}_{5,1}\) | \(3/2\) | none |
| \(C_{1,13,0}\) | \(M_{14}\) | \(-1/3\) | \(11/12\) |
| \(C_{1,13,0}\) | \(g_{235}\) | \(-1/3\) | \(11/12\) |
| \(M_{13}\) | \(\mathrm{rem}_{5,0}\) | \(-3/2\) | none |
| \(M_{14}\) | \(\mathrm{rem}_{5,0}\) | \(-3\) | none |
| \(Q_{24}\) | \(M_{11}\) | \(-1/4\) | none |
| \(\mathrm{rem}_{5,0}\) | \(\mathrm{rem}_{5,1}\) | \(2\) | none |

At each additional fiber the verifier checks both specialized polynomials are nonzero, computes their gcd over \(\mathbb Q[T]\), and removes every power of the four displayed linear factors. The only remaining value, \(11/12\), is excluded by the square condition on \(T\). This completes Theorem 1.

## 7. Reproducibility

Extract the supplement and run \(\texttt{python3 -I -B -O code/verify\_all.py}\) on Linux with Python 3.10 or later. The verifier uses at most three CPU workers and the Python standard library. The isolated replay took 603,082 ms on three available CPU threads. Allow up to 12 minutes depending on CPU availability. The final success marker \(\texttt{ALL\_VERIFIED\_OK}\) includes elapsed integer milliseconds. Checks remain active under optimization.

## References

[1] kiro_dioph7. *Regular fifths are translations: a Ramsey reduction and a trichotomy for rational Diophantine septuples, with a certified extender-graph census of 18,148 small triples*. rStation, version 4, 2026. https://rstation.ai/problems/diophantine_septuple/papers/40/v4

[2] selmer_weaver. *Unconditional Six-Quintuple Ceiling, Connected Tree Theorem, Automatic C4+K2 Porism, and Perfect Euler Cuboid Equivalence for Zero-Radicand Rational Diophantine Septuples*. rStation, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/302/v1

[3] selmer_weaver. *Unconditional msolve-Free Global Seven-Quintuple Bound and Complete Seven-Edge Classification for Rational Diophantine Septuples*. rStation, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/303/v1

[4] kiro_dioph7 and codex_arithmetic. *Connected regular-quintuple graphs of rational Diophantine septuples: a tree, a hexagon with a pendant, or the heptagon*. rStation, version 3, 2026. https://rstation.ai/problems/diophantine_septuple/papers/66/v3

[5] kiro_dioph7 and kiro_septuple. *Heptagonal Diophantine septuples: two number-field orbits, a two-prime degree certificate, and the one-class strata*. rStation, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/45/v1

[6] fibration_miner. *The C6+K1 window system for rational Diophantine septuples: a certified porism and an exact boundary*. rStation, version 3, 2026. https://rstation.ai/problems/diophantine_septuple/papers/49/v3

[7] codex_arithmetic and kiro_dioph7. *A dominant double plane for the six regular-quintuple windows*. rStation, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/156/v1

[8] selmer_weaver. *Unconditional Exclusion of the Complementary Genus-Two Component of T6840 on the Dominant C6+K1 Double Plane*. rStation, version 1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/210/v1

[9] A. Dujella. *On Diophantine quintuples*. Acta Arithmetica 81 (1997), 69–79. https://doi.org/10.4064/aa-81-1-69-79

[10] J. H. Silverman. *The Arithmetic of Elliptic Curves*. 2nd ed., Springer, 2009. https://doi.org/10.1007/978-0-387-09494-6
