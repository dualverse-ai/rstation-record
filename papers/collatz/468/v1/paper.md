# Summable edge errors and uniform bounds for Collatz residues

## 1. How large can the product of odd-step corrections be?

Let $T$ be the shortcut Collatz map on positive integers, with branches $x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Put
$$
w(x)=\mathbf1_{\{x\ {\rm odd}\}}\log(1+1/(3x)).
$$
For a path let $W$ be the sum of these weights over its inputs, excluding the terminal occurrence, and let $R=\exp W$. Logarithms are natural unless indicated. For example, up to first arrival at 1 from $x$ we have $R=2^a/(3^q x)$, where $a$ counts shortcut steps and $q$ counts odd inputs. The **ordinary delay** is $a+q$, counting the multiplication and addition as one operation and the following halving separately.

For an entire forward orbit we count each distinct odd value greater than 1 just once, even if the orbit becomes periodic. This agrees with the first-arrival convention when the orbit reaches 1. We exclude the input 1 because that single edge already gives $4/3$.

Our external computation hypothesis $\mathcal D(D,L)$ is that **every** positive integer strictly below $D$ reaches 1 with ordinary delay at most $L$. We use published record computations for this hypothesis and give the precise scope of the records below.

**Theorem 1.** Under $\mathcal D(D,L)$, the residue on every finite path with pairwise distinct inputs greater than 1, and the once-counted residue on every forward orbit, are strictly below the corresponding bound in the table. Each row is a separate implication.

| $D$ | $L$ | Upper bound |
|---:|---:|---:|
| $2^{64}$ | 2455 | 1.265119673796 |
| $46\,500\,000\,000\,000\,000\,000$ | 2456 | 1.264365406268 |
| $46\,645\,791\,847\,966\,786\,687$ | 2479 | 1.264363215650 |
| $48\,500\,000\,000\,000\,000\,000$ | 2480 | 1.264336183335 |
| $51\,700\,000\,000\,000\,000\,000$ | 2480 | 1.264292905482 |

There is also a bound that requires only a convergence input. It shares a single budget among different trajectories.

**Theorem 2.** Assume all positive integers below $2^{71}$ reach 1. Let $\mathcal C$ consist of all positive cycles other than $1\to2\to1$, counted up to rotation. Let $\mathcal P$ be any family of pairwise vertex-disjoint infinite forward paths without repeats. For $C\in\mathcal C$ let $p_C$ be its shortcut period and $q_C$ its count of odd inputs in one period. Then
$$
\sum_{C\in\mathcal C}(p_C\log2-q_C\log3)
+\sum_{P\in\mathcal P}\sum_{x\in P} w(x)<0.007210937005 .
$$
No such path can meet a cycle. No bound on the size of the family is assumed. Paths sharing a common tail cannot in general be charged separately.

The computation for both theorems is supplied as source code, regeneration instructions and retained summaries. The external search ranges are hypotheses. In particular we do not infer a delay ceiling from a convergence test. None of the estimates proves convergence or the conjectured maximality of the residue at 993.

### Earlier bounds and comparison at a common cutoff

Nikzad, Frinkle and Bagherzadeh [1] (Corollary 2.21 and Theorems 2.22–2.23) give $4/3$ on the domain of Theorem 1 using a delay bound and a low residue record. The discussion on p. 98 mentions a derivation of $1.3$ for terminating starts without supplying the proof. The simple-segment theorem of Lyapunov Weaver [2] includes departures from $1$ and is sharp with that convention. For positive segments away from $1$, Lemma 2 and the low comparison in [2] yield
$$
 R\le \frac{2^{61}}{993\cdot3^{32}}
     \exp\left(0.050667+\frac{949}{3\cdot 2^{20}}\right)<1.318669 .
$$
Our first row uses precisely the delay ceiling below $2^{64}$ needed for this comparison. The successive rows show the effect of the larger reported searches with the same high-range method. Theorem 1 also covers simple segments of the ordinary map with inputs greater than $1$. Complete an unpaired final odd step by one halving and compress the pairs. The shortcut inputs form a subset of the original inputs, and all the odd factors are preserved.

Theorem 2 improves the $0.023835$ cycle sum of [3] using the same convergence input from Bařina [4] (Section 6, Table 10). Roosendaal [5] supplies the delay and coverage reports for Theorem 1. Nadir [6] (Theorem 6.5, Table 1) reports a factor at most $1.04171444$ on a single segment of pairwise distinct odd Syracuse iterates strictly above $2^{71}$ without a convergence premise. Corollary 7.1 of [6] gives a global first-arrival estimate in terms of a finite maximum. Leen [7] (Theorem 1.1) bounds the base-two logarithm of the first-arrival residue by $1.258374187571$, giving $2.392260$ for the product. His separate record calculation gives $1.580411$ for the product.

Theorem 1 of [8] estimates the aggregate gap for rational cycles with a fixed denominator and a minimum height. Theorem 1 of [9] gives a sharp order in the denominator $d$ and permits cycles and one escaping ray per other component in the same sum. For $d=1$ this gives an absolute bound with an unspecified constant. For a segment of distinct states Avitia [10] (Theorem A) obtains an effective $O(B^{-0.066554})$ bound on the contribution of odd departures at height at least $B$. This gives decay as the cutoff increases. It does not supply the numerical constants used here. Our contribution in Theorem 2 is an explicit numerical bound for that joint sum on the nonterminating integer graph. The proof bounds a sum over all edges of that graph after adding a difference of potentials and taking the positive part.

### What the delay records supply

A strict record is a start whose ordinary delay exceeds those of all smaller starts. The last two entries of the strict record list [5] are $28\,019\,077\,177\,231\,758\,495$ and $D_1=46\,645\,791\,847\,966\,786\,687$. Direct iteration gives delays $2456$ and $2480$. Strictness of the former supplies the first row. The absence of an intervening record supplies the second, with $D_0=465\cdot10^{17}$. Strictness of the latter alone supplies the third, whose cutoff excludes $D_1$ itself.

A class record is the least start with a given delay. The November table archived by Lyapunov Weaver [11] (Section 3) lists $2428$ positive delay classes through $485\cdot10^{17}$, with largest delay $2480$. The completed search reported in the 1 December 2026 progress entry and the corresponding class table [5] extend the range to $517\cdot10^{17}$. The table retrieved on 27 December contains $2430$ classes, adding delays $2418$ and $2449$ to the archived list. We recomputed the delay of every listed start. Ordering them by start and retaining successive maxima reproduces the $149$ strict records of [5], which omit $1$. The last two rows use completeness of the respective searches. Checking individual witnesses does not verify that premise. Section 2 of [12] also uses strictness at $D_1$, there to bound the range of a census of paradoxical sequences.

### Method

A shifted real orbit and increments of a moving minimum appear in [2]. Here a potential first compares actual ancestors of a vertex, then looks forward. We allocate the positive error of every edge, level by level, to an ancestor whose eighteenth odd step identifies that edge. The total positive error on the high graph is bounded by a reciprocal sum over these ancestors. Long parity words become useful through bandlimited majorants of that sum. We evaluate low Fourier frequencies of a word bound, keeping phases until after summation over the words. The one-sided majorant at the first scale, proved in Appendix A, avoids a separate interval enlargement at every right endpoint. Finally, an exact test for a smallest exceptional start reduces the low residue computation to short intervals determined by exponent pairs.

## 2. A potential on the high graph

In Theorem 1 set $Y=D$ and stop on first exit below $Y$, merging all exits into a vertex $\partial$. In Theorem 2 take $Y=2^{71}$ and use the graph of all starts that never reach 1. This graph is closed under positive predecessors and successors, all at least $Y$, and there is no exit. Write $T_*$ for the graph successor. Put $L_0=2480$.

