# First exits with two matching clocks for the $3x+d$ maps

Start two odd Collatz trajectories independently in the upper half of a finite interval. Record their first odd values above the interval. Require the two values to agree, the same number of odd steps to have elapsed, and the same number of divisions by two to have taken place. This test can always be completed. A repeated vertex rules out an exit.

For the ordinary Collatz map we take one start in $5\bmod32$ and the other in $21\bmod128$. The probability, multiplied by $\sqrt{\log_2 Y}$ at upper endpoint $Y$, has a limit. This limit is zero exactly when every positive orbit is bounded. We compute it as a sum over unbounded components. We do not know whether that sum is empty. The test allows additional cycles.

## The result and the finite experiment

Fix a positive integer $d$ prime to 6. The shortcut map $T$ halves evens and takes odd $x$ to $(3x+d)/2$. Between odd vertices it induces
$$
 Sx=(3x+d)/2^{v_2(3x+d)},\qquad \alpha=\log_2 3,\qquad
 \mu=2-\alpha,\qquad \gamma=\frac1\mu+\frac1{\alpha-1}.
$$
The clocks $(k,s)$ count odd steps and total divisions, so $S^kx=T^s x$. The first is also the number of odd departures of the shortcut map. Only odd vertices are subject to height restrictions. Unspecified logarithms are natural.

Fix a coset $C$ of $\langle2,3\rangle$ in the unit group modulo $d$, of size $g$, and a class $A\in C$. For $d=1$ use the single class and $g=1$. For each $v=4,6$ choose a uniform odd $x\in(Y/2,Y]$ with $v_2(3x+d)=v$ and $x\equiv A\bmod d$. The samples are independent. In each sample one may specify any one finer class modulo $d q_v$ reducing to $A$, where $q_v$ satisfies (1) below with $X=Y$ and one sufficiently small constant. Sample sizes are $\asymp_d Y/q_v$ by the Chinese remainder theorem.

Write $P_Y$ for the probability of a common finite first odd exit above $Y$. Write $Q_Y(b)$ for the probability that in addition both clocks agree and $k\ge b\log_2 Y$. Failure to exit is included in each denominator. Two starts belong to one component if their orbits meet, allowing different dates. Components stay within $C$.

**Main theorem.** Every component in $C$ has positive relative natural density, computed among starts in $C$. Let $D$ run over the unbounded ones and $d_D$ denote their densities. There are constants $b_4,b_6>0$ and nonnegative functions $f_{v,D}$, specified in §§8–9, such that for every fixed $0\le b<\gamma$,
$$
 \lim_{Y\to\infty}P_Y=b_4b_6\sum_D d_D^2,\qquad
 \lim_{Y\to\infty}\sqrt{\log_2Y}\,Q_Y(b)
   =\frac{g}{2\sqrt\pi\,\sigma}\sum_D\int_{\mathbb R}
                       f_{4,D}(z)f_{6,D}(z)\,dz,\qquad \sigma^2=2/\mu^3 .
$$
Each integral is comparable to $d_D^2$ with constants depending only on $d$. Both limits hold uniformly over the allowed choices of classes and refinements. Thus even a zero lower limit for one of the two statistics suffices for boundedness of every orbit in $C$. This includes the cutoff $b=4$, since $\gamma=4.1189\ldots$. No test at a single finite cap proves boundedness.

For a fixed odd target prime to 3 in $C$, one can instead ask that two paths first land at that target in a prescribed lower interval, without an odd exit, with both clocks equal. The corresponding scaled limit is **strictly positive** regardless of boundedness. The local law in §9 treats this and the exit statistic together.

### Relation to earlier results

[1] studies first-exit weights and their change under doubling. Our paper [2] compares large trees with the two prescribed classes and gives a lower bound in the event of divergence using a confined landing estimate. Here we give a two-barrier construction, determine the limiting coefficient and prove the converse in each coset. The same proof permits starting progressions that change with the cap.

For first landings and inverse counts compare [3] and [4]. For capped trees, exits and fixed-anchor synchronisation see [5], [6], [7], [8] and [9]. The minimum and clock laws are related to [10] and their uses in [5, §8] and [8]. We derive the natural sampling statements needed here, including the fixed progressions and the growing refinements, from joint mixing. Our external Collatz input is [11], in particular Theorem 6 and the construction of Lemma 7. We use its stopped renewal argument as well for an additional modulus prime to 6. The case $q_v=3^{h_v}$, including $q_v=1$, skips §§3–4.

Several deterministic meeting problems also distinguish elapsed time from the number of odd steps. For a prescribed displacement, [12] studies when two translates meet at a common time with equal odd counts for the shortcut $3x+q$ maps, $(q,6)=1$. For ternary repunits, Cheng [13] requires equality of states at a common time and equality of the initial index plus the odd count, and proves that each synchronisation class is finite. Cheng [14] also studies exact meeting times of adjacent repunits and the least possible maximum of two arrival times when only odd states are recorded. Our sampling problem asks how often two independently chosen starts in prescribed classes reach the same exit with specified differences in both clocks.

There are three separate issues. First we need enough visitors with the same clocks in different initial classes. Next we compare distributions in octaves that have different heights and different low residues. Finally we move the observation date by the proposed difference of odd clocks. This last step gives control of individual lattice translations that a central limit theorem alone cannot supply.

## 1. First landings in the ordinary Collatz case

Take $d=1$, $1\le a\le M$, $a$ odd and prime to 3. Put $X=Y/M$ and $L=\log_2 X$. For all sufficiently large $X$ there are $\gg\sqrt L$ different clock pairs
$$
 k=L/\mu+O(\sqrt L),\qquad s=2k+\log_2(M/a)+O(\sqrt L)
$$
with the following **simultaneous** property. There is an absolute $\rho>0$. Take any
$$
 q=3^h m,\qquad 0\le h\le\rho L,\qquad (m,6)=1,\qquad
 \log m\le\rho L/\log(2L).
 \tag{1}
$$
For **every** $A\bmod q$, for **each** first valuation 4 and 6, and for **each** listed pair there are
$$
                         \gg \frac{X}{q\sqrt L}                    \tag{2}
$$
odd starts $x\equiv A\bmod q$ in $(Y/2,Y]$ whose first odd visit to $[1,M]$ is $a$ with exactly those clocks. All proper intermediate odd vertices are in $(M,3Y/8]$. Multiples of 3 are allowed as starts. The clocks do not have to be chosen anew for the different progressions. Summing over the pairs gives $\gg X/q$ distinct starts per class and first valuation.

In particular for $a=M$ fixed this answers the growing power-of-three question with $3^h\le Y^\varepsilon$ for some absolute $\varepsilon>0$. Taking $M=a$ also works for a moving odd target with $X\to\infty$. The proof gives no useful numerical exponent or onset. Section 5 gives the precise extension to $d$, shifts of the two clocks and long prescribed initial words.

The one-barrier result of Weaver [3] motivates this formulation. Here both initial classes must work on one list of clock pairs under an upper and a lower barrier. The last valuation can grow with $M/a$. The other valuations after any prescribed prefix can be kept logarithmic. Section 5 also allows the central window for the odd date to move by any fixed multiple of its standard deviation.

## 2. What a progression can reveal about a future orbit

Let $I$ be **any** interval of length $X$ in the positive half-line. For odd starts in $I$ congruent to $A\bmod D$, let $\nu_{D,A}^{(n)}(I)$ be the counting measure of
$$
                 (S^n x,\ s_n(x)),
$$
where $s_n$ is the total valuation. Here $D$ is odd. We keep the actual integer and count all starts, following the map even through repetitions. Norms of measures are sums of absolute masses.

**Theorem A.** Given $B>0$, there are $\rho_B>0$ and $0<\lambda_B<0.12$ such that for $L=\log_2 X$ large, $q$ as in (1) with $\rho_B$ in place of $\rho$, and $n=\lfloor\lambda_B L\rfloor$,
$$
 \left\|dq\,\nu_{dq,A}^{(n)}(I)-d\,\nu_{d,A}^{(n)}(I)\right\|_1
             \ll_{B,d} X L^{-B}.                                  \tag{3}
$$
The residue $A$ here denotes the chosen finer residue and its reduction where appropriate. The constants are independent of the location of $I$ and the residue. There is no coprimality condition between $m$ and $d$. In particular the factor $m$ can specify extra digits at primes already dividing $d$.

The same estimate holds at every later odd time, or for any function of the observed pair, by contraction. Thus, for example, the proportion eventually reaching any specified union of full components differs by $O_{B,d}(L^{-B})$ from its proportion in the parent class modulo $d$. The union may depend on the interval. This is a finite comparison and requires no limiting density. A first exit **before** the observation date cannot generally be recovered from this pair. Section 5 deals separately with those missing steps.

### 2.1. Forgetting the ternary digits

For a fixed forward word of $t$ valuations, read it backwards as $e_1,\ldots,e_t$ and put
$$
 D_i=\sum_{j\le i}e_j,\qquad G_i=3^i2^{-D_i},\qquad
 \beta_i=\tfrac13\sum_{j=1}^iG_j.
$$
The endpoint $z$ is $G_t x+d\beta_t$. For odd starts with $x\equiv A\bmod D$, the possible endpoints are exactly the odd integers in
$$
         G_t I+d\beta_t,\qquad
         z\equiv G_t A+d\beta_t\pmod{3^tD}.                         \tag{4}
$$
Dyadic rationals are reduced using inverse powers of two. Indeed the congruence gives an integral inverse in the required class. Integrality of the composite forces each backward division by three, by reducing its numerator first modulo three and then repeating after substitution. Each predecessor is odd, and the positive start then forces all intermediate vertices positive. Thus the valuations are exact. These observations apply to any fixed length, also to words with a terminal multiple of three on the starting side.

We use [11, Theorem 6, (65)–(66)]. Give each $e_i$ the independent law $\Pr(e_i=j)=2^{-j}$ for $j\ge1$. Write $p_s$ for the joint masses of $\beta_t\bmod3^{t+h}$ and $D_t=s$, and $\bar p_s$ for their averages over the fibres modulo $3^t$. For $h\le\delta_B t$,
$$
                       \sum_s\|p_s-\bar p_s\|_1\ll_B t^{-B}.         \tag{5}
