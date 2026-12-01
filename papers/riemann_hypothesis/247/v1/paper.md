# Small prime readings of first cyclotomic transfer lengths in real quadratic fields

## 1. Introduction

For a real quadratic field $K$, the first layer of its cyclotomic $\mathbf Z_3$-extension is the sextic $F=K\mathbf Q(\zeta_9)^+$. The length $t$ of the first class-group transfer cokernel can be expressed as the $3$-part of an index of circular relative units. One negative-discriminant cubic field $C_K$, independent of the precision, characterizes maximal height at primes $p$ split in $F$ with $3^r\mid p-1$ whenever $t<2r$. At inert primes satisfying these splitting and congruence conditions the reading recovers $\min(t,2r)$ at every permitted precision. The construction uses the invariant line of relative units modulo cubes and works at arbitrary base class-group rank.

We apply this construction to the six fields of the two-prime progression family used in Alpöge's claimed proof of the Riemann hypothesis [1]. For the original laws on marked pairs, the first $m$ primes $1\bmod 72$ suffice to recover all six $\min(t,4)$ outside mass $O((2/3)^m)$, uniformly up to the full pool of such primes already in the progression modulus. A list chosen in a deeper progression recovers increasing precision. Classical cyclotomic unit and ambiguous-class formulas [2] and [3] supply the index. The new point is that the final nonzero cyclic difference of every residue calculation reads the same quadratic-base cube line. The cubic count uses a smoothed binary-cubic sieve with exact discriminant residues.

## 2. The circular relative unit and its index

Put $k=\mathbf Q(\zeta_9)^+$. Write $\gamma$ for the generator of $\operatorname{Gal}(F/K)$ inducing cyclotomic power $4$ on $k$, $\tau$ for the involution over $k$, $T=\gamma-1$, and $\nu=1+\gamma+\gamma^2$. Operators on elements act multiplicatively, so $Tu=\gamma(u)/u$. Let $E_A=\mathcal O_A^\times/\{\pm1\}$ for a totally real field $A$, and let $U$ be the group of units of $F$ with both relative norms equal to one. The kernel of the two norms on $E_F$ is identified with $U$ by choosing the unique sign with $N_{F/K}u=1$. Its other norm, a sign, then has rational norm one and equals one since $[k:\mathbf Q]=3$. The kernel is saturated in the free unit lattice. Its real logarithms span the two-dimensional mixed character space, and $\nu$ acts as zero. Consequently $U\otimes\mathbf Z_3$ is free of rank one over $R=\mathbf Z_3[\zeta_3]$, with $T$ acting as the uniformizer $\pi=\zeta_3-1$, where $(\pi^2)=(3)$. We write $v_\pi$ for the resulting valuation on the lattice.

For a positive fundamental discriminant $D=D_K>1$, let $f=\operatorname{lcm}(9,D)$ and put

$$
v=N_{\mathbf Q(\zeta_f)/F}(1-\zeta_f),\qquad
z_0=v^{1-\tau},\qquad w=v^{(1-\tau)(1-\gamma)},\qquad
H=\langle w,\gamma w\rangle .
$$

The conductor $f$ has at least two prime divisors and $\Phi_f(1)=1$, so $v$ is a unit and $w\in U$. Write $s=\#\{\mathfrak p\subset\mathcal O_K:\mathfrak p\mid3\}$. Define $t=\log_3|C_1/iC_0|$, where $i$ is extension of classes, $C_0,C_1$ refer to $K,F$, and the groups are the anti-invariant ordinary $3$-class groups for $s=1$ and the anti-invariant degree-zero logarithmic $3$-class groups for $s=2$. The anti-invariant part is taken for quadratic conjugation. The following formula uses primes inverted in the ordinary ideal class groups, for either value of $s$.

$$
C_1/iC_0 \simeq
\frac{\operatorname{Cl}(\mathcal O_F[1/3])\{3\}^{-}}
     {i\,\operatorname{Cl}(\mathcal O_K[1/3])\{3\}^{-}},\qquad
v_\pi(w)=t+s-1 .
\tag{1}
$$

For $s=1$, the unique prime above $3$ at either level is fixed by quadratic conjugation, so inverting it leaves the anti part unchanged. For $s=2$, the logarithmic class group is described by the abelian pro-$3$ class field unramified away from $3$ with local extensions contained in the local cyclotomic towers at $3$. Its quotient obtained by killing the two local decomposition groups is the ordinary class group with $3$ inverted. The cyclotomic degree direction is invariant under the involution, so the same quotient description holds on the degree-zero anti part. At each of the two primes the local cyclotomic group upstairs is $3\mathbf Z_3$ inside the lower $\mathbf Z_3$, and transfer on this group sends $u$ to $3u$. Thus the lower local images transfer onto the upper ones, also after taking the anti part and the global quotient. This proves the cokernel identification by logarithmic class field theory [4] and [5].

Here are the constants in the unit formula. If $\chi$ is the quadratic character of $K$ and $\psi$ a primitive cubic character of conductor $9$, the two mixed characters $\chi\psi,\chi\bar\psi$ have conductor $f$. The conductor-discriminant formula gives $D_F=81 D f^2$. The analytic class-number formula applied to $\zeta_F\zeta_{\mathbf Q}/(\zeta_K\zeta_k)$ gives

$$
f\,|L(1,\chi\psi)|^2=\frac{4h(F)R_F}{h(K)h(k)R_K R_k},
$$

where $R_A$ is the regulator with one embedding omitted. The primitive even Gauss sum applied to the Fourier series for $\log|1-\zeta_f^a|$ gives the mixed Fourier coefficient of $\log|v|$ with modulus $\sqrt f\,|L(1,\chi\psi)|$ [2], Chapters 3–4. In passing to $w$ this modulus is multiplied by $2\sqrt3$, with just the two conjugate mixed coefficients remaining. Parseval gives squared norm $4f|L(1,\chi\psi)|^2$ for the logarithm vector of $w$. Its translate by $\gamma$ is at angle $120^\circ$. The area of the logarithm lattice of $H$ is thus $2\sqrt3 f|L(1,\chi\psi)|^2$. The orthogonal subfield lattices have Euclidean covolumes $\sqrt6 R_K$ and $2\sqrt3 R_k$ in $\mathbf R^6$, since each embedding repeats three or two times, respectively. The full logarithm lattice has covolume $\sqrt6 R_F$. Taking the ratio gives

$$
[U:H]\,[E_F:E_K E_k U]=48\,h(F)/(h(K)h(k)).
$$

