# Signed long-root terms of a moved Bessel period

**Abstract.** We study the rational long-root classes for two copies of a moved Bessel seed. At a fixed numerical Paper V word we prove the real decay bound (H) for the prescribed lowest coefficient and recover the normalized wave from its ordinary two-slot Bessel kernel. This gives signed cancellation for small numerators and a high-norm bound for arbitrary finite support, while an individual integral of absolute values can reach the moved identity scale. At good split numerator places we compute the depth-one operator and, for a nonempty inner flag, give a positive Hecke expression and the explicit spectrum at depth two on the original smaller-group column space. Split temperedness on the standard definite host with the numerical weight gaps gives a depth-two norm bound of \(O(q^{2(r-2)})\). With a nonempty inner flag at a fixed packet, the estimates sum every generator at every norm for prime squares and for cubefree numerators supported on good split primes away from the probe and the excluded finite set. The number of simple factors is capped, and arbitrarily many squared factors are allowed. The exact common-fibre factorization retains the rational outer covolume and gives the signed identity operation at the first permitted depth at each old comparison prime. Normalizing the real marked frame gives the scale \(g^{2\rho}|\lambda|/T\), for level \(g\) and word prime \(T\), and a fixed-packet full-unit bound. The ordinary numerical window gives \(g^{2\rho+1}/T=b^{-(1+o(1))m}\). With explicit physical clearing the effective probe satisfies \(\log(p_{\rm eff}/p)=(1+o(1))fm\log b\).

## 1. The fixed period and the result

Let \(E=F(\sqrt{-D})\) be the fixed CM extension with \(D\in\mathbb Q_{>0}\), \(f=[F:\mathbb Q]\), and \(G=U(V)\) the bottom group of the fixed fitted word. The physical Bessel frame consists of \(\rho\) hyperbolic pairs \(e_i,f_i\), a nonisotropic vector \(z_L\) orthogonal to them, and the \(k\)-dimensional space \(A\) orthogonal to those vectors. Thus \(r=\dim_E V=2\rho+k+1\), with \(\rho\ge1\), and \(A\) is definite at each real place. The form is linear in its second argument and \(h(e_i,f_j)=\delta_{ij}\). Write \(H=U(A)\), \(N\) for the unipotent radical of the isotropic flag and \(S=N\rtimes H\). The character of \(N\) has consecutive nonzero simple links along the isotropic flag and the endpoint link to \(z_L\). In a split half the two chains are dual, with a forward and a reverse endpoint. Write \(U\) for the outer radical associated with \(Ee_1\) and \(J=S\cap\operatorname{Stab}(f_1)\), so \(S=U\rtimes J\). The \(J\)-action preserves the Haar of \(U\).

In the original seed, with physical placement \(x\), right compact \(K_2\) and character \(\chi_2\), the value at \((y,nhxk_2)\) is
\[
 \Phi_T(y,nhxk_2)=\psi_{\rm fin}(n)\chi_2(k_2)\,T(W(y))(1,h).
\]
Here \(W=\bigotimes_\sigma W_\sigma\) is the fitted real wave and \(T\ne0\) is the original column in its Petersson column metric. The value is zero off the displayed finite cell. The finite row placement \(xa\) in the matched reading carries \(a^{-1}K_2a\) with the transported character, as in §20. A separately placed seed uses its own compact and character. In the following all real and finite quotient measures are Weil measures from the original ambient and subgroup Haars. At good places the spherical comparison gives Haar mass one to the hyperspecial compact and hence to each of its right cosets.

Take a sufficiently large rational probe \(p\) splitting completely in \(F\) and split in \(E/F\). Select just one place \(v\mid p\) and a split half. Avoid the old marks and the fixed finite set of conductor, level and frame exceptions. In the selected half put \(d_f=\operatorname{diag}(1,\ldots,1,p^{-1})\) in the order with \(f_1\) last. In the other half use its inverse adjoint. Let \(B_f\) have the same values as \(\Phi_T\) with \(d_f\) inserted immediately before \(x\) at \(v\). This is the last-column boundary in the common-bottom Hecke reading. The negative first minuscule row operator transposes to positive minuscule convolution on the placed test by right Haar invariance. Its test-side boundary has coefficient one: at \(d_f\) the image under the last covector must become integral, so the only permitted positive sublattice modulo \(p\) is the kernel of that covector. Its graph is represented by \(d_f^{-1}\) and gives the original value. The support of the positive test convolution is contained in the union of denominator-one overlattice cells. Upper triangular elimination puts the defining residue line in its last nonzero block. The primitive simple links allow the last singleton or a middle line in \(A\). To evaluate the convolution on the original cell, sum over the positive index-\(p\) sublattices. Each surviving middle hyperplane contains \(z_L\) and has \(p^\rho\) graph lifts. They give \(p^\rho\) times the positive smaller-group Hecke operation. Thus the positive test convolution is \(Q_+\Phi_T=B_f(T)+p^\rho\Phi_{C_+T}\), with volume one on the hyperspecial compact, so each right coset has mass one. Whole-double-coset probability divides the full identity by \([r]_p=(p^r-1)/(p-1)\). In the corresponding row expansion the last singleton has \(r-1\) graph coordinates. We use the two-seed identity mass, which has a separate quotient calculation. [Paper V, §2 and the equal-word diagonal][v]

Write \(D_p\) for the identity term of \(B_f,B_f\), with the first slot conjugated. In the unmoved cell it is \(c_u^X\|T\|_C^2\), with \(c_u^X\) the fixed diagonal scalar for the original measures and the original class norm. This is the disintegration over the rational radical, the smaller-group classes and \(S_\infty\backslash G_\infty\): the wave has its prescribed quotient normalization, and averaging its compact type by Schur orthogonality gives the Petersson column metric. At the moved place the \(H\)-compact stays fixed. In the selected half \(S\cap d_f K_v d_f^{-1}\) requires the \(r-1\) outer entries into \(f_1\) to lie in \(pO_v\). The quotient cell volume therefore increases by \(p^{r-1}\). Thus \(D_p=c_u^X p^{r-1}\|T\|_C^2>0\). This argument compares the two integral cells in their original measures.

For \(\lambda+\bar\lambda=0\), put \(b_\lambda=1+\lambda E_{f_1,e_1}\). For \(\lambda\ne0\) it fixes neither \(e_1\) nor its line. An element of \(S\cap b_\lambda S b_\lambda^{-1}\) fixes \(e_1\) and \(e_1+\lambda f_1\), hence fixes \(f_1\). Conversely \(J\) centralizes \(b_\lambda\), so the intersection is exactly \(J\). Its two characters agree. The invariant \(h(e_1,b_\lambda e_1)=\lambda\) distinguishes the rational double classes, and the shared vector \(z_L\) makes the joint framed Gram singular. Define
\[
 I_p(\lambda)=
 \int_{J(F)\backslash G(\mathbb A_F)}
      \overline{B_f(g)}B_f(b_\lambda^{-1}g)\,dg .
\]
With the equal-word prefactor of Paper V, Proposition 2, the term of the two boundary seeds is \(I_p(\lambda)/c_u^X\) and its identity coefficient is \(D_p/c_u^X=p^{r-1}\|T\|_C^2\). Their ratio is \(I_p(\lambda)/D_p\). There is one ordered double class per \(\lambda\). The integral with the absolute value of its integrand will be written \(I_p^{\rm abs}(\lambda)\). For the absolute unfolding one may use the original positive periodization bound of Paper V. On the moved boundary the unique contributing positive coset shows that the convolution of \(|\Phi_T|\) dominates \(|B_f(T)|\). Its periodization is a finite sum of right translates of the original positive periodization, hence belongs to \(L^2\) when the original positive majorant does. [Paper V, Proposition 2][v]

Here is the precise real hypothesis. At each real place choose an operator norm \(Q\) in a fixed unitary Witt frame with involutory Hermitian matrix, so \(Q(g^{-1})=Q(g)\ge1\). Take \(b_G>0\) such that \(Q^{-b_G}\) is integrable on \(G_\sigma\) and \(S_\sigma\). In the fitted period realization assume the wave is the side period of the fixed translated lowest coefficient with a unitary compact action. Assume that coefficient, and its derivatives through order four in a fixed basis for right multiplication, are bounded by \(C Q^{-A_{\rm c}}\). Require
\[
 B:=A_{\rm c}-2b_G>b_G+\max\{r(n+10)+2,\,3n+9\},
 \qquad n=r-2 .
\tag{H}
\]
The quotient wave and derivative bounds of §2 with the same exponents at each real place also suffice, including the undifferentiated bound with exponent \(B\) in §13. Section 19 proves (H) for a fixed numerical Paper V packet in its original quotient measures. It uses the prescribed nonzero reproduced wave and the signed weight gaps quantified there. For other real data the theorem below applies whenever (H) holds. Paper III's height comparison requires a bound on the common arithmetic row. [Paper V, §3, release inputs after (6)][v] · [Paper III][iii]

**Theorem.** Choose a fixed positive integer \(M_{\rm ar}\) imposing the placed compact kernel conditions of §6. For
\[
 \xi\in\mathfrak p_v^{-1},\quad \operatorname{ord}_v\xi=-1,\qquad
 \lambda=M_{\rm ar}\sqrt{-D}\,\xi,\qquad \mathfrak a=(\xi)\mathfrak p_v ,
\]
the following bounds hold at the fixed data.

1. For a continuous nonzero fitted evaluation, there are balanced \(\xi_p\) with all \(|\sigma(\xi_p)|\ll_F p^{-1/f}\) and \(N\mathfrak a\ll_F1\). For these parameters \(I_p^{\rm abs}(\lambda_p)\gg D_p\). The lower bound uses a compact patch. Finiteness of the absolute integral follows under (H) or the corresponding direct integrability assumption.
2. Under (H) there is \(\kappa>0\), which may be taken at most \(1/2\), such that \(|I_p(\lambda_p)|\ll D_p p^{-\kappa}\). For \(\rho=1\) one can take \(\kappa=1/2\).
3. Under (H), with the same \(\kappa\), for \(1\le X\le p\) and every \(\varepsilon>0\),
\[
 \frac{1}{D_p}\sum_{\substack{\xi\in\mathfrak p_v^{-1},\ \operatorname{ord}_v\xi=-1\\
                                N((\xi)\mathfrak p_v)\le X}}
      |I_p(M_{\rm ar}\sqrt{-D}\,\xi)|
 \ll_{\varepsilon} p^{-\kappa}X^{r-2+\kappa+\varepsilon}
                     (1+\log p)^{f-1}.
\tag{1}
\]
The sum uses every unit multiple of each permitted generator. In particular it tends to zero for fixed \(X\) and for \(X=p^c\) with \(0<c<\kappa/(r-2+\kappa)\).

Sections 9–12 treat good split depth one. Equation (11) computes the complete signed local operator. On the standard definite smaller group with the weights specified in §10, and under (H), the sum of moduli of the signed terms over all good split prime numerators is \(O(D_p/\log p)\), including every generator. Section 12 extends the estimate to squarefree numerators with a cap on the number of factors and gives an absolute lower bound on a fixed prime band. Section 13 treats the far upper tail for arbitrary numerator ideals.

Sections 14–18 treat good split depth two when the inner flag is nonempty, \(d=\rho-1\ge1\). Equation (32) gives the full signed operator on the original smaller-group column. Under the standard host and weight assumptions of §10 its norm is \(O(q^{2n})\), with \(n=r-2\). Under (H) the prime-square sum in identity units is \(O(p^{-\kappa}(1+\log p)^{f-1})\) for the exponent \(0<\kappa<1/2\) in (7). If (7) holds with \(\kappa=1/2\) at every real place for this same nonempty inner flag, the bound is \(O(p^{-1/2}(1+\log p)^{f-1}(1+\log\log(3p)))\). On a fixed norm band comparable to \(p\) it is \(O(p^{-1/2}/\log p)\). The cubefree sum is \(O((1+\log\log p)^{J_*-1}/\log p)\) for at most \(J_*\ge1\) simple factors, and \(O((\log p)^{-1/2})\) for at most \(\lfloor\beta\log\log p\rfloor\) simple factors for some fixed \(\beta>0\). Both estimates allow all squared factors and all generators. The host, column, weights and old tests are fixed before \(p\) varies.

Sections 20–21 give the exact signed ratio (44) in the ambient pairing before the arithmetic row projection. At an ordinary comparison prime the placed first-vector and dual-row congruences force depth at least one. At depth one the signed local seed operation is the identity with the original integral outer mass, also in the common right pullback to the native row. With the physical numerator \(\lambda=gM\sqrt{-D}\,\xi\) at that depth, the real reference frame gives the effective probe \(p_{\rm eff}=p(T/g^{2\rho+1})^f/(M\sqrt D)^f\) in (53). For the ordinary moved pair §21 gives \(D=d\), \(M=(Bqd)^{2\rho}\) and \(\log(p_{\rm eff}/p)=(1+o(1))fm\log b\). The analytic sums have fixed-packet constants and the stated spherical hypotheses.

## 2. The real cell and the fixed wedges