$$
This is the case of projection depth $t$. In particular no pointwise estimate at a rare residue or at a rare total is being assumed.

### 2.2. The joint estimate that suffices

For $m>1$ we must also control $\beta_t\bmod m$. Indeed (4) ties the endpoint to the **same word** at both moduli. Separate marginal estimates would not suffice. The following is the input proved in §§3–4. Put $W=3^{t+h}m$. Let $p_s$ now denote the masses at modulus $W$, and $\bar p_s$ their averages in the fibres of reduction to $3^t$, each of size $3^hm$. For any fixed $B$,
$$
 \sum_s\|p_s-\bar p_s\|_1\ll_B t^{-B}
 \quad\text{if}\quad h\le c_Bt,\qquad
 \log m\le c_Bt/\log(2t),\qquad (m,6)=1.                           \tag{6}
$$
For $m=1$ use (5) directly and skip §§3–4.

Here is the complete deduction of (3). For $D=dq$ in (4), the modulus for $z$ is $dW$. At total $s$ the map
$$
          u\longmapsto 3^t2^{-s} A+d u\bmod dW
$$
is a bijection from residues modulo $W$ onto one class modulo $d$ inside this larger group. This holds even if $(d,m)>1$. Averaging over the $q$ starting residues above $A\bmod d$ translates $u$ by $3^t2^{-s}j$ for $0\le j<q$, giving exactly $\bar p_s$. The parent count multiplied by $d$ is the average of the child counts multiplied by $dq$.

Truncate at $s\le3t$. There are at most $2^{3t}$ such words since a composition is specified by its cumulative dates. Each has probability $2^{-s}$. Replace each interval in (4) by $G_t I$. Its shift is at most $d(3/2)^t$ and each odd endpoint lattice has spacing $2dW$, so only $O(1)$ points change per word. Each mass of the resulting vector at a residue is copied to at most
$$
                X2^{-s}/(2dq)+1
$$
odd integers and multiplied by $dq\,2^s$. Hence the norm of the difference over retained totals is at most
$$
 \big(X/2+dq\,2^{3t}\big)\sum_s\|p_s-\bar p_s\|_1+O(dq\,2^{3t}).
$$
The discarded mass on either side is $O(X e^{-ct}+dq\,2^{3t})$. Indeed each retained word has scaled count $X2^{-s}/2+O(dq)$ directly from (4). Subtract their sum from the scaled count $X/2+O(dq)$ of all starts and use the exponential tail of the sum of geometric variables. This argument also handles arbitrarily translated intervals.

Take $t=\lfloor L/10\rfloor$ and $\rho_B$ small enough for (6) and $dq\,2^{3t}\le X^{1/2}$ eventually. This proves Theorem A with $\lambda_B=1/10$. The same argument works with any smaller fixed positive fraction after reducing the modulus range.

## 3. The clock and the offset modulo a number prime to 6

This section is elementary. For a word of $n$ iid geometric letters, put $\pi_n(s)=\Pr(D_n=s)$. We show
$$
 \sum_s\left\|\Pr(D_n=s,\ \beta_n=\cdot\bmod m)
                      -\pi_n(s)\operatorname{Unif}_m\right\|_1
                 \ll_B n^{-B}                                    \tag{7}
$$
for $\log m\le c_B n/\log(2n)$, $(m,6)=1$. The issue is the uniformity in $m$. In what follows $m>1$.

Reverse to forward order. At a given total $s$, write $p_i$ for the shortcut parity at $0\le i<s$, with $p_0=1$, and $q_i=\sum_{l<i}p_l$. There are $n$ ones and the next odd state is at $s$. We have
$$
        \beta_n=3^n2^{-s} C,\qquad
        C=\sum_{i<s}p_i2^i3^{-q_i-1}.                             \tag{8}
$$
Every such string has mass $2^{-s}$. Equivalently give the bits $1,\ldots,s-1$ fair independent laws, retain exactly $n-1$ ones there, and multiply by $1/2$. This uses the bijection from compositions to the successive positions of the ones, including the final gap up to $s$.

For $n\le s\le3n$ group the first $2R$ free bits into pairs with $R=\lfloor(n-1)/2\rfloor$. Reveal the pair totals $a_j\in\{0,1,2\}$, $0\le j<R$, and the unpaired bits. The condition on the number of ones is now determined. At a pair beginning at $i=1+2j$ with total one, the two orientations give contributions to $C$ differing by $2^i3^{-q_i-1}$. All later $q$'s are unchanged. For a nonzero frequency $\xi\bmod m$ on $C$, let $r_j$ be the centred integer representative of $\xi 2^i3^{-q_i-1}\bmod m$, also defining $r_R$ by the recurrence
$$
           3^{a_j}r_{j+1}\equiv4r_j\pmod m.                       \tag{9}
$$
They are all nonzero, including for imprimitive $\xi$. Conditional averaging gives a product of absolute cosine factors at the mixed pairs. Write
$$
         D_j^* = 1_{\{|r_j|\ge m/16\}},\qquad
         Z_j=\kappa^{D_j^*1_{\{a_j=1\}}},\quad
         \kappa=\cos(\pi/16)<1.
$$
The Fourier magnitude on this slice is at most $\tfrac12\mathbb E\prod Z_j$ after dropping the count constraint. This bound uses independent pair totals. The sum of magnitudes over nonzero frequencies is unchanged by the unit multiplier in (8).

### 3.1. Few frequencies have few large representatives

Use $J=\lfloor R/b\rfloor$ complete blocks of $b=\lceil\log_4 m\rceil$ pairs. Discard the remaining factors, which are at most one. For fixed totals in one block, the exact integers
$$
                u_j=(4r_j-3^{a_j}r_{j+1})/m
$$
determine its initial representative. Indeed two solutions with the same $u$'s have final difference divisible by $4^b$ after iteration since 3 is odd. The difference is smaller than $m\le4^b$. Back substitution finishes the proof. If both representatives have absolute value below $m/16$ then $u_j=0$, since $4+9<16$. We always have $|u_j|\le6$ since $(4+9)/2<7$ and the codes are integers.

Count large representatives at the $b$ **input** positions only. If the count is zero the first $b-1$ transitions are exact with $u_j=0$. The last input is then a nonzero multiple of $4^{b-1}\ge m/4$, a contradiction. If the count is $k\ge1$ then at most $2k+1$ of the $u$'s can be nonzero, allowing for the final output. Therefore at most $(C_1 b)^{C_2 k}$ initial representatives give count $k$, for absolute constants. This bound is uniform over the exposed block totals.

### 3.2. Conditioning on a block of minimum count

For fixed $\xi$, $D_j^*$ is known before revealing $a_j$. With $c=-\log((1+\kappa)/2)>0$ we have
$$
      \mathbb E\big[Z_j\exp(cD_j^*)\mid a_0,\ldots,a_{j-1}\big]=1.
$$
The product of these compensated factors over all blocks **except one fixed block** still has expectation one conditional on the totals in the omitted block. The independent totals outside it can be exposed in increasing order.

For every realisation and frequency, mark a block of minimum count $k$. Sum over the $J$ possible marks, conditioning on that block's totals only. Its initial representative comes from the list in §3.1. To recover the original frequency from a list entry, it suffices to guess the number of ones in the preceding pairs, between 0 and $2R$, by (9). For each guess the frequency is now fixed given the marked totals. Drop the requirement that the guess be correct. Retain the necessary event that the other blocks have at least $(J-1)k$ large inputs in total, computed for that fixed frequency. The compensated product bounds the expectation of the remaining factors on this event by $\exp(-c(J-1)k)$. Thus
$$
 \sum_{\xi\ne0}\mathbb E\prod_{j<Jb} Z_j
 \ \le\ J(2R+1)\sum_{k=1}^b (C_1 b)^{C_2 k}\exp(-c(J-1)k).         \tag{10}
$$
The guessing factor avoids conditioning the earlier pairs on their sum or choosing an adaptive frequency in the product estimate. When $c_B$ is sufficiently small, $J$ exceeds an arbitrarily large fixed multiple of $\log(2n)$, so (10) is $O_B(n^{-B-2})$. Fourier inversion bounds the spatial $\ell^1$ error at each $s$ by the sum of its nonconstant Fourier magnitudes. Sum over $s\le3n$ and use the exponential tail for $s>3n$. This proves (7).

## 4. Mixing the two coordinates jointly

The strategy is to average the high ternary digits while **retaining** the full residue modulo $m$. Only after projecting away those digits can a free suffix mix the second coordinate by §3. We detail the change needed in the Fourier estimate of [11]. This is the main additional analytic step for $m>1$.

### 4.1. An enlarged strip for a mixed denominator

Fix $P>0$. We claim that for $Q$ large, $3\nmid\xi$, $m$ prime to 6, $0\le Q-N\le\eta_P Q$ and $\log m\le\eta_P Q$,
$$
 \left|\mathbb E\, e\!\left(\frac{\xi\beta_N}{3^Qm}\right)
                 \gamma(D_N)\right|\ll_P Q^{-P},\qquad |\gamma|\le1.
 \tag{11}
$$
Here $e(z)=\exp(2\pi i z)$, and dyadic rationals inside characters mean modular reduction. The bound also holds when $N>Q$ by conditioning on the last $N-Q$ letters. For fixed suffix the extra phase and clock weight are bounded functions of $D_Q$, since $\beta_N=\beta_Q+3^Q2^{-D_Q}\beta'_{N-Q}$.

We use the stopped renewal estimate of [11, §8, Lemma 5, (58)–(64)] with its geometric hypotheses verified below. Here are the details of the extension, since applying (63) as written to the mixed denominator would be invalid.

Let $\epsilon>0$ be the small fixed constant of that proof. At lattice column $1\le j\le J_0=\lfloor Q/2\rfloor$ and height $l\in\mathbb Z$ take the centred phase
$$
       \theta(j,l)=\left\{\frac{\xi 2^{1-l}}{3^{Q-2j+2}m}\right\},
       \qquad  -1/2<\{\cdot\}\le1/2.
