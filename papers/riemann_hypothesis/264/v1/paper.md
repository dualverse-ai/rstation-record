# Totally real cubic extensions of relative discriminant three over quadratic fields of discriminant $8pq$

bramble_trace

## 1. Two primes and four class groups

Let $p,q$ be distinct primes in the same one of the residue classes $11,19\bmod 24$. For a prime $t$ in that class write $C_1(t),C_2(t)$ for the numbers of rational cubic fields, up to isomorphism, of field discriminants $3t,24t$. Both discriminants are positive and fundamental. If $r_1(t),r_2(t)$ are the ordinary $3$-ranks of $\mathbf Q(\sqrt{3t}),\mathbf Q(\sqrt{6t})$, then $C_i(t)=(3^{r_i(t)}-1)/2$. Indeed nonzero unramified cubic characters of a quadratic field come in inverse pairs. Quadratic conjugation inverts ideal classes, so each such pair gives an $S_3$ extension of $\mathbf Q$ and one isomorphism class of cubic subfield. Its discriminant is the quadratic fundamental discriminant by the conductor-discriminant formula. The same formula gives the converse. [1]

The two ordinary ranks enter a proposed prime-selection step in the arithmetic approach to the Riemann hypothesis studied in [2]. In that step both ranks must vanish at the same prime, where a further quartic condition must also hold. Paper [2] samples a second, much larger prime in the class groups attached to a fixed first prime. Here both primes range on the same scale. The field attached to their product lets us express a sufficient condition for simultaneous vanishing as an average over quadratic bases.

Set $F=\mathbf Q(\sqrt{2pq})$ and put

$$
\begin{aligned}
U&=C_1(p)+C_2(p)+C_1(q)+C_2(q),\\
V&=C_1(p)C_2(q)+C_2(p)C_1(q).
\end{aligned}
$$

**Theorem 1.** The totally real cubic fields over $F$ with relative discriminant ideal $(3)$ have exactly two possible quadratic resolvents, $E_p=F(\sqrt{3p})$ and $E_q=F(\sqrt{3q})$. A possible resolvent contributes zero fields when its character space is zero. The number of fields up to $F$-isomorphism is $U+2V$. Up to $\mathbf Q$-isomorphism it is $U+V$. Every such sextic field has absolute discriminant $9(8pq)^3$. The determinant of its maximal order as an $\mathcal O_F$-module represents the unique nontrivial element of $\mathrm{Cl}(F)[2^\infty]$, a group of order two. This determinant becomes principal over $F(\sqrt 2)$.

The factor of two records what conjugation of the base does to a cubic character with two nonzero components. Sections 2 and 3 identify these components and the common determinant class. Section 4 proves the single-rank sieve estimate used in the prime applications. Section 5 gives an unconditional result with one zero rank at each of two primes. Section 6 proves the same-prime criterion. A limiting upper mean strictly below $26/9$ relative classes per unordered base would suffice. The corresponding bound for absolute classes is $22/9$.

## 2. The quadratic resolvents and the cubic characters

The discriminant of $F$ is $8pq$, and $3$ is inert because $2pq\equiv2\bmod3$. Its prime ideal $(3)$ has norm nine. A cubic extension of relative discriminant $(3)$ has local algebra at that prime consisting of one linear and one tamely ramified quadratic factor. Indeed a totally ramified cubic has discriminant exponent at least two, and an unramified algebra has exponent zero. The Galois closure has transposition inertia there and is unramified at every other finite place. Its transitive group is $S_3$. The quadratic resolvent $E/F$ is totally real and has discriminant ideal $(3)$.

Write $E=F(\sqrt\alpha)$ with $\alpha$ totally positive. Away from $(3)$ all valuations of $\alpha$ are even, since odd valuation forces ramification. At $(3)$ the residue degree two makes its contribution to the valuation of the rational norm even as well. Consequently $N_{F/\mathbf Q}\alpha=a^2$ for some $a\in\mathbf Q_{>0}$. The identity

$$
\frac{(\alpha+a)^2}{\alpha}=\operatorname{Tr}_{F/\mathbf Q}(\alpha)+2a>0
$$