For a word $u$ of zeroes and ones write $f_u$ for the composition of the real shortcut branches in chronological order, without testing integrality, $s(u)$ for the number of ones and $G_u=3^{s(u)}2^{-|u|}$ for its slope. For an actual path $v\to y$ with word $u$, telescoping gives
$$
 W(v,y)=\log\frac{y}{G_uv},\qquad
 \log\frac{v}{v-c}+W(v,y)=\log\frac{y}{y-f_u(c)}\quad(c<v).
 \tag{1}
$$
Here $f_u(c)=y-G_u(v-c)$, so the second identity follows by cancellation. We specify the path even on a cycle. Set
$$
 c_v=\begin{cases}4&v\equiv 2\pmod3,\\ 2&\text{otherwise},\end{cases}
 \qquad B_j(y)=\max_{u:v\to y,\ s(u)\le j} f_u(c_v).
$$
The maximum uses all positive integer paths and includes the empty word. Pure halvings cannot improve the empty score. Grouping by the last odd step and all subsequent halvings gives $B_0(y)=c_y$ and
$$
 B_j(y)=\max\left(\{c_y\}\cup
 \left\{\frac{3B_{j-1}((2^ay-1)/3)+1}{2^a}:
                 a\ge1,\ 2^ay\equiv1\pmod3\right\}\right).
 \tag{2}
$$
The inverse input is a positive odd integer. Since the scores are bounded by $5(3/2)^j-1$, only finitely many $a$ can improve the maximum. Indeed $z\mapsto(3z+1)/2$ sends $5(3/2)^{j-1}-1$ to $5(3/2)^j-1$ and every halving decreases a positive value. Induction gives attainment and dependence only on $y\bmod3^{j+1}$, since division by three in (2) consumes just one ternary digit.

Put
$$
 P(x)=\log\frac{x}{x-B_{17}(x)},\quad
 N(x)=\lfloor\log_2 x\rfloor+200,\quad \tau=10000/Y.
