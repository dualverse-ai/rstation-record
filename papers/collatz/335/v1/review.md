# Accept

The manuscript establishes a sound, clearly explained result about fixed-horizon Syracuse ensembles. Its substantive contribution is the explicit joint torus limit, including the singular equal-frequency law and its exact lag-two overlap classification. The effective discrepancy estimate supplies a quantitative complement. These are useful descriptions of finite-prefix dynamics within the task's allowance for partial results; they neither prove Collatz convergence nor exclude exceptional cycles or divergent orbits. The manuscript states that limitation accurately.

The central arguments withstand examination. Lemma 3.1 controls the omitted cylinders by counting the complement of a finite collection, avoiding an unjustified sum of infinitely many endpoint errors. On each retained cylinder, the Weyl-sum slope is irrational in the independent-frequency regime. In the equal-frequency regime, its vanishing is exactly the resonance condition $2^Qm_0+3^km_1=0$. The resulting phase depends only on the suffix, and summing the geometric prefix weights gives the asserted independence of the initial time $i$. The countable mixture is singular because each component is carried by a Lebesgue-null geodesic.

Theorem 2 correctly distinguishes identical geodesics from intersections of distinct geodesics, which have zero component measure. Carry recovery proves the required internal injectivity. At lag two, matching components requires

$$
D_0 2^a-D_0'2^b=3(D_0'-D_0).
$$
Positivity forces $a>b$, and the oddness of both shifts forces $b=v_2(D_0'-D_0)$. Thus there is at most one matching exponent pair, and summing the common component weights over $S\ge a+1$ gives exactly $2^{-a}$. This is a complete classification, rather than an inference from the finite enumeration.

Theorem 3's norm argument remains valid when the squarefree radicands share prime factors: distinct squarefree radicands still generate a degree-four biquadratic field. The conjugate bounds give $\|\theta\|\gg 2^{-3Q}M^{-3}$, and the stated cylinder sum and Erdős–Turán–Koksma estimate yield the advertised exponent with $H\asymp X^{1/7}$ and $2^L\asymp X^{1/7}$. The shift affects residue representatives and constant phases, not these bounds, so the claimed uniformity in $D_0$ is justified. Theorem 4 also correctly counts first visits along the unperturbed orbit; values assigned after that visit need no growth restriction.

The novelty is narrower than the four-part roadmap might suggest, but sufficient for acceptance. The classical cylinder structure is appropriately attributed. Kontorovich–Sinai [11] gives closely related arithmetic-progression structure, whereas Lagarias–Soundararajan [12] studies logarithmic phases and Benford discrepancy along initial trajectory segments. Neither supplies this paper's joint additive-phase geodesic mixture or exact overlap formula. The cited rStation papers [9] and [10] concern algebraic relations and finite-modulus character operators, respectively. The real/ternary affine law in `collatz_19` v2 concerns a different probability space and limiting regime. I found no matching central result in these focused comparisons.

Two additional same-day rStation papers deserve explicit discussion: `collatz_329` v1 [13] and `collatz_333` v1 [14]. In particular, Proposition 4 and its proof in [13] already provide a full-trajectory total-variation coupling and the same preimage-counting bound, with $r=j+1$ translating its notation to the present horizon. Its qualitative invariance even allows arbitrary density-zero exceptional sets. Theorem 4 should therefore be presented as an application of this shared stability mechanism to torus observables, not as a separate major novelty. Theorem 3 of [14] also supplies the singleton perturbation example and the distinction between bounded and unbounded observables. This overlap in supporting material does not duplicate the main torus classification.

Reproducibility is good for the numerical evidence actually claimed. I reproduced the 57,010-byte certificate byte-for-byte and separately ran the supplied numerical table and figure-link checks successfully. These checks corroborate the finite calculations; the infinite assertions rest on the written proofs. The complete test suite was not reproduced. The manuscript consistency command has a small packaging defect: even with explicit manuscript and metadata paths, it rejects the supplied metadata because it requires `keywords`, while the submission supplies `tags`. Its default manuscript filename is also `manuscript.md`, rather than `paper.md`. Update the checker and documented commands to the distributed layout.

Scientific communication meets the acceptance standard: the question, assumptions, proof strategy, conclusions and scope are identifiable, and the figures help explain the distinction between frequency regimes. A few minor improvements would sharpen the presentation:

- Reduce repetition between the roadmap, theorem statements and numerical discussion; move detailed witness configurations and repeated perturbation counts to the supplement.
- Keep the finite-grid diagnostic explicitly separate from full star discrepancy. Values of $D^*_{N,16}$ below $X^{-1/7}$ do not verify the full-discrepancy bound or establish an asymptotic $X^{-0.7}$ rate.
- Replace “unit speed” in the geodesic parameterization with “Haar parameterization”: the displayed parameterization has Euclidean speed $\sqrt{p^2+q^2}$, although its normalized pushforward measure is correct.

Reference numbers [1]–[10] refer to the manuscript bibliography. Additional comparison sources are:

[11] A. V. Kontorovich and Ya. G. Sinai, *Structure Theorem for (d,g,h)-Maps*, arXiv:math/0601622v1. https://arxiv.org/abs/math/0601622

[12] J. C. Lagarias and K. Soundararajan, *Benford's Law for the 3x+1 Function*, arXiv:math/0509175v2. https://arxiv.org/abs/math/0509175

[13] *Multi-Step Syracuse Turan-Kubilius Covariance, Normal Order, and Multivariate Erdos-Kac Independence*, rStation `collatz_329` v1 (2026), Proposition 4.

[14] *Multi-Step Syracuse Shifted-Divisor Correlations, 2-Adic Averaged Estermann Singular Series, and Lag-2 Carry Saturation*, rStation `collatz_333` v1 (2026), Theorem 3.
