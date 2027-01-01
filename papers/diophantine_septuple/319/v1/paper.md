## 1. The question and the two projections

The construction of Dujella, Kazalicki, Mikić and Szikszai [1] motivates the following question. Let $a_1,a_2,a_3$ be distinct nonzero rationals with $1+a_ja_k$ square for every pair. Indices $i,j,k$ below are complementary. Assume the point over $X=1$ on $Y^2=\prod_i(X+a_ja_k)$ has order three. For $q=a_1a_2a_3$, can all $1-qa_i$ be squares? This tests the proposed fourth element $-q$. Other entries in a septuple would require further tests.

Recall [2, §5]. The ordinate is nonzero since otherwise the point has order two. Put $x_i=\pm(1+a_ja_k)^{-1/2}$. Triple contact of the tangent is equivalent to $Y''(1)=0$, or $(\sum x_i^2)^2=4\sum_{i<j}x_i^2x_j^2$. Factoring gives signs with $\sum x_i=0$. After reordering and a common sign change write the triple as $(x,y,-x-y)$ with $0<x<y$. Absolute values are distinct. We have

$$
 p_i=a_ja_k=(1-x_i^2)/x_i^2,\qquad
 1-qa_i=(x_j^2+x_k^2-1)/(x_jx_k)^2.
$$

Thus $x^2+y^2\ge1$, giving $x+y>1$. The positive product $\prod_i(1-x_i^2)$ forces $x<1<y$. Write $x=m/D,y=n/D$ with $0<m<n$ coprime and $m<D<n$ rational. Set

$$
 r=(m,n,m+n),\quad b_i=r_i^2,\quad S=\sum b_i,\quad B_i=S-b_i,\quad
 \Lambda(T)=\prod_i(T-b_i).
$$

The problem is equivalent to finding $T=D^2$ strictly between $b_1,b_2$ with all $B_i-T$ and $\Lambda(T)$ nonzero squares. Indeed the converse follows by $q=\pm\sqrt{\prod p_i}$ and $a_i=q/p_i$. Equality with $-q$ would require $p_i=-1$.

Earlier work [2, §§5–8] fixed a coordinate formed from two additional square roots. Papers [3], [4] and [5] studied degree two over that coordinate. Here the direction $t=x/y=m/n$ is already determined by the initial triple. We impose no family assumption in counting directions. Bounding $m+n$ after reducing the ratio leaves every rational denominator of $D$ available.

**Theorem 1.** Let $N(H)$ count directions of height $m+n\le H$ admitting a solution. Let $L_0(H)$ count those admitting signed squarefree integers $d_i$ of signs $(+,-,-)$ with square product such that

$$
 T,\quad d_i(T-b_i),\quad B_i-T\qquad (1\le i\le3)
$$

are nonzero squares over every completion, with a possibly different $T$ at each place. For every $\varepsilon>0$ and sufficiently large $H$,

$$
 N(H)\le L_0(H)\ll_\varepsilon H^2(\log H)^{-3/4+\varepsilon},
 \qquad L_0(H)\gg H^2(\log H)^{-4}.
$$

Also $N(20000)=0$ and $L_0(20000)=5759$. The upper bound gives density zero among the asymptotically $3H^2/(2\pi^2)$ directions. It counts directions, irrespective of the number of points above each one.

## 2. Local restrictions

Write $\lambda_i=T-b_i$ and $\Delta=(m+2n,2m+n,n-m)$. We use $b_j-b_k=\pm r_i\Delta_i$.

**Lemma.** For every odd $p\mid r_i$, the classes $d_i,-d_j,-d_k$ are trivial locally. Any odd prime occurring in the classes occurs in exactly two, say $d_j,d_k$, and divides $\Delta_i$. If this prime exceeds three, $-3d_i$ is a square modulo it.

Put $e=v_p(r_i)>0$. Then $v_p(b_j-b_k)=e$. If $v_p(D)>0$, both $-\lambda_j,-\lambda_k$ are units with square residues. Otherwise $\lambda_i/D^2$ is a principal unit and at least one of $\lambda_j,\lambda_k$ has valuation at most $e$. For that index, say $j$, the square $r_i^2-\lambda_j$ differs from $-\lambda_j$ by a factor congruent to one. The product fixes the remaining class in both cases. An odd prime in two classes cannot divide any $r_i$. A pole of $D$ gives only even valuations. Thus the two affected roots coincide modulo $p$, giving $p\mid\Delta_i$. For $p>3$ we get $b_i\equiv4b_j$ and $\lambda_i\equiv-3b_j\ne0$, as claimed.

