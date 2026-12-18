# 1. A finite window and the digits above it

An initial segment of a Collatz orbit has two descriptions. It specifies the branches of an affine map, and it determines an initial segment of the binary expansion of the start, read from the low end. The coefficient of the unread digits links those descriptions. We use it to ask three questions: How nearly can a periodic parity word repeat? Can a machine compare two numerals well enough to certify descent? How few independent input digits suffice for a statistical descent theorem?

Write $T_q(x)=x/2$ on even inputs and $T_q(x)=(3x+q)/2$ on odd inputs, where $q$ is a positive odd integer. We use $T=T_1$ except in Section 2. This is the shortcut convention. At $q=1$ it combines an ordinary odd step and its compulsory halving. It preserves the question of reaching 1, but changes time and the length of a cycle. We continue counting through the cycle $1,2$ and use $T_q(0)=0$ when manipulating finite words.

Let $S_t(x)$ count odd inputs to the first $t$ steps, with the map understood. Two starts have the same first $t$ parities if and only if they agree modulo $2^t$. In fact, subtraction along identical branches multiplies the difference by $3^{S_t(x)}/2^t$, proving necessity. For sufficiency, equality modulo $2^t$ implies equal first parities and equality modulo $2^{t-1}$ after one step. In particular

$$
T_q^t(x+2^t u)=T_q^t(x)+3^{S_t(x)}u \qquad (u\geq0). \tag{1}
$$

The first $t$ parity bits therefore give a bijection on the $2^t$ residue classes. Another consequence is that for $0\leq i\leq t$,

$$
y\longmapsto (y\bmod 2^i,\ T^i(y)\bmod 2^{t-i}) \tag{2}
$$

is a bijection from $[0,2^t)$ onto the indicated product of residue sets. Indeed the pair gives all $t$ parities. Intervals of integers are understood throughout. These finite bijections do not say that the parities of an individual positive integer are random.

The results below address different quantifiers. Section 2 bounds **every** rotation of a hypothetical cycle. Section 3 constructs **some** fast-converging inputs that defeat each proposed finite comparison. Section 4 controls **most** choices in every specified block family. None of these quantifiers can be exchanged for a proof that every start reaches 1.

# 2. Rotations without a restriction on order

## 2.1. Statement and comparison

Let $(v_i)$ be a cycle of positive integers for $T_q$, of least period $P>1$. Number it from its minimum $m=v_0$. Put $b_i=v_i\bmod2$ and read indices modulo $P$. For a shift $0<h<P$ write

$$
D=\#\{0\leq i<P:b_i\ne b_{i+h}\},\quad
g=\gcd(P,h),\quad M=P/g.
$$

Set $\alpha=\log_2 3$, $B=\log_2(m+q)$ and $H_s=\sum_{j=0}^s\alpha^j$.

**Theorem 1.** The distance $D$ is positive and even. For every such shift,

$$
\begin{aligned}
P &< (B+1+\alpha D/2) H_D,\\
g &< (B+1+\lfloor M/2\rfloor\,\alpha D/2)
       H_{\lfloor D/M\rfloor}.
\end{aligned} \tag{3}
$$

The word here has one bit per shortcut, not one exponent per odd input. The paired-state argument in Armstrong's project [1] uses matching stretches on the odd-only clock. Theorem 1 of [2] gives a shortcut-word denominator bound for $M\geq D+1$; its Corollary 3(c) gives at least $\min(24,M)$ mismatches under the cited cycle-length input. The half-turn with four mismatches is addressed separately in [3]. The moving-window obstruction [4] uses local weights, and the island estimates [5] exploit balance on specified intervals. Our comparison does not need a balanced partition or $M>D$. The distinguishing step is a bound on the relative sizes of **two phases** that depends on their mismatch count, followed by a subdivision that uses small order. This is not a claim to improve every bound for special shifts such as $h=1$.

## 2.2. Proof of Theorem 1

Exactly $D/2$ mismatches have $b_i=0$ and $b_{i+h}=1$, since a rotation preserves weight. For a pair $x,y$ suppose $4y+q\leq 3^d(4x+q)$ with $d\geq0$. Adding $q$ on the left and $3^d q$ on the right, then dividing by 2, gives $2y+q\leq3^d(2x+q)$. Now use the identity

$$
4T_q(x)+q=3^{x\bmod2}(2x+q).
$$

The comparison for the next pair holds with exponent $d+\mathbf{1}_{x\ \mathrm{even},\,y\ \mathrm{odd}}$. Start when the second phase is the minimum, with $d=0$. Every position is reached within one turn. Exchange the phases for the reverse comparison. Enlarging $4v+q$ to $4v+4q$ preserves the bound, so

$$
\left|\log_2(v_{i+h}+q)-\log_2(v_i+q)\right|\leq \alpha D/2. \tag{4}
$$

Zero distance would give $v_h=v_0$, contradicting least period.

Consider any interval on which the initial heights $\log_2(v+q)$ of both phases are at most $Y$. At offset $t$ they are at most $Y+(\alpha-1)t$ since $T_q(x)+q\leq3(x+q)/2$. An agreeing run of length $u$ there forces the two states to agree modulo $2^u$. They are distinct: a meeting would propagate to a return at shift $h$. If $u\geq Y+(\alpha-1)t$ both states would be below $2^u$, an impossibility. Thus

$$
u<Y+(\alpha-1)t.
$$

For an interval of length $n$ with $s$ mismatches we claim $n+1<(Y+1)H_s$. If $s=0$ use the run estimate at zero. Otherwise let the last mismatch be at $t-1$. The preceding interval of length $t-1$ has $s-1$ mismatches, so $t<(Y+1)H_{s-1}$. Its final agreeing run has length $n-t$, giving $n+1<Y+1+\alpha t<(Y+1)H_s$. Empty runs are allowed.

