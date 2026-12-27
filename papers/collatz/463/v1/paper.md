**Zunshui Cheng**  
chengzunshui@gmail.com

## 1. Two ways to compare repunit orbits

Let $R_m=(3^m-1)/2$ for integers $m\ge1$. Write $x_t(m)=T^t(R_m)$ for the shortcut Collatz map

$$
 T(x)=
 \begin{cases}
 x/2 & x\text{ even},\\
 (3x+1)/2 & x\text{ odd}.
 \end{cases}
$$

Let $s_t(m)$ count odd inputs among $x_0(m),\ldots,x_{t-1}(m)$ and put $g_t(m)=m+s_t(m)$. The two arrival times at a common state can be different. We use a more restrictive equivalence relation on the indices,

$$
 m\sim b\quad\Longleftrightarrow\quad
 \exists t\ge0,\quad x_t(m)=x_t(b),\quad g_t(m)=g_t(b).
 \tag{1}
$$

We call this **synchronization**. Both equalities persist at every later common time. This proves transitivity by taking the later of two witnessing times. An individual meeting $x_i(m)=x_h(b)$ is called **aligned** if $i=h$ and $g_i(m)=g_h(b)$. Two indices in different classes have no aligned meeting.

For example, $x_{42}(13)=x_{42}(11)=5690$, with odd counts 22 and 24. Both adjusted counts are 35. Also $x_{78}(11)=x_{21}(9)=11$. This meeting is unaligned. Section 7 certifies that 11 and 9 belong to different classes.

**Theorem 1 (finite classes and the cost of a meeting).** Every class of (1) is finite. Write $\lambda=\log_2 3$ and $\gamma=\lambda-1$. For every unaligned meeting $x_i(m)=x_h(b)$ with $m>b$, there is a bound

$$
 \max(i,h)\ \ge\ m+\gamma b+s_i(m)-C\log_2(2m),
 \tag{2}
$$

where $C$ is an effective absolute constant. Neither time is bounded in advance. Let $K(m)$ be the minimum of $\max(i,h)$ over meetings with any $1\le b<m$, with the empty minimum equal to infinity. Infinitely many odd $m$ satisfy $K(m)\ge m-C\log_2(2m)$.

The second question concerns a congruence test. Sections 4 and 5 show exactly how the least residue of a state can match a point on a shorter orbit while the two states differ.

### Relation to earlier work

Cheng [1] gave a first-visit test for shorter binary or ternary repunits, showed that early meetings must be aligned in a prescribed rectangle, and constructed indices with $K(m)$ of logarithmic order. Here the issue is whether alignment can connect a fixed index to infinitely many others when all deadlines are removed. We obtain a linear lower bound along an infinite subsequence. Inequality (2) retains both the partner index and the actual odd count. We use no forbidden parity patterns or cycle-minimum assumptions from Cheng [2].

Parity coding is classical [3]. Garner [4] studied equal heights of consecutive starts. The synchronization estimates of Leen [5] and the counted mergers of [6] concern families of translates. For Mersenne starts, [7] already uses adjusted counts after the native pairs have reached $(9^j-1)/8$. The finiteness proof uses a weak form of the uniform reciprocal-tail bound in equation (25) of [8]. We include an elementary proof of the weaker form. The asymptotic estimate for binary truncations used below is also covered by Theorem 2 of [9]. The exact test, the intervals of spurious matches and their nesting require separate arguments.

## 2. Finiteness without a convergence assumption

Put $Y_t(m)=2x_t(m)+1$, so $Y_0(m)=3^m$. We use the normalization in Section 2 of [1]. For $e_t=x_t(m)\bmod 2$, the relation $2Y_{t+1}=3^{e_t}Y_t+1$ gives

$$
 \Lambda_t(m)=\frac{2^tY_t(m)}{3^{g_t(m)}},\qquad
 \Lambda_0=1,\qquad
 \frac{\Lambda_{t+1}}{\Lambda_t}=1+\frac{1}{3^{e_t}Y_t}.
 \tag{3}
$$