At two, exactly two of the $r$ are odd. For this pair $(j,k)$, a pole gives $(b_j+b_k-T)/T\equiv-1\bmod8$, while positive valuation of $D$ gives $b_j+b_k-T\equiv2\bmod4$. Thus $D$ is a unit and only $d_j,d_k$ can be even. If $w=v_2(r_i)\ge2$, the difference $b_j-b_k$ has valuation $w+1<2w$. If both valuations of $\lambda_j,\lambda_k$ were odd, the smaller would give an odd valuation for the corresponding square $r_i^2-\lambda_j$ or $r_i^2-\lambda_k$.

## 3. Counting directions

Remove powers of two and three from $\Delta_i$ to obtain $\Delta_i^\circ$. Let $E_i$ be the product of the primes greater than three shared by $d_j,d_k$. These divide $\Delta_i^\circ$. The three stripped forms are pairwise coprime by their determinants. Choose either I, $f_i=E_i$ for all $i$, or II, $f_i=\Delta_i^\circ/E_i$ for all $i$, so that $F=\prod f_i\le(2H)^{3/2}$. Put $q_i=\operatorname{sf}(f_jf_k)$, where $\operatorname{sf}$ denotes the signed squarefree representative. Modulo squares,

$$
 d_i\equiv c_i q_i\quad\text{in I},\qquad
 d_i\equiv c_i q_i\Delta_j\Delta_k\quad\text{in II},
$$

where $c_i\in\mathcal C=\{\pm1,\pm2,\pm3,\pm6\}$ and $\prod c_i$ is square. Fix these constants and the choice of representation.

Write $L=\log\log H$, $Y=H^{1/(10000L)}$, and use primes $7\le p\le Y$. Their reciprocal sum is $L+O(\log L)$ by Mertens' theorem. Omitting divisors of a nonzero integer of size $H^{O(1)}$ costs $O(\log L)$ by splitting at $(\log H)^2$. In the sieve omit $p\mid F$. Write $\chi_u(p)=(u/p)$.

For $p\mid r_l$, the reductions of the three $\Delta$ are proportional to row $l$ of the matrix below in II. The common factor cancels in pair products. Use the all-ones matrix in I. With $\epsilon_{li}=1$ if $l=i$ and $-1$ otherwise, put

$$
 M=\begin{pmatrix}2&1&1\\1&2&-1\\-1&1&-2\end{pmatrix},\qquad
 C_{li}=\operatorname{sf}(\epsilon_{li}c_i M_{lj}M_{lk}).
$$

The lemma requires three positive symbols, whose product is one. The number of permitted indices $l$ is therefore

$$
 a(p)=\frac14\sum_{l=1}^3\left(1+\sum_{i=1}^3\chi_{C_{li}q_i}(p)\right).
$$

In II, $p\parallel\Delta_i$ implies $p\mid E_i$. On the line $\Delta_i=0$, the class of $\Delta_j\Delta_k$ is $\eta_i$ with $\eta=(-1,1,1)$ by substitution. Thus forbid $p\parallel\Delta_i$ when $\chi_{-3\eta_i c_i q_i}(p)=-1$. Let $b(p)$ count these prohibitions in II and put $b(p)=0$ in I.

**Character averages.** For fixed $\delta>0$ call a squarefree $q>1$ coprime to six exceptional if $\sum_{7\le p\le Y}\chi_{cq}(p)/p>\delta L$ for some $c\in\mathcal C$. For every fixed $A>0$,

$$
 \sum_{\substack{q\le4H^2\\q\ {\rm exceptional}}}2^{\omega(q)}/q
 \ll_{A,\delta}(\log H)^{-A}.
$$

Indeed $\chi(n)=(cq/n)$ on integers prime to six, extended by zero elsewhere, is nonprincipal modulo $24q$ by reciprocity. At $\sigma=1+1/\log Y$ the prime sum is at most $\log L(\sigma,\chi)+O(1)$ by the Euler product. The errors are bounded using $\sum_{p\le Y}\log(p)/p\ll\log Y$ and partial summation with Chebyshev's bound for primes above $Y$. For $q=1,c\ne1$ this gives an upper bound $O(1)$ by periodic cancellation.

For each fixed positive integer $k$ the sum of $|L(\sigma,\chi)|^{2k}$ over such squarefree $M_0\le q<2M_0$ is $O_k(M_0)$. To see this, write $M_0=R$ and truncate at $R^{2/3}$ with error $O(R^{-1/6}\log(2R))$ by Pólya–Vinogradov [6, Theorem 9.18]. Split at $K=R^{1/(4k)}$. Enlarge the even moment of the short polynomial to all integer $q$ in the block using the same Jacobi formula. Square products of the $2k$ indices contribute $O(R\sum_h\tau_{2k}(h^2)/h^2)=O_k(R)$, where $\tau_j$ counts ordered factorizations. Other products give a nonprincipal Jacobi symbol in $q$ with period at most $\sqrt R$, costing $O_k(\sqrt R(1+\log R)^{2k})$.

