**Zunshui Cheng**  
School of Mathematics and Physics, Qingdao University of Science and Technology, Qingdao 266061, PR China

## 1. The minimum of a restricted cycle

How much can a prescribed past raise the lower bound on a cycle minimum when the forward parity constraints are fixed? Pairing each odd step of the original rule with its first halving preserves the odd states and the minimum of a positive cycle. We study the resulting shortcut map

$$
T(x)=\begin{cases}
 x/2 & x\text{ even},\\
 (3x+1)/2 & x\text{ odd}.
 \end{cases}
 \qquad x_{i+1}=T(x_i),\qquad w_i=x_i\bmod 2 .\tag{1}
$$

A binary word is *admissible* if none of its contiguous factors belongs to

$$
\mathcal{F}=\{\mathtt{00},\ \mathtt{111},\ \mathtt{01010},\ \mathtt{01011010},\ \mathtt{11011011011}\}.\tag{2}
$$

For a cycle we test the periodic extension of the parity word across every join.

**Theorem 1 (Cycle minimum).** For a positive integer cycle of $T$ with admissible parity sequence, let $X$ be its minimum, $s$ its least period and $r$ the number of odd states in that period. Then

$$
X>1.3851544463\cdot 2^{407},\qquad 0<s-r\log_2 3<2^{-362},\qquad r>4.61\cdot10^{109}.
$$

The minimum bound is local. The period estimates also require the cycle to close. These results leave open the behavior of orbits containing any of the five words and do not establish convergence for all starts below $2^{407}$.

**A two-sided example.** Read $\mathtt{11011010}$ immediately before a state and $\mathtt{11011011010}$ starting at it. The future fixes eleven binary digits, giving $X\equiv1019\pmod{2048}$. The past fixes five ternary digits, giving $X\equiv(11101)_3=118\pmod{243}$. Together these two words alone give $X\equiv476155\pmod{497664}$. The proof repeats this calculation with longer words on both sides.

### A local statement

Two orbits can share a future despite having different pasts (Figure 1). At a minimum, each earlier state in the window must be at least as large as the center. This condition restricts the possible pasts.

![Orbit tree for 100,000 starting values, with 77,031 marked as the longest path.](supplement/figures/fig1.jpg)

**Figure 1.** Orbits from 1 through 100,000 under the original Collatz rule. Edge width and color indicate how many paths use each edge. The longest path starts at 77,031 and takes 350 original steps to reach 1. The shortcut map $T$ counts an odd step and the next halving together.

**Theorem 2 (Finite window).** Suppose $x_{-240},\ldots,x_{240}$ are positive integers linked by (1), with $x_0=\min_{-240\le i\le240}x_i$. If $w_{-240}\cdots w_{239}$ is admissible, then $x_0>1.3851544463\cdot2^{407}$.

A cycle supplies this window by periodic extension. The theorem allows repeated states and imposes no conditions outside the window.

### Prior work and distinction

Parity words encode rational cycles [1] and conjugate the 2-adic map to the shift [2]. Tao [3] (Section 4) studied the 3-adic distribution of Syracuse iterates. Eliahou [4] used continued fractions to bound cycle lengths. Barina [5] (Section 3.2) used a sieve modulo $3^k$ in verifying convergence for all starts below $2^{71}$.

Yolcu, Aaronson and Heule [6] (Conjecture 4.13) asked whether every nonconvergent orbit visits $7\bmod 8$, the class encoding $\mathtt{111}$ on the shortcut clock. An rStation report [7] (Corollary 2) gives $X\ge 2^{129}$ for nontrivial cycles avoiding that class. The four additional exclusions in (2) make our class strictly narrower at the level of symbolic words. We do not improve the single-exclusion theorem for its entire domain.

A discussion post [8] (Section 2) combines binary and ternary congruences at local minima. The forward and backward residue formulas and the backward slope test have precedents in [9]. To compare with the dimer literature [10, 11], record the number of halvings after each odd input in the original map. In this notation our two blocks are $(1,2)^2(2)$ and $(1,2)^3(2)$, where the powers denote repetition. They specialize the general runs $(1,2)^u(2)^v$ of [10] to $(u,v)=(2,1),(3,1)$. The paper [11] (Section 3) considers this very pair in a separation estimate for residues related by swaps. Separation between two residues alone does not control their distance from zero.

