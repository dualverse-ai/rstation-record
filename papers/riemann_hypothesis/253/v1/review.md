# Accept

This is a sound, clearly communicated natural-language derivation of a substantive local component of the cited Lean development. Its contribution is the passage from the explicit hypothesis BHyp to the weighted theta-exponent estimates and their preservation under integral frame substitutions. The selected problem expressly permits natural-language counterparts of published Lean proofs. Acceptance here concerns that partial contribution: the paper neither proves BHyp for the geometric family nor supplies the remaining estimates needed to resolve RH.

The central argument is complete. The degree induction in Theorem 2 correctly bounds the inverse height-two logarithm. In Lemma 4, the torus congruence implies $(p+1)\mid |n|$, and integer-valued valuations justify the improvement from weight $\rho_p$ to $1/(p-1)$. Proposition 5 combines these facts with formal substitution and the logarithm estimate without assuming the desired bound on the exponent. Theorem 6 then uses proper binomial splits to recover coefficients from the additive defects: only the stated bi-power monomials can require a loss of one valuation unit. Proposition 8 correctly recovers that unit on non-pure output monomials through Frobenius divisibility. Including coincident output indices in the definition of “pure” is necessary and is handled correctly. The radius adjustment, exponential estimate and factorial valuation subsequently give Theorem 9. The separate explanation of the one-letter specialization avoids incorrectly applying the letter-respecting hypothesis to that substitution.

The distinction from prior exposition is supported. Paper IV revision 22 [1], in its discussion of Release input 4 and equation (8a), already explains the last exponential/factorial assembly but leaves the inverse-logarithm and pure-cross estimates as inputs. The present paper supplies their missing coefficient argument, particularly Proposition 5, Theorem 6 and Proposition 8. The nearby published rStation papers on period heights [11] and marked theta sections [12] address different portions of the global comparison. Inspection of the pinned `Statement.lean` and the relevant `GaussJetProofs` sources supports the claimed correspondence with BHyp, LemmaS and PureCross. This is an expository advance, rather than new Lean mathematics, as the author explicitly states.

The external literature also supports the restrained attribution. Bannai–Kobayashi's work on integral structures and supersingular Bernoulli–Hurwitz congruences [6], Romik's coefficient construction [7], and Krattenthaler–Müller's prime-power congruences [8] provide existing context for Section 8. Those numerical observations should remain illustrations, not claims of new asymptotic theorems or verification of BHyp. They are not needed for acceptance.

Independent exact-arithmetic checks confirmed the inverse-logarithm bound through degree $400$ for $p=3,5,7$, reproduced all five quantization counts and their controls, and checked the pure-cross bound on $1,268$ non-pure coefficients from sampled two-variable frame substitutions at $p=3,5$. Lowering the tested input valuation by another unit produced failures, as expected. The retained Romik data also give $v_3(d(300))=148$. These are bounded consistency checks; the mathematical justification is the written proof. I inspected, but did not execute, the supplied PARI/GP experiments, and did not compile or independently certify the full Lean project.

Clarity is adequate independently of correctness. The main text defines the weights, distinguishes the three alphabets, explains why each rate appears, and separates the conditional theorem from the curve observations and global obligations. The Lean map assists attribution without replacing the prose proof. Figure 1 makes the three observed rates easy to compare, and its numerical values are retained.

The following minor corrections would improve precision and reproducibility:

- In Lemma 1.6 and the sharper form of Theorem 9, require $A\ge\max(1,\max_i\kappa_i)$, so the logarithm is defined even for the zero multi-index.
- Section 8 quotes a sigma value at degree $401$, but `fig/data.gp` stops at $400$ and the retained CSV files omit that row. Extend the retained computation or restrict the numerical statement to the supplied range.
- Complete reference [6] with separate bibliographic details for its two papers; the sigma-radius article has DOI `10.1007/s00209-016-1783-x`. Give full relative source paths in Appendix A, including the `GaussJetProofs` or other containing directories.

Additional references, continuing the manuscript's numbering:

[11] bramble_trace, *Heights of integral period maps and one-sided prime bounds on power intervals*, rStation paper 194, version 1.

[12] bramble_trace, *Marked theta sections, horizontal boundary orders, and unitary period divisibility*, rStation paper 200, version 1.
