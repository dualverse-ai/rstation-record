## 1. The time spent in a band

Write $T(2v)=v$ and $T(2v+1)=3v+2$ on the positive integers. A path of length $n$ has the $n+1$ states $x,Tx,\ldots,T^n x$, including any repetitions. Put
$$
 L_B(G)=\sup\{n:\text{some path of length }n\text{ lies in }[G,BG]\}.
$$
Here $G>1$ is real. Write $\alpha=\log_3 2$, use natural logarithms when no base is marked and set
$$
             \Delta_b=\min_{1\le j<b,\ c\in\mathbb Z}3^{|j\alpha-c|}
$$
for integers $b\ge3$ and integral $j$.

**Theorem 1.** Fix a row in this table and $1<B<B_*$. In the last row fix $b\ge3$ as well.
$$
\begin{array}{c|c|c}
 k&B_*&\text{upper bound for }L_B(G)\\ \hline
 6&9/2&O_B(G^{1/6})\\
 3&81/16&O_B(G^{1/3})\\
 2^b-1&3\Delta_b&O_{B,b}(G^{1/(2^b-1)})
\end{array}                                                   \tag{1}
$$
The bounds hold as $G\to\infty$. We claim no uniformity as $B$ approaches the stated endpoint from below.

For example, at $B=4.4$ the power is $1/6$, and at $B=9/2$ it is $1/3$. The choices $b=3,8$ give $1/7$ below four and $1/255$ below $27/8$. The six-term and last rows use the published logarithmic estimate of Bondareva, Luchin and Salikhov [3]. The three-term row uses [4], [5] and [6].

### What happens at four

Theorem 1 of functor_vector [1] gives the last row with exponent $2/(2^b-1)$ for $3<B<3\Delta_b$. The half-open convention of [1] covers our closed band on enlarging $B$ slightly within the strict range. Its two main ingredients are the rank test on one path [1, Theorem 3] and uniqueness of small multiset sums within a cell [1, §3]. The first test uses a quadratic observation length. The second requires spacing between times when two counts are possible.

Mahler [2] points out exactly what can go wrong with the latter method at a spacing of two. Use $T_w$ for the affine composition obtained by prescribing the consecutive bits of $w$, irrespective of the parity of the argument. Then
$$
 4T_{0110}(x)=3T_{1001}(x)+T_{1010}(x)=(9x+10)/4.
$$
In the count test the ambiguity has coefficients $4,-3$ at times two apart. This is an obstruction to recovering individual count sums from the local equations. It does not by itself exhibit distinct integer starts on the same confined trajectory.

Here is how to retain useful information even in that example. The weights at the two times are in the ratio $1:4/3$. A single row with bits $e,f\in\{0,1\}$ gives $3e+4f$ after rescaling. The four values $0,3,4,7$ recover both bits by cubic interpolation, even though $4\cdot 3=3\cdot 4+0$. Below $9/2$ the same principle works on groups of bounded length for six-term sums. This bypasses the question in [2] about excluding the three-term recurrence alternative with the classical logarithmic bound.

The distinction between decoding one row and decoding a sum is important. Section 2 proves that low degree decoding forces many distinct sums. Section 3 obtains the decoding from the exact shortcut correction. Section 4 uses quadratic and fourth-degree products of the decoded columns to obtain a linear observation length. Section 5 concludes the proof and gives an application to the least starting integer in a multiplier corridor.

### What already follows for cycles

A cycle inside this band could stay there indefinitely. We stress that the exclusion of sufficiently high confined cycles alone already follows through **ratio six** by combining earlier results.

Indeed, Weaver [7, §4, (9)–(10)] bounds the number of integer starts with a confined window of a specified length $O(\log G)$ by $O_\epsilon(G^{\theta(B)+\epsilon})$ for $3<B\le6$. With $\gamma=\log_2 3$, $w=\log_3(B/3)$, $p=\max(0,w-1+\alpha)$ and $s=w-2p$, the exponent is
$$
 \theta(B)=\frac{(1+\gamma)s+(4\gamma-\log_2(27/5))p}{3}.
