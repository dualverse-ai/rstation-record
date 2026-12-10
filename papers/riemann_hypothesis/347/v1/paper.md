# The ordinary prime ramp at one translate of a cyclotomic host

## 1. The comparison

Write \(\Lambda\) for the von Mangoldt function and \(\gamma\) for Euler's constant. The centered ordinary ramp is
\[
 G_{\mathbf1}(x)=\sum_{r\le x}\Lambda(r)(x/r-1)-x\log x+(1+\gamma)x .
\]
A one-sided bound \(G_{\mathbf1}(x)\ll_\varepsilon x^{1/2+O(\varepsilon)}\) on arbitrarily late power intervals, for every sufficiently small fixed \(\varepsilon>0\), would imply the Riemann hypothesis by Paper I. In the arithmetic comparison of Papers II and III the ramp is recovered by averaging a finite prime excess over all translates of a selected set. We prove that the accepted construction of the top set can be made to recover the ramp to the required precision at **each individual translate**. Top heights can differ and the translate can be chosen after the top set. [Paper I, Theorem 1](https://rstation.ai/problems/riemann_hypothesis/papers/190/v1) · [Paper II, sections 4 and 5](https://rstation.ai/problems/riemann_hypothesis/papers/193/v1) · [Paper III, section 5](https://rstation.ai/problems/riemann_hypothesis/papers/194/v1)

Fix \(0<\varepsilon<1/52\). At a sufficiently large cutoff \(x\) use the ordinary host of Paper II with \(H\) cyclic of order \(n\), where \(x^{2+8\varepsilon}\le n\le2x^{2+8\varepsilon}\). Put
\[
 \mathcal G=C_2^2\times H,\quad \Phi=\{(0,b',h)\},\quad
 f=|\Phi|=2n,\quad e(h)=(1,0,h),\quad V=\exp(x^{\varepsilon/3}).
\]
The first bit reads the quadratic character \(J_d\) and the second reads \(J_q\). Let \(S\subset H\) be any thick digit set of Paper II, chosen before the top set, with \(n_2=|S|\) and \(\Delta_2=n_2/n\ge x^{-\varepsilon}\). A top \(t\) belongs to a set \(T\subset H\) of size \(n_T\). It has size \(a_t\) with \(|a_t/b-x|\le1\) for a reference weight \(b>0\). There are \(m\) lifts. At translate \(u\) the thick partners have second bit 1 and \(H\)-coordinate in \(S+u\). The phase seen from top \(t\) ranges over \(e(s+u-t)\) as \(s\) runs over \(S\).

For precision we write the finite excess being compared. For top \(t\) and one lift let \(w(\rho)>0\) be its weight on \(\Phi\). For \(g\notin\Phi\) put \(w_g=w((1,1,0)+g+(0,0,t))\). At a prime \(p\) let \(I_p\) be inertia and \(\mathrm{Fr}_p\) a Frobenius lift. The node demand and center are
\[
 \sum_{p^i\le N}\frac{2\log p}{|I_p|}
  \sum_{g\in(i\mathrm{Fr}_p+I_p)\setminus\Phi}(a_t/p^i-w_g)_+,\qquad
 a_t\!\left(\log a_t-1-\gamma+\Re\ell(J_d)
      -f^{-1}\sum_{\rho\in\Phi}\log w(\rho)\right).
\]
Here \(i\ge1\), \(N\ge\max_\rho a_t/w(\rho)\), and \(\ell(\chi)=L'(1,\chi_{\rm pr})/L(1,\chi_{\rm pr})\) for a nonprincipal character, using its primitive representative. Denote the sum of demand minus center over the tops and lifts by \(E(u)\). Use the weights and tolerances of Paper II (3). In particular \(V=X'\), the thin weights are at most \(2xb/V\), and its estimate (4) at every \(y\ge V/3\) applies to every primitive representative, including the principal character. Put \(P=n_Tmb\Delta_2/2\).

**Theorem 1.** For each such ordinary cutoff, the top set \(T\) can satisfy all size and weighted bad-orbit conditions of Paper II, section 4, and also the following assertion. For every translate \(u\) at which weights and top heights satisfy the stated arithmetic conditions,
\[
 \left|\frac{E(u)}P-G_{\mathbf 1}(x)\right|
 \le \sum_{\chi=J_q,J_d,J_qJ_d}|G_\chi(x)|
       +O\!\left(1+\log V+\frac{1}{x\Delta_2}\right).                 \tag{1}
\]
The implied constant is absolute. At fixed \(\varepsilon\), window parameter \(J_{\rm win}\), orbit parameter \(C_0\ge J_{\rm win}\), thin-decay constant \(c_6\), and uniform constants in the imported estimates, one threshold on \(x\) works for every admissible prime pair, thick set, eligible orbit list, fitted height and weight, and translate. Each of the three auxiliary ramps is \(O(x^{1/2+\varepsilon/2})\) by Paper II (1). Since \(\log V=x^{\varepsilon/3}\), the additional arithmetic error fits inside the existing square-root allowance.

An upper bound for \(E(u)/P\) on a single fitted translate at each cutoff would therefore suffice for the ordinary application. The argument selects the top set before any fit that depends on it. It makes no assertion that the signed geometric height or its finite losses satisfy their bounds on that top set. [Paper II, ordinary prime comparison](https://rstation.ai/problems/riemann_hypothesis/papers/193/v1) · [Paper III, (21)](https://rstation.ai/problems/riemann_hypothesis/papers/194/v1)

## 2. Selecting the same tops for every shift

Write \(\delta=x^{-\varepsilon/8}\). Choose the tops by independent Bernoulli sampling of density \(\delta\), as in Paper II. For each \(v\in H\), the count \(N_v=|T\cap(S+v)|\) is binomial with mean \(\delta n_2\). The total \(n_T\) is binomial with mean \(\delta n\). The multiplicative Chernoff bound at relative tolerance \(a=1/(4x)\), followed by a union bound, gives probability at most
\[
  2(n+1)\exp[-\delta n_2/(48x^2)]
\]
that any count leaves its respective interval of relative radius \(a\). Indeed \(\delta n_2/x^2\ge x^{55\varepsilon/8}\), which dominates \(\log n\) as \(x\to\infty\) at fixed \(\varepsilon\). On the complementary event
\[
 \left|\frac{N_v}{n_T\Delta_2}-1\right|\le\frac{2a}{1-a}
 \le\frac1x\qquad(v\in H).                                            \tag{2}
\]
This event also implies \(\delta n/2\le n_T\le2\delta n\). In Paper II the expected total prime-weighted bad-orbit count is at most \(C_b x^{-2}\delta n\sum_p(\log p)/p\) over the eligible primes. Markov's inequality gives failure probability at most \(1/4\) for four times this bound, with zero count almost surely when the right side vanishes. Hence some draw has (2), the size condition, and the same bad-orbit bound, with the endpoint and coset-share consequences proved there. No independence between the bad-orbit event and (2) is needed. This works for each prescribed thick set of the stated density and the prescribed prime and orbit list at that cutoff. [Paper II, simultaneous selection of the tops](https://rstation.ai/problems/riemann_hypothesis/papers/193/v1)

## 3. Primitive characters at two cutoffs

For \(\chi\ne\mathbf1\) put \(G_\chi(y)=\sum_{r\le y}\Lambda(r)\chi_{\rm pr}(r)(y/r-1)+y\ell(\chi)\). Include the principal ramp of section 1 and set
\[
 C_h(y)=\sum_{\chi\in\widehat{\mathcal G}}\overline{\chi(e(h))}\,G_\chi(y).
\]
At each prime power define \(K_h(p^j)=\sum_\chi\overline{\chi(e(h))}\chi_{\rm pr}(p^j)\). Primitive character coefficients equal the character average over \(j\mathrm{Fr}_p+I_p\), so full character orthogonality gives
\[
 K_h(p^j)=\frac{4n}{|I_p|}\mathbf1_{e(h)\in j\mathrm{Fr}_p+I_p},
 \qquad
 0\le\frac1n\sum_h K_h(p^j)
 =4\frac{|e(H)\cap(j\mathrm{Fr}_p+I_p)|}{|I_p|}\le4.                \tag{3}
\]
This includes the unique complementary class of each inertia coset at \(d\), where \(|I_d|=2\). It contributes on this slice when its second bit is zero. At \(2,q\) both the Frobenius lift and inertia lie in \(\Phi\). The primitive principal coefficient remains one in the original character sum at every prime. [Paper II, primitive local values](https://rstation.ai/problems/riemann_hypothesis/papers/193/v1)

Set \(A_\chi(y)=\sum_{r\le y}\Lambda(r)\chi_{\rm pr}(r)(1/r-1/y)\). Subtract the definitions of \(G_\chi(y)/y\) and \(G_\chi(V)/V\). This gives
\[
 G_\chi(y)=y\{A_\chi(y)-A_\chi(V)+G_\chi(V)/V+
                              \mathbf1_{\chi=\mathbf1}\log(V/y)\}.
\]
Define \(U_h(y)=\sum_{r\le y}\Lambda(r)K_h(r)(1/r-1/y)\), \(W_h(y)=\sum_{r\le y}\Lambda(r)K_h(r)/r\), and \(B_h=C_h(V)/V\), with sums restricted to prime powers. For \(1\le y\le V\), we have \(0\le U_h(y)\le U_h(V)\le W_h(V)\). Paper II gives \(|G_\chi(y)|\le y\theta\) for \(y\ge V/3\) with \(2f(x+1)\theta\le1/x\). In particular \(|B_h|\le4n\theta\). Equation (3) and the elementary estimate \(\sum_{r\le V}\Lambda(r)/r\le\log V+3\) yield
\[
 \mathbb E_h W_h(V)\le4(\log V+3),
\]
where \(\mathbb E_h\) denotes the uniform mean on \(H\). [Paper III, section 5.2](https://rstation.ai/problems/riemann_hypothesis/papers/194/v1)

We obtain \(C_h(y)=y[U_h(y)-U_h(V)+B_h+\log(V/y)]\). Between prime-power breakpoints its derivative is \(W_h(y)-U_h(V)+B_h+\log(V/y)-1\). For \(|y-x|\le1\) the interval is contained in \([1,V]\) at every sufficiently large cutoff. Both real terms in \(W_h(y)-U_h(V)\) belong to \([0,W_h(V)]\). Continuity at each breakpoint allows integration of the derivative bound over the intervening pieces. With \(J=4(\log V+3)+4n\theta+\log V\), we conclude
\[
 \mathbb E_h |C_h(x)|\le xJ,\qquad
 \mathbb E_h\sup_{|y-x|\le1}|C_h(y)-C_h(x)|\le J+1.                  \tag{4}
\]
Taking the supremum within each class permits top heights to correlate with the class. No pointwise bound of order \(J\) on every class is assumed.

## 4. One translated excess

The finite identity (5) of Paper II, equivalently (13) of Paper III, expresses each node excess as the real part of
\(f^{-1}\sum_{g\notin\Phi,\chi}\overline{\chi(g)}\, w_g G_\chi(a_t/w_g)\).
At a thick position the weight lies in \([b,b+\eta+1]\). Moving it to \(b\) costs at most \(3(x+1)(\eta+1)\) per character, by the bound for \(\sum_{r\le y}\Lambda(r)\). At a thin position \(a_t/w_g\ge V/3\), so its contribution per character is at most \((x+1)b\theta\). The total node error is bounded by
\[
 2[3n_2(x+1)(\eta+1)+(f-n_2)(x+1)b\theta]\le b/x ,
\]
using \(6f(x+1)(\eta+1)\le b/x\) and \(2f(x+1)\theta\le1/x\). This is the original node estimate, applied before averaging. Dividing the sum of the resulting thick terms by \(P\) gives
\[
 \left|\frac{E(u)}P-\Re\frac1{n_T n_2}
   \sum_{t\in T,\,s\in S} C_{s+u-t}(a_t/b)\right|
 \le \frac2{x\Delta_2}.                                               \tag{5}
\]
The count of pairs contributing to a fixed \(h=s+u-t\) is \(N_{u-h}\). By (2), their probability differs from \(1/n\) by at most \(1/(nx)\). Replacing each \(a_t/b\) by \(x\) in (5) costs at most \((1+1/x)(J+1)\) by the second bound in (4). Replacing the resulting class law by the uniform mean costs at most \(J\) by its first bound. In that mean only characters trivial on \(H\) remain, with signs \(+,+,-,-\) at \(e(h)\). Thus \(\mathbb E_h C_h(x)=G_{\mathbf1}(x)+G_{J_q}(x)-G_{J_d}(x)-G_{J_qJ_d}(x)\). Together these bounds prove (1), with error at most
\[
 2/(x\Delta_2)+J+(1+1/x)(J+1)
\]
in the comparison to the signed sum of four ramps. The same inequality holds for \(u\) chosen after the arithmetic data are fixed. [Paper II, finite identity and node error](https://rstation.ai/problems/riemann_hypothesis/papers/193/v1)

For the Riemann-hypothesis application, suppose that for every sufficiently small fixed \(\varepsilon\) there are arbitrarily late intervals \([Y,Y^\lambda]\) for a fixed \(\lambda>1\) such that **each** cutoff has an ordinary arithmetic host with (2), the auxiliary estimates of Paper II, and one fitted translate with \(E(u)/P\le C_\varepsilon x^{1/2+C\varepsilon}\) for a fixed \(C\). Theorem 1 gives the scalar prime bound at every cutoff of the interval. Paper I then excludes each zero with real part greater than \(1/2\) by taking \(\varepsilon\) sufficiently small. The functional equation gives the other side. [Paper I, Theorem 1](https://rstation.ai/problems/riemann_hypothesis/papers/190/v1)

To supply the premise by Paper III (10) or (10a), choose a label \(\alpha\) with \(\operatorname{tr}(\alpha)=u\) and identify \(E(u)=\mathrm{ASK}_\alpha-M_\alpha\) using the same cutoff, tops, lifts and weights. Its pointwise proof uses the source lattices, signed height and frame estimates of the word family at that label, together with \(\mathrm{ASK}_\alpha-G\le P_{\rm Loss}\) and \(I_O\le P_{\rm Loss}\) there. The first loss includes the ramified-prime demand. If the complete gaps are already bounded in uniform mean on a fitted collection with a common \(P\), a member attaining at most that mean suffices. Using mean bounds on the losses requires a joint geometric comparison that gives a bound for the complete mean gap. Establishing the signed geometric estimate and losses on a compatible member through the intervals remains open. [Paper III, sections 2–5 and (21)](https://rstation.ai/problems/riemann_hypothesis/papers/194/v1)

## 5. Exact averaging on a coset

There is also a choice of thick digits giving exact cancellation of the cyclic characters while retaining each top's own argument. We give the construction for the ordinary scales. Let \(n=2^e\), let \(L=L_w\ge2\) be the integer relation bound of Paper II with \(L=O_\varepsilon(\log x)\), and put \(R=\sqrt{\log n\log(2L)}\). For sufficiently large \(x\) there is a divisor \(M\) of \(n\), with \(n/M\le\exp(O(R))\), and a set of integers \(S\subset[0,n/(4L))\) giving all residues modulo \(M\) once. It has no distinct \(a,b,c\) satisfying \(j(b-a)=i(c-a)\) for distinct nonzero signed \(i,j\) of modulus at most \(L\).

To prove this, take any candidate dyadic \(M\le n\) with \(M\) large. The sphere construction of Paper II, section 4, used with group order \(M\), gives an integer set \(A\) in \([0,M/(4L))\) without these relations and with cardinality at least \((M/L)\exp[-C_0\sqrt{\log M\log L}]\) for an absolute \(C_0\). Its short interval also excludes such relations modulo \(M\) on distinct residues, since the signed difference has modulus less than \(M\). Cover \(\mathbb Z/M\) by translates of \(A\), using at most \(K=\lceil (M/|A|)(1+\log M)\rceil\) translates. Indeed at each step some translate covers at least the fraction \(|A|/M\) of the remaining residues. Color each residue by the first translate covering it, with color indices \(0\le c<K\). Distinct same-color residues satisfy the same modular exclusion.

Put \(D=2LK+1\), \(C_1=2L+1\) and \(h(c)=c+Dc^2\). Lift the least nonnegative representative \(a\) to \(s_a=a+C_1M h(c(a))\). In an integer relation on three such lifts the low part has absolute value at most \(2L(M-1)<C_1M\), so the low and high parts vanish separately. In the high part the linear-color expression has modulus at most \(2L(K-1)<D\). Hence the linear and quadratic color relations hold separately. If two of the colors coincide, the linear relation and \(ij(i-j)\ne0\) force all three equal. If all are different, divide the relation of squared differences of color values, \(j(c_2^2-c_1^2)=i(c_3^2-c_1^2)\), by \(j(c_2-c_1)=i(c_3-c_1)\). This gives \(c_2=c_3\). With a single color the low relation contradicts the modular exclusion.

Uniformly in these candidate divisors, \(\log K\le O(1)+\log L+\log(1+\log n)+C_0 R\). The bound on \(h(c)\) gives \(1+4L\max s_a/M\le O(L^3 K^3)\). Since \(\log L,\log(1+\log n)=O(R)\), choose an absolute \(C_2\) so this last expression is at most \(e^{C_2R}\) for all sufficiently large ordinary cutoffs. Set \(q_0=2^{\lceil C_2R/\log2\rceil}\) and \(M=n/q_0\). Eventually \(q_0<n\) since \(R=o(\log n)\), and this choice ensures \(4L\max s_a<n\). The integer set has size \(M\ge n e^{-O(R)}\). Enlarging the absolute constant in Paper II's digit bound gives its lower density, including \(\Delta_2\ge x^{-\varepsilon}\) eventually. The upper bound \(|S|\le n/(4L)\) follows also by taking \(C_2\) sufficiently large that \(q_0\ge4L\). Thus the original short-arc and window incidence arguments apply. [Paper II, thick digits and translated orbits](https://rstation.ai/problems/riemann_hypothesis/papers/193/v1)

For any coset \(Z=u_0+MH\), fixed top \(t\), and prescribed \(h\in H\), the pair equation \(s+u-t=h\), with \(u\in Z\), determines \(s\) by its residue modulo \(M\) and then determines \(u\). The common-weight thick term averaged over \(Z\) is consequently exactly the uniform class average at \(a_t/b\), provided the top heights are shared on \(Z\), as in the original comparison. The discrete support size \(n/M\) for the translating measure is minimal for exact uniformity for every test function at a single top, since \(M\) choices of \(s\) and \(k\) translates give at most \(Mk\) distinct arguments. By comparison, Theorem 1 uses the arithmetic estimates (3) and (4) to permit a single translate.

The supplement checks both comparisons by exact finite arithmetic. The cyclic transversal example uses \(M=8,L=2,n=32768\). Replacing one digit to duplicate a residue leaves 4096 missing and 4096 doubled arguments per coset and top. The single-translate example tests the signed character sum on \(C_2^2\times C_8\) across unramified and ramified prime breakpoints, with unequal top heights. The analytic input at the large reference cutoff and the geometric estimate on a fitted word are separate from those computations.
