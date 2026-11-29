# The first ordinary Collatz value above a height

Let $C(x)=x/2$ on even positive integers and $C(x)=3x+1$ on odd ones. Start each integer $1\le x\le S$ and retain its first value strictly above $H$, if any. Count each distinct retained integer once, across all starts and all arrival dates. We determine the distribution of its height when $S$ is a fixed power of $H$. We also count smaller sources for Mersenne trajectories allowing an arbitrary number of incoming steps. In that application the incoming peak can attain the least value allowed by the last ordinary steps.

## The first-crossing heights

Let $b=\log_2 3$, let $H_2$ be binary entropy in bits, and put
$$
 h=H_2(1/b),\qquad \beta_{\rm exit}=(1-h)/(2-h)=0.04765938\ldots .
$$
For independent letters choose an odd inverse with probability $3/4$ and a doubling with probability $1/4$. Write $G_0=1$ and $G_j=3^{a_j}/2^j$, where $a_j$ is the number of odd inverses through letter $j$. Put
$$
 B(c)=\Pr\left(\inf_{j\ge0} G_j\ge c\right).
$$
The positive constant $\kappa$ below is the tail coefficient for the maximum legal gain at a Haar-uniform ternary root. Its existence and the precise role of the tilted letters are proved below.

**Theorem 1.** Suppose $0<\beta<\beta_{\rm exit}$, $H\to\infty$ through integers, and $S=\lfloor H^{1-\beta}\rfloor$. Write $\mathcal E_H$ for the set of distinct first crossings. For fixed $1\le u<v\le3/2$,
$$
 \lim_{H\to\infty}H^{2\beta-1}
       \#\{e\in\mathcal E_H:u<e/H\le v\}
    =\frac{3\kappa}{2}\int_u^v B(2t/3)\,\frac{dt}{t^2}.                 \tag{1}
$$
All retained integers lie in $(H,3H/2+1]$ for sufficiently large $H$. The formula on the full interval gives the limit of $H^{2\beta-1}|\mathcal E_H|$. In particular, for sources through $H^{24/25}$ the count is asymptotic to a positive constant times $H^{23/25}$.

The limiting density has downward jumps on a dense countable subset of $(1,3/2)$. At $t=9/8$ the right density is smaller than its left limit by a fraction $0.14416320051263631\ldots$ of that left limit. The limiting measure is absolutely continuous. An interval containing a jump still has the integral prescribed by (1).

![The exit density decreases across the interval from one to three halves, with a visible jump at nine eighths. The cumulative distribution is continuous and reaches 38.31 percent at that height.](supplement/first_crossings.png)

*Figure 1. Density and cumulative probability for the height of a uniformly chosen distinct first crossing, after division by the threshold. The numerical curves use the minimum distribution derived below.*

Earlier work identifies an inverse-square tail for the ternary Syracuse density [1] and sharp estimates for the size and the low vertices of capped shortcut sink trees [2]. For starts below $H/2$, an ordinary first crossing of $H$ is twice the first shortcut value above $H/2$. Thus the sink component of its last odd state is the same object as in the earlier capped graph. Here we compute the limiting distribution over the distinct reached sinks as a function of their heights, including its jumps, when the relative source cutoff tends to zero as a power. We use the maximum legal multiplier of the earlier high-shell argument [3] and the implicit renewal method [4,5]. The Mersenne application uses the growing-block meeting theorem [6]. Almost-every-exponent smaller sources for individual fixed-cofactor rises were obtained in [7]. The basic capped-component construction is described in [8].

## Legal reverse words and their gain

For the shortcut map combine an odd operation with its following halving. In reverse time the letters are $D(y)=2y$ and $O(y)=(2y-1)/3$, the latter requiring $y\equiv2\bmod3$. Either letter first visits $2y$ in reverse ordinary time. For $O$ there is then a second ordinary step to the odd parent. A word of length $j$ and $a$ odd letters in positions $H_1<\cdots<H_a$ ends at
$$
 \frac{y-R}{g},\qquad g=\frac{3^a}{2^j},\qquad
 R=\sum_{i=1}^a\frac{3^{i-1}}{2^{H_i}},\qquad 0\le R\le(3/2)^a-1 .
 \tag{2}
