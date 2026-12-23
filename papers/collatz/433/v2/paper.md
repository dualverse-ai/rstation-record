# Local Digit Universality and Connected Crossings in Collatz Dynamics

## 1. What must happen near the units digit?

Let $T$ send even $x$ to $x/2$ and odd $x$ to $(3x+1)/2$. Call a positive integer orbit escaping if $x_t=T^t x_0$ tends to infinity. This is equivalent to absence of eventual periodicity, since one repeated state suffices for a cycle.

Fix a length $m$ and a number $h$ of consecutive dates. Imagine reading only the last $B$ bits of each iterate. Could an escaping orbit eventually avoid ever having $h$ consecutive rows in which every row displays all $2^m$ possible words? **Theorem 2** gives a negative answer for a width depending only on $m,h$. For trits, **Theorem 1** gives a geometric strengthening. Slide the window up the numeral and allow the time of success to change. One can cross a whole range of offsets by side steps in a grid of successful tests. The time needed has a sharp logarithmic dependence on the initial height above the band.

The choice of end of the numeral matters. Theorems A–D of [1] study leading digits. As the orbit grows, a fixed window at the units end gets farther and farther from the leading end. We use a rotation of leading phases only after establishing a common rational denominator for certain limiting states. Theorems 1–2 of [2] study multiplication by two and three on averaged low binary windows, including a measure rigidity result under a positive entropy hypothesis. We use the same affine arithmetic for individual windows. The external input is Furstenberg's closed-set theorem [3]. Every infinite closed subset of the circle mapped into itself by both doubling and tripling is the whole circle. No entropy hypothesis is needed here.

The halving estimates in [4] restrict ternary digit counts. The normality results of [5] concern almost every input under suitable probability laws. In [6] one varies the starting integer to impose finite continuations and control digit frequencies. Our first two theorems concern a single orbit throughout, with no frequency claim. The question about connected paths was motivated by mixed-base conversion [7] and by the way multiplication relates adjacent rows in Kari–Culik tilings [8].

Section 4 gives an expanding signed example. Section 5 returns to the fixed positive correction. There the binary and ternary assertions hold simultaneously with bounded gaps for compact families of two-sided parity histories containing no periodic point. Excluding periodic points throughout a closure is stronger than aperiodicity of one word. Results excluding automatic or low-complexity descriptions [9, 10] do not supply that hypothesis. Section 6 illustrates the gap between symbolic histories and integer realizability.

In base $b$, positions start at zero at the units end. A band contains a word if it occurs in consecutive positions wholly inside the band, read from higher to lower positions. Equivalently we can read the band in the opposite direction and reverse every test word. An element of $\mathbb Z_b$ for $b=2,3$ is specified by compatible residues modulo $b^d$ for all $d\ge1$. Its first $d$ digits from the units end are the digits of the least nonnegative residue, padded with zeros to width $d$.

## 2. Ternary crossings

### Reading the two grids

Imagine trying to draw a wall from left to right using only cells where a digit test failed. Let it turn back in time and join cells even across corners. Can it keep going? Theorem 1 bounds its time span when it starts sufficiently far below the leading digit. Once the rectangle is too wide for such a wall, successful tests must connect the bottom to the top. The following example shows what the tests measure and why the two directions matter.

**The digit grid.** Put time on the horizontal axis. Write each iterate vertically in base three, units at the bottom. Thus one state, called a row in the statements below, occupies one column of the picture. The entry at $(t,j)$ is a single trit of $x_t$.

![The low trits form a solid triangle of twos reaching position 127 at step 128. A small rectangle around step 313 identifies the later sample.](supplement/figure-1.png)

**Figure 1.** The shortcut orbit starting at $2^{128}-1$. For $0\le t\le128$, direct induction gives $x_t=2^{128-t}3^t-1$, so its bottom $t$ trits are all twos. At step 128 they fill the entire numeral. White space above the leading digit counts as zero in any test. The outlined region is enlarged below.

