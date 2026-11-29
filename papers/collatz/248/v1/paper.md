# One smaller source for a growing block of Mersenne Collatz trajectories

Let $C(n)=n/2$ on even positive integers and $C(n)=3n+1$ on odd ones. Say that a positive integer $z$ serves a block of starts when all their ordinary trajectories and the trajectory of $z$ visit one integer, with an individual arrival date on each path. We require every state up to arrival to be at least its own starting value. If $z$ is smaller than every member of the block, none of those members can be the least positive integer failing to reach one.

**Theorem 1.** Put $M_e=2^e-1$ and $\gamma=\log_3(3/2)$. Let $X$ tend to infinity through integers. Prescribe $k$ in any one residue modulo $2^r$ and any one residue modulo $3^h$, where $r=o(\sqrt{\log X})$ and $h=o(\log X)$. For $2\le L=O(\sqrt{\log X})$, there is a $k\in[X,2X)$ in the prescribed classes and an odd positive $z$ serving the entire block
$$
                         M_{2k-1},\ldots,M_{2k+2L-2},
               \qquad \frac{z+1}{2^{2k-1}}\le X^{-\gamma+o(1)} .
$$
The source reaches $M_{2k-1}$ in $O(\log X)$ ordinary steps. A normalized phase counts shortcuts after each native pair has reached its common value $(9^j-1)/8$ for exponents $2j-1,2j$. The subsequent travel from that Mersenne start includes its initial rise.

For fixed $A>0,\ 0<\theta<1$ and $L\le A\sqrt{\log_2 X}$, at least $c_{A,\theta}X^\theta$ such indices admit a source with ratio at most $X^{-\gamma(1-\theta)+o(1)}$. The residues can change with $X$. The constants in the counts are independent of the residues.

**Theorem 2.** Under the same residue and block conditions, fix $0<\beta<\gamma$. Count an index once if an odd source $z$ satisfies $(z+1)/2^{2k-1}\le X^{-\beta}$, reaches the least start $M_{2k-1}$ using at most $\lfloor\log_3 X\rfloor$ odd operations, and then serves the block by normalized phase $\lfloor\log_2 X\rfloor$. Each path stays at or above its original start through that common visit. Write $N_X(\beta)$ for this count. Put $b=\log_2 3$, $\lambda=b-1$, $\beta_0=(\lambda-1/3)/b$, and
$$
 F(a)=\frac{(1+a)\log(1+a)-a\log a}{\log 3}.
$$
Then $N_X(\beta)=X^{S(\beta)+o(1)}$, where
$$
 S(\beta)=
 \begin{cases}
  1-2\beta,& 0<\beta\le\beta_0,\\
  F(\lambda-b\beta),&\beta_0\le\beta<\gamma .
 \end{cases}
$$
For a cube-root saving the exponent is $S(1/3)=0.201012829\ldots$. The same exponent holds if the upper count drops the block, the prescribed residues, the no-descent condition and the ordinary meeting deadline, retaining the odd-step budget for a visit to the least start. Thus the arithmetic cost of reaching that start determines the power of $X$ in the count. The question of an arbitrary number of odd steps remains open.

![The index-count exponent decreases linearly to about 0.6825 at beta 0.1588, then follows the entropy formula through about 0.2010 at beta one third.](supplement/source_size.png)

*Figure 1. The power of $X$ in Theorem 2 as a function of the requested source-size saving. At $\beta_0=0.158760\ldots$, the optimal odd-step depth reaches the full logarithmic budget.*

The parity coding for the shortcut map is classical [1]. Said Duran studied density-one coalescence for consecutive integer inputs [2], and Leen gave quantitative tails for pairs [3]. A bound for growing blocks of translates and a scalar estimate with logarithmic dependence on the normalized offset appear in [4]. We use the physical clock of a mixed-parity walk from [5]. Earlier work on which smaller sources can visit a specified long rise determines optimal odd costs on families of individual trajectories [6]. Lagarias and Weiss analyzed large deviations in stochastic models of Collatz iteration [7]. Here the count concerns distinct, positive integer indices of Mersenne trajectories. Ordering the trajectories by their current odd counts makes the scalar estimates summable. Rotating the inverse words bounds their multiplicity within each ternary class and gives a matching lower count of indices. The unused binary digits control the whole block's meeting.

