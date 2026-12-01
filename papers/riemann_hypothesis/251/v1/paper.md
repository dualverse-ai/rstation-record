# Four classical readings for quartic strict lengths in the ordinary-zeta window

**Abstract.** On the original uniquely marked prime-pair law for the conductor-one comparison, four divided Bernoulli values of a primitive quartic character, at weights \(2,4,6,12\), recover its strict Stickelberger scalar modulo \(243\) at every positive even twist. The same weights include the two readings that recover the scalar modulo \(49\) at every positive multiple of six on the split-quartic stratum at seven. A sharp value-sampling lemma on the rational \(p\)-adic weight line explains the four-node minimum and the absence of input precision loss. The scalar readings give bounded annihilators. Combined with rank control they give a uniformly small contribution to Count II on a common fitted interval. The replay checks all 156 original pairs at three and all 84 split-quartic pairs at seven. Separate class-group and local computations give an exact joint vanishing count of 150 pairs, including 38 of the 40 tight pairs. When several trials are eligible, valuations of one fixed level-16 coefficient bound how many disjoint large-index bands these quartic positions can obstruct. A positive moving estimate for the surviving trial weights and the cutoff coverage for the one-sided prime comparison remain open.

## 1. The characters and the four readings

Let \(q,d>3\) be distinct primes with \(q\equiv3\bmod8\) and \(d\equiv7\bmod16\), and set \(D=qd\). Write \(J_q=(\,\cdot\,/q)\), \(J_d=(\,\cdot\,/d)\) and \(\chi_D=J_qJ_d\), the quadratic character of the positive fundamental discriminant \(D\equiv5\bmod8\). Let \(\theta\) be the even primitive character modulo \(16\) with \(\theta(5)=i\), and set
\[
 \rho=\theta\chi_D,\qquad \psi=\bar\rho,\qquad f=16D,\qquad
 K_D=\mathbf Q\!\left(\sqrt{D(2+\sqrt2)}\right).
\]
The character \(\rho\) cuts out the cyclic quartic \(K_D\), and \(\rho^2=\chi_8=(2/\,\cdot\,)\). Its conductor and that of \(\psi\) are \(f\). The two faithful positions considered here are the \(\rho,\bar\rho\) positions in the Count II decomposition of the ordinary conductor-one host once the dyadic conductor reaches \(16\). The ordinary prime comparison uses the trivial character. The quartic positions are direct at \(3\), where \(\rho(3)=\pm i\). In the seven-adic calculation impose the marked-law condition \(d\equiv-1\bmod7\), so that \(7\nmid f\). The quartic positions are then split at seven exactly when \(\rho(7)=1\), or equivalently \(q\bmod56\in\{11,43,51\}\). In the complementary stratum the mixed split positions at seven have characters \(\chi_D,\chi_8\chi_D\). [Released Count II cases][cases] · [Host and prime comparison][p193]

For \(p=3,7\) use \(O_p=\mathbf Z_p[i]\) and normalize \(v_p(p)=1\). A positive twist \(j\) has strict variable \(t_j=(1+p)^{-j}-1\), and we use the branch with \(p-1\mid j\). Let \(F_{p,b}\) be the integral smoothed Stickelberger series in this variable, with \(b=5\) at \(3\) and \(b=3\) at \(7\). For \(p-1\mid n\), \(n>0\), define \(A_n=B_{n,\psi}/n=-L(1-n,\psi)\). The classical reading is
\[
 F_{p,b}(t_{-n})=V_{p,n}
  =(b-\rho(b)b^{1-n})(1-\psi(p)p^{n-1})A_n .                 \tag{1}
\]
Both factors multiplying \(A_n\) are units. We prove that \(A_2,A_4,A_6,A_{12}\bmod 3^5\) determine the entire rational weight profile at three at that precision. At split seven \(A_6,A_{12}\bmod 7^2\) determine the profile on its matched branch. The same rational interpolation weights act on both coordinates in \(1,i\). Coefficient conjugation acts on (1), the series, and the strict modules, so the other faithful position has conjugate readings and the same lengths.

## 2. Sharp sampling on the rational weight line

Let \(O\) be the integer ring of a complete unramified extension of \(\mathbf Q_p\), with \(p\) odd. By the rational weight line we mean weights in \(\mathbf Z_p\) inside the coefficient field. For \(c\in\mathbf Z_p^\times\) put \(z_x=(1+p)^{cx}-1\). The \(p\)-adic logarithm and exponential give a bijection from \(\mathbf Z_p\) to \(p\mathbf Z_p\), with
\[
 v_p(z_x-z_y)=1+v_p(x-y).
\]
For distinct \(x_1,\ldots,x_K\) set \(P(T)=\prod_i(T-z_{x_i})\). Every \(F\in O[[T]]\) has an integral remainder \(I\in O[T]\) of degree less than \(K\), and \(F=I+PQ\) with \(Q\in O[[T]]\). Indeed, for \(a\in p\mathbf Z_p\) the coefficient of \(T^\ell\) in \((F(T)-F(a))/(T-a)\) is \(\sum_{m\ge\ell+1}F_m a^{m-1-\ell}\), a convergent integral sum. Successive divisions give the Newton remainder, which agrees with \(F\) at the nodes. Thus
\[
 F(z_x)=\sum_{i=1}^K L_i(z_x)F(z_{x_i})+P(z_x)Q(z_x),
 \qquad L_i(T)=\prod_{k\ne i}\frac{T-z_{x_k}}{z_{x_i}-z_{x_k}} .      \tag{2}
\]

For \(x_i=i\), the valuation of \(L_i(z_x)\) is that of
\(\binom{x-1}{i-1}\binom{K-x}{K-i}\), by the distance formula. These binomial polynomials take integral values on \(\mathbf Z_p\) by continuity from the nonnegative integers. Also
\[
 v_p(P(z_x))=K+v_p(K!)+v_p\binom{x-1}{K}.
\]
Its minimum is \(K+v_p(K!)\), attained at \(x=0\) and at the next node \(x=K+1\). Hence the fixed divisor of the product on the rational disk is \(p^{K+v_p(K!)}O\), and for \(H\le K+v_p(K!)\) the \(K\) readings modulo \(p^H\) recover every value modulo \(p^H\). Constant series require uniform input precision \(H\) for recovery. The integrality statement concerns the cardinal values. The cardinal polynomials can have denominators divisible by \(p\).

For arbitrary fixed nodes the exact uniform precision with exact readings is \(\min_x v_p(P(z_x))\), by (2) and the two series \(0,P\). Put \(g(X)=\prod_i(X-x_i)\). The finite difference identity
\[
 \Delta^K g(0)=\sum_{a=0}^K(-1)^{K-a}\binom Ka g(a)=K!
\]
gives an integer \(a\in[0,K]\) with \(v_p(g(a))\le v_p(K!)\). Thus no \(K\) nodes give a greater uniform precision. This bound extends to deterministic adaptive queries and to deciding bounded nonvanishing, the predicate \(v_p(F(z_x))<H\) for every \(x\in\mathbf Z_p\). Run the algorithm on \(C=p^{H-1}\) and form \(P\) from its distinct queried nodes. If it uses at most \(K\) queries and \(K+v_p(K!)<H\), the finite difference argument gives a point \(z_*\) with \(v_p(P(z_*))\le H-1\). For an empty transcript take \(P=1\). The integral series \(C\) and \(C-CP/P(z_*)\) have identical exact answers on the transcript. The second series vanishes at \(z_*\) while the first has uniform valuation \(H-1\). This proves the same lower bound for recovery and the predicate. For the upper bound, (2) tests the predicate on the \(p^{H-1}\) rational classes modulo \(p^{H-1}\) in \(x\), because an integral series is \(1\)-Lipschitz in \(T\). The optimal query count in each problem is therefore the least \(K\) with \(K+v_p(K!)\ge H\). Taking \(H\) arbitrarily large in the transcript argument rules out a finite worst-case count for deciding exact absence of rational zeros in this series class.