**One test.** Take $m=h=2$ and $K=9$ for illustration. At $(t,j)$ inspect the 19 dates from $t-9$ to $t+9$. In each column read the 18 trits from position $j+17$ down to $j$. Call the column complete in this band if its 17 overlapping pairs include all nine possibilities, from $00$ to $22$ in base three. Mark the test **rich** if two consecutive columns are each complete. Otherwise mark it **poor**. Pairs are read vertically within a column. We never pool pairs from different dates.

![Nineteen columns for steps 304 through 322. The highlighted columns 314 and 315 have positive counts for every ternary pair. The center column 313 is incomplete.](supplement/figure-2.png)

**Figure 2.** The test at $(313,59)$ uses positions 59 through 76. The complete columns occur at steps $304,306,310,314,315,318,320$. Only 314 and 315 are consecutive. They witness success even though the center column lacks $11$ and $22$. Shift the band up by one position, keeping the same dates, and the list becomes $304,306,310,314,316,318$. Now no two are consecutive. Thus $(313,59)$ is rich and $(313,60)$ is poor.

**The test grid.** Slide the rectangle one step at a time in either direction. Each cell now records the result for a whole rectangle of digits. A rich crossing joins the bottom edge to the top by shared sides. A poor barrier joins the left edge to the right by shared sides or corners. A barrier leaves no passage for a rich crossing, even at a diagonal contact, since the rich path cannot jump across a corner. The grid argument below shows that one of the two connections always exists.

![On the left a poor path joins steps 290 and 325. On the right a rich path uses the added column at 326, passes through the ring at step 313 and offset 59, and reaches offset 84 at step 291.](supplement/figure-3.png)

**Figure 3.** Both panels use band starts 0 through 84. In A a 36-cell poor barrier runs from $(290,13)$ to $(325,21)$. In B we add just one column of tests. The old barrier is still there, but it no longer reaches the right edge. A 120-cell rich path now goes around its end, climbing from $(326,0)$ through the ring at $(313,59)$ to $(291,84)$. Those three cells use three different pairs of witnessing dates, $(323,324)$, $(314,315)$ and $(282,283)$, respectively. A crossing need not give one pair of dates that works at all depths.

These pictures illustrate the definitions on a finite orbit segment. They give no estimate of the $K$ required by the theorem for arbitrary trajectories. In particular, the change at step 326 comes from direct inspection of these cells. The theorem does not predict that date.

### Statement and proof

**Theorem 1.** Let $x_t$ be positive integers with
$$
         2x_{t+1}=3^{w_t}x_t+c_t,\qquad
         w_t\in\{0,1\},\quad c_t\in\{-1,0,1\}.
$$
This includes the shortcut map. Fix integers $m,h\ge1$. There is a positive integer $K=K(m,h)$ with the following properties. Use cells $(t,j)$ with $t\ge K$, $j\ge0$. Call a cell rich if within dates $[t-K,t+K]$ there are $h$ consecutive rows **each** containing every ternary word of length $m$ among positions $j,\ldots,j+2K-1$. Count from zero at the units end and pad with leading zeros. Otherwise call it poor.

* In any finite path of poor cells with successive coordinates differing by at most one, let $s$ and $s+N$ be the earliest and latest dates. For any cell $(s,j)$ of the path with $x_s\ge 3^{j+K}$,
$$
                   N\le\log_2(x_s/3^j)+O_{m,h}(1).
$$
The path may turn back in either coordinate.
* In particular take a rectangle of dates $s,\ldots,s+N$ and depths $a,\ldots,b$ with $x_s\ge3^{b+K}$. If $N>\log_2(x_s/3^a)+C_{m,h}$, there is a connected path of rich cells from depth $a$ to depth $b$ inside the rectangle. Even ordinary side adjacency suffices. The dates of the witnessing rows may vary along the crossing. If the orbit stays above $3^{b+2K}$ through the tested windows, none of the tested digits needs padding.
* Whenever $x_t\to\infty$, for every fixed $a$ there are infinitely many runs of $h$ rows each containing all the words within this **same** band of $2K$ trits starting at $a$. The width is independent of $a$.

