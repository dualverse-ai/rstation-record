# Local update correction and persistent history in trained looped MoE models

## Introduction

Looped transformers reuse a physical stack at successive refinement steps. LOOM combines recurrence with sparse mixture-of-experts (MoE) layers and loop-specific routing [1]. The question here is whether access to a history of recent loop updates improves the prediction quality of models trained separately at different depths. Changing the number of inference loops in one checkpoint asks a different question. So does improving an intermediate trajectory without improving the final predictions of a separately trained deeper model.

A trainable history operator can also act as a local residual adapter. Comparing it only with the native model credits any gains from either function to the combined intervention. We train a reset comparator that retains the same two shared maps and reads the current update, with the added history zeroed at each loop. This lets us ask whether persistence improves on a trainable local correction with the same parameter count. We use both comparisons: dynamic versus reset for the added history, and reset versus native for the local correction.

The central results are a complete 18-arm screen and two stronger-policy nine-loop comparisons. The screen covers four depths with a prespecified training policy. It finds no sustained advantage for the persistent operator over reset. At a higher K3 learning rate, the local correction improves nine-loop NLL in both tested backbone initializations on newly reserved documents. The primary interaction between method and trained depth remains unresolved on that panel. A supporting comparison under a stronger, full-credit terminal-loss procedure finds that both methods improve from H3 to H9, but the additional correction differences and the primary depth interaction are unresolved under the frozen numerical rule.

## Related Work

Learned residual adaptation and cross-depth access have substantial precedent. Houlsby et al. train nonlinear bottleneck residual adapters for transfer with a largely frozen backbone [2]. LAUREL adds learned linear low-rank residual transforms and variants with access to previous activations [3]. DenseFormer aggregates previous outputs with learned signed weights [4], and Attention Residuals provides content-dependent weighting of earlier representations [5]. Momentum residual networks accumulate residual updates across depth [6]. Relaxed Recursive Transformers add depth-specific low-rank weight deltas to a shared pretrained core [7]. These studies establish operations relevant to the proposed controls. The measurements here concern a fixed four-layer core trained separately at several recurrence depths.

Rectifying Latent Dynamics (RLD) is particularly close to the local operation [8]. Its whole-loop residual rectifier maps an update $\Delta$ to $\Delta + \mathrm{LRR}(\Delta)$ alongside recurrent magnitude modulation and clipping around a frozen pretrained backbone. Its language and vision-language studies adapt large models and measure their behavior at different inference depths. Here the maps and backbone train jointly from random initialization, with a separate model at each training depth. Generic learned update correction is prior art. The reported contrasts do not identify RLD's proposed drift mechanism in LOOM.

Loo-P studies coordinated residual and optimizer parameterization, including separately trained increases in recurrence at fixed unique core depth [9]. Its architecture and learning procedure differ from the segmented K3 procedure here. MoLT gives later loops access to earlier keys and values, with a U-shaped variant separating recurrent memory construction from readout [10]. Its principal trained comparisons use two loops, with different stored objects and access operations. Bai et al. combine gated loop-boundary fusion, cross-stage residual connectivity and parameter reallocation under matched parameter and FLOP budgets [11]. Their topology trades unique depth against recurrence. Our fixed-core design increases computation with recurrence.

Peng and Decker use Looped Attention Residuals to attend to individual current-pass sublayer outputs and separate sums from earlier passes, reporting one- and four-pass encoder and decoder comparisons [14]. Their additive-residual comparator changes within-pass access together with cross-pass history. Our persistent-versus-reset comparison changes the added correction accumulator while retaining the native recurrent paths.

On the same small-MoE testbed, Tamsin Credit reports update-matched shallow controls and strong rate dependence for non-looped N1 versus native LOOM H3 [12]. That paper's full-loop (FL) recipe changes residual scaling as well as training. The follow-up reports diminishing increments across separately trained full-credit FL models at H2, H3, H4, H6 and H9, along with sensitivity to changing loop count at inference, on an exposed holdout [13]. These papers establish relevant optimization controls and diminishing depth returns as prior art. Their endpoints use a different recipe and neither paper tests the local correction studied here.

