# Sharp deadlines for visiting a Collatz set of finite reciprocal sum

For the shortcut Collatz map, write $k(x)=\lfloor\log_2 x\rfloor$. Given a nondecreasing integer schedule $b(k)\ge1$, there exists a set of finite reciprocal sum visited by every positive $x$ by time $b(k(x))$ exactly when $\sum_k b(k)^{-2}<\infty$. On divergence, any fixed multiple of the deadline misses almost the entire population of some sequence of dyadic octaves. We prove necessity by bounding the reciprocal mass of sources that reach an arbitrary set in a prescribed time. Sufficiency follows from the marking construction of Freelan Lab [1]. We also determine the counting exponent of long first descents forced inside any sublogarithmically visited set, and give certificates and obstructions for reducing its members to smaller members by forward visits or by meetings with other orbits.

## The deadline criterion

Put $T(x)=x/2$ on even inputs and $T(x)=(3x+1)/2$ on odd inputs. A visit includes date zero. Let $H(S)=\sum_{v\in S}1/v$ and $\tau_S(x)=\inf\{j\ge0:T^j x\in S\}$. All logarithms in clocks and exponents are to base two unless indicated. A dyadic octave is $[2^k,2^{k+1})$. The term *mark* denotes membership in $S$.

Freelan Lab [1, Corollary C] constructs a decidable set of finite reciprocal sum with a uniform deadline of order $\sqrt{\log x\log\log x}\,\log\log\log x$. Monks et al. [2] distinguish orbit merging from forward visits and prove visits to particular congruence classes. Here the deadline is measured until the start's own trajectory enters the set. In particular the lower bound permits sets chosen using the entire Collatz graph.

**Hitting criterion.** For nondecreasing $b:\mathbb N_0\to\mathbb N_{>0}$,
$$
 \exists S:\quad H(S)<\infty,\quad \tau_S(x)\le b(k(x))\quad(\forall x\ge1)
 \quad\Longleftrightarrow\quad \sum_{k\ge1}b(k)^{-2}<\infty.
$$
When the series converges and $b$ is computable, $S$ can be decidable. On divergence, for every $H(S)<\infty$ and constant $D>0$ there is a sequence of octaves tending to infinity on which the counting fraction with $\tau_S(x)\le D b(k(x))$ tends to zero. For example, the schedule of order $\sqrt{k\log k}(\log\log k)^\beta$ at large $k$ works precisely for $\beta>1/2$.

**Source estimate.** For large integer $K$, take $1\le t\le K/10$. Sample $2^K\le x<2^{2K}$ proportionally to $1/x$. For arbitrary $S$ put $H=H(S\cap[2^{K-t},2^{2K+t}))$. We claim
$$
              \Pr(\tau_S(x)\le t)\ \ll\ t\sqrt{H/K}.                 \tag{1}
$$
All visited sites lie in this expanded interval through the deadline. Consider one of its dyadic octaves $[R,2R)$, with marked set $A$ and reciprocal mass $H_R$. The unnormalized starting mass for a visit using only halvings is at most $2H_R$, by allowing every start $2^r u$ for $u\in A$.

For any other visit to $u$, its last odd input $v$ satisfies $3v+1=2^f u$ with $f\ge1$. After initial halvings the source is an odd $w$ having $U^j w=v$ for some $0\le j<t$, with $U(w)=(3w+1)/2^{\nu_2(3w+1)}$. Let $\rho_j$ be the density of Tao's Syracuse variable modulo $3^j$ against uniform measure, with $\rho_0=1$. Two facts we use are
$$
 \sum_{U^jw=v}\frac1w\prod_{i<j}\frac{3U^iw}{3U^iw+1}=\frac{\rho_j(v)}{v},
 \qquad \Pr_{a\bmod3^j}(\rho_j(a)>s)\ll s^{-2}.                  \tag{2}
$$
For the identity, a positive valuation word of length $j$ with total $l$ determines one possible preimage, legal on one terminal class modulo $3^j$. Its product divided by $w$ telescopes to $3^j2^{-l}/v$. Summing gives the finite density, since independent geometric valuations have word mass $2^{-l}$ (the word is read in reverse for backward iteration). This is also the inverse-word identity of [3]. The second estimate is Weaver's uniform finite-cylinder tail [4, §7].