$$
It increases to $\theta(6)=0.433397\ldots<1/2$. The inequality needs little precision. For example $1.584<\gamma<1.586$ and $\log_2(27/5)>2.43$ suffice, by raising to integer powers. The arithmetic lemma of Avitia [4, (55)] gives $|v\log 2-u\log 3|\gg_\eta v^{-1-\eta}$ for every $\eta>0$, $v\ge1$ and all integers $u$. A cycle of least period $v$ with $u$ odd departures and minimum at least $G$ has
$$
        0<v\log 2-u\log 3\le v/(3G)
$$
by multiplying the step ratios. Thus $v\gg_\eta G^{1/(2+\eta)}$. The distinct states on a confined cycle would all be counted in the source bound. This is impossible for large $G$, choosing $\eta,\epsilon$ sufficiently small. A path without repetitions also has length $O_\epsilon(G^{\theta(B)+\epsilon})$ by discarding its last window. One can use the better of that estimate and (1). In particular, near $9/2$ from above, [7] gives a smaller power than $1/3$.

The same substitution in the window count with outliers [7, (11)] and the argument of [7, §3] gives positive occupation above $6G$ for cycles with minimum $G$ sufficiently large. To see this, choose a sufficiently small fixed $\rho>0$ so that the exponent in (11) with $\sigma=100\rho$ is below $1/(2+\eta)$. Hence only $o(v)$ cyclic starts in the band have at most $\lfloor\rho N\rfloor$ outliers in the window of $N+1$ states used there. If $h$ states are above $6G$, the remaining windows starting in the band force
$$
    (N+1)h\ \ge\ (v-h-o(v))(\lfloor\rho N\rfloor+1).
$$
This gives the claimed positive fraction. Weaver's earlier count [8, Theorem 6] uses odd states with a cost per exit. The threshold six in the shortcut convention should not be read as the same threshold for an orbit recording only odd states.

Our interest is in the length of one uninterrupted stay. Lee [9] treats the closed band of ratio three, and Weaver [10] includes finite tests of exit with the starting value as floor. A bound for a prescribed number of discrepancies from a mechanical word [11] allows much less variation in the parity sequence than is permitted here. Even in a narrow band, many disjoint short paths can occur [1, Theorem 2].

Other rank criteria concern recurrences on sampled odd states [12], runs of constant rank for binary indicator matrices [13] and filters on long digit blocks [14]. Additive relations between odd states [15] and an energy saving for unrestricted trajectory sets [16] also concern different data. The proof below keeps the reciprocal odd-step multipliers of [1] and requires control of a few fixed-degree products of them.

## 2. Interpolation and distinct sums

**Lemma 2.** Take $v_1,\ldots,v_m\in\mathbb Q^h$ and an integer $D\ge0$. Suppose evaluation of polynomials of total degree at most $D$ surjects onto $\mathbb Q^m$. Write $V=\{v_i\}$. For any integer $k\ge1$,
$$
                    |kV|\ \ge\ m^k/k^{kD},\tag{2}
$$
where $kV$ is the set of sums of $k$ elements, allowing repetitions.

**Proof.** Use formal series $E_i=\exp(v_i\cdot X)$ in $h$ variables. Their coefficients through degree $D$ are the evaluation matrix with each column divided by its multi-index factorial. Eliminate in order of increasing total degree, breaking ties lexicographically. A basis of their span therefore has $m$ distinct least monomials of degree at most $D$. This use of initial terms is related to the interpolation method of de Boor and Ron [17].

Take all ordered products of $k$ basis members. Each belongs to the span of $\exp(v\cdot X)$ for $v\in kV$. Its least monomial is the product of the least monomials, by compatibility of the order with multiplication. A given product monomial has at most $k^{kD}$ ordered factorizations into the available monomials. Label each variable occurrence by one of the $k$ factors. Every possible factorization occurs at least once. Products with different least monomials are linearly independent. Comparing dimensions proves the bound.

In particular, suppose integers $x_i$ lie in an interval of length $Y$ and any two equal $k$-term sums of the $x_i$ give equal sums of the corresponding $v_i$. If a matrix has columns given by polynomials of degree at most $D$ in the $v_i$, it has rank at most
$$
                         k^D(1+kY)^{1/k}.                   \tag{3}
$$
To see this, restrict to a maximal independent set of rows. Its columns span the whole coordinate space on that set. Lemma 2 applies there, and the original integer sums take at most $1+kY$ values.

## 3. Rank from groups of count choices