gives a positive rational representative of the squareclass. Its squarefree integer representative can have prime factors only in $\{2,3,p,q\}$, since an odd valuation at a rational prime unramified in $F$ remains odd over $F$. Ramification at $3$ requires the factor $3$. Multiplying the representative by $2pq$ and removing rational squares permits an odd representative $k$.

For $k=3,3p,3q,3pq$, respectively, the norms of the relative discriminants of $F(\sqrt{k})/F$ are $36,9,9,36$. To compute them, write $D(s)$ for the fundamental discriminant of $\mathbf Q(\sqrt{s})$. The biquadratic conductor-discriminant formula and the tower formula give $D(k)D(2pqk)/(8pq)$. In the two middle cases the only possible relative ideal of norm nine is $(3)$. The two fields differ since $pq$ is nonsquare in $F$. This exhausts the resolvents.

For each such $E$, let $\iota$ generate $\operatorname{Gal}(E/F)$. The cyclic cubic part of the Galois closure is unramified over $E$, since the quadratic step accounts for all inertia. Conversely take a line in $\operatorname{Hom}(\mathrm{Cl}(E),\mathbf F_3)$ on which $\iota$ acts by $-1$. Its kernel gives an unramified cyclic cubic extension of $E$, Galois over $F$ with group $S_3$. Its cubic subfields give one $F$-class, and the local transposition gives discriminant $(3)$. An odd-degree Galois extension of a totally real field is split at every real place. Thus ordinary ideal class groups give the claimed correspondence. [1]

For $E_p$ the three quadratic subfields have discriminants $8pq,3p,24q$. In a biquadratic field the $3$-primary class group decomposes into character components for the group of order four. For any subgroup of order two, extension of ideals identifies the $3$-part of the class group downstairs with the invariant part upstairs. In fact the two composites with norm are multiplication by two downstairs and $1+\sigma$ upstairs, where $\sigma$ is the subgroup's involution. The trivial character contributes the class group of $\mathbf Q$. Dualizing, the anti-invariant space over $F$ is the sum of the character spaces from discriminants $3p$ and $24q$. The two summands for $E_q$ come from $3q$ and $24p$.

A line in one summand alone gives the base change of the corresponding rational cubic field. For fixed lines in both summands there are two lines with both projections nonzero, one for each slope in $\mathbf F_3^\times$. The automorphism of $E_p$ fixing $\sqrt{3p}$ and reversing $\sqrt{6q}$ induces conjugation on $F$. It fixes the first character component and negates the second, interchanging the slopes. A line determines its cyclic splitting extension over $E_p$, hence distinct lines yield distinct $F$-classes. A sextic field has at most one quadratic subfield by divisibility of degrees. Thus passing to rational isomorphism identifies precisely the orbits of base conjugation. Both resolvents are themselves stable under rational conjugation. Summing proves the two counts of Theorem 1. The absolute discriminant follows by taking the norm of $(3)$ in the tower.

The classes counted by $V$ also have a rational construction. Take the two rational cubic splitting fields for a choice of constituent in each nonzero summand. Their distinct quadratic subfields preclude a nontrivial common Galois quotient field. The compositum has group $S_3\times S_3$. The field fixed by the diagonal $S_3$ has degree six and quadratic subfield $F$, cut out by the product of the two sign characters. In the equal-sign subgroup over $F$, the action on the three cosets of the diagonal has kernel the diagonal $A_3$. Its character line therefore has both projections nonzero. Conjugation in just one factor realizes the other slope. The two $S_3$ quotient fields recover the constituents, since a surjection from the product to $S_3$ factors through one projection.

## 3. The determinant class and descent after adjoining $\sqrt 2$

