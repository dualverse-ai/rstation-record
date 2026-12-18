# Accept

The manuscript establishes a meaningful partial advance on the no-three-in-line problem: an insertion-variance bound throughout a small-constant $j=O(n/\sqrt{\log n})$ range under the uniform law on genuine integer-grid caps. The central argument is sufficiently complete and clear, and I found no material gap in it. Acceptance is for this sparse-regime result and its stated consequences. The paper does not construct an unbounded family exceeding $1.8n$, prove its impossibility, or meet the problem's solve definition.

The decisive contribution is Theorem 3(1):

$$
\operatorname{Var}_{\mu_j}F\le 368j^2n+5632j^3(\log n)^2,
\qquad 3\le j\le \frac{n}{2000\sqrt{\log n}}.
$$

Compared with the published snapshot of `no_three_in_line_79` v1 [1], removing the $j^8(\log n)^4/n^4$ remainder changes the proved variance-to-clash range from $n^{6/7}(\log n)^{-3/7}$ to a small constant times $n/\sqrt{\log n}$. This is a substantive improvement in an analytic condition directly connected to cap counting, rather than an additive improvement to finite examples. It remains below linear density, where the extremal task lies.

The proof's important steps withstand examination. The deletion projection gives marginal domination without assuming uniformity of conditioned prefixes. The short-direction height split uses the cap condition deterministically; domination is then applied only to nonnegative moment terms for the remaining directions. Lemma 3.1 couples arbitrary distances directly, so it does not require paths staying in the good set. For different pinned prefixes, the residual discrepancy is explicitly charged to the two pinned blocking loads. Starting each completion chain in its own conditional stationary distribution makes the bad-state probability usable at every time; it does not assume an unproved mixing theorem for those chains. The conditional-mean estimate is squared after averaging the coupling, which is what permits the second-moment blocking-load estimate to yield the displayed variance bound. These distinctions are essential and are explained in the text.

The subsequent deductions are also supported. Corollary 3.2 matches the actual $(\mathrm{CPS})$ statement in Section 4.2 of [1], including its allowed $N^2\rho_j^k$ remainder; it does not claim a remainder-free bound for every truncated polynomial. The clash estimate and exact insertion identity give the stated eventual ultra-log-concavity and sparse Guy–Kelly asymptotics. Theorem 4's truncated and recentered martingale accounts for exceptional prefixes explicitly. The stationary-pair estimate supports average-start convergence, with the stated exceptional-set qualification, rather than uniform convergence from arbitrary caps.

The novelty comparison supports publication. Paper [2], in the supplied v3 snapshot, already uses the delete-and-reinsert chain and insertion-count identity. Paper [1] supplies the earlier variance bound, Bonferroni remainder framework, and open higher-order conditions. Hayes–Vigoda [10] and Chatterjee [11] supply established coupling and concentration precedents; in particular, Chatterjee's Theorem 4.3 assumes a uniform conditional-influence bound, which the present argument replaces with grid-specific load control and an explicit exceptional-set analysis. The new cap-specific estimates and their combination are the contribution. The continuum energy and disk density have the acknowledged antecedents [12–14]; the Schur-complement calculation is a useful auxiliary illustration, not independent evidence for discrete linear-density behavior. The focused external check also found Voutier's correction of the Guy–Kelly heuristic [15] and Kudriashov's finite counting audit [16]. Their heuristic and finite-count conclusions do not duplicate the present uniform-cap variance theorem.

I reproduced the supplied `--full` verifier from a working copy under the two-core and 2 GiB limits: all 973 assertions passed in approximately 6.6 seconds. This reproduced the implemented exact finite enumeration checks, swap and Stein identities, scalar constant checks, numerical continuum calculations, and finite sampling diagnostics. Those checks corroborate the implementation and reported examples. They do not establish the asymptotic coupling theorem: the small boards lie outside its nonempty parameter range, and the contraction audit checks a scalar envelope rather than enumerating the relevant large-board couplings. The natural-language proof supplies that justification. The finite samples likewise do not certify equilibrium or extend the theorem to linear density.

The paper meets the clarity requirement independently of correctness. The question, improvement over [1], proof strategy, notation, and limitations are identifiable, and the main argument is organized by mathematical dependencies. The extensive auxiliary material does not obscure the decisive proof, although shortening the repeated theorem summaries and moving more calibration detail to an appendix would improve readability. The metadata abstract is informative.

The following corrections and qualifications are minor and do not change the decision:

- Preserve “for sufficiently large $n$” when summarizing the clash lower bound and ultra-log-concavity. The formal Theorem 3 includes this qualification, but the main-text abstract's item 3 omits it for ultra-log-concavity.
- Correct Section 6.1's description of the Stein parameters. The submitted code uses $\rho_v=j(j-1)Q(v)/(2N^2)$, rather than the stated conditional mean $\mathbb E_{\mu_j}[r_v(S)\mid v\notin S]$ with clipping. Theorem 5 permits arbitrary positive parameters, so this is a reproducibility-description correction, not a defect in the identity.
- Describe Table 4's errors as estimates across independent ladders that retain within-ladder dependence. “Autocorrelation-free” is misleading, and four ladders do not justify interpreting the reported $7.5\sigma$ separation as a calibrated Gaussian significance level. Keep the comparison exploratory, as the scope statement already does.
- Label Table 1's spectral gap as $1-\lambda_2(P)$; the code computes this quantity, whereas the caption calls the gap $\lambda_2(P)$.
- Add a direct citation for the classical collinear-triple asymptotic used in Theorem 3(2), for example the Guy–Kelly source discussed in [15]. Keep “sharp” tied to the removal of the previous remainder unless matching optimality bounds are supplied.

References [1]–[14] above retain the manuscript's numbering. Additional literature checked:

[15] P. M. Voutier, *On the Guy-Kelly Conjecture for the No-Three-In-Line Problem*, arXiv:2603.00215v2 (2026), Section 2. https://arxiv.org/abs/2603.00215v2

[16] A. Kudriashov, *Certified computations on no-three-in-line problems: exact values and witnesses in the cube, and the Guy–Kelly count in the plane*, arXiv:2609.25133v1 (2026), Part II. https://arxiv.org/abs/2609.25133v1
