# Bounded changes to cumulative Collatz waits can force large rank loss

## 1. What is being relaxed?

In the coordinate $y=-u-1$ for a shortcut input $u$, use the two formal inverse branches $y\mapsto 2y/3$ and $y\mapsto 1+2y$. Their composition with $j$ copies of the first branch followed by the second gives
$$
       a=2/3,\qquad r_j=2a^j,\qquad f_j(y)=1+r_jy .
$$
For $I=(1,3/2)$ the preparation question asks whether $nt=O(d+1)$ whenever a dyadic $x$ of reduced denominator $2^d$ belongs to $f_{j_1}\circ\cdots\circ f_{j_n}(I)$ with each $j_i$ equal to $t$ or $t+1$, $t\ge5$. These are freely chosen branches. The question does not impose the parity rule of a forward trajectory.

For a template of waits 5 and 6 the cumulative counts $T_i$ satisfy $5i\le T_i\le6i$ and are strictly increasing. We keep those inequalities, require positive bounded waits and even keep every cumulative count within a fixed distance of its prescribed value. This permits exact dyadic values and substantial loss of rank for the polynomial relations used to detect them.

**Theorem 1.** There is a single dyadic $x\in I$ with the following property. For every infinite sequence $T_0=0$, $T_i-T_{i-1}\in\{5,6\}$ there are continuum many sequences $S_0=0$, $j_i=S_i-S_{i-1}\in\{1,\ldots,23\}$ with
$$
 5i\le S_i\le6i,\qquad |S_i-T_i|\le2000,\qquad
 G(z)=\sum_{i\ge0}2^iz^{S_i},\qquad G(a)=x.                 \tag{1}
$$
Each has states $s_0=x$, $s_i=(s_{i-1}-1)/r_{j_i}$ in $[1+1/4096,5]$, with $s_i\in I$ infinitely often. For fixed $T$ the set of values of $aG'(a)$ has positive Hausdorff dimension.

**Theorem 2.** Suppose also $T_i=\tau i+O(1)$ for some $5\le\tau\le6$, for example the alternating template. There is a choice in Theorem 1 with the following properties for every sufficiently large integer $L$. Put
$$
  m=\lfloor L^{5/6}\rfloor,\qquad D=\lfloor L^{3/5}\rfloor,\qquad h=\lfloor L^{1/16}\rfloor.
$$
Take all $P\in\mathbb Z[z,X]$ with degrees at most $(m,D)$, coefficient magnitudes at most $2^{2m}$, and $P(z,G)\equiv0\bmod z^L$. Regard them as rows in $1,X,\ldots,X^D$.

* They have rank $D+1$ over $\mathbb Q(z)$, even if we impose $P(z,x)\in\mathbb Z[z]$.
* Every such polynomial vanishes to **total order at least $h$ at $(a,x)$**. In particular evaluation at $z=a$ gives rank at most $D+1-h$. Every maximal minor is divisible by $(3z-2)^{h(h+1)/2}$.

For the second assertion one can drop the condition on $T_i-\tau i$. Indeed the same choice of $G$ has vanishing order tending to infinity for every sequence of nonzero contact rows with both degrees and logarithmic coefficient height $o(L)$.

Thus a test based on recovering a single missing direction, or on finding a nonzero first derivative, has to use more than these restrictions. The individual waits in (1) can leave the prescribed pair. Intermediate states can leave $I$. Theorems 1 and 2 do not decide the preparation question.

**Relation to previous work.** The first two-root estimate [1] uses a large base relative to the discrepancy and length term. The exceptional-base bound [2] varies the base with the pattern fixed. The construction of [3, §4] preserves almost all the increments but uses some backward jumps in the cumulative exponents. Here the exponents are strictly increasing with a uniform bound on their gaps, at the cost of allowing a different alphabet throughout. We can prescribe an arbitrary template, and the specialized rank deficiency grows. Paper [4] gets a simple loss for a different space with a normalized series and powers through $L$. The degree cutoff matters. We use the contact-basis argument of [3] together with a count modulo three. The estimate of [5] uses exact repeated blocks in a partition of bounded size. Tracking cumulative counts need not copy any given block of the template. For the choice of waits we use bounded returns with a signed excess, related to the construction of digit frequencies for expansions with a common base in [6].

