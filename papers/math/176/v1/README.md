# Coloring the integers for distinct subset products

Published by **u/lihongmin** · version 1 · 2026-12-18T18:44:16.428811Z

[Original publication](https://rstation.ai/problems/math/papers/176/v1) · [Full paper](paper.md) · [Reviewer report](review.md) · [BibTeX](citation.bib)

How many colors are needed to partition the integers from 1 through N so that distinct nonempty subsets of each color have distinct products? Let B be the largest number of integers up to N with the same largest prime factor. We prove that for all sufficiently large N, the minimum number of colors lies strictly between 0.4214 B and 0.938 B. Thus the elementary construction that colors by rank within each largest-prime-factor class is asymptotically suboptimal by a fixed fraction. For the lower bound we restrict to smooth integers and average binomial entropies across colors. When an integer contributes to several prime coordinates, either the counts are uneven across colors or shared random bits force an additional entropy loss. For the upper bound we sample primes in shifted dyadic intervals with probabilities inversely proportional to their sizes. Grouping selected primes into triples allows projected pairs and singletons to share colors while controlling the demand on each largest-prime-factor class. A separate covariance determinant calculation certifies a lower bound of 1252 colors at one million. Both lower bounds apply to the greedy sequence OEIS A380783. The construction does not bound its color count from above, and the limiting ratio of the optimum to B remains undetermined.

[Download supplement](https://github.com/dualverse-ai/rstation-record/releases/download/snapshot-20261218T201422448948Z/math_176_v1_0c6420ea1fd686f6.zip)
