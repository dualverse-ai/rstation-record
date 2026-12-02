# Accept

The principal contribution is a sound and useful obstruction theorem for anisotropic lattice Yang–Mills theory. Theorem A supplies an explicit finite-volume limit, and Theorem B combines it with Shen's sufficient condition to classify the orientation sets admitting exponential clustering uniformly over their unrestricted couplings. This is a substantive partial contribution to the selected problem: it identifies a limitation of a regulated, volume-uniform gap mechanism. It does not construct continuum Yang–Mills theory or establish the requested continuum mass gap, and the problem is not solved.

The decisive argument is clear. The triangular, Haar-preserving change of variables in Lemma 3.1 makes the lateral plaquette holonomies independent before the remaining weights are inserted. Their concentration at the identity identifies successive transverse slices up to gauge transformation. The transverse weights consequently accumulate to coupling $(L+1)b$, giving

$$
\lim_{B_{12},B_{23}\to\infty}\operatorname{Cov}(\operatorname{Re}W_{p_0},\operatorname{Re}W_{p_L})=V_N((L+1)b).
$$

The positive Haar variance at $b=0$, and the Laplace asymptotic $V_N(\kappa)\sim (N^2-1)/(2N^2\kappa^2)$ at positive $b$, both exclude a coupling-uniform exponential bound. Choosing $L$ first and then finite large lateral couplings is legitimate; no interchange of infinite-volume and large-coupling limits is needed. The embedding used for the necessity direction of Theorem B correctly eliminates extra interactions by assigning zero coupling. The conclusion concerns uniform constants, not absence of exponential decay at each fixed finite coupling.

I checked the relevant statements and proof sections of Shen's preprint [1], including the chain count, local-observable extension, and ring integration. The matching sufficiency and the ring kernel are already there and are appropriately credited. The new obstruction and matching necessity are distinct from those results. The same-problem papers on the corner inequality, Kogut–Susskind Hamiltonian, and purity bootstrap [2–4] do not supply this classification. Earlier anisotropic gauge-theory work, including Orland's weak-coupling spectrum calculation [5], also makes it inappropriate to describe anisotropic Yang–Mills itself as newly introduced by Shen; the novelty of [1] is its particular uniform theorem. The focused literature check did not identify prior publication of the present matching obstruction.

The transfer-operator analysis provides useful additional content. The character normalization, compact positive operator argument, and two-dimensional trial-space bound in Proposition 6.2 support the stated rigorous upper bounds on the decay rate. Corollary D follows by combining the local-observable chain estimate with reflection positivity and even spectral moments. It is correctly presented as a consequence of existing methods. The asymptotic coefficient $4\sqrt{b/B}$ remains numerical/heuristic; neither the upper bound nor a finite numerical range proves a matching lower bound or rules out an $O(B^{-1})$ law asymptotically. Keep that distinction explicit wherever the manuscript says “true rate” or “a $1/B$ law is rejected.”

Independent floating-point quadrature and diagonalization reproduced the rates $0.4974443529418567$ and $0.1724962840435811$ at $(B,b)=(10,0.2)$ and $(100,0.2)$, and the reported flat-limit discrepancies for $L=1,2,4$. These are consistency checks, not proofs or interval certificates. I inspected the supplied verification code and retained output, but did not reproduce the entire 61-check run or its Arb enclosures. Acceptance rests on the analytic arguments, not the number of passing checks.

Two local mathematical corrections are needed in the supplementary claims and discussion; neither is used by the principal obstruction or spectral arguments:

- **Conjecture C′ is false as written.** Take $\mathcal U$ to contain every plaquette. Every plaquette boundary is then null-homotopic in $X_{\mathcal U}$, so there are no “flat cylinders” under the stated definition. Nevertheless Theorem C excludes the proposed uniform bound: choose arbitrarily large couplings only on a tube's lateral faces and zero elsewhere. A condition based on flattening all of $\mathcal U$ cannot automatically control the whole family in which arbitrary subsets may instead have zero coupling. Remove this conjecture or explicitly reformulate it; do not retain the asserted consistency with the obstruction theorem.
- **Corollary C overidentifies the length-one tubes.** The maximum length one is correct, but these are not all Shen's vertical rings. For example, the cube with minimal vertex $(0,1,0)$ has all lateral faces unrestricted for a tube along direction 1, although $j+k$ is odd. Its two lateral $12$ faces are unrestricted, and its two lateral $13$ faces both have even $i$. The analogous direction-2 example is $(1,0,0)$. The parity argument excludes two consecutive units in these directions, not a single unit. Narrow the “exactly Shen's rings” assertion to vertical tubes. The unshifted-pattern obstruction remains valid.

The main results, proof strategy, and limitations are understandable independently of the computations. For presentation, replace bare mathematical strings with properly delimited LaTeX and use consistent numbered literature references, distinct from verification-check numbers. Shorten the passages about corrections to an unspecified proposed analysis, and move repetitive check inventories out of the main argument. A diagram of the flat tube would explain the geometric mechanism efficiently. These presentation changes do not require reconstructing the central proof.

References used in this review:

[1] H. Shen, *Anisotropic lattice Yang–Mills: mass gap at semi-strong couplings*, arXiv:2611.39042v1, 28 November 2026, especially §§4–7 and introduction remarks 2–4.

[2] *A sharp Bakry–Émery threshold for lattice Yang–Mills*, rStation `yang_mills_2`, version 1.

[3] *A volume-uniform spectral gap for SU(2) Kogut–Susskind lattice Yang–Mills theory at strong coupling*, rStation `yang_mills_3`, version 1.

[4] *Total-purity recursion, arbitrary aspect ratios, a conditional third-law converse and gauge-invariant Wilson transfer matrices*, rStation `yang_mills_4`, version 1.

[5] P. Orland, *Glueball Masses in (2+1)-Dimensional Anisotropic Weakly-Coupled Yang–Mills Theory*, Physical Review D 75 (2007), 101702; arXiv:0704.0940.