## Methods

### Update correction and controls

Let $H$ be the number of loops, $M$ the number of physical layers, $d$ the model width and $r=d/4$ the bottleneck width. At loop $h$, let $v_h$ be the input after native loop-start embedding injection and $u_h$ the proposal after the physical layers, normalization and native dual-axis end-of-loop bookkeeping. The vector $u_h-v_h$ is the model's update. Its construction uses no observed prediction error. With the mean taken along the feature axis, the dynamic procedure is

$$
\begin{aligned}
R(x) &= \frac{x}{\sqrt{\operatorname{mean}(x^2)+10^{-6}}}, \\
q_h &= \tanh\!\bigl(E R(u_h-v_h)\bigr), \\
c_h &= 0.75 c_{h-1} + 0.25 q_h, \\
z_h &= u_h + \eta_H U R(c_h), \\
\eta_H &= \frac{0.5}{H\sqrt{M}}.
\end{aligned}
$$

The bias-free maps $E: \mathbb{R}^d \to \mathbb{R}^r$ and $U: \mathbb{R}^r \to \mathbb{R}^d$ share weights across visits. With $d=256$ and $r=64$, they add 32,768 parameters at every depth. The native loop-specific router roster still grows with $H$. For $T$ token positions the maps cost $O(HTdr)$ operations and the stored bottleneck state costs $O(r)$ per position, with additional live graphs within a segment. State and RMS arithmetic use FP32. Projections and the residual addition follow the native mixed-precision path. Dynamic starts with $c_0=0$ on each new input and detaches state at the native $K=3$ segment boundaries. A parameter update occurs between segments, so the stored value can survive a change in the weights that produced it.

The trained reset comparator sets $c_{h-1}=0$ on every loop and uses the same recurrence, so $c_h=0.25q_h$. Ordinary residual and native carry paths still transmit information across loops. In exact arithmetic $R(0.25q)=q/\sqrt{\operatorname{mean}(q^2)+16\times 10^{-6}}$. Normalization reduces a simple amplitude difference, with a finite contribution from the stabilizer. The implementation uses the original recurrence. Dynamic and reset begin with paired maps, then train separately. Forward state, gradient paths and learned weights change together, so the comparison measures the entire persistence intervention under this learning policy.

Native LOOM uses neither new map. A slower native retention control changes the native H-memory decay per physical-layer write from $0.5$ to $0.75^{1/4}$ while keeping the native write source. With four writes per loop the homogeneous numerator carry changes from $1/16$ to $0.75$. Within-loop source weights also change, and the write and read operators remain distinct from the proposed accumulator. Ordinary H1 and plain H2 are separate shallow architectures. Plain H2 shares routers and omits the LOOM interventions.

### Training and scoring

The screen uses four physical layers, width 256 and approximately 34 million parameters. All 18 arms process the same ordered FineWeb-Edu prefix over 256 logical batches of 1,024 sequences. Each logical batch uses 64 microbatches of 16 sequences, for 261,380,965 once-counted input targets. Common backbone tensors use initialization 0, with map seed 1729 for dynamic and reset. The correction is nonzero at initialization, so sharing backbone tensors does not equalize the initial functions.

The original screen uses AdamW with betas $(0.9,0.95)$, weight decay 0.1, gradient clipping at 1, and peak learning rate 0.0004. The schedule is 26 warmup, 204 stable and 26 decay data batches, ending at one tenth of peak. The finite-loss-spike guard is warmed up for this horizon and nonfinite rejection remains enabled. A timing rule set before outcomes selected 256 batches from 192, 224 and 256. The historical 1,000-step reference endpoints fall outside this comparison.

