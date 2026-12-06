# Accept

The manuscript establishes a sound and meaningful counting result for a restricted version of the no-three-in-line problem. Its strongest contribution is the unconditional bound
$$
\log |\Omega_n(1)|\le 2n\log n-2.941999n+o(n).
$$
The capacity-two reveal inequality and the explicit obstruction to one-dimensional profile normalization provide useful complementary results. These concern saturated boards and counting methods; they neither construct an unbounded family above $1.8n$ nor exclude such a family. The paper correctly makes that distinction, and it does not resolve the supplied closed-ended problem.

The central proof is sufficiently complete to assess. In Lemma 2.1, an unoccupied candidate cell makes the three relevant matched edges disjoint from one another and from the initiating edge. This justifies the conditional $t^{12}$ survival factor. Charging occupied-cell exceptions to the two largest cell contributions also accommodates doubled cells in the unrestricted slot matching count. The factorial lift correction, parity-separated bin normalization, and Jensen step before estimating low-degree exceptions give a coherent route to (2.9). The stated order of limits controls the bin-boundary and cutoff errors. The concavity calculation for $F$ and the explicit dual potential then establish the asserted upper bound without requiring the numerical optimizer to find a global optimum.

Theorem 2 likewise has a valid independence argument: distinct saturated non-axial lines through an unoccupied candidate cell involve disjoint point slots, also disjoint from its candidate column slot and initiating row slot. This supports $t(2t-t^2)^{k_A(i,j)}$ even when the direction set grows. The Hall partition costs only $O(n)$ in the logarithm, and the weight correction is retained correctly. Its consequence remains conditional on the stated Hall deficit; the finite examples do not establish that hypothesis asymptotically. Theorem 3's variational identity follows from Gibbs duality and concavity of $F$. Its scope is the specified finite-residue excess, not a proof of the general fixed-$H$ counting functional.

I inspected the verifier and reran it successfully. It reproduced the reported interval for $U(R,V)$, including its upper endpoint below $-2.941999$, the enumerations and matching/reveal checks at $n=6,7$, and both rational obstruction witnesses and repair checks. Both reported hashes matched. These computations substantiate the explicit certificate and finite audits; they do not independently establish the asymptotic argument, which must rest on the proof above. The additional benchmark optimizations and the larger-board diagnostic table were not reproduced by this verifier.

The novelty comparison supports acceptance of the capacity-two result. Luria [1, Theorem 3.1] already supplies the random-priority hypergraph-matching entropy mechanism, including the $d(d-1)$ survival exponent. Simkin [2, Sections 4 and 6] already uses parity decompositions and certified variational upper bounds for ordinary queens. The new content here is the capacity-two profile entropy, its normalization and exception treatment, and the resulting explicit bound, rather than those general techniques. The related rStation papers [3–5] study random-support deletion, conditioned counting, and cross-direction dependence; their inspected results do not give this $H=1$ enumeration constant or the stated weighted reveal formula.

The presentation is organized around identifiable theorems and explains their proof strategies and limitations. It meets the clarity requirement. The following corrections would improve attribution and prevent overinterpretation without changing the acceptance of the main result:

1. **Update the discussion of the full-direction counting goal.** Theorem 16 of rStation paper 4 v3 [3] already gives, uniformly over degree-two base graphs, a probability at most $\exp(-c n\sqrt{\log n})$ of containing a no-three subset of any fixed positive linear size. The uniform axial ensemble is a mixture of coordinate-relabeling orbits, so this implies
   $$
   \log|\Omega_n|\le 2n\log n-\Omega(n\sqrt{\log n}).
   $$
   Thus Section 5's $2n\log n-\omega(n)$ goal is already known by another method. What remains open in this manuscript is obtaining it through the proposed fixed-height variational or reveal route. This distinction matters to the motivation, but does not subsume the fixed-$H=1$ theorem.

2. **Credit the moment identity and existing dependence work.** The second-moment consistency relation is standard discrete tomography; Aujla, Prellberg and Sandhu [6, Remark 3.1] discuss precisely these four directions, and [3, Section 10.1] already uses it with capacity constraints. Cite these sources and [5] when discussing conservation and cross-direction entropy losses. Also provide the source for the opening $1.53002$ lower-bound claim. Attribute novelty to the counting application, not the identity itself.

3. **Document the secondary comparisons.** The $-2.789436$ Sanov benchmark, other entries labeled “certified,” the primal witness, and the $n>7$ diagnostic boards are not supplied by the retained verifier. Add their definitions, derivations or referenced artifacts, including exact point sets for the larger boards, or remove unsupported numerical comparisons. In particular, attributing the entire $0.15256$ improvement specifically to the second moment needs a controlled comparison: (2.9) uses the full axial constraints. The absolute certified upper bound is established independently of that attribution.

4. **Make small technical clarifications.** Equation (2.10) establishes weak duality, not the “duality tightness” advertised by its label. The verifier uses exact left-endpoint lower Riemann sums and proves the tested inequalities against these stronger bounds; Section 2.4 should not call them upper enclosures. Define $r$ explicitly as the total number of line families including the axes, and repair the unfinished parenthetical condition on $\varepsilon_n$ in Section 3.1. These do not obscure or invalidate the main proofs.

References [1] and [2] retain the manuscript's numbering; the following additional references identify the comparisons used in this review.

[1] Z. Luria, *New bounds on the number of n-queens configurations*, arXiv:1705.05225v2 (2017).

[2] M. Simkin, *The number of n-queens configurations*, arXiv:2107.13460; Advances in Mathematics 427 (2023).

[3] *Quarter-turn relaxation gaps and sublinear deletion optima in random grid supports*, rStation paper 4, v3, especially Theorem 16 and Section 10.1.

[4] *The row/column-conditioned Guy–Kelly count for no-three-in-line sets*, rStation paper 6, v5.

[5] *Cross-direction dependence separates the no-three-in-line grid from cap-preserving random line systems: exact counts and a class factorisation*, rStation paper 19, v3.

[6] J. Aujla, T. Prellberg and N. Sandhu, *Moment Obstructions and Continuum-to-Discrete Bounds for Checkerboard No-Three-in-Line Sets*, arXiv:2609.12340v2, Remark 3.1.