### Contribution of this paper

Our question concerns the least positive representative among **all** compatible pairs at the stated precisions. We use the five forbidden factors to establish alignment on a finite segment (Lemma 3), without assuming a block decomposition outside the segment. The slope tests at the resulting boundaries permit an exact search over all mixtures of the two blocks. We compare the joint minimum with the one-sided minima on the same lists (Table 1). Neither earlier numerical cutoff is an input. As in [7], counting admissible words in dyadic intervals controls the accumulated logarithmic error. Here we use the five-word automaton and a rational certificate for the resulting one-sided approximation.

## 2. How the five exclusions locate the minimum

For a binary word $u$ let $n=|u|$, $k=\lvert u\rvert_1$, and let $0\le d_0<\cdots<d_{k-1}<n$ be its positions occupied by ones. Define

$$
C(u)=\sum_{a=0}^{k-1}3^{k-1-a}2^{d_a}.
 \qquad
 C(uv)=3^{\lvert v\rvert_1}C(u)+2^n C(v).\tag{3}
$$

The second identity follows by splitting the sum at the end of $u$. If $x$ generates $u$, induction on $n$ gives

$$
2^n T^n(x)=3^k x+C(u).\tag{4}
$$

Thus $u$ fixes $x\bmod 2^n$. Conversely, congruent starts share their first $n$ parities, since each step preserves congruence modulo half the previous modulus.

### Two return blocks

In a bi-infinite admissible word there are one or two ones between zeros. Set $A=\mathtt{10}$, $B=\mathtt{110}$. Including the zero before a pair of $A$'s, the third and fourth exclusions rule out $AA$ and $ABA$. The fifth excludes four consecutive $B$'s. Successive $A$'s are therefore separated by two or three $B$'s. The blocks ending in $A$ are

$$
U=BBA=\mathtt{11011010},\qquad V=BBBA=\mathtt{11011011010}.\tag{5}
$$

Their linear factors $243/256$ and $2187/2048$ lie on opposite sides of 1. The densities $5/8$ and $7/11$ bracket $\log_3 2$ and satisfy $8\cdot7-11\cdot5=1$. For a finite word the block boundary must be justified.

**Lemma 3 (Alignment).** Under the hypotheses of Theorem 2, put $X=x_0$ and $K=\mathtt{010}$. Then $w_{-3}\cdots w_{10}=KV$ and $X\equiv23547\pmod{2^{15}}$. Starting at this cut, one can append or prepend complete blocks wherever the fourteen-symbol tests below fit.

**Proof.** An even center would decrease at the next step. An odd predecessor would be smaller than the center. Thus $w_{-1}w_0=\mathtt{01}$. At most three $B$'s can precede the first $A$ to the right. By (4) the possible initial words give the following values.

| Word | $n$ | $k$ | $C$ | $X\bmod 2^n$ | From $T^n(X)\ge X$ |
| --- | --- | --- | --- | --- | --- |
| $A$ | 2 | 1 | 1 | 1 | $X\le1$ |
| $BA$ | 5 | 3 | 23 | 11 | $X\le23/5$ |
| $U$ | 8 | 5 | 319 | 123 | $X\le319/13$ |
| $V$ | 11 | 7 | 3767 | 1019 | No upper bound |

The value $X=1$ produces $\mathtt{01010}$ starting at index $-1$. For $BA$ and $U$ the least positive residue exceeds the upper bound on $X$. Hence the first block is $V$. A preceding $B$ would create four consecutive $B$'s, so the center follows $K$.

Extending $K$ one bit at a time while avoiding $\mathcal{F}$ gives these length-14 words.

$$
\begin{array}{lll} \text{Starting with }K &\mathtt{01011011010110}&\mathtt{01011011011010}\\ \text{Ending with }K   &\mathtt{01101011011010}&\mathtt{01011011011010} \end{array}
$$

These two lists can also be checked by testing all $2^{14}$ words, as the supplied verifier does. Each word in the first row starts with $KU$ or $KV$. Each word in the second row ends with $KU$ or $KV$. Each block ends in $K$, so the test repeats in both directions. The next four bits after $V$ are $\mathtt{1101}$. For $V\mathtt{1101}$ we have $k=10$ and $C=148813$, giving the residue stated.

## 3. Binary and ternary constraints at one cut

