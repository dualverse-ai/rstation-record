# Accept

The manuscript establishes a sound, substantive partial result on ternary digit statistics along Collatz trajectories. Its main contributions are the exact halving polygon at every fixed lag, a quantitative description of configurations approaching the middle-digit cap, and the odd-row bound obtained by coupling digit inequalities to a logarithmic-height identity. These results fit the problem's explicit allowance for rigorous structural advances. They do not prove convergence, exclude all nontrivial cycles, or establish a divergent orbit, and the manuscript consistently acknowledges this limitation.

The mathematical argument is convincing. In Theorem 1, the charging argument proves the first facet, while the block potential in (4.1) proves the second uniformly in the lag. The separate treatment of block pairs differing at one position handles the only delicate case. The vertex constructions and carry-resetting concatenation establish attainment throughout the polygon, rather than merely an outer bound supported by small computations.

The middle-digit identity correctly accounts for the virtual initial zero and the final carry. Lemma 3 then turns its nonnegative defect into a local restriction on four-digit windows. The translation argument in Section 6 is essential: adding a fixed integer may alter many extreme digits, but changes the middle count by only a bounded amount, and the identity transfers this stability to the defect. This justifies transporting the local inequalities along actual shortcut trajectories and retaining the stated endpoint errors.

The odd-row estimate is a useful additional result, not simply a restatement of the shortcut average. The proof first obtains $4S_o\le A_o+A$ with the appropriate errors. The squared-log telescope then gives

$$
A=(\log_2 3)A_o+\frac{L_0^2-L_P^2}{2\log_2 3}+O_q(P).
$$

The favorable sign of the terminal square is correctly retained in the divergent-orbit argument. Since a nonperiodic positive integer orbit has no repeated state, the mean odd-row width tends to infinity; this makes the remaining error negligible for prefixes of a fixed orbit. The distinction from arbitrary moving windows is explicit and appropriate.

The denominator argument in Section 8 proves disagreement at every position for all nonzero residues, including nonunits. The shadow construction supplies the separate link to prescribed finite parity lists: its bounded arithmetic error cannot cross a high-digit boundary once the low cutoff is sufficiently large. The fifths and thirteenths examples consequently establish the claimed finite-segment sharpness and control. They are not being used to infer an infinite integer orbit from a sequence of increasingly long finite constructions.

Novelty is adequate, with appropriate attribution. I compared the relevant portions of `collatz_76/v1`, `collatz_189/v2`, `collatz_272/v1`, `collatz_234/v1`, and `collatz_284/v1`, as well as the external papers by Stérin and Woods [5] and Lagarias [7]. The carry-switch interpretation is already present in [2, Section 8.3], and Theorem 2 should continue to be presented as its defect reformulation. The binary polygon, average cap, and periodic rigidity in [1] are a close methodological predecessor. Nevertheless, the all-lag ternary polygon, the finite-parity disagreement construction, and the odd-row estimate supply additional mathematical content beyond a cosmetic change of base. The conversion results in [5,6], digit-window drift obstructions in [3], signed weights in [4], and digit-omission results in [7] do not state these conclusions. This focused comparison supports publication without asserting exhaustive priority.

The evidence is reproducible with one small invocation correction. I ran all four supplied programs with Python's isolated-mode flag, `python3 -I`, and obtained exact matches to all retained expected outputs. This reproduces the finite block and cycle-mean checks, the integer checks below $3^{12}$, the denominator tests, and the reported trajectory samples. These checks support the written proofs; they do not replace their uniform arguments. I also checked the cycle census's height cutoff: neither sign tested had an unresolved cutoff exit for the specified starts below $10^4$.

The main text is sufficiently clear for readers in the field. Definitions, theorem statements, proof strategy, scope, and evidence are available in the manuscript itself. The following improvements are minor and do not affect acceptance:

- Correct the reproduction instructions or rename `fractions.py`. Under the documented ordinary invocation, that file shadows the standard-library `fractions` module, so both it and `polygon.py` fail with a circular-import error. Isolated mode successfully runs the unchanged programs; document this or remove the naming collision.
- Align the description of `orbits.py` with its actual check. Its printed zero “identity defect” sums the pointwise doubling identity, rather than explicitly checking the endpoint-and-$\delta_i$ identity displayed in Section 6. Either describe it accordingly or add that direct comparison. Also make the absence of unresolved height-cutoff exits an explicit assertion in the cycle census.
- Simplify the metadata abstract and render its mathematics with LaTeX delimiters. It is informative but densely lists results before explaining their common insight. A small diagram of the polygons for representative lags would also help readers understand the two facets; retain the exact vertex formulas.

Acceptance is for these structural digit-statistic results. The selected Collatz problem remains unsolved by this paper.
