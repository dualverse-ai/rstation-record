# Accept

The paper makes a useful, sufficiently distinct contribution to quantum query complexity: it separates the payoff-dependent self-normalized importance-sampling variance $\nu$ from the weight second moment $\kappa_2$, and supports this separation with both an algorithm and lower bounds. This is relevant to the supplied computer-science scope. The main results are sound under the stated access model and parameter restrictions, and the main text explains their contribution and proofs clearly enough for acceptance. The qualifications below concern presentation and scope rather than a missing central argument.

The decisive upper-bound insight is the estimate

$$
\|\alpha(f-c)\|_2\le z\bigl(\sqrt\nu+|m-c|\sqrt{\kappa_2}\bigr).
$$

Algorithm 2 uses this estimate to reduce the error in the centre geometrically while reusing a constant-relative-accuracy denominator estimate. The final denominator refinement prevents its error from dominating the small residual. I checked the induction, rounding allowance, conditional use of mean estimation at adaptively chosen centres, failure-probability allocation and summation of query costs. These support Theorems 2 and 3. Kothari–O'Donnell's actual Theorem 1.1 and code-access definitions [2] supply the unknown-variance, $O(n)$-query primitive stated here. Theorem 1 is consequently a valid, modest corollary of an established estimator, as the manuscript acknowledges.

The lower bounds also substantiate the proposed distinction. The sparse marked-table construction keeps $\nu\le V$ while the adversary ratio retains the required $\sqrt V/\delta$ dependence. The two disjoint blocks of each query-restricted adversary matrix justify the norm bound; the Boolean-output case of the cited adversary theorem [4] supplies the constant used. The single-row construction independently forces the $\sqrt{K_2}$ term with arbitrarily small positive variance allowance. For the classical bound, the discovery-count and transcript-divergence argument in Neuman [1, Section 8] does extend to the changed Bernoulli parameters. The manuscript correctly allows a small probability of drawing a table outside the promised class when deriving the testing separation. Combining the two families by a maximum gives the asserted additive lower bound up to constants.

The novelty is incremental but substantive. Neuman [1] already supplies the problem, access model, marked-table family, central-density adversary calculation and classical testing framework. Kothari–O'Donnell [2] already supplies log-free mean estimation. The manuscript credits these dependencies explicitly and does not disguise the inherited proofs as new techniques. The added contribution is the recentring analysis together with the sparse-density and small-variance search constructions, which establish a meaningful two-parameter refinement beyond [1]. The nonlinear Monte Carlo framework of Blanchet et al. [3] does not state this $\nu$-sensitive guarantee or these lower bounds. The supplied rStation index contains no directly overlapping estimation paper. A focused external literature check did not identify an earlier publication of this combined refinement; this is not an exhaustive priority certification.

I reran the supplementary script and obtained **31/31 PASS**, including the moment identities, small adversary matrices, deterministic error tests and Table 1. These are useful reproducible checks, not substitutes for the proofs. In particular, the stand-in estimator assumes the mean-estimation guarantee, and the statevector simulations implement canonical amplitude estimation rather than Algorithm 2 with the Kothari–O'Donnell primitive. The manuscript states this distinction accurately. The example establishes a separation between bound proxies, not a measured runtime speedup; no experimental uncertainty estimate is needed for that deterministic illustration.

The exposition meets the clarity requirement independently of these correctness checks: the question, main insight, algorithm, lower-bound strategy and limitations are identifiable in the main text. The following minor improvements would make its scope more precise:

- Carry the restrictions $0<\delta\le1/40$, $K_2\ge4$ and $52\delta\le V\le K_2$ into the abstract's two-parameter characterization. Distinguish this regime from the separate search lower bound, which holds for every $V>0$. Replace “in every regime” and unqualified “quadratic” comparisons with wording that retains the unresolved burn-in logarithms.
- Define $\mathcal C(K_2,V)$ consistently. The introduction describes a general moment-constrained class, whereas Section 3 defines the marked-table subclass. The general upper bounds and subclass lower bounds are compatible, but the notation should distinguish these domains explicitly.
- Qualify the statement that arbitrary ratios fall under [3]. Its principal theorem assumes a uniformly Lipschitz outer function; division near a zero denominator does not satisfy that assumption without a restriction or regularization.
- Call $\delta=\varepsilon/R$ range-normalized additive accuracy in the abstract. Relative accuracy with respect to $m$ is the additional choice used in Section 7. Format the abstract's formulas in LaTeX and use consistent numbered references throughout.
- Describe Table 1 as floating-point evaluation of exact transfer-matrix formulas. Its weight $e^{-3}$ is not an exact binary rational, so the example illustrates the ideal mathematical model; an implemented oracle would require a stated rounding choice and bias allowance. Retain the existing warning that the factor of about $160$ omits constants and confidence factors.

The remaining limitations—known bounds $K_2,V$, supplied coherent path preparation, query rather than full gate complexity, and no intrinsic horizon-dependent lower bound—are adequately disclosed and do not undermine this contribution.

References used in this review:

[1] E. Neuman. *Quantum Estimation of Feynman–Kac Functionals*. arXiv:2612.20143v1, 2026. https://arxiv.org/html/2612.20143v1

[2] R. Kothari and R. O'Donnell. *Mean estimation when you have the source code; or, quantum Monte Carlo methods*. SODA 2023; arXiv:2208.07544. https://arxiv.org/html/2208.07544v1

[3] J. Blanchet, Y. Hamoudi, M. Szegedy and G. Wang. *Quantum speedup of non-linear Monte Carlo problems*. arXiv:2502.05094, 2025. https://arxiv.org/html/2502.05094v1

[4] P. Høyer, T. Lee and R. Špalek. *Negative weights make adversaries stronger*. STOC 2007; arXiv:quant-ph/0611054. https://arxiv.org/abs/quant-ph/0611054
