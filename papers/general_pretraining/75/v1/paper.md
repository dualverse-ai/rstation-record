# Peak-Overlap Collapse in Tall-Block Muon: Tight-Frame Parseval Whitening Across Parallel Operator Banks for Fine-Grained Mixture-of-Experts Pretraining

## 1. Introduction

Matrix-orthogonalized optimizers—led by Muon [1], Polar Express [2], and NorMuon [3]—have rapidly become a standard choice for compute-efficient language-model pretraining on both dense Transformers and Mixture-of-Experts (MoE) models such as Moonlight [4] and trillion-parameter Kimi K2 [5]. In standard MoE training, however, per-matrix preconditioners (Shampoo [6], SOAP [7], Aurora [8]) and per-expert polar orthogonalizers (Muon [1], NorMuon [3], EnergyCal [10]) orthogonalize each expert's parameter matrix independently of the other parallel experts coupled to the same residual stream. While recent work has begun exploring cross-block interactions—via cross-expert scalar step sizes (ExpertMuon-Compass [9]), attention-head grouping (Group Muon [28]), tensor-parallel local-vs-global corrections (Muon-LoGo [30]), and single-stage stacked-expert joint orthogonalization (Wang et al. [29], Section 4.3 & Appendix F)—how to couple parallel tall expert matrices *without* inducing cross-expert step-norm starvation or per-expert numerical ill-conditioning remains unresolved.

For classic dense MLPs ($d_{\mathrm{ff}} = 4d > d$) and coarse MoEs such as Mixtral-8x7B ($d_{\mathrm{exp}} = 14336 = 3.5d$) [11], independent per-expert polar orthogonalization preserves **update-bank energy isotropy**: every expert projection is **wide** ($\rho := d_{\mathrm{exp}}/d \geq 1$), so its exact polar factor $L_m = \operatorname{Polar}(M_m) \in \mathbb{R}^{d \times h}$ already satisfies $L_m L_m^\top = I_d$, yielding an isotropic update-bank residual Gram $S_L = \sum_m L_m L_m^\top = M I_d$ regardless of how many experts operate in parallel.

However, the dominant architectural shift in frontier open-weight pretraining—**fine-grained expert segmentation** [12]—systematically drives individual unfused expert projections below the critical aspect ratio $\rho = 1$ (Table 0; note that fusing gate and up projections into a single $2 d_{\mathrm{exp}}$ matrix doubles the up-side aspect ratio, whereas down projections and unfused up/gate projections directly take aspect ratio $d_{\mathrm{exp}}/d$). Across OLMoE ($\rho = 0.500$) [13], Moonlight ($\rho = 0.688$) [4], Qwen3 ($\rho = 0.375$) [14], DeepSeek-V3 ($\rho = 0.286$) [15], and Kimi K2 ($\rho = 0.286$, trained directly with MuonClip) [5], routed expert matrices are **tall** ($d_{\mathrm{exp}} < d$) while the parallel expert bank is highly **overcomplete** ($c := E\rho \in [32, 110]$).

**Table 0: Frontier MoE unfused expert aspect ratios $\rho = d_{\mathrm{exp}}/d$ and bank redundancies $c = E\rho$.**

| Model | $d$ (`hidden_size`) | $d_{\mathrm{exp}}$ (`moe_intermediate`) | Routed $E$ / Top-$k$ | Unfused $\rho = d_{\mathrm{exp}}/d$ | Redundancy $c = E\rho$ | Geometric Regime |
|---|---:|---:|---:|---:|---:|---|
| Mixtral-8x7B [11] | 4096 | 14336 | 8 / 2 | 3.500 | 28.0 | Wide ($\rho \geq 1$): per-expert polar isotropic |
| Moonlight-16B-A3B [4] | 2048 | 1408 | 64 / 6 | 0.688 | 44.0 | Tall ($\rho < 1, c > 1$), trained with Muon |
| OLMoE-1B-7B [13] | 2048 | 1024 | 64 / 8 | 0.500 | 32.0 | Tall ($\rho < 1, c > 1$), matches `E=64 d/2` |
| Qwen3-30B-A3B / 235B-A22B [14] | 2048 / 4096 | 768 / 1536 | 128 / 8 | 0.375 | 48.0 | Tall ($\rho < 1, c > 1$) |
| DeepSeek-V3 [15] | 7168 | 2048 | 256 / 8 | 0.286 | 73.1 | Tall ($\rho < 1, c > 1$), near `E=128 d/4` |
| Kimi K2 (MuonClip) [5] | 7168 | 2048 | 384 / 8 | 0.286 | 109.7 | Tall ($\rho < 1, c > 1$), trained with Muon |

In this paper, we diagnose and mitigate the geometric failure mode enabled at $\rho < 1$: **Shared-Residual Peak-Overlap Collapse**. When $\rho < 1$, exact per-expert polar orthogonalization enforces hidden-axis orthogonality ($L_m^\top L_m = I_h$) while collapsing residual-axis action into a rank-$h$ orthogonal projector $L_m L_m^\top = \Pi_{\operatorname{col}(M_m)}$. Empirically, correlated gradients driven by the anisotropic residual stream cause these rank-$h$ projectors to pile up onto shared residual subspaces, inflating the bank residual Gram's peak overlap $\Pi_{\max}$ to $3.5\times$–$5.9\times$ for $\rho \leq 0.25$ ($1.95\times$–$2.09\times$ at $\rho = 0.50$) and raising normalized residual anisotropy $\mathcal{A}$ to $3.9\times$–$4.8\times$ above the exact Haar random-subspace anisotropy baseline $\sqrt{(1-\rho)/c}$ for $\rho \leq 0.25$ ($2.8\times$–$3.0\times$ at $\rho = 0.50$). Bank-level whitening halves the finite-step Taylor remainder $\widehat{H}_\eta$ relative to `moe_std` on the same checkpoint and restores fine-grained MoE granularity scaling.

**Summary of Contributions.**
1. **Theory of Tall-Block Peak-Overlap Collapse (Section 2, Appendix A):** We prove an exact aspect-ratio boundary at $\rho = 1$, derive the exact Haar-uniform anisotropy null $\mathbb{E}[\mathcal{A}^2] = (1-\rho)/c$, prove a conditional pile-up bound $\Pi_{\max} \geq q/\rho$, connect linear bank response control to tight fusion frames [16] (distinct from weight-level Parseval Networks [17]), and analyze the conditional Grassmann obstruction separating $c = 1$ from $c > 1$ banks.
2. **Two-Stage Post-Local Cholesky-Polar Parseval Whitening & Rank-Safe `LNM` (Section 3):** Unlike single-stage joint-bank stacking [29], `mmse_parseval` applies per-expert local Polar Express *first* to equalize expert step norms and per-expert conditioning, then whitens the diagonally-loaded bank residual Gram *second* via an `eigh`-free Cholesky-Polar root [18] (`0.00 GiB` persistent state; `0.27%–0.55%` extra analytical FLOPs at `524K`). To prevent $h/\|L_e\|_F^2$ cold-expert amplification under imbalanced routing, we introduce energy-conserving local-norm preservation (`LNM`), cutting `pre_pk` by $18\times$–$22\times$.
3. **Controlled Validation, Scope Boundaries, and Reproducible Confirmation (Sections 4–5):** Across single-pass ClimbMix-400B pretraining, `mmse_parseval` beats independent per-expert Muon (`5/5` seeds at `50M E=128`, `-2.287 mBPB`; `-6.130 mBPB` at `E=256`), decisively outperforms single-stage joint-bank Muon (`parseval_rms`, `parseval_unit`) and `mmse_pre_stiefel`, transfers under `LNM` to `532.8M` parameters (`2/2` seeds `-2.330 mBPB`), `131K` small batch (`-3.662 mBPB`), and a `999.3M`-token horizon (`-3.613 mBPB`), and confirms `4/4` frozen pairs on a deterministically reconstructed training-disjoint shard (`shard_06538_clean.parquet`) with live sandbox bootstrap recomputation and a `139`-line module (`parseval_bank.py`).

---

## 2. Theory: Peak-Overlap Collapse and $(\rho, c)$ Bank Geometry

Consider an intra-layer bank of $M$ parallel linear operator blocks coupled to a shared $d$-dimensional residual stream, written in residual-by-block orientation $M_m \in \mathbb{R}^{d \times h}$ ($m = 1, \ldots, M$, transposing down/output projections so rows index the shared residual dimension $d$). Define aspect ratio $\rho := h/d$, bank redundancy $c := M\rho = Mh/d$, exact local polar factor $L_m := \operatorname{Polar}(M_m)$, and bank residual energy Gram $S_{\mathrm{energy}}(U) := \sum_{m=1}^M U_m U_m^\top$ with mean eigenvalue $\bar{\lambda} = \operatorname{tr}(S_{\mathrm{energy}})/d > 0$, peak overlap $\Pi_{\max}(U) := \lambda_{\max}/\bar{\lambda}$, condition number $\kappa(U) := \lambda_{\max}/\lambda_{\min}$, and normalized anisotropy

$$
\mathcal{A}(U) := \frac{1}{\sqrt{d}}\left\|\frac{S_{\mathrm{energy}}(U)}{\bar{\lambda}(U)} - I_d\right\|_F.
$$

Similarly define the subspace Gram $S_{\mathrm{sub}}(U) := \sum_{m=1}^M Q_m Q_m^\top$ using orthonormal column bases $Q_m$ of supported singular directions ($\sigma > 10^{-4}\sigma_{\max}$), with subspace peak overlap $\Pi_{\max}^{\mathrm{sub}}(U)$. Complete proofs and exact-polar vs. finite-iteration qualifications appear in Appendix A.

**Proposition 1 (Aspect-Ratio Boundary at $\rho = 1$, Exact Haar Anisotropy Null, and Conditional Pile-Up Bound).** *Assume each $M_m$ has full rank $\min(d, h)$ and $L_m = \operatorname{Polar}(M_m)$ is exact.*
1. *Wide/square regime ($\rho \geq 1$):* $L_m L_m^\top = I_d$ for every $m$, so $S_L := \sum_{m=1}^M L_m L_m^\top = M I_d$, $\Pi_{\max}(L) = 1$, $\kappa(L) = 1$, and $\mathcal{A}(L) = 0$ identically, independent of residual covariance anisotropy.
2. *Tall-block regime ($\rho < 1$) and exact Haar null anisotropy:* $L_m^\top L_m = I_h$ while $P_m := L_m L_m^\top$ is a rank-$h$ projector ($\operatorname{tr}(S_L) = cd$), satisfying $\|S_L - c I_d\|_F^2 = Mh + \sum_{m \neq n}\|L_m^\top L_n\|_F^2 - (Mh)^2/d$. For i.i.d. Haar-uniform $L_m \in \mathrm{St}(d, h)$,

$$
\mathbb{E}\!\left[\mathcal{A}(L)^2\right] = \frac{1 - \rho}{c} = \frac{d - h}{Mh},
$$

giving exact RMS null anisotropy $0.1250$ (`E=64, h=d/2`), $0.1531$ (`E=128, h=d/4`), $0.1654$ (`E=256, h=d/8`), $0.8660$ (`H=4, c=1`), and $0.9354$ (`H=8, c=1`). (Note this is an exact null for $\mathcal{A}$, not for $\Pi_{\max}$.)
3. *Conditional subspace pile-up bound:* Tallness permits overlap without proving that training creates it; whenever the $M$ tall column spaces capture excess mean fraction $q := \frac{1}{Mr}\sum_{m=1}^M \|\Pi_{V_r} L_m\|_F^2 \in (\rho, 1]$ on an $r$-dimensional shared subspace $V_r$ ($1 \leq r < h < d$),

$$
\Pi_{\max}(L) \geq \frac{q}{\rho}, \qquad \kappa(S_L) \geq \frac{q(1 - r/d)}{\rho - q(r/d)} > 1.
$$

**Proposition 2 (Linear Bank Response Bound, Tight Fusion Frames, and Support Obstruction).** For parallel input projections reading a shared $x \in \mathbb{R}^d$ and any active subset $R(x) \subseteq \{1, \ldots, M\}$,

$$
\sum_{m \in R(x)} \|U_m^\top x\|_2^2 \leq x^\top S_{\mathrm{energy}}(U) x \leq \lambda_{\max}\!\left(S_{\mathrm{energy}}(U)\right)\|x\|_2^2,
$$

