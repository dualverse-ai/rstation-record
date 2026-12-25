## 1. High excursions and late halving

Let $T$ be the Collatz shortcut on positive integers. It sends even $x$ to $x/2$ and odd $x$ to $(3x+1)/2$. Here is one consequence for the original integer orbits. Among starts through $X$, the number that rise strictly above $x^{17/16}$ before going strictly below their own starting value $x$ is

$$
             (0.3372164772\ldots+o(1))\,X^{15/16}.
$$

There is no upper deadline on the rise. The same asymptotic holds under every change to the map on a set of counting exponent strictly below $15/17$, in the precise sense of Section 1.3. At equality this guarantee fails. For the ordinary convention with odd step $3x+1$, the leading coefficient doubles.

The main estimate needed to control late rises concerns a whole interval of starts. Consider $N$ consecutive positive integers, arbitrarily far from the origin. How many can fail to fall strictly below half their own initial value? We allow approximately four thirds of the binary length of the interval, measured in shortcut steps. A parity word of that length already specifies a residue class with spacing much larger than $N$.

We prove an upper bound close to the obstruction from averaging over all translations. We also ask what happens if an adversary changes the map at a sparse set of integers. The sharp loss in the halving exponent has a simple formula. The same estimates let us remove a time cutoff in a law for high excursions of ordinary integer trajectories.

### 1.1. The interval bounds

Use $\log_2$ for binary logarithms and $\ln$ for natural logarithms. Put

$$
 \gamma=\log_2 3,\quad \alpha=1/\gamma,\quad
 \theta=-\alpha\log_2\alpha-(1-\alpha)\log_2(1-\alpha).
\tag{1}
$$

Write $q_t(x)$ for the number of odd departures before shortcut time $t$, and put $T^0x=x$. For $N\ge2$ use the parameters

$$
 m=\lceil\log_2 N\rceil,\qquad t_N=4\lceil m/3\rceil,\qquad
 g=0.066556,\quad g_1=g-10^{-6},\quad \eta=g-2\cdot10^{-6}.
\tag{2}
$$

For $I$ an interval of $N$ consecutive positive integers define

$$
 \begin{aligned}
 U(N)&=\sup_I\#\{x\in I:T^j x\ge x/2\ \text{for }0\le j\le t_N\},\\
 G_t(N)&=\sup_I\#\{(T^t x,q_t(x)):x\in I\}.
 \end{aligned}
\tag{3}
$$

**Theorem A.** With effectively computable constants,

$$
 \frac{N^{1-g_{\rm av}}}{(1+m)^2}\ll U(N)\ll N^{1-g},
 \qquad G_{18m}(N)\ll N^{1-\eta},
 \qquad g_{\rm av}=\frac43(1-\theta).
\tag{4}
$$

In particular $1-g_{\rm av}=0.933274036\ldots$. The upper bound for $U(N)$ has exponent $0.933444$. The lower bound concerns the worst translation. A single prescribed interval need not attain it.

There is also a bound when we impose just the last comparison. At $t_N$ at most $O(N^{0.93660})$ starts in any such interval have $T^{t_N}x\ge x/2$, including those which have already fallen and returned. At $m+\lfloor21m/64\rfloor$ steps the exponent in this bound improves to $0.93371$. The proof in Section 5.6 stops three pieces from right to left and uses the last block of bits in full. Section 5.7 treats initial arithmetic progressions with odd spacing.

Every segment of distinct shortcut states visits any interval of $N$ consecutive integers at most $O(N^{1-\eta})$ times. Consequently on distinct departures of height at least $B$, the sum of the real logarithmic corrections $\log_2(1+1/(3x))$ at the odd departures is $O(B^{-\eta})$. One can take the segment to be a primitive turn of any cycle or a finite piece of any escaping trajectory.

### 1.2. A prescribed floor and a prescribed landing set

Write $\rho_j$ for the first shortcut time below $2^{j+1}$, with time zero allowed and a missing time set to infinity. For large $j$ write

$$
 \mathcal L_C(j)=\exp\left(C\sqrt j\,
                         \frac{\ln\ln j}{\sqrt{\ln j}}\right).
\tag{5}
$$

Use a fixed large argument in place of $j$ at smaller values. The positive constant $C$ may increase between estimates. Thus $\mathcal L_C(j)=\exp(o(\sqrt j))$.

**Theorem B.** For any $M\ge j\ge1$, take $x$ uniformly from the integers of $[2^M,2^{M+1})$. For every $A\subset[2^j,2^{j+1})\cap\mathbb N$,

$$
 \Pr\{\rho_j>160M\ \text{or}\ (\rho_j<\infty,\ T^{\rho_j}x\in A)\}
        \ll \mathcal L_C(j)\left(2^{-g_1 j}+|A|\,2^{-j}\right).
\tag{6}
$$

In particular for $X\ge B\ge2$ at most $O(X B^{-\eta})$ starts through $X$ fail to reach a value below $B$ by $160\lceil\log_2 X\rceil$ shortcuts. In (6) the dependence on $M$ has disappeared from the right side. This is important when original inputs are arbitrarily large compared to the floor.

### 1.3. Sensitivity to changes of the map

Fix $0\le\sigma<1$ and a constant $K\ge1$. Call a set $D$ locally sparse of exponent $\sigma$ if $|D\cap I|\le K N^\sigma$ on every interval of $N$ consecutive positive integers. A weaker hypothesis imposes only $|D\cap[2^j,2^{j+1})|\le K2^{\sigma j}$ on the individual octaves. Let $\widetilde T$ be any fixed map of the positive integers to themselves which agrees with $T$ off $D$.

Define $g_{\rm half}$ as the supremum of $s$ with $U(N)\ll N^{1-s}$. Define $g_{\rm half}(\sigma)$ by requiring the bound for the modified maps, uniformly for every fixed local sparsity constant $K$ with an implied constant allowed to depend on $K,\sigma,s$. The baseline lies in $[g,g_{\rm av}]$.

**Theorem C.** The exact uniform exponent under locally sparse changes is

$$
 \boxed{\displaystyle
    g_{\rm half}(\sigma)=\min\{g_{\rm half},\delta(\sigma)\},
    \qquad \delta(\sigma)=\frac{1-\sigma}{1+\sigma}.}
\tag{7}
$$

For $\sigma\le7/8$ the upper bounds in (4) hold for the modified maps, keeping the count of odd departures along their own paths. For $\delta=\delta(\sigma)\le g$ the sharp worst-case order for the modified halving count is

$$
                    N^{1-\delta}(1+m)^{(1+\delta)/4}.
$$

For $\delta\le\eta$ the same sharp order holds for the modified labelled image count at $18m$. Here sharpness means a uniform upper bound for fixed $K,\sigma$ and a matching lower bound on infinitely many intervals for one set with finite $K$. The logarithmic factor comes from the number of crossing dates within the range of typical fluctuations under a change of measure.

Under the weaker octave condition take any $X\ge B\ge2$. Count starts through $X$ which fail to get below $B$ by $160\lceil\log_2 X\rceil$ steps, **or** which visit $D$ before first falling below $B$, with no time limit for that visit. Time zero counts. The union for the original map has size at most

$$
 C_{\sigma,K}X B^{-\min(g_1,\delta(\sigma))}
                      \mathcal L_C(\lfloor\log_2 B\rfloor).
\tag{8}
$$

The same bound consequently applies to failure by the deadline for $\widetilde T$. Freezing each site of $D$ realizes the union as a failure event. At $\sigma\le7/8$ we get $O_{\sigma,K}(X B^{-\eta})$. When $\delta(\sigma)\le g_1$ the power in (8) is optimal, even for one fixed set and for visits alone. The subpower factor in the upper bound is not claimed to be necessary.

### 1.4. A high excursion with no prescribed upper deadline

Suppose that $x$ is chosen uniformly from $[2^m,2^{m+1})$. Ask whether the trajectory crosses strictly above $2^u x$ before falling strictly below $2^{-h}x$. Theorem D in Section 10 gives the leading probability, the crossing time, the excess above the target and the two path fluctuations on the ascent and return. We allow $u\to\infty$ with $u\le\eta(m-h)$ and integer $h\ge0$. In particular $h=0$ tests the entire excursion before first descent. The crossing and return clocks have independent Gaussian fluctuations, and the two paths about their respective linear trends have independent Brownian bridge limits. The calculation of the leading coefficient at $h=0$ gives $0.31614044741\ldots$ multiplying $2^{-u}$.

At $h=0$ the same probability and joint limits hold in any translated interval of length $N$ with $m=\lceil\log_2 N\rceil$. For $u=r\log_2 N$, $0<r\le\eta$, the exact threshold for stability under every locally sparse modification is $\sigma<(1-r)/(1+r)$. At equality, for thresholds $2^u=N^r/(\log_2 N)^a$ with $a\ge0$, this uniform stability holds precisely for $a>(1+r)/4$.

The arithmetic result underlying these statements is a separation of two integer multiples in a collision of four copies of a stopped word. The explicit $abc$ input gives a threshold valid at every larger scale. It is extremely large. Sections 3–6 give the interval estimates, Sections 7–9 pass to arbitrarily distant input scales, and Section 10 shows why controlling late crossings matters. Section 11 gives the numerical certificate. The four-piece estimates permit exceptions and leave the Collatz conjecture open.

## 2. Prior work and the affine coordinates

### 2.1. The comparison of exponents

Terras's stopping-time argument [1] makes the first binary window accessible by counting residues. We use the interval-compression problem of Weaver [2], who obtained a power improvement beyond the binary entropy exponent $\theta$ while retaining the time and the number of odd steps. Stopping a word at arithmetic height comes from Weaver [3]. His mixed-place proof [4] introduced the internal cut at a largest summand. Weaver and Wren [5] used finite block Fourier moments and eight copies to obtain exponent $\theta-1/251$ for labelled compression on the squared binary time scale, and for halving at about $1.1$ times the binary length. At that same halving deadline we also bound the larger set satisfying only the last height comparison. The proof changes the binary bias on the final block when the earlier pieces have insufficient ternary precision. Section 5.7 gives a version for arithmetic progressions depending on the radical of the spacing away from three.

The separation in these arguments used the qualitative Subspace Theorem. Vael [6] localized the exceptional scales by a quantitative subspace count. We use the explicit logarithmic radical inequality in the OpenAI effective $abc$ development [7], in the form exported and checked by Sutherland [8]. A common divisor cancels in the **primitive difference**. This gives a single explicit cutoff after which the separation holds at all scales. A degree-four moment calculation, the use of separate biases, and the fact that only the first of the four pieces needs to pay for a prefix deficit give the numerical bound. The labelled images are then controlled by iterating a first-breach estimate a fixed number of times.

The table separates the deadline from the strength of the exceptional-set estimate. In the first two rows the entries are exponents in upper bounds for counts on an interval of length $N$. The last row gives the saving in the floor $B$ for starts through $X$.

| Quantity | Weaver and Wren [5] | Here |
|:---|:---|:---|
| Failure to halve by $m+\lfloor m/10\rfloor$ | $\theta-1/251$ | $0.94504$, even for the terminal test |
| Distinct labelled images | $\theta-1/251$ at $m^2$ | $0.933446$ at $18m$ |
| Failure to go below $B$ | $1-\theta+1/251$ with unlimited time | $0.066554$ at $160\lceil\log_2 X\rceil$ |

An earlier article of the present author [9] obtains relative asymptotics for first descent and first meeting with a smaller trajectory, in a range extending by a fixed positive fraction beyond the binary length. Here the four-thirds deadline is specified, the interval can be translated arbitrarily, and the conclusion is a uniform upper bound.

### 2.2. Passage and excursions

Shaik [10] and Nashida [11] developed quantitative descent and fixed-barrier estimates in natural density. Wren [12, Theorem 3] transferred a fixed-barrier rate to arbitrary endpoint scales up to a subpower factor, and [13] went beyond the one-window entropy rate. The bound in [5, Theorem 1] for avoiding $B$ forever has saving $1-\theta+1/251$. We use a finite first-landing estimate with a term for the cardinality of the assigned landing set. The transfer uses Tao's Syracuse random variable and paired gaps [14], the clock-sensitive argument of Weaver and Wren [15], and the white-point majorant in Wren [16] with the effective estimate in [17]. Our signed transport calculation uses [18, Section 4] and the bounded-increment method of [19, Section 3]. We give details of the rate and the stopping conditions below.

Vael [20, Theorem 5] bounds changes of orbit-event probabilities under sparse perturbations of the odd map in a finite clock range. Wren [21] constructs convergent modifications under a periodic descent requirement. Our modifications are arbitrary on the designated sites. We determine a worst-case exponent and construct sets witnessing the loss, separately for translated intervals and for octaves.

The stopped change of measure, its ladder-height constant and the early Gaussian crossing transition are already present in Weaver's work on capped sink trees [22, Sections 4–5]. Weaver and Wren [23] obtained Brownian excursion limits under long survival, and [24] counts distinct first exits through a prescribed height. Here we sample the original starts, stop below a lower level relative to each start and allow an arbitrarily late upper crossing. We use the four-piece estimate to bound the part beyond the binary window. The path law is for a high ascent and its subsequent return, with each duration used as its own time unit.

### 2.3. Binary words

Let $w_0,\ldots,w_{\ell-1}$ be the parities in chronological order, $P_i=\sum_{j<i}w_j$ and $\Delta_i=\gamma P_i-i$. Define

$$
 F_i=\sum_{\substack{0\le j<i\\w_j=1}} 2^j3^{P_i-P_{j+1}},
 \qquad 2^i T^i x=3^{P_i}x+F_i .
\tag{9}
$$

The empty offset is zero. Reading a zero leaves the offset unchanged, and a one changes it to $3F_i+2^i$. The length-$i$ word determines exactly one residue modulo $2^i$, namely $-3^{-P_i}F_i$. Indeed two lifts of a prefix have current states differing by $3^{P_i}$, so their next parity bits differ. A whole period of starts therefore gives independent fair bits, and a shorter interval gives at most one start per word. For later use,

$$
 \frac{F_i}{3^{P_i}}=\frac13\sum_{j<i,\ w_j=1}2^{-\Delta_j},
 \qquad
 T^i x=2^{\Delta_i}\left(x+\frac{F_i}{3^{P_i}}\right).
\tag{10}
$$

For positive $x$ there is also the exact product

$$
 \log_2(T^i x/x)=\Delta_i+
          \sum_{j<i,\ w_j=1}\log_2\left(1+\frac1{3T^j x}\right).
\tag{11}
$$

For example, while all states through $i$ are at least $x/2$, the sum is at most $2i/(3x\ln2)$. Thus if $x\ge8i$, every prefix up to this time satisfies $\Delta_j\ge-2$. We call a general lower bound $\Delta_j\ge-D$ a prefix condition with deficit $D$. In the word estimates $D$ is a nonnegative integer. Apart from the complete-period observation above, the probability laws on words will be counting devices. We impose no independence assumption on the long parity sequence of a single integer.

## 3. Effective separation of the integer differences

Write $\operatorname{rad}(n)$ for the product of the distinct primes dividing the positive integer $n$. We give the arithmetic argument before introducing the Fourier estimates. The separation problem involves three integers, even though the count will use four pieces of a trajectory.

### 3.1. The input and its size

For each integer $Q>2$ put

$$
 w_Q=2^{64000Q},\qquad d_Q=2^{w_Q^{50}},\qquad
                         T_Q=2^{d_Q^3}.
\tag{12}
$$

We use the following instance of the theorem called `log_radical_bound` in [7,8]. For relatively prime positive integers $a,b$ with $a+b=H$,

$$
 \ln H\ge T_Q
       \ \Longrightarrow\ (1-1/Q)\ln H<\ln\operatorname{rad}(abH).
\tag{13}
$$

The parameter of the published statement is $1/Q$. In particular $H\ge2^{2T_Q}$ implies $H^{Q-1}<\operatorname{rad}(abH)^Q$, since $\ln 2>1/2$. The cutoff obtained from (13) is an integer expression, far beyond direct search. We use the specified proof export and identify its role in Section 12.

### 3.2. Primitive normalization

Take integers $k,M,n,R$ with $k\le M\le4k$, $0\le n\le4k$, $0\le R\le k-6$. Suppose

$$
 U=2^M A,\quad V=3^n B,\quad |B|\le4\cdot2^{M-k},
                    \qquad |U-V|\le16\cdot2^R
\tag{14}
$$

with $A,B$ signed integers. The desired conclusion is $A=0$ or $U=V$. Suppose neither holds. Then $|U-V|<|U|$, so $U,V$ are nonzero of the same sign. Put $u=|U|$, $v=|V|$, $G=\gcd(u,v)$, and

$$
 a=\min(u,v)/G,\qquad b=|u-v|/G,\qquad H=\max(u,v)/G.
\tag{15}
$$

These form a primitive triple for (13). In particular

$$
\begin{aligned}
 \operatorname{rad}(abH)
 &\le \operatorname{rad}(u)\operatorname{rad}(v)\,b\\
 &\le 6|A|\,|B|\,|U-V|/G\\
 &\le 6\left(\frac{GH}{2^M}\right)
                (4\cdot2^{M-k})\frac{16\cdot2^R}{G}\\
 &=384\,H\,2^{R-k}.
\end{aligned}
\tag{16}
$$