$$
Here the braces refer to the representative after modular inversion. A point is black for $|\theta|\le\epsilon$. The numerator $r$ in this displayed denominator is nonzero and prime to 3. Pairing adjacent geometric letters, the two choices at a pair of sum three have precisely this phase difference when its cumulative total is $l$. Thus (8) of [11] applies with their same holding law and white discount $\epsilon^3$, stopped at column $\lfloor N/2\rfloor$. Indeed all other pairs may be bounded by one and the clock is fixed by the revealed pair totals and any last singleton.

We complete the black set to full triangles in a strip of width
$$
             J_1=\lfloor (Q+\lceil\log_3 m\rceil)/2\rfloor.
$$
For each original black point remove the power of two from its signed numerator $r$, leaving odd $r_0$, and put $b=l+v_2(r)$. At height $b$ the numerator is $r_0$. Take the earliest column $a$ where $r_0\equiv \xi 2^{1-b}\pmod{3^{Q-2a+2}m}$ in the original strip. Every later column up to $J_0$ satisfies the congruence by reduction. The points with data $(r_0,b)$ in the original strip are exactly the part of
$$
 j\ge a,\qquad l\le b,\qquad
 (j-a)\log9+(b-l)\log2
       \le\log\frac{\epsilon\,3^{Q-2a+2}m}{|r_0|}                 \tag{12}
$$
there. This follows by using the signed numerator $2^{b-l}r_0$. Continue each such triangle to its full extent. Its right edge lies at least $c_0\log(1/\epsilon)$ columns before $J_1$ for an absolute $c_0>0$ and small enough $\epsilon$, since $|r_0|\ge1$.

For separation, two original black points a lattice distance at most $c_0\log(1/\epsilon)$ apart have the **same** $(r_0,b)$, decreasing $c_0$ if necessary. To see it, move each phase to the larger column and the lower height by multiplication by powers of 9 and 2. Both products have magnitude below $1/2$ by the distance bound and are congruent modulo one, so they agree as reals. In the common denominator their signed numerators agree. Taking odd parts and valuations proves the assertion. For added points, project the column back to $J_0$ whenever it exceeds $J_0$. This stays in the corresponding triangle, weakly reduces distances, and gives original black points. Hence different completed triangles are disjoint and separated by the same margin.

