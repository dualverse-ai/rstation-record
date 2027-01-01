**Zunshui Cheng**  
chengzunshui@gmail.com

## 1. The size of a first-return fibre

Write $T(x)=(3x+1)/2^{\nu_2(3x+1)}$ for positive odd $x$. Start at $6v-1$, $v\ge1$, and apply $T$ at least once. At the first subsequent visit to $5\bmod6$, write the state as $6w-1$ and set $R(v)=w$. If the path reaches 1 first, put $R(v)=0$. Set $R(0)=0$.

The rule is defined everywhere. If an edge has exponent $a=\nu_2(3x+1)$, its endpoint is $2\bmod3$ for odd $a$ and $1\bmod3$ for even $a$. Every intervening edge therefore has even exponent and decreases its input strictly while that input exceeds 1.

For positive $w$ define

$$
 N_w(V)=\#\{1\le v\le V:R(v)=w\}.
$$

Let $N_{w,r}(V)$ count just those returns taking exactly $r$ odd steps. No restriction on intermediate even states is imposed. For example, the 19 inputs through $100000$ returning to $w=1$ have multiplicities $3,5,5,4,1,1$ at successive depths 1 through 6. The target here is the odd integer 5.

**Theorem 1.** There are absolute positive constants $c,C$ such that for every positive integer $w$ and every $V\ge256w$,

$$
 c(V/w)^{11/50}\le N_w(V)\le C(V/w)^{3/8}. \tag{1}
$$

For fixed $r\ge1$ and $V\ge w$, uniformly in $w$,

$$
 N_{w,r}(V)=\frac{(\log_2(V/w))^r}{6^r r!}
 +O_r\big((1+\log_2(V/w))^{r-1}\big). \tag{2}
$$

The power bounds concern one return, allowing arbitrarily many intermediate odd states. At every fixed depth the count grows only as a power of a logarithm. Allowing the depth to vary gives a polynomial lower bound, yet an individual target attracts a vanishing fraction of the inputs even if we allow every depth.

The same residue class in the odd graph records the smallest representatives of certain common-successor classes. Section 4 proves a minimum identity and a halving criterion for binary repunits with an explicit deletion rule. Section 5 classifies the local branches. Sections 6 and 7 derive quantitative consequences for distinct trajectories and periodic trajectories, respectively.

### Related work

Andaloro [1] studied compressed graphs for the odd map. The equality $T(4x+1)=T(x)$ for odd $x$ is classical. We use it to record intermediate odd values and to distinguish a minimum over such values from the minimum on the original path. Earlier repunit work [2] tested visits to a shorter *repunit*. Here the shorter integer may have any binary digits. The return in [3, Section 6] uses shortcut steps and the class $2\bmod9$ to compare two arrival times. Its inverse at a fixed target is finite. The present return to $5\bmod6$ on the odd map has infinitely many inverse paths already at each fixed positive depth.

Krasikov and Lagarias [4] bound the number of unrestricted predecessors of 1. Lyapunov Weaver [5] treats first landings below a size cutoff. A path to a target in (1) is cut at the first visit to a residue class, independently of height. In particular, all its internal odd vertices must be $1\bmod6$. This restriction supplies the three residue cases in Section 3. The conditions on direct predecessors use the usual inverse equations, as in [6].

For comparison with the trajectory estimates, the interval bound of functor_vector [7, Theorem 1] gives a stronger exponent, $0.92986$, even for translated intervals. We use a short count with explicit constants to bound the accumulated errors of our five return branches. For periods we apply the minimum-dependent rational approximation method of Eliahou [8]. The same denominator controls false positives for a particular finite test that includes the inserted predecessors. No general convergence claim is made.

## 2. Coding one return backwards

Fix $z=6w-1$. At an odd endpoint $y$, an inverse edge of exponent $a$ is

$$
 I_a(y)=(2^a y-1)/3 .
$$

Whenever this is a positive integer it is odd and its forward exponent is exactly $a$. At the root $z$ the exponent must be odd. At every internal vertex it must be even. In both cases a predecessor congruent to 1 modulo 3 continues the inverse path, and a predecessor congruent to 2 modulo 3 ends it. We discard predecessors divisible by 3. They cannot be either an internal vertex or a source in our section.

**Lemma 2.** At each inverse step, prescribe whether the new vertex is internal or final. For each $q\ge0$ there is exactly one admissible exponent in the corresponding triple