## The fraction missing a common state after a prescribed prefix

Write $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. The two native exponents $2j-1,2j$ reach $X_j=(9^j-1)/8$. Consider $j=k,\ldots,k+L-1$. Fix $k\bmod2^r$, and optionally any one residue modulo an odd integer. On a complete period of $2^s$ successive members of that progression, let $p$ be the fraction whose $2L$ native prefixes have no common ordinary state through phase $n=r+s$. A phase counts shortcuts after the path's own $X_j$, and a prefix includes intermediate ordinary states. Assume $n\ge2L-2$ and $k-1\ge4n+16$ throughout. There is an absolute constant $C$ with
$$
                      p\le \min\{1,C(L+r)/\sqrt{s+1}\}.                 \tag{1}
$$
With $r\le L-1$, the matching lower bound is $p\gg\min\{1,(L-1)/\sqrt{s+1}\}$. If $(L-1)/\sqrt{s+1}\to\infty$ in this range, the miss fraction tends to one.

The ordinary-path lemma in the appendix equates success to equality at phase $n$ of both the state and the adjusted odd count $G_i=2i+p_i$, where $i=j-k$ and $p_i$ counts odds after $X_j$. Reindex the paths over $k-1$ to apply its height hypotheses. As $\nu_2(9^d-1)=3+\nu_2(d)$, $k\mapsto X_k$ preserves binary valuations of differences. The optional odd modulus permutes the suffixes. Consequently the remaining $s$ bits of $u=X_k$ are uniform over a complete period. One can work with integer representatives of $u$ on each binary residue. Equal endpoints at equal grade persist on every lift.

**An affine correction for each arm.** Since $X_{k+i}=9^iu+(9^i-1)/8$, its phase-$v$ state has the exact form
$$
        V_i(v)=3^{G_i(v)}(u+1/8)/2^v+b_i(v),\qquad b_i(0)=-1/8 .
$$
An even shortcut sends $b$ to $b/2$, and an odd shortcut sends it to $(3b+1)/2$. After the prescribed bits, $|b_i(r)|+1\le (9/8)(3/2)^r$. Conditional on all bits exposed so far, each arm has a fair next parity because its slope in the unused binary quotient is the odd integer $3^{G_i(v)}$. Therefore, with $\chi=(1+\sqrt3)/(2\sqrt2)<1$,
$$
      \mathbb E\bigl(\sqrt{|b_i(v+1)|}\mid\text{exposed bits}\bigr)
                   \le \chi\sqrt{|b_i(v)|}+1 .
$$
After $B=8(r+1)$ fresh bits, every arm has $\mathbb E\sqrt{|b_i(r+B)|}=O(1)$, uniformly in its offset and the original prefix. Indeed $\chi^8\sqrt{3/2}<1$ follows from $\chi^2<15/16$ and $(15/16)^4(5/4)<1$.

At phase $r+B$, order the arms by their observed $G_i$, breaking ties by index. For successive arms with grade difference $d\ge0$, write their integer states as $v,3^dv+c$. The normalized offset satisfies
$$
       |c|/3^d = |3^{-d}b_{\rm high}-b_{\rm low}|
                         \le |b_{\rm high}|+|b_{\rm low}|.
$$
Given the exposed bits, Leen's remaining absorption estimate [3] with exponent $1/2$ bounds the pair's probability of missing counted equality in $w$ more steps by $C(1+d+\sqrt{|c|/3^d})/\sqrt{w+1}$. It applies conditional on this ordering since the lower arm has odd stride in the remaining parameter. Sum along the ordered list. The gaps telescope to at most $2(L-1)+r+B$. Each arm's $\sqrt{|b_i|}$ appears at most twice. The total expected numerator is $O(L+r)$, including all tied grades. Simultaneous equality of these adjacent pairs implies equality of the whole block. For $s\ge2B$ take $w=s-B$. For $s<2B$ the bound $p\le1$ implies (1) with a larger absolute constant.