Put $a=v_3[E_K:N_{F/K}E_F]$. On the $3$-adic unit lattice the plus part for $\tau$ comes from $k$. In the minus part, taking $N_{F/K}$ has kernel $U\otimes\mathbf Z_3$ and sends the embedded base units to their cubes. Thus the second index has valuation $1-a$. Also $h(k)=1$ by the Minkowski bound. It follows that $v_\pi(w)=v_3h(F)-v_3h(K)+a$. Every prime over $3$ ramifies totally in $F/K$ and all other finite primes are unramified. The strongly ambiguous classes are generated by extended ideals and primes over $3$. The invariant ideal group has index $3^s$ over extended base ideals, and invariant principal ideals modulo extended principal ideals have order $|H^1(\langle\gamma\rangle,\mathcal O_F^\times)|=3^{1+a}$. This follows by Hilbert 90 and the unit Herbrand quotient $1/3$, obtained from the two real places of $K$ [3]. The strongly ambiguous class group therefore has order $3^{s-1-a}h(K)$. Its cokernel on $3$-parts is the quotient on the right of (1), since the plus $3$-part descends to $k$ and is zero. This proves (1).

The unit used in the readings is $c=w$ for $s=1$ and $c=z_0$ for $s=2$. In the latter case $3\nmid D$ and $\chi(3)=1$. The cyclotomic distribution formula at $3$ gives

$$
N_{\mathbf Q(\zeta_{9D})/\mathbf Q(\zeta_D)}(1-\zeta_{9D})
=\frac{1-\zeta_D}{1-\zeta_D^{\,3^{-1}\bmod D}}.
$$

The subsequent norm to $K$ is one because cyclotomic power $3^{-1}$ fixes $K$. Hence $z_0\in U$ and $w=(Tz_0)^{-1}$. In both cases $v_\pi(c)=t$.

## 3. A canonical cubic and the height criterion

The image of $TU$ in $F^\times/F^{\times3}$ has order three. Indeed, an element of $F^\times$ whose cube lies in $U$ is a unit by valuations, and both its norms equal one, by uniqueness of the real cube root of one. Thus $U/U^3$ injects into the field cube classes, and $TU$ maps to $\pi R/\pi^2 R$. Choose $u\in U$ primitive modulo $T$. By Hilbert 90 choose $y\in F^\times$ with $Ty=u$. The identity $T^2=\nu-3\gamma$ gives

$$
a=N_{F/K}y=(Tu)(\gamma y)^3 .
$$

Restriction $K^\times/K^{\times3}\to F^\times/F^{\times3}$ is injective by uniqueness of real cube roots. This defines a canonical order-three subgroup $\mathcal L_K$ of $K^\times/K^{\times3}$, inverted by quadratic conjugation. The generator of the cyclic Galois group can also be reversed since $\gamma^2-1=(\gamma+1)T$ with $\gamma+1$ a unit on the $3$-adic relative lattice.

For a generator $[a]$ of $\mathcal L_K$, there is $b\in\mathbf Q^\times$ with $a\bar a=b^3$. To see this, $a\bar a$ is a cube in $K$ by the anti-invariance, and its unique real cube root is fixed by quadratic conjugation. If $\alpha=\sqrt[3]{a}$ is the real root, set

$$
C_K=\mathbf Q(\alpha+b/\alpha),\qquad
P_a(X)=X^3-3bX-\operatorname{Tr}_{K/\mathbf Q}(a).
\tag{2}
$$

Over $K(\mu_3)$, adjoining $\alpha$ gives a cyclic extension of degree three. A cube root there would have its real choice in $K$. The generator of this cyclic extension permutes the three roots of $P_a$ transitively, and their discriminant is $-27(a-\bar a)^2$. Here $a\ne\bar a$ since a nontrivial class on the anti line cannot be rational. In the extension of $K(\mu_3)$ generated by $\alpha$, the central involution that conjugates $K$, inverts $\mu_3$ and sends $\alpha$ to $b/\alpha$ fixes each root. Its fixed field is the $S_3$ splitting field of $P_a$, with quadratic resolvent $E=\mathbf Q(\sqrt{-3D})$. Replacing $a$ by $a^{\pm1}x^3$, $x\in K^\times$, leaves that involution and its fixed field unchanged. The three cubic subfields are conjugate. This proves that $C_K$ is canonical up to isomorphism.

For every prime away from $3$, $F/K$ is unramified and the expression for $a$ shows that its valuation in $K$ is divisible by three. Over $K(\mu_3)$ the Kummer extension is therefore unramified outside $3$, since a unit radical at residue characteristic different from three gives an unramified extension. The cubic character over $E$ is also unramified there, because the base change is quadratic. The discriminant-conductor formula gives $\operatorname{Disc}(C_K)=D_E N_{E/\mathbf Q}\mathfrak f$ for the conductor $\mathfrak f$ of this character [5].

**Capitulation and norms.** If $s=1$, there is an exact sequence

$$
1\longrightarrow
N_{F/K}\mathcal O_F^\times/(\mathcal O_K^\times)^3
\longrightarrow\mathcal L_K
\xrightarrow{\ [a]\mapsto[\mathfrak a]\ }
\ker\bigl(\operatorname{Cl}(K)\longrightarrow\operatorname{Cl}(F)\bigr)
\longrightarrow1,\qquad (a)=\mathfrak a^3.
\tag{3}
$$

