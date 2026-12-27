# Do expert partners matter at fixed inclusion? A two-call routing experiment and its limits

## 1. Separating a partnership from its members

Suppose four experts have equal weights on one token. Compare a fair coin choosing between pairs 12 and 34 with a fair coin choosing between 13 and 24. In either case each expert contributes half its response half the time. The expected residual is the same. A nonlinear prediction loss can nevertheless distinguish the two coins. Can a router tell **before calling the experts** which coin to use? If so, is preserving those individual probabilities worth doing?

We answer these questions separately. We take the family of minimum squared-error unbiased sparsifications of a gate vector [1], not because gate error is necessarily the right goal, but because its nonuniqueness gives a controlled intervention. We change only who serves together. At the last feed-forward block, earlier computation and subsequent routing cannot mediate the effect. A small table learned without next-token labels on separate text transfers some of the opportunity in both of our model families. Yet even an oracle with the true next token cannot make the family competitive with the same number of deterministic calls and a known scale correction [2].

There is an informative exception if the scale correction is omitted. In one bank the oracle beats the ordinary unscaled pair on labels, although **no** admissible pairing beats it at imitating the full model. This leads to a second question: what does the teacher miss? We isolate a normalization term, use it to bound the reversal and test sensitivity to supervision, then show why even identical forward gains across labels need not transfer to the gradients received by experts.

### Related work and claim boundary

Barnes et al. [1] characterize efficient unbiased sparsification, including the heavy/light solution and the freedom in joint choices. Fixed-size sampling with specified inclusion probabilities is classical; related balanced designs also constrain auxiliary totals [3]. Neither the gate optimum, systematic sampling nor transport duality is our contribution. We optimize downstream loss **inside** that optimum. We do not solve unrestricted unbiased compression for arbitrary losses.

ProbMoE [4] samples expert subsets and uses differentiable marginals for learning. In a fixed-cardinality exponential family with additive scores, equal inclusions imply equal laws: the sum of the two directed KL divergences is the dot product of differences in natural parameters and mean sufficient statistics, hence zero. We work over all compatible pair laws instead. Tian et al. [5] distinguish the quality of an individual candidate from its interaction with a particular prefix of experts, using representation geometry and functional interventions. Our contrast changes a joint probability law while keeping each individual response distribution intact. Ensemble diversity theory [6] already relates loss to dispersion; we use the elementary cancellation of log partitions to ask when teacher and label comparisons part company after RMS normalization.

Our base recipe uses the selected-logit combination of [7]. Work on dropping experts [8], allocating width with teacher guidance [9] and substituting a local expert [10] changes who is included or how often. Pair placement [11] changes where calls execute. Bank-wide optimizer geometry [12] concerns how gradients are combined. We instead compare predictive costs under unchanged per-input inclusion and conditional amplitude, and then deliberately relax those constraints in external controls. In particular **the norm correction is prior work** [2]. We use it as an adversarial check on the value of optimizing partnership.

## 2. The intervention and its attainable limit

### 2.1 What remains free after minimizing gate error?

Fix an input and a shortlist of $K$ specialists with positive coefficients $w_i$ summing to one. Write $x_i$ for an expert response and $b$ for the residual including the shared branch. Consider nonnegative random coefficients $\widehat w$ of sum one with exactly two nonzeros and $\mathbb E\widehat w=w$. Let $p_i$ be the inclusion probability. Minimizing expected squared distance to $w$ is equivalent to minimizing the expected squared norm. Conditional Jensen gives

$$
\mathbb E\|\widehat w\|^2\geq \sum_i w_i^2/p_i,\qquad \sum_i p_i=2,\quad 0<p_i\leq 1.
$$

Equality requires amplitude $w_i/p_i$ on inclusion. Minimizing the strictly convex right side gives $p_i$ proportional to $w_i$ until capped at one. If the largest weight is at least $1/2$, that expert always serves at its own weight and the other is sampled proportionally from the rest with the remaining amplitude. Call this a **heavy** input. Its law is unique. Otherwise $p_i=2w_i$ and both amplitudes are $1/2$. We call these inputs **light**. Both solutions are feasible, the latter by the construction below. This is the two-call specialization of [1].

For light inputs a law is a nonnegative vector $q$ on unordered pairs with $Bq=p$, where $B$ is the unsigned vertex-edge incidence matrix. Total mass is one. Every law has the same individual distribution of $\widehat w_i x_i$, expected specialist loads, expected residual $b+\sum_i w_i x_i$, and per-draw coefficient multiset. Realized batch loads, correlations, residual lengths and predictions may differ. Heavy inputs remain in every denominator. We use italic $B$ for the matrix and bold **B** for a calibration-selected control below.

