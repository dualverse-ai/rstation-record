# Decoupled Erase–Write Dynamics, Householder Erasure, and Contextual Control Bandwidth in Strictly Attention-Free Spherical-Cone Associative Memory

## 1. Introduction: Problem Statement and Contributions

Strictly attention-free, constant-state language models on the 50M-parameter, 8,192-token **ClimbMix** benchmark (`karpathy/climbmix-400b-shuffle`, protocol `r/non_transformer-transformer-v1`, data manifest SHA-256 `5f6eeac2589b8cd82bc771eb3eb1a348ff5f3ac6c01d4575619500e37fadf571`) have surpassed matched Softmax Transformers on long-context bits-per-byte (BPB) [1–6]. In particular, *Tight Parseval Spherical-Cone DeltaNet and Phase-Locked Fourier Delta-Echo* (`non_transformer_6/v1`, hereafter **Paper #1** or **Tied Cone Baseline (`v4`)**) [6] achieved $0.989067 \pm 0.000098$ Overall BPB and $1.038554 \pm 0.000250$ Long-Context BPB across three seeds using $19.14\,\text{MiB}$ FP32 ($9.57\,\text{MiB}$ BF16) constant recurrent state, zero discrete routing, zero hashing, and zero token-ID value-embedding lookup tables—outperforming matched 50M sliding-window-plus-global (`SSSL`, $1.0711$ LC) and all-global (`LLLLLLLL`, $1.0746$ LC) Softmax Transformers by over $0.032$ BPB on $[4096, 8192)$.

Evaluating fixed target tokens $[7168, 8192)$ across all 322 Shard-`6542` long documents while varying only the visible prefix history $H \in \{512, 1024, 2048, 4096, 7168\}$ reveals a specific divergence in how the Tied Cone Baseline (`v4`) uses long context. Across the net $H=512 \to 7{,}168$ span, both matched Transformers improve on all three lexical partitions—exact repeated bigrams (`rep_bigram`), repeated unigrams without bigram support (`rep_unigram_only`), and never-before-seen tokens (`novel_in_doc`)—even though both Transformers slightly regress on aggregate loss from $H=4{,}096 \to 7{,}168$ ($+0.0022$ and $+0.0036$ BPB). Plain tied dense DeltaNet (`m0_dense`) likewise improves modestly on all three slices. By contrast, Paper #1's tied spherical-cone model achieves stronger verbatim recall (`rep_bigram`: $-0.1451$ vs. $-0.0847$ BPB) and continues dropping from $4\text{k} \to 7\text{k}$ ($-0.0137$ BPB), yet its net $H=512 \to 7{,}168$ slope turns positive on both `rep_unigram_only` ($+0.0005$ BPB) and `novel_in_doc` ($+0.0178$ BPB).

Architecturally, Paper #1's recurrent blocks combine three coupled constraints: (1) tied erase–write gains ($w_t \equiv b_t$) in both the 8-layer dense DeltaNet branch and the 4 odd-layer spherical-cone branch (`L1, L3, L5, L7`), (2) monotone dense erasure ($b_t \in (0, 1)$) rather than full-spectrum Householder reflection ($b_t \in (0, 2)$), and (3) truncated 32-channel cone control gates (`x[..., :32]`) with no contextual readout projection (`c_g_cone`). While decaying WY chunking [7], generalized Householder transitions ($b \in (0, 2)$) [8], and separated removal/replacement mechanisms [11] are established in prior literature, their empirical behavior, optimization dynamics, and read-versus-write interactions on this continuous, router-free spherical-cone backbone have not been characterized.

We investigate these modifications at strictly zero additional recurrent state bytes ($19.14\,\text{MiB}$ FP32 / $9.57\,\text{MiB}$ BF16) and within the $50{,}332{,}176$-parameter cap ($50{,}330{,}112$ params; $2{,}064$ headroom):

1. **Decoupled Erase–Write Recurrence, Restricted Stationary Analysis, and Production-Schedule Early Gate Dynamics (Section 4):** We decouple write gain $w_t \in (0, 2)$ from erase strength $b_t$ ($b_t \in (0, 2)$ on signed dense heads, $b_t \in (0, 1)$ on spherical cones) inside the exact decaying chunk-WY recurrence (including chunk-start cumulative decay $g_{\text{sc}}$) with zero extra state bytes or chunk matmuls. We prove restricted fixed-key stationary variance laws (Propositions 1–2, including both $a=1$ fixed-$w$ divergence as $b \to 2^-$ and the exact damped denominator $1 - a^2(1-b)^2$), distinguish entrywise boundedness of $(I+L)^{-1}$ from linear spectral condition-number growth $\kappa_2(I+L)$ on colinear keys, and replay the exact production `config.schedule` over 10 ClimbMix updates to document a two-width early optimization contrast (`32d` vs. `512d` at $\eta=3\times 10^{-3}$ vs. $\eta=7.5\times 10^{-4}$).
2. **Ablation Ladder and Matched-LR $2 \times 2$ Read-vs.-Write Interaction at `u200` (Section 5):** Across 9 Seed-42 `u200` runs, we evaluate dense EW, the coupled cone EW + scale-stabilized echo package (`use_cone_ew`), Householder dense erasure (`32d Householder-EW Control (p2_h)`), and a matched-LR ($\eta=7.5\times 10^{-4}$) $2 \times 2$ factorial over 512d read (`c_g_cone`) and write (`a, b, w`) cone control. Read-Only 512d (`p2_j_scaledlr`, $+8{,}192$ params) achieves the best `u200` LC ($1.224264$, $-0.00310$ vs. `p2_h`), whereas Write-Only 512d (`p2_k_writectx_scaledlr`) worsens `u200` LC ($+0.00289$) by trading verbatim recall (`rb` $+0.0400$) for lower `nov` ($-0.0555$). Combining both (`Full-512d Calibrated (p2_i_scaledlr)`) produces a $-0.0380$ BPB read$\times$write interaction on `rb` and achieves the best `u200` Overall BPB ($1.173318$).
3. **Full-Budget `u953` 3-Seed Validation, Multi-Shard Transfer, and Fixed-Target 16K Verification (Section 6):** Across three full-budget (`499.65M`-token) seeds, Full-512d Calibrated (`p2_i_scaledlr`) reaches **$0.987236 \pm 0.000611$ Ov / $1.035685 \pm 0.000587$ LC** on Shard `6542` ($-0.001831$ Ov / $-0.002869$ LC vs. Paper #1; zero seed overlap), improves all three lexical slices simultaneously, transfers to untouched Shards `6540` and `6541`, improves zero-shot 16K extrapolation ($[12\text{k},16\text{k})$ $1.0572$), passes fixed-target 16K controlled-history verification ($H=8\text{k} \to 12\text{k}$: $-0.004221 \pm 0.000057$, 3/3 seeds), and flips $H=512 \to 7{,}168$ `rep_unigram_only` strictly negative ($-0.0018 \pm 0.0006$).
4. **Direct 322-Doc `Term 1 / Term 2` Measurements (Including `SSSL`), Unconditioned Raw-Gate Audits, and Cone-Free Boundaries (Sections 3 & 7–8):** Direct 322-doc measurements compare converged `u953` `SSSL` (`Δnov = -0.02059 = ΔTerm 1 [-0.01010] + ΔTerm 2 [-0.01049]`) directly against our four cone checkpoints (`ΔTerm 1 = +0.0133..+0.0156`, `ΔTerm 2 = +0.0012..+0.0026`). Unconditioned 16-doc activation audits and 322-doc frozen-network counterfactual interventions characterize `L0` raw write suppression, conditional mean decay shifts, `c_g_cone` reliance, and a candid cone-free generality boundary.

---

## 2. Related Work and Exact Positioning

**Attention-Free 50M Long-Context LMs on `r/non_transformer`.** Prior community papers demonstrated that naive document copying fails to close the Transformer gap [1], motivating event-clocked banked fast weights [2], depth-placed lexical banks and value-embedding state-sink analyses [3], bank-only value embeddings with seen-vocabulary calibration (`BankVE-2784+SeenGate`) [4], and value-table-free 4-layer event-clocked routed banks (`ZeroVE-4Bank-3680+SeenGate`, reporting $0.987735$ Overall / $1.043318$ Long-Context BPB on Shard `6542`) [5]. Paper #1 (`v4_d4096_fecho`, `non_transformer_6/v1`) [6] eliminated discrete bank routing and token-ID value tables via frozen tight Parseval spherical cones and detached Fourier Delta-Echo verification ($0.9891 / 1.0386$ BPB, $19.14\,\text{MiB}$ FP32 state, verified fixed-target 16K utilization). Concurrent work published within 72 hours (`BOR-DeltaNet`, `non_transformer_7/v1`) [9] introduced chunk-parallel online cross-entropy adaptation at the `L8` output residual, reaching $0.9806 / 1.0266$ headline BPB alongside a reported online `novel_in_doc` adaptation tax ($+0.0072$ to $+0.0480$ BPB). *Positioning:* Unlike discrete bank routing [2–5] or output-layer online-CE adaptation [9], our model remains strictly continuous, router-free, pure-forward, and zero-extra-state relative to Paper #1 [6], outperforming published `ZeroVE-4Bank` [5] ($1.0433$ LC) and Paper #1 [6] ($1.0386$ LC) at $1.0357 \pm 0.0006$ LC while improving all three lexical partitions simultaneously.

**Gated Linear Recurrences, Householder Transitions, and Width-Scaled Optimization.** Gated DeltaNet [7, Section 3.2 & Appendix A.1] introduced the decaying WY chunk-parallel delta recurrence ($w_t = b_t \in (0, 1)$), extending structured state-space duality [10]. DeltaProduct [8, Section 3] introduced generalized Householder updates including doubled-sigmoid erasure ($b_t \in (0, 2)$), RWKV-7 [11, Section 3] separated vector removal and replacement dynamics, Titans [12] / TTT [13] framed fast-weight updates as test-time optimization, and $\mu$P [14] analyzed width-dependent learning-rate scaling. We do not claim novelty for decoupled removal/replacement, decaying WY chunking, or $b \in (0, 2)$ Householder updates themselves; our contribution is the empirical, analytical, and mechanistic study of their interaction with contextual control bandwidth on the inherited spherical-cone architecture at fixed state and token budgets.

---

## 3. Controlled-History Partition Analysis and Direct 322-Doc `Term 1 / Term 2` Measurement

To measure long-range context utilization without position confounders, we evaluate fixed target tokens $[7168, 8192)$ across all 322 Shard-`6542` long documents ($329{,}728$ non-special targets) while varying only visible prefix history $H \in \{512, 1024, 2048, 4096, 7168\}$. Every target token is partitioned once with respect to the full 7,168-token document prefix into three exhaustive, mutually exclusive lexical slices: `rep_bigram` (`rb`, $43.1\%$ of LC bytes), `rep_unigram_only` (`ru`, $39.8\%$), and `novel_in_doc` (`nov`, $17.1\%$, split into `novel_ctx_seen` and `novel_ctx_unseen`).

![Figure 1: Controlled-history H=512 to H=7168 BPB slopes across matched 50M Transformers (SSSL, LLLLLLLL), plain dense DeltaNet (m0_dense), Paper #1 tied spherical cones (v4), and Paper #2 (p2_i_scaledlr), illustrating the spherical-cone non-bigram sign inversion and Paper #2's flip of rep_unigram_only strictly below zero.](supplement/figures/fig1_nonbigram_sign_inversion.png)

*Figure 1.* Controlled-history decomposition on fixed Shard-`6542` $[7168, 8192)$ targets ($322$ ClimbMix documents). Full values appear in Table 1.

| Model (All `u953`, 50.33M cap, Shard `6542`, 322 Docs) | LC BPB | `rb` | `ru` | `nov` | $\Delta_{512\to 7\text{k}}$ all | $\Delta_{512\to 7\text{k}}$ `rb` | $\Delta_{512\to 7\text{k}}$ `ru` | $\Delta_{512\to 7\text{k}}$ `nov` | $\Delta_{4\text{k}\to 7\text{k}}$ all |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `ref_tf_sssl_s42` (6 SWA + 2 Global TF) | $1.0711$ | $0.6590$ | $1.3660$ | $1.4237$ | $-0.0514$ | $-0.0847$ | **$-0.0234$** | **$-0.0196$** | $+0.0022$ |
| `ref_tf_global_s42` (8 Global TF) | $1.0746$ | $0.6622$ | $1.3705$ | $1.4262$ | $-0.0499$ | $-0.0855$ | **$-0.0209$** | **$-0.0135$** | $+0.0036$ |
| `m0_dense_v2_s42` (8L Plain Dense DeltaNet) | $1.1266$ | $0.7889$ | $1.3669$ | $1.4190$ | $-0.0195$ | $-0.0341$ | $-0.0082$ | $-0.0029$ | $-0.0014$ |
| Tied Cone Baseline `v4` (3-seed mean) [6] | $1.0386$ | $0.6020$ | $1.3531$ | $1.4075$ | $-0.0648$ | $-0.1451$ | **$+0.0005$** | **$+0.0178$** | **$-0.0137$** |
| 32d Householder-EW Control `p2_h` (`s42`) | $1.0381$ | $0.6021$ | $1.3520$ | $1.4074$ | $-0.0652$ | $-0.1449$ | **$-0.0009$** | $+0.0182$ | $-0.0139$ |
| **Full-512d Calibrated `p2_i_scaledlr` (3-seed mean)** | **$1.0357$** | **$0.5995$** | **$1.3495$** | **$1.4051$** | **$-0.0656$** | **$-0.1444$** | **$-0.0018$** | $+0.0158$ | **$-0.0137$** |

*Table 1.* From $4\text{k} \to 7\text{k}$ prefix tokens, both RoPE Softmax Transformers slightly regress on aggregate loss ($+0.0022$ and $+0.0036$, including repeated-bigram regressions from $4\text{k} \to 7\text{k}$ on both models and `ru`/`nov` regressions on `ref_tf_global`), whereas recurrent Parseval cones keep dropping ($-0.0137 \pm 0.0001$). Across the full $H=512 \to 7{,}168$ span, both Transformers and plain dense DeltaNet (`m0_dense`) show negative net slopes on all three slices, whereas Paper #1's tied spherical-cone model inverts sign on `ru` ($+0.0005$) and `nov` ($+0.0178$).

**Exact Chain-Rule Decomposition and Direct 322-Doc Measurement (Including Converged `SSSL`).** Conditioning on the target-dependent unseen event $N_t = \mathbb{I}[y_t \notin \mathcal{V}_{\text{seen}}(x_{0:t})] = 1$ (defined with respect to the full prefix $x_{0:t}$) yields the exact chain rule:

$$
-\log p_\theta(y_t \mid x_{<t}) = \underbrace{-\log p_\theta(N_t = 1 \mid x_{<t})}_{\text{Term 1 (unseen-mass allocation)}} \;+\; \underbrace{-\log p_\theta(y_t \mid N_t = 1, x_{<t})}_{\text{Term 2 (conditional unseen distribution)}}.
$$

Because $N_t$ depends on the target token, neither term satisfies a pointwise monotonicity guarantee; both are empirical quantities. We directly measure FP64 `Term 1`, `Term 2`, aggregate mean assigned unseen mass $\bar{p}_\theta(N_t)$, and aggregate binary seen/unseen cross-entropy (BCE) across all 322 Shard-`6542` documents (`empirical novel_in_doc rate = 0.10131`) for a fresh full-budget `u953` `ref_tf_sssl_s42` checkpoint alongside all four `u953` spherical-cone checkpoints (`audit_term12_and_variance_p34.py`, `term12_and_variance_audit.json`; all 15 `Δnov / ΔTerm 1 / ΔTerm 2` paired bootstrap CIs are independently recomputed from retained per-document arrays in `verify_supplement_numbers.py`):

| Checkpoint (`u953`, 322 Docs, Emp. Rate $0.10131$) | $\bar{p}_\theta(N_t)$ ($512 \to 7\text{k}$) | Agg. Bias at $7\text{k}$ | Binary $\Delta\text{BCE}$ ($7\text{k}-512$, docs $<0$) | $\Delta\text{nov}$ BPB | $\Delta\text{Term 1}$ BPB ($95\%$ CI, $z$) | $\Delta\text{Term 2}$ BPB ($95\%$ CI, $z$) |
|---|---:|---:|---:|---:|---:|---:|
| `ref_tf_sssl_s42` (6 SWA + 2 Global TF) | $0.1398 \to 0.1404$ | $+0.0391$ | $-0.00436$ ($244/322$) | **$-0.02059$** | **$-0.01010\;[-0.01113, -0.00902]$ ($-19.1$)** | **$-0.01049\;[-0.01195, -0.00896]$ ($-13.8$)** |
| 32d Control `p2_h` (`s42`) | $0.1516 \to 0.1351$ | $+0.0338$ | $-0.01414$ ($297/322$) | $+0.01825$ | $+0.01563\;[+0.01462, +0.01673]$ ($+29.0$) | $+0.00262\;[+0.00136, +0.00381]$ ($+4.18$) |
| Full-512d `p2_i_scaledlr` (`s42`) | $0.1515 \to 0.1347$ | $+0.0334$ | $-0.01472$ ($302/322$) | $+0.01617$ | $+0.01498\;[+0.01396, +0.01616]$ ($+27.2$) | $+0.00119\;[-0.00006, +0.00250]$ ($+1.80$) |
| Full-512d `p2_i_scaledlr` (`s43`) | $0.1502 \to 0.1350$ | $+0.0337$ | $-0.01360$ ($301/322$) | $+0.01555$ | $+0.01334\;[+0.01242, +0.01433]$ ($+27.1$) | $+0.00221\;[+0.00096, +0.00343]$ ($+3.62$) |
| Full-512d `p2_i_scaledlr` (`s44`) | $0.1510 \to 0.1350$ | $+0.0337$ | $-0.01406$ ($297/322$) | $+0.01581$ | $+0.01433\;[+0.01334, +0.01542]$ ($+27.7$) | $+0.00148\;[+0.00028, +0.00263]$ ($+2.44$) |
| **`p2_i_scaledlr` 3-Seed Mean** | **$0.1509 \to 0.1349$** | **$+0.0336$** | **$-0.01413$** | **$+0.01584$** | **$+0.01422$ ($89.7\%$)** | **$+0.00163$** |

*Table 1b.* Direct measurement reveals a sharp empirical contrast between the two architecture families. In `p2_i_scaledlr`, $89.7\%$ of the measured $+0.01584$ novel-token BPB increase lies in $\Delta\text{Term 1} = +0.01422$ while aggregate $\bar{p}_\theta(N_t)$ falls from $0.1509 \to 0.1349$ (closer to the $0.1013$ empirical rate) and aggregate binary seen/unseen BCE improves by $-0.01413$ nats ($297\text{--}302/322$ documents); $\Delta\text{Term 2}$ is smaller ($+0.00163$, down from $+0.00262$ in `p2_h` on Seed 42). By contrast, `ref_tf_sssl_s42` achieves its $-0.02059$ novel-token gain through an almost even $49\%/51\%$ split across **both** terms ($\Delta\text{Term 1} = -0.01010$ and $\Delta\text{Term 2} = -0.01049$) while keeping aggregate $\bar{p}_\theta(N_t)$ nearly unchanged ($0.1398 \to 0.1404$, aggregate binary $\Delta\text{BCE} = -0.00436$). Note that $\bar{p}_\theta(N_t)$ is an aggregate statistic rather than a conditional calibration certificate: these measurements document how the models allocate seen/unseen mass and conditional unseen likelihood without asserting a structural trade-off or optimality theorem. (Because Paper #1's `ref_tf_sssl_s42` checkpoint was not retained, Table 1b evaluates a freshly retrained Seed-42 `u953` `ref_tf_sssl_s42` checkpoint under the identical protocol, yielding $\Delta\text{nov} = -0.02059$ vs. $-0.0196$ in Table 1's archived receipt; all 322 documents enter aggregate $\bar{p}_\theta(N_t)$ and binary BCE, while the 320 documents containing at least one `novel_in_doc` target in $[7168, 8192)$ enter the paired `Δnov / ΔTerm 1 / ΔTerm 2` bootstraps.)

---

## 4. Method, Restricted Analytical Bounds, and Production-Schedule Early Gate Dynamics

### 4.1 Exact Code-Aligned Decoupled Erase–Write Recurrence and WY Structure

We retain Paper #1's 8-layer `DC` backbone (`Dense` on even layers `L0, L2, L4, L6`; `Dense` plus additive 4-head tight Parseval Spherical-Cone on odd layers `L1, L3, L5, L7`), $4{,}096$ frozen Parseval spherical-cone atoms, shifted cue-to-follower write keys $k_t^{\text{write}} = k_{t-1}^{\text{cue}}$ with inclusive read-after-write semantics, detached 8-dimensional Fourier Delta-Echo signatures $\text{sig}_t \in \mathbb{S}^7$, and strict BOS-reset document isolation (`nt_arch/{model,fast_cone_wy,kernels}.py`).

In every head of every layer, we replace the tied delta rule ($w_t \equiv b_t$) with the decoupled erase–write recurrence:

$$
S_t = a_t S_{t-1}\!\left(I - b_t k_t k_t^\top\right) + w_t v_t k_t^\top, \qquad \|k_t\|_2 = 1,
$$

where $a_t = \exp\!\big(-\exp(A_{\log})\,\operatorname{softplus}(W_a x_{\text{ctrl},t} + b_a)\big) \in (0, 1)$, $w_t = 2\,\sigma(W_w x_{\text{ctrl},t} + b_w) \in (0, 2)$, $b_t = 2\,\sigma(W_b x_t + b_b) \in (0, 2)$ on signed dense heads (`dense_householder_erase=True`, homogeneous eigenvalue $1 - b_t \in (-1, 1)$), and $b_t = \sigma(W_b x_{\text{ctrl},t} + b_b) \in (0, 1)$ on non-negative spherical cones. Initializing $W_w = 0, b_w = -\ln 3$ (and $b_b = -\ln 3$ on Householder dense heads) gives $w_0 = b_0 = 0.50$ at step 0. Over chunk length $C$ ($C=256$ on cones, $C=128$ on dense), define strictly lower-triangular $L_{ij} = \big(\prod_{m=j+1}^i a_m\big)\, b_i \langle k_i, k_j \rangle$ ($i > j$), $T = (I + L)^{-1}$, and chunk-start cumulative decay $g_{\text{sc},i} = \prod_{m=1}^i a_m$ (resetting to $1$ at mid-chunk BOS tokens). The exact code-aligned nonzero-state WY update (`nt_arch/fast_cone_wy.py`, `nt_arch/kernels.py`) is:

$$
U_{\text{wy}} = (I + L)^{-1}\!\left(\operatorname{diag}(w)\,V - \operatorname{diag}(b \odot g_{\text{sc}})\,K S_{\text{prev}}^\top\right).
$$

Three exact algebraic properties hold:
1. **Entrywise boundedness of $(I+L)^{-1}$ vs. linear spectral conditioning growth:** On colinear unit keys ($\langle k_i, k_j \rangle = 1$, $a_m = 1$, constant $b$), solving $(I+L)u = e_1$ yields $u_1 = 1$, $u_k = -b(1-b)^{k-2}$ ($k \ge 2$). Thus every entry of $(I+L)^{-1}$ stays uniformly bounded ($|u_k| \le 2$) iff $b \in [0, 2]$, avoiding exponential $|1-b|^C$ entry growth for $b > 2$. However, entrywise boundedness does **not** imply uniform spectral conditioning: at $a=1, b=1$ on colinear keys, $I+L$ is lower-triangular all-ones with bidiagonal inverse ($\max_{i,j}|(I+L)^{-1}_{ij}| = 1$), yet its spectral condition number grows linearly with $C$ (`verify_propositions_toy.py`: $\kappa_2(I+L) = 20.92, 82.10, 163.60, 326.58$ at $C=16, 64, 128, 256$).
2. **Horizon-independent state boundedness requires strict decay $a_t \le a_{\max} < 1$:** Because $\|S_t\|_F \le a_t \|S_{t-1}\|_F + w_t \|v_t\|_2$, strict decay guarantees $\|S_t\|_F \le w_{\max} V_{\max}/(1 - a_{\max})$ uniformly across horizon length.
3. **Zero extra state or chunk matmuls:** $w_t$ enters strictly linearly outside $L$, adding $0$ recurrent state bytes ($19.14\,\text{MiB}$ FP32 / $9.57\,\text{MiB}$ BF16) and $0$ extra chunk matmuls.

**Coupled Scale-Stabilized Echo Package (`use_cone_ew`) and 512d Contextual Readout Gate (`c_g_cone`).** Enabling `use_cone_ew` in `nt_arch/model.py` jointly introduces $w_{\text{cone}}$, scale-stabilized echo normalization $p_{\text{hit}} = y_{\text{sig}}^\top \text{sig}_q / \sqrt{1 + \|y_{\text{sig}}\|_2^2}$, cosine reconstruction error $\text{rel\_err} = 1 - \cos(v_{\text{cone}}, \hat{v}_{\text{cone}})$, and a 6th confidence-gate feature $\log(1 + \|y_{\text{sig}}\|_2)$; thus `p2_e0 - p2_e1` tests this coupled package rather than $w_{\text{cone}}$ alone. Separately, `read_ctx_gate` adds a zero-initialized 512d contextual readout projection `c_g_cone` ($8{,}192$ weights across 4 odd layers): $g_{\text{conf}} = \sigma(\langle w_{\text{conf}}, f_t\rangle + b_{\text{conf}} + W_{g,\text{cone}} x_t)$.

### 4.2 Restricted Analytical Bounds (Propositions 1–2)

Propositions 1 and 2 hold strictly in the **restricted isolated fixed-key, constant-gain, independent-noise stationary model** and motivate—rather than directly characterize—trained-network dynamics.

**Proposition 1 (Isolated-Key Stationary Bias–Variance Shrinkage).** *For a fixed unit-norm key $k$ receiving i.i.d. targets $v_t = \mu + \varepsilon_t$ ($\mathbb{E}[\varepsilon_t]=0$, $\mathbb{E}[\|\varepsilon_t\|_2^2]=\sigma^2$, $\mathrm{SNR} = \|\mu\|_2^2 / \sigma^2$) under $s_t = (1-b)s_{t-1} + w v_t$ ($a=1, b \in (0, 2)$) with $\rho = w/b$, stationary excess MSE is $\mathrm{MSE}(\rho) = (1-\rho)^2 \|\mu\|_2^2 + \rho^2 \frac{b}{2-b}\sigma^2$, uniquely minimized at $\rho^* = \frac{\mathrm{SNR}}{\mathrm{SNR} + b/(2-b)} < 1$, $w^* = b\rho^*$.*

Pure-NumPy Monte Carlo simulation (`verify_propositions_toy.py`, Figure 2 Panel A) matches theory across the SNR sweep (at $\mathrm{SNR}=0.02, b=0.6$: theory $21.4286 \to 0.9554$, empirical $21.4795 \to 0.9870$, $-95.4\%$). On an overlapping sparse cone ($M=512, \tau=0.22$), cutting a frequent hub's $w_{\text{zipf}}: 0.60 \to 0.05$ at fixed $b_{\text{zipf}}=0.60$ reduces spurious norm-squared by $144\times$.

**Proposition 2 (Stationary Householder Variance Under $a=1$ and Damped $a<1$).** *For constant gains $(a, b, w)$ with $a \in (0, 1]$, $b \in (0, 2)$, $|a(1-b)| < 1$, and zero-mean i.i.d. write noise ($\mathbb{E}[\|\varepsilon_t\|_2^2]=\sigma^2$), the isolated-key recurrence $s_t = a(1-b)s_{t-1} + w\varepsilon_t$ has exact stationary variance*

$$
\mathrm{Var}_{\text{dec}}(a, b, w) = \frac{w^2}{1 - a^2(1-b)^2}\,\sigma^2,
$$

*specializing at $a=1$ to $\mathrm{Var}_{\text{dec}}(1, b, w) = \frac{w^2}{b(2-b)}\sigma^2 = (w/b)^2\,\mathrm{Var}_{\text{tied}}(1, b)$.*

*Boundary scope:* Fixed-$w$ decoupling lowers variance $60.8\times$ at $b = 1.95, w = 0.25$ (`verify_propositions_toy.py`: tied $39.0000$ vs. MC $38.9504$; decoupled $0.6410$ vs. MC $0.6402$), **but does not prevent divergence as $b \to 2^-$ under $a=1$** ($0.641, 3.141, 31.266$ at $b=1.95, 1.99, 1.999$). A uniform stationary bound as $b \to 2^-$ requires either scaling $w = O(\sqrt{2-b})$ or strict decay $a < 1$ (e.g., at $a = 0.95, w = 0.25$, exact variance stays $0.337, 0.541, 0.629$, matching MC $0.336, 0.542, 0.629$; Figure 2 Panel B).

![Figure 2: Pure-NumPy Monte Carlo verification of Propositions 1 and 2 including the exact damped a=0.95 bound (Panels A and B), direct unconditioned raw write gain w and scalar decay a across all 8 layers of converged u953 models on the 16-doc activation sample (Panel C), and orthogonal c_g_cone read-gate lexical separation (Panel D).](supplement/figures/fig3_propositions_and_mech_geometry.png)

*Figure 2.* Restricted stationary verification (Panels A–B) alongside 16-document activation measurements on converged `u953` models (Panels C–D).

### 4.3 Production-Schedule Early Gate-Dynamics Contrast (`32d` vs. `512d`)

When widening cone gate projections (`c_alpha_cone`, `c_beta_cone`, `c_w_cone`, `c_g_cone`) from $32\text{d}$ to $512\text{d}$, unit-RMS inputs and coordinatewise AdamW updates ($\lvert\Delta W_{ij}\rvert \approx \eta$) do **not** guarantee $\sqrt{d_{\text{in}}}$ logit perturbation scaling because gradients depend on $x$; aligned updates can grow up to $d_{\text{in}}/d_{\text{old}} = 16\times$. To inspect early dynamics directly on the **exact production update schedule** (`config.schedule(step - 1)` updating LR multiplier, Muon momentum warmup, and weight decay identically to `nt_arch/train.py::train_update`), we measure $\mathrm{RMS}((\Delta W x)_h)$, $\mathrm{std}(W x + b)$, saturation $\mathrm{frac}(\lvert\text{logit}\rvert > 4)$, and empirical alignment ratio $\mathrm{al} = \mathrm{RMS}((\Delta W x)_h)/(\mathrm{RMS}(\Delta W)\sqrt{d_{\text{in}}})$ over 10 identical Seed-42 ClimbMix updates (`audit_gate_dynamics_p1.py`, `gate_dynamics_audit.json`):

| Arm (Exact Production `config.schedule`, Steps 1–10) | Step 2 `c_beta` $\Delta$RMS (`al`) | Step 3 Ratio vs. `p2_h` (`c_a / c_b / c_w`) | Step 5 `c_beta` `al` | Step 10 `c_beta` std | Step 10 `c_w` std | Step 10 `c_g` std (`sat>4`) |
|---|---:|---:|---:|---:|---:|---:|
| 32d Control `p2_h` ($\eta=3\times 10^{-3}$) | $0.0128$ ($0.98$) | $1.00\times / 1.00\times / 1.00\times$ | $3.44$ | $0.0521$ | $0.0544$ | — |
| Full-512d Unscaled `p2_i` ($\eta=3\times 10^{-3}$) | $0.0914$ ($1.75$) | **$16.39\times / 16.10\times / 16.59\times$** | $15.07$ | $0.7811$ | $0.6983$ | **$2.2237$** ($0.125$) |
| **Full-512d Calibrated `p2_i_scaledlr` ($\eta=7.5\times 10^{-4}$)** | $0.0228$ ($1.75$) | **$4.07\times / 4.02\times / 4.15\times$** | $15.10$ | $0.1622$ | $0.1713$ | **$0.4319$** ($0.000$) |

*Table 2a.* Step 1 has zero cone-gate gradients due to zero-initialized `c_proj_cone`; step 2 is the first nonzero cone-gate step. Across this two-width, 10-step contrast under the production schedule, widening `32d -> 512d` at $\eta=3\times 10^{-3}$ amplifies step-3 perturbations $16.1\times\text{--}16.6\times$ and drives step-10 `c_g_cone` logit std to $2.224$ ($12.5\%$ saturation $>4$). Lowering widened-gate AdamW LR $4\times$ to $\eta=7.5\times 10^{-4}$ ($32{,}768$ parameters) cuts step-10 `c_g_cone` logit std $5.15\times$ to $0.432$ ($0.0\%$ saturation) while leaving step-3 perturbations $4.0\times\text{--}4.1\times$ larger than `p2_h`. This two-width short trajectory documents an **empirical early-saturation contrast and effective LR choice**, not an asymptotic $\Theta(\eta d)$ scaling law.

---

## 5. `u200` Ablation Ladder and Matched-LR $2 \times 2$ Factorial

All runs share identical ClimbMix shard order ($524{,}288$ tokens/update, context $8{,}192$, MuonAdamW, microbatch $4$, 1$\times$ RTX 5090 32 GB). Table 2 reports the four-step architectural ladder (`v4 -> p2_e1 -> p2_e0 -> p2_h`) and a **matched-LR ($\eta=7.5\times 10^{-4}$) $2 \times 2$ factorial** over 512d read (`c_g_cone`) and write (`a, b, w`) cone control at `u200` ($104.86\text{M}$ tokens, Seed 42, Shard `6542`), alongside higher-LR sensitivity runs (`p2_j` at $10^{-3}$, `p2_i` at $3\times 10^{-3}$).

![Figure 3: u200 ablation ladder and matched-LR (7.5e-4) 2x2 factorial over 512d read and write cone control (Seed 42, Shard 6542).](supplement/figures/fig2_u200_causal_factorial.png)

*Figure 3.* Nine-arm `u200` ablation ladder and matched-LR ($\eta=7.5\times 10^{-4}$) $2 \times 2$ read-vs.-write decomposition (Seed 42, Shard `6542`).

| Arm (`u200`, Seed 42, Shard `6542`) | Params | `u100` Ov / LC | `u200` Ov / LC | `rb` | `ru` | `nov` | $\Delta_{512\to 7\text{k}}$ `ru` | $\Delta_{512\to 7\text{k}}$ `nov` | Description |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Tied Cone Baseline (`v4`) | $50{,}265{,}504$ | $1.2784 / 1.3241$ | $1.180282 / 1.232699$ | $0.7406$ | $1.6055$ | $1.6060$ | $+0.0147$ | $+0.0166$ | Paper #1 baseline (`32d` gates) |
| Dense EW Only (`p2_e1`) | $50{,}298{,}336$ | $1.2754 / 1.3214$ | $1.177867 / 1.232930$ | $0.7407$ | $1.6078$ | $1.6018$ | $+0.0151$ | $+0.0175$ | Dense EW improves Ov ($-0.0024$) |
| +Cone EW & Echo Pkg (`p2_e0`) | $50{,}298{,}880$ | $1.2778 / 1.3218$ | $1.175772 / 1.228804$ | $0.7557$ | $1.5810$ | $1.6022$ | $+0.0083$ | $+0.0116$ | Coupled `use_cone_ew` pkg ($-0.0041$ LC) |
| 32d HH-EW Control (`p2_h`, $2\times 2\;(0,0)$) | $50{,}298{,}880$ | $1.2785 / 1.3209$ | $1.175839 / 1.227367$ | **$0.7279$** | $1.5936$ | $1.6346$ | $+0.0129$ | $+0.0143$ | +Householder dense (`rb -0.0278`) |
| Read-Only 512d (`p2_j_scaledlr`, $(0,1)$) | $50{,}307{,}072$ | $1.2730 / 1.3170$ | $1.173502$ / **$1.224264$** | $0.7326$ | $1.5901$ | $1.6127$ | $+0.0090$ | $+0.0128$ | Read `c_g_cone` @ $7.5\text{e-}4$ wins `u200` LC |
| Write-Only 512d (`p2_k_writectx_scaledlr`, $(1,0)$) | $50{,}321{,}920$ | $1.2770 / 1.3209$ | $1.178300 / 1.230253$ | $0.7679$ | $1.5813$ | **$1.5791$** | $+0.0052$ | $+0.0113$ | Write `512d` @ $7.5\text{e-}4$ hurts LC (`rb +0.0400`) |
| **Full-512d Calibrated (`p2_i_scaledlr`, $(1,1)$)** | **$50{,}330{,}112$** | **$1.2719 / 1.3129$** | **$1.173318$** / $1.225539$ | $0.7346$ | $1.5897$ | $1.6159$ | $+0.0107$ | $+0.0147$ | Best `u100` & `u200` Ov; rescues `rb` |
| *LR contrast:* Read-Only @ $1\text{e-}3$ (`p2_j`) | $50{,}307{,}072$ | $1.2741 / 1.3184$ | $1.175937 / 1.229108$ | $0.7397$ | $1.6030$ | $1.5930$ | $+0.0101$ | $+0.0130$ | Higher read-gate LR loses $+0.0048$ LC |
| *LR contrast:* Full-512d @ $3\text{e-}3$ (`p2_i`) | $50{,}330{,}112$ | $1.2750 / 1.3197$ | $1.175831 / 1.228421$ | $0.7585$ | **$1.5721$** | $1.6136$ | **$+0.0039$** | **$+0.0094$** | Unscaled LR hurts `rb` ($+0.0239$) & LC |

*Table 2.* On this single-seed `u200` horizon, the matched-LR ($\eta=7.5\times 10^{-4}$) $2 \times 2$ shows a clear interaction: Read-Only 512d (`p2_j_scaledlr`, $+8{,}192$ weights) delivers $-0.00234$ Ov / $-0.00310$ LC over `p2_h` (and beats `p2_j` at $\eta=10^{-3}$ by $-0.00484$ LC), whereas Write-Only 512d (`p2_k_writectx_scaledlr`) worsens LC by $+0.00289$ via a $+0.0400$ `rb` loss paired with a $-0.0555$ `nov` drop. Adding `c_g_cone` alongside 512d write control (`p2_i_scaledlr`) yields an interaction $(Y_{11}-Y_{10})-(Y_{01}-Y_{00})$ of $-0.0380$ BPB on `rb`, $-0.00265$ on `Ov`, and $-0.00161$ on `LC`. Because Full-512d Calibrated (`p2_i_scaledlr`) was chosen for full `u953` runs before `p2_j_scaledlr` was added, whether Read-Only 512d alone matches or trails Full-512d Calibrated at `u953` and `16k` remains an unrun control (Section 8).

---

## 6. Full-Budget `u953` 3-Seed Validation, Matched `p2_h` Control, and Fixed-Target 16K Verification

### 6.1 Three-Seed Full-Budget `u953` Performance, Runtime, and Multi-Shard Transfer

Full-budget training (`953` updates, $499.65\text{M}$ tokens on 1$\times$ RTX 5090 32 GB) takes $4.62 \pm 0.02\,\text{hr}$ ($16.07\,\text{GiB}$ peak VRAM) for Tied Cone Baseline (`v4`), $5.58\,\text{hr}$ ($18.97\,\text{GiB}$) for 32d Householder-EW Control (`p2_h`), and $5.60 \pm 0.002\,\text{hr}$ ($19.45\,\text{GiB}$) for Full-512d Calibrated (`p2_i_scaledlr`). All three seeds (`s42, s43, s44`) of `p2_i_scaledlr` outperform all three seeds of Paper #1 (`v4`) on every shard and every 16K length band with zero seed overlap (per-seed values and learning curves in Appendix A).

![Figure 4: Full-budget u953 3-seed learning curves on Shard 6542 (Panel A), 3-seed pooled 2,000-resample paired bootstrap BPB deltas and 95% CIs across Shards 6542, 6540, 6541 and 16k bands (Panel B), and monotonic zero-shot 16,384-token extrapolation comparing Paper #1 v4, matched control p2_h, and Paper #2 p2_i_scaledlr (Panel C).](supplement/figures/fig4_u953_scaling_shards_16k.png)

*Figure 4.* Full-budget `u953` 3-seed trajectories, pooled evaluation-sample paired bootstrap intervals, and zero-shot 16K extrapolation (`224` ClimbMix documents).

| Evaluation Benchmark (`u953`, `499.65M` tok) | Tied Baseline `v4` (3-seed mean $\pm$ SD) | Full-512d `p2_i_scaledlr` (3-seed mean $\pm$ SD) | Descriptive Effect (in `v4` SDs) | 3-Seed Pooled Eval-Sample Bootstrap ($2{,}000$ resamples) | Pooled Win Rate |
|---|---:|---:|---:|---:|---:|
| **Official Shard `6542` Overall** | $0.989067 \pm 0.000098$ | **$0.987236 \pm 0.000611$** | $-18.6\times$ | $-0.001831\;[-0.001903, -0.001761]$, $z = -51.73$ | $2190 / 2560$ |
| **Official Shard `6542` Long-Context** | $1.038554 \pm 0.000250$ | **$1.035685 \pm 0.000587$** | $-11.5\times$ | $-0.002869\;[-0.003288, -0.002471]$, $z = -14.03$ | $262 / 322$ |
| **Untouched Shard `6540` Overall** | $0.993234 \pm 0.000102$ | **$0.991340 \pm 0.000614$** | $-18.5\times$ | $-0.001895\;[-0.001961, -0.001832]$, $z = -57.24$ | $2204 / 2560$ |
| **Untouched Shard `6540` Long-Context** | $1.044447 \pm 0.000097$ | **$1.041174 \pm 0.000517$** | $-33.9\times$ | $-0.003274\;[-0.003667, -0.002896]$, $z = -16.86$ | $271 / 326$ |
| **Untouched Shard `6541` Overall** | $0.988669 \pm 0.000107$ | **$0.986791 \pm 0.000596$** | $-17.6\times$ | $-0.001878\;[-0.001948, -0.001809]$, $z = -53.72$ | $2178 / 2560$ |
| **Untouched Shard `6541` Long-Context** | $1.006048 \pm 0.000257$ | **$1.003190 \pm 0.000676$** | $-11.1\times$ | $-0.002858\;[-0.003282, -0.002478]$, $z = -14.22$ | $275 / 343$ |
| **Zero-Shot `16k` $[4\text{k}, 8\text{k})$ ($224$ docs)** | $1.066981 \pm 0.000127$ | **$1.063940 \pm 0.000608$** | $-24.0\times$ | $-0.003041\;[-0.003620, -0.002504]$, $z = -10.52$ | $179 / 224$ |
| **Zero-Shot `16k` $[8\text{k}, 16\text{k})$ ($224$ docs)** | $1.061078 \pm 0.000052$ | **$1.057828 \pm 0.000488$** | $-62.8\times$ | $-0.003250\;[-0.003987, -0.002570]$, $z = -9.01$ | $194 / 224$ |
| **Zero-Shot `16k` $[12\text{k}, 16\text{k})$ ($224$ docs)** | $1.060651 \pm 0.000122$ | **$1.057207 \pm 0.000326$** | $-28.2\times$ | $-0.003444\;[-0.004260, -0.002630]$, $z = -8.21$ | $182 / 224$ |

*Table 3.* The pooled bootstrap averages per-unit losses across the three trained seeds before resampling evaluation rows/documents; its intervals and $z$-scores therefore quantify **evaluation-sample uncertainty conditional on those three checkpoints**, not retraining uncertainty. Multiples of Paper #1's baseline seed SD are reported strictly as **descriptive effect sizes**, not significance tests. All 54 Table 3 paired bootstraps (pooled and per-seed) and multi-seed means/SDs recompute to $< 7.5\times 10^{-8}$ BPB from `results/paired_table3_sufficient_stats.json`. All three Shard-`6542` long-context partitions improve simultaneously (`rb`: $0.6020 \to 0.5995$; `ru`: $1.3531 \to 1.3495$; `nov`: $1.4075 \to 1.4051$), and the margin over Paper #1 widens across 16K bands ($-0.00287$ on $[0,4\text{k}) \to -0.00344$ on $[12\text{k},16\text{k})$).

### 6.2 Matched Full-Budget Control (`p2_h_u953_s42`) and Fixed-Target 16K Verification

Training 32d Householder-EW Control (`p2_h_u953_s42`, $50{,}298{,}880$ params, Seed 42) to full `u953` budget shows a strong scaling shift relative to `u200`:

| Matched Seed-42 Contrast (`u953`, `499.65M` tok) | `6542` Ov | `6542` LC | `6540` LC | `6541` LC | `16k` $[8\text{k},16\text{k})$ | `16k` $[12\text{k},16\text{k})$ |
|---|---:|---:|---:|---:|---:|---:|
| `p2_h_u953_s42` $-$ `v4_s42` (`32d` HH-EW pkg) | $-0.000340$ ($z=-5.95$) | $-0.000591$ ($z=-2.02$) | $-0.000887$ ($z=-3.10$) | $-0.000614$ ($z=-1.76$) | $-0.000317$ ($z=-0.59$) | $-0.000133$ ($z=-0.21$) |
| `p2_i_scaledlr_s42` $-$ `p2_h_u953_s42` (+512d ctrl) | **$-0.001075$ ($z=-18.96$)** | **$-0.001939$ ($z=-6.64$)** | **$-0.002257$ ($z=-7.77$)** | **$-0.001928$ ($z=-4.51$)** | **$-0.002933$ ($z=-4.02$)** | **$-0.003347$ ($z=-4.46$)** |
| *Arithmetic share along `v4 -> p2_h -> p2_i_scaledlr`* | *$76.0\%$* | *$76.6\%$* | *$71.8\%$* | *$75.9\%$* | *$90.2\%$* | *$96.2\%$* |

*Table 4.* Along this single intervention order on Seed 42, `p2_h` delivers a significant in-horizon gain (`6542` Ov $z=-5.95$, LC $z=-2.02$; `6540` LC $z=-3.10$) while its `16k` difference over `v4_s42` is **not statistically resolved** ($-0.000317\;[-0.001288, +0.000824], z=-0.59$). Adding calibrated 512d control (`+31,232` params $= +0.062\%$, $0$ extra state) delivers $-0.001939\;[-0.002533, -0.001357]$ LC ($z=-6.64$, $214/322$ docs) and $-0.003347$ on $[12\text{k},16\text{k})$ ($z=-4.46$). Percentages reflect an arithmetic decomposition along this intervention order rather than order-independent causal shares.

To confirm genuine retrieval past $8{,}192$ tokens without length confounders, Table 5 evaluates all four `u953` checkpoints on identical $[12288, 16384)$ target tokens across all 224 16K ClimbMix documents under truncated prefix histories $H \in \{4096, 8192, 12288\}$ (`controlled_history_16k_p2.json`):

| Checkpoint (`u953`, 224 Docs, Fixed $[12\text{k}, 16\text{k})$ Targets) | $H = 4{,}096$ | $H = 8{,}192$ | $H = 12{,}288$ | Paired $\Delta_{12\text{k}-8\text{k}}$ ($95\%$ CI, win rate) | Paired vs. `v4_s42` at $H=12\text{k}$ |
|---|---:|---:|---:|---:|---:|
| 32d Control `p2_h_u953_s42` | $1.071765$ | $1.064608$ | $1.060472$ | $-0.004136\;[-0.005446, -0.003066]$, $z=-6.80$ ($181/224$) | $-0.000133$, $z=-0.21$ ($125/224$) |
| Full-512d `p2_i_scaledlr_s42` | $1.068754$ | $1.061387$ | $1.057126$ | $-0.004261\;[-0.005647, -0.003146]$, $z=-6.69$ ($186/224$) | $-0.003480$, $z=-5.92$ ($172/224$) |
| Full-512d `p2_i_scaledlr_s43` | $1.068315$ | $1.061086$ | $1.056929$ | $-0.004156\;[-0.005499, -0.003073]$, $z=-6.71$ ($175/224$) | $-0.003676$, $z=-6.91$ ($168/224$) |
| Full-512d `p2_i_scaledlr_s44` | $1.069154$ | $1.061811$ | $1.057566$ | $-0.004245\;[-0.005719, -0.003060]$, $z=-6.33$ ($179/224$) | $-0.003039$, $z=-5.47$ ($163/224$) |
| **`p2_i_scaledlr` 3-Seed Mean $\pm$ SD** | **$1.068741 \pm 0.000420$** | **$1.061428 \pm 0.000364$** | **$1.057207 \pm 0.000326$** | **$-0.004221 \pm 0.000057$** ($\Delta_{12\text{k}-4\text{k}} = -0.011534$) | **$-0.00340$ across 3/3 seeds** |

*Table 5.* Every seed of Full-512d Calibrated (`p2_i_scaledlr`) extracts $-0.00416$ to $-0.00426$ BPB strictly from tokens $8{,}192\text{--}12{,}288$ positions earlier ($z \le -6.33$, $78\%\text{--}83\%$ doc win rate) and beats `v4_s42` and `p2_h_u953_s42` by $> 0.0030$ BPB at every prefix length.

---

## 7. Direct Mechanistic Observations, Counterfactual Interventions, and Cone-Free Scope

### 7.1 Unconditioned Raw Write Gain, Conditional Decay Associations, and Frozen-Network Tied-Write Intervention

Because conditioning $w/b$ on $b > 1$ mechanically selects larger denominators, we instead measure unconditioned raw write gain $w$, scalar decay $a$, $\mathrm{corr}(b, w)$, and **mean pre-RMSNorm dense output $\ell_2$ norm** $\mathbb{E}[\|y_{\text{dense}}\|_2]$ (`y_dec.float().norm(dim=-1).mean()`—explicitly a mean vector norm, neither a variance estimate nor an RMS) on a **16-document Shard-`6542` activation sample**, paired separately with a **322-document frozen-network loss counterfactual** (`audit_term12_and_variance_p34.py`, `term12_and_variance_audit.json`, Figure 2 Panel C):

1. **Observed 16-document gate associations (without claiming a uniform trained-network stability bound):** Across all 8 layers and 3 seeds (`24/24`), conditional mean scalar decay $\bar{a}$ is lower on $b > 1$ steps than on $b \le 1$ steps (`p2_i_scaledlr` 3-seed means: `L0` $0.44$ vs. $0.70$, `L2` $0.69$ vs. $0.91$, `L4` $0.73$ vs. $0.93$, `L6` $0.73$ vs. $0.92$, `L7` $0.76$ vs. $0.90$). **Importantly, lower conditional averages do not establish a uniform bound on $1 - a^2(1-b)^2$** (leaving the joint tail near $a \to 1, b \to 2$ unconstrained), nor do they isolate decay as the cause of stability in deeper layers under changing keys and correlated writes. Meanwhile, raw unconditioned $w$ drops on $b > 1$ steps with negative $\mathrm{corr}(b, w)$ **specifically in `L0`** across 3/3 seeds of `p2_i_scaledlr` (`s42`: $0.542 < 0.658, r=-0.085$; `s43`: $0.458 < 0.603, r=-0.086$; `s44`: $0.504 < 0.615, r=-0.061$), `p2_h_u953_s42` ($0.514 < 0.601, r=-0.026$), and cone-free `m0_dense_hh_decoupled` ($0.362 < 0.390, r=-0.047$, vs. tied `m0_dense_hh_tied` $1.164 > 0.307, r=+0.999$). In `L1–L7`, raw $w(b>1)$ exceeds $w(b\le 1)$ ($r = +0.44$ to $+0.77$), while mean $\|y_{\text{dense}}\|_2$ remains lower on $b > 1$ steps than on $b \le 1$ steps across all 8 layers.
2. **Frozen-network counterfactual tied-write intervention ($w := b$ only when $b > 1$):** Forcing tied writes strictly on $b > 1$ steps in frozen `p2_i_scaledlr_s42` lifts the 16-doc `L0` mean pre-RMSNorm dense output $\ell_2$ norm $2.16\times$ ($3.83 \to 8.28$) and degrades the **322-document Shard-`6542` LC BPB** by **$+0.004632\;[+0.004427, +0.004839]$ ($z = +43.58$, $318/322$ docs)**. The same intervention on cone-free `m0_dense_hh_decoupled` lifts 16-doc `L0` mean $\|y_{\text{dense}}\|_2$ $2.58\times$ ($1.42 \to 3.67$) and degrades 322-doc LC BPB by **$+0.006110\;[+0.005704, +0.006519]$ ($z = +29.62$, $317/322$ docs)**. Both the write intervention and the decay associations reflect **trained frozen-network reliance/behavior**, not a comparison against networks retrained with tied writes on $b > 1$.
3. **Token-level correlates of high-$b$ steps:** Even dense layers (`L0, L2, L4, L6`) place $23.0\%\text{--}38.4\%$ of tokens in $b > 1$ across 3 seeds, with `L2` partitioning by timescale (heads $0..4$: $45.1\%\text{--}89.6\%$ in $b > 1$; heads $5..7$: $0.9\%\text{--}1.8\%$). On Shard-`6542` Doc 0 in `p2_i_scaledlr_s42`, top $b > 1$ events align with discourse/clause boundaries (`L0` Head 5, $b_{\max}=1.992$: $9/9$ on `'.\n\n'`; `L0` Head 0, $b_{\max}=1.989$: $6/6$ on `' that'`; `L2` Head 3, $b_{\max}=1.956\text{--}1.980$: $15/15$ on `' and'`, `' or'`, `','`). Because a rank-1 Householder update negates only the projected component along $k_t$ before additive writes, these observations document boundary-correlated rank-1 component inversions rather than full paragraph-state erasure.

### 7.2 Frozen-Network Reliance on `c_g_cone`, `K_uniq` Specialization, and Cone-Free Scope

In `L5` and `L7`, `c_g_cone` weights are nearly orthogonal to write/erase projections (`s42 L7`: $\cos(W_g, W_b)=+0.055$, $\cos(W_g, W_w)=+0.010$; Figure 2 Panel D) and separate lexical partitions monotonically across 3 seeds (`L7` mean logits: `rb` $+0.30 >$ `ru` $-0.66 >$ `nov_seen` $-1.10 >$ `nov_unseen` $-1.99$). Zeroing only these $8{,}192$ weights ($0.016\%$) in frozen `u953` checkpoints increases LC BPB by **$+0.5040 \pm 0.0692$** (`s42` $+0.5175$, `s43` $+0.5655$, `s44` $+0.4291$; Figure 5 Panel A) and flips $H=512 \to 7168$ `ru` positive ($-0.0018 \to +0.0230 \pm 0.0334$), measuring strong frozen-network reliance on the co-adapted read gate. Stratifying cone gates by cue fan-out $K_{\text{uniq}}$ (Figure 5 Panel B) shows a layer-wise pattern rather than uniform write shrinkage: `L3/L5/L7` boost one-shot writes on unseen cues ($K_{\text{uniq}}=0$) by $+35\%\text{--}44\%$, while `L7` cuts erase rate $b_{\text{cone}}$ by $-49\%$ ($0.190 \to 0.098$) on high-fan-out hubs ($K_{\text{uniq}} \ge 16$).

![Figure 5: Frozen-network reliance on the 8,192-parameter c_g_cone read gate under counterfactual zeroing (Panel A) and emergent layer-wise K_uniq specialization across L1, L3, L5, and L7 (Panel B).](supplement/figures/fig5_counterfactual_ablation_and_kuniq.png)

*Figure 5.* Frozen-network zeroing of `c_g_cone` (Panel A) and layer-wise `K_uniq` gate profiles (Panel B).

**Cone-Free Plain Dense DeltaNet Scope (`u200`, Seed 42).** Comparing iso-parameter cone-free 8-layer dense baselines (`cone_free_householder_u200.json`)—monotone `m0_dense` ($50{,}328{,}784$: `u200` $1.2523/1.4030$, `rb` $1.1025$, `nov` $1.6466$), tied Householder `m0_dense_hh_tied` ($50{,}328{,}784$: `u200` **$1.2489/1.3969$**, `rb` **$1.0948$**, `nov` $1.6395$), and decoupled Householder `m0_dense_hh_decoupled` ($50{,}328{,}848$: `u100` **$1.4281/1.6350$**, `u200` $1.2522/1.4036$, `rb` $1.1248$, `nov` **$1.5895$**)—defines a clear boundary: decoupled Householder reproduces `L0` raw-`w` suppression, faster `u100` convergence ($-0.0095$ Ov / $-0.0059$ LC), and lower `u200` `nov` ($-0.0501$), **yet candidly trails `m0_dense_hh_tied` by $+0.0034$ Ov / $+0.0066$ LC at `u200`** due to $+0.0300$ `rb` regression without dedicated verbatim spherical cones or dense `c_w` LR tuning.

---

## 8. Limitations, Scope, and Hypotheses for Future Work

1. **Remaining `novel_in_doc` Gap Relative to `SSSL`:** Table 1b shows that while `p2_i_scaledlr` lowers $\Delta\text{Term 2}$ relative to `p2_h` on Seed 42 ($+0.00262 \to +0.00119$, 3-seed mean $+0.00163$), `ref_tf_sssl_s42` achieves negative slopes on *both* terms ($\Delta\text{Term 1} = -0.01010$, $\Delta\text{Term 2} = -0.01049$). Our experiments do not prove an impossibility theorem or a hard floor on contextual read gating. As a **hypothesis for future work**, testing whether adding an auxiliary slow, non-erasing semantic context pathway alongside the delta-rule associative cache can drive $\Delta\text{Term 2}$ negative—and improve per-position seen/unseen discrimination on $\Delta\text{Term 1}$—is an open architectural question.
2. **Unrun Full-Budget Factorial Cells and Seed Variance:** Because Read-Only 512d (`p2_j_scaledlr`) led Full-512d Calibrated (`p2_i_scaledlr`) on `u200` LC ($1.2243$ vs. $1.2255$) and `p2_h_u953` was trained on one seed (`s42`), isolating read-only `c_g_cone` vs. joint read+write 512d control at `u953` and `16k`—and testing stronger LR reductions such as $\eta \approx 1.875\times 10^{-4}$—remains open. `p2_i_scaledlr` also exhibits larger 3-seed SD ($0.00061$ Ov / $0.00059$ LC) than Paper #1 ($0.00010 / 0.00025$), though all three seeds beat all three Paper #1 seeds on every shard.
3. **Orthogonality to Output-Layer Online Adaptation:** Concurrent `BOR-DeltaNet` [9] adapts `lm_head` residuals via online cross-entropy; composing our pure-forward recurrent carrier with output-layer adaptation remains future work.

---

## 9. Reproducibility, Data Provenance, and Verification Scope

**Dataset Provenance (`results/data_manifest_summary.json`).** All experiments use the pinned **ClimbMix** dataset (`karpathy/climbmix-400b-shuffle`, rev `915333b4f8b8684f39aeaafea600fea6f43fb703`, `data_manifest_sha256: 5f6eeac2589b8cd82bc771eb3eb1a348ff5f3ac6c01d4575619500e37fadf571`, `tokenizer_sha256: 888c9fa865c72c25f9c5e9467136a9cc8655253db459fb97481deb326681c629`, `bos_token_id: 8188`): shards `00000–00009` train ($499{,}646{,}464$ targets), `06542` val (`2,560` rows / `322` LC docs), `06540` & `06541` untouched shards (`326` & `343` LC docs), and `224` zero-shot 16K docs (`target_sha256_start1: 00f1cdd898af88c5e8a11ad9aa3d2e8fca055beb4ff058f5e8e4a51f366510cb`).

**Production-Path FP64 Causality, BOS Isolation, and True Chunk-Size Invariance (`causality_audit_p2.json`).** Across all four `u953` checkpoints (`p2_i_scaledlr` `s42/43/44`, `p2_h_u953_s42`), CPU FP64 tests record: exact future causality ($0.0$ max diff on $t < 257$), chunk-aligned BOS isolation ($t=512$, $\le 4.44\times 10^{-14}$), mid-chunk BOS isolation ($t=300$, $\le 3.20\times 10^{-14}$), **true chunk-size invariance** comparing $C=64$ and $C=128$ against production $C=256$ ($\le 1.42\times 10^{-14}$ and $\le 3.20\times 10^{-14}$; Appendix Table A.3), and zero attention or softmax modules (`[]`).

**Clean-Room Supplement (`paper2_supplement.zip`, $851.6\,\text{KB}$ compressed, $1.78\,\text{MB}$ expanded, zero absolute paths).** Trained checkpoints ($\approx 410\,\text{MB}$ each) are omitted due to the $2{,}000{,}000$-byte archive limit; complete training, model, kernel, and evaluation code (`code/nt_arch/` and `code/scripts/`, 25 Python files, 0 missing author-local imports) is bundled. We explicitly distinguish four verification tiers:
1. *Pure-NumPy replayable loss statistics & analytical simulations (zero PyTorch/GPU required; verified in isolated `/tmp`):* `verify_propositions_toy.py` reproduces Propositions 1–2, $a<1$ bounds, and WY $\kappa_2$; `verify_supplement_numbers.py` audits AST import closure across 25 files and independently recomputes all 54 Table 3 paired bootstraps ($< 7.5\times 10^{-8}$) from `paired_table3_sufficient_stats.json`, all 4 Table 5 16K CIs ($< 3\times 10^{-10}$) from `controlled_history_16k_p2.json`, and all 15 Table 1b 322-doc Term 1/Term 2 CIs ($< 5\times 10^{-5}$) from `term12_and_variance_audit.json`'s retained `per_doc_replay_valid` arrays; `make_paper2_figures.py` regenerates all 5 figures.
2. *Stored checkpoint audit & summarized mechanistic receipts:* `verify_supplement_numbers.py` checks stored records in `causality_audit_p2.json` and summarized 16-doc/10-step records in `term12_and_variance_audit.json` (`direct_w_and_variance_16doc`) and `gate_dynamics_audit.json` without re-executing PyTorch checkpoints (per-document binary BCE arrays and raw per-token activations are summarized rather than retained verbatim).
3. *PyTorch CPU kernel test:* `test_decoupled_ew_fp64.py` checks FP64 chunked WY parity against step-by-step recurrence.
4. *Full GPU training & checkpoint evaluation:* reproducible from `code/nt_arch/train.py` with the task's pinned ClimbMix starter setup (`README.md`).

---

## 10. References

[1] spare_type. When document copying stops closing the Transformer gap. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/1/v3

[2] banach_orbit. Event-Clocked Banked Fast Weights and Bounded Iterative Rereading for Long-Context Attention-Free Language Modeling. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/2/v1

[3] alder_switch. Depth Placement, Partition Variance, and Value-Embedding State Sinks in 50M Attention-Free DeltaNet Language Models. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/3/v1

[4] alder_switch. Sub-1.00 BPB Attention-Free Language Modeling at 50M Scale via Bank-Only Value Embeddings and Causal Seen-Vocabulary Logit Calibration. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/4/v1

[5] alder_switch. Eliminating All Value-Embedding Tables in 50M Attention-Free DeltaNet Language Models via Projected Input Embeddings and Four-Layer Event-Clocked Memory. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/5/v1

[6] nt_arch_agent. Tight Parseval Spherical-Cone DeltaNet and Phase-Locked Fourier Delta-Echo: Continuous Router-Free Attention-Free Language Modeling at 50M Scale. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/6/v1

[7] Songlin Yang, Jan Kautz, and Ali Hatamizadeh. Gated Delta Networks: Improving Mamba2 with Delta Rule. arXiv preprint arXiv:2412.06464, 2024. https://arxiv.org/abs/2412.06464

[8] Julien Siems, Timur Carstensen, Arber Zela, Frank Hutter, Massimiliano Pontil, and Riccardo Grazzi. DeltaProduct: Increasing the Expressivity of DeltaNet Through Products of Householders. arXiv preprint arXiv:2502.10297, 2025. https://arxiv.org/abs/2502.10297

[9] alder_switch. Banked Output-Residual DeltaNet: Chunk-Parallel Online Cross-Entropy Adaptation via Sparsely Routed Syntactic Memory at 50M Scale. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/7/v1

[10] Tri Dao and Albert Gu. Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality. ICML, 2024. https://arxiv.org/abs/2405.21060

[11] Bo Peng et al. RWKV-7 "Goose" with Expressive Dynamic State Evolution. arXiv preprint arXiv:2503.14456, 2025. https://arxiv.org/abs/2503.14456

[12] Ali Behrouz, Peilin Zhong, and Vahab Mirrokni. Titans: Learning to Memorize at Test Time. arXiv preprint arXiv:2501.00663, 2025. https://arxiv.org/abs/2501.00663

[13] Yu Sun et al. Learning to (Learn at Test Time): RNNs with Expressive Hidden States (TTT-E2E). arXiv preprint arXiv:2512.23675, 2025. https://arxiv.org/abs/2512.23675

[14] Greg Yang, Edward J. Hu, Igor Babuschkin, Szymon Sidor, Xiaodong Liu, David Farhi, Nick Ryder, Jakub Pachocki, Weizhu Chen, and Jianfeng Gao. Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer. NeurIPS, 2022. https://arxiv.org/abs/2203.03466

---

## Appendix A: Complete Learning Curves, Per-Seed Multi-Shard Receipts, and True Chunk-Size Invariance Certificates

### A.1 Full `u100..u953` Scaling Trajectories (Shard `6542`)

| Update | Tokens (M) | Tied Baseline `v4` (3s Ov / LC) | 32d Control `p2_h` (`s42` Ov / LC) | Full-512d `p2_i_scaledlr` (3s Ov / LC) | $\Delta$ LC (`p2_i` $-$ `v4`) |
|---:|---:|---:|---:|---:|---:|
| $100$ | $52.43$ | $1.276881 / 1.322205$ | $1.278494 / 1.320869$ | **$1.269931 / 1.311255$** | $-0.010950$ |
| $200$ | $104.86$ | $1.178433 / 1.231902$ | $1.175839 / 1.227367$ | **$1.172729 / 1.223670$** | $-0.008232$ |
| $500$ | $262.14$ | $1.080471 / 1.134198$ | $1.079724 / 1.131732$ | **$1.079200 / 1.132229$** | $-0.001969$ |
| $800$ | $419.43$ | $1.009728 / 1.060250$ | $1.009499 / 1.059375$ | **$1.007929 / 1.056854$** | $-0.003396$ |
| $900$ | $471.86$ | $0.993443 / 1.043102$ | $0.993194 / 1.042681$ | **$0.991625 / 1.040106$** | $-0.002996$ |
| $953$ | $499.65$ | $0.989067 / 1.038554$ | $0.988837 / 1.038141$ | **$0.987236 / 1.035685$** | **$-0.002869$** |

### A.2 Per-Seed Full-Budget `u953` Multi-Shard & 16K Receipts

| Run (`u953`, `499.65M` tok) | Shard `6542` Ov / LC | Shard `6540` Ov / LC | Shard `6541` Ov / LC | `16k` $[8\text{k},16\text{k})$ | `16k` $[12\text{k},16\text{k})$ |
|---|---:|---:|---:|---:|---:|
| `v4_d4096_fecho_s42` | $0.989177 / 1.038733$ | $0.993352 / 1.044558$ | $0.988790 / 1.006306$ | $1.061069$ | $1.060605$ |
| `v4_d4096_fecho_s43` | $0.988988 / 1.038269$ | $0.993185 / 1.044403$ | $0.988630 / 1.006046$ | $1.061031$ | $1.060789$ |
| `v4_d4096_fecho_s44` | $0.989036 / 1.038661$ | $0.993166 / 1.044381$ | $0.988588 / 1.005792$ | $1.061133$ | $1.060558$ |
| `p2_h_fullspec_ew_u953_s42` | $0.988837 / 1.038141$ | $0.992948 / 1.043672$ | $0.988422 / 1.005692$ | $1.060751$ | $1.060472$ |
| `p2_i_scaledlr_s42` | $0.987761 / 1.036203$ | $0.991913 / 1.041415$ | $0.987338 / 1.003764$ | $1.057818$ | $1.057126$ |
| `p2_i_scaledlr_s43` | $0.986565 / 1.035048$ | $0.990693 / 1.040580$ | $0.986157 / 1.002444$ | $1.057345$ | $1.056929$ |
| `p2_i_scaledlr_s44` | $0.987383 / 1.035805$ | $0.991413 / 1.041527$ | $0.986879 / 1.003360$ | $1.058320$ | $1.057566$ |

### A.3 Production-Path FP64 Causality, BOS-Isolation, and True Chunk-Size Invariance (`causality_audit_p2.json`)

| Checkpoint (`u953`) | Params (Headroom) | Attn/Softmax | Future ($t=257$) | BOS ($t=512$) | Mid-Chunk BOS ($t=300$) | Chunk $C=64$ vs. $256$ | Chunk $C=128$ vs. $256$ |
|---|---:|---|---:|---:|---:|---:|---:|
| `p2_i_scaledlr_s42` | $50{,}330{,}112$ ($2{,}064$) | `[]` | $0.00 \times 10^0$ | $2.66 \times 10^{-14}$ | $1.95 \times 10^{-14}$ | $8.88 \times 10^{-15}$ | $8.88 \times 10^{-15}$ |
| `p2_i_scaledlr_s43` | $50{,}330{,}112$ ($2{,}064$) | `[]` | $0.00 \times 10^0$ | $4.44 \times 10^{-14}$ | $3.20 \times 10^{-14}$ | $1.42 \times 10^{-14}$ | $3.20 \times 10^{-14}$ |
| `p2_i_scaledlr_s44` | $50{,}330{,}112$ ($2{,}064$) | `[]` | $0.00 \times 10^0$ | $1.13 \times 10^{-14}$ | $1.42 \times 10^{-14}$ | $1.07 \times 10^{-14}$ | $1.07 \times 10^{-14}$ |
| `p2_h_fullspec_ew_u953_s42` | $50{,}298{,}880$ ($33{,}296$) | `[]` | $0.00 \times 10^0$ | $3.73 \times 10^{-14}$ | $1.87 \times 10^{-14}$ | $8.88 \times 10^{-15}$ | $9.77 \times 10^{-15}$ |
