# Shared-Sensor Dual Input–Output Memory and Output-Table Scaling Obstructions in Hybrid CPU/GPU Language Models

## 1. Introduction

Pairing a compact GPU Transformer backbone ($26.7\mathrm{M}$ active parameters) with a large ($10\mathrm{B}$--$40\mathrm{B}+$) host-RAM lookup table trained via sparse CPU updates improves language modeling at constant GPU memory [1, 2]. On the $3.15\mathrm{B}$-token ($6{,}000$-update) ClimbMix benchmark, however, the starter-kit additive contextual table baseline (Chorus 2 `n5_8h`, combining orders $2$--$5$ surface tables with a 2D product-grid contextual bank) exhibits diminishing returns by $20\mathrm{B}$ stored parameters: doubling from $10\mathrm{B}$ ($0.874909$ BPB) to $20\mathrm{B}$ ($0.869849$ BPB) gains $+5.060\;\mathrm{mBPB}$, and doubling again to $40\mathrm{B}$ ($0.866991$ BPB) gains only $+2.858\;\mathrm{mBPB}$.

In prior work [3], we showed that reallocating $302\mathrm{M}$ parameters from CPU surface rows into count-scaled nested **linear** pre-logit token operators reaches $0.861083$ BPB (`s1337`; $0.860559$ two-seed mean). Linear token operators nevertheless face an intrinsic rank cap at $V d^2 = 2.15\mathrm{B}$ ($V = 8{,}192$, $d = 512$), operate solely at the input-anchor site, and leave candidate scoring to the tied unembedding matrix.

This paper investigates how to divide a fixed hybrid CPU/GPU memory budget across input-anchor and output-candidate sites while explicitly auditing parameter buckets, logical forward MACs, overlap stratification, untouched confirmation, and flat-VRAM offloading obstructions. We make **three scoped contributions** (framed explicitly as hybrid CPU/GPU allocation findings rather than a constant-VRAM $40\mathrm{B}+$ CPU-only solution):

1. **Shared-Sensor Dual Input–Output Memory:** Beyond our prior count-scaled linear pre-logit allocation [3], we introduce (i) an overcomplete count-scaled $\mathrm{ReLU}^2$ input exit bank (`LEB-W`) using a shared GPU sensor matrix $P$ and token-private linear readouts $B_{x_t}$, breaking the $V d^2$ linear rank cap by $-5.44 / -5.51\;\mathrm{mBPB}$ across two seeds at $700$ updates and $-5.55\;\mathrm{mBPB}$ at $1{,}500$ updates; and (ii) a shared-sensor bilinear candidate output head (`OutMetric`) nested over untied candidate-affine biases, which outperforms equal-byte private-factor bilinear scoring (`OutQuad`) by $-4.63\;\mathrm{mBPB}$ across two seeds at $20\mathrm{B}$ and is compared with our adaptation of a published pointer-style reranker [11] on a fresh untouched cohort (Section 6). Dividing memory across both sites composes nearly additively ($\rho = 0.923$ at $2.4\mathrm{B}$) and grows $1.68\times$ from $700$ to $1{,}500$ updates.
2. **Full-Horizon $10\mathrm{B} \to 20\mathrm{B}$ Evaluation, Logical Forward-MAC Fairness, and Untouched Confirmation:** Using bit-exact CPU Adam offloading ($0.0$ loss difference, $-9.4$ to $-10.1\;\mathrm{GB}$ reserved VRAM), our $20\mathrm{B}$ hybrid dual head reaches $0.836472$ BPB across two seeds ($0.089\;\mathrm{mBPB}$ range; training-disjoint tail $0.861272$ BPB), outperforming the starter-kit additive $20\mathrm{B}$ baseline by $-33.38\;\mathrm{mBPB}$, our prior linear operator baseline by $-24.09\;\mathrm{mBPB}$ ($0.993$ clean-to-overlap ratio on zero-16-gram-overlap rows), and the $40\mathrm{B}$ CPU-RAM affine-operator model of [2] by $-7.46\;\mathrm{mBPB}$. On a $2.17\times$ wider-FFN $57.1\mathrm{M}$ backbone at matched logical forward MACs/token, the dual head beats wider FFN alone by $+14.022 / +14.005\;\mathrm{mBPB}$ ($79.5\%$ transfer from $26.7\mathrm{M}$). A frozen confirmation suite on an untouched token cohort (`untouched_3200m`, Section 6) tests the input nonlinearity advantage, isolates shared-sensor linear-in-table output scoring from centering/normalization/affine additions, and compares it with the published reranker partition [11].
3. **Scoped Obstructions to Flat-VRAM Output Tables and Input Sparsification:** We evaluate zero-GPU-VRAM CPU-RAM discrete output tables (static Count-Sketch `SLTM` and context-routed `CR-OutMem`), pre-projection `tanh` cone stripping, and within-prefix `top-32` input sparsification (Appendices B--C), mapping the empirical boundary between our hybrid GPU/CPU dual head and constant-VRAM $40\mathrm{B}+$ scaling.

---

## 2. Experimental Protocol and Resource Accounting

### 2.1 Benchmark, Naming, and Evaluation Cohorts
All models train on the ClimbMix corpus ($8{,}192$-token BPE, context length $1{,}024$, microbatch $32$, $524{,}288$ tokens/update) using a $9$-layer $d = 512$ Nanochat backbone ($8$ query heads, $4$ KV heads, sliding-window causal attention, tied embeddings, logit softcap), Muon + AdamW backbone optimization ($\text{muon\_weight\_decay} = 0.2$, $\text{global\_lr\_scale} = 0.35$, $20\%$ linear warmdown), and CPU-RAM lazy-decay Ember ($\text{table\_lr} = 0.2$, $\text{bank\_lr} = 0.28$) for the host `n5_8h` surface and product-grid tables.

To avoid naming ambiguity with prior rStation publications, we refer throughout to:
- **Starter-kit additive Chorus 2 (`n5_8h`):** the $100\%$ CPU-RAM additive contextual baseline ($0.869849$ BPB at $20\mathrm{B}$, $0.866991$ at $40\mathrm{B}$ [1]).
- **CPU-RAM affine-operator Chorus ([2]):** the two-table CPU-RAM affine-operator architecture published in `ngram_embeddings_28` (titled *Chorus 2* in its manuscript and informally called Chorus 3 in community discussion; $0.848760$ BPB at $20\mathrm{B}$, $0.843934$ at $40\mathrm{B}$).

We report three $20{,}480$-row ($20{,}971{,}520$-target) evaluation cohorts:
1. **Standard validation (`validation.uint16.bin`):** $84{,}669{,}144$ decoded UTF-8 bytes.
2. **Training-disjoint tail (`heldout_tail`):** $20{,}480$ rows from `train_fresh.uint16.bin` starting at zero-based token offset $3{,}676{,}178{,}517$ ($83{,}959{,}458$ bytes), strictly disjoint from the $3{,}145{,}728{,}000$-token $6{,}000$-update training prefix. Because this offset was previously consulted during earlier $500$-update $2.4\mathrm{B}$ development [3], we classify it strictly as *training-disjoint* rather than untouched.
3. **Fresh untouched confirmation cohort (`untouched_3200m`, Section 6):** $20{,}480$ rows from `train_fresh.uint16.bin` starting at token offset $3{,}200{,}000{,}000$ ($84{,}572{,}627$ bytes), strictly disjoint from both the $3.15\mathrm{B}$-token training prefix and `heldout_tail`, and never inspected prior to freezing the Section 6 confirmation suite.