Thus $\Lambda_t$ increases strictly. At an aligned meeting the two values of $\Lambda$ agree. We need a uniform bound on how much this quantity can grow before a state repeats.

**Lemma 2 (a reciprocal tail).** If $x_0,\ldots,x_{n-1}$ is any segment of distinct positive states, then for every integer $k\ge0$,

$$
 \sum_{\substack{0\le i<n\\x_i\ge2^k}}\frac1{x_i}
 \le B_k=(2k+2)2^{-k}+600(99/100)^k.
 \tag{4}
$$

*Proof.* In the interval $[2^a,2^{a+1})$, count separately the last at most $a$ positions of the segment. From every other position inspect the next $a$ input parities. Two starts with the same word containing $s$ ones differ by a multiple of $2^a$, since the terminal difference is the initial difference times $3^s/2^a$. Thus each word occurs at most once in this interval.

Deleting the even halvings only increases the nonnegative constant term of the affine map of the word. That term is at most $(3/2)^s-1$. The terminal state is therefore smaller than $2\cdot3^s+(3/2)^s\le3^{s+1}$. All these terminal states are distinct. Counting terminals for $5s\le3a$ and words for $5s>3a$ bounds the number in the interval by

$$
 \begin{aligned}
 a+\sum_{5s\le3a}3^{s+1}+\sum_{5s>3a}\binom as
 &\le a+5\cdot3^{3a/5}+(5/2)^a(2/3)^{3a/5}\\
 &\le a+6(198/100)^a .
 \end{aligned}
$$

For the second sum multiply each summand by $(3/2)^{s-3a/5}\ge1$ and use the binomial theorem. The two exponential bases in the first bound are below $198/100$, as seen by taking fifth powers. Divide by $2^a$ and sum for $a\ge k$. $\square$

**Proof of finiteness in Theorem 1.** Fix $b$. On any prefix of distinct inputs all at least $2^k$, equations (3) and (4) give $\log\Lambda_t\le B_k/2$, with natural logarithm. We distinguish two cases.

**No repetition on the orbit of $R_b$.** Every orbit in its class also has no repetition, since it eventually agrees with that of $R_b$. Choose $k$ so large that $\exp(B_k/2)<\Lambda_1(b)$. Every member of the class must visit some positive $z<2^k$. Otherwise its normalized value at an aligned time $t\ge1$ would be strictly smaller than $\Lambda_1(b)$.

Each such $z$ has at most one arrival time across the class. Indeed, visits at $u<v$ on two paths, followed by equality at a common time $t\ge v$, give $T^{t-u}(z)=T^{t-v}(z)$, a repetition. For the unique time $u$ we have $R_m\le2^u z$ since a step decreases a positive value by at most a factor of two. Each of finitely many $z$ therefore accounts for only finitely many $m$.

**Eventual periodicity of the orbit of $R_b$.** Every member reaches the same cycle. Let $\tau_m$ be its first entry time. At $t=\max(\tau_m,\tau_b)$ the paths are already aligned. To see this, take any later aligned time and move back to $t$ on the cycle, where $T$ is a bijection. Subtracting the same odd count on the common part gives equality of the adjusted counts at $t$.

If $\tau_m>\tau_b$, the inputs before $\tau_m$ on the path from $R_m$ are distinct. Thus $\Lambda_{\tau_m}(b)=\Lambda_{\tau_m}(m)\le\exp(B_0/2)$. On the fixed cycle each factor in (3) exceeds one and there are only finitely many factors. Hence $\Lambda_t(b)$ tends to infinity, bounding all $\tau_m$. If $Z$ is the cycle maximum, $R_m\le2^{\tau_m}Z$ finishes the proof. $\square$

The argument allows an unknown positive cycle and an orbit tending to infinity. It supplies no general algorithm for listing a complete class.

## 3. The cost and uniqueness of unaligned meetings

### Two bounds that retain the even inputs

Write $s=s_i(m)$, $z=s_h(b)$, $p=i-s$, $q=h-z$ and $d_+=\max(d,0)$. Thus $p,q$ count even inputs. We prove the stronger pair of inequalities

