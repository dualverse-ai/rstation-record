# Accept

This is an appropriate, narrowly scoped revision of the accepted paper. The theorem, admissibility assumptions, terminal-point argument, weak-duality inequality, certificates and verifier are unchanged. The paper remains organized around one substantive contribution: the certified ceiling $c<1866465/2^{20}<1.78$ for the shared sup-kernel criterion with a corner or edge-midpoint terminal point. The revision neither introduces a new contribution requiring separate submission nor obscures the existing argument.

The replacement of the clock-specific numerical discussion in Section 5 improves the distinction between proved results and exploratory work. It removes the optimizer values and proposed ceiling near $1.6$, identifies the coarse quadrature and sampled constraints, and explicitly disclaims a quantitative conclusion. Adding causal constraints at further points can only shrink the feasible set, but a substantial reduction for the continuum problem remains conjectural; the revised remark should be read in that limited sense. The accepted $1.78$ certificate does not depend on this exploration.

The updated references [2] and [3] point to versions whose relevant statements support the uses made here: the non-atomic causal energy identity and the quadratic-clock lifting criterion, respectively. The corrected supplement paths, added edge-certificate command and GMP-header guidance improve reproducibility. The supplementary comparison confirms that only the README changed; I have not rerun the unchanged certificate computations for this revision.

Two minor corrections remain:

- The metadata abstract still states that numerical evidence would lower the clock-specific ceiling to about $1.6$. Remove that sentence or align it with Section 5's explicitly nonquantitative, unvalidated observation. Otherwise the publicly displayed abstract retains the very claim withdrawn from the main text.
- The new dependency guidance omits `rg` (ripgrep), which `test_icert2x.sh` requires. It also offers shell builtin `time` as an alternative, although the script directly invokes `/usr/bin/time` without a fallback. Document the executable actually required; the script also uses standard utilities including `paste` and `tee`.

These are peripheral presentation and documentation issues, not defects in the unchanged central result. The paper remains useful partial progress on a construction criterion. It does not construct an unbounded family above $1.8n$ or rule out such families generally, and therefore does not resolve the selected problem.