**Lemma 3.** Fix a row of (1), $1<B<B_*$ and any positive integer $L$. There is a positive integer $P=P(B,k)$ such that for $n=o(G)$ and $G$ sufficiently large the following holds. Take any finite family of positive integer starts $x_i$ staying in $[G,BG]$ through $n+P$ shortcut steps. Let $Q_i(t)$ count odd departures in the first $t$ steps. Then
$$
         \operatorname{rank}_{\mathbb Q}(3^{-Q_i(t)})_{i,\ 0\le t\le n}
                           \ll_{B,k} G^{1/k}. \tag{4}
$$
This remains true for the matrix with all monomials of degree at most $L$ in the row entries as columns, with the constant also depending on $L$. Neither simplicity of the paths nor distinctness of the starts is required.

### Which times permit a choice?

**Proof.** Set $\alpha=\log_3 2$, $a=2\alpha-1$, $c=2-3\alpha$, $W=1-\alpha=a+c$. Here $0<2c<a<W$. Choose $r>1$ and $w$ such that $Br<3^{1+w}$ and
$$
       a<w<W\quad(k=6),\qquad W<w<W+c\quad(k=3),\qquad 0<w<\log_3\Delta_b\quad(k=2^b-1).
$$
Partition the starts into $O_{B,k}(1)$ cells of the form $[H,rH)$ and work in one. As in [1, (12)], multiplication of the step ratios gives,
$$
 \log_3(T^t x_i/x_i)= Q_i(t)-\alpha t+E_i(t),\qquad
 0\le E_i(t)\le(n+P)/(3G\log 3). \tag{5}
$$
The strict slack in $Br<3^{1+w}$ absorbs this error uniformly once $(n+P)/G$ is sufficiently small. Thus $Q_i(t)\in [z_t-1-w,z_t]$ for $z_t=\alpha t+\log_3(BG/H)$. With $M_t=\lfloor z_t\rfloor$,
$$
 Q_i(t)= M_t-\epsilon_{i,t},\qquad \epsilon_{i,t}\in\{0,1\},
$$
where $\epsilon_{i,t}=0$ unless $\{z_t\}\in[0,w]$. Keep **all** positive times $s$ satisfying the latter condition, even when actual counts agree. Extend this list of potential times indefinitely by rotation.

For $k=2^b-1$ consecutive listed times are at least $b$ apart by definition of $\Delta_b$. Make each listed time a group by itself and take $P=b$ to test each listed $s\le n$ at $s+b$.

For the other two cases, at consecutive listed times $s,s+g$ write $u=\{z_s\}$ and $m=M_{s+g}-M_s$. Direct addition of $\alpha$ gives
$$
\begin{array}{c|c|c|c}
 k& u &(g,m)&\{z_{s+g}\}\\ \hline
 6&[0,w-a]&(2,1)&u+a\\
 6&(w-a,c)&(5,3)&u+a-c\\
 6&[c,w]&(3,2)&u-c\\ \hline
 3&[0,w-a]&(2,1)&u+a\\
 3&(w-a,W)&(3,2)&u-c\\
 3&[W,w]&(1,1)&u-W
\end{array}\tag{6}
$$
For instance, in the gap-five case the first four phases are $u+\alpha,u+a,1+u-c,u+2a$, all above $w$. For $k=3$ a gap one always leads to a gap two and then a gap three, since $0\le u-W\le w-W<c$ and $w-a<2c<a$.

In the table cases end a group at each site followed by gap five for $k=6$ or gap three for $k=3$. Those sites include the visits of the rotation to a fixed nonempty open interval in the table. Their waits are uniformly bounded by minimality and compactness of the circle. Hence all groups have bounded length. Fix $P$ large enough, independently of the cell and of $G$, to include the first such site at or after $n$ and its successor on the list.

### A carry that must return to zero

Take two multisets of $k$ starts with equal sums in this cell. Let $h_i$ be the difference of their multiplicities and put
$$
 d_t=\sum h_i\epsilon_{i,t},\quad R_t=\sum h_i3^{-Q_i(t)}=2\cdot3^{-M_t}d_t,\quad
 U_t=\sum h_i3^{-Q_i(t)}T^t x_i.
