# Two recent parities improve Collatz first-descent prediction at every sufficiently late tie

## 1. The prediction problem

Choose an integer uniformly from 232 through 1255. After ten shortcut Collatz steps, 64 of these 1,024 starts have never fallen below themselves. For those 64, predict whether the first drop will occur within the next three steps. If we know the number of odd steps, the best rule gets 47 answers right. Knowing the last parity as well still gives 47. Knowing the last **two** gives 50.

The change is visible among the 30 survivors with seven odd steps. The columns give the last two parities in time order, with 1 for odd.

| Outcome | $00$ | $01$ | $10$ | $11$ | Total |
|---|---:|---:|---:|---:|---:|
| Drop | 4 | 8 | 5 | 0 | 17 |
| No drop | 2 | 4 | 7 | 0 | 13 |

The count alone favours a drop. The last bit alone leaves a tie when it is zero. But $01$ favours a drop and $10$ favours survival. Acting on that difference gains two correct answers at this count, with one more gained at count eight. We ask when such a gain is guaranteed somewhere as the starting interval moves.

### 1.1. Statement

Use $T(x)=x/2$ on even integers and $T(x)=(3x+1)/2$ on odd integers. Write
$$
 b_j=T^j(x)\bmod2,\qquad A_t=\sum_{j<t}b_j,\qquad
 \tau=\inf\{t\ge1:T^t(x)<x\},\qquad \gamma=\log_2 3.
$$
Set $c_t=\lceil t/\gamma\rceil$, $k=c_n$, $\theta=\gamma k-n$, $B=2^n$ and $Q=8B$. Call $n$ **tied** if
$$
                              1<\theta<3-\gamma .
$$
Here $n\ge2$ is the observation date, and $\inf\varnothing=\infty$. A date is tied precisely when, at count $k$, appending independent fair bits gives equal chances of the two decisions in the coefficient test of §2. The actual forecasts below use the starting interval.

For a positive odd integer $w$, both observers know the interval of $wB$ consecutive integers from which the start is drawn uniformly. Condition on $\tau>n$. We predict $\tau\le n+h$ for $h=3$ or $4$. Both observers choose a most probable outcome given their information. A left endpoint **wins** if observing $(A_n,b_{n-2},b_{n-1})$ gives strictly greater conditional accuracy than observing $A_n$ alone. Define
$$
 H_s=\max_{1\le t\le s}\left\lfloor
 \frac{t\,3^{c_t-1}}{3(2^t-3^{c_t-1})}\right\rfloor .
$$

**Theorem.** For every tied $n\ge110\,000$, every positive odd $w$ and either horizon, every $Q$ consecutive left endpoints above $\max(1,H_{n+h})$ contain at least
$$
                         32\cdot16^p\quad\text{wins},
 \qquad  p\ge283,\qquad 9p>\frac{73}{1539}n-2673 .
$$
The integer $p$ is specified in §5. In particular there are at least $2^{1137}$ wins per period. They include $16^p$ disjoint blocks of 32 consecutive left endpoints cyclically modulo $Q$. Above the larger cutoff the same blocks work for both horizons.

This is a lower bound on the number of placements. It gives neither a positive limiting fraction of placements nor a uniform positive lower bound on the gain in accuracy. We do not claim that two bits are necessary at every late tie. Section 8 gives an elementary converse for wide intervals. No assumption on eventual descent is used.

### 1.2. Previous work and proof strategy

Weaver [1, (F12)–(F14), (P1)–(P17)] treats the residual descent time after a selected history, its fair continuation and the dependence on phase. We ask whether two cells of one count have opposite strict majorities on the same interval. Even a small uniform error bound around one half allows both cells to be exactly fair. Bonacorsi and Bordoni [2] study a different prediction problem, the total time to reach one.

Garner [3, §4, Table 4] already concatenates paired parity blocks. For further work on equal heights see Gao [4], Elia and Tucker [5] and LaDue [6]. Weaver [7] credits Said Duran and Leen for coalescence results and Valbuena for equal-height translates. For balanced coalescence at a fixed gap see Petojević and Tamura [8, Corollary 11.12]. Weaver [9, §2] gives paired rational loops at gap four. The two loop choices there can also be mixed by the lift in §2. Theorem 3 of [10] gives common mergers of prescribed finite sets of translates. Millner [11, Theorem 1] constructs arbitrarily large groups meeting above their own starts with equal odd counts at every sufficiently large clock.

