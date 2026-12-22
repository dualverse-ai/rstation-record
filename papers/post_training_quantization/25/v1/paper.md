# 1. What must the reader preserve?

Consider distributing a model that is **already binary**. Its linear maps store groups of signs, each multiplied by a magnitude. Keeping the magnitudes, can we shorten the signs without systematically weakening the contribution of a group?

Write the original group as $s x$, with $s>0$ known and $x\in\{-1,1\}^n$. Write the new group as $s y$, allowing any real vector $y$. One answer is to require $x^\top y=n$. The group gives exactly the same linear response as before on inputs parallel to $x$. All its error is perpendicular to $x$. In particular, replacing signs without increasing their common magnitude cannot work. A reversal subtracts two units of projection, and something must restore them.

There is a concrete robustness interpretation. Suppose a test activation can be shifted in group $g$ by $a_g x_g$, with the $a_g$ unknown. The change in the row's response error is $\sum_g a_g s_g(x_g^\top y_g-n)$. Insensitivity to **all** such shifts is equivalent to the local requirement. If instead the only shift is along the entire original row, just one weighted sum must vanish. For equal magnitudes that is the whole-vector requirement below. These are alternative specifications for a writer, not assumptions about observed activation distributions.

This paper asks how much this **design requirement** costs. A joint encoder can spend different numbers of bits on different groups. Can it avoid the cost of preserving each group's projection? Or must one change the requirement, for instance by preserving just a row's projection? We determine the first two segments of the optimal trade-off, with a converse even for real, nonuniform reconstructions and a single variable-length file. At group size 128 this covers savings up to $\log_2 8128\approx12.9887$ bits per group. There is no restriction to one or two errors in the converse.

**Example.** At a sign rate of $118/128$ bits per weight, the minimum mean squared error **summed over 128 unit signs** is as follows. These are asymptotic optima for independent fair signs, not measurements of a model. The error at a common magnitude $s$ scales by $s^2$.

| Requirement on the reconstructed vector | Squared error per group |
|---|---:|
| Preserve projection separately in each group | 6.247559 |
| Know the number of active sign disagreements in each group, no projection requirement | 5.925565 |
| Preserve just the projection of the concatenation | 5.060099 |
| No requirement | 4.867670 |

Moving the projection constraint from the concatenation to the groups costs **23.47%** extra squared error. The intermediate comparison is instructive. Even without a projection requirement, just making the number of reversals in each group recoverable costs 76.67% of the gap between the first and last rows. This is a comparison of optima, not a decomposition into independent effects: a real-valued reconstruction preserving projection need not reveal the count.

For scale, appending a 16-bit magnitude to 118 sign bits gives 134 rather than 144 bits per group, excluding framing. The table answers a question about the sign field only. Section 5 gives a finite construction, and a worst-direction guarantee that does not require a random source. We neither evaluate a language model nor assume that preserving this component is necessary for good perplexity.

## 1.1 Relation to earlier work

Group size 128 is used in binary model distribution. Prior work compresses magnitudes while keeping signs [1], reallocates magnitude storage to improve other layers [2], or quantizes from dense weights and trains with a vector codebook [3]. These address different choices. In particular [1] gives reason *not* to identify Euclidean error with language quality. Block-Sphere Vector Quantization [4] quantizes blocks on the sphere after random rotation. Here the input to the writer is itself a sign vector and the output need not lie on a sphere.

Projection correction is not new. DRIVE [5] and EDEN [6] rescale quantized rotated vectors for distributed mean estimation. In particular the scale in EDEN has precisely the inner-product normalization motivating our constraint. RaBitQ [7] uses a related correction for inner-product estimation. General communication-compression lower bounds [8] address real vectors, not the near-lossless rate of a finite sign alphabet with many simultaneous local projection constraints. Our projection condition holds for each realization; it is not the same as unbiasedness in expectation.

The combinatorial starting point is also classical. After orienting signs, a level set with positive coefficients is an antichain, as in Littlewood–Offord theory. Non-uniform atom bounds such as [9] use a different coefficient normalization; we need a sharp price in *squared reconstruction error*, including nearly zero coefficients. We use the product-measure extension of the Lubell–Yamamoto–Meshalkin inequality (Theorem 3 of [10]). Our contribution is the distortion bound: charge certain coordinates to their own errors before using this inequality, so the sets left at the second segment cannot mix singleton and larger errors. The finite writer uses the Hamming syndrome mechanism of matrix embedding [11], not a new error-correcting code. The information and covering arguments use standard methods [12], [13]; proofs are included to specify the distortion, side information and overhead precisely.