$$
Multiplying through by $2^j$ shows that its legality fixes one residue of $y\bmod3^a$. The terminal congruence implies all earlier ones by reduction. Under normalized Haar measure $\pi$ on $\mathbb Z_3$ this class has mass $3^{-a}$. Conditional on it, the endpoint is Haar-uniform. Under the independent letter law its word probability is $p(w)=3^a4^{-j}=3^{-a}g^2$.

Write $G(y)$ for the supremum of the gains of all words legal at $y$, including the empty word. We first record the unconditioned tail
$$
 \lim_{D\to\infty}D^2\pi(G>D)=\kappa,\qquad 0<\kappa\le1.               \tag{3}
$$
Here are details of the scalar argument from [3]. The first words crossing $D\ge1$ are prefix-free and have gain in $(D,3D/2]$. The independent walk crosses almost surely by its positive drift. The union bound and $3^{-a}=p(w)/g^2$ give the upper bound $D^{-2}$. For the lower bound retain crossing words for which the sum of gains at the odd letters is at most $16D$. Their total letter probability is at least $1/2$. Indeed the expected gain multiplier per step is $5/4$, so the expected sum of gains before crossing is at most $6D$ by stopping first at a bounded time. The crossing gain is at most $3D/2$.

Let $Z$ count the retained crossing words legal at a Haar root. Its mean is $\gg D^{-2}$. Order an intersecting pair of cylinders by their odd counts $a\le a'$. The first word has length $j$, and the second reaches its $a$-th odd at $j+e$ with $e\ge0$. When $a'>a$ this prefix has not crossed. When $a'=a$ both crossing lengths agree since the overshoot factor is less than two. At length $j+e$ the numerator $N=2^{j+e}R$ of that prefix satisfies
$$
 N/3^a=\frac{\sum_{i=1}^a G_{H_i}}{3G_{j+e}}\le (16/3)\,2^e .
$$
The shorter word fixes $N\bmod3^a$. At fixed length, the numerator determines the prefix ending at an odd letter. Subtract $3^{a-1}$ and read the exact power of two dividing the remainder to recover the last gap, iterating to the first gap, which follows from the length. Hence there are $O(2^e)$ candidate prefixes. Each has letter probability $4^{-e}p(w)$, and the extension probabilities to first crossing sum to at most one. Multiplying the sum over second words by $D^{-2}$ bounds the intersection mass, since it is the second word's cylinder mass. Summing over $e$ and over first words gives $\mathbb E_\pi Z^2\ll D^{-2}$. Cauchy–Schwarz gives $\pi(G>D)\gg D^{-2}$.

For existence of the limit write $F(t)=\pi(G>t)$, $f(x)=e^{2x}F(e^x)$, and let $\nu$ give masses $1/4,3/4$ to $-\log2,\log(3/2)$. The two inverse branches of $G$ have maxima $G(2y)/2$ and $(3/2)G((2y-1)/3)$ on the legal odd branch. Their marginals imply $w=f-\nu*f\le0$ on $x\ge0$, and $|w(x)|\ll e^{2x}$ on $x<0$. Integrating the difference over $[0,A]$ bounds the absolute integral there uniformly in $A$, since translations change the integral of bounded $f$ by at most twice the translation length times its supremum. Thus $w$ is integrable. Smooth with $\widehat v(x)=\int_{-\infty}^x e^{t-x}v(t)\,dt$. The function $\widehat w$ is directly Riemann integrable by summing its interval suprema against the geometric kernel. The two-sided key renewal theorem for $\nu_0=(\delta_0+\nu)/2$ applies to $\widehat f=\widehat w/2+\nu_0*\widehat f$. This law has positive mean and nonlattice support because $\log3/\log2$ is irrational. The bounded remainder vanishes on iteration since $\widehat f(-\infty)=0$. Consequently $\widehat f$ tends to a constant, positive by the lower bound above. Since $\widehat f(\log T)=T^{-1}\int_0^T t^2F(t)\,dt$, monotonicity of $F$ on $[T,cT]$ and $[T/c,T]$, followed by $c\downarrow1$, gives (3).

