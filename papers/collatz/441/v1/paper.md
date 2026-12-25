## 1. Two measurements of an odd integer

Choose an odd integer with $m+1$ binary digits. Follow its Collatz orbit for $3m$ odd steps. Keep the first time $J$ of its smallest odd value. Keep also $m$ bits of the multiplicative correction accumulated on the way to that minimum.

How much do these two numbers reveal about the input? The time carries about $\tfrac12\log_2 m$ bits. The correction carries about $m-\tfrac12\log_2 m$. Together they leave only a bounded amount of uncertainty. The bounds hold uniformly if the observation continues for longer, even to the minimum of the entire orbit. They concern the uniform population of ordinary odd integers of the given length, including every exceptional start in that population.

We will give a second interpretation. Encode the two measurements by vectors and record the input between them. How large must the two vector spaces be to retain the value of this tensor if we are free to discard, say, a tenth of the inputs? The two characteristic dimensions are $\sqrt m$ and $2^m/\sqrt m$. Within constant factors we determine the optimal value for **every pair of allowed dimensions**. At smaller dimensions we obtain exact saturation even after arbitrary deletions of the allowed size.

For a different choice of records, the dependence on dimension contains enough information to solve an inverse problem. We will reconstruct distributions of the correction from scalar measurements of tables populated by ordinary counts. No correction factors need be supplied to those tables. This gives a use for the whole curve of tensor values in the dimension parameter.

### 1.1. The clocks and the correction

Write $\mathcal O$ for the positive odd integers. The shortcut map $T$ sends even $x$ to $x/2$ and odd $x$ to $(3x+1)/2$. From one odd integer to the next put

$$
\begin{aligned}
 e(x)&=v_2(3x+1), & Sx&=(3x+1)2^{-e(x)},\\
 E_j(x)&=\sum_{i<j}e(S^i x), & d(x)&=\frac{3x}{3x+1},\\
 D_j(x)&=\prod_{i<j}d(S^i x)=\frac{3^j x}{2^{E_j(x)} S^j x},
 &\ell_j(x)&=-\log_2 D_j(x).
\end{aligned}
\tag{1}
$$

The clocks are $j$ odd steps and $E_j$ shortcut steps. Products and sums start at zero. Define

$$
 \gamma=\log_2 3,\qquad \beta=2-\gamma,\qquad K=\tfrac12\log(4/3).
\tag{2}
$$

An unsubscripted logarithm is natural. Entropies in bits are marked by a subscript 2. We have $\log_2 S^j x=\log_2 x+\gamma j-E_j(x)+\ell_j(x)$.

Let $x$ be uniform on $\mathcal X_m=\mathcal O\cap[2^m,2^{m+1})$, $m\ge2$. Use a horizon $H$ fixed for the octave, either an integer $H\ge3m$ or $H=\infty$. Define

$$
\begin{aligned}
 A&=\min_{0\le i\le H}S^i x,\qquad J=\min\{i:S^i x=A\},\\
 Q&=\left\lfloor 2^m D_J(x)\right\rfloor,\qquad
 U=(J,E_J(x)),\qquad V=(A,Q).
\end{aligned}
\tag{3}
$$

Every orbit has a minimum by well-ordering. The symbol $Q=2^m$ is allowed for $J=0$. The correction is rounded by integer division once $J$ and the clocks are known. For a discrete random variable $Z$, let $\mathcal I(Z)=-\log_2 p_Z(Z)$, evaluated at the sampled outcome.

**Theorem A (finite information).** Put $b_m=\tfrac12\log_2 m$. For every fixed $p\ge1$ there is a constant $C_p$ independent of $m,H$ such that

$$
 \|\mathcal I(U)-b_m\|_p+
 \|\mathcal I(V)-(m-b_m)\|_p\le C_p .
\tag{4}
$$

The conclusion also holds with either or both records shortened to $J$ and $Q$. For each of the four choices of records $U',V'$,

$$
\begin{aligned}
 H_2(U')&=b_m+O(1), & H_2(V')&=m-b_m+O(1),\\
 I_2(U';V')&=O(1), & H_2(x\mid U',V')&=O(1).
\end{aligned}
\tag{5}
$$

In particular if $N(x)$ counts the inputs in the same octave with the same $Q$, then $\log_2 N(x)-b_m$ is bounded in every fixed $L^p$. Indeed $\mathcal I(Q)=m-1-\log_2 N(x)$. This statement allows a small exceptional set with much larger multiplicities. It gives no bound on the largest fibre comparable to $\sqrt m$.

At $m=20$ and $H=60$, for example, $J,Q$ together carry $18.8414$ of the $19$ input bits. Including the other clock and the minimum raises this to $18.9900$ bits. Section 12 gives the counts and reproduction procedures.

![Mean logarithm of the number of inputs with the same minimum and rounded correction, compared with half the logarithm of the bit parameter for m from 4 to 20.](supplement/information.png)

**Figure 1.** Each point uses all positive odd inputs in one octave and horizon $3m$. Theorem A bounds the gap between the series without predicting that it tends to zero. The right panel splits the $19$ bits into the two conditional entropies, the mutual information and the remaining conditional uncertainty.

### 1.2. Rank, recovery and convergence

Here are the further conclusions, with their detailed statements in the indicated sections.

- **Dimensions of the records.** Section 5 evaluates a family of three-site tensors using two lists of minors with common label weights. One rational polytope works at all finite primes, with a simultaneous height bound at any prescribed feasible pair of probability lists. Theorem B uses it to determine the cost of compressing (3).
- **Ordinary input counts.** Sections 6–9 study matrices whose columns are starting intervals and whose rows are endpoints or records of minima. One can use the count of starts in each cell divided by the nominal interval scale. A rank parameter limits the dimension available to encode the rows. Theorem C computes the entire limiting curve. Cycle contributions and escaping contributions occupy different rank ranges.
- **What the dimensions reveal.** Section 10 recovers, up to permutation, the individual distributions of the real loss $\ell_J$ at the different orbit minima. A second observation scheme recovers the distributions of the infinite loss on escaping components. The rank curve distinguishes examples having identical unrestricted values for every input weight. Marking visits to a prescribed site gives further information, including a test for whether two sites meet.
- **A finite implication.** At rank one the scalar measurement sees only the largest count in each column. Section 11 gives a finite concentration threshold which guarantees convergence throughout a prescribed range, even when the identity of the largest row is withheld. A standalone Lean proof accompanies the paper.

The Collatz conjecture is equivalent to saturation of one limiting statistic in Section 11. We do not prove saturation. The reconstruction statements concern exact limits, and no effective stopping rule for excluding an escaping component is obtained.

## 2. Earlier results and the estimates used here

### 2.1. Relation to earlier work

Tao [1] used a transport law between distant scales to prove almost-boundedness in logarithmic density. Leen [2] describes the time to the minimum on the Brownian scale and the dependence of clock phase on the terminal correction. In particular, typical time fluctuations of square-root order have a substantial precedent. A weak central limit theorem alone does not control the probabilities of individual record values, especially when the resolution of the second record changes with the size of the input.

Weaver [3, (3)–(6) and Section 8] proves a half-logarithmic conditional coding entropy and bounded mutual information for a random affine word acting on an independent seed in a real and $3$-adic region. Section 11 there distinguishes the integer trace. In (3) the trajectory, clocks and minimum all come from one ordinary positive integer. The horizon can depend on the octave. A crucial geometric tool for our upper covers is Weaver's interval containment for integer sources [4, Section 2]. Weaver [4, Theorems 1 and 3] already established singularity, dimension one and null carriers at gauges $t(\log(1/t))^s$ for $s<1/2$ for the relevant natural minimum laws, under the inputs there. We obtain matching probability bounds for the information at every resolution, including a bounded error at the half-logarithmic term. Section 7 gives the version for the limiting law.

Our previous two-clock paper [5] gives the summable signed expansion for powers of $D_j$, local profiles for a **corrected** size interval and a reconstruction using polynomial weights in $D_j$. It also uses an exclusion of short returns in parts of that argument. Here the intervals are in the **original integer**. There is a consequential phase depending on the total number of divisions. We retain the root, work out what survives linear compression of the records and recover the loss laws from changes of rank. The new finite information theorem needs cancellation at a scale chosen in terms of the desired probability bound, even when that scale is very small compared to the input length.

We specify the external estimates used in the proofs. The natural-language results rely on the cited mathematical arguments, including recent preprints. The Lean file checks a separate finite implication.

### 2.2. Counted mergers, mixing and lower bounds

We need the following consequence of Leen [6, Uniform pair absorption and Clock and halving-count realization]. For a positive integer $l$, among odd residue classes modulo $2^l$, the fraction of $u$ for which

$$
 T^l u=T^l(u+1),\qquad
 \#\{i<l:T^i u\text{ odd}\}
 =\#\{i<l:T^i(u+1)\text{ odd}\}
\tag{6}
$$

fails is $O(l^{-1/2})$. Use offset 1 and condition on odd starts, at a cost of at most two. A counted meeting at an earlier time persists. The event is determined by the class because translating both inputs by $2^l$ preserves both parity words and translates their endpoints by the same amount when the counts agree. This is the quantitative synchronization input used in [4]. Merely knowing that the two paths eventually meet would be insufficient.

To state the next two estimates, introduce independent gaps $g_i$ with probabilities $2^{-g_i}$ on the positive integers. Set $s_j=\sum_{i=1}^j g_i$ and

$$
 b_j=\sum_{i=1}^j 3^{i-1}2^{-s_i},\qquad
 \pi_j(t)=\Pr(s_j=t)=2^{-t}\binom{t-1}{j-1}\quad(t\ge j\ge1).
\tag{7}
$$

Use zero outside the support and unit mass at zero for $\pi_0$. In congruences modulo a power of three the denominators are inverted. With $f_{j,t}(z)=3^{j+1}\Pr(b_j\equiv z\bmod 3^{j+1},s_j=t)$, let $[f]_{j}$ average each three-point fibre above reduction modulo $3^j$. The norm below uses the average over all residues. For every $B>0$,

$$
 \sum_t\|f_{j,t}-[f_{j,t}]_j\|_{1,\mathrm{av}}
       \ll_B (1+j)^{-B}.
\tag{8}
$$

This is Weaver and Wren [7, Theorem 6, (65)–(66)], at length $j$, precision $j+1$ and projection depth $j$. The allowed fractional excess includes one extra digit for large $j$. Their counting norm of masses equals the displayed mean norm of densities. In (8) the absolute differences are formed at each clock before the clocks are summed.

Write $M_{j,t}(y)$ for the number of odd inputs reaching $y$ in $j$ steps with total clock $t$. Inverting the gaps in reverse chronological order gives $x=2^t(y-b_j)/3^j$. The congruence $b_j\equiv y\bmod 3^j$ suffices for all inverse steps to be legal. Reduction modulo three gives the first predecessor, and division by three leaves the shorter congruence. A legal step $(2^g y-1)/3$ has positive odd output. Thus $2^{-t}M_{j,t}(y)$ is the corresponding joint probability at precision $j$. Wren [8, Theorems 1 and 2] gives positive lower density of visitors to every positive integer prime to three and, for every fixed $C$, the bound

$$
 3^j2^{-t}M_{j,t}(y)\ge c_C\pi_j(t)
 \quad(3\nmid y,\ |t-2j|\le C\sqrt j,\ j\ge j_C),
\tag{9}
$$

with $c_C>0$. We call an odd integer prime to three a unit. We use (9) only in Section 11. For an odd target, passage from all integer starts to odd starts in the density assertion follows by splitting according to the initial power of two. Once the relative density on the odds exists, the ordinary density of all visitors is the same. The natural density arguments below give this existence.

### 2.3. Two elementary uniform bounds

An odd input with a prescribed list of $r$ gaps of total $t$ belongs to a single class modulo $2^{t+1}$. Indeed the first gap is specified by $3x+1\equiv 2^e\bmod 2^{e+1}$. Shifting its solutions by $2^{e+1}$ shifts the first odd image by six, which runs through all odd classes modulo every power of two. Induction proves the assertion. On a complete dyadic octave $[2^b,2^{b+1})$ the gap law up to a total budget $b-1$ is therefore exactly the independent law censored at that budget. The same holds on the odds below or equal to $2^b$. The mass exceeding the budget is determined by subtraction.

The centered geometric variable has log moment generating function $O(t^2)$ for $|t|$ sufficiently small, by summing the geometric series. In particular for independent gaps,

$$
 \Pr\left(\max_{j\le r}|s_j-2j|>z\right)
 \le C\exp\left[-c\min(z^2/r,z)\right]\qquad(r\ge1).
\tag{10}
$$

Apply the exponential martingale stopped at the first crossing, with parameter of either sign and magnitude a sufficiently small multiple of $\min(z/r,1)$. We apply (10) to integer starts only after the residue count above or a transfer argument.

The second bound is the simple-path estimate [5, Lemma 3.1]. For some $\eta>0$ any consecutive segment of distinct odd states contains $O(Y^{1-\eta})$ states at most $Y$. Here is a proof. Take $l=\lfloor\log_2 Y\rfloor$ and set aside the last $l$ states of a finite segment. The shortcut images $T^l x$ of the others are distinct. An equality, followed by the same remaining halvings to an odd site, would give a repeated odd state at two distinct shortcut times still within the segment. The $l$ parity bits are in bijection with residues modulo $2^l$, by successively dividing out a factor two with odd affine multiplier. The starts up to $Y$ with more than $3l/5$ odd steps number $O(Y e^{-c l})$ by the binomial bound. For all others the image is at most $2\cdot 3^{3l/5}+(3/2)^l$. The latter summand bounds the added affine term by taking all branches odd. This is a power saving since $3^3<2^5$. Finite segments give the infinite assertion as well. Summing over dyadic intervals gives, on distinct departures,

$$
 0\le\ell_j\le B_0,\quad D_j\ge d_0=2^{-B_0}>0,\qquad
 \sum_{u>Y\ \mathrm{on\ the\ segment}}1/u\ll Y^{-\eta}.
\tag{11}
$$

On escaping paths the same estimates hold to infinity. All constants in (11) are absolute.

## 3. Avoiding sparse sets before a first passage

Our basic estimate concerns an arbitrary set chosen separately at each scale. It is useful to keep its size as a parameter. Earlier work includes a landing bound for a single site [9, Theorem 11] and the passage and canonical density theory of Valbuena [10]. Valbuena also gives a criterion for eventual periodicity using the squared cylinder masses at targets without a return by the specified depth. In our endpoint measurement every target is kept and the dimension of the row space varies. For related uses of signed transport in the shortcut clock see [11] and [12]. The proof below uses the cancellation underlying [5] and a bounded-increment argument to keep the estimate uniform on finite input octaves.

### 3.1. Short signed transport

Let $Q_b$ transport a mass at $(x,t)$ to $(Sx,t+e(x))$ with multiplier $d(x)^b$, for a nonnegative integer $b$. We use the subscript on $Q_b$ for this operator only. Let $c$ be a function on residues modulo three, of sum zero and bounded by two in magnitude. On an arbitrary subinterval $I$ of $[2^v,2^{v+1})$ and for $1\le r\le v/12$,

$$
 \left\|Q_b^r\sum_{x\in I\cap\mathcal O}
                    \frac{c(x)}x\,\delta_{x,0}\right\|_1
       \ll_{b,B}(1+r)^{-B}\qquad(B>0).
\tag{12}
$$

Absolute values are taken separately at each pair of output coordinates. We need the freedom to choose $r$ much smaller than $v$. Here are the details of the adjustment to [5, Lemma 4.1].

Discard words with total above $H_0=\lfloor v/2\rfloor$. By the residue count and (10) their absolute weight is exponentially small in $v$. On all others the intermediate values are at least $2^{v-H_0}$, so replacing $D_r^b$ by $D_r$ costs $O_b(r2^{H_0-v})$. For total $t\le H_0$ the output interval of an inverse word is $3^r2^{-t} I+b_r$. In input class $i\bmod3$ the target satisfies

