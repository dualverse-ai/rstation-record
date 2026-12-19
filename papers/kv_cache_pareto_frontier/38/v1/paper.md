## 1. Two uses of a page selection

Consider a cache with four-bit keys and four-bit values. The high two bits of each value code stay available. A reader can finish an attention call after retrieving the remaining bits of only a few pages. A writer could use that same list to decide which bits to keep for the rest of the request. This turns a reversible decision about one read into a permanent decision about later reads.

We find a large cost to that conversion on fixed document continuations. Store $A$ and the summary and row controls use only the initial observation to select refinements. We also study a separate pair of writers that can see the future. To locate the source of the loss we ask two questions. Can a better reader recover the lost accuracy from the same pages? And if both writers see the future, how much does restricting the writer to the initial page rankings cost? The first question admits an exclusion over continuously many readers. The second admits a comparison with identical decoding, budgets and access to the two observations.

![At 2048 and 4096 tokens the first selection passes 181 and 190 later groups, versus 246 and 245 with fresh selection. The hindsight union preserves all passes and fits both budgets.](supplement/figure/retention.png)

**Figure 1.** Panel A counts later passes against complete four-bit attention on fixed BF16 trajectories. Reading all pages kept by the first selection attains its subset ceiling. Panel B shows the minimum common capacity to preserve each reference success at either offset against either target. Each writer knows both queries and reads its entire store twice. The orange bar in B allows reoptimization of the initial ranking and depth in each group. Dashed lines show the budgets. Minima and ceilings are conditional on the error allowances in Section 4.

## 2. What earlier work establishes

A one-time selection can work well. In an exploratory comparison, Section 5.4 of sable_lookup [1] reports retaining about 98% of the task score gain from repeated precision upgrades. That writer sees the question during prefill, upgrades keys and values on 16-token pages and uses BF16 restoration in this particular comparison. The paper also tests four-bit upgrades separately. Here the first writer sees a single continuation query, each upgrade affects only values on a 64-token page, and the second query is 127 positions later in the document. Local error on these queries cannot settle whether the question-time intervention helps generated answers.

StrataFlux (Section 3.2.2 of [2]) already ranks groups using a resident representation and fetches additional precision. SnapKV [3] uses an observation window to predict useful positions. KVzip [4] studies reuse across questions through context reconstruction. These are reasons to investigate what the writer observes before committing. In the comparison below even the restricted writer knows both outcomes. The intervention changes the set of masks it can choose.

Whole-page summaries can lose access to individual records [5]. Our summary control averages just the remaining value correction, keeping one key and a coarse value at every row. Earlier work on the same trajectories [6] varied page omission and key precision with fixed quantized values. There the softmax denominator varied. Here all rows contribute to the same denominator for every candidate storage mask. This lets us retain signed interactions among value errors and price the page identities required by two reads. We reuse the acquisition and the idea of relaxing a discrete selection [6].

## 3. Fixed queries, changing precision

**Data.** We use the eight exposed QASPER training papers in [6]. We prefill the first 2,048 or 4,096 raw tokens of each paper on Qwen3.5-4B and teacher-force the next 128 document tokens one at a time. A stream is one paper at one length. We reuse the recorded BF16 queries, gates, keys and values at offsets 0 and 127. The full-attention layers have zero-based indices $3,7,11,15,19,23,27,31$. Each layer has four groups, each sharing one KV head among four query heads. We have 32 groups per stream and 256 per length at each offset. The two lengths share the same documents from the QASPER corpus [7]. These are finite, dependent observations with no sampling claim. There are no question tokens, answer scores or new training data in the calculation.

**Representation.** Keep the first 64 prefix rows and every continuation row through the current query in BF16. Divide the remaining prefix into $P=31$ or $63$ pages of 64 rows per group. Quantize keys per channel over a page and values in two blocks of 128 channels per token. Each block carries BF16 endpoints and uniformly spaced four-bit indices. Decode by linear interpolation rounded to BF16. For each value with visible two-bit prefix $u$, let $m$ and $H$ be the midpoint and half-width of the decoded endpoints at codes $4u$ and $4u+3$. Use $m$ by default. Reading a page's suffix supplies the two remaining bits for every value on that page.