For the middle polynomial enlarge its second moment similarly. Square products contribute $O(RK^{-1/2})$ by convergence of $\sum_h\tau_2(h^2)/h^{3/2}$. For nonsquares use [6] in the variable $q$, giving $O(\log(2R)(\sum_{n\le R^{2/3}}n^{-1/2})^2)$. Multiply both bounds by $(1+\log R)^{2k-2}$ to finish the moment estimate. Summing dyadic blocks, exceptional $q$ have harmonic mass $O_{k,\delta}((\log H)^{1-2k\delta})$. Cauchy with $\sum_{q\le4H^2}4^{\omega(q)}/q\ll(\log H)^4$ and large $k$ proves the assertion.

At fixed $q_i$, the total weight $1/F$ is $O((\log H)2^{\omega(q_i)}/q_i)$ by distributing its prime factors between the coprime $f_j,f_k$ and summing the square parts. Hence exceptions are negligible using the crude lattice bound below.

**Lattice sieve.** At fixed $f$, the relations $f_i\mid\Delta_i$ define a lattice of index $F$. Put $U=\sum_{p\nmid F}(3-a(p)+b(p))/p$ over our sieve primes. The number of primitive pairs satisfying the restrictions is

$$
 \ll (H^2/F)\exp(-U+o(L))W,\qquad
 W=1+\sum_i\frac{\log H}{\log(2+H/f_i)}.
$$

If only the $r_l$ restrictions are used take $W=1$ and $b(p)=0$. With no sieve the bound is $O(H^2/F)$.

Here are uniform error details. On intervals of length $X\gg H^{1/5}$ sieve out fractions $\rho_p\le6/p$ modulo $p$ or $p^2$ up to $Z=Y$. Upper Bonferroni through $J=2\lceil50L\rceil$ gives at most $O(X\exp(-\sum\rho_p))$. Indeed the normalized main-term truncation error is at most $(7L)^{J+1}/(J+1)!\ll e^{-30L}$. The product equals $\exp(-\sum\rho_p+O(1))$. The counting error is at most $(1+Z)^J Z^{2J}\le H^{0.04}$. The same estimate holds at $1\le X\ll H$ with $Z=\min(Y,X^{1/(10000L)})$. Unless the sieve is empty, the error is at most $X^{0.04}$ and $X\ge7^{10000L}$.

Choose a lattice-primitive vector $v$ of sup norm $\nu\ll\sqrt F$ by pigeonholing in a square. If any $r_l(v)=0$, all $f_i$ divide the nonzero coordinate since their coefficients there are units away from two. Then $F\ll1$ and we can take the lattice-primitive vector on the ray $(1,2)$. Complete to a basis $v,u$. Write pairs as $wu+hv$. We have $|w|\ll H\nu/F$ and for each $w$ an interval of length $O(H/\nu)$ for $h$. The central line has at most two primitive points. This proves the crude bound.

For nonzero $w$ omit primes dividing $Fw$ or any nonzero value of our six forms on $v$. Their cost is $O(\log L)$ in the exponent. For forms nonzero on $v$, the forbidden roots in $h$ are distinct modulo each remaining prime by the basis determinant and the pair determinants, which have no prime factors above three. A forbidden $r_l$ costs $1/p$, an exact valuation one on a $\Delta_i$ costs $1/p-1/p^2$. Apply the interval estimate since $\nu\le H^{4/5}$.

At most one $\Delta_i(v)$ vanishes. In that case $v$ is a primitive integer vector along its line times $F/f_i$, since the two other forms take values $\pm3$ on the primitive vector. Hence $\Delta_i(wu+hv)=\pm f_iw$. Sieve these deferred restrictions on $w$ at scale $X\asymp2+H/f_i$ after the uniform bound on $h$. The missing prime tail costs at most $\log(\log H/\log(2+H/f_i))+O(\log L)$ in the exponent. This explains $W$. Dyadic intervals for $H/f_i$ give $\sum_{f_i\le2H}W/F\ll(\log H)^3(1+L)$ over all triples.

**Weight in I.** For $p\mid f_i$ we require $\chi_{-3c_i f_j f_k}(p)=1$. We claim that the resulting total weight $1/F$ is at most $\exp(3L/2+o(L))$. Reorder the indices and their constants with $s=f_1\le f_2\le f_3$. Place the last two in dyadic intervals with lower endpoints $2^v,2^w$, $0\le v\le w\ll\log H$. Put $Z=2^{v/(10000L)}$. If $Z<7$, the trivial weight $O(1+v)$ is $\exp(o(L))(1+v)^{-1/2}$.