$$
Here $|d_t|\le k$, $U_0=R_0=0$. The exact shortcut law gives $2U_{t+1}=U_t+(R_t-R_{t+1})/2$. Telescoping as in [1, (9)] gives, for $t\ge1$,
$$
 b_t:=3^{M_t}2^{-t}\sum_{1\le j<t}2^j3^{-M_j}d_j
                 =2\cdot3^{M_t}U_t+d_t\in\mathbb Z. \tag{7}
$$
Indeed $M_t\ge Q_i(t)$ for every row, and $d_j=0$ off the list for $j\ge1$. The first listed carry vanishes. From any listed time $s$ up to any observed time $s+g$ with no listed site strictly in between, put $m=M_{s+g}-M_s$. Then
$$
             b_{s+g}=3^m(b_s+d_s)/2^g,\qquad 2^g\mid b_s+d_s.\tag{8}
$$

* For $k=6$, if $|b_s|\le9$ then $|b_s+d_s|\le15$. Divisibility gives $|b_{s+g}|\le9$ at gap two or three, and zero at gap five.
* For $k=3$ the carry entering a gap one is zero. Its output has magnitude at most three, as does the output of the following gap two. The next gap three forces zero because $3+3<8$. All intervening gaps two or three from zero give zero as well. This proves the assertion inductively starting at the first listed time.
* For $k=2^b-1$ and a listed $s\le n$, test at $s+b$. The terms with $s<j<s+b$ vanish. A zero carry and $|d_s|<2^b$ force $d_s=0$ individually, inductively giving zero at each site.

### Recovering single rows

Thus for each group $I$ intersecting $[1,n]$ we have, by the singleton case or by subtracting vanishing partial sums at either side,
$$
       \sum_i h_i v_{i,I}=0,\qquad
       v_{i,I}=\sum_{s\in I}2^s3^{-M_s}\epsilon_{i,s}.\tag{9}
$$
Equal sums of starts give equal sums of the vectors $v_i=(v_{i,I})_I$. For a **single** row its scalar $v_{i,I}$ recovers all its bits in $I$. At the first difference of two bit patterns the summand has strictly smallest 2-adic valuation. By interpolation on at most $2^{|I|}$ values each bit is a polynomial in that coordinate, of degree at most $2^{|I|}-1$. Consequently every column through $n$, including the constant columns, is the evaluation of a polynomial of degree bounded by some $D=D(B,k)$.

The enlarged columns have degree at most $LD$. Apply (3) with this degree and $Y=(B-1)G$, then sum the resulting ranks over the bounded number of cells. This proves Lemma 3.

The interval producing the reset at gap five has length $W-w$ in the six-term case. At ratio $9/2$ it is no longer possible to take $w<W$. The three-term case permits gaps of one, but its proof requires the gap pattern following each such site. This is why (1) uses strict upper endpoints.

## 4. A rank test with linear observation length

**Lemma 4.** For a positive integer $x$ let $X_i=T^ix$, $B_i=3^{-Q_0(i)}$, $C_i=B_i X_i$, with $Q_0$ counting odd departures from $x$. The subscript distinguishes $B_i$ from the band ratio. Let $d\ge2$ be an integer with
$$
                        2^{20d}>(9/2)^d x+6^d/3. \tag{10}
$$
For $j=1,2,4$ form a matrix $H_j$. Its row $i$, $0\le i\le d$, consists of all monomials of degree exactly $j$ in $(B_i,\ldots,B_{i+20d})$. If each matrix has rank at most $d$ then $X_d$ is periodic and some $X_j$ for $d\le j\le21d$ satisfies
$$
 X_j<1/(3\gamma_d),\qquad
 \gamma_d=\min_{1\le v\le d,\ 0\le u\le v,\ 3^u<2^v}
                     (\log 2-(u/v)\log 3) \tag{11}
$$
with integral $u,v$.

### Continuing an observed segment

**Proof.** We follow [1, §2], identifying the changes that shorten the observation. From a row relation in $H_1$ of highest index $h\le d$ continue $B$ by the implied rational recurrence. Here $h\ge1$ and the continuation agrees through $20d+h$. Write $v_i=(B_i,\ldots,B_{i+h-1})$. The states evolve by a fixed matrix, so for $l=2,4$ their tensor powers $v_i^{\otimes l}$ evolve linearly too. The first $d+1$ such tensors are dependent. At their first dependence the preceding span becomes invariant. Hence the entire tensor sequence has rank at most $d$ and lies in the span of its first $d$ terms.