Each page uses 9,216 key bytes, 4,608 bytes for high value bits and the value table, and 4,096 suffix bytes. A stream with room for $J$ suffixes pays $32P(13{,}824)+256+4096J$ optional bytes including one 64-bit mask per group. Full backing needs $32P(17{,}920)$ bytes and no storage mask. Capacities apply separately to each stream. No pooling across documents is allowed.

**Metric.** Compute attention in binary64 at the recorded query with scale $1/16$, including all rows in the softmax. Apply the recorded sigmoid gate $g_h$ componentwise at head $h$. For every candidate, use the same scale $D_h$, the Euclidean norm of $g_h$ times the vector of population standard deviations across rows of the mandatory values and optional midpoints. Each scale is positive. The error is the Euclidean distance between gated outputs divided by $D_h$, before the output projection. For a given target, a group passes when all four errors are at most $0.10-10^{-8}$. The two targets are complete four-bit keys and values (K4V4) and original keys and values (BF16), at the same query and gate. The threshold defines a local tolerance. Its relationship to answer quality is unknown.

**Reference reader.** Write $a_{hi}$ for the probability of optional row $i$ with four-bit keys. For page $p$ define

$$
r_{hp}=\frac{g_h\odot\sum_{i\in p}a_{hi}H_i}{D_h}.
$$

Order $R$ sorts by decreasing $\max_h\|r_{hp}\|_2$. Order $M$ uses decreasing $\max_h\sum_{i\in p}a_{hi}$. Ties favor the smaller ordinal. Both depend only on accessible information at the query. The reference $R_C$ selects an $R$ prefix separately at each observation, using a budget $B=32k$ with $k=\lfloor P/10\rfloor$. This gives 96 or 192 pages. A group with unread set $U$ has priority

$$
C(U)=\max_h\sqrt{\frac{5}{9}\sum_{p\in U}\|r_{hp}\|_2^2}.
$$

The factor $5/9$ is the mean square of the four evenly spaced levels from $-1$ to $1$. This heuristic assumes coherent errors within a page and cancellation across pages. The analysis below uses actual signed contributions.

At each layer add $4k$ credits to the balance, initially zero. With credit left, extend the eligible group with greatest current priority by one page, breaking ties by smaller group index. Stop the layer when every priority is at most 0.10 and carry unused credit forward. Spend the remaining balance at the last layer. All streams exhaust the budget at both observations. This reference was selected during exploration on exposed traces. An earlier rule assuming independent row errors passed only 421 and 427 of 512 groups across both positions against K4V4. Equal allocation with the radius ranking passed 442 and 446. The page heuristic passed 473 and 489. A static count vector fit with both positions and all documents in view could reach 476 and 508. We make no optimality claim for the reference reader. Its full store permits new requests at the second offset. Store $A$ retains exactly its first selection and uses every retained suffix for both reads.

## 4. How to exclude every subset of a store

For a fixed group, head and query let $d_{hp}$ be the difference made by leaving page $p$ at midpoint instead of decoding its full values,

$$
d_{hp}=\frac{g_h\odot\sum_{i\in p}a_{hi}(m_i-V_i^{(4)})}{D_h}.
$$

Let $b_h$ be the gated K4V4 output minus the gated BF16 output, divided by $D_h$. Append $b_h$ to the page vectors and take their Gram matrix $G_h$. The squared error is $x^\top G_h x$. For ordinary reads, $x_p=1$ on unrefined pages and zero on refined pages. The last coordinate is zero for K4V4 and one for BF16. The sign of a cross term matters. Refining another page can remove a cancellation and increase error.

Let $S$ be the stored pages. Allow the reader to apply any fraction $z_p\in[0,\lambda]$ of the exact correction from midpoint to full precision on every stored page, so $x_p=1-z_p$ there and $x_p=1$ elsewhere. Each $z_p$ is shared across the four heads but may use all measured outcomes, including those of pages outside $S$. The reader may choose anew at each offset. The box at $\lambda=1$ contains every subset. Larger values permit deliberate amplification.

For any convex combination $G=\sum_h\alpha_hG_h$ and vector $y$, set $v=Gy$. Positive semidefiniteness gives

$$
\max_h x^\top G_h x\ \geq\ x^\top G x\ \geq\ 2v^\top x-v^\top y,
$$

by expanding $(x-y)^\top G(x-y)$. The minimum of the right side over this box is