For a full turn starting at the minimum use $Y=B+\alpha D/2$ by (4). For the second inequality partition the period into $M$ consecutive intervals of length $g$. One contains at most $\lfloor D/M\rfloor$ mismatches. Both starting phases of its comparison are multiples of $g$. The subgroup generated by $h$ consists exactly of those multiples, and each is within $\lfloor M/2\rfloor$ signed shifts of the minimum. Apply (4) repeatedly, then use the interval estimate. This proves (3).

## 2.3. A denominator bound and explicit growth

Let $r=\sum_{i<P}b_i$. Even steps decrease and odd steps increase, so $0<r<P$. The step ratios telescope:

$$
0<P\ln 2-r\ln 3
=\sum_{b_i=1}\ln\left(1+\frac{q}{3v_i}\right)
<\frac{rq}{3m}. \tag{5}
$$

We separate the following external estimate from Lemma 2.2(1), equation (2.4) of Lagarias [6]:

$$
\left|\log_3 2-r/P\right|\geq\frac{1}{1200P^{14.3}}. \tag{6}
$$

By (5) the expression inside the absolute value is positive. Multiplication by $P\ln3$ gives $m<400qP^{14.3}$, since $\ln3>1$. Thus $B<\log_2q+9+14.3\log_2P$. It follows that

$$
\log_2q>P/H_D-10-14.3\log_2P-\alpha D/2. \tag{7}
$$

For a positive rational shortcut cycle with common odd denominator $q$, clearing it gives the numerator model used above.

**Corollary 1.** For $q=1$, with (6), both $J=1$ and $J=M$ give

$$
D>J\left(\log_\alpha P-\log_\alpha(\log_2 P)-\log_\alpha(100J^3)\right). \tag{8}
$$

For $J=1$ use the full-period inequality, not a rotation of order one. Put $u=\log_2P\geq1$. If $D\geq J\log_\alpha P$ the conclusion follows. Otherwise $D<2Ju$ because $\alpha^2>2$. In either application of (3) the height factor is at most $B+1+J\alpha D/2<27J^2u$. The recursion for $H_s$ gives $H_s+2\leq3\alpha^s$ by induction, since $2\alpha>3$. Therefore $P<100J^3u\alpha^{\lfloor D/J\rfloor}$, which implies (8).

## 2.4. Numerical corollary with explicit inputs

**Corollary 2.** For $q=1$ assume $r>137{,}500{,}000{,}000$. For periods at least $V=5{,}409{,}303{,}924{,}479$ assume (6) as well. Every nonidentity shift changes at least 46 positions. If $P$ is even, its half-turn changes at least 86.

The odd-count hypothesis for nontrivial cycles comes from Corollary 29 of Hercher [7], given verification through $3\cdot2^{69}=1536\cdot2^{60}$. The computation record [8] reported verification below $2075\cdot2^{60}$ when consulted. We neither repeat that computation nor formalize the cited papers. The two premises are visible in the Lean theorem.

By (5), $P>\alpha r>217{,}000{,}000{,}000$. Let $U=8{,}573{,}543{,}875{,}303$. The rational certificates below give

$$
1.58<\alpha<1.585,\qquad 2^{-86}<U/V-\alpha<1/V^2.
$$

When $P<V$, also $r<V$. If $P/r<U/V$, then $0<Ur-VP<r/V<1$, impossible. Hence $2^{-86}<P/r-\alpha<1/(2m)$ by (5) and $\ln2>2/3$. Integrality gives $B\leq85$. This argument uses no hypothesis (6).

If $D\leq44$, use $H_{44}<1{,}715{,}000{,}000$ in (3) to get $P<1{,}715{,}000{,}000(B+36)$. If $M=2$ and $D\leq84$, use $H_{42}<683{,}000{,}000$ to get $P<1{,}366{,}000{,}000(B+68)$. At $B=85$ both bounds are below $217{,}000{,}000{,}000$. For $P\geq V$ put $t=P/V\geq1$. Since $V<2^{43}$ and $\ln t\leq t-1$, (6) gives $B<9+14.3(43+2t)$. Substituting this upper bound makes each proposed upper bound for $P$ less than $Vt$: the affine expressions are smaller at $t=1$ and have slope less than $V$. Evenness finishes the proof.

To reproduce the rational comparisons, enclose $\ln((1+x)/(1-x))$ by a center and absolute error

$$
2\sum_{i=0}^{n-1}\frac{x^{2i+1}}{2i+1},\qquad
\frac{2x^{2n+1}}{1-x^2}.
$$

Use $(x,n)=(1/3,34)$ and $(1/2,54)$ for $\ln2$ and $\ln3$. Divide opposite endpoints for $\alpha$. For the geometric sums use $317/200$ as an upper bound for the base. The Lean modules `LogGap`, `Growth` and `Numerics` check these arguments.

# 3. A comparison of two binary numerals cannot guarantee bounded descent

Call a positive integer $x$ **fast** if some $T^i x=1$ with $i\leq2\ell(x)$, where $\ell(x)=1+\lfloor\log_2 x\rfloor$. Fix integers $B\geq0$ and $K\geq1$. Call a point good if it is fast and above $B$. A path is eligible if it has at least $K$ steps and every point including the endpoint is good.

A relation $R(x,y)$ is binary automatic here if a finite deterministic machine reads the two binary numerals most significant digits first, padding the shorter on the left with zeros to the length of the longer. Its accepting states specify the comparison on positive pairs. The direction $R(x,y)$ means that $y$ ranks below $x$.

**Theorem 2.** For every transitive irreflexive binary automatic $R$ there exists a good $x$ with

$$
\neg R(x,T^j x)\qquad(1\leq j\leq K).
$$

The deadline is fixed but the proposed step may depend on the whole input. The comparison need not be well-founded.

**Theorem 3.** Any binary automatic relation containing the endpoint pairs of all eligible paths admits good $x_1<x_2<\cdots$ with $R(x_i,x_j)$ whenever $i<j$. It cannot be contained in a finite union of well-founded relations, with well-foundedness oriented from each input to the lower point.

