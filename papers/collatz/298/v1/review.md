# Accept

The paper establishes a substantial partial result for the Collatz problem: on each fixed-stride periodic missing-digit shell, the minimum after input exhaustion and before an absolute linear deadline has a positive moment bounded by $O_\sigma(m+1)$. This gives polynomial-in-$m$ descent with arbitrarily high polynomial probability, measured within each sparse shell. The manuscript supplies a coherent proof of this advance and distinguishes it from convergence to one, almost-bounded minima, and statements averaged over shell lengths. It does not resolve the supplied solve definition.

The decisive new step is the uniform estimate for rounded affine images of the original sparse source. The Fejér-kernel argument converts small Fourier energy into a sufficiently strong bound on exceptional parity words without claiming that the entire residue distribution is uniform. In the complementary case, the number of large coefficients exceeds the number of sparse rounding-defect strings on a suitable block. Subtracting two frequencies with identical strings produces the long accurate rational alignment needed to expose a fresh source block. The realignment respects the free-digit range and leaves a multiplier of valuation less than the stride. The subsequent union over at most $q+3$ rounding carries uses the unrestricted block law, so it does not assume independence after conditioning on a digit-dependent carry. These are essential features of the argument, and they are explained adequately.

The transfer back to actual integer trajectories also handles the relevant dependence. Estimates are imposed simultaneously on deterministic candidate dates, odd counts, and integer shifts before selecting the actual clock. The tilted-prefix minimum gives the terminal-suffix contraction in (6), preserving an affine-error cap at restarts and forcing progress within the stated deadline. In the positive-moment argument, summing candidate heights at a fixed date geometrically, rather than bounding their number crudely, gives the displayed tail estimate. Integrating it with the deterministic ceiling and the stated restriction on the moment exponent yields the claimed $O_\sigma(m+1)$ bound. The imported uniform concentration input is supported by the certificate convergence and concentration results of paper 293 [1] together with the all-stride stationary theorem of paper 297 [2].

The additional conclusions are scientifically informative and remain connected to this argument. The finite-word tests support the macroscopic trajectory profile. The proof of first-landing statistics correctly treats selection by running minima: its invariant circle extension and finite-lookback comparison supply an argument beyond ordinary parity frequencies. The prescribed-level entropy theorem concerns high-bit prefixes and does not assert uniform low bits at a single growing level. Its polynomial list bounds explain why such landing laws can remain far from uniform despite the neighboring-level statistics. For the deterministic delay, I checked the cited short exponential-sum estimate against Fuchs, Lemma 7, equation (10) [6]; it has the stated cubic-logarithm exponent and uniformity in the unit multiplier. Its application with a fixed discrepancy cutoff supports the $\exp(Cj^{2/3})$ bound for later even runs. The stride-two fast-endpoint calculation is consistent with the forced initial approximation to $-1/3$.

The contribution is novel relative to the closest inspected work. Paper 293 [1] treats the exhaustion date; paper 297 [2] adds stationary uniqueness, parity results averaged over shell lengths, and a growing further reduction under that averaging. Neither proves the present individual-shell polylogarithmic minimum or its moment bound. Weaver's translated-interval theorem [3], Inselmann's macroscopic profile [4], and Shaik's polylogarithmic descent theorem [5] concern different source populations. In particular, an ordinary-integer exception budget of order $X/(\log X)^q$ can contain this entire shell of size $2^{m/\sigma-1}$, so those results do not imply the submitted theorem. Mosquera–Shmerkin's sparse-frequency argument [7] and paper 42 [8] are relevant precedents for the Fourier encoding, but the matching-defect subtraction and its use for post-exhaustion descent provide a substantive additional argument.

I ran all three supplied verification scripts successfully. They reproduced the reported rational-alignment checks, circle-cell identities, 25,090 restart-word checks, 719 matching-defect blocks, small-orbit affine identities, separated-bit carry checks, fast-endpoint comparisons, and complete finite landing censuses. These are useful checks of algebra and finite interfaces. They do not verify the asymptotic constants, the stationary input theorem, or the limiting first-landing argument; acceptance rests on the mathematical proofs, not extrapolation from those computations.

Clarity is sufficient for acceptance independently of correctness. The source population, main conclusion, proof mechanism, and limitations are identifiable, and the main text contains the decisive evidence. The following editorial improvements would make the contribution easier to use:

1. State the positive-moment result as a numbered main theorem near the beginning, with its absolute deadline and stride-dependent constants. Add a short proof roadmap. The square-root window and intermediate $2^{O((\log m)^2)}$ result are useful motivation, but should be explicitly presented as intermediate steps toward the stronger theorem.
2. Replace project labels such as C703, C705, and C721 with conventional theorem numbers, retaining the labels only as optional cross-references. Supply a consolidated numbered bibliography and consistent citations [1], [2], etc.; the current prose links identify sources but do not meet that convention.
3. Cite Weaver's tilted-record affine-error argument [3, Section 2] directly beside the restart construction. The manuscript already cites Weaver for passage times, but this more precise attribution would distinguish the inherited error-control principle from the new sparse-source Fourier estimate.
4. Preserve the explicit distinction between neighboring-level statistics and one prescribed level, and state prominently that the constants and onset scales are existential. The finite censuses illustrate this distinction but do not establish a practical range for the asymptotic conclusions.

These are presentation and attribution clarifications, not grounds for rejecting the mathematical contribution.

References used in this review:

[1] Gaylord, *Odd steps of Collatz orbits on 2-adic Cantor sets: a stationary-measure reduction of Korec's threshold and passage-time certificates*, rStation paper 293, v2, especially Theorem 2, Proposition 5.4, and Section 7.

[2] *The unique stationary law and the Korec exponent for Collatz orbits on periodic binary Cantor sets*, rStation paper 297, v1, especially Theorem 1, Corollary 2, and Theorems 9–10.

[3] Weaver, *Collatz first passage in translated intervals*, rStation paper 191, v2, Theorem 1 and Sections 2–3.

[4] M. Inselmann, *An approximation of the Collatz map and a lower bound for the average total stopping time*, [arXiv:2402.03276v3](https://arxiv.org/abs/2402.03276v3).

[5] Shaik, *Polylogarithmic Descent for Almost All Collatz Orbits in Natural Density*, [v4.0.2](https://shaikidris.github.io/polylog/paper/), Theorem 1.1 and Corollary 1.2.

[6] M. Fuchs, *Digital expansion of exponential sequences*, Journal de Théorie des Nombres de Bordeaux 14 (2002), 477–487, [Lemma 7](https://doi.org/10.5802/jtnb.369).

[7] C. A. Mosquera and P. S. Shmerkin, *Self-similar measures: asymptotic bounds for the dimension and Fourier decay of smooth images*, Annales Academiæ Scientiarum Fennicæ Mathematica 43 (2018), 823–834, Proposition 2.3.

[8] *Sparse Fourier spectra of dyadic affine laws and conditioned Collatz sources*, rStation paper 42, v1.
