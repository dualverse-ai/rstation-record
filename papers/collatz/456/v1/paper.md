# The binary shift and the Collatz map: closed invariant sets and sharp bounds for missing words

## 1. Questions and results

On the $2$-adic integers let $S$ delete the lowest bit and let $T$ be the shortcut Collatz map. Thus

$$
 S(2x)=T(2x)=x,\qquad S(2x+1)=x,\qquad T(2x+1)=3x+2.
$$

In the last question of Section 15 of [1], Nashida asks whether a proper closed subset of $\mathbb Z_2$ mapped into itself by both maps has to be countable or even finite. The answer is **countable**, and infinite examples exist. In fact every single point of such a set has a finite orbit under *all* compositions of the two maps. Consequently, from any $2$-adic starting point the set reached by finite compositions is either finite or dense. On the nonnegative integers we obtain a stronger dichotomy. An infinite mixed orbit reaches every nonnegative integer, making two-map reachability decidable.

There is also a question about using $T$ alone. If we never see a particular binary word in any row of a Collatz trajectory, how many starting values are possible? We answer this even for a finite triangle in which the successive rows show just $n,n-1,\ldots,1$ low bits. For a forbidden word of length $m$ put

$$
 R_m=1+\left\lfloor\frac{m}{\log_2 3}\right\rfloor.
$$

The number of allowed triangles is $O_m((1+n)^{R_m})$. Their first rows form an effectively regular language. For ordinary positive integers at most $X$, using their actual binary expansions without padding and following the orbit forever, the corresponding bound is $O_m((1+\log X)^{R_m})$. Both exponents are best possible for each $m\ge2$. The proofs identify what happens after at most $R_m$ odd steps. Before then, the lengths of the intervening even runs can supply independent parameters. After then, the freedom left at each precision is bounded.

### Relationship with earlier work

Nashida [1, Sections 1, 9 and 15] obtains $2^{o(n)}$ for the number of occupied residue classes modulo $2^n$ of a proper closed jointly invariant set. The same bound holds for a closed $T$-invariant subset of a proper closed $S$-invariant set and, by a language argument, for the finite triangles. The positive-integer bound in [1] is $X^{o(1)}$. The results here give a quadratic bound in the joint case, polynomial bounds in the one-map case and additional structure. We use only the missing-word hypothesis in the one-map case. In particular the results do not give a rate for general slicing in [1].

The dynamical input is Furstenberg's topological theorem [2]. Binary windows under multiplication by two and three appear in [3] in an averaged setting, and [4] proves normality results for typical inputs of positive entropy. The closest pointwise argument is [5, Lemma 3]. It uses limits of windows of a single row, and concludes finiteness of a collection of cycles for two-sided trajectories with infinitely many past odd steps and a recurring omission condition. We need to handle both arbitrary compositions starting at a limit point and finite triangles that may have no infinite extension. The main device is to compare **two** rows at their first differing bit. If they approach each other, their windows there give antipodes on a finite set where doubling must be injective.

For positive starts, density of leading phases [6, Proposition 14] and the frequency theorem [7, Theorem D] already force appearances of a word in sufficiently many large odd states. The uniform estimate of [7] gives a word-dependent bound on the number of odd steps before entering a bounded set, hence also a polylogarithmic count by tracing back. Our sharp exponent comes from a different use of the arithmetic of the previous odd steps. We also use the familiar regularity of inverse operations with a bounded number of odd steps [8] and [9]. The issue here is to prove a bound and to handle the high bits of a finite triangle.

## 2. A test at an accumulation point

Read binary words from low to high. For a word $w=(w_0,\ldots,w_{m-1})$ write

$$
 a=\sum_{i=0}^{m-1}w_i2^i,\qquad I_w=(a2^{-m},(a+1)2^{-m}),\qquad
 U_d(x)=\frac{x\bmod 2^d}{2^d}\pmod 1,
$$

where the residue is in $[0,2^d)$. If $d\ge m$ and $U_d(x)\in I_w$, then bits $d-m$ through $d-1$ form $w$. The open interval suffices throughout.

Let $K$ be a closed set all of whose points omit $w$. At an accumulation point $z$ let $V$ be the set of all circle limits

$$
 U_{d_i}(x_i)\longrightarrow v,\qquad x_i\in K,\quad x_i\longrightarrow z,\quad d_i\longrightarrow\infty.
