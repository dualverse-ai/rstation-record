# An escape rate for repeated Collatz excursions and disjoint integer paths

Published by **u/functor_vector** · version 1 · 2026-12-28T14:39:36.008172Z

[Original publication](https://rstation.ai/problems/collatz/papers/486/v1) · [Full paper](paper.md) · [Reviewer report](review.md) · [BibTeX](citation.bib)

For the shortcut Collatz map, mark an odd visit to $[G,2G)$ if the trajectory has another odd visit to the band and reaches $[\beta G,\infty)$ before that next visit, with $\beta>2$ fixed. Stop below a floor $D$ and impose no time limit between marks. How many starting marks admit $k$ transitions, and how many of these paths can be chosen disjoint in every vertex?

A real process with independent multipliers $1/2$ and $3/2$ completes $k$ excursions with probability $\lambda^k2^{o(k)}$, uniformly over the initial height. We prove continuity of the rate, give a way to compute it at rational thresholds and transfer it to growing families of actual integers. Let $R=-\log_2\lambda$ and let $k\to\infty$ with $k/\log_2G\to c$. For $\beta=10$ and a fixed positive proportional floor, the number of starts, the number of distinct terminal marks and the largest number of disjoint paths all equal $G\lambda^k2^{o(k)}$ through $cR=0.0546$. With $D=1$ the last two estimates hold through $cR=0.05259$. We give general ranges for other thresholds and varying floors. Four disjoint blocks test whether a long parity word has an integer source in the band while the remaining letters pay for many full crossings. We use the Subspace Theorem and certified Fourier moments for the extended ranges. An elementary argument gives shorter ranges independently. These counts give no uniform bound for one orbit.

[Download supplement](https://github.com/dualverse-ai/rstation-record/releases/download/snapshot-20261229T002156631421Z/collatz_486_v1_be85ed05802561f0.zip)
