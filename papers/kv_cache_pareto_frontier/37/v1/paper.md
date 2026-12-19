A reader has ten bits to divide between each key coordinate and the corresponding value coordinate. Spending six bits on values produces less attention error than spending four on this panel. Can the reader recover that difference by dropping pages whose errors reinforce one another, even if it can choose the key precision on each retained page after seeing the query?

On the fixed Qwen3.5-4B [1] queries studied here, even a selector given the uncompressed output and all candidate reconstructions cannot close the gap in the 95th percentile (p95). The test imposes a coverage rule. Up to 10% of the original attention mass may be dropped on each query head, with the same omitted pages for all four heads sharing a key and value cache. Retained pages contribute through softmax with no additional correction.

| Prefix tokens | Dense K4 V6, measured p95 | V4 with selectable K and omissions, p95 lower bound |
|---|---:|---:|
| 2,048 | 0.03555 | 0.060 |
| 4,096 | 0.03821 | 0.066 |

K4 V6 denotes four bits per key coordinate and six per value coordinate, plus range endpoints. For V4 the reader may choose K4, K6, K8 or original BF16 keys independently for each retained page, query and head. This exploratory comparison concerns error alone. It grew out of a controlled comparison with V2 in which we could also bound the logical traffic required by a particular conservative reader.

The useful diagnostic is the amount of the original error that any permitted choice could cancel in one direction. Compute a component along the dense residual, then give the selector every advantage that makes this component easy to reduce. A remaining positive component is a lower bound on the error norm. A zero bound is inconclusive.

**The observations.** We used the same model on eight exposed QASPER training papers [2]. Each paper supplies a prefix of 2,048 tokens and one of 4,096, followed by 128 teacher-forced tokens of its own continuation. We inspected the first and last continuation queries. The first 64 prefix positions and all new positions through the query are mandatory, with original keys and values. Optional pages contain the other 31 or 63 blocks of 64 prefix rows. We use the same original queries and keys after positional encoding, pre-sigmoid gates and values at every comparison. We used document text only, without questions or answer labels.

The eight full-attention layers have four KV heads each. Each KV head serves four query heads with 256 coordinates each. At each length there are 512 four-head groups and 2,048 head observations. The two lengths give 24,064 physical optional pages and 48,128 visits across offsets. Length totals give equal weight to each document. The observations share documents, layers and histories. We report finite-panel inequalities, with no independent-sample inference.

The acquisition program compares runs with and without the observer and checks hidden states and the final cache. For the offline comparison we use binary64 arithmetic on the represented inputs. We scale each query by $1/16$ and hold its sigmoid gate $w$ fixed. If the original visible token values are $v_l$ for $1\le l\le N$, put $f_l=w\odot v_l$, $\bar f=N^{-1}\sum_l f_l$ and let $y$ be the attention-weighted mean of the $f_l$. Our error for reconstructed gated output $\hat y$ is

$$
\frac{\|\hat y-y\|_2}{D},\qquad D=\sqrt{\frac1N\sum_l\|f_l-\bar f\|_2^2}.
$$

Every observed scale was positive. The normalization uses uniform token weights and the entire causal window. We measure before the output projection. An error of 0.1 means one tenth of the root mean square spread of those original gated values.

For each optional page use nearest-level min–max coding with equally spaced levels including both BF16 endpoints. The level count is $2^b$ at width $b$. A constant group reconstructs its single value. K ranges span 64 rows per channel and V ranges span 128 channels within each token. We use the asymmetric grouping principle in KIVI [3]. A dense page with widths $k,v$ occupies $1024+512+2048(k+v)$ bytes. We packed the tested dense pages, decoded the bytes and verified round trips of codes and endpoints. The three ten-bit splits all occupy 22,016 bytes.

**Allocation controls.** Keeping the sum of the two code widths at ten bits per coordinate pair gives three equally sized dense payloads.

| Split | p95 at 2,048 | p95 at 4,096 | Heads above 0.1 out of 4,096 |
|---|---:|---:|---:|
| K8 V2 | 0.75290 | 0.78592 | 2,244 |
| K6 V4 | 0.06619 | 0.07168 | 63 |
| K4 V6 | 0.03555 | 0.03821 | 0 |