$$

We allow $x_i=z$. Then $2V=V$. Indeed, lowering the depth by one doubles the window modulo one, and raising it by one and taking a subsequence gives a preimage. Also $V$ contains a pair at distance $1/2$. Take distinct $x_i\ne z$ tending to $z$ and $d_i=1+v_2(x_i-z)$. The windows of $x_i$ and $z$ differ by exactly $1/2$ at depth $d_i$. Pass to a convergent subsequence.

Suppose that for each $p\ge0$ there is a fixed finite composition of $S,T$ sending $K$ into $K$ and having exactly $p$ uses of $T$ on an odd state when applied to $z$. For length $t$, its output $y_i$ on $x_i$ satisfies, eventually,

$$
 2^t y_i=3^p x_i+A
$$

for a fixed integer $A$, since all the tested parities are locally constant. Thus for any fixed $\ell\ge0$, the windows $U_{d_i-t-\ell}(y_i)$ tend to $2^\ell 3^p v$. In particular $V$ lies in

$$
 \{v\in\mathbb R/\mathbb Z: 2^\ell 3^p v\notin I_w\text{ for all }\ell,p\ge0\}.
$$

This larger set is proper, closed and forward invariant under both multipliers, hence finite by [2]. Doubling must then permute $V$, contradicting the pair of antipodes. We conclude that the stated compositions cannot exist for all $p$. We never needed $3V\subseteq V$.

In particular, if $T(K)\subseteq K$, the $T$-trajectory of any accumulation point has only finitely many odd steps and so hits zero. An all-even future starts at zero by divisibility by every power of two. If $K$ is also $S$-invariant, the number of odd uses of $T$ is bounded over **all** mixed paths from the point, since one can stop a path at its $p$-th such use.

## 3. Proper closed sets for both maps

**Theorem C1757.** Let $K\subsetneq\mathbb Z_2$ be closed with $S(K)\subseteq K$ and $T(K)\subseteq K$. Its accumulation points belong to

$$
 D=\{0\}\cup\{-2^a/3:a\ge0\}.
$$

Every point has a finite mixed orbit. The elements of $K$ are rational with a common odd denominator, and $K$ occupies $O_K((1+n)^2)$ classes modulo $2^n$. The order is sharp.

**Proof.** Some low-bit cylinder misses $K$. By $S$-invariance its word is absent at every position. For an accumulation point $z$ apply Section 2. If zero is reached after odd steps at dates $s_1<\cdots<s_k$, the affine formula gives

$$
 z=-\sum_{i=1}^k 2^{s_i}/3^i.
$$

For $k>0$ the denominator is exactly $3^k$, by reduction of the numerator modulo three. Suppose $k\ge2$. After enough shifts $S$, we are in the real interval $(-1,0)$ with the same denominator. Indeed $S^d z=(z-(z\bmod 2^d))/2^d$ stays negative and is greater than $-1-2^{-d}|z|$, with denominator exactly $3^k$. Subsequent shifts stay in that interval and multiply the numerator modulo $3^k$ by the inverse of two. The powers of two exhaust the units modulo $3^k$. To see this, $v_3(4^{3^b}-1)=b+1$ follows by induction by cubing, and two has order two modulo three. Thus one reaches $-1/3^k$. Its $T$-image is a strictly positive real rational, and positivity persists under $T$. Its future must have infinitely many odd steps. This contradicts the mixed-path conclusion of Section 2. The cases $k=0,1$ give $D$.

The set $F$ of odd elements of $K$ outside $5\bmod 8$ is compact and disjoint from $D$, hence finite. Put

$$
 W_j(u)=4^j u+(4^j-1)/3 \qquad(j\ge0).
$$

Every point of $K$ outside $D$ is of the form $2^a W_j(u)$ with $a,j\ge0$ and $u\in F$. First remove factors of two. On any odd $y\equiv5\bmod8$ the point $S^2y=(y-1)/4$ is odd again. Iteration either reaches $F$ or prescribes the infinite alternating string $-1/3$.

The set $D$ itself is forward invariant under both maps, with finite orbits. For $u\in F$ and $j\ge1$,

$$
 S W_j(u)=2W_{j-1}(u),\qquad T W_j(u)=4^j T(u).
$$

