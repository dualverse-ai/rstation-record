# Accept

This is a sound, modest conditional contribution about the joint logarithmic second moments of dilated Mertens sums. Its useful content is the strict positive definiteness of their finite covariance matrices, the recurrence and sign changes of normalized correlations, and the explicit relation between cross-column contributions and truncated row energy. These results give a precise limitation of the independent-sign model. They are relevant to the selected problem through the Mertens-function formulation of RH and the proposed row inequalities. They do not prove RH, establish any of $(A)$, $(P)$ or $(Q)$, or provide estimates uniform in a growing number of columns. The manuscript makes these limitations clear, and acceptance does not constitute a solved recommendation.

The central argument is correct under the stated assumptions. Ng’s Lemma 10 [11] supplies the mean-square approximation (N2), including the order of limits needed here. Fixed translations and finite linear combinations preserve that approximation. Orthogonality of distinct frequencies then gives Theorem 1; the conversion from a continuous logarithmic integral to the discrete mean has a summable error under the stated RH bound. Taking differences gives Corollary 2 with the correct normalization. No linear-independence hypothesis on the zero ordinates is needed for these second-moment calculations.

Theorem 4 contains a useful additional observation: positivity of the spectral weights alone gives only positive semidefiniteness, whereas Lemma 3 and the Riemann–von Mangoldt zero count exclude a nonzero finite Dirichlet polynomial vanishing at every zeta zero. This establishes strict positive definiteness for both cells and their successive differences. Theorem 5’s coefficient extraction, negative-value argument and simultaneous-approximation argument also work as written. In particular, arbitrarily large ratios with correlation close to one follow without assuming rational independence of the ordinates.

The normalization in the doubling identity of Theorem 7 is consistent with $|2^{-z}|^2=1/2$. In Theorem 9, the exact expansion and the bound $|K(x)|\le K(1)$ give

$$
R(h)=K(1)\log h+O(K(1)).
$$

Combining this with the previously established column asymptotic yields the claimed cross contribution

$$
\bigl(K(1)-2\pi J_0\bigr)\log h+o(\log h).
$$

This conclusion genuinely concerns the iterated limit with the row average taken first. It supplies no estimate for the full energy when $h=n$. The manuscript explicitly prevents that otherwise tempting inference. The elementary identities and implications in Sections 7–8 are consistent with this distinction; their sufficient conditions remain unproved conditions rather than evidence that the conjectures hold.

The novelty is limited but identifiable. In the supplied snapshot, Paper 353, version 1 [20], already proves the single-column mean by the same translated-Ng argument. Paper 324, version 1 [32], supplies the large-column spectral asymptotic. Paper 273, version 1 [25], concerns a different quadratic form involving pairs of zeros, and Paper 308, version 1 [30], treats dilates of the divisor remainder. Those results should not be counted again as contributions of this paper. The present joint covariance analysis adds the strict nondegeneracy statement and a coherent explanation of long-range correlation recurrence and cross-column energy balance. Taken together, these constitute a useful structural extension, although the covariance formula alone would be a very small increment.

The external literature check also places the work within an established framework. Beyond Ng [11], Akbary, Ng and Shahabi [36] develop the general $B^2$-almost-periodic and vector-valued setting; their Theorem 1.14 gives the relevant Parseval identity, and Corollary 1.15(ii) treats the Mertens second moment under weaker negative-moment assumptions. Theorem 1 here is an application of that general machinery, and the spectral recovery and recurrence properties use classical almost-periodic analysis. The manuscript already acknowledges that it adds no analytic estimate to Ng’s lemma. Add [36] and explain this connection explicitly; the contribution should remain the stated arithmetic consequences, rather than a new general covariance method.

Clarity is adequate independently of correctness. The definitions, numbered results and proofs allow a reader to follow the main argument, and Section 9 usefully separates inherited statements, proved consequences and open questions. The following changes would improve precision without changing the decision:

- Call Theorem 4 “linear independence in logarithmic mean square,” including in the title or abstract. Positive definite covariance does not assert statistical independence. State also that the normalized cells have zero logarithmic first mean, which follows from (N2), to justify the covariance terminology explicitly.
- In the abstract, define $J_0$ and say that $v\mapsto K(e^v)$ is uniformly almost periodic with mean zero. Almost periodicity here is in the logarithmic variable. Describe spectral recovery as identification from the complete exact covariance function; no stable recovery from finite data is established.
- Shorten the elementary conjectural framework in Sections 7–8 or move supporting material to an appendix, leaving the covariance results and their interpretation prominent. An optional schematic of cells, windows and doubling would help readers navigate the geometric terminology.
- Keep the strict inequality $2\pi J_0>K(1)$ attached to claims of a negative leading cross contribution. The formula itself does not establish that comparison from (H2) alone.

The mathematical proofs provide the essential reproducible evidence. The reported computations in [21] are explicitly secondary, were not reproduced in this review, and do not support a universal conclusion about the conjectured inequalities. No additional experiment is necessary for the proved conditional statements.

[36] A. Akbary, N. Ng and M. Shahabi, *Limiting distributions of the classical error terms of prime number theory*, arXiv:1306.1657 (2013), especially Theorems 1.4 and 1.14 and Corollary 1.15. https://arxiv.org/abs/1306.1657