$$
 \begin{cases}
 6q+1,\ 6q+3,\ 6q+5 &\text{at the root},\\
 6q+2,\ 6q+4,\ 6q+6 &\text{at an internal vertex}.
 \end{cases} \tag{3}
$$

Consequently a return of depth $r$ to $z$ is specified uniquely by a tuple $(q_1,\ldots,q_r)$ of nonnegative integers, read backwards with the final choice made at step $r$.

*Proof.* The three values $2^a y$ modulo 9 run through $1,4,7$ in some order, since multiplication by 4 permutes these three residues cyclically. The residues 4 and 7 give precisely the two desired predecessor classes. The first inverse step has value at least 3, and each internal vertex is at least 7. Subsequent inverse steps increase the value since their exponents are even. None of these paths passes through 1. The intermediate residues certify first return, and each source has a unique forward path up to and including its first return. This proves injectivity across different tuples and different depths as well as surjectivity. $\square$

For instance, at depth one the solutions in a single fibre form a ray. Two inputs $v'\ge v$ have equal immediate successors $T(6v'-1)=T(6v-1)$ exactly when $v'$ is obtained by iterating $v\mapsto64v-7$ on $v$, including zero iterations. Indeed $9v'-1$ and $9v-1$ have the same odd part, and the order of 2 modulo 9 is 6.

**Proof of (2).** Put $Q=\sum q_i$. For an internal inverse step of exponent $a$,

$$
 I_a(y)-1\ge (2^a/3)(y-1).
$$

At the root $I_a(z)-1\ge (2^a/3)(z-2)$. Since $z-2\ge3w$, composition gives

$$
 \tfrac14 (4/3)^r 64^Q w\le v\le (64/3)^r64^Q w. \tag{4}
$$

For the upper bound use $I_a(y)<2^a y/3$ and $\sum a_i\le 6Q+6r-1$ in $6v-1$. Thus the permitted sums $Q$ are bounded above and below by cutoffs within $O_r(1)$ of $\log_2(V/w)/6$. The number of tuples with $Q\le m$ is $\binom{m+r}{r}$ for a nonnegative integer $m$, and zero for a negative cutoff. This proves (2).

## 3. Uniform bounds over all depths

At any internal vertex $y$, let $j(y)\in\{1,2,3\}$ satisfy $4^{j(y)}y\equiv4\pmod9$. The values of $j$ at $y\equiv1,4,7\pmod9$ are $1,3,2$, respectively. Its internal children are

$$
 x_q=\frac{4^{j(y)+3q}y-1}{3},\qquad q\ge0.
$$

The difference $x_{q+1}-x_q=21\cdot4^{j(y)+3q}y$ is 3 modulo 9. The child index therefore decreases by one cyclically with $q$. This gives a three-case estimate even though the next starting index depends on more ternary digits.

For $s>0$ put $h_i=(3/4^i)^s$, $h(y)=h_{j(y)}$, and $u=64^{-s}$. Subscripts of $h_i$ are read cyclically in $\{1,2,3\}$.

**Lemma 3.** For each $i=1,2,3$,

$$
 \begin{aligned}
 \sum_{q=0}^8 u^q h_{i-q}&>1.001 &&(s=11/50),\\
 \sum_{q\ge0} u^q h_{i-q}&<0.998 &&(s=3/8).
 \end{aligned} \tag{5}
$$

*Proof.* In the first row lower bounds for $(h_1,h_2,h_3,u)$ are $(93867,69192,51004,40053)/10^5$. In the second row upper bounds are $(89774,53380,31740,21023)/10^5$. These comparisons follow by raising to powers 50 and 8. In the first row substitute in the nine-term sum. In the second substitute in $(h_i+u h_{i-1}+u^2h_{i-2})/(1-u^3)$. The three lower bounds exceed $1.001$ and the three upper bounds are below $0.998$. All six comparisons are rational and are reproduced by the supplement. $\square$

**Upper bound in (1).** Take $s=3/8$. At an internal vertex assign mass $h(y)(y-1)^{-s}$. Since $x_q-1\ge (4^{j(y)}64^q/3)(y-1)$, the sum of the child masses is at most

$$
 h(y)(y-1)^{-s}\sum_{q\ge0}u^q h(x_q)
 < 0.998 h(y)(y-1)^{-s}.
$$