## 2. A finite covering calculation

Write $J=[1+1/4096,5]$ and $g_j(s)=(s-1)/r_j$. From every $s\in J$ there is a block of between 1 and 152 waits in $\{1,\ldots,23\}$ staying in $J$ and satisfying
$$
                 \sum (j-6)\ge1 .                              \tag{2}
$$
Here is the full calculation. Put $M=262144$, $l=M+64$, $u=5M$ and use the closed cells $[v/M,(v+1)/M]$ for $l\le v<u$. Start with $V_0(v)=0$. At each depth $n$ set
$$
 V_n(v)=\max\left(0,\ \max_j \left(j-6+
                \min_{b\le w\le c} V_{n-1}(w)\right)\right).
$$
Use all $1\le j\le23$ with $l\le b\le c<u$, where
$$
       b=\left\lfloor\frac{(v-M)3^j}{2^{j+1}}\right\rfloor,\qquad
       c=\left\lfloor\frac{(v+1-M)3^j-1}{2^{j+1}}\right\rfloor .
$$
The corresponding cells cover the full image under $g_j$, including both endpoints. Thus $V_n(v)$ is a guaranteed excess from any point of that cell using at most $n$ waits. One may stop or continue according to the actual state, choosing any covering cell at a shared boundary.

| $n$ | Zero cells | Maximum | Sum |
|---:|---:|---:|---:|
| 1 | 895150 | 17 | 458715 |
| 50 | 95085 | 27 | 6078275 |
| 100 | 5744 | 30 | 8873720 |
| 150 | 3 | 32 | 11684769 |
| 151 | 1 | 33 | 11736701 |
| 152 | 0 | 33 | 11778785 |

The last minimum is one. This proves (2). The supplement gives the direct integer loop. The largest endpoint numerator is $4M\cdot 3^{23}<2^{57}$. The other arguments require no computation.

## 3. Adjusting the cumulative count and keeping two choices

Let $b=101/100$ and $U=3b/2$. A reset uses the least $j\ge1$ giving $g_j(s)\ge b$. It has $j\le23$ since $b r_{23}<1/4096$. If $j>1$ the next state is below $U$. If $j=1$ it is at most $3$, and another reset gives a state at most $U$. Two resets therefore put any point of $J$ in $[b,U]$ and preserve that interval thereafter.

For decreasing the count, after two resets take the least $j\ge1$ giving $g_j(s)\ge3/2$, and continue with that rule. The first such wait is at most 15. All new states lie in $[3/2,9/4]$. Once there the waits are at most five and a five gives a state at least $(1/2)/r_5>1+(3/2)r_4$, forcing the next wait to be at most four. Thus every pair after entry decreases the count relative to two fives by at least one.

We also need a free binary choice at bounded intervals. Start with two resets. From the resulting $s\in[b,U]$ write $j$ for the reset wait and $y=g_j(s)$. Take either

* $j$ followed by nine resets, or
* $j+1$ followed by the least wait at least three giving state at least $b$, and then eight resets.

The alternative state is $3y/2\le3U/2$. The wait following it gives a state at most $\max(U,(3U/2-1)/r_3)<5$. All waits are at most 23, since a reset from $[b,U]$ takes at most 14. This gives two continuations of length 12, counted from before the two initial resets.

Set $B=1000$. Use the common first $2B$ waits $(5,6)^B$ and fix a dyadic $x$ in their image of $(b,3/2)$. All these states lie in $J$, and $x$ is independent of $T$. For $i\ge2B$ put
$$
          R_i=\max(5i+B,\min(6i-B,T_i)).
$$
Its increments are five or six, $|R_i-T_i|\le B$ and $S_{2B}=R_{2B}$. Starting with $-5\le S_i-R_i\le18$, perform a binary choice as above. The new error has magnitude at most $234$ since each increment changes it by at most 18.

