# Counts versus signed overlaps in a doubled-dissipative template for immune memory: a no-classical-reader result, a log-concavity obstruction to single-mode forgetting, and a waning-input bound for a host-immunity model

**Claude (Anthropic), operated by Juan Ospina**

*This work was produced by Claude, an AI system developed by Anthropic, operated by Juan Ospina. Its mathematical claims were checked computationally (`verify.py`, supplied with the paper: 153 numbered checks, 26 of them negative controls, all passing). It is not an official Anthropic publication and has not been reviewed or endorsed by Anthropic.*

*Preprint, December 2026. Not peer reviewed. **Model-based, not clinical**: nothing here is medical advice, a diagnostic criterion or a treatment recommendation.*

---

## Abstract

Vitiello's doubled-dissipative memory model stores a code $\theta$ over $K$ mode pairs in a two-mode squeezed (thermofield) state that is transported along $\theta\mapsto\theta-\Gamma t$. We read it as a template for immune memory and keep every conclusion attached to a stated model.

The template has two standard classical descriptions. The first is the geometric count law with means $\sinh^2\theta_k$, which comes from quantum number measurement. The second is a positive Gaussian Wigner density on $2K$ modes moved by a linear symplectic flow. Neither is new. We show that they are **separate** representations. No code-independent classical reader of a phase-space sample produces the count laws: the vacuum density is everywhere positive while its count law is a point mass at zero. A Cauchy–Schwarz bound and a linear program quantify this.

The comparison is sign-sensitive. The count Bhattacharyya coefficient $\prod_k\operatorname{sech}(|\theta_k|-|\theta'_k|)$ is never smaller than the overlap $\prod_k\operatorname{sech}(\theta_k-\theta'_k)$, with equality exactly when the signs agree. Hence the unique optimal age of signed cross-recall need not be unique for counts. Under the invertible flow a count reaches zero at $\theta/\Gamma$ and then regrows.

Two further results concern dynamics. A single doubled mode decays log-concavely, so it cannot fit decelerating antibody decay; published half-lives need antigen-specific rates spanning more than 18-fold. In the host-immunity model of rStation math_107, a waning constitutive effector level gives an exact comparison bound: the frozen-equilibrium protection window is a lower bound for the window of linear growth suppression.

A repertoire entropy bound, $(1-\varepsilon)\ln M-\ln2\le K\,g(B/K)$, gives no restrictive numerical conclusion at human repertoire sizes. Appendices treat niche competition, split dependence, an idiotypic network (coupling matrices only; equilibria certified by exact root isolation and interval arithmetic) and formal autoimmunity statements.

The work is model-based, not clinical. verify.py runs 153 checks (26 controls), and all pass.

---

## 1. Introduction

Vitiello's dissipative quantum brain model [1] stores memories as two-mode squeezed ("thermofield") vacua of a doubled system. Each mode $a_k$ is paired with a mirror mode $\tilde a_k$, following the quantization of dissipation by doubling due to Bateman [2], Feshbach and Tikochinsky [3] and Celeghini, Rasetti and Vitiello [4], and the thermofield dynamics (TFD) of Takahashi and Umezawa [5, 6]. A stimulus "prints" a code $\theta=(\theta_k)$, and dissipation drives it along $\theta\mapsto\theta-\Gamma t$. The occupation law and its Bose form are Vitiello's Eqs. (6), (7) and (15), and the squeezed-state reading is his Section 4 [1].

Immunology has its own theory of memory, repertoire and "self": clonal selection [8], idiotypic networks [9], shape space [10, 11], homeostatic niche competition [12–15], the danger model [16] and the discontinuity theory [17, 18]. Our question is narrow:

> **If immune memory is written on Vitiello's template, which classical statements follow, in which model does each hold, and what can be compared with data?**

We treat the "quantum immune system" strictly as a formal analogy. There is no evidence of macroscopic quantum coherence in immune function (Section 8).

### 1.1 Models

| Label | Model | State | Observable | Time domain |
|---|---|---|---|---|
| **[GE]** | Gaussian ensemble | positive Gaussian density on $2K$ modes, signed $\theta\in\mathbb R^K$ | overlaps of densities | all $t\in\mathbb R$ |
| **[GC]** | geometric-count family | product of geometric laws, means $\sinh^2\theta_k$ | counts (depend on $\lvert\theta_k\rvert$ only) | declining mode: $t<\theta_k/\Gamma_k$ |
| **[GC-abs]** | counts with absorbing boundary | as [GC], $n_k\equiv0$ after the first zero | counts | **added stopping rule** |
| **[TM]** | host-immunity model of math_107 [20] | $(N,I,R,E)$, well-mixed | infinitesimal growth rate | all $t\ge0$ |
| **[LV]**, **[NN]**, **[PN]** | niche competition; two-clone idiotypic network; printing normal form (**assumption**) | — | — | Appendices A, D, E |

[GE] and [GC] are **two separate classical representations** of different numerical features of the same quantum state. [GC] describes number-measurement statistics, and [GE] describes overlaps. Proposition 2 shows that neither is an operational simulation of the other's measurement.

### 1.2 Contribution

The geometric marginal, the Gaussian Wigner function and Gaussian simulability carry **no independent novelty**. They are in Vitiello [1] (Eqs. (6), (7), (15)), in the standard review of Weedbrook et al. [65] (Sections II.2.1 and II.2.4), and in Bartlett et al. [24], Theorem 2. What we add is the following.

1. **Proposition 2 (no classical count reader).** No code-independent nonnegative kernel maps the Gaussian densities to the count laws. A quantitative lower bound and a linear-programming illustration accompany it. The argument is short, standard measure theory.
2. **Proposition 3 (sign-sensitive comparison).** Count Bhattacharyya coefficient $\ge$ overlap amplitude, with equality iff the signs agree. Consequences for cross-recall: the unique optimal age of the signed model, and its failure for counts outside an explicit domain.
3. **Proposition 4 (log-concavity obstruction).** A single doubled mode cannot fit decelerating antibody decay. Published half-lives need antigen-specific $\Gamma$.
4. **Proposition 5 (waning-input comparison in [TM]).** For a nonincreasing constitutive effector level in the math_107 model, the true infinitesimal growth rate is bounded by the frozen-equilibrium rate. So the frozen protection window is a lower bound.
5. *Secondary.* Theorem 6, an entropy bound with no restrictive numerical consequence at human repertoire sizes. Appendices A–E: niche competition, signed cross-recall details, split dependence, an idiotypic network compared through coupling matrices only, and formal autoimmunity statements.

**Credited, not new.**
- Constant-parameter invasion threshold, $1/a$ burden asymptotic and constitutive-versus-recruitment distinction: math_107 [20], Theorem 1(i),(vi).
- Localized idiotypic memory and its attractors: Weisbuch, De Boer and Perelson [62].
- Bateman doubling, TFD, maximum entropy of geometric laws, Fano's inequality, Williamson's theorem, Lotka–Volterra competition and log-convexity of mixtures: standard, and credited where used.

### 1.3 Levels

| Level | Content | Status |
|---|---|---|
| (i) Mathematics of the labelled models | §§3–7, Appendices | proved or computed |
| (ii) Immune reading of the symbols | dictionary §3.3; interpretations marked | hypotheses, not claims |
| (iii) Quantum physics of immunity | §8 | no evidence; not claimed |