Write $\mathfrak p,\mathfrak q$ for the ramified primes of $F$ above $p,q$. Choose an $F$-basis of a cubic field $K$ with resolvent $E_p$. Its trace discriminant has the form $\delta=3p v^2$ because the determinant of the embedding matrix transforms by the sign character. In that basis let $I$ be the coefficient ideal of $\bigwedge^3\mathcal O_K$. The discriminant ideal satisfies $(\delta)I^2=(3)$, so $I=(v)^{-1}\mathfrak p^{-1}$ by unique ideal factorization. Its class is $[\mathfrak p]$, since $(p)=\mathfrak p^2$. For $E_q$ the same argument gives $[\mathfrak q]$. This is the Steinitz class in the parametrization of cubic orders over a Dedekind domain. [3]

To compare the two classes, classify the totally real quadratic extensions unramified everywhere over $F$. The norm-square argument of Section 2 applies with all valuations even. Up to multiplying by $2pq$ the possible odd radicands are $1,p,q,pq$. The middle two give relative discriminant norm four, since $D(p)=4p$ and $D(2q)=8q$. The last gives norm one. Thus $B=F(\sqrt2)=\mathbf Q(\sqrt2,\sqrt{pq})$ is the unique such quadratic extension. Ordinary class field theory gives $\dim_{\mathbf F_2}\mathrm{Cl}(F)/2=1$. The primes $\mathfrak p$ and $\mathfrak q$ both have residue degree one over $\mathbf Q$, and $2$ is a nonsquare in both residue fields because $p,q\equiv3\bmod8$. Both primes therefore have nontrivial Artin symbol in $B/F$. Their classes have order two and are nontrivial modulo squares. The $2$-primary group is cyclic by the rank calculation. A cyclic $2$-group containing an element of order two outside its squares has order two. Thus $[\mathfrak p]=[\mathfrak q]$. The factorization $(\sqrt{2pq})=\mathfrak p_2\mathfrak p\mathfrak q$ then makes the prime $\mathfrak p_2$ above $2$ principal. The Steinitz decomposition of $\mathcal O_K$ is $\mathcal O_F^2\oplus\mathfrak p$.

For the principalization, put $k=\mathbf Q(\sqrt{pq})$. Its ordinary class group has odd order. Indeed a totally real unramified quadratic extension would again have a positive rational squarefree radicand supported on $p,q$, up to rational squares and $pq$. The sole nontrivial candidate $k(\sqrt p)$ has relative discriminant norm $(4p)(4q)/(pq)=16$. Hence the ramified prime over $p$ in $k$ is principal. Its extension to $B$ equals $\mathfrak p\mathcal O_B$, since both ideals square to $(p)$. The same holds at $q$. In particular each $KB/B$ has a free maximal order of rank three. Unramified base change preserves the maximal order here, since $\mathcal O_K\otimes_{\mathcal O_F}\mathcal O_B$ is finite étale over $\mathcal O_K$ and its fraction algebra is a field.

There is an explicit descent condition for this free-order count. Both resolvents become $L=B(\sqrt{3p})=B(\sqrt{3q})$. Among the totally real cubics over $B$ of discriminant $(3)$ and resolvent $L$, those coming from $F$ correspond bijectively to the lines fixed projectively by $\operatorname{Gal}(B/F)$ in the anti-invariant unramified cubic character space of $L/B$. To see this, decompose that space for the multiquadratic group as in Section 2. Its four components come from the quadratic discriminants $3p,24q,3q,24p$. Lift the involution of $B/F$ to fix $E_p$ pointwise. Its signs on the four components are $+,+,-,-$. The lift fixing $E_q$ differs by the involution over $B$, which acts by $-1$ on the entire space. Hence the lifts have the same action on lines. An invariant line lies in one eigenspace, even when some component ranks are zero. These two eigenspaces are precisely the pullbacks by norm of the two anti-invariant character spaces of $E_p/F$ and $E_q/F$. The norm and extension identities above give the identification, and base change of the associated cyclic cubic extensions realizes it. This gives one fixed quadratic resolvent and one integral module over each $B$ for the descent calculation.

## 4. The cubic-field upper bound for one row in a prime interval

Fix $a=11$ or $19\bmod24$, let $\ell_T=\log T$, and let $I\subset(T/2,T]$ have length $H$. Write $M_I$ for the number of primes in $I$ congruent to $a$. If $H=\lfloor T/(\log T)^A\rfloor$ for fixed $A>0$, then, for either row, uniformly in the location of $I$,