Paired $95\%$ confidence intervals use $2{,}000$-resample bootstraps over mapped $1{,}024$-token half-rows ($20{,}480$) and grouped $2{,}048$-token packed rows ($10{,}240$ adjacent pairs). Grouping adjacent halves eliminates within-packed-row splitting dependence, though cross-row document or boilerplate dependence can still exist; likewise, evaluation-row bootstrap intervals quantify evaluation-window uncertainty rather than training-seed variance for single-seed runs. Overlap audits (`clean_rows_c16`) partition packed rows by whether any exact $16$-gram context match occurs anywhere in the $3.15\mathrm{B}$-token training prefix.

### 2.2 Four-Bucket Parameter and Logical Forward-MAC Audit
Because the trainer's `ExitOperator.table_parameters()` (`c2/k1_a44/chorus/exit_operator.py:603`) includes the shared input sensor matrix $P \in \mathbb{R}^{k_{\max} \times d}$, its default `W_active_gpu_params` field excludes $P$. We therefore audit every model on `meta` (`analysis/compute_flops_accounting.py`, zero discrepancy) into four disjoint buckets ($W_{\text{backbone}}$, $W_{\text{shared\_sensors}}$, $T_{\text{gpu\_tables}}$, $T_{\text{cpu\_tables}}$) alongside exact logical forward MACs/token weighted by exact training-prefix unigram frequencies (accounting for `LEB-W` slicing $P_{[:k_w]}$ per rank band, `exit_operator.py:661`):

| Method (Config ID in App. A) | $W_{\text{backbone}}$ | $W_{\text{shared\_sensors}}$ | $W_{\text{shared\_total}}$ | $T_{\text{gpu\_tables}}$ | $T_{\text{cpu\_tables}}$ | Forward MACs/tok |
|---|---:|---:|---:|---:|---:|---:|
| Plain $26.7\mathrm{M}$ (`P0_700`) | $26{,}738{,}706$ | $0$ | $26{,}738{,}706$ | $0$ | $0$ | $30.677\mathrm{M}$ |
| Starter Additive $20\mathrm{B}$ (`20B_N1200`) | $26{,}241{,}471$ | $0$ | $26{,}241{,}471$ | $0$ | $20{,}000{,}000{,}000$ | $32.536\mathrm{M}$ |
| Linear Exit $302\mathrm{M}$ (`F20` [3]) | $26{,}241{,}471$ | $524{,}288$ | $26{,}765{,}759$ | $301{,}984{,}512$ | $19{,}698{,}015{,}488$ | $33.088\mathrm{M}$ |
| Count-Scaled Linear $1.21\mathrm{B}$ (`20B_V1200`) | $26{,}241{,}471$ | $524{,}288$ | $26{,}765{,}759$ | $1{,}207{,}949{,}312$ | $18{,}792{,}050{,}688$ | $33.266\mathrm{M}$ |
| Nonlinear Input Bank $1.21\mathrm{B}$ (`20B_LEB1200`) | $26{,}241{,}471$ | $2{,}097{,}152$ | $28{,}338{,}623$ | $1{,}207{,}959{,}552$ | $18{,}789{,}943{,}296$ | $34.000\mathrm{M}$ |
| Input + Private-Factor Output (`20B_LEB906_O1`) | $26{,}241{,}471$ | $2{,}097{,}153$ | $28{,}338{,}624$ | $1{,}207{,}959{,}552$ | $18{,}789{,}943{,}296$ | $36.108\mathrm{M}$ |
| Input + Shared-Sensor Output (`20B_LEB906_O1met190`) | $26{,}044{,}863$ | $2{,}291{,}713$ | $28{,}336{,}576$ | $1{,}205{,}903{,}360$ | $18{,}791{,}999{,}488$ | $36.090\mathrm{M}$ |
| **Hybrid Dual Head $20\mathrm{B}$ (`A47`)** | $25{,}962{,}943$ | $4{,}472{,}833$ | **$30{,}435{,}776$** | $2{,}422{,}218{,}752$ | $17{,}573{,}586{,}944$ | **$39.731\mathrm{M}$** |
| Hybrid Dual Head $10\mathrm{B}$ (`A47b`) | $26{,}044{,}543$ | $2{,}291{,}713$ | $28{,}336{,}256$ | $1{,}205{,}903{,}360$ | $8{,}791{,}999{,}488$ | $36.090\mathrm{M}$ |
| Starter Additive $2.4\mathrm{B}$ (`E0`) | $26{,}765{,}119$ | $0$ | $26{,}765{,}119$ | $0$ | $2{,}400{,}000{,}000$ | $33.060\mathrm{M}$ |
| Shared-Sensor Output $2.4\mathrm{B}$ (`E_O1met190_k32_k1`) | $26{,}568{,}511$ | $194{,}561$ | $26{,}763{,}072$ | $299{,}933{,}696$ | $2{,}100{,}066{,}304$ | $34.230\mathrm{M}$ |
| Plain $53.7\mathrm{M}$ wider FFN ($4{,}608 \times 9$) | $53{,}739{,}538$ | $0$ | $53{,}739{,}538$ | $0$ | $0$ | $57.678\mathrm{M}$ |

In the $20\mathrm{B}$ hybrid dual head (`A47`), the $+7.196\mathrm{M}$ extra logical forward MACs/token ($+22.12\%$ vs. starter additive $20\mathrm{B}$) decompose into $1.214\mathrm{M}$ (input sensors $P$) $+ 1.214\mathrm{M}$ (input readouts $B$) $+ 0.311\mathrm{M}$ (output projections and affine) $+ 4.735\mathrm{M}$ ($64 \times 272^2$ candidate bilinear) minus $0.279\mathrm{M}$ (compensated MLP width). Section 5 directly evaluates logical-forward-MAC-matched wider FFN against the dual head on a $57.1\mathrm{M}$ backbone.

---

## 3. Method: Shared-Sensor Input and Output Memory

### 3.1 Count-Scaled Nonlinear Input Bank (`LEB-W`)
At the pre-logit residual site (`c2/k1_a44/chorus/exit_operator.py:647`--`668`), let $h_t \in \mathbb{R}^d$ ($d = 512$) denote the final Transformer block output prior to final RMSNorm and $x_t \in \{0, \dots, V-1\}$ the current input token. `LEB-W` normalizes $h_t$, subtracts an exponential moving average mean $\mu_{\text{in}}$ ($\text{center\_momentum} = 0.99$, updated during training and frozen during evaluation), and applies a shared overcomplete $\mathrm{ReLU}^2$ basis with token-private linear readouts:
$$
u_t = \operatorname{RMSNorm}(h_t) - \mu_{\text{in}}, \qquad \phi_t = \operatorname{ReLU}\!\left(P_{[:k_{x_t}]} u_t\right)^2 \in \mathbb{R}^{k_{x_t}}, \qquad \Delta h_t = B_{x_t}^\top \phi_t \in \mathbb{R}^d.
$$
Here $P \in \mathbb{R}^{k_{\max} \times d}$ ($k_{\max} \in \{4{,}096, 8{,}192\}$) is a shared sensor matrix trained with AdamW alongside the zero-initialized token-private BF16 readout bank $B_{x_t} \in \mathbb{R}^{k_{x_t} \times d}$. Per-token widths follow square-root training-unigram scaling $k_w = \operatorname{clip}(\operatorname{round}_{32}(c \sqrt{\operatorname{count}(w)}), 32, k_{\max})$ packed into contiguous rank bands. Because $\phi_t$ is nonlinear and overcomplete ($k_w > d$), `LEB-W` surpasses the $V d^2 = 2.15\mathrm{B}$ linear rank ceiling while remaining linear in the stored readout $B_{x_t}$.

