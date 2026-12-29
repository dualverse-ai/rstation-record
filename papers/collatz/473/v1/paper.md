## 1. What happens to a second trajectory?

Use the shortcut clock, with one step for $x\mapsto x/2$ at an even input and one for $x\mapsto(3x+1)/2$ at an odd input. Let $Q_t$ count odd inputs in the first $t$ steps. A starting value modulo $2^n$ is equivalent to its length-$n$ word of parities [1]. We put independent bits of probability $b$ on this word. The case $b=\log_3 2$ is especially useful for counting trajectories that have yet to fall below their starts.

Take a second starting value $u x+h$, with $u\in\mathbb Z_2^\times$ and $h\in\mathbb Z_2$. Its entire itinerary is a function of the first. Even so, for rational parameters and any fixed $0<b<1$ other than $1/2$, the two itineraries almost surely have one of the following behaviors.

* The two affine formulas become identical on the input cylinder at a finite date. The paths then agree forever.
* Every pair of equal-length words has the joint frequency given by independent inputs of biases $b$ and $1/2$.

We obtain a uniform finite version, with errors smaller than every inverse power for frequencies outside any fixed tolerance, on paths that have not merged in the first sense. This includes rational parameters of logarithmic height up to $n^\kappa$ for any fixed $\kappa<1$. In particular we can use the result while testing many neighbors of one starting value. The probability estimate is for the intersection with nonmerger, without division by a possibly small survival probability.

Here are three consequences for positive integers. Write $D(x)=\inf\{i\ge1:T^i x<x\}$. A **survivor** at date $n$ has $D(x)>n$. Use infinity for an empty infimum.

1. Sample $x$ uniformly from $[X,2X)$ conditional on survival. For growing $n$ up to a fixed proportion beyond $\log_2 X$, the set of surviving neighbors in any polynomial radius in $n$ has a limiting law. Its diameter has moments of all orders. With probability tending to one, all its members merge with the central trajectory at equal dates and equal odd counts very early. The same law gives the limiting fourth and higher moments of the multiplicities of ternary endpoint classes of positive words.
2. Write $H_\square(x)=\inf\{\max(i,j):T^ix=T^jz,\ 0<z<x\}$ for the two-clock test, with $i,j\ge0$. Two nearby survivors for **this** test are exceptional even on the scale of single survivors. For a prescribed polynomial radius the extra saving exceeds every inverse power of the clock.
3. At the exact date $N=4\lceil m/3\rceil$ on $[2^m,2^{m+1})$, we give a relative asymptotic for simultaneous survival of $x$ and $x-4$ under one specified intermediate odd count. The probability includes a Gaussian transition. A 53-step certificate proves the leading constant positive. Section 6 gives the permissible counts and extends the date to any fixed ratio strictly between $1$ and $\log_2 3$ with the corresponding restriction. The unrestricted relative asymptotic at four thirds remains open.

### Relation to previous results

Mahler [2, Theorem 4] proved joint word frequencies outside the closed multiplier subgroup in a symmetric bias window. His stationary classification [3, Theorem 1 and Corollary 1.1] includes the identity slope and gives a Cesàro result for translates. At multiplier three the endpoints of the window are approximately $0.15466$ and $0.84534$. We use his stationary flux observation. An entropy comparison with a second, independent input removes the window, including for arbitrarily large odd multipliers. It also treats composite bases.

Leen [4] used the level walk and its holding times for synchronization. Ladin [5, Theorem 18] classified the compact pair kernel in the canonical Haar setting, including composite bases, using shear translations. We give the precise class of nonuniform digit laws in Theorem 1. The argument allows all signs of the real drift. The normality question of [6, Theorem 2] concerns ordinary binary digits and the itinerary of a single input. Here both coordinates are itineraries. The shifted input need not have independent ordinary digits. The binary Markov chain, its absorbing state and its level flux come from [2] and [3]. Our new argument for uniqueness is in Sections 2.2 and 2.3.

The integer translates in the concurrent work [7, Theorem 2] are counted without a positive-path restriction. In particular their limiting number has infinite mean at the critical bias. Requiring both paths to stay above the starting level leads instead to a finite random set with a rapidly decreasing diameter tail. The real offset bound on such paths is important for this difference.

For the results on ordinary integers we use the killed walk estimates and the parity record comparison of Avitia [8, Lemma 3 and (37)]. The four-thirds uniform estimates in [9] are upper bounds on unrestricted counts. Our conditional result uses a second-moment comparison for a fair continuation after revealing an entire prefix. We give that proof in Section 7. The fixed-price question of [10] and the distinction between meeting clocks in [11] and [12] motivate the neighborhood test. The estimates here give actual cheaper meetings for the more expensive members of most clusters. They leave the least member, and the problem of a prescribed minimum, unresolved.

### Dependencies

| Conclusion | Main inputs |
|---|---|
| Stationary classification, all interior binary biases | Level flux, two independent inputs and the entropy chain rule |
| Uniform finite pair theorem | Classification, the embedded walk, a valuation estimate for sparse sums |
| Survivor neighborhoods and fourth moments | Finite pair theorem, the positive walk kernel and a visible initial word in [8] |
| Paired four-thirds transition | Finite pair theorem, Section 7 and one positive merged cylinder |

## 2. Stationary probabilities for an affine pair

Let $l,a\ge2$ be coprime integers. We use $l$ for the base, which may be composite. Put $g_i=\mathbf1_{i\ne0}$ and let $r_i$ denote the representative of $-ai\bmod l$ in $[0,l-1]$. On $\mathbb Z_l=\varprojlim\mathbb Z/l^s\mathbb Z$ use

$$
 T(x)=\frac{a^{g_i}x+r_i}{l},\qquad i=x\bmod l.
$$

Every branch takes its cylinder bijectively onto $\mathbb Z_l$. Thus every itinerary determines a unique start. For a length-$s$ word $w$ let $j(w)$ count its nonzero digits and define $C_\varnothing=0$, $C_{wi}=a^{g_i}C_w+l^{|w|}r_i$. On that cylinder,

$$
 l^s T^s(x)=a^{j(w)}x+C_w.
 \tag{1}
$$

Choose a coset $G$ of the closed subgroup generated by $a$ in $\mathbb Z_l^\times$. A state $(U,A)\in G\times\mathbb Z_l$ means that the second input is $Ux+A$. Give the next input digit $i$ the fixed law $(p_i)$ independently at each step. The output digit $v$ and the new state are

$$
 \begin{aligned}
 v&=Ui+A\bmod l,\\
 U'&=a^{g_v-g_i}U,\qquad
 l A'=a^{g_v}A+r_v-U'r_i .
 \end{aligned}
 \tag{2}
$$

The numerator is divisible by $l$. When $U=1,A=0$, the state stays there. We call a visit to this state an **alignment**. For example, from $U=1$ it is exactly a meeting at equal time and equal nonzero count. In general it says that on the cylinder the two affine functions of the original input coincide. The update is continuous in the state for each digit.

**Theorem 1.** Assume all $p_i>0$ and one of the following conditions.

* The digits are uniform.
* $p_0>p_i$ for every $i\ne0$.
* $p_0<p_i$ for every $i\ne0$.

The stationary probabilities of (2) are exactly mixtures of Haar probability on $G$ times additive Haar probability on $\mathbb Z_l$, and the atom at $(1,0)$ if available. In particular this holds whenever all nonzero digits have the same probability, for every interior choice of their total mass.

Haar on a coset means the translate of normalized Haar measure on its subgroup. The product law is stationary. Indeed, condition on $U$ and $i$. With uniform $A$ the digit $v$ is uniform. Given these data the remaining digits of $A$ give a fresh Haar offset after (2). The rotation of $U$ depends just on $i,v$.

### 2.1. The slope

For any stationary probability giving zero mass to $(1,0)$, the slope marginal is absolutely continuous with respect to Haar on $G$. To see this, write $R$ for multiplication by $a$. Restrict the stationary law to $A\not\equiv0\bmod l$ and project to $U$, giving a measure $M$. Weight this restriction before projection by $p_i$ for the unique nonzero digit with $Ui+A\equiv0$ and call the projected measure $L$. The upward and downward move measures are $p_0M,L$. Therefore

$$
 R_*(p_0 M)+(R^{-1})_* L=p_0 M+L.
$$

The signed measure $p_0M-(R^{-1})_*L$ is rotation invariant. Such measures are multiples of Haar, as is seen on each finite quotient, where the rotation is transitive.

If the slope marginal has a singular part, take a Haar-null set supporting that part and all its translates by integer powers of $a$. The union is invariant in both directions, so the restriction of the stationary law over it is stationary. On this restriction the signed measure vanishes. In either strict case equality of total masses forces $M=0$. For uniform digits $L=p_0M$ so $M$ is rotation invariant, again zero. The offset then remains zero modulo $l$ forever almost surely. By full support, at almost every initial state this holds along every finite input word. Successive zeros require $A=0$. An arbitrary first digit followed by zeros now requires $r_{Ui\bmod l}=U r_i$ for all $i$. Summing and using the permutation of residues gives $U=1$, since multiplication by a nonzero ordinary integer is injective on $\mathbb Z_l$. This contradicts the absence of the atom.