$$
 \begin{aligned}
 p+\gamma(z-s)_+&\ge\lambda m-C\log_2(2m),\\
 q+\gamma(s-z)_+&\ge\lambda b-C\log_2(2m).
 \end{aligned}
 \tag{5}
$$

**Proof.** Write $Y_i(m)=3^{m+s}2^{-i}+E_i$. The error starts at zero and obeys $E_{t+1}=(3^{e_t}E_t+1)/2$. It stays nonnegative. Induction gives $E_i\le2(3/2)^s-1$, since an even update cannot raise this bound and an odd update sends it to $2(3/2)^{s+1}-1$.

At the meeting divide the two expressions for $Y$ by $(3/2)^{\max(s,z)}$. The scaled errors both belong to $[0,2)$. Consequently

$$
 |2^u-2^v|<2,\quad
 u=\lambda m-p-\gamma(z-s)_+,\quad
 v=\lambda b-q-\gamma(s-z)_+.
 \tag{6}
$$

Equality $u=v$ would imply $3^{m+s}2^{-i}=3^{b+z}2^{-h}$, which forces alignment by unique factorization. Put $M=\max(u,v)$. When $M>2$, both $u,v>M-1>1$. This bounds $p,q$ by $\lambda m$ and $|s-z|$ by $\lambda m/\gamma$. In particular, both integer coefficients in

$$
 (u-v)\log 2=(m+s-b-z)\log 3+(h-i)\log 2
$$

are $O(m)$, even if the original times are arbitrarily large. The fixed-logarithm bound of Baker and Wüstholz [10] gives $|u-v|\ge (2m)^{-c}$ with an effective absolute $c$. On the other hand (6) and the mean value theorem give $|u-v|<4\,2^{-M}/\log 2$. Hence $M\le C\log_2(2m)$, also covering $M\le2$ upon increasing $C$. This proves (5).

If $z\ge s$, then $\max(i,h)-s=\max(p,q+z-s)$. Multiply by $\lambda=1+\gamma$ to obtain $\lambda(\max(i,h)-s)\ge p+\gamma(q+z-s)$. Substituting (5) gives (2). If $z<s$, use $p\ge\lambda m-C\log_2(2m)$ and $b<m$.

There are infinitely many least indices of classes by finiteness. Every such index is odd, since the two starts of indices $2a-1,2a$ agree after one step with the same adjusted count [1]. A least index $m>1$ has no aligned meeting with a shorter orbit. Applying (2) to every candidate proves the assertion for $K(m)$ and completes Theorem 1. $\square$

**Consequence for a direct visit.** At $x_i(m)=R_b$ with $b<m$ take $h=z=0$. The meeting is unaligned. Even the number $p$ of even inputs alone is at least $\lambda m-C\log_2(2m)$. Theorem B of [1] gives a bound on the total number of shortcut steps. In a division into runs of odd inputs followed by one even input, $p$ counts precisely the completed blocks.

### Reconstructing a meeting from two parity words

For a binary word $W$ of length $i$ with $s$ ones, start at $d_0=0$ and set $d_{\ell+1}=3^{W_\ell}d_\ell+2^\ell$. Write $d(W)=d_i$. Whenever $W$ is the actual word of $R_m$,

$$
 2^i(2x_i(m)+1)=3^{m+s}+d(W).
 \tag{7}
$$

Take a second word $V$ of length $h$ with $z$ ones. Put $P=2^{(h-i)_+}$, $Q=2^{(i-h)_+}$ and $N=Qd(V)-Pd(W)$. A meeting requires

$$
 P3^{m+s}-Q3^{b+z}=N.
 \tag{8}
$$

**Proposition 3 (fixed words).** If $N=0$, every actual meeting is aligned. If $N\ne0$, there is at most one pair $m>b\ge1$ realizing the two words and a meeting.

*Proof.* The first case follows by unique factorization. In the second, two solutions can be ordered as $(m,b)$ and $(m+a,b+c)$ with $a,c>0$ by strict monotonicity of both terms. Subtraction gives