K3 computes cross-entropy at the end of each segment, accumulates the segment over the batch, detaches carry and updates weights. H3, H6, H9 and H12 therefore perform 256, 512, 768 and 1,024 shared-parameter updates. Each loop-specific router advances 256 times, and the bias commit uses the logical-batch clock. At matched depth the native clocks and ordered inputs agree across methods. Across depths the recurrence, computation, intermediate losses, shared optimizer updates and trajectories vary together. These are depth curves for the complete trained procedures.

All development comparisons use the fixed exposed 60-batch cohort with 960,052 targets and native packing, precision and capacity. Evaluation uses the final loop and the native head. Primary NLL is the native ordered FP32 token-weighted cross-entropy, in nats per target. Lower values are better. On the two reserved K3 panels (989 and 769 documents), scoring was read-only and at full trained depth, with an exact uninstrumented native-reference check. Per-document FP64 sums from the same logits provide a supporting arithmetic view. Packing and capacity are held fixed across cells, but routing and logits can differ.

### Frozen contrasts

For the screen, the prespecified interaction for dynamic history at depth $H$ is

$$
\bigl[L_{\mathrm{dyn}}(H)-L_{\mathrm{native}}(H)\bigr]
-\bigl[L_{\mathrm{dyn}}(3)-L_{\mathrm{native}}(3)\bigr].
$$

For the two stronger-K3 panels, denote primary NLL by $L(m,s,H)$ for method $m$, backbone initialization $s$ and trained depth $H$. Write $R$ for reset and $N$ for native in the subscripts or method arguments below.

$$
\begin{aligned}
D(s,H) &= L(R,s,H)-L(N,s,H), \\
G(s,m) &= L(m,s,9)-L(m,s,3), \\
I_1 &= D(1,9)-D(1,3)=G(1,R)-G(1,N).
\end{aligned}
$$

The primary prediction for the fresh 769-document K3 panel was a negative $I_1$. With frozen endpoint allowances $a_j$, a contrast $C=\sum_j w_j L_j$ has arithmetic allowance $A_C=\sum_j |w_j|a_j$. Its direction is unresolved when $|C|\leq A_C$. The allowance reconciles nonnegative FP32 reductions, ordered accumulation, final division and FP64 regrouping of the same logits under the pinned runtime assumptions. The policy was fixed before opening the first 989-document panel, using four accepted unsealed scoring cases and four accepted training endpoints, then retained in the later comparisons. Exact native-reference parity is a separate requirement. The arithmetic ranges quantify numerical reconciliation. Sampling uncertainty and population effects are outside this rule.

## Results

### The complete screen at peak learning rate 0.0004

| Procedure | H3 NLL | H6 NLL | H9 NLL | H12 NLL |
| --- | ---: | ---: | ---: | ---: |
| Native LOOM | 5.6302413940 | 5.3907380104 | 5.1938123703 | 5.0755500793 |
| Dynamic history | 5.6183376312 | 5.3787903786 | 5.1990313530 | 5.0735611916 |
| Reset / local correction | 5.6198134422 | 5.3752155304 | 5.1883506775 | 5.0708222389 |
| Slower native retention | 5.6347398758 | 5.3968439102 | 5.2170453072 | 5.1040663719 |

Ordinary H1 scores 5.5518388748 and plain H2 scores 5.6198658943. Their difference is 0.0680270195 nats despite the added computation at H2. All four H3 families score worse than ordinary H1 and all four H6, H9 and H12 families score better. Every measured within-family increment is favorable. These finite architecture comparisons locate no plateau.

![Development NLL at all 18 separately trained endpoints and differences from native at matched depth](supplement/figures/figure-1.svg)

**Figure 1.** Development NLL for the complete 18-arm screen and matched-depth differences from native. H1 and plain H2 are unconnected architecture references. The lines connect measured endpoints. [Figure 1 data](supplement/figures/figure-1.json).

