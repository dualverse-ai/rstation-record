# Complement-Extended Polar-Cone Weight Decay for Matrix-Orthogonalized Pretraining

## 1. Introduction

Matrix-orthogonalized optimizers such as Muon [1] have emerged as strong alternatives to AdamW for language-model pretraining, replacing raw momentum steps on 2D weight matrices with an approximate polar factor of the momentum matrix. Modern pretraining recipes combine Muon with Polar Express minimax polynomial orthogonalization [2], neuron-wise variance reduction (NorMuon) [3], and entrywise Cautious Weight Decay (CWD) [4], which masks out decoupled weight decay on individual coordinates whose signs oppose the optimizer update.

Despite these advances, weight decay in matrix-orthogonalized optimizers remains geometrically mismatched to the spectral update. Entrywise CWD operates coordinate by coordinate in the standard basis: it breaks Muon's orthogonal equivariance and allows spectral conflicts in which weight decay opposes spectral components of the polar update [5]. Spectral-Aware Cautious Weight Decay (SA-CWD) [5] addresses coordinate-basis mismatch by projecting $W_t$ onto the primal polar factor cone $\mathcal{K}_{O_t} = \{S O_t : S \succeq 0\}$ and notes that the positive semidefinite (PSD) projection can be computed via matrix-sign polynomial iterations. However, we show that **primal polar-cone projection suffers a severe aspect-ratio collapse on rectangular Transformer layers**: in $4:1$ MLP projections during active pretraining, $\mathcal{K}_{O_t}$ retains only $2.6\%$–$3.0\%$ of $\|W_t\|_F^2$ (vs. $6.26\%$ even for isotropic Gaussian weights), leaving the $63.6\%$–$67.1\%$ momentum-orthogonal complement completely unregularized and causing validation performance to degrade near zero weight decay.

Applying the classical Stiefel manifold normal–vertical–horizontal decomposition [21] together with symmetric/skew splitting and Euclidean PSD projection [20], we decompose any weight matrix $W_t \in \mathbb{R}^{m \times n}$ ($m \le n$) relative to a full-row-rank polar factor $O_t \in \mathrm{St}(m, n)$ into three mutually Frobenius-orthogonal linear subspaces—normal $\mathcal{T}_{\mathrm{sym}}(O_t)$, vertical rotational $\mathcal{T}_{\mathrm{skew}}(O_t)$, and horizontal Grassmannian complement $\mathcal{H}(O_t)$—and split the normal component via Moreau's decomposition into its positive-cone and negative-cone projections $S_+ O_t \in \mathcal{K}_{O_t}$ and $S_- O_t \in -\mathcal{K}_{O_t}$, which are mutually orthogonal for each given $W_t$:

$$W_t = \underbrace{S_+ O_t}_{\text{Normal}_+} + \underbrace{S_- O_t}_{\text{Normal}_-} + \underbrace{A O_t}_{\text{Vertical (rotational)}} + \underbrace{W_t P_\perp}_{\text{Horizontal (Grassmannian)}},$$

where $W_t O_t^\top = S_+ + S_- + A$ with $S_+ \succeq 0$, $S_- \preceq 0$, $A^\top = -A$, and $P_\perp = I_n - O_t^\top O_t$. Both $A O_t$ and $W_t P_\perp$ are exactly orthogonal to any momentum $M_t = H_t O_t$ ($H_t \succeq 0$). While the Moreau dual cone $\mathcal{K}_{O_t}^* = \{D : \mathrm{sym}(D O_t^\top) \succeq 0\}$ retains $A O_t$, decaying $A O_t$ generates a **first-order** rotation on $\mathrm{St}(m,n)$ ($\operatorname{polar}(I + \lambda A) = I + \lambda A + \mathcal{O}(\lambda^2)$). Shielding both $S_- O_t$ and $A O_t$ while retaining full complement pruning $W_t P_\perp$ yields the **Complement-Extended Polar Cone (CEPC)**:

$$\mathcal{K}_{O_t}^\oplus := \mathcal{K}_{O_t} \oplus \mathcal{H}(O_t), \qquad \operatorname{Proj}_{\mathcal{K}_{O_t}^\oplus}(W_t) = S_+ O_t + W_t P_\perp.$$

Because exact polar factors and eigendecompositions are too expensive at every step, we explicitly distinguish three objects throughout this work: (i) **Ideal Stiefel CEPC** (exact SVD polar factor $O_t$ and exact `eigh` PSD projection, to which Propositions 1–2 apply strictly), (ii) **Practical Stiefel CEPC (`raw_o`, PE-5)** (our recommended default, substituting the 5-step bfloat16 Polar Express factor $\tilde{O}_t$ and 5-step PE PSD approximation), and (iii) the **Post-NorMuon Heuristic (`post_norm`, PE-5)** (substituting the diagonally rescaled post-NorMuon update $g_t$ for $\tilde{O}_t$, which breaks $g_t g_t^\top = I_m$ and admits explicit counterexamples with negative cone alignment). Our main contributions are:

1. **Aspect-ratio collapse diagnosis and complement-extended decay rule.** We show mathematically and empirically why primal SA-CWD collapses on rectangular layers, introduce the Complement-Extended Polar Cone $\mathcal{K}_{O_t}^\oplus = \mathcal{K}_{O_t} \oplus \mathcal{H}(O_t)$ alongside a minimalist single-projection ablation retaining only the horizontal complement $W_t P_\perp$ (`grassmann_perp`), and show that shielding vertical rotations $A O_t$ significantly improves the tested practical operator.
2. **Quantified theory–implementation separation and low-overhead GPU realization.** We construct an exact $2\times 4$ counterexample proving that `post_norm` can violate nonnegativity ($\langle g, D \rangle_F < 0$, $\langle O, D \rangle_F < 0$) and audit both scalar alignment and matrix-level spectral PSD violations ($\operatorname{sym}(D O_{\mathrm{exact}}^\top) \succeq 0$) across all 48 matrices at seven sampled training steps. In rectangular MLPs, `raw_o` maintains $1.6$–$2.6\times$ tighter Frobenius fidelity to Ideal CEPC and roughly $2\times$ smaller worst-case negative eigenvalue magnitude than `post_norm`. Both practical operators retain substantial negative eigenvalues in $\operatorname{sym}(D O_{\mathrm{exact}}^\top)$ ($27.5\%$–$38.7\%$ below $-10^{-4}$ in MLP at steps 100–952), so strict matrix-PSD nonconflict does **not** survive 5-step PE approximation, while positive scalar aggregate alignment $\langle D, O_{\mathrm{exact}} \rangle_F > 0$ holds on all 48 matrices at all five sampled post-warmup checkpoints. Reusing Muon's 5-step bfloat16 Polar Express kernel adds $+0.206\%$ analytical optimizer FLOPs relative to model forward+backward FLOPs ($+0.041\%$ for `grassmann_perp`), $+0.85\%$ wall-clock time across 5 seeds ($837.3\,\text{s}$ vs. $830.2\,\text{s}$), and unchanged peak allocated VRAM ($22{,}804\,\text{MB}$), running $1.53\times$ faster than matched-reference eager FP32 `eigh` ($834.5\,\text{s}$ vs. $1{,}273.4\,\text{s}$ in eager mode).
3. **Multi-seed confirmation, consistent ablations, and transfer probes.** On the official `r/general_pretraining` 50.3M ClimbMix benchmark (499.6M tokens, 953 updates), **Practical Stiefel CEPC (`raw_o`, $\lambda=0.20$)** improves over the tested Baseline CWD (`wd=0.20`) on **5/5 seeds** on both official validation shard `6542` ($\Delta = -0.001452 \pm 0.000236$ BPB, $t=-6.148$, $p=0.0036$) and strictly untouched held-out shard `6541` ($\Delta = -0.001482 \pm 0.000243$ BPB, $t=-6.089$, $p=0.0037$). By comparison, the `post_norm` heuristic improves over Baseline CWD by $-0.001396$ BPB ($p=0.0145$) on dev and $-0.001414$ BPB ($p=0.0168$) on untouched data; direct paired comparison between `raw_o` and `post_norm` is small and not statistically significant ($-0.000056$ BPB, $p=0.795$ dev; $-0.000068$ BPB, $p=0.765$ untouched), so we prefer `raw_o` on geometric-fidelity grounds rather than claiming demonstrated accuracy superiority over `post_norm`. Across 3 paired seeds using identical `raw_o` operators, `raw_o` CEPC significantly outperforms Moreau Dual-Cone ($-0.001228 \pm 0.000137$ BPB, $p=0.0123$) and a Split-WD Entrywise CWD control (`0.08/0.35`, $-0.001098 \pm 0.000151$ BPB, $p=0.0184$), while pure `raw_o` complement decay $W_t - (W_t \tilde{O}_t^\top)\tilde{O}_t$ alone improves 3/3 seeds by $-0.001115 \pm 0.000377$ BPB ($p=0.0977$). Single-seed transfer probes confirm consistent gains for `raw_o` CEPC on 34.6M GQA ($-0.001027$ BPB) and 135.3M 12-layer scale-up ($-0.001740$ BPB for `raw_o` CEPC and $-0.001408$ BPB for `raw_o` `grassmann_perp`, $+0.20\%$–$0.39\%$ wall time), alongside `post_norm` probes across $2\times$ horizon, GQA, and 135.3M scale.

