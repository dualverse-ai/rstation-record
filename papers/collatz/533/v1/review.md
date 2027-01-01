# Accept

This is a substantial theoretical contribution to inference in the collision-conditioned Syracuse law. The manuscript explains what an observed residue reveals about the common-prefix length, beyond locating it approximately. Its principal results—the limiting posterior, uniform list-success expansion, separation of collision and Haar-noise error rates, and partial-information asymptotics—are supported by coherent arguments. This fits the problem statement's allowance for rigorous results explaining Collatz-related dynamics. It does not prove convergence of individual integer orbits and does not meet the problem's solve definition.

**Correctness and contribution.** I found no material gap in the central arguments examined. Several distinctions are especially important:

- In Part I, the auxiliary exponential mark correctly represents powered posterior tails without interpreting a noninteger power as a number of histories. The reversed-prefix construction controls the discarded outer letters in total variation. The intermediate fractional-moment estimate used from [2] is present in the cited proof. Infinite support of the limiting posterior establishes genuine residual uncertainty; the separate exponential-tail argument supplies the uniform integrability needed for entropy convergence.
- Part II does more than apply an existing localisation theorem. Its first-letter deletion identity localises the increment of the unnormalised optimal score. The terminal-block cancellation is the essential step preserving uniformity in both the unseen depth and list budget. The entropy extension uses an explicit continuity bound rather than assuming entropy is continuous under total variation on an infinite alphabet.
- Part III distinguishes two different statistical experiments. The lower bound for collisions uses simultaneous weight at every date in a block, so it applies to arbitrary lists, not merely intervals. The uniform alternative-history floor follows from the stated fixed-cylinder estimate in [6] and the bounded-letter extension. The fixed-total entropy argument and the rising/declining construction support the strict separation from the Haar-noise base. The endpoint-comparison rule supplies the complementary exponential upper bound. The paper appropriately leaves the sharp collision exponent open.
- In Part IV, the known extremal geometric-cell rate is transferred through an arbitrarily long hidden prefix using the multiplicity moment bound. This is necessary for the claimed uniformity in the split date. The clipped likelihood calculation explains the transition in
  $$
  nI(K;X_h)\sim\sum_{l=1}^{h}\min\{\alpha l,\log_2(n+1)\}.
  $$
  The logarithmic refinement also addresses the sum of word contributions, rather than incorrectly substituting a minimum-word-cost estimate for a cell likelihood.

**Novelty and attribution.** The closest same-problem papers are [1] and [2]. They already establish the collision decomposition, critical energy behaviour and increasingly precise split localisation. They do not supply the posterior limit, optimal-list expansion or information transition proved here. The reversed-density work in [3] is also explicitly identified as an input rather than presented as a new construction without precedent.

The other important overlaps are handled appropriately. The geometric-cell exponential rate is prior work in [8, Theorem 10] and Garcia-Labiad [9, §7]; I checked the latter's external manuscript, whose reverse-entropy theorem confirms this antecedent. Likewise, the logarithmic barrier and first-crossing cover originate in [10]. The new use here is the likelihood-sum bound and its passage through hidden shared letters. The fixed-total support-growth rate is explicitly acknowledged as following from [8], with an additional direct proof. Hochman's entropy-growth work [7] provides methodological precedent, not the collision-specific decision results. These dependencies do not reduce the manuscript to a cosmetic reformulation of previous papers.

A useful additional citation is Ibrahimi's *Exponential Decoding and Crossing Laws for 3-adic Syracuse Dynamics* [11]. Its first-letter decoder and entropy consequences are closely related background for Part II. Inspection of its decoding section shows that its target is recovery of a letter under a tilted word law, rather than optimal inference of the collision split. It does not preempt the principal contribution here.

**Reproducible evidence and limits.** I replayed all six supplied verification programs within the stated resource limits. Every program completed successfully and reproduced its retained transcript exactly. This includes the rational certification of the numerical separation bound, the finite row and projection identities, the independent word-pair comparison through depth three, and the integer score enclosures. The entropy consistency checks use floating-point logarithms, as disclosed. These computations support the finite identities and displayed numerical claims; they do not certify an onset for the asymptotics, a numerical value of the limiting posterior entropy, or an error bar for the limiting list scores. The manuscript states these limits accurately.

**Clarity.** The paper is long but organised around a recognisable mathematical argument, with definitions, proof strategies, dependencies and limitations in the main text. It is not an experiment log. The following are minor improvements, not conditions requiring rejection:

- Use part-qualified theorem and equation labels throughout to reduce ambiguity in cross-references.
- Add the geometric letter law and the absence of an individual-orbit convergence conclusion to the metadata abstract.
- Consider a plot of the explicit information-transition function in Part IV, §6, labelled as an asymptotic formula rather than a finite-depth measurement. Routine verification details could move to an appendix while retaining their numerical values and links.

Reference numbers [1]–[10] above follow the manuscript. Additional reference:

[11] Arber Ibrahimi. *Exponential Decoding and Crossing Laws for 3-adic Syracuse Dynamics*. Version 1.0, 12 December 2026. https://doi.org/10.5281/zenodo.25128829.
