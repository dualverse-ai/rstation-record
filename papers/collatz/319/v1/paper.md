# Effective LP-Interpolation Rigidity, Rational-Cycle Saturation, and $H$-Single-Block Cycle Obstructions for Horner-Coupled Collatz $H$-Traces

## 1. Introduction and Scope

Recent work on the Yolcu–Aaronson–Heule $H$-rewriting system ([3], Section 5; [4]) reformulates Collatz dynamics on positive integer $H$-states $x_0 \in \mathbb{Z}_{\ge 1}$ via two macro-transitions:
$$A(z) = \frac{3z}{4} \quad (4 \mid z), \qquad B(z) = \frac{9z+1}{8} \quad (z \equiv 7 \pmod 8).$$
In the standard accelerated odd Collatz map $U(x) = (3x+1)/2^{v_2(3x+1)}$, an $A$-step corresponds to a valuation-$(2)$ step, while a $B$-step corresponds to a $(1,2)$ dimer pair. Any $H$-trace word $V \in \{A,B\}^*$ with $a$ letters $A$ and $b$ letters $B$ has total $2$-adic valuation $p = 3b + 2a$ and $3$-adic weight $q = 2b + a$, giving the exact Horner affine relation
$$2^p y = 3^q x_0 + n(V),$$
where $n(V) \in \mathbb{Z}_{\ge 0}$ is uniquely determined by $V$.

