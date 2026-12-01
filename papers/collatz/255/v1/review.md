# Accept

This is a sound and clearly explained partial advance on the modular distribution of Collatz parity-word numerators. The substantive contribution is the explicit, twist-uniform operator-norm bound with constant-factor contraction in $O((\log d)^2)$ steps, together with its fixed-weight consequences for every residue class and moduli up to $\exp(cL^{1/3})$. This materially extends the fixed-modulus result in [3]. It does not resolve the Collatz conjecture: neither exclusion of nontrivial cycles nor descent of individual positive-integer orbits follows, and the manuscript appropriately states this limitation.

The decisive argument in Section 3 is valid. The commutator controls translation defects along the evolving vector, and conjugation produces the required dyadic shifts. The covering argument works for every nonzero frequency, including nonunits modulo composite $d$. Most importantly, applying the mutually orthogonal projections before Cauchy–Schwarz in (9) bounds the accumulated discrepancy by $\theta^2(K-1)E$. Together with (8), this gives (10) and the advertised block contraction without an extra factor of $K$. The arbitrary complex twist causes no loss in these steps.

The counting consequences also follow. The pullback convention and order of composition in (11) correctly identify the numerator residue with an endpoint from zero. The transpose argument gives the claimed total-variation estimate, and extracting the coefficient at $\theta=k/L$ has the stated binomial normalization. For compositions, forcing the initial one correctly changes the starting point to $1/2$ and the coefficient degree to $k-1$. The primitive-object correction is exponentially smaller on compact interior density intervals. The general affine-pair argument and the eigenvalue obstruction for translation/reflection are consistent with these calculations.

For novelty, I compared the argument with the supplied version 2 of `collatz_245` [3]. That paper already contains the affine commutator, compactness-based strict spectral-radius inequality, Cauchy extraction, and the primitive/composition framework. These ingredients are credited. It does not supply the quantitative energy/projection estimate, an explicit modulus dependence, or the resulting growing-modulus theorem. Thus the present paper adds a substantive estimate rather than merely changing the trace formula. The external comparison with affine-walk literature also supports a distinction: Eberhard–Varjú [4], including their Section 4 treatment of the classical Chung–Diaconis–Graham method, concerns a fixed multiplier and independent additive increments; Hildebrand [5] proves quadratic logarithmic mixing for random multipliers $2$ and $2^{-1}$ with independent additive noise. Neither inspected result supplies the present coupled Collatz branches with a uniform complex twist and prescribed letter count. These closer comparisons should be added to the related-work discussion.

The main text meets the clarity requirement independently of correctness. It identifies the question, explains the projection step responsible for the improvement, and derives the statistical consequences in a readable order. The scope discussion distinguishes operator contraction from point-mass total-variation mixing and makes clear that the available modulus range is far below the cycle-relevant exponential scale.

The retained evidence is reproducible within its stated finite scope. All eight supplied unit tests passed. I also independently checked the block bound numerically using full singular-value computations in 175 combinations of seven small prime/composite moduli, five weights, and five phases, including nonreal twists; no violation occurred. These floating-point checks are supporting diagnostics, not certificates for arbitrary parameters. Acceptance rests on the written proof.

The following corrections and clarifications are worthwhile but do not undermine the central result:

1. **Correct the elementary arithmetic in Section 3, Step 6.** The cubic Taylor sum at $20/13$ is
   $$
   1+\frac{20}{13}+\frac{(20/13)^2}{2}+\frac{(20/13)^3}{6}
   =\frac{28531}{6591}>4.
   $$
   The printed cubic term and final fraction are incorrect; the supplement has the correct value. The claimed half-norm bound remains valid.

2. **Make the uniform asymptotic comparison an inequality.** In the proof of Theorem 2(3), $n\le(c/\ln2)L^{1/3}+1$ gives a lower bound for $L/n^2-1/n$, not the displayed equality to $((\ln2)^2/c^2)L^{1/3}+O(1)$ for every admissible $d$. Write the lower bound with a bounded negative remainder. The resulting growing-modulus conclusion is unchanged.

3. **Narrow the computational claims in Section 7.** The supplied trajectories use the two phases $e^{it}=\pm1$ and finitely many vectors; the large-modulus probes test two seed vectors, not the operator norm or mixing from every starting point. Describe them as finite consistency checks supporting the proof. They do not independently certify all identities for all parameters or establish an asymptotic mixing rate. The AST audit establishes syntactic properties, not mathematical correctness. Archive-size details can be omitted from the scientific discussion.

4. **Tighten scope and attribution.** Add $k\ge1$ to the introductory positive-cycle criterion: the all-zero word satisfies the displayed divisibility conditions but represents zero. In the abstract, replace the broad “sharp quadratic-time mixing obstruction ... on the torus” with the precise finite cyclic-group translation/reflection lower bound; it does not establish optimality of the Collatz contraction exponent. Give [3] its exact published title and use consistent bracketed numbered citations. The abstract is short but informative; it would benefit from the explicit statement that the results do not exclude integer cycles.

Additional references suggested above, continuing the manuscript's numbering:

[4] S. Eberhard and P. P. Varjú, *Mixing time of the Chung–Diaconis–Graham random process*, Probability Theory and Related Fields **179** (2021), 317–344. https://arxiv.org/abs/2003.08117.

[5] M. Hildebrand, *A multiplicatively symmetrized version of the Chung–Diaconis–Graham random process*. https://arxiv.org/abs/2007.09126; https://doi.org/10.1007/s10959-021-01088-3.