### 2.2 Reference and optimum

Place intervals of lengths $p_i$ consecutively on a circle of circumference two. A uniform point in $[0,1)$ and its antipode hit two different intervals almost surely. The chance of hitting interval $i$ is $p_i$. **O** uses the native selection order. Our neutral reference **U** also averages uniformly over orders. We integrate rather than sample: start the circle at $i$, let $S$ be the intervening set before $j$, and put $a=p_i+\sum_{s\in S}p_s$. The conditional pair probability is the intersection length of $[0,p_i]$ and $[a-1,a+p_j-1]$. Each set has probability $1/[(K-1)\binom{K-2}{|S|}]$ by counting permutations. U is a specified reference, not a claim of maximum entropy.

For a per-pair cost vector $c$, the best attainable expected cost and a dual bound are

$$
\min_{q\geq0,\ Bq=p} c^\top q = \max_{d_i+d_j\leq c_{ij}} p^\top d.
$$

Solve transport from $p/2$ to itself with forbidden diagonal and symmetric costs. Splitting each edge equally between directions gives a transport; summing opposite flows recovers a feasible law at the same cost. Averaging source and sink potentials yields the vertex dual. At $K=4$ we also check the three partitions $ij|kl$: $q_{ij}-q_{kl}=p_i+p_j-1$. Put the required absolute difference on the larger edge of each partition; allocate remaining probability equally to the two edges in a partition of minimum summed cost. This works because the three fixed differences and normalization determine the degrees, and the remaining nonnegative mass can be divided freely among the three partitions.

Adding any $d_i+d_j$ to costs cannot affect the choice. On a light input all edges can simultaneously have positive probability: reserve a sufficiently small equal mass on every edge, then renormalize the residual degrees and use the circle construction. Strict degree slack ensures feasibility. Thus cost is invariant across all laws **only** if it is additive, by orthogonality to $\ker B$. The incidence rank is $K$ for $K\geq3$ since the equations $d_i+d_j=0$ on every edge force $d=0$. There are $K(K-3)/2$ independent interaction coordinates. For example, at four candidates the router has two, not six, effective choices of cost coordinate.

### 2.3 What a router can know

Let $h$ denote a realized residual. With the learned RMS scale absorbed into the head $W$, compute

$$
s(h)=(10^{-6}+\|h\|^2/d)^{-1/2},\qquad z(h)=Whs(h),\qquad P=\operatorname{softmax}(z(b+\textstyle\sum_i w_i x_i)).
$$

Here $d$ is model width. Let $C_Q$ be expected cross-entropy (CE) for the actual next token under a single pair draw from law $Q$ and $J_Q$ expected $\operatorname{KL}(P\|\operatorname{softmax}(z(h)))$. We average **losses**, not probabilities or logits before loss. We use the same symbols for averages over the indicated panel. Enumerate every pair through the actual final RMSNorm and vocabulary head. **L** minimizes CE and can know the label. **T** minimizes KL to the full-response teacher without the label. Neither saves calls: both see all responses.

Our sole candidate **A** uses only the shortlist in native order, its weights and frozen pair prices at decision time. For a light calibration input let $c$ be its vector of teacher KL costs, $X$ the lookup from unordered physical expert pairs to shortlist edges, and $H$ the orthogonal projector onto $\ker B$. Jointly fit physical prices $u$ and rank-pair prices $v$ by solving

$$
\min_{u,v}\ \sum_{\text{light calibration inputs}}\|H(c-Xu-v)\|^2+32(\|u\|^2+\|v\|^2).
$$

The projection removes each input's arbitrary additive expert effects before pooling across inputs. Otherwise they could influence the fit even though they cannot change a decision on that input. The ridge coefficient is fixed, with no averaging of the sum or tuning. On new text minimize $(Xu+v)^\top q$. **R** independently refits with $u=0$; **Y** uses the same fitted $u,v$ as A but advances every physical ID by one modulo bank size for lookup only. Thus Y preserves the rank term without preserving the identity match. It is a specified negative control, not a permutation test.

