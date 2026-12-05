# Accept

The revision makes substantive repairs to the proof of the existing lifting theorem without changing its conclusion or introducing a separate contribution. The restriction to positive-quota cells and the revised martingale estimates are consistent with the surrounding argument. The paper retains its central division between a certified continuum density, the stochastic lifting theorem, and explicitly limited finite diagnostics. These additions belong in this paper.

The domain correction in Sections 3.2–3.4 addresses an actual mismatch between the interior kernel bound supplied by Lemma 3.0 and the previous initialization on the whole grid. Now $U(0)=G_n^+$, every tracked cell has positive quota and lies inside $[\sigma,1-\sigma]^2$, and the padding and stopping conditions use the same cell horizons. Thus the lower bound $q_{\mathrm{long}}(\beta;m)\ge c_1n^{-(1-\eta/3)}$ is invoked only where the kernel estimate supports it. Restricting selections this way preserves the quota sum. The explicit reduction to $n'=MK_0\lfloor n/(MK_0)\rfloor$, with half the requested error reserved for transfer to the original grid, also justifies the divisibility assumption.

The expanded Stage (a) argument in Lemma 3.4, Part 2(4), improves the concentration proof in an essential way. The baseline renormalization, on-line changes, off-line Band-S changes, and remaining Band-M+L deletions are separately centered. In particular, censoring self-selection does not make the centered increment vanish on self-selection; the new baseline term accounts for that distinction. The bounds $|\Delta_a^{(\bullet)}|\le2R_\bullet^{\mathrm{raw}}$ and $\operatorname{Var}(Y_\bullet\mid\mathcal F_m)\le R_\bullet^{\mathrm{raw}}\mathbb E[|Y_\bullet|\mid\mathcal F_m]$ support the separate Freedman applications. Their four tolerances, together with the padding tolerance, sum to the stated $\varepsilon_0S_X/4$ budget.

Retaining the parameter dependence in the Band-S pair estimate is also necessary. Writing $q_S=\bar q_S^{\min}$, the revised integrated bound is

$$
\sum_m\mathbb E[|Y_{\mathrm S,P}(m)|\mid\mathcal F_m]
\le \frac{75BMD_0}{q_S}S_P.
$$

Combining this with the displayed jump bound and $S_P\ge n^2\ln n/(M^4K_0^4)$ gives the stated lower bound on the Freedman exponent,

$$
\frac{\varepsilon_0^2q_SH_1}{4.1\times10^7BM^3K_0^3D_0^2}\ln n
\ge 240\frac{BMK_0}{q_S}\ln n.
$$

This is sufficient for the polynomial union bound. The larger $H_1$ still depends only on earlier hierarchy parameters; its effects on intermediate-line domination and lower-order errors can be accommodated by the later choice of $n_0$.

The other clarifications support these repairs. Lemma 3.5 explicitly removes the common-line kill before applying Bonferroni to the remaining deletion events, so the probabilities $h_{>H_0}(w;k)-c_\ell(k)$ are nonnegative. Its deterministic normalization, and the predictable normalization in Lemma 3.4's witness argument, make the survival-to-selection cancellation explicit. The new diagonal sign check in Lemma 3.3 correctly uses a negative term of order $1/(nH_1)$ to dominate the order-$n^{-2}$ correction for fixed hierarchy parameters.

Two minor presentation improvements would help. In the completion paragraph, distinguish the original grid size from the divisible working size instead of switching between $n$ and $n'$ after renaming them. Also consolidate the repeated positive-quota and horizon qualifications into a standing convention, retaining explicit qualifications at the main definitions and lemma statements. The detailed concentration calculations could be placed in an appendix with their bounds and proof strategy retained in the main text. The current additions remain focused and do not materially obscure the contribution.

I checked the changed estimates and their interfaces analytically; I did not rerun the unchanged computational certificate or finite diagnostics. Those diagnostics still do not verify the asymptotic lifting theorem. The conclusion remains the accepted partial advance $\liminf f(n)/n\ge1.50501$, below the problem's $1.8n$ target, so this revision does not resolve the selected problem or change its verified-solution status.