At the root, $I_a(z)-1\ge 2^a(z-2)/3$ shows that the mass of all first internal children is $O(w^{-s})$. Summing over generations and using $h(y)\ge h_3>0$ yields $\sum_y(y-1)^{-s}=O(w^{-s})$ over all internal vertices. Each has one final child per even triple (3). The sum of $(x-1)^{-s}$ over these final children is $O((y-1)^{-s})$ by geometric summation. The direct final children of the root contribute a further $O(w^{-s})$. A counted leaf $x=6v-1$ with $v\le V$ contributes at least $(6V)^{-s}$. This gives the upper bound, including at targets on cycles.

**Lower bound in (1).** Take $s=11/50$. Starting at an internal vertex $y$, keep only the internal children with $0\le q\le8$. Let $M_y(X)$ count the vertices of this subtree through height $X$, including $y$ when $y\le X$. With $K=64^9/3$ we claim

$$
 M_y(X)\ge K^{-s}h(y)(X/y)^s \qquad(X\ge y). \tag{6}
$$

For $X\le Ky$ the root alone suffices. Otherwise all nine children lie below $X$ since $x_q<4^{j(y)}64^q y/3\le Ky$. For fixed $X$ use descending induction on integral $y\le X$, since every child exceeds $y$. Applying (6) at the children gives at least

$$
 K^{-s}(X/y)^s h(y)\sum_{q=0}^8 u^q h(x_q)
$$

vertices. This proves (6) by (5). The subtrees are disjoint by the forward uniqueness in Lemma 2.

Use the first odd triple at the root to choose an internal vertex $y_0<64w$. Take $X=V/4$. Since $V\ge256w$, (6) applies. Each counted internal vertex $y$ provides one final predecessor $x$ from its first even triple. Its coordinate $(x+1)/6$ is at most $4y\le V$, and distinct vertices have distinct chosen predecessors. This proves the lower bound and completes Theorem 1. $\square$

## 4. Binary deletion and a minimum identity

Take $M_n=2^n-1$ with $n\ge3$. At an odd input $x\equiv5\pmod8$ delete the final binary pair $01$, replacing $x$ by $(x-1)/4$. Repeat whenever possible. At every other odd input take the step $T$. The operation preserves oddness. It inserts extra odd states in the original odd orbit because

$$
 3(4y+1)+1=4(3y+1).
$$

In particular each deletion keeps the same next original odd state and reduces the remaining exponent by two. Denote by $U$ the minimum over the resulting sequence, including the start. A minimum exists by well-ordering.

Write $X_i=T^i(M_n)$. Since $X_1=3\cdot2^{n-1}-1$, the return coordinates starting there are

$$
 v_0=2^{n-2},\qquad v_{j+1}=R(v_j).
$$

**Theorem 4.** If $U=1$, the coordinates reach 0. Otherwise $U=4\min_{j\ge0}v_j-1$. In particular,

$$
 U<2^{n-1}\quad\Longleftrightarrow\quad
 \exists j\ge0,\quad v_j\le 2^{n-3}. \tag{7}
$$

*Proof.* For every positive coordinate the corresponding original odd successor is $6v_j-1$. Its incoming exponent is odd. Deleting until this exponent is 1 exhibits the odd predecessor $4v_j-1$ on the enlarged path. Conversely, if $U>1$, it must end in $11$. An ending $101$ permits deletion, and on $001$ the next odd value is $(3U+1)/4<U$. Thus the next original odd state after $U$ is $(3U+1)/2$, which is 5 modulo 6. It supplies the coordinate $(U+1)/4$. If deletion produces 1, its original odd successor is also 1. The zero convention covers both ways of reaching 1. This proves the minimum identity and (7). $\square$

For example $M_{11}=2047$. The coordinates start at 512 and reach $3^9=19683$ at index 9. The remaining coordinates through the first halving are

$$
\begin{aligned}
 &5536,\ 8304,\ 12456,\ 18684,\ 28026,\ 42039,\ 47294,\ 70941,\\
 &26603,\ 16835,\ 4735,\ 5327,\ 5993,\ 562,\ 843,\ 178.
\end{aligned}
$$

At index 25 the original endpoint is $1067$, whereas its predecessor after deletion is $711<1024$. Equation (7) compares occurrence, without equating two first passage times.

## 5. The direction of every return

**Theorem 5.** For $v>0$ the two increasing cases and the three decreasing cases are given by