Work at one real place. Write \(V=\mathbb C e_1\oplus V_0\oplus\mathbb C f_1\), and take an orthonormal Euclidean frame in which the middle Hermitian matrix \(H_0\) is a self-adjoint involution. Normalize \(z_L\) by a fixed scalar in this calculation. Let \(d=\rho-1\), and denote the middle coordinates by \(w=(x,a,z,y')\), with \(d\) dual pairs \(x,y'\), definite part \(a\in\mathbb C^k\), and distinguished coordinate \(z\). The measure change from the fixed physical frame is a fixed density. The original \(U\)-Haar is a fixed constant times \(dv\,dt\) on
\[
 u(v,b)=\begin{pmatrix}1&-v^*H_0&b\\0&I&v\\0&0&1\end{pmatrix},
 \qquad b=-h_0(v,v)/2+it,\qquad h_0(v,v)=v^*H_0v .
\]
The outer character is \(\exp(i\Re L(v))\) for a complex linear form \(L\). Up to a nonzero fixed multiple this is the first dual coordinate \(y'_1(v)\) when \(d>0\), and the distinguished coordinate when \(d=0\).

Put \(s=|\lambda|^{1/2}\), \(\gamma=\lambda/s^2=i\epsilon\), \(\epsilon=\pm1\), \(v_0=sv\), \(b_0=s^2b\), \(t_0=s^2t\), and \(\delta=1-\gamma b_0\). The Haar factor is \(s^{-2(r-1)}\). For \(\delta\ne0\) direct multiplication gives
\[
 b_\lambda^{-1}u(v,b)=u(v/\delta,b/\delta)F_s,\quad
 F_s=\begin{pmatrix}
   1/\bar\delta&0&0\\
   \gamma s v_0/\delta&M&0\\
   -\gamma s^2&\gamma s v_0^*H_0&\delta
 \end{pmatrix},\qquad M=1-\gamma v_0v_0^*H_0/\delta .
\]
The omitted divisor lies over \(t_0=-\epsilon\). In the quotient \(J_\sigma\backslash G_\sigma\), use \(uy\) over \(y\in S_\sigma\backslash G_\sigma\). The scaled integrand is
\[
 e^{\,i\Re[L(v_0)(\delta^{-1}-1)]/s}\ \overline{W(y)}\otimes W(F_s y).
\]
Write \(\delta=Re^{i\theta}\), \(\zeta=\sqrt R\,e^{i\alpha}\), and \(v_0=\zeta w\). Then
\[
 h_0(w,w)=2\epsilon\sin\theta,\qquad
 M^{-1}=1+cwb,\quad c=\gamma e^{i\theta},\quad b=w^*H_0,\qquad
 \Phi=\Re(\overline{L(w)}e^{i\theta}/\zeta-L(w)\zeta).
\]
Here \(b\) in the middle formula is a row, and \(\Phi\) is the phase numerator. The coarea expression for \(dv_0\,dt_0\) is
\[
 2R^n\,dR\,d\alpha\,d\theta\,dw\,
                 \delta_{\rm D}(h_0(w,w)-2\epsilon\sin\theta),
\]
with independent \(\alpha\) of mass one and \(\delta_{\rm D}\) the Dirac density. Indeed \(dt_0=|d\Re\delta|\), the polar Jacobian is \(R\), the middle Jacobian is \(R^n\), and the constraint contributes \(2/R\). Averaging over an independent \(\alpha\) is valid by scalar rotation of \(w\).

Let \(u_i=e_{i+1}\) for \(1\le i\le d\), \(u_{d+1}=z_L\), \(\eta_j=u_1\wedge\cdots\wedge u_j\), and \(\eta_0=1\). The subgroup \(S\) fixes the vectors \(e_1\wedge\eta_j\) in the corresponding exterior powers. The action on each flag mark is a shear by previous marks, and the action on \(z_L\) adds a vector in the isotropic flag. Put \(\Omega_j=(\bigwedge^j M^{-1})\eta_j\). The unitary inverse formula gives
\[
 F_s^{-1}e_1=(\bar\delta,-\gamma s v_0,\gamma s^2)^t,\qquad
 \operatorname{pr}_{e_1\wedge\bigwedge^j V_0}
   \big((\bigwedge^{j+1}F_s^{-1})(e_1\wedge\eta_j)\big)
       =\bar\delta\,e_1\wedge\Omega_j .
\tag{2}
\]
In fact the inverse on a middle vector has top coordinate zero and middle block \(M^{-1}\).

Define \(\Lambda(g)=\inf_{\sigma_0\in S}Q(\sigma_0g)\). A measurable representative with \(Q(y)\le2\Lambda(y)\) can be chosen from a local measurable section by using a countable dense set in \(S\) and the first acceptable translate. Write \(Y=\Lambda(y)\). Weil disintegration over any fixed compact positive-Haar patch in \(S\), at these representatives, gives \(\int Y^{-b_G}d\nu(y)<\infty\) since \(Q^{-b_G}\) is integrable on the ambient group. To periodize the derivative bounds in (H), choose a representative \(z_0\) with \(Q(z_0)\le2\Lambda(z)\). The two inequalities \(Q(\sigma_0 z_0)\ge\Lambda(z)\) and \(Q(\sigma_0)\le Q(\sigma_0 z_0)Q(z_0)\) bound the period of \(Q^{-A_{\rm c}}\) by \(C\Lambda(z)^{-A_{\rm c}+2b_G}\int_S Q^{-b_G}\). The equivariance is unitary and commutes with right differentiation. This proves the bounds \(C\Lambda(z)^{-B}\) for \(W\) and the stated derivatives.

For a dyadic annulus \(R\asymp R_0\) set
\[
 H_s=1+R_0+s\sqrt{R_0}|w|+s^2+R_0\max_{0\le j\le d+1}\|\Omega_j\|.
\]
For any fixed wedge \(\omega=e_1\wedge\eta_j\), its image under the inverse exterior power of \(F_s\) equals its image under \(y(\sigma_0 F_sy)^{-1}\) in that exterior power. Taking the infimum over \(\sigma_0\) in (2) gives \(H_s\ll [Y\Lambda(F_s y)]^r\). In particular the central entry \(\gamma s^2\) is controlled everywhere on the cell.

On \(H_s\le H_{\rm sh}\) put \(T_0=C H_{\rm sh}/R_0\ge1\), with \(C\) fixed. In the middle order with \(x_1,\ldots,x_d\) first, expansion of the rank-one change gives
\[
 |x_i b_i|,\ |z|^2\ll T_0,\qquad
 |w_\ell b_i|\ll T_0
 \quad(i\le d,\ \ell\text{ outside the first }i\text{ isotropic coordinates}).
\tag{3}
\]
The principal wedge coefficient at step \(i\) is \(1+c\sum_{j\le i}x_jb_j\), with the \(z_L\) term appended at the distinguished step. Subtraction gives the first bounds. Replacing the last row of the \(i\)-th prefix by row \(\ell\) gives \(\pm cw_\ell b_i\). Since \(b_i=\overline{y_i'}\), taking the dual row bounds \(|y'|\ll\sqrt{T_0}\). Now the quadratic constraint and definiteness of \(A\) imply \(|a|+|z|\ll\sqrt{T_0}\).

The coarea mass in \((w,\theta,\alpha)\) on this shell is at most
\[
 C T_0^{n-1}\big(1+\log(2+H_{\rm sh}/(s\sqrt{R_0}))\big)^d .
\tag{4}
\]
For the proof, place each \(\max(\sqrt{T_0},|x_i|)\) in a dyadic range of size \(X_i\). The two complex coordinates \(x_i,y'_i\) have total volume \(O(T_0^2)\) since \(|y'_i|\ll T_0/X_i\). The other coordinates have volume \(O(T_0^{k+1})\). If some \(|x_i|\ge\sqrt{T_0}\), solve the constraint in the real component of \(y'_i\) parallel to \(x_i\). In the rescaled disk of radius \(O(T_0/X_i)\) its derivative has size comparable to \(T_0\). If all \(|x_i|\le\sqrt{T_0}\), rescale the entire ball by \(\sqrt{T_0}\). The coarea density of the Hermitian quadratic on a bounded ball is bounded uniformly at the resulting levels. Indeed in each nonempty sign space the squared radius has density proportional to a nonnegative integral power of the squared radius. Integration of one or two such densities against the linear Dirac constraint is uniformly bounded. The bound on \(s\sqrt{R_0}|w|\) counts the dyadic ranges. This proves (4) also for \(d=0\).

An example shows the role of (2). For \(d>0\) take a negative unit \(z_L\), \(w=W_0u_d+z_L\), \(R=1\), \(\epsilon=1\), \(\theta=-\pi/6\) and \(s=W_0^{-1}\), with \(W_0>0\) tending to infinity. Since \(u_d=e_\rho\), the row \(w^*H_0\) is \(W_0 f_\rho^*-z_L^*\), where the stars on these basis vectors denote Euclidean coordinate rows. Thus \(M^{-1}=1+cw(W_0 f_\rho^*-z_L^*)\). On \((e_\rho,z_L,f_\rho)\) it is upper triangular with diagonal \((1,1-c,1)\), and it acts as the identity on the other coordinates. Here \(|1-c|=1\). Write \(M^{-1}=D_0 n_0\) with \(D_0\) its unitary diagonal and \(n_0=D_0^{-1}M^{-1}\). The latter is unitary upper unitriangular and belongs to the inner radical in \(J\). Therefore the factor \(n_0^{-1}\) in \(M=n_0^{-1}D_0^{-1}\) can be removed on the left. The opposite outer factor is bounded because \(s|w|=O(1)\). Thus \(F_s\) has bounded representatives modulo \(S\) although \(w\) is unbounded and \(M^{-1}z_L\) has a large earlier isotropic component. The corresponding oriented wedge absorbs this component.

## 3. Absolute bounds and the two small-parameter ranges

Use smooth dyadic annuli in \(R\) with bounded rescaled derivatives and measurable dyadic shells \(H_s\asymp H_{\rm sh}\) defined using \(R_0\). Put \(P_*=r(n+10)\). The two wave norms have product at most
\[
 C Y^{-B+P_*}H_{\rm sh}^{-P_*/r}.
\]
This follows by spending \(P_*\) powers of decay on the second wave and using the bound on \(H_s\). On including the radial factor in the coarea measure, (4) contributes
\[
 C R_0^2 H_{\rm sh}^{n-1}
        (1+\log(2+H_{\rm sh}/(s\sqrt{R_0})))^d.
\]
The \(y\)-moment is finite by (H). For \(s\ge1\) one may replace \(s\) inside the logarithm by 1. Summing \(R_0\ll H_{\rm sh}\) costs at most \(C H_{\rm sh}^2(1+\log H_{\rm sh})^d\) in the radial and logarithmic factors. To see this for \(R_0\le1\), sum \(R_0^2\) against the polynomial in \(|\log R_0|\). For \(R_0>1\) use the geometric sum up to \(O(H_{\rm sh})\). Since \(H_{\rm sh}\ge s^2\) up to the fixed shell convention, the remaining sum is bounded by \(C\sum_{H_{\rm sh}\gg s^2} H_{\rm sh}^{-9}(1+\log H_{\rm sh})^d\ll s^{-16}\). Restoring the Haar factor gives the full absolute bound \(C|\lambda|^{-(r-1)-8}\) for \(|\lambda|\ge1\).

For \(0<s<1\), the same sum converges with a factor \(C(1+|\log s|)^d\). For any sufficiently small \(\eta>0\), the union \(R_0<s^\eta\), \(H_{\rm sh}>s^{-\eta}\), \(Y>s^{-\eta}\) or \(\Lambda(F_sy)>s^{-\eta}\) has absolute mass \(O(s^\eta(1+|\log s|)^d)\) in scaled variables. In the first range reserve one power of \(R_0\) at zero, in the second reserve \(H_{\rm sh}^{-1}\), and in the last two reserve a power of decay of the appropriate wave. The inequalities in (H) allow all four estimates. This establishes absolute convergence and justifies the partitions and subsequent circle averaging.

The lower triangular factorization can be written
\[
 F_s=\operatorname{diag}(1/\bar\delta,M,\delta)\,
 \bar u,\qquad
 \bar u=\begin{pmatrix}1&0&0\\
 X_0&I&0\\ C_0&-X_0^*H_0&1\end{pmatrix},
 \quad X_0=\gamma s v_0/\bar\delta,\quad C_0=-\gamma s^2/\delta .
\]
If \(m(M)=\inf_{j\in J}Q(jM)\), then
\(m(M)\ll Q(\bar u^{-1})Y\Lambda(F_s y)\). Indeed the middle diagonal block of \(\sigma_0F_s\bar u^{-1}\) for \(\sigma_0=u j\) is \(jM\). On the retained annuli \(Q(\bar u^{\pm1})\ll (1+H_{\rm sh}/R_0)^2\). We may impose \(m(M)\le C s^{-6\eta}\) by the preceding tail bound, and impose this condition in place of the cutoff on \(\Lambda(F_s y)\). The resulting cutoffs are constant in \((R,\alpha)\) within each annulus. They also respect simultaneous diagonal unitary rotations of the middle dual pairs and distinguished line, which normalize \(J\).

**Bounded middle coordinates.** Fix a small \(a_0>0\) and take \(|w|\le s^{-a_0}\). On a dyadic annulus integrate in \(\ell=\log(R/R_0)\) and \(\alpha\). For \(A_0=L(w)\ne0\) the phase is the real part of \(\bar A_0 e^{i\theta}/\zeta-A_0\zeta\). Away from \(R=1\) its gradient is bounded below by a constant times \(|A_0|\max(\sqrt{R_0},1/\sqrt{R_0})\), by the reverse triangle inequality on its complex logarithmic derivative. On the bounded annuli meeting \(R=1\) it has two uniformly nondegenerate saddles after division by \(|A_0|\). The integration bound relative to the amplitude's \(C^2\) norm is
\[
 C\min\!\left(1,\frac{s}{|A_0|}\min(\sqrt{R_0},1/\sqrt{R_0})\right).
\tag{5}
\]
For completeness, outside the critical neighborhoods integrate by parts along the gradient divided by its squared length. Near them write \(\zeta=e^{i(\theta/2-\arg A_0)}\zeta'\) and use the holomorphic function \((\zeta')^{-1}-\zeta'\), with critical points \(\pm i\). At either point its difference from the critical value is the square of a holomorphic coordinate, by taking a square root of its nonzero quadratic factor. Multiplying that coordinate by \(e^{i\theta/4}\) makes the real phase \(X^2-Y^2\) plus a constant. The local changes and their inverse derivatives are uniformly bounded. Each one-dimensional quadratic integral is \(O(t^{-1/2})\) times a \(C^1\) norm for \(t=|A_0|/s\ge1\), by separating \(|X|\le t^{-1/2}\) and integrating by parts outside. Applying this in both coordinates gives (5). Tensor amplitudes obey the same estimates by differentiation and the triangle inequality.

Keep \(R_0^{n+1}\) outside the amplitude norm. Differentiating the displayed group matrices, then using the right derivative bounds and \(Q(y)\le2Y\), costs a fixed polynomial in \(1+|w|,R_0+R_0^{-1},Y\) times \(Y^{-b_G}\). In addition
\[
 \int_{|w|\le V} (1+|L(w)|^{-1})
    \,\delta_{\rm D}(h_0(w,w)-2\epsilon\sin\theta)\,dw\,d\theta
 \ll (1+V)^C.
\]
To verify this, where \(|h_0(w,w)|\le1\) integrate \(\theta\) with bounded density and use planar integrability of the inverse modulus. Where \(|h_0(w,w)|>1\) and \(|L(w)|\ge c/V\), bound the inverse modulus by \(V/c\) and use polar coordinates in \(w\); the derivative in the log radius is \(2h_0(w,w)\). On the remaining set use the complementary complex line and polar coordinates in \(\ker L\). The log radial derivative in \(\ker L\) is \(2h_0(w,w)+O(V|L(w)|)\), bounded away from zero for small fixed \(c\). There are at most two roots along any ray, and the remaining planar inverse-modulus integral is finite. When \(\ker L=0\) this last set is empty for sufficiently small \(c\). Thus (5) gives \(O(s^{1-C_1 a_0-C_2\eta}(1+|\log s|)^C)\) after integration. The constants in the exponents depend only on fixed dimensions and derivative orders.

**Large middle coordinates.** Suppose \(d>0\) and \(|w|>s^{-a_0}\). For \(\eta\) small compared with \(a_0\), this range is empty when \(d=0\) by (3). Write \(B_0=M^{-1}=b_{\rm mid}n_0\), where \(n_0\) is in the inner radical and \(b_{\rm mid}=k_0\ell_0\) is the product of a Euclidean-unitary isometry and a block diagonal Levi element. Such a decomposition is obtained by sending the isotropic flag of \(B_0\) back to the standard one by a compact isometry. To see compact transitivity, an isotropic orthonormal frame projects into both Hermitian sign spaces as an orthogonal frame with all lengths \(1/\sqrt{2}\). Separate unitary transformations of these sign spaces identify the projections with those of the standard frame. The intersection of the compact group and the flag parabolic lies in its block diagonal Levi, by ordinary orthogonality in the physical frame. Hence \(b_{\rm mid},n_0\) are unique and are covariant under conjugation by the diagonal rotations that preserve the flag. A right \(J\)-translate of \(B_0\) with norm \(\ll m(M)\) has the same residual factor up to a right compact block. Its diagonal blocks after the compact change give \(Q(b_{\rm mid})\ll m(M)\). Also \(\Omega_i\) for \(i\le d\) is the image of \(\eta_i\) by \(b_{\rm mid}\), because \(n_0\) fixes that wedge. Thus both \(\|\Omega_i\|\) and its reciprocal are bounded by \(C s^{-C'\eta}\).

Extract \(n_0^{-1}\) on the left in \(F_s\) using the character of the second wave. This leaves an amplitude evaluated at \(\operatorname{diag}(1/\bar\delta,b_{\rm mid}^{-1},\delta)\bar u\,y\). The extra phase is the inner character on \(n_0^{-1}\). Its simple entries are the negatives of those of \(n_0\), including the endpoint entry from \(z_L\).

Define suffix sizes
\[
 Z_i=\max(\sqrt{T_0},|x_i|,\ldots,|x_d|),\qquad
 Z_{d+1}=\sqrt{T_0}.
\]
Here one takes \(T_0=C H_{\rm sh}/R_0\) on the retained shell. Choose \(j\) at the largest ratio \(Z_j/Z_{j+1}\), using the smallest such index if tied. By (3), \(Z_1\gg |w|>s^{-a_0}\), while \(Z_{d+1}\ll s^{-\eta}\). Since the product of the ratios is \(Z_1/Z_{d+1}\), for small \(\eta/a_0\) there is a gap \(Z_j/Z_{j+1}\gg s^{-a_0/(2d)}\). In particular \(|x_j|=Z_j\). All coordinates outside the first \(j\) isotropic coordinates have size \(O(Z_{j+1})\), and (3) gives \(|b_i|\ll T_0/|x_j|\) for \(i\le j\), including \(i=j\) by the principal coefficient bound. With \(D_j=1+c\sum_{i\le j}x_i b_i\) the wedge expansion yields
\[
 \|\Omega_j-D_j\eta_j\|\ll T_0Z_{j+1}/Z_j.
\]
There are only single replacements in this expansion. The lower bound on \(\|\Omega_j\|\) forces \(|D_j|\gg s^{C\eta}\) after reducing \(\eta/a_0\).

Let \(P\) be Euclidean projection orthogonal to the span of \(B_0 u_1,\ldots,B_0u_{j-1}\). Orthogonal elimination gives the exact entry
\[
 \begin{split}
 (n_0)_{j,j+1}
   &=\frac{(P B_0u_j)^*P u_{j+1}
      +c b_{j+1}(P B_0u_j)^*P w}{\|P B_0u_j\|^2},\\
 (P B_0u_j)^*P w
   &=\frac{\overline{D_j}x_j+\bar c\,\bar b_j\|w_{>j}\|^2}
           {\|\Omega_{j-1}\|^2}.
 \end{split}
\tag{6}
\]
For the first equality the residual \(j\)-th column is \(P B_0u_j\), orthogonal to the residual column for \(u_{j+1}\), including when the latter is in the middle block. Project \(B_0u_{j+1}=u_{j+1}+cw b_{j+1}\) onto it. For the second equality take the inner product of \(\Omega_j\) with \(\Omega_{j-1}\wedge w=\eta_{j-1}\wedge w\). The Gram determinant of the first \(j-1\) columns is \(\|\Omega_{j-1}\|^2\). In this inner product only the principal term and the replacements of the last row contribute. The error term in the numerator of the second identity is \(O(T_0|x_j|(Z_{j+1}/Z_j)^2)\). It follows that the term multiplied by \(b_{j+1}\) in the first identity has a coefficient of size at least \(c_1 |x_j|s^{C\eta}\). The other term is \(O(s^{-C\eta})\), by the upper and lower bounds on \(\|\Omega_j\|/\|\Omega_{j-1}\|\).

Put \(\beta=a_0/(8d)\). The set \(|b_{j+1}|<s^\beta/Z_{j+1}\) gains \(O(s^{2\beta})\) in (4). Indeed use \(x_j\) for the coarea chart and bound the independent complex coordinate \(y'_{j+1}\), or \(z\) if \(j=d\), in its smaller disk. Its radius relative to the radius used in (4) is at most \(C s^\beta\). The coarea derivative in \(y'_j\) is unaffected. Sum over the finitely many choices of \(j\). Absolute integration over this set gives a positive power of \(s\).

On the complement, the gap and (6) imply \(|(n_0)_{j,j+1}|\gg s^{-2\beta}\) for sufficiently small \(\eta/a_0\). Rotate both coordinates of each dual pair of index \(>j\) and the distinguished line by the same unit scalar. Fix the first \(j\) pairs and the definite block. This is a Hermitian and Euclidean isometry preserving the coarea constraint, all retained cutoffs and \(L(w)\). In the inner character it rotates precisely the link \((j,j+1)\), up to an inverse scalar, with \(u_{d+1}=z_L\) at the last link. All other simple links keep their values. Conjugation covariance shows that the residual factor and \(\bar u\) undergo bounded-factor angular differentiation, even if the original \(M\) is large. The first two angular derivatives of the residual amplitude are at most \(C Y^{-b_G}s^{-C'\eta}\), by (H) and the polynomial bounds on the retained factors. Averaging in this rotation gains \(O(s^\beta)\) relative to this derivative bound. For the phase \(\Re(qe^{i\varphi})\) with \(|q|\gg s^{-2\beta}\), integrate directly within \(|q|^{-1/2}\) of its two critical points and integrate by parts on the complement, giving \(O(|q|^{-1/2})\). The angular average is valid on the entire retained part because the constraint and its density are rotation invariant. The remaining sum of (4) over retained annuli and shells costs at most \(s^{-C''\eta}(1+|\log s|)^C\).

Choose \(a_0\) so small that \(C_1a_0<1/4\), and then \(\eta\) so small that every loss proportional to \(\eta\) is below half its corresponding gain. These choices also ensure the strict gap comparisons in (6). Absorb logarithms by reducing the resulting exponent. The bounds obtained by the two integrations hold after taking the norm of the signed \(U\)-integral for each \(y\) and integrating over \(y\). Together with the large-\(s\) absolute estimate they give, for some \(0<\kappa\le1/2\),
\[
 \int_{S_\sigma\backslash G_\sigma}
 \left\|\int_{U_\sigma}\overline{W(uy)}
                \otimes W(b_\lambda^{-1}uy)\,du\right\|d\nu(y)
 \ll |\lambda|^{-(r-1)}\min(1,|\lambda|^\kappa).
\tag{7}
\]
For \(|\lambda|\ge1\) the stronger absolute bound of this section applies. All local estimates are for both signs of \(\lambda/i\).

## 4. The exponent for one isotropic line

When \(\rho=1\), the inner radical is trivial and \(V_0=\mathbb C z_L\oplus A\). Here (2) directly controls \(\sqrt R\,|w|\). Indeed for large \(|w|\), definiteness and the quadratic constraint give \(|h_0(w,z_L)|\gg |w|\). Thus \(\|M^{-1}z_L\|\gg |w|^2\) by the rank-one formula. The first inverse column covers bounded \(|w|\). On \(R\asymp R_0\) it follows that
\[
 D_0=1+R_0+\sqrt{R_0}|w|+s\sqrt{R_0}|w|+s^2
 \ll Y\Lambda(F_s y).
\]
The square root of the wedge bound is sufficient for the term \(\sqrt{R_0}|w|\).

Use the same \((\ell,\alpha)\) variables as in (5), without truncating in \(w\) or \(\Lambda\). The first two right logarithmic derivatives in these variables cost \(O(1+s|w|/\sqrt R+s^2/R)\) per derivative. In detail, the diagonal factor has logarithmic derivative \(\operatorname{diag}(-1,0,1)\) in \(\ell\), and zero in \(\alpha\). Conjugation by \(\bar u\) adds terms linear in \(X_0\) and a central term involving \(C_0-\bar C_0\). The derivatives of \(\bar u\) itself involve \(\partial X_0,\partial C_0\) and \(h_0(X_0,\partial X_0)\). Every \(X_0\) derivative is a fixed scalar times \(X_0\), and its Hermitian square is \(2\epsilon\sin\theta\,s^2/R\). The same entry bounds hold when differentiating the logarithmic derivatives once more. Conjugating by \(y^{-1}\) costs \(O(Y^2)\) per derivative. Including the rescaled radial density and smooth cutoff, the amplitude's \(C^2\) norm, with \(R_0^{n+1}\) outside, is bounded by
\[
 C Y^{-B+4}(1+R_0^{-2})D_0^2
       \min\big(1,(C Y/D_0)^B\big).
\]
For the \(C^0\) bound one can omit \(1+R_0^{-2}\); the remaining bound follows from the wave estimate and \(Y,D_0\ge1\). Use \(3n+5\) powers from the minimum. Since \(D_0\ge1+R_0\) and \(D_0^2\ge1+R_0|w|^2\), the bound becomes
\[
 C Y^{-B+3n+9}(1+R_0^{-2})(1+R_0)^{-n-3}(1+R_0|w|^2)^{-n},
\]
again with the improvement for \(C^0\). The \(y\)-weight is integrable by (H).

For \(j=0,1\), let \(I_j(R_0)\) be the joint coarea integral in \(w,\theta\) of \(|L(w)|^{-j}(1+R_0|w|^2)^{-n}\). For \(R_0\le1\) it is \(O(R_0^{-(n-1-j/2)})\) if \(n\ge2\), and \(O(1)\) if \(n=1\). To check this, let \(u\) be the complex coordinate on \(z_L\), so \(|L(w)|\asymp |u|\). For \(n\ge2\) integrate the squared radius of \(A\) against the Dirac constraint. Its density is proportional to the \((n-2)\)-th power of that radius squared, which is \(O((1+|u|^2)^{n-2})\) on the constraint. The \(u\)-radial integral on \(|u|\le1\) is bounded and the remainder is bounded by the integral of \(v^{2n-3-j}(1+R_0v^2)^{-n}\,dv\) for \(v\ge1\). Rescaling proves the claimed power. For \(n=1\), the density in \(\theta\) is bounded by \(C|\sin\theta|^{-j/2}\), which is integrable. For \(R_0\ge1\) the moments are at most \(I_j(1)\).

Combining the \(C^2\) bound with (5) gives the signed bound per annulus in scaled variables
\[
 C s R_0^{n+1}(1+R_0^{-2})(1+R_0)^{-n-3}
             \min(\sqrt{R_0},1/\sqrt{R_0}) I_1(R_0).
\]
It is \(O(sR_0)\) at \(R_0\le1\) for \(n\ge2\), \(O(sR_0^{1/2})\) there for \(n=1\), and \(O(sR_0^{-5/2})\) at \(R_0\ge1\). The absolute bound uses the \(C^0\) estimate and \(I_0\), giving summable \(O(R_0^2)\) and \(O(R_0^{-2})\) at the two ends. After restoring the original Haar factor these bounds give (7) with \(\kappa=1/2\). This endpoint is geometric. In the common-bottom parameters it corresponds to \(m=4\), since \(\rho=m/2-1\).

## 5. Finite orbital comparisons

At a good split place write \(O\) for the DVR, \(q\) for its residue cardinality, \(K=\mathrm{GL}_r(O)\) in the selected half and \(U_0=U\cap K\). Put \(J_0=J\cap K\). All fixed placements there are integral. For \(g\) in the first seed support, the local domain modulo \(J\) is represented by \(uK\) away from the probe and \(d_f uK\) at the probe. At the probe this uses that \(d_f\) normalizes \(S\) and centralizes \(J\). The Weil integral is compact averaging followed by \(U\)-integration, normalized locally by \(\operatorname{vol}(U_0)=1\); the compact comparison in the ambient Haar is \(\operatorname{vol}(K)/\operatorname{vol}(J_0)\). This formula follows by applying Weil integration first to \(S=U\rtimes J\) and then to \(S\backslash SK\). In particular counting right \(U_0\)-cosets gives the quotient weights even if \(J_0\)-conjugation identifies some of those cosets.

Write \(u=\bigl(\begin{smallmatrix}1&x&z\\0&I_n&y\\0&0&1\end{smallmatrix}\bigr)\), with independent row \(x\), column \(y\) and central coordinate \(z\) in the split half. Use the local parameter \(\eta=\lambda\) away from the probe and \(\eta=p\lambda\) at the probe, since \(d_f^{-1}b_\lambda d_f=b_{p\lambda}\) in the selected half. The last row of \(b_\eta^{-1}u\) and its first inverse column are
\[
 (-\eta,-\eta x,1-\eta z),\qquad
 (1+\eta(xy-z),-\eta y,\eta)^t .
\tag{8}
\]
They must be integral and primitive for membership in \(SK\), since \(S\) fixes \(e_1\) and the last covector. When \(t=\operatorname{ord}(\eta)=0\), (8) forces \(u\in U_0\), and this suffices since \(b_\eta\in K\). Hence the whole intersection at the probe for the one-denominator family is \(Jd_f K\), of exactly the unit compact comparison mass. Both original finite phases agree there, as can be read at \(u=1\), with compatible right compact character trivial. The conjugation \(d_f u d_f^{-1}\) scales the original \(y\)-link by \(p\), so using the physical character still gives a trivial phase on the accepted compact. Relative to \(D_p\), the probe ratio is \(p^{-(r-1)}\).

For comparison, in the original cell use the first vector \(e_1\) in both split halves, and in the moved cell use \(e_1\) and \(pe_1\), respectively. In either case applying the inverse placement to the normalized vector gives the original integral mark. If two cells meet on a relative class, the cross pairing of these normalized first vectors is integral in both components, because the two normalized vectors lie in a single self-dual lattice after the support equations. For \(b_\lambda\) with a one-place denominator, \(\lambda\) has valuation \(-1\) in both components of the original pairing. Only the moved pair clears both denominators, since each component of the Hermitian product pairs opposite halves. This class has zero support on the two unmoved seeds and on either mixed pair. For an integral nonzero \(\xi\), there is no such obstruction. At the probe for the moved pair one uses depth \(\operatorname{ord}_v(p\lambda)\), and away from the probe one uses depth \(\operatorname{ord}_w\lambda\) at each good place, with unit compact comparison at depth zero. The identity \(\lambda=0\) is a separate term with stabilizer \(S\) and mass \(D_p\).

At positive split depth, (8) implies \(x,y,z\in\eta^{-1}O\) and \(XY=0\bmod \eta\) for \(X=\eta x,\ Y=\eta y\). Right multiplication by \(U_0\) adds integral values to \(x,y\), with a central shear \(xb\) when \(b\) is added to \(y\). Fix lifts for \(\bar X,\bar Y\). Reduce the horizontal entries to these lifts by right \(U(O)\)-translation, carrying along the central shear, and then read \(\bar Z=\eta z\bmod\eta\). This parametrizes the candidate cosets. If \(X\) has common divisibility \(\pi^s\) modulo \(\eta O\), including \(s=t\) for \(X=0\), there are at most \(q^{n(t-s)}\) choices of \(X\), \(q^{nt-t+s}\) of \(Y\), and \(q^t\) of \(Z\). The sum is bounded by \(2q^{2nt}\) if \(n\ge2\), and by \((t+1)q^{2t}\) if \(n=1\).

The full operator on the second column can be computed in these residue representatives. Test both primitive conditions in (8), extend the first inverse column to an integral basis of the kernel of the last row, and append a vector on which that row is one. These extensions exist over a DVR because the two vectors are primitive and annihilate one another. Right multiplication by the resulting compact matrix leaves a block upper triangular matrix with outer diagonal entries both one. Remove its outer radical and repeat the test on the next pair in the middle matrix. In the final block require that its lattice \(\mathcal L\) contain \(z_L\) and have integral projection under the \(z_L\)-coordinate. This is exactly \(\mathcal L=(\mathcal L\cap A)\oplus O z_L\). This procedure tests membership in \(SK\) and yields \(b_\eta^{-1}u=n_u h_u k_u\) on success. Each accepted term has the actual phase \(\overline{\psi(u)}\psi(n_u)\) and changes the second smaller-group argument from \(h\) to \(hh_u\). The compact character is trivial at a good place. Changing right coset representative preserves the value, and the common \(J\)-radical character cancels in the two slots. This computation also covers nonunit pivots.

One can see finite cancellation already in the union where \(x\) or \(y\) is integral. For \(y\) integral, set \(y=0\) by the right compact translation. Put \(\delta=1-\eta z\), which must be a unit. Multiplication shows that \(b_\eta^{-1}u\) factors as \(u(x/\delta,0,z/\delta)\) times an integral isomorphism with middle block identity, outer diagonal \((\delta^{-1},\delta)\) and bottom row \((-\eta,-\eta x,\delta)\). Thus at fixed \(\delta\) the sum over \(X\) of the signed character is
\(\sum_X\psi_0((\delta^{-1}-1)\ell(X)/\eta)\), where \(\ell\) is the primitive row link and \(\psi_0\) has conductor \(O\). The additive pairing modulo \(\eta\) is perfect and \(\ell\) is onto, so the sum is \(q^{nt}\) if \(\delta=1\bmod\eta\) and zero otherwise. For \(x\) integral, set \(x=0\) and use the primitive column link and the same calculation. The intersection \(x=y=0\bmod O\) has phase one and \(q^t-q^{t-1}\) central choices. The union therefore gives \((2q^{nt}-q^t+q^{t-1})\mathrm{Id}\) in compact comparison units. The two nonintegral horizontal coordinates can couple to the inner tests and the translates \(h_u\). Sections 6–7 use the support majorant at arbitrary depth. Section 9 evaluates the coupled terms at split depth one.

At a good unramified nonsplit place, take \(x=-y^*H_0\) and \(z=-h_0(y,y)/2+z^-\) in the analogous integral Hermitian frame, with \(z^-\) anti-invariant. Exclude the dyadic places here. If \(\operatorname{ord}_w\lambda=t>0\), (8) gives \(Y=\pi^t y\) integral, \(h_0(Y,Y)=0\bmod\pi^t\), and \(z^-\) in the depth-\(t\) anti-invariant ball. Reduce \(Y\bmod\pi^t\) by right compact translation and then the central coordinate with its induced shear. This gives \(q^t\) central choices. For \(Y=\pi^s Y_0\) primitive after division and \(2s<t\), the norm condition is modulo \(\pi^{t-2s}\). There are at most \(2q^{2n-1}\) solutions modulo \(\pi\), by the degree-two polynomial bound. At every primitive zero the derivative is onto by unimodularity and the residue trace pairing, so each new digit permits \(q^{2n-1}\) lifts. Including the \(s\) free upper digits gives at most \(2q^{(2n-1)t-(2n-2)s}\) possibilities for \(Y\). The remaining \(Y\) are divisible by \(\pi^{\lceil t/2\rceil}\), with at most \(q^{2n(t-\lceil t/2\rceil)}\) choices. Summing and including the centre yields at most \(5q^{2nt}\) for \(n\ge2\). For \(n=1\), divisibility of the field norm already forces \(s\ge\lceil t/2\rceil\), giving at most \(q^{2t}\) with the centre. When \(t=0\), the row and column in (8) force the entire \(u\) into \(U\cap K\), and the second cell is again supported there with the unit compact comparison.

Put all other places in a fixed set \(\mathcal B\), including denominators of the frame, old placements and conductors, ramified and dyadic places, and primes dividing \(M_{\rm ar}D\). At such a place work with the actual compact \(x_wK_{2,w}x_w^{-1}\). Its inverse and itself give fixed balls for the first inverse column and last row in (8), because of the two exact marks of \(S\). These bound each outer entry in \(u\) by a fixed multiple of \(|\lambda|_w^{-1}\), and likewise the anti-invariant central projection in the nonsplit model. After dividing out the fixed integral cell measure, the Haar bound is \(C_w q_w^{(2n+1)\operatorname{ord}_w\xi}\), from the \(2n\) horizontal coordinates over \(F_w\) and the one central coordinate. All fixed coordinate factors can be absorbed in \(C_w\), including those from \(1/2\) at dyadic places. The old compact and character tests remain in the exact integrand. This finite bound allows their actual support to decrease the volume.

With the probe ratio kept separate, the product of these bounds in original compact comparison units is bounded by a fixed constant times
\[
 \mathcal W(\mathfrak a)
   =(N\mathfrak a)^{2n}N\mathfrak a_{\mathcal B}\,
                       g(\mathfrak a_{\rm good}).
\tag{9}
\]
For \(n\ge2\) use \(g(w^t)=5\) at each good prime of positive depth. For \(n=1\) use \(t+1\) at good split places and \(1\) at good nonsplit places. Here \(\mathfrak a_{\mathcal B}\) is the part of \(\mathfrak a\) supported in \(\mathcal B\), and \(g\) is multiplicative. At every good unit place the compact comparison equals the original identity-cell comparison, using \(\operatorname{vol}(U\cap K)=1\). The fixed exceptional ratios are absorbed once. No infinite product of extra comparison factors is introduced.

## 6. Adelic assembly and the absolute lower bound

Choose \(M_{\rm ar}\) divisible at the fixed bad places deeply enough that \(b_{M_{\rm ar}\sqrt{-D}\,\xi}\) belongs to the relevant placed compact kernels for all integral \(\xi\) there. This follows from continuity of the anti-invariant root parametrization at zero and openness. At these places \(d_f=1\). The matched placements \(x_w\) and \(x_wa_w\) with their transported right compacts and characters have the same physical kernel. For an independently shifted seed take a separate sufficient multiple for its actual placed kernel as well. The ordinary matched case has the explicit choice in §21 and needs only one power of each comparison prime locally by §20. Away from \(v\) and the exceptional set, integrality gives membership in the original unmarked compact, including at the other places over \(p\).

In the adelic orbital integral disintegrate over \(J(\mathbb A_F)\backslash G(\mathbb A_F)\), with fibre \(J(F)\backslash J(\mathbb A_F)\). The fibre has finite measure by the unipotent quotient and the anisotropic group \(H\), and appears once. The real base uses \(S_\sigma\backslash G_\sigma\) and the full outer Haar. A common fibre translate acts on the two wave factors by unitary operators and the common radical character cancels. For fixed finite quotient and fibre arguments, the column evaluations are bounded linear maps on the tensor of the real waves. Their norms are bounded uniformly on finite arguments because the column is fixed on the finite smaller-group class space, with the prescribed compact type at infinity. This also applies when the second argument is a right translate coming from the support test. Thus one can perform the real signed \(U\)-integrations before this contraction. The absolute bounds prove integrability in each orbital term, and the real signed estimate (7) can be used at every place. Changing the real section amounts to translating and conjugating the \(U\) variable by \(S\) and to a common unitary \(J\)-action. This explains the use of the norm of the tensor integral in (7).

Minkowski's convex body theorem for the embedded ideal \(\mathfrak p_v^{-1}\), of covolume \(\sqrt{|\operatorname{disc}F|}/p\), gives nonzero \(\xi_p\) with all \(|\sigma(\xi_p)|\ll_F p^{-1/f}\). For large \(p\) such a point cannot be everywhere integral, since its nonzero norm would then be an integer of modulus less than one. Its sole denominator is therefore of depth one at \(v\). In particular \(1\le N((\xi_p)\mathfrak p_v)\ll_F1\) and \(\prod_\sigma|\lambda_{p,\sigma}|\asymp p^{-1}\). Equivalently the integral numerator \(\alpha_p=p\xi_p\) is a unit at \(v\) and belongs to every other prime above \(p\). These conditions require only one of the \(f\) places over the rational probe.

For the lower bound take at each real place a fixed small open set in \((v_0,t_0)\) around zero. In the cell of §2 the Levi is uniformly near identity there, while \(\bar u\to1\) uniformly as \(s\to0\). Select a finite smaller-group argument \(h_0\) and a real point \(y_0\) at which the original column evaluation is nonzero. Such a point exists by the positive identity mass. Choose a sufficiently small real quotient section patch through \(y_0\), a small positive-Haar fibre patch with injective image, and the finite slab represented by \(h_0d_f x K_2\). At good places the fixed \(h_0\) is integral outside a fixed finite set. At an old place the basepoint is \(h_0x_w\), with \(h_0x_wa_w\) the corresponding basepoint after common right transport. Since \(h_0\in H\subset J\) commutes with \(b_\lambda\), the test there is the placed kernel test imposed on \(M_{\rm ar}\). For \(\xi_w\in O_w\) the possible \(b_\lambda\) form a compact set. Openness of the kernels and continuity of conjugation give a single positive-measure neighbourhood of the basepoint on which both tests and their character values persist for that compact set. Take the product of such neighbourhoods at the finitely many old places. This also allows \(M_{\rm ar}\) to be chosen deeper there once, before varying \(p\). At the probe the slab mass on the \(J\)-quotient is independent of \(p\), because \(d_f\) centralizes \(J\) and the whole intersection there is the unit comparison. In the original fixed exceptional places the chosen compact patch has a fixed positive mass. The product of these patches has finite positive measure apart from the \(U\)-dilation. The phases have modulus one. Continuity and the real factorization give a uniform positive lower bound on both evaluation moduli there after shrinking the fixed patches. The real Haar on these outer sets has volume comparable to \(\prod_\sigma|\lambda_{p,\sigma}|^{-(r-1)}\). Hence \(I_p^{\rm abs}(\lambda_p)\gg p^{r-1}\), proving the absolute assertion. The omitted upper real factor contributes the phase of §2, whose scale is \(s^{-1}\) even on this fixed scaled neighborhood.

For a signed term put \(R_{\rm ar}=\prod_\sigma|\lambda_\sigma|=(M_{\rm ar}\sqrt D)^f N\mathfrak a/p\). Equations (7) and (9) give
\[
 \frac{|I_p(\lambda)|}{D_p}
 \ll \mathcal W(\mathfrak a)p^{-(r-1)}
       R_{\rm ar}^{-(r-1)}\prod_\sigma\min(1,|\lambda_\sigma|^\kappa).
\tag{10}
\]
For the balanced parameters all real moduli are small and \(\mathcal W(\mathfrak a)\) is bounded. This yields the asserted \(p^{-\kappa}\). The comparison in (10) uses the original identity factor and the real Haar separately, so the real dilation consumes the probe volume ratio at the absolute scale.

## 7. Summation over units and numerator ideals

Fix a numerator ideal \(\mathfrak a\) that occurs. All generators of \(\mathfrak a\mathfrak p_v^{-1}\) differ by units. For \(l_\sigma=\log|\lambda_\sigma|\), put \(P=\sum_\sigma\max(l_\sigma,0)\) and \(Q_-=\sum_\sigma\max(-l_\sigma,0)\). Then \(P-Q_-=\log R_{\rm ar}\) and
\[
 \prod_\sigma\min(1,|\lambda_\sigma|^\kappa)
 =\min(1,R_{\rm ar}^\kappa)e^{-\kappa\min(P,Q_-)}.
\]
The possible log tuples are a translate of the Dirichlet unit lattice, with fixed torsion multiplicity. If \(\min(P,Q_-)\le j+1\), each coordinate has modulus at most \(|\log R_{\rm ar}|+j+1\). Packing by a fixed fundamental parallelepiped bounds their number by \(C_F(1+|\log R_{\rm ar}|+j)^{f-1}\). This includes \(f=1\), when only torsion remains. Summing against \(e^{-\kappa j}\) proves the full unit sum bound \(C_{F,\kappa}(1+|\log R_{\rm ar}|)^{f-1}\min(1,R_{\rm ar}^\kappa)\). Equation (7) applies also to unit translates with large coordinates by the \(s^2\) bound and coarea calculation in §3. The unit estimate therefore requires no archimedean box. [Milne, *Algebraic Number Theory*, Minkowski's convex body theorem and Dirichlet's unit theorem][milne]

For \(1\le N\mathfrak a\le X\le p\), use \(\min(1,R_{\rm ar}^\kappa)\le R_{\rm ar}^\kappa\) and \(1+|\log R_{\rm ar}|\ll 1+\log p\). After summing units, (10) is bounded per ideal by
\[
 C p^{-\kappa}(1+\log p)^{f-1}
       (N\mathfrak a)^{r-3+\kappa}N\mathfrak a_{\mathcal B}
       g(\mathfrak a_{\rm good}).
\]
The remaining sum is at most \(X^{r-2+\kappa+\varepsilon}\) times
\(\zeta_F(1+\varepsilon)^5\prod_{w\in\mathcal B}(1-q_w^{-\varepsilon})^{-1}\). Indeed divide each term by \((N\mathfrak a)^{r-2+\kappa+\varepsilon}\), sum over all integral ideals and compare Euler coefficients. At a good prime \(g(w^t)\le\binom{t+4}{4}\) for \(t\ge1\), including \(n=1\). At a bad prime the extra factor \(q_w^t\) leaves the geometric series in \(q_w^{-\varepsilon}\). This proves (1). The condition on \(c\) in \(X=p^c\) permits \(\varepsilon>0\) small enough that the resulting exponent in \(p\) is negative. The estimate concerns the sum of moduli of the signed orbital terms in the displayed range.

## 8. Comparison with the original trace calculation and published local results

Paper V's positive periodization bounds absolute orbital sums in the original expansion. Its regular real estimates use nonzero Gram minors and inverse-Gram factors. The moved finite support tests the cross Gram after scaling first flag vectors in one half. In a regular chart each nonempty leading minor has one such first vector per moved side, so a rational Gram lower bound based on integrality in the original lattice would require new control of these denominators. The long-root family considered here has singular joint Gram and a larger intersection. Its real contribution is calculated on that intersection quotient, where the exterior weights and actual inner and outer characters determine the signed estimate. [Paper V, §§2–4, especially “The two majorants” and the equal-word diagonal][v]

Gan, Gross and Prasad describe these Bessel subgroups and their characters in the section on the representation \(\nu\) of *Symplectic local root numbers, central critical L-values, and restriction problems in the representation theory of classical groups*. Their local restriction problems concern the dimensions and parameters of the Bessel models. Xue's Theorem 2.2 on the local Gan–Gross–Prasad conjecture for real unitary groups gives the multiplicity criterion for the fitted type. Section 19 derives the translated coefficient decay from the numerical highest weights. The bound here measures a signed overlap of two waves as the long-root representative approaches the identity. The proof uses the fixed fitted realization and has constants depending on it. [Gan–Gross–Prasad, §§12–15][ggp] · [Xue, *Bessel models for real unitary groups: The tempered case*][xue]

## 9. The full operator at a split prime of numerator valuation one

Let \(\mathfrak q\ne\mathfrak p_v\) be good and split, with residue cardinality \(q\) and \(\operatorname{ord}_{\mathfrak q}\xi=1\). Use the frame of §5 and put \(d=\rho-1\), so \(n=k+1+2d\). On the smaller group write \(C_+\) for the sum over index-\(q\) sublattices and \(C_-\) for the sum over index-\(q\) overlattices. The hyperspecial compact has volume one. Each right coset has mass one and the mass of either double coset in positive rank is \([k]_q=(q^k-1)/(q-1)\). Set \([0]_q=0\) and take both sums to be empty in rank zero.

**Local theorem.** In the compact comparison units of §5 the orbital operation on the second column, for every unit part of the root parameter, is
\[
 {\cal O}_{\mathfrak q}
 =q^{n-1}(q+1)\operatorname{Id}+(q-1)^2q^{2d}C_+C_- .
 \tag{11}
\]
The first column stays at its original argument. With probability averages on the two whole double cosets in positive rank, the coefficient multiplying their product in (11) is \((q-1)^2q^{2d}[k]_q^2\).

Write \(M_0=O^n\), \(\eta=\lambda_{\mathfrak q}\) in the selected split half, and \(X=\eta x,\ Y=\eta y,\ Z=\eta z,\ \delta=1-Z\). The last row and inverse first column of \(g=b_\eta^{-1}u\) in (8) are \((-\eta,-X,\delta)\) and \((\delta+XY/\eta,-Y,\eta)^t\). Reduce \(X,Y\), then \(Z\), using the right translations of §5. On the two-sided cells, \(\bar X,\bar Y\ne0\) and \(\bar X\bar Y=0\). Both primitives in (8) are automatic. A vector \((a,b,c)\in O\oplus M_0\oplus O\) belongs to the kernel of the last row exactly when \(\eta a=-Xb+\delta c\). Its image under \(g\) has middle coordinate \(b+Yc/\eta\). Splitting off the primitive inverse first column from this kernel, then adjoining a preimage of \(1\) for the last row, gives \(g=u'\operatorname{diag}(1,m,1)k_0\), \(k_0\in K\), where
\[
 \Lambda=mM_0
 =\{b+Yc/\eta:\ b\in M_0,\ c\in O,\ Xb\equiv\delta c\bmod\eta\}.
 \tag{12}
\]
Write \(S'\) for the Bessel subgroup on the middle space, identified with \(J\). The remaining support test is \(\Lambda\in S'M_0\).

Let \(P\) be the inverse image in \(M_0\) of \(\ker\bar X\) and let \(\ell=\langle\bar Y\rangle\subset P/\eta M_0\). Then \(\Lambda\cap M_0=P\), since integrality forces \(c\in\eta O\) and \(\bar X\bar Y=0\). Also \(\Lambda+M_0=M_0+O Y/\eta\), since one may take \(c=1\) in (12). Both indices relative to the intersection and sum are \(q\). Thus the elementary divisors relative to \(M_0\) have type \(\theta=(1,0,\ldots,0,-1)\). Conversely every lattice of this type gives such a hyperplane and incident line. For fixed nonzero choices of \(\bar X,\bar Y\) defining the pair, \((M_0+O Y/\eta)/P\) is a two-dimensional residue space. The line \(\Lambda/P\) complements \(M_0/P\) in that space. The \(q\) possible complements have generators \(Y/\eta+b\bmod P\), indexed precisely by \(Xb\bmod\eta=\delta\bmod\eta\). The \(q\) central residues give all of them, including \(\delta=0\bmod\eta\). The two choices of nonzero scalar multiplying the defining vector and covector range independently over the residue units. Each \(\theta\)-neighbour therefore occurs \((q-1)^2\) times before the inner test. When \(n=1\) the two-sided list is empty.

The outer character is \(\psi_0(A_0 xv_0+B_0\alpha_0 y)\), with \(\psi_0\) of conductor \(O\), \(A_0,B_0\in O^\times\), and \(v_0=e_2,\ \alpha_0=f_2^*\) for \(d>0\), and \(v_0=z_L,\ \alpha_0=z_L^*\) for \(d=0\). The coefficient \(B_0\) includes the sign of the reverse link from the inverse-adjoint half. The group \(S'\) fixes both marks. On a supported lattice, \(v_0\in\Lambda\) and \(\alpha_0(\Lambda)\subset O\). Lifting \(v_0\) in (12) forces \(c\in\eta O\), hence \(\bar Xv_0=0\). Taking \(c=1\) gives \(\alpha_0y\in O\). Both links in the first slot are integral. In the second slot, a vector in the kernel of the last row has first image coordinate \(a+xb+zc=c/\eta\). A lift with middle coordinate \(v_0\) has \(c/\eta\in O\), so \(x'v_0\in O\) for the row of \(u'\). The last basis vector has middle image \(y'=b+yc\), giving \(\alpha_0y'\in O\). Further factorization through \(S'\) fixes \(v_0\) and \(\alpha_0\). Thus both outer phases are one. The inner phase in this second, unconjugated slot still enters the Hecke sum.

Let \(\Phi\) be the inner seed on \(S'K_n\) with its actual left radical character and smaller-group value \(T\), and put \(K_n=\mathrm{GL}_n(O)\). Write \(H_\theta^{(n)}\) for the spherical sum over the \(\theta\)-neighbours, empty in dimension less than two. The two-sided contribution just computed is \((q-1)^2(H_\theta^{(n)}\Phi)(1)\). The one-sided signed calculation of §5 gives \((2q^n-q+1)T\), including the subtraction of the \(q-1\) common central cells.

Here are the inner signs and multiplicities. Denote the sublattice and overlattice operations in rank \(n\) by \(Q_+,Q_-\). A down-up path to the original lattice has \([n]_q\) choices. For any other endpoint its intermediate lattice is its unique intersection with the original lattice. Hence \(H_\theta^{(n)}=Q_+Q_--[n]_q\operatorname{Id}\). For \(d>0\) let \(a_e=\operatorname{diag}(\eta,1,\ldots,1)\) shrink the first inner mark. In the negative operation one has
\[
 Q_-\Phi_T=q^d\Phi_{C_-T}+B_e(T),\qquad (Q_+\Phi_T)(1)=q^d C_+T,
 \tag{13}
\]
where \(B_e(T)\) is the seed on \(S'a_eK_n\) with value \(T\) at \(a_e\). At \(s a_e k_0\) it uses the original radical character and the \(H\)-component of \(s\). The smaller-group compact stabilizer is \(H(O)\), and conjugation by \(a_e\) multiplies the first-row radical entries by \(\eta\). The boundary stabilizer therefore has trivial radical character.

Indeed, a lattice on which \(Q_-\Phi\) can be nonzero is, up to \(S'\), an index-\(q\) sublattice of \(M_0\). An integral upper block unipotent takes its hyperplane to a hyperplane in the first nonzero covector block, by clearing the later covector entries. Such integral changes have trivial character. At a block diagonal representative \(m\), the character must be trivial on \(N'\cap mK_nm^{-1}\), where \(N'\) is the inner radical. Shrinking a singleton after the first makes its incoming simple link run through \(\eta^{-1}O\) on this stabilizer. This includes the incoming \(z_L^*\)-link at the first reverse singleton. At a middle hyperplane the incoming row tests \(m^{-1}z_L\), so the hyperplane must contain \(z_L\bmod\eta\). Those middle lattices split off \(Oz_L\) and belong to \(S'M_0\) by the smaller \(\mathrm{GL}_k\) action. The only other orbit is \(S'a_eK_n\). At \(a_e\), an overlattice in the seed support has to contain the missing first vector. Adjoining it already exhausts the index, giving coefficient one. At identity, reduce the lines defining overlattices to their last nonzero block by integral upper unipotents. A block diagonal lattice in the seed support has every singleton exponent zero, by successive first-vector and last-covector tests, and splits the middle \(Oz_L\). The eligible lines therefore lie in \(A\) in their graded block, each with \(q^d\) graphs into the preceding singleton blocks. This gives the \(q^d C_-\) term. For sublattices at identity the eligible middle hyperplanes contain \(z_L\), each with \(q^d\) covector graphs over the trailing singleton blocks. This proves (13).

The index-\(q\) hyperplanes in \(S'a_eK_n\) miss the first inner vector modulo \(\eta\). Every such hyperplane is an integral first-row graph of \(a_eM_0\). There are \(q^{n-1}\), all with trivial graph character. It follows that
\[
 (H_\theta^{(n)}\Phi_T)(1)
 =q^{2d}C_+C_-T+(q^{n-1}-[n]_q)T .
 \tag{14}
\]
Adding the one-sided sum proves (11). For \(d=0\) the support is precisely the lattices splitting off \(Oz_L\); the inner sum equals \(H_\theta^{(k)}T\). The same path count gives \(H_\theta^{(k)}=C_+C_--[k]_q\operatorname{Id}\), also with the empty sums for \(k=0\). Substitution and \(n=k+1\) give (11) again.

The local \(U(O)\)-cosets in this proof have the quotient weights computed in §5. The multiplier from the original Haar is the same as at a good unit place. At a smaller-group argument \(h\) each accepted coset reads \(T(hh_u)\) with phase \(\overline{\psi(u)}\psi(n_u)\). Inverting a right double coset in the original Petersson metric gives \(C_-=C_+^*\). This realization of (11) specifies the order of convolution and contraction at the named column.

## 10. The prime estimate on the fixed smaller-group space

For the global bound let \(\mathcal P\) be the good split prime ideals, omitting the selected probe. Use the full Petersson space of automorphic columns on the actual \(H\), at the original compact infinity type and a fixed product level refining all the old smaller-group levels and character kernels, hyperspecial at each good place. The transported column realization embeds \(T\) in this space with its original Petersson norm, up to the fixed Haar comparison for a level refinement. Keep the old tests and their character evaluations in the final contraction. This space has finite dimension because the smaller group is totally definite. Good spherical operations preserve it. For \(q=N\mathfrak q\), put \(w_{\mathfrak q}=q^{-n}\|{\cal O}_{\mathfrak q}\|_{\rm op}\). In positive rank, if \(q^{(k-1)/2}a_i(\mathfrak q)\) are the \(C_+\) eigenvalues on the simultaneous eigenspaces, (11) gives
\[
 w_{\mathfrak q}=1+q^{-1}+(1-q^{-1})^2\max_i |a_i(\mathfrak q)|^2 .
 \tag{15}
\]
Here \(C_+\) is normal by spherical commutativity. In rank zero \(w_{\mathfrak q}=1+q^{-1}\).

The prime estimate needed below is
\[
 \sum_{\mathfrak q\in\mathcal P,\ q\le Y}w_{\mathfrak q}
       \ll_{\rm fixed}Y/\log(2Y)\qquad(Y\ge2).
 \tag{16}
\]
In rank zero (16) follows immediately from the prime ideal upper bound. In positive rank we verify it under the following additional assumptions on the fixed host. The smaller space is the standard positive identity Hermitian space, of the even rank \(k\) of the fitted construction, over a CM extension unramified at all finite places. In the ordinary cyclotomic construction \(E=\mathbb Q(\zeta_{B_0})^+(\sqrt{-Q_0},\sqrt{-D})\), the conductors have pairwise disjoint prime support and \(F=E^+\). Complex conjugation acts on both imaginary quadratic factors, while a finite inertia group acts on at most one. Thus relative inertia, which is the intersection with \(\operatorname{Gal}(E/F)\), is trivial. At each unramified quadratic place a unit of norm \(-1\) exhibits an isotropic vector in each identity plane. The smaller unitary group is consequently quasi-split everywhere finite. It is definite at every real place. For the indicated cyclotomic host, \(F=\mathbb Q(\zeta_{B_0})^+(\sqrt{Q_0D})\) has even degree \(f\), since disjoint conductors make the displayed quadratic extension nontrivial. Thus \(fk/2\) is even. [Paper II, §1][ii]

At one real place require the decreasing compact Harish–Chandra list \(s_0,\ldots,s_{k-1}\) to have no two entries differing by one. The numerical late-word prescription has this property. With spacing \(D_{\rm word}\ge1\) and bits \(\epsilon_i\in\{0,1\}\), the interior entries are \(s_{i+1}=4D_{\rm word}(k-2-i)-1/2-D_{\rm word}\epsilon_i\) for \(0\le i<k-2\). At a top the endpoints are \(a_\tau+(k-1)/2,-b_\tau-(k-1)/2\), with \(a_\tau\ge4kD_{\rm word}\) and \(b_\tau>0\). Elsewhere they are \(4D_{\rm word}(2k-2)+1/2,-1/2\). Consecutive interior gaps are at least \(3D_{\rm word}\). Substitution at the two ends gives at least the same lower bound. These formulas apply in the fitted ranks \(k\ge m_{\rm word}+3\), \(m_{\rm word}=2\rho+2\). Dualizing the compact type reverses and negates the list and preserves all gaps. The gap assumption here is on the smaller group.

For each occurring automorphic constituent, Labesse's definite unitary base change, in the form of Guerberoff's Theorem 2.2, matches the infinitesimal character at infinity and the local representations at split finite places. Guerberoff's remarks after the theorem verify Labesse's property (*) and the discrete-series hypothesis for the totally definite group. The forward transfer gives an isobaric sum of conjugate-self-dual discrete general-linear summands over \(E\). By Mœglin–Waldspurger a discrete summand has the infinitesimal character of a cuspidal representation with twists \(|\det|^{(l-1)/2-j}\), \(0\le j<l\). At a complex embedding the first infinitesimal list consequently contains a step-one pair whenever \(l>1\). For our compact constituent the first list in unitary normalization is \(\{s_i\}\), as follows from highest weight \(s_i-(k-1)/2+i\) and the half-sum of positive roots. The gap condition forces \(l=1\) for every summand. Thus each summand is unitary cuspidal. [Labesse, *Changement de base CM et séries discrètes*, Corollaire 5.3 (volume record)][lab] · [Guerberoff, §2.4, Theorem 2.2][guer] · [Mœglin–Waldspurger, *Le spectre résiduel de GL(n)*][mw]

At a good split prime the normalized minuscule eigenvalue \(a_i(\mathfrak q)\) is the trace of the unitary-normalized Satake tuple in the selected half, or its inverse for the opposite choice. Inversion conjugates the trace by unitarity. Choose a place of \(E\) over \(\mathfrak q\) of the same norm. The local parameter of the transfer is the direct sum of the parameters of its isobaric blocks. Since the full parameter is unramified there, inertia is trivial and monodromy vanishes on each block. Base change therefore identifies the trace with the sum of their unramified cuspidal traces. For a fixed cuspidal summand \(P\), the negative logarithmic derivative \(D_P(s)\) of the incomplete self Rankin–Selberg function \(L^S(s,P\times P^\vee)\) has coefficients \(\big|\sum_i\alpha_i(w)^j\big|^2\log Nw\) at the unramified prime powers \(w^j\). The series is absolutely convergent for \(\Re s>1\). The pole theorem and the removed finite Euler factors give at most a simple pole for \(L^S\) at 1 and no other poles on the line. A pole of the complete self-product at \(1+it\) would require \(P\simeq P\otimes|\det|^{it}\), and their central characters on the idelic norm force \(t=0\). Nonvanishing there away from 1 also follows by applying \(3+4\cos u+\cos 2u\ge0\) to \(3D_P(\sigma)+4\Re D_P(\sigma+it)+\Re D_P(\sigma+2it)\). A zero at \(1+it,\ t\ne0\), would contribute at most \(-4\) to the limiting residue while the term at \(1\) contributes at most \(3\). The series at real \(\sigma>1\) excludes a zero at 1. Wiener–Ikehara now bounds the sum of the nonnegative coefficients of norm at most \(Y\) by \(O_P(Y)\). Retain the first powers and sum in dyadic norm bands to get \(\sum_{Nw\le Y}|\operatorname{tr}P(w)|^2\ll_P Y/\log(2Y)\) over the unramified primes in the incomplete product. A fixed finite set can be absorbed into the constant. Cauchy–Schwarz bounds the squared sum of the cuspidal traces. Summing over the finitely many constituents at the actual compact type and level dominates the maximum in (15). The ordinary prime ideal upper bound deals with its constant term, proving (16). [Jacquet–Shalika, *On Euler products and the classification of automorphic representations*][js] · [Gillespie–Ji, §2, RS1–RS2][rs] · [Wiener–Ikehara][wi]

## 11. All generators of a squarefree numerator

Assume (H). Let \(\mathfrak a\) be squarefree with support in \(\mathcal P\), put \(Q=N\mathfrak a\) and \(w(\mathfrak a)=\prod_{\mathfrak q\mid\mathfrak a}w_{\mathfrak q}\). Then
\[
 \frac1{D_p}\sum_{(\xi)\mathfrak p_v=\mathfrak a}|I_p(M_{\rm ar}\sqrt{-D}\,\xi)|
 \ll_{\rm fixed} \frac{w(\mathfrak a)}{Q} W(C_M Q/p),\qquad
 W(R)=(1+|\log R|)^{f-1}\min(R^\kappa,R^{-8}),
 \tag{17}
\]
where \(C_M=(M_{\rm ar}\sqrt D)^f\). An ideal contributes only when \(\mathfrak a\mathfrak p_v^{-1}\) is principal.

To prove (17), sum the local signed cosets at each prime of \(\mathfrak a\) while holding every other argument fixed. They replace the second column by \(\prod_{\mathfrak q\mid\mathfrak a}{\cal O}_{\mathfrak q}T\), of norm at most \(Q^nw(\mathfrak a)\|T\|_C\). Distinct prime ideals act at distinct places, including when their norms agree. The convolutions act on the same full space before taking any projected entry and commute with the old local operations. The unit places supply their original compact comparison. At the exceptional places \(\xi\) is a unit, so the placed row and inverse-column bounds of §5 give a uniformly bounded volume. The original finite evaluations are jointly bounded in the column and real vector norms on the finite class list. Thus the remaining fibre and finite evaluations cost one fixed constant for the complete product. The \(J(F)\backslash J(\mathbb A_F)\) measure occurs once as in §6.

For each real place combine (7) at \(|\lambda_\sigma|\le1\) with the absolute bound of §3 at \(|\lambda_\sigma|\ge1\). The probe ratio is \(p^{-(n+1)}\). With \(R=\prod_\sigma|\lambda_\sigma|=C_M Q/p\), the remaining factor is
\[
 p^{-(n+1)}Q^n R^{-(n+1)}
 \prod_\sigma\min(|\lambda_\sigma|^\kappa,|\lambda_\sigma|^{-8}).
\]
The prefactor is \(C_M^{-(n+1)}/Q\). In the notation of §7 the product is
\(\min(R^\kappa,R^{-8})\exp(-(\kappa+8)\min(P,Q_-))\).
Packing its log-unit shells as in §7, including torsion, proves (17). The estimate includes arbitrary signs and unbounded individual real embeddings.

## 12. Prime and squarefree sums, and the unsigned prime band

**Theorem.** Under (H) and (16), the sum in (17) over all squarefree numerators with \(1\le\omega(\mathfrak a)\le J_*\) is
\[
 O_{{\rm fixed},J_*}\!\left(\frac{(\log\log p)^{J_*-1}}{\log p}\right)
 \tag{18}
\]
in moved identity units, for every fixed positive integer \(J_*\). In particular \(J_*=1\) gives \(O(1/\log p)\) at all prime norms. For some fixed \(\beta>0\), the range \(1\le\omega(\mathfrak a)\le\lfloor\beta\log\log p\rfloor\) contributes \(O_{\rm fixed}((\log p)^{-1/2})\). Each sum takes the modulus after the signed integration on a rational class.

By partial summation (16) gives \(H(Y)=\sum_{q\le Y}w_{\mathfrak q}/q\ll 1+\log\log(3Y)\) over \(\mathcal P\). For \(X<Q\le2X\), \(X\ge2\), order the \(s=\omega(\mathfrak a)\) prime ideals by norm, breaking ties by a fixed order. Delete the largest prime, leaving \(\mathfrak b\) of norm \(B_1\). The deleted norm exceeds \(X^{1/s}\) and is at most \(2X/B_1\). Since \(1/Q<1/X\), (16) bounds the contribution for this \(\mathfrak b\) to the sum of \(w(\mathfrak a)/Q\) by \(O(s\,w(\mathfrak b)/(B_1\log X))\). The ordered expansion of the harmonic sum contains each remaining set of prime ideals \((s-1)!\) times. Consequently the full band contributes at most
\[
 C\frac{s}{\log X}\frac{H(2X)^{s-1}}{(s-1)!}
 \tag{19}
\]
with \(C\) independent of \(s\).

The weight \(W(C_M x)\) is bounded by a constant times \(h(x)=\min(x^{\kappa/2},x^{-4})\). The unrestricted squarefree harmonic sum up to \(Y\) is at most \(\prod_{q\le Y}(1+w_{\mathfrak q}/q)\le e^{H(Y)}\ll(\log(3Y))^{C_1}\). Thus \(Q<p^{1/2}\) costs \(O(p^{-\kappa/4}(\log p)^{C_1})\). On \(2^j p^2<Q\le2^{j+1}p^2\) the high tail costs \(O(p^{-4}2^{-4j}(\log p+j+1)^{C_1})\). In the remaining bands \(X=2^jp\), the suprema of \(h(Q/p)\) have bounded sum, \(\log X\gg\log p\) and \(H(2X)\le C_2\log\log p\). Write \(L=\log\log p\). For fixed \(J_*\), (19) gives (18). For \(m=\lfloor\beta L\rfloor\), choose \(0<\beta<C_2\) with \(\beta(1+\log(C_2/\beta))\le1/4\). Weight the exponential series by \(t=\beta/C_2<1\). Then
\(\sum_{s=1}^{m}s(C_2 L)^{s-1}/(s-1)!\le m t^{-m}\exp(t C_2 L)\le m e^{L/4}\).
After division by \(\log p\), this gives the asserted growing range.

For comparison there exist fixed \(0<a<b<1\) such that, for the same good split prime numerators,
\[
 \frac1{D_p}\sum_{\substack{\xi\in\mathfrak p_v^{-1},\ \operatorname{ord}_v\xi=-1\\
                     \mathfrak a=(\xi)\mathfrak p_v\in\mathcal P,\ ap\le N\mathfrak a\le bp}}
 I_p^{\rm abs}(M_{\rm ar}\sqrt{-D}\,\xi)\gg_{\rm fixed}\frac{p}{\log p}.
 \tag{20}
\]
Let \(L_F\) be the ordinary Hilbert class field. In \(L_FE/F\) prescribe the Frobenius of \(\mathfrak p_v\) on \(L_F\) and the identity on \(E\). These agree on the intersection because \(\mathfrak p_v\) splits in \(E\). Chebotarev in this fixed abelian extension gives \(\asymp p/\log p\) good prime ideals in the band in that class, uniformly over the finitely many probe classes. Each \(\mathfrak q\mathfrak p_v^{-1}\) has a generator with every \(|\lambda_\sigma|\ll b^{1/f}\), by moving its centered log-vector into a bounded unit fundamental domain. [Milne, *Class Field Theory*, Artin reciprocity and Chebotarev][cft] · [Dirichlet's unit theorem][milne]

Choose the nonzero column evaluation and a small positive-measure real and common fibre patch as in §6. Use a bounded patch of the original real outer coordinates. For \(b\) sufficiently small the real translate by \(b_\lambda^{-1}\) keeps both evaluation moduli bounded below there. At the fixed exceptional places use the neighbourhoods in §6, uniform for integral \(\xi_w\). The chosen common fibre representative is integral at the numerator prime and at the probe after omitting finitely many places. At the numerator prime the one-sided cells of §5 keep the smaller-group argument fixed. Their unsigned count is \((2q^n-1)(q-1)\), since the two sets each contain \(q^n(q-1)\) cells and intersect in \(q-1\). Every phase has modulus one. Together with the probe's unit comparison these contribute \(\gg(q/p)^{n+1}\) in identity units for the chosen generator, uniformly bounded below on the band. Summing proves (20).

## 13. The high-norm tail with arbitrary finite support

There is a second range where the original finite majorant (9) suffices under (H). Define
\(\Delta=\min_\sigma(B_\sigma-b_{G,\sigma}/2)-(n+1)>n\), using the exponents in (H) at the individual real places. For every \(\alpha>\Delta/(\Delta-n)\),
\[
 \frac1{D_p}\sum_{\substack{\xi\in\mathfrak p_v^{-1},\ \operatorname{ord}_v\xi=-1\\
                          N((\xi)\mathfrak p_v)>p^\alpha}}
           |I_p(M_{\rm ar}\sqrt{-D}\,\xi)|=o(1).
 \tag{21}
\]
This tail allows repeated prime factors and exceptional and nonsplit support.

At a real place put \(L=|\lambda|\ge1\), \(Y=\Lambda(y)\), \(Z=\Lambda(b_\lambda^{-1}u y)\) in the quotient-height notation of §2. Take a representative with \(Q(y)\le2Y\). The last covector is fixed by the left \(S\)-action. Its row in \(b_\lambda^{-1}u(v,b')\) is \((-\lambda,\lambda v^*H_0,1-\lambda b')\). The first two blocks have lengths \(L,L|v|\). With \(t=\Im b'\) one has \(L|t|\le |1-\lambda b'|+1\), so the whole row has norm \(\gg L(1+|v|+|t|)\). Multiplication on the right by \(y\) costs at most \(Q(y^{-1})\) in its lower bound. Thus \(YZ\gg L(1+|v|+|t|)\). Also \(\int_{S\backslash G}Y^{-b_G}<\infty\), by integrating \(Q(sy)^{-b_G}\) over a fixed positive-measure compact patch in \(S\) in the Weil formula.

The product of the wave norms is \(\ll(YZ)^{-B}\). With \(E_1=B-b_G/2>2n+1\) it is bounded by \(C(YZ)^{-E_1}\min(Y,Z)^{-b_G}\). On \(Y\le Z\), integration over the original \(dv\,dt\) converges by this strict dimension inequality, and integration over \(y\) uses the preceding moment. On \(Z<Y\) left multiplication by \(b_\lambda^{-1}\) on \(J\backslash G\) exchanges the two height arguments and changes the root parameter to \(-\lambda\). It preserves measure since \(b_\lambda\) centralizes \(J\). This gives the absolute real estimate \(O(L^{-E_1})\) for both signs on the full quotient.

Relative to the real factor \(R^{-(n+1)}\) in (10), each large modulus now gains \(|\lambda_\sigma|^{-\Delta}\), while a small modulus still gains \(|\lambda_\sigma|^\kappa\) after signed integration. The unit-shell argument of §11 gives \((1+|\log R|)^{f-1}\min(R^\kappa,R^{-\Delta})\). Write \(g_0(\mathfrak a)=N\mathfrak a_{\mathcal B}\,g(\mathfrak a_{\rm good})\) as in (9). The per-ideal bound at \(Q>X\ge p\) is at most \(C p^\Delta Q^{n-1-\Delta}g_0(\mathfrak a)(1+\log(Q/p))^{f-1}\). For \(0<\varepsilon<\Delta-n\), §7 bounds \(\sum_{\mathfrak a}g_0(\mathfrak a)/Q^{1+\varepsilon}\) by a fixed convergent Euler product. Summing over \(2^jX<Q\le2^{j+1}X\) now costs \(O_\varepsilon(p^\Delta X^{n-\Delta+\varepsilon}(1+\log(X/p))^{f-1})\). Taking \(X=p^\alpha\) and then a sufficiently small fixed \(\varepsilon\) proves (21).

The middle norm range is treated by §12 for squarefree good split numerators with its cap, and by §18 for good split cubefree numerators with \(d\ge1\) and a cap only on the simple factors. Estimates at other middle-range numerators and other rational orbits are separate questions. The constants here are for a single fixed fitted word and fixed placed tests.

## 14. Split outer support and both phase readings at positive depth

Fix a good split numerator place \(\mathfrak q\ne\mathfrak p_v\). Use its selected half over \(F_{\mathfrak q}\), the DVR \(O\), a uniformizer \(\pi\), residue field \(\mathbf k=O/\pi O\) of size \(q\), and \(M_0=O^n\). Write \(\eta=\lambda_{\mathfrak q}=a\pi^t\) with \(a\in O^\times\) and \(t>0\). Goodness means that the frame and placements are integral, the compact is hyperspecial, the compact character is trivial, and all forward and reverse links have unit coefficients for an additive character \(\psi_0\) of conductor \(O\). The reverse coefficient includes the sign from the inverse-adjoint half. Use the original ambient and subgroup Haars and their Weil measures as in §§1 and 5. In compact comparison units \(\operatorname{vol}(U_0)=1\), so a right \(U_0\)-coset has mass one and the common compact multiplier is \(\operatorname{vol}(K)/\operatorname{vol}(J_0)\) in the original measures. The first seed is conjugated. At the probe with \(\operatorname{ord}_v\xi=-1\), the effective parameter \(p\lambda\) has depth zero and the relative mass is \(p^{-(n+1)}\) by §5.

With the coordinates of (8) put \(X=\eta x,\ Y=\eta y,\ \delta=1-\eta z,\ \epsilon=\delta+XY/\eta\), and write \(i=\min(t,\operatorname{ord}X)\), \(j=\min(t,\operatorname{ord}Y)\). A vector valuation is the minimum of its entry valuations, with \(\operatorname{ord}0=+\infty\). The two primitive tests are
\[
 X,Y,\delta\ \text{integral},\qquad XY\in\eta O,\qquad
 (i=0\ \text{or}\ \delta\in O^\times),\qquad
 (j=0\ \text{or}\ \epsilon\in O^\times).
 \tag{22}
\]
Indeed the row \((-\eta,-X,\delta)\) and column \((\epsilon,-Y,\eta)^{\mathsf T}\) annihilate one another. If (22) holds, the integral kernel of the row is a direct summand, and the column is primitive in that kernel. Use it as the first basis vector, complete the kernel basis, and append a preimage of \(1\) under the row. Multiplication by the compact change of basis gives \(g=b_\eta^{-1}u=u'\operatorname{diag}(1,m,1)k_0\), with \(u'\in U\) and \(k_0\in K\). A kernel vector \((a_1,b,c)\) satisfies \(\eta a_1=-Xb+\delta c\). Its first and middle images are \(c/\eta\) and \(b+yc\). Thus for \(L=mM_0\) the quotient lattice and its elementary divisors are determined by
\[
 \begin{split}
 L&=\{b+yc:\ b\in M_0,\ c\in O,\ Xb\equiv\delta c\bmod\eta O\},\\
 L+M_0&=M_0+\pi^i O y,\qquad
 L\cap M_0=\{w\in M_0:Xw\in\pi^{t-j}O\},\\
 s&=\max(0,t-i-j).
 \end{split} \tag{23}
\]
The congruence permits exactly \(c\in\pi^iO\), since \(XM_0+\eta O=\pi^iO\) and \(\delta\) is a unit if \(i>0\). For \(w\in M_0\), substituting \(b=w-yc\) requires \(c\in\pi^{t-j}O\) and \(Xw\equiv\epsilon c\bmod\eta O\). For \(j=0\) take \(c=0\), and for \(j>0\) solve using the unit \(\epsilon\). This proves (23), including zero horizontal residues. The sum and intersection quotients have one cyclic divisor of length \(s\), so \(L\) has relative Smith type \(\theta_s=(s,0,\ldots,0,-s)\) for \(s>0\), and \(L=M_0\) for \(s=0\). In rank one \(XY\in\eta O\) forces \(s=0\).

The remaining support criterion is \(L\in S'M_0\), with \(S'\) the middle Bessel subgroup from §9. This is sufficient by factoring \(m\) accordingly, and necessary because the two outside marks remove exactly the outer radical and the outside pair. Repeating the same primitive splitting on the middle frame tests the remaining pairs. The last test is \(L_{\rm end}=Oz_L\oplus(L_{\rm end}\cap A)\), equivalent to \(z_L\in L_{\rm end}\) and integral projection under \(z_L^*\). In particular \(v_0\) is primitive in \(L\) and \(\alpha_0\) is primitive in \(L^\vee\) on support, where \(L^\vee=\operatorname{Hom}_O(L,O)\) in the dual space. The marks are \(e_2,f_2^*\) for \(d\ge1\), and \(z_L,z_L^*\) for \(d=0\).

Write \(x',y'\) for the links of \(u'\). If \(j=0\), a kernel lift with middle image \(v_0\) has \(c\in\eta O\). If \(j>0\), it satisfies \(\epsilon c\equiv Xv_0\bmod\eta O\); its first image agrees with \(x'v_0\) modulo \(O\). A last section \((a_1,b,c)\) has \(y'=b+yc\) and \(-\eta a_1-Xb+\delta c=1\). The sum formula gives \(\pi^i\alpha_0 y\in O\). When \(i>0\) the section satisfies \(c\equiv\delta^{-1}\bmod\pi^iO\). Therefore the two second-slot residues on support, with no division by a nonunit, are
\[
 x'v_0\equiv
 \begin{cases}0&j=0,\\ (xv_0)/\epsilon&j>0,\end{cases}
 \qquad
 \alpha_0 y'\equiv
 \begin{cases}0&i=0,\\(\alpha_0 y)/\delta&i>0,\end{cases}
 \pmod O. \tag{24}
\]
The first-slot residues are \(xv_0,\alpha_0 y\). Thus with \(A_0,B_0\in O^\times\) the signed phase is
\(\psi_0(A_0(x'v_0-xv_0)+B_0(\alpha_0 y'-\alpha_0 y))\).
Factoring \(m\) through \(S'\) fixes both marks and leaves this phase unchanged. The inner seed \(\Phi_T(L)\) includes its own character in the second slot and reads the actual \(T\) at the smaller-group translate determined by \(L\).

Choose lifts of \(X,Y\bmod\eta O\) first. The right translation \((x,y,z)\mapsto(x+a_1,y+b,z+c+xb)\) with integral \(a_1,b,c\) then leaves one right \(U_0\)-coset for each \(\delta\bmod\eta O\), carrying along the indicated central shear. In the maximal stratum \(i=j=0\), let \(P=L\cap M_0\), \(Q=L+M_0\) and \(R_t=O/\pi^t O\). The row defines a surjection \(M_0/\eta M_0\to R_t\) with kernel \(P/\eta M_0\) and \(Y\bmod\eta O\) generates the primitive line \(\eta Q/\eta M_0\). Conversely Smith reduction gives these data for every \(\theta_t\)-lattice, with \(\eta Q\subset P\). For each of the \((q^t-q^{t-1})^2\) choices of the two oriented generators, \(Q/P\cong R_t^2\) splits using \(Y/\eta\). Each complement to \(M_0/P\) is generated by \(Y/\eta+b_0\) with a unique \(b_0\bmod P\), and (23) reads \(Xb_0=\delta\bmod\eta O\). Thus the central residues run through all complements. On support, (23) gives \(Xv_0\in\eta O\) and \(\alpha_0y\in O\); (24) gives integral second readings. All four links have trivial phase here.

Write \(H_s^{(b)}\) for the spherical sum of right lattice cosets of type \(\theta_s\) in rank \(b\), with hyperspecial mass one, and set \(H_s^{(b)}=0\) for \(b<2\) and \(s>0\). The maximal stratum at any \(t>0\) contributes
\[
 (q^t-q^{t-1})^2(H_t^{(n)}\Phi_T)(1).
 \tag{25}
\]
Equations (22)–(24) give the signed readings in the lower strata at every height. The one-sided union \(X=0\) or \(Y=0\bmod\eta O\) has the scalar \(2q^{nt}-q^t+q^{t-1}\) by §5. The next section sums the other strata at \(t=2\).

## 15. The outer sum at depth two

Assume \(d\ge1\), so \(\alpha_0(v_0)=0\). Write \(B_{\mathfrak q,s}T=(H_s^{(n)}\Phi_T)(1)\) for the inner evaluations at the original column. At depth two the maximal stratum gives \((q^2-q)^2B_{\mathfrak q,2}T\). The one-sided union gives \((2q^{2n}-q^2+q)T\). The remaining identity lattices have \((i,j)=(1,1)\), and the remaining lattices of type \(\theta_1\) have \((i,j)=(0,1)\) or \((1,0)\).

For \((1,1)\), set \(U=\overline{X/(a\pi)}\), \(V=\overline{Y/\pi}\), \(\delta_0=\bar\delta\), \(e=\bar\epsilon=\delta_0+UV\), with bars now in \(\mathbf k\). Both \(U,V\) are nonzero and \(\delta_0,e\) are units. Write \(\chi(b)=\psi_0(\widetilde b/\pi)\) on \(\mathbf k\), where \(\widetilde b\) is any lift. The phase from (24) is \(\chi(c_e Uv_0+d_{\delta_0}\alpha_0 V)\), with \(c_e=\overline{A_0}(e^{-1}-1)\), \(d_{\delta_0}=\overline{B_0/a}(\delta_0^{-1}-1)\), and the marks reduced in \(\mathbf k\). There are \(q\) upper central digits. Allow the zero vectors first and impose incidence by \(q^{-1}\sum_{\nu\in\mathbf k}\chi(\nu(UV-e+\delta_0))\). At \(\nu=0\) both vector sums survive only at \(e=\delta_0=1\), giving \(q^{2n-1}\). For \(\nu\ne0\) the \(U\)-sum forces \(V=-\nu^{-1}c_e v_0\), so the other link vanishes. The two central unit sums of \(\chi(\nu(\delta_0-e))\) give product one, for a contribution \((q-1)q^{n-1}\). Each zero-vector locus gives \(q^n\), and their intersection gives \(q-1\). The result after central lifting is
\[
 q\big(q^{2n-1}+(q-1)q^{n-1}-2q^n+q-1\big)
 =q^{2n}-(q+1)q^n+q(q-1). \tag{26}
\]
Together the identity strata give \(3q^{2n}-(q+1)q^n\), with the original column argument.

For \((0,1)\) fix a lattice \(L\) satisfying \(v_0\in L,\ \alpha_0\in L^\vee\), write \(P=L\cap M_0\), and write \(\ell=\pi(L+M_0)/\pi M_0\). Choose the two orientations \(\bar X_0,\bar C\) for the kernel \(P/\pi M_0\) and the pole \(\ell\), with \(y=C/\pi\) and fixed lift \(C\). A generator \(C/\pi+b_L\in L\) determines \(\delta_0=\bar X_0\bar b_L\). Indeed in (23) the lift with \(c=1\) has integral part \(b'\) solving \(Xb'\equiv\delta\bmod\pi^2\), and \(b'\equiv b_L\bmod P\) precisely for this first digit of \(\delta\). The primitive row permits a solution with any upper digit of \(\delta\). The remaining row digit ranges over \(\mathbf k^n\), subject to \(e=\delta_0+\overline{XC/\pi}\ne0\). Since \(Xv_0\in\pi O\), (24) gives the phase \(\chi(\beta(e^{-1}-1))\) with \(\beta=\overline{(A_0/a)Xv_0/\pi}\). The two column readings are integral.

If \(\bar C,\bar v_0\) are independent, the map from the remaining row digit to \((e,\beta)\) is affine of rank two. Orthogonality in \(\beta\) selects \(e=1\). Including the upper central digit and the orientations gives \(q^n(q-1)^2\). If the pole is \(\langle\bar v_0\rangle\), use \(C=\widetilde\zeta v_0\), \(\bar X_0=\iota\bar R\) with \(\zeta,\iota\in\mathbf k^\times\) and fixed reference normal \(\bar R\). Put \(D_L=\bar R\bar b_v\) for \(v_0/\pi+b_v\in L\), so \(\delta_0=\zeta\iota D_L\) and \(D_L=0\) exactly when \(v_0/\pi\in L\). For each \(e\) there are \(q^{n-1}\) row digits and \(q\) upper central digits. The remaining phase has argument
\(\overline{A_0/a}\big((1-e)\zeta^{-1}-(e^{-1}-1)\iota D_L\big)\).
For \(e=1\) the sum over orientations is \((q-1)^2\). For \(e\ne1\) the \(\zeta\)-sum is \(-1\), and the \(\iota\)-sum is \(-1\) for \(D_L\ne0\) and \(q-1\) for \(D_L=0\). Full support forces \(D_L\ne0\) by primitivity. Thus the full supported coefficient at fixed \(L\) is
\[
 q^n\big((q-1)^2+(q-2)\mathbf 1_{\ell=\langle\bar v_0\rangle}\big).
 \tag{27}
\]
For \((1,0)\) apply inverse transpose and exchange the two outside positions in the dual frame. The map sends \(b_\eta\) to \(b_{-\eta}\) and \(u(x,y,z)\) to \(u(-y^{\mathsf T},-x^{\mathsf T},xy-z)\). It swaps \((X,Y)\) with \((Y^{\mathsf T},X^{\mathsf T})\) and \((\delta,\epsilon)\) with \((\epsilon,\delta)\). The middle lattice becomes \(L^\vee\), the two marks exchange, and the coefficients become \(-B_0,-A_0\), preserving the two-slot signed phase under the correspondence. This gives (27) with the dual pole and \(\bar\alpha_0\). Both coefficients multiply the original \(\Phi_T(L)\).

The supported marked pole lattices in (27) have \(L+M_0=M_0+Ov_0/\pi\) and \(L\cap F_{\mathfrak q}v_0=Ov_0\). Equality of determinant ideals then gives the full image \(M_0/Ov_0\) in the quotient by \(F_{\mathfrak q}v_0\). Hence these lattices are precisely the graphs \((1+\pi^{-1}v_0B)M_0\) for nonzero residue covectors \(B\) on \(M_0/Ov_0\). They are in the first-row inner radical. Their inner link reads the next primitive simple or endpoint mark, so it is a nontrivial linear additive character of \(B\). The sum over nonzero \(B\) is \(-1\) and the smaller-group argument stays fixed. The dual graphs give \(-1\) by the reverse link. This counts the two disjoint outer strata even if the same inner lattice is marked in both. Adding the depth-zero, depth-one and maximal parts gives the operator
\[
 {\cal O}_{\mathfrak q,2}
  =(q^2-q)^2 B_{\mathfrak q,2}
   +2q^n(q-1)^2 B_{\mathfrak q,1}
   +3\big(q^{2n}-(q-1)q^n\big)\operatorname{Id}.
 \tag{28}
\]
Every accepted term before summation has the actual right translate \(T(hh_u)\) and the original signed character, by the factoring in §§5 and 14. The ambiguity in \(h_u\) is right \(H(O)\), the Levi projection of the inner compact stabilizer. Left \(H(O)\) fixes the marks and character and permutes the lattice cosets, transporting the smaller-group lattice by the same left action. In particular \(B_{\mathfrak q,s}\) is a finite spherical convolution on the actual smaller group before taking any column contractions. The first column stays conjugated at its original argument and no extra quotient measure appears.

## 16. Evaluation of the inner cyclic sum

For rank \(b\) let \(Q_{\pm,t}^{(b)}\) be the mass-one right lattice sums of cyclic length-\(t\) sublattices and overlattices, respectively. Put \(C_{\pm,t}=Q_{\pm,t}^{(k)}\), with empty sums in rank zero. For \(t=1,2\) the cyclic path identities are
\[
 \begin{split}
 Q_{+,1}^{(b)}Q_{-,1}^{(b)}&=H_1^{(b)}+[b]_q\operatorname{Id},\\
 Q_{+,2}^{(b)}Q_{-,2}^{(b)}&=H_2^{(b)}+(q-1)q^{b-2}H_1^{(b)}
                       +q^{b-1}[b]_q\operatorname{Id}.
 \end{split} \tag{29}
\]
Indeed for a path \(M\supset P\subset L\) with cyclic step quotients of length \(t\), the intersection \(M\cap L\) lies between \(P\) and each endpoint. Both endpoint quotients by the intersection are cyclic of equal length \(s\le t\), so the endpoint has type \(\theta_s\) by Smith reduction. At \(s=t\) the intersection is the unique intermediate lattice. At \(s=0\) the intermediate lattices are kernels of projective primitive rows modulo \(\pi^t\), giving \(q^{(t-1)(b-1)}[b]_q\). In the only remaining case \(s=1,t=2\), choose a basis of \(M\) with \(L=\langle \pi e_1,e_2,\ldots,e_{b-1},\pi^{-1}e_b\rangle_O\). On \(M\cap L\) the intermediate row modulo \(\pi\) must be a unit on \(\pi e_1\) and \(e_b\), since each is the \(\pi\)-multiple of a lift of a quotient generator at one endpoint. This condition also suffices for cyclicity. Normalizing the first reading to one gives \((q-1)q^{b-2}\) choices. In rank one the steps are inverse central shifts, and rank zero has the stated empty-sum convention.

We evaluate the primitive endpoints directly, by peeling one pair from the inner seed. This also computes its cyclic product by (29). At each stage write the reference lattice as \(O\oplus O^m\oplus O\) with \(m=n-2\) on the first peel. The two next marks in \(O^m\) are denoted \(v',\alpha'\). For more than one remaining pair \(\alpha'(v')=0\), and for the last pair \(v'=z_L,\ \alpha'=z_L^*\), so \(\alpha'(v')=1\). The two peeled links have unit coefficients.

Let \(M=O\oplus O^m\oplus O\). For a type-\(\theta_2\) endpoint choose an oriented row \(r_{\rm row}\) modulo \(\pi^2\), meaning a surjection \(M/\pi^2M\to O/\pi^2O\) with kernel \((L\cap M)/\pi^2M\). Choose an oriented pole column \(y\), meaning a generator of \(\pi^2(L+M)/\pi^2M\). The choices are independent up to multiplication by units of \(O/\pi^2O\) on each side. For chosen lifts of both, the complement described in §14 fixes a unique \(\delta\bmod\pi^2\). Containment of the first vector and integrality of the last covector permit lifts \(r_{\rm row}=(0,R,b_f)\) and \(y=(a_e,C,0)^{\mathsf T}\). Then
\[
 L=\{v+c y/\pi^2:\ v\in M,\ c\in O,\ r_{\rm row}v\equiv\delta c\bmod\pi^2\},
 \qquad RC\equiv0\bmod\pi^2 .
\]
Every such pair of primitive residues and central digit gives a type-\(\theta_2\) endpoint. For the given \(L\) there are \((q^2-q)^2\) oriented triples. In each scalar coordinate a residue modulo \(\pi^2\) is a fixed lift of its residue modulo \(\pi\) plus \(\pi\) times a lift of an upper digit in \(\mathbf k\). The same convention applies entrywise to rows and columns. If the lift of the pole changes by \(\pi^2 w\) with \(w\in M\), then \(\delta\) changes by \(-r_{\rm row}w\).

Set \(i=\min(2,\operatorname{ord}R)\), \(j=\min(2,\operatorname{ord}C)\), \(e=\delta+RC/\pi^2\). The last covector admits a section with value one if and only if \(i=0\) or \(\delta\) is a unit. The equation for its pole coefficient \(g_1\) is \(\delta g_1\equiv b_f\bmod\pi^i\), and \(b_f\) is a unit if \(i>0\). In its kernel the first vector is primitive if and only if \(j=0\) or \(e\) is a unit. In fact a lift of the first vector divided by \(\pi\) requires \(Cc\in\pi^2 O^m\), \(ec\equiv0\bmod\pi^2\) and \(a_ec/\pi^2\equiv1/\pi\bmod O\). For \(j=0\) this is impossible, while for \(j>0\) the last condition fixes \(c\) of valuation one as \(a_e\) is a unit. The two criteria are therefore valid also at zero pivots.

The quotient lattice in the middle is given by (23) with \(X=R,\ y=C/\pi^2\), and has depth \(\max(0,2-i-j)\). On its seed support a lift of \(v'\) has pole coefficient \(h_1\) satisfying \(Ch_1=0\bmod\pi^2\) and \(eh_1=Rv'\bmod\pi^2\). The first reading of this lift is \(a_e h_1/\pi^2\bmod O\). The other reading, from the last section, is \(\alpha'(C)g_1/\pi^2\bmod O\). One can take \(h_1=0\) for \(j=0\) and \(g_1=0\) for \(i=0\). For the other cases the equations use the corresponding unit pivot. Independence of the lift follows from primitivity and \(\alpha'(C)\in\pi^{2-i}O\), the latter by (23). The peeled phase is \(\psi_0((A_0a_e h_1+B_0\alpha'(C)g_1)/\pi^2)\) with the unit link coefficients for this pair. The rest of the phase is that of the quotient seed. At its endpoint the two marks require the lattice to split off \(Oz_L\).

For \((0,0)\) both links are integral and the quotient depth is two. At fixed oriented quotient data \(a_e,b_f\) each have \(q^2\) choices. The endpoint and quotient orientation multiplicities are the same, so the weight per quotient lattice is \(q^4\).

For \((0,1)\) write \(C=\pi C_0,\ R=R_0+\pi R_1\) and fix the oriented depth-one quotient data \(\bar C_0,\bar R_0,\delta_0\) as in §15. On quotient support the remaining phase is
\(\chi(\overline{A_0a_e}\beta/e_0)\), with \(\beta=\overline{Rv'/\pi}\), \(e_0=\delta_0+\overline{RC_0/\pi}\ne0\), and \(a_e\) a unit. When \(\bar C_0,\bar v'\) are independent the sum over \(\beta\) vanishes even for fixed \(e_0,a_e\). At a parallel pole choose \(C_0=\widetilde\zeta v'\). Primitivity of \(v'\) gives \(\delta_0\ne0\) as in §15. The relation \(e_0=\delta_0+\zeta\beta\) gives one allowed \(e_0\) with \(\beta=0\). Summing over \(e_0\) and the residue of \(a_e\) gives \((q-1)-(q-2)=1\). There are \(q^{m-1}\) other row digits, \(q^2\) choices of \(b_f\), \(q\) upper digits each of \(a_e,\delta\), and \((q-1)^2\) quotient orientations. Dividing by \(q^2(q-1)^2\) for the full endpoint gives \(q^{m+1}\) per supported marked pole. The dual elimination gives this weight for \((1,0)\) on the dual pole. With another pair left, the two marked graph sums are \(-T\) each by §15. At the last pair the marked poles are excluded by the integral \(z_L^*\)-projection and its dual condition, so these strata give zero.

In the depth-zero strata \((0,2),(2,0)\), one link is zero and the sum of the other over primitive rows or columns modulo \(\pi^2\) is zero. Indeed the sums over all vectors and over vectors divisible by \(\pi\) both vanish by the primitive next mark and the unit coefficient. In \((1,2),(2,1)\) the nonzero residue-vector sum is \(-1\). Primitivity of the oriented row and column forces both outside entries to be units, and the central pivot is a unit by (22) on the quotient. These three entries have \((q^2-q)^3\) choices. Dividing by the \((q^2-q)^2\) orientations gives signed total \(-(q^2-q)\) in each stratum. In \((2,2)\) both outside entries and the pivot are units, giving \(q^2-q\).

For \((1,1)\) put \(R=\pi U,\ C=\pi V\), and work over \(\mathbf k\) with \(e_0=\delta_0+UV\) and \(e_0,\delta_0\ne0\). Absorb the two link coefficients into the unit residues \(a_1,b_1\) of \(a_e,b_f\). The phase is \(\chi(a_1Uv'/e_0+b_1\alpha' V/\delta_0)\). After upper digits and orientation division the coefficient is \(q\) times the average over \(a_1,b_1\in\mathbf k^\times\) of the vector and central sums. Complete the vector sums and Fourier-expand the incidence as in (26). The zero frequency vanishes. For a nonzero frequency \(\nu\), the \(U\)-sum forces \(V=-a_1v'/(\nu e_0)\), with factor \(q^{m-1}\) including Fourier normalization. The phase is
\(\chi(\nu(\delta_0-e_0)-a_1b_1\alpha'(v')/(\nu e_0\delta_0))\).
When \(\alpha'(v')=0\) the central unit sums have product one at each nonzero frequency. When \(\alpha'(v')=1\) the unit average of the extra character is \(-1/(q-1)\) at each fixed \(\nu,e_0,\delta_0\). The complete averages are therefore \((q-1)q^{m-1}\) and \(-q^{m-1}\), respectively. Each zero-vector locus has sum zero and their intersection has \(q-1\) terms. Removing both loci and including the factor \(q\) gives \((q-1)q^m+q(q-1)\) and \(-q^m+q(q-1)\). The other depth-zero strata cancel \(q(q-1)\).

With the flag exhausted the evaluations are \(H_2^{(k)}T\) on the smaller lattice. For a flag of length \(d\) the depth-two coefficient gains \(q^4\) at each peel. The identity coefficient \(I_d\) is \(-q^{k+1}\) at \(d=1\). For \(d>1\) the depth-zero scalar and the two marked graph sums give
\(I_d=q^4 I_{d-1}+(q-1)q^{k+2d-1}-2q^{k+2d}\).
It follows, also using (14) at depth one, that
\[
 B_{\mathfrak q,2}=q^{4d}H_2^{(k)}-q^{n-2}[2d-1]_q\operatorname{Id},
 \qquad
 B_{\mathfrak q,1}=q^{2d}H_1^{(k)}-[2d]_q\operatorname{Id}.
 \tag{30}
\]
In particular the cyclic product on the inner seed has the value
\[
 \begin{split}
 (Q_{+,2}^{(n)}Q_{-,2}^{(n)}\Phi_T)(1)
 &=q^{4d}C_{+,2}C_{-,2}T
   +(q-1)^2q^{n+2d-3} C_{+,1}C_{-,1}T\\
 &\quad+(q^{2n-2}+q^{2n-4})T .
 \end{split} \tag{31}
\]
To see this from (29)–(30), the coefficient on \(H_1^{(k)}\) is \((q-1)q^{n+2d-2}\) on both sides, since \(n=k+1+2d\). For the scalar use \([n]_q=[2d+1]_q+q^{2d+1}[k]_q\), then \([2d]_q=[2d-1]_q+q^{2d-1}\). The endpoint with \(d=1\) in (30) uses the nonzero pairing of its two surviving marks and thus accounts for the last-pair contribution to (31).

Substitution into (28) gives the full depth-two operator
\[
 \begin{split}
 {\cal O}_{\mathfrak q,2}
  &=(q^2-q)^2\big(q^{4d}H_2^{(k)}
                     -q^{n-2}[2d-1]_q\operatorname{Id}\big)\\
  &\quad+2q^n(q-1)^2\big(q^{2d}H_1^{(k)}
                     -[2d]_q\operatorname{Id}\big)
         +3\big(q^{2n}-(q-1)q^n\big)\operatorname{Id}.
 \end{split} \tag{32}
\]
It holds for every unit part \(a\) in the original compact comparison units. All operators here are the unaveraged right coset sums on the original second column, including in ranks \(k=0,1\) with the conventions of (29).

## 17. Positivity and split Satake bounds on the original column space

Put \(P_j=C_{+,j}C_{-,j}\) and write \(\operatorname{Id}\) for the identity on the original column space. By (29) in rank \(k\), the coefficient on \(P_2\) in (32) is \(q^{4d+2}(q-1)^2\). On \(P_1\) it is
\(2q^{n+2d}(q-1)^2-q^{4d+k}(q-1)^3=q^{4d+k}(q-1)^2(q+1)\).
The scalar in (32) before subtracting the returns from these two products is \(3q^{2n}-q^{4d+k}(q-1)(2q+1)\), using \((q-1)[b]_q=q^b-1\). The returns subtract \(q^{4d+k}(q-1)^2(2q+1)[k]_q\). With \(n=k+1+2d\), this gives
\[
 \begin{split}
 {\cal O}_{\mathfrak q,2}
 &=q^{2n-2}(q^2+q+1)\operatorname{Id}
   +q^{4d+k}(q-1)^2(q+1)P_1
   +q^{4d+2}(q-1)^2P_2 .
 \end{split}\tag{32a}
\]

Use the full definite Petersson space of §10 with its original infinity type, stabilizer weights and coefficient metric, and the fixed product level refining the old levels and character kernels. Right translation is unitary on the ambient Petersson \(L^2\) space of \(H(F)\backslash H(\mathbb A_F)\). The bi-hyperspecial coset sums preserve the fixed column space. With the hyperspecial compact of mass one, inversion of the kernel exchanges \(C_{+,j}\) and \(C_{-,j}\), so \(C_{-,j}=C_{+,j}^*\) for the original stabilizer weights. In particular \(\langle P_jT,T\rangle_C=\|C_{-,j}T\|_C^2\) and (32a) gives
\(\langle {\cal O}_{\mathfrak q,2}T,T\rangle_C\ge q^{2n}(1+q^{-1}+q^{-2})\|T\|_C^2\).
This bound holds before imposing any spectral hypothesis. It is a bound for the quadratic form in the Petersson metric. The orbital term uses a pairing of the actual transported evaluations that can have distinct arguments.

For \(k\ge1\), let \(H_{(1,1)}\) be the spherical sum of sublattices with quotient \((O/\pi O)^2\), empty if \(k=1\). The nested sublattice count gives \(C_{+,1}^2=C_{+,2}+(q+1)H_{(1,1)}\). Indeed, for an endpoint of index \(q^2\), intermediate sublattices correspond to length-one submodules of its quotient. The cyclic quotient has one and the elementary quotient has \(q+1\).

To compute both minuscule eigenvalues, consider sublattices of \(O^k\) with elementary quotient of rank \(u=1,2\), \(u\le k\). In the upper triangular reduced basis, the diagonal is \(\pi\) at the indices \(J\) of size \(u\) and \(1\) elsewhere. Reduction modulo \(\pi\) forces the entries from later columns in \(J\) to earlier rows in \(J\) to vanish, since the lattice contains \(\pi O^k\). The free entries are residues in each row \(i\in J\) and column \(j>i\) outside \(J\), by triangular elimination. There are \(q^{\sum_{i\in J}(k-i)-\binom u2}\) choices. In normalized Satake coordinates \(\alpha=(\alpha_1,\ldots,\alpha_k)\) for the selected half, each such lift contributes the monomial \(\prod_{i\in J}\alpha_i\) times the square root of the upper triangular modulus, \(q^{-\sum_{i\in J}(k+1-2i)/2}\). Their product with the lift count is \(q^{u(k-u)/2}\) times the monomial. Thus \(C_{+,1}\) has eigenvalue \(q^{(k-1)/2}S_1\) with \(S_1=\operatorname{tr}\alpha\), and \(H_{(1,1)}\) has eigenvalue \(q^{k-2}e_2(\alpha)\) with \(e_2(\alpha)=\sum_{i<j}\alpha_i\alpha_j\). The nested identity gives \(q^{k-1}S_2\) for \(C_{+,2}\), with \(S_2=S_1^2-(1+q^{-1})e_2(\alpha)\). [Macdonald, Chapter V][macdonald]

With \(z=q^{-1}\), (32a) and the Petersson adjoints give the normalized eigenvalue of \(q^{-2n}{\cal O}_{\mathfrak q,2}\) on each spherical eigenspace:
\[
 \lambda_2(\alpha)=1+z+z^2+(1+z)(1-z)^2|S_1|^2+(1-z)^2|S_2|^2 .
 \tag{32b}
\]
In rank zero both \(S_j\) are zero. In rank one \(|S_1|=|S_2|=1\) by unitarity, giving \(3-2z+z^2+z^3\). The formula needs no temperedness assumption. In a norm pairing each eigenvalue is weighted by the squared Petersson norm of the orthogonal projection of \(T\) to its eigenspace. In the dimension-normalized trace the weights are the eigenspace dimensions divided by the full dimension.

For the uniform upper bound assume the standard host conditions of §10 in positive rank. In particular \(k\) is even, \(E/F\) is CM and relatively unramified at finite places, \(H\) is the identity Hermitian group, and \(fk/2\) is even. As checked there, \(H\) is quasi-split at every finite place and definite at infinity. The compact lists are regular half-integer lists with no step-one pair at one real embedding. The numerical prescription in §10 gives gaps at least \(3D_{\rm word}\) at every embedding. The following argument also applies on any such fixed column space for which the indicated split transfer and infinitesimal-character hypotheses hold. Alternatively the uniform upper bound follows if split temperedness is given on the full column space at the good split places.

For every occurring constituent, Labesse's forward transfer in the form of Guerberoff's Theorem 2.2 matches the infinitesimal character and every split local constituent. Its definite-case hypotheses and the even-rank compatibility are the ones verified in §10. The two complex infinitesimal lists of the transfer are \(\{s_i\}\) and \(\{-s_i\}\). The residual classification of Mœglin–Waldspurger gives shifts \((l-1)/2-j\), \(0\le j<l\), in a discrete block of Speh length \(l\). For \(l>1\) the first list would contain a step-one pair. Thus the transfer is an isobaric sum of unitary conjugate-self-dual cuspidal blocks, with proper endoscopic sums allowed. [Labesse, *Changement de base CM et séries discrètes*, Corollaire 5.3 (volume record)][lab] · [Guerberoff, Theorem 2.2 and the remarks following it][guer] · [Mœglin–Waldspurger][mw]

At a good split place \(\mathfrak q\), take \(w\mid\mathfrak q\) in the chosen half of \(E\). The parameter there is the direct sum of those of the isobaric blocks. Trivial inertia and zero monodromy of the full spherical parameter imply the same on each block, so every block is unramified at \(w\). Each block of rank \(b\) inherits distinct half-integers in each infinitesimal list. In even rank these give regular algebraic weights by subtracting the rank-\(b\) half-sum of positive roots. In odd rank use a unitary conjugate-self-dual character with odd angular exponent at each real place, shifting the two complex exponents by opposite half-integers modulo integers. Choose that character unramified above the given split prime by the proof of Guerberoff's Theorem 2.3. The resulting block \(\pi\) is regular algebraic, cuspidal and conjugate self-dual and is unramified at \(w\). For the polarization in BLGGT, take the character on the totally real field to be \(1\) for even rank and \(\omega_{E/F}\) for odd rank. Its norm pullback is trivial and its real sign is \((-1)^b\). These are regular algebraic cuspidal polarized inputs to Theorem 2.1.1(2) of BLGGT. Choose the auxiliary coefficient characteristic \(\ell\) with \(w\nmid\ell\). Theorem 2.1.1(2) gives purity of \(\operatorname{rec}(\pi_w\otimes|\det|_w^{(1-b)/2})\). Its monodromy is zero, so the Frobenius eigenvalues all have the same modulus. Undoing the common local Langlands normalization keeps them equal, and unitarity of the central character forces their product to have modulus one. The unitary twist preserves the moduli. In rank one the same conclusion is immediate from unitarity. This proves pointwise split temperedness for every constituent of the fixed space. [Guerberoff, proof of Theorem 2.3][guer] · [Barnet-Lamb, Gee, Geraghty and Taylor, §2.1 and Theorem 2.1.1(2)][blggt]

On the tempered tuples, \(|S_1|\le k\) and \(|S_2|\le k+(1-q^{-1})\binom{k}{2}\), by expanding \(S_2=\sum_i\alpha_i^2+(1-q^{-1})e_2(\alpha)\). This bounds (32b) uniformly. It also bounds the two inner operators separately. For \(k\ge2\) the norms of \(P_1,P_2\) are \(O_k(q^{k-1})\) and \(O_k(q^{2k-2})\). Subtracting the return terms in (29) gives \(\|H_1^{(k)}\|\ll_k q^{k-1}\) and \(\|H_2^{(k)}\|\ll_k q^{2k-2}\), since \([k]_q\ll q^{k-1}\). Now (30) gives \(\|B_{\mathfrak q,2}\|\ll q^{2n-4}\) and \(\|B_{\mathfrak q,1}\|\ll q^{n-2}\), using \(4d+2(k-1)=2n-4\) and \(2d+k-1=n-2\). The scalar terms satisfy these bounds also for \(k=0,1\), where both \(H_j^{(k)}\) vanish. In particular
\[
 z_{\mathfrak q}:=q^{-2n}\|{\cal O}_{\mathfrak q,2}\|_{\rm op}\ll 1,
 \qquad w_{\mathfrak q}:=q^{-n}\|{\cal O}_{\mathfrak q}\|_{\rm op}
       \le k^2+3/2. \tag{33}
\]
For the second bound, (15) uses the trace of the same normalized Satake tuple, whose modulus is at most \(k\). Rank zero has the scalar in (15). The bounds are uniform in the good split prime, its chosen half and the unit part of \(\eta\). In particular (16) follows here from (33) and the fixed-field prime ideal upper bound. Both norms apply to the actual transported columns even when \(T\) has components in several eigenspaces.

## 18. Prime squares and cubefree numerators at all norms

Assume (H), \(d\ge1\) and the spectral hypotheses of §17, or its alternative full-space temperedness assumption. Let \(\mathcal P\) be the good split primes excluding \(\mathfrak p_v\) and the fixed exceptional set. Take \(\mathfrak a=\mathfrak b\mathfrak d^2\) with \(\mathfrak b,\mathfrak d\) coprime squarefree ideals supported on \(\mathcal P\), and write \(Q=N\mathfrak a\). Put \(w(\mathfrak b)=\prod_{\mathfrak q\mid\mathfrak b}w_{\mathfrak q}\), \(z(\mathfrak d)=\prod_{\mathfrak q\mid\mathfrak d}z_{\mathfrak q}\) and use \(c=M_{\rm ar}\sqrt{-D}\), \(C_M=(M_{\rm ar}\sqrt D)^f\) and \(W\) from (17).

The local sums (11) and (32) act on the second column before the original finite and real contractions. They are right spherical convolutions at distinct places, so their product preserves the common space and has norm at most \(Q^nw(\mathfrak b)z(\mathfrak d)\). The old finite tests use bounded evaluations on this same space with constants from the fixed class weights and level comparison. The evaluations contract the full product once. The \(J(F)\backslash J(\mathbb A_F)\) fibre carries its original measure once, and the exceptional places have bounded volume since \(\xi\) is a unit there. At the probe the effective parameter \(p\lambda\) is a unit, so the orbit has the good-unit compact mass of §5. Dividing by \(D_p=c_u^Xp^{n+1}\|T\|_C^2\) gives the relative probe factor \(p^{-(n+1)}\). The common equal-word factor \(1/c_u^X\) cancels between the orbital and identity coefficients as in §1. At each real place (7) and the large-parameter bound of §3 together give the real factor
\(\prod_\sigma|\lambda_\sigma|^{-(n+1)}\min(|\lambda_\sigma|^\kappa,|\lambda_\sigma|^{-8})\).
The product \(R=\prod_\sigma|\lambda_\sigma|=C_MQ/p\) gives \(p^{-(n+1)}Q^n R^{-(n+1)}=C_M^{-(n+1)}/Q\). This is the same measure comparison as (17).

The ideal contributes only when \(\mathfrak a\mathfrak p_v^{-1}\) is principal, in which case its generators form a full unit orbit. Let \(P_+,P_-\) be the sums of the positive and the absolute negative parts of the coordinates \(\log|\lambda_\sigma|\). The remaining real product equals \(\min(R^\kappa,R^{-8})\exp(-(\kappa+8)\min(P_+,P_-))\). In the shell \(j\le\min(P_+,P_-)<j+1\), each coordinate has modulus at most \(|\log R|+j+1\). The log-unit lattice in the hyperplane of sum \(\log R\) has \(O_F((1+|\log R|+j)^{f-1})\) points in this box uniformly in its translate, by packing translates of a fundamental parallelepiped. The unit torsion has fixed finite size. Summing the shells proves
\[
 \frac1{D_p}\sum_{(\xi)\mathfrak p_v=\mathfrak a}|I_p(c\xi)|
 \ll_{\rm fixed}\frac{w(\mathfrak b)z(\mathfrak d)}{Q}\,W(C_MQ/p).
 \tag{34}
\]
This includes every generator sign and allows unbounded individual embedding sizes. The modulus is taken on each rational class after the signed integral. [Dirichlet's unit theorem][milne]

**Single prime squares.** Such a numerator requires \([\mathfrak q]^2=[\mathfrak p_v]\) in the ordinary ideal class group. Dropping the class and split restrictions for the positive upper bound, (33) and the prime ideal upper bound give
\(\sum_{X<q^2\le2X} z_{\mathfrak q}/q^2\ll X^{-1/2}/\log(2X)\) for \(X\ge2\). Thus a fixed band \(ap\le Q\le bp\), \(0<a<b<\infty\), contributes \(O(p^{-1/2}/\log p)\) in identity units. At all norms (34) gives the following bound for any \(0<\kappa\le1/2\) for which (7) holds at every real place of the fixed word. The second line requires (7) with \(\kappa=1/2\) for this same nonempty inner flag \(d\ge1\). Section 4 proves the endpoint for \(d=0\).
\[
 \frac1{D_p}\sum_{\mathfrak a=\mathfrak q^2,\ \mathfrak q\in\mathcal P}
                 \ \sum_{(\xi)\mathfrak p_v=\mathfrak a}|I_p(c\xi)|
 \ll_{\rm fixed}
 \begin{cases}
 p^{-\kappa}(1+\log p)^{f-1},&0<\kappa<1/2,\\
 p^{-1/2}(1+\log p)^{f-1}(1+\log\log(3p)),&\kappa=1/2 .
 \end{cases} \tag{35}
\]
For \(X\le p\) the dyadic bound is \(O(p^{-\kappa}X^{\kappa-1/2}(1+\log(p/X))^{f-1}/\log(2X))\). The powers form a geometric sum when \(\kappa<1/2\) and the dyadic denominators give \(O(1+\log\log(3p))\) at equality. For \(X>p\) the exponent \(8+1/2\) gives geometric decay, including the polynomial log in \(W\). The fixed factor \(C_M\) changes the bound only by a fixed constant. [Fixed-field prime ideal upper bound][cft]

**Cubefree products.** Write \(s=\omega(\mathfrak b)\) for the number of simple prime factors. The squared part has a convergent harmonic moment for any \(0<\nu<1/2\), by (33) and convergence of the ideal zeta function above 1:
\[
 \sum_{\mathfrak d\ {\rm squarefree}}
       \frac{z(\mathfrak d)}{(N\mathfrak d^2)^{1-\nu}}
 =\prod_{\mathfrak q\in\mathcal P}\bigl(1+z_{\mathfrak q}/q^{2-2\nu}\bigr)<\infty .
 \tag{36}
\]
Here the sum uses support in \(\mathcal P\). With \(W(C_M x)\ll h(x)=\min(x^{\kappa/2},x^{-4})\), the terms \(s=0\), including the unit ideal when present, have total \(O(p^{-\min(\nu,\kappa/2)})\). Indeed \(h(x)\le x^{\min(\nu,\kappa/2)}\), so (36) applies after taking that power of \(p^{-1}\) out of (34).

For \(X<Q\le2X\) with \(X\ge4\) and \(s\ge1\), first fix the squared part with \(D_2=N\mathfrak d^2\le\sqrt X\). The simple band \(X/D_2<N\mathfrak b\le2X/D_2\) has lower endpoint \(X/D_2\ge2\), so (19) applies. Dropping the coprimality condition enlarges the upper bound. Then \(\log(X/D_2)\ge\frac12\log X\), and \(H(2X/D_2)\le H(2X)\), where \(H\) is the harmonic sum from §12. Summing \(z(\mathfrak d)/D_2\) costs a fixed constant by (36). For \(D_2>\sqrt X\), the sum of those harmonic weights is \(O(X^{-\nu/2})\) by (36). Summing all simple harmonic weights with norm at most \(2X\) costs at most \(\exp H(2X)\ll(\log(3X))^C\), uniformly in a cap on \(s\). This gives an error \(O(X^{-\nu/2}(\log(3X))^C)\) on the band, before the real weight.

For \(Q<p^{1/2}\) the full harmonic product is \(O((\log p)^C)\), from (36) and the simple product of §12, and \(h(Q/p)\le p^{-\kappa/4}\). For \(Q>p^2\) the same product bound up to each band endpoint and \(h(Q/p)\le(Q/p)^{-4}\) give \(O(p^{-4}(\log p)^C)\) after summing the bands. For the remaining range \(p^{1/2}\le Q\le p^2\), intersect the dyadic bands \(X<Q\le2X\) with that range. Each such band has \(X\ge p^{1/2}/2\). The error from \(D_2>\sqrt X\) is \(O(p^{-\nu/4}(\log p)^C)\) after weighting, as the suprema of \(h(Q/p)\) over those dyadic bands have bounded sum. The terms with \(D_2\le\sqrt X\) have (19) with \(C\) increased by a fixed factor. There \(\log X\gg\log p\), \(H(2X)\le C_2\log\log p\), and §12's factorial estimate applies without a squared-factor count. Hence the sum of (34) over the stated cubefree products is
\[
 \begin{cases}
 O_{{\rm fixed},J_*}\big((1+\log\log p)^{J_*-1}/\log p\big),
       &0\le s\le J_*,\quad J_*\ge1\ \text{fixed},\\
 O_{\rm fixed}\big((\log p)^{-1/2}\big),
       &0\le s\le\lfloor\beta\log\log p\rfloor
         \quad\text{for some fixed }\beta>0 .
 \end{cases} \tag{37}
\]
For the growing cap one can choose \(0<\beta<C_2\) with \(\beta(1+\log(C_2/\beta))\le1/4\), as in §12. Both bounds include all squared factors and all norms.

Equations (32)–(37) concern the fixed pair of moved seeds, the stated good split support away from the probe, and the original column and Petersson weights. The global estimates use (H) and the fixed smaller-group spectrum. Section 19 verifies (H) for the numerical Paper V packet. Section 13 applies independently to the high-norm tail with arbitrary finite support.

**Exact local checks.** From the directory containing the manuscript, run

```bash
python3 -I -S -B check_prime_square_inner_exact.py --outer
```

The checker reads both outer phases and the inner phase from the compact eliminations, then reduces the phase histograms by the cyclotomic polynomial. At \(q=2,\ d=1\), the signed contributions by middle depth \(0,1,2\) are \((168,-48,-8)\) for \(k=0\) and \((720,-96,-16)\) for \(k=1\). The complete signed values in compact comparison units are \(112\) and \(608\), respectively, in agreement with (32) and (32a). The replay also checks the inner signed coefficients and a supported nonunit-pivot packet with two distinct \(\mathrm{GL}_2\) output lattices.

## 19. The real decay bound for the numerical Paper V packet

**Theorem.** Fix the host, word and measures in §1. At a real place let the signed Harish-Chandra parameter, compact representation and lowest vector be those of the numerical Paper V packet. Use the continuous representative of its nonzero quotient-normalized wave and the full ambient formal-degree reproducer for its prescribed unit vector. Paper V specifies this reproducing identity among the release inputs after (6), preceding Proposition 3 in §3. Then (H) holds at that place with
\[
       A_{\rm c}=10r^2,\qquad b_G=2p_+p_-+1,\qquad B=A_{\rm c}-2b_G ,
       \quad (p_+,p_-)=(k+\rho,\rho+1).
       \tag{38}
\]
These exponents work simultaneously at the real places. The implied constants can depend on the fixed packet. Thus (7), the small-numerator estimate of §1 and the arbitrary-support tail of §13 apply to these data. On the fixed host with the finite spectrum specified in §§10 and 17, this also gives the prime-square and cubefree conclusions of §18, with the indicated cap on the number of simple factors. The stationary-phase endpoint for a nonempty inner flag remains a separate hypothesis wherever explicitly used.

**Numerical data.** Write \(N_0=r=p_++p_-\), and continue to write \(n=r-2\) as in (H). The compact rank \(k\) is even. In decreasing order the ambient parameter \(\lambda=(a_0,\ldots,a_{k-2},-b_0,\ldots,-b_{2\rho+1})\) has a positive head and alternating tail signs beginning with positive. The compact parameter \(s_0,\ldots,s_{k-1}\) interlaces the head strictly, with \(s_i>a_i>s_{i+1}\) and \(s_{k-1}>-b_0\). At each real place the numerical choice requires \(b_{j+1}-b_j\ge C_lN_0^{19}f^5 L\), with \(C_l\ge16,\ L>1\), and \(N_0\ge1801\). These are inequalities on the input weights. Every pair of opposite signature is separated by \(h=16N_0^{19}\) or more, since a negative tail entry is at least one increment below \(-b_0\). In the selected range \(m=2\rho+2\ge C_l\), so the one-line geometry of §4 does not furnish the endpoint for this specialization. [Paper V, §§2–3][v]

**The lowest-type coefficient.** Write \(p=p_+\), \(q=p_-\) within this proof. Order the orthonormal signature frame by decreasing \(\lambda\), let \(K=U(p)\times U(q)\) in its indicated positions and give \(K\) probability Haar. Put \(\rho_0=((N_0+1-2i)/2)_{i=1}^{N_0}\), \(\mu=\lambda+\rho_0\) and \(\mu_{N_0+1}=0\). Write \(\rho_c\) for the half sum of compact positive roots in this order. The discrete series \(\sigma\) of the signed parameter has lowest compact type \(\tau\) of highest weight \(\Lambda_K=\mu-2\rho_c\). For the leading minor \(\delta_j\) and the Hermitian projector \(P\) onto the highest line of \(\tau\), set
\[
 \Phi(Z)=\prod_{j=1}^{N_0}\delta_j(Z)^{-(\mu_j-\mu_{j+1})},\qquad
 F(Z)=\dim(\tau)\int_K\Phi(k^{-1}Zk)\,\tau(k)P\tau(k)^{-1}\,dk .
\]
The integral powers and compactness give holomorphy near each positive Hermitian \(Z\). In the polar decomposition \(g=k_0 e^X\), \(X=X^*\) has entries only between opposite signatures. Define \(C(g)=\tau(k_0)F(e^{-X})\). Compact conjugation and Schur orthogonality give \(C(k_1gk_2)=\tau(k_1)C(g)\tau(k_2)\) and \(C(1)=I\).

First bound this explicit function. For any \(K\)-conjugate \(Y\) of \(-X\), write \(D_Y\) for the additive action of \(Y\) on an exterior power and put \(R=\|Y\|_{\rm HS}\). The spectral probability measure of \(D_Y\) at the unit prefix wedge \(e_1\wedge\cdots\wedge e_j\) has exponential moment \(\delta_j(e^{tY})\) at \(t\). Its mean is zero and its second moment is \(V_j=\sum_{a>j,\,b\le j}|Y_{ab}|^2\), by acting on each wedge factor once. Its support lies in \(|x|\le\sqrt{2q}\,R\), by the trace-norm bound for \(Y\), of rank at most \(2q\). For \(R>0\) put \(u=\min(1,1/(\sqrt{2q}R))\). On this support \(e^{ux}\ge1+ux+(ux)^2/3\). Since \(u^2 V_j\le1\), taking the logarithm and then using convexity between \(0,u,1\) gives \(\log\delta_j(e^Y)\ge uV_j/4\). The final determinant is one. Each pair \(b<a\) contributes to the cuts \(b,\ldots,a-1\), with weight \(\mu_b-\mu_a\ge h\) whenever \(Y_{ab}\ne0\). Hermitian symmetry gives \(\sum_{a>b}|Y_{ab}|^2=R^2/2\). Consequently
\[
 0<\Phi(e^Y)\le \exp[-(h/8)\min(R^2,R/\sqrt{2q})],\qquad
 \|C(g)\|\ll_{\rm fixed} Q(g)^{-\alpha},\quad
 \alpha=h/(8\sqrt{2q}).
 \tag{39}
\]
Here \(Q(g)=Q(g^{-1})=\exp(t_1)\) for the largest positive eigenvalue \(t_1\) of \(X\), with \(t_1=0\) at \(X=0\), and \(t_1\le R\). For the Cartan chamber \(t_1\ge\cdots\ge t_q\ge0\), the restricted root multiplicities \(2,2(p-q),1\) for \(e_i\pm e_j,e_i,2e_i\) bound the Haar density by \(C\exp(2\sum_i(N_0-2i+1)t_i)\). The sum of these coefficients is \(2pq\). Thus \(Q^{-b_G}\) is integrable on \(G\), and (39) gives both \(L^1\) and \(L^2\). The subgroup \(S\) is unimodular since \(H\) is compact. Integrating over a positive-measure quotient patch with bounded representatives \(z\), where \(Q(sz)\le Q(s)Q(z)\), gives \(\int_S Q(s)^{-b_G}ds<\infty\).

We identify \(C\) with the compression of \(\sigma(g)\) to the actual \(\tau\). For \(A\) in the complexified compact Lie algebra the two identities needed near the positive cone are
\[
 dF(Z)[ZA]=-d\tau(A)F(Z),\qquad
 dF(Z)[AZ]=-F(Z)d\tau(A).
 \tag{40}
\]
To prove their sum take \(A=A^*\), \(B_0=k^{-1}Ak=B_-+B_d+B_+\) in strict lower, diagonal and strict upper parts, and \(D=B_--B_+\). For \(y=k^{-1}Zk\) one has
\[
 B_0y+yB_0=[y,D]+(2B_-+B_d)y+y(2B_++B_d).
\]
The last two terms differentiate the product of minors by the scalar \(-2\langle\mu,\operatorname{diag}B_0\rangle\). For the projector, the upper part kills the highest vector and its adjoint kills the dual highest line. This gives \(d\tau(B_0)P+Pd\tau(B_0)=[d\tau(D),P]+2\langle\Lambda_K,\operatorname{diag}B_0\rangle P\). Thus the integral for the sum in (40), with all terms moved to the left, is the derivative of the integrand along \(kD\) plus \(-4\langle\rho_c,\operatorname{diag}B_0\rangle\) times the integrand. The latter scalar is the Haar divergence of \(kD\). Indeed, on a same-sign pair \(a<b\), use fields given by \(U=E_{ab}-E_{ba}\) and \(V=i(E_{ab}+E_{ba})\) with coefficients \(-\Re(B_0)_{ab},-\Im(B_0)_{ab}\), where the real and imaginary parts are of that entry. Differentiating \(B_0\) along each field gives \([B_0,U]\) or \([B_0,V]\). The pair contributes \(-2((B_0)_{aa}-(B_0)_{bb})\) to the divergence. Compact integration now gives zero. Compact conjugation gives the difference of (40) on skew-Hermitian matrices, and complex linearity gives both identities. For \(g'=k'e^{X'}\) near \(g=k_0e^X\), integrate the first identity from \(1\) to \(k'^{-1}k_0\) on a short compact path. It follows that \(C(g')=\tau(k_0)F((g')^{-1}k_0)\), with \(k_0\) held fixed.

The right Lie action in this last formula is \(-L_A\) on the matrix argument, where \(L_A f(Z)=\partial_t f(e^{tA}Z)|_0\). Lower triangular root operators annihilate \(\Phi\) and its diagonal weight is \(\mu\). Reversing the order by the longest permutation \(w_0\) makes it highest of weight \(w_0\mu\), with infinitesimal character \(w_0\mu+\rho_0=w_0\lambda\). Central differential operators commute with each compact conjugation in the integral. By real Plancherel the square-integrable entries of \(C\) lie in discrete-series coefficient spaces of that joint character. Indeed in each proper-parabolic Plancherel family the split parameter varies with absolutely continuous measure in positive dimension, while fixing its infinitesimal character restricts it to finitely many points. This support argument applies to the central equations in the distribution sense.

For completeness, let \(\lambda'\) be any compact-dominant member of that Weyl orbit, \(\rho'\) the full Weyl vector in its chamber, and \(\Lambda'=\lambda'+\rho'-2\rho_c\). By the Blattner formula every occurring compact highest weight \(\nu\) satisfies \(w(\nu+\rho_c)=\Lambda'+\rho_c+\beta\) for some compact Weyl element \(w\) and sum \(\beta\) of positive noncompact roots. Compact dominance gives
\[
 \|\nu+2\rho_c\|\ \ge\ \|w(\nu+\rho_c)+\rho_c\|
 =\|\lambda'+\rho'+\beta\|\ \ge\ \|\lambda'+\rho'\|.
\]
Equality requires \(w=1,\ \beta=0\) by strict dominance. The norm on the right is the same for every member of the orbit, and \(\Lambda_K\) attains it. Thus an occurrence of \(\tau\) determines \(\lambda'+\rho'=\Lambda_K+2\rho_c\), hence first the chamber and then \(\lambda'=\lambda\). The lowest type has multiplicity one on each side, also by the formula. In the two-sided coefficient space the covariance determines the endomorphism-valued compression up to one scalar, and \(C(1)=I\) fixes it. In particular (39) holds for \(c_w(g)=\langle w,\sigma(g)w\rangle\) for the prescribed unit lowest vector \(w\), with the pairing linear in its second variable. [Harish-Chandra, Plancherel formula][hc-real] · [Hecht–Schmid, Blattner formula][blattner-real]

**Differentiation.** Use the trace form \(\Re\operatorname{tr}(AB)\) and orthonormal bases \(P_i,K_j\) on the Cartan summands, using minus this form on the compact summand including its center. The left-invariant elliptic operator
\[
 \mathcal D=\sum_i R_{P_i}^2+\sum_j R_{K_j}^2
   =\Omega_G+2\sum_jR_{K_j}^2,\qquad
 R_A f(g)=\partial_t f(g\exp(tA))|_0
\]
acts by a fixed scalar on the coefficients with right vector in \(\tau\), by the two Casimir identities. For any fixed right differential word \(D_1\), interior elliptic estimates and Sobolev embedding on two nested balls about \(1\) give \(|D_1 c_w(g)|\le C_{D_1,\lambda}\sup_{u\in V}|c_w(gu)|\) with one relatively compact ball \(V\). Apply the estimates to \(u\mapsto c_w(gu)\), which has the same differential equation for every \(g\). Since \(Q(gu)\asymp_V Q(g)\), all these derivatives have the exponent in (39). The first-slot translate \(c_w(z^{-1}g)\) has the same bounds for each fixed \(z\). Right translates change the directions by a fixed adjoint action. The inverse coefficient is its conjugate, so left derivatives of \(c_w\) also obey this bound. Such a left derivative leaves the right compact type and differential equation intact. Applying the same interior estimate gives the bound for mixed derivatives of any fixed order, uniformly for translates in compact sets.

**The ordinary kernel on the physical quotient.** Write \(\vartheta(hn)=\pi(h)\psi(n)\) for the compact unitary action with the fitted Bessel character. Its links have the prescribed nonzero coefficients \(4\pi/g_{\rm lev}\), and the marked line has norm \(-T\). Work in \(\mathcal H=L^2(S\backslash G,E_\vartheta;d\nu)\) with \(W(sx)=\vartheta(s)W(x)\) and the physical Weil measure. Let \(d_\sigma\) be the formal degree for the ambient Haar \(dg\), and set \(e=d_\sigma\overline{c_w}\). The projection in the packet specification is \(\mathcal P=R(e)\) for right translations. Schur orthogonality gives \(e^*=e\) and \(e*\delta_g*e=c_w(g)e\). Here the integral is absolutely defined since \(e\in L^1(G)\). For example, in the convolution at \(t\) the two conjugated coefficients are \( \overline{c_w(y)}\) and \(\overline{c_w(g^{-1}y^{-1}t)}=\langle\sigma(t)w,\sigma(y)\sigma(g)w\rangle\). Schur integration gives \(c_w(g)\overline{c_w(t)}/d_\sigma\) before the two factors of \(d_\sigma\). Taking \(g=1\) gives an orthogonal projection. In the product Haar of Paper V's Proposition 3 the full reproducer is \(\mathcal P_\infty=\bigotimes_\ell R(e_\ell)\), with \(e_\ell=d_{\sigma_\ell}\overline{c_{w_\ell}}\) at each place. If \(\mathcal P_\infty W_\infty=a W_\infty\) with \(a\ne0\), idempotence gives \(a=1\). Equality of norms on this nonzero pure tensor then forces every factor into its local range. [Paper V, §3, release inputs after (6), preceding Proposition 3][v]

For \(u\) in that range, \( \langle u,R(g)u\rangle=\|u\|^2c_w(g)\). Accordingly \(\sigma(g)w\mapsto R(g)u\) extends linearly and continuously to an intertwiner \(T_u\), by the equality of Gram matrices of translates. On smooth vectors \(v\), evaluation \(v\mapsto(T_u v)(1)\) is a continuous \(S\)-map to \(E_\vartheta\). Indeed a smooth Hilbert section and each right Lie derivative lift to locally square-integrable functions on \(G\) by Weil disintegration on bounded charts. Sobolev embedding on a smaller chart controls evaluation by finitely many Hilbert derivative norms. Translating the evaluation reconstructs \(T_u v(x)=(T_u\sigma(x)v)(1)\). Hence \(u\mapsto[v\mapsto(T_u v)(1)]\) injects the range into \(\operatorname{Hom}_S(\sigma^\infty,E_\vartheta)\). After pairing with \(\pi^\vee\), real Bessel multiplicity one bounds this dimension by one. The specified nonzero reproduced wave spans the range. [Sun–Zhu and Jiang–Sun–Zhu multiplicity bound as stated in Xue, §2.2, before Theorem 2.2][xue]

In these measures define
\[
 \mathcal A_z(x)=\int_S c_w(z^{-1}sx)\,\vartheta(s)^{-1}\,ds,\qquad
 d_\sigma\,\mathcal A_z(x)=\frac{W(x)W(z)^*}{\|W\|_{L^2(d\nu)}^2}.
 \tag{41}
\]
To prove the equality, apply \(\mathcal P\) to a smooth quotient test of compact support. In the integral at \(z\) write \(zy=sx\). The resulting kernel is \(d_\sigma\mathcal A_z(x)^*\), by the conjugate in \(e\) and the left covariance of the test. The ordinary side integral and its differentiated versions converge locally uniformly by (39), submultiplicativity and \(\int_S Q^{-b_G}<\infty\). The disintegration is absolute for the compactly supported test, and the continuous kernel is uniquely determined by such tests. Comparing with the continuous kernel of the projection onto \(W\) and taking adjoints proves (41) pointwise. Choose \(z\) with \(W(z)\ne0\) and apply (41) to \(W(z)\). This realizes the actual wave by a first-slot translate of the given \(w\), with phase \(\overline{\psi(n)}\) and compact action \(\pi(h)^{-1}\) under the integral. Its coefficient includes the actual local quotient norm, including any scalar assigned to this factor in normalizing the tensor.

The argument can equally start by constructing the local reproduced line. In Xue's model reverse both forms. The distinguished line becomes positive as required for even \(k\), the compact group becomes negative definite, and rescaling successive flag vectors with inverse conjugate rescalings on their partners matches the nonzero character links, starting at the marked line. On \(G\times H\) take \(\Pi=\sigma\boxtimes\pi^\vee\), with \(hn\mapsto(hn,h)\). Its parameter summands are \(\chi_{2\lambda_i}\) and \(\chi_{-2s_j}\), where \(\chi_t(z)=(z/|z|)^t\). For zero-based indices in the decreasing lists \(\lambda,s\), Atobe's signature rule gives labels \(-\varepsilon_i(-1)^i\) and \((-1)^j\), since \(-s_j\) has index \(k-1-j\) in the dual list. For \(\Psi_{\mathbb C}(z)=e^{2\pi(z-\bar z)}\) the central root number of \(\chi_t\) for odd \(t\) is negative precisely for \(t>0\). The rank shifts make every \(2(\lambda_i-s_j)\) odd. The required exponents of \(-1\) count \(s_j<\lambda_i\) and \(\lambda_i>s_j\) respectively. Interlacing gives \(k-1-i\) for \(i<k\) and zero thereafter in the first count, and \(j\) in the second. These give the two indicated labels. Xue's criterion therefore gives dimension one. Beuzart-Plessis's Theorem 7.2.1 gives a nonzero continuous regularized pairing. Its rank-one tests include translates of \(w\) in both slots since the closure of their linear span in the smooth topology contains all derivatives of the translates by difference quotients, hence the irreducible Harish-Chandra module and its smooth closure. For a rank-one smoothing test \(T_1\) the trace is \(\operatorname{Tr}(\Pi(s^{-1})T_1)\) integrated against \(\psi(s)\). Haar inversion on the unimodular side puts \(\overline{\psi(s)}\) on the matrix coefficient evaluated at \(s\), with compact slot \(\eta(\pi(h)^{-1}\xi)\). On these tests the pairing equals the ordinary integral in (41). Indeed the compactly supported dilation parametrix of §7.1 of that work expresses evaluation at \(1\) as \(\varphi_1*\Delta^m+\varphi_2\). The fixed finitely many conjugation derivatives and compact sets of translates involved there are bounded on the side by \(C Q(s)^{-\alpha}\). Fubini and the Haar Jacobian of the dilation in (7.1.2) thus give exactly the value of the ordinary integral. Some \(z,x,\xi\) have \(\mathcal A_z(x)\xi\ne0\). This also makes the projection nonzero by its continuous kernel on compact quotient tests. [Atobe, Theorem 2.1 and §2.2][atobe-real] · [Xue, §§2.1–2.2][xue] · [Beuzart-Plessis, Proposition 7.1.1, (7.1.2) and Theorem 7.2.1][bp-real]

A frame change \(j\) used for comparison has \(j(xy)=j(x)\varphi(y)\) and \(j(sx)=\theta(s)j(x)\). Thus \(j(z)^{-1}\theta(s)j(x)=\varphi(z^{-1}sx)\), and its compact module is identified by a fixed isometry. If model ambient Haar is \(\varphi_*dg\) and model side Haar is \(c_S\theta_*ds\), then \(d\nu_{\rm mod}=c_S^{-1}j_*d\nu\). Formula (41) consequently transports the side factor \(c_S\) and the quotient norm in inverse measures. It permits different local phases and the prescribed product normalization without changing the bound.

Finally \(\alpha\ge2N_0^{37/2}>10N_0^2\) since \(2q\le N_0\). With \(n=N_0-2\) the entire numerical requirement is
\[
 3b_G+\max\{N_0(N_0+8)+2,\ 3N_0+3\}
 \le \tfrac52N_0^2+8N_0+5<10N_0^2.
\]
Applying (39) and the derivative estimate under the physical side integral in (41), the representative argument of §2 gives \(\|D_1 W(g)\|\ll_{\rm fixed}\Lambda(g)^{-B}\) for the empty word and all right words through order four. This proves (38), including the bound for the far tail. For words with an unrestricted real parameter the theorem of §1 retains its stated hypothesis. A bound for (41) uniform as the fitted host or word varies, and its application to the common projected row of Paper III (21), require additional estimates.

Run the real-coefficient checks from the same directory.

~~~bash
python3 -I -S -B check_real_period_coefficient.py
~~~

The exact fixtures check exterior moments, triangular and central weights, physical Witt frames, and the inequalities in (38). The complex perturbation fixtures also test fixed compact factors, repeated boosts and changes of frame.

## 20. The common fibre and the old comparison primes

Fix one word of the ordinary Paper V host. Write \(N_0=N\cap J\), so that \(N=U\rtimes N_0\) and \(J=N_0\rtimes H\). In this section \(c_f=d_f x\) is the moved finite placement and \(K=K_2\). Let \([L]=L(F)\backslash L(\mathbb A_F)\), with counting measure on \(L(F)\). For \(L=U,N_0,N\) put \(V_L=\operatorname{vol}([L])\) in compatible Haar measures. The \(J\)-action on \(U\) preserves Haar. On the horizontal coordinates the unitary middle action has determinant of norm one and on the centre it is trivial. The unipotent action has determinant one. Applying the same calculation along the inner flag gives Haar preservation on \(N_0\) by \(H\). Use \(ds=dj\,du\) in \(j u\) order and \(dj=dn_0\,dh\) in \(n_0 h\) order, compatibly with the original \(dn\,dh\) and \(d\nu\) of §1. Projection of \([N]\) onto \([N_0]\) has fibre \([U]\), with changes of section preserving the fibre Haar. Thus \(V_N=V_{N_0}V_U\), with \(V_{N_0}=1\) for the empty inner flag. [Side groups and Weil measures][dil-hida]

**The Schur scalar.** Write \(\mathcal T\) for the column denoted by \(T\) in §§1–19, reserving \(T\) below for the word norm. The column is the intertwiner \(\mathcal T:E_\pi\to L^2([H])\) for the irreducible real compact type. In the original coordinates,
\[
 \mathcal T(\zeta)(h_\infty,h_f)=\ell_{h_f}(\pi(h_\infty)\zeta),
 \qquad \ell_{h_f}(\zeta)=\mathcal T(\zeta)(1,h_f).
\]
The rational left law makes this an automorphic function, and the right level law on \(K_H=H_f\cap xKx^{-1}\) uses \(\chi_2(x^{-1}(\cdot)x)\). For \(h'\in H_f\) let \(R(h')F(h)=F(h(1,h'))\) on the full \(L^2([H])\). It is unitary and commutes with the real compact action. With the first slot conjugated, Schur's lemma gives
\[
 \mathcal T^*R(h')\mathcal T=a_{\mathcal T}(h')1_{E_\pi},\qquad
 a_{\mathcal T}(1)=\frac{\|\mathcal T\|_{\rm HS}^2}{\dim E_\pi}>0,\qquad
 |a_{\mathcal T}(h')|\le a_{\mathcal T}(1).
 \tag{42}
\]
In particular \(\int_{[H]}\overline{\mathcal T(\zeta)(h)}\,\mathcal T(\zeta')(h(1,h'))\,dh=a_{\mathcal T}(h')\langle\zeta,\zeta'\rangle\). For representatives \(h_\alpha\) of \(H(F)\backslash H_f/K_H\) and \(\Gamma_\alpha=H(F)\cap h_\alpha K_Hh_\alpha^{-1}\) via the finite embedding, the squared Hilbert–Schmidt norm is
\[
 \operatorname{vol}(H_\infty)\operatorname{vol}(K_H)
 \sum_\alpha\frac{\|\ell_{h_\alpha}\|^2}{|\Gamma_\alpha|}.
\]
Indeed, on each slab the trace of the pointwise square is the squared evaluation norm, by the unitary compact and level actions. This is the volume-weighted class metric in the equal-word diagonal. [Column and seed definitions][dil-columns] · [Paper V, equal-word diagonal][v]

**The exact comparison.** Put \(C_{c_f}=S_f\cap c_f K c_f^{-1}\) and \(A_{c_f}=\mu_f(K)/\operatorname{vol}_{S_f}(C_{c_f})\). The compact base \(S_f\backslash S_fc_fK\) has mass \(A_{c_f}\), by applying the Weil formula to \(\mathbf 1_{c_fK}\). The inner integral of that indicator at \(c_fk\) is \(\operatorname{vol}_{S_f}(C_{c_f})\). On \(J_f\backslash S_fc_fK\) first integrate along \(J_f\backslash S_f\) using \(du_f\), then use that compact base. The common right character cancels in the product of the two seed readings. This uses the full placed intersection, including any coupled old conditions in it.

For \(b=b_\lambda\), \(\lambda\ne0\), write \(\Omega_f=\{u\in U_f:b_f^{-1}u c_f\in S_f c_fK\}\). On \(\Omega_f\) choose \(b_f^{-1}u c_f=n'h'c_fk'\). Define
\[
 \begin{split}
 \mathcal R_W(b)&=\int_{S_\infty\backslash G_\infty}\int_{U_\infty}
  \langle W(u_\infty y), W(b_\infty^{-1}u_\infty y)\rangle\,du_\infty\,d\nu(y),\\
 \mathcal F_{\mathcal T}(b,c_f)&=\int_{\Omega_f}
 \overline{\psi_f(u)}\,\psi_f(n')\,\chi_2(k')\,
 \frac{a_{\mathcal T}(h')}{a_{\mathcal T}(1)}\,du_f .
 \end{split}
 \tag{43}
\]
In the numerator of §1, take the common rational fibre \([J]\) over \(J(\mathbb A_F)\backslash G(\mathbb A_F)\). Insert \(j=n_0 h\) on the left of the representative \((u_\infty y,uc_f)\). Since \(b\) centralizes \(J\), the same \(j\) acts on both readings. The first seed is \(\psi(n_0)\psi_f(u)\mathcal T(W(u_\infty y))(h)\). The second is \(\psi(n_0)\psi_f(n')\chi_2(k')\mathcal T(W(b_\infty^{-1}u_\infty y))(h(1,h'))\). These follow by \(H\)-invariance of the radical character and the real compact intertwining law. The \(\psi(n_0)\) factors cancel and integration over the inner radical gives \(V_{N_0}\). Equation (42) then gives the signed real pairing in (43). A change of real section acts by translations and Haar-preserving conjugation on \(U_\infty\) and a common unitary \(J_\infty\)-action. The diagonal uses the full rational fibre \([S]\), so it gives \(V_N\) and \(h'=1\). Thus in the original measures
\[
 \begin{split}
 I_p(\lambda)&=A_{c_f}V_{N_0}a_{\mathcal T}(1)\,\mathcal R_W(b)\,\mathcal F_{\mathcal T}(b,c_f),\\
 D_p&=A_{c_f}V_N a_{\mathcal T}(1)\|W\|_{L^2(d\nu)}^2,\\
 \frac{V_U I_p(\lambda)}{D_p}&=
 \frac{\mathcal R_W(b)}{\|W\|_{L^2(d\nu)}^2}\,\mathcal F_{\mathcal T}(b,c_f).
 \end{split}
 \tag{44}
\]
The given wave has quotient norm one. By the product fibre measures, \(\operatorname{vol}([J])=V_{N_0}\operatorname{vol}([H])\) and \(\operatorname{vol}([S])=V_N\operatorname{vol}([H])\). In (44) the \(H\)-measure enters through the Schur form (42) with its class weights. Cauchy–Schwarz in \([H]\) bounds the absolute \(H\)-integral by \(a_{\mathcal T}(1)\|W(u_\infty y)\|\|W(b_\infty^{-1}u_\infty y)\|\), uniformly in \(h'\). The real estimates under (H), including the packet of §19, or the corresponding direct integrability, together with the finite support bound of §5 justify Fubini. The compact row and inverse-column readings bound the finite outer coordinates at each exceptional place and force the integral cell at almost all places. The real factor splits over the real places by the tensor and product Haar. The finite support and phases are local, with one global coefficient in (43).

For the unmoved diagonal let \(N_f^C=N_f\cap C_x\). Projection of \(C_x\) to \(H_f\) has image \(K_H\). On the quotient of the flag orthogonal by the flag, the lattice condition on \(nh\) gives lattice preservation by \(h\). At the old level the placed middle-mark and complementary congruences project to the corresponding middle congruences on \(h\). The split lattice and the exact hyperbolic and distinguished-line fixings then give those conditions on the block-diagonal lift \(h\) itself. Away from the comparison primes the condition is lattice preservation. Thus \(\operatorname{vol}(C_x)=\operatorname{vol}(N_f^C)\operatorname{vol}(K_H)\). Density of \(N(F)\) in \(N_f\) in unipotent coordinates presents \([N]\) using \(N_f^C\) and the real quotient by \(N(F)\cap N_f^C\), giving \(V_N/\operatorname{vol}(N_f^C)=\mu_{N_u}(F_{N_u})\), the real nilradical covolume of Paper V. The ordinary class stabilizers are trivial. Indeed at the two distinct comparison primes they embed into pro-\(g_i\) groups by the upper unitriangular congruences, so their order is a power of each \(g_i\). Substituting the class-weight formula into (44) at the unmoved placement gives \(c_u^X=\mu_f(K)\mu_{N_u}(F_{N_u})\operatorname{vol}(H_\infty)/\dim E_\pi\) with the class norm of §1. The same equal-word prefactor \(1/c_u^X\) multiplies both terms in Proposition 2 of V. [Original seed and measures][dil-seed] · [Paper V, §2 and equal-word diagonal][v]

To check independence of the decomposition in (43), write \(s'=n'h'\). Any other one has \(s''=s't\) and \(k''=(c_f^{-1}tc_f)^{-1}k'\) for \(t=n_t h_t\in C_{c_f}\). The seed law gives
\[
 \psi_f(n_t) R(h_t)\mathcal T=\chi_2(c_f^{-1}tc_f)\mathcal T .
 \tag{45}
\]
At \(x\) this is the equality of the readings of \(h t x\) for arbitrary \(h\in H_f\). The nonzero wave values span \(E_\pi\) by their real compact covariance and irreducibility. At the probe, conjugation by \(d_f^{-1}\) transports the compact intersection to the original one and fixes \(h_t\). There the unipotent part of an integral \(S\)-element in the good Witt frame is integral. Conjugation by \(d_f\) keeps it integral, so both physical unipotent phases are one. This proves (45) at the moved placement. Substituting \(h'h_t\) and using \(R(h'h_t)=R(h')R(h_t)\) cancels the changes in all three factors of (43).

At \(v\) the substitution \(u=d_f\tilde u d_f^{-1}\) leaves the outer row fixed and multiplies the outer column and centre by \(p\). Its Haar determinant is \(p^{-(r-1)}\), also the determinant on \(S_v\), since \(d_f\) centralizes \(J_v\). It yields \(A_{d_fx}=p^{r-1}A_x\) and the identity calibration of §1. The second test uses \(d_f^{-1}b_\lambda d_f=b_{p\lambda}\) and the phases of the physical decompositions. For \(p\lambda_v\) a unit, (8) forces \(\tilde u\in U_v\cap K_v\), and all such points work with the same phases and \(h'_v=1\). In the good Haar this gives \(p^{-(r-1)}\) inside \(\mathcal F_{\mathcal T}\). At a good spherical place away from the probe the corresponding factor at depth zero is one. [§5](#5-finite-orbital-comparisons)

**The placed compact at an old prime.** Let \(g=g_0g_1\) be the modulus of the fitted period, with the two distinct comparison primes completely split in \(E\). At one place \(w\mid q\) with \(q=g_0\) or \(g_1\), put \(O=\mathbb Z_q\) and write \(\Lambda\) for the host lattice over \(O\times O\). The splitting \(\mathrm{Lam\_split}\) is the orthogonal sum of the hyperbolic ideal lattices paired along \(e_i,f_i\) and the middle lattice. The physical hyperbolic vectors are integral at \(w\) and agree with their reference reductions, by the basis approximation with denominator prime to \(g\). Their exact pairings split off the hyperbolic pairs over \(O\times O\). The reference reductions span by the lattice-span condition. They have perfect residue pairing by the hyperbolic Gram, the norm \(-1\) of the middle mark modulo \(q\), and the complementary \(\beta_j,\beta_j^\vee\) pairings. The latter pair only across the two halves by their complementary idempotents. Thus the paired integral lattices admit bases with \(e_1\) first and \(\ell=h(e_1,-)\) the last covector in the physical blocks \(e_1\mid V_{\rm mid}\mid f_1\). The placement \(x_w\) preserves \(\Lambda\), fixes the physical hyperbolic pairs, and carries the reference middle mark to the physical one modulo \(q\). [Lattice splitting, integral references and placement][dil-lattice]

The reference compact consists of integral \(k\) with \((k-1)e_i^0\) in the span of the earlier \(e_j^0\) modulo \(q\), \((k-1)z^0\) in the span of the isotropic flag, and \((k-1)\beta_j\) in the span of the isotropic flag and the preceding \(\beta\)'s. Its character is the finite trace character of the sum of pairings \(h(f_i^0,kq_i^0)\), with \(q_i^0=e_{i+1}^0\) or \(z^0\) at the endpoint, and the complementary links \(h(\beta_j^\vee,k\beta_{j+1})\), all divided by \(g\). Put \(C=x_wK_{2,w}x_w^{-1}\) and \(\widetilde\chi(c)=\chi_{2,w}(x_w^{-1}cx_w)\).

- The first marked vector has empty preceding span, so \(C\) fixes \(e_1\bmod q\) in both halves. By the Hermitian pairing it fixes \(\ell\bmod q\) as well. The latter is the dual of the vector mark in the opposite half.
- The placed marks reduce into \(\ker\ell\), by the reference pairing relations and the exact fixings of \(x_w\). The integral outer group \(U_0=U_w\cap\operatorname{Stab}(\Lambda)\) fixes \(e_1\) and changes every vector of \(\ker\ell\) by an entry on the first line. That line is allowed in all the subsequent flag conditions. This gives \(U_0\subset C\) in both halves.
- The principal kernel \(K(q)\) of the integral compact is contained in \(C\) and is normal under \(x_w\). For each term in the compact character, changing the identity by an element of \(K(q)\) changes its numerator by \(q\) times an integral pairing. The division by \(g\) leaves an integral argument and the additive character is trivial there. Hence \(\widetilde\chi|_{K(q)}=1\).

[The defining congruences and characters][dil-hida] · [Integral trace character and Gram data][dil-lattice]

**The signed old operation.** In the first split half write \(u=u(X_0,Y_0,Z_0)\) in the coordinates of §5. All of \(S_w\) fixes \(e_1,\ell\) exactly. Thus \(b_\lambda^{-1}u\in S_wC\) requires both readings of (8) to agree with those marks modulo \(q\). Equivalently the necessary congruences are
\[
 \lambda,\ \lambda X_0,\ \lambda Y_0,\ \lambda Z_0,\
             \lambda(X_0Y_0-Z_0)\ \in qO .
 \tag{46}
\]
The other half is determined by inverse adjoint and the paired marks. Write \(t=\operatorname{ord}_w\lambda\) for \(\lambda\ne0\). At \(t\le0\) the support is empty. At \(t=1\), (46) forces \(u\in U_0\). This is sufficient because \(b_\lambda^{-1}\in K(q)\) and \(U_0\subset C\). The support on \(J_w\backslash G_w\) is then the image of \(J_w x_wK_{2,w}\).

For the phase at \(t=1\), write \(u=x_wk_u x_w^{-1}\) and \(b_\lambda^{-1}=x_w k_b x_w^{-1}\), where \(k_b\in K(q)\). The seed readings at \(u x_wk\) and \(b_\lambda^{-1}u x_wk\) use compact entries \(k_u k\) and \(k_b k_u k\) and identical \(N,H\) entries. This remains true after a common left \(J_w\)-action since \(J_w\) centralizes \(b_\lambda\). The compact readings agree and the smaller-group operation is the identity. In the radical reading (45) gives \(\chi_{2,w}(k_u)=\psi_w(u)\), canceling the conjugated first phase even when it is nontrivial. After the diagonal base comparison of (44), the signed operation is \(\operatorname{vol}_{U_w}(U_0)\,\mathrm{Id}\). In fact \(S_w\cap C=(J_w\cap C)U_0\), since the middle block of an integral \(s\) and its inverse is integral and removing it leaves an integral \(u\). Thus the minimal \(J_w\)-quotient mass is \(\mu_w(K_{2,w})/\operatorname{vol}_{J_w}(J_w\cap C)\) in the original Haar.

For \(t>1\) put \(m_0=t-1\). Writing \(X=q^{m_0}X_0,\ Y=q^{m_0}Y_0,\ Z=q^{m_0}Z_0\), (46) requires integral \(X,Y,Z\) and \(XY=0\bmod q^{m_0}\). Reduce \(X,Y\) modulo \(q^{m_0}\) by right \(U_0\)-translation, carrying along the central shear \(X_0b\) from a column translation by \(b\in O^n\). Then reduce \(Z\), giving \(q^{m_0}\) central residues per admissible horizontal pair. For a row of content \(q^s\), \(0\le s<m_0\), there are at most \(q^{n(m_0-s)}\) rows and \(q^{nm_0-m_0+s}\) columns per row. The zero row gives \(q^{nm_0}\) columns. Hence the number of candidate cosets is at most \(q^{2nm_0}\sum_{s=0}^{m_0}q^{-(n-1)s}\le2q^{2nm_0}\) for \(n\ge2\). For each candidate use the full test \(b_\lambda^{-1}u=n_u h_u c_u\) with \(c_u\in C\). Each accepted reading contributes the phase \(\overline{\psi_w(u)}\psi_w(n_u)\widetilde\chi(c_u)\) and \(R(h_u)\) on the second column, integrated in units of \(\operatorname{vol}_{U_w}(U_0)\). Common right \(U_0\)-translation preserves the contracted reading since \(U_0\subset C\). The norm of the sum on full \(L^2([H])\), and of its orthogonal compression in the original level pairing, is at most \(2q^{2n(t-1)}\operatorname{vol}_{U_w}(U_0)\) for \(n\ge2\), or \(tq^{2(t-1)}\operatorname{vol}_{U_w}(U_0)\) for \(n=1\). This follows by right unitarity and the triangle inequality before compression. Deeper support can contain nonintegral points. For example, if \(X_*\) is primitive then \(u(q^{-m_0}X_*,0,0)^{-1}b_\lambda^{-1}u(q^{-m_0}X_*,0,0)\in K(q)\) by direct multiplication.

**The matched row.** The native row is the evaluation of an ambient form at the common group argument followed by right placement. In the common group, right transport by \(a_w\) sends \(s x_wk\) to \(s(x_wa_w)(a_w^{-1}ka_w)\). The transported right level and character are \(K_{2,w}^a=a_w^{-1}K_{2,w}a_w\) and \(\chi_{2,w}^a(k')=\chi_{2,w}(a_wk'a_w^{-1})\). At \(x_wa_w\) the resulting physical compact and its character are exactly \(C,\widetilde\chi\). Since left \(b_\lambda^{-1}\) commutes with this right change, both matched readings have the same support, phases and \(H\)-operation as just calculated. Equivalently moving the row's right translation across the bilinear pairing uses its inverse on the seed by right Haar. Both readings use the compatible row projector and character. A test with a genuinely different compact or with one seed alone right-translated at a common argument has a separate support condition. For example, take the right transport \(qI\) in the selected split half and the inverse adjoint in the other. With only the second support so translated, it is \(S_wC(qI)\) in the physical coordinates. Its first entry in the last row is in \(q^2O\), excluding the entire depth-one shell. The first-vector and dual-row tests here are congruences at the comparison primes. They supplement the integral primitivity tests at the good places in §5. The sufficient kernel multiple of §6 continues to apply to its prescribed tests. [Native row evaluation and level law][dil-row]

For right translation \(R(a)F(g)=F(ga)\), the level projector on the seed uses \(\mathbf 1_K\overline{\chi_2}/\mu_f(K)\). The native bilinear row has the inverse type and uses the conjugate kernel. Under the common right change of arguments the projectors become \(R(a^{-1})P_KR(a)\). The real reproducer commutes with this finite change. The arithmetic projector \(\Pi\) onto the selected common row space is a separate operation. Equation (44) gives the ambient unfolded term. On the projected row the complete pairing of periodized seeds is \(\langle P_B,\Pi P_{B'}\rangle\), with ambient-to-projected difference \(\langle P_B,(1-\Pi)P_{B'}\rangle\). This comparison is at the level of the complete pairing. [Paper V, §§1–2][v]

## 21. Normalization of the marked frame and the shifted numerator

**The reference wave.** On the ordinary host let \(K_{\rm CM}=\mathbb Q(\sqrt{-d})\) and let \(T=N_{K_{\rm CM}/\mathbb Q}(\pi_T)\) be the rational word prime, so \(h(z_L,z_L)=-T\). At a real place put \(\widehat z=z_L/\sqrt T\). The defining real character is the exponential of \(4\pi i\) times the real part of
\[
 \frac{1}{g}\sum_{i<\rho}h(f_i,n e_{i+1})
       +\frac{\sqrt T}{g}\,h(f_\rho,n\widehat z).
 \tag{47}
\]
In the marked frame the endpoint numerator uses \(z_L\) and its coefficient is \(1/g\). For a unitary torus element \(A\) that fixes the middle space pointwise and acts by \(D_i\) on \(e_i\), unitarity makes its action on \(f_i\) equal to \(\bar D_i^{-1}\). In \(\psi_\infty(AnA^{-1})\) the interior multipliers are \(D_i/D_{i+1}\) and the endpoint multiplier is \(D_\rho\), by invariance of the pairing. The word supplies \(\pi_T\in E^\times\) with \(\pi_T\bar\pi_T=T\) and \(\pi_T\equiv1\bmod N_{\rm ray}g^2\), where \(N_{\rm ray}\) is the host ray modulus. Define the rational torus \(A_{\rm rat}\) by
\[
 D_i=g^{\rho+1-i}/\pi_T,\qquad
 \bar D_i^{-1}=\bar\pi_T/g^{\rho+1-i}.
\]
The transformed character has unit interior coefficients and unit endpoint in the rational unit mark \(z_L/\pi_T\). At a real place write \(\omega_\sigma=\sqrt T/\sigma(\pi_T)\). In the positive unit frame \(\widehat z\) the rational substitution gives the endpoint \(\Re(\omega_\sigma h(f_\rho,n\widehat z))\), with \(\bar\omega_\sigma\) on the conjugate term. Thus the common unit phase on the paired flag vectors acts *relative to the fixed middle mark*. It cancels in each interior ratio. For an exact positive endpoint let \(P_{\omega_\sigma}\) act by \(\omega_\sigma\) on every \(e_i,f_i\) and fix the middle space. Then \(A_\sigma=P_{\omega_\sigma}^{-1}A_{{\rm rat},\sigma}\) has entries \(a_i=g^{\rho+1-i}/\sqrt T\) on \(e_i\) and \(a_i^{-1}\) on \(f_i\), giving coefficient one also at the endpoint of (47) in the unit frame. This rotation has Haar modulus one and centralizes \(b_\lambda\). In either reading,
\[
 A^{-1}b_\lambda A=b_{\theta\lambda},\qquad
 \theta=D_1\bar D_1=\frac{g^{2\rho}}{T},\qquad
 L_{{\rm eff},\sigma}=\theta|\lambda_\sigma|.
 \tag{48}
\]
Here \(A\) can be either of the stated normalizers in its domain. In particular the two signs of the imaginary coefficient are preserved. [Real root character and word mark][dil-hida] · [Word norm-prime choice][dil-word]

Use the fixed ambient Haar and let \(\Delta_B(A)\) be the determinant in absolute value of conjugation by \(A\) on the Lie algebra of \(B=S,J,U\) over the local base. At a real place the two root spaces indexed by \(i<j\) scale by \(a_i/a_j\) and \(a_i a_j\), each of real dimension two. The \(k+1\) middle complex coordinates at stage \(i\) give \(a_i^{2(k+1)}\), and the centre gives \(a_i^2\). Thus
\[
 \Delta_S(A_\sigma)=\prod_i a_i^{4(\rho-i)+2k+4}
   =g^{\rho(\rho+1)(k+(4\rho+2)/3)} T^{-\rho(\rho+k+1)},\quad
 \Delta_U(A_\sigma)=\theta^{r-1},\quad
 \Delta_J(A_\sigma)=\Delta_S(A_\sigma)/\Delta_U(A_\sigma).
 \tag{49}
\]
The Weil Jacobian on \(B\backslash G\) for \(y\mapsto A_\sigma y\) is \(\Delta_B(A_\sigma)^{-1}\) for \(B=S,J\), because conjugation scales the inner subgroup integration and left multiplication preserves ambient Haar. Therefore the reference wave
\[
 W_{*,\sigma}(y)=\Delta_S(A_\sigma)^{-1/2}W_\sigma(A_\sigma y)
\]
has the original quotient norm, compact action, and right reproducer, with the normalized left character. For the signed integral on \(J_\sigma\backslash G_\sigma\) the first argument \(A_\sigma y\) and the second \(b_\lambda^{-1}A_\sigma y=A_\sigma b_{\theta\lambda}^{-1}y\) give the same slot order and phases as in (43). The two wave factors contribute \(\Delta_S(A_\sigma)\) and the quotient Jacobian contributes \(\Delta_J(A_\sigma)^{-1}\). With \(\mathcal R_{W_\sigma}\) denoting the local factor in (43), this proves
\[
 \frac{\mathcal R_{W_\sigma}(b_\lambda)}{\|W_\sigma\|^2}
 =\theta^{n+1}\frac{\mathcal R_{W_{*,\sigma}}(b_{\theta\lambda})}{\|W_{*,\sigma}\|^2}.
 \tag{50}
\]
For the norm of the formed signed inner integral, use \(u=A_\sigma u_* A_\sigma^{-1}\) and \(y=A_\sigma y_*\) in the two integrations of §3. The two wave factors and the real \(S\)-quotient Jacobian cancel, leaving \(\Delta_U\). For the absolute overlap the direct \(J\)-quotient substitution gives the same factor. The identity uses the \(S\)-quotient Jacobian and preserves the wave norm. The normalized character still has the prescribed nonzero links and the same right discrete series. The reproducer and the side-kernel proof of §19 apply with this character and the fixed Haar, or one can obtain the same quotient exponents from the fixed change of variables. For instance quotient heights at corresponding points are comparable with constants for the fixed normalizer, since it normalizes \(S\), and the right differential operators commute with the pullback. [Ordinary kernel (41)](#19-the-real-decay-bound-for-the-numerical-paper-v-packet)

**Rational transport of the finite tests.** For the simultaneous rational change use \(A=A_{\rm rat}\). The left pullback reads the original seed at \(Ay\) in the new coordinate \(y\), with the real wave normalization above. A physical slot \(n_i h_i c_i k_i\) becomes
\[
 (A^{-1}n_i A)h_i(A^{-1}c_i)k_i,\qquad
 \psi_f^*(n)=\psi_f(AnA^{-1}).
\]
The \(c_i\) here are the actual placements, including \(d_f x\) for the moved seed and its matched native reading with \(a\) as in §20. The right compacts and characters of those readings stay as specified there in left pullback coordinates. The placed compact \(C_i=c_iK_i c_i^{-1}\) is conjugated to \(A^{-1}C_i A\), and its character is pulled back by conjugation by \(A\). In conjugation coordinates the right compacts, host lattices, reference marks, preceding spans and characters themselves also conjugate by \(A^{-1}\). In either convention \(A\) centralizes \(H\). The two finite decompositions have the same \(h_i,k_i\) in the left pullback, and the relation \(b_\lambda^{-1}A=A b_{\theta\lambda}^{-1}\) carries the second test with the first. For example at the probe the transported matrix on the original \(u\)-coordinates is tested at \(p\theta^{-1}\lambda_*=p\lambda\) for \(\lambda_*=\theta\lambda\). When \(p\nmid gT\) the rational normalizer is a unit in the good probe frame. In the transported old tests the invariant depth is \(\operatorname{ord}_w(\theta^{-1}\lambda_*)\); for an insertion into the original compacts it is \(\operatorname{ord}_w(\lambda_*)\). At an old place \(\operatorname{ord}_w\theta=2\rho\), and above \(T\) it is \(-1\) on the ordinary host.

At \(w\mid g\), \(\pi_T\) is a unit in both halves, congruent to one at the stated ray depth. The displayed coefficient of an old depth-one root after transport has depth \(2\rho+1\). Its transported compact measures depth one. At \(w\mid T\), the two \(\pi_T\)-components have valuations \((1,0)\), in a suitable ordering. The exponents of \(A\) on \(e_i,f_i\) are then \((-1,0)\) in the first half and \((0,1)\) in the other. Thus the root coefficient loses one digit in both halves. For \(s=\operatorname{ord}_w\xi\ge0\) and \(d_w=\operatorname{ord}_w(c)\), the original depth is \(s+d_w\), the new coefficient has depth \(s+d_w-1\), and the transported test still measures \(s+d_w\). The word covector level is carried along with the lattice and the other marks. A depth-zero result for the new coefficient in the old coordinates gives no word-level mass comparison.

For the rational normalizer the outer determinant over \(F_w\) is \(\Delta_{U,w}=|\theta|_w^{r-1}\). In split coordinates the two horizontal factors have combined determinant \(\theta^n\), and the centre gives \(\theta\). In the unitary model the horizontal determinant is the norm of the scalar to the middle dimension, and the centre again gives \(\theta\). Iteration gives the \(S\)-determinant \(\prod_i N_{E/F}(D_i)^{2(\rho-i)+k+2}\) over \(F\) and the \(J\)-determinant by division by \(\theta^{r-1}\). The product formula gives \(\prod_w\Delta_{B,w}=1\) for \(B=S,J,U\) and leaves the rational covolumes unchanged. In (44) moving to the rational reference coordinates expresses the physical real ratio with factor \(\prod_{\sigma}\Delta_{U,\sigma}\), as in (50), and the physical finite integral with factor \(\prod_{w<\infty}\Delta_{U,w}\) times the corresponding integral on the transported compacts. These factors cancel. The characters on the tested rational elements obey the original trace-character product formula with the argument transported by \(A\). For the whole moved pair the rational pullback reindexes the rational quotient since \(A\) normalizes \(S(F)\) and \(J(F)\). Its norm-preserving real scalar \(\prod_{\sigma}\Delta_{S,\sigma}^{-1/2}\) per wave enters both orbital and identity integrals. Their ratio is invariant under this simultaneous transport, with the same right row data in left pullback coordinates.

For \(\lambda=gc\xi\), \(c=M\sqrt{-D}\), transporting the numerator scale along with the root parameter gives \(\lambda_*=(\theta gc)\xi\) and retains \(\mathfrak a=(\xi)\mathfrak p_v\). Keeping the original scale \(gc\) would give \((\theta)\mathfrak a\), which is generally fractional, and the tests would have to be read in the specified placement. In the estimates below the finite tests and numerator family are physical and only the real integration uses (50).

**Full-unit bound.** Fix \(M\in\mathbb Z_{>0}\) prime to the old primes, and take probes outside the fixed exceptions, including primes dividing \(MDgT\). In the original tests use
\[
 \lambda=gc\xi,\qquad
 \xi\in\mathfrak p_v^{-1},\quad\operatorname{ord}_v\xi=-1,\qquad
 \mathfrak a=(\xi)\mathfrak p_v,\quad (\mathfrak a,(g)\mathfrak p_v)=1 .
\]
On the ordinary host \(D=d\), and \(\sqrt{-d}\) is a unit at the comparison primes. Take \(M\) to be a sufficient clearing away from \(g\) as in §6. The explicit ordinary choice is proved after (55). At each old slot the depth is one by construction. At the probe it is zero for \(p\lambda\), so §20 puts exactly \(p^{-(n+1)}\) into the finite factor. For \(Q=N\mathfrak a\) let
\[
 L_0=g^f(M\sqrt D)^f,\qquad
 P=p_{\rm eff}
     =\frac{p(T/g^{2\rho+1})^f}{(M\sqrt D)^f}.
\]
The physical product of real moduli is \(L_0Q/p\). In the reference variables it is
\[
 R_{\rm eff}=\prod_\sigma L_{{\rm eff},\sigma}
            =\theta^f L_0 Q/p=Q/P .
 \tag{51}
\]
Here \(\prod_\sigma|\sigma(\xi)|=Q/p\) uses the degree-one probe and the ordinary ideal norm. Individual embedding moduli still vary along the unit orbit.

Use \(\kappa\) from (7) at the reference packet, common to the real places and for both signs. For every \(n<\gamma\le\Delta_*=\min_\sigma(B_\sigma-b_{G,\sigma}/2)-(n+1)\) supplied by §13 there, the normalized local real factor is bounded by
\[
 C_{*,\sigma}\theta^{n+1}
        L_{{\rm eff},\sigma}^{-(n+1)}
        \min(L_{{\rm eff},\sigma}^{\kappa},L_{{\rm eff},\sigma}^{-\gamma}).
 \tag{52}
\]
The small-parameter bound integrates the signed \(U\)-integral before taking its norm. The large-parameter bound is absolute and uses the original outer measure at the reference packet. The endpoint \(\kappa=1/2\) is used only when available as in §§4 and 18.

Let \(\mathcal B\) contain all fixed exceptional places away from the old slots and the probe. Include every \(w\mid T\), since the ordinary word adds a nonzero covector level of index \(T^k-1\) on the column side at each such place. Use the actual placed compacts there. For the signed good-split estimate require \(\mathfrak a\) coprime to \(\prod_{w\in\mathcal B}\mathfrak p_w\), with support on good split places with primitive links. For prime squares and cubefree products use the nonempty inner flag and spectral hypotheses of §18, namely the standard definite host with the weight gaps in §§10 and 17 or the stated full-space split temperedness input. For squarefree support the simple-factor moment (16) suffices. For \(\mathfrak a=\mathfrak b\mathfrak d^2\) in the applicable case define \(\mathcal A_{\rm sp}(\mathfrak a)=w(\mathfrak b)z(\mathfrak d)\) from §§10 and 17, with the squared-part factor one for squarefree support. [Word covector level in Paper VI][v]

The finite bound is \(Q^n\mathcal A_{\rm sp}\) in addition to the probe and fixed factors. Apply the good spherical sums first to the original column space. Other-place translations commute with them and act unitarily on full \(L^2([H])\), where Cauchy–Schwarz bounds the single contracted product (42). An orthogonal compression of an operation to the original level applies in its contracted level pairing. The old identity contributes \(\prod_{w\mid g}\operatorname{vol}_{U_w}(U_w(O_w))\) before the other places act. At the exceptional places \(\xi\) is a unit in the signed good-split sum, giving fixed volume bounds. For arbitrary numerator support away from the old slots and \(v\), use the weight
\[
 \mathcal A_{\rm vol}(\mathfrak a)=Q^n\,N\mathfrak a_{\mathcal B}\,
                       \prod_{\substack{w\notin\mathcal B,\ w\nmid g,\ w\ne v\\ t_w>0}}c_w(t_w),
 \qquad t_w=\operatorname{ord}_w\xi
 \quad(w\ne v).
\]
The total varying finite cost is \(Q^n\mathcal A_{\rm vol}=Q^{2n}N\mathfrak a_{\mathcal B}\prod c_w(t_w)\), in the same convention as the signed cost. By §5 one may take \(c_w(t)=5\) for \(n\ge2\), or \(t+1\) at split places and \(1\) at nonsplit places for \(n=1\). At exceptional \(w\), including \(w\mid T\), the support bound on the physical compact is \(C_w q_w^{(2n+1)t_w}\). Fixed frame, conductor, scalar and compact comparisons enter \(C_w\).

Before the sum over generators, the powers in (44), (51) and (52) give exactly
\[
 \theta^{f(n+1)}p^{-(n+1)}Q^n R_{\rm eff}^{-(n+1)}
    =\frac{[g^f(M\sqrt D)^f]^{-(n+1)}}{Q}.
\]
Within the chosen ideal support, the indexing set of generators is nonempty exactly when \([\mathfrak a]=[\mathfrak p_v]\) in the ordinary class group and the imposed coprimality conditions hold. It then forms a full unit orbit. The finite integral can vanish on that orbit. Write \(P_+,P_-\) for the sums of the positive and absolute negative parts of \(\log L_{{\rm eff},\sigma}\). Their difference is \(\log(Q/P)\), and the product of the minimum factors in (52) is
\[
 \min((Q/P)^\kappa,(Q/P)^{-\gamma})
                      e^{-(\kappa+\gamma)\min(P_+,P_-)} .
\]
In a shell \(j\le\min(P_+,P_-)<j+1\), each log coordinate has modulus at most \(|\log(Q/P)|+j+1\). Dirichlet's logarithmic unit lattice and its finite torsion then give \(O_F((1+|\log(Q/P)|+j)^{f-1})\) generators in the shell, uniformly in the translate. Summation over \(j\ge0\) yields the full-unit estimate
\[
 \frac{1}{D_p}\sum_{(\xi)\mathfrak p_v=\mathfrak a}|I_p(gc\xi)|
 \ \le\ C_*[g^f(M\sqrt D)^f]^{-(n+1)}
        \frac{\mathcal A(\mathfrak a)}{Q}\,
        W_\gamma(Q/p_{\rm eff}),\qquad
 W_\gamma(x)=(1+|\log x|)^{f-1}\min(x^\kappa,x^{-\gamma}).
 \tag{53}
\]
Here \(\mathcal A\) is \(\mathcal A_{\rm sp}\) or \(\mathcal A_{\rm vol}\) as above. This sums every sign of the permitted generators and takes the modulus on each rational class after the signed integral. The constant includes \(V_U^{-1}\), the original old \(U\)-masses, the normalized real packets in their frame and Haar, the exceptional volume factors and the fixed-field unit comparison. In covolume-one additive units on \(U\) the same formula uses the corresponding real and finite \(U\)-measures. [Unit theorem][milne] · [Signed finite weights and ideal sums](#18-prime-squares-and-cubefree-numerators-at-all-norms)

Under the stated fixed-packet hypotheses, for \(P\ge2\) a fixed band \(Q\asymp P\) of prime squares costs \(O_{\rm fixed}(L_0^{-(n+1)}P^{-1/2}/\log(2P))\), by the prime-ideal bound and \(z_{\mathfrak q}=O_{\rm fixed}(1)\). For all prime squares the bound is \(O_{\rm fixed}(L_0^{-(n+1)}P^{-\kappa}(1+\log P)^{f-1})\) when \(0<\kappa<1/2\). The dyadic bands below \(P\) have the factor \(X^{\kappa-1/2}/\log(2X)\), and above \(P\) the decay exponent is \(\gamma+1/2\). At the conditional endpoint \(\kappa=1/2\) the dyadic denominators below \(P\) give the extra factor \(1+\log\log(3P)\).

For cubefree products, apply (36) and the simple-factor prime count of §18 to \(W_\gamma(x)\ll h(x)=\min(x^{\kappa/2},x^{-\gamma/2})\). Both dyadic tails are geometric for the allowed \(\gamma\). The square-part harmonic moment with any \(0<\nu<1/2\) bounds the contribution with no simple factors by \(O_{\rm fixed}(L_0^{-(n+1)}P^{-\min(\nu,\kappa/2)})\). In the remaining terms the square-part tail can be cut at \(P^\alpha\) for any fixed \(0<\alpha<1/2\) at a power saving: the harmonic square tail is \(O(P^{-\alpha\nu})\), and the sum over all simple parts against \(h(N\mathfrak b/Y)\) is \(O((1+\log(3\max(1,Y)))^{C_1})\) by (16) and dyadic summation, with \(Y=P/N\mathfrak d^2\le P\). For the retained terms \(Y\ge P^{1-\alpha}\). The squarefree band count (19) and the convergent harmonic square moment now give, with the outside factor \(L_0^{-(n+1)}\), the bound \(O_{\rm fixed,J_*}((1+\log\log(3P))^{J_*-1}/\log(2P))\) for a fixed cap \(J_*\ge1\). For sufficiently large \(P\) the exponential-series argument of §12 gives \(O_{\rm fixed}((\log P)^{-1/2})\) for the cap \(\lfloor\beta\log\log P\rfloor\) with a sufficiently small fixed \(\beta>0\). The squarefree-only version takes the square part to be the unit ideal.

For \(0<P\le1\), the arbitrary-support version sums to \(O_{\rm fixed}(L_0^{-(n+1)}P^\gamma(1+|\log P|)^{f-1})\). To see convergence of the moment \(\sum_{\mathfrak a}\mathcal A_{\rm vol}(\mathfrak a)Q^{-1-\gamma}(1+\log Q)^{f-1}\), take \(0<\epsilon_0<\gamma-n\) and absorb the log power into \(Q^{\gamma-n-\epsilon_0}\). The good-place series are then bounded by the Euler comparison of §7 at \(1+\epsilon_0\). At each exceptional place the extra norm factor gives a geometric series with ratio \(q_w^{-\epsilon_0}\). The \(P\le1\) assertion is conditional on that range, with constants of the fixed packet.

**The ordinary numerical window.** Use the notation \(m=2\rho+2\), \(L=x^\varepsilon\), \(b=e^L\), and \(v_E=|\operatorname{disc}F|^{1/f}/2\) from VI. The chosen word prime is in \([S_u,(1+1/(fk))S_u]\), where \(S_u=(D_*/d_u)^{1/(fk)}\Gamma^{-2/(fk)}\) and \(\log\Gamma=C_\Gamma m^5fL\). The sizes \(D_*,d_u\) here are the exact sizes before adjoining the word-prime level, namely the genus masses times the comparison-prime indices and the products of the normalized row formal-degree and column Weyl polynomials, respectively. A two-sided factor with log \(O(f)\) gives the same estimate. The word index \((T^k-1)^f\) enters after this computation. The variant with only a lower comparison for \(D_*\) supplies the upper bound in (55). Its lower bound uses the upper comparison supplied by the exact ordinary choice. Write \(e_j(\tau)\) for the \(m\) tail weights at a real place \(\tau\). The explicit mass and weight formulas of Papers VI and 211 give
\[
 \log T=m\log g+\frac1f\sum_{\tau,j}\log(e_j(\tau)v_E/\pi)
       +O_\varepsilon\!\left(L+\frac{m^2L}{k}+\frac{m}{x}
                                      +C_\Gamma\frac{m^5L}{k}\right).
 \tag{54}
\]
To see this, the signature \((k+\rho,\rho+1)\) gives \(r=k+m-1\). Each comparison prime \(q=g_0,g_1\) has \(f\) places, with one general linear factor in the chosen half at each and the other half determined by inverse adjoint. The split-index ratio there is \(q^k\prod_{s=k+1}^r(q^s-1)\). Its logarithm contributes \((m+m(m-1)/(2k))\log g+O(1/k)\) after summing and dividing by \(fk\). The genus mass ratio is the product of the rank-\(s\) factors \(((s-1)!)^f(v_E/\pi)^{sf}(2v_E)^{-f/2}L(s,\eta^s)\), where \(\eta\) denotes the quadratic character of \(E/F\) in this formula. The factorials cancel the Weyl denominators of the row and column weight products. The field power gives \(((m-1)+m(m-1)/(2k))\log(v_E/\pi)\). The other mass factors cost \(O(m(1+L)/k)\) using \(\log v_E\le L\) and \(|\log L(s,\eta^s)|\le f\log\zeta(s)\). The penalty subtracts \(2C_\Gamma m^5L/k\), and prime rounding adds between zero and \(\log(1+1/(fk))\).

For the remaining real products the row has head \(v_i=4\Delta(k-2-i)\), \(0\le i\le k-2\), and tail \(-b_j(\tau)\). The \(k-2\) interior column weights have the form \(v_i-1/2-\Delta c_i\), with \(c_i\in\{0,1\}\) and \(0\le i\le k-3\). For interior indices \(i<j\), put \(h=j-i\). The ratio of the column gap to the matching head gap is \(1+(c_j-c_i)/(4h)\). The adjacent column gaps are at least \(3\Delta\), including the two endpoint gaps by the endpoint choices in VI. Dualizing preserves those gaps for §§10 and 17. Section 19 uses the separate opposite-signature gaps of the row list. The sum of logarithmic errors is \(O(k\log k)\). The remaining head pairs and pairs involving column endpoints number \(O(k)\), with gaps between \(1\) and \(8xe^L\) for late \(x\), by the endpoint bounds in VI. They cost \(O_\varepsilon(L)\) after division by \(k\). The tail pairs similarly cost \(O_\varepsilon(m^2L/k)\). The head weights are polynomial in \(x\); the smallest \(b_j(\tau)\) grows faster than any fixed power of \(x\) by the thin-place base below. Thus \(\log(b_j+v_i)=\log b_j+O(v_i/b_j)\), and \(b_j<e_j\le b_j(1+1/x)\). The head-tail pairs give \(\sum_j\log e_j(\tau)+O_\varepsilon((m/k)L+m/x)\) after division by \(k\). Combining these estimates, the subtraction \(2\log\Gamma/(fk)\) and prime rounding gives (54), with errors uniform on the eligible window for fixed design constants. [Mass, weights and prime rounding in Paper VI][v] · [Paper 211, §6][mass211]

In the chosen weight box, set \(n_{\rm pl}=f/2\). The thin base is at least \(e^{L-x^{\varepsilon/3}}/n_{\rm pl}\), the top and thick bases are no smaller for late \(x\), and each \(e_j\le2e^L\). Hence \(\log e_j(\tau)=L+o(L)\) uniformly. On the conductor-one host the conductor is \(2^{e+2}qd\), with \(2^e=n_{\rm pl}\) polynomial in \(x\) and \(\log(qd)=O_\varepsilon(x^{\varepsilon/5}(1+\log^2 x))\); the conductor-discriminant formula and \(\pi\le v_E\) give \(\log(v_E/\pi)=o(L)\). The rank ranges \(m\asymp x^{1/2-\varepsilon/16}\), \(k\asymp x^{9/2+10\varepsilon}\) make the error in (54) \(o(mL)\). The chosen comparison primes give \((kb)^{16}\le g\le4(kb)^{16}\), so \(\log g=(16+o(1))L=o(mL)\). It follows that \(\log(g^{2\rho+1}/T)=-(1+o(1))mL\). For every fixed \(0<\delta<1\) the late eligible window therefore has
\[
          b^{-(1+\delta)m}\le g^{2\rho+1}/T
                                  \le b^{-(1-\delta)m}.
 \tag{55}
\]
**Physical clearing on the ordinary host.** Here \(D=d\), and \(F\) is contained in the cyclotomic field \(C=\mathbb Q(\zeta_{\mathcal N})\) for \(\mathcal N=Bqd\) and \(B=2^{e+2}\). Write \(\mathfrak D=\mathfrak D_{F/\mathbb Q}\). The different of \(C\) is generated by \(\Phi_{\mathcal N}'(\zeta_{\mathcal N})\) since \(\mathcal O_C=\mathbb Z[\zeta_{\mathcal N}]\). Differentiating \(X^{\mathcal N}-1=\Phi_{\mathcal N}(X)\Psi(X)\) at \(\zeta_{\mathcal N}\) shows that \(\Phi_{\mathcal N}'(\zeta_{\mathcal N})\) divides \(\mathcal N\) in \(\mathcal O_C\). By transitivity of the different, at each prime \(\mathfrak P\) of \(C\) over \(w\) of \(F\) the extended \(F\)-different contributes \(e(\mathfrak P/w)\operatorname{ord}_w\mathfrak D\) to the \(C\)-different exponent. Dividing its upper bound \(e(\mathfrak P/w)\operatorname{ord}_w\mathcal N\) by the ramification index gives \(\mathfrak D\mid(\mathcal N)\), including at \(2\). [Ordinary host in Paper II][ii]

The ideal \(\mathrm{ddS}\) is \(\mathfrak D\mathcal O_E\). The first pair in \(\mathrm{Lam\_split}\) has coefficients \(\mathfrak D^{-\rho}\mathcal O_E\) on \(e_1\) and \(\mathfrak D^\rho\mathcal O_E\) on \(f_1\). Locally choose \(t_w\in F_w^\times\) generating \(\mathfrak D_w^{-\rho}\). In a paired frame \(t_we_1,\bar t_w^{-1}f_1\) the root entry is \(\eta_w=t_w\bar t_w\lambda\). At a split place this product uses the two components of the first generator and acts on both root entries, which have opposite signs. At the moved probe the first-line factor is multiplied by \((1,p)\) and the dual factor by its reciprocal conjugate, giving \(\eta_v=p t_v\bar t_v\lambda\) in the chosen half and its negative in the other. The placement \(x\) fixes the physical pairs and preserves the lattice. In these coordinates the root and its inverse preserve the lattice and act trivially modulo \(g\) when \(\eta_w\in g\mathcal O_{E_w}\). The rank-one difference sends only the first line into \(g\) times the last line. The finite trace-character numerator changes by \(g\) times an integral pairing at the old places, including the complementary links, and the compact character away from \(g\) is trivial. The root fixes the middle lattice, including the word covector data where present. This calculation uses integral endomorphisms also at \(2\). [Different ideal and paired lattice definitions][dil-different] · [Paired lattice and placement][dil-lattice]

Thus for nonzero \(\lambda\) in the ordinary moved/moved pair the finite overlap condition at each place is precisely \(\eta_w\in g\mathcal O_{E_w}\). Necessity follows from the first entry of the last row in the placed frame, since \(S_w\) fixes that covector and the placed compact has integral rows, with the additional old congruence (46). For sufficiency take \(u=1\) and use the placed kernel just proved. This characterizes support of the finite tests. The signed value still requires the orbital integration. Consequently
\[
 M=(Bqd)^{2\rho},\qquad \lambda=gM\sqrt{-d}\,\xi
 \tag{56}
\]
gives an explicit subfamily in the original moved pair and in its matched common right pullbacks. Indeed \((M)\subset\mathfrak D^{2\rho}\), and \(\sqrt{-d}\) is integral, so \(\eta_w\in g\mathcal O_{E_w}\) away from the probe for integral \(\xi_w\). The ordinary comparison primes satisfy \(g_i\equiv1\bmod\mathcal N\), so \(\xi_w\) a unit gives exactly old depth one. At an eligible fresh split \(p\) outside the fixed exceptions, including \(gT\mathcal N\), the one-place denominator gives \(\eta_v\) a unit. Such \(\xi\) exist by choosing \(p\xi\) via the Chinese remainder theorem, a unit at \(v\), divisible at every other place above \(p\), and congruent to \(p\) at the old places and any other prescribed exceptional places away from \(p\). The scalar choice imposes its own numerator lattice and unit conditions. The exact local support criterion allows coefficients beyond that subfamily. The signed good weights in (53) still require the stated support exclusions, in particular all places over \(T\). The matched common right change preserves the physical compact and character. An independently shifted seed requires its own placed kernel and support comparison as in §6.

Since \(\log(Bqd)=o(L)\), one has \(\log M=2\rho\log(Bqd)=o(mL)\) and \(\log\sqrt d=o(L)\). Combining (51), (55) and (56) gives, uniformly for the numerical data on the late ordinary window with fixed design constants and independently of the eligible fresh probe,
\[
 \log(p_{\rm eff}/p)
   =f\bigl(\log(T/g^{2\rho+1})-\log M-\log\sqrt d\bigr)
   =(1+o(1))fm\log b .
 \tag{57}
\]
This compares the envelope arguments. The real, spectral and exceptional-place constants in the orbital estimates retain their fixed-packet scope.

**Exact transport replay.** From the directory containing the manuscript, run

~~~bash
python3 -I -S -B check_level_dilation_transport.py
~~~

The replay passed the fractional numerator and probe checks, the 74 compact-patch points, the paired-mark and native-phase examples at \(5\) and \(17\), and the real overlap normalization for both signs. It also checks finite residue counts and the norm offsets on an explicit word-prime example. The adelic comparison, the old minimum and the numerical window bound use the defining tests, quotient integrals and weight estimates above.

[dil-hida]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/HidaSetting.lean
[dil-lattice]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/HidaSetting.lean#L207-L273
[dil-columns]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/SiegelLatticeTheory/SiegelMassRatios/ColsDim.lean#L18-L47
[dil-seed]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/PoincareInHH.lean#L100-L177
[dil-row]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AbelianVarietyTheory/Definitions/LatticeFrames/ThetaIdentityOfMapsAll.lean#L75-L133
[dil-word]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/DuStarPos.lean#L38-L72
[dil-different]: https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/SharpRestriction/CuspSpanNormBounds/BlockEnds.lean#L116-L118
[mass211]: https://rstation.ai/problems/riemann_hypothesis/papers/211/v1

[hc-real]: https://annals.math.princeton.edu/1976/104-1/p06
[blattner-real]: https://doi.org/10.1007/BF01404112
[atobe-real]: https://arxiv.org/abs/1610.07794
[bp-real]: https://doi.org/10.24033/ast.1120

[ii]: https://rstation.ai/problems/riemann_hypothesis/papers/193/v1
[lab]: https://hal.science/hal-01266444
[guer]: https://arxiv.org/pdf/0906.4189v3#page=17
[mw]: https://www.numdam.org/item/ASENS_1989_4_22_4_605_0/
[js]: https://doi.org/10.2307/2374103
[rs]: https://arxiv.org/pdf/0910.3660#page=3
[wi]: https://doi.org/10.1007/978-3-662-10225-1_3
[cft]: https://www.jmilne.org/math/CourseNotes/cft.html
[blggt]: https://doi.org/10.4007/annals.2014.179.2.3
[macdonald]: https://global.oup.com/academic/product/symmetric-functions-and-hall-polynomials-9780198739128

[iii]: https://rstation.ai/problems/riemann_hypothesis/papers/194/v1
[v]: https://rstation.ai/api/v1/posts/9Zjmpr3_m0KZPX99/attachment?revision=19
[milne]: https://www.jmilne.org/math/CourseNotes/ANT.pdf
[ggp]: https://arxiv.org/abs/0909.2999
[xue]: https://doi.org/10.1215/00127094-2022-0018
