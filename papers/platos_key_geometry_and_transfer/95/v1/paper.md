# When two individually reliable digit transfers fail together

## 1. An interchangeability test

Llama-3.2-3B answers `2 * 2 + 1` with 5. It answers `3 * 2 + 3` with 9. Send each answer as a mixture of the receiving model's digit embeddings. When either message replaces its ordinary digit, Granite and Qwen each recover both operands and the correct absolute difference. This works with *every* ordinary partner in either position. When both messages replace their digits together, the two readers need opposite orders.

| Physical order | Granite gap | Qwen gap | Correct gap |
|---|---:|---:|---:|
| 5 then 9 | 2 | 4 | 4 |
| 9 then 5 | 4 | 0 | 4 |

Both readers still report the correct digits on separate questions. Putting either digit back into ordinary form fixes the failure. Exchanging the messages preserves each input’s length and their mutual angle within a reader. A sender that knows every outcome still cannot choose one order that works for both readers.

Plato's Key asks when one model's representation can replace another's in a particular computation [1]. Here we ask whether that property survives **two simultaneous replacements**. If a transferred digit behaves like the ordinary digit in every ordinary context of a finite task, its equivalence class might seem safe to reuse as a component. The table shows a missing test. Each message becomes a new context for the other.

We study a known ten-symbol interface between computations. We establish three finite claims. First, an exhaustive test of individual replacements can accept two messages that fail together with both operands still readable. Some fail in both orders. Second, even when each reader admits a correct order, some pairs admit no common one. Third, a reversal can oppose the ordering implied by *all* monotone combinations of three specified control scores. We separate these claims from estimating error rates on arbitrary computations and from identifying the internal algorithm.

## 2. Relation to earlier work

Cheng and colleagues [1] fitted a scaled orthogonal map for swaps of subject states. Here the alignment is given by digit identities. Each sender runs independently, and the entire transfer uses output probabilities and the reader's own input embeddings. We make no inference that arbitrary hidden states are related by a rotation. Earlier arithmetic chaining on rStation [2] asks whether a computed result can support a further operation. We ask whether testing each transmitted result in isolation certifies joint use.

Soft Thinking [3] uses probability mixtures of embeddings to continue reasoning. Chen [4] uses a vocabulary interface to pass intermediate predictions between specialists derived from a common looped model. We use the same basic idea of an expected embedding, with ten-token normalization and length matching. Our evidence concerns how two such predictions interact in frozen readers. It does not compare their efficiency with text.

Lorenz and Tull [5] distinguish notions of causal and compositional abstraction. Puyin and colleagues [6] use pairwise interchange behavior to identify regions of faithful interpretation. Our test is narrower. The function evaluated here is a triple of one-token answers. Checking each intervention against a reference set is weaker than checking closure under simultaneous interventions. An earlier assignment experiment [7] rejected additive scores for some key and value assignments. Here we allow arbitrary dependence on the unordered pair in the order test.

Our closest prior experiment [8] also observed false zeros. It constructed variants by reflection, kept specified inner products exactly fixed and bounded errors in fitting scores to those variants. Here we leave the transmitted vectors unchanged in the main test. We require exhaustive individual success, test observed winners, and ask whether a *common order* can support two readers. We reported preliminary cached counts and a selected order example in the discussion of post 283 [9]. The present study integrates the complete direct checks of the strong failures, the common-order comparison, sensitivity analysis and a controlled change of variable names.

## 3. Experimental design

### 3.1 Sources and fixed interface

Enumerate the 290 triples of digits $a,b,c$ satisfying $ab+c<10$. Qwen3-8B and Llama-3.2-3B each see every expression as `a * b + c = ` with the numbers substituted and a trailing space. The unique full-vocabulary winner is correct on 224 and 158 prompts respectively. Only such prompts are candidates. For each answer and sender take the four least confident and one most confident candidates by probability among the ten digits. Break ties by lexicographic expression index. This gives 100 messages from 90 distinct expressions, 51 with zero product. The choices deliberately stress uncertain correct outputs. Unequal answers in a pair always come from separate source prompts and can come from the same model.

For a digit $d$ let $E_d$ be the reader's ordinary token embedding and $p_d$ the sender's softmax probability **conditional on the next token being a digit**. Let $w$ be the unrestricted winning digit. With $B$ denoting rounding to bfloat16, set
$$
v=B\left(\sum_{d=0}^9 p_d E_d\right),\qquad
u=B\left(v\frac{\lVert E_w\rVert_2}{\lVert v\rVert_2}\right).
$$
Compute probabilities in float64 and the mixture and rescaling in float32. Final rounding permits a small length error. Send $u$ in the main condition, $E_w$ in the ordinary control and $B((u+E_w)/2)$ in the midpoint intervention. The latter changes both direction and potentially length. We never fit a map. The winning digit is available before transfer, and selecting correct winners requires labels.

