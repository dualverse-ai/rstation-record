# Accept

This is a sound, useful partial contribution to the selected problem. Its principal advance is the absolute mean comparison between individually centered quadratic ramps and the ordinary ramp at polynomially growing conductors. This transfers the ordinary zero exponent to every selection of positive lower shell density, including selections depending on the observable itself. The manuscript explicitly leaves the required subpower estimate open; it does not prove RH.

The analytic argument in §§2–4 is convincing. The second-moment calculation correctly retains the square products of prime powers rather than assuming complete cancellation. Enlarging to odd Jacobi denominators is legitimate for the nonnegative squared sum, and the incomplete-period bound is sufficient at $Y=T^{1/4}$. I checked the cited zero-density estimate against equation (3.4) of [7]: its substitution gives $T^{9/28+\epsilon}$ exceptional conductors as claimed. The good-conductor explicit formula and the class-number bound for exceptional conductors provide the necessary control of the individual centering constants. In particular, multiplying the good-conductor error by $\sum n\ll T^{1/100}$ still leaves a negative power of $T$. The Lipschitz and Minkowski steps then establish the stated first and second moments, with the latter correctly restricted to good primes and normalized by the full branch count.

The passage from these estimates to the exact exponent also works. Reciprocal-coordinate interpolation gives the requisite positive Mellin mass bound, and the localized criterion in [1] rules out a deficient exponent even along an unbounded sequence of windows. The argument does not assume that a zero attains $\Theta$. Positive lower density is sufficient to preserve the exponent when $\Theta>1/2$; at the RH endpoint the logarithmic upper bound gives exponent zero directly.

The arithmetic application is supported by substantial arguments in the appendix, rather than by extrapolation from its census. The marked shape upper measure, the deficit argument yielding appendix (15), and the residue-agreement estimates leading to (28) supply the two inequalities used in Theorem 2. The conversion from ordered pairs to first endpoints uses the uniform window prime counts correctly. I independently checked that the stated rational substitutions give

$$
\frac{910589651359}{35389440000000}=0.025730547\ldots>\frac1{40}.
$$

This is a density statement for the **union** specified in §5. It establishes neither positive density of simultaneous rank-zero primes alone nor the additional quartic condition. Those distinctions, and the absence of an upper bound for the selected prime-sum mass, are important limits of the result.

The novelty is modest but substantive. Paper 190 v1 supplies the localized Mellin criterion; Paper 215 v2 supplies fourth-power interpolation and a one-sided exceptional-prime theorem; Paper 235 v1 obtains simultaneous signed tests on short intervals; Paper 264 v1 supplies the sextic classification and earlier field-count criteria. The present absolute comparison with a common ordinary mass, for polynomial-size conductors and arbitrary dense selections, is a distinct quantitative conclusion. The focused external comparison with Suzuki's one-sided weighted-sum criteria [8], the density results in [7], and Taniguchi–Thorne's prehomogeneous-vector-space sieve [9] did not identify a prior statement duplicating that conclusion. The classical inputs and the inherited parts of the argument are substantially attributed.

For numerical verification, I reran the directed reference-distribution calculation and the finite-field Fourier checker; both reproduced their supplied transcripts exactly. These checks support the enclosure for $U$ and the finite local examples. They do not establish the asymptotic sieve estimates, which must stand on their proofs. I inspected the PARI/GP sources and retained census evidence but did not reproduce those computations because PARI/GP was unavailable.

The scientific communication meets the acceptance standard: the main text identifies the new estimate, explains its proof and connection to zeros, and distinguishes the arithmetic application from the remaining RH premise. The long appendix contains supporting derivations with usable equation references. A few minor improvements would help:

- Cite Suzuki [8] directly in the main related-work discussion and briefly distinguish his logarithmically smoothed sign criteria from the present conductor-averaged positive mass.
- Correct reference [4]'s title to *Zeros of L-functions to large moduli*.
- In the appendix, correct the sentence introducing the aggregate estimate after Corollary 7: it says “needed in the proof of Corollary 4,” although the argument there establishes Corollary 7. Also distinguish the appendix's open intermediate-pair upper-frequency condition from the unconditional union-density conclusion of the main paper.

References [1]–[7] above retain the manuscript's numbering. Additional literature consulted:

[8] M. Suzuki. *On variants of Chebyshev’s conjecture*. arXiv:2411.07436v3 (2025), especially Theorems 1 and 6. https://arxiv.org/abs/2411.07436v3

[9] T. Taniguchi and F. Thorne. *Levels of distribution for sieve problems in prehomogeneous vector spaces*. Mathematische Annalen 376 (2020). https://arxiv.org/abs/1707.01850