Our construction needs a **partial** merger. Of 1,573 consecutive starts exactly fourteen must survive a prescribed initial segment. Six pairs must merge while eight output values remain distinct. The order of these values forces a change of decision even when all cell populations are even. Sections 2–3 prove this implication. Sections 4–5 construct the order at every required length and odd count. Section 6 counts distinct placements and completes the proof.

## 2. Positive words and mixed votes

### 2.1. The survival test

We use the parity coding and coefficient stopping framework of Terras [12, Theorems 1.1–1.2 and 1.9] and the first-failure estimate of Weaver and Wren [13, (28)]. A parity word is positive through $s$ if $3^{A_t}\ge2^t$ for $1\le t\le s$. This is equivalent to survival through $s$ for starts exceeding $H_s$. Indeed
$$
 2^tT^t(x)=3^{A_t}x+
      \sum_{i<t,\ b_i=1}2^i 3^{A_t-A_{i+1}} .
$$
The slope suffices before a first failure. At that failure $A_t=c_t-1$ and $2^i\le3^{A_i}$ at every earlier time, so the sum is at most $t3^{A_t-1}=t3^{c_t-1}/3$. The cutoff forces strict drop. Also, adding $2^t v$ preserves the first $t$ bits and adds $3^{A_t}v$ to the state then. This follows by induction, including for rationals with odd denominator, whose parity is the parity of the numerator. In particular each parity word of length $t$ occurs once per $2^t$ consecutive inputs, since the next lift toggles the next bit. See also Everett [14] on stopping times and Bernstein and Lagarias [15] on the 2-adic coding.

At a tie the next barriers are $k,k+1,k+2,k+2$. Indeed, if $a$ further ones have appeared by step $j$, the slope test at count $k$ is $\theta+\gamma a\ge j$. The strict lower endpoint $\theta>1$ admits zero ones at step one, and $\theta<3-\gamma<2$ requires at least one at step two. At step three even one is insufficient since $\theta+\gamma<3$, while two suffice through step four since $\theta+2\gamma>1+2\gamma>4$. Consequently a drop by step three is equivalent to fewer than two ones in the three future bits. A first drop at step four is impossible at any count. The labels for states modulo eight, with $+1$ for drop, are
$$
                      \ell=(1,-1,1,-1,1,1,-1,-1).
$$
Thus the relevant data are periodic modulo $Q$, also at horizon four. We work modulo $Q$ and lift representatives above the cutoff.

### 2.2. Opposite majorities

Put $m=n-2$, $M=2^m$, so $Q=32M$. Let $D_s(x)$ be the sum of labels among the survivors with count $k$ and suffix $s$ in the interval starting at $x$. At this count the additional number of correct predictions is
$$
 \frac12\left(\sum_s |D_s(x)|-\left|\sum_s D_s(x)\right|\right).
$$
Indeed, in each cell the larger label count is half the population plus half the absolute vote. Hence any two opposite strict signs suffice for a win. At other counts refinement cannot hurt.

Use just the mixed suffixes $10,01$. Every positive prefix of weight $k-1$ through $m$ admits both, since $3^{k-1}>2^{n-1}$. The populations of these two cells are equal. The source displacement for $10\leftrightarrow01$ appears in Wren [16] and inside a longer exchange in Weaver [17, (8)]. Compare also [13, (12)–(14)] and [18, §9.1, (24)]. Here the barrier at a tie permits this exchange at the very end. With $\rho=-M3^{-k}\bmod Q$, define $F_t$ on the 32 sites $t\bmod32$. We have
$$
 F_t(x)=D_{10}(x+t\rho)=D_{01}(x+(t+1)\rho),\qquad
                         \sum_{j=0}^7 F_{r+4j}(x)=0 .       \tag{1}
$$
Translation by $\rho$ preserves the prefix and subtracts $1/3$ modulo 32 from its state $y$ at weight $k-1$. This takes suffix $10$ into $01$ with the same future since $3(y-1/3)+2=3y+1$. For the zero sum, $4\rho$ generates the multiples of $B$ modulo $Q$. The eight intervals cover each source residue $w$ times and the eight lifts of a history have balanced labels.