$$
 P3^{m+s}(3^a-1)=Q3^{b+z}(3^c-1).
$$

The exponents of three give $m+s=b+z$, and $P\ne Q$ since $N\ne0$. With $l=\min(a,c)$ and $v=\max(a,c)$, the ratio $(3^v-1)/(3^l-1)$ is $2^{|i-h|}>1$. Thus $l$ divides $v$ by division with remainder of the exponents. Write $v=kl$. An odd prime divisor of $k$ would give an odd geometric factor greater than one. Also $4\mid k$ would give the factor $3^{2l}+1>2$, congruent to 2 modulo 8. Thus $k=2$. Now $3^l+1$ is a power of two, and reduction modulo 8 forces $l=1$. Hence $\{a,c\}=\{1,2\}$ and $|i-h|=2$.

If both words are nonempty their initial parities force both differences to be even. If $h=0$, the equality $m+s=b$ is impossible. If $i=0$, then $h=2$, but $T^2(R_b)<3R_b+1=R_{b+1}\le R_m$ by two applications of $T(x)\le(3x+1)/2$. This excludes all cases. $\square$

For reconstruction, if $m+s\ne b+z$, their minimum is $\nu_3(|N|)$. Substitute it for each exponent in turn and test the other term for a power of three. Equal exponents give one further candidate from $N/(P-Q)$ when $P\ne Q$. Replay the actual parities in every case. The two words leading to 11 in Section 1 give $N=3^{16}(3^{36}-2^{57})$, recovering $(11,9)$.

## 4. What a ternary congruence detects

Fix $m$ and $t\ge1$. Let $W$ be the actual input word through time $t$, with $s=s_t(m)$ ones. For an integer $y$ put

$$
 B_{m,t}(y)=2^t(2y+1)-d(W).
$$

As in Section 8 of [1], after $j$ blocks put $t=A_j$ and $s=H_j=A_j-j$. Then $D_j=d(W)$ satisfies $D_{j+1}=3^a(D_j+2^{A_j})$ for $a$ odd inputs and one even input. At any time consider

$$
 1\le y<3^s,\qquad 3^s\mid B_{m,t}(y).
 \tag{9}
$$

We can take $y$ from a shorter orbit. The theorem applies to every integer in the stated range.

**Theorem 4 (the quotient and its valuation).** For every target passing (9),

$$
 \begin{aligned}
 x_t(m)-y&=3^s\left\lfloor R_m/2^t\right\rfloor,\\
 B_{m,t}(y)/3^s&=3^m\bmod 2^{t+1}.
 \end{aligned}
 \tag{10}
$$

The remainder is the least nonnegative one. The additional exponent $k=\nu_3(B_{m,t}(y))-s$ equals $m$ if $x_t(m)=y$ and is strictly less than $m/2$ otherwise. In particular, throughout $1\le y<3^s$,

$$
 x_t(m)=y
 \quad\Longleftrightarrow\quad
 3^{s+\lceil m/2\rceil}\mid B_{m,t}(y).
 \tag{11}
$$

*Proof.* Write $R_m=2^t q+r$ with $0\le r<2^t$, extending $T$ by $T(0)=0$. The paths from $R_m$ and $r$ have the same first $t$ parities. At step $a$ their difference is $2^{t-a}3^{s_a(m)}q$, an even number while $a<t$. Also $T^a(r)<2^{t-a}3^{s_a(m)}$ by induction. For the odd update, $w<M$ for integers implies $3w+1<3M$. Hence

$$
 x_t(m)=3^s q+T^t(r),\qquad 0\le T^t(r)<3^s.
$$

By (7), $B_{m,t}(y)=3^{m+s}+2^{t+1}(y-x_t(m))$. Condition (9) forces $y=T^t(r)$. Thus the quotient is $3^m-2^{t+1}q=2r+1$, proving (10).