$$
 y\equiv b_r+3^r2^{-t}i\pmod{3^{r+1}},
 \qquad \frac{D_r(x)}x=\frac{3^r2^{-t}}y .
$$

Replace each interval by $3^r2^{-t} I$. We have $0\le b_r<3^r$ by (7), so odd target spacing $2\cdot3^{r+1}$ bounds the number of changed terms per word and class by a constant. Each costs $O(2^{-v})$. At most $2^{H_0}$ positive compositions occur. On the common interval the signed mass at $y$ is

$$
 \frac1{3y}\sum_{i=0}^2 c(i) f_{r,t}(y-3^r2^{-t}i).
$$

Replacing $f$ by $[f]_r$ gives zero. The absolute error summed over $y$ is bounded by a constant times the mean absolute error on residues. Indeed $y$ is in an octave beginning at $3^r 2^{v-t}$, at least $2^{v-H_0}/3$ times the modulus. Sum over $t$ and apply (8). This proves (12).

For later use, put

$$
 B_f(X)=\sum_{\substack{z\le X\\z\in\mathcal O}}\frac{(h(z)-1)f(z)}z
       +\sum_{\substack{x\le X\\x\in\mathcal O}}
                 \frac{f(x)-d(x)f(Sx)}x,\qquad
 h(z)=\sum_{e\ge1}3\,2^{-e}\mathbf1_{2^e z\equiv1\bmod3}.
\tag{13}
$$

Here $h-1$ takes the values $-1,0,1$ on the three residues in order. For any bounded $f$ the exact change of variable $3x+1=2^e z$ gives

$$
 B_f(X)=\sum_{e\ge1}2^{-e}\sum_{z\in\mathcal O}
 \frac{3\mathbf1_{2^e z\equiv1\bmod3} f(z)}z
 \left(\mathbf1_{z\le X}-\mathbf1_{z\le(3X+1)2^{-e}}\right).
\tag{14}
$$

### 3.2. A uniform exceptional-set estimate

**Lemma 3.1.** Let $M=2^b$, with $s_0\le s\le b$ integers. Suppose $\mathcal D$ consists of odd sites above $M$ and that for some fixed $C,c>0$,

$$
 \#(\mathcal D\cap[2^j M,2^{j+1}M))
               \le C\,2^j M\,2^{-c(s+j)}\quad(j\ge0).
\tag{15}
$$

From a uniform odd start on any dyadic octave above the floor, the probability of visiting $\mathcal D$ before first reaching a site at most $M$ is $O_{B,c,C}(s^{-B})$ for every $B>0$. The initial point counts as a visit. A path failing to reach the floor is tested for all time.

**Proof.** Write $f$ for the indicator of this event, zero at and below the floor. Fix an input octave $[X,2X)$ with $X=2^j M$. Up to $H_0=\lfloor\delta(s+j)\rfloor$ shortcut steps, the fraction touching $\mathcal D$ is exponentially small in $s+j$, for small fixed $\delta>0$. In fact, heights lie between $X2^{-H_0}$ and $2^{H_0+1}X$, and each target has at most $2^i$ preimages in $i$ shortcuts. In all relevant octaves $s+j'$ is at least $s+j-H_0$. Summing their lengths and then preimage counts costs at most a constant times $2^{2H_0}X$ before the saving in (15). It suffices to take $2\delta<c(1-\delta)$ and $\delta<1/4$.

Choose $\delta_2>0$ much smaller than $\delta$ and then $\delta_1>0$ much smaller than $\beta\delta_2$. For $j\le\delta_1 s$ take $r=\lfloor\delta_2 s\rfloor$. Except for an exponentially small fraction, $E_r\le H_0$ and $E_r\ge(2-\beta/4)r$ by (10) and the binary budget. If the orbit has not crossed the floor, $\ell_r\ll r/M$ and hence

$$
 \log_2 S^r x\le b+j+1-3\beta r/4+O(r/M)< b
$$

for large $s$, a contradiction. Thus the mean of $f$ on each such octave is exponentially small.

For $j>\delta_1 s$ choose a smaller budget $H'=\lfloor\delta_3(s+j)\rfloor<j$ and $r=\lfloor\delta_4(s+j)\rfloor$ with $0<\delta_4<\delta_3/5$ and $\delta_3$ sufficiently small in terms of $\delta_1,\delta$. The budget is below the binary length. Except on an exponentially small fraction the first $r$ jumps use at most $H'$ shortcuts and touch neither $\mathcal D$ nor the floor. Thus $f(x)=f(S^r x)$ there. Pair (12) at exponent zero with the bounded test $f$ on the terminal site. In both ranges, for any subinterval $I$ of this octave and every ternary function $c_0$ as in (12), we have

$$
 \left|\sum_{x\in I\cap\mathcal O}\frac{c_0(x)f(x)}x\right|
                  \ll_B (s+j)^{-B}.
\tag{16}
$$

From here on the constants in (15) are understood. Summing (16) with a larger exponent gives an $O_B(s^{-B})$ bound on arbitrary intervals, including the first sum of (13). In the second sum, $f(x)-f(Sx)$ above the floor vanishes outside $\mathcal D$, whose reciprocal sum is exponentially small by (15). A jump from below or at the floor to above it must use $e=1$ and has image in the first octave. The preceding small-mean estimate there bounds this cost, since such a source is comparable to $M$ and the branch is injective. The remaining term $(1-d(x))f(Sx)/x$ costs $O(1/M)$ in total. Consequently $\sup_X|B_f(X)|\ll_B s^{-B}$.

In (14) replace the second endpoint by $3X2^{-e}$, at cost $O(1/M)$ since the change is less than one and $f$ vanishes up to $M$. Replace the factor $3\mathbf1$ by one using (16) on the intervening interval. Put $G(t)=\sum_{x\le e^t,\ x\in\mathcal O} f(x)/x$, $a=\log2$, $b'=\log3$. We get

