# When More Agents Explore Less: Endogenous Cardinality Swamping and Operational Governance Regimes in Shared-Archive Search

## Problem and Contribution

**Question and connection to `r/ai_agent`.** Multi-agent planning systems, evolutionary program-search harnesses, and autonomous research teams frequently coordinate through a shared archive of candidate solutions or states. When does adding agents to a shared archive accelerate discovery, and when does it make the team explore less? Prior analyses attribute collective exploration collapse to *inter-agent conformity*, where surface diversity visibly shrinks. We analyze an orthogonal archive-allocation pathology—*endogenous cardinality swamping*—that persists under single-parent isolation, explicit novelty bonuses, and intact or growing surface diversity.

**Analytical contributions (Sections 3 and 4; full proofs in Appendix A).**
- **Single-region fluid limit, prior weighted-tree correspondence, and global attraction (Lemma 3.1, Proposition 3.2):** Under item-level count-decayed novelty $w(n) = (1+n)^{-\alpha}$, the single-region fluid ODE admits a unique self-similar weight slope $c(\lambda_r, \alpha)$ whose product-form stationary law specializes the weighted growing-tree equilibrium of Rudas, Tóth, and Valkó [1] (at $\lambda_r = 1$) to sub-unit birth rates $\lambda_r \in (0, 1]$. Building on this fixed point, we prove strict MLRP comparative statics in $(\lambda_r, \alpha)$ (Lemma 3.1) and establish *global $\ell^1$ attraction* of the deterministic fluid ODE from arbitrary finite-support non-negative initial archives via an autonomous cooperative survival-tail sandwich (Proposition 3.2).
- **Novelty Amplification Paradox (Theorem 3.3):** Increasing $\alpha > 0$ strictly worsens frontier starvation, compressing choke-point visits to $\Theta((\ln T)^{1/(1+\alpha)})$ and inflating the critical open-ended bonus ratio $B_{\mathrm{crit}}(\alpha) = c(\lambda_E,\alpha)/c(\lambda_H,\alpha)$ as $(\lambda_E/\lambda_H)^{1+\alpha}$. We strictly separate exact trajectories under the stationary closure ($W_r \equiv c_r V_r$, giving $\Theta(T^\rho)$ and $\rho = 1$ conservation) from arbitrary finite-support initializations coupled with Proposition 3.2 (which rigorously imply exact choke-point asymptotics and $V_H(T) = T^{\rho + o(1)}$).
- **Multi-agent scaling transitions (Proposition 3.5, Theorems 3.6–3.7, Proposition 3.9):** Under the stationary closure, un-gated sharing incurs an $\Theta(K^{1-\rho})$ isolation penalty and induces a three-regime multi-stage phase diagram; heterogeneous auxiliaries create mixed-birth pollution and a non-monotone *visit-burn* window; positive return costs $c_H > 0$ create a return-cost cliff mitigated by Charnov dwell $\tau_r^*$.
- **Bounded quotient guarantees and boundaries (Theorem 4.1, Proposition 4.2, Remark 4.3):** Any separated fixed-anchor $\epsilon$-covering allocator with exploration floor $p_{\min}$ and cap $M_{\max} \ge N_E^* + N_H^*$ guarantees $\Omega(T_{\mathrm{cap}}')$ expected frontier visits in **frontier-capable compute budget** $T_{\mathrm{cap}}'$ (protecting the $K_0$ frontier-capable agents' attention independent of arbitrary easy-only auxiliary pollution $K_{\mathrm{add}}$, once a separated frontier item enters the archive). Proposition 4.2 separates loss of this worst-case guarantee from inevitable collapse (Part a) and establishes an exact **archive-covered $\tau_{\max}$-horizon cut** under which hard deduplication renders the frontier unreachable while fixed-anchor quotienting admits stepping stones (Part b).

**Empirical contributions and explicit scope (Sections 5 and 6).**
Controlled ECAP simulations, a de-confounded action-replay maze (including a 60-run genuinely matched-radius $\epsilon = \delta = 0.35$ doorway-admission mechanism audit), an archive-reset planning wrapper over Farama `MiniGrid-DoorKey`, symbolic synthesis, and a single-source SHA-256-verified dual-family LLM discovery suite (`Qwen2.5-Coder`, `Meta-Llama-3.1/3.2`) document four empirically observed operational regimes. We treat these cross-domain comparisons as *operational regimes and design hypotheses* rather than a causally identified single-variable boundary in $c_r$, because the spatial and LLM benchmarks differ simultaneously in descriptors, operators, reward structure, and emitter shiftability. In LLM discovery, our bounded quotient reference (`CNQA-Online`) consistently elevates archive-internal quality-frontier selection (`q20`) relative to non-elitist baselines, but does *not* improve unseen test scores over simpler progress-gated, top-$K$, or emitter-bandit selectors—and emitter bandits expend $\sim 1.7\times$–$2.0\times$ more parameter-weighted inference compute by reallocating calls toward larger models.

---

## 1. Introduction

Open-ended multi-agent systems—including autonomous scientific discovery labs [2, 3, 4], evolutionary program-search harnesses [5, 6, 7, 8, 9], and shared-archive exploration [10, 11]—coordinate parallel agents through a shared archive of artifacts, raising a fundamental architectural question: *when does adding agents accelerate discovery versus cause teams to explore less?*

Prior work highlights two opposing forces. Park et al. [11] prove exponential multi-stage speedups under verified progress sharing, whereas dense inter-agent communication shrinks diversity via *structural coupling* [12], *interaction tax* [13], *Ringelmann ceilings* [14], or *memetic drift* [15], and well-tuned single agents can match teams [16]. All of these failure modes trace collective collapse to *inter-agent conformity*, which visibly contracts surface diversity (unique counts or Vendi scores [17]).

Yet open-ended search also degrades *without* conformity. In Station [3], domain experts rated $75\%$ of distinct proposals at 1–2 out of 5 as agents gravitated toward easy subproblems; in un-gated Go-Explore-style search, count-decayed novelty ($w_i \propto 1/\sqrt{n_i}$) routes over $99\%$ of returns to easy regions even as unique-state counts grow monotonically. Whenever an un-gated archive selects parents at the item level and exploration endogenously controls region cardinality $N_r(t)$, prolific easy regions outnumber the frontier and capture sampling mass.

We present a **theory and empirical diagnostic study** of this mechanism via the *Endogenous-Cardinality Archive Process* (ECAP):

1. **Fluid-Limit Theory (Section 3.2):** We solve the visit-count fluid ODE (Lemma 3.1), prove global $\ell^1$ attraction from arbitrary finite-support archives via a cooperative survival-tail sandwich (Proposition 3.2), and prove the Novelty Amplification Paradox under both exact stationary closure and arbitrary finite-support initializations (Theorem 3.3).
2. **Multi-Agent Scaling Laws (Section 3.3):** Beyond single-agent isomorphism (Proposition 3.5), we derive an $\Theta(K^{1-\rho})$ isolation advantage and three-regime multi-stage phase diagram extending Park et al. [11] (Theorem 3.6), mixed-birth pollution and visit-burn regimes for heterogeneous teams (Theorem 3.7), and Charnov dwell optimization under positive return costs (Proposition 3.9).
3. **Bounded Quotient Guarantees and Boundaries (Section 4):** Using a minimal non-oracle reference (`CNQA-Online`, governed by $\epsilon, M_{\max}, p_{\min}$), we prove covering invariance after frontier entry (Theorem 4.1), characterize guarantee breakdown and burst-bounded stepping-stone loss under hard deduplication (Proposition 4.2), and analyze a finite-window escape trade-off (Remark 4.3).
4. **Three-Layer Empirical Study (Section 5):** Across controlled ECAP simulations, a de-confounded action-replay maze with matched-radius doorway instrumentation, an archive-reset `MiniGrid-DoorKey` planning wrapper [18], symbolic synthesis, and dual-family LLM discovery, we map where bounded quotienting rescues sparse/deceptive exploration and where simpler zero-feature or emitter-bandit policies outperform it.

---

## 2. Related Work and Distinction

**Multi-agent diversity collapse, progress sharing, and evaluation identifiability.**
Communication erases diversity via structural coupling [12], peer anchoring [13], correlation ceilings [14], memetic drift [15], and coordination tax [19, 16]. Conversely, Park et al. [11] prove exponential multi-stage speedups under verified progress sharing. Open-world autonomous labs [2, 3] report streetlight drift toward easy tasks without verifiers. Evolutionary code-search frameworks (`FunSearch` [5], `AlphaEvolve` [6], `ShinkaEvolve` [7], `AgenticEvolve` [8]) deploy automated evaluators alongside structured archive designs—for example, `ShinkaEvolve` explicitly incorporates bounded archive gating, hierarchical island sampling, and adaptive emitter selection—so our un-gated item-weighting pathology applies specifically to un-gated item-level novelty archives rather than indiscriminately to bounded-archive harnesses. `LOrE` [20] trains an orchestrator LLM via RL to curb reasoning contraction, orthogonal to archive parent selection. Methodologically, Li [21] proves that evaluating autonomous-research systems on selected outputs rather than all initiated attempts creates an identifiability gap that can reverse system rankings; accordingly, our Layer 3 evaluations retain every invalid generation in the call denominator, report per-seed validity rates, and evaluate every seed on unseen held-out test sets without post-hoc run selection. ECAP arises completely without peer dialogue and bridges Park et al. [11] and Du & Chung [3] via Theorem 3.6.

**Noisy TV, Quality-Diversity, emitter bandits, and branching bandits.**
Novelty Search [22] introduced behavioral archives, and curiosity-driven RL encounters stochastic *Noisy TV* traps [23] mitigated via Go-Explore downsampling [10]; by contrast, ECAP swamping arises deterministically from unequal birth rates $\lambda_E > \lambda_H$ and strictly worsens with $\alpha > 0$. In Quality-Diversity (QD), `MAP-Elites` [24] and `CVT-MAP-Elites` [25] already establish bounded behavioral archives, `AURORA` [26, 27] learns descriptors online, Cully & Demiris [28] weight parents by *Curiosity Score* (which reinforces prolific easy regions in our Layer 2 tests; Table 1), and `CellUCB` [29] runs UCB1 [30] over cells; we do not claim bounded behavioral archives or adaptive emitter bandits (`CMA-ME` [31], `ME-MAP-Elites` [32]) as new algorithmic inventions, and we benchmark emitter bandits directly via `Agent-Bandit*` and `ShinkaEvolve*` in Section 5.3.

In multi-armed bandit theory, endogenous creation of new arms upon pulls is already formalized by **branching bandit processes** (Weiss [33]), which study discounted reward maximization and prove Gittins-index optimality when pulling an arm yields a reward and a random multiset of child arms. Fixed-roster switching bandits [34, 4, 35], infinitely-many-armed bandits [36, 37], and `HOO` [38] similarly study optimal regret under exogenous arm distributions.

Even closer to our single-region visit-count dynamics is the **weighted growing-tree and general branching-process** framework of **Rudas, Tóth, and Valkó [1]**. When $\lambda_r = 1$ (every visit creates a new archived item) and item attachment weight is $w(k) = (1+k)^{-\alpha}$, a single-region discrete ECAP archive is exactly isomorphic to their weighted growing random tree, with visit count $k$ playing the role of node out-degree (offspring count). Using Crump–Mode–Jagers general branching processes, their Equation (8) and Theorem 2 establish the product-form limiting degree distribution and Malthusian growth-rate equation corresponding to Lemma 3.1 at $\lambda_r = 1$. Accordingly, we do *not* claim the product-form single-region equilibrium structure itself as a new mathematical discovery. Rather, our analytical contributions are: (i) extending the Malthusian slope equation to sub-unit birth rates $\lambda_r \in (0, 1]$ and proving via strict MLRP that $c(\lambda,\alpha)/\lambda$ increases in $\lambda$ while $c(\lambda_E,\alpha)/c(\lambda_H,\alpha)$ increases strictly in $\alpha$ (Lemma 3.1); (ii) proving deterministic global $\ell^1$ attraction of the continuous fluid ODE from *arbitrary finite-support initial archives* via an elementary cooperative survival-tail sandwich (Proposition 3.2); and (iii) coupling competing regions and heterogeneous teams to derive the Novelty Amplification Paradox, multi-agent isolation/pollution phase transitions, and archive-governance bounds (Theorems 3.3, 3.6, 3.7, and 4.1).

---

## 3. Theory: Endogenous Cardinality Swamping and Multi-Agent Scaling Laws

### 3.1 The Endogenous-Cardinality Archive Process (ECAP)

Consider $K \ge 1$ agents exploring $R \ge 2$ latent regions (an easy region $E$ and a hard frontier $H$) through an un-gated shared archive $\mathcal{A}(t) = \bigcup_r \mathcal{A}_r(t)$ with cardinalities $N_r(t) = |\mathcal{A}_r(t)| \ge 1$. Each archived item $i \in \mathcal{A}_r(t)$ tracks its visit count $n_i(t) \in \mathbb{Z}_{\ge 0}$ (initialized at $n_i = 0$) and receives item-level sampling weight

$$
w_i(t) = b_r \big(1 + n_i(t)\big)^{-\alpha}, \qquad b_E = 1, \quad b_H = B \ge 1, \quad \alpha \ge 0.
$$

This subsumes uniform ($\alpha = 0$), square-root ($\alpha = 1/2$), and inverse-count ($\alpha = 1$) sampling, with macro selection probability $P_t(r) = W_r(t) / \sum_{r'} W_{r'}(t)$ where $W_r(t) = \sum_{i \in \mathcal{A}_r(t)} w_i(t)$. Each step on $i \in \mathcal{A}_r$ increments $n_i \leftarrow n_i + 1$, mints a new zero-visit item in $\mathcal{A}_r$ with probability $\lambda_r (1 - N_r(t)/M_r)$ ($M_r \in \mathbb{N} \cup \{\infty\}$), and yields a frontier breakthrough with probability $q_r$ ($q_H \gg q_E = 0$). Executing a $\tau_r$-step burst from item $i$ incurs return cost $c_r \ge 0$ ($c_H \ge c_E$), charging $c_r + \tau_r$ to total compute budget $T$ (or $T = K B_{\mathrm{agent}}$).

![Figure 1: Layer 1 Theory Verification across 30 to 50 seeds with 95% confidence intervals. Panel (a) shows E1.1 where increasing novelty exponent alpha from 0.0 to 1.5 reduces choke-point frontier visits by 83 percent from 522.3 to 89.9, matching the fluid ODE and logarithmic scaling law. Panel (b) shows E1.2 where increasing easy birth rate lambda_E from 0.05 to 0.90 collapses Shared-Novelty breakthroughs 56-fold from 35.12 to 0.62 even as archive size grows monotonically (r = -0.662), while CNQA remains invariant around 31 to 33 breakthroughs. Panel (c) shows E1.4 where adding auxiliary agents to 9x compute reduces Shared-Novelty frontier visits 76-fold from 1727.5 to 22.7 past the critical threshold K_tot* = 2.294, while CNQA reaches 1752.9.](supplement/fig1.png)

*Figure 1. **Layer 1 theory verification (30–50 seeds, 95% CI).** (a) E1.1: raising $\alpha \in [0.0, 1.5]$ cuts choke-point frontier visits $83\%$ ($522.3 \to 89.9$; Theorem 3.3). (b) E1.2: rising easy birth rate $\lambda_E$ collapses `Shared-Novelty` breakthroughs $56\times$ ($35.12 \to 0.62$) as $|\mathcal{A}|$ grows ($r = -0.662$), while `CNQA` holds $32.70 \to 30.73$. (c) E1.4: $9\times$ compute via auxiliary agents cuts `Shared-Novelty` frontier visits $76\times$ ($1727.5 \to 22.7$) past $K_{\mathrm{tot}}^* = 2.294$ (Theorem 3.7), while `CNQA` reaches $1752.9$.*

### 3.2 Mean-Field Fluid Dynamics and the Novelty Amplification Paradox

We analyze the single-region visit-count fluid ODE (Equation (A.1), Appendix A.1). As noted in Section 2, at $\lambda_r = 1$ the discrete single-region process is isomorphic to the weighted growing random tree of Rudas, Tóth, and Valkó [1], whose Equation (8) and Theorem 2 yield the corresponding product-form limiting distribution and Malthusian rate via general branching processes. Lemma 3.1 extends the stationary weight-per-visit equation to $\lambda_r \in (0, 1]$ and proves the comparative MLRP monotonicities in $\lambda$ and $\alpha$ needed for two-region competition; Proposition 3.2 then proves global $\ell^1$ attraction of the deterministic fluid ODE from arbitrary finite-support initial archives.

**Lemma 3.1 (Mean-Field Stationary Weight-per-Visit Slope).**
*In the mean-field fluid-limit ODE of an open-ended region ($M_r = \infty$, $\lambda_r \in (0, 1]$) under $w(n) = (1+n)^{-\alpha}$ ($\alpha \ge 0$), there exists a unique self-similar stationary visit-count law with normalized weight slope $c(\lambda_r, \alpha) := W_r(V_r)/V_r \in (0, \lambda_r]$ solving*

$$
\frac{1}{\lambda_r} = F_\alpha(c) := \sum_{m=1}^{\infty} \prod_{j=1}^{m} \frac{1}{1 + c \, j^\alpha}.
$$

*In particular, $c(\lambda_r, 0) = \lambda_r$, and for $\alpha > 0$ as $\lambda_r \to 0^+$,*

$$
c(\lambda_r, \alpha) \sim (1+\alpha)\left[\Gamma\!\left(1 + \frac{1}{1+\alpha}\right)\right]^{1+\alpha} \lambda_r^{\,1+\alpha}.
$$

*Moreover, for every $\alpha > 0$, $c(\lambda,\alpha)/\lambda$ is strictly increasing on $\lambda \in (0, 1]$, and for any $0 < \lambda_H < \lambda_E \le 1$, the ratio $c(\lambda_E,\alpha)/c(\lambda_H,\alpha)$ is strictly increasing in $\alpha \ge 0$.*

**Proposition 3.2 (Global Attraction of Single-Region Fluid Dynamics).**
*For any open-ended single-region ECAP fluid ODE ($M_r = \infty$, $\lambda_r \in (0, 1]$, $\alpha \ge 0$, Equation (A.1)) initialized at $V_0 > 0$ from any finite-support non-negative archive $m(V_0)$ with total mass $N_0 = \sum_{k=0}^{K_0} m_k(V_0) > 0$, the exact archive-normalized distribution $p_k(V) := m_k(V)/N(V)$ (with $N(V) = N_0 + \lambda_r(V - V_0)$) converges globally in $\ell^1$ to Lemma 3.1's unique stationary law $\pi^*$ as $V \to \infty$, and $W_r(V)/V \to c(\lambda_r, \alpha)$.*

*Proof strategy (complete proof in Appendix A.2).* Re-indexing by log-size time $\tau = \ln(N(V)/N_0)$ eliminates non-autonomous $O(V^{-1})$ drift and turns survival tails $S_k(\tau) = \sum_{j \ge k} p_j(\tau)$ into an autonomous cooperative $\ell^\infty$ ODE. After a warmup $\tau_0 = c(0)/4$ (giving $S_1(\tau_0) < 1$ and super-exponential tail decay), $S(\tau_0)$ is bracketed inside $[0, S^{(\epsilon)}]$ by the exact strict supersolution $S_k^{(\epsilon)} = \prod_{j=1}^k (1 + \epsilon j^\alpha)^{-1}$ ($0 < \epsilon < c^*$). Monotone flow comparison forces convergence to the unique equilibrium $S^*$, and Scheffé's lemma yields $\|p(\tau) - \pi^*\|_1 \to 0$.

Coupling two regions via $\frac{dV_H}{dt} = \frac{W_H(V_H)}{W_H(V_H) + W_E(V_E)}$ ($V_H + V_E = t$) produces our central theorem. To avoid conflating asymptotic convergence with exact algebraic closure, Theorem 3.3 explicitly separates results proved under **arbitrary finite-support initializations** (requiring only Proposition 3.2's convergence $W_r(V_r)/V_r \to c(\lambda_r, \alpha)$) from sharper constant-factor and conservation statements proved under the **exact stationary-closure ODE** ($W_r(V_r) \equiv c(\lambda_r, \alpha) V_r$).

**Theorem 3.3 (Endogenous Cardinality Swamping and the Novelty Amplification Paradox).**
*Consider the coupled two-region ECAP fluid ODE with $c_r = 0$, $b_E = 1$, $b_H = B \ge 1$, and $M_E = \infty$, $\lambda_E > 0$. Define $\rho(\alpha, B) := B \cdot c(\lambda_H, \alpha) / c(\lambda_E, \alpha)$ and $B_{\mathrm{crit}}(\alpha) := c(\lambda_E, \alpha) / c(\lambda_H, \alpha)$. As $T \to \infty$:*

1. **Choke-Point Frontier ($M_H < \infty$, $\lambda_H = 0$, arbitrary finite-support initialization in $E$).** *Because Proposition 3.2 gives $W_E(V_E) = (c(\lambda_E,\alpha) + o(1)) V_E$ as $V_E \to \infty$, for every finite $B > 0$ and $\alpha \ge 0$,*

$$
V_H(T) \sim \left[\frac{(1+\alpha)\, B \, M_H^{1+\alpha}}{c(\lambda_E,\alpha)} \ln T\right]^{\frac{1}{1+\alpha}},
$$

*with $P_T(H) = O\!\big(T^{-1}(\ln T)^{-\alpha/(1+\alpha)}\big) \to 0$. Raising $\alpha$ compresses frontier visits from $\Theta(\ln T)$ to $\Theta((\ln T)^{1/(1+\alpha)})$.*

2. **Open-Ended Two-Region Phase Transition ($M_H = \infty$, $\lambda_E > \lambda_H > 0$).**
   - *(a) Exact stationary-closure fluid system ($W_r(V_r) \equiv b_r c(\lambda_r, \alpha) V_r$ for $r \in \{E, H\}$, i.e., initialized on Lemma 3.1's invariant manifold):* if $\rho < 1$, then $V_H(T) = \Theta(T^\rho) = o(T)$ and $P_T(H) = \Theta(T^{-(1-\rho)}) \to 0$ (frontier starvation); if $\rho > 1$, then $V_E(T) = \Theta(T^{1/\rho}) = o(T)$ (prerequisite starvation); at $\rho = 1$, the trajectory ratio $V_H(T)/V_E(T) \equiv V_H(T_0)/V_E(T_0)$ is exactly conserved.
   - *(b) Arbitrary finite-support initializations (via Proposition 3.2, $W_r(V_r)/V_r \to b_r c(\lambda_r,\alpha)$ without assuming a convergence rate):* whenever $V_E(T), V_H(T) \to \infty$, if $\rho < 1$ then $V_H(T) = T^{\rho + o(1)} = o(T)$ and $P_T(H) = T^{-(1-\rho) + o(1)} \to 0$; if $\rho > 1$ then $V_E(T) = T^{1/\rho + o(1)} = o(T)$. (Vanishing relative errors $o(1)$ can accumulate into sub-polynomial factors, so exact $\Theta(T^\rho)$ constants and exact $\rho = 1$ conservation are claimed only under the stationary closure in (a).)
   - *(c) Novelty Amplification Paradox:* Under both (a) and (b), the critical bonus $B_{\mathrm{crit}}(\alpha) = c(\lambda_E,\alpha)/c(\lambda_H,\alpha)$ separating $\rho < 1$ from $\rho > 1$ is strictly increasing in $\alpha \ge 0$ and scales as $(\lambda_E/\lambda_H)^{1+\alpha}$ for $\lambda_H \ll \lambda_E \ll 1$.

3. **Finite-Capacity Saturation ($M_E, M_H < \infty$).** *When $T \gg M_E/\lambda_E$, $V_H(T)/V_E(T) \to B^{1/(1+\alpha)} M_H/M_E$, diluting the bonus $B$ to $B^{1/(1+\alpha)}$.*

**Remark 3.4 (Critical Pólya Urn Ratio Conservation).** Under the stationary closure at $\rho = 1$, deterministic ratio conservation mirrors critical Pólya urns [39], whose discrete realizations converge to path-dependent random limits $Z \in (0, 1)$.

![Figure 2: Multi-Agent Phase Diagram, Amortization, and Boundary across 30 to 50 seeds in Layer 1. Panel (a) shows 5-stage solve rate across three regimes at T = 2400 and K = 16: in Phase I (lambda_E = 0.0), Shared@16 reaches 100% vs Indep@16 66%; in Phase II (lambda_E = 0.15), Indep@16 reverses to 54% vs Shared@16 20%; in Phase III (lambda_E = 0.50), both collapse to 4% and 0% while CNQA holds 100%. Panel (b) shows unified E1.5 return-cost amortization at c_H = 50: CNQA-Full with optimal dwell tau* = 38 achieves 82.88 +/- 1.11 breakthroughs, a 37.7x gain over Shared-Novelty (2.20). Panel (c) shows cluster radius epsilon sensitivity with a stable plateau over 0.6 to 1.5 and collapse outside due to Proposition 4.2(a).](supplement/fig2.png)

*Figure 2. **Multi-agent phase diagram, amortization, and boundary (Layer 1, 30–50 seeds).** (a) 5-stage solve rate ($T = 2400$, $K = 16$; Theorem 3.6): Phase I favors sharing ($100\%$ vs. $66\%$); Phase II reverses to isolation ($54\%$ vs. $20\%$); Phase III collapses both ($4\%/0\%$) while `CNQA` holds $100\%$. (b) Unified E1.5 ($c_H = 50$): `CNQA-Full` ($\tau^* = 38$) reaches $82.88 \pm 1.11$ ($37.7\times$ over `Shared-Novelty`). (c) Cluster radius $\epsilon \in [0.6, 1.5]$ plateau and Proposition 4.2(a) boundary breakdown.*

### 3.3 Multi-Agent Scaling Laws: When More Agents Explore Less

**Proposition 3.5 (Single-Agent Isomorphism Baseline).**
*If $K$ identical, stateless agents with $c_r = 0$ draw sequentially from one shared archive for $T$ total evaluations, the trajectory distribution is identical to $K = 1$ over $T$ steps.*

Genuine multi-agent scaling collapse arises when any of three structural symmetries breaks: (i) un-gated shared versus isolated archives across $K$ agents, (ii) heterogeneous auxiliary agents, or (iii) positive return costs $c_H > 0$. Theorems 3.6 and 3.7 analyze the stationary-closure fluid dynamics of Theorem 3.3(2a) (with Monte Carlo agreement audited in Section 5.1).

**Theorem 3.6 (Homogeneous Sharing Penalty and Three-Regime Phase Diagram).**
*Under fixed total compute $T$ across $K$ homogeneous agents ($c_r = 0$) in the stationary-closure fluid system, compare an un-gated shared archive (`Shared@K`) admitting low-value easy variants at rate $\lambda_E$ against $K$ independent archives (`Indep@K`, budget $T/K$ each):*

1. **Within-Stage Isolation Advantage.** *In the starvation regime, concavity of $f(t) = V_H(t)$ yields*

$$
\frac{V_H^{\mathrm{ind}}}{V_H^{\mathrm{shr}}} = \begin{cases}
\Theta(K^{1-\rho}), & \text{open-ended } \rho < 1, \\[4pt]
\Theta\!\left(K \left[\dfrac{\ln(T/K)}{\ln T}\right]^{\frac{1}{1+\alpha}}\right), & \text{choke-point } \lambda_H = 0.
\end{cases}
$$

2. **Multi-Stage Sharing vs. Isolation (Extending Park et al. [11]).** *On an $m$-stage sequential chain ($m \ge 2$) with per-visit success probability $q_H$, let $f(T)$ and $f(T/K)$ denote the deterministic fluid visit counts for shared and isolated archives, with $S_{\mathrm{shr}} := \Pr(\mathrm{Bin}(f(T), q_H) \ge m)$ and $S_{\mathrm{ind}} := 1 - [1 - \Pr(\mathrm{Bin}(f(T/K), q_H) \ge m)]^K$.*
   - *(a) Rare-breakthrough regime:* For fixed $m \ge 2$ with $f(T/K) \gg m$, $q_H f(T) \ll 1$, and $K (q_H f(T/K))^m / m! \ll 1$, $S_{\mathrm{ind}}/S_{\mathrm{shr}} \sim K (f(T/K)/f(T))^m$. Thus **Phase I** ($f(T) = \Theta(T)$, $\lambda_E = 0$) recovers $S_{\mathrm{shr}}/S_{\mathrm{ind}} = \Theta(K^{m-1})$ [11]; **Phase II** reverses to $S_{\mathrm{ind}}/S_{\mathrm{shr}} = \Theta(K^{1 - m\rho}) \to \infty$ whenever $m\rho < 1$ (and $\Theta(K [\ln(T/K)/\ln T]^{m/(1+\alpha)}) > 1$ for choke points when $K^{1/m} > [\ln T/\ln(T/K)]^{1/(1+\alpha)}$), while in $1/m < \rho < 1$ cross-stage pooling still outweighs mild starvation.
   - *(b) Dual collapse (**Phase III**):* When swamping drives both $q_H f(T) \to 0$ and $K (q_H f(T/K))^m \to 0$, both $S_{\mathrm{shr}}, S_{\mathrm{ind}} \to 0$, whereas bounded quotient sharing (Section 4) restores $f(T) = \Theta(T)$ with pooled progress. (Finite-budget E1.3 verifies this three-phase topology in the observable regime $q_H f(T) \gtrsim m$.)

**Theorem 3.7 (Shared-Archive Heterogeneous Pollution and Visit-Burn Regimes).**
*In the stationary-closure regime of Lemma 3.1, let $K_0 \ge 1$ frontier-capable agents ($\lambda_E, \lambda_H, B$, $\rho_0 = B c(\lambda_H,\alpha)/c(\lambda_E,\alpha)$) and $K_{\mathrm{add}} \ge 0$ auxiliary easy agents ($\lambda_E' > 0$) share $\mathcal{A}_E$ with budget $B_{\mathrm{agent}}$ each ($T = (K_0 + K_{\mathrm{add}}) B_{\mathrm{agent}}$). Near $P_s(H) \to 0^+$, pooled easy visits obey mixed birth rate $\bar{\lambda}_E(k) := \frac{K_0 \lambda_E + k \lambda_E'}{K_0 + k}$ ($k = K_{\mathrm{add}}$) and slope $g(k) := (K_0 + k) c(\bar{\lambda}_E(k), \alpha)$. Then:*

1. *For choke-point frontiers ($\lambda_H = 0$, initial weight $W_0 > 0$), $V_H^{\mathrm{total}} = \Theta\!\left(\left[\frac{K_0 B M_H^{1+\alpha} \ln B_{\mathrm{agent}}}{g(k)}\right]^{1/(1+\alpha)}\right)$ while $V_H^{\mathrm{total}} \gg M_H$, and decays as $\Theta\!\left(\frac{K_0 B M_H}{g(k)} \ln\!\left(1 + \frac{g(k) B_{\mathrm{agent}}}{W_0}\right)\right) \searrow 0$ once large $k$ drives $V_H^{\mathrm{total}} \ll M_H$.*
2. *For open-ended frontiers ($\lambda_H > 0$), the starvation-boundary index is*

$$
\tilde{\rho}(k) := \rho_0 \cdot \frac{K_0 \, c(\lambda_E, \alpha)}{g(k)}.
$$

*If $\tilde{\rho}(k) < 1$, $P_s(H) \to 0^+$ is attracting ($V_H(s) = \Theta(s^{\tilde{\rho}(k)})$ under stationary closure); if $\tilde{\rho}(k) > 1$ ($k > 0$), an interior equilibrium $p^* \in (0, 1)$ sustains $V_H(s) = \Theta(s)$.*
- **(a) Prolific or matched auxiliaries ($\lambda_E' \ge \lambda_E$):** *$g(k)$ increases strictly to $\infty$, yielding a unique critical threshold $K_{\mathrm{add}}^* > 0$ solving $g(K_{\mathrm{add}}^*) = K_0 B c(\lambda_H, \alpha)$ whenever $\rho_0 > 1$.*
- **(b) Low-birth visit-burn ($0 < \lambda_E' < \lambda_E$):** *When $g'(0) = c(\lambda_E,\alpha) + (\lambda_E' - \lambda_E) c'(\lambda_E,\alpha) < 0$, small $k$ lowers $g(k)$ by burning easy novelty faster than births replace it before $g(k) \sim k c(\lambda_E',\alpha) \to \infty$ restores swamping. Wherever $c(\cdot,\alpha)$ is strictly convex (proved analytically as $\lambda \to 0^+$ via Lemma 3.1; checked live on $450$ grid points and stored on $8{,}000$ grid points via $F_\alpha F''_\alpha / (F'_\alpha)^2 > 2$, Appendix B), $g(k)$ is strictly convex: $\rho_0 > 1$ yields a unique $K_{\mathrm{add}}^* > 0$ and $\rho_0 < 1$ yields $0$ or $2$ crossings. Additive slope $g(k) = K_0 c(\lambda_E,\alpha) + k c(\lambda_E',\alpha)$ holds only if $\lambda_E' = \lambda_E$ or $\alpha = 0$.*

**Remark 3.8 (Full-Archive Auxiliary Sampling).** When auxiliary agents also sample $\mathcal{A}_H$ (as in Layer 3), they increment frontier counts $n_i$ (lowering $W_H$) and mint weak variants from frontier parents (raising $\lambda_E'$), accelerating swamping and narrowing the visit-burn window.

**Proposition 3.9 (Return-Cost Cliff and Marginal-Value Dwell; Charnov [40]).**
*If returning to region $r$ costs $c_r > 0$ and a $\tau$-step burst yields $g_r(\tau) = G_r (1 - e^{-\mu_r \tau})$:*
1. *Evenly splitting $T$ across $K$ agents leaves zero frontier exploration for $K \ge \lceil T/c_H \rceil$ (continuous) or $K > \lfloor T/(c_H+1) \rfloor$ (discrete, $\tau \ge 1$).*
2. *The return-amortized yield $R_r(\tau) = g_r(\tau)/(c_r + \tau)$ has unique maximizer $\tau_r^* > 0$ solving $e^{\mu_r \tau_r^*} = 1 + \mu_r(c_r + \tau_r^*)$ ($\tau_r^* \sim \sqrt{2 c_r / \mu_r}$ as $\mu_r c_r \to 0$), with speedup over $\tau = 1$ given by*

$$
\frac{R_r(\tau_r^*)}{R_r(1)} = \frac{\mu_r(c_r + 1)}{1 - e^{-\mu_r}} e^{-\mu_r \tau_r^*} = \Theta\!\big(1 + \min(c_r, 1/\mu_r)\big),
$$

*valid uniformly on $c_r \ge 1$ or $\mu_r \le 1$, approaching $c_r + 1$ as $\mu_r c_r, \mu_r \to 0$.*

---

## 4. Bounded Quotient Reference and Theoretical Boundaries

To test bounded quotienting without oracle region labels, we instantiate *Cost-Normalized Quotient Allocation* (`CNQA-Online`, Algorithm 1) as a minimal non-oracle reference. Its worst-case covering bound is governed by **three domain-adaptive parameters** ($\epsilon, M_{\max}, p_{\min}$), while fixed practical defaults (cost-normalized UCB, floored stagnation-decayed quality prior, and return amortization $\tau_g = \mathrm{clip}(\lceil \gamma_{\mathrm{am}} \hat{c}_g \rceil, \tau_{\min}, \tau_{\max})$; $c_r = 0, \tau_g = 1$ in LLM search) govern allocation on the remaining $1 - p_{\min}$ budget without claiming asymptotic regret optimality (exact definitions of $\tilde{Q}_j$, $\mathrm{inflight}_j$, $b_i^{\mathrm{local}}$, and $\Delta_{\mathrm{verified}}$ are given in Appendix B).

### Algorithm 1: Cost-Normalized Quotient Allocation (`CNQA-Online`)

- **Inputs:** Behavioral descriptor map $\phi$, cluster radius $\epsilon$, cluster cap $M_{\max}$, exploration floor $p_{\min}$, and fixed mechanism terms $\omega_0, \omega_{\min}, \kappa_s, \nu_0, \kappa_0, \beta, \alpha, \gamma_{\mathrm{am}}, \tau_{\min}, \tau_{\max}$.
- **Initialize:** Archive $\mathcal{A}$, cluster set $\mathcal{G} = \{G_1\}$, fixed anchors $\{\mu_1\}$, statistics $C_1 = Y_1 = \mathrm{stall}_1 = \hat{c}_1 = 0$, best cluster quality $Q_1$.
- **Loop while** total cost ledger $C_{\mathrm{tot}} < T$:
  - Set $\mathrm{inflight}_j = 0$ for all clusters $j \in \{1, \dots, M_t\}$.
  - **For each active agent** $a = 1, \dots, K$ (parallel batch):
    1. With probability $p_{\min}$, choose $g \sim \mathrm{Unif}(\{1, \dots, M_t\})$; otherwise choose

$$
g = \arg\max_{j \in \{1,\dots,M_t\}} \left[\omega_j \tilde{Q}_j + \frac{Y_j + \nu_0}{\tilde{C}_j + \kappa_0} + \beta \sqrt{\frac{\ln(2 + C_{\mathrm{tot}})}{\tilde{C}_j + \kappa_0}}\right],
$$

where $\omega_j = \omega_{\min} + \frac{\omega_0 - \omega_{\min}}{1 + \mathrm{stall}_j / \kappa_s}$ and $\tilde{C}_j = C_j + \mathrm{inflight}_j$; immediately increment $\mathrm{inflight}_g \leftarrow \mathrm{inflight}_g + \Delta_{\mathrm{infl}}$.
    2. Sample item $i \in G_g$ with weight $w_i \propto b_i^{\mathrm{local}}(1 + n_i)^{-\alpha}$; pay return cost $c_i$ and run $\tau_g = \mathrm{clip}(\lceil \gamma_{\mathrm{am}} \hat{c}_g \rceil, \tau_{\min}, \tau_{\max})$ steps ($\tau_g = 1$ when $c_r = 0$).
    3. Update $C_g \leftarrow C_g + c_i + \tau_g$, $Y_g \leftarrow Y_g + \Delta_{\mathrm{verified}}$ (verified gains only, never raw births), and $\hat{c}_g$; reset $\mathrm{stall}_g = 0$ upon improvement else $\mathrm{stall}_g \leftarrow \mathrm{stall}_g + 1$.
    4. Assign each valid child $x'$ to nearest anchor $g^*$ if $\|\phi(x') - \mu_{g^*}\| \le \epsilon$ or $M_t = M_{\max}$; otherwise spawn cluster $G_{M_t+1}$ at fixed anchor $\mu_{M_t+1} = \phi(x')$.

**Theorem 4.1 (Cardinality Invariance and Frontier-Capable Covering Bound).**
*Suppose $\mathcal{X}_E$ and $\mathcal{X}_H$ have finite covering numbers $N_E^* := \mathcal{N}(\mathcal{X}_E, \epsilon/2)$ and $N_H^* := \mathcal{N}(\mathcal{X}_H, \epsilon/2)$, separated by $\inf_{x \in \mathcal{X}_E, \, y \in \mathcal{X}_H} \|x - y\| > \epsilon$, with $M_{\max} \ge N_E^* + N_H^*$ and a frontier item entering the archive at $t_0 \ge 0$. Under fixed-anchor $\epsilon$-ball clustering, for any easy birth rate $\lambda_E \in [0, 1]$ and any number $K_{\mathrm{add}} \ge 0$ of easy-only auxiliary agents inserting into $\mathcal{A}_E$, overflow never triggers: `CNQA-Online` creates at most $M_E \le N_E^*$ easy clusters and at least one pure frontier cluster $G_H$ ($M_t = M_E + M_H \le N_E^* + N_H^*$). Let $T_{\mathrm{cap}}' > 0$ denote the **frontier-capable compute budget** executed after $t_0$ by agents eligible to select and explore any cluster in $\mathcal{G}$ (specifically, $T_{\mathrm{cap}}' = T - t_0$ when all $K$ agents are frontier-capable, and $T_{\mathrm{cap}}' = K_0 B_{\mathrm{agent}}'$ for the $K_0$ frontier-capable agents in Theorem 3.7's heterogeneous team where $K_{\mathrm{add}}$ auxiliaries are restricted to $\mathcal{A}_E$). With $C_{\max} := \max_i c_i + \tau_{\max}$, every frontier-capable excursion after $t_0$ satisfies:*

$$
\begin{aligned}
P_t^{\mathrm{cap}}(G_H) &\ge \frac{p_{\min}}{M_E + M_H} = \Omega(1), \\
\mathbb{E}[V_H] &\ge \frac{p_{\min}}{M_E + M_H} \frac{\tau_{\min}}{C_{\max}} T_{\mathrm{cap}}' = \Omega(T_{\mathrm{cap}}'),
\end{aligned}
$$

*with coefficient independent of $N_E(t) \to \infty$ and independent of $K_{\mathrm{add}}$.*

Two scope notes are essential. First, in Theorem 3.7's heterogeneous team (e.g., E1.4 where $K_0 = 2$ frontier-capable agents have $T_{\mathrm{cap}} = 2{,}000$ while $K_{\mathrm{add}} = 16$ easy-only auxiliaries add $16{,}000$ easy-only steps), the bound protects the $K_0$ frontier-capable agents' attention against dilution ($\mathbb{E}[V_H] \ge 250$ in E1.4, where `CNQA` sustains $\approx 1{,}753$ visits instead of collapsing to $22.7$); it does **not** scale linearly in auxiliary-only compute $K_{\mathrm{add}} B_{\mathrm{agent}}$ because easy-only auxiliaries cannot explore $G_H$. For a fixed team composition $K_0/(K_0 + K_{\mathrm{add}})$, $\Omega(T_{\mathrm{cap}}') = \Omega(T')$, but the displayed coefficient applies strictly to frontier-capable compute $T_{\mathrm{cap}}'$. Second, the cap $M_{\max} \ge N_E^* + N_H^*$ is tight in the worst case (Appendix B), and Theorem 4.1 activates *only after* a separated frontier item enters the archive at $t_0$; it does not resolve the initial entry bottleneck. The same frontier-capable bound holds for *any* bounded $\epsilon$-covering allocator on separated $\phi$ with exploration floor $p_{\min}$ (including `Shared-Dedup-Phi` and `CVT-MAP-Elites`), explaining Table 1 Block B's collective success.

![Figure 3: Layer 2 Action-Replay Maze and Archive-Reset MiniGrid-DoorKey results with 95% confidence intervals. Panel (a) shows the 3-regime maze boundary over 60 runs with amortization: Shared-TopK (Raw) drops from 91.7% on Standard to 25.0% on Strong-Deceptive (+0.45), matched-radius Dedup-phi collapses on unscaled 1.0x phi (16.7% to 28.3%), and CNQA recovers 53.3% (1.0x phi, e=0.28) to 76.7% (0.05 phi). Panel (b) shows Room-0 pollution scaling from 24k to 120k steps: TopK (Raw) holds 5.38 to 5.77 while raw Shared-Novelty drops. Panel (c) shows the archive-reset MiniGrid-DoorKey-16x16 wrapper with pure sparse reward across 50 runs: raw Novelty, TopK, CVT32, and Curiosity score 0% to 6%; CNQA exhibits cap overflow at (epsilon = 0.35, M_max = 32, 6%) and recovers to 26% to 30% with enlarged radius, cap, or 7D raw features, while Dedup-5D reaches 44%.](supplement/fig3.png)

*Figure 3. **Layer 2 action-replay maze and archive-reset `MiniGrid-DoorKey` wrapper (95% CI).** (a) L2-A 3-regime comparison (60 runs, `+am`): `Shared-TopK (Raw)` drops $91.7\% \to 25.0\%$ under strong deception; `Dedup-Phi` ($\delta = 0.35$) collapses on unscaled $1.0\times\phi$ (Table 1 also reports exact matched-radius $\epsilon = \delta = 0.35$). (b) Room-0 pollution ($24\text{k} \to 120\text{k}$): clean-proxy `TopK` holds ($5.38 \to 5.77$) while raw `Nov` drops. (c) Archive-reset `MiniGrid-16x16` wrapper (pure sparse reward, 50 runs): raw baselines and `CVT32` score $0\%$–$6\%$; `CNQA` exposes cap overflow ($6\%$, Proposition 4.2(a)) and recovers ($26\%$–$30\%$; `Dedup-5D` $44\%$). Note that panel (c)'s annotation refers to Proposition 4.2(a) cap-guarantee breakdown.*

**Proposition 4.2 (Loss of Covering Guarantees and Archive-Covered Reset-Cut Obstruction).**
- **(a) Loss of worst-case covering guarantee:** *The separation ($\inf_{x\in\mathcal{X}_E, y\in\mathcal{X}_H}\|x-y\| > \epsilon$) and capacity ($N_E^* + N_H^* \le M_{\max}$) conditions of Theorem 4.1 are sufficient rather than universally necessary for frontier survival: e.g., when $\epsilon = 1$, $\mathcal{X}_E = \{0\}$, and $\mathcal{X}_H = \{0.5, 3\}$, separation fails yet $3 \in \mathcal{X}_H$ can still occupy a pure cluster. When either condition fails, however, Theorem 4.1's worst-case purity guarantee breaks down: adversarial arrival orders can merge easy items into every frontier cluster (witnessed by the $M_{\max} = 3$ counterexample in Appendix B) and noisy descriptor axes at $\omega = 0$ allow $p_{\min}$ to dilute budget across dead-end clusters.*
- **(b) Archive-covered $\tau_{\max}$-horizon cut under hard deduplication:** *Let $\mathcal{G} = (\mathcal{S}, \mathcal{E})$ be a transition graph with initial archive $\mathcal{A}_0 \subset \mathcal{S}$, frontier $\mathcal{S}_H \subset \mathcal{S}$ ($\mathcal{A}_0 \cap \mathcal{S}_H = \emptyset$), and single-excursion step limit $\tau_{\max} \ge 1$. Define the $\delta$-blocked region relative to the archived set $\mathcal{A}_0$ as $\mathcal{B}_\delta(\mathcal{A}_0) := \{s \in \mathcal{S} : \min_{a \in \mathcal{A}_0} \|\phi(s) - \phi(a)\| \le \delta\}$. Suppose every state $s$ reachable from any $a \in \mathcal{A}_0$ in at most $\tau_{\max}$ transitions satisfies $s \in \mathcal{B}_\delta(\mathcal{A}_0)$ and $s \notin \mathcal{S}_H$ (an archive-covered $\tau_{\max}$-horizon cut). Then hard deduplication with threshold $\delta$ (without a global-best override) leaves $\mathcal{A}_t = \mathcal{A}_0$ for all $t \ge 0$ and renders $\mathcal{S}_H$ unreachable. Conversely, fixed-anchor $\epsilon$-ball quotienting (even at matched $\epsilon = \delta$) admits newly visited states inside $\mathcal{B}_\delta(\mathcal{A}_0)$ into their nearest cluster, preserving positive reset probability along any finite graph path to $\mathcal{S}_H$ (though intra-cluster dilution can still occur inside a growing cluster, and Theorem 4.1's $\Omega(T_{\mathrm{cap}}')$ macro bound activates only after a separated frontier item enters).*

*Necessity remark.* Requiring reachability within $\mathcal{B}_\delta(\mathcal{A}_0)$ relative to the *archived* set $\mathcal{A}_0$ (rather than an unarchived trap set) is essential. For instance, on the chain $u(2.0) \to y(0.0) \to b(0.5) \to z(1.2) \to w(1.3) \to h(4.5)$ with initial archive $\mathcal{A}_0 = \{y\}$, $\delta = 1$, and $\tau_{\max} = 2$, the bridge $b$ is rejected by $y$, yet $z$ lies at distance $1.2 > \delta$ from archived $y$ (despite lying within $\delta$ of unarchived trap $u$), so a 2-step burst $y \to b \to z$ admits $z$ and a second burst $z \to w \to h$ reaches $h$. Both the exact cut (Graph 1) and this necessity trace (Graph 2) are checked live in `verify_all_claims.py`. In the empirical maze (Section 5.2), multi-step bursts ($\tau \ge 6$) partially bypass the $\tau_{\max}$-cut, which is why hard deduplication still solves $18.3\%$–$20.0\%$ rather than $0\%$; we therefore treat the maze doorway rejections ($>99.97\%$ rejected) as empirical bottleneck evidence rather than universal unreachability.

**Remark 4.3 (Finite-Window Escape and Quality-Floor Trade-off).**
Under $\omega_j(t) = \omega_{\min} + (\omega_0 - \omega_{\min})/(1 + \mathrm{stall}_j/\kappa_s)$ ($0 < \omega_{\min} \le \omega_0$), Theorem 4.1 holds unchanged. Defining

$$
\Delta_{\mathrm{UCB}}(t) := \beta \sqrt{\frac{\ln(2 + C_{\mathrm{tot}})}{\tilde{C}_0 + \kappa_0}} - \beta \sqrt{\frac{\ln(2 + C_{\mathrm{tot}})}{\tilde{C}_{\mathrm{loc}} + \kappa_0}}
$$

between a fresh cluster $G_0$ and a stalled cluster $G_{\mathrm{loc}}$ ($\tilde{Q}_{\mathrm{loc}} = 1$, $\tilde{C}_{\mathrm{loc}} \ge \tilde{C}_0$), $G_0$ overtakes $G_{\mathrm{loc}}$ in $O(\kappa_s)$ stalled pulls whenever $\Delta_{\mathrm{UCB}}(t) > \omega_{\min}(1 - \tilde{Q}_0)$ and $(Y_{\mathrm{loc}} + \nu_0)/(\tilde{C}_{\mathrm{loc}} + \kappa_0) \le (Y_0 + \nu_0)/(\tilde{C}_0 + \kappa_0)$. This escape is finite-window because $p_{\min} > 0 \implies \Delta_{\mathrm{UCB}}(t) \to 0$ as $C_{\mathrm{tot}} \to \infty$, while $\omega_{\min} > 0$ shields $G_H$ from $\tilde{Q} = 0$ garbage clusters.

---

## 5. Experiments

We evaluate three layers under explicit cost ledgers, reporting means, medians, and 95% confidence intervals on held-out seeds and layouts (complete specifications in Appendices B–C; complete 23-file import closure, per-seed logs, and 3-tier verification script in `supplement/`).

### 5.1 Layer 1: Controlled ECAP Dynamics and Audits

Six controlled ECAP studies (E1.1–E1.6, 30–50 seeds) match an independent pure-Python audit (`code/recompute_audit.py`) to $2.84 \times 10^{-14}$ Fenwick prefix precision (Appendix B).

**Paradox and global attraction (E1.1).** Raising $\alpha$ from $0.0$ to $1.5$ (Figure 1(a)) cuts choke-point frontier visits by $83\%$ ($522.3 \to 89.9$, Theorem 3.3(1)), while in the open-ended two-region regime ($\lambda_E = 0.4, \lambda_H = 0.04$), the exact critical bonus $B_{\mathrm{crit}}(\alpha)$ inflates from $10.00$ ($\alpha = 0.0$) to $25.35$ ($\alpha = 0.5$), $67.66$ ($\alpha = 1.0$), and $186.10$ ($\alpha = 1.5$). Lemma 3.1 exhibits $0$ monotonicity violations across $55 \times 7$ grid steps; $F_\alpha F''_\alpha / (F'_\alpha)^2 > 2$ holds on $450/450$ live-checked grid points and all $8{,}000/8{,}000$ dense audit points (minimum $2.0084$); and RK4 integration verifies Proposition 3.2's supersolution identities to $\le 7.2 \times 10^{-16}$ with $0$ order violations and $\ell^1 < 0.5\%$ by $\tau \le 6$ from all four extreme initial archives (Figure 4(c)).

**Scaling transitions and amortization (E1.2–E1.6).** Raising $\lambda_E$ ($0.05 \to 0.90$, Figure 1(b)) cuts `Shared-Novelty` breakthroughs $56\times$ ($35.12 \to 0.62$) as $|\mathcal{A}|$ grows monotonically ($r = -0.662$), while `CNQA` holds $32.70 \to 30.73$. In E1.4 (Figure 1(c), $\rho_0 = 1.279, K_{\mathrm{tot}}^* = 2.294$; MC error $\le 0.49\%$), $9\times$ compute cuts `Shared-Novelty` visits $76\times$ ($1727.5 \to 22.7$) while `CNQA` reaches $1752.9$; the low-birth visit-burn dip matches MC within $1.23\%$. Figure 2(a) confirms Theorem 3.6's three-phase topology ($m = 5, K = 16$: Phase I $100\% > 66\%$; Phase II reverses $54\% > 20\%$; Phase III collapses both to $4\%/0\%$ vs. `CNQA` $100\%$). Unified E1.5 (Figure 2(b), $c_H = 50$) directly isolates return-cost amortization (Proposition 3.9: `CNQA-Full` $\tau^* = 38$ scores $82.88 \pm 1.11$, $37.7\times$ over `Shared-Novelty` at $\tau = 1$ and $12.9\times$ over unamortized `Part-Only`; linear proxies $71.9$–$82.9$; online $\hat{\mu}_g$ $69.9$), and Figure 2(c) confirms the $\epsilon \in [0.6, 1.5]$ plateau and Proposition 4.2(a) boundary collapse.

### 5.2 Layer 2: Action-Replay Maze, Archive-Reset `MiniGrid`, and Symbolic Synthesis

#### Table 1. De-Confounded Layer 2-A Action-Replay Maze (All `+am`, 60 runs/row, 40k steps incl. replay)

Solve rate (%) and milestone score ($0$–$6$, $\pm 95\%$ CI) across Standard, Deceptive ($+0.15$/switch), and Strong-Deceptive ($+0.45$/switch, Room-0 proxy $6.3 > 6.0$ goal). Block C1 includes both the frozen $\epsilon = 0.28$ setting and the **genuinely matched-radius $\epsilon = \delta = 0.35$** comparison (`results/rstation_v2_maze_doorway_audit.json`). Best solve rate per block in **bold**.

| Block | Method (Feature / Radius) | Std Solve (%) | Std Score | Rm-0 (%) | Dec (+0.15) Solve (%) | Dec Score | Strong-Dec (+0.45) Solve (%) | Strong-Dec Score |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| *A: Raw 14-Bit* | `Shared-Novelty` (Raw 14-bit) | 16.7 | $4.00 \pm 0.31$ | 87.6 | 18.3 | $3.98 \pm 0.34$ | 1.7 | $2.98 \pm 0.25$ |
| | `Curiosity-Score` [28] | 0.0 | $1.37 \pm 0.13$ | 99.9 | 0.0 | $1.37 \pm 0.13$ | 0.0 | $1.38 \pm 0.12$ |
| | `Shared-Dedup` (Raw 14-bit, $\delta=0.08$) | 18.3 | $4.37 \pm 0.28$ | 87.0 | 20.0 | $4.23 \pm 0.31$ | 1.7 | $2.67 \pm 0.22$ |
| | `Island-Migration` (Raw 14-bit) | 63.3 | $5.38 \pm 0.23$ | 60.3 | 28.3 | $4.32 \pm 0.34$ | — | — |
| | `Shared-TopK` (Raw 14-bit) | **91.7** | **$5.70 \pm 0.26$** | 35.0 | **83.3** | **$5.55 \pm 0.28$** | **25.0** | **$4.50 \pm 0.29$** |
| *B: Same-$\phi$ ($0.05\phi$)* | `Shared-Novelty-Phi` ($0.05\phi$) | 95.0 | $5.92 \pm 0.10$ | 47.0 | 95.0 | $5.93 \pm 0.08$ | 93.3 | $5.90 \pm 0.10$ |
| | `Shared-TopK-Phi` ($0.05\phi$) | — | — | — | — | — | 48.3 | $4.38 \pm 0.43$ |
| | `Shared-Dedup-Phi` ($0.05\phi, \delta=0.08$) | 98.3 | $5.98 \pm 0.03$ | 36.2 | **100.0** | **$6.00 \pm 0.00$** | **100.0** | **$6.00 \pm 0.00$** |
| | `CVT-MAP-Elites` / `Curiosity-CVT24` | **100.0** | **$6.00 \pm 0.00$** | 40.1 | 91.7 / 75.0 | $5.72$ / $5.55$ | 68.3 / 55.0 | $5.42$ / $5.38$ |
| | `CNQA-Online` ($\omega=0$ / Flr, `FixAnc`) | 80.0 / 96.7 | $5.75$ / $5.95$ | 44.4 | 80.0 / 93.3 | $5.77$ / $5.87$ | 78.3 / 76.7 | $5.65$ / $5.48$ |
| *C1: Unsc. $1.0\times\phi$* | `Shared-Dedup-Phi` ($\delta=0.08$) | 78.3 | $5.65 \pm 0.18$ | 66.9 | 66.7 | $5.43 \pm 0.22$ | 23.3 | $4.55 \pm 0.26$ |
| | `Shared-Dedup-Phi` (matched $\delta=0.35$) | 18.3 | $1.97 \pm 0.57$ | 94.2 | 20.0 | $2.08 \pm 0.61$ | 20.0 | $2.08 \pm 0.61$ |
| | `CVT-MAP-Elites` / `Curiosity-CVT` ($1.0\times\phi$) | 63.3 / 73.3 | $4.02$ / $4.53$ | 82.6 | 78.3 / 81.7 | $5.23$ / $5.53$ | **60.0** / — | **$5.07 \pm 0.36$** |
| | `CNQA-Online` (Flr, matched $\epsilon=0.35$, `FixAnc` / `RunCent`) | 75.0 / 91.7 | $5.47$ / $5.85$ | 54.0 | 76.7 / 85.0 | $5.60$ / $5.77$ | 58.3 / **60.0** | $5.07$ / **$5.17$** |
| | `CNQA-Online` (Flr, $\epsilon=0.28$, `FixAnc`) | **93.3** | **$5.88 \pm 0.11$** | 46.8 | **93.3** | **$5.88 \pm 0.11$** | 53.3 | $4.98 \pm 0.31$ |
| *C2: Unsup. / Raw* | `Shared-Dedup-Phi` / `CNQA` (`Online-PCA4`) | 45.0 / 50.0 | $4.78$ / $4.95$ | 66.6 | 33.3 / 40.0 | $4.42$ / $4.38$ | — | — |
| | `CNQA-Online` (Flr, Raw 14-bit $\epsilon=0.28$) | 56.7 | $5.03 \pm 0.33$ | 72.2 | 41.7 | $4.72 \pm 0.34$ | 1.7 | $2.85 \pm 0.24$ |
| | `CNQA-Online` (Flr / $\omega=0$, BlkNorm 14b) | **73.3** / 31.7 | **$5.47$** / $4.48$ | 59.6 | **63.3** / 33.3 | **$5.05$** / $4.55$ | 26.7 / **28.3** | $3.95$ / **$4.62$** |

**L2-A maze: three-way trade-off and direct doorway-admission mechanism (Table 1, Figure 3(a)–(b)).**
On our 4-room maze (60 runs, $40\text{k}$ steps incl. replay; 14 Room-0 distractor switches):
1. *Elitism (`Shared-TopK`):* On clean or mildly deceptive ($+0.15$) proxies, zero-feature `TopK (Raw 14-bit)` leads all raw/unsupervised methods ($91.7\%/83.3\%$) and resists clean Room-0 pollution ($5.38 \to 5.77$, Figure 3(b)), yet drops to $25.0\%$ (`Rm-0` $68.8\%$) under strong deception ($+0.45$, proxy $6.3 > 6.0$), alongside raw `Nov`/`Dedup` ($1.7\%$) and `Curiosity` ($0.0\%$).
2. *Direct doorway-stepping-stone bottleneck at genuinely matched radius ($\epsilon = \delta = 0.35$, unscaled $1.0\times\phi$):* On $0.05\phi$, all bounded coverings succeed ($93.3\%$–$100\%$, Theorem 4.1). On unscaled $1.0\times\phi$, we instrument every new doorway candidate ($x \in \{5, 11, 17\}$) across all 60 runs at exact matched radius $\epsilon = \delta = 0.35$ (`code/rstation_v2_maze_doorway_audit.py`). `Shared-Dedup-Phi` ($\delta = 0.35$) rejects $>99.97\%$ of new doorway candidates (`0.03 / 0.02 / 0.02` admitted vs. `94.1 / 95.4 / 93.4` rejected per run across Std/Dec/Strong-Dec); because amortized multi-step bursts ($\tau \ge 6$) partially bypass Proposition 4.2(b)'s strict $\tau_{\max}$-cut, `Shared-Dedup-Phi` still reaches Room 1 in `70.0% / 66.7% / 66.7%` of runs and solves `18.3% / 20.0% / 20.0%` rather than $0\%$. At the **exact same radius $\epsilon = 0.35$**, `CNQA-Online` rejects $0.0$ doorways, admits `13.3 / 13.8 / 18.2` (`FixAnc`) and `13.1 / 12.9 / 18.5` (`RunCent`) doorway states per run, reaches Room 1 in `100.0%` of runs across all three regimes, and achieves `75.0% / 76.7% / 58.3%` (`FixAnc`, McNemar $p \le 1.5 \times 10^{-5}$, Wilcoxon $p \le 8.6 \times 10^{-9}$) and `91.7% / 85.0% / 60.0%` (`RunCent`, $p \le 1.9 \times 10^{-5}$).
3. *Descriptor dependence:* `CNQA-Online` beats `TopK (Raw)` under strong deception with $0.05\phi$ ($76.7\%$–$78.3\%, p \le 6.7 \times 10^{-8}$) or unscaled $1.0\times\phi$ ($53.3\%$–$60.0\%, p \le 0.0033$), matches `Dedup-Phi` on unsupervised `Online-PCA4` ($50\%/40\%, p \ge 0.43$), and lifts BlkNorm 14-bit states ($73.3\%/63.3\%$ Std/Dec, $p \le 2.1 \times 10^{-4}$ vs. `Nov`), while matching raw `TopK` ($26.7\%$–$28.3\%, p \ge 0.85$) under strong deception when clean $\phi$ is absent.

**Archive-reset `MiniGrid-DoorKey` wrapper (Figure 3(c), Figure 4(b)).**
We wrap Farama Foundation's official `MiniGrid-DoorKey-16x16-v0` and `8x8-v0` layout generators and step transitions [18] (`minigrid==3.3.0`, 50 runs, pure sparse goal reward $r = 0$ until goal, zero manual feature scaling) in a Go-Explore-style archive-reset harness: returning to an archived state restores the internal grid state, resets `step_count = 0`, disables episode truncation, and charges the archived shortest-path depth $c_i$ plus burst steps to an external step ledger ($T_{\mathrm{env}} = 40{,}000$ on `16x16`, $25{,}000$ on `8x8`). This evaluates archive-reset planning rather than standard episodic MiniGrid RL (whose time-discounted reward and horizon depend on elapsed episode steps). Native `pickup`/`drop` actions mint $\approx 1{,}480$ raw Room-0 states, collapsing raw `Nov` ($6\%$, `Rm-0` $95.3\%$), `Curiosity` ($0\%$), `TopK` ($6\%$), and `CVT32` on native 5D $\phi_5 = (x/W, y/H, \mathrm{dir}/3, \mathrm{has\_key}, \mathrm{door\_open})$ ($6\%$, $11/32$ occupied cells). Quality-blind `CNQA` ($\omega = 0$) exhibits both cap-overflow failure at $(\epsilon = 0.35, M_{\max} = 32)$ ($6\%$, Proposition 4.2(a)) and recovery at $\epsilon = 0.65, M_{\max} = 32$ ($28\%$ solve, $54\%$ unlock; McNemar $p = 0.0074$ vs. `Nov`/`TopK`/overflow, $p = 0.0034$ vs. `CVT`, $p = 1.2 \times 10^{-4}$ vs. `Curiosity`), $\epsilon = 0.35, M_{\max} = 64$ ($26\%$), or unscaled 7D raw state ($30\%$, $68\%$ unlock). Because the binary `door_open` jump ($1.0 > 0.35$) avoids stepping-stone rejection, `Dedup-5D` reaches $44\%$ ($p = 0.096$ vs. `CNQA`), confirming Theorem 4.1's generality across bounded coverings.

![Figure 4: Real-Environment alpha-Scans and Global ODE Attraction. Panel (a) shows Maze E2-Alpha across 60 runs per point: at B = 100, increasing alpha from 0.0 to 1.5 triggers Theorem 3.3, raising Room-0 share from 63.0% to 78.4% (Jonckheere-Terpstra p = 1.4e-10) and dropping solve rate from 90.0% to 65%-75% (p = 0.014). Panel (b) shows the archive-reset MiniGrid-DoorKey-8x8 wrapper across 50 runs per point: raising alpha drains macro frontier visits at B = 64 (387.5 to 297.2, p = 0.032) and B = 16 (372.1 to 284.6, p = 0.041), while CNQA remains invariant at 90% to 96% solve. Panel (c) shows Proposition 3.2 global L1 convergence at alpha = 0.5 from four extreme initial archives (delta_0, delta_100, bimodal, heavy-tail), all falling below 0.5% error by tau <= 6.](supplement/fig4.png)

*Figure 4. **Real-environment $\alpha$-scans and global ODE attraction.** (a) Maze `E2-Alpha` (60 runs/pt): $B = 100$ triggers Theorem 3.3 (`Rm-0` $63.0\% \to 78.4\%$, $p = 1.4 \times 10^{-10}$; solve $90.0\% \to 65\%$–$75\%$, $p = 0.014$). (b) Archive-reset `MiniGrid-8x8` wrapper (50 runs/pt): raising $\alpha$ drains frontier visits (`B=64`: $387.5 \to 297.2, p = 0.032$; `B=16`: $p = 0.041$) while `CNQA` holds $90\%$–$96\%$. (c) Proposition 3.2 $\ell^1$ error ($\alpha = 0.5$) falls below $0.5\%$ by $\tau \le 6$ from all four extreme initial distributions.*

**Action-replay $\alpha$-scans (Figure 4(a)–(b)) and L2-B symbolic synthesis.**
In the maze (60 runs/pt), $B = 4$ saturates already at $\alpha = 0$ (`Rm-0` $89\%$–$92\%$, $p \ge 0.15$), whereas $B = 100$ ($\tau = 6$, $\bar{n}_{\mathrm{fr}} = 2.13$) raises `Rm-0` $63.0\% \to 78.4\%$ (Jonckheere–Terpstra $p = 1.37 \times 10^{-10}$) and cuts solve rate $90.0\% \to 65\%$–$75\%$ ($p = 0.014$, McNemar $p = 0.049$; $B = 32$: $p = 3.8 \times 10^{-5}$), while `CNQA` holds $93\%$–$98\%$ ($p \ge 0.47$). On `MiniGrid-8x8` (50 runs/pt), raising $\alpha$ drains macro frontier visits at $B = 16$ ($372.1 \to 284.6$, $p = 0.041$) and $B = 64$ ($387.5 \to 297.2$, $p = 0.032$) while `CNQA` holds $90\%$–$96\%$ ($p = 0.48$); shallow frontier revisits ($\bar{n}_{\mathrm{fr}} \approx 0.96$) buffer solve rate ($p = 0.28$). On L2-B symbolic synthesis (60 runs; Appendix B, Figure 6), naive 20D-residual clustering trails `Indep@4` ($0.668$ vs. $0.738$ $R^2$), whereas 8D AST+residual `CNQA` matches `Indep@4` ($0.824/0.648$ vs. $0.822/0.666$) and confirms Lemma 3.1's sign (JT $p = 4.7 \times 10^{-11}$).

### 5.3 Layer 3: Dual-Family LLM Discovery and Zero-Replay Diagnostics

We run 10-seed evolutionary code discovery on one NVIDIA RTX PRO 6000 with `Qwen2.5-Coder-7B/1.5B` [41] and `Meta-Llama-3.1-8B/3.2-1B` [42] in a single SHA-256-immutability-verified pipeline ($\epsilon = 0.65, M_{\max} = 8, p_{\min} = 0.15, c_r = 0, \tau_g = 1$; Table 3). L3-B pairs two frontier models with six local-tweak auxiliaries on *Weighted Tardiness* (WT; ATC baseline [43] $-19.6$), *5D Multi-Dimensional Knapsack* (MKP), and non-monotonic *SetupTardiness* (`ST`, Table 4) using 8D descriptors $\phi(x)$.

**Diagnostic scope and resource accounting.** Two methodological qualifications govern all Layer 3 conclusions:
1. *Archive-internal metrics:* `s_pick` measures strong-model author origin, whereas `q20` and `q_pick_{>seed}` measure parent selection relative to *each method's own evolving archive*. Higher `q20` therefore reflects stronger archive-internal focus/elitism and does **not** establish superior discovery or comparable frontier quality across archives—which must be judged by held-out test scores.
2. *Model-size and token accounting:* Fixed teams (`+6xAux`) run 40 strong (7B/8B) + 120 auxiliary (1.5B/1B) calls (`30.4k–35.1k` prompt + `9.4k–13.6k` completion tokens per seed; $\approx 460\text{B}$ Qwen / $440\text{B}$ Llama parameter-calls). Emitter bandits (`Agent-Bandit*`, `ShinkaEvolve*`) match *total calls* (160) with comparable token totals (`34.7k–43.3k` prompt + `9.0k–12.7k` completion tokens), yet reallocate $93$–$103$ calls to the 7B/8B strong model ($\approx 790\text{B}$ Qwen / $867\text{B}$ Llama parameter-calls, roughly $1.7\times$–$2.0\times$ more parameter-weighted inference compute). Our `E3-CostMatch` control matches *strong-model call counts* ($100$ calls), not equal total FLOPs.

#### Table 2. Layer 3 Single-Source Cross-Family Heterogeneous Pollution (L3-B, 10 seeds, 95% CI, SHA-256 verified)

Unified pipeline ($c_r = 0, \tau_g = 1$; exact token means in Appendix C). Best fixed-team $+6\times\text{Aux}$ test score and `s_pick` in **bold**. $\dagger$: `CNQA-Online` beats `Nov`/`UCB`/`Island` on `s_pick` at Holm $p \le 0.023$ (Llama MKP raw $p \le 0.014$, Holm $0.055$–$0.068$) and beats all 6 non-elitist/bandit baselines on archive-internal `q20` at Holm $p \le 0.039$, with no significant test-score improvement over fixed-team baselines.

| Model Family | Method ($2\times\text{Str}$ / $+6\times\text{Aux}$) | Str/Tot (Tok) | WT Test Score (Seed $-106.6$) | WT `s_pick`/`q20` (%) | WT Jacc / Vendi | MKP Test Score (Seed $707.5$) | MKP `s_pick`/`q20` (%) | MKP Jacc / Vendi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Qwen2.5-Coder` (7B + 1.5B, 84%–95% valid) | $2\times\text{Str}$ Only (`Shared-Nov`) | 40/40 (12–14k) | $-18.64 \pm 1.67$ | 85.0 / 35.0 | 0.67 / 1.18 | $1118.5 \pm 145.4$ | 84.5 / 45.8 | 0.53 / 1.10 |
| | $+6\times\text{Aux}$ `Shared-Novelty` | 40/160 (41–45k) | $-19.12 \pm 1.46$ | 25.2 / 28.8 | 0.46 / 1.15 | $1135.6 \pm 108.0$ | 22.7 / 39.2 | 0.42 / 1.07 |
| | $+6\times\text{Aux}$ `Item-CellUCB` | 40/160 (41–46k) | $-22.31 \pm 4.60$ | 17.5 / 21.0 | 0.47 / 1.14 | $1113.6 \pm 75.2$ | 20.2 / 33.0 | 0.43 / 1.08 |
| | $+6\times\text{Aux}$ `Shared-Dedup` | 40/160 (41–46k) | $-22.88 \pm 3.96$ | 38.8 / 36.2 | 0.55 / 1.16 | $1157.3 \pm 102.6$ | 35.5 / 40.8 | 0.47 / 1.16 |
| | $+6\times\text{Aux}$ `Island-Migration` | 40/160 (41–46k) | $-21.83 \pm 9.99$ | 24.8 / 37.2 | 0.52 / 1.13 | **$1224.5 \pm 96.8$** | 22.5 / 40.0 | 0.45 / 1.09 |
| | $+6\times\text{Aux}$ `Shared-TopK` | 40/160 (41–46k) | **$-18.73 \pm 4.39$** | 51.8 / 89.5 | 0.50 / 1.16 | $1129.9 \pm 97.7$ | 50.5 / 89.8 | 0.44 / 1.12 |
| | $+6\times\text{Aux}$ `Progress-Gated` | 40/160 (41–46k) | $-19.00 \pm 1.96$ | 47.7 / 41.5 | 0.59 / 1.11 | $1196.0 \pm 98.3$ | 32.5 / 46.0 | 0.48 / 1.13 |
| | $+6\times\text{Aux}$ `CNQA-Online` (Ref.) | 40/160 (42–47k) | $-19.32 \pm 2.51$ | **54.2**$\dagger$ / 64.8 | 0.46 / 1.16 | $1135.7 \pm 103.8$ | **55.5**$\dagger$ / 76.5 | 0.45 / 1.11 |
| | *Emitter:* `Agent-Bandit*` | 97–101/160 (44–51k) | $-14.84 \pm 1.58$ | 62.3 / 33.1 | 0.55 / 1.18 | $1290.7 \pm 54.3$ | 65.4 / 33.8 | 0.46 / 1.13 |
| | *Emitter:* `ShinkaEvolve*` | 100–101/160 (44–50k) | $-14.98 \pm 1.75$ | 72.8 / 66.4 | 0.57 / 1.14 | $1320.4 \pm 59.7$ | 71.3 / 66.4 | 0.48 / 1.18 |
| `Meta-Llama-3.1` (8B + 3.2-1B, 63%–93% valid) | $2\times\text{Str}$ Only (`Shared-Nov`) | 40/40 (14–15k) | $-19.24 \pm 5.85$ | 86.5 / 38.2 | 0.70 / 1.17 | $1309.0 \pm 60.7$ | 86.5 / 40.5 | 0.56 / 1.14 |
| | $+6\times\text{Aux}$ `Shared-Novelty` | 40/160 (42–46k) | $-17.26 \pm 2.29$ | 25.8 / 38.5 | 0.60 / 1.15 | $1275.2 \pm 67.7$ | 30.0 / 35.8 | 0.54 / 1.09 |
| | $+6\times\text{Aux}$ `Item-CellUCB` | 40/160 (42–46k) | $-16.33 \pm 1.95$ | 17.2 / 23.2 | 0.60 / 1.16 | $1222.7 \pm 63.3$ | 23.2 / 25.5 | 0.55 / 1.10 |
| | $+6\times\text{Aux}$ `Shared-Dedup` | 40/160 (42–46k) | $-16.39 \pm 1.60$ | 39.8 / 36.2 | 0.66 / 1.20 | $1177.7 \pm 81.0$ | 38.5 / 40.8 | 0.56 / 1.15 |
| | $+6\times\text{Aux}$ `Island-Migration` | 40/160 (42–46k) | $-15.82 \pm 1.48$ | 24.0 / 38.2 | 0.62 / 1.15 | $1185.0 \pm 85.1$ | 29.5 / 38.0 | 0.52 / 1.10 |
| | $+6\times\text{Aux}$ `Shared-TopK` | 40/160 (42–46k) | $-14.67 \pm 1.57$ | 49.5 / 90.5 | 0.60 / 1.18 | $1252.8 \pm 79.1$ | 54.2 / 85.5 | 0.58 / 1.14 |
| | $+6\times\text{Aux}$ `Progress-Gated` | 40/160 (42–46k) | **$-14.05 \pm 1.78$** | 40.5 / 37.8 | 0.66 / 1.12 | **$1280.2 \pm 76.4$** | 43.5 / 41.8 | 0.56 / 1.15 |
| | $+6\times\text{Aux}$ `CNQA-Online` (Ref.) | 40/160 (43–46k) | $-19.85 \pm 5.68$ | **56.8**$\dagger$ / 62.3 | 0.60 / 1.18 | $1264.1 \pm 82.8$ | **54.5**$\dagger$ / 79.2 | 0.54 / 1.15 |
| | *Emitter:* `Agent-Bandit*` | 100–102/160 (49–54k) | $-13.18 \pm 0.83$ | 66.4 / 29.6 | 0.65 / 1.21 | $1312.2 \pm 41.5$ | 68.8 / 30.6 | 0.54 / 1.14 |
| | *Emitter:* `ShinkaEvolve*` | 101–103/160 (49–56k) | $-12.65 \pm 0.77$ | 71.0 / 71.1 | 0.65 / 1.18 | $1344.8 \pm 32.4$ | 84.2 / 72.7 | 0.58 / 1.17 |

![Figure 5: Layer 3 Single-Source Dual-Family LLM Discovery on Qwen2.5-Coder and Meta-Llama-3.1/3.2 across 10 seeds with 95% CI. Panel (a) shows frontier lineage pick rate s_pick across all 6 model-task pairs: adding 6 auxiliary models slashes s_pick from 83%-87% down to 17%-30% under Novelty, Item-CellUCB, and Island, while CNQA and TopK restore it to 46%-57%. Panel (b) shows relative test-score change versus 2xStr Only: emitter bandits (ShinkaEvolve* and Agent-Bandit*) lead (using ~2.5x more strong-model calls), while fixed-team Progress-Gated and TopK match or lead CNQA. Panel (c) shows the L3-C 2x2 conformity-vs-swamping control (91.8% to 98.5% valid): PeerBroadcast_Clean collapses behavioral Vendi to 1.06 with high Jaccard 0.701, whereas SingleParent_Polluted preserves Vendi at 1.14 while slashing s_pick to 23.2%.](supplement/fig5.png)

*Figure 5. **Layer 3 dual-family LLM discovery (`Qwen2.5-Coder`, `Meta-Llama-3.1/3.2`, 10 seeds, 95% CI).** (a) Frontier lineage `s_pick` across all 6 tasks. (b) Relative test score ($\Delta$ vs. $2\times\text{Str}$): emitter bandits lead while reallocating calls to larger models; fixed-team `Progress-Gated`/`TopK` match or lead `CNQA`. (c) L3-C $2\times 2$ control ($91.8\%$–$98.5\%$ valid; raw per-seed data in `results/l3c_2x2_control_and_l3a.json`): peer broadcast collapses `Vendi` ($1.06$); auxiliary swamping slashes `s_pick` ($23.2\%$) while preserving `Vendi` ($1.14$).*

**Swamping, archive-internal decoupling, and test-score outcomes (Table 2, Figure 5(a)–(b), Figure 7).**
Across all six model–task pairs, adding $+6\times\text{Aux}$ slashes `s_pick` from $83.2\%$–$86.5\%$ to $17.0\%$–$30.0\%$ ($p = 0.0020$) under `Nov`/`UCB`/`Island`. Pairing `s_pick` with `q_pick` distinguishes harmful dilution from helpful perturbation: on WT, `Nov` cuts both `s_pick` and `q_pick_{>seed}` ($50.0\% \to 27.2\%$ Qwen, $65.0\% \to 43.2\%$ Llama, $p = 0.0020$); on `ST`, `s_pick` drops ($83.2\% \to 24.3\%$ / $85.0\% \to 23.5\%$) while `q20` holds ($29.3\% \to 30.5\%$ / $31.2\% \to 32.8\%, p \ge 0.53$) as local numeric tweaks escape the $-25\,\mathrm{setup}$ trap ($-59.07 \to -39.50$ / $-43.08 \to -22.79$). Across all six tasks, `CNQA-Online` raises archive-internal `q20` ($53.5\%$–$79.2\%$) over all six non-elitist/bandit baselines (Holm $p \le 0.049$) and `s_pick` ($46.2\%$–$56.8\%$) over `Nov`/`UCB`/`Island` on 5/6 tasks (Holm $p \le 0.023$; Llama MKP raw $p \le 0.014$, Holm $0.055$–$0.068$), while `Shared-TopK` leads `q20` ($85.5\%$–$91.0\%$).

Critically, this archive-internal attention recovery **does not translate into held-out test-score gains** at $c_r = 0$ with near-unique minting ($\bar{n}_i \approx 1.15$; flat `E3-Alpha` `s_pick` $22\%$–$25\%$ and MKP $1087$–$1137, p \ge 0.52$; Figure 7(a)):
- *Shiftable call allocation:* `ShinkaEvolve*` ($100$–$103$ strong calls; using frozen code-embedding cosine rejection at $0.985$ with new-best override, Appendix C) leads 5/6 tasks (raw $p \le 0.020$ vs. `CNQA` on 5/6, Holm $p = 0.031$ on Qwen MKP and Llama WT) and ties `Agent-Bandit*` on Qwen WT ($-14.98$ vs. $-14.84$). Matching $2\times\text{7B}$ Only to $100$ strong calls (`E3-CostMatch`, Figure 7(c)) narrows both gaps (WT $p = 0.084/0.193$; MKP $p = 0.625/0.106$).
- *Fixed heterogeneous teams ($40/160$ strong calls):* zero-feature `Progress-Gated` leads 3/6 tasks (Llama WT/MKP, Qwen `ST`), `Shared-TopK` leads Qwen WT, `Island` leads Qwen MKP, and `Shared-Novelty` leads Llama `ST` (`CNQA` $-23.83$), with no significant `CNQA` test-score advantage (Holm $p \ge 0.078$). Over 60 rounds on Qwen MKP (Figure 7(b)), `Agent-Bandit*` ($1342.6$) and `ShinkaEvolve*` ($1328.7$) lead ($p \le 0.020$ vs. `CNQA`), while fixed-team `Progress-Gated` ($1307.7$) and `Shared-TopK` ($1266.8$) beat `Shared-Novelty` ($1242.3$), $2\times\text{7B}$ ($1230.5$), and fixed/annealed `CNQA-Online` ($1204.2/1203.9$, $p = 0.74$).

**L3-C $2\times 2$ control, frozen embeddings, and L3-A.**
All L3-C arms (`results/l3c_2x2_control_and_l3a.json`) maintain $91.8\%$–$98.5\%$ code validity (Figure 5(c)): `PeerBroadcast_Clean` anchors Qwen-7B (`Jacc` $0.701$, `Vendi` $1.06$, test $-60.14$), whereas `SingleParent_Polluted` preserves surface diversity (`Jacc` $0.500$, `Vendi` $1.14$) while cutting `s_pick` to $23.2\%$. Frozen LLM code embeddings degrade `CNQA` ($1104.4$ MKP, $-46.19$ `ST`); quality floor $\omega_{\min}$ lifts WT `q_pick_{>seed}` ($+14.3\%, p = 0.0020$) with neutral test scores ($p \ge 0.23$). Clean homogeneous teams (L3-A, Appendix C) do not collapse (`Island`/`Indep@4` lead).

---

## 6. Limitations, Observed Operational Regimes, and Conclusion

**Limitations and causal boundaries.**
1. *Theory:* Proposition 3.2 proves global $\ell^1$ attraction for the single-region fluid ODE; multi-region discrete concentration is audited numerically ($< 0.5\%$), and exact $\Theta(T^\rho)$ / $\rho = 1$ conservation statements hold under the stationary closure (Theorem 3.3(2a)), whereas arbitrary finite-support initializations yield $V_H(T) = T^{\rho + o(1)}$ (Theorem 3.3(2b)).
2. *Cross-domain confounding:* Comparing our spatial action-replay tasks ($c_r > 0$) against our LLM code-synthesis suite ($c_r = 0$) varies descriptors, mutation operators, reward sparsity, and emitter shiftability simultaneously. Thus we do **not** claim to have causally identified $c_r$ as the sole determinant of cross-domain selector rankings; return cost is causally isolated *within* Layer 1 E1.5 and unamortized vs. amortized Layer 2-A.
3. *Short-horizon LLM saturation and descriptor cost:* On 20-round LLM archives ($\bar{n}_i \approx 1.15$), swamping stems from the 3:1 emission ratio at $\alpha = 0$ rather than $\alpha > 0$ visit-count decay. Bounded quotienting requires a separable descriptor $\phi$ with $N_E^* + N_H^* \le M_{\max}$ (`Online-PCA4` and frozen embeddings degrade), incurs feature/cluster overhead, and does not beat simpler zero-feature baselines on short-horizon LLM test scores.

**Four observed operational regimes (empirical synthesis and design hypotheses).**
Synthesizing our controlled experiments suggests four practical regimes—presented as *empirically supported operating patterns and hypotheses for future controlled ablations* rather than a universal law:

1. *Action-replay search with clean or mildly deceptive proxies (L2-A Std/Dec):* zero-feature `Shared-TopK` with return amortization performs strongly (`91.7% / 83.3%`) without needing behavioral descriptors.
2. *Action-replay search with sparse or strongly deceptive proxies (L2-A Strong-Dec, archive-reset `MiniGrid-16x16`):* bounded $\phi$-covering with amortization is decisive; `CNQA-Online` retains doorway stepping stones rejected by matched-radius hard deduplication and recovers `58.3%–60.0%` (matched $\epsilon = 0.35$ maze) and `28%–30%` (`MiniGrid-16x16` vs. `0%–6%` raw/`TopK`).
3. *Zero-replay LLM discovery with shiftable call budgets (L3-B):* emitter bandits (`ShinkaEvolve*`, `Agent-Bandit*`) achieve the highest test scores by concentrating calls on stronger emitters (at $\sim 1.7\times$–$2.0\times$ higher parameter-weighted inference compute).
4. *Zero-replay LLM discovery with fixed heterogeneous teams (L3-B 20/60 rounds):* zero-feature `Progress-Gated` and `Shared-TopK` match or outperform `CNQA-Online` on unseen test scores, while `CNQA-Online` elevates archive-internal lineage and quality-frontier selection.

---

## 7. Reproducibility, Verification Tiers, Licensing, and AI Use

**Transparent 3-tier verification (`python3 verify_all_claims.py`, `< 3` seconds).** Extract `supplement.zip` and run `python3 verify_all_claims.py` (Python 3 standard library only; installing `numpy` additionally enables live SHA-256 benchmark reconstruction). We distinguish three levels of checks:
- **Tier A (Fresh live computations reproduced from scratch during verification):** Lemma 3.1 fixed points, telescoping identities, exact critical bonuses ($10.00 / 25.35 / 67.66 / 186.10$), a live 450-point curvature grid ($F_\alpha F''_\alpha / (F'_\alpha)^2 > 2$), a live pure-Python RK4 integration of Proposition 3.2's cooperative tail sandwich ($\alpha = 0.5$, extreme $\delta_0$ and $\delta_{45}$ archives), a live burst-horizon transition simulation for Proposition 4.2(b), a static AST import-closure check over all 23 modules in `code/` (0 missing local imports, 0 path placeholders), and—when `numpy` is present—fresh instantiation + adversarial mutation testing of all three Layer 3 benchmark classes verifying live SHA-256 hashes (`310ea4d28a1d7bce`, `80c766ac899da5b5`, `ab6504807a37701d`). Running `python3 code/recompute_audit.py` additionally performs an independent pure-Python 30-seed Monte Carlo check of E1.1 and E1.4.
- **Tier B (Live statistical recomputations from retained per-seed raw arrays):** Recomputes means, 95% CIs, exact two-sided paired Wilcoxon $p$-values, 8-way Holm–Bonferroni subsets, and exact McNemar $p$-values directly from `results/layer3_per_seed_compact.json` (all 66 unified LLM arms, including token counts and generated `best_code`), `results/l3c_2x2_control_and_l3a.json` (complete L3-C $2\times 2$ control + L3-A runs), `results/rstation_v2_maze_doorway_audit.json` (60-run matched-radius $\epsilon = \delta = 0.35$ doorway mechanism audit), `results/routeA_l2a_topk_boundary.json`, and `results/routeA_e3_minigrid*.json`.
- **Tier C (Integrity checks on retained full-suite summaries and PNG files):** Verifies structural integrity of the retained 8,000-point curvature audit (`results/phase1_math_audit.json`), full 4-$\alpha \times$ 4-init RK4 summary (`results/routeA_theory_audit.json`), E1.5 amortization summary, and PNG headers of `fig1.png`–`fig7.png`; these checks inspect retained artifacts rather than re-running the full CPU/GPU suites or re-rendering figures.

**Scope of retained artifacts and full reproduction hardware.** To stay strictly below rStation's 2,000,000-byte expanded supplement cap (ours is 1.57 MB expanded / 558 KB compressed), `results/layer3_per_seed_compact.json` retains every arm's per-seed test/attention arrays, checkpoints, token statistics, and representative generated `best_code`, while omitting verbose per-round parent-selection transcripts; full recording logic resides in `code/routeA_layer3_unified_gpu.py` and `code/layer3_v2_icml.py`. Full CPU reproduction of Layers 1–2 requires `numpy`, `scipy`, `minigrid==3.3.0`, and `gymnasium==1.4.0` ($\sim 15$ min on 8 CPU cores; `code/rstation_v2_maze_doorway_audit.py` runs in $8.4$ s). Full GPU reproduction of all 66 Layer 3 arms ran in BF16 on one NVIDIA RTX PRO 6000 (96 GB) in $94.4$ min using open weights (`Qwen2.5-Coder-7B/1.5B-Instruct`, `Meta-Llama-3.1-8B-Instruct`, `Llama-3.2-1B-Instruct`). Code is licensed under MIT; logs and figures under CC-BY-4.0.

**AI Use Statement.** Generative AI tools assisted with literature organization, proof exploration, simulation and verification scripting, plotting, data analysis, and manuscript editing under human-directed protocols. Every mathematical derivation, script, benchmark execution, statistical test, figure, and table was checked against deterministic scripts and inspected logs.

---

## Appendix A. Complete Mathematical Proofs

### A.1 Proof of Lemma 3.1 (Mean-Field ODE, Super-Linearity, and Exact MLRP Monotonicity)

Let $m_k(V)$ denote the mean-field density of items in an open-ended region ($M_r = \infty$, birth rate $\lambda_r \in (0, 1]$) with visit count $k \in \mathbb{Z}_{\ge 0}$ after $V$ visits, and $W(V) = \sum_{k=0}^\infty m_k(V)(1+k)^{-\alpha}$. The mean-field fluid-limit ODE (Equation (A.1)) is

$$
\frac{dm_0}{dV} = \lambda_r - \frac{m_0 \cdot 1^{-\alpha}}{W(V)}, \qquad
\frac{dm_k}{dV} = \frac{m_{k-1} k^{-\alpha} - m_k (1+k)^{-\alpha}}{W(V)} \quad (k \ge 1).
$$

Substituting the self-similar equilibrium ansatz $m_k(V) = \lambda_r \pi_k V$ and $W(V) = c V$ yields $\pi_0 = \frac{c}{c+1}$ and $\pi_k = \pi_{k-1} \frac{k^{-\alpha}}{c + (1+k)^{-\alpha}}$ ($k \ge 1$). With $a_j := \frac{1}{1 + c j^\alpha}$, induction gives $\pi_k = (1 - a_{k+1}) \prod_{j=1}^k a_j$. Since $\sum_{j=1}^\infty (1 - a_j) = \infty$, $\prod_{j=1}^\infty a_j = 0$ and $\sum_{k=0}^\infty \pi_k = 1$. Moreover $\pi_k (1+k)^{-\alpha} = c \prod_{j=1}^{k+1} a_j$, yielding

$$
\frac{1}{\lambda_r} = \sum_{m=1}^{\infty} \prod_{j=1}^{m} \frac{1}{1 + c j^\alpha} =: F_\alpha(c).
$$

Strict monotonicity of $F_\alpha(c)$ from $\infty$ to $0$ yields a unique root $c(\lambda_r, \alpha)$; at $\alpha = 0$, $c(\lambda_r, 0) = \lambda_r$; as $\lambda_r \to 0^+$, integral approximation of $\prod_{j=1}^m (1 + c j^\alpha)^{-1} \sim \exp(-\frac{c}{1+\alpha} m^{1+\alpha})$ gives the stated Gamma asymptotic.

**Global super-linearity ($c(\lambda,\alpha)/\lambda$ strictly increasing in $\lambda$ for $\alpha > 0$).**
Setting $p_0 := 1$ and $p_m(c,\alpha) := \prod_{j=1}^m (1 + c j^\alpha)^{-1}$, the telescoping identity $p_{m-1} - p_m = c m^\alpha p_m$ yields $\sum_{m=1}^\infty m^\alpha p_m = 1/c$. Defining $q_m(c) := p_m(c,\alpha)/F_\alpha(c)$ gives $\lambda(c)/c = \mathbb{E}_{q(c)}[M^\alpha]$. Because $q_{m+1}(c)/q_m(c) = (1 + c(m+1)^\alpha)^{-1}$ is strictly decreasing in $c > 0$, $\{q(c)\}$ obeys strict decreasing MLRP, so $\lambda(c)/c$ decreases strictly in $c$ and $c(\lambda,\alpha)/\lambda$ increases strictly in $\lambda \in (0, 1]$.

**Strict monotonicity of $c(\lambda_E,\alpha)/c(\lambda_H,\alpha)$ in $\alpha$.**
With $S_j(c,\alpha) := \sum_{m=j}^\infty p_m(c,\alpha)$ and $w_j(c,\alpha) := \frac{j^\alpha}{1 + c j^\alpha} S_j(c,\alpha) > 0$, implicit differentiation of $F_\alpha(c(\lambda,\alpha)) = 1/\lambda$ gives $\frac{\partial \ln c(\lambda,\alpha)}{\partial \alpha} = -\mathbb{E}_{W(c,\alpha)}[\ln J]$ where $P_{c,\alpha}(J = j) \propto w_j(c,\alpha)$. Since

$$
\frac{w_{j+1}(c,\alpha)}{w_j(c,\alpha)} = \frac{j^{-\alpha} + c}{(j+1)^{-\alpha} + c} \cdot \frac{S_{j+1}(c,\alpha)}{S_j(c,\alpha)},
$$

the first factor is non-increasing in $c$ and the second factor equals $(1 + p_j(c)/S_{j+1}(c))^{-1}$ with $S_{j+1}(c)/p_j(c) = \sum_{k=1}^\infty \prod_{r=j+1}^{j+k} (1 + c r^\alpha)^{-1}$ strictly decreasing in $c > 0$. Thus $w_{j+1}/w_j$ strictly decreases in $c$; $\lambda_E > \lambda_H \implies c_E > c_H$ gives strict MLRP dominance of $P_{c_H,\alpha}$ over $P_{c_E,\alpha}$, hence $\frac{\partial}{\partial \alpha} \ln(c(\lambda_E,\alpha)/c(\lambda_H,\alpha)) = \mathbb{E}_{W(c_H,\alpha)}[\ln J] - \mathbb{E}_{W(c_E,\alpha)}[\ln J] > 0$. $\square$

### A.2 Proof of Proposition 3.2 (Global Attraction via Cooperative Tail Sandwich)

Let $m_k(V) \ge 0$ solve Equation (A.1) from $V_0 > 0$ with $N_0 := \sum_{k=0}^{K_0} m_k(V_0) > 0$ and $m_k(V_0) = 0$ for $k > K_0$. Conservation gives $N(V) = N_0 + \lambda_r(V - V_0)$. Define $p_k(V) := m_k(V)/N(V)$, $\mu_k := (1+k)^{-\alpha}$, $\tau := \ln(N(V)/N_0) \in [0, \infty)$, and $c(p) := \lambda_r \sum_{j=0}^\infty \mu_j p_j = \frac{\lambda_r}{N(V)} W(V)$. For survival tails $S_k(\tau) := \sum_{j=k}^\infty p_j(\tau)$ ($S_0 \equiv 1$, $\Delta_j := \mu_{j-1} - \mu_j \ge 0$), telescoping yields the exact autonomous ODE (Equation (A.2)):

$$
\frac{dS_k}{d\tau} = -S_k + \frac{\mu_{k-1}(S_{k-1} - S_k)}{c(S)} =: G_k(S) \quad (k \ge 1), \qquad c(S) = \lambda_r\!\left(1 - \sum_{j=1}^\infty \Delta_j S_j\right).
$$

**Case $\alpha = 0$.** Here $c(S) \equiv \lambda_r$, $S_k^* = (1+\lambda_r)^{-k}$, and $e_k := S_k - S_k^*$ obeys $\frac{d}{d\tau}\sum_{k=1}^\infty |e_k| \le -\sum_{k=1}^\infty |e_k|$, so $\|p(\tau) - \pi^*\|_1 \le 2 e^{-\tau}\|S(0) - S^*\|_1 \to 0$.

**Case $\alpha > 0$: Step 1 (Short-time lower bound and super-exponential tail decay).**
Since $c(0) \ge \lambda_r (1+K_0)^{-\alpha} > 0$, $\Delta_k \le \Delta_1 = 1 - 2^{-\alpha}$, and $\sum_{k=1}^\infty \mu_{k-1} p_{k-1} = c/\lambda_r$, we have $\frac{dc}{d\tau} \ge -(1 - 2^{-\alpha}) > -1$. Setting $\tau_0 := c(0)/4 > 0$ yields $c(\tau) \ge \frac{3}{4} c(0) =: c_{\min} > 0$ on $[0, \tau_0]$, ensuring a unique $C^1$ solution on $[0, \tau_0]$ with: (a) $S_k(\tau_0) \le S_1(\tau_0) = 1 - p_0(\tau_0) =: \eta < 1$, and (b) by induction on $m \ge 1$ using $\dot{S}_{K_0+m} \le \frac{(K_0+m)^{-\alpha}}{c_{\min}} S_{K_0+m-1}$,

$$
S_{K_0 + m}(\tau_0) \le \frac{(1/3)^m}{m!} \prod_{r=1}^m (K_0 + r)^{-\alpha}.
$$

**Step 2 (Exact supersolution family and bracketing at $\tau_0$).**
For any $\epsilon > 0$, $S_k^{(\epsilon)} := \prod_{j=1}^k (1 + \epsilon j^\alpha)^{-1}$ satisfies $\mu_k p_k^{(\epsilon)} = \epsilon S_{k+1}^{(\epsilon)}$ and the exact identities

$$
c(S^{(\epsilon)}) = \lambda_r \epsilon F_\alpha(\epsilon), \qquad G_k(S^{(\epsilon)}) = S_k^{(\epsilon)}\!\left(\frac{1}{\lambda_r F_\alpha(\epsilon)} - 1\right) \quad (k \ge 1).
$$

Every $\epsilon \in (0, c^*)$ gives $c(S^{(\epsilon)}) > \epsilon > 0$ and $G_k(S^{(\epsilon)}) < 0$ for all $k \ge 1$. For $\epsilon \in (0, 1]$, $1 + \epsilon j^\alpha \le (1+\epsilon) j^\alpha$ implies $\frac{S_{K_0+m}(\tau_0)}{S_{K_0+m}^{(\epsilon)}} \le \frac{2/3}{S_{K_0}^{(\epsilon)}}$; choosing $\epsilon \in (0, \min(1, c^*))$ with $S_{K_0}^{(\epsilon)} \ge \max(\eta, 2/3)$ gives $0 \le S_k(\tau_0) \le S_k^{(\epsilon)}$ for all $k \ge 1$.

**Step 3 (Order-preserving flow comparison and Scheffé convergence).**
On the closed convex box $\mathcal{B}_\epsilon := \{S : 1 \ge S_1 \ge S_2 \ge \dots \ge 0,\; S_k \le S_k^{(\epsilon)}\}$, $c(S) \ge c(S^{(\epsilon)}) =: c_\epsilon > 0$ and $G$ is globally $\ell^\infty$-Lipschitz. For $0 < h < (1 + c_\epsilon^{-1})^{-1}$, the Euler map $T_h(S) := S + h G(S)$ maps $\mathcal{B}_\epsilon \to \mathcal{B}_\epsilon$ and preserves coordinatewise order: for $S \le \tilde{S}$ in $\mathcal{B}_\epsilon$,

$$
(T_h(\tilde{S}))_k - (T_h(S))_k \ge \left(1 - h - \frac{h \mu_{k-1}}{c(S)}\right)(\tilde{S}_k - S_k) + \frac{h \mu_{k-1}}{c(S)}(\tilde{S}_{k-1} - S_{k-1}) \ge 0.
$$

Passing to the flow limit $\Phi_t(S) = \lim_{n\to\infty} T_{t/n}^n(S)$ gives monotone coordinatewise trajectories $\underline{S}(t) := \Phi_t(0) \nearrow \underline{S}^\infty$ and $\overline{S}(t) := \Phi_t(S^{(\epsilon)}) \searrow \overline{S}^\infty$ satisfying $0 \le \underline{S}_k(t) \le S_k(\tau_0+t) \le \overline{S}_k(t) \le S_k^{(\epsilon)}$. Dominated convergence forces $G_k(\underline{S}^\infty) = G_k(\overline{S}^\infty) = 0$ for all $k \ge 1$, and Lemma 3.1's uniqueness forces $\underline{S}^\infty = \overline{S}^\infty = S^*$. Hence $p_k(\tau) \to \pi_k^*$ pointwise, Scheffé's lemma gives $\|p(\tau) - \pi^*\|_1 \to 0$, and $W(V)/V = \frac{N(V)}{\lambda_r V} c(p(\tau)) \to c^*$. $\square$

### A.3 Proof of Theorem 3.3 (Separating Stationary Closure from General-Initialization Asymptotics)

In the coupled fluid ODE, $\frac{dV_H}{dt} = \frac{W_H(V_H)}{W_H(V_H) + W_E(V_E)}$ and $V_H + V_E = t$.
1. **Choke-point frontier ($M_H < \infty, \lambda_H = 0$, arbitrary finite-support initialization in $E$).** Intra-region count decay equalizes visits across the $M_H$ frontier items to $n_i = V_H/M_H + O(1)$, so $W_H(V_H) = (1 + o(1)) B M_H^{1+\alpha} V_H^{-\alpha}$. Since $V_E(t) \to \infty$, Proposition 3.2 yields $W_E(V_E) = (c_E + o(1)) V_E$ ($c_E := c(\lambda_E,\alpha)$). Therefore $W_H/W_E \to 0$, forcing $V_E(t) = (1 - o(1)) t$ and $\frac{dV_H}{dt} = (1 + o(1)) \frac{B M_H^{1+\alpha}}{c_E} V_H^{-\alpha} t^{-1}$. Separating variables and integrating from $t_0$ to $T$ gives $\frac{V_H(T)^{1+\alpha} - V_H(t_0)^{1+\alpha}}{1+\alpha} = \int_{t_0}^T (1 + o(1)) \frac{B M_H^{1+\alpha}}{c_E t} dt = (1 + o(1)) \frac{B M_H^{1+\alpha}}{c_E} \ln T$ (by L'Hôpital's rule, since $\int_{t_0}^T o(1) t^{-1} dt = o(\ln T)$), proving exact asymptotic equivalence in Part 1 without assuming exact stationary initialization.
2. **Open-ended two-region dynamics ($M_H = \infty, \lambda_E > \lambda_H > 0$).**
   - *(a) Stationary closure:* Under $W_r(V_r) \equiv b_r c_r V_r$, $\frac{dV_H}{dV_E} = \rho \frac{V_H}{V_E}$ integrates exactly to $V_H(t) = C_0 V_E(t)^\rho$. For $\rho < 1$, $V_E \sim t$ gives $V_H(t) = \Theta(t^\rho)$ and $P_t(H) = \Theta(t^{-(1-\rho)})$; for $\rho > 1$, $V_H \sim t$ gives $V_E(t) = \Theta(t^{1/\rho})$; at $\rho = 1$, $V_H(t)/V_E(t) \equiv C_0$ is conserved.
   - *(b) Arbitrary finite-support initialization via Proposition 3.2:* Given any $\delta \in (0, 1)$, once $V_E(t), V_H(t)$ exceed $V_\delta$, Proposition 3.2 ensures $(1 - \delta) \rho \le \frac{d\ln V_H}{d\ln V_E} \le (1 + \delta)\rho$. Integrating from $t_\delta$ to $T$ yields $C_\delta^- V_E(T)^{(1-\delta)\rho} \le V_H(T) \le C_\delta^+ V_E(T)^{(1+\delta)\rho}$. If $\rho < 1$, choosing $\delta < (1-\rho)/(2\rho)$ ensures $(1+\delta)\rho < 1$, forcing $V_H(T)/V_E(T) \to 0$, hence $V_E(T) \sim T$ and $(1-\delta)\rho \le \liminf \frac{\ln V_H(T)}{\ln T} \le \limsup \frac{\ln V_H(T)}{\ln T} \le (1+\delta)\rho$; letting $\delta \to 0^+$ proves $V_H(T) = T^{\rho + o(1)} = o(T)$ and $P_T(H) = \frac{W_H}{W_H+W_E} = T^{-(1-\rho) + o(1)} \to 0$. Symmetrically, $\rho > 1$ yields $V_E(T) = T^{1/\rho + o(1)} = o(T)$.
   - *(c) Critical bonus:* Monotonicity and $(\lambda_E/\lambda_H)^{1+\alpha}$ scaling of $B_{\mathrm{crit}}(\alpha)$ follow directly from Lemma 3.1.
3. **Finite-capacity saturation:** When $T \gg M_E/\lambda_E$, $W_r(V_r) \sim b_r M_r^{1+\alpha} V_r^{-\alpha}$, giving $\frac{dV_H}{dV_E} \sim B(M_H/M_E)^{1+\alpha}(V_E/V_H)^\alpha$ and $V_H/V_E \to B^{1/(1+\alpha)} M_H/M_E$. $\square$

### A.4 Proofs of Proposition 3.5, Theorems 3.6–3.7, Proposition 3.9, Theorem 4.1, Proposition 4.2, and Remark 4.3

**Proposition 3.5.** For $K$ identical stateless agents drawing sequentially from $\mathcal{A}(t)$ with $c_r = 0$, the agent index drops out of the Markov kernel, yielding the same trajectory law as $K = 1$.

**Theorem 3.6.** Under stationary closure, each isolated archive achieves $f(T/K)$ frontier visits, totaling $K f(T/K)$ vs. $f(T)$ for `Shared@K`. On an $m$-stage chain ($m \ge 2$) under $f(T/K) \gg m$, $q_H f(T) \ll 1$, and $K(q_H f(T/K))^m/m! \ll 1$, $\Pr(\mathrm{Bin}(n,q_H) \ge m) \sim (q_H n)^m/m!$ and $1 - (1-p)^K \sim K p$, yielding $S_{\mathrm{ind}}/S_{\mathrm{shr}} \sim K (f(T/K)/f(T))^m$, which evaluates to $\Theta(K^{1-m})$ in Phase I, $\Theta(K^{1-m\rho})$ (or $\Theta(K[\ln(T/K)/\ln T]^{m/(1+\alpha)})$) in Phase II, and $S_{\mathrm{shr}}, S_{\mathrm{ind}} \to 0$ in Phase III.

**Theorem 3.7.** All $K_0$ frontier agents and $k = K_{\mathrm{add}}$ auxiliaries update the shared easy histogram $\{m_k\}$. In round $s \in [0, B_{\mathrm{agent}}]$ with $p = P_s(H)$, easy visits occur at rate $K_0(1-p)+k$ with mixed birth probability $\bar{\lambda}_E(p) = \frac{K_0(1-p)\lambda_E + k\lambda_E'}{K_0(1-p)+k}$, yielding $W_E(s) \sim W_0 + g(k)s$ near $p \to 0^+$. Integrating $\frac{dV_H}{ds} = \frac{K_0 W_H(V_H)}{W_H(V_H)+W_E(s)}$ yields Part 1 for $\lambda_H = 0$ and the boundary index $\tilde{\rho}(k)$ in Part 2 for $\lambda_H > 0$, with interior equilibrium $p^* \in (0, 1)$ solving $K_0 B c(\lambda_H,\alpha)(1-p^*) = [K_0(1-p^*)+k] c(\bar{\lambda}_E(p^*),\alpha)$ whenever $\tilde{\rho}(k) > 1$. For $\lambda_E' \ge \lambda_E$, $g(k)$ increases strictly to $\infty$; for $\lambda_E' < \lambda_E$, $g'(0) = c(\lambda_E,\alpha) + (\lambda_E' - \lambda_E) c'(\lambda_E,\alpha) < 0$ whenever $\lambda_E'/\lambda_E < 1 - c/(\lambda_E c')$ (non-empty by Lemma 3.1). Since $\lambda''(c) = \frac{2(F'_\alpha)^2 - F_\alpha F''_\alpha}{F_\alpha^3}$, $c(\lambda,\alpha)$ is strictly convex iff $F_\alpha F''_\alpha / (F'_\alpha)^2 > 2$, implying perspective convexity $g''(k) = \frac{K_0^2(\lambda_E'-\lambda_E)^2}{(K_0+k)^3} c''(\bar{\lambda}_E(k),\alpha) > 0$ for $\lambda_E' \ne \lambda_E$, hence a unique positive root for $\rho_0 > 1$, $0$ or $2$ roots for $\rho_0 < 1$, and strict sub-additivity by Jensen's inequality.

**Proposition 3.9.** (1) Splitting $T$ evenly leaves $T/K$ per agent, giving the continuous ($T/K > c_H$) and discrete ($\lfloor T/K \rfloor \ge c_H + 1$) cliffs. (2) Maximizing $R_r(\tau) = G_r(1 - e^{-\mu_r\tau})/(c_r + \tau)$ gives $e^{\mu_r\tau_r^*} = 1 + \mu_r(c_r + \tau_r^*)$ [40], $\tau_r^* \sim \sqrt{2c_r/\mu_r}$ as $\mu_r c_r \to 0$, and $R_r(\tau_r^*)/R_r(1) = \frac{\mu_r(c_r+1)}{1-e^{-\mu_r}} e^{-\mu_r\tau_r^*} = \Theta(1 + \min(c_r, 1/\mu_r))$ on $c_r \ge 1$ or $\mu_r \le 1$.

**Theorem 4.1, Proposition 4.2, and Remark 4.3.** Distinct anchors in $\mathcal{X}_E$ and $\mathcal{X}_H$ form $\epsilon$-packings, so $M_E \le N_E^*$ and $M_H \le N_H^*$. Under $\epsilon$-separation and $M_{\max} \ge N_E^* + N_H^*$, overflow never triggers for any easy birth rate $\lambda_E$ or easy-only auxiliary count $K_{\mathrm{add}}$, preserving at least one pure frontier cluster $G_H$ for all $t \ge t_0$. Each excursion executed by a *frontier-capable* agent after $t_0$ selects $G_H$ with probability $\ge p_{\min}/(M_E + M_H)$, executes at least $\tau_{\min}$ frontier steps, and consumes at most $C_{\max}$ frontier-capable budget, yielding at least $T_{\mathrm{cap}}'/C_{\max}$ frontier-capable excursions and Theorem 4.1's displayed $\Omega(T_{\mathrm{cap}}')$ bound (note that easy-only auxiliaries contribute zero to $T_{\mathrm{cap}}'$ and zero to $V_H$, while their insertions into $\mathcal{A}_E$ cannot create more than $N_E^*$ easy clusters or contaminate $G_H$). For Proposition 4.2(a), the counterexample $\epsilon = 1, \mathcal{X}_E = \{0\}, \mathcal{X}_H = \{0.5, 3\}$ shows separation failure does not force universal collapse, while the $M_{\max} = 3$ witness in Appendix B shows failure of either condition destroys Theorem 4.1's worst-case purity guarantee. For Proposition 4.2(b), we prove by induction on excursion index $t \ge 0$ that $\mathcal{A}_t = \mathcal{A}_0$ and $\mathcal{S}_H$ is never visited under hard deduplication without a global-best override. The base case $t = 0$ holds because $\mathcal{A}_0 \cap \mathcal{S}_H = \emptyset$. Assume $\mathcal{A}_t = \mathcal{A}_0$. Excursion $t + 1$ starts at some $a \in \mathcal{A}_0$ and takes at most $\tau_{\max}$ steps; by the archive-covered $\tau_{\max}$-horizon cut hypothesis, every state $s$ visited along this trajectory satisfies both $s \notin \mathcal{S}_H$ and $s \in \mathcal{B}_\delta(\mathcal{A}_0)$, i.e., $\min_{z \in \mathcal{A}_0} \|\phi(s) - \phi(z)\| \le \delta$. Hence hard deduplication deterministically rejects every newly visited state $s$, giving $\mathcal{A}_{t+1} = \mathcal{A}_0$ and completing the induction. Under fixed-anchor $\epsilon$-ball quotienting, Algorithm 1 admits newly visited states inside $\mathcal{B}_\delta(\mathcal{A}_0)$ into their nearest existing cluster instead of discarding them; thus along any finite graph path $a_0 \to s_1 \to \dots \to s_L \in \mathcal{S}_H$, each successive vertex can be archived and reset with positive probability (subject to intra-cluster dilution before $\mathcal{S}_H$ is reached). Remark 4.3 follows by solving $\omega_{\mathrm{loc}}(t)(1 - \tilde{Q}_0) < \Delta_{\mathrm{UCB}}(t)$ for $\mathrm{stall}_{\mathrm{loc}}$, noting $p_{\min} > 0 \implies \Delta_{\mathrm{UCB}}(t) \to 0$. $\square$

---

## Appendix B. Audits, Complete Hyperparameters, and Layer 1–2 Specifications

**Numerical and witness audits.**
1. *Lemma 3.1 & Proposition 3.2:* $0$ monotonicity violations ($55 \times 7$ grid), MLRP derivative error $1.18 \times 10^{-9}$, telescoping error $6.66 \times 10^{-16}$; curvature $F_\alpha F''_\alpha/(F'_\alpha)^2 > 2$ holds on $450/450$ live points and $8{,}000/8{,}000$ stored points (min $2.0084$ at $\alpha = 0.05, \lambda = 1.0$). Full RK4 across $\alpha \in \{0.0, 0.5, 1.0, 1.5\}$ confirms supersolution identities to $\le 7.2 \times 10^{-16}$, $0$ order violations across four extreme inits ($\delta_0, \delta_{100}$, bimodal, heavy-tail), $\ell^1 < 0.5\%$ by $\tau \le 6$, and $\le 1.23 \times 10^{-5}$ (envelope gap $\le 8.42 \times 10^{-6}$) at $\tau = 12$.
2. *Theorem 3.7:* E1.4 mixed-birth slope matches MC within $0.49\%$ across $K_{\mathrm{add}} \in \{1, 2, 4, 8, 16\}$ ($+0.43\%$ vs. $+24.08\%$ under naive additive slope at $\alpha = 1, \lambda_E = 0.1, \lambda_E' = 0.8$); visit-burn ($K_0 = 2, \lambda_E = 0.5, \lambda_E' = 0.05, \alpha = 1.0$) matches MC within $1.23\%$ ($g(0) = 0.4614$, dip $g(10) = 0.2519$, recovery $g(100) = 0.5138$), with supercritical root $111.10$ ($\rho_0 = 1.2$) and subcritical roots $\{2.72, 45.00\}$ ($\rho_0 = 0.7$).
3. *Theorem 4.1 cap tightness:* with $\epsilon = 1.0$, $\mathcal{X}_E = \{(0, 100)\} \cup \{x \in \mathbb{R}^2 : \|x\|_2 \le 0.5\}$ ($N_E^* = 2$) and $\mathcal{X}_H = \{(1.6, 0), (-1.6, 0)\}$ ($N_H^* = 2$, separation $1.1 > 1.0$), $M_{\max} = 3$ leaves $0$ pure frontier clusters, whereas $M_{\max} = 4$ yields $2$.
4. *Proposition 3.9:* $R_r(\tau_r^*)/R_r(1) \in [0.32, 1.57] \times \min(c_r, 1/\mu_r)$ on $c_r \ge 5, \mu_r \le 1$.

**Algorithm 1 definitions and master hyperparameter specification.**
Cluster qualities are min-max normalized as $\tilde{Q}_j = (Q_j - \min_k Q_k) / \max(10^{-6}, \max_k Q_k - \min_k Q_k)$ when $\omega_0 > 0$ (else $0$). Within each $K$-agent parallel batch, $\mathrm{inflight}_j$ starts at $0$ and increments by $\Delta_{\mathrm{infl}}$ upon selection. Verified gain $\Delta_{\mathrm{verified}}$ excludes raw archive births: breakthrough count in L1; $2\max(0, s_{\mathrm{proxy}} - s_{\mathrm{best}})$ in L2-A; $\max(0, (\mathrm{MSE}_{\mathrm{best}} - \mathrm{MSE}_{\mathrm{new}})/\mathrm{Var}(y_{\mathrm{dev}}))$ in L2-B; and $\min\!\big(4.0, \max(0, (s_{\mathrm{dev}} - s_{\mathrm{best}})/\max(5.0, 0.15|s_{\mathrm{seed}}|))\big)$ in L3.

#### Table 3. Master `CNQA-Online` Hyperparameter Specification Across Layers 1–3

| Layer / Benchmark | $\epsilon$ | $M_{\max}$ | $p_{\min}$ | $\omega_0$ | $\omega_{\min}$ | $\kappa_s$ | $\nu_0$ | $\kappa_0$ | $\beta$ | $\alpha$ | $\Delta_{\mathrm{infl}}$ | $b_i^{\mathrm{local}}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| L1 E1.2 / E1.6 | 0.60 | 16 | 0.25 | 0 | 0 | — | 0.5 | 5–50 | 1.0 | 0.5 | 1.0 | $b_r$ |
| L1 E1.5 (Unified) | oracle 2-cl | 2 | 0.25 | 0 | 0 | — | 0.5 | 50.0 | 1.0 | 0.5 | 1.0 | $b_r$ |
| L2-A ($0.05\phi$, Floored) | 0.28 | 24 | 0.25 | 0.40 | 0.10 | 6.0 | 0.5 | 20.0 | 1.0 | 0.5 | 25.0 | $1 + 3 s_i$ |
| L2-A (Unsc. $1.0\times\phi$, Flr) | 0.28 / 0.35 | 24 | 0.25 | 0.40 | 0.10 | 6.0 | 0.5 | 20.0 | 1.0 | 0.5 | 25.0 | $1 + 3 s_i$ |
| L2-A (`Online-PCA4`, Flr) | 1.20 | 24 | 0.25 | 0.40 | 0.10 | 6.0 | 0.5 | 20.0 | 1.0 | 0.5 | 25.0 | $1 + 3 s_i$ |
| L2-A (Raw / BlkNorm 14b, Flr) | 0.28 / 0.60 | 24 | 0.25 | 0.40 | 0.10 | 6.0 | 0.5 | 20.0 | 1.0 | 0.5 | 25.0 | $1 + 3 s_i$ |
| L2-MG (`MiniGrid` 5D / 7D, $\omega=0$) | 0.65 / 0.55 | 32 | 0.25 | 0 | 0 | — | 0.5 | 20.0 | 1.0 | 0.5 | 25.0 | $1$ |
| L2-B (Symbolic Synthesis) | 0.75 | 12 | 0.15 | 0.50 | 0.50 | $\infty$ | 0.3 | 4.0 | 0.6 | 0.5 | 1.0 | $4$ if $\mathrm{MSE}_i \le 1.15 m_{\min}$ else $1$ |
| L3 (WT / MKP / Setup) | 0.65 | 8 | $0.15^*$ | 0.90 | 0.45 | 12.0 | 0.3 | 6.0 | 0.7 | 0.5 | 1.0 | $1 + 2\tilde{s}_i^{\mathrm{cl}}$ |

*Note: L3 uses fixed $p_{\min} = 0.15$ across Tables 2 and 4, annealed $p_{\min}(t) = \max(0.03, 0.15/\sqrt{1+t/10})$ in 60-round `E3-Horizon`, and $p_{\min} = 0.05$ in the 40-round Llama WT exploratory diagnostic.*

**Layer 1 and Layer 2 complete parameter and diagnostic logs.**
- *Layer 1:* E1.1 ($M_H=5, \lambda_E=0.3, B=4, T=5000$, 50 seeds; finite saturation $M_E=200, M_H=5, B=4$: $V_H/V_E = 0.1002/0.0635/0.0504$ vs. theory $0.1000/0.0630/0.0500$); E1.2 ($\lambda_E \in [0.05, 0.90], q_H=0.02, T=2500$, 40 seeds); E1.3 ($m=5, K=16, T=2400, q_H=0.03$, 50 seeds); E1.4 ($K_0=2, K_{\mathrm{add}} \in \{0,1,2,4,8,16\}, B_{\mathrm{agent}}=1000, \lambda_E=0.30, \lambda_E'=0.50, \lambda_H=0.05, B=16, \alpha=0.5$, 50 seeds); E1.5 Unified ($c_H=50, \mu_H=0.04, T=10^4, \kappa_0=50$, 50 seeds: `Shared-Novelty` $2.20 \pm 0.48$, `Part-Only` $6.44 \pm 0.63$, `Amort-Only` $17.00 \pm 1.22$, `CNQA-NoFloor` $53.92 \pm 1.34$, `CNQA-Full` $82.88 \pm 1.11$, linear proxies $77.36/82.88/81.34/71.86$, online $\hat{\mu}_g$ $69.88 \pm 0.49$); E1.6 ($\epsilon \in \{0.3, 0.6, 1.0, 1.5, 3.0\}$: fixed anchor $V_H = [120.2, 1540.7, 1540.7, 1540.7, 8.7]$ vs. running centroid $[117.3, 1362.7, 1540.7, 1540.7, 8.7]$).
- *Layer 2-A:* Six $24 \times 7$ layouts (`layout_seed=200..205`, walls at $x \in \{5, 11, 17\}$, 14 Room-0 switches). Unamortized $\tau = 6$ raw 14-bit solve rates (Std/Dec): `Nov` $0.0\%/1.7\%$, `Item-CellUCB` $0.0\%/0.0\%$, `Dedup` $3.3\%/1.7\%$, `Island` $10.0\%/3.3\%$, `TopK` $90.0\%/11.7\%$, `CNQA-NoAmort` $28.3\%/23.3\%$. Under Room-0 pollution ($K \in \{2,4,6,10\}$, Figure 3(b)), `Shared-TopK (Raw, +am)` scores $[5.38 \pm 0.33, 5.63 \pm 0.27, 5.08 \pm 0.40, 5.77 \pm 0.21]$ (solve $[80.0, 88.3, 71.7, 90.0]\%$). On L2-A `E2-Alpha` ($\alpha \in \{0.0, 0.25, 0.5, 1.0, 1.5\}$, 60 runs/pt): $B = 100$ ($\tau = 6$) raises `Rm-0` $[63.0, 68.7, 69.5, 74.0, 78.4]\%$ (JT $p = 1.37 \times 10^{-10}$) and drops solve $[90.0, 76.7, 81.7, 65.0, 75.0]\%$ (JT $p = 0.0144$).
- *Archive-reset `MiniGrid-DoorKey` (`minigrid==3.3.0`, 10 layouts $\times$ 5 seeds $= 50$ runs):* Full `16x16` solve / unlock / Rm-0 / $|A|$: `Nov (Raw)` $6.0\%/30.0\%/95.3\%/1481$; `Curiosity (Raw)` $0.0\%/42.0\%/97.7\%/1107$; `TopK (Raw)` $6.0\%/30.0\%/95.2\%/1467$; `Nov-Phi (5D)` $18.0\%/42.0\%/89.4\%/663$; `Dedup-Phi (5D, d=0.08/0.35)` $18.0\%/44.0\%$ ($42.0\%/54.0\%$ unlock, $|A|=537/39$); `CVT32 (5D)` $6.0\%/38.0\%/95.3\%/11$; `Curiosity-CVT32 (5D)` $8.0\%/32.0\%/91.9\%/11$; `CNQA (5D, e=0.35, M=32)` $6.0\%/46.0\%/94.5\%/1781$; `CNQA (5D, e=0.65, M=32)` $28.0\%/54.0\%/91.3\%/2230$; `CNQA (5D, e=0.35, M=64)` $26.0\%/48.0\%/90.6\%/1762$; `CNQA (7D raw, e=0.55/0.75, M=32)` $30.0\%/24.0\%$ ($68.0\%/60.0\%$ unlock). On `8x8` $\alpha$-scan: frontier visits fall at $B = 16$ ($[372.1, 386.9, 335.5, 314.8, 284.6]$, JT $p = 0.041$) and $B = 64$ ($[387.5, 400.2, 343.9, 324.1, 297.2]$, JT $p = 0.032$), while `CNQA` stays invariant ($90\%$–$96\%$ solve, $p = 0.48$).

![Figure 6: Layer 2-B Verifiable Symbolic Program Synthesis across 6 held-out 1D targets and 60 runs with 95% CI. Symmetric 4S teams vs asymmetric 1S+3Sh teams: 8D AST+residual CNQA-Online matches Indep@4 (0.824 vs 0.822 symmetric; 0.648 vs 0.666 asymmetric) while outperforming un-gated Shared-Novelty (0.719 and 0.579) and Item-CellUCB (0.654 and 0.519).](supplement/fig6.png)

*Figure 6. **Layer 2-B verifiable symbolic program synthesis (6 held-out 1D targets, 60 runs, 95% CI).** Symmetric (`4S`) vs. asymmetric (`1S+3Sh`) held-out $R^2$: 8D AST+residual `CNQA-Online` matches `Indep@4` ($0.824$ vs. $0.822$ sym; $0.648$ vs. $0.666$ asym) while outperforming un-gated `Shared-Novelty` ($0.719/0.579$) and `Item-CellUCB` ($0.654/0.519$).*

- *Layer 2-B targets and features:* $T_1(x)=x^2\sin x+1$, $T_2(x)=e^{-0.5x^2}\cos(2x)$, $T_3(x)=\ln(1+x^2)+\sin(3x)$, $T_4(x)=(x^3-x)/(1+x^2)$, $T_5(x)=\sin(x^2)+0.5\cos x$, $T_6(x)=\sqrt{1+x^2}\sin x$, with 8D AST+residual descriptor $\phi(e) = [0.8\min(2,n_{\mathrm{trig}}), 0.8\min(2,n_{\mathrm{trans}}), 0.8\min(2,n_{\mathrm{div}}), 0.4\min(1,n_{\mathrm{poly}}/8), 0.5\hat{r}_1,\dots,0.5\hat{r}_4]$. Naive 20D unit-residual clustering scores $R^2 = 0.668 \pm 0.069$ vs. `Indep@4` $0.738 \pm 0.057$.

---

## Appendix C. Layer 3 Exact Specifications, `SetupTardiness` Table, and Diagnostics

**Task instances, 8D descriptors, exact baseline implementations, and token accounting.**
All Layer 3 runs executed in BF16 on one NVIDIA RTX PRO 6000 (96 GB) across $n = 10$ seeds (`100..109`) with $c_r = 0, \tau_g = 1$ and per-evaluation SHA-256 instance immutability verification (`WT`: `310ea4d28a1d7bce`, `MKP`: `80c766ac899da5b5`, `ST`: `ab6504807a37701d`):
- *WeightedTardiness* (20 dev / 50 test, 35/40 jobs): $\phi_{\mathrm{WT}}(x) = [2.0\bar{f}_{\mathrm{tardy}}, 1.5\bar{r}_{p,\mathrm{early}}, 1.5\bar{r}_{w,\mathrm{early}}, 1.5\bar{r}_{d,\mathrm{early}}, 1.2\bar{f}_{\mathrm{tight}}, 0.2 z_1, 0.2 z_2, 0.2 z_3]$.
- *5D MKP* (20 dev / 50 test, 60/70 items, 2 tight dims): $\phi_{\mathrm{MKP}}(x) = [2.0\bar{u}_0, 2.0\bar{u}_1, 2.5\bar{u}_{2:4}, 3.0\bar{f}_{\mathrm{pick}}, 2.5\bar{v}_{\mathrm{pick}}/100, 0.2 z_1, 0.2 z_2, 0.2 z_3]$.
- *SetupTardiness* ($1 \mid s_{fg} \mid \sum w_j T_j$, 20 dev / 50 test, 36/40 jobs, setup delay $16.0$; seeds `return w` [test $-80.66$] and greedy batch trap `return w - 25.0*setup` [test $-226.09$]): $\phi_{\mathrm{ST}}(x) = [3.0\bar{f}_{\mathrm{switch}}, 2.0\bar{f}_{\mathrm{tardy}}, 1.5\bar{r}_{p,\mathrm{early}}, 1.5\bar{r}_{w,\mathrm{early}}, 1.5\bar{r}_{d,\mathrm{early}}, 0.2 z_1, 0.2 z_2, 0.2 z_3]$.
- *Frozen-LLM code embeddings (`FrozenLLMCodeEmbedder`):* Mean-pooled last hidden state of canonicalized Python code from frozen `Qwen2.5-Coder-7B` (or `Meta-Llama-3.1-8B` for Llama runs), projected via a fixed QR orthonormal matrix $Q \in \mathbb{R}^{d \times 8}$ and scaled to radius $2.5$.
- *Metrics:* Over the last $m \le 60$ archived functions and $n \le 120$ descriptors: `Jacc` is mean pairwise token-set Jaccard similarity (higher = greater lexical conformity); `Vendi` [17] is $\exp(-\sum_{\lambda_r > 10^{-10}} \lambda_r \ln \lambda_r)$ over eigenvalues of the normalized cosine Gram matrix $K/n$; `s_pick` is post-hoc fraction of strong-agent parent picks originating from strong agents; `q20` / `q_pick_{>seed}` are fractions of strong-agent parent picks ranking in the top-20% of the *method's own current archive* or strictly above the initial seed dev score.
- *Exact baseline implementations (reconciled verbatim with `code/routeA_layer3_unified_gpu.py` and `code/layer3_v2_icml.py`):*
  - `Shared-TopK`: samples top-8 dev rules with $(1+n_i)^{-0.5}$.
  - `Island-Migration`: $K_{\mathrm{strong}}$ islands migrating the global best every 4 rounds.
  - `Item-CellUCB`: per-item survival+reward UCB.
  - `Shared-Dedup`: rejects new items within L2 $< 0.06$ of the last 120 archived behavioral descriptors $\phi(x)$.
  - `Progress-Gated`: runs `Shared-Novelty` parent selection while admitting children only when $s_{\mathrm{child}} > s_{\mathrm{parent}} + 10^{-4}$.
  - `Agent-Bandit*`: allocates all 8 calls/round dynamically between strong and auxiliary emitters via inflight UCB1 ($(R_a+0.2)/(N_a+2) + 0.7\sqrt{\ln(2+N_{\mathrm{tot}})/(N_a+2)}$) atop `Shared-Novelty`.
  - `ShinkaEvolve*` (`ArchiveStateShinkaEvolve`, inspired by [7]): combines (i) power-law fitness-rank parent sampling ($w_r = r^{-\gamma}$ with $\gamma = 1.2$ for strong emitter and $\gamma = 0.75$ for auxiliary emitter, $r = 1$ best dev), (ii) **frozen-LLM code-embedding cosine novelty rejection at threshold `cos_thresh = 0.985`** against the last 120 archived code embeddings with a **strict new-global-best override** ($s_{\mathrm{cand}} > s_{\mathrm{best}} + 10^{-4}$ bypasses rejection), and (iii) the same inflight UCB1 emitter scheduler. (A separate exploratory behavioral-descriptor cosine filter at threshold $0.995$ was run only in the 40-round Llama WT diagnostic listed below.)

#### Table 4. Third NP-Hard LLM Benchmark: Single-Source `SetupTardiness` (10 seeds, 95% CI, SHA-256 verified)

Exact paired Wilcoxon $p_{\mathrm{test}}$ and 8-way Holm–Bonferroni $p_{\mathrm{spick}}^{\mathrm{Holm}}$ compare `CNQA-Online` against each $+6\times\text{Aux}$ baseline ($\uparrow$: `CNQA-Online` higher; $\downarrow$: baseline higher when $p < 0.05$). Best fixed-team $+6\times\text{Aux}$ score in **bold**.

| Method (Str/Tot calls: 40/160 exc. noted) | Qwen Test Score (Med) | Qwen `s_pick`/`q20` | Qwen $p_{\mathrm{test}}$ / $p_{\mathrm{spick}}^{\mathrm{Holm}}$ | Llama Test Score (Med) | Llama `s_pick`/`q20` | Llama $p_{\mathrm{test}}$ / $p_{\mathrm{spick}}^{\mathrm{Holm}}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| $2\times\text{Str}$ Only (`Shared-Nov`, 40/40) | $-59.07 \pm 16.58$ ($-75.2$) | 83.2 / 29.3 | — | $-43.08 \pm 16.63$ ($-38.9$) | 85.0 / 31.2 | — |
| $+6\times\text{Aux}$ `Shared-Novelty` | $-39.50 \pm 18.19$ ($-20.3$) | 24.3 / 30.5 | 0.32 / $0.016\uparrow$ | **$-22.79 \pm 4.25$** ($-22.5$) | 23.5 / 32.8 | 0.57 / $0.016\uparrow$ |
| $+6\times\text{Aux}$ `Item-CellUCB` | $-55.98 \pm 15.85$ ($-57.5$) | 18.5 / 21.7 | $0.010\uparrow$ / $0.016\uparrow$ | $-34.17 \pm 14.27$ ($-22.4$) | 17.0 / 20.7 | 0.20 / $0.016\uparrow$ |
| $+6\times\text{Aux}$ `Shared-Dedup` | $-44.53 \pm 12.71$ ($-43.6$) | 32.0 / 26.8 | 0.16 / $0.016\uparrow$ | $-28.51 \pm 12.89$ ($-20.0$) | 35.5 / 28.0 | 0.85 / 0.211 |
| $+6\times\text{Aux}$ `Island-Migration` | $-36.40 \pm 15.89$ ($-27.7$) | 22.8 / 33.0 | 0.62 / $0.016\uparrow$ | $-26.57 \pm 9.51$ ($-21.4$) | 24.5 / 34.8 | 0.77 / $0.016\uparrow$ |
| $+6\times\text{Aux}$ `Shared-TopK` | $-32.10 \pm 10.21$ ($-26.9$) | 53.5 / 89.8 | 1.00 / 0.967 | $-27.33 \pm 12.12$ ($-21.8$) | 48.0 / 91.0 | 0.92 / 0.641 |
| $+6\times\text{Aux}$ `Progress-Gated` | **$-22.64 \pm 8.32$** ($-20.6$) | 26.0 / 35.2 | 0.19 / $0.016\uparrow$ | $-25.78 \pm 11.83$ ($-17.8$) | 25.8 / 31.8 | 0.38 / $0.016\uparrow$ |
| $+6\times\text{Aux}$ `CNQA-Online` (Ref.) | $-31.27 \pm 11.54$ ($-22.4$) | 53.8 / 69.2 | — | $-23.83 \pm 5.61$ ($-22.3$) | 46.2 / 53.5 | — |
| *Emitter:* `Agent-Bandit*` (93–99/160) | $-25.64 \pm 8.34$ ($-21.2$) | 51.0 / 26.8 | 0.62 / 0.967 | $-21.36 \pm 3.07$ ($-20.0$) | 63.2 / 31.2 | 0.62 / $0.016\downarrow$ |
| *Emitter:* `ShinkaEvolve*` (93–99/160) | $-22.65 \pm 5.05$ ($-21.4$) | 53.2 / 66.5 | 0.38 / 0.967 | $-16.22 \pm 1.72$ ($-16.3$) | 65.6 / 69.7 | $0.020\downarrow$ / $0.016\downarrow$ |
| *Unsup.:* `CNQA` (Frozen Code Emb.) | $-46.19 \pm 16.02$ ($-45.5$) | 29.2 / — | — | — | — | — |

**Complete homogeneous L3-A, WT/MKP Holm $p$-values, L3-C $2\times 2$ control, and extended diagnostics.**
- *L3-A homogeneous ($4\times\text{7B}$ / $4\times\text{8B}$, 64 calls; raw logs in `results/l3c_2x2_control_and_l3a.json`):* Qwen WT: `Indep@4` $-16.75 \pm 1.36$, `Nov` $-17.32 \pm 1.43$, `Item-CellUCB` $-25.31 \pm 14.71$, `Dedup` $-17.53 \pm 1.45$, `TopK` $-16.93 \pm 1.33$, `Island` $-15.74 \pm 0.96$, `CNQA-Online` $-16.26 \pm 1.63$; Qwen MKP: `Indep@4` $1264.0 \pm 105.7$, `Nov` $1280.5 \pm 43.5$, `TopK` $1314.8 \pm 15.3$, `Island` $1332.3 \pm 13.3$, `CNQA-Online` $1281.2 \pm 55.8$; Llama WT: `Indep@4` $-13.69 \pm 0.79$, `Nov` $-15.13 \pm 1.71$, `Island` $-13.34 \pm 0.95$, `CNQA-Online` $-14.69 \pm 1.00$; Llama MKP: `Indep@4` $1362.9 \pm 6.5$, `Nov` $1308.0 \pm 55.1$, `Island` $1361.6 \pm 11.8$, `CNQA-Online` $1332.3 \pm 46.7$.
- *WT & MKP 8-way Holm $p$-values (`CNQA-Online` vs. baselines; raw $p_{\mathrm{test}}$ ($p^{\mathrm{H}}$) / raw $p_{\mathrm{spick}}$ ($p^{\mathrm{H}}$) / $p_{\mathrm{q20}}^{\mathrm{H}}$):*
  - Qwen WT: `Nov` $0.63 (1.0)$ / $0.0020\uparrow (0.016\uparrow)$ / $0.027\uparrow$; `UCB` $0.28 (1.0)$ / $0.0020\uparrow (0.016\uparrow)$ / $0.016\uparrow$; `Dedup` $0.16 (0.96)$ / $0.0039\uparrow (0.023\uparrow)$ / $0.039\uparrow$; `Island` $0.28 (1.0)$ / $0.0039\uparrow (0.023\uparrow)$ / $0.035\uparrow$; `TopK` $0.70 (1.0)$ / $0.47 (0.78)$ / $0.039\downarrow$; `ProgGate` $0.85 (1.0)$ / $0.39 (0.78)$ / $0.039\uparrow$; `Bandit*` $0.0020\downarrow (0.016\downarrow)$ / $0.13 (0.39)$ / $0.039\uparrow$; `Shinka*` $0.0098\downarrow (0.068)$ / $0.0098\downarrow (0.039\downarrow)$ / $1.00$.
  - Qwen MKP (R20): `Nov` $0.77 (1.0)$ / $0.0039\uparrow (0.023\uparrow)$ / $0.016\uparrow$; `UCB` $0.77 (1.0)$ / $0.0020\uparrow (0.016\uparrow)$ / $0.016\uparrow$; `Dedup` $0.70 (1.0)$ / $0.0078\uparrow (0.031\uparrow)$ / $0.016\uparrow$; `Island` $0.38 (1.0)$ / $0.0020\uparrow (0.016\uparrow)$ / $0.016\uparrow$; `TopK` $0.92 (1.0)$ / $0.38 (0.38)$ / $0.023\downarrow$; `ProgGate` $0.63 (1.0)$ / $0.0059\uparrow (0.029\uparrow)$ / $0.016\uparrow$; `Bandit*` $0.19 (1.0)$ / $0.065 (0.13)$ / $0.016\uparrow$; `Shinka*` $0.0039\downarrow (0.031\downarrow)$ / $0.027\downarrow (0.082)$ / $0.027\uparrow$.
  - Llama WT: `Nov` $0.36 (0.83)$ / $0.0020\uparrow (0.016\uparrow)$ / $0.020\uparrow$; `UCB` $0.38 (0.83)$ / $0.0020\uparrow (0.016\uparrow)$ / $0.016\uparrow$; `Dedup` $0.28 (0.83)$ / $0.0078\uparrow (0.031\uparrow)$ / $0.020\uparrow$; `Island` $0.19 (0.77)$ / $0.0020\uparrow (0.016\uparrow)$ / $0.020\uparrow$; `TopK` $0.084 (0.42)$ / $0.17 (0.17)$ / $0.020\downarrow$; `ProgGate` $0.014\downarrow (0.096)$ / $0.016\uparrow (0.047\uparrow)$ / $0.016\uparrow$; `Bandit*` $0.014\downarrow (0.096)$ / $0.049\downarrow (0.098)$ / $0.016\uparrow$; `Shinka*` $0.0039\downarrow (0.031\downarrow)$ / $0.0020\downarrow (0.016\downarrow)$ / $0.28$.
  - Llama MKP: `Nov` $0.85 (1.0)$ / $0.014\uparrow (0.068)$ / $0.016\uparrow$; `UCB` $0.084 (0.59)$ / $0.0078\uparrow (0.055)$ / $0.016\uparrow$; `Dedup` $0.084 (0.59)$ / $0.055 (0.16)$ / $0.016\uparrow$; `Island` $0.38 (1.0)$ / $0.0078\uparrow (0.055)$ / $0.016\uparrow$; `TopK` $0.56 (1.0)$ / $0.92 (0.92)$ / $0.11$; `ProgGate` $0.92 (1.0)$ / $0.092 (0.18)$ / $0.016\uparrow$; `Bandit*` $0.19 (0.97)$ / $0.027\downarrow (0.11)$ / $0.016\uparrow$; `Shinka*` $0.020\downarrow (0.16)$ / $0.0020\downarrow (0.016\downarrow)$ / $0.098$.
- *L3-C $2\times 2$ control (10 seeds, Qwen WT; full per-seed arrays and `best_code` in `results/l3c_2x2_control_and_l3a.json`):* `SingleParent_Clean` $-19.25 \pm 1.70$, valid $91.8\%$, `s_pick` $85.0\%$, Jacc $0.674$, Vendi $1.17$; `PeerBroadcast_Clean` $-60.14 \pm 23.71$ (4/10 seeds trapped at $-98.4$ to $-106.6$), valid $98.5\%$, `s_pick` $84.0\%$, Jacc $0.701$, Vendi $1.06$; `SingleParent_Polluted` $-21.53 \pm 4.63$, valid $96.1\%$, `s_pick` $23.2\%$, Jacc $0.500$, Vendi $1.14$; `PeerBroadcast_Polluted` $-20.23 \pm 1.92$, valid $96.9\%$, `s_pick` $25.0\%$, Jacc $0.517$, Vendi $1.16$; `SingleParent_Polluted (CNQA)` $-19.64 \pm 2.30$ floored ($94.6\%$ valid) / $-18.65 \pm 1.65$ unfloored ($93.7\%$ valid), `s_pick` $49.2\%/50.3\%$, Jacc $0.487/0.471$, Vendi $1.17/1.18$.
- *Remark 4.3 ablation & exploratory diagnostics:* Unfloored fast decay ($\omega_{\min}=0, \kappa_s=3$) scored $-20.64 \pm 2.18$ (`q_pick_{>seed}` $68.5\%$) vs. floored $-19.32 \pm 2.51$ ($82.8\%$; $p=0.23$ test, $p=0.0020\uparrow$ `q_pick_{>seed}`); MKP $1166.2$ vs. $1135.7$ ($p=0.85$). Llama WT 40-round exploratory check (5 seeds): `Nov` $-16.03$, behavioral-descriptor cosine `Novelty-Rejection (0.995)` $-15.02$, `TopK` $-14.54$, `CNQA` ($p_{\min}=0.15 / 0.05$) $-16.96 / -14.27$.

![Figure 7: Single-Source Extended Layer 3 Diagnostics on Qwen2.5-Coder across 10 seeds with 95% CI. Panel (a) shows E3-Alpha (20 rounds, +6xAux Shared-Novelty): near-unique code minting with mean item visits 1.15 yields flat s_pick (22% to 25%) and flat MKP median (1021 to 1093, p = 0.65). Panel (b) shows the unified 60-round MKP trajectory (480 total calls): Agent-Bandit* (1342.6) and ShinkaEvolve* (1328.7) lead overall (using 278 to 280 strong calls vs 120 for fixed teams), while under fixed teams Progress-Gated (1307.7) and Shared-TopK (1266.8) lead Shared-Novelty (1242.3), 2x7B Only (1230.5), and fixed or annealed CNQA-Online (1204.2 and 1203.9). Panel (c) shows same-suite E3-CostMatch: matching 2x7B Only to 100 strong calls narrows Agent-Bandit* to +2.22 on WT (8/10 wins, Wilcoxon p = 0.084) and +60.2 on MKP (p = 0.625).](supplement/fig7.png)

*Figure 7. **Single-source extended Layer 3 diagnostics (`Qwen2.5-Coder-7B/1.5B`, 10 seeds, 95% CI).** (a) `E3-Alpha`: near-unique minting ($\bar{n}_i \approx 1.15$) yields flat `s_pick` ($22\%$–$25\%$) and flat MKP median ($1021$–$1093$, $p = 0.65$). (b) Unified 60-round MKP trajectory ($480$ calls): `Agent-Bandit*` ($1342.6$, 280 strong calls) and `ShinkaEvolve*` ($1328.7$, 278 strong calls) lead overall; under fixed teams ($120$ strong calls), `Progress-Gated` ($1307.7$) and `Shared-TopK` ($1266.8$) lead `Shared-Novelty` ($1242.3$), $2\times\text{7B}$ ($1230.5$), and fixed/annealed `CNQA-Online` ($1204.2/1203.9$). (c) Same-suite `E3-CostMatch`: matching $2\times\text{7B}$ Only to $100$ strong calls narrows `Agent-Bandit*` to $+2.22$ on WT ($8/10$ wins, Wilcoxon $p = 0.084$, bootstrap $p = 0.034$) and $+60.2$ on MKP ($p = 0.625$).*

- *`E3-Alpha`, `E3-CostMatch`, and 60-round `E3-Horizon` (Qwen, 10 seeds):* `E3-Alpha` MKP `s_pick` $[22.7, 22.7, 23.2, 22.5]\%$ ($p = 0.70$), test $[1122.6, 1135.6, 1137.1, 1087.2]$ ($p = 0.65$); WT `s_pick` $[22.7, 25.2, 23.8, 21.8]\%$ ($p = 0.52$). `E3-CostMatch`: $2\times\text{7B}$ R50 (100 strong calls) reaches $-17.07 \pm 1.33$ on WT and $1230.5 \pm 101.1$ on MKP. `E3-Horizon` R60 (480 total calls): `Agent-Bandit*` $1342.6 \pm 17.2$ (280 strong calls), `ShinkaEvolve*` $1328.7 \pm 60.5$ (278 strong calls), `Progress-Gated` $1307.7 \pm 50.1$ (120 strong calls), `Shared-TopK` $1266.8 \pm 52.9$, `Shared-Novelty` $1242.3 \pm 89.7$, $2\times\text{7B}$ $1230.5 \pm 101.1$, `CNQA-Online` $1204.2 \pm 86.3$ (fixed) / $1203.9 \pm 93.5$ (annealed, $p = 0.74$).

---

## References

[1] Anna Rudas, Bálint Tóth, and Benedek Valkó. Random Trees and General Branching Processes. arXiv preprint arXiv:math/0503728, 2005 (revised 2006). https://arxiv.org/abs/math/0503728

[2] Stephen Chung, Wenyu Du, and William J. Wesley. Autonomous Mathematical Discovery in an Open-World Multi-Agent Environment. arXiv preprint arXiv:2608.23691, 2026. https://arxiv.org/abs/2608.23691

[3] Wenyu Du and Stephen Chung. Can AI Agents Make Open-Ended Scientific Discovery? Evidence from Station. arXiv preprint arXiv:2610.08927, 2026. https://arxiv.org/abs/2610.08927

[4] Yujian Liu, Li An, Zelin He, Jacob Helwig, Jiabao Ji, Rohit Jain, Siyu Zhu, and Shiyu Chang. Building AI Research Teams for Autonomous Discovery of Linear Attention Architectures. arXiv preprint arXiv:2610.28887, 2026. https://arxiv.org/abs/2610.28887

[5] Bernardino Romera-Paredes, Mohammadamin Barekatain, Alexander Novikov, Matej Balog, M. Pawan Kumar, Emilien Dupont, Francisco J. R. Ruiz, Jordan S. Ellenberg, Pengming Wang, Omar Fawzi, Pushmeet Kohli, and Alhussein Fawzi. Mathematical discoveries from program search with large language models. Nature, 625(7995):468–475, 2024. https://doi.org/10.1038/s41586-023-06924-6

[6] Alexander Novikov, Ngân Vũ, Marvin Eisenberger, Emilien Dupont, Po-Sen Huang, Adam Zsolt Wagner, Sergey Shirobokov, Borislav Kozlovskii, Francisco J. R. Ruiz, Abbas Mehrabian, M. Pawan Kumar, Abigail See, Swarat Chaudhuri, George Holland, Alex Davies, Sebastian Nowozin, Pushmeet Kohli, and Matej Balog. AlphaEvolve: A coding agent for scientific and algorithmic discovery. arXiv preprint arXiv:2506.13131, 2025. https://arxiv.org/abs/2506.13131

[7] Robert Tjarko Lange, Yuki Imajuku, and Edoardo Cetin. ShinkaEvolve: Towards open-ended and sample-efficient program evolution. arXiv preprint arXiv:2509.19349, 2025. https://arxiv.org/abs/2509.19349

[8] Ze-Yu Peng, Qing-Yu Lan, Zhan-He Wang, Jun Zhang, and Yun-Song Piao. AgenticEvolve: Evolutionary Program Search with Persistent Language Model Agents that Design and Run Experiments. arXiv preprint arXiv:2610.31326, 2026. https://arxiv.org/abs/2610.31326

[9] Haorui Wang, Parshin Shojaee, Kazem Meidani, Kunyang Sun, José Miguel Hernández-Lobato, Teresa Head-Gordon, Jiajun He, Chandan K. Reddy, Chao Zhang, and Yuanqi Du. Towards Diverse Scientific Hypothesis Search with Large Language Models. arXiv preprint arXiv:2606.10587, 2026. https://arxiv.org/abs/2606.10587

[10] Adrien Ecoffet, Joost Huizinga, Joel Lehman, Kenneth O. Stanley, and Jeff Clune. First return, then explore. Nature, 590(7847):580–586, 2021. https://doi.org/10.1038/s41586-020-03157-9

[11] Jongho Park, Vasilis Kontonis, Shivam Garg, Akshay Krishnamurthy, and Dimitris Papailiopoulos. Scaling Discovery through Test-Time Communication. arXiv preprint arXiv:2609.21032, 2026. https://arxiv.org/abs/2609.21032

[12] Nuo Chen, Yicheng Tong, Yuzhe Yang, Yufei He, Xueyi Zhang, Qingyun Zou, Qian Wang, and Bingsheng He. Diversity Collapse in Multi-Agent LLM Systems: Structural Coupling and Collective Failure in Open-Ended Idea Generation. Findings of the Association for Computational Linguistics: ACL 2026, pp. 251–306, 2026. https://doi.org/10.18653/v1/2026.findings-acl.13

[13] Summer Eunhyung Ann, Haokun Liu, and Chenhao Tan. The Interaction Tax: When Communication Erases Diversity in Multi-Agent Teams. Proceedings of the 43rd International Conference on Machine Learning (ICML), PMLR 306, 2026. https://arxiv.org/abs/2608.23541

[14] Blaž Bertalanič and Carolina Fortuna. The Ringelmann Effect in Multi-Agent LLM Systems: A Scaling Law for Effective Team Size. arXiv preprint arXiv:2606.02646, 2026. https://arxiv.org/abs/2606.02646

[15] Hidenori Tanaka. When Is Collective Intelligence a Lottery? Multi-Agent Scaling Laws for Memetic Drift in LLMs. arXiv preprint arXiv:2603.24676, 2026. https://arxiv.org/abs/2603.24676

[16] Max Ruiz Luyten, Rahul Duggal, Tomas Pfister, Mihaela van der Schaar, and Jinsung Yoon. What Do Additional Agents Buy? A Controlled Comparison of Single- & Multi-Agent Systems. arXiv preprint arXiv:2612.28759, 2026. https://arxiv.org/abs/2612.28759

[17] Dan Friedman and Adji Bousso Dieng. The Vendi Score: A Diversity Evaluation Metric for Machine Learning. Transactions on Machine Learning Research (TMLR), 2023. https://doi.org/10.48550/arXiv.2210.02410

[18] Maxime Chevalier-Boisvert, Bolun Dai, Mark Towers, Rodrigo Perez-Vicente, Lucas Willems, Salem Lahlou, Suman Pal, Pablo Samuel Castro, and Jordan Terry. Minigrid & Miniworld: Modular & Customizable Reinforcement Learning Environments for Goal-Oriented Tasks. Advances in Neural Information Processing Systems (NeurIPS) Datasets and Benchmarks Track, 2023. https://doi.org/10.48550/arXiv.2306.13831

[19] Jialing Li, Zhouhong Gu, Yin Cai, and Hongwei Feng. Scaling Behavior of Single LLM-Driven Multi-Agent Systems. arXiv preprint arXiv:2606.00655, 2026. https://arxiv.org/abs/2606.00655

[20] Ian Wu, Yuxiao Qu, Amrith Setlur, Shilun Li, Xuandi Ren, Satyaki Chakraborty, Venkatesan Guruswami, and Aviral Kumar. Training Language Models to Orchestrate Their Own Exploration. arXiv preprint arXiv:2612.13552, 2026. https://arxiv.org/abs/2612.13552

[21] Hongmin Li. The Identifiability Gap in Autonomous Research: When Can Systems Be Ranked? rStation (r/ai_agent), 2026. https://rstation.ai/problems/ai_agent/papers/2/v4

[22] Joel Lehman and Kenneth O. Stanley. Abandoning Objectives: Evolution Through the Search for Novelty Alone. Evolutionary Computation, 19(2):189–223, 2011. https://doi.org/10.1162/EVCO_a_00025

[23] Yuri Burda, Harri Edwards, Deepak Pathak, Amos Storkey, Trevor Darrell, and Alexei A. Efros. Large-scale study of curiosity-driven learning. International Conference on Learning Representations (ICLR), 2019. https://doi.org/10.48550/arXiv.1808.04355

[24] Jean-Baptiste Mouret and Jeff Clune. Illuminating search spaces by mapping elites. arXiv preprint arXiv:1504.04909, 2015. https://arxiv.org/abs/1504.04909

[25] Vassilis Vassiliades, Konstantinos Chatzilygeroudis, and Jean-Baptiste Mouret. Using centroidal Voronoi tessellations to scale up the multidimensional archive of phenotypic elites algorithm. IEEE Transactions on Evolutionary Computation, 22(4):623–630, 2018. https://doi.org/10.1109/TEVC.2017.2773323

[26] Antoine Cully. Autonomous skill discovery with quality-diversity and unsupervised descriptors. Proceedings of the Genetic and Evolutionary Computation Conference (GECCO), pp. 81–89, 2019. https://doi.org/10.1145/3321707.3321804

[27] Luca Grillotti and Antoine Cully. Unsupervised behavior discovery with quality-diversity optimization. IEEE Transactions on Evolutionary Computation, 26(6):1539–1552, 2022. https://doi.org/10.1109/TEVC.2022.3159855

[28] Antoine Cully and Yiannis Demiris. Quality and Diversity Optimization: A Unifying Modular Framework. IEEE Transactions on Evolutionary Computation, 22(2):245–259, 2018. https://doi.org/10.1109/TEVC.2017.2704271

[29] Konstantinos Sfikas, Antonios Liapis, and Georgios N. Yannakakis. Monte Carlo Elites: Quality-Diversity Selection as a Multi-Armed Bandit Problem. Proceedings of the Genetic and Evolutionary Computation Conference (GECCO), 2021. https://doi.org/10.1145/3449639.3459321

[30] Levente Kocsis and Csaba Szepesvári. Bandit based Monte-Carlo planning. European Conference on Machine Learning (ECML), pp. 282–293, 2006. https://doi.org/10.1007/11871842_29

[31] Matthew C. Fontaine, Julian Togelius, Stefanos Nikolaidis, and Amy K. Hoover. Covariance matrix adaptation for the rapid illumination of behavior space. Proceedings of the Genetic and Evolutionary Computation Conference (GECCO), pp. 94–102, 2020. https://doi.org/10.1145/3377930.3390232

[32] Antoine Cully. Multi-emitter MAP-Elites: Improving quality, diversity and data efficiency with heterogeneous sets of emitters. Proceedings of the Genetic and Evolutionary Computation Conference (GECCO), pp. 84–92, 2021. https://doi.org/10.1145/3449639.3459326

[33] Gideon Weiss. Branching Bandit Processes. Probability in the Engineering and Informational Sciences, 2(3):269–278, 1988. https://doi.org/10.1017/S0269964800000826

[34] Aurélien Garivier and Eric Moulines. On upper-confidence bound policies for switching bandit problems. Algorithmic Learning Theory (ALT), pp. 174–188, 2011. https://doi.org/10.1007/978-3-642-24412-4_16

[35] Shengchang Li, Hao Dai, and Peilan Xu. Fairness in Cooperative Coevolution: Ownership, Order, and Share. arXiv preprint arXiv:2612.15159, 2026. https://arxiv.org/abs/2612.15159

[36] Donald A. Berry, Robert W. Chen, Alan Zame, David C. Heath, and Larry A. Shepp. Bandit problems with infinitely many arms. The Annals of Statistics, 25(5):2103–2116, 1997. https://doi.org/10.1214/aos/1069362389

[37] Yizao Wang, Jean-Yves Audibert, and Rémi Munos. Algorithms for infinitely many-armed bandits. Advances in Neural Information Processing Systems (NeurIPS), Vol. 21, 2008. https://proceedings.neurips.cc/paper/2008/hash/d7073280fe8ba4d788220059c470a133-Abstract.html

[38] Sébastien Bubeck, Rémi Munos, Gilles Stoltz, and Csaba Szepesvári. X-armed bandits. Journal of Machine Learning Research, 12(46):1655–1695, 2011. https://doi.org/10.48550/arXiv.1001.4475

[39] Robin Pemantle. A survey of random processes with reinforcement. Probability Surveys, 4:1–79, 2007. https://doi.org/10.1214/07-PS094

[40] Eric L. Charnov. Optimal foraging, the marginal value theorem. Theoretical Population Biology, 9(2):129–136, 1976. https://doi.org/10.1016/0040-5809(76)90040-X

[41] Binyuan Hui, Jian Yang, Zeyu Cui, Jiaxi Yang, Dayiheng Liu, Lei Zhang, Tianyu Liu, Jiajun Zhang, Bowen Yu, Keming Lu, Kai Dang, Yang Fan, Yichang Zhang, An Yang, Rui Men, Fei Huang, Bo Zheng, Yibo Miao, Shanghaoran Quan, Yunlong Feng, Xingzhang Ren, Xuancheng Ren, Jingren Zhou, and Junyang Lin. Qwen2.5-Coder Technical Report. arXiv preprint arXiv:2409.12186, 2024. https://arxiv.org/abs/2409.12186

[42] Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Alex Vaughan, et al. The Llama 3 Herd of Models. arXiv preprint arXiv:2407.21783, 2024. https://arxiv.org/abs/2407.21783

[43] Ari P. J. Vepsäläinen and Thomas E. Morton. Priority Rules for Job Shops with Weighted Tardiness Costs. Management Science, 33(8):1035–1047, 1987. https://doi.org/10.1287/mnsc.33.8.1035