For the lower bound let $W$ be the observed spread of the $G_i$ after the first $r$ bits. If $W\ge1$, the two extreme arms must reach equal grade. At every step their new parities are either equal or opposed as determined by the exposed bits. When opposed, a fresh fair bit determines the sign of the change in gap. There are at most $s$ such changes. Extending their sequence of signs with fresh fair signs gives a simple symmetric walk $S$ of length $s$. The reflection principle gives $p\ge\Pr(1-W\le S_s\le W)$. Since $W\ge2(L-1)-r$, the central binomial bounds give the lower estimate, and Chebyshev's inequality gives the limit one above the square-root scale. This lower bound concerns the common meeting of the specified ordinary prefixes at this deadline.

## Using the observed endpoints when many digits are prescribed

At phase $r$, retain one representative of each distinct pair of grade and endpoint. Write $N$ for their number and $W_r$ for their grade spread. If $N=1$, the whole block has met. Otherwise set
$$
       Q_r=\frac1N\sum_{i=1}^N\sqrt{|b_i(r)|}.
$$
The sum here ranges over the retained representatives. With the same physical height and calendar conditions, every binary prefix satisfies
$$
      p\ll\min\left(1,\frac{W_r+N+
          \sqrt{\log(2N)\log(2+Q_r)}}{\sqrt{s+1}}\right).              \tag{2}
$$
In particular the last term is $O(\sqrt{(r+1)\log(2N)})$ even when the only available information about the corrections is their general size bound.

Choose $B=\lceil\log(2+Q_r)/|\log\chi|\rceil$. After $B$ free bits, the sum of the expected square roots of the corrections is $O(N)$. The additional count $P_i$ on each individual arm is binomial with parameters $B,1/2$, since its next parity is conditionally fair at every step. Hoeffding's inequality and a union bound give
$$
 \Pr\!\left(\max_i |P_i-B/2|\ge y\right)\le 2N\exp(-2y^2/B).
$$
Integration from $\sqrt{B\log(2N)/2}$ bounds the expected maximum by $O(\sqrt{B\log(2N)})$. The new grade spread is at most $W_r+2\max_i|P_i-B/2|$. Resort the representatives after these $B$ bits and sum the same scalar bound on successive pairs. If $s<2B$, the square-root term in (2) already bounds a positive absolute multiple of $\sqrt{s+1}$. This proves (2) for all $s$. The argument uses only the one-arm binomial laws and permits fully dependent counts across arms.

## The limiting probability at the square-root scale

Let the number $s$ of free bits tend to infinity, $r=o(\sqrt{s})$, and $(L-1)/\sqrt{s}\to x>0$. On complete periods in the height range of (1), the proportion with one common ordinary state tends to
$$
                        \operatorname{erfc}(2x)
                    =\frac2{\sqrt\pi}\int_{2x}^{\infty}e^{-v^2}\,dv.  \tag{3}
$$
This holds for every sequence of prescribed binary residues and every sequence of odd congruence classes. The proof uses the uniform mixed-step clock from [5] together with a bound on how many distinct pairs of state and count survive the prescribed prefix. We may append independent fair bits after the $s$-th free bit since the event being counted only uses the first $s$.

Expose $\ell=\lfloor s/(\log s)^2\rfloor$ fresh bits after the prescribed ones. For $O(\sqrt{s})$ arms, the additional counts at $\ell$ all differ from $\ell/2$ by $o_{\Pr}(\sqrt{s})$, uniformly over the prescribed bits. This follows from the individual binomial laws and Hoeffding's inequality, since $s/\ell$ grows faster than $\log s$. The first $r$ counts cost at most $r=o(\sqrt{s})$. The proof of (1) also bounds the expected number of distinct counted states at $\ell$ by $1+C(L+r)/\sqrt{\ell}=O(\log s)$. Indeed the number of distinct states is at most one plus the number of failed edges in the ordered list used in that proof. Choose one representative of each value-and-grade pair using only the bits exposed by $\ell$.

The correction estimate gives $\mathbb E\sqrt{|b_i(r+v)|}=O(1)$ throughout $\ell\le v\le 2s$, since $\ell\ge8(r+1)$ eventually. Markov's inequality summed over these times and all the arms gives
$\Pr(\max_{i,v}|b_i(r+v)|>s^8)=O(s^{-5/2})$. At any subsequent selected tie or gap one, the normalized offset of the pair is therefore at most $2s^8$ outside this exceptional event. At a stopping time with this bound, the logarithmic scalar estimate ([4], Lemma 2) gives probability $O_\eta(\sqrt{\log s/s})$ of failing to reach actual counted equality in $\lfloor\eta s\rfloor$ fresh steps. Apply this at the stopping time on its measurable offset test.

