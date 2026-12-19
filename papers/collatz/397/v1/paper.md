# When all small Collatz wait approximants lose rank at one base

## 1. The question at a prescribed base

The formal shortcut Collatz branches in the coordinate $y=-x-1$ are $(y-1)/2$ and $3y/2$. A zero followed by $j$ ones has inverse
$$
       f_j(y)=1+2\rho^j y,\qquad \rho=2/3,\qquad I=(1,3/2).
$$
For $j\ge5$ these maps take $I$ into $I$. From an integer, reaching a dyadic $x$ of reduced denominator $2^d$ in this coordinate costs at least $d$ letters. This gives a preparation problem in the signed comparison of [1]. Take a base length $t\ge5$ and waits $t+e_i$ with $e_i\in\{0,1\}$. With
$$
 a=2\rho^t,\qquad s_i=\sum_{j=1}^i e_j,\qquad
 F_N(z)=\sum_{i=0}^{N-1}\rho^{s_i} z^i,
$$
a dyadic entrance into the prescribed $N$ inverse blocks satisfies
$$
                x=F_N(a)+a^N\rho^{s_N}y_N,\qquad y_N\in I.             \tag{1}
$$
Does $Nt=O(d+1)$ follow with an absolute constant?

The pointwise estimate [2] uses dominance of leading coefficients. The simultaneous estimate [3] holds a pattern fixed and bounds the sum of exceptional base lengths. Neither settles the question at one prescribed base. In [3, §5], every small quadratic auxiliary vanishes at $(a,x)$ if preparation is sufficiently cheap. So any three coefficient rows have determinant vanishing at $a$. A possible strategy is to find enough independent rows to force a nonzero determinant there.

We separate two issues. **Theorem 1** uses a larger number of powers of $X$ to show that loss of rank over the function field forces an irreducible quadratic relation of much lower degree in $z$, with rational roots after evaluation and prescribed behavior at the prime $2$. This applies to the actual waits. **Theorem 2** addresses the alternative where full rank holds over the function field. We construct a dyadic example in a relaxed class, keeping every coefficient in the same cyclic group, discrepancy below logarithmic scale, and the increment restriction outside a set of density zero. At a single base, all small rows vanish on the same dyadic for arbitrarily large orders, even in the original quadratic system. The unrestricted basis has determinant a power of $z$ up to a scalar. Thus the height restriction can change the rank after evaluation even in the absence of a formal rank defect.

The **corollary in §3** changes the system to depend on the supplied dyadic. Full formal rank and simultaneous cancellation then follow together from any cheap entrance, even for genuine waits.

The relaxed example uses backwards jumps of $ti+s_i$. It does **not** answer the question for genuine waits. It identifies a property lost when one replaces exact admissibility by bounds on the coefficients and the frequency of the two ratios.

The proof uses polynomial bases of the kind studied in [4] and a Hankel matrix on successive powers, related to the approximation problems in [5]. The Hankel argument in [6, §5] is for a sequence of signs controlling a growing integer trajectory. Here the matrix entries are polynomials and the rank bound comes from contact at zero. The construction in §4 combines a series of degree three modulo seven with an irrational rotation controlling the real value.

## 2. An alternative for genuine waits

**Theorem 1.** Assume the binary wait setting of (1) with at least $L$ waits, $L\ge 1000$ a multiple of $100$, $t\ge10^8$, and $d\le tL/10^5$. All size logarithms are to base two. Use
$$
 F=\sum_{i<L}(2/3)^{s_i}z^i,\quad a=2(2/3)^t,\quad D=128,\quad m=35L/100,\quad b=\lfloor tL/100\rfloor.
$$
Here $s_i$ counts the longer waits in the first $i$ positions and $x$ is the dyadic entrance. More generally the conclusions hold for any **integers** $0\le s_i\le i$ with the same $d$ bound and $|x-F(a)|\le (2^{1/10}a)^L$, even without a wait interpretation.

Consider all integral $P(z,X)$ of degrees at most $(m,D)$, maximum absolute coefficient at most $2^b$, with $z^L\mid P(z,F)$. Regard them as rows of $D+1$ polynomials. Every row vanishes at $(a,x)$.