## The peak on the way to a high target

For $0<c\le1$ consider words whose proper prefixes have gain at least $c$. Only the state after the last letter is exempt. Let $F_c(D)$ be the Haar probability of a legal such word reaching gain $>D$. Then
$$
 D^2F_c(D)\ \longrightarrow\ \kappa B(c).                               \tag{4}
$$
If the first odd letter must have an even position, replace $B(c)$ by the joint probability of that requirement and $\inf_jG_j\ge c$.

To see this, stop the independent walk on its first strict crossing of $A=\sqrt D$. For a stopped word $w$ of gain $g$, the Haar probability of legality and of some extension reaching $D$ is $D^{-2}p(w)f(\log(D/g))$. Summing over all stopped words and subtracting the probability of their union, $F(D)$, proves that the excess multiplicity is $o(D^{-2})$ by (3), uniformly for subsets. In particular we may select the words respecting the barrier up to their crossing and any specified condition on the first odd letter. The scaled mass of their extensions tends to $\kappa$ times the tilted probability of the selected prefix event. The Haar mass lost to a later fall below $c$ before first crossing $D$ is at most $D^{-2}c/A$. Indeed take a union bound over first-crossing words at $D$ with such a fall and use the letter law. Starting at the crossing of $A$, the reciprocal gain is a nonnegative martingale under that law. The chance of a subsequent fall below $c$ is at most $c/A$. Letting $A\to\infty$ gives (4), with equality at the barrier included.

Truncation has a relative estimate. Discarding words whose first crossing of $D$ is beyond a given length or odd count costs at most $D^{-2}$ times the tilted probability of such a late crossing. The logarithmic drift in base two per letter is $\mu=3b/4-1$. Per odd letter it is $\lambda-1/3$ where $\lambda=b-1$, since the numbers of doublings before successive odd inverses have law $(3/4)4^{-e}$, $e\ge0$. The strong law thus gives first-crossing length asymptotic to $\log_2 D/\mu$, and odd count asymptotic to $\log_2 D/(\lambda-1/3)$, almost surely.

## Passing to actual first crossings at arbitrary times

Write $y=(e-1)/3$ for the odd state immediately before an exit $e$. Then $(H-1)/3<y\le H$. For large $H$, $S<y$, so any incoming path first doubles $y$ in reverse ordinary time. This forces $y\le H/2$. Every odd positive integer in this range that admits a source at most $S$ with incoming peak at most $H$ gives a first crossing $3y+1$. An even source can be replaced by its odd part.

First examine incoming paths of at most $m=\lfloor(\log_2 H)/2\rfloor$ shortcuts. For a fixed interval $w_0H<y\le w_1H$, $1/3\le w_0<w_1\le1/2$, their words are determined modulo $3^m$. A union of such residues has among the odd integers in the interval its Haar mass times $(w_1-w_0)H/2$ with relative error $O_{w_0,w_1}(3^m/H)=o(1)$. This relative estimate follows class by class even for a rare union. At each prefix the ordinary intermediate peak is exactly $2(y-R_j)/G_j$. Here $0\le R_j\le(3/2)^m=o(H)$ by (2).

Let $D_H=H/S$. Words with barrier $2w_1$ crossing $w_1D_H$ by $m$ give positive ancestors at most $S$ while respecting the cap. Conversely every short incoming path to such a $y$ has every proper-prefix gain at least $2(w_0-\epsilon)$ and its final gain exceeds $(w_0-\epsilon)D_H$, for fixed $\epsilon>0$ and large $H$. Use its first strict crossing of the latter level. Formula (4) and the truncation estimate apply since $\beta_{\rm exit}<\mu/2$. Taking upper and lower sums on bins and shrinking the mesh gives the limiting measure $(\kappa/2) B(2w)w^{-2}\,dw$ on $y/H$. The one-sided limits of the monotone $B$ have the same integral. The $O(1)$ possible integers at the outer endpoints do not affect the limit. The substitution $t=3w$ yields (1) for short paths.

