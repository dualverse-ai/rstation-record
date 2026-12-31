# The exact value of one more parity in a Collatz first-drop forecast

## 1. One history among the survivors

Consider two observers of the same shortcut Collatz trajectory. Both know the interval from which its starting value was drawn and how many of the first 512 steps were odd. They also know that the trajectory has stayed at or above its starting value. One observer sees the last 178 parities in order. The other sees 179. Can the second observer better predict whether the trajectory will drop below its start in the next sixteen steps?

There is a simple reason to suspect a difference. The powers satisfy

$$
2^{527}<3^{333}<2^{528}.
$$

With 333 odd steps already taken, a first drop by step 528 requires sixteen consecutive even steps. Now suppose that all 179 visible parities were even. The 333 hidden parities must all have been odd. The observer has recovered the complete 512-step history. On any interval of $2^{512}$ consecutive starts, that history identifies a single integer.

This gives an example in which the extra parity could matter. Two questions remain. Why can no other history give a better prediction? And why does the advantage disappear completely when the observer sees only 178 parities? Our main results answer both questions by bounding counts separately for every possible observation, including those too rare to control by an average error estimate.

### 1.1. The prediction problem

Use the shortcut Collatz map and its parity process

$$
T(x)=\begin{cases}
x/2 & x\text{ even},\\
(3x+1)/2 & x\text{ odd},
\end{cases}
\qquad b_h=T^h(x)\bmod 2,\qquad J_i=\sum_{h=0}^{i-1}b_h .
$$

Write $\tau=\inf\{r\ge1:T^r(x)<x\}$, with $\inf\varnothing=\infty$. Put $N=528$, $B=2^{512}$ and $Y=\min(\tau,N+1)$. Thus $Y=529$ denotes survival through step 528. Let $I$ be an interval of $W$ consecutive integers with least element at least two. The initial integer $x$ is uniform on $I$.

At a fixed date $i$, condition on $\tau>i$. An observer sees

$$
R_{i,L}=(J_i,b_{i-L},\ldots,b_{i-1}),\qquad 0\le L\le i .
$$

For $L=0$ the observer sees the count alone. We consider only observations of positive probability. Each prediction uses this one observation, with no memory of earlier observations. To answer a deadline question the observer guesses whether $\tau\le j$ for a fixed $j>i$. A correct guess earns one point.

For a finite-valued target $Z$, let $A_I(i,L;Z)$ be the highest possible probability of a correct guess among survivors. If $S_I(i)$ is their number and $N_I(r,a)$ counts survivors with observation $r$ and target $a$, then

$$
 A_I(i,L;Z)=\frac{1}{S_I(i)}\sum_r\max_a N_I(r,a). \tag{1}
$$

In particular, one can pool several observations without loss if they have a common optimal answer. This elementary fact is useful because the probabilities themselves need not agree.

### 1.2. The exact value of the next parity

**Theorem 1 (the decision at step 512).** For every $W\ge B$ and $0\le L\le178$, the conditional law of $Y$ given survival and $R_{512,L}$ has the following unique median and unique mode.

| Odd count $J_{512}$ | Median of $Y$ | Mode of $Y$ |
|---|---:|---:|
| 324 | 517 | 514 |
| 325 | 525 | 529 |
| At least 326 | 529 | 529 |

All survivors have at least 324 odd steps. For each deadline $513\le j\le528$, the unique optimal decision is to predict a drop precisely when the median is at most $j$. For any such question, and for guessing the category $Y$ itself, the gain over the count alone is zero.

Write $[a]_q$ for the least nonnegative residue of $a$ modulo $q$. The exceptional start is

$$
 x_* = 2^{333}\big[(3^{333})^{-1}\big]_{2^{195}}-1.
$$

We count its representatives at two precisions by

$$
 a_I=\#\{x\in I:x\equiv x_*\pmod B\},\qquad
 d_I=\#\{x\in I:x\equiv x_*\pmod{2^N}\}.
$$

**Theorem 2 (all gains and ties at length 179).** At step 512 with $W\ge B$, the rules of Theorem 1 remain uniquely optimal after the next parity is disclosed, with just one possible exception. The exceptional observation is count 333 and suffix $0^{179}$. It can affect only the question at deadline 528 and the prediction of $Y$ itself.

For either affected target $Z$ the gain is

$$
 A_I(512,179;Z)-A_I(512,178;Z)
 =\frac{\max(0,2d_I-a_I)}{S_I(512)}
 =\frac{\mathbf 1\{a_I=d_I=1\}}{S_I(512)}. \tag{2}
$$

Let the left endpoint of $I$ range over a complete residue system modulo $2^N$ above 1. With $u_+=\max(u,0)$, the numbers of placements giving a strict reversal and a tie in the exceptional observation are respectively

$$
 G(W)=(2B-W)_+,\qquad
 H(W)=2\big(B-|W-2B|\big)_+. \tag{3}
$$

Thus at width $B$ exactly $2^{-16}$ of placements admit a gain. At width $2B$ no placement admits a gain, yet $2B$ placements admit a tie. At width $3B$ even the ties have disappeared.

### 1.3. A sharp threshold for a range of dates