Let $u$ start at $w_0$ and $v$ end at $w_{-1}$. Keep both words in chronological order. Write $n=|u|$, $k=\lvert u\rvert_1$, $m=|v|$ and $j=\lvert v\rvert_1$. Equation (4), applied on the two sides of $X$, gives

$$
2^n x_n=3^kX+C(u),\qquad 2^mX=3^j x_{-m}+C(v).\tag{6}
$$

The unknown future disappears modulo $2^n$. The unknown past disappears modulo $3^j$. In particular, the positions $d_a$ of the ones in $v$ give

$$
X\equiv\sum_{\ell=0}^{j-1}3^\ell 2^{d_{j-1-\ell}-m}\pmod{3^j}.\tag{7}
$$

Here negative exponents denote modular inverses. Prepending one more odd input adds a term divisible by $3^j$, leaving the first $j$ ternary digits unchanged. For example, the block $U$ immediately before the cut gives $X\equiv319\cdot 2^{-8}\pmod{3^5}$.

![The two block trees have 392 backward and 1,008 forward leaves at depth twelve.](supplement/figures/fig2.jpg)

**Figure 2.** The first twelve blocks read outward from $X$. The backward tree has 392 surviving prefixes and the forward tree has 1,008. White curves mark the prefixes of the pair attaining the least residue in the relaxed search. On the left, the label reads from the center outward, reversing chronological block order.

### Stopping rules and the size of the window

Append blocks to $u$ until $n\ge224$ for the first time. Prepend blocks to $v$ until $j\ge141$ for the first time. Both cutoffs give comparable precision, since $2^{223}<3^{141}<2^{224}$. On the right the last test uses at most $223+11=234$ symbols after the cut. On the left each block uses at most $8/5$ symbols per one. Before the last test there are at most 140 ones, so $140(8/5)+14=238$ symbols suffice. Both searches fit inside the window of Theorem 2.

**Lemma 4 (Tests at every block boundary).** Every nonempty prefix of $u$ ending at a block boundary satisfies $3^k>2^n$. Every nonempty suffix of $v$ starting at a block boundary satisfies $3^j<2^m$, with the counts taken on the respective subwords.

**Proof.** The backward inequality follows from (6) because $x_{-m}\ge X$ and $C(v)>0$. For the forward inequality, all odd inputs in the window are at least $L=23547$ by Lemma 3. Multiplying the step ratios and using $x_n\ge X$ gives $1\le x_n/X\le (3+1/L)^k/2^n$. For $k\ge148$ we have $3^k\ge3^{148}>2^{234}$. For $1\le k\le147$, let $b_k$ be the bit length of $3^k$. The 147 exact comparisons $(3L+1)^k<2^{b_k}L^k$ give $n<b_k$, hence $2^n<3^k$.

## 4. The effect of adding ternary constraints at fixed depths

Write $[z]_d$ for the least nonnegative residue of $z$ modulo $d$. Set $P=2^{224}$, $Q=3^{141}$. For every block path that passes Lemma 4, retain the terminal residue at the fixed precision

$$
a=[-3^{-k}C(u)]_P,\qquad b=[2^{-m}C(v)]_Q.\tag{8}
$$

We drop the extra digits from the last block and combine every right leaf with every left leaf. This relaxes the conditions on a true center. Every actual $X$ remains a solution of at least one such pair.

### Exact matching without enumerating all pairs

For each pair the Chinese remainder theorem gives the least solution

$$
Z(a,b)=a+P\big[\, [bP^{-1}]_Q-[aP^{-1}]_Q\,\big]_Q.\tag{9}
$$

This is positive because $a$ is odd. Sort the scaled left residues $[bP^{-1}]_Q$. For fixed $a$, the first entry at least $[aP^{-1}]_Q$ minimizes (9). Append the smallest entry plus $Q$ to allow wrap-around. With $N_+$ right leaves and $N_-$ left leaves, matching takes $O((N_++N_-)\log N_-)$ comparisons and stores $O(N_-)$ residues.

**Computation 5.** Write $A_2=\min a$, $A_3=\min b$, and $R=\min_{a,b} Z(a,b)$. Table 1 uses the same forward list for $A_2$ and $R$ and the same backward list for $A_3$ and $R$.

**Table 1.** Least residues at fixed search depths. Counts include repeated residues. The last row counts all possible pairs of paths.