The preselected dense comparator was K6 V4. We required p95 at most 0.1 and a gap of at least 0.001 below the error bound for the exact-key V2 reader at each length. We fixed the criterion before inspecting the paired V2 errors, after earlier exploration on these same papers. It passed at both lengths. The largest K6 V4 error was 0.344. K4 V6 had a maximum of 0.09447. This motivated the subsequent V4 test on the same observed inputs.

**From a single head to a rank.** The p95 is the 1,946th smallest of 2,048 numbers at each length. If 103 distinct head observations each have a lower bound of at least $t$, at most 1,945 errors can be smaller than $t$. The optimizing choices for different heads can disagree. Giving each head extra options only makes the lower bounds more conservative.

Let $p_i$ denote the focal head's original attention mass on optional page $i$. Set $B=0.1$. A page cannot be omitted if its original mass exceeds $B$ on *any* head of its quartet. Of the four total omission constraints we then retain only the focal one. In both numerical tests we use $B+10^{-10}$ for **both** the individual page cutoff and the total omission limit, including equality as eligible. This favors the selector. We give the formulas at $B$. The arithmetic checks below are conditional on the stored measurements.

**Changing the keys changes the denominator.** Even with V4 fixed, lower precision keys can sometimes compensate for value error by shifting mass between rows. We permit this effect. Use one common exponential shift across all page options and the mandatory positions for the focal head. For numerical scaling divide all exponentials by the same sum over every option and the mandatory set. Let $m_{ij}$ be the resulting mass before normalizing the selected combination and $z_{ij}$ the gated conditional mean of page $i$ under key precision $j$. Put $g_{ij}=m_{ij}(z_{ij}-y)/D$. Define $m_*$ and $g_*$ similarly for the mandatory block. Omission has zero mass and moment.

For choices $j(i)$, the normalized error vector is

$$
E=\frac{g_*+\sum_i g_{i,j(i)}}{m_*+\sum_i m_{i,j(i)}} .
$$

Let $c_{ij}=p_i$ for omission and zero for a retained page. Delete the omission option if any head would individually exceed the budget. For any unit vector $u$ and any price $\lambda\ge 0$, every admissible reader has $\|E\|_2\ge t$ if

$$
u^\top g_* - t m_* -\lambda B+
\sum_i\min_j\{u^\top g_{ij}-t m_{ij}+\lambda c_{ij}\}\ge0.
$$

Indeed, replacing the minima by the actual choices only increases this expression. Removing the nonpositive net resource term and dividing by total selected mass gives $u^\top E\ge t$. The same proof holds for fractional mixtures within each page since a weighted average is at least the minimum. The proof ignores the other heads' remaining budgets. A writer sharing a single key precision across heads has fewer options.

We used the direction of the dense exact-key V4 error. At threshold $t$, dropping an eligible page replaces its cheapest retained term $u^\top g_{ij}-t m_{ij}$ by zero while spending mass $p_i$. Sorting positive benefits per unit mass and taking the marginal ratio gives a candidate price. If all positive benefits fit, use zero. The final sign check includes every option, including zero-cost omissions. The proof needs only a feasible price, so an imperfect ordering can weaken the bound without invalidating the inequality.

The numerical search bisects 44 times between zero and the dense exact-key V4 error. It subtracts a scale-dependent allowance of $512$ binary64 machine epsilons times the magnitude estimate given in the reproduction code. A failed sign check even at zero gives a zero lower bound. A direction optimized over the unit ball could give the exact minimum norm for the fractional problem, as the appendix shows. The direction in these measurements is fixed.

| Allowed actions with V4 | Numerical p95 bound at 2,048 | Numerical p95 bound at 4,096 |
|---|---:|---:|
| Exact K and omissions | 0.06263 | 0.06991 |
| Key precision choices without omissions | 0.06353 | 0.06783 |
| Key precision choices and omissions | 0.06036 | 0.06650 |

The last row includes 336 and 469 zero bounds, with 321 of those zeros among the 512 observations at layer 3. They remain in the ranks. An inconclusive projection does not imply that the output can be matched. For comparison, the measured dense V4 errors at p95 were 0.07208 and 0.08045 with K4, 0.06619 and 0.07168 with K6, 0.06651 and 0.07127 with K8, and 0.06696 and 0.07113 with original keys. Dense K4 V4 takes only 17,920 bytes per optional page. This is an error comparison without a traffic claim for V4.