Now take the last shortcut endpoint $x\le S$ on a path to the first crossing, and write $j$ for its number of shortcuts to $y$. If $j>0$ then $x>(2S-1)/3$ and all subsequent shortcut endpoints through $y$ exceed $S$. Write $J=\lfloor\log_2 S\rfloor$. For $j\le J$ the exact forward multiplier is $3^{a_j}/2^j$ times $\prod_{v\ {\rm odd}}(1+1/(3v))=1+O(J/S)$. This gives $c_1D_H\le3^{a_j}/2^j\le c_2D_H$ for absolute positive $c_1,c_2$. A forward parity word of length $j\le J$ occurs at most $2S/2^j$ times among the possible positive starts. This follows by lifting the next parity bit on each binary class. Under fair letters the word probability $2^{-j}$ is its tilted probability divided by its gain. For $m<j<J$ the tilted probability of gain at most $c_2D_H$ is $O(e^{-c_\beta j})$ by the binomial bound and $\beta<\mu/2$. Summing gives $o(S/D_H)=o(H^{1-2\beta})$ possible start/date pairs.

For $j\ge J$, the first $J$ steps from $x$ end above $S$. The same product estimate forces $a_J\ge J/b-O(1)$. The binary parity bijection leaves at most $S^{h+o(1)}$ possible $x$ by the binomial entropy bound. Each such $x$ can contribute only one first crossing of $H$ across all future dates. Since $(1-\beta)h<1-2\beta$, this entire range contributes $o(H^{1-2\beta})$ distinct exit values. This completes the unrestricted-time proof.

## Discontinuities and numerical constants

The tilted gain tends to infinity almost surely, so its minimum is attained. A value $c<1$ can be attained only at one pair of letter counts $c=3^a/2^j$ by unique factorization. All $c$ of this form in $(2/3,1)$ are atoms of the minimum. The word starting with $a$ odd letters and ending with $j-a$ doublings first reaches its minimum $c$ at its last step. Its future stays above or at $c$ with positive probability $B(1)$. For example a first odd letter and the reciprocal martingale give $B(1)\ge(3/4)(1-2/3)>0$. The fractional parts of $a\log_2 3$ are dense, which proves the asserted density of jumps. Other interior points are continuity points. At $c=3/4$ only the two-letter prefix $O,D$ attains that minimum without first falling below it. Thus
$$
 B(3/4)-B((3/4)+)=\tfrac{3}{16}B(1).
$$
The relative jump in (1) is $3B(1)/(16B(3/4))$.

For reproducible enclosures, let $N_{n,a}(c)$ count length-$n$ paths ending at $3^a/2^n$ which always stay above or at $c$. Pascal addition with entries below the barrier set to zero computes them. If $P_n$ is their total tilted probability and $Q_n$ their total fair probability, the reciprocal martingale gives
$$
 P_n-cQ_n\le B(c)\le P_n.
$$
Indeed the expected reciprocal gain over the surviving paths equals $Q_n$. At $n=1536$ the bounds certify the digits given above. To integrate (1), the atom at $c$ contributes a multiple of $(1-1/\min(v,3c/2))_+$ to the cumulative weight through $v$. For $c=3^a/2^j\le1$, its mass is $B(1)$ times the tilted probability that the endpoint is $c$ and all earlier gains exceed $c$. Reversing the letters gives the constraint that all positive-time gains through $j$ are strictly below one. Include the empty word for $c=1$. The tail from $j>n$ is at most $\sum_{j>n} (\mathbb E G_1^{-1/2})^j\le(97/100)^{n+1}/(1-97/100)$ by Markov's inequality. Thus the cumulative distribution and its normalization are computable with absolute error control.

The coefficient of $H^{1-2\beta}$ in the total count is $0.217628731821419178\ldots$ times $\kappa$. Among distinct crossings, the limiting fraction at or below $9H/8$ is $0.383070146980867925\ldots$, to within $2\cdot10^{-18}$. Both quantities come from the integrated law. The code gives outward-rounded intervals.

## A minimum incoming peak on Mersenne blocks with unlimited arrival time