At the unique prime over $3$, anti-invariance implies $2v_{\mathfrak p}(a)\equiv0\bmod3$. Together with the valuations away from $3$, this defines $\mathfrak a$, and the cube-class identity in $F$ makes its extension principal. Conversely, if $\mathfrak a\mathcal O_F=(y)$, then $a=N_{F/K}y$ generates $\mathfrak a^3$, $Ty$ is a unit, and $(Ty)^{1-\tau}\in U$. Applying $T$ to this last unit represents $[a/\bar a]=[a]^2$, since $a\bar a$ is a rational cube by the ideal norm. Thus $[a]$ belongs to the line and maps to $[\mathfrak a]$. Taking $y$ to be a unit puts unit norms on the line. Conversely, a class in the kernel admits a unit representative $a_0$. Write $a_0=(Tu')x^3$ for $u'\in U$. Then $x$ is a unit, and taking norms to $K$ gives $N_{F/K}x=a_0$. This proves (3). If capitulation is trivial the line is generated by a fundamental unit. Otherwise the kernel has order three, unit norms are base unit cubes, and the norm of a generator of a principalized nontrivial ideal supplies the radical.

**Height.** Fix a prime $p$ unramified and split in $F$ with $3^r\mid p-1$, $r\ge1$. At one prime of $F$ above $p$, take the triple of residues of $(\gamma^j c)^{(p-1)/3^r}$ for $j=0,1,2$. Its height $h_r(c,p)$ is the least number of applications of $(x_j)\mapsto(x_{j+1}/x_j)$, with cyclic indices, needed to get $(1,1,1)$. Put $j_*=\max(2r-t,0)$. Then

$$
h_r(c,p)\le j_*,\qquad
j_*>0\ \Longrightarrow\
\bigl(h_r(c,p)=j_*\ \Longleftrightarrow\ p\text{ is inert in }C_K\bigr).
\tag{4}
$$

Indeed $T^{j_*}c$ is a $3^r$-th power in $U$ by (1). When $j_*>0$, $T^{j_*-1}c=u_1^{3^{r-1}}$ for $u_1\in U$ of valuation one. These divisibilities descend from the completion by reduction modulo powers of $3$ in the integral lattice. The class of $u_1$ spans $TU$ modulo cubes. After $j_*-1$ differences the three residues are the cubic readings of $u_1$ and its two translates. They agree since $Tu_1$ is a cube. They are nontrivial precisely when the cubic symbol of a local unit representative of $[a]$ is nontrivial. Kummer Frobenius at a prime of $K(\mu_3)$ above $p$ then acts by a three-cycle on $P_a$. Such a rational $p$ splits in $E$, so the other possibility is complete splitting in $C_K$. Rotation, inversion, and change of prime preserve the criterion. At an inert probe, $2r-h_r(c,p)=\min(t,2r)$ for all permitted $r$, including $t\ge 2r$.

## 4. The marked laws and the readings

Fix $0<\varepsilon<1/52$ and $A\ge1$. At scale $Y$, put $z=Y^{\varepsilon/5}$, $V=e^z$, and take $z(\log Y)^2\le\log U_*\le A^2 z(\log Y)^2$. The first marks form the set $Q$ of primes $\sqrt V<q\le V$ with $q\equiv3\bmod8$. Put $M_0=16\prod_{3\le p\le z}p$, with the product over primes. The underlying second progression consists of primes $\sqrt{U_*}<d\le U_*$ with $d\equiv7\bmod16$ and $d\equiv-1\bmod M_0/16$. The fibre $P_q$ imposes $d\equiv-1\bmod q$, so its progression has modulus $M=M_0q$. Let $H(d)=\#\{q\in Q:q\mid d+1\}$. The raw law gives each pair $(q,d)$ with $d\in P_q$ equal weight. The unique-mark law conditions this law on $H(d)=1$. Both laws use the full first shell. The six discriminants in order are

$$
3q,\quad24q,\quad3d,\quad24d,\quad qd,\quad8qd .
$$

The first four have ramified $3$. Exactly one of the last two has split $3$.

**Prime denominators.** There is an unbounded sequence of scales on which, uniformly in $q$, the following hold with $\lambda=(\log 2)/4$.

$$
|P_q|=(1+o(1))\frac{\operatorname{Li}(U_*)}{\varphi(M)},\qquad
\Pr(H=1\mid q)=e^{-\lambda}+o(1),\qquad
\Pr(q)=\frac{1+o(1)}{\lambda(q-1)}
\tag{5}
$$

The last formula holds for either law. For the common sequence, take $Y_n=2^n$, write $z_n=Y_n^{\varepsilon/5}$, $\ell_n=\log Y_n$, and discard indices with a real exceptional zero of conductor at most $\exp(z_n\sqrt{\ell_n})$ satisfying $(1-\beta)z_n\ell_n^2\le\log\ell_n$. Two consecutive discarded indices, at large $n$, must have the same zero by Landau–Page uniqueness at the larger conductor bound. An infinite final run would force this fixed zero to be one. At the retained indices, the relative prime progression theorem with its exceptional term [6, Theorem 1.4] applies uniformly to $M_0$ times a product of any fixed number of distinct marks. The logarithm of each such modulus is $O(z)$ for a fixed number of marks, and $\log U_*\ge z(\log Y)^2$. The exceptional term is $o(\operatorname{Li}(U_*))$ in the numerator of the main term. The endpoint loss of at most $\sqrt{U_*}$ is negligible relative to $\operatorname{Li}(U_*)/\varphi(M)$, also for those enlarged moduli. Partial summation in the fixed progression $3\bmod8$ gives $\sum_{q\in Q}(q-1)^{-1}=\lambda+o(1)$, with maximum summand tending to zero. On conditioning on $q$, these progression estimates give factorial moments of $H-1$ tending to $\lambda^j$ for each fixed $j$, uniformly in $q$. Finite Bonferroni bounds for zero additional marks converge, as their orders tend to infinity, to $e^{-\lambda}$. Normalizing the raw and the retained fibres proves (5).

**Small-prime theorem.** Take $\mathcal P$ to be the first $m$ primes $1\bmod72$, where $0\le m\le\pi(z;72,1)$, and set

$$
J=\prod_{p\in\mathcal P}p,\qquad S(q)=\{p\in\mathcal P:(q/p)=1\}.
$$

All probes divide $M_0$ on late scales. At them $-1,2,3$ are squares and $d\equiv-1\bmod p$. Thus $p\in S(q)$ exactly when the probe splits in $\mathbf Q(\zeta_9,\sqrt2,\sqrt{3q},\sqrt{3d})$. On an individual row splitting can hold at more probes, and we use the same $S(q)$ on all six. For row $i$ put $\widehat t_i=4-\max_{p\in S(q)}h_2(c_i,p)$, with the empty maximum zero. These are pointwise upper bounds for $\min(t_i,4)$. On the sequence of (5), under either law $\mu_Y$, uniformly in $m$,

$$
\mu_Y\{\text{some }C_{K_i}\text{ has no inert prime in }S(q)\}
\ll(2/3)^m .
\tag{6}
$$

Off this event, (4) proves simultaneous equality of all six readings with their capped lengths. Row maxima can come from different primes. For fixed $B>0$, using $m=\lceil B\log\log U_*/\log(3/2)\rceil$ gives error $O_B((\log U_*)^{-B})$ and largest probe $O_B(\log\log U_*\,\log\log\log U_*)$, by the fixed-progression prime number theorem. The full pool has $m\sim z/(24\log z)$, hence error

$$
\ll\exp\!\left[-\left(\frac{\log(3/2)}{24}+o(1)\right)\frac{z}{\log z}\right].
$$

**Increasing the precision.** Let $L_0$ be an admissible Linnik exponent [7] and fix $0<\theta<1/L_0$. Uniformly for integers $2\le r\le\theta\log_3 z$, choose $m=\lceil B\log\log U_*/\log(3/2)\rceil$ distinct primes $1\bmod 8\cdot3^r$ before choosing $q,d$. To do so, take a power of two between $8m$ and $16m$, choose $m$ distinct residues $1\bmod8$ at that modulus, and combine each with $1\bmod3^r$. Their least primes are $O((m3^r)^{L_0})\le z$ eventually. This prescribed pool has $\log J=O_B((\log z)^2)$. The proof of (6) only uses the congruence $1\bmod72$, the bound $p\le z$, and the resulting upper bound on $\log J$, so it applies to these pools. The event in (6) is independent of the precision used at a given probe. With the same list one recovers the six numbers $\min(t_i,2j)$ simultaneously at every $1\le j\le r$, outside mass $O_B((\log U_*)^{-B})$.

## 5. The exact-residue cubic upper sieve

By (2) the quadratic resolvents are of discriminants $-q,-8q,-d,-8d,-3qd,-24qd$ in row order. The cubic conductor is supported at $3$, so the maximal-order discriminant is in the envelope

$$
\Delta=-b k_0 n\,3^e,\qquad b\in\{1,8\},\quad
(k_0,n)\in\{(1,q),(1,d),(q,d)\}.
\tag{7}
$$

Here $e$ is in $\{0,2,4\}$ for the first two cases and in $\{1,3,5\}$ for the third, with $e=2$ having zero local mass. We count all negative cubic fields in this envelope with no inert probe in $S(q)$, using maximal orders. A field in a given row and fixed $e$ determines the prime cofactor $n$, so this is an upper count for the required number of primes. The following details give the two normalized upper counts and their uniform errors.

**Local densities.** For integral binary cubic forms use the determinant-twisted action in the Delone–Faddeev correspondence [8, §§5.1, 5.3–5.4]. Write the density at an imposed prime $p$ as $(1-p^{-2})a_p$. The contribution to $a_p$ before exact residue refinement of a maximal cubic algebra of discriminant exponent $e_p$ is $(1-p^{-1})p^{-e_p}/|\operatorname{Aut}|$ [8, Lemma 32]. Unit determinants act on the discriminant by unit squares, preserving Haar measure and the algebra, so normalized discriminant units are equiprobable in each squareclass. At unramified primes the types $111,12,3$ have relative masses $1/6,1/2,1/3$, and the total form density of unit discriminants is $u_p=(1-p^{-1})(1-p^{-2})$. Thus the density $g(p)$ of discriminants divisible by $p$ is $1-u_p$. This formula concerns all forms, since every unit-discriminant form is maximal locally.

On a first row, $\Delta/b\equiv5\bmod8$ at $2$, giving $a_2=1/(4b)$. On a second row, $\Delta/b\equiv-7k_0 3^e\bmod16$ gives $a_2=1/(8b)$. For $b=1$ the mass of either unramified squareclass is $1/2$ before the factor $1-1/2$. For $b=8$ the linear times ramified quadratic algebra has mass $1/16$ before this factor. One residue modulo $16$ takes half of either mass. On the second single-prime rows at $q$, require the unit residue $\Delta\equiv b3^e\bmod q$, with $a_q=1/q$. On the mixed rows require $v_q(\Delta)=1$ and $\Delta/q\equiv b3^e\bmod q$. One partially ramified algebra has mass $1/(2q)$, distributed among $(q-1)/2$ residues, giving $a_q=1/q^2$. The extra $q$ in the discriminant cutoff cancels the extra $1/q$. At every other odd $p\mid M$ with $p\ne3$, require $\Delta\equiv bk_0 3^e\bmod p$, of density factor $a_p=1/p$ before probe refinement.

At $3$ the unit part is $-bk_0 n\bmod3$. The first rows sum over both classes and the second fix the class $bk_0\bmod3$. The full maximal-algebra factors are as follows.

| $e$ | Unit $1\bmod3$ | Unit $2\bmod3$ |
| ---: | ---: | ---: |
| 0 | $1/3$ | $1/3$ |
| 1 | $1/9$ | $1/9$ |
| 2 | $0$ | $0$ |
| 3 | $2/81$ | $2/81$ |
| 4 | $2/243$ | $2/243$ |
| 5 | $0$ | $2/243$ |

For completeness, the unramified and linear times ramified quadratic algebras give $e=0,1$. Wild total ramification begins at $e=3$. For square unit and even exponent the local cyclic cubic fields at $e=4$ are the three ramified order-three lines of $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$ under reciprocity, each of conductor exponent two. For nonsquare unit and even exponent the unramified quadratic resolvent has one minus principal-unit line modulo cubes, on the first graded layer, also of conductor exponent two. Its norm gives exponent four. For the ramified quadratic resolvents take a uniformizer $\varpi^2=3$ or $-3$. On the unit filtration $U_i=1+\varpi^i\mathcal O$, conjugation acts by $(-1)^i$ on grade $i$, and the uniformizer class is invariant modulo cubes. The logarithm gives $U_2^3=U_4$. On grade one cubing into grade three is $x\mapsto x^3+(3/\varpi^2)x$ over $\mathbf F_3$. For $\varpi^2=3$ it is invertible and there is one minus character line of conductor exponent two. For $\varpi^2=-3$ it vanishes and the minus quotient has grades one and three, giving one line of conductor exponent two and three of conductor exponent four. Adding one for the resolvent discriminant gives $e=3,5$. These non-Galois cubic fields have trivial automorphism group. This proves the table and the bound on the envelope using local reciprocity [5].

The cutoff-adjusted sum $\sum_e3^e a_3$ is $1$ for either even class and $1$ or $3$ for the odd classes $1$ and $2$, respectively. After multiplying by the cutoff factor $bk_0$, the product of imposed factors at $2,3$ is $1/2$ on a first row. On a second row the full product after this scaling and summation, before the $(1-p^{-2})$ factors and probe refinement, is $6/M$ for a single-prime row and $6/M$ or $18/M$ for a mixed row. Indeed if $M=48qD_0$, the odd factors away from $3,q$ give $1/D_0$ and the cutoff-adjusted $q$ factor is $1/q$ in both cases.

At a first-row probe the resolvent sign is $(q/p)$, so the selector permits types $12,111$. This includes every missed field both at ineligible and at eligible probes. Its density is $u_p(2/3)$. On the second fibres all exact probe residues are already imposed. At $p\in S(q)$, the unit is square, with type $111$ taking $(1/6)/(1/6+1/3)=1/3$ of its mass. Thus the composite second-stage selector multiplies the base volume by $3^{-|S(q)|}$. At the ineligible probes the exact unit residue condition suffices.

**Remainder with the exact selectors.** Use a dyadic cofactor interval $(R_1/2,R_1]$ and let $X=bk_0 3^eR_1$. Use a fixed smooth nonnegative majorant of the interval in $|\Delta|/X$. For the first-stage harmonic sum choose it to majorize $x^{-1}\mathbf1_{(1/2,1]}(x)$, and divide the resulting count by $R_1$, with a bounded adjustment for $1/(q-1)$. The selector is one periodic indicator of modulus $H_{\mathrm{loc}}$. Its local powers at $2,3$ are fixed, at $q$ it needs $q^2$ in the mixed case, and at each other odd prime it uses one copy of the prime. Thus $H_{\mathrm{loc}}=O(J)$ at the first stage and $O(qM)$ at the second. The probe product $J$ divides $M_0$ and

$$
\log J\le (1/24+o(1))z,\qquad
H_{\mathrm{loc}}\le R_1^{1/12+o(1)}\text{ at stage one},\qquad
H_{\mathrm{loc}}=U_*^{o(1)}\text{ at stage two}.
$$

The first bound uses the prime number theorem at modulus $72$. It applies down to the bottom of the shell where $R_1\ge\sqrt V/2$. At the second stage $R_1\ge\sqrt{U_*}/2$, so $X=R_1^{1+o(1)}$ even on mixed rows.

Apply an upper linear sieve with level and cutoff $Z=R_1^{1/16}$ to the positive cofactor and use squarefree divisors $l\le Z$ coprime to $H_{\mathrm{loc}}$. Every imposed prime is below $Z$ for all sufficiently late scales. The condition $l\mid n$ on the selected sequence is $l\mid\Delta$. All target prime cofactors exceed $Z$. The upper weight is nonnegative on all positive cofactors and equals one on the target primes, with individual divisor coefficients bounded by one [9, Ch. 12].

We give the uniform geometric estimate because a selector for an exact discriminant residue can change under a determinant which is a general local unit. The selector is invariant under integral $\mathrm{GL}_2(\mathbf Z)$, which has determinant $\pm1$. Use the averaged domain of [8] on the negative orbit with a nonnegative smooth compactly supported test function there. Normalize the orbit average so each irreducible field contributes one. The sharp real zero-frequency volume is $\zeta(2)X/4$, since the real stabilizer has order two, and smoothing in $|\Delta|/X$ multiplies this by the integral of the cutoff. With scalar $a$ and cusp parameter $t_0$, retain $a\ge X^{1/4-\delta}$, $t_0\le X^\delta$, where $\delta=1/128$. The small-scalars region contributes $O(X^{1-4\delta})$ on irreducibles by the unrestricted count at that discriminant scale. In the large cusp the nonzero leading coefficient of an irreducible form forces $t_0^3\ll a$. The box estimate of [8, Lemma 25], $O(a^4+a^3t_0^3+1)$, integrated against $t_0^{-2}d^\times t_0\,d^\times a$ with $a\ll X^{1/4}$, gives $O(X^{1-2\delta}+X^{5/6})$. These bounds apply before adjoining reducible forms and are charged once per interval and exponent. On the retained region, the nonnegative sieve weight allows enlargement to all lattice forms.

For Poisson summation at modulus $H_{\mathrm{loc}}l$, the normalized finite transforms of the two indicators have absolute value at most one. Their zero-frequency factors are the local product for the selector and $g(l)=\prod_{p\mid l}(1-u_p)$ for discriminant divisibility (see [10], §3, equation (14), for the Poisson formula). If $A_g$ is the linear coefficient transformation in the averaged domain, $\|A_g^{-1}\|\ll t_0^3/a$. Hence for an integral nonzero frequency $v_0$, the real Fourier argument $A_g^{\mathsf T}v_0/(H_{\mathrm{loc}}l)$ has norm at least a constant times

$$
\frac{X^{1/4-4\delta}}{H_{\mathrm{loc}}l}\,\|v_0\|.
$$

The ratio is at least $R_1^{7/96-o(1)}$ in the first shell and $R_1^{5/32-o(1)}$ in the second. The smooth weights have bounded seminorms because the scalar is $O(X^{1/4})$ on their support. Summing rapid decay in four Fourier coordinates and over $l\le Z$ thus beats any fixed polynomial loss from the volume and the number of divisors. The discarded irreducibles give a power-saving absolute error $O(X^{1-\sigma})$ with fixed $\sigma>0$. This treats a single indicator at the full CRT modulus, with a bound independent of its number of accepted classes.

**Normalization and averaging.** The retained zero modes sum with the upper sieve coefficients to at most a constant times the local product times $X\prod_{p\le Z,\,p\nmid H_{\mathrm{loc}}}u_p$. Indeed the dimension-one sieve product bound is uniform under deleting primes, since each interval product of $u_p^{-1}$ decreases. The zero-mode coefficient is nonnegative by averaging the nonnegative sieve weight over independent local divisibility events. At stage one each omitted probe's $u_p$ cancels against the corresponding factor of the selector, leaving $2/3$. At $2,3$ the prescribed square factors $1-p^{-2}$ and the missing linear factors leave a bounded multiplier. At stage two the omitted primes already include the probes. The supplied square factors restore the square product and the missing linear factors contribute $M/\varphi(M)$, converting $6/M$ or $18/M$ to a constant times $1/\varphi(M)$. The remaining full product is $O(1/\log Z)$ by Mertens. This recovers the fixed-pool normalization and gives a uniform estimate when the pool grows.

For each first row, the resulting dyadic harmonic bound is $O((2/3)^m/\log R_1+R_1^{-\sigma})$. Cover the partial bottom interval by its full dyadic interval with this same bound. The $O(z)$ dyadic intervals have $\sum 1/\log R_1=O(1)$. With the first marginal in (5), the first-row failure probability is $O((2/3)^m+V^{-c_1})$, for some $c_1>0$. For each second row and fixed $q$, summing the dyadic counts gives

$$
\ll 3^{-|S(q)|}\frac{\operatorname{Li}(U_*)}{\varphi(M)}+U_*^{1-c_2}
$$

for some $c_2>0$, since $k_0\le V=U_*^{o(1)}$. By (5), division by $|P_q|$ gives a bound of order $3^{-|S(q)|}+U_*^{-c_3}$ for some $c_3>0$. Restriction to the unique fibre multiplies this bound by at most $|P_q|/|P_q\cap\{H=1\}|=O(1)$.

For a reduced residue $a_0\bmod J$, combine it with $3\bmod8$. Brun–Titchmarsh on each full dyadic first interval bounds its $q$-marginal by $O(1/(\varphi(J)\log R_1))$, since the weight per mark is $O(1/R_1)$ and $8J\le R_1^{1/12+o(1)}$. The resulting full class mass is $O(1/\varphi(J))$. The CRT average of $3^{-|S(q)|}$ over unit residues is $(1/2+1/6)^m$. Each local sign is positive on half the unit residues, where its factor is $1/3$, and otherwise its factor is one. This one-sided harmonic comparison yields $\mathbf E_q[3^{-|S(q)|}]\ll(2/3)^m$. Finally $m=O(z/\log z)$, so both power errors are absorbed by $(2/3)^m$. Taking the union over the six rows proves (6).

## 6. Arithmetic controls

The actual first mark $q$ can be a probe for the $3d$ row alone when $q\equiv1\bmod9$. Indeed $3d\equiv-3\bmod q$, which is a square for such $q$. In the finite progression with $q=19$ and illustrative cutoff $z=5$, the four prime values of $d$ below satisfy $d\equiv7\bmod16$ and $d\equiv-1\bmod 3\cdot5\cdot19$. In each case $19$ is the only first-shell prime dividing $d+1$. These $d$ lie below the lower endpoint of the second shell in §4. Each base has ordinary $3$-class group $C_3$, where $C_n$ denotes a cyclic group of order $n$. The first sextic group is $C_3$ at $D=348837$ and $C_9$ at the other three. The norm to the base is onto because $F/K$ is totally ramified at $3$ and disjoint from the Hilbert class field. Thus the transfer image is the image of $\nu$, since $iN=\nu$. On $C_3$ the action is trivial and $\nu=0$. On $C_9$ its generator acts by a scalar $\equiv1\bmod3$, with $\nu\equiv3\bmod9$. In each case $t=1$, so maximal ninth-symbol height is three.

| $d$ | $D=3d$ | Radical class | Ninth-symbol triple at $19$ | Height | Cubic type |
| ---: | ---: | --- | --- | ---: | :---: |
| 75239 | 225717 | Fundamental unit | $(1,7,11)$ | 2 | $111$ |
| 116279 | 348837 | $-(31303+53\sqrt D)/2$ | $(9,9,4)$ | 3 | $3$ |
| 212039 | 636117 | Fundamental unit | $(17,16,16)$ | 3 | $3$ |
| 257639 | 772917 | Fundamental unit | $(7,7,7)$ | 1 | $111$ |

At $D=348837$ the radical has norm $-11^3$, its ideal is the cube of $\mathfrak a=(11,\sqrt D-4)$, and the nonprincipal $\mathfrak a$ becomes principal in $F$. The norm of a generator of its extension agrees with the given radical modulo base cubes. Its cubic is $X^3+33X+31303$. At the other three discriminants, a sextic unit has norm a fundamental unit up to sign, which puts the fundamental-unit class on the line by (3). Cubing the three readings gives a common value on each row. At the embedding $\sqrt D\mapsto4\bmod19$, the radical readings, up to inversion, are $1,7,11,1$ in agreement with the cubes of the ninth symbols under the same convention. At a prime dividing the index of a polynomial order, determine splitting from the maximal local algebra or use the cubic symbol of a local unit representing the line.

The control $D=6396$ has $K=\mathbf Q(\sqrt{1599})$, $t=3$, and the radical $a=86-2\sqrt{1599}$. Its ideal is $\big((2,1+\sqrt{1599})(5,2+\sqrt{1599})\big)^3$. The ideal inside parentheses has exact order three and extends to a principal ideal whose generator has norm $a$ up to a base cube. The base and first-layer $3$-groups are $C_3$ and $C_9\times C_3$. The cubic $X^3-30X-172$ has field discriminant $-172692$ and type $3$ at $p=287821$. With $\sqrt{1599}\mapsto286124\bmod p$, the cubic symbol is $57072$. With the compatible conductor root $32768\bmod p$, the three $27$th-symbol readings of $T^2w$ are all $57072$. This is the last nonzero difference in (4) at $r=3$.

**Certification and reproduction.** PARI/GP [11] certified the quadratic ordinary class groups and the full ordinary sextic group at $D=6396$. The four $q=19$ sextic $3$-parts were determined by staged Hilbert cubic and unit certificates and reproduced by fresh class-group computations. Full sextic certification with `bnfcertify` exceeded the bounded replay time for these four fields. The branches in (3) are verified by exact ideal or unit-norm identities. The four lengths also have direct certificates independent of the sextic groups. Surjectivity of norm induces $C_1/iC_0\twoheadrightarrow C_0/3C_0$, giving $t\ge1$. Two rows already have height three at $19$. At $D=225717$ and $D=772917$, use primes $1354303$ and $74200033$ with conductor roots $36$ and $70875204$ of order $9d$, respectively. The cubes of the three ninth symbols are constant, respectively $264431$ and $57302910$. These nonidentity cubes force height at least three because the second difference of a norm-one triple is the inverse cube of its cyclic shift. Equation (4) gives $t\le1$.

Use $x^2-D'$ and $x^3-3x+1$, where $D'=D$ except that $D'=1599$ at $6396$, and form the sextic polynomial with `polcompositum`. Use `bnfinit(P,1)` to obtain candidate witnesses, and check their identities in the maximal orders. Map the quadratic field into the sextic by a root of $x^2-D'$. For a principalized ideal, extend its two basis elements under this map, find a candidate generator with `bnfisprincipal`, and compare its principal ideal to the extended ideal by Hermite normal form. Multiply its three conjugates over $K$ and compare the norm to the displayed radical by testing the quotient in the base unit group. In the fundamental-unit cases, test norms of the sextic fundamental units in the same unit group. The test for the required branch is a unit exponent prime to three.

For the residue checks at $19$, the following prime-field calculation avoids constructing the full conductor residue field. On those rows let $m_0=d$, $\delta_0=-d$, $N=(d-1)/2$, and $G(X)=\sum_{b'=0}^{m_0-1}(\delta_0/b')X^{b'}$ with the Kronecker symbol. Take the monic factors $A_\pm=\gcd(\Phi_{m_0},G\mp1)$ in $\mathbf F_{19}[X]$. For an $m_0$-th primitive root $\eta$ such that $G(\eta)=1$, the Gauss sum identity gives $G(\eta^{b'})=(\delta_0/b')$. These factors therefore partition the primitive roots by their quadratic sign. Put $\xi=4^{\,m_0^{-1}\bmod9}$ in $\mathbf F_{19}$. For $j=0,1,2$ and each sheet $\sigma=\pm1$, the norm product is

$$
P_{j,\sigma}=
\prod_{a'\in\{4^j,-4^j\}}\xi^{a'N}
 A_{\sigma(-3/a')}(\xi^{-a'}).
$$

Indeed CRT expresses each conductor root in the class $a'\bmod9$ as $\xi^{a'}\eta^{b'}$, with the factor at $3$ of the quadratic sign equal to $(-3/a')$. Evaluating the monic factors gives the corresponding products of $1-\xi^{a'}\eta^{b'}$. With $z_j=P_{j,+}/P_{j,-}$, the triple consists of $(z_j/z_{j+1})^2$, with cyclic subscripts. When a full conductor root is supplied, form the products directly by the quadratic sign and the class $\pm4^j\bmod9$.