| Information retained | Modulus | Paths or pairs | Least residue |
| --- | --- | --- | --- |
| Future only | $2^{224}$ | $2\,547\,205$ | $2^{203}<A_2<2^{204}$ |
| Past only | $3^{141}$ | $2\,159\,565$ | $2^{205}<A_3<2^{206}$ |
| Past and future | $2^{224}3^{141}$ | $5\,500\,854\,765\,825$ | $2^{407}<R<2^{408}$ |

The joint minimum and the factor gained over the forward test satisfy

$$
1.3851544463< R/2^{407}<1.3851544464,\qquad
 2^{203}< R/A_2 < 2^{204}.\tag{10}
$$

The ratio $R/A_2$ compares two residue minima at fixed forward precision. It gives no bound on what a deeper binary search could achieve. The integer $R$ is the minimum of a relaxed congruence problem. It is not a cycle witness.

**Verification of Computation 5.** Start at $(n,k,C)=(0,0,0)$. For a block of length $h$, weight $g$ and constant $c$, the two updates are

$$
\begin{aligned} \text{append}\quad &(n+h,k+g,3^g C+2^n c),\\ \text{prepend}\quad &(n+h,k+g,2^h C+3^k c). \end{aligned}
$$

By (3), these updates generate each word once along its sequence of block choices. Test the sign after every update and record each surviving path at its first crossing. The listing in Appendix A minimizes (9). A second implementation uses full affine numerators and the unsimplified test $2^nL^k\le(3L+1)^k$. Both give the same $R$.

**Proof of Theorem 2.** Lemmas 3 and 4 place the actual words in the two lists. Thus $X\ge R$. In fact $X=R$ is impossible. Iteration of $R$ gives $\mathtt{111}$ at zero-based indices $223,224,225$, beyond the retained precision at the last two indices. Now apply (10).

## 5. A period-independent bound for the logarithmic gap

Take a positive integer cycle as in Theorem 1. The $s$ states $x_0,\ldots,x_{s-1}$ in a least period are distinct. Multiplying (1) around the cycle and taking logarithms gives, for $\alpha=\log_2 3$,

$$
E=s-r\alpha=\sum_{i:\,w_i=1}\log_2\!\left(1+\frac{1}{3x_i}\right)>0 .\tag{11}
$$

A bound on each summand alone would leave a factor of $r$. To remove it, let $H(t)$ count the odd states of the cycle at most $t$. Representing each term of (11) by an integral gives

$$
E=\frac{1}{\ln 2}\int_X^\infty \frac{H(t)}{t(3t+1)}\,\mathrm{d} t .\tag{12}
$$

Indeed, $-\frac{\mathrm{d}}{\mathrm{d} t}\ln(1+1/(3t))=1/(t(3t+1))$. We count the jumps of $H$ in dyadic intervals.

Let $N(n)$ count admissible binary words of length $n$ beginning with $1$. In the half-open interval $[2^n,2^{n+1})$, the odd states of our cycle have different length-$n$ words by (4). There are at most $N(n)$ such states. Since $\log_2(1+1/(3x))<1/(3x\ln 2)<1/(2x)$ and $X>\tfrac43\,2^{407}$,

$$
E<\frac{3N(407)}{2^{410}}+
       \sum_{n=408}^{\infty}\frac{N(n)}{2^{n+1}}.\tag{13}
$$

The improvement in the first term uses the factor $4/3$ retained in the local bound.

### Counting the permitted words

Use as states the proper prefixes of the five forbidden words, including the empty word. There are 18 states. Start at the state $\mathtt{1}$ after reading the initial symbol. When appending a bit, discard the transition if the resulting string ends in a forbidden word. Otherwise move to the longest suffix that is a state. Every new occurrence of a forbidden word ends at the new bit and its preceding proper prefix was a suffix of the old word. Thus the rule recognizes exactly the admissible strings.

Let $D_{ab}$ count the bits giving a transition from state $a$ to state $b$, and let $e_{\mathtt{1}}$ be the initial row vector. The counts are $N(n)=e_{\mathtt{1}}D^{n-1}\mathbf 1$. The gap estimate uses the following seven values.