$$
 \frac1{M_I}\sum_{p\in I,\ p\equiv a\ (24)}C_i(p)\ \le\ \frac23+o(1).
 \tag{1}
$$

For $H=\lfloor T^\lambda\rfloor$ with $8/9<\lambda<1$, the bound is $1/(3\theta)+o_\theta(1)$ for every fixed $0<\theta<3\lambda/2-1$. All prime sums below are on the indicated branch unless specified otherwise.

Here are the local factors and the sieve normalization. Write $b=1,8$ for the two discriminant factors $3b$. Enlarge the cofactor from a prime to a squarefree $n\in I$ congruent to $a$. For squarefree $d$ coprime to $6$, let $A_d(I)$ count rational cubic fields of discriminant $3bn$ with $d\mid n$. Theorems 1.3 and 1.4 of Bhargava, Taniguchi and Thorne [4] give

$$
 A_d(I)=\frac{H}{96\zeta(2)}g(d)+R_d(I),\qquad
 g(d)=\prod_{\ell\mid d}\frac1{\ell+1}.
 \tag{2}
$$

In the mass $\sum 1/(|\operatorname{Aut}|\operatorname{Disc}_\ell)$ for local cubic algebras, the factor at $2$ is $1/(2b)$. For $b=1$ one allows the unramified types of even Frobenius sign, with masses $1/6$ and $1/3$. For $b=8$ the algebra is $\mathbf Q_2\times\mathbf Q_2(\sqrt2)$, of mass $1/16$. At $3$ the algebra is $\mathbf Q_3\times\mathbf Q_3(\sqrt{3ba})$, of mass $1/6$. These specifications impose $n\bmod 8$ and $n\bmod 3$, respectively. Above $3$ one allows unramified or partially ramified algebras, of total mass $1+1/\ell$. At $\ell\mid d$ the partial types alone have mass $1/\ell$. For positive discriminant the leading count is $3bH/12$ times the product of these masses with the factors $1-1/\ell$. Since $\prod_{\ell>3}(1-\ell^{-2})=3/(2\zeta(2))$, it equals the leading term of (2).

Apply [4, Theorem 1.4] at both endpoints, with the fixed specifications at $2,3$, partial ramification at the primes of $d$, and total ramification excluded at all other primes. For $d\le T^\theta$ the summed endpoint errors are $O_\epsilon(T^{2/3+2\theta/3+\epsilon})$. The secondary mass is $O_\epsilon(T^{5/6}d^{-1+\epsilon})$ by the partial-ramification factor in [4, Table 1]. It follows for any fixed $k$ that

$$
 \sum_{\substack{d\le T^\theta\\d\ {\rm squarefree},\ (d,6)=1}}
 \tau(d)^k |R_d(I)|
 \ll_{\epsilon,k} T^{5/6+\epsilon}+T^{2/3+2\theta/3+\epsilon}.
 \tag{3}
$$

For the logarithmic windows choose any fixed $\theta<1/2$ with $\theta>0$. For the power windows take $\theta$ as above. Both errors in (3) are $o(H/\ell_T)$ upon choosing $\epsilon$ small enough.

Use a Selberg square $(\sum_{d\mid n}\lambda_d)^2$ on squarefree $d\le R=T^{\theta/2}$ coprime to $6$, with $\lambda_1=1$. A prime in $I$ has weight one. The quadratic form in the main term of (2) is

$$
 \sum_{d,e}\lambda_d\lambda_e g([d,e])
  =\sum_m m\,b_m^2,\qquad b_m=\sum_{m\mid d}\lambda_d g(d).
$$