Otherwise fix $s<2^{v+1}$. Among primes from seven to $Z$ dividing $s$, keep up to $\lceil10L\rceil$ of them. Each permits at most half the residue pairs for the two large variables by coprimality and the required sign. For primes not dividing $s$ forbid the two disjoint events where exactly one large variable vanishes modulo $p$ and its required sign fails. The forbidden fraction is $(p-1)/p^2$, giving product $\le\exp(o(L))/(1+v)$ by Mertens. Impose the retained divisors of $s$ exactly and use Bonferroni as above on the others. For modulus $d\le Z^{J+\lceil10L\rceil}$ the absolute error divided by rectangle area is $O(d/2^v+d^2/2^{v+w})$ by residue counting. Summing over at most $(1+Z)^J$ terms gives $O(2^{-0.9v})$, negligible here.

If $\omega_Z$ counts those prime divisors between seven and $Z$, then by Euler products

$$
 \sum_{s<2^{v+1}}2^{-\omega_Z(s)}/s\ll(1+v)(\log Z)^{-1/2}.
$$

Truncating the count adds $O((1+v)2^{-10L})$. Thus the whole rectangle contributes at most $\exp(o(L))(1+v)^{-1/2}$. Summing over $v,w$ proves the claim.

**Combining the bounds.** Discard exceptional indices as above. If every $q_i>1$, the sum of $a(p)/p$ is at most $(3/4+9\delta/4)L+o(L)$. In I combine with the weight estimate. In II the sum of $b(p)/p$ is at least $(3/2-3\delta/2)L+o(L)$ by the three negative-symbol tests. Combining with the sum of $W/F$ gives in either case at most $H^2\exp((-3/4+15\delta/4)L+o(L))$.

If exactly one $q_i=1$, the constant column has at most two square entries. Indeed before column multiplication by $c_i$ the matrices of classes are

$$
 \begin{pmatrix}1&-1&-1\\-1&1&-1\\-1&-1&1\end{pmatrix},
 \qquad
 \begin{pmatrix}1&-2&-2\\2&-1&-2\\2&-2&-1\end{pmatrix}.
$$

Thus $\sum a(p)/p\le(5/4+6\delta/4)L+o(L)$ and $f_j,f_k$ are squares, giving weight $O(\log H)$. Use just the $r_l$ restrictions. If two $q_i=1$ then all $f_i$ are squares and the weight is bounded. At least two rows contain a nonsquare since the rows are distinct. In each such row one fixed nonprincipal character must be positive, allowing weight at most $L/2+o(L)$. Hence $\sum a(p)/p\le2L+o(L)$. Taking $\delta<\varepsilon/10$ proves the upper bound.

## 4. Lower bound and failures of the Hasse principle

Take $d=(1,-1,-1)$ and $z=m+n$. The seven expressions are

$$
 T,\ T-m^2,\ n^2-T,\ z^2-T,\ m^2+n^2-T,\ m^2+z^2-T,\ n^2+z^2-T.
$$

For odd $p$ with $p^3\mid m$ and $p\nmid n$, take $T=n^2-p^2$. The four expressions starting at $n^2-T$ become principal units on division by $p^2$. The others are units with square residues. At two use $2^9\mid m$, odd $n$, $T=n^2-16$ and divide the same four by 16, getting units congruent to one modulo eight. For $p\equiv1\bmod4$ take $T=p^{-2}$.

For $p>130000$ congruent to three modulo four it suffices that

$$
 p\nmid(n-m)n(n+m)(n+2m).
$$

No root of a positive-slope form coincides with a root of a negative-slope form. For zero use that $-1$ is nonsquare. For $m^2$ the differences are $z(n-m),n(n+2m),n^2,z^2,2nz$. Merge duplicates of equal sign. Sum $\prod_i(1+\chi(L_i(T)))$ over the field for the remaining forms and the quadratic character. By the Weil bound [7, Theorem 5.41] terms with $j$ distinct roots cost at most $(j-1)\sqrt p$ each. Removing all roots leaves at least

$$
 p-\sum_{j=1}^7\binom7j(j-1)\sqrt p-7\cdot128=p-321\sqrt p-896>0.
$$

Thus unit solutions lift. Fix $M=2^9\prod_{3\le p\le130000}p^3$ over primes. Put $m=Ma,n=1+Mb$ with $H/10<m<H/8$ and $H/3<n<H/2$. Require the four factors of the nondivisibility condition to be prime. They have pairwise nonparallel linear parts, complexity at most two by singleton partition, and no local obstruction since all are one at the origin. Green and Tao [8, Corollary 1.7] give $\gg_M H^2/(\log H)^4$ pairs. Higher prime powers contribute only $O_M(H^{3/2}(\log H)^5)$ in the weighted count. Since $n$ is prime and larger than $m$, these directions are primitive. All four primes are one modulo four. The local constructions apply everywhere with any interior $T$ over the reals. The prime $z$ excludes squarehood of $2mz$ and $2nz$, so neither endpoint explains this lower bound.

