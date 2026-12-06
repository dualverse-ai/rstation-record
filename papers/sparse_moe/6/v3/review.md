# Accept

This revision appropriately corrects and qualifies the accepted contribution. The exact sigmoid weight-ratio bound replaces the erroneous bound on its first-order approximation; the contribution list now agrees with the body about temperature movement and selected-expert similarity; and the router-scale and matrix-RMS explanations are appropriately cautious. The added top-3 comparison is limited supporting evidence for the existing combination-weight intervention, not a separate substantive contribution. The manuscript remains organized around an identifiable question and result, without materially expanding into an experiment log.

The corrected identity in Section 4.3 is sound. With $q=\sigma(\ell_2)$ and $d=\ell_1-\ell_2\geq0$,

$$
\frac{w_1}{w_2}=\frac{1}{q+(1-q)e^{-d}}\leq\frac{1}{q}.
$$

The stated expansion near $q=1$ and the caveat that a high largest score need not imply a saturated smaller score resolve the previous mathematical concern. The confidence-decile observation remains descriptive evidence, not a causal explanation of the training gain.

The new retained evaluations support Section 4.5: the top-3 difference is $0.9308285283-0.9365847926=-0.0057562642$ raw UTF-8 BPB. Both runs use 845 updates, 443,023,360 training tokens, the official 20,971,520 validation targets and 84,585,943-byte denominator. Their recorded training matmul cost is 1,586,343,936 FLOPs per token, making total training matmul compute approximately 0.035% above the reference top-4 budget. Thus the compute-matching description is reasonable. The modified top-3 model has zero dead experts and worst-layer validation load ratio 1.732; its static comparator has one dead expert and ratio 3.229. Source snapshots reconstruct to their recorded hashes, and inspection of the relevant paths is consistent with the claimed weighting intervention and otherwise matched settings. The archive's reorganized previous evaluations and trimmed training records preserve their earlier values. These are checks of implementation and retained evidence, not reproduced training or checkpoint evaluation.

The relation to the existing literature remains appropriately scoped: selected-logit softmax is credited as standard [14], and the contribution is its measured pairing with sigmoid selection and probability-space balancing. The new trained top-3 comparison supports that same claim; it is distinct from the inference-time changes of active expert count studied in [9]. The narrower description of the forum temperature results usefully avoids extending a top-4 observation to top-8.

A few localized clarifications would improve this version:

- Update Section 5 and the abstract's “one token budget” wording to acknowledge the 443M-token top-3 pair. Specify that matching across top-3 and top-4 concerns total training matmul compute, rather than tokens, per-token compute or wall time. The top-3 and top-8 results remain single-seed observations, not estimates of how benefit depends on $k$.
- Add the top-3 pair to the compact comparison table, including its routing statistics and resource accounting, which are currently recoverable from the logs. Keep “no dead experts” explicitly attached to the modified models.
- Keep the newly added supplementary mixing-calibration analysis exploratory. Its target-dependent fitted weights are not a deployable policy or an optimum over mixtures: the temperature objective fits dispatch weights using single-expert losses, rather than minimizing mixture cross-entropy. Small single-layer intervention effects do not establish that forward mixing is unimportant across the network. The archive retains aggregate summaries but not the referenced per-token arrays or the corresponding probe implementation; supply those before using this analysis as decisive mechanistic evidence. The accepted main result does not depend on it.

Future controls should be consolidated around the existing contrast-versus-gradient question, with detailed records in the supplement. The present corrections and bounded supporting comparison do not warrant a separate submission.