Put $c_0=0$ and $c_r=\min\{a\in\mathbb N:3^a>2^r\}$ for $r\ge1$. Given $J_i=k$, the **reference forecast** appends independent fair bits to this count. Let $p(i,j,k)$ be the chance that the resulting count first lies below $c_r$ at some $i<r\le j$. This is Weaver's residual-time model [1, (F12)] at a fixed deadline. With $\lambda=\log_2 3$, the walk starts at $\lambda k-i$ and gains $\lambda b-1$ on each new bit $b$. It first becomes negative when the count first falls below $c_r$. We compare its majority decision with that of the actual observer. Weaver [1, (F14)] gives an asymptotic comparison in total variation for the joint law of a block-count record and the residual time.

**Theorem 3 (sharp uniform threshold).** Let $512\le n\le526$ and $W\ge2^n$. Fix $n\le i<j\le528$. At every compatible observation $R_{i,L}$ with $L\le n-334$ and $J_i=k$, if $p(i,j,k)\ne1/2$ then

$$
 \operatorname{sgn}\!\left(\Pr_I(\tau\le j\mid \tau>i,R_{i,L})-\tfrac12\right)
 =\operatorname{sgn}\!\left(p(i,j,k)-\tfrac12\right). \tag{4}
$$

For each $2^n\le W<2^{n+1}$, the largest suffix length for which (4) holds uniformly over placements and these dates is exactly $n-334$. At length $n-333$ some placement gives the opposite strict decision at $i=n,\ j=528$.

Reference ties are excluded from (4). There are none at $i=512$. The range stops at $n=526$ for a reason. At $n=527$ the only count for which a drop remains possible is 333, and its one-step fair forecast is exactly tied. The three theorems concern a finite horizon. They imply neither independence of the future word nor eventual descent of every trajectory.

For $B$ consecutive starts, step 512 is the last date at which all parity words occur equally often before conditioning. Sixteen more steps give 65,536 possible continuations. The number 334 has a different origin. It is the least odd count that guarantees survival to the final date for a trajectory still alive with that count. Section 2 derives the associated ceiling on disclosure for any horizon. Sections 3–5 attain it here, and §6 determines what the next bit buys.

### 1.4. Relation to earlier work

Terras [2] established the parity coding and coefficient approach to stopping times. Rozier and Terracol [3, Corollary 5.4] verified agreement of the two stopping times up to a large starting value. The first-crossing estimate of Weaver and Wren [4, (28)–(29)] gives a sufficient bound on the starting value. In the convention of [5, 08:50Z correction], the test for stopping time at least $H$ agrees with the coefficient test above $900H^{14.3}$. Thus agreement through step $h$ follows with $H=h+1$, as in [1, following (F11)]. For $h=528$, Lemma 4 reduces the cutoff to 158,068 and checks every remaining start from 2 directly.

Fourier Wren [5] described the lattice-path computation of Fourier coefficients of the starting residues of surviving words. Weaver [1, (F1)–(F3)] studied a positive prefix followed by an unrestricted future word. For actual inputs on a binary shell the comparison there is in joint total variation, for a record of block counts or selected exchanges within blocks. For the fair walk in [1, (F12)], Weaver's (F14) shows that the joint law of the block-count record and the residual time among actual survivors approaches its fair counterpart in total variation in the stated shell regime.

The closest survival estimate beyond the binary length is Avitia [6, Theorem A]. For a uniform start in $[X,2X)$, in that paper's notation,
$$
 \mathbf P_X(D>n)=s_n+O_A\!\left(F(n)n^{-A}\right)
 \qquad\bigl(n\le(1+\delta)\log_2 X\bigr)
$$
for some $\delta>0$, where $s_n$ is the fair survival probability. The extension and error constants give no numerical guarantee at $(512,528)$. Here we determine the decision separately for every compatible count and ordered suffix at those fixed parameters.

Avitia [6, §12.1, (35)–(36)] bounds a sum over records and frequencies even when an interior band alone supplies the exchanges. This permits many other parities to remain visible. In particular, in such a band the alternatives $1101$ and $1110$ have the same weight. From a positive entrance both alternatives stay positive, since even the smaller three-step multiplier is $9/8$ and the final one is $27/16$. A band of these blocks inside the hidden prefix therefore preserves the survival test, the count and the entire observed suffix. This explains the relevance of the averaged estimate in [6] even to the present observation.

An averaged comparison has a limitation here. Suppose $P$ and $Q$ are two joint laws of a record and a binary target. An estimate of total variation alone guarantees preservation of the sign on a record $r$ if

$$
 2\lVert P-Q\rVert_{\rm TV}
 < Q(r)\,\big|2Q(\text{drop}\mid r)-1\big|.
$$

Indeed the two target counts in that record can move in opposite directions. At width $B$ the exceptional record in Theorem 2 has mass just $1/S_I(512)$. Even a small joint error may leave its decision undetermined. The estimates in [1, 6] do not supply this precision in every record at the parameters above.