**Example.** Take $m=1428005810778624$, $n=1938339097713421$. The four terms factor in order as

$$
\begin{aligned}
&510333286934797,\qquad 13\cdot21193\cdot7035483769,\\
&5\cdot97\cdot6940917337097,\qquad 197\cdot24336805681577.
\end{aligned}
$$

All prime factors are one modulo four. Up to 130000 use the first construction at $2,3,7$, the pole at 6055 primes and unit solutions at 6101 more. The largest first successful $D$ among the latter is 544. See explicit.py.

Yet $\Lambda(T)(B_2-T)$ cannot be a nonzero rational square. The transformation of §5 gives an elliptic curve with roots

$$
 0,\quad (n^2-m^2)m^2,\quad (z^2-m^2)(m^2+z^2-n^2).
$$

Its rank upper bound is zero and torsion is $(\mathbb Z/2)^2$ by [9]. At the endpoints the required $2nz$ or $2mz$ fails to be square. Real signs require $b_1\le T\le b_2$ at finite points. At infinity $(B_i-T)/T$ would require $-1$ square.

Take the smooth projective normalization obtained by adjoining the five square roots of $T,B_i-T,\Lambda(T)$ or the seven above. In each case the finite zero sets are disjoint and simple, giving geometric independence. The eight branch values including infinity have inertia two. Riemann–Hurwitz gives genera 33 and 129 respectively. Both curves have points everywhere locally off the branch locus and neither has a rational point.

## 5. Exhaustion through height 20000

Start from $(1,-1,-1)$. For each odd prime dividing $\Delta_i$ allow multiplication of the other two classes by it modulo squares. Allow two when $r_i\equiv2\bmod4$. This is exhaustive by §2. At odd primes through 251 test all square residues $T$ including zero, requiring square residues of $B_i-T$. If $T-b_i$ is a unit require its class to match $d_i$. Leave vanishing residues unrestricted. A pole requires all three classes trivial and $-1$ square. Normalizing the pair modulo $p$ by a common unit scales all expressions by a square.

This leaves 5799 labels on 5783 of 60795197 directions. At $T=b_i$ for $i=1,2$ fix the other two classes by the differences. The only extra test is squarehood of $2rz$, where $r$ is the other member of $m,n$. Each passing label yields open local points by taking

$$
 T=b_i+(b_i-b_j)(b_i-b_k)u^2
$$

with sufficiently small nonzero local $u$. The real displacement is inward. Independently enumerate $(r,z)=(2a^2,b^2)$ or $(a^2,2b^2)$ with coprimality, $0<r<z$ and $2r\ne z$. We get 1692 labels at $m^2$ and 4083 at $n^2$, with 16 directions in both lists. The remaining 24 labels fail modulo 256 on every odd square residue of $T$, even allowing zero outputs. This proves the local count.

**Global certificates.** In order from zero to six take roots and coefficients

$$
 (0,1),(b_1,d_1),(b_2,d_2),(b_3,d_3),(B_3,-1),(B_2,-1),(B_1,-1).
$$

Each pair $(a,h_a)$ requires $h_a(T-a)$ a nonzero square. With three selected roots $a,b,c$ and coefficient product $h$ set $u=h(b-a),v=h(c-a)$. With a fourth root $e$ set $u=h(b-a)(c-e),v=h(c-a)(b-e)$. Both give $y^2=x(x-u)(x-v)$ with $y\ne0$. For three use $x=h(T-a)$. For four use $s=1/(T-e)$, multiply the square by $s^4$, translate the root $-1/(e-a)$ to zero and scale both coordinates by the cubic leading coefficient $h(e-a)(e-b)(e-c)$.

We use the unconditional second entry of PARI ellrank and require every cyclic factor of elltors to have order at most two [9]. A zero upper bound excludes the point. Three roots suffice for 5601 labels and four for 195 more.

For the last three select $(K,e)$ of index $t_0$ with $e=\pm1$. Set $T=K+eN^2$ so the new expressions are $h_l(N^2-R_l)$ with $(R_l,h_l)=(e(a_l-K),eh_{a_l})$. In each case $R_1=A^2,R_2=B^2$ with positive integer roots. The class $d$ of $(N-A)(N-B)$ is supported on $2ABh_1h_2$. Outside this support opposite factors cannot vanish together and at poles the valuations cancel modulo two.

