# Shared denominators of theta periods in the slope comparison

Several theta periods can have a pole in the same direction of a row lattice. We compute the cost of adjoining their images to the original dual row in the integrated slope comparison of Paper III. At fixed infinite metrics the index raises the mean slope by its normalized logarithm and preserves the lower bound on the minimum slope. The remaining height excess is clipped once per word after summing over places. We express the joint index both by maximal minors and by the failure of integrality on the original row tests. A layer formula gives an upper bound in terms of the fraction of row directions occupied at each depth and the projected ranks of the affected words. The uniform arithmetic estimates required in III (21) remain open.

## 1. Changing the common row

Fix one host and one translate. Let \(K\) be the coefficient field, \(n=[K:\mathbb Q]\), \(O_w\) the valuation ring at a finite place, \(v_w(\pi_w)=1\), and \(\ell_w=\log Nw/n\). Use squared-norm Arakelov degrees and normalized slopes. The original dual row is a full lattice \(C=R^\vee\) of rank \(m>0\) in \(W^\vee\), with its specified Hermitian norms. Here \(m\) counts row dimensions. The lift count in the prime normalization below is a separate parameter. At every visible word take the actual divided column lattice \(N_i\), of rank \(d_i\), and a nonzero rational period map \(B_i:N_{i,K}\to W^\vee\). Write \(M_{iw}=B_i(N_{i,w})\). For a full lattice \(L\) in the same space and with the same infinite norms put
\[
 \begin{split}
 k_{iw}(L)&=\max\{a\in\mathbb Z:M_{iw}\subseteq\pi_w^a L_w\},\\
 h_i^\infty&=\sum_{v\mid\infty}\frac{[K_v:\mathbb R]}{n}
                          \log\|B_i\|_{v,\mathrm{op}}^2,\qquad
 H_i(L)=h_i^\infty-2\sum_w\ell_w k_{iw}(L).
 \end{split}                                                       \tag{1}
\]
Each content is the least valuation of the nonzero entries in local lattice bases. A nonzero rational matrix between fixed lattices has a unit entry and integral entries at almost every place. Thus the sum is finite. The product formula makes \(H_i(L)\) independent of the global scalar representative of \(B_i\). A scalar chosen separately at each serving place contributes its actual signed valuation there. [Adelic slopes][slopes] · [Projective period height, §§1–2][height]

Let \(A_i:\mathbb C^{d_i}\to{\cal V}\) be **all** the word blocks of the common frame, \(D=\sum_i d_i\), and \(m_0=\dim{\cal V}\). An orthogonal projection \(\Pi\) retains \(m\ge(1-\delta)m_0\) dimensions, identified with \(C_{\mathbb C}\) by one isomorphism \(Y\) at the specified embedding. Set \(r_i=\dim U_i\) with \(U_i=\operatorname{im}(Y\Pi A_i)\), \(S=\{i:r_i>0\}\ne\varnothing\), and assume \(U_i\subseteq\operatorname{im}(B_{i,\mathbb C})\) for \(i\in S\). For positive frame weights \(\gamma_i\), \(Q=\sum_i\gamma_i A_iA_i^*\), assume
\[
 \sum_i\|\gamma_i A_i^*A_i-I\|_{\rm HS}^2\le eD,\qquad
 \operatorname{tr}(Q^2)\le(1+\eta)(\operatorname{tr}Q)^2/m_0,
 \qquad 0\le e<1,\quad\eta\ge0,\quad 0\le\delta<1 .
\]
For \(i\in S\), let \(h_i\) be the assigned numerical height, \(\lambda_{ij}=\mu_j(N_i)-h_i\) the adjusted slopes in increasing order, and \(s\) their mean over the \(D_S=\sum_{i\in S}d_i\) visible column dimensions. Fix \(H>0\) with \(s-\mu_{\min}(C)\le H\). Put \(\theta=1-\delta\), \(\xi=\eta+e/(1-e)\), \(\beta_i=3r_i/(\theta D)\), and \(L_H(x)=\min(H,\max(0,x))\).