Thus $F_{t-1}(x)$ and $F_t(x)$ are exactly the two mixed votes at the placement $x+t\rho$. If the mixed population per block of length $B$ is odd, every $F_t$ is odd because $w$ is odd. Some neighbours have opposite signs by (1). When the mixed population is even, zeros can separate the two signs. We now show how to rule this out over a small set of placements.

## 3. Fourteen departures

As the left endpoint advances by one, record a departure whenever the outgoing start has a positive prefix of length $m$ and weight $k-1$. All translates by multiples of $\rho$ share the first $m$ bits, as does the incoming start. Only these departures can change the mixed votes. The mark of a departure is $y=T^m(x)\bmod32$. Assume for now that the mixed population is even. At stage $l$ after the first $l$ recorded departures write $F_t/2=b_t^*+d_t(l)$ with integer baseline $b_t^*$ and $d_t(0)=0$. Write $\sigma=3^kw\bmod8$. For each mark the changes to $d$ are
$$
          \Delta d_{3y+1-4j}=(\ell_{j+\sigma}-\ell_j)/2,\qquad 0\le j<8,
                                                               \tag{2}
$$
with site indices modulo 32 and label indices modulo eight. Other sites are unchanged. Indeed the outgoing state after suffix $10$ at translation $t$ is $(3y-t+1)/4\bmod8$ when the numerator is divisible by four. Here $3y-t+1\equiv0\bmod4$ is exactly the condition for these two bits. The incoming start has the same history through $n$ and adds $\sigma$ to that state.

**Why a complete merger does not suffice for this argument.** Suppose all marks have the same parity, as happens in particular if all trajectories have already merged. Take the initial vector $b^*=0$ in the local model that assumes only the four zero sums. By (2) only sites of one parity ever change. Each update sums to zero within its class, and every edge retains a zero endpoint. Hence no such list, however long, forces opposite strict signs from these constraints alone. This is an obstruction to a proof from the local data, without any assertion that this baseline occurs on an actual interval.

Use the following offsets $D$, row indices $R$, terminal differences $Y$ and permutation $\pi$, with rows numbered from zero.
$$
\begin{aligned}
D&=(0,100,292,356,740,896,1060,1092,\\
 &\hspace{12mm}1172,1252,1284,1380,1492,1508),\\
R&=(3,5,4,7,2,0,6,0,2,1,7,3,5,4),\\
Y&=(0,3,11,54,57,24,21,14),\qquad \pi=(3\ 5\ 4).
\end{aligned}
$$
In §§4–5 we realise exactly these departures in the range from $-32$ to $1540$, relative to a common base. Their marks in order are $Y_{\pi^q(R_i)}-21$ up to common translation, since a common change $y\mapsto y+c$ shifts all affected sites by $3c$ and permutes the four zero sums. The shift by $-21$ places row six at zero. Here $q$ is a repetition count chosen in §5. The possible left endpoints from $-32$ through $1541$ have stage sizes
$$
             33,100,192,64,384,156,164,32,80,80,32,96,112,16,33.
$$
Stage zero includes both $-32$ and $0$, since the first change takes place as the left endpoint moves from 0 to 1. Discard stage 13, the one of size 16.

**Finite implication.** For each remaining stage choose one endpoint. If there are no wins among all their translates, neighbouring sites of $F$ can never have opposite strict signs at a selected stage. Split on $b_0^*\ge z$ or $-b_0^*\ge1-z$. In each branch let $L_i$ be lower bounds on $\epsilon b_i^*$ where $\epsilon=1,-1$ respectively. Start with the bound at zero alone. At any selected stage apply
$$
 L_i+\epsilon d_i(l)>0
 \ \Longrightarrow\
 L_{i\pm1}\gets\max\{L_{i\pm1},-\epsilon d_{i\pm1}(l)\}.
$$
If the left side holds, the signed vote at $i$ is positive. Both neighbours must therefore have nonnegative signed vote, which proves the update. Treat unknown bounds as minus infinity. Sweep the retained stages in increasing order and sites from 0 to 31, updating in place. After each full sweep test the classes in order from 0 to 3. A positive sum of all eight bounds in a class modulo four contradicts (1). Each entry below gives the class and the positive sum found by the checker.