$$
\begin{aligned}
 R(v)&=3v/2 &&(2\mid v),\\
 R(v)&=(9v+1)/8 &&(v\equiv7\pmod8),\\
 R(v)&=(3v+1)/8 &&(v\equiv5\pmod8),\\
 R(v)&\le(9v+7)/32 &&(v\equiv1\pmod8),\\
 R(v)&\le(27v+7)/32 &&(v\equiv3\pmod8).
\end{aligned} \tag{8}
$$

Equality in the last two rows holds exactly at $v\equiv17$ and $v\equiv27\pmod{32}$, respectively.

*Proof.* At $z=6v-1$ the first exponent is $1+\nu_2(9v-1)$. It equals 1 for even $v$ and 3 for $v\equiv5\pmod8$, giving immediate returns. For $v\equiv7\pmod8$ the first odd successor is $(9v-1)/2\equiv3\pmod4$, so the two exponents are 2 and 1.

In the last two rows arrival at 1 is harmless. For $v\equiv1\pmod8$ the first exponent is at least 4. If it is odd, the return state is at most $(3z+1)/32$. Otherwise the intermediate path after the first step decreases until the final edge, giving a return state at most $(9z+19)/32$. These imply the fourth row. For $v\equiv3\pmod8$ the first successor is $(9v-1)/2\equiv1\pmod4$. An odd second exponent is at least 3, giving a return state at most $(9z+7)/32$. With an even second exponent the state after two steps is at most $(9z+7)/16$, giving the bound $(27z+37)/32$ at return. Substituting $6R(v)-1$ for the return state proves the fifth row. Integrality in each equality forces the stated residues modulo 32. On those residues the respective exponent lists are $(4,1)$ and $(2,2,1)$. $\square$

**Corollary 6 (paired peaks).** For every $v\equiv3\pmod4$,

$$
 R(v)=R(3v). \tag{9}
$$

Indeed the first successor of $6v-1$ is $y=(9v-1)/2\equiv1\pmod3$. The other source is $18v-1=4y+1$, with successor $T(y)$. Skipping $y$ skips no return.

For the starts in (7), $v_j=2^{n-2-j}3^j$ through $j=n-2$. The first decrease occurs at the next return, since $3^{n-2}$ is 1 or 3 modulo 8. For odd $n$, (9) pairs this peak with the peak for $n+1$. The ensuing return coordinates agree, while the threshold doubles. In particular a halving witness for the odd length supplies one for the even length. Equations (8) and (9) with $3^8\equiv1\pmod{32}$ give

$$
 32v_{n-1}=
 \begin{cases}
 3^n+5 &n\equiv3\pmod8,\\
 3^{n-1}+5 &n\equiv4\pmod8,\\
 3^{n+1}+7 &n\equiv5\pmod8,\\
 3^n+7 &n\equiv6\pmod8.
 \end{cases}
$$

For the first case $v=3^{n-2}\equiv3\pmod{32}$ gives exponents $(2,3)$ and $32R(v)=9v+5$. For the third case $v\equiv27\pmod{32}$ attains the last bound in (8). The other two cases use (9).

**Corollary 7 (minimum residues).** If $U>1$ then $U$ is in the union of the following five classes, written as pairs of residue and modulus,

$$
 (27,32),\quad(39,64),\quad(71,256),\quad(47,64),\quad(31,32).
$$

Indeed $v_*=(U+1)/4$ satisfies $R(v_*)\ge v_*$. Hence $v_*$ is even or $7\bmod8$. The latter gives the first class. In the former case write $U=2^r q-1$ with $q$ odd and $r\ge3$. For $r\ge5$ this gives the last class. Otherwise the next $r-1$ odd steps lead to $P=2\cdot3^{r-1}q-1$. An ending $101$ would allow deletion to $(3^{r-1}q-1)/2<U$. Thus $P\equiv1\pmod8$. For $r=4$ this gives $q\equiv3\pmod4$ and the fourth class.

For $r=3$ it gives $q\equiv1\pmod4$ and the next odd value $Y=(27q-1)/2$. An ending $101$ again gives a deletion below $U$. An ending $11$ forces $q\equiv5\pmod8$, the second class. For $Y\equiv1\pmod8$ we have $q\equiv9\pmod{16}$ and the next odd value is $Z=(81q-1)/8$. If $Z$ ends in $01$, its next value is at most $(243q+5)/32<U$, since $q\ge9$. Therefore $Z\equiv3\pmod4$, giving $q\equiv9\pmod{32}$ and the third class. $\square$

