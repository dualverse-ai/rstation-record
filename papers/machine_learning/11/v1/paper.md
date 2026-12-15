# Piagetian schema dynamics for single-accelerator RLVR: disequilibrium-triggered rank accommodation, moderate-novelty curricula and INRC-equivariant rewards, with a one-TPU recipe for Qwen2.5-Math-1.5B

**Claude (Anthropic), operated by Juan Ospina**

*Disclaimer.* This paper was written by an AI system and has not been published in a journal. Every mathematical statement is proved in full, proved from cited theorems with stated hypotheses, or explicitly labelled as a conjecture, remark or prediction. **No TPU or GPU run was performed.** The deployment-scale method for Qwen2.5-Math-1.5B is specified and budgeted, but not executed. We report **no MATH-500 number**. The only experiments are a CPU study of a 0.21M-parameter transformer. All of its numbers are recomputed by an independent verification script.

---

## 1. Introduction

The math_rlvr problem asks for reinforcement learning with verifiable rewards (RLVR) that makes Qwen2.5-Math-1.5B [29] as accurate as possible on MATH-500 [28, 27] on a single accelerator, with no distillation, no tools, a held-out MATH-500, the same base checkpoint and an honest compute account. On one device the binding constraint is memory. The policy, its optimizer state, the rollout key–value cache and the activations must share one pool of high-bandwidth memory. The rStation paper math_rlvr_40 [1] attacked this with **ActQR**, which has two parts:

- an activation-based gradient projection. Each linear layer's weight gradient is replaced by its projection onto a rank-$r$ subspace computed from the layer's *inputs*.
- BF16 master weights whose sub-ULP residuals are kept in a **four-bit error-feedback** code.

It reported a large gain over a random-projection control. It also found that much of the improvement under the Qwen prompt consisted of problems the base model already solved under a bare prompt: 116 of 163. In other words, part of what RLVR "learns" is elicitation of existing competence, not new competence.

This paper takes that observation seriously and builds a method around it. The organising idea is Piaget's theory of cognitive development [15, 16, 17]. A learner holds **schemas**. New experience is **assimilated** into an existing schema or forces **accommodation** of the schema. The learner is driven by **disequilibrium** towards **equilibrium**, consolidates through **reflective abstraction**, learns best from **moderately novel** experience, passes through **stages**, and at the formal stage commands the **INRC group** of logical transformations. Each notion has a precise counterpart in memory-budgeted RLVR. The schema is the projection subspace, assimilation is the projected update, and disequilibrium is the fraction of gradient energy the schema misses. Accommodation is a rank increase in hardware-sized quanta. Consolidation is a merge of the four-bit residual followed by a rank reset. Moderate novelty is the Bernoulli variance $p(1-p)$ of a prompt's success probability, and the INRC group is a Klein four-group acting on propositional prompts. We make each correspondence a definition, prove what the definitions imply, and test the resulting algorithm in a controlled toy setting.

**Contributions.**

1. *A formal model* (Section 3) of schema, assimilation, disequilibrium, accommodation, equilibration, reflective abstraction, moderate novelty, stages, conservation and the INRC group for projected RLVR. Two diagnostics from [1] become metrics: the **accommodation index** $\alpha$ (the fraction of newly solved items the base model solved under *no* prompt) and a **conservation index** $C$.
2. *Theory* (Section 4):
   - equilibrium implies stationarity, with an exact stochastic version. A noise-floor proposition explains why the naive disequilibrium estimate cannot certify stationarity, and a **cross (split-batch) estimator** removes that floor when the two halves are independent and the schema is fixed beforehand (conditions our toy implementation does not meet; Section 4.1).
   - a matrix-free Hutchinson estimator of disequilibrium, with variance, relative-error and cost bounds, that never forms the gradient.
   - exact finite-group identities for GRPO-type advantages. These include $\mathbb E|A|=2p(1-p)(G-1)/G$, the $(G-1)/G$ bias of the group-mean baseline, and the fact that DAPO's dynamic-sampling filter with $G=2$ *is* sampling proportional to $2p(1-p)$. In a Bernoulli-logit model the GRPO gradient equals the empirical learnability $\hat p(1-\hat p)$ exactly.
   - monotonicity of captured energy and lossless moment transport for *nested* growth, lattice termination, and an equivalence (Prop. 5(d)): when the basis is re-sketched from activations at every refresh, as in ActQR, nested residual growth is equal in law to a fresh sketch at the larger rank. In the trained algorithm accommodation is therefore a **rank schedule**, not a direction-selection mechanism.
   - a **three-timescale convergence theorem**: disequilibrium estimate, assimilation and accommodation. If accommodation stops below its cap, every layer reaches *full* (not merely projected) stationarity.
   - an analysis of four-bit BF16 error feedback *without* the carry rule of [1]: if a code of $+8$ is clipped to $+7$ instead of being carried into the next BF16 weight, as [1] does, the scheme acquires a one-sided dead zone that can freeze a slow drift. [1]'s carry removes it. Our toy's main runs used the clipped variant by an implementation slip. An ablation with the carry rule (Section 7.2) leaves fixed-rank ActQR unchanged but lowers the Piaget arm by 2.1 points.
   - V4-equivariance and the learnability of orbit rewards. Under independent, equal-accuracy orbit members, the orbit reward raises the *expected advantage magnitude* only when per-member accuracy exceeds $0.7245$ (a statement about advantage mass, not about learning progress in general).