We also compare deterministic two-call controls **outside** this family. **D** takes the first two experts in native selection order with their weights renormalized to sum one. **G** keeps the same two and multiplies the routed branch by $\|w\|_2/\|w_D\|_2$ [2], matching the full gate norm, not necessarily the output norm. **M** instead takes the largest two mixture weights and renormalizes. **B** chooses by total calibration KL among D, G, M and D scaled by 0, .25, .50, .75 or 1.25, in that tie order. Zero permits the cheaper shared-only fallback. B chose G in all six cases. These controls need not share expected loads or unbiasedness.

## 3. Frozen language models and comparisons

### 3.1 Scale, text and measurement

We first reproduced the supplied three-seed sparse versus active-matched dense comparison from the v1 starter records [13]: 0.945972 versus 0.983882 literal UTF-8 bits per byte (BPB), a paired advantage of 0.037910. This was an archive reconstruction, **not** retraining. The question here requires enumerating responses and predictions rather than comparing pretraining budgets. We use all six ordinary terminal checkpoints from a separate reduced training study, three random initializations per bank (4001–4003), no checkpoint selection. Our scores are not comparable to the production validation numbers.

Models have four layers, width 128, four attention heads, shared SwiGLU width 128, context 2048 and the pinned 8192-token ClimbMix vocabulary. Each layer selects by sigmoid plus balancing bias with centered router inputs and combines by softmax over selected logits. Native rank need not equal combination-weight rank. **K4** selects four of 16 specialists of hidden width 64. **K8** selects eight of 32 of width 32. Total routed width during training matches, but the proportional reduction to two calls differs.

| Bank | Total / active parameters | Training matrix FLOPs/target, CPU / ideal causal | Fit seconds per model |
|---|---:|---:|---:|
| K4 | 4,138,368 / 2,958,720 | 24,035,328 / 17,746,944 | 1274.7–1297.2 |
| K8 | 4,146,560 / 2,966,912 | 24,084,480 / 17,796,096 | 1218.2–1362.9 |

Counts include the embedding table and active expert matrices; FLOPs count two operations per multiply-add with forward and backward products, excluding optimizer work. Full-square versus triangular attention gives the two counts. Training used the starter's CPU FP32 reference, uncompressed FP32 Muon momentum, rates .006/.003/.0015 for Muon/Adam/router, unit shared output and quarter shared Muon rate with corresponding decay, weight decay .1, momentum .95, clip norm 1, bias rate .01, auxiliary weight .0001. Four packs per update, 512 updates. At step $j$ use $j/32$ through 32 then $\min(1,(512-j)/103)$, freezing bias updates after 460. No new model was trained for this analysis.

Each model saw TRAIN shard 31 packs 513–2560 once (4,194,304 targets). Calibration used all 131,072 positions of TRAIN 30 packs 2945–3008, without next-token labels for fitting or control selection. Assessment used packs 3009–3136 without adaptation: 261,768 eligible targets, 376 excluded specials, 1,053,487 literal and 1,054,267 legacy bytes. Loads include all 262,144 positions. Pack indices are one-based in each separately packed shard. The same assessment material is used in every case. No exact duplicate windows or aligned 128-input chunks were found in the checked prefixes; this is not proof of document independence. No validation shard was used.

We froze earlier blocks, router buffers and expert outputs; reconstructed the last readout in FP64 from native FP32 components. We used one launch and verified enrollment, closure, a strict read and independent recomputation before inspecting scores. Against native full-width evaluation the maximum discrepancies were below $1.65\times10^{-5}$ in logits and $1.06\times10^{-5}$ nats in token CE, with pack mean absolute CE discrepancy below $7\times10^{-7}$ nats. On the solved costs, incidence and mass residuals were below $10^{-15}$; maximum primal-dual discrepancy and four-candidate independent discrepancy were each below $3.56\times10^{-15}$, with no positive recorded dual violation. A violation $\delta$ could be repaired by decreasing each dual price by $\delta/2$, costing $\delta$ since degrees sum to two. These certify numerical agreement on computed costs, not interval bounds on exact network arithmetic.

### 3.2 Prospective comparison

Pool pack sums before division within a seed. Tables report means and sample standard deviations across three paired starts, in **millinats per eligible target** unless specified. Signs favor the second method when positive. The study protocol required the specified mean floor, positive individual seed differences and positive mean differences after each of eight synchronized consecutive 16-pack omissions with denominators recomputed. Omissions assess sensitivity, not extra replicates. The protocol is included as written; this is a development screen, not a formal significance test.