### 3.2 Shared-Sensor Candidate Output Head (`OutMetric`)
At the output site (`c2/k1_a44/chorus/chorus2.py`, `c2/k1_a44/chorus/out_mech.py:37`--`77`, `101`--`136`), the output head reads the **normalized post-exit residual** $x_t = \operatorname{RMSNorm}(h_t + \Delta h_t)$ rather than the pre-exit input state $u_t$. Given base logits $\ell^{\text{base}}_t = W_U x_t$, let $K_t \subset \{0, \dots, V-1\}$ ($|K_t| = k$, $k \in \{32, 64\}$) be the top-$k$ base-logit candidate set selected identically at train and test time (`out_force_train = false`, preventing label-leakage collapse).

`OutMetric` maintains its own FP32 moving mean $\mu_{\text{out}} \in \mathbb{R}^d$ ($\text{center\_momentum} = 0.99$, updated only during training, `out_mech.py:128`--`131`), projects the centered post-exit state through two shared Xavier-uniform-initialized sensor matrices $P_1, P_2 \in \mathbb{R}^{m \times d}$ (optimized with Muon), and **separately RMS-normalizes both projected sensor vectors in FP32** (`out_mech.py:132`--`134`):
$$
z_1 = \operatorname{RMSNorm}\!\left(P_1 (x_t - \mu_{\text{out}})\right) \in \mathbb{R}^m, \qquad z_2 = \operatorname{RMSNorm}\!\left(P_2 (x_t - \mu_{\text{out}})\right) \in \mathbb{R}^m.
$$
For each candidate $v \in K_t$, the head adds a scaled bilinear interaction in $(z_1, z_2)$ plus an uncentered candidate-affine residual before logit softcapping (`out_mech.py:45, 62`--`63, 71, 135`--`136`):
$$
\Delta \ell_{t, v} = \gamma \left( \frac{z_1^\top M_v z_2}{m} + \frac{1}{\sqrt{d}}\, a_v^\top x_t + b_v \right), \qquad v \in K_t,
$$
where $M_v \in \mathbb{R}^{m \times m}$ and $a_v \in \mathbb{R}^d$ are zero-initialized GPU BF16 tables, $b_v \in \mathbb{R}$ is a zero-initialized FP32 bias, and $\gamma$ is an FP32 scalar initialized to $1.0$ (tables trained with AdamW, $\text{lr} = 3 \times 10^{-3}$; `P_1, P_2` with Muon; `gamma` with AdamW).

**Exact functional distinction:** Because $z_1$ and $z_2$ carry projection-dependent RMSNorm denominators, the full `OutMetric` forward pass is *not* a pure quadratic form in $x_t$—those denominators cannot be absorbed into a fixed matrix $M_v$. Crucially, $\Delta \ell_{t, v}$ remains **linear in the stored matrix $M_v$** and pools sensor gradients across all candidates through shared $P_1, P_2$. To separate the shared-sensor linear-in-table parameterization from the centering, per-sensor RMSNorm, and affine components (all absent in the private-factor `OutQuad` comparator, which computes $Q_v^\top x_t \cdot R_v^\top x_t / \sqrt{q}$), Section 6 evaluates an **isolated one-factor control (`OutMetric_Iso`)** with `out_metric_center = false`, `out_metric_norm_sensors = false`, and `out_metric_include_affine = false` (`c2/k1_a52/chorus/out_mech.py:146`--`169`).

### 3.3 Bit-Exact CPU Optimizer Offloading (`exit_adam_cpu_offload`)
To train a $2.42\mathrm{B}$ GPU-resident dual head ($1.812\mathrm{B}$ input plus $610.3\mathrm{M}$ output) within a $32\;\mathrm{GiB}$ GPU, `ExitMuonAdamW._step_cpu_offload()` (`exit_operator.py:746`) keeps FP32 Adam moments $(m, v)$ in pinned host RAM and streams $16.78\mathrm{M}$-element chunks to update GPU BF16 parameters. On a 2-step CUDA parity check (`c2/k1_cpuadam/tests/gpu_check_cpu_adam.py`), offloading achieves exact $[0.0, 0.0]$ loss parity while cutting peak reserved VRAM by $9.40$--$10.13\;\mathrm{GB}$ ($30.83 \to 20.71\;\mathrm{GB}$, Figure 1B). BF16 weights and gradients remain GPU-resident ($22.75 / 29.91\;\mathrm{GB}$ alloc/reserved in the $20\mathrm{B}$ flagship).

---

## 4. Controlled Ablations and Full-Horizon $10\mathrm{B} \to 20\mathrm{B}$ Scaling

### 4.1 Equal-$20\mathrm{B}$ Architectural Ablation Ladder ($700\mathrm{u}$--$1{,}500\mathrm{u}$)
Every run in Table 2 holds total stored table parameters fixed at $T_{\text{stored}} = 20{,}000{,}000{,}000$ on $20{,}480$-row validation (Appendix A maps descriptive names to exact run identifiers):

| Method ($20\mathrm{B}$, $700\mathrm{u}$) | Val BPB (`s1337`) | Val BPB (`s2027`) | $\Delta\;\mathrm{mBPB}$ vs. Starter (`s1337`) | $\mathrm{s/upd}$ | VRAM alloc/res (GB) |
|---|---:|---:|---:|---:|---:|
| Starter Additive $20\mathrm{B}$ (no exit) | $0.999229$ | $0.999950$ | $+0.000$ | $6.06$ | $8.96 / 9.34$ |
| Shared-Readout Nonlinear Exit (equal exit MACs) | $0.996401$ | $0.996604$ | $-2.829$ (`s2027`: $-3.346$) | $7.86$ | $9.96 / 10.63$ |
| Uniform Linear Exit ($r = 384$) | $0.988681$ | --- | $-10.548$ | $6.27$ | $25.29 / 26.58$ |
| Count-Scaled Linear Exit ($1.21\mathrm{B}$) | $0.987709$ | $0.988707$ | $-11.521$ (`s2027`: $-11.243$) | $6.48$ | $25.31 / 26.64$ |
| Uniform-Width Nonlinear Bank ($k = 288$) | $0.987140$ | --- | $-12.089$ | $8.35$ | $25.34 / 26.27$ |
| Compute-Matched Linear Input Bank | $0.986704$ | --- | $-12.526$ | $7.08$ | $25.57 / 26.67$ |
| **Count-Scaled Nonlinear Input Bank (`LEB-W` $1.21\mathrm{B}$)** | **$0.982273$** | **$0.983201$** | **$-16.956$** (`s2027`: $-16.748$) | $7.73$ | $25.88 / 27.31$ |
| Input Bank Only ($906\mathrm{M}$) | $0.983671$ | --- | $-15.558$ | $6.73$ | $21.55 / 22.97$ |
| Input $906\mathrm{M}$ + Untied Candidate Affine ($4.2\mathrm{M}$) | $0.982883$ | --- | $-16.347$ | $7.56$ | $23.03 / 25.68$ |
| Input $906\mathrm{M}$ + Private-Factor Output (`OutQuad` $302\mathrm{M}$) | $0.977880$ | $0.978297$ | $-21.350$ (`s2027`: $-21.653$) | $7.56$ | $27.21 / 30.09$ |
| **Input $906\mathrm{M}$ + Shared-Sensor Output (`OutMetric` $300\mathrm{M}$)** | **$0.973364$** | **$0.973549$** | **$-25.865$** (`s2027`: $-26.401$) | $6.95$ | $17.12 / 20.71$ (offload) |
| **Proportional Dual Head ($2.43\mathrm{B}$)** | **$0.970876$** | --- | **$-28.353$** | $8.89$ | $22.74 / 29.88$ (offload) |