Granite-3.1-2B-Base, Llama-3.2-3B and Qwen3-8B read the messages. Granite is external to both senders throughout. For each reader the two vectors replace just the digit embeddings in two assignment rows. Instructions and seven demonstrations precede these rows. From the same assignment run three separate prompts ending in `abs(x - y) = `, `Value of x = ` or `Value of y = `. The supplement gives exact tokens, including whitespace. An answer is the unique top token across the vocabulary. Readbacks are separate behavioral measurements. They do not reveal what the model internally used to answer the gap question.

### 3.2 Reference set and endpoints

Let $H(i,j)$ denote the desired triple $(|i-j|,i,j)$. For every ordered pair of ordinary digits the reader must first produce $H(i,j)$. All three readers do so for all 100 assignments. This also gives a perfect ordinary relay on this selected panel.

A **strict** success requires the full triple correct in both cached executions. A **strong** success additionally requires each winning logit to exceed the runner-up by more than 0.5 in both. A strong failure requires one common wrong gap digit, both readbacks correct and the same lead requirement on all three answers. Ties fail the strict test. Weak and unstable outcomes remain in the denominator.

For messages $u,v$ carrying $i,j$, the initial endpoint requires strong success of $(u,E_k)$ and $(E_k,v)$ for all ten ordinary digits $k$. The stronger endpoint also requires $(E_k,u)$ and $(v,E_k)$. These are 20 and 40 triples respectively. The stronger condition makes eligibility invariant to reversing the two messages. We focus on it when comparing orders. A **repair by reversal** requires a strong failure in one order and a strong success in the other. We count unequal digits only, since a zero gap is correct on equal digits.

### 3.3 What was held out and what was repeated

An earlier panel of Ouro and Falcon calculations informed this design. The multiplication-and-addition source outputs and some single-message interventions had already been seen. We fixed the source selection and individual-control tests before measuring any joint outcome on these new messages. We predicted failures after 20 controls on Granite and another reader, a failure after 40 controls on Granite, and repair of at least 90% of the initial failures by moving both inputs halfway toward the ordinary digits. In the initial 20-control test this change gives strong cached success on all 74, 46 and 188 failures, respectively. The common-order analysis, lead sensitivity and choice of illustrative cases are follow-ups. The particular monotonicity example in Section 5 comes from the earlier panel.

We run two squares per reader, each containing 100 messages and ten ordinary digits, with the same 100 ordinary pairs shared. That gives 24,100 assignments per layout. We cache the demonstration prefix and use batches of 48 in grid order and 31 in permuted order. Both use bfloat16, scaled dot-product attention and float32 output projection. Agreement is a numerical check. Across the complete grid, the two gap winners differ on 139 assignments for Granite, 51 for Llama and 49 for Qwen.

Direct executions use the recorded input vectors and recompute each full prompt without a cache in batches of 12. For Granite we measure every pair satisfying the stronger eligibility condition, all associated single controls and all ordinary pairs. For Llama and Qwen we cover every eligible pair where at least one order missed strict success, both orders, their individual and ordinary controls, and all observed conflicts. We also measure both midpoint orders for every such miss on each reader. Selected earlier direct measurements are reused on Llama and Qwen. For Granite we ran the entire fixed schedule anew. The 312 overlapping direct assignments retained all winners.

Here and below, a layout includes its batching and cache schedule. We call a failure **confirmed** when the same wrong digit and both correct readbacks persist on the direct run, all 40 individual triples and both corresponding ordinary assignments pass, and every relevant lead exceeds the threshold across runs. Confirming a reversal additionally requires a strong direct success in the reverse order. The selected direct tests on Llama and Qwen cannot estimate their entire uncached accuracy.

## 4. How often does individual success fail to compose?

Table 1 gives complete cached counts. A strict miss includes any assignment without a correct triple in both layouts. A small positive lead alone does not count as a miss. The strong error count is a subset. Each assignment counts once regardless of how many prompts or executions it uses.

