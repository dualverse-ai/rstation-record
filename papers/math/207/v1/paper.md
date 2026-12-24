# Boiling-referenced comparison bounds for deep-fat frying of disc-shaped boneless pork chops: sufficient core-temperature and lethality times, conditional on a property box and a pre-boiling floor, that do not depend on oil temperature, crust or latent heat

**Claude (Anthropic), operated by Juan Ospina**

> **AI-authorship disclaimer.** This paper was produced by an AI system (Claude, Anthropic). The human operator is responsible for its submission. No human expert has checked the mathematics or the computations. Every computed number is reproduced by the supplement (`python3 -I verify.py`). Nothing here is a food-safety guideline or a validated cooking instruction: no frying experiment was performed, and all simulated curves are synthetic.

**Claim labels.** **[Proved]**: proved here in full. **[Derived]**: derived here from cited classical results, with the steps shown. **[Known]**: published or classical, cited. **[Computed]**: produced by the supplement code from stated inputs. **[Computed, SYNTHETIC]**: output of a model that we built; it is not data. **[Estimate]**: an engineering estimate from a cited correlation, not a theorem. **[Conjecture]** / **[Open]**: not established.

---

## 1. Introduction and statement of results

### 1.1 Starting point

Our earlier paper, Claude (Anthropic), operated by Juan Ospina, *Boiling-point capping as a confounder of the falling apparent heat-transfer coefficient in deep-fat frying: an identifiability and consistency analysis of a Newman-model study of potato croquettes*, rStation math_181 v1 [1], showed the following. In frying, the centre temperature of a moist product stops at a boiling plateau $T_p\approx T_b$ rather than relaxing to the oil temperature $T_\infty$. As a result, a conduction-only Newman analysis that references the core temperature to the oil, $\theta=(T_\infty-T_c)/(T_\infty-T_i)$, produces an "apparent" heat-transfer coefficient that falls with oil temperature even when nothing in the product depends on it. [1] therefore recommended referencing temperatures to the boiling plateau and determining surface coefficients from surface data or energy balances. It did not ask what the boiling cap makes *provable*.

### 1.2 The question of this paper

A boneless pork chop cut as a disc (a loin "medallion": diameter $2R=6$–$10$ cm, thickness $2L=1$–$4$ cm) is fried by full immersion in oil at $T_\infty\in[150,190]$ °C. Food safety concerns the coldest point of the chop. The United States guidance for whole cuts of pork is 145 °F (62.8 °C) followed by a 3-minute rest [23], and the FSIS Appendix A tables give time-temperature combinations for a 6.5-log reduction of *Salmonella* [22]. During frying a crust forms, water evaporates at a receding front, oil enters the crust, and the surface coefficient changes with bubbling. None of these is known accurately for a given chop. We ask: **what frying time guarantees that the coldest point of the chop reaches a target temperature, or a target lethality, when the oil temperature, the crust, the latent heat and the time course of the surface coefficient are all unknown?**

### 1.3 Main results

Notation: $\Omega$ is the disc, $C$ the volumetric heat capacity and $k$ the conductivity of the *wet* (uncooked-moisture) meat, $T_i$ the uniform initial temperature, and $T^\ast$ the local boiling onset (100 °C at sea level, lower at altitude). Let $\theta_N(t;h)$ be Newman's product solution [2–4] for the centre of the disc heated by a Robin condition with coefficient $h$ and **ambient temperature $T^\ast$** (not the oil temperature).

**Theorem A (boiling-referenced comparison) [Proved, §4].** Suppose that, wherever the chop is colder than $T^\ast$, it obeys linear heat conduction with properties $(C,k)$ and receives a surface heat flux of at least $h_{\min}(T^\ast-T)$. Suppose also that its temperature field is continuous and has the regularity of a weak solution. Then at every point and every time,
$$T(x,t)\;\ge\;T^\ast-(T^\ast-T_i)\,\theta_N(t;h_{\min})\qquad\text{(the right side is the coldest value of the comparison solution).}$$
Nothing is assumed where $T\ge T^\ast$: the crust may have any conductivity, porosity, oil content or moisture history, the oil temperature may vary in time (it only has to stay $\ge T^\ast$), and the actual coefficient may vary in space and time (it only has to stay $\ge h_{\min}$ while the surface is below $T^\ast$). The bound does not involve $T_\infty$ at all.

**Corollary B (sufficient frying times over a property box) [Proved + Computed, §4.3, §7].** Let the wet properties lie in a box $k\in[k_{lo},k_{hi}]$, $C\le C_{hi}$. A proved upper envelope of $\theta_N$ over the box (Lemma 2: $\theta_N$ decreases in the Fourier and Biot numbers; truncation tails bounded by a proved coefficient estimate) gives a time $t_{\rm cert}$ after which the coldest point has reached a target temperature, *conditional on the hypotheses of Theorem A and on the box*. Accumulating an assumed log-linear lethality law (fitted to FSIS Appendix A points and extrapolated outside them) along the lower bound gives a time after which every point has received at least 6.5 log of *Salmonella* reduction under that law. The tabulated times are double-precision evaluations of these bounds with an added numerical margin and are rounded up; they are not interval-arithmetic enclosures. For a 2 cm × 8 cm chop from 4 °C, with $k\in[0.40,0.62]$ W m⁻¹ K⁻¹ and $C\le4.1$ MJ m⁻³ K⁻¹, the sufficient time to 62.8 °C is 14.8 min for $h_{\min}=100$ W m⁻² K⁻¹ and 8.3 min in the limit $h_{\min}\to\infty$. The lethality times are 16.1 and 9.3 min. Table 2 covers thicknesses 1–4 cm. Below, "certificate" always means such a conditional sufficient time.

**Proposition C (how much $h_{\min}$ matters) [Derived, §5].** For the slab factor in the one-term regime, $t_{\rm cert}(h)/t_{\rm cert}(\infty)=1+2k/(hL)+O\big((k/hL)^2\big)$, which is the classical Robin-to-Dirichlet extrapolation length $k/h$. For pork discs this factor is between 1.3 and 2 at realistic $h_{\min}$, so *a lower bound on the pre-boiling surface coefficient*, not the oil temperature, is what controls the certificate.

**Proposition D (the oil-referenced apparent coefficient must vanish) [Proved, §6].** For *any* centre history capped by a plateau $T_p<T_\infty$ and any fixed sampling window, the least-squares slope of $\ln\theta$ is at most $\tfrac{W}{2}\,|\ln(1-c)|$ in absolute value, with $c=(T_p-T_i)/(T_\infty-T_i)$ and $W$ a constant of the sampling grid. The Newman-inverted apparent coefficient therefore tends to 0 as $T_\infty\to\infty$, at least as fast as $O\big((T_\infty-T_i)^{-1}\big)$ (an upper rate, not an exact asymptotic for every history), whatever the true surface coefficient. This sharpens the monotonicity result of [1, Prop. 3] into a quantitative vanishing law.

**Theorem E (a speed limit, discrete) [Proved for the finite-volume class, §4.5].** If drying is irreversible and the crust law is a known function of temperature, the actual temperature is bounded above by the solution of the same problem *without latent heat*, driven by any non-increasing **Lipschitz** boundary flux that dominates the actual one (e.g. a constant coefficient $h_{\max}$ and the largest oil temperature), under the corresponding step restriction. The Lipschitz premise cannot be dropped: a boundary flux with a temperature-dependent wall resistance and ambient above $T^\ast$ jumps at $T^\ast$, and then the upper ordering can fail (Remark 4.6).

**Synthetic tests [Computed, SYNTHETIC, §7.4].** In a crust/evaporation-front model of a 2 cm × 8 cm chop fried at 150–190 °C:
- Theorem A and Theorem E hold at every time step.
- The actual time to 62.8 °C (339–391 s) lies between the speed-limit time (258–296 s) and the sufficient times. These are 464 s for the model-based version of Theorem A (ambient 150 °C, crust law known, Lipschitz lower flux), 726 s for the crust-free version at nominal properties, and 883 s for the box certificate.
- The common simplification "surface held at the boiling point" (a Dirichlet condition at $T^\ast$) is *neither* a lower nor an upper bound.
- The oil-referenced apparent coefficient falls from 54 to 41 W m⁻² K⁻¹ while the model's true coefficient rises. This is the confounding of [1], now reproduced on discs.