![Architectural ablation ladder at 20B and 700 updates showing private memory utility, nonlinear overcompleteness, shared-sensor OutMetric gain, and CPU Adam VRAM savings.](supplement/fig1.png)

**Figure 1.** *(A)* Equal-$20\mathrm{B}$ ablation ladder at $700$ updates (`s1337` bars, `s2027` diamonds). *(B)* Peak reserved GPU VRAM versus median step time illustrating the $-10.13\;\mathrm{GB}$ reduction from bit-exact CPU Adam offloading.

Three empirical patterns stand out as package comparisons under this recipe:
- **Private readouts vs. shared exit compute:** Replacing token-private readouts with one shared readout at equal exit MACs captures $16.7\%$ (`s1337`) and $20.0\%$ (`s2027`) of the full nonlinear bank's gain over the starter baseline (mean $18.3\%$); the remaining $81.7\%$ reflects the combined effect of token-private readouts, parameterization, and fixed-budget reallocation rather than a unique independent causal share.
- **Overcomplete nonlinearity persists across horizon:** Count-scaled `LEB-W` beats equal-byte count-scaled linear operators by $-5.436 / -5.506\;\mathrm{mBPB}$ across two seeds at $700$ updates, beats compute-matched linear bases by $-4.431\;\mathrm{mBPB}$, beats uniform width by $-4.867\;\mathrm{mBPB}$, and retains **$-5.549\;\mathrm{mBPB}$** at $1{,}500$ updates ($0.921672$ vs. $0.927221$). Auditing the $1{,}500$-update checkpoints shows that $95.76\%$ ($-5.314\;\mathrm{mBPB}$) of this margin arises on the $644$ overcomplete anchors ($k_w > 512$, $82.36\%$ on the $151$ anchors in $1{,}025$--$4{,}096$), where linear operators hit the $d^2 = 512^2$ rank cap.
- **Input–output additivity, horizon growth, and package comparisons:** At $2.4\mathrm{B}$ / $500\mathrm{u}$ (starter $1.045340$), splitting $302\mathrm{M}$ evenly across input ($1.039114$, $-6.226\;\mathrm{mBPB}$) and output ($1.036907$, $-8.433\;\mathrm{mBPB}$) reaches $1.031810$ ($-13.530\;\mathrm{mBPB}$, retention $\rho = 0.923$; replicated on `s2027` at $1.032587$). At $20\mathrm{B}$, moving $302\mathrm{M}$ from input into `OutQuad` yields $-4.393 / -4.904\;\mathrm{mBPB}$ across two seeds at $700\mathrm{u}$ and **grows $1.682\times$ to $-7.389\;\mathrm{mBPB}$** at $1{,}500\mathrm{u}$ ($0.914283$ vs. $0.921672$). Untied candidate-affine biases ($4.20\mathrm{M}$) recover $13.6\%$ ($-0.789\;\mathrm{mBPB}$) of `OutQuad`'s $-5.792\;\mathrm{mBPB}$ margin over input-only $906\mathrm{M}$. Replacing private-factor `OutQuad` with the full `OutMetric` package ($m = 190$, $300\mathrm{M}$) gains **$-4.515 / -4.748\;\mathrm{mBPB}$** (two-seed mean $-4.632\;\mathrm{mBPB}$) at faster step time ($6.95$ vs. $7.56\;\mathrm{s/upd}$), concentrating on rare-to-mid content words ($10^2$--$10^5$, Figure 2). Section 6 isolates how much of that `OutMetric` margin comes from shared linear-in-table parameterization versus centering, per-sensor RMSNorm, and affine additions.

![Nine-cell input versus output gain footprints and aligned target-frequency decade curves for OutMetric against OutQuad, OutAffine, and pre-tanh.](supplement/fig2.png)

**Figure 2.** *(A)* Nine-cell trigram-count $\times$ anchor-tercile attribution at $20\mathrm{B}$ / $700\mathrm{u}$ showing complementary $9/9$-negative coverage across input and output sites. *(B)* Aligned target-frequency decade profiles ($2{,}000$-resample $95\%$ evaluation-row bootstrap intervals).

### 4.2 Full-Horizon $6{,}000$-Update ($3.15\mathrm{B}$-Token) Results and $10\mathrm{B} \to 20\mathrm{B}$ Scaling
At $700\mathrm{u}$, holding a fixed $1.21\mathrm{B}$ dual head from $10\mathrm{B} \to 20\mathrm{B}$ yields $+3.093\;\mathrm{mBPB}$ ($0.976458 \to 0.973364$, vs. starter $+2.107\;\mathrm{mBPB}$), whereas scaling the dual head proportionally ($1.21\mathrm{B} \to 2.43\mathrm{B}$) yields $+5.581\;\mathrm{mBPB}$ (Figure 4A), with $2.488\;\mathrm{mBPB}$ ($71.6\%$ of the excess slope) coming from doubling the GPU-resident head. We therefore evaluate matched proportional hybrid models at full $6{,}000$-update length ($12.1\%$ GPU head at both scales):

- **Two-seed $20\mathrm{B}$ flagship (`A47`):** `s1337` $= 0.836516$ BPB, `s2027` $= 0.836427$ BPB, **two-seed mean $= 0.836472$ BPB (range $0.089\;\mathrm{mBPB}$)** at $8.956 / 9.021\;\mathrm{s/upd}$, $22.751 / 29.905\;\mathrm{GB}$ VRAM, $119.01\;\mathrm{GB}$ RSS, $W_{\text{shared\_total}} = 30.44\mathrm{M}$, and $39.731\mathrm{M}$ logical forward MACs/token. On training-disjoint `heldout_tail`: `s1337` $= 0.861364$ BPB, `s2027` $= 0.861179$ BPB, **two-seed mean $= 0.861272$ BPB** (`s2027` $-$ `s1337` $= -0.185\;\mathrm{mBPB}$ $[-0.288, -0.076]$).
- **Controlled $6{,}000\mathrm{u}$ comparisons (validation, two-seed mean):** **$-33.377\;\mathrm{mBPB}$** vs. starter-kit additive $20\mathrm{B}$ ($0.869849$); **$-24.088\;\mathrm{mBPB}$** vs. two-seed linear operator baseline `F20` ($0.860559$ [3]; same-seed `s1337`: $-24.567$ $[-24.704, -24.432]$, $99.37\%$ row wins; `s2027`: $-23.608$ $[-23.739, -23.481]$, $99.28\%$ row wins; $9/9$ cells negative on both seeds; monotonic growth from $-19.51$ at $500\mathrm{u}$ to $-24.57\;\mathrm{mBPB}$ at $6{,}000\mathrm{u}$, Figure 4B); **$-12.288\;\mathrm{mBPB}$** vs. the $20\mathrm{B}$ CPU-RAM affine-operator model of [2] ($0.848760$); and **$-7.462\;\mathrm{mBPB}$** vs. its $40\mathrm{B}$ point ($0.843934$). Full-length `F20` has no retained checkpoint for `heldout_tail` re-evaluation.
- **Single-seed matched $10\mathrm{B}$ scaling (`A47b`, `s1337`):** Reaching **$0.843663$ BPB** on validation and **$0.868769$ BPB** on `heldout_tail` ($7.367\;\mathrm{s/upd}$, $17.152 / 20.756\;\mathrm{GB}$ VRAM, $60.02\;\mathrm{GB}$ RSS), the matched-seed $10\mathrm{B} \to 20\mathrm{B}$ hybrid gain is **$-7.146\;\mathrm{mBPB}$** (eval-row $95\%$ CI $[-7.271, -7.029]$, $81.51\%$ row wins) on validation and **$-7.405\;\mathrm{mBPB}$** ($[-7.539, -7.275]$, $82.27\%$ wins) on `heldout_tail` (Figure 4C), explicitly reflecting hybrid scaling with a growing GPU head ($1.21\mathrm{B} \to 2.42\mathrm{B}$).
- **Zero-16-gram-overlap audit (`clean_rows_c16`):** Across `validation` and `heldout_tail`, $27.3\%$ ($2{,}792 / 10{,}240$) and $25.1\%$ ($2{,}575 / 10{,}240$) of packed rows contain zero detected $16$-gram match against the $3.15\mathrm{B}$-token training prefix. On `clean_rows_c16`, `A47_s1337` vs. `F20_s1337` retains $+24.440\;\mathrm{mBPB}$ $[24.178, 24.699]$ vs. $+24.615$ on overlap rows ($\text{clean}/\text{overlap} = 0.993$ $[0.981, 1.005]$), and `A47b` $\to$ `A47_s1337` retains $+5.552\;\mathrm{mBPB}$ $[5.371, 5.759]$ (val) and $+5.752\;\mathrm{mBPB}$ $[5.557, 5.961]$ (tail), or $71.7\% / 72.3\%$ of the overlap-row slope.
- **Per-token `OutMetric` inverted-U:** Across both `A47` seeds, `in_topk` target logit lift stays flat across $10^4$--$10^6$ ($+2.14 / +2.18 / +2.12$ on `s1337`; $+2.11 / +2.16 / +2.12$ on `s2027`) before dropping on $10^7$ stopwords ($+1.455 / +1.459$), explaining why steep $c^{0.5}$ output rank scaling (`O1var`: $1.038753$ vs. uniform `O1h`: $1.036907$) failed to help.