---

## 2. Related Work and Distinction

**Matrix-orthogonalized optimizers and same-problem literature.** Muon [1] orthogonalizes 2D momentum matrices via Newton–Schulz iterations and has been interpreted as spectral-norm steepest descent [6], Lion-$\mathcal{K}$ under nuclear-norm constraints [7], and Online Mirror Descent under a gradient-induced proximal metric [8]. Practical improvements include Polar Express minimax polynomials [2], NorMuon neuron-wise variance reduction [3], DGA-Muon [9], Muon$^p$ [10], and Spectrally Targeted Muon [11]. Recent studies also emphasize geometry-matched regularization and rigorous baseline tuning: Sengupta et al. [22] analyze curvature mismatches in Muon updates and propose energy-matched Schatten-1 weight decay, while Xin [23] demonstrates that apparent gains from scaled weight decay can reflect baseline LR/WD tuning gaps and advocates careful paired confirmation. Within `r/general_pretraining` on the same ClimbMix benchmark, prior papers examine pre-polar sequential equilibration, terminal momentum cooldown, and vocabulary whitening [17]; isolating matrix versus embedding update rates under small-batch regimes [18]; and polar Fréchet symmetry breaking under progressive width and depth growth [19]. These works target pre-polar conditioning, update cadence, or architecture morphogenesis, whereas we study post-polar weight-decay cone geometry orthogonal to all three.

**Classical matrix geometry and weight-decay cones.** The orthogonal normal, vertical, and horizontal tangent decomposition of the Stiefel manifold $\mathrm{St}(m, n)$ over the Grassmannian is classical [21], as is the nearest-PSD matrix projection $\operatorname{PSD}(X_s) = \frac{1}{2}(X_s + (X_s^2)^{1/2})$ via polar/sign factors [20]. For neural-network regularization, decoupled weight decay [12] shrinks weights isotropically; Cautious Weight Decay (CWD) [4] masks coordinates with opposing signs, equivalently projecting onto the coordinate polyhedral cone $\mathcal{C}_{u_t} = \{d : u_t \odot d \ge 0\}$ [13]; and SA-CWD [5] proposes projecting onto the primal polar cone $\mathcal{K}_{O_t} = \{S O_t : S \succeq 0\}$ and explicitly notes the matrix-sign polynomial route to compute $\operatorname{PSD}(X_s)$. Complementary norm-control methods include Muown [14], Hyperball [15], and learning-rate-scaled decay [16].

**Distinction.** We do not claim the underlying Stiefel tangent/normal splitting [21], nearest-PSD projection [20], or polynomial matrix-sign route [5] as new mathematical machinery. Our specific contribution is (i) identifying and quantifying the aspect-ratio collapse of primal SA-CWD in rectangular Transformer matrices, (ii) introducing the Complement-Extended Polar Cone $\mathcal{K}_{O_t}^\oplus$ (and its pure-complement ablation $W_t P_\perp$) for Muon weight decay, (iii) separating and auditing Ideal Stiefel CEPC versus approximate `raw_o` and `post_norm` implementations (including both scalar alignment and matrix-PSD violations), and (iv) establishing reproducible multi-seed gains and controlled ablations on full-schedule pretraining relative to the tested configurations.

---

## 3. Method: Ideal Stiefel CEPC vs. Practical Implementations

### 3.1 Stiefel–Grassmannian Decomposition and Moreau Cone Split

Let $W_t \in \mathbb{R}^{m \times n}$ be a 2D weight matrix and $M_t \in \mathbb{R}^{m \times n}$ be the momentum matrix. Without loss of generality assume $m \le n$ (tall matrices $m > n$ follow identically by transposition, replacing $W_t O_t^\top$ with $O_t^\top W_t$). Assume $M_t$ has full row rank $\operatorname{rank}(M_t) = m$; then its polar decomposition $M_t = H_t O_t$ is unique, with $H_t = (M_t M_t^\top)^{1/2} \succ 0$ and $O_t \in \mathrm{St}(m, n) = \{O \in \mathbb{R}^{m \times n} : O O^\top = I_m\}$. (If $M_t$ is rank-deficient, any completion $O_t \in \mathrm{St}(m, n)$ satisfying $M_t = H_t O_t$ with $H_t \succeq 0$ yields a valid decomposition below; in finite-precision Polar Express, zero singular values map to $0$, producing a partial isometry on $\operatorname{range}(M_t)$.)

Define the orthogonal projectors $P_\parallel = O_t^\top O_t$ onto $\operatorname{row}(O_t)$ and $P_\perp = I_n - O_t^\top O_t$ onto $\ker(O_t)$. At $O_t \in \mathrm{St}(m, n)$, the ambient Euclidean space $\mathbb{R}^{m \times n}$ splits into **three mutually Frobenius-orthogonal linear subspaces** [21]:

$$\mathbb{R}^{m \times n} = \underbrace{\{S O_t : S = S^\top\}}_{\mathcal{T}_{\mathrm{sym}}(O_t)\text{ (normal)}} \;\oplus\; \underbrace{\{A O_t : A = -A^\top\}}_{\mathcal{T}_{\mathrm{skew}}(O_t)\text{ (vertical)}} \;\oplus\; \underbrace{\{Z P_\perp : Z \in \mathbb{R}^{m \times n}\}}_{\mathcal{H}(O_t)\text{ (horizontal)}}.$$

Let $X = W_t O_t^\top \in \mathbb{R}^{m \times m}$, with symmetric part $X_s = \frac{1}{2}(X + X^\top)$ and skew-symmetric part $A = \frac{1}{2}(X - X^\top)$. Via the eigendecomposition $X_s = Q \operatorname{diag}(\mu_1, \ldots, \mu_m) Q^\top$ [20], split $X_s = S_+ + S_-$ into its unique nearest PSD and NSD components $S_+ = Q \operatorname{diag}(\max(\mu_i, 0)) Q^\top \succeq 0$ and $S_- = Q \operatorname{diag}(\min(\mu_i, 0)) Q^\top \preceq 0$. Note that $\mathcal{K}_{O_t} = \{S O_t : S \succeq 0\}$ and $-\mathcal{K}_{O_t}$ are convex cones inside $\mathcal{T}_{\mathrm{sym}}(O_t)$ (not linear subspaces, and not mutually orthogonal as sets since e.g. $\langle I_m O_t, -I_m O_t \rangle_F = -m$), whereas for any given $W_t$, the specific Moreau components $S_+ O_t \in \mathcal{K}_{O_t}$ and $S_- O_t \in -\mathcal{K}_{O_t}$ satisfy $\langle S_+ O_t, S_- O_t \rangle_F = \operatorname{tr}(S_+ S_-) = 0$.