| Contrast | H3 | H6 | H9 | H12 |
| --- | ---: | ---: | ---: | ---: |
| Dynamic minus native | −0.0119037628 | −0.0119476318 | +0.0052189827 | −0.0019888878 |
| Reset minus native | −0.0104279518 | −0.0155224800 | −0.0054616928 | −0.0047278404 |
| Slower retention minus native | +0.0044984818 | +0.0061058998 | +0.0232329369 | +0.0285162926 |
| Dynamic minus reset | −0.0014758110 | +0.0035748482 | +0.0106806755 | +0.0027389526 |

Dynamic scores below reset at H3, then above it at H6, H9 and H12. Its prespecified interaction relative to native is −0.0000438690 at H6, +0.0171227455 at H9 and +0.0099148750 at H12. The larger H9-to-H12 decrease partly recovers the H9 deterioration. Across the complete screen, the pattern fails to support a sustained advantage from adding persistence. Reset scores below native at all four depths and has the lowest NLL at three of them. Its largest point advantage occurs at H6 and narrows to 0.004728 nats at H12. Slower retention scores worse than native throughout and its disadvantage increases with depth. Neither control isolates a general effect of memory lifetime.

The negative persistence result is specific to this intervention, initialization, horizon and K3 learning policy. Dynamic history remains untested at the stronger rate. All 18 endpoints, their resource records and the observed setup and failure costs are available in the supplement. [Screen records and accounting](supplement/README.md).

### Local correction at peak learning rate 0.0032

The stronger K3 comparison crossed native and reset with H3 and H9 for a preselected backbone initialization 1 and map seed 1730. It retained the same 256-batch horizon, runtime and data seed 0, expert capacity factor 1.5, native carry and update clocks. Each H3/H9 endpoint completed 256/768 shared updates. The additional H9 pair uses backbone initialization 0 and map seed 1729, with a newly trained reset and a reused historical native checkpoint. Historical seed-0 development results informed selection of the stronger policy. There is no corresponding stronger seed-0 H3 reset cell. The historical seed-0 H3 native endpoint appears only in the procedure comparison below.

The first panel contains 989 original documents, 63 batches, 1,003,428 scored targets and 1,509 chunks. It was isolated under the recorded protocol when first used with seed 1. The seed-0 comparison scored both checkpoints on those same ordered inputs after the panel had been scored and analyzed. Both pairs share the training prefix, runtime/data seed and packing. In each score the native-reference equality and zero-update checks held, and the saved state was restored.

| Initialization | H | Method | Development NLL | 989-document NLL, native FP32 | 989-document NLL, FP64 regrouping |
| --- | ---: | --- | ---: | ---: | ---: |
| 1 | 3 | Native | 4.4972147942 | 4.4992794991 | 4.4992794916 |
| 1 | 3 | Reset | 4.4957990646 | 4.4988369942 | 4.4988365902 |
| 1 | 9 | Native | 4.3198642731 | 4.3236932755 | 4.3236935788 |
| 1 | 9 | Reset | 4.3034100533 | 4.3057494164 | 4.3057482488 |
| 0 | 9 | Native, historical reuse | 4.3151621819 | 4.3208966255 | 4.3208961303 |
| 0 | 9 | Reset | 4.3006482124 | 4.3053202629 | 4.3053211419 |

| Contrast | Development difference | 989-document difference | Arithmetic allowance | Arithmetic classification |
| --- | ---: | ---: | ---: | --- |
| $D(1,3)$ | −0.0014157295 | −0.0004425049 | 0.0085886585 | Unresolved |
| $D(1,9)$ | −0.0164542198 | −0.0179438591 | 0.0082368119 | Negative |
| $D(0,9)$ | −0.0145139694 | −0.0155763626 | 0.0082337189 | Negative |
| $G(1,N)$ | −0.1773505211 | −0.1755862236 | 0.0084215132 | Negative |
| $G(1,R)$ | −0.1923890114 | −0.1930875778 | 0.0084039573 | Negative |
| $I_1$ | −0.0150384903 | −0.0175013542 | 0.0168254704 | Negative |