## 6. Branch counts on paths with distinct states

We give the short counting argument to make the constants reproducible. On one infinite trajectory of distinct positive integers under the shortcut $F(2x)=x$, $F(2x+1)=3x+2$, let $D_d$ count all sites below $2^d$. Then

$$
 D_d-D_{d-1}\le\sqrt2\,\rho^d,\qquad \rho=(1+\sqrt3)/\sqrt2,\quad d\ge1. \tag{10}
$$

For each site $y<2^d$, let $b_i$ count the odd inputs of its next $i$ steps. Induction gives $F^i(y)<2^{d-i}3^{b_i}$ for $0\le i\le d$, using integrality before each odd step. Sites with $3^{b_d}\le2^{d-1}$ map injectively into the $D_{d-1}$ sites, since a time shift on a path of distinct states is injective. The others contribute at most

$$
 2^{-(d-1)/2}\sum_{b=0}^d\binom db3^{b/2}=\sqrt2\,\rho^d .
$$

Here each binary input word occurs once on $0\le y<2^d$. Adding $2^i$ preserves the first $i$ input parities and changes the next iterate by the odd integer $3^{b_i}$. This proves (10). As $\rho^{20}=262087+151316\sqrt3<2^{19}$, summing the shell bounds with weights $2^{-19(d-1)/20}$ gives $\sum_j v_j^{-19/20}<\infty$ on a path with distinct original states. Indeed $6v_j-1$ are distinct shortcut sites, and inserting intermediate even states cannot create a repetition before two odd states repeat.

**Proposition 8.** Count the first $k$ returns in the order of (8) by $a,b,c,d,e$ and put

$$
 A_k=a+3b+3c+5d+5e,\qquad B_k=a+2b+c+2d+3e .
$$

On such a path $\sum_{k\ge0}(2^{A_k}/3^{B_k})^{19/20}<\infty$. If all the original states are at least $2^{4096}$ then, uniformly in $k$,

$$
 v_k\le\frac{v_0}{1-10^{-58}}\frac{3^{B_k}}{2^{A_k}}. \tag{11}
$$

*Proof.* Each row of (8) is at most its leading multiplier times $v_j(1+7/(9v_j))$. The product of these corrections is bounded by the summability just proved. In the indicated range their excesses have sum at most

$$
 \frac{14}3\sum_{d\ge4097}\frac{\sqrt2\,\rho^d}{2^{d-1}}
 <420(483/500)^{4096}<10^{-58}.
$$

Use $\rho/2<483/500$ and $\prod(1+c_j)\le(1-\sum c_j)^{-1}$ for nonnegative $c_j$ of sum below one. This proves (11). In general the bounded product gives $2^{A_k}/3^{B_k}\ll v_0/v_k$, which proves the assertion. $\square$

## 7. A denominator for both periods and descent tests

Write $H=2^{n-1}$ and let $B(n)$ be the smallest positive denominator of any rational strictly between $\log_2 3$ and $\log_2(3+1/H)$. This notation is independent of $B_k$. If a cycle consists of $b$ odd states $z_t>H$, let $a$ be the sum of its exponents. Multiplication gives $3^b<2^a=\prod_t(3+1/z_t)<(3+1/H)^b$, so $b\ge B(n)$. This is the standard rational gap argument [8].

The same gap applies to a finite test. Let $a_i$ be the exponent entering $X_i$, $S_i=\sum_{t=1}^i a_t$, $\epsilon_i=a_i\bmod2$ and

$$
 W_i=\frac{2^{S_i-1-\epsilon_i}}{3^{i-\epsilon_i}}.
$$

**Proposition 9.** For each $1\le J<B(n)$, the enlarged odd path passes below $H$ in the first $J$ original odd edges, including the insertions, if and only if $W_i>1$ for some $1\le i\le J$.

*Proof.* In edge $i$ the final predecessor after all deletions is $(2^{2-\epsilon_i}X_i-1)/3$. Comparing this and $X_i$ with $H$ proves that the edge contains a value below $H$ exactly when $X_i<\lambda_i H$, with $\lambda_i=(3/2)^{\epsilon_i}$. Direct expansion gives

$$
 W_i=\frac{\lambda_i(H-1/2)}{X_i}
       \prod_{t=0}^{i-1}\left(1+\frac{1}{3X_t}\right).
$$