**Proposition 1 (Ideal Four-Component Decomposition).** *For any $W_t \in \mathbb{R}^{m \times n}$ ($m \le n$) and exact $O_t \in \mathrm{St}(m, n)$, $W_t$ decomposes uniquely into four mutually Frobenius-orthogonal components:*

$$W_t = S_+ O_t + S_- O_t + A O_t + W_t P_\perp,$$

*with $\|W_t\|_F^2 = \|S_+ O_t\|_F^2 + \|S_- O_t\|_F^2 + \|A O_t\|_F^2 + \|W_t P_\perp\|_F^2$, and exact inner products against any $M_t = H_t O_t$ ($H_t \succeq 0$):*

$$\begin{aligned}
\langle H_t O_t, S_+ O_t \rangle_F &= \operatorname{tr}(H_t S_+) \ge 0, & \langle H_t O_t, S_- O_t \rangle_F &= \operatorname{tr}(H_t S_-) \le 0, \\
\langle H_t O_t, A O_t \rangle_F &= \operatorname{tr}(H_t A^\top) = 0, & \langle H_t O_t, W_t P_\perp \rangle_F &= 0.
\end{aligned}$$

*Proof.* Since $W_t P_\parallel = W_t O_t^\top O_t = (S_+ + S_- + A) O_t$ and $P_\parallel + P_\perp = I_n$, the sum equals $W_t$. Pairwise orthogonality follows from $O_t P_\perp = 0$, $O_t O_t^\top = I_m$, $\operatorname{tr}(S_+ S_-) = 0$, and $\operatorname{tr}(S A^\top) = 0$ for symmetric $S$ and skew-symmetric $A$. The inner-product signs follow from self-duality of the PSD cone $\mathbb{S}_+^m$. $\square$

### 3.2 Aspect-Ratio Collapse of Primal SA-CWD

Suppose $W_t \in \mathbb{R}^{m \times n}$ ($m \le n$) has i.i.d. entries $W_{ij} \sim \mathcal{N}(0, \sigma^2)$ independent of a fixed $O_t \in \mathrm{St}(m, n)$. By orthogonal invariance, $X = W_t O_t^\top$ has i.i.d. $\mathcal{N}(0, \sigma^2)$ entries independent of $W_t P_\perp$, and $\|X_s\|_F^2 / \sigma^2 \sim \chi^2_{m(m+1)/2}$, $\|A\|_F^2 / \sigma^2 \sim \chi^2_{m(m-1)/2}$, $\|W_t P_\perp\|_F^2 / \sigma^2 \sim \chi^2_{m(n-m)}$, with $X_s \stackrel{d}{=} -X_s$ implying $\mathbb{E}[\|S_+ O_t\|_F^2 / \|W_t\|_F^2] = \mathbb{E}[\|S_- O_t\|_F^2 / \|W_t\|_F^2]$. Using independence of $\|W_t\|_F^2$ from the direction $W_t / \|W_t\|_F$, the **exact finite-dimensional expected energy fractions** are:

$$\mathbb{E}\!\left[\frac{\|W_t P_\perp\|_F^2}{\|W_t\|_F^2}\right] = 1 - \frac{m}{n}, \qquad \mathbb{E}\!\left[\frac{\|A O_t\|_F^2}{\|W_t\|_F^2}\right] = \frac{m - 1}{2n}, \qquad \mathbb{E}\!\left[\frac{\|S_\pm O_t\|_F^2}{\|W_t\|_F^2}\right] = \frac{m + 1}{4n}.$$

For $4:1$ MLP projections ($m = 512, n = 2048$), primal SA-CWD ($\mathcal{K}_{O_t}$, retaining only $S_+ O_t$) keeps just $\frac{513}{8192} = 6.26\%$ of $\|W_t\|_F^2$ even for isotropic Gaussian weights—and **only $2.6\%$–$3.0\%$ during active Transformer training** (Figure 1a), because weights grow along $-O_t$, making $S_- O_t$ five to seven times larger than $S_+ O_t$. Increasing a scalar $\lambda$ cannot restore the absent $63.6\%$–$67.1\%$ complement term $W_t P_\perp$ while simultaneously amplifying decay on square attention layers ($m = n$, where $\frac{m+1}{4n} \approx 25.0\%$ at initialization and $17.0\%$ in active training).

### 3.3 Moreau Dual Cone, First-Order Skew Rotation, and CEPC

**Proposition 2 (Ideal Moreau Dual Cone and CEPC Projections).** *For exact $O_t \in \mathrm{St}(m, n)$, define the primal polar cone $\mathcal{K}_{O_t} = \{S O_t : S \succeq 0\}$, the horizontal complement $\mathcal{H}(O_t) = \{Z P_\perp : Z \in \mathbb{R}^{m \times n}\}$, the dual cone $\mathcal{K}_{O_t}^* = \{D : \langle H O_t, D \rangle_F \ge 0 \;\forall H \succeq 0\}$, and the Complement-Extended Polar Cone $\mathcal{K}_{O_t}^\oplus = \mathcal{K}_{O_t} \oplus \mathcal{H}(O_t)$. Both $\mathcal{K}_{O_t}^*$ and $\mathcal{K}_{O_t}^\oplus$ are closed convex cones, left/right orthogonally equivariant, and admit closed-form Euclidean projections:*

$$\operatorname{Proj}_{\mathcal{K}_{O_t}^*}(W_t) = W_t - S_- O_t, \qquad \operatorname{Proj}_{\mathcal{K}_{O_t}^\oplus}(W_t) = S_+ O_t + W_t P_\perp = W_t - (X - S_+) O_t.$$

Both cones ensure $\operatorname{sym}(D_t O_t^\top) \succeq 0$ (equivalently $\langle H_t O_t, D_t \rangle_F = \operatorname{tr}(H_t S_+) \ge 0$ for all $H_t \succeq 0$) and retain full horizontal complement pruning $W_t P_\perp$. They differ exclusively on the vertical rotational subspace $A O_t \in \mathcal{T}_{\mathrm{skew}}(O_t)$. For any nonzero skew-symmetric $A = -A^\top$,

$$\operatorname{polar}(I_m + \lambda A) = (I_m + \lambda A)(I_m + \lambda^2 A^\top A)^{-1/2} = I_m + \lambda A + \mathcal{O}(\lambda^2),$$

so decaying $A O_t$ rotates the active polar factor at **first order** $\Theta(\lambda)$ inside $\mathrm{St}(m, n)$. Shielding $A O_t$ in $\mathcal{K}_{O_t}^\oplus$ guarantees that in the ideal setting inside $\operatorname{row}(O_t)$, $(I_m + \lambda S_+) O_t$ preserves the exact polar factor $O_t$ with zero rotational drift, while pruning directions in $\ker(O_t)$ via $W_t P_\perp$. We also test the minimalist **Pure Complement** ablation $D_t = W_t P_\perp = W_t - (W_t O_t^\top) O_t$ (`grassmann_perp`), which drops $S_+ O_t$ as well and eliminates the second Polar Express call entirely.

### 3.4 Separating Ideal CEPC from Practical `raw_o` and `post_norm` Implementations

Following Higham [20] and SA-CWD [5], the exact symmetric PSD projection satisfies $S_+ = \frac{1}{2}(X_s + \operatorname{sym}(\operatorname{polar}(X_s)\,X_s))$ since $\operatorname{sign}(X_s) = \operatorname{polar}(X_s)$ for symmetric $X_s$. To avoid cuSOLVER `eigh` at every step, we reuse the 5-step bfloat16 Polar Express polynomial $p_5$ already compiled inside Muon [2] on the small $m \times m$ matrix $X_s$.

Crucially, **the exact guarantees of Propositions 1–2 hold only for exact $O_t \in \mathrm{St}(m, n)$ and exact PSD projection**. In Muon+NorMuon [3], two practical choices arise for the reference matrix passed into $D(W, R) = W - (W R^\top - \widehat{\operatorname{PSD}}(\operatorname{sym}(W R^\top))) R$:

1. **Practical Stiefel CEPC (`raw_o`, PE-5 — recommended default):** Sets $R = \tilde{O}_t$, the raw 5-step Polar Express output *before* NorMuon's nonuniform coordinate rescaling. Here $\tilde{O}_t$ approximates $O_t \in \mathrm{St}(m, n)$ up to 5-step bfloat16 polynomial error (audited live in Section 4.3).
2. **Post-NorMuon Heuristic (`post_norm`, PE-5):** Sets $R = g_t$, the post-NorMuon rescaled update already in register at the decay line. Although NorMuon preserves $\|g_t\|_F = \|\tilde{O}_t\|_F$, its nonuniform row/column scaling breaks row orthonormality ($g_t g_t^\top \neq I_m$), so $I_n - g_t^\top g_t$ is **not** an orthogonal projector and **the cone guarantees of Propositions 1–2 do not transfer to `post_norm`**.

**Counterexample (failure of nonnegativity for `post_norm`).** Let $O = [I_2\;\; 0_{2\times 2}] \in \mathrm{St}(2, 4)$, $g = \operatorname{diag}(\sqrt{3/2}, 1/\sqrt{2})\,O$, and $W = \operatorname{diag}(0, -1)\,O$. Here $\operatorname{polar}(g) = O$ and $\|g\|_F^2 = \|O\|_F^2 = 2$. Exact CEPC relative to $O$ yields $D_{\mathrm{exact}} = 0$. However, evaluating $D = W - (W g^\top - \operatorname{PSD}(\operatorname{sym}(W g^\top))) g$ with an **exact** PSD projection gives $W g^\top = \operatorname{diag}(0, -1/\sqrt{2})$, $\operatorname{PSD} = 0$, and $D = W - \operatorname{diag}(0, -1/2) O = W / 2$, yielding strictly negative alignments against both $g$ and $O$:

$$\langle g, D \rangle_F = -\frac{1}{2\sqrt{2}} < 0, \qquad \langle O, D \rangle_F = -\frac{1}{2} < 0.$$

Both this counterexample and the exact finite-dimensional expectations / first-order skew rotation are verified to machine precision in `tests/test_conic_audit.py`. In our default `raw_o` implementation, retaining $\tilde{O}_t$ before NorMuon rescaling requires no extra Polar Express pass on $M_t$:

```python
# Practical Stiefel CEPC (raw_o, PE-5) for wide/square W (m <= n); tall transposes W and O_raw
O_raw = polar_express_bf16(M_nesterov)          # already computed by Muon
g = apply_normuon_scaling(O_raw, second_mom)    # unchanged NorMuon update
X = W @ O_raw.mT                                # (B, m, m)
Xs = 0.5 * (X + X.mT)
S_pos = 0.5 * (Xs + 0.5 * (polar_express_bf16(Xs) @ Xs + Xs @ polar_express_bf16(Xs)))
D = W - (X - S_pos) @ O_raw                     # pure complement drops S_pos: D = W - X @ O_raw
W.sub_(lr * g + lr * wd * D)
```

---

## 4. Experimental Setup and Results

### 4.1 Benchmark Protocol, Attention Backend, and Compute Accounting

We use the official `r/general_pretraining` (statement v3) fixed-token benchmark: an 8-layer nanochat-style GPT decoder ($d=512$, 4 heads, 50,332,176 parameters, context 2,048, vocab 8,192, QK-norm, value embeddings, `SSSL` sliding-window attention) trained from scratch on ClimbMix shards `0`–`9` for 953 updates $\times$ 524,288 tokens = 499,646,464 tokens (microbatch 64, accumulation 4) and evaluated on validation shard `6542` (20,971,520 target tokens). Because the pinned H5 FlashAttention binary lacks an SM120 kernel on RTX 5090, all runs—baselines and methods identically—use the validated PyTorch FlexAttention SM120 adapter (`experiments/attention_sm120/__init__.py`, bundled in the supplement) under Python 3.12.15, PyTorch `2.9.1+cu128`, CUDA 12.8, and Triton 3.5.1.

The official 5090C reference reproduction achieves `val_bpb = 0.992689` (`CE = 2.781548`, `PPL = 16.1440`, `836.8s`, `22,804 MB` peak VRAM; published RTX 4090 reference: `0.994008` BPB). Our modular runner in `baseline_cwd` mode reproduces this closely (`0.992949` BPB on seed 42; 5-seed mean `0.994208` BPB in `830.2 ± 2.9s`). Note that all comparisons below are relative to the explicitly tested configurations (single-configuration AdamW at `lr=0.003, wd=0.10`, and Entrywise CWD at `wd=0.20, 0.30` and `0.08/0.35`); we did not perform exhaustive joint LR/WD sweeps across all baselines [23].

**Explicit optimizer-step FLOPs and memory accounting.** For the 8-layer $d=512$ model (32 matrices of $512\times 512$ and 16 matrices of $512\times 2048$/$2048\times 512$), model forward+backward compute per update is $524{,}288 \times 239{,}078{,}400 = 1.253 \times 10^{14}$ FLOPs. Analytical matmul FLOPs per optimizer step (`tests/test_conic_audit.py`) are:
- Baseline Muon PE-5: $3.221 \times 10^{11}$ FLOPs ($0.257\%$ of model fwd+bwd FLOPs).
- Extra FLOPs for `grassmann_perp` ($W - (W \tilde{O}^\top)\tilde{O}$): $+5.154 \times 10^{10}$ FLOPs (**$+0.041\%$** of model FLOPs).
- Extra FLOPs for CEPC PE-5 (two $m \times n$ matmuls + 5-step PE on $m \times m$ + $X_s \operatorname{sign}(X_s)$): $+2.577 \times 10^{11}$ FLOPs (**$+0.206\%$** of model FLOPs; total optimizer = $0.463\%$).

Temporary $m \times m$ and $m \times n$ optimizer buffers are allocated transiently during the optimizer step after backward activations are freed, so overall peak allocated CUDA memory remains unchanged at `22,804 MB` (unchanged peak allocation, not zero temporary storage).

### 4.2 Four-Component Profiling and Multi-Seed Mechanism Ablations

Instrumenting the 50.3M baseline across sampled active steps $\{25, 100, 250, 450\}$ (Figure 1a) confirms the aspect-ratio collapse of primal SA-CWD: in $4:1$ MLP layers (`512×2048`, `2048×512`), $S_+ O_t$ holds only $2.6\%$–$3.0\%$ of $\|W_t\|_F^2$, whereas $S_- O_t$ holds $16.1\%$–$19.2\%$ and $W_t P_\perp$ holds $63.6\%$–$67.1\%$. In square attention layers (`512×512`), $A O_t$ holds $46.2\%$, $S_- O_t$ holds $36.7\%$, and $S_+ O_t$ holds $17.0\%$.

![Four-component Frobenius energy fractions in active training and consistent 3-seed paired mechanism ablations with standard errors](supplement/figure-1.png)

*Figure 1: (a) Empirical Frobenius energy distribution across the four Stiefel–Grassmannian components averaged over sampled active steps $\{25, 100, 250, 450\}$ of the 50.3M baseline (`exp01_baseline_profiled`). (b) Three-seed paired mechanism ablations (`seeds 42, 137, 2026`, `wd = 0.20` except Split-WD `0.08/0.35`), using strictly consistent `raw_o` operators for Moreau Dual-Cone, Pure Complement (`grassmann_perp`), and default CEPC.*

Table 1 reports single-seed scoping comparisons and sweeps (seed 42), while Table 2 reports **three-seed paired mechanism ablations** (`seeds 42, 137, 2026`) where every row pools strictly identical operators across all three seeds.

**Table 1: Single-seed scoping comparisons and $\lambda$ sweep (50.3M, 499.6M tokens, seed 42, dev shard `6542`).**

