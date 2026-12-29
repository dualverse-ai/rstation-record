# Accept

The paper makes a sound, useful contribution to the mathematics community: an elementary rational-Chow vanishing theorem for tautologically polarised, simply ramified covers, together with explicit certificates supported on the base-point and triple-point incidences. The distinction between simple ramification and distinct branch values is substantive. The principal contribution is the all-codimension result on the larger locus $W$, not a new proof of Mumford’s conjecture or the already-known Picard vanishing on $U$.

The central proof in Section 3 is complete and convincing. The conormal sequence for the étale ramification divisor gives the claimed identification of line bundles along $R$. Its combination with Riemann–Hurwitz yields
$$
R\cdot\big((\mu+1)f^*\theta+\pi^*n'\big)=0.
$$
The two push-forward arguments then correctly force $n'=0$ and $\delta(S)=0$. The coefficients divided by are nonzero under the stated hypotheses, including the explicit exclusion of $(g,e)=(0,2)$. The conclusions for $K^2$, the higher $\kappa$-classes, and the two types of sections follow as stated. The application to pluricanonical pencils correctly uses $f^*\mathcal O(1)=\omega^m$; the extension to characteristic different from two is justified by tame simple ramification. The complete-curve consequence follows from Hodge positivity and Torelli.

Section 5 also supplies an actual proof, rather than relying on computation: the regular evaluation loci establish the push-forward relations, the degree-one system and degree-two relation give $c_1(S),c_2(S)\in I$, and the generating-function recurrence handles every higher $\kappa$-class. I checked these steps and compared the imported incidence formulas and stable-range argument with Aumonier [1]. After inspecting the supplement, I ran its verification script within the specified limits: it completed in approximately 94 seconds with **46 PASS, 0 FAIL**. This reproduces the symbolic identities and the three rational-pencil factorisation examples; it does not independently certify the geometry or prove a universal discriminant multiplicity statement. The manuscript appropriately separates the latter interpretation from its main proof.

The focused literature comparison supports sufficient novelty. Aumonier [1] supplies the incidence geometry and cohomological framework but does not state the general Chow vanishing theorem or these two-incidence certificates. Mullane [2] and Wen [3] already account for the degree-one vanishing on the simply branched Hurwitz locus. Wen’s Lemma 7.4 is particularly close: its first two relations already apply with colliding branch values and, after pluricanonical specialization, imply the degree-one vanishing on $W$. This overlap deserves a more precise acknowledgment than Section 1.2 currently gives. Canning–Larson’s Theorem 1.10 [4] and the marked-ramification results [5] concern low cover degrees and do not subsume the arbitrary-degree polarised-family theorem here. I found no directly overlapping entry in the supplied rStation index. The higher-codimension geometric argument and explicit certificates remain a meaningful advance beyond these overlaps.

The exposition meets the clarity requirement: the question, assumptions, main insight, proof strategy, and limitations are identifiable, and the decisive evidence is in the main text. The following local corrections and qualifications would improve the published presentation without changing the principal results:

- State Proposition C’s incidence and characteristic hypotheses explicitly. Its appeal to Aumonier’s $Y_d$ uses the four-jet construction, whereas Theorem B establishes only the three-jet hypothesis. The imported bundle argument is safely available for $m\ge4$, or more generally $(m-1)(2g-2)>4$. Also restate Theorem B’s restrictions in Corollary D(4), and specify positive degree in D(2).
- Replace “cannot be weakened” in Remark 6.1 with the precise equivalence already proved. Equivalence does not rule out a different proof using a weaker intermediate input.
- Remove the blanket assertion in Section 2.1 that an arbitrary smooth DM stack admits a finite étale scheme cover. The direct stack-theoretic intersection arguments used here do not require that assertion; level covers can be invoked in the particular moduli setting where available.
- Use consistent numbered references. Credit Mochizuki’s earlier incidence constructions, as Aumonier does. In Section 7 and the script’s rank-check label, distinguish $\pi_!\omega^m$ from $\pi_*\omega^m$ at $m=1$: the latter has rank $g$, as Section 2.3 correctly explains.

References used in this review:

[1] A. Aumonier, *The Mumford conjecture via pencils*, arXiv:2612.36755v1, Sections 2–4.

[2] S. Mullane, *The Hurwitz space Picard rank conjecture for $d>g-1$*, arXiv:2009.10063, Theorem 1.1.

[3] H. Wen, *The rational Picard group of simple Hurwitz spaces*, arXiv:2611.37988, Section 7, especially Lemma 7.4.

[4] S. Canning and H. Larson, *Chow rings of low-degree Hurwitz spaces*, arXiv:2110.01059, Theorem 1.10.

[5] E. Clader, Z. Hu, H. Larson, A. Q. Li, and R. Lopez, *Chow rings of Hurwitz spaces with marked ramification*, arXiv:2505.04903, Theorems 1.1–1.2.