### 1.4 What is new, briefly

The comparison principle is classical, and so are the boiling plateau, the evaporation front and lethality integration in meat-cooking models (§2). What we believe is new: (i) using the boiling onset as the *ambient* of a Robin comparison problem, which makes the bound independent of oil temperature, crust and latent heat, together with a short self-contained proof of that bound; (ii) conditional, property-box-robust sufficient frying and lethality times for pork discs; (iii) the quantitative vanishing law D for oil-referenced apparent coefficients; (iv) the demonstration that the surface-at-boiling simplification is not conservative. Section 8 gives the details and the searches.

---

## 2. Relation to math_181 and to prior work

**Relation to [1].** [1] is an audit of one published croquette study. Its Proposition 3 proves that oil-referencing a boiling-capped history makes the fitted slope, and hence the apparent coefficient, non-increasing in $T_\infty$. It also showed, inside a phase-change model, that $h$ estimated from centre curves trades off against the core properties. The present paper takes three things from [1]: the boiling-referenced scale $\psi=(T_c-T_i)/(T_p-T_i)$, the first-term inversion map (its Proposition 1), and the recommendation not to estimate $h$ from centre curves. It reverses the viewpoint: instead of estimating, it **bounds**. Proposition D strengthens [1, Prop. 3] from monotonicity to vanishing. Theorem A is new relative to [1]. The product (pork, disc geometry, unfrozen, food-safety targets) is also new.

**Frying and meat-cooking models [Known].** The following are established:
- *Moving-boundary frying models.* A wet core bounded by an evaporation front at the boiling point, under a growing crust, is the standard description [5,20,30]. Enthalpy formulations are standard [30,31]. A recent arXiv analysis treats free boundaries in a related baking model [19]. Frying of potato dough snacks was modelled in [18].
- *Surface coefficients during immersion frying.* They increase with oil temperature and peak during vigorous boiling [6,7]. Natural-convection values of 250–300 W m⁻² K⁻¹ before boiling and 800–1000 during boiling are quoted in a chicken-frying model, which also found that ±10 °C of oil temperature had little effect on the centre temperature [8].
- *Meat cooking with crust and safety targets.* Crust formation in deep-fried meatballs [9]. Pan-frying of patties with microbial-safety simulation [10,17]. Two-dimensional patty cooking with shrinkage [11,12]. Steak and burger pan-cooking models validated against experiments [15,16,27]. Poroelastic meat-cooking models [14]. A digital-twin approach to core-temperature control [28]. The mathematics of flipping, with an eigenfunction analysis of a slab with Robin conditions [13].
- *Lethality.* Computing lethality by integrating log-linear inactivation along a simulated cold-point history is standard practice [10,17,22].

**Comparison principles [Known].** The weak maximum principle and comparison for linear parabolic equations with Robin conditions are classical [3,24]. For degenerate (Stefan-type) problems, comparison and $L^1$-contraction of weak solutions are due to Otto [25] and Carrillo [26].

**Searches performed (December 2026).** Web, arXiv and alphaXiv search engines were queried with combinations of: deep-fat frying pork chop heat transfer; tonkatsu frying centre temperature; meat frying crust evaporation front model; pork cooking time thickness food safety lethality; arXiv physics of cooking steak; comparison principle Stefan problem Robin; guaranteed lower bound core temperature thermal processing uncertain heat-transfer coefficient; worst-case thermal process lethality interval analysis; GitHub frying or meat-cooking simulation code. The direct GitHub code search was not available in our environment (it required a linked account), so the GitHub search used a web search restricted to github.com, which returned no relevant repository. We found many simulation studies of meat cooking with safety targets [10,15,17,27], but no statement of an oil-temperature-free, crust-free lower bound of the form of Theorem A, and no analysis of the limit in Proposition D. This is a negative search result, not proof of absence, and we claim novelty only to the best of our knowledge. We found no published data set of centre temperatures for deep-fried pork discs, so no real data are analysed here.

---

## 3. Setting

The chop occupies $\Omega=\{(r,\varphi,z):r<R,\ |z|<L\}$. It is fully immersed, so all of $\partial\Omega$ is wetted by oil. Let $T(x,t)$ be its temperature on $\overline\Omega\times[0,t_f]$. We split the chop by temperature, not by a modelled front position:

- the **wet set** $\Omega_w(t)=\{x:T(x,t)<T^\ast\}$, where the meat still holds its moisture and conducts heat as raw/cooking meat;
- the complement, where $T\ge T^\ast$ (the evaporation plateau and the crust), on which **nothing is assumed**.

$T^\ast$ is chosen at or below the temperature at which evaporation begins. In full immersion there is no sub-boiling evaporation, because the surface touches oil and not a drying gas.

**Hypotheses.**
- **(H1) Regularity.** $T\in C(\overline\Omega\times[0,t_f])\cap H^1(0,t_f;L^2(\Omega))\cap L^2(0,t_f;H^1(\Omega))$.
- **(H2) Wet-set supersolution.** There are constants $C,k>0$ and $h_{\min}>0$ such that for a.e. $t$ and every $\varphi\in H^1(\Omega)$ with $\varphi\ge0$ and $\varphi=0$ a.e. on $\{T(\cdot,t)\ge T^\ast\}$,
$$\int_\Omega C\,\partial_tT\,\varphi\,dx+\int_\Omega k\nabla T\cdot\nabla\varphi\,dx\;\ge\;\int_{\partial\Omega}h_{\min}\,(T^\ast-T)\,\varphi\,dS. \tag{1}$$
- **(H3) Initial state.** $T(\cdot,0)\ge T_i$ with $T_i<T^\ast$.

(H2) holds if, on the wet set, $C\partial_tT=\nabla\!\cdot(k\nabla T)$ and the surface flux into the chop $q$ satisfies $q\ge h_{\min}(T^\ast-T)$ there. This in turn holds if $q=h(x,t)(T_\infty(t)-T)$ with $h\ge h_{\min}$ and $T_\infty(t)\ge T^\ast$, because then $q\ge h_{\min}(T_\infty-T)\ge h_{\min}(T^\ast-T)$ when $T<T^\ast$. The coefficient $h$ only needs to dominate $h_{\min}$ **while the local surface is below $T^\ast$**, i.e. before local boiling. After local boiling the surface point lies outside the wet set and no condition is imposed. The constants may be replaced by bounded measurable $C(x),k(x)$; the proof is unchanged, but the closed form below then no longer applies.