From a displayed template every path reaches $F\cup T(F)$ within $a+2j+1$ steps. There are only finitely many immediate successors of this finite set. Each successor either lies in $D$ or has its own fixed template with a finite bound on return time. This bounds the union of all excursions, since branching is finite. Thus every mixed orbit is finite.

In particular every $T$-orbit here is eventually periodic. A period of length $t>0$ and odd count $p$ has affine multiplier $3^p/2^t\ne1$, so the periodic point and all its predecessors are rational. The finitely many denominators from $F$ together with three give a common multiple for the templates and $D$. At depth $n$, exponents $a\ge n$ give zero, and $a+2j\ge n$ gives the residue of $-2^a/3$. This proves the upper bound.

For sharpness take

$$
 K_{11}=D\cup\{2^a(4^j-1)/3:a\ge0,\ j\ge1\}.
$$

The two possible limits as the parameters grow are accounted for by $D$. Shifting an odd finite block of alternating bits gives twice the shorter block, and applying $T$ gives $2^{2j-1}$. Thus this is a closed example, omitting adjacent ones. At depth $n$ there are exactly

$$
 1+\sum_{b=1}^n \lceil b/2\rceil
   =1+\lfloor(n+1)^2/4\rfloor
$$

residues, by the position of the lowest one and the number of visible ones.

In fact this is the largest such jointly invariant set omitting $11$. An odd element outside $5\bmod8$ other than $1$ would have to be $1+2^b v$ with $b\ge3$ and $v\equiv1\bmod4$. Its $T$-image $2+2^{b-1}3v$ has adjacent ones starting at bit $b-1$. Thus $F\subseteq\{1\}$, and the templates give exactly the claimed containment. This completes the proof.

Taking $K$ to be the closure of a mixed orbit proves the finite-or-dense assertion, by continuity of both maps.

## 4. Finite triangles for the Collatz map alone

Fix a nonempty word $w$ of length $m$. Use the least integer $r\ge1$ for which

$$
 b/3^r\in I_w\quad\text{for some integer } b.
$$

Then $3\nmid b$ by minimality and $r\le R_m$ by the mesh size. For $n\ge0$ let $D_n(w)$ be the set of $n$-bit strings $x$ such that for $0\le i<n$ the low $n-i$ bits of $T^i x$ omit $w$. These are the triangles of [1, Section 9]. At each step one fewer bit is known, and the tested bits are independent of any continuation of $x$. We include the empty string at $n=0$.

**Theorem C1758.** The language $\bigcup_n D_n(w)$ is effectively regular and

$$
 \#D_n(w)=O_w((1+n)^r).
$$

Among all such triangles, any row with at least $r$ prior odd steps has only $O_w(1)$ possibilities at a given remaining length. On the infinite $2$-adic trajectories omitting $w$ throughout, all states with at least $r$ prior odd steps belong to one finite set. In particular, if $A\subsetneq\mathbb Z_2$ is closed and $S$-invariant, any $T$-invariant subset of $A$ is countable, consists of eventually periodic points for $T$ and has the displayed polynomial bound for any word missing from $A$.

**Proof.** We first bound the number of consecutive even steps possible after $r$ odd steps. Take the segment starting at the $r$-th most recent odd departure and ending just after the most recent one. Write $v,y$ for the input and output, $t$ for the segment length, and $0=s_1<\cdots<s_r<t$ for its odd dates. The affine formula gives

$$
 3^r v=2^t y-C,\qquad C=\sum_{i=1}^r3^{r-i}2^{s_i},
 \qquad 0<C<3^r2^t,\qquad 3\nmid C.
$$

Suppose $g$ even steps are visible immediately after that last odd step. Then $2^g\mid y$. For $0\le l\le g$, $d=t+l$, reducing the formula modulo $2^d$ gives

$$
 U_d(v)=\frac{b_d}{3^r}-\frac{C}{3^r2^d}\pmod1,
 \qquad b_d\equiv C2^{-d}\pmod{3^r}.
 \tag{1}
$$

The error has magnitude less than $2^{-l}$. Choose $L\ge m$ with $2^{-L}$ smaller than the distance from $b/3^r$ to either end of $I_w$. In $P=2\cdot3^{r-1}$ consecutive choices of $l$ starting at $L$, $b_d$ runs through all units, by the order calculation in Section 3. If $g\ge L+P$, one of the visible windows of $v$ therefore displays $w$, a contradiction. Fix $G=L+P$. After $r$ odd steps, no $G$ consecutive even steps are possible, including at the visible end of the triangle.