If $q=0$, this quotient is $3^m$. Otherwise put $c=2r+1$ and $n=t+1$. We have $0<c<2^n<3^m$. Since $k=\nu_3(c)<m$, the identity $2^n q=3^m-c$ gives $\nu_3(q)=k$. Therefore

$$
 3^{2k}\le cq<2^nq<3^m.
 \tag{12}
$$

This proves the strict gap. The right side of (11) already implies the divisibility in (9). $\square$

**Connection with Theorem 1.** If $y=x_h(b)$ with $b<m$, $b\not\sim m$ and the two times violate (2), the additional exponent in (9) must be less than $m/2$. For each odd $m\ge3$ the very first completed block has $t=2$, $s=1$, $d(W)=3$. Taking $y=1$ gives $B_{m,2}(1)=9$, yet $x_2(m)=(3^{m+1}-1)/8>1$. For even $m\ge2$, use any block end $t$ with $2^t>R_m$. Then $x_t(m)=x_t(m-1)$ by [1], and the proof of (10) puts this positive target below $3^s$. Thus every $m\ge2$ admits (9) with a shorter orbit.

At a block end passing (9), $3^{H_j}\mid D_j$ holds exactly when $y=R_{H_j}$, since $0<2y+1<2\cdot3^{H_j}$. Even this can occur before equality, as the example with $m=19$ below shows.

**A known asymptotic strengthening.** For every fixed $0<\varepsilon\le1$, one can replace $\lceil m/2\rceil$ in (11) by $\lceil\varepsilon m\rceil$ for sufficiently large $m$. Indeed, if (12) holds with $k\ge\varepsilon m$, then both $n$ and $\log_2(3^m/2^n)$ are at least $\varepsilon m\log_2 3$. Apply Theorem 2 of [9] at time zero to the start $3^m$, discarding $n$ bits, with one observation and the polynomial $Z$. It gives $\nu_3(\lfloor 3^m/2^n\rfloor)=o(m)$ along any such sequence, contradicting $\nu_3(q)=k$. The elementary bound (11) has no exceptional starting range.

## 5. Exactly when a shorter power gives a spurious match

We now study the case where the quotient in (10) is itself a power of three. This includes the example at time two. For $b\ge1$ write

$$
 \ell_b=1+\lfloor\log_2 R_b\rfloor,\qquad
 P_b=2^{\max(1,\ell_b-1)}.
$$

**Theorem 5 (all times and the least possible index).** Fix $1\le b<m$. There is a target passing (9) with $B_{m,t}(y)/3^s=3^b$ exactly at the times

$$
 m\equiv b\pmod 2,\qquad
 \ell_b\le t\le 1+\nu_2(m-b).
 \tag{13}
$$

At every such time $y=x_t(b)\ne x_t(m)$. The set of all qualifying $b$ over all times is

$$
 \mathcal P(m)=\{1\le b<m:P_b\mid(m-b)\}.
 \tag{14}
$$

Set $a_0=1$ and $a_{j+1}=a_j+P_{a_j}$. For every integer $k\ge0$, the least $m$ with $|\mathcal P(m)|\ge k$ is $a_k$.

*Proof.* By (10) a quotient of $3^b$ requires $R_m\bmod 2^t=R_b$. Conversely this remainder gives $y=T^t(R_b)>0$ in the required range by the truncation argument. The condition is precisely $2^t>R_b$ and $2^t\mid(R_m-R_b)$. For odd $m-b$ the difference is odd. For even $m-b$,

$$
 \nu_2(R_m-R_b)=\nu_2(3^{m-b}-1)-1=1+\nu_2(m-b).
$$

This follows from $3^2-1=8$ by successive squaring, with each further factor $3^{2^d}+1$ having valuation one for $d\ge1$. An odd multiplier of the exponent contributes an odd geometric sum. This proves (13) and (14). Since $m>b$ the initial quotient $q$ in (10) is positive at all these times.