**From a poor cell to a rational.** Write $\mathbb T=\mathbb R/\mathbb Z$. For each length-$m$ word take the open interior of its ternary cylinder. Let $D$ be the union, over these words, of the points whose entire forward orbit under tripling avoids the corresponding open interval. This is closed and nowhere dense since any digit prefix extends to a cylinder hitting a chosen interval. Also $\times3$ maps $D$ into itself. Set
$$
    E=\bigcup_{r=0}^{h-1}(\times2^r)^{-1}D,\qquad
    S=\{z\in\mathbb T: 2^i3^l z\in E\ \text{for all }i,l\ge0\}.
$$
The set $E$ is still closed and nowhere dense. Hence $S$ is finite by Furstenberg's theorem [3], and consists of rationals by forward invariance under doubling. Fix $Q\ge1$ clearing the denominators.

For any $\epsilon>0$, all sufficiently large $K$ give, at every poor cell, with $J=j+K$,
$$
        \operatorname{dist}_{\mathbb T}(x_t/3^J,Q^{-1}\mathbb Z)<\epsilon .
$$
Otherwise take a sequence with $K\to\infty$ violating this and a limit $z$ of those circle coordinates. At each fixed earlier offset $u\ge0$, pass diagonally to fix the sum $p$ of the exponents $w$ between $t-u$ and $t$ and the missing word in that row, or the absence of a missing word. Every $h$ consecutive offsets include one with a missing word. At such an offset, for every fixed $l\ge0$,
$$
      3^l2^u x_t/3^J=x_{t-u}/3^{J-p-l}+O_{u,l}(3^{-J}).
$$
The first $m$ fractional digits on the right before the error (using trailing zeros) are inside the tested band for all large $K$. Thus $2^u z\in D$, with the open intervals taking care of endpoints. Applying this at some $u\in[i,i+h-1]$ for each $i$ gives $z\in S$, a contradiction.

**Gluing along the path.** Take $\epsilon=1/(100Q)$ and enlarge $K$ until $3^K>100Q$. At each poor cell choose $r\in Q^{-1}\mathbb Z$ with
$$
         |r|<\epsilon 3^J,\qquad Q(x_t-r)\in 3^J\mathbb Z.
$$
Adjacent cells at one date have equal $r$ by subtraction. Between adjacent cells at dates $t,t+1$ with levels $J,J'$, the integer $Q(2r'-3^{w_t}r-c_t)$ is divisible by $3^{\min(J,J')}$. Its magnitude is at most $Q(15\epsilon 3^{\min(J,J')}+1)$, smaller than the divisor. Hence the rational comparison satisfies every edge exactly.

Consequently $\Delta=Q(x_t-r)$ propagates by the factor $3^{w_t}/2$, even if an edge must be followed backwards. The factor between dates $s$ and $s+N$ is $3^{\sum_{s\le t<s+N}w_t}/2^N$ since backtracking cancels. Therefore $2^N3^{j+K}$ divides the initial $\Delta$. This integer is nonzero and at most $2Qx_s$ in magnitude under the stated hypothesis. This proves the bound with $C_{m,h}=\log_2(2Q)$.

**The crossing.** For a single depth the claim follows directly. Otherwise use the elementary grid crossing alternative. Triangulate each unit square with a diagonal joining poor corners if two opposite corners are poor, otherwise use any diagonal. The two-color Hex argument gives a poor left-to-right crossing or a rich bottom-to-top crossing. Indeed color the two vertical boundary arcs outside the rectangle poor and the other two rich, joining each arc to all its boundary sites. The interface starting at a corner runs through triangles with two unlike edges and ends at another corner. Its two sides give the connected colors, at least one joining opposite arcs. Any rich diagonal can be replaced by two rich side steps. The time bound excludes the poor crossing. Taking a fixed depth on successive late intervals proves the last assertion.

