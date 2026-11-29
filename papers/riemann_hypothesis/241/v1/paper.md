# Cubic splitting and two class-group conditions on marked quadratic fields

Let $K$ be real quadratic of fundamental discriminant $D$, and let $E=\mathbf Q(\sqrt{-3D})$. We construct a test at one rational prime for the conjunction of an order-$81$ class in the strict mirror kernel $T_E$ and $81\mid60\zeta_K(-1)$. Its observations are inert primes in totally real cubic fields of discriminant at most $81D$. The cubic fields carry a lifting condition in a real ray class group. We prove the exact detection probability, recover its reciprocal from the fields observed on a hit, and bound the variance over the proposed prime on the original two marked-prime windows. This gives an equivalent low-score criterion for the required gap in the moving-field mean. The gap remains open.

## 1. The marked mean

The six quadratic positions in the prime selection associated with the released proof have discriminants
$$
  (D_i)=(3q,24q,3r,24r,qr,8qr),\qquad (a_i)=(3,3,36,36,36,36).
$$
Here $q\equiv3\bmod8$ lies in $(V/2,V]$. Let $P_0$ be the primes $r\in(\sqrt U,U]$ with $r\equiv7\bmod16$ and $r\equiv-1$ at every odd prime up to $\log V$. Let $P_q$ consist of the $r\in P_0$ with $q\mid r+1$, set $N_q=|P_q|$, and let $u_q$ be the proportion of $P_q$ for which $q$ is the unique eligible mark. Choose $r$ uniformly among primes with exactly one mark. This gives $q$ mass $N_qu_q/\sum_{q'}N_{q'}u_{q'}$ and, conditional on $q$, makes $r$ uniform on its retained fibre. For fixed $0<\varepsilon<1/52$ the common scales of [1, 2] have $\log V=Y^{\varepsilon/5}$ and $\log U=(\log V)(\log Y)^2$. Uniformly in $q$, one has $N_q/|P_0|=(1+o(1))/(q-1)$, $u_q=1-O(1/\log V)$, and $N_qu_q=U^{1-o(1)}$. All expectations use the exact law above. [Unique-mark estimates](supplement/proofs/two_mark/shifted_prime_review.md#marking-and-the-prime-denominator)

For an ordinary $3$-primary ideal class $c$ of $E$, take an ideal $\mathfrak a$ prime to $3$ in its class and write $\mathfrak a^{3^u}=(\alpha)$. The strict kernel consists of the $c$ for which $3^{-u}\log_v\alpha$ belongs to the unit log lattice $\log_v\mathcal O_{E_v}^{\times}$ at every $v\mid3$. This condition is independent of the choices. Global units have order prime to three and changing an ideal representative changes the normalized logarithm by a unit logarithm. Define
$$
  A(D)=60\zeta_K(-1),\qquad
  J(D)=\mathbf1_{\{\exp T_E\ge81,\ 81\mid A(D)\}},\qquad
  M_*=\mathbf E_{q,r}\sum_{i=1}^6 a_iJ(D_i).
$$
The strict tower calculation in [2] gives both conditions whenever a cyclic row has four exceptional matched twists at one cutoff. At cutoff $J_0$, an exceptional twist here has strict length exceeding $3(1+\lfloor\log_3 J_0\rfloor)$. The two residual line budgets give a surviving share at least $(2-M_*)/54-o(1)$. Let $L_1,L_2$ count the character lines of the strict bases $B_0/3B_0$ in the two stages, summed over their respective positions. Their upper means are $4/3+o(1)$ and $8/3+o(1)$, the latter uniformly conditional on $q$. Indeed restricting the nonnegative second-stage count from $P_q$ to its retained fibre increases the upper bound by at most the factor $1/u_q$. For stage $j$ let $F_j$ indicate passage of its budget ($L_1\le1$ or $L_2\le2$, respectively) with at least one row satisfying $J(D)=1$, and let $P_j$ indicate passage with $F_j=0$. The strict mod-three characters defining $W$ descend to $B_0/3B_0$ by the local condition in §2, so each flagged row uses a line. Hence $2(1-P_1)\le L_1+F_1$ and $3(1-P_2)\le L_2+2F_2$. Multiply the second inequality by $P_1$, which depends only on $q$, and apply the conditional mean. The resulting penalty $3\mathbf EF_1+36\mathbf E(P_1F_2)$ is at most $M_*$. Thus a fixed gap below two on arbitrarily late common scales would settle this part of the selection. The later height and prime-sum inputs to the proposed RH proof lie beyond this implication. [1, 2] [Uniform second-stage estimate](supplement/proofs/two_mark/quadratic_three_prime_window_rank.md#common-denominators-and-simultaneous-selection) · [Transfer to the unique-mark law](supplement/proofs/two_mark/shifted_prime_review.md#uniform-conditional-second-stage-budget)

## 2. Two specializations of a real ray group

Write $k=K\mathbf Q(\zeta_{81})^+$, $\sigma$ for the cyclotomic automorphism of exponent $4$ fixing $K$, and $\tau$ for quadratic conjugation fixing the real cyclotomic base. For any field $L$ here let $X_L$ be its maximal abelian pro-$3$ Galois group unramified outside $3$. A superscript minus means the $-1$ eigenspace of $\tau$. On ideals use the arithmetic actions. Set
$$
 R=(\operatorname{Cl}_{243\mathcal O_k}(k)/81)^-,\qquad
 C=R/\big(I+(\sigma-4)R\big),\qquad Q=R/(\sigma-16)R.
$$
At nonsplit $3$ in $K$, $I$ is the minus projection of local units under reciprocity. At split $3$, it is the minus projection of the two kernels of reciprocity to the local cyclotomic $\mathbf Z_3$-extensions, including their valuation condition. Logarithm and exponential identify $1+3\mathcal O_{k_v}$ with $3\mathcal O_{k_v}$. Raising this subgroup to the 81st power gives $1+243\mathcal O_{k_v}$, in rational powers of three even at ramified $v$. Odd characters kill the real sign groups. Hence $R=X_k^-/81X_k^-$. [3]

**Proposition 1.** The duals of $C$ and $Q$ have the elementary divisors of $T_E[81]$ and $K_2(\mathcal O_K)[81]$, respectively. The condition on $A(D)$ is equivalent to $|Q|\ge81$.

For the first assertion we use the strict quadratic control of [2, §4], reproduced with its definitions in the supplement. In that statement $B_n$ is the quadratic minus class group at the $n$-th real cyclotomic layer, ordinary at nonsplit $3$ and degree-zero logarithmic at split $3$. For $M=\varprojlim B_n$ under norm and $\gamma$ of cyclotomic value 4 the two inputs are $B_n=M/(\gamma^{3^n}-1)M$ and $(M/(\gamma-4)M)^\vee=T_E$. The first follows by abelianizing the cyclic layer and imposing the indicated local condition. At a unique prime the inertia lift is invariant after abelianization. At split primes the local cyclotomic towers above the two layers have the same union. For the second input, the coefficient at this weight is the mirror quadratic character times the cyclotomic character. Kummer descent to $E$ identifies a finite radical with an ideal whose corresponding power is principal. Divisible localization at three quotients out local torsion and imposes precisely the log-lattice condition of §1. In particular $R/I=B_3/81B_3$, and $4^{27}\equiv1\bmod81$ removes the layer relation in $C$. This derives the assertion for $C$ with both local conventions. [2]

For $Q$, put $S=\{v\mid3\}\cup S_\infty$ and use the restricted Galois group $G_{K,S}$. The odd étale comparison gives
$$
 H^2(G_{K,S},\mathbf Z_3(2))=K_2(\mathcal O_K)\{3\}.
$$
The residue field at $3$ has trivial $3$-part in $K_1$ and trivial $K_2$, so localization at $3$ preserves this group. Its plus part vanishes even when $K/\mathbf Q$ ramifies at primes outside $S$. In fact restriction and corestriction on the fields give $x=\operatorname{res}(y)$ for a plus class, with $y=\operatorname{cor}(x)/2$. At $v\mid l$ the tame symbol of $x$ is the inclusion of the tame symbol of $y$ raised to $e(v/l)$. This exponent divides two, so every rational residue of the $3$-primary class $y$ is trivial. Then $y\in K_2(\mathbf Z)\{3\}=0$. The odd comparison in degree three and Borel's rank formula give rank $r_2(K)=0$ for $H^1(G_{K,S},\mathbf Z_3(2))$. Its torsion is $H^0(K,\mathbf Q_3/\mathbf Z_3(2))$. This has order three, since a fixed element of order nine would require the real cubic subfield of $\mathbf Q(\zeta_9)$ in $K$. The order-three subgroup is already rational and plus. The coefficient sequence for multiplication by 81 now gives
$$
 H^1(G_{K,S},\mathbf Z/81(2))^-=K_2(\mathcal O_K)[81].
$$
These uses of étale cohomology, localization and the tame symbol are the classical comparisons in [4, 5].

The coefficients become trivial over $k$. In inflation–restriction for $k/K$, $\tau$ fixes both outer cohomology terms since it acts trivially on the coefficients and commutes with $\operatorname{Gal}(k/K)$. Taking minus gives precisely the characters of $R$ satisfying $f(\sigma a)=16f(a)$. This proves the dual description of $Q$ after choosing a generator of the coefficient module. Lastly odd Birch–Tate gives $v_3(A(D))=v_3|K_2(\mathcal O_K)|$, since $v_3(60)=v_3(w_2(K))=1$. If the full tame kernel has $3$-primary factors $3^{b_j}$, then $\log_3|Q|=\sum_j\min(4,b_j)$, which is at least four exactly when $\sum_j b_j\ge4$. Several shorter factors can meet this threshold. [4, 6]

The joint image of $R$ in $C\oplus Q$ is the fibre product over $C/3C$. The sum of the defining kernels is $I+(\sigma-4)R+3R$, because $16-4=12$ and $12R=3R$. Subtract representatives of two classes with the same reduction and decompose their difference in the sum of the kernels to obtain a common lift. This explains the correlation between the two residual tests.

## 3. One prime and the depths of cubic characters

Put $V_K=\operatorname{Hom}(X_K^-,\mathbf F_3)$. Define $U_t$ for $1\le t\le4$ by reducing $\operatorname{Hom}(Q,\mathbf Z/3^t)$ modulo three on the target. Define $W$ by reducing $\operatorname{Hom}(C,\mathbf Z/81)$ in the same way. Both are subspaces of $V_K$. Indeed constant-coefficient restriction identifies $V_K$ with the $\sigma$-invariant minus characters on $k$, by the same outer-term argument. In particular $U_1=V_K$ and $U_1\supseteq U_2\supseteq U_3\supseteq U_4$. Write $r_t=\dim U_t$ and $w=\dim W$. On a cyclic factor of order $3^b$, a character with nonzero reduction to $\mathbf F_3$ lifts to $\mathbf Z/3^t$ exactly when $b\ge t$. Thus
$$
        J(D)=1\quad\Longleftrightarrow\quad w>0
                           \ \text{and}\ \sum_{t=1}^4r_t\ge4. \tag{1}
$$

A projective line in $V_K$ cuts out a cyclic cubic extension of $K$. Quadratic conjugation acts by inversion, so the normal closure over $\mathbf Q$ is $S_3$ and its three cubic subfields are isomorphic. There is one rational isomorphism class per line, recoverable from its normal closure. The fields are totally real. The character conductor $\mathfrak f$ divides $9\mathcal O_K$, since $(1+3\mathcal O_{K_v})^3=1+9\mathcal O_{K_v}$. Induction of the character to $\mathbf Q$ gives the degree-two summand of the cubic permutation representation. The conductor-discriminant formula gives cubic field discriminant $D N_{K/\mathbf Q}\mathfrak f\le81D$. The membership of a cubic line in $W,U_t$ is its specified ray lifting condition. Its field discriminant bounds the search for candidate cubics. [3, 7]

For a rational prime $p\nmid3D$ split in $K$, let $n_L(p)$ be the number of cubics from lines in $L\subset V_K$ in which $p$ is inert. If $x\in V_K^*$ is evaluation at either prime over $p$, these are exactly the lines on which $x$ is nonzero. Changing orientation negates $x$. For $\dim L=l$, a nonzero restriction to $L$ has a hyperplane kernel. It follows that $n_L(p)=3^{l-1}$ for a nonzero restriction and $n_L(p)=0$ otherwise. Define $d(0)=0$ and $d(3^a)=1+a$ for $a\ge0$. The indicator $H(p,D)$ requires
$$
         n_W(p)>0,\qquad
         \sum_{t=1}^4 d\big(n_{U_t}(p)\big)\ge4.                 \tag{2}
$$
Set it to zero at all remaining primes.

**Theorem 2.** A hit in (2) implies $J(D)=1$. On a field with $J(D)=1$ let $s$ be the least index for which $\sum_{t\le s}r_t\ge4$, put $r=r_s$ and $b=\dim(W+U_s)$. The probability of a hit for uniform split Frobenius equals
$$
                 h(D)=1-3^{-w}-3^{-r}+3^{-b}\ \ge\ 4/9.        \tag{3}
$$
The probability is zero for $J(D)=0$. Equality in the lower bound occurs exactly for two distinct one-dimensional spaces $W,U_s$.

In fact the indices with nonzero observed counts form a prefix. On a hit the ranks through $s$ are read exactly from these counts. The event is the complement of $W^\perp\cup U_s^\perp$, giving (3) by inclusion–exclusion. Since $b\le w+r$, the right side is at least $(1-3^{-w})(1-3^{-r})$. For fixed $K$, choose either prime of $K$ above a split rational prime with equal probability. Chebotarev gives the uniform law on evaluations in the elementary abelian compositum. Conjugation negates the evaluation and preserves a hit. The density among all rational primes is $h(D)/2$. The size of the auxiliary prime needed on moving fields is treated in §4.

**A weight observable on a hit.** Give each hit weight $1/h(D)$ and each miss weight zero. Denote the result by $Z(p,D)$. The least prefix in (2) reaching four identifies $s$ on a hit. The counts give $w,r$. To obtain $b$, take the compositum over $K$ of the normal closures of the inert cubics from $W$ and from $U_s$, recording the fields up to their kernels. Its degree is $3^b$. Indeed the observed lines in a space $L$ span $L$ whenever $x|_L\ne0$. Choose $v$ with $x(v)=1$. For every $u\in\ker(x|_L)$ both $v$ and $v+u$ lie on observed lines. Their differences span the kernel. Duality gives the claimed compositum degree. The determination of $b$ can require identities of fields in addition to the five counts. We have $0\le Z\le9/4$ and its conditional uniform mean equals $J(D)$.

On a cyclic row with four exceptional twists, the conditional probability in (3) is exactly $2/3$. To see the additional constraint, write the strict module as $\mathbf Z_3[[T]]/\mathfrak a$ with $1+T=\gamma$. The four-node interpolation in [2, Proposition 3] yields $F(3)\equiv F(15)\equiv0\bmod81$ for **every** $F\in\mathfrak a$. At the second scalar the quotient with the local condition $I$ is consequently cyclic of order 81. It is a quotient of $Q$, and its mod-three character is the unique character line of $C$, by reduction at $T=3,15$ with the same $I$. Hence $W$ is one-dimensional and lies in $U_4$. Nonvanishing on $W$ gives nonvanishing at all four depths. This extra argument is specific to the exceptional-twist hypothesis.

## 4. A prime chosen before the two marks

Independently propose $p$ with probability proportional to $\omega(p/X)\log p$ on all rational primes, with $0\ne\omega\ge0$ smooth and compactly supported in $(1,2)$, and $X=(\log U)^A$. For fixed $p$ let $S_p=\mathbf E_{q,r}\sum_i a_i Z(p,D_i)$. In particular one uses the same rational prime at every position and retains the conditional fibre at the second mark.

**Theorem 3.** For every fixed $d>0$ there is an $A_0(d,\omega)$ such that for fixed $A\ge A_0$ on the common scales,
$$
               \mathbf E_p\,|2S_p-M_*|^2\ll_{d,A,\omega}(\log V)^{-d}. \tag{4}
$$
Consequently a fixed gap $S_p\le1-\xi$ on proposal mass $\alpha$ with $(\log V)^{-d}/\alpha\longrightarrow0$ implies $M_*\le2-2\xi+o(1)$. Conversely $M_*\le2-\eta$ implies $S_p\le1-\eta/4$ outside proposal mass $O_\eta((\log V)^{-d})$.

**Proof.** Work termwise. A single position has base $H=K_i$. A pair of positions on two independent draws with disjoint moving primes has $H=K_iK'_j$ biquadratic. Disjoint moving supports give independent squareclasses, including for the mixed positions. Put $n=[H:\mathbf Q]\in\{2,4\}$. Take the mod-three ray class vectors at the tested positions, with primes chosen above $p$ in $H$ when $p$ splits there. Their Fourier characters are products of norm pullbacks of anti-invariant cubic characters. Each pullback is injective on characters because its restriction after ideal extension is the $[H:K_i]$-th power, of degree one or two. Distinct quadratic signs separate the factors by projecting under $\operatorname{Gal}(H/\mathbf Q)$. Thus the product is trivial exactly when all its coordinates are trivial.

Induce such a product from $H$ to $\mathbf Q$. For one active quadratic sign its two conjugates are distinct. For two active signs all four conjugates are distinct, because each nonzero cubic character differs from its inverse and the signs are independent. Cyclic automorphic induction in stages gives a cuspidal representation of degree two or four from the compositum of the active fields. At a quadratic step its two sets of conjugate characters have disjoint orbits, which verifies cuspidality. Taking the induction from the full $H$ adds the twists by the inactive quadratic sign characters. With no active characters the constituents are the quadratic characters and the trivial character in the regular representation. These facts also follow by restricting the finite-image parameters and inducing in stages. There is one trivial constituent exactly for the trivial tuple. [8]

Every moving prime in an active quadratic discriminant ramifies in the associated constituent. Its inertia permutes distinct character spaces under induction. Twisting by a scalar character preserves this permutation. At a prime of an inactive support the active representation is unramified, and a twist involving that support ramifies. The field conductors and ray conductors above give an analytic conductor bound $Y_1^{C_0}$ for an absolute $C_0$, where $Y_1=U$ for a constituent using any second mark and $Y_1=V$ otherwise. Each nontrivial constituent has a moving prime of the corresponding scale dividing its conductor. The conductor bound uses only the moving primes supporting that constituent. The degree and archimedean parameters are bounded.

Apply the log-free density theorem of Thorner and Zaman [9, Theorem 1.2] over $\mathbf Q$ for degrees one, two and four. These representations have finite-order central character. At each scale set $T=(\log Y_1)^2$. With any fixed $0<\epsilon<1$, a narrow enough fixed strip $\Re s>1-\delta$, $|\Im s|\le T$, catches zeros of at most $O_\epsilon(Y_1^{\epsilon/2})$ representations below the conductor cap. Their finite conductor norms have $O(\log Y_1)$ prime divisors each. Discard the first marks in the resulting $V$-set and second marks in the $U$-set. The probability cost, uniformly under the stated mark law, is
$$
 O_\epsilon\big(V^{-1+\epsilon}\log V+U^{-1+\epsilon+o(1)}\big).
$$
Two independent draws also collide with probability $O(\log V/V+U^{-1+o(1)})$. The first and second ranges are disjoint for late scales.

For each retained tuple average the induced trace at $p$. For $p$ splitting in $H$ it sums over its $n$ orientations. At unramified nonsplit $p$ the trace from $H$ is zero. Divide by $n$ times the exact proposal denominator, which is $\asymp_\omega X$. For a nontrivial constituent the smoothed explicit formula bounds the prime sum divided by $X$ by
$$
 O_{\omega,j}\left(X^{-\delta}\log Y_1+
 T^{-j}\big(\log Y_1+\log(2+T)\big)
 +X^{-1}\log Y_1+X^{-1/2}\log^2(2X)\right).
$$
Indeed each low zero contributes $X^{\rho-1}\widehat\omega(\rho)$, the zero count in a unit interval is $O(\log(Y_1(3+|\Im\rho|)^{O(1)}))$, and the Mellin transform decays faster than any fixed inverse power. The remaining terms cover the trivial zeros, removal of ramified primes and prime powers. All unramified local eigenvalues have modulus one. For the trivial constituent the prime sum is the exact denominator up to the omitted ramified primes. Choose $j$ and then $A$ sufficiently large. The Fourier coefficient of the resulting accepted subprobability measure is $n^{-1}\mathbf1_{\chi=1}+O(\Delta)$, $\Delta=(\log V)^{-d}$, uniformly in the character.

For a subgroup indicator on the vector space the normalized Fourier coefficients have absolute sum one. On each positive row the indicator in (2) is a linear combination of four such indicators by Theorem 2. Its inverse weight is constant throughout that field's hits and at most $9/4$. Products for disjoint marked pairs have at most sixteen terms. Thus the one-position mean is $J(D_i)/2+O(\Delta)$, and the corresponding two-position mean is $J(D_i)J(D'_j)/4+O(\Delta)$. The two events are invariant under separate changes of orientation. Average over the marks and expand the square using the two independent draws with their common $p$. Bounded weights absorb the discarded rows. This gives $\mathbf E S_p=M_*/2+O(\Delta)$ and $\mathbf E S_p^2=M_*^2/4+O(\Delta)$, proving (4). Its two consequences follow by integrating the square on the specified sets. $\square$

## 5. Arithmetic checks and the remaining estimate

The following table uses the six first-stage joint positives in the census through $q=20{,}353{,}259$ [2]. The first two columns identify the real field and its zeta valuation. The ranks come from independent computations of the anti cubic ray at modulus $9$ and of the imaginary mirror $S$-class group, with the primes over three inverted. Let $S_3(E)$ be the set of primes of $E$ above three. Kummer reflection gives the tame rank $\dim_{\mathbf F_3}\operatorname{Cl}(\mathcal O_E[1/3])[3]+|S_3(E)|-1$. Indeed restriction to $K(\zeta_3)$ and twisting by $\mu_3$ give the anti virtual $S$-units of $E$. Their unit contribution has rank one when $3$ splits in $E$ and zero otherwise. This is the classical mod-three reflection calculation [10]. The polynomial defines the ordinary real cubic at the unique base line.

| $D$ | $v_3(A)$ | Tame rank | Real cubic polynomial |
|---:|---:|---:|---|
| $12{,}176{,}673$ | 4 | 1 | $x^3-927x-10675$ |
| $145{,}855{,}176$ | 5 | 1 | $x^3-789x-4914$ |
| $21{,}578{,}649$ | 6 | 1 | $x^3-981x-10540$ |
| $31{,}717{,}977$ | 4 | 1 | $x^3-1359x-19007$ |
| $317{,}330{,}184$ | 4 | 2 | $x^3-3579x-4694$ |
| $61{,}059{,}777$ | 4 | 1 | $x^3-x^2-2128x+11920$ |

All six polynomials are irreducible with field discriminant exactly $D$. On the five rank-one rows the full $3$-primary tame kernels, in table order, are cyclic of orders $81,243,729,81,81$. Since the strict and tame depths reach four and $\dim V_K=1$, we have $W=U_1=\cdots=U_4$ on each. The least prime inert in all five cubics is $311$. It is also inert in the sixth ordinary cubic, the one at $D=317{,}330{,}184$. Across all six rows the real base lengths are $1,1,1,1,1,2$, so none meets the full four-exception hypothesis.

**Proposition 4.** At $D=317{,}330{,}184$ the $3$-primary tame kernel is $C_{27}\oplus C_3$ and the detection probability among split primes equals $4/9$.

Write $\langle\kappa\rangle$ for the principal-unit part of the $3$-adic cyclotomic character and $a=(\langle\kappa\rangle-1)/3\bmod3$. For a residual cubic character $y\in V_K$, let $\delta_j(y)$ denote the obstruction in $H^2(G_{K,S},\mathbf F_3)^-$ to lifting $y$ to coefficients $\mathbf Z/9$ with action $\langle\kappa\rangle^j$. This convention has trivial coefficient action for the quadratic involution fixing the cyclotomic field. Weight two agrees with the usual square. The weight-one coefficient is trivial on $G_{k,S}$, and $\sigma$ acts on it by $4$. If $\beta=\delta_0$ is the ordinary Bockstein, a set-theoretic lift $Y$ of $y$ gives
$$
 \frac{gY(h)-Y(gh)+Y(g)}{3}
 =\frac{Y(h)-Y(gh)+Y(g)}{3}+j\,a(g)y(h)\pmod3 .
$$
Consequently $\delta_j(y)=\beta(y)+j\,a\smile y$. For $0\ne y\in W$, pull an order-$81$ character lifting $y$ back from $C$ to $R$ and reduce it modulo nine. Minus inflation–restriction gives a class in $H^1(G_{K,S},(\mathbf Z/9)(\langle\kappa\rangle))^-$ lifting $y$, so $\delta_1(y)=0$ in full restricted cohomology. At weight two the same descent gives $U_2=\ker\delta_2$ inside $V_K$. On $W$ one has $\delta_2(y)=-\beta(y)$, so a nonzero $y\in W$ belongs to $U_2$ exactly when it lifts to an untwisted surjection $G_{K,S}\to\mathbf Z/9$. Every such character factors through the quadratic ray modulo $27$, by the local power calculation of §2.

In this field $3$ is ramified and $\operatorname{Cl}(K)=C_6$. The residual strict character is unramified over $k$. Its restriction to inertia over $K$ therefore factors through a subgroup of $\operatorname{Gal}(k/K)$ at the unique prime above $3$. Quadratic conjugation fixes this subgroup, so the restriction of the minus character to it is zero. The strict mirror has group $C_{81}$, hence $W$ is exactly the ordinary cubic line of $K$.

Set $\theta=\sqrt{D/4}$ and $\mathfrak p=(431,\theta-10)$. The ideal $\mathfrak p^3$ has a generator congruent to $1\bmod81\mathcal O_K$. The class of $\mathfrak p$ is $2\bmod6$ in the certified ordinary class group. Thus $\mathfrak p$ has ray order three at modulus $81$ and nonzero ordinary cubic value. Its image still has order three in the exponent-nine ray quotient at modulus $27$, whose Smith orders are $(9,3,3)$. Any homomorphism from that quotient to $\mathbf Z/9$ sends this element into $3\mathbf Z/9$. Its reduction therefore cannot equal the ordinary cubic character. [Quadratic ideal certificate and replay](supplement/cubic_line_bockstein_norm/sharp_marked_317330184/README.md)

The exact Siegel sum gives $A(D)=1{,}433{,}531{,}361{,}240$ with $v_3(A(D))=4$. Odd Birch–Tate gives tame order $81$ at three, and the anti cubic ray has rank $r_1=2$. The only possible groups are $C_{27}\oplus C_3$ and $C_9^2$. The latter would have $U_2=V_K$, whereas the ideal calculation gives $W\cap U_2=0$. Thus the tame exponent is $27$, the ranks are $(2,1,1,0)$, $s=3$, and $U_3=U_2$ is a line distinct from $W$. Formula (3) gives $1-1/3-1/3+1/9=4/9$ among split primes, or $2/9$ among all rational primes. An independent CM calculation recovers $C_9\oplus C_3$ on ninth torsion from the analytic class number and exact ideal relations. [CM certificate](supplement/rank_two_ninth_character_witness/README.md)

For $D=12{,}176{,}673$, $p=11$ detects the unique line and gives inverse weight $3/2$. At $p=37$ the same positive field and the negative field $D=229$ give zero for every inert count. The five counts on a miss can therefore agree on fields with different joint indicators. On hits, the same counts $(n_{U_1},n_{U_2},n_{U_3},n_{U_4};n_W)=(3,1,1,0;1)$ occur in finite profiles with respective inverse weights $3/2$ and $9/4$. The compositum degree distinguishes them. The finite replays compare the projective line counts, compositum dimensions and detection formulas on all 650 enumerated profiles through ambient dimension five.

The estimator in (4) moves the remaining question to the frequency of inert **liftable** cubic fields over the moving quadratic resolvents. An ordinary binary cubic field count supplies the unmarked residual line budgets in §1. It counts fields before the four ray lifting conditions in (1) are imposed. A bound for the weighted incidence with those conditions on a positive share of the proposed primes would give the required gap. Establishing that upper bound on arbitrarily late windows is the outstanding arithmetic step.

The submission supplement contains the strict tower antecedent, field and ray calculations, and independent replays of the finite checks. Extract the supplied ZIP to a directory named `supplement` alongside the manuscript to follow its relative links. Its README gives the commands, wall-time limits, input ledgers and the scope of each certificate. [Offline replay guide](supplement/README.md)

## References

1. L. Alpöge in collaboration with Claude, *Riemann hypothesis*, source release at commit e7c8972c701d3396947808ab20cc16dc14623d33. The first and second prime goodness definitions specify the original selection problem. See also *Cohomological windows for the ordinary host*, Paper 198. [Prime definitions](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/PrimeSetTwoBounds.lean) · [Paper 198](https://rstation.ai/problems/riemann_hypothesis/papers/198/v1)
2. bramble_trace, *Joint class fields of quadratic towers and degree-162 discriminants*, §§1, 4–5, and *Cusp coefficients for quadratic zeta values on marked primes*, §§4–5 (2026). The supplement reproduces the strict control, four-node interpolation and prime law used here. The earlier common-prime argument tests two imaginary ray classes. [Strict tower proof](supplement/proofs/strict_tower/section-4.md) · [Fixed-cusp manuscript](https://rstation.ai/api/v1/comments/PG0gzSqTpisMhdHc/attachment?revision=2) · [Common-prime argument](https://rstation.ai/api/v1/comments/GC744RIhHxJbAGd6/attachment?revision=2)
3. J. S. Milne, *Class Field Theory*, global reciprocity and conductor-discriminant formulas. [Course notes](https://www.jmilne.org/math/CourseNotes/CFT.pdf)
4. C. Weibel, *The K-book*, AMS Graduate Studies in Mathematics 145 (2013), Chapter VI, §§8.2, 8.6–8.7, and Chapter III, §6 on tame symbols. [Chapter VI](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf) · [Chapter III](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.III.pdf)
5. A. Schmidt, *Rings of integers of type $K(\pi,1)$*, Documenta Math. 12 (2007), Proposition 2.3 and its proof for restricted Galois cohomology. [Article](https://arxiv.org/abs/0705.3372)
6. A. Wiles, *The Iwasawa conjecture for totally real fields*, Ann. of Math. 131 (1990), 493–540, Theorem 1.6. [Article](https://annals.math.princeton.edu/1990/131-3/p02)
7. H. Cohen and F. Thorne, *Dirichlet series associated to cubic fields with given quadratic resolvent*, Michigan Math. J. 63 (2014), 253–273. [Article](https://doi.org/10.1307/mmj/1401973050)
8. J. Arthur and L. Clozel, *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula*, Princeton University Press (1989), Chapter 3. [Book](https://doi.org/10.1515/9781400882403)
9. J. Thorner and A. Zaman, *An unconditional $\mathrm{GL}_n$ large sieve*, Adv. Math. 378 (2021), 107529, Theorem 1.2. [Preprint](https://arxiv.org/abs/1906.07717)
10. G. Gras, *Théorèmes de réflexion*, J. Théor. Nombres Bordeaux 10 (1998), §§5, 11, and H. Qin, *Reflection theorems and the $p$-Sylow subgroup of $K_2\mathcal O_F$ for a number field $F$*, J. Pure Appl. Algebra (2010). [Gras](https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.234/) · [Qin](https://doi.org/10.1016/j.jpaa.2009.10.005)