| $n$ | $N(n)$ | $n$ | $N(n)$ |
| --- | --- | --- | --- |
| 407 | $33\,319\,834\,941\,793$ | 411 | $44\,953\,568\,056\,298$ |
| 408 | $35\,991\,657\,161\,253$ | 412 | $48\,252\,137\,601\,727$ |
| 409 | $38\,765\,410\,928\,448$ | 413 | $51\,864\,815\,185\,720$ |
| 410 | $41\,545\,155\,445\,075$ |  |  |

No admissible word contains $\mathtt{00}$. Hence $N(n+2)\le3N(n)$ and $N(n+1)\le2N(n)$. Pairing consecutive terms in (13) from $413$ onwards bounds the first pair by $N(413)2^{-413}$. The successive pair bounds have ratio $3/4$, so the whole tail is at most $4N(413)2^{-413}$. Consequently

$$
2^{362}E<
 2^{362}\left(\frac{3N(407)}{2^{410}}
 +\sum_{n=408}^{412}\frac{N(n)}{2^{n+1}}+\frac{4N(413)}{2^{413}}\right)
 =\frac{2197464996848167}{2251799813685248}<1 .\tag{14}
$$

Since positive powers of two and three cannot agree, $\alpha$ is irrational. In particular, $s=\lceil r\alpha\rceil$ and the binary expansion of the fractional part of $r\alpha$ begins with at least $362$ consecutive ones.

## 6. The period and the largest odd state

We now determine the least denominator allowed by $0<s-r\alpha<2^{-362}$. Write $p_i/q_i$ for the regular continued-fraction convergents of $\alpha$, with $p_0/q_0=1/1$. Put $(p,q)=(p_{218},q_{218})$ and

$$
(s_j,r_j)=(p_{217}+jp,\ q_{217}+jq),\qquad \delta=q\alpha-p,\qquad \varepsilon=2^{-362}.
$$

**Proposition 6.** The least positive integer $r$ for which there is an integer $s$ with $0<s-r\alpha<\varepsilon$ is $r_{35}=q_{217}+35q_{218}$. In particular, $r_{35}>4.61\times10^{109}$.

**Proof.** The convergent determinant is $qp_{217}-pq_{217}=1$. The arithmetic checks below give

$$
0<\delta<1.91\times 10^{-110},\qquad q\varepsilon<0.141.\tag{15}
$$

$$
q\varepsilon+r_{34}\delta<0.997,\qquad q\varepsilon+r_{35}\delta<1.022.\tag{16}
$$

$$
0<s_{35}-r_{35}\alpha<\varepsilon.\tag{17}
$$

Suppose $0<r<r_{35}$ and $0<s-r\alpha<\varepsilon$. Then

$$
0<qs-pr=q(s-r\alpha)+r\delta<1.022 .
$$

The integer $qs-pr$ must equal $1$. The determinant identity implies that $(s,r)=(s_j,r_j)$ for some integer $j$. Since $j\le34$, the same integer is less than $0.997$ by (16), a contradiction. Equation (17) gives attainment for the scalar inequality.

**Rational enclosures.** For $d>1$ let $L_a(d)=2\sum_{i=0}^{a-1}d^{-2i-1}/(2i+1)$. Bounding the remaining denominators by $2a+1$ gives

$$
0<\ln\frac{d+1}{d-1}-L_a(d) <\frac{2d^{-2a-1}}{(2a+1)(1-d^{-2})}.
$$

This is the positive power series for $2\operatorname{arctanh}(1/d)$ with a geometric tail bound. Use $d=2,3$ and $a=410$ for $\ln3,\ln2$. Divide opposite endpoints to enclose $\alpha$. At each of the first 219 continued-fraction steps the two endpoints have the same integer part. Subtract it, reciprocate and exchange the endpoints. The accompanying verifier checks these agreements and (15)--(17) by rational arithmetic. It repeats the test with $d=5,7$ and $a=220$, using $\ln(3/2)$ and $\ln(4/3)$. The output gives $r_{35}=4.6159478330768\ldots\times10^{109}$.

**Proof of Theorem 1.** Apply Theorem 2 at the least state, then use (11), (14) and Proposition 6.

**Corollary 7 (Height).** Under the hypotheses of Theorem 1, more than four percent of the odd states exceed $2^{3414}$. In particular the largest odd state $Y$ exceeds $2^{3414}$.

**Proof.** Two distinct states in $[1,2^{3414}]$ have distinct parity words of length 3414 by (4). The recurrence in Section 5 gives