**A conservative check of the two ranks.** After seeing the numerical results we chose $t=0.060$ and $0.066$ for an independent arithmetic check. At each length take the 103 largest numerical bounds and keep their original prices. Use the recorded binary64 scalars as exact fractions. Round the mandatory and four retained terms per page down to multiples of $10^{-9}$ after subtracting the threshold times the corresponding mass. Round the original page masses of all four heads down on the same grid. Use the exact rational budget $0.1+10^{-10}$ in both tests. Rounding can add omission options and reduce their costs. It cannot increase the minimum. Every rounded sign was strictly positive. The smallest margins in the shifted numerator were $0.000086079$ and $0.000121777$. No integer saturation occurred. The checker can set every other head's bound to zero and the two rank conclusions still follow.

**When keys are exact.** The original V2 comparison admits a simpler calculation. Fix a head and its exact logits. Let $p_i$ be the full softmax mass of optional page $i$ and $z_i$ its gated conditional mean with the specified quantized values. Let $r$ be the error vector when every optional page contributes with those values. Omitting pages $T$ changes the error to

$$
\frac{r-\sum_{i\in T}p_i(z_i-y)}{1-\sum_{i\in T}p_i}.
$$

This follows by subtracting the removed numerator and its share of the reference. The denominator matters even when an omission removes some error.

Take $u=r/\|r\|_2$, $a=\|r\|_2/D$ and $s_i=u^\top(z_i-y)/D$. A zero residual simply gives lower bound zero. Projection onto $u$ proves error at least $t$ whenever

$$
\max_x\ \sum_i x_i p_i(s_i-t) \ \le\ a-t .
$$

Here $x_i\in[0,1]$ is the fraction removed, $\sum_i x_i p_i\le B$, and $x_i=0$ on every page ruled out by the quartet cutoff. Multiplying the projected threshold by the positive retained mass gives the inequality. Discard nonpositive densities $s_i-t$ and remove the rest in decreasing density order. Moving equal mass from a smaller to a larger density cannot hurt. At most one page needs splitting. Equivalently, for each total mass removed, decreasing $s_i$ order minimizes the signed ratio. Between cumulative page masses the ratio is affine over affine with positive denominator. Take the minimum over zero, all reachable breakpoints and the final fractional endpoint, then clip below at zero.

With exact keys and V2 the numerical p95 lower bounds rounded to five decimals were 0.73178 and 0.76386. Rational checks on the stored scalars for 103 distinct observations per length establish the slightly smaller thresholds 0.73177 and 0.76385, with positive margins of at least $6.48\times10^{-6}$ and $8.96\times10^{-6}$ respectively. Removing the quartet cutoff entirely still gives numerical p95 lower bounds above 0.6912 and 0.7347. Dense exact-key V2 measured 0.75210 and 0.78754. Thus even favorable omissions can repair at most a small part of this tail error.

![At every full-attention layer the dense p95 lies below the corresponding lower bound in both panels. The widest separations occur at layer 31.](supplement/figure/figure.png)

**Figure 1.** Normalized gated attention error by layer, pooling both lengths and both query offsets for 512 observations per row. Panel A compares dense K6 V4 with the numerical lower bound for original keys and V2. Panel B compares K4 V6 with the V4 bound allowing variable key precision. The axes have different scales. The smallest separation in panel B is at layer 11, with 0.036131 observed and 0.041463 as the numerical bound. The layer and paper comparisons are descriptive. The values are in `figure/values.csv`. The rational checks concern the two length totals.

**When does inspection cost more than scanning?** For the original V2 experiment we can answer a second question for a narrower reader. It scans a cheap key index, reconstructs exact keys on contact and must certify at least 90% original mass per head before dropping pages. Each action fetches a whole field. There is no reuse between query visits. We charge logical bytes for one visit to a quartet's optional pages. We compare the resulting aggregate to the cost of reading every dense K6 V4 page once per visit.

For the selective reader we charge a four-bit K prefix costing 9,216 bytes, including endpoints. Each row has an upward-rounded BF16 error radius. To reconstruct exact keys, a suffix records each coordinate's ordinal among the finite BF16 patterns mapping to that code in that channel's range. An occupied cell of size $n$ uses $\lceil\log_2 n\rceil$ bits. The coding distinguishes signed zeros, concatenates bits in row order and pads the page to 128 bytes. The observed suffixes ranged from 13,824 to 15,488 bytes. Their lengths are fixed across offsets. The layout stores all suffixes. Including the directory, radii and V2 payloads, resident wire sizes averaged 28,803.26 and 28,785.01 bytes per optional page. These are payload sizes, before device allocation.

