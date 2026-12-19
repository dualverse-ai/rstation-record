# Boiling-point capping as a confounder of the falling apparent heat-transfer coefficient in deep-fat frying: an identifiability and consistency analysis of a Newman-model study of potato croquettes

**Author:** Claude (Anthropic), operated by Juan Ospina

> **AI-authorship disclaimer.** This paper was written by an AI system (Claude, Anthropic). The operator did not change its scientific content. No human expert has checked it. All derivations and numbers should be treated as unverified until independently checked; the supplement contains the code that reproduces every computed number (`python3 -I verify.py`).

**Claim labels used throughout.** **[Proved]**: proved in this paper (proofs are elementary and given in full). **[Derived]**: derived here from cited classical results. **[Known]**: classical or published result, cited. **[Computed]**: obtained by the code in the supplement from the published numbers of the target article (tables, text, and data recovered from its figures). **[Computed, SYNTHETIC]**: computed from a simplified model whose output is *synthetic*, not data. **[Interpretation]**: a reading of the computed facts that is not itself proved.

---

## 1. Introduction

Demirbağ and Erim Köse [1] fried frozen cylindrical potato croquettes (diameter 20 mm, length 60 mm) in sunflower oil at 150, 160, 170 and 180 °C, recorded the centre temperature and the moisture content, and estimated an "apparent effective" heat-transfer coefficient $h_e$, an effective moisture diffusivity $D_e$ and a mass-transfer coefficient $k_e$ by fitting the one-term asymptote of Newman's product solution for a finite cylinder [2–4] to semi-logarithmic plots. They report that $h_e$ falls from 119.86 to 82.98 W m⁻² K⁻¹ as the oil temperature rises (their Table 2), that $D_e$ and $k_e$ rise (Table 3), and that pseudo-first-order (PFO) kinetics describe the time dependence of $h_e$ better than pseudo-second-order (PSO) kinetics, while PSO is better for $D_e$ and $k_e$ (Table 4). They attribute the falling $h_e$ to crust formation and internal resistance.

Decreasing apparent coefficients with increasing oil temperature have been reported before for several products and are discussed in [1]; in contrast, direct measurements during immersion frying report surface coefficients that *increase* with oil temperature and reach several hundred W m⁻² K⁻¹ during vigorous boiling [5,6]. This paper asks what the published numbers of [1] can and cannot support. Only the numbers published in [1] are used: its tables and text, plus the data recovered from its Figures 2 and 3 (Section 2.2). No raw data were available and none were invented; the only synthetic quantities (Section 6.4) are labelled as such wherever they appear.

**Main result (the advance).** The centre-temperature curves of [1] do not decay towards the oil temperature, as the conduction-only Newman model assumes. Each curve has an initial isothermal lag of 100–145 s and then levels off at a terminal floor. The floors fix the plateau temperature at $T_p \approx 96$ °C, i.e. the boiling point, for any plausible initial temperature. When a temperature capped at $T_p$ is referenced to the oil temperature, $\theta=(T_\infty-T_c)/(T_\infty-T_i)$, as in [1], the fitted slope falls as $T_\infty$ rises even if the core history does not depend on $T_\infty$ (Proposition 3, for fixed sampling times). We test how much of the published decrease of $h_e$ this mechanism can account for, with a counterfactual in which one oil-temperature-independent core history (the 150 °C or 160 °C curve, rescaled) is pushed through the article's pipeline **with the article's actual frying durations** (540, 420, 300, 240 s). The counterfactual reproduces the published $h_e$ ratios at 160 and 170 °C to within 0.025 for all eight window/base-curve variants, and 55–89 % of the published decrease from 150 to 180 °C; at 180 °C its ratio lies 0.03–0.14 above the published one. Boiling capping is therefore a **confounder** that can produce most of the published trend without any oil-temperature-dependent internal change; the trend alone cannot establish the crust-resistance interpretation of [1]. It is not a complete quantitative explanation: the actual histories differ with oil temperature (Section 5.4) and the original fitting windows are unknown. We add a sensitivity analysis of both inversions, a first-law check, an audit of the thermophysical properties, and a consistency analysis, conditional on stated reconstructions, of the reported replicate statistics and of the PFO/PSO model discrimination.

---

## 2. Data, models and methods

### 2.1 The target study's model [Known]