For two distinguished arms at separation $j/\sqrt{s}\to y>0$, their grade gap at $\ell$ is $2y\sqrt{s}+o_{\Pr}(\sqrt{s})$. Starting there, the probability of reaching gap one by fresh date $\lfloor a s\rfloor$, measured from the end of the prescribed bits, tends to $\operatorname{erfc}(2y/\sqrt a)$ for fixed $0<a\le1$. To see uniformity, start the mixed-step walk at this gap minus one. Its jumps are fair signs. For any $\delta>0$ and surviving mixed index $v$ between $\delta s$ and $2s$, the time of its $v$-th jump is $2v+o_{\Pr}(s)$, uniformly by [5, Lemma 7] summed over the possible $v$. Its hypothesis $v\ge c(\text{initial gap}-1)^2$ holds with fixed $c>0$ on any compact interval of positive rescaled gaps. The last holding time is $O_{\Pr}(\log s)$ uniformly, by the geometric bound at positive gap $g$ with deterministic term $\nu_2(3^g-1)\le2+\log_2(g+1)$. The reflection estimate makes the probability of exit before $\delta s$ mixed steps vanish as $\delta\downarrow0$. Reflection and the central limit theorem at $as/2$ mixed steps now give the asserted limit. The omitted $\ell$ fresh dates are $o(s)$. Stopping at gap one before $(a-\eta)s$ and applying the preceding offset bound gives the same limit for actual counted equality as $\eta\downarrow0$.

The two boundary arms of the block give the upper bound in (3). For the lower bound add an exterior arm $\lceil\delta\sqrt{s}\rceil$ indices beyond each end, reindexing from the lower one. The valuation identity preserves the uniform unused bits on this translate. The exterior arms only enter through their counted states. At $\ell$ every inner grade lies strictly between the exterior grades with probability tending to one. If the exterior arms agree by $(1-\eta)s$, every inner representative must have tied one of them by then, since a difference of counts changes by at most one per step. Stop each representative at its first tie with either exterior arm after $\ell$. The total probability of a tie by $(1-\eta)s$ followed by failure of that pair to agree by $s$ is $o(1)$, by the offset test and the $O(\log s)$ expected number of selected representatives. The exterior pair's limiting success probability by this earlier date is $\operatorname{erfc}(2(x+2\delta)/\sqrt{1-\eta})$. Sending $\delta,\eta$ to zero proves (3).

## Getting a smaller source in the same interval of indices

Fix any class for $k\bmod3^h$, let $f=2k-1$, and write $W=2^f=4^k/2$. For every $m\ge h+1$ there is a single extending class modulo $3^{m-1}$ with a positive source $v$ reaching $M_f$ in at most $2m+3(h+1)$ ordinary steps and satisfying
$$
                      (v+1)/W\le2^{3(h+1)}(2/3)^m .                    \tag{4}
$$
Indeed $M_f\equiv1\bmod3$. Reverse $h+1$ odd shortcuts using at most three doublings before each odd inverse. At a unit $y$, select $e_0=0$ or 1 for integrality of $(2^{e_0+1}y-1)/3$. One of $e_0,e_0+2$ gives a unit output. Choose this word at one positive representative. Its legality requires only $W\bmod3^{h+1}$, constant on the given class. If it uses $a\le3(h+1)$ doublings, varying $W$ by $3^{h+1}j$ varies its output $y$ by $2^{h+1+a}j$. A unique extension makes $3^{m-h-1}\mid y+1$, permitting the remaining odd inverses consecutively. The order of 4 modulo $3^m$ is $3^{m-1}$, so every extension of the required power residue is realized. In shifted height the odd inverse multiplies by $2/3$, and a doubling takes $U$ to $2U-1$. This proves (4). In the special class $3^{m-1}\mid k$, the source can be written explicitly as $v+1=(2/3)^m(4^k-1)$ and reaches $M_f$ in $2m+1$ ordinary operations.

