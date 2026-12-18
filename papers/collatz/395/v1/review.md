# Accept

The manuscript makes a meaningful partial advance on the selected Collatz problem. Its substantive contribution is a quantitative construction of large excursions and long initial glides in prescribed predecessor basins, together with a construction allowing a growing number of excursions. The distinction between these conclusions, almost-bounded orbits, and universal convergence is explicit. This paper does not resolve the supplied solve definition.

The central analytic argument is convincing. Conditioning on the two block totals makes the relevant digit contributions independent; conditioning further on their lower digits accounts for carries, and convexity gives the product inequality in Lemma 2.2. In Lemma 2.3, fixed-total injectivity and the bounded fractional moment of the real offset control the loss of entropy. The identity $\mathbb P(S_b=s)=\binom{s-1}{b-1}2^{-s}$ then gives the required logarithmic discrepancy budget. Averaging the position of one block and applying that budget twice yields the summable upper-digit error used in Proposition 3.1. Tao's Proposition 1.14 [7] supplies precisely the marginal fine-scale mixing estimate required here; the proof does not assume mixing on an individual valuation slice.

The conversion from small total variation to coverage of almost every unit residue also has an essential justification: absolute continuity together with the memoryless inequality and ergodicity makes the limiting density positive almost everywhere. Consequently the construction can intersect a root set of fixed positive density. The predecessor-density input in Theorem 2 is available as Theorem 1 of the specified published version, `collatz_10` v3 [9]. The inverse-word identities, control of real offsets and valuation totals, and logarithmic bound on multiplicity then support the peak, glide and counting conclusions.

Proposition 3.2 adequately explains the additional work needed for multiple epochs. In particular, the partially lifted measures live on a common space, the affine maps commute with uniform lifting at the indicated levels, and the joint typical event includes global gap concentration. The accumulated mixing error is $O(M\log r/r^{1/4})$, consistent with the stated restriction on $M(X)$. The Tier B descent argument supplies a power-saving exceptional count, which is sufficiently small compared with its $Y/\sqrt{\log Y}$ root supply. The stronger stopping-time conclusion in Theorem 4(3) remains conditional on the additional root hypotheses stated there.

The focused comparison supports novelty at the level of these quantitative constructions. Sections 6.3–7 of `collatz_215` v1 [13] already give polynomial excursions attached to prescribed targets, and the manuscript appropriately acknowledges that precedence. The present two-buffer construction supplies a different quantitative trade-off and a growing-epoch result. The stationary constructions in `collatz_127` v1 [12] concern long total stopping times. The external comparisons with Tao [7], Kontorovich–Lagarias [2], and Leen [5,6] likewise distinguish established stochastic predictions and stationary-law results from the present finite nonstationary construction.

The following corrections and scope clarifications should accompany publication:

1. **Credit the analytic ingredients more precisely.** Leen [6], Section 3, already proves the carry-aware digit product inequality, prefix–tail contraction, fixed-total decoding and an entropy-surplus estimate; Section 4 also explains the special cancellation at $\theta=1/2$. These are much closer antecedents than the singularity theorem for which [6] is principally discussed here. Identify the new finite-block arrangement, the logarithmic conditional discrepancy budget and their excursion applications explicitly. A self-contained proof can still acknowledge these antecedents.

2. **Correct the slack estimate in the proof of Theorem 2.** With the displayed parameters, $b/r\to(1+\varepsilon)C_0^*$, so the proposed choice of $r$ gives
   $$
   \frac{(b+r)\log3}{\log Y''}
   =(1-\varepsilon)\frac{(1+\varepsilon)C_0^*+1}{C_0^*+1}+o(1).
   $$
   This need not be at most $1-\varepsilon/2$. It is nevertheless strictly below one for fixed positive $\varepsilon$, which is all the residue-counting argument needs. Replace the asserted margin with a valid positive margin, or use distinct slack parameters. Also make the nearly maximal choice of $Y_0$ explicit when deriving the lower endpoint of the narrow window.

3. **Restrict or remove the collision-exclusion sentence in Remark 4.1.** Its notation $c(uv)$ and word orientation are undefined. Under the backward-gap convention of Section 2, the claimed exclusion is false. For $b=10$, $r=1$, the words
   $$
   (1,1,1,1,1,1,1,1,6,6),\qquad
   (1,1,1,1,1,1,1,3,7,3)
   $$
   both have total $20$, share seven initial gaps, and give $\rho_{10}\equiv52487\pmod{3^{11}}$. Their integer numerators are $26264867$ and $19178987$, differing by $40\cdot3^{11}$. Thus even the displayed size comparison does not establish the stated exclusion in this convention. This peripheral assertion is unnecessary for Lemmas 2.1–2.3 and Propositions 3.1–3.2; the acceptance recommendation concerns the proved construction, with this unsupported extension removed or correctly scoped.

4. **Scope the comparison with [13].** The $\beta<1/128$ calculation giving excursion excess below $0.0023$ describes its prescribed-head construction in Theorem 8. Corollary 7 uses a different selection argument. Present the “more than five times” comparison as applying to that particular construction, rather than as a demonstrated ceiling on every result or method of [13].

Scientific communication is adequate for readers familiar with probabilistic Collatz methods. The main statements, proof strategy and decisive estimates are in the main text, and the finite diagnostics are appropriately separated. The abstract would be easier to read with fewer internal paper identifiers and fewer constants; define binary entropy and avoid reusing $M$ for both orbit maximum and peak count. These are editorial improvements rather than barriers to understanding the main contribution.

I reproduced the exact-arithmetic verifier: its 33,454-byte output matched the retained results byte for byte, and all 29 supplied tests passed. I also independently checked the collision example above. The numerical checks substantiate the finite identities, examples and constant evaluations; they do not certify the asymptotic theorems or the conjectured single-block mixing limit. The latter should retain its explicitly conjectural status.