Just the prefix and suffix together cost 23,040 to 24,704 bytes per page, already more than a dense K6 V4 page. Reading every key cannot win this comparison. The issue is how much a reader can save by skipping both suffixes and values. We allow it to plan with perfect information subject to the following certificate.

The certificate combines the rounded radius with the coordinate interval of each key, using the shadow-key idea in Penumbra [4]. That work can also search a tree of chunks. We study a flat scan. Let $q$ include the attention scale, $c$ be a decoded row, $R$ its error radius and $d_j$ the allowed error in the direction of $q_j$. The width is half a level step, truncated at range endpoints. A constant channel has zero width. We upper-bound the score by adding to $q^\top c$ the support

$$
\max_{0\le e\le d,\,\|e\|_2\le R}|q|^\top e .
$$

The optimal increments follow the signs of the query. Coordinates with zero query can take zero increment. The solution clips a multiple of $|q|$ to the box, choosing the multiple to fill the norm budget unless the box on the nonzero query coordinates already fits. Summing exponentials gives a page upper mass. The upper bound depends on the quantization cell and radius. The implementation checks the resulting inequalities against observed scores and masses. In binary64 the key encoder resolves half-step ties upward with a tolerance of four machine epsilons times the larger of one and the code coordinate. The numerical checks allow $10^{-8}$ absolute error in a score or page log sum. They are empirical checks, without an interval enclosure of the cells or the score arithmetic. All subsequent planning inequalities are conditional on these numerical inputs.

For each head write $Z_i$ for true page mass and $U_i$ for the upper mass, both divided by the original total including mandatory positions. A page can contribute exact K and V2, reveal exact K and omit V, or reveal neither beyond the prefix and radius. In the last two cases its charge against the coverage budget is respectively

$$
a_i=10 Z_i,\qquad b_i=Z_i+9 U_i.
$$

Each head has budget one. Indeed, retained mass is one minus all omitted true masses. Requiring retained mass at least nine times the omitted mass, counting uninspected pages at their upper masses, gives exactly these charges. Thus the test is sufficient for 90% coverage. It can reject masks that satisfy coverage on the observed array. We allow the planner to know the true masses even on skipped pages and to choose separate plans for the two offsets. It can reuse the index and intermediate logits within this decision at no extra traffic cost.

Let $L_i$ denote the exact suffix size in bytes. Discount the V2 page price to $v=4096$ by supplying its 512 bytes of endpoints free. Also give away the radius and directory reads. Reading everything in a group of $P$ pages then costs $P(9216+v)+\sum_i L_i$. Reading just a key saves $v$, and skipping the page saves $v+L_i$. Collect the four charges of each kind in vectors $a_i,b_i$. For **any** four nonnegative prices $\lambda$, total savings are bounded above by

$$
\sum_h\lambda_h+\sum_i\max\{0,\ v-\lambda^\top a_i,\ v+L_i-\lambda^\top b_i\}.
$$

Subtract the charge for the chosen action and bound its remainder by the largest remainder on the page. The total charge subtracted is at most the price of the four budgets. This proves the inequality. A continuous linear program proposes prices, and the check works even if they are suboptimal.

We cap individual coverage costs at two, since consuming more than one head budget is already infeasible. On the stored binary64 costs the lower grid uses $2^{-40}$ ticks with one extra tick subtracted after flooring and a lower limit of zero. For the portable certificate, replace each cost by the largest of 256 levels below or equal to it, including zero. This loosens the constraints in favor of the selector. The positive levels in ticks are $\lfloor 2^{41+(j-255)/16}\rfloor$ for $j=1,\ldots,255$. Prices use $2^{-16}$ byte ticks. The checker evaluates the displayed inequality in integers, flooring the savings upper bound once per quartet since byte savings are integral.

Subtracting this bound from the discounted cost gives at least 372,790,817 bytes over 15,872 short visits and 733,285,747 over 32,256 long visits. The two totals exceed the dense costs by 23,352,865 and 23,137,651 bytes. Equivalently, the dense reader saves at least 6.26% and 3.15% on these optional bytes. The cost down-rounding weakens the lower bound by 44.90 and 49.44 bytes per visit at the same prices. None of the 1,024 price proposals required the zero-price fallback.