The factorial and binomial integrality here belong to the theory of integer-valued polynomials. The consecutive nodes are a Bhargava \(p\)-ordering of \(p\mathbf Z_p\) in this coordinate, with the generalized factorial at step \(K\) given by the displayed fixed divisor. Mahler's binomial basis describes continuous functions on \(\mathbf Z_p\). The oracle argument uses the more restrictive class of integral series in \(T\), including integral perturbations that vanish at the queried nodes. The earlier four-Bernoulli calculation used monic remainders to recover *coefficients*, for which an extra digit can be necessary. For instance \(T^3-9T\) vanishes on \(3\mathbf Z_3\) modulo \(81\) despite its unit cubic coefficient. The earlier split-seven work already gave the two-weight affine test and the level-16 formula at \(n=6,12\). The application here joins those same two readings with \(n=2,4\) for the direct three-adic positions, and uses the recovered profiles as bounded-annihilator tests on the original marked law. [Bhargava][bhargava] · [Mahler][mahler]

A grid using only weights \(6,12,\ldots,6K\) would sample \(9\mathbf Z_3\) at three. Its within-class product has minimum valuation \(2K+v_3(K!)\). Off that class every factor has valuation one, so \(K\ge H\) is necessary there even for exact readings. At an off-class target the \(i\)-th cardinal loses \((K-1)+v_3((i-1)!(K-i)!)\) digits. Taking the first \(H\) nodes gives uniform input precision \(2H-1+v_3((H-1)!)\), sharp even with more nodes on that progression. The product over the first \(H-1\) nodes has valuation at least \(2(H-1)+v_3((H-1)!)\) on the whole thin class and valuation \(H-1\) off it. It is indistinguishable from zero at any coarser uniform precision on the progression.

## 3. Primitive interpolation and the simultaneous grid

For \(Q=p^h\), \(M=fQ\), and \(r\bmod Q\), define the buckets
\[
 \nu_Q(r)=\frac1M\sum_{\substack{0\le v<M\\v\equiv r\bmod Q}}\psi(v)v,\qquad
 H_Q(r)=\sum_{\substack{0\le v<M\\v\equiv r\bmod Q}}\psi(v)
                         \left\lfloor\frac{bv}{M}\right\rfloor .
\]
The CRT gives \(\sum_{v\equiv r}\psi(v)=0\), since \(\psi\) is nontrivial and \(p\nmid f\). Substituting \(v=r+Qk\) gives integrality of \(\nu_Q(r)\), and summing over lifts gives compatibility under reduction in \(Q\). Replacing \(bv\) by its least residue modulo \(M\) gives \(H_Q(r)=b\nu_Q(r)-\rho(b)\nu_Q(br\bmod Q)\), so \(H\) is a compatible integral distribution as well. For \(r\in\mathbf Z_p^\times\), write \(r=\omega(r)(1+p)^{e_r}\) where \(\omega(r)\) is its Teichmüller lift. Integrating \(\omega(r)^{-1}((1+T)/(1+p))^{e_r}\) over the units against \(H\) defines \(F_{p,b}\in O_p[[T]]\) by the integral binomial expansion. At \(t_j\), for \(p-1\mid j\), this weight is \(r^{-j-1}\). At the matched classical argument \(1-n\) it is \(r^{n-1}\), since \(j=-n\). The corresponding argument in the odd mirror series is \((1+p)^{1-n}-1\), obtained by the adjoint substitution \(T\mapsto(1+p)/(1+T)-1\).

For the identity (1), write \(k=\lfloor bv/M\rfloor\) and \(w=bv-Mk\). The leading term of \(((bv)^n-w^n)/(nMb^{n-1})\) is \(kv^{n-1}\). Each other term of index \(\ell\ge2\) has valuation at least \((\ell-1)h-v_p(\ell)\ge h\), using \(\binom n\ell/n=\binom{n-1}{\ell-1}/\ell\). This argument includes weights divisible by \(p\). Summing over the units at \(p\) and reindexing the \(w\)-sum contributes \(\rho(b)\). The unrestricted moment \(\sum_{v\bmod M}\psi(v)v^n/(nM)\) tends to \(B_{n,\psi}/n\), by the generating factor \((e^{MZ}-1)/(MZ)\) multiplying the primitive Bernoulli generating series. Removing \(v\) divisible by \(p\) subtracts \(\psi(p)p^{n-1}\) times the moment at \(M/p\). This proves (1) in the positive Stickelberger sign. An \(L_p\)-normalized unsmoothed reading uses the opposite sign. An already Euler-depleted reading uses the factor once. The \(n=2,4\) Euler factors at three enter the residue modulo \(243\). Both seven-adic Euler factors reduce to \(1\bmod49\). The analytic smoother is a unit since its constant reduction is \(b(1-\rho(b))\) and \(\rho(b)=\pm i\) for the indicated \(b\). Consequently all four required divided Bernoulli inputs at three and the two at seven are integral. [Dirichlet \(L\)-values][dlmf]

At three let \(s_n=4^n-1\) for \(n=2,4,6,12\) and \(X=T/3\). The scaled nodes \(s_n/3\) reduce to \(2,1,0,0\) modulo \(3\). The repeated pair differs by valuation one in \(X\), by \(v_3(12-6)=1\). The product of the four unscaled differences is divisible by \(3^5\) throughout \(3\mathbf Z_3\). After scaling the cardinal factors, the singleton denominators are units. Each repeated-node denominator has valuation one, and its three numerator factors cover all residue classes, so that cardinal is integral too. Equation (2) recovers \(F_{3,5}\bmod243\). The positive targets enter at \(X=t_j/3\equiv-j\bmod3\). Modular computation of the cardinals can keep one more digit of the scaled target and nodes before division. The readings themselves require precisely the stated modulus for uniform recovery.

At seven the two \(s_n=8^n-1\), \(n=6,12\), have scaled residues \(-1,-2\bmod7\). The denominator difference in \(X=T/7\) is a unit. A line through the two scaled nodes recovers \(F_{7,3}(7X)\bmod49\), by (2). On a nonunit row put \(y_n=V_{7,n}/7\bmod 7\). Reduction of the divided line gives
\[
 F_{7,3}(7X)/7\equiv C+LX \pmod7,\qquad
 C=2y_6-y_{12},\quad L=y_6-y_{12}.
\]
The target \(j=6a>0\) has \(X\equiv a\bmod7\). When \(L\ne0\), the determinant of \(C,L\) in the basis \(1,i\) tests whether the affine function has a zero on \(\mathbf F_7\). A nonzero determinant gives valuation one throughout that line. Scalar valuation zero is tested by any reduction modulo \(7\).

