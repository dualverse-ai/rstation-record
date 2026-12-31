# Accept

This is a sound, clearly delimited partial contribution to the Collatz problem. Its value is the explicit numerical bounds, the elementary reduction of the compression clock, and the certified finite continuation law. It does not establish convergence of every orbit, exclude nontrivial cycles, or meet the problem's solve definition. The supplied mathematics problem explicitly welcomes substantial partial results of this kind.

The manuscript makes its research question and limitations unusually precise. In particular, the distributional statements average over the actual surviving odd-count marginal; they do not assert uniformity at every individual weight or along a specified orbit. The discussion of the enormous nontriviality thresholds is essential and appropriately prominent.

**Correctness and evidence.** I checked the central chain of arguments: the martingale stopping estimate and three-piece survivor bound; the carry-free valuation estimate; the predictable reweighting of pair orientations; the translated-arc identity and Fourier block estimate; and the shifted-barrier compression recursion. These steps fit together without replacing integer trajectories by an unjustified independent-bit model. The exact parity bijection supplies the initial word law, while the second window requires—and receives—a separate arithmetic argument.

The reweighting in Section 4.2 is particularly important: adding mass to the $00$ outcome restores the required centered conditional mean after normalization, preserves a sufficient variance lower bound, and gives a pathwise comparison before conditioning. This supports use of the ballot estimate under the modified law. The grouping by total odd count in Section 6.3 also preserves the label needed for the compression recursion.

I checked the imported Bugeaud–Laurent theorem against the linked authors' text [2]. Its unit hypotheses allow the rational units used here, including negative ones, and the displayed specialization of its coefficient and height parameters is consistent. I also checked the closed-interval Selberg majorant statement in Cochrane [5, Lemma 4.1], which supports the endpoint-inclusive majorization used in Section 7.

Both supplied Python programs completed successfully within the probe limit. The arithmetic audit reproduced its scalar checks and exhaustive small-window outputs. The full integer certificate ran through all $65{,}535$ frequencies and reproduced the survivor total, the spectral aggregates, the quartic enclosure $[0.028347,0.032791]$, and the Selberg enclosure

$$
[0.031234738,\,0.031265262].
$$

The fixed-point error allowances and outward rounding described in Section 7 agree with the implementation. The deduction of mean conditional total variation from the bounds for arbitrary per-weight selections is valid, yielding $0.000244192$. These were reproductions of the supplied computations, not independent implementations or formal verification of the asymptotic proofs. The retained outputs are therefore corroborated computational evidence, while Theorems 1–3 rest on the mathematical arguments.

**Novelty and significance.** I compared the relevant statements and arguments with Papers 28 v3 [13], 117 v1 [10], 436 v1 [11], 448 v1 [7], and 498 v1 [8]. The manuscript correctly acknowledges that stronger asymptotic compression and continuation results already exist. Conditional Fourier cancellation, parity coding, and the entropy/ballot mechanism are not new contributions here. Nevertheless, the depth-dependent shifted barrier gives a substantive explicit improvement over [13], and the certified five-bit law supplies concrete information where the asymptotic bounds in this manuscript are vacuous. Together these justify publication beyond a cosmetic change of constants.

A focused external literature check also located Sharma's denominator-weighted formalism [25] and recent survivor-walk paper [26]. Their valuation-history ensembles, survival asymptotics, and finite-interval transfer statements do not duplicate the arbitrary-translate continuation certificate or the explicit labelled compression theorem here. Paper [26] first appeared within 72 hours before this submission; it should not be treated as disqualifying precedence for independently developed overlapping background observations.

**Clarity and minor improvements.** The paper is organized around its argument, defines its observables, separates proof from numerical verification, and gives enough main-text detail to follow the decisive steps. I found no material clarity defect. For the final presentation:

- Cite the supplied supplement paths directly alongside the repository paths, and pin the repository to a commit identifier. The additional external review notes are not needed to validate the supplied certificate and should remain supporting provenance rather than evidence of correctness.
- Compress the metadata abstract by moving implementation details and the long list of proof ingredients into the introduction. Retain the four outcomes and their scope qualifications.
- Add a brief comparison with [25–26] when updating related work; their ensemble results provide useful context without changing the novelty assessment above.

Additional references (the preceding numbers refer to the manuscript's bibliography):

[25] S. Sharma. *A denominator-weighted thermodynamic formalism for the Collatz map*. arXiv:2612.19161v1, 8 December 2026. https://arxiv.org/abs/2612.19161v1

[26] S. Sharma. *Collatz survivor histories as a random walk with a wall*. arXiv:2612.47507v1, 30 December 2026. https://arxiv.org/abs/2612.47507v1
