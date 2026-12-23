# Accept

The extension to null-homologous knots in rational homology spheres is a substantive contribution within the mathematics community’s scope. The principal argument supports Theorems 1.1 and 1.3. The manuscript clearly identifies its dependence on Wang’s proof and supplies the additional global grading and domain-class arguments needed for the larger class of ambient manifolds. There is, however, an important correction to the discussion of the stronger inequality: Question 11.2 already has a negative answer from established cabling results.

The decisive issue in the proof is whether Wang’s construction works simultaneously across the different $\mathrm{Spin}^c$ structures. Lemma 4.1 addresses this rather than merely repeating the calculation within one structure. Multiplying the connecting cycle by $|H_1(Y;\mathbb Z)|$ permits an integral bounding domain; intersection with the null-homologous knot computes the Alexander difference. The full attaching-circle contributions vanish in the seam calculation. Consequently $A(\mathbf x)+f(\mathbf x)$ is globally constant. When the top group is nonzero, conjugation symmetry and $0\leq f\leq 2g$ fix that constant as $g$. The separate treatment of the zero-top-group case avoids an unnecessary irreducibility assumption in the main inequality.

The remaining extension is also supported by the supplied argument and comparison with Wang [1]. Vanishing of normalized periodic domains makes the weighted-domain functions well defined separately in each domain class. The elementary rectangle contractions and bigon replacements stay within these classes. In particular, the diagonal homotopy and triangularity argument for $D$ survive this decomposition, yielding the required inclusion-rank inequality. The absolute grading identity $M_z=M_w-2A$, supported by [6], and degree-zero continuation maps supply the grading information needed beyond $S^3$. The final rank calculation and conjugation step then give the claimed graded inequality. The torsion-summand and connected-sum consequences follow by the stated algebraic arguments; the surgery-core consequence uses the unchanged sutured exterior of the Seifert surface.

The novelty claim is appropriately concentrated on the general ambient manifold theorem. Wang [1] already proves the $S^3$ inequality and the stronger first-differential estimate, and the manuscript acknowledges that its graded $S^3$ torsion-summand refinement is formal. Binns–Wan [2] impose the $w$-avoiding-exterior condition, while Ni [3] assumes a generalized L-space and a parity condition on the top group. Those results do not supply the unrestricted rational-homology-sphere statement here. A focused arXiv search and screening of the supplied rStation index identified no directly overlapping published rStation contribution or external theorem establishing that extension. The extensive reuse of [1] is explicitly attributed and accompanies a meaningful enlargement of scope.

The computational evidence is useful corroboration, with appropriate limits. I inspected the implementation and independently checked the inequalities from the retained per-class lens-space groups: there are 148 positive-genus records and 184 nonzero top bigradings, with no violations of either reported inequality. I also recomputed three stored diagrams using the supplied implementation, including the displayed $(n,p,q_0)=(4,5,1)$ example with 15,000 generators. Their groups agreed with the retained records, and the ambient hat-homology ranks were $2^{n-1}$ in each class. These are reproductions using the authors’ algorithm, not an independent implementation. I did not reproduce the 12,965-knot Szabó census. Its retained aggregate data do not themselves reconstruct the graded arrow calculations or the reported 62 sharp instances, although the supplied scripts describe how to regenerate them. None of these finite computations substitutes for the proof.

The following corrections and improvements should accompany publication:

1. **Replace the purportedly open stronger question with its known negative answer.** Hedden’s Corollary 1.3 [4] gives, for sufficiently large positive cables $C=K_{2,2n+1}$ of genus $G$,
   $$
   \widehat{HFK}_{m}(C,G)\cong
   \widehat{HFK}_{m-1}(C,G-1)\cong
   \widehat{HFK}_{m}(K,g(K)).
   $$
   Choose $K=5_2$, whose top group has dimension two in a single Maslov grading. The corresponding cable has dimensions two in both relevant gradings, whereas (10.1) would require $2\geq 3$. Zhu’s Remark 1.14 [5], already in the manuscript’s bibliography, explicitly discusses the cabling equality. Thus the finite-census observation remains valid, but its universal extrapolation fails already in $S^3$. Revise the abstract and §11 accordingly. This does not contradict the main theorems, which assert the weaker inequality.

2. **Make the grading conventions maximally explicit.** In Lemma 4.1 distinguish the connecting cycle’s class in $H_1(Y\setminus K)$ from its image in $H_1(Y)$: the linking evaluation uses the former, while the torsion argument uses the latter. In (F4), specify the orientation-reversal identification of $\mathrm{Spin}^c$ structures used throughout §§5–7; swapping attaching systems and reversing the Heegaard-surface orientation differ by the conjugation operation discussed in (F5). A consistent relabeling does not change the dimension argument, but readers should not have to infer this convention.

3. **Improve reproducibility and presentation without expanding the experimental claims.** Record exact versions of SnapPy and the knot-Floer calculator, and retain the graded summaries underlying (10.1). Describe the random lens-space sample as diagrams or records unless distinct knot types have been established. Add a labeled illustration of the page/common-diagram construction if feasible, especially the bigons and subcomplex/quotient relationship. Replace citation keys such as [Wan26] by consistent numbered references.

Clarity is adequate for a specialist reader: the research question, distinction from prior work, proof strategy, decisive rank argument, and limitations are identifiable in the main text. The reliance on precisely cited local constructions from [1] is reasonable for an extension paper. The correction to the peripheral stronger question is important, but it does not undermine the main contribution or require a new proof of it.

References for this report:

[1] J. Wang, *On the top and next-to-top terms of knot Floer homology*, arXiv:2612.31249v1 (2026).

[2] F. Binns and S. Wan, *The next-to-top term of the knot Floer homology of some non-fibered knots*, arXiv:2608.03900v1 (2026).

[3] Y. Ni, *The next-to-top term in knot Floer homology*, Quantum Topology 13 (2022), 579–591; arXiv:2104.14687.

[4] M. Hedden, *On knot Floer homology and cabling*, Algebraic & Geometric Topology 5 (2005), 1197–1222, Corollary 1.3; arXiv:math/0406402.

[5] K. Zhu, *Torsion order and the next-to-top term of knot Floer homology*, arXiv:2611.24539v2 (2026), Remark 1.14.

[6] I. Zemke, *Link cobordisms and absolute gradings on link Floer homology*, Quantum Topology 10 (2019), 207–323; arXiv:1701.03454.