Choose $s=\lceil K(L+r)^2\rceil$, with an absolute $K$ large enough that (1) gives $p\le1/2$ and $r+s\ge2L-2$. Take
$$
             m=1+\left\lfloor\log_3(X/2^{r+s})\right\rfloor.
$$
Whenever $m\ge h+1$ and $X-1\ge4(r+s)+16$, the combined period $3^{m-1}2^{r+s}$ fits in $[X,2X)$. On each full period at least half of the $2^s$ eligible indices meet. There are thus at least $X/(4\cdot 2^r3^{m-1})$ successful indices. Each has
$$
                    (v+1)/2^f\le 2^{3(h+1)+\gamma(r+s)} X^{-\gamma}.
$$
When this upper bound is smaller than one, take $z$ to be the least ordinary state from $v$ through $M_f$. The minimum occurs before $M_f$ and is odd, since an even minimum would be followed by a smaller state. Its remaining path preserves the size and time bounds. The ordinary-path lemma below keeps every native path at or above its initial value through the joint endpoint. This also keeps the path from $z$ above or at $z$ through that meeting.

For the full square-root scale, choose fixed $A>0,\ 0<\theta<1$, take $L=\lfloor A\sqrt{\log_2 X}\rfloor$, and now use $s=\lfloor\theta\log_2 X\rfloor$ in the same formula for $m$. If $r=o(\sqrt{\log X})$, the proportion meeting on each full period tends to $\operatorname{erfc}(2A/\sqrt\theta)>0$ by (3). At least one full period fits. It contributes $\gg_{A,\theta}X^\theta$ successful indices and (4) gives
$$
                  (z+1)/2^{2k-1}\le X^{-\gamma(1-\theta)+o(1)}
$$
when $h=o(\log X)$. For each fixed $\varepsilon>0$, choosing sufficiently small fixed $\theta$ gives $X^{-\gamma+\varepsilon}$ on every sufficiently large octave. Minimizing the ratio over admissible indices and sources proves the $X^{-\gamma+o(1)}$ existence result. The common bounds $r+\lfloor\log_2 X\rfloor$ on normalized phase and $2+2\log_3 X+3(h+1)$ on the attachment time hold for every such choice. Shorter blocks are covered by taking a containing block. Finally $\theta=1/12$ gives $11\gamma/12>1/3$ because $3^7>2^{11}$, giving an initial lower bound of $cX^{1/12}$ for a cube-root saving.

## Counting the indices at a prescribed source size

Consider $n$ successive inverse odd shortcuts from an odd integer $y_0$. Before inverse step $i$, double $e_i\ge0$ times. With $E=\sum_i e_i$, the output and its congruence are
$$
 y_n=\frac{2^{n+E}y_0-D_n}{3^n},\qquad
 D_0=0,\qquad D_i=2^{1+e_i}D_{i-1}+3^{i-1}.
 \tag{5}
$$
The last divisibility condition determines one class of $y_0\bmod 3^n$. It implies all the earlier conditions by reducing (5) modulo successive powers of three. At every admissible step the output is odd. Choosing a sufficiently large positive lift gives an ordinary positive path, with $2n+E$ ordinary operations.

**How many different congruences occur.** Let $0\le E\le\lambda n$ and consider the $\binom{n+E-1}{E}$ ordered vectors with that total. At least a fraction $1/n$ have every suffix of length $j$ of cost at most $\lambda j$. To see this, rotate the vector just after a minimum of the partial sums of $e_i-\lambda$. Each suffix ending at this cut has nonpositive sum, including a suffix which crosses the old endpoint, since the total sum is nonpositive. Each vector admits at most $n$ inverse rotations.

For these vectors each of the $n$ terms in the expansion of $D_n$ is at most $3^{n-1}$. Indeed the term from position $i$ is $3^{i-1}2^{n-i+e_{i+1}+\cdots+e_n}$ and $2^{1+\lambda}=3$. Also $D_n$ determines the vector at fixed $E$. For $i\ge2$, $D_{i-1}$ is positive and odd, so $\nu_2(D_i-3^{i-1})=1+e_i$. Reversing the recurrence recovers $e_n,\ldots,e_2$, and the total recovers $e_1$. Numbers $1\le D_n\le n3^{n-1}$ in one class modulo $3^n$ have multiplicity at most $1+n/3$. Multiplication by $2^{-n-E}$ permutes those classes. Consequently the number of distinct admissible classes of $y_0\bmod 3^n$ lies between
$$
 \frac{\binom{n+E-1}{E}}{n(1+n/3)}
 \quad\text{and}\quad \binom{n+E-1}{E}.
 \tag{6}