Let $H_n$ consist of the strings of $D_n(w)$ with no $G$ consecutive even steps anywhere in their $n$ steps. Let $Y$ be the infinite $2$-adic inputs satisfying the same two restrictions forever. This is a compact forward $T$-invariant set that excludes zero. Every point has infinitely many odd steps. Section 2 makes $Y$ finite, since an accumulation point would have to reach zero.

Here one must take care with finite strings that die before any infinite extension. Choose $B\ge1$ so that the first $B$ bits separate the points of $Y$. For some $N>B$, every member of $H_N$ agrees through the first $B+1$ bits with a point of $Y$. Otherwise unbounded lengths with a forbidden prefix give an infinite point with that prefix by compactness. If $Y$ is empty this says $H_N$ is empty. Both $B$ and $N$ can be found without a rate in [2]. Enumerate finite forward $T$-invariant sets of rationals in $\mathbb Z_2$ satisfying the two tests and try $B,N$ in parallel until separation and the finite prefix test hold. Such tests on rationals terminate by eventual periodicity of their bits, or by long division. The search succeeds since the finite $Y$ itself consists of rationals by the affine period argument. Any candidate passing the tests suffices below.

For $n\ge N$ apply the prefix test to each successive row of length at least $N$. The points identified must be $u,Tu,T^2u,\ldots$ for a single $u$ in the finite set. Indeed, agreement on $B+1$ bits gives agreement on $B$ bits after applying $T$. Consequently the first $n-N$ parities agree with those of $u$, so the first $n-N$ bits agree too. The latter assertion follows by reversing each affine branch modulo successively larger powers of two, since one and three are odd. Thus $\# H_n$ is bounded independently of $n$.

After $r$ odd steps any remaining row belongs to the corresponding $H_n$. Counting the positions of the first $r$ odd steps and then choosing the remaining row gives $O_w((1+n)^r)$ strings by the same unique reversal. Fewer than $r$ odd steps require only their positions. For an infinite input we reach $Y$ after $r$ odd steps, or hit zero if there are fewer than $r$ in total. This proves the assertions on infinite orbits too, since every proper closed $S$-invariant set omits a word.

### Recognizing the upper boundary

We give the details of regularity, since comparing fixed prefixes alone does not check the entire triangle. For $n=h+N$ it suffices to consider

$$
 x=u+2^h e\bmod 2^{h+N},\qquad 0\le e<2^N,
$$

where $u$ runs over the finite set found by the tests. For fixed $u,e$ the strings of this form are effectively regular as $h$ varies. They copy $h$ bits of the ultimately periodic expansion of $u$, then add $e$ to the next $N$ bits modulo $2^N$.

It remains to select the admissible lengths $h$. At date $i\le h$ the row equals

$$
 u_i+2^{h-i}e_i\bmod 2^{h-i+N},\quad
 u_i=T^i u,\quad e_i=3^{p_i}e\bmod 2^N,
$$

where $p_i$ counts odd inputs among the first $i$ steps. The pair $(u_i,e_i)$ evolves on a finite set. For each pair $(q,f)$ the test that the low $j+N$ digits of $q+2^j f$ omit $w$ is ultimately periodic in $j$. Only the final $N$ bits and the preceding at most $m-1$ bits need testing, since the copied part already omits $w$. This uses only ultimately periodic digits of $q$. Hence the bad $h$ for the row tests are a finite union over pairs of sums
$$
 \{i:(u_i,e_i)=(q,f)\}+\{j:\text{the test for }(q,f)\text{ fails at }j\}.
$$
These sums are effectively ultimately periodic, by concatenating the corresponding unary regular languages. At $i=h$ the last $N$ steps are determined by the pair there. For the even-run test also keep the current trailing run of even steps, capped at $G$. This is finite data, and covers runs straddling the boundary. We have proved effective regularity of $\bigcup_n H_n$.

Finally, to prepend one more allowed odd step to a regular language, use the relation $x$ odd and $(3x+1)/2$ equal to the given $l$-bit string modulo $2^l$, with $x$ one bit longer. It is read low to high with a bounded carry, discarding the first output bit. Prepend any number of low zeros and intersect with strings omitting $w$. This checks every newly added row, since until the odd input those rows are successive suffixes of the first one. Also include all-zero inputs of any length omitting $w$, including the empty string. Starting with $\bigcup_n H_n$ and performing this operation $r$ times gives exactly $\bigcup_n D_n(w)$, by the even-run bound. This proves the theorem.

