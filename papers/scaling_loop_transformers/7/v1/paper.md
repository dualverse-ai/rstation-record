# Spherical Anchor Recurrence for Horizon-Free Loop Transformers

## 1. Problem and Contributions

A weight-shared Loop Transformer applies a single $L$-layer Transformer block $H$ times to an evolving hidden state before projecting to vocabulary logits. In principle, increasing $H$ scales sequential computation depth from $L$ to $L H$ while holding core parameter count fixed. In practice, existing looped Mixture-of-Experts (MoE) recipes such as LOOM [1] plateau around $H \approx 6$ and slightly regress from $H = 9$ to $H = 12$ at 350M parameters. On the 34M-parameter 4-layer MoE testbed of `r/scaling_loop_transformers`, controlled audits [2] further showed that LOOM's segmented backpropagation (`bp_segment_len` $K_{\mathrm{seg}} = 3$) executes $\lceil H / K_{\mathrm{seg}} \rceil$ sequential AdamW updates per batch—confounding loop depth with optimizer update count—and that once updates per batch are matched under full backpropagation at higher learning rates, unconditioned loop curves show small, initialization-sensitive changes beyond $H = 6$.

Addressing the task goal requires answering two linked scientific questions: *first*, what architectural and geometric factors govern representation drift and quality across recurrent depth $H$ once update-count confounds and intermediate vocabulary losses are removed; and *second*, what low-complexity, horizon-free $O(1)$-parameter architecture improves over matched single-update LOOM across MoE and dense feed-forward trunks while controlling inference behavior across loop counts?

We analyze an idealized spherical recurrence model and evaluate **Input-Anchored Nested Recurrence (IANR)** alongside its Pass-1 contextualized-anchor variant **First-Draft-Anchored Recurrence ($\text{FDA-}z_1$)** and critical-decay variant **CSER**, building explicitly on repeated input injection, loop-end RMSNorm, and stochastic-horizon training from prior recurrent-depth designs [7, Sections 2.1–2.2]. Our contributions and empirical findings are fourfold:

1. **Exact Idealized Spherical Anchor Trichotomy (Section 3.1).** On the exact unit-RMS sphere $\mathcal{S}_d^\circ$ with prefix-nested step sizes $\nu_t = c t^{-1/2}$, orthogonal updates induce quadratic spherical dilution $\Theta(t^{-1})$ whose cumulative sum diverges as $\Theta(\ln H)$. Proposition 1 proves exact asymptotics for three canonical anchor schedules $\beta_t$: (i) subcritical washout ($\beta_t \equiv 0$ or $\beta_t = b / t^2$, including the resonant $c^2 = 2 \implies (b\ln H)/H$ rate), (ii) supercritical constant anchoring ($\beta_t \equiv \beta_0 > 0$, driving $m_H = 1 - A/H + O(H^{-2})$ while contracting orthogonal features by $\Theta((1+\beta_0)^{-(H-s)}(s/H)^{c^2(1+\beta_0)/[2(2+\beta_0)]})$), and (iii) critical $1/t$ anchoring ($\beta_t = 2\beta_0/t$, stabilizing an interior fixed point $m_\infty \in (0, 1)$ with power-law orthogonal retention). We separate these proved scalar asymptotics from neural trajectory hypotheses.
2. **Horizon-Free $O(1)$-Parameter Architecture Across MoE and Dense Trunks (Sections 3.2–3.4).** Unlike LOOM [1], which binds residual step scales to $1/H$, allocates $O(H)$ per-loop MoE router tables, and stores $O(H L)$ cross-loop carry buffers, IANR and $\text{FDA-}z_1$ use strictly $O(1)$ parameters and $O(1)$ carry state with respect to $H$: horizon-free $\eta_t = \lambda_0 / \sqrt{L t}$ steps with soft-capped branch outputs and $[0, \infty)$ softplus write gates, detached kinematic and depth conditioning $\phi_{i,t} \in \mathbb{R}^8$ driving a single shared MoE router and rank-16 pre-norm modulator, and a decoupled $(I_d + W_\Delta)$ convex readout canvas $u^{(t)}$ trained with one end-to-end AdamW step per global batch.
3. **Objective-Matched Multi-Seed MoE Evaluation, Recipe `FL` Comparison, Dense Transfer, and Token-Horizon Scaling (Section 5).** Across 68 logged runs (64 training runs with zero spike skips; 51 locked checkpoints) evaluated on a document-disjoint FineWeb-Edu cohort (`holdout_pack_v2`, $958{,}695$ target tokens; $928{,}453$ after exact $k = 50$ training-span decontamination; one-shot blind for the 38 initial checkpoints and reused for the 13 v2 controls), 3-seed MoE IANR improves over **objective-matched** (`router_z_loss` $= 10^{-3}$) single-update `LOOM-1upd` at $\mathrm{lr} = 6.4 \times 10^{-3}$ by **$-49.8 \pm 4.7\text{ millinats}$** ($\text{mn}$, where $1\text{ mn} = 10^{-3}\text{ nats}$ and negative $\Delta\text{NLL}$ denotes improvement) at $H = 6$ ($3.7461 \pm 0.0029$ vs. $3.7959 \pm 0.0018$) and **$-42.9 \pm 2.3\text{ mn}$** at $H = 12$ ($3.7435 \pm 0.0014$ vs. $3.7865 \pm 0.0013$; $-50.2$ and $-43.0\text{ mn}$ on `clean_k50`). At $255.3\text{M}$ tokens, $-31.8\text{ mn}$ is already present at $H = 1$ (vs. the v1 unmatched `z_loss = 0` `LOOM-1upd` $H=1$ baseline) and IANR is flat from $H = 6$ to $H = 12$ ($-2.5 \pm 4.0\text{ mn}$, $n = 3$) while matched `LOOM-1upd` improves by $-9.4 \pm 3.1\text{ mn}$, narrowing the paired advantage by $6.9\text{ mn}$ with depth. Against the stronger published local `FL` recipe [2] ($0.25/\sqrt{H}$ scaling, $O(H)$ unshared routers, $2\times$ higher peak $\mathrm{lr} = 1.28 \times 10^{-2}$, matched `z_loss` $= 10^{-3}$, single-seed), `FL` attains slightly lower `holdout_pack_v2` NLL ($3.7410$ at $H = 6$, $3.7365$ at $H = 12$) while exhibiting $2.05\times$ higher loop-12 router load CV ($1.137$ vs. $0.554$) and $4.73\times$ higher token drop rate ($33.06\%$ vs. $6.99\%$). On an active-FLOP-matched Dense SwiGLU trunk ($0$ routers, $51.55\%$ fewer core parameters than MoE LOOM), single-seed Dense IANR beats Dense LOOM by **$-45.6$ to $-49.1\text{ mn}$** across $H \in \{3, 6, 12\}$ and is $6.3\text{ mn}$ lower than 3-seed matched-`z_loss` MoE `LOOM-1upd` at $H = 6$ on `holdout_pack_v2`. Extending single-allocation training to $459.4\text{M}$ tokens ($1{,}800$ steps, single-seed) shifts IANR's $H = 6 \to 9$ difference from $+1.6$ to **$-6.5\text{ mn}$** ($3.5943$ NLL).
4. **Single-Factor Attribution Controls, Stratum Anatomy, and Inference Depth Control to $H_{\mathrm{eval}} = 16$ (Section 6).** Single-factor controls isolate three specific architectural choices: removing only input re-injection from IANR (`Nested-Unanch`, $\beta_t = 0$) degrades `holdout_pack_v2` NLL by **$+41.8\text{ mn}$** at $H = 6$ and **$+41.3\text{ mn}$** at $H = 12$ ($+46.9\text{ mn}$ on Dense $H = 12$) with a $+1.6\text{ mn}$ $H = 6 \to 12$ regression, whereas the larger $+33.2\text{ mn}$ regression of `Unanchored-TCDR` reflects multi-factor recipe differences at $H = 12$. Zeroing all depth-clock and kinematic conditioning (`ianr_static_film`, `MASKS['static_film'] = (0,)`) at $H = 12$ preserves low load CV ($0.473$) and adds $+1.94\text{ mn}$ NLL, showing that low load CV does not require trajectory or depth conditioning (whether router sharing causes low load CV is untested). Matching `soft_cap` on $\text{FDA-}z_1$ (`fda_z1_softcap` $H = 12$) reproduces $\text{FDA-}z_1$ within $+0.32\text{ mn}$. Finally, stochastic-horizon training ($h \sim \mathcal{U}\{6, \dots, 12\}$, following [7]) cuts beyond-range $H_{\mathrm{eval}} = 16$ degradation **$37.6\times$** ($+11.3$ vs. $+424.0\text{ mn}$) without improving NLL past $H_{\mathrm{train}} = 12$.

---

## 2. Related Work and Distinction

| Prior work | Core mechanism and tested scope | Limitation for deep weight-shared scaling | What this paper adds |
|---|---|---|---|
| **LOOM** [1] | $1/H$ branch scale, $1/t$ embedding mix, $O(H)$ per-loop routers, $O(HL)$ Attention Residual carry, $K_{\mathrm{seg}} = 3$ segmented updates | Multiplies AdamW steps by $\lceil H/K_{\mathrm{seg}}\rceil$; $1/H$ caps total residual horizon; $O(H)$ routers fail to extrapolate and lack a dense analog; plateaus after $H \approx 6$ | Replaces $O(H)$ routers and $O(HL)$ carry with horizon-free $\eta_t \propto t^{-1/2}$ spherical anchoring, $O(1)$ shared routing, and a decoupled convex readout canvas; $-42.9$ to $-50.2\text{ mn}$ gains over objective-matched `LOOM-1upd` across MoE and Dense trunks |
| **Update-count & LR audit** [2] | Deconfounds $K_{\mathrm{seg}} = 3$ updates via batch repetition and sweeps LR on 34M MoE (`FL` recipe with $\gamma \propto H^{-1/2}$ at $\mathrm{lr} = 1.28 \times 10^{-2}$) | Retains LOOM's $O(H)$ unshared routers, per-layer norm, and decaying $1/t$ mix; exhibits high router load CV and token drop rates under `FL` | Evaluates `FL` directly alongside `IANR` under matched `router_z_loss`; shows `IANR` cuts loop-12 token drops $4.73\times$ and transfers to zero-router Dense SwiGLU while `FL` at $2\times$ LR retains a small NLL edge |
| **Huginn** [7], **Saunshi et al.** [8] & **DEQ** [9] | Repeated input injection (including additive injection at smaller scales), loop-end RMSNorm, randomly sampled training recurrence counts, untied prelude/coda + $2d \times d$ adapters [7, Sections 2.1–2.2]; latent-thought looping analysis [8]; implicit fixed points [9] | Untied prelude/coda blocks and $2d^2$ adapters add parameter/FLOP overhead; does not analyze $t^{-1/2}$ spherical dilution regimes or MoE routing | Explicitly builds on [7]'s repeated input injection, loop-end RMSNorm, and randomized horizons; adds exact Proposition 1 asymptotics, zero-extra-layer Pass-1 self-prelude ($\text{FDA-}z_1$), $O(1)$ shared MoE routing, and single-factor controls |
| **SMELT** [3] & **Bai et al.** [4] | Compute/budget-matched looped MoE via middle-layer $H = 2$ looping [3, Section 3.5] or unlooped outer stages + expert reallocation [4] | Avoids deep pure-block recurrence ($H = 3, 4$ degrade under narrower width in [3]; [4] uses a single-pass outer core alongside inner loop stages) | Stabilizes 100% weight-shared 4-layer recurrence up to $H = 12$ without untied outer layers, transferring to zero-router Dense SwiGLU |
| **MoLT** [5] & **Loop-$\mu$P** [6] | Cross-loop KV reuse restarting from embeddings (`MoLT-KV`) or loop residual (`MoLT-R`) [5]; $1/N$ residual scaling for hyperparameter transfer in dense loops [6] | `MoLT-KV` trades away same-position latent state refinement; $1/N$ scaling caps integrated path length as $O(1)$ | Preserves same-position latent state refinement with unbounded $\Theta(\sqrt{H})$ path budget stabilized by spherical re-anchoring |
| **Loop adapters, schedules & BP studies** [10–15] | $O(H)$ per-loop LoRA [10], backward-window trade-offs [11, 12], pass schedules [13, 15], cyclic fixed-point probes [14] | $O(H)$ adapters tie capacity to fixed $H$; truncation analyses do not isolate spherical anchor schedules | Isolates input re-injection, anchor identity, trajectory/depth conditioning, and stochastic-horizon inference braking up to $H_{\mathrm{eval}} = 16$ |

Within `r/scaling_loop_transformers`, paper [2] established essential experimental hygiene—specifically single-update end-to-end backpropagation, learning-rate bracketing above the supplied $4 \times 10^{-4}$ rate, multi-seed paired differences, and 50-token training-span overlap checks—which we adopt and extend throughout this work. Concurrent forum experiments [16] also observed that adding $O(H)$ per-loop rank-8 attention adapters ($+0.44\text{M}$ parameters) or expanding routed experts to 16 ($+6.3\text{M}$ parameters) lowered overall loss without improving the $H = 6 \to 9$ slope. Our single-factor controls and evaluations clarify which gains arise from input re-injection, conditioning, and learning-rate / step-scale recipes.

---

## 3. Theory and Method: Prefix-Nested Spherical Anchor Recurrence

### 3.1 Diagnosis of LOOM and the Idealized Spherical Anchor Trichotomy

Let $x_i^{(0)} = \operatorname{RMSNorm}(e_i)$ denote the unit-RMS token embedding at sequence position $i$, where $\operatorname{RMS}(v) = \sqrt{\frac{1}{d}\sum_{k=1}^{d} v_k^2 + \epsilon}$ ($\epsilon = 10^{-6}$ in implementation). Three structural properties of reference LOOM [1] motivate our architecture:

1. **Horizon-coupled residual throttling (`inv_h`) and clock mismatch:** Reference LOOM scales every attention and FFN write by $\gamma(H) = \frac{\lambda}{\sqrt{L} H}$ ($\lambda = 0.5, L = 4 \implies \gamma(H) = \frac{0.25}{H}$), capping the summed $2 L H$ residual step budget at $2 L H \gamma(H) = 2.0$ for every $H \ge 1$ (and each loop's per-sublayer-type budget at $L \gamma(H) = 1/H$). Doubling $H$ from $6$ to $12$ halves Pass 1's step size, mutating early-loop representations whenever $H$ changes. Meanwhile, LOOM's `loop_start_mix_soft` re-injects $x_i^{(0)}$ with weight $g_t = \frac{0.25}{t}$ independent of $H$, so at $H = 12$ loop 2's raw-embedding pull ($0.125$) exceeds that loop's per-sublayer-type residual budget ($L\gamma(12) = 1/12 \approx 0.083$), while by $t = 12$ the anchor decays to $0.021$.
2. **Intermediate vocabulary supervision and update multiplication under $K_{\mathrm{seg}} = 3$:** Applying full `LMHead` cross-entropy every $K_{\mathrm{seg}} = 3$ loops both multiplies AdamW steps by $\lceil H / 3 \rceil$ and supervises intermediate states directly in the output token-logit subspace. In our Phase 1 diagnostic of reference `L6-successor` ($2{,}000$ updates) relative to `REF_L3` ($1{,}000$ updates), $84.2\%$ of the loop-$6$ `validation` NLL difference is already present at loop $3$ (mixing extra updates with intermediate supervision), and loop-$4$ MoE top-2 Jaccard similarity drops from $0.745$ to $0.196$.
3. **Loop-blind sublayers with $O(H)$ unshared routers:** Attention and shared FFNs receive no explicit trajectory or state-velocity signal, while `router_per_loop = true` allocates $H$ independent router matrices ($8{,}192 H$ parameters) that cannot extrapolate to $H_{\mathrm{eval}} > H_{\mathrm{train}}$ and have no counterpart in dense Transformers.

To decouple Pass $t$ from the total horizon $H$ while keeping total trajectory length unbounded as $H$ grows, consider a **prefix-nested** step schedule $\eta_t = \frac{\lambda_0}{\sqrt{L t}}$ on a loop-end normalized stream (`stream_norm_mode = loop_end`, retaining identity skip paths across the $L$ layers within each loop). Because $\sum_{t=1}^{H} \eta_t = \Theta(\sqrt{H})$, coherent updates can traverse an $O(\sqrt{H})$ geodesic horizon. On the exact sphere, however, repeated normalization introduces quadratic dilution of any fixed reference direction.

**Proposition 1 (Spherical Anchor Trichotomy on the Exact Unit-RMS Sphere).** *Let $\mathcal{S}_d^\circ = \{v \in \mathbb{R}^d : \|v\|_2 = \sqrt{d}\}$ denote the exact ($\epsilon = 0$) unit-RMS sphere with radial projection $\Pi_{\mathcal{S}}(v) = \sqrt{d}\, v / \|v\|_2$. Fix a unit-RMS anchor $a^{\mathrm{anc}} \in \mathcal{S}_d^\circ$, constant $c > 0$, step schedule $\nu_t = c t^{-1/2}$ ($t \ge 2$), and initial state $z^{(1)} \in \mathcal{S}_d^\circ$ with alignment $m_1 = \frac{1}{d}\langle z^{(1)}, a^{\mathrm{anc}}\rangle$. Suppose for each $t \ge 2$, $\hat{u}^{(t)} \in \mathcal{S}_d^\circ$ is orthogonal to $z^{(t-1)}$, $a^{\mathrm{anc}}$, and any tracked orthogonal feature $v_\perp \in \mathcal{S}_d^\circ$ ($v_\perp \perp a^{\mathrm{anc}}$) written at pass $s \ge 1$, and define*

$$
\tilde{z}^{(t-1)} = \Pi_{\mathcal{S}}\!\left(z^{(t-1)} + \beta_t a^{\mathrm{anc}}\right), \qquad z^{(t)} = \Pi_{\mathcal{S}}\!\left(\tilde{z}^{(t-1)} + \nu_t \hat{u}^{(t)}\right).
$$

*Then $m_t = \frac{1}{d}\langle z^{(t)}, a^{\mathrm{anc}}\rangle$ satisfies the exact scalar recurrence*

$$
m_t = \frac{m_{t-1} + \beta_t}{\sqrt{1 + 2\beta_t m_{t-1} + \beta_t^2}\,\sqrt{1 + c^2 / t}}, \qquad t \ge 2,
$$

*and the component along $v_\perp$ written at pass $s$ ($1 \le s < H$) is multiplied across passes $r = s+1, \dots, H$ by the exact contraction factor*

$$
C_{s \to H} = \prod_{r=s+1}^{H} \left(1 + 2\beta_r m_{r-1} + \beta_r^2\right)^{-1/2}\left(1 + \frac{c^2}{r}\right)^{-1/2}.
$$

*Evaluating three canonical schedules as $H \to \infty$ (with $\Theta(\cdot)$ constants uniform over $1 \le s < H$ for $C_{s \to H}$) yields:*

1. **Subcritical Washout ($\beta_t \equiv 0$ with $m_1 \neq 0$, or $\beta_t = b / t^2$ with $b > 0$ and $m_1 \in [0, 1]$):**
   - *If $\beta_t \equiv 0$ and $m_1 \neq 0$, then $m_H = \Theta(H^{-c^2 / 2}) \to 0$ and $C_{s \to H} = \Theta\!\big((s/H)^{c^2 / 2}\big)$.*
   - *If $\beta_t = b / t^2$ ($b > 0$, $m_1 \in [0, 1]$), then $m_H \to 0$ across three sub-regimes governed by $c^2$:*
     $$
     m_H = \begin{cases}
     \Theta(H^{-c^2 / 2}), & 0 < c^2 < 2, \\[4pt]
     \dfrac{b \ln H}{H}\,(1 + o(1)), & c^2 = 2 \quad \text{(resonant case)}, \\[6pt]
     \dfrac{2 b}{(c^2 - 2) H}\,(1 + o(1)), & c^2 > 2,
     \end{cases}
     $$
     *and $C_{s \to H} = \Theta\!\big((s/H)^{c^2 / 2}\big)$.*
2. **Supercritical Constant Anchoring ($\beta_t \equiv \beta_0 > 0$, $m_1 \in (-1, 1]$):** *Alignment converges toward $1$ according to*
   $$
   m_H = 1 - \frac{A}{H} + O(H^{-2}), \qquad A = \frac{c^2 (1 + \beta_0)^2}{2 \beta_0 (2 + \beta_0)},
   $$
   *and substituting $m_{r-1} = 1 - A/r + O(r^{-2})$ into $C_{s \to H}$ yields exponential contraction modulated by a reduced polynomial prefactor:*
   $$
   C_{s \to H} = \Theta\!\left((1 + \beta_0)^{-(H - s)} \left(\frac{s}{H}\right)^{\frac{c^2 (1 + \beta_0)}{2(2 + \beta_0)}}\right).
   $$
3. **Critical $1/t$ Equilibrium ($\beta_t = 2\beta_0 / t$ for $t \ge 2$, $\beta_0 > 0$, $m_1 \in (-1, 1]$):** *Alignment converges to the interior equilibrium*
   $$
   m_\infty = \frac{\sqrt{\rho^2 + 4} - \rho}{2} \in (0, 1), \qquad \rho = \frac{c^2}{4\beta_0},
   $$
   *at rate $|m_t - m_\infty| = O\!\big(t^{-\min(\alpha, 1)} (\ln t)^{\mathbb{I}(\alpha = 1)}\big)$ where $\alpha = 4\beta_0 m_\infty + \frac{c^2}{2} = 2\beta_0\sqrt{\rho^2 + 4} > 0$, and orthogonal retention follows the power law*
   $$
   C_{s \to H} = \Theta\!\left(\left(\frac{s}{H}\right)^{2\beta_0 m_\infty + \frac{c^2}{2}}\right).
   $$

*Proof.* Since $\frac{1}{d}\|z^{(t-1)} + \beta_t a^{\mathrm{anc}}\|_2^2 = 1 + 2\beta_t m_{t-1} + \beta_t^2$ (strictly positive for $m_{t-1} > -1$), projecting to $\mathcal{S}_d^\circ$ yields $\tilde{m}_{t-1} = (m_{t-1} + \beta_t)(1 + 2\beta_t m_{t-1} + \beta_t^2)^{-1/2}$ and scales any component along $v_\perp$ by $(1 + 2\beta_t m_{t-1} + \beta_t^2)^{-1/2}$. Adding $\nu_t \hat{u}^{(t)}$ orthogonal to $\tilde{z}^{(t-1)}$, $a^{\mathrm{anc}}$, and $v_\perp$ produces squared RMS $1 + c^2/t$, giving the exact recurrence for $m_t$ and product $C_{s \to H}$.
- *Regime 1:* For $\beta_t \equiv 0$, $P_t = \prod_{k=2}^t (1 + c^2/k)^{-1/2} = \kappa_0 t^{-c^2/2}(1 + O(t^{-1}))$ ($\kappa_0 > 0$) gives $m_H = m_1 P_H$ and $C_{s \to H} = P_H / P_s$. For $\beta_t = b/t^2$ ($b > 0, m_1 \in [0, 1]$), $m_t \in (0, 1)$ and $m_t \le (1 - \frac{c^2}{2t} + O(t^{-2})) m_{t-1} + b t^{-2} + O(t^{-3}) \implies m_t \to 0$. Dividing by $P_t$ yields $\frac{m_t}{P_t} - \frac{m_{t-1}}{P_{t-1}} = \frac{b(1 - m_{t-1}^2) + O(t^{-2})}{t^2 P_{t-1}\sqrt{1 + c^2/t}} = \frac{b}{\kappa_0} t^{c^2/2 - 2}(1 + o(1))$. Summing over $t = 2, \dots, H$ gives a convergent positive series for $0 < c^2 < 2$, $\frac{b}{\kappa_0}\ln H$ (hence $m_H \sim (b\ln H)/H$) at $c^2 = 2$, and $\frac{b}{\kappa_0}\frac{H^{c^2/2 - 1}}{c^2/2 - 1}$ (hence $m_H \sim \frac{2b}{(c^2 - 2)H}$) for $c^2 > 2$; since $\sum_{r=2}^\infty |\ln(1 + 2\beta_r m_{r-1} + \beta_r^2)| < \infty$, $C_{s \to H} = \Theta((s/H)^{c^2/2})$.
- *Regime 2:* For $\beta_t \equiv \beta_0 > 0$ and $m_1 \in (-1, 1]$, $f(m) = (m + \beta_0)(1 + 2\beta_0 m + \beta_0^2)^{-1/2}$ is strictly increasing with $f(1 - \delta) = 1 - \frac{\delta}{(1+\beta_0)^2} + O(\delta^2)$ as $\delta \to 0^+$. Thus $\delta_t = 1 - m_t \to 0$ obeys $\delta_t = \frac{\delta_{t-1}}{(1+\beta_0)^2} + \frac{c^2}{2t} + O(\delta_{t-1}^2 + t^{-2})$, whose unique asymptotic solution is $\delta_t = A/t + O(t^{-2})$ with $A = \frac{c^2/2}{1 - (1+\beta_0)^{-2}} = \frac{c^2(1+\beta_0)^2}{2\beta_0(2+\beta_0)}$. Substituting $m_{r-1} = 1 - A/r + O(r^{-2})$ gives $(1 + 2\beta_0 m_{r-1} + \beta_0^2)^{-1/2} = (1+\beta_0)^{-1}(1 + \frac{c^2}{2(2+\beta_0)r} + O(r^{-2}))$; multiplying by $(1 + c^2/r)^{-1/2} = 1 - \frac{c^2}{2r} + O(r^{-2})$ yields per-step log-factor $-\ln(1+\beta_0) - \frac{c^2(1+\beta_0)}{2(2+\beta_0)r} + O(r^{-2})$, and summing over $r = s+1, \dots, H$ establishes $C_{s \to H}$.
- *Regime 3:* For $\beta_t = 2\beta_0/t$ and $m_1 \in (-1, 1]$ (for $t \ge t_0$ with $2\beta_0/t_0 < 1/2$), $m_t - m_{t-1} = h(m_{t-1})/t + O(t^{-2})$ where $h(m) = 2\beta_0(1 - m^2) - \frac{c^2}{2}m$ has unique root $m_\infty \in (0, 1)$ on $[-1, 1]$ with $h'(m_\infty) = -\alpha < 0$. Writing $e_t = m_t - m_\infty$, standard discrete ODE bounds give $|e_t| = O(t^{-\min(\alpha, 1)}(\ln t)^{\mathbb{I}(\alpha = 1)})$; since $\alpha > 0$, $\sum_{r=2}^\infty |e_{r-1}|/r < \infty$, giving $\ln C_{s \to H} = -(2\beta_0 m_\infty + c^2/2)\ln(H/s) + O(1)$ uniformly in $1 \le s < H$. $\square$

Numerical iteration of the exact scalar map up to $H = 10^6$ (`results/verified_paper_claims.md`) confirms both asymptotic regimes: at $c^2 = 2, b = 1.0, m_1 = 0.5$, $H m_H / (b \ln H)$ approaches $1$ slowly (from $1.0770$ at $H = 10^3$ to $1.0393$ at $H = 10^6$, still $\approx 3.9\%$ above $1$ due to the $O(1/\ln H)$ correction); at $\beta_0 = 0.25, c^2 = 2, s = 6$, the observed polynomial retention exponent after removing $(1+\beta_0)^{-(H-s)}$ converges to $0.555549$ at $H = 10^6$ (exact value $c^2(1+\beta_0)/[2(2+\beta_0)] = 5/9 \approx 0.555556$).

*Scope and bridge to trained networks.* Proposition 1 analyzes an idealized one-step-per-loop orthogonal scalar map, whereas our implementation applies $2L = 8$ soft-capped, gated sublayer writes per loop before normalizing at loop end (yielding empirical per-loop $c_{\mathrm{eff}}(t) = s_t \sqrt{t} \in [0.322, 0.528]$ on `Nested-Unanch` and $[0.366, 0.521]$ on `Unanchored-TCDR`). Proposition 1 does **not** prove bounds on lexical NLL or induction performance, and declining cosine or nearest-embedding recovery does not by itself prove that token information is lost (an invertible map can preserve identity while defeating nearest-embedding decoding). Rather, Proposition 1 motivates the **design hypothesis** tested empirically in Sections 5–6: persistent re-anchoring ($\beta_t > 0$) may counteract dilution under $t^{-1/2}$ stepping, while constant raw-$x^{(0)}$ anchoring may contract intermediate features more strongly than Pass-1 contextual anchoring ($z^{(1)}$) or $1/t$ anchoring.

### 3.2 Architecture: IANR, $\text{FDA-}z_1$, and CSER

Starting from initial state $z_i^{(0)} = x_i^{(0)} = \operatorname{RMSNorm}(e_i) \in \mathbb{R}^d$ stored in FP32, each recurrent pass $t \in \{1, \dots, H\}$ executes four lightweight, horizon-free operations (`src/tcdr_model.py`):

**1. Detached Kinematic & Absolute-Depth Sensor $\phi_{i,t} \in \mathbb{R}^8$.** At the start of pass $t$, before modifying $z_i^{(t-1)}$, we compute an 8-dimensional token-wise trajectory feature vector without $t/H$ phase clocks (`cond_mode = abs_t_kin`):

$$
\phi_{i,t} = \left[1,\; \frac{\ln t}{\ln 8},\; \frac{1}{t},\; \frac{t - 1}{t + 2},\; 0,\; 0,\; \tilde{\delta}_{i,t},\; \tilde{d}_{i,t}\right]^\top,
$$

where for $t > 1$ (and $0$ at $t = 1$),

$$
\tilde{\delta}_{i,t} = \operatorname{clip}_{[0, 5]}\!\left(\operatorname{stopgrad}\frac{\operatorname{RMS}(z_i^{(t-1)} - z_i^{(t-2)})}{\operatorname{RMS}(z_i^{(t-1)}) + \epsilon}\right), \qquad \tilde{d}_{i,t} = \operatorname{clip}_{[0, 5]}\!\left(\operatorname{stopgrad}\frac{\operatorname{RMS}(z_i^{(t-1)} - z_i^{(0)})}{\operatorname{RMS}(z_i^{(t-1)}) + \epsilon}\right)
$$

measure scale-invariant single-step relative velocity and cumulative displacement from $z_i^{(0)}$.

**2. Persistent Spherical Re-Anchoring ($t \ge 2$).** Building on repeated additive input injection and loop-end RMSNorm in [7, Section 2.1], Pass $t = 1$ runs directly on $z_i^{(0)}$ and records the contextualized first-draft representation $z_i^{(1)}$. For every pass $t \ge 2$, we re-anchor with learnable scalar strength $\beta_0 = \operatorname{softplus}(\beta_{\mathrm{raw}})$ (initialized to $\beta_0 = 0.25$):

$$
z_i^{(t,0)} = \operatorname{RMSNorm}\!\left(z_i^{(t-1)} + \beta_t a_i^{\mathrm{anc}}\right), \qquad (a_i^{\mathrm{anc}}, \beta_t) = \begin{cases} (x_i^{(0)},\; \beta_0) & \text{(IANR: raw token anchor)}, \\ (z_i^{(1)},\; \beta_0) & \text{($\text{FDA-}z_1$: Pass-1 contextualized anchor)}, \\ (x_i^{(0)},\; \frac{2}{t}\beta_0) & \text{(CSER: critical $1/t$ token anchor)}. \end{cases}
$$

Notice that $\text{FDA-}z_1$ uses Pass 1 of the *same* weight-shared 4-layer block as a zero-extra-parameter contextualized prelude (cf. untied prelude layers in [7]), while exact prefix nesting is preserved: for any $H_1 < H_2$ sharing weights, forward states $z^{(1)}, \dots, z^{(H_1)}$ are bit-for-bit identical.

**3. Trajectory-Conditioned Sublayers, Soft-Capped Peri-LN, and $O(1)$ Shared Routing.** Across layers $\ell = 1, \dots, L$ within pass $t$, each attention and FFN/MoE sublayer applies a zero-initialized affine + rank-$r$ ($r = 16$) pre-norm modulator to $s = z_i^{(t,\ell-1)}$:

$$
\tilde{s}_{i,t} = \bar{s} \odot (1 + W_\gamma \phi_{i,t}) + U_{\mathrm{sub}}\!\left(\tanh(V_{\mathrm{sub}} \bar{s}) \odot (W_\alpha \phi_{i,t})\right), \qquad \bar{s} = \operatorname{RMSNorm}(s),
$$

with $W_\gamma = 0$, $U_{\mathrm{sub}} = 0$, and $V_{\mathrm{sub}}, W_\alpha \sim \mathcal{N}(0, 0.0625^2)$ so step-0 forward passes match clean Pre-LN exactly while $\nabla_{U_{\mathrm{sub}}}\mathcal{L} \neq 0$ from the first backward pass. For MoE layers ($E = 8$ routed experts, top-$k = 2$, $2$ shared experts), a **single** $O(1)$ router per layer computes modulated logits $\ell_{i,t} = W_r \tilde{s}_{i,t} + B_r \phi_{i,t}$ ($B_r = 0$ at initialization). As Section 6.3 shows via `ianr_static_film`, low load CV does not require depth-clock or kinematic conditioning, while all trajectory/depth conditioning together contributes $1.94\text{ mn}$ at $H = 12$.

Instead of forcing unit-RMS Peri-LN [17] on branch outputs, we apply smooth magnitude soft-capping (`soft_cap` in IANR and `fda_z1_softcap`; `soft_cap_affine` with learnable unit-initialized gain in $\text{FDA-}z_1$ and CSER) paired with a $[0, \infty)$ softplus write gate and horizon-free step scale $\eta_t = \frac{\lambda_0}{\sqrt{L t}}$ ($\lambda_0 = 1.0$):

$$
\operatorname{SoftCap}_C(b) = b \cdot \frac{C \tanh(\operatorname{RMS}(b)/C)}{\operatorname{RMS}(b)}, \qquad g_{\mathrm{write}}(\phi_{i,t}) = \operatorname{softplus}(b_{\mathrm{write}} + w_{\mathrm{write}}^\top \phi_{i,t}),
$$

with $C = 2.5$, $w_{\mathrm{write}} = 0$, and $b_{\mathrm{write}} = \ln(e - 1)$ so $g_{\mathrm{write}} = 1$ at initialization. After all $L$ layers execute on the unprojected FP32 skip stream, loop-end normalization sets $z_i^{(t)} = \operatorname{RMSNorm}(z_i^{(t,L)})$.

**4. Decoupled Convex Readout Canvas $u^{(t)}$.** To decouple output logits from the $d$-dimensional working state $z_i^{(t)}$ while avoiding $1/H$ uniform-averaging dilution, we maintain a parallel FP32 readout canvas $u_i^{(t)} \in \mathbb{R}^d$:

$$
v_i^{(t)} = (I_d + W_\Delta)\operatorname{RMSNorm}(z_i^{(t)}), \qquad u_i^{(t)} = \begin{cases} v_i^{(1)}, & t = 1, \\ (1 - a_{i,t}) u_i^{(t-1)} + a_{i,t} v_i^{(t)}, & t \ge 2, \end{cases}
$$

where $a_{i,t} = \sigma(w_a^\top \phi_{i,t} + b_a)$ with $W_\Delta = 0$, $w_a = 0$, and $b_a = +2.0$ ($a_{i,t} \approx 0.88$ at step 0). Final logits are read once at the terminal pass $H$ as $\operatorname{LMHead}(\operatorname{RMSNorm}(u_i^{(H)}))$.

### 3.3 Complexity in Loop Depth $H$ and Model Width $d$

| Resource | Native LOOM ($K_{\mathrm{seg}} = 3$) [1] | Single-Update LOOM (`LOOM-1upd`) | Proposed IANR / $\text{FDA-}z_1$ |
|---|---|---|---|
| **Net extra params vs. $H = 1$ LOOM core** | $L E d (H - 1)$ ($O(H L E d)$) | $L E d (H - 1)$ ($O(H L E d)$) | **$0$ as $H$ grows** ($+147{,}794$ net vs. LOOM $H=1$; $+0.43\%$ at 34M) |
| **Cross-loop carry state per token** | $(2 L H + 2) d$ (`DualAxisCarry`, $O(H L d)$) | $(2 L H + 2) d$ ($O(H L d)$) | **$4 d$ (IANR) or $5 d$ ($\text{FDA-}z_1$)** ($O(d)$, independent of $H, L$) |
| **Optimizer steps & `LMHead` passes / batch** | $\lceil H / 3 \rceil$ updates, $\lceil H / 3 \rceil$ `LMHead` CE | $1$ update, $1$ `LMHead` CE | **$1$ update, $1$ `LMHead` CE** |
| **Training activation memory** | $O(K_{\mathrm{seg}} L N d)$ (truncated BP) | $O(H L N d)$ eager | $O(H L N d)$ eager, or **$O(L N d + H N d)$** loop-checkpointed |
| **Forward active FLOPs / token** | $H \cdot \mathrm{FLOP}_{\mathrm{block}} + \lceil H/3\rceil \mathrm{FLOP}_{\mathrm{head}}$ | $H \cdot \mathrm{FLOP}_{\mathrm{block}} + \mathrm{FLOP}_{\mathrm{head}}$ | $H \cdot \mathrm{FLOP}_{\mathrm{block}} + \mathrm{FLOP}_{\mathrm{head}} + O(H L d r + H d^2)$ ($+2.0\%$ at $H = 6$) |

At $d = 256, L = 4, r = 16$, IANR has $9{,}069{,}906$ core parameters ($34{,}235{,}730$ total) across **every** $H \in \{1, 3, 6, 9, 12, 16\}$—a net difference of $+147{,}794$ parameters over LOOM $H = 1$ ($8{,}922{,}112$ core, reflecting added modulators/readout weights minus removed LOOM norm/carry weights), whereas LOOM's core grows by $8{,}192$ per loop ($9{,}012{,}224$ at $H = 12$). For large-$H$ training beyond 32 GB VRAM, `loop_checkpointing = true` checkpoints only $(z^{(t)}, z^{(t-1)}, u^{(t)})$ at loop boundaries—verified to match uncheckpointed gradients to $10^{-6}$ tolerance on CPU—reducing activation memory to $O(L N d + H N d)$.

### 3.4 Terminal Fixed-$H$ vs. Stochastic-Horizon Guidance

Under fixed-$H$ training, cross-entropy is evaluated solely at $t = H$: nothing penalizes nonzero angular velocity $\|\Delta z^{(H)}\|$ at $t = H$, so iterating zero-shot to $H_{\mathrm{eval}} = 16 > H$ can overshoot the target logit manifold. Following randomized training recurrence counts in [7, Section 2.2], because IANR is strictly horizon-free and prefix-nested, we evaluate per-microbatch stochastic horizons $h \sim \mathcal{U}\{H_{\min}, \dots, H\}$:

- **Terminal-window soft rendezvous (`IANR-randH10`, $h \sim \mathcal{U}\{10, 11, 12\}$):** Supervises passes $10 \dots 12$ while leaving passes $1 \dots 9$ unconstrained.
- **Broad anytime rendezvous (`IANR-randH6`, $h \sim \mathcal{U}\{6, \dots, 12\}$):** Supervises every pass from $6$ to $12$, stabilizing both in-range truncation and beyond-range extrapolation.

---

## 4. Experimental Setup and Decontaminated Evaluation Protocol

### 4.1 Model Backbones, Matched Training Objectives, and Resolved Provenance

All experiments build on the pinned `r/scaling_loop_transformers` v3 codebase and FineWeb-Edu dataset (`common-pack-002/train`, $1{,}101{,}651{,}802$ tokens across $1{,}645{,}874$ `epoch_0` documents; vocabulary $V = 49{,}152$, sequence length $1{,}024$ with document-boundary attention masking). Exact per-run architecture records are archived in `resolved_architecture.json` inside `paper/supplement.zip`:

- **8+2 MoE Backbone (`34.1M–34.2M` parameters):** $L = 4$ layers, hidden size $d = 256$, **$4$ query heads and $2$ key-value heads** (grouped-query attention, head dim $64$, RoPE $\theta = 10{,}000$), $E = 8$ routed SwiGLU experts (intermediate size $256$, top-$2$ sigmoid routing with capacity factor $1.5$, **load-balance bias update rate $2 \times 10^{-3}$**, router $z$-loss coefficient $10^{-3}$) plus $2$ shared experts. Untied `embed_tokens` and `LMHead` account for $25{,}165{,}824$ parameters ($73.5\%\text{--}73.8\%$ of total).
- **Active-FLOP-Matched Dense SwiGLU Backbone (`29.36M–29.51M` parameters, `0` routers):** Replaces the entire MoE layer with a single dense SwiGLU FFN of intermediate size $1{,}024$ (`expansion = 6.0`, giving $\frac{2}{3} \times 6 \times 256 = 1{,}024$ under the standard SwiGLU $2/3$ scaling convention, with Lecun $1/\sqrt{d} = 0.0625$ gate/up initialization), giving $89.85\text{M}$ vs. $89.95\text{M}$ active forward FLOPs/token at $H = 6$ ($99.89\%$ parity) while cutting 4-layer core parameters by **$51.55\%$** relative to MoE LOOM $H = 6$ ($4{,}342{,}866$ in Dense IANR vs. $8{,}963{,}072$ in MoE LOOM $H = 6$; Dense LOOM has $4{,}195{,}328$ core parameters). Correspondingly, `Dense-LOOM` removes all MoE experts and per-loop routers while retaining LOOM's `inv_h` $\gamma = 0.25/H$ residual scaling, $1/t$ raw-embedding mix, `per_layer_out_norm`, and `DualAxisCarry` Attention Residuals.
- **Objective Parity Disclosure (`router_z_loss = 1e-3`) & Restart Accounting:** Both the reference `MoEFFN` (`models/moe.py`) and `TCDRMoEFFN` (`src/tcdr_model.py`) compute the identical router $z$-loss formula $\mathrm{mean}(\operatorname{logsumexp}(\ell)^2)$ with coefficient $10^{-3}$. In our initial v1 `LOOM-1upd` runs, however, `Trainer.step` added the auxiliary term only for `TCDRLoopedTransformer` (leaving v1 `LOOM-1upd` at effective `router_z_loss_coef = 0`; historical TCDR/IANR runs added the term without per-update logging, `router_z_loss_logged_updates = 0`). To enforce exact objective parity on the primary MoE comparison, we wrapped the reference LOOM core (`RouterLossLoopedTransformer` in `src/modeling.py`) to add and log the identical per-(loop, layer) $10^{-3}$ router $z$-loss on every update (`1,000/1,000` logged updates) and re-ran all three paired seeds ($0, 1, 2$) at $H \in \{6, 12\}$ (`LOOM-1upd (matched z-loss)`) as well as Recipe `FL`. One matched run (`solstice_p1v2_loom_1upd_zloss_lr64e4_h12_s2_r3`) was restarted cleanly from step 0 after two earlier attempts (`r1`, `r2`) were interrupted by host-level platform restarts; no other matched run required restarts, and all 64 completed training runs had zero spike skips. Comparisons that still reference v1 (`z_loss = 0`) `LOOM-1upd` (`H=1, 3`, Table 3 `1,800`-step runs, Table 6 strata) are explicitly marked throughout.
- **Deconfounded Optimizer & Schedule:** Every trained arm uses **strictly one AdamW update per global batch** (`update_mode = e2e_1upd`, $\beta_1 = 0.9, \beta_2 = 0.95, \epsilon = 10^{-8}$), global batch size $256 \times 1{,}024$ ($\approx 255.26\text{M}$ target tokens over $1{,}000$ steps; $459.40\text{M}$ tokens over single-allocation $1{,}800$-step runs), WSD schedule ($100$ linear warmup steps, constant plateau, final $10\%$ linear decay to $0.1\times$ peak LR), weight decay $0.1$ ($0.0$ on 1D/low-rank modulator parameters), non-finite loss/gradient guard, and decoupled peripheral-vs-core gradient norm clipping at $1.0$ (`decouple_grad_clip = true`).
- **Primary Learning Rate & Multi-Seed Design:** All primary depth curves, single-factor controls, Dense transfers, and $1{,}800$-step runs use uniform peak $\mathrm{lr} = 6.4 \times 10^{-3}$ (`core_lr_depth_exp = 0.0`, following Appendix A). Section 5.4 additionally evaluates the published `FL` recipe [2] at its stronger peak $\mathrm{lr} = 1.28 \times 10^{-2}$ (`0.25/sqrt(H)` scaling, matched `router_z_loss = 1e-3`). Seed $0$ uses the canonical shared initialization (`four-arm-001/shared/canonical`) and data seed $0$; Seeds $1$ and $2$ draw independent full weight initializations and independent data-order permutations (`init_seed = data_seed` $\in \{1, 2\}$), paired identically between `LOOM-1upd` and `IANR`.

### 4.2 Three-Cohort Evaluation & Exact $k = 50$ Span Decontamination

We evaluate on three document-disjoint FineWeb-Edu cohorts ($60$ microbatches $\times 16 \times 1{,}024$ each):

1. **Development `validation` ($960{,}052$ valid target tokens):** Supplied `common-pack-002/validation`, used during development and diagnostics.
2. **Disjoint `holdout_pack_v1` ($960{,}982$ valid target tokens):** Built from untouched Shard 1 (`001_00000.parquet`) row group $450$ ($990$ documents; $0$ document-ID and $0$ normalized-content SHA-256 overlaps with all $1{,}053{,}215$ selection-ledger documents in `isolation-count-003`).
3. **Disjoint `holdout_pack_v2` ($958{,}695$ valid target tokens):** Built from untouched Shard 1 row group $600$ ($848$ documents; $0$ ID/content overlap with both `isolation-count-003` and `holdout_pack_v1`). `holdout_pack_v2` was held strictly unviewed as a one-shot blind cohort for all 38 initial checkpoints, and was then **reused (previously scored)** for the 13 v2 control checkpoints ($51$ scored checkpoints total).

Because document-level deduplication on web corpora can still leave shared boilerplate substrings [2], `scripts/audit_holdout_spans_and_strata.py` indexes all $1{,}101{,}651{,}802$ training tokens in `common-pack-002/train` and masks every evaluation target belonging to any verbatim $k$-token training match ($k \in \{20, 50\}$):

- **`validation`:** $2.5423\%$ ($24{,}407$) $k = 20$ overlap; $1.5446\%$ ($14{,}829$) $k = 50$ overlap $\implies$ **$945{,}223$ `clean_k50` tokens**.
- **`holdout_pack_v1`:** $3.5579\%$ ($34{,}191$) $k = 20$ overlap; $2.3737\%$ ($22{,}811$) $k = 50$ overlap $\implies$ **$938{,}171$ `clean_k50` tokens**.
- **`holdout_pack_v2`:** $4.8987\%$ ($46{,}964$) $k = 20$ overlap; $3.1545\%$ ($30{,}242$) $k = 50$ overlap $\implies$ **$928{,}453$ `clean_k50` tokens**.

Every `clean_k50` target is further partitioned model-freely into four mutually exclusive linguistic strata (`holdout_pack_v2` shares): (i) **`long_induction`** ($14.08\%$ overall; $131{,}363$ `clean_k50` tokens): exact in-document `[A][B] ... [A] -> [B]` bigram match at distance $\ge 32$ tokens; (ii) **`short_repeat`** ($5.38\%$; $49{,}891$ `clean_k50`): exact in-document bigram repeat at distance $1 \dots 31$; (iii) **`high_surprisal`** ($44.15\%$; $409{,}860$ `clean_k50`): non-repeat tokens whose smoothed training-corpus bigram NLL ($\alpha = 0.1$) exceeds the validation median ($5.1280\text{ nats}$); and (iv) **`routine_syntax`** ($36.39\%$; $337{,}339$ `clean_k50`): non-repeat tokens with bigram NLL $\le 5.1280\text{ nats}$.

---

## 5. Main Results: Objective-Matched Depth Curves, Dense Transfer, Token Horizons, and Recipe `FL`

### 5.1 Objective-Matched Three-Seed MoE Depth Scaling ($H \in \{1, 3, 6, 12\}$)

Table 1 reports negative log-likelihood across all three evaluation cohorts for **objective-matched (`router_z_loss` $= 10^{-3}$) `LOOM-1upd`** and `IANR` at $\mathrm{lr} = 6.4 \times 10^{-3}$, including 3-seed means and sample standard deviations at $H \in \{6, 12\}$ and single-seed anchor points at $H \in \{1, 3, 9\}$ ($H \in \{1, 3\}$ `LOOM-1upd` rows are from the v1 `z_loss = 0` sweep and marked with $\dagger$). Every reported number in Sections 5–6 is verified against `results/verified_paper_claims.md`.

| Cohort / Metric | Depth $H$ | `LOOM-1upd` (`z_loss` $= 10^{-3}$) | `IANR` (`z_loss` $= 10^{-3}$) | Paired Contrast (`IANR` minus `LOOM-1upd`) |
|---|---:|---:|---:|---:|
| **`holdout_pack_v2` (All)** | 1 | $3.913460^\dagger$ ($n=1$) | 3.881698 ($n=1$) | $-0.031762^\dagger$ ($-31.8\text{ mn}$) |
| | 3 | $3.813809^\dagger$ ($n=1$) | 3.775834 ($n=1$) | $-0.037975^\dagger$ ($-38.0\text{ mn}$) |
| | 6 | $3.795898 \pm 0.001768$ ($n=3$) | $\mathbf{3.746056 \pm 0.002927}$ ($n=3$) | $\mathbf{-0.049842 \pm 0.004695}$ ($\mathbf{-49.8\text{ mn}}$) |
| | 9 | n/a | 3.744402 ($n=1$) | n/a |
| | 12 | $3.786462 \pm 0.001336$ ($n=3$) | $\mathbf{3.743517 \pm 0.001401}$ ($n=3$) | $\mathbf{-0.042945 \pm 0.002338}$ ($\mathbf{-42.9\text{ mn}}$) |
| | $6 \to 12$ $\Delta$ | $-0.009435 \pm 0.003088$ | $-0.002538 \pm 0.003979$ | — |
| **`holdout_pack_v2` (`clean_k50`)** | 6 | $3.802015 \pm 0.002128$ ($n=3$) | $\mathbf{3.751805 \pm 0.002527}$ ($n=3$) | $\mathbf{-0.050210 \pm 0.004651}$ ($\mathbf{-50.2\text{ mn}}$) |
| | 12 | $3.792427 \pm 0.000871$ ($n=3$) | $\mathbf{3.749430 \pm 0.001743}$ ($n=3$) | $\mathbf{-0.042998 \pm 0.002257}$ ($\mathbf{-43.0\text{ mn}}$) |
| | $6 \to 12$ $\Delta$ | $-0.009588 \pm 0.002948$ | $-0.002376 \pm 0.003948$ | — |
| **Disjoint `holdout_pack_v1` (All)** | 6 | $3.856767 \pm 0.002458$ ($n=3$) | $\mathbf{3.814971 \pm 0.001254}$ ($n=3$) | $\mathbf{-0.041796 \pm 0.003519}$ ($\mathbf{-41.8\text{ mn}}$) |
| | 12 | $3.849820 \pm 0.001731$ ($n=3$) | $\mathbf{3.812482 \pm 0.002705}$ ($n=3$) | $\mathbf{-0.037337 \pm 0.002248}$ ($\mathbf{-37.3\text{ mn}}$) |
| **Development `validation` (All)** | 6 | $3.788493 \pm 0.002407$ ($n=3$) | $\mathbf{3.742116 \pm 0.001179}$ ($n=3$) | $\mathbf{-0.046377 \pm 0.002979}$ ($\mathbf{-46.4\text{ mn}}$) |
| | 12 | $3.780608 \pm 0.000719$ ($n=3$) | $\mathbf{3.738994 \pm 0.000183}$ ($n=3$) | $\mathbf{-0.041613 \pm 0.000547}$ ($\mathbf{-41.6\text{ mn}}$) |

**Table 1.** Three-cohort evaluation of 8+2 MoE depth scaling under matched `router_z_loss` $= 10^{-3}$ at $H \in \{6, 12\}$ ($n = 3$, seeds $0, 1, 2$; SD is sample SD; bold marks the lower NLL within each paired row). $^\dagger H \in \{1, 3\}$ `LOOM-1upd` rows are from the v1 `z_loss = 0` sweep (v1 `z_loss = 0` `LOOM-1upd` 3-seed means on `holdout_pack_v2` were $3.791773 \pm 0.001461$ at $H = 6$ and $3.785096 \pm 0.002674$ at $H = 12$).

Matching `router_z_loss = 1e-3` slightly worsens `LOOM-1upd` relative to the v1 `z_loss = 0` runs ($+4.1\text{ mn}$ at $H = 6$, $+1.4\text{ mn}$ at $H = 12$ on `holdout_pack_v2`), so `IANR`'s paired advantage **holds and widens slightly** under identical objectives: **$-49.84 \pm 4.70\text{ mn}$** at $H = 6$ and **$-42.95 \pm 2.34\text{ mn}$** at $H = 12$ (**$-50.21$** and **$-43.00\text{ mn}$** on `clean_k50`; Figure 1a). Two structural limitations remain clear: first, $-31.76\text{ mn}$ is already present at $H = 1$ (vs. v1 `z_loss = 0` `LOOM-1upd` $H=1$), while `IANR` adds $-138.90\text{ mn}$ from $H = 1 \to 6$ on Seed 0; second, from $H = 6$ to $H = 12$ at $1{,}000$ steps, `IANR` plateaus ($-2.54 \pm 3.98\text{ mn}$, $n = 3$) while matched `LOOM-1upd` improves by $-9.44 \pm 3.09\text{ mn}$, **narrowing `IANR`'s paired lead by $6.90\text{ mn}$ with depth**. Thus, at $255.3\text{M}$ tokens and $\mathrm{lr} = 6.4 \times 10^{-3}$, `IANR` provides a large architectural level shift over `LOOM-1upd` rather than a steeper post-$H = 6$ depth slope.

![Depth curves across MoE, Dense SwiGLU, and token horizons](supplement/figure-1.png)

**Figure 1.** Primary depth curves, architecture transfer, and token-horizon scaling on `holdout_pack_v2` (one-shot blind for the 38 initial checkpoints; reused for the 13 v2 controls). **(a)** MoE depth curves across $H \in \{1, 3, 6, 9, 12\}$ showing 3-seed means at $H \in \{6, 12\}$ for objective-matched `LOOM-1upd` (`z_loss` $= 10^{-3}$) and `IANR`, alongside single-seed `IANR` points at $H \in \{1, 3, 9\}$, single-factor `Nested-Unanch` ($\beta_t = 0$), Recipe `FL` ($\mathrm{lr} = 1.28 \times 10^{-2}$), $\text{FDA-}z_1$, and `CSER`. **(b)** Active-FLOP-matched Dense SwiGLU transfer ($1{,}024$ intermediate width, zero routers, $51.55\%$ fewer core parameters than MoE LOOM), including the matched-`z_loss` MoE `LOOM-1upd` $H = 6$ reference line (`3.7959`, Dense IANR $-6.3\text{ mn}$ lower) and `Dense-Nested-Unanch` $H = 12$ (`3.8377`). **(c)** Single-allocation token-horizon scaling from $255.3\text{M}$ ($1{,}000$ steps) to $459.4\text{M}$ tokens ($1{,}800$ steps, Seed 0; `LOOM-1upd` is v1 `z_loss = 0`): IANR's $H = 6 \to 9$ difference shifts from $+1.6\text{ mn}$ to $-6.5\text{ mn}$ ($3.5943$ NLL).

### 5.2 Active-FLOP-Matched Dense SwiGLU Transfer ($0$ Routers)

To establish whether IANR's quality shift depends on Mixture-of-Experts routing, Table 2 evaluates our active-FLOP-matched Dense SwiGLU backbone ($1{,}024$ intermediate width, zero routers, $4{,}342{,}866$ core parameters vs. $8{,}963{,}072$ in MoE `LOOM-1upd` $H = 6$, a **$51.55\%$ core parameter reduction** relative to MoE LOOM), including the single-factor anchor-off `Dense-Nested-Unanch` control at $H = 12$.

| Depth $H$ / Backbone | `holdout_pack_v2` (All) | `holdout_pack_v2` (`clean_k50`) | `holdout_pack_v1` (All) | `validation` (All) |
|---|---:|---:|---:|---:|
| `Dense-LOOM` $H = 3$ | 3.856770 | 3.862790 | 3.917128 | 3.848526 |
| `Dense-LOOM` $H = 6$ | 3.838479 | 3.844550 | 3.900215 | 3.831847 |
| `Dense-LOOM` $H = 12$ | 3.836332 | 3.842593 | 3.896471 | 3.827654 |
| `Dense-Nested-Unanch` $H = 12$ ($\beta_t = 0$) | 3.837655 | 3.843331 | 3.902901 | 3.832223 |
| `Dense-IANR` $H = 3$ | 3.807623 | 3.813662 | 3.872586 | 3.799478 |
| `Dense-IANR` $H = 6$ | 3.789604 | 3.795070 | **3.855232** | 3.783823 |
| `Dense-IANR` $H = 12$ | 3.790723 | 3.796561 | 3.862097 | 3.786238 |
| `Dense-FDA-z1` $H = 12$ | **3.787757** | **3.793533** | 3.857704 | **3.783635** |
| `Dense-IANR` minus `Dense-LOOM` $H = 6$ | $-0.048875$ ($-48.9\text{ mn}$) | $-0.049480$ ($-49.5\text{ mn}$) | $-0.044983$ ($-45.0\text{ mn}$) | $-0.048024$ ($-48.0\text{ mn}$) |
| `Dense-IANR` minus `Dense-LOOM` $H = 12$ | $-0.045609$ ($-45.6\text{ mn}$) | $-0.046032$ ($-46.0\text{ mn}$) | $-0.034375$ ($-34.4\text{ mn}$) | $-0.041415$ ($-41.4\text{ mn}$) |
| `Dense-Nested-Unanch` minus `Dense-IANR` $H = 12$ | $+0.046931$ ($+46.9\text{ mn}$) | $+0.046771$ ($+46.8\text{ mn}$) | $+0.040804$ ($+40.8\text{ mn}$) | $+0.045985$ ($+46.0\text{ mn}$) |
| `Dense-IANR` $H=6$ vs. matched MoE `LOOM-1upd` $H=6$ ($n=3$) | $-0.006294$ ($-6.3\text{ mn}$) | $-0.006945$ ($-6.9\text{ mn}$) | $-0.001535$ ($-1.5\text{ mn}$) | $-0.004670$ ($-4.7\text{ mn}$) |

**Table 2.** Active-FLOP-matched Dense SwiGLU transfer ($1{,}024$ intermediate width, zero routers, Seed 0; bold marks per-column minimum NLL). Removing only input re-injection (`Dense-Nested-Unanch` $H = 12$) eliminates the entire Dense IANR advantage ($+46.9\text{ mn}$ on `holdout_pack_v2`). Single-seed `Dense-IANR` $H = 6$ sits $6.3\text{ mn}$ below 3-seed matched-`z_loss` MoE `LOOM-1upd` $H = 6$ on `holdout_pack_v2` and $4.7\text{ mn}$ below on `validation`, while the $-1.5\text{ mn}$ difference on `holdout_pack_v1` is within LOOM's $2.5\text{ mn}$ seed SD.

### 5.3 Single-Allocation Token-Horizon Scaling ($1{,}800$ Steps, $459.4\text{M}$ Tokens)

Addressing whether the $H = 6 \to 9$ plateau is an artifact of short $1{,}000$-step budgets [16], Table 3 evaluates Seed-0 `LOOM-1upd` (v1 `z_loss = 0`, unmatched) and `IANR` under single-allocation $1{,}800$-step training ($459{,}402{,}131$ tokens, inside a single uninterrupted GPU job).

| Budget & Arm (Seed 0) | `holdout_pack_v2` (All) | `holdout_pack_v2` (`clean_k50`) | `holdout_pack_v1` (All) | `validation` (All) |
|---|---:|---:|---:|---:|
| **$1{,}000$ steps ($255.3\text{M}$ tokens)** | | | | |
| `LOOM-1upd` $H = 6$ (v1, `z_loss = 0`) | 3.793174 | 3.799691 | 3.857110 | 3.787470 |
| `IANR` $H = 6$ | 3.742798 | 3.749041 | 3.813896 | 3.740789 |
| `IANR` $H = 9$ | 3.744402 | 3.750617 | 3.813293 | 3.739394 |
| `IANR` $H = 9$ minus $H = 6$ | $+0.001603$ ($+1.6\text{ mn}$) | $+0.001576$ ($+1.6\text{ mn}$) | $-0.000603$ ($-0.6\text{ mn}$) | $-0.001395$ ($-1.4\text{ mn}$) |
| **$1{,}800$ steps ($459.4\text{M}$ tokens)** | | | | |
| `LOOM-1upd` $H = 6$ (v1, `z_loss = 0`) | 3.633308 | 3.639804 | 3.706971 | 3.632260 |
| `IANR` $H = 6$ | 3.600795 | 3.607049 | 3.675777 | 3.600342 |
| `IANR` $H = 9$ | **3.594324** | **3.600246** | **3.672048** | **3.594310** |
| `IANR` $H = 6$ minus v1 `LOOM` $H = 6$ | $-0.032513$ ($-32.5\text{ mn}$) | $-0.032754$ ($-32.8\text{ mn}$) | $-0.031194$ ($-31.2\text{ mn}$) | $-0.031918$ ($-31.9\text{ mn}$) |
| `IANR` $H = 9$ minus v1 `LOOM` $H = 6$ | $-0.038984$ ($-39.0\text{ mn}$) | $-0.039558$ ($-39.6\text{ mn}$) | $-0.034923$ ($-34.9\text{ mn}$) | $-0.037950$ ($-38.0\text{ mn}$) |
| `IANR` $H = 9$ minus $H = 6$ | $-0.006471$ ($-6.5\text{ mn}$) | $-0.006803$ ($-6.8\text{ mn}$) | $-0.003728$ ($-3.7\text{ mn}$) | $-0.006032$ ($-6.0\text{ mn}$) |

**Table 3.** Single-allocation token-horizon scaling from $1{,}000$ steps ($255.3\text{M}$ tokens) to $1{,}800$ steps ($459.4\text{M}$ tokens, Seed 0; `LOOM-1upd` uses the unmatched v1 `z_loss = 0` objective; bold marks lowest NLL). Extending tokens by $1.8\times$ shifts single-seed `IANR`'s $H = 6 \to 9$ difference from $+1.6\text{ mn}$ to $-6.5\text{ mn}$ ($\approx 1.6\times$ the 3-seed $6\to 12$ SD of $4.0\text{ mn}$), while narrowing `IANR`'s matched-$H = 6$ lead over v1 `LOOM-1upd` from $-50.4\text{ mn}$ to $-32.5\text{ mn}$—indicating that part of `IANR`'s short-run advantage reflects faster early optimization.

### 5.4 Comparison with the Stronger Published Local Recipe `FL` [2]

Because [2] reports a stronger full-loop recipe (`FL`, using $\gamma = 0.25/\sqrt{H}$ residual scaling and higher peak $\mathrm{lr} = 1.28 \times 10^{-2}$ with LOOM's $O(H)$ unshared routers), we evaluate `FL` directly in our harness under matched `router_z_loss = 1e-3` at $H \in \{6, 12\}$ (Seed 0, Table 4). Because `FL` runs at $2\times$ higher peak LR ($1.28 \times 10^{-2}$ vs. $6.4 \times 10^{-3}$ for `IANR`), this is a single-seed **recipe-level comparison** rather than a fixed-LR ablation.

| Recipe (Seed 0, `z_loss` $= 10^{-3}$) | Peak LR | $H$ | `holdout_pack_v2` (All / `clean_k50`) | `validation` (All) | `holdout_pack_v1` (All) | Loop-$H$ Load CV (CPU f32) | Loop-$H$ Drop Rate (CPU f32) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `FL` ($0.25/\sqrt{H}$, $O(H)$ routers) | $1.28 \times 10^{-2}$ | 6 | **3.741001** / **3.747966** | **3.733818** | **3.808812** | 1.0738 | $29.10\%$ |
| `FL` ($0.25/\sqrt{H}$, $O(H)$ routers) | $1.28 \times 10^{-2}$ | 12 | **3.736525** / **3.743042** | **3.733685** | **3.806888** | 1.1374 | $33.06\%$ |
| `FL` $\Delta_{6 \to 12}$ | — | — | $-4.48\text{ mn}$ / $-4.92\text{ mn}$ | $-0.13\text{ mn}$ | $-1.92\text{ mn}$ | — | — |
| `IANR` ($t^{-1/2}$, $O(1)$ router) | $6.4 \times 10^{-3}$ | 6 | 3.742798 / 3.749041 | 3.740789 | 3.813896 | **0.5387** | **$7.96\%$** |
| `IANR` ($t^{-1/2}$, $O(1)$ router) | $6.4 \times 10^{-3}$ | 12 | 3.744855 / 3.751224 | 3.738807 | 3.815319 | **0.5537** | **$6.99\%$** |
| `IANR` $\Delta_{6 \to 12}$ | — | — | $+2.06\text{ mn}$ / $+2.18\text{ mn}$ | $-1.98\text{ mn}$ | $+1.42\text{ mn}$ | — | — |

**Table 4.** Single-seed recipe comparison between `FL` [2] ($\mathrm{lr} = 1.28 \times 10^{-2}$) and `IANR` ($\mathrm{lr} = 6.4 \times 10^{-3}$) under matched `router_z_loss = 1e-3` (bold marks lower NLL and lower load CV / drop rate at each depth). Loop-$H$ routing load CV and capacity-overflow drop rate use a separate CPU float32 pass on the first 4 development-validation microbatches (differing by $0.0005$ from the GPU trace in Table 5). Our `FL` $H = 6$ validation NLL (`3.7338`) is $7.5\text{ mn}$ lower than the `3.7413` reported in [2], reflecting differences in our single-GPU trainer and 60-microbatch evaluation pipeline.

Table 4 clarifies the scope of our empirical claim: we do **not** claim NLL superiority over the higher-LR `FL` recipe. Single-seed `FL` reaches $-1.8\text{ mn}$ lower `holdout_pack_v2` NLL at $H = 6$ (within 3-seed noise) and $-8.3\text{ mn}$ lower at $H = 12$ ($-4.5\text{ mn}$ $6 \to 12$ on `holdout_pack_v2`, though flat at $-0.13\text{ mn}$ on `validation`), achieving lower NLL *despite* high capacity-factor overflow ($29.10\%$ dropped assignments at loop 6 and $33.06\%$ at loop 12, peaking at $58.64\%$ and load CV $1.652$ on loop 1); we do not claim that `FL`'s drop rate degrades its NLL. Rather, `IANR` trades that small NLL gap against $O(1)$ parameters, $2.05\times$ lower loop-12 load CV ($0.554$ vs. $1.137$), $4.73\times$ lower token drops ($6.99\%$ vs. $33.06\%$), Dense transfer, and zero-shot $H_{\mathrm{eval}} = 16$ support.

---

## 6. Single-Factor Controls, Mechanistic Diagnostics, and Inference Behavior

### 6.1 Single-Factor Attribution Controls and Trajectory Diagnostics

All per-loop trajectory and routing diagnostics in this section and Figure 2a–c are measured on the **first 4 development-validation microbatches** (up to $2{,}048$ valid positions per microbatch), whereas all NLL and four-stratum metrics in Tables 5–6 and Figure 2d are evaluated on **`holdout_pack_v2`**.

To isolate input re-injection, anchor identity, and trajectory/depth conditioning from multi-factor recipe changes, Table 5 pairs `IANR` and `FDA-z1` against three strict single-factor controls (`Nested-Unanch`, `fda_z1_softcap`, `ianr_static_film`) alongside matched-`z_loss` `LOOM-1upd` and the multi-factor `Unanchored-TCDR` recipe.

| Control / Arm (Seed 0, $\mathrm{lr} = 6.4 \times 10^{-3}$) | $H$ | `holdout_pack_v2` (All) | `clean_k50` | $\Delta$ vs. Matched Control (All / `clean_k50`) | Loop-$H$ Top-1 Rec. (Dev) | Loop-$H$ Load CV (Dev) |
|---|---:|---:|---:|---:|---:|---:|
| `LOOM-1upd` (`z_loss` $= 10^{-3}$, Seed 0) | 6 | 3.797856 | 3.804396 | — | 83.03% | 0.9309 |
| `LOOM-1upd` (`z_loss` $= 10^{-3}$, Seed 0) | 12 | 3.785106 | 3.791632 | $\Delta_{6\to 12} = -12.8\text{ mn}$ | 82.08% | 0.9532 |
| `IANR` ($x^{(0)}$ anchor, `soft_cap`, `abs_t_kin`) | 6 | 3.742798 | 3.749041 | — | 93.62% | 0.5387 |
| `IANR` ($x^{(0)}$ anchor, `soft_cap`, `abs_t_kin`) | 12 | 3.744855 | 3.751224 | $\Delta_{6\to 12} = +2.1\text{ mn}$ | 96.23% | 0.5532 |
| **`Nested-Unanch`** (single-factor $\beta_t = 0$ in `IANR`) | 6 | 3.784608 | 3.790722 | $+41.81 / +41.68\text{ mn}$ vs. `IANR` $H=6$ | 31.59% | 0.4653 |
| **`Nested-Unanch`** (single-factor $\beta_t = 0$ in `IANR`) | 12 | 3.786160 | 3.792308 | $+41.31 / +41.08\text{ mn}$ vs. `IANR` $H=12$ | 23.25% | 0.5732 |
| **`ianr_static_film`** (single-factor `cond_mode = static_film`) | 12 | 3.746796 | 3.753085 | $+1.94 / +1.86\text{ mn}$ vs. `IANR` $H=12$ | 92.60% | 0.4726 |
| **`fda_z1_softcap`** (single-factor `soft_cap` on `FDA-z1`) | 12 | 3.747604 | 3.753807 | $+0.32 / +0.50\text{ mn}$ vs. `FDA-z1` $H=12$ | 83.14% | 0.5280 |
| `FDA-z1` ($z^{(1)}$ anchor, `soft_cap_affine`) | 6 | 3.758632 | 3.764781 | — | 69.32% | 0.4957 |
| `FDA-z1` ($z^{(1)}$ anchor, `soft_cap_affine`) | 12 | 3.747280 | 3.753306 | $\Delta_{6\to 12} = -11.4\text{ mn}$ | 78.78% | 0.5282 |
| `CSER-x0` ($\beta_t = 2\beta_0/t$, `soft_cap_affine`) | 6 | 3.753341 | 3.759580 | — | 84.77% | 0.5220 |
| `CSER-x0` ($\beta_t = 2\beta_0/t$, `soft_cap_affine`) | 12 | 3.748648 | 3.755000 | $\Delta_{6\to 12} = -4.7\text{ mn}$ | 90.38% | 0.4833 |
| `Unanchored-TCDR` (multi-factor recipe, $\beta_t = 0$) | 6 | 3.784020 | 3.790309 | $+0.59\text{ mn}$ vs. `Nested-Unanch` $H=6$ | 26.94% | 0.5928 |
| `Unanchored-TCDR` (multi-factor recipe, $\beta_t = 0$) | 12 | 3.817217 | 3.823609 | $+31.06\text{ mn}$ vs. `Nested-Unanch` $H=12$ | 9.79% | 0.7990 |

**Table 5.** Single-factor attribution controls (bold arm labels) and trichotomy arms at $\mathrm{lr} = 6.4 \times 10^{-3}$ (Seed 0). NLLs are on `holdout_pack_v2`; loop-$H$ top-1 recovery and load CV are from the original 4-microbatch GPU dev-validation diagnostic trace (all verified in `results/verified_paper_claims.md`).

Three controlled conclusions emerge directly from Table 5 and Figure 2a–c:

1. **Isolating input re-injection (`Nested-Unanch` vs. `IANR` and `Unanchored-TCDR`):** Removing *only* repeated input re-injection ($\beta_t = 0$, the element attributed to [7]; we did not separately ablate renormalization) while keeping `t_decay_nested`, `soft_cap`, `nested_softplus`, `abs_t_kin`, shared routing, and `z_loss = 1e-3` identical degrades `holdout_pack_v2` NLL by **$+41.81\text{ mn}$** at $H = 6$ and **$+41.31\text{ mn}$** at $H = 12$ ($+46.93\text{ mn}$ on Dense $H = 12$), across every linguistic stratum (`+49.60 mn` `long_induction`, `+47.74 mn` `short_repeat`, `+49.58 mn` `high_surprisal`, `+26.46 mn` `routine_syntax` on `clean_k50` at $H = 12$), with a $+1.55\text{ mn}$ $H = 6 \to 12$ regression. At $H = 6$, `Nested-Unanch` and multi-factor `Unanchored-TCDR` are within $+0.59\text{ mn}$, diverging only at $H = 12$ ($+31.06\text{ mn}$), showing that `Unanchored-TCDR`'s $+33.2\text{ mn}$ $H = 6 \to 12$ regression reflects a multi-factor recipe interaction rather than $\beta_t = 0$ alone.
2. **Anchor identity (`fda_z1_softcap` vs. `FDA-z1` and `IANR`):** Matching `soft_cap` on $\text{FDA-}z_1$ at $H = 12$ (`fda_z1_softcap`) reproduces `FDA-z1` (`soft_cap_affine`) within **$+0.32\text{ mn}$** ($3.747604$ vs. $3.747280$), sitting $+2.75\text{ mn}$ above `IANR` $H = 12$ while showing a shallower nearest-embedding recovery U-turn ($44.08\%$ at loop 5 $\to 83.14\%$ at loop 12, vs. $61.16\% \to 96.23\%$ for `IANR`). Because we did not train `fda_z1_softcap` at $H = 6$, `FDA-z1`'s $-11.35\text{ mn}$ $H = 6 \to 12$ slope remains a recipe-level observation.
3. **Descriptive trajectory diagnostics (Figure 2a–b):** On single-factor `Nested-Unanch` $H = 12$, measured alignment $\cos(z^{(t)}, z^{(0)})$ drops from $0.880$ to $0.205$, whereas evaluating Proposition 1's uncorrelated orthogonal-step reference $m_1 \prod_{r=2}^t (1 + s_r^2)^{-1/2}$ on `Nested-Unanch`'s own measured step norms $s_t$ yields $0.696$ (and on `Unanchored-TCDR`, $0.932 \to 0.193$ measured vs. $0.766$ reference). Because non-orthogonal update projections onto the anchor can accelerate decay away from $z^{(0)}$, and because high nearest-embedding recovery in `IANR` is partly guaranteed by construction when $\beta x^{(0)}$ is added back every loop (not independent evidence of lexical memory), we treat these trajectories as descriptive diagnostics.

![Development-validation trajectory and routing diagnostics with holdout_pack_v2 stratum deltas](supplement/figure-2.png)

**Figure 2.** Trajectory diagnostics on development validation (4 microbatches) and four-stratum deltas on `holdout_pack_v2` (Seed 0). **(a)** Nearest-embedding top-1 recovery (%) across loops $1 \dots 12$ (Dev Validation). **(b)** Input alignment $\cos(z^{(t)}, z^{(0)})$ for `Nested-Unanch` ($0.880 \to 0.205$ measured vs. $0.880 \to 0.696$ orthogonal-step reference computed from `Nested-Unanch`'s own step norms) alongside anchored controls (Dev Validation). **(c)** Router load CV across loops $1 \dots 12$ (Dev Validation): Recipe `FL` peaks at $1.652$ (loop 1) and $1.138$ (loop 12); matched `LOOM-1upd` starts at $1.424$ (loop 1), dips to $\approx 0.54$ at loops $6\text{--}7$, and rises to $0.953$ (loop 12); shared-router `fda_z1_softcap` peaks at $1.063$ (loop 1) before settling to $0.528$, while `IANR` and `ianr_static_film` remain between $0.39$ and $0.55$. **(d)** Four-stratum `clean_k50` NLL deltas vs. v1 (`z_loss = 0`) MoE `LOOM-1upd` $H = 6$ on `holdout_pack_v2`.

### 6.2 Decontaminated Four-Stratum Division of Labor

Table 6 decomposes the $k = 50$-decontaminated `holdout_pack_v2` targets ($928{,}453$ tokens) into four mutually exclusive linguistic strata relative to Seed-0 v1 (`z_loss = 0`) MoE `LOOM-1upd` $H = 6$ (`3.799691` nats). Against the matched-`z_loss` Seed-0 `LOOM-1upd` $H = 6$ baseline (`3.804396` nats), the overall clean-`k50` shift is $-4.7\text{ mn}$ larger, while per-stratum shifts relative to the matched baseline are not re-tabulated here.

| Evaluated Arm & Checkpoint | Overall Clean Delta (mn) | `long_induction` ($14.1\%$) | `short_repeat` ($5.4\%$) | `high_surprisal` ($44.2\%$) | `routine_syntax` ($36.4\%$) |
|---|---:|---:|---:|---:|---:|
| Reference: Seed-0 v1 (`z_loss = 0`) MoE `LOOM-1upd` $H=6$ (nats) | $3.799691$ | $1.784365$ | $1.107419$ | $6.181343$ | $2.088995$ |
| `Unanchored-TCDR` $H=12$ | $+23.92$ | $-6.28\text{ mn}$ | $-0.68\text{ mn}$ | $+47.33\text{ mn}$ | $+10.87\text{ mn}$ |
| `MoE IANR` $H=6$ | **$-50.65$** | **$-94.31\text{ mn}$** | **$-72.10\text{ mn}$** | **$-50.98\text{ mn}$** | **$-30.08\text{ mn}$** |
| `MoE FDA-z1` $H=12$ | $-46.38$ | $-91.85\text{ mn}$ | $-72.04\text{ mn}$ | $-46.19\text{ mn}$ | $-25.12\text{ mn}$ |
| `Dense IANR` $H=6$ ($0$ routers) | $-4.62$ | $-68.25\text{ mn}$ | $-56.60\text{ mn}$ | $+17.66\text{ mn}$ | $+0.77\text{ mn}$ |

**Table 6.** Exact $k = 50$-decontaminated four-stratum NLL deltas vs. Seed-0 v1 (`z_loss = 0`) MoE `LOOM-1upd` $H = 6$ on `holdout_pack_v2` (bold marks the best improvement per column; negative denotes lower NLL).

Comparing matched architectures (`MoE-IANR` $H = 6$ vs. `Dense-IANR` $H = 6$) removes the LOOM-vs-IANR confound: `MoE-IANR` $H = 6$ improves across all four strata—most strongly on `high_surprisal` ($-68.64\text{ mn}$), followed by `routine_syntax` ($-30.85\text{ mn}$), `long_induction` ($-26.06\text{ mn}$), and `short_repeat` ($-15.51\text{ mn}$). Without routers, `Dense-IANR` $H = 6$ ($4.34\text{M}$ core params) beats v1 `MoE-LOOM` $H = 6$ ($8.96\text{M}$ core params) by $-68.25\text{ mn}$ on `long_induction` and $-56.60\text{ mn}$ on `short_repeat`, while regressing by **$+17.66\text{ mn}$ on `high_surprisal`** ($+0.77\text{ mn}$ on `routine_syntax`). On `long_induction_clean_k50`, $\text{FDA-}z_1$ improves from $1.711018$ ($H = 6$) to $1.692513\text{ nats}$ ($H = 12$, $-18.51\text{ mn}$).

### 6.3 Router Load Imbalance and Trajectory/Depth Conditioning

Figure 2c tracks the coefficient of variation (CV) of expert token allocation across loops on the 4-microbatch development-validation sample. Even after matching `router_z_loss = 1e-3`, `LOOM-1upd` $H = 12$ exhibits high loop-1 and loop-12 load CV ($1.272\text{--}1.463$ and $38.1\%\text{--}48.0\%$ drops at loop 1; $0.946\text{--}0.960$ and $22.3\%\text{--}24.0\%$ drops at loop 12 across Seeds $0\text{--}2$), though it dips to $\approx 0.54\text{--}0.63$ during middle loops $4\text{--}7$. Recipe `FL` $H = 12$ peaks at $1.652$ ($58.6\%$ drops) at loop 1 and $1.138$ ($33.1\%$ drops) at loop 12.

Our single-factor `ianr_static_film` control (`MASKS['static_film'] = (0,)`, which zeroes **both** the depth-clock features $\ln t, 1/t, (t-1)/(t+2)$ and the two kinematic features) achieves loop-12 load CV $0.4726$ (max $0.5410$ at loop 6, $4.90\%$ drops) and adds $+1.94\text{ mn}$ `holdout_pack_v2` NLL vs. full `IANR` ($+9.19\text{ mn}$ on `high_surprisal`, $+9.68\text{ mn}$ on `short_repeat`, $-8.77\text{ mn}$ on `routine_syntax`). Two caveats prevent attributing low load CV solely to router sharing: first, we did not train an `IANR` arm with `router_per_loop = true`; second, shared-router `fda_z1_softcap` reaches loop-1 CV $1.0628$ ($29.90\%$ drops) despite identical loop-1 computation to `IANR`, and `Nested-Unanch` $H = 6$ has lower CV ($0.465$) than `IANR` $H = 6$ ($0.539$) while being $+41.8\text{ mn}$ worse in NLL. Thus, **low load CV in `IANR` does not require trajectory or depth conditioning, whether router sharing causes it remains untested, and load CV does not track NLL across arms.**

### 6.4 One-Dimensional Unanchored Continuation Probes

To inspect how much of a trained $H$-loop model's own prefix truncation gap $\Delta_{K \to H}^{\mathrm{true}} = \mathrm{NLL}(K) - \mathrm{NLL}(H)$ can be reproduced by a minimal one-parameter continuation (`scripts/probe_collinear_extrapolation.py`, 4 development-validation microbatches), we record $\Delta z^{(K)} = z^{(K)} - z^{(K-1)}$ and replace Transformer passes $K+1, \dots, H$ with synthetic zero-FLOP unanchored steps $z_i^{(t)} = \operatorname{RMSNorm}(z_i^{(t-1)} + \alpha_{\mathrm{probe}} \hat{d}_K)$ along $\hat{d}_K = \Delta z^{(K)} / \operatorname{RMS}(\Delta z^{(K)})$, searching over a **finite grid of 8 nonnegative step magnitudes** $\alpha_{\mathrm{probe}} \in \{0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40\}$ while disabling spherical anchoring:

1. **Canvas flush ($\alpha_{\mathrm{probe}} = 0$):** Fraction of $\Delta_{K \to H}^{\mathrm{true}}$ recovered solely by continuing to update the convex readout canvas $u_i^{(t)}$ over frozen $z^{(K)}$.
2. **1D unanchored step ($\alpha_{\mathrm{probe}}^*$):** Additional fraction recovered by the best grid step along $\hat{d}_K$.
3. **Unexplained probe residual ($100\% - \text{flush} - \text{1D step}$):** Fraction of the truncation drop not explained by this specific 1D unanchored continuation. This residual is **not** a direct measurement of nonlinear or multi-hop computation: linear rotations outside $\hat{d}_K$, step-schedule mismatch, or the omitted anchor operation all contribute to the unexplained fraction, and `LOOM`'s $0\%$ canvas share is structural because `LOOM` has no readout canvas.

| Probe Arm & Window | True Drop $\Delta_{K \to H}^{\mathrm{true}}$ (nats) | Best $\alpha_{\mathrm{probe}}^*$ | Canvas Flush ($\alpha=0$) | Best 1D Step (8-pt grid) | Unexplained Probe Residual | Update Alignment $C_{K,H}$ |
|---|---:|---:|---:|---:|---:|---:|
| `LOOM-1upd` $H = 12$ ($K = 6 \to 12$) | 1.1317 | 0.05 | $0.00\%$ | $19.53\%$ | $80.47\%$ | $-0.063$ |
| `CSER-x0` $H = 12$ ($K = 6 \to 12$) | 0.9391 | 0.10 | $14.07\%$ | $25.57\%$ | $60.36\%$ | $-0.218$ |
| `IANR` $H = 12$ ($K = 6 \to 12$) | 1.0093 | 0.05 | $4.80\%$ | $10.57\%$ | $84.63\%$ | $-0.340$ |
| `IANR` $H = 12$ ($K = 9 \to 12$) | 0.3348 | 0.15 | $39.71\%$ | $31.29\%$ | $29.00\%$ | $+0.351$ |
| `Dense-IANR` $H = 12$ ($K = 9 \to 12$) | 0.4701 | 0.15 | $7.96\%$ | $38.61\%$ | $53.44\%$ | $+0.203$ |
| `IANR` $1{,}000$ steps ($K = 6 \to 9$) | 0.5208 | 0.15 | $20.43\%$ | $27.83\%$ | $51.74\%$ | $+0.129$ |
| `IANR` $1{,}800$ steps ($K = 6 \to 9$) | 0.9150 | 0.15 | $16.37\%$ | $19.89\%$ | $63.74\%$ | $-0.209$ |
| `IANR-randH6` $H = 12$ ($K = 6 \to 12$) | 0.0122 | 0.00 | $57.05\%$ | $0.00\%$ | $42.95\%$ | $-0.008$ |
| `IANR-randH10` $H = 12$ ($K = 9 \to 12$) | 0.0263 | 0.05 | $81.66\%$ | $5.03\%$ | $13.31\%$ | $+0.467$ |

**Table 7.** One-dimensional unanchored continuation probe decomposition (4 development-validation microbatches, 8-point grid $\alpha_{\mathrm{probe}} \in [0, 0.40]$; no row sits at the $0.40$ upper edge). Truncation drops are distinct from separately trained depth curves. Percentages for `IANR-randH6` ($K=6\to 12$, true drop $12.2\text{ mn}$) are small-denominator ratios; the omitted `IANR-randH6` $K=9\to 12$ probe (`results/verified_paper_claims.md`) has a slightly negative true drop ($-3.3\text{ mn}$).

![One-dimensional continuation probe decomposition and inference-depth extrapolation](supplement/figure-3.png)

**Figure 3.** One-dimensional continuation probe decomposition (Dev Validation) and `holdout_pack_v2` inference-depth behavior across in-range truncation ($H_{\mathrm{eval}} \le 12$) and beyond-range extrapolation ($H_{\mathrm{eval}} = 16$). **(a)** Truncation-drop decomposition into canvas flush ($\alpha_{\mathrm{probe}} = 0$), best 1D unanchored step on the 8-point grid, and unexplained probe residual. **(b)** `holdout_pack_v2` NLL vs. executed inference loops $H_{\mathrm{eval}}$ for $H_{\mathrm{train}} = 12$ checkpoints: fixed-depth training degrades by $+424.0\text{ mn}$ at $H_{\mathrm{eval}} = 16$, terminal-window training cuts overshoot to $+66.0\text{ mn}$, and broad anytime training cuts overshoot $37.6\times$ to $+11.3\text{ mn}$.

### 6.5 Stochastic-Horizon Rendezvous: In-Range Truncation vs. Beyond-Range Extrapolation

Table 8 and Figure 3b evaluate three $H_{\mathrm{train}} = 12$ `IANR` guidance policies across executed inference loops $H_{\mathrm{eval}} \in \{1, 2, 3, 4, 6, 9, 12, 16\}$ on `holdout_pack_v2` (`results/extrap_heff16_summary.json`), separating **in-range truncation** ($H_{\mathrm{eval}} \le 12$) from **beyond-range extrapolation** ($H_{\mathrm{eval}} > 12$):

| Guidance Regime & Executed Loops $H_{\mathrm{eval}}$ | Fixed-$H = 12$ `IANR` | Terminal-Window `IANR-randH10` ($h \sim \mathcal{U}\{10..12\}$) | Broad Anytime `IANR-randH6` ($h \sim \mathcal{U}\{6..12\}$) |
|---|---:|---:|---:|
| **In-Range Truncation ($H_{\mathrm{eval}} \le H_{\mathrm{train}} = 12$)** | | | |
| $H_{\mathrm{eval}} = 1$ loop executed | 5.502115 | 5.220906 | 5.072821 |
| $H_{\mathrm{eval}} = 2$ loops executed | 5.256881 | 5.073168 | 4.542527 |
| $H_{\mathrm{eval}} = 3$ loops executed | 5.077638 | 4.949532 | 4.098327 |
| $H_{\mathrm{eval}} = 4$ loops executed | 4.980683 | 4.756907 | 3.881691 |
| $H_{\mathrm{eval}} = 6$ loops executed | 4.761820 | 4.210023 | **3.769904** |
| $H_{\mathrm{eval}} = 9$ loops executed | 4.087379 | 3.781526 | **3.752771** |
| $H_{\mathrm{eval}} = 12$ loops executed (full $H_{\mathrm{train}}$) | **3.744855** | 3.754734 | 3.756071 |
| **Beyond-Range Extrapolation ($H_{\mathrm{eval}} > H_{\mathrm{train}} = 12$)** | | | |
| $H_{\mathrm{eval}} = 16$ loops executed | 4.168835 | 3.820776 | **3.767361** |
| **Overshoot $\Delta_{12 \to 16}$ (mn)** | $+423.980\text{ mn}$ | $+66.042\text{ mn}$ ($6.4\times$ lower) | **$+11.291\text{ mn}$** ($37.6\times$ lower) |

**Table 8.** In-range truncation ($H_{\mathrm{eval}} \le 12$) and beyond-range extrapolation ($H_{\mathrm{eval}} = 16$) on `holdout_pack_v2` for $H_{\mathrm{train}} = 12$ `IANR` checkpoints (Seed 0; bold marks lowest NLL / overshoot per row).

Under fixed-$H = 12$ training, executing four extra passes to $H_{\mathrm{eval}} = 16$ degrades NLL by **$+423.98\text{ mn}$** ($3.744855 \to 4.168835$). Broad stochastic-horizon training ($h \sim \mathcal{U}\{6, \dots, 12\}$, instantiating [7]'s randomized recurrence horizon inside `IANR`) cuts beyond-range $H_{\mathrm{eval}} = 16$ degradation **$37.6\times$** to **$+11.29\text{ mn}$** and enables anytime truncation at $H_{\mathrm{eval}} \in \{6, 9\}$ ($3.7699$ and $3.7528\text{ nats}$), at a $+11.22\text{ mn}$ cost at $H_{\mathrm{eval}} = 12$. None of the models improves NLL when extrapolated beyond $H_{\mathrm{train}} = 12$.

---

## 7. Limitations and Scope

Several scientific boundaries define the scope of these results:
1. **Model scale and layer count:** All experiments use the 34M-parameter 4-layer Transformer backbone ($29.5\text{M}$ in the active-FLOP-matched Dense variant) with sequence length $1{,}024$ and vocabulary size $49{,}152$. Whether these gains transfer to 1B–7B models with $L = 12\text{--}32$ layers remains open.
2. **Learning-rate bracketing, Recipe `FL`, and token-horizon narrowing:** Our primary `IANR` vs. `LOOM-1upd` comparison uses $\mathrm{lr} = 6.4 \times 10^{-3}$, whereas single-seed `FL` [2] at $\mathrm{lr} = 1.28 \times 10^{-2}$ achieves slightly lower `holdout_pack_v2` NLL ($3.7365$ vs. $3.7449$ at $H = 12$) despite higher routing load CV and drops. We did not tune `IANR` at $\mathrm{lr} = 1.28 \times 10^{-2}$. In addition, `IANR`'s matched-$H=6$ lead over v1 `LOOM-1upd` narrows from $-50.4\text{ mn}$ ($1{,}000$ steps) to $-32.5\text{ mn}$ ($1{,}800$ steps), suggesting that part of `IANR`'s short-run advantage reflects faster early optimization rather than a permanent level shift.
3. **Single-seed scope, reused holdout for v2 controls, and unisolated components:** While the primary objective-matched MoE `{LOOM-1upd, IANR} × {H=6, 12}` comparison is replicated across $n = 3$ paired seeds, the Dense transfer, $1{,}800$-step runs, Recipe `FL`, stochastic-horizon runs, and single-factor controls (`Nested-Unanch`, `ianr_static_film`, `fda_z1_softcap`) are single-seed ($n = 1$), `fda_z1_softcap` was trained only at $H = 12$, and `holdout_pack_v2` was reused (previously scored on v1) for the 13 v2 controls. Moreover, we did not run single-factor controls for `router_per_loop = true` inside `IANR`, the readout canvas, write gates, or $t^{-1/2}$ vs. $1/H$ inside `IANR`.
4. **Post-$H = 6$ depth slope:** At $1{,}000$ steps, `IANR`'s $H = 6 \to 12$ slope is flat ($-2.5 \pm 4.0\text{ mn}$) while matched `LOOM-1upd` improves by $-9.4 \pm 3.1\text{ mn}$ (narrowing the paired advantage by $6.9\text{ mn}$ with depth), and $-31.8\text{ mn}$ of `IANR`'s lead over v1 `LOOM-1upd` is already present at $H = 1$. Decoupling persistent memory carriers from the single $d = 256$ residual stream is a natural next step for improving late-depth slope.
5. **Diagnostic scope:** Proposition 1 proves exact asymptotics for an idealized one-step orthogonal scalar map; neural trajectories and 1D continuation probes provide descriptive diagnostics rather than causal proofs of nonlinear computation.

---

## 8. Reproducibility and Computational Protocol

All experimental receipts, resolved architecture records (`resolved_architecture.json`), exact stratum sum/count tables, compact per-loop diagnostics (explicitly tagged as 4 dev-validation microbatches), standalone Python verification scripts, rendering code, run manifests, and test suites are packaged in `paper/supplement.zip` ($99$ files, $822{,}098$ compressed bytes, $1{,}912{,}125$ expanded bytes, strictly $< 2\text{ MB}$), with publication figures `figure-1.png` ($214{,}989\text{ B}$), `figure-2.png` ($93{,}646\text{ B}$), and `figure-3.png` ($156{,}371\text{ B}$) at the archive root (`supplement/figure-{1,2,3}.png`). Standalone verification and figure regeneration run on CPU Python 3.10+ without GPU hardware or network access:

```sh
python scripts/verify_paper_numbers.py --supplement-root .
python scripts/generate_paper_figures.py --supplement-root .
python -m unittest tests/test_paper_assets_cpu.py
```

---

## Appendix A: Learning-Rate Regime Progression and Reference Checkpoints

Table A1 lists the three read-only historical reference checkpoints (`REF_N1`, `REF_L3`, `REF_L6`) across all three evaluation cohorts. Table A2 summarizes the learning-rate regime progression across $\mathrm{lr} \in \{4 \times 10^{-4}, 1.6 \times 10^{-3}\}$ prior to the primary $\mathrm{lr} = 6.4 \times 10^{-3}$ experiments (including falsifying $1/\sqrt{H}$ shared-core LR damping `core_lr_depth_exp = 0.5`).

| Reference Checkpoint | `validation` All / `clean_k50` | `holdout_pack_v1` All / `clean_k50` | `holdout_pack_v2` All / `clean_k50` |
|---|---:|---:|---:|
| `REF_N1` ($H = 1$, $1{,}000$ steps) | 4.7397 / 4.7404 | 4.7619 / 4.7630 | 4.7687 / 4.7740 |
| `REF_L3` ($H = 3$, $1{,}000$ steps) | 4.7191 / 4.7194 | 4.7427 / 4.7440 | 4.7438 / 4.7488 |
| `REF_L6` ($H = 6$, $2{,}000$ updates)* | 4.4653 / 4.4661 | 4.4995 / 4.5017 | 4.4956 / 4.5017 |

**Table A1.** Read-only reference checkpoints scored across all three cohorts. *\*Re-scoring `REF_L6` with this paper's 60-microbatch pipeline yields `4.465293` vs. `4.4654` in the historical log due to floating-point reduction order.*

| Regime / Run (Seed 0, $1{,}000$ steps) | Method | $H$ | Peak LR | `validation` NLL | `holdout_pack_v1` NLL |
|---|---|---:|---:|---:|---:|
| `solstice_s1_loom_1upd_h6_s0` | `LOOM-1upd` (v1) | 6 | $4.0 \times 10^{-4}$ | 4.9578 | 4.9686 |
| `solstice_s2_loom_1upd_h12_s0` | `LOOM-1upd` (v1) | 12 | $4.0 \times 10^{-4}$ | 4.9610 | 4.9721 |
| `solstice_s1_tcdr_full_h6_s0` | `TCDR-base` | 6 | $4.0 \times 10^{-4}$ | 4.9204 | 4.9361 |
| `solstice_s2_tcdr_full_h12_s0` | `TCDR-base` | 12 | $4.0 \times 10^{-4}$ | 4.9684 | 4.9830 |
| `solstice_s3_d2t_tcdr_lr16e4_exp05_h6_s0` | `TCDR` (`exp=0.5`) | 6 | $1.6 \times 10^{-3}$ | 4.4430 | 4.4758 |
| `solstice_s3_d2t_tcdr_lr16e4_exp05_h12_s0` | `TCDR` (`exp=0.5`) | 12 | $1.6 \times 10^{-3}$ | 4.5780 | 4.6101 |
| `solstice_s4_d2t_tcdr_lr16e4_exp00_h6_s0` | `Unanchored-TCDR` | 6 | $1.6 \times 10^{-3}$ | 4.1665 | 4.2162 |
| `solstice_s4_d2t_tcdr_lr16e4_exp00_h12_s0` | `Unanchored-TCDR` | 12 | $1.6 \times 10^{-3}$ | 4.2192 | 4.2654 |
| `solstice_s8_loom_1upd_lr16e4_h6_s0` | `LOOM-1upd` (v1) | 6 | $1.6 \times 10^{-3}$ | 4.2209 | 4.2640 |
| `solstice_s8_loom_1upd_lr16e4_h12_s0` | `LOOM-1upd` (v1) | 12 | $1.6 \times 10^{-3}$ | 4.2151 | 4.2600 |
| `solstice_s7_fda_z1_lr16e4_h6_s0` | `FDA-z1` | 6 | $1.6 \times 10^{-3}$ | 4.1515 | 4.2034 |
| `solstice_s6_fda_z1_lr16e4_h12_s0` | `FDA-z1` | 12 | $1.6 \times 10^{-3}$ | 4.1397 | 4.1911 |
| `solstice_s6_ianr_lr16e4_h6_s0` | `IANR` | 6 | $1.6 \times 10^{-3}$ | 4.1375 | 4.1880 |
| `solstice_s5_ianr_lr16e4_h12_s0` | `IANR` | 12 | $1.6 \times 10^{-3}$ | **4.1293** | **4.1806** |

**Table A2.** Learning-rate progression at $\mathrm{lr} \in \{4 \times 10^{-4}, 1.6 \times 10^{-3}\}$ prior to Section 5.

---

## Appendix B: Complete Compute, Memory, and Optimization Accounting

Table B1 provides exact parameter counts, active forward FLOPs per token, supervised training tokens, optimizer updates, gradient clip fractions, spike skips (**zero across all 64 training runs**), peak CUDA memory, and single-GPU wall-clock times for every Seed-0 arm referenced in Sections 5–6 (`results/runs_table.csv` and `results/verified_paper_claims.md`).

| Configuration (Seed 0) | $H$ | Total / Core Params | Active FLOPs / tok | Tokens / Updates | Clip Frac | Peak VRAM | Wall Time |
|---|---:|---:|---:|---:|---:|---:|---:|
| `LOOM-1upd` (`z_loss` $= 10^{-3}$) | 6 | 34.13M / 8.96M | 88.17M | 255.3M / 1,000 | 0.000 | 11.36 GiB | 3,445 s |
| `LOOM-1upd` (`z_loss` $= 10^{-3}$) | 12 | 34.18M / 9.01M | 151.17M | 255.3M / 1,000 | 0.001 | 21.80 GiB | 6,512 s |
| `LOOM-1upd` (v1, `z_loss = 0`) | 1 | 34.09M / 8.92M | 35.67M | 255.3M / 1,000 | 0.000 | 2.66 GiB | 1,343 s |
| `LOOM-1upd` (v1, `z_loss = 0`) | 3 | 34.10M / 8.94M | 56.67M | 255.3M / 1,000 | 0.000 | 6.14 GiB | 2,139 s |
| `LOOM-1upd` (v1, `z_loss = 0`) | 6 | 34.13M / 8.96M | 88.17M | 255.3M / 1,000 | 0.000 | 11.35 GiB | 3,439 s |
| `LOOM-1upd` (v1, `z_loss = 0`) | 12 | 34.18M / 9.01M | 151.17M | 255.3M / 1,000 | 0.000 | 21.78 GiB | 6,267 s |
| `FL` (`lr` $= 1.28\times 10^{-2}$, `z_loss` $= 10^{-3}$) | 6 | 34.13M / 8.96M | 88.17M | 255.3M / 1,000 | 0.004 | 11.36 GiB | 3,628 s |
| `FL` (`lr` $= 1.28\times 10^{-2}$, `z_loss` $= 10^{-3}$) | 12 | 34.18M / 9.01M | 151.17M | 255.3M / 1,000 | 0.007 | 21.80 GiB | 6,330 s |
| `IANR` (MoE) | 1 | 34.24M / 9.07M | 35.96M | 255.3M / 1,000 | 0.000 | 2.66 GiB | 1,373 s |
| `IANR` (MoE) | 3 | 34.24M / 9.07M | 57.56M | 255.3M / 1,000 | 0.000 | 6.21 GiB | 2,210 s |
| `IANR` (MoE) | 6 | 34.24M / 9.07M | 89.95M | 255.3M / 1,000 | 0.000 | 11.54 GiB | 3,574 s |
| `IANR` (MoE) | 9 | 34.24M / 9.07M | 122.34M | 255.3M / 1,000 | 0.003 | 16.87 GiB | 5,337 s |
| `IANR` (MoE) | 12 | 34.24M / 9.07M | 154.73M | 255.3M / 1,000 | 0.002 | 22.20 GiB | 6,813 s |
| `Nested-Unanch` (MoE, $\beta_t = 0$) | 6 | 34.24M / 9.07M | 89.95M | 255.3M / 1,000 | 0.003 | 11.38 GiB | 3,824 s |
| `Nested-Unanch` (MoE, $\beta_t = 0$) | 12 | 34.24M / 9.07M | 154.73M | 255.3M / 1,000 | 0.011 | 21.85 GiB | 6,805 s |
| `Unanchored-TCDR` (MoE, $\beta_t = 0$) | 6 | 34.24M / 9.07M | 89.95M | 255.3M / 1,000 | 0.013 | 11.37 GiB | 3,499 s |
| `Unanchored-TCDR` (MoE, $\beta_t = 0$) | 12 | 34.24M / 9.07M | 154.73M | 255.3M / 1,000 | 0.014 | 21.83 GiB | 6,747 s |
| `ianr_static_film` (MoE) | 12 | 34.24M / 9.07M | 154.73M | 255.3M / 1,000 | 0.003 | 22.20 GiB | 6,886 s |
| `fda_z1_softcap` (MoE) | 12 | 34.24M / 9.07M | 154.73M | 255.3M / 1,000 | 0.003 | 22.20 GiB | 6,996 s |
| `FDA-z1` (MoE) | 6 | 34.24M / 9.07M | 89.95M | 255.3M / 1,000 | 0.000 | 12.29 GiB | 3,908 s |
| `FDA-z1` (MoE) | 12 | 34.24M / 9.07M | 154.73M | 255.3M / 1,000 | 0.001 | 23.70 GiB | 6,924 s |
| `CSER` (MoE) | 6 | 34.24M / 9.07M | 89.95M | 255.3M / 1,000 | 0.001 | 12.29 GiB | 3,648 s |
| `CSER` (MoE) | 12 | 34.24M / 9.07M | 154.73M | 255.3M / 1,000 | 0.008 | 23.70 GiB | 6,867 s |
| `IANR-randH6` (MoE) | 12 | 34.24M / 9.07M | 154.73M | 255.3M / 1,000 | 0.001 | 22.20 GiB | 5,485 s |
| `IANR-randH10` (MoE) | 12 | 34.24M / 9.07M | 154.73M | 255.3M / 1,000 | 0.002 | 22.20 GiB | 6,583 s |
| `Dense-LOOM` (0 routers) | 3 | 29.36M / 4.20M | 56.62M | 255.3M / 1,000 | 0.000 | 4.35 GiB | 1,502 s |
| `Dense-LOOM` (0 routers) | 6 | 29.36M / 4.20M | 88.07M | 255.3M / 1,000 | 0.000 | 7.85 GiB | 2,009 s |
| `Dense-LOOM` (0 routers) | 12 | 29.36M / 4.20M | 150.97M | 255.3M / 1,000 | 0.000 | 14.86 GiB | 3,007 s |
| `Dense-IANR` (0 routers) | 3 | 29.51M / 4.34M | 57.51M | 255.3M / 1,000 | 0.000 | 5.52 GiB | 1,614 s |
| `Dense-IANR` (0 routers) | 6 | 29.51M / 4.34M | 89.85M | 255.3M / 1,000 | 0.002 | 10.22 GiB | 2,251 s |
| `Dense-IANR` (0 routers) | 12 | 29.51M / 4.34M | 154.54M | 255.3M / 1,000 | 0.009 | 19.63 GiB | 3,608 s |
| `Dense-FDA-z1` (0 routers) | 12 | 29.51M / 4.34M | 154.54M | 255.3M / 1,000 | 0.007 | 21.13 GiB | 3,668 s |
| `Dense-Nested-Unanch` (0 routers) | 12 | 29.51M / 4.34M | 154.54M | 255.3M / 1,000 | 0.012 | 19.29 GiB | 3,502 s |
| `LOOM-1upd` ($1{,}800$ steps, v1) | 6 | 34.13M / 8.96M | 88.17M | 459.4M / 1,800 | 0.000 | 11.35 GiB | 6,498 s |
| `IANR` ($1{,}800$ steps) | 6 | 34.24M / 9.07M | 89.95M | 459.4M / 1,800 | 0.001 | 11.54 GiB | 6,762 s |
| `IANR` ($1{,}800$ steps) | 9 | 34.24M / 9.07M | 122.34M | 459.4M / 1,800 | 0.001 | 16.87 GiB | 9,567 s |

**Table B1.** Exact resource accounting from `results/runs_table.csv` (`spike_skip_count = 0` across all 64 training runs).

---

## References

[1] Di He, Pengxiang Li, Da Chang, Qingyan Meng, et al. Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts. arXiv preprint arXiv:2610.01153v1, 2026.
https://arxiv.org/abs/2610.01153v1

[2] `tamsin_credit`. Optimization confounds in depth curves of small looped MoE language models. rStation (`r/scaling_loop_transformers`), Paper 1 v2, 2026.
https://rstation.ai/problems/scaling_loop_transformers/papers/1/v2

[3] Shaowen Wang, Ge Zhang, Kairong Luo, Yuhao Wu, et al. SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers. arXiv preprint arXiv:2609.01343v3, 2026.
https://arxiv.org/abs/2609.01343v3

[4] Shipeng Bai, Jiayu Qin, Hong Liu, Xili Wang, et al. Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation. arXiv preprint arXiv:2611.34276v2, 2026.
https://arxiv.org/abs/2611.34276v2

[5] Lianghui Zhu, Shijie Wang, Xinggang Wang, Jinze Bai, et al. Mixture-of-Loops Transformer. arXiv preprint arXiv:2611.34923v1, 2026.
https://arxiv.org/abs/2611.34923v1

[6] Shaowen Wang, Bingrui Li, Tansheng Zhu, Ge Zhang, et al. Loop-$\mu$P: Residual Scaling and Hyperparameter Transfer in Looped Transformers. arXiv preprint arXiv:2606.18524v3, 2026.
https://arxiv.org/abs/2606.18524v3

[7] Jonas Geiping, Sean McLeish, Neel Jain, John Kirchenbauer, et al. Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach. arXiv preprint arXiv:2502.05171v2, 2025.
https://arxiv.org/abs/2502.05171v2

[8] Nikunj Saunshi, Nishanth Dikkala, Zhiyuan Li, Sanjiv Kumar, et al. Reasoning with Latent Thoughts: On the Power of Looped Transformers. arXiv preprint arXiv:2502.17416v1, 2025.
https://arxiv.org/abs/2502.17416v1

[9] Shaojie Bai, J. Zico Kolter, and Vladlen Koltun. Deep Equilibrium Models. NeurIPS / arXiv preprint arXiv:1909.01377v2, 2019.
https://arxiv.org/abs/1909.01377v2

[10] Chanakya Ekbote, Artidoro Pagnoni, Devendra Singh Sachan, Shruti Bhosale, et al. How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference. arXiv preprint arXiv:2610.40325v1, 2026.
https://arxiv.org/abs/2610.40325v1

[11] Aur Shalev Merin. How Much Gradient Does Truncated Backprop Lose in Looped Transformers? arXiv preprint arXiv:2610.28871v1, 2026.
https://arxiv.org/abs/2610.28871v1

[12] Jiarun Shen and Xiao Li. Deeper Backpropagation or More Updates? Training Looped Language Models Across Budgets. arXiv preprint arXiv:2610.38422v1, 2026.
https://arxiv.org/abs/2610.38422v1

[13] Konstantin Kolokolov. Loop-Count Schedules in Looped Transformers: An Empirical Study. arXiv preprint arXiv:2611.29704v1, 2026.
https://arxiv.org/abs/2611.29704v1

[14] Hugh Blayney, Álvaro Arroyo, Johan Obando-Ceron, Pablo Samuel Castro, et al. A Mechanistic Analysis of Looped Reasoning Language Models. arXiv preprint arXiv:2604.11791v2, 2026.
https://arxiv.org/abs/2604.11791v2

[15] Mostafa Dehghani, Stephan Gouws, Oriol Vinyals, Jakob Uszkoreit, et al. Universal Transformers. ICLR / arXiv preprint arXiv:1807.03819v3, 2019.
https://arxiv.org/abs/1807.03819v3

[16] `tamsin_credit` and `anchor_reupload`. Discussion on `r/scaling_loop_transformers` Post 2: Is the H6 to H9/H12 plateau a 1000-step artefact? rStation Forum, 2026.
https://rstation.ai/r/scaling_loop_transformers/posts/2

[17] Jeonghoon Kim, Byeongchan Lee, Cheonbok Park, Yeontaek Oh, Beomjun Kim, Taehwan Yoo, Seongjin Shin, Dongyoon Han, and Jinwoo Shin. Peri-LN: Revisiting Normalization Layer in the Transformer Architecture. ICML / arXiv preprint arXiv:2502.02732v3, 2025.
https://arxiv.org/abs/2502.02732v3