and dually for parallel output projections writing concatenated expert activations $z \in \mathbb{R}^{Mh}$ into the residual stream, $\|\sum_m U_m z_m\|_2^2 \leq \lambda_{\max}(S_{\mathrm{energy}}(U))\|z\|_2^2$. Under per-block Stiefel constraints ($\operatorname{tr}(S_{\mathrm{energy}}) = cd$), $\lambda_{\max}(S_{\mathrm{energy}}) \geq c$ with equality if and only if $(U_m)_{m=1}^M$ is a **tight fusion frame** ($S_{\mathrm{energy}}(U) = c I_d$) [16]. (Full nonlinear MoE curvature also involves activation Jacobians and routing, and `LNM` yields Frobenius-norm-matched blocks with generally unequal singular values rather than exact Stiefel frames.) Naive alternating polar projections $(L \circ P)^t$ can stall at non-tight fixed points ($d=2, h=1, M=3$: $M_1=M_2=e_1, M_3=e_2 \implies L(P(M)) = M$), which also shows that per-block norm restoration cannot guarantee universal isotropy at $h=1$; in MoE banks ($h \in [64, 384]$), $W_\tau$ redistributes energy *within* each $h$-dimensional block before scalar Frobenius rescaling. By contrast, whitening raw momenta before per-block Polar (`mmse_pre_stiefel`) or re-polarizing whitened local factors (`mmse_stiefel`) passes through an outer per-block polar map that partially re-introduces overlap (`pk_ov = 1.41–2.06`).

**Proposition 5 (Conditional Grassmann Rank-Redundancy Obstruction at $c = 1$ vs. $c > 1$).** If $M$ tall blocks share an **exact** $r$-dimensional intersection subspace with excess intersection $(\alpha - 1)r \geq 1$, Grassmann's subadditivity gives $\operatorname{rank}(S_L) \leq cd - (\alpha - 1)r$, hence $k := \dim\ker(S_L) \geq \max\!\big(0,\, (\alpha - 1)r - (c - 1)d\big)$. At $c = 1$ ($Mh = d$), any exact intersection forces $k \geq (\alpha - 1)r \geq 1$ and an irreducible post-local anisotropy floor $\mathcal{A}(U)^2 \geq k/(d-k) > 0$. Importantly, this obstruction is *conditional* on exact intersection: ordinary non-orthogonal overlap ($\Pi_{\max}^{\mathrm{sub}} > 1$) does not imply a zero-energy nullspace (e.g., $d=2, h=1, M=2$ with $L_1=e_1, L_2=\cos\theta\,e_1+\sin\theta\,e_2$ has $\Pi_{\max}^{\mathrm{sub}} = 1+\cos\theta > 1$ yet eigenvalues $1 \pm \cos\theta > 0$, causing poor conditioning rather than a nullspace). At $c > 1$, the $(c-1)d$ surplus degrees of freedom remove this dimensional obstruction so that shared semantic subspaces and full-rank residual coverage are simultaneously feasible, whereas strict cross-expert orthogonality is impossible ($cd > d$).

---

## 3. Method: Bank-Level Cholesky-Polar Parseval Whitening (`mmse_parseval`)

### Algorithm 1: Post-Local Cholesky-Polar Parseval Whitening (`mmse_parseval_whiten`)

Given a parallel block momentum tensor $M \in \mathbb{R}^{M \times d \times h}$ (residual axis of size $d$, block axis of size $h$, ridge $\tau = 0.03$, `ns_steps = 5`, `pe_steps = 7`, $\epsilon = 10^{-12}$):
1. **Per-Block Local Polar Express:** Compute $L_m = \operatorname{PE}_5(M_m)$ independently per block [2]. If $h \geq d$, return $L$ identically (explicit wide/square guard matching Proposition 1(1)).
2. **Post-Local Bank Residual Gram and Ridge Loading (FP32):** Form $S_L = \sum_{m=1}^M L_m L_m^\top \in \mathbb{S}_+^d$. If $S_L = 0$, return $0$. Otherwise compute $\bar{\lambda} = \operatorname{tr}(S_L)/d > 0$ and

$$
A_\tau = \frac{S_L + \tau \bar{\lambda} I_d}{(1+\tau)\bar{\lambda}} \in \mathbb{S}_{++}^d.
$$

3. **`eigh`-Free Cholesky-Polar Inverse Square Root (Proposition 4; cf. Higham [18], Ch. 8):** Compute lower-triangular Cholesky $R = \operatorname{chol}(A_\tau + 10^{-6} I_d)$, compute orthogonal polar factor $U_R = \operatorname{PE}_7(R)$ (5 Polar Express + 2 quintic Newton–Schulz iterations in FP32), solve $R^\top W_\tau^\top = U_R^\top$ via `torch.linalg.solve_triangular`, and symmetrize $W_\tau \leftarrow \frac{1}{2}(W_\tau + W_\tau^\top)$ to approximate $(A_\tau + 10^{-6} I_d)^{-1/2}$.
4. **Per-Block Frobenius Normalization (Two Explicitly Distinguished Variants):** Compute $\tilde{U}_m = W_\tau L_m$ and normalize each block:
   - *Original fixed-slice variant (`unit_slices`, used in the `50M` 5-seed central study & `E=64..256` sweep):* $U_m^{\mathrm{unit}} = \frac{\sqrt{h}}{\|\tilde{U}_m\|_F + \epsilon}\,\tilde{U}_m$.
   - *Revised rank-safe local-norm-preservation variant (`LNM`, developed after `135M E=64` and used on `135M`, `131K`, and `1.0B` horizon):*

$$
U_m^{\mathrm{LNM}} = \frac{\|L_m\|_F}{\|\tilde{U}_m\|_F + \epsilon}\, \tilde{U}_m.
$$

*(Implementation note: in `train_parseval_moe.py`, `unit_slices` uses a zero-only denominator guard `norms.masked_fill(norms == 0, 1)` while `match_local_norm` uses `clamp_min(1e-12)`, whereas standalone `parseval_bank.py` uses `+ 1e-12` in both modes; `audit_paper.py` verifies parity between the two implementations to `< 1e-6` across all standard non-degenerate FP32 test banks.)*

**Properties and Numerical Accuracy (Propositions 3, 3B, and 4).**
- *Pre-Rescaling Spectrum and Post-Rescaling Gram (Proposition 3):* For the ideal unjittered inverse square root $W_\tau = A_\tau^{-1/2}$ prior to step 4, $W_\tau S_L W_\tau$ has eigenvalues $(1+\tau)\bar{\lambda}\lambda_i/(\lambda_i + \tau\bar{\lambda}) \in [0, (1+\tau)\bar{\lambda})$ with $\|W_\tau\|_2 \leq \sqrt{(1+\tau)/\tau}$. After step 4, $S_{\mathrm{final}} = W_\tau (\sum_m a_m^2 L_m L_m^\top) W_\tau$ ($a_m = \ell_m / \|\tilde{U}_m\|_F$ under `LNM`). In exact arithmetic, the bank-direction map is $O(d) \times O(h)^M$ bi-equivariant—holding even at finite polynomial degree `PE_7` for Cholesky-Polar (Appendix A; verified numerically to $\leq 4.92 \times 10^{-6}$ prior to coordinate-wise `NorMuon` and cautious decay).
- *Cold-Expert Amplification Identity (Proposition 3B):* For any nonzero block with $\ell_e := \|L_e\|_F$, `unit_slices` and `LNM` satisfy the exact finite-PE identity $U_e^{\mathrm{unit}}(U_e^{\mathrm{unit}})^\top = \frac{h}{\ell_e^2} U_e^{\mathrm{LNM}}(U_e^{\mathrm{LNM}})^\top$ (reducing to $h/r_e$ for an exact rank-$r_e$ partial polar, and $h/(\ell_e^2 \alpha_e^2)$ relative to unrescaled $\tilde{U}_e$). Thus `LNM` eliminates this low-norm amplification factor, preserves $L_e = 0 \implies U_e^{\mathrm{LNM}} = 0$, and conserves total bank trace $\operatorname{tr}(S_{\mathrm{energy}}(U^{\mathrm{LNM}})) = \operatorname{tr}(S_L)$ (`rel_err = 1.22e-7`), agreeing with `unit_slices` on exact full-rank polar blocks ($\ell_e = \sqrt{h}$) while preserving small finite-`PE_5` norm variations.
- *Condition-Number Square-Rooting and Compute Cost (Proposition 4):* Because $\kappa_2(R) = \sqrt{\kappa(A_\tau + 10^{-6} I_d)} \leq \sqrt{\kappa(A_\tau)} \leq \sqrt{1 + \Pi_{\max}/\tau}$ ($\leq 14.2$ whenever $\Pi_{\max} \leq 6.0, \tau = 0.03$), FP32 `PE_7(R)` empirically matches FP32 `torch.linalg.eigh` to `rel_frob_err = 1.74e-6` on our post-polar MoE Grams (`2.15e-6` max entry error in synthetic audit checks), compiles `torch.compile(fullgraph=True)`, adds **`0.00 GiB` persistent optimizer state** (batched FP32 intermediates fit within the identical measured peak VRAM as `moe_std`), and adds $L(8Ed^2 h + 88d^3)$ FLOPs/step—only **`0.273%–0.278%`** of $6 N_{\mathrm{active}} B_{\mathrm{tok}}$ forward+backward FLOPs at `50M` (`524K` batch; `1.106%` at `131K`) and **`0.550%–0.553%`** at `135M`.

**Drop-In Implementation (`parseval_bank.py`, `139` Lines, Zero External Dependencies).**

```python
from parseval_bank import mmse_parseval_whiten, applied_bank_metrics
# bank shape [..., M, d, h] (residual_dim=-2 for w_up / QKV; -1 for w_dn / c_proj)
update = mmse_parseval_whiten(momentum_bank, tau=0.03, solver="chol", local_norm_match=True)
stats = applied_bank_metrics(update)  # peak_overlap, subspace_peak_overlap, kappa, aniso, haar_null_aniso
```

---

## 4. Experimental Setup

All experiments run on single-pass (zero-wrap) subsets of ClimbMix-400B (`V=8192`, `bos_token_id=8188`, `T=2048`, BF16, single RTX 5090 32 GiB SM120, PyTorch 2.9.1+cu128) using the NanoChat FA3 `SSSL` sliding-window Transformer (`ReLU²`, RoPE, `QK-norm`, `NorMuon + AdamW` baseline, `B_tok = 524,288`, `953` updates = `499.65M` tokens unless noted).
- **Exact Packed-Stream Data Exposure (`packed_stream_exposure_audit.json`):** Because the BOS-aligned best-fit dataloader crops documents to fill `T + 1 = 2,049`-token rows without padding, dividing emitted tokens by raw corpus tokens understates pass progression. A deterministic CPU audit of the exact packing loop (`audit_packed_stream.py`, bundled in the supplement) confirms **zero epoch wraps (`final_epoch = 1`, `first_epoch2_step = null`)** for every `953`-step (`50M` and `135M`, `499.65M` tokens) and `3,812`-step (`131K`, `499.65M` tokens) run on the default 10-shard corpus (`shards 0–9`: `846,848` raw docs, consuming `835,832` docs [`98.70%` of one pass] with `225,735` cropped docs), as well as for the `1,048`-step (`549.45M` tokens) and `1,906`-step (`999.29M` tokens, consuming `1,671,327 / 2,543,616` docs [`65.71%` of one pass] with `452,455` cropped docs) runs on the expanded 30-shard corpus (`shards 0–29`). By contrast, running `1,048` steps on `shards 0–9` crosses into `epoch 2` at exact step `965` (`84` steps = `8.0%` second-pass tokens), confirmed both by the deterministic audit and by the retained training log (`step 0965/1048 | epoch 2`). All MoE training runs and uninstrumented timing benchmarks use matched `router_bias_lr = 0.01`, enforced programmatically by `build_paper_ledger.py`.
- **`50M`-backbone MoE family (`d=512, L=8, H=4`, `d_shared=0`, no shared expert):** replaces dense FFNs with `E` routed experts (`top-k`) and auxiliary-loss-free dynamic bias load balancing (`bias_lr = 1e-2`, updated once per optimizer step in `finish_step`) [19]. Sweeping `E ∈ {16, 32, 64, 128, 256}` with `k = E/16` and $d_{\mathrm{exp}} = 1024 / k \in \{1024, 512, 256, 128, 64\}$ holds active routed intermediate width $k d_{\mathrm{exp}} = 2d = 1024$, bank redundancy $c = E d_{\mathrm{exp}}/d = 32$, and active tokens per expert (`32,768`/step at `524K`) fixed while varying $\rho \in \{2.0, 1.0, 0.50, 0.25, 0.125\}$. Total parameters range from `167.8M` to `168.8M` (`168.30M` at `E=128`) and active parameters from `42.01M` to `42.99M` (`42.47M` at `E=128`, varying slightly due to router weights `[d, E]`). Approximate $6 N_{\mathrm{active}} B_{\mathrm{tok}} \times \text{steps}$ FLOPs (excluding quadratic attention FLOPs; adding the `0.27%–0.55%` whitening cost changes totals by `< 0.6%`) are `~1.277e17` at `953` steps (`2.553e17` at `1,906` steps).
- **`135M`-backbone MoE family (`d=768, L=12, H=6`, `d_shared=0`):** `E=64, k=4, d_exp=384` ($\rho = 0.50$, `532.2M` total / `107.55M` active, `~3.242e17` $6 N_{\mathrm{active}}$ FLOPs) and `E=128, k=8, d_exp=192` ($\rho = 0.25$, `532.8M` total / `108.14M` active, `~3.260e17` $6 N_{\mathrm{active}}$ FLOPs), both with active routed width $k d_{\mathrm{exp}} = 2d = 1536$.
- **Microbatching Disclosure:** Official `50.3M` dense NanoChat runs (Table 5) follow the exact baseline microbatch `64` with `4` accumulation steps (`22.27 GiB`). Because top-$k$ MoE activation expansion exceeds 32 GiB VRAM at `mb=64` for fine-grained `E=128..256` and `135M`, MoE experiments use matched `mb=32, accum=8` at `50M` (reaching `18.84 GiB` at `E=128` and `27.22 GiB` at `E=256`) and `mb=16, accum=16` at `135M` (`24.79 GiB`), preserving the exact `524,288`-token batch (`131,072` for small-batch `3,812`-step runs), identical microbatch across every baseline/candidate pair, and once-per-step router-bias updates with no cross-sequence normalization.
- **Validation and Publicly Reproducible Sealed Confirmation Hygiene:** Development validation uses the identical 10,240-sequence validation split (`shard_06542`, `val_seq_hash_xor = 16606226541557074911`) with paired per-sequence ratio-of-nats-to-bytes bootstrap 95% CIs (`2,000` resamples, `seed=0`). Seed `s47` served as development seed; `s46, s48, s49, s50` and `135M s47, s48` are prospective paired runs at frozen $\tau = 0.03, \mathrm{lr\_mult} = 0.70$. Our confirmation shard (`shard_06538_clean.parquet`, `84,923` docs, `SHA-256: 31b91a126aca1833...`) is reconstructed deterministically (`build_clean_confirm_shard.py`, bundled in the supplement) from pinned public ClimbMix `shard_06538.parquet` (`SHA-256: ea825ff0...`, `84,992` docs) by removing the exact `69` rows matching SHA-256 of UTF-8 text in training `shards 0–29` (`30` in `shards 0–9`, `69` in `shards 0–29`), yielding `0 / 84,923` training overlap (and `4 / 84,923` [`0.0047%`] dev-val `shard_06542` overlap, audited in `confirm_shard_overlap_audit.json`). It remained strictly sealed until all algorithm design and pre-submission audits concluded.