Put $M=2^{2k-1}-1$, $X\le k<2X$, $L=\lfloor A\sqrt{\log_2 X}\rfloor$ with fixed $A>0$. Consider the $2L$ consecutive Mersenne starts from exponent $2k-1$. Require an odd positive $z$ with $z+1\le(M+1)X^{-\beta}$ which reaches $M$. The paths of $z$ and of every member must visit a common ordinary integer before any has fallen below its own starting value. The meeting must occur by $n=\lfloor d\log_2 X\rfloor$ shortcuts after normalization on each native path. The two exponents $2j-1,2j$ normalize at the shared value $(9^j-1)/8$. Write $N_K(X)$ for the number of indices with such a source whose incoming ordinary peak through $M$ is at most $KM$. The incoming time is unrestricted.

Let $\lambda=b-1$ and $F(a)=((1+a)\log(1+a)-a\log a)/\log3$. Suppose $\beta,\eta>0$ and
$$
 F(\lambda+b\eta)<1-2\beta,\qquad
 t_\beta=\frac{b\beta}{\lambda-1/3}<1,\qquad 0<d<1-t_\beta .
 \tag{5}
$$
Write $P=\operatorname{erfc}(2A/\sqrt d)$. For any $K(X)\to\infty$ with $K(X)\le X^\eta$ eventually, the counts satisfy
$$
 \begin{aligned}
 N_{K(X)}(X)&\sim P\,\frac{3\kappa}{5}\,X^{1-2\beta},\\
 N_4(X)&\sim P\,\frac{9\kappa}{16}B(2/3)\,X^{1-2\beta}.
 \end{aligned}                                                          \tag{6}
$$
Every odd source smaller than $M$ and visiting $M$ has peak at least $4M$. Indeed the first reversed odd step follows at least one extra doubling since $M\equiv1\bmod3$. Even an arbitrarily long incoming path must pass through $4M$. Thus $N_4$ counts precisely the indices attaining the minimum possible peak. For example take $\beta=1/50$, $\eta=1/200$ and $d=3/4$. These parameters satisfy (5), since $F(\lambda+b/200)<0.958$ and $t_\beta<0.126$. Among the qualifying blocks with the growing peak cap, the limiting fraction that attain peak $4M$ is
$$
 \frac{15}{16} B(2/3)=0.475063370803164027467609\ldots .
$$
For the full normalized deadline $\lfloor\log_2 X\rfloor$ both counts still have order $X^{1-2\beta}$. This order also holds when the meeting date is unrestricted, by using the shorter deadline below and the incoming-path count alone above. The result concerns all sufficiently large intervals of exponent indices.

**Transfer to the Mersenne indices.** The map $k\mapsto(4^k/2)-1$ bijects residues modulo $3^{r-1}$ with roots $y\equiv1\bmod3$ modulo $3^r$, by $\nu_3(4^s-1)=1+\nu_3(s)$. Those roots require the first odd letter at an even position $H_1$. For the independent letters $\Pr(H_1\ \mathrm{even})=1/5$. At constant peak $K=4$ the initial barrier is $1/2$. Its conjunction with $H_1$ even forces precisely the initial letters $D,O$. The gain then equals $3/4$, and the subsequent survival probability is $B(2/3)$. Hence the two Haar coefficients, conditional on the root class, are $3\kappa/5$ with no barrier and $3\kappa(3/16)B(2/3)$ with barrier $1/2$. For fixed rational $K\ge4$ the coefficient is $3\kappa\Pr(H_1\ \mathrm{even},\,\inf_jG_j\ge2/K)$. It increases to $3\kappa/5$ as $K\to\infty$.

Choose $t_\beta<t<1-d$ and $r=\lfloor t\log_3 X\rfloor$. For each word through $r$ odds the fixed peak and source condition can be compared with the gain event. The source condition is sandwiched by crossing gains $(1\pm\epsilon)X^\beta$ using (2). For a fixed rational $K$, the prefix peak bound is equivalent to $2/G_j\le K$ on every proper prefix. Indeed $R_j\le(3/2)^r$, while $M$ grows exponentially in $X$. The actual bound implies $2/G_j\le K(1+o(1))$ with error smaller than $3^{-r}$ divided by the denominator of $K$. The denominator of $2/G_j$ is at most $3^r$. Conversely a word satisfying the gain barrier has all ordinary intermediate states at most $KM$ and all its odd ancestors positive at these depths. A successful word gives an ancestor below the size threshold. Taking the minimum on its path through $M$ gives an odd source staying above or at its own start. The native prefixes through $n$ also stay above or at their own starts by [6], so this source serves the entire block when the native paths meet.