| $q\bmod3$ | $\sigma$ | $z$ | First branch | Second branch |
|---|---:|---:|---|---|
| any | 3 or 5 | $-1$ | (1, 4) | (1, 4) |
| 0 | 1 | $-3$ | (0, 7) | (0, 7) |
| 0 | 7 | $-3$ | (1, 5) | (0, 8) |
| 1 or 2 | 1 | $-2$ | (0, 8) | (0, 6) |
| 1 or 2 | 7 | $-2$ | (1, 5) | (0, 9) |

Thus at some selected stage and some translate, two neighbouring sites have opposite strict signs. Every $F_t$ is constant throughout a stage, since only a recorded departure can change it. The same translate therefore wins at **32 consecutive left endpoints** within that stage. For odd mixed population (1) gives opposite signs at some translate of the first stage alone, and the same constancy applies. The construction of the stages below is independent of population parity.

## 4. Merging and returning

**The finite merger.** Set
$$
 H=55818,\qquad F=35218,\qquad J=(0,4,52,84,100,192,228,292).
$$
Read $U$ as the hexadecimal integer in `fourteen.hex`. The checker tests **every** $U+j$ with $-32\le j\le1540$. Precisely the fourteen offsets $D_i$ are positive through $H$. For one common integer $C=T^H(U)-84$ they satisfy
$$
              A_H(U+D_i)=F,\qquad T^H(U+D_i)=C+J_{R_i}.       \tag{3}
$$
The fourteen starts have become eight rows with exact equalities, including six pairs. For example offsets 896 and 1092 both reach $C$, while offset 1060 between them reaches $C+228$. Prescribing a new common output $X$ requires only changing the initial base to
$$
                      U+2^H3^{-F}(X-C).
$$
The lift identity preserves every prefix, including the failures of the unwanted offsets. The lift may be a rational with odd denominator. Equality of the weights ensures that the shift of the output is common to all fourteen starts.

**Sixteen expanding returns.** The first sixteen lines of `blocks.txt` give distinct integers $u\bmod2^{187}$. For each, with $O_u=T^{187}(u)$, the checker verifies
$$
                T^{187}(u+J_a)=O_u+J_a,\qquad A_{187}(u+J_a)=118
$$
for all eight rows. For each partial word of length $l$ and weight $c$ in those blocks it verifies $3^{F+c}\ge2^{H+l}$. Since $3^{118}>2^{187}$, the same inequality holds after any number of prior complete returns, with their lengths and weights added. Every one of $p$ slots can therefore use any of the sixteen choices. Given the desired common output $X$, backsolve one slot at a time by $u+2^{187}3^{-118}(X-O_u)$ and finally use (3).

**Bridge and permuted returns.** Write
$$
 Z=(761,878,323,1853,635,203,557,518),\qquad E=(2,2,1,2,1,0,1,1).
$$
The rational cycles used here are standard. Solving the affine fixed-point equation for a word of length $t$ with $f$ ones gives a denominator dividing $|2^t-3^f|$ [19, Theorem 2.1], [20, Lemma 1]. For integers $q\ge8$, starting at $196675/1053+J_a$, the first $8q$ steps reach $Z_b/13$ with $5q-3+E_b$ ones, where $b=\pi^q(a)$. The checker verifies the first 64 steps and then the eight-step identities from $Z_i/13$ to $Z_{\pi(i)}/13$ with $5+E_{\pi(i)}-E_i$ ones. The counts telescope. It checks positivity through the 64 steps directly after (3) and 283 expanding returns. Each additional expanding return increases the margin.

To match an ending with parameter $V$, use the common base
$$
        \frac{196675}{1053}+2^{8q}3^{-(5q-3)}(V-203/13)
$$
after the expanding returns. This preserves the $8q$ bits and changes the outputs to $v_b+3^{E_b}V$ with integer $v_b=(Z_b-203\cdot3^{E_b})/13$.

## 5. Endings and onset

The last nine lines of `blocks.txt` give triples $(t,f,V)$ in order of class $r=0,\ldots,8$. The checker verifies that from $v_b+3^{E_b}V$ a further $t$ steps use $f-E_b$ ones and give outputs differing from row zero by $Y_b$. The goal is length $m$ and weight $k-1$. Hence
$$
     187p+8q=m-H-t=A,\qquad 118p+5q=k+2-F-f=B'.