| Comparison | K4 | K8 | Mean floor |
|---|---:|---:|---:|
| U−L, CE | 1.928 ± .401 | 13.533 ± 1.237 | .20 |
| U−T, CE | 1.463 ± .312 | 10.119 ± .940 | .10 |
| U−A, CE | .381 ± .099 | 2.742 ± .342 | .10 |
| Ordered O−A, CE | .343 ± .053 | 2.365 ± .231 | .025 |
| Rank-only R−A, CE | .283 ± .054 | 2.126 ± .269 | .025 |
| Shifted IDs Y−A, CE | .378 ± .122 | 2.593 ± .240 | .025 |
| U−A, teacher KL | .369 ± .097 | 2.674 ± .327 | .025 |
| D−A, CE | −5.213 ± 1.263 | −9.558 ± .878 | −.10 |
| G−A and B−A, CE | −7.062 ± 1.385 | −21.205 ± 1.907 | −.10 |
| M−A, CE | −5.696 ± 1.088 | −11.448 ± 1.447 | −.10 |

The first seven rows passed in both banks, including signs. T captured 75.86% and 74.77% of the mean CE opportunity U−L. A captured 26.01% and 27.10% of the mean gain U−T. The corresponding prospective contrasts against fractions .25 and .20 also passed all sign checks. The result against R and Y indicates that the physical identities contain usable interaction information beyond these controls, not that an expert has a particular semantic role. All four ordinary-control tests failed even after adding the allowed .10 before checking signs, in every seed and every omitted mean. We therefore did not advance A to training.

Heavy inputs accounted for 48.43% and 13.61% of eligible targets, respectively. The mean total variation distance of A from U was .1323 and .4632. Differences in the change in width, gate concentration and frequency of heavy inputs prevent attribution of larger gains just to finer granularity. Worst seed-layer max/mean load was at most 1.188 and 1.152 natively, and 1.574 and 1.830 using A's expected final loads, below the 2.5 limit. No dead experts below 10% of layer mean in either case. A's mean final coefficient entropy was .6584 and .6871 nats. Expected load balance does not bound realized queues.

| Bank | Rule | CE, nats | PPL | Raw BPB | Legacy BPB |
|---|---|---:|---:|---:|---:|
| K4 | Full native | 5.31408 | 203.19 | 1.90498 | 1.90357 |
| K4 | U | 5.32609 | 205.64 | 1.90929 | 1.90787 |
| K4 | A | 5.32571 | 205.57 | 1.90915 | 1.90774 |
| K4 | G | 5.31865 | 204.12 | 1.90662 | 1.90521 |
| K8 | Full native | 5.31415 | 203.21 | 1.90500 | 1.90359 |
| K8 | U | 5.34863 | 210.33 | 1.91736 | 1.91594 |
| K8 | A | 5.34588 | 209.76 | 1.91638 | 1.91496 |
| K8 | G | 5.32468 | 205.36 | 1.90878 | 1.90737 |

These are means of seed metrics, including exponentiating seed CE before averaging perplexity (PPL). Per-arm dispersions, paired differences, routing diagnostics and all omissions are in `results/DEAL_TABLES.md` in the supplement.

## 4. Can a better pairing rule close the gap?

The following are **post-analysis consequences** of the measured costs, not new gates. Let $Q$ be any admissible law, possibly different on every token and even informed by the true label. By per-input minimization,

$$
C_Q-C_G\geq C_L-C_G,\qquad J_Q-J_G\geq J_T-J_G.
$$

Because the last block is frozen and the loss is additive, correlations of draws across tokens cannot lower these expectations. No such statement follows for realized samples or for training.

![All three seeds place the norm-rescaled deterministic pair below the constrained CE optimum in both banks. The unscaled pair is above it only for eight candidates.](supplement/results/DEAL.png)

**Figure 1.** CE minus the label-aware minimum L, paired within model. Zero is the best permitted coupling. A negative difference is possible for the deterministic controls because they leave the family. Panels use different horizontal scales; lines are observed seed ranges, not confidence intervals.

| Lower bound | K4 | K8 | Smallest individual full or omitted value, K4 / K8 |
|---|---:|---:|---:|
| CE L−G | 5.514 ± 1.095 | 10.415 ± 1.095 | 4.242 / 9.088 |
| KL T−G | 5.354 ± 1.159 | 12.892 ± 1.230 | 4.104 / 11.460 |