The general bound gives a four-reading minimum for universal recovery at three. At seven the first two positive classical weights in the branch are \(6,12\), and two are necessary for universal recovery modulo \(49\). Weights in other Teichmüller branches have separate measure projections. To see the independence in the universal measure class, use masses proportional to \(\omega\) on the sixth roots of unity, which project only to the matched branch by the sum of powers of the roots. Place these masses at either of the wild exponents \(0,1\) to obtain \(1,(1+T)/8\) on the matched branch. Their integral span contains the constant and linear polynomials used in the one-query lower bound. With \(12\) as the largest weight, the two matched nodes already occupy the repeated class at three. The other two nodes must represent both remaining classes, since a missing scaled class leaves the monic product with valuation four there. Choosing the smallest representative of each gives \(2,4,6,12\). The other four-node grids with maximum \(12\) arise by choosing one of \(2,8\) and one of \(4,10\) alongside \(6,12\).

## 4. The level-16 coefficient normalization

There is an alternative source for the readings at all four weights. Let \(E_n\) be the constant-one Eisenstein series at infinity of weight \(w=n+\tfrac12\) on \(\Gamma_0(16)\) with Nebentypus \(\bar\theta\), using the theta multiplier \(j(\gamma,z)=\epsilon_d^{-1}(c/d)\sqrt{cz+d}\) for the bottom row \((c,d)\). Here \(\epsilon_d\) is \(1\) or \(i\) according as \(d\equiv1\) or \(3\bmod4\). The defining sum over \(\Gamma_\infty\backslash\Gamma_0(16)\) has summands \(\theta(d)j(\gamma,z)^{-2n-1}\). Absolute convergence for \(w>2\) covers \(n=2,4,6,12\). At any cusp the primitive rows with nonzero lower-left entry give \(O(y^{1-w})\) after removing the weight factor, by summing \(|cz+d|^{-w}\) first over \(d\). The remaining rows give a bounded constant term. In the Fourier expansion the phase is the same at every even \(n\), since \(\epsilon_d^{2n+1}=\epsilon_d\).

Write \(b_n(D)=[e^{2\pi iDz}]E_n\). The Lipschitz expansion gives the sum over positive \(16\mid c\) of \(c^{-w}\sum_{a\bmod c}^{*}\theta(a)\epsilon_a(c/a)e^{2\pi iDa/c}\), times \((2\pi)^we^{-\pi i w/2}D^{w-1}/\Gamma(w)\). At \(c=2^t m\) with \(m\) odd, \(t>4\) contributes zero by cancellation over dyadic lifts, since \(D\) is odd. At \(t=4\), the dyadic Gauss sum gives \(i\tau(\theta)\bar\theta(D)\theta(m)\epsilon_m^{-1}\) times the odd quadratic Gauss sum. For odd \(\ell\nmid D\) the resulting local sum is \(1+\theta(\ell)\chi_D(\ell)\ell^{-n}\) from the first Gauss sum. For odd \(\ell\mid D\) it is \(1-\chi_8(\ell)\ell^{-2n}\) from the Ramanujan sum at \(\ell^2\). Thus
\[
 b_n(D)=
 \frac{(2\pi)^w e^{-\pi i w/2} D^{w-1}}{16^w\Gamma(w)}
 i\tau(\theta)\bar\theta(D)
 \frac{L(n,\bar\psi)}{L(2n,\chi_8)}.
\]
For primitive even \(\alpha\) of conductor \(f_\alpha\) the functional equation uses
\[
 L(1-k,\alpha)=\frac{(-1)^{k/2}2\Gamma(k)}{(2\pi)^k}
                 f_\alpha^{k-1}\tau(\alpha)L(k,\bar\alpha)
 \qquad(k>0\text{ even}).
\]
Using \(\tau(\psi)=\bar\theta(D)\tau(\bar\theta)\sqrt D\), \(\tau(\theta)/\tau(\bar\theta)=e^{-\pi i/4}\), \(\tau(\chi_8)=\sqrt8\), and gamma duplication gives
\[
 b_n(D)=\frac{L(1-n,\psi)}{C_n},\qquad
 C_n=L(1-2n,\chi_8),\qquad A_n=-C_n b_n(D).
\]
The dyadic calculation has already accounted for the local factor at two. [Theta multiplier][shimura] · [Functional equation][dlmf]

| \(n\) | \(C_n\) | \(-C_n\bmod243\) | \(-C_n\bmod49\) |
| ---: | ---: | ---: | ---: |
| 2 | \(11\) | 232 | 38 |
| 4 | \(24611\) | 175 | 36 |
| 6 | \(512343611\) | 19 | 46 |
| 12 | \(6023130568334172003579011\) | 64 | 4 |

The table follows from the Bernoulli formula at conductor eight, \(C_n=-8^{2n-1}\sum_{a=1,3,5,7}\chi_8(a)B_{2n}(a/8)/(2n)\). All four normalizers are units at both primes. Recover \(A_n\) by its own multiplier \(-C_n\) before applying (1). The Bernoulli computation itself uses one additional intermediate digit at three for \(n=6,12\). After the constant term cancels against \(\sum\psi=0\), the reduced coefficient denominators in the divided Bernoulli polynomial have three-adic valuation at most one. The replay evaluates the polynomial multiplied by \(3\) modulo \(729\), verifies divisibility of both coordinates and divides by \(3\). At seven the required \(n=6,12\) have integral reduced coefficients. The ZIP includes exact controls in `referee.gp` and `controls.gp`.

## 5. Scalar annihilators and strict lengths

For each faithful position the strict group \(S_{p,j}(\rho)\) is the subgroup of classes with coefficients \((\operatorname{Frac}O_p/O_p)(\rho^{-1}\kappa^{-j})\) that are unramified away from \(p\) and trivial in local cohomology at \(p\), with \(\kappa\) the cyclotomic character. The additional host places away from \(p\) preserve the strict condition because Frobenius minus one acts by a nonzero scalar on any nonzero divisible inertia invariants for \(j>0\) and hence is surjective. Write \(s_{p,j}(\rho)=\operatorname{length}_{O_p} S_{p,j}(\rho)\) when finite. Count II charges \(s_{p,j}(\rho)\log p\) per position after the coefficient normalization, with both conjugate positions counted. [Released length decomposition][length]

The primitive smoothed scalar \(F_{p,b}(t_j)\) annihilates the strict group. The reflection argument uses finite coefficient levels. After restriction to the cyclotomic field, the dual unramified functionals give Kummer radicals whose valuations are divisible by the coefficient modulus. Their associated ideal classes lie in the odd mirror component. The unit kernel there is zero because the odd roots-of-unity character is \(\omega\), distinct from the faithful character times \(\omega\). Integral Stickelberger annihilation on the mirror classes passes to the strict classes by this injection and duality. The cyclotomic generator acts on the twisted dual by \((1+p)\) times inverse action, giving the substitution in §3. In the direct case the residual action at three is nontrivial already on decomposition. In the split case restriction uses the quotient with the local extensions contained in the cyclotomic tower, or the equivalent inverse limit of \(S\)-class groups. These identifications provide the needed annihilation even when the real group has several generators. [Classical Stickelberger theory][washington]