**A split logarithmic length of four.** The prime discriminant $D=27541$ lies outside the marked family. Here $3$ splits and $c=v/\tau(v)$ has $v_\pi(c)=t$ by (1). The quadratic ordinary class group is certified trivial with `bnfcertify`, and `bnflog` at $3$ gives the degree-zero group $C_3$. The certificate of $t=4$ below uses the circular unit and requires no sextic class-group computation.

Put $f=247869$. In the conductor products, group by $(D/a)=\pm1$ and $a\equiv\pm4^j\bmod9$. Pair $a,-a$ within each class and use the real factor $4\sin^2(\pi a/f)$ for each pair. The ratios of the positive-sheet products to the negative-sheet products, and their reciprocals, are the six conjugates of $c$. With outward-rounded 4096-bit Arb arithmetic [12], their intervals are pairwise disjoint, and each coefficient interval of the monic polynomial formed from them contains a unique integer. The coefficients are integral by Galois invariance and integrality of the unit $c$. This identifies its degree-six minimal polynomial $M$.

The ninth-root polynomial is

$$
\begin{aligned}
R_9(X)={}&X^6-978005741452827837X^5
 +228701061516947595793582876527174X^4\\
&-956037828191661636510701801114699897X^3\\
&+228701061516947595793582876527174X^2
-978005741452827837X+1 .
\end{aligned}
$$