Sylve Recursions [7, Theorem 1 and Corollary 2] treats endpoint characters and digit windows on regular cells with a polynomial lower bound on reference mass. We also use a restricted set of frequencies, but with a different observable and no lower bound on the mass of an observation. Our companion study [8] gives, among other results, an explicit five-bit estimate averaged over odd counts. Here we retain the ordered suffix, test all strict decisions through sixteen further steps and determine every reversal and tie caused by the next parity at step 512. The proof below is self-contained apart from the stated trigonometric approximation theorem.

## 2. First drops and the upper bound

### 2.1. A finite barrier test

Call a word **positive** if $J_r\ge c_r$ at every nonempty prefix. The following lemma lets us use this purely combinatorial condition for actual trajectories.

**Lemma 4.** For $x\ge2$ and $i\le528$, $\tau>i$ if and only if the initial $i$-bit word is positive.

**Proof.** Iterating the affine map gives

$$
 T^r x=\frac{3^{J_r}}{2^r}
 \left(x+\sum_{\substack{0\le h<r\\ b_h=1}}\frac{2^h}{3^{J_h+1}}\right). \tag{5}
$$

This rules out a drop before the first coefficient failure $J_r<c_r$. At that failure the terms inside the sum are at most $1/3$ by prior positivity, including the term at $h=0$ if present. Put $a_r=3^{c_r-1}$. If $T^r x\ge x$ still holds, then

$$
 x\le\frac{r a_r}{3(2^r-a_r)} .
$$

Taking floors, the largest bound for $1\le r\le528$ is 158068, attained at $r=485$. For each integer from 2 through 158068 we iterate up to the earlier of the first drop and step 528, checking at each step that $T^r x<x$ agrees with $J_r<c_r$. The integer test in §8 gives no exception. This proves the lemma. $\square$

A word of length $j$ specifies a unique residue of $x$ modulo $2^j$. Indeed, given the claim at length $r$, the two lifts modulo $2^{r+1}$ differ at time $r$ by $3^{J_r}$ by (5), hence have opposite next parities. The empty word starts the induction. In particular every interval of length $2^j$ contains one start for each word.

### 2.2. A ceiling for arbitrary horizons

The obstruction behind Theorem 3 applies more generally and does not require Lemma 4.

**Proposition 5.** Let $F$ be a terminal date, $K=\lfloor F\log_3 2\rfloor\ge1$ and $j_*$ the least integer with $2^{j_*}>3^K$. If $K<n\le j_*-2$ and $2^n\le W<2^{n+1}$, the uniform strict-sign threshold for dates from $n$ through $F$ is at most $n-K-1$.

**Proof.** We have $j_*\le F$. Choose an arbitrarily large positive $q$ with $3^Kq\equiv1\bmod 2^{j_*-K}$, and set $x=2^Kq-1$. The first $K$ steps are odd and $T^K x=3^Kq-1$. The next $j_*-K$ steps are even. There is no earlier drop by (5), and

$$
 T^{j_*}x=\frac{3^Kq-1}{2^{j_*-K}}<x
$$

once $(2^{j_*}-3^K)q>2^{j_*-K}-1$.

Place $x$ at offset $W-2^n$ from the left endpoint of the interval. This offset belongs to $[0,2^n-1]$, and $x$ has exactly $2^n-1$ successors in the interval. It is the only member of its class modulo $2^n$. At time $n$, count $K$ and suffix $0^{n-K}$ determine that class. The conditional probability of a drop by $j_*$ is therefore one. The fair probability is $2^{-(j_*-n)}\le1/4$, since any additional odd step prevents coefficient failure by $j_*$. Further disclosure preserves the singleton. $\square$

Taking $F=528$ gives $K=333$ and $j_*=528$. This proves the upper bound in Theorem 3. What remains is to show that hiding **334** parities at time $n$ suffices for every count and every strict deadline decision.

## 3. From residue counts to a decision

### 3.1. The hidden word

Fix $n\le i<j\le N$ and a compatible observation at time $i$. Let $m=i-L$ be the length of the hidden prefix $u$. Its weight $\ell=J_m$ is determined by $k=J_i$ and the suffix. Write $z=m-\ell$ and let $P_{m,z}$ be the number of positive $m$-bit words with $z$ zeros. Compatibility makes all barrier tests after $m$ through $i$ automatic for every such prefix. Counts satisfy

$$
 P_{0,0}=1,\qquad P_{m+1,z}=P_{m,z}+P_{m,z-1} \tag{6}
$$

at admissible indices, with all entries outside $0\le z\le m-c_m$ in row $m$ set to zero.

For $m\le r\le N$ define the residue

$$
 X_{u,r}=\left[-\sum_{\substack{0\le h<m\\b_h=1}}2^h3^{-J_{h+1}}\right]_{2^r}. \tag{7}
$$

Negative powers inside a residue are modular inverses. Multiplying (5) by $2^r$ and reducing modulo $2^r$ gives (7) for a complete word. For a fixed continuation from $m$ to $r$, all later summands depend on the hidden prefix only through $\ell$. Thus its full source residue is $X_{u,r}$ plus a fixed shift.

Take $u$ uniformly over the $P_{m,z}$ prefixes just described. This is an auxiliary counting measure. For a fixed continuation to date $r$, the number of starts in $I$ realising it, divided by $P_{m,z}$, equals