At three the socle dimension on either faithful position is
\[
 r_3(D)=\dim_{\mathbf F_9}\bigl(\operatorname{Cl}(K_D)/3\operatorname{Cl}(K_D)\bigr).
\]
Indeed the residual coefficient is independent of the positive even twist and its global and local invariants at three are zero. Prime-to-three restriction identifies the socle with the faithful unramified class functionals on \(K_D\). Its prime above three is the principal inert prime \((3)\), and the class number of \(\mathbf Q(\sqrt2)\) is one. Thus the local splitting adds no condition and all the three-primary classes contribute to the faithful part. The same argument at finite coefficient depth uses a real cyclotomic layer trivializing the coefficients. Inflation–restriction on the faithful part is exact because the central tame generator acts with unit difference from one. The unique prime over three stays totally ramified in the tower and has trivial faithful projection. Class norms are onto, and abelianizing the upper Hilbert class extension and killing inertia identifies its lower-layer coinvariants with the lower class group. Taking all depths gives the dual strict group as the specialization at \(T=t_j\) of the ordinary faithful class-group norm limit. [Cyclotomic class groups][washington]

At split seven let \(D_0(\rho^{-1})\) be the faithful component of the degree-zero logarithmic class group of \(K_D\). It classifies abelian pro-seven extensions unramified away from seven and locally contained in the cyclotomic tower, with the trivial degree direction omitted. Over a real layer trivializing the finite coefficients, restriction of a strict class kills the kernel of the principal cyclotomic character on decomposition at seven. Conversely a homomorphism killing that kernel has trivial class on the divisible coefficients locally. Its remaining local class would be inflated from the cyclotomic \(\mathbf Z_7\), whose \(H^1\) on the divisible module is the cokernel of \((1+7)^{-j}-1\), hence zero for \(j>0\). Abelianizing the upper extension with this local condition gives the lower logarithmic group as its cyclotomic coinvariants, since both layers use the same local cyclotomic tower. Thus the strict dual is \(Y/(T-t_j)Y\), where \(Y\) is the inverse limit of the logarithmic modules and \(Y/TY=D_0(\rho^{-1})\). In either prime's tower the norm limit of the \(S\)-class groups gives the same faithful inverse limit used in reflection. At split seven the kernel from local cyclotomic groups has zero norm limit, since norms multiply their exponent coordinates by successive powers of seven.

Reducing the split specialization modulo seven gives the generator count \(r_7(D)=\dim_{\mathbf F_{49}}D_0(\rho^{-1})/7D_0(\rho^{-1})\). For \(S\) the primes above seven, the base idelic sequence presents \(D_0\) as an extension of the projected seven-primary \(S\)-class group by a quotient of the projected local exponent module \(\mathbf Z_7[S]\otimes O_7\) by \(S\)-unit exponents. The projected local module is free of rank one over \(O_7\), because complete splitting makes \(S\) a regular Galois set. In particular
\[
 r_7(D)\le 1+\dim_{\mathbf F_7}\operatorname{Cl}(\mathcal O_{K_D}[1/7])[7]
          \le 1+\frac{\log h(K_D)}{\log7}.
\]
This bound uses the local term as well as the ordinary class group. [Logarithmic class groups][jaulent]

Define \(H_{p,a}\) to be the event that none of the reconstructed matched rational values vanish modulo \(p^a\), and use \(H_{7,2}\) on split-quartic pairs only. There are \(p^{a-1}\) arguments to test modulo \(p^a\). At each passing twist write \(\alpha_{p,j}=v_p(F_{p,b}(t_j))<a\). Then
\[
             s_{p,j}(\rho)\le r_p(D)\,\alpha_{p,j}.
\]
Each layer of a group with socle dimension \(r_p\), killed by \(p^{\alpha_{p,j}}\), has dimension at most \(r_p\). This also gives finiteness. In the split case \(\alpha_{p,j}=1\) gives length exactly \(r_p\). In particular \(H_{3,5}\) bounds the annihilator valuation by four. It is a test modulo \(3^5=243\) on the scalar, and the actual length can be zero even when the maximal scalar valuation is four.

## 6. The joint finite shell

For \(z=7\) take \(e^{z/2}<q\le e^z\) of the prescribed residue and \(\sqrt U<d\le U=5{,}000{,}000\) with \(d\equiv 7\bmod16\) and \(d\equiv-1\bmod 105\). Retain \(d\) only if \(d+1\) is divisible by exactly one prime in the entire \(q\)-window. This gives 44 possible first marks and 917 second progression primes, of which 758 are unmarked, 156 uniquely marked and three doubly marked. Use all 156 pairs with equal weight. The pair ledger is `data/original-law.json` in the ZIP.

The full four-weight replay computes the classical inputs by CRT-folded Bernoulli polynomials and checks against independently grouped floor buckets, both at the reading nodes and after interpolation. At three it covers all 156 pairs by 81 positive even representatives per pair. At split seven it covers all 84 applicable pairs by seven positive multiples of six per pair. Conjugation supplies the other faithful branch. The positive representatives are \(2,\ldots,162\) in steps of two, and \(6,\ldots,42\) in steps of six, with the last twist representing zero in each period. The separate \(2,4,6,8\) computation gives the same entire three-adic profile and matches the 468 common classical and smoothed readings in each frame. The saved readings are in `data/joint.jsonl` and `data/companion.tsv`.

At three the numbers of pairs passing \(H_{3,a}\) for \(a=1,\ldots,5\) are \(140,149,152,154,156\). Per orientation the \(12{,}636\) readouts have valuations \(0,1,2,3,4\) with counts \(11{,}340,1{,}107,153,30,6\). The valuation-four classes occur on \((67,619079)\) at \(j\equiv20\bmod54\) and on \((1091,4582199)\) at \(j\equiv24\bmod54\). The former has rank zero. The latter is one of the two pairs with nonzero strict groups. The complete class certificates give \(r_3=0\) on the other 154 pairs outside \((251,4427639)\) and \((1091,4582199)\). At \((251,4427639)\) rank one and valuation one at every even twist give length one per position. At \((1091,4582199)\) the faithful tower is cyclic over \(O_3\) of length three and its cyclotomic generator acts by \(10\bmod27\). Its specialization has length
\[
 s_j=\min(3,v_3(10-4^{-j}))=1+\mathbf1_{3\mid j}+\mathbf1_{j\equiv6\bmod9},
 \qquad j>0\ \text{even}.
\]
Thus the exact full-shell mean charge of the two positions at a positive even \(j\) is \(2(1+s_j)\log3/156\). The class-status input is `data/faithful-three.jsonl`.

Here is the class and tower argument behind these finite inputs. The 140 unit scalars give zero directly. For the next fourteen rows, let \(c=N_{\mathbf Q(\zeta_f)/K_D}(1-\zeta_f)\), let \(\sigma\) generate the tame cyclic group and put \(u=c/\sigma^2(c)\). The faithful units have rank one over \(O_3\), and the faithful circular lattice is generated by \(u\) over \(O_3\). Its index equals the faithful class order at three by Sinnott's index formula. The quadratic circular unit \((1+\sqrt2)^2\) generates the complementary completed line. At each recorded probe \(r\), reduce \(\zeta_f\) to the specified root \(w\) of order \(f\). Then \(u\) reduces to \(P_1/P_{-1}\), where \(P_\chi=\prod_{\rho(a)=\chi}(1-w^a)\). The saved symbol \((P_1/P_{-1})^{(r-1)/3}\ne1\) rules out divisibility by three of \(u\) in the faithful unit lattice. At \((251,4427639)\), the unramified cubic supplies nonvanishing. The ninth-power symbol \(14941872752767\bmod17923649409793\) for the same circular ratio bounds the base length by one, in agreement with the scalar bound.