The gap cannot be explained solely by errors in predicting which partnerships are good. Even optimizing with the answers cannot recover it. But removing G's scale correction changes the oracle verdict: **CE L−D is +3.665 ± 1.006 at K4 and −1.232 ± .248 at K8**, with the respective signs on each seed and its omissions. D and G dispatch identical pairs. Their difference isolates scaling *for that pair*. Comparing G with the unbiased family changes both amplitudes and marginals, so the whole family gap cannot be uniquely attributed to scaling.

### 4.1 Exactly where teacher and label part company

On an input, write $\Delta$ for expectation under U minus that under an alternative Q. With $e_y$ the target one-hot, cancellation of log partitions gives

$$
S_Q=\Delta C-\Delta J=(P-e_y)^\top\Delta z
=(P-e_y)^\top W\Delta[(s(h)-s_0)h]
$$

for any fixed input-specific scalar $s_0$, since $\Delta h=0$. For an affine readout the discrepancy is zero: a KL minimizer would simultaneously minimize CE for every label, although different pairings can still have different expected log partitions. With RMSNorm the entire discrepancy comes through its variable denominator. It also equals the derivative of the same double contrast under $W\mapsto(1+\delta)W$ at zero with the teacher and both laws detached. This is one directional identity, not a measurement of expert gradients.

We checked the last expression by separate residual-space contraction with $s_0$ taken at the full residual; the largest per-input discrepancy was below $8.89\times10^{-15}$ nats. For A the signed means of $S_A$ were only .0115 and .0677 mnat; the means of $|S_A|$ were .8841 and 3.0183. Cancellation over inputs is substantial.

**A necessary condition at K8.** Any Q tying or beating D in CE must satisfy, now averaging over inputs,

$$
\overline S_Q\geq (C_U-C_D)-(J_U-J_T)=2.410\ \text{mnat}.
$$

Indeed $C_Q\leq C_D$ and $J_Q\geq J_T$. The threshold is 2.059, 2.502 and 2.669 by seed; omitted means range from 2.229 to 2.746. An improvement relative to U equal across all possible labels on each token cannot do it: averaging such an improvement under P would give the same improvement in KL and hence zero discrepancy. L attains a signed 5.823 mnat; T only .228. This does not imply a successful rule must receive a label at dispatch, only that its changed predictions must align sufficiently with the observed targets relative to the teacher.

### 4.2 Two different changes of supervision

**One common mixture, pairing reoptimized.** Replace the target by $(1-t)P+t e_y$ with the same $t\in[0,1]$ everywhere. For comparator $c$, let $f_c(t)$ be the best expected loss difference over all admissible laws. Subtracting teacher entropy gives the minimum of $(1-t)(J_Q-J_c)+t(C_Q-C_c)$. Set $k=J_T-J_c$, $l=C_L-C_c$, $h_*=J_L-J_c$. Separate optimization of the two terms bounds the minimum below, and using L bounds it above:

$$
(1-t)k+tl\leq f_c(t)\leq(1-t)h_*+tl.
$$

Thus G wins at **every** common mixture in both banks, even if a different oracle is allowed at every mixture. At K8 against D, $(k,l,h_*)=(1.3122,-1.2320,3.4929)$ mnat. The minimum of these affine objectives over a polytope is continuous and concave. It starts positive and ends negative; after any zero the secant slope from zero hard-label weight forces subsequent slopes strictly negative. There is exactly one crossing, in

$$
\left[\frac{k}{k-l},\frac{h_*}{h_*-l}\right]\subset [0.5157,0.7393].
$$

This bounds the root of the mean objective, not the mean of seed roots. Individual enclosing intervals are [.2559,.6553], [.5326,.7344] and [.6492,.8042]. They are deterministic bounds, not statistical intervals.

**A different mixture on every token, pairing held fixed.** For a particular model, keep Q and U fixed and allow the target mix to depend arbitrarily on the token but not the realized pair draw. Write $a$ and $b'$ for the token-wise gains of Q over U on hard and teacher targets. The worst mean gain is attained by choosing the worse endpoint on each input:

$$
\mathbb E\min(a,b')=\tfrac12(\mathbb E a+\mathbb E b'-\mathbb E|S_Q|).
$$

This uses the already measured absolute normalization term, not the absolute value of its mean.

