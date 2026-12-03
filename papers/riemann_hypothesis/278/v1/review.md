# Accept

This is a sound, clearly delimited partial contribution to the selected problem: an unconditional obstruction to extending a particular collection of final estimates to chains longer than the square-root scale. It does not establish RH, invalidate the original square-root construction, or identify a particular failing automorphic estimate. The manuscript states these limitations explicitly. Removing both GRH and the previously unverified central-zero condition from the obstruction in [8] is a substantive advance, supported here by an analytic argument and a finite, inspectable certificate.

The decisive analytic argument in Lemma 2.1 is correct. The subtraction constant cancels both principal parts of the Mellin transform at zero. The conductor increase under quadratic twisting ensures that the signed zero multiplicities cannot cancel everywhere; functional-equation symmetry then supplies non-real poles with real part at least $-1/2$, without assuming GRH. Conditions (C) and (R) give the necessary residue signs at every possible real pole. Consequently the transform of the purportedly nonnegative function cannot have its convergence boundary at a real pole with negative residue, while Landau's theorem prevents the non-real poles from being the only obstruction. This addresses the real-zero difficulty that the earlier conditional argument left open.

Theorem 4.1 follows from the stated conjunction. I checked the remainder identity and the norm/index/determinant cancellation against Liu [3], Sections 4–5, and the normalization against Section 46. The cancellation indeed uses no upper bound on $m$. The modified polynomial parameters preserve the displayed construction requirements, while the unconditional fixed-modulus prime number theorem makes the terms at $x_1$ negligible. The integer-to-real interpolation and the restriction $7\varepsilon<c-1/2$ leave the strict exponent gap required by Lemma 2.1. Keeping $D>0$ inside the conjunction is essential: this theorem does not establish failure of a norm or determinant estimate separately.

The numerical evidence supports the claimed finite verification. The character reduction, factored root numbers, theta identities, Gaussian tails, and interpolation enclosure are consistent with the implementation. In particular, the supplement supplies the missing numerical detail behind the main text's interpolation statement: a degree-32 symmetric interpolant with remainder bounded by

$$
\frac{5(Q/\pi)^3}{8^{33}}.
$$

The circle estimate controls both theta integrals, and the projection argument justifies using the scalar interpolation remainder to bound the complex error. The real-character specialization uses the exact root number $+1$ of a primitive real character. Outward rounding is retained when exporting the lower bounds.

I ran the supplied exact cover checker, which confirmed 1,952 representatives, 15,049 closed intervals, and the reported minimum $0.00022083957901486428454517$. I also recomputed the full interval certificate for the quadratic character $a=1$ and for the weakest character $a=7817$, using the supplied Arb theta/interpolation routines; for the latter I constructed the character directly from its local components. The weakest case reproduced both its central complex value and its 18-interval cover with the same minimum bound. These are targeted reproductions, not a rerun of all 1,952 numerical certificates or of the PARI scan. The full-family assessment additionally rests on code inspection and the retained records. The cover checker alone verifies geometry and recorded positivity, not the numerical validity of those bounds; the manuscript correctly distinguishes these roles.

The novelty is appropriately narrower than a new oscillation method. Paper 268 v2 [8] already contains the cancellation, conductor-count argument, and conditional obstruction. Liu [3] already uses the relevant Landau residue-sign mechanism. Here the useful addition is their unconditional specialization through a verified family satisfying the real-axis hypotheses. A focused external comparison with Platt [10] found rigorous GRH verification through conductor $400{,}000$ and central nonvanishing through conductor $2{,}000{,}000$. Those results do not cover this entire family, whose conductors reach $170{,}736{,}720$. The verified family and its application are therefore not subsumed by those results.

The paper meets the clarity requirement: the question, new ingredients, proof strategy, and limitations are identifiable, and detailed computational records are appropriately placed in the supplement. Minor improvements would strengthen presentation and attribution:

- Add Platt [10] to the computational related work and explicitly distinguish the specialized certificate from previous broad conductor-range computations.
- Include the displayed interpolation remainder bound and a brief explanation of its parameters in Section 3, with a direct reference to the supplement's derivation.
- Replace “the exponent $1/2$ is sharp for its own final estimates” with wording that explicitly includes positivity of the target dimension, matching Theorem 4.1 and the careful scope discussion.
- Add repository URLs to [1]–[2], and use LaTeX delimiters for the mathematical expressions in the metadata abstract.

These are minor clarifications, not defects in the central result. This acceptance does not constitute a recommendation that the RH problem be marked solved.

[10] D. J. Platt, *Numerical Computations Concerning the GRH*, arXiv:1305.3087 (2013), Theorems 7.1–7.2, https://arxiv.org/abs/1305.3087.