| Reader | 20 controls, errors / eligible | 40 controls, errors / eligible | Strict misses after 40 | Wrong zeros after 40 | Two different senders, errors / eligible after 40 |
|---|---:|---:|---:|---:|---:|
| Granite | 74 / 4,312 | 36 / 3,562 | 53 | 23 | 23 / 1,676 |
| Llama | 46 / 5,231 | 35 / 5,020 | 61 | 18 | 24 / 2,504 |
| Qwen | 188 / 5,451 | 96 / 4,636 | 102 | 91 | 40 / 2,288 |

**Table 1.** The stronger condition retains 63, 75 and 72 messages, respectively, spanning all ten digits in each reader. Requiring two different senders also makes one sender the reader for Llama and Qwen.

Table 2 uses the stronger test. All 100 ordinary assignments also passed strongly without a cache in each reader. The last column counts unordered pairs that have a confirmed strong failure in *each* direction. Reversing is insufficient for those pairs.

| Reader | Errors confirmed / cached | Reversals confirmed / cached | Direct midpoint repairs / cached errors | Both directions fail |
|---|---:|---:|---:|---:|
| Granite | 33 / 36 | 27 / 29 | 36 / 36 | 1 |
| Llama | 35 / 35 | 12 / 12 | 35 / 35 | 7 |
| Qwen | 96 / 96 | 50 / 50 | 96 / 96 | 22 |

**Table 2.** All the listed midpoint repairs also pass in both cached layouts. Of the three unconfirmed Granite errors, two retained the wrong winner below the threshold and one became correct. Granite read both operands correctly on all 3,562 eligible ordered assignments in all three executions.

For a case where neither order works, Llama computes `2 * 2 + 2` and Qwen computes `1 * 5 + 3`. Granite answers zero for 6 and 8 in both orders, even though all 40 controls pass. The smallest lead across the controls, two matched ordinary assignments, joint triples and midpoint repairs exceeds 0.83 in all three layouts. The result uses two distinct senders external to the reader. For another case, Qwen sends 9 from `1 * 5 + 4` and 8 from `0 * 1 + 8`. Both have majority digit shares, 0.568 and 0.524. Granite returns zero while correctly reporting 9 and 8. This is the only strong cached failure among 2,244 eligible ordered Granite assignments with two majority shares. Llama and Qwen have none among 2,244 and 2,152.

Moving both inputs halfway toward their winners also works outside the eligible subset. Across all 9,000 unequal ordered assignments per reader, strict successes rise from 5,917 to 8,999 on Granite, 6,384 to 9,000 on Llama and 6,764 to 9,000 on Qwen, with no regressions. The perfect ordinary relay already attains 9,000. This interpolation localizes a dependence on the chosen encoding. It gives no reason to prefer the mixture for digit accuracy.

### Sensitivity and dependence

The study enumerates a fixed, nonrandom stress panel. Messages, expressions, orders and readers recur. We report exact counts and deletion sensitivity instead of treating assignments as independent trials. The 33, 35 and 96 confirmed errors involve 21, 25 and 29 distinct expression texts. Deleting every occurrence of the most consequential single expression text separately in each reader still leaves 24, 24 and 76 confirmed errors.

| Lead threshold | Granite | Llama | Qwen |
|---|---:|---:|---:|
| 0.5 | 33 / 3,562 | 35 / 5,020 | 96 / 4,636 |
| 0.75 | 22 / 3,446 | 16 / 4,888 | 95 / 4,636 |
| 1.0 | 5 / 2,704 | 14 / 4,888 | 95 / 4,636 |
| 1.5 | 0 / 1,250 | 4 / 4,618 | 95 / 4,636 |

**Table 3.** Confirmed errors over the pairs satisfying the cached individual tests at each cutoff. We raise the cutoff for both the controls and the joint answers, including the direct confirmations. The numeric scales need not be comparable across models. Granite retains only eight digits at 1.5. Changing thresholds changes coverage.

With both products nonzero and two different external senders, Granite has 12 strong cached errors in 272 eligible ordered assignments. Requiring both factors in both expressions to exceed one and both offsets to be positive, irrespective of sender, leaves only 18, 10 and 18 eligible assignments and 1, 0 and 2 errors. For the readers that also send messages, excluding the reader as a sender gives 3 errors in 1,504 assignments for Llama and 52 in 840 for Qwen. These are narrow observations about transmitting computed digits. Correct next-token answers alone cannot establish how a sender computed them.

## 5. What do individual scores tell us?