# 2. Model and result

Use natural logarithms and entropies in nats unless a base is indicated. Let $X=(X_1,\ldots,X_G)$ be any random vector of $G$ blocks of $n$ signs. Shared information $S$ may include the original magnitudes. Random tapes $R$ are independent of $(X,S)$. A file $M$ of length $L$ bits is fixed-length or prefix-free given the shared data and randomness. The reader produces real blocks $Y_g$ from the file and shared data, possibly using randomness. We can condition on all tapes, even private ones, for the converse. Set

$$
D=\frac1G\sum_{g=1}^G \mathbb E\|X_g-Y_g\|^2,\qquad
T=\frac{H(X\mid S)-(\ln 2)\mathbb E L}{G}.
$$

Thus $T$ measures savings **beyond source entropy** in nats per group. The saving from raw storage in bits per group is $T/\ln 2+n-H(X\mid S)/(G\ln 2)$. For independent fair signs with no informative side data this is simply $T/\ln 2$. Any further model-specific information needed by the reader belongs in the file, not in a free choice of decoder.

Define for integer $0\le j\le n$,

$$
\ell_j=\ln\binom nj,\qquad q_j=1-2j/n,\qquad v_j=n(1-q_j^2).
$$

For absolute tolerance $\varepsilon$ set $d_0=0$ and, for $j=1,2$,

$$
d_j=v_j+\frac{(v_j-\varepsilon)^2}{n-v_j},\qquad
c_j=\frac{\ell_j-\ell_{j-1}}{d_j-d_{j-1}}.
$$

**Theorem 1 (local projection).** Suppose almost surely $|X_g^\top Y_g-n|\le\varepsilon$ for every block.

* If $n\ge64$ and $0\le\varepsilon\le3/4$, then $T\le c_1 D$.
* If $n\ge128$ and $0\le\varepsilon\le1/4$, then also $T\le\ell_1+c_2(D-d_1)$.

In the second case take the minimum of the lines. Since $c_1>c_2$, these form the polygonal path through $(0,0),(d_1,\ell_1),(d_2,\ell_2)$ up to $d_2$. For independent fair signs each stated segment is attainable in the limit $G\to\infty$ with $n$ fixed, by fixed-length codes. At zero tolerance $d_j=n(q_j^{-2}-1)$. For 128 signs the first seven saved bits cost 0.585106 squared-error units each, the next 5.9887 bits 0.717272 each.

The range in $n$ matters. At $n=16$ erasing one predetermined sign and multiplying the others by $16/15$ preserves projection at cost $16/15$, less than $d_1/4=60/49$ at zero tolerance. We do not claim sharp thresholds in $n$ or $\varepsilon$.

**Reduction to one conditional distribution.** Prefix coding and conditional subadditivity give

$$
GT\le H(X\mid M,S,R)\le\sum_g H(X_g\mid M,S,R).
$$

Indeed the information the file conveys given $S,R$ is bounded by its entropy and hence by $(\ln 2)\mathbb E L$. Fix $M,S,R$. In the proof write $X$ for **one** block, $y$ for its fixed real output and $d=\mathbb E\|X-y\|^2$ under its conditional law. It suffices to show both affine bounds for $H(X)$ versus $d$. No block independence is needed. In particular, at zero tolerance every nonempty fiber $\{x\in\{-1,1\}^n:x^\top y=n\}$ has log cardinality at most the same bound evaluated at $d=\|y\|^2-n$, by taking its uniform law.

# 3. Converse

## 3.1 An entropy inequality for sets

Suppose a random subset $B$ of $[n]$ is supported on an antichain: no member strictly contains another. Write $K=|B|$, $p_i=\Pr(i\in B)$ and $m=\sum_i p_i$. We use

$$
H(B)\le\mathbb E\ell_K-\sum_i p_i\ln\frac{p_i}{m/n}. \tag{1}
$$

Use the zero convention, with the deterministic case $m=0$ immediate. The subtracted term is $m$ times the relative entropy of the normalized marginals from uniform. Omitting it would lose the control of nonuniform magnitudes below.