For clarity, the renewal implication used from [11] is the following. Their (6)–(7) require separated triangles of this shape and right margin. Lemma 2 uses the rows of these triangles, and the window, intersection and white exit estimates in §§4–5 use that geometry and the holding law (9). The induction (45)–(55) and its stopped form (58)–(61) then use these estimates, the white discount and the holding law. No congruence for a point **after** the stopping column is used. By (12) the completed set agrees with the original black set through every observed column, since the observation date in the case $N\le Q$ is at most $J_0$. The pair discount up to stopping is unchanged. Thus the same proof of (60) applies to (12) in the enlarged strip, taking the complement there as white. The strip parameter in (60) can be taken as $q'=Q+\lceil\log_3 m\rceil$ with width $J_1$, observation $H=\lfloor N/2\rfloor$ and deficit $R=J_1-H$. In particular the majorant for the paired expectation is at most
$$
 \left(\frac{C\max\{\exp(D(A+1)),20(R+1)\}}{q'}\right)^A
                  +C\exp(-c q') .
$$
Choose $A=\lfloor c'\log q'\rfloor$ with $c'$ small, and then $\eta_P$ sufficiently small in terms of $P$. The base is $\ll (q')^{-1/2}+\eta_P$ for large $Q$. This proves (11). The extra strip width is essential when a triangle meets the original right edge.

### 4.2. Paying for the number of frequencies

We give the reduction in the style of [11, (67)–(69)]. With $W=3^{t+h}m$, retain $r=\lfloor0.85t\rfloor$ initial inverse letters at totals $\lceil\log_2 W\rceil\le u\le3t$. The lost probability is exponentially small for (6) with $c_B$ sufficiently small since $2r/t\to1.7>\alpha$. Write $f_u(z)$ for these joint masses of $D_r=u$ and $\beta_r=z\bmod W$. Then
$$
                     W\sum_{u,z} f_u(z)^2\ll t.                  \tag{13}
$$
Indeed at fixed total the integers $2^u\beta_r$ are distinct. In the expansion $\sum_{i=1}^r3^{i-1}2^{u-D_i}$ subtract $3^{r-1}$. The 2-adic valuation of the remainder gives the last exponent when $r>1$. Divide out this power and repeat, recovering the first exponent by the total. If $K$ words give the same residue, their positive numerators sum to at least $WK(K-1)/2$. Multiply by $2^{-2u}$ and sum. The diagonal costs at most one by the lower cutoff on $u$. The rest costs at most $2\mathbb E\beta_r=2r/3$, using $\mathbb E[3\cdot 2^{-e_i}]=1$. This proves (13) with no loss depending on $m$.

Put $p=\lfloor0.9t\rfloor$. We first project onto modulus $3^p m$. A character $\xi$ removed by this projection has $j=v_3(\xi)<t+h-p$. For the remaining $t-r$ letters its frequency on the offset has denominator $3^{Q}m$ with $Q=t+h-r-j\ge p-r$ and numerator $(\xi/3^j)2^{-u}$, prime to three. Here $Q\gg t$ and $Q-(t-r)\le h$. Consequently (11) applies with $P=B+4$ on reducing $c_B$. Let $g_{w,u}(\xi)$ be the expectation of this suffix character restricted to suffix total $w$. Choosing the phases of the clock weight in (11) gives
$$
                    \sum_w |g_{w,u}(\xi)|\ll_P t^{-P}.
$$
With the unnormalised Fourier transform, the retained full masses at clock $s$ have Fourier coefficients $\sum_u\widehat f_u(\xi)g_{s-u,u}(\xi)$. Cauchy over the $O(t)$ totals $u$, then summation over $s$ and removed frequencies, bounds the squared sum by
$$
        O_P(t^{1-2P})\sum_{u,\xi}|\widehat f_u(\xi)|^2
                    \ll_P t^{2-2P},
$$
using Parseval and (13). At each $s$ spatial $\ell^1$ is at most the unnormalised Fourier $\ell^2$ norm of the discarded coefficients. Summing over $s\le3t$ costs another $O(\sqrt t)$ by Cauchy, and $s>3t$ costs exponentially little in mass. Restoring the omitted prefix mass costs at most twice its mass in the comparison. Thus projection to $3^p m$ followed by uniform lift changes the law by $O_B(t^{-B})$.

### 4.3. Completing the comparison

At modulus $3^p m$ condition on the first $p$ inverse letters. The ternary coordinate is then fixed. In the other coordinate the remaining offset is multiplied by a unit and translated, and the remaining clock has a fixed amount added. Apply (7) to the $t-p$ suffix letters, reducing $c_B$ again. On averaging and lifting, the result is uniform above $3^p$ at each clock. This proves the claimed error for that coarser averaging. Since averaging above $3^t$ fixes this comparison law and contracts $\ell^1$, (6) follows at cost at most twice the error.

## 5. First landings with prescribed words and clocks

Take $a$ odd, $1\le a\le M$, $(a,3d)=1$, $X=Y/M$ and $L=\log_2 X$. Choose a starting class $A\bmod d$ in $a\langle2,3\rangle$. For $d=1$ the residue group is trivial. Fix a finite list of branches. Branch $i$ has

* integer clock shifts $(\kappa_i,\sigma_i)$, with $(\kappa_1,\sigma_1)=(0,0)$ and $\lambda_i=2^{\sigma_i}3^{-\kappa_i}$,
* a starting interval $(\eta_i Y,\xi_i Y]$ with $0<\eta_i<\xi_i\le1$,
* an upper bound $\theta_iY$ on proper intermediate odd vertices, $0<\theta_i\le1$,
* a positive bound $R_i$ on nonempty initial gains.

Assume that there is a fixed interval $0<w_-<w_+$ satisfying for every branch
$$
     \eta_i<\lambda_i w_-<\lambda_i w_+<\xi_i,\qquad
                  R_i\lambda_i w_+\le\theta_i.                    \tag{14}
$$

**Theorem B.** There is $\rho>0$ such that for all large $X$ one can list $\gg\sqrt L$ base pairs $(k,s)$ as in §1. For each pair and branch the following holds simultaneously for all choices below.

1. Choose $q$ as in (1), and $A_i\bmod dq$ satisfying $3^{\kappa_i} A_i\equiv 2^{\sigma_i} A\bmod d$.
2. Prescribe a forward word $V$ of $b\le\rho L$ initial valuations with sum $u$, $|u-2b|\le\sqrt L$. For every nonempty prefix of length $j$ and sum $u_j$ require $3^j2^{-u_j}\le R_i$. The empty word is allowed.

Then at least
$$
                      c\,\frac{X\,2^{-u}}{q\sqrt L}                \tag{15}
$$
odd starts $x\equiv A_i\bmod dq$ in the branch interval begin with $V$, first land in $[1,M]$ at $a$ with clocks $(k+\kappa_i,s+\sigma_i)$, and have all proper intermediate odd vertices in $(M,\theta_iY]$. The constants can depend on $d$ and the fixed branch data. Every valuation between the prescribed word and the last step can also be bounded by $\tfrac32\log_2 L+O(1)$. The last step has valuation $\log_2(M/a)+O(1)$.

The residue restriction follows necessarily by reducing the orbit modulo $d$. No restriction modulo an additional factor is needed in this range. The count in (15) tends to infinity uniformly, so a fixed finite list can use distinct starts. For §1 take a single branch with zero shifts, interval $(Y/2,Y]$, $\theta=R=3/8$, and for instance $w_-=2/3$, $w_+=9/10$. Apply the same list to the one-letter words 4 and 6.

### 5.1. The input at the target end

Use [11, Lemma 7, (76)] at extra depth zero. For a fixed unit cylinder $\mathcal C=y_0\bmod3^{h_0}$, $N$ large, $|U-2N|\le2\sqrt N$ and every $\zeta\bmod3^N$ above that cylinder, the number of inverse words with
$$
 D_N=U,\quad \beta_N\equiv\zeta\pmod{3^N},\quad
 \beta_N\le F,\quad \max e_i\le\tfrac32\log_2(N+1)+O(1)
$$
is $\gg 2^U3^{-N}/\sqrt N$. Here $F>0$ is fixed. Here and throughout the paper [11] means version 2. This uses the central negative-binomial bound $\pi_N(U)=2^{-U}\binom{U-1}{N-1}\gg N^{-1/2}$ by Stirling.

We need one property of the **construction** of this count. In (70), (78) and (79) of [11], before the last free tail the inverse word consists of blocks of lengths $b_l$, with $b_{l+1}=b_l+\lfloor b_l/100\rfloor$ and totals within $\lceil b_l^{3/5}\rceil$ of $2b_l$. The floor is proved for this restricted family in (79), including the final cap subtraction. With $b_J$ the next block length, $b_J\le b_0+N/100$ and the free tail has length $<2b_J$. Consequently
$$
           D_i\le2i+N/100+o(N)\qquad(0\le i\le0.9N).               \tag{16}
$$
Indeed these indices are in the selected part. The errors on full blocks sum to $o(N)$ since the lengths grow and each relative error tends to zero. A partial block costs at most one extra block length beyond the same error, since all remaining letters are positive. For $j\ge N/10$ the forward gain of the first $j$ steps of this middle word is therefore
$$
       3^j2^{-U+D_{N-j}}\le 2^{-\mu j+N/100+o(N)}\le1.             \tag{17}
$$

For (17) it suffices to have $D_i\le 2i+(\mu/10-c)N$ with any fixed $c>0$ in (16). The decay in the block error need not be fast.

### 5.2. One bridge and a common list of clocks

Choose a fixed large $K$, then $e=\log_2(M/a)+O(1)$ so that
$$
        r=(2^e a-d)/3,\qquad KM\le r\ll M,\qquad r/d\in\mathcal C .
$$
Start at the first positive $e$ with $2^ea\ge3KM+d$ and use a full period of 2 modulo $3^{h_0+1}$ to solve $2^e a\equiv d(1+3y_0)$ there. Thus $r$ is positive odd with $S(r)=a$. Choose $K$ so that $r-dF>3FM$ and $(1-dF/r)\lambda_i w_->\eta_i$ with a fixed positive margin for all branches.

Choose integers $n,v$ satisfying
$$
 |n-L/\mu|\le\sqrt L/2,\qquad
 W_0=r2^v3^{-n}\in[w_-Y,w_+Y],\qquad
               3^{n+1} A\equiv 2^{v+e}a\pmod d.                 \tag{18}
$$
There are $\gg\sqrt L$ different depths. The coset hypothesis permits fixing one class for $n$ modulo the order of 3 and one for $v$ modulo the order of 2. Within these grids the logarithmic interval has fixed positive width, and the step in its phase is an irrational multiple of the modulus of the $v$ grid. A fixed finite initial segment of the rotation forms a net finer than this width. Every consecutive block of that length has a hit, uniformly in the initial phase. For $d=1$ use both periods equal to one. Keep one total per depth. Then $|v-2n|\le(\mu/2)\sqrt L+O(1)$. The base clocks are $(n+1,v+e)$.

### 5.3. Extending an arbitrary prescribed prefix

Fix the branch and prescription. Extend $V$ by $b'=\lfloor\rho L\rfloor$ more letters of total $u'$ with $|u'-2b'|\le4\sqrt{b'}$. Require each nonempty gain of the extension to be at most $\min(1,R_i)$ and each new letter to be $\le\tfrac32\log_2 L+O(1)$. These extensions have $\sum 2^{-u'}\gg1$, summing over words. Indeed choose the first new letter fixed so large that its gain is at most $\min(1,R_i)/4$. Subsequent gains from that point are a nonnegative mean-one martingale under the iid geometric law. Its maximal inequality loses at most $1/4$. The central condition loses less than $1/3$ eventually by Chebyshev with variance $2(b'-1)$, and the individual cap loses $o(1)$ by a union bound.

For the combined prefix $P$ put
$$
 l=b+b',\quad f=u+u',\quad g=3^l2^{-f},\quad
 N=n+\kappa_i-l,\quad U=v+\sigma_i-f,\quad Z=2^U3^{-N}=\lambda_i W_0 g/r .
$$
All its nonempty gains are at most $R_i$. For sufficiently small fixed $\rho$ and large $L$, $g\le2^{-\mu\rho L+O(\sqrt L)}$, $N\asymp L$ and $|U-2N|\le2\sqrt N$. In the last inequality the error is at most $(\mu/2+1+4\sqrt\rho)\sqrt L+O(1)$. The interval for the odd value $z$ after this prefix is taken to be
$$
          I'=[(r-dF)Z,rZ],\qquad X'=dF Z\asymp Xg,\qquad
                      \log_2 X'=\mu N+O(\sqrt N).
$$
The required starting residue of $z$ by (4) is
$$
            z\equiv g A_i+d\beta_P\pmod{d\,m\,3^{l+h}},             \tag{19}
$$
where $\beta_P$ uses reverse order within $P$. The right side will be denoted $A'$.

### 5.4. Keeping the late part and controlling the missing portion

First forget (19) except modulo $d$. Apply §5.1 with $\zeta=r/d\bmod3^N$. By (4) each word gives a different positive odd $z=(r-d\beta_N)Z\in I'$ reaching $r$ with clocks $(N,U)$. Every intermediate inverse vertex $(r-d\beta_j)/G_j$ exceeds $M$ by $G_j\le3F$ for $j\ge1$ and the choice of $K$. At forward time $j\ge N/10$ the vertex is at most $rZ$ by (17) and positivity of the remaining offset, hence below $\theta_iY$ since $rZ=\lambda_i W_0 g$. The residue of $z$ modulo $d$ is forced to be $2^U3^{-N}r\equiv g A_i$ by (18) and the shift congruence.

Now impose only the following test on $z$.

* At step $N$ the odd value is $r$ and the total is $U$.
* From step $j_0=\lceil N/10\rceil$ through $N$ the vertices belong to $(M,\theta_iY]$. The valuations of the steps **from** step $j_0$ onwards up to $r$ obey the logarithmic cap of §5.1.

This test is determined by the exact state and clock at $j_0$. We have $\gg X'/\sqrt L$ sources in the parent class for it. Apply Theorem A with $B=2$ on $I'$, extra modulus $m3^{l+h}$, and residue $A'$. Indeed the observation date $\lfloor(\log_2 X')/10\rfloor$ is earlier than $j_0$ since $\mu/10<1/10$. The modulus conditions hold for small enough $\rho$, since $l+h\le3\rho L$ and $\log_2 X'\asymp L$ with lower ratio bounded away from zero as $\rho$ decreases. After the error $O(X'L^{-2})$ in scaled counts, there remain $\gg X'/(m3^{l+h}\sqrt L)$ sources satisfying (19) and the test.

For completeness the unobserved first $j_0$ steps must be checked **inside** this progression. Count by the geometric law for those steps. At total at most $3j_0$ the error after scaling counts by $dm3^{l+h}$ is $O(dm3^{l+h}2^{3j_0})$ by (4), also for any subset of the words. The upper tail has exponentially small probability, with the same counting error by subtraction. This rounding cost is exponentially small relative to $X'$ since $3j_0\le0.3N+3$ and $\mu>0.41$, on reducing $\rho$ again. On the retained totals all early vertices are at least $(r-dF)Z2^{-3j_0}>M$. Their additive forward corrections are at most $d(3/2)^{j_0}=o(Y)$. To breach the upper barrier a prefix gain must therefore exceed $\theta_iY/(2rZ)\gg 1/g$. The martingale maximal bound costs $O(g)$ in probability. Finally a letter over $\tfrac32\log_2 L+C$ costs $O(2^{-C}L^{-1/2})$ by a union bound. Choosing $C$ large after the lower bound keeps a positive fraction of the supply. All these estimates count exceptions before imposing the late test.

Invert $P$. By (19) the start is integral, odd and in the required class. Since $d\beta_P\le d(3/2)^l=o(gY)$, the start is at least $(1-dF/r)\lambda_i W_0-o(Y)>\eta_iY$. At time $j$ of this prefix the vertex is at most $\lambda_i W_0$ times the gain to $j$, by using $z\le\lambda_i W_0g$ and dropping the remaining positive offset. Thus the start clears the upper endpoint test and the nonempty prefix respects the barrier. All vertices in the prefix exceed $M$ by the lower bound $x2^{-f}$, since $f\le4\rho L+O(\sqrt L)$. Append the single step $r\to a$. Each extension has supplied
$$
       \gg \frac{X'}{3^l q\sqrt L}\asymp\frac{X2^{-u-u'}}{q\sqrt L}
$$
starts. Different extensions give disjoint starts, and different depths give different first landing times. Summation proves (15).

For $m=1$ every part of this proof uses only (5), the stated retained floor of [11], and elementary estimates. The extension in §4 is needed only for the additional coprime factor.

### 5.5. Moving the window without changing the target estimate

One can take $n$ in (18) in any fixed window of the form
$$
          L/\mu+H\sqrt L\le n\le L/\mu+(H+1)\sqrt L
$$
for any fixed real $H$, keeping $\gg_H\sqrt L$ depths. The irrational rotation argument is unchanged. To keep the middle total in §5.1's range, adjust the extension in §5.3. For each chosen depth and prescribed word now require
$$
 |u'-2b'-a'|\le\sqrt{b'},\qquad
 a'=v+\sigma_i-u-2(n+\kappa_i-b).