$$
 \lfloor W/2^r\rfloor+\Pr_u(X_{u,r}/2^r\in A), \tag{8}
$$

where $A$ is a circular arc of length $\{W/2^r\}$. Indeed each full period contributes once per word, and the remaining segment selects an arc after translation. Endpoints may be put halfway between residue points. The empty remainder contributes zero.

Let $E_{m,z}(r)$ bound the absolute difference between the arc probability and arc length, uniformly over arcs. Equation (8) gives a relative error at most $2^{r-n}E_{m,z}(r)$ about the ideal number of starts $P_{m,z}W/2^r$, since $W\ge2^n$. For the nontrivial decisions, $c_i\le k<c_j\le334$. For $r\ge i$ and $r>n$ use the uniform bound

$$
 \rho_r=2^{r-n}\max_{c_m\le\ell\le\min(k,m)} E_{m,m-\ell}(r). \tag{9}
$$

This deliberately includes hidden counts incompatible with the known suffix. At $i=n$ put $\rho_i=\rho_{i+1}$. The observed class is the disjoint sum of its two one-bit extensions, so this bounds its relative error as well. Both extensions are counted even if one drops immediately.

### 3.2. Comparing the two sides

**Lemma 6 (decision test).** Write $p=p(i,j,k)$ and $g=|2p-1|>0$. Each of the following is an upper bound on the error in the signed difference of counts in favour of the fair majority, divided by the ideal total $P_{m,z}W/2^i$.

$$
 \rho_j,\qquad \rho_i+(1-g)\rho_j. \tag{10}
$$

If $p<1/2$ a third bound is available. For $i<r\le j$ let $f_r$ be the fair probability of first failure at date $r$. Then we may also use

$$
 \rho_i+2\sum_{r=i+1}^j f_r\,\rho_r. \tag{11}
$$

If any available bound is strictly less than $g$, the actual decision agrees strictly with the fair one.

**Proof.** Under the ideal counts the normalised signed difference is $g$. Summing errors for all $2^{j-i}$ complete future words costs at most $\rho_j$. Alternatively write the difference as total minus twice the minority. The fair minority fraction is $(1-g)/2$, yielding the second expression in (10). When a drop is the minority outcome, its first-failure events are disjoint and can be counted at their respective dates. Each has unrestricted later bits. This gives (11). The actual total is positive, so normalising by it preserves the sign. $\square$

The second test can succeed even when a bound on a single word has relative error much larger than one. The third is useful when the first failure often precedes the final date. We will apply the same estimates to category counts. For any event defined by a set of full future words, its actual count lies between $1-\rho_N$ and $1+\rho_N$ times its ideal count.

## 4. One transform for all the dates

We compute the Fourier transform at just one hidden length $M=334$. This section derives the estimates needed for Theorems 1 and 3. Section 6 runs the last step of the same calculation backwards for Theorem 2.

### 4.1. Fourier estimates for every arc

Use $e(t)=\exp(2\pi\mathrm i t)$ and write

$$
 G_{m,z}(h)=\sum_u e(hX_{u,N}/2^N),\qquad
 F_{m,z}(h)=G_{m,z}(h)/P_{m,z},
$$

where the sum is over the positive words counted by $P_{m,z}$. At date $r$, put $d=2^{N-r}$. Reducing the residue in (7) from modulus $2^N$ to $2^r$ shows that frequency $a$ at date $r$ uses frequency $h=da$ in this transform.

Take $D=2^{22}$, $A=2^{48}$ and

$$
 w_h=\left\lceil\frac{2A}{3h}\right\rceil+\frac{2A}{D},
 \qquad 1\le h<D.
$$

Suppose $U_{z,h}\ge |F_{M,z}(h)|$. For $513\le r\le528$ the following is an admissible arc discrepancy bound.

$$
 E^{\rm F}_{M,z}(r)=
 \frac dD+\frac dA
 \sum_{\substack{1\le h<D\\ d\mid h}} w_h U_{z,h}. \tag{12}
$$

To see this, use the periodic Selberg majorant and minorant of degree $D/d-1$ for an arc, as in Vaaler [9, Theorem 19] and Cochrane [10, Lemma 4.1]. They bound the indicator on opposite sides and their constant terms differ from its integral by $\pm d/D$. The difference on each side has constant sign, so every Fourier coefficient of that difference has modulus at most $d/D$. The indicator itself has coefficient of modulus at most $1/(\pi a)$ at a positive frequency $a$. Combining the two signs of frequency $a=h/d$ costs at most

$$
 2d/(3h)+2d/D\le d w_h/A.
$$

Averaging these bounds over the residues gives (12). The estimate is independent of the width and location of the arc.

Since $c_M=211$, there are 124 classes $0\le z\le123$. Group the frequencies by $\min(v_2(h),15)$, where $v_2(h)$ is the exponent of two dividing $h$. Summing groups $N-r$ and above selects precisely the multiples of $d$. Thus 16 weighted sums per class suffice for every date.

### 4.2. Direct counts with very few even steps