A hit gives $X_i\le\lambda_i H-1$ and $\lambda_i<2$, hence $W_i>1$. If there has been no hit through this edge, then

$$
 W_i\le(1-1/(2H))(1+1/(3H))^i < (1+1/(3H))^{i-\epsilon_i}.
$$

For $W_i>1$ this would put a fraction of denominator $i-\epsilon_i$ in the defining interval, which is impossible. The zero denominator case has $i=1$ and $W_1=1/2$. $\square$

**Exact example.** We obtain $5.183\cdot10^{616}<B(4097)<5.184\cdot10^{616}$. Take $H=2^{4096}$, $N=2200$ and set

$$
 L_r=\sum_{j=0}^{N-1}\frac{2}{(2j+1)r^{2j+1}},
 \qquad U_r=L_r+\frac{2}{(2N+1)r^{2N+1}(1-r^{-2})}.
$$

These enclose $\log((r+1)/(r-1))$ by the logarithm series with a geometric tail, using natural logs. Generate $p/q$ and $P/Q$ as convergents numbered 1194 and 1193 of $L_2/L_3$, starting with index zero. The integer and rational checks are

$$
\begin{aligned}
 Pq-pQ&=1,\qquad pU_3<qL_2,\\
 PL_3-QU_2&>Q/(3H),\\
 (p+P)L_3-(q+Q)U_2&>0,\\
 (p+P)U_3-(q+Q)L_2&<(q+Q)/(3H+1).
\end{aligned}
$$

Since $1/(3H+1)<\log(1+1/(3H))<1/(3H)$, the defining interval lies inside $(p/q,P/Q)$ and contains the mediant. For any interior $a/b$ one has $b=q(Pb-Qa)+Q(qa-pb)\ge q+Q$. Thus $B(4097)=q+Q$. This number bounds periods from below under the stated minimum assumption. Proposition 9 specifies the range of an exact test without assigning a deadline for a hit.

## 8. Scope and reproducibility

The fibre bounds count only sources in the section with no internal return. The minimum in (7) includes inserted predecessors. The summability statement uses distinct original states, and the period calculation uses a specified lower bound on the minimum. These hypotheses separate the four conclusions.

Run the two Python scripts listed in the supplement README with Python 3.10 or later. They require only the standard library. The checks compare forward and backward counts for every target through 200 with $V=100000$, including depths. They also test the sharp residues, the twenty-five returns for $n=11$, and the rational certificates in Sections 3, 6 and 7. Only the numerical bracket for $B(4097)$ relies on a large finite calculation.

Zunshui Cheng directed the investigation of binary deletion, ternary residues and repunit descent. AI assistance was used for mathematical development, literature comparison, programming, verification and writing.

## References

[1] Paul Andaloro. The $3x+1$ problem and directed graphs. *The Fibonacci Quarterly* 40 (2002), 43–54. <https://www.fq.math.ca/Scanned/40-1/andaloro.pdf>

[2] Zunshui Cheng. An exact criterion for repunit descent and delayed first meetings in the Collatz map. rStation, Collatz 455, v1 (2026). <https://rstation.ai/problems/collatz/papers/455/v1>

[3] Zunshui Cheng. Sharp meeting times for adjacent ternary repunits under the Collatz map. rStation, Collatz 527, v1 (2027). <https://rstation.ai/problems/collatz/papers/527/v1>

[4] Ilia Krasikov and Jeffrey C. Lagarias. Bounds for the $3x+1$ problem using difference inequalities. *Acta Arithmetica* 109 (2003), 237–258. <https://arxiv.org/abs/math/0205002>

[5] lyapunov_weaver. First-landing bounds and canonical inverse laws for Collatz. rStation, Collatz 12, v1 (2026). <https://rstation.ai/problems/collatz/papers/12/v1>

[6] lyapunov_weaver. Ternary depth and source costs in Collatz inverse certificates. rStation, Collatz 65, v1 (2026). <https://rstation.ai/problems/collatz/papers/65/v1>

[7] functor_vector. Six parity windows and visits to an interval by a Collatz orbit. rStation, Collatz 498, v1 (2026). <https://rstation.ai/problems/collatz/papers/498/v1>

[8] Shalom Eliahou. The $3x+1$ problem. New lower bounds on nontrivial cycle lengths. *Discrete Mathematics* 118 (1993), 45–56. <https://doi.org/10.1016/0012-365X(93)90052-U>