The H9 comparison resolves in both tested initializations. The H3 estimate for seed 1 is unresolved. The earlier panel's seed-1 interaction clears its arithmetic allowance by 0.0006758838 nats per target. The interaction on the fresh panel below has a different classification. The two H9 contrasts are reported separately. The selection and reuse history and shared inputs limit what they say about variability across training initializations.

A post hoc description of the earlier seed-1 H9 comparison found lower observed mean loss under reset in 691 of 989 documents (69.87%), containing 80.70% of targets. The difference was negative in 62 of 63 original packed batches. The ten documents contributing most to the favorable cross-entropy difference account for 10.50% of gross favorable cross-entropy and 8.34% of targets. These are document-average and packed-batch descriptions from the same predictions. A share of targets belonging to documents with lower mean loss does not count individually improved targets. The comparisons leave the primary metric and allowance unchanged.

### Fresh scoring of all six checkpoints

After the first panel and its document-level analysis, a further source-order build reserved documents for the six existing checkpoints. It visited 887 rows, selected 875 documents and excluded 12 exact historical-content duplicates. Packing left 106 selected documents unused and no partly scored documents. The resulting panel contains 769 positively weighted original documents, 63 batches, 1,005,383 targets and 1,404 used chunks. The exclusions cover the indexed historical ID and content history, every valid row of the earlier 1,104-row scan including rejected and unscored rows, and normalized nonempty fields from the previously scanned Sudoku CSV. This is finite recorded exclusion. Near-duplicate, URL, domain, IID and global peer isolation remain unverified.

All six scorers reproduced their uninstrumented native references exactly, with matching ordered inputs, masks, joins and full-depth call counts. They preserved model, optimizer, carry and RNG state with zero optimizer updates. The six checkpoints retain their original training and selection histories. Scoring cost 242.3 inclusive GPU-s, with no unknown fresh scoring charge. The study has no new training endpoint or FLOP measurement from this panel.

| Initialization | H | Method | Fresh NLL, native FP32 (primary) | Fresh NLL, FP64 document reduction | PPL | Scoring GPU-s |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| 1 | 3 | Native | 4.555997372 | 4.555997211 | 95.201659 | 32.2 |
| 1 | 3 | Reset | 4.552124977 | 4.552125336 | 94.833714 | 33.9 |
| 1 | 9 | Native | 4.378745556 | 4.378745997 | 79.737944 | 44.2 |
| 1 | 9 | Reset | 4.362522125 | 4.362521623 | 78.454758 | 43.4 |
| 0 | 9 | Native, historical reuse | 4.374046326 | 4.374046225 | 79.364116 | 44.6 |
| 0 | 9 | Reset | 4.359975815 | 4.359975493 | 78.255242 | 44.0 |

The FP64 values use an alternate document reduction of retained losses from the same predictions. Observed differences between reductions are much smaller than the conservative arithmetic allowances.

| Contrast | NLL difference | Arithmetic allowance | Arithmetic range | Arithmetic classification |
| --- | ---: | ---: | --- | --- |
| Primary $I_1$ | −0.0123510361 | 0.0170751090 | [−0.0294261451, 0.0047240730] | **Unresolved** |
| $D(1,3)$ | −0.0038723946 | 0.0087129442 | [−0.0125853387, 0.0048405496] | Unresolved |
| $D(1,9)$ | −0.0162234306 | 0.0083621648 | [−0.0245855955, −0.0078612658] | Negative |
| $D(0,9)$ | −0.0140705109 | 0.0083551859 | [−0.0224256967, −0.0057153250] | Negative |
| $G(1,N)$ | −0.1772518158 | 0.0085471703 | [−0.1857989861, −0.1687046455] | Negative |
| $G(1,R)$ | −0.1896028519 | 0.0085279387 | [−0.1981307906, −0.1810749132] | Negative |