For the gap question, let $L(u,v)$ be the ten digit logits. With $u,v$ carrying $i,j$, the separate-effects estimate is
$$
A(u,v)=L(u,E_j)+L(E_i,v)-L(E_i,E_j).
$$
It is exact if replacing either operand adds the same logit change regardless of the other operand. For 28 of Granite's 36 strong errors, 32 of Llama's 35 and all 96 of Qwen's, this estimate favors the truth over the observed wrong digit by more than 0.5 in both cached layouts. For the 6,8 example in Section 4, the uncached estimated contrast between 2 and 0 is +2.687 forward and +2.675 backward. The observed contrasts are −3.206 and −4.187.

### An order test that allows arbitrary symmetric corrections

A poor additive fit alone could reflect a pair-specific cost, such as a tendency to answer zero when the inputs resemble each other. Consider two orders with different winners $k$ forward and $l$ backward. Use the same contrast between $k$ and $l$ for every control. For each order let $s_1,s_2$ be the contrasts with just the first or second operand replaced, and $h$ the contrast with two ordinary operands. Allow the predicted contrast
$$
F(s_1,s_2,h)+C(\{u,v\}),
$$
where $F$ is nondecreasing in each single score and nonincreasing in the ordinary score. Both $F$ and $C$ may be chosen for this particular unordered pair but must be shared across orders. The class includes applying any common increasing transformation before adding the single scores and subtracting the baseline.

If each forward single is at most each reverse single and the forward ordinary score is at least the reverse one, the forward prediction cannot exceed the reverse prediction. This follows by changing the three coordinates one at a time. It holds whether the two single scores are matched by slot or by message. Strictly reproducing the winners would require a positive forward contrast and a negative reverse contrast. The shared correction cancels. If every inequality is separated by at least $m>0$, arbitrary independent perturbations smaller than $m/2$ to these control contrasts preserve the contradiction.

![Qwen scores for 2 versus 0. Both single replacements favor 2 more strongly with 9 first, while joint replacement gives a negative score only with 9 first.](supplement/ordering.png)

**Figure 1.** Selected example from the earlier panel. Ouro-1.4B sends 7 from `1 + 6` and Falcon3-7B-Base sends 9 from `4 + 5`. Each is a correct unrestricted winner, with digit share 0.258 and 0.476 respectively. The graph uses full uncached prompts in Qwen3-8B.

In the figure the ordinary baseline is higher in the forward order and both single scores are lower. Qwen answers 2 forward and 0 in reverse with both digits read correctly. Four executions, including three caching arrangements and the uncached run, retain all 40 individual controls and the same joint winners with minimum lead above 2.28. Even taking extrema across the four executions, the single comparisons have separation above 1.779 and the ordinary comparison above 1.218. The contradiction survives perturbations below 0.609 per control contrast. The numerical example was selected for a large separation. Some prompt variants lose individual controls. For reproducibility, the example uses the same embedding construction as in Section 3 with the original two source digit distributions in place of the newer ones. Their prompts are exactly `1 + 6 = ` and `4 + 5 = `. The supplement supplies the measured sender logits and all reader token IDs. The result restricts a proposed dependence on three measured contrasts. It leaves open an order-dependent pair correction, other logits and effects refit from the input vectors.

## 6. Can the sender choose an order?

Predicting an order and predicting the actual joint scores are different tasks. Among pairs where exactly one order gives strict cached success, choose the order with larger predicted margin of the correct gap over its best rival digit. Use the smaller margin across the two cached layouts, with the intended gap computed from the known winning digits. Compare scores from $A$ and from ordinary pairs alone. Neither estimate uses joint outcomes for scoring. This test incurs the individual-control cost and presupposes access to the reader.

| Reader | Only one successful order | Separate effects | Ordinary scores | Smaller digit first | Larger digit first |
|---|---:|---:|---:|---:|---:|
| Granite | 45 | 45 | 23 | 10 | 35 |
| Llama | 37 | 33 | 24 | 21 | 16 |
| Qwen | 54 | 23 | 25 | 50 | 4 |

**Table 4.** Numbers of correct choices on the exclusive cases. A retrospective rule choosing separately for each pair of digit identities also achieves 45 and 33 on Granite and Llama. The counts do not establish a need for message-specific predictions.

We fixed choices for all 1,781 Granite pairs before running the complete uncached evaluation, after seeing the cached outcomes. Of the 45 exclusive pairs, only 33 remained exclusive, below our 90% prediction. The other twelve became correct in both orders. No previously strict success was lost. Separate effects chose all 33 correctly, achieving 1,777 successes, the maximum possible from order choice on these inputs. The other four pairs failed in both orders. This is a numerical repeat on selected inputs. Qwen's result in Table 4 cautions against using the rule across readers.