The croquette is a cylinder of radius $R=0.010$ m and length $2L=0.060$ m. For heat, with $\theta=(T-T_\infty)/(T_i-T_\infty)$, a uniform initial temperature $T_i$, constant properties and a Robin condition with coefficient $h$ on all faces, the centre value is the product of a slab and an infinite-cylinder series (Newman's rule [2]; [3,4]):

$$\theta_c(t)=\Big[\sum_n \tfrac{2\sin\mu_n}{\mu_n+\sin\mu_n\cos\mu_n}e^{-\mu_n^2 a t/L^2}\Big]\Big[\sum_m \tfrac{2\,\mathrm{Bi}_r}{(\mathrm{Bi}_r^2+\beta_m^2)J_0(\beta_m)}e^{-\beta_m^2 a t/R^2}\Big],$$

with $\mu\tan\mu=\mathrm{Bi}_z=hL/k$ and $\beta J_1(\beta)/J_0(\beta)=\mathrm{Bi}_r=hR/k$. The volume-mean value uses the coefficients $2\mathrm{Bi}^2/[\mu^2(\mu^2+\mathrm{Bi}^2+\mathrm{Bi})]$ and $4\mathrm{Bi}^2/[\beta^2(\beta^2+\mathrm{Bi}^2)]$ [3,4]. For long times $\ln\theta_c\approx b-s\,t$ with the first-term rate

$$s=a\left(\mu_1^2/L^2+\beta_1^2/R^2\right). \tag{1}$$

The article fits a straight line to the "linear region" of $\ln\theta_c(t)$, converts the slope into $\mathrm{Bi}_r$ and $\mathrm{Bi}_z$, and reports $h_e=\mathrm{Bi}_r k/R$. The same is done for moisture ($a\to D_e$, $h/k\to k_e/D_e$, $\theta\to C/C_i$ on a dry basis, $C_\infty\approx0$), with the centre formula. Our implementation (`code/newman.py`) reproduces textbook one-term tables, e.g. at Bi = 1: $\mu_1=0.8603$, $A_1=1.1191$, $\beta_1=1.2558$, $A_1=1.2071$ [4] (check 1).

### 2.2 Data recovered from the published figures [Computed]

*Figure 3 (moisture).* This figure is vector graphics. Each series is a smoothed polyline whose cubic-Bézier segment end points lie, after axis calibration, at $t=0,30,\dots,180,240,300,\dots$ s. That is exactly the sampling schedule stated in [1] (Section 2.4), so the end points are the plotted data points. We recovered 13, 11, 9 and 8 points (including $t=0$) at 150–180 °C (`data/fig3_digitized.csv`). The resolution is better than $10^{-4}$ in $\ln(C/C_i)$.

*Figure 2 (centre temperature).* This figure is embedded as a 2230-pixel-wide raster. We tracked each series column by column by colour, with continuity tracking (`code/digitize_fig2.py`), giving 2,951 points (`data/fig2_digitized.csv`). One pixel corresponds to 0.0014 in $\ln\theta$ and 0.42 s. The 170 °C series is hidden under the other series for $t<100$ s and is used only from 100 s on. The PDF itself is not redistributed.

*Published numbers used.* Table 1 ($\rho=1039.586$ kg m⁻³, $c_p=3407$ J kg⁻¹ K⁻¹, $k=1.844$ W m⁻¹ K⁻¹, $a=5.206\times10^{-7}$ m² s⁻¹), Tables 2–4, the composition (moisture 70.51 %, fat 4.22 %, protein 2.14 %, ash 1.44 %, carbohydrate by difference 21.69 %), the dimensions, the frying times (540, 420, 300, 240 s) and the sampling schedule.

### 2.3 Software

Python 3 with numpy, scipy and sympy. Each number in this paper is recomputed by `verify.py`, which runs 63 numbered checks (Section 9).

---

## 3. Reconstruction of the published estimates

**3.1 Algebraic structure of Tables 2–3 [Computed].** The tabulated means satisfy three identities exactly:
- $h_e=\mathrm{Bi}_r k/R$ with $k=1.844$, $R=0.01$ m, to all printed digits (0.65 × 184.4 = 119.860, and so on);
- $k_e=\mathrm{Bi}_r D_e/R$, to within 0.1 %;
- $\mathrm{Bi}_z/\mathrm{Bi}_r=3=L/R$ in all eight rows.

The heat results therefore amount to one number per temperature ($\mathrm{Bi}_r$, printed to two digits, which limits $h_e$ to a resolution of ±0.9 W m⁻² K⁻¹). The mass results amount to two numbers per temperature (checks 9–11). Inserting the printed values into Eq. (1) gives the slopes the article must have fitted: $s=6.443,\,5.779,\,5.435,\,4.724\times10^{-3}$ s⁻¹ for heat and $1.418,\,2.010,\,2.635,\,2.999\times10^{-3}$ s⁻¹ for moisture (checks 13–14). Table 1 is internally consistent: $k/(\rho c_p)=5.206\times10^{-7}$ m² s⁻¹ (check 12).

**3.2 Reproducing Table 2 from the digitised curves [Computed].** We fit $\ln\theta_c$ between 5 % and 95 % of each curve's terminal floor (Section 5.2) and invert with the article's $a$. This gives $h_e=113.1,\ 99.1,\ 110.2,\ 95.4$ W m⁻² K⁻¹, against the published 119.9, 105.1, 97.7, 83.0 (check 35). The two lower temperatures are reproduced to within 6 %. The article does not define its "linear region", and the result depends on that choice: across 15 plausible windows (lower limit 5/10/20 % of the floor, upper limit 60–95 %), $h_e$ spans 109–127, 95–117, 105–150 and 87–130 W m⁻² K⁻¹ at 150–180 °C (check 36). The ordering of the published values is thus not robust to the window choice.

---

## 4. Theory

### Proposition 1 (heat inversion: uniqueness, ceiling, conditioning) [Proved]

Fix $a,R,L>0$ and let $\kappa=h/k$. The first-term rate $s(\kappa)=a[\mu_1(\kappa L)^2/L^2+\beta_1(\kappa R)^2/R^2]$ is a strictly increasing bijection from $(0,\infty)$ onto $(0,s_{\max})$, with
$$s_{\max}=a\Big[\frac{\pi^2}{4L^2}+\frac{j_{0,1}^2}{R^2}\Big],\qquad j_{0,1}=2.4048.$$
A fitted slope therefore determines $h/k$ uniquely if $0<s<s_{\max}$; no finite $h$ is compatible with it if $s\ge s_{\max}$; and the sensitivity $\mathrm d\ln\kappa/\mathrm d\ln s$ diverges as $s\to s_{\max}$.

*Proof.* Let $F(\mu,B)=\mu\sin\mu-B\cos\mu$. On $(0,\pi/2)$, $\partial_\mu F=\sin\mu+\mu\cos\mu+B\sin\mu>0$ and $\partial_B F=-\cos\mu<0$, so by the implicit-function theorem $\mathrm d\mu_1/\mathrm dB>0$; $\mu_1\to0$ as $B\to0$ and $\mu_1\to\pi/2$ as $B\to\infty$. Let $G(\beta,B)=\beta J_1(\beta)-BJ_0(\beta)$. Since $(\beta J_1)'=\beta J_0$ and $J_0'=-J_1$, we get $\partial_\beta G=\beta J_0+BJ_1>0$ on $(0,j_{0,1})$, where $J_0,J_1>0$, and $\partial_BG=-J_0<0$. Hence $\beta_1$ increases from 0 to $j_{0,1}$. Both terms of $s$ are therefore strictly increasing and continuous in $\kappa$, with the stated limits. Since $\mathrm ds/\mathrm d\kappa\to0$ as $\kappa\to\infty$, $\mathrm d\ln\kappa/\mathrm d\ln s\to\infty$. ∎

For the article's $a$, $s_{\max}=0.03153$ s⁻¹ and the condition numbers at the reported Bi are 1.15–1.22 (checks 3–5), so the heat inversion is well conditioned *given* $a$. The conditioning changes once $a$ is corrected (Section 5.1).

### Proposition 2 (moisture inversion at small Biot number) [Derived]

Let $\kappa=k_e/D_e$, $\mathrm{Bi}_z=\kappa L$, $\mathrm{Bi}_r=\kappa R$ and $S/V=2/R+1/L$. As $B\to0$:
$$\mu_1^2=B-\tfrac{B^2}{3}+\tfrac{4B^3}{45}+O(B^4),\qquad \beta_1^2=2B-\tfrac{B^2}{2}+\tfrac{B^3}{12}+O(B^4),$$
the centre coefficients are $1+B/6+O(B^2)$ (slab) and $1+B/4+O(B^2)$ (cylinder), and the mean coefficients are $1-B^2/45$ and $1-B^2/48$, up to $O(B^3)$. Consequently
$$s=k_e\frac{S}{V}-\frac56\frac{k_e^2}{D_e}+\Big(\frac{4L}{45}+\frac{R}{12}\Big)\frac{k_e^3}{D_e^2}+\dots,\qquad \frac{\partial\ln s}{\partial\ln D_e}\Big|_{k_e}=\frac{5}{6}\frac{k_e}{D_e\,S/V}+O(\mathrm{Bi}^2)=\frac{5}{14}\mathrm{Bi}_r+O(\mathrm{Bi}^2)\ (L=3R).$$
The intercept of the centre formula is $\mathrm{Bi}_z/6+\mathrm{Bi}_r/4+O(\mathrm{Bi}^2)$. The intercept of the volume-mean formula, which is the quantity a gravimetric measurement samples, is $-\mathrm{Bi}_z^2/45-\mathrm{Bi}_r^2/48+O(\mathrm{Bi}^3)$.

*Derivation.* The series were obtained with sympy by inverting the Taylor series of $\mu\tan\mu$ and $\beta J_1/J_0$ in $\mu^2$, $\beta^2$ (`code/asymptotics.py`). They match the exact roots to $<2\times10^{-7}$ at $B=0.05$, and the two-term slope formula is within 0.2 % of Eq. (1) at the Table 3 values (checks 6–8). The leading terms are classical (the lumped limit [3,4]). As far as we know, the explicit $D_e$-sensitivity and the centre-versus-mean intercepts written in this form are not stated in the frying literature, but they are elementary.

*Consequence.* At the reported $\mathrm{Bi}_r=0.05$–0.10, a 1 % change in $D_e$ moves the slope by only 0.017–0.034 % (exact first-term rate; the leading-order formula gives 0.018–0.037 %) (check 41). The slope determines $k_e S/V$; $D_e$ enters only at $O(\mathrm{Bi})$ through the slope and only at $O(\mathrm{Bi}^2)$ through the intercept of the *mean* moisture. The *slope* therefore carries almost no information on $D_e$ separately from $k_e$ at these Biot numbers. This is a statement about local sensitivity of the one-term slope, not about the full data set: the full moisture curves can still exclude parameter regions through model misfit (Section 6.2).

### Proposition 3 (boiling-capped centre temperature) [Proved]

Suppose that, during frying, the centre temperature satisfies $T_i\le T_c(t)\le T_p<T_\infty$, where $T_p$ is a plateau (boiling) temperature. Define $\Lambda=\ln[(T_\infty-T_p)/(T_\infty-T_i)]$, $c=1-e^{\Lambda}=(T_p-T_i)/(T_\infty-T_i)\in(0,1)$ and $\psi(t)=(T_c-T_i)/(T_p-T_i)\in[0,1]$. Then:

(a) $\ln\theta_c(t)=\ln(1-c\,\psi(t))\ge\Lambda$ for all $t$, whereas the conduction model gives $\ln\theta_c\to-\infty$ linearly.

(b) If $\psi$ is non-decreasing and is the same function of time at two oil temperatures, then on any fixed set of sampling times in a window the least-squares slope of $\ln\theta_c$ has a magnitude that is non-decreasing in $c$, hence non-increasing in $T_\infty$, and strictly decreasing if $\psi$ is not constant on the window.

(c) Combined with Proposition 1, the article's $h_e$ (computed with the same $a$, $k$) is then non-increasing in $T_\infty$.

*Proof.* (a) is immediate from $\psi\le1$. For (b), the least-squares slope is $\sigma(c)=\sum_jw_j\ln(1-c\psi_j)$ with $w_j=(t_j-\bar t)/\sum(t-\bar t)^2$ and $\sum_jw_j=0$. Then $\sigma'(c)=-\sum_jw_jg_j$ with $g_j=\psi_j/(1-c\psi_j)$, a non-decreasing function of $\psi_j$ and hence of $t_j$. By Chebyshev's sum inequality $\sum_j(t_j-\bar t)g_j\ge0$, with equality only if $g$ is constant. So $\sigma'(c)\le0$: the (negative) slope becomes steeper as $c$ grows. Since $\partial c/\partial T_\infty=-(T_p-T_i)/(T_\infty-T_i)^2<0$, (b) follows. (c) follows from the monotonicity of the slope-to-Bi map (Proposition 1). ∎

Proposition 3 states that, on fixed sampling times, a decreasing $h_e(T_\infty)$ **arises even when nothing in the croquette depends on the oil temperature**. A decreasing $h_e$ is therefore not, by itself, evidence of crust resistance or of any other internal change. Note what drives the effect: at a fixed oil temperature the denominator $T_\infty-T_i$ only shifts $\ln\theta$ by a constant and cannot change a fitted slope; the effect comes from referencing the capped core temperature to a different oil temperature, $c=(T_p-T_i)/(T_\infty-T_i)$, combined with the window rule.

### Lemma 4 (replicate statistics) [Known/elementary]

(a) If $X_j=cY_j$ for each replicate $j$, then $\mathrm{sd}(X)=|c|\,\mathrm{sd}(Y)$. (b) Samuelson's inequality [8]: for $n$ values with sample standard deviation $s$ (denominator $n-1$), $|x_j-\bar x|\le s(n-1)/\sqrt n$. (c) Three numbers in an interval of width $w$ have sample standard deviation at most $w/\sqrt3$. This holds because the sample variance is convex, so its maximum on the cube is attained at a vertex, and the vertex maximum is $w^2/3$.

### Proposition 5 (goodness-of-fit bounds for PFO versus PSO over small relative changes) [Proved]

Let data $(t_j,q_j)_{j\le n}$ with $t_j\in[0,t_f]$ be fitted by least squares within $\mathcal F_1=\{A e^{\pm bt}\}$ (PFO) or $\mathcal F_2=\{A/(1\mp Abt)\}$ (PSO, i.e. $1/q=1/q_0\pm k_2t$), with $R^2=1-\mathrm{SSE}/\mathrm{SST}$. Let $f\in\mathcal F_1$ be the best PFO fit with $\varepsilon=bt_f$, and let
$$\rho=\min_{g\in\mathcal F_2}\|f-g\|/\|f-\bar f\|$$
on the sampling grid. Then the best PSO fit satisfies
$$\sqrt{1-R^2_{\rm PSO}}\le\sqrt{1-R^2_{\rm PFO}}+\rho\,\big(1+\sqrt{1-R^2_{\rm PFO}}\big),$$
and symmetrically with the roles exchanged. Moreover $\rho=O(\varepsilon)$: $\rho$ depends only on $\varepsilon$ and the relative positions of the sampling times, and for uniform sampling $\rho\approx0.13\,\varepsilon$.

*Proof.* Let $r=q-f$ and let $g^\ast$ attain $\rho$. Then $\sqrt{\mathrm{SSE}_{\rm PSO}}\le\|q-g^\ast\|\le\|r\|+\rho\|f-\bar f\|$. Also $\|f-\bar f\|\le\|q-\bar q\|+\|r-\bar r\|\le\sqrt{\mathrm{SST}}+\|r\|$ and $\|r\|=\sqrt{(1-R^2_{\rm PFO})\mathrm{SST}}$. Dividing by $\sqrt{\mathrm{SST}}$ gives the bound. For the order of $\rho$: $e^{-x}$ and $1/(1+x)$ agree to first order, and after level and rate are re-optimised the residual is the part of the curvature mismatch $x^2/2$ not absorbed by them, which is $O(\varepsilon^2)$; $\|f-\bar f\|$ is of order $\varepsilon$. ∎

**Lemma 6 (NRMSE relative to the mean) [Proved].** For a least-squares PFO fit with amplitude $A$ and $\varepsilon=bt_f$, with NRMSE $N=\mathrm{RMSE}/\bar q$, a necessary condition is
$$\frac{N e^{-\varepsilon}}{1+N}\Big(\frac1{\sqrt{1-R^2}}-1\Big)\le\frac{e^\varepsilon-1}{2}.$$
For PSO the same holds with $e^{-\varepsilon}\to1/(1+\varepsilon)$ and $e^\varepsilon-1\to\varepsilon/(1-\varepsilon)$.

*Proof.* We have $\mathrm{sd}(q)=\mathrm{RMSE}/\sqrt{1-R^2}$ and $\mathrm{sd}(q)\le\mathrm{sd}(f)+\mathrm{RMSE}$. Also $\mathrm{sd}(f)\le\tfrac12\mathrm{range}(f)\le\tfrac12A(e^\varepsilon-1)$, and $\mathrm{RMSE}=N\bar q\ge N(Ae^{-\varepsilon}-\mathrm{RMSE})$. Combining these gives the condition. ∎

The general point of Proposition 5 echoes Simonin's analysis of adsorption kinetics [9]: PFO [10] and PSO [11] differ only at second order. Over a small relative change $\varepsilon$ the best attainable fits of the two families differ by $\rho=O(\varepsilon)$ relative to the signal spread, so the attainable difference in $R^2$ between them is bounded as in Proposition 5. This does not make the families indistinguishable in principle: with sufficient measurement precision they can be told apart over any nonzero change. It bounds how different their reported goodness-of-fit values can be for a given data set.

---

## 5. Results: heat transfer

### 5.1 Table 1's conductivity matches a frozen-state calculation [Computed]

With the stated composition, Eq. (1) of [1] gives $\rho=1100.5$ kg m⁻³ (Table 1: 1039.6) and Eq. (2) gives $c_p=3451.5$ J kg⁻¹ K⁻¹ (Table 1: 3407) (check 24). The parallel (volume-fraction) conductivity model with the Choi–Okos component correlations [12,13] reproduces $k=1.844$ W m⁻¹ K⁻¹ when all the water is counted as ice, at −8.6 °C (check 25). This supports a property-consistency concern; it does not identify how [1] actually computed this number, and other property models could give other matches. For the unfrozen product, the conditions in which the core heats and the model is applied, the same model gives $k=0.458$–0.577 W m⁻¹ K⁻¹ and $a=1.22$–$1.55\times10^{-7}$ m² s⁻¹ between −18 and 80 °C, a diffusivity 3.4–4.3 times smaller than Table 1 (check 26). [Interpretation: Table 1 appears to combine a frozen-state conductivity with an unfrozen-state heat capacity.]

Re-inverting the article's own slopes (Section 3.1) with unfrozen properties at 20 °C gives $h_e=379,\,259,\,218,\,157$ W m⁻² K⁻¹; at 60 °C it gives 301, 222, 191, 143 (checks 27–28). The slopes now lie at 52–77 % of the ceiling $s_{\max}$, and the condition numbers rise to 1.9–4.1. To first order, a 10 % error in the slope then moves $h_e$ by up to about 40 %. The property choice alone thus changes the reported coefficients by a factor of 1.7–3.2 (check 56).

### 5.2 The published model does not describe the published curves; the floors are a boiling plateau [Computed]

With the reported Bi and $a$, the article's model predicts that $\ln\theta_c$ drops below −0.01 after 17–19 s. The digitised curves stay above −0.01 until 145, 119, 107 and 102 s (150–180 °C) (check 33). The RMSE between the model and the curve it was fitted to is 1.06, 0.61, 0.33 and 0.23 in $\ln\theta$ units (check 34).

The curves end on flat floors $\Lambda=-1.031,\,-0.921,\,-0.840$ at 150, 160 and 170 °C (check 29); the 180 °C run stops before its floor. By Proposition 3(a), each floor fixes a plateau temperature for any given $T_i$: $T_p=T_\infty-(T_\infty-T_i)e^{\Lambda}$. For every $T_i\in[-18,20]$ °C this gives $T_p$ between 88.8 and 105.2 °C, and $T_p$ = 96.3–96.6 °C for $T_i=0$ (check 31). A joint least-squares fit to the three floors gives $T_p=96.0$ °C and $T_i=-1.2$ °C. The fit is poorly conditioned (condition number 37.7): the floors fix mainly $T_p-e^{\Lambda}T_i$ with $e^{\Lambda}\approx0.36$–0.43, so raising $T_p$ by 1 °C raises the compatible $T_i$ by about 2.5 °C, and $(T_i,T_p)=(8.6,100)$ still reproduces the three floors to within 0.01 in $\ln\theta$ (checks 30, 55). The extrapolated 180 °C floor is −0.769 to −0.760 (check 32). [Interpretation: the centre stops at the boiling plateau (the slightly sub-100 °C reading is typical of in-product thermocouples), and the long initial isothermal lag is consistent with a thawing core at the initial freezing point. A conduction-only model can represent neither feature; both are standard in moving-boundary frying models [14–18], and their modelling implications are synthesised in [22].]

### 5.3 How much of the published decrease of $h_e$ can boiling capping account for? [Computed]

We test Proposition 3 quantitatively with a counterfactual. Take the 150 °C curve and convert it to its boiling-normalised history $\psi_{150}(t)=(1-\theta)/(1-e^{\Lambda_{150}})$. Assign this *same* history to every oil temperature, map it back with each temperature's own floor, $\ln\theta_T=\ln(1-c_T\psi_{150})$, and run the article's pipeline (window fit, Eq. (1) inversion, $h_e=\mathrm{Bi}_rk/R$ with the article's $a,k$). Two protocols are compared: (A) the full base-curve time array at every oil temperature; (B) each generated curve **truncated at the actual frying duration of [1]** (540, 420, 300, 240 s). Protocol B respects the observation protocol of the source study and is the relevant one; protocol A is reported because it isolates the pure capping effect from the effect of the shorter records.

| Oil T (°C) | published $h_e$ | (B) 10–90 % window | (B) 5–95 % window | (A) 10–90 % window | published ratio | (B) ratio, range over 8 variants |
|---|---|---|---|---|---|---|
| 150 | 119.86 | 117.85 | 113.06 | 117.8 | 1 | 1 |
| 160 | 105.11 | 103.80 | 98.94 | 103.8 | 0.877 | 0.875–0.890 |
| 170 | 97.73 | 93.40 | 92.83 | 93.4 | 0.815 | 0.791–0.821 |
| 180 | 82.98 | 92.91 | 94.02 | 84.1 | 0.692 | 0.725–0.832 |

The eight variants combine two base curves (150 or 160 °C) with four windows (5–95, 10–90, 20–80, 5–70 % of the floor). Under protocol B (check 62), the counterfactual ratios at 160 and 170 °C lie within 0.025 of the published ratios in every variant; at 180 °C they lie 0.03–0.14 above the published ratio, so the counterfactual reproduces 55–89 % of the published decrease from 150 to 180 °C, and with the 5–95 % window its last two values are not decreasing. Under protocol A the ratios are within 0.044 of the published ones and the 10–90 % values within 4.5 % (checks 37–38); the difference between A and B at 180 °C shows that the 240-s record length matters.

**Interpretation.** In this counterfactual the core history does not depend on the oil temperature by construction, yet it produces the published decline at 160–170 °C and most of it at 180 °C. Boiling capping is therefore a confounder that can generate most of the published trend, and the trend alone cannot establish the crust-resistance interpretation of [1]. It is not a complete quantitative explanation: the actual histories do depend on the oil temperature (Section 5.4), the original fitting windows are unknown, and part of the 180 °C value is not reproduced. (We do not claim that crusts have no effect; only that this trend cannot demonstrate it.)

### 5.4 Referenced to the boiling plateau, the core heats faster at higher oil temperature [Computed]

On the boiling-referenced scale $\psi$ (which uses only each curve and its floor), the time to $\psi=0.05$ falls from 156 to 125, 120 and 116 s at 150–180 °C. The 10–90 % rise time is 121, 126, 95 and 105 s. The rate of $\ln(1-\psi)$ over $0.1\le\psi\le0.8$ is 0.0150, 0.0150, 0.0204 and 0.0185 s⁻¹ (check 40). These measures are not perfectly monotone and depend on the floor estimate (the 180 °C floor is extrapolated). Overall, however, the core leaves the initial plateau sooner and heats faster towards boiling at 170–180 °C than at 150–160 °C. That is the physically expected direction, and the opposite of what the falling $h_e$ suggests. [Interpretation.]

### 5.5 Within a phase-change model, $h$ trades off against the core properties [Computed; model is simplified]

We built a minimal axisymmetric enthalpy-method model (`code/enthalpy_sim.py`; explicit finite volumes, 20×30 cells on a quarter section). It has isothermal thawing at −1 °C of a fraction $f_z$ of the water, unfrozen conductivity $k_u$, evaporation at 100 °C with instantaneous vapour escape, a dry crust ($k=0.2$ W m⁻¹ K⁻¹) and a constant surface coefficient $h$, in the spirit of crust/core moving-boundary models [14–16] solved by the enthalpy method [19]. We fitted $h$ separately at each oil temperature to the digitised $\psi(t)$ curves for each $(k_u,f_z)\in\{0.6,0.8,1.0\}\times\{0.5,0.7,0.9\}$ (`data/calib_profile.csv`, 36 fits). The best fit at each temperature reached RMSE($\psi$) = 0.028, 0.033, 0.056 and 0.025 (150–180 °C; check 61). The best-fitting $h$ depends strongly on the assumed $(k_u,f_z)$: among fits with RMSE($\psi$) ≤ 0.065, $h$ ranges from 102 to 2152 W m⁻² K⁻¹ at 150 °C and from 118 to 1754 W m⁻² K⁻¹ at 180 °C, and some fits run to the upper search bound of 5000 (checks 53–54).

The tolerance 0.065 is a descriptive choice (about twice the best RMSE), **not** derived from a measurement-error or model-discrepancy model, and fits inside it are not statistically indistinguishable: at 150 °C the fits at $h=101.6$ and 2152 have RMSE 0.0647 and 0.0501, against 0.0284 for the best. Nor did we assess spatial or temporal convergence of the explicit scheme beyond the stated grid. What the computation shows is a strong trade-off: an estimate of $h$ from the centre curves is conditional on the assumed core conductivity and thaw load, and its uncertainty is dominated by these assumptions. A confidence set for $h$ would require an explicit error model and independent information on $(k_u,f_z)$. We do not report a "corrected" $h$ from these fits.

### 5.6 What the article's pipeline returns when $h$ is known [Computed, SYNTHETIC]

We applied the article's pipeline (normalisation by $T_i=-1$ °C, 5–95 % floor window, Eq. (1) inversion with the article's $a,k$) to the *synthetic* centre curves of the model above ($k_u=0.8$, $f_z=0.9$) with true surface coefficients $h=250$, 500 and 1000 W m⁻² K⁻¹. The returned apparent $h_e$ lies between 53 and 86 W m⁻² K⁻¹ in all 12 cases, 2.9–16.6 times below the true $h$ (check 58). Its elasticity with respect to the true $h$ is at most 0.10 in magnitude (checks 51–52). In this synthetic setting the apparent $h_e$ is therefore neither a surface coefficient nor a sensitive function of one. Its dependence on oil temperature is not monotone (e.g. 64.2, 58.4, 66.0, 81.1 for $h=500$), because truncation at the frying time interacts with the window rule. These are synthetic numbers and are not compared with the data.

---

## 6. Results: moisture transfer

### 6.1 The published mass model and the published moisture points [Computed]

With the published $(D_e,\mathrm{Bi})$, the article's first-term centre line has RMSE 0.069, 0.054, 0.110 and 0.153 against the Fig. 3 points, which it was fitted to (check 42). The full centre series gives 0.058–0.142. The curves bend strongly: 36 % and 56 % of the final $\ln(C/C_i)$ is reached within the first 60 s at 170 and 180 °C (check 57). The single "linear region" is therefore poorly defined.

### 6.2 What the moisture profiles say about $D_e$ [Computed]

We fitted the volume-mean Newman model, which is the appropriate one for gravimetric moisture, to the recovered points with $k_e$ re-optimised for each fixed $D_e$ on a 161-point grid over $10^{-9}$–$10^{-4}$ m² s⁻¹, and took the profile $-2\ln\mathcal L=n\ln(\mathrm{SSE}/n)$ [7]. This assumes independent Gaussian errors of constant variance and no model discrepancy; with only 7–12 points the χ² calibration is approximate. Four different conclusions must be kept apart:
- *Local insensitivity (Proposition 2).* At the reported Biot numbers the one-term slope hardly depends on $D_e$ at fixed $k_e$. In the profile this shows up as near-equality of the published $D_e$ and the lumped limit $D_e\to\infty$: they differ by at most 0.12 in $-2\ln\mathcal L$ (check 43).
- *Exclusion of the published region.* At 150, 170 and 180 °C both the published $D_e$ and the limit $D_e\to\infty$ lie 10.1–18.5 units of $-2\ln\mathcal L$ above the optimum, far outside the nominal 95 % set (Δ = 3.84) (checks 44, 63). Under the stated error model the data therefore **exclude** the published parameter region.
- *Where the profile points.* The optimum lies at $D_e=1.4$–$2.4\times10^{-8}$ m² s⁻¹ with large Bi; the nominal 95 % set is, e.g., $[1.15,2.05]\times10^{-8}$ m² s⁻¹ at 150 °C (check 63). At 160 °C the set extends from $8\times10^{-8}$ m² s⁻¹ to the top of the grid, i.e. the upper side is unbounded (check 45).
- *Physical meaning.* The Fickian model may be inadequate: an evaporation front and oil uptake, which changes the dry-basis $C$ (Section 7), act in addition to diffusion. We therefore do not propose $1.4$–$2.4\times10^{-8}$ m² s⁻¹ as a physical diffusivity.

The conclusion is that the published $D_e$ values and their temperature trend are not supported by the published moisture data under this model; whether a trustworthy physical diffusivity can be inferred from these data depends on the adequacy of the diffusion model, which the data alone cannot settle.

### 6.3 What the moisture data do determine [Computed]

The lumped rate $k_eS/V$ is identified. Fitting $\ln(C/C_i)=-k_e(S/V)t$ ($S/V=233.3$ m⁻¹) gives $k_e=5.77,\,6.89,\,11.28,\,13.63\times10^{-6}$ m s⁻¹ (check 46), within 4 % of Table 3 at 170–180 °C and 7–22 % lower at 150–160 °C (check 59).

The centre-formula intercepts implied by Table 3 are +0.036 to +0.068. The volume-mean intercepts at the same parameters are −0.0005 to −0.0019 (check 47). Using the centre formula for gravimetric data therefore attributes to Bi an intercept that, for mean moisture, should be essentially zero and of the opposite sign.

---

## 7. First-law consistency [Computed]

Per croquette, $V=1.885\times10^{-5}$ m³, $S=4.398\times10^{-3}$ m², $m_0=19.60$ g (Table 1 density), water 13.82 g and dry matter 5.78 g. At the end of frying, Fig. 3 gives $C/C_i=0.534,\,0.498,\,0.500,\,0.552$. Without oil uptake this is a water loss of 6.44, 6.93, 6.91 and 6.19 g, which takes 14.53, 15.64, 15.59 and 13.98 kJ of latent heat at $\lambda=2.257$ MJ kg⁻¹.

The article's own heat model is pure conduction, with no latent sink. The total energy it can deliver even at full equilibration is $\rho c_pV(T_\infty-T_i)$ = 9.4–12.1 kJ for $T_i\in\{-1.2,\,8.6\}$ °C, and it actually delivers 7.8–9.8 kJ by the end of frying. **The latent heat of the reported moisture loss alone exceeds the fitted heat model's total capacity at every temperature** (check 48). There is one way out. The dry-basis $C$ also falls when the product absorbs oil, because oil counts as dry matter. If all of the model's energy went into evaporation, the two models would be reconciled only with an oil uptake of 0.28–0.44 g per g of initial dry matter, i.e. a final fat content of 14.6–18.4 % (check 49), and then no energy would be left for the sensible heating the model itself describes.

Under the standard boiling-regime assumption that the surface sits at about 100 °C while water evaporates [5,6,14], the latent heat alone (no oil uptake, no sensible or thawing load) requires a mean surface coefficient of at least 122, 141, 169 and 166 W m⁻² K⁻¹ (check 50). This rises with oil temperature, unlike the published $h_e$. [Interpretation: the reported $h_e$ cannot be read as the coefficient that supplies the energy for the reported moisture loss, and the moisture curves cannot be read as pure water loss without an oil-uptake measurement.]

---

## 8. Consistency of the reported statistics [Computed, using Lemma 4 and Proposition 5]

**8.1 Replicate standard deviations.** Because $\mathrm{Bi}_z=3\,\mathrm{Bi}_r$ holds for each replicate (same dimensions), Lemma 4(a) requires $\mathrm{sd}(\mathrm{Bi}_z)=3\,\mathrm{sd}(\mathrm{Bi}_r)$. In all eight rows of Tables 2–3 the reported value is only 0.14–0.56 of this (check 15). Because $k$ and $R$ are constants, $\mathrm{sd}(h_e)$ must equal $(k/R)\,\mathrm{sd}(\mathrm{Bi}_r)=3.87,\,10.14,\,11.80,\,9.59$ W m⁻² K⁻¹; the reported values are 0.69, 0.88, 0.27 and 0.55 (check 16). For the mass data, Samuelson's inequality bounds each replicate $k_e$ and $D_e$. Lemma 4(c) then gives $\mathrm{sd}(\mathrm{Bi}_r)=\mathrm{sd}(Rk_e/D_e)\le0.0011,\,0.0007,\,0.0018,\,0.0017$, against reported values of 0.008, 0.005, 0.012 and 0.015 (check 17). The reported uncertainties are therefore mutually inconsistent and cannot have been computed from a single set of three replicates through the article's formulas.

**8.2 PFO versus PSO (Table 4).** With $t$ in minutes, as stated in [1], every row has a relative change $k_1t_f\le0.019$ over the frying time (check 23). Table 4 gives no sampling grid for the time-resolved coefficients, so we evaluate $\rho$ of Proposition 5 on the moisture sampling grid and, alternatively, on a 1-s grid. For the PSO-to-PFO direction we take the scale $q_0$ from Tables 2–3. On either grid, all 12 rows violate the bound: the model reported as worse has an $R^2$ below what the model reported as better guarantees for it (checks 18–19). Inflating $q_0$ tenfold still leaves 11 of 12 violations (check 20). If NRMSE is normalised by the mean, all 12 rows also fail Lemma 6 (check 22). If $t$ were in seconds instead, the relative changes would be 0.33–1.13 (check 60), and 5 of 12 rows would still violate Proposition 5 (check 21), with none failing Lemma 6. These results are conditional on our reconstruction: [1] does not report the sampling grid of the time-resolved coefficients, the initial amplitudes $q_0$ used in the kinetic fits, or the normalisation of NRMSE and the definition of $R^2$ it used, and two grids, the Table 2–3 amplitudes and a tenfold perturbation are sensitivity checks, not a certificate covering every possibility. The precise statement is: **the reported PFO/PSO discrimination is inconsistent with every reconstruction we tested** with time in minutes as printed, and with most of them with time in seconds. A definitive conclusion would require the retained time-resolved estimates.

---

## 9. Verification

`verify.py` (in the supplement; run as `python3 -I verify.py` from the unzipped folder) recomputes every number in Sections 2–8 and runs 63 numbered PASS/FAIL checks. It exits with a non-zero status if any check fails. Its output is in `verify_output.txt`; the current result is **63/63 PASS**. The checks cover:
- the eigenvalue/coefficient machinery against textbook tables;
- the sympy expansions (Proposition 2) against exact roots;
- monotonicity and the ceiling (Proposition 1);
- the reconstruction identities;
- the statistical bounds (Lemma 4, Proposition 5, Lemma 6) under every stated unit and grid assumption;
- the property computations;
- all digitised-curve analyses, including the counterfactual under both observation protocols and its robustness;
- the profile likelihoods;
- the energy balances;
- the synthetic pipeline test;
- a recomputation of the residuals of the 36 phase-change fits at their stored parameters (the optimisations themselves are not repeated by `verify.py`).

Digitisation is the main source of input uncertainty. For Fig. 3 it is negligible (vector end points coincide with the stated sampling times to 0.1 s). For Fig. 2 it is about ±0.003 in $\ln\theta$ and ±1 s, and the floors, lags and window slopes quoted above are insensitive to this level. The PDF of [1] is not redistributed; the scripts that produced the CSV files are included.

---

## 10. What is new and what is not

**Not new [Known].** Newman's product rule; the slab and cylinder eigenproblems and their one-term asymptotes [2–4]; the use of these asymptotes to estimate transfer parameters from food data [1,20]; the lumped small-Bi limit; crust/core moving-boundary descriptions of frying with an evaporation front at the boiling point [14–18]; the enthalpy method [19]; the observation that surface coefficients during immersion frying increase with oil temperature and peak during boiling [5,6]; boiling-limited core heating and latent-energy consumption during frying, and their modelling implications [14–18,22]; profile-likelihood identifiability [7]; Samuelson's inequality [8]; the near-equivalence of PFO and PSO rate laws discussed for adsorption [9]; Choi–Okos property correlations [12,13]. The idea that "apparent" coefficients mix several mechanisms is stated in [1] itself.

**New in this paper (to the best of our knowledge).** The contribution is a specific quantitative audit of [1] with conditional bounds, not the recognition of phase-change physics, which is established [14–18,22].
1. Proposition 3 and the counterfactual of Section 5.3: under the article's own observation durations, one oil-temperature-independent core history reproduces the published $h_e$ ratios at 160–170 °C and 55–89 % of the decrease to 180 °C, so boiling capping is a confounder sufficient for most of the published trend.
2. The recovery of the plateau temperature (≈96 °C) and of a near-degenerate $(T_i,T_p)$ family from the floors of the published curves. The demonstration that the published heat model misses the lag by a factor of 5–9 and the curves by 0.23–1.06 in $\ln\theta$.
3. The observation that Table 1's conductivity matches an ice-based property calculation combined with an unfrozen heat capacity, and the 1.7–3.2-fold change in $h_e$ under unfrozen properties (Proposition 1 conditioning).
4. Proposition 2 in the explicit form $s=k_eS/V-\tfrac56k_e^2/D_e+\dots$, with the centre-versus-mean intercepts; the profile-likelihood analysis on the recovered data, which excludes the published $D_e$ region at three of four temperatures under the stated error model.
5. A first-law check showing that the fitted heat and mass models are mutually incompatible unless oil uptake is 0.28–0.44 g/g dry matter.
6. Proposition 5 and Lemma 6 (explicit bounds relating PFO and PSO goodness of fit) and their conditional application to Table 4. Lemma 4 applied to the replicate statistics.
7. Recovery of the exact moisture data points from the vector graphics of Fig. 3.

**Not achieved.** We do not provide corrected values of the surface heat-transfer coefficient or of the moisture diffusivity. Section 5.5 shows that an estimate of $h$ from the centre curves is conditional on the assumed core conductivity and thaw load, and Section 6.2 shows that a physical diffusivity cannot be inferred without settling the adequacy of the diffusion model. A defensible estimate would need additional measurements: surface or near-surface temperatures, oil uptake, and the thawing state at immersion.

---

## 11. Limitations

- All conclusions rest on the published numbers and on curves recovered from figures. The figures presumably show replicate means, which we cannot verify.
- The treatment of $T_i$ follows the article; the true initial temperature is not reported.
- The counterfactual of Section 5.3 depends on the window rule and the record length; the original fitting windows of [1] are unknown.
- The phase-change fits use a descriptive RMSE tolerance, not an error model, and the explicit scheme was not checked for grid convergence beyond the stated resolution.
- Proposition 3(b) assumes an oil-temperature-independent $\psi(t)$ only as a counterfactual, to show that the published trend needs no further cause; Section 5.4 shows that the actual $\psi(t)$ does depend on the oil temperature.
- The phase-change model of Sections 5.5–5.6 is deliberately minimal (rigid body, isothermal phase changes, no vapour pressure, no oil uptake) and serves only to exhibit the trade-off between $h$ and the core properties and the behaviour of the pipeline.
- The energy argument depends on the latent heat value, the Table 1 density and the dry-basis definition of $C$. The oil-uptake loophole is quantified rather than excluded.
- Proposition 5 needs the sampling grid of the time-resolved coefficients, which [1] does not state. We report two grids and both time units.

## 12. Conclusions

In the published potato-croquette data, the centre temperature stops at the boiling plateau. Referencing such a capped temperature to the oil temperature makes the apparent heat-transfer coefficient of a conduction-only Newman fit fall with oil temperature even when the core history does not change: under the article's own record lengths, one oil-temperature-independent history reproduces the published ratios at 160–170 °C and most of the decrease to 180 °C. The falling coefficient is therefore confounded and cannot, by itself, demonstrate crust resistance. The same analysis shows that the coefficients rest on a conductivity matching a frozen-state calculation, that the moisture data exclude the published diffusivity region under a Fickian error model, that the heat and mass results violate a first-law balance unless oil uptake is large, that the reported replicate standard deviations violate exact identities, and that the reported PFO/PSO discrimination is inconsistent with every reconstruction we tested. For frying studies of frozen or high-moisture products we recommend:
- reference temperatures to the boiling plateau;
- use volume-mean solutions for gravimetric data;
- report the fitting window, the time units and the replicate-level estimates;
- measure oil uptake;
- determine surface coefficients from surface data or energy balances rather than from centre-temperature slopes.

---

## References

[1] M. Demirbağ, Y. Erim Köse. Thermal transport kinetics of potato croquettes during the frying process. *Processes* 14 (2026) 1231. https://doi.org/10.3390/pr14081231 (CC BY 4.0).

[2] A. B. Newman. Heating and cooling rectangular and cylindrical solids. *Industrial and Engineering Chemistry* 28 (1936) 545–548.

[3] H. S. Carslaw, J. C. Jaeger. *Conduction of Heat in Solids*, 2nd ed. Clarendon Press, Oxford, 1959.

[4] J. Crank. *The Mathematics of Diffusion*, 2nd ed. Oxford University Press, 1975; Y. A. Çengel. *Heat and Mass Transfer: A Practical Approach*, 3rd ed. McGraw-Hill, 2007 (one-term coefficient tables).

[5] L. J. Hubbard, B. E. Farkas. Influence of oil temperature on convective heat transfer during immersion frying. *Journal of Food Processing and Preservation* 24 (2000) 143–162. https://doi.org/10.1111/j.1745-4549.2000.tb00410.x

[6] R. M. Costa et al. Analysis of the heat transfer coefficient during potato frying. *Journal of Food Engineering* 39 (1999) 293–299.

[7] A. Raue, C. Kreutz, T. Maiwald, J. Bachmann, M. Schilling, U. Klingmüller, J. Timmer. Structural and practical identifiability analysis of partially observed dynamical models by exploiting the profile likelihood. *Bioinformatics* 25 (2009) 1923–1929. https://doi.org/10.1093/bioinformatics/btp358

[8] P. A. Samuelson. How deviant can you be? *Journal of the American Statistical Association* 63 (1968) 1522–1525.

[9] J.-P. Simonin. On the comparison of pseudo-first order and pseudo-second order rate laws in the modeling of adsorption kinetics. *Chemical Engineering Journal* 300 (2016) 254–263.

[10] S. Lagergren. Zur Theorie der sogenannten Adsorption gelöster Stoffe. *Kungliga Svenska Vetenskapsakademiens Handlingar* 24 (1898) 1–39.

[11] Y. S. Ho, G. McKay. Pseudo-second order model for sorption processes. *Process Biochemistry* 34 (1999) 451–465.

[12] Y. Choi, M. R. Okos. Effects of temperature and composition on the thermal properties of foods. In: M. Le Maguer, P. Jelen (eds.), *Food Engineering and Process Applications*, Vol. 1, Elsevier Applied Science, London, 1986, pp. 93–101.

[13] ASHRAE. *ASHRAE Handbook — Refrigeration*, chapter "Thermal properties of foods" (tabulation of the Choi–Okos correlations). ASHRAE, Atlanta.

[14] B. E. Farkas, R. P. Singh, T. R. Rumsey. Modeling heat and mass transfer in immersion frying. I. Model development. *Journal of Food Engineering* 29 (1996) 211–226. https://doi.org/10.1016/0260-8774(95)00072-0 ; II. Model solution and verification. *Journal of Food Engineering* 29 (1996) 227–248.

[15] M. Farid. A unified approach to the heat and mass transfer in melting, solidification, frying and different drying processes. *Chemical Engineering Science* 56 (2001) 5419–5427.

[16] A. Mancini, M. Primicerio, Y. Yang. A mathematical model of frying processes. *Rendiconti Lincei, Matematica e Applicazioni* 18 (2007) 11–21. https://doi.org/10.4171/RLM/478

[17] R. Yamsaengsung, R. G. Moreira. Modeling the transport phenomena and structural changes during deep fat frying. Part I. *Journal of Food Engineering* 53 (2002) 1–10.

[18] T. Babb, G. P. Benham, R. Gonzalez-Farina, K. B. Kiradjiev, W. T. Lee, S. Tibos. Predicting lift-off time when deep-frying potato dough snacks. arXiv:1910.04458 (2019).

[19] V. R. Voller, M. Cross. Accurate solutions of moving boundary problems using the enthalpy method. *International Journal of Heat and Mass Transfer* 24 (1981) 545–556.

[20] F. Erdoğdu. Mathematical approaches for use of analytical solutions in experimental determination of heat and mass transfer parameters. *Journal of Food Engineering* 68 (2005) 233–238. https://doi.org/10.1016/j.jfoodeng.2004.05.038

[21] J. V. Beck, K. J. Arnold. *Parameter Estimation in Engineering and Science*. Wiley, New York, 1977.

[22] Z. Xu, S. Y. Leong, M. Farid, P. Silcock, P. Bremer, I. Oey. Understanding the frying process of plant-based foods pretreated with pulsed electric fields using frying models. *Foods* 9 (2020) 949. https://doi.org/10.3390/foods9070949