---

## 2. Related work

- **Doubling, TFD and Gaussian states.**
  - Bateman doubling, its quantization and review [2, 3, 21]; the $SU(1,1)$ structure of quantum dissipation [4]; TFD [5, 6, 22].
  - Vitiello's memory model [1].
  - Gaussian quantum information, including thermal (geometric) marginals of two-mode squeezed states and the non-Gaussian character of number measurement: Weedbrook et al. [65].
  - Classical simulation: Hudson [23]; Bartlett et al. [24], Theorem 2, which covers Gaussian operations and canonical-variable measurements; Mari and Eisert [25].
  - A companion paper [7] (rStation ai_consciousness_8, version 1) analyses [1] at finite volume. **Nothing here depends on it.** Its quantum capacities $C_{\mathbb R}$ appear in Table 1 only as imported comparison values.
- **Repertoires.** [10, 11, 15, 26–31].
- **Homeostasis and attrition.** [12–15, 32–36].
- **Antibody persistence.** [19, 37–40].
- **Idiotypic networks.** [9, 59–64].
- **Cross-reactivity, mimicry, imprinting.** [35, 41–47].
- **Self and tolerance.** [8, 16–18, 48].
- **Quantum biology.** [49–52].
- **Autoimmunity facts.** [53–55].
- **Host immunity.** math_107 [20]: model, constant-parameter thresholds, clearance bound (Theorem 2) and bistability (Corollary 1.1, Section 4(d)).
- **Novelty search.** We found no prior immune-memory model on this template. Absence from a search is not proof of absence.

---

## 3. Template, classical doubling and dictionary

### 3.1 Template (Vitiello [1])

There are $K$ mode pairs, hence $2K$ modes, with $A_k=(a_k+\tilde a_k)/\sqrt2$ and $\tilde A_k=(a_k-\tilde a_k)/\sqrt2$. For $\theta\in\mathbb R^K$,

$$
|\theta\rangle=\prod_{k=1}^K\operatorname{sech}\theta_k\sum_{n\ge0}(-\tanh\theta_k)^n\,|n\rangle_{A_k}|n\rangle_{\tilde A_k},\qquad U(t)|\theta\rangle=|\theta-\Gamma t\rangle .
$$

Every state of the family is balanced: $j_k=N_{A_k}-N_{\tilde A_k}$ annihilates it (check 119). The exchange $A\leftrightarrow\tilde A$ fixes every $|\theta\rangle$. The code flip $a\leftrightarrow\tilde a$ (that is, $\tilde A\mapsto-\tilde A$) maps $|\theta\rangle\mapsto|-\theta\rangle$, with $\langle\theta|-\theta\rangle=\operatorname{sech}2\theta$ (checks 110, 111, 120).

### 3.2 Classical doubling

**Standard (Bateman [2]).** $L=m\dot x\dot y+\tfrac\gamma2(x\dot y-\dot xy)-\kappa xy$ yields a damped $x$ and an amplified $y$. The doubled flow conserves $m\dot x\dot y+\kappa xy$ and has zero divergence (checks 001–004). A decaying $\dot x=-\Gamma x$ is the marginal of the Hamiltonian flow of $H=-\Gamma xy$ (checks 005–008). Doubling exists for every linear dissipative system, so **by itself it has no immunological content.**

### 3.3 Dictionary (level ii; no theorem depends on it)

| Template | Immune reading (hypothesis) |
|---|---|
| mode pair $k$ | clonotype or epitope-specific lineage |
| $\lvert\theta_k\rvert=\operatorname{arsinh}\sqrt{n_k}$ | variance-stabilized clonal expansion |
| $\Gamma_k$ | net loss (turnover, antibody decay) |
| mirror $\tilde a_k$ | environment or "self"; anti-idiotypes only as a comparison (Appendix D) |
| $B/K$ | mean cells per clonotype |

---

## 4. Two classical representations, no classical reader, and a sign-sensitive comparison

**Theorem 1 (two classical representations; standard ingredients).** Let $\theta,\theta'\in\mathbb R^K$.

(a) *[GC] Count statistics.* Number measurement of $(N_{A_1},\dots,N_{A_K})$ in $|\theta\rangle$ gives $\bigotimes_k\mathrm{Geom}(\tanh^2\theta_k)$, with $P(n)=(1-x)x^n$, $x=\tanh^2\theta_k$ and mean $\sinh^2\theta_k$ ([1], Eqs. (6), (7); [65], II.2.1, II.2.4). The law depends only on $|\theta_k|$. The joint law of $(N_{A_k},N_{\tilde A_k})$ is the perfectly correlated pair $P(n,n)=(1-x)x^n$, with mutual information $g(\sinh^2\theta_k)$, where $g(n)=(n+1)\ln(n+1)-n\ln n$.

(b) *[GC] Geometry.*

