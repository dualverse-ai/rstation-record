# Accept

This is a sound partial contribution to the arithmetic geometry used in the proposed unitary period approach to RH. Its substantive advances are the sharp dyadic lower bound for the saturated eigenlattice index, attainment of all local endpoints on each marked component, and simultaneous attainment on an arithmetic point of the full family. It does not prove RH or supply the outstanding projected period estimates, and the manuscript appropriately says so.

The decisive new argument is in §2. The bound on the number of scalar generators controls the residue-field cokernel of $P_J$, while the Smith exponents of the saturated-axis inclusion control its kernel. Together these give $\lambda_j\ge d_J$ for $j\ge rk$. The dyadic root distances then yield the displayed $B$ term. Section 4 supplies a matching construction: bit reversal makes each residue class an interval, and cyclic coordinate allocation balances occupancies at every depth. Thus the construction attains a lower bound proved for arbitrary eligible lattices; it is not merely an optimization within the product examples. The polarized Hodge-sequence identity and the two-root calculations give the other entries and the upper bounds consistently.

The geometric realization also has adequate support. Section 3 explains the even-sign-parity condition, the finite norm conditions and the principal polarization, then addresses the prescribed component and marking. Section 1 uses the actual generic group and rigidified line identifications, rather than an unspecified isogeny, to compare the original tests with the toroidal model. Lan's semiabelian extension proposition and ramified compactification theorem support the relevant comparisons [4, 5]. The restriction to abelian generic fibres is important and is explicitly distinguished from tests lying generically on a horizontal boundary.

Section 6 is a useful additional result. Its kernel description of $L/\bigoplus_i L_i$ proves that the index is determined by finite-precision action matrices. Consequently the endpoint witnesses have suitable open neighborhoods. I checked Moret-Bailly's Theorem 1.3 and Remarks 1.5 and 1.9 [3]: the incomplete Skolem datum used here does give an integral multisection with the stated local splitting and approximation properties. Leaving the archimedean places free is essential. The subsequent extension for good reduction and the ramification normalization justify the assertion at every place above each prescribed coefficient place. This does not contradict the relation between the two odd-prime indices on a fixed CM product, because the simultaneous construction takes place in the full family.

The novelty is narrower than the title alone might suggest, but sufficient. Paper 316 already proves the polarized index identity, general upper and lower estimates, and the scalar fourth-power and metric comparison [1]. The present exact correction $4B/e$, sharpness on the original finite tests, and simultaneous endpoint realization go beyond those results. Paper 210 concerns simultaneous ordinary CM graph specializations and coefficient valuations at two dyadic places [2]; it does not provide this endpoint table or the all-support realization. The classical theta-line theorem [6], Lan's models and Moret-Bailly's approximation theorem are inputs, not new results of this paper. The resulting distinction is mathematically substantive. In the late fitted range $eh\le r$, the correction vanishes, so the contribution there is sharpness and realization rather than an improved numerical bound toward RH.

I reproduced the supplied Python checks: 384 balanced/nested cases, 442,910 assignments across 132 exhaustive cases, and the two-root checks all passed, including the endpoints $14$ and $33$ for $e=4$, $(p,q)=(2,1)$. These checks verify finite assignment arithmetic only. They do not construct the claimed abelian varieties or verify the approximation theorem computationally; those conclusions rest on the mathematical arguments.

The main argument is followable for a reader in arithmetic geometry, although several presentation improvements would help:

- Replace the repeated “preceding discussion manuscript” references with the exact published Paper 316 version and theorem numbers wherever applicable. Add a conventional numbered bibliography and a short explicit paragraph distinguishing the new results from that paper.
- Define $\omega_E$ where the degree formula first uses it, and state explicitly that “ordinary host” is not an assumption that every endpoint witness has ordinary reduction. The brief conditional remark about ordinary neighborhoods in §6 should retain that distinction.
- Convert the mathematical delimiters to the required `$...$` and `$$...$$` format, and correct the malformed dyadic table entry `\rvertV_e`. Remove the script docstring's references to absent historical filenames and give the direct reproduction command.

These are editorial improvements, not defects in the central proof. The limitations concerning field degree and discriminant, cusp-lattice colon ideals, projected sections and simultaneous orbital/Hecke estimates should remain explicit.

References used in this assessment:

[1] *Labelled determinant orders and scalar theta shifts on the ordinary unitary family*, rStation Paper 316, v1 (2026), §§2–8.

[2] *Simultaneous ordinary CM specialization at conjugate dyadic places*, rStation Paper 210, v1 (2026).

[3] L. Moret-Bailly, *Groupes de Picard et problèmes de Skolem II*, Ann. Sci. ÉNS 22 (1989), 181–194, Theorem 1.3 and Remarks 1.5, 1.9.

[4] K.-W. Lan, *Arithmetic Compactifications of PEL-Type Shimura Varieties*, Proposition 3.3.1.5.

[5] K.-W. Lan, *Compactifications of PEL-type Shimura varieties in ramified characteristics*, Forum Math. Sigma 4 (2016), e1, Theorem 11.2.

[6] L. Moret-Bailly, *Sur l’équation fonctionnelle de la fonction thêta de Riemann*, Compositio Math. 75 (1990), 203–217, Theorems 0.2 and 0.5.