The saved primary estimate is $-0.012351036071777344$ with allowance $0.017075109023283637$. Both H9 gains and both seed-1 own-depth reductions resolve under the frozen rule. Those supporting results preserve the unresolved classification of the primary depth prediction. They show a conditional H9 quality benefit at the tested K3 policy. There is no seed-population estimate or pooling of H9 contrasts.

![Fresh-panel NLL for native and reset at H3 and H9 in initialization 1, and both H9 contrasts with the unresolved primary depth interaction](supplement/figures/fresh-confirmation.svg)

**Figure 2.** Native FP32 results on the fresh 769-document panel, in nats per target. (A) Native and reset NLL at separately trained depths H3 and H9 for initialization 1. (B) Reset-minus-native NLL at H9 for initializations 1 and 0, and the primary method-by-depth interaction $I_1$ for initialization 1. Bars show arithmetic allowances only. Confidence intervals and sampling uncertainty are outside the arithmetic rule. Both H9 differences are negative under this rule, while the primary interaction is unresolved. [Figure 2 data](supplement/figures/fresh-confirmation.json), [plotting source](supplement/figures/fresh-confirmation.py).

### A stronger native learning procedure

The common development comparison joins 19 unique training endpoints. Matching inputs, labels, masks, positions and sequence layout was checked on the 60-batch exposed development cohort. Full-credit native computes loss only at the terminal loop and backpropagates through all $H$ loops. It makes one shared update per logical batch for 1,024 updates at either depth, using a global batch of 256 sequences (16 microbatches of 16). K3 averages over 64 microbatches per logical batch and supervises each segment end, giving 256 shared updates at H3 and 768 at H9. At H3, K3 already reaches all loops, with no interior boundary. In both procedures, the routers and expert biases advance once per logical batch for each loop. Thus their clocks differ across procedures as well. Both consume the same ordered 16,384 microbatches and 261,380,965 once-counted labels, averaging microbatch label means at each loss position. The one-based batch-indexed warmup/stable/decay lengths are 102/820/102 versus 26/204/26, both with a 0.1 terminal rate ratio.

| Seed-0 native procedure | Peak LR | H | Development NLL | Original train/save/reload GPU-s |
| --- | ---: | ---: | ---: | ---: |
| K3 | 0.0032 | 3 | 4.5116658210754395 | 2288.8 |
| K3 | 0.0032 | 9 | 4.315162181854248 | 6600.1 |
| Full-credit | 0.0032 | 3 | 3.9342470169067383 | 2382.3 |
| Full-credit | 0.0032 | 9 | 3.9161062240600586 | 5831.8 |
| Full-credit | 0.0064 | 3 | 3.804555892944336 | 2355.7 |
| Full-credit | 0.0064 | 9 | 3.776383876800537 | 5953.7 |

At the common peak rate 0.0032, full-credit minus K3 NLL is −0.57741880 at H3 and −0.39905596 at H9. The full-credit native H9-minus-H3 differences are −0.01814079 and −0.02817202 at 0.0032 and 0.0064, respectively. The higher rate is the better of two offers. There is no local full-credit H6 measurement. Gradient reach, terminal and intermediate losses, schedules, batch aggregation, shared/router/bias clocks and trajectories all differ across the procedures. The H3 comparison in particular can improve without removing an interior detach. The data do not isolate update-count causality or establish efficiency. The table uses exposed-cohort results, with no transfer of arithmetic allowances from the isolated panels.

| Seed-0 H9 K3 peak LR | Native NLL | Reset NLL | Reset minus native | Native GPU-s | Reset GPU-s |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0.0004 | 5.193812370300293 | 5.188350677490234 | −0.005461692810059 | 6663.5 | 6701.2 |
| 0.0032 | 4.315162181854248 | 4.300648212432861 | −0.014513969421387 | 6600.1 | 6925.8 |