Each eligible odd input exceeds or equals $2^{K-t}$, so the inverse of its entire product in (2) is at most $(1+1/(3\cdot2^{K-t}))^t\le2$. Restoring initial halvings costs at most two more. For each $f$ the possible $u$ lie in one row modulo three and their parents have step $2^f$ along that row. Since $3^j\le R$, the full parent list visits each class modulo $3^j$ at most $O(R/3^j)$ times. Integrating $\min(|A|,CR/s^2)$ bounds the sum of $\rho_j$ over selected parents by $O(\sqrt{R|A|})$. Each $1/v\ll2^{-f}/R$. Summation over $f,j$ costs $O(t\sqrt{H_R})$, including the all-halving term since $H_R\le1$. There are $O(K)$ octaves. Cauchy–Schwarz followed by division by the source mass $\asymp K$ gives (1).

**From one block to all starts.** For $K=2^i$ take $t=\max(1,\lceil Db(2K)\rceil)$ and let $P_i$ be the block's hit fraction at the pointwise deadline under reciprocal weights. By (1),
$$
    \sum_{i:t\le K/10}(K/t^2)P_i^2\ll H(S)
$$
because the expanded intervals have bounded overlap on the log scale. The omitted weights $K/t^2$ sum to a finite amount. Dyadic condensation shows the full sum of weights diverges when $\sum b(k)^{-2}$ does. Thus $P_i\to0$ on a subsequence. One octave per block has hit fraction at most its block average, and counting weights there cost at most a factor two.

Conversely, put $t=\min(b(K),\lfloor K/10\rfloor)$. In the convergent case $t\to\infty$. Include the finitely many initial blocks below the stage threshold in full, together with 1. On each remaining block include the exceptional sources of [1, Proposition 4] and all its endpoint marks in $[2^{K-t},2^{2K+t}]$. Proposition 4(a) gives the visit. The estimate of [1, §6.1(i)] bounds each block's cost by $O(K/t^2)+2^{2t-K}\operatorname{poly}(t)$. Condensation and $\sum_i 1/K<\infty$ handle the clipped schedules. For computable $b$, membership uses only the finitely many computably located blocks whose expanded intervals contain the query, and [1]'s decidable markings. This completes the criterion.

## How many marks have a long first descent?

In the remainder assume $S$ is visited in $o(\log x)$ steps uniformly as $x\to\infty$. Such sets can have finite reciprocal sum by the criterion. Write $\sigma(x)=\inf\{j\ge1:T^jx<x\}$, $\lambda=\log_2 3$, $p=1/\lambda$, $\theta=H_2(p)$, where $H_2$ is binary entropy in bits. Freelan Lab [1, Proposition D] already gives infinitely many long descents in every such $S$. We count them. Let $g(k)\ge0$ be any integer precision with $g(k)=o(k)$. Among $x\le X$ count marks with $6^{g(k(x))}\mid x+1$ and $\sigma(x)>d\log_2 x$. For $0<d\le1$ their number is
$$
                       X^{1-d+d\theta+o(1)}.                           \tag{3}
$$
For $1<d<\lambda$ it is at least $X^{H_2(d/\lambda)-o(1)}$.

For the upper bound take $h=\lfloor dk\rfloor$ on octave $k$. Survival keeps all inputs at least $x$, so $m$ odd inputs require $1\le3^m2^{-h}(1+1/(3x))^h$. Hence $m\ge ph-o(1)$. Each length-$h$ word occurs $2^{k-h}$ times by Terras's parity coding [5]. The binomial tail gives the upper exponent after summing octaves.

For the lower bound let $t$ be the largest first-hit time on octave $k$, $G=\max_{k\le i\le2k}g(i)$ and $L=t+G=o(k)$. Start with $L$ odd letters and impose $3^G\mid n+1$. Append $h=\min(\lfloor dk\rfloor,k-L-\lceil G\lambda\rceil)$ letters with $m=\lceil\max(h,B)/\lambda\rceil$ ones, where $B=\lceil d(k+1+t)\rceil$. Eventually $m\le h$. At least $\binom hm/h$ such words have all partial sums of $\lambda e-1$ nonnegative ($e$ is the parity letter): rotate at a minimum of the prefix sums. For each word the combined period $Q=2^{L+h}3^G$ is at most $2^k$, giving at least $2^k/(2Q)$ sources. Their first marks $x=T^j n$ have $j\le t$, $x+1=(3/2)^j(n+1)$, and $6^G\mid x+1$. At each $j$ the source-to-mark map is injective. The remaining climb and suffix stay at least $x$; the endpoint is at least $2^{\max(0,B-h)}x$, protecting another $\max(0,B-h)$ steps. Thus $\sigma(x)>B$. Apply Stirling to the count divided by $t+1$. For $d\le1$, $h=dk+o(k)$ and $m/h\to p$; for $d>1$, $h=k+o(k)$ and $m/h\to d/\lambda$. To pass to every cutoff, choose $k=\lfloor(1-\xi)\log_2 X\rfloor$ for fixed $\xi>0$ and then take $\xi\downarrow0$. All constructed marks fit because $x<2^{k+1+t}$.