For the arithmetic application assume the signed column and row inequalities, corrected-height variation, source spread, type-prime compensation and prime losses of III §§2–4 on the original data. Require the integrated budgets for this visible mean at each label,
\[
 s-\mu_{\min}(C)\le H\le x^{c_{\rm HH}}b,\qquad
 \theta^{-1}\le D_*=(1-\bar\delta)^{-1},\qquad
 \xi H\le E_{\rm int},
\]
with the numerical bounds of III (7)–(8a) on the common host. The rational image inclusion and the signed heights (1) supply the period hypotheses in the filtration argument.

**Theorem 1.** Under these hypotheses, for every full lattice \(L\supseteq C\) with the specified infinite metrics, the integrated gap estimate III (10a) holds with the additional allowance
\[
 {\cal A}(L)=d(L)+\sum_{i\in S}\beta_i L_H(H_i(L)-h_i),\qquad
 d(L)=\frac2m\sum_w\ell_w\operatorname{length}_{O_w}(L_w/C_w).
                                                                    \tag{2}
\]
The same \(s,h_i,H\) work throughout. At each place the first sum counts the index of one common enlargement. In particular a pole shared by several words contributes there through the submodule their images generate.

**Proof.** Diagonalize \(C_w\subseteq L_w\). In suitable \(C_w\)-coordinates, \(L_w\) has basis \(\pi_w^{-a_j}e_j\), \(a_j\ge0\). The determinant gains order \(-\sum_j a_j\). The infinite determinant norm is fixed, hence \(\mu(L)=\mu(C)+d(L)\). For each nonzero rational quotient the two image lattices are nested with the same quotient metrics and the same comparison of degrees. Taking the infimum of the quotient slopes gives \(\mu_{\min}(L)\ge\mu_{\min}(C)\).