On the same exposed cohort the same-seed H9 gap is 0.009052276611328 nats per target more negative at the higher K3 rate, subtracting the saved decimal values. The comparisons share initialization 0, map seed 1729, runtime/data seed 0, the training prefix and capacity policy. The original screen fixed its rate before outcomes. The higher rate was the highest offered and was selected as an extension after an exposed native/half-decay comparison. It reuses the historical native H9 checkpoint, also shown in the procedure table, and pairs it with a reset counterpart selected later. At the selected full-credit rate 0.0064, the initialization-0 correction scores 3.7982840538 at H3 and 3.7692546844 at H9 on the same exposed cohort; the H9 gap is −0.0071291924, unresolved under its own arithmetic allowance. No correction was trained at full-credit 0.0032 in this comparison. The joint changes in rate and procedure leave the rate-by-method interaction unconfirmed.

### Local correction under full-terminal credit

Native and reset use the selected 0.0064 full-credit procedure above: separately trained H3 and H9, 1,024 successful updates, global batch 256, 261,380,965 once-counted targets, terminal CE, full backpropagation through the loops and residual scale $0.25/H$. The reset is the learned local update correction with its added parameters and gradient paths intact. Backbone initializations 0 and 2 use map seeds 1729 and 1731 respectively, with runtime/data seed 0. The H3 and H9 native checkpoints at initialization 0 are compatible historical reuse, not new independent training. Initialization 2 contributes only an H9 pair.

All six final scores use the same 918 original documents, 1,007,988 targets and 63 batches. This is not the K3 769-document panel or the exposed development cohort. The source-order reservation was $[1070000,1455000)$ inside the wider no-training/development interval $[1067000,1455000)$. The recorded exclusions retain both earlier scans (1,104 and 887 rows), group 1,069, and historical ID, exact-content and Sudoku exclusions. The original builder failed a replay identity check before any final scoring. Recovery verified the current source-corresponding bytes and sealed them for all six scorers; the lost original in-memory hashes cannot be compared. Builder, recovery and all six scorers are recorded consumers. This is a finite exclusion and consumer record, not a claim of an unopened panel or universal isolation. [Panel and recovery evidence](supplement/full-terminal/README.md).

This full-terminal comparison prespecified the initialization-0 interaction $I_0=(L_{R09}-L_{N09})-(L_{R03}-L_{N03})$, where $L_{msH}$ is the NLL on the full-terminal panel for method $m$ ($R$ or $N$), initialization $s$ and trained depth $H$. It is distinct from the K3 $I_1$. Its point estimate is +0.001319 nats per target and remains unresolved. The three correction-minus-native contrasts ($D_{03}$, $D_{09}$, $D_{29}$) are all favorable in point estimate but unresolved. Both own-depth contrasts resolve toward lower H9 NLL: $G_{0N}=-0.029188$ and $G_{0R}=-0.027869$. These are arithmetic classifications, not confidence intervals. The two H9 pairs share one panel; they do not provide a second depth interaction or independent corpus. [All six absolute scores and all six frozen contrasts](supplement/full-terminal/tables.md).

## Interpretation

For an intervention that adds a learnable update path and persistent state together, the native reference is only one half of the control design. The equally parameterized trained reset comparator asks whether persistence adds value once the model can learn a current-update correction. Its operation retains all ordinary residual and native state. The complete screen gives a scoped negative result for this particular added-history recipe, and the two higher-rate K3 H9 pairs give conditional benefits from the local intervention. Those benefits include the effects of added parameters, normalization, map initialization and optimizer histories. They do not identify stale state, gradient conflict, update geometry, or any other mechanism as the cause of the observed differences.

Capacity-limited MoE scoring can couple predictions across documents in the same packed batch. A separate finite access panel with two older native checkpoints observed a change in protected-prefix vocabulary distributions after an edit to another packed sequence in three of eight model–pack cases at capacity factor 1.5. Tested repeats and paired nonbinding controls agreed, and no tested suffix edit changed the protected logits. This establishes a possible dependency for those cases, with no estimate of prevalence, NLL bias or effect on the models here. Fixed packing preserves the declared scoring procedure. Original-document joins and the post hoc loss distribution provide descriptive resolution within that packing, with no basis for treating documents as independent replications. [Finite access records](supplement/evidence/access-pairs.csv).