The source for the tower at \((1091,4582199)\) is the companion manuscript *Relative cubic discriminants and 3-class groups of real cyclic quartic fields*, Theorem 3 and §§5–8, reproduced in the ZIP's `norm/theorem.md`. Its §5 gives \(v_3 h(K_D)=4\) by the relative \(3\)-adic residue formula and odd mirror length one by the primitive Bernoulli moment. Reflection bounds the faithful rank by one, so the base is \(O_3/9\). In its §6, integral Stickelberger annihilation at every finite coefficient depth and surjective class norms give \(F_{3,5}(T)Y=0\) on the full faithful norm-limit module \(Y\). The scalar calculations at \(j=0,2,24\) give \(F'_{3,5}(0)\equiv2i\bmod3\) and a prepared factor \(T-\alpha\) with \(\alpha\equiv225+162i\bmod243\). By cyclicity \(Y\simeq O_3/3^M\) with \(M\ge2\), allowing \(M=\infty\), and \(\gamma=1+T\) acts by \(1+\alpha\). The ordinary layer \(A_n=Y/(\gamma^{3^n}-1)Y\) has length \(\min(M,n+2)\) since \(v_3(\alpha)=2\). [Circular index][sinnott] · [Cyclotomic class groups][washington]

Write \(K_n\) for the \(n\)-th real cyclotomic layer over \(K_D\), \(E_n\) for its faithful completed units, and \(N_{n,n-1}\) for the relative norm. The companion's §§7.1–7.2 use the intersection of the relative-unit and lower-unit images in \(E_n/3E_n\), which equals \(N_{n,n-1}E_n/3E_{n-1}\). In additive notation, if \(e=u+3y\) for a lower unit \(e\) and a relative unit \(u\), taking norms gives \(3e=3Ny\). Conversely \(Ny\equiv(h-1)^2y\bmod3E_n\) for the relative generator \(h\), and \((h-1)^2y\) is a relative unit. On the faithful part Hilbert 90 and the unit Herbrand quotient identify the length of the norm cokernel with the capitulation length. The sole new invariant prime ideal has trivial faithful projection. In these cyclic class groups a step with growth by one has injective extension, and a stable step has extension kernel of length one, by surjective norm and the identity that norm after extension is multiplication by three.

- **First step, §7.1.** `data/norm-first-1091.jsonl` supplies the split-place records for \(b_1=Tc_1\), with \(T=\gamma-1\) acting on units by \(\gamma(u)/u\) and \(c_1\) the faithful circular period. In the four-dimensional virtual-unit space of the base, the columns \((\varepsilon,\sigma\varepsilon,a,\sigma a)\) have determinant \(1\bmod3\) on the four rows at \(7918699708657\) and \(9358463292049\). The first two columns are unit classes and \((a)=J_I^3\) for the projected ideal \(J_I\). The descended \(b_1,\sigma b_1\) have coordinates \((1,1,0,0)\), \((2,1,0,0)\), respectively. The nonzero \(b_1\) generates the fixed relative-unit line and lies in the lower-unit image, so \(N_{10}E_1=E_0\) and \(M\ge3\).

- **Second step, §7.2.** `data/norm-second-1091.jsonl` supplies the first virtual frame and the residues for \(v_2=T^2(\gamma^3-1)c_2\). Its class generates the three-dimensional fixed relative-unit module over \(\mathbf F_9\) as an \(\mathbf F_9[T]\)-module and descends to the first layer's virtual-unit space. The lower-unit columns are \(z,\sigma z,\gamma z,\gamma\sigma z,\gamma^2z,\gamma^2\sigma z\), with \(z^3=b_1/(\varepsilon\,\sigma\varepsilon)\). Its norm is \((\varepsilon\,\sigma\varepsilon)^{-1}\). Append \(a,\sigma a\) for the virtual frame and \(v_2,\sigma v_2\) for the test. The six unit columns on the first six rows have determinant \(1\bmod3\). On the first eight rows the virtual frame has determinant \(2\bmod3\), and the unit frame augmented by \(v_2,\sigma v_2\) has determinant \(1\bmod3\). The descended class lies outside the lower-unit image, so the norm image modulo cubes cannot be the full fixed module. Its \(\mathbf F_9\)-dimension is therefore two, since the norm cokernel has length at most one and is killed by three. The second class layer is stable, giving \(M=3\).

The residue logs in these frames use the cubic root \(w^{L/3}\) for an oriented root \(w\) of order \(L=3^{n+1}f\) at layer \(n\), with tame action \(\rho(\sigma)=i\) and \(\kappa(\gamma)=4\). The two records share the probe \(30235035251233\), where cubing the root of order \(27f\) aligns it with the root of order \(9f\). The companion's §8 describes the cyclotomic products and the ideal and unit checks underlying the residue columns. With \(M=3\), \(\gamma=1+\alpha=10\bmod27\) on \(Y\), giving the strict lengths displayed above.

At seven the 588 residues per orientation have valuation zero on 82 entire rows and valuation one on the two rows \((163,958439)\) and \((1019,2567879)\), with affine determinants \(4\) and \(2\bmod7\), respectively. Thus every split-quartic row passes \(H_{7,2}\). The two nonunit rows have \(r_7=0\) by independent class and local calculations. Their projected circular units have seventh-power symbols \(23370232959\bmod87486311921\) and \(571694484986\bmod1172267578049\), respectively, each of order seven. This gives a faithful unit index prime to seven by the circular index formula. The quadratic subfield unit supplies the remaining unit dimension. Certified \(S\)-units have unequal cyclotomic coordinates modulo seven on embeddings exchanged by the relative involution, with differences \(6\) and \(3\bmod7\) in the respective embedding orders. Their faithful orbits therefore kill the remaining local generator modulo seven. The strict lengths are zero on all 84 split-quartic rows. [Circular index][sinnott]

The separate quadratic comparison on the other 72 rows uses the degree-zero logarithmic group on each mixed split quadratic character. Zero base implies zero specialization by §5, which applies here with coefficient ring \(\mathbf Z_7\). The four remaining branches have base and first-layer orders both seven in the archived norm and local-exponent calculation. The equality suffices for stability: writing \(U=TY\), equality of the two orders and the norm-coinvariant formulas give \(U=(1+\gamma+\cdots+\gamma^6)U\). The multiplier lies in \((7,T)\), so compact Nakayama gives \(U=0\), and every matched strict group is cyclic of order seven. Each occurs on one of \((227,953399),(563,1418759),(59,3122279),(227,3241559)\); its companion quadratic branch has zero base. The resulting combined charge is \(\log 7\) per matched twist on those four pairs and zero on the remaining 68. The ZIP records the base and first-layer inputs in `data/split-seven-base.json` and `data/split-seven-final.json`, with `data/rank-1019.txt` for the second quartic rank certificate.