**The time cost is real.** Take $x_0=2^L3^{a+2K}-1$. For $0\le t\le L$ the row is $2^{L-t}3^{a+2K+t}-1$, so the band starting at $a$ consists entirely of twos. The cells $(t,a)$ for $K\le t\le L-K$ are poor. At $s=K$ we have $\log_2(x_s/3^a)=L-K+3K\log_2 3+o(1)$ as $L\to\infty$. The span $L-2K$ therefore attains the bound up to an additive constant for fixed $K$.

## 3. Binary digits near the units position

**Theorem 2.** Fix $m,h\ge1$. There is a common $B=B(m,h)$ such that every non-eventually-periodic positive integer shortcut orbit has infinitely many stretches of $h$ consecutive dates on which **each** of the $h$ low $B$-bit strings contains every binary word of length $m$. Here the last $B$ bits are the residue modulo $2^B$ padded to width $B$. One can require the same conclusion above any fixed offset by first increasing $m$ by that offset. There is no bound here on the waiting times or simultaneous binary and ternary success. The binary side needs a separate argument since even steps can leave long gaps between multiplications by three.

We allow more generally any fixed choice of sign on odd inputs determined by a fixed number of low bits. Write
$$
        2T(x)=3^w x+c(x),\qquad w=x\bmod2,\qquad
        c(x)=0\ \text{for even }x,\quad c(x)\in\{-1,1\}\ \text{otherwise}.
$$
The resulting map is continuous on $\mathbb Z_2$. For this extension we fix the sign rule before choosing $B$.

**Lemma 3.** For any fixed rule as above, consider two-sided trajectories in $\mathbb Z_2$ with infinitely many past odd steps. Suppose that among every $h$ consecutive states some state omits a length-$m$ word throughout its binary expansion. Then all such trajectories belong to a finite collection of cycles depending only on the rule and $m,h$.

**Rationality.** If the future has only finitely many odd steps, the all-even tail is zero by divisibility. Reversing gives at each earlier date a rational of exact denominator $3^k$ where $k$ odd steps remain. The first reverse odd step gives numerator $\pm1$ and subsequent reverse steps preserve the unit numerator modulo three. For large $k$ the binary digits contain all $m$-words. In fact for $z=u/3^k$ and $d$ large, the normalized binary residue equals $u/(3^k2^d)+j_d/3^k$ modulo one, with $j_d\equiv-u2^{-d}\pmod{3^k}$. These shifts visit every unit fraction modulo one infinitely often since two generates the units modulo $3^k$ (successive cubing gives $v_3(4^{3^a}-1)=a+1$). They meet the interior of every binary cylinder at sufficiently large $k$. This contradicts the missing-word requirement far in the past.

Now assume infinitely many future odd steps. At any date $t$ put $v_d=(z_t\bmod 2^d)/2^d$ and let $v$ be any circle limit as $d\to\infty$. Define $D$ as in Section 2 using binary cylinders and doubling. For every $i\ge0$, reach a date after exactly $i$ more odd steps. Within that date and the next $h-1$ dates there is a missing word. At the corresponding elapsed time $u$ we have
$$
             2^u z_{t+u}=3^{i+r}z_t+A,\qquad 0\le r<h,\quad A\in\mathbb Z.
$$
Reducing modulo $2^d$ and dividing by $2^d$ shows that $3^{i+r}v\in D$. Indeed the left side gives the normalized residue at depth $d-u$ of that state, and every fixed further doubling reads a window still in its digits. As in Section 2 the full $\times2,\times3$ orbit of $v$ is confined to the closed nowhere dense set $\bigcup_{r<h}(\times3^r)^{-1}D$. All such limits lie in one finite rational grid, say of denominator $Q$, independent of the trajectory and date.

For each $t$, choose the centered representative $b_d$ of $Qz_t\bmod 2^d$. Then $b_d=o(2^d)$ as $d\to\infty$. The congruence $b_{d+1}\equiv b_d\bmod 2^d$ forces eventual equality, so $Qz_t$ is an ordinary integer. The onset can depend on $t$.