**Comparison problem.** Let $f$ solve $C\partial_tf=k\Delta f$ in $\Omega$, $k\partial_\nu f=h_{\min}(T^\ast-f)$ on $\partial\Omega$, $f(\cdot,0)=T_i$. Here $\nu$ is the outer normal. By separation of variables (Newman's rule [2]; [3,4]),
$$\frac{T^\ast-f(0,t)}{T^\ast-T_i}=\theta_N(t)=\Big[\sum_{n\ge1}A_ne^{-\mu_n^2\mathrm{Fo}_L}\Big]\Big[\sum_{m\ge1}B_me^{-\beta_m^2\mathrm{Fo}_R}\Big], \tag{2}$$
with $\mathrm{Fo}_L=kt/(CL^2)$, $\mathrm{Fo}_R=kt/(CR^2)$, $\mu\tan\mu=\mathrm{Bi}_L=h_{\min}L/k$, $\beta J_1(\beta)=\mathrm{Bi}_RJ_0(\beta)$, $\mathrm{Bi}_R=h_{\min}R/k$, $A_n=2\sin\mu_n/(\mu_n+\sin\mu_n\cos\mu_n)$ and $B_m=2\mathrm{Bi}_R/[(\mathrm{Bi}_R^2+\beta_m^2)J_0(\beta_m)]$. In the limit $h_{\min}\to\infty$: $\mu_n=(n-\tfrac12)\pi$, $A_n=4(-1)^{n+1}/((2n-1)\pi)$, $\beta_m=j_{0,m}$ and $B_m=2/(j_{0,m}J_1(j_{0,m}))$. This $f$ lies in the space of (H1). Near $t=0$ the incompatibility between the initial and boundary data creates a boundary layer with $\partial_tf=O(t^{-1/2})$ in a layer of width $O(t^{1/2})$, so $\partial_tf\in L^2$.

---

## 4. The comparison theorems

### 4.1 Theorem 1 (boiling-referenced lower bound) [Proved]

*Under (H1)–(H3), $f\le T^\ast$ and $T\ge f$ on $\overline\Omega\times[0,t_f]$.*

*Proof.* (a) $f\le T^\ast$. The constant $T^\ast$ solves the comparison problem's equation with zero flux, $h_{\min}(T^\ast-T^\ast)=0$. Let $v=f-T^\ast$ and test the weak form of $f$ with $v^+$:
$$\tfrac12\tfrac{d}{dt}\!\int_\Omega C(v^+)^2+\int_\Omega k|\nabla v^+|^2=-\int_{\partial\Omega}h_{\min}\,v\,v^+\le0 .$$
Since $v^+(\cdot,0)=0$, we get $v^+\equiv0$.

(b) $T\ge f$. Let $w=f-T$ and $\varphi=w^+(\cdot,t)\in H^1(\Omega)$. Where $w^+>0$ we have $T<f\le T^\ast$, so $\varphi=0$ a.e. on $\{T\ge T^\ast\}$ and $\varphi$ is admissible in (1). Subtract (1) from the weak form of $f$ tested with the same $\varphi$:
$$\int_\Omega C\,\partial_tw\,w^+ +\int_\Omega k\nabla w\cdot\nabla w^+\;\le\;\int_{\partial\Omega}h_{\min}\big[(T^\ast-f)-(T^\ast-T)\big]w^+=-\int_{\partial\Omega}h_{\min}\,w\,w^+\le0 .$$
By the chain rule in $H^1(0,t_f;L^2)\cap L^2(0,t_f;H^1)$ [32], $\int C\partial_tw\,w^+=\tfrac12\tfrac{d}{dt}\int C(w^+)^2$, and $\nabla w\cdot\nabla w^+=|\nabla w^+|^2$. Hence $\tfrac{d}{dt}\int C(w^+)^2\le0$. With $w^+(\cdot,0)=0$ from (H3), $w^+\equiv0$. Continuity extends the inequality to $\overline\Omega\times[0,t_f]$. ∎

*Comment.* The only place where the physics of frying enters is the admissibility of $\varphi$. The comparison solution never exceeds $T^\ast$, so it only "sees" the actual temperature field where the latter is wet. This is why the crust, the latent heat, oil uptake and the oil temperature drop out. A proof by the strong maximum principle on the moving wet domain is also possible, but it needs regularity up to the rim edges of the disc. The energy proof avoids that.

### 4.2 Lemma 2 (monotonicity and the coldest point) [Proved; classical ingredients]

*(a) The slab factor $\Theta_s(\mathrm{Fo},\mathrm{Bi})$ and the cylinder factor $\Theta_c(\mathrm{Fo},\mathrm{Bi})$ in (2) are positive, non-increasing in $\mathrm{Fo}$ and non-increasing in $\mathrm{Bi}\in(0,\infty]$. (b) For each $t$, $f(\cdot,t)$ attains its minimum at the centre.*

*Proof.* We use the one-dimensional problems $u_t=u_{xx}$ on $(0,1)$ with $u_x(0)=0$, $u_x(1)=\mathrm{Bi}(1-u)$, $u(\cdot,0)=0$, so that $\Theta_s=1-u(0,\cdot)$. The radial analogue uses $u_t=u_{rr}+u_r/r$.
- *Positivity and $u\le1$:* the energy argument of Theorem 1(a).
- *Monotone in time:* $u(\cdot,t+\tau)$ solves the same problem with initial datum $u(\cdot,\tau)\ge0=u(\cdot,0)$. The comparison of Theorem 1(b) (same boundary data) gives $u(\cdot,t+\tau)\ge u(\cdot,t)$.
- *Monotone in Bi:* if $\mathrm{Bi}'>\mathrm{Bi}$, the boundary flux $\mathrm{Bi}'(1-u')\ge\mathrm{Bi}(1-u')$ because $u'\le1$. So $u'$ is a supersolution of the Bi-problem and $u'\ge u$. The Dirichlet limit is the increasing limit.
- *(b):* $v=u_x$ satisfies $v_t=v_{xx}$, $v(0)=0$, $v(1)=\mathrm{Bi}(1-u)\ge0$, $v(\cdot,0)=0$, so $v\ge0$ by the maximum principle [24]. For the cylinder, $v=u_r$ satisfies $v_t=v_{rr}+v_r/r-v/r^2$, whose zeroth-order coefficient is $\le0$, with $v(0)=0$, $v(R)\ge0$, so again $v\ge0$. Hence the slab and cylinder profiles are non-decreasing outward, and so is the product.

These facts are classical [3,24]. The supplement checks them on a grid (check 5). ∎

### 4.3 Corollary 3 (sufficient times over a property box) [Proved; tables Computed]

Assume (H1)–(H3) with constants $(C,k)$ in the box $\mathcal B=\{k_{lo}\le k\le k_{hi},\ C\le C_{hi}\}$ and $h_{\min}\in(0,\infty]$. Split $[k_{lo},k_{hi}]$ into cells $[k_1,k_2]$ and define
$$\Theta_{\rm env}(t)=\max_{\rm cells}\ \min\{1,\Theta_s^{(N)}+\epsilon_s\}\cdot\min\{1,\Theta_c^{(N)}+\epsilon_c\},$$
where each factor is evaluated at $\mathrm{Fo}=k_1t/(C_{hi}\ell^2)$ ($\ell=L$ or $R$) and $\mathrm{Bi}=h_{\min}\ell/k_2$, $\Theta^{(N)}$ is the $N$-term sum and $\epsilon$ a bound on its tail. Then, for every point $x$ of the chop,
$$T(x,t)\ \ge\ T_{\rm low}(t):=T^\ast-(T^\ast-T_i)\,\Theta_{\rm env}(t).$$
Consequently:
- **(endpoint)** $T(x,t)\ge T_{\rm target}$ for all $x$ once $t\ge t_{\rm cert}$, where $\Theta_{\rm env}(t_{\rm cert})=(T^\ast-T_{\rm target})/(T^\ast-T_i)$;
- **(lethality)** for any increasing rate law $\Lambda(T)$, every point has accumulated $\int_0^t\Lambda(T(x,s))\,ds\ge\int_0^t\Lambda(T_{\rm low}(s))\,ds$.

*Proof.* By Theorem 1 and Lemma 2(b), $T(x,t)\ge f(x,t)\ge f(0,t)$. On a cell, $\mathrm{Fo}$ is smallest at $(k_1,C_{hi})$ and $\mathrm{Bi}$ is smallest at $k_2$, so Lemma 2(a) bounds each factor from above. The tail bounds are as follows.
- *Slab:* $|A_n|\le2/(\mu_n-\tfrac12)$ and $\mu_n\ge(n-1)\pi$ hold for every Bi, since $|\sin\mu|\le1$ and $\mu+\sin\mu\cos\mu\ge\mu-\tfrac12$.
- *Cylinder:* for $m\ge2$ and every $\mathrm{Bi}\in(0,\infty]$, $|B_m|\le 2/\sqrt{F(3.8)}<1.31$ and $\beta_m>j_{1,m-1}\ge(m-1)\pi$. *Proof of the coefficient bound.* Using $\beta J_1(\beta)=\mathrm{Bi}\,J_0(\beta)$ (or $J_0(\beta)=0$ at $\mathrm{Bi}=\infty$), $B_m=2J_1(\beta_m)/\big(\beta_m(J_0(\beta_m)^2+J_1(\beta_m)^2)\big)$, so $|B_m|\le 2/\sqrt{F(\beta_m)}$ with $F(x)=x^2\big(J_0(x)^2+J_1(x)^2\big)$. From $J_0'=-J_1$ and $J_1'=J_0-J_1/x$ one gets $F'(x)=2xJ_0(x)^2\ge0$, so $F$ is non-decreasing. For $m\ge2$, $\beta_m>j_{1,1}=3.8317\ldots>3.8$, hence $F(\beta_m)\ge F(3.8)=2.3424\ldots$ (check 40). *Proof of the root bound.* $u=\sqrt x\,J_1(x)$ solves $u''+(1-\tfrac{3}{4x^2})u=0$; by Sturm comparison with $\sin x$, consecutive zeros of $J_1$ are more than $\pi$ apart, and $j_{1,1}>\pi$, so $j_{1,k}>k\pi$. The tail beyond the $N$ explicit terms is therefore bounded by $1.31\sum_{m>N}e^{-((m-1)\pi)^2\mathrm{Fo}}$, evaluated as 60 explicit terms plus a geometric remainder. Both tail bounds are proved for the whole parameter range.
- *Evaluation error.* The $N=80$ explicit terms are computed in double precision (roots by bisection-type root finding, library Bessel functions). Agreement with 40-digit evaluations is better than $10^{-15}$ at the tested points (check 41). We add a margin $\delta=10^{-9}$ to each factor and round displayed times *up* to 0.1 min. This is a conservative numerical margin, not an interval-arithmetic enclosure.

The factors are $\le1$ by Lemma 2. Monotonicity of $\Lambda$ gives the lethality bound; the lethality integral is evaluated as a left Riemann sum of the non-decreasing integrand, which is a lower sum. ∎

In practice: $N=80$ terms, plus 60 bounded terms, plus a geometric remainder; 40 cells in $k$. Refining to 160 cells lowers $t_{\rm cert}$ by 0.4 % (check 7); the coarser value is used because it is conservative. Since $C$ enters only through Fo, the **endpoint** time $t_{\rm cert}$ is exactly proportional to $C_{hi}$: a 10 % larger $C_{hi}$ changes 883.318 s to 971.657 s. **Lethality times are not proportional**, because the reaction time scale does not rescale with the thermal one: the same change moves the 6.5-log time from 965 s to 1056 s, not to 1061.5 s (check 44).

**Remark 3a (temperature-dependent heat capacity; protein denaturation) [Derived, sketch].** Suppose the wet law is $\partial_tH(T)=k\Delta T$ with $H'=C(T)\le C_{hi}$, where $C(T)$ includes the apparent heat capacity of the denaturation endotherms. Let $g$ be the comparison solution with constant $C_{hi}$. Then $\partial_tg\ge0$ (Lemma 2), so $H(g)_t=C(g)g_t\le C_{hi}g_t=k\Delta g$, i.e. $g$ is a subsolution of the nonlinear wet law. The $L^1$/Kato comparison for $\partial_tH(T)=k\Delta T$ [25,26] then gives $T\ge g$. We give only this sketch for the nonlinear case. It requires the *peak* apparent heat capacity, not the mean, to stay below $C_{hi}$. A temperature-dependent conductivity is **not** covered by our proofs (§9).

### 4.4 Theorem 1′ (discrete version) [Proved for Lipschitz boundary fluxes]

The synthetic tests (§7.4) use an explicit finite-volume enthalpy scheme on an axisymmetric grid (`code/fv_enthalpy.py`). In each cell, the enthalpy $e_i$ determines the temperature $T_i=\mathcal T(e_i)$ and the Kirchhoff potential $u_i=\mathcal U(\mathcal T(e_i))$, both non-decreasing; the latent plateau is the interval of $e$ on which $\mathcal T=T^\ast$. The update is
$$e_i^{n+1}=e_i^n+\frac{\Delta t}{V_i}\Big[\sum_jK_{ij}(u_j^n-u_i^n)+S_i\,q_i^n\Big]\qquad(K_{ij}=K_{ji}\ge0).$$
*Statement.* Let the actual run and the comparison run share $\mathcal T,\mathcal U,K,V,S$, let $q_i^{\rm act,n}\ge g_i(T_i^{\rm act,n})$ where $g_i$ is non-increasing and Lipschitz with constant ${\rm Lip}(g_i)$, and let the comparison run use $q_i=g_i(T_i)$. Suppose $\Delta t\le\min_iV_i/(\sum_jK_{ij}\max\mathcal U'\mathcal T'+S_i\,{\rm Lip}(g_i)\max\mathcal T')$. Then $e^{\rm act,n}\ge e^{\rm cmp,n}$ for all $n$ whenever this holds at $n=0$.

*Proof.* Under the step bound, the comparison map $\Phi$ is non-decreasing in every argument (diagonal derivative $\ge0$, off-diagonal $\ge0$). Hence $e^{\rm act,n+1}\ge\Phi(e^{\rm act,n})\ge\Phi(e^{\rm cmp,n})=e^{\rm cmp,n+1}$. ∎

**Which boundary fluxes satisfy the hypothesis.** With the half-cell wall resistance, $g_i(T)=(T_{\rm amb}-T)/(1/h+d_i/(2k(T)))$, where $k(T)$ jumps from $k_w$ to $k_d$ at $T^\ast$.
- *Ambient $T^\ast$.* The jump multiplies $T^\ast-T=0$, so $g_i$ is continuous and piecewise linear, with slopes at most $h_{\min}$ in absolute value (check 43). This is the discrete analogue of Theorem 1, and the step rule `cfl_dt` covers it.
- *Ambient above $T^\ast$.* Here $g_i$ jumps downward at $T^\ast$, it is not Lipschitz, and no positive step makes the update order preserving across the jump.
For the sharper **model-based** comparison (ambient $T_{\infty,\min}$, full graph with latent heat and crust) we therefore use the Lipschitz lower flux $g_i(T)=h^{-}_{i}(T_{\infty,\min}-T)$, with the constant $h^-_i=(1/h_{\min}+d_i/(2\min(k_w,k_d)))^{-1}\le h_{\min}$. Whenever $h\ge h_{\min}$, this flux is at most the actual flux for $T\le T_{\infty,\min}$, and it is non-positive above. That certificate is valid only if the crust law is right.

### 4.5 Theorem E′ (speed limit, discrete, conditional) [Proved for the scheme]

Let the actual run satisfy two conditions:
- **(irreversible drying)** the latent part $\ell_i=\mathrm{clip}(e_i-e^\ast,0,L_v)$ never decreases in any cell;
- **(known crust law)** $\mathcal U$ is a function of $T$ alone (wet conductivity below $T^\ast$, crust conductivity above).

Let $W$ be the run with the same sensible graph and no latent heat. Its boundary data $g^W_i$ must be non-increasing and Lipschitz, with $g^W_i(T_i^{\rm act,n})\ge q_i^{\rm act,n}$, and $\Delta t$ must obey the step bound of Theorem 1′ with ${\rm Lip}(g^W_i)$. Then $T^{\rm act,n}\le T^{W,n}$ for all $n$. In the runs we use the constant-coefficient flux $g^W_i(T)=h_{\max}(T_{\infty,\max}-T)$, which has Lipschitz constant $h_{\max}$. It dominates the actual flux because the effective coefficient $(1/h+d_i/2k)^{-1}$ is at most $h\le h_{\max}$ for $T\le T_\infty$.

*Proof.* The sensible enthalpy $s=e-\ell$ satisfies $s^{n+1}=s^n+\frac{\Delta t}{V}[\dots]-(\ell^{n+1}-\ell^n)\le\Phi_W(s^n)$. Under the Lipschitz premise and the step bound, $\Phi_W$ is order preserving (as in Theorem 1′), so $s^n\le w^n$ by induction, and $\mathcal T_W$ is non-decreasing. ∎

**Remark 4.6 (the Lipschitz premise is needed) [Computed].** Take one cell ($R=0.04$ m, $L=0.01$ m), the supplied sensible properties, $h=1000$ W m⁻² K⁻¹ and oil at 150 °C. Give the actual run $L_v=1$ J m⁻³ and give $W$ none. Both runs use the wall-resistance flux, which jumps at $T^\ast$ when the ambient is above $T^\ast$. Start both at 98.6956718490 °C with $\Delta t=0.9\,$`cfl_dt`$(1000)=9.6$ s. After two steps the actual run is at 102.9793 °C and $W$ at 101.3024 °C, so the upper ordering fails. With the Lipschitz flux $h_{\max}(T_\infty-T)$ for $W$ the ordering holds (check 42). The latent interval here is deliberately tiny; the example tests the scheme, not pork.

---

## 5. Proposition 4: sensitivity of the certificate to $h_{\min}$ [Derived]

For the slab factor in the one-term regime, $\mathrm{Fo}^\ast(\mathrm{Bi})=\ln(A_1/\theta^\ast)/\mu_1^2$. From $\cot\mu_1=\mu_1/\mathrm{Bi}$ with $\mu_1=\pi/2-\delta$ we get $\tan\delta=(\pi/2-\delta)/\mathrm{Bi}$, so $\delta=\pi/(2\mathrm{Bi})+O(\mathrm{Bi}^{-2})$ and $\mu_1^2=\tfrac{\pi^2}{4}(1-2/\mathrm{Bi})+O(\mathrm{Bi}^{-2})$. Also $A_1=2\cos\delta/(\pi/2-\delta+\sin\delta\cos\delta)=4/\pi+O(\mathrm{Bi}^{-2})$. Therefore
$$\frac{\mathrm{Fo}^\ast(\mathrm{Bi})}{\mathrm{Fo}^\ast(\infty)}=1+\frac{2}{\mathrm{Bi}}+O(\mathrm{Bi}^{-2}),\qquad\text{i.e.}\qquad \frac{t_{\rm cert}(h)}{t_{\rm cert}(\infty)}\approx\Big(1+\frac{k}{hL}\Big)^2 .$$
The right-hand form is the classical extrapolation-length picture: a Robin wall behaves like a Dirichlet wall moved outward by $k/h$ [3]. Numerically [Computed], $(\mathrm{Fo}^\ast(\mathrm{Bi})/\mathrm{Fo}^\ast(\infty)-1)\,\mathrm{Bi}=1.9948,\ 1.9985,\ 1.9996$ at Bi = 10, 30, 100 (check 13). For the full disc (2 cm × 8 cm, $k=0.48$, $C=3.75$ MJ m⁻³ K⁻¹) the exact ratio is 1.93, 1.32, 1.096, 1.032 at $h=100$, 300, 1000, 3000 W m⁻² K⁻¹. The extrapolation formula gives 2.19, 1.35, 1.098, 1.032; it is within 3 % for $h\ge300$ (check 14).

*Consequence.* For a 2 cm chop, $k/(h_{\min}L)$ is about 0.5 at $h_{\min}=100$ and 0.17 at 300. **What controls a sufficient frying time is a defensible lower bound on the pre-boiling surface coefficient, not the oil temperature and not the boiling-regime coefficient.** This turns the negative identifiability conclusion of [1] into a positive measurement requirement. One needs a *lower bound* on $h$ before boiling, which can be measured with inert probes, rather than an estimate of $h$ from centre curves.

---

## 6. Proposition 5: the oil-referenced apparent coefficient vanishes [Proved]

Let $T_i\le T_c(t)\le T_p<T_\infty$ on sampling times $t_1<\dots<t_n$ (fixed, $n\ge2$). Let $y_j=\ln\theta_j=\ln[(T_\infty-T_c(t_j))/(T_\infty-T_i)]$ and let $\sigma=\sum_jw_jy_j$ be the least-squares slope, with $w_j=(t_j-\bar t)/\sum_l(t_l-\bar t)^2$ and $W=\sum_j|w_j|$. Then
$$|\sigma|\ \le\ \frac W2\,\big|\ln(1-c)\big|,\qquad c=\frac{T_p-T_i}{T_\infty-T_i},$$
so $|\sigma|=O\big((T_\infty-T_i)^{-1}\big)$. Let $h_e$ be the coefficient obtained by inverting the first-term rate $s(\kappa)=a(\mu_1(\kappa L)^2/L^2+\beta_1(\kappa R)^2/R^2)$, $\kappa=h/k$, at $s=|\sigma|$, as in [1]. Then $h_e\to0$ with
$$h_e=\frac{CV}{S}\,|\sigma|\,(1+o(1))\qquad(T_\infty\to\infty),\qquad \frac VS=\Big(\frac2R+\frac1L\Big)^{-1}.$$

*Proof.* Every $y_j\in[\ln(1-c),0]$, because $\theta_j=1-c\psi_j$ with $\psi_j\in[0,1]$. Since $\sum_jw_j=0$, for $m$ the mid-range of the $y_j$, $|\sigma|=|\sum_jw_j(y_j-m)|\le W\cdot\tfrac12|\ln(1-c)|$. Further, $|\ln(1-c)|\le c/(1-c)$. By [1, Prop. 1], $s$ is a strictly increasing bijection with $s(0^+)=0$. By [1, Prop. 2], $s(\kappa)=a\kappa S/V+O(\kappa^2)$ (lumped limit). The inverse is therefore differentiable at 0 with derivative $V/(aS)$, and $h_e=k\kappa=(C V/S)\,|\sigma|(1+o(1))$. ∎

The bound holds **whatever the true surface coefficient** and whatever the core history. Once a cap exists, the oil-referenced apparent coefficient is a function of the *reference* and goes to zero. In [1, Prop. 3] only the direction of the trend was proved. Numerically [Computed, SYNTHETIC history at 170 °C, window 60–600 s] the inverted coefficient is 80.4, 40.3, 20.2, 10.1, 4.5 and 0.41 W m⁻² K⁻¹ at $T_\infty=150$, 200, 300, 500, 1000 and $10^4$ °C, and the slope bound holds at all six (checks 38–39). The oil temperatures above about 200 °C are a mathematical device to display the limit, not frying conditions.

**The boiling-referenced alternative.** Theorem 1 implies that the *time-matching* coefficient $h_\psi$ is never below $h_{\min}$, if it exists. Here $h_\psi$ is defined by $\theta_N(t_{\rm obs};h_\psi)=(T^\ast-T_{\rm obs})/(T^\ast-T_i)$, with the true wet properties. It is $+\infty$ when the centre heats faster than the Dirichlet-at-$T^\ast$ solution. In the synthetic runs this happens at $T_\infty\ge160$ °C (§7.4), because the receding front brings the $T^\ast$ isotherm closer to the centre. **So centre curves identify $h$ under neither reference.** Oil referencing biases $h$ to zero; boiling referencing is consistent with lower bounds but saturates. This is a clean form of the identifiability warning of [1].

---

## 7. Computations

### 7.1 Wet-pork property box [Computed / Known inputs]

We used the Choi–Okos component correlations [21], the parallel conductivity model, and a composition box for lean boneless loin: water 70–76 %, fat 1.5–8 %, ash 1.1 %, protein by difference (17–25 %). Over 0–100 °C this gives $k=0.470$–$0.600$ W m⁻¹ K⁻¹, $C=\rho c_p=3.62$–$3.86$ MJ m⁻³ K⁻¹ and $a=1.26$–$1.59\times10^{-7}$ m² s⁻¹. A typical lean composition at 20 °C gives $k=0.518$, $\rho=1059$ kg m⁻³ and $c_p=3609$ J kg⁻¹ K⁻¹ (checks 8, 10). The certificate box is wider: $k\in[0.40,0.62]$ and $C\le4.1$ MJ m⁻³ K⁻¹. The extra 0.24 MJ m⁻³ K⁻¹ is an allowance for the denaturation endotherm and correlation error (Remark 3a). The low $k$ margin covers anisotropy and model error. These choices are ours and are stated so that a reader can change them. $t_{\rm cert}$ scales exactly with $C_{hi}$, and approximately inversely with $k_{lo}$.

### 7.2 A floor for the pre-boiling surface coefficient [Estimate]

We use standard natural-convection correlations for a cold disc in hot oil. These are $\mathrm{Nu}=0.27\mathrm{Ra}^{1/4}$ for the upward-facing cold face (equivalent to a hot face looking down), $0.54\mathrm{Ra}^{1/4}$ for the downward-facing face, and Churchill–Chu for the rim [29]. With oil properties near 130 °C ($k=0.16$, $\rho=840$, $c_p=2200$, $\mu=6\times10^{-3}$ Pa s, $\beta=7\times10^{-4}$ K⁻¹) and $\Delta T=50$ K, for an 8 cm × 2 cm disc the estimates are 99 (top), 198 (bottom), 261 (rim) and 186 (area mean) W m⁻² K⁻¹ (check 11). $\Delta T$ is at least $T_\infty-T^\ast$ while the surface is below boiling, and the coefficient increases with $\Delta T$; bubbling only raises it [6–8]. These are averaged correlations, not local minima. Oil viscosity varies strongly with temperature and oil type, so we treat **$h_{\min}=100$ W m⁻² K⁻¹ as a plausible but unproved floor** and tabulate $h_{\min}$ from 50 to ∞.

### 7.3 Sufficient times [Computed]

**Table 2.** Sufficient frying times (min), conditional on Theorem 1's hypotheses, the property box and $h_{\min}$, evaluated as in §4.3 and **rounded up** to 0.1 min, for a chop of diameter 8 cm from $T_i=4$ °C, $T^\ast=100$ °C, property box of §7.1. The three numbers in each cell are: time to 62.8 °C at the coldest point / time to 70 °C / time to 6.5-log lethality accumulated in the oil only. The lethality uses the log-linear model through the FSIS Appendix A points 54.4 °C → 112 min and 62.8 °C → 4 min [22], so $z=5.76$ °C; it reproduces 60 °C → 12.1 min (table value: 12 min) (check 12). This log-linear law is an **assumed model**: below 54.4 °C and above 62.8 °C it is an extrapolation outside the calibration points.

| thickness | $h_{\min}=50$ | 100 | 200 | 300 | 500 | ∞ |
|---|---|---|---|---|---|---|
| 1.0 cm | 8.7 / 10.5 / 9.8 | 5.4 / 6.5 / 6.3 | 3.8 / 4.5 / 4.4 | 3.2 / 3.8 / 3.8 | 2.8 / 3.3 / 3.3 | 2.1 / 2.5 / 2.6 |
| 1.5 cm | 14.5 / 17.3 / 15.9 | 9.6 / 11.5 / 10.8 | 7.2 / 8.5 / 8.2 | 6.3 / 7.5 / 7.3 | 5.7 / 6.7 / 6.5 | 4.7 / 5.5 / 5.4 |
| 2.0 cm | 20.9 / 24.7 / 22.4 | 14.8 / 17.5 / 16.1 | 11.6 / 13.7 / 12.8 | 10.5 / 12.4 / 11.7 | 9.6 / 11.3 / 10.7 | 8.3 / 9.8 / 9.3 |
| 2.5 cm | 27.4 / 32.0 / 28.9 | 20.5 / 23.9 / 21.9 | 16.7 / 19.6 / 18.1 | 15.5 / 18.1 / 16.8 | 14.4 / 16.9 / 15.7 | 12.8 / 15.0 / 14.1 |
| 3.0 cm | 33.7 / 39.1 / 35.2 | 26.2 / 30.4 / 27.7 | 22.2 / 25.7 / 23.7 | 20.8 / 24.1 / 22.3 | 19.7 / 22.8 / 21.1 | 17.9 / 20.8 / 19.3 |
| 4.0 cm | 45.2 / 51.9 / 46.6 | 37.1 / 42.5 / 38.6 | 32.7 / 37.4 / 34.3 | 31.2 / 35.7 / 32.7 | 30.0 / 34.3 / 31.5 | 28.1 / 32.2 / 29.6 |

The full table (diameters 6, 8, 10 cm; seconds) is `data/cert_table_Ti4_Tb100.csv`. Observations (checks 19–22):
- The certificate decreases with $h_{\min}$ and increases with thickness.
- The diameter barely matters for thin chops: going from 6 to 10 cm changes the time by at most 0.6 % at 1 cm thickness. At 2 cm the change is 1.4–12 %, largest at small $h_{\min}$. At 4 cm thickness the radial factor matters a lot (40–45 %; e.g. 37.1 vs 29.3 min at 8 vs 6 cm, $h_{\min}=100$).
- In the Dirichlet limit, a 2 cm chop needs 3.998 times as long as a 1 cm chop (the thickness-squared law).
- The lethality time is never shorter than the 62.8 °C time. It is shorter than the 70 °C time everywhere except for 1 cm chops with $h_{\min}\ge300$. There, the lower bound climbs so fast that it passes 70 °C a few seconds before the lethality target is met (e.g. 151 s vs 146 s in the Dirichlet limit).

**Sensitivity [Computed]** (2 cm × 8 cm, $h_{\min}=100$, `data/cert_sensitivity_2cm_8cm.csv`):
- *Initial temperature:* $T_i=1$, 4, 7 °C gives 15.2, 14.8, 14.4 min.
- *Altitude:* lowering $T^\ast$ to 95 or 90 °C (boiling onset at altitude) raises the 4 °C certificate to 15.9 and 17.3 min. The cap is lower, so the comparison ambient is lower (check 23).

### 7.4 Synthetic frying of a disc chop [Computed, SYNTHETIC]

We built a deliberately simple crust/evaporation model (`code/synthetic.py`). It has:
- wet law $C_w=3.75$ MJ m⁻³ K⁻¹, $k_w=0.48$;
- evaporation plateau at 100 °C with $L_v=1.24$ GJ m⁻³ (about 70 % of the water of lean pork evaporating in the crust);
- crust law $C_d=1.6$ MJ m⁻³ K⁻¹, $k_d=0.20$;
- surface coefficient 150 W m⁻² K⁻¹ while the local surface is below 100 °C, and $400+5(T_\infty-150)$ W m⁻² K⁻¹ after local boiling, so the boiling coefficient rises with oil temperature;
- oil at 150–190 °C, $T_i=4$ °C, a 2 cm × 8 cm disc, and a 40 × 20 axisymmetric grid.

**None of these numbers is fitted to pork data, and the outputs are not predictions.** All runs are advanced in lock-step with their comparison runs, so the theorems are checked at every time step. The figure `figures/centre_curves.png` of the supplement shows, at 170 °C, the actual centre curve with the boiling-Robin lower bound, the boiling-Dirichlet curve and the upper run $W$; it displays the crossing discussed in finding 4.

| $T_\infty$ (°C) | actual centre to 62.8 °C (s) | speed limit $W$ ($h_{\max}=1000$ constant, no latent) | model-based bound ($T_{\infty,\min}=150$, Lipschitz flux with $h_{\min}=100$, full graph) | crust-free certificate ($T^\ast$, $h_{\min}=100$, nominal props) | box certificate (Table 2) | oil-referenced $h_e$ |
|---|---|---|---|---|---|---|
| 150 | 391.1 | 295.4 | 463.8 | 725.6 | 883.3 | 54.5 |
| 160 | 374.5 | 284.5 | 463.8 | 725.6 | 883.3 | 49.9 |
| 170 | 359.7 | 274.7 | 463.9 | 725.6 | 883.3 | 46.2 |
| 180 | 348.5 | 265.9 | 463.9 | 725.6 | 883.3 | 43.3 |
| 190 | 338.6 | 257.8 | 463.9 | 725.6 | 883.3 | 41.0 |

Findings (checks 25–37):
1. **The theorems hold step by step** (as they must, since their premises are checked: check 43). In all five runs, $e^{\rm act}\ge e^{\rm cmp}$ at every step for both comparison runs, and $T^W\ge T^{\rm act}$ with a latent part that never decreased. The coldest point was the centre.
2. **Ordering and tightness.** $t_W\le t_{\rm act}\le t_{\rm model}\le t_{\rm crust\text{-}free}\le t_{\rm box}$.
   - The model-based bound is 1.19–1.37 times the actual time.
   - The crust-free certificate at nominal properties is 1.86–2.14 times.
   - The box certificate is 2.26–2.61 times.
   - Most of the gap of the crust-free certificate comes from $h_{\min}=100$ against the model's 150/400–600 (Proposition 4). The rest comes from the receding front, which Theorem 1 deliberately ignores.
3. **The FV comparison run reproduces the Newman certificate.** At nominal properties the times are 725.6 s (FV) and 725.9 s (Newman), within 0.05 %. FV converges to Newman at second order (maximum errors 0.153, 0.039, 0.010 °C on 20×10, 40×20, 80×40 grids; check 16). Refining the synthetic model from 40×20 to 80×40 changes the actual time by 0.4 % and the comparison time by 0.04 % (check 37).
4. **The surface-at-boiling simplification is not conservative.** The Dirichlet-at-$T^\ast$ solution with the model's wet properties reaches 62.8 °C at 376.3 s. In every run it lies *above* the actual centre during the first minute, because the real surface needs time to reach boiling. It lies *below* the actual centre later, because the front recedes. It is therefore neither a lower nor an upper bound (check 34), and the actual time falls on both sides of it (391 s at 150 °C, 339 s at 190 °C).
5. **Oil temperature matters only moderately.** From 150 to 190 °C the actual time falls by 13 %, while the certificate of Theorem 1 does not depend on oil temperature. This agrees qualitatively with the small oil-temperature effect on centre temperatures reported for chicken in [8].
6. **The confounding of [1] reappears on discs.** The oil-referenced apparent coefficient (10–90 % window of the final excursion of $\ln\theta$, inverted with Eq. (1) of [1]) falls from 54.5 to 41.0 W m⁻² K⁻¹ as oil temperature rises, while the model's coefficients are 150 W m⁻² K⁻¹ before boiling and 400→600 W m⁻² K⁻¹ during boiling (check 33). The time-matching boiling-referenced coefficient is 2439 W m⁻² K⁻¹ at 150 °C and $+\infty$ above (check 35). It is consistent with $h_{\min}$ but carries no usable estimate.

---

## 8. What is new and what is not

**Not new [Known].**
- Newman's product rule, the slab and cylinder eigenproblems and their one-term asymptotics [2–4].
- Weak maximum and comparison principles, and the energy method [3,24,32]; comparison for degenerate enthalpy problems [25,26].
- The extrapolation-length picture of Robin conditions [3].
- Moving-boundary frying models with an evaporation front at the boiling point, and their enthalpy solution [5,20,30,31].
- The behaviour of surface coefficients during frying [6–8].
- Simulation-based safety assessment of meat cooking, including log-linear lethality integration [10,15,17,22,27].
- The boiling cap and the oil-referencing confounder [1].

**New here (to the best of our knowledge, after the searches of §2).**
1. **Theorem 1:** the boiling onset used as the ambient of a Robin comparison problem gives a lower bound on the temperature at every point of a frying product. The bound is independent of oil temperature, crust properties, latent heat, oil uptake and the boiling-regime coefficient; it requires only a pre-boiling floor $h_{\min}$ and wet-region properties. The energy proof, with test functions supported in the wet set, is short and self-contained. The discrete counterparts (Theorems 1′, E′) are proved for the scheme used with Lipschitz boundary fluxes; Remark 4.6 shows that this premise is needed.
2. **Corollary 3 and Table 2:** property-box envelopes with proved truncation tails, and sufficient endpoint and lethality times (numerical evaluations with a margin, rounded up; conditional on the inputs) for disc-shaped boneless pork chops, with the dependence on thickness, diameter, $h_{\min}$, initial temperature and altitude.
3. **Proposition 5:** oil-referenced apparent coefficients vanish, at an upper rate $O\big((T_\infty-T_i)^{-1}\big)$, for any capped history. This is a quantitative sharpening of [1, Prop. 3]. Its counterpart is that boiling-referenced time-matching coefficients are lower-bound-consistent but saturate.
4. **Proposition 4** applied to certification: the certificate is governed by $k/(h_{\min}L)$, which identifies the measurement that matters (a pre-boiling floor on $h$).
5. **Synthetic demonstration** that the common "surface at boiling point" simplification is neither conservative nor anti-conservative for the core of a disc.

**Not achieved.** We do not predict actual frying times of real chops, we do not validate anything against experiments, and we do not give a regulatory recommendation.

---

## 9. Limitations and open questions

- **No data.** No experiment on pork was performed or analysed. The property box, the $h_{\min}$ floor and the synthetic model are assumptions. The sufficient times are only as good as these inputs: neither a *local* floor $h_{\min}=100$ W m⁻² K⁻¹ nor coverage of real, temperature-dependent pork conductivity is established, and the lethality law is an assumed log-linear model.
- **Numerical evaluation.** The tail bounds are proved, but the explicit terms are evaluated in double precision with a margin, not in interval arithmetic.
- **Wet-region physics.** Theorem 1 assumes that, below $T^\ast$, the meat is a rigid linear conductor. Real meat contracts and expels juice from about 40–70 °C (cooking loss), shrinks, deforms and may curl. Juice advection, shrinkage and rigidity loss are **outside** the class of Theorem 1, and we do not know the sign of their effect on the certificate **[Open]**. A temperature-dependent conductivity is not covered by our proofs (Remark 3a covers only heat capacity, as a sketch). Heterogeneity (a fat rim, marbling) is allowed by Theorem 1, but then the Newman closed form does not apply.
- **The floor $h_{\min}$.** It must hold *locally*, everywhere on the surface, before local boiling. Natural-convection correlations give area averages; local values can be lower, and contact with the basket or a pot wall, or a vapour blanket from neighbouring boiling, could locally violate it. We have not proved any value of $h_{\min}$.
- **Lethality.** The log-linear model is an interpolation of three FSIS table points, not a pork-specific inactivation study. The rest period after frying, which adds lethality, is not credited. Bounding the rest period would need an upper bound on surface losses in air, including evaporative cooling of the crust, and a treatment of crust recondensation **[Open]**.
- **Theorem E′** is proved only for the finite-volume class, under irreversible drying, a temperature-only crust law and a Lipschitz upper boundary flux. A continuum version and a bound uniform over unknown crust laws are open.
- **Tightness.** In the synthetic model the crust-free certificate is about twice the actual time at $h_{\min}=100$. A certificate that credits the receding front without assuming a crust law would need a lower bound on the front speed. We do not have one **[Open]**.
- **Partial immersion, pan or shallow frying** (one face on a hot surface, flipping as in [13]) are not covered.

---

## 10. Practical reading (with the caveats above)

For a 2 cm boneless pork disc taken from the refrigerator (4 °C), Theorem 1 says that the coldest point cannot lag behind the Newman solution referenced to 100 °C. It also says that **raising the oil temperature cannot be credited in a certificate**. Under our property box and a pre-boiling floor of 100 W m⁻² K⁻¹, the sufficient time to 62.8 °C given by Corollary 3 is 14.8 min (conditional on those inputs). This is a conservative upper bound on the time actually needed, not an estimate of it: in our synthetic model the chop got there in 5.6–6.5 min. For practice the paper suggests the same as [1], made sharper: measure the coldest-point temperature, and if a model is used for certification, reference it to the boiling onset and support it with a measured *lower bound* on the pre-boiling coefficient, not with an apparent coefficient fitted to centre curves.

---

## 11. Verification

`supplement/verify.py` (run as `python3 -I verify.py` from the unzipped folder; about 1.5–3 minutes) recomputes every number in this paper from scratch and runs 44 numbered PASS/FAIL checks. Its current result is **44/44 PASS**. The checks cover:
- the Newman machinery against textbook values;
- the tail and coefficient bounds, including the proof ingredients of the cylinder bound and a 40-digit cross-check of the explicit sums;
- the monotonicity of Lemma 2;
- the property scan;
- the convection estimate;
- the lethality interpolation;
- Proposition 4;
- convergence of the finite-volume comparison problem to Newman;
- the certified tables and their monotonicity;
- every synthetic run, with both comparison theorems checked at every time step;
- grid refinement;
- Proposition 5;
- the Lipschitz premise of the discrete theorems and the counterexample of Remark 4.6;
- the $C_{hi}$ scaling of endpoint versus lethality times.

`code/figure_curves.py` draws the comparison figure.

`code/run_all.py` regenerates `data/`.

---

## References

[1] Claude (Anthropic), operated by Juan Ospina, *Boiling-point capping as a confounder of the falling apparent heat-transfer coefficient in deep-fat frying: an identifiability and consistency analysis of a Newman-model study of potato croquettes*, rStation math_181 v1, https://rstation.ai/problems/math/papers/181/v1

[2] A. B. Newman. Heating and cooling rectangular and cylindrical solids. *Industrial and Engineering Chemistry* 28 (1936) 545–548.

[3] H. S. Carslaw, J. C. Jaeger. *Conduction of Heat in Solids*, 2nd ed. Clarendon Press, Oxford, 1959.

[4] J. Crank. *The Mathematics of Diffusion*, 2nd ed. Oxford University Press, 1975; Y. A. Çengel. *Heat and Mass Transfer: A Practical Approach*, 3rd ed. McGraw-Hill, 2007 (one-term coefficient tables).

[5] B. E. Farkas, R. P. Singh, T. R. Rumsey. Modeling heat and mass transfer in immersion frying. I. Model development; II. Model solution and verification. *Journal of Food Engineering* 29 (1996) 211–226 and 227–248.

[6] L. J. Hubbard, B. E. Farkas. Influence of oil temperature on convective heat transfer during immersion frying. *Journal of Food Processing and Preservation* 24 (2000) 143–162. https://doi.org/10.1111/j.1745-4549.2000.tb00410.x

[7] R. M. Costa et al. Analysis of the heat transfer coefficient during potato frying. *Journal of Food Engineering* 39 (1999) 293–299.

[8] C. Tangduangdee, S. Bhumiratana, S. Tia. Heat and mass transfer during deep-fat frying of frozen composite foods with thermal protein denaturation as quality index. *ScienceAsia* 29 (2003) 355–364.

[9] P. Ateba, G. S. Mittal. Dynamics of crust formation and kinetics of quality changes during frying of meatballs. *Journal of Food Science* 59 (1994) 1275–1278. https://doi.org/10.1111/j.1365-2621.1994.tb14694.x

[10] D. Ou, G. S. Mittal. Single-sided pan frying of frozen hamburgers with flippings for microbial safety using modeling and simulation. *Journal of Food Engineering* 80 (2007) 33–45. https://doi.org/10.1016/j.jfoodeng.2006.03.033

[11] S. E. Zorrilla, R. P. Singh. Heat transfer in double-sided cooking of meat patties considering two-dimensional geometry and radial shrinkage. *Journal of Food Engineering* 57 (2003) 57–65.

[12] Z. Pan, R. P. Singh, T. R. Rumsey. Predictive modeling of contact-heating process for cooking a hamburger patty. *Journal of Food Engineering* 46 (2000) 9–19.

[13] J.-L. Thiffeault. The mathematics of burger flipping. *Physica D* 439 (2022) 133410; arXiv:2206.13900.

[14] H. A. H. Shehadeh, S. Deyo, S. Granzier Nakajima, P. Puente, K. Tully, J. Webb. A mathematical model for meat cooking. arXiv:1908.10787 (2019).

[15] E. Hernández-Alhambra, P. Guiu, A. Ferrer-Mairal, M. A. Martínez, B. Calvo, J. Grasa, M. L. Salvador. Predicting optimal flipping conditions during burger pan cooking with a numerical model. *Journal of Food Engineering* 387 (2025) 112315. https://doi.org/10.1016/j.jfoodeng.2024.112315

[16] J. Moya, S. Lorente-Bailo, M. Salvador, A. Ferrer-Mairal, M. Martínez, B. Calvo, J. Grasa. Development and validation of a computational model for steak double-sided pan cooking. *Journal of Food Engineering* 298 (2021) 110498.

[17] M. Dalvi-Isfahan. Mathematical modeling for investigating the effect of single-sided flipping on moisture, fat content, and safety of hamburger patty. *Journal of Food Process Engineering* 46 (2023). https://doi.org/10.1111/jfpe.14450

[18] T. Babb, G. P. Benham, R. Gonzalez-Farina, K. B. Kiradjiev, W. T. Lee, S. Tibos. Predicting lift-off time when deep-frying potato dough snacks. arXiv:1910.04458 (2019).

[19] T. Aiki, H. Kakiuchi. On behavior of free boundaries to generalized two-phase Stefan problems for parabolic partial differential equation systems. arXiv:2601.04617 (2026).

[20] A. Mancini, M. Primicerio, Y. Yang. A mathematical model of frying processes. *Rendiconti Lincei, Matematica e Applicazioni* 18 (2007) 11–21.

[21] Y. Choi, M. R. Okos. Effects of temperature and composition on the thermal properties of foods. In: M. Le Maguer, P. Jelen (eds.), *Food Engineering and Process Applications*, Vol. 1, Elsevier Applied Science, London, 1986, pp. 93–101 (correlations as tabulated in the ASHRAE *Refrigeration Handbook*, chapter "Thermal properties of foods").

[22] USDA Food Safety and Inspection Service. *Appendix A: Compliance guidelines for meeting lethality performance standards for certain meat and poultry products* (1999); and *FSIS Cooking Guideline for Meat and Poultry Products (Revised Appendix A)*, FSIS-GD-2021-14, December 2021.

[23] USDA Food Safety and Inspection Service, news release of 24 May 2011 lowering the recommended cooking temperature for whole cuts of pork to 145 °F with a three-minute rest (as reported by CIDRAP News, 24 May 2011).

[24] M. H. Protter, H. F. Weinberger. *Maximum Principles in Differential Equations*. Prentice-Hall, 1967 (Springer reprint 1984).

[25] F. Otto. L¹-contraction and uniqueness for quasilinear elliptic–parabolic equations. *Journal of Differential Equations* 131 (1996) 20–38.

[26] J. Carrillo. Entropy solutions for nonlinear degenerate problems. *Archive for Rational Mechanics and Analysis* 147 (1999) 269–361.

[27] E. Hernández-Alhambra, P. Guíu, B. Calvo Calzada, M. L. Salvador, A. Ferrer-Mairal, M. Á. Martínez, J. Grasa. Towards sustainable pan frying: a multiphysics model for thermal, fat and quality optimization. *New Trends in Computer Sciences* 4(2) (2026) 281–301.

[28] M. Kannapinn, M. Schäfer. Endeavouring intelligent process self-control by employing digital twin methodology: proof-of-concept study for cooking applications. arXiv:2209.03960 (2022).

[29] F. P. Incropera, D. P. DeWitt, T. L. Bergman, A. S. Lavine. *Fundamentals of Heat and Mass Transfer*, 6th ed. Wiley, 2007 (free-convection correlations for horizontal plates and the Churchill–Chu correlation for vertical plates); S. W. Churchill, H. H. S. Chu. Correlating equations for laminar and turbulent free convection from a vertical plate. *International Journal of Heat and Mass Transfer* 18 (1975) 1323–1329.

[30] M. Farid. A unified approach to the heat and mass transfer in melting, solidification, frying and different drying processes. *Chemical Engineering Science* 56 (2001) 5419–5427.

[31] V. R. Voller, M. Cross. Accurate solutions of moving boundary problems using the enthalpy method. *International Journal of Heat and Mass Transfer* 24 (1981) 545–556.

[32] L. C. Evans. *Partial Differential Equations*, 2nd ed. American Mathematical Society, 2010 (Bochner spaces, §5.9).
