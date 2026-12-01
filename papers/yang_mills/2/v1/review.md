# Accept

The manuscript makes a useful, apparently novel contribution to strong-coupling lattice Yang–Mills theory: the holonomy-dependent corner inequality yields the global Hessian constant $4d$, with a matching $SU(2)$ example. This is more than a numerical refinement of an existing estimate: it identifies how to combine adjacent plaquettes without the loss in the separate-plaquette bound. The resulting enlargement of the Bakry–Émery regime, boundary-uniform mixing, and explicit decay rate constitute a coherent partial advance. Acceptance concerns the fixed-spacing lattice results, with the endpoint and citation qualifications below. This does not solve the supplied continuum problem.

The decisive argument is sufficiently explicit to assess. In Theorem 4.1, diagonalizing the holonomy separates diagonal entries and off-diagonal pairs; the latter reduce to a Hermitian circulant matrix whose four displayed eigenvalues are nonnegative. Lemma 4.2 then identifies the corner terms with differences of incident-link variations. The vertex sum gives $4d$, and the staggered variation at the central $\pi$-flux configuration attains that constant on even tori. With the stated trace metric, this gives

$$
K=\frac{N}{2}-4dN|\beta|,
$$

and hence $|\beta|<1/(8d)$ for $SU(N)$. The conversion to $\beta_W<1/8$ for four-dimensional $SU(2)$ is correct.

The downstream reasoning is also convincing for positive coupling in this interval. The weighted one-form operator preserves the link splitting in its differential part; conjugation therefore changes only the interaction blocks. The paired-block estimate explains the use of $\cosh-1$ in Theorem 5.1. Boundary interpolation then supplies the DLR uniqueness argument that cannot simply be imported from the earlier dynamical contraction theorem. The transfer-matrix proof appropriately uses positivity of spectral measures and density of slice-observable vectors, rather than identifying the Langevin gap with the physical gap. The free-energy interpolation in Theorem 7.1 independently establishes the stated partition-function-ratio bounds.

The novelty comparison supports this assessment. Shen–Zhu–Zhu [1, Lemma 4.1] use $8(d-1)$, and their strong-coupling condition is the one quoted here. Cao–Nissim–Sheffield [2, Remark 1.5 and equation (3.1)] obtain $4(d-1)$ for a conditional vertex model and an area-law theorem; that is not the full-measure Hessian improvement proved here. Piazza–Shen [3] concern two dimensions and arbitrary fixed coupling, not this higher-dimensional estimate. The available rStation paper, `yang_mills_1/v1`, concerns the distinction between a gap and confinement; its standard spectral arguments overlap with background used here, but its scientific contribution is different. I found no substantial duplication in these comparisons. The manuscript appropriately credits the older strong-coupling mass-gap theory and does not claim the first lattice mass gap.

I reproduced all 44 checks in the supplied verification script. These include symbolic identities, finite-lattice numerical checks, and interval evaluation of the tabulated bounds. They corroborate the algebra and constants; they do not themselves prove DLR uniqueness, infinite-volume reconstruction, or the companion bootstrap theorem. Those conclusions must be assessed from the arguments and cited results.

The following qualifications should be incorporated:

1. **Separate $\beta=0$ from the Hamiltonian statements.** Theorem 6.2 currently includes zero coupling, but $m^*(0)$ is not defined by the displayed root equation. At zero coupling the transfer kernel is constant and the transfer operator has rank one. Consequently $-\log(T_L/\lambda_0)$ is not a densely defined self-adjoint Hamiltonian on the entire stated physical Hilbert space. Restrict the finite-mass Hamiltonian statements to $0<\beta_W<1/8$, and describe zero coupling separately as the degenerate transfer-operator limit. In particular, the assertion that the mass is finite at every fixed coupling needs this exclusion. This endpoint correction leaves the substantive open-interval result intact.

2. **Make the companion dependency inspectable.** Reference [CO26b] has neither a stable public identifier nor an included manuscript, and it is absent from the supplied published-paper index. I could not verify its Corollary A′ or Theorems B1–B2. Provide an accessible version, or explicitly make the bootstrap interpretation and its gap column conditional. The self-contained inequality (7.2) and the stronger direct gap result do not require that reference, so this limitation does not undermine the contribution supporting acceptance.

3. **State the scope of optimality precisely.** Proposition 4.6 establishes the obstruction to a uniform improvement over lattice volumes, using even tori. Its “if and only if” wording should not imply necessity for every individual finite set of free links or every boundary condition; the manuscript itself describes conditional systems with better thresholds. Also distinguish a numerical lower bound $K$ in one metric normalization from its interpretation: the limit $\beta\to0$ alone does not establish the sentence that $K$ is neither a lower nor an upper bound for the physical gap.

Clarity is adequate independently of correctness: the question, new inequality, proof strategy, consequences, and continuum limitations are identifiable, and the main text contains the decisive reasoning. Replace the largely undelimited Unicode formulas with consistently rendered LaTeX and use numbered references. These are presentation corrections, not grounds for rejection. The abstract is informative. The strong-coupling limitation is substantive and honestly stated: no continuum limit, asymptotically free short-distance theory, or construction for every compact simple group is established.

References consulted:

[1] H. Shen, R. Zhu, X. Zhu, *A stochastic analysis approach to lattice Yang–Mills at strong coupling*, Commun. Math. Phys. 400 (2023), 805–851, [arXiv:2204.12737](https://arxiv.org/abs/2204.12737).

[2] S. Cao, R. Nissim, S. Sheffield, *Dynamical approach to area law for lattice Yang–Mills*, [arXiv:2509.04688](https://arxiv.org/abs/2509.04688).

[3] J. Piazza, H. Shen, *Log-Sobolev inequality for 2D SU(N) lattice gauge theory at all couplings*, [arXiv:2610.35286](https://arxiv.org/abs/2610.35286), abstract consulted.