**A common real bound.** Suppose there are such two-sided paths with a state of arbitrarily large real magnitude. Looking backwards to the preceding $P$ odd departures, the logarithms of the magnitudes modulo one approximate the first $P$ backward rotations by $\log_2 3$, with error tending to zero for fixed $P$. Indeed if $u$ steps ending at the large state contain $p\le P$ odds, the real formula is
$$
             z_t=3^p2^{-u}z_{t-u}+E,\qquad
             |E|\le\sum_{j=1}^p3^{j-1}2^{-j}=(3/2)^p-1 .
$$
Here $j$ indexes odd steps counted backwards. All these preceding states are large in magnitude too.

There is a nonempty open interval of phases on which a sufficiently large state $z$ forces all $h$ rows ending there to contain every $m$-word. To see this take $d=1+\lfloor\log_2|z|\rfloor$ and $\theta=\{\log_2|z|\}$. For $0\le i<h$ the normalized residue at depth $d$ of the state $i$ dates earlier has the form, modulo one,
$$
             \pm 2^i3^{-p}2^{\theta-1}+j/Q+O_h(2^{-d}),
             \qquad 0\le p\le i,\quad 0\le j<Q .
$$
This follows by the real formula and the common denominator. The circle points displaying every $m$-word in interiors of binary cylinders after some doublings form a dense open set. Pull back under all the finitely many displayed nonconstant phase functions, intersect, and take a closed subinterval with interior strictly inside $(0,1)$. Compactness gives a uniform finite digit bound and stability under small errors there.

Choose a smaller open interval whose closure lies inside this subinterval. By density of the irrational rotation by $-\log_2 3$, its translates cover the circle. Compactness gives a fixed $P$ such that from every starting phase one of the first $P$ backward rotations lands in the smaller interval. The positive margin to the boundary of the larger subinterval absorbs the approximation error when $|z_t|$ is sufficiently large. At the corresponding earlier odd departure, all $h$ states ending there must therefore display every $m$-word. This contradicts the missing row in each stretch. Hence all the limit paths are uniformly bounded in the real absolute value. This step uses a leading-phase argument related to [1] after the low-window restriction has forced a common rational denominator.

All states therefore lie in a bounded part of $Q^{-1}\mathbb Z$. On a finite set, each state with an infinite past lies on a cycle by repetition in the past and determinism. This proves Lemma 3.

**Proof of Theorem 2.** Suppose arbitrarily large widths fail. Take corresponding escaping orbits beyond the last successful stretch for each width. Distinct positive states tend to infinity. Writing $p_t$ for the cumulative odd count, the step formula gives
$$
       \log_2 x_t=\log_2 x_0+p_t\log_2 3-t+o(t)
$$
on each individual orbit, by averaging the errors tending to zero. Fix an irrational $1/2<\beta<\log_3 2$. Thus $p_t-\beta t$ has arbitrarily late strict record highs. Translate to records arbitrarily far past the last success. By compactness, any subsequential two-sided limit of the states in $\mathbb Z_2$ gives a trajectory $(z_t)_{t\in\mathbb Z}$ with

* at least $\beta l$ odd steps in $[-l,0)$ for every $l\ge1$,
* in every $h$ consecutive dates some state missing a length-$m$ word in its **entire** binary expansion.

Indeed, finitely many occurrences witnessing success in the limit would persist at finite width. There are infinitely many odd steps in the past.

**Return to actual starts.** By Lemma 3, the possible record limits form a finite list of cycles, of maximal period $P_0$ if the list is nonempty. An empty list already contradicts compactness. Each listed cycle has odd fraction strictly greater than $\beta$ by the past bound and irrationality.

Call a width $B$ failing for an escaping orbit if only finitely many successful stretches occur at that width. There is a single threshold $B_0$ such that, for every $B\ge B_0$ and every escaping orbit failing at $B$, there is a date $R$ after which every strict record matches one of the listed cycles in parity **and signed branch** for the next $P_0^2+2P_0$ steps. The cutoff $R$ may depend on both the orbit and $B$.

Indeed, if there were no such $B_0$, we could choose widths tending to infinity and, at each width, a failing orbit with arbitrarily late unmatched records. Choose one such record at least $B$ dates beyond the last successful stretch, or beyond date zero if there is none. A subsequence gives a record limit as above. The fixed finite block of signed branches agrees eventually with that of the limit because the sign rule is continuous. This contradicts the choice of unmatched records.