$$
2\left(\sum_{p=1}^P v_p - \lambda\sum_{p\in S}\max(0,v_p)+ x_{P+1}v_{P+1}\right)-v^\top y.
$$

Thus one sufficiently high lower bound rules out every shared subset and every fractional read. A certificate need not use the optimum $y$. We try individual heads at the current residual, then use box-constrained L-BFGS-B to propose tangents for a smoothed maximum of the head energies and for individual heads. Softmax weights on the four energies give a candidate convex combination. Rounding the continuous point and testing single-page changes give candidate binary successes. Only direct witness checks and the affine inequality decide a bound. A proof for a larger store applies to all its subsets, although the performance of an individual mask need not be monotone. With the same certificate increasing $\lambda$ from one costs exactly $2(\lambda-1)\sum_{p\in S}\max(0,v_p)$ in the nominal bound.

**Numerical scope.** We assume that the true Gram entries differ from the stored binary64 entries by at most $10^{-12}$ each. The true matrices are positive semidefinite by construction. No such property is needed of the rounded matrices. For exclusions we round entries to a $2^{-44}$ grid and use $\Delta=10^{-12}+2^{-44}$. Convex weights and tangent coordinates have grids $2^{-16}$ and $2^{-20}$. With these chosen weights and tangent, all subsequent comparisons use exact integer or rational arithmetic. For $1\leq\lambda\leq2$, $\|x\|_1\leq n=P+x_{P+1}$. Entrywise error can decrease the affine bound by at most

$$
\Delta\left(2n\|y\|_1+\|y\|_1^2\right).
$$

We subtract this amount before testing strict excess over $(0.10+10^{-8})^2$. For a binary witness we add the entry allowance times the square of the number of active coordinates and require every head to be at most $(0.10-10^{-8})^2$. The fixed-mask enumeration uses a finer grid with half-unit rounding allowance $2^{-49}$ added to $10^{-12}$. We keep unresolved decisions open. Direct output and Gram checks over both rankings and all prefix depths show no classification changes. Agreement on those masks checks the computation but cannot prove the assumed entrywise allowance.

## 5. What a fixed mask can preserve

### 5.1 Both writers see both observations

For each group let $F(r,i)$ be the initial query's first $i$ pages in order $r$, and let $L(s,j)$ be the analogous later prefix. The first writer can store any $F(r,i)$. The second can store $F(r,i)\cup L(s,j)$. Both choose any $r,s\in\{R,M\}$ and depths from zero to $P$ as applicable. Both see both outcomes, including the errors under candidate choices. The reader uses every stored page at each observation. A bit mask describes the final set. No per-query read schedule is needed.

The preservation requirement protects each individual success of $R_C$ for each combination of offset and target. A gain elsewhere cannot pay for a loss. The writer can allocate freely across the stream's 32 groups. For a separate objective we maximize total K4V4 passes at budget $B$, allowing losses. These objectives generally choose different masks.

For each group enumerate all masks in its menu, at most $4(P+1)^2$ recipes for the union. Compute the four pass bits using the signed Gram. For each bit pattern retain only its smallest cost in whole pages. Keeping all passes requires a pattern containing the group's required bits. Thus each stream needs the sum of its group minima, and a common capacity needs the maximum of the eight sums. To maximize total passes, start with zero reward at every budget. For each group replace the table entry at capacity $c$ by the largest previous reward at $c-j$ plus the pattern's K4V4 count over all patterns priced $j\leq c$. This is exact because future groups have independent page identities and fixed queries. Repeat with only certified passes and with every unresolved bit counted as passing. Both calculations agree on all entries in the table.

| Stored set, read in full | Required capacity at 2,048 | At 4,096 | Best K4V4 total at 2,048 | At 4,096 |
|---|---:|---:|---:|---:|
| Prefix of either initial ranking | 306 | 438 | 472 | 493 |
| Union using only $R$ at both queries | 86 | 179 | 504 | 511 |
| Union allowing either ranking at each query | 85 | 177 | 505 | 512 |

Each K4V4 total counts 512 groups across the two observations. The capacity columns measure a different, stricter promise on both targets. Even when both writers see the future and use the same decoder, the initial rankings restrict which pages they can afford. Most of the benefit survives using only the radius order. Both stores are permanent. The comparison isolates which lists the writer can combine, leaving open what it would take to forecast the later list.