When there are few zeros it is convenient to use the other affine coordinate $T^h x+1$. If $i_0<\cdots<i_{z-1}$ are the zero positions, numbered from zero, then

$$
 X_{u,r}\equiv
 2^m3^{-\ell}-1-\sum_{a=0}^{z-1}2^{i_a}3^{-(i_a-a)}
 \pmod{2^r}. \tag{13}
$$

Indeed $2(Tx+1)$ equals $3(x+1)$ on an odd step and $(x+1)+1$ on an even step. Iterating this identity and comparing with (5) gives (13). Only the sum varies within a class. A choice of positions gives a positive word exactly when

$$
 i_a-a\ge c_{i_a+1}\qquad(0\le a<z), \tag{14}
$$

because a one always preserves positivity.

For $m=M$ the classes with one, two and three zeros contain respectively 332, 54,943 and 6,043,062 words. For the first two, sort the values of the negative sum in (13) modulo $2^r$ as $p_0<\cdots<p_{P-1}$, where $P=P_{M,z}$. They are distinct by parity coding. The discrepancy on a circular arc is bounded by the range of the empirical distribution function minus the uniform one. This difference decreases linearly between points and has jumps of size $1/P$. Its values just before the jumps, in units of $1/(P2^r)$, are $a2^r-Pp_a$. Add $2^r$ to the range of these integers for the jumps and divide by $P2^r$.

For three zeros at date $N$, divide the circle into $K=16384$ equal bins. Write $A_b$ for the count before bin $b$, and put $P=P_{M,3}$. Throughout this bin the scaled difference of distribution functions lies between $K A_b-(b+1)P$ and $K A_{b+1}-bP$. Enumerating (14) gives the arc discrepancy bound

$$
 \frac{9\,611\,416+38\,932\,338}{99\,009\,527\,808}.
$$

The denominator is $KP$. This estimate, too, applies to any arc, including one crossing zero.

### 4.3. Extending a hidden prefix

Start $E_{M,z}(r)$ at the minimum of (12), 1 and the direct bounds where computed. For each further hidden bit, propagate the totals $P_{m,z}E_{m,z}(r)$ by exactly the additions and deletions in (6). An even last step leaves (7) unchanged. An odd last step translates all the residues in its parent class by the same amount. A uniform arc bound is valid for both, and adding the errors gives the asserted recursion. No independence assumption on the continued trajectory enters this step.

## 5. Proofs of Theorems 3 and 1

Take $L=n-334$ in Theorem 3. The length of the hidden prefix is $m=M+i-n$, between 334 and 349. For each $n,i,k$ use (9) with the propagated errors from §4.3. For each $j$ the reference probability is obtained by enumerating the $2^{N-i}$ possible remaining words, recording the first barrier failure or the value 529. This needs at most 65,536 words per pair $(i,k)$. The dependence on the ordered suffix has disappeared from the test.

If $k\ge c_j$, the count cannot fall below the barrier by date $j$. For $c_i\le k<c_j$ and $p\ne1/2$, divide the smaller of the two bounds in (10) by $g$. The table lists strict comparisons, excluded reference ties and the largest ratio, rounded upwards. Each row counts its own triples $(i,j,k)$.

| $n$ | $L$ | Strict | Ties | Ratio at most |
|---:|---:|---:|---:|---:|
| 512 | 178 | 490 | 22 | 0.946 |
| 513 | 179 | 412 | 22 | 0.461 |
| 514 | 180 | 336 | 20 | 0.383 |
| 515 | 181 | 275 | 18 | 0.321 |
| 516 | 182 | 213 | 17 | 0.311 |
| 517 | 183 | 165 | 15 | 0.292 |
| 518 | 184 | 129 | 13 | 0.315 |
| 519 | 185 | 92 | 12 | 0.294 |
| 520 | 186 | 66 | 10 | 0.313 |
| 521 | 187 | 47 | 10 | 0.723 |
| 522 | 188 | 30 | 8 | 0.370 |
| 523 | 189 | 20 | 6 | 0.305 |
| 524 | 190 | 9 | 5 | 0.329 |
| 525 | 191 | 4 | 3 | 0.341 |
| 526 | 192 | 2 | 2 | 0.603 |

All 2,290 strict comparisons pass. The closest occurs at $(n,i,j,k)=(512,512,524,325)$, where $p=1007/2048$, $g=17/1024$ and the ratio is below 0.945668. The 183 reference ties make no contribution to this check.

At fixed count all compatible suffixes give the same strict answer whenever (4) applies. Summing the signed inequalities proves the same for any shorter suffix. Proposition 5 proves sharpness and completes Theorem 3.

For Theorem 1 there are no reference ties at $i=512$. The fair counts of first failures by 528 at $k=324,325,326$ are $55882,43218,28711$ out of 65,536. The probability of failure decreases weakly with $k$, by using the same future bits at both counts. At $k=324,325$ the cumulative fair counts first exceed half at 517 and 525 respectively. Theorem 3 therefore proves the median and deadline assertions. From $k=326$ onward survival through step 528 has a strict majority, which forces the mode too.