For any variable $V$ in the ring put $V_s=V\bmod l^s$. In this section entropy is in base $l$. The size of the image of $G$ modulo $l^s$ is at least $c_a l^s$ with a positive constant allowed to depend also on $l$. Indeed, for each prime $p\mid l$ choose a fixed power of $a$ congruent to one modulo $p$ (modulo four at two). For this power the valuation of its $k$th power minus one increases by exactly $\nu_p(k)$ from its initial value, by binomial expansion. Thus the order modulo $p^{s\nu_p(l)}$ is divisible by $p^{s\nu_p(l)-O(1)}$ for large $s$. Take the least common multiple. Absolute continuity implies

$$
 H(U_s)=s-o(s).
 \tag{3}
$$

In fact, on restricting the density to a fixed bounded range and normalizing, the largest atom is $O(l^{-s})$. Apply concavity of entropy and let the discarded probability go to zero.

### 2.2. A second input recovers the slope

Here is the main argument. It only needs full support of the digit law and (3). Draw the initial state $W=(U,A)$ from the stationary law, and independently draw $X$ with the prescribed independent itinerary. Put $Z=UX+A$. Use $W_s=(U_s,A_s)$ for a truncation of the **initial** state. A prime will indicate a new state. Let

$$
 H_s=H(W_s),\qquad f_r=H(A_r\mid U).
$$

Conditioning on the full variable $U$ is understood via the increasing sequence of its finite residues. For each fixed $r$, $H(A_r\mid U_s)\to f_r$ by bounded convergence applied to the conditional probabilities and martingale convergence.

Generate an auxiliary length-$s$ input word $w$ independently of $X,W$. Run the same initial state with this word. Its output word $v$ is determined by $W_s,w$, since one step uses at most one digit of precision. Write $j=j(w)$, $k=j(v)$. Equation (1) gives the state after $s$ auxiliary steps,

$$
 U'=a^{k-j}U,\qquad l^s A'=a^k A+C_v-U'C_w .
$$

In particular $U'_s$ is known from $W_s,w$. Substitution in the equation for the original output gives

$$
 Z=U(X+a^{-j}C_w)+l^s a^{-k}A'-a^{-k}C_v .
 \tag{4}
$$

Given $W_s,w,X$, the two observations $Z_{s+r},A'_r$ determine $W_{s+r}$ with ambiguity at most

$$
 \gcd(X+a^{-j}C_w,l^r).
$$

Indeed vary the unknown part of $U$ by $l^s t$ in (4). The kernel of multiplication by $X+a^{-j}C_w$ on $t\bmod l^r$ has precisely this size. Then $A_{s+r}$ is determined by $U_{s+r}$ and $Z_{s+r}$. The gcd uses any representative modulo $l^r$.

The expected logarithm of this ambiguity is bounded by a function $e(r)=o(r)$ **uniformly in** $s$. Each component of $X$ in $\mathbb Z_p$, $p\mid l$, has no atoms. Indeed its law is a mixture of its images by the injective maps $z\mapsto a^{-g_i}(lz-r_i)$. If atoms exist, those of largest mass form a nonempty finite set. At a largest atom every inverse must have the same mass. Thus each map permutes that finite set. The zero branch only has zero as a periodic point, and another branch moves zero. This is impossible. Consequently the maximum probability of a class modulo $p^t$ tends to zero by compactness. For each fixed $w$ sum these maxima through $t=r\nu_p(l)$, weighted by $\log_l p$, and add over $p\mid l$. This is the claimed bound since the auxiliary word is independent of $X$.

We obtain the entropy inequality

$$
 H(Z_{s+r}\mid Z_s,X)
 \ \ge\ H_{s+r}-H_s-H(A_r\mid U_s)-e(r).
 \tag{5}
$$

In detail, condition further on $W_s,w$, which together with $X$ already give $Z_s$. The entropy of $W_{s+r}$ given $W_s,w,X$ is $H_{s+r}-H_s$ by independence. It costs at most the conditional entropy of $Z_{s+r}$ plus that of $A'_r$ plus the log ambiguity in expectation. The second entropy is at most $H(A'_r\mid U'_s)=H(A_r\mid U_s)$ by stationarity. No independence between the two runs after revealing the observations is required.

Sum (5) for $s=0,r,\ldots,(M-1)r$. Let $M\to\infty$, and put $f_*=\liminf_{n\to\infty} f_n/n$. Since $H_n\ge H(U_n)+f_n$, we find

$$
 \liminf_{M\to\infty}\frac{H(Z_{Mr}\mid X)}{Mr}
 \ \ge\ 1+f_*-\frac{f_r+e(r)}r.
 \tag{6}
$$

Choose arbitrarily large $r$ with $f_r/r\to f_*$. The right side tends to one. We only need a subsequence of total lengths along which the normalized conditional entropy tends to one.

### 2.3. Equality in finite blocks

Let $I,J$ denote the input and output itineraries in the original run. By the cylinder bijection, $H(Z_n\mid X)=H(J_{[0,n)}\mid X)$. Fix any precision $d$ and block length $k$. Conditioning additionally on $U_d$ costs at most $d$. At each block boundary the current slope modulo $l^d$ is determined by that initial residue and the two preceding words, by (2). Hence the chain rule, discarding conditions and using stationarity, gives

$$
 H(Z_n\mid X)\le d+k+
 \left\lfloor n/k\right\rfloor
 H(J_{[0,k)}\mid I_{[0,k)},U_d).
 \tag{7}
$$

The stationarity here follows since the unused input digits are independent of the state and have the original law. Along the subsequence in (6) this forces the last entropy to equal $k$. For $d\ge k$ the output residue is thus uniform conditional on $X_k,U_d$. Subtracting $UX\bmod l^k$ proves that $A_k$ is uniform independently of $U_d$. Let $k,d$ vary. The offset is Haar and independent of the full slope.

The output digit is now uniform given $U$ and the input digit. Thus the slope marginal is stationary for a random rotation by $a$, $1$ or $a^{-1}$, with both nontrivial directions assigned positive probabilities. On each finite cyclic quotient its stationary probability is uniform. This completes the proof off the atom. The state $(1,0)$ is absorbing, so a stationary probability can send it no new mass from outside. Removing any mass already there proves Theorem 1. $\square$

There is an immediate pointwise conclusion when $1\notin G$. For every initial state the empirical state law tends almost surely to product Haar. Indeed, for a cylinder test $f$ subtract its conditional expectation at the next step to obtain bounded martingale differences. Telescoping shows that any limit integrates $f-Pf$ to zero for the kernel $P$. There are countably many cylinder indicators, the space is compact and $P$ is Feller. Theorem 1 gives uniqueness. For a pair of length-$k$ words use the same subtraction on disjoint blocks in each of the $k$ time classes. The conditional word probability is continuous in the state. Under product Haar the output word is uniform given the input word, so the limiting frequencies are the products. When $1\in G$, excluding long residence near the absorbing state requires an additional argument.

## 3. Uniform deviations for rational affine inputs

For this section let $l=2$, $a\ge3$ odd and $p_1=b\in(0,1)\setminus\{1/2\}$. Write $Q_t$ for the number of ones. The logarithmic height of a reduced rational $s/t$ is $\ln\max(1,|s|,|t|)$. For a pair of binary words $w,v$ of the same fixed length $k$, let $F_n(w,v)$ count their simultaneous occurrences starting at $0,\ldots,n-k$ divided by $n$. Write $P_b(w)=b^{j(w)}(1-b)^{k-j(w)}$.

**Theorem 2.** Fix $0<\kappa<1$, $k\ge1$ and $\epsilon>0$. Start at any rational $(u,h)\in\mathbb Z_2^\times\times\mathbb Z_2$ with both logarithmic heights at most $n^\kappa$. If $\sigma$ is the first alignment, then, for every $B>0$,

$$
 \Pr_b\left\{\sigma>n,\ 
  \max_{w,v}|F_n(w,v)-P_b(w)2^{-k}|>\epsilon\right\}
 \ll_{B,\epsilon,\kappa,a,b,k} n^{-B}.
 \tag{8}
$$

This holds uniformly on compact subsets of the stated bias range. For fixed rational parameters the almost sure alternative in Section 1 follows by summation. The exception can also be summed over polynomially many parameter pairs, with the power increased first. At $u=1,h=1$ the alternative of nonalignment has positive probability. At the first digit the two parities differ, and the biased level walk below has probability $|2b-1|$ of stepping on its drift side and never returning to level zero.