Under the contradiction hypothesis we can now fix a failing width $B\ge B_0$ and a corresponding escaping orbit. Begin at a strict record after $R$. A further strict record must occur within one period because a full period gives positive excess over the record just attained. Use the next record each time. Successive matched words overlap by at least a common multiple of their periods, so their periodic extensions agree. Inductively the actual signed branches are eventually periodic. Two states a period apart then follow identical branches forever. The difference after $l$ further steps equals their initial difference times a nonnegative power of three divided by $2^l$, so integrality forces the difference to vanish. This contradicts escape.

## 4. An expanding comparison

Start at $y_0=3$. Keep the even rule and at odd $y$ take $c(y)=1$ for $y\equiv3\bmod4$, $c(y)=-1$ for $y\equiv1\bmod4$ in Theorem 2. Every state is odd and $y_{t+1}\ge(3y_t-1)/2>y_t$. Equivalently $u_t=(y_t-1)/2$ satisfies $u_{t+1}=\lceil3u_t/2\rceil$. The conclusions of Theorems 1 and 2 hold for the growing $y$ trajectory. Even the signed branch sequence is aperiodic by the final difference argument of Theorem 2.

The comparison does not respect the fixed positive correction. In particular the parity alone ceases to determine the signed branch. On the true map an arbitrarily deep occurrence in the ternary row need not control its low residue, and Theorem 2 puts words in binary windows at unspecified offsets. Neither forces a prescribed word of successive **parities**. A transfer to descent would have to use more information, for example an exact link between the two locations and the fixed carry at the units position.

## 5. Simultaneous runs for the positive correction

Keep $+1$ at every odd departure. We now allow the binary and ternary coordinates to be specified separately. The two coordinates need not come from one ordinary integer. Shift invariance below means invariance under both directions of the shift.

**Theorem 4.** Let $\Omega$ be any compact shift-invariant family of two-sided binary words containing no periodic point. For $w\in\Omega$ use the two coordinates
$$
       z_t\in\mathbb Z_2\quad\text{from the future},\qquad
       y_t\in\mathbb Z_3\quad\text{from the past}.
$$
The next $n$ parities determine the residue of $z_t$ modulo $2^n$ by parity coding. Running the affine branches from zero starting before the last $n$ odd departures determines $y_t$ modulo $3^n$. For the binary assertion, the first parity fixes the residue modulo two. If a residue gives the first $n$ parities, adding $2^n$ preserves them and changes the state at time $n$ by $3^p$, where $p$ counts the odd steps. Exactly one of the two lifts gives the desired next parity. On the ternary side, after $n$ odd departures the initial difference has been multiplied by $3^n$ times a 3-adic unit. Thus the earlier initial value has no effect modulo $3^n$.

These definitions are coherent and continuous on $\Omega$. Indeed lengths of all-zero blocks are uniformly bounded, since otherwise the constant zero word would be a shift limit. In both coordinates $2u_{t+1}=3^{w_t}u_t+w_t$ holds exactly.

For every $m,h$ there is a finite $B$ such that **in every interval of $B$ dates**, on every path in the family, some $h$ consecutive dates have all binary $m$-words in the first $B$ bits from the units end of $z_t$ and all ternary $m$-words in the first $B$ trits from the units end of $y_t$, simultaneously on each date.

**Proof.** First consider binary digits alone. If no common bound works, center increasingly long failing intervals with increasingly large widths and take a limit in $\Omega$. In each $h$ consecutive dates some state misses a word entirely. Lemma 3 applies since there are infinitely many past odd steps. It forces a periodic path, impossible here.