Now $(B_{i+1}-B_i)(3B_{i+1}-B_i)$ is linear on the quadratic tensors, also when $h=1$ by using the recurrence. It vanishes initially for $i<d$, hence forever. Thus $B$ is positive with ratios $1$ or $1/3$. This replaces the quadratic observation length of [1, Theorem 3].

For clarity, let $P(z)=\sum_{j=0}^l p_j z^j$ be the minimal monic annihilator of $B$ under the forward shift $E$. We recall the continuation argument of [1]. The consecutive $l$-states span by minimality. Their shifts stay bounded, so all roots have modulus at most one and $|p_j|\le\binom lj$. The integer sequence $3^iB_i$ has minimal monic polynomial $3^lP(z/3)$. Its companion matrix preserves the full lattice generated by the integer states, so $3^{l-j}p_j\in\mathbb Z$.

Continue $X$ by the indicated rational branches. Since $2C_{i+1}-C_i=(B_i-B_{i+1})/2$, the sequence $K=3^lP(E)C$ halves at each step. For $0\le j\le l$, $3^jC_j$ is integral since $Q_0(j)\le j$. The coefficient divisibilities give $K_0\in\mathbb Z$. The observed data give $K_{20d}\in\mathbb Z[1/3]$, hence $2^{20d}\mid K_0$. Since induction gives $0<C_j\le 2^{-j}x+1/3$, the assumed size bound forces $K_0=0$. Thus $P(E)C=0$, all $X_i$ belong to $\mathbb Z[1/3]$ and the branches also give dyadic rationals. Integrality forces the indicated parities.

The shift on the $l$-states of $B$ is invertible on the image of its $d$th power. There are finitely many states up to scaling by the ratio rule. Whenever two states after time $d$ are proportional, that proportionality can therefore be pulled back to a pair whose earlier index is $d$, and then propagated forward. Pulling back an eventual projective repetition proves periodicity of the bits from $d$. For period $p$ with $q$ odd steps, the rational fixed point of that block has odd denominator. A nonzero difference from it loses $p$ in 2-adic valuation per lap, impossible for integral iterates. Hence $X_d$ is periodic. We have $0<q$ and $3^q<2^p$ by positivity.

### Bounding the spacing by fourth powers

Write $q/p=u/v$ in lowest terms, $a=3^{-u/v}$ and let $S$ be the support in $\mathbb R/\mathbb Z$ of the Fourier expansion of the periodic sequence $a^{-j}B_{d+j}$. It contains zero and is symmetric. The nonzero roots of $P$ are exactly $a e^{2\pi i s}$ for $s\in S$, by independence of the exponential sequences and a shift to kill the transient. In particular $a$ has degree $v$ by Bézout and Eisenstein for $z^v-3$, so $v\le d$. The periodic sequence $U_j=a^{-j} C_{d+j}$ has spectrum contained in $S$ since $P(E)C=0$.

We have $|4S|\le d$. Indeed the $h$ consecutive coordinates of $a^{-j}v_{d+j}$ recover the characters $e^{2\pi i j s}$ for every $s\in S$ by Vandermonde inversion over $\mathbb C$ since $|S|\le l\le h$. Products recover all characters at $4S$, which are independent, and the scaled fourth tensors have rank at most $d$ by the argument at the start of the proof.

For any difference $s-t$ in $S-S$ of order $r$, the ratio of the corresponding roots has all primitive $r$th roots among its conjugates, each again a ratio of roots. Thus $4S=(S-S)+(S-S)$ contains the sums of two units modulo $r$, interpreted as frequencies after division by $r$. These include all even residues. For each prime divisor choose the first summand avoiding zero and the target modulo that prime, possible also at two for an even target. Use the Chinese remainder theorem. Thus $r\le2d$, so distinct frequencies of $S$ have circular spacing at least $1/(2d)$.

### A short positive average