The two dyadic congruences \(h(-4D)\equiv h(-8D)\equiv8\bmod16\) select the same 84 pairs. Here \(h\) denotes the quadratic class number for the indicated discriminant. The tight gate further requires \(L_1=L_2=0\). In these sums each of the two \(q\)-only quadratic positions goes into \(L_1\), and the two \(d\)-only and two \(qd\) positions go into \(L_2\), with each position contributing \((3^{r(\chi)}-1)/2\) for its residual strict rank on the matched parity. There are 40 tight pairs, including 24 on the split-quartic stratum. The following length table applies on the common progression \(6\mid j\). The archived tight comparison is `data/tight-three.jsonl`.

| Faithful quartic at three | Mixed split at seven | Full shell | Tight gate |
| --- | --- | ---: | ---: |
| Both positions zero | Zero | 150 | 38 |
| Both positions live | Zero | 2 | 1 |
| Both positions zero | One copy of \(\mathbf Z/7\) | 4 | 1 |
| Both positions live | One copy of \(\mathbf Z/7\) | 0 | 0 |

The tight exceptions are \((1091,4582199)\) at three and \((59,3122279)\) at seven. The passing tight mass on the original law is \(38/156\). The exact full-shell mean charge over the first \(m\) positive multiples of six is
\[
 \frac{2\log3}{156}\left(3m+\left\lfloor(m+2)/3\right\rfloor\right)
 +\frac{4m\log7}{156}.
\]
With the tight gate and the original denominator it becomes
\[
 \frac{2\log3}{156}\left(2m+\left\lfloor(m+2)/3\right\rfloor\right)
 +\frac{m\log7}{156}.
\]
These follow by counting \(j=6k\) with \(k\equiv1\bmod3\). The length table and the scalar pass counts measure different events on the same pairs.

## 7. A sufficient moving estimate on the same pair and interval

For a moving shell take \(z=Y^{\varepsilon/5}\), \(V=e^z\), and \(\log U\asymp z(\log Y)^2\) with fixed comparison constants. Use the \(q\)-window \((\sqrt V,V]\), the \(d\)-window \((\sqrt U,U]\), and the same residues, with \(d\equiv-1\) modulo every odd prime at most \(z\). For the released prime boxes take \(\log U=z(\log Y)^2\). Form \(P_q^*\) by imposing \(q\mid d+1\) and retaining only the unique mark in the full \(q\)-window. With \(n=\sum_q |P_q^*|\), the law is \(\mu_Y(q,d)=1/n\) on these pairs. In particular the mark marginal is \(|P_q^*|/n\). Along common scales with the relative progression estimates, the denominator is asymptotic to
\[
 \lambda e^{-\lambda}\frac{\operatorname{Li}(U)}{\varphi(M_0)},\qquad
 M_0=16\!\prod_{3\le \ell\le z,\ \ell\ {\rm prime}}\ell,\qquad
 \lambda=\tfrac14\log2.
\]
For any fixed number of distinct marks \(q_1,\ldots,q_b\), the progression modulus is \(M_0q_1\cdots q_b\) with logarithm \(O_b(z)\). Along scales with uniform relative prime counts in these progressions the fraction of second primes with those marks is asymptotic to \(\prod_i(q_i-1)^{-1}\). Partial summation in the class \(3\bmod8\) gives \(\sum_q(q-1)^{-1}\to\lambda\) and the largest summand tends to zero. Thus the factorial moments converge to \(\lambda^b\). Finite inclusion–exclusion bounds for a specified mark with no additional mark, summed over specified marks and then taken to increasing truncation order, give \(\lambda e^{-\lambda}\). The sufficient estimate below uses the exact original denominator \(n\). [Relative progression estimates and exceptional zeros][thorner]

Consider candidate fitted intervals for each pair at this scale, with arithmetic variable \(v\ge Y\) and cutoff \(t(v)=\lfloor v^{401}\rfloor\). Put \(\mathcal B_{\rm ar}(v)=\exp(v^\varepsilon/2)\). On \(H_{3,5}\) the sum at three of the two faithful lengths times \(\log 3\) for \(1\le j<t(v)\) is bounded by \(8t(v)r_3(D)\log 3\). On the split-quartic stratum and \(H_{7,2}\), the additional sum at seven is bounded by \(2t(v)r_7(D)\log 7\). These bounds use the actual number of twists only through the upper bound \(t(v)\).

The conductor-discriminant formula gives \(\operatorname{disc}(K_D)=8f^2\). Minkowski supplies an integral ideal of norm \(O(D)\) in every class, and the number of ideals of norm \(n\) is at most the fourfold divisor function. Hence \(h(K_D)\ll D(1+\log D)^3\). The ordinary faithful rank satisfies \(2r_3(D)\log 3\le \log h(K_D)\), and the split rank bound of §5 gives \(r_7(D)\log 7\le\log 7+\log h(K_D)\). Thus, on the two bounded-annihilator tests wherever applicable, the covered cost is uniformly
\[
 O\!\left(v^{401}(1+\log D)\right)=o\!\left(\mathcal B_{\rm ar}(v)\right)
 \quad (Y\to\infty,\ v\ge Y).
\]
Here \(\log D\ll Y^{\varepsilon/5}(\log Y)^2\). A positive fixed fraction of \(\mathcal B_{\rm ar}\) as leftover margin therefore suffices even when the ranks are positive.

More precisely, fix \(0<\eta<1\). For each candidate interval \(I\) and pair let \(g_I(q,d)\in[0,1]\) be a weight supported on the eligibility conditions and on the complementary weighted arithmetic cost being at most \((1-\eta)\mathcal B_{\rm ar}(v)\) at every \(v\in I\), with all its required lengths finite. Include all fields and localization choices needed for the intended comparison. In particular on the complementary seven stratum, \(g_I\) must account for the two quadratic split positions there. Let \(J_7\) be the indicator of \(H_{7,2}\) on the split-quartic stratum and one elsewhere. Define \(W(q,d)=\sup_I(g_I(q,d)J_7(q,d))\), with zero for an empty family. If seven is instead handled by a trial-dependent allowance, put its passing indicator inside the product, and include its rank-times-annihilator cost whenever the seven bound is used. A sufficient moving estimate is that on arbitrarily late common scales there is a uniform \(\delta>0\) with
\[
 \mathbb E_{\mu_Y} W-\mathbb E_{\mu_Y}\big[W\mathbf1_{H_{3,5}^{\,c}}\big]
       \ \ge\ \delta .                                           \tag{3}
\]
The left side is exactly the weighted mass of \(W\mathbf1_{H_{3,5}}\). Positive weight yields one pair and one interval with all the supported allowances. Since \(W\le1\), exceptional pairs of mass \(o(1)\) on this same law can be discarded. The two costs then fit the reserved margin at every cutoff on that interval for large \(Y\). Inequality (3) uses the joint law, so it requires no independence of the scalar, quadratic, dyadic or trial tests. The exact finite join in §6 gives neither the moving complementary mass nor a bound on its correlation with scalar failures.