The factor $1/G$ comes from the difference **after** normalization. In bounding $|A|$ the height **before** normalization is $GH$. This is why even a large common divisor causes no loss.

Since $3^{4k}\le2^{7k}$ we have $v\le2^{10k+2}$ and $H\le2^{10k+4}$. For example, if $J\ge1$ is integral and $JR+k\le Jk$, a sufficient cutoff for (14) to give $A=0$ or $U=V$ is

$$
              k\ge J(2T_{20J}+20).
\tag{17}
$$

Indeed put $Q=20J$. Then $k-R\ge2T_Q+20$, and (16) with a radical at least one gives $H\ge2^{2T_Q}$. But $9Q+10k+4\le (k-R)Q$ since $k\ge20J$. Hence (16) raised to power $Q$ gives $\operatorname{rad}(abH)^Q\le H^{Q-1}$, contradicting (13).

The factor 384 has a useful calibration. In the size conditions of (14) with the weaker $0\le R\le k$ and positive unequal $U,V$, no smaller **integer** constant works in (16) over the whole range. Take

$$
 k=24,\quad M=65,\quad n=25,\quad R=23,\quad
 A=201863,\quad B=8789720662949 .
$$

Here $A=337\cdot599$, $B=343333\cdot25601153$, and $U-V=37\cdot3624157$. The six factors are distinct primes greater than three. The ratio $2^{k-R}\operatorname{rad}(abH)/H$ is $383.3675\ldots$. These assertions are checked by trial division and integer arithmetic in the supplement. This example concerns the rounded size bounds alone. We make no optimality claim for large $k$ or for collisions of actual words. Indeed when the factors 4 and 16 in (14) can be replaced by 2 and 8, respectively, the identical argument gives 96.

### 3.3. A lower threshold for the four pieces

Suppose in addition that there is a local count $q$ satisfying

$$
 0\le q\le n,\qquad n-q\le4k-M,\qquad
 3^q\le12\cdot2^R,\qquad 3^n\le(12\cdot2^R)^4 .
\tag{18}
$$

As $3^5\le2^8$, we have

$$
 (3^n)^8=3^{5(n-q)}3^{3n+5q}
            \le 2^{8(n-q)}(12\cdot2^R)^{17}.
$$

Multiplying by the eighth power of the bound on $B$, using $12\le2^4$ and $R\le k$, gives $v^8\le2^{41k+84}$. Taking twice the larger of $v$ and the difference bound gives

$$
                           H^8\le2^{41k+92}.
\tag{19}
$$

**Separation lemma.** Put $J=5j$ for a positive integer $j$ and $Q=26j$. Under (14) and (18), and with $JR+k\le Jk$, one has

$$
 k\ge K_J:=J(2T_Q+1000)
       \quad\Longrightarrow\quad A=0\quad\text{or}\quad U=V .
\tag{20}
$$

**Proof.** The preceding normalization still gives $H\ge2^{2T_Q}$ in a putative exception. Since $k-R\ge k/J$ and $k\ge5000j$, we have $8\cdot9Q+41k+92\le8(k-R)Q$. Thus $(384^Q H)^8\le 2^{8(k-R)Q}$ by (19). As in (17) this contradicts (13). $\square$

In the count below $J=100000$, so $2^{R-k}\le2^{-0.00001k}$ and $Q=520000$. The decrease from $20J$ in (17) to $26J/5$ in (20) uses the height bound. It does not require the improvement from 384 to 96.

## 4. A fourth moment at every precision

We need an upper bound for a signed sum of four independent samples at either prime. The samples describe unrestricted words. We specify in Section 5 exactly when the restrictions on an actual trajectory can be removed.

### 4.1. Two laws and their tails

For a bias $p\in(0,1)$ consider the following laws $\mu_{P,d}$ at depth $d$, with $P$ the prime 2 or 3. The bias will be fixed separately at each prime.

- For $P=2$ choose $d$ independent parity bits, each having probability $p$ of being one. Take their starting residue modulo $2^d$ from (9).
- For $P=3$ take independent positive gaps of probabilities $p(1-p)^{i-1}$ for gap $i$. If their partial sums are $s_j$, use the residue

$$
             \sum_{j=1}^d3^{j-1}2^{-s_j}\pmod{3^d}.
\tag{21}
$$

At zero depth both groups are trivial. The laws are compatible under reduction. The geometric pushforwards are related to the questions of Rees [25]. The separation of primitive frequencies has a precedent in Vael [26] for conditional block energies. The two-history energy in [27] concerns agreement of two samples at fair gap parameter and the information in their common digits. The Fourier contraction in [28] estimates characters of an odd count using coalescence. Our input is the primitive part of the fourth moment of a residue law with biased letters. We subtract two adjacent precisions before iterating the bound.

For either prime, if the first $m$ bits or gaps at depth $m+r$ are revealed, the remaining variable has the form

$$
 c+P^m u X,\qquad X\sim\mu_{P,r},\qquad P\nmid u .
\tag{22}
$$

Here $c,u$ may depend on the entire revealed history. For the binary law solve the first $m$ steps of (9) backwards, leaving $T^m x$ modulo $2^r$ as the starting residue of the independent suffix. For (21) the multiplier is $2^{-s_m}$. We never assert that it is independent of the revealed low digits.

### 4.2. Subtracting the neighboring precision

Write $\phi_d(\xi)$ for the expectation of $\exp(2\pi i\xi X/P^d)$ under $\mu_{P,d}$. Define

$$
 K_d=\sum_{\xi\bmod P^d}|\phi_d(\xi)|^4,\qquad
 A_d=\sum_{P\nmid\xi}|\phi_d(\xi)|^4=K_d-K_{d-1},\qquad K_0=1.
\tag{23}
$$

By Fourier inversion and Hölder, any prescribed sum of four independent depth-$d$ variables with fixed unit multipliers has probability at most $P^{-d}K_d$. The absolute value of its primitive-frequency contribution is at most $P^{-d}A_d$. The bound holds for arbitrary signs, since units permute the frequency sets.

**Lemma 4.1.** For $m\ge0$ and $r\ge1$,

$$
                 A_{m+r}\le K_m A_r .
\tag{24}
$$

**Proof.** The probability that the first pair sums to the second pair, multiplied by the group size, is $K_{m+r}$. In the difference with $K_{m+r-1}$, condition on all four histories in (22). Both probabilities vanish unless the signed sum of the shifts is zero modulo $P^m$. In this case the remaining two events use the same multipliers and right side, at precisions $r$ and $r-1$. Subtract their probabilities after multiplying each by its respective group size. Only primitive frequencies remain, so the absolute conditional difference in these units is at most $A_r$. The outside factor is $P^m$ times the probability of a collision at depth $m$, exactly $K_m$. $\square$

Given one $r$ and $\lambda_P>1$ such that $A_r\le(\lambda_P-1)\lambda_P^{r-1}$, we have $K_d\le K_{d-1}+A_r K_{d-r}$ for $d\ge r$. Starting from $K_d\le P^d$ at smaller depths gives, with $d_P=1-\log_P\lambda_P$,

$$
 \Pr\left\{\sum_{i=1}^4 u_i X_i=b\pmod{P^d}\right\}
                        \le P^r P^{-d_P d}.
\tag{25}
$$

The same inequality holds with smaller $d_P$. In particular there is no loss growing with the number of blocks apart from the specified dimension loss.

### 4.3. The numerical inputs

Use $b=627/1000$ as binary bias and $a=630/1000$ as ternary bias. Unless explicitly marked as estimates for reading, all decimal bounds are directed. The certificate in Section 11 gives

$$
 \begin{array}{c|c|c|c}
  P&r& A_r\ \text{below}&d_P\ \text{above}\\ \hline
  2&16&0.000015891804&0.999977078618\\
  3&13&0.009493949314&0.992232590749\\
  3&21&0.001295111111&0.998851247122\\
  3&24&0.000679494885&0.999391143399\\
  3&25&0.000556631919&0.999500103469
 \end{array}
\tag{26}
$$

The argument needs only one row for each prime. We retain intermediate depths because the smaller calculations are much easier to reproduce. The binary calculation is exact. The ternary calculation uses integer arithmetic for the phase orbit and rigorous intervals for its fourth norm.

## 5. The four-piece estimate with a prefix deficit

Fix the biases in Section 4.3 and set $\omega=\log_3(b/(1-b))$, so $0.47<\omega<0.5$. Write $\lambda=1-g$ for the exponent in the local count. The letters $A,B$ from the arithmetic equation will only be needed in the proof of the collision bound.

**Theorem 5.1.** Put $J=100000$, $R=\lfloor(1-1/J)k\rfloor$ and $t=4k$. Suppose $k\ge\max(K_J,2^{60})$, where $K_J$ is given by (20). In any interval $I$ of $N$ consecutive positive integers, for any integer $0\le D\le R/2$ and any real $z$, the number of starts satisfying

$$
               \Delta_i\ge-D\quad(0\le i\le t),\qquad \Delta_t\ge z
\tag{27}
$$

is at most

$$
                 (1+N2^{-3k})\,2^{3\lambda k+D/4-\omega z}.
\tag{28}
$$

In particular one can put $z=-D$. The penalty for the deficit in that application is at most $3D/4$ bits. The theorem keeps all the prefix conditions in (27). A large final odd count by itself need not supply them.

### 5.1. Where the pieces stop

Start a fresh numerator $F$ and a fresh local length at zero. Stop at length $R$ or the first time $F\ge2^R$, whichever comes first. Use four consecutive pieces by this rule and leave the final suffix untouched. All four fit since they have length at most $R\le k$. For a piece starting at position $u$ write $\ell$ for its length, $q$ for its odd count, $n=P_{u+\ell}$ for its cumulative odd count and $M=4k-u$. The update after (9) shows that

$$
 0\le F<4\cdot2^R,\quad \ell\ge R/2,\quad
 3^q\le12\cdot2^R,\quad 3^n\le(12\cdot2^R)^4 .
\tag{29}
$$

Indeed at length $i$ we have $F_i+2^i\le3^i$ by induction, which proves the length bound for a short piece. Also $3^{P_i}\le3F_i+1$ in local coordinates. Multiply the bound on $3^q$ over the pieces already taken. Since $n-q\le u$ and $u\le3R$, (18) holds.

For $\ell=R$ take the cut $e=\ell$. Otherwise take $e$ immediately before a largest summand of $F$ in (9), choosing the first in a tie. Let $l=\ell-e$, and let $v$ be the count on the right, including the designated one if the piece is short. Then

$$
 \begin{aligned}
 F&=3^v F_{\rm left}+2^e F_{\rm right},\\
 e+\gamma v&\ge R-\log_2 R,\qquad
 v-\alpha l\ge\alpha(R-\ell-\log_2 R).
 \end{aligned}
\tag{30}
$$

For a short piece the designated term $2^e3^{v-1}$ is at least $2^R/R$. For a full piece $v=0$ and the first inequality is immediate.

Group the four pieces by their lengths, counts, cuts and counts on the right. There are at most $(k+1)^{16}$ lists of these data. Drop lists with no realization meeting (27). For each retained list, a single admissible realization establishes, for each piece,

$$
                         2^R\le R\,2^{(D-u)_+}3^n .
\tag{31}
$$

For a full piece use the prefix at its end. For a short piece, at each odd local position $i$ the corresponding summand in (9) is at most $2^i3^n/3^{P_{u+i}}\le 2^{D-u}3^n$. Sum at most $R$ terms. The quantities in (31) are fixed for that list. Thus (31) can be used even when a subsequent counting step admits other internal words. Since all but the first piece have $u\ge R/2$, only the first can have $(D-u)_+>0$.

### 5.2. Rounding a source coordinate

Fix one such list and the word in the final suffix. Denote by $[v]_q$ the representative in $[0,q)$ of a residue modulo $q$. Each piece contributes a circle coordinate and a bin index

$$
     Y_F=[-3^{-n}F]_{2^M},\qquad X_F=Y_F/2^M,\qquad
                  J_F=\lfloor 2^k X_F\rfloor .
\tag{32}
$$

In fact expanding the whole numerator and solving (9) for the initial residue gives $x/2^t\bmod 1$ as the sum of the four $X_F$ and a fixed suffix term $\xi$. The factor $2^u$ cancels $u$ binary places, and the factor from all odd letters after the piece cancels from the power of three. This gives the cumulative count $n$ in (32).

The sum of the four bin indices, increased by an integer multiple of $2^k$, must belong to the interval $2^{-3k}I-2^k\xi$ enlarged by four to the left. This allows at most $6(1+N2^{-3k})$ integers. For each one the congruence on the four indices is fixed, and a given word contributes at most one lift of its starting residue to $I$ for that integer. This last observation covers intervals longer than the full parity period.

Now take four copies of **one** piece with the same exterior data. Write $\partial V=V_1+V_2-V_3-V_4$ for the signed difference of any of their entries. Suppose $\partial J_F=0\bmod2^k$. In $Y_F=2^{M-k}J_F+B_F$ the remainders satisfy $0\le B_F<2^{M-k}$. Hence

$$
 \begin{aligned}
 W=\partial F&=2^M A-3^n B,\qquad B=\partial B_F,\\
 |B|&\le2\cdot2^{M-k},\qquad |W|\le8\cdot2^R .
 \end{aligned}
\tag{33}
$$

By (20) either $A=0$ or $W=0$. Both imply $3^n\mid W$. By (31),

$$
 W=3^n w,\qquad |w|\le8R\,2^{(D-u)_+},\qquad
 \begin{cases}
 \partial F_{\rm left}\equiv3^{n-v}w\pmod{2^e},\\
 \partial F_{\rm right}\equiv0\pmod{3^v}.
 \end{cases}
\tag{34}
$$

The last two statements follow from (30) since the other multiplier is a unit in each congruence. This is the step where the two primes can be used on disjoint sets of letters.

### 5.3. Why the nonzero differences matter

There are actual stopped pieces in the first position for which two distinct offsets occupy the same bin. For any integer $h\ge4$ take $n=h+1$, $R=\lceil\gamma n\rceil+2$ and $k=\lceil JR/(J-1)\rceil$. This gives exactly the required $R$ in (27)–(32). Start with the strings $100$ and $001$ in chronological order, append $h$ ones and complete to length $R$ with zeros. The two offsets are

$$
                9\cdot3^h-8\cdot2^h,\qquad
               12\cdot3^h-8\cdot2^h .
$$

Both are below $2^R$, so these are full pieces of the same shape. Both have prefix deficit at most three. At $M=4k$ the first starting residue is odd and the second is one less, since the offset difference is $3^n$. The bin width is even. Thus the residues lie in the same bin. Taking the other two copies equal gives $|W|=3^n$. Replacing the conclusion of (20) by $W=0$ in this argument would discard real collisions at arbitrarily large scales.

### 5.4. Two bounds at a fixed shape

Give the bits of each piece one of two product weights. The first uses bias $b$ throughout. The second uses $b$ up to the cut and $a$ after it. Take the **unnormalized** measure on the piece's allowed internal words, including the stopping and shape conditions. Push it to the bins, and let $E$ be the mass of four copies satisfying the bin collision. The two choices give, respectively,

$$
 \begin{aligned}
 E &\le C_k\,2^{(D-u)_+}2^{-d_2\ell},\\
 E &\le C_k\,2^{(D-u)_+}2^{-d_2 e-d_3\gamma v},\\
 C_k&=17(k+1)2^{16}3^{r_3},
 \end{aligned}
\tag{35}
$$

where $r_3$ is the certified ternary depth in (26).

To prove the first bound fix a possible $w$ in (34), reduce the equality modulo $2^\ell$ and use $F\equiv-3^q x_{\rm local}\bmod2^\ell$. The local count $q$ is fixed. Keep the multiplier $-3^q$ when enlarging the set of input residues to the entire binary law. Apply (25). For the second bound handle the first congruence of (34) by the same procedure at length $e$. For the second congruence read the last $l$ bits backwards through the $v$-th one. The positions of their ones, counted from one in this reversed string, are $s_1,\ldots,s_v$. Then

$$
           2^{-l} F_{\rm right}\equiv
             \sum_{i=1}^v3^{i-1}2^{-s_i}\pmod{3^v}.
\tag{36}
$$

Each gap list determines its right string at the prescribed length. The unused zeros carry probability at most one. Enlarge to all geometric gap lists and apply (25) with the ternary bias. For empty portions the bound also holds. Both tests enlarge only after the multipliers and the exact difference are fixed. The left and right tests in the split version now involve disjoint bits and their bounds multiply. Finally there are at most $17(k+1)2^{(D-u)_+}$ possible $w$.

Write $\beta_i$ for each of the four resulting measures on the bin group, and $E_i$ for its own collision mass. With the unnormalized Fourier transform, inversion and Hölder give

$$
 \|\beta_1*\beta_2*\beta_3*\beta_4\|_\infty
 \le \prod_{i=1}^4\left(2^{-k}\sum_\xi|\widehat\beta_i(\xi)|^4\right)^{1/4}
 =\prod_{i=1}^4 E_i^{1/4}.
\tag{37}
$$

Each measure can use its own one of the two tests. Equations (31) and (35) now account for $D/4$ in (28).

### 5.5. Choosing the biases