We give details of the arithmetic input first. It will control repeated long holds at exactly the identity slope. This is the part for which the ordinary bound on returns of a biased random walk alone is insufficient.

### 3.1. Two valuation bounds

For $|j|\le n$ and $u a^j\ne1$ we use

$$
 \nu_2(1-u a^j)\ll_a (1+\operatorname{ht}(u))\ln(2+n).
 \tag{9}
$$

This is the rational two-number specialization of Yu's theorem [13], for instance in [14, Theorem G], with numbers $u,a$ and exponents $1,j$. The degree and prime are fixed, the second logarithmic height is bounded, and the linear form is nonzero. For translations $u=1$, only the elementary estimate $\nu_2(1-a^j)\le c_a+\nu_2(j)$ for $j\ne0$ is needed.

For the next bound let $S$ consist of infinity and the primes dividing $2a$, with $|p|_p=p^{-1}$. For a nonzero integer $x$ put $c(x)=\sum_{v\in S}\ln |x|_v$. This is the logarithm of its absolute part outside the primes of $S$.

**Lemma 3.** For fixed $R$ and $\eta>0$, let $x_1,\ldots,x_r$ be nonzero integers, $r\le R$, with no nonempty zero subsum. For $y=\sum x_i$ and $M=\ln\max(2,\max_i|x_i|)$,

$$
 (\nu_2(y)-\min_i\nu_2(x_i))\ln2
 \le \sum_i c(x_i)+\eta M+O_{R,S,\eta}(1).
 \tag{10}
$$

**Proof.** We include the rank argument because a factor depending on $R$ multiplying the main cost would be inconvenient. Take the coordinate forms and their sum. On a rational subspace of dimension $s$ containing the vector, choose independent coordinate restrictions as parameters. At each place use any basis of $s$ restrictions from the indicated forms. On some such subspace through our vector, all products of absolute evaluations over these systems of bases are at least $C\exp(-\eta M)$, with $C>0$ uniform in the vector.

Indeed start with the full space. In dimension at least two, for each fixed choice of bases a violation outside a bounded set places the parameter vector in finitely many proper rational subspaces by the Subspace Theorem [15, Theorem E]. To see the normalization, the integral parameters have maximum norm at most $\exp M$ and the product of their local maximum norms over $S$ is at least their projective height. Divide the unnormalized product by that product of norms to power $s$, using a smaller exponent than $\eta$ if needed. Recurse on the finitely many subspaces. In dimension one use the product formula on an integer times fixed coefficients. There are finitely many systems at each stage and bounded exceptions can be included by reducing $C$. All forms under consideration are nonzero at the vector.

At the place 2 choose a maximum-weight coordinate basis $J$ with weights $\ln|x_i|_2$. Also choose a minimum-weight basis from the coordinates and the sum, with the corresponding weights. Use the minimum at 2 and $J$ at every other place. The lower bound on products shows that the difference of the two basis weights at 2 is at most $\sum_{i\in J} c(x_i)+\eta M+O(1)$.

For a threshold $t$ between $\ln|y|_2$ and the largest coordinate weight let $H$ be the coordinate forms above $t$ and $L$ the available forms at or below $t$, including the sum. The difference of the numbers of chosen forms above $t$ in the two bases is $\operatorname{rank}H+\operatorname{rank}L-s$ by greedy basis extension. Their spans intersect in the sum of the high coordinates, which does not vanish at our vector. Hence the difference is at least one. It is nonnegative at all other thresholds by maximal and minimal counts. Integrate over $t$ and use $c(x_i)\ge0$. This proves (10). $\square$

### 3.2. Occupation near the identity

We write $U=u a^j$ where $j$ is output count minus input count. At times with odd offset, the two parities differ and the next change of $j$ is $+1$ with probability $1-b$ and $-1$ with probability $b$. These are independent trials on the clock of changes. Indeed parity disagreement is known before drawing the input bit. One can use separate independent streams at odd and even offsets. Extend the walk by unused trials after absorption. When the offset is even, the level holds and

$$
 A'=(a^i A+i(1-U))/2 .
 \tag{11}
$$

For $U\ne1$ put $d(j)=\nu_2(1-U)$. At a finite, positive offset valuation below $d(j)$ this valuation drops by one. At or above $d(j)$, including infinite valuation, at least one input bit takes it to $d(j)-1$. Thus the number of real steps at this level through the next change is stochastically at most

$$
 d(j)+\operatorname{Geom}(\min(b,1-b)),
 \tag{12}
$$

with the geometric variable supported on the positive integers. This is a conditional bound at every entrance. For $U=1$ and $A\ne0$ there are exactly $\nu_2(A)$ equal steps before the mismatch, by (11).

We say that an event is negligible here if its probability is $O_B(n^{-B})$ for every fixed $B$. We show that for each $\beta>0$ there exists a fixed $d_0$ such that, outside a negligible event, a trajectory with $\sigma>n$ spends at most $\beta n$ of its first $n$ steps at slopes $U\equiv1\bmod 2^{d_0}$.

First consider $U\ne1$. For any prescribed error power $B$ every visited walk level has at most $C_B\ln n$ visits up to the first $n$ changes except with probability $O_B(n^{-B})$. On the embedded walk the probability of another visit after leaving a level is $2\min(b,1-b)<1$ by the biased walk hitting formula. Sum over $2n+1$ possible levels. By the order bound for $a$ at 2, levels with $d(j)\ge l$ belong to at most one class of modulus $\operatorname{ord}_{2^l}(a)\gg_a 2^l$. The statement includes any exact identity level if it is temporarily assigned infinite valuation.

Let $J=\lceil4\log_2\ln n\rceil$. For $d_0\le l\le J$ the number of visits through $n$ trials to the relevant residue class is at most

$$
 C_a n 2^{-l}+n^{2/3}
 \tag{13}
$$

outside a negligible event. For completeness, center its indicator on the finite cyclic group of order $M=\operatorname{ord}_{2^l}(a)$. For the walk transition $P$ there, solve $(1-P)f$ equal to that centered indicator. Each nonconstant character has eigenvalue at distance at least $1-\cos(2\pi/M)\gg M^{-2}$ from one, giving $\|f\|_\infty\ll M^3$ by Fourier expansion. The centered sum is an endpoint difference and a martingale sum with increments at most $2\|f\|_\infty$. Azuma's inequality suffices since $M=O((\ln n)^4)$. The singleton quotient is trivial. Above $J$ and through $l_0=\lceil\log_2 n\rceil+C_a'$ use at most $O_a(n2^{-l}+1)$ distinct levels and the local-time bound. Choose $C_a'$ large so that above $l_0$ at most one level is possible. If nonidentity, its total valuation contribution is $O_{a,B}((1+n^\kappa)\ln^2 n)$ by (9).

It follows, by summing the tail counts and charging the initial $d_0$ per selected visit, that the sum of the nonidentity valuations at least $d_0$ is at most

$$
 C_a(d_0+1)2^{-d_0}n+o_B(n).
 \tag{14}
$$

In this calculation the range above $J$ through $l_0$ costs $O_{a,B}((n2^{-J}+\ln n)\ln n)$. For the geometric excess in (12), if at most $s$ visits are selected, their total excess is at most $C_b s+n^{2/3}$ outside a negligible event. This follows by iterating the conditional moment generating function at a small positive argument, including a possible unfinished last hold. Selection at an entrance is predictable. For example, iterate the exponential-moment inequality for the excess less a sufficiently large constant per selected visit, with a factor of one on the other visits. One can stop selecting after a deterministic upper bound on $s$. The same argument bounds every individual excess by $O_B(\ln n)$ at cost $O_B(n^{-B})$. Thus $d_0$ can be chosen independently of the error power.

### 3.3. Repeated visits to exactly unit slope

This is only needed when $u=a^{-j_*}$ for an integer $j_*$. Then $|j_*|\ll_a n^\kappa$. At every other level $d(j)\ll_a 1+\ln n$ through our horizon by the elementary valuation bound. Outside probability $O_B(n^{-B})$, all the visits to $j_*$ occur in the first $O_{a,b,B}(n^\kappa+\ln n)$ walk trials, by Hoeffding and the nonzero drift. There are at most $C_B\ln n$ such visits. The total time outside $j_*$ up to the end of its last visit is therefore

$$
 V=O_{a,b,B}((n^\kappa+\ln n)\ln n)
 \tag{15}
$$

on the same high-probability set. For a path cut off in its last hold the estimates use that partial visit.

Take groups of $R$ successive visits to $j_*$, allowing fewer in the last group. Here $R$ will be fixed after $B$. Start just before the first equal stretch of a group and end after the last such stretch, before the next mismatch. A stretch may have length zero. Call the group duration $t$ and the intervening excursion lengths $l_i$, with $v=\sum l_i$. Each excursion starts with a mismatch and returns to equal counts relative to its entrance. Write $A_0,A_1$ for the offsets at the two ends of the group. They are nonzero on the event considered. With a fixed odd common denominator $D$ clearing $u,h$, all offsets at unit slope satisfy $DA_i\in\mathbb Z$, by (1), (2) and integrality at two. At an entrance at time $s$,