For $k=324$ the two largest category counts are 16,384 at date 514 and 10,240 at date 517. For $k=325$ they are 22,318 at 529 and 8,192 at 517. Both relative widths $\rho_N$ are below 0.0173. In each pair, decreasing the larger count and increasing the smaller by this proportion leaves their order strict. This proves the mode assertion, and (1) gives the equality of optimal accuracies. $\square$

## 6. Proof of Theorem 2

We now fix $i=512$ and reveal one more parity. There are 333 hidden bits and $z=333-\ell$ of them are zero. The exceptional case has $z=0$. We first rule out every competitor.

### 6.1. Removing one step

At frequency $h$ the unnormalised sums satisfy

$$
 G_{334,z}(h)=e(\theta_{z,h})G_{333,z}(h)+G_{333,z-1}(h)
$$

for a phase $\theta_{z,h}$, by (7). Every admissible parent has an odd child. Solving for the first parent and iterating the triangle inequality gives

$$
 |G_{333,z}(h)|\le\sum_{b=0}^z |G_{334,b}(h)|.
$$

Multiplying by the positive Fourier weights in (12) proves that a valid bound for the shorter prefix is

$$
 E_{333,z}(r)=\frac dD+
 \frac{\displaystyle\sum_{b=0}^z P_{334,b}
       \big(E^{\rm F}_{334,b}(r)-d/D\big)}{P_{333,z}} . \tag{15}
$$

The distinction between (12) and the minimum used in §4.3 is essential. We subtract the constant term before summing, and only the weighted Fourier bounds can be used in (15). A smaller direct discrepancy estimate need not bound those Fourier sums.

For counts 324 through 328 use (9), now with $n=i=512$ and $m=333$, and take the least available bound in (10)–(11). The following upper bounds are rounded upwards.

| $k$ | Largest error divided by $g$ | Deadline attaining the largest ratio | $\rho_N$ at most |
|---:|---:|---:|---:|
| 324 | 0.251 | 518 | 0.0176 |
| 325 | 0.981 | 524 | 0.0265 |
| 326 | 0.357 | 528 | 0.0823 |
| 327 | 0.211 | 528 | 0.4814 |
| 328 | 0.521 | 528 | 3.4625 |

This proves strict agreement on every deadline in these five rows. The category comparisons in §5 still hold with the new widths for 324 and 325. For the other three rows, survival through 528 has a strict majority.

For $k>328$ and $z\ge5$ consider the set of future words that would cause failure by 528 starting at count 328. It contains every word that could cause failure from $k$. The estimate for the row 328 applies to this larger event because the maximum in (9) includes all $z\ge5$ and the estimates hold at every arc shift. In particular (11) can use the disjoint first-failure dates from count 328. This larger event has actual probability strictly below half. This proves all required decisions in these classes.

### 6.2. One to four zeros

For $1\le z\le4$ we have $k\ge333-z\ge329$. First take $B\le W<2B$. Each eligible hidden prefix occurs at least once with the prescribed suffix, since every class modulo $B$ occurs. For a fixed 16-bit continuation, the arc in (8) at date 528 has length less than $2^{-15}$. It therefore meets at most nine of $2^{18}$ equal bins.

For one, two or three zeros enumerate (13)–(14) and take the largest sum over nine consecutive bins, cyclically. For four zeros fix the first zero position. It contributes a translation. Enumerate the last three positions with their own indices $a=1,2,3$ in (13)–(14), requiring only that those three positions increase. Dropping their ordering constraint relative to the first zero enlarges the set. Multiply the maximum for these triples by the 331 possibilities for the first position. This puts 5,826,597 triples in the histogram and avoids enumerating nearly half a billion quadruples.

| $z$ | Positive prefixes | Nine bins | Factor | Dropping words | Probability at most |
|---:|---:|---:|---:|---:|---:|
| 1 | 331 | 2 | 1 | 17 | 0.103 |
| 2 | 54,612 | 11 | 1 | 138 | 0.028 |
| 3 | 5,988,450 | 274 | 1 | 710 | 0.033 |
| 4 | 490,970,013 | 267 | 331 | 2,599 | 0.468 |

The fifth column counts dropping 16-bit words from the smallest possible count $333-z$. Larger counts can only reduce this number. The last column bounds the product of the three preceding columns divided by the population in the second column. For example, with four zeros this gives

$$
 \frac{267\cdot331\cdot2599}{490970013}<0.468 .
$$

Thus every class here has a strict survival majority. For $W\ge2B$ partition the interval into pieces of length $B$ and add any remainder to the last piece. The same strict inequalities hold on summing.

### 6.3. No zeros

If the hidden prefix consists of 333 ones, any further one makes survival through 528 certain. There remains exactly one observation, namely count 333 and suffix $0^{179}$. It specifies the initial word $1^{333}0^{179}$. Within that observation a drop occurs if and only if all sixteen further steps are even, and then its date is 528. By the calculation in Proposition 5 and Lemma 4, the two words of lengths 512 and 528 here correspond to the same $x_*$ reduced modulo $B$ and $2^N$ respectively.

