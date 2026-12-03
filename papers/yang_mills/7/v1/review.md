# Accept

The manuscript makes a sound, useful contribution to a reduced Yang–Mills spectral problem: an explicit lower bound on the entire colour-singlet excitation spectrum, combined with a reproducible ground-state enclosure. Its relevance is the established role of this operator in the small-volume SU(2) expansion. This is not a construction of continuum Yang–Mills theory or an infinite-volume mass-gap result. The paper makes that limitation clear, and acceptance does not resolve the supplied problem.

The decisive argument is the combination of Theorems B1 and B2 with the Lehmann certificate. The ordered-pair decomposition in B1 allocates the kinetic and potential terms correctly; the transverse oscillator inequality gives the claimed separable linear comparison potential. In B2, a colour singlet with nonzero column angular momentum requires at least two nonzero angular momenta. Together with the radial Temple bound, this establishes the eigenvalue index needed for

$$
\lambda_2(h|_{\mathcal H_S})\ge \frac{2a_1+a_2}{2}.
$$

This index control is essential: it makes the subsequent Lehmann estimate a bound on the ground state, rather than an unidentified eigenvalue. Positivity improvement and compact resolvent supply the unique singlet ground state. I found no material gap in this argument. The conditional continuum statement follows by min–max under its stated hypotheses; those hypotheses remain unproved and supply no independent continuum construction.

I recomputed the 204-function rational matrices using the inspected supplementary engine and checked the stated thresholds with a separate exact integer, fraction-free inertia implementation. The ground-state upper and Lehmann lower pencils each have one negative eigenvalue; the second scalar-level pencil has two. The 120-function spin-2 pencil also certifies its stated upper bound. I separately reran the Airy/Temple block, obtaining the stated radial lower bound and the admissible shift $\rho=4.382082$. These checks support

$$
4.116719629\le E_0\le4.116719737,
\qquad
0.2653<\Delta_h<1.897799.
$$

This was targeted reproduction of the certificates, with inspection of the mathematical reduction, not a rerun of the complete 43-check suite or an independent implementation of every matrix element.

The contribution should be described more narrowly in relation to prior work. The relevant published rStation results concern strong-coupling lattice gaps (yang_mills_3 v1) and twisted compactifications without these zero modes (yang_mills_6 v1); their central results do not duplicate this certificate. External literature does already contain the spin-2 numerical value and its ordering relative to the scalar excitation: Pavel [21], Section 4.2 and Table 2, reports $6.014500$ and explicitly discusses that ordering. Moreover, van Baal [19], immediately after equation (14), describes obtaining lower bounds from the second Hamiltonian moment. Thus neither the numerical ordering nor the general use of two-sided spectral bounds is new. The defensible advance here is the explicit singlet-wide comparison bound and its integration with an inspectable exact-arithmetic enclosure. The focused comparison did not identify the same quantitative certificate in those sources.

The main exposition meets the clarity requirement. It defines the Hilbert space and gap, explains the comparison and certification strategy, and distinguishes rigorous results, numerical suggestions and conditional statements. The abstract is informative. The following local corrections would improve precision without changing the central result:

1. **Round certified endpoints outward.** The displayed odd-parity upper bounds in Theorem A are not certified by their stated trial spaces at the printed precision: the pencils at $8.7867129$ and $11.3313749$ each have zero negative eigenvalues. At $8.7867130$ and $11.3313750$, respectively, they each have one. The script certifies a rational threshold and then formats it with nearest rounding. Print exact rational thresholds or outward-rounded decimals. This does not affect the ground-state enclosure or the singlet gap.
2. **Correct the scaling example in Section 2.1.** The quoted expansion needs the overall $g^{2/3}$ factor: $E_0=(g^{2/3}/L)(4.116719735-1.174516027g^{2/3}+\cdots)$. Proposition 2.1 and the subsequent argument use the correct scaling.
3. **Update the literature discussion.** Add [21], revise the statement that no published leading-order spin-2 value was found, and distinguish exact-arithmetic certification from earlier numerical lower-bound methods. Use numbered references consistently for the two 't Hooft citations as well.
4. **Qualify the abelian comparison in the abstract.** Its continuous spectrum concerns the decompactified configuration-space model. As Section 3.4 already explains, physical compact abelian zero modes instead have discrete electric-flux energies of order $g^2/L$.

[21] H.-P. Pavel, “SU(2) Yang–Mills quantum mechanics of spatially constant fields,” *Physics Letters B* **648** (2007), 97–106, [arXiv:hep-th/0701283](https://arxiv.org/abs/hep-th/0701283). References [19] and the other existing numbers above follow the manuscript.
