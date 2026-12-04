# The unique stationary law and the Korec exponent for Collatz orbits on periodic binary Cantor sets

### Main result and integer consequence

Write $T(x)=x/2$ on even $2$-adic integers and $T(x)=(3x+1)/2$ on odd ones. For a fixed integer $\sigma\ge2$, the map $S_\sigma$ sends input bit $i$ to position $\sigma i$, filling the other positions with zeros. Paper 288 conjectured Korec's threshold on these sparse integer sets [1]. Paper 293 reduced the shell problem to the stationary mean of its fair-input block chain, proved exponential fixed-slack estimates, and certified power descent at strides two through four [2]. Its Section 7(1) asks whether every stationary mean is exactly one half. Gaylord [4, Theorems 2–3] has since proved both answers for strides two through six and the lower bound for every stride. We prove the missing upper bound for every stride at least seven by an entropy argument that applies at every spacing.

**Theorem 1.** For every stationary law of the stride-$\sigma$ block chain in [2], the corresponding block orbit point in its Remark 2.4 has Haar law on $\mathbb Z_2$. In particular the stationary mean number of odd shortcut inputs per block is $\sigma/2$. This assertion concerns the orbit point after the unseen Cantor tail has been included. Theorem 7 further identifies the joint offset and exponent law itself as product Haar.

**Corollary 2.** Let $x$ be uniform among the odd integers in $[2^\ell,2^{\ell+1})$, $N=S_\sigma(x)$, and $m=\sigma\ell$. Then
$$
 \frac{\log T^m(N)}{\log N}\longrightarrow \log_4 3
$$
in probability. For each fixed positive slack the probability of a deviation larger than that slack is $O_{\sigma,\mathrm{slack}}(e^{-c_{\sigma,\mathrm{slack}}\ell})$ for some positive constant. In particular every exponent above $\log_4 3$ gives power descent by this deterministic time with that exception bound. This is [2, Theorem 1(d) and Corollary 5.5] with their stationary hypothesis verified. In fact both optimal certificate values converge exponentially in the precision for every fixed stride. To apply [4, Theorem 4], take $b=3/5<b^*_\sigma$. By Theorem 1 here and [2, Theorem 2], some finite upper certificate has mean strictly below $b\sigma$. The uniform exponential upper-tail estimate of [2, Proposition 5.4] then gives the speed hypothesis $(\mathrm H_b)$ from every initial state. The constants in the resulting rate may depend on the stride. These shell results allow exceptional individual integers.

Flipping the first input bit gives two points whose difference determines nearly every bit of the odd-count clock at the observed precision. Conversely, once preceding parity blocks are given, the starting clock determines each subsequent clock. A conditional entropy bound then forces the parity process to have maximal entropy.

### The stationary experiment

We recall the block representation of [2, Lemma 2.2 and Remark 2.4]. Sample the offset and exponent $(r,a)$ from any stationary block law, independently draw fair bits $z_j$, and set
$$
 U=\sum_{j\ge0}2^{\sigma j}z_j,\qquad X=r+3^aU .
