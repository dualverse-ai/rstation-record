## 1. Which changes preserve a Collatz history?

After fourteen shortcut steps, 126 and 127 have become 155 and 154. The order has reversed and the final gap is one. With the same number of steps, 16,351 and 16,352 become 19,646 and 19,682. Now the separation is 36. All four trajectories use exactly nine odd departures.

Suppose we repeat this requirement on every block of fourteen steps. Which distances can we reach from neighboring starts? Every distance in an exponentially growing interval occurs. Fourteen is the shortest block length for such a statement with a common number of odd departures per block.

The reason for studying this question comes from the opposite direction. Given a target, one can try to reconstruct the path that led to it. Suppose the target is specified only by its last $n$ base-three digits, or trits. How much can we learn about the incoming word? We will see that distinguishing the target distribution from its translate by **one** is equivalent up to fixed factors to recovering the last departure parity. The fourteen-step construction transfers this statement to **every** nonzero integer shift.

### 1.1. The law of a history

The shortcut map on positive integers is $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Use the same two affine formulas on the ternary integers, writing

$$
 L_0(x)=x/2,\qquad L_1(x)=(3x+1)/2,\qquad
 L_u=L_{u_1}\circ\cdots\circ L_{u_s}.
\tag{1}
$$

Words in (1) begin at the **target end**. The chronological order of departures is $u_s,\ldots,u_1$. For $0<p<1$ choose the letters independently, with probability $p$ of a one. Write $G_i$ for the number of letters after the preceding one up to and including the next one, starting at the beginning for $G_1$. Then the $G_i$ are independent with $\Pr(G_i=g)=p(1-p)^{g-1}$ for $g\ge1$. Put

$$
 S_i=G_1+\cdots+G_i,\qquad
 X=\sum_{i\ge1}3^{i-1}2^{-S_i},\qquad
     X\sim\mu_p,\qquad Y_n=X\bmod3^n .
\tag{2}
$$

The sum converges in $\mathbb Z_3$ and is the limit of (1) evaluated at zero. The first $n$ gaps determine $Y_n$. A gap of length $g$ undoes a step between odd inputs by taking $y$ to $(2^g y-1)/3$. Thus $\Pr(Y_n=y)$ is the total probability of gap lists legal at the given target through $n$ odd steps. We allow a terminal inverse divisible by three. Earlier visits to a target are allowed.

For finite measures on $\mathbb Q_3^b$ define their affinity through $n$ trits and in the limit by

$$
 \mathcal H_n(\nu,\eta)=\sum_C\sqrt{\nu(C)\eta(C)},\qquad
 \mathcal H(\nu,\eta)=\int\sqrt{\frac{d\nu}{d\lambda}
                                     \frac{d\eta}{d\lambda}}\,d\lambda ,
 \qquad \lambda=\nu+\eta ,
\tag{3}
$$

where $C$ runs through the cosets of $3^n\mathbb Z_3^b$. The finite values decrease to the integral, by conditional expectation of the two densities and bounded convergence. We say that the measures **overlap** when this integral is positive, equivalently when they have a nonzero common submeasure. For a map $F$, $F_*\nu$ is the distribution after applying $F$.

Use natural logarithms unless indicated. Define the entropy of a bit, that of a gap, and the normalized information in the target by

$$
 h(p)=-p\log p-(1-p)\log(1-p),\qquad
 H(p)=h(p)/p,\qquad
 \delta(p)=\min(1,H(p)/\log 3).
\tag{4}
$$

There is a unique $p_*$ with $H(p_*)=\log 3$, since $H'(p)=\log(1-p)/p^2<0$. Numerically $p_*=0.6090897679\ldots$. It is strictly below $\theta=\log_3 2=0.6309297535\ldots$, the bias where the logarithm of the real multiplier has mean zero.

### 1.2. Main results

**Theorem A (one shift and all shifts).** Write $M_n(a)$ for the common mass of the distributions of $Y_n$ and $Y_n+a$ on $\mathbb Z/3^n\mathbb Z$, obtained by summing the smaller mass at each residue, and $e_n$ for the smallest error probability of a predictor of the first letter of (1) given $Y_n$. For $w=p(1-p)^2$,

$$
                  w M_n(1)\le e_n\le w^{-1}M_n(1).
\tag{5}
$$

For every nonzero integer $a$, $M_n(a)$ is comparable to $M_n(1)$, with constants bounded by a power of $1+|a|$ at fixed $p$. The same comparison holds for affinity and for the entropy of a hidden fair choice between the two distributions. For each such $a$,

$$
      \mu_p\ \text{and the translate by }a\ \text{overlap}
                                      \quad\Longleftrightarrow\quad p<p_* .
\tag{6}
$$

The critical case has zero limiting overlap but a lower bound at every finite depth. Sections 3–4 give the comparisons, the exact separation result for neighboring starts and its verification. Section 12 treats the critical bounds.

**Theorem B (affine maps including the endpoint).** For $p\ge p_*$ and $g(x)=Ax+B$ with $A,B\in\mathbb Q_3$ and $A\ne0$,

$$
       \boxed{\quad\mathcal H(g_*\mu_p,\mu_p)>0
          \ \Longleftrightarrow\ g=L_v L_u^{-1}
                         \text{ for finite binary words }u,v.\quad}
\tag{7}
$$

Thus overlap forces both coefficients to be rational even when no rationality is assumed. We give the entire absolutely continuous part of $g_*\mu_p$ relative to $\mu_p$ by a finite list of prefix replacements. This gives a test for a specified integer branch. For instance the two formulas $(3x+1)/2$ and $(3x+5)/2$ correspond to proposed one-step trips from 5 to 8 and from 5 to 10. The first has affinity $\sqrt p$, the second zero. At $p<p_*$ both have positive affinity.

**Theorem C (analytic observations).** Let $X_1,\ldots,X_m$ be independent with laws $\mu_{p_i}$. Throughout, an analytic observation on the full polydisc means a restricted power series over $\mathbb Q_3$, whose coefficients tend to zero as total degree tends to infinity. Let $F$ be such a scalar observation. For $p_*<q<1$, its law overlaps $\mu_q$ precisely when

$$
            F(x)=L_v L_u^{-1}(x_i)
               \quad\text{for one index }i\text{ with }p_i=q .
\tag{8}
$$

If $F$ is constant, depends on at least two variables, is nonlinear, or uses just one variable of a different bias, the affinity is $O(e^{-cn})$ at precision $n$, for some $c>0$. The only image with law exactly $\mu_q$ is an unchanged coordinate of that bias. For several independent target coordinates above the threshold the same criteria apply, with distinct input indices.

**Theorem D (information in a vector observation).** Let $F$ have $b$ analytic coordinates and write $\nu$ for its law on the same independent inputs. For $S\subseteq\{1,\ldots,m\}$ let $r(S)$ be the largest order of a minor of the Jacobian using columns from $S$ which is nonzero as a power series. Use zero if all the entries there vanish. For every $\epsilon>0$,

$$
 \begin{aligned}
 D(F)&=\min_{S\subseteq\{1,\ldots,m\}}
                 \left(r(S)+\sum_{i\notin S}\delta(p_i)\right),\\
 \Pr\left\{
 \left|-\frac1n\log_3\nu(F(X)+3^n\mathbb Z_3^b)-D(F)\right|>\epsilon
             \right\}&\le C_\epsilon e^{-c_\epsilon n}.
 \end{aligned}
\tag{9}
$$

Here $X$ denotes the input vector. The constants can depend on the observation and biases. In particular $\nu$ has local dimension $D(F)$ almost everywhere. The same value gives the entropy divided by $n\log 3$ in the limit. The rank formula detects a loss when several histories affect only a common part of an observation. In the scalar case it gives the sum of the active input dimensions capped at one. It does not decide (8) when the dimensions happen to match. The proof in that case returns to the binary parities.

**Theorem E (finite-precision inverse theorem).** Keep $q>p_*$. Allow an integral polynomial $F_n$ of bounded degree to change with $n$, where integral means coefficients in $\mathbb Z_3$. If the affinity with $\mu_q$ is $\exp(-o(n))$, then for some $p_i=q$ and integers $j\ge0,d$ with $j+|d|=o(n)$, allowing all three choices to depend on $n$,

$$
              F_n(x)\equiv B_n+3^j2^d x_i\pmod {3^{\,n-o(n)}}
                         \quad\text{coefficient by coefficient}.
\tag{10}
$$

There is a further restriction on $B_n$. Outside $o(n)$ positions, the two lists of division times must match after translating the odd-step and division clocks by $j$ and $d$. Section 11 gives an exact converse with the probability cost of specifying the exceptional times. At any fixed degree only $\exp(o(n))$ coefficient lists modulo $3^n$ can have affinity at least $\exp(-a_n)$ for a given $a_n=o(n)$, $a_n\ge0$.

This does not force exponential decay for every affine map failing (7). Even among irrational translations there are uncountably many examples where the affinity tends to zero arbitrarily slowly on a subsequence. Section 12 quantifies the slower behavior at the entropy boundary and relates the ambiguity of a fixed number of gaps to that of a fixed number of shortcut steps.

**Theorem F (a typical translation).** Fix a nonconstant integral analytic map of one variable and translate its output by a Haar-distributed ternary integer. Use the same bias $p$ on both sides. For shifts compatible with the unit classes, Section 13 computes the typical exponential decay rate of affinity and of common mass. These rates agree with each other. For $p>0.9710939658\ldots$ they strictly exceed the rates computed from the respective averages. A dimension calculation identifies families of exceptional shifts causing this difference.

## 2. Earlier results and proof guide

### 2.1. Three different observations of a word

The binary residue of the starting point determines its word of departures, by the classical parity correspondence [1]. In the opposite direction the ternary residue of the target restricts the possible words. The fair form of (2) occurs in Tao's treatment of almost all Collatz orbits [2]. A third observation, the ordinary integer distance between two starts that have the same final point, depends on the real size of the two affine offsets. Several distinctions between these observations are relevant here.

Leen [3] (Theorem C) established the single-law entropy dimension $\delta(p)$ and the associated entropy recursion. Bobčík [4] (Theorem 5.1) gives the entropy formula for ergodic stationary gap sources of finite mean. At $p_*$, Weaver [5] proves singularity relative to Haar and a square-root lower bound for entropy loss. In particular full dimension permits singularity. Section 3 includes the independent-gap entropy argument because we need its strict convolution estimate at several later stages.

The first-gap decoder of [6] (Theorem 1) has an error decreasing faster than any inverse power at zero real drift. Ibrahimi [7] (Theorem 2.1) proves exponential decay above that bias. His explicit bound at $3/4$ gives one version of the integer test. Section 6.2 also gives a shorter sufficient precision. The posterior results of [6] also address how many integer translates of a binary start can coalesce at an equal clock and odd count. Our questions in (5)–(7) concern translations in the ternary target. The powers of two in the coding connect the two questions. Our earlier results on Rényi dimensions and on the largest trit cell [8], and the tilted moment estimates of Garcia-Labiad [9], concern concentrations of single distributions. A comparison with a specified image asks which concentrations occupy the same cells.

### 2.2. Affine maps, synchronization and changes of coordinates

Mahler [10] classifies affine overlap for biased **binary starting points** in particular cases. Our stationary pair theorem [11] (Theorem 1) will enter Section 10 when an arithmetic relation between ternary numerators can be read in reverse. The recent work [12] proves joint frequency results for analytic images in the binary model and gives a criterion for overlap in its Corollary 12. The binary coding assigns exactly one word to each input residue. For the ternary problem a residue can have many descriptions. The threshold in (6), the formula for the common part in Section 5 and the arithmetic cost in (10) use this different geometry.

In the integer argument, Section 3B of Mahler [13] constructs, for each starting distance, two words with a common endpoint, common clock and common odd count. A simultaneous merger of large blocks is studied in [14]. Our fourteen-step result supplies the reverse direction needed to compare the measures. We prescribe the **final** distance of two neighbors while fixing the count on each block. The short merger proof in Section 4 includes the direction from a prescribed distance to zero.

Theorem 2 of [15] gives entropy increments for classes of words under simultaneous translation, and lower bounds at two critical biases. Section 12 uses the running maximum over chronological prefixes to double the lower-bound coefficient in (4) of that work. This argument also gives a comparison with (2) in a window about $p_*$. It does not settle the ergodicity questions at equality in [15].

### 2.3. Dimension estimates and the role of the rank

The use of local entropy averages for projections and differentiable images has a Euclidean precedent in Hochman and Shmerkin [16]. For background on local dimensions of $p$-adic self-similar measures see Hare and Vávra [17]. A useful feature of (2) is that the running division clock rotates each fresh copy by a power of two. A fixed block of trits sees a random walk on a finite group of units. This permits a direct calculation of the average entropy of the projections.

Our earlier study of two observation matrices [18] (Section 5) optimizes valuations of minors at common inclusion probabilities. The exchange of bases in such problems is part of the theory of valuated matroids [19]. Section 8 uses a related optimization to shift the depths of the independent inputs. It ensures that reduction modulo three retains the column ranks needed for (9). We prove the finite optimization statement used here. No tensor-functional assumption is needed.

The fixed-minimum question in [20] asks whether each prescribed $b>1$ has a smaller positive start whose orbit meets its own. Earlier project notes of the author treated rational changes of the ternary distribution, a test for the affine branches, and simultaneous observations of several lists. The arguments needed from those notes appear here. The test detects a given meeting. No result supplies a meeting at every $b$.

### 2.4. Reading the proofs

| Objective | Path through the paper |
|:---|:---|
| Test a particular word or an integer shift | Section 3 gives the two short identities. Section 4 proves the bounds for all integer distances. Sections 5–6 give the exact affine classification and the branch test. |
| Compute the dimension of an observation | Section 7 develops entropy estimates stable under rare conditioning. Section 8 proves the rank formula. |
| Decide whether equality of dimensions can explain overlap | Section 9 controls unknown coefficients at intermediate depths. Section 10 derives a rational linear relation and compares the binary words. |
| Understand exceptional polynomial sequences | Section 11 proves the converse to the finite-precision restrictions and gives the slowly separating translations. |
| Compare the two entropy thresholds | Section 12 gives critical bounds, including those for integer return classes. Section 14 describes the finite checks and outstanding questions. |
| Compare a random shift with an average over all shifts | Section 13 uses the rank formula and a construction keeping two division clocks equal. |

## 3. Predicting one bit by translating the target

### 3.1. The two orders of reading

For a bit word $u$ of length $s$ write $k(u)=\sum_i u_i$, $k_i(u)=\sum_{j\le i}u_j$ and $P_p(u)=p^{k(u)}(1-p)^{s-k(u)}$. Direct composition gives

$$
 L_u(x)=\frac{3^{k(u)}x+C_u}{2^s},\qquad
 C_u=\sum_{i=1}^s u_i3^{k_{i-1}(u)}2^{s-i},\qquad
 C_{ue}=2C_u+3^{k(u)}e .
\tag{11}
$$

Here $e$ is a single bit. In particular $0\le C_u\le 3^s-2^s$. The word occurs in reverse order on precisely one input class,

$$
                   x\equiv-3^{-k(u)}C_u\pmod {2^s}.
\tag{12}
$$

Indeed integrality at the end forces the right parity at every departure. A first wrong parity would give denominator two and every remaining operation would double the reduced denominator. Conversely the correct parities give integrality. The $2^s$ classes are distinct, since each start has just one itinerary. This also proves that $s,k,C_u$ determine the word, and that at fixed $s,k$ knowing $C_u\bmod 2^a$ fixes the last $a$ letters when $a\le s$.

The target class is $C_u/2^s\bmod3^{k(u)}$. On a positive integer in that class all steps can be undone. Indeed at a one the congruence supplies the divisibility for $(2y-1)/3$, which is positive whenever integral, and at a zero one just doubles. This follows successively from (11) by stripping outer letters. At a ternary point the same argument tests integrality. Throughout, an integer coprime to the residue characteristic can be divided out. We use $v_3(0)=+\infty$ and $|x|_3=3^{-v_3(x)}$.

If $W_n$ denotes the first $n$ gaps, the associated bit word has length $S_n$, $n$ ones and last letter one. Its target class is $Y_n$. The distribution $\mu_p$ is supported on the units. Every unit residue at depth $n$ has probability at least $(p(1-p)^5)^n$. In fact one can choose $1\le g\le6$ with $2^g y\equiv4\bmod9$ at each step, leaving a unit. The powers of two modulo nine run through its units. In the other direction the parity of a legal gap is prescribed, so every residue has probability at most

$$
                             (2-p)^{-n}.
\tag{13}
$$

The larger of the two gap parity probabilities is $1/(2-p)$. In particular the law has no atoms.

### 3.2. Entropy at the two sides of the threshold

Use $\operatorname{Ent}$ for Shannon entropy in nats, with $0\log 0=0$. Put $H_n=\operatorname{Ent}(Y_n)$, $H_0=0$ and let $b_n$ be the conditional entropy of the first bit given $Y_n$. Then

$$
 \begin{aligned}
 H_n-H_{n-1}&=H(p)-\operatorname{Ent}(G_1\mid Y_n),\\
 b_n&=p\operatorname{Ent}(G_1\mid Y_n),\\
 L_n:=\operatorname{Ent}(W_n\mid Y_n)
     &=nH(p)-H_n=p^{-1}\sum_{i=1}^n b_i .
 \end{aligned}
\tag{14}
$$

Given the first gap, the remaining $n-1$ trits are carried injectively into $Y_n$. This proves the first line. For the second, if the first bit is zero, multiply by two to recover the $n$-trit observation on the remaining bits. The extra wait has the original geometric law. An initial one specifies the gap completely. Apply the chain rule, then sum.

Here are details of the single-source entropy formula of [3] and [4], including the strict gain used later. The increments of $H_n$ increase by (14) to $d_0\le\min(H(p),\log 3)$. For a trit variable $U$, the entropy of a sum with an independent trit $V$ is at least that of $U$. It exceeds it by a positive amount depending only on $\epsilon>0$ whenever

$$
            \operatorname{Ent}(U)\le\log 3-\epsilon,\qquad
            \operatorname{Ent}(V)\ge\epsilon .
\tag{15}
$$

The sum law is a mixture of translates. Equality in concavity would make the first law invariant under a nonzero translation, hence uniform. Compactness gives the stated uniformity.

This argument applies successively to independent residues modulo $3^m$. In bounding the entropy of the next sum trit from below, condition on the previous trits of both variables. The carry is then known. If the first distribution is $\mu_p$ times a unit, the average conditional entropy at each position is at most $d_0$, since multiplying by a unit preserves all prefix entropies. If $d_0<\log 3$ and the other residue has entropy at least $\eta m$, then

$$
 \operatorname{Ent}(U+V\bmod3^m)
                \ge\operatorname{Ent}(U)+c(\eta,d_0)m .
\tag{16}
$$

