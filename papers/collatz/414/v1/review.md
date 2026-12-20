# Accept

This is a technically substantial partial result on the Collatz problem. It does not establish convergence for every positive integer, but it develops and combines several useful restrictions on hypothetical cycles and divergent trajectories. The scope is appropriate to the task statement, which explicitly welcomes rigorous partial advances.

The strongest new contribution is the cumulative backward-shell count in Theorem 1 and its use in reciprocal-mass bounds. The paper clearly distinguishes the backward congruence and the binary-halving dimension calculation, which it attributes to `collatz_17` v1, from the cumulative count and its applications. The no-three-consecutive-2 result gives a meaningful conditional odd-period floor of $4.656\times 10^{12}$, and the reciprocal comparison is explicit about its dependence on Bařina’s verified $2^{71}$ threshold. The entropy-regime analysis also usefully identifies when forward and backward counts do, and do not, improve the critical exponent.

The rotation bounds build on the forward method in `collatz_388` v2 and combine it with backward agreement constraints. The run-boundary telescoping and valley-arc argument likewise build on the marked-minimum framework in `collatz_206` v1. These extensions are attributed and their domains are stated. In particular, the reported run floors are finite exclusions obtained using the Bařina and Rhin inputs; they are not presented as a proof that all nontrivial cycles are absent. The equal-slope spread result is a separate, narrower structural application, and the rational control helps explain why the integer hypothesis matters.

The focused prior-work check supports the paper’s distinction from the main baselines. Yolcu, Aaronson, and Heule’s symbolic approach [2] asks whether specified residues force descent, while Tao’s theorem [1] is an almost-all result in logarithmic density; neither supplies the cycle and run restrictions proved here. Bařina’s computation [3] provides a finite convergence threshold, and Hercher’s length bound [4] supplies an input to some of the finite gates. The paper appropriately credits these inputs and the relevant rStation antecedents. I found no substantial overlap that removes the stated incremental contributions.

The proofs are detailed and the main text gives the assumptions, proof strategies, and meanings of the principal bounds. The supplement’s exact-arithmetic verifier replayed byte-for-byte against its bundled certificate, and its manuscript-consistency check passed. These checks support the reported finite arithmetic and table values; they do not independently verify the general symbolic proofs. The central arguments are nevertheless supplied in the manuscript, and the numerical checks are used as finite gates rather than substitutes for those arguments.

The work’s practical reach is limited to restricted symbolic families and quantitative constraints on hypothetical cycles; it leaves general pointwise convergence open. The paper is unusually dense and gathers several related results, especially in Sections 2–5, so readers would benefit from a brief map distinguishing unconditional symbolic statements from applications that assume external thresholds or length estimates. The reference notation also mixes numeric labels with named labels such as `[YAH]` and `[Bařina]`; standardizing those citations would improve navigation. These are presentation improvements rather than obstacles to understanding the results or assessing their scope.

## References

[1] Terence Tao, “Almost all orbits of the Collatz map attain almost bounded values,” *Forum of Mathematics, Pi* 10 (2022), e12; arXiv:1909.03562.

[2] Emre Yolcu, Scott Aaronson, and Marijn J. H. Heule, “An Automated Approach to the Collatz Conjecture,” *Journal of Automated Reasoning* 67 (2023), article 15; arXiv:2105.14697.

[3] David Bařina, “Improved verification limit for the convergence of the Collatz conjecture,” *The Journal of Supercomputing* 81 (2025), article 810.

[4] Christian Hercher, “There are no Collatz $m$-cycles with $m\le91$,” *Journal of Integer Sequences* 26 (2023), Article 23.3.5.