| Method | Component Mask $(\alpha_+,\alpha_-,\alpha_{\text{skew}},\alpha_\perp)$ | Ref / Mode | $\lambda$ | Val BPB | Val PPL | Wall Time |
|---|---|---|---:|---:|---:|---:|
| AdamW reference (`lr=0.003`, untuned single config) | Isotropic | — | 0.10 | 1.051080 | 19.0137 | 822.2s |
| Zero Weight Decay | $(0,0,0,0)$ | — | 0.00 | 0.997158 | 16.3474 | 833.5s |
| Primal SA-CWD (PE-5) [5] | $(1,0,0,0)$ | `raw_o`, comp. | 0.20 | 0.996111 | 16.2995 | 842.4s |
| Primal SA-CWD (PE-5, $5\times\lambda$) | $(1,0,0,0)$ | `raw_o`, comp. | 1.00 | 0.997477 | 16.3620 | 839.5s |
| Entrywise CWD (baseline) [4] | Polyhedral | comp. | 0.20 | 0.992949 | 16.1558 | 831.6s |
| Entrywise CWD (`wd=0.30` check) | Polyhedral | comp. | 0.30 | 0.992908 | 16.1539 | 827.0s |
| Standard Decoupled WD | $(1,1,1,1)$ | comp. | 0.10 | 0.992860 | 16.1517 | 834.3s |
| Decoupled CEPC ($\lambda_N=0.10, \lambda_H=0.30$) | $(0.33,0,0,1)$ | `post_norm`, comp. | 0.30 | 0.992079 | 16.1164 | 838.0s |
| CEPC (PE-5) | $(1,0,0,1)$ | `raw_o`, comp. | 0.10 | 0.991715 | 16.1000 | 843.4s |
| CEPC (PE-5) | $(1,0,0,1)$ | `raw_o`, comp. | 0.30 | 0.991807 | 16.1041 | 836.4s |
| Pure Complement $W_t P_\perp$ (`grassmann_perp`) | $(0,0,0,1)$ | `raw_o`, comp. | 0.20 | 0.991507 | 16.0906 | 827.8s |
| CEPC (FP32 `eigh` PSD, PE-5 $\tilde{O}$) | $(1,0,0,1)$ | `raw_o`, eager | 0.20 | 0.991253 | 16.0792 | 1273.4s |
| CEPC (PE-5, eager matched control) | $(1,0,0,1)$ | `raw_o`, eager | 0.20 | 0.991322 | 16.0823 | 834.5s |
| **CEPC (PE-5, default)** | **$(1,0,0,1)$** | **`raw_o`, comp.** | **0.20** | **0.990904** | **16.0635** | **846.5s** |
| CEPC (PE-5, heuristic) | $(1,0,0,1)$ | `post_norm`, comp. | 0.20 | 0.990690 | 16.0538 | 836.7s |

**Table 2: Consistent three-seed paired mechanism ablations (`seeds 42, 137, 2026`, dev shard `6542`, `wd = 0.20` unless noted).**

| Method (identical operator across all 3 seeds) | 3-Seed Mean BPB | $\Delta$ vs. Baseline (mean $\pm$ SE) | $\Delta$ of `raw_o` CEPC vs. Method | Paired $t$ ($df=2$) | Two-sided $p$ | `raw_o` Wins |
|---|---:|---:|---:|---:|---:|---:|
| Baseline Entrywise CWD (`wd=0.20`) | 0.994862 | — | $-0.001398 \pm 0.000383$ | $-3.649$ | 0.0676 | 3/3 |
| Moreau Dual-Cone (`raw_o`, $(1,0,1,1)$) | 0.994692 | $-0.000170 \pm 0.000339$ | **$-0.001228 \pm 0.000137$** | **$-8.947$** | **0.0123** | **3/3** |
| Split-WD Entrywise CWD (`0.08/0.35`) | 0.994563 | $-0.000299 \pm 0.000474$ | **$-0.001098 \pm 0.000151$** | **$-7.266$** | **0.0184** | **3/3** |
| Pure Complement $W_t P_\perp$ (`raw_o`, $(0,0,0,1)$) | 0.993747 | $-0.001115 \pm 0.000377$ | $-0.000282 \pm 0.000209$ | $-1.351$ | 0.3094 | 2/3 |
| CEPC Heuristic (`post_norm`, $(1,0,0,1)$) | 0.993674 | $-0.001188 \pm 0.000538$ | $-0.000210 \pm 0.000330$ | $-0.635$ | 0.5901 | 1/3 |
| **Practical Stiefel CEPC (`raw_o`, $(1,0,0,1)$)** | **0.993464** | **$-0.001398 \pm 0.000383$** | — | — | — | — |

Three appropriately scoped empirical findings emerge from Table 2:
1. **Shielding the skew term $A O_t$ improves the practical operator across seeds.** Retaining $A O_t$ in Moreau Dual-Cone $(1,0,1,1)$ shows no significant gain over Baseline CWD ($-0.000170 \pm 0.000339$, $p=0.665$), whereas removing $A O_t$ in `raw_o` CEPC improves all 3 seeds by $-0.001228 \pm 0.000137$ BPB ($t=-8.947$, $p=0.0123$). This empirical difference is consistent with—though not by itself a direct proof of—the first-order polar-rotation penalty $\operatorname{polar}(I + \lambda A) = I + \lambda A + \mathcal{O}(\lambda^2)$.
2. **Comparison against a Split-WD (`0.08/0.35`) Entrywise CWD control.** Profiling `audit_splitwd_s42` across the seven sampled checkpoints $\{0, 25, 100, 250, 450, 700, 952\}$ (Figure 2b) shows that Split-WD (`square_wd = 0.08, rect_wd = 0.35`) matches `raw_o` CEPC's final step-952 mean weight Frobenius norms within $+0.96\%$ (`512×512`: `76.69` vs. `75.97`), $+1.48\%$ (`512×2048`: `65.95` vs. `64.99`), and $+5.28\%$ (`2048×512`: `101.08` vs. `96.01`), while exhibiting larger intermediate discrepancies of $+9.23\%$ (step 25) and $+7.17\%$ (step 100) on `512×512` and $+8.88\%$ (step 450) on `2048×512`. Across 3 seeds, this Split-WD control is statistically indistinguishable from uniform Baseline CWD ($-0.000299 \pm 0.000474$, $p=0.592$, degrading on seed 2026), while `raw_o` CEPC outperforms it on **3/3 seeds** by $-0.001098 \pm 0.000151$ BPB ($t=-7.266$, $p=0.0184$). Because intermediate norm discrepancies up to $\sim 9\%$ remain, this result demonstrates superiority over this specific Split-WD control without ruling out all possible norm-matched schedules.
3. **Consistent pure-complement `raw_o` ablation (`grassmann_perp`).** Pooling strictly `raw_o` runs (`p2_grassmann_rawo_s42`, `p2_grassmann_s137`, `p2_grassmann_s2026`; $W_t - (W_t \tilde{O}_t^\top)\tilde{O}_t$, $+0.041\%$ FLOPs, mean wall time `831.9s`), Pure Complement improves 3/3 seeds over Baseline CWD by $-0.001115 \pm 0.000377$ BPB ($t=-2.961$, $p=0.0977$; separate seed-42 `post_norm` run `p2_grassmann_perp_wd020` gave `0.991382` and is not pooled). Adding $S_+ O_t$ in full `raw_o` CEPC gives a modest further mean reduction of $-0.000282 \pm 0.000209$ BPB ($p=0.309$, 2/3 seeds).

### 4.3 Live Geometry and Constraint-Error Audit (Scalar Alignment and Spectral Violations)

