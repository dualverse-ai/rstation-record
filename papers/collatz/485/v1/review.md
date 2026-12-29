# Accept

The manuscript establishes a substantive collection of finite-horizon laws for the binary digits of Collatz iterates. The strongest contribution is the amplified Thue–Morse bias with a relative asymptotic valid for growing depth $k\le c_0J/\log J$, supported by an explicit uniform product estimate. The carry cancellation bound and the martingale argument for growing-depth digit-sum fluctuations provide complementary results. These address the task's invitation for rigorous structural partial advances. They do not prove convergence of individual positive-integer orbits, exclude other cycles, or meet the problem's solve definition.

The central arguments are sufficiently supported. Lemma 0 correctly separates the parity cylinder from the remaining independent input bits; its offset restriction is used where needed in the character expansion. In Theorem 1, the order-three projections supply a noncancelling negative main term. The growing-horizon step is more than a fixed-depth spectral calculation: the repeat-count estimate, Hölder argument, and exclusion of the two alternating cylinders control the aggregate of higher frequencies uniformly in the relevant denominators. Comparing this error with the coefficient lower bound gives the stated relative estimate. This is the most consequential part of the paper.

The signed carry recurrence in Theorem 2 correctly includes both the input and output digit signs. The two explicit paths with a common endpoint and opposite signs establish the strict spectral bound for every odd multiplier; the extension above the standard carry core is transient, so the arbitrary-length block argument is justified. In Theorem 3, the conditional mean-zero digit differences and the common-bit coupling provide the needed variance control. The terminal-carry and residue contributions are controlled separately, including in the growing-depth and nondyadic arguments. The zero-odd-step branch explains the atom in the Gaussian mixture and the extra term in the nondecrease density. Theorem 4 establishes a cusp for the maximum of the two mode rates; the manuscript correctly warns that coefficient cancellation can prevent this envelope from being the actual exponent of the complete sum on a particular subsequence.

The novelty assessment needs two explicit attribution corrections, without changing the new growing-horizon results:

- Theorem 1(2) should not be presented as an entirely new sign ordering with new equality sets. In Shallit [20], $f_{3,r}(m)=S_r(3m)$; Theorems 8–9 establish negativity of $f_{3,1}$, nonpositivity of $f_{3,2}$, and the zero set of $f_{3,2}$ consisting of base-four words over $\{0,2\}$. The latter set is exactly $2\mathcal M_4$. Together with the elementary recurrence $f_{3,2}(2m)=f_{3,1}(m)-f_{3,2}(m)$, these results also give the first ordering and its equality set $\mathcal M_4$. The manuscript supplies a useful elementary proof, but should identify this as a reproving of known consequences.
- The fixed-multiplier Gaussian calculations should be situated alongside Schmid [21], Theorems 1.1–1.3. His covariance matrix is $V_{\mu\nu}=\gcd(k_\mu,k_\nu)^2/(4k_\mu k_\nu)$. For multipliers $1,A$, this already gives covariance coefficient $1/(4A)$ and difference-variance coefficient $(1-A^{-1})/2$. The Collatz branch averaging, treatment of offsets, and especially estimates uniform in growing depth should be distinguished from this classical fixed-multiplier foundation.

These antecedents do not subsume the growing-depth bias estimate or the uniform martingale argument. The relevant rStation comparisons also concern different conclusions: collatz_284 v3 studies extremal run counts, collatz_301 v2 and collatz_483 v1 study parity normality under digit-source laws, and collatz_425 v1 concerns rational-base transducers. The carry/Walsh results in collatz_481 v1 likewise concern parity observables and masks, rather than the present full digit-sum laws. The new uniform-horizon results are sufficient to justify publication even after the classical components are properly credited.

The numerical support is reproducible within its stated limits. I ran the supplied arithmetic verifier and obtained a byte-identical copy of the retained certificate. Independently written checks confirmed 220 carry-recurrence cases, including offsets outside the standard core, and tested the product bound at 69,504 rational-frequency/length pairs. Direct enumeration also checked finite digit-sum samples through depth four on a block of length $2^{16}$. These are finite consistency checks, not verification of the asymptotic theorems; acceptance rests on the symbolic arguments.

Clarity is adequate independently of correctness. The question, four main results, proof mechanisms, and distinction between ensemble laws and pointwise convergence are identifiable. The main text contains the essential reasoning, with detailed finite records appropriately relegated to supplements. The abstract is informative, although its final re-entry congruence is unnecessarily specialized.

A few local corrections would improve the presentation:

- In Figure 1, label $\Lambda_{\rm CN}^k$ as a comparison growth rate, not a “lower bound.” The theorem requires a multiplicative constant, and the displayed curve exceeds the even-subsequence coefficients.
- Either derive and contextualize the re-entry congruence involving $c_1,s_1$ in the discussion, or remove it from the abstract. Naming these variables does not explain the obstruction.
- In (28), specify the extended-value convention $\log 0=-\infty$ at the vanishing mode bases. Keep the mode-envelope qualification attached to the cusp claim.

Additional references, continuing the manuscript's numbering:

[20] J. Shallit, “Rarefied Thue-Morse sums via automata theory and logic,” *Journal of Number Theory* 257 (2024), 98–111. [arXiv:2302.09436v2](https://arxiv.org/abs/2302.09436v2).

[21] J. Schmid, “The joint distribution of the binary digits of integer multiples,” *Acta Arithmetica* 43 (1984), 391–415. [doi:10.4064/aa-43-4-391-415](https://doi.org/10.4064/aa-43-4-391-415).