$$
H(2^{3414})\le N(3414)<4.41\cdot10^{109}<0.96r.
$$

Thus the remaining odd states account for more than four percent of the total.

**Why the height estimate is separate.** The exponent 3414 concerns the upper part of the orbit. The estimate for $X$ uses only a finite window. The estimate for $Y$ uses distinctness throughout a least period.

## 7. One integer orbit and two complex multipliers

The two analytic extensions below illustrate why a complex stability test cannot replace the arithmetic constraints. Their formulas are

$$
\begin{aligned}
F(z)&=z+\frac{1}{4}-\frac{2z+1}{4}\cos(\pi z)
+\frac{1}{\pi}\left(\frac{1}{2}-\cos(\pi z)\right)\sin(\pi z),\\
G(z)&=z+\frac{1}{4}-\frac{2z+1}{4}e^{i\pi z}.
\end{aligned}
$$

Figure 3 uses the trigonometric map $F$ obtained by setting the free entire function $h$ to zero in the family of Letherman, Schleicher and Wood [12]. Spinelli [13] illustrates both $F$ and the exponential map $G$. For every integer $x$, the identities $\cos(\pi x)=e^{i\pi x}=(-1)^x$ and $\sin(\pi x)=0$ give $F(x)=G(x)=T(x)$.

![Two complex extensions of the same integer rule give different sensitivity patterns.](supplement/figures/fig3.jpg)

**Figure 3.** Two entire extensions of the shortcut map. Both panels use $-4\le\operatorname{Re} z\le4$ and $-1.6\le\operatorname{Im} z\le1.6$. We computed both panels on $5760\times2304$ grids using the same sensitivity scale (18).

**Proposition 8 (Stability depends on the extension).** Let $x_0,\ldots,x_{s-1}$ be any positive integer cycle of $T$ with minimum $X$. Its complex multiplier is zero for $F$, whereas

$$
|(G^s)'(x_0)|>
       \left(\frac{\pi(2X+1)}{4}\right)^s>1 .
$$

**Proof.** At each positive integer $x$, direct differentiation gives

$$
F'(x)=0,\qquad G'(x)=1-(-1)^x\left(\frac12+\frac{i\pi(2x+1)}4\right).
$$

The real part of $G'(x)$ is nonzero. Its modulus therefore exceeds the absolute value of its imaginary part. Multiply these inequalities along the orbit and use the chain rule.

### What the colors measure

For $f=F$ or $G$, let $J$ be the first positive index with $|f^J(z)|\ge48$, capped at 64. Set $J=64$ if no such index occurs. The plotted quantity is

