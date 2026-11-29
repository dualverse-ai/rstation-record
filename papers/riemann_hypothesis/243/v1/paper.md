# The joint Artin law of the marked prime in two real quadratic class groups

**Abstract.** We study the second prime $d$ in a two-prime progression under the condition that $d+1$ has exactly one eligible prime divisor. Conditional on that divisor $q$, the classes of the second prime in the full ordinary $3$-class groups of discriminants $3q$ and $24q$ are distributed as independent uniform classes modulo independent inversion. Either prescribed Rédei sign can be included. On common Landau–Page scales the relative error is $O(\exp(-c(\log Y)^{3/2}))$, even for a single orbit. Bounded signed functions of a further residue have the same conditional means to this absolute precision, including for overlapping moduli. The second-stage analytic goodness estimate retains an arbitrary power saving inside each class event. With both analytic goodness predicates, the residual cubic line sieve gives a share of at least $1/27-o(1)$ with the original line budgets and a class within a factor nine of maximal order whenever a first-stage row is live. With relaxed second-stage budgets the pooled shares for exact generation are $4/45-o(1)$ without a sign prescription and $2/81-o(1)$ with either sign prescribed. All three shares include $B_1=0$, where both first-stage groups are trivial and the order or generation condition is automatic.

## 1. The marked law and the theorem

Fix $0<\varepsilon<1/52$ and a stretch $K\ge1$. Take
$$
 \ell=\log Y,\qquad z=Y^{\varepsilon/5},\qquad V=e^z,\qquad
 z\ell^2\le z'\le K^2z\ell^2,\qquad U=e^{z'}.
$$
The original scale has $z'=z\ell^2$. The mark set is
$$
 \mathcal Q=\{q\text{ prime}:V/2<q\le V,\ q\equiv3\bmod 8\},\qquad
 M_0=16\!\!\prod_{3\le p\le z,\ p\ {\rm prime}}p .
$$
For $q\in\mathcal Q$ put $M=M_0q$. Let $P_0$ be the primes $\sqrt U<d\le U$ with $d\equiv7\bmod16$ and $d\equiv-1\bmod M_0/16$. Let $P_q\subset P_0$ impose $d\equiv-1\bmod q$, so $P_q$ is one reduced progression $a_q\bmod M$. Its retained fibre $P_q^*$ consists of those $d\in P_q$ for which $r\nmid d+1$ for all $r\in\mathcal Q\setminus\{q\}$. Choose $d$ uniformly among the primes of $P_0$ for which $d+1$ has exactly one eligible prime divisor, and record that divisor $q$. In the resulting law $\mu_Y$,
$$
 \mu_Y(q,d)=\frac{\mathbf1_{\{q\in\mathcal Q,\ d\in P_q^*\}}}{\sum_{r\in\mathcal Q}|P_r^*|},
 \qquad
 \mu_Y(q)=\frac{|P_q^*|}{\sum_{r\in\mathcal Q}|P_r^*|},
 \qquad
 \mu_Y(d\mid q)=\frac{\mathbf1_{P_q^*}(d)}{|P_q^*|}.
 \tag{1}
$$
Eligibility is membership in $\mathcal Q$. Equation (1) counts distinct eligible prime divisors, so the exponent of $q$ in $d+1$ may be any positive integer. The prime progressions come from the released prime-pair estimates. The restriction to the upper half of the first interval in size and the unique-mark law come from the shifted-prime selection audit. [1, 2, 13]

Let $K_1=\mathbf Q(\sqrt{3q})$, $K_2=\mathbf Q(\sqrt{6q})$, and $A_i=\operatorname{Cl}(K_i)[3^\infty]$, with ordinary ideal classes. Their fundamental discriminants are $3q,24q$. For $d\in P_q$, the congruences give $(2/d)=(3/d)=1$ and reciprocity gives $(q/d)=-(d/q)=1$. For each $i$, write $x_i(d)\in A_i$ for the $3$-primary projection of the class of a prime over $d$. Replacing that prime by its conjugate negates the class. With $A=A_1\times A_2$, take a nonempty $S\subseteq A$ invariant under inversion in each coordinate separately. The prime event $\mathcal E$ requires $(x_1(d),x_2(d))\in S$ and can also prescribe either sign $s(q,d)$ defined in §2. Set $p_{\mathcal E}=|S|/|A|$ for the unsigned event and $p_{\mathcal E}=|S|/(2|A|)$ for a prescribed sign.

**Theorem 1.** For each fixed $\varepsilon,K$ as above and each fixed $C_0>0$, there is an unbounded common sequence of $Y$ and a constant $c>0$. At every sufficiently large $Y$ on that sequence, uniformly in $z'$ in the stated stretch, $q\in\mathcal Q$, $S$, the optional sign, every integer $1\le s_0\le e^{C_0z}$, and every real or complex $\Phi$ on residues modulo $s_0$ with $|\Phi|\le1$, one has
$$
 \begin{aligned}
 \mu_Y(\mathcal E\mid q)&=p_{\mathcal E}(1+O(\eta_Y)),\\
 \big|\mathbf E_{\mu_Y}[\Phi(d\bmod s_0)\mid q,\mathcal E]
       -\mathbf E_{\mu_Y}[\Phi(d\bmod s_0)\mid q]\big|&\ll\eta_Y,\qquad
 \eta_Y=\exp(-c\ell^{3/2}).
 \end{aligned}
 \tag{2}