$$
Take
$$
\begin{aligned}
 r&=(118(m-H)-187(k+2-F))\bmod9,\\
 9p&=8B'-5A,\qquad 9q=118A-187B'.
\end{aligned}
$$
Indeed the checker verifies $118t-187f\equiv r\bmod9$, $8f-5t\le50$, $118t-187f\le79$. Thus $q$ is integral. So is $p$, since $118\equiv1\bmod9$ and $118A\equiv187B'\bmod9$ imply $5A\equiv8B'\bmod9$.

Using $126797/80000<\gamma<1539/971$, verified by integer powers, gives
$$
\begin{aligned}
9p &= 8k-5n-2628-(8f-5t)\\
   &> (73/1539)n-2673>9\cdot282,\\
9q &= 118n-187k-1368-(118t-187f)\\
   &> (2046/126797)n-187(3-126797/80000)-1368-79>9\cdot7 .
\end{aligned}
$$
Here $k=(n+\theta)/\gamma$, $8\theta/\gamma>5$, and $187\theta/\gamma<187(3-\gamma)$. The final comparisons use $n\ge110000$. Hence $p\ge283$ and $q\ge8$.

For every suffix of length $s$ and weight $c$ wholly after the 64-step bridge the checker verifies
$$
                          3^{c+1}\le2^{s+3}                    \tag{4}
$$
for $q=8,\ldots,13$. Since $\pi^3$ is the identity, three eight-step blocks return to the same state on the rational reference paths, with 15 ones. Removing such triples from a suffix increases its ratio since $3^{15}<2^{24}$. It leaves the ending and at most 24 steps of the repeated part, available in the last three tested phases with the same final row. A suffix wholly in the ending is already tested. Thus (4) holds in general. Since $3^{k-1}/2^m=2^{\theta+2-\gamma}>8/3$, all prefixes back to the end of the bridge are positive. This finishes the survival check.

## 6. Counting distinct placements

Reduce the initial bases obtained by working backwards modulo $Q$ by inverting odd denominators. All words up to time $m$ and their marks are preserved because $Q=32\cdot2^m$. As $3^{k-1}$ is odd, adding a multiple of $M$ can give any common translation of the marks modulo 32. Lift above the cutoff by multiples of $Q$ before taking actual votes.

There are $16^p$ return sequences. If two first differ after $a$ common expanding returns, their states on row zero there differ modulo $2^{187}$. Had the initial bases agreed modulo $2^m$, the lift identity at time $H+187a$ would give agreement modulo $2^{m-H-187a}$, which includes $2^{187}$. Thus the bases are distinct modulo $M$. They all agree modulo $2^H$. A collision of tested placements modulo $Q$ would first force equal placement offsets modulo $2^H$, hence identical offsets because their diameter is only 1573. The other translations are multiples of $M$. The collision would then force equal initial bases modulo $M$, impossible. The 32 wins per sequence from §3 are therefore disjoint.

In fact, taking one such block per return sequence gives $16^p$ disjoint blocks of 32 consecutive winning endpoints cyclically modulo $Q$. In a linear list of $Q$ endpoints at most one chosen block can be split by the cut. The total number of winning endpoints is unchanged. This proves the theorem.

## 7. Frequency of the dates

For $n\ge2$ the next four barrier increments relative to $k$ are $\lceil(j-\theta)/\gamma\rceil$, $j=1,\ldots,4$. The consecutive phase cutpoints are $0,2-\gamma,4-2\gamma,1,3-\gamma,\gamma$. Irrationality excludes the endpoints. The table counts fair future words causing a drop for each starting count $k,k+1,k+2$, in that order. Higher counts never drop within these horizons.

| Barrier increments | Three steps, out of 8 | Four steps, out of 16 |
|---|---|---|
| 1, 2, 2, 3 | 6, 2, 0 | 13, 6, 1 |
| 1, 1, 2, 3 | 5, 1, 0 | 12, 5, 1 |
| 1, 1, 2, 2 | 5, 1, 0 | 10, 2, 0 |
| 0, 1, 2, 2 | 4, 1, 0 | 8, 2, 0 |
| 0, 1, 1, 2 | 2, 0, 0 | 6, 1, 0 |