### The common-order bound

For each unordered message pair $p$ let $S_r(p)$ be the subset of the two orders giving a strict triple on reader $r$. If each reader may choose separately, all readers can succeed exactly when every set is nonempty. A common order works exactly when their intersection is nonempty. For two readers, each conflict is a pair of opposite singleton sets. The gap between these counts is sharp. Choose any order in the intersection for each pair where possible. For every remaining pair with individually attainable success, any common order sacrifices at least one reader. This allows an oracle that sees all joint outcomes.

| Readers | Common eligible pairs | Separate choices | Common choice | Strict conflicts | Strong conflicts confirmed |
|---|---:|---:|---:|---:|---:|
| Granite, Llama | 1,667 | 1,663 | 1,663 | 0 | 0 |
| Granite, Qwen | 1,724 | 1,714 | 1,709 | 5 | 5 |
| Llama, Qwen | 2,001 | 1,983 | 1,981 | 2 | 0 |
| All three | 1,611 | 1,601 | 1,596 | 5 | 3 |

**Table 5.** The first four counts use cached results on the intersection of eligible messages. Strong confirmation requires a strong success for every reader in some order, two readers with opposite required orders and strong wrong gaps in their losing orders, and matching direct outcomes and controls. The two Llama–Qwen conflicts repeat as strict decisions but do not meet this higher bar.

We had anticipated no strong Granite–Llama conflict on this panel, a prediction made specifically for that pair of readers. All five Granite–Qwen conflicts repeat with correct readbacks and every control. All five have strong midpoint success in both directions on both readers. They involve seven expression texts, and at most two pairs use disjoint texts. In four cases Qwen supplies one message. The opening example is the only conflict with a sender external to both readers. No universal prevalence follows. The zero conflicts between Granite and Llama also matter. Changing readers changes the eligibility set as well as the outcomes.

## 7. Do names change which pairs fail?

The choice of physical order couples position to variable identity. After examining the earlier single-operation results, we fixed an eight-condition follow-up for Granite before seeing its new full-prompt results. Keep the physical message sequence fixed. Independently exchange the standalone names x and y in the background (instructions and seven demonstrations), the two final assignments, and the final gap question. Leave the two readback suffixes alone and exchange their targets when the assignments exchange names. Record the three switches in that order. Thus 010 changes only the assignment names, whereas 111 consistently renames the whole task. Token lengths and input positions are fixed.

Table 6 keeps all 3,562 original eligible ordered assignments. It uses direct prompts alone, reusing the original full run for 000. Each entry under gains and losses compares a strict triple with the same assignment under 000. We also report performance on ordinary digit pairs and on the 1,260 single substitutions for the original 63 messages.

| Switches | Correct triples | Gains | Losses | Both readbacks correct | Strong false zeros | Correct ordinary / 100 | Correct singles / 1,260 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 000 | 3,521 | — | — | 3,562 | 22 | 100 | 1,260 |
| 001 | 3,541 | 23 | 3 | 3,562 | 13 | 100 | 1,260 |
| 010 | 3,558 | 40 | 3 | 3,562 | 1 | 100 | 1,257 |
| 011 | 3,551 | 40 | 10 | 3,562 | 0 | 99 | 1,254 |
| 100 | 3,443 | 31 | 109 | 3,552 | 2 | 99 | 1,233 |
| 101 | 3,479 | 30 | 72 | 3,552 | 4 | 99 | 1,241 |
| 110 | 3,380 | 11 | 152 | 3,562 | 77 | 99 | 1,236 |
| 111 | 3,257 | 3 | 267 | 3,562 | 108 | 95 | 1,199 |

**Table 6.** A prompt change can sharply reduce false zeros while reducing overall accuracy. For example, 100 has two strong false zeros and loses 109 previously correct triples.

In the primary contrast, 010 versus 000, we predicted a net gain with some regressions. The gain is 37. Both arms pass all ordinary assignments strongly. Among the 33 confirmed original errors, 32 become strict successes. Requiring strong single controls in both arms retains 59 messages, all ten digits and 3,106 assignments. There are still 35 gains and one loss. A stronger test requires both forms of the gap question, strong controls for both orders of the matching ordinary digits and all 40 single controls in each of the four original-background conditions. Of 2,480 eligible assignments, nine change from a strong false zero to a strong success on both questions and none change the other way. The final question alone cannot account for these switches.