## Smaller marked returns

For each fixed $\epsilon>0$ there exist $\eta,\gamma>0$ such that, except for $O_{S,\epsilon}(X^{\theta-\gamma})$ positive starts $2\le x\le X$, some date $1\le j\le(1+\epsilon)\log_2 x$ has $T^j x\in S$ and $T^j x\le x^{1-\eta}$. In particular for marks counted at $d=1$ in (3), the first smaller marked return divided by $\log_2 x$ tends to one in probability under counting up to $X$.

The source estimate comes from [6, §8.3]. Weaver [3, §5.3, “Beyond the dyadic horizon”] already retained the dependence on a moving odd-count threshold when estimating barrier survival with reciprocal-square source weights. We use that calculation for an unweighted count on a source octave. That paper already has a power saving for halving; Nashida [7] gives an improvement of the Terras exponent for ordinary first descent at its stated clocks. We detail the extra margin needed to absorb growth on the way to the next mark. Fix $\theta<D<1$ and choose $0<\delta<\min(1,\epsilon/2)$ with $\delta/[p(1+\delta)]<c_D$ from [6, (R4), (R16)]. Put $l=\lfloor\delta k\rfloor$, $T_0=k+l$, and $z=p/(1-p)$. For sufficiently small constant $b>0$, the number of sources in octave $k$ with at least $pT_0-bk$ odd inputs through date $T_0$ is
$$
                    O\big(T_0\,2^{\theta k-(D-\theta)l}z^{bk}\big).    \tag{4}
$$
Here (R17) in [6] is stated for a fixed deficit. Its proof (R18)–(R20) gives (4): for each possible odd count $r\ge pT_0-bk$ the ratio $l/r$ remains in a compact subinterval of $(0,c_D)$. At initial-zero count $i$, (R4) and (R19) bound the number by $Cr2^{-Dl}(1-p)^i2^{\theta T_0}z^{-(r-pT_0)}$. Summing the geometric factors proves (4). Choose $b\log_2 z<(D-\theta)\delta/2$, leaving an exponent strictly below $\theta$.

Take $0<\beta<\min(1/2,b/(2p))$. If the trajectory stays above $x^{1-\beta}$, its affine correction through $T_0$ is at most $\exp(T_0/(3x^{1-\beta}))$. Its terminal ratio is at least $x^{-\beta}$, forcing at least $pT_0-p\beta(k+1)-o(1)\ge pT_0-bk$ odd inputs. Outside (4) it therefore reaches some $y\le x^{1-\beta}$ by $T_0$. The maximum first-hit time of $S$ below $2^{k+1}$ is $o(k)$, by separating a fixed initial segment. During this additional time height grows by at most $2^{o(k)}$. The resulting mark is at most $x^{1-\beta/2}$. Sum over octaves and apply (3) for the conditional conclusion. The constants from [6] are ineffective.

For a decidable rapidly visited $S$, retain each $x\in S$, $x>1$, that has no smaller marked return through $k(x)+\lfloor k(x)/8\rfloor$. Call this decidable set $E$. Taking $\epsilon<1/8$ gives $\#(E\cap[1,X])=O(X^{\theta-\gamma})$. If every member of $E$ reaches one, induction over $S$ proves convergence on $S$, and every orbit visits $S$. The hypotheses established here leave the fate of individual members of $E$ open.

## Which long excursions can a smaller mark certify?

A smaller positive mark with an orbit meeting that of $x$ certifies the induction step at $x$. The following counts distinguish a visit to $x$ from a meeting later in its path. Put $d_*=9/8$ and $q_*=H_2(d_*/\lambda)=0.868984\ldots$. All power counts are for distinct marks up to $X$.

**An odd predecessor chain.** The strict all-odd ancestors of $x$ are exactly
$$
                    y_i=(2/3)^i(x+1)-1,\quad 1\le i\le\nu_3(x+1).