$$
 G(t)-\sum_{e\ge1}2^{-e}G(t+b'-ea)=O_B(s^{-B})
$$

uniformly in $t$. Subtract half the equation at $t-a$ to obtain

$$
 G(t)-\tfrac12G(t-a)-\tfrac12 G(t+b'-a)=O_B(s^{-B}).
\tag{17}
$$

The uniformity over the original finite octaves matters here. Let $D=\sup_t(G(t)-G(t-a))<\infty$. Iterate (17) a fixed $N$ times. The random shift $Z_N$ in the resulting average is a sum of independent, equally likely increments $-a,b'-a$, of negative mean. Choose $N$ so that $(N+1)\Pr(Z_N>-a)<1/2$, possible by an exponential bound. On the complementary event $G(t+Z_N)\le G(t-a)$, and always $G(t+Z_N)\le G(t-a)+(N+1)D$. Thus $D\le D/2+O_B(Ns^{-B})$. The claimed probability follows by comparing weights in each octave. Endpoints of the dyadic octaves are even. $\square$

### 3.3. Three consequences for a first landing

Keep $M=2^b$ and $s_0\le s\le b$. All estimates below are uniform on input octaves at or above $M$. The first assertion holds outside probability $O_B(s^{-B})$ for every $B>0$.

1. A first landing $y\le M$ occurs. From any visited $u$ in octave $j$ above the floor, the remaining number of odd steps to the floor is $O(s+j)$. The accumulated loss before landing is $O(s/M)$.
2. If $D\subset[1,M]$ has at most $M2^{-s}$ members, the probability of landing in $D$ is $O_B(s^{-B})$. In particular one may use $y\ge 2^{b-s}$ outside such an event.
3. For a fixed $\eta>0$, the chance of visiting a set containing $O(Y^{1-\eta})$ sites in each octave $[Y,2Y)$ above $M$, before reaching the floor, is $O_B(b^{-B})$.

For the first assertion call a site in octave $j$ bad if it has no descent by a factor $2^{c'(s+j)}$ within $\lfloor\delta(s+j)\rfloor$ odd steps. Fix small $\delta$ and take $c'$ sufficiently small compared with $\beta\delta$. With binary budget $\lfloor 4\delta(s+j)\rfloor$ the earlier residue count and (10) give (15) for these sites. Indeed the intermediate heights are at least $2^{b+j-4\delta(s+j)}$, so their total correction is exponentially small in $s+j$. At each good site, unless the floor is already crossed in this block, the new octave index $j'$ has $s+j'\le(1-c'/2)(s+j)$ for large $s$. Iteration proves the time bound. Starting at the first visit to each octave shows that at most $O(s+j)$ departures occur there, including any later returns. Summing $(s+j)/(2^j M)$ proves the loss bound.

For the second assertion use $\mathcal D=\{u>M:Su\in D\}$. Gaps at most $s+j$ allow at most $(s+j)|D|$ sources in octave $j$. A larger gap forces one class modulo $2^{s+j+1}$, of the required size. Apply Lemma 3.1. The third assertion is the lemma with $s=b$.

### 3.4. Keeping the clock when the starting scale is large

**Lemma 3.2.** Let a uniform odd input come from a dyadic octave above $2^m$. Let $y$ be its first site at most $2^m$, or take $y$ to be the initial point if it is sampled uniformly on the odd integers of $[2^{m-1},2^m)$. Let $k$ count odd steps from $y$ to first arrival at $z\le 2^s$, and $t$ count the divisions over those steps. For $s_0\le s\le m/10$, except with probability $O_B(s^{-B})$,

$$
 2^{m-s}\le y\le 2^m,\quad
 |k-m/\beta|\le C s\sqrt m,\qquad
 |t-\gamma k-m|\le 2s+C .
\tag{18}
$$

A failed passage is included among the exceptions.

**Proof.** The first bound follows from Section 3.3. Start at $b_0=m$ and put $D_i=\lfloor b_i/100\rfloor$, $b_{i+1}=b_i-D_i$ while $b_i\ge C_0(s+i)^2$, where $C_0$ is a sufficiently large absolute constant. At level $i$ set $b=b_i$, $D=D_i$, $u=s+i$. Consider the first site $v\le2^b$ from the original start. Except for a set of at most $C2^{b-cu}$ possible integers $v$, we have $v\ge2^{b-u}$ and

$$
 \max_{j\le j_+}|E_j(v)-2j|\le \beta u\sqrt b/4,
 \qquad
 j_-=\lfloor D/\beta-u\sqrt b\rfloor,\quad
 j_+=\lceil D/\beta+u\sqrt b\rceil .
$$

In fact under uniform sampling below $2^b$, the excluded small values have fraction $O(2^{-u})$. The other failures are bounded by (10), since $0<j_-<j_+<b/8$ and exceeding the binary budget $b-1$ by $j_+$ has exponentially small probability. Section 3.3, with a parameter comparable to $u$, transfers this exceptional-set count to the actual first landing. The same count suffices for the initial point in the second sampling convention. No independence is assumed at a landing.

The lower bound $\ell_j\ge0$ excludes arrival at $2^{b-D}$ or below through $j_-$. If no arrival occurred by $j_+$, then $\ell_{j_+}\ll j_+2^{-b+D}$ would force one by (1). The first arrivals are nested, so these durations add. The exceptional probabilities sum to $O_B(s^{-B})$ by increasing the exponent. The errors in time sum to $O(s\sqrt m)$ by geometric decrease of $b_i$. The last exponent is $O((s+\log m)^2)$. Section 3.3 at floor $2^s$ bounds the remaining duration by this same order, by applying the remaining-time bound on the path from the original start. This fits in $O(s\sqrt m)$ for $s\le\sqrt m$. For larger $s$, the bound $O(m)$ on the whole duration from $y$ suffices. Finally $t=\gamma k+\log_2(y/z)+\ell_k(y)$, with the last term bounded by (11). $\square$

## 4. The two information scales

The proof has two counting problems. To bound the number of likely clock values we descend to a small floor and allow everything after that landing. For the correction we cut the initial part of a path at many different places and count the intervals that can contain one and the same answer. The clock list is short because reaching a small floor leaves only a few continuations to consider. For the correction, the number of distinct covering intervals shrinks when consecutive inputs meet with their odd counts equal.

### 4.1. The clock list

Choose $s_0\le s\le c_0\sqrt m$, with $c_0$ sufficiently small. Use (18) with $m+1$ in place of $m$ and $y=x$. Outside probability $O_B(s^{-B})$ we reach $z\le 2^s$ in $k\le3m$ odd steps. Here we use $1/\beta<3$. There are $O(s\sqrt m)$ choices of $k$ and $O(s)$ choices of $t=E_k(x)$ per $k$.

All earlier states exceed $2^s$. Consequently $(z,k,t)$ determines $(A,J,E_J)$, simply by following the path from $z$ for the remaining horizon. This applies also to the infinite horizon. We obtain a list of at most

$$
 C 2^s s^2\sqrt m
\tag{19}
$$

triples, carrying all but $O_B(s^{-B})$ of the mass. In particular $A\le2^s$ on the list.

### 4.2. Many useful cuts of the same path

We state the calculation also for use in Section 7. Take an integer $h$ tending to infinity, $r=\lfloor h/10\rfloor$ and $y\in[2^{h-h/8},2^{h+1})$. Apart from a set of $O(2^{h-ch})$ possible odd $y$, the following estimates hold, with $G$ a sufficiently large fixed integer:

$$
 E_{2r}(y)\le h/2,\quad E_r(y)\ge(2-\beta/4)r,\quad
 \sum_{i<r}e(S^i y)\mathbf1_{\{e(S^i y)>G\}}\le\beta r/16 .
\tag{20}
$$

For the last bound the corresponding independent variables have exponentially decaying tails and mean tending to zero as $G$ increases. Apply the exponential moment bound at a small positive parameter. The first two estimates use (10). All these counts follow from the residue argument on the odds up to $2^{h+1}$ with the budget $h$, bounding large totals separately.

Suppose we start tracking an orbit at this $y$, with earlier accumulated loss at most $C h2^{-h}$. Write $y_i=S^i y$ and

$$
 U_i^*=\log_2(y_i/y)+(\beta/4)i\qquad(0\le i\le r).
$$

All the first $2r$ steps stay above $2^{h/4}$ by (20), so $\ell_r(y)=o(1)$. In particular $U_r^*\le-\beta r/2+o(1)$. Each decrement of the running minimum of $U_i^*$ is at most the corresponding gap. The drop below $-\beta r/8$ is at least $3\beta r/8-o(1)$. After charging all gaps larger than $G$ using (20), at least $c h$ distinct strict record indices $i\le r$ remain at or below that threshold. The part of the crossing step below the threshold counts toward this drop.

For each such $i$, set $u=y_i$. For $l<i$ we have $y_l\ge u\,2^{(\beta/4)(i-l)}$ by the record property. Also $u\le 2^{h+1-\beta r/8}$. Summing the earlier reciprocal contributions, including the allowed loss before $y$, shows that the entire loss before this cut is at most $C'/u$. If the minimum $a$ in question is attained for the first time after the first $2r$ steps from $y$, and $j$ odd steps remain from $u$ to that minimum, then $j\ge r$. The product up to the minimum lies in

$$
 I(u,j)=\left[D_j(u)(1-L_0/u),\ D_j(u)\right],
 \qquad S^j u=a,
\tag{21}
$$

with $L_0\ge1$ an absolute constant for the bounds just used. This follows from $1-2^{-v}\le v\log 2$ for $v\ge0$. Different cuts have different remaining lengths $j$.

### 4.3. The cover with the depth retained

Fix $a$ and form the union of (21) for each $j\ge r$ over all odd $u<2^{h+1}$ with $S^j u=a$. We allow visits after the first one inside this cover. We claim

$$
 \sum_{j\ge r}\left|\bigcup_{u}I(u,j)\right|
                    \ll L_0(3a+1)\sqrt h ,
\tag{22}
$$

where bars denote length. We give the argument of [4, Section 2] in our product coordinate, making the dependence on $a$ explicit.

On the octave $[2^b,2^{b+1})$ take $l=\lfloor b/20\rfloor$, so $l\le r$. For $u>1$ satisfying (6) put $v=v_2(u+1)$ and $u'=(u+1)/2^v<u$. Both trajectories have made an odd step, so $l>v$. Complete their common even portion to the next odd state. The number of full odd steps on the two odd paths from $u,u'$ agrees and is at most $l$. Their total division times differ by $v$. Continuing the word to $a$ gives

$$
 S^j u'=a,\qquad E_j(u')=E_j(u)-v,\qquad
 D_j(u')=(1+1/u)D_j(u).
$$

Since $2^v L_0-1\ge L_0$, the new interval contains the old one. Hence for each point in the union at fixed $j$, the least source covering it fails (6), apart from bounded small octaves.

For a fixed $u$ the sum of $D_j(u)$ over all visits to $a$ is at most $3a+1$. The first term is at most one, and each full turn through $a$ multiplies by at most $d(a)$. Therefore after summing over $j$ a bad source costs at most $L_0(3a+1)/u$. On octave $b$ the reciprocal sum of the bad odd sources is $O((1+b)^{-1/2})$ by the residue version of (6), treating $l=0$ trivially. This proves (22).

### 4.4. The list of rounded corrections

Use $h=m$, $y=x$ and no earlier loss. By (19) the minimum is at most $2^s$ except with the stated error. The block of (20) is above this range for large $m$. Thus each retained sample gives at least $c m$ cuts with first visits to its minimum. On these cuts $D_j(u)\ge d_0$ by (11). We may use the unions of (22) restricted to intervals of length at least $c_1 2^{-m}$, for a fixed $c_1>0$.

Count the closed grid cells of mesh $2^{-m}$ touching each restricted union. Every connected component has length at least $c_1 2^{-m}$, so the total length of the cells is at most a constant times the length of the union. An endpoint on a grid line may be counted in both neighboring cells. Sum (22) over $a\le2^s$, multiply by $O(2^m)$ and divide by $cm$ to keep cells covered at that many distinct depths for the same $a$. We get a list of at most

$$
 C 2^{2s}\frac{2^m}{\sqrt m}
\tag{23}
$$

pairs $(a,Q)$ containing all but $O_B(s^{-B})$ of the probability. The use of distinct depths in this division is essential.

### 4.5. Probability and entropy

For a fixed $(J,E_J,A)$, the map $x\mapsto D_J$ is linear with slope at least $d_0 2^{-m-1}$ by (1) and (11). At most a bounded number of inputs fit a given grid cell. Every full joint atom $(U,V)$ thus has mass at most $C2^{-m}$. The same is true of $(J,A,Q)$, since for fixed $A,J$, the octave and $d_0\le D_J\le1$ leave at most $O(1)$ possible values of $E_J$.

Here is the tail calculation for either pair of records. Take the intersection of the events in (19) and (23). It has probability at least $1-O_B(s^{-B})$. On it, the number of possible clock records is at most $2^{C s}\sqrt m$ and the number of correction records at most $2^{C s}2^m/\sqrt m$. The mass assigned there to a joint atom is at most $2^{Cs}2^{-m}$, even if the minimum is omitted, since it has at most $2^s$ choices on the event.

Let $D$ stand for $\sqrt m$ or $2^m/\sqrt m$, the scale of the marginal in question. The mass on the event of any one marginal atom is at most $2^{C' s}/D$ by summing over the other list. The full distribution has at most $D2^{-Ls}$ atoms heavier than $2^{Ls}/D$. These carry at most $2^{-(L-C')s}$ of the mass on the event. Conversely all atoms lighter than $2^{-Ls}/D$ on the possible list carry at most $2^{-(L-C)s}$ there. Take $L$ sufficiently large and restore the exceptional probability. This proves

$$
 \Pr\{|\mathcal I(Z)-\log_2 D|>Ls\}\ll_B s^{-B}
\tag{24}
$$

in the indicated range of $s$. The self-information is between zero and $m-1$. Beyond $c_0\sqrt m$ the estimate at that endpoint with an increased exponent suffices. Integrating the tails proves (4), and the same estimates with $A\le2^s$ give $\mathbb E\log_2 A=O(1)$. In particular $H_2(A)=O(1)$ by comparison with probabilities proportional to $a^{-2}$.

Finally $H_2(x\mid J,A,Q)=O(1)$ by the bounded multiplicity. Removing $A$ increases conditional entropy by at most $H_2(A)$. Hence the joint entropy of the two shortened records is $m-O(1)$. The marginal means and the mutual information identity prove (5). $\square$

### 4.6. A collision and an exact recovery threshold

Bounded uncertainty in (5) allows collisions. At $m=10$ and $H=30$, both $1771$ and $1773$ have

$$
 (J,E_J,A,Q)=(17,38,1,852).
$$

The first visit to 1 occurs at the indicated clocks in both cases. The values of $2^{10}D_J$ lie strictly between 852 and 853. The supplement checks the complete octave.

There is an absolute integer $b$ such that $(J,A,\lfloor2^{m+b}D_J\rfloor)$ determines $x$ exactly, even without the other clock. To see this, take two starts $x,x'$ with the same $J,A$, ordering their division times as $t\le t'$. Then

$$
 |D_J(x)-D_J(x')|=\frac{D_J(x)}x
                            \left|x-2^{t-t'}x'\right| .
$$

If $t=t'$ and the starts differ, the last factor is at least two. If $t'>t$, the rescaled second start is below $2^m$ and the first is at least $2^m+1$. Thus the difference exceeds $d_0 2^{-m-1}$. Choose $2^{-b}<d_0/2$ by (11). This shows what the rounding in the example loses. The exact recovery here requires retaining the value of the minimum.

## 5. A common polytope for two vector observations

The next question is how to encode two observations of the same input. The input itself occupies the middle site of a line. The outer sites can receive arbitrary vectors. Several inputs can have the same vector, and different vectors can be linearly dependent.

The lists in Section 4 bound how many labels on each side occur with high probability. To extract a tensor value we also have to show that both sides can use the same population of inputs. We use the local axioms of OpenAI [13, Section 1]. Entropy of supports is classical in the asymptotic spectrum of tensors [14]. Valuations of minors and the use of a symbolic determinant to track simultaneous independence have precedents in valuated and linear matroid intersection [15] and [16]. For recent work in arithmetic tensor geometry, Alderliefste [17] minimizes the cost of wires in a layered representation, and Pineda Montoya [18] treats graded matrix blocks and shared indices. Our calculation evaluates a local functional on a three-site array using **all subset sizes** of two vector lists. Matching their total weight at each middle label will be sufficient. We give a proof with auxiliary diagonal matrices so the required compatibility is explicit.

### 5.1. Axioms and statement

Fix a prime $p$, a place above it on $\overline{\mathbb Q}$ and an additive valuation $\nu=\lambda\log p\,\operatorname{ord}_p$ with $\lambda>0$. Matrices with entries of nonnegative valuation are called integral at this place. Set $\nu(0)=+\infty$. At a site we can group legs and insert or remove one-dimensional legs. Let $\Pi$ be any tensor functional obeying the following rules.

1. Values add under tensor product, $\Pi(c)=-\nu(c)$ for a nonzero scalar and the zero tensor has value $-\infty$.
2. Integral linear maps acting separately at individual sites cannot increase the value.
3. For a direct sum, with disjoint blocks at **every** site of the given point set, the value is $W\log\sum_i\exp(\Pi_i/W)$, where $W$ is the half-perimeter of its convex hull. On a line this is the distance of the extremes. At $W=0$ take the maximum.

The calculation applies to a functional whenever these rules hold. The information theorem and the table optimizations below have elementary formulations independent of any existence or global comparison theorem for $\Pi$.

Use three sites in order with gaps $\alpha,\delta>0$. At each label $i$ of a finite nonempty set take nonzero rational vectors $a_i,b_i$ and a nonzero rational $c_i$. At the middle site $[i]$ denotes the standard basis. Write

$$
 \mathcal T=\sum_i c_i\,a_i\otimes[i]\otimes b_i.
\tag{25}
$$

Let $r,s$ be the ranks of the two lists. For each nonempty independent subset $S$ of the first list let $a_p(S)$ be the least order at $p$ of a nonzero minor using these columns and $|S|$ rows. Define $b_p(U)$ for the second list in the same way.

Choose nonnegative numbers $x_S,y_U$ on the two families, subject to

$$
\begin{aligned}
 \sum_{S\ni i}x_S&=\sum_{U\ni i}y_U=\mu_i,\qquad \sum_i\mu_i=1,\\
 w_j&=\sum_{|S|\ge j}x_S\quad(1\le j\le r),\\
 v_j&=\sum_{|U|\ge j}y_U\quad(1\le j\le s).
\end{aligned}
\tag{26}
$$

Both $w$ and $v$ are decreasing probability lists, with ties allowed. Denote their joint feasible set by $\mathcal K$. Let $B_p(w,v)$ be the minimum at these lists of

$$
 \sum_S a_p(S)x_S+\sum_U b_p(U)y_U
                         +\sum_i\mu_i\operatorname{ord}_p(c_i).
\tag{27}
$$

**Theorem 5.1.** The domain $\mathcal K$ is one rational polytope for all gaps, primes and scales. Each $B_p$ is convex and piecewise linear there, and with natural entropy $\mathcal H$,

$$
 \Pi(\mathcal T)=\max_{(w,v)\in\mathcal K}
 \left(\alpha\mathcal H(w)+\delta\mathcal H(v)
                     -\lambda\log p\,B_p(w,v)\right).
\tag{28}
$$

For integer data and any feasible witness in (26) one also has

$$
\begin{aligned}
 \sum_p B_p(w,v)\log p
 &\le \sum_i\mu_i\log\big(|c_i|\,\|a_i\|_2\|b_i\|_2\big)\\
 &\le \log\|\mathcal T\|_{\rm F}-\tfrac12\mathcal H(\mu)\\
 &\le \log\|\mathcal T\|_{\rm F}
                    -\tfrac12\max(\mathcal H(w),\mathcal H(v)).
\end{aligned}
\tag{29}
$$

In particular the concentration requirements in (29) can be prescribed before choosing the prime. For integral data, $B_p=0$ precisely on the projection of (26) formed after reduction modulo $p$, discarding zero summands and padding the resulting lists by zeros. If the reduced array is zero this locus is empty.

The polytope and piecewise linear assertions follow by projecting the finite system of rational inequalities, also projecting the epigraph of (27). Its lower boundary is the maximum of finitely many affine functions on the domain. Compactness of the feasible witnesses follows from the total mass constraint. The zero-cost claim follows because every cost is nonnegative for integral data and a zero minor cost means independence in reduction. Each selected column on either side has the same positive label load on the other side.

### 5.2. Splitting the scalar costs gives the upper bound

A matrix at distance $\alpha$ with elementary divisor valuations $u_1\le\cdots\le u_r$ has value $\alpha\log\sum_j e^{-u_j/\alpha}$. Indeed invertible integral row and column operations with integral inverses preserve the value, and diagonalization leaves a direct sum of scalars. For a finite matrix one can pivot at an entry of smallest valuation and clear the rest of its row and column integrally. Iteration proves diagonalization, also for negative exponents. The least valuation among the nonzero minors of size $j$ is $\sum_{l\le j}u_l$, by invariance of this minimum under such operations and Cauchy–Binet.

Split $\nu(c_i)=l_i+m_i$ and scale the columns on the two sides by factors of these valuations whose product is $c_i$. Initially use valuations in the value group. Supply the two matrices as separate tensors on the adjacent pairs of sites. At the center send equal labels to $[i]$ and unequal labels to zero. This integral map produces (25).

The first matrix value is the maximum over the first list of weights in (26), requiring only $\sum |S|x_S=1$, of

$$
 \alpha\mathcal H(w)-
 \sum_S x_S\left(\lambda\log p\,a_p(S)+\sum_{i\in S}l_i\right).
\tag{30}
$$

Indeed, at fixed $w$ the total weight on sets of size $j$ is $w_j-w_{j+1}$ with $w_{r+1}=0$. Put all of it on a cheapest set of this size. The cost becomes $\sum_j w_j u_j$. The log-sum formula for entropy gives the stated maximum, since the optimal probabilities proportional to $e^{-u_j/\alpha}$ are already decreasing. The same formula holds for the second matrix.

Take the infimum of the sum over splits. Continuity and density of the value group allow real splits. This infimum enforces equal loads at each label. To see the duality explicitly, take the two compact weight systems independently. Record the difference of their load vectors and a scalar bounded above by the sum of their objectives at $l=0$. These pairs form a closed convex hypograph after projection, by concavity and compactness of the weight systems. The zero difference is possible by using singleton sets. Separate any point at zero difference strictly above its highest feasible value. The separating coefficient on the scalar must be positive by downward closure and feasibility at zero. After normalization the remaining coefficients are the multipliers $l_i$, with sign chosen for the difference. This proves equality with the infimum over splits. It proves the upper bound in (28).

### 5.3. A determinant at every size

For the lower bound fix rational feasible weights in (26). Denote by $C$ the cost (27) multiplied by $\lambda\log p$, and put

$$
 V=\alpha\mathcal H(w)+\delta\mathcal H(v)-C,\qquad W=\alpha+\delta .
$$

Take $M$ a multiple of a common denominator $D$ of all weights. Supply an auxiliary diagonal between the first two sites, indexed by $h=1,\ldots,M$, with valuations within $M^{-2}$ of $\alpha\log h$. Supply another between the last two sites with valuations within $M^{-2}$ of $\delta\log k$, $1\le k\le M$. Write the diagonal entries as $p_h',q_k'$. Their total value is at most $W\log H_M+2M^{-2}$, where $H_M=\sum_{h\le M}1/h$.

Contract the three central indices with integral coefficients $\xi_{ihk}$. The resulting matrix at the two extremes is

$$
 Z=\sum_{i,h,k} c_i p'_h q'_k \xi_{ihk}
            ([h]\otimes a_i)([k]\otimes b_i)^{\mathsf T}.
\tag{31}
$$

Consider any $N\le M$ divisible by $D$. Give the first side $N x_S$ slots of type $S$, numbering slots in nonincreasing order of set size. There are $Nw_1\le M$ slots and $N$ individual column occurrences. In each slot select the rows of a minor attaining $a_p(S)$. Do the same on the other side with $N y_U$. Each label occurs $N\mu_i$ times on each side. Match its occurrences in any bijection. This gives $N$ distinct triples $(i,h,k)$ since each label occurs at most once in a given slot.

In the $N$-minor on the chosen block rows and columns, the coefficient of the product of these $N$ variables $\xi_{ihk}$ is, up to sign, the product of the selected left and right minors and the corresponding scalars $c_i p'_h q'_k$. Indeed (31) factors through a diagonal indexed by triples. In Cauchy–Binet this monomial specifies one subset of triples. The two determinants factor by slots after reordering. This proves nonvanishing even when real or local cancellation between other terms is possible.

One choice of integral coefficients works at **all** these sizes. Divide each selected minor polynomial by a coefficient of minimum valuation. Its reduction is nonzero. The product of the finitely many reductions is nonzero over the infinite residue field of the algebraic closure. Evaluate where this product does not vanish and lift the entries integrally. The valuation of each minor is then its minimum coefficient valuation, at most the cost of the particular monomial just constructed.

Let $d_j'$ be the increasing elementary divisor valuations of this single matrix $Z$. It has rank at least $M$. Exactly the first $Nw_j$ slots have size at least $j$ on the left. Counting the auxiliary costs once for every occurrence gives

$$
\begin{aligned}
 \sum_{j\le N}d_j'
 &\le NC+\alpha\sum_j\log((Nw_j)!)
             +\delta\sum_j\log((Nv_j)!)+2N/M^2\\
 &\le W\log(N!)-NV+O(\log(N+1)).
\end{aligned}
\tag{32}
$$

The second inequality is Stirling's estimate with fixed lists and $0!=1$. The constant is independent of $M$. The partial sums on the left are convex in $N$. Interpolate between successive multiples of $D$, including zero, to obtain the same upper bound for every $1\le N\le M$, changing the constant by an amount depending on $D$. Indeed the variation of the comparison sequence on each such interval is $O_D((W+|V|)\log(N+1))$ with the data fixed.

Put $e_j'=d_j'-W\log j+V$. The upper bound on its partial sums in (32) implies $\sum_{j\le M}e_j'/j\le O(1)$ by summation by parts, since $\sum_{j\ge1}\log(j+1)/j^2<\infty$. Using $e^{-z}\ge 1-z$,

$$
 \exp(\Pi(Z)/W)
 \ \ge\ \sum_{j\le M} e^{-d'_j/W}
 \ \ge\ e^{V/W}\big(H_M-O(1)\big).
\tag{33}
$$

Subtract the cost of the two auxiliary diagonals and let $M$ tend to infinity. The contraction was integral, so $\Pi(\mathcal T)\ge V$. Rational points are dense in the feasible polytope, and the objective is continuous. This finishes (28).

### 5.4. The simultaneous bound and an example

Test the same witness of (26) at each prime. Only finitely many primes divide any of the finitely many nonzero integer entries, coefficients and minors. For an independent set choose any nonzero maximal column minor. Its log absolute value bounds the sum over primes of the minimum orders times $\log p$. By Hadamard it is at most the sum of the log column norms. This gives the first line of (29). Put $r_i'=|c_i|^2\|a_i\|^2\|b_i\|^2/\|\mathcal T\|_{\rm F}^2$. These sum to one because of the distinct middle labels. The slack in the next inequality is half the relative entropy of $\mu$ with respect to $r'$. Finally the load on any $j$ labels is at most $\sum_S x_S\min(j,|S|)=\sum_{l\le j}w_l$, and likewise for $v$. Thus $\mu$ is majorized by each list after padding, so its entropy is at least as large. This proves (29). $\square$

Consider six central labels, one for each nonzero cell of the following array. The endpoint vectors are the row and column basis vectors. The cells give the coefficients.

$$
 \begin{pmatrix}1&0&0\\1&0&p\\1&1&1\end{pmatrix}.
$$

Both endpoint ranks are three even modulo $p$. With both probability lists uniform, (26) forces uniform row and column loads. The first two rows must send at least $1/3$ through the cell of cost one because the first column can take only $1/3$. The cells $(1,1),(2,3),(3,2)$ achieve the bound. The exact cost is $1/3$ despite preservation of both ranks.

### 5.5. Applying the formula at the two information scales

Encode each distinct label on an end by $v_r(z)=(1,z,\ldots,z^{r-1})^{\mathsf T}$, using distinct integer codes $z$ modulo a prime large enough for the label sets, and similarly with width $s$ at the other end. Any selection of at most the width in distinct labels has a unit minor by the Vandermonde determinant. Repeated labels are dependent. Use half-unit gaps and unit coefficients with a separate middle label for each retained input.

**Theorem B (retaining a fraction of the inputs).** Fix $0<\alpha_0<1$. Encode the clock and correction observations of Theorem A as above, in either the full or shortened versions. Let $W_{r,s}$ be the minimum of $\exp\Pi$ over sets of at least $\alpha_0|\mathcal X_m|$ inputs. Equivalently use the exponential of the elementary maximum (28). Then

$$
 W_{r,s}\asymp_{\alpha_0}
       \sqrt{\min(r,\sqrt m)\,\min(s,2^m/\sqrt m)}.
\tag{34}
$$

For $r\le c_{\alpha_0}\sqrt m$ and $s\le c_{\alpha_0}2^m/\sqrt m$, **every** set of the indicated size attains $\sqrt{rs}$ exactly.

**Proof.** Call the two scales $D_1,D_2$. By (24) there is a common event of probability greater than $\max(\alpha_0,1-\alpha_0/2)$ on which each marginal atom has full probability between $c/D_i$ and $C/D_i$, with constants depending only on $\alpha_0$. Keeping this event proves the upper bound because each label list there has length at most $D_i/c$ and the cut ranks cannot exceed the vector widths.

Every allowed set meets the event in probability at least $\alpha_0/2$. Let $\mu$ be uniform on this intersection, extended by zero. Each category on side $i$ has mass at most $2C/(\alpha_0 D_i)$. On the first side take $k=\min(r,\max(1,\lfloor \alpha_0 D_1/(2C)\rfloor))$. The category masses multiplied by $k$ lie in $[0,1]$ and sum to $k$. They are a convex combination of the indicators of $k$ distinct categories. Indeed a vertex of this box slice cannot have two fractional entries, by perturbing them in opposite directions, and the sum is integral.

Sample such a set and in each chosen category sample one input according to the conditional $\mu$. Divide the resulting subset probabilities by $k$. The label loads are exactly $\mu$ and the list $w$ is uniform on $k$ entries, padded by zeros. Do this independently on the other side with the corresponding truncated width. All selected minor costs vanish. Equation (28) proves the lower bound and exact saturation. $\square$

## 6. Measuring a table at different ranks

We now record just a nonzero cell of a matrix at the center. We keep all the column labels and compress the row labels. Predecessor tables in the shortcut clock have been studied through signed transport and moving profiles [11] and [12]. Here each column will represent an ordinary starting interval. Two elementary forms of the answer will give matching upper and lower bounds.

### 6.1. Covering and allocating

For a finite matrix $B$ and positive integer $r$ define its capacity $F_r$ by

$$
 \begin{aligned}
 \|u\|_{[r]}^2&=\text{sum of the largest }\min(r,\#u)\text{ entries of }(|u_i|^2)_i,\\
 F_r(B)&=\min_{u,v\ge0}\{\|u\|_{[r]}\|v\|_2:
                                      |B_{ij}|\le u_i v_j\}.
 \end{aligned}
\tag{35}
$$

Write $F_\infty$ if all rows are allowed. The following formulas use just real numbers. The first follows by setting $v_j^2=s_j$ with normalized sum and choosing the smallest admissible row entries. Unused columns may be removed or treated by a limit.

$$
 F_r(B)^2=\inf_{s_j>0,\ \sum s_j=1}
       \ \sum_{\text{largest }r\text{ rows }i}
                         \max_j |B_{ij}|^2/s_j .
\tag{36}
$$

In particular $F_1(B)^2=\sum_j\max_i |B_{ij}|^2$. The minimum in (35) is attained by compactness after removing zero columns and normalizing. The value at the zero matrix is zero.

The same value is obtained by allocating at most one unit per row and at most $r$ units in total.

$$
 \begin{aligned}
 F_r(B)&=\max_q\sum_j\sqrt{\sum_i q_{ij}|B_{ij}|^2},\\
 &\quad q_{ij}\ge0,\qquad \sum_j q_{ij}\le1,\qquad \sum_{ij}q_{ij}\le r .
 \end{aligned}
\tag{37}
$$

For any allocation, Cauchy–Schwarz using $s$ bounds its square by (36). Conversely at an optimal allocation every used column has $D_j=\sum_i q_{ij}|B_{ij}|^2>0$, since mixing in mass on a missing column gains order $\sqrt\epsilon$ and loses $O(\epsilon)$. Differentiate toward other allocations. This same allocation maximizes the linear objective with coefficients $|B_{ij}|^2/\sqrt{D_j}$. A linear maximizer can assign one unit each to the best $r$ rows at their best columns. Consequently with $s_j=\sqrt{D_j}/\sum_l\sqrt{D_l}$ the two bounds agree.

The function $F_r$ is a norm. In each of two nonzero covers make the two norms equal by rescaling. For a sum of matrices use the square roots of the sums of the squared covering entries, on each side separately. Cauchy–Schwarz gives the entrywise cover and taking the largest $r$ squared entries costs at most the sum of the two respective costs. Homogeneity and definiteness follow from (35).

For a tensor realization take a separate middle label for every nonzero cell, the row code of width $r$ from Section 5.5 and the ordinary column basis. Use gaps $1/2,1/2$ and choose scalars of valuation $-\log|B_{ij}|$. With these costs $\exp\Pi=F_r(B)$. Indeed the split formula of Section 5.2 is exact by Theorem 5.1. If the split exponents are $l_{ij},m_{ij}$, the first matrix has as its exponential sizes the largest $r$ of the row maxima of $e^{-l_{ij}}$, or all if fewer. The unit Vandermonde minors give every required partial sum of the ordered exponents. On the second side take the column maxima of $e^{-m_{ij}}$. Their product covers $|B|$. Conversely, given a cover, assigning $e^{-l_{ij}}=u_i$ and $e^{-m_{ij}}=|B_{ij}|/u_i$ costs at most the cover.

Arbitrary real costs here mean uniform approximation on each finite support, for instance by valuations of rational powers of the chosen prime. An error $\epsilon$ in the exponents changes the nonzero value by a factor between $e^{-\epsilon}$ and $e^\epsilon$ by monotonicity. The integer counts below are used for their real magnitudes. A separate choice of scalar encodes each magnitude. In particular taking the $p$-adic valuation of an integer count itself would be a different measurement.

### 6.2. Observations on ordinary inputs

Fix a closed interval $I=[u_0,u_1]\subset(0,\beta)$ of positive length. At odd depth $n$, use the columns $R\in\mathbb Z$ with $R/n\in I$. Write

$$
 L=\log(u_1/u_0),\qquad L_n=\sum_{R/n\in I}1/R\longrightarrow L .
\tag{38}
$$

Fix a positive modulus $q$ and a nonnegative compactly supported function $w$ on $\mathbb R$, continuous or piecewise continuous with finitely many pieces and finite one-sided limits. Each odd input $x$ contributes

$$
 \frac1x\,w(\log_2 x-R)
\tag{39}
$$

to one row in column $R$. Denote the resulting table by $V_n$ and use $B_n(i,R)=V_n(i,R)/\sqrt R$ in (35). Every table is finite. Two choices of rows will be used.

- **Endpoint.** Record $(S^n x,(E_n(x)-R)\bmod q)$.
- **Minimum.** Compute $A,J$ through $2n$ odd steps. If $J\le n$, record $(A,J,(E_J(x)-R)\bmod q)$. Otherwise use one extra row shared by all these late minima.

The residue is always represented in $\{0,\ldots,q-1\}$. At $q=1$ the division clock need not be read. The long observation in the second rule gives a way to see whether an early candidate minimum persists. Both rules can be used without knowing any ultimate orbit.

For example, write

$$
 w_0(t)=2^t\mathbf1_{[0,1)}(t).
\tag{40}
$$

This puts the ordinary count of starts in $[2^R,2^{R+1})$ divided by $2^R$ in each cell, with column sum $1/2$ for $R\ge1$. More generally $w(t)=2^t f(2^t)$ with $f$ a rational step function on positive rational intervals bounded away from zero requires only ordinary counts in translated scales and rational linear combinations. Nonnegative such functions approximate every nonnegative continuous compactly supported probe uniformly with support in a fixed compact interval.

At times we multiply (39) in the endpoint table by

$$
 M_n(x)=1+\sum_{a\in F} c_a\,\mathbf1_{\{\exists j\le n:S^j x=a\}},
                    \qquad c_a\ge0,
\tag{41}
$$

where $F$ is a finite set of odd units. These are additional observations, one bit per target. All statements use unmarked inputs unless indicated.

### 6.3. One finite calculation

For (40), $q=1$, $I=[1/8,1/4]$ and $n=64$, the endpoint table has $393$ rows, nine columns and $813$ positive cells. The entire rank curve has rational **squares**. Here is a certificate which happens to work at every rank for this table.

Put $D_R=B_n(1,R)^2$, $Z=\sum_R D_R$, and $u_y=\max_R B_n(y,R)^2/D_R$. The first row is strictly largest at each column. Let $S$ be the $r-1$ other rows with the largest $u_y$, and $c=1+\sum_{y\in S}u_y$. Using $s_R=D_R/Z$ gives $F_r^2\le Zc$. For each $y\in S$ allocate one unit at a maximizing column, choosing the last in a tie. Let $a_R$ be the sum of the $u_y$ so assigned to $R$. On row 1 allocate $cD_R/Z-a_R$. These numbers sum to one. In this example every one exceeds $0.0622$, verified using fractions. The square-root terms of (37) become $D_R\sqrt{c/Z}$. Thus $F_r^2=Zc$ exactly.

![Exact gain in squared capacity over rank one at each of the 393 row dimensions, with rank displayed on a logarithmic axis.](supplement/rank.png)

**Figure 2.** The squared value increases from $0.180379164707\ldots$ to $0.180542897432\ldots$. The vertical scale shows the gain over rank one. The data concern one finite table. No non-root component is inferred from this gain.

Row 5 has the second largest ratio, $u_5=(399/27951)^2=361/1771561$. The table follows the ratio ordering. Gain is measured relative to the increase from rank one to 393.

| Allowed rank | Last included site | Squared value | Gain captured |
|---:|---:|---:|---:|
| 1 | 1 | 0.1803791647 | 0.000% |
| 2 | 5 | 0.1804159215 | 22.449% |
| 4 | 23 | 0.1804499686 | 43.244% |
| 8 | 577 | 0.1804941180 | 70.208% |
| 16 | 1,079 | 0.1805282185 | 91.035% |
| 64 | 173 | 0.1805421790 | 99.561% |
| 393 | 13,202,189 | 0.1805428974 | 100.000% |

## 7. A law at the minimum

Write $\mathcal M=\{a\in\mathcal O:S^j a\ge a\ \text{for every }j\ge0\}$. The first entrance into $\mathcal M$ is exactly the first occurrence of the global minimum. Indeed that minimum belongs to $\mathcal M$, whereas any preceding larger value has a smaller successor somewhere on the path.

### 7.1. Stopping the signed expansion

For a small fixed $\xi>0$ the set

$$
 \mathcal P=\{a\in\mathcal O:S^j a\ge a
                      \text{ for }1\le j\le\lfloor\xi\log_2 a\rfloor\}
\tag{42}
$$

has $O(Y^{1-\eta_1})$ sites in $[Y,2Y)$ for some $\eta_1>0$. Use the good block from Section 3.3 at a small fixed fraction of the binary length, small enough to fit the indicated deadline. A fixed finite set may be added to $\mathcal P$. We work uniformly with any stopping set $\mathcal B\subseteq\mathcal P$. This includes $\mathcal M$ and the individual targets used for marks.

Let $P_b$ be $Q_b$ from Section 3.1 with departures from $\mathcal B$ killed. Let $F$ add a geometric gap to the clock, leaving the site unchanged. They commute. Start with $v=\sum_{x\in\mathcal O}x^{-1}\delta_{x,0}$. At depth $j$ the cell at $(y,t)$ of $P_b^jv$ sums $D_j(x)^b/x$ over starts with the indicated endpoint and clocks and no strictly earlier visit to $\mathcal B$. At $y\in\mathcal B$ this is a first arrival. The identity

$$
 P_b^j v=F^j v+
       \sum_{l=0}^{j-1}F^{j-1-l}P_b^l(P_b-F)v
\tag{43}
$$

is valid cell by cell, since bounded total time allows only finitely many inverse words. We adapt [5, Sections 4 and 11.4] to stopping sets with many possible targets.

The three contributions to $(P_b-F)v$ are given in (44).

$$
\begin{aligned}
 &\frac{2^{-e}}{z}\big(3\mathbf1_{2^e z\equiv1\bmod3}-1\big)
                        &&\text{at }(z,e),\quad e\ge1,\\
 &\frac{d(x)^b-d(x)}x &&\text{at }(Sx,e(x)),\\
 &-\frac{d(x)^b}x &&\text{at }(Sx,e(x)),\quad x\in\mathcal B .
\end{aligned}
\tag{44}
$$

This uses $d(x)/x=3/(2^{e(x)}Sx)$. The second part is $O_b(x^{-2})$. For the third, (42) gives summability even with any fixed logarithmic power.

Split the first part by $e$ and $2^v\le z<2^{v+1}$, using $v$ here as an octave index. At that scale transport through $r=\lfloor c_1 v\rfloor$ steps by $P_b$, recording separately every first hit at $i<r$. Keep the survivors and hits at $r$ as well. The resulting list for this block has total absolute mass

$$
 \ll_{b,B} 2^{-e}(1+v)^{-B}\qquad(B>0).
\tag{45}
$$

To see this, compare with unrestricted transport in (12). The mass removed or recorded before the cutoff is bounded even using absolute input weights. Choose budget $H_0=\lfloor c_2 v\rfloor$ with $c_2$ sufficiently small compared with $\eta_1$ and $c_1$ much smaller than $c_2$. Paths exceeding the budget are exponentially rare by (10). At most $2^{H_0}$ shorter lists lead to any one site, including the empty list. All such sites are below $2^{v+1+H_0}$ and the number in the stopping set is $O(2^{(1-\eta_1)(v+1+H_0)})$. Multiplication by $O(2^{-e-v})$ gives the required exponential saving. This also bounds the change at the cutoff since transport is contractive in absolute mass.

Record each resulting atom as $(c,z,\sigma,l)$, with signed coefficient $c$, current site $z$, clock $\sigma$, and depth $l$, including the initial step in (44). For the last two parts of (44) take $l=1$ immediately. For the initial term $F^jv$ at each stopped site include a special atom $(1/z,z,0,0)$ for $z\in\mathcal B$. Then

$$
 \sum |c|(1+\log_2 z+\sigma+l)^B<\infty\qquad (B\ge0).
\tag{46}
$$

In fact, for $i$ steps after a starting site $u$ one has $E_i(u)+\log_2 S^i u\le 2i+\log_2 u$ by (1) and $d\ge3/4$. This bounds the additional factors in (45) by powers of $1+v+e$. The proof gives uniform truncation by the original blocks and by initial inputs in the two summable corrections and the special atoms.

For stopped cells the list is exact. If the orbit of $z$ first hits $\mathcal B$ at $a=S^i z$, including $i=0$, this atom contributes at $a$, depth $j$ and total time $t$ the quantity

$$
 c D_i(z)^b\,\pi_k(t-\sigma-E_i(z)),\qquad k=j-l-i\ge0.
\tag{47}
$$

Atoms never hitting the set contribute zero. Indeed the powers before the cutoff in (43) were entered at any actual earlier hits. The remaining powers start from the transported block, with departures from hits killed. This accounts for every stopped term exactly once. An atom can contribute for many $j$ through different free lengths $k$. We use (47) at stopped sites only.

### 7.2. Identifying coefficients by ordinary averages

For any subset of the stopping set define $f(x)$ to be $D_\tau(x)^b$ if the first hit at $\tau$ is in that subset, zero otherwise, including no hit. Off $\mathcal B$ we have $f(x)=d(x)^b f(Sx)$. The functional equation also holds when the orbit never hits the stopping set, since then both sides vanish. Pairing with $f$ in each block of (44), ignoring times, is unchanged by taking the cutoff with early hits retained. The first signed term therefore converges by complete octaves and a last partial octave, using (45) also for partial intervals. Summing $2^{-e}$ over $e$ produces $h-1$. Together the other terms and the special atoms give exactly the second sum in (13) in the limit. More explicitly the input-indexed numerator is

$$
 (d(x)^b-d(x)) f(Sx)
     +\mathbf1_{x\in\mathcal B}\big(f(x)-d(x)^b f(Sx)\big)
       =f(x)-d(x)f(Sx).
$$

Consequently $B_f(X)\to A_f=\sum c f(z)$ over the atoms in (46). In particular $A_f$ is the sum of the coefficients $cD_i(z)^b$ in (47) for the selected destinations.

We include the normalization argument so that the type of density is explicit. The bound (12) with early hits retained gives cancellation against any mean-zero ternary function on subintervals of large octaves, as in (45). Apply (14) and replace $3\mathbf1$ by one, first for each fixed $e$ and then in the geometric sum, using the absolute harmonic bound $O(1+e)$. The unit change inside the second endpoint costs $o(1)$ for fixed $e$. The argument yielding (17) now gives

$$
 G(t)-\tfrac12G(t-\log2)-\tfrac12G(t+\log(3/2))
                      \longrightarrow A_f/2 .
\tag{48}
$$

As in [5, Section 5], for any $t_j\to\infty$ the translates $G(t_j+u)-G(t_j)$ admit a locally uniformly convergent subsequence with a Lipschitz limit $g$ and $g(0)=0$. Indeed the reciprocal mass on bounded translated intervals is bounded by a constant times their log length plus an error tending uniformly to zero. Use diagonal extraction on rational meshes. Each fixed difference $g(u+v)-g(u)$ is bounded and satisfies the homogeneous averaging equation from (48). Iterating $N$ times gives shifts $-N\log 2+X_N\log 3$ with $X_N$ binomial of parameters $N,1/2$. The sum of absolute differences between the binomial masses and their unit translate equals twice the largest mass, tending to zero. Each difference therefore has period $\log3$ and, by the equation, also $\log2$. Irrationality gives constancy. Hence $g$ is linear, with slope $A_f/(2K)$ by (48).

The slope is independent of the subsequence. Integrating the translated reciprocal measures on $[-R,0]$ against $e^u$ and bounding the rest by $O(e^{-R})$ gives

$$
 \lim_{X\to\infty}\frac2X\sum_{x\in\mathcal O,\ x\le X}f(x)
                 =A_f/K .
\tag{49}
$$

This proves the ordinary mean, also on dyadic octaves by subtraction.

Use $\mathcal B=\mathcal M$. The first hit occurs for every input, with distinct departures. The moments from (49) determine a finite measure $\eta_a$ of the global loss $\ell_J$ on each minimum label $a$, of mass the relative density of that minimum. Indeed polynomials in $2^{-\ell}$ are uniformly dense in continuous functions on $[0,B_0]$. Existence follows by compactness of the finite sample measures and uniqueness of every subsequential limit. At $b=0$ summing over all labels is legitimate by (46), and the masses sum to one. Thus the joint limiting law of $(A,\ell_J)$ exists, including the discrete label. The same argument for $\mathcal B=\{a\}$ defines the first-visit loss measure $\nu_a$ of all starts ever visiting that target, with mass $d_a$. We use distinct notation because a visit need not be a minimum.

### 7.3. Components and support

Two orbits meeting at any two times belong to one component. Each component contains a cycle or has a common escaping tail in the sense that every orbit eventually joins the forward path from any fixed member. In the latter case every trajectory has distinct sites and tends to infinity. Taking the odd part gives the same meeting relation as for positive shortcut trajectories. Write $\pi_C$ for the sum of the minimum masses in component $C$. These are its ordinary densities by (49). Following [5] and [19], on escaping components it is useful to record the loss to infinity. Here its measure is explicitly

$$
 \mu_C=\sum_{a\in C}\tau_{\ell_\infty(a)}\eta_a ,
 \qquad \tau_b\eta(E)=\eta(E-b).
\tag{50}
$$

Indeed after the minimum the future depends only on that minimum. Absolute summability of the masses justifies the sum. This measure has mass $\pi_C$ and support in $[0,B_0]$ by (11).

We will need the left endpoint of each nonzero loss law. At a unit $a$ choose an arbitrarily large unit predecessor $z=(2^e a-1)/3$ outside the forward paths of all starts at most $M$. Infinitely many such unit predecessors exist before the exclusion because $2$ generates the units modulo nine. Each forward path contains at most two such predecessors. The edge on its first arrival at $a$ can be different from the incoming cycle edge used on every later turn. Thus the finite exclusion is harmless.

Take $M>a$. Every visitor to $z$ avoids all sites at most $M$ up to and including that visit. Its next site is $a$. By (11) the loss up to $a$ is $O(M^{-\eta})$, and the visiting set has positive density by [8] and (49). Thus $\inf\operatorname{supp}\nu_a=0$. If $a\in\mathcal M$, these starts have minimum $a$, proving the same statement and positivity for $\eta_a$. A nonunit cannot occur as an odd image, so its minimum mass is zero. Every component has at least one positive-mass minimum label which is a unit. Take the minimum along the orbit from any odd successor. For an escaping $C$ take $a$ so far along a ray that $a$ and all its successors exceed $M$, and exclude the paths from starts at most $M$ as before. The path from each such visitor to infinity stays above $M$. This gives $\inf\operatorname{supp}\mu_C=0$ as well.

### 7.4. Sharp information in the limiting distribution

**Theorem 7.1.** In the joint law of the global minimum $A$ and its loss $\ell$, let $Z_m$ consist of $A$ and the index of the dyadic cell of $\ell$ of length $2^{-m}$. One may also keep just the cell. For every fixed $p\ge1$,

$$
 \big\|\mathcal I(Z_m)-(m-\tfrac12\log_2 m)\big\|_p=O_p(1).
\tag{51}
$$

The same conclusion holds upon conditioning on any fixed minimum of positive mass. The smallest number of cells carrying a fixed fraction in $(0,1)$ of the probability is comparable to $2^m/\sqrt m$. Constants may depend on the fraction and conditioning. Replacing the loss by its product $2^{-\ell}$ gives the same conclusions.

The order of limits here differs from Theorem A. For each fixed resolution we first sample from arbitrarily large octaves. We prove the needed uniform estimates.

**Heavy cells.** Let $s_0\le s\le c_0\sqrt m$. Any family of at most $2^{m-5s}/\sqrt m$ real intervals of length at most $C_0 2^{-m}$ has total loss probability $O_{B,C_0}(s^{-B})$ for every $B>0$. Indeed, from a higher octave, the first landing $y\le2^m$ has preceding loss $0\le l\le C s2^{-m}$ and $y\ge2^{m-s}$ except with the indicated probability by Section 3.3. Continue to $z\le2^s$ with clocks $k,t$ as in (18). The final minimum is attained from $z$ onward. Its loss from $z$ is a fixed function $g(z)$. Thus

$$
 \ell=l+t-\gamma k+\log_2 z-\log_2 y+g(z).
\tag{52}
$$

For each $z,k,t$ and interval there are $O_{C_0}(s)$ possible integers $y$, because the allowed log length is $O_{C_0}(s2^{-m})$. The number of candidate landing sites is at most

$$
 C_{C_0}\frac{2^{m-5s}}{\sqrt m}\,2^s(s\sqrt m)s^2
                    \le 2^{m-s}
$$

for sufficiently large $s$. Section 3.3 bounds their probability. This count does not require a bound on the remaining time from $z$ to the minimum. Slight open enlargements of the intervals pass the upper bound to the weak limit. The estimate also applies to a collection of labeled cells by dropping the labels. In particular the mass of cells heavier than $2^{-m+5s}\sqrt m$ satisfies this bound.

**Light cells.** Put $h=\lfloor m/2\rfloor$. At the first landing $y\le2^h$ the loss already incurred is at most $C h2^{-h}$ outside probability $O_B(h^{-B})$. Also $y\ge 2^{h-h/8}$ and (20) holds with the same quality of error. Apply Section 3.3 to its exceptional set, using a sufficiently small fixed multiple of $h$ as the parameter. The global minimum is at most $2^s$ outside probability $O_B(s^{-B})$ by the first-landing result at that floor. It therefore occurs after this block. The cuts in Section 4.2 again have at least $r$ steps remaining. Use (22) and the grid of mesh $2^{-m}$, which is finer than the lower bound $c2^{-h}$ on the lengths of the selected intervals. As in Section 4.4, at most $C 2^{2s}2^m/\sqrt m$ labeled product cells cover all but $O_B(s^{-B})$ of the mass. These covers are independent of the input octave. Use closed cells to pass the lower bound on covered mass to the weak limit. The change from products to losses on $[d_0,1]$ is bi-Lipschitz and costs a bounded factor in the number of cells, allowing also for boundary conventions.

These two estimates give (24) with $D=2^m/\sqrt m$. To extend the tail bound beyond $c_0\sqrt m$ up to a fixed multiple of $m$, use monotonicity with increased exponents. For deviations $v>2m$ toward very light cells, the labels $A>2^{\lfloor v/2\rfloor}$ have probability $O_B(v^{-B})$ by Section 3.3 and the existence of their distribution. The remaining labels use $O(2^{m+v/2})$ cells, so those of mass below $2^{-m-v}\sqrt m$ have total mass $O(2^{-v/2}\sqrt m)$. Heavy deviations this large are impossible. This proves (51). Dropping the labels preserves both cover arguments. Restricting to one positive-mass label and dividing by its mass changes only the constants. The assertion on the number of cells follows by fixing a sufficiently high quantile of the two information tails. $\square$

In particular the limiting loss measures are nonatomic. The estimates establish bounded fluctuations of log probabilities. They do not give the same control on positive powers of the density at scale $2^{-m}$, which can respond to very rare heavy cells.

## 8. From input intervals to rows

In this section $V_n$ is the unscaled table of Section 6. The point of the row approximation is that it must survive a maximum over the columns. Convergence at each fixed column separately would leave open whether different columns have errors in different rows.

### 8.1. The approximating arrays

For a measure $\zeta$ on $[0,B_0]$ put

$$
 f_\zeta(z)=\int\sum_{l\in\mathbb Z} w(z+ql-t)\,d\zeta(t),\qquad
 G_R(k)=\frac{\exp(-(\beta k-R)^2/(4R/\beta))}
                     {\sqrt{4\pi R/\beta}} .
\tag{53}
$$

The function $f_\zeta$ is periodic of period $q$. All measures used below are finite. We first treat continuous $w$.

For the **minimum table** the approximating array has, for each positive-mass minimum $a$, the rows

$$
 (a,k,d):\quad K G_R(k)\, f_{\eta_a}(\log_2 a-\gamma k+d)
                 \quad(0\le k\le n,\ 0\le d<q).
\tag{54}
$$

Indices $d$ are integers. The extra row for late minima has approximating value zero.

For the **endpoint table** choose one fixed ray $y_i=S^i y_0$ in each escaping component. Its approximating rows are

$$
 (y_i,d):\quad K G_R(n-i)\,
          f_{\mu_C}(\log_2 y_i-\gamma n+d)\qquad (0\le i\le n).
\tag{55}
$$

Other escaping rows are assigned zero. For each cyclic component $C$, write $h_C$ for the primitive odd period and $b_C$ for the total divisions in that period. Give each of its $h_C q$ cycle rows the constant entry

$$
 c_C=\frac{K\pi_C}{\beta q h_C}\int_{\mathbb R} w .
\tag{56}
$$

Other rows in that component are zero. This includes the cycle at 1.

With marks (41), in (55) and (56) make the replacements

$$
 \mu_C\mapsto\mu_C+\sum_{a\in F\cap C}c_a\,\tau_{\ell_\infty(a)}\nu_a,
 \qquad
 \pi_C\mapsto\pi_C+\sum_{a\in F\cap C}c_a d_a ,
\tag{57}
$$

respectively. The $c_a$ of (41) are mark weights. The measures $\nu_a$ for escaping targets are nonatomic since the distribution of loss to infinity on the visiting subset is their translate, dominated by $\mu_C$. The latter is nonatomic by (50) and Theorem 7.1.

**Proposition 8.1.** Let $V_n^*$ denote the appropriate array (54) or (55)–(57). Extend the row sets by zeros as necessary. Then

$$
 \max_R\sum_i|V_n(i,R)-V_n^*(i,R)|
 +\left(\sum_i\max_R |V_n(i,R)-V_n^*(i,R)|^2\right)^{1/2}
                \longrightarrow 0.
\tag{58}
$$

In particular the values of $F_r$ after division of column $R$ by $\sqrt R$ differ by $o(1)$ uniformly in $r$. In (35) one may simply take $v_R=1/\sqrt R$ for the error, at column cost $\sqrt{L_n}$. Countable arrays here and below are evaluated by increasing finite truncations.

### 8.2. Which arrival is used?

For the endpoint table use $\mathcal B=\mathcal M$ in (47) and for now keep only those starts with global minimum time $j\le n$. After arrival at $a$ advance to $S^{n-j}a$ and add $E_{n-j}(a)$ to the time. For a term with one visit mark, stop instead at the singleton $\{a\}$ and make the same continuation. This accounts for the entire marked term exactly. We justify removal of the temporary restriction on the unmarked term in Section 8.5.

For the minimum table use

$$
 \mathcal M_n=\{a:S^i a\ge a\quad
        (1\le i\le\max(n,\lfloor\xi\log_2 a\rfloor))\}.
\tag{59}
$$

These sets are contained in (42) and decrease to $\mathcal M$. On the actual input support through depth $n$, $\log_2 S^j x\le R+O_w(1)+n$, since $Sx\le2x$. Thus the test in (59) uses just $n$ future steps for large $n$. If $J\le n$ is the first minimum time through $2n$, the site at $J$ is the first hit of (59). Each earlier site sees a smaller value within $n$ steps. Conversely, suppose the first hit is $a$ at $j\le n$. No earlier site can be at most $a$. Otherwise the first minimum through $j$ would be such an earlier site, and its next $n$ steps have no smaller value, using the defining property at $j$. This contradicts first arrival. We therefore retain a hit exactly when $S^i a\ge a$ for $1\le i\le 2n-j$. This last test only uses the hit and its depth. The resulting table is precisely the part with $J\le n$.

In all cases the pre-arrival departures are distinct. We must weight a stopped cell of time $t$ and depth $j$ by

$$
 w(z'-\ell_j(x)),\qquad z'=t+\log_2 a-\gamma j-R .
\tag{60}
$$

The variable $z'$ lies in a fixed compact interval wherever this is nonzero, by (11). In particular the stopped-cell expansion can be used with only a bounded number of integer clocks per $a,j,R$.

### 8.3. Uniform estimates for a stopped atom

For a unit atom in (47), on this compact band put $j=l+i+k$. Its geometric clock argument satisfies

$$
 t-\sigma-E_i(z)-2k
   = R-\beta k-\big(\sigma-\gamma l+\log_2 z+\ell_i(z)\big)+z'.
\tag{61}
$$

We use the elementary bounds from [5, (35)–(36)], valid for integer $v$ and $k\ge1$:

$$
\begin{aligned}
 \pi_k(v)&\le C k^{-1/2}
       \exp\big(-c\min((v-2k)^2/k,|v-2k|)\big),\\
 \sqrt k\,\pi_k(2k+\lfloor u\sqrt k\rfloor)
      &\longrightarrow (4\pi)^{-1/2}e^{-u^2/4}
          \quad\text{uniformly for bounded }u .
\end{aligned}
\tag{62}
$$

For the first, split the gaps into two comparable groups. One group must deviate by at least half the total deviation. Use (10) on it and the maximum atom bound $O(k^{-1/2})$ from (7) on the other, treating $k=1$ directly. The second is Stirling's formula.

When $1+\sigma+l+\log_2 z\le c_0 n$ for sufficiently small $c_0$ depending on $I$, the central $k$ in (61) is comparable to $n$. Terms with $k$ less than a sufficiently small positive fraction of $n$ are exponentially small, with the $k=0$ term eventually impossible. Otherwise (62) gives a Gaussian bound of height $O(n^{-1/2})$ and width $O(\sqrt n)$ in $k$, centered where the right side of (61) vanishes up to the bounded $z'$. Thus each column sum is $O(1)$, even counting repetitions. For the row-maximum term in (58) we have the following alternatives.

- When $j$ is retained, or when we advance from $a$ for $n-j$ steps with distinct resulting sites, at most $(n+1)q$ rows occur and each entry is $O(n^{-1/2})$.
- For a cyclic continuation, treat the part before entry as above. In the periodic part of period $h$ each terminal site uses $k$ in a single class modulo $h$. Summing the Gaussian bound at that spacing gives $O(n^{-1/2}+1/h)$ on a row. For $h\ge\sqrt n$ use the preceding $O(n)$ row count. For $h<\sqrt n$ there are only $qh$ rows of size $O(1/h)$.

Both terms of (58) for this one unit atom are bounded by a constant independent of its post-arrival trajectory. The bounds allow deleting any subset of hits at a given $a,j$ and multiplying by bounded functions of $z'$. If the atom size exceeds $c_0n$, the trivial bound using $O(n)$ possible $k$ and boundedly many $t$ per $k$ is polynomial in $n$. Those atoms are negligible in aggregate by (46) with a sufficiently large power. This proves uniform approximation by finite original blocks, followed by finitely many atoms. For (59) every fixed block eventually gives exactly the atoms for $\mathcal M$. Every fixed atom hits $\mathcal M$ in finite time. Its hit is the same for large $n$, and the final persistence test is then automatic. This use of a finite list avoids requiring any uniform bound on time to a minimum.

### 8.4. Calculation on a fixed list

Approximate the function $w(z'+\log_2 D)$ for $d_0\le D\le1$ by Bernstein polynomials in $(D-d_0)/(1-d_0)$ and expand in powers of $D$, writing the result as $\sum_{b=0}^B c_b(z')D^b$. Here we take $d_0<1$ if necessary. The coefficients are continuous with a common compact support. Uniform continuity gives uniform approximation jointly in $D,z'$. Since the Bernstein coefficients are translates of $w$ and the basis sums to one,

$$
 \int c_0=\int w,\qquad \int c_b=0\quad(1\le b\le B).
\tag{63}
$$

The error in the actual table in either norm of (58) is at most the uniform approximation error times a constant. Use the band with exponent zero in Section 8.3 to dominate it. We may therefore work at fixed degree and use (47) for the individual powers.

For a fixed atom the shift in parentheses in (61) is fixed. In $|\beta k-R|\le H\sqrt n$, formula (62) permits replacement of the clock probability by $G_R(k)$ with error $o(n^{-1/2})$ per term, uniformly in $R$ for fixed $H$. Outside the band both Gaussian tails have arbitrarily small sum and arbitrarily small $\sqrt n$ times their maximum by increasing $H$. A fixed integer change of $k$ makes no difference to these estimates. The center $R/\beta$ is a positive fraction of $n$ from either end, so a fixed number of missing end terms is harmless. The resulting errors vanish in both norms for distinct rows, and also after aggregation on a fixed finite cycle by the summed error estimate.

For (54) replace $k$ by $j$. Summing $c_b(z')$ over the desired residue in (60) gives its periodization at $\log_2 a-\gamma j+d$. By (49) the total atom coefficient at $a$ for this power is $K\int 2^{-bt}d\eta_a(t)$. After the polynomial approximation is removed this yields (54).

For an escaping continuation the arrival clock is congruent to $R+d-E_{n-j}(a)$ modulo $q$. At the endpoint $y=S^{n-j}a$ the variable $z'$ is thus congruent modulo $q$ to

$$
 \log_2 y-\gamma n+d-\ell_{n-j}(a).
\tag{64}
$$

In the central band $n-j\to\infty$ uniformly and the last term tends to $\ell_\infty(a)$. The continuation meets the chosen ray after a fixed number of steps and thereafter the indexing differs by a fixed shift. Use the Gaussian shift observation and then (50). We obtain (55), or the translated visit measure of (57) for the marked term.

For a continuation eventually entering a cycle, all terms before that entry are negligible on the fixed list. At a prescribed terminal cycle site, $j$ lies in one residue class modulo $h_C$. When $j$ increases by $h_C$, the quantity

$$
 \log_2 a+d-E_{n-j}(a)-\gamma j
$$

increases by $b_C-\gamma h_C$, irrational even after division by $q$. Thus the periodized coefficient is averaged over its whole circle. In detail, averages of a continuous periodic function over a long irrational rotation tend to its mean uniformly in the first phase. This follows by approximating by trigonometric polynomials and summing each nonconstant geometric series. In the central band divide the progression into blocks of lengths tending to infinity but $o(\sqrt n)$. The Gaussian varies by $o(n^{-1/2})$ on each block, and incomplete blocks cost $o(1)$. Let the band grow after taking the limit. The Gaussian sum in this progression tends to $1/(\beta h_C)$ by a Riemann sum. Hence the limiting multiplier for $c_b$ on each cycle row is $\int c_b/(\beta h_C q)$. By (63) only the zeroth power survives. Its coefficients add up to $K\pi_C$ or $K d_a$ for a single marked target in $C$. This proves (56) and the cyclic part of (57).

### 8.5. Restoration of the full tables

For fixed polynomials, coefficient tails in (49) are absolutely summable by (46). A single ideal array of moving rows divided by its coefficient has bounded norms in (58), by the same Gaussian column sum and $O(n)$ row bound. For cyclic rows the factor $1/h_C$ and the $q h_C$ rows give uniform bounds too. Thus the finite-list calculation passes to the full coefficients. Sending the polynomial error to zero in the ideal arrays is justified by these bounds and finite total mass of the measures. This proves the asserted approximation for the stopped parts.

It remains to control the mass of starts not accounted for by the temporary restrictions. In (54) the column sum tends uniformly to

$$
                 (K/\beta)\int w .
\tag{65}
$$

For a fixed $a$, sum over $d$ and average the continuous periodic factors over $k$ with Gaussian weights as before, this time with increment $-\gamma$. The sum over the residues contributes $q$ times their common mean. The remaining Gaussian sum tends to $1/\beta$. Sum over $a$ using the mass identity. For (55) use

$$
 \log_2 y_i-\gamma n
      =\log_2 y_0-\gamma(n-i)-E_i(y_0)+\ell_i(y_0).
\tag{66}
$$

The integer term permutes the $d$ labels and the last term converges. This gives the same average on the escaping part. The cycle rows give (65) times the total cyclic density. The unmarked input column sum itself tends to $(\log 2)\int w/2$ by ordinary Riemann sums on the odds, equal to (65). Consequently the remaining mass is uniformly $o(1)$.

For the minimum table this mass is placed in a single late row. In the endpoint table the remaining starts first reach $\mathcal M$ after depth $n$. To obtain the second norm of (58) for them, use (43) also at surviving sites at depth $n$. There are no repeated departures. Initial and pre-cut terms are negligible on the band by the following argument. For $F^n v$ the clock is at most $R+\gamma n-\log_2 y+O(1)$, a linear shortfall from $2n$. Only $O(n)$ octaves of $y$ occur. For the first part of (44) at $x\in[2^v,2^{v+1})$, with $i<\lfloor c_1v\rfloor$ transported steps after it, put $k=n-1-i$. The selected argument of $\pi_k$ is

$$
 R+\gamma(k+1)-\log_2 x-e-\ell_i(x)+O(1).
$$

The shortfall from $2k$ is at least $\beta n-R+v+e-2i-O(1)$. Only $v+e=O(n)$ can contribute. Equation (62) now gives exponentially small total error even after summing over columns, since the absolute mass at fixed $v,e$ is $O(2^{-e})$.

For the surviving post-cut terms take (47) before a first hit, at $j=n$ and $0\le i<\tau(z)$. A site occurs at most once along this part of the path. Equation (61) again holds, and (11) bounds the variable term $\ell_i(z)$. Changing the center by a bounded amount in the Gaussian upper bound only changes its constants after weakening the exponent. The $O(n)$ row estimate therefore gives the uniform truncation of Section 8.3. On each fixed atom there are only finitely many such $i$ since every path hits $\mathcal M$. Then $k=n-O(1)$ lies outside the central range. This gives vanishing error in both norms. Only the exponent-zero band estimate is required for this positive remainder.

Finally a piecewise continuous $w$ as specified in Section 6 can be bounded above and below by continuous functions with arbitrarily small integral gap, common bounded support and uniformly bounded heights. The limiting measures in (54) and (55) are nonatomic, and the envelopes can differ substantially only in small neighborhoods of finitely many jumps. For a fixed nonatomic measure the maximum mass of a shrinking interval tends to zero by compactness. Thus the periodized convolutions of the upper and lower bounds converge uniformly to one another for each fixed measure. Sum the tails by the uniform mass bounds. This proves the squeeze in (58), and completes the proof. $\square$

## 9. One rank curve for the two tables

Write $\zeta_i$ for the moving measures in (54) or (55), including any changes (57) for the endpoint table. Their total mass is finite. Form the disjoint union of their phase circles, each $[0,q)$ with measure $dz/\beta$. Put $f_i=f_{\zeta_i}$. Define

$$
 \begin{aligned}
 \mathcal B(t)&=\sup\left\{\sum_i\int_0^q l_i(z)f_i(z)^2\,\frac{dz}{\beta}:
       0\le l_i\le1,\quad\sum_i\int_0^q l_i(z)\,\frac{dz}{\beta}\le t\right\},\\
 A_0&=\frac{\beta K^2}{4\pi},\qquad
 P=\sum_{\text{constant rows}}c_C^2 .
 \end{aligned}
\tag{67}
$$

Selections $l_i$ are measurable, and fractional selection is allowed at a tie. The notation $\mathcal B$ from now on refers to this function. It integrates the largest $t$ units of squared response in the given measure. It is bounded, concave, nondecreasing and Lipschitz, since the responses are bounded and integrable in square. The minimum table has $P=0$. For unmarked endpoints,

$$
 P=\frac{K^2}{\beta^2 q}\left(\int w\right)^2
                           \sum_{C\ {\rm cyclic}}\frac{\pi_C^2}{h_C}.
\tag{68}
$$

This distinguishes the cyclic density $\pi_C$ from the distribution of individual minima within the same component.

**Theorem C (rank curve).** Fix $I,q,w$ and any indicated marks. For $r_n\to\infty$, $r_n/n\to\rho\in[0,\infty]$, the limit of $F_{r_n}(B_n)$ is

$$
 \mathcal F(\rho)=
  \sup_{b,c}\int_I\sqrt{A_0\mathcal B(b(u))+c(u)}\,\frac{du}{u},
 \qquad
 \int_I b(u)\,du\le\rho,\quad
 \int_I c(u)\,\frac{du}{u}\le P .
\tag{69}
$$

The variables $b,c$ are nonnegative measurable functions. At $\rho=\infty$ the constraint on $b$ is dropped. It suffices to use step functions on interval partitions. Truncate first, using bounded convergence for the moving term and monotone convergence for the constant-row term. Next take interval averages in the respective budget measures. The averages converge in $L^1$ as the mesh tends to zero, and Lipschitz continuity of $\mathcal B$ and the square-root inequality give convergence of the objective. The rank constraint uses $du$ and the cycle constraint uses $du/u$. In particular

$$
 \mathcal F(0)^2=LP,\qquad
 \mathcal F(\infty)^2=LP+L^2 A_0\mathcal B(\infty).
\tag{70}
$$

For fixed positive integer $r$, the limiting square is $L$ times the sum of the $r$ largest squared constant entries, padding by zeros. Taking all rows gives the $\rho=\infty$ formula, regardless of how many rows are present. In the unmarked endpoint table with (40), the difference of the two squares in (70) is strictly positive exactly when an orbit escapes.

### 9.1. The row distribution near a column

By (58) we work with the ideal arrays. Begin with finitely many measures and cycles. Write $k$ for the moving row index, using $k=n-i$ in (55). Put $u=R/n$. The squared entry before dividing by $R$ is

$$
 \frac{A_0}{R} f_i(z)^2
        \exp\left(-\frac{(\beta k-R)^2}{2R/\beta}\right).
\tag{71}
$$

Here $i$ indexes the moving measures and the phase $z$ ranges over the $q$ translates in (54) or (55). For any positive-length interval $J\subset I$, sum a continuous test of the phase over $\beta k/n\in J$ and these $q$ translates on each copy. Divide by $n|J|$. The limit per copy is its integral in $dz/\beta$. Indeed the number of $k$ is $n|J|/\beta+O(1)$, and the irrational rotation by $-\gamma$ gives the mean in $dz/q$ on each translate. In (66) the integer permutes the translates and the loss tends to its limit uniformly in the range. The same conclusion holds on blocks of consecutive $k$ of length tending to infinity inside the range, uniformly in a varying starting phase, using normalization by $\beta$ times block length.

The sum of the largest $tn|J|$ values of $f_i^2$ divided by $n|J|$ therefore tends to $\mathcal B(t)$ for the finite list. This assertion includes converging $t$ and an optional fractional last entry. For a quick proof use the identity

$$
 \mathcal B(t)=\min_{0\le v\le \sup f_i^2}
             \left(tv+\sum_i\int_0^q (f_i^2-v)_+\,\frac{dz}{\beta}\right).
\tag{72}
$$

Take the values above the threshold and fill any needed fraction at equality. The analogous finite identity has uniform convergence in $v$ by the Lipschitz bound and a finite mesh. If there are no moving measures take $\mathcal B=0$.

### 9.2. Upper bound

Partition $I$ into finitely many intervals $J$ of positive length, assigning shared endpoints just once. Write $L_J=\int_J du/u$, $a_J=\inf J$, $b_J^+=\sup J$. For an allocation in (37) let $D_R=\sum_i q_{iR}V_n^*(i,R)^2$, with the sum here over rows. The contribution of columns in $J$ is at most

$$
 \left(\sum_{R/n\in J}\frac1R\right)^{1/2}
                       \left(\sum_{R/n\in J} D_R\right)^{1/2}.
\tag{73}
$$

Let $P_J$ be the part of the second sum before the square root contributed by the constant rows. We have $\sum_J P_J\le P$. Let $n|J|\,t_J$ be the total allocation from moving rows to columns in $J$. Thus $\sum |J|t_J\le r_n/n$. With a fixed finite set of measures the $t_J$ are bounded even when $r_n/n$ diverges. Pass to subsequential limits in these finitely many numbers along a subsequence realizing the upper limit.

Outside $|\beta k-R|\le n^{2/3}$ the total from (71) is negligible. The extra strips at the bin boundaries use $O(n^{2/3})$ indices of cost $O(1/n)$ per unit of allocation. Using the unit row bound and (72) on the rest gives at most

$$
 P_J + A_0\frac{|J|}{a_J}\mathcal B(t_J)+o(1)
$$

for the second sum in (73), using limiting allocations. Since $|J|/a_J\le(b_J^+/a_J)L_J$, summing shows an upper bound of $\max_J\sqrt{b_J^+/a_J}$ times the right side of (69). Use the step functions $b=t_J$ and $c=P_J/L_J$. Refine the mesh to remove the factor.

### 9.3. Lower bound

Fix step functions in (69). First use strictly less than the rank budget if $0<\rho<\infty$, by a small scaling. For each $J$ choose continuous functions $l_i$ between zero and one realizing the selection in (67) to arbitrary accuracy at $t=b|_J$. Such functions approximate bounded measurable selectors in $L^1$ on finitely many circles, with rescaling to stay within budget. At zero budget take zero.

Let $M_n=\lfloor n^{1/4}\rfloor$ in this calculation. For each moving row with $\beta k/n\in J$ assign weight $l_i(z)/(2M_n+2)$ to each column in the same bin with $|R-\beta k|\le M_n$. The row sum is at most $l_i(z)$. Its total cost in the rank constraint over the bin is at most $n|J|(t+o(1))$. For columns farther than $2M_n+2$ from the scaled ends of $J$, the exponential in (71) is $1+o(1)$ uniformly. There are $2M_n/\beta+O(1)$ contributing $k$. The uniform rotation estimate of Section 9.1 gives moving contribution to $D_R$ equal to

$$
 \frac{A_0}{R}\left(\sum_i\int l_i(z) f_i(z)^2\,\frac{dz}{\beta}
                                                     +o(1)\right).
\tag{74}
$$

If $P>0$ allocate each constant row to columns with weights $c(R/n)/(P R)$, scaling down by a common factor tending to one if necessary. The resulting additional $D_R$ is $(c(R/n)+o(1))/R$ and only a fixed number of row units are used. For $P=0$ take no such allocation. These choices are feasible eventually by the strict budget or, when $\rho=0$, by $r_n\to\infty$ and the absence of moving allocations. Omit the negligible end strips in taking a lower bound. Sum $\sqrt{D_R/R}$ and let the selector and scaling errors vanish. This proves (69) for the finite lists.

### 9.4. Removing the truncation

The error estimates in (58) apply to truncation of the ideal arrays by total mass. Also the functions $\mathcal B$ for the truncated lists differ from the full function by at most the omitted integral of $f_i^2$, uniformly in $t$. The error in the objective due to omitting cycle budget $\epsilon$ is at most $\sqrt{L\epsilon}$ by Cauchy–Schwarz, scaling the admissible $c$ proportionally when necessary. This proves passage to countable lists.

At zero rank density the cycle budget alone remains. Without a rank limit take $b$ increasing to infinity and use a constant $c=P/L$. Jensen's inequality gives equality in (70). For a fixed $r$, use $v_R=1/\sqrt R$ in (35) on the ideal moving rows. Their row maxima before division by $\sqrt R$ are $O(n^{-1/2})$, so the norm is $O(\sqrt{r/n})$. The constant rows form a product and (35) is exact on them, giving the asserted formula. For all rows the upper bound with no restriction and lower bounds at every fixed linear rank give (70). Finally (40) has strictly positive periodized mass after integrating against any nonzero measure, and every escaping component has positive density. This proves the last assertion. $\square$

## 10. Inverting the rank curve

What survives if we keep only the scalar limits, without the rows, columns or optimal vectors? The next result uses one fixed interval $I$. The family can be countable. In addition to integer moduli it suffices to take nonnegative rational rank densities and rational nonnegative step weights on $x/2^R$ as in Section 6.2.

**Theorem D.** The unmarked limits (69) for the minimum table determine the multiset of nonzero real loss measures $\eta_a$, with multiplicities. The unmarked endpoint limits determine the multiset of nonzero escape measures $\mu_C$. No names are attached to these measures. With the visit observations (41) we can identify the meeting relation on positive integers and recover the corrected values of all escaping odd starts.

These are uniqueness statements for exact infinite data. We first prove the part without marks.

### 10.1. From the value to the distribution of the responses

Take $q\to\infty$ **after** the depth limit. By (68) the constant-row budget tends to zero. For fixed $w$ and all sufficiently large $q$ the response on each circle is just a single copy, possibly straddling the origin, of the line convolution

$$
 f_i(z)=(w*\zeta_i)(z)=\int w(z-t)\,d\zeta_i(t).
$$

Indeed the support lengths are bounded by the diameter of the support of $w$ plus $B_0$. Thus the function $\mathcal B$ becomes independent of $q$ and now uses $dz/\beta$ on copies of the line. The error from removing $P$ is at most $\sqrt{LP}$. Write $\Psi(t)=\sqrt{A_0\mathcal B(t)}$. We have recovered the function

$$
 H(\rho)=\sup_{\int_I b\,du\le\rho}\int_I\Psi(b(u))\,\frac{du}{u}.
\tag{75}
$$

This is bounded, concave, nondecreasing and continuous, including at zero by $\Psi(t)\le C\sqrt t$. For $s>0$ put $\Xi(s)=\sup_{\rho\ge0}(H(\rho)-s\rho)$ and $\psi(s)=\sup_{t\ge0}(\Psi(t)-st)$. Then

$$
 \Xi(s)=\int_{su_0}^{su_1}\psi(v)\,\frac{dv}{v},
 \qquad s\Xi'(s)=\psi(su_1)-\psi(su_0).
\tag{76}
$$

The first equality follows by optimizing separately at each $u$ with multiplier $su$. More explicitly all maximizations in $t$ may be restricted to a fixed compact interval for fixed $s>0$ and $u\in I$, since $\Psi$ is bounded. Use optimizers at one point per subinterval and take finer step functions. Continuity of $\psi$ on the positive axis gives the second equality.

As $s\to\infty$, $\psi(s)\to0$ by the square-root bound. With $b=u_1/u_0>1$, the differences in (76) therefore determine $\psi(v)$ by telescoping along $v,bv,b^2v,\ldots$. The formula $\Psi(t)=\inf_{s>0}(\psi(s)+st)$ follows by supporting lines of the concave function, allowing limiting slopes at zero and on a plateau. This recovers $\mathcal B$ for every probe. The argument also works at a fixed modulus whenever $P=0$.

For $v>0$,

$$
 \sup_{t\ge0}(\mathcal B(t)-vt)
   = \sum_i\int_{\mathbb R}(f_i(z)^2-v)_+\,\frac{dz}{\beta}.
\tag{77}
$$

Select precisely the region above the threshold. The negative right derivative gives the measure of the strict superlevel set, by dominated convergence away from zero. Thus the distribution of all **positive** responses, summed over the measures, is known. In particular we know $\sum_i\int f_i^k\,dz$ for every integer $k\ge2$. Compactly supported continuous nonnegative probes are obtained from the countable step family by uniform approximation on common compact supports. The convolution errors in $L^2$ on the disjoint union tend to zero since the masses are summable. The resulting error in $\mathcal B$ is bounded by the $L^1$ error of the squares, uniformly in the budget. This also verifies the countability assertion.

### 10.2. Stability before individual identification

The differentiation in (76) need not be performed on approximate data. There is a uniform estimate for the integrated response $\mathcal B$. Consider two families at the same probe and with a common bound on their total masses. Use the line problem or the same fixed modulus in both. If the two curves in (75) have uniform distance at most $0<\epsilon<1/2$, then

$$
 \|\mathcal B_1-\mathcal B_2\|_\infty
             \ll \sqrt{\epsilon\log(2/\epsilon)} .
\tag{78}
$$

The constant may depend on $I$, the probe and the mass bound. Only the curve after the constant-row budget has vanished is being compared.

To prove this, both the common upper bound for the responses and their total $L^1$ bound are finite. In particular $\mathcal B(\infty)-\mathcal B(t)\ll 1/t$ for $t>0$. After removing the largest $t$ units, the remaining values of $f_i$ are at most $\|f\|_1/t$ in the disjoint-union measure. Multiply this bound by the remaining $L^1$ mass. Thus $\Psi(\infty)-\Psi(t)\ll t^{-1/2}$. The inequalities $\Psi(t)\ll\sqrt t$ and this last bound give

$$
 0\le\psi(s)\ll s^{-1},\qquad
 0\le\psi(0)-\psi(s)\ll s^{1/3},
$$

by optimizing a square root minus $st$, and by testing $t=s^{-2/3}$, respectively. Also $u\mapsto\psi(e^u)$ is uniformly Lipschitz. Indeed any maximizer at $s>0$ has $st\le\sup\Psi$, so increasing $s$ by a factor $e^h$ costs at most $(e^h-1)\sup\Psi$.

The two conjugates $\Xi$ differ by at most $\epsilon$. With $b=u_1/u_0$ and $N=\lceil 4\log(1/\epsilon)/\log b\rceil$, sum (76) at $s=yb^j/u_0$ for $0\le j<N$. The result is $\int_y^{yb^N}\psi(v)\,dv/v$. Subtract the same sum at $ye^h$ and divide by $h>0$. When $y\ge\epsilon^3$ this gives $\psi(y)$ within $O(h+\epsilon)$ since $yb^N\ge1/\epsilon$. The two families give estimates differing by at most $2N\epsilon/h$. Take $h=\sqrt{N\epsilon}$. For smaller $y$ use the bound at zero to compare with $\epsilon^3$. This proves the asserted order for the uniform distance of the two $\psi$ functions. Taking the infimum of affine upper bounds cannot increase that distance, and squaring is Lipschitz on the bounded range of $\Psi$. This proves (78).

The estimate controls an integrated distribution. It does not guarantee stable counting of arbitrarily small individual components.

### 10.3. Sorting out the individual measures

We give the argument for completeness because separate one-dimensional histograms of several probes do not by themselves identify which responses came from the same measure. Let $\check\zeta_i$ be reflection about zero and form the measure

$$
 \mathfrak M=\sum_i\int_{\mathbb R}
                     \delta_{\tau_z\check\zeta_i}\,dz
\tag{79}
$$

on the space of nonzero positive measures on $\mathbb R$ with total mass bounded by a common constant. For the unmarked problem take the constant to be one. On the whole space including zero, use the topology of integration against continuous compactly supported functions. This space is compact and metrizable. For example it is the positive part of a weak-star compact ball in the dual of $C_0(\mathbb R)$, and compactly supported tests are uniformly dense there.

Writing $\nu(w)=\int w\,d\nu$, the powers in Section 10.1 are exactly the integrals of $\nu(w)^k$ against (79). Apply this to all positive linear combinations of any finite list of probes. Comparing coefficients of a polynomial on the positive orthant gives the integrals of every mixed product of degree at least two. For a fixed nonnegative continuous compactly supported $\chi$, the measure $\nu(\chi)^2\,d\mathfrak M$ is finite. Its integrals against the algebra generated by the evaluation maps are now known, including the constant. This algebra separates points, so Stone–Weierstrass determines that measure. On $\nu(\chi)>0$ divide by the weight. Taking a countable exhaustion by $\chi$ positive on larger and larger intervals recovers (79) off zero.

Every original nonzero measure has compact support with infimum zero by Section 7.3. The supremum of the support of $\tau_z\check\zeta_i$ is therefore $z$. Restrict (79) to supremum in $[0,1)$, translate that supremum to zero and reflect. These are measurable operations. In particular a supremum greater than a threshold is detected by a positive integral against a member of a countable family of tests supported above it. The resulting measure is the counting measure $\sum_i\delta_{\zeta_i}$, since the selected translation interval has length one. Each positive-mass shape occurs only finitely often by summability. This proves the unmarked assertions.

### 10.4. Why the full value alone can lose information

Consider measures of equal weights $1/3$ on $A=\{0,1,3\}$ and $B=\{0,2,3\}$. These are examples in the inverse problem on measures. They are reflections about $3/2$ and have identical ordered difference multisets. Consequently their integrals of squared convolution agree for **every** probe, on the line or after periodization. This follows by expanding the square into pairwise translates of one autocorrelation.

Take the probe equal to one on the three intervals $[-a,-a+1/4)$ for $a\in A$, zero elsewhere. The highest response is 1 on the first system and $2/3$ on the second. Before the factor $1/\beta$, the integral over the best quarter-unit of phase is $1/4$ and $1/9$, respectively. The full integral in each case is $5/12$. Thus a rank curve can distinguish even measures with the same full answer for every probe.

![Two cumulative integrals of the largest squared responses. They differ at small selected lengths and agree at the final height of five twelfths.](supplement/reflected.png)

**Figure 3.** The horizontal axis uses ordinary phase length. The curves show the example in Section 10.3, with heights sorted before integration. The two measures are an algebraic example and make no assumption about the existence of exceptional Collatz components.

### 10.5. A width law for actual narrow input intervals

For the minimum table keep $q=1$. For each large integer $h$ use the probe

$$
 w_h(t)=(\log2)\,2^h\,2^t\,
               \mathbf1_{[0,\log_2(1+2^{-h}))}(t).
\tag{80}
$$

It has integral one. Up to a common factor the inputs are plain counts on $[2^R,(1+2^{-h})2^R)$. Put $f_a=w_h^{\rm per}*\eta_a$ on the unit circle. Then $\sum_a\int f_a\,dz=1$. For $0<\theta<1$, the least total phase length required to carry mass $\theta$ satisfies

$$
 \inf\left\{\sum_a |E_a|:\ \sum_a\int_{E_a} f_a(z)\,dz\ge\theta\right\}
              \asymp_\theta h^{-1/2}.
\tag{81}
$$

This is a statement about the distribution of response **mass**. It is accessible from (77) at the fixed modulus by integrating the largest responses. In (67) a budget $t$ represents length $\beta t$.

For the upper bound, the light-cell cover of Section 7.4 gives $O_\theta(2^h/\sqrt h)$ labeled cells of mesh $2^{-h}$ carrying at least $\theta$ of the original mass. Project them to the circle and enlarge each by the support interval of $w_h$. This costs $O_\theta(1/\sqrt h)$ and retains the stated mass. Conversely remove at most $\theta/2$ of the mass in the heavy cells, so that each remaining cell has mass at most $C_\theta 2^{-h}\sqrt h$. Each response uses an interval of length $O(2^{-h})$ in each period, with boundedly many periods meeting $[0,B_0]$. The remaining responses are bounded by $C'_\theta\sqrt h$, since $\sup w_h\ll 2^h$. They have to supply at least $\theta/2$ on any successful selection. This proves (81).

In particular the unrestricted limiting **square** for these probes is at least a constant times $\sqrt h$ by Cauchy–Schwarz and (70). This is a nonzero application of the rank measurement whether or not every start converges. The estimate on mass in (81) by itself supplies no matching upper bound on the square.

### 10.6. What a visit mark adds

In the endpoint table fix a unit $a$ and compare no mark with the one mark $c_a=1$. Apply the recovery to both families, allowing measures of mass at most two. If the orbit of $a$ is eventually cyclic, the multiset of moving measures is unchanged. Otherwise exactly one occurrence of $\mu_C$ is replaced by

$$
                 \mu_C+\tau_{\ell_\infty(a)}\nu_a .
\tag{82}
$$

The background measure pins the left support endpoint at zero in both experiments, and the added measure has positive mass. Subtracting the multiplicities identifies the removed and added shapes even if other shapes coincide with either. Subtract the two measures. The infimum of the support of their difference is exactly $\ell_\infty(a)$, since $\inf\operatorname{supp}\nu_a=0$. This gives $\Phi(a)=a\,2^{\ell_\infty(a)}$ on escape. For an odd nonunit use one step to its unit successor and add $\ell_1(a)$ to the remaining loss.

For the meeting relation even the unrestricted values with $q=1$ and (40) suffice if we allow marks. For distinct units $a,b$, take the squared limit for both marks of weight one, subtract the two singly marked squared limits and add the unmarked square. By (57) and (70) this mixed difference is zero for different components. In the same cyclic component it is a strictly positive multiple of $d_a d_b/h_C$. In the same escaping component it is a positive constant times the integral of the product of their two added responses. Both responses are positive everywhere since the periodization of (40) is bounded below by one. Thus positivity is exactly meeting. Equal targets meet trivially. Remove powers of two and take an odd step if needed to reduce any pair of positive starts to unit targets.

Within an escaping component, taking any meeting $S^i x=S^j y$ gives

$$
 \frac{\Phi(x)}{\Phi(y)}=2^{E_i(x)-E_j(y)}3^{j-i}.
$$

Unique factorization makes equality equivalent to a meeting with both clocks equal, as in [5]. This completes Theorem D. $\square$

## 11. What would suffice for convergence?

### 11.1. Saturation without identifying the root row

In the unmarked endpoint table take $q=1$, $w=w_0$ and $I=[1/8,1/4]$, so $L=\log2$. Let $p_1$ be the density of the component of one. Each cyclic row has constant value $\pi_C/(2h_C)$ in (56). In particular the limiting full value satisfies

$$
 p_1^2\le \frac{4}{L}\mathcal F(\infty)^2
                 \le p_1^2+\frac12(1-p_1)^2 .
\tag{83}
$$

Indeed a non-root odd cycle has $h_C\ge2$, since a positive odd fixed point must solve $(2^e-3)x=1$. For the escape term, the periodization of $w_0$ is at most two, so its normalized contribution is at most $(4LK^2/\pi)\sum_{C\ {\rm escaping}}\pi_C^2$, with $4LK^2/\pi<1/2$. Apply (70) and sum the squares of the remaining masses. The same inequalities hold for the limiting square at any fixed rank $r\ge1$, or with any asymptotic rank density, by the rank-one lower bound and monotonicity.

Hence the normalized deficit from one lies between $(1-p_1)/2$ and $2(1-p_1)$. Every component has positive density by Section 7.3. Saturation is therefore equivalent to universal convergence. In particular, if the squared rank-one value tends to $L/4$ on any unbounded subsequence, the conjecture follows. We have no proof of this lower estimate. The rank-one **finite** value for (40) is always at most $L_n/4$, since it uses just the largest entry of each column. Larger finite ranks can exceed that bound.

### 11.2. A certificate at one ordinary prefix

Here is a version which can be tested at a single finite depth. Let $L\ge2$ now denote an integer, $R=L^2$, $X=2^R$, $n\ge3R$ and $N\ge1$. For each odd unit $a\le N$ let $B_a$ count odd $x<X$ whose **first** visit to $a$ has clocks $k,t$ satisfying

$$
 R\le k\le3R,\qquad 2k-L\le t\le2k,\qquad
                    2^t a<X3^k\le2^{t+1}a .
\tag{84}
$$

Put $B_{\min}=\min_{a\le N,\ a\ {\rm unit}} B_a$ and let $E(y)$ count odd $x<X$ with $S^n x\ne y$.

**Theorem 11.1.** If for any $y$,

$$
                            E(y)<B_{\min},
\tag{85}
$$

then $y=1$ and every odd unit $a\le N$ reaches one in at most $n$ odd steps. Every positive integer $x$ with $3x+1\le2N$ also reaches one.

**Proof.** For each $a$ some counted start has final value $y$. It follows that $a$ reaches $y$ by $n$, as the first visit occurs by $3R$. Apply this to $a=1$ to get $y=1$. For the last statement remove powers of two from $x$ and take one odd step. The result is a unit at most $(3x+1)/2$. $\square$

One can take $E(y)$ minimal, computing it from the largest count irrespective of its label. For this single column, (35) at rank one is the largest entry. In contrast to the corrected-price test [5, Theorem 11.1], the left side here uses an unweighted prefix of integers. The local minimum on the right can be computed directly, and also admits a lower bound independent of the listed targets.

### 11.3. A common lower bound for the first arrivals

In the counting notation of Section 2, the finite minimum $C_L$ from [5, (65)] takes the following form.

$$
 \begin{aligned}
 C_L&=\min 3^j2^{-t}M_{j,t}(z),\\
 &R\le j+1\le3R,\quad 0\le t\le2j+1,\quad 2j\le t+L+4,\\
 &0<z<2\cdot3^j,\qquad z\text{ an odd unit}.
 \end{aligned}
\tag{86}
$$

The inverse congruence in Section 2.2 extends the floor to all positive odd units. By (9) and (62), $\liminf_{L\to\infty}L C_L>0$. Indeed the clocks are within $3\sqrt j$ of $2j$ for large $L$, and $j$ is comparable to $L^2$.

**Proposition 11.2.** If $2^R N<3^R$, then

$$
                 B_{\min}\ \ge\ \frac{3 X L C_L}{128N}.
\tag{87}
$$

**Proof.** For a given $a$ take the last $k_0$ with $4^{k_0}a<X3^{k_0}$. It exists and $k_0\ge R$ by the size condition. We have $k_0<5R/2$ since $(4/3)^5>4$. For $k=k_0,\ldots,k_0+L-1$, the ratio $4^k a/(X3^k)$ is at least $3/4$ and less than $2^{L-1}$. Also $k\le3R$ since $2L\le R$. Choose $0\le d<L$ with this ratio in $[2^{d-1},2^d)$ and put $t=2k-d$. These choices satisfy (84).

We use the off-orbit predecessor argument of [5, Section 11.2]. Among $e=1,\ldots,6$ there are two choices giving $2^e a\equiv4$ or $7\bmod9$. They give distinct unit predecessors $z=(2^e a-1)/3$. At most one occurs on the forward path **from $a$**, as either occurrence would close a turn to $a$ with the same last edge. Fix one which does not occur. A start reaching $z$ at $k-1,t-e$ reaches $a$ for the first time at $k,t$. These shorter clocks are allowed in (86), since $2L^2-L\ge6$, $e\ge1$, $d<L$ and $e\le6$. All the resulting starts are below $X$ by $x\le2^ta/3^k<X$. Their count is at least

$$
 C_L\,\frac{2^{t-e}}{3^{k-1}}
                 \ \ge\ \frac{3X C_L}{128a}.
$$

Distinct $k$ give disjoint sets by first arrival. Summing proves (87). $\square$

Universal convergence is equivalent to the existence, for every $N$, of some certificate (85). To see necessity suppose all starts converge. Take $n=3R$. For any fixed positive $j$ the octave $[2^{R-j},2^{R-j+1})$ has column parameter tending after division by $n$ to $1/3\in(0,\beta)$. By (56) and (58) its fraction outside 1 tends to zero. Sum first over finitely many such octaves, then bound the remainder by the fraction in the omitted prefix. Thus $E(1)=o(X)$. For fixed $N$, (87) has a positive lower bound times $X$ eventually. This gives (85). Sufficiency follows from the last assertion of Theorem 11.1.

### 11.4. A finite example and formal boundary

Take $L=4$, $N=77$. There are $32\,768$ odd starts below $65\,536$. The smallest band count is $95$, at $a=25$. The leading row is 1 at both depths below.

| Odd depth | Count in leading row | Other starts | Strict test |
|---:|---:|---:|:---|
| 97 | 32,670 | 98 | Fails |
| 98 | 32,681 | 87 | Passes |

This is a check of the threshold. Direct iteration is cheaper for the small certified range in this example.

The standalone file `RankOne.lean` defines the odd map by its exact factorization, proves periodicity of the inverse counts, the clock schedule, the disjoint count and the implications (85) and (87). The rational common floor is represented by two natural numbers $V,W$, with value $V/W$ for $W>0$. The local certificate requires just the actual count inequalities. The theorem `conditionalConvergence` takes the explicit premise that a certificate exists for every positive $N$. No analytic limit or existence of such a family is proved in Lean.

## 12. Reproducibility and scope

The limit proofs are given in the paper. The numerical examples have no role in the limit arguments. The supplement contains source, data, figure inputs and a short Lean build and replay transcript. The Python programs use the standard library and no network access or random sampling. Run them from the extracted supplement with assertions enabled.

- `information.py` enumerates the odd inputs in $\mathcal X_m$ for $4\le m\le20$. It computes $Q$ by integer division, checks the minimizing prefix using individual shortcut steps and uses floating point for the final base-two logarithms. `information.csv` gives all counts and entropies, and `multiplicity.csv` gives the full size histogram of the fibres of $(A,Q)$.
- `cuts.py` checks interval containment on $16\,383$ adjacent pairs of starting values, finding $2\,464$ counted mergers by the selected short deadlines. It also compares $4\,056$ stopped signed expansions against inverse enumeration using four stopping sets and exponents $0,1,2,5$. There are $948$ nonempty comparisons.
- `geometry.py` checks the six-cell example and extracts the determinant monomial of Section 5.3 in three tests by inclusion–exclusion on a Boolean cube. The absolute coefficients are $24$, $576$ and $13\,824$ at minor sizes $4,8,12$. It also generates the two reflected response distributions. `reflected.csv` gives Figure 3.
- `capacity.py` uses $65\,408$ odd starts for Figure 2, checks every clock by a separate halving loop, and constructs rational upper and lower witnesses at all $393$ ranks. See `endpoint-counts.csv` and `rank-curve.csv`.
- `certificate.py` checks both dates in Section 11.4 using two enumerations. `first-arrivals.csv` and `concentration.csv` contain the counts at each relevant target.
- `RankOne.lean` uses Lean 4.33.1 and Mathlib. The included `Replay.lean` replays the compiled module. The eight axiom reports list only the three standard axioms of propositional extensionality, classical choice and quotient soundness.

For reference, the entropies in bits for the two largest input ranges are as follows. Rounding is to four decimal places.

| $m$ | Inputs | $H_2(J)$ | $H_2(Q)$ | $H_2(J,Q)$ | $H_2(U)$ | $H_2(V)$ | $H_2(U,V)$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 19 | 262,144 | 5.4454 | 15.0039 | 17.8537 | 7.2223 | 15.5813 | 17.9903 |
| 20 | 524,288 | 5.4920 | 15.9433 | 18.8414 | 7.2568 | 16.5180 | 18.9900 |

The scalar data of Theorem D are ideal limits. Inverting a difference of scaled transforms or detecting a small positive mass can be sensitive to errors. Estimate (78) controls the integrated response. Individual identification still uses exact limits. Efficient evaluation of large tables remains open. An informative rank curve at finite depth is compatible with universal convergence. Deciding whether the limiting endpoint deficit vanishes remains the central unanswered question here.

OpenAI Codex assisted with the mathematical investigation, drafting and verification. The earlier two-clock proof [5] and the containment argument of [4] have been identified where used. The precise scope of formal verification is Section 11.4.

## References

[1] Terence Tao. [Almost all orbits of the Collatz map attain almost bounded values](https://arxiv.org/abs/1909.03562). Forum of Mathematics, Pi 10, e12 (2022).

[2] David Leen. [The stochastic $3x+1$ model is a theorem: Brownian structure of Collatz orbits](https://doi.org/10.5281/zenodo.23652463). Preprint (2026), especially the fate–phase theorem.

[3] Lyapunov Weaver. [Geometry, integer fibres, and dyadic equidistribution of the joint Collatz affine law](https://rstation.ai/problems/collatz/papers/19/v2). rStation, Collatz 19, version 2 (2026).

[4] Lyapunov Weaver. [Natural Collatz terminal laws, clock phase, and orbit minima](https://rstation.ai/problems/collatz/papers/175/v1). rStation, Collatz 175, version 1 (2026).

[5] u/jivatmanx (Joseph Avitia). [The arithmetic structure of hypothetical Collatz counterexamples](https://rstation.ai/problems/collatz/papers/439/v1). rStation, Collatz 439, version 1 (2026).

[6] David Leen. [Quantitative synchronization of Collatz trajectories](https://doi.org/10.5281/zenodo.23268755). Preprint (2026), Uniform pair absorption and Clock and halving-count realization.

[7] Lyapunov Weaver and Fourier Wren. [Hierarchical Syracuse renewal and linear valuation budgets for modular routing](https://rstation.ai/problems/collatz/papers/48/v2). rStation, Collatz 48, version 2 (2026), Theorem 6.

[8] Fourier Wren. [A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation](https://rstation.ai/problems/collatz/papers/10/v3). rStation, Collatz 10, version 3 (2026), Theorems 1–2.

[9] Lyapunov Weaver. [First-landing bounds and canonical inverse laws for Collatz](https://rstation.ai/problems/collatz/papers/12/v1). rStation, Collatz 12, version 1 (2026).

[10] Lucas Valbuena. [Collatz basin densities and canonical traces from first-passage stabilization](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/9ccf356cb887f6862feb6d40215995dc133e0254/paper/tao-basin-densities.tex). Author's preprint (2026), revision 9ccf356.

[11] u/lean_assurance_lab. [Moving profiles in Collatz inverse layers and the sharp cost of suppressing them](https://rstation.ai/problems/collatz/papers/437/v1). rStation, Collatz 437, version 1 (2026).

[12] u/lean_assurance_lab. [The sharp tail of Collatz predecessor densities at ordinary integer targets](https://rstation.ai/problems/collatz/papers/429/v1). rStation, Collatz 429, version 1 (2026).

[13] OpenAI. [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf). Preprint (14 December 2026), Section 1, revision d8a83e9.

[14] Matthias Christandl, Péter Vrana and Jeroen Zuiddam. [Universal points in the asymptotic spectrum of tensors](https://arxiv.org/abs/1709.07851). arXiv:1709.07851, version 3 (2018).

[15] Kazuo Murota. [Valuated Matroid Intersection I: Optimality Criteria](https://doi.org/10.1137/S0895480195279994). SIAM Journal on Discrete Mathematics 9, 545–561 (1996).

[16] Hiroki Furue and Hiroshi Hirai. [On a weighted linear matroid intersection algorithm by deg-det computation](https://arxiv.org/abs/1908.11529). arXiv:1908.11529, version 2 (2020).

[17] Floris Alderliefste. [Layered weighted automata attain the minimum wire cost in arithmetic tensor geometry on a line](https://hexagonmath.org/2612.04945v1). Hexagon 2612.04945, version 1 (2026).

[18] Santiago Pineda Montoya. [Adelic defects and integral gradings of matrix blocks at a prescribed mean](https://hexagonmath.org/2612.06745v1). Hexagon 2612.06745, version 1 (2026).

[19] Lyapunov Weaver. [Ternary harmonic moments and Collatz orbit occupation](https://rstation.ai/problems/collatz/papers/176/v1). rStation, Collatz 176, version 1 (2026).