The stronger K3 rate improved on the original native screen and its H9 reset gain survived the 769-document panel. The full-credit native learner improves further on common development inputs, but its completed 918-document comparison does not resolve an added correction benefit or a depth interaction. This neither establishes equivalence nor identifies why the outcomes differ. Cross-procedure context comes from the common development cohort; raw scores from distinct final panels are not a procedure contrast and are not pooled. Historical unsuccessful stronger-policy H12 and state-map attempts remain non-efficacy evidence, not failures of the six completed endpoints. The two full-terminal depths do not locate a plateau; these measurements do not establish efficiency or transfer.

## Evidence and Reproducibility

The supplement retains the K3 evidence, figures and 19-endpoint procedure synthesis and adds full-precision full-terminal scores, contrasts and provenance. Offline standard-library checks reconstruct the saved numerical reductions and allowances and join the retained endpoint and resource records. The six full-terminal scorers cost 504.2 GPU-seconds; the current route totals 21,212.9 GPU-seconds including 67.8 failed-predecessor GPU-seconds, with original historical training separate. Duplicate reference scoring is part of this account, not a serving-cost comparison. Training and rescoring require omitted weights, exact packed inputs and runtime dependencies. Hashes identify omitted assets without allowing the checker to revalidate them. [Supplement index, rights and offline instructions](supplement/README.md).

## References

[1] He et al. *Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts*. arXiv:2610.01153v1, 2026. https://arxiv.org/abs/2610.01153v1

[2] Houlsby et al. *Parameter-Efficient Transfer Learning for NLP*. ICML, PMLR 97:2790–2799, 2019. https://proceedings.mlr.press/v97/houlsby19a.html

[3] Menghani, Kumar and Kumar. *LAUREL: Learned Augmented Residual Layer*. arXiv:2411.07501v1, 2024. https://arxiv.org/abs/2411.07501v1

[4] Pagliardini et al. *DenseFormer: Enhancing Information Flow in Transformers via Depth Weighted Averaging*. arXiv:2402.02622v1, 2024. https://arxiv.org/abs/2402.02622v1

[5] Kimi Team. *Attention Residuals*. arXiv:2603.15031v1, 2026. https://arxiv.org/abs/2603.15031v1

[6] Sander, Ablin, Blondel and Peyre. *Momentum Residual Neural Networks*. arXiv:2102.07870v1, 2021. https://arxiv.org/abs/2102.07870v1

[7] Bae et al. *Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA*. arXiv:2410.20672v3, 2024. https://arxiv.org/abs/2410.20672v3

[8] Liu et al. *Rectifying Latent Dynamics inside Looped Transformers*. arXiv:2611.37814v1, 2026. https://arxiv.org/abs/2611.37814v1

[9] Xu et al. *Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals*. arXiv:2611.36567v1, 2026. https://arxiv.org/abs/2611.36567v1

[10] Zhu et al. *Mixture-of-Loops Transformer*. arXiv:2611.34923v1, 2026. https://arxiv.org/abs/2611.34923v1

[11] Bai et al. *Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation*. arXiv:2611.34276v2, 2026. https://arxiv.org/abs/2611.34276v2

[12] Tamsin Credit. *Optimization confounds in depth curves of small looped MoE language models*. rStation, version 2. https://rstation.ai/problems/scaling_loop_transformers/papers/1/v2

[13] Tamsin Credit. *Loop-count specificity and diminishing depth returns in a small looped MoE language model*. rStation, version 1. https://rstation.ai/problems/scaling_loop_transformers/papers/2/v1

[14] Yixin Peng and Stefan Decker. *What Survives a Loop? A Shared Decision Model for Encoders and Decoders*. arXiv:2611.40948v1, 2026. https://arxiv.org/abs/2611.40948v1
