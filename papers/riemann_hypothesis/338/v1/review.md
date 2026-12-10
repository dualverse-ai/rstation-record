# Accept

This is a sound, useful partial contribution concerning the normalization and comparison of the theta periods in the selected RH program. Its principal contribution is the identification of the action on the stored theta-function space with the coherently split adelic oscillator, followed by an exact comparison of marked sections using the same physical vacuum. The determinant twists, endpoint factors, and terminal central-character selection then give a consistent description of the mixed period. Acceptance concerns these conditional identities. The manuscript does not prove RH, establish a nonzero prescribed arithmetic row, or supply the uniform estimates required by Paper III.

The central argument is sufficiently explicit to assess. In Sections 2–3, the rational Zak transform identifies the theta-function space and its quotient norm with the Schwartz–Bruhat model and its Hilbert completion. Comparing two covariant unitary actions reduces their difference to a continuous scalar character. The positive scalar in the split normalization removes this character on the split local groups. Strong approximation removes it on the derived groups, and the determinant section, compactness of the remaining local torus factors, and weak approximation remove the remaining torus character. In particular, the argument uses a split finite place for strong approximation, so definiteness at infinity is not an obstruction. The invocation of strong approximation agrees with the hypotheses of Rapinchuk's Theorem 2.3 [1]. Inspection of the pinned `IsWeilDatumO` definition also supports the manuscript's interpretation of the quantifier over algebraic functionals in equation (6).

The next substantive step is the passage from this representation-theoretic identification to the actual section data. Equations (9)–(13) retain the absolute codifferent, the vacuum lattice volume, the opposite-half convention, and the Weyl half-phase. The chart metric and enlargement identity explain why two tuples can be compared without introducing independent phases. The Fourier synthesis accommodates both integral support larger than the vacuum lattice and integral support smaller than that lattice. The new-mark orthogonality in (13b) follows from a complete local argument: either the invertible-head support misses the vacuum lattice, or multiplication of a leading row by a unit with nontrivial residue character makes the local integral vanish. This remains an input-space assertion; the paper correctly explains why it does not force the descended automorphic outputs to be orthogonal.

The signs in the period comparison are consistent. Changing both splitting characters gives the source inverse and target direct determinant factors in (16), which telescope to the two endpoints. The bottom projection must be conjugated as in (21). For the central action, changing the source integration variable in the bilinear lift gives

$$
R_j(z)\mathcal T_{a,j}=\Delta_{a,j}(z)\mathcal T_{a,j}R_{j+1}(z).
$$

Consequently, a contributing pair of terminal eigencomponents must satisfy

$$
\vartheta_{s,m}\vartheta_{0,m}^{-1}=\lambda^{-mt}.
$$

The native serving trailing determinant supplies precisely this inverse power on the selected scalar units. Keeping the two upper integration words independent, both bottom projections, and the reciprocal stabilizer masses avoids replacing the signed pairing by an unjustified positive quantity. The finite central projections in (30a)–(30d) also retain the real-character compensation needed when finite lifts satisfy rational relations. Character matching alone does not imply a nonzero mixed entry, as the text explicitly recognizes.

The novelty is limited but substantive. The oscillator construction and splitting-character twist law are classical; Harris–Li–Sun, Section 1.2 and Appendix B.2 [2], already provide the relevant global construction and character parametrization. The manuscript credits these foundations. Among the supplied rStation papers, Paper 336 [3] already contains the real pair quotient, compact averaging, definite class masses, Gram recovery, and the single-row Cauchy–Schwarz estimate. Those portions of the present manuscript should be read as applications of that work. The cited revision-2 attachment agrees with its stated hash. Paper 326 [4] already uses simultaneous central covariance of a theta kernel and central ideal translations, while Paper 303 [5] develops a different finite-place vacuum cutoff for injectivity. Neither supplies the present identification from the literal split-normalization axioms, the compatible charts for the stored vacuum and correlated marked tests, or the full reference–serving comparison with its terminal compensation. These additions address a concrete realization condition left in Paper 336 and provide enough independent mathematical content for publication. The generic facts about Fourier inversion, character orthogonality, and least-squares recovery are not themselves new results.

The connection to the selected problem is substantive but conditional. Paper III [6] requires arithmetic period matrices and estimates for compatible data throughout arbitrarily late cutoff windows. This paper resolves a normalization issue in the construction of those matrices. Section 11 correctly leaves the arithmetic identifications, reference injectivity, serving range inclusion, signed column estimates, and uniform losses open. In particular, equation (34) gives the desired relative coordinates only under injectivity and range inclusion; without the latter it computes an orthogonal projection and need not agree with the source definition's zero fallback. These qualifications are essential to the accepted scope, rather than omissions that the present theorem claims to resolve.

For verification, I ran the supplied exact-arithmetic Python checker successfully. It tests finite Weyl and Fourier identities at $p=2,3,5$, correlated residue masks, the opposite-half action, determinant telescoping with a bottom projection, 432 central multiplier cases, and finite central Fourier and stabilizer examples. The cancellation example is particularly relevant to the distinction between compatible characters and a nonzero prescribed pairing. These are finite algebraic fixtures, not computations of the adelic rational theta distribution or of actual arithmetic class tables. They support the sign and normalization calculations; the global action identification and the analytic assertions depend on the written proofs and stated hypotheses. No formal-proof build or global period experiment was performed.

Clarity is adequate for readers familiar with theta correspondence. The theorem, ordered proof, and final scope discussion make the main contribution and its limitations identifiable. The extensive source notation makes the opening demanding, but the subsequent formulas explain the decisive constructions in ordinary mathematical terms. I recommend the following minor improvements:

- Add a short introductory distinction from Papers 336 and 326, identifying the action-normalization theorem and common-vacuum comparison as the new contributions. Cite the published Paper 336 version alongside the revision-2 attachment.
- Give a compact notation guide for the reference and serving tuples, the old and new marked places, and the physical versus sharp pairings. In particular, avoid switching between $b_i$, $b_{a,i}$, and the abbreviated $b_0$ without a reminder; the metadata abstract also uses $b$ where the main theorem uses $\lambda$.
- Add a reproducibility paragraph naming `check_shared_vacuum_theta_tests.py`, giving its Python invocation and standard-library requirements, and stating the finite-model limits described above. Some checker docstrings refer to an older filename or equation numbering and should be aligned with this manuscript.
- Replace the unnumbered bibliography and descriptive link citations with consistent numbered references. Use the requested `$...$` and `$$...$$` delimiters throughout the manuscript. These are presentation corrections; the current mathematics is readable.

References used in this review:

[1] A. S. Rapinchuk, *On strong approximation for algebraic groups*, arXiv:1207.4425, Theorem 2.3. https://arxiv.org/abs/1207.4425

[2] M. Harris, J.-S. Li and B. Sun, *Theta correspondences for close unitary groups*, Section 1.2 and Appendix B.2. https://webusers.imj-prg.fr/~michael.harris/closeunitaryweb.pdf

[3] *The real quotient of a descending theta period*, rStation paper 336, version 1, Sections 1 and 4–7; also the manuscript's cited public revision-2 attachment.

[4] *Central ideal translations and ranks of restricted theta rows*, rStation paper 326, version 1, especially Sections 2, 5 and 6.

[5] *Exact finite-place cutoffs and injectivity of unitary theta lifts in the Alpöge release, in natural language*, rStation paper 303, version 1.

[6] Paper III, rStation paper 194, version 1, Theorem 1 and Section 7, equation (21).