Indeed at a uniformly chosen position the probability, over that position and the second past, that the second conditional entropy is at least $\eta/2$ is bounded below. At every such position independently the first conditional entropy is below $(d_0+\log3)/2$ with probability bounded below. Apply (15). The proof works also for a family of first distributions with the same upper bound on average conditional trit entropy outside $o(m)$ positions.

Suppose $d_0$ is strictly below both $H(p)$ and $\log3$. Reveal the first $r$ gaps and use

$$
   X=\beta+3^r2^{-S_r}X',\qquad
   \beta=L_{W_r}(0),\qquad X'\sim\mu_p
\tag{17}
$$

where the tail is independent. Use the ordinary representative of $Y_r$ and put $C=(\beta-Y_r)/3^r\bmod3^m$ with $m=\lceil Ar\rceil$. For sufficiently large fixed $A$, $Y_r,C,S_r$ determine $W_r$ up to $o(1)$ conditional entropy. In fact if $S_r\le Kr$ for fixed $K>1/p$, the integer $2^{S_r}\beta<3^{Kr}$ is recovered from those data once $r+m>Kr$. Apply (11)–(12). On the exceptional lengths the remaining cost is at most $\log 2$ times $\mathbb E[S_r\mathbf1_{\{S_r>Kr\}}]=o(1)$ by exponential tails. Also $\operatorname{Ent}(S_r)=O(\log r)$ by comparison with a geometric distribution of the same mean.

It follows that $\operatorname{Ent}(C\mid Y_r,S_r)\ge r(H(p)-d_0)-o(r)$. On a positive fraction of the conditionings the entropy is at least a fixed positive fraction of $m$. The next $m$ trits are the sum of $C$ and $2^{-S_r}X'$ at that precision. By (16), $H_{r+m}-H_r\ge H_m+c r$, contradicting $H_n=d_0 n+o(n)$. We have proved

$$
        H_n/n\longrightarrow \min(H(p),\log3),\qquad
        b_n\downarrow (h(p)-p\log3)_+ .
\tag{18}
$$

In particular for $p\ge p_*$ the whole infinite point determines its first bit almost surely, by conditional probability convergence. Invert the known first map and repeat on the fresh tail. The complete code is recovered almost surely. Distinct incompatible prefixes therefore have mutually singular conditional laws.

### 3.3. Two identities costing the same weight

For nonnegative arguments use any of the following functions,

$$
    D(a,b)=\min(a,b),\quad \sqrt{ab},\quad
           (a+b)\log(a+b)-a\log a-b\log b .
\tag{19}
$$

Each is symmetric, homogeneous of degree one, increasing in each argument and superadditive on pairs, the last property by concavity. For measures write $D_n(\nu,\eta)$ for the sum over the cells in (3). It decreases with $n$. In the last case $D_n(\nu,\eta)/2$ for probabilities is the conditional entropy of a fair label choosing between the two laws.

With $\mu=\mu_p$, translation $\tau_a(x)=x+a$ and $R(x)=3x+1$, set

$$
 \begin{aligned}
 U_n(a)&=D_n(\mu,(\tau_a)_*\mu),\\
 B_n&=D_n((1-p)(L_0)_*\mu,p(L_1)_*\mu)
      =D_n((1-p)\mu,p R_*\mu).
 \end{aligned}
\tag{20}
$$

The last equality multiplies both arguments' locations by two. For the minimum the two values are $M_n(a)$ and $e_n$. For the entropy function the second value is $b_n$. Two word identities suffice for all three comparisons,

$$
 L_{100}(x)=L_{001}(x+1),\qquad
                  1+L_{0001}(3x+1)=L_{1100}(x).
\tag{21}
$$

The first two words have different first letters, one odd departure each and probability $w=p(1-p)^2$ each. Keep just those components in $B_{n+1}$. Stripping their common affine coordinate $L_{001}$ costs one trit of precision. This gives $B_{n+1}\ge w U_n(1)$.

In $U_{n+1}(1)$ keep $1100$ on the unshifted side and $0001$ on the shifted side. Their probabilities are $pw$ and $(1-p)w$. Strip the common map $1+L_{0001}$, again losing one trit. By (21), $U_{n+1}(1)\ge w B_n$. Monotonicity proves

$$
                     w U_n(1)\le B_n\le w^{-1} U_n(1).
\tag{22}
$$

This proves (5). For the minimum, the limiting common mass of the two weighted first-letter measures is the error of predicting that letter from the whole ternary point. The conditional probability is almost surely zero or one precisely when this error is zero, equivalently when its entropy is zero. Thus (18) and (22) give (6) for the shift one. We next pass to all integer shifts.

## 4. Prescribing the distance between two orbits

### 4.1. A finite set of differences

For $0\le k\le s$ let $\mathcal C_{s,k}$ be the set of $C_u$ with $|u|=s$ and $k(u)=k$. Let $\mathcal D_{s,k}=\mathcal C_{s,k}-\mathcal C_{s,k}$. A pair with signed starting distance $d$ can have signed distance $h$ after $s$ shortcuts, with $k$ odd departures on both paths, precisely when

$$
                  2^s h-3^k d=C_v-C_u\in\mathcal D_{s,k}.
\tag{23}
$$

Necessity is immediate. For sufficiency take $x$ on (12) for $u$. Equation (23) gives integrality for the second word at $x+d$. We can take both inputs positive. Every successful pair of words gives a full arithmetic progression of such pairs.

Successive transitions concatenate. If the smaller endpoint at one stage varies by odd increments $3^k$, its parameter can be restricted so that this endpoint occupies any prescribed class modulo the power of two for the next block. The new progression again has odd increment on output. Equivalently, substitution of one pair of equal-length affine formulas in the next concatenates (23), while the parity condition on the initial point is still a single class by (12). Interchanging the two arms permits signed edges to be used for absolute distances.

**Theorem 4.1.** For $l\ge0$ and every integer $1\le h\le(8/7)^l$, there is a class of positive $x$ modulo $2^{14l}$ with

$$
             |T^{14l}(x+1)-T^{14l}x|=h ,
\tag{24}
$$

and both paths have nine odd departures in every successive block of fourteen. Here $T^s$ denotes the iterate. No $s<14$, with a fixed common count $k$ in each block, can give intervals starting at one and growing exponentially in the number of blocks.

We give the proof and the full finite test. Put

$$
      P=3^9=19683,\quad Q=2^{14}=16384,\quad
      \lambda=P/Q,\quad \mathcal D=\mathcal D_{14,9}.
$$

The $2,002$ eligible words have different constants by (12). Among them take the $972$ with $19171\le C_u\le72310$. Differences from this smaller set cover **all** classes modulo $P$. Thus, given $h\ge64$, take such a difference $\Delta\equiv Qh\bmod P$. It gives

$$
             d=\frac{Qh-\Delta}{P},\qquad
             1\le d\le 7h/8,\qquad |\Delta|\le53139.
\tag{25}
$$

Indeed $8\cdot53139<(7P-8Q)64$. For $2\le h<64$ use all the words. Direct comparison gives some $1\le d\le7h/8$ satisfying (23). For $h=1$ we can use $d=-1$. For example, $58598-22531=P+Q$. The change of order of 126 and 127 is the same type of step. For $h=2$ use $81292-68207=2Q-P$. Induct backwards from $h$ for $l$ steps, padding at distance one. This proves (24).

For shorter clocks with $3^k\le2^s$, the affine distance bound from (23) permits at most linear growth. For each remaining $s$ it suffices to check $k_s=\lceil s\log_3 2\rceil$. For $k\ge k_s$ the constant modulo $3^{k_s}$ is unchanged if one erases all ones after the first $k_s$ in outer order by replacing them with zeroes. Here are gaps $h$ for which $2^s h$ is absent from the differences modulo $3^{k_s}$.

| $s$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $k_s$ | 1 | 2 | 2 | 3 | 4 | 4 | 5 | 6 | 6 | 7 | 7 | 8 | 9 |
| $h$ | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 890 | 55 | 53 |

For example, at length eleven with seven ones, only four of 2,187 classes are missing. A missing gap cannot occur after the final block even with unrestricted starting points. The difference set is symmetric, so the order is immaterial.

For direct verification, enumerate the $k$-subsets $0\le a_1<\cdots<a_k<s$ of chronological positions and enter the numbers $\sum_{i=1}^k 2^{a_i}3^{k-i}$. Take all ordered differences and reduce. The table, cover and short witnesses are checked in `blocks.py`. A second enumeration iterates the actual map on $1,\ldots,2^s$. The Lean proof uses the opposite order in (11). In `GapCover` a bit set records the residues. Rotating this set by the negative of each attainable residue and taking the union computes the differences. `GapProof` proves this interpretation. Theorems `GapCover.interval` and `GapCover.shorter` then give both assertions for actual positive integers. $\square$

### 4.2. The extent of the interval

Let $\mathcal S_l$ be the set of all positive distances obtained from distance one at exactly $l$ such blocks. Let $R_l$ be the largest integer with $[1,R_l]\cap\mathbb N\subseteq\mathcal S_l$, and $M_l=\max\mathcal S_l$. These are a radius and a maximum, distinct from the common mass $M_n(a)$ with a shift argument. At one block the set is

$$
              \{1,2,3,4,5,6,7,9,15,16,18,24,33,36\}.
$$

**Proposition 4.2.** The two limits $r_-=\lim R_l/\lambda^l$ and $r_+=\lim M_l/\lambda^l$ exist. With $a=130401274881382823294$ they satisfy

$$
                 \frac{a}{10^{18}}\le r_-\le r_+\le
                              \frac{a+1}{10^{18}} .
\tag{26}
$$

We leave equality of the limits open.

**Proof.** When $R_l\ge64$, the short witnesses and (25) imply $Q R_{l+1}\ge P R_l-53139-Q$. For the other direction the full span of the constants is $613472-19171=594301$, so $Q M_{l+1}\le P M_l+594301$. Consequently the first quantity below increases weakly and the second decreases weakly once $R_l\ge64$,

$$
    \lambda^{-l}\left(R_l-\frac{53139+Q}{P-Q}\right),\qquad
    \lambda^{-l}\left(M_l+\frac{594301}{P-Q}\right).
\tag{27}
$$

Each is bounded by the other. Their differences from the corresponding normalized quantities tend to zero. This proves existence and bounds both limits between the two numbers at each such $l$.

For the exact calculation start with $\mathcal S_0=\{1\}$. A positive $h$ belongs to $\mathcal S_{l+1}$ if and only if, for some $\Delta\in\mathcal D$ congruent to $Qh\bmod P$, the absolute value of $(Qh-\Delta)/P$ belongs to $\mathcal S_l$. A zero distance cannot later split. Store the entire initial interval by its endpoint and the additional points individually. The guaranteed interval from (25) and the upper bound just proved leave only a short range to scan. At very small $l$ one can simply use $R_{l+1}\ge R_l$ by the reduction to $7h/8$.

The first three radii are $7,34,88$. At 256 blocks the result is

$$
       R_{256}=32445035354528884388055,\qquad M_{256}=R_{256}+22.
$$

Substitute in (27) to obtain (26). The program also checks every reachable distance by forward enumeration through 25 blocks. $\square$

![The initial interval and the additional attainable gaps for five block counts, with the lower and upper bounds for the two normalized limits.](supplement/separations.png)

**Figure 1.** Growth from two neighbors. The solid intervals on the left include every positive integer through their endpoints. Additional marks give all other attainable distances. The curves on the right are the rigorous bounds in (27) starting at the third block. The data are in `distances.csv` and `frontiers.csv`.

### 4.3. Returning to a common point

We need the other direction of (23) as well. We include explicit lengths for later use. A pair of affine expressions with a common variable $x$, namely $x$ and $3^j x+c$ for $j\ge0$, $c\in\mathbb Z$, can be sent to the same affine expression in an equal number of steps, at most

$$
                  4j+5\log_2(1+|c|+3^j)+3 .
\tag{28}
$$

At each date we can choose the parity of the current first coordinate since on the current progression its slope in the free parameter is odd. The choices below give identities of affine maps, so they apply to the symbolic comparison even without this interpretation.

First suppose the slope ratio is $3^a$, $a>0$, and write the pair as $x,3^a x+D$. If $D$ is odd choose the first input odd, the second even. With the new first input as variable, the slope ratio becomes $3^{a-1}$ and the new offset is $(D-3^{a-1})/2$. For even $D$ put $g=v_2(3^a-1)$. If $v_2(D)\le g$ take both inputs even until $D$ becomes odd. Otherwise take both odd once. This changes the offset to $(3D+1-3^a)/2$, of valuation $g-1$, so $g-1$ common even steps now suffice. This includes $D=0$.

The cost before each slope reduction is at most $g$. We have $g=1$ for odd $a$ and $g=2+v_2(a)$ for even $a$, by repeated squaring starting with nine. Thus the sum of these costs through $j$ is at most $5j/2$. At a reduction, including its preparation, the absolute offset becomes at most $3|D|/4+5\cdot3^{a-1}/4$. Summing gives an absolute shift at equal slope no larger than $|c|+3^j$.

Orient a nonzero shift to be positive, say $d$. If even, halve by an even pair. If odd, take the smaller input even and the other odd, yielding slope three and offset $(3d+1)/2$. Take $v=v_2((3d+1)/2)$ common even steps, then reduce the slope. After these $v+2$ steps the shift is

$$
                   d'=\frac{3d+1-2^{v+1}}{2^{v+2}}\ge0 .
\tag{29}
$$

For $d'>0$ the drop in $\log_2 d$ is at least $(v+2)/5$ since $(4/3)^5>4$. For $d'=0$ the cost is $\log_2(3d+1)+1\le\log_2 d+3$. This proves (28). For initial slope one the cost is at most $5\log_2 |c|+3$ when $c\ne0$.

### 4.4. The cost of an integer translate

Let $a$ be a nonzero integer. Write $m_p=\min(p,1-p)$ and $l=\lceil\log_{8/7}|a|\rceil$. Then for each choice of $D$ in (19),

$$
 \big(p^9(1-p)^5\big)^l U_n(1)\ \le\ U_n(a)\
       \le m_p^{-(5\log_2|a|+3)} B_n .
\tag{30}
$$

For the lower bound use two equal-length words $u,v$ taking a signed neighbor pair to distance $|a|$ as in Theorem 4.1. Their weights coincide, and each has $9l$ ones. In the two measures of $U_{n+9l}(a)$ keep the corresponding images under these two words. By (23) the comparison reduces to $U_n(1)$ multiplied by that common weight. The sign can be reversed by symmetry. Monotonicity yields the lower bound.

For the upper bound take a merger of $x,x+a$ as above. It gives $L_u(x)=L_v(x+a)$ with $|u|=|v|$. Cancel their common outer letters. Both residual words have the same length and their first letters differ, since identical words would force $a=0$. Keeping them in the first-bit comparison at precision $n+k(v)$ costs at most the reciprocal of their smaller probability. This proves the upper bound and completes Theorem A. The identical reasoning, now using (28), gives for $g(x)=3^j x+c$ other than the identity

$$
 D_n(g_*\mu_p,\mu_p)
           \le m_p^{-(4j+5\log_2(1+|c|+3^j)+3)} B_n .
\tag{31}
$$

In particular $B_n$ serves as a single reference for all clock comparisons with these aligned coefficients.

## 5. Affine rigidity over the entire ternary field

We prove (7) in three steps. A counting argument works first with rational slope and an arbitrary ternary constant. It gives an exponential tail for the total number of disagreements in a coupling of overlapping histories. Two prefixes of equal weight then force the slope itself to be rational.

### 5.1. From a common part to pairs of codes

Suppose there is overlap. Normalize the common part obtained by taking the minimum of densities, and use the inverse of $g$ on the first coordinate. This gives a coupling $Y=g(X)$ with both marginals bounded by $K\mu_p$ for a finite $K$. Conversely any nonzero finite coupling with such bounds implies overlap.

For $p\ge p_*$, by (6) there is a Borel set $E$ of full $\mu_p$-measure containing no two distinct points whose difference is an ordinary integer. Indeed remove the null sets for each of the countably many translations. We can decode both points by Section 3, with each marginal law on the space of bit sequences dominated by $K$ times the product measure. Every tail point on each side lies in $E$ almost surely, since every unrestricted tail has law $\mu_p$.

Start with a relation

$$
                        aX-bY+c=0,
\tag{32}
$$

where $a,b$ are nonzero odd integers, with either sign, but $c$ may be any element of $\mathbb Z_3$. If the slope is rational, first prefix zeroes on one side to remove the factor of two from the slope, then clear the odd denominator. The new marginals still obey a fixed domination bound since a prefixed law is dominated by the original law divided by the weight of the prefix. Any relation so obtained automatically has integral ternary constant, by the two other terms.

Take the first $n$ bits on each side, with words $u,v$, counts $k,l$ and tail points $X',Y'$. We have

$$
          a3^kX'-b3^lY'+2^n c+D=0,\qquad D=aC_u-bC_v\in\mathbb Z .
\tag{33}
$$

Fix $k,l,X'$. There are at most $|b_*|$ possible values of $D$ with $Y'\in E$, where $b_*=b/3^{v_3(b)}$. Indeed two candidates $D_1,D_2$ congruent modulo $|b_*|$ would have difference divisible also by $3^{l+v_3(b)}$, by (33). The corresponding $Y'$ values would differ by an ordinary integer. They must coincide. The symmetric bound with $a_*$ holds at fixed $Y'$. These bounds are independent of $c$ and $n$. The admissible sets of differences are measurable by (33) and the Borel property of $E$.

### 5.2. Reading a difference from the inner end

We need a bound using only binary arithmetic. Fix $a,b,n,k,l,D$ as in (33). For a pair $u,v$ write $m(u,v)$ for its number of unequal positions. Put $\gamma=2\sqrt{p(1-p)}<1$, using $p\ge p_*>1/2$. Then

$$
 \sum_{\substack{k(u)=k,\ k(v)=l,\ aC_u-bC_v=D\\
                   |u|=|v|=n,\ m(u,v)=m}}
      \sqrt{P_p(u)P_p(v)}
          \ \le\ \gamma^m\Pr\{|\operatorname{Bin}(n,p)-k|\le m\}.
\tag{34}
$$

Here is the reason for the local factor on the right. By the recurrence in (11), the parity of $D$ tells whether the two innermost letters agree. Choose the first of those two letters. The other one is now determined. Removing them gives unique preceding counts and a unique preceding difference. A negative count or a nonintegral result can be discarded. At agreement the weights of the choices are $1-p,p$. At disagreement they are both $\sqrt{p(1-p)}$. Factoring out $\gamma$ at every disagreement therefore leaves a process using bias $p$ when the letters agree and a fair bit when they differ. Discard all paths failing any of the prescribed conditions. Using the same independent uniform variables for this process and for an ordinary Bernoulli sequence of parameter $p$, the counts on the first side differ from the ordinary count by at most $m$. This proves (34). The underlying parity discount also appears in Section 3 of [6]. We will use (34) with varying integer coefficients later.