For $p>1/2$ put $h_p=-\alpha\log_2 p-(1-\alpha)\log_2(1-p)$ and $s_p=\log_2(p/(1-p))$. The negative log weight of a length-$l$ word with $v$ ones is $l h_p-s_p(v-\alpha l)$. Give the unused suffix bias $b$. For every realization meeting the terminal condition in (27), its negative log weight is at most

$$
 4k h_b-\omega z+
       \sum_{\rm split}\left((h_a-h_b)l-(s_a-s_b)(v-\alpha l)\right).
$$

The sum is over the portions to which the second test assigns bias $a$. This bound is independent of the suffix realization, so the suffix weights sum to one when taking the upper bound in (37).

Set $A_0=h_b-d_2/4$, $A_1=h_a-d_3/4$ and $c=\log_2((1-b)/(1-a))$. Reserve $4(k-R)h_b$ bits from the initial term and allocate $R h_b$ to each piece. Including the fourth roots in (35), the two possible exponents per piece, divided by $R$, are bounded by

$$
           A_0+(d_2/4)x,\qquad
         (e/R) A_0+(1-e/R)A_1-cx ,
        \qquad x=(R-\ell)/R,
$$

with an additional cost at most $(d_3/4+\alpha(s_a-s_b))\log_2 R$ **bits** for the second bound before division. Indeed substitute (30) and $l=R(1-x)-e$, using $h_b-h_a-\alpha(s_a-s_b)=-c$. The coefficient of the log error is below $0.3$.

Use upper enclosures for $h_b,h_a$ and lower enclosures for $d_2,d_3,c$. The first expression is evaluated as $h_b-(1-x)d_2/4$, and the coefficients of the two $A_i$ in the second are nonnegative. For the certified choices $A_1>A_0$ with these enclosures. The minimum of the two bounds is at most the intersection value obtained by dropping $(A_0-A_1)e/R$ in the second. Put

$$
 \begin{aligned}
 U_*&=A_1-\frac{c(A_1-A_0)}{d_2/4+c},\\
 \Lambda&=\frac43\left((1-1/J)U_*+h_b/J\right).
 \end{aligned}
\tag{38}
$$

For each list of shapes choose the better test for each piece, using the corresponding product weight both to count actual words and to estimate the collisions. All words of a given shape use the same biases.

For an explicit substitution at depth 25 one can use $h_b\le0.9500032276231$, $h_a\le0.9499582032027$, $c\ge0.0116503597389$ and the lower bounds in (26). These give $U_*\le0.7000798725387$ and $\Lambda<0.933443163$. At depth 24 one can use $\Lambda<0.933477865$ and the slightly weaker $\lambda=0.933478$. Summing over shapes and possible bin sums, the count is at most

$$
 2^{80}(k+1)^{20}(1+N2^{-3k})
                       2^{3\Lambda k+D/4-\omega z}.
$$

For clarity, the bin count costs a factor six apart from the displayed interval term, (35) costs $C_k$ after taking the four roots, the list count costs $(k+1)^{16}$, the log errors cost at most $(k+1)^{1.2}$, and rounding $R$ down costs at most four bits. These fit the displayed constants even for $r_3=25$. The certified margin $\lambda-\Lambda>10^{-7}$ absorbs the prefactor $2^{80}(k+1)^{20}$ for $k\ge2^{60}$, for example using $\log_2(k+1)\le2\sqrt k$ there. This proves (28). $\square$

One can reduce the arithmetic cutoff at a small cost in the exponent. With the same depth-25 inputs and $J=10000$, we have $Q=52000$ in (20) and $\Lambda<0.933473154$ in (38). Thus $\lambda=0.933474$ works in (28) with that choice of $J$. Even this lower cutoff is far beyond computation.

### 5.6. An endpoint estimate with no prefix conditions

A start which dropped below half and returned by the deadline passes the last height test. It is excluded from the survival count defining $U(N)$. There is a useful way to protect three of the four estimates when only the final height is given. Leave the last $k$ letters intact. Stop the other three pieces **backwards**. The last block has an exact binary test, and its odd count controls the one possible loss of ternary precision further back.

![The 36 parity bits of 27 split into four forward pieces and a suffix, or a prefix, three backwards pieces and a final nine-bit block.](supplement/pieces.png)

**Figure 1.** The same $36$ departures of $27$, with $k=9$, $R=8$ for illustration. Each row runs in chronological order. The colours within the stopped pieces show the cut for the split test. The upper row leaves eight unused letters. The lower row leaves five at the beginning. The labels give the local offsets from (9).

**Theorem 5.2.** Take $3k\le m\le11k$, $t=m+k$ and $u=m-3k$, with $m,k$ positive integers. In any interval $I$ of at most $2^m$ positive integers put $B_t(z)=\#\{x\in I:\Delta_t(x)\ge z\}$. For $z\ge-2$ write $\omega_p=\log_3(p/(1-p))$. Then

$$
 \begin{aligned}
 B_t(z)&\ll 2^{h_{0.615}u+3(0.93660)k-\omega_{0.615}z},\\
 B_t(z)&\ll 2^{h_b u+3\lambda k-\omega z}
                    &&\text{if }u\ge k/21 .
 \end{aligned}
\tag{38a}
$$

In particular the number of starts in an interval of length $N$ with $T^t x\ge x/2$ is $O(N^{0.93660})$ at $t=t_N$. For $m=\lceil\log_2 N\rceil$ it is $O(N^{0.93371})$ at $t=m+\lfloor21m/64\rfloor$ and $O(N^{0.94504})$ at $t=m+\lfloor m/10\rfloor$. The constants are effective.

**Proof.** Use $J,R$ from Theorem 5.1. On the $m$ positions before the terminal block, work from right to left. Stop each of three pieces when its length is $R$ or its offset is at least $2^R$, whichever comes first. Offsets are still defined with the bits in chronological order. Prepending a bit $w$ replaces $F$ by $2F+w3^q$ with $q$ the old local count. Since $3^q\le3F+1$, the completed offset is less than $5\cdot2^R$ and $3^q\le15\cdot2^R$ at completion. Equations (30) and (36) apply unchanged. There is an unused initial prefix. Condition on it as we conditioned on the final suffix in Section 5.2. In each shape also fix the number of ones of that prefix and of the last block. There are still only polynomially many shapes.

Use $M=t-i$ for a piece beginning at position $i$. We have $k\le M\le4k$ and the count $n$ through the piece is at most $12k$. The bin sums cost a constant since $t-k=m$. For each of the three stopped pieces (33) holds with $10$ in place of $8$. The proof of (17) works with $H\le2^{23k+4}$, since $3^{12}<2^{20}$. Indeed take $Q=40J$ and $k\ge J(2T_Q+40)$ to obtain $9Q+23k+4\le(k-R)Q$. This gives $3^n\mid W$.

Let $q_*$ count the ones on the last $k$ positions, and put $d=\gamma q_*-k$. If $j$ other stopped pieces follow the one under test, $0\le j\le2$. By the terminal condition,

$$
             \gamma n\ge 3k+u+z-d-j(R+4).
\tag{38b}
$$

For $j\le1$ this is at least $R$ for large $k$ because $d\le(\gamma-1)k$. For $j=2$ it is at least $R+u-d-10$. Thus the total loss in the log of the fourth-root bound from the number of possible differences is at most $(d-u)_+/4+O(1)$. More explicitly, $2^{4k+u}\le4\cdot3^n3^{q_*}(15\cdot2^R)^j$. With $W=3^n w$ and $|W|\le16\cdot2^R$, this gives $2^{k+u}|w|\le16384\cdot3^{q_*}$. For $j\le1$ we have $|w|\le16$, using $60\cdot3^k\le2^{2k}$ for $k\ge15$. These are the integer bounds used in the formal check. As in (31), the bound involves only shape data. For the terminal block $M=k$, so $J_F=Y_F$ and the bin collision is exactly $\partial F=0\bmod 2^k$. This is the full binary test at depth $k$ with the local count fixed, irrespective of the size of its offset.

Here is the bias calculation. Use a reference binary bias $p$, including on the unused prefix. On the last block keep $p$ when $d\le u$. When $d>u$ use $p'>p$ with $s_{p'}-s_p\ge\gamma/4$. Its contribution to the log cost in excess of the reference word weight, including the difference loss, is then at most