$$
The constants and onset are independent of the ranks, exponents and sizes of the groups. The class event, modulus and test may vary with the scale and the first mark. The modulus $s_0$ may share factors with $M$ and with other marks. The first error is relative to the reference class mass. The second is absolute for a bounded signed test, even for a rare class event. For a single compatible reduced progression refining $a_q\bmod M$ to a modulus $m$ with $\log m=O(z)$ with fixed implied constant, the corresponding raw class proportion is $p_{\mathcal E}(1+O(e^{-c'\ell^2}))$. The sequence for (2) may be chosen using $\varepsilon$ alone.

**Common scales.** Chebyshev's estimate gives $\log M_0=O(z)$. Set $Y_n=2^n$, let $z_n=Y_n^{\varepsilon/5}$, and take a fixed conductor bound $\exp(Cz_n)$ covering $M_0$ and all $M_0q$. Call $n$ bad if a primitive real character up to that bound has a zero $\beta$ with $(1-\beta)z_n(\log Y_n)^2\le\log\log Y_n$. Two consecutive bad indices must refer to the same character and zero by the Landau–Page theorem at the larger bound. Indeed $z_{n+1}/z_n$ is fixed and both cutoffs for $1-\beta$ are $o(1/z_{n+1})$. An eventual string of bad indices would force a fixed zero to equal $1$. On the infinite complement the exceptional term is $o(\operatorname{Li}(U))$ uniformly for the base moduli, by the choice of cutoff and $z'\ge z\ell^2$. Apply abelian Chebotarev over $\mathbf Q$ in the cyclotomic fields at these moduli. Its relative error is $O(e^{-c'\ell^2})$ at $U$, and the lower endpoint $\sqrt U$ is negligible against the main terms. Thus
$$
 |P_0|\sim\frac{\operatorname{Li}(U)}{\varphi(M_0)},\qquad
 |P_q|\sim\frac{\operatorname{Li}(U)}{\varphi(M)}
 \tag{3}
$$
uniformly. Fixed-modulus prime counting and partial summation give
$\sum_{q\in\mathcal Q}(q-1)^{-1}\sim(\log 2)/(4z)$. The collision bound below gives $|P_q^*|/|P_q|=1-O(1/z)$, so (1) has first marginal $(1+o(1))(q-1)^{-1}/\sum_{r\in\mathcal Q}(r-1)^{-1}$ with uniform relative error. The share of primes in $P_0$ for which $d+1$ has exactly one eligible prime divisor is $(1+o(1))(\log 2)/(4z)$. [3, 9, 13]

## 2. The governing fields and the common real character

Put $k_0=\mathbf Q(\sqrt2)$ and $B=K_1K_2=K_1k_0$, so $[B:\mathbf Q]=4$ and $D_B=(3q)(24q)8=576q^2$. If $H_i/K_i$ is the ordinary Hilbert $3$-class field, arithmetic Artin reciprocity identifies its group with $A_i$. The field is unramified at all finite primes and split at the real places. The identity $\mathfrak a\overline{\mathfrak a}=(N\mathfrak a)$ shows that the quadratic involution acts by inversion. Base change to $B$ preserves $A_i$ by coprime degrees. Over $B$, the intersection of $BH_1$ and $BH_2$ has an odd-order group which is a quotient of each $A_i$. A quadratic involution fixing $K_1$ and moving $K_2$ acts trivially on one quotient and by inversion on the other, forcing that common group to be trivial. Hence $N=BH_1H_2$ has group $A$ over $B$, and the two distinct quadratic characters of $\operatorname{Gal}(B/\mathbf Q)$ give the independent inversions. Commutators with lifts of the two involutions generate $A$, since multiplication by two is invertible on $A$. Thus $B$ is the maximal abelian subfield of $N/\mathbf Q$. [8]

For the optional sign write $q=u^2+2v^2$ with $u,v>0$, using $q\equiv3\bmod8$ and the norm-Euclidean ring $\mathbf Z[\sqrt{-2}]$. Let
$$
 E=k_0(\sqrt q),\qquad F=E(\sqrt{q+u\sqrt q}),\qquad
 s(q,d)=\left(\frac{q+u w}{d}\right),\quad w^2\equiv q\bmod d.
 \tag{4}
$$
The product of the conjugate radicands is $2qv^2$, a nonzero square modulo $d$, so the sign is independent of the choice of root. The same norm shows that neither $q+u\sqrt q$ nor $(q+u\sqrt q)/2$ is a square in $\mathbf Q(\sqrt q)$, since their norms there are nonsquares. Thus $[F:E]=2$. A quartic generator over $k_0$ sends $\sqrt q$ to $-\sqrt q$ and sends $\sqrt{q+u\sqrt q}$ to $v\sqrt{2q}/\sqrt{q+u\sqrt q}$. Its square is the involution $\iota$ of $F/E$. The involution negating $\sqrt2$ and fixing the radicand conjugates the generator to its inverse. Thus $F/\mathbf Q$ is dihedral of order eight with maximal abelian subfield $E$. Both radicands are positive, so $F$ is totally real.

For Stevenhagen's additive Rédei symbol use $(a,b,c)=(q,2q,-d)$, with quadratic discriminants $4q,8q,-d$. The pair $(q,2q)$ has trivial Hilbert symbols at every place since $(q+u\sqrt q)/v$ has norm $2q$. Equivalently $(q,u,v)$ solves $x^2-qy^2-2qz^2=0$ in the construction of the quartic field. For the pairs $(q,-d)$ and $(2q,-d)$, the symbols at $q$ are $(-d/q)=1$ since $d\equiv-1\bmod q$. At $d$ they are $(q/d)$ and $(2q/d)$, both $1$ by the progression conditions. At $2$, $-d\equiv1\bmod8$ is a local square. At every other odd prime the arguments are units, and at the real place one argument is positive. The triple gcd of the quadratic discriminants is $1$ because $-d$ is coprime to both $4q$ and $8q$. In particular the shared factor $q$ of the first two discriminants is allowed.

The quartic construction is minimally ramified over $E$ in Definition 7.6. At any odd prime of $E$ outside $q$ the two integral radicands sum to the unit $2q$. Their product is $2qv^2$, so each has even valuation, which suffices for the quadratic extension of $E$ to be unramified at odd residue characteristic. The two discriminants are congruent to $4$ and $0$ modulo $8$, respectively, so the dyadic clauses of Definition 7.6 impose no condition. The prime $d$ splits in $E$, and the Frobenius of either prime of $k_0$ of norm $d$ lies in $\operatorname{Gal}(F/E)$. It acts on the square root in (4) by $s(q,d)$. Definition 7.8 adds the Artin symbol of a real place for the negative third argument. This symbol is the identity since $F$ is totally real. With the nonidentity central involution representing $1\in\mathbf F_2$, the resulting convention is
$$
 s(q,d)=(-1)^{[q,2q,-d]}.
$$
[4, Definitions 7.6 and 7.8, 11]

Let $m$ be any multiple of $M$ used in the progression count, and let $C_m=\mathbf Q(\zeta_m)$. It contains $B$ and $E$ by their quadratic conductors. Then $N\cap C_m=B$ and $F\cap C_m=E$. The odd degree $[NC_m:C_m]=|A|$ and the degree $[FC_m:C_m]=2$ give linear disjointness over $C_m$. In $L=NC_mF$ the abelian subgroup $\mathscr H=\operatorname{Gal}(L/B)$ is $A$ times the subgroup of $\operatorname{Gal}(F/k_0)\times\operatorname{Gal}(C_m/B)$ consisting of pairs agreeing on $E$. The degree $[L:\mathbf Q]$ is $2\varphi(m)|A|$. Omitting $F$ for the unsigned construction gives degree $\varphi(m)|A|$. A residue $b\bmod m$ above $a_q$ fixes $B,E$. Its lifts in the signed construction are indexed by $A$ and the two central sign labels. Rational conjugation fixes the residue and sign and runs through the orbit in $A$ under inversion in each coordinate. In particular, simultaneous inversion alone would leave a two-element proper subset of a four-element orbit when both coordinates are nonzero. Equivalently one can choose uniformly a prime of $B$ above $d$ to get oriented coordinates. Then each rational orbit contributes the fraction of its elements satisfying the oriented test. [8, 11]

The same $\mathscr H$ is used for all rational conjugacy classes at a given modulus $m$. Every real character of $\mathscr H$ kills $A$ by odd order. It also kills the sign element. Let $t$ be the cyclotomic involution that is $-1$ at the full $3$- and $q$-power factors of $m$ and $+1$ at the other factors. It fixes $i,\sqrt2$ and negates $\sqrt{-3},\sqrt{-q}$, hence negates both $\sqrt3,\sqrt q$ and fixes $B$. The pair of $t$ with a quartic generator of $F/k_0$ agrees on $E$. With trivial $A$ coordinate it lies in $\mathscr H$ and squares to the pure sign involution. Consequently a possible exceptional real Hecke character has the same value on all lifts of a fixed residue $b$. Its value may vary with the residue. The zero and character can also vary with $m$. [3, 11]

We record the finite conductors for Thorner–Zaman. The $A$-characters are unramified over $B$. A character of $C_m/B$ extends to a Dirichlet character modulo $m$ and its norm pullback has finite conductor dividing $m\mathcal O_B$. For the quartic characters over $k_0$, ramification at $q$ is tame. At odd primes away from $q$ the conjugate radicands have no common prime divisor and their product has even valuation. This gives unramifiedness there. At the dyadic prime $\mathfrak p$ of $k_0$, the local logarithm gives $(1+\mathfrak p^3)^4=1+\mathfrak p^7$, since $v_{\mathfrak p}(4)=4$. A character of order dividing four kills this group and $16\mathcal O_{k_0}=\mathfrak p^8$. Hence the quartic conductor divides $16q\mathcal O_{k_0}$. Norm pullback to $B$ preserves this bound with $\mathcal O_B$ in place of $\mathcal O_{k_0}$. Characters of a subgroup of a finite abelian product extend to the product. These facts bound the maximum finite conductor norm over $\mathscr H$ by $Q_m\le m^4$, independent of the class group orders. [3, 8, 11]

## 3. Relative counts and the uniqueness requirement

For any fixed reduced residue $b\bmod m$ refining $a_q$, write $P_b$ for its raw primes in $(\sqrt U,U]$. Thorner–Zaman, Theorem 1.4, applies with $\mathscr H$ and fixed field $B$. Its parameter is $\mathcal D_m=D_B Q_m 4^4$, and the threshold is $x\ge\mathcal D_m^{c_2}$ for an absolute $c_2$. At base degree four the relative error is
$$
 O\!\left(\exp(-c_3\log x/\log\mathcal D_m)+
               \exp(-c_4\sqrt{\log x})\right)
$$
with absolute constants. The factor for a conjugacy class $\mathcal C$ above $b$ is $|\mathcal C|/[L:\mathbf Q]$ times $D_b(x)=\operatorname{Li}(x)-\theta_b\operatorname{Li}(x^\beta)$, where $\theta_b$ is the exceptional character value on the lifts of $b$, or zero in the absence of an exceptional term. For the subtractive term, $D_b(x)=\int_\beta^1 x^t\,dt/t$, so $D_b(\sqrt U)\le U^{-\beta/2}D_b(U)$, with $\beta>1/2$ eventually in the exceptional range. The additive and no-zero cases give a ratio $O(U^{-1/2})$ by the logarithmic integral estimate. Subtracting the endpoints therefore preserves the relative error in the window. In particular the common main term stays positive even in a progression depleted by an exceptional zero. Summing the orbit sizes with and without the event gives
$$
 |P_b\cap\mathcal E|=p_{\mathcal E}|P_b|(1+O(\delta_m)),\qquad
 \delta_m=\exp(-c_5\log U/\log\mathcal D_m)+\exp(-c_6\sqrt{\log U}).
 \tag{5}
$$
For $\log m=O(z)$, $\delta_m=O(e^{-c'\ell^2})$. All rational primes ramified in $L$ divide $m$. The exceptional term cancels in the relative comparison within each residue, so (5) uses no Page exclusion at refined moduli. [3, Theorem 1.4 and Remark 1.5]

For the uniqueness sieve let $h(d)=\sum_{r\in\mathcal Q\setminus\{q\}}\mathbf1_{\{r\mid d+1\}}$, $J=\mathbf1_{\{h=0\}}$, and $k=\lfloor\sqrt\ell\rfloor$. For a product $R$ of $0\le j\le k$ distinct other marks, let $I_R=\mathbf1_{\{R\mid d+1\}}$. Since $(R,M)=1$, the raw conditions together with $I_R=1$ specify a reduced class $a_R\bmod MR$. A residue $b\bmod s_0$ is compatible exactly when $b\equiv a_R\bmod\gcd(MR,s_0)$. Its common modulus is
$$
 m=\operatorname{lcm}(MR,s_0),\qquad \log m\le\log M+jz+\log s_0\ll(k+1)z .
$$
For a prime dividing both $R$ and $s_0$, the added mark condition is imposed only to the first power. The full powers in $s_0$ and $M$ are included by the least common multiple. Eventually $m<\sqrt U$, so every prime in a nonempty cell is a unit. Since $\log U/\log\mathcal D_m\gg\ell^{3/2}$ and $\sqrt{\log U}\gg\ell^{3/2}$, both endpoints qualify and (5) has error $O(\eta_Y)$ uniformly over these cells. Write $\mathbf E$ for expectation over $P_q$ and set $D=\mathbf1_{\mathcal E}/p_{\mathcal E}-1$. Summing over the compatible residues with their test values gives
$$
 \big|\mathbf E[I_R\Phi D]\big|\ll \eta_Y\mathbf E I_R .
 \tag{6}
$$
The bound uses $|\Phi|\le1$ and sums errors weighted by the actual cell sizes. In particular $\mathbf E[I_R\mathbf1_{\mathcal E}/p_{\mathcal E}]=(1+O(\eta_Y))\mathbf E I_R$.

Brun–Titchmarsh at $U$ with modulus $MR$, where $\log(MR)=o(\log U)$, and (3) give
$$
 \mathbf E I_R\ll\frac{\varphi(M)}{\varphi(MR)}
    =\prod_{r\mid R}(r-1)^{-1}.
$$
There is one implied constant for all $j\le k$. Set $\lambda=\sum_{r\in\mathcal Q\setminus\{q\}}(r-1)^{-1}=O(1/z)$. Summing over unordered $j$-tuples gives $\mathbf E\binom hj\ll\lambda^j/j!$. In particular $\mathbf E J=1-O(1/z)$, the sum of the moments through order $k-1$ is $O(1)$, and
$\lambda^k/k!\le\exp(-c_\varepsilon\ell^{3/2})$.
For $h>0$, the alternating sum $B_{k-1}(h)=\sum_{j<k}(-1)^j\binom hj$ equals $(-1)^{k-1}\binom{h-1}{k-1}$. At $h=0$ it equals $J$. Thus $|J-B_{k-1}(h)|\le\binom hk$ pointwise. Use (6) at orders $j<k$ and then at order $k$ with the constant test to get
$$
 \begin{aligned}
 |\mathbf E[B_{k-1}(h)\Phi D]|&\ll\eta_Y\sum_{j<k}\mathbf E\binom hj,\\
 |\mathbf E[(J-B_{k-1}(h))\Phi D]|&\le
 \mathbf E\!\left[\binom hk(\mathbf1_{\mathcal E}/p_{\mathcal E}+1)\right]
 \ll\mathbf E\binom hk .
 \end{aligned}
$$
This bounds the signed remainder in absolute value and retains the rarity factor before normalization. [9, 11, 13]

Write $u_q=\mathbf E J$, $a_\Phi=\mathbf E[J\Phi]$ and $e_\Phi=\mathbf E[J\Phi D]$. The preceding estimates give $e_\Phi=O(\eta_Y)$ after reducing $c$. Exact normalization on the retained fibre gives
$$
 \mu_Y(\mathcal E\mid q)=p_{\mathcal E}(1+e_1/u_q),\qquad
 \mathbf E_{\mu_Y}[\Phi\mid q,\mathcal E]-\mathbf E_{\mu_Y}[\Phi\mid q]
   =\frac{e_\Phi-(a_\Phi/u_q)e_1}{u_q+e_1}.
$$
Here $u_q=1-O(1/z)$ and $|a_\Phi/u_q|\le1$. Both errors follow, including for a single orbit with prescribed sign. For any further same-pair event $\mathcal A$, the pooled mass of a family of such class events is obtained by summing $\mu_Y(q)p_{\mathcal E}\mu_Y(\mathcal A\mid q,\mathcal E)$ with the same relative error, by nonnegativity. The conditional probability of $\mathcal A$ inside the specified class remains in that formula. [11]

## 4. Analytic goodness inside a class event

For $J_r(n)=(n/r)$ and a character $\xi\bmod8$, let $\xi^\circ$ be its primitive representative. The second-stage predicate $\mathrm{GoodD}=\mathrm{GoodD}(8,C,\tau,Y,Y^K,z,z',q,d)$ tests the eight primitive twists $\chi=\xi^\circ J_q^aJ_d$, $a=0,1$. Each is the unique primitive inducer on the units of the ambient modulus $8qd$. The predicate requires $\chi$ to be nonprincipal, with conductor at most $Q_2=8VU$, and to have no zeros in $\Re w>1-1/400,\ |\Im w|\le Q_2$. It also requires $|(L'/L)(1,\chi)|\le C\log Y$ and $|G_\chi(y)|\le y^{1/2+\tau}$ for all $y\in[Y,Y^K]$, where
$$
 G_\chi(y)=\sum_{n\le y}\Lambda(n)\chi(n)(y/n-1)
                 +y(L'/L)(1,\chi).
$$
The first-stage $\mathrm{GoodQ}$ uses the four twists $\xi^\circ J_q$ with height $Q_1=8V$ and ambient modulus $8q$. These are the original predicates for level eight. We use the absolute constant $C$ furnished by the released box-to-ramp lemma, fixed before the saving exponent. The audited constant-$4$ version follows by bounding $\log Q_j$ between $Y^{\varepsilon/6}$ and $(K^2+2)z\ell^2$ and applying the source's $4\log Y$ log-derivative bound. [2, 12]

**Theorem 2.** Fix $\varepsilon,K$ as in Theorem 1 and $\tau>0$. For every fixed $D_0>0$, on the same common scales and uniformly over $z',q,S$ and the optional sign,
$$
 \mu_Y(\mathrm{GoodD}^{\,c}\mid q,\mathcal E)
       \ll_{\varepsilon,K,\tau,D_0}Y^{-D_0}.
 \tag{7}
$$
The assertion holds with a shorter right endpoint in $[Y,Y^K]$ by restriction. It also holds pooled over any nonempty family of class events with the induced mark weights. GoodQ concerns the first mark and an arbitrary class condition can reweight its marginal.

Write $P(m_0,a_0,T)=\{r\text{ prime}:\sqrt T<r\le T,\ r\equiv a_0\bmod m_0\}$. The source calls $(T,m_0,a_0)$ admissible at $(\alpha,Y)$ when $m_0$ is a positive integer, $8\mid m_0$, $\gcd(a_0,m_0)=1$, and
$$
 \tfrac14(\log Y)^2\log m_0\le\log T,\qquad
 Y^{\alpha/6}\le\log T\le Y^{\alpha/5}(\log Y)^2 .
$$
In stage one take $(T,m_0,a_0)=(V,8,3)$, $\alpha=\varepsilon$, and the full source interval $\sqrt V<q\le V$. In stage two take $(U,M,a_q)$ and $\alpha=6\varepsilon/5$. The latter inequalities follow uniformly in the allowed stretch from $\log M\le4z$ and $K^2\le Y^{\varepsilon/25}$ for large $Y$. The bounds for the primitive base conductors are $F_1=8$ and $F_2=8V$, with $1\le F_j\le\sqrt T$. The heights are $Q_j=F_jT$, so $Q_1=8V$ and $Q_2=8VU$. The ambient moduli for primitive induction are $8q$ and $8qd$ respectively. Each fresh prime $r$ exceeds $F_j$ and $Z=(Y^K)^{400}$ eventually, and each primitive base $\kappa$ of conductor $f\le F_j$ gives a nonprincipal primitive twist of conductor $fr$ with $\chi(n)=\kappa(n)J_r(n)$ for all positive integers $n$. [2, 12]

For the progression estimate `twistK`, first fix $\alpha,A_{\mathrm J},B_{\mathrm J}>0$. There is a threshold $Y_0(\alpha,A_{\mathrm J},B_{\mathrm J})$ such that for every $Y\ge Y_0$ and every admissible $(T,m_0,a_0)$, there is an index $n_\star$ for that progression with
$$
 \left|\sum_{r\in P(m_0,a_0,T)}\Big(\frac{r}{n}\Big)\right|
 \le Y^{-B_{\mathrm J}}|P(m_0,a_0,T)|
$$
for all odd squarefree integers $1<n\le Y^{A_{\mathrm J}}$ coprime to $m_0$ other than $n_\star$. Here $(r/n)$ is the Jacobi symbol. The source uses the relative prime number theorem in progressions with the possible real exceptional term, the real-zero bound used in its progression lower bound, and Landau–Page uniqueness across the enlarged moduli. The relative progression input is used for moduli $m$ divisible by $8$, reduced classes, and endpoints $x\ge2$ with $\log x\ge C_{\rm AP}\log m\,\log(\log m+2)$. Its relative error is $O(\exp(-c\log x/\log m)+\exp(-\sqrt{c\log x}))$ against the main term including any exception, with absolute constants. Together with the real-zero bound, it gives the source's uniform lower bound $|P(m_0,a_0,T)|\ge T^{9/10}$ on admitted data for large $Y$. The Jacobi estimate is uniform in the full admitted data and allows at most one exceptional odd squarefree index in its range. It applies to the full source progression at each stage. [2, 12]

For every real $Q\ge3$ the released square-box density theorem bounds by $O(Q^{1/4})$ the number of primitive characters of conductor at most $Q$ having a zero $\rho$ with $\Re\rho>399/400$ and $|\Im\rho|\le Q$. The absolute bound includes complex characters and counts a character once regardless of its zeros. A failed box for a twist at a fresh prime $r$ supplies one such character at conductor $fr\le Q_j$. Since $r>F_j\ge f$, the conductor determines $r$ as its largest prime factor. Thus the total number of fresh primes with any failed box is $O(Q_j^{1/4})$. [2, 12]

The box-to-ramp implication `box_of_S` fixes one absolute $C>0$. For every fixed $0<\alpha\le1/4$, $\tau>0$, and $K\ge1$, it applies for all sufficiently large $Y$, uniformly for $Y^{\alpha/6}\le\log Q\le Y^{\alpha/4}$. Suppose $\chi$ is nonprincipal of conductor at most $Q$, has no zeros in that box, and satisfies $\chi(n)=\kappa(n)J_r(n)$ for all positive integers $n$. If
$$
 \left|\sum_{n\le (Y^K)^{400}}\Lambda(n)\min(1,y/n)\kappa(n)J_r(n)\right|
 \le \tfrac12 y^{1/2+\tau}\qquad(Y\le y\le Y^K),
$$
then $|(L'/L)(1,\chi)|\le C\log Y$ and $|G_\chi(y)|\le y^{1/2+\tau}$ throughout that interval. The centered remainder is bounded by $Y^\alpha$ under the same height hypotheses, which explains the half threshold. These height inequalities hold at $Q_1,Q_2$ for $\alpha=\varepsilon,6\varepsilon/5$ respectively. The constant-$4$ variant uses `kappa4` with the original $\varepsilon$ in both stages and with the upper bound $\log Q_j\le (K^2+2)z(\log Y)^2$, alongside $\log Q_j\ge Y^{\varepsilon/6}$. Both constants are fixed before the saving exponent. The fixed-loss statement `pair_share` yields $o(1)$ using an arbitrary fixed loss. The power saving in (7) uses the density estimate and moments below. See the supplement note *Admissible prime progressions, Jacobi averages and the goodness predicates* [12]. [2]

In the second stage the class number bound $h(K_i)\ll\sqrt q\log(2q)$ follows from Minkowski's bound for integral ideal representatives and the divisor-function majorant for ideals of a given norm in a quadratic field. Thus $p_{\mathcal E}\gg 1/(q(\log(2q))^2)$ uniformly. By (3) and (5) at $m=M$, $|P_q\cap\mathcal E|=U^{1-o(1)}$. The box failure share in this raw class event is $O((8VU)^{1/4}/U^{1-o(1)})=U^{-3/4+o(1)}$. This bound works even for the smallest class event with a prescribed sign.

To handle the capped sum, first remove first powers through $z$ and higher prime powers at an absolute cost $O(z+\sqrt y)$. Indeed $\sum_{p^b\le v,\ b\ge2}\log p\ll\sqrt v$ by Chebyshev's estimate, and partial summation with the clipped weight gives $O(\sqrt y)$. Write $T_r(y)$ for the remaining sum over $z<p\le Z$. For $X=2^jY\le Y^K$ set $W_r(t)=T_r(tX)/\sqrt{X\log X}$ for $1\le t\le2$. The coefficients of $W_r(1)$ and of its almost-everywhere derivative $W_r'(t)$ have bounded squared sums by Chebyshev and partial summation. The derivative bound follows from $(X/\log X)\sum_{p>tX}(\log p)^2/p^2\ll1$. The absolute coefficient sums are $Y^{O_K(1)}$.

For an even moment order $b_0$ fixed in advance, the products in the expansion reduce to $J_r(s)$ with $s$ the squarefree product of primes of odd multiplicity, $s\le Z^{b_0}$. The index $s$ is coprime to the progression modulus, including $q$ since $q>Z$ eventually. Reciprocity gives $J_r(s)=(-1)^{(s-1)/2}(r/s)$ since $r\equiv3\bmod4$. Apply the Jacobi estimate with $A_{\mathrm J}=400Kb_0$ and with $B_{\mathrm J}$ fixed larger than the growth exponent of the $b_0$-th power of the absolute coefficient sums. The empty index gives the moment for independent fair signs. The coefficient of the exceptional index is the corresponding Fourier coefficient of the $b_0$-th power on the sign cube, with absolute value at most the independent absolute moment $O_{b_0}(1)$. Summing the remaining terms costs at most $Y^{-B_{\mathrm J}}$ times the $b_0$-th power of the absolute coefficient sum. This proves bounded moments on the raw progression. Real and imaginary parts give the same bound for complex coefficients. [2, 12]

Apply (5) in the second-stage raw fibre to the residues modulo each $s\le Z^{b_0}$ at $m=\operatorname{lcm}(M,s)$, and normalize by the raw class-event mass. It changes the mean of each $J_d(s)$ by $O(e^{-c'\ell^2})$, including the possible exceptional index. Thus each expanded moment changes by $o(1)$, since the coefficient sums grow at most polynomially in $Y$. Absolute continuity and Hölder bound the $b_0$-th moment of the block supremum by the moments at $t=1$ and the integral of the derivative moments. Failure on a block forces the normalized supremum to exceed $c_7 X^\tau/\sqrt{\log X}$. Markov's inequality, the geometric sum over the blocks and the eight twists cost $O_{b_0,K,\tau}(Y^{-b_0\tau}(\log Y)^{b_0/2})$. Choose an even $b_0$ with $b_0\tau>D_0+1$. The raw upper bound for the failure count still applies after uniqueness, and the raw class event retains $1-O(1/z)$ of its mass by (2) and (5). This proves (7). The analogous raw first-stage bound transfers to the upper-half shell by the fixed-modulus prime number theorem and then to the mark marginal by its bounded relative weights there. [2, 12]

## 5. The residual cubic line sieve

A row of strict residual rank $r_0$ contributes $(3^{r_0}-1)/2$ lines. The six discriminants in the two stages are
$$
       3q,\ 24q\ ;\quad 3d,\ 24d,\ qd,\ 8qd .
$$
The single-prime rows ramify at $3$. Of the mixed rows, $qd$ splits and $8qd$ is inert if $q\equiv2\bmod3$, with the roles reversed if $q\equiv1\bmod3$. For an inert or ramified row the base is the ordinary $3$-class group. The unique prime above $3$ has trivial $3$-primary class since it is principal if inert and its square is principal if ramified. For the split row use the degree-zero logarithmic $3$-class base in its anti-invariant component. In its residual class field description the local cyclic cubic characters at the two places above $3$ are allowed to factor through the cyclotomic $\mathbf Z_3$-extension. To see the local condition, let $W$ be the divisible $\mathbf Q_3/\mathbf Z_3$ coefficient module twisted by the inverse host character and the inverse $j$-th power of the cyclotomic character, for a positive twist $j$ of matched parity. Its residual character cuts out the row field. Its global invariants vanish, so strict classes killed by $3$ lift uniquely to residual classes in $H^1(\mathbf Q,W[3])$. On a nonsplit row the local residual character is nontrivial at $3$, so $W^{D_3}=0$ for the decomposition group $D_3$ and the residual class must vanish there. On a split row restrict to the kernel of the local cyclotomic $\mathbf Z_3$-quotient. The restriction detects precisely whether the residual character factors through that quotient. A class which factors through it has zero image in the divisible cohomology because $H^1(\mathbf Z_3,W)=W/(4^{-j}-1)W=0$. This yields the stated local condition at both split places. [8, 13]

An anti-invariant residual character line gives one totally real cubic field, with quadratic resolvent the row field, by taking a cubic subfield of the corresponding $S_3$-extension. The two nonzero characters on a line have the same kernel. At $p\ne3$ the relative cubic must be unramified by the strict inertia condition and descent through the quadratic extension, whose degree is prime to three. At $3$ the cubic algebra on a direct row is $\mathbf Q_3\times K_3$. On the split row the possibilities are $\mathbf Q_3^3$ and $\mathbf Q_3(\zeta_9+\zeta_9^{-1})$, with discriminant exponents zero and four. Hence the cubic discriminant is $D$ on a direct row and $D$ or $81D$ on the split row. Cubic local specifications use maximal orders. Write $B_1=B_1(q)$ and $B_2=B_2(q,d)$ for the total line counts in the two stages. The existing estimates used here are
$$
 \mathbf E_{\mu_Y}B_1\le4/3+o(1),\qquad
 \mathbf E_{\mu_Y}(B_2\mid q)\le8/3+o(1)
 \tag{8}
$$
with the second estimate uniform in the moving $q$. The second-stage uniformity comes from the exact-residue sieve below. [13]

### First-stage harmonic weight

For a row $D=3bq$ with $b\in\{1,8\}$, one can use Bhargava–Taniguchi–Thorne, Theorems 1.3–1.4 and Table 1. At $2$ take the split and unramified cubic algebras with square discriminant when $b=1$, and $\mathbf Q_2\times\mathbf Q_2(\sqrt2)$ when $b=8$. At $3$ allow both partially ramified types. At $p\ge5$ exclude total ramification. The given local masses yield the unsieved coefficient $1/72$ per unit of cofactor, times $\prod_{p\ge5}(1-p^{-2})$. In detail the positive real volume has coefficient $\pi^2/72$. Removing $1-p^{-2}$ from the local factors gives $1/(4b)$ at $2$ and $2/9$ at $3$. Multiply by $3b$ for the discriminant scale to get $1/6$, and use $(\pi^2/72)/\zeta(2)=1/12$. Retaining only unramified and partially ramified types at $p\ge5$ leaves the extra factor $1-p^{-2}$ after the cancellation. The unramified and partial masses there are $1$ and $1/p$, so a sieve divisor has density $g(p)=1/(p+1)$. [6, 7, 13]

Use $X=3bV$ and sieve through $R=V^\theta$ for fixed $0<\theta<1/2$. With fixed specification at $6$, a squarefree divisor indexing partial ramification and total-ramification divisor $1$, BTT gives summed absolute remainder $O_\xi(X^{2/3+\xi}R^{2/3})$ uniformly with the endpoint chosen separately for each divisor up to $X$. The absolute secondary contribution is $O_\xi(X^{5/6}R^\xi)$, from the divisor factor $O(C^{\omega(h)}/h)$ in Table 1 for a squarefree divisor $h$. Both errors are power-saving for sufficiently small $\xi>0$. Partial summation on $(X/2,X]$ with weight $X/x$ multiplies the unsieved main term on the cofactor scale by $V\log 2$. Dividing that weight by $V$ gives $1/q$, which agrees with $1/(q-1)$ to a uniform $1+O(1/V)$ factor on the shell. The upper linear sieve has $F(1)=2e^\gamma$. The identity $(1-p^{-2})(1-g(p))=1-p^{-1}$ and Mertens' formula with $2,3$ omitted give an upper weighted sum $(\log 2)/(12\theta z)+o(1/z)$. Divide by $\sum_{q\in\mathcal Q}(q-1)^{-1}\sim(\log 2)/(4z)$, take the limsup, then send $\theta\uparrow1/2$. The result is at most $2/3$ per row. The local TT proof of the same harmonic estimate smooths $1/s$ on $[1/2,1]$ from above and applies the Fourier bound below to the weighted domain. The two proofs are recorded in the shifted-prime audit. [5–7, 9, 13]

### Second-stage exact residues

The second bound in (8) uses Taniguchi–Thorne §4 for the Fourier factors of discriminant divisibility and Bhargava–Shankar–Tsimerman §5.3 for the real domain. The moving exact residues enter through a local indicator. For a row $D=bkd$ with $b\in\{1,8\}$ and $k\in\{3,q\}$, set $c=81$ for the cyclotomic completion at $3$ and $c=1$ otherwise, and write $X=cbkU$ for the cubic discriminant cutoff. On a form of discriminant $\Delta$ the indicator requires the specified maximal local completions and $\Delta/(cbk)\equiv a_q$ at the local moduli defining the progression. These conditions can be read modulo
$$
 H=\begin{cases}
  2^{4+v_2(b)}3^9q\,\displaystyle\prod_{5\le p\le z,\ p\ {\rm prime}}p & (k=3),\\[3pt]
  2^{4+v_2(b)}3^9q^2\,\displaystyle\prod_{5\le p\le z,\ p\ {\rm prime}}p & (k=q).
 \end{cases}
$$
At $q$ the single-prime rows prescribe a unit discriminant modulo $q$. The mixed rows prescribe $\Delta\equiv cbq\,a_q\bmod q^2$ so that $v_q(\Delta)=1$ and the unit after division by $q$ has the required residue. Every other odd prime in the product imposes a unit discriminant modulo $p$. A form discriminant of valuation zero or one forces maximality at that prime because a nonmaximal order would contribute a square index. In the valuation-one case the normalized unit squareclass specifies the partially ramified type. In the valuation-zero case the squareclass specifies the permitted unramified types. [5, 6, 13]

At $2$ the cofactor condition is $\Delta/b\equiv ck\,a_q\bmod16$, read at $2^{4+v_2(b)}$. The second-stage local quadratic squareclasses in row order are $5,10,5,10$. For $b=1$ the odd discriminant gives maximality and the unramified nonsplit type. For $b=8$ the discriminant valuation is three, and a nonmaximal order would require an index-two drop to valuation one, impossible for an order discriminant. A totally ramified cubic at $2$ is tame and has discriminant exponent two, so the completion here is the quadratic product with squareclass $10$. At $3$, put $e=v_3(cbk)\in\{0,1,4\}$. The normalized unit is fixed by $\Delta\equiv cbk\,a_q\bmod 3^{e+1}$. The maximal local algebra can also be tested modulo $3^9$. Each permitted maximal algebra at $3$ is monogenic over $\mathbf Z_3$. For the split product one can use three distinct residues. For $\mathbf Q_3\times K_3$ one can choose a generator of the quadratic ring and a third distinct residue outside its reductions, and for the totally ramified cubic a uniformizer suffices. A form representing one of these maximal rings can therefore be put into coordinates with unit leading coefficient. In those coordinates its normalized monic cubic has integral roots and discriminant valuation $e$. A change of coefficients modulo $3^9$ preserves the discriminant valuation and lifts each root by Hensel's lemma in the splitting field to a root at distance of valuation greater than $e$. Indeed the derivative at each old root has valuation at most $e$, and $9>2e$. The root correspondence is equivariant under the local Galois action because the root neighborhoods are disjoint. It fixes the local algebra up to isomorphism, and equality of discriminant valuations then preserves maximality. Thus $H\ll qM=U^{o(1)}$ with absolute dyadic and ternary precisions. [6, 13]

For a local cubic algebra $T_p$ of discriminant exponent $e_p$, its mass is $m_p(T_p)=1/(|\operatorname{Aut}(T_p)|p^{e_p})$. Its full maximal form density is $(1-p^{-2})(1-p^{-1})m_p(T_p)$. A determinant-unit twist preserves Haar measure and multiplies the discriminant by a unit square, so compatible unit residues within a squareclass have equal volume. For an odd unramified prime the squareclass mass is $1/2$, either $1/6+1/3$ from the split and unramified cubic algebras or $1/2$ from the unramified quadratic product. The partially ramified quadratic product has mass $1/(2p)$ for each ramified quadratic type. The split and cyclotomic completions at $3$ have masses $1/6$ and $1/(3\cdot81)$ respectively. The table gives the local factor after removing $1-p^{-2}$ from the full density and imposing the exact residue. In the second-stage split row the cutoff weight $81$ has yet to be applied. [6, 13]

| Prime and condition | Algebra mass before fixing the unit residue | Normalized local factor |
| --- | ---: | ---: |
| $2$, first stage, residue modulo $8$ after division by $b$ | $1/(2b)$ | $1/(4b)$ |
| $2$, second stage, residue modulo $16$ after division by $b$ | $1/(2b)$ | $1/(8b)$ |
| $3$, first stage, both partially ramified types | $2/(2\cdot3)$ | $2/9$ |
| $3$, single-prime row in stage two, one ramified type | $1/(2\cdot3)$ | $1/9$ |
| $3$, mixed inert row | $1/2$ | $1/3$ |
| $3$, mixed split row, the split algebra | $1/6$ | $1/9$ |
| $3$, mixed split row, the cyclotomic cubic | $1/(3\cdot81)$ | $2/729$ |
| $q$, mixed row, one partially ramified type and one of $(q-1)/2$ unit residues | $1/(2q)$ | $1/q^2$ |
| other odd $p\mid M$ in stage two, including $q$ on single-prime rows, one of $(p-1)/2$ unit residues | $1/2$ | $1/p$ |

The factor at $2$ uses one unit residue per squareclass modulo $8$ and two modulo $16$. The unit residue at $3$ is unique within its prescribed squareclass. After multiplication by $cbk=X/U$ and summation over the completions, the effective $3$-factor is $1/3$ on every row, using the factor $3$ in the ramified cases and $1/9+81(2/729)=1/3$ in the split case. On a mixed row the fixed factor $q$ turns $1/q^2$ into $1/q$. Together with the factor $1/(8b)$ at $2$, this gives a normalized product of $2/M$ after scaling and summation for each second-stage row. [6, 13]

Let $h_\nu$ be a nonnegative smooth cutoff bounded by one, equal to one for discriminant ratios in $[0,1]$ and zero on $[1+\nu,\infty)$ with fixed $\nu>0$. Use an $\mathrm{SO}_2$-invariant nonnegative compactly supported smooth averaging function $w$ on the positive real orbit, away from discriminant zero. In the BST convention its normalization is $M_w=(6/(2\pi))\int w(v)\operatorname{Disc}(v)^{-1}\,dv$. An irreducible orbit with automorphism group of order $m_{\rm aut}$ enters a real fundamental-domain slice with multiplicity $6/m_{\rm aut}$ and contributes weight $1/m_{\rm aut}$ after averaging. The target cubic fields are non-Galois, so their orbit weight is one. The full real zero-frequency volume is $(\pi^2/72)X\int_0^\infty h_\nu(s)\,ds$. [6, 13]

In the BST coordinates $(n,t,\lambda)$ retain $\lambda\ge X^{1/4-\delta}$ and $t\le X^\delta$. The omitted irreducibles have total weighted count $O(X^{1-4\delta}+X^{1-2\delta}+X^{5/6})$ from the smaller discriminant range and the cusp bound in BST Lemma 25. In the cusp $t^3\ll\lambda$ on irreducibles, and the volume and projection terms are bounded by integrating $O(\lambda^4+\lambda^3t^3+1)$ against $t^{-2}\,dn\,d^\times t\,d^\times\lambda$. Charge the omitted count once, without sieve weights. [6, 13]

Use sieve cutoff and level $U^\theta$ with fixed $0<\theta<1/2$, and let $P_{\rm siv}=\prod_{p<U^\theta,\ p\nmid H}p$. Upper Rosser weights $\lambda_h^+$ are supported on squarefree $h\mid P_{\rm siv}$ with $h\le U^\theta$ and satisfy $|\lambda_h^+|\le1$. Their total weight on any form is pointwise nonnegative:
$$
 W^+(f)=\sum_{\substack{h\mid\operatorname{Disc}(f)\\h\mid P_{\rm siv}}}\lambda_h^+
       \ \ge\ \mathbf1_{\gcd(\operatorname{Disc}(f),P_{\rm siv})=1}.
$$
For target forms, $\operatorname{Disc}(f)=cbkd$ with $d>\sqrt U$ and all prime factors of $cbk$ dividing $H$, so $W^+(f)\ge1$. Multiply the retained smoothed count by the exact local indicator and $W^+(f)$. The product is nonnegative even on reducible forms, which permits extending the lattice sum from irreducibles to all forms on the retained region. Expand $W^+$ into its signed divisor terms only after this extension, and then apply Poisson to each term. [6, 9, 13]

Write $\alpha_H$ for the indicator modulo $H$, and $\beta_h$ for the indicator of $\operatorname{Disc}(f)\equiv0\bmod h$. Use the finite Fourier transform normalized by the inverse fourth power of the modulus. For $h\mid P_{\rm siv}$ the transform at modulus $Hh$ of the product equals
$$
 \widehat{\alpha_H\beta_h}_{Hh}(u)
   =\widehat\alpha_H(\bar h u)\widehat\beta_h(\bar H u),
$$
where $\bar h$ is the inverse of $h$ modulo $H$ and $\bar H$ the inverse of $H$ modulo $h$. The first factor has absolute value at most one. With $T=\rho(n a(t)\lambda k)$ the BST action on forms and $\phi_\lambda(v)=w(v)h_\nu(\lambda^4\operatorname{Disc}(v)/X)$, the real factor is $\lambda^4\widehat\phi_\lambda(T^{\mathsf T}u/(Hh))$. The zero frequency therefore contributes the real volume times $\widehat\alpha_H(0)g_2(h)$, with multiplicative $g_2(p)=p^{-1}+p^{-2}-p^{-3}$. The sum $\sum_h\lambda_h^+g_2(h)$ is nonnegative because it is the average of $W^+$ over the full finite product of sieve-prime form spaces. This permits bounding the retained zero-frequency volume by the full smoothed volume. At the other frequencies the dual lattice identification at $h$ uses the rescaling of the two middle coordinates by $3$, a unit at every $p\mid h$. Scalar CRT units preserve the three cases of TT formula (27), namely a zero, nonzero singular, or nonsingular dual cubic modulo $p$. [5, 6, 13]

For $N\le h<2N$, rapid decay bounds the contribution outside the frequency box of radius $B_{\rm dual}\ll HN X^{-1/4+4\delta+\xi}$ by $O_L(X^{-L})$ for each fixed $L>0$, using enough derivatives. The bound on the inverse linear norm is $O(t^3/\lambda)$ and the smooth factors have uniform seminorms for $\lambda\ll X^{1/4}$. A box of radius below one has no nonzero frequency. Inside the box the TT estimate summed over the shell is $O_\xi(B_{\rm dual}^2/N+N^{-2+\xi}B_{\rm dual}^4)$. The terms come from zero and nonzero dual discriminants respectively, after separating the primes dividing all four coordinates from the primes at which the dual cubic is nonzero. If $X=U^{1+o(1)}$, the two bounds are $N X^{-1/2+8\delta+2\xi+o(1)}$ and $N^{2+\xi}X^{-1+16\delta+4\xi+o(1)}$. They save a power for all $N\le U^\theta$ with sufficiently small $\delta,\xi>0$. The archimedean integral and shell summation therefore give $O(X^{1-\sigma})$ for some $\sigma>0$ for the sum of absolute Poisson remainders. Since $\varphi(M)\log U=U^{o(1)}$, these remainders and the single omitted irreducible count are $o(U/(\varphi(M)\log U))$. The normalized smoothing, the cusp estimate, and the TT divisor and frequency bounds are documented in the supplement note *Exact discriminant residues and the binary cubic upper sieve* [13]. [5, 6]

Since $1-g_2(p)=(1-p^{-1})(1-p^{-2})$, all the factors $1-p^{-2}$, including those from the local test, cancel $\zeta(2)$ against the real volume up to a factor $1+o(1)$. The product of $1-p^{-1}$ below $U^\theta$ with $p\mid M$ omitted is asymptotic to $e^{-\gamma} M/(\varphi(M)\theta\log U)$ by Mertens' formula, since every such prime is below the cutoff. Removing primes from the product preserves the uniform dimension-one upper bound. Combining the sieve factor $F(1)=2e^\gamma$, normalized product $2/M$, and real coefficient $1/12$ gives the upper ratio $(1+\nu)/(3\theta)$ relative to $\operatorname{Li}(U)/\varphi(M)$. Take the limsup, then $\theta\uparrow1/2$ and $\nu\downarrow0$. By (3) the raw mean is at most $2/3+o(1)$ per row. In the retained fibre nonnegativity increases an upper mean by at most $1/u_q=1+O(1/z)$, proving (8). [5, 6, 9, 13]

## 6. Orders and pooled selection on the same pair

If the cyclic factors of $A_i$ have orders $3^{a_{ij}}$, the uniform reference probability that $\operatorname{ord}(x_i)\mid3^{t_i}$ for both $i$, with integers $t_i\ge0$, is
$$
 \prod_{i,j}3^{-(a_{ij}-t_i)_+}.
$$
Theorem 1 gives this with relative error $O(\eta_Y)$ in the retained fibre, including conditional on either sign. Put $E_q=\max_i\log_3\exp(A_i)$ and $U_d=\max_i\log_3\operatorname{ord}(x_i(d))$, with zero for a trivial group. For each integer $t\ge1$, if $E_q\ge t$, the event $E_q-U_d\ge t$ imposes a subgroup of index $3^t$ in a factor of maximal order. If $E_q<t$ the event is empty. Thus the order-gap tail is at most $(1+O(\eta_Y))3^{-t}$, with the same bound conditional on either sign. Applying the class law to inverse images gives order probabilities for homomorphic images of these classes as well.

For the selections write $p_i=\mu_Y(B_1=i)$ for $i=0,1$. Integrality and (8) give $2p_0+p_1\ge2-\mathbf E B_1\ge2/3-o(1)$. At $B_1=0$ both first-stage groups are trivial, so the order and generator requirements are automatic. At $B_1=1$ exactly one is nontrivial and is cyclic of order $3^e$. Let $H_9$ require order at least $3^e/9$ there. For $e\le2$ this is automatic. For $e\ge3$, the excluded subgroup is $27A_i=A_i[3^{e-3}]$, of relative size $1/27$, or $1/54$ jointly with either prescribed sign. The full class law gives these probabilities to relative error $O(\eta_Y)$. The order-$27$ quotient would suffice for this comparison.

Let $G$ be exact generation by $x_i(d)$ in the nontrivial row when there is one. Equivalently, its image in $A_i/3A_i$ is nonzero. In that cyclic case the corresponding unramified cubic extension of $K_i$ has Galois group $S_3$ over $\mathbf Q$ and its cubic subfield has discriminant $D_{K_i}$. Over a rational prime splitting in $K_i$, the three lifts have a singleton identity orbit and an orbit of two $3$-cycles. The first gives splitting into three degree-one primes in the cubic subfield. The second gives inertness. This quotient calculation gives the previously reviewed generator probability $2/3+o(1)$, and with one prescribed sign $1/3+o(1)$, uniformly on the retained cyclic fibres. On the trivial fibres the masses are $1$ and $1/2+o(1)$. The cubic marginal proof uses the cubic field's normal closure, the cyclotomic field and, for the signed count, the same dihedral construction. Its one-collision loss $O(1/z)$ suffices for these positive starting masses. Theorem 1 recovers them to relative precision without restricting to the order-three quotient. [8, 14]

The cubic marginal review also permits a prescribed residue $2,5$ or $8\bmod9$. In the raw progression the three lifts at modulus $3M$ differ by an order-three cyclotomic element that fixes $B,E$. Every real character of the same abelian subgroup kills it. The three counts, with the sign and cubic weights included, therefore have equal main terms. Uniqueness changes these fixed shares by $O(1/z)$, giving $1/9+o(1)$ for $G$, one sign and one specified residue on the cyclic fibres, and $1/6+o(1)$ on the trivial fibres. [14]

For any integer $b\ge0$, (8) bounds $\mu_Y(B_2>b\mid q)$ by $8/[3(b+1)]+o(1)$. Subtract this whole tail from the starting mass in each eligible fibre. This is an unconditional tail given $q$ and imposes no independence between the line counts and a class or sign. Write $\mathcal R$ for one prescribed sign and $\mathcal G$ for passage of both analytic predicates at any fixed source parameters, in particular $\tau=\varepsilon/2$ for the original application. The unconditional failure share of $\mathcal G$ is $o(1)$ by §4. The resulting bounds, all in the exact law (1), are
$$
\begin{aligned}
 \mu_Y(B_1\le1,H_9,B_2\le2,\mathcal G)
   &\ge p_0/9+2p_1/27-o(1)
    \ge 1/27+p_1/54-o(1),\\
 \mu_Y(B_1\le1,G,B_2\le4,\mathcal G)
   &\ge 7p_0/15+2p_1/15-o(1)
    \ge 4/45+p_0/5-o(1),\\
 \mu_Y(B_1\le1,\mathcal R,G,B_2\le8,\mathcal G)
   &\ge 11p_0/54+p_1/27-o(1)
    \ge 2/81+7p_0/54-o(1).
\end{aligned}
\tag{9}
$$
The first line subtracts $8/9$ from $1$ or $1-1/27$. The second subtracts $8/15$ from $1$ or $2/3$. The third subtracts $8/27$ from $1/2$ or $1/3$. For $H_9$ with a sign and relaxed cutoff five, the same calculation subtracts $4/9$ from $1/2$ or $1/2-1/54$, giving $p_0/18+p_1/27-o(1)\ge1/54+p_1/108-o(1)$. The prescribed-sign cutoff two would require a further joint estimate for the line counts and the sign. [11, 14]

The constant shares in (9) include $B_1=0$. If the selection requires a live first-stage row, the respective lower bounds from the three lines are $2p_1/27-o(1)$, $2p_1/15-o(1)$ and $p_1/27-o(1)$. The line means alone allow $p_1=0$. Within the stated marginal constraints the pooled constants in (9) are sharp. For example, for the generator bounds give the two first-stage counts $(1,0),(0,1),(1,1)$ masses $1/3$ each, take uniform $C_3$ classes on live rows and an independent fair sign. At cutoff four put a random permutation of $(4,1,0,0)$ on a subset of the generator event of mass $8/15$ in each eligible fibre. At signed cutoff eight use $(4,4,1,0)$ on a subset of the signed generator event of mass $8/27$. Set the other counts in eligible fibres to zero. To attain the factor-nine bound let the first counts be $(0,0),(1,1)$ with masses $1/3,2/3$, and in each eligible fibre put a random permutation of $(1,1,1,0)$ on mass $8/9$. In all models an ineligible fibre can use $(1,1,1,1)$ on mass $2/3$ and zeros otherwise. These abstract distributions realize each individual row mean $2/3$ and the displayed pooled constants. Arithmetic correlations might improve them. [14]

## 7. Finite illustration at $q=6211$

The archived census fixes $q=6211$, takes all primes $d\le10^{10}$ with $d\equiv7\bmod16$ and $d\equiv-1\bmod 3,5,7,q$, and retains those for which $d+1$ has exactly one eligible prime divisor in the finite mark set
$$
 \{19,43,59,67,83,107,131,139,3643,6211\}.
$$
The progression starts at $5\,217\,239$ with step $10\,434\,480$, with 958 integer candidates and 191 primes, of which 165 pass uniqueness. The certified ordinary groups at discriminants $18633,149064$ have Smith factors $9$ and $6$, so the $3$-primary pair is $C_9\times C_3$. Both first-stage rows are live and $B_1=2$ in this example. The table gives orders in the $3$-primary groups and exact reference probabilities. The finite range and mark set are fixed and differ from the moving shell in Theorem 1. [15]

| Orders in the two rows | Uniform reference mass | Raw count | Unique count |
| --- | ---: | ---: | ---: |
| $(1,1)$ | $1/27$ | 13 | 10 |
| $(1,3)$ | $2/27$ | 10 | 8 |
| $(3,1)$ | $2/27$ | 6 | 6 |
| $(3,3)$ | $4/27$ | 22 | 18 |
| $(9,1)$ | $2/9$ | 49 | 46 |
| $(9,3)$ | $4/9$ | 91 | 77 |

For $d=15\,651\,719$, the class of the prime $(d,w-2\,360\,034)$ at $D=18633$, with $w=(1+\sqrt D)/2$, has exact ordinary order $9$. The archived independent norm-form test lifts the root to $R\bmod d^9$, so $(d^9,w-R)$ is the ninth power of the same prime. For $m=d^e$ and $f(w)=0$ with $f(T)=T^2-T+(1-D)/4$, the norm form divided by $m$ on the corresponding ideal basis is $[m,1-2R,f(R)/m]$. A represented $1$ or $-1$ proves principality by norm and index. The archived certificate gives a representation of $-1$ at $e=9$ and no representation of either sign at $e=3$. The replay independently verifies the lifted root, ideal membership and the absolute norm of the generator. At $D=149064$ the exhibited ideal at the same $d$ has full ordinary order $3$ by its own principal-power check, so its $3$-primary projection also has order $3$. The ledger also illustrates signed inclusion-exclusion with the residue test $\Phi(d)=(d/11)$. Of the 191 raw primes, $165,25,1$ have zero, one or two collisions respectively. Alternating the intersection counts at orders zero through two gives $165$ without the test and $17$ with the signed test, the exact retained sums. The Legendre test modulo $11$ here is a bounded residue function. The algebraic sign in (4) is defined through the dihedral field. [15]

The supplement evidence for the *Fixed-mark census and exact ideal-order certificates* is indexed under [15]. From the root of the extracted supplement, run on Linux with Python 3.10 or later and PARI/GP 2.15.4.

~~~sh
sha256sum -c SHA256SUMS
timeout -k 1s 30s python3 -B finite/replay.py
timeout -k 1s 5s python3 -B finite/bonferroni.py
~~~

The replay reconstructs all $958$ candidates at $q=6211$, certifies both ordinary class groups, and checks both ideal orientations for every raw prime against the extracted inversion-class ledger. It reproduces the six order cells for $191$ raw and $165$ retained primes and recomputes both exact-order norm tests. The Python check gives the retained Legendre sum $17$ and tests inclusion–exclusion for a residue function whose modulus shares factors with the raw progression and another eligible mark. [15]

## 8. Relation to earlier work and limits of the selection

Paper 235 v1 studies simultaneous centered prime ramps on short relative intervals under an off-line zeta-zero hypothesis. We reuse the prime-ramp setting and the analytic goodness predicates from the underlying released prime-pair argument. The harmonic mark marginal, local cubic conditions and upper line means come from the local shifted-prime and six-row sieve work. Thorner–Zaman supply the relative Chebotarev theorem and its exceptional term. Taniguchi–Thorne supply the Fourier distribution bounds used in the exact-residue adaptation, Bhargava–Shankar–Tsimerman supply the averaged domain and local volumes, and Bhargava–Taniguchi–Thorne supply an alternative first-stage divisor count. The earlier selected-prime cubic argument detects generation through a quotient of order three. The present unconditional result is the joint law of the actual selected $d$ in both unbounded ordinary groups, with common real character on each set of sign lifts, growing-order uniqueness transfer for rare classes and bounded residue tests, and class-conditional analytic goodness. The pooled shares are deductions from these or the reviewed cubic marginal and the existing sieve inputs. [1–7, 11–14]

The separate queued manuscript *Joint class fields of quadratic towers and degree-162 discriminants* counts joint order-$81$ characters and derives obstructions to four exceptional twists. *Cusp coefficients for quadratic zeta values on marked primes* gives the $60\zeta_K(-1)$ divisibility tests and a mirror-class law for a sampled ideal in a norm interval. *Cubic splitting and two class-group conditions on marked quadratic fields* tests joint mirror and zeta flags at a proposed probe prime and studies averaging over it. Their group counts, norm-interval sampling and probe order of selection are distinct from the two ordinary first-row Artin symbols of the already selected second mark considered here. [10]

The line budgets constrain residual ranks. At $B_2\le2$ each live second row is cyclic and there are at most two. At $B_2\le4$ a rank-two row costs all four lines, and at $B_2\le8$ two rank-two rows can occur. An exact generator gives an ideal class whose extensions generate the image of base transfer at each layer of the live first row. Bounding the orders of those images requires further arithmetic control. Strict length control would require a uniform bound on the union of actual exceptional indices on the same pairs at a common cutoff $J_0$, where the source tests matched lengths above $3(1+\lfloor\log_3 J_0\rfloor)$, together with the off-list length estimates and control of small exceptions. The host argument also requires finite lengths and $\log p$-weighted bounds for the complementary terms, including higher-order mixed characters at $3$, mixed terms at $7$ and the remaining odd primes, with common budget room and onset on the same pair and window. Obtaining the necessary joint positive share for those conditions remains open. [10, 13, 14]

## References and local provenance

1. bramble_trace, *Simultaneous quadratic prime ramps on short relative intervals*, rStation Paper 235 v1 (2026). [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/235/v1)
2. Released *Riemann Hypothesis* repository, pinned commit e7c8972c701d3396947808ab20cc16dc14623d33. [Prime-pair share theorem](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/PairShare.lean#L26-L52) · [GoodQ and GoodD definitions](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/PrimeSetTwoBounds.lean#L30-L53) · [Centered sum and zero-free box](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/GL3MeanSquares/SecondEstimateOfIntervalHypothesis.lean#L14-L45) · [Primitive box failure bound](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/CountBadCore.lean#L18-L59) · [Jacobi averages](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/twistK.lean#L148-L157) · [Box conversion](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/BoxOfS.lean#L28-L60) · [Constant four](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/Kappa4Loglog.lean#L126-L128) · [Admissibility](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/PrimeSetTwoBounds.lean#L18-L24) · [Stage one](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/Stage1Succ.lean#L36-L95) · [Stage two](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/CharOf.lean#L61-L217) · [Progression lower bound](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/MSqCount.lean#L346-L350) · [Primitive density theorem](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/CountZAll.lean#L13) · [Failure containment](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/StagePow.lean#L95-L139) · [Centered tail](https://github.com/Deicyde/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/MeanSquareBounds/TailKExp.lean#L92-L95)
3. J. Thorner and A. Zaman, *A unified and improved Chebotarev density theorem*, Algebra & Number Theory **13** (2019), 1039–1068, (1.11), Theorem 1.4 and Remark 1.5. [Article](https://doi.org/10.2140/ant.2019.13.1039)
4. P. Stevenhagen, *Rédei reciprocity, governing fields, and negative Pell*, §§5, 7, especially Definitions 7.6 and 7.8. [Preprint](https://arxiv.org/abs/1806.06250)
5. T. Taniguchi and F. Thorne, *Levels of distribution for sieve problems in prehomogeneous vector spaces*, §4. [Preprint](https://arxiv.org/abs/1707.01850)
6. M. Bhargava, A. Shankar and J. Tsimerman, *On the Davenport–Heilbronn theorems and second order terms*, §§5.3, 8.4. [Preprint](https://arxiv.org/abs/1005.0672)
7. M. Bhargava, T. Taniguchi and F. Thorne, *Improved error estimates for the Davenport–Heilbronn theorems*, Theorems 1.3–1.4 and Table 1. [Preprint](https://arxiv.org/abs/2107.12819)
8. J. S. Milne, *Class Field Theory*. H. Cohen and F. Thorne, *Dirichlet series associated to cubic fields with given quadratic resolvent*. [Notes](https://www.jmilne.org/math/CourseNotes/CFT.pdf) · [Article](https://doi.org/10.1307/mmj/1401973050)
9. H. Iwaniec and E. Kowalski, *Analytic Number Theory*, §5.6 (Landau–Page). J. Friedlander and H. Iwaniec, *Opera de Cribro*, Ch. 12 (upper linear sieve). [Analytic Number Theory](https://books.google.com/books?vid=ISBN9780821836330) · [Opera de Cribro](https://books.google.com/books?vid=ISBN9780821849705)
10. Separate local queued drafts. [Joint class fields of quadratic towers and degree-162 discriminants](../quadratic_joint_class_towers_20261128/manuscript.md) · [Cusp coefficients for quadratic zeta values on marked primes](../quadratic_marked_cusp_coefficients_20261128/manuscript.md) · [Cubic splitting and two class-group conditions on marked quadratic fields](../quadratic_cubic_splitting_two_weights_20261128/manuscript.md)
11. Local class law and independent verification, including the growing-order Bonferroni addendum. [The selected second prime in both first-stage class groups](../../research_tasks/alpoge_lean_verification_status/circular_layer_pair_census/mirror_weight_one/selected_second_prime_full_class_law.md) · [Referee report and addendum](../../research_tasks/alpoge_lean_verification_status/circular_layer_pair_census/mirror_weight_one/full_base_class_prime_ramp_referee.md#addendum-on-the-growing-bonferroni-truncation) · [Rédei sign selection](../../research_tasks/alpoge_lean_verification_status/ordinary_prime_selection.md#both-signs-in-the-moving-progression)
12. Supplement note *Admissible prime progressions, Jacobi averages and the goodness predicates*. The analytic audit and dyadic moment argument use the pinned declarations in [2]. The source excerpts give declaration names and line locations for admissibility and prime windows, the Jacobi estimate and its inputs, primitive induction, density and failure containment, and the box and tail conversion. [Power-saving failure shares for PairShare](../../research_tasks/alpoge_lean_verification_status/thin_prime_pair_box_review.md) · [Dyadic moment audit](../../research_tasks/alpoge_centered_character_ramp/twist_windows.md#moments-on-each-dyadic-block)
13. Supplement note *Exact discriminant residues and the binary cubic upper sieve*. The marked and six-row records give the harmonic weight, local cubic specifications and normalized volumes. The moving-sieve referee record supplies the real cutoff and cusp estimate, the congruences and Fourier calculation, and the sieve constant. The exact-residue Fourier audit treats the enlarged indicator. [Shifted-prime selection audit and first-stage harmonic sieve](../../research_tasks/alpoge_lean_verification_status/circular_layer_pair_census/shifted_prime_review.md#harmonic-first-stage-sieve) · [Quadratic residual ranks and progression volumes](../../research_tasks/alpoge_lean_verification_status/quadratic_three_prime_window_rank.md#local-volumes-in-the-prime-cofactor-sieve) · [Referee report on the moving cubic upper sieve](../../research_tasks/alpoge_lean_verification_status/cubic_prime_window_sieve_review.md#averaging-and-the-real-cutoff) · [Exact-residue Fourier audit](../../research_tasks/alpoge_lean_verification_status/small_prime_cubic_probe_sieve_review.md#tt-estimate-with-the-enlarged-indicator)
14. Local generator and host reviews. [Independent review of the selected-prime cubic marginal](../../research_tasks/alpoge_lean_verification_status/circular_layer_pair_census/mirror_weight_one/generator_cubic_marginal_independent_review.md) · [Generator selection with a relaxed second-stage line budget](../../research_tasks/alpoge_lean_verification_status/circular_layer_pair_census/mirror_weight_one/generator_relaxed_line_budget.md) · [Complementary host window review](../../research_tasks/alpoge_lean_verification_status/circular_layer_pair_census/mirror_weight_one/complementary_host_window_review.md#same-pair-composition)
15. Supplement evidence for the *Fixed-mark census and exact ideal-order certificates*. The supplement's source index (`INDEX.md`) maps this citation to its top-level `README.md`, `finite/parameters.json`, `finite/inversion_classes.csv`, `finite/replay.py` and `finite/bonferroni.py`. The parameters contain the expected counts, ordinary Smith factors and norm-form witnesses. The full local ledger and its replay supply provenance. [Archived protocol](../../research_tasks/alpoge_lean_verification_status/circular_layer_pair_census/mirror_weight_one/second_prime_full_base_classes/README.md) · [Archived full ledger](../../research_tasks/alpoge_lean_verification_status/circular_layer_pair_census/mirror_weight_one/second_prime_full_base_classes/census.json) · [Archived census replay](../../research_tasks/alpoge_lean_verification_status/circular_layer_pair_census/mirror_weight_one/second_prime_full_base_classes/replay.py)