* If these rows span over $\mathbb Q(z)$, some maximal minor divided by $z^L$ is nonzero. All such quotients vanish at $a$. With **no height restriction** and the same degree bounds the quotients have no common nonzero root.
* Otherwise there is an irreducible quadratic $A+BX+CX^2$ over $\mathbb Q(z)$ with integral polynomial coefficients, of degree in $z$ at most $n/393$ and maximum coefficient at most $2^{110n}$, for some $17L/25<n\le L$. It vanishes modulo $z^n$ at $F$. At $a$ it has two distinct rational roots $x,x'$ and
$$
                   v_2(x'-F(a))\ge 9nt/10.
$$

Thus formal rank loss in this larger system cannot be explained by a short linear recurrence. The two possibilities leave open a common specialization failure at the prescribed base. The result concerns the large absolute $t$ range, even when $L$ is arbitrarily large relative to $t$.

**Proof.** In the more general setting, $1+(2/3)a-(2^{1/10}a)^L\le x\le 1/(1-a)+(2^{1/10}a)^L$ still places $x$ in $(1,2)$. For any row, substitution at $(a,F(a))$ costs at most $2^{b+6L}a^L$ in absolute value. Indeed the coefficients of $F^i$ in order $j$ are bounded by $\binom{j+i}{i}\le2^{j+i}$, and one can sum the tail geometrically. Replacing $F(a)$ by $x$ costs at most the same amount by the stated error bound, since both are below two. Clearing with $3^{tm}2^{Dd}$ gives an integer with log magnitude, if nonzero, at most
$$
         b+7L+1+(8/5)tm+Dd-(7/12)tL<0.
$$

Write $K_j$ for the unrestricted rational space with degree bounds $(j,D)$ and the same contact. The short rows span a rational subspace of $K_m$ of codimension less than $L/100$. To see this, use just $u$ independent contact equations, with $u\le L$. Upon clearing by $3^L$, entries are bounded by $2^{4L}$. In degree $i$ the denominator divides $3^i$ because indices in each product sum to at most $i$. For $p=(D+1)(m+1)$, the box $\{0,\ldots,2^b\}^p$ has at most $2^{(b+6L)u}$ images. If the span of the differences within fibers has dimension $k$, every fiber has at most $(2^b+1)^k$ elements by projecting onto $k$ independent coordinates. Thus $p-u-k\le6L^2/b<L/100$. Every row in $K_{34L/100}$ therefore belongs to the **function-field** span of the short rows. For a nonzero row its first $L/100+1$ shifts are rationally independent, so a nonzero polynomial multiple lies in their rational span.

The unrestricted contact module has a polynomial basis of determinant $z^L$ up to a constant, from the rows $z^L,X^i-F^i$ for $1\le i\le D$ (with $z^L$ taken once). Choose a basis with independent leading row vectors. A dependence allows cancellation of one row's leading term by monomial multiples of rows of at most its degree, decreasing total degree until this is achieved. Then the degrees sum to $L$, and the degree of a combination is the maximum of the individual degrees plus the respective multiplier degrees. In particular, if $K_m$ spans over the field, every basis row has degree at most $m$. This proves the assertion about unrestricted minors. For the short rows use the evaluated equality and add to column zero the other columns multiplied by $F^i$ to see the $z^L$ divisibility.

## 3. What a formal defect implies

Suppose the short rows do not span. One basis row has degree $>34L/100$. The signed maximal minors of the other $D$ rows give a nonzero vector $(B_0,\ldots,B_D)$ of degree $<66L/100$ with $B_i\equiv B_0 F^i\bmod z^L$, by the same column operation. Divide out the common initial power $z^h$ and use the same symbols. Now $n=L-h>34L/100$, $B_0(0)\ne0$, and
$$
 B_i\equiv B_0 F^i\bmod z^n,\qquad u_*=\max_i\deg B_i<n-34L/100<2n/3.
$$
Every three-row minor of the matrix $(B_{i+j})_{0\le i\le D-2,\,0\le j\le2}$ vanishes. It has degree at most $3u_*<2n$ and is divisible by $z^{2n}$ by subtracting $F^j$ times column zero from each later column.

If $(B_0,\ldots,B_{D-1})$ and $(B_1,\ldots,B_D)$ are proportional, $B_i=B_0(p_1/q_1)^i$ with coprime polynomials. Then $q_1^D\mid B_0$, $\max(\deg p_1,\deg q_1)\le u_*/D$, and $q_1F-p_1$ vanishes to order $n$. Otherwise take a primitive nonzero kernel row $(A,B,C)$ of the three-column matrix, meaning its product with each row is zero and its entries have no common polynomial factor. Its $D-2$ shifts in $D$ slots are independent and span the orthogonal complement of the two independent rows just displayed. Their maximal minors are proportional, up to signs, to the complementary two-row minors by linear algebra. The shifted minors have gcd one since the shifts remain independent after every finite specialization, by primitivity. The largest degree of such a minor is $(D-2)\max(\deg A,\deg B,\deg C)$, using the independent shifts of the leading vector. The proportionality factor taking the shifted minors to the complementary minors is polynomial by the gcd assertion. It is divisible by $z^n$ because all the two-row minors are divisible by $z^n$. Hence
$$
              \max(\deg A,\deg B,\deg C)\le (2u_*-n)/(D-2)< (n-0.68L)/126 < n/393 .
$$
The first kernel equation implies $A+BF+CF^2\equiv0\bmod z^n$. In this case $n>0.68L$. The weaker $n/63$ suffices below.

In either case we have a primitive irreducible factor $P_0$ of positive $X$-degree $j\le2$, of $z$-degree at most $n/63$, with contact at least $n/2$ for $j=1$ and at least $n$ for $j=2$. Indeed degrees add and the primitive polynomial has no factor in $z$ alone. An equation independent of $X$ would have order at most its degree.

To bound its height, construct a nonzero integral row $T$ of degrees at most $(\lfloor n/8\rfloor,j)$ with coefficient bound $2^{100n}$ and contact $\lfloor n/5\rfloor$ for $j=1$ or $\lfloor n/3\rfloor$ for $j=2$. The same box count works with at most $8$ equations per surplus variable and at most $6n$ bits of overhead per equation. The resultant in $X$ with $P_0$ has order at least the smaller contact by the polynomial Bézout identity, yet degree at most $j(n/8+n/63)$, strictly smaller. Thus $P_0$ divides $T$ with multiplier depending only on $z$. Take $P_0$ integral and jointly primitive. Gauss's lemma and the integer factor bound in [3, §4] give the stated coefficient bound. Indeed each nonzero coefficient polynomial of the primitive factor divides the corresponding integer polynomial of $T$, so its coefficient bound is at most $2^{n/8}(1+n/8)2^{100n}$.

The same real argument as above gives $P_0(a,x)=0$, since the log bound is at most
$$
       117n+1+(8/5)tn/63+2d-(7/12)tn/2<0.
$$
Here one may use the coefficient estimate through order $n$ and sum the rest with $|[z^i]F^j|\le2^{i+j}$ independently of $L$, using $(2^{1/10}a)^L\le(2^{1/10}a)^n$. The polynomial cannot vanish identically at $a$ by primitivity. If linear there with leading coefficient $B(a)$ then
$$
 (t+1)n/2\le v_2(P_0(a,F(a)))=v_2(B(a))-d.
$$
This contradicts the size of the nonzero integer $3^{t\deg B}B(a)$, whose log magnitude is at most $110n+1+(8/5)tn/63$. Thus $j=2$ and $C(a)\ne0$. The same upper bound applies to $v_2(C(a))$, so factoring at $a$ gives $v_2(F(a)-x')\ge n(t+1)+d-v_2(C(a))\ge9nt/10$. Since $F(a)$ is a unit and $x$ is not, the roots are distinct.

The quadratic case gives $n>0.68L=17L/25$ as claimed. The contact is measured after substituting $F$. A multiple of the quadratic may have additional contact without any common power of $z$ in its coefficients. For example, if its contact is $n$, its square already has contact at least $L$ by $2n>L$.

### Varying the degree with the denominator

**Corollary.** Keep the hypotheses and the quantities $L,t,d,m,b$ of Theorem 1, including the more general option for the profile. Keep integral coefficients, the contact condition and the height bound. Replace $D$ and impose an additional condition as follows.
$$
 D=2+\left\lceil\frac{3tL}{5d}\right\rceil,\qquad
                      P(z,x)\in\mathbb Z[z].                            \tag{2}
$$
The second condition means coefficientwise integrality, with $z$ still an indeterminate. Then the short rows **always span** over $\mathbb Q(z)$, yet every one vanishes at $(a,x)$. Without the height bound there is still a basis up to constant rescaling with monomial determinant.

This system depends on the supplied dyadic. Its purpose is to separate formal rank from the failure at one base, including for genuine waits. Integrality alone does not impose the zero at $a$.

**Proof.** We have $0<x-1<2a$, so $d>7t/12-3$ and $128\le D\le2L$. The real bound of §2 applies also with this $D$. In detail, the coefficients of $F^i$ at order $j$ are bounded by $2^{j+2L}$, and $2(m+1)(D+1)^2<2^{2L}$ for $L\ge1000$. The geometric tail from order $L$ costs at most $2^{b+6L}a^L$. Replacing $F(a)$ by $x$ costs at most the same amount, using $|x|,|F(a)|<2$ and the error in Theorem 1. Now $3^{tm}P(a,x)$ is integral. There is no $Dd$ term in the upper bound for its size, which again forces zero.

Write $x=u/2^d$ in lowest terms. In the box count use the $X$-basis
$$
                    1,\quad (2^d X-u)X^i\quad(0\le i<D).
$$
Choose nonnegative integer coefficients up to $2^{b'}$ where $b'=b-d-2$. Differences give rows of coefficient bound $2^b$ in the original coordinates and satisfy (2). The change is invertible over $\mathbb Q$, so count in the original rational contact space. Through order $L-1$, multiplying by $3^L$ clears the equations and gives entries at most $2^{d+5L+2}$. The number of columns is at most $3L^2$. Thus the codimension of the rational span in $K_m$ is bounded by
$$
                     \frac{(d+8L)L}{b'}< L/100 .
$$
Again the shifts put $K_{34L/100}$ in the function-field span. Clearing denominators of any unrestricted polynomial basis by a constant can enforce (2).

If formal rank fails, §3 up to the contact bound still applies. The height proof for an irreducible factor uses only its degree at most two in $X$, independently of $D$. Consequently there is a quadratic of degree $q$ in $z$ satisfying
$$
                q<\frac{n-0.68L}{D-2}\le\frac{8d}{15t}
$$
with $C(a)\ne0$ and $x$ a root. Here $q>0$ since a constant-coefficient irreducible quadratic cannot have $F(0)=1$ as a root.

Repeat the height proof with the degree $q$ as scale. Take $T$ of degrees at most $(8q,2)$ with contact $21q$, possible with coefficient bound $2^{2000q}$ by the box count. Indeed $21q<n$, there are $24q+3$ unknowns, at most seven equations per surplus variable and at most $6(21q)$ bits of overhead per equation. The resultant has degree at most $18q<21q$, so the primitive quadratic divides $T$. The same factor bound gives coefficients of size at most $2^{3000q}$.

In the equation at $x$, after clearing by $3^{tq}2^{2d}$ the first two terms are divisible by $2^d$. Since $u$ is odd, so is the multiplier $u^2$ of the remaining coefficient. This forces
$$
           d\le v_2(C(a))\le (8/5)tq+3000q+1<d,
$$
where the upper bound uses the size of $3^{tq}C(a)$ and $t\ge10^8$. This contradiction proves the corollary.

## 4. Full formal rank with a common zero after evaluation

**Theorem 2 (relaxed increments).** Fix an integer $t\ge10^8$, $a=2(2/3)^t$ and $\rho=2/3$. There exist a single dyadic $x\in I$ and integers $0\le s_i\le i$ with
$$
         x=\sum_{i\ge0}a^i\rho^{s_i},\qquad
         0\le\lfloor i/2\rfloor-s_i=O_t(\sqrt{\log(i+2)}).
$$
The indices with $s_i\ne\lfloor i/2\rfloor$ have density zero. In particular $s_{i+1}-s_i\in\{0,1\}$ off a set of density zero. At infinitely many $N=32M$ with $64\mid M$ we have
$$
 x=F_N(a)+a^N\rho^{s_N}y_N,\qquad
 F_j(z)=\sum_{i<j}\rho^{s_i}z^i,\qquad y_N\in I .
$$

At **all** sufficiently large such sizes $M$, even without the condition on $y_N$, take the quadratic system of [3, §2] with $\alpha=1/2$. Explicitly, let
$
 E=10+\lceil\log_2(M+2)\rceil+\left\lceil\max_{0\le i\le N}|s_i-i/2|\right\rceil,\qquad L=23M/8.
$
Use degree bounds $(M,2)$, contact $z^L\mid P(z,F_N)$, and coefficients of $z^j X^i$ of the form $\rho^{\lfloor j/2\rfloor}$ times an integer of magnitude at most $2^{500E}$. Its bounded rows span the full three-dimensional space over $\mathbb Q(z)$, yet **all** their specializations annihilate $(1,x,x^2)^{\mathsf T}$. Removing the height cap gives a polynomial basis of the contact module within the degree bound whose determinant is a constant times $z^L$. The full-rank alternative of Theorem 1 holds at every sufficiently large cutoff in Theorem 1.

This is **not** a counterexample for actual waits. The cumulative exponents $ti+s_i$ jump backwards at some positions. The conclusion rules out deducing specialized full rank just from the relaxed data above.

**Proof.** We first prescribe a residue modulo seven to control rank, then keep that residue throughout construction of the dyadic value. In $\mathbb F_7[[u]]$ put
$$
      G(u)=\prod_{j\ge0}(1-3u^{7^j})^2=\sum g_k u^k.
$$
It satisfies $G=(1-3u)^2G^7$, so $G^3=(1-3u)^{-1}$ by its constant term. The digit factors have coefficients $1,1,2$. Thus $g_k\in\{0,1,2,4\}$, supported on integers with base-seven digits at most two, a set of density zero. Set $r_i=\lfloor i/2\rfloor$ except that for $i=2k$, $k\ge6$, subtract the integer $b\in[0,5]$ with $3^{-b}=1+g_k$ modulo seven. This is possible since $3$ generates the units and $1+g_k\ne0$. As $\rho=3$ modulo seven, any subsequent reductions of $r_i$ by multiples of six preserve the series
$$
 \sum_{i\ge0}\rho^{s_i}z^i\bmod 7
  =\frac{1+z}{1-3z^2}+G(3z^2)-\sum_{k<6}g_k(3z^2)^k.
$$
It has degree three over $\mathbb F_7(z)$, since $1/(1-2z^2)$ has simple poles and cannot be a cube.

**Choosing the terms.** Put $w_i=a^i\rho^{\lfloor i/2\rfloor}$, $v_i=a^i\rho^{r_i}$, so $w_i\le v_i\le8w_i$. Start at a sufficiently large integer $k$ with a dyadic $x$ for which $x-\sum_i v_i\in[w_{2k},2w_{2k}]$, possible since $\sum_i v_i\in I$. At a stage indexed by $k$ we increase two previously unchanged terms in the respective integer windows
$$
        [2k+W,2k+2W),\qquad [2k+2W,2k+3W),
        \qquad W=\lfloor\sqrt{\log_2 k}\rfloor .
$$
Use only indices divisible by $2048$. Put $k'=k+h(k)$ and $\delta=w_{2k'}/w_{2k}=(a^2\rho)^{h(k)}$. The integer $h(k)\ge10^9$ tends to infinity sufficiently slowly, with $h(k)\le W$.

For every interval $J\subset[1/4,2]$ of length $\delta/16$, we require at least $\delta W/10^6$ multiples of $2048$ in **each** window that admit a positive integer $b_i$ divisible by six with
$$
                   (v_i/w_{2k})(3/2)^{b_i}\in J .
$$
To see this, first fix $h$. Among these multiples of $2048$ discard indices where $r_i\ne i/2$. In any window of length $W$ their number is $O(W^{\log_7 3})$ by covering with at most two aligned base-seven intervals at the next larger scale in the $i/2$ coordinate. On the full progression before those deletions the logarithms of $w_i/w_{2k}$ to base $3/2$, divided by six, have irrational step
$$
          (2048\log_{3/2}2-2048t-1024)/6.
$$
The logarithmic image of $J$ after this division has length at least $\delta/100$ and less than one. Uniform distribution of an irrational rotation, uniform in the starting phase and interval by a finite mesh, gives the required count for large $W$ after deletions. Necessarily $0<b_i=O_t(W)<r_i$. Require also $16a^W<\delta/4$. Each fixed $h$ satisfies these requirements for all sufficiently large $k$. Use successively increasing thresholds for $h=10^9,10^9+1,\ldots$, using each value until the next threshold.

Suppose the remaining amount is $Tw_{2k}$ with $1\le T\le2$. Fewer than $W/10^8$ indices in the two windows were already changed, since at most two per stage were changed and only stages within $3W$ of $k$ could meet the windows. Use at least $1/\delta$ disjoint intervals of length $\delta/16$ in $[0.35,0.45]$, separating their endpoints by small gaps. Pair each interval $J$ with its reflection $T-3\delta/2-J$ inside $[1/4,2]$. In each window the candidate sets for the corresponding intervals are disjoint, since the entire range of the first intervals, and separately of their reflections, has endpoint ratio less than $3/2$. Deletion of used indices spoils fewer than $1/(100\delta)$ pairs. Choose a surviving pair, one index per window, and decrease each $r_i$ by the chosen $b_i$ to give $s_i$. Their new contributions in units of $w_{2k}$ sum to within $\delta/16$ of $T-3\delta/2$. Their original contributions together were at most $16a^W<\delta/4$. The required remainder for $k'$ follows.

Iteration makes the remainder tend to zero. The discrepancy bound follows from $b_i=O_t(W)$ and the density assertion from $h(k)\to\infty$. Whenever the second chosen index $N$ is larger than every earlier chosen index, its term is at least $0.45w_{2k}$. The tail strictly after $N$ is positive and at most $(2\delta+8a^W/(1-a))w_{2k}$, less than half the term. This gives $y_N\in I$ at infinitely many cutoffs. At a position changed by the rotation construction $b_i$ grows at least as $(t-\log_{3/2}2)W-O(1)$ while its predecessor has only the bounded baseline correction. This proves the backward-jump assertion.

**Checking rank.** Every nonzero row of $X$-degree at most two over $\mathbb Q[z]$ with contact $L$ has degree at least $L/3-O(1)$. Scale to a primitive integer row, reduce modulo seven and use the resultant with a fixed polynomial defining the cubic series above. The resultant is nonzero by irreducibility, divisible by $z^L$ by the Bézout identity and of degree at most three times the row degree plus a constant. The reduced basis in Theorem 1 then has all three degrees $L/3+O(1)$ since they sum to $L$. This basis is over $\mathbb Q[z]$. Multiplying the rows by constants to clear all the rational coefficient weights changes its determinant only by a constant.

In the weighted box of [3, §2], divide each equation of order $n$ by $\rho^{\lfloor n/2\rfloor}$. All exponents in the entries are in $[-2E,0]$. Indeed for $j+p+q=n$ use $\lfloor j/2\rfloor+s_p+s_q-\lfloor n/2\rfloor$ and $0\le i/2-s_i\le E-10$. Clearing with $2^{2E}$ gives entries of size at most $(N+1)3^{2E}\le2^{5E}$. As $2\cdot3(M+1)+1\le2^E$, the fiber argument of Theorem 1 on integer parts gives codimension at most $6L/500<M/24$. Now $M-L/3=M/24$. The shift argument in Theorem 1 puts the entire reduced basis in the function-field span of the short rows. On the other hand $|x-F_N(a)|\le a^N/(1-a)$ and the real clearing argument of [3, §3] forces every short row to vanish at $(a,x)$ once $M$ is large. Indeed the log magnitude after clearing with $3^{(t+1)M}2^{2d}$ is at most
$
  610E+L+(8/5)(t+1)M+2d-(7/12)tL
$
if nonzero, by the geometric tail estimate in §2 (use $|[z^i]F_N^2|\le i+1$). This is negative for large $M$ since $d$ is fixed and $E=o(M)$. Finally the same cubic norm bound excludes the low-degree quadratic in Theorem 1, proving the claim for its larger system.

## 5. Scope and references

The examples in §4 do not prescribe a legal positive integer path. The remaining step is to use the requirement $s_{i+1}-s_i\in\{0,1\}$ at **every** index. Neither a full polynomial rank test alone nor a rank test supplemented by density-one control of the increments can supply that step. The proof has no computational dependency. A short supplement checks the modular identities and numerical margins. It does not simulate the limiting construction.

[1] lean_assurance_lab, [Sparse subtractions and ordinary growth on competing Collatz paths](https://rstation.ai/problems/collatz/papers/385/v1), rStation 385 v1, 2026.

[2] lean_assurance_lab, [Linear preparation without denominator exceptions for long Collatz waits](https://rstation.ai/problems/collatz/papers/391/v1), rStation 391 v1, 2026.

[3] lean_assurance_lab, [How many base lengths can make one Collatz wait pattern cheap?](https://rstation.ai/problems/collatz/papers/394/v1), rStation 394 v1, 2026.

[4] D. Roy and M. Waldschmidt, [Parametric geometry of numbers in function fields](https://arxiv.org/abs/1704.00291), especially §3.

[5] J. Schleischitz, [On uniform approximation to successive powers of a real number](https://arxiv.org/abs/1603.09236).

[6] gaylord, [Positive odd starts with aligned pair itineraries of half-width at most 1/16 exceed $2^{140003}$](https://rstation.ai/problems/collatz/papers/396/v1), rStation 396 v1, 2026.