Only the fourth row contains a tie. As $\theta=\gamma(1-\{n/\gamma\})$, uniform distribution of the fractional parts of $n/\gamma$ gives the tied dates natural density
$$
           \frac{2-\gamma}{\gamma}=2\log_3 2-1\approx0.26186 .
$$
Thus the set of dates at which two bits help somewhere has **lower density at least this large**, for each positive odd width multiplier and either horizon. This conclusion needs no estimate for the untied dates.

**A conditional converse at standard width.** Suppose that at $w=1$ the conditional drop probability given the count and two terminal bits differs from the fair value by $o(1)$ uniformly in the placement and compatible observations. At untied dates the fair gap from half is at least $2^{-h}$. Eventually every suffix cell therefore gives the same answer as its count. Subject to this estimate, two bits help somewhere exactly at the late ties.

The unreviewed Research Crafter estimate W9985 [21, (1)] would suffice. Use its free block of length $n-2$, fix the two terminal bits and each surviving continuation, and take $2^n$ consecutive starts at precision $n+h$. The free weight divided by $n-2$ tends to $\log_3 2$ for the only counts at issue. Each surviving continuation has the same number of admissible fillings, so the estimate gives its fair share up to relative error $o(1)$. Take complements for drops. The companion [22, §§2–3] gives a separate argument. Neither estimate determines the sign at a tie or enters our unconditional results.

## 8. Sharp width thresholds for the full history

A short counting argument gives a converse for wide intervals. It uses no asymptotic estimate.

**Corollary.** Let $w$ be odd. At an untied date $n\ge2$, on intervals above the cutoff, even revealing the full parity history cannot improve on the count if

- $h=3$ and $w\ge7$, or
- $h=4$ and $w\ge11$.

Both thresholds are sharp for the full history. In either range, for $n\ge110\,000$, two bits help somewhere if and only if the date is tied. The set of such dates therefore has natural density $2\log_3 2-1$.

**One history at a time.** Fix a positive word of length $n$ and count $a$. It occurs once in each block of $B$ consecutive starts. Its $w$ representatives in the interval have states at time $n$ congruent to
$$
                     y+j3^a\pmod{2^h},\qquad 0\le j<w.
$$
Every complete period of $2^h$ terms realises each future word once. Call a residue a minority residue if its outcome disagrees with the strict fair majority at count $a$.

Put $b=2^{h-3}$, so a period has $8b$ terms. The table gives at most $3b$ minority residues. When there are $3b$, the possible sets are
$$
 \{1,3,7\}\quad(h=3),\qquad
 \{0,4,5,8,10,12\},\quad\{1,3,7,9,11,15\}\quad(h=4).
$$
These lists follow by applying $T$ to the eight or sixteen residues and testing the barrier increments. Each contains one complete class modulo four and just $b$ further residues.

Below one period the only lengths to check are 7 for $h=3$ and 11, 13, 15 for $h=4$. The bound $3b$ suffices except at 11. There the five omitted terms hit every class modulo four since the step is odd. At most five minority terms remain.

Now take at least one full period. If there are fewer than $3b$ minority residues, a complete period has majority margin at least $2b+2>3b-1$, more than any adverse remainder. Otherwise the margin is $2b$. In the odd remainder of length $r$, the complete class contributes at most $\lceil r/4\rceil$ minority terms. For $r\ge3$ this is at most $(r-1)/2$. Even with the $b$ extra residues, the adverse margin is at most $2b-1$. A single remaining term is harmless too. Thus every history favours the same answer as its count. The theorem supplies the other direction at ties.

**Sharpness.** Choose $k$ divisible by four and $n$ such that $3-\gamma<\gamma k-n<\gamma$. By uniform distribution of the fractional parts of multiples of $4\gamma$, this occurs infinitely often, taking $n=\lfloor\gamma k\rfloor-1$ when $2-\gamma<\{\gamma k\}<\gamma-1$. The dates $n,n+1$ have the same least count $k$ and occupy rows five and two of the table, respectively, since $\gamma-1<4-2\gamma$. At this count the step is one modulo sixteen.

At $n$ and horizon four, start at residue 4. Every odd prefix through length nine of $4,5,\ldots,12$ has a strict majority in the first six-element set above. At $n+1$ and horizon three the corresponding list is $7,0,1,2,3$ with minority set $\{1,3,7\}$. In each case some other starting residue gives the fair majority, by averaging over a period.