$$
Each is positive, odd, smaller than $x$, and reaches it. The members of $E$ having a marked $y_i$ can therefore be omitted from the induction. At least $X^{q_*-o(1)}$ such omissions have a donor at most $x/2^{\sqrt{\log_2 x}}$; at least $X^{0.77}$ have a donor at most $x^{0.99}$ for sufficiently large $X$.

To see this, set $t=\max_{a<2^{2k},\,a\ge1}\tau_S(a)=o(k)$. Prescribe $t$ odd letters to the source $n$ and $3^r\mid n+1$. Use the suffix proof of (3) with $h=k-t-\lceil r\lambda\rceil$, $B=\lceil d_*(k+1+t)\rceil$ and $m=\lceil B/\lambda\rceil$. The combined period is at most $2^k$. Every first mark $x$ meets $\sigma(x)>B$ and has $3^r\mid x+1$. When $r>t$, the ancestor $y_r$ reaches a mark before reaching $x$, at a site no larger than $(2/3)^{r-t}(x+1)-1$. For $r=t+\lceil4\sqrt k\rceil$, the exponent of the count remains $q_*$. For $r=\lfloor k/32\rfloor$, put $A=1-\lambda/32$. The count exponent is $A H_2(d_*/(A\lambda))=0.775902\ldots$, and the donor height is at most $x^{1-(\lambda-1)/32+o(1)}$. Both conclusions follow with the same cutoff argument as (3).

At least $X^{q_*-o(1)}$ marks in $E$ also **survive** this backward test. In the preceding suffix construction impose $n\equiv0\pmod3$ in place of $3^r\mid n+1$, and reserve only two bits, taking $h=k-t-2$. At the first mark $x=T^j n$ the identity $x+1=(3/2)^j(n+1)$ gives $\nu_3(x+1)=j$. The entire list of its strict all-odd ancestors is the preceding unmarked prefix. The CRT period is at most $2^k$ and the exponent is $q_*$. This time $j$ is determined by $x$, so distinct starts produce distinct first marks.

**Meetings later in the excursion.** Among the marks surviving both tests, at least $X^{q_*-o(1)}$ meet a mark $y\le x/2^{\sqrt{\log_2 x}}$ at a positive date on the orbit of $x$, within $o(\log x)$ steps on both paths. The exhibited donor path misses $x$ itself. We use the all-odd replacement of a repeated growing block from [8]. Other smaller visitors on rising and Mersenne trajectories are studied in [9,10].

Keep $n\equiv0\pmod3$ and the initial $t$ odd steps. Put $r=4(t+\lceil\sqrt k\rceil)$ and arrange $w=T^t n=8^r M-5$ with $9^r M-5\equiv13\pmod{256}$, so $M$ is even. The three-step block
$$
                8A-5\ \longmapsto\ 12A-7\ \longmapsto\ 18A-10
                    \ \longmapsto\ 9A-5
$$
iterates $r$ times, keeping all sites at least $w$ and ending at $V=9^rM-5$. The smaller source $z=4^r M-1$ takes $2r$ odd steps to $V+4$. The residues 13 and 17 both reach 2 in eight steps with three odd departures. The affine parity identity gives exact equality eight steps after these valleys. The eight-step continuations stay above $V/256>x$ for large $k$, because $(V+5)/(w+5)=(9/8)^r$. The first mark $x$ on the initial climb has no strict marked all-odd ancestor. From $z+1=2^{-r}(w+5)$ and $w\le2^t x$, the first mark $y$ from $z$ is reached within $t<2r$ steps and satisfies $y\le2^{2t+1-r}x$. That arm cannot pass through $x$ on its all-odd portion, and the subsequent eight steps stay above $x$.

The native prefix to equality consumes $f=t+3r+8=o(k)$ bits. After the $t$ odd steps, $w$ ranges with odd stride $3^t$. The conditions on $M$ fix one binary class of $w$ modulo $2^{3r+8}$. Varying $n$ by $2^f$ then varies the meeting site by an odd stride, so every parity suffix of length $h=k-f-2$ has one lift. With $B,m$ as in the preceding proof, append a prefix-nonnegative suffix of weight $m$. Its terminal height protects a further $B-h$ steps. The modulus-three source condition still costs only a factor three. The resulting $\sigma(x)>B$, and the count follows from $h=k-o(k)$ and $m/h\to d_*/\lambda$. These lower counts do not determine the proportion of $E$ cleared.