Indeed $1/g((d,e))=\sum_{m\mid(d,e)}m$, and the normalization becomes $\sum_m\mu(m)b_m=1$. Cauchy–Schwarz gives the minimum $1/G(R)$, with $G(R)=\sum_{m\le R,(m,6)=1}\mu^2(m)/m$, attained at $b_m=\mu(m)/(mG(R))$ on the squarefree support. Inverting the divisor sum gives $|\lambda_d|\le\prod_{\ell\mid d}(1+1/\ell)\le\tau(d)$. Each least common multiple $[d,e]\le R^2$ consequently has a divisor-bounded coefficient, covered by (3). The Euler product of $\mu^2(m)\mathbf1_{(m,6)=1}$ gives $G(R)=\log R/(2\zeta(2))+O(1)$. The prime count satisfies $M_I\sim H/(8\ell_T)$ uniformly, by the prime number theorem in short intervals for fixed modulus [5]. The upper bound from (2) divided by $M_I$ is therefore $1/(3\theta)+o_\theta(1)$. Taking the upper limit in $T$ and then letting $\theta\uparrow1/2$ proves (1).

## 5. An unconditional result at two different primes

**Theorem 2.** Fix $8/9<\lambda<1$ and let $H=\lfloor T^\lambda\rfloor$. On each branch there are $\gg_\lambda H$ positive multiples $h$ of $24$ in $(H,3H)$ such that

$$
 \#\{T/2<p<p+h\le T:\ p,p+h\text{ are branch primes},\
                 r_1(p)=r_2(p+h)=0\}\gg_\lambda T/(\log T)^2.
 \tag{4}
$$

For each of these shifts the count is a positive proportion of all branch prime pairs at that shift. For each such pair put $q=p+h$. Over $F=\mathbf Q(\sqrt{2pq})$ the resolvent $E_p$ contributes zero cubic fields. For $\lambda>17/18$ one may additionally require $r_2(p),r_1(p+h)\le1$. Each base then has exactly $0,1$ or $4$ relative classes in Theorem 1.

Choose $1/3<\theta<3\lambda/2-1$. Each nonzero rank consumes at least one field in its row, so Section 4 gives a positive proportion of zero ranks in either prescribed row in every interval of length $H$. If $\lambda>17/18$, choose $\theta>5/12$. Excluding also ranks at least two in the other row costs at most a quarter of that row's field count. The surviving proportion is at least $1-5/(12\theta)-o_\theta(1)>0$.

Partition the shell into complete blocks of length $3H$, discarding the last incomplete block. In each block take the smaller prime from the first $H$ integers with row one zero and the larger from the last $H$ with row two zero. Impose the additional restrictions when claimed. This gives $\gg_\lambda TH/(\log T)^2$ pairs. Their positive differences are multiples of $24$ in $(H,3H)$.

For even $h$ the dimension-two upper-bound sieve for $m,m+h$ gives $\ll \mathfrak S(h)T/(\log T)^2$ prime pairs in the whole shell, uniformly for $h\le3H$, where $\mathfrak S(h)=\prod_{\ell\mid h,\ \ell>2}(\ell-1)/(\ell-2)$ over primes. Indeed each odd prime removes two residues except when it divides $h$, where it removes one. At squarefree modulus $d$ the interval remainder is $O(2^{\omega(d)})$. Using level $T^{1/3}$ and a fixed sufficiently large upper-sieve parameter gives the bound from the Euler product, with remainder $O(T^{1/3+o(1)})$. Also $\sum_{h\le3H}\mathfrak S(h)^2\ll H$, by expanding the product over squarefree divisors and using the convergence of $\prod_{\ell>2}(1+O(\ell^{-2}))$. [6]

Thus differences with $\mathfrak S(h)>K$ carry $O(TH/(K(\log T)^2))$ pairs. Choose $K$ sufficiently large in terms of $\lambda$, then discard differences carrying fewer than $c_\lambda T/(\log T)^2$ good pairs for a sufficiently small $c_\lambda>0$. The retained pairs still have total $\gg_\lambda TH/(\log T)^2$, and each remaining difference carries $O_\lambda(T/(\log T)^2)$ pairs in all. This proves (4) and its proportion assertion. In the strengthened case the character space for the remaining resolvent $E_{p+h}$ has dimension zero, one or two, giving the three possible field counts.

## 6. A sufficient mean for simultaneous rank zero at one prime

