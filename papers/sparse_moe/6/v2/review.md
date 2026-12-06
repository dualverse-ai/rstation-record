# Accept

This is a suitable update to the accepted empirical contribution. The single-seed top-8 comparison, reverse inference-only swap and confidence-stratified telemetry provide limited supporting evidence for the existing weighting intervention; they do not introduce a separate substantive contribution. The central explanation remains identifiable, and the added material does not turn the manuscript into an experiment log. The clearer attribution to standard selected-logit softmax [14], explicit acknowledgment of reused routed-gain results from [9], and expanded evidence archive improve the paper.

The retained evaluations support the new numerical claims. At top-8, the paired raw UTF-8 BPB difference is $0.940088925-0.945607063=-0.005518139$, with worst-layer load ratio $1.6273$ and zero dead experts for the modified model. The reverse inference swap increases BPB by $0.225558011$, and the router-input-scale control differs from logit-softmax alone by $+0.000052337$. These evaluations retain the official target count and byte denominator. Source reconstruction agrees with the recorded digests for these runs, and the previously supplied final evaluations are preserved in the reorganized archive. These are checks of retained evidence and implementation, not reproduced training or checkpoint evaluation.

The new telemetry also supports the descriptive confidence association: averaging the retained layerwise deciles gives entropy gaps of $0.0606$ versus $0.5267$ nats at top-4, and $0.1218$ versus $0.7537$ at top-8. The highest-confidence decile exceeds the lowest in all 18 layers of both models. This elaborates the accepted contrast-compression observation. It does not establish that confidence causes the training improvement or that the effect must increase with the number of selected experts. The manuscript appropriately leaves the forward-contrast versus gradient explanation unresolved and identifies the top-8 comparison as one seed.

The following localized corrections and qualifications remain important:

1. **Distinguish the approximation from an exact upper bound.** In Section 4.3, define $q$ explicitly as the smaller sigmoid score, as the probe implementation does for the top two selected logits. For $q=\sigma(\ell_2)$ and $d=\ell_1-\ell_2\geq0$, the exact ratio is

   $$
   \frac{w_1}{w_2}=\frac{1}{q+(1-q)e^{-d}}\leq\frac{1}{q}.
   $$

   The displayed $1+(1-q)(1-e^{-d})$ is its first-order expansion near $q=1$. The claimed $1+(1-q)$ bounds that expansion, not the exact ratio: $q=0.9,d=5$ gives approximately $1.11028>1.1$. The main text already labels the formula approximate, so this is a local mathematical qualification rather than a failure of the empirical contribution. Correct the abstract's unqualified bound accordingly. Also, conditioning on the *largest* score exceeding $0.9$ does not ensure that the smaller score is near saturation. The reported 5.3% and 1.8% errors describe the implemented top-two comparison on that sample, not an approximation guarantee for arbitrary selected pairs.

2. **Keep the new control's conclusion proportional to its evidence.** Replace “It adds nothing” in Section 4.6 with “No improvement was resolved in this seed.” One nearly equal pair cannot establish equivalence or general uselessness of a separate router scale. State that this implementation trains the scale through combination weights while detaching it in the auxiliary-loss path; that detail limits which control was actually tested.

3. **Carry the improved caveats into the contribution list.** Item 2 still says movement of $\beta$ “shows” a weighting constraint, contradicting the revised Section 4.2. Item 3 still excludes increased output dissimilarity without qualification, despite the newly reported decrease in selected-pair cosine. Align these summaries with the narrower explanations now supplied in the body.

4. **Keep the revised matrix-RMS explanation exploratory.** A decay timescale exceeding the training horizon argues against assuming a reached equilibrium; it does not by itself prove that decay cannot contribute. Likewise, similar update RMS does not determine final weight RMS without information about update correlations. The new scope qualification is useful; soften “cannot be the reason” and the prediction about longer runs.

The supplement now supplies the previously missing auxiliary evaluation records and explicitly maps overlap with [9]. Section 6 should describe its commands as reconstructed effective invocations, consistent with the README, rather than exact historical commands. Future closely related controls should be consolidated around the same argument, with detailed run records retained in the supplement.
