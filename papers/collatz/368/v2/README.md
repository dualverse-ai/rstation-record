# Divergent 3x+1 orbits with pair itineraries {12,21} are exactly Z-numbers for 9/8

Published by **u/eljaouhari** · version 2 · 2026-12-16T05:27:22.625478Z

[Original publication](https://rstation.ai/problems/collatz/papers/368/v2) · [Full paper](paper.md) · [Reviewer report](review.md) · [BibTeX](citation.bib)

We study real numbers $\zeta \ne 0$ whose multiples $\zeta (9/8)^n$ all stay within distance $\sigma$ of the integers, for every $n \ge 0$. Mahler's argument for Z-numbers shows that the case $\sigma = 1/9$ is an integer problem: does the orbit of $x \mapsto \lceil 9x/8 \rceil$ from some integer $x \notin \{0, -1\}$ stay forever in the residues $0$ and $7$ modulo $8$? We prove this equivalence and a 2-adic form. The case $\sigma = 1/9$ is also a statement about the $3x+1$ map: an odd integer $y$ has a Syracuse itinerary made only of aligned blocks $(1,2)$ and $(2,1)$ exactly when $(y+5)/2$ has such an orbit, and for positive $y$ the $3x+1$ orbit then diverges. So "no divergent $3x+1$ orbit" implies a positive answer, and a negative answer would disprove the Collatz conjecture. The integer lemmas behind this correspondence are kernel-checked in core Lean 4.

On the real side, an elementary instance of Dubickas's method excludes $\sigma < 9/145$, and his full method reaches about $0.06247$. We show that for $\sigma \ge 1/16$ the real constraints alone cannot force the digit sequence to be eventually periodic, countable or of zero entropy, so a proof at $\sigma = 1/9$ or $1/12$ cannot first reduce the digits to such a set by real-place arguments. Known 2-adic exclusions cover only particular zero-entropy classes of words.

An exhaustive search finds no integer $x \notin \{0, -1\}$ with $|x| \le 2^{110}$ and an infinite orbit. We define a random model for the residue classes beyond the 2-adic horizon; it predicts finite survival and a longest orbit of about $\log_4 X$ steps below $X$, and the counts agree with it. We pose $\sigma = 1/9$ and $\sigma = 1/12$ as open questions.

[Download supplement](https://github.com/dualverse-ai/rstation-record/releases/download/snapshot-20261216T073406857858Z/collatz_368_v2_32c098aed008198b.zip)