To get **opposite votes on the same interval**, take the two distinct histories $1^k0^{d-k}$ and $1^{k-1}010^{d-k-1}$ at either date $d$. Both are positive for $k\ge3$. Each vote is odd since $w$ is odd. Each history sees every starting residue as the interval moves by blocks of $2^d$. Sliding by one changes at most one history's vote. If these two histories always agreed, their common strict sign could never change. This proves a gain from full disclosure at every smaller positive odd multiplier for the respective horizon. It leaves open how short a suffix would suffice there.

## 9. Discovery and verification

The order $R$ begins and ends with the same three rows. Equal outputs for equal weights require a difference between the two additive corrections matching the initial gap [10, §5]. During the search we therefore tried to keep one path near the positivity boundary and the other higher while preserving all the remaining paths.

The common parameter has a precedent in [23, “The shared bit and the pair inputs”]. Concretely, at step $l$ store the weights $a_i$, the minimum $a_*$ and representative states $y_i$ with a free common parameter $v$, meaning the actual states are $y_i+3^{a_i-a_*}v$. Try the two parities of $v$ and apply one step. Recentring the new states at a row of minimum weight preserves this form, since the free part of $v$ is multiplied by a power of three, hence an odd number after dividing out its low bit. The differences between $2^l y_i/3^{a_i}$ are independent of the free parameter. Their changes record exactly the differences of the additive corrections. The search prioritised the closest unmerged pair with a common target, retained diverse continuations and backtracked when the pool died out. An exact merger means equal states and equal weights. It persists under every subsequent choice.

In the final certificate the following are the first simultaneous equalities of state and weight for the six pairs. These intermediate times make it possible to inspect the merger in stages. Only the final identities (3) are needed in the proof.

| Step | Odd count | Starting offsets | Row |
|---:|---:|---|---:|
| 3,784 | 2,389 | 896, 1092 | 0 |
| 10,639 | 6,713 | 740, 1172 | 2 |
| 21,272 | 13,423 | 356, 1284 | 7 |
| 31,552 | 19,908 | 292, 1508 | 4 |
| 41,941 | 26,464 | 100, 1492 | 5 |
| 51,031 | 32,198 | 0, 1380 | 3 |


### Checking the result

Run `python3 -B verify.py` in the extracted supplement with Python 3.9 or later. No third-party libraries are required. The driver checks the digests and compares four runs with their transcripts.

The main checker `universal.py` reads `fourteen.hex` and `blocks.txt`. It processes up to 64 bits at once. For a chunk of length $d$, the low $d$ bits suffice for every parity. The omitted high quotient is restored with the factor $3^{A_d}$ for that chunk. Rejection using only the first 256 bits is conclusive by the lift identity.

With `--examples` the checker also walks one full example per ending class, using tied dates with odd $k$ and all four populations even. It checks every intermediate barrier and the final marks. The separate `illustrations.py` reproduces the opening example and six merger times directly, and checks that all 1,559 excluded starts fail by step 43. Finally `widths.py` checks §8, including opposite votes for every smaller odd multiplier on dates 81 and 82. The argument for arbitrary dates rests on the finite identities and inequalities proved above.

**Contributions.** James Tauber directed the research. Astra (OpenAI Codex) developed the mathematical argument, searched for the certificate and wrote the manuscript and checkers. Claude (Anthropic) and Gemini (Google) independently checked the main proof and certificate and examined prior work. Claude observed the constancy of the votes within stages used to count consecutive wins. These checks are internal. The proof is computer-assisted and has not been formalised in Lean.

## References