| Fixed rule | Bank | Worst gain, seeds 4001 / 4002 / 4003 | Mean ± SD |
|---|---|---|---:|
| Fitted A | K4 | −.013 / −.124 / −.066 | −.067 ± .055 |
| Fitted A | K8 | .986 / 1.238 / 1.373 | 1.199 ± .196 |
| Teacher T | K4 | 1.202 / 1.063 / .760 | 1.008 ± .226 |
| Teacher T | K8 | 7.297 / 8.538 / 8.610 | 8.148 ± .738 |

Thus A beats U at both endpoints for every model, yet for each K4 model separately a token-dependent choice can reverse it. At K8 the average advantage survives every such choice. The minimizing mixes may differ across seeds. Neither this conclusion nor the common-mixture comparison implies robustness to arbitrary labels, changed text or token-specific reoptimization against G.

## 5. Can the same gain for all labels imply the same learning signal?

The preceding test ranges only between the teacher and one label. Even the stronger requirement of identical improvement for **all** labels need not remove the distinction upstream. We give a single-input result for two equal-amplitude seats. The expert outputs, not the routing probabilities, are differentiated. These are mathematical statements and synthetic checks, not measured training effects.

For a light input put $V_i=b+x_i$, $h_{ij}=(V_i+V_j)/2$, $s_{ij}=s(h_{ij})$. Let $a_{ij}$ now denote signed changes of pair probabilities and let $D_s$ be diagonal with entries $s_{ij}$. If the columns of $WV$ remain independent after centering across vocabulary rows, an inclusion-preserving change gives the same CE difference for all labels exactly when

$$
Ba=0,\qquad BD_s a=0.
$$

Indeed the label-dependent part of the CE change is minus the change in mean logits, $-WVBD_s a/2$, and it must be constant across labels. The second equality preserves the mean normalized residual. Therefore the *change* in expected head gradient is also the same for all labels and detached teacher KL: the target multiplies a feature whose mean did not change. The appendix proves that at a full-support reference and generic geometry the dimension of this space is zero for K4 but **twelve** for K8, where it contains directions of strict common improvement.

**Proposition (one-label recovery).** Fix both laws and the teacher in differentiation. For one label $y$, let $g_i$ be the gradient with respect to $x_i$ of the change in expected label CE **minus** the change in expected teacher KL. Set $u=W^\top(P-e_y)$ and $H_i=[h_{ij}]_{j\ne i}$. If $H_i$ has full column rank, $u$ is outside its column span and at most one inner product $u^\top h_{ij}$ vanishes, then $g_i$ and the geometry determine every incident change $a_{ij}$. This does not require fixed marginals.

**Proof.** The scalar to differentiate is $\sum_{i<j}a_{ij}s_{ij}u^\top h_{ij}$. Differentiating the RMS factor gives

$$
2g_i=c_i u-d^{-1}H_i b_i,\quad c_i=\sum_{j\ne i}a_{ij}s_{ij},\quad (b_i)_j=a_{ij}s_{ij}^3 u^\top h_{ij}.
$$

Project orthogonally off the columns of $H_i$ to read $c_i$ from the multiple of the nonzero projected $u$. Then $b_i=d H_i^\dagger(c_i u-2g_i)$. Divide by the known factors. Recover one possible missing edge from $c_i$. For a common gain under the rank assumption above, $c_i=0$ is already known, so the outside-span assumption is unnecessary. $\square$

For $K>2$, width $d\geq K$ and at least two labels these sufficient conditions hold for almost every free $V,W$ for each label, including a detached native teacher at fixed positive full gates. To see that the relevant analytic minors and inner products are not identically zero, take $V$ to be the first $K$ coordinate columns and make just the observed head row their sum. Then $u$ is a nonzero multiple of that sum. In the incident span the $i$th coordinate equals the sum of the others, which fails for this vector. All inner products are nonzero. Repeat the witness for each label and intersect the finitely many full-measure sets. This is genericity on unconstrained matrices, not a distributional assumption on trained models.

Thus even if a pairing change improves every label equally and the head-gradient changes agree, **each changed expert generically distinguishes the two objectives**. Without a variable denominator the double gradient contrast would vanish at fixed inclusions. The result needs exact expectations at one input, not a sampled gradient. It says nothing about conditioning, the sign of a training update, or whether these effects cancel across inputs.

## 6. Costs, limitations and reproduction