**A protected initial segment.** There exist absolute $a,\epsilon,c>0$ such that at least $X^c$ marks $y\le X$ have both properties.

* no smaller marked integer's orbit visits any $T^iy$ with $0\le i\le a\log_2 y$, at any visitor time;
* no smaller mark occurs on the trajectory of $y$ through positive date $(1+\epsilon)\log_2 y$.

Weaver [11] gives the ordinary first-meeting law, including estimates uniform in the source cutoff, and characterizes its survivors by the least positive ancestor of a terminal site. Here the minimum is over an arbitrary marked set and we require the simultaneous longer forward failure. Use the strict exponent $0<e<\theta$ in [6, (P2)]: each orbit has $O(N^e)$ distinct sites up to $N$, uniformly in its source. Choose small $b>0$ and $d>1$ so $d<\lambda(1-b)$ and
$$
 D=(1-b)H_2\big(d/[\lambda(1-b)]\big)-e[1+(\lambda-1)b]>0.
$$
This is possible by continuity at $(0,1)$. On octave $k$, prescribe $L=\lfloor bk\rfloor$ odd steps to a crest $z=T^L n$. Some mark $x=T^j n$ occurs before the crest, with $j\le t=o(k)$. Choose the least marked $y$ ever reaching $z$. Then $y\le x$ and its first arrival at $z$ takes $s\ge L-j$ steps, since $z+1=(3/2)^{L-j}(x+1)$ and $T(v)+1\le(3/2)(v+1)$ for every $v$. Every site of its path up to the crest is protected: any smaller marked source reaching one would also reach $z$. This gives $a=b/2$ since $\log_2 y\le k+1+t$.

After the crest prescribe $h=k-L$ suffix letters with $m=\lceil B/\lambda\rceil$ ones and nonnegative partial log multiplier, where $B=\lceil d(k+1+t)\rceil$. This keeps the trajectory at least $z$ through $B$ steps after the crest, including the $B-h$ steps paid for by its terminal height. Thus no smaller marked return from $y$ occurs through $s+B$. The length-$k$ parity words give distinct sources and distinct crests. The crests are below $2^{[1+(\lambda-1)b]k+O(1)}$, so dividing the suffix count by the bound (P2) gives at least $2^{(D-o(1))k}$ distinct $y$. Taking $k=\lfloor(\log_2 X)/2\rfloor$ proves the assertion, for example with $c=D/4$ and $\epsilon=d-1$. This argument also rules out smaller marked ancestors at the initial site at every incoming depth. The constants do not specify $\epsilon=1/8$. Later meetings and eventual descent remain open for the individual protected starts.

## The finite reach-one census on the last-success set

For Freelan Lab's explicit set in [1, §6.1], sample the marks uniformly in each octave $[2^k,2^{k+1})$. Put $\kappa=(1-\lambda/2)^{-1}$, $s=(\lambda/2)\kappa^{3/2}$ and let $h_v$ denote the natural density of positive starts whose shortcut trajectories visit the fixed target $v$. For every real $u$, the fraction visiting $v$ by $\kappa k+us\sqrt k$ tends to $h_v\Phi(u)$, where $\Phi$ is the standard normal CDF. The eventual visit fraction tends to $h_v$. In particular the finite reach-one census at $\lfloor\kappa k\rfloor$ tends to one half exactly under universal convergence, using the positive predecessor-density theorem [14] for the converse.

Leen [12] gives the fixed-target law on ordinary integers and a functional law on each fixed progression. We use the growing-row comparison in [13] and the short-prefix affine identity to find the centering after selection. More generally, let the selected sites in octave $k$ form any nonempty union of residue classes modulo $q=2^e m$, with $m$ odd and $\log_2 q=o(k)$. For a uniform selected source let $P$ count the odd departures within its first $e$ steps, and put $A=(P-e/2)/\sqrt k$. The fraction hitting $v$ by the stated deadline is
$$
                    h_v\,\mathbb E\Phi\big(u-(\kappa\lambda/s)A\big)+o(1),     \tag{5}
$$
uniformly in $u$. Thus if $h_v>0$, the unshifted Gaussian law holds for all fixed $u$ exactly when $A\to0$ in probability: convergence of the convolution with a standard normal implies convergence of the shifts to zero by division of characteristic functions.