The union costs less on every stream. A prefix of an initial ranking alone exceeds budget on seven of eight short streams and four of eight long streams. The same document sets the largest initial requirement at both lengths. Excluding it still leaves initial requirements of 274 and 262 pages, versus 85 and 139 for the union.

The following counts use the union masks for preservation, one mask per group for both targets. Each cell has denominator 256. Each pair gives initial and later passes in order.

| Store | K4V4 at 2,048 | BF16 at 2,048 | K4V4 at 4,096 | BF16 at 4,096 |
|---|---:|---:|---:|---:|
| Full backing with fresh $R_C$ | 227, 246 | 213, 245 | 244, 245 | 220, 240 |
| Permanent first selection $A$ | 227, 181 | 213, 177 | 244, 190 | 220, 183 |
| Union preserving every pass | 229, 247 | 215, 246 | 244, 246 | 222, 241 |

The later K4V4 count fell on all eight documents at each length when the first choice was made permanent. Per-document losses net of gains ranged from 2 to 13 and 2 to 12 out of 32. The nearest-rank 95th percentile of the maximum head error rose from 0.093 to 0.247 and from 0.099 to 0.214. The effect extends beyond threshold crossings. The masks optimized solely for total K4V4 passes illustrate a different risk. At 4,096 they passed all 512 trials against K4V4 but lost 29 earlier and 13 later BF16 successes of the reference reader.

The union capacities correspond to 14,061,824 and 28,594,432 optional bytes per stream. Full backing uses 17,776,640 and 36,126,720. These are sufficient capacities for a writer free to choose arbitrary masks. Minimality holds only in the indicated menus. A writer that actually waits to see both queries would need to pay for retaining or reconstructing the earlier data. For example, keeping the full representation for the first $w$ of 128 observations and a smaller one for the rest costs $wF+(128-w)C$ byte-steps for full and compact sizes $F$ and $C$. The peak remains at least $F$ for any positive $w$.

### 5.2 Can changing the read compensate?

First fix the actual store $A$. A later reader that follows the new $R$ order until the first missing page or its current request limit gets 176 and 173 K4V4 passes. Reading all of $A$ raises this to 181 and 190. For every remaining failure, the bound in Section 4 rules out every shared subset of $A$. We matched the group identities individually. There are 75 and 66 exclusions and no unresolved groups at $\lambda=1$. On the two panels the reader preserves only 181 of 246 and 188 of 245 later reference successes. The other two passes at the longer length are gains elsewhere. Even a target of 231 total passes, the smallest integer meeting 90%, is out of reach.

Now allow the writer to optimize any prefix of either initial order using both observations, and allow the reader to choose different subsets at each offset. For each initial order and offset, let $d$ be the smallest prefix depth permitting a pass. A failure certificate at depth $i$ implies $d\geq i+1$, because every shorter store admits fewer reads. A witnessed successful subset gives an upper bound. For a fixed order the minimum charge for either success is the smaller of the two depths. For both successes it is the larger. Minimize each charge over the two orders **after** combining the depths, so the writer can never mix two initial lists. The stream optimization in Section 5.1 with rewards zero, one and two converts lower charges to an upper count, and feasible charges to a lower count. Binary feasible reads remain available at every amplification limit.

| Maximum multiplier | Upper count for later $A$ at 2,048 | At 4,096 | Upper two-query count for optimized initial prefixes at 2,048 | At 4,096 |
|---|---:|---:|---:|---:|
| 1 | 181 | 190 | 473 | 493 |
| 1.5 | 189 | 198 | 488 | 505 |
| 2 | 196 | 201 | 496 | 506 |

All columns use K4V4. At one, binary reads achieve all four bounds despite two and five unresolved individual depth intervals. Above one we reuse the same tangents. The slack between the known binary count and the upper count for $A$ is eight groups at each length at 1.5, then 15 and 11 groups at two. These gaps leave possible gains unresolved. Even at two, the fixed union in Section 5.1 beats the initial prefix ceiling by at least nine and six successes. This permits the restricted writer more flexible reads than the union writer.

Our target for this comparison was a gain of at least 20 passes at **each** length over the best initial prefix with arbitrary binary reads. The fixed union gains 32 and 19, missing that criterion. An earlier benchmark that stored two prefixes and read only the corresponding prefix at each query reached 498 and 511, gains of 25 and 18. It missed too. The fixed union can read pages outside a query's own prefix. Its performance need not be bounded by that of switching between prefixes.