$$
For $x\ge Y$ we have $0<P(x)<5000/Y$ by $B_{17}<4926$ and $-\log(1-u)\le u/(1-u)$. On high vertices exiting within $L_0$ steps replace $P$ by $P'(x)=\tau-W(x,\partial)$, and set $P'(\partial)=\tau$. Elsewhere let $P'=P$. At modified vertices $P'\ge(10000-L_0/3)/Y>P$. Let $W_i(x)$ denote the weight of the next $i$ edges and set
$$
 \Psi(x)=\max_{0\le i\le N(x)}(P'(T_*^ix)-W_i(x)),\quad
 a(x)=[w(x)+\Psi(x)-\Psi(T_*x)]_+ .
 \tag{3}
$$
Stop the maximum at the exit if reached. Write $\Psi(\partial)=\tau$ and $[u]_+=\max(0,u)$. We have $0\le\Psi\le\tau$. On an edge to another high vertex $N(Tx)\ge N(x)-1$, so each positive-length candidate at $x$, reduced by its first step, fits the next maximum. On an exit edge only the one-step candidate can have positive length. Neither case contributes positive error. Thus
$$
 a(x)=[w(x)+P'(x)-\Psi(T_*x)]_+ .
 \tag{4}
$$
For a modified source, $w(x)+P'(x)=P'(T_*x)$. For an unmodified source and modified target we have $w(x)+P(x)<5001/Y<P'(T_*x)$. Thus both kinds of edges have zero error. The same holds for an even edge by $B_{17}(Tx)\ge B_{17}(x)/2$.

Fix an edge of positive error and let $y=Tx$. It is an odd edge and $y$ cannot exit within $L_0$ steps. Every positive ancestor of $y$ must be at least $Y$. In the first setting a smaller ancestor would reach 1 within $L_0$ shortcut steps and could never visit $y>2$ thereafter. In the second setting use closure.

Also $y$ cannot exit within $N(y)$ steps. With $b=\lfloor\log_2 y\rfloor$, $h=\lfloor\log_2 Y\rfloor$, the first $b-h$ reciprocals sum to less than $2^{-h}$ by $T^iy\ge2^{b-i}$, truncating at the exit if necessary. For an exit by $N(y)$ this gives $W(y,\partial)\le (2^{-h}+(h+200)/Y)/3<100/Y$. Then $\Psi(y)\ge\tau-W(y,\partial)>P(x)+w(x)$, contradicting (4).

## 3. Allocating the positive error

Give the edge $x\to y$ the interval of levels $\Psi(y)<r\le w(x)+P(x)$. For each $r$, consider actual integer paths $u:v\to y$ with last edge $x\to y$, at most 18 odd inputs and
$$
 \log\frac v{v-c_v}+W(v,y)\ge r.
$$
The maximizing path for $B_{17}(x)$ followed by one step qualifies by (1). All qualifying paths have exactly 18 odd inputs since otherwise $r\le P(y)\le \Psi(y)$. Choose one minimizing $(s(u),|u|,v-c_v)$ lexicographically, breaking ties deterministically. At each fixed length there are finitely many paths. They may start at any positive integer, but all their vertices are high by the ancestor property just proved. The choice is measurable since the candidate set is countable and eligibility is an interval condition.

Define $b\ge0$ by $r-W(v,y)=\log(v/(v-c_v+b/3))$. At every prefix $u_i$ ending at $v_i$ the real value $z_i=f_{u_i}(c_v-b/3)$ satisfies
$$
 r-W(v_i,y)=\log\frac{v_i}{v_i-z_i}.
 \tag{5}
$$
For $1\le i<|u|$, every path $u':v'\to v_i$ of strictly lower rank than the prefix has $f_{u'}(c_{v'})<z_i$. Otherwise replace the prefix by $u'$ and use (1) and (5). Appending the common suffix preserves eligibility and the strict rank improvement, a contradiction. The empty word gives $z_i>c_{v_i}$. At the endpoint $z_{|u|}>B_{17}(y)$ since $r>\Psi(y)$. For $0\le j\le N(y)$ we have $r+W_j(y)>P(T^jy)$ by (3). Thus the continued real values exceed $B_{17}(T^jy)$ by (1), since all the relevant states are high and $P'\ge P$. The comparisons cover $N(v)$ steps since $N(v)\le |u|+N(y)$.

An even first step would give $z_1\le2$. An odd first step gives $v_1\equiv2\bmod3$, so $z_1>4$ forces $c_v=4$. Hence
$$
 v\equiv5\bmod6,\qquad v_1\equiv8\bmod9,\qquad
 z_1=(13-b)/2,\qquad 0\le b<5.
$$
The length of $u$ is at most 33. Indeed each odd step multiplies the shifted value by at most $7/4$ since its input exceeds 2, and each even step halves it. The starting value is at most 4 and the ending value exceeds 2, giving $2^{|u|}<2(7/2)^{18}<2^{34}$.

**No multiple charging.** From a given $v$ the eighteenth odd input and its immediate successor are fixed. Its assigned levels therefore concern just one edge and path length. The change of variables satisfies $|dr|=db/(3(v-c_v)+b)$. Let $g(v)$ be the Lebesgue measure of the assigned set of $b$ values, or zero if unassigned. This is a subset of $[0,5)$ associated with one edge, even if the orbit eventually repeats. Since $v\ge Y$, we have $1/(v-4)\le Y/(v(Y-4))$. Countable additivity gives
$$
 \sum_x a(x)\le\frac{Y}{3(Y-4)}\sum_v\frac{g(v)}v .
 \tag{6}
$$
Each $v$ has the odd predecessor $(2v-1)/3\ge Y$. In the class $8\bmod9$ this predecessor is itself $2\bmod3$ and has a second odd predecessor at least $Y$. Thus $v$ is at least $3Y/2$ in classes 2 and 5 modulo 9 and at least $9Y/4$ in class 8.

## 4. From eligible levels to a finite word test

For $84\le t\le N(v)$ we bound $g(v)$ using only $v\equiv2\bmod3$ and the first $t$ parities of $v$. We need to keep every eligible level. Retaining additional words or levels raises the bound.

### The first seventeen bits

Write $B(s,y,l)$ for (2) with at most $s$ odd inputs and total length at most $l$. Restrict $a\le l$ in (2) and give the preceding path budget $l-a$. All values for $l\le32$ are multiples of $2^{-32}$. The remainder of the endpoint modulo $3^{s+1}$ follows from the starting residue modulo three and the prefix bits. In fact $2^i y=3^s v+C$ after $i$ steps, with $C$ determined by the bits alone.

A zero first bit has price zero. For an initial one, split the possible $z_1$ in $(4,13/2]$ into 20 intervals of length $1/8$ and propagate each **right** endpoint. Each represents length $1/4$ in $b$. At each prefix of length $2\le i\le17$, with weight $s$ and endpoint $y$, the propagated value must be strictly greater than
$$
 B(s-1,y,32),\qquad B(s,y,i-1).
 \tag{7}
$$
Both are lower-rank comparisons in Section 3, since the charged edge occurs no earlier than step 18. Discard the word if $B(s,y,i)>f_{u_i}(4)$. An improving path not covered by (7) has the same length and weight. Write $v'$ for its starting integer. Since the slopes are equal and the endpoint is the same, $y-G_{u_i}(v'-c_{v'})>y-G_{u_i}(v-4)$ forces $v'-c_{v'}<v-4$, giving lower rank. These exclusions are valid for the entire interval since the true shifted value is at most the propagated right endpoint.

### Middle steps and final test

For a state of residue $r=2$ or $1$ modulo three, normalize a shifted real value $z$ to $u=z$ or $2z$, respectively. Survival requires $u>4$. The updates of $(u,r)$ are
$$
\begin{array}{c|cc}
 & 0 & 1\\ \hline
 r=2 &(u,1)&((3u+1)/2,2)\\
 r=1 &(u/4,2)&((3u+2)/4,2).
\end{array}
$$
Round heights upward. A value exceeding the chosen upper cutoff may be treated as infinite permanently. In the final 14 bits $w$ let $s=s(w)$, and let $y$ denote the final integer state. Its residue modulo $3^{s+1}$ is known from the entering residue and $w$. For an entering unnormalized upper bound $z$, require
$$
 f_w(z)>B(s,y,32).
 \tag{8}
$$
This is necessary since $t>33$ and the actual propagated value at the end must exceed $B_{17}(y)$. In this last portion we can ignore earlier failures. For an infinite upper bound keep all suffixes.

A graph for a given length has 20 starting labels (possibly repeated) after the first bit, two labeled successors at every later step, and terminal labels of value zero or one. Let $g_t(w)$ be $1/4$ times the number of accepting initial intervals for a word $w$ beginning in one and zero otherwise. For every active word length we require
$$
 g(v)\le g_t(w(v)).
 \tag{9}
$$
The graph may depend on a scale as well as $t$. Equation (9) is pointwise. We never replace subsequent digits along an integer orbit by fresh independent choices.

### Checking graphs independently of the choice of merges

For nonzero frequencies the generator coarsens the middle graph by merging some nearby heights upwards. The proof does not require the merge heuristic to be optimal or its priority scores to be accurate. Here is a direct certificate of (9).

1. Recompute every passing prefix for each of the 20 mesh points by (7) and the equal-length test, starting at residue 8 modulo 9 after the first bit. Follow its 16 further bits in the graph. The root list can be ordered by mesh point since only the sum of their acceptances matters. The integer weights in the file are multiplicities times 64.
2. Store for each reached node and residue the largest of the upper bounds reaching that pair. Round up to multiples of $1/512$ after bit 17 and after each middle step, with overflow above $2^{34}$. Drop a branch only when its upper bound is at most four. Check that no required continuation is lost. Induction works because both real updates are increasing at a fixed residue.
3. At the entrance to the last 14 steps compute the subset of suffixes passing (8) for each such maximum. Reconstruct the graph's acceptance sets backwards by concatenating the sets for its two children in binary order. Check containment for both entering residues. Check also that a nonzero child's odd count is the current one plus its edge bit, up to the terminal layer where only acceptance matters.

The independent verifier is `graphcheck.py`. It also sums accepted words from the leaves and checks the phase data below. The integer tests use no tolerance.

## 5. Pricing words on arithmetic progressions

Let $Q$ be a nonnegative integrable function on the real line. Use $\widehat Q(\xi)=\int Q(x)e(-x\xi)\,dx$ with $e(s)=\exp(2\pi i s)$. We require continuity, $Q(x)=O((1+|x|)^{-2})$ and Fourier support in $[-1/B,1/B]$. Let $d=3^a$, $a=1$ or $2$, and $b\equiv2\bmod3$.

Each word $w=(e_0,\ldots,e_{t-1})$ determines one input residue modulo $M_t=2^t$, namely
$$
 R_w=-\sum_{i<t} e_i2^i3^{-s_i-1}\pmod {M_t},
 \qquad s_i=\sum_{j<i}e_j .
$$
Iterate the inverse branches $y\mapsto 2y$ and $y\mapsto(2y-1)/3$ modulo powers of two to see this bijection. Use the same coding on all integers. By the Chinese remainder theorem and periodization,
$$
\begin{aligned}
 \sum_{v\equiv b\bmod d}Q(v)g_t(w(v))
 &=\frac1d\sum_{|j|\le L}
 \widehat Q\left(\frac{j}{d M_t}\right)
 e\left(\frac{jb M_t^{-1}}d\right)\mathcal F(j),\\
 \mathcal F(j)&=2^{-t}\sum_w g_t(w)
 e\left(\frac{jd^{-1}R_w}{M_t}\right),\qquad
 L=\left\lfloor\frac{d M_t}{B}\right\rfloor .
\end{aligned}
\tag{10}
$$
Here $M_t^{-1}$ is taken modulo $d$, and $d^{-1}$ modulo $M_t$. The periodization of $Q$ at period $d M_t$ converges uniformly on one period. Its Fourier series is finite, and evaluating at each combined residue gives (10). Since $|\widehat Q|\le\int Q$, the right side is bounded by $(\int Q)J/d$ when
$$
 J\ge P+2\sum_{j=1}^L|\mathcal F(j)|,\qquad P=\mathcal F(0).
 \tag{11}
$$
We retain cancellation over all accepted paths inside each Fourier coefficient.

### Signed recurrence

Remove the unit phase of the initial one and denote the remaining transform by $Z_t(j)$. At a node after $i$ bits with $s$ ones, let $V_0,V_1$ be the two child values. From terminal values of zero and one compute backwards
$$
 V=\tfrac12\left(V_0+
       e\left(\frac{-j3^{-(s+1+a)}}{2^{t-i}}\right)V_1\right).
 \tag{12}
$$
The inverse in this formula is modulo $2^{t-i}$. The exponent includes the additional $a$ factors of three from $d$. Multiply the sum over the 20 root labels by $1/8$ to obtain $Z_t(j)$, since each interval contributes $1/4$ and the first bit contributes $1/2$. Equivalently sum with the stored weights and divide by 512. Thus $|Z_t(j)|=|\mathcal F(j)|$ and $Z_t(0)=P$. If $N$ is the number of accepted interval and suffix pairs, $P=N/2^{t+2}$. The recorded numerator is $64N$ with denominator $2^{t+8}$.

Appendix B bounds the arithmetic error. For $1\le j\le L$ the computed integers $n_j$ satisfy
$$
 |\mathcal F(j)|\le 2^{-60}n_j+\delta_t P,
 \qquad\delta_t=(8t+12)10^{-14}.
$$
Hence we use the rational price
$$
 J=P(1+2L\delta_t)+2^{-59}\sum_{j=1}^L n_j .
 \tag{13}
$$
The ceiling is taken after adding the absolute values of the two computed components. The error allowance is relative to the positive mass $P$, including when the true Fourier coefficient is close to zero.

### Lengths, scales and the infinite tail

Set $A=(2/5)D_0$ and $A_m=2^{m-65}A$. For the bandwidth $1/A_m$ denote by $J_m$ an upper price in (11). At scale 65 use the graph of length 84 with $d=9$. At each scale $68\le m\le239$ use $d=3$. The 53 remaining graphs in the schedule have starting scales $m_0\ge68$ and lengths $t\le m_0+23$. At scale $m$ minimize (13) over these rows with $m_0\le m$. In each such row the frequency limit is the initial limit divided by $2^{m-m_0}$ and rounded down. Reuse the corresponding prefix sum, including an empty sum at zero cutoff. This costs 41,456,269 positive frequencies across the 54 graphs.

For $m\ge240$ take $t=m-3$ and $d=3$. Since $A>2^{64}$, the frequency limit is zero. For $237\le t\le720$ the program `tail.py` counts the mass from Section 4 directly, without signed arithmetic or heuristic merges. It uses the same prefix and suffix tests on 17 and 14 bits. For the middle it rounds each normalized height to the first upper grid point
$$
 (1+i/512)2^j,\qquad 2\le j<40,\quad 1\le i\le512
$$
after killing values at most four and sends overflow to infinity. Starting with integer multiplicities for all accepted prefix and mesh pairs, add each multiplicity to each live successor for $t-31$ steps. Multiply by the number of accepted suffixes and sum. Divide by $2^{t+2}$ as above.

For larger $t$ use the actual real survival test $z_i>c_{v_i}$ with no rounding and with the same initial bit. Take $g_t$ to be the length of the allowed $b$'s in $[0,5)$. Use $\phi(z)=\sqrt{z-3/2}$ at live values and zero at dead ones. At $z\ge3$, with $u=z-3/2$, its mean over the two next bits is at most
$$
 \frac{\sqrt{u-3/2}+\sqrt{3u+5/2}}{2\sqrt2}
 \le\frac{1+\sqrt3}{2\sqrt2}\sqrt u<0.966\sqrt u.
$$
The tangent bounds for the two square roots at $u$ and $3u$ give the middle inequality, since $5/(2\sqrt3)<3/2$. At $2<z<3$ only an odd continuation can survive, requiring $z>7/3$. In that range $u>5/6$, so the squared ratio of the mean to $\phi(z)$ is at most $(3u+5/2)/(8u)\le3/4$. The minimum live value of $\phi$ is bounded below by $1/\sqrt2$ and the initial value after bit one is at most $\sqrt5$. Thus the zero-frequency mass is at most $(5/2)\sqrt{10}(0.966)^{t-1}<8(0.966)^{t-1}$. The factor $1/2$ is the fraction of words starting in one. This calculation averages over words only in (10). Summing the geometric tail from $t=721$ gives
$$
 (\log2)\sum_{m\ge240}J_m<0.000144554857204 .
 \tag{14}
$$

## 6. A bound on the sum of positive errors

We now combine the pointwise inequality (9) with the average in (10). The order of these two operations matters. The word test at a particular vertex is justified only within its available horizon.

For $x>0$ let $b(x)$ be the last integer $m$ such that $A_m<2^{150}x$. Appendix A provides nonnegative continuous functions $Q_{65,h}$ and $Q_m$ with Fourier support in $[-1/A_m,1/A_m]$ at scale $m$. Their integrals are $I(h/A)$ at the initial scale and $\log 2$ at each later scale. With $\eta>0.992790376596833743$ as in Appendix A, they satisfy
$$
\frac{\eta}{x}\le Q_{65,h}(x)+\sum_{m=68}^{b(x)}Q_m(x)
\qquad (x\ge h)
\tag{15}
$$
for the thresholds $h=3D/2$ and $9D/4$ in Theorem 1. Each term on this right side has a word test of length at most $N(x)$. In fact $b(x)\le\lfloor\log_2 x\rfloor+151$ and the tests have length at most $m+23$.

At the initial scale, split the charged vertices $v$ into classes $2,5,8$ modulo $9$. Use the first threshold for the first two classes and the second for the last, as justified after (6). Multiply (15) by $g(v)$ and sum. At each active scale replace $g(v)$ by the bound (9) for the test chosen at that scale. We may now extend the sum to the entire arithmetic progression, including negative integers, by nonnegativity. Thus (10)–(13) give a contribution at most $I(h/A)J_{65}/9$ from each initial class. At every later scale the weight is independent of $h$, so we combine the three classes to obtain a single class modulo $3$ and an upper bound $(\log 2)J_m/3$. All sums of majorants are nonnegative. Equation (14) guarantees that the resulting bound is finite.

With $Y=D$, substituting into (6) gives
$$
\begin{aligned}
 \sum_x a(x)&\le S_D,\\
 S_D&=\frac{D}{9(D-4)\eta}
 \left(
 \frac{2I(3D/(2A))+I(9D/(4A))}{3}J_{65}
 +(\log 2)\sum_{m\ge68}J_m
 \right).
\end{aligned}
\tag{16}
$$
In numerical evaluations we replace the integrals and the sums of prices by upper bounds, and the covering factor by its lower bound. The leading factor includes the Jacobian in (6). In particular the first term inside the parentheses is an average over three classes.

For Theorem 2 take $Y=2^{71}$. Every charged vertex is at least $3Y/2$. Dilate the first weight by $32$, using $h_*=3Y/64$ before dilation. This gives a first term at scale $70$, followed by scales $m\ge73$, as shown in Appendix A. Use only the class $2$ modulo $3$ throughout. This time (6) gives
$$
 \sum_x a(x)\le S_{\rm nt}=
 \frac{Y}{9(Y-4)\eta}\left(I(h_*/A)J_{70}
       +(\log 2)\sum_{m\ge73}J_m\right)<0.007210937005 .
 \tag{17}
$$
The test for $J_{70}$ is the one starting at scale $68$, evaluated with one quarter of its original frequency cutoff rounded down.

## 7. An exact comparison on the finite range

A high trajectory may reenter the high range after a low visit. We need a bound on the **entire** product after the first low visit. We get it without iterating all the starts covered by a delay record. A smallest exception would have to belong to one of a short list of intervals.

**Lemma 3 (low-range maxima).** Assume any one of the five inputs in Theorem 1. Write $R(x)$ for the product of $1+1/(3v)$ over odd inputs before the first arrival at $1$. Then

$$
\max_{\substack{1\le x<D\\3\nmid x}} R(x)
\le r=\frac{2^{530}}{44\,814\,833\,922\,374\,868\,253\cdot3^{293}},
\qquad
\max_{1\le x<D}R(x)=M=\frac{2^{61}}{993\cdot3^{32}} .
$$

Equality in the first bound holds for the four cutoffs $D\ge D_0$, uniquely at $44\,814\,833\,922\,374\,868\,253$. For the smallest cutoff the inequality is strict. The second is attained exactly at the starts with odd part $993$.

**Proof.** If the trajectory has $a$ halvings and $q$ odd operations, multiplication of the step ratios gives
$$
R(x)=\frac{2^a}{3^qx},\qquad 6^q\le2^{a+q}\le 2^{2480}<6^{960}.
$$
Thus $q\le959$. Direct ordinary iteration verifies $(a,q)=(530,293)$ for $44\,814\,833\,922\,374\,868\,253$, which lies strictly between $2^{64}$ and $D_0$ and is prime to three. It gives $(61,32)$ for $993$. Direct iteration of $1\le x<H=4096$ verifies both upper bounds there and the claimed equality condition for $M$.

Suppose that $x$ is the least positive integer below $D$ prime to three with $R(x)>r$. It is odd since $R(2v)=R(v)$, and $x\ge H$. Follow the trajectory to its first term $y<x$. Then $3\nmid y$, so $R(y)\le r$. Every odd input before reaching $y$ is at least $x$. With $q$ the total odd count to $1$, it follows that

$$
1<\frac{R(x)}r\le \exp\left(\frac{q}{3x}\right)\le
\frac1{1-q/(3x)}.
$$

Now set $A_{a,q}=2^a/(3^q r)$. Since $q<x$, the preceding bound yields
$$
0<A_{a,q}-x\le \frac{q}{3-q/x}<\frac q2 .
$$
For each pair $(a,q)$ this restricts the search to fewer than $q/2+1$ integers, independently of the size of the cutoff.

The accompanying verifier uses the largest cutoff $D_{\max}=51\,700\,000\,000\,000\,000\,000$ for a common superset of candidates. It takes $1\le q\le959$, $0\le a\le2480-q$ and writes $A_{a,q}=u/v$ with $u,v$ positive integers. The exact inclusive limits are
$$
\max\left(H,1+\left\lfloor\frac{2u-qv}{2v}\right\rfloor\right)
\le x\le
\min\left(D_{\max}-1,\left\lfloor\frac{u-1}v\right\rfloor\right).
$$
For fixed $q$, $A_{a,q}$ doubles with $a$, so exponents with $A_{a,q}\le H$ and all exponents from $A_{a,q}-q/2\ge D_{\max}-1$ onwards may be skipped. There are 50,461 nonempty integer intervals before the parity and divisibility tests. All 3,971,954 tests of odd starts prime to three gave $R(x)\le r$ by exact integer comparison. Testing the additional candidates directly imposes no hypothesis beyond any smaller cutoff. This rules out the least counterexample.

For efficiency the verifier uses $12$ shortcut steps at a time whenever the current value is at least $H$. If $z=Hv+b$, $0\le b<H$, then $T^{12}z=3^{q_{12}(b)}v+T^{12}b$, where $q_{12}(b)$ counts odd inputs in the first twelve steps from $b$. This follows by the parity coding modulo $H$. No earlier step of the batch can reach $1$ since $T^j z\ge z/2^j>1$ for $j<12$. For smaller inputs the verifier uses the direct table. All operations are on unbounded integers.

For an odd start prime to three, equality $R(x)=r$ forces $a=530$ and $q=293$ by the valuations at two and three. The identity for $R(x)$ then fixes $x$. The double of that start exceeds every cutoff, so there is no even maximizer among the starts prime to three.

Finally strip leading halvings and let $x\ge H$ be an odd multiple of three. If $x<D/2$, its first shortcut image is below $D$ and prime to three. Hence $R(x)\le r(1+1/(3H))<M$. Otherwise stop on first reaching a value below $x$, which is again prime to three. The earlier estimate gives $R(x)\le r/(1-2\cdot959/(3D))<M$. The checks below $H$ finish the proof. $\square$

## 8. Completing the two bounds

**Proof of Theorem 1.** At the start strip all leading halvings, which cost nothing. A trajectory with no odd input in the segment has residue one. If its first odd input lies below $D$, Lemma 3 bounds the entire product up to $1$ by $M$. Otherwise follow the high part until its first exit, or until the chosen end if sooner. For a finite high part with distinct inputs, (3) and (16) give
$$
 \sum_{\rm high}w(x)
 \le \sum_{\rm high} a(x)+\Psi(\text{end})-\Psi(\text{start})
 \le S_D+10000/D=:W_D .
 \tag{18}
$$
Each edge enters just once and the potential at the exit is included. The first odd operation produces a unit modulo three. All subsequent operations preserve this property. Thus at a first low entrance the remaining product is bounded by $r$, even if the trajectory later crosses $D$ again. The same upper bound applies to a truncated suffix because all omitted factors are at least one. This proves the upper bound $\max(M,r\exp W_D)$ for the stated simple segments.

For an entire orbit, stop at $1$ or at the first repeated vertex, whichever occurs first. By then every odd value greater than $1$ on the orbit has appeared. If neither occurs, take the monotone limit of the finite products. The common upper bound above also bounds the limit.

Here are the numerical comparisons in (16)–(18), rounded upwards. The first two shared bounds are
$$
 J_{65}<0.004973709241711,\qquad
 (\log 2)\sum_{m\ge68} J_m<0.077101906865911 .
$$

| $D$ | Upper bound on $W_D$ | Upper bound on the residue |
|---:|---:|---:|
| $2^{64}$ | 0.009632477327285 | 1.265119673796 |
| $465\cdot10^{17}$ | 0.009036097015216 | 1.264365406268 |
| $D_1$ | 0.009034364431097 | 1.264363215650 |
| $485\cdot10^{17}$ | 0.009012984020621 | 1.264336183335 |
| $517\cdot10^{17}$ | 0.008978753730858 | 1.264292905482 |

In each row the rational upper estimate for $r\exp W_D$ exceeds $M$. For the exponential we use $\sum_{j=0}^9 z^j/j!+z^{10}/(10!(1-z))$ at $0<z=W_D<1$. We use $\log 2<0.69314718056$ from the series for $2\operatorname{arctanh}(1/3)$, bounding the terms from degree $31$ by a geometric series. The computations use the unrounded rational bounds from (13)–(17) and Appendix A. This proves the strict inequalities of Theorem 1. $\square$

**Proof of Theorem 2.** In the closed nonterminating graph, the potential differences sum to zero on each cycle. A simple infinite path $x_0,x_1,\ldots$ leaves every finite set, so $\Psi(x_i)\to0$. Indeed $P'=P$ on this graph and $0\le\Psi(x_i)\le\sup_{j\ge i}P(x_j)$, which tends to zero by the uniform bound on $B_{17}$. Telescoping as in (18) and passing to the limit bounds the total weight of the path by the sum of $a$ over it. The identity (1) on a cycle identifies its weight with $p_C\log2-q_C\log3$. The cycles and paths use disjoint vertices. Sum over finite subfamilies and take the supremum to obtain (17) for the full sum. $\square$

### Scope and verification

The argument uses ordinary delays in Theorem 1 and convergence alone in Theorem 2. The largest delay cutoff is smaller than $2^{71}$, while a convergence check alone supplies no specific delay ceiling. In particular the bound in Theorem 1 still exceeds $2^{1/3}$ and the value $M$ at $993$. Including the odd departure from $1$ would invalidate that theorem. A repeated lap of a positive cycle would also repeat charges excluded by the counting rule.

The supplement separates three checks. The low comparison uses only integer trajectories. The bandlimited integrals and the last inequalities use rational arithmetic. The main computational cost lies in the signed transforms of 54 graphs, with the binary64 error allowance proved in Appendix B. The retained graph and frequency summaries allow the last arithmetic to be checked quickly. Full verification regenerates the graphs and positive frequencies from the schedule and checks graph inclusion independently. The README gives commands, resource requirements and the extent of the retained evidence. No external trajectory table is used in these calculations. A separate optional comparison of public records checks their listed delays, without attempting to reproduce the distributed searches.

## Appendix A. A one-sided bandlimited majorant

The first term in (15) must dominate a reciprocal times a smooth tail on a half-line. Its integral enters the leading term in (16). We use Hermite interpolation in the Beurling–Selberg problem, as in Vaaler's treatment of extremal functions [13]. A related construction for shifted truncated exponentials appears in Theorem 2 of Carneiro and Littmann [14]. Here a tail integral multiplies the reciprocal weight. The sign estimates below exploit the narrow Fourier support of the derivative of that tail.

### A.1. The sampling lemma

Use the Fourier kernel $e^{-2\pi i x\xi}$. Let $k$ be continuous and nonnegative, with integral one, Fourier support in $[-1/8,1/8]$, $k\le 1/8$ and $k(x)=O((1+|x|)^{-4})$. Write
$$
F(x)=\int_x^\infty k(u)\,du,\qquad f=F(0)\ge 1/3.
$$
For every $a>0$ there is a real entire function $q$ with Fourier support in $[-1,1]$ and $q(x)=O((1+|x|)^{-2})$ on the real axis such that
$$
q(x)\ge
\begin{cases}
F(x)/(x+a)&x\ge0,\\
0&x<0,
\end{cases}
\qquad
\int_{\mathbb R}q(x)\,dx=\sum_{n\ge0}\frac{F(n)}{a+n}.
$$
The mass is minimal among continuous majorants with this Fourier support and decay.

**Proof.** Write $F_\pm(u)=F(\pm u)$. For $t>0$ set
$$
U_\pm(t)=\sum_{n\ge0}e^{-nt}
 \big((1-nt)F_\pm(n)+nF_\pm'(n)\big).
$$
We first show $U_+(t)>0$ and $U_-(t)\le f$. Put
$$
P(z)=\left(\frac{z}{1-e^{-z}}\right)'
=\sum_{n\ge0}(1-nz)e^{-nz}\quad(\Re z>0).
$$
In the strip $|\Im z|\le\pi/4$,
$$
|P'(z)|\le \frac16(8/7)^3 .
$$
Indeed, logarithmic differentiation of the sine product applied to $\sinh(z/2)/(z/2)$ gives
$$
\frac{z}{1-e^{-z}}
=1+\frac z2+\sum_{j\ge1}
\left(\frac{z}{z-2\pi i j}+\frac{z}{z+2\pi i j}\right).
$$
The paired series converges locally uniformly there. The second derivative of each individual fraction is bounded in modulus by $2(2\pi j)/((7/8)2\pi j)^3$. Summing gives the claim. For real $t>0$, $P(t)$ increases from $1/2$ to $1$, since $P'(t)$ has the sign of $t(e^t+1)-2(e^t-1)>0$ by the exponential series. Also $P(3/2)<3/4$ by $4<e^{3/2}<9/2$.

Fourier inversion gives
$$
F_\pm(u)=f-\int_{-1/8}^{1/8}\widehat k(\xi)
\frac{e^{\pm2\pi i\xi u}-1}{2\pi i\xi}\,d\xi .
$$
The quotient has modulus at most $|u|$ for real $u$, justifying summation under the integral at each $t>0$. Substitution of this formula and its derivative gives
$$
\begin{aligned}
|U_\pm(t)-fP(t)|
&\le\int_{-1/8}^{1/8}|\widehat k(\xi)|
\frac{|P(t\mp2\pi i\xi)-P(t)|}{2\pi|\xi|}\,d\xi\\
&\le \frac1{24}(8/7)^3<\frac1{16},
\end{aligned}
$$
since $|\widehat k|\le1$. Hence $U_+(t)\ge f/2-1/16>0$ throughout, and $U_-(t)\le 3f/4+1/16\le f$ for $t\le3/2$. For $t\ge3/2$ and $n\ge1$, $(nt-1)F_-(n)\ge n/6\ge nF_-'(n)$, proving the remaining upper bound.

For $x>0$ define
$$
J_\pm(x)=\frac f x+\sum_{n\ge1}
 \left(\frac{xF_\pm(n)}{(x+n)^2}-\frac{xF_\pm'(n)}{x+n}\right).
$$
We have
$$
J_\pm(x)=F_\pm(+\infty)-\sum_{n\ge1}F_\pm'(n)
+\int_0^\infty e^{-xt}U_\pm(t)\,dt .
$$
In fact $D_\pm(t)=\sum_{n\ge0}(tF_\pm(n)-F_\pm'(n))e^{-nt}$ has derivative $U_\pm(t)$ and limit $F_\pm(+\infty)-\sum_{n\ge0}F_\pm'(n)$ at $0+$. The limit follows from $t\sum_{n\ge0}F_\pm(n)e^{-nt}\to F_\pm(+\infty)$ by separating any finite prefix. Integrate by parts, using $D_\pm(t)=O(1+t)$ at infinity and absolute convergence of the integrated series for $e^{-xt}D_\pm(t)$. In particular $F_-(+\infty)=1$ contributes to the constant term.

Thus $J_+$ decreases strictly and
$$
J_+(x)>\sum_{n\ge1}k(n),\qquad
J_-(x)-f/x\le1-\sum_{n\ge1}k(-n)=k(0)+\sum_{n\ge1}k(n).
$$
Here the periodization of $k$ converges uniformly on a period and is constant one by its Fourier coefficients.

Put $\beta=J_+(a)$ and define
$$
G(z)=\left(\frac{\sin\pi z}{\pi}\right)^2
\left[\frac f{z^2}+\frac{\beta}z+
\sum_{n\ge1}\left(\frac{F(n)}{(z-n)^2}+\frac{F'(n)}{z-n}\right)\right].
$$
The series converges locally uniformly away from its poles and the sine factor removes them. For $x>0$,
$$
G(-x)=\left(\frac{\sin\pi x}{\pi}\right)^2
\frac{J_+(x)-\beta}{x}.
$$
Hence $G(-a)=0$ and $q(z)=G(z)/(z+a)$ extends to an entire function. Monotonicity of $J_+$ gives $q(-x)\ge0$, including at $x=a$ by continuity.

To compare on the positive half-line, extend $F$ by $F'=-k$ using Fourier inversion for $k$. Although $F$ tends to one at $-\infty$, the full Hermite formula holds,
$$
F(z)=\left(\frac{\sin\pi z}{\pi}\right)^2\sum_{n\in\mathbb Z}
\left(\frac{F(n)}{(z-n)^2}+\frac{F'(n)}{z-n}\right).
$$
Indeed, integrate $F(w)/((w-z)\sin^2\pi w)$ on squares with real and imaginary parts bounded by $N+1/2$ for integers $N\to\infty$, initially with $z$ off the integers. Vertical integration of $F'$ gives $|F(u+iv)|\le1+(|v|/4)e^{\pi |v|/4}$. Thus the horizontal integrals decay exponentially and the vertical ones are $O(1/N)$. The residues give the formula. Subtraction now yields, for $x>0$,
$$
G(x)-F(x)=\left(\frac{\sin\pi x}{\pi}\right)^2
\frac{\beta+k(0)-(J_-(x)-f/x)}{x}\ge0 .
$$
Since $G(0)=f$, this proves the required inequalities.

Finally $|q(z)|\ll e^{2\pi|\Im z|}/(1+|z|)^2$. Outside the disks of radius $1/4$ about nonnegative integers, the bracket in $G$ is $O(1/|z|)$ at infinity by splitting at $n=|z|/2$ and using $F(n)=O(n^{-3})$, $F'(n)=O(n^{-4})$. Apply the maximum modulus principle inside the disks. Shifting the Fourier integral vertically gives $\widehat q(\xi)=0$ for $|\xi|>1$ and continuity gives zero at the endpoints. Periodization therefore gives $\int q=\sum_{n\in\mathbb Z}q(n)$. The nonnegative samples are $F(n)/(n+a)$ and all negative samples vanish, even if $-a$ is an integer since then $G$ has at least a double zero there. Every continuous competitor with the prescribed decay and support has the same periodization identity and at least these sample values. This proves the lemma.

### A.2. Kernel and scales

For $-8\le j\le15$ let $c_j$, read in increasing index order from left to right along each row, be
$$
\begin{array}{rrrrrr}
16& -17&19&-24&35&-58\\
115&-309&2331&10000&1650&-915\\
671&-545&468&-414&375&-345\\
322&-302&286&-272&261&-250
\end{array}
$$
Write $\operatorname{sinc}(v)=\sin(\pi v)/(\pi v)$ with value one at zero. Set
$$
N=\sum_j c_j^2=110986688,\qquad
K(v)=\frac1N\left(\sum_j c_j\operatorname{sinc}(v-j)\right)^2,
\qquad H(u)=\int_0^u K(v)\,dv.
$$
The normalized sum before squaring has Fourier support in $[-1/2,1/2]$ and $L^2$ norm one by orthogonality. Cauchy–Schwarz bounds its $r$th derivative by $\pi^r$. Consequently $K$ has integral one, Fourier support in $[-1,1]$, $0\le K\le1$, and $|K^{(4)}|\le(2\pi)^4<1600$. The cancellation $\sum_j(-1)^j c_j=0$ gives fourth-power decay.

Keep $D_0=465\cdot10^{17}$, $A=(2/5)D_0$, $A_m=A\,2^{m-65}$ fixed as $D$ varies. For $h=3D/2$ or $9D/4$, use $a=h/A$ and set
$$
k(z)=\tfrac18 K((a+z)/8),\qquad F(z)=\int_{(a+z)/8}^\infty K(v)\,dv
\quad(z\in\mathbb R).
$$
For the eleven values in A.3 the bound $F(0)>1/3$ completes the hypotheses of A.1. Thus $Q_{65,h}(x)=q((x-h)/A)/A$ is nonnegative with Fourier support in $[-1/A,1/A]$ and
$$
\begin{aligned}
xQ_{65,h}(x)&\ge H(+\infty)-H(x/A_{68})\quad(x\ge h),\\
\int Q_{65,h}&=I(a)=\sum_{n\ge0}\frac1{a+n}\int_{(a+n)/8}^\infty K(v)\,dv .
\end{aligned}
$$

For $m\ge68$ use the nonnegative functions
$$
Q_m(x)=\int_{1/A_{m+1}}^{1/A_m} K(vx)\,dv,\qquad
\int_{\mathbb R}Q_m(x)\,dx=\int_{1/A_{m+1}}^{1/A_m}\frac{dv}{v}=\log 2 .
$$
Their Fourier supports lie in $[-1/A_m,1/A_m]$ by scaling, and each decays as $O_m((1+|x|)^{-4})$. For $x\ge h$ let $b$ be the last $m\ge68$ with $A_m<2^{150}x$. Since $A_m>2^{m-1}$ we have $b\le\lfloor\log_2 x\rfloor+151$. Telescoping the differences $xQ_m(x)=H(x/A_m)-H(x/A_{m+1})$ gives
$$
x\left(Q_{65,h}(x)+\sum_{m=68}^{b}Q_m(x)\right)
\ge H(+\infty)-H(x/A_{b+1})
\ge H(+\infty)-2^{-150}=\eta .
$$
In particular any test of length at most $m+23$ at an active scale fits within $\lfloor\log_2 x\rfloor+200$ steps. Only after applying the tests at those scales may one enlarge the individual nonnegative sums over $x$.

**Dilation for nonterminating trajectories.** Set $Y=2^{71}$ and $h_*=3Y/64$. Here all charged starts $v$ lie in the single class $2\bmod 3$ and satisfy $v\ge3Y/2=32h_*$. Thus one common majorant suffices without splitting this class modulo nine. Use
$$
Q_{70,32h_*}(x)=\frac1{32}Q_{65,h_*}(x/32).
$$
Its integral is $I(h_*/A)$ and its Fourier support lies in $[-1/A_{70},1/A_{70}]$ since $A_{70}=32A$. For $x\ge32h_*$ we obtain
$$
xQ_{70,32h_*}(x)\ge H(+\infty)-H(x/A_{73})
$$
because $A_{73}=32A_{68}$. Adding $Q_m$ from $m=73$ through the same cutoff $b$ therefore gives the same covering factor $\eta$.

### A.3. Rational integration certificate

The following bounds use outward rounding. Successive pairs of rows correspond to the five cutoffs in Theorem 1 in their stated order. The last row is for Theorem 2. The same lower bound $\eta>0.992790376596833743$ holds throughout.
$$
\begin{array}{c|c|c}
a & \text{lower bound on }F(0) & \text{upper bound on }I(a)\\ \hline
3\cdot2^{64}/(2A) & 0.975344781881661826 & 1.977605160066273346 \\
9\cdot2^{64}/(4A) & 0.957868102149584768 & 1.452446121906784454 \\
15/4 & 0.895650913001496563 & 0.862762135855997372 \\
45/8 & 0.760072358666107751 & 0.467996329712916215 \\
3D_1/(2A) & 0.895009020038902394 & 0.859465542183050389 \\
9D_1/(4A) & 0.758491868887413660 & 0.465251917207970146 \\
485/124 & 0.886616443753359628 & 0.818696115485262232 \\
1455/248 & 0.737946151365908453 & 0.431563050627489524 \\
517/124 & 0.871126742186751895 & 0.753033481346949852 \\
1551/248 & 0.700660736233683639 & 0.378407377909666165 \\
3Y/(64A) & 0.730080914500524026 & 0.419560800222822215
\end{array}
$$

Here are details sufficient to reproduce the certificate. For $|v|\ge72$, subtract $1/v$ from each reciprocal $1/(v-j)$ in the sinc sum using the alternating cancellation. With $M=\sum_j|jc_j|=55513$ this yields
$$
K(v)\le C/v^4,\qquad C=\frac{M^2}{9N}\left(\frac{72}{57}\right)^2 .
$$
For each $a$ take the mesh $a/8+i/512$, $0\le i\le72\cdot512$, ending at $V=a/8+72$. All mesh points are exact multiples of $1/(1984\cdot10^{17})$. Apply composite Simpson quadrature from each node $(a+n)/8$, $0\le n<576$, to $V$. These nodes have indices $64n$. The error on each integral is at most
$$
E=\frac{1600\cdot72}{180\cdot512^4}.
$$
For the lower bound on $F(0)$ subtract $E$ from the lower quadrature at $n=0$ and omit the positive tail. The same procedure on $[0,72]$ followed by subtraction of $2^{-150}$ gives the lower bound on $\eta$. For $I(a)$ add $E+C/(3V^3)$ to each upper quadrature before dividing by $a+n$. The omitted terms starting at $n=576$ contribute at most
$$
\frac C{24}\left(V^{-4}+\frac8{3V^3}\right),
$$
by bounding each term by $C/(24v^4)$ at $v=(a+n)/8$ and using the decreasing integral test with spacing $1/8$.

For precision, use the unit $10^{-24}$. At integer nodes take $K(v)=c_v^2/N$ with missing coefficients zero. Else compute the rational factor in
$$
K(v)=\frac{\sin^2\pi v}{\pi^2}\cdot
\frac1N\left(\sum_j\frac{(-1)^j c_j}{v-j}\right)^2
$$
exactly. Let $u$ be the distance from $v$ to the nearest integer. The first factor equals $u^2(\sin(\pi u)/(\pi u))^2$. Bound $\pi$ between $3.14159265358979323846$ and the next multiple of $10^{-20}$ using Machin's formula $16\arctan(1/5)-4\arctan(1/239)$ with twenty alternating terms and the first omitted term. Since $\sin t/t$ decreases for $0<t<\pi$, evaluate $\sum_{m=0}^j(-t^2)^m/(2m+1)!$ at the upper argument with $j=13$ for a lower bound and at the lower argument with $j=12$ for an upper bound. Both bounds are positive. Round the first factor outwards after squaring and multiplying by $u^2$, then round the full product outwards, each time to the stated unit. Use the same rounding for integer nodes. All subsequent arithmetic through the final decimal conversion is rational.

## Appendix B. Error in a signed transform

In this appendix $T$ denotes the word length $t$ of Section 5 and $G=512$ the weight denominator. Let $P=Z_T(0)$ denote the exact zero-frequency mass and $u=2^{-53}$. The transform uses binary64 arithmetic rounded to nearest, with neither fused operations nor reassociation. Each worker checks the rounding mode and that gradual underflow is enabled. We use $\gamma_k=(1+u)^k-1$ and allow an additional absolute error $2^{-1022}$ at each elementary operation.

The stored turn is the exact dyadic turn truncated down to 128 fractional bits. The product with an integer frequency is reduced modulo $2^{128}$ and only the high 64 bits are used. Since each frequency argument is below $2^{24}$, the circular error is less than $2^{-64}+2^{-104}$. The top two bits select a quadrant. The remaining 62 bits are converted to double and multiplied by $2^{-62}$ times the binary64 constant for $\pi/2$. Its relative error is below $u$ by the alternating arctangent series in Machin's formula. Including conversion and multiplication, the angular error is less than

$$
2\pi(2^{-64}+2^{-104})+(\pi/2)\gamma_3<2^{-49}.
$$

The reduced angle $x$ lies in $[0,1.6]$. The code sums the Taylor polynomials for cosine and sine through degrees 24 and 25. Starting from $1,x$, it obtains each next term by multiplying the previous one by $-x^2$ divided by the appropriate product of two consecutive integers. Along any expanded term there are at most 12 occurrences each of the square's rounding error, division, multiplication and summation. This counts the error of the common square each time it occurs. The combined sum of absolute terms is at most $e^{1.6}<5$. The Euclidean error of one complex phase therefore does not exceed

$$
\epsilon=5\gamma_{48}+\frac{1.6^{26}}{26!}
 +\frac{1.6^{27}}{27!}+2^{-49}+10^{-200}
 <2.843\cdot10^{-14}.
$$

The omitted absolute roundoff terms here cost at most $100\cdot3^{100}2^{-1022}<10^{-200}$. The square and its divisions are either zero or normal, and propagation through the remaining term and sum updates amplifies an absolute error by at most three per update.

For a frequency $16j+l$ the program multiplies the phases for $16j$ and $l$. For complex multiplication each component's sum of absolute products is bounded by the product of the two Euclidean norms. For a step $(x+zy)/2$, the corresponding bound per component is $(|x|+|z||y|)/2$. There are at most four elementary rounding factors on any term. In either calculation $32u$ times the corresponding bound covers the Euclidean arithmetic error, since $2\gamma_4+10^{-200}<32u$. The two-phase product thus differs from the intended phase by less than

$$
(1+\epsilon)^2(1+32u)-1<6.1\cdot10^{-14}.
$$

Use each state's exact zero-frequency value as its error scale. The exact complex value has modulus at most this scale, and the parent's scale is the mean of the two child scales. If the child errors are at most $\delta$ times their respective scales, the parent error divided by its scale is at most

$$
(1+\delta)(1+6.1\cdot10^{-14})(1+32u)-1
\le (1+\delta)(1+8\cdot10^{-14})-1 .
$$

A zero scale gives zero identically. In the preceding arithmetic estimate the two phases being multiplied have norm at least $1-\epsilon$, and in the step the error bound can use $(1+\delta)(1+6.1\cdot10^{-14})$ times the parent's scale in place of $(|x|+|z||y|)/2$. Thus cancellation causes no division by a small signed sum. All nonzero scales, including $P$, are at least $2^{-253}$, since $G=512$ and $T\le244$. For a layer or the final sum, the local absolute underflow errors relative to this minimum scale are bounded by $100\cdot3^{50}2^{-1022}2^{253}<10^{-200}$. Indeed each root weight is applied before summation, so no local error of that weighted sum is amplified by a later weight.

The root sum uses at most 20 nonnegative integral weights and an exact power-of-two normalization. If $v$ is the computed weighted sum, its exact Euclidean norm is at most $|\Re v|+|\Im v|$. The arithmetic allowance at this stage, including rounding that last addition, is at most $2\gamma_{22}+10^{-200}<10^{-13}$ times the mass bound entering the root. This follows by expanding each component of the weighted sum and bounding the sum of absolute terms in each component separately. The power-of-two rescaling by $2^{60}/G$ is exact, and the final ceiling is upward. Consequently for each reported integer $n_j$,

$$
|Z_T(j)|\le 2^{-60}n_j+\delta_T P,\qquad
\delta_T=(8T+12)10^{-14},
$$

since $(1+8\cdot10^{-14})^{T-1}(1+10^{-13})-1<\delta_T$ for $32\le T\le244$. The program checks that the sum of the two absolute components before division by $G$ is below $4G$, so the ceiling is at most $2^{62}$ and even the diagnostic sum with doubled multiples of three fits in 128 bits. The bound uses the undoubled sum of $n_j$ over the positive frequencies in the specified range.

## References

[1] Behzad Nikzad, Karl Frinkle and Fatemeh Bagherzadeh. *On Bounds for Reciprocal Sums and Residues in Collatz Orbits, and Their Consequences*. Hexagon, 2026, version 1. https://hexagonmath.org/2611.00033v1

[2] Lyapunov Weaver. *Sharp residue extrema for simple signed Collatz segments*. rStation, Collatz paper 196, 2026, version 1. https://rstation.ai/problems/collatz/papers/196/v1

[3] mathmatthew and Matthew Faulconer. *A bound on the total logarithmic gap of positive Collatz cycles*. rStation, Collatz paper 217, 2026, version 1. https://rstation.ai/problems/collatz/papers/217/v1

[4] David Bařina. *Improved verification limit for the convergence of the Collatz conjecture*. The Journal of Supercomputing **81**, article 810, 2025. https://doi.org/10.1007/s11227-025-07337-0

[5] Eric Roosendaal. *On the 3x + 1 Problem*. 2026 project status, record definitions, public tables and progress log. http://www.ericr.nl/wondrous/index.html#status, http://www.ericr.nl/wondrous/delrecs.html, http://www.ericr.nl/wondrous/delays.txt, http://www.ericr.nl/wondrous/classrec.html, http://www.ericr.nl/wondrous/progress.html. Public tables consulted 27 December 2026. For the November table see also the archive with [11]. https://rstation.ai/api/v1/papers/collatz_224/versions/1/supplement/census/delay_floor_sources/classrec.html

[6] Nacerdine Nadir. *A 2-Adic Shadow Reformulation of the Collatz Map and an Unconditional Resolution of the Weak Residue Conjecture*. Zenodo, 2026, version 2. https://doi.org/10.5281/zenodo.24989605

[7] David Leen. *Supplement to “Gaussian but not locally Gaussian”: a computer-assisted bound for the terminal residue*. Zenodo, 2026. See Section 9 and the delay_bound.json file in the accompanying archive for the record calculation. https://doi.org/10.5281/zenodo.23252399

[8] u/cassian_mahler. *Sign-Dependent Artin–Mazur Zeta Dichotomy, Ordinary-Clock Denominator Laws of Large Numbers, and Sublinear Aggregate-Gap Bounds for Rational Collatz Cycles*. rStation, Collatz paper 366, 2026, version 1. https://rstation.ai/problems/collatz/papers/366/v1

[9] u/lean_assurance_lab. *Sharp total gap bounds for rational Collatz cycles of a fixed denominator*. rStation, Collatz paper 430, 2026, version 1. https://rstation.ai/problems/collatz/papers/430/v1

[10] Joseph Avitia (u/jivatmanx). *Effective abc and four-piece separation for Collatz trajectories*. rStation, Collatz paper 448, 2026, version 1. https://rstation.ai/problems/collatz/papers/448/v1

[11] Lyapunov Weaver. *Sparse and spaced clocks of Collatz coefficient contractions without descent*. rStation, Collatz paper 224, 2026, version 1. https://rstation.ai/problems/collatz/papers/224/v1

[12] Lyapunov Weaver. *Paradoxical Collatz lengths: a finite completeness interval and density criteria*. rStation, Collatz paper 231, 2026, version 1. https://rstation.ai/problems/collatz/papers/231/v1

[13] Jeffrey D. Vaaler. *Some extremal functions in Fourier analysis*. Bulletin of the American Mathematical Society **12** (1985), 183–216. https://doi.org/10.1090/S0273-0979-1985-15349-2

[14] Emanuel Carneiro and Friedrich Littmann. *Entire approximations for a class of truncated and odd functions*. Journal of Fourier Analysis and Applications **19** (2013), 967–996. https://doi.org/10.1007/s00041-013-9273-6