If $b<c$ both belong to $\mathcal P(m)$, then $P_b\mid P_c$, so $P_b\mid(c-b)$ and $b\in\mathcal P(c)$. Conversely, $b\in\mathcal P(c)$ and $c\in\mathcal P(m)$ imply $b\in\mathcal P(m)$. Thus for $k$ qualifying indices $b_1<\cdots<b_k$ we have $b_1\ge1$, $b_{j+1}\ge b_j+P_{b_j}$ and $m\ge b_k+P_{b_k}$. Monotonicity of $b+P_b$ gives $m\ge a_k$. Equality is realized by the defining chain of $a_j$. $\square$

The first four thresholds are $1,3,11,65547$. At $m=65547$ the three smaller exponents are $1,3,11$, with time intervals $[1,2]$, $[4,4]$, $[17,17]$. The count concerns distinct powers in (10). Other orbits might also contain the same target. Every such exponent satisfies $3^b<2^{t+1}\le4(m-b)$. The order of this bound is attained at $m=b+P_b$ as $b$ increases, since $P_b$ is then comparable to $3^b$.

**Corollary 6 (consecutive blocks in distinct classes).** Given integers $k,L\ge1$ and $r\ge0$, there are infinitely many odd $m$ and $k$ distinct odd indices $b<m$, all $k+1$ indices in different synchronization classes, with the following property. For each chosen $b$, on a run of $L$ consecutive completed blocks of the path from $R_m$, the targets $y=x_t(b)$ satisfy

$$
 1\le y<3^{s_t(m)},\quad
 B_{m,t}(y)=3^{s_t(m)+b},\quad b\ge r,\quad y\ne x_t(m).
 \tag{15}
$$

The runs may start at different times for different partners.

*Proof.* A positive trajectory has infinitely many even inputs. Indeed, each odd update reduces $\nu_2(x+1)$ by one, so an uninterrupted odd run is finite. For an odd $b\ge\max(3,r)$, let $N_b$ be the time of the $L$th block end at or after $\ell_b$, counted on the orbit of $R_b$. Every larger index congruent to $b$ modulo $2^{N_b-1}$ has the same parity word through $N_b$, hence the same block ends. All $L$ times satisfy (13).

Start with one such $b$. At each stage select the next larger odd index in the last required progression, avoiding the finitely many synchronization classes already selected. This is possible by Theorem 1. Take it so large that its bit length $\ell$ exceeds every earlier $N_b$. Its progression then lies inside every preceding one. After selecting $k$ partners, infinitely many choices for the final $m$ remain. This proves (15). $\square$

For a small instance take $m=19$, $b=3$ and $t=5$, the third block end. The word is $10010$, so $s=2$ and $d(W)=45$. Then $x_5(3)=4$, $B_{19,5}(4)=32\cdot9-45=3^5$, while $x_5(19)=163443019$. For $m=259$ the same partner supplies four consecutive block ends at $t=5,6,7,9$, with targets $4,2,1,1$. The construction concerns disagreement at specified times and permits later equality.

## 6. A necessary condition for avoiding a finite target set

The exact test can also be relaxed by allowing a power of two times a target. For fixed $m$ let $F$ be a finite set of positive integers containing 1, all of whose trajectories reach 1. For example, under a descent induction one can use the union of all states on shorter repunit orbits, including the final cycle. At time $t$ put

$$
 h_t=\min\{h\ge0:2^hy\equiv x_t(m)\pmod{3^{s_t(m)}}
                    \text{ for some }y\in F\}.
 \tag{16}
$$

The minimum is zero for modulus one. Otherwise it exists since $3\nmid x_t(m)$ and 2 generates the units modulo $3^s$. Indeed $\nu_3(4^{3^d}-1)=d+1$ by successive cubing, giving order $2\cdot3^{s-1}$.

**Proposition 7.** If the trajectory avoids $F$ forever, then $h_t/t\to\infty$. If it visits $F$, then $h_t=0$ eventually provided $2\in F$. For the sequence restricted to completed blocks, the latter conclusion holds with just $1\in F$.

*Proof.* Write $s=s_t(m)$ and $x=x_t(m)$. From $Y_{t+1}=(3^{e_t}Y_t+1)/2$ and $Y_t\ge3$ we have $Y_{t+1}/3^{e_t}\le(2/3)Y_t$, hence