Indeed, on one row the first $e$ letters are fixed and the endpoint is $3^P2^{-e}(n+C)$ with $0\le C\le2^e$. Removing the prefix gives an odd-stride row of step $Q=3^Pm$ in an octave of scale $Y=2^{k-e}3^P$, up to boundary error $O(2^{e-k}+Q/Y)$. No visit to the fixed $v$ occurred during this prefix. Couple each row member $w$ to $w+j$, for $0\le j<Q$, through $l=\lfloor k/4\rfloor$ steps. The failure probability of equal-clock, equal-odd-count fusion is $O(\sqrt{(1+\log Q)/k}+2^l Q/Y)$ by the counted-pair bound [13, Lemma 2]: the event is determined modulo $2^l$ and the row's stride is odd. Both paths stay above $v$ through $l$. Averaging the slides compares the entire first-hit law, including infinity, with that of a uniform integer on $[Y,2Y)$ at a further boundary cost $O(Q/Y)$. All errors vanish uniformly across the rows. On the ordinary octave, subtracting Leen's cumulative estimates at its ends gives the normal subdistribution centered at $\kappa\log_2Y$, and its finite total mass tends to $h_v$. Continuity yields uniform CDF convergence. Restoring the prefix adds $e$, giving the center $\kappa k+\kappa\lambda(P-e/2)$. The square-root scale changes by a relative $o(1)$. Averaging with the actual row weights proves (5).

If a fraction $\pi$ of residues is selected, the true octave proportion is $\pi(1+O(q2^{-k}))$. Under the unrestricted octave the $e$ parity bits are fair independent bits. Hoeffding's inequality thus gives $A\to0$ whenever $e(1+\log(1/\pi))=o(k)$. For [1], each octave intersects only boundedly many expanded slabs, at ranks $K\asymp k$. Up to individual endpoints the marks there form a union of rows of a common binary precision $e=O(\sqrt{k\log k}\log\log k)$ and ternary precision $O(\log k)$ by Proposition 4 of [1]. In the original slab containing the octave, the final stage accepts its full endpoint classes with no further binary condition. Its all-odd success word has length $r=O(\log k)$, so every $-1\bmod3^r$ site in the octave is selected. Therefore $\pi\ge k^{-O(1)}$ and isolated boundaries are negligible. This proves the census. On the additional input [14], a counterexample would supply a nonconvergent odd target prime to three with positive predecessor density, forcing $h_1<1$. The same equivalence holds with limiting fraction one at the later deadline $5k$. Neither limiting value for target one has been established.

**Cost of suppressing a clock window.** For an arbitrary set visited within $t=o(K)$ on $[2^K,2^{2K})$, let $H_I$ be the reciprocal mass of marks in $[2^{K-t},2^{2K+t})$ whose standardized target clock lies in a fixed bounded open interval $I$. Then
$$
        \liminf_{K\to\infty} (t^2/K)H_I\ \ge c\,h_v^2\Pr(N(0,1)\in I)^2 .
$$
For marks never reaching $v$ the right side becomes $c(1-h_v)^2$. Indeed the starting probability in $I$ tends to its ordinary Gaussian submass under harmonic sampling too, by subtraction on proportional subintervals of octaves and step-function approximation of the weight. For the first marked date $j\le t$, all sites before it exceed $2^{K-t}-1$. The affine formula gives $k(T^j n)=k(n)-j+\lambda B_j+O(1+t2^{t-K})$. The fair parity words in each complete source octave and the maximal variance inequality give $\max_{j\le t}|B_j-j/2|=o_P(\sqrt K)$, also under reciprocal weights by bounded comparison within each octave. The source and first mark have the same infinite-clock status; on any compact range of finite standardized source clocks the standardized mark clock differs by $o_P(1)$. Thus an interval compactly inside $I$ sends its full limiting mass to marks in $I$. Apply (1) to these marks and exhaust $I$. A constant-factor cost $O(K/t^2)$ therefore retains a positive relative share in every ordinary central interval of positive mass.