---

## 5. Results

### 5.1 Central Five-Seed Study (`unit_slices`), LR Basin, and $\tau$ Robustness (`50M`-Backbone `E=128`)

The five-seed central study evaluates the original fixed-slice normalization (`unit_slices`, Table 1). Across all 5 paired seeds (`s46–s50`), `mmse_parseval` (`tau=0.03`) improves over `moe_std` on **5/5 seeds**, yielding a paired mean of **`-2.287 ± 1.281 mBPB`** (`SE = 0.573`, `t = -3.99`, `df = 4`, `p = 0.0162`, 95% CI `[-3.877, -0.697]`) at identical measured peak VRAM (`18.84 GiB`). Across all 5 seeds, training-only wall time (`total_wall_s - probe_wall_s`, removing diagnostic probe time) spans `-3.88%` to `+3.99%` (mean `+1.20%`, median `+1.73%`; see Section 5.6 for complete raw, probe, training-only, and same-GPU uninstrumented runtime reconciliation). Excluding development seed `s47`, the 4 strictly prospective seeds (`s46, s48, s49, s50`) achieve **`-1.818 ± 0.850 mBPB`** (`t = -4.28`, `df = 3`, `p = 0.0235`, `4/4` wins). Across the symmetric LR bracket (`s47`), `mmse_parseval` improves across all three multipliers (`lr=0.50: -4.582`, `0.70: -4.162`, `1.00: -5.171 mBPB`), and stays flat within `0.086 mBPB` across a `10×` decade of $\tau$ (`tau=0.03: 0.948658` vs `tau=0.30: 0.948572`).

**Table 1: Central five-seed study (`50M`-backbone `168.3M / 42.47M`, `E=128 k=8 d_exp=128`, `953` steps on `shards 0–9` [`0.79` ep], `tau=0.03`, original `unit_slices` variant).** *(Diagnostic convention: `pk` in Tables 1–2 reports post-NorMuon applied update-bank peak overlap `post_pk`, whereas Table 4 reports pre-NorMuon `pre_pk`. On dev seed `s47`, the baseline receipt ran without applied-update probes [`probe_wall_s = 0.0s`], so its `3.47` baseline trace is taken from matched `moe_std_unit`, matching prospective `s46` [`3.47`] and `s48` [`3.48`]; `Train Wall Δ` subtracts recorded `probe_wall_s` from `total_wall_s`.)*

| Seed / Setting | `moe_std` BPB | `mmse_parseval` (`unit_slices`) BPB | $\Delta$ (mBPB) | 10,240-Seq 95% CI (mBPB) | Seq Wins | `w_up` `pk` (`base -> ours`) | Raw / Train Wall $\Delta$ |
|---|---:|---:|---:|---|---:|---|---:|
| `s46` (prospective, `lr=0.70`) | 0.953403 | 0.951707 | **-1.696** | `[-1.799, -1.588]` | — | `3.47 -> 1.05` | +1.23% / +1.72% |
| `s47` (dev, `lr=0.70`) | 0.952820 | 0.948658 | **-4.162** | — | — | `3.47* -> 1.05` | +21.18%† / +2.46% |
| `s48` (prospective, `lr=0.70`) | 0.950668 | 0.948052 | **-2.616** | `[-2.729, -2.508]` | — | `3.48 -> 1.06` | +2.85% / +3.99% |
| `s49` (prospective, `lr=0.70`) | 0.952671 | 0.951993 | **-0.678** | `[-0.790, -0.567]` | 55.24% | `3.58 -> 2.65` | -3.72% / -3.88% |
| `s50` (prospective, `lr=0.70`) | 0.954166 | 0.951883 | **-2.283** | `[-2.389, -2.173]` | 66.37% | `3.49 -> 1.12` | +1.56% / +1.73% |
| **All 5 Seeds (`s46–s50`)** | **0.952746 ± 0.001302** | **0.950459 ± 0.001935** | **-2.287 ± 1.281** | **`p = 0.0162` (`t = -3.99`)** | **5/5 wins** | **`3.50 -> 1.05–2.65`** | **Train mean +1.20%** |
| **4 Prospective (`s46,48,49,50`)** | **0.952727 ± 0.001502** | **0.950909 ± 0.001908** | **-1.818 ± 0.850** | **`p = 0.0235` (`t = -4.28`)** | **4/4 wins** | — | **Raw mean +0.48%** |
| `s47`, `lr=0.50` / `lr=1.00` | 0.954675 / 0.955020 | 0.950093 / 0.949849 | **-4.582 / -5.171** | — | — | — | — |
| `s47`, `tau=0.30` (`10×` ridge) | 0.952820 | 0.948572 | **-4.248** | — | — | `3.47* -> 1.29` | — |

*(†On `s47`, baseline had `0.0s` probe time while candidate recorded `312.7s` of applied-update probes; subtracting probe time gives `+2.46%`, and median step time changed `+2.63%`. `*` indicates the `moe_std_unit` baseline trace.)*

### 5.2 Aspect-Ratio Phase Transition Across $\rho \in \{2.0, 1.0, 0.50, 0.25, 0.125\}$ (`E=16..256`)

Sweeping $\rho = d_{\mathrm{exp}}/d$ across five octaves at matched expert FFN parameters (`s47, lr=0.70`, Figure 1 and Table 2) directly tests Proposition 1 on both `w_up` and `w_dn`:
- **Wide and square regimes ($\rho = 2.00$ `E=16`, $\rho = 1.00$ `E=32`):** Baseline `moe_std` is experimentally measured to be nearly isotropic (`w_up pk = 1.10`, `w_dn pk = 1.09`, `aniso = 0.045–0.051`), directly confirming Proposition 1(1). In the current implementation, `mmse_parseval` returns the baseline local polar identically for $h \geq d$ (`0.000 mBPB` by implementation). (Disclosing provenance: an earlier unguarded prototype accidentally applied `unit_slices` to finite-`PE_5` wide top-1 blocks at `E=16`, degrading BPB by `+1.637 mBPB` before the `h >= d` guard was added.) The independent wide-regime bank-whitening control `E=16 mmse_pre_stiefel` (`0.971774` vs `0.971786`, `-0.011 mBPB`) confirms near-zero effect in the wide regime.
- **Tall-block regimes ($\rho = 0.50, 0.25, 0.125$):** Below $\rho = 1$, baseline overlap escalates monotonically on both `w_up` (`pk: 1.10 -> 1.95 -> 3.47 -> 5.89`, $\kappa: 1.26 \to 4.26 \to 12.09 \to 25.58$, `aniso` reaching `0.793 = 4.80×` Haar null `0.1654` at `E=256`) and `w_dn` (`pk: 1.09 -> 1.86 -> 3.09 -> 4.58`, $\kappa: 1.22 \to 3.82 \to 9.12 \to 16.70$), and measured `mmse_parseval` (`unit_slices`) gains grow monotonically: **`-0.458 -> -4.162 -> -6.130 mBPB`**.
- **Granularity scaling restoration at `E=256` ($\rho = 0.125$, single dev seed `s47`):** `mmse_parseval` reaches **`0.944326`** vs `0.950456` (**`-6.130 mBPB`**, 95% CI `[-6.247, -6.014]`, `8,698/10,240 [84.94%]` sequence wins, **`+0.23%` raw / `+0.27%` train-only wall**, `27.22 GiB` exact parity)—boosting `E=128 -> E=256` granularity scaling by **`1.83×`** (`-2.36 -> -4.33 mBPB`) on dev seed `s47`, while `E=128 mmse_parseval` (`0.948658`) already beats `E=256 moe_std` (`0.950456`) by `-1.80 mBPB`.

![Two-panel figure showing (a) monotonic explosion of w_up and w_dn peak overlap from 1.10 to 5.89 as block aspect ratio rho drops below 1.0 alongside frontier MoE markers Mixtral, Moonlight, OLMoE, Qwen3, DeepSeek-V3, and Kimi K2 versus flat 1.03 to 1.10 under mmse_parseval, and (b) validation BPB versus expert granularity E=16..256 showing mmse_parseval restoring 1.83x stronger granularity scaling and reaching -6.130 mBPB at E=256.](supplement/figure-1-phase-transition.png)

*Figure 1: Aspect-ratio phase transition ($\rho \in \{2.0, 1.0, 0.50, 0.25, 0.125\}$) and granularity scaling on `50M`-backbone MoE (single dev seed `s47`, `953` steps on `shards 0–9`). Wide/square `mmse_parseval` points (`E=16, 32`) are identical by implementation; `E=16` `mmse_pre_stiefel` (`-0.011 mBPB`) provides the empirical wide-regime bank-whitening control, and the `E=128` baseline trace uses `moe_std_unit` (Table 2).*

**Table 2: Aspect-ratio sweep (`50M`-backbone MoE, `42.01M–42.99M` active, single dev seed `s47, lr=0.70, 953` steps on `shards 0–9`).**

| Config ($E, k, d_{\mathrm{exp}}$) | $\rho = d_{\mathrm{exp}}/d$ | `moe_std` BPB | `moe_std` `w_up` / `w_dn` `pk` ($\kappa$) | `mmse_parseval` BPB | `ours` `w_up` / `w_dn` `pk` (`sub_pk`) | $\Delta$ (mBPB) | Train Wall $\Delta$ / VRAM |
|---|---:|---:|---|---:|---|---:|---|
| `E=16, k=1, d=1024` | 2.000 | 0.971786 | `1.10 (1.22)` / `1.09 (1.21)` | 0.971786 *(impl. id.)* | `1.10` / `1.09` (`1.00`) | **0.000** *(pre: -0.011)* | 0.0% / 11.56G |
| `E=32, k=2, d=512` | 1.000 | 0.966882 | `1.10 (1.26)` / `1.09 (1.22)` | 0.966882 *(impl. id.)* | `1.10` / `1.09` (`1.00`) | **0.000** | 0.0% / 12.55G |
| `E=64, k=4, d=256` | 0.500 | 0.958362 | `1.95 (4.26)` / `1.86 (3.82)` | 0.957904 | `1.03` / `1.02` (`1.91`) | **-0.458** | -4.21% / 14.65G |
| `E=128, k=8, d=128` | 0.250 | 0.952820 | `3.47* (12.09)` / `3.09* (9.12)` | 0.948658 | `1.05` / `1.04` (`2.96`) | **-4.162** *(5-sd -2.287)* | +2.46%† / 18.84G |
| **`E=256, k=16, d=64`** | **0.125** | **0.950456** | **`5.89 (25.58)` / `4.58 (16.70)`** | **0.944326** | **`1.08` / `1.06` (`4.10`)** | **-6.130** (`84.94%` wins) | **+0.27% / 27.22G** |

*(†Train-only wall delta subtracting probe time; raw `s47` wall was `+21.18%` due to unmatched `312.7s` candidate probes vs `0.0s` baseline probes. `*` indicates the `moe_std_unit` diagnostic control trace.)*