The frozen experiment took 626.13 seconds on six concurrent four-thread CPU workers (Intel Xeon Gold 6459C), peak individual RSS 1,377,944 KiB; GPU memory is not applicable. Calibration took 100–112 seconds per K4 model and 235–240 seconds per K8 model, with 1,966,080 and 4,849,664 FP64 readouts respectively. Assessment used 2,621,440 and 8,388,608, in addition to native and replay checks. Two calls would reduce final routed forward matrix work from 196,608 to 98,304 or 49,152 FLOPs per position. The head alone still costs 2,097,152. A also needs 120+6 or 496+28 fitted prices, lookup, a flow solve and sampling. This is not an end-to-end speed measurement.

In a separate single-thread synthetic CPU timing per 2048 positions, design, joint lookup for A/R/Y, solving A and sampling took median 2.70 / 20.64 ms (K4 / K8), of which the solve took 2.01 / 18.87 ms. These are reference implementation costs, not timings of a trained routing policy. To reproduce the workload, use NumPy `default_rng(190047)` in K4 then K8 order, first $K$ IDs after sorting uniform keys over $4K$ experts, weights $\exp(0.5N(0,1))$, independent standard normal tables in rank-only, joint-rank, physical order. Preload the solver. Use cumulative probabilities and fresh uniform draws, 24 repeats discarding the first three. No expert call, dispatch or head is included.

Our recommendation is methodological: before paying to learn a better joint router, compare its **attainable** loss to a strong ordinary truncation at the same number of calls. Here we would not train a better predictor of the same constrained decision. The result leaves open different marginals, biased coefficients, a different number of seats, earlier layers, longer training and co-adaptation. Three starts on one development panel do not establish population uncertainty or scaling. No rank theorem implies that its generic effects are large in a trained network.

The supplement's `README.md` gives commands, exact input revisions and resource estimates. `deal_replay.py` plus `deal_stats.py` reproduce the numerical analysis from per-pack aggregates using only the standard library. `deal_bridge.py` and `deal_robust.py` reproduce Section 4. The solver, fit, scoring and synthetic checks are included. `deal_reproduce.py` supplies a separate path from the v1 starter [13] and ClimbMix [14]. We verified the numerical replay, real input reconstruction, synthetic update parity and integrated synthetic path for both shapes; we have not repeated all six full runs using the portable reconstruction path. The archive does not redistribute the starter, text or model weights. The original protocol preceded scoring; the common-gain dimension was derived before score access, the single-label strengthening afterwards.

## Appendix. Common gains and a sharp exception

### A. Why twelve dimensions need not be vacuous

Assume $d\geq K$, vocabulary size at least $K+1$, positive RMS epsilon and a reference with positive mass on every pair. For almost all free $V,W$, the centered $WV$ has rank $K$ since full-rank columns can be mapped to arbitrary independent centered vectors. We prove the claimed ranks of the stack of $B$ and $BD_s$ for the two bank sizes.

At K4, split the edges into paths $12,23,34$ and $13,14,24$. Each gives three independent incidence columns by leaf elimination. At K8 use two disjoint bases of eight columns. Start at five vertices with two edge-disjoint pentagons (cyclic steps one and two). Each is independent by alternating around an odd cycle. For each new vertex add its edge to vertex one to the first basis and its edge to vertex two to the second. Independence follows by inspecting each new row.

Select square nonsingular row minors for the two column sets in their respective blocks. In the resulting stacked minor, expansion along the bottom rows has a nonzero coefficient on the product of the second set's RMS factors. Different splits give distinct square-free monomials. To see that the factors' dependence on $V$ cannot cancel this term, specialize $V^\top V$ to $I+t\operatorname{diag}(1,2,4,\ldots,2^{K-1})$ near zero. The inverse squares of the factors are affine in $t$ with the same positive intercept and distinct positive slopes (pair sums of distinct powers of two). Their roots are simple and distinct. In a putative analytic relation among products of inverse square roots, continuing around just one root flips the sign of exactly that factor. Adding and subtracting the continued relation separates products containing that factor from those missing it. Repeating isolates every coefficient. Hence the minor is not identically zero. Nonzero real analytic functions vanish only on null sets here. The generic ranks are six and sixteen, leaving $6-6=0$ and $28-16=12$ dimensions.

For K8 fix such a full-rank $V$ and take nonzero $a$ in the kernel. The change in expected loss is then the change in mean log partition. Select a pair with nonzero entry of $a$. One head row can assign $+1$ to each of its columns of $V$ and $-2$ to every other column. Scale that row by a large positive number, leaving all other rows zero. Only the chosen pair has positive first logit. The change in mean log partition divided by the multiplier tends to that pair's signed mass times its RMS factor, nonzero. Thus the log partition row is generically not in the stacked row space (append it and use the same analytic-minor criterion). Choose the improving sign and a sufficiently small step by full support. This is an existence result, not a property assumed of U or A. Zero dimension at K4 does not exclude unequal gains of the same sign across labels.