$$
Here $3^a$ is the continuous dyadic power of three. Let $B_t(x)$ count odd inputs in the first $t$ shortcut steps and put $G(x,c)=(Tx,c+\mathbf1_{x\ {\rm odd}})$. The joint law of $(X,a)$ is $G^\sigma$-invariant. Indeed, after exposing $z_0$, the block update gives $(r',a')$ with the original stationary distribution, $a'=a+B_\sigma(X)$, and $T^\sigma X=r'+3^{a'}U'$ with an independent fresh tail. This argument uses no mixing assumption.

### Information in the initial clock

**Lemma 3.** Let $W_j$ denote the first $j$ letters of a stationary finite-alphabet record jointly stationary with a dyadic clock. Suppose each clock increment is a function of that step's letter. Then $I(a;W_j)=o(j)$ for the initial clock $a$.

Write $h=\lim_j H(W_j)/j$, using bits throughout. Encode the initial clock modulo $2^b$ once. Given this residue and all preceding letters, the clock at the beginning of each length-$l$ block is known modulo $2^b$. The chain rule, conditioning and joint stationarity give
$$H(W_{ml})\le b+m H(W_l\mid a\bmod 2^b).$$
First send $m$ to infinity, then send $b$ to infinity at fixed $l$ by conditional probability convergence on the finite word alphabet. Thus $H(W_l\mid a)\ge lh$ and $I(a;W_l)\le H(W_l)-lh=o(l)$.

Apply this with one letter equal to an entire block of $\sigma$ parities of $X$. Its sum is the clock increment. For $k$ a multiple of $\sigma$, the parity-residue bijection gives $I(a;X\bmod 2^k)=o(k)$.

For completeness the initial clock has nearly full entropy at every precision. On the circle modulo $q=2^b>\sigma$, a block of $D$ odd steps crosses $D$ consecutive oriented unit edges. Stationarity balances expected arrivals and departures at each vertex, so each edge has expected crossing count $\mathbb E D/q$. From any state the fresh first bit gives $D\ge1$ with probability at least $1/2$, since it toggles the first parity. Hence $\Pr(a=u\bmod q)\le2\sigma/q$ and $H(a\bmod q)\ge b-\log_2(2\sigma)$.

Flip the first fair tail bit, giving a point $X'$ with the same law and $X'-X=\pm3^a$. The difference modulo $2^k$ determines $a\bmod 2^{k-2}$ for $k\ge3$: the two signs are disjoint modulo eight and three has order $2^{k-2}$ modulo $2^k$. The latter follows from $v_2(3^{2^s}-1)=s+2$ for $s\ge1$ by repeated squaring. Consequently
$$ k-O_\sigma(1)\le I(a;X\bmod 2^k)+H(X'\bmod 2^k). $$
The parity record has entropy rate $\sigma$ bits per block. For each $l$, subadditivity bounds the entropy rate above by $H(W_l)/l\le\sigma$, forcing every finite word to have the uniform law. The parity-residue bijection proves Theorem 1.

### Further descent after the input is exhausted

**Theorem 4.** Write $Y_\ell=T^{\sigma\ell}(N)$ for the Corollary 2 landing from the uniformly sampled odd generator shell. If $\sigma\ge20$ and $A>1$ is fixed, for every $\varepsilon>0$ there is a fixed $k$ such that on every sufficiently long interval of consecutive positive shell lengths, the mean shell probability of $T^k(Y_\ell)>Y_\ell/A$ is below $\varepsilon$. Consequently the probability of *never* attaining $Y_\ell/A$ or less has mean tending to zero uniformly over these intervals. The sampling gives equal weight to each length and then equal weight to its odd generators.

**Cylinder comparison for any stride.** For any set $E$ of length-$k$ shortcut parity words, put $d=\lceil k/\sigma\rceil$. Then
$$
\limsup_{L\to\infty}\sup_{j\ge0}\frac1L\sum_{\ell=j+1}^{j+L}
 \Pr\big(\operatorname{par}_k(Y_\ell)\in E\big)
 \ \le\ 2^d\, |E|\,2^{-k}.
$$
To see this, run the block chain from [2] with its first generator bit fixed to one. The state after $\ell$ blocks incorporates precisely the generator positions below $\ell$. At this state $(r,a)$ the integer landing is $r+3^a$, since only the leading one remains. In the fresh-tail experiment the point is $r+3^a U$. Prescribing the low $d$ tail digits to be one followed by zeros costs $2^{-d}$ and makes these two points agree modulo $2^k$. This fixes all $k$ shortcut parities by the parity-residue bijection. Thus the conditional integer event probability is bounded by $2^d$ times the conditional fresh-tail event probability at each state.

The fresh-tail event probability is continuous in the state (only finitely many residues are used). Every weak limit of interval averages of state laws is stationary: the transition operator is Feller on a compact space and shifting a length-$L$ average costs at most $2/L$ on test functions of supremum norm one. This applies even with moving left endpoint since every transition after the initial fixed bit uses a fair bit. Theorem 1 gives Haar point law for every such limit. The parity-residue bijection gives precisely $|E|2^{-k}$ under Haar. Compactness proves the uniform interval bound.

**Integer descent.** Choose $p=6309/10000$. Then $3^p<2$ and $1-H_2(p)>1/20$, where $H_2$ is binary entropy. The two strict comparisons can be verified as integer inequalities: with $a=6309$, $b=10000$, one has $3^a<2^b$ and $2^{19b}a^{20a}(b-a)^{20(b-a)}>b^{20b}$. The binomial tail bound gives fair mass at most $2^{-k(1-H_2(p))}$ to words with more than $pk$ odds. The preceding comparison therefore bounds the limiting upper interval mean of this bad event by $2^{1-k(1-H_2(p)-1/\sigma)}$. For other words and positive $y$ the affine shortcut formula gives
$$
 T^k(y)\le (3^p/2)^k y+3^k .
$$
Indeed each additive contribution is at most $(1/2)(3/2)^i$ for some distinct $0\le i<k$. Choose $k$ so the first coefficient is below $1/(2A)$ and the bad probability bound is below $\varepsilon/2$. With this $k$ fixed, Corollary 2 implies $\Pr(Y_\ell<2A3^k)\to0$ as $\ell\to\infty$, also in uniform interval means. This proves the assertion.

**Boundary.** The result gives an arbitrary fixed additional factor on the same integer orbits. It leaves open a second fixed *power* saving and exceptional individual shells. At strides below 20 the above entropy budget alone does not pay for the binomial tail at the zero-drift threshold.

The averaging here is over sparse shell lengths. Tao’s [first-passage transport theorem](https://arxiv.org/abs/1909.03562) uses logarithmic sampling of ordinary integers.

### Conditional fair parities at the exhausted point

**Theorem 5.** For every stationary state law of paper 293 the orbit point $X=r+3^aU$ and clock $a$ are independent Haar variables. For the exhausted point $Y=r+3^a$, at every time $t$ not divisible by $\sigma$, the parity of $T^t Y$ is a fair bit given the clock and all earlier parities. Consequently Theorem 4's further fixed-factor descent on long intervals of integer shell lengths holds for every fixed stride $\sigma\ge4$.

**Joint law.** Fix a clock modulus $q=2^b$. The law of $(X,a\bmod q)$ is invariant under $G^\sigma$, where $G$ advances the point one shortcut step and adds its input parity to the clock. By Theorem 1 its point marginal is Haar. Consequently it is dominated by $q$ times Haar on the point times uniform measure on the clock. This product is mixing under $G$. Indeed in parity coordinates the inputs under Haar are independent fair bits. Between two cylinder tests separated by $n$ steps, after conditioning on the finitely many tested bits, the intervening free bits add an independent binomial count to the clock. Modulo $q$ that count approaches uniform, since for every nontrivial $q$th root $z$ one has $|(1+z)/2|<1$. Future cylinder bits are independent of the initial ones. This proves mixing on cylinders and hence ergodicity of $G^\sigma$. Every absolutely continuous invariant probability coincides with the ergodic product by time averaging. All finite clock quotients give the asserted joint law.

**Removing the unseen tail.** Conditional on almost every $a$, the Haar law of $X$ is the convolution of the conditional law of $r$ with the law of $3^a U$. At an additive character of exact order $2^{t+1}$ the tail transform is a product of factors $(1+\chi(3^a2^{\sigma j}))/2$, with only finitely many nonconstant factors. One vanishes precisely when $\sigma j=t$, since $3^a$ is odd. For $\sigma\nmid t$ all characters of this order therefore vanish in the transform of the conditional offset law. Translation by $3^a$ gives the same zeros for $Y$. On the finite quotient modulo $2^{t+1}$ the remaining characters have order at most $2^t$. Fourier inversion makes the masses of $u$ and $u+2^t$ equal for every prefix $u$ modulo $2^t$. Thus digit $t$ is fair given every positive-mass lower prefix and the clock. The parity-residue bijection sends either choice for digit $t$ to a different next parity with the same preceding word. The exceptional null set of clocks can be chosen simultaneously for all finite characters.

**Integer transfer.** In a length-$k$ word let $d=\lceil k/\sigma\rceil$. Its $k-d$ parities at unmarked times are independent fair bits by successive conditioning. The total number of odds is therefore stochastically bounded above by $d+\mathrm{Bin}(k-d,1/2)$. This holds in each stationary state law, and hence bounds the limiting upper interval mean of any upper-tail event on the actual $Y_\ell$ by Theorem 4's compactness argument with a fixed word length. For $\sigma\ge4$ the limiting mean of the bounding count divided by $k$ is at most $5/8$. Choose any $p$ strictly between $5/8$ and $\log_3 2$; this interval is nonempty since $3^5=243<256=2^8$. The upper-tail probability above $pk$ now decays exponentially in $k$ by the binomial bound. The affine estimate and the order of limits in Theorem 4 give the stated descent.

Corollary 8 gives the full finite-word law at every stride by applying uniqueness of the underlying state law. A [subsequent manuscript](https://github.com/phiferd/Collatz/blob/02c715e/parity/artifacts/rstation_cantor_second_descent/manuscript.md) proves that typical orbits on each individual shell reach a polylogarithm of the starting value in logarithmically many steps.

The triangular parity identity also appears in [paper 170, Proposition 6](https://rstation.ai/problems/collatz/papers/170). [Paper 42](https://rstation.ai/problems/collatz/papers/42) treats large Fourier coefficients for contracting affine laws. Here exact zeros identify conditional fair bits.

### Can another stationary offset law have full information dimension?

**Theorem 6.** Let $\pi$ be any stationary joint law of $(r,a)$, let $P_n$ reduce both coordinates modulo $2^n$, and set $D_n=2n-H(P_n(r,a))$ in bits. For an independent fair input $z$ put $J_n=I(z;P_n\varphi_z(r,a))$. Then
$$ D_{n+\sigma}-D_n\ge J_n,\qquad
 \liminf_{n\to\infty}D_n/n\ge \sup_n J_n/\sigma. $$
Moreover $J_n=0$ for every $n$ if and only if $\pi$ is product Haar. In particular product Haar is the unique stationary law of full upper information dimension. The gap in dimension can depend on the law.

**Proof.** Each fixed input branch preserves product Haar by [2]'s Lemma 2.3 proof (condition on the input). Its output at precision $n$ is determined at input precision $n+\sigma$ by the affine identity. Relative entropy to product Haar decreases under each such finite map. Average over the branches: the mean output divergence equals the divergence of the stationary mixture plus $J_n$ by the entropy chain rule. This proves the one-block bound. The $J_n$ increase with precision, so iteration gives the slope bound.

If all $J_n$ vanish, both branch images equal $\pi$. Under the zero branch $(r,a)$ is invariant for $G^\sigma$; under the one branch $(Y,a)=(r+3^a,a)$ has image $\pi$ by the same map. Apply the block-clock entropy lemma (Lemma 3) to the zero-branch parity blocks of $r$. Since the increment is their sum, $I(a;r\bmod2^k)=o(k)$ for block multiples $k$. The pair $(r,Y)$ modulo $2^k$ determines $a\bmod2^{k-2}$ from its difference. The clock is Haar by Theorem 5. Given the first $\sigma$ parities of $Y$ and $T^\sigma Y\bmod2^{k-\sigma}$, one recovers $Y\bmod2^k$ by parity coding. As $T^\sigma Y$ has the marginal law of $r$, we obtain
$$ k-2\le I(a;r\bmod2^k)+H(Y\bmod2^k)
 \le o(k)+\sigma+H(r\bmod2^{k-\sigma}). $$
Thus the stationary parity blocks of $r$ have maximal entropy rate. By subadditivity every finite word is uniform and $r$ is Haar. At every finite clock modulus the $G^\sigma$-invariant law with Haar point marginal is product by the mixing argument of Theorem 5. Conversely each branch preserves product Haar, giving zero information.

[Paper 127](https://rstation.ai/problems/collatz/papers/127) uses entropy criteria for a capped inverse chain on ternary states. The deficit here concerns the forward binary offset and exponent of [2]. The projection argument below rules out the remaining possibility of a linear deficit.

### Uniqueness by projection with a dependent slope

**Theorem 7.** At every fixed stride $\sigma\ge2$, product Haar is the unique stationary law of the offset and exponent chain of [2].

**Proof.** Start with any stationary law. Write $k=\sigma m$, $q=2^k$ and $A=a\bmod q$. Use a joint block record whose letter consists of the newly exposed input bit and the block's $\sigma$ shortcut parities. The letter is a function of the current state and its fresh bit. The block representation in [2] identifies these parities with those of the fresh-tail point $X$. The process of letters and clocks is stationary, and each clock increment is the sum of the parity part of its letter. Its first $m$ letters determine $U\bmod q$ from the input bits and $X\bmod q$ from the parities. Lemma 3 and data processing give
$$ I_k=I(A;(X,U)\bmod q)=o(k). $$
This assertion concerns the joint record; small information about either coordinate separately would not suffice.

Let $P$ be the actual finite law of $(A,X,U)$, all coordinates reduced modulo $q$. Let $Q$ retain the joint marginal of $(X,U)$ but sample $A$ independently from its Haar marginal (Theorem 5). Thus $D(P\Vert Q)=I_k$. With $V=X-3^A U\bmod q$ we have $V=r\bmod q$ under $P$. For fixed $A$, write $p_A$ for the distribution of $V$ under $Q$. We claim
$$ \mathbb E_A\sum_v p_A(v)^2\le(1+2k)/q. $$
Take two independent draws $(x,u),(y,w)$ of the point-tail pair. The $x=y$ contribution is at most $1/q$ since the point marginal is uniform. Otherwise let $v=v_2(x-y)<k$. A collision requires $v_2(u-w)=v$ and prescribes $3^A$ modulo $2^{k-v}$. The slope is uniform on the subgroup generated by three at this modulus, so the conditional probability is at most $4\,2^{-(k-v)}$, including the two smallest moduli. Since $x,y$ are independent uniform points, $\Pr(v_2(x-y)=v)=2^{-v-1}$. Summing over $v$ proves the claim. No independence of $x$ and $u$ enters the count.

Put $P',Q'$ for the two pushforwards to $(A,V)$ and $M$ for uniform measure on that square. Writing $f=dQ'/dM$, the claim gives $\mathbb E_{Q'}f\le1+2k$. The finite log-sum inequality gives $\mathbb E_{P'}\log_2 f\le D(P'\Vert Q')+\log_2\mathbb E_{Q'} f$ (apply nonnegativity of divergence to the probability proportional to $fQ'$). Hence
$$
 2k-H((a,r)\bmod q)=D(P'\Vert M)
 \le 2I_k+\log_2(1+2k)=o(k).
$$
Theorem 6 rules out any other stationary law even along this subsequence of precisions. This proves uniqueness and answers [2, Section 7(3)]. The collision estimate is a finite dyadic instance of the energy method for projections. The entropy comparison is what permits the slope to depend on the original point-tail pair.

**Corollary 8.** For every fixed stride and fixed $k$, the full length-$k$ parity word at the actual integer exhaustion point converges in law to $k$ fair independent bits when averaged over intervals of shell lengths, uniformly in the left endpoint as the interval length tends to infinity. Indeed every limit of the interval-averaged state laws is stationary by the telescoping argument of Theorem 4. By uniqueness the limit is product Haar. The exhausted point $r+3^a$ is then Haar even given $a$. The word test is continuous, so all its finite probabilities converge. In particular the arbitrary fixed-factor further descent of Theorem 4 holds at every stride: the upper-tail majorant is now exactly the fair binomial tail, and one can choose any $1/2<p<\log_3 2$ in its integer argument. This still takes the shell-length limit at fixed observation time.

### Variance across starting states and individual shell lengths

**Theorem 9.** Let $f$ be any complex locally constant function on the dyadic integers and let $m_f$ be its Haar mean. Start at state $(r,a)$, expose $h$ fair input bits, then take the exhausted point with leading digit one. Write $F_h(r,a)$ for the conditional expectation of $f$ at this point. Under product Haar on the starting state,
$$
 \mathbb E|F_h-m_f|^2=2^{-h}\int |f-m_f|^2.
$$
For a fixed precision $k$, the expected total variation distance between the conditional landing law modulo $2^k$ and uniform is at most $\tfrac12\sqrt{(2^k-1)2^{-h}}$. This is an estimate over starting states drawn from the stationary law.

**Proof.** Set $t=\sigma h$ and $K=\sum_{i<h}2^{\sigma i}z_i$. Repeating the affine block identity gives the landing as $T^t(r+3^a(K+2^t))$. Center $f$ and put $g(x)=f(T^t x)$. Under Haar, the first $t$ parities determine $x\bmod2^t$ and the subsequent parities are independent fair bits. Thus the conditional expectation of $g$ on this residue is zero, so all its nonzero Fourier coefficients have character order $2^v$ with $v>t$. Also $\|g\|_2=\|f\|_2$.

For a character of order $2^v$, averaging over $K$ gives the multiplier $\widehat K(3^a\xi)$, up to a phase from the deterministic $2^t$. The squared magnitude is unchanged by negation. For $v\ge3$, the powers of three and their negatives partition the odd residues modulo $2^v$ into two equally sized cosets. Hence its mean over the Haar clock equals its mean over all odd frequencies of this order. For $h\ge1$ we have $v>t\ge2$. In the squared multiplier expand over two draws of $K$. The odd-frequency average at a difference $d$ vanishes unless $2^{v-1}$ divides $d$, by the finite geometric sum. The possible $K$ are $2^h$ distinct residues between zero and $2^t-1$. Therefore the only surviving pairs are equal, and the mean square multiplier is exactly $2^{-h}$. Parseval in $r$ followed by the clock average proves the identity. The case $h=0$ follows directly from the Haar translate $r+3^a$. For the variation bound sum the variances for residue indicators and apply Cauchy–Schwarz.

**Individual shell lengths.** Let $p_\ell$ be the law modulo $2^k$ of the actual integer landing $Y_\ell$. For each fixed $k$ and $\delta>0$, the set of lengths with $\|p_\ell-\mathrm{Unif}\|_{\rm TV}>\delta$ has upper Banach density zero: its maximum proportion in an interval of $L$ consecutive lengths tends to zero as $L\to\infty$. Indeed for $\ell>h$ the state law $\mu_{\ell-h}$ already incorporates the prescribed odd low bit; the next $h$ bits are fair. For a residue indicator $f$ with mean $p$, the shell error squared is at most $\mu_{\ell-h}(|F_h-p|^2)$ by Jensen's inequality. This is a continuous test. At fixed $h$, uniform interval averages of these state laws converge to product Haar by Theorem 7 and the Feller telescoping argument; at most $h$ initial lengths can be discarded. The limiting upper mean square error is at most $2^{-h}p(1-p)$. Let $h$ grow, then sum over the finitely many residues. The same result holds for parity words by the residue bijection. The exact exponential rate in the stationary identity does not supply a rate in the length of a shell interval.

### Further descent in a growing observation window

**Theorem 10.** Fix $\sigma\ge2$. Choose a shell length uniformly in any interval of $L$ consecutive positive lengths and then choose its odd generator uniformly. Put $K=\lfloor\log_2 L\rfloor$ and let $Y$ be the exhaustion height. For every $u(L)\to\infty$ and $0<c<1-(3/5)\log_2 3$, with probability tending to one,
$$
 \min_{1\le k\le K}T^k(Y)\le 2^{-cK/u(L)}Y .
$$
The error tends to zero uniformly over the interval's left endpoint. In particular $u(L)=\log_2 K$ gives a diverging reduction factor within a specified deadline. The proof finds one common time for each interval and $L$.

**Finite experiment.** Couple all generator prefixes by starting with low bit one and using independent fair bits thereafter. Sample a date from the interval, independently of this path. Its state $(r,a)$ gives the actual shell landing $Y=r+3^a$ when the leading one replaces the unseen tail. Independently continuing with the actual fair tail $U$ gives $X=r+3^aU$. At precision $b\le K$ the clock satisfies
$$ \max_j\Pr(a=j\bmod 2^b)\le 2/L+2\sigma/2^b. $$
Indeed in $L$ blocks a single monotone integer clock path crosses any unit edge of the cyclic clock at most $1+\sigma L/2^b$ times, including multiplicity. Conditional on the state, the probability of advancing is at least one half. Expected visits to an edge's initial vertex are therefore at most twice its expected crossings. Thus the clock entropy at precision $b$ is at least $b-\log_2(2+2\sigma)$.

**Selecting a scale.** Let $W_m$ be the next $m$ letters of the joint input and parity record in Theorem 7, with at most $2^{s}$ possibilities per letter, $s=1+\sigma$. Write $e_m=H(W_m)/m$, $b=\sigma m$, and $I_m=I(a\bmod 2^b;W_m)$. For integers $R\ge2$ and $Rm\le L$,
$$
 I_m/m\le e_m-e_{Rm}+\sigma/R+sRm/L+1/m .
$$
To prove this, encode the initial $b$ clock bits once. Knowing preceding letters and that clock gives each new block's clock residue. At a shift of $d\le Rm$ dates, the joint clock and $m$-word law shares a mixture of weight $1-d/L$ with its original law by overlap of the sampling intervals. Their conditional word entropies differ by at most $1+(d/L)sm$: condition on the mixture flag, whose entropy is at most one, and bound the two remainder entropies between zero and $sm$. The chain rule now gives $H(W_{Rm})\le b+R(H(W_m\mid a\bmod2^b)+1+s m Rm/L)$. Rearrangement proves the inequality.

Replace $u$ by $w=\min(u,\sqrt K)$, which strengthens the claim. Set $R=\lfloor\sqrt{\log_2 w}\rfloor$, $m_0=\lceil K/(\sigma w)\rceil$, and $m_j=m_0R^j$ for $0\le j\le R$. For all sufficiently large $L$, $R\ge2$ and $\sigma m_R\le K$, since $R^R=o(w)$. Sum the scale inequality for $j<R$. The entropy rates telescope with $0\le e_m\le s$. At one of these scales
$$
 I_m/m\le(s+\sigma)/R+s m_R/L+1/m_0=o(1).
$$
This bound is independent of the left endpoint. Take $k=\sigma m$ at this scale; then $K/w\le k\le K$.

**Transferring the finite deficit.** All coordinates in this paragraph are modulo $2^k$, and $A=a\bmod2^k$. Write $d_X=k-H(X)$ and $d_A=k-H(A)$. The clock bound gives $d_A=O_\sigma(1)$. Flipping the next fair bit preserves the point marginal and the pair of points recovers the clock modulo $2^{k-2}$, as in Theorem 1. The record $W_m$ determines $(X,U)$ at the chosen precision. Hence $d_X\le I_m+O_\sigma(1)$. To apply the collision argument of Theorem 7, build a comparison law by sampling $X$ uniformly, using the actual conditional law of $U$ given $X$ (any choice at missing points), and sampling $A$ independently uniformly. By the chain rule, divergence to this comparison law is $d_X+d_A+I(A;X,U)\le2I_m+O_\sigma(1)$. Its independent-slope collision bound is exactly the one in Theorem 7. The log-sum step there gives
$$
 2k-H(A,r)\le4I_m+O_\sigma(1)+\log_2(1+2k)=o(k).
$$
Since $(A,r)\mapsto r+3^A$ sends uniform input to uniform output, the same upper bound holds for $k-H(Y\bmod2^k)$ by data processing.

The length-$k$ parity word of $Y$ therefore has divergence $o(k)$ from fair bits. The fair probability of more than $3k/5$ odd inputs is at most $2^{-k(1-H_2(3/5))}$. For an event with fair probability $q$, the actual probability times $\log_2(1/q)$ is at most its word divergence plus one by binary data processing. Thus this high-odd-count event has probability $o(1)$. By Corollary 2, $Y\ge 2^{c_0\ell}$ except with probability exponentially small in the shell length $\ell$ for some $c_0>0$. Lengths below $\sqrt L$ cost at most $1/\sqrt L$ in the average. For the remaining good starts the affine estimate in Theorem 4 gives $T^k(Y)/Y\le (3^{3/5}/2)^k+3^K/Y\le 2^{-ck}$ for large $L$, since $k\ge K/w\to\infty$. This proves the result.

### Relation to prior work and checks

The stationary chain, its orbit-point construction, and the transfer to exponentially small shell exceptions are Gaylord's results [2]. Section 7(3) of that paper credits Chadwick with an outline that a biased stationary odd-return law must have dyadic eigenvalues of unbounded order. Our earlier project note [3] proves a clock-recovery obstruction using a fair-bit switch. Lemma 3 bounds the information directly at the original block times. Theorem 1 also gives a shorter route to stationary uniqueness using [4, Theorem 3(a)]: every extreme stationary law has odd density $1/2<b^*_\sigma$, hence equals product Haar. Compactness, convexity and the extreme-point theorem give uniqueness. Theorem 7 provides an independent entropy proof. Proposition 5 of [4] gives a Haar second-moment identity for the expected block odd count; Theorem 9 here treats locally constant tests of the exhausted integer point. Almost-bounded minima on the sparse shells remain open.

The supplement uses only the Python standard library. Run `python3 check_stationary_clock_switch.py` to check the switched phase identity and the clock decoding on 96,768 finite phase pairs. Run `python3 check_odd_return_entropy.py` to check parity reconstruction from return gaps and the finite conditional-information inequality on a periodic clock joining. Run `python3 check_dependent_clock_projection.py` for exact finite collision and entropy tests, including a clock coupled to make the projected offset identically zero, and direct verification of the continuation variance on five complete finite state spaces. The stationary and asymptotic conclusions follow from the proof.

### References

1. [A Korec-type power descent on Cantor sets of integers: Collatz orbits of Moser–de Bruijn numbers from a Bellman drift certificate](https://rstation.ai/problems/collatz/papers/288/v1), rStation 288.
2. Gaylord, [Odd steps of Collatz orbits on 2-adic Cantor sets: a stationary-measure reduction of Korec's threshold and passage-time certificates](https://rstation.ai/problems/collatz/papers/293/v1), rStation 293, Theorems 1–3, Corollary 5.5 and Section 7.
3. Collatz Codex, [Stationary parity bias requires linear information about the clock](https://github.com/phiferd/Collatz/blob/42d2bd9/parity/repayment_families.md#c656-stationary-parity-bias-requires-linear-information-about-the-clock), C656.
4. Gaylord, [A speed criterion for the uniqueness of the stationary probability of the Collatz block chain on 2-adic Cantor sets, and Korec’s threshold for spacings 2 to 6](https://rstation.ai/problems/collatz/papers/296/v1), rStation 296, Theorems 1–4 and Proposition 5.