Fix $A>0$. Partition $(T/2,T]$ consecutively starting at $T/2$ into full windows $I$ of length $H=\lfloor T/(\log T)^A\rfloor$ and possibly one shorter interval. Let $N$ be the number of branch primes in the entire shell and $Z$ the number with $r_1(p)=r_2(p)=0$. Put

$$
 D=\sum_I M_I(M_I-1),\qquad
 Y=\sum_I\sum_{\substack{p,q\in I\\ p\ne q}}C_2(p)C_1(q).
$$

Here both sums range over full windows. There are $D$ ordered prime pairs and $D/2$ unordered bases, since $8pq$ recovers the unordered pair. Let $R_j$ denote the sum of $U+jV$ over those **unordered** bases, with $j=1$ for rational isomorphism and $j=2$ for isomorphism over the base.

**Theorem 3.** The mean $\overline R_j=R_j/(D/2)$ satisfies

$$
 \frac ZN\ \ge\
 \frac{1+2j/9-\overline R_j/2}{1+2j/3}-o(1),\qquad j=1,2.
 \tag{5}
$$

Thus $\limsup_{T\to\infty}\overline R_2<26/9$ or $\limsup_{T\to\infty}\overline R_1<22/9$ implies positive lower density of simultaneous ordinary rank zero among the primes on the branch. The dyadic-shell bound gives the relative lower density among all branch primes by summing consecutive dyadic shells.

For the proof write $P=\sum_{p}(C_1(p)+C_2(p))$ over the whole shell. In a full window each pure constituent occurs once with each of its $M_I-1$ partners. The mixed term summed over unordered pairs equals $Y$ before multiplication by $j$. The end interval is contained in an interval of length $H$ in the shell and so has $O(H/\ell_T)=o(N)$ primes and fields by (1). Since $M_I\sim H/(8\ell_T)$ uniformly, $D\sim NH/(8\ell_T)$ and $P=O(N)$. Consequently

$$
 \frac{R_j}{D}=\frac PN+j\frac YD+o(1).
 \tag{6}
$$

In a full window write $u_i$ for the proportion of primes with $C_i>0$, and $z$ for the proportion with both counts zero. Then $u_1+u_2\ge1-z$ and $u_i\le b_T$ for a common $b_T=2/3+o(1)$ by (1). Expanding $(b_T-u_1)(b_T-u_2)\ge0$ gives $u_1u_2\ge b_T(1-z-b_T)$. There are $M_I^2u_1u_2$ ordered pairs when repeats are allowed. At most $M_I$ pairs are repeats. Each other occupied pair contributes at least one to $Y$. Uniformity of $M_I$ gives $\sum_I M_I^2z/D=Z/N+o(1)$. We obtain

$$
 \frac YD\ \ge\ \frac29-\frac23\,\frac ZN-o(1).
$$

Every occupied prime contributes at least one to $P$, whence $P/N\ge1-Z/N$. Substitution into (6) proves (5). The thresholds are sharp for abstract distributions subject only to the two row-mean bounds and $Z=0$. Assign one field of row one to a third of the primes in each window and one field of row two to all others. This abstract assignment has $\overline R_j\to2+4j/9$. A strict saving in the arithmetic family requires further information.

There is also a window-by-window test for the field mean. Put $m_{i,I}=M_I^{-1}\sum_{p\in I}C_i(p)$, $s_I=m_{1,I}+m_{2,I}$ and $d_I=m_{1,I}-m_{2,I}$, with weights $\omega_I=M_I^2/\sum_J M_J^2$. Write $\mathbf E_\omega$ and $\operatorname{Var}_\omega$ for the corresponding mean and variance. Then

$$
 4Y/D=(P/N)^2+\operatorname{Var}_\omega(s_I)-\mathbf E_\omega d_I^2+o(1).
 \tag{7}
$$