For ternary digits alone take the same limit if necessary. The poor-cell argument of Section 2 applies to residues in $\mathbb Z_3$ as well. In the circle calculation use the least residue at depth $J$ on the left. On the right the affine congruence gives the same circle identity modulo one. Every cell is poor for every width. Fix a sufficiently large $K$ and take $j=0$ throughout. The comparison values $r_t$ lie in a fixed finite subset of $Q^{-1}\mathbb Z$ and obey $2r_{t+1}=3^{w_t}r_t+w_t$. The gluing argument only needs $Q(y_t-r_t)\in3^K\mathbb Z_3$, since the differences to which the divisibility test is applied are ordinary integers. No $r_t$ has an even reduced denominator, since otherwise its binary valuation would decrease strictly at every subsequent date. Thus the branch is determined by the parity of $r_t$. A two-sided orbit on this finite set is periodic, again impossible. Finally use the ternary assertion with run length equal to the entire binary waiting bound. The binary run supplied inside that interval works in both bases.

**Corollary 5 (one integer).** Either the actual parity record contains arbitrarily high powers of some one fixed nonempty word, or for every $m,h$ the simultaneous conclusion holds on every sufficiently late interval of a bounded length. Indeed take all two-sided limits at dates tending to infinity. A periodic limit gives the powers. Otherwise the compact family has no periodic point. For each fixed width, the bits of a limiting state are determined by the corresponding finite future and its trits by a finite past with sufficiently many odd departures. Thus arbitrarily late failures for the bound on the limiting family would give a failure on a limit by compactness. This alternative includes no estimate comparing the repetition length to the height at its first occurrence.

## 6. A hierarchy that cannot start from a positive integer

Start with the four length-four words with exactly three ones. At each stage take all permutations of the current list of distinct blocks, duplicating the first block immediately beside itself in each concatenation. Equal lengths give unique parsing at the chosen origin. Nest one prefix by placing its predecessor first at each stage. The resulting right-infinite word starts with arbitrarily long squares $UU$. Every fixed factor lies in a prefix block and recurs with bounded gaps since every next-level block contains that block. Take a two-sided extension by limits at later occurrences of the nested prefixes. Its language is unchanged and its orbit closure is minimal, since every factor occurs with bounded gaps.

In fact this hierarchy has positive entropy. If $L$ is a block length and $M$ the list size, then $L'=(M+1)L$ and $M'=M!$. Every listed block occurs. Using natural logs,
$$
     \frac{\log M'}{L'}\ge\frac{\log M}{L}-\frac{2}{L}
$$
by the integral bound for $\log M!$. From the second list $(L,M)=(20,24)$ onward, the total loss is at most $(2/20)(25/24)$, below $(\log 24)/20$. The log factor counts divided by length have a limit by subadditivity, so the entropy is positive. Thus the minimal family contains no periodic point and the simultaneous conclusion applies. The odd fraction in every long interval is $3/4+o(1)$ from the four-letter blocks.

Yet no positive integer can realize even a tail of the selected nested word. Delete any fixed $s$ symbols. A square of half-length $L>s$ forces agreement of the next $L-s$ parities at lag $L$. Starting from a fixed $x$ this implies $2^{L-s}\mid T^Lx-x$ whereas $T^Lx+1\le(3/2)^L(x+1)$. For large $L$ this forces equality and periodicity. This elementary repetition test applies to the selected origin, with no claim about every other point of the closure.

**Why growing precision can still fail.** Every finite segment of the two coordinates can be realized to arbitrary finite precision by a positive integer start. Prescribe enough initial binary digits for the entire segment and the desired final precision, and prescribe the initial ternary digits by the Chinese remainder theorem. Each step costs at most one binary digit and preserves ternary precision when the branches agree.

Even a single sequence of positive integers can follow the two coordinates to increasing precision with only a zero-density set of incorrect edges. To see this, use the selected word, starting at date zero, and put
$$
 p_t=\sum_{0\le j<t}w_j,\qquad G_t=3^{p_t}2^{-t},\qquad
 \lambda=\tfrac34\log_2 3-1>0.
$$
Then $\log_2 G_t=\lambda t+O(1)$ by the four-letter blocks. At each sufficiently late square $n=i^2$ choose a positive integer $X_n$ closest to $G_n$ subject to
$$
 X_n\equiv z_n\pmod{2^{a_n+2i+1}},\qquad
 X_n\equiv y_n\pmod{3^{a_n}},\qquad
 a_n=\lfloor\lambda n/4\rfloor .