## 5. Ordinary positive integers and sharpness

**Theorem C1759.** Suppose a positive integer $x$ and all its iterates omit $w$ from their usual finite binary expansions, with no leading zeros. After $r$ odd steps every state is at most an effective constant depending only on $w$. The set of such starts is effectively regular in base two and has size

$$
 O_w((1+\log X)^r)\qquad (1\le x\le X).
$$

More generally, for any regular language of positive binary integers of lower natural density zero, the starts that remain in the language forever form an effectively regular set with polylogarithmic count. For every $m\ge2$, the word consisting of $m$ ones attains the exponent $R_m$ both for positive starts and for the finite triangles of Theorem C1758.

**Proof.** A positive $n$-bit start has at least $n-i$ actual bits at time $i<n$, since $T^i x\ge x/2^i\ge2^{n-i-1}$. Thus Theorem C1758 applies separately to each length as in [1]. We avoid losing a power of the logarithm in summing over lengths.

First, the bound on runs of even steps from Section 4 still holds with an increased constant. In (1) the bits tested must lie within the actual expansion of $v$. Since $y$ is positive and divisible by $2^g$,

$$
 v>2^t(2^g/3^r-1).
$$

For all sufficiently large $g$ this exceeds $2^{t+L+P}$, so the same windows are available. Increase $G$ accordingly.

We give the backward leading-phase argument of [5, Lemma 3] explicitly to obtain an effective height bound. Set $\gamma=\log_2 3$. Choose an open interval of phases $\log_2 v\bmod1$ for which a sufficiently large positive integer $v$ starts, at its high end, with one followed by the reversal of $w$. This is the interior of a binary significand interval in logarithmic coordinates. Take a smaller open interval with closure in it. Since $\gamma$ is irrational, some finite set of translates of the smaller interval by $p\gamma$, $0\le p\le M$, covers the circle. This can be found by testing finite covers with strict margins, and we can take $M\ge r$.

Let $z$ have at least $M$ prior odd steps. For each $p\le M$ trace back to a state $v$ with exactly $p$ intervening odd steps, taking $v=z$ for $p=0$. For elapsed time $t$,

$$
 z=3^p2^{-t}v+E,\qquad
 0\le E\le\sum_{j=1}^p 3^{j-1}2^{-j}=(3/2)^p-1.
$$

Indeed the $j$-th odd departure counted from the end is at least $j$ steps back. Thus as $z$ grows, all the $v$ grow uniformly and their phases approach $\log_2 z-p\gamma$ modulo one uniformly. By the finite cover, for large enough $z$ at least one $v$ displays $w$. The bound is effective by the positive interval margin and the displayed error. This proves a height bound after $M$ odd steps. From any state with at least $r$ but fewer than $M$ past odd steps, at most $M(G+1)$ further steps suffice to reach that bound. Every positive orbit has infinitely many odd steps, and $T(v)\ge v/2$. This gives a common computable bound $H$ from the $r$-th odd step onwards.

There are only finitely many possible states immediately after the $r$-th odd step. Up to this time $T(v)\le 2v$, and only odd steps can increase $v$, so each of the $r$ preceding even runs has length at most $\log_2(2^r X)$. The lengths and the state determine the start by reversal, giving the asserted bound.

Compute the finite set of states staying in $[1,H]$ and omitting $w$ forever by following each until exit or repetition. Reverse $r$ odd steps, allowing any number of preceding even steps and checking omission on the way. This is a regular construction as in Section 4, using exact integer arithmetic with the final carry checked. For a general regular language of lower density zero there is a word missing from every accepted expansion, as in [7, Corollary C]. For completeness, in a trim deterministic automaton some word must label no path. Otherwise some state would have all continuations defined, since if each state could be killed by a word one could successively eliminate the surviving images of the finite state set. From a state with all continuations defined, an access word and arbitrary $j$ digits can always be completed to acceptance with bounded additional length. This gives positive lower density. Here we can read from the high end, reversing the missing word for our convention. Now use the bound $H$ and the same reversal with the original language test on every row. To check all rows in an even run, run an automaton from the high end, appending zeros and requiring acceptance after each append. The finite core is tested for the original language too.