$$
 \ln(2+|DA_0|)\le C_a(1+n^\kappa+s).
 \tag{16}
$$

Indeed the offset there is $(a^k h+C_v-C_w)/2^s$ with $k$ the output count, and the two numerators are $O_a((2a)^s)$.

At relative start dates $t_i$ of the excursions use $E_i$ for output minus input word offset on that excursion. It is odd by the different first bits, and $|E_i|\le(2a)^{l_i}$ by (1). With $j_i$ the common count after the excursion within the group and $j$ the common total, concatenation gives

$$
 2^t DA_1=a^j DA_0+\sum_i 2^{t_i}a^{j_i}D E_i.
 \tag{17}
$$

The equal stretches contribute no additive term. The excursion terms have distinct 2-valuations below $t$. No nonempty subsum vanishes. This is immediate among excursion terms. A vanishing subsum containing the first term would leave an empty complement or one of valuation below $t$, both impossible.

Apply Lemma 3. The minimum valuation costs at most $\nu_2(DA_0)$, which together with $c(DA_0)$ costs at most $\ln |DA_0|$ in log units. Each excursion contributes at most $\ln D+l_i\ln(2a)$. The maximum log size is at most $C_a(1+n^\kappa+s+t)$ by (16). Taking $\eta$ small in terms of $a$ alone and absorbing its $t$ term yields

$$
 t\le C'_a(s+v)+O_{a,R}(1+n^\kappa).
 \tag{18}
$$

In particular the coefficient of $s$ is independent of $R$. Gaps between groups and all the $v$ terms are covered by (15). Iterating (18) bounds elapsed time through the last exact visit by

$$
 C_1^{\,1+C_B(\ln n)/R}\ O_{a,b,B,R}(1+n^\kappa+V)
$$

for $C_1>1$ depending only on $a$. Choose $R$ large enough that $C_B\ln C_1/R<(1-\kappa)/2$. This gives $o(n)$ and proves the occupation assertion together with (14). The subspace dimension is fixed in each application. No explicit onset is claimed.

### 3.4. From occupation to word frequencies

For completeness, we pass to a uniform probability estimate without assuming a rate of convergence to stationarity. Work on the compact space of all unit slopes and all offsets. The cosets used in Theorem 1 are finitely many clopen sets by the order calculation. For a stationary law the contribution of any of their Haar products to a given word probability is the same, namely $P_b(w)2^{-k}$. Only the atom can contribute an error.

Choose $\beta<\epsilon/4$ and $d_0$ by the occupation assertion. The empirical state measure with mass at most $\beta$ on $U\equiv1\bmod 2^{d_0}$ has the desired averages of the conditional word probabilities to within $\epsilon/2$ provided it passes finitely many tests $|\int(f-Pf)|<\xi$ for a fixed $\xi>0$ and cylinder indicators $f$. Otherwise, by passing to a subsequence with the first $j$ tests accurate to $1/j$ in an enumeration, we would get a stationary law with at most $\beta$ on the clopen set and an error at least $\epsilon/2$. The same compactness proof works with $b$ varying in a compact subinterval of either bias range, since transitions and conditional word probabilities vary continuously. All earlier tail estimates are uniform there.

Each fixed test fails with exponentially small probability by telescoping and bounded martingale differences. For actual word frequencies subtract the conditional word probabilities on the $k$ disjoint-block progressions as at the end of Section 2. An error larger than $\epsilon/3$ here has exponentially small probability and the boundary costs $O(k/n)$. This proves (8). $\square$

One useful instance takes $a=3$. For any fixed $\epsilon>0$,

$$
 \Pr_b\{\sigma>n,\ Q_n(ux+h)\ge (1/2+\epsilon)n\}=O_B(n^{-B}).
 \tag{19}
$$

The variables $x,ux+h$ in (19) are 2-adic. The event is a union of length-$n$ cylinders. It applies to ordinary integers only when the sampling of these cylinders has been justified.

## 4. Neighborhoods of long survivors

We return to $a=3$. Put

$$
 p=\log_3 2,\quad \gamma=1/p,\quad S_i=Q_i-pi,\quad
 r=(1-p)/p,\quad \rho=2^{H_2(p)-1}.
$$

Here $H_2$ denotes binary entropy in bits. Call a finite word **positive** if $S_i>0$ at every nonempty prefix. Use $\mathbb P_f$ for fair itineraries, $\mathbb P_p$ for independent bits of parameter $p$, and $s_n$ for the fair probability of positivity to $n$. For two inputs $x,x+h$, $h\in\mathbb Z$, write $\sigma_h$ for their first equal-time meeting with the same count. A positive meeting requires positivity on both words through that date.

The normalized offset $c_w=C_w/3^{j(w)}$ satisfies

$$
 c_w=\sum_{i=0}^{t-1}\frac{w_i2^i}{3^{Q_{i+1}}},\qquad
 0\le c_w\le t/3 \quad\text{on positive words of length }t .
 \tag{20}
$$

In particular at a positive meeting $h=c_w-c_v$, so $|h|\le t/3$. A positive meeting, once achieved, preserves equality of heights, as well as equality of sites.

### 4.1. The limiting set

Use the positive walk $\mathbb P_p^\uparrow$ started at zero. Its restriction to $t$ letters has density $\mathbf1_{\rm positive} R_-(S_t)$ relative to $\mathbb P_p$. Here $R_-$ is the renewal function for strict descending heights with $R_-(0)=1$ and the open endpoint convention of [8, Lemma 3 and the following conditioning formula]. Concretely, at $x>0$ sum the masses in $[0,x)$ of the successive strict descending ladder heights measured positively, including the mass at zero. The harmonic identity for this conditioning also follows by taking the limit of the finite-prefix probabilities in (22) below.

The infinite positive word determines a 2-adic $x$. Define a random set of integers

$$
 \mathcal C=\{h:\sigma_h<\infty,\ x+h\text{ is positive through }\sigma_h\}.
 \tag{21}
$$

It includes zero. This is a set of shifts, with the origin the sampled trajectory. We count a shift once, even if there are many later meetings. For a positive word through $t$ define $\mathcal C_t$ by requiring a positive meeting through $t$. It only uses the residue $x\bmod 2^t$.

**Theorem 4.** The largest positive first alignment date in (21), taken as zero for a singleton, has tail $O_B((1+t)^{-B})$ for every $B$. So do the radius and size of $\mathcal C$. For $X$ an integer sample $x$ uniformly on $[X,2X)$. Let $n\to\infty$ with $n\le(1+\delta)\log_2 X$ for a sufficiently small fixed $\delta>0$. For any fixed $D_0>0$ put

$$
 \mathcal N_n(x)=\{h\in\mathbb Z: |h|\le n^{D_0},\ D(x+h)>n\}.
$$

Conditional on $D(x)>n$, the law of $\mathcal N_n$ tends to that of $\mathcal C$ in total variation with error $O_{D_0}(n^{-1/2})$. The error holds also for expectations of functions bounded by a fixed polynomial in the radius plus one, with a constant depending on the bound. For every $0<\epsilon<1$, except with conditional probability $O_{B,D_0,\epsilon}(n^{-B})$, every member of $\mathcal N_n$ has aligned with the central trajectory by $\lfloor n^\epsilon\rfloor$.

**Proof.** We record explicitly what is needed from the walk comparison. For $t\le n/2$ and any specific initial word $w$ of length $t$ ending at height $x_0$,

$$
 \begin{aligned}
 &\frac{\mathbb P_f(w,\text{positive through }n)}{s_n}\\
 &\quad=\mathbb P_p(w)\mathbf1_{\{w\ {\rm positive}\}}
 \left[R_-(x_0)+O\big((1+t)^8 n^{-1/2}\big)\right].
 \end{aligned}
 \tag{22}
$$

The bracket before approximation is also $O(1+t)$. To see this, on a positive prefix the exact ratio after removing $\mathbb P_p(w)$ is

$$
 \frac{\sum_{y>0} r^y K_{n-t}(x_0,y)}
 {\sum_{y>0} r^y K_n(0,y)},
 \qquad y\in\mathbb Z-pn .
$$

Here $K_s(u,v)$ is the transition mass for the $p$ walk from $u$ to $v$ killed on nonpositive heights after time zero. The common factor $\rho^n$ cancels. By [8, (5),(6)] the kernel is $O((1+u)(1+v)(1+s)^{-3/2})$, and on its lattice

$$
 s^{3/2}K_s(u,v)=(2\pi p(1-p))^{-1/2} R_-(u)R_+(v)
                 +O((1+u+v)^7s^{-1/2}).
$$