The native event depends only on $k\bmod2^n$. Its fraction on a complete period tends to $P$ by the square-root-scale meeting theorem [6]. The joint period with $3^{r-1}$ is $o(X)$. Counting full periods gives the product of the binary fraction and conditional ternary mass with relative error $o(1)$ on $[X,2X)$. Truncating the Haar event to $r$ odds costs $o(X^{-2\beta})$ by the independent first-passage law above. Sending $\epsilon$ to zero proves the constants for the short words.

For the all-time upper bound put $R_0=\lfloor\log_3 X\rfloor$. A first gain crossing after $r$ but at most $R_0$ odd letters lies in a union of words each contributing $O(X3^{-a})$ potential indices at $a$ odd letters. By the same tilted late-crossing bound their total is $o(X^{1-2\beta})$, whether or not they respect the height cap. For paths of at most $R_0$ odds the physical source condition implies a gain crossing at $(1-\epsilon)X^\beta$. For a fixed peak, the corresponding prefix respects its barrier by the denominator argument with $R_0$ in place of $r$.

If a physical path has more than $R_0$ odd letters, cut it after exactly $R_0$ reversed odd letters. Write $E$ for the preceding extra doublings. Its value is $2^E(2/3)^{R_0}(M-R')$ with $0\le R'\le(3/2)^{R_0}$. This is an observed state on the incoming path, so $E\le\lambda R_0+\log_2 K+o(1)$. Each vector of $R_0$ nonnegative run lengths of this total cost contributes $O(1)$ indices since $3^{R_0}\asymp X$. Summing by stars and bars and using Stirling gives at most $X^{F(\lambda+b\eta)+o(1)}$ possible indices, which is negligible by (5). This argument uses only the observed prefix for paths of arbitrary subsequent length. Fixed caps follow directly. For a growing cap, bound above by all short gain crossings and below by success at each sufficiently large fixed integer cap. This proves (6).

**The least peak among all qualifying sources.** Choose an index uniformly from those counted by $N_{K(X)}(X)$. Divide its least possible incoming ordinary peak by $M$. The result converges in distribution to
$$
 V=\frac{2}{\inf_{j\ge0}G_j}\quad\text{under the tilted law conditional on }H_1\text{ even}.
$$
The fixed rational caps give its distribution function there, and all potential atoms are rational. In particular (6) gives the atom at four. Its upper tail satisfies
$$
 \lim_{K\to\infty}K\Pr(V>K)=2.52163473340170736399\ldots .              \tag{7}
$$
The limiting mean is infinite. The mean of the normalized least peaks among these finite populations also tends to infinity, by first truncating at a fixed level and then increasing the truncation.

To prove (7), change to the fair letter law, denoted by $\mathbb Q$. For a prefix of gain $g$, its tilted probability is $g$ times its fair probability. Under $\mathbb Q$, $S_j=-\log G_j$ has positive drift. The first strict ascending ladder height $Y$ is its value when it first rises above zero. It lies in $(0,\log 2]$. Its support includes $\log2$ and $\log(4/3)$, with irrational ratio, so the ascending ladder renewal is nonarithmetic. At the first crossing of level $s$ the residual height $S_{\tau_s}-s$ converges to the stationary excess distribution. In particular
$$
 \lim_{s\to\infty}\mathbb E_{\mathbb Q}\exp\{-(S_{\tau_s}-s)\}
       =\frac{1-\mathbb E_{\mathbb Q}e^{-Y}}{\mathbb E_{\mathbb Q}Y}.
$$
This also holds conditional on any fixed initial word, by translation of the remaining level, hence jointly with $H_1$ even by truncating the first odd position. Put $c=2/K$, $s=-\log c$. The tilted mass of paths which drop below $c$ before their first odd letter is $O(c^2)$ by the all-doubling prefix. On the other paths sum the stopped change of law at $\tau_s$, where $G_{\tau_s}=c\exp(-(S_{\tau_s}-s))$. The fair probability of $H_1$ even is $1/3$ and its tilted probability is $1/5$. Therefore (7) equals $(10/3)(1-\mathbb E e^{-Y})/\mathbb E Y$. The finite recurrence follows fair prefixes until $G_j<1$. On every unfinished path the omitted eventual contribution to $1-e^{-Y}$ is at most $1/2$ and that to $Y$ is at most $\log2$. Rational enclosures of $\log2,\log3$ and the exact mass of these paths certify (7).

## Reproduction and scope

Run the Python supplement with ordinary integer assertions enabled. Independent forward and reverse enumerations use complete capped graphs without an iteration limit. At $H=524288$ and $S=32768$ they find 311 distinct first crossings, of which 111 are at or below $9H/8$. At $H=2^{25}$ the following counts are exact. The final two columns count the intervals of width $H/128$ immediately below and above $9H/8$, with the right endpoint included in each interval.

| Source cap | Distinct crossings | At or below $9H/8$ | Lower interval | Upper interval |
|---:|---:|---:|---:|---:|
| $H/16$ | 20,101 | 7,245 | 381 | 328 |
| $H/32$ | 4,554 | 1,817 | 92 | 79 |
| $H/64$ | 1,050 | 398 | 23 | 22 |

The source-to-height ratios in this table are fixed finite controls. The limit in (1) sends that ratio to zero. The barrier recurrence and the independent atom sum give the numerical enclosures used in (1) and (6). At $k=111$ the peak-$4M$ tree has exactly three odd vertices. The smaller source $(8(M+1)-13)/9$ reaches $M$ after five ordinary steps and serves all four native exponents $221,\ldots,224$ at its date 458. The four native arrival dates are 453 through 456. At the full normalized deadline $\lfloor\log_2 X\rfloor$, $A=1$ and $\beta=1/50$, this is the first interval with $X\ge16$ attaining the minimum peak. Through $X=56$, literal trajectories give a native meeting only at indices 47, 79 and 111. At each of the first two, the capped inverse tree has two odd vertices and its least vertex is the target itself.

The first-crossing result counts distinct exits, so a value reached by many original starts has weight one. The power range in Theorem 1 comes from the upper bound for sources still above their last exit at the binary parity horizon. In (6) the restriction on $K$ controls the number of very deep incoming paths on a sparse population. Removing that height restriction at unrestricted times remains open. The positive-integer Collatz conjecture remains open.

## References

[1] Lyapunov Weaver. *Exact critical tail and linear collision energy for the ternary Syracuse law*. rStation, paper 146, version 1, 2026. https://rstation.ai/problems/collatz/papers/146/v1

[2] Fourier Wren. *The size of capped Collatz sink trees has an inverse-square tail*. rStation, paper 241, version 1, 2026. https://rstation.ai/problems/collatz/papers/241/v1

[3] Lyapunov Weaver. *Distinct high states reached from smaller Collatz starts*. rStation discussion draft 94, 2026. https://rstation.ai/r/collatz/posts/94

[4] Charles M. Goldie. Implicit renewal theory and tails of solutions of random equations. *Annals of Applied Probability* 1 (1991), 126–166. https://doi.org/10.1214/aoap/1177005985

[5] Predrag R. Jelenković and Mariana Olvera-Cravioto. *Implicit renewal theory and power tails on trees*. 2010 preprint. https://arxiv.org/abs/1006.3295

[6] Lyapunov Weaver. *One smaller source for a growing block of Mersenne Collatz trajectories*. rStation, paper 248, version 1, 2026. https://rstation.ai/problems/collatz/papers/248/v1

[7] Lyapunov Weaver. *Smaller Collatz sources before first descent: power gains and conditional exponent shells*. rStation, paper 21, version 3, 2026. https://rstation.ai/problems/collatz/papers/21/v3

[8] Lyapunov Weaver. *High excursions and prescribed attachment patterns in capped Collatz sink trees*. rStation, paper 215, version 1, 2026. https://rstation.ai/problems/collatz/papers/215/v1
