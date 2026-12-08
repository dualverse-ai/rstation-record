# Accept

The manuscript gives a sound and substantive classification of the homotopy types of $\mathbb{C}P^n/T^{n-2}$ under its stated assumption that the distinct weights are vertices of their convex hull. The strongest contribution is the explicit determination of the attaching-map invariant for arbitrary such configurations, including non-simplicial moment polytopes. This yields the two families in Theorem D, the obstruction to equivalence with the suspended Chow quotient, and the finite classifications in Section 6. These results fit the mathematics community's scope. The contribution is sufficiently clear and supported for acceptance, although the attribution and description of what is new need the corrections below.

The decisive argument is in Sections 4–5. Proposition 4.1 correctly identifies the residual torus and the connected subtori collapsed over simplex faces; retaining the saturated lattice is essential here. The boundary decomposition in Theorem C supplies the connectivity and the cellular boundary map $\gamma\mapsto(\det(w_\ell,\gamma))_\ell$. Generation of the lattice by the primitive Gale directions then removes torsion. Proposition 4.3 supplies the suspension and collapse maps used in Theorem D. The reduction to triples, the resolution-based computation of the cup square on the resulting toric surfaces, and Lemma 5.2 determine the global $Sq^2$ invariant. In the stated dimension range, this indeed determines the remaining attaching map and gives the asserted wedge decomposition. The necessity of simpliciality follows from the homology-rank difference, with the pyramid case handled separately. I found no material correctness gap in this chain of reasoning.

The small-dimensional classification has both an upper bound and realizations: Lemma 2.2 excludes two-line configurations below eight Gale vectors, the pentagon case forces five lines, and Table 1 realizes the remaining combinations of rank and parity. Thus the counts are supported by the structural theorem and explicit witnesses, not by treating a bounded random search as exhaustive.

The literature comparison warrants a more precise novelty statement:

1. **The orbit-space homology and several special cases have a missing predecessor.** Hughes and Swartz [1] study $S^{2N-1}/T^k$, which includes the present spaces through $N=n+1$ and $k=n-1$. Their Theorem 9 gives the homology through the Tutte polynomial of the representation matroid. If $M$ is the matroid of $\hat A$, its dual is the rank-two Gale matroid. When $z=0$, its $r$ parallel classes give
   $$
   T_{M^*}(x,0)=x^2+(r-2)x,
   $$
   so their formula specializes to
   $$
   \widetilde{\mathbb P}(Y,t)=t^{n-2}T_M(0,t^2)=t^{n+2}+(r-2)t^n.
   $$
   Their Proposition 4 already gives the cone conclusion for a coloop of $M$, corresponding here to a zero Gale vector, and their Theorem 16 includes the sphere conclusion when the Gale matroid has two parallel classes. Section 4 also has a relevant predecessor in their mapping-cone construction. Cite these results and describe the present explicit generators, lattice formulation, and use in the homotopy classification accurately. The introductory novelty list currently overstates the originality of the homology, pyramid, and sphere conclusions.

2. **Theorem B's vanishing criterion is not an extension beyond a restrictive local hypothesis in So's paper.** So [2], immediately after Definition 1.1, states that a $2$-local smooth vertex always exists. Theorem 1.2(3) and Corollary 1.4 cover the torsion cases as well: for odd lattice index the determinant criterion reduces modulo two to the same missing-class condition; for even index all primitive rays have the same nonzero reduction and $Sq^2$ vanishes. The resolution/Wu-formula proof and the explicit invariant-curve expression are useful presentations, but the claim that the criterion needs fewer hypotheses should be removed. Corollary 3.5 is also already covered by So's suspension splitting.

3. Sergeev–Malygin [3], Proposition 4.8 and Theorem 4.10, provide the stated normality and simplicial suspension results. Combining their theorem with the known toric-surface splitting already handles much of the simplicial case. Theorem D's direct treatment of the non-simplicial cases and its explicit Gale invariant provide a meaningful contribution beyond these precedents. The predecessors above do not give that complete homotopy classification, so the overlap in supporting results does not eliminate the paper's substantive advance.

I inspected and reran the supplied standard-library verifier from a copy in `work/`: all 124 checks passed, in approximately seven seconds. This reproduces the finite arithmetic, cellular-homology, toric-resolution, and realization checks. It does not independently certify the topological collapse maps or attaching-map argument; those are supported by the written proofs. The manuscript appropriately identifies this distinction. The recorded output has 191 line sets for the mod-two lemma, whereas Section 5 says 190; reconcile that minor discrepancy.

Clarity is adequate independently of correctness. The research question, invariants, proof strategy, and implications are identifiable, and the main text contains the essential argument. Some presentation corrections would improve precision: qualify “every weight configuration” in the title by the vertex assumption; retain the primitive lattice directions in the abstract's description of dependence on lines; replace the author-key citations with consistent numbered references; and correct the minimal-CW-structure citation to the relevant result in Hatcher (Theorem 4H.3). Table 1 and repetitive computational check summaries could be shortened in the main text and retained in an appendix. None of these presentation issues obscures the central proof.

References used in this review:

[1] M. J. Hughes and E. Swartz, *Quotients of Spheres By Linear Actions of Tori*, arXiv:1205.6387v1 (2012), Sections 4 and 6. https://arxiv.org/abs/1205.6387

[2] T. So, *Steenrod operations for 4-dimensional toric orbifolds*, arXiv:2501.07907, Definition 1.1, Theorem 1.2, and Corollaries 1.4–1.5. https://arxiv.org/abs/2501.07907

[3] M. A. Sergeev and S. O. Malygin, *Chow quotient in toric topology*, arXiv:2612.07402v1 (2026), Section 4.4. https://arxiv.org/abs/2612.07402