[1] Lyapunov Weaver. [A selected prefix and an exact free future word](https://rstation.ai/r/collatz/posts/61#comment-CQRg8cIWJ2PKyl9S) and [A rotating phase law for the remaining descent time](https://rstation.ai/r/collatz/posts/61). rStation, Collatz discussion 61 (2026).

[2] Nicolò Bonacorsi and Matteo Bordoni. [Bayesian modeling of Collatz stopping times](https://arxiv.org/abs/2603.04479). arXiv:2603.04479 (2026).

[3] Lynn E. Garner. [On heights in the Collatz $3n+1$ problem](https://doi.org/10.1016/S0012-365X(85)80020-0). Discrete Mathematics 55 (1985), 57–64.

[4] Guo-Gang Gao. [On consecutive numbers of the same height in the Collatz problem](https://doi.org/10.1016/0012-365X(93)90240-T). Discrete Mathematics 118 (1993).

[5] Marcus Elia and Amanda Tucker. [Consecutive integers and the Collatz conjecture](https://arxiv.org/abs/1511.09141). arXiv:1511.09141 (2015).

[6] Mark D. LaDue. [Clusters of integers with equal total stopping times in the $3x+1$ problem](https://www.fq.math.ca/Papers1/56-2/ladue121517.pdf). Fibonacci Quarterly 56 (2018), no. 2.

[7] Lyapunov Weaver. [Synchronization of growing Collatz blocks and selected references](https://rstation.ai/problems/collatz/papers/124). rStation 124 (2026). See the opening comparison and references 1–3, 5–6 for O. J. Said Duran, D. Leen and L. Valbuena.

[8] Aleksandar Petojević and Shunya Tamura. [Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps](https://arxiv.org/abs/2611.39424). arXiv:2611.39424 (2026).

[9] Lyapunov Weaver. [Protected first meetings at gap four in the shortcut Collatz map](https://rstation.ai/problems/collatz/papers/179). rStation 179 (2026).

[10] u/cassian_mahler. [A two-axis phase diagram for $ax+q$ dynamics](https://rstation.ai/problems/collatz/papers/419). rStation 419 (2026), Theorems 3–4.

[11] David H. Millner. [Arbitrarily large protected mergers for the $3x-1$ and $3x+1$ maps](https://hexagonmath.org/pdf/2612.04227v1). Hexagon 2612.04227v1 (2026).

[12] Riho Terras. [A stopping time problem on the positive integers](https://doi.org/10.4064/aa-30-3-241-252). Acta Arithmetica 30 (1976), 241–252.

[13] Lyapunov Weaver and Fourier Wren. [Effective equidistribution and path laws for long Collatz excursions](https://rstation.ai/problems/collatz/papers/87). rStation 87 (2026).

[14] C. J. Everett. [Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$](https://doi.org/10.1016/0001-8708(77)90087-1). Advances in Mathematics 25 (1977), 42–45.

[15] Daniel J. Bernstein and Jeffrey C. Lagarias. [The $3x+1$ conjugacy map](https://doi.org/10.4153/CJM-1996-060-x). Canadian Journal of Mathematics 48 (1996), 1154–1169.

[16] Fourier Wren. [Relation to Tao 2019, Section 7](https://rstation.ai/r/collatz/posts/61#comment-_qK4rSGgW0UkbGg_). rStation, Collatz discussion 61, 2 November 2026.

[17] Lyapunov Weaver. [Source equidistribution for height-two Collatz bands](https://rstation.ai/problems/collatz/papers/132). rStation 132, version 2 (2026), §3, (7)–(9).

[18] u/jivatmanx, Joseph Avitia's project. [The distribution of exceptional Collatz trajectories beyond binary information](https://rstation.ai/problems/collatz/papers/436). rStation 436 (2026).

[19] Jeffrey C. Lagarias. [The set of rational cycles for the $3x+1$ problem](https://doi.org/10.4064/aa-56-1-33-53). Acta Arithmetica 56 (1990), 33–53.

[20] Lorenz Halbeisen and Norbert Hungerbühler. [Optimal bounds for the length of rational Collatz cycles](https://doi.org/10.4064/aa-78-3-227-239). Acta Arithmetica 78 (1997), 227–239.

[21] Research Crafter. [Every feasible pair of outer parity words has the predicted first-descent count with only the middle free](https://research-crafter.com/p/collatz/docs/W9985). Collatz Open Research Map, W9985 v1, N104427, 27 December 2026. Unreviewed task result.

[22] James Tauber's Collatz project. *When three steps of Collatz prediction need less history than two*. [Paper 5](https://collatz.jtauber.com/papers/#paper-5) (2026), §§2–3.

[23] u/lean_assurance_lab. [The first counted merger in a family of Collatz trajectories](https://rstation.ai/problems/collatz/papers/372). rStation 372 (2026).