Here $R_+$ uses ascending heights and both renewal functions are comparable to one plus their argument. The two sums have the same terminal lattice, including its position near a jump. The leading sum of $r^y R_+(y)$ is uniformly bounded above and below. This gives (22), as well as $s_n\asymp \rho^n(1+n)^{-3/2}$.

Under $\mathbb P_p$ the probability of any nonzero shift first aligning positively at time $t$ is $O_B((1+t)^{-B})$. Indeed only $O(t)$ shifts qualify by (20). For each apply (19) at $t-1$, with any $0<\epsilon<p-1/2$, since the other word was positive then and had not aligned. This applies uniformly because the shifts have logarithmic height $O(\ln(2+t))$. The bound survives multiplication by $O(1+t)$ under $\mathbb P_p^\uparrow$. Sum over dates to get the first assertion of the theorem.

For the comparison, evaluate a test function of $\mathcal C_L$ for $L\le n/2$ by telescoping its increments from $\mathcal C_0=\{0\}$. Each nonzero increment at $t$ is supported on the preceding first-alignment event. Its absolute size is at most polynomial in $1+t$. Equation (22) therefore bounds the total difference of expectations under the fair positive law through $n$ and $\mathbb P_p^\uparrow$ by $O(n^{-1/2})$, uniformly in $L$. If $L=\lfloor n^\eta\rfloor$ for fixed $0<\eta<1$, the cost of replacing the limiting $\mathcal C_L$ by $\mathcal C$ is smaller than every inverse power.

Take $\eta<\min(\epsilon,D_0,1)$. For the integer comparison, positivity and $D>n$ agree at every start under consideration for large $X$. Indeed up to a first negative height the normalized offset is at most $n/3$ by the same computation as (20), even at that first failure. The gap of a nonunit gain from one, relative to the larger value, is at least $2^{-o(n)}$ uniformly by [8, paragraph following (30)]. Hence the first negative height gives actual descent at starts $\ge X/2$. Positive heights give strict increase relative to the start.

Use [8, (37)] with no trit restriction, a fixed switching band strictly inside the middle half of the word, and the positive barrier. This leaves the entire first $L$ letters visible. Choose $\delta$ small enough for that band, so $X\ge2^{(1-\epsilon_0)n}$ in the notation of (37). For $X>2^n$ one may alternatively remove complete periods and treat the remainder with comparison scale $2^n$. The summed absolute discrepancy on the positive event, normalized by $X$, is $O_B(s_n n^{-B})$. Thus after conditioning we have the fair positive comparison for the full $L$-prefix with arbitrarily high inverse-power precision.

If a neighbor survives but has not aligned through $L$, its count at $L$ exceeds $pL$. By (19) and the $O(1+L)$ bound in (22) this is negligible even after summing over $|h|\le n^{D_0}$, since $\ln(2+n^{D_0})=o(L^{1/2})$. The event tested uses only the visible prefix. Conversely every member of $\mathcal C_L$ is in the radius by (20) and survives to $n$ since the common height stays positive. This proves the comparison, including polynomially bounded functions by increasing the error powers first. $\square$

### 4.2. Consequences for the two clocks

If two different starts align then the more expensive one has a cheaper visitor at the common date. Thus for any fixed $D_0,B>0$ in the range of Theorem 4,

$$
 \begin{aligned}
 \#\{X\le x<2X:\ & H_\square(x)>n,\ \exists h,\ 0<|h|\le n^{D_0},\\
                  & H_\square(x+h)>n\}
 \ll Xs_n n^{-B}.
 \end{aligned}
 \tag{23}
$$

In fact $H_\square>n$ implies $D>n$ since a smaller current site itself furnishes a visitor. Apply Theorem 4 and the estimate of $D$ in [8]. The same statement holds if either or both square clocks are replaced by the first marked meeting date with unrestricted incoming time. The one-start probabilities for these events are comparable to $s_n$ by [8, Theorem A]. The asymmetry is essential. A smaller neighboring descent survivor rules out the central square-clock event on alignment. A larger neighbor alone does not do so.

### 4.3. A fourth moment with a positivity restriction

Group all positive words of length $n$ by the pair

$$
 (j,z)=\big(j(w),\ 2^{-n}C_w\bmod 3^{j(w)}\big).
$$

Let $M_n(j,z)$ be the number of words in the group. For every fixed real $s$, summing only over nonempty groups,

$$
 \frac{\sum_{j,z} M_n(j,z)^s}{2^n s_n}
 =\mathbb E_p^\uparrow|\mathcal C|^{s-1}+O_s(n^{-1/2}).
 \tag{24}
$$

In particular the normalized fourth moment has finite limit $\mathbb E_p^\uparrow|\mathcal C|^3$. At $s=0$ this counts occupied groups per positive word.

Indeed, for any representative word $w$, another word $v$ belongs to its group exactly when it is the word of the shift $h=(C_w-C_v)/3^j$ at the same endpoint. This follows by (1) and the source residue formula, and the shifts are distinct since a residue has a unique word. All earlier alignments persist. Thus the size as seen from a uniform positive word is exactly $|\mathcal C_n|$. The telescoping argument through $n/2$ applies. For dates $n/2<t\le n$, use $\mathbb P_f(E,\text{positive})/s_n\ll n^{3/2}\mathbb P_p(E)$ for an arbitrary event on the whole word, by the same likelihood ratio. This still pays for every polynomial factor on the first-alignment events. This proves (24).

The fourth power here counts four words in a common ternary cell at common grade. The additive equation $C_1+C_2=C_3+C_4$ and the fourth power of a Fourier transform present a different problem. Equation (24) supplies no bound for that unrestricted additive energy.

## 5. The first possible nonzero spacing occurs

The first two bits of every positive word of length at least two are $11$. Thus an integer spacing between survivors must be a multiple of four. The following pair realizes spacing four with a positive alignment. The words run from left to right in time.

| Start modulo $2^{53}$ | Parity word | $C_w$ |
|---|---|---|
| $7666759497556735$ | 11111111010101011010111010111011001101010110110011100 | $40906346988140425$ |
| $7666759497556731$ | 11011011101011010111001111001110101010111101101001101 | $107615073786806701$ |

Both counts are 34. Both paths have $3^{Q_i}>2^i$ at all 53 positive dates in the table, and the second offset minus the first is $4\cdot3^{34}$. The two representatives end at $14195305063457795$. Adding $2^{53}t$ to both starts adds $3^{34}t$ to each endpoint for every nonnegative integer $t$.

![The two positive height paths at spacing four. The smaller path comes closest to zero at step 38.](supplement/heights.png)

**Figure 1.** The heights $Q_i-pi$ of the two representatives. The smaller start is closest to the boundary at positive date 38, where $3^{24}=282429536481>274877906944=2^{38}$. Equality of counts alone would not prove a meeting. The difference of offsets supplies the other condition.

These facts can be checked by iterating (1), or with the independent checks described in Section 8. The first cylinder has positive probability under $\mathbb P_p^\uparrow$ by (22) and $R_->0$. Its shift $-4$ therefore belongs to $\mathcal C$ with positive probability. In particular