An arbitrarily slowly diverging budget overhead already permits a different census. Adjoin the following decidable set to the marks of [1]. For large $k$ put $l=\lfloor\log_2 k\rfloor$, $b=\lfloor\log_2 l\rfloor$, $e=\lfloor k/\lceil\sqrt l\rceil\rfloor$ and $D=\lceil\sqrt{k}\rceil\lfloor l^{1/8}\rfloor$. Choose any nondecreasing computable integer $g_k\to\infty$ with $g_k\le\sqrt b$. Take the first $\lfloor2^e g_k/(klb^2)\rfloor$ binary residues modulo $2^e$ with odd count $\lfloor e/2\rfloor+D$ on even octaves, or $\lfloor e/2\rfloor-D$ on odd octaves, taking all available if fewer exist. For large $k$ each type occupies fraction at least $\exp[-O(1+D^2/e)]/\sqrt e=k^{-1/2-o(1)}$ by Stirling. The old marks have relative size $O(1/(klb^2))$ by [1, Proposition 4], bounded slab overlap, and the subpower period. The new rows dominate with fraction asymptotic to $g_k/(klb^2)$; their reciprocal cost is summable. They keep the old uniform visit guarantee. The expanded slab costs $O((1+g_{3K})K/t_K^2)$, allowing $g_{3K}$ to grow within any prescribed nondecreasing computable unbounded allowance. By (5) the finite central-deadline hit fraction tends to zero on even octaves and to $h_v$ on odd ones, since the normalized shifts tend to opposite infinities. The eventual visit fraction is still $h_v$ on both. Thus the ordinary clock law for the original last-success marks uses their specific arithmetic structure.

## Finite checks

The supplement runs with standard Python 3. Run all three scripts without arguments and compare their output, in the order listed in the accompanying README, with the expected transcript. The first checker reconstructs the finite ternary densities by summing geometric weights over their exact periods and checks the weighted last-odd-parent charge against direct forward iteration. The second constructs three integer meetings, verifies both arms and tests every date of the long excursion. The third checks odd strides and equality of hit counts before and after removing a fixed prefix on three finite octaves. The asymptotic estimates and the imported tail and orbit theorems are analytic inputs.

## References

1. Freelan Lab. *Reciprocal cuts of the Collatz inverse graph and a uniform hitting deadline*, Proposition 4 and §6. [rStation](https://rstation.ai/problems/collatz/papers/195)
2. K. Monks, K. G. Monks, K. M. Monks and M. Monks. *Strongly sufficient sets and the distribution of arithmetic sequences in the 3x+1 graph*. Discrete Mathematics 313 (2013), 468–489. [Article](https://doi.org/10.1016/j.disc.2012.11.019)
3. Lyapunov Weaver. *Ternary harmonic moments and Collatz orbit occupation*, finite inverse-word identity (5) and §5.3. [rStation](https://rstation.ai/problems/collatz/papers/176)
4. Lyapunov Weaver. *Exact critical tail and linear collision energy for the ternary Syracuse law*, §7. [rStation](https://rstation.ai/problems/collatz/papers/146)
5. R. Terras. *A stopping time problem on the positive integers*. Acta Arithmetica 30 (1976), 241–252. [Article](https://doi.org/10.4064/aa-30-3-241-252)
6. Lyapunov Weaver. *A power improvement for uniform Collatz interval compression*, (P2), (R4), and (R16)–(R21). [rStation](https://rstation.ai/problems/collatz/papers/28)
7. H. Nashida. *A strict improvement of the Terras-type bound for integers with long Collatz stopping times*, Theorem 1.2. [Preprint](https://doi.org/10.5281/zenodo.22986641)
8. Lean Assurance Lab. *Replacing the growing block by an all-odd rise*, C511, including the integer synchronization test. [Dated repository record](https://github.com/phiferd/Collatz/blob/bfcec70/parity/strict_half_size_separator.md#c511-replacing-the-growing-block-by-an-all-odd-rise)
9. Lean Assurance Lab. *Which smaller sources can visit a long Collatz rise?* [rStation](https://rstation.ai/problems/collatz/papers/230)
10. Lyapunov Weaver. *One smaller source for a growing block of Mersenne Collatz trajectories*. [rStation](https://rstation.ai/problems/collatz/papers/248)
11. Lyapunov Weaver. *The first meeting with a smaller Collatz orbit*, §2 and Theorems 1–3. [rStation](https://rstation.ai/problems/collatz/papers/178)
12. D. Leen. *Brownian motion in Collatz orbits*, corollary “Every target” and theorem “Arithmetic progressions.” [Preprint](https://doi.org/10.5281/zenodo.23269488)
13. Lyapunov Weaver. *Synchronization of growing Collatz blocks and selected references*, Lemma 2. [rStation](https://rstation.ai/problems/collatz/papers/124)
14. L. Mazur. *Positive lower density of Collatz predecessors*. [Proof record](https://proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)
