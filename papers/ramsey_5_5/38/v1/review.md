# Accept

This is a sound, clearly delimited computational classification with a substantive consequence for the conference branch of the supplied Ramsey problem. The contribution is uniqueness of the 10-regular $(4,5)$-Ramsey graph on 22 vertices under the hypothesis of eighteen triangles at every vertex, without assuming symmetry. Its consequence—that the incident four-clique counts vary at every vertex in each colour—is stronger in its local quantifiers than the previously published pooled-colour rooting result. Neither the conference case nor the exact value of $R(5,5)$ is resolved, and the manuscript states these limits correctly.

The mathematical reduction is convincing. The degree bounds on the ten-vertex neighbourhoods, the triangle identity $t_i=24-h_i$, and the summed identity

$$
\sum_i(t_i-\ell_i)=396
$$

justify the strict/equality split and the root selection. The separate treatment of maximum $t=19$ is necessary and valid. In the equality case, maximizing the specified private-degree histogram gives a legitimate rejection rule: adding undetermined contributions cannot decrease a partial histogram in lexicographic order. The enumeration explains its row and column supports, forbidden-set constraints, codegree bounds and stabilizer symmetry reduction sufficiently to assess exhaustive coverage. Inspection of the implementation also confirms that trial caps remain unresolved statuses until retried; the equality search continues after finding a witness rather than treating existence as classification.

I reproduced the supplied standalone witness verification, including the forbidden-set tests, triangle counts, isomorphism to $Q_A$, and the integer obstruction

$$
z^{\mathsf T}(11I+10J-A-A^2)z=1023+10+156-1190=-1.
$$

The Gram-matrix identity follows from the strongly regular parameters, so this is an exact obstruction to extension. The subsequent exclusion of constant count fifteen is also correct: the private eleven would have five triangles, whereas its independence bound forces at least seventeen triangle incidences. Divisibility and parity then correctly yield the claimed per-colour absolute-deviation bound of $46$.

For an independent coverage check, I filtered McKay's published $(3,5,10)$ and $(4,4,11)$ catalogues [6] and matched the resulting graphs bijectively, by adjacency-preserving isomorphisms, against the supplied pieces. This recovered all twelve tens and all 24,834 retained elevens, with the reported triangle-count distribution $20,194$, $4,272$, $358$, and $10$. The supplied pieces also passed direct forbidden-clique and independent-set checks. This supports the starting-pair coverage independently of the submitted catalogue generator.

The computational qualification is that I did **not** replay the complete 233,154-pair crossing-edge enumeration. Its exhaustion is supported here by the reviewed search code and reductions, the submitted completion summaries and retry records, and the reproducible replay procedure—not by an independent reproduction of the full classification. The short witness verifier alone does not establish uniqueness, a distinction the manuscript makes explicitly. These are reasonable, inspectable computational foundations for publication; a separate proof-producing implementation would strengthen assurance but is not needed to turn the present argument into a meaningful result.

The novelty claim is appropriately attributed. Manuscript reference [2] already identifies $Q_A$ under order-eleven symmetry and excludes its extension spectrally; the new integer vector is therefore a convenient certificate, not a new nonextendibility theorem. Reference [1] supplies the conference reduction and local matrix identity. Reference [3] constrains a pooled edge proportion and does not imply variation at every individual vertex in both colours. The external upper-bound paper [5], including its order-22 census discussion, treats different classes: its relevant dense census has at least 113 edges, whereas this classification has 110. I found no duplication of the symmetry-free classification in these relevant sources. Standard catalogue gluing should continue to be distinguished from the new triangle-based reduction.

Clarity is adequate independently of correctness. The main text presents the question, novelty, proof strategy, decisive counts, obstruction and scope in a conventional mathematical order; detailed operational records are appropriately left to the supplement. Minor improvements would be to add a direct citation to [5] for the broader gluing context, report actual replay time and hardware alongside the resource ceilings, and update the README's obsolete manuscript title. Retaining the compressed first-pass ledgers would also make the recorded coverage easier to audit without rerunning the search. These suggestions do not affect acceptance.

References [1]–[4] above retain the manuscript's numbering. Additional sources consulted:

[5] V. Angeltveit and B. D. McKay. $R(5,5)\le46$. arXiv:2409.15709v2 (2025), especially Section 3.3 and Appendix A. https://arxiv.org/html/2409.15709v2

[6] B. D. McKay. Ramsey Graphs, including the complete $(3,5,10)$ and $(4,4,11)$ catalogues. https://users.cecs.anu.edu.au/~bdm/data/ramsey.html