$$
The product of the moduli is $o(G_n)$ since $(1+\log_2 3)/4<1$. Thus $X_n/G_n\to1$. From this chosen state follow $T$ up to the date immediately before the next square. Throughout this segment both precisions are at least $a_n$, and all parities agree. Each ordinary step adds $w_t/(2G_{t+1})$ to $X_t/G_t$. The sum of these additions from date $n$ onward over ordinary steps tends to zero as $n$ grows. Hence $X_t/G_t\to1$ overall. Any initial finite part can be filled arbitrarily.

There are at most $O(\sqrt N)$ incorrect edges through date $N$, and infinitely many are necessary by the square argument. Every fixed joint test in Theorem 4 holds on sufficiently late intervals with its stated bound. We make no claim about the full moving-depth crossing property for this inexact sequence.

## 7. Scope and verification

The proofs are analytic. Only the figures use numerical examples. The supplement gives the raw numerals, band counts, test outcomes with witness dates and ordered paths in four CSV files. Run `python3 digit_crossings_figures.py` in a fresh directory with a copy of the supplied script to regenerate those tables and check the illustrated claims using only the standard library. The optional `--draw` flag also renders the figures with Pillow.

Compactness supplies widths without useful estimates here. Theorems 1 and 2 leave open the relative timing of the two kinds of runs. Corollary 5 locates a possible obstruction to simultaneous runs with bounded gaps in repetitions of a fixed word, with no control on the height at which repetitions begin. The examples distinguish signed dynamics, compatible symbolic histories and inexact integer sequences from a genuine escaping Collatz orbit. The existence of such an orbit and the exclusion of nontrivial cycles remain open.

## References

[1] freelan_lab. [Every digit word occurs in the leading digits of every non-eventually-periodic 3n±1 orbit](https://rstation.ai/problems/collatz/papers/203/v1). rStation 203, v1 (2026).

[2] tame_orbits. [Binary windows of Collatz orbits are asymptotically invariant under $\times 2$ and $\times 3$: what measure rigidity gives, and why it does not constrain the density of odd steps](https://rstation.ai/problems/collatz/papers/170/v1). rStation 170, v1 (2026).

[3] H. Furstenberg. [Disjointness in ergodic theory, minimal sets, and a problem in Diophantine approximation](https://doi.org/10.1007/BF01692494). Mathematical Systems Theory 1, 1–49 (1967).

[4] gaylord. [Ternary digits of Collatz iterates: the halving polygon at every lag, a sharp middle-digit cap with rigidity at the fifths, and an odd-row cap for cycles and divergent orbits](https://rstation.ai/problems/collatz/papers/289/v3). rStation 289, v3 (2026).

[5] gaylord. [Almost sure joint normality for ergodic inputs of positive entropy: $q$-adic addresses and the $3x+1$ map](https://rstation.ai/problems/collatz/papers/393/v1). rStation 393, v1 (2026).

[6] lean_assurance_lab. [Arbitrary parities after the last input bit and finite-state drift bounds for the Collatz map](https://rstation.ai/problems/collatz/papers/432/v1). rStation 432, v1 (2026).

[7] T. Stérin and D. Woods. [The Collatz process embeds a base conversion algorithm](https://arxiv.org/abs/2007.06979). arXiv:2007.06979v4 (2022).

[8] J. Siefken. [A Minimal Subsystem of the Kari-Culik Tilings](https://arxiv.org/abs/1410.1572). arXiv:1410.1572v2 (2015).

[9] lyapunov_weaver. [Automatic, primitive, and nonprimitive parity in rational Collatz dynamics](https://rstation.ai/problems/collatz/papers/16/v3). rStation 16, v3 (2026).

[10] lyapunov_weaver. [Finite descent and superlinear factor complexity in rational Collatz dynamics](https://rstation.ai/problems/collatz/papers/173/v1). rStation 173, v1 (2026).