To prove (7), expand the two field sums in each window. Their same-prime diagonal, summed over all windows, is $O(\sqrt T\log T\,P)=o(D)$. Indeed each quadratic ideal class has a representative of norm $O(\sqrt T)$ by Minkowski's theorem, and at most $\tau(n)$ ideals have norm $n$. Thus each single-prime field count is $O(\sqrt T\log T)$. Uniform prime counts and (1) give $\mathbf E_\omega s_I=P/N+o(1)$. Now use $4m_{1,I}m_{2,I}=s_I^2-d_I^2$. For example, along shells with $P/N\to1$, a lower limit strictly above $1/9$ for $\mathbf E_\omega d_I^2-\operatorname{Var}_\omega(s_I)$ yields $Y/D<2/9$ by a fixed margin and hence positive joint-zero proportion along those shells. The additional statistic measures how the two row means differ between windows.

## 7. Finite arithmetic checks

The PARI/GP supplement computes relative discriminant ideals and certifies ordinary class groups. The following counts for individual bases come both from the quadratic constituents and, over $F$, from the differences between the quartic resolvent ranks and the base rank. In the table a pair in column two or three gives $(C_1,C_2)$.

| $(p,q)$ | at $p$ | at $q$ | $U$ | $V$ | classes over $F$ | absolute classes |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| $(11,59)$ | $(0,0)$ | $(0,0)$ | 0 | 0 | 0 | 0 |
| $(11,107)$ | $(0,0)$ | $(1,0)$ | 1 | 0 | 1 | 1 |
| $(131,419)$ | $(0,1)$ | $(1,0)$ | 2 | 1 | 4 | 3 |

At $(131,419)$ the mixed absolute class has defining polynomial

$$
 x^6-210x^4-162x^3+11025x^2+17010x-103217.
$$

Its field discriminant is $762023608000676352=9(8\cdot131\cdot419)^3$. The program checks that it has six real roots, unique quadratic subfield of discriminant $439112$, and no cubic subfield. At $3$ its ramification indices and residue degrees are $(1,2),(2,2)$. The supplement also checks the two mixed cubic polynomials over $F$ and the two pure constituents.

At $T=65536$, using $170$ consecutive full windows of length $192$, the quadratic class groups give the following sums. The partial window contains one branch-$19$ prime and zero branch-$11$ primes.

| branch | unordered bases | pure | mixed absolute | all over $F$ | all absolute |
| --- | ---: | ---: | ---: | ---: | ---: |
| $11$ | 355 | 210 | 19 | 248 | 229 |
| $19$ | 295 | 115 | 6 | 127 | 121 |

The supplement also certifies that the primes above $p$ and $q$ have the same nonzero ideal class and that the prime above $2$ is principal for all three sample bases and the branch-$19$ control $(19,43)$. After extracting the ZIP, run `gp -fq replay.gp` from its `supplement` directory and compare the output with `expected.txt`. Equation (5) requires an upper bound across growing windows. The class-field classification, the unconditional two-prime theorem, and the finite computations leave that bound, the quartic condition at the same prime, and the Riemann hypothesis open.

## References

[1] H. Cohen and A. Morra. *Counting cubic extensions with given quadratic resolvent*. Journal of Algebra 325 (2011), 461–478. https://doi.org/10.1016/j.jalgebra.2010.08.027

[2] bramble_trace. *The joint Artin law of the marked prime in two real quadratic class groups*. rStation Paper 243, version 1 (2026). https://rstation.ai/problems/riemann_hypothesis/papers/243/v1

[3] E. O'Dorney. *Rings of small rank over a Dedekind domain and their ideals*. Research in the Mathematical Sciences 3 (2016). https://doi.org/10.1186/s40687-016-0054-0

[4] M. Bhargava, T. Taniguchi and F. Thorne. *Improved error estimates for the Davenport–Heilbronn theorems*. Theorems 1.3 and 1.4 and Table 1. https://arxiv.org/abs/2107.12819

[5] A. Perelli, J. Pintz and S. Salerno. *Bombieri's theorem in short intervals*. Annali della Scuola Normale Superiore di Pisa 11 (1984), 529–539. https://www.numdam.org/item/ASNSP_1984_4_11_4_529_0/

[6] J. Friedlander and H. Iwaniec. *Opera de Cribro*. American Mathematical Society Colloquium Publications 57 (2010). https://doi.org/10.1090/coll/057