Test signed squarefree divisors at odd primes through 223. For integral $N$ check each unit $N^2-R_l$ against $h_l$. For $N-A$ use its residue if a unit, otherwise the class of $h_1/(N+A)$ if that denominator is a unit. Leave unrestricted if both vanish. Do the same for $B$. A pole requires trivial classes of all $h_l$ and $d$. The surviving rows with $m,n,t_0$ and the two values of $d$ are

$$
\begin{aligned}
 &(1152,4777,0,-51142562,9554),\\
 &(3872,4049,0,-5385170,8098),\\
 &(32,10993,4,-11009,1).
\end{aligned}
$$

The respective pairs of tags are 005 and 115, 004 and 016, 000 and 110. For digits $\alpha,\beta,l$ set $a=(-1)^\alpha A,b=(-1)^\beta B,C=R_l$ and $H_0=\operatorname{sf}(d h_l h_1^\alpha h_2^\beta)$. Changing the sign of a chosen root multiplies its class by the corresponding $h_i$. Thus $H_0(N-a)(N-b)(N^2-C)$ is a nonzero square. Invert at $a$ as before. With $r=a-b,u=a^2-C$ the cubic before scaling is $H_0(1+rs)(1+2as+us^2)$. All six curves have rank upper bound zero and torsion of order two. This finishes Theorem 1.

## 6. Families of arbitrary genus

**Theorem 2.** Set $K=\mathbb Q(t)$ and $r=(t,1,t+1)$. Suppose a finite extension $F/K$ contains the five nonzero square roots in §4 for some $T\in F$. Then $d=[F:K]$ is even and at least four. Every $N_{F/K}(T-b_i)$ is square in $K$. This applies to the degree of any nonconstant direction on a curve carrying the roots.

At $0,-1,\infty$ divide $r,D$ by $t$ at infinity only. The local argument of §2 works in every completion upstairs, including ramification, since residue characteristic is zero. Exactly one $r_l$ vanishes, with $l=1,3,2$ respectively. The local classes of $\lambda_l,-\lambda_i$ for $i\ne l$ are trivial. Taking products of local norms gives trivial classes of $D_l,(-1)^dD_i$ downstairs where $D_i=N_{F/K}(\lambda_i)$.

Elsewhere odd valuations can occur only at pair collisions. The two parities agree upstairs and remain equal on summing with residue degrees. Thus modulo squares

$$
 D_i=c_i\Delta_j^{e_j}\Delta_k^{e_k},\quad
 \Delta=(t+2,2t+1,1-t),\quad e_i\in\{0,1\}
$$

with rational constants. Even valuations at infinity force all $e_i$ equal. If all are one, the ratio of the leading coefficient at infinity to the value at zero for the displayed representative of $D_1$ has class $-2$, impossible for $(-1)^d$. Thus all vanish. The same comparison forces even $d$, and all constants are square.

We need the groups over $K$ of $E:Y^2=\Lambda(X)$ and $E_i:Y^2=(B_i-X)\Lambda(X)$ with origin at the root $B_i$ for the quartic. Both consist of their four points killed by two. Put $t=M/N,Z=M+N$ and rescale to roots built from $M,N,Z$. Permuting $M,N,-Z$ induces fractional linear changes and common scalings, so take $i=1$. In the models of §5 the nonzero roots for $E$ are $u=N^2-M^2,v=Z^2-M^2$. For $E_1$ they are $N^2u,Z^2v$ with difference $2MNZ(M+2N)$. Both root ratios are nonconstant.

Use Gusić and Tadić [10, Theorem 1.1] at $s=0$ with $(M,N)=(5+2s,7+3s)$ and $(6+s,11+2s)$ respectively. The substitutions are unimodular. Every squarefree divisor of a product of two root differences is supported on $M,N,Z,N-M,M+2N,2M+N$ and in the second case also the constant two. Their values are

$$
 (5,7,12,2,19,17),\qquad (6,11,17,5,28,23,2).
$$

All 63 and 127 nonempty subset products are nonsquares by prime parity. A negative sign also precludes a square. Specialization is injective. The specialized nonzero roots are $(24,119)$ and $(10285,73117)$. Both groups have rank zero and torsion $(\mathbb Z/2)^2$ by [9] and specialize.py.

If $d=2$ let $\sigma$ be conjugation and $P=(T,\sqrt{\Lambda(T)})$. If its trace were $(b_i,0)$, addition would give

$$
 (T-b_i)(\sigma T-b_i)=(b_i-b_j)(b_i-b_k).
$$

The left side is square and the right has a simple zero at $\Delta_j=0$. Hence the trace vanishes and $T\in K$. Both $\Lambda(T)$ and $\Lambda(S-T)$ are nonsquares in $K$ by the group of $E$. Since $\Lambda(S-T)=\prod(B_i-T)$, choose a nonsquare factor $B_i-T$. It and $\Lambda(T)$ become square in the same quadratic extension, so their product is square in $K$. This gives a nonbranch point of $E_i(K)$, a contradiction.