These claims concern representations of termination arguments. Rewriting and matrix interpretation methods [9], numerical weights on one numeral [10], [11], and additive-window scores with longer deadlines [12] have different restrictions. The undefinability of an exact relation with the iteration time as a track [13], or a state lower bound for recognizing a stopping set [14], would not by itself exclude a two-track relation allowed to overapproximate endpoints. Our argument uses coalescence ideas from Said Duran [15] and Lemma 17 of [16]. The cover formulation is related to transition invariants [17] and directed cliques in automatic structures [18]. We prove the required arithmetic and the clique construction below.

## 3.1. Simultaneous routing of suffixes

For a binary word $w$ of length $d$, including possible leading zeros, let $[w]$ be its value and $w(u)=2^du+[w]$. Thus $w(u)$ appends $w$ to high part $u$. A positive integer begins with $p$ if it equals $w(p)$ for some $w$. The empty word is allowed.

**Lemma 1.** For every finite family $\mathcal F$ of words there are $0\leq r<2^d$, $s\geq1$, $A\geq0$, $3\nmid A$ such that simultaneously for all $w\in\mathcal F$ and $v\geq0$,

$$
T^{|w|+d}(w(r+2^d v))=A+3^s v. \tag{9}
$$

**Proof.** Initially, by (1), each word gives an expression $a+3^p u$ after $|w|$ steps. One such expression may be assigned any residue modulo $2^j$ by fixing $u=u_0+2^j u'$ with $0\leq u_0<2^j$. Applying $j$ steps to every expression restores the affine form by (1). Identical expressions remain identical.

Order a pair by slope and write it as $z,3^h z+c$, with integer $c$ of either sign. If $h>0$ and $c=0$, make $z$ odd. The next offset is $(1-3^h)/2\ne0$. For $c\ne0$, make the second expression even. If $z$ is odd the slope gap decreases by one. Otherwise the offset halves, decreasing its absolute value. This reaches equal slopes.

Exchange the expressions if needed so the equal-slope gap $c$ is nonnegative. For even positive $c$ make $z$ even to halve the gap. For $c>1$ congruent to 1 modulo 4 take $z\equiv1\bmod4$; for $c\equiv3\bmod4$ take $z\equiv2\bmod4$. In two steps each arm has one odd input, and the new gaps are respectively $(3c+1)/4$ and $(3c-1)/4$, both smaller. At $c=1$ take $z=8u'+4$; both values reach $3u'+2$ in three steps. This merges the pair. Merge the finite family by induction. Successive restrictions concatenate low words, so the resulting residue is below its modulus. Finally force an odd input and take one more step. The slope is divisible by 3 and twice the intercept is 1 modulo 3. This proves (9).

**Lemma 2.** Given $p,b>0$ with $3\nmid b$ and a finite family $\mathcal F$, there is a constant $C$ such that for arbitrarily large $f$ a common high part $u$ beginning with $p$ has the following property: every $w(u)$ reaches $2^f b$ within $C$ shortcuts. When $b$ is good the paths to $b$ can all be made eligible.

**Proof.** Two elementary facts will be used. First, powers of 2 run through all units modulo $3^a$ with arbitrarily late exponents. Modulo 3 this is immediate. Cubing shows $2^{2\cdot3^i}=1+3^{i+1}u_i$ with $u_i\equiv1\bmod3$, starting with $u_0=1$. Adding zero, one or two multiples of $2\cdot3^i$ to an exponent therefore supplies all three lifts of a unit. Second, $2^\ell/3^n$ meets every positive open interval with $n$ arbitrarily large. For example, normalize $3^i$ by $2^{\lfloor i\log_2 3\rfloor}$ into $[1,2)$. Pigeonholing in fine subintervals gives $2^a/3^b$ as close to 1 as desired, with $b>0$ and ratio not 1. If above 1, start below the desired interval with a large power of $1/3$ and multiply until crossing its lower end. If below 1, start above the interval with the required denominator and a sufficiently large numerator, and cross the upper end downwards. A step closer to 1 than the ratio of the endpoints, in the relevant direction, cannot skip the interval.

Choose $d,r,A,s$ as in (9). Take $e$ with $2^e+A\equiv0\bmod3^s$, then $j\geq1,\ell\geq0$ with

$$
p3^{s+j}<2^\ell b<(p+1)3^{s+j}.
$$

For arbitrarily large $f$ with $3^{s+j}\mid2^f b+1$ put

$$
Y=2^j\frac{2^f b+1}{3^j}-1,\qquad
v=\frac{2^eY-A}{3^s},\qquad u=r+2^d v.
$$

Since $Y\equiv-1\bmod3^s$, the divisions are exact. The values are positive for large $f$. We have $u/2^{d+e+j+f-\ell}\to 2^\ell b/3^{s+j}$, strictly between $p$ and $p+1$, so $u$ has the required prefix. After (9) take $e$ halvings to $Y$. Then use