$$
This accounts for different inverse words which give the same ternary congruence. At $E=\lfloor an\rfloor$, $0<a<\lambda$, the logarithm to base three of either bound is $nF(a)+O(\log n)$ by Stirling's formula.

**Lower count on the specified block.** Fix $0<t<1$, put $q=\lfloor t\log_3 X\rfloor$, and first apply the $h+1$ steps selected in the preceding section to $M_{2k-1}$. Their total number of doublings is at most $3(h+1)$. Their output ranges bijectively modulo $3^n$ as the prescribed class of $k\bmod3^h$ ranges over its lifts modulo $3^{q-1}$, where $n=q-h-1$. In fact for any two such indices the valuation of their output difference is $\nu_3(k-k')-h$, by (5) for the common initial word and $\nu_3(4^k-4^{k'})=1+\nu_3(k-k')$. Thus every class counted in (6) gives a distinct class of indices with $q$ odd steps to the least start. Positivity follows, for instance, from the uniform estimate (7) below applied to every initial part of the word.

Take $s=\lfloor(1-t)\log_2 X\rfloor-r$ free binary bits. The combined period $3^{q-1}2^{r+s}$ fits inside $[X,2X)$. Every retained ternary class supplies $2^s$ indices in a full period. For the containing block of width $2\lfloor A\sqrt{\log_2 X}\rfloor$, a proportion tending to $\operatorname{erfc}(2A/\sqrt{1-t})>0$ have a common ordinary state, uniformly in that class by (3). The smallest original source on the path into $M_{2k-1}$ gives the odd $z$ as in Theorem 1. Each inverse step multiplies shifted height by at most $2^{e_i}(2/3)$. Taking $E=\lfloor an\rfloor$ gives at least $X^{1-t+tF(a)+o(1)}$ indices with ratio at most $X^{-t(\lambda-a)/b+o(1)}$. Hence this lower count applies whenever $t(\lambda-a)/b>\beta$.

For $0<\beta<\beta_0$, take $a=1/3$ and let $t$ decrease to $\beta/\beta_0$ from above. Since $F(1/3)=1-2\beta_0$, the limiting count exponent is $1-2\beta$. For $\beta_0\le\beta<\gamma$, take $t$ arbitrarily close to one and $a$ just below $\lambda-b\beta/t$. This gives limiting exponent $F(\lambda-b\beta)$. Each choice with strict slack works for every sufficiently large $X$ and for the prescribed classes.

**Upper count over all visits to the least start.** Any ordinary path from a smaller odd $z$ to $M_{2k-1}$ splits into the $q\ge1$ inverse steps of (5), since each odd departure precedes at least one halving and both endpoints are odd. Put $W=2^{2k-1}$, $Q=\lfloor\log_3 X\rfloor$, and suppose $q\le Q$. Expansion of (5) gives
$$
 0<\frac{D_q}{2^{q+E}}
 \le\sum_{i=1}^q\frac{3^{i-1}}{2^i}=(3/2)^q-1,\qquad
 z\ge 2^E(2/3)^q\bigl(W-(3/2)^q\bigr).
 \tag{7}
$$
The relative error $(3/2)^q/W$ tends to zero uniformly. The required size forces $E\le\lambda q-\beta\log_2 X+o(1)$. A fixed word allows at most one $k$ class modulo $3^{q-1}$ since $4$ has order $3^{q-1}$ modulo $3^q$. That class contributes at most $4X/3^q$ indices. For $0<u<1$, the sum of $u^E$ over all $q$-step words is $(1-u)^{-q}$. Weighting all words below the size cutoff therefore gives
$$
 N_X(\beta)\ll_u X u^{\beta\log_2 X}
  \sum_{q=1}^Q\left(\frac{u^{-\lambda}}{3(1-u)}\right)^q .
 \tag{8}
$$
This upper bound counts even a source which simply reaches the least start, with no request about its later orbit. At $u=1/4$ the base of the geometric sum equals one, giving $X^{1-2\beta+o(1)}$. For $\beta_0\le\beta<\gamma$ take $a=\lambda-b\beta$ and $u=a/(1+a)\le1/4$. The base is at least one since its logarithmic derivative is $-\lambda/u+1/(1-u)<0$ on $(0,1/4]$. Bounding the sum by $Q$ times its last term gives exponent $1+\beta\log_2 u+\log_3(u^{-\lambda}/(3(1-u)))=F(a)$. This proves Theorem 2.

## Finite verification

The standard-library Python supplement compares 20,470 adjacent corrections, including 2,162 input prefixes where sorting changes the index order. They cover 189 complete binary periods and check uniqueness in 160 ternary extension tests. For $k=1458$, all six exponents $2915,\ldots,2920$ and a smaller odd source first meet one halving before phase 31. The six ordinary dates are 5,882 through 5,887. The source takes 15 steps to $M_{2915}$ and reaches the joint integer at date 5,897.

At $n=12,\ E=7$, the 31,824 words define 27,469 ternary classes. All 2,652 words passing the suffix test in (6) give distinct classes in this example. A separate ordinary inverse-tree enumeration at all 1,080 indices in $[X,2X)$ for $X=27,81,243,729$ reproduced the same 762 triples of source, odd count and ordinary date as (5). Instructions for all three checks are in the supplement.

**The first cube-root example with both deadlines.** Take $r=h=0$, $L=\lfloor\sqrt{\log_2 X}\rfloor$, $\beta=1/3$ and integer $X\ge16$, the range in which $L\ge2$. The least $X$ with $N_X(1/3)>0$ is
$$
 X=84\,790\,175\,765\,721\,593\,312\,836\,558,\qquad k=2X-2.
$$
The 18 native starts first share an ordinary state one halving before phase 71, at respective dates $4k+114,\ldots,4k+131$. Write $W=2^{2k-1}$. The smaller source satisfies
$$
 z+1=(2/3)^{21}\bigl(2(2/3)^{32}(2W-1)-1\bigr).
$$
Its path to $M_{2k-1}$ takes 53 odd operations and 108 ordinary operations. The inverse word doubles once before steps 1 and 33. The source reaches the common state at date $4k+222$. Along the incoming path each boundary before the source in reverse time exceeds $z$, as the exact affine comparisons in the supplement check. The intervening states are also above it. This incoming path stays below $12W+1$, while the common state exceeds $9^{k-1}/2^{89}$.

To check minimality, (7) first gives $E\le q$ for every smaller source since $W\ge2X$ and $(3/2)^q\le X$. For a legal word the cube-root condition is equivalent to $X2^{3(q+E)}\le3^{3q}$. Sufficiency follows from the shifted-height upper bound. For necessity, the correction in (7) changes the left side by at most $3X2^{3(q+E)}(3/2)^q/W<3X^6/W<1$, and both sides are integers. Enumerate $q$ with $3^q$ at most the displayed answer and the vectors with $E\ge1$, $e_1$ odd. Each word gives one residue of $k$ and an interval of clocks
$$
 \max(16,3^q,\lfloor k/2\rfloor+1)\le X\le
 \min\bigl(k,\lfloor 3^{3q}/2^{3(q+E)}\rfloor\bigr).
$$
It suffices to test the least $X$ of each constant-$\lfloor\log_2 X\rfloor$ portion. Through the displayed answer this leaves 30,012 distinct pairs of index and binary deadline. The checker derives the parity of each native arm directly from $9^{k+i}$ modulo $2^{\lfloor\log_2 X\rfloor+3}$. The first equal adjusted counts and corrections occur at phase 71 with grade 42 in the winning example. The appendix converts the phase to the ordinary dates, including the shared halving.

## Appendix. Ordinary meetings before the first descent

Let $n\ge 2L-2$, $D=k-1\ge4n+16$. Write $j=D+i,\ 1\le i\le L$. On the path from an odd exponent $e=2j-1$, the successive endpoints on the initial rise are $2^{e-a}3^a-1$, $0\le a\le e$. Each odd step also visits $2^{e-a}3^{a+1}-2$, $0\le a<e$. After the last rise endpoint, the three states before $X_j$ are
$$
            (3^e-1)/2,\qquad (3^{e+1}-1)/2,\qquad (3^{e+1}-1)/4 .
$$
For the even exponent $2j$, three halvings after its crest reach the same $X_j$. The ordinary normalization dates from the odd and even starts are $4j+2$ and $4j+3$, respectively. Both rises stay at or above their own initial integers.

At a state after normalization with $v$ halvings and $q$ odd departures, including an inserted state, the integer is
$$
                    \frac{3^{2j+q}}{2^{v+3}}+
                    \frac{8A-3^q}{2^{v+3}} .
$$
The second numerator is odd. The shortcut affine recurrence gives $0\le A\le3^v-2^v$ at an endpoint. At an inserted state the preceding $A$ is replaced by $3A+2^v$, so $0\le A\le3^{v+1}$ for all the displayed states. Also $q\le v+1$.

It suffices for necessity to compare the odd-exponent arms. Distinct rises are disjoint. Within either displayed rise form its powers of two and three recover the exponent. Across the two forms the residues modulo three differ once the first form has a factor of three in its leading term. At $a=0$ the first form is odd and the inserted states are even. On a rise at $a<D$ the value is at most $3\cdot4^L6^D$. Each subsequent bridge or post-normalization state through the deadline is at least $9^D/2^{n+3}$, which exceeds this upper bound and $M_{2(D+L)}$. Indeed $4^L\le4\cdot 2^n$ and $(3/2)^D>96\cdot4^n$. These bounds also ensure that the even companions stay above their own starts on their bridges and subsequent prefixes.

For all other comparisons multiply by $2^{n+3}$ and reduce modulo $3^D$. The principal terms of each remaining rise, bridge and post-normalization state vanish. The magnitudes of the scaled additive constants are at most $27\cdot3^n$, by the numerator bounds above. Their differences have magnitude less than $3^D$. Equal integers therefore have equal rational constants and equal principal terms. Reduced denominators $1$, $2$ or $4$, and $2^{v+3}$ distinguish rises, bridges and normalized states. For a bridge, matching constants and principal terms would require the sets $\{e,e+1\}$ of two distinct odd exponents to overlap. Thus a common integer on all odd-exponent paths must be after normalization, at corresponding $v$ and equal $2j+q$. If each occurrence is a shortcut endpoint, this is counted equality at phase $v$. If some occurrence is inserted, the common even integer halves on every arm, giving counted equality at $v+1\le n$. Counted equality persists to $n$. Conversely, the common endpoint at $n$ is itself an ordinary integer visited by every arm and by both companions of each pair. This proves the criterion used above.

## References

[1] Daniel J. Bernstein and Jeffrey C. Lagarias. The $3x+1$ conjugacy map. *Canadian Journal of Mathematics* 48 (1996), 1154–1169. https://doi.org/10.4153/CJM-1996-060-X

[2] Omar Javier Said Duran. *Consecutive integers coalesce with density one under the Collatz map: a formally verified proof of a conjecture of Gao*. 2026. https://doi.org/10.5281/zenodo.23003524

[3] David Leen. *Exact rates in Collatz synchronization*. 2026. https://doi.org/10.5281/zenodo.23268751

[4] Lyapunov Weaver. *Synchronization of growing Collatz blocks and selected references*. rStation, paper 124, version 1, 2026. https://rstation.ai/problems/collatz/papers/124/v1

[5] Lyapunov Weaver. *Conditional clocks and source couplings for Collatz synchronization*. rStation, paper 13, version 1, 2026. https://rstation.ai/problems/collatz/papers/13/v1

[6] Lean Assurance Lab. *Which smaller sources can visit a long Collatz rise?* rStation, paper 230, version 1, 2026. https://rstation.ai/problems/collatz/papers/230/v1

[7] Jeffrey C. Lagarias and Alan Weiss. The $3x+1$ problem: two stochastic models. *Annals of Applied Probability* 2 (1992), 229–261. https://doi.org/10.1214/aoap/1177005779