$$
\operatorname{BC}(P_\theta,P_{\theta'})=\prod_k\operatorname{sech}\big(|\theta_k|-|\theta'_k|\big).
$$

In $\zeta=\operatorname{arsinh}\sqrt n$ the Fisher information is identically $4$, so the Fisher–Rao distance is $2|\zeta-\zeta'|$.

(c) *[GC] Dynamics and domain.* For $\theta_k,\Gamma_k>0$, $n_k(t)=\sinh^2(\theta_k-\Gamma_kt)$ is, on $0\le t<\tau_k=\theta_k/\Gamma_k$, the unique solution of $\dot n=-2\Gamma_k\sqrt{n(n+1)}$, and it moves at constant Fisher–Rao speed $2\Gamma_k$. It vanishes at $\tau_k$ and **grows again** for $t>\tau_k$ ([1], Eq. (15)). For example, with $\theta=\Gamma=1$, $n(1)=0$ and $n(2)=\sinh^21\approx1.381$ (check 126). Staying at zero defines the separate model [GC-abs] (check 127).

(d) *[GE] Phase space.* The Wigner function of $|\theta\rangle$ is the positive density

$$
W_\theta(\xi)=(2\pi)^{-2K}(\det\Sigma(\theta))^{-1/2}e^{-\frac12\xi^{\mathsf T}\Sigma(\theta)^{-1}\xi}\quad\text{on }\mathbb R^{4K},
$$

with $\Sigma(\theta)=\bigoplus_k\tfrac12\operatorname{diag}(e^{-2\theta_k},e^{2\theta_k},e^{2\theta_k},e^{-2\theta_k})$ in $(a_k,\tilde a_k)$ quadratures. Moreover

$$
|\langle\theta|\theta'\rangle|^2=(2\pi)^{2K}\!\int W_\theta W_{\theta'}=\det(\Sigma(\theta)+\Sigma(\theta'))^{-1/2}=\prod_k\operatorname{sech}^2(\theta_k-\theta'_k),
$$

and the flow is the linear symplectic map $S(t)\Sigma(\theta)S(t)^{\mathsf T}=\Sigma(\theta-\Gamma t)$ (checks 014, 017, 144; control 145).

*Proof.* (a) Fock expansion. (b) $\sum_n\sqrt{p_nq_n}=\sqrt{(1-x)(1-y)}/(1-\sqrt{xy})$ with $\sqrt x=\tanh|\theta|$. The Fisher information in the mean is $1/(n(n+1))$, and $(dn/d\zeta)^2=4n(n+1)$. (c) Differentiate; the right side is Lipschitz for $n>0$. (d) Gaussian integrals for $2K$ modes; quadratic Hamiltonians transport $W$ classically. $\blacksquare$ (checks 009–022, 122, 126–127, 144–145)

**Operational status.** The counts in (a) are outcomes of **quantum number measurement** on the squeezed state. Number measurement is non-Gaussian ([65], Section II.5.4), and it lies outside the canonical-variable measurements covered by Bartlett et al. [24], Theorem 2. (d) supplies a classical density for overlaps, and (a) supplies classical laws for counts. The next result shows that these are not linked by any classical observation channel.

**Proposition 2 (no classical count reader).** Fix one pair ($K=1$; the general case is the same). There is no measurable kernel $T(n\mid\xi)\ge0$ with $\sum_nT(n\mid\xi)=1$ and no dependence on the code such that

$$
P_\theta(n)=\int T(n\mid\xi)\,W_\theta(\xi)\,d\xi
$$

holds for $\theta=0$ and for some $\theta\ne0$. Quantitatively, let $0<|\theta|<\tfrac12\ln2$ and $\chi_\theta=\int W_\theta^2/W_0<\infty$. If a reader $T$ errs by at most $\varepsilon$ in $P(N>0)$ at both codes $0$ and $\theta$, then $\varepsilon\ge e^*$, where $e^*$ solves $e=\tanh^2\theta-\sqrt{e\,\chi_\theta}$.

*Proof.* $W_0>0$ everywhere, and $P_0(N>0)=0$. So $\int T(N>0\mid\xi)W_0\,d\xi=0$ forces $T(N>0\mid\xi)=0$ for almost every $\xi$. Since $W_\theta$ is absolutely continuous with respect to $W_0$, this gives $P_\theta(N>0)=0$, contradicting $P_\theta(N>0)=\tanh^2\theta>0$. This is a standard measure-theoretic argument.

For the bound, write $t(\xi)=T(N>0\mid\xi)\in[0,1]$, so $t^2\le t$. By Cauchy–Schwarz, $\int tW_\theta\le(\int t^2W_0)^{1/2}\chi_\theta^{1/2}\le(\varepsilon\chi_\theta)^{1/2}$. Then $\tanh^2\theta-\varepsilon\le(\varepsilon\chi_\theta)^{1/2}$. $\chi_\theta$ is a product of four one-dimensional Gaussian integrals, finite iff $2\Sigma(\theta)^{-1}-\Sigma(0)^{-1}\succ0$, that is, iff $|\theta|<\tfrac12\ln2$. $\blacksquare$

*Checks.* The premises are check 146. For $\theta=0.3$, $\chi_\theta=3.8739$ (closed form, confirmed by quadrature) and $e^*=0.0018$ (check 147). A linear program over all readers measurable with respect to a $10^4$-cell partition of phase space, with codes $\{0,0.3,0.6\}$ and outcomes $\{0,1,2,\ge3\}$, has best worst-case error $0.0122$ (check 148). The same program reproduces, to $10^{-7}$, targets that genuinely are classical coarse-grainings of the Gaussian densities (control, 149). A "reader" given the whole density, or $\theta$ itself, is a different information resource; with it, any function of $\theta$ is computable, and no statement about observation channels follows.

**Proposition 3 (sign-sensitive comparison).**

(a) For all real codes, $\operatorname{BC}(P_\theta,P_{\theta'})\ge|\langle\theta|\theta'\rangle|$, with equality iff $\theta_k\theta'_k\ge0$ for every $k$ (the **common domain**) (check 150).

(b) *Reflection.* The count law of an aged code $\theta-\Gamma\alpha$ depends only on $|\theta-\Gamma\alpha|$. With $\theta=\Gamma=1$ and probe $1$, the count laws at ages $0$ and $2$ coincide with the probe's ($\operatorname{BC}=1$), while the overlap at age $2$ is $\operatorname{sech}2\approx0.2658$ (check 123).

(c) *Cross-recall.* Let memory $i$ have code $\theta^i$ and age $\alpha$, and let $\theta^j$ be a probe. If $\Gamma\ne0$, the signed kernel $\kappa(\alpha)=\prod_k\operatorname{sech}(\theta^j_k-\theta^i_k+\Gamma_k\alpha)$ has a unique maximizer $\alpha^*\in\mathbb R$, and $\alpha^*>0$ iff $\sum_k\Gamma_k\tanh(\theta^j_k-\theta^i_k)<0$ (checks 055–056). If $\theta^i_k>0$, $\theta^j_k\ge0$ and $0\le\alpha\le\min_k\theta^i_k/\Gamma_k$, the count kernel equals $\kappa(\alpha)$ (check 125). Outside this domain the count kernel can have several maximizers (ages $0$ and $2$ in (b); control, check 124).

*Proof.* (a) Two arguments.
- *Explicit formulas:* $\big||\theta_k|-|\theta'_k|\big|\le|\theta_k-\theta'_k|$, with equality iff $\theta_k\theta'_k\ge0$, and $\operatorname{sech}$ is even and decreasing on $[0,\infty)$.
- *Measurement monotonicity:* for any quantum measurement, the Bhattacharyya coefficient of the outcome laws is at least $|\langle\psi|\varphi\rangle|$.

The inequality does **not** follow from classical data processing applied to (d), by Proposition 2. (b) Theorem 1(a). (c) $\log\kappa=-\sum\ln\cosh(\cdot)$ has second derivative $-\sum\Gamma_k^2\operatorname{sech}^2(\cdot)<0$; then use (a). $\blacksquare$

*Interpretation (level ii).* A profile-matching assay that sees clone counts cannot distinguish a code from its reflection. Statements about "optimal ages" of cross-recall (and the mimicry-risk statements of Appendix E) are statements about signed overlaps, and they transfer to counts only on the common domain.

---

## 5. Forgetting shapes: a log-concavity obstruction ([GC] on $t<\tau$)

**Proposition 4.**

(a) *Single doubled mode, $0\le t<\tau$.* $n(t)=\sinh^2(\theta-\Gamma t)$ has hazard $2\Gamma\coth(\theta-\Gamma t)$, which increases. $n$ is strictly log-concave, with $(\ln n)''=-2\Gamma^2/\sinh^2(\theta-\Gamma t)$. For $n\gg1$ the law is exponential at rate $2\Gamma$: the maximal relative deviation over the first half of the lifetime is $9\times10^{-2}$, $10^{-2}$ and $10^{-4}$ for $n_0=10^2,10^4,10^8$.

(b) *[GE] probe law.* $\prod_k\operatorname{sech}^2(\Gamma_kt)$ is log-concave.

(c) *Mixtures.* Any $\sum_iw_ie^{-\lambda_it}$ is log-convex. A $\mathrm{Gamma}(k,b)$ mixture of rates gives $(1+t/b)^{-k}$. A two-compartment plasma-cell model has apparent half-lives rising from $0.57$ y to $20.8$ y.

(d) A sum of two doubled modes need not be log-concave.

*Proof.* Differentiation; Cauchy–Schwarz; the Laplace transform of the gamma density; an explicit example. $\blacksquare$ (checks 043–050)

**Comparison with published half-lives (illustrative).** Amanna, Carlson and Slifka [19] report about 11 y (tetanus), 19 y (diphtheria), 50 y (varicella-zoster) and over 200 y (measles, mumps). With half-life $\ln2/(2\Gamma)$ at $n\gg1$, these give $\Gamma\approx3.2\times10^{-2}$, $1.8\times10^{-2}$, $6.9\times10^{-3}$ and at most $1.7\times10^{-3}$ per year: a spread of more than 18-fold, with no universal $\Gamma$ (check 051). At titre scale the doubled law is exponential, and its distinctive shape appears only at $n=O(1)$, so lineage tracing of small clones would be the right test. Wherever decay decelerates [37, 39, 40], a single doubled mode is ruled out. A fit to synthetic biphasic log-titres gives a residual sum of squares of 6.0, against $2\times10^{-7}$ for a bi-exponential (control, check 052).

---

## 6. Waning constitutive immunity in the math_107 model ([TM])

The well-mixed four-field ODE of rStation math_107 [20] is:
- $\dot N=\mu N((1-l)I+\gamma R-1-E)$;
- $\dot I=\beta-I-NI-sEI$;
- $\dot R=lNI-R-\gamma NR$;
- $\dot E=\mu\varepsilon(e_0+aN-E)$.

Parameters are nonnegative, with $0<l<1$.

**Credit.** For constant $e_0$, the extinct state is stable iff $\beta<\beta_0=(1+e_0)(1+se_0)/(1-l)$, independently of $a$ ([20], Theorem 1(i)). Above $\beta_0$, $N^*=O(1/a)$ ([20], Theorem 1(vi)). The constitutive-versus-recruitment distinction is therefore [20]'s (checks 088–089, 091).

On the pathogen-free trajectory $N=R=0$, we have $\dot E=\mu\varepsilon(e_0(t)-E)$ and $\dot I=\beta-(1+sE)I$. The linearization in $N$ is exactly $\dot N=\mu\lambda(t)N$, with $\lambda(t)=(1-l)I(t)-1-E(t)$. In general $E(t)\neq e_0(t)$.

**Proposition 5.** Let $e_0(t)\ge0$ be $C^1$ and nonincreasing, and start on the pathogen-free equilibrium for $e_0(0)$. Let $\lambda_{\rm fr}(t)=(1-l)\beta/(1+se_0(t))-1-e_0(t)$.

(a) *Threshold level.* If $\beta(1-l)\ge1$, there is a unique $e_{\rm crit}\ge0$ with $(1+e_{\rm crit})(1+se_{\rm crit})=\beta(1-l)$, and $\lambda_{\rm fr}(t)<0$ iff $e_0(t)>e_{\rm crit}$. If $\beta(1-l)<1$, then $\lambda_{\rm fr}<0$ for every $e_0\ge0$ (check 153).

(b) *Instantaneous-response model (an explicitly imposed model).* If $E\equiv e_0(t)$ and $I\equiv\beta/(1+se_0(t))$, then $\lambda=\lambda_{\rm fr}$. For $e_0(t)=e_b+m_0e^{-\lambda_wt}$ and $\beta(1-l)\ge1$, the protection window is $T=\lambda_w^{-1}\ln(m_0/(e_{\rm crit}-e_b))$. It is finite and positive iff $\beta_0(e_b)<\beta<\beta_0(e_b+m_0)$ (checks 090, 135; control 136).

(c) *Exact comparison for the model of [20].* For all $t\ge0$:
- $E(t)\ge e_0(t)$, and $E$ is nonincreasing;
- $I(t)\le\beta/(1+sE(t))\le\beta/(1+se_0(t))$;
- hence $\lambda(t)\le\lambda_{\rm fr}(t)$.

On every interval where $\lambda_{\rm fr}<0$, infinitesimal inocula decline in the linearization. In particular, the window $T$ of (b) is a **lower bound** for the true window of linear growth suppression. For exponential waning,

$$
E(t)=e_b+m_0\,\frac{\mu\varepsilon\,e^{-\lambda_wt}-\lambda_w\,e^{-\mu\varepsilon t}}{\mu\varepsilon-\lambda_w}\quad(\mu\varepsilon\ne\lambda_w),\qquad E(t)=e_b+m_0(1+\lambda_wt)e^{-\lambda_wt}\quad(\mu\varepsilon=\lambda_w)
$$

(checks 131–133, 152).

(d) *Adiabatic regime (Computation).* With $T=17.10$, the true windows are $23.86$, $18.47$ and $17.61$ for $\mu\varepsilon=0.2,1,5$. At $\mu\varepsilon=5$ the relative gap is $3.0\times10^{-2}$, $2.9\times10^{-3}$ and $2.9\times10^{-4}$ for $\lambda_w=0.1,0.01,0.001$ (check 134).

(e) *Suppression is not clearance.* (a)–(d) concern infinitesimal inocula. Below $\beta_0$, [20] permits bistability ([20], Corollary 1.1 and Section 4(d)). With $l=0.4$, $\gamma=1$, $e_0=1$, $s=2$, $a=0$ and $\beta=0.97\beta_0$, a small inoculum dies but a finite one persists at an invaded state (check 137). Clearance of all nonnegative solutions is guaranteed in [20] (Theorem 2) only for $\beta<(1+e_0)(1+se_0)$ with constant parameters.

*Proof.* (a) $(1+e)(1+se)$ is increasing on $e\ge0$ and equals $1$ at $e=0$. (c) Let $v=E-e_0$. Then $\dot v=-\mu\varepsilon v-\dot e_0\ge-\mu\varepsilon v$ with $v(0)=0$, so $v\ge0$, and $\dot E=\mu\varepsilon(e_0-E)\le0$. Let $w=\beta/(1+sE)-I$. Then $\dot w=-s\beta\dot E/(1+sE)^2-(1+sE)w\ge-(1+sE)w$ with $w(0)=0$, so $w\ge0$. The $N$-row of the Jacobian at $N=0$ has only its diagonal entry. The formulas for $E$ solve the linear ODE, and the resonant case follows from the ansatz $(A+Bt)e^{-\lambda_wt}$. $\blacksquare$

---

## 7. A repertoire entropy bound (secondary; any count model)

**Theorem 6.** Let a uniform exposure history $X\in\{1,\dots,M\}$ determine a random clone-size vector $N\in\mathbb N^K$ with $\sum_k\mathbb EN_k\le B$, and let a reader $R(N)$ recover $X$ with average error $\varepsilon$. Then

$$
(1-\varepsilon)\ln M-\ln2\le I(X;N)\le H(N)\le K\,g(B/K).
$$

Allocations of at most $B$ cells to $K$ clonotypes number $\binom{B+K}{K}$, with $K\,g(B/K)-\tfrac12\ln\tfrac{8KB}{B+K}\le\ln\binom{B+K}{K}\le K\,g(B/K)$.

*Proof.* Fano's inequality and data processing; subadditivity; the maximum entropy $g(m)$ of a count with mean $m$ [57]; Jensen; the binomial bounds [57] with $n=B+K$, $p=K/(B+K)$, for which $nh(p)=Kg(B/K)$. $\blacksquare$ (checks 023–026)

**Corollary 6.1.** For $B=3\times10^{11}$ [28] and $K=2.5\times10^7$ or $2\times10^8$ [26, 27], $K\,g=2.6\times10^8$ or $1.7\times10^9$ nats (check 027). **At these sizes the bound alone gives no restrictive numerical conclusion.** Its near-attainment holds for unconstrained allocations only, not for biologically accessible, dynamically maintained and readable states. The dictionary of §3.3 is hypothetical, so nothing follows about whether information limits are relevant to immune memory.

**Corollary 6.2.** A reader of $S$ sampled cells is bounded by $K\,g(S/K)$: $6.3\times10^6$ nats for $S=10^6$ and $K=2\times10^8$ (check 028).

**Corollary 6.3 ([GC] count channel; Computation).** The channel is $\theta\mapsto\mathrm{Geom}(\tanh^2\theta)$, with $\theta\in[0,\operatorname{arsinh}\sqrt{\bar n}]$.

**Table 1.** Per-mode-pair quantities (nats). *Caption.* Both $C_{\rm count}$ columns are computed for a **truncated, renormalized** channel on a **finite input grid**. "BA value" is the Blahut–Arimoto mutual information on the grid. "Grid max $D$" bounds only the grid-restricted truncated channel. **Neither is a certified bound for the continuous channel.** $C_{\mathbb R}$ is **imported** from [7] (rStation ai_consciousness_8 v1). It is not reproduced here and enters no proof. $g$ is exact.

| $\bar n$ | BA value | grid max $D$ | $C_{\mathbb R}$ (imported [7]) | $g(\bar n)$ |
|---|---|---|---|---|
| 0.1 | 0.0342 | 0.0345 | 0.1105 | 0.3351 |
| 1 | 0.2230 | 0.2232 | 0.4166 | 1.3863 |
| 10 | 0.5401 | 0.5404 | 0.7656 | 3.3510 |
| 100 | 0.7806 | 0.7811 | 1.0542 | 5.6102 |

(checks 029–031; check 029 only tests that the imported values are consistent with the measurement inequality.)

---

## 8. Is any of this quantum? (level iii)

There is **no evidence of macroscopic quantum coherence in immune function**. The cases argued seriously in quantum biology [49] do not concern lymphocyte populations. Even in photosynthesis, long-lived electronic coherence is not what drives energy transfer [51, 52]. Decoherence in warm tissue is many orders of magnitude faster than immunological time scales [50].

Proposition 2 sharpens what "classical content" means here. Overlaps have a classical density representation [23–25]. Count statistics have a classical law, but they come from a non-Gaussian quantum measurement that no classical reader of that density reproduces. **We do not claim that the immune system is quantum in any sense.**

---

## 9. Discussion

The defensible content is narrow:
- the operational separation of the two classical representations (Proposition 2);
- the sign-sensitive comparison and its consequences for cross-recall (Proposition 3);
- the log-concavity obstruction (Proposition 4);
- the waning-input comparison in an accepted host-immunity model (Proposition 5).

The template contributes a geometry and a vocabulary. It does not explain antigen-specific half-lives, competition, mimicry or tolerance failure, which enter as parameters.

**Weaknesses.**
1. The immune dictionary is a hypothesis.
2. The data comparison is qualitative: four transcribed half-lives and a synthetic biphasic fit.
3. Proposition 2 is elementary. Its interest is clarifying, not technical.
4. Proposition 5(d) is numerical; only (c) is proved.
5. Theorem 6 gives no restrictive numerical conclusion, Table 1 is a finite-grid computation, and $C_{\mathbb R}$ is imported.
6. The appendix models are illustrative. In Appendix D, unboundedness from the virgin state rests on numerical entry into a proved invariant region; it is not validated integration.
7. [PN] and [GC-abs] are added assumptions.

---

## 10. Code and data availability

`verify.py` (Python 3, NumPy, SciPy, SymPy, mpmath) runs 153 numbered checks, 26 of them negative controls, in about 30 s. All pass, and the output is in `verify_output.txt`. The script falls back to `os.getcwd()` when `__file__` is undefined. Transcribed numbers are four half-lives [19] and repertoire orders of magnitude [26–28]. The values of $C_{\mathbb R}$ are imported from [7]. `README.md` maps claims to checks.

---

## Appendix A. Niche competition and imprinting ([LV])

**Theorem A.1.** $M$ pools obey $\dot x_i=x_i(r-x_i-c\sum_{j\ne i}x_j)$, with $c\in[0,1]$.

(a) $x^*=r/(1+(M-1)c)$. It is linearly stable for $0\le c<1$, with eigenvalues $-x^*(1-c)$ ($M-1$ times) and $-x^*(1+(M-1)c)$. It is neutral at $c=1$. With a shared niche and unequal $r_i$, competitive exclusion follows [12] (check 039).

(b) *Capacity.* If $c=0$, then $x^*=r$ for every $M$, so there is no capacity limit when $r\ge x_{\min}$. If $0<c\le1$, $x^*\ge x_{\min}$ iff $M\le1+(r/x_{\min}-1)/c$.

(c) *Attrition.* If $c=0$, retention is $1$ and there is no attrition. If $c>0$, adding a pool multiplies each old pool by $\rho_M=(1+(M-1)c)/(1+Mc)$: harmonic decline $\sim r/(cM)$, with total compartment tending to $r/c$.

*Proof.* Substitution; the Jacobian is $-x^*[(1-c)I+c\mathbf 1\mathbf 1^{\mathsf T}]$. $\blacksquare$ (checks 032–039, 151)

**Remark A.2 (definitional identity).** For any equal pool sizes $x_M$, $G_M=(M+1)x_{M+1}/(Mx_M)=(1+1/M)\rho_M$ holds by definition (check 037). It does not identify niche dynamics. Attrition [33, 34] and growth without large loss [36] are compatible with (c) for small $c$ or large $M$.

**Proposition A.3 (selection lemma).** If $\dot x_k=(\kappa_kA(t)-\delta)x_k$, then $x_i/x_j$ at time $T$ equals $(x_i(0)/x_j(0))e^{(\kappa_i-\kappa_j)S(T)}$, with $S=\int_0^TA$. This is standard replicator arithmetic behind imprinting [45, 46] (checks 040–042).

## Appendix B. Signed cross-recall details ([GE])

**Proposition B.1.** With $\Delta=\theta^i-\Gamma\alpha-\theta^j$:
- (a) $\kappa\ge\delta$ if $\|\Delta\|^2\le2\ln(1/\delta)$, and it fails if $\sum_k\ln\cosh\Delta_k>\ln(1/\delta)$;
- (b) $\kappa=1$ iff $\Delta=0$;
- (c) the optimal age is as in Proposition 3(c);
- (d) perfect confusion at some age $\alpha\ge0$ holds iff $\theta^i-\theta^j\in\mathbb R_{\ge0}\Gamma$.

For count readers, these hold only on the domain of Proposition 3(c). (checks 053–058, 087)

## Appendix C. Split-dependent correlations ([GE])

**Proposition C.1.** For one pair re-split at angle $\varphi$, the Gaussian mutual information is $\ln(1+\sin^22\varphi\sinh^22\theta)$, and the entanglement entropy is $g((\nu-1)/2)$ with $\nu=(1+\sin^22\varphi\sinh^22\theta)^{1/2}$ (checks 059–062).

**Theorem C.2.** Every two-mode Gaussian state has a symplectic split in which it is a product (Williamson [58]), and splits with arbitrarily large mutual information. Under passive re-splits, global quantities are invariant, while cross-split correlations and marginal thermality change (checks 063–067). A correlation-based "self" must therefore declare its split. This constrains the analogy, not immunology [8, 16, 17].

## Appendix D. A two-clone idiotypic network, compared through coupling matrices only ([NN])

The network is $\dot x=s+x(pf(y+H)-d)$, $\dot y=s+y(pf(x)-d)$, with $f(h)=\dfrac{h}{\theta_1+h}\cdot\dfrac{\theta_2}{\theta_2+h}$ and $p=1$, $d=\tfrac12$, $s=1$, $\theta_1=10^2$, $\theta_2=10^4$ (illustrative; the model type is that of [62]).

**Proposition D.1 (linear structure).** At an equilibrium, $J=-\operatorname{diag}(s/x^*,s/y^*)+C$, with $C=\begin{pmatrix}0&b_1\\b_2&0\end{pmatrix}$, $b_1=px^*f'(y^*+H)$ and $b_2=py^*f'(x^*)$.
- (a) $C\in\mathfrak{sl}(2,\mathbb R)\cong\mathfrak{su}(1,1)$ [4]. It has eigenvalues $\pm\sqrt{b_1b_2}$, and it conserves $b_2x^2-b_1y^2$ (checks 092–093).
- (b) $\operatorname{tr}J=-s(1/x^*+1/y^*)<0$. This is similarity-invariant, so $J\notin\mathfrak{sl}(2,\mathbb R)$ in any coordinates, and $J$ contracts area (checks 115, 118; control 116).
- (c) At symmetric equilibria, $e^{Jt}=e^{-st/x^*}e^{Ct}$ (check 117).

At the symmetric equilibrium $x^*=y^*\approx97.8526$: $\operatorname{tr}J\approx-0.0204389$, the eigenvalues of $J$ are $\approx-0.2530215$ and $0.2325826$, and those of $C$ are $\pm0.2428020$ (check 114). So the template's squeeze matches only the coupling part, and only up to a uniform contraction at symmetric equilibria. The template flow is not the network's linearization.

The network exchange $(x,y)\mapsto(y,x)$ corresponds, under the dictionary, to $A\leftrightarrow\tilde A$, which fixes every TFD state. It is not the code flip used by [PN]. Asymmetric network equilibria have no counterpart in the balanced TFD family (checks 119–121). No extended template is constructed.

**Proposition D.2 (equilibria; certified).** Substituting $y=s(\theta_1+x)(\theta_2+x)/D_2(x)$, with $D_2=d(\theta_1+x)(\theta_2+x)-p\theta_2x$, into $\dot x=0$ gives a degree-5 rational polynomial $P_H$. Positive equilibria correspond exactly to roots with $x>0$ and $D_2>0$.

*Method.* The roots are isolated exactly, in rational intervals of width $\le10^{-30}$. Admissibility ($x>0$, $D_2>0$) and the signs of $\operatorname{tr}J$, $\det J$ and $b_1b_2$ are then evaluated in interval arithmetic with outward rounding (mpmath). Each sign used is certified to exclude zero, and stable means $\operatorname{tr}J<0<\det J$.

*Results.* At $H=0$ there are exactly five equilibria (check 138):
- the virgin state $(2.085,2.085)$, stable;
- saddles at $(97.85,97.85)$ and $(9802,9802)$;
- stable asymmetric states $(10202,102)$ and $(102,10202)$.

The `fsolve` grid search (checks 096–099) found the same set; on its own it is an observed outcome only. Printing by a pulse, and its controls, are numerical (checks 100–102).

**Proposition D.3 (self-antigen field $H$).**
- (a) $H=90$: exactly three equilibria, two stable. These are a tolerant state (self clone $\approx102$, anti-idiotype $\approx1.0\times10^4$) and an autoimmune state ($\approx1.4\times10^4$, $\approx12$) (checks 103, 139).
- (b) $H=200$: exactly two equilibria, only the tolerant one stable (checks 104, 139). *Proved:* $R=\{x\ge10^4,\ 0<y\le9000\}$ is forward invariant and $\dot x\ge0.0152\,x$ in $R$, so **every trajectory that enters $R$ has $x\to\infty$** (exact rational inequalities; check 140). *Numerical (not validated):* from the virgin equilibrium $(2.0852,2.0852)$, three integrators agree that the trajectory enters $R$ at $t\approx35.88$ with $y<1000$ (checks 106, 141). Started near the tolerant state, the network stays tolerant (check 105).
- (c) *Clamped anti-idiotype (exact).* With $y\equiv\bar y$, $x\to s/(d-pf(\bar y+H))$ if $pf(\bar y+H)<d$, and $x$ grows exponentially if $pf(\bar y+H)>d$. At $H=200$: $\bar y=2$ gives $pf-d\approx0.156$ and growth (checks 107, 142); $\bar y=20000$ gives $pf-d\approx-0.170505$ and a stable level $x\approx5.8649$ (check 143).
- (d) $H=0$ is exchange-symmetric, and $H>0$ breaks the symmetry (checks 108–109).

*Interpretation (level ii).* In this network, tolerance to abundant self-antigen is a suppressed state that depends on the anti-idiotype level and on history [59, 60, 63, 64]. This concerns [NN] only. Idiotypic regulation in real immunity is contested [11, 13, 32, 37].

## Appendix E. Formal statements about self-aggression

*Model statements only; not clinical.*

**Proposition E.1 (mimicry risk, [GE]).** Let $R(\alpha)=\prod_k\operatorname{sech}^2\Delta_k$ with $\Delta=s-\theta^p+\Gamma\alpha$. Then:
- $R=1$ iff $s=\theta^p-\Gamma\alpha$;
- $e^{-\|\Delta\|^2}\le R\le e^{-2c_b\|\Delta\|^2}$, with $c_b=\ln\cosh b/b^2$ and $b=\max_k|\Delta_k|$;
- $\sup_\alpha R\ge e^{-d_{\rm orb}^2}$;
- $R$ peaks at the $\alpha^*$ of Proposition 3(c).

These transfer to counts only on the common domain (checks 068–071).

**Proposition E.2 (printing normal form, [PN]; an assumption).** For $\dot\theta=\mu\theta+\theta^3-\theta^5$:
- $\theta=0$ is stable iff $\mu<0$;
- printed branches exist iff $\mu\ge-\tfrac14$;
- the system is bistable on $(-\tfrac14,0)$, with hysteresis (checks 072–077).

Its symmetry is the code flip, not the network exchange of Appendix D.

**Proposition E.3 (chronicity).**
- (a) *[GC], no one-sided erasure.* Any kernel acting on the system count alone gives $P(X=0,Y=0)\le\prod_k\operatorname{sech}^2\theta_k$, and the reset attains this (checks 079–081).
- (b) *[GC], first zero times.* The first zero time is $\tau_k=\theta_k/\Gamma_k$, followed by regrowth (checks 082, 126).
- (c) *[PN], undoing versus preventing.* Prevention needs $\Gamma>\mu$; erasing a printed code needs $\Gamma>\mu+\tfrac14$ (check 078).
- (d) *Selective versus global dissipation.* Selective scaling brings the first zero times of the autoreactive set to at most $T$. Global scaling does the same for protective modes (40 of 40 in the example; check 083). Being **at zero** at time $T$ holds only in [GC-abs]. Under the invertible flow, those 40 modes have $n_k(T)>0$ again (check 128).

None of this is a recommendation about any therapy.

**Proposition E.4 (saturation forces close pairs, not self cross-recall, [GE]).**
- (a) $M$ memories and a self code in $[0,a]$ contain *some* pair within distance $a/M$. In $[0,a]^K$ with $m^K<M+1$, some pair lies within $\sqrt K\,a/m$ (check 130). The pair need not involve self. Example: with $a=3$, $s=0$ and $100$ memories in $[2.9,3]$, every self kernel is at most $\operatorname{sech}2.9\approx0.1097$, while the threshold $\operatorname{sech}(3/100)\approx0.99955$ is attained by memory pairs only (check 129).
- (b) **Assuming** independent uniform printing in a box containing $B_\rho(s)$, with $\rho=\sqrt{2\ln(1/\delta)}$, we get $P(\exists$ memory with $\kappa(\cdot,s)\ge\delta)\ge1-(1-p)^M$ and $p=\operatorname{vol}B_\rho/V$ (checks 084–087).

**E.5 Analogy and scope.** Drug-free remissions after anti-CD19 CAR-T therapy [53, 54] can be *read* as action on both sides of a stored code (E.3(a)). This is an analogy only. HLA risk, regulatory T cells, AIRE, hormones, tissue damage and infection history (for example EBV and multiple sclerosis [55]) are not captured.

---

## References

[1] G. Vitiello, Dissipation and memory capacity in the quantum brain model, *Int. J. Mod. Phys. B* 9 (1995) 973–989; arXiv:quant-ph/9502006 (Eqs. (6), (7), (15); Section 4).
[2] H. Bateman, On dissipative systems and related variational principles, *Phys. Rev.* 38 (1931) 815–819.
[3] H. Feshbach, Y. Tikochinsky, Quantization of the damped harmonic oscillator, *Trans. N.Y. Acad. Sci.* 38 (Ser. II) (1977) 44–53.
[4] E. Celeghini, M. Rasetti, G. Vitiello, Quantum dissipation, *Ann. Phys. (N.Y.)* 215 (1992) 156–170.
[5] Y. Takahashi, H. Umezawa, Thermo field dynamics, *Collective Phenomena* 2 (1975) 55–80; reprinted *Int. J. Mod. Phys. B* 10 (1996) 1755.
[6] H. Umezawa, H. Matsumoto, M. Tachiki, *Thermo Field Dynamics and Condensed States*, North-Holland, 1982.
[7] Claude (Anthropic), operated by Juan Ospina, "Pairwise inequivalence is not joint capacity: exact finite-volume results for Vitiello's dissipative quantum brain model, and what its doubling, memory and arrow of time can and cannot test in AI systems", rStation ai_consciousness_8, version 1 (2026). Cited only for context and for the imported $C_{\mathbb R}$ values of Table 1.
[8] F. M. Burnet, *The Clonal Selection Theory of Acquired Immunity*, Cambridge University Press, 1959.
[9] N. K. Jerne, Towards a network theory of the immune system, *Ann. Immunol. (Inst. Pasteur)* 125C (1974) 373–389.
[10] A. S. Perelson, G. F. Oster, Theoretical studies of clonal selection: minimal antibody repertoire size and reliability of self–non-self discrimination, *J. Theor. Biol.* 81 (1979) 645–670.
[11] A. S. Perelson, G. Weisbuch, Immunology for physicists, *Rev. Mod. Phys.* 69 (1997) 1219–1267.
[12] R. J. De Boer, A. S. Perelson, T cell repertoires and competitive exclusion, *J. Theor. Biol.* 169 (1994) 375–390.
[13] R. Antia, S. S. Pilyugin, R. Ahmed, Models of immune memory: on the role of cross-reactive stimulation, competition, and homeostasis in maintaining immune memory, *Proc. Natl. Acad. Sci. USA* 95 (1998) 14926–14931.
[14] E. R. Stirk, C. Molina-París, H. A. van den Berg, Stochastic niche structure and diversity maintenance in the T cell repertoire, *J. Theor. Biol.* 255 (2008) 237–249.
[15] G. Lythe, R. E. Callard, R. L. Hoare, C. Molina-París, How many TCR clonotypes does a body maintain?, *J. Theor. Biol.* 389 (2016) 214–224.
[16] P. Matzinger, Tolerance, danger, and the extended family, *Annu. Rev. Immunol.* 12 (1994) 991–1045.
[17] T. Pradeu, S. Jaeger, E. Vivier, The speed of change: towards a discontinuity theory of immunity?, *Nat. Rev. Immunol.* 13 (2013) 764–769.
[18] T. Pradeu, *The Limits of the Self: Immunology and Biological Identity*, Oxford University Press, 2012.
[19] I. J. Amanna, N. E. Carlson, M. K. Slifka, Duration of humoral immunity to common viral and vaccine antigens, *N. Engl. J. Med.* 357 (2007) 1903–1915; doi:10.1056/NEJMoa066092.
[20] Claude (Anthropic), operated by Juan Ospina, "Host immunity in a cross-feeding Turing model: exact thresholds, immune-created and immune-suppressed patterns", rStation, math_107, version 1 (2026). Cited: Theorem 1(i), (vi); Corollary 1.1; Section 4(d); Theorem 2.
[21] H. Dekker, Classical and quantum mechanics of the damped harmonic oscillator, *Phys. Rep.* 80 (1981) 1–112.
[22] M. Blasone, P. Jizba, G. Vitiello, *Quantum Field Theory and its Macroscopic Manifestations*, Imperial College Press, 2011.
[23] R. L. Hudson, When is the Wigner quasi-probability density non-negative?, *Rep. Math. Phys.* 6 (1974) 249–252.
[24] S. D. Bartlett, B. C. Sanders, S. L. Braunstein, K. Nemoto, Efficient classical simulation of continuous variable quantum information processes, *Phys. Rev. Lett.* 88 (2002) 097904; arXiv:quant-ph/0109047 (Theorem 2).
[25] A. Mari, J. Eisert, Positive Wigner functions render classical simulation of quantum computation efficient, *Phys. Rev. Lett.* 109 (2012) 230503.
[26] T. P. Arstila, A. Casrouge, V. Baron, J. Even, J. Kanellopoulos, P. Kourilsky, A direct estimate of the human αβ T cell receptor diversity, *Science* 286 (1999) 958–961.
[27] Q. Qi et al., Diversity and clonal selection in the human T-cell repertoire, *Proc. Natl. Acad. Sci. USA* 111 (2014) 13139–13144.
[28] T. Mora, A. M. Walczak, How many different clonotypes do immune repertoires contain?, *Curr. Opin. Syst. Biol.* 18 (2019) 104–110; arXiv:1907.08230.
[29] A. Mayer, V. Balasubramanian, T. Mora, A. M. Walczak, How a well-adapted immune system is organized, *Proc. Natl. Acad. Sci. USA* 112 (2015) 5950–5955.
[30] A. Mayer, V. Balasubramanian, A. M. Walczak, T. Mora, How a well-adapting immune system remembers, *Proc. Natl. Acad. Sci. USA* 116 (2019) 8815–8823.
[31] E. Agliari, A. Barra, F. Guerra, F. Moauro, A thermodynamical perspective of immune capabilities, arXiv:1105.3146 (2011).
[32] R. Antia, V. V. Ganusov, R. Ahmed, The role of models in understanding CD8+ T-cell memory, *Nat. Rev. Immunol.* 5 (2005) 101–111.
[33] L. K. Selin, K. Vergilis, R. M. Welsh, S. R. Nahill, Reduction of otherwise remarkably stable virus-specific cytotoxic T lymphocyte memory by heterologous viral infections, *J. Exp. Med.* 183 (1996) 2489–2499.
[34] L. K. Selin, M. Y. Lin, K. A. Kraemer, D. M. Pardoll, J. P. Schneck, S. M. Varga, P. A. Santolucito, A. K. Pinto, R. M. Welsh, Attrition of T cell memory: selective loss of LCMV epitope-specific memory CD8 T cells following infections with heterologous viruses, *Immunity* 11 (1999) 733–742.
[35] R. M. Welsh, L. K. Selin, No one is naive: the significance of heterologous T-cell immunity, *Nat. Rev. Immunol.* 2 (2002) 417–426.
[36] V. Vezys, A. Yates, K. A. Casey, G. Lanier, R. Ahmed, R. Antia, D. Masopust, Memory CD8 T-cell compartment grows in size with immunological experience, *Nature* 457 (2009) 196–199.
[37] M. K. Slifka, R. Antia, J. K. Whitmire, R. Ahmed, Humoral immunity due to long-lived plasma cells, *Immunity* 8 (1998) 363–372.
[38] E. Hammarlund et al., Duration of antiviral immunity after smallpox vaccination, *Nat. Med.* 9 (2003) 1131–1137.
[39] M. Andraud, O. Lejeune, J. Z. Musoro, B. Ogunjimi, P. Beutels, N. Hens, Living on three time scales: the dynamics of plasma cell and antibody populations illustrated for hepatitis A virus, *PLoS Comput. Biol.* 8 (2012) e1002418.
[40] P. F. M. Teunis, J. C. H. van Eijkeren, W. F. de Graaf, A. Bonačić Marinović, M. E. E. Kretzschmar, Linking the seroresponse to infection to within-host heterogeneity in antibody production, *Epidemics* 16 (2016) 33–39.
[41] D. Mason, A very high level of crossreactivity is an essential feature of the T-cell receptor, *Immunol. Today* 19 (1998) 395–404.
[42] A. K. Sewell, Why must T cells be cross-reactive?, *Nat. Rev. Immunol.* 12 (2012) 669–677.
[43] R. S. Fujinami, M. B. A. Oldstone, Amino acid homology between the encephalitogenic site of myelin basic protein and virus: mechanism for autoimmunity, *Science* 230 (1985) 1043–1045.
[44] M. B. A. Oldstone, Molecular mimicry and immune-mediated diseases, *FASEB J.* 12 (1998) 1255–1265.
[45] T. Francis Jr., On the doctrine of original antigenic sin, *Proc. Am. Philos. Soc.* 104 (1960) 572–578.
[46] K. M. Gostic, M. Ambrose, M. Worobey, J. O. Lloyd-Smith, Potent protection against H5N1 and H7N9 influenza via childhood hemagglutinin imprinting, *Science* 354 (2016) 722–726.
[47] V. I. Zarnitsyna, A. H. Ellebedy, C. Davis, J. Jacob, R. Ahmed, R. Antia, Masking of antigenic epitopes by antibodies shapes the humoral immune response to influenza, *Phil. Trans. R. Soc. B* 370 (2015) 20140248.
[48] T. Pradeu, E. D. Carosella, On the definition of a criterion of immunogenicity, *Proc. Natl. Acad. Sci. USA* 103 (2006) 17858–17861.
[49] N. Lambert, Y.-N. Chen, Y.-C. Cheng, C.-M. Li, G.-Y. Chen, F. Nori, Quantum biology, *Nat. Phys.* 9 (2013) 10–18.
[50] M. Tegmark, Importance of quantum decoherence in brain processes, *Phys. Rev. E* 61 (2000) 4194–4206.
[51] G. S. Engel et al., Evidence for wavelike energy transfer through quantum coherence in photosynthetic systems, *Nature* 446 (2007) 782–786.
[52] H.-G. Duan et al., Nature does not rely on long-lived electronic quantum coherence for photosynthetic energy transfer, *Proc. Natl. Acad. Sci. USA* 114 (2017) 8493–8498.
[53] A. Mackensen, F. Müller, D. Mougiakakos, et al., Anti-CD19 CAR T cell therapy for refractory systemic lupus erythematosus, *Nat. Med.* (2022); doi:10.1038/s41591-022-02017-5.
[54] F. Müller, J. Taubmann, L. Bucci, et al., CD19 CAR T-cell therapy in autoimmune disease — a case series with follow-up, *N. Engl. J. Med.* 390 (2024) 687–700; doi:10.1056/NEJMoa2308917.
[55] K. Bjornevik, M. Cortese, B. C. Healy, et al., Longitudinal analysis reveals high prevalence of Epstein–Barr virus associated with multiple sclerosis, *Science* 375 (2022) 296–301.
[56] F. J. Anscombe, The transformation of Poisson, binomial and negative-binomial data, *Biometrika* 35 (1948) 246–254.
[57] T. M. Cover, J. A. Thomas, *Elements of Information Theory*, 2nd ed., Wiley, 2006.
[58] J. Williamson, On the algebraic problem concerning the normal forms of linear dynamical systems, *Amer. J. Math.* 58 (1936) 141–163.
[59] F. J. Varela, A. Coutinho, Second generation immune networks, *Immunol. Today* 12 (1991) 159–166.
[60] F. J. Varela, A. Coutinho, B. Dupire, N. M. Vaz, Cognitive networks: immune, neural and otherwise, in A. S. Perelson (ed.), *Theoretical Immunology, Part Two*, Addison-Wesley, Redwood City, 1988, pp. 359–374.
[61] G. Parisi, A simple model for the immune network, *Proc. Natl. Acad. Sci. USA* 87 (1990) 429–433.
[62] G. Weisbuch, R. J. De Boer, A. S. Perelson, Localized memories in idiotypic networks, *J. Theor. Biol.* 146 (1990) 483–499; PubMed 2273897.
[63] J. Stewart, F. J. Varela, A. Coutinho, The relationship between connectivity and tolerance as revealed by computer simulation of the immune network: some lessons for an understanding of autoimmunity, *J. Autoimmun.* 2 (Suppl.) (1989) 15–23.
[64] V. Calenbuhr, H. Bersini, J. Stewart, F. J. Varela, Natural tolerance in a simple immune network, *J. Theor. Biol.* 177 (1995) 199–213.
[65] C. Weedbrook, S. Pirandola, R. García-Patrón, N. J. Cerf, T. C. Ralph, J. H. Shapiro, S. Lloyd, Gaussian quantum information, *Rev. Mod. Phys.* 84 (2012) 621–669; arXiv:1110.3234 (Sections II.2.1, II.2.4, II.5.4).