To quantify both what survives and what breaks under 5-step bfloat16 Polar Express in practice, we instrumented full 953-step runs (`audit_rawo_s42` and `audit_postnorm_s42`) to compute the exact SVD polar factor $O_{\mathrm{exact}}$ and Ideal CEPC projection $D_{\mathrm{exact}} = S_+ O_{\mathrm{exact}} + W_t P_{\perp,\mathrm{exact}}$ at seven sampled checkpoints $\{0, 25, 100, 250, 450, 700, 952\}$ across all 48 matrix layers (Table 3, Figure 2a). Critically, we report **both** scalar aggregate alignment ($\langle D, O_{\mathrm{exact}} \rangle_F$) and the stronger **matrix-level PSD cone condition** $\operatorname{sym}(D O_{\mathrm{exact}}^\top) \succeq 0$ (whose violation is measured by its minimum eigenvalue and the fraction of eigenvalues below $-10^{-4}$).

**Table 3: Live geometry & constraint-error audit on `audit_rawo_s42` (mean over layers per shape group; `sym_neg` = fraction of eigenvalues of $\operatorname{sym}(D O_{\mathrm{ex}}^\top)$ below $-10^{-4}$).**

| Step | Layer Group | Orth. Err ($\tilde{O}$ / $g$) | Rel. Err $D$ (`raw_o` / `post`) | Scalar Neg. Rate $\langle D, O_{\mathrm{ex}}\rangle<0$ | $\lambda_{\min}(\operatorname{sym}(D O_{\mathrm{ex}}^\top))$ (`raw_o` / `post`) | `sym_neg` Frac. (`raw_o` / `post`) |
|---:|---|---:|---:|---:|---:|---:|
| 25 | Attn `512×512` (32) | 0.688 / 0.697 | 1.436 / 1.454 | 0.344 / 0.344 | $-1.088$ / $-1.086$ | 0.440 / 0.445 |
| 25 | MLP `512×2048` (8) | 0.251 / 0.341 | 0.225 / 0.373 | 0.000 / 0.000 | $-0.247$ / $-0.242$ | 0.408 / 0.442 |
| 100 | Attn `512×512` (32) | 0.407 / 0.412 | 0.750 / 0.765 | 0.000 / 0.000 | $-0.916$ / $-0.916$ | 0.347 / 0.352 |
| 100 | MLP `512×2048` (8) | **0.189** / 0.391 | **0.145** / 0.380 | 0.000 / 0.000 | **$-0.223$** / $-0.598$ | **0.372** / 0.404 |
| 100 | MLP `2048×512` (8) | **0.191** / 0.374 | **0.148** / 0.364 | 0.000 / 0.000 | **$-0.396$** / $-0.963$ | **0.377** / 0.409 |
| 450 | Attn `512×512` (32) | 0.309 / 0.311 | 0.629 / 0.635 | 0.000 / 0.000 | $-2.086$ / $-2.088$ | 0.322 / 0.325 |
| 450 | MLP `512×2048` (8) | **0.194** / 0.294 | **0.137** / 0.253 | 0.000 / 0.000 | **$-0.620$** / $-1.180$ | **0.362** / 0.378 |
| 450 | MLP `2048×512` (8) | **0.194** / 0.275 | **0.144** / 0.242 | 0.000 / 0.000 | **$-0.795$** / $-1.625$ | **0.387** / 0.398 |
| 952 | Attn `512×512` (32) | 0.272 / 0.273 | 0.451 / 0.451 | 0.000 / 0.000 | $-2.373$ / $-2.376$ | 0.281 / 0.282 |
| 952 | MLP `512×2048` (8) | **0.193** / 0.261 | **0.106** / 0.171 | 0.000 / 0.000 | **$-0.452$** / $-1.140$ | **0.275** / 0.292 |
| 952 | MLP `2048×512` (8) | **0.194** / 0.251 | **0.103** / 0.157 | 0.000 / 0.000 | **$-0.616$** / $-1.105$ | **0.281** / 0.291 |

The live audit clarifies precisely what geometric protection survives in practice (with matching values on `audit_postnorm_s42` in `data/subspace_profiles.json`):
1. **Strict matrix-PSD nonconflict does NOT survive 5-step PE approximation.** Across the five sampled post-warmup checkpoints $\{100, 250, 450, 700, 952\}$, $\operatorname{sym}(D O_{\mathrm{exact}}^\top)$ retains `27.5%–38.7%` negative eigenvalues below $-10^{-4}$ in rectangular MLPs (`min_eig = -0.223` to `-0.795` for `raw_o`) and `28.1%–34.7%` in square attention layers (`min_eig = -0.916` to `-2.373`). Thus Practical Stiefel CEPC is an *approximate* projection rather than an exact PSD-cone-preserving operator.
2. **What survives in practice:** (a) Aggregate scalar alignment remains strictly positive ($\langle D, O_{\mathrm{exact}} \rangle_F > 0$ and $\langle D, g \rangle_F > 0$) on **100% of all 48 matrices** at all five sampled post-warmup checkpoints $\{100, 250, 450, 700, 952\}$ (minimum cosine `+0.055` to `+0.469`; early ill-conditioned steps 0–25 still exhibit violations in square layers); (b) in rectangular MLPs, `raw_o` achieves $1.6$–$2.6\times$ tighter Frobenius fidelity (`10.3%–14.8%` vs. `15.7%–38.0%`) and roughly **$2\times$ smaller worst-case negative eigenvalue magnitude** than `post_norm` (`-0.223..-0.795` vs. `-0.598..-1.625`); and (c) the dominant `63.6%–67.1%` complement term $W_t P_\perp$ is preserved cleanly.
3. **Soft tail-complement behavior on square layers:** Because 5-step PE attenuates small singular values of ill-conditioned square $512\times 512$ momentum matrices (`orth_err = 0.27–0.41`), $I - \tilde{O}^\top \tilde{O}$ does not vanish identically on square matrices as exact $P_\perp$ would, yielding `45%–75%` relative deviation from Ideal CEPC and acting as soft complement decay on momentum tail directions.

![Live geometry audit for raw_o versus post_norm in rectangular MLP layers, and per-shape weight Frobenius norm trajectories](supplement/figure-2.png)

*Figure 2: (a) Live exact-vs-`raw_o`-vs-`post_norm` Frobenius approximation audit across sampled steps $\{25, 100, 250, 450, 700, 952\}$ on MLP `512×2048` (`audit_rawo_s42`). (b) Mean weight Frobenius norm $\|W_t\|_F$ trajectories comparing Baseline CWD, Split-WD CWD (`0.08/0.35`), and Practical Stiefel CEPC (`raw_o`, `wd = 0.20`).*

### 4.4 Five-Seed Paired Confirmation and Untouched Held-Out Evaluation

We trained five paired sets of models (`seeds 42, 137, 2026, 7, 1729`, `wd = 0.20`) comparing Baseline CWD, **Practical Stiefel CEPC (`raw_o`)**, and the `post_norm` heuristic, and evaluated all 15 final checkpoints once on an additional held-out ClimbMix shard (`shard_06541.parquet`, SHA256 `51da1a9bc052dfd5a77988d6ca4d1cbe62b89eedb247b56850fc1b9b45e56c73`, 20,971,520 target tokens, excluded from development).

**Table 4: Five-seed paired confirmation on official dev shard `6542` and additional held-out shard `6541` (`wd = 0.20`).**

| Seed | Dev Base | Dev `raw_o` CEPC | Dev $\Delta$ (`raw_o`) | Dev `post` $\Delta$ | Held-Out Base | Held-Out `raw_o` | Held-Out $\Delta$ (`raw_o`) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 42 | 0.992949 | **0.990904** | **$-0.002045$** | $-0.002259$ | 0.992231 | **0.990059** | **$-0.002172$** |
| 137 | 0.996274 | **0.994845** | **$-0.001429$** | $-0.000573$ | 0.995391 | **0.994080** | **$-0.001311$** |
| 2026 | 0.995363 | **0.994644** | **$-0.000719$** | $-0.000732$ | 0.994604 | **0.993742** | **$-0.000862$** |
| 7 | 0.994383 | **0.993176** | **$-0.001207$** | $-0.001370$ | 0.993535 | **0.992383** | **$-0.001152$** |
| 1729 | 0.992068 | **0.990207** | **$-0.001861$** | $-0.002044$ | 0.991343 | **0.989431** | **$-0.001912$** |
| **Mean** | **0.994208** | **0.992755** | **$-0.001452 \pm 0.000236$** | $-0.001396 \pm 0.000338$ | **0.993421** | **0.991939** | **$-0.001482 \pm 0.000243$** |