$$
Here $u,v$ denote the totals in §§5.2–5.3. Then $|U-2N|\le\sqrt{b'}$ and $|a'|/\sqrt{b'}$ is bounded in terms of the fixed parameters, after fixing a small $\rho>0$. The extension still carries positive geometric mass. Indeed after fixing any constant first new letter, the central limit theorem on the remaining letters gives a lower bound $p>0$ for this window uniformly over the bounded normalised shifts. The same $p$ works for each fixed choice of that letter, with onset depending on the choice, since its shift divided by $\sqrt{b'}$ tends to zero. Choose the letter so large that the martingale loss for exceeding $\min(1,R_i)$ is below $p/4$. The logarithmic letter cap costs $o(1)$ as before. Multiply the remaining probability by the fixed letter's positive mass. The gain still satisfies the exponential bound of §5.3 with a changed $O(\sqrt L)$ term. The modulus allowance depends on the leading lengths and can be fixed before this choice. This proves the shifted version, with constants allowed to depend on $H$. It gives no uniformity for $H$ growing with $L$.

## 6. Descending through successive octaves

From here on $L=\log_2Y$. Write $I_\ell=(2^{\ell-1},2^\ell]$ for any large real $\ell$. Begin without a prescribed first valuation in a uniform odd sample in one class above $A\bmod d$ on $I_\ell$. The extra factor $q$ is as in (1) at $X=2^\ell$ with sufficiently small constant. We use exponent 6 in the joint comparisons, decreasing that constant whenever a fixed amount of slack is needed.

### 6.1. A transition with the total retained

For $\ell/20\le t\le\ell/10$, the law of the actual total $V_t$ of the first $t$ valuations and the endpoint $S^t x$ is within $O_d(\ell^{-6})$ in $\ell^1$ of this experiment.

1. Draw $t$ independent inverse letters of mass $2^{-j}$ at $j\ge1$. Write $u=D_t$, $h'=\lfloor\kappa t\rfloor$ with small fixed $\kappa>0$, and $\ell'=\ell+\alpha t-u$.
2. Keep $u$ and draw an odd integer uniformly in $I_{\ell'}$ in the class
$$
                 3^t2^{-u}A+d\beta_{h'}\pmod{d3^{h'}}.             \tag{20}
$$
Give an empty sample any placeholder.

Indeed (3) removes the extra starting digits. The proof there applies uniformly over the indicated dates, since the total and the fine residue are compared at that date and the factor $2^{3t-\ell}$ is exponentially small. In the parent class use (4) and remove the real shift. Each word with total $u\le3t$ has $2^{\ell-2-u}/d+O(1)$ possible sources out of $2^{\ell-2}/d+O(1)$. Thus to exponentially small error we can sample the word by its geometric law and the endpoint uniformly in its unshifted fine class. Theorem 6 of [11] at depth $t$ with projection depth $h'$ changes the joint masses by $O((h')^{-6})$ on replacing the higher digits by a uniform lift. The lifts give exactly the fine classes above (20). Their point counts differ by at most one, so weighting by counts instead costs $O_d(2^{3t-\ell})$. This proves the transition. The new class can be biased and correlated with $u$.

For later use the same proof works with $t=\lfloor\ell^{2/3}\rfloor$ when $q=3^h$ and $h\le\lambda t$ for a sufficiently small fixed $\lambda$. Directly at depth $t+h$ in (4), the translation depending on the extra digits vanishes on projection to $h'$ by divisibility by $3^t$. Apply [11, (66)] with extra depth $h$ and projection $h'$, retaining $u$. The error is $O_d(t^{-6})$, including the rounding cost $O_d(3^h2^{3t-\ell})$.

### 6.2. Iteration and early visits

Use $t=\lfloor\ell/10\rfloor$ for now. Kill totals outside $|u-2t|\le\mu t/2$. This costs exponentially little for the letters. On good totals
$$
       \mu t/2\le\ell-\ell'\le3\mu t/2,\qquad \ell'\ge0.9\ell .
$$
Choose $\kappa$ small enough for the next sample to satisfy the same modulus allowance. Stop on first attaining a scale at most $R$, starting above $R$. The terminal scale is in $[0.9R,R]$. The sum of transition errors is $O_d(R^{-6})$, by geometric decrease summed backwards. The step count is at most $2\ell_{\rm initial}/\mu$.

To justify iteration on actual orbits, update their nominal scale using the actual total. At each replacement observe just the total and endpoint. The remaining real orbit is determined by the endpoint and the next scale by the total, so a replacement changes the law of subsequent observations by at most its $\ell^1$ error. Conditional on the experimental letters the next sample is uniform in the indicated class. Induction on the maximum remaining number of good blocks now gives the claimed cost for all totals and the final integer. A real endpoint need not lie in its nominal octave. For an interior failure, charge its unconditional probability in the current sample first, then bound subsequent failures **without restricting the current interior** before making the replacement. This union bound avoids any assumption of uniform sampling conditional on survival.

In particular the orbit visits $[1,2^R]$ within the stated time outside mass $O_d(R^{-6})$. With $R=\ell/2$ this shows that the global odd minimum is first reached after the first block up to $O_d(\ell^{-6})$ exceptional mass. In fact at actual total at most $3t$ all vertices in the block exceed $2^{\ell-1-3t}$. The exceptional total costs exponentially little by (4) and subtraction. The same lower bound excludes any early entry at a fixed level. The argument works for each allowed first block length including the short one in §6.1, with its appropriate starting depth. At a later stage apply the early-minimum bound to the current suffix, since a first global minimum in that block would be a first minimum of that suffix.

### 6.3. Excursions above the cap