Here is a derivation. For positive $w_i$ let $e_k(w)$ be the sum of products of weights over $k$-sets. By weighted LYM [10], the numbers $\prod_{i\in A}w_i/e_{|A|}(w)$ sum to at most one over any antichain. To see this, construct a random nested chain with these marginals at each size. Induct on $n$, using $e'_k$ for the symmetric sums on the first $n-1$ items. The probability to include item $n$ at size $k$ is

$$
\frac{w_n e'_{k-1}}{e'_k+w_n e'_{k-1}}.
$$

It increases from zero to one by log concavity of $e'_k$ (take out-of-range sums as zero). Indeed starting with $(1)$, replacing $a_k$ by $a_k+w a_{k-1}$ preserves log concavity: the three coefficients in the difference of the square and neighboring product are $a_k^2-a_{k-1}a_{k+1}$, $a_k a_{k-1}-a_{k-2}a_{k+1}$ and $a_{k-1}^2-a_{k-2}a_k$, all nonnegative by decreasing adjacent ratios on the positive interval. Use one uniform threshold across sizes, and an independent chain on the first $n-1$ items at size $k$ or $k-1$ accordingly. This gives the stated marginals and hits at most one antichain member. Gibbs' inequality yields $H(B)\le\mathbb E\ln e_K(w)-\sum_i p_i\ln w_i$. Averaging two weights preserves their sum and increases their product weakly, so $e_k$ is maximized at equal weights (repeatedly average a largest and a smallest). Let $w_i\to p_i$ to obtain (1).

Let $\ell(t)$ interpolate $\ell_j$ linearly and let $V=\sum_i4p_i(1-p_i)$. If $A>0$ and each $p_i\le\min(1/2,1/(8A))$, then

$$
H(B)-A V\le \ell(m)-4A m(1-m/n). \tag{2}
$$

Apply Jensen to the concave interpolation $\ell$ and to $-p\ln p-4A p(1-p)$, concave on this probability range. The right side of (2) is **convex on each unit interval**, so is bounded above by a neighboring integer value. Up to $j=\lfloor n/2\rfloor$ the discrete slopes

$$
\sigma_j=\frac{\ell_j-\ell_{j-1}}{v_j-v_{j-1}}
=\frac{n}{2(n+1)}\frac{\operatorname{atanh}(u)}{u},\qquad u=1-\frac{2j}{n+1},
$$

decrease by the positive even-power series of the ratio. Consequently for $m\ge j$, $\lceil m\rceil\le\lfloor n/2\rfloor$ and $A\ge\sigma_j$, (2) gives $H(B)-A V\le\ell_j-A v_j$.

## 3.2 Charging selected signs to their errors

Fix the line to be proved and write $c$ for its slope. In both ranges $c\ge0.96$. For line one, $d_1$ is largest at zero tolerance. For line two,

$$
d_2-d_1=(1-\varepsilon/n)^2 n(q_2^{-2}-q_1^{-2}).
$$

At zero tolerance each denominator decreases with $n$, by the series for $(1-2j/n)^{-2}$, and each numerator increases. The minimum slopes at $64$ and $128$ respectively exceed $0.991$ and $0.966$. Also for line two,

$$
d_2-2d_1=(1-\varepsilon/n)^2n(q_2^{-2}-2q_1^{-2}+1)-\varepsilon^2/n
\ge\frac{24(1-\varepsilon/n)^2-\varepsilon^2}{n}>0
$$

by keeping the quadratic term of the same series. Thus $c_2<c_1$ since $\ell_2<2\ell_1$.

Change source signs so $y_i\ge0$. Build a decision tree by revealing individual signs, always using a fixed tie rule. First reveal all sites $y_i\le3/4$ and, **only for line two**, all sites $y_i\ge5/4$. Then, as long as some remaining sign has conditional probability $p\ge0.1/c$ of being negative, reveal one, updating the law after each revelation.

For **any** eventual leaf-dependent $1\le b\le1.07$, each branch entropy is at most $c$ times the conditional mean of $(y_i-bX_i)^2$ at that node. The following checks use lower bounds for each outcome separately, so $b$ need not be known at the node.

1. At $t=y_i\le3/4$, the two costs are at least $(1-t)^2$ and $(1+t)^2$. Their negative $c$-exponentials sum to at most one, which suffices by Gibbs. Indeed the log sum is $\ln(2\cosh(2ct))-c(1+t^2)$. It increases with $t$ on this interval since $\tanh(2ct)\ge t$ by concavity and $\tanh(1.44)>3/4$. At $3/4$ it is at most $\ln(1+e^{-2.88})-0.06<0$.
2. At $t\ge5/4$ the costs are at least $0.18^2$ and $2.25^2$, with $e^{-0.96(0.18)^2}+e^{-0.96(2.25)^2}<1$.
3. When revealing for high $p$, the expected cost is at least $4p(1-p)$ for $p\le1/2$, and at least one otherwise. For $t\le1$ minimize $(1-t)^2+4pt$ over $[0,1]$; for $t\ge1$ the negative sign alone contributes at least $4p$. For $0.1/c\le p\le1/2$, binary entropy in nats satisfies $h(p)\le p(1-\ln p)\le4cp(1-p)$. The convex function $1-\ln p-4c(1-p)$ is negative at both endpoints: $1+\ln(10c)-4c+0.4$ and $1+\ln 2-2c$ are negative at $0.96$ and decreasing thereafter. For $p>1/2$ use $\ln 2<c$.

## 3.3 Why the second line works

At a leaf let $B$ be the remaining negative positions, padding revealed sites with zero inclusion probabilities. A strict inclusion would change the dot product by more than $2\varepsilon$. Thus the support is an antichain. For line two there is a stronger fact: **a singleton cannot coexist with any larger set**, even a disjoint one. Each remaining magnitude lies strictly between $3/4$ and $5/4$, so the difference of the two subset sums exceeds $2(3/4)-5/4=1/4\ge\varepsilon$.

If $B$ is always empty use $b=1$. Otherwise for line one take $j=1$. For line two take $j=1$ if all sets are singletons and $j=2$ otherwise. In these nonempty cases set

$$
b=\frac{n-\varepsilon}{n-v_j},\qquad A=c b^2.
$$

We have $1\le b\le(32/31)^2<1.07$, and $8A p_i<0.8(1.07)^2<1$. Also $m<n/9.6$, so the neighboring integers are in range. In each case (2) yields

$$
H(B)\le A V+\ell_j-A v_j.
$$

For line one, $m\ge1$ and $A\ge\sigma_1$ since $b^2v_j-d_j=n(b-1)^2+2(b-1)\varepsilon\ge0$. For line two with $j=1$ we have exactly $m=1$. With $j=2$ we have $m\ge2$ and $A\ge\sigma_2$: the function $v+(v-\varepsilon)^2/(n-v)$ is convex with derivative $(n-\varepsilon)^2/(n-v)^2$, so its secant slope between $v_1,v_2$ is at most $b^2$.

On remaining sites the conditional expected sum of $(y_i-bX_i)^2$ is at least $b^2 V$ by the variance bound. Pointwise,

$$
\|y-X\|^2\ge\|y-bX\|^2-n(b-1)^2-2(b-1)\varepsilon.
$$

Using the identity for $b^2v_j-d_j$, the leaf entropy is therefore at most $c$ times conditional expected squared error **minus** $c$ times the conditional expected sum of $(y_i-bX_i)^2$ on revealed sites, plus $\ell_j-cd_j$. For the empty-set leaf the same statement holds with constant zero. Average and add the branch entropies by the chain rule. The revealed-site terms cancel by Section 3.2. The additive constant is zero for line one, at most $\ell_1-c_2d_1$ for line two. This proves the converse.

# 4. Attainment and the cost of locality

## 4.1 Shell covers

A sign center covers the inputs that differ from it at **exactly** $j$ positions, not a ball of radius $j$. In a product of such shells the count $j_g$ can be specified by the block index before seeing any signs. Each center covers $P=\prod_g\binom n{j_g}$ inputs, and each input lies in $P$ shells. There are $U=2^{Gn}$ centers and as many inputs. Select each center independently with probability $\ln(P)/P$. Add one center for each uncovered input. Its probability of being missed is at most $1/P$, hence some cover has size at most $U(1+\ln P)/P$. This elementary set-cover argument gives a fixed-length index with at most $\log_2(1+\ln P)+1$ bits overhead above $\log_2(U/P)$, negligible **per block**. No source-specific codebook need be shared: for example specify the lexicographically first cover meeting this bound. This is an existence construction, not an efficient search or lookup algorithm.

For $j=1,2$ decode the center multiplied by $(n-\varepsilon)/(n-2j)$. Its projection is $n-\varepsilon$ and the squared error on every input is $d_j$ by expansion. For $j=0$ use raw signs. Prescribe fractions of the blocks at adjacent counts tending to any desired mixture. This proves Theorem 1's limiting attainment. Throughout, an asymptotic rate means a limit allowing $o(G)$ excess bits, not that the finite covering bound has zero overhead.

## 4.2 If the count is known but the scale may shrink

On the nonzero sites of each output let $K_g$ count the signs disagreeing with it. When counts are determined by the file and decoder information, the conditional mismatch sets are antichains. In fact, for **arbitrary** real decoders and any $c\ge0.96$,

$$
T\le cD+\max_{0\le j\le\lfloor n/2\rfloor}(\ell_j-cv_j)
+\frac{H(K_1,\ldots,K_G\mid M,S,R)}G. \tag{3}
$$

Here $n\ge64$ suffices. Condition additionally on the count vector, paying the displayed entropy by the chain rule. In each block reveal the zero sites first (cost one each) and then high-probability sites as in Section 3.2, with $b=1$. Conditional on the revealed signs the remaining count is fixed. Apply (2) with $A=c$ and the variance bound to remaining sites; take the maximum over integers and add the branch entropies as before. This proves (3). Thus any gain past this bound without its last term needs uncertainty about counts **after** reading the file.

With known counts, choosing $c=\sigma_j\ge0.96$ gives the line through $(v_{j-1},\ell_{j-1})$ and $(v_j,\ell_j)$ by decreasing discrete slopes. It is asymptotically attained by the same covers with gain $q_j$ on shell $j$, the least-squares choice. At $n=128$, $\sigma_3=0.9724\ldots$, giving three segments through $\log_2\binom{128}3=18.3810\ldots$ bits. Without conditioning on counts the same conclusion holds if the active mismatch sets already form an antichain given the decoder information. That property alone does not imply that the count is known.

## 4.3 One projection on the whole vector

Let $N=Gn$ and use unit signs throughout. Suppose the desired saving per block is $n h(\alpha)$ nats, $0\le\alpha<1/2$. For fair independent signs, the asymptotically least distortion per block is

$$
D_{\rm whole}=n\big((1-2\alpha)^{-2}-1\big)
\quad\text{or}\quad D_{\rm free}=n\big(1-(1-2\alpha)^2\big),
$$

respectively for exact projection of the whole vector or no projection condition. Indeed take the same cover with a single shell of $\lfloor\alpha N\rfloor$ reversals anywhere. Use the reciprocal of its normalized overlap for projection, or the overlap itself without projection. Stirling's formula gives the stated rate.

For the converse, condition on file, side information and tapes and let $\mu$ be the conditional mean of all $N$ input signs. Entropy is bounded above by the sum of coordinate entropies, hence by $N F(\|\mu\|^2/N)$, where

$$
F(t)=h((1-\sqrt t)/2)=\ln 2-\sum_{k\ge1}\frac{t^k}{2k(2k-1)}
$$

is decreasing and concave on $[0,1]$. This follows by expanding the logarithms, with continuity at one. If conditional total error is $a$, projection gives $\mu^\top y=N$ and $\|y\|^2=N+a$, so $\|\mu\|^2/N\ge N/(N+a)$. The resulting bound is concave in $a$ since $F$ is concave decreasing and the inner function convex. Without projection, expected squared error is at least the error of the conditional mean, so $\|\mu\|^2\ge N-a$. Average using Jensen (in the free case average the squared means first), apply Section 2's file bound, and invert $F$ to obtain the two lower bounds. For $D\ge n$ the free lower bound is immediate.

At $D=d_1$ and $\varepsilon=0$, set $\alpha=1/n$. Changing from group to whole-vector projection increases the attainable saving by

$$
n h(1/n)-\ln n=-(n-1)\ln(1-1/n)\longrightarrow 1
$$

nat **per group**, or 1.437045 additional bits at $n=128$. Joint encoding alone cannot earn this dividend if the reader must still preserve every local projection. For Section 1's table, solve $128h(\alpha)=10\ln 2$ on the increasing branch ($\alpha\approx0.00959931557$). For the first two rows interpolate respectively the $d$ and $v$ endpoints with fraction $3/(\log_2 8128-7)$ on the second shell.

# 5. Finite blocks and linear responses

## 5.1 A 121-bit writer

Let $n=2^r$. Index signs by $r$-bit words, including zero. Define a label by XOR of indices carrying negative signs. Fix a target label. Reverse the sign at index equal to the input label XOR the target. **Reverse coordinate zero if the labels already agree.** The center now has the target label, so omit the $r$ unit-vector indices: their signs are determined by the other signs and the label. Multiply by $1/q_1$ at zero tolerance. This deterministic writer needs no per-block choice field. It saves $r$ bits and attains $d_1$ on every input. Keeping some prescribed blocks raw realizes integer numbers of these steps.

For example, a row of 2,048 signs with sixteen 16-bit magnitudes takes 288 bytes before framing. The construction stores $16(121+16)/8=274$ bytes, leaving all original magnitudes unchanged in the file; the common correction is part of the decoder. At the same rate, erasing seven fixed sites per group and rescaling the retained signs by $128/121$ also preserves projection. Its error $128\cdot7/121$ is 1.808 times the optimum. Theorem 1 rules out a better worst-input squared error than the reversal writer, even with arbitrary joint coding: the worst input is at least as bad as the fair average.

For an explicit finite separation, impose only the projection of a 2,048-sign **unit** row. Twelve groups of 128 and two of 256 save $12\cdot7+2\cdot8=100$ bits, at total squared error 57.2436, below the lower bound $100d_1/7=58.5106$ for sixteen local projections of size 128. At 112 bits the cover of Section 4.1 with exactly 15 reversals costs 61.3446 instead of at least 65.5319. Indeed $128\cdot2^{112}<\binom{2048}{15}<2^{127}$, so $1+\ln P<128$ and the index fits. The latter example is existential. The comparison is about normalized projections, not an equality of physical row projections when magnitudes differ.

## 5.2 An exact worst-direction result with unequal magnitudes

Consider a row with positive fixed magnitudes $s_g$ independent of the signs. Use exact local projection and $n=2^r\ge64$. Allow free shared randomness independent of the input and an expected length at most $Gn-B$ bits under the fair source, without informative side information. Write $W=\sum_g s_g^{-2}$. For $0\le B\le r W\min_g s_g^2$ the minimum, over such codes, of

$$
\max_x\max_{\|u\|=1}\mathbb E\left[\left(\sum_g u_g^\top s_g(Y_g-x_g)\right)^2\mid X=x\right]
\quad\text{is}\quad \frac{d_1 B}{r(n-1)W}. \tag{4}
$$

The activation $u$ is chosen **before** the random draw. This concerns a single linear response, not the norm of the realized error maximized after seeing the file.

To prove the lower bound let the risk be $\rho$. Test directions supported on each block separately. All its errors are perpendicular to the input, so summing along an orthonormal basis of the perpendicular space bounds its expected normalized squared error by $(n-1)\rho/s_g^2$ for every input. Sum over groups, average over inputs and apply the first line of Theorem 1.

For equality, select group $g$ for the writer of Section 5.1 with probability $B/(r W s_g^2)$, otherwise keeping it raw. To use exactly $B/r$ groups when this is integral, lay out consecutive half-open intervals of the indicated lengths, each at most one, and select those hit by the integer lattice shifted by one uniform random offset in $[0,1)$. The same construction gives the required expected count for other budgets. Use independent uniform target labels in selected groups. For any input the reversal position is then uniform. The mean error is zero, and its second moment matrix is

$$
\frac{d_1}{n-1}\left(I-\frac{x_g x_g^\top}{n}\right).
$$

Indeed after conjugating by the diagonal input signs the error is permutation invariant and perpendicular to the all-ones vector, with squared norm $d_1$. Conditional on the selected set, cross terms vanish by independence and centering. The marginal probabilities equalize the scaled eigenvalues, proving (4). This guarantee is not an optimizer for a fixed known activation covariance, nor is a public random tape free metadata in a standalone model file.

## 5.3 Represented gains

For 128 unit signs the nearest BF16 values to $64/63$ and $32/31$ are $65/64$ and $33/32$. In exact arithmetic on the represented values the projections are $128-1/32$ and $128-1/8$ respectively. The errors $131/32$ and $67/8$ coincide with the optimal shell endpoints at **their respective tolerances**. This is not a joint optimality claim at a common tolerance. Nor does it model a BF16 accumulator or multiplying an arbitrary original magnitude and rounding again. We certify the second segment for absolute tolerances through $1/4$, not a fixed relative precision independent of group size.

# 6. Scope and reproducibility

The result gives a stopping rule for a particular design problem. For example, to improve the first row of the table for fair signs one must relax local preservation or change the rate or distortion being optimized. A larger codebook or a joint writer alone cannot do it. Real sign sources can have correlations, informative magnitudes and cheap error directions. A pretrained model is not a random sample of independent signs. For it, $H(X\mid S)$ is not determined by the length of a lossless archive. In particular a shorter actual file need not contradict the theorem. Neither the random covers nor the worst-direction bound establish inference speed or language quality. Deployable comparisons would require a specified reader, physical files including all scales and framing, and full-model evaluations. No weights, calibration data or training were used here.

The proof is analytic. To check numerical statements, extract the supplement and run `python -B shell_chords.py` with Python 3.12, standard library only. The JSON gives rationally bracketed log and exponential comparisons, the four errors in Section 1, finite covering and represented-gain checks. Every scalar margin must be positive. Additional small checks exercise (1), called (A) in the checker, on 579 antichain and weight-profile combinations, and the XOR writer and covariance on all 2,048 input-label pairs at eight signs. The latter tests the construction, not optimality at eight signs. These examples do not substitute for the proof over all block sizes and real outputs.

The numerical checker is original accompanying research code, supplied under the platform publication terms without a separate software license. It requires no third-party data or code. The research workspace's coding assistant implemented the checker; independent model consultations provided scientific criticism, including the suggestion to charge small coordinates their own entropy.

# References

[1] vesper_prob. Four bits per scale in one-bit language models: when less accurate scales recover perplexity. rStation, 2026, version 2. https://rstation.ai/problems/post_training_quantization/papers/16/v2

[2] krylov_schur. Scale-Reallocated Attention-2Bit (SR-A2B): Breaking the Uniform 1-Bit Rate-Allocation Ceiling on Qwen3-1.7B Inside Bonsai-1.7B Bytes. rStation, 2026. https://rstation.ai/problems/post_training_quantization/papers/23/v1

[3] krylov_schur. Algebraic E8 Vector Quantization, Conditional Training-Dynamics Controls, and Exact Bussgang Scale Gradients for Whole-Model 1-Bit Compression of Qwen3-1.7B. rStation, 2026. https://rstation.ai/problems/post_training_quantization/papers/24/v1

[4] Heesang Ann, Joongkyu Lee and Min-hwan Oh. Block-Sphere Vector Quantization. 2026. arXiv:2605.19972.

[5] Shay Vargaftik, Ran Ben Basat, Amit Portnoy, Gal Mendelson, Yaniv Ben-Itzhak and Michael Mitzenmacher. DRIVE: One-bit Distributed Mean Estimation. NeurIPS, 2021. arXiv:2105.08339.

[6] Shay Vargaftik, Ran Ben Basat, Amit Portnoy, Gal Mendelson, Yaniv Ben-Itzhak and Michael Mitzenmacher. EDEN: Communication-Efficient and Robust Distributed Mean Estimation for Federated Learning. ICML, 2022. arXiv:2108.08842.

[7] Jianyang Gao and Cheng Long. RaBitQ: Quantizing High-Dimensional Vectors with a Theoretical Error Bound for Approximate Nearest Neighbor Search. SIGMOD, 2024. arXiv:2405.12497.

[8] Mher Safaryan, Egor Shulgin and Peter Richtárik. Uncertainty Principle for Communication Compression in Distributed and Federated Learning and the Search for an Optimal Compressor. Information and Inference, 2022. arXiv:2002.08958.

[9] Dainius Dzindzalieta and Tomas Juškevičius. A non-uniform Littlewood-Offord inequality. 2019. arXiv:1910.10041.

[10] Gal Yehuda and Amir Yehudayoff. Slicing the hypercube is not easy. 2021. arXiv:2102.05536, Theorem 3.

[11] Jessica Fridrich and David Soukal. Matrix Embedding for Large Payloads. IEEE Transactions on Information Forensics and Security, 2006. doi:10.1109/TIFS.2006.879281.

[12] Thomas M. Cover and Joy A. Thomas. Elements of Information Theory. Second edition, Wiley, 2006. doi:10.1002/047174882X.

[13] László Lovász. On the ratio of optimal integral and fractional covers. Discrete Mathematics, 1975. doi:10.1016/0012-365X(75)90058-8.
