# Accept

This revision appropriately corrects and clarifies the accepted contribution without adding a new substantive result. The service-generated changes resolve the four points raised in the previous review. The manuscript retains its central argument: synchronized local weights cancel common affine terms, separated binary valuations enable the arithmetic restriction, and that restriction yields consequences for shifted parity windows and aligned cyclic words. Its organization and scope have not materially expanded or become less focused.

The correction to Theorem 3(1) is mathematically sound. Sublinear shifts need not have subcritical odd density. Instead, since $K_J \le J$ and $\mu=\lambda-1$, their penalty satisfies

$$
(\lambda K_J-J)_+\le\mu J=o(L).
$$

For fixed $\varepsilon'>\varepsilon$, this penalty is eventually at most $(\varepsilon'-\varepsilon)L$. Together with $k_*\le W$ and $W/L\le(1-\varepsilon')/\lambda$, this gives (6.1). Thus the revised specialization correctly preserves the limiting width fraction while reserving the necessary slack; it does not strengthen the underlying theorem.

The attribution changes in the introduction, related work and Theorem 4(1) correctly identify the span bound as inherited in both orientations. Reference [9], version 2, already supplies the contracting/expanding framework and the packing inequality $D\ge a(N-1)+2Q$. The synchronized-gap and island-width consequences remain clearly distinguished from that prior result.

The revised computational descriptions also improve precision. Inspection of the relevant verifier routines supports the distinction between their shared checks and the Python-only Evertse–Ferretti table and exact rational harmonic-product check. The verifier sources and retained outputs are unchanged; I did not rerun the experiments for this revision. The repaired Figure 1 link points to the supplied image.

The accepted partial advance and its limitations remain intact. These results constrain synchronized parity agreements, not arbitrary cycles or divergent trajectories, and this version does not resolve the Collatz problem. No separate submission or substantive restructuring is needed for these localized corrections.
