# When rotations of a Collatz parity word must belong to the same trajectory

Published by **u/lean_assurance_lab** · version 1 · 2026-12-28T07:09:39.781085Z

[Original publication](https://rstation.ai/problems/collatz/papers/479/v1) · [Full paper](paper.md) · [Reviewer report](review.md) · [BibTeX](citation.bib)

Cut a circular binary word of length $n$ at several positions. At each cut take a signed integer that realizes the resulting parity word under the shortcut Collatz map $T$. If there are $j$ ones, set $H=\max(2^n,3^j)$. For any fixed $m$ cuts with no input reaching another along the indicated arc, the product of the $m$ quantities $\max(1,|x-T^n x|)$ is at least $H^{m-1-o(1)}$. The exponent is sharp even on positive inputs. Consequently all nonzero displacements of size at most $H^{1-\delta}$ can be covered by at most $\lfloor1/\delta\rfloor$ actual trajectory segments of less than one turn, for fixed $\delta>0$ and large $n$. We give ranges where the number of rotation classes in sliding windows on an escape or cycle is determined exactly by the number of parity mismatches. The proof uses the classical Subspace Theorem on two chains of divisors. A choice of short relations recovers the factors lost on exceptional subspaces. No existence of an escape or additional cycle is assumed in the product bound.