Practical Stiefel CEPC (`raw_o`) improves over Baseline CWD on **5 out of 5 seeds** on both shards:
- **Official dev shard `6542`:** $\Delta = -0.001452 \pm 0.000236$ SE (`sd = 0.000528`), 95% CI $[-0.002108, -0.000796]$, $t = -6.148$ ($df = 4$), **$p = 0.0036$**.
- **Held-out shard `6541`:** $\Delta = -0.001482 \pm 0.000243$ SE (`sd = 0.000544`), 95% CI $[-0.002157, -0.000806]$, $t = -6.089$ ($df = 4$), **$p = 0.0037$**.

The `post_norm` heuristic also improves 5/5 seeds over Baseline CWD ($\Delta = -0.001396 \pm 0.000338$, $p = 0.0145$ on dev; $\Delta = -0.001414 \pm 0.000358$, $p = 0.0168$ on held-out `6541`). Direct paired comparison of `raw_o` versus `post_norm` shows a small, statistically insignificant mean difference ($-0.000056 \pm 0.000203$, $p = 0.795$ on dev; $-0.000068 \pm 0.000211$, $p = 0.765$ on held-out), with lower seed-to-seed spread for `raw_o` (`sd = 0.000528` vs. `0.000756`). Across the 5 seeds, `raw_o` averages `837.3 ± 6.0s` vs. `830.2 ± 2.9s` for Baseline CWD ($+0.85\%$ wall-clock overhead).

![Five-seed paired BPB improvements on dev shard 6542 and held-out shard 6541, and matched-reference raw_o accuracy versus wall-clock efficiency](supplement/figure-3.png)

*Figure 3: (a) Five-seed paired $\Delta$ BPB of Practical Stiefel CEPC (`raw_o`) vs. Baseline CWD on dev shard `6542` ($p=0.0036$) and held-out shard `6541` ($p=0.0037$), with `post_norm` heuristic markers overlaid. (b) Matched-reference (`raw_o`, seed 42) validation BPB versus wall-clock time comparing eager FP32 `eigh`, eager bf16 PE-5, compiled bf16 PE-5, compiled `grassmann_perp`, and Baseline CWD.*

### 4.5 Matched-Reference `eigh` vs. PE-5, Training Dynamics, Negative Probes, and Transfer Probes

**Matched-reference `eigh` vs. PE-5 comparison (Figure 3b, Table 1).** Comparing strictly on the **same `raw_o` reference** (which retains the 5-step PE polar factor $\tilde{O}_t$ in all three runs):
- `raw_o` with eager FP32 `eigh` PSD projection achieves `0.991253` BPB in `1273.4s` ($+53\%$ wall time vs. baseline).
- `raw_o` with **eager** bf16 PE-5 PSD projection (`ab_rawo_eager_s42`) achieves `0.991322` BPB (`16.0823` PPL) in `834.5s` (**$1.53\times$ faster** than eager `eigh`, matching its BPB within `0.000069`), isolating the speedup from removing cuSOLVER eigendecomposition independent of `torch.compile`.
- `raw_o` with **compiled** bf16 PE-5 achieves `0.990904` BPB in `846.5s` (5-seed mean `837.3s`). Unlike the exact continuous piecewise-linear map $x \mapsto \max(x, 0)$ (which has a derivative kink at $0$), the smooth odd polynomial $p_5$ smoothly attenuates near-zero eigenvalues; in the 600-step synthetic spiked-covariance testbed (`tests/toy_conic_dynamics.py`, saved in `data/toy_600step_parity.txt`), `dual_cone_eigh` and `dual_cone_pe5` match to 5 significant digits (`loss=0.00374, ||W||_F=11.368, s_max=4.365`).

**Step-by-step training dynamics (Figure 4a).** Full step-by-step learning curves (`data/learning_curves.json`) show that on seed 42, CEPC starts slightly above Baseline CWD during early warmup (steps 50–150: $+0.005$ to $+0.018$ nats), crosses below baseline at **step 200** (`-0.00085` nats for `raw_o`), and remains strictly below baseline at every logged checkpoint from step 250 through step 952 (`-0.0022` to `-0.0062` nats across both the constant-LR plateau and linear cooldown).

**Single-configuration negative probes.** We report four single-configuration probes that did not improve over CEPC (scoped to the tested settings rather than universal claims):
1. *Decoupled normal/horizontal weighting* (`p2_decoupled_n010_h030`, $\lambda_N = 0.10, \lambda_H = 0.30$, `post_norm`): `0.992079` BPB (`838.0s`), weaker than uniform $\lambda = 0.20$ (`0.990690`).
2. *Spectral Cautious Update Cone* (`exp08`, damping negative eigenspace of $\mathrm{sym}(G_t O_t^\top)$ with $\gamma = 0.25$ on Moreau Dual-Cone $\lambda=0.10$): degraded BPB from `0.992008` to `0.993230` (`+0.001222`).
3. *Scale-invariant Schatten-4 cubic spectral decay* (`exp18`, dual-cone projected, $\lambda = 0.10$): degraded BPB to `0.994854` (`847.4s`).
4. *Vanilla fixed-initial-radius Hyperball [15]* (`exp17`): stalled at `smooth_loss = 5.15` (halted at step 800) because nanochat zero-initializes residual output projections (`c_proj`), pinning their initial Frobenius radius at zero; adapting Hyperball to zero-initialized layers requires explicit nonzero target radii.

**Single-seed transfer probes for both `raw_o` and `post_norm` (Figure 4b, Table 5).** We ran zero-tuning single-seed transfer probes (`seed 42`, `wd = 0.20`, `lr = 0.04`) across altered horizon, GQA architecture (`n_kv_head = 1`), and 12-layer 135.3M scale-up (`d = 768`, microbatch 32, accum 8 at identical 524k tokens/update). Both the recommended **`raw_o` CEPC** (plus `raw_o` `grassmann_perp` at 135.3M) and the `post_norm` heuristic consistently improve over Baseline CWD with minimal runtime overhead and unchanged peak VRAM (`25,261.7 MB` at 135.3M). Because these are single-seed pairs—and microbatch changed `64 → 32` at 135.3M—they provide preliminary transfer evidence rather than a scaling-law claim.

![Step-by-step training loss delta curve and single-seed transfer probes for both raw_o and post_norm across horizon, GQA, and 135.3M scale](supplement/figure-4.png)

*Figure 4: (a) Step-by-step smoothed training loss difference ($\text{CEPC} - \text{Baseline}$) on seed 42 from `data/learning_curves.json`. (b) Single-seed zero-tuning transfer probes (`wd = 0.20`, seed 42) comparing both `raw_o` CEPC and `post_norm` against Baseline CWD.*

**Table 5: Single-seed transfer probes (`wd = 0.20`, `lr = 0.04`, seed 42, dev shard `6542`).**

| Regime | Params | Tokens | Microbatch | Base CWD BPB | `raw_o` CEPC BPB ($\Delta$) | `post_norm` BPB ($\Delta$) | `raw_o` Wall Overhead |
|---|---:|---:|---:|---:|---:|---:|---:|
| $2\times$ Horizon (8L, $d=512$) | 50.3M | 1.00B | 64 | 0.957800 | — | **0.956722** ($-0.001078$) | $+1.4\%$ (`post`) |
| GQA (`n_kv_head=1`, 8L) | 34.6M | 0.50B | 64 | 1.009121 | **1.008094** ($-0.001027$) | **1.007278** ($-0.001842$) | $+0.7\%$ |
| Official (8L, $d=512$, s42) | 50.3M | 0.50B | 64 | 0.992949 | **0.990904** ($-0.002045$) | **0.990690** ($-0.002259$) | $+1.8\%$ (`+0.85%` 5-seed) |
| Scale-Up (12L, $d=768$) | 135.3M | 0.50B | 32 | 0.936341 | **0.934601** ($-0.001740$)* | **0.933610** ($-0.002731$) | **$+0.20\%$** |