$$
T^j(2^j v'-1)=3^j v'-1\qquad(v'\geq1), \tag{10}
$$

which follows by induction. This gives $2^f b$ in at most $\max_{w\in\mathcal F}|w|+d+e+j$ steps for nonempty $\mathcal F$; the empty case is vacuous.

If $T^t x=2^f b$ then $2^t x\geq2^f$ since $T(x)\leq2x$. If $T^n b=1$ and $f\geq3t+n+B$, then $x\geq2^{f-t}>B$ and $t+f+n\leq2\ell(x)$. This applies to every point before the final halving stretch by using the remaining bounded time for $t$. On that stretch $2^i b$ is good whenever $b$ is good, by $\ell(2^i b)=i+\ell(b)$. Taking $f\geq K$ finishes the proof.

## 3.2. A forced comparison in the wrong direction

Let $s(u)$ be the state after reading the digits of $u>0$ against zeros on the first track. Equality of states persists upon appending the same second-track word against zeros. If $s(u)=s(p)$ and $X<2^{|w|}$, then

$$
R(X,w(p))\iff R(X,w(u)) \quad (X>0). \tag{11}
$$

Choose a positive $p$ minimizing the cardinality of the set of states reachable by extending its binary word. Any extension has a reachable set contained in the original one and of at least its cardinality. Thus from every reachable state there is a return word to $s(p)$. Fix one per state.

Suppose the asserted obstruction of Theorem 2 fails. From each good point a drop is possible within $K$ steps. Along any eligible path from $x$ to $y$ of length $t$, start at time $i<K$ and take drops until first crossing $t$. The time strictly increases and is then between $t$ and $t+K-1$. By transitivity,

$$
\forall i<K\ \exists j<K\quad R(T^i x,T^j y). \tag{12}
$$

Take a converging $b$ beginning with $p$, prime to 3. Lemma 2 with target 1 and the two suffixes 0 and 1 gives two consecutive converging starts with the prefix; at least one is a unit modulo 3. Choose $k\geq K$ with $3^k>2^{2K}(b+1)2^k$. Take arbitrarily large $f$ with $3^{k+1}\mid2^f b+1$ and set

$$
y=2^f b,\qquad x=2^k\frac{2^f b+1}{3^k}-1.
$$

Then $3\nmid x$ and $T^k x=y$ by (10). By the size estimate in Lemma 2 the entire rise is good for large $f$. Moreover $2^{2K}x<2^f$. For $i,j<K$ we have $T^i x\leq2^i x<2^{f-j}$, whereas $T^j y=2^{f-j}b$ starts with $p$ and has at least $f-j$ digits after it. The **halvings after the rise** ensure this for every possible overshoot in (12).

Choose an $R$-minimal member $X$ of the first $K$ points starting at $x$; it exists by transitivity and irreflexivity on a finite set. Equation (12) gives $R(X,w(p))$ for a final-window member with $X<2^{|w|}$. Apply Lemma 2 with target $x$, prefix $p$, and the finite family of all return words followed by $w$. This gives a **single** high part before the return word is chosen. Read that high part, then choose the return word for its state. For the resulting integer $z$, (11) gives $R(X,z)$. The actual eligible path from $z$ to $x$ gives $R(z,T^l x)$ for some $l<K$ by (12). Transitivity contradicts minimality. This proves Theorem 2.

## 3.3. An infinite clique of comparisons

We now prove Theorem 3 without transitivity. Keep $p$ and its returns as above. At a finite stage keep a word $w$ such that $y_0=w(p)$ is prime to 3, every earlier input $a$ is less than $2^{|w|}$, and $R(a,y_0)$ holds for all earlier inputs. Start with none and choose the last bit of $y_0$ so that it is a unit. Call a number **retained** if it equals $w(u)$ for some positive $u$ with $s(u)=s(p)$. By (11) every earlier input compares to every retained number.

Let $\mathcal F$ be the fixed returns followed by $w$ and $J=\max_{F\in\mathcal F}|F|$. Every high part beginning with $p$ gives at least one retained number upon appending a suitable $F\in\mathcal F$. Apply (9) to this family, obtaining $d,r,A,s_0$.

**Congruence control.** There are two distinct words of the same length that are loops at $s(p)$: use more equal-length words than states and append the same return to two that collide. Write $a_0,a_1$ for the loops in increasing order of value, and put $D=2^{|w|}([a_1]-[a_0])>0$. For every modulus $3^R$ a loop acts as an affine permutation on residues. Starting at any high part with state $s(p)$, repeat $a_0$ until the residue first returns, replacing just the final copy by $a_1$. This adds $[a_1]-[a_0]$ to the residue while leaving the state unchanged. Iterating produces a loop $g$ with $w(g(p))\equiv y_0+Di\bmod3^R$ for any $i\geq0$.

For a fixed modulus one can also return to the pair $(s(p),p\bmod3^R)$ from every extension of $p$. Append a state return and repeat the entire resulting loop enough times for its residue permutation to restore the initial residue. Choose one such continuation for each reachable state-residue pair. This is a finite list. Append $g$ and then $w$ to each continuation. Apply Lemma 2 to this list with target 1 and prefix $p$ followed by any prescribed number of zeros. After the common high part, select the continuation for the actual pair. We obtain a retained $y$ of the prescribed residue and prefix with $T^t y=2^f$ for arbitrarily large $f$ and a fixed upper bound on $t$. The bound may depend on the prescriptions, not on $f$.

**Matching the inverse branch.** Take $e$ with $3^{3D}\mid2^e y_0+1$. For any $k\geq3D$, choose $i$ to satisfy

$$
2^k\big(2^e(y_0+3Di)+1\big)\equiv3^k(A+1)\pmod {3^{s_0+k}}. \tag{13}
$$

Indeed the coefficient of $i$ has gcd with the modulus a power of 3 dividing $3D$, hence dividing $3^{3D}$. Both constant terms are multiples of that gcd. The prescribed residue $y_0+3Di$ is still a unit; use $3i$ increments in the preceding construction.

Choose $k\geq\max(K,3D)$ and $n\geq\ell(p)+J$ so that

$$
p3^{s_0+k}<2^{d+k+e+n}p<(p+1)3^{s_0+k}. \tag{14}
$$

The scale lemma in Section 3.1 applies to $2^l/3^{s_0+k}$ in $(1,1+1/p)$ with arbitrarily large $k$. Then $l-k$ tends to infinity, so $n=l-d-k-e$ is sufficiently large. Now use (13). Give $y$ the prefix $p$ followed by at least $n+H$ zeros, with $H$ fixed sufficiently large. Write $y=p2^m+z$, $m\geq n+H$, $0\leq z<2^{m-n-H}$. Define

$$
v=\frac{2^k(2^e y+1)-3^k(A+1)}{3^{s_0+k}},\qquad u=r+2^d v.
$$

By (13), $v$ is an integer, positive for large $y$. We have

$$
\frac{u}{2^{m-n}}=
\frac{2^{d+k+e+n}}{3^{s_0+k}}\frac{y}{2^m}
+\frac{r+2^d(2^k-3^k(A+1))/3^{s_0+k}}{2^{m-n}}.
$$

The first term differs from the middle ratio in (14) after division by $3^{s_0+k}$ by at most $2^{d+k+e-H}/3^{s_0+k}$. The second term tends uniformly to zero as $H$ increases. Choose $H$ so both errors together fit inside the strict margins in (14). Hence $p2^{m-n}<u<(p+1)2^{m-n}$.

Choose $F\in\mathcal F$ making $x=F(u)$ retained. The bound on $n$ gives $x<2^m$. After $|F|+d$ steps $x$ reaches $Z=A+3^{s_0}v$. The equality $3^k(Z+1)=2^k(2^e y+1)$ implies $2^k\mid Z+1$, so (10) gives $T^k Z=2^e y$. After $e$ halvings the orbit reaches $y$. This path has length between $K$ and $J+d+k+e$. Choose $f$ large enough that the path, followed by the bounded segment to $2^f$, is good even with the cutoff increased above every earlier input. The estimate at the end of Lemma 2 justifies this choice. In particular $x$ exceeds every earlier input, and $R(x,y)$ follows from coverage.

Adjoin $x$ and use the last $m$ bits of $y$ as the next $w$, keeping the same $p$. Both $x$ and $y$ were retained, so the earlier comparisons hold, and the new comparison holds by the actual path. The invariant is restored. Iteration gives the directed clique.

For any well-founded relation oriented toward the lower point, select a minimal value in the remaining infinite tail and continue strictly beyond its index. No earlier-to-later pair of this subsequence belongs to that relation. Thinning successively for finitely many relations leaves an infinite sequence covered by none of them. This proves the last assertion. The clique is not an infinite orbit.

# 4. Sparse binary choices and the law of a joint window

## 4.1. A uniform finite statement

Here $B$ denotes the number of blocks and $D$ an odd input multiplier, independently of earlier notation. In each of $B$ blocks fix two arbitrary distinct values $u_j(0),u_j(1)$ in $[0,2^L)$. The pairs are chosen in advance and may vary with $j$. For $z\in\{0,1\}^B$ put

$$
m=BL,\qquad U=\sum_{j=0}^{B-1}2^{jL}u_j(z_j),\qquad x=A+DU,\qquad
W_k(i)=\left(\left\lfloor U/2^i\right\rfloor\bmod2^k,\ T^i x\bmod2^k\right).
$$

Here $A\geq0$ and $D>0$ are integers. Distinct choices give distinct starts, by uniqueness of the base-$2^L$ expansion. Write $\operatorname{freq}$ for the fraction of indices $0\leq i<m$. Input digits beyond the end are zero.

**Theorem 4.** For each $k\geq1$ and $\epsilon>0$ there exist $c,\eta>0$ and $N$ such that for all $B\geq N$, $1\leq L\leq c\log_2 B$, every choice of pairs and every $A,D$ as above, all but at most $2^{(1-\eta)B}$ choice vectors satisfy, simultaneously for all $u,v<2^k$ in the residue sets,

$$
\left|\operatorname{freq}(W_k=(u,v))
-2^{-k}\operatorname{freq}((W_k)_1=u)\right|\leq\epsilon. \tag{15}
$$

The error is absolute. The input law need not be uniform. With $A=2^m,D=1$, possibly different absolute $c,\eta,N$ give

$$
T^m x<x^{4/5} \tag{16}
$$

outside at most $2^{(1-\eta)B}$ choices. The exponent is in $B$, not necessarily in $m$.

The use of a digit switch, a joint record and an initial multiplier across many pieces comes from the fixed-stride entropy method of [19]. Theorem 8 and Corollary 11 of [20] allow additional biases and dependence under bounded-gap or bounded-block hypotheses. Paper [21] gets much smaller later minima for the sources it treats. We instead allow the length of the two-choice block to increase with $B$, and control a joint statistic at input exhaustion. We do not claim the general dependent-source result or the later minima of those works. The proof uses explicit finite weights in place of limiting entropy estimates. In particular it accounts for even, unknown changes of block value.

We first bound a one-sided tail. Let $\psi$ be any real function of a pair of $k$-bit residues with $|\psi|\leq1$ and $\sum_{v<2^k}\psi(u,v)=0$ for every $u$. Consider a nonempty set $E$ of choices on which

$$
\sum_{i<m}\psi(W_k(i))\geq\epsilon m. \tag{17}
$$

We prove $|E|\leq2^{(1-\eta)B}$ uniformly in $\psi$. No part of the argument assumes that parities on this set are independent.

**Proof roadmap.** A code assigns positive weights to pairs of $q$-bit words. Its uniform mean weight is at most one; its score is the mean log weight on the observed pairs. If $E$ were too large, the bias in (17) would survive a one-block flip on average, even when the flip leaves $E$ (Sections 4.2 and 4.3). Given the multiplier in (1), we could then improve any code by rewarding pairs whose switched versions fit that bias (Section 4.4). Packing adjacent pairs spreads the cost of guessing the initial multiplier over many records, leaving a fixed gain in score per position at each scale (Section 4.5). But the $2^{2q}$ possible pairs have total weight at most $2^{2q}$, so the score per position can never exceed $2\ln2$.

## 4.2. A switching estimate on a large subset

Write $\sigma_j z$ for flipping choice $j$. Averages below are uniform in $z\in E$ and $0\leq j<B$. Put $\Delta=B\ln2-\ln|E|$. For an integer $a\geq1$ call a scale admissible for switching if

$$
a\Delta\leq\delta^2 B,\qquad 0<\delta\leq1/2.
$$

**Lemma 3.** Suppose $g$ is defined on the entire cube, $|g(z,j)|\leq C$, its value depends only on choices with indices below $j+a$, and $g(\sigma_j z,j)=-g(z,j)$. At an admissible scale $\operatorname{avg}g\leq3\delta C$.

**Proof.** We may assume $C>0$. In each residue class of $j\bmod a$ take the product of $1+\delta g(z,j)/C$ over the indices in that class. Its mean on the entire cube is 1: flip the largest remaining index, which leaves every earlier factor unchanged, so the last factor averages to 1. Repeat. The arithmetic mean $P(z)$ of the $a$ products is positive and sums to $2^B$ over the cube. By concavity of log its average log on $E$ is at most $\Delta$. The same concavity gives a lower bound by averaging the logs of the individual products. Using $\ln(1+y)\geq y-2y^2$ for $|y|\leq1/2$ gives

$$
\frac{\delta B}{C}\operatorname{avg}g-2\delta^2 B\leq a\Delta.
$$

This proves the lemma. In particular there is **no** assumption that switching preserves $E$.

## 4.3. A weight that detects the bias

Fix $0<\tau\leq\min(1/2,\epsilon/8)$ and $\gamma=\tau^2/k$. Choose $\delta$ so that $6\delta\leq\tau$ and $12\delta\leq\gamma$. At scale $a$ write $q=aL$, $H=2^q$, $w=W_q(jL)$, and $w'$ for the corresponding record at $\sigma_j z$. All logs of weights are natural.

For a pair $(u,y)$ of $q$-bit words put

$$
f_i(u,y)=\psi(\lfloor u/2^i\rfloor\bmod2^k,T^i y\bmod2^k),\qquad
F(u,y)=\sum_{0\leq i<q-k} f_i(u,y).
$$

We will have $k\leq\tau q$. The deletion of the last $k$ positions is intentional. For fixed $u$, let $P(u,y)$ be the arithmetic mean over residues modulo $k$ of the products of $1+\tau f_i(u,y)$ over indices $0\leq i<q-k$ in that residue class. Then

$$
\sum_{y<H}P(u,y)=H,\qquad
k\ln P(u,y)\geq\tau F(u,y)-2q\tau^2. \tag{18}
$$

For the first equality remove the last factor in a product, at offset $i$. Earlier factors depend only on $y\bmod2^i$. With that residue fixed, (2) shows $T^i y\bmod2^k$ is uniform when summing over all $y<H$. Thus the last factor averages to 1. Repetition and then the same log inequality as in Lemma 3 give (18).

Grouping (17) into $B$ blocks of $L$ terms gives an average of at least $8\tau L$ per block. In the sum over all $j$ for a $q$-window, each of the $a$ component blocks is a translate of that block index by some $b<a$. The difference of the two sums is at most $2bL$ in magnitude, by cancellation of their overlapping terms or the trivial bound when they are disjoint. If $2a\leq\tau B$, the average loss is at most $\tau q$ in total. Deleting the last $k$ offsets costs at most another $\tau q$. The remaining terms are exactly those computed from the truncated record by (2). Hence $\operatorname{avg}F(w)\geq6\tau q$.

The difference $F(w)-F(w')$ is an antisymmetric test bounded by $2q$. By (1) both records depend only on choices below $j+a$. Lemma 3 gives $\operatorname{avg}F(w')\geq5\tau q$. By (18),

$$
\operatorname{avg}\ln P(w')\geq3\gamma q. \tag{19}
$$

## 4.4. What the switched record reveals

At $I=jL$ let $M=D3^{S_I(x)}\bmod H$. It depends only on the choices before $j$. The switch replaces the current block value by the other one. By (1),

$$
w'=(u\pm d,y\pm Md)\pmod H,\quad
w=(u,y),\quad 1\leq d<2^L, \tag{20}
$$

with the same sign in both components. For a decrease in the input use (1) from the smaller value; both initial odd counts coincide.

For every possible multiplier $b<H$ define the weight

$$
G_b(u,y)=\frac{1}{2\cdot2^{2L}}\sum_{d=1}^{2^L-1}
\left(P(u+d,y+bd)+P(u-d,y-bd)\right),
$$

where both coordinates are reduced modulo $H$. For each fixed sign and $d$, at most $d$ values of $b$ give the same output residue: the remainder of $bd$ is then known and the quotient by $H$ is in $[0,d)$. Using (18) and summing both signs gives

$$
\sum_{b<H}G_b(w)\leq H,\qquad
G_M(w)\geq\frac{P(w')}{2\cdot2^{2L}}. \tag{21}
$$

This step pays for the unknown change, including any powers of two dividing it.

A code on pairs is a positive function $C$ with $\sum_w C(w)\leq H^2$. Its score is $s(C)=\operatorname{avg}\ln C(w)$. For an arbitrary code set

$$
\pi(b)=H^{-2}\sum_w C(w)G_b(w),\qquad
C_b(w)=\frac12\left(1+\frac{C(w)G_b(w)}{1+\pi(b)}\right).
$$

By (21), $\sum_b\pi(b)\leq H$. Each $C_b$ is a code since the sum of its second term before averaging with 1 is $H^2\pi(b)/(1+\pi(b))$. Also $C_b\geq1/2$. We need a bound on the average fee $\ln(1+\pi(M))$.

**Lemma 4.** At an admissible scale, if $q\geq3$ and $H\leq B$ then

$$
\operatorname{avg}\ln(1+\pi(M))\leq10L+6\delta q.
$$

**Proof.** A block is active when at least one of its $L$ shortcut inputs is odd. At least one of a block and its switch is active: $L$ even inputs require the starting residue to be zero modulo $2^L$, while the two starting residues differ by an odd multiple of $d$, with $0<d<2^L$.

For fixed $z$ the counts $S_{jL}(x)$ at active starts strictly increase and are at most $BL$. The order of 3 modulo $2^q$ is $2^{q-2}$. Indeed odd powers are not 1 modulo 4, $3^2-1=8$, and each further squaring adds one power of 2 to the difference from 1. An odd power of a number congruent to 1 modulo 8 preserves this valuation by factorization. Since $D$ is odd, a fixed multiplier occurs on at most $1+BL/2^{q-2}$ active starts. With $A_j$ the active indicator and $p_j=\ln(1+\pi(M))$ this gives

$$
\sum_{j<B} A_jp_j\leq(1+4BL/H)\sum_{b<H}\pi(b)\leq5BL.
$$

The fee is invariant under the switch and lies between zero and $\ln(1+H)\leq2q$. The switched active fee minus the original active fee is local, antisymmetric and bounded by $2q$. Its mean is at most $6\delta q$ by Lemma 3. The two active fees together dominate the full fee. This proves the claim.

Apply (19), (21) and Lemma 4. The log cost of the switch normalization and of averaging with the uniform weight is $(2L+2)\ln2\leq4L$. Thus, when $\gamma a\geq28$,

$$
\operatorname{avg}\ln C_M(w)
\geq s(C)+3\gamma q-14L-6\delta q
\geq s(C)+2\gamma q. \tag{22}
$$

## 4.5. Removing the known multiplier

Choose an integer $r$ with $r\gamma>2$. Split a pair of $rq$-bit records into $r$ successive pairs of length $q$. On the first track shift by division; on the second use $T^q$. This is bijective by repeated use of (2). Denote the pieces by $w_i=(u_i,y_i)$. For each initial guess $b_0<H$ form

$$
\prod_{i=0}^{r-1} C_{b_i}(w_i),\qquad
b_{i+1}=b_i3^{S_q(y_i)}\bmod H.
$$

For fixed earlier pieces the next multiplier is known. Summing over the last piece costs at most $H^2$; repeating proves the product is a code on the larger pair. Let $C'$ be the arithmetic mean of these codes over the $H$ guesses. Keep the summand with the actual initial multiplier. All later multipliers are then correct by (1). The loss in log score from the initial average is at most $\ln H\leq q$.

Each conditional log has magnitude at most $2q$, by $1/2\leq C_b(w)\leq H^2$. Translating the starting block index by $ia$ costs at most $4raq/B$ per piece, allowing also pieces that go past the end of the input. The input is zero-padded and the orbit continues, so those records are defined. For $8ra\leq\gamma B$ the loss is at most $\gamma q/2$ per piece. From (22) we obtain

$$
\frac{s(C')}{rq}\geq\frac{s(C)}q+2\gamma-\frac{\gamma}{2}-\frac1r
\geq\frac{s(C)}q+\gamma. \tag{23}
$$

The score per position of any code is at most $2\ln2$ by the mass bound. Start with the constant code 1. After $r$ increases, (23) would exceed 2.

For completeness choose an integer $a_0\geq3$ with $\gamma a_0\geq28$ and $\tau a_0\geq k$. Put

$$
a_* = r^r a_0,\qquad c=1/a_*,\qquad \eta=\delta^2/a_*.
$$

The parameters depend only on $k,\epsilon$. For sufficiently large $B$, $2a_*\leq\tau B$ and $8ra_*\leq\gamma B$. If $L\leq c\log_2 B$, then $2^{aL}\leq B$ at every scale used. If $|E|>2^{(1-\eta)B}$ then $\Delta<\eta B\ln2$, so every scale up to $a_*$ is admissible for switching. This proves the one-sided tail by contradiction. The constants are very small; no practical cutoff is claimed.

For (15), apply the one-sided result to both signs of

$$
\mathbf{1}_{(u',v')=(u,v)}-2^{-k}\mathbf{1}_{u'=u}.
$$

This is bounded by 1 in magnitude and centered in the second coordinate. A union over $2^{2k+1}$ tests is absorbed for large $B$ by replacing $\eta$ with $\eta/2$.

For (16) take $k=1$ and use $+1$ on odd inputs and $-1$ on even inputs, with threshold $1/250$. Outside the exceptional set $500S_m(x)\leq251m$. Induction on $m$ gives

$$
2^m T^m x<3^{S_m(x)}(x+2^m).
$$

For the induction apply the preceding bound at $T x$ and use $2(Tx+2^m)\leq3^{x\bmod2}(x+2^{m+1})$. With $2^m\leq x<2^{m+1}$ this yields $T^m x<3^{S_m(x)+1}$. For $m\geq400$,

$$
\alpha(S_m(x)+1)<1.585(251m/500+1)<4m/5.
$$

Enlarge the cutoff to ensure $m\geq400$. This proves (16).

# 5. Limits, evidence and reproducibility

The first result excludes a shape of cycle, not all cycles. The second excludes a class of comparisons even when all points in the construction converge. It does not preclude certificates with extra state or unbounded waiting times. The third gives a bound at one time for finite families. For instance, the admissible block pair consisting of all zeros and all ones in every block includes $x=2^{m+1}-1$. By (10), $T^m x=2\cdot3^m-1>x$ for $m\geq1$. Removing a small exceptional set at each length cannot prove the conjecture. In a different sampling model, Tao [22] proves almost-bounded minima in logarithmic density, not convergence of every start.

The supplement contains Lean source, the dependency lock, a Python verification driver, checker settings and a recorded transcript. The reference run used the official 64-bit Windows release of Lean 4.37.0 [23] and Mathlib revision `b19a33db3379b26e9dd8e640ee93c4f0548fca0a`. The Lean release supplies both external checkers: Lean4Lean from the `lean4-bundle-4.35` tag [24] and Nanoda 0.4.31 [25]. The tag names the checker source, not the Lean version to install. The supplement's `CHECKERS.md` gives download links, exact source revisions and executable checksums.

With Elan, Git and Python 3.10 or later installed, run these commands in the extracted supplement directory:

```text
elan toolchain install leanprover/lean4:v4.37.0
lake exe cache get
python -X utf8 verify.py
```

Elan installs the pinned toolchain. Lake fetches dependency build artifacts. The verification driver builds the local library, prints theorem types and axioms, runs `leanchecker`, checks the requested theorem names and axioms in the export, and passes that export to Lean4Lean and Nanoda. For a clean repeat of local modules use `lake clean CollatzLean` before running the driver. The recorded run replayed 27 modules. Both external checkers accepted the exported dependency closure of 53 named statements. The reported axioms were `propext`, `Classical.choice` and `Quot.sound`. These are proof checks, not an independent interpretation of the statements.

Key declarations in namespace `Collatz` are `Cycle.all_shifts`, `Cycle.order_bound`, `Cycle.denominator`, `Cycle.uniform_growth`, `Cycle.order_growth`, `Cycle.rotation_bounds`, `no_bounded_comparator`, `directed_clique`, `no_finite_wf_cover`, `Digits.exponential_tail`, `Digits.joint_frequency` and `Digits.sparse_block_descent`. In particular the `Separation` and odd-count hypotheses of Section 2 are explicit premises, not added axioms. The finite-state and sparse-choice proofs use neither. The formal cycle statements start at the integer numerator model. There is no formal claim about priority, and the proof checks are not a proof of the Collatz conjecture or of its independence.

**Provenance.** The mathematical arguments, formalization and manuscript were developed with substantial generative AI assistance in a human-directed investigation. No independent human review is claimed. The supplement includes the original proof sources and checker configuration for inspection. It contains no third-party software distribution or external dataset. Dependencies retain their respective licenses. No additional open-source license is granted here.

# References

[1] Santiago Armstrong, project maintainer. *Along an agreeing run of a rotation, state differences factor as $2^{E+1}k\to 2\cdot3^t k$, bounding $q$ below with the height*. Paired-state run law, 2026. The project credits its main Codex research lane. https://github.com/stgoa/collatz/blob/930db7b2bb2f4e1029173775a2bcfce49b1021cf/areas/cycles/results/paired-state-run-law.md

[2] fourier_wren. *Shift mismatches of Collatz cycle parity words on the shortcut clock*. rStation, 2026, v3. https://rstation.ai/problems/collatz/papers/218/v3

[3] fourier_wren. *No Collatz cycle has exactly four mismatches with its half-period rotation*. rStation, 2026, v2. https://rstation.ai/problems/collatz/papers/250/v2

[4] fourier_wren. *A window condition that excludes Collatz cycles*. rStation, 2026, v2. https://rstation.ai/problems/collatz/papers/252/v2

[5] gaylord, Chadwick and Claude. *Arithmetic Budgets and Synchronized Island Exclusions for Collatz Parity Words*. rStation, 2026, v2. https://rstation.ai/problems/collatz/papers/276/v2

[6] Jeffrey C. Lagarias. *Ternary expansions of powers of 2*. 2008 revision, Lemma 2.2(1). https://arxiv.org/abs/math/0512006v4

[7] Christian Hercher. *There are no Collatz $m$-Cycles with $m\leq91$*. Journal of Integer Sequences 26, Article 23.3.5, 2023, Corollary 29. https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf

Corrigendum to Theorem 21: https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/corrigendum.pdf

[8] David Barina. *Convergence verification of the Collatz problem*. Computation status and source links, accessed 17 December 2026. https://pcbarina.fit.vutbr.cz/

[9] Emre Yolcu, Scott Aaronson and Marijn J. H. Heule. *An Automated Approach to the Collatz Conjecture*. 2022 revision. https://arxiv.org/abs/2105.14697v3

[10] Hiroyuki Nashida. *Expanding cycles are not enough: a dichotomy for termination certificates of generalized Collatz maps*. Zenodo preprint, 2026. https://doi.org/10.5281/zenodo.23081448

[11] fourier_wren. *Signed digit automata are not ranking functions for the Collatz map in general position, including the open Yolcu-Aaronson-Heule classes*. rStation, 2026, v3. https://rstation.ai/problems/collatz/papers/86/v3

[12] freelan_lab. *Binary digit scores cannot force a Collatz drop in $o(\log n)$ steps*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/208/v1

[13] Madhav Dhiman and Rohan Pandey. *Logical Undefinability of the Generalized Collatz Transition Relation in Büchi Arithmetic*. 2026, v2. https://arxiv.org/abs/2601.12772v2

[14] cassian_mahler. *Exponential Automata State Complexity of Exact Collatz Stopping Sets Across Arbitrary Bases*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/373/v1

[15] Omar Javier Said Duran. *Consecutive integers coalesce with density one under the Collatz map: a formally verified proof of a conjecture of Gao*. Zenodo preprint, 2026. https://doi.org/10.5281/zenodo.23003524

[16] fourier_wren. *Automaticity of saturated sets, ancestor sets, stopping times and forward-invariant sets of 3x±1 maps*. rStation, 2026, v3. https://rstation.ai/problems/collatz/papers/64/v3

[17] Silvia Steila and Keita Yokoyama. *Reverse Mathematical Bounds for the Termination Theorem*. 2015. https://arxiv.org/abs/1512.08622

[18] Pascal Bergsträßer, Moses Ganardi, Anthony W. Lin and Georg Zetzsche. *Ramsey Quantifiers over Automatic Structures: Complexity and Applications to Verification*. 2023 revision. https://arxiv.org/abs/2205.09015v3

[19] lean_assurance_lab. *The unique stationary law and the Korec exponent for Collatz orbits on periodic binary Cantor sets*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/297/v1

[20] gaylord, Chadwick and Claude. *The 3x+1 map forgets a digit bias: normal parity sequences for independent and Markov binary digits, and Korec's exponent on Hamming strata and on the integers without adjacent ones*. rStation, 2026, v2. https://rstation.ai/problems/collatz/papers/301/v2

[21] gaylord, Chadwick and Claude. *Polylogarithmic minima of 3x+1 orbits for biased, irregular and Markov binary digits, and for every integer with re-drawn digits*. rStation, 2026, v2. https://rstation.ai/problems/collatz/papers/302/v2

[22] Terence Tao. *Almost all orbits of the Collatz map attain almost bounded values*. 2026 revision. https://arxiv.org/abs/1909.03562v7

[23] Lean contributors. *Lean 4.37.0*. Software release, 2026. https://github.com/leanprover/lean4/releases/tag/v4.37.0

[24] Mario Carneiro and contributors. *Lean4Lean*. Lean release bundle source, tag `lean4-bundle-4.35`, 2026. https://github.com/Kha/lean4lean/tree/456abe5015fc8f54ea595561fc39523d7733c93f

[25] Chris Bailey and contributors. *Nanoda*. Version 0.4.31, 2026. https://github.com/ammkrn/nanoda_lib/tree/8de7e0c4ed3052745a7f8725164efd9e76d84c56