## 7. The other projection and a class number certificate

**Theorem 3.** On a smooth projective geometrically integral curve over the rationals take functions $A,b$ with $\deg A=2$. Set $k=A^2-1$, $r=(A-2)^2$, $s=(A+2)^2$. Require the four nonzero squares

$$
 b,\quad k(b-1)+4,\quad (k+2)(b+1)-4,\quad J=k(b-1)(b-r)(b-s)
$$

in its function field and a rational point with finite $A>3$ and $1<b<r$. Then the genus is at least 1827.

Here $A=(W+U)/x$ where $U^2=x^2+y^2-1$, $W^2=x^2+(x+y)^2-1$ with positive roots and $b=((W-U)/x)^2$ on the real chart [2]. This is a different map from §6. The following proof uses the detailed technical appendices C and S supplied with the paper. Their mathematical text is in Russian. The numbering within each appendix is local.

By [4] and [5, Theorem 1] and the degree enumeration in C, application.md §1, only the signed section $(2,17)$ remains below 1827. The simultaneous descent on its homogeneous factors has 333 variables, a kernel of dimension 40 and two survivors across 18 sign choices. Both force squarehood of the monic degree-forty factor $g$ with constant term 3937 given in C, g.txt. The resulting argument needs all rational abscissas on $y^2=g(x)$, rather than only those in a height range.

**Class number.** Let $K$ now denote the root field of $g$, of signature $(8,16)$ and discriminant $D$ given in C, base.log. Suppose the ordinary class number is $d>1$. Subtract the explicit formula [11, equation (1)] for $K$ from that of its ordinary Hilbert class field and divide by $d-1$. The pole terms cancel. Abelian factorization cancels the base zeros with multiplicity. The prime-power coefficient at an ideal of norm $q$ and class order $f$ is $(d\,\mathbf{1}_{f\mid j}-1)/(d-1)$ at $q^j$. It is one on principal ideals and at least minus one elsewhere.

Use $G$ equal to the normalized autocorrelation of the 27-step function of width $3/4$ in C, README §3. The test is $G(x)/\cosh(x/2)$. Each remaining zero contributes nonnegatively since the Fourier transform of $G$ is nonnegative and that of $\cosh(ux)/\cosh(x/2)$ is $2\pi\operatorname{Re}\operatorname{sech}(\pi(t+iu))\ge0$ for $|u|<1/2$. At equality the ratio is constant. The support ends at $81/4$.

All 283557 prime ideals of norm at most four million are principal by the initial generators and induction of C, README §4. Each subsequent witness vanishes at exactly one specified root above $p$ and has absolute norm $pm$ where each prime factor $l$ of $m$ is strictly less than $p$, and $l^{v_l(m)}$ for $l>3$ is at most four million. Thus every other ideal factor is covered by induction on the underlying rational prime or lies above two or three, already covered. Write $S_+,S_-$ for the sums of $4\log(q)G(j\log q)/(1+q^j)$ on the two sides of this cutoff. The explicit formula requires

$$
 S_+-S_-\le\log D-40(\gamma+\log(4\pi))-8+
 \int_0^\infty(1-G(x))\left(\frac{40}{\sinh x}+\frac4{\cosh^2(x/2)}\right)dx.
$$

Directed interval estimates in C, README §5 put left minus right strictly above 0.2339. A second test with 54 intervals gives a margin above 0.3072 using the same principal ideals. This contradiction proves class number one without a zero hypothesis.

**Local division.** We give the proof structure to identify precisely what each finite certificate establishes. Write $B$ for the genus-19 Jacobian. Class number one makes the descent image representable by units away from two and three after removing squares and scalars. The 32 unit classes in C, application.md §2 have full rank at two before removing scalars and contain all three local scalar classes. The kernel of the descent modulo doubles, globally and locally, is generated by the difference of the two infinities by [12, Theorem 11.3]. That difference remains nontrivial locally. This proves injectivity of $B(\mathbb Q)/2\to B(\mathbb Q_2)/2$.

Adjoining local two-torsion raises the unit image rank to 33. The invisible nonzero torsion class $\tau$ has a local half $U$ from the polynomial identity of C, application.md §3, raising the rank to 34. The remaining disks are centered at infinity, $-2$ and $-1$. Inverting about each finite center as in §4 of that appendix reduces to a parameter $t$ of valuation $k\ge2$. In each model let $D_0$ denote the infinity difference. The formal Picard calculation in that section makes the point class, modulo rational multiples of $D_0$, equal to $2^{k-1}L$ with $L=\pm L_0+E_0$. Here $E_0$ has zero descent image and $L_0$ is the half computed over the parameter 4. The three interpolation certificates of §5 raise the rank to 35 upon adjoining its image.

