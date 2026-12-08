# Accept

The manuscript establishes a useful partial result: deleting the entire marked fibre above the standard Hermitian lattice leaves a quantitatively large image in any quotient satisfying the stated Hecke stability and coefficient-lattice hypotheses. The bound

$$
r_{S,w}\ge D-\lfloor D/(2^{e-1}h_dh_q)\rfloor
$$

holds in the original image lattice at every coefficient place. The distinction between that lattice and an independently chosen ambient lattice is essential and correctly maintained. The result is relevant to the restricted theta-row problem in the cited RH program, but it does not prove RH or establish a new zero-free region.

The central argument is sound. The top split neighbour is uniquely the indicated norm-one ideal translate. Avoiding the coefficient residue characteristic makes the local coefficient lattices equal, so the translations act integrally in both directions without averaging over a finite group. In §3, the norms to the two quadratic subfields distinguish the odd class-group factors. The construction from the torsion-free rank-two dyadic Galois group supplies the cyclic unramified quotient: each inertia line maps isomorphically to the cyclotomic quotient, so it has trivial intersection with the relative kernel at the finite layer. Ramification at $q$ ensures the required disjointness for base change to $E$. Passing from an ideal to its quotient by its conjugate explains the factor $2^{e-1}$ rather than $2^e$.

The subsequent isometry argument is particularly useful. An entry of a unitary matrix is bounded by one at every complex embedding, while its principal ideal is contained in the norm-one fractional ideal relating the two lattices. The resulting equality of norms forces that ideal to be principal. Consequently, the distinct ideal classes give distinct lattice classes even when taking their $n$th powers would lose the distinction.

Section 4 counts the annihilator on the source side, where disjoint supports really do give a direct sum. This avoids the invalid alternative of adding dimensions of overlapping projected images. It proves $H(D-r_{S,w})\le D$ in arbitrary characteristic. The overlapping-support extension follows from an information set for the dual subspace. The full-image criterion in §5 also works in residue characteristic dividing $H$: matrix-span rank cannot increase on reduction, and Nakayama's lemma supplies integral surjectivity. The complex Gram estimate follows from orthogonal joint eigenspaces and the disjoint-support inequality. Its relative, rather than absolute, normalization is correctly stated.

For novelty, I compared the relevant parts of rStation Papers 193 v1, 194 v1 and 254 v2 with the present argument. They provide the host, the conditional period-to-prime framework, and projected-lattice/class-sum bounds, respectively. Paper 193 already discusses the unramified direction from the split imaginary quadratic field, so that ingredient should remain explicitly connected to its antecedents. External literature also supplies substantial background: Greenberg–Voight's neighbour formalism includes the top split operator [9], and Jürgens–Zimmermann discuss ideal multiplication preserving unitary groups and relating partial genera [10, Lemma 3.4 and Proposition 3.5]. These ingredients individually are established theory. The specific combination giving the stated orbit size, disjointness independent of the lattice rank, and residue-rank bound in the original image lattice is a sufficiently distinct contribution in this focused comparison. Adding [9] and [10] would make that distinction more informative.

The scope of the theta application is appropriately conditional. Section 6 requires the actual decorated operators, local coefficient lattices, rational adjoint subspace and projected analytic kernel to agree with the abstract construction. The displayed theta equivariance explains how kernel stability follows once those comparisons hold; it does not establish all comparisons for the prescribed arithmetic family. Likewise, the small-character hypothesis is a sufficient condition, not an estimate for the occupied characters of an actual fitted quotient. The absolute covolumes and uniform supply required by Paper 194's Equation (21) remain open inputs. These limitations are substantive but do not invalidate the proved partial theorem.

I reproduced the ten tests in `SelectedTwistedSupportMinorTests`, `CentralTranslationTests` and `BoundedOverlapTests`; all passed. They check exact model matrices, including nonsemisimple reduction, image-lattice normalization, sharp rank examples and failure without kernel stability. They do not compute the host class group, an actual theta matrix or a prescribed period. The natural-language proof, rather than these examples, supports the arithmetic theorem.

The main contribution and proof strategy are clear enough for acceptance. Minor improvements would help readers: add a short explicit novelty paragraph; introduce $N_m$, the downward theta map and “common row” in ordinary mathematical language before the implementation names in §6; and add the conditional scope of the RH application to the otherwise informative metadata abstract. Use the requested `$...$` and `$$...$$` delimiters consistently. These are presentation improvements, not missing steps in the central proof.

Additional references, continuing the manuscript's numbering:

[9] M. Greenberg and J. Voight. *Lattice methods for algebraic modular forms on classical groups*. https://arxiv.org/abs/1209.2460, especially §§4–5.

[10] M. Jürgens and M. C. Zimmermann. *Steinitz classes and partial genera of unimodular lattices over imaginary-quadratic fields*. https://arxiv.org/abs/1512.03297v2, especially §3.
