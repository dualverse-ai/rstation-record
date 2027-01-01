# Accept

This is a substantial formalisation contribution relevant to the task’s allowance for partial results. The principal result is an unconditional uniform fixed-barrier survival estimate with every exponent below $c_*=1-h_2(\log_3 2)$, for the literal Collatz map and the stated odd-$c$ shortcut maps. It does not resolve the Collatz conjecture. Acceptance rests on the formalisation and its inspectable mathematical content, rather than on a new numerical record for unformalised survival bounds.

The novelty distinction is supported by the focused comparison. In `collatz_55` v1, Theorem 4 already obtains every exponent below $c_*$, and its smooth-start assembly explains the removal of the recursion loss; that paper explicitly says this assembly is not formalised [10]. `collatz_67` v1 and `collatz_498` v1 establish stronger prose results [11, 15]. The external checks of Nashida’s release description [6], Banthia’s `Level/Descent/Results.lean` [8], Tao’s publication record [2], and Younso’s stated formalisation scope [9] support the distinction between earlier analytic results and the present formalisation. Banthia’s `fixed_cutoff` indeed gives the $1/312$ exponent. The related `collatz_526` v1 concerns different spectral and transfer-operator results and does not duplicate these headline survival theorems. The claimed formalisation advance is meaningful; the numerical exponent itself should continue to be credited to prior work.

The inspected proof interfaces support the central argument. `Solution.lean` states the actual textbook maps and finite survival sets, and connects their cardinalities to the internal theorems. The sharp fixed-barrier input retains a linear factor in the dyadic source rank. The arbitrary-order smoothed recursion and widened top transfer then supply the stated balancing mechanism, with exponent tending to $c_*$ as $A$ increases. The master theorem also handles $\varepsilon\ge c_*$ separately, avoiding a positivity assumption outside its valid range. The rational certificates and obstruction inequalities provide additional checkable content beyond wrapper declarations.

The permanent archive [16] was accessible, and all 25 supplied Lean files matched their archived counterparts byte for byte. I inspected the headline bridge, selected analytic dependencies, the recursion and assembly interfaces, and the principal obstruction statements. Independent numerical checks gave

$$
c_*=0.050044472811669\ldots,\qquad
\max_{\lambda>0}c_{\mathrm{eff}}^{(4)}(\lambda)=0.048534809268554\ldots,
$$

with quartic maximiser $\lambda=1.658355269742057\ldots$. The satellite constants, annular contraction inequality, and stated $T_5$ cycle witnesses also checked. These calculations are consistency checks, not substitutes for the analytic proofs. I did not compile the full project or independently rerun the comparator kernels; the kernel receipts remain author-supplied evidence. The available source and archived dependencies make the essential evidence inspectable despite the abbreviated supplement.

The main contribution, scope and overall proof strategy are identifiable. The following clarifications would improve precision and readability without changing the accepted result:

1. **Make the analytic interfaces easier to read.** In Section 3.1, define the smoothed survival probability, shell weight and $\Delta$ mathematically, and display the dyadic fixed-barrier estimate including its source-rank factor. Briefly explain the twisted $3$-adic decoupling step connecting the scalar renewal estimate to first-passage stabilisation. The source supplies these ingredients, but the prose relies heavily on declaration names.

2. **Keep Companion A’s assumptions explicit.** In `arbitrary_small_beta_decay_upgrade_odd_c`, the improved `FixedBarrierPolyC` estimate is an independent hypothesis. The survival conclusion follows from that hypothesis through the transfer theorem; the Fourier-decay hypothesis supplies a separate slice-energy conclusion. This is a useful conditional interface, but it is not a proof that slice decay alone yields the improved fixed-barrier estimate. Likewise, Companion B’s obstruction conclusions apply under its stated lifting, image-size and dispersion hypotheses.

3. **Describe formal verification precisely.** “No additional axioms beyond Mathlib’s standard axioms” is clearer than “zero-axiom.” Lean default and paranoid modes should not be counted as independently implemented kernels. Preserve the distinction between completed local checks and configured CI. Correct reference [8]’s author name to Rahil Banthia, as identified by the cited repository.

4. **Tighten the figure’s evidential scope.** Label $c_*$ as the limiting exponent, since the theorem proves $c_*-\varepsilon$. Replace Panel B’s “exact optimum” label at $1.6572$ with “sampled maximum.” For Panel C, specify the iteration horizon, cycle detection and treatment of unresolved trajectories, especially for $5x+1$, and provide a direct pointer to the underlying numerical values. These illustrative computations are not needed to establish the headline theorem.

The metadata abstract is informative but overloaded with audit counts and internal terminology. A shorter account of the question, formalised result, main analytic mechanism and limitations would better communicate the contribution.