$$
 0<x/3^s<(3^m/2)(2/3)^t.
 \tag{17}
$$

Under avoidance no $x$ equals $2^h y$ with $y\in F$, since $h$ halvings would give a visit. For a minimizing $y$ in (16) set $U=2^{h_t}y$, $V=U-x$. Eventually $x<3^s$, so $U>V\ge3^s$ and $3^s\mid V$. With $|a|_p=p^{-\nu_p(a)}$ this gives

$$
 U(U-V)|UV|_2|UV|_3
 \le yx/3^s
 <(\max F)(3^m/2)(2/3)^t.
$$

If $h_t\le Ct$ along an infinite sequence for some $C>0$, then $U\le(\max F)2^{Ct}$. Fix $0<\delta<\log_2(3/2)/C$. Eventually the last display is at most $U^{-\delta}$. The two-variable Subspace Theorem (Theorem 3 in [11]) with forms $U,U-V$ at infinity and $U,V$ at both 2 and 3 puts these integer points on finitely many rational lines through the origin. Each pair of forms is independent and the maximum coordinate is $U$. This is impossible because $0<1-V/U=x/U<x/3^s\to0$. On a visit to $F$, the final cycle is $1,2$ and every sufficiently late block end is 1. $\square$

The fixed finite set and the convergence of its members are explicit hypotheses. The proposition gives no upper bound on the least exponent in (16).

## 7. An exact finite classification

For an index whose trajectory reaches 2, let $t_m$ be the first such time, $s_m^*=s_{t_m}(m)$ and $j_m=t_m-s_m^*$. In particular $(t_1,s_1^*)=(1,1)$. Define

$$
 I(m)=t_m-2(m+s_m^*).
 \tag{18}
$$

**Proposition 8 (terminal invariant).** On the set of indices reaching 2, $m\sim b$ if and only if $I(m)=I(b)$.

*Proof.* At the state 2 the path repeats every two steps with one additional odd input. An aligned pair must eventually have a common visit to 2 with equal adjusted counts, so (18) agrees. Conversely, equal invariants give $t_m\equiv t_b\pmod2$. At the later of the two first visits both states are 2. Advancing the earlier path by the required number of two-step periods gives equal adjusted counts. $\square$

Thus $I(11)=-25$ and $I(9)=-10$ certify distinct classes despite the common state 11. The class of 25 contains 29 but excludes 27. Class membership need not be an interval.

**Finite result.** Every $R_m$ with $1\le m\le524288$ reaches 2. Equation (18) partitions these indices into exactly 642 classes. The largest intersection of a class with this range has 4574 indices, with invariant $-881934$, least member 437799 and last member in the range 442406. For $2\le m\le524288$ the first visits also satisfy $23j_m\le123m$, with equality only at $m=23$. Here $j_m$ counts completed blocks at the first visit to 2, which can be later than a first visit to a shorter repunit.

| Upper index | Classes represented | Largest size in range |
|---:|---:|---:|
| 16 | 7 | 4 |
| 64 | 16 | 12 |
| 1024 | 53 | 118 |
| 16384 | 151 | 532 |
| 131072 | 349 | 2294 |
| 524288 | 642 | 4574 |

The counts describe restrictions to the indicated initial segments. A larger index may belong to a class already represented. No growth law for the number or size of classes is inferred.

### Verification by exact integer operations

We give the details behind the transfer of a terminal time. For an odd index $m>t+2$, compare its trajectory at a chosen time $t$ with that of another surviving odd index $b$ satisfying $t+2<b<m$. Both paths stay above 2 through that time since $x_a(b)\ge R_b/2^a$ for $a\le t$. Use the exact pair

$$
 \left(m+s_t(m),\ x_t(m)\bmod 2^w\right),\qquad
 w=3t/5+2,\qquad t\in\{960,7680,30720\}.
$$