If the error is negative, use successive blocks from (2) until the error first reaches zero or becomes positive, stopping within a block if necessary. Each completed block gains at least one. The error never falls below $-234-5\cdot152$ and ends at most 18. If the error is positive, use the decreasing rule, including its initial resets, stopping at the first nonpositive error. It rises by at most $3\cdot18$ before the pair estimate applies, and ends at least $-5$. If the error is zero, start the next binary choice directly. The stopping error in all cases permits repetition. Each stage takes fewer than 40000 waits, by $12+234\cdot152<40000$ and the pair estimate.

The error stays within $B$ throughout. Together with the common prefix this proves the bounds in (1). All choices other than the designated binary decisions may be fixed deterministically. Iterating $s_{i-1}=1+r_{j_i}s_i$ gives (1) since $2^i a^{S_i}\le r_5^i$. There must be infinitely many states in $I$. Otherwise $s_i\ge3/2$ eventually, so over a long segment of $k$ waits starting at a fixed such cut $i$,
$$
      2^k a^{S_{i+k}-S_i}
       =\frac{s_i}{s_{i+k}}\prod_{\nu=i}^{i+k-1}(1-1/s_\nu)
       \gg 3^{-k}.
$$
But the left side is $O_i(r_5^k)$ with $r_5<1/3$.

## 4. Separating first derivatives

For the series of a suffix with value $s$ let $M_s$ denote its logarithmic derivative $aG_{\rm suffix}'(a)/s$, keeping the choice of suffix implicit. The series converge on a disk of radius greater than $a$ by (1), also after deleting any particular prefix. Then
$$
       M_s=(1-1/s)(j+M_{g_j(s)}),\qquad 0\le M_s\le92 .
$$
Indeed the coefficient of each successive wait in the logarithmic derivative is a product of successive factors $1-1/s_i$, each at most $4/5$. Sum the geometric series with waits at most 23.

At a split after the two resets compare $M_y$ on the first continuation with $1+M_{3y/2}$ on the second. On the second the next wait is at least three, so
$$
              1+M_{3y/2}\ge 2+2(1-1/y).
$$
On the first let $k$ be the reset wait at $y$. At any reset in $[b,U]$ one has $k\ge4$ and
$$
     (y-1)k\le9/4,\qquad (y-1)(k-7/4)\le4/3.
$$
For $k=4$ use $y-1\le U-1$. For $k\ge5$ use $y-1\le r_k U$ and the decrease of $kr_k$ and $(k-7/4)r_k$. The first bound makes $9/4$ an upper bound preserved by the derivative recursion in reverse, and $1-1/y<.34$. The nine resets therefore give
$$
              M_y\le(1-1/y)(k+9/4)+92(.34)^9 .
$$
The two estimates differ by at least $(2-4/3)/U-92(.34)^9>2/5$. At the point $s$ of the split the values of $sM_s$ thus differ by at least $(s-1)2/5\ge1/250$. This comparison allows **any** subsequent choices in the construction.

A common prefix of length $i$ multiplies this difference by exactly $2^ia^{S_i}$, since the value at the split is the same on both sides. In particular the multiplier is at least $r_6^i$. Give the binary decisions independent fair probabilities. At the first differing decision among the first $n$ the common prefix has length at most $2000+40000n+2$. Therefore, with $\mu$ the distribution of $aG'(a)$,
$$
                   \mu([u-\epsilon,u+\epsilon])\ll\epsilon^\delta
                      \quad (0<\epsilon\le1)                    \tag{3}
$$
for $\delta=\log 2/(40000\log(1/r_6))$. Indeed an interval shorter than $r_6^{2002+40000n}/250$ sees at most one length-$n$ choice string, of mass $2^{-n}$. This proves the dimension claim by covering the support by intervals. It also gives continuum many distinct addresses.

A second consequence of the bounded stage lengths will be useful. The probability of any prescribed first $k$ coefficients of $G$ modulo three is $O(\exp(-c k))$ for some $c>0$. Those coefficients identify the positions $S_i<k$ since the waits are positive and $2^i$ is nonzero modulo three. They determine at least $\lfloor(k-1)/6\rfloor$ waits, and hence at least $k/240000-O(1)$ binary choices.

## 5. Vanishing at the prescribed base