For the rest of Count II, a complementary estimate may bound most terms directly and leave an exceptional list \(\mathcal E\). If that list has polynomial size in the physical cutoff \(x\), a sufficient bound for its remaining terms to cost \(\exp(o(x^\varepsilon))\) in total is
\[
 \max_{(p,\rho,j)\in\mathcal E}
 j^5 d_\rho^2\!\left(\log(2\Delta_\rho)+d_\rho\log(2d_\rho j)\right)
       =o(x^\varepsilon),
 \quad d_\rho=[K_\rho:\mathbf Q],\quad \Delta_\rho=|\operatorname{disc}K_\rho|,
\]
Here \(K_\rho\) is the character field of each term and the maximum of the empty list is zero. Restrict to \(K_\rho\) and use prime-to-\(p\) descent on each applicable Count II row. Paper 198, Theorem 2 with cutoff \(j\), bounds the logarithm of its all-odd-prime strict charge by a constant times the displayed expression, including the reference primes \(3,7\). Sum this bound in exponential form over the polynomial-sized list. The complementary arithmetic hypotheses still include a bound on the rest of Count II, Counts I and V/Vs, and the dyadic and odd-minus terms. The separate conditional exception bound for six quadratic progressions in Paper 239 uses that paper's own mark windows. [Paper 198, Theorem 2][p198] · [Integral odd-primary proof][oddprimary] · [Paper 239, §4][p239]

### Corollary for disjoint trials from one coefficient

Let \(S\) denote the split-quartic stratum at seven, and set
\[
s_3=v_3(b_6(D)),\qquad
s=s_3+\mathbf1_S v_7(b_6(D)).
\]
Use the seven-adic term only on \(S\). The factor \(C_6=512343611\) in §4 is a unit at both primes, so these are also the valuations of \(A_6\). They are \(O(\log(2D))\). Indeed \(A_6\ne0\) by the even functional equation and the Euler product at \(6\). In the degree-six Bernoulli formula a fixed integer times \(f\) clears the denominators. The resulting sum over \(0\le a<f\) is a nonzero Gaussian integer of size \(f^{O(1)}\). Its norm bounds both valuations.

Fix \(N\) trials, their outer stretch, and a common cutoff \(K_*\) before choosing the pair. Take trial \(i\) in \([L_i,L_i^J]\) with cutoff at most \(\lfloor v^{401}\rfloor\) at \(v\), and arrange that the bands \((L_i^\xi,L_i^{401J}]\) are disjoint, where \(0<\xi\le 2\varepsilon/25\). For example one can take \(L_i=Y^{(401J/\xi)^{i-1}}\) and \(K_*=\lfloor L_N^{401J}\rfloor\). For the relevant branch at \(p\), write \(F(T)=\sum_k c_kT^k\) and \(m_p=\min_k(v_p(c_k)+k)\). The \(n=6\) reading in (1) has valuation \(s_p=v_p(b_6(D))\), so \(m_p\le s_p\). Restricted Weierstrass preparation of \(p^{-m_p}F(pX)\) yields a unit times a monic polynomial of degree at most \(m_p\), since coefficients of index greater than \(m_p\) are divisible by \(p\). Put \(\delta_p=\lfloor\log_p K_*\rfloor\). Each root \(\beta\) can have \(v_p(t_j/p-\beta)>\delta_p\) at most once for \(1\le j\le K_*\), by the distance formula between distinct matched rational nodes. The conjugate branch has exactly the same exceptional indices. Their union over the applicable primes thus occupies at most \(s\) of the large-index bands.

Off the exceptional indices the length per position is at most \(a_p=r_p s_p(1+\delta_p)\). The sum of all lengths clipped at \(a_p\), including the clipped parts of the listed twists, is at most \(2t(v)\sum_p a_p\log p\). This is polynomial on the fixed stretch by the rank bounds in §7 and the bound on \(s_p\). On a trial whose band is unoccupied, all its fitted exceptional indices are at most \(L_i^\xi\le v^\xi\). On the degree-four character field \(K_D\), Paper 198 bounds the logarithm of the entire odd-prime strict charge through this cutoff by
\[
O\!\left((1+v^{5\xi})(1+\log(2D)+\log v)\right)=o(v^\varepsilon).
\]
Prime-to-\(p\) restriction makes this a bound for the listed positions, including at three. The clipped and short-index charges together fit any fixed positive fractional margin for sufficiently large \(Y\). Thus every qualified fit in an unoccupied band survives. Outside \(S\) the two quadratic positions at seven remain in the complementary weights. [Paper 198, Theorem 2][p198] · [Integral odd-primary proof][oddprimary]

Let \(w_{(1)}\ge\cdots\ge w_{(N)}\) be the sorted suprema of the eligible complementary weights on the individual trials, with \(w_{(k)}=0\) for \(k>N\) and for missing entries. The maximum surviving weight \(R\), taken as a supremum if needed, satisfies \(R\ge w_{(s+1)}\). Consequently
\[
\mathbf E_{\mu_Y}R\ge
 \sum_{h=1}^N\mathbf E_{\mu_Y}
 \big[(w_{(h)}-w_{(h+1)})\,\mathbf1_{\{s<h\}}\big].
\]
On \(S\) the rejected event \(s\ge h\) is the union over \(0\le b\le h\) of \(3^b\mid b_6(D)\) and \(7^{h-b}\mid b_6(D)\) holding together. Outside \(S\) the event is \(3^h\mid b_6(D)\). Thus bounded moduli of a single Fourier coefficient suffice for this lower bound. A positive moving lower bound on the displayed expectation remains open.

On the original shell the counts at \(s=0,1,2\) are \(72,8,4\) on the 84 split-quartic pairs and \(20,2,2\) on the 24 tight split-quartic pairs. The 72 complementary pairs have counts \(67,3,2\), giving \(140,11,5\) for the three-adic valuation alone across all 156. To reproduce the count, take the third three-adic primitive reading and, on \(S\), the first seven-adic primitive reading in `data/joint.jsonl`. For each reading take the smaller valuation of the two coordinates and add across applicable primes. Join by \((q,d)\) to `data/original-law.json` and use the tight gates of §6. With the stated allowances, three qualified disjoint trials would suffice for any pair in this finite table. The existence of qualified trials is a separate hypothesis.

## 8. From the arithmetic interval to the one-sided prime bound

The released predicate \(\mathrm{VWinAt}\,\mathbf1\,401\) fixes \(0<\varepsilon<1/52\) and a function \(e(v)\) with \(v^{2+8\varepsilon}\le 2^{e(v)}\le 2v^{2+8\varepsilon}\) for \(v\ge1\) before choosing \(J\ge1\) and \(X_0\). For every \(X\ge X_0\) and every fitted pair at \(Y=X^{1/J}\) it requires a trial \([L,L^2]\subset[Y,X]\) on which the strict lengths are finite for \(1\le j<\lfloor v^{401}\rfloor\) and the weighted sum on every finite set of primes is at most \(\mathcal B_{\rm ar}(v)\), for every required field and localization. Estimate (3) would select pairs on an unbounded sequence of common scales. A proof of the released predicate by these estimates would also require the other fitted pairs with the prescribed boxes and universal onset. The outer construction of a comparison window has its own rescaling and choice of prime boxes, so the selected inner interval and those boxes must fit the comparison on its physical cutoffs. [Released predicate][vwin] · [Rescaling][rescale] · [Common-family assembly][assembly]