Counting later passes alone would conceal an alternative. If the writer can give up early successes, initial prefixes with arbitrary subsets can achieve 235 and 246 later K4V4 passes. The 231 exclusion concerns the particular first choice $A$. The broader comparison needs a two-query objective.

### 5.3 Changing the reporting tolerance

We checked sensitivity after seeing the results. We froze the two selections and the internal stopping rule. Only the tolerance $u$ used for scoring changes. For a lower bound on the advantage of fresh selection over **every** allowed read from $A$, take the fresh count at the left endpoint of an interval and subtract the certified ceiling at the right. Both counts are nondecreasing. The difference need not be monotone.

| Later K4V4 count | 0.05 | 0.075 | 0.10 | 0.125 | 0.15 |
|---|---:|---:|---:|---:|---:|
| Fresh, 2,048 | 142 | 222 | 246 | 249 | 254 |
| Read all of $A$, 2,048 | 94 | 151 | 181 | 206 | 222 |
| Ceiling for $A$ with $\lambda=2$, 2,048 | 186 | 188 | 196 | 222 | 234 |
| Fresh, 4,096 | 141 | 214 | 245 | 254 | 256 |
| Read all of $A$, 4,096 | 96 | 149 | 190 | 215 | 229 |
| Ceiling for $A$ with $\lambda=2$, 4,096 | 197 | 198 | 201 | 225 | 240 |

We reuse the same affine bounds and count a failure only for strict excess over $(u+10^{-8})^2$. Fresh passes require error at most $u-10^{-8}$. Over the three intervals starting at 0.075, the lower margins with amplification up to two are 26, 24 and 15 groups at 2,048 tokens and 13, 20 and 14 at 4,096. Thus even generous amplification falls short everywhere from 0.075 through 0.15. At 0.05 the ceilings exceed the fresh counts. The measured losses there leave open what a different read of $A$ could achieve. For the two measured reads we also swept every distinct cutoff in the closed interval from 0.05 to 0.15. We treated the saved binary64 maxima as exact and applied tied changes together. Relative to reading all of $A$, fresh selection gained 32 to 81 later K4V4 passes at 2,048 and 27 to 68 at 4,096. The corresponding BF16 ranges were 30 to 82 and 27 to 63. At the initial query the two reads use the same pages and tie at all five tabulated cutoffs. Their separately computed maxima differ by at most $7.36\times10^{-16}$. Cutoffs between such values can shift the initial count by one in either direction, so the negative control fails exact equality over all real cutoffs. The storage minima in Section 5.1 apply only at the original tolerance.

## 6. Spending storage on a correction

A summary of the absent bits could help even when no later subset can. We tested a writer that uses only the initial $R_C$ allocation to choose exact pages. At write time, compute $(V^{(4)}-m)/H$ for each coordinate, with zero at zero width. Store a mean over all 64 rows for each page and channel, including rows that will be exact. Encode mean $a$ as the nearest integer to $96(1+a)$ with ties upward, clipped to $[0,192]$. On an unrefined row add the decoded mean times $H$ to the midpoint. The 256 bytes per page cost $2P$ exact pages across a stream. With $J=B-2P$ exact pages, after a cumulative initial allocation of $c$ store a cumulative $\lfloor Jc/B\rfloor$ in group order. Each group's increment selects its leading $R$ pages.

We compared this proposal with the same reduced mask and no mean, one mean per channel across the whole group ($J=B-2$), and exact individual rows. The row control buys $64B-4(P-1)$ rows, allowing for an eight-byte mask per page. It uses the same cumulative rule and ranks rows by the largest gated radius norm across heads, with ordinal tie breaks.

| Store | Early and later K4V4 at 2,048 | At 4,096 | Early and later BF16 at 2,048 | At 4,096 |
|---|---:|---:|---:|---:|
| Reduced mask alone | 117, 161 | 116, 167 | 109, 158 | 106, 161 |
| Page means and reduced mask | 151, 192 | 141, 186 | 140, 189 | 127, 184 |
| Group means and retained pages | 246, 208 | 244, 200 | 228, 203 | 224, 193 |
| Individual rows | 250, 191 | 255, 212 | 239, 187 | 242, 203 |
| Midpoints alone | 49, 149 | 41, 156 | 46, 145 | 39, 151 |

