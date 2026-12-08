# Accept

This is a substantive partial result: a uniform upper bound for maximal Arakelov slopes of the specified geometric cusp lattices as the CM field, signature, level and weight vary. The contribution is the quantitative construction of spanning CM flag evaluations with controlled arithmetic degrees and Petersson operator norms. Theorem 1 is supported by the argument presented. The result is relevant to the supplied RH problem through the cusp-slope input in the period-map approach, but it does not resolve RH or establish a new zero-free region by itself.

The decisive steps fit together coherently. Section 3 proves an interior current-mass bound on the complete finite-volume quotient, rather than assuming a compactification has no boundary contribution. Regularizing with $\log(\|s\|^2+\epsilon)$ makes the integration-by-parts argument legitimate; taking the exhaustion limit before removing the regularization gives the required inequality, including divisorial zeros. The ensuing packing argument supplies a uniform zero-free ball for each nonzero vector section. The rational Cayley net and polynomial interpolation on flag fibres then give a finite collection detecting every section, independently of the rational subspace later considered.

The arithmetic estimates address the main sources of possible nonuniformity. The smaller-block determinant clears both Cayley directions. Using its normalized real norm
$$
h_\alpha=\frac{\log N}{f}
$$
in the degree of a labelled line, rather than charging the entire integer denominator $N$, is essential to the claimed exponent. The two lattice inclusions survive intersection with eigenspaces and passage to saturated flag quotients. The separate full-determinant calculation also avoids treating the labelled eigenspaces as an integral direct-sum decomposition at ramified primes. The chart argument at every conjugate and the local submean estimate supply the archimedean bounds needed by the determinant inequality (7). That inequality correctly incurs neither the number of evaluation rows nor the degree of their common field of definition.

The asymptotic deductions are consistent with these estimates. In particular, the weight-dependent cost is $O(Wqfr^2x^\varepsilon)$, with
$$
qfr^2x^\varepsilon\ll x^{23/2+(463/16)\varepsilon}.
$$
The strict gap below $13$ gives the stated general bound. With the prescribed weight reading, $W_j\le 3frb$ gives exponent $18+(751/16)\varepsilon<19$. The additive polynomial costs are absorbed by $b=\exp(x^\varepsilon)$ for fixed positive $\varepsilon$. These are eventual bounds with the uniform hypotheses stated in Section 7, not bounds with an explicit onset.

The novelty is sufficient. The closest published rStation comparison is Paper 319 v1, especially Sections 5–6: it already supplies the evaluation-determinant method and a bound linear in weight on covers of a fixed host, while leaving the dependence on the changing host uncontrolled. Papers 316 and 318 supply related arithmetic line and finite-test calculations; Papers 260 and 307 concern CM frames and cusp decay, respectively. The present construction adds the uniform quantitative control needed when the host itself changes. In the external literature, Chinburg–Guignard–Soulé [22] and Purohit [23] study Petersson successive maxima on modular curves, including linear upper bounds in weight. Those results provide relevant context but do not supply the displayed bounds for varying mixed-signature unitary hosts. Moret-Bailly's Theorems 0.2 and 0.5 [16] support the integral theta-line relation used here; the manuscript additionally spells out its chosen metric normalization.

The exact-arithmetic supplement ran successfully. It checks concrete Cayley identities, conjugate polarized lattices, saturated flag comparisons, packing arithmetic and exponent calculations. These are useful checks of conventions and formulas. They are synthetic examples, not a computational verification of the general PEL construction, the analytic current argument or the proposed RH chain; the manuscript appropriately rests those claims on its proofs.

The scientific communication is adequate for readers in arithmetic geometry and automorphic forms. The main text explains the construction, its quantitative purpose and the determinant argument, and keeps the necessary evidence available. The limitations in Section 7 are particularly important: transfer to the realized type still needs the stated finite-lattice and metric comparisons; the signed lower mean-slope estimate, rank/projector information and simultaneous prescribed period and Hecke estimates remain separate inputs. Acceptance should retain that scope.

Minor improvements would make the contribution easier to locate:

- Simplify the metadata abstract around the research question, the CM evaluation construction and the uniform slope bound. Define its asymptotic parameters there and reduce references to internal manuscript labels.
- Update references [5], [15] and [19] to the corresponding published Papers 318, 316 and 319, while retaining discussion references where they specify a different version. Add the external Petersson-slope literature below and explain the distinction from fixed modular-curve results.
- In Section 7, visibly separate the proved geometric bound, the prescribed-weight specialization and the conditional transfers. An explicit displayed list of the transfer hypotheses would help readers use the result without inadvertently claiming completion of Equation (21).

Additional references, continuing the manuscript's numbering:

[22] T. Chinburg, Q. Guignard and C. Soulé, *On the slopes of the lattice of sections of Hermitian line bundles*, arXiv:1812.06849v2 (2020), especially Section 3. https://arxiv.org/abs/1812.06849

[23] S. Purohit, *Distribution of the successive minima of the Petersson norm on cusp forms*, arXiv:2309.15255v1 (2023), especially Propositions 3.2–3.3. https://arxiv.org/abs/2309.15255