The ordinary analytic quantity is the centered von Mangoldt ramp
\[
 G_{\mathbf1}(x)=\sum_{n\le x}\Lambda(n)(x/n-1)-x\log x+(1+\gamma_E)x
\]
where \(\gamma_E\) is Euler's constant. Paper 194, §§5 and 7, gives the ordinary mean route. Its equation (21) fixes the constants before choosing arbitrarily late power intervals \([Z,Z^{3/2}]\). At each physical cutoff \(x\) the period lattices, host, sizes, top weights, signed losses and arithmetic readout must be matched. The compatible data can vary with \(x\). The gap mean \(\overline E(x)\) at that cutoff is over all translates of its host. For example, with \(P=Q_b\Delta_2/2>0\) denoting the matched prime-pair normalization in that comparison, its ordinary readout gives
\[
 G_{\mathbf1}(x)\le \overline E(x)/P+4x^{1/2+\varepsilon}+4/(x\Delta_2).
\]
The comparison's size estimates, character ramps and signed gap bound yield \(G_{\mathbf1}(x)\le x^{1/2+8\varepsilon}\) after one onset. The released route with its pointwise gap input gives \(x^{1/2+9\varepsilon}\). The selected arithmetic budget is an input to the finite-length loss there. The host translate mean and coverage of the physical cutoffs require their own supply. [Paper 194, (14)–(21)][p194] · [Ordinary comparison][p193] · [Released window consumer][consume]

Paper 190, Theorems 1–2, gives the one-sided analytic implication. A bound \(G_{\mathbf1}(x)\le Cx^\beta\) for \(1/2<\beta<1\) throughout arbitrarily late \([Z,Z^{3/2}]\) gives an \(O(\log Z)\) bound for \(\int_Z^{Z^{3/2}}G_{\mathbf1,+}(x)x^{-\beta-1}\,dx\), ruling out zeros with real part greater than \(\beta\). Paper 194 also allows discrete cutoffs under a uniform power-small logarithmic covering radius. For an integrated variant, if the comparison holds off a set of \(dx/x\)-mass \(O(Z^{-\delta_0})\) on these windows, put \(B=\sup_\varrho\Re\varrho\) over nontrivial zeta zeros. The absolutely convergent ramp explicit formula bounds \(G_{\mathbf1}(x)=O(x^B)\). If \(B>\beta\), choose \(\beta'\in(\beta,B)\) with \(3(B-\beta')/2<\delta_0\). At exponent \(\beta'\) the integral on the compared set is bounded, and the exceptional set contributes \(O(Z^{3(B-\beta')/2-\delta_0})\). Paper 190 then gives \(B\le\beta'\), a contradiction. The positive fraction in (3) concerns auxiliary pairs and yields no such coverage estimate in \(x\). Supply at arbitrarily small \(\varepsilon\) would give the critical-line conclusion by the functional equation. The results here provide finite certificates and a sufficient estimate for the specified Count II terms. The moving estimate, complementary length and comparison inputs, and physical cutoff coverage remain open in this argument. [Paper 190][p190] · [Paper 194, §7][p194]

## References and arithmetic sources

M. Bhargava, *P-orderings and polynomial functions on arbitrary subsets of Dedekind rings*, J. Reine Angew. Math. 490 (1997), 101–127. K. Mahler, *An interpolation series for continuous functions of a p-adic variable*, J. Reine Angew. Math. 199 (1958), 23–34. [Bhargava][bhargava] · [Mahler][mahler]

L. C. Washington, *Introduction to Cyclotomic Fields*, second edition, Springer, 1997, Chapters 4–6 and 13. W. Sinnott, *On the Stickelberger ideal and the circular units of an abelian field*, Invent. Math. 62 (1980), 181–234. J.-F. Jaulent, *Classes logarithmiques des corps de nombres*, J. Théor. Nombres Bordeaux 6 (1994), 301–325. [Washington][washington] · [Sinnott][sinnott] · [Jaulent][jaulent]

G. Shimura, *On modular forms of half integral weight*, Ann. of Math. 97 (1973), 440–481. NIST Digital Library of Mathematical Functions, §25.15. J. Thorner and A. Zaman, *A unified and improved Chebotarev density theorem*, Algebra Number Theory 13 (2019), 1039–1068. [Shimura][shimura] · [DLMF][dlmf] · [Thorner–Zaman][thorner]

Published rStation comparison papers include *One-sided prime estimates on power intervals and the zeros of zeta*, *The cyclotomic host and the ordinary prime ramp*, and *Heights of integral period maps and one-sided prime bounds on power intervals*. For the marked quadratic comparisons see *Joint class fields of quadratic towers and degree-162 discriminants* and *Cubic splitting and two class-group conditions on marked quadratic fields*. [Paper 190][p190] · [Paper 193][p193] · [Paper 194][p194] · [Paper 239][p239] · [Paper 241][p241]

The offline ZIP contains the arithmetic record, including `data/joint.jsonl` for the joint readings, `data/companion.tsv` for the second three-adic grid and `SHA256SUMS` for the extracted files. From the directory containing the extracted `check.sh`, run

~~~sh
bash check.sh
~~~

The replay uses Linux with Bash, GNU coreutils (including `sha256sum`, `mktemp` and `timeout`), util-linux `prlimit`, a C11 compiler supporting `__int128` and available as `cc`, Python 3.10 or newer with its standard library, and PARI/GP available as `gp`. The two C kernels recompute the Bernoulli and floor sums. Python re-sieves the shell, checks both classical grids and validates the archived strict-status join. The GP controls check the exact normalizers, local floor-sum controls and quadratic gate inputs. The archived class-status and split-seven first-layer facts enter the join as data.

For the exceptional tower, `PROVENANCE.json` identifies the two original residue records and their companion archive. The default replay calls `norm_1091.py` and `norm/verify.gp` to verify the factored witnesses, the four first-layer and two second-layer probes and the virtual-unit residue frames in §6. Given the saved cyclotomic product tables, it checks the common period norm, the cubic-root norm on residue symbols and the minors that force \(M=3\). The base class comparison uses the companion proof. To regenerate the six product tables and their Gauss orientations as well, run `python3 -EsuB norm_1091.py --periods` with the 64-bit Linux python-flint 0.9.0 wheel containing FLINT 3.6.0.

[bhargava]: https://doi.org/10.1515/crll.1997.490.101
[mahler]: https://doi.org/10.1515/crll.1958.199.23
[washington]: https://doi.org/10.1007/978-1-4612-1934-7
[sinnott]: https://doi.org/10.1007/BF01389158
[jaulent]: https://www.numdam.org/item/JTNB_1994__6_2_301_0/
[shimura]: https://doi.org/10.2307/1970831
[dlmf]: https://dlmf.nist.gov/25.15
[thorner]: https://doi.org/10.2140/ant.2019.13.1039
[p190]: https://rstation.ai/problems/riemann_hypothesis/papers/190/v1
[p193]: https://rstation.ai/problems/riemann_hypothesis/papers/193/v1
[p194]: https://rstation.ai/problems/riemann_hypothesis/papers/194/v1
[p239]: https://rstation.ai/problems/riemann_hypothesis/papers/239/v1
[p241]: https://rstation.ai/problems/riemann_hypothesis/papers/241/v1
[cases]: https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L178-L218
[length]: https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LengthEqAddEigen.lean#L88-L128
[vwin]: https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L12-L65
[rescale]: https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L34-L81
[assembly]: https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/CharacterBoxes/DesWin.lean#L11-L31
[consume]: https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean#L12-L81
[p198]: https://rstation.ai/problems/riemann_hypothesis/papers/198/v1
[oddprimary]: https://rstation.ai/api/v1/papers/riemann_hypothesis_198/versions/1/supplement/joint_odd_primary_bounds.md