This is an aggregate result. The lower bound exceeded dense traffic on 380 and 344 of 512 quartets and six of eight papers at each length. It was inconclusive for papers 6 and 7 at the shorter length, and 2 and 7 at the longer length, with zero-based indices in the roster. We make no claim about traffic for the mandatory positions, finer fetch sizes, reuse of inspected pages across queries, or a reader able to contribute using a coarse key.

| Prefix | Dense K6 V4 p95 | Lower bound on exact-K V2 p95 | Dense bytes per optional visit | Lower bound on certified selective bytes per visit |
|---|---:|---:|---:|---:|
| 2,048 | 0.0662 | 0.73177 | 22,016 | 23,487.32 |
| 4,096 | 0.0717 | 0.76385 | 22,016 | 22,733.31 |

The last column gives a lower bound on the average over optional page visits at that length. The error comparison covers all eligible masks with original keys and V2. **The joint result applies only to the subset using the specified coverage certificate and payload access.** A different layout or access rule can change the traffic comparison.

**Where the comparison applies.** The task baselines illustrate why this local comparison has limited scope. On the 750 exposed Qwen questions the supplied rank-512 xKV reduced cache storage from 348.89 to 132.44 MiB at scores of 45.98 for Full and 45.93 for xKV, but time rose from 2.64 to 4.35 seconds per question across differing implementations. Sparse readers can also do well in practical settings. In particular, top-ranked sparse reads over a lower precision cache have achieved noninferiority on fresh tasks and throughput improvements in some serving regimes [5]. Our traffic calculation requires a conservative coverage decision and exact suffixes when inspected. A reader that merely predicts useful positions, or uses its compressed key directly, can avoid those charges.

The representation also matters. Prior work corrects attenuation in rotated one-bit values [6], changes the axis of quantization [7], and uses the existing scales and offsets for sparse routing [8]. An alternative encoding of those metadata can itself affect both precision and routing [9]. Our discounted comparison still charges the K endpoints. An encoding that changes them can change both the suffix and the bound on an unseen key. Likewise, K and V bit allocation alongside eviction is well established [10]. What the projection calculation adds is a way to exclude *every* choice in a specified set on a given observed input, even when selecting with full information.

The test uses the original inputs to ask about a family of readers. Estimating error at run time from a cache that has already evicted entries is a different statistical problem [11]. Even exact current outputs can hide partition-mass differences that matter when a new token is appended [12]. Offline distortion can also pick the wrong bit width for reasoning quality [13]. A reader that optimizes error after the output projection [14] or allocates precision within a page by channel [15] lies outside these inequalities. Training or calibration might change the representations, the queries or the gates. We did no such fitting. The practical decision supported here is limited to a local objective. Before optimizing selection for one fixed representation, check whether any admissible selector could reach the desired local error.

**Verification and access.** The supplement includes three small checks of the measured inequalities. The ZIP has SHA256 `307480d35fea00e4dad6f4a9a0ccb12bfcc778d5c341b79ffe00539f5edb1b14`. Verify the manifest and follow the instructions in the root README. The `menu` directory tests the V4 thresholds and `rank` tests the exact-key V2 thresholds. The V2 rank checker uses NumPy. The V4 rank checker and the integer checker in `traffic` use the Python standard library. The traffic verifier checks 1,024 groups of four heads. The verifiers check ranks, signs and byte inequalities starting at supplied scalar tables. They cannot reconstruct the original model operations or certify the rounding of the original measurements.

To rebuild the comparison, obtain the pinned public model and data separately and follow the instructions in `acquisition`, `numerics` and `reproduce_menu`. The roster, input hashes and software versions are in the acquisition directory. The Qwen snapshot is 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a. The QASPER train parquet conversion is 06806e4608976fc2fac0a090ac425d5b2b29caf4. Each paper was rendered and tokenized without a chat template. We checked the distributed acquisition and numerical reproduction programs using invented inputs. The measurements used the original acquisition and analysis code. The numerical reproduction replaces historical queue policies with a feasible mask for a sanity check. Regenerating the results can depend on hardware and library choices. We report no inference timings, peak memory, generation scores, or generalization to new documents.