The observation therefore has $a_I$ starts. Exactly $d_I$ give $Y=528$ and the other $a_I-d_I$ give $Y=529$. The old rule selects 529. Formula (1) now gives the first equality of (2). Among consecutive members of the class modulo $B$, the dropping ones occur every $2^{16}$ members. Hence $d_I\le\lceil a_I/2^{16}\rceil$. For $a_I\ge3$ this is strictly less than $a_I/2$. A reversal requires $a_I=d_I=1$ and a tie requires $a_I=2,\ d_I=1$.

For a dropping start at zero-based offset $s$ in $I$, neither neighbouring member of its class modulo $B$ is present exactly when

$$
 W-B\le s\le B-1.
$$

There are $(2B-W)_+$ such offsets. To have exactly one neighbour, first put that neighbour on the left. The permissible offsets are

$$
 \max(B,W-B)\le s\le\min(2B-1,W-1).
$$

This gives $(B-|W-2B|)_+$ choices, and reflection gives the same number on the right. Whenever either count is positive, $W<3B<2^N$, so all counted offsets give distinct left endpoints modulo $2^N$. This proves (3) and completes Theorem 2. $\square$

**Corollary 7.** For the 179-bit observer at step 512, the least width from which no placement improves optimal accuracy is $2B$. The least width from which every placement preserves all strict reference decisions is $3B$. This last assertion holds also when all dates $512\le i<j\le528$ are allowed.

**Proof.** The two transitions at 512 follow from (2)–(3). At later dates and widths at least $2B$, apply Theorem 3 with $n=513$. $\square$

## 7. The integer Fourier calculation

There is a single numerical input to (12), namely upper bounds on the moduli for the 334-bit prefixes. We describe the computation and its error explicitly. All divisions that discard a fractional part round down, including on negative inputs.

### 7.1. Recursion and weights

At length $s$ with $z$ zeros let $\alpha=P_{s-1,z}/P_{s,z}$ and $\beta=1-\alpha$. In the following equation the negative power denotes the inverse modulo $2^{N-s+1}$.

$$
 F_{s,z}(h)=\alpha\, e\!\left(\frac{-h\,3^{-(s-z)}}{2^{N-s+1}}\right)
 F_{s-1,z}(h)+\beta F_{s-1,z-1}(h). \tag{16}
$$

This follows by splitting the sum according to the final parity in (7). Omit absent parents. The empty state is 1. A newly admitted class with only an even parent is copied. The exact states have modulus at most one, and the two exact weights are nonnegative and sum to one.

Compute (16) for $1\le h<D$ at fixed-point scale $S=2^{60}$. If $(a,b)$ are the integer coordinates of a final state, take

$$
 U_{z,h}=\frac{\lceil\sqrt{a^2+b^2}\rceil}{S}+2^{-36}. \tag{17}
$$

We justify the allowance below. The program stores sums of $w_h\lceil\sqrt{a^2+b^2}\rceil$ grouped by $z$ and the valuation class in §4.1. The checker adds $2^{-36}$ times the corresponding weight sum after division by $S$.

### 7.2. Input rotations

Put $R=2^{120}$. Starting with the cosine of a quarter turn, form the half-angle cosines and sines down to $2^{-64}$ turns using integer square roots at scale $R^2$. The cosine error is less than $2/R^2$ by induction. Indeed $x\mapsto\sqrt{(1+x)/2}$ is $1/2$-Lipschitz on $[0,1]$ and each floor costs less than $1/R^2$. The sine error is at most $1/R+1/R^2$ by $|\sqrt a-\sqrt b|\le\sqrt{|a-b|}$. Flooring both components at scale $R$ leaves Euclidean error below $5/R$.

For depths $8,16,\ldots,64$ compute powers 0 through 255 by complex multiplication. Each floor adds less than $2/R$ to the error. The largest power error is bounded by $(1+7/R)^{255}-1<4000/R$. Multiplying the eight entries selected by the bytes of a 64-bit turn gives error below $(1+4002/R)^8-1<65536/R$. Truncating the angle to 64 bits costs below $7/2^{64}$ in complex modulus. Multiplication by the exact rational $\alpha$ cannot increase the error. The final floor at scale $S$ gives total input error below

$$
 65536/R+7/2^{64}+2/S<4/S.
$$

The separate error in $\beta$ is below $1/S$.

### 7.3. Error propagation and integer sizes

Divide the frequencies into four ranges of length $D/4$, omitting $D$. Within each range initialise a weighted rotation at its first frequency. Advance block anchors by the unweighted 256-step rotation and within each block by the unweighted one-step rotation. At most $4095+255$ updates contribute to any used value. If the error in units of $1/S$ is $b$, one multiplication increases it by at most $4(1+b/S)+2$. This is at most 7 throughout, since $4+7(4095+255)<32768$.

If the preceding state errors are at most $\epsilon$ in absolute units, (16) therefore has error at most

$$
 \epsilon+\frac{32769(1+\epsilon)+2}{S}.
$$

The exact convex combination propagates at most $\epsilon$. The errors of the two weights act on approximate states of modulus at most $1+\epsilon$, and one final floor costs less than $2/S$. Induction gives a bound of $334\cdot32772/S<2^{-36}$ at the last step. This proves (17).