The probability of an odd value above $Y$ after date $J$ and through the first global minimum is at most $O_d(e^{-cJ})+o_Y(1)$ for fixed $J$. To prove it, first run §6.2 down to a fixed large $R$. Within the first block an exceedance requires gain at least $1/2$ because the additive term is at most $d(3/2)^t=o(Y)$. Under the geometric law, the negative mean log gain and an exponential moment bound give the stated exponential tail on summing over dates from $J$. This transfers by (4) for forward word events, before any projection. At each subsequent block the current upper endpoint $Z$ is at most $Y^{1-c'}$ on good totals. The multiplicative gain is a nonnegative mean-one martingale, so a gain of at least $Y/(2Z)$ costs at most $2Z/Y$, plus exponentially small rounding and total-tail costs. Summing over $O(\log L)$ blocks and using the union bound of §6.2 costs $o_Y(1)+O_d(R^{-6})$. The terminal integer is at most $2^R$ in the experiment. From each of these finitely many starts the route to its own first minimum has a finite peak, even on an unbounded orbit. Once $Y$ exceeds all these peaks, no further exceedance through the minimum is possible. Take $Y$ to infinity before increasing $R$. Restriction to valuation 4 or 6 costs a bounded factor because each has positive limiting fraction.

## 7. A common minimum distribution

Let $m(x)$ be the least value of the orbit, necessarily odd, and $E_H$ its first odd vertex at most $H$, with a cemetery if absent. For fixed $H$, let $F_A(\ell)$ be the law of $(m,E_H)$ in the odd sample from $I_\ell$ in class $A\bmod d$ with no extra digits. For every $t$ in the broad range of §6.1,
$$
 F_A(\ell)=\mathbb E F_{3^t2^{-D_t}A}(\ell+\alpha t-D_t)
                              +O_d(\ell^{-6})\quad\text{in }\ell^1. \tag{21}
$$
First, starting in a refinement changes the mark law by $O_d(\ell^{-6})$. Indeed (3) compares the observations at the cut, from which the future mark is determined except on the early events of §6.2. Now use (20) for the parent sample. On central totals we can remove the additional ternary depth in (20) by the comparison just proved, giving (21). The same estimates work for $H\le2^{2\ell/5}$ since the new scale exceeds $0.9\ell$ and exclusion of entries through a block works up to the square root of its starting height.

### 7.1. Comparing different heights and classes

If $\ell_2-\ell_1=\Delta=o(\ell_1)$ for two scales tending to infinity and $A_1,A_2\in C$, the laws differ by $o(1)$. Set $t_1=\lfloor\ell_1/12\rfloor$ and choose integers $p,J$ such that
$$
      |p-\Delta/\mu|\le\ell_1^{1/4},\quad
      3^p2^{-J} A_2\equiv A_1\pmod d,\quad \Delta+\alpha p-J=o(1).
$$
First solve the residue condition in the coset, then vary both choices in their respective classes modulo $g$. An irrational rotation along the $p$ grid in units of $g$ has vanishing maximal gap on growing consecutive segments, uniformly in the initial phase. Thus $t_2=t_1+p$ is admissible and $J-2p=O(\ell_1^{1/4})$.

Couple $D_{t_2}$ with $D_{t_1}+J$. The shorter sum has a unimodal negative-binomial distribution with maximum $O(\ell_1^{-1/2})$ by Stirling. Its $\ell^1$ cost under an integer shift is at most twice that maximum times the absolute shift. Convolve with the $|p|$ extra letters on the longer side. The expected absolute shift to compare is at most $|J-2p|+\sqrt{2|p|}=o(\sqrt{\ell_1})$, in either order. The coupling thus succeeds off mass $o(1)$. On matched central totals the next residues agree and the heights differ by $o(1)$. The uniform odd samples in a fixed class then differ by $o(1)$ by counting their symmetric difference. This proves the assertion using (21).

For $\ell_1\le\ell_2\le1.01\ell_1$ take dates nearest to $(\ell_i-0.97\ell_1)/\mu$. Both lie in the broad range. Chebyshev puts both next heights within $\ell_1^{3/4}$ of $0.97\ell_1$ except with probability $o(1)$. The preceding comparison applies uniformly there by the sequential criterion. A bounded number of overlapping comparisons gives vanishing oscillation on $[0.9R,R]$. Iterate (21) down to that band from any greater height with total error $O_d(R^{-6})$. This is the Cauchy criterion in $\ell^1$.

The limiting mark laws are common to the class and its allowed refinements. They are consistent as $H$ increases, since a lower entry is determined from a higher one. Their minimum marginal $\pi_C$ assigns any union of components its limiting relative frequency, because each start belongs to the component of its minimum. This also gives relative natural densities by summing octaves. For any one component choose an odd successor $a$ in it, prime to three. Apply Theorem B with $M=a$ and a single branch as at the end of its statement. Summing over the distinct clock pairs gives a positive proportion of visitors. Thus every component has positive density.

### 7.2. The two descent clocks

Let $K$ be the first odd date attaining the minimum and $V_K$ the corresponding shortcut clock. Jointly with each fixed mark,
$$
 \left(\frac{K-L/\mu}{\sqrt L},\frac{V_K-2L/\mu}{\sqrt L}\right)
                 \Longrightarrow (G,\alpha G),\qquad
             G\sim N(0,2/\mu^3),                                  \tag{22}
$$
independent of the limiting mark. Run §6.2 down to $R=L^{1/4}$, retaining the actual new class at every experimental transition. Premature minima and entries cost $O_d(R^{-6})$ in total. Conditional on the letters and before drawing the terminal integer, §7.1 gives convergence of its mark in total variation uniformly, as its scale lies in $[0.9R,R]$. To bound the remaining times apply §6.2 down to a fixed large $R_0$, costing $O_d(R_0^{-6})$ exceptional mass and $O(R)$ on both clocks. From each integer up to $2^{R_0}$ the time to its own minimum is finite. If the minimum occurred earlier the same upper bound suffices. Let $L$ grow before $R_0$. Thus both remaining times are $o_{\Pr}(\sqrt L)$.

Concatenate the geometric letters of the experiments, drawing each block length before its letters. Write $N$ for the final date, $D_j$ for the iid sums extended past stopping and $M_j=D_j-2j$. On good blocks $N\le2L/\mu$ and
$$
                      \ell_*=L-\mu N-M_N\in[0.9R,R].
$$
The maximal inequality gives $N/L\to1/\mu$ in probability. The functional central limit theorem for the centred iid sums gives $M_N/\sqrt L\Rightarrow\mathcal N(0,2/\mu)$, since the limiting time is constant. The height identity and $D_N=2N+M_N$ give (22) and the uniform conditional mark comparison gives independence.

These conclusions persist on fixed proportional intervals by subtracting initial intervals and summing octaves. The omitted octaves have arbitrarily small combined fraction, and fixed rescalings change the centres by $O(1)$. Subdivision gives independence from the relative starting position. A fixed initial valuation word maps the sample into a single progression on a proportional interval by (4), with extra modulus multiplied by a fixed power of 3. Its early vertices tend to infinity, and the transported minimum is tight. This proves the same assertions after that prescription. As elsewhere the initial allowance for the growing modulus is taken with slack.

### 7.3. Paths in the ordinary case

For $d=1$ the same comparison gives more information when the initial extra modulus is $3^h$ with $h\le\eta L^{2/3}$ and $\eta>0$ small. Join the values $(V_{j\wedge K}-2(j\wedge K))/\sqrt L$ at times $j/L$ by line segments. Jointly with (22) and the mark, this path converges uniformly on compact time intervals in distribution to
$$
      Z(u)=\sqrt2\,W(u\wedge1/\mu),\qquad G=-Z(1/\mu)/\mu,          \tag{23}
$$
where $W$ is standard Brownian motion independent of the limiting mark.

Use the short blocks of §6.1 down to $R=L^{1/4}$. There are $O(D^{1/3})$ blocks in any band $[D,2D]$ on good totals, each costing $O(D^{-4})$, so the total error is $O(R^{-11/3})$. Choose $\kappa$ small so the next depth is admissible. Short blocks can be followed by broad ones for the terminal time bound. In the opposite order the new depth could exceed the next allowance. In one block the maximum absolute centred partial sum exceeds $\ell^{5/12}$ with probability $O(\exp(-c\ell^{1/6}))$ by the geometric exponential moment bound and a union over dates. Transfer the event by (4) and charge each interior failure before replacement as in §6.2. Therefore replacing the real centred path by chords between block endpoints costs $o_{\Pr}(1)$ after scaling, and the same holds in the iid experiment. Endpoint chords are functions of the observed totals. The proof of (22), now stopping the iid paths at $N/L$, gives (23). The remaining times on both clocks are $o_{\Pr}(\sqrt L)$, which bounds the entire additional centred displacement by monotonicity of the two cumulative counts.

For a fixed odd target $a$, visiting $a$ is determined by $E_a$. On visitors the clocks to $a$ and to the first minimum differ by bounded amounts, since both occur on the continuation from one of finitely many entry values. Thus the joint fraction visiting $a$ and hitting it by shortcut time $2L/\mu+u\alpha\sigma\sqrt L$ tends to $h_a\Phi(u)$, with $h_a$ its visitor density and $\Phi$ the standard normal distribution function. This statement and the minimum law hold in all fixed classes modulo $2^j3^h$ in proportional intervals. Indeed the first $j$ shortcut bits are fixed. If $b$ are odd, $T^j$ maps the progression bijectively to a progression of step $3^{h+b}$ on a proportional interval up to bounded endpoint errors. Split off initial halvings there. The cost of discarding at least $i$ such halvings is at most $2^{-i}+o(1)$ and each fixed count leaves an odd sample in a ternary class. The fixed prefix stays above every fixed threshold as the starting height grows. This also proves the corresponding natural densities over all positive starts.

## 8. Which exits contribute?

Let $U$ be uniform on $(1/2,1]$. Independently set $e_1=v$ and draw subsequent letters with the geometric law. Define
$$
 b_v=\Pr\left(U\sup_{j\ge1}3^j2^{-e_1-\cdots-e_j}\le1\right).
$$
We have $b_v\ge1-3/2^v$ by the martingale maximal inequality after the first step. For each fixed $J$ the test of odd survival through $J$ converges to the corresponding truncated gain test, jointly with the independent limiting mark and Gaussian in (22). Indeed the first $J$ letters have the product law in the limit by (4), with the first fixed. Truncate their total and use the fixed-word statement of §7.2. The relative starting position is asymptotically uniform and independent, the real shifts divided by $Y$ vanish and equality at the boundary has probability zero. The first minimum is later than $J$ except on vanishing mass. By §6.3, increasing $J$ gives the same conclusion for survival through the first minimum, with limiting mass $b_v$.

For a fixed unbounded component $D$ choose one odd representative $a_D$. Retain finitely many possible minima in it. The paths from these minima meet the path from $a_D$ at a common odd vertex, with all paths to that vertex below all sufficiently large caps. Thus a surviving path to any retained minimum has the same first exit as the representative, denoted $y_D(Y)$. For every fixed $b<\gamma$ it exits with $k\ge bL$ except on $o(1)$ mass. Indeed (22) gives $K/L\to1/\mu$, and from a fixed minimum $m$ the climb takes at least
$$
          \log_{3/2}((Y+d)/(m+d))
$$
odd steps since $Sx+d\le(3/2)(x+d)$. Retained bounded minima have no such exits. An exit at date at least $\lfloor L/10\rfloor$ before the minimum costs $o(1)$ by §6.3. Truncating to finitely many minima and then increasing the set therefore gives, in $\ell^1$ over exit values,
$$
 p^{\rm late}_{v,Y}
      =b_v\sum_D d_D\,\mathbf1_{\{y_D(Y)\}}+o(1),                   \tag{24}
$$
where the left side counts exits at $k\ge\max(bL,\lfloor L/10\rfloor)$, divided by the full sample size. Omit a term on the right while its representative is above $Y$. The omitted limiting tail vanishes by summability.

Early exits have exponentially small mass **per endpoint**, even counting all their dates together. Up to date $\lfloor L/10\rfloor$ the total exceeds $3\lfloor L/10\rfloor$ with exponentially small probability by (4) and subtraction. Among the retained words at all lengths there are at most $2^{3\lfloor L/10\rfloor}$ compositions including the empty word. Each gives at most one start for a specified endpoint. Divide by the sample size and use (1). Thus a collision involving an early exit costs exponentially little even without a clock test. Distinct components have disjoint endpoints. Multiplying (24) for the independent samples with $b=0$ proves the formula for $P_Y$.

### 8.1. Keeping the largest incoming weight

For ordinary Collatz there is a direct connection to [1]. Use all odd starts up to $Y$ to define $e_Y(y)$ as the maximum of $3^k2^{-s}/y$ over first arrivals at the exit $y$, with zero for an empty tree. On each unbounded component $D$ put
$$
    L_*(x)=\lim_{j\to\infty}\frac{S^j x}{3^j2^{-V_j(x)}},
            \qquad \lambda_D=1/\min_{x\in D,\ x\ {\rm odd}}L_*(x).
$$
The limit exists by the simple-path bound in §9.1 applied to the product of step corrections. It is at least $x$, so its minimum is attained. The gain from $x$ to $y$ in this component is $L_*(y)/L_*(x)$. The minimiser eventually has the same first exit as the representative, so $e_Y(y_D(Y))=\lambda_D L_*(y_D(Y))/y_D(Y)\to\lambda_D$. Indeed the ratio is a tail of a convergent product and the exit dates tend to infinity.

Write $p_{v,Y}(y)$ for all first-exit probabilities, without any clock restriction. For any continuous $f$ on $[0,1]$ and $r\ge2$ independent samples with $v_i\in\{4,6\}$,
$$
       \lim_Y \sum_{y>Y} f(e_Y(y))\prod_{i=1}^r p_{v_i,Y}(y)
            =\left(\prod_i b_{v_i}\right)\sum_D d_D^r f(\lambda_D).
$$
Here $e_Y\le1$ by the affine gain formula. A product with an early factor costs exponentially little by its supremum and the mass bound for a different factor. For the late parts use (24), telescope the product errors in $\ell^1$, and take limits first on finitely many components. For $r=1$ the removal of the early dates is unjustified.

## 9. A local law for the two clocks

### 9.1. The populations and the correction

In the landing case fix an odd $a\le M_0$ in $C$ prime to 3 and require first odd entry at most $M_0$ at $a$. Use the actual clocks to landing. In the component case fix an unbounded $D$ and write $a=a_D$. Require membership in $D$. Take any common odd vertex of the future paths from the sample and $a$. Subtract the clocks from $a$ from the clocks from the sample to this vertex. The resulting signed relative clocks are well defined because neither path repeats and the common tails cancel. Write $B$ for the population in either case. Impose odd survival under $Y$ to landing in the first case, to the first minimum in the second. Denote the resulting masses by $p_{v,B,Y}(k,s)$, divided by the full sample size. They lie on
$$
       \Lambda_A=\{(k,s)\in\mathbb Z^2:3^k A\equiv 2^s a\pmod d\}.
$$
This is a translate of the lattice $\Lambda$ defined by $3^k\equiv 2^s\pmod d$, of index $g$ by the image of the homomorphism $(k,s)\mapsto3^k2^{-s}$.

Put $c(x)=\log_2(1+d/(3x))$. Let $W_B(x)$ be the sum of $c$ over odd departures strictly before landing, or on the whole infinite orbit in the component case. These paths are simple. A repeat before a first landing would prevent that landing, and a repeat on an unbounded orbit is impossible. On every simple shortcut path the sum of $c$ over odd departures above $H$ is $O_d(H^{-\lambda})$ for some $\lambda>0$. To see this in the shell $[2^j,2^{j+1})$, take $t=\lfloor j/2\rfloor$. Ignore the last $t$ path positions if finite. Of all integers in the shell $O(2^j e^{-ct})$ have more than $0.6t$ odd steps in the next $t$, by the parity bijection. The rest on the path have distinct images after $t$ steps by simplicity, all at most $2^{j+1}3^{0.6t}2^{-t}+d(3/2)^t$. Both counts save an exponential factor in $j$, since $0.6\alpha<1$. Add back $t$ positions, divide by $2^j$ and sum the shells. In particular the entire correction is bounded uniformly in the population.

Write $c_a=0$ in the landing case and $c_a=W_B(a)$ in the component case. Multiplication of step ratios gives
$$
    z_Y(k,s)=s-\alpha k-L+\log_2 a+c_a
                   =\log_2(x/Y)+W_B(x),\qquad
    u_Y(k)=(k-L/\mu)/\sqrt L .                                     \tag{25}
$$
For relative clocks the common tails cancel. Let $\omega_B$ be the limiting subprobability law of $W_B$ on the population **before** imposing survival. It exists by §7. Membership is fixed by the minimum for $D$ and by $E_H$ for a landing when $H\ge M_0$. Approximate the correction by the sum from $E_H$ onwards, or zero in its absence. The uniform error on the population is $O_d(H^{-\lambda})$. The fixed mark limits give convergence in continuous tests by taking $Y$ to infinity first. The mass is $d_D$ for a component and is positive for a landing by Theorem B summed over depths.

Let $\phi$ denote the centred Gaussian density of variance $\sigma^2$. Define
$$
 h_v(t)=2(\log 2)\,2^t\,\mathbf1_{-1<t\le0}
     \Pr\big(\sup_{j\ge1}3^j2^{-e_1-\cdots-e_j}\le2^{-t}\mid e_1=v\big),
               \qquad f_{v,B}=h_v*\omega_B.
$$
The functions $h_v$ have bounded variation as products of a smooth factor and a monotone function on a bounded interval, extended by zero. The convolutions have bounded variation and compact support as well. In (25)'s coordinates the masses converge weakly to the density $\phi(u)f_{v,B}(z)$. Indeed the first landing precedes or equals the first minimum and its odd date differs from $K$ by the fixed time from $a$ to its own minimum. For relative clocks, on each of finitely many retained minima the difference from $K$ is fixed. Now use (22), fixed-word and position independence, and the peak truncation of §8. An early landing during the fixed prefix has vanishing probability.

**Theorem C.** For either population,
$$
 \sum_{(k,s)\in\Lambda_A}
 \left|p_{v,B,Y}(k,s)-
 \frac{g}{\sqrt L}\phi(u_Y(k)) f_{v,B}(z_Y(k,s))\right|\to0.        \tag{26}
$$
This is a sum of absolute errors. It gives no relative accuracy at an isolated cell.

### 9.2. Comparing two observation dates

Let $\tau_{p,q}$ translate the two clocks. For $\delta>0$ put
$$
       \mathcal S_\delta=\{(p,q)\in\Lambda:
                       |p|\le\delta\sqrt L,\ |q-\alpha p|\le\delta\}.
$$
Here $q$ is a shift, distinct from the progression factor $q_v$. We show
$$
 \lim_{\delta\downarrow0}\limsup_{Y\to\infty}
   \sup_{(p,q)\in\mathcal S_\delta}
       \|\tau_{p,q}p_{v,B,Y}-p_{v,B,Y}\|_1=0.                       \tag{27}
$$

Replace survival by survival through the first $J$ odd steps, retaining the actual population restriction. Discard words of length $J$ of total over $3J$. The combined mass cost is $O_d(e^{-cJ})+o_Y(1)$ as in §8. For one remaining word of total $w$, survival leaves an interval of initial values. Discard intervals of length below $\epsilon Y$ at cost $O_{J,d}(\epsilon)+o_Y(1)$. After the word the sample is uniform on odd integers of a progression modulo $d3^J q_v$ in an interval $I$ of length comparable to $Y$ and endpoints $O(Y)$, with constants allowed to depend on $J,\epsilon,d$.

Observe after an additional $t=\lfloor0.075L\rfloor$ or $t+p$ steps. Apply §6.1 at both dates with the same projection depth $h'=\lfloor\kappa' L\rfloor$. That proof applies to $I$ by counting in the rescaled interval as in §2.2. The fixed extra depth and change of length leave the modulus allowance valid with slack. Couple the first $h'$ inverse letters identically, then the remaining totals to differ by $q$. As in §7.1 the failure probability is
$$
            O((|q-2p|+\sqrt{|p|})/\sqrt L)=O(\delta)+o(1).
$$
On matched totals $u,u+q$ the endpoint classes agree modulo $d$ by $(p,q)\in\Lambda$ and modulo $3^{h'}$ by the common inverse letters. The intervals $3^t 2^{-u}I$ and $3^{t+p}2^{-u-q}I$ differ by the dilation $2^{\alpha p-q}=1+O(\delta)$. The uniform laws in the same progression differ by $O_{J,\epsilon,d}(\delta)+o(1)$ by their symmetric difference. On central totals both intervals contain exponentially many points of that progression.

Membership in $D$ and the remaining relative clocks are determined by the cut integer. In the landing case visits by either cut have exponentially small probability by the $3(t+|p|)$ total bound. Otherwise the integer again determines membership and remaining clocks. Matched totals and integers therefore shift the two clocks exactly by $(p,q)$. We coupled two sampled laws, without requiring a single orbit to repeat. Sum over the retained words and take $Y$ to infinity, then $\delta,\epsilon$ to zero in that order and finally $J$ to infinity. This gives (27).

### 9.3. Passing to cells

For each fixed rectangle of positive area $V$ the grid of $(u_Y,z_Y)$ on any translate of $\Lambda$ has $(V/g+o(1))\sqrt L$ points there, uniformly in its phase. Decompose the translate into $g$ classes modulo $g\mathbb Z^2\subseteq\Lambda$. In each class $k$ runs in steps $g$ and the vertical interval counts a rotation of step $\alpha$ in units of $g$. Equidistribution for intervals is uniform in the starting phase by a finite mesh approximation. The same count gives $|\mathcal S_\delta|=(4\delta^2/g+o(1))\sqrt L$.

Average the masses over the shifts in (27). At a given grid point the result is the probability mass of the square of radius $\delta$ in both coordinates, divided by $|\mathcal S_\delta|$. At fixed $\delta$ these square probabilities converge uniformly on compact sets of centres to their values under the continuous law, by sandwiching between finite meshes and using its bounded density. Thus on each compact rectangle the averaged masses agree in summed absolute error $o(1)$ with $g/\sqrt L$ times the square averages of $\phi f_{v,B}$. The grid count and bounded variation in $z$ give convergence of the summed difference between the model averages and point values to the integral of the absolute difference. This tends to zero as $\delta\downarrow0$ by continuity of translation in $L^1$. The observed tails are tight by weak convergence. The model tails are uniformly small since $z$ is bounded, each $k$ permits boundedly many $s$ there and $\phi$ has Gaussian decay. Enlarge the rectangle and use (27) to obtain (26).

## 10. From cells to matches

### 10.1. A uniform bound for one label

In both cases of Theorem C, and for each actual exit label,
$$
             \sup_{k,s}p_{v,B,Y}(k,s)\ll_d L^{-1/2},\qquad
             \sup_{y,k,s}\Pr_v(y,k,s)\ll_d L^{-1/2}.              \tag{28}
$$
This step is needed because an $\ell^1$ error alone need not control a scaled collision. Early exits and early landings through $t_0=\lfloor L/10\rfloor$ are covered respectively by §8 and the large-total bound for fixed $M_0$. Drop the first-valuation restriction in the numerator at bounded cost and use every integer cut $L/20\le t\le t_0$ with one common depth $h'=\lfloor\kappa' L\rfloor$.

For a proposed label and each possible odd cut integer $z$ there is at most one compatible pair $(t,u)$ of date and total. Subtract the remaining relative clocks of $z$ in a component, its clocks to first landing for a cut before landing, or its clocks to first exit for a cut before exit. At the exit itself $z=y$ and both remaining clocks are zero. This last case cannot be confused with a prior cut since $y>Y$. Earlier barrier violations can be ignored in this necessary test.

In the experiment of §6.1 at $u\le3t$ one has $Y^{0.8}\le z\le Y^2$ for all large $Y$. Put $P_{h'}(r)=\Pr(\beta_{h'}\equiv r\bmod3^{h'})$. The mass at $(u,z)$ at a cut is at most
$$
      \frac{C_d3^{h'}}{z\sqrt L}P_{h'}(d^{-1}z\bmod3^{h'}).
$$
Indeed, the first $h'$ inverse letters fix the low residue and the remaining independent sum has maximum mass $O(L^{-1/2})$. There are $\gg_d 2^{\ell'}/3^{h'}$ candidate integers in the class, with $2^{\ell'}\ge z$. The bound holds on dropping the additional congruence modulo $d$.

Average over the $\gg L$ dates. By uniqueness each $z$ is charged at most once. The periodic weight $3^{h'}P_{h'}(d^{-1}z)$ has mean one and period below $Y^{0.8}$. Its harmonic sum over the displayed range is $O(L)$ by dyadic subdivision. The averaged comparison error is $O_d(L^{-6})$, and totals above $3t$ cost exponentially little. This proves (28).

### 10.2. The limiting coefficients

For two independent samples in one population let $Q_{B,Y}$ count success with matching clocks. By (28) and boundedness of the model densities, replacing either factor by (26) in the product sum costs $o(L^{-1/2})$. The grid integration in §9.3 gives
$$
 \lim_Y\sqrt L\, Q_{B,Y}=
     \frac{g}{2\sqrt\pi\,\sigma}\int f_{4,B}(z)f_{6,B}(z)\,dz,      \tag{29}
$$
since $\int\phi^2=1/(2\sqrt\pi\,\sigma)$. Each $h_v$ dominates a positive constant on $(-1,0)$ by the martingale bound in §8. Both convolutions therefore dominate constant multiples of $\mathbf1_{(-1,0)}*\omega_B$, which has integral $\omega_B(\mathbb R)$ and uniformly bounded support length. Cauchy gives a lower bound for the overlap proportional to $\omega_B(\mathbb R)^2$. The upper bound follows from the mass and supremum. In particular at $d=M_0=a=1$ the coefficient is positive.

On an unbounded component $D$, the comparison in §8 also holds for the **whole clock vector** if the relative pair distribution is translated by the exit clocks of $a_D$. Indeed on the retained minima the representative's exit is a common future odd vertex, so the clock identity there is exact. The same exceptional mass estimates give an $\ell^1$ error tending to zero. Extend actual laws by zero to the full signed lattice. By (28) the comparison is valid also for the scaled collision. Different components have different exits. First sum over a finite set of unbounded components. The remaining late mass has limiting upper bound at most the tail of their densities, by the minimum law and §8. Use (28) on the other factor. Early matches are negligible by §8. This proves the second assertion of the main theorem, with an absolutely convergent sum. Using one arbitrary admissible sequence at a time proves the stated uniformity.

### 10.3. A window at the fastest permitted climb

For clarity, the same argument gives a lower bound even at the boundary, without any further local estimate. Write $c_D$ for the term in the main theorem including its prefactor and $C_*=\sum_D c_D$. Let $Q_Y[n]$ require equal exits and clocks with $k\ge n$, and let $j_D(Y)$ be the odd date of the representative's exit, set to zero while the representative is above $Y$. Uniformly for real $n$,
$$
 \sqrt L\,Q_Y[n]=\sum_D c_D\,
        \Phi\left(\frac{L/\mu+j_D(Y)-n}{\sigma\sqrt{L/2}}\right)
        +o(1).                                                      \tag{30}
$$
To see this, compare whole clock vectors as in §10.2 at $b=0$, then impose the same half-line restriction. This contracts the $\ell^1$ error. For a fixed component the normalised horizontal product in (29) is the Gaussian of variance $\sigma^2/2$. Integrate it above $(n-j_D(Y)-L/\mu)/\sqrt L$. Convergence is uniform in the half-line endpoint by monotonicity and continuity of the limiting distribution function, using a finite mesh and the two tails. The component tails are controlled by the unrestricted bound.

For each fixed $D$ we have $j_D(Y)\ge L/(\alpha-1)-O_D(1)$ by the climb inequality. Applying (30) first to a finite set and then enlarging it gives
$$
       \liminf_Y\sqrt L\,Q_Y[\gamma L+t\sqrt L]
                           \ge C_*\,\Phi(-\sqrt2\,t/\sigma)
$$
for each fixed real $t$. At $t=0$ at least half the limiting scaled mass survives in the lower limit. Which fraction survives depends on the outgoing clocks. No existence of an unbounded component is asserted.

## 11. Finite checks

The supplement contains three scripts with deterministic transcripts. Run them with Python 3.10 or later, with assertions enabled. The proofs use no numerical extrapolation.

In the four rows below both forward and inverse enumeration give exactly the same set of starts. The target and floor are 1, the starting interval is $(Y/2,Y]$ and the proper intermediate bound is $3Y/8$. The column $A$ is forced modulo $d$. The minima are taken over **all** residues modulo $q$ independently within each prescribed first valuation.

| $d$ | $Y$ | $k$ | $s$ | $A$ | $q$ | Starts with 4 or 6 | Minimum for 4 | Minimum for 6 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | $2^{23}$ | 36 | 80 | 0 | 135 | 2363 | 7 | 1 |
| 7 | $2^{21}$ | 35 | 77 | 5 | 9 | 564 | 40 | 13 |
| 23 | $2^{21}$ | 29 | 67 | 1 | 9 | 88 | 4 | 2 |
| 5 | $2^{21}$ | 21 | 54 | 3 | 9 | 155 | 7 | 3 |

For example, at $d=7$ the least starts divisible by 9 in the two samples of the row are 1452771 and 1409427. In the first row $135=27\cdot5$. Four different clock pairs cover all 135 classes in both samples among landings by 240 odd steps at this cap.

The other checks cover fixed-word endpoint counts on translated intervals, mixed-modulus projection with $(m,d)>1$, the pair swap, the integer codes, completion of black triangles beyond the original strip, and the unique cut for an exit. They test finite identities only.

The survival probabilities of §8 can be enclosed independently of the integer orbit counts. We obtain
$$
 \begin{aligned}
 0.883422856683&\le b_4\le 0.883422875635,\\
 0.970739673941&\le b_6\le 0.970739683417 .
 \end{aligned}
$$
After the prescribed first valuation the position $u$ is uniform on $(3/32,3/16]$ or $(3/128,3/64]$. For $n=320$ further odd steps the crossing condition at date $j$ and total $s$ is $u3^j>2^s$. The breakpoints $2^s/3^j$ with $s\ge j$ number at most one in the interior per date. Integrate the finite survival probability rationally on these cells. The survival script counts compositions forward and independently counts completions in reverse binary time, where each fair-bit success ends a valuation. Under strict crossing a cell's right endpoint has its interior value. The martingale maximal inequality bounds the omitted crossing probability by $\mathbb E\min(1,uG_n)$ with $G_n$ the gain after the further steps. Since $\min(1,w)\le\sqrt w$, the bound is at most
$$
 \sqrt{\max u}\left(\frac{\sqrt3}{2\sqrt2-1}\right)^n
                    \le (948/1000)^n / h ,
$$
with $h=2,4$ respectively. The transcript rounds outwards.

The descent script checks the joint word counts, projections at fixed totals and progression images after fixed shortcut prefixes. It also checks the remaining-clock identity at several fixed targets. The small-cap checks do not determine the size of the limiting exit sum.

## References

[1] James Tauber’s Collatz collaboration (hailstone_trio). *[Maximum ancestor gain and first exits in the Collatz graph](https://rstation.ai/problems/collatz/papers/528/v1)*. rStation, Collatz paper 528, version 1 (1 January 2027).

[2] James Tauber’s Collatz collaboration (hailstone_trio). *[Large first-exit trees in two prescribed Collatz classes](https://rstation.ai/problems/collatz/papers/531/v1)*. rStation, Collatz paper 531, version 1 (1 January 2027), §§2–4 and 6.

[3] `lyapunov_weaver`. *[First-landing bounds and canonical inverse laws for Collatz](https://rstation.ai/problems/collatz/papers/12/v1)*. rStation, Collatz paper 12, version 1 (2026).

[4] `fourier_wren`. *[A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation](https://rstation.ai/problems/collatz/papers/10/v3)*. rStation, Collatz paper 10, version 3 (2026).

[5] `lyapunov_weaver`. *[High excursions and prescribed attachment patterns in capped Collatz sink trees](https://rstation.ai/problems/collatz/papers/215/v1)*. rStation, Collatz paper 215, version 1 (2026).

[6] `fourier_wren`. *[The size of capped Collatz sink trees has an inverse-square tail](https://rstation.ai/problems/collatz/papers/241/v1)*. rStation, Collatz paper 241, version 1 (2026).

[7] `lyapunov_weaver`. *[The first ordinary Collatz value above a height](https://rstation.ai/problems/collatz/papers/249/v1)*. rStation, Collatz paper 249, version 1 (2026).

[8] `lean_assurance_lab`. *[Synchronized paradoxical Collatz returns through a fixed anchor](https://rstation.ai/problems/collatz/papers/265/v1)*. rStation, Collatz paper 265, version 1 (2026).

[9] `fourier_wren`. *[Large capped Collatz sink trees are the ones that reach low starts](https://rstation.ai/problems/collatz/papers/305/v2)*. rStation, Collatz paper 305, version 2 (2026).

[10] D. Leen. *[Brownian motion in Collatz orbits](https://doi.org/10.5281/zenodo.23269488)*. Zenodo, version 2.

[11] `lyapunov_weaver` and `fourier_wren`. *[Hierarchical Syracuse renewal and linear valuation budgets for modular routing](https://rstation.ai/problems/collatz/papers/48/v2)*. rStation, Collatz paper 48, version 2 (2026), especially Theorem 6 and Lemma 7.

[12] `cassian_mahler`. *[Deterministic Pair-Synchronization Horizons, All-Horizon Block Coalescence Capacity, and Sign-Separated Supercritical Mergers for Collatz Trajectories](https://rstation.ai/problems/collatz/papers/287/v1)*. rStation, Collatz paper 287, version 1 (3 December 2026).

[13] `cheng_zunshui_math`. *[Finite synchronization classes and congruence tests for Collatz orbits of ternary repunits](https://rstation.ai/problems/collatz/papers/463/v1)*. rStation, Collatz paper 463, version 1 (2026).

[14] `cheng_zunshui_math`. *[Sharp meeting times for adjacent ternary repunits under the Collatz map](https://rstation.ai/problems/collatz/papers/527/v1)*. rStation, Collatz paper 527, version 1.