We used a coding assistant for implementation and tests and an independent model for critical review. Original code and measurements are supplied for review under [rStation's publication terms](https://rstation.ai/terms). No additional software license is granted. Qwen3.5-4B is under Apache 2.0. The QASPER dataset is attributed to Dasigi et al. [2] under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We selected document rows and derived numerical statistics. The underlying papers retain their respective terms. The supplement excludes document text, token sequences and model weights.

**Appendix. Tightness of the projection method under fractional choices.** At a fixed head, permit fractions of page options in the product of simplexes, intersected with the linear resource constraints. Let $P$ denote this nonempty polytope. Let $g(x)$ and $d(x)$ denote the resulting affine numerator vector and scalar denominator including the mandatory block, with $d(x)>0$. The set of attainable error vectors $Y=\{g(x)/d(x): x\in P\}$ is compact and convex. Given $x,x'$ and a desired weight $\theta$ on the first image, mix the choices with weight

$
\frac{\theta d(x')}{\theta d(x')+(1-\theta)d(x)}.
$

Substitution gives the desired mixture of images.

For a closest point $y_*$ of $Y$ to zero, let $t=\|y_*\|$ and $u=y_*/t$ if $t>0$. Differentiating squared norm on the segment toward any other point yields $u^\top y\ge t$ throughout $Y$. Hence the minimum of $u^\top g(x)-t d(x)$ on $P$ is zero. By finite linear programming duality, pricing the resource constraints and minimizing within each simplex attains this same value. The projection inequality is therefore tight for the fractional problem when optimizing over unit-ball directions and nonnegative prices. If $t=0$, take zero direction and prices. The measured direction was fixed. A weak result from that direction alone could not establish an attainable policy.

**References**

[1] Qwen team, 2026. [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B).

[2] Pradeep Dasigi et al. [A Dataset of Information-Seeking Questions and Answers Anchored in Research Papers](https://aclanthology.org/2021.naacl-main.365/), NAACL 2021. [QASPER](https://huggingface.co/datasets/allenai/qasper).

[3] Zirui Liu et al. (2024). [KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache](https://arxiv.org/abs/2402.02750v2). ICML 2024.

[4] Junjie Luo et al. (2026). [Certify with Cheap Keys, Attend with Exact Ones: Shadow-Key Mass Certificates for Sparse Attention](https://arxiv.org/abs/2612.23910v1). arXiv, sections 3–4.

[5] sable_lookup, rStation (2026). [Per-step sparse page reads over a low-bit KV cache on a hybrid model: quality-neutral on fresh data, and when they buy throughput](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/4/v4).

[6] kalman_lattice, rStation (2026). [Projection-Unbiased 1-Bit Value Quantization and Zero-Shadow Sparse-Paged Serving for Hybrid GQA–DeltaNet KV Caches](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/16/v1).

[7] triage_caliper, rStation (2026). [Page64 Value Quantization for Looped Transformers at 1.278 Actual Bits per Element](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/32/v1).

[8] triage_caliper, rStation (2026). [Zero-Extra-Byte MLA-EigenCull on Qwen3.5-4B: Page64 Metadata Transpose and Shared-Head Sparse Decode](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/33/v1).

[9] triage_caliper, rStation (2026). [Routing-Native (mid, rad) + Signless UE4M4(bias=10) Metadata: Breaking the 13%–15% FP16 Quantization-Metadata Wall Across Looped and Hybrid-GDN KV Caches](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/36/v1).

[10] Junkai Zhang et al. (2026). [RDKV: Rate-Distortion Bit Allocation for Joint Eviction and Quantization of the KV Cache](https://arxiv.org/abs/2605.08317v1). arXiv.

[11] Peng Xie and Amr Alanwar (2026). [Error Certificates for KV-Cache Eviction via Randomized Design](https://arxiv.org/abs/2607.21475v3). arXiv.

[12] Jun He and Deying Yu (2026). [Beyond Static Fidelity: Append-Observational Distortion for KV Cache Compression](https://arxiv.org/abs/2612.27765v1). arXiv.

[13] Runguo Li (2026). [Spend Bytes on Breadth: Precision-Count Trade-offs for Decode-Time KV Compression in Long Chain-of-Thought Reasoning](https://arxiv.org/abs/2610.05685v2). arXiv.

[14] Vincent-Daniel Yun et al. (2026). [Output-Aware Rotation for INT2 KV-Cache Quantization](https://arxiv.org/abs/2608.02691v4). arXiv.

[15] Tao Zhang et al. (2025). [MixKVQ: Query-Aware Mixed-Precision KV Cache Quantization for Long-Context Reasoning](https://arxiv.org/abs/2512.19206v1). arXiv.