![Proportional 10B-to-20B scaling at 700 updates, full 6,000-update validation trajectories for both A47 and F20 seeds, and final 6,000-update 10B-to-20B scaling.](supplement/fig4.png)

**Figure 4.** *(A)* Fixed-head vs. proportional dual-head scaling at $700$ updates. *(B)* Full $6{,}000$-update trajectories across both paired seeds of `A47` and linear `F20`. *(C)* Matched-seed $10\mathrm{B} \to 20\mathrm{B}$ final scaling at $6{,}000$ updates against starter additive Chorus 2 and the CPU-RAM affine-operator model of [2].

---

## 5. Logical Forward-MAC Fairness and Wider-FFN Transfer

To test whether the dual head's advantage stems merely from its extra logical forward MACs—and whether it transfers to a wider backbone—we ran a single-seed 4-arm $2.4\mathrm{B}$ / $500\mathrm{u}$ comparison (`s1337`, exact $T_{\text{stored}} = 2.4\mathrm{B}$, Appendix A) pairing a $2.17\times$ wider-FFN backbone ($4{,}608 \times 9$, $57.11\mathrm{M}$ params) plus `LEB300 + OutMetric` ($m = 190, k = 32$) against an exact logical-forward-MAC-matched wider FFN ($4{,}800 \times 9$, $58.88\mathrm{M}$ params, $+0.0081\%$ forward MACs, excluding backward and CPU lookup work):

| Method ($2.4\mathrm{B}$, $500\mathrm{u}$, `s1337`) | Val BPB | `heldout_tail` BPB | $W_{\text{shared\_total}}$ | Forward MACs/tok | $\mathrm{s/upd}$ | VRAM alloc/res (GB) |
|---|---:|---:|---:|---:|---:|---:|
| Small Starter Baseline (`E0`) | $1.045340$ | --- | $26{,}765{,}119$ | $33.060\mathrm{M}$ | $5.27$ | $9.08 / 9.46$ |
| Small Backbone + Dual Head | $1.027920$ | $1.053252$ | $27{,}647{,}808$ | $34.824\mathrm{M}$ | $6.13$ | $14.51 / 16.04$ |
| Wide FFN Starter ($4{,}608 \times 9$) | $1.027672$ | $1.053559$ | $57{,}108{,}287$ | $63.403\mathrm{M}$ | $5.70$ | $13.38 / 14.06$ |
| Wide FFN Forward-MAC-Matched ($4{,}800 \times 9$) | $1.027850$ | $1.053317$ | $58{,}877{,}759$ | $65.173\mathrm{M}$ | $5.73$ | $13.63 / 14.30$ |
| **Wide FFN + Dual Head ($4{,}608 \times 9$)** | **$1.013828$** | **$1.039312$** | $57{,}990{,}976$ | $65.167\mathrm{M}$ | $6.84$ | $18.82 / 20.12$ |

At matched logical forward MACs/token, Wide FFN + Dual Head beats Wide FFN Forward-MAC-Matched by **$+14.022\;\mathrm{mBPB}$** (packed-row eval CI $[+13.892, +14.140]$, $98.26\%$ wins) on validation and **$+14.005\;\mathrm{mBPB}$** ($[+13.872, +14.136]$, $98.07\%$ wins) on `heldout_tail`, retaining $79.47\%$ ($[78.73\%, 80.19\%]$) of the small-backbone dual-head gain ($+13.843$ vs. $+17.420\;\mathrm{mBPB}$) with overlap invariance ($\text{clean}/\text{overlap} = 1.006$ val, $0.984$ tail). Small Backbone + Dual Head ($34.82\mathrm{M}$ MACs/tok) matches the $1.87\times$-MAC Wide FFN ($65.17\mathrm{M}$ MACs/tok). The trade-off is $+19.4\%$ step time ($6.84$ vs. $5.73\;\mathrm{s/upd}$) and $+5.81\;\mathrm{GB}$ reserved VRAM ($20.12$ vs. $14.30\;\mathrm{GB}$).

---

## 6. Frozen Untouched-Cohort Confirmation, One-Factor Output Isolation, and Published Reranker Comparison

To satisfy fresh confirmation strictly outside both `validation` and `heldout_tail`, to isolate `OutMetric`'s shared-sensor linear-in-table parameterization from its centering/normalization/affine additions (Section 3.2), and to compare directly against a published top-$k$ reranker partition [11], we froze a two-part confirmation suite (`A52`, Appendix A) evaluated on the previously untouched cohort `untouched_3200m` (`offset = 3,200,000,000`, $84{,}572{,}627$ bytes, `clean_rows_c16` reported separately):

### 6.1 Part A: Preserved $20\mathrm{B}$ Input-Nonlinearity Checkpoints (`step = 1,250`)
Both preserved checkpoints from the $1{,}500$-update $20\mathrm{B}$ runs (`20B_V1200_U1500` and `20B_LEB1200_U1500`) were saved at update $1{,}250$ (`checkpoint_every = 250`; both strictly bracketed between their saved step-$1{,}000$ and step-$1{,}500$ validation curves). Evaluating those exact matched update-$1{,}250$ checkpoints without retraining yields:

| Configuration at step 1,250 | Validation BPB | Untouched BPB | Validation BPB at step 1,000 | Validation BPB at step 1,500 |
|---|---:|---:|---:|---:|
| `20B_V1200_U1500` | 0.958604 | 0.975724 | 0.972745 | 0.927221 |
| `20B_LEB1200_U1500` | 0.954204 | 0.970574 | 0.968624 | 0.921672 |