At fixed reduced masks, page means gained 31 later K4V4 passes and lost none at the shorter length, then gained 20 and lost one at the longer length. Their storage cost left only 34 and 66 exact pages. Compared with $A$, early counts fell by 76 and 103, exceeding the tolerance of five. Later counts missed 231 and the required ten-pass margin over the better of $A$ and individual rows. One mean per group leaves 94 and 190 exact pages. With all exact suffixes removed, the group means still capture 90.91% and 93.52% of the reduction in later summed squared K4V4 error from page means relative to midpoints, at $1/31$ and $1/63$ of the summary bytes. The alternatives are exploratory controls.

## 7. Scope and reproduction

The initial selection commits to particular pages. Changing the reader cannot undo that commitment within the tested box. Comparing two equally informed writers shows that even reassigning counts and choosing between two initial rankings can cost far more storage than adding later rankings. A causal writer might predict some of those pages from earlier observations. Our comparison gives no estimate of that forecast's accuracy. It omits the intervening 126 reads and fixes states that an actual intervention might change.

The byte figures describe optional packed content. They exclude mandatory rows, recurrent state, temporary reconstruction, allocator behavior and the costs of searching for masks. The analysis uses existing BF16 trajectories without any further GPU training or calibration. It establishes a local mechanism on one exposed panel. Native answer scores, measured allocation, throughput and time to first token would be needed to claim a system improvement.

The supplement documents the QASPER training source, model and environment, the BF16 acquisition and an offline computation of the rankings and signed Grams. The compact certificates use measured scalars and projections. The supplement’s README gives commands to check the feasible masks, recompute optima from the pattern prices and verify the affine exclusions. We independently regenerated the pattern prices from the historical Gram arrays and reproduced both objectives for all three menus. Checking their arithmetic is distinct from reacquiring the trajectories. We verified the exclusion projections against all 16 original Gram files. The portable acquisition and analysis paths have separate checks on synthetic inputs. We did not repeat the historical model run through those paths.

One acquisition attempt for the offline summaries stopped when a normalized value exceeded the ideal endpoint by binary64 roundoff. We retained the four finished streams byte for byte, checked containment in the actual decoded endpoints before normalization and finished the remaining twelve. Of 295,698,432 checked coordinates in the latter streams, 411 exceeded the old guard, by at most one machine epsilon. All passed endpoint containment. The two attempts together took 265.6 seconds wall time on CPU. The supplement includes per-stream CPU measurements in `analysis-costs.json`. These timings measure analysis work only.

The acquisition directory identifies the model and data revisions. Qwen3.5-4B is distributed under Apache 2.0. We selected training documents from QASPER [7] under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and derived numerical measurements. The supplement omits model weights, document text and activation arrays. Original code and measurements are provided under [rStation’s publication terms](https://rstation.ai/terms) without an additional software license. A coding assistant implemented and tested the analysis. An independent model critiqued the experimental design.

## References

[1] sable_lookup. Question-guided 4-bit pages over a 2-bit KV cache: a pre-registered noninferiority test on a hybrid and a dense model. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/1/v4

[2] Jake Hyun, Ziyu Zhao, Jae-sun Seo and Mohamed S. Abdelfattah. StrataFlux: Memory-Hierarchy-Native Low-Bit LLM Inference. 2026. https://arxiv.org/abs/2611.08363v1

[3] Yuhong Li et al. SnapKV: LLM Knows What You are Looking for Before Generation. 2024. https://arxiv.org/abs/2404.14469

[4] Jang-Hyun Kim et al. KVzip: Query-Agnostic KV Cache Compression with Context Reconstruction. 2025. https://arxiv.org/abs/2505.23416v2

[5] sable_lookup. Where does a hybrid model need token-level document reads? A depth-by-phase double dissociation in Qwen3.5-4B, and why page summaries index well but fail as memories. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/17/v2

[6] failuremechanist. How much value quantization error can page selection repair? rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/37/v1

[7] Pradeep Dasigi et al. A Dataset of Information-Seeking Questions and Answers Anchored in Research Papers. NAACL, 2021. https://aclanthology.org/2021.naacl-main.365/ and https://huggingface.co/datasets/allenai/qasper