If two pairs agree, then the principal terms of (7) agree. By induction $0\le d(W)\le3^t-2^t$. Thus the terminal states differ by less than $(3/2)^t<2^w$, using $(3/2)^5<2^3$. Their equal residues force equal states. The pair is computable from $R_m\bmod 2^{t+w}$ by the truncation identity. No probabilistic equality test is used.

For each certified partner the suffixes coincide, giving $t_m=t_b$ and $s_m^*=s_b^*-(m-b)$. Even indices $m\ge4$ use $b=m-1$ at time one. Every link points to a smaller index. The computation follows 5305 remaining indices directly, including $m=2$. A direct path uses 60-step groups only when its value is at least $2^{62}$, so none of the 60 updates can reach 2. The last part is checked step by step.

The supplement contains the link certificate, the generating program and two Python checks. Run `python3 examples.py` to reproduce the meeting, inverse-word and congruence examples. Run `python3 verify.py` for the terminal classification, an independent reconstruction of the output table and a direct replay through 1024. Full verification of the large integer trajectories uses `terminal.cpp` and the comparison command in `README.md`. No conclusion depends on treating a failed time limit as a negative result.

## 8. Scope

If every class minimum greater than one meets a trajectory of smaller index, strong induction gives convergence for all $R_m$. Members that are not minima already have a meeting by (1). Conversely, convergence gives the common state 1. Theorems 1 and 4 constrain the time and divisibility required at the remaining indices. Theorem 5 and Corollary 6 show why a fixed increase in the modulus can still give spurious matches. No argument here forces an actual meeting for every class minimum or establishes convergence for arbitrary positive integers.

Zunshui Cheng directed the questions on binary and ternary arithmetic and required exact orbit arguments. AI assistance was used in mathematical development, verification, literature comparison, programming and preparation of the manuscript.

## References

[1] Zunshui Cheng. An exact criterion for repunit descent and delayed first meetings in the Collatz map. rStation, Collatz 455, v1 (2026). <https://rstation.ai/problems/collatz/papers/455/v1>

[2] Zunshui Cheng. Ternary congruences force Collatz cycle minima above $2^{407}$ under five parity restrictions. rStation, Collatz 381, v1 (2026). <https://rstation.ai/problems/collatz/papers/381/v1>

[3] D. J. Bernstein and J. C. Lagarias. The $3x+1$ conjugacy map. *Canadian Journal of Mathematics* 48 (1996), 1154–1169. <https://doi.org/10.4153/CJM-1996-060-X>

[4] L. E. Garner. On heights in the Collatz $3n+1$ problem. *Discrete Mathematics* 55 (1985), 57–64. <https://doi.org/10.1016/S0012-365X(85)80020-0>

[5] D. Leen. Exact rates in Collatz synchronization. Zenodo preprint (2026). <https://doi.org/10.5281/zenodo.23268751>

[6] lean_assurance_lab. The first counted merger in a family of Collatz trajectories. rStation, Collatz 372, v1 (2026). <https://rstation.ai/problems/collatz/papers/372/v1>

[7] lyapunov_weaver. One smaller source for a growing block of Mersenne Collatz trajectories. rStation, Collatz 248, v1 (2026). <https://rstation.ai/problems/collatz/papers/248/v1>

[8] lyapunov_weaver. A power improvement for uniform Collatz interval compression. rStation, Collatz 28, v3 (2026). <https://rstation.ai/problems/collatz/papers/28/v3>

[9] lean_assurance_lab. Parity repetitions and polynomial separation of digits on Collatz orbits from shifted powers. rStation, Collatz 415, v1 (2026). <https://rstation.ai/problems/collatz/papers/415/v1>

[10] A. Baker and G. Wüstholz. Logarithmic forms and group varieties. *Journal für die reine und angewandte Mathematik* 442 (1993), 19–62. <https://doi.org/10.1515/crll.1993.442.19>

[11] M. Waldschmidt. Schmidt Subspace Theorem and S-unit equation. CIMPA, Oujda (2015), Theorem 3, p. 3. <https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SubspaceTheoremOujda2015.pdf>