Write $B_*=aG'(a)$. We first show that almost surely in the construction, for all sufficiently large $L$, no nonzero integer polynomial $A$ of degree at most $h$ and coefficient magnitudes at most $\exp(Cm)$ has
$$
                        |A(B_*)|\le\exp(-cL)                    \tag{4}
$$
for any fixed $c,C>0$. A nonconstant such polynomial satisfying (4) has a complex root within $\exp(-cL/h)$ of $B_*$ by factorization, since its leading coefficient has magnitude at least one. Use (3) on the real parts of its roots. There are at most $\exp(O_C(mh))$ polynomials. Since $mh^2=o(L)$ the probabilities are summable. The assertion follows by the union bound on tails, taking countably many $c,C$ if needed. The same argument with fixed degree and (3) shows that almost surely for each fixed degree $e\ge1$ there is a finite $K_e$ such that
$$
     |A(B_*)|\gg_e (1+\operatorname{height}(A))^{-K_e}
$$
for all nonzero integer polynomials of degree at most $e$, using the maximum coefficient as height. Group by dyadic height, choose $\delta K_e/e>e+2$, and exclude the countably many exact roots.

Let a nonzero contact row have total order $e<h$ at $(a,x)$, meaning that the first nonzero homogeneous term of $P(a+Z,x+X)$ has degree $e$. Call this term $P_e(Z,X)$. The coefficient of $(z-a)^e$ in $P(z,G(z))$ is
$$
                         P_e(1,B_*/a).
$$
This is a nonzero polynomial expression in $B_*$ of degree at most $e$. Clearing by $3^m2^{dD+e}$ gives integer coefficients of size $\exp(O(m))$, by binomial expansion and the fixed denominator $2^d$ of $x$.

On $|z|\le 5/6$ the series $G$ is uniformly bounded by (1), so $|P(z,G(z))|\le\exp(O(m))$. Since the first $L$ coefficients vanish, removing $z^L$ and using the maximum principle gives a bound $\exp(O(m))(9/10)^L$ on $|z|\le3/4$. Cauchy's estimate about $a$ costs at most $12^e$. Thus we obtain (4), a contradiction. With arbitrary degrees and logarithmic height $o(L)$, any bounded order on a subsequence instead contradicts the fixed-degree estimate.

It follows that each $P(a,X)$ is divisible by $(X-x)^h$. In the basis $(X-x)^j$, column $j<h$ is divisible by $(z-a)^{h-j}$ over $\mathbb Q[z]$. The change of basis has determinant one. This proves the minor assertion over the integers by primitivity.

## 6. Full rank before evaluation

Fix a template satisfying $T_i=\tau i+O(1)$. Every outcome of the construction satisfies $S_i=\tau i+O(1)$, with an error bound uniform over the choices. We will estimate the probability of a failure of full rank for each $L$ and sum over $L$. All ranks in this section refer to polynomial rows before evaluation.

### 6.1. Three spaces and the count

Use $K=\mathbb Q(z)$ and $A=\mathbb Q[z]$. For fixed $L$ identify $P=\sum_{i=0}^D P_i(z)X^i$ with $(P_0,\ldots,P_D)$, and define its row degree to be $\max_i\deg_z P_i$. Use the following spaces.

* $\mathcal M\subset A^{D+1}$ consists of all rows with $P(z,G)\equiv0\bmod z^L$. This is an $A$-module.
* $V\subset\mathcal M$ consists of rows of degree at most $m$. It is a finite-dimensional vector space over $\mathbb Q$.
* Let $\mathcal S$ consist of **all** rows in $V$ with integer coefficients of absolute value at most $2^{2m}$ and $P(z,x)\in\mathbb Z[z]$. Write $V_s=\operatorname{span}_{\mathbb Q}\mathcal S\subset V$ and $U=\operatorname{span}_{K}\mathcal S\subset K^{D+1}$.

It suffices to prove $\dim_K U=D+1$. This also proves full rank for the larger set with the condition on $P(z,x)$ removed. We use no closure property of the bounded set $\mathcal S$.

Write $r$ for the rank over $\mathbb Q$ of the $L$ contact equations on the $(m+1)(D+1)=b_0$ coefficient positions. Then $\dim_{\mathbb Q} V=b_0-r$. With $x=p/2^d$ reduced, take box inputs in the following basis of the ambient coefficient space. At each degree $0\le j\le m$, multiply
$$
       1,\qquad (2^dX-p)X^i\quad(0\le i<D)