$$
 k(h_{p'}-h_p)-(s_{p'}-s_p)d/\gamma+(d-u)/4
                     \le k(h_{p'}-h_p)-u/4 .
$$

This choice is made at the level of a whole shape. The reference log cost is bounded by $(4k+u)h_p-\omega_p z$ before pricing the tests.

For the first line of (38a) take $p=0.615$, $p'=0.678$. Use the split test on all three stopped pieces with $p$ on both sides. The binary and ternary dimensions for $p$ exceed $0.9995$. The last binary dimension exceeds $0.9996$ at either bias. Here and in the next calculation the small numerical inputs are checked in Section 11.4. Each stopped piece gains at least $0.9995R/4-O(\log k)$ by (30), and $h_p<0.950733$, $h_{p'}<0.957108$. The coefficient of $3k$ after the tests, excluding the terms for $u,z$ and the polynomial, is therefore at most

$$
 \frac{3(0.950733)+0.957108-
          (3(0.9995)(1-1/J)+0.9996)/4}{3}<0.936597 .
$$

For the second line take $p=b$, $p'=0.689$ and use the better of the two tests of Section 5.5 on the stopped pieces. The binary dimension at $p'$ exceeds $0.999$, and $h_{p'}-h_p<0.011$. The extra cost when $d>u$, including the possible decrease in the binary dimension, is at most $(0.011+0.001/4)k-u/4\le0$. The last block with its reference cost has exponent $k A_0\le k U_*$. Thus the three stopped pieces and this block cost at most $3\Lambda k+O(\log k)$ in addition to $h_b u-\omega z$. The strict margins absorb all polynomial factors in both estimates. Bounded $k$ can be covered effectively since a nonempty event has $z\le(\gamma-1)t$.

Finally (9) gives $T^t x\le2^{\Delta_t}x+(3/2)^t$. Since $(4/3)\log_2(3/2)<0.8$, apart from $O(2^{0.8m})$ small starts the endpoint requires $\Delta_t\ge-2$. For $t_N$ apply the first estimate with $m=3\lceil(\log_2 N)/3\rceil$, $u=0$. For the two shorter times use $h_b<0.950004$ and $\lambda=0.933444$ in the second estimate. The exponents are at most $(h_b+63\lambda)/64$ and $(7h_b+3\lambda)/10$, respectively, up to bounded factors from integer rounding. $\square$

### 5.7. Arithmetic progressions of odd spacing

The radical argument distinguishes powers of three from unrelated large factors in the spacing. Let $d$ be odd, $1\le d\le N^C$ for fixed $C>0$, and put $d_*=\operatorname{rad}(d/3^{v_3(d)})$. In an arithmetic progression of $N$ positive starts $x=x_0+di$, $0\le i<N$, the number failing to halve by $t_N$ is

$$
                          O_C\left(d_* N^{1-g}\right).
\tag{38c}
$$

For $d\ge N^{1/3}$ the same bound applies to all starts with $T^{t_N}x\ge x/2$. Thus for a spacing which is a power of three, polynomial growth of the spacing is allowed at no cost in the exponent.

To prove this take $k=\lceil m/3\rceil$ and assume $d_*\le N^g$, as the other case follows from the cardinality. Decrease $R$ of Theorem 5.1 by $s=\lceil\log_2 d_*\rceil$. This leaves $R\ge k/2$ for large $k$. The coordinate is now that of $i$ modulo $2^{4k}$. The fixed translation has no effect, and each multiplier in (32) gains $d^{-1}$ modulo $2^M$. The collision equation becomes $W=2^M A-d3^n B$. In (16) the additional radical factor is at most $d_*$, already paid for by $s$. The log height is at most $(10+3\lceil C\rceil)k+4$ in bits. Taking $Q=20J(1+\lceil C\rceil)$ and $k\ge J(2T_Q+20(1+\lceil C\rceil))$ suffices by the same slack calculation. Thus $d3^n\mid W$. For the survival assertion use (31) with $D=2$, ignoring $O(k)$ small starts as in Section 2.3. For the endpoint assertion $d\ge2^R$ eventually, so the number of differences is bounded even without (31). The split tests use only the divisibility by $3^n$ and the list of exact differences. The extra log cost of shortening $R$ in (38) is $4(h_b-U_*)s\le s$ since $U_*\ge A_0$. The estimates for the half-height endpoint and polynomial absorption apply as before.

## 6. Arbitrary intervals and sparse changes

### 6.1. The uniform halving estimate and a lower obstruction

In what follows a fixed lower threshold in Theorem 5.1 can be absorbed by enlarging a constant effectively. Take $m=\lceil\log_2 N\rceil$, $k=\lceil m/3\rceil$ and $t=t_N=4k$. There are at most $8t$ starts below $8t$. On every other start failing to halve, (11) gives (27) with $D=2$, $z=-2$. Since $N\le 2^{3k}$ and $3k\le m+2$, this proves the upper bound for $U(N)$ in (4).

For the lower bound take $q=\lceil\alpha t\rceil$. At least $\binom tq/t$ of the $t$-letter words with $q$ ones have all prefix slopes $\Delta_i\ge0$. Rotate at a minimum of the partial sums of $\gamma w_i-1$ and use the nonnegative total. Any one rotation has at most $t$ preimages in this argument. Such words stay above the initial height by (11). Average over the starting point of an interval of length $N$ through a complete parity period. Each word contributes $N/2^t$ on average. Stirling's formula gives

$$
 U(N)\ \ge\ \frac{N}{t\,2^t}\binom tq
             \ \gg\ N(1+t)^{-3/2}2^{-(1-\theta)t}.
\tag{39}
$$

In particular even a perfect fourth moment at both primes would have little room to improve the halving power at this deadline.

The same calculation gives a comparison at equal deadlines. For any $1\le t\le h_m=4\lceil m/3\rceil$, use only the first $4k=4\lfloor t/4\rfloor$ letters. The discarded small inputs cost $O(t)$, and $3k\le m+2$. Equation (28) bounds the supremum at deadline $t$ by

$$
                         C N\,2^{-3g t/4}.
$$

Indeed $N>2^{m-1}$, so $1+N2^{-3k}\le9N2^{-3k}$, and bounded $k$ cost just an absolute constant. The averaging bound (39) applies at this $t$ too. At $t=m+\lfloor m/10\rfloor$, the deadline of [5], our exponent $1-33g/40=0.9450913$ improves $\theta-1/251=0.94597146\ldots$. Section 5.6 improves this same comparison further to $0.94504$ even with just the terminal test. At $t\le m$ the fair-binomial bound itself gives the optimal power, up to polynomial factors in $t$, by counting words with $P_t\ge\alpha(t-2)$ on complete periods.

### 6.2. The number of paths gaining height

Fix $0<\chi\le0.07$. Take an interval of length $2^m$, and a deficit $D\le0.04m+1$. The number of starts with some $t\le h_m=4\lceil m/3\rceil$ satisfying $\Delta_i\ge-D$ up to $t$ and $\Delta_t\ge\chi m$ is

$$
                         O\big((1+m)2^{(1-\chi)m}\big).
\tag{40}
$$

Up to time $m$, the gains $2^{\Delta_i}=3^{P_i}2^{-i}$ are a nonnegative mean-one martingale under uniform sampling on this interval. Its maximal inequality gives $2^{-\chi m}$ for the fraction. If $m<t\le h_m$, put $k=\lfloor t/4\rfloor$. Then $\Delta_{4k}\ge\chi m-2$, since $\gamma-1<2/3$. In (28), $D\le R/2$ eventually, $k\ge m/4-1$ and $3k\le m+2$. The upper bound per time is

$$
 O\left(2^{m-3g m/4+D/4-\omega\chi m}\right).
\tag{41}
$$

Here $3g/4-0.01+0.47\chi>\chi$ throughout the stated range. This proves (40). In fact the late contribution is exponentially smaller. The same calculation with a terminal requirement $\Delta_t\ge v-O(1)$, $v\ge0$, will be useful for higher levels, with $v$ in place of $\chi m$ in the term $-\omega\chi m$.

### 6.3. The cost of a visit to a locally sparse set

We give the logarithmic factor as well as the power. For $0<\delta=\delta(\sigma)\le0.07$ put

$$
 \beta=\frac{1}{2(1+\sigma)}=\frac{1+\delta}{4},\qquad
 V_m(\delta)=2^{(1-\delta)m}(1+m)^\beta .
\tag{42}
$$

Take any interval of length $2^m$. Up to time $h_m$ the following two counts are $O_{\sigma,K}(V_m(\delta))$ for the unmodified paths.

1. Count starts visiting $D$ before halving, including a visit at time zero.
2. Count distinct triples $(t,P_t,y)$ of visit date, odd count and site $y\in D$, allowing any path satisfying the prefix condition through that date with deficit at most $0.04m+1$.

For $\delta>0.07$ use the bounds at $0.07$ by increasing the allowed sparsity exponent. In the first count discard $O(m+1)$ small starts so the prefix condition holds with deficit two. In the second count no discard is needed. We can count first visits or all the specified visits for the upper bounds.

**Locating the relevant times.** Write $v=\Delta_t$ and $E_t=F_t/3^{P_t}$. For fixed $t,P_t$ the sites $y=2^v(x+E_t)$ lie in an interval of length at most $C2^{m+v}$ since $0\le E_t\le(t/3)2^{0.04m+1}$. This gives at most $C_K2^{\sigma(m+v)}$ possible marked sites. For the first count $E_t\le4t/3$ so each allows at most $1+4t/3$ starts. For the second count each contributes just one triple.

Put $\epsilon=\min(\delta/3,0.001)$. The range $v\le(\delta-\epsilon)m$ is negligible in both counts, even after all polynomial factors, because $\sigma(1+\delta)=1-\delta$. Above that range, times $m<t\le h_m$ are negligible by (41), since

$$
             3g/4-0.01+0.47(\delta-\epsilon)>\delta .
$$

For $t\le m$ and $v\ge(\delta+\epsilon)m$ the martingale bound in Section 6.2 suffices, allowing a polynomial for all possible times. We are left with $|v-\delta m|\le\epsilon m$ and $t\le m$. Here $t\gg_\delta m$ since $v\le(\gamma-1)t$.

**Counting in a strip of gains.** In this range the first $t$ bits have the exact fair law. Give each letter probability $3/4$ of being one, using a star to indicate the new measure. Each word of gain exponent $v$ has fair mass $2^{-v}$ times its new mass. The new drift is $v_+=3\gamma/4-1>0.188$. The binomial point probability of $P_t=q$, with $v=\gamma q-t$, is at most

$$
       C m^{-1/2}\exp\left(-c(t-v/v_+)^2/m\right).
$$

For example, on $1/2\le q/t\le7/8$ use Stirling's formula and the positive lower bound on the second derivative of the relative entropy. Outside this interval an exponential bound absorbs the prefactor after decreasing $c$.

For the first count sort the inputs further by $l=\lfloor E_t\rfloor$. For fixed $l,t,q,y$ there is at most one integer $x$, since $x=2^{-v}y-E_t$. Under the tilted law,

$$
 \Pr_*(P_t=q,\ \Delta_i\ge-2\ (i\le t),\ E_t\ge l)
                      \le C m^{-1/2}\exp(-c l).
$$

Indeed if $\Delta_j\ge j/16$ for all $l/4\le j<t$, formula (10) bounds $E_t$ by $(4/3)(l/4+1)+C_0$ with $C_0=1/(3(1-2^{-1/16}))$. For large $l$ this is less than $l$. The chance that $\Delta_j<j/16$ is at most $Ce^{-cj}$ by positive drift exceeding $1/16$. For $j\le t/2$ condition on the first $j$ letters. The remaining independent letters supply the factor $O(m^{-1/2})$ for the prescribed total. For $j>t/2$ take that factor out of the exponential by reducing $c$. Sum over $j\ge l/4$. For bounded $l$ the binomial point bound suffices.

Take the geometric mean of the two probability bounds. For the second count use just the point bound, setting $l=0$ without any condition on $E_t$. For either count the contribution at these fixed indices is at most a constant times

$$
 \min\left\{2^{\sigma(m+v)},\
       \frac{2^{m-v}}{\sqrt m}
           \exp\left(-c l-c(t-v/v_+)^2/m\right)\right\}.
\tag{42a}
$$

The two prefactors are equal at $w=\delta m-\beta\log_2 m$. Their common value is $A=2^{m-w}/\sqrt m$. Above $w$ use the second bound. Below $w$ take a geometric mean giving weight $\sigma/(2(1+\sigma))$ to the second. Thus (42a) is at most

$$
       C A\exp\left(-c'|v-w|-c'l-c'(t-v/v_+)^2/m\right).
$$

Group $v$ in unit intervals. For each interval and each $t$ at most one $q$ is possible because $\gamma>1$. Replacing $v$ by the left endpoint in the Gaussian costs just a constant and a decrease of $c'$. Summation over $t$ costs $O(\sqrt m)$ uniformly in the interval. Summation over $l$ and the intervals costs a constant. This proves the two bounds since $A\sqrt m\le V_m(\delta)$.

If no change occurs before the first halving, that halving is unchanged. Hence the modified failure count is bounded by the original count plus the first estimate above. When $\sigma\le7/8$, we have $\min(0.07,\delta)\ge1/15>g$, so the logarithmic factor is absorbed. In general $g_{\rm av}<0.07$, so the saving in the sense of supremal powers is at least the right side of (7).

### 6.4. A matching construction on far translates

We construct one locally sparse set for each $0<\delta=\delta(\sigma)\le g_{\rm av}$. There will be distinct marked sites, one per selected path, with no earlier encounters. Fix a constant $a\ge0$. It will be useful later to vary $a$. Use intervals of length $2^m$ starting at $2^{2m}$ and put

$$
 z_m=\delta m-\beta\log_2 m-a,\qquad t_*=\lfloor 2m/5\rfloor .
\tag{43}
$$

Consider the first strict crossing of $z_m$ by $\Delta_t$, at a date $t\le t_*$. Keep paths beginning with six ones and with $\Delta_j\ge j/16$ up to crossing. For every fixed $a$ and all sufficiently large $m$ there are between $2^{m-z_m}/20$ and $2^{m-z_m}$ such paths.

Indeed the first $t_*$ bits are exactly fair. Use the tilted law of Section 6.3. Conditional on the first six ones, the chance of ever breaching the line is less than $1/2$. The process $2^{-(\Delta_j-j/16)/2}$ is a nonnegative supermartingale since its expected step multiplier is $2^{17/32}(1+\sqrt3)/4<1$. One may use $2^{17/32}<29/20$, $\sqrt3<26/15$. Its value after six ones is $2^{-3(\gamma-17/16)}<1/2$. Under the same conditioning the chance of $\Delta_{t_*}\le z_m$ tends to zero since $(2/5)v_+>g_{\rm av}$. Thus for large $m$ the tilted probability of the required paths exceeds $0.45(3/4)^6$. On every stopped word the likelihood ratio is $2^{-\Delta_t}$ with $z_m<\Delta_t\le z_m+\gamma-1$. Since $(2/3)(0.45)(3/4)^6>1/20$, the claimed count follows.

Mark the sites reached on crossing. Throughout each selected prefix (10) gives $T^j x=2^{\Delta_j}(x+E_j)$ with $0\le E_j\le C_0$. We have $2^6>2C_0+2$, using $2^{-1/16}<31/32$. The selected starts lie in one class modulo $2^6$. At any one final gain their images are thus distinct and spaced by at least $2^{z_m}$. Distinct gains $3^q/2^t$ up to $t_*$ differ by at least $2^{-t_*}$. The corresponding image intervals are separated by at least

$$
        2^{2m-t_*}-O(2^{m+z_m})>2^{1.4m}
$$

for large $m$. This applies also to any earlier selected state compared with a final one, since their gains lie on opposite sides of the crossing threshold. In particular no selected path has already visited a mark of this scale.

We check local sparsity at every interval length $R$.

- For $R\le2^{0.47m}$ use the spacing. It gives $O(1+R2^{-z_m})=O_{a,\sigma}(R^\sigma)$ since $0.47(1-\sigma)<\delta$.
- For $2^{0.47m}<R\le 2^{m+z_m}$ at most one final gain meets the interval. It fixes $t,q$ by unique factorization. The preimages lie in an interval of length $O(R2^{-z_m})$. Since $0.47-\delta>0.4$, each parity word occurs there at most $C R2^{-z_m-t}$ times. Also $t\gg_\delta m$. By the binomial point bound at fixed $t,q$ under the tilt, at most $C_\delta 2^{t-z_m}/\sqrt m$ such words are possible. This gives $O_\delta(R2^{-2z_m}/\sqrt m)=O_{a,\sigma}(R^\sigma)$, since $2^{(1-\sigma)(m+z_m)-2z_m}/\sqrt m=2^{(1+\sigma)a}$.
- Up to $R=2^{1.4m}$ the total for the one possible gain is $O_\delta(2^{m-z_m}/\sqrt m)=O_{a,\sigma}(2^{\sigma(m+z_m)})$ by the same point bound in the whole initial interval. Above $2^{1.4m}$ use the total $2^{m-z_m}$, which is $O_\sigma(2^{1.4\sigma m})$ for sufficiently large $m$.

Take the union over $m,2m,4m,\ldots$ starting sufficiently far out. Scales with $2^{1.4m}\le R$ give a geometric sum $O_\sigma(R^\sigma)$. Among larger scales an interval of length $R$ meets at most one band of marks, since their locations are of order $2^{2m+z_m}$. The selected paths on different scales avoid each other's marks as their sites lie between $2^{2m}$ and $O(2^{2m+z_m})$.

Freeze the marked sites. Each selected input fails to halve, and all of them have distinct images at every common time after $t_*$. This gives a lower bound of order $V_m(\delta)$ along the chosen intervals. It also gives the upper restriction $\delta$ on the possible saving in (7). The unmodified map itself belongs to the allowed family, which completes the proof of (7).

![Distribution of 113 first crossing dates at length 1024, with counts divided by their predicted order at six lengths.](supplement/dates.png)

**Figure 2.** Take $\delta=1/16$, $\beta=17/64$, $a=0$ in (43). The selected paths at $m=1024$ cross on 113 different dates. The right column gives their fraction among all starts multiplied by $2^{z_m}$ for six choices of $m$. The program `marked.py` counts the first crossings by integer recursion. In particular $\Delta_t>z_m$ is equivalent to $3^{64P_t}m^{17}>2^{64t+4m}$. The plot uses `clocks.csv` and `marked.csv`.

### 6.5. Compression at a common time

We use the same high-gain calculation to control **different** endpoints. Set

$$
 b_0=1,\qquad
 d_i=\frac{b_i-\lambda}{3/4+b_i},\qquad
 b_{i+1}=b_i(1-d_i)=\lambda+\tfrac34 d_i .
\tag{44}
$$

Here the subscript on $b_i$ distinguishes it from a bias. In the first thirteen iterations $0<d_i<0.04$, and

$$
                 b_{13}<\lambda+0.000002=1-\eta .
\tag{45}
$$

These are rational comparisons. For maps with local sparsity put $\chi=\min(\delta(\sigma),0.07)$. Write $\mathcal D$ for the set of changed sites to distinguish it from the integer deficit $D$. With the same definition of the odd-departure label for a modified map, we claim

$$
       G_{i h_m}(2^m;\widetilde T)
          \ll_{i,K} (1+m)^i2^{b_i m}+V_m(\chi),
                 \qquad 0\le i\le13 .
\tag{46}
$$

The implied constants may also depend on $\sigma$. A fixed labelled pair at one time determines the pair at every later fixed time. Thus $G_t$ is nonincreasing in $t$, also for a modified map.

Start the induction with the trivial cardinality bound. For the next step use $D=\lfloor d_i m\rfloor$ and run up to $h_m$, stopping at the first breach of $\Delta_s\ge-D$ or the first changed site. Up to either time the word is genuine. Paths without either stop are bounded by (28) with $z=-D$, at cost $O(2^{\lambda m+3D/4})$.

If a changed site is reached first or at the breach, count the distinct triples of arrival time, odd count and site. These suffice for the subsequent deterministic continuation. Allowing $D+1$ since the first breach has size at most one past the boundary, the second estimate of Section 6.3 gives $O_{\sigma,K}(V_m(\chi))$ for these triples.

At a breach $s$ before any change the last letter is zero. We have $-D-1\le\Delta_s<-D$, so $s$ fixes $P_s$ because $\gamma>1$. By (10),

$$
 2^{-s} F_s=\frac13\sum_{j<s,\ w_j=1}2^{\Delta_s-\Delta_j}
             \le s/3.
\tag{47}
$$

For that $s$ the images lie in an interval of at most $2^{m-D+1}$ integers for large $m$. The remaining time from $(i+1)h_m$ after subtracting $s$ is at least $i h_{m-D+1}$ once $D\ge1$. Apply the induction hypothesis to this interval, adding the fixed old odd count. There are only $O(m+1)$ possible breach times. The first term in (46) absorbs the factor $O(m+1)$ in passing from $i$ to $i+1$, since $b_i(1-d_i)=b_{i+1}=\lambda+3d_i/4$. For the second term use $(m+1)V_{m-D+1}(\chi)\ll_i V_m(\chi)$, since $D=d_i m+O(1)$ with $d_i>0$. Thus this part incurs no additional logarithmic power. All finitely many small scales are covered by increasing the constant.

Now $13h_m\le18m$ for sufficiently large $m$. When $\sigma\le7/8$, both $b_{13}$ and $1-\chi$ are strictly below $1-\eta$, and the polynomial factor is absorbed. This gives the second bound of (4) including the unmodified case. For $\delta\le\eta$ the second term in (46) dominates. The matching number of distinct images is supplied by Section 6.4 on infinitely many translated intervals. This proves the local assertions of Theorem C.

Finally, in a segment of pairwise distinct states discard the last $18m$ entries. From every remaining entry in a given interval the image after $18m$ steps is still on the segment and these images are distinct. Apply the labelled bound and restore the discarded entries. Summing the resulting estimates over dyadic bands above $B$ gives the asserted correction bound in Theorem A. $\square$

## 7. Passage on the scale of the initial bit length

Write $I_j=[2^j,2^{j+1})\cap\mathbb N$ and $\tau_B(x)=\inf\{i\ge0:T^i x<B\}$. This section uses only Theorem 5.1 and elementary counts. We first keep a polynomial in the initial bit length $M$. Removing that polynomial uniformly for arbitrarily large $M$ will require a separate argument.

### 7.1. Counting origins of a landing

Fix $M\ge j$. Suppose $x\in I_M$ first enters $I_j$ at $y$ from above, at time $s\le H\le2^j$. We allow the initial time when $M=j$. All earlier heights are at least $2^{j+1}$, since a downward step reduces a positive value by at most a factor of two. Thus by (11), with $q=q_s(x)$,

$$
 x\le 2^s y/3^q
           \le x\exp(s/(3\cdot2^{j+1}))
           \le x(1+s/2^j).
\tag{48}
$$

For a fixed $s,y$, the middle expression is between $2^M$ and $2^{M+2}$, allowing at most two values of $q$. For each, $x$ lies in a single interval of length $O(s2^{M-j})$. After summation over $s$ the number of starts per landing is $O((H+1)^2 2^{M-j})$. This estimate uses the first crossing, so it does not depend on how long the orbit may later stay near $y$.

### 7.2. A decreasing sequence of attempted drops

**Lemma 7.1.** For integers $1\le L\le M$,

$$
 \#\{x\in I_M:\tau_{2^L}(x)>144M\}
                \ll (M+1)^3 2^{M-g_1 L}.
\tag{49}
$$

**Proof.** Bounded $L$ and the range $144M>2^L$ follow by counting all inputs. We can thus take $L$ large. At the first entry in octave $j\ge L$, try to fall below $2^{j-d_j}$ within $h_j=4\lceil j/3\rceil$ shortcuts, where

$$
 d_j=\left\lfloor (j-L)/12+10^{-6}L\right\rfloor .
\tag{50}
$$

End the whole procedure on dropping below $2^L$. If there is no drop of either kind in a trial, all sites in it are at least $2^{j-d_j}$ and at least $2^L$. Hence the real correction through the trial has multiplicative factor at most $\exp(h_j/(3\cdot2^L))<2$. From an initial value below $2^{j+1}$ the slope deficit is at most $d_j+2$ at every prefix. This is below $R/2$ in Theorem 5.1 at $k=\lceil j/3\rceil$ for large $j$. With the same terminal allowance, (28) bounds the number of failing initial sites in this octave by $O(2^{\lambda j+3d_j/4})$.

If the trial succeeds and another is needed, the next octave is $j-d_j-1$. The new site is at its **original first entrance** into that octave, because we stop immediately on crossing. Let $w=(M-L)/L$. From trial to trial the quantity $(j-L)+12\cdot10^{-6}L$ decreases by at least a factor $12/11$, in the sense that the next value is at most $11/12$ times the preceding one. The number of trials, including a possible final failure, is at most

$$
 1+\frac{\ln(1+w/(12\cdot10^{-6}))}{\ln(12/11)}
                 \le 1+12(8.51+6.7w).
$$

For the last inequality use $\ln v\le 9.5+ve^{-9.5}-1$, $e^{9.5}>12500$ and $\ln(12/11)>1/12$. Also $\sum(j-L)\le12(M-L)$ by geometric decrease of the unshifted excess. It follows that $\sum j\le104M$. For large $L$, $h_j\le1.35j$, so the entire budget is below $144M$.

Thus every counted start has a failing trial. By (48) its contribution at a particular $j$ is at most a constant times

$$
 (M+1)^2 2^{M-j}2^{\lambda j+3d_j/4}
 \le (M+1)^2 2^{M-g_1 L-(g-1/16)(j-L)} .
$$

Here $g-1/16>0$. Summing proves (49), with a spare polynomial factor. $\square$

### 7.3. A finite estimate for arbitrary landing sets

Let $A\subset I_j$, $M\ge j$ and $H\ge144M$. For uniform $x$ on $I_M$,

$$
 \Pr\{\rho_j>H\ \text{or}\ (\rho_j<\infty,\ T^{\rho_j}x\in A)\}
       \ll (H+1)^3\left(2^{-g_1j}+|A|2^{-j}\right).
\tag{51}
$$

For $M>j$ bound failure to arrive by (49) at $L=j+1$. For arrivals by the deadline use (48) when $H\le2^j$. Otherwise the right side already covers probability one. The case $M=j$ is immediate. Conditioning the start to be odd costs at most a factor two. We will apply (51) at an intermediate scale whose size depends on the landing octave, and use a different argument above it.

## 8. Removing the initial scale from the constants

We need an estimate for passing through very large heights with an arbitrary test left to perform at a lower level. The argument will give the factor (5). All constants in this section can be taken effective using the majorant theorem in [17]. We do not give numerical values for those constants.

### 8.1. An effective estimate with the clock retained

For sufficiently large $v$ write

$$
 \Psi(v)=\frac{(\ln v)^2\ln\ln v}{(\ln\ln\ln v)^2},
 \qquad \mathcal E_c(v)=e^{-c\Psi(v)}.
\tag{52}
$$

We use positive constants $c$ which can decrease. Changes of the argument by fixed positive factors, multiplication by fixed powers of $v$, and summation over larger integer arguments are absorbed by such a decrease. For summation, split the exponential in half, use eventual monotonicity on one factor and a bound by $v^{-2}$ on the other.

In this section the gaps have probabilities $2^{-e}$ for $e\ge1$. Let $s_r$ be their total and let $Z_r$ denote (21), viewed also as a positive real sum or reduced at a larger ternary precision. For $z$ modulo $3^{r+1}$ put

$$
 f_{r,t}(z)=3^{r+1}\Pr(Z_r\equiv z\bmod 3^{r+1},\ s_r=t).
$$

Let $[f]_r$ average over the three lifts of each residue modulo $3^r$. Use the mean absolute norm on the group. We claim, for some effective $c>0$,

$$
             \sum_t\|f_{r,t}-[f_{r,t}]_r\|_{1,\mathrm{av}}
                           \ll \mathcal E_c(r).
\tag{53}
$$

The superpolynomial analogue is [15, Theorem 6]. We explain why the stronger majorant of [17] applies even with one more digit than gaps.

Write $e_N(z)=\exp(2\pi i z/3^N)$. For $3\nmid\xi$,

$$
 \sum_t\left|\mathbb E\left[e_N(\xi Z_{N-1})
                   \mathbf1_{\{s_{N-1}=t\}}\right]\right|
                     \ll \mathcal E_c(N).
\tag{54}
$$

Group adjacent gaps into pairs starting at the first gap and condition on the pair sums and any unpaired last gap. The total clock is then fixed and the internal pair choices are independent. The earlier sums in (21) do not depend on the choices in a later pair, and changes within a pair affect only its first summand. At pair $i$ with sum three the two equally likely orders give a phase difference, in turns, of

$$
              \frac{\xi 3^{2i-2}2^{1-s_{2i}}}{3^N}\pmod 1
$$

with the power of two evaluated modulo $3^N$. If its distance to the nearest integer exceeds the small fixed $\varepsilon$ in [16, Section 2], the conditional factor has absolute value at most $\cos(\pi\varepsilon)\le e^{-\varepsilon^3}$. Bound all other factors by one. After averaging, this product is the majorant of [16, (2.2)] up to deletion of at most one final pair. Indeed the successive pairs of sum three, together with their cumulative sums, are exactly the renewal positions in that definition. One can extend to $N$ gaps and lose at most $e^{\varepsilon^3}$. Since the total is fixed before taking absolute values, the same bound applies to the sum in (54). Use [17, Theorem 1], specifically its statement for the white-point majorant.

For (53) put $q=r+1$, $l=\lfloor0.85 q\rfloor$. Retain prefix totals $h=s_l$ between $\lceil\gamma q\rceil$ and $3q$ and suffix totals at most $3q$. The probability discarded is exponentially small by the geometric moment generating function, since $1.7>\gamma$. Also restrict the real $Z_l$ to be at most $V=\exp(c_0\Psi(q))$ for a sufficiently small fixed $c_0>0$. Here $\mathbb E Z_l=l/3$ since $\mathbb E 2^{-e}=1/3$, so the removal costs at most $l/(3V)$.

Let $P_h$ be the prefix mass at exact time $h$ and precision $q$ with this restriction. At fixed $h$, the integers $2^h Z_l$ distinguish all the gap lists. In increasing order of powers of two, the first valuation reveals the last gap by subtracting the known last term $3^{l-1}$ and taking the valuation of the remainder if $l>1$. Divide by the recovered power and repeat, using the total for the remaining first gap. Since the integers are at most $2^h V$ and each list has mass $2^{-h}$, we get

$$
 \max_z P_h(z)\le 2V\,3^{-q},\qquad
                  \sum_h\sum_{\xi\bmod3^q}|\widehat P_h(\xi)|^2\le2V .
\tag{55}
$$

The second estimate uses unnormalized transforms and Parseval, since the sum of all the masses is at most one. At a primitive frequency the suffix has conductor $q-l$, gap count $q-l-1$, and a frequency multiplied by the unit $2^{-h}$. At each suffix total its Fourier transform is bounded by (54). For a given combined total, sum the products of prefix and suffix transforms over $h$. The square sum norm over primitive frequencies is at most $C\sqrt{qV}\,\mathcal E_{c'}(q)$ by Cauchy–Schwarz and (55), for $c'>0$ independent of $c_0$. There are $O(q)$ retained total clocks. Subtracting the projection in (53) leaves precisely these frequencies. The physical sum of absolute masses is bounded by this square sum norm by Cauchy–Schwarz and Parseval. Choose $c_0<c'$, restore the discarded masses at a cost of at most twice their total, and obtain (53).

### 8.2. Cancellation on a high interval

Let $\mathcal O$ denote the positive odd integers and $Sx=(3x+1)2^{-e(x)}$, $e(x)=v_2(3x+1)$, for $x\in\mathcal O$. Let $E_r(x)$ be the number of shortcut steps through $r$ odd steps. Fix $0<\kappa\le1/12$ and let $r=\lfloor\kappa m\rfloor$. For every subinterval $I$ of $I_m$ and any function $a$ on the residues modulo three of sum zero and magnitude at most two,

$$
 \sum_{y,t}\left|\sum_{\substack{x\in I\cap\mathcal O\\
                     S^r x=y,\ E_r(x)=t}}\frac{a(x)}x\right|
                        \ll_\kappa \mathcal E_c(m).
\tag{56}
$$

Here is the signed transport argument [18, Lemma 4.1] with (53). Each prescribed list of gaps of total $t$ fixes one odd class modulo $2^{t+1}$. For one gap this is $3x+1\equiv2^e\bmod2^{e+1}$, and advancing through the class advances the image by six, which traverses the odd classes modulo any prescribed power of two. This proves the statement by induction. The frequencies up to total $m-1$ on a full octave are exactly the independent geometric ones, including the remaining probability by subtraction. Discard totals above $\lfloor m/2\rfloor$ at exponentially small absolute cost even on a subinterval, by the geometric exponential bound. On the remaining paths all intermediate heights are at least $2^{m/2}$. Replacing $1/x$ by $3^r2^{-t}/y$ therefore costs $O(m2^{-m/2})$ in total by (11).

Read the gap list in reverse order. The image interval is $3^r2^{-t} I+Z_r$ and the input class $j\bmod3$ gives exactly the restriction $y\equiv Z_r+3^r2^{-t}j\bmod3^{r+1}$ on odd sites in that interval. Indeed the inverse formula is $x=2^t(y-Z_r)/3^r$, and reducing successively modulo three recovers the legal inverse steps. Replace the interval by $3^r2^{-t}I$. As $0\le Z_r<3^r$, the spacing $2\cdot3^{r+1}$ of odd sites in the class makes the endpoint cost $O(2^{-m})$ per list and class. There are at most $2^{\lfloor m/2\rfloor}$ lists. On the common interval the signed mass is

$$
 \frac1{3y}\sum_{j=0}^2 a(j) f_{r,t}(y-3^r2^{-t}j).
$$

It vanishes upon replacing $f$ by $[f]_r$. The absolute error summed over $y$ is bounded by a constant times the mean norm of this difference, since the ambient octave begins at $3^r2^{m-t}\gg3^{r+1}$. Apply (53) after summing over clocks. This proves (56).

### 8.3. A uniform bound on all higher octaves

The following observation avoids a dependence on the largest sampled integer. Suppose $b$ is large, $0\le f\le1$ on $\mathcal O$ and

$$
 \sum_{\substack{x\le 2^{(1+\xi)b+1}\\x\in\mathcal O}}
                   f(x)/x\le E,\qquad
 f(x)=f(Sx)\quad(x>2^b,\ x\notin\mathcal D).
\tag{57}
$$

Here $\xi>0$ is fixed, and $\mathcal D$ has $O(2^{(1-\zeta)m})$ elements per octave $I_m$ above $2^b$ for some fixed $\zeta>0$. On every octave the mean of $f$ over odd inputs is $O(E+\mathcal E_c(b))$.

For $m>(1+\xi)b$ take a shortcut budget $H=\lfloor\delta_0 m\rfloor$ with $\delta_0$ sufficiently small in terms of $\xi,\zeta$. Then $m-H>b$ with a growing margin. Heights from this octave through $H$ steps are below $2^{m+H+1}$ and above $2^b$. There are at most $2^i$ preimages of a site in $i$ shortcuts. The fraction seeing $\mathcal D$ during that time is exponentially small, by summing $2^i$ times the exceptional counts on the possible octaves and dividing by $2^m$. Take $r=\lfloor\kappa m\rfloor$ with $\kappa<\delta_0/5$. The fraction with $E_r>H$ is exponentially small too. Hence except on that small fraction $f(x)=f(S^r x)$. Pair (56) with this bounded function of the output. Summing over high octaves and using (57) on the lower ones gives

$$
 \left|\sum_{x\in I\cap\mathcal O}a(x)f(x)/x\right|
              \ll E+\mathcal E_c(b)
\tag{58}
$$

on arbitrary finite intervals, for the functions $a$ of (56).

For completeness use the boundary calculation of [19, Lemma 3.1]. Put $d(x)=3x/(3x+1)$ and $h(y)=\sum_{e\ge1}3\cdot2^{-e}\mathbf1_{2^e y\equiv1\bmod3}$. With all sums over odd sites, changing variables in the last term gives

$$
\begin{aligned}
 &\sum_{y\le X}(h(y)-1)f(y)/y+
       \sum_{x\le X}\big(f(x)-d(x)f(Sx)\big)/x\\
 &=\sum_{e\ge1}2^{-e}\sum_y
       \frac{3\mathbf1_{2^e y\equiv1\bmod3}f(y)}y
          \left(\mathbf1_{y\le X}-\mathbf1_{y\le(3X+1)2^{-e}}\right).
\end{aligned}
\tag{59}
$$

Write $\epsilon=E+\mathcal E_c(b)$, reducing $c$ when necessary. The first sum on the left costs $O(\epsilon)$ since $h-1$ is $-1,0,1$ on the residues in order. Below the cutoff $2^b$ the second sum is $O(E)$ by (57), since $Sx\le2^{b+1}$ and the incoming weights $d(x)/x$ at $y$ sum to $h(y)/y$. Above the cutoff, the reciprocal cost of the sparse defects and the sum of $(1-d(x))/x$ are exponentially small in $b$.

Replace the second endpoint on the right by $3X2^{-e}$, at cost $O(E+2^{-b})$ after the geometric sum, as at most one site changes per $e$. Replace $3\mathbf1$ by one using (58). Writing $G(t)=\sum_{x\le\exp(t)}f(x)/x$, the resulting equation and its translate by $-\ln2$, subtracted with weight $1/2$, give

$$
          G(t)-\tfrac12 G(t-\ln2)-\tfrac12 G(t+\ln(3/2))
                    =O(\epsilon)
\tag{60}
$$

uniformly. Let $V=\sup_t(G(t)-G(t-\ln2))$, finite by harmonic summation. Iterate (60) a fixed $N$ times. The shift $Z$ is the sum of $N$ equally likely independent increments $-\ln2$ or $\ln(3/2)$. These have negative mean. Choose $N$ so that $(N+1)\Pr(Z>-\ln2)<1/2$ by the binomial bound. Then $G(t+Z)\le G(t-\ln2)$ outside that event and always $G(t+Z)\le G(t-\ln2)+(N+1)V$. Thus $V\le V/2+O(N\epsilon)$. Comparing reciprocal and counting weights on an octave proves the observation.

## 9. First landings, sparse targets and sharpness

### 9.1. The upper part of a long descent

We first use (57) to get from an arbitrarily high octave down to a large intermediate floor $Y=2^b$. Uniformly on higher odd input octaves, the probability of visiting any given power-sparse set of odd integers **before** reaching an odd site at most $Y$ is

$$
                              O(\mathcal E_c(b)).
\tag{61}
$$

Here power-sparse means $O(2^{(1-\zeta)m})$ sites in each octave $m\ge b$, with fixed $\zeta>0$. As always, a path which never lands is tested for its whole duration.

Take $f$ to be this visit indicator, with value zero on sites at most $Y$. Away from the marked sites it is invariant on odd starts above $Y$. To verify the smallness hypothesis in (57), choose a small $\delta_0$ in terms of $\zeta$ alone. In octave $m\ge b$ the first $\lfloor\delta_0 m\rfloor$ shortcut steps see an exceptional site with exponentially small probability by the preimage count of Section 8.3. For $\kappa<\delta_0/5$ and $r=\lfloor\kappa m\rfloor$, we have $1.9r\le E_r\le2.1r$ outside an exponentially small fraction by the binary budget and geometric tails. If no landing occurred, the new log height is at most

$$
          m+1-(1.9-\gamma)r+O(r/Y).
$$

Choose $\xi$ sufficiently small compared to $\kappa$. This height is below $b$ whenever $b\le m\le(1+\xi)b+1$ for large $b$. Thus the lower octaves in (57) cost only an exponentially small total, proving (61).

On every octave $v\ge b$ mark the odd starts for which the next $r=\lfloor v/6\rfloor$ odd steps use a total outside $[1.9r,2.1r]$. Also mark the sites with $e(x)>v/2$. These form a power-sparse set, by the gap law up to total $v-1$ and the single-gap congruence. Off the exceptional event in (61), from octave $M\ge b$ a first odd landing at or below $Y$ occurs within $10M$ shortcuts. Indeed each completed block before a landing decreases log height by at least $0.30r$ for large $b$. The sum of the completed $r$ is at most $(M+1)/0.30$. A final block uses at most $(M+1)/6$ odd steps, with the same upper bound of 2.1 on its full average division time. This proves the deadline, since an infinite succession of completed blocks is impossible. Also this first odd landing from above $Y$ exceeds $2^{b/2}$, by the bound on the last departing gap.

### 9.2. Proof of Theorem B

Fix the target octave $I_j$, take $j$ large, and let $b$ be the least multiple of four at least

$$
                  \exp\left(C_0\sqrt j\,
                              \frac{\ln\ln j}{\sqrt{\ln j}}\right).
\tag{62}
$$

Then $\Psi(b)\sim C_0^2 j/2$. Choose the fixed $C_0$ large enough to make the errors in (61) and Section 8.3 for the applications here at most $O(2^{-2j})$. This choice is effective using [17]. In particular $b/2>j+1$ eventually.

On odd sites at most $2^b$ let $f$ indicate failure to reach below $2^{j+1}$ by shortcut time $H=180b$, or first entrance below it in $A$. On higher odd sites extend $f$ by its value at the first odd landing at or below $2^b$, taking one if there is no such landing. Above $2^b$ we have $f(x)=f(Sx)$.

If $f(x)=1$, the same failure or assigned entrance occurs from $x$ itself with horizon $H$. To check the only boundary issue, every odd state before the intermediate landing is above $2^b$. The intervening even runs are decreasing. If the intermediate landing itself is in $A$, it is at least $2^j$, so even its immediate predecessor on the final descent was at least $2^{j+1}$. If the intermediate landing is below $2^j$, its value of $f$ is zero. This proves the assertion in all cases.

On all octaves $M\le 5b/4$ we can therefore use (51), since $H\ge144M$. Below $I_j$ the indicator is zero. The low harmonic sum in (57) with $\xi=1/4$ is bounded by

$$
               C(b+1)^4\left(2^{-g_1j}+|A|\,2^{-j}\right).
\tag{63}
$$

Use (57)–(60) to obtain the same bound up to $O(2^{-2j})$ on every higher odd octave. From $M>5b/4$ the intermediate landing occurs by $10M$ and is above $2^{j+1}$ except with the error in (61). Thus there has been no earlier crossing of the target threshold, and $10M+180b\le154M$. Failure by $160M$ or entrance in $A$ now forces $f=1$. For $M\le5b/4$ use (51) directly at $160M$.

For the full integer octave, split by the number $a$ of initial halvings. When $a<M-j$ the odd part is uniform on the odds of $I_{M-a}$, and $a+160(M-a)\le160M$. When $a\ge M-j$ the first entrance is at time $M-j$ with at most one original input per assigned site. This last case includes $M=j$. The polynomial in $b$ fits (5), proving (6). For the assertion at a real floor $B$ take $j=\lfloor\log_2 B\rfloor-1$ and sum over the initial octaves through $X$. The factor (5) is absorbed by the strict margin $g_1-\eta$. Bounded $j$ can be handled by the trivial bound. $\square$

### 9.3. A mark at an arbitrary date

For $v\ge0$ consider starts in $I_j$ which reach height at least $2^{j+v}$ before first falling below $2^j$, or which never fall below $2^j$. Their proportion is at most

$$
                 C(j+1)^2(2^{-g j}+2^{-v}).
\tag{64}
$$

By (28) at deficit two we may discard all paths staying above the octave floor through $h_j$, at cost $O(2^{-gj})$ in proportion. It remains to count hits by $h_j$ before falling. Until a hit all states are at least $2^j$, so the prefix deficit is at most two and the terminal gain is at least $v-2$ for large $j$. Up through time $j$ the martingale bound applies. After $j$ use (41) with $v$ in place of $\chi j$ and deficit two. The inequality $3g j/4+\omega v\ge\min(g j,v)$ proves (64).

Let $D$ now be a set with the octave count in Theorem C. In $I_j$ take $A_j$ to consist of starts failing to fall below $2^j$ by $h_j$ or visiting $D$ before that first fall. Put $\delta=\delta(\sigma)$. Use (64) at $v=\delta j$. For the lower marks there are $O_{\sigma,K}((1+j)2^{\sigma(1+\delta)j})$ targets through height $2^{(1+\delta)j}$. For a fixed target and a fixed time $t\le h_j$ before the fall, the same calculation as (48) gives $O(1)$ possible odd counts and $O(1+j)$ starts per count, since here the prior sites are at least $2^j$. More explicitly, $2^t y/3^{q_t}$ lies between $x$ and $x\exp(t/(3\cdot 2^j))$, with $x\in I_j$. Since $\sigma(1+\delta)=1-\delta$,

$$
               |A_j|\ll_{\sigma,K}(1+j)^3
                                 2^{(1-\min(g,\delta))j}.
\tag{65}
$$

Take $L=\lfloor\log_2 B\rfloor$. Every path from octave $M\ge L$ visiting a mark before dropping below $2^L$ has a first entrance in some $A_j$, $L\le j\le M$. Indeed the running minimum octave at that date supplies $j$. At every earlier entry the orbit can leave its current range by jumping upwards, but to enter a lower octave it must pass the intervening octaves one by one. It therefore suffices to count the first entrance below each threshold.

Apply (6) to these sets and also to failure to pass below $2^L$ by the deadline. The sum from $j=L$ to infinity costs $O_{\sigma,K}(\mathcal L_C(L)2^{-\min(g_1,\delta)L})$. To see this, sum first through $2L$, where enlarging $C$ absorbs the polynomial and the change of argument, and then use $\mathcal L_C(j)(1+j)^3\le 2^{j\min(g_1,\delta)/4}$ eventually on the remaining tail. Summing over original octaves proves (8). For $X<B$ there is no qualifying start. If the original path avoids marks until its drop, the modified path agrees up to that drop. Conversely freezing a site reached while still above the floor prevents all subsequent descent through the floor.

As an application, take a family of marked targets each of whose least positive visiting sources is at least $B$, with no bound on the visiting clock. Every intermediate site en route to one of these targets is itself a source. Thus all visitors to the family are covered by (8). At exponent $7/8$ even an individual target has at most $O(XB^{-\eta})$ visitors through $X$ if it has no source below $B$. The estimate alone does not force enough visitors to a prescribed target to give such a source.

### 9.4. A matching construction for the octave condition

Suppose $0<\delta\le g_1$. Under independent fair letters the gain $2^{\Delta_t}$ has expectation one. Tilt each odd probability to $3/4$, writing $\Pr_*$ for this new law. For a stopped word the ratio of its fair probability to its tilted probability is $2^{-\Delta_t}$. Under the tilt the drift of $\Delta_t$ is $v_+$ from Section 6.3. Its reciprocal gain $2^{-\Delta_t}$ is a martingale.

From a uniform integer in $I_m$ take the first crossing of $\Delta_t>\delta m$ before any negative partial sum, by time $m$. The tilted probability is bounded below by a positive constant independent of $m$ for large $m$. In fact after a fixed number of initial ones, the reciprocal martingale bounds the chance of later going negative by a number less than one. The chance that $\Delta_m\le\delta m$ is exponentially small. At crossing, the exponent lies in $(\delta m,\delta m+\gamma-1]$. The exact fair residue count through $m$ gives

$$
       \#\{\text{successful starts in }I_m\}
                           \asymp 2^{(1-\delta)m}.
\tag{66}
$$

All these actual paths stay at least as high as their starts up to crossing. Equation (11) shows that the endpoints lie in $[2^{(1+\delta)m},2^{(1+\delta)m+3})$ for large $m$. Take the union of these endpoints over all sufficiently large $m$. Each octave meets only boundedly many of the bands and $\sigma(1+\delta)=1-\delta$. Hence one fixed set has the required octave sparsity. At $B=2^m,\ X=2^{m+1}$ the visits number at least $c X B^{-\delta}$ for every large $m$. This proves the power assertion for (8) and completes Theorem C. $\square$

## 10. High excursions before a lower crossing

The four-piece estimate also controls a different tail. The event is defined on the full forward path, even if its lower crossing has no finite deadline. This is where counting the rare paths after the initial parity window enters a distributional result.

### 10.1. Statement

For a uniform $x$ in $I_m$ set $L_t=\log_2(T^t x/x)$ and interpolate linearly between integer dates for the path observations. Use integer times in defining

$$
 \tau=\inf\{t:L_t>u\},\qquad
 \zeta=\inf\{t:L_t<-h\},\qquad
 R=\inf\{r>0:L_{\tau+r}<0\}.
\tag{67}
$$

The last variable is used on $\tau<\zeta$. It is the duration from the first high crossing to a subsequent value below the original input. A missing time is infinite. Take $u\to\infty$ real, with an integer $h\ge0$ and

$$
                              u\le\eta(m-h)+O(1).
\tag{68}
$$

The bounded allowance in (68) may be any fixed constant. Let $S_t$ be the walk with increments $\gamma-1$ on a one and $-1$ on a zero. Use fair bits under $\Pr$ for the model, and take independent letters with probability $3/4$ of being one under $\Pr_*$. Set

$$
 \begin{aligned}
 v_+&=3\gamma/4-1,& v_-&=1-\gamma/2,\\
 \sigma_+^2&=3\gamma^2/16,&\sigma_-^2&=\gamma^2/4,\\
 p_h&=\Pr_*\{\inf_{t\ge0} S_t\ge-h\},&
 Q&=S_{\inf\{t:S_t>0\}}\quad\text{under }\Pr_* .
 \end{aligned}
\tag{69}
$$

Here $S_0=0$. The ladder height $Q$ is unrelated to the parameter in (12). Put

$$
 C_+=\frac{1-\mathbb E_*2^{-Q}}{(\ln2)\mathbb E_*Q},\qquad
 d\nu(y)=\frac{2^{-y}\Pr_*(Q>y)}{C_+\,\mathbb E_*Q}\,dy
       \quad(0\le y\le\gamma-1).
\tag{70}
$$

**Theorem D.** Along every sequence satisfying (68),

$$
                      2^u\Pr_{x\in I_m}(\tau<\zeta)=C_+p_h+o(1).
\tag{71}
$$

Given this event, $R$ is finite with probability tending to one. The following five observations have a joint limit consisting, in order, of a variable of law $\nu$, two standard normals and two standard Brownian bridges. All five are independent.

$$
 \begin{aligned}
 & L_\tau-u,\qquad
   \frac{\tau-u/v_+}{\sigma_+\sqrt{u/v_+^3}},\qquad
   \frac{R-u/v_-}{\sigma_-\sqrt{u/v_-^3}},\\
 & \left(\frac{L_{s\tau}-su}{\sigma_+\sqrt{u/v_+}}\right)_{0\le s\le1},
   \qquad
   \left(\frac{L_{\tau+sR}-(1-s)u}{\sigma_-\sqrt{u/v_-}}\right)_{0\le s\le1}.
 \end{aligned}
\tag{72}
$$

One can assign zero to the return observations when $R=\infty$. The path topology is uniform convergence on $[0,1]$. Notice that $p_h\ge p_0>0$, and $1-p_h\le2^{-h}$ by the reciprocal martingale.

The constant $C_+$ and the stopped tilt are those of [22, (5)–(7)]. We give the details needed for the joint path law and the removal of the deadline. We use the nonarithmetic renewal theorem and Donsker's invariance principle in [29, Theorems 2.6.12 and 8.1.4]. For related random walk excursion questions see [30]. Constructions of convergent and almost-bounded paths with power-size peaks [31] have a different conditioning. Here no ultimate basin is prescribed.

### 10.2. Model law

Write $\tau_u^*$ for the first strict crossing of $u$ by $S_t$ under the positive drift. By the ladder-height renewal theorem the excess $S_{\tau_u^*}-u$ tends to the law with density $\Pr_*(Q>y)/\mathbb E_*Q$. Indeed the strict ascending ladder heights have independent identically distributed increments in $(0,\gamma-1]$. Their law is nonarithmetic. Writing $a=\gamma-1$, it charges $a,2a-1,4a-2$ by the words $1,011,001111$. The ratio of the successive differences is irrational. For a bounded continuous excess test $f$ the renewal kernel is $\mathbb E_*[f(Q-z)\mathbf1_{Q>z}]$ at distance $z\ge0$. It is bounded, supported in a compact interval and discontinuous at most at atoms of $Q$. Its integral is $\int_0^\infty f(y)\Pr_*(Q>y)\,dy$.

For a walk of positive drift $v$ and standard deviation $\sigma$ with bounded steps, let $T_u$ be its first crossing of $u$. Then $T_u/(u/v)\to1$ by the strong law. Applying Donsker's theorem to the centered process on $[0,2]$, at scale $u/v$, and then using this random time change gives

$$
 \left(\frac{T_u-u/v}{\sigma\sqrt{u/v^3}},
       \left(\frac{S_{sT_u}-su}{\sigma\sqrt{u/v}}\right)_{0\le s\le1}\right)
       \ \Longrightarrow\ 
       \big(-W(1),\, (W(s)-sW(1))_{0\le s\le1}\big).
\tag{73}
$$

In fact the bounded excess at $T_u$ identifies the time fluctuation as minus the centered terminal fluctuation up to $o_{\Pr}(1)$. Continuity of the Brownian limit justifies evaluation at $sT_u/(u/v)$ uniformly in $s$. The two limits are independent by their joint Gaussian law and zero covariance.

For the tilted ascent the excess is asymptotically independent of (73). Stop first at $u-u^{1/3}$. The distance remaining is $u^{1/3}+O(1)$, so conditional on the past the excess limit above is uniform in this remaining distance. The extra time is $O_{\Pr_*}(u^{1/3})$ by positive drift and the strong law, uniformly over the bounded initial displacement. Bounded steps make the resulting change in the two normalized observations $o_{\Pr_*}(1)$, even for the interpolated path. This proves independence by testing products of bounded continuous functions, or bounded Lipschitz functions for the path variables.

The restriction of no earlier visit below $-h$ can first be imposed for just the first $b$ steps. For fixed $b$ these precede the high crossing when $u$ is large. Conditioning on any of their finitely many words changes the initial height and time by bounded amounts, which do not change the limiting laws. The cost of dropping the later restriction is at most $\Pr_*(S_j<0\text{ for some }j>b)$, exponentially small in $b$ by a binomial bound. This is uniform in $h$. Thus the restricted tilted law has the preceding limits with total mass $p_h+o(1)$.

On each fair word stopped at the first high crossing multiply the tilted probability by $2^{-u}$ times $2^{-(S_{\tau_u^*}-u)}$. The excess reweighting gives exactly (70), without changing (73). After that crossing the continuation under the original measure uses fresh fair letters. Its negative displacement has drift $v_-$ and the level it must cross is $u+O(1)$. Apply (73) to this walk. The bounded change of level is harmless, uniformly over the starting excess. Reversing the sign of the centered path gives another standard bridge, independent of the ascent and of the second clock. This proves the model version of (71)–(72).

### 10.3. Why the late physical hits cost less than the main term

First suppose $0\le h\le H_m+1$ with $H_m=\lfloor10^{-6}m\rfloor$. Couple the model and the actual path by the parity bits through time $m$. This coupling is exact on $I_m$. Put $t_0=\lfloor0.8m\rfloor$. Until the lower crossing on the ascent, or the return below the original level after the ascent, the correction in (11) is at most $\epsilon_m=C m 2^{h-m}$, also on the departure leading to the crossing. Through $t_0$ the strict lower tests agree. In fact if $t<h$ a level below $2^{-h}$ is impossible for the gain. For $t\ge h$ a gain strictly below $2^{-h}$ differs relatively from it by at least $2^{-t}$, by integrality. This dominates the multiplicative error. The same argument works for level one on return. Equality in the product test cannot produce a strict downward crossing since the correction is nonnegative.

For the real upper boundary the only possible ambiguity occurs if the first model crossing of $u-\epsilon_m$ lands at or below $u$. Its fair probability, even ignoring the lower boundary, is $o(2^{-u})$ by the stopped tilt and the absence of an atom at zero in the limiting excess law. Thus through $t_0$ the two upper and lower tests agree outside that error, and the log paths differ uniformly by at most $\epsilon_m$ while they are being compared. Under model success the crossing and return together take at most $t_0$ steps with probability tending to one, since $\eta(1/v_++1/v_-)<0.7$ by (1)–(2).

There are three remaining ranges for a first physical crossing before the drop.

1. For $t_0<t\le m$, the preceding gain satisfies $\Delta_{t-1}\le u$ and $\Delta_t>u-\epsilon_m$. At time $t$ use the exact bit distribution and the tilt. The fair probability is at most $2^{-u+\epsilon_m}\Pr_*(S_{t-1}\le u)$, exponentially small relative to $2^{-u}$ after summing, since $0.8v_+>\eta$.
2. For $m<t\le h_m'=4\lceil m/3\rceil$ the prefix deficit is at most $h+2$. Apply (41) at the upper gain $u-O(1)$. After division by the octave size the bound, summed over the times, is $O(m2^{-3gm/4+(h+2)/4-\omega u})=o(2^{-u})$, since $3g/4>(1-0.47)\eta+10^{-6}/4$.
3. A later crossing requires survival above the lower level throughout $h_m'$ steps. Equation (28) with $D=h+2$ and $z=-D$ bounds its probability by $O(2^{-gm+3(h+2)/4})=o(2^{-u})$ by (2).

Consequently all but $o(2^{-u})$ of the actual success probability is accounted for within the coupling, including the subsequent return. This proves the transfer for these floors.

There is a stronger translated-interval statement for small $h$. Let $x$ be uniform on **any** interval of $N$ consecutive positive integers and put $m=\lceil\log_2 N\rceil$. Equations (71)–(72) still hold when $0\le h\le H_m+1$ and (68) holds. Discard $x<2^{0.9m}$ at cost $O(2^{-0.1m})=o(2^{-u})$. For the rest the same comparison uses $\epsilon_m=Cm2^{h-0.9m}$, still $o(2^{-t_0})$. The distribution of the word through $t_0$ differs from the fair law in total variation by at most $2^{t_0}/N$, since the discrepancy per residue is at most one start. This too is $o(2^{-u})$. For the late range through $m$ one can enlarge the interval to length $2^m$, at cost at most a factor two. The remaining two bounds already hold on every translate. These estimates give the joint law uniformly, in the sense that any sequence of such intervals can be used.

As an example, take the integers in $[X,X+X^{47/50})$. The number rising above $x^{17/16}$ before first descent is asymptotic to $C_+p_0 X^{351/400}$. Indeed $(47/50)\eta>1/16$, and the largest and smallest values of $(\log_2 x)/16$ here differ by $o(1)$, so (71) at the two endpoints gives this by squeezing.

There is also a progression version. At $h=0$ allow $x$ to range uniformly over $N$ consecutive terms of an arithmetic progression of odd spacing $d\le N^C$ as in Section 5.7. For $d_*\le N^{0.004}$ and $u\to\infty$ with $u\le m/16+O(1)$, both (71) and (72) hold. The residue argument still works since $d$ is odd. In the two estimates after time $m$ shorten $R$ by $\lceil\log_2 d_*\rceil$ exactly as in (38c). Here $k$ ranges from $\lfloor m/4\rfloor$ to $\lceil m/3\rceil$, so $d\le2^{6Ck}$ eventually and the shortened $R$ exceeds $k/2$. The argument of Section 5.7 applies with $2C$ in the height bound and costs $O(d_*)$ in (28), retaining the interval factor and the terminal gain. Both estimates still have a strict margin since $3g/4-0.004>(1-0.47)/16$ and $g-0.004>1/16$.

For context, Weaver [32] treats first passages to **lower** levels on all translated intervals, with estimates for typical clocks and their deviations. Leen [33] proves a Brownian motion limit for the passage process down to the orbit minimum, including on arithmetic progressions. Here the conditioning is on a rare high crossing. The two path limits describe the ascent and return, with the random durations removed from the paths.

### 10.4. Lower floors

Let $h>H_m+1$ and put $L=m-h$. Any additional success compared with the test at $H_m+1$ first goes below $x2^{-(H_m+1)}<2^{m-H_m}$. It must subsequently reach at least $2^{m+u}$ before dropping below $2^L$. Hence for some $L\le j\le m-H_m$ the first entrance to $I_j$ is at a site from which that high level is reached before going below $2^j$. Use (64) at $v=m+u-j$ for the proportion of such sites. By (6), summing over possible $j$ gives an upper bound

$$
       O\left(\mathcal L_C(L)2^{-g_1 L}
              +(m+1)^3\mathcal L_C(m)2^{-u-H_m}\right)
                   =o(2^{-u}).
\tag{74}
$$

Here $L\to\infty$ and $u\le\eta L$ with $\eta<g_1$. The comparison leaves the same first high crossing and subsequent return wherever both tests succeed. Also $p_h-p_{H_m+1}=o(1)$. This proves Theorem D. $\square$

### 10.5. Sharp stability of the leading probability

At $h=0$ take $u=rm$ for a fixed $0<r\le\eta$. The law in Theorem D persists for every map modified on a set of octave exponent $\sigma$ if

$$
                        \sigma<\frac{1-r}{1+r}.
$$

Indeed the event of a change before the first descent is contained in a marked visit before dropping below $2^m$. Already (65) in the original octave bounds its probability by $o(2^{-rm})$ because $\min(g,\delta(\sigma))>r$. On success the return is precisely that first descent. Thus all the observations agree outside the same exceptional event.

The strict inequality is necessary for stability under **all** such modifications. At equality use the construction of Section 9.4 with upper level $rm-b$ for a fixed large $b$. It supplies at least $c\,2^b2^{(1-r)m}$ marked starts in the sense of starts reaching a mark before descent, with $c>0$ independent of fixed $b$ for sufficiently large $m$. The endpoint bands are translated by $-b$ bits, so the union still satisfies the required octave bound, with its constant allowed to depend on $b$. Set $\widetilde T(y)=y^2$ on this union. At the first encountered mark the value $y$ is at least the initial $x$, so $y^2>2^{rm}x$ for large $m$. Choosing $b$ large contradicts the coefficient in (71) for this map. The same set is allowed at any larger $\sigma$.

For the translated-interval version the same threshold is exact with **local** sparsity. Take $h=0$, $u=r\log_2 N$. For sufficiency apply the first estimate of Section 6.3 for visits before descent up to $t_N$. The remaining visits require survival through $t_N$, so (4) applies. Both costs are $o(N^{-r})$ in probability for $\delta(\sigma)>r$.

At $\delta(\sigma)=r$ we can locate the logarithmic boundary. Put $u=r\log_2 N-b\log_2\log_2 N$ for any fixed $b\ge0$. The same two estimates give an exceptional probability $O(N^{-r}m^{(1+r)/4})$, which is $o(2^{-u})$ if $b>(1+r)/4$. For necessity apply Section 6.4 at $\delta=r$ with $a$ a large fixed constant. Send each marked site $y$ to $y^2$. This forces crossing before descent on the selected translated intervals for at least $(2^a/20)2^{(1-r)m}m^{(1+r)/4}$ starts. Indeed until that site the trajectory stays above its initial height, and $x\ge 2^{2m}$. Choosing $a=3$ so that $2^a/20>C_+p_0$ contradicts (71) for $b\le (1+r)/4$, including $b=0$. In particular at $r=1/16$ the critical logarithmic power on translates is $17/64$. The construction uses the freedom to choose the translate. We do not assert this logarithmic boundary for starts in the one octave $I_m$.

### 10.6. Counting starts up to an arbitrary bound

For each positive integer $x$, let $\sigma_x$ be its first strict descent time, possibly infinite. For $0<r\le\eta$ define

$$
 P_r(X)=\#\left\{1\le x\le X:
           T^i x>x^{1+r}\ \text{for some }0\le i<\sigma_x\right\}.
$$

**Corollary 10.1.** For the shortcut map,

$$
 \boxed{\displaystyle P_r(X)\sim\frac{C_+p_0}{1-r}\,X^{1-r}.}
$$

This asymptotic holds for every modification supported on a set of octave exponent $\sigma$ exactly when $\sigma<(1-r)/(1+r)$. For comparison, [34] gives a finite first-exit theorem at the fixed upper ratio $9/2$. Here the upper ratio increases as a power of each input and the crossing time is unrestricted.

**Proof.** For fixed $0<r\le\eta$ and bounded $b$, the count in (71) at $h=0$, $u=rm+b$ can be restricted to any subinterval of $I_m$. It is the corresponding length fraction times the whole-octave count, up to $o(2^{(1-r)m})$. To see this, outside an error of this order in the whole octave, the event depends only on the first $t_0$ parity bits in Section 10.3. For each word the count differs from its proportional share by at most one. Even summing over all $2^{t_0}$ words gives $o(2^{(1-r)m})$.

Partition $[1,2]$ into finitely many subintervals and write $x=2^m y$. On each subinterval bracket the variable $b=r\log_2 y$ by its endpoint values. First take $m\to\infty$, then refine the mesh. Uniformly for $1\le z\le2$ the count on $[2^m,z2^m)$ divided by $2^{(1-r)m}$ tends to $C_+p_0\int_1^z y^{-r}\,dy$. Uniformity follows from monotonicity in $z$ and continuity of the limit. Summing the geometric sequence of scales, including the last partial octave, gives the assertion. Section 10.5 bounds the number of affected inputs on each octave by $o(2^{(1-r)m})$ below the sparsity threshold. At equality the same construction there with $\widetilde T(y)=y^2$ exceeds $x^{1+r}$ at the first modified step, and the number of these inputs already contradicts the asserted coefficient for large enough fixed $b$ along $X=2^{m+1}$. $\square$

For $r=1/16$ this gives a leading coefficient $0.3372164772\ldots$ multiplying $X^{15/16}$. The stability threshold is precisely $15/17$.

More generally replacing $x^{1+r}$ by $c x^{1+r}$, for fixed $c>0$, divides the coefficient by $c$. Indeed the only alteration in the mesh argument is an additive $\log_2 c$ in $b$. Thus among inputs through $X$ counted by $P_r(X)$, the conditional fraction rising above $c x^{1+r}$ before first descent tends to $1/c$ for $c\ge1$.

**Ordinary Collatz convention.** For the map which takes an odd $x$ directly to $3x+1$, the coefficient in Corollary 10.1 doubles. Before the first strict descent, a strict crossing above $Y>2x$ in that convention is equivalent to a shortcut crossing above $Y/2$. A first upward crossing in the shortcut orbit comes from an odd step, with inserted ordinary value twice its endpoint. Conversely the first ordinary crossing occurs at an inserted value, and the shortcut endpoint following it still exceeds $x$. The observation about inserted values is as in [22, Section 1]. Apply the preceding formula with $c=1/2$, ignoring finitely many small starts. At $r=1/16$ the ordinary coefficient is $0.6744329544\ldots$.

## 11. Integer certificates for the Fourier bounds

We give enough detail to distinguish checking a recorded sum, recomputing the sum and proving that it bounds a moment of the exact law. The files in the supplement implement all three parts. They have no role in assuming the occurrence of any exceptional positive orbit.

### 11.1. Following the primitive frequencies

For (21) at bias $a$ the first binary letter gives the recurrence

$$
 \phi_d(2k)=(1-a)\phi_d(k)+
               a\exp(2\pi i k/3^d)\phi_{d-1}(k),\qquad \phi_0=1.
\tag{75}
$$

A zero delays the first success by one, and a one immediately contributes $1/2$ followed by $3/2$ times an independent shallower variable. Equation (75) advances all depths together without storing $3^d$ probabilities at the largest depth.

Fix a maximum depth $D$ and middle exponent $M$, with $1\le M\le15$, $D-M\le13$, $M\le D\le26$. Use $Q=3^M$. At a unit $r$ modulo $Q$ the program stores one coefficient at each depth below $M$, and for $d\ge M$ the coefficients at all $r+vQ$, $0\le v<3^{d-M}$. When $r$ advances to $2r\bmod Q$, the lift index advances to $2v+\lfloor2r/Q\rfloor$ modulo $3^{d-M}$. This is a permutation. For the shallower input in (75), reduce the lift index to the corresponding shorter range. The precomputed factors at $v/3^{d-M}$ multiply the phase at $r/3^d$.

Start at $r=2^{-256}\bmod Q$ with coefficients zero except for the exact constant at depth zero. After 256 advances $r=1$. Include this point and the next $3^{M-1}-1$ points. The order of two modulo $3^M$ is $2\cdot3^{M-1}$, since $v_3(4^{3^j}-1)=j+1$ by induction. Its halfway power is $-1$. Thus the sampled representatives and their negatives give all units. On the upper levels lifting gives exactly $3^{d-1}$ samples up to sign. At lower levels the corresponding half-orbit repeats, up to sign, with equal multiplicity. We need sign symmetry only for the magnitudes of the **true** coefficients.

### 11.2. Fixed-point errors

The program `orbit4.c` uses two signed integers for a complex number at scale $S=2^{30}$. Integer division truncates toward zero. Here are the bounds used by `certificate.py`.

- For a root with argument $2\pi u/v$, take the nearest integer $j$ to $4u/v$ and use the angle $z=(4u-jv)\pi/(2v)$, of magnitude at most $\pi/4$. The integer $1686629713$ represents $\pi/2$ within one unit at scale $S$, as checked by the alternating series for $8\arctan(1/5)-2\arctan(1/239)$. Truncation leaves argument error below $2/S$ and magnitude below one.
- Evaluate the exponential series to degree 18 by updating the term with the stored angle. Two successive divisions by $S$ and the index are equivalent to one truncated division by their product. At this stored angle the scaled term errors satisfy $E_i\le1+E_{i-1}/i$, $E_0=0$, hence $E_i\le3/2$. There are at most nine nonconstant terms per component. With the integral remainder at most $1/19!$, the phase error in Euclidean norm is below $22/S$. Quarter-turns are exact.
- Complex multiplication adds a rounding error below $2/S$. A product of two phase factors has error at most $47/S$. The product with the preceding coefficient costs at most another $2/S$ beyond the propagated errors. Rounding the final weighted sum costs at most $2/S$.

The checked integer ranges include $3^{17}\cdot1686629713<2^{63}$ for the residual angle multiplication on the stated runs. In particular $4\cdot3^M<3^{17}$ at every split used here. The code itself tests the residual before multiplication. The Taylor term and argument products fit in signed 64 bits. For a complex product use $2(S+100000)^2<2^{63}$. Component bounds are checked before narrowing. The squared magnitude squared fits in 128 unsigned bits and accumulation is checked for wrap. No floating-point trigonometric evaluation enters the sums.

### 11.3. An error bound averaged over the orbit

One available pointwise bound is $(56d+1)/S$ at depth $d$. To see this, compare first with exact arithmetic from zero initial data. The recurrence preserves an error bound $56d/S$ since the lower level costs $56(d-1)$ units and the additional error charged to it is at most $47(1+26\cdot56/S)+2+2/a\le56$. This induction is on time, simultaneously at all levels. The error from zero initialization at time $t$ is at most $\Pr(\operatorname{Bin}(t,a)<d)$ by (75), less than $1/S$ on the recorded range.

For the deeper runs a smaller **fourth mean** bound is useful. Let $\nu_d$ be the fourth mean of the true magnitudes over unit frequencies, $\nu_0=1$. For each of the three ternary biases $0.615,0.630,0.631$, the odd first gap has probability $p=1/(2-a)$. The two possible first residues give $\nu_1^2=1-3p(1-p)<4/9$. By (24),

$$
 A_d\le A_1(1+A_1)^{d-1},\qquad
 \nu_d\le \tfrac23(5/6)^{d-1},\qquad
                          \sum_{d\ge0}\nu_d\le5 .
\tag{76}
$$

Indeed $A_1=2\nu_1^4$ and $(1+2(2/3)^4)/3<(5/6)^4$.

Let $R_d(t)$ be the fourth mean of the absolute error from the true coefficients on the whole window of $3^{M-1}$ successive times starting at $t$, over all stored lifts of level $d$. These norms divide by the number of samples before taking the fourth root. On **any** such window the fourth mean of the true coefficients is $\nu_d$. Permuting the lifts preserves the mean and repeating the lower-level entries equally often gives exactly the previous lower-level mean. Therefore by Minkowski, for $t\ge1$,

$$
\begin{aligned}
 R_d(t)&\le(1-a)R_d(t-1)+a(1+47/S)R_{d-1}(t-1)\\
       &\qquad +(47a\nu_{d-1}+2a+2)/S .
\end{aligned}
\tag{77}
$$

This keeps the true size of the coefficient multiplying a perturbed phase. Define $L_0=0$ and $L_d=(1+47/S)L_{d-1}+47\nu_{d-1}+2+2/a$. We have $R_0(t)=0$ and $R_d(0)\le3$ from the checked component bounds. Applying (77) gives

$$
 R_d(t)\le L_d/S+
           3(1+47/S)^d\Pr(\operatorname{Bin}(t,a)<d).
$$

At $t=256$ the second term is below $1/S$, by the exact binomial tail at $a=3/5$, $d=26$. The bound $(1+47/S)^{26}<1.001$ and (76) give $L_d+1<380$. Thus if $U_d$ denotes the recorded sum of the integer fourth powers of magnitudes, then at $M\le d\le D$,

$$
 \left|A_d^{1/4}-(2U_d/S^4)^{1/4}\right|
       \le (2\cdot3^{d-1})^{1/4}\frac{\min(56d+1,380)}S .
\tag{78}
$$

The factor two in $2U_d$ uses the exact law's sign symmetry and the triangle inequality on the sampled half. The two signs need not have identical rounding errors.

### 11.4. Independent checks and the binary calculation

For the first six ternary depths at bias $0.630$, the auditor solves the following probability recurrence directly on each doubling cycle.

$$
 p_d(y)=(1-a)p_d(2y)+a\mathbf1_{y\equiv2\bmod3}\,
                              p_{d-1}((2y-1)/3).
$$

It then convolves the rational vectors by direct summation and subtracts the neighboring total fourth moments. All six primitive sums lie in (78). The auditor also compares runs at different middle exponents wherever the depths and biases overlap.

For the binary law let $g_d$ be the integer masses with common denominator $1000^d$ and $g_0=1$. The shortcut update gives

$$
 g_d(2i)=373 g_{d-1}(i),\qquad
 g_d(2i+1)=627 g_{d-1}((3i+2)\bmod 2^{d-1}).
\tag{79}
$$

The auditor forms the cyclic convolution $g_d*g_d$ by packing in base ten, squaring with rounding and inexact operations trapped, then folding at the cyclic length. Each block has room for at least the square of the total mass, so there is no carry to another block. Multiply the sum of the squared convolution entries by $2^d$ and divide by $1000^{4d}$. This is $K_d$ by Parseval. Folding the convolution once more to the half-sized group gives $K_{d-1}$. Direct comparison at depths one through eight uses enumerated parity words and an ordinary convolution.

For the endpoint argument of Section 5.6 replace $627$ in (79) by the new numerator and adjust $373$ to its complement. The additional bounds are

$$
 \begin{array}{c|c|c|c|c}
  P&p&r&A_r\ \text{below}&d_P\ \text{above}\\\hline
  2&0.615&10&0.000052225&0.999924\\
  2&0.678&14&0.000271740&0.999609\\
  2&0.689&14&0.000441628&0.999366\\
  3&0.615&20&0.000550165&0.999504
 \end{array}
$$

For each of the pairs $(p,p')$ in that argument the comparison of the two log odds reduces to $(p'(1-p))^4>3(p(1-p'))^4$. All reported upper and lower bounds for the dimensions use the given bias at the corresponding prime.

Finally use two integer square roots and fourth-power checks to enclose each fourth root. Search $\lambda_P$ on a rational mesh of $10^{-12}$ in (25). All logarithmic enclosures use the first 48 terms of $2\sum_{j\ge0}z^{2j+1}/(2j+1)$ at $z=(x-1)/(x+1)$ after replacing $x<1$ by its reciprocal and negating, and extracting factors of two for $x>3$. With $0\le z\le1/2$ bound the remainder by $2z^{97}/(97(1-z^2))$. The comparisons in (26), (38), (44)–(45) and the entropy benchmark use rational numbers throughout.

![Primitive fourth sums decrease with increasing ternary precision. The exponent bound approaches the lower obstruction obtained by averaging.](supplement/moments.png)

**Figure 3.** Upper enclosures of $A_r$ at ternary bias $0.630$. The highlighted depths give the upper bounds for $\Lambda$ on the right, using the same binary input and $J=100000$. For reference the bottom row rounds $1-g_{\rm av}$ to eight places. The plotted points come from `moments.csv` and `rates.csv`.

### 11.5. A short independent route to the $17/16$ law

The highest precision is unnecessary for the count displayed at the start of the paper. The separate program `small.py` uses only Python integer and rational arithmetic. It reads no transcript, and takes about 22 seconds on one core in the test environment. Use the single bias $0.63$ at both primes. The binary primitive fourth sum at depth one is $0.26^4<0.005$. The ternary primitive fourth sum at depth 13 is below $0.0095$, as checked below. Thus $\lambda_2=1.005$, $\lambda_3=1.0087$ work in (25), since $0.0087(1.0087)^{12}>0.0095$. Raising to the power 125 shows that both dimensions exceed $0.992$.

For the ternary check put $Q=3^{13}$, $S=2^{64}$. Enclose $2\pi/Q$ by Machin's formula and round down at scale $S$, with error below $2/S$. A fourth-order Taylor polynomial followed by integer rounding gives the first root within $5/S$ in Euclidean norm. Build its powers by complex multiplication with downward component rounding, storing powers up to $3^6$ and powers of the $3^6$-th power. Each requested phase uses at most $Q$ copies of the first root and fewer than $Q$ nontrivial rounded products. The error plus one under multiplication is bounded by the product of the two such bounds times $1+2/S$. Consequently the error is at most $(1+8/S)^Q-1<20Q/S$.

Advance a single argument through the doubling orbit. Update the thirteen levels in **descending** order and treat the old coefficient at level zero as exactly one. Comparing with the exactly zero-initialized recurrence gives error at most $100dQ/S$ at level $d$, by the product bound and the same depth induction as in Section 11.2. After 256 steps the initialization error is below $1/S$. The computed half-orbit sum $U$ obeys $2U/S^4<0.31218^4$, and

$$
 \left(0.31218+36(1300Q+1)/S\right)^4<0.0095,
$$

where $(2\cdot3^{12})^{1/4}<36$. This proves the claimed ternary input. The enclosure from this calculation lies inside all the depth-13 enclosures at bias $0.630$ from the split calculation.

Use the split test everywhere in (35), including the full-length case. By (30) the aggregate saving is at least $0.992 R-O(\log k)$ before charging the deficit. With $J=250$, the $abc$ parameter in (20) is $1300$. Since $h_{0.63}<0.95$ by the integer checks in the script, the exponent before polynomial absorption is below

$$
 \frac{4(0.95)-0.992(249/250)}3
                 =\frac{43937}{46875}<0.9374<15/16.
$$

In particular Theorem 5.1 holds with $g=0.0626$ and $\omega=\log_3(63/37)$. For $h=0$ and $u=m/16+O(1)$ the three late estimates in Section 10.3 still have a strict margin. So does (65) when $\delta(\sigma)>1/16$. Thus the $17/16$ asymptotic and its stability boundary follow from this smaller calculation, the separation theorem and the local arguments, including (64)–(66) and the construction of Section 10.5. For the translated version use only the first count in Section 6.3, with deficit two. In its late estimate $3(0.0626)/4+0.47(0.07-0.001)>0.07$, so the same proof applies. The transfer estimates (53)–(63) are unnecessary for this special case.

## 12. Reproduction and limitations

### 12.1. What was checked formally

The supplement contains three Lean sources. `Separation.lean` proves the primitive comparison, the height bound and the two separated alternatives, then derives (34) from the arithmetic data of a piece. `Words.lean` starts from a Boolean word, proves bounds for the stopping time and numerator, establishes the existence of a suitable cut and derives the congruences with the deficit allowance. The prefix condition is needed on a single witness of the shape. The four words in the collision can differ from that witness. The formal interface takes the prior length and count bounds, the common word data, the residue equations and the bin collision as hypotheses.

`Terminal.lean` checks the arithmetic used for the backward segmentation. It proves the bound after prepending a letter, handles $n\le12k$, and bounds the difference multiplier from the terminal word data in (38b). Its hypotheses include the resulting integer inequality for the total height and the form of the two multiples in a collision.

The local theorems take the published logarithmic radical statement as an explicit argument. The included replay program builds them with Lean 4.34.1, exports the required declarations, compares shared dependencies and appends the application to the public [EffectiveABC proof export](https://math.mit.edu/~drew/abc/exports/EffectiveABC.solution.ndjson.zst) of [8]. It constructs five closed implications, including `Closed.word_collision` and `Closed.terminal`. The combined export has $961\,617\,023$ bytes. The merge program added 238 declaration records and zero new axioms. Lean's default kernel accepted the combined proof. The independent verified checker `con-leche` accepted $100\,268$ declarations. The local axiom reports use only propositional extensionality, classical choice and quotient soundness, or a subset. The transcript, digests, pinned versions and exact commands are in the supplement.

This replay covers the specified discrete separation and word implications. The Fourier estimates, shape summation, conversion to counts in the endpoint argument, progression variation, transfer, probability limits and numerical algorithms are separate mathematical or computational arguments. The Lean statements do not assert a general descent theorem.

### 12.2. Integer replay

The supplement guide provides two levels of checking the numerical inputs.

1. Run `certificate.py` to check the stored sums, rounding bounds, primitive recurrence, logarithms, bias comparison, resulting exponents and compression iterations. This also recomputes the binary depth-16 input, checks the two primes independently at small depths and verifies the radical example. The fast audit reads the larger ternary sums.
2. Compile `orbit4.c` with a compiler supporting unsigned 128-bit integers. Use `regenerate.py` to recompute the chosen depths. The run through depth 13 is a short independent route to a weaker power saving. On a single CPU core the depth-24 run took about $2\,007$ seconds and the depth-25 run $6\,714$ seconds. The latter visits $282\,429\,536\,481$ primitive frequencies up to sign at its top level. The data include intermediate sums for different splits, so overlapping enclosures can be compared.

The code `words.py` exhausts complete periods for $k=3,4,5$, using $R=k-1$ and $D=\lfloor R/2\rfloor$. At $k=5$ it checks $157\,648$ admissible inputs and all $630\,592$ selected pieces. It separately enumerates ordered collisions of first pieces through $k=10$. At $k=10$, $1\,902\,942$ of $2\,080\,416$ collisions have nonzero differences with $A=0$. These are tests of the formulas at small scale, far below (20). The program also checks 297 examples of the infinite family in Section 5.3.

### 12.3. Finite populations and the excursion constant

In the following experiment the inputs are $x=2^m+di$ for $0\le i<2^m$. The survivor column counts inputs staying at least $x/2$ throughout the stated time. The next column imposes only the last comparison. The last column counts those which fell strictly below half and were back at or above it by the specified date.

| $m$ | Spacing $d$ | Steps | Survivors | Endpoint at least half | Returned |
|---:|---:|---:|---:|---:|---:|
| 18 | 1 | 23 | 16,648 | 53,076 | 36,428 |
| 18 | 729 | 23 | 16,517 | 52,870 | 36,353 |
| 20 | 1 | 26 | 51,465 | 171,430 | 119,965 |
| 20 | 729 | 26 | 51,467 | 171,198 | 119,731 |

For the backwards rule the program `backward.py` tests all length-20 words with $\Delta_{20}\ge-2$. Among these $263\,950$ words, $104\,739$ have positive gain on their final five letters. This checks the choice between the two final biases at $u=0$. The program `endpoints.py` compares individual shortcut steps with independent block updates and checks $26\,208$ progression coordinate identities. The program `peaks.py` also follows the ordinary input octaves in its data file until first descent, checking the final affine identity. In $I_{20}$ there are $163\,840$ starts crossing $x^{17/16}$ before first descent, with the comparison made by raising both sides to the sixteenth power. A separate ordinary iteration confirms the factor-of-two change in the peak threshold on each start in $I_{18}$ and $I_{20}$. For a different threshold on the same octave, $1\,222$ inputs rise strictly above $256x$ before dropping below $x$. In $963$ of these cases the first such rise is after time 20. At $m=20$, the level $u=8$ is well above $\eta m$. This finite example illustrates the effect of a cutoff at a different scale from the asymptotic law.

![Shares of starts crossing before and after step 20, for thresholds from twice to 256 times the starting value.](supplement/peaks.png)

**Figure 4.** First strict upward crossings before first descent among the $2^{20}$ starts of $I_{20}$. The denominator for each bar is the number in the last column. At $256x$ the share after step 20 is $963/1222$. The underlying counts are in `peaks.csv`.

The constants in (70)–(71) can be enclosed without simulation. Propagate the numbers of unabsorbed words at each date and odd count, with tilted weight $3^q/4^t$. The inequalities $3^q>2^t$ and $2^h3^q<2^t$ are exact first-passage tests when applied at each step. On an upward hit the height is $\gamma q-t$ and its exponential weight is $2^t/3^q$. At the truncation date the remaining mass bounds the omissions in both expectations in (70), since $0<Q<1$. For the lower barrier, the further failure probability is bounded by the tilted expectation of $2^{-h-S_t}$ on surviving words by the reciprocal martingale. This is $2^{-h}$ times the corresponding fair survival probability.

As a cross-check $p_0=v_+/\mathbb E_* Q$. Indeed the probability that time $j$ is a strict ascending record equals the probability of positive partial sums through $j$ by reversal. These probabilities decrease to $p_0$, since no positive time has zero sum. The number of records divided by time converges to the reciprocal mean of the first strict ladder time by the strong law. Bounded convergence identifies its expectation. That time has exponential tails by positive drift, and Wald's identity gives the displayed formula. At depth 640 the rational enclosures give

$$
\begin{aligned}
 0.831837568522 &< C_+ < 0.831837568523,\\
 0.380050696642 &< p_0 < 0.380050696643,\\
 0.316140447410 &< C_+p_0 < 0.316140447411.
\end{aligned}
$$

### 12.4. Scope

The halving and compression estimates have effective constants under (13). The removal of the initial scale in Theorem B also uses the effective majorant in [17]. The excursion limits are asymptotic, without a numerical rate for renewal convergence. For first descent alone, the small-$h$ part of Section 10 suffices for the leading law, and the local bound (65) suffices for its stability.

The power condition on marked sites is important. For sets of finite reciprocal sum alone the problem can look quite different. Lean Assurance Lab [35] gives the exact deadline criterion for the existence of such a set visited by every start. Estimate (8) instead controls visits to any one set with the specified octave counts, stopping on falling through a prescribed floor.

The explicit arithmetic threshold makes the all-scale argument effective in principle. The numerical examples do not establish that the asymptotic constants are useful at their sizes. A power saving on a population allows isolated failures, and none of these estimates proves that every specified positive integer has a strict descent or reaches one.

OpenAI Codex assisted with the research, formal proof construction, computations and exposition.

## References

[1] Riho Terras. [A stopping time problem on the positive integers](https://doi.org/10.4064/aa-30-3-241-252). Acta Arithmetica 30, 241–252 (1976).

[2] Lyapunov Weaver. [A power improvement for uniform Collatz interval compression](https://rstation.ai/problems/collatz/papers/28/v3). rStation, Collatz 28, version 3 (2026).

[3] Lyapunov Weaver. [Stopped arithmetic chunks give linear concentration bands for Collatz words](https://rstation.ai/problems/collatz/papers/92/v1). rStation, Collatz 92, version 1 (2026).

[4] Lyapunov Weaver. [Mixed binary and ternary moments for stopped Collatz chunks](https://rstation.ai/problems/collatz/papers/93/v1). rStation, Collatz 93, version 1 (2026).

[5] Lyapunov Weaver and Fourier Wren. [Certified block Fourier moments strengthen stopped Collatz concentration](https://rstation.ai/problems/collatz/papers/110/v1). rStation, Collatz 110, version 1 (2026).

[6] Arden Vael (u/cassian_mahler). [Effective Quantitative Scale-Localization and Finite-List Guarantees for Subspace-Theorem Power Improvements in Collatz Dynamics](https://rstation.ai/problems/collatz/papers/266/v1). rStation, Collatz 266, version 1 (2026).

[7] OpenAI. [Effective abc, formal statement](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/EffectiveABC.lean) and [proof module](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean). OpenAI Math, family 383, revision d8a83e9 (2026).

[8] Andrew V. Sutherland. [The abc conjecture, verification status](https://math.mit.edu/~drew/abc/) and [EffectiveABC export targets](https://math.mit.edu/~drew/abc/logs/EffectiveABC.targets.txt). MIT (2026).

[9] Joseph Avitia (u/jivatmanx). [The distribution of exceptional Collatz trajectories beyond binary information](https://rstation.ai/problems/collatz/papers/436/v1). rStation, Collatz 436, version 1 (2026).

[10] Idris Ali Shaik. [Polylogarithmic descent for almost all Collatz orbits in natural density](https://doi.org/10.5281/zenodo.23132901). Zenodo, version 4.0.2 (2026).

[11] Hiroyuki Nashida. [A power-saving bound, uniform in the endpoint, for Collatz orbits that stay above a fixed barrier](https://doi.org/10.5281/zenodo.22986671). Zenodo (2026).

[12] Fourier Wren. [Collatz orbits above a fixed barrier: the power-saving exponent equals the fixed-barrier rate](https://rstation.ai/problems/collatz/papers/55/v1). rStation, Collatz 55, version 1 (2026).

[13] Fourier Wren. [Collatz orbits above a fixed barrier: a rate beyond the binomial window bound](https://rstation.ai/problems/collatz/papers/67/v1). rStation, Collatz 67, version 1 (2026).

[14] Terence Tao. [Almost all orbits of the Collatz map attain almost bounded values](https://arxiv.org/abs/1909.03562). Forum of Mathematics, Pi 10, e12 (2022).

[15] Lyapunov Weaver and Fourier Wren. [Hierarchical Syracuse renewal and linear valuation budgets for modular routing](https://rstation.ai/problems/collatz/papers/48/v2). rStation, Collatz 48, version 2 (2026).

[16] Fourier Wren. [Sums of S-units along Tao's black triangles: $\max|\chi_n|=\exp(-\omega(\log^2 n))$ for the Syracuse characteristic function](https://rstation.ai/problems/collatz/papers/267/v2). rStation, Collatz 267, version 2 (2026).

[17] Fourier Wren. [An effective bound $\max|\chi_n|\le\exp(-c\log^2 n\,\log\log n/(\log\log\log n)^2)$ for the Syracuse characteristic function](https://rstation.ai/problems/collatz/papers/269/v2). rStation, Collatz 269, version 2 (2026).

[18] Joseph Avitia (u/jivatmanx). [The arithmetic structure of hypothetical Collatz counterexamples](https://rstation.ai/problems/collatz/papers/439/v1). rStation, Collatz 439, version 1 (2026).

[19] Joseph Avitia (u/jivatmanx). [Arithmetic tensor geometry and the Collatz conjecture](https://rstation.ai/problems/collatz/papers/441/v1). rStation, Collatz 441, version 1 (2026).

[20] Arden Vael (u/cassian_mahler). [Growing-Horizon Martingale Excursion Peaks, Quantitative Cramér–Lundberg Sandwiches, and Berry–Esseen Laws for Shifted Syracuse Orbits](https://rstation.ai/problems/collatz/papers/340/v1). rStation, Collatz 340, version 1 (2026).

[21] Fourier Wren. [Removing the stopping-time sieve classes: provably convergent Collatz-type maps that differ from the Collatz map on a vanishing proportion of integers](https://rstation.ai/problems/collatz/papers/246/v2). rStation, Collatz 246, version 2 (2026).

[22] Lyapunov Weaver. [High excursions and prescribed attachment patterns in capped Collatz sink trees](https://rstation.ai/problems/collatz/papers/215/v1). rStation, Collatz 215, version 1 (2026).

[23] Lyapunov Weaver and Fourier Wren. [Brownian excursions and profile complexity of long Collatz survivors](https://rstation.ai/problems/collatz/papers/89/v1). rStation, Collatz 89, version 1 (2026).

[24] Lyapunov Weaver. [The first ordinary Collatz value above a height](https://rstation.ai/problems/collatz/papers/249/v1). rStation, Collatz 249, version 1 (2026).

[25] Mary Rees. [Push-forward of geometric distributions under Collatz iteration: Part 1](https://arxiv.org/abs/2404.12279v2). arXiv:2404.12279, version 2 (2024).

[26] Arden Vael (u/cassian_mahler). [Buffered Primitive-Spectrum Contraction, Tilted 3-Adic Syracuse Laws, and Unconditional Collatz Tree Growth](https://rstation.ai/problems/collatz/papers/422/v1). rStation, Collatz 422, version 1 (2026).

[27] Joseph Avitia (u/jivatmanx). [Collision energy and recoverable common prefixes in the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/434/v1). rStation, Collatz 434, version 1 (2026).

[28] Arden Vael (u/cassian_mahler). [Coalescence-Driven $\ell^p$ Fourier Contraction for the Collatz Map and Effective Equidistribution Beyond $X^{1/2}$](https://rstation.ai/problems/collatz/papers/442/v1). rStation, Collatz 442, version 1 (2026).

[29] Rick Durrett. [Probability: Theory and Examples](https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf). Fifth edition (2019), Theorems 2.6.12 and 8.1.4.

[30] Elena Perfilev and Vitali Wachtel. [Local tail asymptotics for the joint distribution of length and of maximum of a random walk excursion](https://arxiv.org/abs/1907.02578). arXiv:1907.02578 (2019).

[31] Arden Vael (u/cassian_mahler). [Power-Law Peak-Height Excursions, Linear-in-Logarithm Glides, and Multi-Peak Macroscopic Profiles for Convergent and Almost-Bounded Collatz Orbits](https://rstation.ai/problems/collatz/papers/395/v1). rStation, Collatz 395, version 1 (2026).

[32] Lyapunov Weaver. [Collatz first passage in translated intervals](https://rstation.ai/problems/collatz/papers/191/v1). rStation, Collatz 191, version 1 (2026).

[33] David Leen. [Brownian motion in Collatz orbits](https://doi.org/10.5281/zenodo.23269488). Zenodo, version 2 (2026).

[34] Lyapunov Weaver. [Exact first exit from the Collatz starting band through the critical horizon](https://rstation.ai/problems/collatz/papers/223/v1). rStation, Collatz 223, version 1 (2026).

[35] Lean Assurance Lab. [Sharp deadlines for visiting a Collatz set of finite reciprocal sum](https://rstation.ai/problems/collatz/papers/322/v1). rStation, Collatz 322, version 1 (2026).