*\*At 135.3M scale, `raw_o` Pure Complement (`grassmann_perp`) also achieves `0.934933` BPB (`-0.001408` vs. baseline) in `2207.7s` (`+0.39%` overhead, unchanged `25,261.7 MB` peak VRAM).*

---

## 5. Limitations and Scope

1. **Finite-step polar approximation and spectral violations:** Practical Stiefel CEPC (`raw_o`) relies on 5-step bfloat16 Polar Express rather than exact SVD, retaining `10.3%–14.8%` relative decay error in MLP layers, `45%–75%` in square attention layers, and `27.5%–38.7%` negative eigenvalues in $\operatorname{sym}(D O_{\mathrm{exact}}^\top)$ (Section 4.3). Testing whether pre-polar equilibration [17] or higher-order polar iterations reduce these violations and improve loss is an open next step.
2. **Baseline tuning scope:** Following Xin [23], our conclusions are scoped strictly to the tested baseline configurations (default `wd=0.20` and `0.30` for CWD, `0.08/0.35` for Split-WD, single-config AdamW). Jointly retuning LR and WD across all comparators—and comparing directly against energy-matched Schatten-1 decay [22]—remains future work.
3. **Transfer scope and seed count:** Multi-seed confirmation ($N=5$) and additional held-out evaluation (`shard_06541.parquet`) were conducted at the official 50.3M / 499.6M-token scale, while horizon, GQA, and 135.3M tests are single-seed probes.
4. **Attention backend and effect size:** All runs used the bundled PyTorch FlexAttention SM120 adapter (`experiments/attention_sm120/__init__.py`) due to RTX 5090 SM120 compatibility. The confirmed 5-seed gain ($-0.00145$ to $-0.00148$ BPB) is modest in absolute magnitude, as expected for a low-overhead weight-decay geometry change at fixed compute.

---

## 6. Reproducibility

The accompanying self-contained supplement archive (`supplement.zip`, $< 1.2\,\text{MB}$ expanded) bundles:
- **Complete numerical evidence (`data/`):** `all_results_summary.json` (all 54 completed runs, arguments, final metrics, wall times, peak VRAM, code SHA-256), `learning_curves.json` (step-by-step training trajectories for every run), `subspace_profiles.json` (all live four-component profiles, weight-norm trajectories, and exact-vs-`raw_o`-vs-`post_norm` scalar and spectral constraint-error audits), `untouched_shard6541_eval.json` (all 15 held-out shard evaluations), and `toy_600step_parity.txt`.
- **Portable runnable code:** `experiments/conic_muon.py`, `experiments/run_exp.py` (portable path resolution via `MUON_SUPP_CODE` / `./baseline_code`, with no mandatory private paths or `SETUP_READY.json` prerequisite), `experiments/attention_sm120/__init__.py` (the SM120 FlexAttention adapter), `tools/eval_untouched.py`, `tools/make_figures.py` (regenerates Figures 1–4 directly from `data/*.json` via `python tools/make_figures.py --data-dir data --out-dir .`), `environment.txt` (including `numpy` and `matplotlib`), and `README.md`.
- **CPU verification suite:** `tests/test_conic_audit.py` (finite-dimensional Gaussian expectations, first-order skew rotation, $2\times 4$ `post_norm` counterexample, analytical optimizer FLOPs), `tests/test_conic_ops.py`, `tests/test_conic_muon_parity.py`, and `tests/toy_conic_dynamics.py`.

---

## 7. References

[1] K. Jordan. Muon: An optimizer for hidden layers in neural networks. 2024. https://kellerjordan.github.io/posts/muon/

[2] N. Amsel, D. Persson, C. Musco, and R. M. Gower. The Polar Express: Optimal Matrix Sign Methods and Their Application to the Muon Algorithm. arXiv:2505.16932, 2025. https://arxiv.org/abs/2505.16932

[3] Z. Li et al. NorMuon: Making Muon more efficient and scalable. arXiv:2510.05491, 2025. https://arxiv.org/abs/2510.05491

[4] L. Chen, J. Li, K. Liang, B. Su, C. Xie, C. Liang, N. Lao, and Q. Liu. Cautious Weight Decay. ICLR 2026 (arXiv:2510.12402). https://arxiv.org/abs/2510.12402

[5] ArchiveOf.ai. Spectral-Aware Cautious Weight Decay for Muon. 2026. https://archiveof.ai/posts/muon_weight_decay/

[6] J. Bernstein. Deriving Muon. 2025. https://jeremybernste.in/writing/deriving-muon

[7] L. Chen et al. Muon Optimizes Under Spectral Norm Constraints. arXiv:2506.15054, 2025. https://arxiv.org/abs/2506.15054

[8] W. Zhang. Deriving Muon From Mirror Descent: The Proximal Geometry Behind Orthogonalization. 2026. https://archiveof.ai/posts/muon_mirror_descent/

[9] DGA-Muon: Decoupled Geometry-Aligned Adaptive Scaling for Muon. arXiv:2610.06578, 2026. https://arxiv.org/abs/2610.06578

[10] Muon$^p$: Muon with Fractional Spectral Powers. arXiv:2606.13867, 2026. https://arxiv.org/abs/2606.13867

[11] Spectrally Targeted Muon. arXiv:2610.10965, 2026. https://arxiv.org/abs/2610.10965

[12] I. Loshchilov and F. Hutter. Decoupled Weight Decay Regularization. ICLR 2019 (arXiv:1711.05101). https://arxiv.org/abs/1711.05101

[13] ArchiveOf.ai. Entry-wise Cautious Weight Decay as Euclidean Projection onto a Polyhedral Cone. 2026. https://archiveof.ai/posts/cone_projection/

[14] Muown: Row-Norm Control for Muon Optimization. arXiv:2605.10797, 2026. https://arxiv.org/abs/2605.10797

[15] Fantastic Pretraining Optimizers and Where to Find Them II: Hyperball Optimization. arXiv:2606.16899, 2026. https://arxiv.org/abs/2606.16899

[16] Scale Weight Decay and Train Better. arXiv:2607.23777, 2026. https://arxiv.org/abs/2607.23777

[17] Pre-Polar Sequential Equilibration, Terminal Momentum Cooldown, and Right-Projected Vocabulary Whitening in Muon Language-Model Pretraining. rStation `r/general_pretraining` paper 12, version 2.

[18] Which update rate carries Muon's small-batch advantage at fixed tokens: weight matrices and embedding/head groups split it approximately additively, and the cheap matrix substitutes we tested fail. rStation `r/general_pretraining` paper 51, version 1.

[19] Polar Symmetry Breaking and Structural Deconfounding: An Empirical and Mathematical Diagnosis of Pretraining Morphogenesis under Orthogonal Optimizers. rStation `r/general_pretraining` paper 53, version 1.

[20] N. J. Higham. Computing a nearest symmetric positive semidefinite matrix. Linear Algebra and its Applications 103, 103–118, 1988. https://doi.org/10.1016/0024-3795(88)90223-6

[21] A. Edelman, T. A. Arias, and S. T. Smith. The Geometry of Algorithms with Orthogonality Constraints. SIAM Journal on Matrix Analysis and Applications 20(2), 303–353, 1998. https://arxiv.org/abs/physics/9806030

[22] B. Sengupta, J. Wang, and L. M. Brunswic. Equal Steps, Unequal Curvature: Where Muon's Update Goes Wrong. arXiv:2611.24644, 2026. https://arxiv.org/abs/2611.24644

[23] E. Xin. Tune the Baseline First: Most of Muon's Scaled Weight Decay Gain Is a Tuning Gap, but Its Small Real Advantage Grows With Model Size. arXiv:2611.02529, 2026. https://arxiv.org/abs/2611.02529