Return to the coupling in (32). For fixed $k,l$ and $m$ suppose first $k\le l$. Condition just on the first side's tail $X'$ when identifying the possible values of $D$. For each fixed $D$, specifying $u$ and the two counts determines $v$ by (12). Thus we can upper-bound the mass by integrating the unrestricted product weights $K P_p(u)$ over the unrestricted tail law of $X'$. This uses domination of the **whole first marginal**, without any assumption of independence inside the coupling. Since $P_p(u)\le P_p(v)$, (34) and the bound on the number of differences give, for $n\ge1$, a mass at most

$$
           K |b_*|\,\gamma^m\, O_p((m+1)/\sqrt n).
$$

We used the binomial maximal mass bound from Stirling's formula. For $k>l$ use the second side. There are at most $2m+1$ choices of $l$ for each $k$. Restrict $|k-np|\le(m+1)\sqrt n$, at cost at most $2K e^{-2(m+1)^2}$ by Hoeffding's inequality. Summing gives

$$
          \Pr\{m(u,v)=m\}
             \ll_{p,a,b,K} (m+1)^3\gamma^m+e^{-2(m+1)^2}.
\tag{35}
$$

In particular the number of disagreements is tight uniformly in $n$. Along the two decoded sequences it is nondecreasing, so it is almost surely finite. Removing equally long prefixes leaves exactly the same infinite tail. There are countably many choices of the two prefixes. Since the first marginal is atomless, two affine maps agreeing on a positive part agree identically. Undoing any added initial zeroes proves that a rational slope with **any** ternary constant gives overlap only for a map $L_v L_u^{-1}$.

### 5.3. Eliminating irrational slopes

Now let $A$ be arbitrary in $\mathbb Q_3^\times$. Positive overlap supplies a measurable set $S$ of positive $\mu_p$-measure on which $g_*(\mu_p|_S)\ll\mu_p$. Here $\ll$ denotes absolute continuity. This follows by restricting to the positive part of the density of the first marginal just constructed.

In the bit space take a prefix $w$ on which the conditional probability of $X\notin S$ is less than $p(1-p)/4$. Such a cylinder exists by convergence of conditional probabilities. Append $01$ and $10$ to $w$ in two copies with identical remaining bits. Each conditional failure probability is less than $1/4$. Thus on a positive set of common tails both points belong to $S$. They differ by a fixed nonzero dyadic rational $d$ by (11), since the two words have equal counts and lengths. Their two images have laws absolutely continuous relative to $\mu_p$ and differ by $Ad$. This gives overlap with the translate by $Ad$. By the rational-slope case, applied with slope one, $Ad$ is rational. Thus $A$ itself is rational, proving necessity in (7).

For sufficiency, $g L_u=L_v$ sends one prefix law to the other and both have positive weight. This implication holds at every bias. $\square$

### 5.4. The full common part

Here is a finite computation after the arithmetic form of the coefficients has been checked. If $g$ is a ratio of prefixes its slope has the form $2^d3^j$, $d,j\in\mathbb Z$. Invert $g$ if necessary to make $j\ge0$, recomputing the parameters. This preserves affinity, by symmetry and simultaneous change of variables. With $j\ge0$ the constant $B$ must be dyadic by (11). If either test fails, (7) gives singularity.

Choose $t,h\ge0$ with $t-h=d$ and $2^h B$ integral. Form the finite list

$$
 \mathcal P(g)=\{(u,v): |u|=t,\ |v|=h,\ k(v)=k(u)+j,\
                              C_v=3^j C_u+2^h B\}.
\tag{36}
$$

We claim that for $p\ge p_*$,

$$
 \begin{aligned}
 \mathcal H(g_*\mu_p,\mu_p)&=\sum_{\mathcal P(g)}
                              \sqrt{P_p(u)P_p(v)},\\
 (g_*\mu_p)_{\rm ac}&=
     \sum_{\mathcal P(g)}\frac{P_p(u)}{P_p(v)}\,\mu_p|_{E_v},
 \end{aligned}
\tag{37}
$$

where $E_v$ is the decoded prefix event for $v$. If the inverse map was used, interchange the two words in each pair for the second formula. In particular, either choice of larger lengths with the same difference works.

The cancellation argument needed here is useful separately. A map $f(x)=(3^k x+C)/2^s$ with $s,k\ge0$ integral and $C\in\mathbb Z$ is a ratio of prefixes if and only if it is itself a word of length $s$ and count $k$. Indeed, if $f L_a=L_b$ then $|b|=s+|a|$, $k(b)=k+k(a)$ and $C_b\equiv3^k C_a\bmod 2^{|a|}$. By (12) the word $b$ ends in $a$, so we can cancel the common inner word. The reverse direction uses the empty word.

Now $gL_u$ has the preceding form for every word $u$ of length $t$. Thus each unmatched input prefix gives a singular measure by (7). Each match sends the conditional law exactly to that at $v$. The output prefixes in these pairs are distinct by injectivity, and the reference law on each such event has mass $P_p(v)$. This proves (37). Equality of the two probability laws forces both levels to be covered completely. Hence $2^t=2^h$, then $j=0$ by the counts and $B=0$ by the all-zero word. Only the identity preserves the law.

Below the threshold the following converse illustrates the extent of the change. Suppose $A=2^d3^j$ with $j\ge0$ and $B$ dyadic. For $j>0$ require $B$ to be a ternary unit, as the target law is on units. Then there is overlap for **every** $p<p_*$. Take $h$ as large as necessary in (36). Use $u=0^t$ and any $v$ of length $h$ with $j$ ones realizing the residue $B\bmod 3^j$. Such a word exists by the construction before (13), appending zeroes at the inner end. At $j=0$ take the all-zero word. The map $L_v^{-1}gL_u$ is translation by the integer $(2^h B-C_v)/3^j$. Apply (6) or use the identity. This is a sufficient class of overlaps below $p_*$. We will not need an exhaustive description in that regime.

## 6. Reading an integer trajectory from one law

### 6.1. A specified starting point

For $x,y\in\mathbb N$ positive, $s\ge0$ and $0\le k\le s$, put

$$
        g(z)=y+3^k2^{-s}(z-x)=\frac{3^k z+C}{2^s},
                                  \qquad C=2^s y-3^k x .
\tag{38}
$$

Write $q_s(x)$ for the number of odd departures in the first $s$ shortcuts. At every $p\ge p_*$,

$$
 \mathcal H(g_*\mu_p,\mu_p)
   = p^{k/2}(1-p)^{(s-k)/2}
              \mathbf1_{\{T^s x=y,\ q_s(x)=k\}} .
\tag{39}
$$

Indeed the cancellation argument in Section 5.4 says that any positive affinity requires an actual word of length $s$ and count $k$. At $x$ its value is the integer $y$, so (12) forces the correct departures. Conversely these departures supply a match and (37) with the empty input word gives (39). Its image probability is precisely the reference law conditioned on the matching prefix.

For $p<p_*$ there is positive overlap in (38) whenever $k=0$ or $3\nmid y$, regardless of whether the trip takes place. For $k>0$ and $3\mid y$ there can be no overlap by the first trit. Thus the boundary in Theorem B is also sharp for observing individual integer branches.

### 6.2. A uniform finite test

Here one can use rational probabilities throughout. Use the common mass $J_N(g)$ of the image and the reference law at precision $N$. For $p=3/4$ put

$$
 \begin{aligned}
 L&=4s+5\left\lceil\log_2(1+|C|+2\cdot3^s)\right\rceil+3,\\
 N_0&=s+1+25(3s+2L+7).
 \end{aligned}
\tag{40}
$$

**Proposition 6.1.** For every $N\ge N_0$ the exact decision is

$$
         J_N(g)\ge 4^{-s}
              \quad\Longleftrightarrow\quad
                     T^s x=y\ \text{ and }\ q_s(x)=k .
\tag{41}
$$

A true branch contributes at least its prefix weight $3^k/4^s$. For a false branch, split the reference law over words $v$ of length $s$. By subadditivity of the minimum in its second argument, the comparison costs at most the sum of the common masses with the individual conditional laws, even dropping their weights. At each such word the congruence is

$$
                3^k X+C\equiv3^{k(v)}Y+C_v\pmod{3^N}.
$$

Remove $3^{\min(k,k(v))}$, first testing divisibility of $C-C_v$. There remain at least $N-s$ trits, and the comparison is between the reference law and its image by $z\mapsto 3^a z+c$ with $0\le a\le s$, $|c|\le |C|+3^s$. The two affine expressions cannot be identical since that would give a valid branch. By (31),

$$
                         J_N(g)\le 2^s4^L e_{N-s}.
\tag{42}
$$

The first gap determines the first bit. The explicit estimate at probability $1/4$ of a zero in Theorem 2.1 of [7] therefore gives

$$
                   e_m\le71(167/200)^{\lfloor(m-1)/58\rfloor}
                             \qquad(m\ge1).
$$

Since $(167/200)^4<1/2$ and $71<2^7$, this alone proves (41) with 232 in place of 25 in (40). We give the constants for the shorter precision using the one-step estimate in Sections 4.2–4.3 of [21]. This uses only the decoding proof of that paper.

Specifically the gap error is at most $123\cdot 2^{-(m-1)/25}$. Here are the details of making the implied constant in Lemma 4.2 of [21] explicit. In that argument the mark $Z$ starts at one and undergoes the independent updates $Z\mapsto(2^g Z-1)/3$ with weights $3\cdot4^{-g}$. Its absolute moment of order $3/4$ is at most 25 by induction, since the multiplier on the preceding moment is $3^{1/4}/(2^{5/4}-1)<24/25$ and the additive cost is less than one. Discarding $|Z|>H$ costs at most $25H^{-3/4}$.

For two retained lists with the same trits and different first gaps, let $D$ be their absolute clock difference and $b$ the integral difference of the marks after multiplying the shorter mark by $2^D$. Thus $|b|\le(1+2^D)H$. The first-return calculation of [21] bounds the sum of pairwise minima by summing return weights with factor $4^{-D}$ for each initial ordering. Its operator with returns removed contracts the weight at $b/2^D$ by $0.954$ in one step, and the weight is at most $(1+|b|/2^D)^{-1/2}$. In the final step the row mass is at most one and only states with $|b|/2^D\le1/3$ can return. There the weight exceeds $2/7$, since the smallest entry on the six cells numbered $-3$ through $2$ in `potential.txt` of [21], with the normalization of Section 4.3 there, is $2954842732/10^{10}$. Consequently the retained cost is at most

$$
  2\cdot\tfrac72(0.954)^{m-1}
    \sum_{D\ge0}4^{-D}\sum_{|b|\le(1+2^D)H}(1+|b|/2^D)^{-1/2}
     \le 98(0.954)^{m-1}\sqrt H .
$$

The inner sum is bounded by $1+4\cdot2^D\sqrt{2H}\le7\cdot2^D\sqrt H$ by integration for $H\ge1$. Take $H=(0.954)^{-4(m-1)/5}$ and use $2(0.954)^{15}<1$. Adding the two costs proves the claimed explicit bound. Inserting it in (42) gives the strict inequality $J_N(g)<4^{-s}$ at (40), since $123<2^7$. $\square$

One application concerns the competing starts of [20]. Fix $b>1$ and test every $x<b$ for a meeting $T^s x=T^j b$ with $s,j\le t$, allowing every $0\le k\le s$. Use (38) with $y=T^j b$. As $T^j b\le2^j b$,

$$
             1+|C|+2\cdot3^s\le 4 b\,4^t .
$$

Thus it suffices to use the single precision

$$
               N=t+1+25\big(31t+10\lceil\log_2 b\rceil+33\big).
\tag{43}
$$

At finite depth $N$, the action of one gap on residues from depth $N-1$ depends only on the gap modulo $2\cdot3^{N-1}$. Summing the geometric tails gives exact rational tables. The depth bound is linear, while the table size is exponential in that depth. This is a statement about the information contained in the law. Direct iteration is much simpler for computing a given path. No upper bound on the first successful $t$ is obtained.

![At bias three quarters, affinity for the actual branch from 5 to 8 stays above its limiting value while affinity for the proposed branch from 5 to 10 decays. A second panel compares the unit shift and the first-bit error.](supplement/branch.png)

**Figure 2.** The two one-step tests in Theorem B. At twelve trits the affinities for trips to 8 and 10 are about $0.872095$ and $0.036490$, respectively. The right panel uses a logarithmic vertical scale. At the same precision the common mass for the unit shift is $0.006648$ and the first-bit error is $0.005123$. Section 14 describes the directed rounding in `ternary.py` and the additional parameters in `ternary.csv`. The figure illustrates the distinction well before the sufficient bound (40).

## 7. What remains true under rare conditioning

For the rest of the paper $[x]_n$ denotes a residue or vector of residues modulo $3^n$. We often condition on a family of histories whose probability tends to zero. For this reason almost sure information limits alone would be insufficient. We develop a version that allows a loss of $o(n)$ in the logarithm of a probability.

### 7.1. Comparing experiments

In Sections 7–11 let $P$ denote the original joint law of the independent gap streams. We will use sequences of probability laws $Q_n$ satisfying

$$
                        Q_n\le \exp(o(n))P .
\tag{44}
$$

All arguments apply on arbitrary subsequences of $n$. This inequality of measures is required just on the marginal in question. It permits additional conditioning of probability $\exp(-o(n))$ under $Q_n$.

An affinity $\mathcal H_n$ between two output laws at least $\exp(-o(n))$ gives a coupling of the generating experiments with equal outputs modulo $3^n$, and with (44) on each side separately. Indeed their common mass is at least $\mathcal H_n^2/2$ by writing the geometric mean as the square root of the minimum times the maximum and applying Cauchy–Schwarz. Choose a cell according to normalized common mass, then draw each generating experiment from its conditional law there. We will repeatedly use the fact that a failure of exponential separation gives a coupling with (44).

Write $\mathrm{KL}$ for relative entropy and $I$ for mutual information. From (44),

$$
    \mathrm{KL}(Q_n\Vert P)\le o(n).
\tag{45}
$$

Two consequences will be useful.

1. In a list of disjoint successive blocks of a fixed length $l$, with linearly many blocks, one may replace the conditional law of each next block by its unrestricted law at an average total variation cost $o(1)$. Indeed the chain rule bounds the sum of the conditional relative entropies by $o(n)$. Use Pinsker's inequality and Cauchy–Schwarz. This applies also with additional side information if the *mean* relative entropy given that information is $o(n)$. Conditioning on less past information only decreases this cost by convexity. On a fixed finite output alphabet the resulting average entropy error is $o(1)$ by continuity.
2. At any fixed positive proportion of $n$ gaps in one stream the total division count differs from its original mean by $o(n)$ in probability and in mean absolute value. For each fixed positive tolerance use exponential tails of sums of geometric random variables and (44). Beyond a sufficiently large multiple of $n$ the tail has exponential decay in the total itself. The expected negative logarithm of the original word probability therefore changes by $o(n)$. Subtracting the relative entropy gives the same conclusion for the word entropy. The statements hold jointly for a fixed number of streams with possibly different lengths and biases.

For a single stream and $r\asymp n$ the trit entropy under (44) satisfies

$$
            \operatorname{Ent}_{Q_n}([X]_r)
                 =r\delta(p)\log3+o(n).
\tag{46}
$$

For the upper bound use the alphabet bound and the entropy of the first $r$ gaps. For the lower bound split the trits into blocks of fixed length $l$, ignoring a final partial block. In the chain rule condition additionally on the true earlier gaps. The next $l$ trits are an affine translate with unit slope of the next $l$ gaps' trit output, by (17). By consequence 1 the entropy per such block averages at least $H_l-o(1)$. Send $n$ to infinity and then $l$ to infinity and use (18). In particular, if $p\ge p_*$,

$$
             \operatorname{Ent}_{Q_n}(W_r\mid [X]_r)=o(n).
\tag{47}
$$

The entropy statements imply exponential probability bounds. More generally suppose a finite observation $Z_n$ has entropy $n a+o(n)$ under *every* change (44). Write $\nu_n$ for its original law. Then for each fixed $\epsilon>0$,

$$
        P\{ |-\log\nu_n(Z_n)-n a|>\epsilon n\}
                       \le C_\epsilon e^{-c_\epsilon n}.
\tag{48}
$$

Otherwise on a subsequence one of the two deviation events $E_n$ has probability $\exp(-o(n))$. The entropy under conditioning on $E_n$ is the conditional mean of $-\log\nu_n(Z_n)$ plus $\log P(E_n)$, a contradiction.

### 7.2. Small values of a power series

We record a uniform form of a nonconcentration estimate. Use the maximum absolute value of the coefficients as norm on restricted series. For integral series it is at most one. We can multiply by a fixed power of three to obtain this convention. A compact family will mean compact for this norm.

**Lemma 7.1.** For any compact family of nonzero integral restricted series $G$ on $\mathbb Z_3^m$ and a fixed product of the distributions (2),

$$
                  P\{v_3(G(X))\ge r\}\ll e^{-cr}
\tag{49}
$$

uniformly in the family. This includes integral polynomials of bounded degree with at least one unit coefficient.

**Proof.** All translations of the argument by points of the polydisc form a compact family as well. Translation is continuous in series norm by polynomial approximation and has inverse the opposite translation. There are integers $D\ge1,b\ge0$ such that in the expansion at every center some coefficient of total order at most $D$ has valuation at most $b$. Otherwise a convergent subsequence would have limit the zero series.

At depth $j$ in all streams, condition on the first $j$ gaps of each. Write the vector in the form $\beta+3^j U x$, with $U$ diagonal of units and $x$ fresh. In the series $G(\beta+3^j U x)$ the least coefficient valuation $a$ is at most $Dj+b$. Divide by $3^a$. The resulting series form a relatively compact family of norm one. Indeed coefficients of order $i>D$ have valuation at least $(i-D)j-b$ for $j\ge1$, and bounded orders have compact coefficient sets. For $j=0$ the same conclusion uses the original compactness.

No member of its closure can vanish on the product support. A nonzero one-variable restricted series cannot have accumulating zeroes on the disc. At a point of accumulation its first nonzero Taylor term would dominate on a sufficiently small punctured ball. Apply this argument in each variable, using that each support is infinite by (13). Compactness now gives an integer $l$ and a probability $\eta>0$ such that every normalized series is nonzero modulo $3^l$ on a set of product probability at least $\eta$. Indeed for each series choose a point of the support where its value is nonzero and small neighborhoods of the point and the series preserving that residue. Take a finite cover in the series coordinate.

Use disjoint blocks of $l$ gaps on all streams, starting at multiples $j$ of $l$ with $Dj+b+l\le r$. The next block decides the nonzero residue test, with conditional success probability at least $\eta$. Any success gives valuation below $r$. There are linearly many trials. This proves (49). $\square$