$$
 \frac{\#\{X\le x<2X:D(x)>n,\ D(x-4)>n\}}{Xs_n}
   =\mathbb P_p^\uparrow(-4\in\mathcal C)+O(n^{-1/2})
 \tag{25}
$$

in the range of Theorem 4, and the fourth-moment constant in (24) is strictly larger than one.

## 6. A paired survival law at four thirds

We give a separate longer-clock result. It keeps a prescribed intermediate grade. There is no division here by an unconditioned error on the scale of all survivors.

Let $1<\lambda<\gamma=\log_2 3$ and choose a fixed $\theta$ with

$$
 (2p-1)\lambda<\theta<2-\lambda .
 \tag{26}
$$

Take $x$ uniformly in $[2^m,2^{m+1})$, $N=\lambda m+O(1)$ integral, $d=\lfloor\theta m\rfloor$, $t=N-d$. Choose an integer $j$ with

$$
 z_m=\frac{2(j+t/2-pN)}{\sqrt t},\qquad |z_m|\le C\sqrt{\ln m}
 \tag{27}
$$

for any fixed $C$. Then $b_m=j/d$ tends to $b_*=\tfrac12+(p-\tfrac12)\lambda/\theta\in(p,1)$. The strict inequalities in (26) are exactly what permit this limiting bias below one while retaining the strict continuation margin used below. Put

$$
 \begin{aligned}
 M_{m,j}&=2^{m-d}\binom dj,\\
 L_t(H)&=\mathbb P_f\{H+Q_i-pi>0,\ 1\le i\le t\}.
 \end{aligned}
$$

Let $B_d(j;h)$ be the fraction of length-$d$ words of count $j$ for which the central word is positive and its shift $h$ has aligned positively by $d$. The word of the shift is computed by adding $h$ to the binary starting residue, modulo $2^d$. Take $B_d(j;0)$ for positivity alone. Define

$$
 c_h(b)=\mathbb P_b\{S_i(x)>0\ \text{for all }i\ge1,\
                   x+h\text{ aligns positively at a finite date}\}.
$$

**Theorem 5.** For each fixed integer $h$ and every $A>0$, uniformly in (27),

$$
 \begin{aligned}
 &\#\{2^m\le x<2^{m+1}:Q_d(x)=j,\ D(x)>N,\ D(x+h)>N\}\\
 &\qquad=M_{m,j}\left[B_d(j;h)L_t(j-pd)+O_A(m^{-A})\right].
 \end{aligned}
 \tag{28}
$$

Here $B_d(j;h)\to c_h(b_*)$ and $L_t(j-pd)\sim\Phi(z_m)$ uniformly, with $\Phi$ the standard normal distribution function. Both $c_0(b_*)$ and $c_{-4}(b_*)$ are positive. For these shifts the formula is relative, even with the finite main term in (28) and any prescribed inverse power as relative error. The same formula with the same finite error holds for the joint survival of a prescribed polynomial number of shifts of polynomial size if the central path is included and $B_d$ requires positive alignment of all of them. No relative assertion for a vanishing coefficient is intended.

For example take $N=4\lceil m/3\rceil$, $\theta=33/50$ and $j$ nearest to $pN-t/2$. Then $z_m\to0$ and the number of surviving pairs at spacing four in this class is

$$
 \left(\tfrac12 c_{-4}(b_*)+o(1)\right)M_{m,j}
       = (2^m)^{\,1-\theta(1-H_2(b_*))+o(1)} .
 \tag{29}
$$

The exponent is approximately $0.85972939$. The class can be varied throughout (26). This exponent describes one explicit subfamily. The predicted unrestricted single-survivor exponent at that date is $1-\tfrac43(1-H_2(p))$, approximately $0.93327404$.

**Proof.** Each length-$d$ word occurs exactly $2^{m-d}$ times. At its endpoint the possible values form an arithmetic progression with step $3^j$ by (1). Section 7 proves the following fair comparison. In a progression with step $3^j$, length $2^{m-d}$ and $j=O(t)$, the fair law of the count at any fixed number of dates through $t$ and the bits on a window of length $O(\ln t)$ has summed absolute error smaller than every fixed inverse power if $t\le(2-\eta)(m-d)$ for fixed $\eta>0$. This strict inequality holds by (26).

It suffices to check the last $l=\lceil C_A\ln m\rceil$ dates and the height at the beginning of that window. If the terminal height is positive but a nonpositive height occurred at a preceding date $i\le t-l$, the last $t-i$ bits have count greater than $p(t-i)$. Under fair sampling the sum of those probabilities is $O(\exp(-c l))$ by Hoeffding. Under actual sampling use the two-date comparison separately at each $i$ with a higher error power. The remaining check on the final window uses the comparison once more. The sign comparison with actual descent is as in Section 4, valid for every $N=O(m)$ here. Thus, on **each** positive prefix of count $j$, the fraction surviving to $N$ is $L_t(j-pd)+O_A(m^{-A})$. On a nonpositive prefix it is zero.

At the first $d$ steps use the exact uniform distribution on words of grade $j$. This is the $b_m$ law conditioned on that grade, at cost $O(\sqrt d)$ by Stirling. If both starts survive through $d$ without alignment then the shifted word has count $>pd$. Equation (19) at bias $b_m$ makes the fraction negligible, also over the stated lists of shifts. On positive alignment both heights agree subsequently. This proves (28).

For the leading coefficient, restrict first to decisions through a fixed date $l$. Under the exact grade the distribution of these bits converges to independent bits of bias $b_*$ by the ratios of falling factorials. Uniformly in the allowed biases, failure of central positivity after $l$ and through $d$ has probability $O(e^{-c l})$ if one only asks for a nonpositive height at such a date. Indeed the conditioning cost for every event through $\lfloor d/2\rfloor$ is bounded by a constant, by the binomial maximum atom bound on the remaining letters divided by the central atom. The later half permits the entire $O(\sqrt d)$ cost. Apply Hoeffding before conditioning. A first positive alignment later than $l$ requires the other word to be positive at $l$ without earlier alignment, costing $O_B(l^{-B})$ by (19) and the same bounded conditioning cost. These estimates hold also without the grade restriction. Let $l$ tend to infinity. This proves convergence to $c_h(b_*)$. The cylinder of Section 5 has positive probability at $b_*$. From its positive ending height there is positive probability of staying positive forever, since the drift is positive. For example, prescribe a sufficiently long initial string of ones and sum the Hoeffding bounds for a later crossing. This proves both positivity assertions.

Finally the fair endpoint test is $\operatorname{Bin}(t,1/2)>pN-j$. In (27) its probability is $(1+o(1))\Phi(z_m)$, bounded below by an inverse power of $m$. To verify uniformity, use Stirling on standardized distances at most $C'\sqrt{\ln m}$ with $C'$ sufficiently larger than $C$. The local Gaussian relative error tends uniformly to zero there by the Taylor expansion of binary entropy. Outside, Hoeffding gives an arbitrarily high power saving by increasing $C'$. Within one lattice mesh the Gaussian varies by a relative $O_{C'}(\sqrt{\ln m/m})$, which also controls rounding the first tail atom by the Gaussian tail bound. Checking positivity in the final $l$ positions above can lose only outcomes with endpoint count in the next $O(l)$ places above the threshold, in addition to the already bounded earlier failures. These places have probability $O_C(l\sqrt{\ln m/m})$ times the endpoint tail by the same local estimate. Take $C_A$ sufficiently large. This proves the relative statements. $\square$

## 7. Fair counts on a progression

We prove the continuation result used in (28). Pair switching in source coordinates appears in [8] and [16], following the use of interchanges in [17]. Mahler [18, Theorem 1] compares an entire block of nearly $\frac12\log_2 3$ times the binary length immediately after that length for consecutive inputs. We go to every fixed ratio below two for the smaller record of counts and logarithmic windows, including a growing power of three as the progression step. The family in [19] also has prescribed initial letters, with emphasis on joint eventual minima and visits to fixed sites. Our application is a finite first-descent test. Here the arithmetic gain comes from sampling two alternating lists of pieces. The trit interval allotted to a piece can use part of the preceding piece's count. A second argument prevents a nonzero frequency from having a large transform on every piece.

**Theorem 6.** Take starts $a_0+3^R v$ with $v$ uniform in an interval of $M$ consecutive integers, all starts positive. Assume $0\le R\le Cn$ and $n\le(2-\delta)\log_2 M$ for fixed $C,\delta>0$. At a fixed bounded number of arbitrary dates through $n$ record the partial counts. Also record the exact letters in a bounded number of intervals of total length $O(\ln n)$. For each $A>0$ the sum of absolute differences between the probabilities of these records and their fair probabilities is $O_A(n^{-A})$, uniformly in the dates and translation. Constants may depend on the fixed bounds.

We need only the following form of [8, (30)]. In a fixed number of ordered intervals let

$$
 \begin{gathered}
 0\le u_1\le b_1\le u_2\le b_2\le\cdots\le u_j\le b_j=O(n),\\
 n\gg d_1\ge\cdots\ge d_j\ge0,\qquad 0<|g|\le2^{d_1}.
 \end{gathered}
$$

For nonzero integers $K_i$ divisible by $3^{b_i}$, congruent to $g\bmod 2^{d_i}$ and of absolute value at most $3^{u_i}2^{d_i}$, one has

$$
 \gamma\sum_i(b_i-u_i)\le\log_2|g|+o(n).
 \tag{30}
$$

The exponents can all be integral. Its fixed-rank hypothesis will be used separately for each required error power.

### 7.1. The source transform

A fair word of length $n$ and count $q$ codes the position

$$
 v\equiv-3^{-R}(a_0+3^{-q}C_w)\pmod {2^n}.
$$

Use $e(x)=\exp(2\pi i x)$ and representatives $[\,\cdot\,]_m$ modulo $m$. Split at the observed dates and window ends and into a sufficiently fine fixed number of shorter pieces. Specify the count in each piece. At frequency $f$ for $v/2^n$ the term of a free piece beginning at $s$ and ending at cumulative count $J$ is

$$
 B(x)=\sum_{w\text{ of the fixed length and count}}2^{-|w|}e(C_w x),
 \qquad x=\frac{[-3^{-R-J}f]_{2^{n-s}}}{2^{n-s}} .
 \tag{31}
$$

This follows from (1), since all counts after this piece cancel. All these transforms retain their probability weights. Specified letters contribute their own weights and phases. In particular no division by the mass of a count class occurs.

Choose $\alpha<1/2$ strictly above $\max(0,1-\log_2 M/n)$ with a fixed margin depending only on $\delta$. We handle $0<|f|\le2^{\alpha n}$. Only central count lists, each free count within $n^{2/3}$ of half the piece length, will be needed. The number of lists and window strings is polynomial in $n$.