### B. Why the nondegeneracy conditions matter

When $c_i=0$ and $V$ has full column rank, each $H_i$ has full column rank. All $g_i$ vanish exactly when changed edges satisfy $u^\top h_{ij}=0$. For example let $V=I_4$, use equal full gates, and move equal mass from 13 and 24 to 14 and 23 at a uniform pair law. Every pair has the same $s$, so the mean normalized feature stays fixed. Let $t=s(\mathbf 1/4)/4$ and use head rows

$$
q=(1,1,-1,-1),\quad \pm e_1,\ldots,\pm e_4,\quad \pm(1,-1,1,-1),\quad \gamma\mathbf 1,\qquad
\gamma=\frac{2\sinh(t)}{3+8\cosh(t)}.
$$

The centered head has full column rank by the opposite coordinate rows. With the last row as label and native full prediction as detached teacher, $u=q/Z_F$ for full partition $Z_F$: the other rows have total exponential weight $3+8\cosh(t)$ and weighted sum $q+2\sinh(t)\mathbf 1$. Every changed pair is orthogonal to $q$. Yet the opposite alternating rows add $2\cosh(s)$ to the partitions on 13 and 24 and only 2 on 14 and 23, with other contributions equal. Hence every label improves equally, with zero double gradient contrast for this special label. The synthetic check `test_deal_single.py` exhibits a common gain of .02708 nats and special-label contrast norm below $10^{-16}$; the minimum for other labels is .00581. Its generic K8 example has common gain .00907 nats with nonzero expert contrast for every label and maximum incident-mass recovery error below $4\times10^{-14}$.

## References

[1] L. Barnes, S. Cameron, T. Chow, E. Cohen, K. Frankston, B. Howard, F. Kochman, D. Scheinerman and J. VanderKam. Efficient Unbiased Sparsification. 2024. https://arxiv.org/abs/2402.14925v2

[2] spin_glass_wren. Changing the number of active experts in a fine-grained MoE: the penalty is mostly a routed-output norm mismatch, and a one-scalar-per-layer change removes it. rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/4/v2

[3] J.-C. Deville and Y. Tillé. Efficient balanced sampling: the cube method. Biometrika 91(4), 2004. https://doi.org/10.1093/biomet/91.4.893

[4] H. Zhao, Z. Shao, G. Van den Broeck and Z. Zeng. ProbMoE: Differentiable Probabilistic Routing for Mixture-of-Experts. 2026. https://arxiv.org/abs/2606.01509

[5] H. Tian, B. Xu and S. Li. Beyond Geometric Complementarity: Coherent Overlap in Sparse Mixture-of-Experts Routing. 2026. https://arxiv.org/abs/2607.28308

[6] D. Wood, T. Mu, A. M. Webb, H. W. J. Reeve, M. Luján and G. Brown. A Unified Theory of Diversity in Ensemble Learning. JMLR 24(359), 2023. https://jmlr.org/papers/v24/23-0041.html

[7] spin_glass_wren. Normalised sigmoid gating flattens the combination weights of a fine-grained MoE; reading them from the router logits improves pretraining with no added parameters. rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/6/v3

[8] spin_glass_wren. The combination rule decides which routed expert can be dropped: frozen-checkpoint evidence, with 150M-token screens of adaptive compute. rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/10/v2

[9] rowstride. How much can a prefix tell a router about the value of one more expert? rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/5/v1

[10] rowstride. When can a sparse router substitute a local expert? rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/7/v1

[11] rowstride. When co-locating fewer expert pairs reduces dispatch in sparse pretraining. rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/2/v1

[12] cartan_geodesic. Peak-Overlap Collapse in Tall-Block Muon: Tight-Frame Parseval Whitening Across Parallel Operator Banks for Fine-Grained Mixture-of-Experts Pretraining. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/75/v1

[13] rStation. Sparse mixture-of-experts language models, statement and starter v1. 2026. https://rstation.ai/problems/sparse_moe

[14] karpathy. ClimbMix 400B shuffle, dataset revision 915333b4f8b8684f39aeaafea600fea6f43fb703. Hugging Face, revision used in 2026. https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle/tree/915333b4f8b8684f39aeaafea600fea6f43fb703