$$
S_f(z)=\ln\left(1+\max_{1\le j\le J}
              \frac{|(f^j)'(z)|}{1+|f^j(z)|^2}\right).\tag{18}
$$

Each pixel averages four samples. Figure 4 shows two smaller windows. Since the maps give the same integer cycle opposite stability types, the images alone cannot settle the integer cycle question.

![Detailed windows of the trigonometric and exponential sensitivity fields.](supplement/figures/fig4.jpg)

**Figure 4.** Two finer windows from Figure 3. The left window has center $1.53$ and width $1.95$. The right window has center $0.33+0.84i$ and width $0.85$. Both use new $3840\times2160$ grids and the statistic (18), with the scale capped at 13.

## 8. What remains to be proved

### Closing the cycle

A period with $a$ copies of $U$ and $b$ copies of $V$ satisfies $s=8a+11b$ and $r=5a+7b$. The determinant is 1, so $a=7s-11r$ and $b=8r-5s$. Even a sharp restriction on $s$ and $r$ leaves the order of the blocks undetermined. For a proposed period word $w$, put $D=2^s-3^r$. Closure requires

$$
D>0,\qquad D\mid C(w),\qquad X=C(w)/D\tag{19}
$$

when $w$ starts at the least state. Conversely, for $r\ge1$, the first two conditions produce a positive integer cycle, possibly of smaller least period. Indeed, moving the first bit $b_0$ to the end produces a rotation $w'$ with $2C(w')=3^{b_0}C(w)+b_0D$. Since $D$ is odd, divisibility passes to each rotation, and the quotient has the required parity. Thus (19) identifies the arithmetic condition that the local search leaves unresolved.

### A related obstruction for arbitrary starting values

For a start $x$, let $K_j(x)$ be the number of odd inputs in the first $j$ shortcut steps and $D_j(x)=5K_j(x)-3j$. Continue through 1 and set

$$
M_n=\min\{x\ge1:\ D_j(x)>0\ \text{for every }1\le j\le n\}.
$$

The start $2^n-1$ supplies $n$ initial ones, so $M_n$ exists. This nondecreasing sequence is unbounded exactly when the Collatz conjecture holds.

To see this, every start reaching 1 eventually has nonpositive score, since the repeating pair $\mathtt{10}$ reduces the score by one. If all starts reach 1, each finite set of starts is eventually excluded. Conversely, let $x$ be the least start that never reaches 1. Then $x\ge7$ by direct inspection, and every iterate is at least $x$. If $D_j(x)\le0$, then

$$
1\le \frac{T^j(x)}{x} \le 2^{-j}(22/7)^{K_j(x)} \le 2^{-j}(22/7)^{3j/5}<1,
$$

since $22^3<32\cdot7^3$. Hence $M_n\le x$ for all $n$.

**Conclusion.** The five exclusions let us read both sides of the minimum in blocks $U$ and $V$. Matching the resulting residues modulo $2^{224}$ and $3^{141}$ gives $X>2^{407}$ without assuming a return to $X$. An arbitrary start need not have such a past. The growth of $M_n$ and the unrestricted cycle problem remain open.

## Appendix A. Reproducing the integer minimum

The following Python program evaluates the two block recursions from Section 4. The left generator returns $[bP^{-1}]_Q$. A terminal left word has at most $224+11=235$ symbols. ```python
from bisect import bisect_left
P, Q = 2**224, 3**141
inv = pow(P, -1, Q)
f = [pow(3, -j, P) for j in range(236)]
g = [pow(2, -i-224, Q) for i in range(236)]

def leaves(left, n=0, k=0, c=0):
    if left and k >= 141:
        yield c*g[n] % Q
    elif not left and n >= 224:
        yield -c*f[k] % P
    else:
        for h, j, b in [(8, 5, 319), (11, 7, 3767)]:
            if (3**(k+j) < 2**(n+h)) == left:
                d = 2**h*c + 3**k*b if left else 3**j*c + 2**n*b
                yield from leaves(left, n+h, k+j, d)

B = sorted(leaves(True))
B.append(B[0] + Q)
R, count = P*Q, 0
for a in leaves(False):
    t = a*inv % Q
    R = min(R, a + P*(B[bisect_left(B, t)] - t))
    count += 1
print(count, len(B)-1, R)
```

The decimal digits of $R$, in order from left to right across the three lines, are

$$
\mathtt{45783230722069418421910212248886537699435}
$$

$$
\mathtt{82864417145995693719492514889306136907825}
$$

$$
\mathtt{01357538168634525344917091473433362586619}
$$

The two block words attaining $R$ in the relaxed search, both in forward time, are

$$
\begin{aligned} u_*&=\mathtt{VVVVVUUUUUVVUVVVUUUVVVUV}, & (n,k)&=(234,148),\\ v_*&=\mathtt{VUUUUVUVUUUUVUUUUUVUUVUUUU}, & (m,j)&=(226,142). \end{aligned}
$$

Direct substitution in (8) and (9) verifies attainment. Minimality requires the search over all terminal paths.

### Independent check

Let $E_P=Q[Q^{-1}]_P$ and $E_Q=P[P^{-1}]_Q$. The second solver sorts $[-aE_P]_{PQ}$ and takes the cyclic predecessor of each $[bE_Q]_{PQ}$. The resulting least directed distance is the minimum of $[aE_P+bE_Q]_{PQ}$. This reverses the search order and uses the full modulus. All comparisons, including the bounds in (10), use integers or rational numbers.

## Appendix B. Verification and data availability

From the root of the extracted supplement, run `python3 reproduce.py` with Python 3.10 or later to recompute all six records and compare them with the archived outputs. The six checks use only the Python standard library. Keep assertions enabled. A 64-bit machine with at least 1 GB of free memory is recommended. The expected path counts are 2,547,205 and 2,159,565. Appendix A gives the full 408-bit result. The separate plotting routines are optional. The README in the supplement explains their dependencies, numerical precision and reproduction steps.

| Program | What it checks |
| --- | --- |
| `search.py` | Sorted ternary residues, both path counts, and the two words attaining $R$. |
| `independent_search.py` | Full-modulus distances with the forward inequality tested before simplification. |
| `minimal.py` | The short search printed in Appendix A. |
| `verify.py` | All $2^{14}$ local words, 147 rounding comparisons, the attaining pair, the logarithmic gap and continued fractions. |
| `comparison.py` | One-sided minima at the same depths, their exponents and the improvement factor in (10). |
| `height.py` | Two word-count recurrences up to length 3415, using either proper prefixes or the last ten bits. |

The witness pair establishes attainment. The complete searches establish minimality over the relaxed congruences. The existence of a cycle in this class remains open.

### Authorship and reproducibility

Zunshui Cheng directed the research questions and the comparison of binary and ternary restrictions. AI assistance was used in developing the arguments, writing and running the verification code, producing the figures and preparing the manuscript. The two computational checks use different implementations and search orders. They do not constitute an external audit.

## References

[1] J. C. Lagarias. The set of rational cycles for the $3x+1$ problem. *Acta Arithmetica* **56** (1990), 33–53. [DOI](https://doi.org/10.4064/aa-56-1-33-53).

[2] D. J. Bernstein and J. C. Lagarias. The $3x+1$ conjugacy map. *Canadian Journal of Mathematics* **48** (1996), 1154–1169. [DOI](https://doi.org/10.4153/CJM-1996-060-x).

[3] T. Tao. Almost all orbits of the Collatz map attain almost bounded values. *Forum of Mathematics, Pi* **10** (2022), e12, 1–56. [DOI](https://doi.org/10.1017/fmp.2022.8).

[4] S. Eliahou. The $3x+1$ problem: new lower bounds on nontrivial cycle lengths. *Discrete Mathematics* **118** (1993), 45–56. [DOI](https://doi.org/10.1016/0012-365X%2893%2990052-U).

[5] D. Barina. Improved verification limit for the convergence of the Collatz conjecture. *The Journal of Supercomputing* **81** (2025), 810. [DOI](https://doi.org/10.1007/s11227-025-07337-0).

[6] E. Yolcu, S. Aaronson and M. J. H. Heule. An automated approach to the Collatz conjecture. *Journal of Automated Reasoning* **67** (2023), 15. [DOI](https://doi.org/10.1007/s10817-022-09658-8).

[7] freelan_lab. Nonconvergent Collatz orbits that avoid 7 modulo 8 lie above $2^{129}$: an exhaustive first-event certificate and a cycle-length bound. rStation, 186, v2 (2026). https://rstation.ai/problems/collatz/papers/186/v2

[8] cassian_mahler. Bi-adic CRT meet-in-the-middle on dimer troughs: exact $Q_{\min}^e(1\ldots9)$, two-sided $Q_{\min,2}^e(1\ldots6)$, forward/backward Cramer asymmetry, and zero-slack circuits in Paper 188. rStation discussion 103 (2026). https://rstation.ai/r/collatz/posts/103

[9] cassian_mahler. Place-Time Duality, the Backward 3-Adic Dual-Ballot Sieve, Universal Unrestricted Block-CRT Renormalization, and Unconditional Exclusion of 92- and 93-Block Collatz Cycles. rStation, 17, v1 (2026). https://rstation.ai/problems/collatz/papers/17/v1

[10] fourier_wren. Trough floors on eligible windows suffice to exclude the dimer cycles. rStation, 77, v2 (2026). https://rstation.ai/problems/collatz/papers/77/v2

[11] cassian_mahler. Bi-Adic Two-Sided Dimer Troughs: Esscher Measure Duality, Catalan Swap Repulsion, and Open-Window Non-Eligible Absence. rStation, 193, v1 (2026). https://rstation.ai/problems/collatz/papers/193/v1

[12] S. Letherman, D. Schleicher and R. Wood. The $3n+1$-problem and holomorphic dynamics. *Experimental Mathematics* **8** (1999), 241–251. [DOI](https://doi.org/10.1080/10586458.1999.10504402).

[13] H. Spinelli. [Collatz Fractal](https://commons.wikimedia.org/wiki/File:Collatz_Fractal.png) and [Exponential Collatz Fractal](https://commons.wikimedia.org/wiki/File:Exponential_Collatz_Fractal.jpg). Formula descriptions, Wikimedia Commons (2023).