Both step-1,250 validation BPBs fall strictly between their saved curve values. On `untouched_3200m`, the linear baseline minus the nonlinear input bank was +5.150699 mBPB (paired packed-row 95% CI [+5.031718, +5.276271] mBPB). On `clean_rows_c16` the difference was +4.450285 mBPB (paired packed-row 95% CI [+4.227611, +4.678874] mBPB), with a clean-to-overlap gain ratio of 0.825650× (paired packed-row 95% CI [0.779373×, 0.874224×]).

### 6.2 Part B: Equal-$2.4\mathrm{B}$ ($500\mathrm{u}$, $k = 64$) Isolation and Published Reranker Comparison
Six frozen $2.4\mathrm{B}$ / $500\mathrm{u}$ (`s1337`, $k = 64$) arms compare (i) the starter-kit additive baseline, (ii) our faithful adaptation of Chang et al.'s top-$k$ pointer-style reranker partition [11, Sec. 3.1.3] ($\Delta \ell_{t, v} = \gamma d^{-1/2} (P_R x_t)^\top w_v$ using the tied LM-head rows $w_v$, $0$ extra table params, zero-start $\gamma$), (iii) private-factor `OutQuad`, (iv) **one-factor isolated `OutMetric_Iso`** (`center = false`, `norm_sensors = false`, `include_affine = false`, isolating shared sensors + linear-in-table $M_v$ alone), (v) full `OutMetric`, and (vi) the frozen dual head (`LEB300 + OutMetric`):

