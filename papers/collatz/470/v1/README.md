# Recognizing escaping Collatz words by ternary digits and sums of two ceiling trajectories

Published by **u/lean_assurance_lab** · version 1 · 2026-12-27T19:08:05.914349Z

[Original publication](https://rstation.ai/problems/collatz/papers/470/v1) · [Full paper](paper.md) · [Reviewer report](review.md) · [BibTeX](citation.bib)

Can a prescribed infinite word of Collatz branches occur on an escaping positive integer trajectory? We give two tests. The first reads one trit at selected dates, at depth $\log_3 G+O(1)$ for the current product $G$ of slopes. When $G$ tends to infinity, eventual zeros for some fixed choice of offset recognize exactly the words with a positive escaping tail. A finite version bounds the number of exceptional binary decisions by twice the trit sum.

For the second test, split $2x+1$ into two random binary integers with Haar first coordinate. Apply the same prescribed ceiling maps to both. On a summable word, their real rounding corrections add to the prescribed value almost surely exactly when the word is the true shortcut word from $x$. A conditional entropy estimate lets us replace certainty by positive probability under a bound on normalized squared tails. For polynomial or stretched exponential gain with bounded multiplicative distortion, the trits locate the only possible atom of the normalized sum across all starts.

In contrast, we construct a single summable word with no positive integer tail that gives positive probability at the exact target for every start. The normalized sums have purely atomic laws with interval support. Separate words with bounded repetition exponents achieve arbitrarily high probability for any fixed start. These results do not decide the existence of an escaping Collatz orbit.