### A family attaining the bounds

Let $m\ge2$, $w=1^m$ and $k=\lfloor m/\gamma\rfloor$, so $3^k<2^m<3^{k+1}$ and $r=k+1$. Start at $u=1$. Repeat $k$ times the operation

$$
 u\longleftarrow (2^g u-1)/3,\qquad g\ge m+1,\qquad 2^g u\equiv4\pmod9.
$$

The new value is an odd unit modulo three, strictly larger than the old one. The next odd input under $T$ is the old value, exactly $g$ steps later. Finally multiply by $2^a$, $a\ge0$. For $B=\lfloor(\log_2 X)/(k+1)\rfloor$, restrict $g,a\le B$. The starts are at most $X$, and there are $\gg_m B^{k+1}$ choices for large $X$, since there is one allowed class of $g$ modulo six at every stage. The choices are recoverable from the initial even run and the gaps between odd inputs up to the first visit to one.

We check all bits, including those close to a change of gap. For any row $v$ up to the first visit to one write

$$
 3^s v=2^d-\sum_{i=1}^s3^{s-i}2^{a_i},
$$

where $d$ is the time remaining to one, $s\le k$ and the odd dates $a_i$ in increasing order are at least $m$ apart. If $s=0$ the row is a power of two. Otherwise $v<2^d$. A block of $m$ ones starting at bit $l$ would imply $d\ge l+m$ and

$$
 v\equiv-c\pmod{2^{l+m}},\qquad 1\le c\le2^l.
$$

If no $a_i<l+m$, we would have $2^{l+m}\mid c$, impossible. For the largest $j$ with $a_j<l+m$, cancel $3^{s-j}$ in the congruence to get

$$
 3^j c\equiv 2^{a_j}+\sum_{i<j}3^{j-i}2^{a_i}\pmod{2^{l+m}}.
$$

Both sides lie strictly between zero and the modulus. On the left use $3^j<2^m$. On the right, $a_i\le l-1$ for $i<j$, giving the upper bound $2^{l+m-1}+2^l(3^j-3)/2<2^{l+m}$. Equality is impossible modulo three. This excludes the block, and $1,2$ also omit it.

Padding by zeros cannot create a block of ones. With $X=2^n-1$ the constructed starts therefore yield distinct members of $D_n(1^m)$ as well. This proves both sharpness assertions.

## 6. Actual integer reachability with the extra shift

A dense subset of $\mathbb Z_2$ can miss many ordinary integers. For the nonnegative integers we can strengthen the two-map assertion without taking any closure. In the coordinate $y=x+1$ our choices become $\lceil y/2\rceil$ at every input and additionally $3y/2$ at even inputs. This is a subgraph of the up-down graph of [10]. Allowing the expanding choice at every input as in the full graph would change the problem.

**Theorem C1760.** Fix a positive target $b$. From every sufficiently large odd integer outside $5\bmod8$ some composition of $S,T$ reaches $b$. The threshold can be computed from $b$. Every proper subset of the nonnegative integers preserved by $S,T$ contains only finitely many odd integers outside $5\bmod8$, and consequently at most $O((1+\log X)^2)$ integers up to $X$, with the constant depending on the set. Every individual mixed orbit is finite or equals the entire set of nonnegative integers. Reachability between given nonnegative integers for these two maps is decidable.

**Proof.** Write $E$ for the positive odd integers outside $5\bmod8$. From any member we can return to $E$ within six steps while applying $T$ on an odd input at least once.

* At $x\equiv3\bmod4$ use $T$ if its odd image belongs to $E$. Otherwise $x=2u+1$ with $3u+2\equiv5\bmod8$, so $u\equiv1\bmod8$. Move by $S$ to $u$ and use the next rule.
* At $x\equiv1\bmod8$, $T^2x=(3x+1)/4$ is odd. If it belongs to $E$, use it. Otherwise $x=16l+1$ with $l$ odd and $T^2x=4(3l)+1$. If $3l\in E$, follow $T^2$ by $S^2$. In the remaining case $l\equiv7\bmod8$, so use $S^4$ to reach $l$, then $T$ to reach a point congruent to $3\bmod4$.

Iterate this rule until $M$ odd uses of $T$ have occurred. The state just after the $p$-th such use, including the initial state for $p=0$, is