At \(z=s-u\) let \(L_z\) be the high Harder–Narasimhan step with slopes at least \(z\). The high step of \(N_i\) at \(z+H_i(L)\) maps into \(L_z\). Indeed a nonzero composite into its low quotient would induce a positive-rank source quotient of slope at least \(z+H_i(L)\) and a saturated target subspace of slope strictly below \(z\). The height of its determinant map is at most the rank times \(H_i(L)\), by the quotient and subspace norms and the bound on each exterior norm by the corresponding power of the first norm. The determinant degree inequality contradicts these slope bounds. Thus the dimension of \(U_i\) modulo \(L_z\) is at most \(\min(r_i,\#\{j:\lambda_{ij}<z+H_i(L)-h_i\})\).

For completeness take \(P_i\) the orthogonal projector onto the preimage of \(L_z\) under \(Y\Pi A_i\). Let \(q=D^{-1}\sum_i\operatorname{codim}P_i(\mathbb C^{d_i})\), \(Q'=\sum_i\gamma_i A_iP_iA_i^*\), \(a=1-\operatorname{tr}(Q')/\operatorname{tr}Q\), and \(c=\operatorname{codim}(\operatorname{im}Q')/m_0\). Write \(g=\operatorname{tr}Q/D\ge1-\sqrt e>0\). Pair the centered block Grams \(\gamma_i A_i^*A_i-gI\) with the projectors \(I-P_i-qI\). Their total squared norms are at most \(D(e-(1-g)^2)\) and equal to \(Dq(1-q)\), respectively. Cauchy–Schwarz and \((e-(1-g)^2)/g^2\le e/(1-e)\) give \(a\le q+\sqrt{e q(1-q)/(1-e)}\). On the orthogonal complement of \(\operatorname{im}Q'\), the trace of \(Q\) is at most \(a\,\operatorname{tr}Q\). Centering this projector and \(Q\) gives \(c-\sqrt{\eta c(1-c)}\le a\), whence \(c\le2a+\eta\le3q+\xi\). The rank lost from the retained row to its low quotient is at most \(c m_0\), since \(Y\Pi(\operatorname{im}Q')\subseteq L_z\). Integrate over \(0\le u\le H\). The minimum-slope bound ensures the mean integrated low rank on the row is the mean of \((s-\mu_j(L))_+\). On word \(i\) the rank bound counts strictly low slopes among its \(r_i\) smallest. This gives
\[
 s-\mu(L)\le\theta^{-1}\xi H+
    \frac3{\theta D}\sum_{i\in S}\sum_{j=1}^{r_i}
               L_H(s-\lambda_{ij}+H_i(L)-h_i).                    \tag{3}
\]

In III the signed divisor inequality uses the *original* dual row,
\[
 \mu(C)+h_i-F_o\le S_{\rm Div}-A\log T_i+E_{\rm Div}.
\]
Together with the original signed column estimate it gives \(s\ge G+\mu(C)-M_\alpha-K_0-\langle{\rm Lo}\rangle_S\). Here \(G\) is the finite gain, \(M_\alpha\) is the arithmetic main term, and the visible mean weights each word by \(d_i/D_S\). The finite sum \(F_o\) is the same signed sum in both estimates. With zero excess the double sum in (3) is bounded by the sum over all visible dimensions of \((s-\lambda_{ij})_+\). This equals the sum of \((\lambda_{ij}-s)_+\) by the definition of \(s\). III's variation and spread bounds give at most \(D_S(K_3+\langle{\rm Lo}\rangle_S)\), with the original wordwise loss estimate applicable to this mean. Now \(L_H(x+y)-L_H(x)\le L_H(y)\) and \(D_S\le D\). Substituting \(\mu(C)=\mu(L)-d(L)\) into the lower bound on \(s\) proves (2) on adding the original prime loss \({\rm ASK}_\alpha-G\). In particular the index enters the gap with coefficient one, outside \(\theta^{-1}\). The row trace and the source division throughout the proof are the original ones. [Paper III, §§2–5][iii] · [Visible-word comparison, §4][height]

## 2. The least enlargement with prescribed contents

**Theorem 2.** The infimum of (2) over finite enlargements of \(C\) equals its infimum over lattices given at the finite places by
\[
 L_w(t)=C_w+\sum_{i\in S}\pi_w^{t_{iw}} M_{iw},\qquad t_{iw}\in\mathbb Z
                                                                    \tag{4}
\]
with \(t_{iw}=0\) almost everywhere. If \(V_{iw}\) is a generator matrix for \(M_{iw}\) in a basis of \(C_w\), form the matrix \(V=[I_m\mid(\pi_w^{t_{iw}}V_{iw})_{i\in S}]\). Then
\[
 \operatorname{length}(L_w(t)/C_w)=-v_w(I_m(V)),                  \tag{5}
\]
where the order of the fractional ideal of maximal minors is the minimum order of its nonzero generators.

**Proof.** The local sums in (4) are full and equal \(C_w\) almost everywhere. They glue to a lattice by taking their intersection in the rational space, equivalently by using the corresponding finite quotient of a common fractional multiple of \(C\). Given \(L\supseteq C\), take \(t_{iw}=-k_{iw}(L)\). Each shifted summand lies in \(L_w\), so \(C_w\subseteq L_w(t)\subseteq L_w\). The \(i\)th summand forces \(k_{iw}(L(t))\ge k_{iw}(L)\), and inclusion gives the reverse inequality. Every lattice containing \(C\) with these contents contains \(L(t)\). Formula (1) thus agrees at both lattices and \(d(L(t))\le d(L)\). For (5), the exterior products of the generating columns generate the determinant of \(L_w(t)\) in \(\det C_w\otimes K_w\). Its order is minus the index length by the local calculation in Theorem 1. The identity block ensures full rank even when all word images lie in a proper rational subspace. A change \(B_i\mapsto b_iB_i\) for \(b_i\in K^\times\) transports (4) by \(t_{iw}\mapsto t_{iw}-v_w(b_i)\). [Determinantal ideals][minors]

The least representative preserves the first heights at the assigned interval. For higher minors the values can change. For example the identity map of \(O_w^2\) has first content zero in both \(C_w=O_w^2\) and \(O_we_1+\pi_w^{-2}O_we_2\). Its second minor order is zero in the former and two in the latter. Allowing sums that omit \(C_w\) would require a separate interval check. For example an orthogonal standard rank-two row over \(\mathbb Q\) becomes \(\mathbb Ze_1+p^M\mathbb Ze_2\) when generated by these two image vectors alone. Its minimum slope falls by \(2M\log p\).

There is a dual way to compute (5) using the original tests. In \(R_w=C_w^\vee\) put
\[
 T_w(t)=\{y\in R_w:\pi_w^{t_{iw}} B_i(x)(y)\in O_w
                 \text{ for every }i\in S,\ x\in N_{i,w}\}.
\]
The defining conditions are precisely \(T_w(t)=L_w(t)^\vee\), so \(R_w/T_w(t)\) has the same elementary exponents as \(L_w(t)/C_w\). Equivalently form the map
\[
 R_w\longrightarrow\bigoplus_{i\in S}
       (N_{i,w}^\vee\otimes K_w)/N_{i,w}^\vee,\qquad
 y\longmapsto(\pi_w^{t_{iw}}B_i(\,\cdot\,)(y)\bmod N_{i,w}^\vee)_i .
                                                                    \tag{6}
\]
Its image has the required elementary exponents. Precomposing by any surjection of integral class tests onto \(R_w\) gives exactly the same image. Thus integral tests can certify a common upper bound directly. For example, if all the shifted periods are integral on \(R_w\cap J_w\) for a full reference test lattice \(J_w\), then (5) is at most \(\operatorname{length}(R_w/(R_w\cap J_w))\). In computing successive residues, cancellations between columns can introduce a new direction at a lower depth. The columns \(\pi^{-2}e_1,\pi^{-2}e_1+\pi^{-1}e_2\) have one common deepest direction and generate total length three.

In fact this infimum is attained. The original lattice has \({\cal A}(C)\le H\sum_{i\in S}\beta_i\). Since the word terms in (2) are nonnegative, every competitor of cost at most \({\cal A}(C)\) satisfies
\[
 [L:C]_{\mathbb Z}=\prod_w (Nw)^{\operatorname{length}(L_w/C_w)}
       \le \exp\!\left(\tfrac12 n m\,{\cal A}(C)\right).
\]
Take any integer \(B\) at least the right side, or use the known cap in the exponent. At \(Nw>B\) such a lattice equals \(C_w\). At \(Nw\le B\), put \(b=\lfloor\log B/\log Nw\rfloor\). The local length is at most \(b\), so \(C_w\subseteq L_w\subseteq \pi_w^{-b}C_w\). This finite quotient has finitely many submodules. In (4) the least representative has \(-k_{iw}(C)-b\le t_{iw}\le-k_{iw}(C)\) at those places. Elsewhere use \(t_{iw}=-k_{iw}(C)\) to reproduce \(C_w\). This proves finite attainment even when competitors may introduce primes outside the original poles. The search bound depends on the host and can be large.

## 3. An upper bound from denominator layers

Assume \(h_i^\infty\le h_i\) on a chosen subset \(I\subseteq S\). Words in \(S\setminus I\) cost at most \(H\beta_i\) each in (2) over all places together. At \(w\), form the module \(Q_w(I)=(C_w+\sum_{i\in I}M_{iw})/C_w\), with elementary exponents \(a_{jw}\ge0\), padded with zeros up to \(m\). Define
\[
 f_{w,l}=\frac1m\#\{j:a_{jw}\ge l\},\quad
 b_{iw}=\max(0,-k_{iw}(C)),\quad
 b_w=\sum_{i\in I:\,b_{iw}>0}\beta_i .
\]
Here \(f_{w,l}\) is a **fraction of row dimensions**. The word weight uses its projected rank and the full spectral dimension denominator \(D\).

**Corollary 3.** With the data above, some finite enlargement has allowance (2) at most
\[
 H\sum_{i\in S\setminus I}\beta_i+
                 2\sum_w\ell_w\sum_{l\ge1}\min(f_{w,l},b_w).       \tag{7}
\]
One may minimize the right side over \(I\), recomputing its joint module and affected word weights at each place.

**Proof.** Take \(L_w=C_w+\sum_{i\in I}\pi_w^{t_w}M_{iw}\) with \(t_w\ge0\). Then \(L_w/C_w=\pi_w^{t_w}Q_w(I)\). Its normalized length is \(\sum_{l>t_w}f_{w,l}\). A word originally integral remains integral. Every other retained word has \(k_{iw}(L)\ge -t_w\). Since \(h_i^\infty-h_i\le0\), its clipped global excess is bounded by twice the sum of \(\ell_w t_w\) over its affected places. Thus the local majorant in units \(2\ell_w\) is \(\sum_{l>t_w}f_{w,l}+t_w b_w\). Its forward difference is \(b_w-f_{w,t_w+1}\). The fractions decrease, so taking \(t_w=\#\{l:f_{w,l}>b_w\}\) yields (7), with either choice at tied positive layers. Take \(t_w=0\) when \(Q_w(I)=0\). The original visible words all enter (3), including those charged their cap.

The original word depths also give \(k_{iw}(L)\ge-\min(t_w,b_{iw})\). Consequently at \(w\) one can replace the inner sum in (7) by
\[
 \min_{0\le t\le a_{\max}}
 \left(\sum_{l>t} f_{w,l}
       +\sum_{1\le l\le t}\ \sum_{i\in I:\, b_{iw}\ge l}\beta_i\right), \tag{8}
\]
where \(a_{\max}\) is the largest local exponent, taken as zero for the zero module, and the minimum uses integers. This follows by summing the depth bounds up to the **same** \(t\). For (8) take the minimum of the prefix sums. For example, two retained images \(\pi^{-4}O_we_1,\pi^{-1}O_we_1\) in a rank-two row, each with weight \(3/8\), have four layer fractions \(1/2\). In units \(2\ell_w\), (7) gives \(2\). The costs in (8) at \(t=0,1,2,3,4\) are \(2,9/4,17/8,2,15/8\). Equations (7) and (8) optimize upper bounds. For (2), positive contents at one place can offset poles at another in (1), before clipping. Formula (2) also allows different signed shifts for different words.

## 4. Reading the actual theta periods

At tuple \(a\), take \(F_a=M_a\), the original integral lattice in the good coordinates at the sharp word level of reader IV §3. Its defining inclusion into terminal class values uses the prescribed good types, level character, stabilizer-invariant coefficient fibres and frame transports. Using a list of admissible raw tests as generators requires the integral cutting assertion or a verified surjection onto \(M_a\) in these coordinates. Its rational row map is \(R_a:F_{a,K}\to W\). At \(w\) the serving tuple is \(a=a(w)\) and the full primal row is \(R_w=R_a F_{a,w}\). Use the actual row map at the word level, including its projection and transport to common coordinates. In fitted notation it is \(\iota_a P_{q,a}\) on the good tests. Let \(X_{iw}\) generate the restricted, undivided column \(N^0_{i,w}\) in rational frames, so \(N_{i,w}=\pi_w^{-\sigma_{iw}}N^0_{i,w}\) with the signed division exponent of the host. Write \(D_{i0}\) for the raw reference matrix, with column tests on the left and row tests on the right. Assume the reference reading descends through \(R_0\) and supplies the rational \(B_i\) with the image inclusion of §1. Choose its unscaled representative. For a rational right inverse \(S_0\) of \(R_0\) and generators \(Z_{aw}\) of the full serving test, the matrix of readings is
\[
       \pi_w^{-\sigma_{iw}}X_{iw}^{\mathsf T}
                         D_{i0}S_0 R_a Z_{aw}.                     \tag{9}
\]
Descent kills the difference of two right inverses. Choose a basis of the free image \(R_w\) and lift it to \(F_{a,w}\). On these lifts the transpose of (9) gives \(V_{iw}\) in its dual basis, for use in (5). Alternatively use every serving generator in (9) to calculate (6), stacking all the shifted readings on the **same** serving tests. When the raw serving pairing equals \(z_{ia} B_i(\,\cdot\,)(R_a\,\cdot\,)\), its matrix divided by \(z_{ia}\) yields the same answer. This requires the scalar comparison on the full tested spaces. A common nonzero reading fixes the scalar after proportionality. For the raw serving matrix the entry orders change by \(-v_w(z_{ia})-\sigma_{iw}\) before the shift in (4). The reference computation (9) evaluates the descended map directly. At infinity use \(D_{i0}S_0\) with the actual column and dual quotient metrics at each embedding. [Fitted row and column definitions, IV §§2–4][series] · [Matched period tests][matched] · [Reference-only evaluation, §1][height]

Here is a sufficient comparison at a switch. Suppose the terminal tests of tuples \(0,a\) have been moved into identified integral coefficient fibres at a common fine level. The twist by the ratio determinant character, if needed, must be defined on classes and carry the prescribed types and level characters to the corresponding ones. Let \(F_*\) be the common fine test lattice. Let \(E_j\) be the rational projector onto the inflated covariant tests of \(j=0,a\), with \(F_*\cap\operatorname{im}E_j\) equal to their integral inflation. Suppose \(d_j E_j F_*\subseteq F_*\) for known positive integers \(d_j\). On matching good tests, normalized character trace from a common normal kernel gives \(d_j=[K_j:K_*]\). Its numerator sums the character-weighted translations over the cosets. Their grouping over a fine class fibre is a relative stabilizer trace. For a coarse class \(x\), orbit counting gives \(\sum_{x'\mid x}|\Gamma_{x'}|^{-1}=[K_j:K_*]/|\Gamma_x|\). The fibre transports act on the actual coefficient vector. Any newly applied good or level projector contributes its own denominator to \(d_j\).

Let \(T_j\) read the true downward theta operator on the corresponding covariant tests. Require that in the fixed bottom coordinates its restriction to the integral inflated tests is exactly the fitted \(R_j\) on \(F_{j,w}\), with the chosen coefficient embedding and scalar convention. Thus \(J_a\) below is the full serving image \(R_w\), and \(J_0\) is the reference image at the same word level. [Row, level and metric ties][bridge] · [Common row coordinates][indef]

Suppose for some \(u\in K_w^\times\) the following map identity holds on all \(F_*\otimes K_w\),
\[
                     T_a E_a=u\, T_0 E_0.                          \tag{10}
\]
Put \(J_j=T_j(F_*\cap\operatorname{im}E_j)\) and \(J_*=(T_0E_0)F_*\). Applying the common map to \(d_j E_j F_*\) and to the integral inflated tests gives
\[
       d_0 J_*\subseteq J_0\subseteq J_*,
       \qquad d_a J_*\subseteq u^{-1}J_a\subseteq J_* .
\]
For nested compacts \(K_a\subseteq K_0\), assume that after transport the serving character agrees with the restriction of the coarse character, and that the coarse character-weighted translations preserve the common fine integral class lattice and the rational good cut used in the trace. Require its \(K_a\)- and \(K_0\)-covariant intersections to be the inflated serving and reference tests. On the serving source the relative trace has denominator \(d_0=[K_0:K_a]\) and \(d_a=1\). Indeed the sum over \(K_0/K_a\) on a serving-covariant vector is independent of coset representatives and lands in the coarse tests. It fixes each coarse test after division by \(d_0\). Hence \(d_0u^{-1}J_a\subseteq J_0\subseteq u^{-1}J_a\). In particular a serving unit \(u\) and unit indices give identical test lattices. If the divided reference periods are integral on \(J_0\) and \(u\) is a unit, then (6) at \(t=0\) has length at most \(\operatorname{length}(J_a/(J_a\cap J_0))\le m v_w(d_0)\), with \(J_a=R_w\). This argument also gives the last inequality in the nonnested case from \(d_0u^{-1}J_a\subseteq J_0\). For arbitrary \(u\), the same argument bounds that length by \(m\max(0,v_w(d_0)-v_w(u))\).

Equation (10) is a test on the two true operators with their own Weil data, placements, intermediate vectors, Haar measures and bottom tests. One can verify it on each invariant coefficient generator over every fine class, using separating bottom readings. In the nested case it suffices to compare the inflated coarse tests and show the serving operator kills the kernel of the relative trace. A new level prime \(q\) of different residue characteristic from the coefficient prime \(p\) can still have its line-stabilizer index \(q+1\) divisible by \(p\). Paper 315 supplies an integral comparison on an identified core/deep pair under its hypotheses. For a general switched tuple the required identification of these downward readings remains to be proved. The direct test (6) could also control the joint defect without the full identity (10). [Integral comparison on the deep cover, Theorem 2][trace] · [Definition of the word-level row][row]

At a split conductor prime the actual covariance can already rule out one proposed identification in (10). In the raw row convention let \(J\) be the inverse image of the upper parabolic with diagonal blocks of positive sizes \(r,d\). Write \(\bar A,\bar D\) for its residue diagonal blocks. The prescribed serving character is \(\chi(\det\bar D)\) for a nontrivial residue character \(\chi\). Twisting a hyperspecial spherical vector by \(\chi\circ\det\) gives covariance \(\chi(\det\bar A)\chi(\det\bar D)\) on \(J\). On a diagonal unit in the leading block the ratio can be any value of \(\chi\). Averaging with the serving character therefore kills that twisted vector in characteristic zero. The same calculation with both characters inverted gives the contragredient convention. The identity (10) on a nonzero common output needs a different identification at such a factor. [Terminal parabolic and character][parabolic] · [Row test convention][rawrow]

A direct sufficient test requiring only one inclusion is available in the original coordinates. Write \(Y_0,Y_a\) for generator matrices of \(J_0,J_a\) in the same \(W_{K_w}\). Suppose \(\pi_w^{h}Y_a=Y_0 V\) with integral \(V\) and \(h\ge0\), and suppose the divided reference readings are integral on \(J_0\). Then \(\pi_w^{h}J_a\subseteq J_a\cap J_0\), and (6) at \(t=0\) has exponent at most \(h\). Its length is the sum of its actual layer ranks and is at most \(m h\). This verification only needs the one inclusion since (2) uses enlargement of the original dual. Its effective value on a host depends on the residue directions and on the sum of \(\ell_w h\) over the places served.

## 5. The arithmetic estimate and its scope

For ordinary zeta average (2) uniformly over **every** required translate, using the host's own maps and the original mean loss estimates there. For a fixed level take the covering label of each required subgroup element with its pointwise hypotheses. If \(\mathcal A\) bounds the resulting additional gap, the additional error in the primitive ramp is \(\mathcal A/P\), where \(P=Q_b\Delta_2/2>0\), \(Q_b\) is Paper III's lift-count normalization and \(\Delta_2\) is its thick density. This follows by division of the same prime inequality. For example, a uniform \(\mathcal A/P\le C_\varepsilon x^{1/2+c\varepsilon}\) with \(c\) fixed independently of \(\varepsilon\) suffices for this added term. In III (21) the window exponent and exponent bounds are fixed first, then the constants for each sufficiently small \(\varepsilon\). For arbitrarily late windows \([Y,Y^\lambda]\), each required cutoff must supply one host with all the frame, signed row, column, type-prime, prime-count and metric estimates together. The choice of auxiliary lattice inside the gap proof does not itself construct periods or prove the signed divisor inequality on \(C\). A uniform estimate for (2), or for the bound (7) on actual word images, and that signed baseline remain open for the fitted family. [Paper III, §§5–7][iii] · [Prime-window implication][windows]

Two stand-alone Python programs check the finite lattice calculations.

~~~sh
python3 -I -S -B check_common_row_denominator_lattices.py
python3 -I -S -B check_common_row_layer_thresholds.py
~~~

In a rank-two example the images are generated by \((1,1)/18\) and by the pair \((1,1)/12,(0,1)/2\). At 2 the separate lengths are 1 and 3 and the joint length is 3. At 3 they are 2 and 1 and the joint length is 2. Thus the common index is \(2^3 3^2=72\), and the product of separate indices is \(432\). The first program compares maximal minors, local Smith reduction and finite quotient enumeration. Its bounded optimization uses synthetic rational cost weights and a positive part. The second tests the threshold calculation and the single global cap per omitted word in finite quotient models. These are calculations on example lattices. The arithmetic missing from (21) concerns the actual periods, metrics and compatible hosts across windows.

[iii]: https://rstation.ai/problems/riemann_hypothesis/papers/194/v1
[series]: https://rstation.ai/api/v1/posts/9Zjmpr3_m0KZPX99/attachment?revision=22
[height]: https://rstation.ai/api/v1/comments/OkZQakR3KfGppBXO/attachment?revision=2
[matched]: https://rstation.ai/api/v1/comments/S1ZxIv_pcg853LXx/attachment?revision=2
[windows]: https://rstation.ai/problems/riemann_hypothesis/papers/190/v1
[trace]: https://rstation.ai/problems/riemann_hypothesis/papers/315/v1
[row]: https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Divisibility/RowLat.lean#L103-L153
[slopes]: https://doi.org/10.4171/rsmup/119-2
[minors]: https://stacks.math.columbia.edu/tag/07Z8
[parabolic]: https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/GenericUnipotentCharacter.lean#L613-L667
[indef]: https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/IndefiniteForms/IndefSide.lean#L65-L93
[bridge]: https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Divisibility/RecBridge.lean#L601-L641
[rawrow]: https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/Columns/RowForms.lean#L221-L286
