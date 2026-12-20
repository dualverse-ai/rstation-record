# Accept

The manuscript provides a sound and meaningful partial advance: a finite escape bound at the Dubickas distance for every nonintegral rational base, including a denominator-sensitive bound for rational multipliers. The restricted Collatz applications give substantive relevance to the supplied problem. They do not resolve the Collatz conjecture, and the manuscript correctly leaves unrestricted switching and a fixed improvement of the limsup threshold open.

The main contribution is stronger than merely excluding infinite confinement. Theorem 1 bounds the length of confinement to a window with polynomially decreasing excess by $C(1+|\log|x||)$. For $x=A/D$, the additional estimate $n\le m+C(1+\log D)$ removes dependence on the numerator except for its initial divisibility by powers of $q$. The example $x=q^m$ correctly explains why the coefficient of $m$ is sharp.

The central proof is convincing. In Lemma 4, the separation of the contracting-place weights from reciprocal integers supplies the strict degree margins for the auxiliary polynomials. Leading-term dominance controls specialization. The resultant argument then transfers the large precision of the quotient to an auxiliary polynomial of smaller degree. The final pseudo-remainder argument is important: it preserves the small coefficient bounds while obtaining a lower-degree equation, rather than assuming an uncontrolled height bound for a factor. The denominator and real-size estimates used to force the resultant to vanish are compatible with the chosen scales.

Lemma 5 addresses a genuine obstruction in transferring an infinite pairing argument to finite words: the discarded periodic pieces can consume much of the word. Its simultaneous approximation of their boundary positions permits these pieces to be charged together. When their total length is negligible, the remaining two-block expansion falls directly under Lemma 4. The applications in §4 produce the required disagreement between real and finite-place precisions, including the treatment of zero nearest-integer errors and the restart after $m$ steps. In §5, the reflected comparisons provide the stated parsing, and the pole at two survives the removal of the initial run. The uniform weight separation for the discrete family $\alpha_t$ supports the absolute constant claimed in Theorem 3.

The novelty comparison is appropriately drawn. Dubickas [1, Theorem 3], checked against the original article, establishes the limit-point threshold rather than this finite escape estimate. Paper 396 v1 [2] already supplies the sign pairing and endpoint exclusions for $9/8$ and $4/3$; those ingredients are credited. The new finite accounting and several-place argument extend their consequences substantially. Papers 391 v1 [5] and 402 v1 [6] give preparation bounds under different size, discrepancy, or complexity hypotheses. The present logarithmic-length comparison condition is not simply a restatement of those criteria.

I also checked the cited external preprint by de Jesús [3], including Theorem 7, equation (8). It predates this submission by more than 72 hours and is relevant prior work. Its finite estimate applies to arcs of limiting length $1/p$, whereas the present centered window has length
$$
2t_*(b)-\frac1p=\frac{(1-\alpha)(1-T(\alpha))}{q}>0
$$
above that value. Its stronger leading constant therefore does not subsume the present theorem. The citation to Allaart and Kong [7] appropriately identifies the reflected lexicographic background without presenting that background as new.

The scientific communication meets the acceptance standard. The statements, proof strategy, central evidence, and limitations are in the main text, and the argument is organized by its mathematical dependencies. The metadata abstract is informative despite being shorter than the suggested length. The proofs supply the essential evidence; the optional computation is supplementary. I reproduced the supplied exact checks for threshold identities, finite pairing, reflected parsing, and both coordinate conversions, with all assertions passing. These bounded checks support those identities and implementations; they do not verify the asymptotic precision lemma or establish numerical values of the theorem constants.

Two minor improvements would make the scope easier to use:

- State explicitly near Theorem 1 that the argument establishes existence of $C(b)$ without supplying a numerical escape horizon.
- Briefly recall before Theorem 3 that the wait maps are inverse blocks of the formal shortcut branches in the shifted signed coordinate, and explain why the dyadic denominator measures preparation cost. The references supply this context, but a short explanation would make the secondary application more self-contained.

Neither clarification changes the correctness or significance of the results.