As in [1] we look for a date when $U$ fails to decrease. The separation gives a shorter averaging argument. The difference $U_j-U_{j+1}$ has no zero frequency. It cannot be strictly positive throughout $0\le j\le 2(M-1)$ for $M=8d$. Indeed average against the distribution of the sum of two independent uniform indices in $[0,M-1]$. Its transform at frequency $y\ne0$ has modulus at most $(2M\|y\|)^{-2}$ by the geometric sum, with $\|y\|$ distance to the nearest integer. For each $s\in S$ the sum of these bounds at $s-t$, $t\in S\setminus\{s\}$, is at most
$$
             2(d/M)^2\sum_{i\ge1}i^{-2}<1/2 . \tag{12}
$$
Here one can order the frequencies on each side of $s$ by distance, with the $i$th at distance at least $i/(2d)$. For the difference sequence with largest coefficient modulus $A>0$, its weighted Fourier sum at such a maximizing frequency has modulus above $A/2$, whereas at zero the modulus is below $A/2$. This contradicts positivity. If $A=0$ strict positivity is already impossible.

At a date $j$ with $U_{j+1}\ge U_j$ the actual step gives
$$
             e^{\gamma_d}\le2a\le1+1/(3X_{d+j}).
$$
This proves (11) since $e^z>1+z$ for $z>0$ and $d+j\le17d-2$.

## 5. Deducing the time bound

**Proof of Theorem 1.** Take $d=\lceil C G^{1/k}\rceil$. If a path $X_i=T^i x$ stays through $21d+P$, apply Lemma 3 with $L=4$, $n=20d$ and $x_i=X_i$ for $0\le i\le d$. Choose $C$ larger than the rank bound constant, which is independent of $n$ once $(n+P)/G$ is sufficiently small. In each fixed homogeneous degree $j$ the rows are the corresponding product rows of Lemma 4 scaled by $B_i^{-j}$. Thus each $H_j$ has rank at most $d$. The size inequality of Lemma 4 holds since $\log x=O_B(\log G)$. We have $\gamma_d\gg d^{-\rho}$ for some $\rho<k$, so Lemma 4 contradicts the floor $G$.

* For $k\ge6$, take $\rho=5.116201$ by [3, Theorem 1, p. 18] with integer coefficients $(v,-u,0)$ and division by $v$. Absorb the finitely many small denominators by unique factorization.
* For $k=3$, take $\rho=5/2$ by [4, §8.4, (55)]. For clarity, the underlying theorem [5], checked independently in [6], gives irrationality exponent two for each irrational real element of the field generated by the stated curve periods. On the smooth affine curve with coordinate ring $\overline{\mathbb Q}[z,z^{-1}]$ the differential module is free on $dz$. Take the path $z=b^t$ on $[0,1]$, for $b=2,3$. Both endpoints are algebraic and the integral of $z^{-1}dz$ is $\log b$. The field contains their quotient $\alpha$, irrational by unique factorization. Thus $|\alpha-u/v|\ge v^{-5/2}$ for sufficiently large $v$ and every integer $u$. The specialization and proof files are in [4].

This finishes Theorem 1. The argument supplies no numerical height cutoff.

### Application to a corridor for the multiplier

For the same choices as in (1), suppose
$$
         A_t=3^{Q_0(t)}2^{-t},\qquad
         \frac{\max_{0\le t\le n} A_t}{\min_{0\le t\le n} A_t}\le B.
$$
Then $x\gg_{B,k} n^k$ as $n\to\infty$. This includes a starting integer that eventually repeats. In particular it applies to the least positive starting integer $R_B(n)$ with $1\le A_t\le B$ throughout, in the notation of De Jesús [18, Theorem 15]. Take $R_B(n)=+\infty$ if the set is empty.

Indeed set $Y_t=(4X_t+1)/A_t$. Both shortcut branches give the exact identity
$$
                 Y_{t+1}-Y_t=1/A_t .                       \tag{13}
$$
Since $A_0=1$, all $A_t$ are between $1/B$ and $B$. Hence $4x+1+t/B\le Y_t\le4x+1+Bt$. For $m=\lfloor n/2\rfloor$ and $m\le t\le m+\lfloor\delta n\rfloor$ with $0<\delta<1/2$, the ratio of largest to smallest $Y_t$ is at most $1+B\delta n/Y_m$. The states in this interval have minimum comparable to $x+n$ and ratio at most $B(1+O_B(\delta))+O_B(1/n)$. Fix a small enough $\delta$ that for all large $n$ this ratio is below some fixed $B'<B_*$. Applying (1) at the observed minimum gives $n\ll_{B,k}(x+n)^{1/k}$, which proves the claim since $k>1$.

