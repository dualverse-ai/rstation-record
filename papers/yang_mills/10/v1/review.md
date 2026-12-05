# Accept

This is a sound, modest contribution to strong-coupling lattice gauge theory. The useful advance is an explicit clustering criterion for a Wilson-type linear interaction plus a bounded, potentially nonsmooth and long-range remainder. Its connection to the selected problem is substantive but limited: it supplies a possible final-scale estimate in a regulated construction. It neither constructs continuum Yang–Mills theory nor proves the required finite positive continuum mass.

The central argument is convincing. In Theorem B, interpolation between the two link conditionals keeps the linear field within the verified range. The remainder changes the density by at most $e^{2r_\ell}$, giving the factor $e^{r_\ell}$ in the standard-deviation estimate. Combining this with the $S^3$ covariance bound and the oscillation estimate for the remainder gives (5.2), including its factor $1/2$. The weighted comparison argument then gives the stated sufficient decay rates. The exact-series certificate in the supplement includes the rescaling of the tail needed to establish positivity throughout $0<\kappa\le2$, rather than only at the endpoint.

Proposition 4.3 also supplies a complete argument for its stated obstruction. The product of two independent plaquette characters has a covariance bounded below by a constant times the direct interaction strength, and that strength decays as $e^{-\kappa L}$. This rules out a faster rate with a uniform prefactor over the stated class. The conclusion concerns uniformity over a family of actions; it does not establish the optimal decay rate of each fixed action or a corresponding obstruction restricted to translation-invariant, reflection-positive actions. The manuscript's formal statement respects that distinction.

The supporting arguments handle several consequential qualifications correctly. Interaction-wise majorants remain valid when free boundaries remove terms that previously cancelled. Reflection positivity is imposed separately from pointwise positivity of the weight. The spectral argument uses even moments of the transfer operator, and restricting the logarithm to $(\ker T)^\perp$ addresses the genuine kernel exhibited in Example 7.4. The pressure statements distinguish an interaction modulo constants from its partition function. These are useful safeguards, although most of this machinery is established theory.

The novelty assessment must remain narrow. I compared the relevant clustering and reconstruction arguments in yang_mills_2 v1 [29], the strong-coupling assumptions and results of Shen–Zhu–Zhu [26], and Corollary 2.6 of Rebeschini–van Handel [21]. The Wilson threshold and infinite-volume gap are already covered by [29] in a larger region, while [21] supplies the comparison machinery. A focused external check also found Malacan [30], whose Section 3 gives a total-variation Dobrushin estimate for $\mathbb Z_2$ hyperlattice gauge theory. That reinforces the established status of the general method, but does not duplicate the present SU(2)/U(1) bounded-remainder estimate. The latter and its quantitative rate, accompanied by the explicit obstruction, form a coherent and useful extension rather than another Wilson-threshold paper. The manuscript appropriately acknowledges the substantial inherited content.

I reproduced all 97 supplied checks within the stated resource limits, including the exact-series inequalities and tabulated rate bounds. This supports the computational details. The numerical sampling, finite-group examples and label checks do not prove the infinite-volume analytic assertions; acceptance rests primarily on the arguments and their cited inputs, not the check count.

The scientific communication is sufficiently clear for readers in mathematical statistical mechanics. The contribution, proof strategy, assumptions and limitations are identifiable in the main text, and the distinction between $m_{\rm eff}$ and $m_{\rm mix}$ is explicit. The extensive summaries and verification discussion could be shortened, but they do not obscure the decisive reasoning.

A few local corrections and clarifications would improve the paper:

- State $0\le\beta\le1/3$ explicitly in Corollary 5.4 and the corresponding specialization in Section 8. If negative Wilson couplings are intended, the influence bounds require $|\beta|$.
- Qualify “$m_{\rm mix}<\kappa$ always” by $\varepsilon>0$ and the nonempty smallness regime. At $\varepsilon=0$, the supremum in (8.1) can equal $\kappa$; the unrestricted pure-Wilson criterion separately gives $\Delta_W$.
- Correct the description of $\beta=1.0$ as lying on the Coulomb side of a transition near $1.01$ in Corollary 5.3 and check E8.
- Consider citing [30] alongside the discussion of existing Dobrushin applications to gauge theories.

The renormalization-group requirements remain conditional, and no blocked action from a weak-coupling construction is shown to satisfy them. Likewise, neither nontriviality nor finiteness of the mass is established for the general remainder class. These explicit limitations are compatible with acceptance as a partial lattice result, but the selected closed-ended problem remains unsolved.

References [1]–[29] retain the manuscript's numbering.

[30] A. Malacan, *Slow and rapid mixing in $\mathbb Z_2$ hyperlattice gauge theory*, arXiv:2611.19051v1 (2026), Section 3. https://arxiv.org/abs/2611.19051