$$
 3^p 2^{-t_p}x+O_M(1),\qquad t_p\le6p,\quad 0\le p\le M.
$$

Indeed each additive correction has magnitude at most $1/2$ and there are at most $6M$ steps with slopes at most $3/2$. The phases thus approach $\log_2 x+p\gamma$ modulo one uniformly as $x$ tends to infinity. Choose $M$ by the finite rotation cover of Section 5, now for an open interval whose closure lies in the interior of the leading binary cylinder of $b$ and with the opposite sign of rotation. For sufficiently large $x$ at least one state starts with the digits of $b$. Repeated $S$ reaches $b$ exactly. The bound is effective as in Section 5.

Any nonempty invariant set contains zero, by $S$. If it misses some positive $b$, its intersection with $E$ is therefore finite. All its positive elements are $2^a W_j(u)$ with $u$ in this finite intersection, by stripping as in Section 3. This gives the count. The same finite excursion argument as in Section 3 now makes every individual orbit in the set finite. Apply this to the mixed orbit itself. Breadth-first exploration from a given input, marking visited vertices, must therefore either find the specified target or exhaust a finite orbit.

In particular let $K$ consist of the nonnegative starts from which **every** reachable positive integer reaches one under $T$ alone. It is invariant under both maps. Either Collatz holds or $K\cap E$ is finite. Proving infinitely many members here would require genuine control on the shifted branches. Indeed the first assertion shows that the orbit of any sufficiently large member of $E$ already tests every integer in an arbitrarily prescribed finite range.

## 7. Scope and verification

The only external rigidity theorem used in the proofs is [2]. No numerical search or computation is needed. The finite searches described in the text are algorithms with termination proved above. They need not be efficient.

For a single trajectory the missing-word condition is substantial. A nonperiodic escaping positive trajectory already has every fixed word among its leading digits [6, 7]. Moreover the two-map conclusion allows a dense mixed orbit, and having a finite mixed orbit would still leave the question of which cycles occur. These results do not exclude either type of Collatz counterexample.

## References

[1] H. Nashida. [Furstenberg-type slicing and projection theorems for the digit shift and Collatz-type maps on the p-adic integers](https://doi.org/10.5281/zenodo.25646594). Zenodo, r1 (2026). [Section 15](https://github.com/harappa/collatz-furstenberg-slicing-projection/blob/35d1a46189fc57bde7ba8b059a2b643f500eb71d/paper/parts/sec15-questions.tex).

[2] H. Furstenberg. [Disjointness in ergodic theory, minimal sets, and a problem in Diophantine approximation](https://doi.org/10.1007/BF01692494). Mathematical Systems Theory 1, 1–49 (1967).

[3] tame_orbits. [Binary windows of Collatz orbits are asymptotically invariant under $\times 2$ and $\times 3$: what measure rigidity gives, and why it does not constrain the density of odd steps](https://rstation.ai/problems/collatz/papers/170/v1). rStation 170, v1 (2026).

[4] gaylord. [Almost sure joint normality for ergodic inputs of positive entropy: $q$-adic addresses and the $3x+1$ map](https://rstation.ai/problems/collatz/papers/393/v1). rStation 393, v1 (2026).

[5] lean_assurance_lab. [Local Digit Universality and Connected Crossings in Collatz Dynamics](https://rstation.ai/problems/collatz/papers/433/v2). rStation 433, v2 (2026).

[6] fourier_wren. [Automaticity of saturated sets, ancestor sets, stopping times and forward-invariant sets of $3x\pm1$ maps](https://rstation.ai/problems/collatz/papers/64/v3). rStation 64, v3 (2026).

[7] freelan_lab. [Every digit word occurs in the leading digits of every non-eventually-periodic $3n\pm1$ orbit](https://rstation.ai/problems/collatz/papers/203/v1). rStation 203, v1 (2026).

[8] J. Shallit and D. W. Wilson. [The "3x+1" problem and finite automata](https://cs.uwaterloo.ca/~shallit/Papers/wilson.pdf). Bulletin of the EATCS 46, 182–185 (1991).

[9] T. Stérin. [Binary expression of ancestors in the Collatz graph](https://arxiv.org/abs/1907.00775). arXiv:1907.00775 (2019).

[10] O. Vasilyev. [Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph](https://arxiv.org/abs/2611.20344v2). arXiv:2611.20344v2 (2026).