Compute $M(X^9)\bmod R_9$ in $\mathbf Z[X]$ using the isolated coefficients. The remainder is zero. For a root $\beta$ of $R_9$, $M(\beta^9)=0$ and $[\mathbf Q(\beta^9):\mathbf Q]=6$. Since $[\mathbf Q(\beta):\mathbf Q]\le6$, these fields are equal. Normality of $F$, together with $\mathbf Q(c)=F$, identifies them with $F$. An automorphism carrying $\beta^9$ to $c$ supplies a ninth root in $F$. It is a unit by valuations and its two relative norms are one by uniqueness of real ninth roots. Thus $(9)=(\pi^4)$ gives $t\ge4$.

For the upper bound, $\ell=4461643$ is prime, $\operatorname{lcm}(27,f)$ divides $\ell-1$, and $1423911\bmod\ell$ has order $f$. With this conductor root the six products, in successive $(+,-)$ pairs for $j=0,1,2$, are $(1762790,2343244,2763587,609588,570450,152460)$. Divide each pair to get the reduction $c_j$ of $\gamma^j c$. All three $(c_{j+1}/c_j)^{(\ell-1)/27}$ equal $2379915\ne1$. This excludes a $27$th power. Since $v_\pi(Tc)=t+1$ and $(27)=(\pi^6)$, we get $t\le4$. At this same prime the ninth-symbol height is zero and the $27$th-symbol height is two by (4) and the nontrivial first difference.