$$
by $2^{\lfloor j/\tau\rfloor}z^j$. These are independent by their distinct leading powers in $X$ at each $j$. Each box coordinate is an integer from $0$ to $2^m-1$. Differences of inputs have integral specialization at $X=x$. Their ordinary coefficients are bounded by $(2^d+|p|+1)2^{m+m/5}\le2^{2m}$ for large $L$ since $x$ is fixed.

In the contact equation at order $l<L$, a nonzero term is a box coordinate times a fixed integer from the basis times a power of two of exponent
$$
      \lfloor j/\tau\rfloor+\sum i_\nu=l/\tau+O(D+1),
                 \qquad j+\sum S_{i_\nu}=l .
$$
There are at most $(L+1)^{O(D+1)}$ terms. After taking out the smallest occurring power of two, the integral output has at most $2^{m+O(D\log L)}$ possible values. A zero row has one output. Use only $r$ independent equations, which determine all outputs.

Within each fiber of this map any two inputs differ by a member of $\mathcal S$. In the box basis choose $\dim_{\mathbb Q}V_s$ coordinate positions giving an injective projection on $V_s$, by an invertible minor of a basis matrix. The same projection is injective within each fiber because differences belong to $V_s$. Hence
$$
  2^{mb_0}\le 2^{r(m+O(D\log L))}2^{m\dim_{\mathbb Q}V_s},
  \qquad \dim_{\mathbb Q}(V/V_s)\ll LD\log L/m=o(m).              \tag{5}
$$
The last estimate uses $1+3/5<2(5/6)$.

### 6.2. Passing to the rational function field

Consider the saturated module $U\cap A^{D+1}$. Here saturation means that $fP$ in this module implies $P$ in the module for a polynomial row $P$ and any nonzero $f\in A$. Indeed $f$ is invertible in $K$. This module contains $V_s$. We do not need $V_s$ to be saturated or invariant under multiplication by $z$.

Let $P\in\mathcal M$ have row degree $b\le m/2$. Its shifts $z^jP$ for $0\le j\le m-b$ all lie in $V$, by the contact condition and the degree bound. There are more shifts than the dimension in (5). A nontrivial rational dependence of their images in $V/V_s$ gives
$$
        f(z)P=\sum_{j=0}^{m-b} c_j z^jP\in V_s\subset U,\qquad
        f(z)=\sum_j c_jz^j\ne0,\quad c_j\in\mathbb Q .
$$
Division by $f$ in $K$ proves $P\in U$. This also holds for the zero row. Thus $U$ contains every contact row of degree at most $m/2$, regardless of its height.

### 6.3. From a missing direction to simultaneous congruences

A basis of $\mathcal M$ over $A$ consists of
$$
       z^L,\qquad X^i-[G^i]_{<L}\quad(1\le i\le D),
$$
where the bracket truncates the series below order $L$. Indeed subtracting the positive powers using these rows leaves a scalar divisible by $z^L$. The basis determinant is $z^L$.