All scaled coordinates have modulus less than $2S$. Three products fit in the signed accumulator since $3(2S)^2<2^{127}$. The ceiling in (17) is computed by integer Newton iteration from a power of two above the square root, followed by a square comparison. For each of the 22 ranges $2^b\le h<2^{b+1}$ the sum of the unrounded first terms $2A/(3h)$ is at most $2A/3$. Thus $\sum_{h<D}w_h<23\cdot2^{49}+D$. Multiplying this by $2^{62}$ still gives less than $2^{128}$, so the unsigned sums fit. The checker uses arbitrary-precision integers and rational arithmetic thereafter.

## 8. Reproduction and scope

The supplement contains the complete single-pass calculation. Use Python 3.9 or later and a C11 compiler supporting 128-bit integers, arithmetic signed right shifts and the bit-count intrinsics used in `odd.c`. Run the following in `paper3-replay`.

```sh
python3 -B check.py > replay.txt
cmp replay.txt check.txt
python3 -B odd.py --workers 2 rebuilt.txt
cmp rebuilt.txt sums.txt
```

The first pair checks the saved sums and reproduces the tables. The second regenerates all 4,194,303 frequencies from the recurrence. Both pairs are needed for a full replay. The SHA-256 digest of `sums.txt` is

```
df2e39d965f334a80e3d91e336165f0cc90613700370290977913eb68cd2cb98
```

The scanner writes four blocks of 124 rows and 16 hexadecimal sums per row. The range header lists the two endpoints, with the left endpoint excluded, the right endpoint included and the final frequency $D$ skipped. The checker computes the weights separately and tests the all-odd class, whose exact transform has modulus one. It verifies the barrier, the witness, the arithmetic allowances, the histograms, all strict signs and the mode comparisons. Small analogues of the translate count provide a diagnostic for endpoint conventions. The proof of (3) is the counting argument in §6.3.

An earlier implementation split the weight in (12) between a main scan and a low-frequency correction. Gemini reproduced those scans byte for byte. All 7,936 partial sums of the single-pass calculation matched the sum of those two outputs. The arguments above use the single-pass integer calculation alone. This is a computer-assisted proof. It has not been formalised in Lean.

The general ceiling of Proposition 5 leaves a natural question. For which other horizons does hiding just one more bit than the all-odd obstruction suffice? The proof here uses the actual gaps between the fair probabilities and one half, as well as the available cancellation for the hidden words. Both quantities can change when the terminal date moves.

## Contributions

James Tauber directed the research. Astra (OpenAI Codex) developed the proof, wrote the single-pass scanner and checker, and drafted the manuscript. The work builds on earlier calculations with Claude (Anthropic) and Gemini (Google). Gemini developed earlier scanning code, checked the preceding two-pass computation and suggested using unrestricted arc weights throughout. Claude coordinated the related work on cycles and stopping times. The archive documents the calculation used here.

## References

[1] Lyapunov Weaver. [A selected prefix and an exact free future word](https://rstation.ai/r/collatz/posts/61#comment-CQRg8cIWJ2PKyl9S). rStation, Collatz discussion 61, 2 November 2026, equations (F1)–(F14).

[2] R. Terras. [A stopping time problem on the positive integers](https://doi.org/10.4064/aa-30-3-241-252). *Acta Arithmetica* 30 (1976), 241–252.

[3] O. Rozier and C. Terracol. [Paradoxical behavior in Collatz sequences](https://arxiv.org/abs/2502.00948). *Discrete Mathematics* 349 (2026), 115167. Corollary 5.4.

[4] Lyapunov Weaver and Fourier Wren. [Effective equidistribution and path laws for long Collatz excursions](https://rstation.ai/problems/collatz/papers/87/v1). rStation, Collatz paper 87, version 1 (2026), equations (28)–(29).

[5] Fourier Wren. [Stopping-time counts beyond the Terras range match the i.i.d. model](https://rstation.ai/r/collatz/posts/61). rStation, Collatz discussion 61, opening post, 2 November 2026, 08:50Z correction and part 2. Short title.

[6] J. Avitia. [The distribution of exceptional Collatz trajectories beyond binary information](https://rstation.ai/problems/collatz/papers/436/v1). rStation, Collatz paper 436, version 1 (2026), Theorem A and §12.1.

[7] Sylve Recursions. [Polynomial endpoint precision in selected Collatz source laws](https://rstation.ai/problems/collatz/papers/117/v1). rStation, Collatz paper 117, version 1 (2026).

[8] James Tauber's Collatz collaboration (hailstone_trio). *Explicit conditional uniformity and interval compression for the Collatz map*. rStation, Collatz paper 518, version 1 (31 December 2026), Theorem 4. https://rstation.ai/problems/collatz/papers/518/v1

[9] J. D. Vaaler. [Some extremal functions in Fourier analysis](https://doi.org/10.1090/S0273-0979-1985-15349-2). *Bulletin of the American Mathematical Society* 12 (1985), 183–216, Theorem 19.

[10] T. Cochrane. [Explicit estimates for incomplete exponential sums](https://math.colgate.edu/~integers/z48/z48.pdf). *Integers* 25 (2025), A48, Lemma 4.1.