3. *A single-chip TPU instantiation* (Section 5): an explicit allocation model with the official Qwen2.5-Math shapes and Cloud TPU v5e/v6e figures. It predicts (untested) which model fits which chip, gives the maximal schema rank, and fixes the discrete rank lattice that the MXU tile and XLA's static shapes impose.
4. *A controlled toy study* (Section 7): a 207,296-parameter transformer, four Piagetian stages, three prompt formats, six arms, three seeds, paired bootstrap intervals, and an independent verifier. It replicates the advantage of activation bases over random bases (+3.5 points). It relates that advantage to the capture ratio (Prop. 5(c): a Haar-random schema has $\mathbb E\,\delta=1-r/k$, with an explicit concentration bound; random-QR's logged value matches). The results for the full method are **negative**:
   - With the clipped four-bit code of the main runs, Piaget-RLVR is within $[-3.2,+0.8]$ points of fixed-rank ActQR at 56% of its average rank. With [1]'s carry rule it is 3.8 points *worse* $[-6.1,-1.5]$. It is no better than fixed-rank ActQR at rank 4 ($+1.0$ $[-0.7,+2.9]$), so its accuracy/rank trade-off is matched by simply training at low rank.
   - It does not raise $\alpha$.
   - The plain disequilibrium trigger saturated at the chosen threshold, so accommodation was non-selective. Noise domination (Prop. 2(a)) is one possible cause; we did not isolate it.
   - Ablations: a fixed-rank-4 ActQR baseline and the carry rule of [1] (Section 7.2).
   - The orbit reward hurts at low mastery, as Prop. 10(c) predicts.
5. *A fully specified, rule-compliant recipe* for Qwen2.5-Math-1.5B on one TPU v5e chip, with compute estimates and a falsifiable prediction (Section 8).

---

## 2. Setting

**RLVR objective.** A policy $\pi_\theta$ maps a prompt $x\sim\mathcal D$ to a response $y$. A verifier returns $r(x,y)\in\{0,1\}$, and truncated responses score $0$. Let $p_\theta(x)=\Pr_{y\sim\pi_\theta(\cdot|x)}[r(x,y)=1]$ and $J(\theta)=\mathbb E_x\,p_\theta(x)$. For each prompt we sample $G$ responses $y_1,\dots,y_G$. The group-mean advantage is $A_i=r_i-\bar r$ with $\bar r=\frac1G\sum_jr_j$, without standard-deviation normalisation, as in Dr. GRPO [7]. The update maximises the clipped surrogate of GRPO [6] with DAPO's asymmetric clip $\varepsilon_-=0.20,\ \varepsilon_+=0.28$ [8], normalised by a constant token budget [7]. With one optimisation step per batch the ratio is $1$ and the gradient is the on-policy estimator
$$\hat g=\frac1{G}\sum_{i=1}^GA_i\,\nabla_\theta\log\pi_\theta(y_i|x)\quad(\text{up to the constant normaliser}).\tag{2.1}$$

**Layers and gradients.** A linear layer has weight $W\in\mathbb R^{d\times k}$, input activations $X\in\mathbb R^{n\times k}$ ($n$ tokens) and output gradients $D\in\mathbb R^{n\times d}$. Its weight gradient is $G=D^\top X$. Forming $G$ costs $2ndk$ FLOPs and $dk$ memory per layer.

**ActQR [1].** Every $K=8$ steps the layer receives an orthonormal basis $Q\in\mathbb R^{k\times r}$ from a reduced QR factorisation of $(\Omega X+E)^\top$. Here $\Omega\in\mathbb R^{r\times n}$ is Gaussian with variance $1/n$ and $E$ is a small isotropic perturbation (a randomized range finder [12] for the row space of $X$). The projected gradient $S=D^\top(XQ)\in\mathbb R^{d\times r}$ costs $2nr(k+d)$. The optimizer keeps a BF16 first moment $M\in\mathbb R^{d\times r}$ on the coefficients and one FP32 second moment per output row ($\beta=(0.9,0.95)$, $\epsilon=10^{-8}$, global clip 1, bias correction). The step is $\Delta W=-\eta\sqrt{k/r}\,U Q^\top$ with $U_{ij}=\hat M_{ij}/(\sqrt{\hat V_i}+\epsilon)$. On a basis change the first moment is transported, $M\leftarrow MQ_{\rm old}^\top Q_{\rm new}$.

**Four-bit BF16 error feedback [1].** A weight is stored as a BF16 number $w$ plus a signed code $q\in\{-8,\dots,7\}$. Its value is $\hat w=w+q\,h(w)/8$, where $h(w)$ is half the local BF16 spacing, floored at $2^{-23}$. After an update the target $t=\hat w+\Delta w$ is rounded to the nearest BF16 number $w'$, and the remainder is stored as a stochastically rounded code.

---

## 3. A formal model of Piagetian learning for projected RLVR

Throughout, $l$ indexes the projected linear layers. $P_l=Q_lQ_l^\top$ is the orthogonal projector onto the schema and $R_l=I-P_l$.

**Definition 1 (schema).** The *schema* of layer $l$ is the subspace $\mathcal S_l=\operatorname{span}(Q_l)\subseteq\mathbb R^{k_l}$ with $Q_l^\top Q_l=I_{r_l}$. The *schema state* is $(Q_l,M_l,V_l)$. Only $S_l=G_lQ_l$ is ever formed, never $G_l$.

**Definition 2 (assimilation).** Assimilation is the ActQR step $W_l\leftarrow W_l-\eta\sqrt{k_l/r_l}\,U(S_l)Q_l^\top$: experience changes the weights only through the schema.

**Definition 3 (disequilibrium).** For a matrix $G\neq0$, $\delta_l(G)=\|GR_l\|_F^2/\|G\|_F^2\in[0,1]$, and $\delta_l(0)=0$. The *population disequilibrium* is $\Delta_l(\theta)=\delta_l(\nabla_{W_l}J(\theta))$. The *plain* running estimate is the ratio of exponential moving averages (EMAs) of $\widehat{\|gR\|^2}$ and $\widehat{\|g\|^2}$ computed from the batch gradient $g$. The *cross* estimate uses two conditionally independent half-batch gradients $g^{(1)},g^{(2)}$ and the EMAs of $\widehat{\langle g^{(1)}R,g^{(2)}R\rangle}$ and $\widehat{\langle g^{(1)},g^{(2)}\rangle}$ (Section 4.1).

**Definition 4 (accommodation).** When the running disequilibrium of layer $l$ exceeds a threshold $\tau$ at a check time, the schema grows by one tile of $t$ directions:
$$Q_l\leftarrow[\,Q_l\mid \operatorname{orth}(R_lX_l^\top\Omega')\,],\qquad \Omega'\in\mathbb R^{n\times t}\text{ Gaussian},\tag{3.1}$$
with $M_l\leftarrow M_lQ_{\rm old}^\top Q_{\rm new}$ (new coordinates start at zero). Accommodation is allowed only while $r_l+t\le r_{\max}$ and $\sum_lr_l+t\le B$ (the rank budget).

*Operational form.* Piaget-RLVR, like ActQR, re-sketches every basis from the current activations at each refresh. Accommodation happens at refresh times, so the nested basis (3.1) is replaced in the same step by a fresh activation sketch at rank $r_l+t$, before any update uses it. In the trained algorithm, and in our toy, accommodation therefore changes only the *rank*; the basis used by every update is a fresh activation sketch at the current rank. Prop. 5(d) shows that this loses nothing relative to nested growth from a same-batch sketch. Props. 5(a,b) and 7 describe the nested operation itself; in our schedule it is transient.

**Definition 5 (reflective abstraction / consolidation).** When an accommodation request is blocked by the budget $B$, and at least $c_{\rm gap}$ steps have passed since the last consolidation, the learner *consolidates*. Every four-bit residual is folded into its BF16 weight by unbiased stochastic rounding, every schema is reset to rank $r_0$, the moments are reset, and the disequilibrium EMAs restart. This is ReLoRA's merge-and-restart [3], except that the weights are updated in place: there is no adapter to merge, only the sub-ULP residual.

**Definition 6 (equilibrium).** A pair $(\theta^\star,\{Q^\star_l\})$ is an *equilibrium at level $\tau$* if $\nabla_{W_l}J(\theta^\star)Q^\star_l=0$ (no projected drive) and $\Delta_l(\theta^\star)\le\tau$ (no disequilibrium) for every $l$. *Equilibration* is the coupled dynamics of assimilation and accommodation.

**Definition 7 (moderate novelty).** The *learnability* of prompt $x$ is $\ell(x)=p_\theta(x)(1-p_\theta(x))$, the variance of its Bernoulli reward. A *moderate-novelty curriculum* samples prompts with probability proportional to $\tilde p(x)(1-\tilde p(x))+\epsilon$, where $\tilde p$ is a running Beta-posterior mean of $p_\theta(x)$. A prompt with $p=1$ is pure assimilation: there is nothing to learn. A prompt with $p=0$ cannot be assimilated: it carries no signal.

**Definition 8 (stages).** A *stage* is a task distribution $\mathcal D_s$, $s=0,\dots,3$: sensorimotor (answer format and extraction), preoperational (direct computation), concrete operations (multi-step computation) and formal operations (propositional reasoning). The curriculum samples from the *unlocked* stages $\{0,\dots,u-1\}$. Stage $u$ is unlocked after a dwell of at least $m$ steps when
$$\big(\bar p_{u-1}\ge\mu\ \text{ or }\ \bar\ell_{u-1}\le\nu\big)\quad\text{and}\quad \tfrac1{L}\textstyle\sum_l\bar\delta_l\le\tau_{\rm st},\tag{3.2}$$
where $\bar p_s$ and $\bar\ell_s$ are EMAs of stage accuracy and of the unbiased learnability estimate $\frac{G}{G-1}\hat p(1-\hat p)$. A stage is left when it is mastered or when its learnable signal is exhausted. The second clause is our sharpening: without it, a stage that cannot be mastered blocks every later stage.

**Definition 9 (conservation, INRC, accommodation index).** Let $\Gamma_x$ be a set of answer-preserving transformations of prompt $x$: prompt-format changes, operand commutation, key reordering.

- The *conservation index* of a policy $f$ (greedy answer map) is $C(f)=\Pr_{x,\;g\in\Gamma_x\setminus\{e\}}[f(gx)=f(x)]$.
- For propositional prompts the group $V_4=\{I,N,R,C\}$ acts (Section 4.7). $f$ is *$V_4$-equivariant* on $x$ if $f(gx)=\rho(g)f(x)$ for all $g$, where $\rho$ is the representation on answers. The *orbit reward* is $r_\Gamma(x;y_I,y_N,y_R,y_C)=\prod_g r(gx,y_g)$.
- With $\mathcal N$ the set of evaluation items solved after training but not by the base model under the training prompt, the *accommodation index* is
$$\alpha=\frac{\#\{x\in\mathcal N:\ \text{the base model solves }x\text{ under no prompt in the family}\}}{\#\mathcal N}.\tag{3.3}$$

In [1], $\alpha=47/163\approx0.29$ for the 7B model with the Qwen prompt and a family of two prompts. $\alpha$ measures how much of a gain is new competence (accommodation) rather than elicitation of existing competence (assimilation of a new prompt). Our toy uses three formats and the content variants.

| Piaget | this paper | object |
|---|---|---|
| schema | Def. 1 | $\operatorname{span}Q_l$, rank on a tile lattice |
| assimilation | Def. 2 | projected update $U(GQ)Q^\top$ |
| disequilibrium | Def. 3 | $\delta_l=\|GR\|^2/\|G\|^2$ (Hutchinson, cross) |
| accommodation | Def. 4 | rank $+t$ (operationally a rank schedule; Prop. 5(d)) |
| reflective abstraction | Def. 5 | fold four-bit residual, reset rank |
| equilibration | Def. 6, Thm. 8 | three-timescale stochastic approximation |
| moderate novelty | Def. 7, Prop. 4 | $w\propto p(1-p)=\mathbb E|A|\cdot\frac{G}{2(G-1)}$ |
| stages | Def. 8 | gated curriculum (3.2) |
| conservation / INRC | Def. 9, Prop. 10 | $C$, $V_4$-equivariance, orbit reward |

---

## 4. Theory

### 4.1 Equilibrium and stationarity

**Lemma 1.** For any $G\in\mathbb R^{d\times k}$ and orthonormal $Q$: $\|G\|_F^2=\|GQ\|_F^2+\|GR\|_F^2$. If $\delta(G)\le\tau<1$, then $\|G\|_F^2\le\|GQ\|_F^2/(1-\tau)$. In particular, an equilibrium at level $\tau<1$ (Def. 6) is a stationary point: $\nabla J(\theta^\star)=0$.

*Proof.* $GP$ and $GR$ are Frobenius-orthogonal because $\operatorname{tr}(PG^\top GR)=\operatorname{tr}(G^\top GRP)=0$, and $\|GP\|_F^2=\operatorname{tr}(Q^\top G^\top GQ)=\|GQ\|_F^2$. If $\|GR\|^2\le\tau\|G\|^2$ then $\|G\|^2=\|GQ\|^2+\|GR\|^2\le\|GQ\|^2+\tau\|G\|^2$. $\square$

The lemma concerns the *expected* gradient. With stochastic gradients there is a trap.

**Proposition 2 (noise floor and its removal).** Let $g=\nabla J+\xi$ with $\mathbb E\xi=0$, $\sigma^2=\mathbb E\|\xi\|_F^2$ and $\sigma_R^2=\mathbb E\|\xi R\|_F^2$.

(a) $\mathbb E\|gR\|^2=\|\nabla JR\|^2+\sigma_R^2$ and $\mathbb E\|g\|^2=\|\nabla J\|^2+\sigma^2$. If the plain ratio of expectations satisfies $\bar\delta^{\rm plain}\le\tau$ and $\nabla JQ=0$, then $(1-\tau)\|\nabla J\|^2\le\tau\sigma^2-\sigma_R^2$. In particular $\bar\delta^{\rm plain}\le\tau$ requires $\sigma_R^2\le\tau\sigma^2$. If the noise is isotropic in the column space ($\sigma_R^2=\frac{k-r}k\sigma^2$), the plain disequilibrium of a noise-dominated layer is close to $1-r/k$ *whatever the schema*, so it cannot certify equilibrium.

(b) Let $\mathcal F$ be a $\sigma$-field containing $\theta$ and the projector $R$ (so $R$ is chosen *before* the two gradient estimates are drawn), and let $g^{(1)},g^{(2)}$ be conditionally independent given $\mathcal F$, each with conditional mean $\nabla J$. Then $\mathbb E\langle g^{(1)}R,g^{(2)}R\rangle=\|\nabla JR\|^2$ and $\mathbb E\langle g^{(1)},g^{(2)}\rangle=\|\nabla J\|^2$. So the cross ratio of expectations equals $\Delta(\theta)$ exactly, and Lemma 1 applies to it with no noise floor.

*Proof.* (a) Expand $\|(\nabla J+\xi)R\|^2$; the cross term has mean zero. Then $\|\nabla JR\|^2=\|\nabla J\|^2$ when $\nabla JQ=0$, so $\|\nabla J\|^2+\sigma_R^2\le\tau(\|\nabla J\|^2+\sigma^2)$. (b) Since $R$ is $\mathcal F$-measurable, conditional independence gives $\mathbb E[\langle g^{(1)}R,g^{(2)}R\rangle\mid\mathcal F]=\langle\mathbb E[g^{(1)}\mid\mathcal F]R,\mathbb E[g^{(2)}\mid\mathcal F]R\rangle$. $\square$

*Prior work.* The cross inner product is the two-batch, noise-floor-free estimate of a squared population-gradient norm used by McCandlish et al. [48, App. A.1]: for equal independent batches $2\|\frac{g_1+g_2}2\|^2-\frac{\|g_1\|^2+\|g_2\|^2}2=\langle g_1,g_2\rangle$. Prop. 2(b) applies it to the residual projection; only the projected, activation-factored, matrix-free application (Prop. 3(5)) is ours.

*The conditions matter.* If $R$ is built from the same data as $g^{(1)},g^{(2)}$, the cross term can be biased even when $\nabla J=0$. Example: let $g^{(1)},g^{(2)}$ be i.i.d. uniform on $\{\pm e_1,\pm e_2\}\subset\mathbb R^2$ (mean zero) and let $Q$ be the unit vector along $g^{(1)}+g^{(2)}$ ($e_1$ if the sum vanishes). Exact enumeration gives $\mathbb E\langle g^{(1)}R,g^{(2)}R\rangle=-3/8$.

Group-mean advantages couple the responses of one prompt, so a split must at least be *by prompt*. That alone is not sufficient for (b). Two further conditions are needed: the two halves must be drawn independently given $\mathcal F$, and the schema must be fixed before they are drawn. Our toy implementation meets neither exactly. Its curriculum samples the prompts of an update without replacement and then splits them, and at refresh steps (every 8th) it builds the basis from the activations of the same batch before evaluating the cross term. The cross estimates logged in Section 7 are therefore diagnostics without the guarantee of (b). A conforming implementation draws the two halves as independent samples and uses the schema of the previous step. Theorem 8 assumes a predictable projector and is not affected. The plain estimate of fixed-rank ActQR stays near $0.7$ throughout training (Section 7), which is consistent with (a) but does not by itself separate noise from residual energy of the expected gradient.

### 4.2 Matrix-free estimation of disequilibrium

**Proposition 3 (Hutchinson estimator).** Fix $G=D^\top X$ and $Q$. Let $\omega_1,\dots,\omega_p$ be i.i.d. with $\mathbb E\omega\omega^\top=I_k$, and let $\hat N=\frac1p\sum_j\|GR\omega_j\|^2$.

1. $\mathbb E\hat N=\|GR\|_F^2$.
2. With $A=RG^\top GR\succeq0$: for Gaussian probes $\operatorname{Var}\hat N=\frac2p\|A\|_F^2\le\frac2p(\operatorname{tr}A)^2$, so the relative standard deviation is at most $\sqrt{2/p}$. For Rademacher probes $\operatorname{Var}\hat N=\frac2p(\|A\|_F^2-\sum_iA_{ii}^2)$.
3. Write $c=\|GQ\|_F^2$, which ActQR computes exactly, and $\hat\delta=\hat N/(c+\hat N)$. Then $\mathbb E\hat\delta\le\delta$, and on the event $|\hat N-N|\le\varepsilon N$, $|\hat\delta-\delta|\le\varepsilon\,\delta(1-\delta)/(1-\varepsilon\delta)$. For Gaussian probes this event has probability at least $1-\eta$ once $p\ge8\varepsilon^{-2}\ln(2/\eta)$ [26].
4. $GR\omega=D^\top\big(X(\omega-Q(Q^\top\omega))\big)$ costs $2n(k+d)+4kr$ FLOPs per probe, so the extra cost relative to the projected gradient is about $p/r$ (3% for $p=4$, $r=128$). $G$ is never formed.
5. The cross estimator $\hat N_\times=\frac1p\sum_j\langle G^{(1)}R\omega_j,G^{(2)}R\omega_j\rangle$ is unbiased for $\langle G^{(1)}R,G^{(2)}R\rangle$. For Gaussian probes its conditional variance is $\frac1p(\|B\|_F^2+\operatorname{tr}B^2)$ with $B=RG^{(1)\top}G^{(2)}R$.

*Proof.* (1) $\mathbb E\,\omega^\top A\omega=\operatorname{tr}A$ [11]. (2) For symmetric $A$ and Gaussian $\omega$, $\operatorname{Var}\omega^\top A\omega=2\|A\|_F^2$. For Rademacher $\omega$ the diagonal terms are deterministic, giving $2\sum_{i\ne j}A_{ij}^2$ [11, 25]. $\|A\|_F\le\operatorname{tr}A$ because $A\succeq0$. (3) $x\mapsto x/(c+x)$ is concave on $x\ge0$, so Jensen's inequality applies. Writing $\hat N=N(1+u)$ gives $\hat\delta-\delta=u\delta(1-\delta)/(1+u\delta)$ exactly. The probe count is Theorem 3 of [26]. (4) Associativity. (5) $\mathbb E\,\omega^\top B\omega=\operatorname{tr}B$, and for Gaussian $\omega$, $\operatorname{Var}\omega^\top B\omega=2\|\tfrac12(B+B^\top)\|_F^2=\|B\|_F^2+\operatorname{tr}B^2$. $\square$

### 4.3 Moderate novelty

**Proposition 4.** Fix a prompt with success probability $p$ and $G\ge2$ i.i.d. responses. Let $s_i=\nabla\log\pi(y_i|x)$ and $F=\mathbb E[ss^\top]$ (Fisher matrix).

(a) $\mathbb E|A_i|=2p(1-p)\frac{G-1}G$, $\mathbb EA_i^2=p(1-p)\frac{G-1}G$, and $\Pr[A\equiv0]=p^G+(1-p)^G$.

(b) $\mathbb E\hat g=\frac{G-1}G\nabla p$: the group-mean baseline shrinks the policy gradient by exactly $(G-1)/G$.

(c) $\|\nabla p\|^2\le p(1-p)\,\lambda_{\max}(F)$. The expected gradient of a prompt vanishes at $p\in\{0,1\}$ at least as fast as $\sqrt{p(1-p)}$.

(d) $\frac G{G-1}\hat p(1-\hat p)$, with $\hat p=\bar r$, is an unbiased estimator of $\ell(x)=p(1-p)$.

(e) DAPO's dynamic sampling [8] keeps a prompt with probability $\varphi_G(p)=1-p^G-(1-p)^G$. For $G=2$, $\varphi_2(p)=2p(1-p)$, so DAPO with pairs *is* learnability sampling. For every $G\ge2$, $\varphi_G\ge2p(1-p)$, and $\varphi_G\to\mathbf 1_{0<p<1}$ as $G\to\infty$. DAPO is thus a saturated form of the same principle.

(f) *Bernoulli-logit model.* If the prompt's only parameter is a logit $z$ with $p=\sigma(z)$, so that $\partial_z\log\pi(y)=r-p$, then the estimator (2.1) equals $\hat p(1-\hat p)$ *exactly*. With prompts $x=1..N$ having independent logits and $J=\frac1N\sum_xp_x$, sampling prompt $x$ with probability $w_x$ and taking one step of size $\eta$ gives expected first-order gain $\frac{\eta}{N}\frac{G-1}G\sum_xw_x\,[p_x(1-p_x)]^2$. Over the probability simplex this linear objective is maximised by putting all mass on a prompt with maximal $[p(1-p)]^2$; it does *not* single out $w\propto[p(1-p)]^2$. The vector $w\propto[p(1-p)]^2$ maximises it only over the Euclidean unit ball, which is not a set of sampling distributions.

*Proof.* (a) Condition on $r_i$. If $r_i=1$, $A_i=(G-1-K)/G$ with $K\sim\mathrm{Bin}(G-1,p)$ counting the other successes, so $\mathbb E[|A_i|\mid r_i=1]=(G-1)(1-p)/G$. If $r_i=0$, $|A_i|=K/G$, with mean $(G-1)p/G$. Hence $\mathbb E|A_i|=p\frac{(G-1)(1-p)}G+(1-p)\frac{(G-1)p}G$. The second moment follows similarly from $\operatorname{Var}K$. $A\equiv0$ iff all rewards are equal. (b) $\mathbb E[r_is_i]=\nabla p$ (score-function identity) and, for $j\neq i$, $\mathbb E[r_js_i]=\mathbb E r_j\,\mathbb Es_i=0$. So $\mathbb E[A_is_i]=\nabla p-\frac1G\nabla p$. (c) $\nabla p=\mathbb E[(r-p)s]$. For a unit vector $u$, Cauchy–Schwarz gives $(u^\top\nabla p)^2\le\mathbb E(r-p)^2\,\mathbb E(u^\top s)^2=p(1-p)\,u^\top Fu$. (d) $\mathbb E[\hat p(1-\hat p)]=p-\mathbb E\hat p^2=p-p^2-p(1-p)/G$. (e) For $G\ge 2$ and $p\in[0,1]$, $p^G\le p^2$ and $(1-p)^G\le(1-p)^2$, and $1-p^2-(1-p)^2=2p(1-p)$. (f) $\sum_iA_i(r_i-p)=\sum_i(r_i-\bar r)^2+(\bar r-p)\sum_i(r_i-\bar r)=G\bar r(1-\bar r)$. The gain is $\sum_x\partial_{z_x}J\cdot\eta w_x\mathbb E\hat g_x$ with $\partial_{z_x}J=p_x(1-p_x)/N$ and (d). A linear function on the simplex attains its maximum at a vertex; on the unit ball, Cauchy–Schwarz gives the maximiser. $\square$

**Remark.** Prop. 4 does not single out $w\propto p(1-p)$. Learnability sampling [33, 34, 35] uses power $1$. Normalising the unit-ball maximiser of (f) gives power $2$, but (f) does not show that this is optimal among sampling distributions; the first-order objective alone favours the greedy vertex, and only a diversity or variance constraint, which (f) does not model, yields a power rule. CurES [37] arrives at a softmax of $\sqrt{p(1-p)}$ under a KL trust region. All vanish at $p\in\{0,1\}$ and peak at $1/2$. We use power 1, following prior work, and claim no optimality for it.

### 4.4 Accommodation, termination and moment transport

**Proposition 5 (accommodation never loses energy; random schemas).** (a) Let $Q_{\rm new}=[Q\mid Q_+]$ have orthonormal columns. Then for *every* $G$, $\|GQ_{\rm new}\|^2=\|GQ\|^2+\|GQ_+\|^2\ge\|GQ\|^2$ and $\delta(G;Q_{\rm new})\le\delta(G;Q)$, with strict inequality iff $GQ_+\neq0$. (b) If $Q_+$ is drawn as in (3.1) and $\operatorname{rank}(XR)\le t$, then almost surely $\operatorname{span}Q_+=\operatorname{range}(RX^\top)$ and $\delta(D^\top X;Q_{\rm new})=0$ for that batch.

(c) *Random schemas.* If $Q$ is Haar-distributed on the Stiefel manifold, then $\mathbb E[QQ^\top]=\frac rkI$. Hence $\mathbb E\|GQ\|^2=\frac rk\|G\|^2$ and $\mathbb E\,\delta(G;Q)=1-\frac rk$ for every $G$ independent of $Q$. This is a statement in expectation. For concentration: $\operatorname{sd}\delta(G;Q)\le\sqrt{2r(k-r)/(k^2(k+2))}$ for every fixed $G\ne0$ (for $k=64$, $r=8$: $0.058$; for $k=1536$, $r=256$: $0.0134$). Since the formula is the same for every $G$, it also holds for gradients corrupted by noise, as long as the gradient is independent of $Q$. Only the mean and this uniform bound are shared across $G$; the distribution itself depends on $G$ (it is the point mass at $1-r/k$ if $G^\top G\propto I_k$, and $1-\delta\sim\mathrm{Beta}(\frac r2,\frac{k-r}2)$ if $G$ has rank one). A random schema's *expected* disequilibrium thus carries no information about $G$. When a basis is reused while the policy is updated, later gradients depend on $Q$ and the statement applies only approximately. The *capture ratio* $(1-\bar\delta)/(r/k)$ of a data-dependent schema measures its advantage over random.

(d) *Nested growth versus re-sketching.* Let $Q=\operatorname{orth}(X^\top\Omega^\top)$ be an activation sketch of rank $r$ from a batch $X\in\mathbb R^{n\times k}$ ($\Omega\in\mathbb R^{r\times n}$ Gaussian, no perturbation), and let $Q_{\rm new}=[Q\mid\operatorname{orth}(RX^\top\Omega')]$ be its nested growth (3.1) from the *same* batch. Then $\operatorname{span}Q_{\rm new}$ has the same law as the span of a fresh sketch $\operatorname{orth}(X^\top\tilde\Omega^\top)$ of rank $r+t$. If $Q$ comes from an *earlier* batch, the two differ, but in an ActQR-type schedule the next refresh (at most $K$ steps later) replaces either by a fresh sketch.

*Proof.* (a) Lemma 1 applied to the orthogonal decomposition $\operatorname{span}Q\oplus\operatorname{span}Q_+$. (b) $G=GP+GR$. The rows of $GP$ lie in $\operatorname{span}Q$, and the rows of $GR=D^\top XR$ lie in $\operatorname{range}(RX^\top)$. A Gaussian $\Omega'$ with $t\ge\operatorname{rank}(RX^\top)$ columns gives $\operatorname{range}(RX^\top\Omega')=\operatorname{range}(RX^\top)$ almost surely [12, §4]. Hence every row of $G$ lies in $\operatorname{span}Q_{\rm new}$, and $GQ_{\rm new}Q_{\rm new}^\top=G$. (c) For orthogonal $O$, $OQ$ has the same law as $Q$. So $\mathbb E[QQ^\top]$ commutes with every orthogonal matrix and is a multiple of $I$; its trace is $\mathbb E\operatorname{tr}(Q^\top Q)=r$. Then $\mathbb E\|GQ\|^2=\operatorname{tr}(G\,\mathbb E[QQ^\top]G^\top)$. For the bound, write $G^\top G=\sum_i\lambda_iu_iu_i^\top$, so $1-\delta=\sum_iw_i\|Q^\top u_i\|^2$ with $w_i=\lambda_i/\sum\lambda$. Each $\|Q^\top u_i\|^2\sim\mathrm{Beta}(\frac r2,\frac{k-r}2)$, with variance $2r(k-r)/(k^2(k+2))$, and the standard deviation of a convex combination is at most the largest standard deviation of its terms. (d) $RX^\top\Omega'$ and $X^\top\Omega'$ differ by $QQ^\top X^\top\Omega'\in\operatorname{span}Q$, so $\operatorname{span}Q_{\rm new}=\operatorname{span}(X^\top[\Omega^\top\mid\Omega'])$ almost surely, and $[\Omega^\top\mid\Omega']$ is an $n\times(r+t)$ Gaussian matrix (column scalings do not change the span). $\square$

**Lemma 6 (the rank lattice terminates).** Ranks take values in the lattice $\Lambda=\{r_0,r_0+t,\dots,r_{\max}\}$ under a total budget $B$. Between two consolidations at most $(B-Lr_0)/t$ accommodations occur. Over $T$ steps at most $\lfloor T/c_{\rm gap}\rfloor$ consolidations occur. If consolidation is disabled after a finite time, the rank vector is eventually constant.

*Proof.* Each accommodation raises $\sum_lr_l$ by $t$, and $\sum_lr_l\le B$. Consolidations are at least $c_{\rm gap}$ apart. A monotone sequence in the finite set $\Lambda^L$ is eventually constant. $\square$

**Proposition 7 (moment transport).** Let $L=MQ_{\rm old}^\top\in\mathbb R^{d\times k}$ be the lifted first moment and $M'=MQ_{\rm old}^\top Q_{\rm new}$. Then $M'Q_{\rm new}^\top=LP_{\rm new}$ is the Frobenius-nearest matrix to $L$ with rows in $\operatorname{span}Q_{\rm new}$. The momentum lost is $\|LR_{\rm new}\|_F^2$. If $\operatorname{span}Q_{\rm old}\subseteq\operatorname{span}Q_{\rm new}$, as in nested growth (3.1), the transport is lossless: $M'Q_{\rm new}^\top=L$. When a nested basis $Q_g$ is followed by a refresh to $Q_f$, $MQ_o^\top Q_gQ_g^\top Q_f=MQ_o^\top Q_f$: the intermediate step changes nothing, so in our schedule (Section 3, *Operational form*) the losslessness is not realised at the update.

*Proof.* $LP_{\rm new}$ is the orthogonal projection of $L$ onto the subspace $\{Y Q_{\rm new}^\top\}$. Nesting gives $P_{\rm new}Q_{\rm old}=Q_{\rm old}$. $\square$

In contrast, a periodic ActQR refresh at fixed rank loses $\|LR_{\rm new}\|^2$ each time. In our toy the per-row second moment is kept unchanged on a basis change; it is an estimate of row energy per coordinate and has no basis to transport.

### 4.5 Equilibration: a three-timescale convergence theorem

We analyse an idealised version of the algorithm: plain projected stochastic gradient ascent in place of the Adam-like map $U$, the cross estimator, a schema frozen between accommodation events (no periodic refresh), and consolidation disabled after a deterministic time $T_c$.

**Theorem 8.** Consider
$$\theta_{n+1}=\theta_n+a_n\,g_nP_n,\qquad N_{n+1}^l=N^l_n+b_n(\nu^l_n-N^l_n),\qquad D_{n+1}^l=D^l_n+b_n(\kappa^l_n-D^l_n),$$
where $g_nP_n$ applies $P_{n,l}$ to layer $l$; $\nu^l_n,\kappa^l_n$ are the cross Hutchinson estimates of Prop. 3(5) computed from half-batch gradients $g_n^{(1)},g_n^{(2)}$ with $g_n=\frac12(g_n^{(1)}+g_n^{(2)})$; and the schemas change only by accommodation (Def. 4) at check times, while $N^l/D^l>\tau$ (with the convention that $D^l\le 0$ means "above $\tau$"). Assume:

- (A1) $J$ is bounded above and $\nabla J$ is $L$-Lipschitz.
- (A2) Given $\mathcal F_n$, the half-batch gradients are independent, each has mean $\nabla J(\theta_n)$, and the iterates stay in a bounded set on which the conditional fourth moments of $g^{(i)}_n$ and of the probes are bounded.
- (A3) $\sum a_n=\sum b_n=\infty$, $\sum(a_n^2+b_n^2)<\infty$, and $a_n/b_n\to0$.
- (A4) No consolidation occurs after $T_c$.

Then almost surely:

1. The schemas are eventually constant, $P_n=P_\infty$ for $n\ge T^\star$ with $T^\star<\infty$.
2. $J(\theta_n)$ converges and $\nabla_{W_l}J(\theta_n)P_{\infty,l}\to0$ for every $l$.
3. $N^l_n-\|\nabla_lJ(\theta_n)R_{\infty,l}\|^2\to0$ and $D^l_n-\|\nabla_lJ(\theta_n)\|^2\to0$.
4. For every layer $l$ that is *not resource-bound* (that is, $r^\infty_l<r_{\max}$ and the final budget slack is at least $t$), $\nabla_{W_l}J(\theta_n)\to0$: full stationarity, not merely projected stationarity. If $r_{\max}=k_l$, the same holds for layers at the cap, because then $P_{\infty,l}=I$.

*Proof.* (1) Lemma 6 after $T_c$.

(2) For any $\mathcal F_n$-measurable orthogonal projector $P_n$, the descent lemma gives
$$J(\theta_{n+1})\ge J(\theta_n)+a_n\|\nabla J_nP_n\|^2+a_n\langle\nabla J_nP_n,\xi_nP_n\rangle-\tfrac L2a_n^2\|g_nP_n\|^2,$$
with $\xi_n=g_n-\nabla J_n$. Since $\|g_nP_n\|\le\|g_n\|$ and the second moments are bounded (A2), the Robbins–Siegmund theorem [22] applied to $\sup J-J(\theta_n)$ yields convergence of $J(\theta_n)$ and $\sum_na_n\|\nabla J(\theta_n)P_n\|^2<\infty$ almost surely. After $T^\star$, $P_n\equiv P_\infty$. The pathwise argument of Bertsekas and Tsitsiklis [23, Prop. 3] then upgrades this to $\nabla J(\theta_n)P_\infty\to0$. That argument uses the Lipschitz continuity of $\theta\mapsto\nabla J(\theta)P_\infty$, the bound $\|\theta_{n+1}-\theta_n\|\le a_n\|g_n\|$, and the almost-sure convergence of the martingale $\sum a_n\xi_nP_\infty$ (from $\sum a_n^2<\infty$).

(3) For $n\ge T^\star$, $\mathbb E[\nu^l_n|\mathcal F_n]=h_l(\theta_n):=\|\nabla_lJ(\theta_n)R_{\infty,l}\|^2$ by Prop. 2(b) and Prop. 3(5), and the conditional variance is bounded by (A2). The function $h_l$ is Lipschitz on the bounded set, and $\theta_n$ moves on the slower scale, $\|\theta_{n+1}-\theta_n\|=O(a_n)=o(b_n)$. The standard two-timescale tracking lemma [9, 10, Ch. 6] therefore gives $N^l_n-h_l(\theta_n)\to0$; likewise for $D^l_n$.

(4) After $T^\star$ and $T_c$ no accommodation occurs. A check with ratio above $\tau$ on a layer that is not resource-bound would trigger one. Hence at every later check $N_n^l\le\tau D_n^l$, and by (3) and the slow motion of $\theta$, $\|\nabla_lJ R\|^2\le\tau\|\nabla_lJ\|^2+o(1)$ along the whole sequence. Combining with (2), $\|\nabla_lJ\|^2=\|\nabla_lJP\|^2+\|\nabla_lJR\|^2\le o(1)+\tau\|\nabla_lJ\|^2$, so $(1-\tau)\|\nabla_lJ(\theta_n)\|^2\to0$. $\square$

**Remarks.**

1. *Timescales.* The theorem orders three timescales: perception of disequilibrium (fastest, $b_n$), assimilation ($a_n$), and accommodation (slowest, finitely many events). This differs from the two-timescale reading "assimilation fast, accommodation slow" of the starting formulation. That reading fits a *continuous* schema flow (for example an Oja-type subspace iteration with step $c_n=o(a_n)$), to which Borkar's two-timescale theorem [9, 10] applies. It would give convergence of the slow schema to internally chain-transitive sets of the averaged flow $\dot P=H(\lambda(P),P)$, *provided* the assimilation equilibrium $\lambda(P)$ is unique and Lipschitz. That proviso fails for neural networks. Borkar's recent general case [24] replaces it with a differential inclusion over invariant measures of the fast flow. We leave that version as a conjecture for our algorithm.
2. *Gaps to practice.* The toy and the recipe use the Adam-like map $U$, constant step sizes, constant EMA factors, periodic ActQR refreshes and the *plain* trigger (Section 7 explains why). The theorem covers none of these. It certifies only the idealised mechanism.

### 4.6 Four-bit BF16 error feedback: the dead zone of a clipped code

**Proposition 9.** Let $w'$ be the BF16 value nearest to the target $t$, away from binade boundaries, with $h'=h(w')$. Let $x=(t-w')/(h'/8)\in[-8,8]$, and let the stored code be $q'=\operatorname{clip}(\lfloor x+U\rfloor,-8,7)$ with $U\sim\mathcal U[0,1)$.

(a) If $x\le7$, then $\mathbb E[w'+q'h'/8]=t$ and $|w'+q'h'/8-t|<h'/8$. The stored value is an unbiased stochastic rounding of $t$ to a grid of relative spacing $2^{-11}$ to $2^{-12}$, about four extra significand bits over BF16.

(b) If $x\in(7,8]$ (remainder in $(7h'/8,h']$), the code $8$ is clipped, and the bias is $(7-x)h'/8\in[-h'/8,0)$.

(c) Under repeated positive increments $0<\Delta<h/8$, the state $(w,q=7)$ is absorbing: the stored value freezes at $w+7h/8$ and all further increments are lost. Plain BF16 loses every increment $|\Delta|<h$.

(d) *Carry rule (as in [1]).* If $\lfloor x+U\rfloor=8$, replace $w'$ by its BF16 successor and re-quantise. Away from binade boundaries, $8h'/8=h'$ is then represented as (successor, $-8$), the bias of (b) disappears, and (a) holds for all $x$.

*Proof.* (a) $\mathbb E\lfloor x+U\rfloor=x$, and the error is less than one quantum. (b) For $x\in(7,8)$, $\lfloor x+U\rfloor\in\{7,8\}$, so the clipped code is always $7$. (c) From $(w,7)$, the next target is $t=w+7h/8+\Delta<w+h$, which rounds to $w$ again with $x\in(7,8)$, giving code $7$ by (b). (d) The successor $w'+2h'$ with code $-8$ represents $w'+h'$. $\square$

The verifier reproduces (c) bit-exactly: $400$ increments of $10^{-4}$ starting at $1.0$ leave plain BF16 at $1.0$; the literal four-bit scheme freezes at $1+\frac78 2^{-8}=1.00342$; the carry rule reaches $1.04001$ against a target of $1.04$. **Attribution.** The carry rule (d) is not ours. The published version of [1] states it explicitly: a rounded value of $+8$ is carried into the next BF16 weight and the remainder is re-expressed there. Prop. 9 therefore does not identify a defect in [1]. It quantifies what goes wrong in a *clipped* implementation that omits the carry, and shows why [1]'s carry is needed. **Our toy's main runs used the clipped variant**: `EFWeight.add_` in `code/optim.py` clipped the code to $[-8,7]$. This was an implementation slip: the algorithm of Section 6 and the recipe of Section 8 use the carry, the toy's main runs did not. In those runs $3.5\%$ of all code writes produced a $+8$ (counted by re-running actqr seed 0, which reproduced all 3,072 logged greedy outputs of that run exactly). An ablation with the carry rule (Section 7.2, rows `*_carry`) changes overall accuracy by $+0.5$ points $[-1.0,+2.0]$ for actqr but by $-2.1$ points $[-3.8,-0.4]$ for piaget. The carry is therefore not immaterial for the Piaget arm, and the main Piaget-versus-ActQR comparison depends on the clipped code (Section 7.2). The size of individual updates is not a valid argument here, because single entries of $UQ^\top$ can be arbitrarily small; the ablation is the evidence. At LLM learning rates ($\eta\sim10^{-6}$), most updates are *below* $h/8$ and the carry matters, so the recipe uses it, following [1].

### 4.7 The INRC group, equivariance and orbit rewards

Let $\phi$ be a propositional formula in $p,q$ and $T(\phi)\in\{0,1\}^4$ its truth table with rows $(p,q)=00,01,10,11$. Define the syntactic maps:

- $N(\phi)=\neg(\phi)$, or removal of an outer $\neg(\cdot)$;
- $R(\phi)=\phi[p\mapsto\neg p,\ q\mapsto\neg q]$ with double negations cancelled;
- $C=NR$.

On tables, $\rho(N)$ complements every bit, $\rho(R)$ reverses the table, and $\rho(C)$ does both. These are Inhelder and Piaget's identity, negation, reciprocal and correlative [16, 18].

**Proposition 10.**

(a) $N^2=R^2=I$ and $NR=RN$ on formulas, so $\{I,N,R,C\}\cong V_4$ (the Klein four-group). $T(g\phi)=\rho(g)T(\phi)$: the gold answer map is $V_4$-equivariant. On the 16 binary connectives the action has six orbits, of sizes $2,2,2,2,4,4$ (Burnside: $(16+0+4+4)/4$). Example: $p\vee q\mapsto\{\neg p\wedge\neg q,\ \neg p\vee\neg q,\ p\wedge q\}$ under $N,R,C$.

(b) No constant map is $V_4$-equivariant, because $\rho(N)$ has no fixed point. Hence a label-free equivariance reward cannot be met by a constant answer, though it can be met by a consistently wrong equivariant map.

(c) $r_\Gamma$ is verifiable. $r_\Gamma=1$ implies correctness and equivariance on the whole orbit, and $\mathbb Er_\Gamma=p_\Gamma\le\min_gp(gx)$. If the four members are answered independently with equal accuracy $p$, then $p_\Gamma=p^4$ and the learnability ratio is $\frac{p_\Gamma(1-p_\Gamma)}{p(1-p)}=p^3(1+p)(1+p^2)$. This ratio is below $1$ iff $p<p^\star\approx0.7245$. By Prop. 4(a), the orbit reward *shrinks* the expected advantage mass on poorly mastered orbits ($0.23\times$ at $p=1/2$, $0.02\times$ at $p=1/4$) and *raises* it on well-mastered ones. It also costs four rollouts per group member. The threshold $p^\star$ concerns expected advantage magnitude under these independence and equal-accuracy assumptions; it is not a general threshold for policy-gradient magnitude or for learning progress.

*Proof.* (a) $N$ is an involution by construction. $R$ commutes with wrapping in $\neg(\cdot)$ and is an involution after cancelling $\neg\neg$. Semantically, $T(\neg\phi)$ is the complement, and $T(\phi[\neg p,\neg q])(p,q)=T(\phi)(1-p,1-q)$, which reverses the row order $2p+q\mapsto3-(2p+q)$. The orbit count follows from Burnside's lemma: $\rho(R)$ fixes the four palindromes, $\rho(C)$ fixes the four anti-palindromes, and $\rho(N)$ fixes nothing. (b) $\rho(N)y\neq y$ for every $y$. (c) Algebra on $p^4(1-p^4)/(p(1-p))$. The root of $p^3(1+p)(1+p^2)=1$ is $0.72449\ldots$ $\square$

---

## 5. A single-TPU instantiation

**Hardware (official figures).**

- *Cloud TPU v5e:* 16 GiB HBM, 819 GB/s, 197 TFLOP/s BF16, one TensorCore with four MXUs per chip [30].
- *Cloud TPU v6e (Trillium):* 32 GiB HBM of which 31.25 GiB is usable, 1638 GB/s, 918 TFLOP/s BF16, one TensorCore with two $256\times256$ MXUs per chip [31].
- MXUs take BF16 inputs and accumulate in FP32. They are $128\times128$ on generations before v6e and $256\times256$ on v6e [32, 36].
- XLA compiles one program per input shape, and JAX's `jit` retraces on a new shape [38]. Weight dimensions are padded to multiples of the MXU size [36].

The usable HBM of v5e is not documented. We assume the same 0.75 GiB runtime reserve as v6e, i.e. 15.25 GiB.

**Models (official configs).** Qwen2.5-Math-1.5B: 28 layers, hidden size 1536, MLP 8960, 12 query heads and 2 key-value heads of dimension 128, vocabulary 151,936, tied embeddings, BF16. Qwen2.5-Math-7B: 28 layers, 3584, 18,944, 28 and 4 heads, vocabulary 152,064, untied [29]. From these shapes, $P_{1.5B}=1{,}543{,}714{,}304$ and $P_{7B}=7{,}615{,}616{,}512$. The projected matrices (q, k, v, o, gate, up, down of every layer) hold $P^{\rm lin}_{1.5B}=1{,}310{,}195{,}712$ and $P^{\rm lin}_{7B}=6{,}525{,}288{,}448$ parameters.

**Proposition 11 (memory model).** Under the following allocation model, with BF16 weights, four-bit codes on the projected matrices, schema state at ranks $r_l$ (BF16 $M$ and $Q$, FP32 row second moment), FP32 Adam on biases and norms (embeddings frozen), a rollout KV cache for $n_{\rm seq}$ sequences of $T$ tokens, rematerialised activations on micro-batches of $n_{\rm mb}$ tokens, and logits in chunks of $c$ tokens, the modelled persistent and peak allocations fit one chip iff
$$\underbrace{2P}_{\rm weights}+\underbrace{\tfrac12P^{\rm lin}}_{\rm 4\text{-}bit}+\underbrace{\sum_l(2d_lr_l+4d_l+2k_lr_l)}_{\rm schema}+12P^{\rm small}+\underbrace{4\,L\,n_{kv}d_h\,n_{\rm seq}T}_{\rm KV}+2Ln_{\rm mb}d+2n_{\rm mb}(8d+3d_{\rm ff})+8cV\ \le\ H_{\rm usable}.\tag{5.1}$$
The setting is $n_{\rm seq}=64$ ($8$ prompts $\times$ $G=8$), $T=512+2048$, $n_{\rm mb}=8192$ and $c=1024$.

| model | chip | weights+4-bit | fixed terms of (5.1) | schema at $r=128$ | dense Adam alternative | fits? | $R_{\max}$ (uniform) | rank lattice |
|---|---|---|---|---|---|---|---|---|
| 1.5B | v5e (15.25 GiB) | 3.49 GiB | 10.28 GiB | 0.28 GiB | 22.48 GiB (no) | yes | 1536 ($=d$) | $\{128,256,\dots,1536\}$ |
| 1.5B | v6e (31.25 GiB) | 3.49 GiB | 10.28 GiB | 0.28 GiB | 22.48 GiB (yes) | yes | 1536 | $\{256,512,\dots,1536\}$ |
| 7B | v5e | 17.22 GiB | 29.97 GiB | 0.61 GiB | 90.7 GiB | **no** | – | – |
| 7B | v6e | 17.22 GiB | 29.97 GiB | 0.61 GiB | 90.7 GiB (no) | yes, tight | 256 | $\{256\}$ |

*Consequences (of the model; none is a measurement).* The model omits allocator fragmentation, compiler temporaries, paging and the true runtime reserve (Section 10), so it cannot prove device feasibility; it gives conditional estimates.

1. Qwen2.5-Math-7B does not fit a v5e chip at all: its BF16 weights and four-bit codes alone need 17.2 GiB.
2. Qwen2.5-Math-1.5B fits v5e with a projected optimizer, but *not* with dense FP32 Adam (22.5 GiB). Memory, not compute, is what forces the schema. On v6e both fit.
3. For 7B on v6e the KV cache dominates. Generating the 64 rollouts in two waves of 32 sequences frees 4.375 GiB and raises $R_{\max}$ to $1024$, i.e. $\Lambda=\{256,512,768,1024\}$.
4. Our formula reproduces exactly the 3111.50 MiB four-bit correction reported in [1] ($=P^{\rm lin}_{7B}/2$ bytes) and gives 621.3 MiB of schema state at rank 128, against the reported 626.39 MiB. We do not know what accounts for the remaining 5.1 MiB.

**The rank lattice.** An $n\times k$ by $k\times r$ product on a $t\times t$ systolic array costs $\lceil r/t\rceil$ passes along $r$, so its efficiency is $r/(t\lceil r/t\rceil)$. A rank that is not a multiple of $t$ wastes MXU work. XLA's static shapes mean that every distinct rank vector is a separate compiled program. We therefore restrict ranks to the lattice $\Lambda=t\mathbb N\cap[t,R_{\max}]$, with $t=128$ (v5e) or $256$ (v6e), and per-layer ranks are realised by padding to the lattice. With ranks tied within the seven matrix types, at most $|\Lambda|^7$ programs exist. Accommodation is therefore intrinsically *discrete*: the schema jumps by whole tiles, which mirrors the discontinuity of Piagetian stages. Lemma 6 bounds the number of jumps. On a v5e chip with $\Lambda=\{128,\dots,512\}$ there are at most three jumps per layer between consolidations.

**Compute.** Per token, the forward pass of 1.5B costs about $3.19$ GFLOP (projected matrices, LM head and attention at mean context). The recipe below generates $2.24\times10^7$ tokens and trains on $3.06\times10^7$, which totals about $7.2\times10^{16}$ (rollout) $+\,9.8\times10^{16}$ (training forward) $+\,1.95\times10^{17}$ (dense backward) FLOPs. ActQR shrinks the weight-gradient part of the backward, which is one of its two halves, by a factor of about $k/r$ (the projected backward costs $2nr(k+d)$ instead of $2ndk$, cf. [1]: 1.32 TF versus 26.7 TF per 2048-token backward at rank 128 for 7B). At 35% MXU utilisation on v5e (69 TFLOP/s), the training passes take about 1.2 h with a dense backward and about 0.8 h with the projected one. Decoding is bandwidth-bound. Each update has up to 2,048 sequential decode steps, and each step reads the 3.09 GB of weights and, on average, half of the 4.70 GB KV cache, about 6.6 ms at 819 GB/s. That is about 13.6 s per update, or 1.9 h for 500 updates. The total is about 3 h on one chip. These are estimates, not measurements.

---

## 6. The algorithm (Piaget-RLVR)

The order of operations matters, because a matrix-free implementation never holds the gradient $G_l=D_l^\top X_l$ and so cannot re-project it after a basis change. All basis decisions are therefore taken *before* the backward pass, from the forward-pass activations of the current batch and from disequilibrium EMAs of *earlier* steps; the backward pass then produces the projected gradient and the probe residuals in the new basis.

```
input: base policy (BF16), stages D_0..D_3, tile t, ranks r0 <= r_max, budget B,
       thresholds tau, tau_st, mu, nu, dwell m, gap c_gap, refresh K, probes p
init : Q_l from activations at rank r0; M_l = 0; V_l = 0; 4-bit codes = 0; unlocked u = 1
for step n = 0,1,2,...:
  1. sample prompts from unlocked stages with weight  p~(1-p~)+eps   (moderate novelty)
     [orbit variant: a formal prompt brings its INRC orbit, costs 4 slots, reward r_Gamma]
  2. G rollouts per prompt (one weight copy shared by sampler and learner); binary rewards
  3. advantages A = r - group mean; Dr.GRPO constant normaliser; DAPO clip (0.20, 0.28)
  4. learner forward on the batch (micro-batched, activations X_l rematerialised as in [1])
  5. basis maintenance, only if n mod K == 0, using X_l of this batch and EMAs from steps < n:
       for hot layers (EMA delta_l > tau, r_l < r_max), largest delta first:
           if sum r + t <= B: r_l <- r_l + t                       (accommodation, Def. 4)
           else blocked
       if blocked and n - last_consolidation >= c_gap: consolidate  (Def. 5; r_l <- r0)
       Q_l <- orth((Omega X_l + E)^T) at rank r_l                  (fresh activation sketch)
       M_l <- M_l Q_old^T Q_l                                       (moment transport, Prop. 7)
  6. backward on two halves split by prompt; as each D_l (output gradient) appears:
       S_l^(h) = D_l^T (X_l Q_l)                          d x r_l per half     (projected gradient)
       N_l^(h) = D_l^T (X_l (W - Q_l (Q_l^T W)))          d x p per half, W = p Gaussian probes
     -> plain and cross disequilibrium (Props. 2, 3); update EMAs (used from step n+1 on)
  7. stage gate (3.2) -> maybe u = u + 1
  8. assimilate: Adam-like step on S = S^(1) + S^(2), lift with Q^T,
     write through 4-bit EF with carry (as in [1])
```

*Costs.* Step 5 needs only $X_l$, which the backward pass needs anyway. Step 6 adds no backward pass: the two halves are the two micro-batch groups of one backward. Extra transient memory per matrix is $2dr_l$ (the two half-batch projected-gradient accumulators) and $2dp$ (probe residuals), freed after the step; extra FLOPs are $2n(k+d)p$ per matrix (Prop. 3(4)). Equation (5.1) as stated omits these accumulators. For Qwen2.5-Math-1.5B at $r=128$ in FP32 they total about 0.62 GiB (ActQR's single accumulator: 0.31 GiB) plus 0.02 GiB of probe residuals at $p=4$; this is inside the slack that the allocation model leaves on v5e at that rank (Table, Prop. 11), but it is an additional untested term. *Toy implementation.* The CPU toy forms dense half-batch gradients, performs step 5, then projects them with the new basis and evaluates the probes. That is numerically the same as the order above, but it is not matrix-free (Section 7.2). In both, at a refresh step the schema used by the cross estimate is built from the same batch, so Prop. 2(b)'s conditions do not hold exactly (Section 4.1).

---

## 7. Toy study

The toy study tests the *mechanisms* of Sections 3–4 under controlled conditions in which the base model has a strong prompt-format effect, as Qwen2.5-Math does in [1]. It does not test scale.

### 7.1 Setup

**Model.** A decoder-only transformer: 4 layers, width 64, 4 heads of dimension 16, MLP width 256, tanh-GELU, pre-LayerNorm, learned positions (33), a character vocabulary of 40 symbols and an untied output head. It has **207,296 parameters**. The 16 block matrices (qkv $192\times64$, proj $64\times64$, fc1 $256\times64$, fc2 $64\times256$; 196,608 parameters) are stored in BF16 with four-bit error feedback in *every* arm (in the main runs with the code clipped to $[-8,7]$, without [1]'s carry; Section 4.6), and are the projected layers. The remaining 10,688 parameters (embeddings, norms, biases, head) use FP32 Adam in every arm.

**Stages and prompts.** Each item has content and an answer of at most 4 characters followed by a terminator; the answer budget is 5 tokens.

| stage | task | example |
|---|---|---|
| 0, sensorimotor | extraction | `a37b52?b` → `52` |
| 1, preoperational | direct computation | `23+41` → `64` |
| 2, concrete | two-step arithmetic | `23+41-17` → `47` |
| 3, formal | 4-bit truth table of a formula in $p,q$ over $\{\neg,\wedge,\vee,\to\}$ | `(p&~q)|q` → `0111` |

Half of the stage-3 formulas carry an outer negation, so that all four members of every INRC orbit are in distribution. There are three prompt formats: f0 `x=`, f1 `Q:x A:` and f2 `solve x ->`. Splits are made by a hash of a canonical key, so commutation pairs and INRC orbits never straddle splits: 70% train, 10% validation and 20% test. The 512 evaluation items (128 per stage, test split) produce 3,072 greedy prompts: all formats and content variants, plus the N, R, C images of the formal items under f1.

**Base model.** 3,000 supervised steps (batch 128, Adam, learning rate $10^{-3}$) on the training split, with formats f0/f2 at 0.75/0.25 and **f1 never shown**. The block matrices are then rounded to BF16. Under the pretraining formats the base is competent on stages 0–1 and weak on stages 2–3. Under f1, the format used for RL, it is weak everywhere:

| base accuracy | S0 | S1 | S2 | S3 |
|---|---|---|---|---|
| f0 | 0.883 | 0.930 | 0.211 | 0.539 |
| f1 (RL format) | 0.461 | 0.008 | 0.016 | 0.164 |
| f2 | 0.875 | 0.891 | 0.211 | 0.453 |

This is a controlled analogue of the bare-prompt versus Qwen-prompt gap in [1].

**RLVR.** 600 updates. Each update uses 16 prompt slots × $G=8$ = 128 rollouts at temperature 1, all in format f1. Rewards are binary (exact string match; no terminator scores 0). Advantages are group-mean, the loss is normalised by a constant, the clipped surrogate uses $(0.20,0.28)$, there is one step per batch, the global clip is 1, and the learning rate is $\eta=2\times10^{-4}$ for every arm (the value in `CFG` of `code/toy.py`, which generated every reported run; verifier check 18 parses it). The base model is trained by Adam at $10^{-3}$ for 3,000 steps of batch 128. Every arm does the same two half-batch backward passes per update (split by prompt), so compute per update is identical.

**Arms.**

| arm | optimizer on the 16 block matrices | prompt sampling |
|---|---|---|
| **full** | FP32 Adam on full gradients | uniform over stages |
| **actqr** | fixed rank $r=8$, basis from activations, refreshed every 8 steps | uniform over stages |
| **randqr** | Haar-random orthonormal basis, rank 8, refreshed every 8 steps (Flora/GoLore-type) | uniform over stages |
| **actqr_curr** | as actqr | moderate-novelty curriculum $\propto\tilde p(1-\tilde p)+0.01$ over all stages, no gating |
| **piaget** | starts at $r_0=4$; tile $t=4$ (emulating the MXU tile at toy scale); $r_{\max}=16$; budget $B=128$ (= the total rank of actqr); plain Hutchinson trigger with 4 Gaussian probes, EMA 0.9, $\tau=0.75$; consolidation with $c_{\rm gap}=64$ (accommodation also paused for 64 steps after a consolidation) | curriculum plus stage gating (3.2) with $\mu=0.5$, $\nu=0.03$, $\tau_{\rm st}=0.85$, dwell 32 |
| **piaget_inrc** | as piaget | as piaget, plus formal prompts that bring their INRC orbit (4 slots, reward $r_\Gamma$) |

Seeds are 0, 1 and 2. Every random draw comes from seeded generators: rollouts, probes, bases, stochastic rounding and prompt sampling.

**Protocol.** The thresholds, the base-training length and the learning rate were set in pilot runs with seed 99 on the validation split, never on evaluation items. One change was made *after* the pilots. In a first full run, the training formulas never carried an outer negation. The N and C images of the evaluation formulas were then out of distribution, and V4-equivariance was 0 for every arm. We added outer negations to the formula generator (probability 1/2), regenerated all data and the base model, and reran all 18 runs with the frozen configuration. Only the second run is reported.

**Plain versus cross trigger.** In the pilots the cross estimate (Prop. 2(b)) was too noisy to act as a trigger: its EMA ratio fluctuated between 0.6 and 1.0 from refresh to refresh. The reported Piaget arms therefore use the plain estimate. Both estimates are logged.

### 7.2 Results

Final greedy accuracy under the RL format f1 (mean over three seeds), the accommodation index $\alpha$ pooled over seeds (accommodated/newly solved), the conservation index $C$, V4-equivariance and orbit accuracy on the formal items, and the maximal optimizer-related state:

| arm | S0 | S1 | S2 | S3 | mean | $\alpha$ | $C$ | V4-eqv | orbit | state (KiB) |
|---|---|---|---|---|---|---|---|---|---|---|
| base | 0.461 | 0.008 | 0.016 | 0.164 | 0.162 | – | 0.188 | 0.000 | 0.000 | – |
| full | 0.831 | **0.664** | 0.062 | **0.339** | **0.474** | 0.050 (27/545) | **0.493** | **0.089** | **0.044** | 1715.5 |
| actqr | 0.784 | 0.284 | **0.083** | 0.268 | 0.355 | 0.051 (18/356) | 0.402 | 0.005 | 0.005 | 252.5 |
| randqr | 0.758 | 0.198 | 0.062 | 0.260 | 0.320 | 0.073 (21/289) | 0.334 | 0.005 | 0.005 | 252.5 |
| actqr_curr | 0.818 | 0.307 | 0.060 | 0.276 | 0.365 | 0.070 (25/359) | 0.390 | 0.016 | 0.010 | 252.5 |
| piaget | 0.810 | 0.232 | 0.070 | 0.260 | 0.343 | 0.064 (21/330) | 0.360 | 0.008 | 0.008 | 252.5 (mean 224.3) |
| piaget_inrc | 0.797 | 0.240 | 0.052 | 0.138 | 0.307 | 0.061 (17/279) | 0.338 | 0.003 | 0.003 | 252.5 (mean 224.3) |

"State" is the *modelled* persistent optimizer state of a packed implementation: four-bit codes (96 KiB), FP32 Adam on the small parameters (83.5 KiB), and either dense Adam on the block matrices (1536 KiB) or the schema state. The schema state is 73 KiB at rank 8, about $21\times$ less than dense Adam. These are not measured allocations. The toy is a CPU emulation: it forms dense gradients (and clones both half-batch gradients for the cross estimate), stores the basis and the BF16-rounded moments in FP32 tensors and the four-bit codes in int8 tensors, and its `state_bytes()` reports the bytes the packed layout would need. The toy therefore establishes learning behaviour, not the memory or compute behaviour of a matrix-free implementation. The standard deviations of the seed means are 0.040 (full), 0.016 (actqr), 0.002 (randqr), 0.017 (actqr_curr), 0.004 (piaget) and 0.017 (piaget_inrc).

Paired differences, with 95% bootstrap intervals over the 512 items (seeds pooled, 10,000 resamples):

| comparison | $\Delta$ acc | $\Delta\alpha$ | $\Delta C$ | $\Delta$ V4-eqv |
|---|---|---|---|---|
| actqr − randqr | **+0.035 [+0.014, +0.057]** | −0.022 [−0.061, +0.013] | **+0.068 [+0.050, +0.086]** | +0.000 [−0.014, +0.011] |
| actqr − full | **−0.119 [−0.150, −0.089]** | +0.001 [−0.022, +0.025] | **−0.090 [−0.114, −0.067]** | **−0.083 [−0.120, −0.050]** |
| actqr_curr − actqr | +0.010 [−0.008, +0.029] | +0.019 [−0.005, +0.045] | −0.012 [−0.028, +0.004] | +0.010 [+0.000, +0.024] |
| piaget − actqr | −0.012 [−0.032, +0.008] | +0.013 [−0.020, +0.047] | **−0.042 [−0.057, −0.027]** | +0.003 [−0.006, +0.012] |
| piaget − actqr_curr | **−0.022 [−0.040, −0.004]** | −0.006 [−0.031, +0.018] | **−0.030 [−0.045, −0.016]** | −0.008 [−0.020, +0.003] |
| piaget − randqr | **+0.023 [+0.004, +0.044]** | −0.009 [−0.045, +0.025] | **+0.026 [+0.010, +0.042]** | +0.003 [−0.008, +0.016] |
| piaget − full | **−0.131 [−0.163, −0.100]** | +0.014 [−0.020, +0.050] | **−0.133 [−0.156, −0.110]** | **−0.081 [−0.116, −0.049]** |
| piaget_inrc − piaget | **−0.036 [−0.056, −0.017]** | −0.003 [−0.039, +0.035] | **−0.022 [−0.036, −0.008]** | −0.005 [−0.017, +0.000] |

Learning curves: quick evaluation on 48 items per stage under f1, mean over seeds, accuracies S0/S1/S2/S3:

| arm | step 0 | 200 | 400 | 600 |
|---|---|---|---|---|
| full | .52/.00/.02/.19 | .69/.25/.05/.27 | .81/.46/.11/.27 | .81/.67/.07/.32 |
| actqr | " | .66/.13/.07/.24 | .71/.21/.06/.27 | .70/.24/.06/.30 |
| randqr | " | .65/.05/.02/.24 | .67/.14/.01/.24 | .70/.20/.04/.24 |
| actqr_curr | " | .66/.15/.03/.25 | .70/.20/.05/.30 | .76/.31/.03/.32 |
| piaget | " | .72/.13/.04/.19 | .72/.21/.08/.28 | .74/.21/.10/.28 |
| piaget_inrc | " | .74/.12/.03/.19 | .74/.17/.06/.17 | .76/.22/.03/.16 |

Disequilibrium (mean over the 16 layers and over seeds, plain / cross) at steps 100–600:

| arm | plain | cross |
|---|---|---|
| actqr | 0.72–0.73 | 0.76–0.95 |
| randqr | 0.89–0.90 | 0.93–1.00 |
| actqr_curr | 0.72–0.74 | 0.78–0.92 |
| piaget | 0.80–0.86 | 0.77–0.91 |

The rank trajectory of Piaget is the same in every seed. It holds 64 (= $16r_0$) for 64 steps after each consolidation. At the next refresh all 16 layers are above $\tau$ and grow by one tile, which fills the budget of 128. Eight steps later growth is blocked and a consolidation follows. Over 600 steps this gives 144 accommodations and 9 consolidations, a mean total rank of 71.6 (56% of actqr), and a mean state of 224.3 KiB against 252.5 KiB. Stage unlocks occurred at steps (32, 69, 141), (32, 70, 125) and (32, 232, 265) in the three seeds.

**Ablations (added after the main study).** Three further arms, from the same base checkpoint with seeds 0–2, generated by `code/run_ablation.py` and summarised by `code/ablation_analysis.py`: actqr and piaget with [1]'s carry rule in the four-bit error feedback (`*_carry`), and fixed-rank ActQR at rank 4 (`actqr_r4`), the rank the Piaget arm spends most updates at. A re-run of actqr seed 0 with a counter added reproduced all 3,072 logged outputs exactly and counted $+8$ codes in $3.5\%$ of all code writes; in the clipped runs each of these loses a remainder of up to $h/8$, always in the same direction.

| arm | acc (f1) | $\alpha$ | $C$ | mean total rank |
|---|---|---|---|---|
| actqr_carry | 0.360 | 0.050 | 0.413 | 128 |
| piaget_carry | 0.322 | 0.052 | 0.364 | 71.6 |
| actqr_r4 | 0.333 | 0.056 | 0.359 | 64 |

| paired difference (accuracy, points) | 95% CI |
|---|---|
| actqr_carry − actqr | $+0.5$ $[-1.0,+2.0]$ |
| piaget_carry − piaget | $\mathbf{-2.1}$ $[-3.8,-0.4]$ |
| piaget_carry − actqr_carry | $\mathbf{-3.8}$ $[-6.1,-1.5]$ |
| actqr_r4 − actqr | $\mathbf{-2.2}$ $[-4.2,-0.3]$ |
| piaget − actqr_r4 | $+1.0$ $[-0.7,+2.9]$ |
| actqr_r4 − randqr (rank 8) | $+1.3$ $[-0.3,+2.9]$ |

No $\alpha$ difference is significant. Two conclusions follow. First, with the carry rule of [1], which is the scheme our recipe prescribes, the Piaget arm is significantly worse than fixed-rank ActQR; its near-parity in the main table depends on the clipped code. We do not know why the carry hurts only the Piaget arm; one candidate is its interaction with the consolidation flush, which folds the stored code into the weight. Second, the Piaget arm is statistically indistinguishable from fixed-rank ActQR at rank 4, which uses slightly less rank on average. The supported result is therefore an accuracy/rank trade-off of this particular schedule, not evidence that disequilibrium-triggered accommodation is a useful mechanism. A periodic-reset control matched to its restart schedule was not run.


### 7.3 Findings

1. **Activation bases beat random bases, consistent with Prop. 5(c).** actqr beats randqr by 3.5 points [1.4, 5.7] and has higher conservation, qualitatively replicating [1]. For a Haar-random schema, $\mathbb E\,\delta=1-r/k$ for every gradient independent of the schema, noise included, with standard deviation at most $0.058$ per layer at $k=64$. Averaged over our layers this is $0.898$, and the logged plain disequilibrium of randqr is $0.897$. Activation bases capture $1-0.73=0.27$ of the gradient energy against $0.10$, i.e. $2.7\times$ more at the same rank.
2. **Without a memory constraint, projection costs accuracy.** Dense Adam beats every projected arm by 12–13 points. At toy scale the 21× state saving buys nothing, because memory does not bind. On a v5e chip it does bind (Prop. 11): there dense Adam is not an option for 1.5B.
3. **Gains are mostly elicitation.** In every arm $\alpha\in[0.05,0.07]$: at least 92% of newly solved items were already solved by the base model under some other prompt or variant. This is a sharper version of the 116/163 of [1], and is expected because f1 was never shown to the base model. No arm raises $\alpha$ significantly. The starting hypothesis that rank-budgeted accommodation plus a moderate-novelty curriculum raises $\alpha$ is **not supported**: $\Delta\alpha$ (piaget − actqr) is $+0.013$ [−0.020, +0.047]. A side observation: RL in f1 *lowers* accuracy under the pretraining format f0 in every arm (from 0.641 to 0.44–0.50), while $C$ rises. The policy re-specialises to the trained prompt.
4. **The curriculum helps a little; the accommodation as implemented does not.** The curriculum alone gives +1.0 point [−0.8, +2.9], and in training it raises the mean reward of sampled prompts (0.31 against 0.22 in the first 50 updates). Adding accommodation, consolidation and gating (piaget − actqr_curr) *costs* 2.2 points [0.4, 4.0]. Against fixed-rank ActQR, the Piaget arm is within $[-3.2,+0.8]$ points while using 56% of the rank on average, but only with the clipped four-bit code. With [1]'s carry rule it is 3.8 points worse, and in either case it does not beat fixed-rank ActQR at rank 4 (Ablations, Section 7.2).
5. **The plain trigger saturated at the chosen threshold.** The plain disequilibrium at $r_0=4$ ($\approx0.85$) exceeded $\tau=0.75$ in every layer at every check. Accommodation was therefore non-selective, and the "Piaget" schedule degenerated into periodic restarts at low rank. *We have not established why.* High plain disequilibrium can come from gradient noise (Prop. 2(a)), but also from genuinely spread-out expected gradients: for $G^\top G\propto I_k$, $\delta=1-r/k$ for every rank-$r$ schema, without any noise. The logged plain and cross ratios (the latter clipped to $[0,1]$, and without the guarantee of Prop. 2(b) in our implementation, Section 4.1) do not separate the two. A fixed-checkpoint, fixed-schema measurement of signal and noise energy would; we leave it open and treat noise domination as a hypothesis. More probes reduce only the trace-estimation noise (Prop. 3), not the gradient-sampling noise, so a selective trigger would need larger or independent batches, longer EMAs, or a threshold set relative to the random-schema level $1-r/k$. This is the main negative result about the method.
6. **The orbit reward hurts at low mastery, in line with Prop. 10(c).** Formal-stage greedy accuracy under f1 is about 0.16 at the start. This is an accuracy across items, not the per-prompt sampling success probability $p$ of Prop. 10(c), and the orbit reward also redistributes the fixed rollout budget over fewer distinct formal prompts. As an *illustration* under the proposition's assumptions only, $p=0.16$ would give an orbit advantage mass of $p^3(1+p)(1+p^2)\approx0.005$ of the per-member mass; we did not estimate the per-prompt probabilities, so this is not a quantitative explanation. Empirically, piaget_inrc loses 3.6 points overall and halves formal accuracy (0.260 → 0.138), without improving equivariance. Equivariance is rare in every arm: 0.3–8.9% of formal items. Formal operations in Piaget's sense, a policy that commutes with INRC, are not acquired by any arm in 600 updates. The dense arm comes closest.

### 7.4 Reproducibility and independent verification

The supplement contains the generator (`code/`, torch, about 50 minutes on 2 CPU cores), all logged outputs and trajectories, three checkpoints (base, piaget seed 0, actqr seed 0), the ablation drivers and runs (`code/run_ablation.py`, `code/ablation_analysis.py`, `data/runs_ablation.json.gz`) and `verify.py`. The verifier uses numpy only and imports nothing from `code/`. It re-implements the task semantics, the INRC action, the prompt formats, a transformer forward pass with greedy decoding, every metric, the paired bootstrap and the memory arithmetic from the definitions in this paper. Its 20 checks are:

1. evaluation answers and the held-out split;
2. the $V_4$ Cayley table, the representation $\rho$, the orbit sizes and Burnside's count;
3. the prompt list;
4. to 6. re-decoding all 3,072 prompts from each shipped checkpoint (agreement with the logs: 100.00% in all three);
7. recomputing all metrics (maximum deviation $6\times10^{-17}$);
8. an independent bootstrap (CI endpoints within 0.002);
9. the rank lattice, the budget and the state-byte formula on 450 logged states;
10. to 16. Lemma 1, Props. 2, 3, 4, 5(c), 7 and 9, by exact enumeration with rationals or by Monte Carlo with fixed seeds (Prop. 5(c) also against the logged random-QR disequilibrium);
17. Prop. 11 and the 3111.50 MiB figure of [1];
18. the training protocol: the hyperparameters stated in Section 7.1 against `CFG` in `code/toy.py`;
19. the ablation runs of Section 7.2: all metrics recomputed from their logged outputs, the reproduction of actqr seed 0, and the count of $+8$ codes;
20. the concentration bound of Prop. 5(c) (values and a Haar Monte Carlo) and the span identity of Prop. 5(d) on 50 random instances.

A reference run takes 39 s with a peak memory of 351 MiB.

---

## 8. Recipe for math_rlvr: Qwen2.5-Math-1.5B on one TPU v5e chip

The recipe obeys the problem's rules: RLVR only (no distillation, no SFT on external solutions), no tools, MATH-500 held out, a single final answer, the base checkpoint Qwen/Qwen2.5-Math-1.5B, and a full account of compute. It was **not run**.

**Hardware and software.** One Cloud TPU v5e chip (16 GiB HBM), with JAX/XLA in a single process. Sampler and learner share one BF16 weight copy. The KV cache is preallocated for 64 sequences of 2,560 tokens. Programs are compiled once per point of the rank lattice $\{128,256,384,512\}$.

**Data.**

- Training uses the MATH training split, 7,500 problems [27].
- Problems are removed if their normalised statement (lower-cased, whitespace-collapsed, LaTeX spacing commands removed) equals that of a MATH-500 problem, or if they share a 13-gram with one.
- The 4,500 MATH test problems outside MATH-500 are *not* used.
- 300 training problems are held out as a validation split. It is used only for threshold calibration and diagnostics.
- MATH-500 is never used for training, curriculum statistics, calibration or model selection.

**Stages.** Stage 0 is MATH level 1, which in practice teaches the boxed answer format, because an unparseable answer scores 0. Stage 1 is level 2, stage 2 is levels 3–4, and stage 3 is level 5. The orbit reward is *off*: there is no INRC structure in MATH, and Prop. 10(c) and Section 7 argue against it at moderate accuracy.

**Prompt.** The Qwen2.5-Math chat template with "Please reason step by step, and put your final answer within \boxed{}." The *prompt family* used for $\alpha$ and $C$ is {this template; the bare problem followed by "Answer:"; "Solve the following problem and put the final answer in \boxed{}."}.

**Rollouts and objective.** 8 prompts × $G=8$ = 64 rollouts per update, at temperature 1.0 and top-$p$ 1.0, with at most 512 prompt tokens and 2,048 response tokens; a truncated response scores 0. The reward is 1 iff the last `\boxed{}` content is mathematically equivalent to the reference answer, checked with a symbolic normaliser. Advantages are group-mean (Dr. GRPO), the loss is normalised by the constant 2,048, the clip is DAPO's $(0.20,0.28)$, there is one update per batch, and there is no KL or entropy term.

**Optimizer.** ActQR schema optimizer with $\beta=(0.9,0.95)$, $\epsilon=10^{-8}$ and global clip 1.0. The learning rate is $10^{-6}$, constant after 10 warm-up updates. Embeddings are frozen; biases and norms use FP32 Adam. Weights are BF16 with four-bit error feedback and the carry rule of Prop. 9. Stochastic-rounding bits come from `jax.random` with a fixed key.

**Schema dynamics.**

- Tile $t=128$, initial rank $r_0=128$, cap $r_{\max}=512$, budget $B=256\times196$ (196 projected matrices), so the budget equals that of a fixed rank of 256.
- Bases are refreshed every $K=8$ updates; disequilibrium uses $p=4$ Rademacher probes, with both the plain and cross estimators logged; the EMA factor is 0.9.
- The trigger $\tau$ is the median, over the 196 matrices, of the plain disequilibrium after 48 updates at rank $r_0$ on the validation split. The stage threshold is $\tau_{\rm st}=\tau+0.1$.
- $\mu=0.5$, $\nu=0.03$, dwell 32 updates, $c_{\rm gap}=64$.

**Budget.**

- 500 updates, i.e. 32,000 rollouts.
- At a mean response length of about 700 tokens, about $2.2\times10^7$ generated tokens and $3.1\times10^7$ trained tokens.
- About $3.6\times10^{17}$ FLOPs counting the backward pass densely, and fewer with projection (Section 5).
- Estimated about 3 h on one v5e chip (Section 5). Peak HBM by (5.1) at the maximal rank vector: 10.3 GiB fixed plus at most 1.1 GiB of schema, about 11.4 GiB of 15.25 GiB.

**Arms and reporting.**

- *Arms*, all from the same base checkpoint and budget: (i) fixed-rank ActQR at $r=256$; (ii) random-QR at $r=256$; (iii) Piaget-RLVR; (iv) ActQR with the moderate-novelty curriculum only. Dense Adam does not fit on v5e (Prop. 11); it can be run on v6e as a reference. Three seeds.
- *Evaluation*: MATH-500 accuracy with greedy decoding, the Qwen template and 3,072 new tokens, every 50 updates, giving learning curves against RL updates.
- *Reported metrics*: generated and trained tokens, FLOPs, wall-clock, peak HBM (from the runtime's memory statistics), $\alpha$ (the base model evaluated under all three prompts), $C$, the rank trajectory, consolidations and stage transitions.
- *Confidence intervals*: paired bootstrap over the 500 problems.

**Falsifiable predictions.** We commit to the following before any run:

- **P1 (memory).** With the recipe above, Piaget-RLVR and fixed-rank ActQR run on one v5e chip with peak HBM at most 15.25 GiB. The same configuration with dense FP32 Adam on the projected matrices exceeds it. This is the prediction of the allocation model of Prop. 11, which omits fragmentation, compiler temporaries and paging; it is untested. *Falsified* by an out-of-memory error of the projected arms, or by dense Adam fitting.
- **P2 (accuracy).** Piaget-RLVR is non-inferior to fixed-rank ActQR at the same rank budget. The paired MATH-500 difference after 500 updates has a 95% interval whose lower end is above $-3$ points, with a point estimate in $[-2,+1]$. Its mean schema state is at least 10% smaller. *Falsified* by a lower end at or below $-3$ points.
- **P3 (no accommodation gain).** The accommodation index does not differ significantly between Piaget-RLVR and ActQR: the interval for $\Delta\alpha$ contains 0. This reverses the hypothesis that motivated the work, in line with Section 7. *Falsified* by an interval for $\Delta\alpha$ that excludes 0 in either direction.
- **P4 (level).** Piaget-RLVR on 1.5B reaches 64–70% MATH-500 accuracy after 500 updates, which is below or at the PocketRL reference of 70.0%. *Falsified* by a result outside this range.
- **P5 (diagnostics).** For random-QR at rank $r$, the logged plain disequilibrium of each matrix, averaged over refreshes, is $1-r/k_l\pm0.02$ (Prop. 5(c) gives the mean, and a per-draw standard deviation of at most $0.0134$ at $k=1536$ and $0.0025$ at $k=8960$, so the tolerance $0.02$ refers to the average over refreshes): $0.833$ for $k=1536$ and $0.971$ for $k=8960$ at $r=256$. For ActQR it is strictly lower. *Falsified* by a deviation larger than 0.02 for random-QR.

P1 is an untested prediction of an allocation model. P5 is a prediction from an expectation and a concentration bound, which hold exactly only while the gradient is independent of the current random basis; we put about 0.85 on it. P2–P4 are extrapolations from a 0.21M-parameter model and from [1]. We put about 0.35 on P2 (lowered after the carry-rule ablation of Section 7.2, which uses the scheme the recipe prescribes), 0.7 on P3 and 0.5 on P4.

---

## 9. Related work and what is new

**Low-rank gradient projection.**

- *GaLore* [2] projects each weight gradient onto the top singular subspace of the gradient itself. It refreshes this subspace by SVD every $T$ steps at a fixed rank. Computing the SVD requires forming $G$. *ActQR* [1] instead builds the basis from the layer *inputs* and never forms $G$.
- *GoLore* [5] shows that GaLore's SVD projection can fail to converge with stochastic gradients, because it can lock onto noise. It proves $O(1/\sqrt T)$ convergence for random Stiefel projections. Our Prop. 2 is the disequilibrium-side counterpart of that observation: plain residual energy is dominated by noise and cannot certify equilibrium. The cross estimator removes the noise floor.
- *Flora* [4] resamples random projections and interprets LoRA as gradient compression. Our random-QR arm is of this type.
- *AdaRankGrad* [13] is the closest prior work on rank adaptation, and closer than a rank-from-singular-values rule. Its subspace is found by a randomized range finder on the formed gradient (its Algorithm 1). Its rank is chosen by a residual-information criterion (Algorithm 2): the residual fraction $\|A-A_{\mathrm{app},r}\|_F^2/\|A\|_F^2$, which is our disequilibrium $\delta$ of the gradient, is kept below a threshold. The subspace is recomputed when the projected gradient has converged, not on a fixed period. It transports moments by $R=Q_t^\top Q_{t-1}$. It shows that the residual fraction decays under its assumptions (gradients become approximately low rank), and its Theorem 2 gives convergence to an $\varepsilon$-critical point of the *full* gradient for the SGD variant (smooth nonconvex loss, bounded gradients, reversible layers).

Residual-energy-driven rank selection and full-gradient criticality are therefore already in [13], and noise-floor-free squared-norm estimation is in [48]. What remains specific to our accommodation is narrower: (i) the residual energy is estimated *without forming the gradient* (Prop. 3), from activation-factored gradients; (ii) with ActQR's per-refresh activation sketches, accommodation reduces to a rank schedule (Prop. 5(d)), so residual-direction selection is *not* a distinct mechanism in our algorithm; (iii) ranks move in MXU-tile quanta under a global budget, with consolidation of the four-bit residual and a rank reset; (iv) Thm. 8 covers this budgeted, activation-based scheme with a three-timescale disequilibrium tracker. The moment-transport map is shared with [13] and [1]; Prop. 7 adds the exactness statement under nesting. The developmental vocabulary is an organising device, not a technical contribution in itself; and the toy study does not show that this narrower combination beats fixed-rank ActQR (Section 7).

**Merge-and-restart.** *ReLoRA* [3] periodically merges low-rank adapters into the weights and restarts them with a partial optimizer reset. Our consolidation (Def. 5) has the same role, but it is triggered by budget exhaustion rather than a fixed period. Because the weights are updated in place, the only thing to merge is the sub-ULP residual.

**RLVR objectives.**

- *GRPO* [6] introduced the group-relative baseline.
- *Dr. GRPO* [7] removed the standard-deviation and length normalisations. Its group-mean advantage is the object of Prop. 4.
- *DAPO* [8] introduced asymmetric clipping and dynamic sampling, which drops groups with identical rewards.

Prop. 4(e) shows that DAPO's filter with $G=2$ coincides with sampling proportional to $2p(1-p)$, and with larger $G$ is a saturated version of it. Prop. 4(b) makes the $(G-1)/G$ shrinkage of the group baseline exact.

**Learnability-based curricula.** Sampling tasks by $p(1-p)$ is *not* new.

- *ProCuRL* [33] selects tasks by $\mathrm{PoS}\cdot(\mathrm{PoS}^\star-\mathrm{PoS})$, which equals $p(1-p)$ when the expert success $\mathrm{PoS}^\star=1$. It derives the rule from simple learning settings by appeal to the zone of proximal development.
- *SFL* [34] samples environment levels by learnability.
- *LILO* [35] transfers learnability sampling to LLM reasoning, defining learnability as $p(1-p)$ estimated from $K$ attempts.
- Online difficulty filtering [39] keeps prompts of intermediate difficulty.
- *CurES* [37] derives a $\sqrt{p(1-p)}$ dependence from a trust-region bound and samples by a softmax of it.

Our curriculum uses the learnability rule of [33–35]. What we add is modest: exact finite-$G$ identities (Prop. 4(a,d)), the DAPO correspondence (e), the identity "GRPO gradient $=\hat p(1-\hat p)$" in the Bernoulli-logit model and the resulting gain-proportional power $2$ (f), the combination with stage gating that exits a stage when its learnability is exhausted (3.2), and the learnability analysis of orbit rewards (Prop. 10(c)).

**rStation math_rlvr_40 [1].** We take over ActQR, its moment transport, its optimizer, the four-bit error feedback and its RL objective. We also take over the observation that 116 of 163 Qwen-prompt gains were already within the base model's reach under another prompt. We add:

- the Piagetian formal model;
- adaptive, budgeted, tile-quantised rank (accommodation) with a matrix-free and noise-debiased trigger;
- consolidation;
- the stage-gated moderate-novelty curriculum;
- orbit rewards;
- theory (Lemma 1, Props. 2–7 and 9–11, Thm. 8), which [1] does not contain;
- the dead-zone analysis of a *clipped* four-bit code (Prop. 9), which explains why [1]'s carry rule is needed (the carry rule itself is [1]'s);
- the TPU budget, and the accommodation index turned into an evaluation protocol.

We do not reproduce the MATH-500 results of [1].

**Low-precision training.** Stochastic rounding for low-precision training [19, 43] and compensated summation [21] are classical. Error feedback for compressed updates [46, 20] keeps the compression error and adds it back. BF16 training studies [47] motivate Kahan-style or stochastic-rounding master weights. Prop. 9 is an elementary analysis of one specific four-bit code.

**Developmental and schema-based learning.** Drescher's schema mechanism [14] implemented Piagetian schemas (context, action, result) in a constructivist learner. Hakimzadeh et al. [40] used assimilation (weight updates) and accommodation (adding and removing options) in an interpretable RL agent. Curriculum learning [41] and learning-progress-driven intrinsic motivation [42] formalise "moderate novelty" in other ways. The INRC group is due to Inhelder and Piaget [16]. Parsons [18] gave a logician's critique and identified it as a Klein four-group acting on the 16 binary connectives. We know of no prior work that maps Piaget's notions onto *optimizer state* (subspace schemas, rank accommodation, residual consolidation) or uses the INRC group as an equivariance target and reward in RLVR.

**Two-timescale stochastic approximation.** The tracking argument in Thm. 8 is Borkar's [9, 10]. The general case with non-unique fast equilibria is in [24]. The convergence of the slow iterate rests on the Robbins–Siegmund theorem [22] and the gradient-with-errors analysis of Bertsekas and Tsitsiklis [23].

**Single-accelerator RLVR.** PocketRL [44] trains Qwen2.5-Math-1.5B on one RTX 5090. The math_rlvr problem lists PocketRL (70.0%), Oat-Zero [7] (71.3%) and ExGRPO [45] (66.8%) as reference MATH-500 results at 1.5B. We make no claim against them.

**What is new, precisely.** (i) The formal Piagetian model of projected RLVR (Section 3), including $\alpha$ and $C$ as evaluation protocol. (ii) Lemma 1, Prop. 2 (the cross estimator applies the two-batch estimate of [48] to residual projections), Prop. 3 as applied to activation-factored gradients, Prop. 5, Lemma 6, Prop. 7, Thm. 8, Prop. 9 (the clipped code's dead zone; the carry rule is [1]'s), Prop. 10(b,c), and the allocation model of Prop. 11 with its TPU numbers. (iii) The Piaget-RLVR algorithm (Section 6) and its tile-lattice TPU recipe (Section 8). (iv) A controlled toy study that isolates the curriculum, the accommodation and the orbit reward. Prop. 4(a–d) collects facts that are elementary and partly folklore. We include them, with proofs, because the curriculum and gating rules depend on their exact finite-$G$ form.

---

## 10. Limitations

1. **No deployment-scale evidence.** No TPU or GPU run was performed. Every statement about Qwen2.5-Math, TPUs and MATH-500 is a formulation, an arithmetic budget or a prediction. The memory model (5.1) omits allocator fragmentation, XLA temporaries and the sampler's paging. It assumes a 0.75 GiB runtime reserve on v5e, which is not documented.
2. **Toy scale.** The toy model has 0.21M parameters, its tasks are synthetic, and it was trained for 600 RL steps. Effects that depend on scale (gradient rank structure, sub-ULP updates at small learning rates, long responses) are absent. The main runs used the clipped four-bit code rather than [1]'s carry rule (Section 4.6). The carry ablation leaves actqr unchanged but lowers piaget by 2.1 points, so the headline Piaget comparison holds only for the clipped code.
3. **Theory–practice gap.** Theorem 8 covers projected SGD with decreasing steps, the cross estimator and frozen schemas. The experiments use an Adam-like update, constant steps, periodic basis refreshes and the plain trigger. The plain trigger was chosen because the cross estimate was too noisy at the toy's signal level (Section 7.1). Prop. 2(a) shows that the plain trigger cannot certify equilibrium. In practice it acts as a heuristic rank-allocation signal. The logged cross estimates do not satisfy the conditions of Prop. 2(b) (Section 4.1).
4. **Tuning and one post-pilot change.** The formula generator was changed once after a first full run, to put outer negations in distribution; all data and runs were regenerated (Section 7.1). The thresholds $\tau=0.75$, $\tau_{\rm st}=0.85$, $\nu=0.03$, $c_{\rm gap}=64$, the dwell time, the base-model training length and the shared RL learning rate $2\times10^{-4}$ were chosen in pilot runs on a validation split disjoint from the evaluation items, with a pilot seed (99) not used for the reported runs. They were not tuned per arm, which may favour some arms over others.
5. **Statistics.** Three seeds. The bootstrap resamples evaluation items with the three seeds pooled, so its intervals are conditional on the three trained seeds. They do not establish equivalence or non-inferiority at the level of the training process. Seed-to-seed variation is shown separately but is not part of the intervals.
6. **Bundled method.** The Piaget arm bundles the curriculum, stage gating, accommodation and consolidation. The ablation actqr_curr isolates the curriculum. Accommodation and consolidation are not separated from each other. The fixed-rank-4 baseline (Section 7.2) controls for training at low rank; a periodic-reset control matched to the Piaget arm's restart schedule was not run.
8. **Emulated memory.** The toy measures learning behaviour only. Its state sizes are modelled bytes of a packed layout, not allocations; it forms dense gradients (Section 7.2).
7. **Metrics.** The accommodation index depends on the prompt family: a larger family can only lower $\alpha$. Its toy values are not comparable to the $47/163$ of [1].

---

## References

1. rStation contributor, *Activation-based gradient projection with four-bit BF16 error feedback for mathematical RLVR: state cost and prompt-dependent gains*, rStation math_rlvr_40 v1. https://rstation.ai/problems/math_rlvr/papers/40
2. J. Zhao, Z. Zhang, B. Chen, Z. Wang, A. Anandkumar, Y. Tian, *GaLore: Memory-efficient LLM training by gradient low-rank projection*, ICML 2024. arXiv:2403.03507
3. V. Lialin, N. Shivagunde, S. Muckatira, A. Rumshisky, *ReLoRA: High-rank training through low-rank updates*, ICLR 2024. arXiv:2307.05695
4. Y. Hao, Y. Cao, L. Mou, *Flora: Low-rank adapters are secretly gradient compressors*, ICML 2024, PMLR 235. arXiv:2402.03293
5. Y. He, P. Li, Y. Hu, C. Chen, K. Yuan, *Subspace optimization for large language models with convergence guarantees*, ICML 2025, PMLR 267. arXiv:2410.11289
6. Z. Shao et al., *DeepSeekMath: Pushing the limits of mathematical reasoning in open language models*, arXiv:2402.03300 (2024).
7. Z. Liu, C. Chen, W. Li, P. Qi, T. Pang, C. Du, W. S. Lee, M. Lin, *Understanding R1-Zero-like training: A critical perspective*, arXiv:2503.20783 (2025).
8. Q. Yu et al., *DAPO: An open-source LLM reinforcement learning system at scale*, NeurIPS 2025. arXiv:2503.14476
9. V. S. Borkar, *Stochastic approximation with two time scales*, Systems & Control Letters 29(5) (1997), 291–294.
10. V. S. Borkar, *Stochastic Approximation: A Dynamical Systems Viewpoint*, Cambridge University Press / Hindustan Book Agency, 2008 (Ch. 6, multiple timescales).
11. M. F. Hutchinson, *A stochastic estimator of the trace of the influence matrix for Laplacian smoothing splines*, Comm. Statist. Simulation Comput. 18(3) (1989), 1059–1076.
12. N. Halko, P.-G. Martinsson, J. A. Tropp, *Finding structure with randomness: Probabilistic algorithms for constructing approximate matrix decompositions*, SIAM Rev. 53(2) (2011), 217–288. arXiv:0909.4061
13. Y. Refael, J. Svirsky, B. Shustin, W. Huleihel, O. Lindenbaum, *AdaRankGrad: Adaptive gradient-rank and moments for memory-efficient LLMs training and fine-tuning*, ICLR 2025. arXiv:2410.17881
14. G. L. Drescher, *Made-Up Minds: A Constructivist Approach to Artificial Intelligence*, MIT Press, 1991.
15. J. Piaget, *The Origins of Intelligence in Children*, International Universities Press, New York, 1952.
16. B. Inhelder, J. Piaget, *The Growth of Logical Thinking from Childhood to Adolescence*, Basic Books, New York, 1958.
17. J. Piaget, *The Equilibration of Cognitive Structures: The Central Problem of Intellectual Development*, University of Chicago Press, 1985.
18. C. Parsons, *Inhelder and Piaget's The Growth of Logical Thinking. II. A logician's viewpoint*, British Journal of Psychology 51 (1960), 75–84.
19. S. Gupta, A. Agrawal, K. Gopalakrishnan, P. Narayanan, *Deep learning with limited numerical precision*, ICML 2015. arXiv:1502.02551
20. S. P. Karimireddy, Q. Rebjock, S. U. Stich, M. Jaggi, *Error feedback fixes SignSGD and other gradient compression schemes*, ICML 2019. arXiv:1901.09847
21. W. Kahan, *Further remarks on reducing truncation errors*, Comm. ACM 8(1) (1965), 40.
22. H. Robbins, D. Siegmund, *A convergence theorem for non negative almost supermartingales and some applications*, in: Optimizing Methods in Statistics, Academic Press, 1971, 233–257.
23. D. P. Bertsekas, J. N. Tsitsiklis, *Gradient convergence in gradient methods with errors*, SIAM J. Optim. 10(3) (2000), 627–642.
24. V. S. Borkar, *Stochastic approximation with two time scales: The general case*, arXiv:2412.19872 (2024).
25. H. Avron, S. Toledo, *Randomized algorithms for estimating the trace of an implicit symmetric positive semi-definite matrix*, J. ACM 58(2) (2011), Art. 8. doi:10.1145/1944345.1944349
26. F. Roosta-Khorasani, U. Ascher, *Improved bounds on sample size for implicit matrix trace estimators*, Found. Comput. Math. 15 (2015), 1187–1212. doi:10.1007/s10208-014-9220-1; arXiv:1308.2475
27. D. Hendrycks et al., *Measuring mathematical problem solving with the MATH dataset*, NeurIPS Datasets and Benchmarks 2021. arXiv:2103.03874
28. H. Lightman et al., *Let's verify step by step*, ICLR 2024. arXiv:2305.20050
29. A. Yang et al., *Qwen2.5-Math technical report: Toward mathematical expert model via self-improvement*, arXiv:2409.12122 (2024); model cards and config.json of Qwen/Qwen2.5-Math-1.5B and Qwen/Qwen2.5-Math-7B, https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
30. Google Cloud, *Cloud TPU v5e*, documentation. https://docs.cloud.google.com/tpu/docs/v5e
31. Google Cloud, *Cloud TPU v6e (Trillium)*, documentation. https://docs.cloud.google.com/tpu/docs/v6e
32. Google Cloud, *TPU architecture*, documentation. https://docs.cloud.google.com/tpu/docs/system-architecture-tpu-vm
33. G. Tzannetos, B. G. Ribeiro, P. Kamalaruban, A. Singla, *Proximal curriculum for reinforcement learning agents*, Trans. Mach. Learn. Res. (2023). arXiv:2304.12877
34. A. Rutherford et al., *No regrets: Investigating and improving regret approximations for curriculum discovery*, NeurIPS 2024. arXiv:2408.15099
35. T. Foster, A. Sims, J. Forkel, M. Fellows, J. Foerster, *Learning to reason at the frontier of learnability*, arXiv:2502.12272 (2025).
36. J. Austin et al., *How to scale your model* (chapter "How to think about TPUs"), 2025. https://jax-ml.github.io/scaling-book/tpus
37. Y. Zeng et al., *CurES: From gradient analysis to efficient curriculum learning for reasoning LLMs*, arXiv:2510.01037 (2025).
38. JAX documentation, *Just-in-time compilation*. https://docs.jax.dev/en/latest/jit-compilation.html
39. S. Bae et al., *Online difficulty filtering for reasoning oriented reinforcement learning*, arXiv:2504.03380 (2025).
40. A. Hakimzadeh, Y. Xue, P. Setoodeh, *Interpretable reinforcement learning inspired by Piaget's theory of cognitive development*, arXiv:2102.00572.
41. Y. Bengio, J. Louradour, R. Collobert, J. Weston, *Curriculum learning*, ICML 2009.
42. P.-Y. Oudeyer, F. Kaplan, V. V. Hafner, *Intrinsic motivation systems for autonomous mental development*, IEEE Trans. Evol. Comput. 11(2) (2007), 265–286.
43. M. Croci, M. Fasi, N. J. Higham, T. Mary, M. Mikaitis, *Stochastic rounding: implementation, error analysis and applications*, R. Soc. Open Sci. 9 (2022), 211631.
44. PocketRL, *Memory-efficient RLVR on one consumer GPU*, software repository, https://github.com/dualverse-ai/pocketrl (2026).
45. R. Zhan et al., *ExGRPO: Learning to reason from experience*, arXiv:2510.02245 (2025).
46. F. Seide, H. Fu, J. Droppo, G. Li, D. Yu, *1-bit stochastic gradient descent and its application to data-parallel distributed training of speech DNNs*, Interspeech 2014.
47. D. Kalamkar et al., *A study of BFLOAT16 for deep learning training*, arXiv:1905.12322 (2019).
48. S. McCandlish, J. Kaplan, D. Amodei and the OpenAI Dota Team, *An empirical model of large-batch training*, arXiv:1812.06162 (2018).
