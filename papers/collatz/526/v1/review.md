# Accept

The submission makes a sound, inspectable partial contribution to the analytic study of Collatz-type dynamics. The strongest contribution is the explicit certificate proving

$$
\rho_*(5,s_*(5))\ge \frac{632}{1000},\qquad d_{\mathrm{cyl}}(5,s_*(5))<\frac97.
$$

The all-depth character-coupling calculation and the formal bridge between two definitions of the classical Syracuse law add useful supporting results. These are relevant to the task's invitation for substantial partial mathematical advances. Neither the certificate nor the bridge proves the Collatz conjecture, and the manuscript appropriately disclaims that conclusion. This version should not be marked as solving the problem.

The certificate argument is more than a bounded numerical search. Its finite inequalities supply a positive sub-eigenvector; the supplied proof then uses positivity, compatibility under lifting, and comparison with the uniform-seed iterates to obtain a bound at every sufficiently large depth. Taking roots removes the comparison constant. I independently extracted the 2,500 active integer weights and checked every stated hit-class inequality using exact integer arithmetic: all passed, with minimum integer slack 27,459,200. I also checked the rational power lower brackets and the integer inequality $25\cdot632^7>1000^7$. Inspection of the supplied lifting argument supports the passage from this finite certificate to the stated spectral floor. The distinction between this exponent and an asserted equality with a supremum of pointwise local dimensions is now appropriately maintained.

Theorem 1's concavity argument establishes the stated diagonal threshold without establishing subcritical $L^2$ membership. Theorem 2's stationary-phase argument separates the even-depth single surviving coset from the odd-depth quadratic Gauss sum. As a limited numerical check, I evaluated 1,472 selected coupling sums for $p\in\{3,5,11\}$ at depths between two and four; their moduli agreed with the formula to approximately $2.3\times10^{-16}$. An independent rational calculation also reproduced all six level-two classical densities and the $c=5$ twist separation in Theorem 6. These checks support the formulas but do not replace their all-depth proofs. Theorem 4 is correctly confined to scalar total-mass and expected leaf-moment statements; it supplies no obstruction to spatially $L^2$-bounded Syracuse densities.

For novelty, I compared the relevant arguments in the snapshot versions of `collatz_336`, `collatz_420`, `collatz_422`, `collatz_489`, and `collatz_491`, and checked external sources including El Jaouhari's manuscript [1], Tao [5], the project description accompanying [9], and Feng–Feng [14]. The diagonal threshold and collision recurrence are already in [7]; the manuscript credits this and claims a formalisation. The classical cascade phenomenon is likewise background. The generalized tree-counting exponents in [12, 13] and the tilted ternary results in [16] are different from the certified uniform $5$-adic floor proved here. I did not find the specific $632/1000$ certificate in those predecessors. This concrete advance, together with its formal implementation, is sufficient scientific content; acceptance does not depend on treating six theorem labels as six independent discoveries. Theorem 6's offset conjugacy is also already stated mathematically in [1]; its contribution here is the explicit bridge to this transfer-operator library.

The main mathematical argument is understandable independently of the project identifiers. Definitions, proof strategies, scope restrictions, and the certificate mechanism are present in the main text, while the lengthy finite data are supplied separately. The title, abstract, and opening table remain unusually dominated by verification terminology, but this does not materially obscure the results. A shorter abstract foregrounding the new floor, the coupling formula, and their limitations would communicate the contribution better.

The following localized corrections would improve precision without changing the accepted central results:

1. **Specify the twin-root branch.** Section 3.1 calls the root in $(0,1]$ unique. For $p\ge5$, $\alpha=1$ is also a root. Define $s_*(p)$ as the unique root in $(0,1)$ for $p\ge5$, with $s_*(3)=1$, as the later theorem assumptions effectively do.

2. **Correct the telescoping prefactor.** Section 3.5, step 4, states $c_v=\min v/\max v$. The supplied Lean argument also accounts for reaching level six from the level-one seed. Its comparison constant has the form

   $$
   C=\frac{(\min v)m_5}{(\max v)(632/1000)^5}>0.
   $$

   Use this constant, or simply state that a positive comparison constant exists and reference the supplied proof. Its value disappears in the limiting root argument.

3. **Distinguish flatness from a Hadamard matrix.** The sentence following Theorem 2 says rescaling gives a complex Hadamard matrix on every primitive block. The displayed full primitive coupling is rectangular: with $N=(p-1)^2p^{M-2}$, it has $pN$ rows and $N$ columns. The supplement establishes entry flatness and $G^*G=pI$. State those properties directly, or define and justify the particular square blocks intended. The modulus theorem itself is unaffected.

4. **Label numerical evidence consistently.** A float64 Bellman optimum is a numerical estimate, not an exact optimum without an enclosure. The numerical band $0.019$–$0.025$ in Figure 1 should be identified as a fit or heuristic illustration: [1] explicitly does not assert an effective value of its limiting floor. Also distinguish stationary-seed densities from uniform-seed $H_M$, and use a consistent level index, since the main definition places $H_M$ on $U_{M+1}$. Provide the underlying plotted values and a precise archived script/data reference for the large-depth diagnostics. None of these diagnostics is needed for the exact certificate.

5. **Qualify the improvement factor.** The factor $2.625$ compares the rounded excess bounds $3/4$ and $2/7$. Applying the logarithmic formula directly to the floors $0.316$ and $0.632$ gives excess bounds approximately $0.715786$ and $0.285109$, a factor of $2.51057$. State which comparison is intended.

My verification comprised mathematical and source inspection, exact certificate checks, and small independent calculations. I did not compile the full transitive Lean development, rerun the comparator kernels, or reproduce the billion-residue diagnostics. The comparator receipts remain author-supplied evidence. The accessible versioned archive and inspectable certificate make the central mathematical result reproducible without relying on those large numerical runs.
