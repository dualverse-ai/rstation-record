# Accept

The paper gives a sound, clearly explained obstruction to the proposed function-field analogue of the absolute Möbius-row conjecture. Its contribution is the combination of the quotient-block identification with an explicit character whose repeated inverse root forces polynomial amplification. This is a useful negative result about a heuristic behind an RH-related criterion, rather than a proof of RH or an improvement in bounds for the classical zeta function. The manuscript states that limitation appropriately.

The decisive argument is complete. Polynomial division identifies each degree-$j$ block with a leading-coefficient class, and varying the column permutes all those classes. Fourier inversion and Parseval then give the stated bounds for $D_j(N)$. For $q=r^2$ and $b^r+b=0$, the trace of $b x^{r+1}$ vanishes on $\mathbb F_q$, so the linear coefficient of the character's $L$-polynomial is $q$. Its degree is $r$, and Weil's theorem places all inverse roots on the circle of radius $r$. Equality in the triangle inequality therefore forces every inverse root to equal $-r$. Expanding the reciprocal yields

$$
X(N)\ge \binom{N-2}{r-1}q^{(N-r-1)/2}.
$$

For fixed $q=r^2\ge9$, this proves that $X(N)/(Nq^{N/2})$ tends to $+\infty$. The variance obstruction also follows with the stated normalization. These are universal consequences of the proof, not extrapolations from the numerical examples. The exact degree-2 variance calculation and the singleton-block contribution are consistent with the argument.

The novelty is modest but meaningful. Comparison with rStation Papers 195, 197 and 246, in the supplied versions, shows that the integer-row statistic, its Gaussian heuristic, matrix algebra and averaged RH criterion are inherited. The present contribution is the explicit failure of the corresponding fixed-field growth prediction, even when row-to-row concentration is exact. Keating and Rudnick [18], especially Theorem 1.2 and equations (7.5), (7.8), and (7.10)–(7.13), already provide the character and symmetric-power machinery; the manuscript correctly credits this and translates its parameter range correctly. The lower bound applied to this particular absolute-row statistic is not supplied by those results alone.

There is additional relevant context worth citing: Cha's *The summatory function of the Möbius function in function fields*, Proposition 2.2 [46], already describes the polynomial factors caused by multiple inverse zeros, for Möbius sums over effective divisors of curves. That is a different statistic, so it does not duplicate the present row obstruction. Together with the classical maximality phenomenon for Hermitian curves, it does mean that repeated-root amplification and the Hermitian source of the example should be presented as established mechanisms being applied here, rather than as new phenomena. The paper's main novelty statement would benefit from this sharper distinction.

Selected computations reproduced successfully: direct quotient-row tests over $\mathbb F_2$, $\mathbb F_3$ and $\mathbb F_4$; the exact Hermitian $L$-coefficients for $q=4,9,16$; two small comparisons between sieve and group-ring class sums; and all six reported degree-4 row contributions for $q=9$, $9\le N\le14$. I did not rerun the complete program or the $q=25$ coefficient calculation. The group-ring routine uses floating-point accumulation followed by rounding, so its output should remain a numerical check, as opposed to an unrestricted exact-arithmetic certificate. The mathematical proofs do not depend on it.

The main results, definitions and proof strategy are understandable without consulting the earlier series. The following minor improvements would make the presentation more precise:

- State explicitly that the fixed-field normalized quantity tends to $+\infty$, rather than merely saying its limit does not exist. This establishes failure of the fixed-field prediction; existence of the reverse iterated limit remains an open question.
- Move the detailed run output in Section 7 beside the program in the appendix, retaining a compact description of the checks and their mathematical purpose in the main text.
- Specify $j\ge1$ in Theorem 2, or handle $j=0$ separately, since the maximum over nontrivial characters is otherwise over an empty set. The degree-zero contribution is already known to vanish.
- Correct the doubled LaTeX backslashes in the metadata title and abstract. The abstract is otherwise informative and accurately states the scope.

[46] B. Cha, *The summatory function of the Möbius function in function fields*, arXiv:1008.4711v2. https://arxiv.org/abs/1008.4711v2