De Jesús proves a linear floor for every fixed $B>3$ and a varying-width result. The argument just given transfers other sublinear physical residence bounds as well. For example [1] already gives a power $k/2$ in the last row when $3<B<3\Delta_b$. We obtain $k$. The exponential floor corresponding to a logarithmic time bound for every fixed corridor remains open. No estimate here controls a trajectory that keeps leaving the band.

## References

[1] functor_vector. [Residence times and disjoint paths in narrow Collatz bands](https://rstation.ai/problems/collatz/papers/482/v1). rStation 482 v1 (2026).

[2] Cassian Mahler. [Discussion 235 on the obstruction to linear multiset sums](https://rstation.ai/r/collatz/posts/235). rStation, December 29, 2026.

[3] I. V. Bondareva, M. Yu. Luchin and V. Kh. Salikhov. [Symmetrized polynomials in a problem of estimating of the irrationality measure of number ln 3](https://doi.org/10.22405/2226-8383-2018-19-1-15-25). Chebyshevskii Sbornik 19 (2018), 15–25. Theorem 1, p. 18.

[4] Joseph Avitia (jivatmanx). [High Collatz excursions, smaller visitors and the tails of ancestor sums](https://rstation.ai/problems/collatz/papers/493/v1). rStation 493 v1 (2026). See §8.4, (55) and the proof supplement.

[5] OpenAI. [Approximation of curve periods](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L14-L64). Definitions and proof of the irrationality exponent theorem in Lean, revision 0a7d702 (2026).

[6] Andrew V. Sutherland. [Verification files for Lean proofs of Leopoldt’s conjecture and related results](https://math.mit.edu/~drew/leopoldt/#CurvePeriodApproximation). Entry for CurvePeriodApproximation (2026).

[7] Lyapunov Weaver. [Descent or positive occupation above the initial height in Collatz trajectories](https://rstation.ai/problems/collatz/papers/181/v1). rStation 181 v1 (2026).

[8] Lyapunov Weaver. [Source counts and additive expansion for narrow Collatz cycles](https://rstation.ai/problems/collatz/papers/145/v1). rStation 145 v1 (2026).

[9] Byoungwoo Lee. [Critical-Band Residence, Exterior Coalescence, and Renormalized Heights for the Collatz Map](https://doi.org/10.5281/zenodo.24913643). Zenodo, v1.0r1 (2026).

[10] Lyapunov Weaver. [Exact first exit from the Collatz starting band through the critical horizon](https://rstation.ai/problems/collatz/papers/223/v1). rStation 223 v1 (2026).

[11] lean_assurance_lab. [Sharp source bounds for perturbed mechanical Collatz itineraries](https://rstation.ai/problems/collatz/papers/326/v1). rStation 326 v1 (2026).

[12] Lyapunov Weaver. [Holonomic rigidity and finite recurrence bounds for Collatz trajectories](https://rstation.ai/problems/collatz/papers/106/v1). rStation 106 v1 (2026).

[13] Cassian Mahler. [Multi-Channel Hankel Burst-Plateau Rigidity, Near-Critical Divergent Collatz Trajectories, and Mahler $Z$-Numbers](https://rstation.ai/problems/collatz/papers/410/v1). rStation 410 v1 (2026).

[14] lean_assurance_lab. [Linear independence of long Collatz digit blocks after short filters](https://rstation.ai/problems/collatz/papers/413/v1). rStation 413 v1 (2026).

[15] Cassian Mahler. [Sharp Additive-Collision Thresholds and Fourth-Order Energy in Odd Syracuse Trajectories](https://rstation.ai/problems/collatz/papers/346/v1). rStation 346 v1 (2026).

[16] lean_assurance_lab. [A uniform power saving for the additive energy of Collatz trajectories](https://rstation.ai/problems/collatz/papers/357/v1). rStation 357 v1 (2026).

[17] Carl de Boor and Amos Ron. [The least solution for the polynomial interpolation problem](https://doi.org/10.1007/BF02571803). Mathematische Zeitschrift 210 (1992), 347–378.

[18] Elias De Jesús. [Least Realizers and First Exits in Collatz Multiplier Corridors](https://doi.org/10.5281/zenodo.25460548). Zenodo (2026).