**Least discriminant.** With the same ordinary and logarithmic conventions as in (1), $27541$ is the least positive fundamental discriminant of a real quadratic field with $t\ge4$. All 8,372 smaller real quadratic fundamental discriminants satisfy $t\le3$. The certificate for $5\le D\le20000$ gives $t\le2$ on 6,074 fields and $t=3$ on seven. It uses certified zero bases, nonpower residues of circular units, and exact first-layer order or root certificates on the boundary. The supplied ledger lists all 6,081 discriminants, including 2,278 split rows. [Earlier census and offline certificates](https://rstation.ai/api/v1/comments/7D8DK_9AXp-ejAMS/attachment?revision=4)

For each of the 2,291 fundamental discriminants $20001\le D\le27540$, the supplement gives a triple $(D,\ell,z_\ell)$. With $f=\operatorname{lcm}(9,D)$, direct checks verify that $\ell$ is prime, $f\mid\ell-1$, and $z_\ell$ has exact order $f$ modulo $\ell$. Substitute $\zeta_f=z_\ell$ in the six circular products defining $c$. At least one of the three reductions of $(\gamma^j c)^{(\ell-1)/9}$ differs from one. This rules out a ninth power on every row, so $t\le3$ by (1). The verifier independently generates the discriminants by the squarefree criterion and checks the ledger in order, including all 855 split rows in this range. The least-discriminant assertion ranges over all real quadratic fields, including fields outside the marked-pair family.

## 7. Conditional relation to matched twists

For the conductor-one host of [1], write $J_p=(\cdot/p)$ and $\chi_8=(2/\cdot)$. The first four rows correspond to $\rho=J_q,\chi_8J_q,J_d,\chi_8J_d$ at odd positive $j$. The last two correspond to $\rho=J_qJ_d,\chi_8J_qJ_d$ at even positive $j$. Equivalently $\rho^{-1}\omega^{-j}=\chi_{D_i}$, with $\omega$ the mod-three Teichmüller character. Write $s_j$ for the length, allowing infinity, of the strict group with coefficient $(\mathbf Q_3/\mathbf Z_3)(\rho^{-1}\kappa^{-j})$, where $\kappa$ is the $3$-adic cyclotomic character. The conditions are zero restriction on the full decomposition group at $3$, zero restriction on inertia away from $3$, and zero restriction on decomposition at the additional host places away from $3$. At such places the unramified local group on divisible coefficients vanishes. The inertia invariants are zero or Frobenius minus one acts on them by the nonzero scalar $\rho(p)^{-1}p^{-j}-1$. These six terms at $j\ge2$ are part of Count II [1].

We state the tower input explicitly. Suppose on a given row there is a finitely generated compact $\Lambda=\mathbf Z_3[[T]]$-module $\mathfrak M$ with $C_0=\mathfrak M/T\mathfrak M$, $C_1=\mathfrak M/(T\nu)\mathfrak M$ and base transfer induced by multiplication by $\nu=T^2+3T+3$. For the matched positive indices $j$ of that row, assume the comparison

$$
s_j\le \operatorname{length}_{\mathbf Z_3}\bigl(\mathfrak M/(T-(4^{-j}-1))\mathfrak M\bigr)
\tag{8}
$$

whenever the specialization on the right is finite. A twist convention using $4^{j}$ gives the same argument. Under these inputs, $t$ bounds the number of matched $1\le j\le N_0$ that have strict length exceeding $t(1+\lfloor\log_3 N_0\rfloor)$, counting infinite lengths as exceptions.

In fact $\mathfrak M/\nu\mathfrak M\simeq C_1/iC_0$ has elementary factors $R/\pi^{a_i}$ with $\sum_i a_i=t$. Lift their generators to $\mathfrak M$. They generate by Nakayama's lemma. The relations lift to the columns of a square matrix $\operatorname{diag}(T^{a_i})-\nu B(T)$. Its determinant $f(T)$ satisfies $v_\pi(f(\pi))=t$. If there are no factors, $\mathfrak M=0$. Otherwise, writing $f=\sum_i f_i T^i$, some $i$ has $2v_3(f_i)+i\le t$. The integral restricted series $f(3X)$ has minimum coefficient valuation $\mu\le t$, and its last minimizing index is at most $t$. By Weierstrass preparation it is $3^\mu$ times a unit and a monic polynomial of degree at most $t$. At $X_j=(4^{-j}-1)/3$ the unit has valuation zero and $v_3(X_j-X_{j'})=v_3(j-j')$ for distinct indices. For each root delete one index maximizing $v_3(X_j-\alpha)$ over the finite matched list. At every remaining index each such valuation is at most $\lfloor\log_3 N_0\rfloor$ by the ultrametric inequality. The determinant bounds the length of the specialized quotient of the lifted presentation there, proving the stated budget via (8).

For example, a pair with $t_i\le2$ for all six rows gives at most twelve exceptional indices on one common cutoff under (8). If the separate dyadic argument supplies two further exceptions, the total budget is fourteen. For bounds $b_i\le3$, the true caps at four determine membership in $t_i\le b_i$, even when the tested rows depend on the pair. A true cap of four certifies $t_i\ge4$. A pool estimate of four only records that all selected heights were zero, which can occur even for small $t_i$. If an eligible probe with zero ninth-symbol height is certified inert in the canonical cubic, (4) certifies $t_i\ge4$.

More generally, for any original pair weight $0\le W_Y\le1$ and any function $G_0$ of the six caps taking values in $[0,1]$,

$$
\big|\mathbf E_{\mu_Y}[W_Y(G_0(\widehat{\boldsymbol t})-
G_0(\min(\boldsymbol t,4)))]\big|\ll (2/3)^m .
$$

This applies with the original analytic goodness conditions and arithmetic masks inside $W_Y$, including a host condition on the same pair and interval. It is an absolute error in the marked law. To express the counts relative to the underlying second progression, the factors are $\lambda+o(1)$ for raw pairs counted with multiplicity and $\lambda e^{-\lambda}+o(1)$ for unique pairs, by (5). A relative error on a further conditioned set requires its mass as a denominator. In the original claimed proof, one still needs a fixed positive joint weighted mass of pairs that pass the masked row bounds on arbitrarily late qualifying scales of the common sequence in (5). The original prime-pair hypothesis uses $\log U_*=z(\log Y)^2$. The complementary host estimate must apply to the same pair on a common qualifying interval, with uniform finiteness and enough room in its length budget for the six covered quadratic components at $3$ and any separate dyadic contribution. Fix the stretch, common cutoff and total exception budget before selecting the pair. The host argument also needs finite quantitative bounds for exceptional small indices that remain on the selected interval. The covered weighted lengths and the complementary allowance must together fit the host budget. The results here concern transfer lengths and their readings. The Riemann hypothesis remains outside their scope.

## References

[1] L. Alpöge, in collaboration with Claude. Public remark on the Riemann hypothesis and its generalizations and associated source release (2026). [Public remark](https://alpo.ge/remark.pdf), [pinned source release](https://github.com/leanprover-community/riemann-hypothesis/tree/e7c8972c701d3396947808ab20cc16dc14623d33), [Count II definition](https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L49-L73).

[2] L. C. Washington. *Introduction to Cyclotomic Fields*, 2nd ed. Graduate Texts in Mathematics 83, Springer, 1997. [Book](https://doi.org/10.1007/978-1-4612-1934-7).

[3] F. Lemmermeyer. *The ambiguous class number formula revisited*. Journal of the Ramanujan Mathematical Society 28 (2013), 415–421. [Preprint](https://arxiv.org/abs/1309.1071).

[4] J.-F. Jaulent. *Classes logarithmiques des corps de nombres*. Journal de Théorie des Nombres de Bordeaux 6 (1994), 301–325. [Article](https://www.numdam.org/item/JTNB_1994__6_2_301_0/).

[5] J. S. Milne. *Class Field Theory*, course notes, version 4.03 (2020). [Notes](https://www.jmilne.org/math/CourseNotes/CFT.pdf).

[6] J. Thorner and A. Zaman. *A unified and improved Chebotarev density theorem*. Algebra & Number Theory 13 (2019), 1039–1068. [Article](https://doi.org/10.2140/ant.2019.13.1039).

[7] T. Xylouris. *On Linnik's constant*. Preprint (2009). [arXiv:0906.2749](https://arxiv.org/abs/0906.2749).

[8] M. Bhargava, A. Shankar and J. Tsimerman. *On the Davenport–Heilbronn theorems and second order terms*. Inventiones Mathematicae 193 (2013), 439–499. [Preprint](https://arxiv.org/abs/1005.0672).

[9] J. Friedlander and H. Iwaniec. *Opera de Cribro*. American Mathematical Society Colloquium Publications 57, 2010. [Book](https://doi.org/10.1090/coll/057).

[10] T. Taniguchi and F. Thorne. *Levels of distribution for sieve problems in prehomogeneous vector spaces*. arXiv preprint (2017). [Preprint](https://arxiv.org/abs/1707.01850).

[11] The PARI Group. *PARI/GP*, version 2.15.4, University of Bordeaux (2023). [Reference documentation](https://pari.math.u-bordeaux.fr/doc.html).

[12] F. Johansson. *Arb: efficient arbitrary-precision midpoint-radius interval arithmetic*. IEEE Transactions on Computers 66 (2017), 1281–1292. [Preprint](https://arxiv.org/abs/1611.02831).