In particular, for nonconstant $G$ the entropy of $[G(X)]_r$ stays at least a positive multiple of $r$ under (44) when $r\asymp n$. Apply (49) to $G(x)-G(x')$ on independent copies to bound collision probability, then use (44) twice and the entropy lower bound by negative log collision probability. This applies also to sequences of bounded-degree integral polynomials having a nonconstant coefficient of valuation $o(n)$, after dividing the differences by their common power of three. At every occurrence of (49) under (44) one can use a deterministic cutoff $b_n\to\infty$, $b_n=o(n)$, beyond which the exceptional probability tends to zero. Choose it large compared to the logarithmic cost in (44).

### 7.3. Rotating the next trits

We need two properties of sums with unit multipliers. Let $U_1,\ldots,U_m$ be independent uniform units modulo $3^l$, independent also of the $X_i$. They will be used as coefficients, with entropy computed for each **fixed** choice before averaging.

If $S_{i,j}$ is the total of $j$ gaps on stream $i$, then for fixed $l$ the phases $2^{-S_{i,j}}\bmod3^l$ at successive times spaced by $l$ form a walk on the finite product of unit groups. Its stationary law is uniform and every entry of its transition matrix is positive. Indeed $2$ has order $2\cdot3^{l-1}$ by repeated cubing from $v_3(4-1)=1$ and the gap sums have full support above their minimum. Initial gap counts may be shifted independently on the streams.

For any bounded test of these phases the empirical mean over $\asymp n$ such times differs from the uniform mean by $o(1)$ in expectation under (44), for fixed $l$. To verify uniformity, any centered test $f$ on this finite chain with transition $P_0$ can be written as $g-P_0 g$ with $\|g\|_\infty\ll_l\|f\|_\infty$ by summing the geometric mixing bound. The partial sum of $f$ is a bounded difference of endpoints plus a martingale with bounded increments. Thus every fixed tolerance has exponentially small failure probability before (44), uniformly in the initial phase and for tests bounded by one. The same conclusion holds for a test fixed by conditioning on early prefixes at a cost $\exp(o(n))$.

A second property concerns the spread of the unit multiples of a difference. For $z\not\equiv0\bmod3^l$ of valuation $v$, $Uz\bmod3^l$ takes each value of valuation $v$ with probability $(3/2)3^{-(l-v)}$. This simple observation supplies the projection estimate in the next section.

## 8. The rank formula

Write $\delta_i=\delta(p_i)$, $r=r(\{1,\ldots,m\})$ and $D=D(F)$ as in (9). Rank means rank over the fraction field of the restricted series, equivalently the test by minors of Section 1. We can multiply all output coordinates by a fixed power of three to make all series integral. This changes any fixed precision by a constant. In entropy the cost is bounded, so throughout the proof of the entropy assertion we take integral series.

As an example, observe

$$
                 F(x,y,z,t)=(x+y+z^2,z+t).
$$

The first two columns coincide and the other two are generically independent. Thus

$$
            D=\min\{2,\delta_1+\delta_2+\delta_3+\delta_4,
                                1+\delta_3+\delta_4\}.
\tag{50}
$$

Even four inputs with total dimension above two can leave part of the two-coordinate observation unused.

![The information in two outputs as the dimensions of the first pair and the second pair of inputs vary. The three regions correspond to total input information, the repeated column and the ambient dimension.](supplement/rank.png)

**Figure 3.** Set $\delta_1=\delta_2=u$ and $\delta_3=\delta_4=v$ in (50). Below $v=1/2$, even increasing $u$ to one can give no more than $1+2v$. The lines are the exact boundaries from (50), with rational coordinates recorded in `regions.csv`.

### 8.1. Assigning the input dimensions to columns

Choose numbers $0\le\alpha_i\le\delta_i$ of largest possible sum subject to

$$
                    \sum_{i\in S}\alpha_i\le r(S)
                              \qquad\text{for every }S.
\tag{51}
$$

Their sum equals $D$. Indeed it is at most $D$ by splitting over $S$ and its complement. If $\alpha_i<\delta_i$, some set containing $i$ must attain equality in (51). Unions of sets attaining equality also attain equality, by submodularity of column rank. Take the union of the required sets and use $\alpha_i=\delta_i$ outside it. This proves the assertion, including the case of an empty union.

Increasing the coordinates with just (51) imposed, we obtain a vector $\beta\ge\alpha$ of sum $r$ by the same argument. There is a random basis of columns with inclusion probabilities $\beta_i$. To see this, order any given real column weights decreasingly and greedily take a column whenever it raises rank. In every initial segment its selected count is the rank, and its final count is $r$. Summation by parts shows its total weight is at least the scalar product of the weights with $\beta$. Separation from the convex hull of the basis indicators is therefore impossible.

### 8.2. Choosing the trit depths

Use $r$ independent output rows of the Jacobian, fixed as series. They span its row space, so all column ranks are retained. For a numerical specialization $J$ of this $r$ by $m$ matrix, suppose all its nonzero maximal minors as series have remained nonzero and have valuations at most $b_0$. All bases are then the same as before. We assume $r>0$.

**Lemma 8.1.** There exist integers $w_i$, $|w_i|\le m b_0$, and an invertible row matrix $L$ with entries of valuation at least $-(m+1)b_0$ such that

$$
                       M=LJ\operatorname{diag}(3^{-w_i})
\tag{52}
$$

has integral entries, and some probability distribution on its bases **modulo three** has inclusion probabilities $\beta_i$.

**Proof.** Give basis $B$ the cost $c_B=v_3(\det J_B)$. Among distributions with the stated inclusion probabilities minimize the expected cost. By finite linear programming duality there are real $w_i$ such that every basis in the support of an optimizer minimizes $c_B-\sum_{i\in B} w_i$. Explicitly the dual has variables $w_i$ and an intercept $a$ with $a+\sum_{i\in B}w_i\le c_B$, maximizing $a+\sum_i\beta_i w_i$. Equality holds on the support.

Retain just the comparisons for single exchanges from the supported bases,

$$
           w_j-w_i\le c_{B-i+j}-c_B
                      \quad(i\in B,\ j\notin B,\ B-i+j\text{ a basis}).
\tag{53}
$$

These inequalities have a bounded integer solution. In the directed graph of constraints use an edge from $i$ to $j$ with the displayed integer cost. There is no negative cycle since the real solution exists. Add a source with zero edges to all indices and use shortest distances. Simple paths suffice, giving the claimed bounds.

For each supported $B$ the scaled matrix in (52), before row operations, becomes integral when its $B$ columns are made the identity. This is Cramer's rule using (53), also allowing zero minors. Hence $B$ minimizes the scaled determinant valuation among *all* bases. Every supported basis has the same minimum. Use the inverse of any one scaled basis for $L$. All supported bases then have unit determinant. The bound on the entries of $L$ follows by cofactors of the original integral basis and the bounds on $w_i$. $\square$

For example, consider the three columns $(1,0),(1,3),(1,1)$ written as pairs. The first two coincide modulo three. For the weights $(1,1,0)$ on the columns in (52), the inverse of the first scaled basis is the matrix with rows $(3,-1),(0,1)$. The resulting columns are $(1,0),(0,1),(2,1)$, every pair independent modulo three. In the entropy calculation this scaling means reading the inputs to different depths $j-w_i$ at a common output depth $j$.

### 8.3. Entropy averaged over unit multipliers

For any integral matrix $M$ as in Lemma 8.1, with columns $M_i$, let

$$
            \Phi_l(M,u)=\operatorname{Ent}
              \left(\left[\sum_i M_i u_i X_i\right]_l\right)
$$

for fixed units $u_i$. We claim that for the independent uniform units of Section 7.3,

$$
                  \mathbb E_U\Phi_l(M,U)\ge (D-o(1))l\log 3
\tag{54}
$$

uniformly in such matrices.

Restrict each input to a set of probability at least $1-\eta$ on which all its prefix cells of depth $j$ have original probability at most $C_\eta 3^{-j(\delta_i-\eta)}$. This is possible by (46)–(48), summing over $j$ above a large fixed threshold. Renormalize. The same bound holds for masses in the restricted law after a change in $C_\eta$.

Take two independent samples from these product restrictions. Let $t_i=\min(l,v_3(X_i-X_i'))$. Given the samples, the chance over $U$ of equal images modulo $3^l$ is at most

$$
              (3/2)^r\,3^{-\max_B\sum_{i\in B}(l-t_i)}
                      \le (3/2)^r\,3^{-\sum_i\alpha_i(l-t_i)} .
$$

Indeed freeze the units outside any basis modulo three. Inverting that basis prescribes all remaining unit multiples of differences, so Section 7.3 applies. Average the exponent over the bases with marginals $\beta\ge\alpha$ to get the second inequality.

The probability of any given depth vector $t$ is at most $C_\eta^m 3^{-\sum_i(\delta_i-\eta)t_i}$. Consequently the averaged collision probability is at most $C'_\eta(l+1)^m3^{-l(D-m\eta)}$. Entropy is at least minus the logarithm of collision probability. Apply Jensen's inequality, then remove the restrictions by concavity, retaining at least the product of the original probabilities times this entropy bound. Let $l$ tend to infinity and then $\eta$ to zero. This proves (54).

### 8.4. Lower bound under conditioning

We show that under every (44),

$$
                \operatorname{Ent}_{Q_n}([F(X)]_n)
                            \ge (D-o(1))n\log3.
\tag{55}
$$

If $r=0$ there is nothing to prove. Fix a block length $l$. For the chosen rows in Section 8.2 require that all the nonzero basis minors have valuation $\le b_0=b_0(n)$, where $b_0\to\infty$ is $o(n)$ and sufficiently large compared with the logarithmic cost in (44). The failure probability tends to zero by Lemma 7.1. We detail the conditioning step because the row matrix may depend on the histories.

Take $K=(4m+10)(b_0+l)$, rounding $b_0$ up to an integer. Reveal the first $K$ gaps in each stream. We may assume their individual totals are at most $C K$ for a sufficiently large fixed $C$, by the geometric tail bound. There are $\exp(O(K))$ such prefixes, so those with $Q_n$-probability below $\exp(-C' K)$ can also be discarded at cost $o(1)$ for $C'$ large. All remaining conditionings still satisfy (44). The minor tests are decided by these prefixes since the entries are integral series. For each retained prefix take the Jacobian at its vector of truncated values as $J$ and choose $L,M,w_i$ as in (52).

Write $F_0$ for the selected output rows. The observation $[F]_n$ determines $L F_0$ through depth $n-(m+1)b_0$ under this conditioning. Use successive depths $j=2K,2K+l,\ldots$ up to that bound, taking complete blocks only. For stream $i$, condition through $j-w_i$ gaps, so that

$$
                  X_i=x_i^0+3^{j-w_i}2^{-S_{i,j-w_i}} X_i'
$$

with $x_i^0$ the newly specified truncation. Then $[LF_0]_j$ is known, and

$$
         3^{-j}\big(LF_0(X)-LF_0(x^0)\big)
          \equiv\sum_i M_i\, 2^{-S_{i,j-w_i}} X_i' \pmod{3^l}.
\tag{56}
$$

Indeed the Jacobian at $x^0$ differs from $J$ by entries divisible by $3^K$. The losses from row operations and column scaling together are at most $(2m+1)b_0$ trits. The nonlinear remainder after row operations and division by $3^j$ has valuation at least $j-(3m+1)b_0$. Both margins exceed $l$. In particular this comparison concerns the actual next block, up to a fixed translation.

The chain rule gives a lower bound by the sum of these block entropies conditional on the indicated true input prefixes. By (45), at fixed $l$ replacing the next $l$ gaps on all streams by the independent original laws costs $o(n)$ in that sum. The conditioned phases of (56) average as in Section 7.3, since their initial depths are fixed on this prefix and all further steps use disjoint gap blocks. Thus the lower bound per block is the uniform average in (54) up to $o(1)$ as $n\to\infty$ for fixed $l$. All estimates are uniform in the retained prefixes, with at most $O_m(K)$ output positions unused. Average over the prefixes, then let $l\to\infty$. This proves (55).

### 8.5. Upper bound by a local change of variables

Fix $S$ and reveal the inputs outside $S$ to depth $n$, at entropy cost at most $n\log3\sum_{i\notin S}\delta_i+o(n)$ by (46). Replace these inputs by integer representatives. This does not affect the output through depth $n$. Put $a=r(S)$. If $a=0$ the observation is independent of the remaining variables by characteristic zero. Otherwise choose one nonzero minor of size $a$. With probability $1-o(1)$ its valuation is at most $b_0=o(n)$ by (49). All larger minors using $S$ vanish identically.

For each fixed outside representative, partition the remaining inputs into balls of depth $R=2b_0+1$. The minor test is constant on each ball. We check that the image of a good ball occupies at most $3^{a n}$ depth-$n$ cells. In variables $z$ from $S$ form the square map $\Psi$ consisting of the $a$ output coordinates from the minor together with all variables from $S$ outside its selected columns. At the center $z_0$ its derivative $J_0$ has inverse of norm at most $3^{b_0}$.

For $w$ in the integral polydisc solve

$$
           \Psi(z)=\Psi(z_0)+3^R w,\qquad
                     z=z_0+3^{R-b_0}u.
$$

The Taylor expansion gives

$$
             u=3^{b_0}J_0^{-1}w-
                       3^{R-b_0}J_0^{-1}G(u)
$$

with $G$ an integral restricted series vector. This is a contraction by at least a factor of three in the maximum coefficient norm on integral series in $w$. Indeed a difference of monomials factors as a sum of terms containing one input difference. Iteration from zero converges to an integral restricted series, since uniform coefficient limits preserve decay of the coefficients. The same contraction for point values proves uniqueness. Every original point of the depth-$R$ ball is obtained, since its change of $\Psi$ is divisible by $3^R$.

The output as a function of $w$ now has its first selected $a$ rows equal to constants plus $3^R w_i$. Its Jacobian has rank at most $a$ everywhere by the chain rule. The partial derivatives of every output in the remaining $w$ directions vanish. They vanish identically by the power series argument in Lemma 7.1. Characteristic zero then makes the outputs functions only of the first $a$ variables, by integral series. This proves the image bound.

Specifying the ball costs $O_m(R)=o(n)$ entropy. On failure use the trivial $bn\log3$ bound, with one additional bit for the test. The resulting upper bound is $n\log3(r(S)+\sum_{i\notin S}\delta_i)+o(n)$. Minimize over $S$. Together with (55) and (48) this proves (9). Almost sure local dimension follows by summing the exception probabilities for each positive rational tolerance. $\square$

### 8.6. Two uniform consequences

First, suppose $F_n$ is a scalar integral polynomial of bounded degree, with the same nonempty set of active variables, and for each such variable at least one coefficient involving it has valuation $o(n)$. The same proof gives entropy

$$
                n\min\left(\log3,\sum_{i\ {\rm active}}
                                      \delta_i\log3\right)+o(n)
\tag{57}
$$

under (44), also at any fixed positive fraction of the precision with the corresponding change of $n$. For a single row all nonzero minors needed in the lower bound are individual derivatives. Each has a coefficient of valuation $o(n)$, since degree is bounded. Divide by the common power of three and use uniformity in Lemma 7.1. The upper bound here uses just the alphabet size and the entropy of the active inputs.

Second, consider independent streams with $p_i>p_*$ and

$$
                 h_0=\sum_i H(p_i)<\log3 .
$$

Write $d_j(a)$ for the $j$th entropy increment of the scalar sum $\sum_i a_i X_i$ with all $a_i$ units. Then

$$
      \liminf_{j\to\infty}\inf_a d_j(a)\ge h_0,\qquad
                  \sum_{j=1}^l d_j(a)\le l h_0 .
\tag{58}
$$

For the first bound condition further on each stream's first $j-t$ gaps. By (17) the lower bound on $d_j(a)$ is the mean of $d_t$ at the resulting rotated coefficients. As $j\to\infty$ at fixed $t$, this tends to the uniform mean over the unit groups, uniformly in $a$. The supremum over $t$ of those means is at least $h_0$ by (54) applied to a row of ones, averaging the increments. The upper bound in (58) is the input entropy bound. Thus $d_j(a)>(h_0+\log3)/2$ at only $o(l)$ indices through $l$, uniformly in $a$. These are exactly the hypotheses for the last assertion of (16).

## 9. What overlap forces on the coefficients

A scalar sum with the same dimension as a proposed target law requires a separate test. The idea is to examine two successive groups of trits. In the second group the next unknown coefficient digits act by translation, with a shift depending on the first group. We show that this shift has very little entropy. Several independent evaluations then determine the coefficient digits themselves.

### 9.1. Entropy of an unknown shift

For Sections 9.1–9.2 write $m$ for the number of streams. Use the hypotheses of (58). Put $P^{(N)}$ equal to their independent product law through $N$ gaps on each stream, and write $W$ for these gap lists in an experiment which may have a different law. Denote their trit outputs by $X_i$ through precision $N$. Suppose $R$ is side information, $C$ a random residue modulo $3^N$, and $a_i=a_i(R)$ are units. All side information below can be taken discrete. Assume

$$
 \begin{aligned}
 \mathbb E\,\mathrm{KL}(\mathcal L(W\mid R,C)\Vert P^{(N)})&=o(N),\\
 \operatorname{Ent}\left(\left[C+\sum_i a_i X_i\right]_N\mid R\right)
                                               &\le N h_0+o(N).
 \end{aligned}
\tag{59}
$$

Here $\mathcal L$ denotes conditional law.

**Lemma 9.1.** Under (59), $\operatorname{Ent}(C\mid R)=o(N)$.

**Proof.** Suppose the entropy is at least $\eta N$ on a subsequence. Split the trits into blocks of fixed length $l$. At a block starting just after $j$ trits, use the information

$$
          R,\quad [C]_j,\quad \text{the first }j\text{ gaps of every stream}.
\tag{60}
$$

It determines the previous output trits, including all carries into the next block from those specified terms. In the chain rule for $C$ the total loss from the last condition in (60) is at most $I(C;W\mid R)$, since conditioning on all of $W$ could only increase the loss. This is $o(N)$ by the first line of (59). Thus a fraction bounded below of the blocks and realizations of (60), using a uniform block and its actual past, have next shift block entropy at least $\eta l/2$ for large $N$.

By (45) in its conditional form, the next $l$ gaps on the streams may be replaced by fresh product gaps independently of the shift at average total variation cost $o(1)$. Indeed first condition on all of $C$ and then average. Given (60) the next output block is now a sum of a known translate, the next block of $C$ and a sum with unit coefficients of these fresh $l$-trit outputs. The coefficients include the powers of two from the earlier gaps. They are fixed under (60).

By (58) the fresh sum has entropy at least $l(h_0-o_l(1))$ uniformly. By (15)–(16) and (58), independent addition of the unknown shift block gains at least $c_\eta l$ on the specified positive fraction, for all sufficiently large $l$. Elsewhere it cannot decrease entropy. The replacement error in entropy tends to zero on average for fixed $l$. Choose $l$ large, then send $N$ to infinity. The entropy lower bound contradicts the second line of (59). $\square$

### 9.2. Recovering a list of affine coefficients

Let $T=(A_1,\ldots,A_m,B)$ consist of residues through depth $N$, with the $A_i$ units, and put $Z=B+\sum_i A_i X_i$ at that precision. Suppose

$$
 \begin{aligned}
 \mathbb E\,\mathrm{KL}(\mathcal L(W\mid T)\Vert P^{(N)})&=o(N),\\
 \operatorname{Ent}([Z]_j)&=j h_0+o(N)
                        \qquad (j\asymp N,\ j\le N).
 \end{aligned}
\tag{61}
$$

**Lemma 9.2.** We have $\operatorname{Ent}(T)=o(N)$.

**Proof.** Take $j\asymp N$, $2j\le N$. Write $T=T_0+3^j T_1\bmod3^{2j}$ using ordinary representatives of the low digits, with $T_1=(a_1,\ldots,a_m,b)$. Give as side information $T_0$ and the lists $U$ of the first $j$ gaps on every stream. The first $j$ trits of $Z$ are known. The next $j$ are a sum with known unit coefficients of the next gap blocks, plus a known residue and the unknown shift

$$
                              b+\sum_i a_i[X_i]_j\bmod3^j .
\tag{62}
$$

This follows by substituting (17) and keeping terms through $2j$. In particular the product of the high parts of a coefficient and an input is invisible at this precision. By (61) the conditional entropy of this next output block is at most $j h_0+o(N)$, since conditioning on its own past would give the entropy difference. The chain rule for the first line of (61) gives the required cost for the fresh gaps even given all of $T$ and $U$. Thus the conditional entropy of (62) given $T_0,U$ is $o(N)$ by Lemma 9.1.

Take $m+1$ independent copies of the gap lists given the same $T$. Each expression (62) still has conditional entropy $o(N)$ given $T_0$ and **all** the first blocks, by conditioning further. The coefficient matrix of these equations has rows $([X_1]_j,\ldots,[X_m]_j,1)$ on the successive copies. The expected valuation of its determinant capped at $j$ is $o(N)$. For the unrestricted product the probability of valuation at least $\epsilon j$ is exponentially small by (49) applied to the nonzero determinant polynomial. The joint distribution of the copies has relative entropy $o(N)$ against that product by conditional independence, (61) and convexity. If a reference event has probability $p_0$ and its new probability is $q_0$, then $q_0\log(1/p_0)\le\mathrm{KL}+\log 2$ by projection on that event. This proves the valuation bound for each fixed $\epsilon>0$, and then the expectation bound.

By the adjugate matrix, at valuation $v<j$ the equations determine $T_1$ modulo $3^{j-v}$. Even including larger valuations, the remaining entropy is at most $(m+1)\log3$ times the expected capped valuation. Thus
$\operatorname{Ent}(T_1\mid T_0,\text{all first blocks})=o(N)$.
The mutual information of $T$ with all copies is $o(N)$ by the same conditional relative entropy calculation, so $\operatorname{Ent}(T_1\mid T_0)=o(N)$.

Use this conclusion at the successive integer halves of $N$, with at most one trit per coordinate lost in each rounding. For each fixed number $s$ of halvings the entropy left in the lowest block is at most $(m+1)2^{-s}N\log3$. Send $N$ to infinity and then $s$ to infinity. $\square$

### 9.3. Coefficients on an analytic observation

Suppose that for arbitrarily large $n$ an input vector $X$ and a point $Y$ of reference law $\mu_q$, $q>p_*$, can be coupled with marginals satisfying (44) and

$$
                            F(X)\equiv Y\pmod {3^n}.
\tag{63}
$$

We use either a fixed scalar restricted series, or the moving polynomials of (57), along this sequence. Remove unused variables. Theorem D or (57) and (46) show that equality of the entropies in (63) forces a nonempty input list and

$$
                     \sum_i H(p_i)=H(q)<\log3,\qquad p_i>p_* .
\tag{64}
$$

In particular if there is more than one input then every $p_i>q$.

Let $k=\lfloor n/3\rfloor$ and $d_i=v_3(\partial_i F(X))$. By (49) we may fix all these integers at values $o(n)$, at probability cost $\exp(-o(n))$. For the moving case use the uniform derivative assertion following (57). A fixed nonintegral series has bounded denominators, which cost a constant in the precision estimates. Reveal $U$, the first $k-d_i$ gaps on each input, with totals $s_i$ and truncated values $x_i^0$. Write $V$ for the first $k$ output gaps, with total $t$ and value $y^0$. Denote the remaining coded tails by $X_i',Y'$.

The data $U$ determine $[Y]_k$. Indeed the derivative at $x^0$ has the same valuations as at $X$, by the precision of the truncations. Each linear change has valuation at least $k$ and the higher terms have valuation at least $2k-o(n)$. In particular

$$
                 \operatorname{Ent}(V\mid U)=o(n)
\tag{65}
$$

by (47). The expected relative entropy of the next input gap blocks against the original product law conditional on $U,V$ is $o(n)$. Conditioning on $U$ alone is covered by (44)–(45), and the extra cost is at most (65).

Taylor expansion now gives, for $N=\lfloor k/2\rfloor$,

$$
 \begin{aligned}
      Y'&\equiv B+\sum_i A_i X_i'\pmod{3^N},\\
      B&=3^{-k}2^t(F(x^0)-y^0),\\
      A_i&=2^{t-s_i}3^{-d_i}\partial_i F(x^0).
 \end{aligned}
\tag{66}
$$

All the $A_i$ are units, $B$ is integral, and the discarded terms after division by $3^k$ have valuation at least $k-o(n)$. The entropy of every macroscopic prefix of $Y'$ is as in (61), by the marginal bound (44) and (46) applied after deleting the first $k$ gaps. All the coefficients are known given $U,V$. Therefore Lemma 9.2 applies and their joint entropy through depth $N$ is $o(n)$.

If any derivative is nonconstant this is impossible. The totals cost $O(\log n)$ entropy by their mean bounds. Given these totals the coefficients in (66) specify the derivatives through depth $\lfloor N/2\rfloor$ for large $n$, also at the actual $X$. But a nonconstant derivative carries entropy $\gg n$ at that precision by the independent-copy argument following (49). In the moving case the same reasoning excludes any derivative having a **nonconstant coefficient** of valuation $o(n)$. This proves exponential separation in the nonlinear fixed case and gives the first reduction for (10).

## 10. From ternary congruences to a binary test

The remaining problem is to compare a sum of independent histories with a single history when their entropy rates agree. We turn a deep congruence into an exact equation between ordinary integers. We can then read low binary digits, even though the original observation had only ternary digits.

### 10.1. An exact affine equation

Suppose (63)–(64) hold for

$$
                   F(x)=B+\sum_{i=1}^m a_i x_i ,
                         \qquad d_i=v_3(a_i)=o(n).
$$

All $a_i$ are nonzero. We allow dependence on $n$. Take a smaller cut $k=\lfloor n/(10(m+1))\rfloor$ in Section 9.3. Use the same notation there. There is now no Taylor remainder, so (66) holds through $N=n-k$. The constant in (66), now denoted by $B'$, has entropy $o(n)$ at that precision by Lemma 9.2. The totals $s_i,t$ may simultaneously be taken within $o(n)$ of their respective means. By conditioning at cost $\exp(-o(n))$ we may fix all these totals and $[B']_{n-k}$. To see this, the tuple has entropy $o(n)$. Restrict to typical totals of probability tending to one. The conditional entropy is still $o(n)$, so some atom has probability $\exp(-o(n))$.

For the resulting set of prefix pairs, using lower case for the corresponding bit words, we have

$$
 C_v\equiv\sum_{i=1}^m a_i2^{t-s_i} C_{u_i}
                            +2^t B-3^k B'\pmod{3^n}.
\tag{67}
$$

Each column of numerators has distinct values on distinct words of its specified length and count. The joint law of the reversed $u_i$ is dominated by $\exp(o(n))$ times the independent Bernoulli word laws of lengths $s_i$ and biases $p_i$. In fact the probability of any particular gap list is exactly the product weight of its binary word. The last gap ends in a one, and summing over such words never costs an extra factor. The corresponding bound on $v$ holds with bias $q$.

Every determinant on $m+2$ rows of the array

$$
                   (1,C_{u_1},\ldots,C_{u_m},C_v)
$$

is divisible by $3^n$, by subtracting the affine combination in (67) in the last column. This works also with coefficients in $\mathbb Q_3$ of negative valuation. The real absolute value is at most $(m+2)!3^{t+\sum_i s_i}<3^n$ for large $n$ by (11), our choice of cut and $p_i,q>1/2$. Hence every such determinant vanishes over the integers.

The input columns with the constant column have full rank. Otherwise one input word would be specified by all the others. Under the independent law this costs at most $\max(p_i,1-p_i)^{s_i}$ by (12), and the domination bound rules it out. Thus there is an exact rational equation

$$
                    C_v=\sum_i r_i C_{u_i}+c .
\tag{68}
$$

By Cramer's rule on any nonsingular set of input rows,

$$
              v_3(r_i-a_i2^{t-s_i})
                 \ge n-\sum_i s_i-\log_3((m+1)!).
\tag{69}
$$

Indeed the valuation of the denominator determinant is at most the logarithm of its real size in base three. In particular $v_3(r_i)=d_i$ for large $n$.

### 10.2. A finite consequence of stationarity

We use just the following input from the theory of binary pairs. Take a binary start $x$ in $\mathbb Z_2$ with independent departure parities of bias $p$. For arbitrary $U\in\mathbb Z_2^\times$ and $A\in\mathbb Z_2$, let $y=Ux+A$. Among the first $s$ departures from $y$ record the frequencies of a one and of two consecutive ones, with overlapping pairs allowed. Both counts are divided by $s$.

**Lemma 10.1.** For every fixed tolerance the probability that the frequency vector lies farther than that tolerance from the line segment

$$
                   [(1/2,1/4),(p,p^2)]
\tag{70}
$$

is at most $C e^{-cs}$, uniformly over these initial affine parameters.

**Proof.** We give the compactness step explicitly. If $e,f$ are the next two input and output letters, the state is updated by

$$
       f\equiv e+A\bmod2,\qquad
       U'=3^{f-e}U,\qquad A'=(3^f A+f-U'e)/2 .
\tag{71}
$$

The chain on this compact space has a continuous transition operator $K$ on continuous functions. Theorem 1 of [11] gives its stationary probabilities on each coset of the closed group generated by three. They are mixtures of product Haar on the slope coset and the additive coordinate, and the point mass at $(1,0)$ when available. There are just two slope cosets, since three has order $2^{j-2}$ modulo $2^j$ for $j\ge3$. The same classification is Proposition 6 of [12] in one dimension. Under the product law the output has independent fair bits, and at $(1,0)$ it copies the input.

Let $f_1,f_2$ be the continuous conditional probabilities of an output one and output pair $11$ given the current state. Every stationary probability integrates this vector into (70). By compactness of probabilities on the state space, finitely many tests $g_i$ and a positive tolerance suffice to ensure that if $|\int(g_i-Kg_i)|$ is below that tolerance for every $i$, the integral of $(f_1,f_2)$ lies within half the required distance. Otherwise a limiting probability would be stationary and violate the assertion.

For the empirical state measure each required difference is a telescoping endpoint error plus a mean of bounded martingale differences. The error of replacing the actual output indicators by $f_1,f_2$ has the same exponential concentration, using the two time classes modulo two separately for the pair. This proves the result. $\square$

### 10.3. Two active inputs are impossible

Fix an index $i$ in (68) and all the other input words. The equation now reads $C_v=r_i C_{u_i}+c'$ for an offset depending on the fixed words. Let $d=v_2(r_i)$. If $d<0$, the input numerators that occur must agree modulo $2^{-d}$ since the output numerators are integral. This fixes at least $\min(-d,s_i)$ chronological initial bits by (12). Thus $(-d)_+=o(n)$ by domination. If $d>0$, the same argument on the output does not by itself suffice, because the offset depends on the other inputs. Instead specify the first $(t-d)_+$ chronological input bits, or the whole word if shorter. These determine $C_v\bmod2^t$, hence the entire output word, and then the entire $u_i$ by (68). This forces

$$
                     s_i+d\le t+o(n)\qquad(d>0),
\tag{72}
$$

since an unexposed linear number of input bits cannot be prescribed for free under the independent law. All these estimates hold after summing over the frozen words.

Suppose there are at least two active inputs. Then $p_i>q>p_*>1/2$ by (64), so $s_i<t$ by a linear amount. Use (12) to write the relation between the corresponding binary starts as

$$
    y\equiv R x+D'\pmod {2^{\min(t,s_i+d)}},\qquad
    R=3^{-d_i}r_i,\quad D'=-3^{-k}c' .
\tag{73}
$$

Here $x$ and $y$ represent the chronological words from $u_i$ and $v$. For $d\ge0$, on compatible data $D'$ is integral in $\mathbb Z_2$ and the first $d$ output letters are determined by the offset alone. Applying these letters in (73) gives a unit affine comparison between $x$ and $T^d y$ for the next $\min(s_i,t-d)=s_i-o(n)$ bits. For $d<0$ take $a=-d>0$, reveal the first $a$ input letters and substitute $x=(2^a T^a x-C)/3^{k'}$ for their count $k'$ and numerator $C$. This gives a unit affine comparison between $T^a x$ and $y$ through $\min(t,s_i+d)$ bits. In both cases the compared block has length proportional to $n$.

Under independent input parities, conditioning on the other words and any revealed initial letters leaves fresh $p_i$-bits. Lemma 10.1 therefore applies with the same exponential bound, even though the resulting affine parameters depend on the fixed data. Any incompatible offset can simply be omitted. By domination, the frequency vector of this output segment must approach (70) with $p=p_i$. But under the output marginal it must approach $(q,q^2)$, since atypical frequencies in any segment of linear length have exponentially small probability for independent $q$-bits. These conditions are incompatible. Strict convexity of the square places this point strictly below the segment.

This proves that only one input is possible. In particular a sum can fail the overlap test by an exponential margin even at the unique target bias where its dimension agrees.

### 10.4. The exact slope at a cut

Here is the single-input consequence of (68). We give it for arbitrary marginals with the stated costs, since we will also apply it to blocks between two cuts.

**Lemma 10.2.** Let $u,v$ have lengths $s,t\asymp n$ differing by $o(n)$. Their counts are fixed, and their marginal laws are bounded by $\exp(o(n))$ times the respective Bernoulli laws of the **same** bias $p>p_*$. Suppose throughout the coupling that $C_v=r C_u+c$ with $r\in\mathbb Q^\times$. Then for all sufficiently large $n$,

$$
                   r=2^d3^j,\qquad d=v_2(r)=o(n),
                          \qquad j=v_3(r)=o(n).
\tag{74}
$$

Moreover, on a subevent of probability $\exp(-o(n))$ the following holds at all but $o(n)$ positions of $u$. A letter at position $i$ matches a letter at position $i'$ of $v$ with

$$
                  (t-i')-(s-i)=d,\qquad
                  k_{i'-1}(v)-k_{i-1}(u)=j .
\tag{75}
$$

The property can be imposed simultaneously on a fixed number of such pairs of blocks.

**Proof.** As in (72), $|d|=o(n)$ by fixing terminal bits, on the $v$ side for positive $d$ and on the $u$ side for negative $d$. Trim $d$ inner letters of $v$ if $d>0$, or $-d$ inner letters of $u$ if $d<0$. Equalize the lengths by trimming the outer end of the longer remaining word. Fix the removed bits at cost $\exp(o(n))$ in the domination bound. Write $P,Q$ for the trimmed outer prefixes of $u,v$ and $U,V$ for the two equal-length middle words, of length $l$. Since $C_{ab}=2^{|b|}C_a+3^{k(a)}C_b$,

$$
       a C_U-b C_V+c_0=0,\qquad
       \frac ab=r2^{-d}3^{k(P)-k(Q)}
\tag{76}
$$

for odd integers $a,b$ and an integer $c_0$. The latter is integral by evaluating at any pair after clearing the slope denominator.

By (34), the mass with at least $\eta n$ disagreements for any fixed $\eta>0$ is exponentially small. Indeed a pair's mass is bounded by $\exp(o(n))$ times the geometric mean of its two product weights. Thus we can retain $o(n)$ disagreements. Fix their locations and values, and fix the number of ones on every intervening agreement interval. There are $\exp(o(n))$ possibilities, by the binomial bound for a subset of $o(n)$ positions and the weak composition bound for $O(n)$ ones into $o(n)+1$ parts. Some choice retains mass $\exp(-o(n))$.

At a common cut $i$ of the middle words let $e_i$ be the smaller of $v_3(a)+k_i(U)$ and $v_3(b)+k_i(V)$. Put

$$
 \begin{aligned}
    a_i&=a3^{k_i(U)-e_i},\qquad b_i=b3^{k_i(V)-e_i},\\
    c_i'&=3^{-e_i}\big(2^i c_0+a C_{U_{\le i}}-b C_{V_{\le i}}\big).
 \end{aligned}
\tag{77}
$$

The last number is integral. Complete the two prefixes in (76) using (11) and cancel $2^{l-i}$ modulo $3^{e_i}$. Reading the next two letters $x,y$, one from each word, gives

$$
       3^{e_{i+1}-e_i}c'_{i+1}=2c_i'+a_i x-b_i y.
\tag{78}
$$

On any interval of agreement the difference of the two levels in the minimum defining $e_i$ stays constant. If it is nonzero, $a_i-b_i$ is a unit modulo three. In a disjoint pair of positions there, one cannot allow both a common one immediately and a common zero followed by a one. They require respectively $2c_i'+a_i-b_i$ and $4c_i'+a_i-b_i$ to be divisible by three. These tests cannot both hold.

The locations of such pairs are specified by the recorded data. The competing prefix is determined by the first word and the disagreement pattern. With unrestricted independent first letters the chance of passing each test given the past is at most $1-p(1-p)$. We apply this estimate to the set of first words compatible with the records, counting an inconsistent prefix as failure. We do not condition the independent law on future counts. Since the retained mass is $\exp(-o(n))$, only $o(n)$ positions can be in unequal-level agreement intervals, allowing one leftover per interval.

Fix the bits on those additional positions, also at subexponential cost. All exceptional contributions to (11) are now fixed, including the counts preceding them. On the remaining positions the letters are equal and the difference $k_i(V)-k_i(U)$ is $v_3(a)-v_3(b)$. Thus the contribution to $C_V$ from these positions is $3^{v_3(a)-v_3(b)}$ times their contribution to $C_U$. If the slope in (76) differs from this number, (76) determines $C_U$ and so the whole word. This would have exponentially small mass. Hence $r=2^d3^j$. Restoring the trimmed prefixes gives exactly (75). The count difference in (75) is $o(n)$ because only $o(n)$ letters were trimmed or different. The argument applies successively to any fixed number of blocks since each restriction retains mass $\exp(-o(n))$. $\square$

### 10.5. Consequences for overlap

A single restricted series with a nonlinear term has exponentially small affinity by Section 9.3. For a scalar affine map with at least two active variables the same conclusion follows from Section 10.3. With just one variable, matching dimensions forces equality of biases by (4), and Section 5 decides overlap. This proves the scalar assertions of Theorem C.

For a vector observation with independent target coordinates, positive overlap implies overlap of each marginal. Two coordinates depending on the same input would then be joined by an invertible affine map. The independent target gives this graph probability zero by (13) and conditioning. Conversely distinct input indices give a product and the individual affinities multiply. The equality assertion follows from Section 5.4.

There is also an exponential conclusion for rational slopes at the fixed target bias $q>p_*$. In one variable, (69) and (74) give

$$
                 a_1\equiv 3^{d_1}2^{s_1-t+d}
                       \pmod{3^{\,n-s_1-O(1)}} .
\tag{79}
$$

The exponent of two is $o(n)$. Thus for a fixed nonzero rational slope outside the group generated by two and three, the affinity is exponentially small uniformly in the intercept. Clearing denominators in (79) would give an integer of absolute value $\exp(o(n))$ divisible by $3^{n-s_1-O(1)}$, forcing zero. This conclusion does not require a height restriction on the intercept.

## 11. A finite test with two clocks

We now allow all the polynomial coefficients to change with the precision. This tests whether the preceding separation arguments lose control as an observation approaches a special affine map. The degree bound and number of input streams stay fixed. The coefficients belong to $\mathbb Z_3$.

### 11.1. The criterion

Write $\mathcal A_n$ for the affinity in (3) between the law of $F_n(X)$ and $\mu_q$, for fixed $q>p_*$. For input and target words of gaps, write $s_l$ and $t_a$ for their partial totals. Use the empty sum convention. Fix any real $C_0>2/q$.

**Theorem 11.1.** Along any sequence of precisions tending to infinity, $-\log\mathcal A_n=o(n)$ if and only if the following data exist for all sufficiently large indices along that sequence.

**Polynomial coefficients.** There are integers $k=n-o(n)$ with $k\le n$, $0\le j<k$, $d\in\mathbb Z$ with $j+|d|=o(n)$, an input index $i$ with $p_i=q$, and $B=F_n(0)$ such that

$$
            F_n(x)\equiv B+3^j2^d x_i\pmod {3^k}
                       \quad\text{in the polynomial ring}.
\tag{80}
$$

**Division clocks.** Take an input word $u$ of $k-j$ gaps and a target word $v$ of $k$ gaps. Specify the first $j$ target totals, a set $J\subseteq\{1,\ldots,k-j\}$ of size $o(n)$ and both values $s_l,t_{j+l}$ for $l\in J$. On all other indices require

$$
                           t_{j+l}=s_l-d .
\tag{81}
$$

All totals must be at most $C_0 n$. The specified data satisfy

$$
       B\equiv \sum_{a=1}^j 3^{a-1}2^{-t_a}
          +\sum_{l\in J}3^{j+l-1}
                        \left(2^{-t_{j+l}}-2^{d-s_l}\right)
                                       \pmod {3^k}.
\tag{82}
$$

**Probability cost.** Use the finite sum

$$
          W=\sum_{(u,v)}\sqrt{P_q(u)P_q(v)},\qquad
                          -\log W=o(n),
\tag{83}
$$

over all pairs consistent with the specified totals and (81). Here $P_q$ is the product weight of the corresponding bit word.

The data may change with $n$. The weight $W$ is at most one, since each input word has at most one partner and conversely. In particular (83) excludes clock prescriptions that can only be met at exponentially small probability.

### 11.2. Finding the first power of two

Assume $\mathcal A_n=\exp(-o(n))$ and take the coupling (63). We can pass to subsequences on which the valuation divided by $n$ of every coefficient has a limit in $[0,\infty]$, using infinite valuation for zero. Work first at a precision $r=\lfloor\eta n\rfloor$ where $\eta>0$ is smaller than one and than every strictly positive finite limit. At this precision throw out the nonconstant terms with positive limiting ratio, including infinity. The polynomial is unchanged modulo $3^r$.

Every variable left has a coefficient in a term of valuation $o(n)$. The dimension comparison (57)–(64) forces at least one such variable. Any nonlinear term left would give a derivative with a nonconstant coefficient of valuation $o(n)$, impossible by Section 9.3. Section 10.3 then leaves just one variable with $p_i=q$. At this precision write the polynomial as $B+a x_i$, with $v_3(a)=j=o(n)$. Apply (79) at $r$. This gives, for some fixed $\xi>0$ and integer $d=o(n)$,

$$
                 F_n(x)\equiv B+3^j2^d x_i
                           \pmod {3^{\lfloor\xi n\rfloor}}
\tag{84}
$$

coefficient by coefficient.

### 11.3. Lifting past a small perturbation

We show that the **same** affine expression works through $n-o(n)$ trits. Otherwise on a subsequence

$$
        F_n(x)=B+3^j2^d x_i+3^T G(x),\qquad
            \lfloor\xi n\rfloor\le T\le(1-\epsilon)n
\tag{85}
$$

for some fixed $\epsilon>0$, where $G(0)=0$ and at least one coefficient of $G$ is a unit.

Choose a cut $l$ at a small fixed positive proportion of $n$ with $10l\le T$, $2l\le n-T$. Take $l-j$ gaps of input $i$ and $l$ target gaps, with respective words $u,v$, truncated points $x^0,y^0$ and totals $s,t$. Fix typical totals as in Section 10.1, so $s,t<2l$ and $d+t-s=o(n)$. The input word determines the first $l$ target trits by (85). Consequently $\operatorname{Ent}(v\mid u)=o(n)$ by (47). Write $X_{-i}$ for the other inputs.

Let $r_0=\lfloor l/2\rfloor$. Through $T-l+r_0$ trits the fresh target tail satisfies

$$
 \begin{aligned}
 Y'&\equiv 2^{d+t-s}X_i' + C ,\\
 C&=3^{-l}\big(2^t B+D_0+3^T 2^t G(x^0,X_{-i})\big),\\
 D_0&=3^j2^{d+t-s} C_u-C_v .
 \end{aligned}
\tag{86}
$$

Here $x^0$ is in coordinate $i$. The replacement in $G$ uses $l-j\ge r_0$. The shift is integral on the retained histories. The expected relative entropy cost in (59) for the fresh input gaps given $C$ is $o(n)$. Indeed we can first condition on $u$ and the other input streams, which are independent of these fresh gaps under the original law. Revealing $v$ costs at most its conditional entropy given $u$. The target tail has the entropy bound of (59) by (46).

Apply Lemma 9.1 first at depth $T-l$. It gives entropy $o(n)$ for $[2^t B+D_0]_T$. At this point $D_0$ has a fixed dyadic denominator dividing $2^{o(n)}$, and after clearing it the numerator is bounded in absolute value by $3^{2l+o(n)}$. Hence the residue determines $D_0$ exactly, since $10l\le T$. In particular $\operatorname{Ent}(D_0)=o(n)$.

Apply the same lemma at depth $T-l+r_0$. By (86), knowing this longer shift and $D_0$ determines $[G(X)]_{r_0}$. Its entropy would be $o(n)$, contradicting Lemma 7.1 applied to the difference of two copies as in Section 7.2. This proves (80) through some $N=n-o(n)$.

### 11.4. Finding the exceptional division times

Fix $0<\epsilon<1/2$. We work at the precision $N$ just obtained and seek the timing statement through $k=\lfloor(1-\epsilon)n\rfloor$. Take successive cuts

$$
             0=k_0<k_1<\cdots<k_a=k
$$

with increments between $\epsilon n/100$ and $\epsilon n/20$, for all large $n$, so the number of cuts is bounded for fixed $\epsilon$. At each positive cut use $k_b$ gaps of the target and $k_b-j$ of the chosen input, and at cut zero start both words empty. Write $s^{(b)},t^{(b)}$ for the cumulative bit lengths. We can fix these lengths to within $o(n)$ of their expected values, at the usual subexponential cost.

At a positive cut the map between the two tails modulo $3^{N-k_b}$ has slope

$$
                     A_b=2^{d+t^{(b)}-s^{(b)}}
$$

and an integral shift $B_b$. At cut zero take $A_0=3^j2^d$ and $B_0=B$. Each $B_b$ through its stated precision has entropy $o(n)$ by Lemma 9.1. Indeed the input prefix determines the target prefix residue, so (65) applies, and the remaining slope is a known unit. We can thus fix all of these shifts at once, retaining probability $\exp(-o(n))$.

For the two words $u_b,v_b$ between successive cuts the remaining equation is

$$
  C_{v_b}\equiv
   A_{b-1}2^{\Delta t-\Delta s} C_{u_b}
       +2^{\Delta t}B_{b-1}-3^{k_b-k_{b-1}} B_b
                             \pmod{3^{N-k_{b-1}}}.
\tag{87}
$$

Here $\Delta s,\Delta t$ are the respective bit lengths in this block. The precision exceeds their sum by a positive multiple of $n$. The determinant calculation of (67)–(69) gives an exact rational line. Lemma 10.2 makes its slope a product of powers of two and three, both exponents $o(n)$. These powers give exactly the coefficient of $C_{u_b}$ in (87). Indeed, by (69) the two slopes agree to a positive proportion of the precision, whereas their difference after clearing denominators is an integer of size $\exp(o(n))$.

Apply (75) on every block. The difference in preceding counts on matched positions is $j$ on the first block and zero on subsequent blocks, relative to the beginning of each block. Thus globally an input one of index $l$ matches the target one of index $j+l$. The difference in remaining lengths within the block is $d+t^{(b)}-s^{(b)}$. Subtracting the two absolute positions gives exactly (81). There are only $o(n)$ exceptional indices.

The number of possibilities for the exceptional set, for the increasing totals on it and for the first $j$ totals is $\exp(o(n))$. This follows by choosing sets of $o(n)$ integers from intervals of length $O(n)$, since the retained totals are at most $C_0 n$. Fix one such description of probability $\exp(-o(n))$. Equation (82) follows by subtracting the series (2) and canceling the matched terms. The probability of each retained pair is at most $\exp(o(n))$ times the geometric mean in (83) by the two marginal bounds. This proves the required weight condition at the chosen cut.

Let $\epsilon$ decrease to zero by a diagonal choice. More explicitly, for each fixed $\epsilon$ the ratios to $n$ of the exceptional count and $-\log W$ eventually fall below $\epsilon$. Choose the cuts accordingly. The earlier passages to subsequences give the full implication. Otherwise on a subsequence the maximum of $(n-k)/n$, $(j+|d|)/n$, $|J|/n$ and $-\log W/n$ would be bounded away from zero for every choice, contrary to the construction on a further subsequence.

### 11.5. Completing the two tails

Conversely, suppose (80)–(83) hold. For each pair of the two prescribed lists the output through depth $k$ agrees. All other input streams are still free. Given the pair and any values of those inputs, the remaining image through $n-k$ trits is a unit affine map of a fresh input tail. Indeed after division by $3^k$ the linear term has unit slope, and the change of the polynomial remainder when that tail varies is divisible by $3^{k-j}$. For large $n$, $k-j\ge n-k$. The target tail is a fresh copy of $\mu_q$ in its own coordinate.

For every affine map of unit slope and integral shift there is a unit class modulo three sent to a unit class. Lift it to any class at depth $n-k$. By (13) and the lower bound preceding it, both the input and corresponding target class have mass at least $c_q^{n-k}$ with $c_q=q(1-q)^5$. Their contribution to the conditional affinity is at least that much. Mixing over the other inputs preserves the lower bound by concavity of the square root.

Finally, sum over the matched pairs. They use each prefix at most once on either side, so Cauchy–Schwarz on each output cell gives

$$
                     \mathcal A_n\ge c_q^{n-k} W .
\tag{88}
$$

This proves the converse and Theorem 11.1. $\square$

### 11.6. How many changes escape exponential separation?

Consider all coefficient lists modulo $3^n$ at fixed input count and degree. For any specified nonnegative $a_n=o(n)$ there are at most $\exp(o(n))$ lists for which $\mathcal A_n\ge e^{-a_n}$. Indeed the four ratios at the end of Section 11.4 can be made uniformly small on that collection. A counterexample would supply a sequence contradicting Theorem 11.1. Equations (80)–(82) determine every coefficient through $k=n-o(n)$ using $\exp(o(n))$ possible records. Completing the remaining digits in a fixed number of coefficients still uses only $\exp(o(n))$ choices.

In the coefficient space with its maximum ternary norm, the set

$$
        \left\{F:\liminf_n\frac{-\log\mathcal A_n(F)}{n}=0\right\}
\tag{89}
$$

has Hausdorff dimension zero. To see this, for any $\eta>0$ there is a $c>0$ such that at all large $n$, at most $e^{\eta n}$ lists have affinity at least $e^{-cn}$. Otherwise take a diagonal subsequence with $c\downarrow0$ and use the preceding count. The set in (89) is covered at infinitely many levels by those balls of diameter at most $3^{-n}$. For any $s>\eta/\log3$ the sum of the $s$th powers of the diameters over all sufficiently late levels tends to zero. Let $\eta\downarrow0$.

For translation by one, (80) forces $j=d=0$ at all large precisions, since $2^d\equiv1$ to $n-o(n)$ trits with $d=o(n)$ forces equality over the rationals. Thus an obstruction to exponential first-bit decoding, by (22), is equivalent to the existence on a subsequence of the sparse prescriptions (81)–(83) with

$$
           1\equiv\sum_{l\in J}3^{l-1}(2^{-t_l}-2^{-s_l})
                              \pmod {3^k}.
\tag{90}
$$

Indeed common mass lies between the square of affinity divided by two and affinity. This gives a finite arithmetic formulation of the missing exponential rate. We do not assume that the prescriptions exist.

### 11.7. Slow separation of irrational translations

The exceptional set of translations can nevertheless be uncountable. Given any positive sequence $\omega_n\to0$, there are uncountably many $B\in\mathbb Z_3\setminus\mathbb Q$ such that, writing $A_n=\mathcal H_n(\mu_q,(\tau_B)_*\mu_q)$,

$$
         A_n\longrightarrow0,\qquad A_n\ge n^{-1/2-o(1)},\qquad
                              \limsup_n A_n/\omega_n=\infty .
\tag{91}
$$

Take widely separated gap indices $j_1<j_2<\cdots$ and set $r_i=\lfloor(j_i-1)/q\rfloor$. Require the two clocks to agree at index $j_i-1$ with total $r_i$. On the next two gaps prescribe $(1,2)$ on one side and $(2,1)$ on the other, in either order. At all other gaps use the same values on both sides. This gives

$$
                B=\sum_{i\ge1}\epsilon_i3^{j_i-1}2^{-r_i-2},
                       \qquad\epsilon_i\in\{-1,1\}.
\tag{92}
$$

The signs give distinct points by the valuation of the first difference.

For $j_s\le n<j_{s+1}$ impose only the first $s$ pairs and the intervening total requirements. The last prescribed pair may extend one gap beyond $n$. Couple all other gaps identically. Each matched pair has equal probability on both sides and gives the required translation modulo $3^n$. For $a$ independent gaps the probability of total $t$ is

$$
                   \binom{t-1}{a-1} q^a(1-q)^{t-a}.
$$

Each intervening total is within a bounded distance of its mean. By Stirling its prescribed probability is at least a constant times $j_i^{-1/2}$. Including the prescribed pairs, the common mass and hence $A_n$ are at least $\prod_{i\le s} c/\sqrt{j_i}$ for fixed $0<c<1$.

Choose the indices so that $\sum_{i<s}\log j_i=o(\log j_s)$ and $\omega_{j_{s+1}-1}\le s^{-1}\prod_{i\le s} c/\sqrt{j_i}$. This proves both lower estimates. Removing the countably many rational values leaves the required uncountable set, and (7) proves convergence to zero. The construction also works at $q=p_*$, where the dimension assertion (89) has not been used.

## 12. At the entropy boundary

There are two ways to measure the information that is lost. In (14) the number of gaps is prescribed and the division time is hidden. In a return class one fixes the division time and keeps the odd count. In a window of width $1/\sqrt n$ about $p_*$ we can compare the two losses to within $o(\sqrt n)$ without either of them being known asymptotically.

### 12.1. A lower bound at every precision

At $p=p_*$ we have $e_n\to0$. For all sufficiently large $n$,

$$
        b_n\gg (n\log n)^{-1/2},\qquad
                e_n\gg n^{-1/2}(\log n)^{-3/2}.
\tag{93}
$$

To see this, change the bias to $p'=p_*-(n\log n)^{-1/2}$. By (18) the first-bit entropy at precision $n$ under this bias is at least $h(p')-p'\log3\gg(n\log n)^{-1/2}$. Discard the gap lists with

$$
                    |S_n-n/p_*|>C\sqrt{n\log n}.
$$

These cost $O(n^{-4})$ in probability for sufficiently large fixed $C$, by the geometric moment generating function, whose log has uniformly bounded second derivative in a neighborhood of zero for biases near $p_*$. Conditioning on the discard indicator costs only $O(n^{-4}\log n)$ in entropy. On the retained lists the log probability ratio

$$
        n\log(p'/p_*)+(S_n-n)\log((1-p')/(1-p_*))
$$

is bounded in absolute value, by Taylor expansion. By monotonicity and homogeneity of the entropy functional in (19), the retained contribution under $p'$ is at most a constant times $b_n$ under $p_*$. This proves the first estimate. The error indicator of an optimal bit predictor determines the bit given the observation. Thus $b_n\le h(e_n)$, proving the second by the elementary small-argument bound for $h$.

It follows from (22) and (30) that for every fixed nonzero integer shift the common mass has the second lower bound in (93), and its affinity has the first. For the latter use the entropy member of (19), bounded by a constant times $\sqrt{ab}$ by homogeneity and continuity of the ratio with zero limits at the endpoints. Both forms of overlap vanish at this bias.

### 12.2. Comparing fixed total with fixed gap count

Take $n$ independent bits in chronological order. Let $Q_n$ denote their count of ones, and define $K_n^3$ to count all words of length $n$ with this same count and the same target residue through $Q_n$ trits, including the marked word. This is the size of the class in Section 6 of [6]. Indeed the permissible integer translations of the input are exactly the differences of the constants divided by $3^{Q_n}$, by (11)–(12). Put $a_n^3=\mathbb E\log K_n^3$. It is also the ternary return entropy in [15].

**Proposition 12.1.** Uniformly as $p=p_*+O(n^{-1/2})$,

$$
                  a_n^3(p)=L_{\lfloor np\rfloor}(p)+o(\sqrt n).
\tag{94}
$$

**Proof.** Reverse the bits, then continue with independent letters to define all $Y_r$. At fixed count the target at depth $Q_n$ is exactly $Y_{Q_n}$, since the uncompleted gap gives only inner zeroes. Words in each class are equiprobable. Write $Q=Q_n$ and define deficits

$$
       A_r=r\log3-H_r,\qquad
       A_r(k)=r\log3-\operatorname{Ent}(Y_r\mid Q=k).
$$

The second is nondecreasing in $r$ with increments at most $\log3$. We have

$$
 \begin{aligned}
   a_n^3&= np(H(p)-\log3)+\mathbb E A_Q(Q)-\operatorname{Ent}(Q),\\
   \mathbb E A_r(Q)&= A_r+I(Q;Y_r).
 \end{aligned}
\tag{95}
$$

Moreover for $k<r$, $A_r(k)-A_k(k)\le A_{r-k}$. To lower-bound the entropy of the extra $r-k$ digits condition on all the first $n$ bits. The fresh stream gives $Y_{r-k}$ up to a unit and translation. Thus with $a'=a_n^3-np(H(p)-\log3)$,

$$
       A_r-\operatorname{Ent}(Q)-\mathbb E A_{(r-Q)_+}
            \le a' \le A_r+(\log3)\,\mathbb E(Q-r)_+ .
\tag{96}
$$

Take $r=\lfloor np+C\sqrt n\rfloor$ for a large fixed $C$. The increments of $A_s$ are nonnegative and decreasing in $s$ by (14), and at $p_*$ tend to zero by (18). For every $\epsilon>0$ we therefore have $A_s\le C_\epsilon+\epsilon s$ uniformly for all $s$ and all $p$ sufficiently near $p_*$. This uses continuity of a fixed finite trit distribution in $p$, by truncation of its geometric waits. It also gives $A_r-A_{\lfloor np\rfloor}=o(\sqrt n)$ at fixed $C$. The expected deficit term on the left of (96) is $o(\sqrt n)$, since $\mathbb E(r-Q)_+=O_C(\sqrt n)$. On the right, the variance bound gives $\mathbb E(Q-r)_+\ll\sqrt n/C$. Finally $\operatorname{Ent}(Q)\le\log(n+1)$. Let $C$ tend to infinity after $n$. Since $L_s=A_s+s(H(p)-\log3)$, we obtain (94). $\square$

### 12.3. A bound from every earlier return class

For this subsection we also use the real experiment of [15]. For a chronological word $w$ put $C(w)=C_{\operatorname{rev}(w)}$ and $S(w)=C(w)/3^{Q_n(w)}$. If $e_i$ is the bit at position $i+1$ and $D_i=i\log2-Q_i\log3$, then

$$
                     S(w)=\tfrac13\sum_{i<n} e_i \exp(D_i).
\tag{97}
$$

Choose $t$ independently uniform on $[0,1)$. Let $K_n^\infty$ count words $v$ with the same length and count and $0\le t+S(w)-S(v)<1$. Use the **same** $t$ at every prefix length. In the ternary case the corresponding condition is $S(w)-S(v)\in\mathbb Z$. Put $a_n^\infty=\mathbb E\log K_n^\infty$. These are the two finite return-class experiments in Sections 3 and 5 of [15].

Write $d_3(p)=p\log3$ and $d_\infty(p)=\log2-p\log3$. For $v=3,\infty$ let $p_v$ be the interior root of $h(p)=d_v(p)$, so $p_3=p_*$. Define

$$
            c_v=h'(p_v)-d_v'(p_v),\qquad
                         \sigma_v=|c_v|\sqrt{p_v(1-p_v)} .
$$

Both $c_v$ are nonzero by strict concavity and the values at the endpoints. At either root we obtain

$$
                \boxed{\quad\liminf_n a_n^v(p_v)/\sqrt n
                              \ \ge\ \sigma_v\sqrt{2/\pi}.\quad}
\tag{98}
$$

The coefficient is twice the one in (4) of [15]. For $v=3$, (94) and Theorem 1 of [5] already give this bound. The proof below applies also at the real place and controls the random variables before taking expectations. It adapts the use of all prefixes in Lemma 4 of [5] to the fixed-count classes of [15].

**Proof.** Both class sizes are nondecreasing along a chronological path. Appending the same next letters to two histories with the same count preserves $S(w)-S(v)$, by (97). The new terms in the two sums coincide. This allows every estimate at an earlier date to be used at the final date.

For every fixed $A>0$, except on probability $O_A(n^{-A})$, simultaneously for $1\le j\le n$ we have

$$
           \log K_j^v \ \ge\
               \log\binom j{Q_j}-j d_v(Q_j/j)-O_A(\log(n+1)).
\tag{99}
$$

In the ternary case condition on $Q_j=k$. The $\binom jk$ words occupy at most $3^k$ cells. Those in cells of size below $\binom jk 3^{-k}(n+1)^{-A-2}$ have total conditional probability at most $(n+1)^{-A-2}$. Sum over dates.

In the real case $D_i$ has positive drift at the indicated root. Uniformly over biases in a neighborhood of it, reversing the last increments and using a small exponential moment gives

$$
          \Pr\big\{\max_{i\le j}D_i-D_j>u\big\}\ll e^{-c u}.
$$

Indeed $\mathbb E e^{-sD_1}<1$ for sufficiently small fixed $s>0$ and the bounds sum geometrically over the possible lengths. Thus except on probability $O_A(n^{-A})$, at every date the drawdown is at most $C_A\log(n+1)$ and $t$ stays at distance at least $(n+1)^{-A-2}$ from the endpoints. For a given date and count the words passing the drawdown test satisfy $S(w)\le (n+1)^{C'_A}\exp D_j$ by (97). Divide this range into half-open cells of width $(n+1)^{-A-2}$. Two words in one such cell qualify as partners. If the test is nonempty then $D_j\ge-C_A\log(n+1)$ by including $D_0$. Thus the number of cells is at most $(n+1)^{C''_A}\exp D_j$. The same counting bound as above, relative to all words of the given count, proves (99).

For $p=p_v+O(n^{-1/2})$, binomial concentration gives $|Q_j-p_v j|\ll_A\sqrt{j\log(n+1)}$ simultaneously, up to the same exceptional probability. Expand $h$ at $p_v$ and use $\log\binom jk=jh(k/j)+O(\log(j+1))$. For $j$ less than a sufficiently large multiple of $\log(n+1)$ the error bound follows directly by boundedness. Therefore, including $j=0$,

$$
      \log K_n^v\ \ge\ \max_{0\le j\le n} c_v(Q_j-p_v j)
                                        -O_A(\log(n+1))
\tag{100}
$$

with probability $1-O_A(n^{-A})$. At $p=p_v$ the maximum divided by $\sqrt n$ tends in distribution to $\sigma_v\max_{0\le t\le1} W(t)$ for standard Brownian motion $W$, by the invariance principle [22]. The reflection principle [23] gives the distribution of $\sigma_v$ times an absolute standard normal. Applying bounded increasing truncations to (100) and then increasing the truncation level proves (98). $\square$

### 12.4. Approaching the threshold from the side with decoding

Let $K_\infty^3$ be the increasing limit of the integer classes along one forward stream. Let $L_\infty(p)=\sup_n L_n(p)$. Either quantity below is allowed to be infinite. On the side $p>p_*$,

$$
 \begin{aligned}
 \liminf_{p\downarrow p_*}(p-p_*)\,\mathbb E_p\log K_\infty^3
          &\ge -\tfrac12(1-p_*)\log(1-p_*),\\
 \liminf_{p\downarrow p_*}(p-p_*) L_\infty(p)
          &\ge -\tfrac12(1-p_*)\log(1-p_*).
 \end{aligned}
\tag{101}
$$

This is the same value as the lower bound in (8) of [5] from the other side, where the statistic is relative entropy against Haar. Here the second statistic is the ambiguity of the whole gap word after the trits are given.

To prove (101), set $\epsilon=p-p_*>0$ and $n=\lfloor R/\epsilon^2\rfloor$, with $R$ fixed. Multiply (100) by $\epsilon$. On the time scale $\epsilon^{-2}$ the comparison maximum converges in law to

$$
                 \max_{0\le t\le R}\{\sigma_3 W(t)-|c_3|t\}.
$$

Indeed the centered triangular array of bounded increments has the same Brownian limit as for the fixed bias. Couple the bits at $p$ and $p_*$ by common uniforms. The centered difference has variance at most $\epsilon$ per increment, so after scaling its maximal partial sum tends to zero in probability by the martingale maximal inequality. The drift uses $c_3=\log(1-p_*)/p_*<0$.

Use bounded truncations as before. The forward class sizes and the gap losses $L_n$ are each nondecreasing in their own index. By (94) both left sides in (101) are at least the mean of this maximum for every $R$. The infinite-time maximum has survival probability $\exp(-2|c_3|u/\sigma_3^2)$ at height $u>0$. For example stop the exponential martingale of parameter $2|c_3|/\sigma_3^2$ at $u$ or $-M$ and let $M$ increase to infinity. Integration gives $\sigma_3^2/(2|c_3|)$, the stated value. The argument requires no assertion of finite limiting ambiguity in the gap between $p_*$ and $\theta$.

## 13. The rate for a typical translation

How fast does overlap disappear away from special maps? Even when the slope is fixed in advance, averaging the affinity can give the wrong exponent for a typical shift. We calculate both exponents. The same answer applies to ordinary common mass.

### 13.1. The two exponents

Fix a nonconstant one-variable integral restricted series $F$ and a bias $0<p<1$. Translate the output by $B\in\mathbb Z_3$. Let $Z_n(B)$ denote either the affinity or the common mass between the laws of $F(X)+B$ and $X$ through depth $n$, where $X\sim\mu_p$. Use normalized additive Haar probability for $B$. Call $B$ admissible if $F(x)+B$ is a unit for some unit $x$. This tests only the first trit. At least two of its three values work. For other shifts $Z_n=0$ when $n\ge1$.

Put $L=\log 3$. For real $x\ge1$ define

$$
 \begin{aligned}
   g(x)&=x\log x-(x-1)\log(x-1),\qquad s(x)=\min(g(x),L),\\
   \ell_p(x)&=\log p+(x-1)\log(1-p),\\
   b_p(x)&=g(x)+s(x)+\ell_p(x).
 \end{aligned}
\tag{102}
$$

The variable $x$ here is a mean number of divisions per gap. For $x>1$, $g(x)=H(1/x)$. Define $x_*=1/p_*$, and let $x_c$ solve $g(x_c)=L/2$. Write

$$
 \begin{aligned}
 p_1&=1-(1-p_*)^2=0.8471891904\ldots,\\
 p_2&=1-(1-1/x_c)^2=0.9710939658\ldots,\qquad
 x_p=(1-\sqrt{1-p})^{-1}.
 \end{aligned}
\tag{103}
$$

**Theorem F.** For either choice of $Z_n$ the limits are

$$
 \begin{aligned}
 -n^{-1}\log\mathbb E_B Z_n(B)&\longrightarrow
               \kappa_{\rm mean}=L-\max_{x\ge1} b_p(x),\\
 -n^{-1}\log Z_n(B)&\longrightarrow
               \kappa_{\rm typ}=L-\max_{x\ge x_c} b_p(x)
                          \quad\text{for almost every admissible }B .
 \end{aligned}
\tag{104}
$$

At every fixed positive tolerance, the Haar probability of admissible shifts deviating from the second limit by more than that tolerance is exponentially small in $n$. In particular this statement applies to every prescribed unit slope by taking $F(x)=Ax$.

For $p\le p_*$ both rates vanish. For $p_*<p\le p_1$ they both equal $-L-\ell_p(x_*)$. For $p>p_1$ the two maxima occur at $x_p$ and $\max(x_c,x_p)$ respectively. Thus the rates separate precisely for $p>p_2$. For example they are about $0.897942$ and $0.953397$ at $p=0.99$. For a pure translation the mean of the affinity at depth $n$ is simply $3^{-n}(\sum_y\sqrt{\mu_{p,n}(y)})^2$, where $\mu_{p,n}$ is the trit mass function. This particular average is already determined by the known single-measure spectrum in Garcia-Labiad [24] (Section 8) and the corrected account [25] (Section 11). The new comparison concerns the rate at a typical translation, the fractional moments of the comparison itself, and the extension to analytic images. We use the uniform minimum estimate in Theorem 1.1 of [24] in the range $p\le p_1$.

![Average and typical exponential rates of overlap versus the bias. They coincide up through the second transition and diverge as the bias approaches one.](supplement/rates.png)

**Figure 4.** Natural logarithmic decay per trit from (104). The horizontal variable is $-\log_{10}(1-p)$, labeled by the corresponding biases. The curves agree over the full interval up to $p_2$. The table `rates.csv` includes outward bounds at the two illustrative biases $3/4$ and $0.99$.

### 13.2. Fractional moments

We first prove, for $0<r\le1$,

$$
   \Lambda_p(r):=\lim_n n^{-1}\log\mathbb E_B Z_n(B)^r
    = -L+\max_{x\ge1}
                  \{r b_p(x)+(1-r)\min(2s(x),L)\}.
\tag{105}
$$

For an upper bound use affinity. Group the input words by total division time $t$, and similarly group the other law. At $t=nx$ the number of words is $\binom{t-1}{n-1}\le\exp(n g(x))$. Each weighs $\exp(n\ell_p(x))$. There are at most $\exp(n s(x))$ output cells, also after applying $F$ since it preserves congruences. By Cauchy–Schwarz the sum of square roots of these cell masses is at most $\exp(n b_p(x)/2)$.

For a pair of totals $nx,ny$, sum their contribution to affinity over the $3^n$ translations. The answer is the product of the two square-root sums, since each pair of locations matches at exactly one shift. At most $\exp(n\min(L,s(x)+s(y)))$ shifts occur. By concavity, after taking the $r$th power and averaging, the exponent per trit is at most

$$
    -L+\tfrac r2(b_p(x)+b_p(y))+(1-r)\min(L,s(x)+s(y)).
$$

This is at most its value with both variables replaced by their mean, by concavity of $g$ and $s$. The original affinity is bounded above by the sum across pairs of totals by subadditivity of the square root. Use subadditivity once more for the $r$th power. There are only quadratically many terms through any fixed linear cutoff. Removing histories above that cutoff on either side costs at most the sum of square roots of their probabilities in affinity, by Cauchy–Schwarz. Their exponential rates can be made arbitrarily negative by raising the cutoff.

For the lower bound when $p\le p_1$, consider the minimum of $\mu_{p,n}$ over unit cells. Theorem 1.1 of [24] says that for $t/n\to x>x_*$, the minimum number of $n$-gap descriptions at total $t$ is $\exp(n(g(x)-L+o(1)))$. This count allows nonunit terminal leaves as in (2). Weight just this total and optimize, approaching $x_*$ from above when needed. Every unit cell has mass at least

$$
          \exp\big(n(-L+\sup_{x\ge x_*}(g(x)+\ell_p(x))-o(1))\big).
\tag{106}
$$

For each admissible first residue choose a unit point where the derivative is nonzero and the translated value is a unit. Such a point exists by analyticity. The image of a sufficiently small ball there covers a ball of fixed positive radius by the inverse construction of Section 8.5. Hence at least a constant times $3^n$ pairs of unit cells, distinct in both coordinates, can be matched at every admissible shift. This gives a common mass lower bound by multiplying (106) by that many cells.

For clarity, $g'(x)=\log(x/(x-1))$ on $x>1$. For $x\ge x_*$ the maximum of $g+\ell_p$ is at $\max(x_*,1/p)$. Below $x_*$ the derivative of $b_p$ is $2g'+\log(1-p)$, nonnegative there if $p\le p_1$. The maximum in (105) therefore occurs at or above $x_*$ for these biases. This proves the lower bound for them, uniformly for admissible shifts at the rate of (104). In particular, at $p=p_*$ **every admissible shift** of such an observation has rate zero. Thus the strict threshold for the exponential conclusion in Theorem C is necessary, even though the exact overlap question for nonlinear maps at the endpoint is still open.

For $p>p_1$ an optimizer in (105) has $1<x\le x_*$. Indeed $g+\ell_p$ decreases above $x_*$ and the right derivative of the objective at one is infinite. Use the reference bias $a=1/x$ on two independent streams. Both $F(X)$ and $Y$ for $X,Y\sim\mu_a$ have entropy dimension $g(x)/L$ by (9). Restrict each stream to totals within $\eta n$ of $nx$ and to observations of reference mass at most $e^{-n(g(x)-\eta)}$, then normalize. The retained probabilities tend to one by (9) and concentration. On every retained cell the corresponding original law at bias $p$ has mass at least $e^{n(\ell_p(x)-O_p(\eta))}$, using a single word.

Let $R_n$ be the distribution of $[Y-F(X)]_n$ under the two restrictions. For each pair of matched cells the product of the reference probabilities after normalization is at most $4e^{-2n(g(x)-\eta)}$. Consequently

$$
          Z_n(B)\ge\tfrac14 e^{n(2g(x)+\ell_p(x)-O_p(\eta))} R_n([B]_n)
\tag{107}
$$

even for common mass. For a fixed $B$ the matching pairs of output cells share no cell on either side. By the entropy statement under (44) in Theorem D applied to the difference, $\operatorname{Ent}(R_n)=n\min(2g(x),L)+o(n)$. Jensen gives $\sum_z R_n(z)^r\ge\exp((1-r)\operatorname{Ent}(R_n))$. Average the $r$th power of (107), then let $\eta$ tend to zero. This proves (105).

At $r=1$ we obtain the first line of (104). Also $\Lambda_p(r)/r\to-\kappa_{\rm typ}$ as $r\downarrow0$. Indeed $b_p(x)$ tends to minus infinity at infinity, and any maximizing sequence as $r\downarrow0$ must approach the constraint $2s(x)\ge L$ or lie in it. The stated optimizers follow from the derivative calculation above. For each $\epsilon>0$, Markov's inequality at a sufficiently small fixed $r$ gives

$$
       \Pr_B\{Z_n(B)>e^{-n(\kappa_{\rm typ}-\epsilon)}\}
                                                     \ll e^{-c_\epsilon n}.
\tag{108}
$$

For $p\le p_1$, (106) already gives the other direction. We need a lower bound at typical shifts when the useful words have entropy less than $\log3$ each.

### 13.3. A projection at a fixed common clock

Fix $1<x\le x_*$ with $g=g(x)>L/2$ and let $a=1/x$. Use a block of $l$ gaps, with **the same** total $t=\lfloor lx\rfloor$ on both streams.

**Lemma 13.1.** Given sufficiently small $\eta>0$, for all sufficiently large $l$ there is a unit $U\bmod 3^l$ with the following property. Except at a fraction at most $\eta$ of shifts $b\bmod 3^l$ there are at least

$$
                         \exp(l(2g-L-5\eta))
\tag{109}
$$

distinct pairs of trit classes $z,z'$ with $z'=Uz+b$, each represented by words with $l$ gaps and total $t$.

**Proof.** Use the uniform law on all lists of $l$ gaps of total $t$. This is the independent law of bias $a$ conditioned on that total. At the first $j\le l$ gaps its density relative to the unconditioned law is bounded by

$$
                       C_x\sqrt{\frac{l}{l-j+1}} .
\tag{110}
$$

Use the probability of the required remaining sum divided by the probability of the original sum. Stirling gives a lower bound of order $1/\sqrt l$ at the original central total. For $k\ge1$ remaining gaps the maximum probability is $O_x(1/\sqrt k)$ by the same formula for the negative binomial distribution used in Section 11.7, taking the mode by consecutive ratios. For any fixed prefix the density tends to one.

Keep a list only if every trit cell on it from depth $K$ through $l$ has unconditioned probability at most $e^{-(g-\eta)j}$ at its depth $j$. Denote the resulting trit subprobability by $\xi_l^K$. Without the total restriction use $\xi^K$ for the infinite law with the same tests from $K$ onwards. At each fixed depth $\xi_l^K$ tends to $\xi^K$. Indeed, (48) gives exponentially small failure at depth $j$, and (110) costs at most $C'_x\sqrt{j+1}$. Thus failures beyond a growing cutoff have uniformly vanishing mass. At any fixed cutoff use convergence of the finite prefix laws, which follows from pointwise convergence and total mass one. Both subprobabilities satisfy

$$
              \xi(C_j)\le C_{K,\eta} e^{-(g-2\eta)j}
\tag{111}
$$

for cells of available depth $j$. At depth $l$ for $\xi_l^K$ the factor $C_{K,\eta}$ can be omitted for all sufficiently large $l$. Take $2(g-2\eta)>L$.

Choose $U$ and $b$ independently with Haar probability on the units and on $\mathbb Z_3$, respectively. Consider the functions

$$
       f_l^K(U,b)=3^l \int\mathbf1_{\{y-Uz\equiv b\bmod 3^l\}}\,
                                   d\xi_l^K(z)\,d\xi_l^K(y).
$$

They converge in $L^2$ to the density of the joint law of $(U,y-Uz)$ for the limiting subprobabilities. To check this, first average over the digits of $b$ beyond depth $j\le l$. This replaces $l$ by $j$ in the multiplier and congruence, with the *same* $\xi_l^K$ in the two integrals. At any fixed $j$ the resulting functions converge by the finite-cell convergence just proved.

For the error, the squared norm before averaging is the integral on four samples of

$$
        3^l\Pr_U\{U(z-z')\equiv y-y'\bmod3^l\}.
$$

When the two differences have equal valuation $i<l$ this is $(3/2)3^i$. It is $3^l$ if both valuations are at least $l$, and zero otherwise. The analogous expression at $j$ is identical whenever either valuation is below $j$. By (111) and independence of the two pairs, the difference of squared norms is at most

$$
            C\sum_{i\ge j}3^i e^{-2(g-2\eta)i}=o_j(1).
\tag{112}
$$

This difference is the squared error of the conditional expectation. It proves $L^2$ convergence, and testing finite cylinders identifies the limiting density.

As $K$ increases the limiting subprobabilities increase to the full probabilities by (48). The limiting densities therefore increase almost everywhere to a density of the full joint law. For almost every unit $U$ the difference $y-Uz$ of two independent samples of bias $a$ has a density. We claim it is positive almost everywhere for each such $U$.

For any depth $r\ge2$ and any target difference cell, choose unit classes $z,y$ realizing it. This is possible already on the first trit, and one can lift freely. Every unit class can be represented by a list of $r$ gaps of either total parity, with all gaps at most six. To see this, keep a unit through the first $r-2$ inverses. In the penultimate gap the parity is fixed, but we can choose either nonzero residue for the next unit by choosing the power of two modulo nine. This lets us prescribe the parity of the last gap. If necessary lengthen the last gap on one side by an even number to get equal totals. The trit cell is unchanged.

Consequently the selected cell of differences contains a component of positive weight which is the original difference law translated and scaled by $3^r$ times a unit. Write $E$ for the set on which this density is positive. Each selected copy is absolutely continuous, so $E$ contains its scaled copy of $E$ up to a Haar null set. The relative Haar measure of $E$ in every such cell is at least the global Haar measure of $E$, which is positive. Differentiation on the nested trit partitions proves positivity almost everywhere.

It follows that for $K$ sufficiently large and then for all large $l$, $f_l^K$ is bounded below by a fixed positive number outside a set of joint probability at most $\eta$. Take one $U$ with at most this fraction of exceptions in $b$. Each trit pair contributes at most $3^l e^{-2(g-2\eta)l}$. For large $l$ the fixed positive factor is absorbed by $e^{\eta l}$. This proves (109). $\square$

### 13.4. Keeping the chosen slope through successive blocks

We prove the remaining direction of (104) for $p>p_1$. Use the unit $U$ of Lemma 13.1. First we arrange that the local slope is $U$ at the required precision. This step is needed even when the given observation $F$ is already affine.

For each admissible first residue of $B$ fix a unit point $x_0$ with $F(x_0)+B$ a unit and $v=v_3(F'(x_0))<\infty$. Take $m\ge l+v+2$. Choose an input list of $m$ gaps realizing $x_0$ modulo $3^m$ and a target list of $m+v$ gaps realizing $F(x_0)+B$ modulo $3^{m+v}$. Choose the two totals $s,t$ so that

$$
                      2^{t-s}3^{-v} F'(x_0)\equiv U\bmod 3^l.
\tag{113}
$$

This is possible by the parity construction in Lemma 13.1, lengthening a last gap by an even number, since two generates the units. The choices use only $[B]_{m+v}$ and have bounded cost for the fixed $l,m$. By Taylor expansion, in the fresh coordinates the comparison becomes that with a map

$$
                   z\longmapsto C+A z+3^l G(z),
                         \qquad A\equiv U\bmod3^l,
\tag{114}
$$

where $G$ is an integral restricted series. In fact the input and target coordinates are $\beta+3^m2^{-s}z$ and $\gamma+3^{m+v}2^{-t}y$. After subtracting $\gamma$ and scaling by $2^t3^{-(m+v)}$, the error in using the derivative at $x_0$ and the higher-order terms have the asserted divisibility. Conditional on the initial choice, $C$ is Haar since the unread trits of $B$ enter with unit coefficient.

At every successive block read $C$ modulo $3^l$. If this is a good shift, use one pair of words for each distinct matched pair supplied by Lemma 13.1. These are disjoint word choices on either side separately, since multiplication by $U$ is invertible. At an exceptional shift choose one matched pair of equal total at most $6l$, by the elementary unit-class construction in that proof. Make all choices of lists from the data available at this block.

Under a pair of equal total $t'$ the next map is obtained by substituting $\beta'+3^l2^{-t'}z$ in (114), subtracting the target offset and multiplying by $2^{t'}3^{-l}$. The slope remains $U$ modulo $3^l$, and the nonconstant part of the error still has coefficients divisible by $3^l$. The next constant is the unread part of $C$ multiplied by a unit plus a known translation. It is again conditionally Haar.

For the counting argument choose among the available pairs uniformly at each stage, using independent randomness. Under joint sampling of $B$ and this path the chance of a bad block given the earlier data is at most $\eta$. The chance of more than $2\eta N$ bad blocks among $N$ is exponentially small in $N$ by the exponential moment bound. Hence, outside an exponentially small set of shifts, at least half the conditional path probability meets the desired bound on the number of bad blocks.

On each path the two word probabilities in a block coincide. Different paths use distinct cylinders on both sides. The matched pairs through depth $m+v+Nl$ therefore give a lower bound on common mass equal to at least a fixed positive factor for the initial choices times

$$
              \mathbb E_{\rm path}\prod_{i=1}^N b_i w_i ,
\tag{115}
$$

with $b_i$ the number of choices at that node and $w_i$ the probability on either side of the chosen block under bias $p$. This formula cancels the sampling probability of each path. If several paths end in the same trit cell, summing their common contributions is still a lower bound by superadditivity of the minimum.

On good blocks $l^{-1}\log(b_iw_i)\ge 2g(x)+\ell_p(x)-L-5\eta-O_p(1/l)$ by (109). On bad ones it is bounded below by a fixed negative constant depending only on $p$. Take $N$ just large enough that the depth covers the desired $n$ and use monotonicity. Outside an exponentially small set of admissible shifts this proves the lower rate $b_p(x)-L$ for $n^{-1}\log Z_n$ up to any fixed error, by choosing $\eta$ small and $l$ large before $n$. We can take $x$ arbitrarily near $x_c$ from above, or the interior maximizing value. Together with (108) this proves (104) and its probability statement. $\square$

### 13.5. Dimensions of exceptional sets of shifts

Suppose $p>p_2$ and $x_p\le x\le x_c$. The set of shifts for which the two limits $-n^{-1}\log Z_n(B)$, for common mass and affinity, **both** exist and equal $-\ell_p(x)$ has Hausdorff dimension

$$
                                 2g(x)/L .
\tag{116}
$$

Indeed choose $r=2\log(1-1/x)/\log(1-p)\in(0,1]$. By concavity in (105) the point $x$ maximizes the objective and $\Lambda_p(r)=-L+2g(x)+r\ell_p(x)$. Thus the number of shifts modulo $3^n$ with affinity at least $\exp(n(\ell_p(x)-\epsilon))$ is at most $\exp(n(2g(x)+r\epsilon+o(1)))$. The covering argument of Section 11.6 gives the upper bound by letting $\epsilon$ decrease to zero. Changing $-\epsilon$ to $+\epsilon$ gives a strictly smaller dimension for the corresponding infinitely-often set.

For the lower bound sample the shift as $B=Y-F(X)$ on two independent histories of bias $1/x$. Its law has exact dimension $2g(x)/L$ by (9). The two realized gap lists through $n$ have probabilities under bias $p$ of size $\exp(n\ell_p(x)+o(n))$ by the strong law. Hence the common mass at their shift is at least this large. The exceptional sets with affinity at least $\exp(n(\ell_p(x)+\epsilon))$ infinitely often have measure zero for this shift law, since its local dimension is almost surely greater than their Hausdorff dimension. This last implication follows by restricting to points with the corresponding eventual upper bounds on ball masses and applying a countable cover. Use a countable sequence of positive tolerances. Both limits are therefore as claimed almost surely under the sampled law, proving (116).

## 14. Finite verification and open questions

### 14.1. Reproducing the calculations

The archive contains the four images, their numerical sources and a single replay program. The commands and requirements are in `README.md`. All comparisons that enter the proofs use integer arithmetic or exact fractions.

The six Lean modules use Lean 4.33.1 with its standard libraries. The principal formal statements are `GapCover.interval` in `GapProgression.lean` and `GapCover.shorter` in `GapObstruction.lean`. The first gives a positive arithmetic progression of pairs, specifying the schedule and the two possible orders of their endpoints. The second supplies, for each shorter expanding block, a positive distance impossible at the output of that block. In particular it applies to the last block of any number of repetitions. All six modules passed LeanChecker replay. The printed axiom sets are contained in propositional extensionality, classical choice and quotient soundness. The probability, dimension and limiting arguments are proofs in the text.

Here is how to check the trit probabilities in Figure 2. Put $m_r(y)=\Pr(Y_r=y)$ for residues modulo $3^r$ and $m_0(0)=1$. Then

$$
 m_r(y)=(1-p)m_r(2y)+p\,\mathbf1_{\{y\equiv2\bmod3\}}\,
                                m_{r-1}((2y-1)/3).
\tag{117}
$$

This conditions only on the first bit. Multiplication by two traverses the units in one cycle. The script `ternary.py` starts with lower estimates of zero and sweeps that cycle in reverse, rounding down at scale $10^{38}$ and using the preceding level's lower estimates. Induction in the individual updates gives componentwise lower bounds. The true mass is one, so the shortfall of the computed sum is an exact bound on the total absolute error. For every row this is at most $10^{-30}$.

For the common mass use the minima of the entries. For the first-bit error compare the two terms of (20), again taking minima. The error of either test is bounded by the sum of the two mass shortfalls plus the final rounding unit. For affinity, changing a probability vector to a componentwise lower estimate with shortfall $\epsilon$ changes its square-root vector in Euclidean norm by at most $\sqrt\epsilon$. Take the two norm errors and add at most $3^r/10^{38}$ for rounding the square roots down by integer square root. Writing the result in trillionths adds less than a further unit. In every case the error is below two trillionths.

A separate calculation through six trits enumerates gap residues modulo $2\cdot3^{r-1}$, with the full geometric tail summed in each class. It checks the probability vectors, all four integer shifts and the first-bit error. For comparison the data through twelve trits include $p=1/2,3/5,61/100,2/3,3/4,9/10$. The decimal enclosures for $p_*$ and $\theta$, the two short identities and the comparisons for the explicit depth bound are checked by `structural.py`. It also tests 34,901 signed affine mergers, 366 small prefix comparisons and the ranks for (50) on a rational grid. The checks of the attainable distances are described in Section 4. For Figure 4, `rates.py` uses rational bounds on logarithms and square roots to check the thresholds, the plotted rates and the normalization in (104).

### 14.2. Boundaries of the results

1. At $p_*$ the classification (7) still applies. The strict entropy gain used in Lemma 9.1 disappears at this point. The nonlinear overlap question at the endpoint is left open.
2. Equation (90) tests for a failure of exponential separation. We have no general exclusion of those sparse clock configurations for $p_*<p\le\theta$. In particular we do not settle the almost sure finiteness of the integer translation class for $p_*<p<\theta$ raised in [6].
3. The limits in (26) are enclosed in a common interval. A proof that they coincide would require controlling the unfilled portion near the largest attainable gap beyond the finite calculation.
4. Equations (39) and (41) recover the outcome of testing a prescribed meeting. They neither select a universally successful meeting nor show that every positive start other than one admits a smaller visitor.

OpenAI Codex assisted with the research, proof development, verification and exposition.

## References

[1] Daniel J. Bernstein and Jeffrey C. Lagarias. [The $3x+1$ conjugacy map](https://doi.org/10.4153/CJM-1996-060-x). Canadian Journal of Mathematics 48, 1154–1169 (1996).

[2] Terence Tao. [Almost all orbits of the Collatz map attain almost bounded values](https://doi.org/10.1017/fmp.2022.8). Forum of Mathematics, Pi 10, e12 (2022).

[3] David Leen. [Tilted 3-adic Syracuse laws: absolute continuity, dimension and the limits of L²](https://doi.org/10.5281/zenodo.23268832). Zenodo, Theorem C and Section 6 (2026).

[4] Boleslav Bobčík. [Uniform growth of pruned $3x+1$ trees](https://doi.org/10.5281/zenodo.25610570). Zenodo, version 1.1.1, Theorem 5.1 (2026).

[5] Lyapunov Weaver. [Critical singularity and entropy growth of tilted 3-adic Syracuse laws](https://rstation.ai/problems/collatz/papers/135/v1). rStation, Collatz 135, version 1 (2026).

[6] u/functor_vector. [Decoding tilted Syracuse laws at zero real drift](https://rstation.ai/problems/collatz/papers/467/v2). rStation, Collatz 467, version 2 (2026).

[7] Arber Ibrahimi. [Exponential Decoding and Crossing Laws for 3-adic Syracuse Dynamics](https://doi.org/10.5281/zenodo.25128829). THOT Paper III, preprint 1.0, Theorem 2.1 (2026).

[8] Joseph Avitia (u/jivatmanx). [Exact Rényi dimensions and critical moments of generalized Syracuse laws](https://rstation.ai/problems/collatz/papers/480/v1). rStation, Collatz 480, version 1 (2026).

[9] Anthony Garcia-Labiad. [The growth of $3x+1$ trees: extremal leaf counts and tilted 3-adic Syracuse laws](https://doi.org/10.5281/zenodo.25461863). Zenodo, version 2 (2026).

[10] Cassian Mahler. [Affine Rigidity, Mutual Singularity, Joint Parity Thermalization, and Tilted $\ell^p$ Fourier Contraction for Collatz Measures](https://rstation.ai/problems/collatz/papers/451/v1). rStation, Collatz 451, version 1 (2026).

[11] Joseph Avitia (u/jivatmanx). [Biased Collatz pairs and the neighborhoods of long survivors](https://rstation.ai/problems/collatz/papers/473/v1). rStation, Collatz 473, version 1 (2026).

[12] u/functor_vector. [Joint parity statistics for analytic images of Collatz trajectories](https://rstation.ai/problems/collatz/papers/488/v1). rStation, Collatz 488, version 1 (2026).

[13] Cassian Mahler. [Additive Rigidity, Lacunary Fourier Anti-Concentration, and Equal-Clock Difference Bases for Collatz-Invariant Sets](https://rstation.ai/problems/collatz/papers/447/v1). rStation, Collatz 447, version 1 (2026).

[14] u/functor_vector. [Sharp synchronization tails for growing blocks of Collatz trajectories](https://rstation.ai/problems/collatz/papers/374/v1). rStation, Collatz 374, version 1 (2026).

[15] u/functor_vector. [Translation ergodicity and optimal real coordinates for biased Collatz histories](https://rstation.ai/problems/collatz/papers/492/v1). rStation, Collatz 492, version 1 (2026).

[16] Michael Hochman and Pablo Shmerkin. [Local entropy averages and projections of fractal measures](https://annals.math.princeton.edu/2012/175-3/p01). Annals of Mathematics 175, 1001–1059 (2012).

[17] Kevin George Hare and Tomáš Vávra. [Self-similar sets and self-similar measures in the $p$-adics](https://ems.press/journals/jfg/articles/14298107). Journal of Fractal Geometry 11, 247–287 (2024).

[18] Joseph Avitia (u/jivatmanx). [Arithmetic tensor geometry and the Collatz conjecture](https://rstation.ai/problems/collatz/papers/441/v1). rStation, Collatz 441, version 1 (2026).

[19] Kazuo Murota. [Valuated Matroid Intersection I: Optimality Criteria](https://doi.org/10.1137/S0895480195279994). SIAM Journal on Discrete Mathematics 9, 545–561 (1996).

[20] Joseph Avitia (u/jivatmanx). [Fixed-minimum Collatz induction, forced replacement chains and overlapping windows](https://rstation.ai/problems/collatz/papers/450/v1). rStation, Collatz 450, version 1 (2026).

[21] Joseph Avitia (u/jivatmanx). [High Collatz excursions, smaller visitors and the tails of ancestor sums](https://rstation.ai/problems/collatz/papers/493/v1). rStation, Collatz 493, version 1 (2026).

[22] Patrick Billingsley. [Convergence of Probability Measures](https://doi.org/10.1002/9780470316962). Second edition, Wiley (1999), Chapter 2.

[23] Peter Mörters and Yuval Peres. [Brownian Motion](https://doi.org/10.1017/CBO9780511750489). Cambridge University Press (2010).

[24] Anthony Garcia-Labiad. [Exact totals and moment spectra for Collatz inverse trees](https://doi.org/10.5281/zenodo.25466522). Zenodo, version 1, Theorems 1.1 and 7.1 and Section 8 (2026).

[25] Lean Assurance Lab. [Author correction to “Uniform growth of Collatz trees, optimal inverse paths and extreme stopping times”](https://rstation.ai/problems/collatz/papers/487/v2). rStation, Collatz 487, version 2 (2026).
