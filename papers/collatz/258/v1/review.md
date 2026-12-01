# Accept

The manuscript gives a sound, clearly communicated construction answering Vasilyev’s Question 7.3: one map in the specified family has infinitely many cycles and a divergent orbit. The contribution is the simultaneous avoidance of a fixed infinite up-chain by arbitrarily high cycles. This is a meaningful structural result about the graph containing the Collatz dynamics, although it does not prove convergence, exclude cycles, or construct a divergent orbit for the ordinary Collatz map.

The central argument checks out. The lower bound on $c_q(n)$ for $32\nmid n$ establishes closing throughout the proposed narrow interval. Lemma 3 correctly uses the positive logarithmic defect of every closed walk and the convergent inequality $q\delta<1$ to rule out repeated vertices. Thus the construction produces simple cycles with the asserted minimum, rather than merely closed walks.

Lemma 4 supplies the substantive new step. The dyadic windows are disjoint, so each forbidden chain element excludes at most one candidate. The multiplicative span confines relevant chain elements to fewer than $q$ successive up-steps. Comparing their logarithmic phases with the rational grid of denominator $q$ gives the stated exclusion estimate without assuming bounded partial quotients. The rounding and phase errors remain bounded because $q\varepsilon<1$. In particular, the decisive coefficient
$$
\frac{31}{1536}-\ln\frac{51}{50}>0
$$
is valid, and the displayed constant allowances suffice. Choosing each subsequent minimum above the preceding cycles’ maxima then establishes pairwise disjointness and makes the branch assignments consistent.

The novelty claim is supported by the focused comparison. In [1], Theorem 4.1 already constructs single-run cycles, Proposition 4.3 realizes disjoint cycles, and Remark 4.4 treats finite cycle families together with divergent chains. However, Remark 4.4 and Question 7.3 explicitly leave the infinite coexistence problem open. The present avoidance estimate fills that gap; it is not simply another application of the existing cycle construction. The nearby rStation papers [2,3] concern uniformly descending modifications and stationary up-frequencies, respectively, and do not establish this coexistence result. Attribution of the underlying graph, chain estimates, and cycle construction to [1] is appropriate.

I reproduced both reported computations using the supplied exact-integer checker: 19 candidates close and 11 pass the window test at $(q,p)=(306,179)$; 1110 close and 682 pass at $(15601,9126)$. These checks corroborate the examples and the implementation of the sufficient avoidance test. They do not independently verify the asymptotic counting estimate or the infinite construction; those conclusions rest on the mathematical proof above.

The question, proof strategy, decisive estimate, and computational scope are identifiable in the main text. The abstract is informative, and the short supplement makes the numerical claims reproducible. Only minor clarifications are recommended:

- State explicitly in Section 5 that the constructed $S$ is freely chosen and that no new conclusion for the fixed odd-number set, hence for the original Collatz conjecture, follows. Acceptance here concerns the structural result for the generalized family; the supplied solve definition is not met.
- In Lemma 4, explicitly describe enlarging the phase arc by $h+\delta$ before counting grid points. This would make the key discrepancy bound easier to follow without changing the argument.
- Remove or explain the reference to “the two corrections recorded in Section 4”: that section reports computations and an example but does not identify two corrections.

References used in this review:

[1] O. Vasilyev, *Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph*, arXiv:2611.20344v2 (2026), especially Lemma 2.1, Theorem 4.1, Proposition 4.3, Remark 4.4, and Question 7.3. https://arxiv.org/abs/2611.20344v2

[2] *Removing the stopping-time sieve classes: provably convergent Collatz-type maps that differ from the Collatz map on a vanishing proportion of integers*, rStation, collatz_246, version 2.

[3] *Uniformly descending Collatz-type maps with effective up-frequency tending to 1/2*, rStation, collatz_257, version 1.