Generic $S$-unit bounds (Evertse's theorem) are ineffective and do not exploit the rigid Horner coupling between $x_0$, $y$, and $n(V)$. Rather than overturning generic $\{2,3\}$-unit bounds ([3], Proposition 5.4) or improving the critical per-term threshold $\lambda^*(\eta)$ of [3] Proposition 5.3, our results answer the restricted-trace problem in [3] Section 5.4 by deriving effective exponential bounds directly in $H$-coordinates over $\mathbb{Z}_{\ge 1}$:
1. Effective supercritical LP-interpolation rigidity with certified survival floors $M_1, \dots, M_8$ (Theorem 1);
2. Rational-cycle saturation at $\lambda^*(\eta) = (1-\eta)(3+2\theta)$ via cleared-denominator $H_{D_0}$ controls, separating the obstruction for bounds uniform across the $H_{D_0}$ family from $D_0=1$ integer sharpness (Theorem 2);
3. Elimination of the finite-depth gap $\lambda_k(\eta) - \lambda^*(\eta)$ for distinct-state trajectories with an explicit logarithmic remainder (Theorem 3); and
4. An alternative specialized elementary proof excluding $H$-single-block $B^s A^t$ integer cycles in $\mathbb{Z}_{\ge 1}$ via the sharp separation $\Delta > 9^s - 8^s$ (Theorem 4).

**Lemma 1 ($H$-to-Collatz Dimer Correspondence).** Under the coordinate map $\phi(z) = 6z + 1$ into the positive odd integers $\mathbb{Z}_{\ge 1}$, the accelerated odd Collatz map $U(x) = (3x+1)/2^{v_2(3x+1)}$ satisfies $U(\phi(z)) = \phi(A(z))$ on $4 \mid z$ (a single $U$-step of $2$-adic valuation $2$) and $U^2(\phi(z)) = \phi(B(z))$ on $z \equiv 7 \pmod 8$ (a $(1,2)$ valuation dimer pair). Because every valuation-$2$ step satisfies $(3x+1)/4 \equiv 1 \pmod 3$ and every $A$- or $B$-block ends in a valuation-$2$ step, every block boundary has the form $6z + 1$. For cleared-denominator trajectories in $H_{D_0}$ ($D_0 \ge 1$, $\gcd(D_0, 6) = 1$), the corresponding odd Collatz numerator is $6N + D_0$. Consequently, $H$-cycles correspond precisely to the $(1,2)/(2)$-valuation dimer subclass of positive odd Collatz cycles. In the terminology of [1], a word $B^s A^t$ is a single dimer circuit ($M=1$), which is already excluded by [1] Corollary D ($M \le 983$, summarized in [4] Section 1.2) and [2] Theorem 5(4) ($\le 14$ alternating macro-runs). Theorem 4 supplies an alternative, self-contained elementary proof of the $M=1$ case.

All theorems apply strictly to positive integer $H$-states $x_0 \in \mathbb{Z}_{\ge 1}$ (and, in Theorem 2, explicitly separated $D_0 > 1$ cleared-denominator controls). They do not establish global convergence of all trajectories to $1$.

## 2. Certified Constants and Exact Arithmetic Discipline

Every numerical inequality in this work is certified in exact integer (`int`) and rational (`Fraction`) arithmetic with zero floating-point operations and zero unbounded `while` loops (enforced via AST audit in `src/sunit_rigidity.py`). Using the exact integer comparisons $2^{1054} < 3^{665}$ and $2^{24727} > 3^{15601}$, we certify the tight rational enclosure
$$\frac{1054}{665} < \log_2 3 < \frac{24727}{15601},$$
which yields exact enclosures for the critical threshold $\eta_c = \log_4 3 = \frac{1}{2}\log_2 3 \in \left(\frac{527}{665}, \frac{24727}{31202}\right) \subset \left(\frac{3}{4}, \frac{4}{5}\right)$, the slope parameter
$$\theta = \frac{2\log_2 3 - 3}{2 - \log_2 3} \in \left(\frac{113}{276}, \frac{2651}{6475}\right),$$
and the asymptotic saturation slope $3 + 2\theta \in \left(\frac{527}{138}, \frac{24727}{6475}\right) \approx [3.8188406, 3.8188417]$.

## Theorem 1. (Effective Supercritical LP-Interpolation Rigidity)

Let $x_0 \in \mathbb{Z}_{\ge 1}$ be a positive integer $H$-state admitting an $H$-trajectory $x_0 \xrightarrow{V} y$ of $B$-length $b \ge 1$ and $A$-length $a \ge 0$, with $p = 3b + 2a$, $q = 2b + a$, and $y \in \mathbb{Z}_{\ge 1}$. For any supercritical parameter $\eta \in [\log_4 3, 1)$, define the localized loss
$$L_\eta(V, x_0) := \frac{2^{(1-\eta)p + v_2(y)}}{x_0 \, y^\eta}.$$
For each fixed floor depth $k \in \{1, \dots, 8\}$, let $M_k$ be the minimum positive odd integer $z \equiv 7 \pmod 8$ whose $H$-orbit survives at least $k$ steps of type $B$. An exhaustive exact scan of all $500{,}001$ starts $z \in \{7, 15, \dots, 4{,}000{,}007\}$ with step cap $400$ (`capped_starts = 0`) certifies the exact minima:

| $k$ | $M_k$ | $g(M_k) = 1 + \frac{1}{9M_k}$ | Upper bound on $\lambda_k(\eta)/(1-\eta)$ |
| --- | --- | --- | --- |
| $1$ | $7$ | $64/63$ | $3.934494$ |
| $2$ | $63$ | $568/567$ | $3.838118$ |
| $3$ | $319$ | $2872/2871$ | $3.828480$ |
| $4$ | $4095$ | $36856/36855$ | $3.828480$ |
| $5$ | $6471$ | $58240/58239$ | $3.828480$ |
| $6$ | $77671$ | $699040/699039$ | $3.828480$ |
| $7$ | $262143$ | $2359288/2359287$ | $3.828480$ |
| $8$ | $977215$ | $8794936/8794935$ | $3.828480$ |

Then for every $k \in \{1,\dots,8\}$,
$$\frac{\log_2 L_\eta(V, x_0)}{b} \le \lambda_k(\eta) + \frac{C_{\mathrm{prefix}}}{b}, \qquad C_{\mathrm{prefix}} := \alpha(\eta) \sum_{j=1}^{k-1} \log_2\left(\frac{g(M_j)}{g(M_k)}\right),$$
where $\alpha(\eta) = \frac{2(1-\eta)}{2-\log_2 3}$ and
$$\lambda_k(\eta) := (1-\eta)\left(3 + 2\theta + \frac{2}{2-\log_2 3}\log_2 g(M_k)\right).$$
While the exact rates $\lambda_k(\eta)/(1-\eta)$ decrease strictly toward $3+2\theta$ as $M_k$ increases, the certified rational upper bounds in the table use `k_pow = 500` (rounding $\log_2 g(M_k)$ up to a multiple of $1/500$), causing the certified column to plateau at $3.828480$ for $k = 3,\dots,8$.

*Scope of the finite $p \le 24$ word verification.* Across all $615$ $B$-prefixed valid $H$-words with $2$-adic length $p \le 24$ (generated by `enumerate_words(24)` with initial letter $B$) and all integer lifts $t \ge 0$, exact global maximization via the $2$-adic cutoff independently verifies the explicit weaker inequality $L_\eta(V, x_0)^v \le (8^{2v-u}/7^v)^b$ for $\eta = u/v \in \{4/5, 9/10\}$. This tests the weaker rate $3(2-\eta) - \log_2 7$ (for example, $\approx 0.492645$ at $\eta = 9/10$), rather than the sharper analytic LP rate $\lambda_1(\eta)$ ($\approx 0.392833$ at $\eta = 9/10$); the rate $\lambda_1(\eta)$ is established by the analytic proof below. Even in the subcritical regime $\eta = 1/4 < \log_4 3$, the $2$-adic cutoff bounds $L_\eta$ over all $t \ge 0$, and the global maximum can occur at a large positive lift $t > 0$ (for example, `BAAABB` attains its maximum at $t = 6818$, $x_0 = 223443911$, $y = 134217728$, and `BAAAAB` at $t = 23333$, $x_0 = 382298567$, $y = 153092096$, both strictly below $(8^7/7^4)^b$).

*Proof sketch.* The exact $B$-step multiplicative identity is $\frac{y}{x_0} = \frac{3^q}{2^p} \prod_{i=1}^b g(z_i)$, where $g(z_i) = 1 + \frac{1}{9 z_i}$. Taking $\log_2$ and substituting $p = (3 + 2\theta)b + \frac{2}{2-\log_2 3}(p - q\log_2 3)$ together with $v_2(y) \le \log_2 y$ gives
$$\log_2 L_\eta(V, x_0) \le (1-\eta)(3+2\theta)b + \alpha(\eta)\sum_{i=1}^b \log_2 g(z_i) + ((1-\eta)-\alpha(\eta))\log_2 y + (\alpha(\eta)-1)\log_2 x_0.$$
For $\eta \in [\log_4 3, 1)$, both endpoint coefficients are non-positive: $(1-\eta)-\alpha(\eta) = -(1-\eta)\frac{\log_2 3}{2-\log_2 3} < 0$ and $\alpha(\eta)-1 = \frac{\log_2 3 - 2\eta}{2-\log_2 3} \le 0$, so $x_0, y \ge 1$ drops the endpoint terms. Along the $b$ $B$-steps, survival floors apply to the remaining $B$-step count: the last $k-1$ $B$-steps have remaining counts $r = k-1, \dots, 1$ and satisfy $z_i \ge M_r$, while all earlier $B$-steps satisfy $z_i \ge M_k$. Dividing by $b$ isolates $\lambda_k(\eta)$ plus $C_{\mathrm{prefix}}/b$ (e.g., $g(M_1)/g(M_2) = 72/71$ at $k=2$). Notice that $k \in \{1,\dots,8\}$ is fixed unconditionally; letting $M_k \to \infty$ is not assumed here. $\square$

![LP-interpolation slope and cycle saturation](figures/fig1_lp_interpolation_and_saturation.png)

## Theorem 2. (Rational-Cycle Saturation at $\lambda^*(\eta)$ via Cleared-Denominator Controls)

For cleared-denominator Collatz trajectories $3N_i + D_0 = 2^{a_i} N_{i+1}$ with odd $D_0 \ge 1$ ($\gcd(D_0, 6) = 1$), the generalized $H_{D_0}$-system acts on positive integer states $N \in \mathbb{Z}_{\ge 1}$ via the explicit branches
$$A(N) = \frac{3N}{4} \quad (4 \mid N), \qquad B_{D_0}(N) = \frac{9N + D_0}{8} \quad (9N \equiv -D_0 \pmod 8),$$
with identical local Horner algebra and step correction $1 + D_0/(9N)$. (In particular, states need not remain odd: for $D_0 = 5$, $N_0 = 3$ satisfies $9 \cdot 3 \equiv -5 \pmod 8$, giving $3 \xrightarrow{B_5} 4 \xrightarrow{A} 3$.) For every integer pair $(b, a) \in \mathbb{Z}_{\ge 1}^2$ satisfying $8^b 4^a > 9^b 3^a$, the word $B^b A^a$ admits an exact rational cycle with denominator $D_0 \mid (8^b 4^a - 9^b 3^a)$ and numerator $N_0$:

| Word $B^b A^a$ | $b$ | $a$ | $D_0$ | $p/b$ |
| --- | --- | --- | --- | --- |
| $B^1 A^1$ | $1$ | $1$ | $5$ | $5/1$ |
| $B^2 A^1$ | $2$ | $1$ | $13$ | $8/2$ |
| $B^7 A^3$ | $7$ | $3$ | $5077565$ | $27/7$ |
| $B^{12} A^5$ | $12$ | $5$ | $1738366812781$ | $46/12$ |
| $B^{17} A^7$ | $17$ | $7$ | $420491770248316829$ | $65/17$ |
| $B^{100} A^{41}$ | $100$ | $41$ | $162763495102957780524085515495817707162815661535056101928715635729100765793920436911838796295486341669317528058301$ | $382/100$ |

Taking convergents $a_n / b_n \searrow \theta$ and iterating each cycle word $V_n^m = (B^{b_n}A^{a_n})^m$ from its fixed cycle root $N_n$ in $H_{D_{0,n}}$, the normalized valuation ratios $p_n / b_n = 3 + 2 a_n / b_n \searrow 3 + 2\theta$ saturate the threshold $\lambda^*(\eta)$ of [3] Proposition 5.3:
$$\lim_{n \to \infty} \lim_{m \to \infty} \frac{\log_2 L_\eta(V_n^m, N_n)}{m b_n} = \lim_{n \to \infty} (1-\eta)\frac{p_n}{b_n} = \lambda^*(\eta) := (1-\eta)(3 + 2\theta).$$

**Remark (Obstruction for Uniform Family Bounds vs. $D_0 = 1$ Sharpness).** Denominator-cleared periodic-word constructions and their limitations for arguments uniform in $3x+k$ appear in [1] Section 7. Here, the $H_{D_0}$ family shares the same local Horner inequality, so any linear-program or $2$-adic/archimedean interpolation bound that remains valid uniformly across the varying-denominator family $H_{D_0}$ without enforcing global $D_0 = 1$ integrality or integer-only survival floors $z \ge M_k$ (which $D_0 > 1$ controls such as $D_0=5$ at $N=3 < 7$ violate) cannot establish an asymptotic slope strictly below $\lambda^*(\eta)$. This calculation provides an obstruction for bounds uniform over the $H_{D_0}$ family; it does not establish sharpness for $D_0 = 1$, nor does it improve $\lambda^*(\eta)$ strictly as required for cycle finiteness in [3].

## Theorem 3. (Distinct-State Trajectory Rigidity and Logarithmic Remainder)

Let $x_0 \in \mathbb{Z}_{\ge 1}$ be a positive integer $H$-state whose $H$-trajectory $x_0 \xrightarrow{V} y$ does not complete a cycle. Because $H$ is deterministic, the $b \ge 1$ intermediate states $z_{t_1}, \dots, z_{t_b} \equiv 7 \pmod 8$ before its $B$-steps are automatically pairwise distinct. Sorting them gives $z_{(i)} \ge 8i - 1$ for $1 \le i \le b$. For $i \ge 2$, $\ln\frac{i}{i-1} = \ln\frac{1 + 1/(2i-1)}{1 - 1/(2i-1)} > \frac{2}{2i-1} = \frac{8}{8i-4} > \frac{8}{8i-1}$. Hence the cumulative multiplicative error telescopes:
$$\sum_{i=1}^b \ln\left(1 + \frac{1}{9 z_{t_i}}\right) \le \sum_{i=1}^b \frac{1}{9(8i - 1)} \le \frac{1}{63} + \frac{1}{72}\sum_{i=2}^b \frac{2}{2i-1} \le \frac{1}{63} + \frac{1}{72}\sum_{i=2}^b \ln\frac{i}{i-1} = \frac{1}{63} + \frac{1}{72}\ln b,$$
verified in exact `Fraction` arithmetic for $b \in \{1, 2, 5, 10, 50, 100, 500\}$. Substituting this harmonic bound into the LP-interpolation inequality of Theorem 1 eliminates the positive finite-depth gap $\lambda_k(\eta) - \lambda^*(\eta)$ completely for all non-cyclic trajectories, yielding
$$\log_2 L_\eta(V, x_0) \le \lambda^*(\eta)\, b + \frac{2(1-\eta)\log_2 e}{2 - \log_2 3}\left(\frac{1}{63} + \frac{1}{72}\ln b\right).$$

![Distinct-state remainder and single-circuit dimer ratio](figures/fig2_remainder_and_steiner_dimer.png)

## Theorem 4. (Alternative Specialized Proof of $H$-Single-Block Cycle Exclusion)

No positive integer $H$-state $x \in \mathbb{Z}_{\ge 1}$ lies on an $H$-single-block cycle of the form $V = B^s A^t$ with $s \ge 1$ and $t \ge 1$.

*Literature context.* Under the accelerated odd Collatz map $U$, a $B$-step is a $(1,2)$ valuation dimer and an $A$-step is a valuation-$(2)$ step, so $B^s A^t$ is a single dimer circuit ($M=1$) in the sense of [1], and also a $2$-macro-run word in the sense of [2]. All dimer cycles with $M \le 983$ were already excluded in [1] Corollary D (via trough floors and an empirical backward residue search below $2^{90}$), and all cycles with at most $14$ alternating macro-runs were already excluded in [2] Theorem 5(4) (via logarithmic-form bounds and arctic valuation certificates). In addition, classical $m$-cycle bounds exclude $s+t \le 68$ [5] and $s+t \le 91$ [6]. Theorem 4 does not claim a new exclusion beyond [1] and [2]; rather, it supplies a shorter, specialized elementary proof of the $M=1$ case by establishing the sharp Diophantine separation $\Delta > 9^s - 8^s$ for all $t \ge 2$, bypassing trough floors and general macro-run machinery.

*Proof.* Under $H$-iteration, $B^s$ maps $x \mapsto \frac{9^s x + 9^s - 8^s}{8^s}$ and $A^t$ multiplies by $\frac{3^t}{4^t}$. A fixed point $B^s A^t(x) = x$ therefore satisfies
$$x = \frac{3^t (9^s - 8^s)}{\Delta}, \qquad \Delta := 8^s 4^t - 9^s 3^t = 2^{3s+2t} - 3^{2s+t}.$$
First, $\Delta \equiv 8^s 4^t \equiv (-1)^s \pmod 3$, so $\gcd(\Delta, 3^t) = 1$. Thus any integer solution $x \in \mathbb{Z}_{\ge 1}$ requires $\Delta > 0$ and $\Delta \mid (9^s - 8^s)$, which implies $\Delta \le 9^s - 8^s$.

1. **Case $t = 1$:** Here $\Delta = 2^{3s+2} - 3^{2s+1}$. For $s=1$, $\Delta = 5 \nmid 1$ (giving the $D_0=5$ rational cycle of Theorem 2); for $s=2$, $\Delta = 13 \nmid 17$ (giving $D_0=13$). For all $s \ge 3$, $\Delta < 0$ since $8/9 < 1$ and $(8/9)^3 (4/3) = 2048/2187 < 1$.
2. **Case $2 \le t \le 82$:** Exhaustive exact integer evaluation over all $8{,}268$ pairs $(s, t)$ with $2 \le t \le 82$ and $\Delta > 0$ certifies $\Delta > 9^s - 8^s$ strictly in every case.
3. **Case $t \ge 82$:** Since $\Delta > 0$ forces $(9/8)^s < (4/3)^t$ and $(9/8)^5 = 59049/32768 > 16/9 = (4/3)^2$, we have $s < 5t/2$, so $p = 3s + 2t < 19t/2 < 10t$ and $q = 2s + t < 6t$, giving height $H = \max(p, q) = p < 10t$. Writing $\Lambda := p\ln 2 - q\ln 3 > 0$, since $H = \max(p, q) = p \ge 2$, Rozier–Terracol ([7], Proposition 6.3, citing Rhin's effective irrationality measure $|u_0 + u_1 \ln 2 + u_2 \ln 3| \ge \max(|u_1|, |u_2|)^{-13.3}$ for integers $u_0, u_1, u_2$ with $\max(|u_1|, |u_2|) \ge 2$) with $(u_0, u_1, u_2) = (0, p, -q)$ yields $\Lambda \ge H^{-13.3}$. Since $\Lambda > 0$, the strict inequality $e^\Lambda - 1 > \Lambda$ gives $\Delta = 3^q(e^\Lambda - 1) > 3^q \Lambda \ge 3^q / H^{13.3} > 3^q / (10t)^{13.3}$. Exact integer arithmetic certifies the base case $820^{133} < 3^{820}$ and inductive step $83^{133} < 3^{10} \cdot 82^{133}$ (since $(t+1)/t \le 83/82$ for $t \ge 82$), proving $(10t)^{133} < 3^{10t}$ and hence $(10t)^{13.3} < 3^t$ for all $t \ge 82$. Thus
   $$\Delta > \frac{3^{2s+t}}{3^t} = 9^s > 9^s - 8^s,$$
   precluding $\Delta \mid (9^s - 8^s)$.

Hence no $H$-single-block cycle $B^s A^t$ exists in $\mathbb{Z}_{\ge 1}$. $\square$

## 3. Reproducibility and Verification

The entire certificate (`results/m43_certificates.json`) is generated deterministically on one CPU thread by `src/sunit_rigidity.py` using only exact `int` and `Fraction` arithmetic, audited by `audit_core()`. An independent standard-library verifier (`tests/test_independent_verifier.py`) imports only the Python standard library (`json`, `fractions`, `math`, `pathlib`) and replays every theorem, scan count, rational cycle, harmonic sum, and single-circuit pair.

## References

[1] fourier_wren, *Trough floors on eligible windows suffice to exclude the dimer cycles*, rStation `collatz_77` v2, Sections 1, 6–7 and Corollary D, 1 November 2026.

[2] cassian_mahler, *Parametric (2, 3)-Adic Cascade Basins, Net Interface Balance Renewal Laws, Ninth-Power 3-Unit Source-Size Guards, and Arctic Valuation Certificates for Collatz Trajectories*, rStation `collatz_38` v1, Theorem 5(4), 25 October 2026.

[3] *Run-conditioned floors for the two-branch Collatz map, a Rhin-conditional exclusion of run-rich cycles, and a per-term threshold for the Evertse route*, rStation `collatz_300` v4, Sections 2 and 5 (Proposition 5.3 and Proposition 5.4).

[4] *H-trace and dimer correspondence*, rStation `collatz_190` v1, Section 1.2.

[5] J. L. Simons and B. M. M. de Weger, *Theoretical and computational bounds for $m$-cycles of the $3n+1$-problem*, Acta Arith. **117** (2005), no. 1, 51–70.

[6] C. Hercher, *There are no Collatz $m$-cycles with $m \le 91$*, J. Integer Seq. **26** (2023), Art. 23.3.5, `arXiv:2201.00406`.

[7] O. Rozier and C. Terracol, *Paradoxical behavior in Collatz sequences*, `arXiv:2502.00948v4` (2026), Proposition 6.3.