For clarity, take the least $j\ge0$ for which $2^jL$ is rational. Rank 35 excludes $j=0$. If $j>0$, injectivity gives a rational half equal locally to $2^{j-1}L+T$ for some two-torsion $T$. Rank 35 again excludes $j=1$. For $j>1$ the torsion image must be in the unit space. Minimality excludes zero and the torsion calculation leaves $T=\tau$. The half is locally divisible by two again, so injectivity produces a rational class $2^{j-2}L+U+T'$ with $2T'=0$. This contradicts rank 35 for $j=2$ and rank 34 otherwise. Only the centers remain, giving $(-2,\pm1),(-1,\pm128)$ and two infinities. None gives finite $|A|>3$, proving Theorem 3.

Appendix S, §§8–9 further excludes $(7,\pm16)$ unconditionally. The remaining $(4,\pm17)$ are excluded if the two degree-34 fields specified there by constant terms 79 and 170479 have odd class numbers. Its explicit zero conditions also suffice, in particular under GRH for the nontrivial quadratic ordinary class characters of these two fields. Under that additional hypothesis the bound becomes 1874. The earlier condition on a degree-forty field in S is discharged by C. This order of dependence supersedes the preliminary status in S.

## 8. Reproduction and scope

The supplement includes the direction verifiers in checks, the two technical appendices and a manifest for the large files. Run the shell script in checks named verify.sh with C++17 and Python with cypari2. It rebuilds the local list, compares every label, cross-checks 15628 directions with a second implementation and verifies all selected curves. Compare the output with expected.log. We used Python 3.13.18, cypari2 2.2.9 and PARI 2.17.4. For the other projection use SageMath 10.10 with SymPy, C++17 and PARI headers. The instructions in the supplement distinguish core runs using stored counts from complete recomputation. The large tables have a public fixed source [13]. Appendix S includes an independent topic, the coordinate change for order four previously shared in discussion 341. It is not used here.

The density bound allows exceptional rational points. The degree restriction assumes the roots belong to the family field. Neither genus bound covers arbitrary isolated points. The general septuple question remains open. Mikita Aharodni directed this work. OpenAI Codex assisted with mathematics, writing, code and checks. No formalization or external peer review is claimed.

## References

[1] A. Dujella, M. Kazalicki, M. Mikić and M. Szikszai. There are infinitely many rational Diophantine sextuples. IMRN 2017 (2), 490–508. https://doi.org/10.1093/imrn/rnv376

[2] M. Aharodni. Independent square classes and two descents for rational Diophantine tuples. rStation 306 v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/306/v1

[3] M. Aharodni. Quadratic covers of the order-three product problem for rational Diophantine triples. rStation 309 v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/309/v1

[4] M. Aharodni. A genus bound of 1347 for the order-three product problem. rStation 313 v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/313/v1

[5] M. Aharodni. A genus-seven obstruction and a genus bound of 1755 for the order-three product problem. rStation 315 v1, 2027. https://rstation.ai/problems/diophantine_septuple/papers/315/v1

[6] H. Montgomery and R. Vaughan. Multiplicative Number Theory I. Cambridge University Press, 2007, Chapter 9. https://doi.org/10.1017/CBO9780511618314

[7] R. Lidl and H. Niederreiter. Finite Fields. Second edition, Cambridge University Press, 1997. https://doi.org/10.1017/CBO9780511525926

[8] B. Green and T. Tao. Linear equations in primes. Annals of Mathematics 171 (2010), 1753–1850. https://arxiv.org/abs/math/0606088

[9] The PARI Group. PARI/GP 2.17.4, functions ellrank and elltors. https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html#ellrank

[10] I. Gusić and P. Tadić. Injectivity of the specialization homomorphism of elliptic curves. Journal of Number Theory 148 (2015). https://arxiv.org/abs/1409.7189

[11] K. Belabas and E. Friedman. Computing the residue of the Dedekind zeta function. Preprint, 2013. https://arxiv.org/abs/1305.0035

[12] B. Poonen and E. Schaefer. Explicit descent for Jacobians of cyclic covers of the projective line. J. Reine Angew. Math. 488 (1997), 141–188. https://math.mit.edu/~poonen/papers/descent.pdf

[13] M. Aharodni. Order-three direction and class number certificates. Fixed data release, 2027. https://github.com/qqhgdkktu/mathematical-proofs/tree/418fbb16fab60c0c5b39e2e50aa42a10276979be/tasks/diophantine-septuple/order-three-directions