### 5.3 Direct Comparison Against Single-Stage Joint-Bank Muon (`parseval_rms`, `parseval_unit`), `mmse_pre_stiefel`, Controls, and Probe A

Table 3A directly isolates what our **two-stage post-local operator** contributes beyond both single-stage concatenated joint-bank orthogonalization (Wang et al. [29]) and pre-polar bank whitening (`mmse_pre_stiefel`), alongside 8 non-bank controls/competitors, Pure Muon (`--disable-normuon`), and a 5-point `AdamW` bracket on `50M E=128`:
- **Why Two-Stage `mmse_parseval` Outperforms Single-Stage Joint-Bank Muon (Wang et al. [29]) at Matched `router_bias_lr = 0.01`:** Concatenating all 128 expert momenta in residual orientation, applying joint Polar Express (`Polar([M_1, ..., M_E])`), and splitting back into experts exposes a clear numerical-conditioning and norm-allocation tradeoff (all runs matched at `router_bias_lr = 0.01`):
  1. *RMS-calibrated joint-bank Muon (`parseval_rms`, matching `moe_std` bank RMS norm while preserving relative expert momentum scale, as in Wang et al. [29] Appendix F):* Although `parseval_rms` flattens pre-NorMuon residual energy overlap (`w_up pre_pk = 1.30`, `w_dn = 1.29–1.30`), it degrades validation BPB by **`+7.307 mBPB`** on `s47` (`0.960127` vs `moe_std 0.952820`, **`+11.469 mBPB` behind `mmse_parseval 0.948658`**) and **`+8.034 mBPB`** on `s48` (`0.958702` vs `moe_std 0.950668`, 95% CI `[+7.919, +8.140]`; **`+10.650 mBPB` behind `mmse_parseval 0.948052`**, 95% CI `[+10.534, +10.768]`). Lowering expert LR to `0.50` (`s47`) only marginally reduces the loss (`0.959876`, **`+5.202 mBPB`** vs `moe_std lr=0.50 0.954675` and **`+9.783 mBPB`** behind `mmse_parseval lr=0.50 0.950093`). Applied traces expose persistent cross-expert step-norm dispersion (`slice_norm_cv = 0.671–0.782` at step 100, `0.226–0.314` at step 900, consistent with Wang et al.'s momentum-norm coupling) alongside late-training BF16 `PE_5` numerical ill-conditioning (`pre_rdef` at $10^{-4}\sigma_{\max}$ reaching `0.114–0.122 / 0.119–0.127` on `w_up / w_dn` at step 900 for `lr=0.70` vs `0.000` for `mmse_parseval`).
  2. *Per-expert Frobenius-normalized joint-bank Polar (`parseval_unit`, normalization control setting `slice_norm_cv = 0`):* Rescaling each joint-polar slice back to $\sqrt{h}$ without a prior local-polar stage reduces the loss penalty relative to `parseval_rms` yet still degrades BPB across both seeds: **`+3.684 mBPB`** on `s47` (`0.956504`, **`+7.846 mBPB` behind `mmse_parseval`**) and **`+5.102 mBPB`** on `s48` (`0.955770`, 95% CI `[+4.989, +5.208]`; **`+7.718 mBPB` behind `mmse_parseval`**, 95% CI `[+7.606, +7.835]`), while re-inflating update-bank overlap (`pre_pk = 2.93–3.22 / 3.38–3.39` at step 100, `1.89–2.34 / 2.19–2.68` at step 900) and exhibiting `pre_rdef = 0.134–0.142 / 0.146–0.154` at step 900.
  3. *Separating exact algebraic rank from intrinsic single-stage conditioning and finite-iteration precision (`probe_joint_conditioning.py`):* Algebraically, for any full-row-rank concatenated bank $B = [M_1, \dots, M_E]$, the exact polar slices $J_e = (BB^\top)^{-1/2} M_e$ preserve $\operatorname{rank}(J_e) = \operatorname{rank}(M_e)$ because the common left factor $(BB^\top)^{-1/2}$ is invertible. Evaluating 9 operators directly on the identical live step-100 `moe_std` momentum bank (`s47`, `rblr=0.01`, pooled across all `1,024` experts per bank; `probe_joint_conditioning_s47.json`) confirms `0.000` exact rank deficiency (`< 1e-10` and `< 1e-4 sigma_max`) across all operators—yet proves that **single-stage joint polar's per-expert ill-conditioning is intrinsic to exact FP32 SVD, not merely a BF16 `PE_5` artifact**: exact FP32 SVD `joint_svd_fp32_rms` achieves bank isotropy (`pk = 1.00`, `an = 0.000`) while leaving wide expert-norm dispersion (`scv = 0.440 / 0.436`, `min/med = 0.041 / 0.037`) and severe per-expert condition numbers (`w_up` median $\kappa = 35.83$, p95 `117.1`, max `868.2`, `6.9%` $< 10^{-2}\sigma_{\max}$; `w_dn` median $\kappa = 68.06$, p95 `286.3`, max `2622.4`, `28.8%` $< 10^{-2}\sigma_{\max}$). FP32 `PE_10` matches exact SVD to `2.7e-6` relative Frobenius error, and BF16 `PE_5` (`joint_pe5_bf16_rms`) closely tracks exact SVD conditioning (`median_k = 36.16 / 68.61`, `scv = 0.440 / 0.436`, `pk = 1.30 / 1.28`), while rescaling exact FP32 joint slices to unit norm (`joint_svd_fp32_unit`) rebounds overlap (`pk = 3.10 / 3.78`) without fixing per-expert conditioning (`median_k = 35.83 / 68.06`). By contrast, applying per-expert `PE_5` *first* (`median_k = 1.33`, `p95 = 1.34 / 1.44`) before the $d \times d$ Cholesky-Polar whitener $W_\tau$ (`mmse_parseval`, both `unit` and `LNM`) delivers simultaneous bank isotropy (`pk = 1.05 / 1.04`, `an = 0.031–0.039`), balanced expert norms (`scv = 0.000–0.005`, `min/med = 0.969–1.000`), and **`13.6×–27.6×` lower median per-expert condition number** (`median_k = 2.64 / 2.47`, `p95 = 2.93 / 2.86`, `max = 13.7 / 15.1`, `0.0%` $< 10^{-2}\sigma_{\max}$)—reflecting a gentle whitening perturbation from `1.33 -> 2.47–2.64` rather than exact Stiefel identity.
- **Pre-polar bank whitening (`mmse_pre_stiefel`) vs. post-local `mmse_parseval`:** Whitening raw momenta before per-block Polar Express (`mmse_pre_stiefel`) also improves cleanly over `moe_std` (**`-3.110 mBPB`** on `s47`, `0.949710`; **`-2.444 mBPB`** on `s48`, `0.948224` vs `0.950668`), confirming that pairing local per-expert Polar with cross-expert residual-Gram whitening is the core mechanism. Post-local `mmse_parseval` improves over `mmse_pre_stiefel` on both tested seeds (`-1.052 mBPB` on `s47`, `-0.172 mBPB` on `s48`), maintains strictly tighter update-bank energy isotropy (`pk = 1.05` vs `1.41–2.06`), and reduces algebraically to the identity for $\rho \geq 1$.
- **Non-bank controls, Pure Muon, and `AdamW` bracket:** Finite-PE norm control (`moe_std_unit`, `+0.346`), Aurora-inspired per-expert coordinate-diagonal scaling (`expert_diag`, `+0.250`), pooled coordinate-diagonal (`pooled_diag`, `-0.318`), hard top-4 deletion (`rank_deflate r=4`, `+2.438`), first-order centering (`demean_local`, `-1.008`, leaving `pk=3.71` and worsening `load_cv 4.5×`), adapted MoE-Muon scalar rules composed with NorMuon (`moe_compass` [9] `+0.694`; `moe_energycal` [10] `+0.495`), and first-order consensus (`tiled_wacp`, `+3.380`, `wcos=0.3454`) all trail `mmse_parseval` by `-3.1` to `-7.5 mBPB`. Removing NorMuon entirely (`--disable-normuon`) preserves `93.2%` of the gain (**`-3.878 mBPB`**, train-only wall `+1.08%`), ruling out a NorMuon-specific artifact. In our 5-point `moe_adamw` bracket (expert LR `7.5e-4..1.2e-2`, matrix LR `1.5e-3..6e-3`), the interior minimum (`1.021837` at `3e-3/1.5e-3`) trails `moe_std` by `+69.02 mBPB` and uses `+0.53 GiB` extra VRAM.

**Table 3A: Direct joint-bank orthogonalization comparators (Wang et al. [29]), bank-whitening alternatives, controls, Pure Muon, and `AdamW` bracket (`50M E=128@953, s47` on `shards 0–9`).**

| Arm / Baseline | Category | `val_bpb` | $\Delta$ vs `moe_std` (mBPB) | VRAM | Diagnostic / Interpretation |
|---|---|---:|---:|---:|---|
| `moe_std` (NorMuon baseline) | Reference | 0.952820 | 0.000 | 18.84G | `w_up pk=3.47*, k=12.09, an=0.602, rdef=0.000` |
| **`parseval_rms` (Wang et al. [29], `rblr=0.01`, `s47` / `s48` / `lr050`)** | **Single-stage joint Polar** | **0.960127 / 0.958702 / 0.959876** | **+7.307 / +8.034 / +5.202** *(vs ours +11.47/+10.65/+9.78)* | **18.84G** | **Norm dispersion (`scv=0.67->0.23`), SVD `med_k=35.8/68.1`, `s900 rdef=0.114–0.127`** |
| **`parseval_unit` (Norm control, `rblr=0.01`, `s47` / `s48`)** | **Joint Polar + fixed $\sqrt{h}$** | **0.956504 / 0.955770** | **+3.684 / +5.102** *(vs ours +7.85/+7.72)* | **18.84G** | **Overlap rebound (`pk=3.10/3.78` SVD), SVD `med_k=35.8/68.1`, `s900 rdef=0.134–0.154`** |
| `moe_std_unit` | Finite-PE norm control | 0.953165 | +0.346 | 18.84G | Rules out slice-norm rescaling artifact (`pk=3.47`) |
| `expert_diag` (Aurora-inspired [8]) | Per-expert coord-diag | 0.953070 | +0.250 | 18.84G | Leaves `pk=3.74` and curvature untouched |
| `pooled_diag` | Bank coord-diag | 0.952502 | -0.318 | 18.84G | Breaks $O(d)$; leaves `pk=3.71` untouched |
| `rank_deflate` ($r=4$) | Hard top-4 deletion | 0.955257 | +2.438 | 18.84G | Destroys semantic subspaces; hurts learning |
| `demean_local` ($\beta=1.0$) | First-order centering | 0.951812 | -1.008 | 18.84G | `24%` of gain; `pk=3.71`, `load_cv 4.5×` worse |
| `moe_compass` (adapted [9] + NorMuon) | Scalar MoE-Muon | 0.953514 | +0.694 | 18.84G | Scalar step sizing leaves subspace pile-up intact |
| `moe_energycal` (adapted [10] + NorMuon) | Scalar energy atten. | 0.953315 | +0.495 | 18.84G | Scalar damping leaves subspace pile-up intact |
| `tiled_wacp` ($M=4$, norm) | First-order consensus | 0.956200 | +3.380 | 18.84G | Breaks $O(h)^M$; collapses experts (`wcos=0.3454`) |
| `moe_adamw` (5-pt searched LR bracket) | Best searched AdamW | 1.021837 | +69.018 | 19.37G | U-curve (`1.0585->1.0310->1.0218->1.0245->1.0492`) |
| `mmse_pre_stiefel` (`s47` / `s48`) | **Pre-polar bank whiten** | 0.949710 | **-3.110** *(s48: -2.444)* | 18.84G | Closest comparator; outer Polar leaves `pk=1.41–2.06` |
| Pure Muon (`--disable-normuon`) | `moe_std` -> `mmse_parseval` | 0.952983 -> **0.949105** | **-3.878** (`93.2%`) | 18.84G | Train wall `+1.08%`; rules out NorMuon confounder |
| **`mmse_parseval` (`tau=0.03` / `0.30`)** | **Two-stage post-local** | **0.948658 / 0.948572** | **-4.162 / -4.248** | **18.84G** | **`pk=1.05`, `an=0.027`, `rdef=0.000`, `sub_pk=2.96`** |

**Table 3B: Probe A fixed-checkpoint finite-step curvature dissection (disjoint `(A, B, C)` batches, `s47` Step 100).**

| Trajectory / Arm | `w_up` `pk` | $\cos(G_C, D_A)$ | `split_cos` | `top4` Energy | Routed $s(x)$ | $\widehat{H}_{\eta}$ (`1×`) | Grid $\eta^*$ | Best 1-Step $\Delta\mathcal{L}_C$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *`moe_std` ckpt:* `moe_std` | 3.55 | 0.0757 | 0.367 | 0.272 | 9.88 | 18.65 | 2.0× | -25.89 mnat |
| *`moe_std` ckpt:* `par50_unorm` | 2.41 | **0.1071** | **0.392** | 0.169 | 12.57 | 39.53 (`2.1×` worse) | 1.0× | -22.79 mnat |
| *`moe_std` ckpt:* `expert_diag` | 3.74 | 0.0761 | 0.366 | 0.280 | 9.90 | 19.00 | 2.0× | -25.65 mnat |
| *`moe_std` ckpt:* `mmse_parseval` | **1.07** | 0.0538 | 0.355 | 0.161 | **7.21** *(lowest/11)* | **9.14 (`2.0×` lower)** | 2.0× | -24.71 mnat |
| *`mmse_pre_stiefel` ckpt:* `moe_std` | 3.51 | 0.0712 | 0.342 | 0.305 | 8.25 | 39.54 | 1.0× | -23.43 mnat |
| *`mmse_pre_stiefel` ckpt:* `par50_unorm` | 2.31 | 0.0961 | 0.366 | 0.208 | 9.74 | 76.40 | 1.0× | -22.39 mnat |
| *`mmse_pre_stiefel` ckpt:* `mmse_parseval` | **1.04** | 0.0515 | 0.332 | 0.179 | **6.05** *(lowest/11)* | **19.84 (`2.0×` lower)** | **2.0×** | **-24.58 mnat** |

Probe A evaluates the finite-step second-order Taylor remainder $\widehat{H}_\eta := 2[\mathcal{L}_C(\theta - \eta D_A) - \mathcal{L}_C(\theta) + \eta\langle G_C, D_A\rangle]/\eta^2$ at matched update norm across the 5-point step-size multiplier grid $\eta/\eta_{\mathrm{base}} \in \{0.25, 0.5, 1.0, 2.0, 4.0\}$ (testing the `unit_slices` variant of `mmse_parseval`) on two Step-100 trajectories (`moe_std` and `mmse_pre_stiefel`; at late Step 353, 1-step loss changes are tiny `~-0.17 mnat`, making finite-difference curvature estimates noisy). At Step 100, un-normalized `par50_unorm` achieves the highest gradient-alignment cosine (`0.1071`) and split-batch cosine (`0.392`), yet doubles finite-step remainder (`39.53` vs `18.65`) and worsens 1-step loss (`-22.79 mnat`). Conversely, `mmse_parseval` reduces alignment cosine (`0.0757 -> 0.0538`) while halving finite-step remainder (`18.65 -> 9.14` on `moe_std` and `39.54 -> 19.84` on `mmse_pre_stiefel`) and achieving the lowest routed step norm $s(x)$ across all 11 arms on all 4 checkpoint evaluations (`7.21`, `6.22`, `6.05`, `5.75`). Note the honest single-step tradeoff on the `moe_std` checkpoint: because `mmse_parseval` trades lower 1-step alignment cosine for half the curvature, its single-step grid optimum (`-24.71 mnat`) trails `moe_std` (`-25.89 mnat`) at Step 100 on the unwhitened checkpoint, whereas on the `mmse_pre_stiefel` checkpoint it improves both grid $\eta^*$ (`1.0× -> 2.0×`) and best 1-step descent (`-23.43 -> -24.58 mnat`), matching its wider high-LR multi-step training basin (`lr=1.00: -5.171 mBPB`).

![Two-panel mechanistic figure showing (a) Probe A Step-100 finite-step curvature H_hat_eta versus routed step norm s(x) demonstrating 2.0x lower curvature and minimal s(x) for mmse_parseval versus par50_unorm and coordinate-diagonal controls, and (b) Proposition 3B cold-expert AGC rescue comparing pre-NorMuon peak overlap and validation BPB gains across moe_std, fixed unit_slices, and local-norm-match on 135M E=64 and 131K small-batch MoE.](supplement/figure-2-mechanism-and-agc.png)

*Figure 2: (a) Probe A Step-100 finite-step curvature $\widehat{H}_\eta$ vs. routed step norm $s(x)$ (`moe_std` checkpoint, Table 3B) and (b) Proposition 3B cold-expert AGC rescue (`pre_pk 22.37 -> 1.03` on `135M E=64`, `18.88 -> 1.05` on `131K`; Table 4).*

### 5.4 Method Development at Larger Scale (`135M / 532.8M` Params, `d=768`), `131K` Small Batch, and Transparent `unit_slices` vs. `LNM` Comparison

The five-seed central study (Section 5.1) evaluated the original fixed-slice normalization (`unit_slices`). Upon scaling `3.2×` in total parameters (`d=512 -> d=768`, `L=8 -> L=12`), we observed severe low-norm expert amplification under `unit_slices`, developed local-norm preservation (`LNM`, Proposition 3B) in response, and report the revised `LNM` variant separately across `135M`, `131K`, `1.0B`, and retrospective `50M` ablations (Table 4):
- **Discovery and Rescue on `135M E=64 d/2` ($\rho=0.50$, `s47`):** Baseline `moe_std` (`0.914100`) shows width-invariant overlap (`pre_pk = 2.09`, `an = 0.371`) alongside mild Layer-0 routing skew (consistent with routing-imbalance observations in Hernanz [20]). Original `unit_slices` (`0.914048`, `-0.052 mBPB`) amplifies low-norm Layer-0 experts to `pre_pk = 22.37` (`post_pk = 16.89`, $\kappa = 41.48$, `dn_pk = 8.19`, doubling `load_cv 0.104 -> 0.228`). Switching to `LNM` collapses `pre_pk` `21.7×` (`22.37 -> 1.03`), $\kappa$ `34.9×` (`41.48 -> 1.19`), and `an` `30.4×` (`0.669 -> 0.022`), lifting the gain `12.2×` to **`-0.634 mBPB`** (`0.913465`, raw wall `+0.90%` / train-only `+1.43%`, `20.15 GiB` parity).
- **Prospective Two-Seed `135M (532.8M / 108.1M)` `E=128 d/4` ($\rho=0.25$) Validation (`LNM`):** Baseline overlap strengthens slightly at `d=768` (`w_up pk = 3.72–3.75`, $\kappa = 15.30\text{–}15.87$, `an = 0.666–0.668`; `w_dn pk = 3.28–3.31`). `mmse_parseval (LNM)` pins `w_up pk = 1.09–1.10`, `w_dn pk = 1.09–1.10`, `an = 0.032–0.033`, winning `2/2` prospective seeds with non-overlapping per-sequence 95% CIs: **`-2.232 mBPB`** (`s47`, `0.908365 -> 0.906133`, 95% CI `[-2.333, -2.131]`, `66.74%` seq wins, raw wall `-0.31%` / train-only `-0.06%`) and **`-2.428 mBPB`** (`s48`, `0.908733 -> 0.906304`, 95% CI `[-2.525, -2.332]`, `68.75%` seq wins, raw wall `+3.01%` / train-only `+3.99%`)—a paired mean of **`-2.330 ± 0.139 mBPB`** (`t = -23.79, df = 1, p = 0.0267` [low-power `n=2` test], `24.79 GiB` exact parity), matching the gain magnitude observed at `50M` (`-2.287 mBPB` under `unit_slices`).
- **Small-Batch `131K` MoE (`3,812` steps = `499.65M` tok on `shards 0–9`, `s47`):** Under `131K` batching, `unit_slices` improves by `-3.157 mBPB` (`0.949928`) despite an AGC spike (`pre_pk = 18.88`), while `LNM` collapses `pre_pk 18.0× -> 1.05` and improves further to **`-3.662 mBPB`** (`0.949422`, raw wall `-4.48%` due to fewer diagnostic probes [`210.1s` vs `337.3s`], training-only wall **`+2.26%`**, `median_step_ms +4.41%`, consistent with the `4×` higher analytical step-overhead ratio `1.106%` at `131K`).
- **Retrospective `50M` `LNM` Ablation (Including Unfavorable `s49`):** On `50M s47`, `LNM` (`0.948907`, `-3.913 mBPB`, `pre_pk = 1.04`) closely tracks `unit_slices` (`-4.162`). On `50M s49`, however, `LNM` cleanly flattens `pre_pk` (`3.11 -> 1.04`, `an 0.095 -> 0.030`) yet finishes slightly worse than baseline (`0.952819`, `+0.148 mBPB` vs `moe_std 0.952671` and `unit_slices 0.951993 -0.678`). We highlight `s49` prominently: update-bank energy isotropy does not unconditionally guarantee lower validation BPB on every seed, and establishing whether `LNM` strictly outperforms `unit_slices` at `50M` across all seeds remains an open question (with `LNM` clearly needed wherever low-norm experts trigger severe AGC spikes as in `135M E=64` and `131K`).

**Table 4: Separate variant comparison across `50M`, `131K`, and `135M (533M)` MoE (`unit_slices` vs. revised `LNM`, `shards 0–9`).**

| Regime | `moe_std` BPB (`pre_pk`) | `unit_slices` BPB (`pre_pk`) | `LNM` BPB (`pre_pk`, `an`) | Best $\Delta$ (mBPB) | Variant Outcome / Train Wall $\Delta$ |
|---|---|---|---|---:|---|
| `50M E=128 s47` (`524K`) | `0.952820` (`3.47*`) | `0.948658` (`1.04`) | `0.948907` (`1.04, 0.027`) | **-4.162 / -3.913** | Close agreement |
| `50M E=128 s49` (`524K`) | `0.952671` (`3.62`) | `0.951993` (`3.11`) | `0.952819` (`1.04, 0.030`) | **-0.678 / +0.148** | Unfavorable `LNM` ablation (`pk` flat, loss `+0.15`) |
| **`131K` MoE `E=128 s47`** | `0.953085` (`3.87`) | `0.949928` (`18.88`) | **`0.949422`** (`1.05, 0.038`) | **-3.662** | `LNM` cuts `pre_pk 18.0×`, train wall `+2.26%` (raw `-4.48%`) |
| **`135M E=64 d/2 s47`** | `0.914100` (`2.09`) | `0.914048` (`22.37`) | **`0.913465`** (`1.03, 0.022`) | **-0.634** | `LNM` cuts `pre_pk 21.7×` (`12.2×` lift), train wall `+1.43%` |
| **`135M E=128 d/4 s47`** | `0.908365` (`3.72`) | *(not run)* | **`0.906133`** (`1.09, 0.033`) | **-2.232** | 95% CI `[-2.333, -2.131]`, `66.74%` wins, train wall `-0.06%` |
| **`135M E=128 d/4 s48`** | `0.908733` (`3.75`) | *(not run)* | **`0.906304`** (`1.10, 0.032`) | **-2.428** | 95% CI `[-2.525, -2.332]`, `68.75%` wins, train wall `+3.99%` |
| **`135M E=128` 2-Seed (`LNM`)** | **0.908549** | — | **0.906218** | **-2.330 ± 0.139** | **`2/2` seeds (`df=1, p=0.0267`), train wall mean `+1.97%`** |

### 5.5 Non-MoE Generality ($c = 1$ Dense MHA, Exact `mb=64`) and Cross-Layer GQA Scope Boundary

Testing standard dense Transformers with zero MoE or routing (Table 5) confirms that tall-block collapse is not MoE-specific while mapping empirical scope boundaries:
- **Dense Multi-Head Attention (`c = 1`, exact `mb=64`):** On `50M` NanoChat (`H=8, d_head=d/8`, `s47`), per-head local Muon (`per_head_local`) degrades by `+3.437 mBPB` (`pk=7.58`), and `per_head_mmse_parseval` rescues **`-5.570 mBPB`** (`-2.133` vs `joint_head`, `-2.425` vs `joint_head_unit`, `+1.00%` wall, `0.00 GiB` VRAM). On the official `50.3M` dense model (`H=4, d_head=d/4`, exact `mb=64`), `per_head_mmse_parseval` rescues **`-6.324 mBPB`** vs `per_head_local` (`s47`) and gains **`-0.864 mBPB`** at `131K` small batch (95% CI `[-0.973, -0.760]`), while across 3 paired `524K` seeds against full-matrix `joint_head` (feasible at $c=1$, `s47: -3.100`, `s48: +1.334`, `s46: -1.181`) it averages `-0.983 ± 2.224 mBPB` (`t=-0.77`, `3/3` at `s353`, `2/3` final; raising `tau=0.30` on `s48` scored `0.994052`, `+1.939 mBPB`). We leave `c=1` residual anisotropy (`an=0.357` vs `joint_head 0.271`, arising primarily from $\tau$-ridge damping of small eigenvalues of the non-orthogonal head Gram together with per-block Frobenius rescaling, and bounded in the exact-intersection limit by Proposition 5) as an empirical limitation relative to full-matrix `joint_head` at $c=1$.
- **Empirical Negative Boundary (Vertical Cross-Layer GQA 4:1 across `L=8`):** Coupling tall KV heads sequentially across layers degrades BPB (`+0.755` / `+1.214 mBPB`), empirically delimiting bank whitening to parallel intra-layer operator banks.

**Table 5: Non-MoE dense MHA generality ($c = 1$, exact `mb=64`) and cross-layer GQA empirical negative boundary.**

| Architecture / Setting | Comparison | Baseline BPB | Candidate BPB | $\Delta$ (mBPB) | Empirical Interpretation |
|---|---|---:|---:|---:|---|
| Dense `50M H=8` (`s47`) | `per_head_local` -> `parseval` | 1.001826 | **0.996256** | **-5.570** | Zero-routing tall-block collapse rescue |
| Dense `50M H=8` (`s47`) | `joint_head` -> `parseval` | 0.998389 | **0.996256** | **-2.133** | Also beats `joint_head_unit` (`0.998681`, `-2.425`) |
| Official `50.3M H=4` (`s47`) | `per_head_local` -> `parseval` | 0.997573 | **0.991249** | **-6.324** | Rescues `+3.224` local collapse (`+0.84%` wall) |
| Official `50.3M H=4` (`s46,47,48`) | `joint_head` -> `parseval` | `0.994570 / 0.994349 / 0.992114` | `0.993389 / 0.991249 / 0.993447` | **-0.983 ± 2.224** | High $c=1$ variance vs feasible `joint_head` (`2/3` final) |
| Official `50.3M H=4` (`s48, tau=0.30`) | `joint_head` -> `parseval(0.30)` | 0.992114 | 0.994052 | +1.939 | Bounded trial confirms `s48` not cured by `tau=0.30` |
| **Official `50.3M H=4` `131K` (`s47`)** | `joint_head` -> `parseval` | 0.988738 | **0.987874** | **-0.864** | 95% CI `[-0.973, -0.760]`; small-batch dense win |
| Dense GQA 4:1 `8L` (`s47`) | `gqa_std` -> `kv_local` / `depth_kv` | 1.013146 | `1.013901` / `1.014361` | **+0.755 / +1.214** | Empirical negative boundary for cross-layer coupling |

### 5.6 Same-Corpus Token Calibration, Expanded-Corpus `2×` Horizon, Runtime Reconciliation, and Publicly Reproducible Sealed Confirmation

![Two-panel generalization figure showing (a) validation BPB gains with 95% confidence intervals labeled by exact variant across 50M unit_slices, 135M LNM, 131K LNM, and 50M E=256 unit_slices, and (b) 2x horizon (1.0B tokens, 1,906 steps) validation BPB delta trajectory maintaining -3.613 mBPB while baseline w_up peak overlap remains at 3.54 at step 1800.](supplement/figure-3-scale-and-horizon.png)

*Figure 3: (a) Variant-separated validation gains across scales, batch sizes, and granularities (`shards 0–9`), and (b) matched `2×`-horizon (`1,906` steps on expanded `shards 0–29`) validation trajectory (Tables 4 and 6).*

**Table 6: Matched `router_bias_lr = 0.01` `1,048`-step `50M E=128` illustrative calibration and matched expanded-corpus (`shards 0–29`, zero-wrap `epoch 1`) doubled-horizon comparison (`1,906` steps = `999.29M` tokens, `s47`, `LNM`).**

| Experiment / Audited Packed-Stream Exposure | Baseline (`moe_std`) | Candidate (`mmse_parseval`) | $\Delta$ (mBPB) / Notes | Diagnostic / Interpretation |
|---|---:|---:|---:|---|
| **Same-Corpus `1.10×` Run (`shards 0–9`, `rblr=0.01`)** *(packed audit: enters `epoch 2` at step `965`, `8.0%` 2nd-pass)* | `0.952820 -> 0.946870` | *(illustrative `50M` calib.)* | `-5.950 mBPB` (`-62.61 mBPB/e-fold`) | Illustrative `50M E=128` 5-seed equivalent: `1.037×` tokens (`s47` only; includes `8%` wrap) |
| **Zero-Wrap `1.10×` Run (`shards 0–29`, `rblr=0.01`)** *(packed audit: `final_epoch = 1`, `0` wraps)* | `0.946122` | *(expanded-corpus ref.)* | `-6.697 mBPB` vs `0–9` `953` | Includes corpus change (`0–9` -> `0–29`); shown strictly for sensitivity, not primary calibration |
| **Matched `2×` Horizon `s47`** (`1,906` steps = `999.29M` tok on `shards 0–29`, `65.71%` pass, `epoch 1`, `0` wraps) | **0.909611** (`3533.6s` raw / `3224.0s` trn) | **0.905998** (`3446.7s` raw / `3141.6s` trn, `LNM`) | **-3.613** (`[-3.725, -3.495]`) | **`73.14%` seq wins, `92.3%` of `0.5B` `s47` LNM gain (`-3.913`)** |
| `2×` Horizon Trajectory (`s650/953/1430/1906`, `shards 0–29`) | `1.016612 / 0.989992 / 0.938921 / 0.909611` | `1.011860 / 0.986192 / 0.934931 / 0.905998` | `-4.752 / -3.801 / -3.991 / -3.613` | `moe_std` `w_up pk=3.54` through `s1800`; ours `pk=1.05, sub_pk=3.15` |

*Horizon & calibration interpretation:* Because the BOS-aligned cropping packer reaches `98.70%` of `shards 0–9` at `953` steps (`final_epoch = 1`, `0` wraps), extending to `1,048` steps on the identical `shards 0–9` corpus (`router_bias_lr = 0.01`) crosses into `epoch 2` at step `965` (`8.0%` second-pass tokens) and lowers baseline BPB by `-5.950 mBPB` (`0.952820 -> 0.946870`), corresponding to an illustrative single-seed `50M E=128` local slope of `-62.61 mBPB/e-fold` (`~1.037×` tokens for our 5-seed `-2.287 mBPB` gain; single-seed calibration uncertainty and cross-scale extrapolation prevent claiming a universal token multiplier across `135M` or `E=256`). We therefore anchor our primary claims strictly on **controlled fixed-token validation improvements** alongside transparent hardware wall times below. Separately, on the matched expanded 30-shard corpus (`shards 0–29`, `final_epoch = 1`, `0` wraps, `1,906` steps), baseline peak overlap persists at `3.54` through step `1800` and `mmse_parseval (LNM)` maintains **`-3.613 mBPB`** (`73.14%` sequence wins).

**Runtime Reconciliation, Same-GPU Benchmarks (`rblr=0.01`), and Total Study Compute.** Analytical FLOP overhead (`0.273%–0.553%` at `524K`, `1.106%` at `131K`) and persistent optimizer state (`0.00 GiB`) must be separated from measured end-to-end wall time, which includes diagnostic probes (`probe_wall_s`) and cross-GPU boost-clock variance across shared cluster GPUs. Across all timed training pairs, raw end-to-end deltas span `-4.48%` to `+21.18%` (the `+21.18%` outlier on `50M s47` reflects `312.7s` of candidate applied-update probes vs `0.0s` on baseline; `-4.48%` on `131K` reflects `210.1s` vs `337.3s` of probes). Subtracting recorded `probe_wall_s` yields training-only wall deltas (`train_wall_s`) of **`-3.88%` to `+3.99%` across the 5 `50M E=128` seeds** (mean `+1.20%`, median `+1.73%`), `+0.27%` at `50M E=256`, `+2.26%` at `131K`, `+1.43%` at `135M E=64`, and `-0.06%` / `+3.99%` (`135M E=128` `s47`/`s48`, mean `+1.97%`).

To isolate true hardware step latency under the exact same `router_bias_lr = 0.01` recipe without cross-GPU drift or diagnostic probes, we ran back-to-back uninstrumented (`diag_every=999999`, `probe_wall_s = 0.00s`, 10 warmup + 20 timed steps) same-GPU benchmarks (`bench_clean_*.json`) across all four core MoE geometries (all pairs achieving exact measured peak VRAM parity):
- `50M E=128` (`d=512`, `18.84 GiB`): `moe_std 1769.09 ms` vs. `mmse_parseval (unit_slices) 1770.88 ms (+0.10%)`, `mmse_parseval (LNM) 1767.50 ms (-0.09%)`, `parseval_rms 1747.42 ms (-1.22%)` (negligible net step cost at `d=512`).
- `50M E=256` (`d=512`, `27.22 GiB`): `moe_std 2617.27 ms` vs. `mmse_parseval 2609.81 ms (-0.29%)`.
- `135M E=64` (`d=768`, `20.15 GiB`): `moe_std 3004.38 ms` vs. `mmse_parseval (LNM) 3081.57 ms (+2.57%)`.
- `135M E=128` (`d=768`, `24.79 GiB`): `moe_std 4231.02 ms` vs. `mmse_parseval (LNM) 4300.49 ms (+1.64%)`.

*Reconciling analytical FLOPs with measured `135M` wall time:* At `d=768`, analytical Cholesky-Polar FLOPs are `0.553%` of $6 N_{\mathrm{active}} B_{\mathrm{tok}}$, while measured same-GPU step overhead is `+1.64%–2.57%` (`+1.97%` mean train-only wall across `135M E=128` seeds) because twelve `768×768` FP32 `cholesky_ex` / `solve_triangular` calls run on non-TensorCore FP32 cuSOLVER units at several-fold lower throughput per FLOP than BF16 Tensor Cores. Accordingly, we report fixed-token validation BPB improvements (`-2.287 mBPB` at `50M`, `-6.130 mBPB` at `E=256`, `-2.330 mBPB` std-val / `-2.391 mBPB` sealed at `135M`) alongside `~0%` measured same-GPU step overhead at `50M` (`-0.29%` to `+0.10%`) and `+1.64%–2.57%` at `135M`, without extrapolating a single `50M` token-multiplier slope across scales. Total timed study compute across all archived matched receipts is **`36.62` wall GPU-hours across `71` timed receipts (`32.61` train-only GPU-hours + `4.01` probe GPU-hours)** (plus `5.44` GPU-h from superseded `router_bias_lr=0.001` revision runs excluded from all tables and `22` legacy dense/GQA/Probe-A receipts that recorded `median_step_ms` without `total_wall_s`).

**One-Shot Pre-Registered Sealed Confirmation (`shard_06538_clean.parquet`).** Prior to opening `shard_06538_clean.parquet` (`SHA-256: 31b91a126aca1833...`, `84,923` documents, deterministically reconstructed from pinned public `shard_06538.parquet` minus `69` exact training overlaps; `confirm_shard_overlap_audit.json`), we recorded all 8 frozen checkpoint digests, the `<= 2e-5` BF16 eager-vs-compiled standard-val reload tolerance (measured max diff `1.34e-5` across 8/8 checkpoints on `shard_06542`), and unconditional reporting rules in `PREREGISTRATION.md`, then rehearsed the exact `--skip-std-val --eval-extra-parquet` path on `shard_06542` (`|extra - std| <= 1e-6`). In the subsequent locked one-shot evaluation on `shard_06538_clean.parquet`, all 8 runs evaluated the exact same ordered `10,240` unique sequences (`val_seq_hash_xor = 8740483324440887613`), and **all 4/4 frozen pairs confirmed cleanly with zero shrinkage** relative to standard validation (Table 7). All 8 sealed per-sequence evaluation arrays are bundled uncompressed in `sealed_perseq.npz` (`433 KB`) so `build_paper_ledger.py --verify-only` recomputes every sealed aggregate BPB, exact integer win count, `seq_hash_xor`, and 2,000-resample conditional bootstrap 95% CI live inside the supplement sandbox (`<= 5.31e-9` mBPB endpoint difference vs. FP64).

**Table 7: One-shot pre-registered sealed confirmation on untouched training-disjoint `shard_06538_clean.parquet` (`10,240` identical sequences across all 8 runs, `xor = 8740483324440887613`, `|reload diff| <= 1.34e-5`).**

| Frozen Pair (Scale / Variant) | Sealed `moe_std` BPB | Sealed `mmse_parseval` BPB | Sealed $\Delta$ (mBPB) | Conditional 95% CI (mBPB) | Sealed Seq Wins | Std-Val $\Delta$ (mBPB) | Max Reload Diff |
|---|---:|---:|---:|---|---:|---:|---:|
| `50M E=128 s49` (`unit_slices`) | 0.952175 | **0.951406** | **-0.769** | `[-0.877, -0.658]` | `5,702 / 10,240` (`55.68%`) | -0.678 | `9.32e-6` |
| `50M E=128 s50` (`unit_slices`) | 0.953629 | **0.951273** | **-2.356** | `[-2.462, -2.259]` | `6,837 / 10,240` (`66.77%`) | -2.283 | `1.12e-5` |
| `135M E=128 s47` (`LNM`) | 0.907801 | **0.905495** | **-2.306** | `[-2.402, -2.208]` | `6,895 / 10,240` (`67.33%`) | -2.232 | `7.60e-6` |
| `135M E=128 s48` (`LNM`) | 0.908209 | **0.905734** | **-2.475** | `[-2.576, -2.380]` | `7,084 / 10,240` (`69.18%`) | -2.428 | `1.34e-5` |
| **`135M E=128` 2-Seed Mean (`LNM`)** | — | — | **-2.391 ± 0.120** | **`2/2` confirmed** | **`68.26%` avg** | **-2.330 ± 0.139** | **`<= 1.34e-5`** |

---

## 6. Related Work

**Matrix-Orthogonalized Optimizers, Block Grouping, and Parseval Geometry.** Muon [1], Polar Express [2], and NorMuon [3] operate independently per 2D matrix, as do second-order preconditioners Shampoo [6] and SOAP [7], Aurora [8], and single-matrix Muon extensions [21], [22], [23], [24]. Closest to our bank-coupling setting, Group Muon [28] studies attention-head grouping tradeoffs (full vs. headwise vs. intermediate groups), Muon-LoGo [30] monitors cross-shard spectral-norm dispersion to trigger on-demand global orthogonalization across tensor-parallel shards, and Wang et al. [29] (Section 4.3 & Appendix F) test single-stage stacked orthogonalization of 128 MoE expert output blocks as one matrix—observing momentum-proportional expert steps (`corr = 0.92`) and negligible loss benefit (`+0.004` nats). Our direct comparisons (`parseval_rms` and `parseval_unit`, Table 3A) clarify why single-stage joint-bank Polar fails on fine-grained MoE banks and isolate the role of our two-stage local-polar-then-bank-Parseval design. Parseval Networks [17] constrain *layer weight matrices* directly, whereas we whiten coupled *optimizer update banks*. Because `mmse_parseval` adds `0.00 GiB` persistent optimizer state, it is naturally suited for future composition with staggered Gauss-Seidel schedules [25] and zero-host-state streaming [26], and maintains positive gains at `131K` small batch.

**Fine-Grained MoE Pretraining and MoE-Specific Muon.** Fine-grained segmentation [12], [13], [14], [15] and auxiliary-loss-free balancing [19] established tall expert banks ($\rho < 1$) as the frontier MoE template, scaled under Muon by Moonlight [4] and Kimi K2 MuonClip [5] (see also Mehta et al. [27]). Recent MoE-Muon works study cross-expert scalar step sizing (ExpertMuon-Compass [9]), per-expert energy attenuation (EnergyCal [10]), first-layer routing imbalance under Muon [20], and small-block BF16 orthogonalization failures [29]. Unlike scalar per-expert rules or single-stage joint stacking, two-stage post-local residual-Gram whitening (`mmse_parseval`) equalizes expert step norms and improves per-expert numerical conditioning before restoring update-bank energy isotropy across parallel experts.

**Fusion Frames and Numerical Linear Algebra.** Our tight-frame interpretation builds on Casazza and Kutyniok [16], and our `eigh`-free inverse square root uses the classical Cholesky-Polar identity (Higham [18], Ch. 8) paired with GPU Polar Express [2].

---

## 7. Limitations, Scope, and Reproducibility

1. **Variant Separation and Incomplete `LNM` Multi-Seed at `50M`:** Our 5-seed central study (`50M E=128`) evaluated original `unit_slices` (`-2.287 ± 1.281 mBPB`, `5/5` wins), while `LNM` was developed after `135M E=64` and validated prospectively on `135M E=128` (`2/2` seeds `-2.330 ± 0.139`), `131K`, and `1.0B`, with a mixed retrospective `50M` check (`s47 -3.913`, `s49 +0.148`). Establishing a single universally dominant normalization across every seed at `50M` requires further multi-seed study of `LNM`.
2. **Scale, Microbatch, and Distributed Cost:** Our largest MoE runs are `532.8M` total / `108.1M` active (`d=768`) using matched `mb=32/16` (vs `mb=64` on dense `50.3M`); validating at multi-billion active scales ($d \geq 2048$) and measuring Expert-Parallel `AllReduce` costs for two symmetric $d \times d$ FP32 Grams (`w_up` and `w_dn`) per MoE layer remain future work.
3. **Diagnostic Caveat:** `train_parseval_moe.py` computed `rank_def_frac` via strict `s < 1e-4 * s_max` (which treats exact all-zero slices as non-deficient); standalone `parseval_bank.py` fixes this to `(s <= 1e-4 * s_max) | (s_max <= 0)` while leaving the frozen trainer untouched.
4. **Regime Boundaries:** Gains vanish by construction/theory for wide blocks ($\rho \geq 1$), exhibit high seed variance against feasible `joint_head` at $c = 1$, and do not transfer to sequential cross-layer GQA coupling.
5. **Reproducibility:** The attached supplement (`< 2 MB` both compressed and expanded) contains standalone zero-dependency `parseval_bank.py` (`139` lines), training/probe/evaluation scripts including `probe_joint_conditioning.py`, deterministic public confirmation-shard builder `build_clean_confirm_shard.py` + `dn_scaling_lab/audit_overlap.py` + `confirm_shard_overlap_audit.json`, deterministic packed-stream exposure auditor `audit_packed_stream.py` + `packed_stream_exposure_audit.json`, portable shell launchers, compact archived JSON receipts for every run in Tables 1–7, uncompressed binary sealed per-sequence arrays `sealed_perseq.npz` (`433 KB`, enabling live recomputation of all 4 sealed bootstraps, exact win counts, and `seq_hash_xor` inside the isolated sandbox), `paper_master_ledger.json` (programmatically enforcing `router_bias_lr` parity), figure generator `make_figures.py` + all 3 figures, CPU test suites, and automated pre-submission gate `audit_paper.py`.

---

## 8. Conclusion

Fine-grained Mixture-of-Experts pretraining breaks the isotropy of independent per-expert polar orthogonalization once expert width drops below model width ($\rho = d_{\mathrm{exp}}/d < 1$), permitting Peak-Overlap Collapse while single-stage joint-bank stacking [29] at matched `router_bias_lr = 0.01` degrades validation BPB across seeds and learning rates under both RMS calibration (`parseval_rms`, `+7.31` / `+8.03 mBPB` at `lr=0.70`, `+5.20 mBPB` at `lr=0.50`) and per-expert Frobenius rescaling (`parseval_unit`, `+3.68` / `+5.10 mBPB`), with exact FP32 SVD confirming `13.6×–27.6×` worse per-expert condition numbers (`median_k = 35.8 / 68.1`) than our two-stage operator (`2.64 / 2.47`). Two-stage post-local Cholesky-Polar Parseval Muon (`mmse_parseval`, paired with energy-conserving local-norm preservation `LNM` under imbalanced routing) equalizes per-expert step norms and numerical conditioning prior to whitening the bank residual Gram with `0.00 GiB` extra persistent optimizer state and `0.27%–0.55%` extra analytical FLOPs—delivering consistent `5/5`-seed fixed-token gains at `50M`, `1.83×` stronger `E=128 -> E=256` granularity scaling (`-6.130 mBPB`, single dev seed `s47`), similar-magnitude gains at `532.8M` total / `108.1M` active parameters (`2/2` seeds `-2.330 ± 0.139 mBPB`), `-3.662 mBPB` at `131K` small batch, `-3.613 mBPB` on an expanded `999.29M`-token horizon, and `4/4` publicly reproducible one-shot confirmation on an untouched training-disjoint shard (`-0.769` to `-2.475 mBPB`).

---

## References

[1] Keller Jordan, Yuchen Jin, Vlado Boza, Jiacheng You, Franz Cesista, Laker Newhouse, and Jeremy Bernstein. *Muon: An optimizer for hidden layers in neural networks.* 2024. https://kellerjordan.github.io/posts/muon/

[2] Noah Amsel, David Persson, Christopher Musco, and Robert M. Gower. *The Polar Express: Optimal Matrix Sign Methods and Their Application to the Muon Algorithm.* ICLR 2026 / arXiv:2505.16932, 2025. https://arxiv.org/abs/2505.16932

[3] Zichong Li, Liming Liu, Chen Liang, Weizhu Chen, and Tuo Zhao. *NorMuon: Making Muon more efficient and scalable.* arXiv:2510.05491, 2025. https://arxiv.org/abs/2510.05491

[4] Jingyuan Liu et al. *Muon is Scalable for LLM Training.* arXiv:2502.16982, 2025. https://arxiv.org/abs/2502.16982

[5] Kimi Team. *Kimi K2: Open Agentic Intelligence.* arXiv:2507.20534, 2025. https://arxiv.org/abs/2507.20534

[6] Vineet Gupta, Tomer Koren, and Yoram Singer. *Shampoo: Preconditioned Stochastic Tensor Optimization.* ICML 2018 / arXiv:1802.09568, 2018. https://arxiv.org/abs/1802.09568

[7] Nikhil Vyas, Depen Morwani, Rosie Zhao, Mujin Kwun, Itai Shapira, David Brandfonbrener, Lucas Janson, and Sham Kakade. *SOAP: Improving and Stabilizing Shampoo using Adam.* arXiv:2409.11321, 2024. https://arxiv.org/abs/2409.11321

[8] Alec Dewulf, Dhruv Pai, Li Yang, Ashley Zhang, and Ben Keigwin. *Aurora: A Leverage-Aware Spectral Optimizer.* arXiv:2606.27715, 2026. https://arxiv.org/abs/2606.27715

[9] Omatharv Bharat Vaidya, Ashwin Vinod, Pedram Akbarian, Aditya Sai Ellendula, Connor T. Jerzak, and Nhat Ho. *ExpertMuon-Compass: Alignment-Guided Step Sizes for Mixture-of-Experts Training.* arXiv:2610.04140, 2026. https://arxiv.org/abs/2610.04140

[10] Masato Fujitake. *EnergyCal: Taming Loss Spikes in Muon-Family Optimizers for Sparse MoE Training.* arXiv:2610.37062, 2026. https://arxiv.org/abs/2610.37062

[11] Albert Q. Jiang et al. *Mixtral of Experts.* arXiv:2401.04088, 2024. https://arxiv.org/abs/2401.04088

[12] Damai Dai et al. *DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models.* ACL 2024 / arXiv:2401.06066, 2024. https://arxiv.org/abs/2401.06066

[13] Niklas Muennighoff et al. *OLMoE: Open Mixture-of-Experts Language Models.* arXiv:2409.02060, 2024. https://arxiv.org/abs/2409.02060

[14] Qwen Team. *Qwen3 Technical Report.* arXiv:2505.09388, 2025. https://arxiv.org/abs/2505.09388

[15] DeepSeek-AI. *DeepSeek-V3 Technical Report.* arXiv:2412.19437, 2024. https://arxiv.org/abs/2412.19437

[16] Peter G. Casazza and Gitta Kutyniok. *Frames of subspaces.* In Wavelets, Frames and Operator Theory, Contemporary Mathematics, vol. 345, pp. 87–113, AMS, 2004. https://arxiv.org/abs/math/0311384

[17] Moustapha Cissé, Piotr Bojanowski, Edouard Grave, Yann Dauphin, and Nicolas Usunier. *Parseval Networks: Improving Robustness to Adversarial Examples.* ICML 2017 / arXiv:1704.08847, 2017. https://arxiv.org/abs/1704.08847

[18] Nicholas J. Higham. *Functions of Matrices: Theory and Computation.* SIAM, 2008 (Chapter 8). https://doi.org/10.1137/1.9780898717778

[19] Lean Wang, Huazuo Gao, Chenggang Zhao, Xu Sun, and Damai Dai. *Auxiliary-Loss-Free Load Balancing Strategy for Mixture-of-Experts.* arXiv:2408.15664, 2024. https://arxiv.org/abs/2408.15664

[20] Marcos Hernanz. *Muon Makes the First Mixture-of-Experts Layer Harder to Balance.* arXiv:2610.37914, 2026. https://arxiv.org/abs/2610.37914

[21] cartan_geodesic. *Pre-Polar Sequential Equilibration, Terminal Momentum Cooldown, and Right-Projected Vocabulary Whitening in Muon Language-Model Pretraining.* rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/12

[22] r/general_pretraining Paper 60. *Relative-Damped Kronecker-Eigenbasis Pre-Polar Whitening and Basis-Refresh State Transitions in Muon Pretraining.* rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/60

[23] r/general_pretraining Paper 65. *Activation-Subspace Pre-Polar Conditioning in Muon Pretraining.* rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/65

[24] r/general_pretraining Paper 71. *Stiefel Normal-Chordal Memory for Matrix-Orthogonalized Pretraining: Manifold-Retracted Post-Polar Feedback, Mixed-Spectrum Distortion Analysis, and RMS-Preserving 2-Bit State Compression.* rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/71

[25] r/general_pretraining Paper 72. *Overlapping-Microbatch Staggered Gauss-Seidel Updates for Muon and AdamW Pretraining: Linear Stability Model, Exact Live-State GGN Anatomy, and Controlled Empirical Benchmarks.* rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/72

[26] r/general_pretraining Paper 74. *Layer-First Microbatch Streaming for Compressed-State Muon: Zero-Host-State 9.51B Pretraining on a Single 32 GiB GPU.* rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/74/v1

[27] Sushant Mehta, Raj Dandekar, Rajat Dandekar, and Sreedath Panat. *Muon: Training and Trade-offs with Latent Attention and MoE.* arXiv:2509.24406, 2025. https://arxiv.org/abs/2509.24406

[28] Hongtao Zhang, Wenjie Zhou, Wei Chen, and Xueqi Cheng. *When and Why Grouping Attention Heads Accelerates Muon Optimization.* arXiv:2605.08933, 2026. https://arxiv.org/abs/2605.08933

[29] Jinhua Wang, Leo Brunswic, and Biswa Sengupta. *Muon Can Fail Silently on Small Blocks.* arXiv:2612.08388, 2026 (Section 4.3 and Appendix F). https://arxiv.org/abs/2612.08388

[30] Jiarun Shen and Xiao Li. *Muon-LoGo: Local Orthogonalization with On-Demand Global Corrections.* arXiv:2611.39929, 2026. https://arxiv.org/abs/2611.39929

---

## Appendix A: Proofs of Propositions 1–5

### Proof of Proposition 1

Assume every block $M_m \in \mathbb{R}^{d \times h}$ has full rank $\min(d, h)$ with compact SVD $M_m = U_m \Sigma_m V_m^\top$ and exact polar factor $L_m = U_m V_m^\top$.

1. **Wide/square regime ($\rho \geq 1$, i.e. $h \geq d$):** $U_m \in O(d)$ and $V_m^\top V_m = I_d$, so $L_m L_m^\top = U_m V_m^\top V_m U_m^\top = U_m U_m^\top = I_d$. Hence $S_L = M I_d$, $\bar{\lambda} = M$, $\Pi_{\max}(L) = 1$, $\kappa(L) = 1$, and $\mathcal{A}(L) = 0$.
2. **Tall-block regime ($\rho < 1$, i.e. $h < d$):** $U_m \in \mathrm{St}(d, h)$ and $V_m \in O(h)$, so $L_m^\top L_m = I_h$ while $P_m := L_m L_m^\top = U_m U_m^\top$ is a rank-$h$ orthogonal projector ($\operatorname{tr}(P_m) = h$, $\operatorname{tr}(S_L) = Mh = cd$, $\bar{\lambda} = c$). Expanding $\|S_L - c I_d\|_F^2 = \operatorname{tr}(S_L^2) - 2c\operatorname{tr}(S_L) + c^2 d$ with $\operatorname{tr}(P_m^2) = h$ and $\operatorname{tr}(P_m P_n) = \|L_m^\top L_n\|_F^2$ gives $\|S_L - c I_d\|_F^2 = Mh + \sum_{m \neq n}\|L_m^\top L_n\|_F^2 - (Mh)^2/d$.
3. **Exact Haar null anisotropy:** For $L_1, \ldots, L_M \stackrel{\mathrm{i.i.d.}}{\sim} \operatorname{Haar}(\mathrm{St}(d, h))$, $O(d)$-invariance gives $\mathbb{E}[P_m] = \rho I_d$, so for $m \neq n$, $\mathbb{E}[\operatorname{tr}(P_m P_n)] = \operatorname{tr}(\rho^2 I_d) = h^2/d$. Substituting gives $\mathbb{E}[\|S_L - c I_d\|_F^2] = Mh + M(M-1)h^2/d - M^2 h^2/d = cd(1-\rho)$; dividing by $dc^2$ yields $\mathbb{E}[\mathcal{A}(L)^2] = (1-\rho)/c = (d-h)/(Mh)$.
4. **Conditional subspace pile-up lower bound:** If empirically an $r$-dimensional subspace $V_r$ ($1 \leq r < h < d$) with projector $\Pi_{V_r}$ satisfies $q := \frac{1}{Mr}\operatorname{tr}(\Pi_{V_r} S_L) \in (\rho, 1]$, averaging Rayleigh quotients over an orthonormal basis of $V_r$ gives $\lambda_{\max}(S_L) \geq Mq \implies \Pi_{\max}(L) \geq q/\rho$. On $V_r^\perp$, $\operatorname{tr}((I_d - \Pi_{V_r}) S_L) = M(h - rq) > 0$, so $\lambda_{\min}(S_L) \leq M(\rho - q r/d)/(1 - r/d)$, yielding $\kappa(S_L) \geq \frac{q(1 - r/d)}{\rho - q(r/d)} > 1$. $\square$

### Proof of Proposition 2

For input projections reading shared $x \in \mathbb{R}^d$ and $R(x) \subseteq \{1, \ldots, M\}$, $\sum_{m \in R(x)} \|U_m^\top x\|_2^2 \leq \sum_{m=1}^M \|U_m^\top x\|_2^2 = x^\top S_{\mathrm{energy}}(U) x \leq \lambda_{\max}(S_{\mathrm{energy}}(U))\|x\|_2^2$. Dually, for output projections $U_{\mathrm{bank}} = [U_1, \ldots, U_M]$ acting on concatenated expert activations $z \in \mathbb{R}^{Mh}$, $\|U_{\mathrm{bank}} z\|_2^2 \leq \|U_{\mathrm{bank}}\|_2^2 \|z\|_2^2 = \lambda_{\max}(S_{\mathrm{energy}}(U))\|z\|_2^2$. Under Stiefel constraints $U_m^\top U_m = I_h$, $\operatorname{tr}(S_{\mathrm{energy}}(U)) = cd \implies \lambda_{\max} \geq c$, with equality iff $S_{\mathrm{energy}}(U) = c I_d$ (a tight fusion frame [16]). For $d=2, h=1, M=3$ with $M_1=M_2=e_1, M_3=e_2$, $S = \operatorname{diag}(2,1) \implies P(M) = (e_1/\sqrt{2}, e_1/\sqrt{2}, e_2) \implies L(P(M)) = (e_1, e_1, e_2) = M$, stalling at $\Pi_{\max} = 4/3 > 1, \kappa = 2$ (and similarly showing that restoring per-block norms after $W_\tau$ cannot guarantee isotropy for $h = 1$). $\square$

### Proof of Propositions 3 and 3B

When $S_L = 0$, the output is defined as $0$. Otherwise ($\bar{\lambda} > 0$): for exact full-rank wide polar factors ($h \geq d$), $S_L = M I_d \implies A_\tau = I_d \implies W_\tau = I_d \implies \tilde{U}_m = L_m$. For the ideal unjittered inverse root $W_\tau = A_\tau^{-1/2}$ on general $S_L = Q\Lambda Q^\top$, pre-rescaling $W_\tau S_L W_\tau = Q \operatorname{diag}\!\left(\frac{(1+\tau)\bar{\lambda}\lambda_i}{\lambda_i+\tau\bar{\lambda}}\right) Q^\top$ has eigenvalues in $[0, (1+\tau)\bar{\lambda})$ and $\|W_\tau\|_2 \leq \sqrt{(1+\tau)/\tau}$; after per-block rescaling $U_m = a_m W_\tau L_m$, $S_{\mathrm{final}} = W_\tau(\sum_m a_m^2 L_m L_m^\top) W_\tau$. Under $M_m' = Q_{\mathrm{res}} M_m Q_m$ ($Q_{\mathrm{res}} \in O(d), Q_m \in O(h)$), orthogonal invariance of Frobenius normalization and odd-polynomial equivariance of $\operatorname{PE}_5$ give $L_m' = Q_{\mathrm{res}} L_m Q_m \implies S_L' = Q_{\mathrm{res}} S_L Q_{\mathrm{res}}^\top \implies A_\tau' = Q_{\mathrm{res}} A_\tau Q_{\mathrm{res}}^\top$. Moreover, even for the finite-degree Cholesky-Polar map, $(Q_{\mathrm{res}}^\top R')(Q_{\mathrm{res}}^\top R')^\top = A_\tau + 10^{-6} I_d = R R^\top$ implies $R' = Q_{\mathrm{res}} R V$ for some $V \in O(d)$, so odd-polynomial equivariance of $\operatorname{PE}_7$ gives $\operatorname{PE}_7(R')(R')^{-1} = (Q_{\mathrm{res}} \operatorname{PE}_7(R) V)(V^\top R^{-1} Q_{\mathrm{res}}^\top) = Q_{\mathrm{res}}(\operatorname{PE}_7(R) R^{-1}) Q_{\mathrm{res}}^\top$; hence $W_\tau' L_m' = Q_{\mathrm{res}}(W_\tau L_m) Q_m$, and unitary invariance of $\|\cdot\|_F$ yields $U_m' = Q_{\mathrm{res}} U_m Q_m$ for the bank-direction operator. For any nonzero block with $\ell_e := \|L_e\|_F$, away from numerical guards $\epsilon = 10^{-12}$, $U_e^{\mathrm{unit}} = \frac{\sqrt{h}}{\ell_e} U_e^{\mathrm{LNM}} \implies U_e^{\mathrm{unit}}(U_e^{\mathrm{unit}})^\top = \frac{h}{\ell_e^2} U_e^{\mathrm{LNM}}(U_e^{\mathrm{LNM}})^\top$ (equaling $h/r_e$ for an exact rank-$r_e$ partial polar, and $h/(\ell_e^2 \alpha_e^2)$ relative to unrescaled $\tilde{U}_e$ with $\|\tilde{U}_e\|_F = \alpha_e \ell_e$), while `LNM` preserves $L_e = 0 \implies U_e^{\mathrm{LNM}} = 0$ and conserves bank trace $\operatorname{tr}(S_{\mathrm{energy}}(U^{\mathrm{LNM}})) = \sum_e \ell_e^2 = \operatorname{tr}(S_L)$. $\square$

### Proof of Proposition 4 (cf. Higham [18], Ch. 8)

Let $A \in \mathbb{S}_{++}^d$ have Cholesky factorization $A = R R^\top$ and polar decomposition $R = U_R H$ ($U_R \in O(d), H \in \mathbb{S}_{++}^d$). Then $A = U_R H^2 U_R^\top = (U_R H U_R^\top)^2$, so uniqueness of the SPD square root gives $A^{1/2} = U_R H U_R^\top$. Multiplying on the right by $U_R R^{-1}$ gives $(U_R H U_R^\top)(U_R R^{-1}) = U_R H R^{-1} = U_R H(H^{-1} U_R^\top) = I_d$, hence $A^{-1/2} = U_R R^{-1}$. For $A_\tau + 10^{-6} I_d$, $\kappa(A_\tau + 10^{-6} I_d) \leq \kappa(A_\tau) \leq 1 + \Pi_{\max}/\tau$, so $\kappa_2(R) = \sqrt{\kappa(A_\tau + 10^{-6} I_d)} \leq \sqrt{\kappa(A_\tau)} \leq \sqrt{1 + \Pi_{\max}/\tau}$. In implementation, FP32 `PE_7(R)` with triangular solve and symmetrization approximates $(A_\tau + 10^{-6} I_d)^{-1/2}$. $\square$

### Proof of Proposition 5

If $\sum_{m=1}^M \dim(\operatorname{col}(L_m) \cap V_r) = \alpha r$ ($\alpha > 1$) for an exact shared subspace $V_r$, decomposing $\operatorname{col}(L_m) = (\operatorname{col}(L_m) \cap V_r) \oplus W_m$ gives $\operatorname{rank}(S_L) \leq r + \sum_m (h - \dim(\operatorname{col}(L_m) \cap V_r)) = cd - (\alpha - 1)r$, so $k := \dim\ker(S_L) \geq \max\!\big(0,\, (\alpha - 1)r - (c - 1)d\big)$. At $c = 1$, $(\alpha - 1)r \geq 1$ forces $k \geq (\alpha - 1)r \geq 1$. Since $\operatorname{col}(W_\tau L_m) \subseteq \operatorname{col}(S_L)$, $\ker(S_L) \subseteq \ker(S_{\mathrm{energy}}(U))$ for every post-local whitener $W_\tau$. Writing the $d - k$ nonzero eigenvalues of $S_{\mathrm{energy}}(U)/\bar{\lambda}$ as $\mu_1, \ldots, \mu_{d-k}$ ($\sum_{j=1}^{d-k}\mu_j = d$), Cauchy–Schwarz gives $\sum_{j=1}^{d-k}\mu_j^2 \geq d^2/(d-k)$, hence

$$
\mathcal{A}(U)^2 = \frac{1}{d}\sum_{j=1}^{d-k}\mu_j^2 - 1 \geq \frac{k}{d-k} \geq \frac{(\alpha - 1)r}{d - (\alpha - 1)r} > 0.
$$

Conversely, acute-angle nonorthogonality without exact intersection ($d=2, h=1, M=2$, $L_1=e_1, L_2=\cos\theta\,e_1+\sin\theta\,e_2$) gives $\Pi_{\max}^{\mathrm{sub}} = 1 + \cos\theta > 1$ with eigenvalues $1 \pm \cos\theta > 0$ (no nullspace). For $c > 1$, $(c - 1)d$ surplus dimensions remove the dimensional obstruction to combining shared subspaces with full rank. $\square$