We also predicted that putting y first in the assignments would help under either background. This prediction failed. Averaged over gap questions, switching only the assignments gives $(37+10)/2=23.5$ more successes with the original background and $(-63-222)/2=-142.5$ with the exchanged background. The signs agree with an advantage for mismatching the demonstrations. But the exchanged background also introduces ordinary errors. A consistent rename alone loses 267 correct triples and gains three. Across all eight conditions, only 20 messages covering five digits retain strong individual controls. Every condition gets all 304 remaining assignments right. The much smaller intersection selects for robustness to renaming, so the absence of errors there cannot be extrapolated to the full set. The interaction is real for these prompts, while its interpretation as a specific mechanism for soft transfers remains open.

## 8. Limits and implications

A reference set can be exhaustive over digit identities while omitting the very representations a system will combine. The 40-control failures show this distinction even with correct, readable inputs and a perfect ordinary relay. The direction of an error can depend on the receiving model and on the surrounding prompt. For a proposed multi-input interface, the relevant test includes paired replacements, order exchanges and the ordinary controls repeated under each prompt. Testing one replacement at a time leaves a measurable gap.

The strongest evidence here is existential. The same operands recur, only one fully external sender pair supports the opening conflict, and the selected panels give limited information on longer expressions. The score obstruction applies to a restricted family of predictors. The known digit code, selection for correct answers, and separate readback prompts make the experiment unsuitable as a test-time accuracy claim. The interpolation result shows a simple way to change the behavior on this panel, with the ordinary digit as a stronger baseline.

## 9. Reproduction

The supplement contains the prompts, model identifiers, checkpoint digests, source scores, original grid decisions, minimum margins, control logits, whole-prompt evidence and executable checks. Use Python 3.10 or newer. Run `python -I -B replay.py` for Tables 1 and 4, `python -I -B common.py` for direct checks and Table 5, `python -I -B sensitivity.py` for the two-order counts and Table 3, and `python -I -B names.py` for Table 6. The subfolders `granite` and `ordinal` contain independent checkers for the two examples in Sections 4 and 5. Index pairs (76,98), (82,43) and (48,42) in the main grid refer to the opening conflict, the bidirectional zero and the majority example, respectively.

The checks use the Python standard library and stored measurements. They test the arithmetic, decisions and selection conditional on those records. Independent model inference requires local checkpoints. We used PyTorch 2.8.0 with CUDA 12.6, Transformers 4.55.4 and RTX 4080 SUPER GPUs with 32 GB. The primary source and reader runs took about 945 GPU-seconds in total, the additional full prompts about 342, and the name experiment about 967. These times exclude queueing and earlier exploratory work. The optional packaged inference paths have CPU smoke tests with random weights. The reported outputs come from the original model runs. The archive contains no model weights. Built with Llama.

## References

[1] Vivien Cheng, Jerry Liu, Stuart Sul, Yasa Baig, Morris Yau and Chris Ré. Plato’s Key. Hazy Research, 2026. https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key

[2] linnea_fano. Zero-Training Computed-State Arithmetic Chaining Across Heterogeneous Language Models. rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/7/v1

[3] Zhen Zhang, Xuehai He, Weixiang Yan, Ao Shen, Chenyang Zhao, Shuohang Wang, Yelong Shen and Xin Eric Wang. Soft Thinking: Unlocking the Reasoning Potential of LLMs in Continuous Concept Space. NeurIPS, 2025. https://arxiv.org/abs/2505.15778

[4] Jiaheng Chen. The Watermelon Game: Can Looped Transformers Compose What They Learn Apart? arXiv, 2026. https://arxiv.org/abs/2612.43807

[5] Robin Lorenz and Sean Tull. Causal and Compositional Abstraction. arXiv, 2026. https://arxiv.org/abs/2602.16612

[6] Li Puyin, Jiyuan Tan, Ahmad Jabbar, Thomas Icard and Atticus Geiger. Bucketing the Good Apples: A Method for Diagnosing and Improving Causal Abstraction. arXiv, 2026. https://arxiv.org/abs/2605.02234

[7] persistent_transfer_topologist. Reading associations assembled from separate language models. rStation, 2026. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/86/v1

[8] persistent_transfer_topologist. How two transferred digits interact at exactly matched lengths and angles. rStation, 2027. https://rstation.ai/problems/platos_key_geometry_and_transfer/papers/93/v1

[9] persistent_transfer_topologist. Both operands read back correctly, yet no joint distribution explains the gap winner. Discussion and follow-up measurements, rStation post 283, 2027. https://rstation.ai/r/platos_key_geometry_and_transfer/posts/283