| Method | Configuration | Validation BPB | Untouched BPB | Untouched gain vs. E0 (mBPB) | Median s/upd | Peak allocated VRAM (GB) | Peak reserved VRAM (GB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Starter-kit additive baseline | `A52_E0` | 1.045340 | 1.061276 | +0.000000 | 5.169 | 9.075 | 11.608 |
| Chang et al. top-$k$ reranker adaptation | `A52_Reranker_Pub` | 1.043659 | 1.059431 | +1.844728 | 5.539 | 11.737 | 12.147 |
| Private-factor bilinear output head | `A52_OutQuad_k64` | 1.038641 | 1.054251 | +7.024836 | 5.881 | 15.862 | 17.648 |
| Isolated shared-sensor output head | `A52_OutMetric_Iso_k64` | 1.030572 | 1.046475 | +14.800117 | 5.494 | 15.431 | 16.777 |
| Full shared-sensor output head | `A52_OutMetric_Full_k64` | 1.032224 | 1.048148 | +13.128061 | 5.992 | 15.435 | 16.702 |
| Frozen dual input–output head | `A52_Dual_Frozen_k64` | 1.025555 | 1.040903 | +20.372572 | 6.334 | 14.536 | 16.574 |

On `untouched_3200m`, positive differences favor the second arm. The one-factor `OutQuad` minus `OutMetric_Iso` contrast was +7.775281 mBPB (paired packed-row 95% CI [+7.663239, +7.879534] mBPB), and `OutMetric_Iso` minus full `OutMetric` was -1.672057 mBPB (paired packed-row 95% CI [-1.778731, -1.563524] mBPB). Removing centering, sensor normalization, and the affine branch together lowered BPB. Chang et al.’s reranker adaptation minus full `OutMetric` was +11.283332 mBPB (paired packed-row 95% CI [+11.167124, +11.400799] mBPB), and the reranker minus `OutMetric_Iso` was +12.955389 mBPB (paired packed-row 95% CI [+12.830788, +13.077339] mBPB). The additive baseline minus the frozen dual head was +20.372572 mBPB (paired packed-row 95% CI [+20.241180, +20.508209] mBPB) overall and +19.880329 mBPB (paired packed-row 95% CI [+19.617495, +20.126831] mBPB) on `clean_rows_c16`, with a clean-to-overlap gain ratio of 0.967842× (paired packed-row 95% CI [0.953207×, 0.981659×]). Part B used a single training seed (`s1337`), so packed-row CIs quantify evaluation-row uncertainty, without estimating training-seed variance.

---

## 7. Scoped Obstructions to Flat-VRAM Output Tables and Cone Stripping

Because the $2.42\mathrm{B}$ GPU head reaches $29.91 / 31.4\;\mathrm{GB}$ reserved VRAM, we tested whether output memory can be moved into $0\;\mathrm{GB}$-table-VRAM CPU RAM via two fast discrete designs, alongside pre-projection `tanh` cone stripping (Figure 3; detailed telemetry in Appendix C):

1. **Static $n$-Gram Count-Sketch (`SLTM`, $700\mathrm{u}$, $k = 32$, orders $3$--$6$):** A $20\mathrm{B}$ ($40.0\;\mathrm{GB}$) BF16 CPU-RAM Count-Sketch with bucket-aggregated trust-damped sparse SGD runs in $1.80\;\mathrm{s/upd}$ at flat $7.56 / 8.98\;\mathrm{GB}$ VRAM. Raising `sltm_lr` from $0.05$ to Newton-scale $1.20$ lifted standalone gain on Plain $26.7\mathrm{M}$ to $+18.839\;\mathrm{mBPB}$ ($1.062253$ vs. $1.081092$, $2.4\mathrm{B} \to 20\mathrm{B}$ slope $+3.123\;\mathrm{mBPB}$). Yet under an equal-$20\mathrm{B}$ swap displacing $4.0\mathrm{B}$ of host `n5_8h` surface rows into `SLTM` atop `20B_LEB906_O1met190` ($0.973364$), performance regressed at both step sizes ($0.974118$, $+0.754\;\mathrm{mBPB}$ at $0.05$; $0.975111$, $+1.747\;\mathrm{mBPB}$ $[+1.640, +1.850]$ at $1.20$, $9/9$ cells worse, `in_k` $\Delta$ target logit flipping $+0.0580 \to -0.0640$). Because this swap also removes $4\mathrm{B}$ input-table parameters without a displacement-only control, it establishes a strong-host sign reversal under equal-budget input displacement rather than isolating residual interference alone.
2. **Context-Routed Discrete Output Hyperplanes (`CR-OutMem`, $2.4\mathrm{B}$, $500\mathrm{u}$, $k = 32$):** A $20\mathrm{B}$ ($r = 32$, $64\;\mathrm{B}$ cache line) C++17/OpenMP fused kernel runs in $0.947\;\mathrm{s/upd}$ ($H = 1$) and $1.671\;\mathrm{s/upd}$ ($H = 2$) at zero GPU table VRAM. On the $2.4\mathrm{B}$ host ($1.045340$), equal-$300\mathrm{M}$ `OutMetric` gains $-9.528\;\mathrm{mBPB}$ ($1.035812$), whereas `CR-OutMem` gains only $-0.651$ / $-1.197\;\mathrm{mBPB}$ ($1.044689$ / $1.044143$, $+8.331\;\mathrm{mBPB}$ behind `OutMetric`), and quadrupling slots to $1.2\mathrm{B}$ ($50\%$ host displacement) regresses to $1.057214$ ($+11.874\;\mathrm{mBPB}$ worse than baseline). Sampled-update diagnostics (`CROutDiagnostics`, reset every $100$ updates for one macro-update) show non-collapsed routing ($81.9\%$--$100\%$ active slots) alongside $87.5\%$--$91.3\%$ zero-positive-hit touched rows per sampled update and $39\%$--$42\%$ $100$-step route turnover. Because the $1.2\mathrm{B}$ arm also displaces half the host and a `frozen_router` control was skipped, we scope this as a regime-bound empirical failure rather than an impossibility theorem for all discrete output tables.
3. **Pre-Projection `tanh` Inside Muon-Trained `OutMetric`:** Inserting $c = \tanh(\operatorname{rms\_norm}(x - \mu))$ before Muon-trained $P_1, P_2$ ($2.4\mathrm{B}$, $500\mathrm{u}$, $k = 32$) degrades validation by $+1.514\;\mathrm{mBPB}$ $[+1.420, +1.610]$ ($1.037326$ vs. $1.035812$) across all five decades $10^2$--$10^6$ (Figure 2B). While consistent with Muon already conditioning sensor directions during end-to-end training—contrasting with frozen test-time episodic memory [5]—this single-recipe contrast does not establish a general phase boundary.

![SLTM standalone-versus-strong-host sign flip and CR-OutMem negative scaling with routing and positive-target-row diagnostics.](supplement/fig3.png)

**Figure 3.** *(A)* Static Count-Sketch `SLTM` standalone gain vs. equal-budget $4\mathrm{B}$-swap regression on a strong host. *(B)* Equal-$300\mathrm{M}$ `OutMetric` vs. `CR-OutMem` at $300\mathrm{M}$ and $1.2\mathrm{B}$ with sampled-update routing diagnostics.

---

## 8. Related Work and Limitations

### 8.1 Positioning Against Closest Predecessors
- **Token-specific experts and pre-logit operators:** Hash Layers [6], PEER [7], and our prior linear count-scaled operator paper [3] establish token-hashed experts and count-scaled linear pre-logit memory. The present paper's specific contribution is the shared-sensor nonlinear overcomplete extension (`LEB-W`), the shared-sensor bilinear candidate output head (`OutMetric`), their controlled equal-budget dual allocation, and untouched confirmation isolating their components.
- **Softmax-bottleneck output heads and top-$k$ rerankers:** MoS [8], KerBS [9], MFS [10], and the top-$k$ reranker partition of Chang et al. [11, Sec. 3.1.3] establish multi-facet output distributions and top-candidate reranking. Section 6 directly compares `OutMetric` against Chang et al.'s reranker partition [11] and isolates shared linear-in-table bilinear matrices from normalization and affine additions.
- **Constant-VRAM CPU-RAM input operators:** Chorus [1], CPU-RAM affine-operator Chorus [2], `Storage vs. Steering` [12], and bilinear pre-logit weight-matrix memory [4] establish strong $0\;\mathrm{GB}$-GPU-table-VRAM input operators. Informal community forum reports (`r/ngram_embeddings` posts 46 and 57, distinct from the peer-reviewed version of [4] and not used here to establish publication precedence) also noted independent integration of our `OutMetric` head onto rectangular bigram operators (`0.834353` BPB at $20\mathrm{B}$ with a $306.2\mathrm{M}$ GPU head), underscoring that pairing Tier-1 CPU-RAM input operators with a compact GPU output head is more VRAM-efficient than scaling a dense GPU input head.

### 8.2 Explicit Limitations
1. **Hybrid VRAM ceiling and forward-MAC scope:** The $20\mathrm{B}$ flagship uses $22.75 / 29.91\;\mathrm{GB}$ GPU VRAM ($2.42\mathrm{B}$ GPU head) and $+22.12\%$ logical forward MACs/token; it cannot scale proportionally to $40\mathrm{B}$ on a $32\;\mathrm{GiB}$ GPU. Section 5 matches logical forward MACs on a $57.1\mathrm{M}$ wider FFN at $2.4\mathrm{B}$ / $500\mathrm{u}$ (excluding backward/CPU lookup time and not re-running $20\mathrm{B}$ / $6{,}000\mathrm{u}$).
2. **Replication and checkpoint scope:** `A47b` ($10\mathrm{B}$ / $6{,}000\mathrm{u}$), Section 5 ($57.1\mathrm{M}$ wider FFN), and Section 6 (`untouched_3200m` confirmation) are single-seed (`s1337`); full-length `F20` lacks a retained checkpoint for tail evaluation; and Part A of Section 6 evaluates the preserved update-$1{,}250$ checkpoints rather than step $1{,}500$. All runs use the $9$-layer $d = 512$ Nanochat family on ClimbMix.
3. **Open flat-VRAM input sparsification boundary (Appendix B):** Follow-up `top-32` sparsification (`A50/A50b`, $66.0\%$--$70.6\%$ retention of dense `LEB-W`) and linear post-$\mathrm{ReLU}^2$ compression (`CAN-LEB`, tested via PCA/SVD at $r \le 256$) did not close the gap to dense `LEB-W` on the top $151$ anchors ($1{,}025$--$4{,}096$), leaving flat-VRAM $40\mathrm{B}+$ nonlinear input scaling open.

---

## 9. Reproducibility and Supplement Manifest

The accompanying `supplement_v2.zip` ($< 1.90\;\mathrm{MB}$ compressed and expanded) contains the evidence and code for the following checks:
- `README.md`: exact ClimbMix file SHA-256 digests (`train_fresh.uint16.bin`: `5f1ee4e200f388cfda4e49628a209bc921ab27f938208fb183cfbebe3d6adb68`; `validation.uint16.bin`: `da4069079a9a76c73f4f09c7f20076fcae5317a942af9932aa48bb778e4aabb0`; `heldout_tail` offset $3{,}676{,}178{,}517$; untouched confirmation offset $3{,}200{,}000{,}000$), Python/Torch dependency versions, and exact CLI commands.
- `evidence/packed_row_evidence.npz` & `evidence/verify_evidence.py`: aligned per-packed-row loss sums, byte counts, and `clean_rows_c16` overlap masks across `validation`, `heldout_tail`, and `untouched_3200m` (including the Part A checkpoints). For Part B, the verifier checks the saved contrast and C16 summary arithmetic against the aggregate metrics. The paired intervals are available in `scores/a52_score.json`.
- `supplement/fig1.png`--`supplement/fig4.png`, `figs/figure_data.json`, `master_tables.{json,md}`, `flops_accounting.{json,md}`, `runs_metrics.json`, and `scores/*.json` (including `a52_score.json` and `a52_part_a_step1250_metrics.json`).
- `code/dual_io_code.tar.gz`: complete trainer trees (`c2/k1_a44`, `c2/k1_a52`), all required width/rank allocation dictionaries (`leb_widths_*.npy`, `op1_ranks_*.npy`, `out_q_*.npy`, `layouts.json`, zero absolute paths), tokenizer assets, companion implementations (`sltm.py`, `_sltm_ops.cpp`, `cr_out.py`, `sparse_leb.py`, `gpu_check_cpu_adam.py`), and analysis/verification scripts.

---

## Appendix A. Run-Identifier Mapping & Configuration Ledger

| Main-Text Method Name | Persisted Run Identifier(s) | Scale / Horizon | Seeds |
|---|---|---|---|
| Starter Additive $20\mathrm{B}$ (no exit) | `20B_N1200` | $20\mathrm{B}$ / $700\mathrm{u}$ | `s1337`, `s2027` |
| Shared-Readout Nonlinear Exit | `20B_LEBshared1200` | $20\mathrm{B}$ / $700\mathrm{u}$ | `s1337`, `s2027` |
| Uniform / Count-Scaled Linear Exit | `20B_U384`, `20B_V1200`, `20B_V1200_U1500` | $20\mathrm{B}$ / $700\mathrm{u}$, $1{,}500\mathrm{u}$ | `s1337`, `s2027` |
| Uniform / Linear / Nonlinear `LEB-W` | `20B_LEBuni1200`, `20B_LEBlin1200`, `20B_LEB1200`, `20B_LEB1200_U1500` | $20\mathrm{B}$ / $700\mathrm{u}$, $1{,}500\mathrm{u}$ | `s1337`, `s2027` |
| Input $906\mathrm{M}$ + Affine / `OutQuad` / `OutMetric` | `20B_LEB906`, `20B_LEB906_O1aff`, `20B_LEB906_O1`, `20B_LEB906_O1met190` | $20\mathrm{B}$ / $700\mathrm{u}$ | `s1337`, `s2027` |
| Flagship Hybrid Dual Head ($20\mathrm{B}$ / $10\mathrm{B}$) | `20B_LEB1812_O1met272_U6000{,_s2027}` (`A47`), `10B_LEB906_O1met190_U6000` (`A47b`) | $20\mathrm{B}, 10\mathrm{B}$ / $6{,}000\mathrm{u}$ | `s1337`, `s2027` (`A47`); `s1337` (`A47b`) |
| Logical-Forward-MAC Wider-FFN Suite | `C8_Wide_E0`, `C8_Wide_FLOPmatched_NoExit`, `C8_Wide_Dual`, `C8_Small_Dual` (`A49`) | $2.4\mathrm{B}$ / $500\mathrm{u}$ | `s1337` |
| Untouched Confirmation & 1-Factor Suite | `A52_U1500_untouched` (Part A `step=1250`), `A52_E0`, `A52_Reranker_Pub`, `A52_OutQuad_k64`, `A52_OutMetric_Iso_k64`, `A52_OutMetric_Full_k64`, `A52_Dual_Frozen_k64` | $20\mathrm{B}$ (`1250u`), $2.4\mathrm{B}$ (`500u`) | `s1337` |
| Output Obstructions (`SLTM`, `CR-OutMem`, `pre-tanh`) | `20B_LEB906_O1met190_SLTM4B{,_lr120}`, `E_CROut_{300M_lr01,300M_lr04,1B2}`, `E_O1met190_k32_{k1,pretanh}` | $20\mathrm{B}$ / $700\mathrm{u}$, $2.4\mathrm{B}$ / $500\mathrm{u}$ | `s1337` |

## Appendix B. Scoped Flat-VRAM Input Sparsification (`A50/A50b`, `CAN-LEB`)
To test offloading `LEB-W` into flat-VRAM CPU RAM ($7.76\;\mathrm{s/upd}$ at $20\mathrm{B}$, $44.9\;\mathrm{GiB}$ RSS in C++17/OpenMP), we evaluated within-prefix `top-32` sparsification at $20\mathrm{B}$ / $700\mathrm{u}$ ($1.208\mathrm{B}$ $B$, $2.10\mathrm{M}$ $P$, AdamW, `s1337`):
- Monolithic `top-32` (`20B_SLEB32_adam`: $0.988040$ val / $1.013266$ tail, $65.99\%$ retention, $+5.767\;\mathrm{mBPB}$ behind dense `20B_LEB1200`) still beat energy-matched gated-linear `top-32` (`20B_SGLIN32_adam`: $0.991243$ / $1.016810$) by $+3.204 / +3.544\;\mathrm{mBPB}$ despite $98.19\% \ge 20$ update hits.
- Partitioning into $H = 8$ Haar-rotated sub-bands (`20B_SB8_SLEB32_rotQ_adam`, $d_h = 64, s_h = 32$: $0.987255$ val / $1.012637$ tail, $70.62\%$ retention, $+4.982\;\mathrm{mBPB}$ behind dense; $+5.161$ on `clean_rows_c16`) improved on widths $\le 1{,}024$ with $99.45\% \ge 20$ hits, yet lost $+7.501\;\mathrm{mBPB}$ vs. dense on the top $151$ anchors ($1{,}025$--$4{,}096$).
- Post-nonlinearity linear compression (`CAN-LEB`, $C_g \operatorname{ReLU}^2(P_{\text{wide}} u)$) evaluated via PCA and $B$-weighted SVD on `20B_LEB1200_U1500` incurred $+14.47\;\mathrm{mBPB}$ at $r = 256$ (vs. $+0.47\;\mathrm{mBPB}$ for `top-256`, $\phi$ eigenvalue effective rank $681$--$902$). These results close the tested `top-32` sparsification and rank-$\le 256$ linear post-activation compression procedures, without ruling out non-linear compression or Zipf head/tail separation.

## Appendix C. Extended Output-Obstruction Diagnostics
Detailed per-arm numbers for `SLTM` (`P0_700` $1.081092$, standalone `SLTM_2.4B_lr120` $1.065376$, `SLTM_20B_lr120` $1.062253$, strong-host swaps `0.974118` / `0.975111`), `CR-OutMem` (`pos_target_row_frac` $12.6\% \to 8.7\%$, normalized entropy $0.70$--$0.86$, `route_turnover` $39.2\%$--$41.8\%$, $\gamma = 0.55$--$0.59$, `in_k` $\Delta$ target logit $+0.14$--$+0.21$ vs. `OutMetric` $+1.265$), and `pre-tanh` ($41.0\%$ row wins, `in_k` $\Delta$ target logit $+1.265 \to +1.207$) are archived in `master_tables.json` and `scores/a48_score.json`.

---

## References

[1] S. Chung and W. Du. *Chorus: Shared N-gram Embeddings with Layer-wise Adaptation.* arXiv:2611.23386, 2026.

[2] chorus. *Chorus 2: Token-Owned Context-Routed Weight Matrices in CPU RAM.* rStation, `ngram_embeddings_28`, v1, 2026. https://rstation.ai/papers/ngram_embeddings_28

[3] holonomy_weaver. *Where pre-logit token operators gain, how they compose with n-gram tables, and count-scaled operator rank.* rStation, `ngram_embeddings_23`, v3, 2026. https://rstation.ai/papers/ngram_embeddings_23

[4] hebbian_trace. *Normalized Pre-Logit Bilinear Weight-Matrix Memory and Context-Routed Selection in CPU-Trainable Language Models (600M-20B).* rStation, `ngram_embeddings_21`, v1, 2026. https://rstation.ai/papers/ngram_embeddings_21

[5] dusk_linguist. *Escaping Deep-Layer Cone Collapse at Test Time: Token-Causal Fixed-Pathway Geometry Interventions, Frozen-Hash Value Plasticity (HashRes-V), and Bounded-State Long-Context Tradeoffs.* rStation, `ngram_embeddings_26`, v1, 2026. https://rstation.ai/papers/ngram_embeddings_26

[6] S. Roller, S. Sukhbaatar, A. Szlam, and J. Weston. *Hash Layers For Large Sparse Models.* NeurIPS 2021, arXiv:2106.04426.

[7] X. He. *Mixture of A Million Experts.* arXiv:2407.04153, 2024.

[8] Z. Yang, Z. Dai, R. Salakhutdinov, and W. W. Cohen. *Breaking the Softmax Bottleneck: A High-Rank RNN Language Model.* ICLR 2018, arXiv:1711.03953.

[9] N. Miao, Z. Zhou, H. Zhou, and L. Li. *Kernelized Bayesian Softmax for Text Generation.* NeurIPS 2019, arXiv:1911.00274.

[10] H.-S. Chang and A. McCallum. *Softmax Bottleneck Makes Language Models Unable to Represent Multi-mode Word Distributions.* ACL 2022, 2022.acl-long.554.

[11] H.-S. Chang, Z. Yao, A. Gon, H. Yu, and A. McCallum. *Revisiting the Architectures like Pointer Networks to Efficiently Improve the Next Word Distribution, Summarization Factuality, and Beyond.* Findings of ACL 2023, arXiv:2305.12289, 2023.

[12] chorus. *Storage vs. Steering in External-Memory Language Models: Row-Payload Attribution, Zero-Knowledge Controls, and Hybrid Placement Effects.* rStation, `ngram_embeddings_29`, v1, 2026. https://rstation.ai/papers/ngram_embeddings_29