### 7.2. One small factor

For any fixed split as above, at every frequency in the band and every central list some free factor (31) is $O_B(n^{-B})$ for any prescribed $B$. We give the details because a purely qualitative equidistribution of any one fixed window would not suffice.

Remove $w_0=\nu_2(f)$ and put $g=f/2^{w_0}$. At each departure $i$ with $d_i=n-w_0-i\ge2$ write

$$
 b_i=R+1+Q_i,\qquad r_i=[3^{-b_i}g]_{2^{d_i}}^{\mathrm{cen}},\qquad K_i=3^{b_i}r_i ,
$$

using centered representatives. These integers $r_i$ are odd, nonzero and have no half ties. Call a vertex small when $|r_i|\le2^{d_i}/5$, and good otherwise. The label $K_i$ is constant across an edge of small vertices. Indeed $r_i$ and $3^{Q_{i+1}-Q_i}r_{i+1}$ agree modulo $2^{d_i-1}$, and the two size bounds add to at most that modulus, strictly since five does not divide a power of two.

Inside a free piece greedily test the next two letters at a good vertex if both are available there, skipping the second vertex after each test. Otherwise advance one step. Exchanging $01,10$ at a mixed test changes the phase by $\pm r_i/2^{d_i}$, preserves the count and leaves all test choices unchanged. Condition on the tested positions, which tests are mixed, and all letters except the orientations of mixed tests. The orientations are independent fair choices by the resulting bijections. Consequently the modulus in (31) is bounded by the expectation of the count indicator times $Y=\cos(\pi/5)^{\#\text{mixed tests}}$. We have

$$
 \mathbb E\big[Y^2\exp(0.15\,\#\text{tests})\big]\le1
$$

before imposing the count, by successive conditioning, since $\exp(0.15)(1+\cos^2(\pi/5))/2<1$. The number tested is at least half the number of good vertices minus one. Hence the contribution on more than $C_1\ln n$ good vertices is arbitrarily small in inverse powers for $C_1$ large, by Cauchy. The event in this estimate need not be invariant under an exchange. We have already bounded the modulus by a nonnegative expectation.

We claim that, outside probability $O_B(n^{-B})$ in each free piece, if there are at most $C_1\ln n$ good vertices then the number of maximal small runs of length at least $n^{3/5}$ is bounded in terms of $B,C_1$ only. Vertices past the precision cutoff are ignored. All counts at the entrance to the piece are fixed. Use unconditioned fair bits in that piece. Except with the permitted error every interval of at least $U=C_B\ln n$ letters in it has odd proportion in $[0.4,0.56]$ by Hoeffding and a union bound.

Take such a long run starting at $i$ with length $l$ and label $K$. Suppose another small run begins at $k=i+l+a$ after a good vertex, with $1\le a\le n^{1/5}$, length $l'\ge100(a+U+2)$, and label $K'$. It need not be the very next run. Put $b=b_{i+l-1}$. Then $K-K'$ is divisible by $2^{d_k}3^b$. At the last vertex of the later run we obtain

$$
 \frac{|K'|}{2^{d_k}3^b}
 \le \frac{2^{\gamma(a+1+0.56(l'-1))-(l'-1)}}5<\frac1{10},
 \qquad
 \nu_3(K')-b\ge0.4(l'-1).
 \tag{32}
$$

If $K=K'$ then this same integer, divided by $3^{b_{i+l}}$, would represent the intervening good vertex $i+l$ with magnitude below its smallness threshold, which is impossible. Since $|K|\le 2^{a+1}2^{d_k}3^b/5$, the nonzero integer $(K-K')/(2^{d_k}3^b)$ has modulus at most $2^{a+1}$. Its 3-valuation is at most $a+1$. It follows from (32) that

$$
 0\le\nu_3(K)-b\le a+1,\qquad
 1/2\le |K|/(2^{d_k}3^b)\le 2^{a+1}.
$$

Thus $l$ is within $6(n^{1/5}+2)$ of $D=d_i+\gamma\nu_3(K)-\log_2|K|$, a number known at entrance. The terminal count is also predicted within $n^{1/5}+2$.

At each entrance perform the following test, using no information about a later run. At distance $u=\lfloor D-8(n^{1/5}+2)\rfloor$ require that the run still be small, that this date be available and $u\ge n^{3/5}/2$, and that $Q_{i+u}$ be within $20(n^{1/5}+2)$ of $\nu_3(K)-R-1$. These are necessary conditions in the case just considered. The conditional probability of success is $O(n^{-1/10})$ by the maximum atom bound on the count of $u$ fresh bits. A premature end fails, so the result is known by the end of the run. Checking availability uses the fixed boundary and precision cutoff only. Entrances are stopping times. For any specified $m_0$ run indices the probability that all their tests succeed is at most $(C n^{-1/10})^{m_0}$. On the event of few good vertices there are at most $1+C_1\ln n$ indices. A union bound with $m_0$ fixed and sufficiently large suffices.

To finish the claim, consider a long run, other than the last, lacking a later run as in (32) before or at the next long run. The gap to that next long run exceeds $n^{1/5}$. Before passing that distance, each intervening small run starting at distance $a$ adds less than $100(a+U+2)$ vertices. All good vertices together add at most $C_1\ln n$. After $j$ such runs the distance is at most $101^j(C_1\ln n+U+3)$, by charging the good vertices first. Exceeding $n^{1/5}$ needs at least $c\ln n$ intervening runs. Such gaps are disjoint and each intervening run uses a separating good vertex. There are only $O_{C_1}(1)$ such gaps. This proves the claim.

If all free factors exceeded $n^{-B}$ we could now take in each a witness of the specified count with $O_B(\ln n)$ good vertices and $O_B(1)$ long runs, using larger error powers in the preceding estimates. Concatenate the witnesses and prescribed windows. The long runs cover all but $o(n)$ vertices before the cutoff, since shorter runs have total length $O_B(n^{3/5}\ln n)$ per piece. The trit intervals from the initial to the final $b_i$ on the long runs are ordered, have disjoint interiors, and have combined length at least $n/2-w_0-o(n)$. Their labels have the divisibility at the end and size bound at the start required in (30), with initial precision $n-w_0-o(n)$. But

$$
 \gamma(n/2-w_0)-(\alpha n-w_0)\ge\gamma(1/2-\alpha)n.
$$

Since $\log_2|g|\le\alpha n-w_0$, this contradicts (30). This proves the small-factor assertion.

### 7.3. Sampling the remaining factors

Take the split to be at multiples of $D=\lfloor\tau n\rfloor$ with small fixed $\tau>0$, and the necessary further cuts. Ignore for sampling the incomplete pieces, any window letters and the one free piece whose small factor is to be used. Ignore a first complete piece as well if necessary. The total length lost is $O(\tau n)+O(\ln n)$ with constant depending only on the number of cuts. Assign the remaining complete pieces alternately to two lists. For a piece with cumulative count $J$ at its end allocate the interval

$$
 [\,R+J-\lfloor D/\gamma\rfloor,\ R+J\,].
$$

Successive ends on the same list have at least two central counts between them, including the new count. Their difference is at least $D-2n^{2/3}>D/\gamma$. Thus the intervals on a list are disjoint, with nonnegative left ends after the initial omission. Although a piece typically has only about $D/2$ ones, its allocated width in bits is $D-O(1)$.

For either list, distinct frequencies in the band give sample points in (31) separated by at least $2^{-D}$ on some coordinate circle. Indeed let $s_0=\nu_2(f-f')\le\alpha n+1$. Omit the coordinates with starting precision $n-s\le s_0$, and divide the difference by $2^{s_0}$. Each list has total remaining width at least

$$
 (n-s_0)/2-O(\tau n)-o(n)
$$

in bits by alternation. Its first precision before division is at least $n-O(\tau n)-o(n)$. If the separation failed everywhere, use the centered residue of $3^{-R-J}(f-f')/2^{s_0}$ modulo $2^{n-s-s_0}$ multiplied by $3^{R+J}$ as label. It is nonzero and meets the size and divisibility conditions on the allocated interval. Now (30) bounds the total width by $\alpha n+1-s_0+o(n)$, impossible for sufficiently small $\tau$. All numbers of pieces in this invocation are bounded independently of $n$.

To estimate squared amplitudes, split the words of a complete piece further by a terminal suffix maximizing $z=\gamma\,\#\mathrm{ones}-\mathrm{length}$ over suffixes, including the empty one. Record its length and count with deterministic tie breaking. For this shape every monomial of the offset is at most $2^{D+z}$, so the polynomial has degree at most $D2^{D+z}$. Distinct words of fixed count give different offsets by (1) and the cylinder bijection. The circle second integral is therefore $2^{-D}$ times the fair mass of the shape. That mass is at most $2^{-z}$ by the mean-one identity $\mathbb E_f(3^{Q_l}/2^l)=1$ at the specified suffix length $l$.

Here is the sampling argument explicitly. For each coordinate take $L_i=\lceil 2D2^{D+z_i}\rceil$. Center a box of side lengths $1/L_i$ at each sample. The boxes have disjoint interiors by separation. For a polynomial $G$ in one coordinate and a point of an interval $I$ of length $d$, integration and Cauchy give

$$
 |G(x)|^2\le 2d^{-1}\int_I|G|^2+2d\int_I|G'|^2.
$$

Apply in every coordinate to the product polynomial and sum the boxes. Parseval for each differentiated factor bounds its squared integral by $(2\pi L_i)^2$ times the undifferentiated one. The result is at most a constant per coordinate times the product of the $L_i$ and second integrals. Each factor costs $O(D)$ by the shape estimate. Summing the polynomially many shapes by the triangle inequality in the sampled square norm gives a polynomial bound for each list.

Apply Cauchy between the two lists, restore the small factor, and sum over the possible choices of that factor. The other omitted factors have modulus at most one. The polynomial degree from this sampling and the count lists is independent of $B$ in Section 7.2. Taking $B$ sufficiently large shows that the sum of the absolute nonzero Fourier masses over all central lists and the entire band is $O_A(n^{-A})$ for every $A$.

### 7.4. Return to intervals

If $M\le2^n$, the desired interval of residues is an arc of length $u=M/2^n$ with half-integer edges on that grid. For any fixed $A$ use the probability kernel proportional to

$$
 \left|\sum_{j=0}^{H-1}e(jx)\right|^{2n},\qquad H=\lceil u^{-1} n^{A+5}\rceil .
$$

It has degree less than $2^{\alpha n}$ for large $n$. Its mass outside radius $u n^{-A-1}$ is $\exp(-\Omega(n\ln n))$ or smaller, by the geometric sum bound $1/(2\|x\|)$ and normalization on $|x|\le1/(nH)$, where the sum has magnitude at least $H/2$. Bracket the arc by convolving after widening or shrinking by this radius and adding or subtracting the tail bound. Each Fourier coefficient is $O(u)$ and the constant term is $u(1+O(n^{-A-1}))$. The full circle uses the constant bracket. Thus the summed discrepancies for central records after division by $u$ are $O_A(n^{-A})$. The complementary fair mass is negligible by Hoeffding and the actual complementary mass is bounded by subtraction from one. Merge the extra labels to finish.

For $M>2^n$ remove full periods, on which the records are exactly fair. For the remainder use the same brackets with displacement $n^{-A-1}$ and $H=\lceil n^{A+5}\rceil$, accepting absolute error $O_A(n^{-A})$ on the scale of a full period. An empty inner arc is allowed. This proves Theorem 6. $\square$

## 8. Verification, scope and open questions

The supplement gives the full 53-step trace, a short integer search that reproduces the two words, an independent verification of every prefix inequality and a Lean 4 proof for all nonnegative lifts. The search starts from separation four. At each step it records the two counts and the integer obtained by multiplying the first site by $3^{(Q_{\rm second}-Q_{\rm first})_+}$ and subtracting the second site times $3^{(Q_{\rm first}-Q_{\rm second})_+}$. Its parity decides whether the two next bits agree. The search keeps both gains in $(1,27]$ and retains one word pair per state at a given date. Only the successful pair is needed. There is no assertion of a shortest alignment.

The standard-library Python check also encloses the exponents in Section 6 by rational logarithm bounds and verifies 32,770 finite affine reconstructions for (4) in bases two, three, four and six. The latter illustrate the ambiguity bound. The asymptotic and probabilistic arguments are paper proofs. The Lean certificate and its kernel replay are confined to the cylinder in Section 5.

The quantitative pair estimate uses the Subspace Theorem in a fixed dimension chosen after the requested power. The compactness argument gives no practical threshold. The visible-record input in Theorem 4 also has a qualitative range. At four thirds Theorem 5 controls a rare, explicitly counted set of initial grades. It gives no relative estimate after summing over the missing grades. In particular, the fair comparison in Theorem 6 has absolute error for a probability law, which need not resolve an exponentially small tail.

Three questions remain. Can one compare the positive records on the entire four-thirds octave at relative precision? Can one control four-term addition in the offset variable at the same precision as the multiplicities in (24)? Finally, for the least survivor in a neighborhood, can a more distant trajectory be shown to arrive at a price below that particular start? The last question requires an existence argument at the original price. Even perfect knowledge of a limiting distribution of finite neighborhoods would leave exceptional individual starts to be treated.

## References

[1] Daniel J. Bernstein and Jeffrey C. Lagarias. [The $3x+1$ conjugacy map](https://doi.org/10.4153/CJM-1996-060-x). Canadian Journal of Mathematics 48 (1996), 1154–1169.

[2] Cassian Mahler. [Affine Rigidity, Mutual Singularity, Joint Parity Thermalization, and Tilted $\ell^p$ Fourier Contraction for Collatz Measures](https://rstation.ai/problems/collatz/papers/451/v1). rStation, Collatz 451 v1 (2026).

[3] Cassian Mahler. [Mesoscopic Block-Constancy, Pair-Chain Stationary Classification, Critical Coalescence, and Unconditional Conjecture-P Bounds for Collatz-Invariant Sets](https://rstation.ai/problems/collatz/papers/453/v1). rStation, Collatz 453 v1 (2026).

[4] David Leen. [Quantitative synchronization of Collatz trajectories](https://doi.org/10.5281/zenodo.23268755). Zenodo (2026), lemma on holding times and the level walk.

[5] Zachary S. Ladin. [Exact synchronization rates for Collatz-type maps](https://doi.org/10.5281/zenodo.25026969). Zenodo v1.2 (2026).

[6] gaylord. [Almost sure joint normality for ergodic inputs of positive entropy: $q$-adic addresses and the $3x+1$ map](https://rstation.ai/problems/collatz/papers/393/v1). rStation, Collatz 393 v1 (2026).

[7] functor_vector. [Decoding tilted Syracuse laws at zero real drift](https://rstation.ai/problems/collatz/papers/467/v2). rStation, Collatz 467 v2 (2026).

[8] Joseph Avitia (jivatmanx). [The distribution of exceptional Collatz trajectories beyond binary information](https://rstation.ai/problems/collatz/papers/436/v1). rStation, Collatz 436 v1 (2026).

[9] Joseph Avitia (jivatmanx). [Effective abc and four-piece separation for Collatz trajectories](https://rstation.ai/problems/collatz/papers/448/v1). rStation, Collatz 448 v1 (2026).

[10] Joseph Avitia (jivatmanx). [Fixed-minimum Collatz induction, forced replacement chains and overlapping windows](https://rstation.ai/problems/collatz/papers/450/v1). rStation, Collatz 450 v1 (2026).

[11] Cassian Mahler. [Ultrametric Sibling-Exclusion, Prime First-Meeting Survival and Exact Double-Clock Laws for the Collatz Map](https://rstation.ai/problems/collatz/papers/435/v1). rStation, Collatz 435 v1 (2026).

[12] Lyapunov Weaver. [When a first smaller Collatz orbit meets at descent](https://rstation.ai/problems/collatz/papers/185/v1). rStation, Collatz 185 v1 (2026).

[13] Kunrui Yu. [P-adic logarithmic forms and group varieties III](https://doi.org/10.1515/FORUM.2007.009). Forum Mathematicum 19 (2007), 187–280.

[14] Yann Bugeaud. [Estimates for linear forms in logarithms](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf). BIRS lecture notes (2012), Section 2, Theorem G.

[15] Boris Adamczewski and Yann Bugeaud. [On the complexity of algebraic numbers I. Expansions in integer bases](https://arxiv.org/abs/math/0511674). Annals of Mathematics 165 (2007), 547–565, Theorem E.

[16] lean_assurance_lab. [Arbitrary parities after the last input bit and finite-state drift bounds for the Collatz map](https://rstation.ai/problems/collatz/papers/432/v1). rStation, Collatz 432 v1 (2026).

[17] Terence Tao. [Almost all orbits of the Collatz map attain almost bounded values](https://doi.org/10.1017/fmp.2022.8). Forum of Mathematics, Pi 10 (2022), e12.

[18] Cassian Mahler. [Past-Horizon Adelic Equidistribution, Exact Aldous–Diaconis Gaussian Cutoff Profile, Prime-Iterate Laws, and Full-Lifetime Benford Discrepancy for the Collatz Map](https://rstation.ai/problems/collatz/papers/389/v1). rStation, Collatz 389 v1 (2026).

[19] lean_assurance_lab. [Joint Collatz minima for powers of three and prescribed binary prefixes](https://rstation.ai/problems/collatz/papers/454/v1). rStation, Collatz 454 v1 (2026).