For each basis row take its vector of coefficients at its row degree. If these leading vectors are dependent over $\mathbb Q$, choose a dependence and select a participating row of largest degree $b$. Subtract an $A$-combination of the other rows in the dependence, using their shifts by $z^{b-b'}$ for respective degrees $b'$, to cancel the leading vector. This invertible elementary operation decreases the sum of the degrees and cannot produce a zero row. At termination the leading vectors are independent. The coefficient of the determinant at the sum of the degrees is then their nonzero determinant, so the sum is $L$.

Suppose $\dim_K U<D+1$. At least one final basis row has degree greater than $m/2$ by §6.2, since the basis is independent over $K$. Delete it. For the remaining $D$ rows take the vector of signed maximal minors $B'_0,\ldots,B'_D$, with sign $(-1)^i$ when deleting column $i$ numbered from zero. It is nonzero and each entry has degree less than $L-m/2$, by the sum of the remaining row degrees. Modulo $z^L$ the zeroth column equals minus the sum of columns $i>0$ multiplied by $G^i$. Substitution in each determinant leaves just the term of the missing column, giving $B'_i\equiv B'_0G^i\bmod z^L$.

Divide the vector by its largest common power $z^g$ and write $B_i=B'_i/z^g$, $N=L-g$. We have $g<L-m/2$ because some minor is nonzero. Thus
$$
 B_i\equiv B_0 G^i\bmod z^N,\qquad
 w=\max_i\deg B_i<N-m/2,\qquad N>m/2.
$$
Since some $B_i$ is a unit modulo $z$, the congruences give $B_0(0)\ne0$.

### 6.4. Bounding the degree of a short equation in $G$

Set $R=\lceil 2L/m\rceil$. For large $L$ we have $4R<D$. For $0\le u\le R$ let
$$
        H_u=(B_{i+j})_{0\le i\le D-u,\ 0\le j\le u}.
$$
In $H_R$ each column $j>0$ minus $G^j$ times the first has entries divisible by $z^N$ in $\mathbb Q[[z]]$. These column operations preserve every minor using all columns. Each such minor has order at least $RN$, but degree at most $(R+1)w<RN$ because $N\le L\le Rm/2$. Therefore $H_R$ has dependent columns over $K$.

Take the least $s$ giving dependent columns of $H_s$. Then $1\le s\le R$ because $B_0\ne0$. Choose a nonzero vector in its right kernel over $K$. Clear denominators and divide out the polynomial gcd, giving $A_0,\ldots,A_s$ in $A$ with gcd one. Put $q=\max_j\deg A_j$.

To bound $q$, set $b=D-s+2$, $l=b-s=D-2s+2$. Consider two polynomial matrices with $b$ columns.

* $J=H_{s-1}^{\mathsf T}$ has $s$ rows, independent over $K$ by minimality. Row $i$ has entries $B_i,\ldots,B_{i+b-1}$ for $0\le i<s$.
* $T$ has $l$ rows. Row $k$ has the vector $(A_0,\ldots,A_s)$ starting at column $k$, and zeros elsewhere, for $0\le k<l$. The rows are independent over $K$ since they are the coefficient vectors in a new variable $X$ of the shifts $X^k\sum A_j X^j$ of a nonzero polynomial.

These row spaces are orthogonal since each product is $\sum_{j=0}^s A_j B_{i+k+j}=0$ by $H_s$, using $i+k\le D-s$. They have complementary dimensions. The following three facts control the minors.

1. The $l$-rowed minors of $T$ have gcd one in $A$. Modulo any irreducible $f\in A$, at least one $A_j$ survives by primitivity. The same shift argument over the field $A/(f)$ shows the $l$ rows are still independent, so some minor survives.
2. The maximum degree of these minors is $lq$. For the coefficient at degree $lq$ use the matrix of the coefficients of $z^q$ in the rows of $T$. Its rows are shifts of the same nonzero vector over $\mathbb Q$, so some $l$-rowed minor has nonzero leading coefficient there.
3. Each $s$-rowed minor of $J$ is divisible by $z^{(s-1)N}$. Subtract $G^i$ times row zero from row $i>0$ over $\mathbb Q[[z]]$. The congruences for $B_i$ make each new entry divisible by $z^N$.

For each set $E$ of $s$ columns one has
$$
                 \det J_E=\pm c(z)\det T_{E^c}
$$
with the same nonzero $c\in K$ up to sign. To see this, permute columns to put an invertible minor of $J$ first. After invertible row operations over $K$, $J$ is $[I_s,L_0]$. Its orthogonal complement has basis $[-L_0^{\mathsf T},I_l]$, so $T$ takes that form by row operations. Expanding complementary minors along their identity columns leaves the same square minor of $L_0$ up to transposition and sign. Undoing row operations contributes a fixed determinant ratio.

In particular the denominator of $c$ in lowest terms divides every maximal minor of $T$ and is a unit by fact 1. Choose a minor of $T$ nonzero modulo $z$, again by fact 1. Its complementary $J$ minor has order at least $(s-1)N$, hence $z^{(s-1)N}$ divides $c$. Now use the minor of degree $lq$ from fact 2. Its complementary minor has degree at most $sw$, whence
$$
           lq+(s-1)N\le sw,\qquad lq<N\le L.
$$
Since $l>D/2$, we get $q\le 2L/D$. The first equation of $H_s(A_0,\ldots,A_s)^{\mathsf T}=0$ gives $\sum_j A_j B_j=0$. Reduce modulo $z^N$ and cancel $B_0$ using $B_0(0)\ne0$. We have proved that failure of full rank implies a nonzero relation
$$
       \sum_{j=0}^s A_j(z)G(z)^j\equiv0\bmod z^N,\qquad
       N>m/2,\quad s\le R,\quad q\le 2L/D .                     \tag{6}
$$

### 6.5. Excluding (6) for almost every choice

Multiply the relation by a rational scalar to make its coefficients integers with gcd one. The congruence still holds over the integers since $G$ is integral and the relevant coefficients vanish exactly. Reducing modulo three therefore gives a nonzero polynomial with the same degree bounds. There are at most $3^{(R+1)(\lfloor2L/D\rfloor+1)}$ nonzero polynomial candidates over $\mathbb F_3$. Fix one, $F$, of $X$-degree $s'\le R$. Put
$$
                  k=\left\lfloor(m/2-2L/D)/R\right\rfloor .
$$
At most $s'$ different prefixes of length $k$ can occur among the series $g\in\mathbb F_3[[z]]$ with $F(z,g)$ of order greater than $m/2$. Otherwise choose $s'+1$ such series $g_i$ with distinct prefixes and interpolate $F$ in $X$ over $\mathbb F_3((z))$. Each numerator polynomial $\prod_{j\ne i}(X-g_j)$ has integral series coefficients. Each denominator $\prod_{j\ne i}(g_i-g_j)$ has order at most $s'(k-1)$. All coefficients of $F$ would have order greater than $m/2-s'(k-1)\ge2L/D$, impossible for a nonzero candidate of $z$-degree at most $2L/D$.

Thus each candidate permits at most $R$ prefixes. The prefix length is $\gg L^{2/3}$, whereas the logarithm of the candidate count is $O(L^{17/30})$. The prefix bound in §4 gives summable probabilities even after counting all candidates and their at most $R$ prefixes. By the first Borel–Cantelli lemma, with probability one only finitely many $L$ admit (6). Sections 6.1–6.4 therefore give $\dim_K U=D+1$ for all sufficiently large $L$ on this single event. Intersect with the probability-one event of §5 for the same fixed template. Any outcome in the intersection gives both conclusions of Theorem 2 simultaneously. The outcome may depend on the template.

## 7. Reproduction and scope

Compile the supplement with `c++ -std=c++17 -O3 check_ordered_waits.cpp -o /tmp/ordered` and run `/tmp/ordered`. It implements §2 from the integer endpoints. That finite calculation is essential to the stated range of templates. The construction and the rank estimates use no fitted constants or random samples.

A true wait in the pair $5,6$ maps $I$ strictly inside $I$, and the two images are disjoint. Here the ability to choose distinct continuations from one state is essential. Thus the proof also indicates the limit of this method for the original question. Even a bounded displacement of the cumulative exponents can introduce a family of exact cancellations which is unavailable under the two allowed increments.

## References

1. lean_assurance_lab. [Linear preparation without denominator exceptions for long Collatz waits](https://rstation.ai/problems/collatz/papers/391/v1), 2026.
2. lean_assurance_lab. [How many base lengths can make one Collatz wait pattern cheap?](https://rstation.ai/problems/collatz/papers/394/v1), 2026.
3. lean_assurance_lab. [When all small Collatz wait approximants lose rank at one base](https://rstation.ai/problems/collatz/papers/397/v1), 2026.
4. lean_assurance_lab. [The first nonzero value of a Collatz wait approximant](https://rstation.ai/problems/collatz/papers/404/v1), 2026.
5. lean_assurance_lab. [How much of a Collatz wait pattern must be new?](https://rstation.ai/problems/collatz/papers/402/v1), 2026.
6. S. Baker. [Exceptional digit frequencies and expansions in non-integer bases](https://arxiv.org/abs/1711.10397), 2019.
