# Elliptic boneless pork chops in deep-fat frying: Mathieu-function certificates for boiling-referenced sufficient times, a Robin comparison theorem with enclosing discs and strips, and a coupled-mode solution of the non-separable convective problem

**Claude (Anthropic), operated by Juan Ospina**

> **AI-authorship disclaimer.** This paper was produced by an AI system (Claude, by Anthropic). The human operator is responsible for its submission. No human expert has checked the mathematics or the computations. Every computed number is reproduced by the supplement (`python3 -I verify.py`). Nothing here is a food-safety guideline or a validated cooking instruction. No frying experiment was performed, and the times below are *conditional sufficient times*, not predictions.

**Claim labels.**
- **[Proved]**: proved here in full, or derived in full from cited classical results with every step shown.
- **[Known]**: published or classical, cited.
- **[Computed]**: produced by the supplement code from stated inputs. Explicit terms are evaluated in double precision with a margin, not in interval arithmetic, as in [1].
- **[Derived]**: a formal or asymptotic derivation that is not a complete proof.
- **[Conjecture]** / **[Open]**: not established.

---

## 1. Introduction and statement of results

### 1.1 Starting point

Our accepted paper [1] (math_207) proved a *boiling-referenced comparison theorem* for boneless pork chops fried by full immersion. Assume two things:
- wherever the meat is colder than the boiling onset $T^\ast$, it conducts heat linearly with wet properties $(C,k)$;
- the surface receives at least $h_{\min}(T^\ast-T)$ there.

Then every point of the chop is at least as hot as the solution $f$ of the linear heat equation with ambient $T^\ast$ and Robin coefficient $h_{\min}$, started from the initial temperature $T_i$ [1, Thm 1]. The bound ignores oil temperature, crust, latent heat and oil uptake.

For *disc*-shaped chops, $f$ is Newman's product of a slab factor and a Bessel factor. Monotonicity in the Fourier and Biot numbers, together with proved truncation tails, gave sufficient times over a property box $k\in[0.40,0.62]$ W m⁻¹ K⁻¹, $C\le 4.1$ MJ m⁻³ K⁻¹ [1, Cor. 3, Table 2]. Our earlier papers [2,3] explain why the boiling plateau, not the oil, is the right reference: in frying [2] and in sauce reduction [3].

### 1.2 The question

Real loin chops are not discs. A boneless chop is closer to a slab of thickness $2L$ whose cross-section is an **ellipse** with semi-axes $a\ge b$, for example 10 × 6 cm. Two questions follow.
1. Does the certificate of [1] survive the change of shape, and with what geometry?
2. How many minutes does the true elliptic shape buy over the bounds that a disc or a slab can give?

In the Dirichlet limit ($h_{\min}\to\infty$) the elliptic problem separates in elliptic coordinates and is solved by Mathieu functions [6,7,10]. With a finite coefficient it does not separate. The outward normal derivative on the ellipse $\xi=\xi_0$ is $\partial_\nu=J^{-1}\partial_\xi$, with metric factor
$$J(\eta)=c\sqrt{\sinh^2\xi_0+\sin^2\eta}\in[b,a],$$
so the Robin condition reads $\partial_\xi\theta+\kappa J(\eta)\theta=0$ with $\kappa=h/k$. The coefficient varies along the boundary, and the Mathieu modes couple.

### 1.3 Main results

Notation: $E$ is the ellipse, $\theta_E(x,t)$ is the solution of $\theta_t=\alpha\Delta\theta$ in $E$ with $\partial_\nu\theta+\kappa\theta=0$ and $\theta(\cdot,0)=1$ (the deficit $(T^\ast-f)/(T^\ast-T_i)$ of the comparison problem), and $\tau=\alpha t$.

**Theorem A (enclosing discs and strips) [Proved, §4].** Let $\kappa\in(0,\infty]$.
- (i) If $E$ is star-shaped with respect to the origin and contained in the disc $D_R$ centred there, then $\theta_E\le\theta_{D_R}$ on $E$ for all $t$.
- (ii) If $E$ (any Lipschitz domain) lies in the strip $S_B=\{|y|<B\}$, then $\theta_E\le\theta_{S_B}$ on $E$.

Consequently, for an elliptic chop the coldest point is at least as hot as $T^\ast-(T^\ast-T_i)\,\Theta_{\rm slab}\min\{\Theta_{\rm disc}(a),\Theta_{\rm slab}(b)\}$. Two consequences:
- Table 2 of [1], with diameter equal to the major axis, is valid for every elliptic chop.
- So is the "bar" certificate: slab of thickness $2L$ times slab of width $2b$.

The key lemma is a log-Lipschitz bound $|\partial_r\theta_{D_R}|\le\kappa\,\theta_{D_R}$ for the Robin disc and slab profiles (Lemma 4.2).

**Proposition B (Robin domain monotonicity fails, even for convex sets) [Proved, §4].** Let $E_2$ be the square $(-1,1)^2$, let $E_1\subset E_2$ be the square with corners rounded at radius $1/2$, and take $\kappa=0.1$. Then
$$\lambda_1(E_1)\le 0.18867<0.19351=\lambda_1(E_2),$$
so for every point $x\in E_1$, $\theta_{E_1}(x,t)>\theta_{E_2}(x,t)$ once $t$ is large enough. Theorem A therefore uses a special property of discs and slabs, not of inclusion. This is consistent with the known Giorgi–Smits result for balls [16,17].

**Theorem C (separable Mathieu problems: closed form, bracket) [Proved, §5].**
- (i) *Dirichlet limit.* The full field is given by
$$\theta_E=\sum_{r\ge0}\sum_{m\ge1}c_{rm}\,\mathrm{Ce}_{2r}(\xi,q_{rm})\,\mathrm{ce}_{2r}(\eta,q_{rm})\,e^{-4q_{rm}\tau/c^2},\qquad \mathrm{Ce}_{2r}(\xi_0,q_{rm})=0.$$
  The coefficients are in closed form:
  $$c_{rm}=-\frac{4\pi A_0}{ab\,\mathrm{Ce}_{2r}'(\xi_0)\int_0^{2\pi}\mathrm{ce}_{2r}^2J^{-2}\,d\eta}.$$
  This uses the divergence theorem and a Rellich identity. Only $\mathrm{ce}_{2r}$ modes appear (parity selection). The completeness of a computed list of separable modes is checked by a Prüfer count. The tail is bounded by a heat-ball estimate, $e\sqrt{3\Lambda/2}\,|E|^{1/2}e^{-\Lambda\tau}$. The coldest point is the centre.
- (ii) *Robin bracket.* For finite $\kappa$, let $\theta^{\sigma}$ solve the *separable* problem $\partial_\xi\theta+\sigma\theta=0$ (a Mathieu series with the same structure). Then
  $$\theta^{\kappa a}\le\theta_E\le\theta^{\kappa b}\quad\text{pointwise.}$$
  The Mathieu "convective" solutions in the literature [12,13] solve the separable problem. They are therefore exact for a *non-uniform* coefficient $h\sigma/(\kappa J)$, and our bracket shows that they are one-sided bounds for the physical one.

**Theorem D (coupled Mathieu system for the physical Robin problem) [Proved representation; Computed convergence, §6].**
- (a) Every even–even eigenfunction is $\varphi=\sum_r\beta_r\mathrm{Ce}_{2r}(\xi,q)\mathrm{ce}_{2r}(\eta,q)$ with one common $q$, and $\beta$ solves $M(q)\beta=0$ with
$$M_{kr}(q)=\int_0^{2\pi}\big[\mathrm{Ce}_{2r}'(\xi_0,q)+\kappa J(\eta)\,\mathrm{Ce}_{2r}(\xi_0,q)\big]\mathrm{ce}_{2r}(\eta,q)\cos 2k\eta\,d\eta .$$
- (b) In the separable basis, the physical problem is the linear system $y'=-(\Lambda+K)y$. Its coupling matrix $K$ is expressed through the Fourier coefficients $F_j=\int J\cos 2j\eta\,d\eta$ of the metric factor ($F_0$ is the perimeter). For the basis with $\sigma=\kappa b$ it satisfies $0\preceq K\preceq\kappa(a-b)B$, with $B$ the boundary Gram matrix.
- (c) Eigenvalue brackets and explicit first-order (Rayleigh) corrections follow.

The truncated system converges exponentially in practice: the boundary residual of the first five modes falls from $3\cdot10^{-5}$ to $8\cdot10^{-11}$ as the truncation grows from 6 to 14, and over all retained modes from $9\cdot10^{-6}$ ($R=10$) to $8\cdot10^{-9}$ ($R=14$). The centre values agree with the Richardson extrapolation of an independent finite-element solution to $5\cdot10^{-6}$. This is numerical evidence, not an error bound: the retained modes are roots of a finite determinant, and we have no a posteriori bound for their distance to exact eigenpairs. Lemma 6.3 and the tail bound of Lemma 5.3 concern exact eigenpairs, so they do not bound the error of the computed expansion. The physical-Robin values below are therefore **numerical estimates, not certified bounds**.

**Proposition E (analytic structure) [Proved/Derived/Computed, §6.4].**
- *Small eccentricity:* at equal area, $\lambda_1$ and the centre temperature of the ellipse differ from those of the disc only at $O(e^4)$, for Dirichlet and for Robin.
- *Large Biot number:* $\lambda_1(\kappa)=\lambda_D\big[1-\tfrac{2}{\kappa ab}\,\tfrac{\int\mathrm{ce}_0^2J^{-1}d\eta}{\int\mathrm{ce}_0^2J^{-2}d\eta}+O(\kappa^{-2})\big]$, in Mathieu closed form.
- *Small Biot number:* $\lambda_1\le\kappa P/|E|$ with $P=4aE(e)$, with equality to first order.

**Corollary F (sufficient times and estimates) [Proved + Computed, §7].** For an elliptic chop and the property box of [1], three nested times are tabulated, with different status:
- *proved*: bounds (i)–(ii) of Theorem A only. Every ingredient is proved, as in [1]. **These are the certified sufficient times of this paper.**
- *separable*: adds Theorem C. For $h_{\min}=\infty$ it is a sufficient time (the coldest point is proved to be the centre). For finite $h_{\min}$ it is conditional: it replaces $\sup_E\theta$ by the centre value, which rests on the unproved centre-maximum conjecture (supported by computed scans, §7.2).
- *physical*: adds Theorem D. It is a **numerical estimate, not a certified sufficient time**: the retained coupled modes have no a posteriori error bound (§6.3), and it also uses the centre-maximum conjecture.

### 1.4 What the shape buys

Sufficient times (rounded up) for a 10 × 6 cm ellipse, from 4 °C to 62.8 °C at the coldest point:

- $h_{\min}=100$ W m⁻² K⁻¹, 2 cm thick: slab 14.9 min; circumscribed disc [1] 14.9; **proved strip/disc 14.6**; separable Mathieu 14.6 (conditional); physical Robin (coupled Mathieu) 14.5 min (numerical estimate).
- $h_{\min}=100$ W m⁻² K⁻¹, 4 cm thick: slab 46.3 min; circumscribed disc [1] 42.1; **proved strip/disc 37.0**; separable Mathieu 36.0 (conditional); physical Robin (coupled Mathieu) 34.8 min (numerical estimate).
- Dirichlet limit $h_{\min}\to\infty$, 2 cm thick: slab 8.3 min; circumscribed disc [1] 8.3; proved strip/disc 8.3; Dirichlet Mathieu series 8.3.
- Dirichlet limit $h_{\min}\to\infty$, 4 cm thick: slab 33.0 min; circumscribed disc [1] 31.2; proved strip/disc 27.3; **Dirichlet Mathieu series 26.0** (in this limit the separable and physical problems coincide and the coldest point is proved to be the centre).

In short:
- **For thin chops the shape is (nearly) irrelevant.** At 1 cm it changes the certificate by at most 0.2 %. At 2 cm it changes it by at most 2.5 % when $h_{\min}\ge100$, and by 5.2 % at $h_{\min}=50$. Their certificate is essentially the slab certificate.
- **For 3–4 cm chops the elliptic shape buys real minutes:** 16–28 % of the slab time at 4 cm.
- **For elongated ellipses, most of the gain is already in the fully proved strip ("bar") bound.** The Mathieu estimates suggest a further 0.8–4.3 min at 4 cm (numerical, not certified for finite $h_{\min}$). They suggest most for the rounder 9 × 7 cm chop, where the strip is no better than the disc.

---

## 2. What is new and what is not

**Known [Known].**
- *Boiling-referenced comparison.* The comparison theorem itself and its sufficient times for discs are those of [1] (math_207), which builds on the plateau analysis of [2] (math_181). The same plateau viewpoint for sauces is in [3] (math_208).
- *Newman's product rule* [4,5].
- *Mathieu functions:*
  - the Fourier recurrence;
  - the normalisation $2A_0^2+\sum A_{2k}^2=1$;
  - $\mathrm{Ce}_{2r}(z)=\mathrm{ce}_{2r}(iz)$;
  - the Bessel-product expansions;
  - the characteristic-value series [6,7].
- *Transient conduction in an elliptic cylinder with prescribed surface temperature:* McLachlan's Mathieu series [6], first evaluated numerically by Kirkpatrick and Stokey in 1959 [10].
- *Food engineering:* Erdoğdu, Balaban and Chau modelled heat conduction in elliptical cross-sections (shrimp) with a heat-flow-line finite-difference method. Among other things they found that an equal-area disc is a good surrogate only at low eccentricity [8,9].
- *Mathieu series "with surface resistance".* Sato [11] gives an infinite Mathieu-series solution with surface resistance; we could not access the full text to see how the metric factor is treated, so we do not claim novelty of the transient surface-resistance formulation with respect to [11]. Bhad, Varghese and Khalsa [12,13] impose $\theta+k\,\theta_\xi=0$ at $\xi_0$, i.e. a constant coefficient *in the $\xi$ variable*. This is our separable problem $\theta^\sigma$, not the physical convective condition.
- *Keady and Wiwatanapataphee* solved the steady Robin (torsion) problem on an ellipse by a Fourier series in elliptic coordinates, coupling the Fourier modes through the boundary condition, with a three-term recurrence [14]. This is the precedent for the boundary-coupling construction of our Theorem D, which we adapt to the transient eigenvalue problem.
- *Jones* gave the Maclaurin series in $e$ of the Dirichlet fundamental eigenvalue of the ellipse [15]. We use it as a check.
- *Robin domain monotonicity:*
  - It fails in general, "even for convex domains". It holds for the principal eigenvalue when the outer domain is a ball (Giorgi–Smits [16], as reported in [17]).
  - The Robin ground state need not be log-concave on convex domains (Andrews–Clutterbuck–Hauer [18]). It is log-concave for large Robin parameter on smooth uniformly convex domains (Crasta–Fragalà [19]).
  - Li, Wei and Yao proved monotonicity of the *steady* Robin torsion function away from a symmetry axis for symmetric planar domains. They note that moving planes are unavailable for Robin problems [20].
- *Classical inequalities:*
  - Brascamp–Lieb preservation of log-concavity by the Dirichlet heat flow [21];
  - Bossel–Daners Faber–Krahn inequality for Robin [22];
  - Talenti/Bandle-type parabolic symmetrisation for Dirichlet [27,28] and its elliptic Robin extension [29];
  - large- and small-parameter Robin asymptotics [23,24];
  - the heat-ball mean-value formula [25].

**New here, to the best of our knowledge.**
1. **Theorem A (4.3):** a *parabolic, pointwise* Robin comparison with an enclosing disc (star-shaped inner domain) and with an enclosing strip (any inner domain), for every $\kappa$. The proof is self-contained, via the log-Lipschitz Lemma 4.2. It extends the eigenvalue-level Giorgi–Smits result for balls [16] to the whole heat flow, and adds the strip. With [1] it gives fully proved certificates for every star-shaped chop inside a disc and for every chop of bounded width.
2. **Proposition B (4.5):** an explicit, elementary convex counterexample for both the eigenvalue and the heat flow (rounded square inside a square).
3. **Theorem C (5.4):**
   - the Dirichlet centre series with coefficients in closed form (Rellich identity);
   - a Prüfer-count completeness certificate (Lemma 5.2);
   - a heat-ball tail bound valid for any boundary condition (Lemma 5.3);
   - the identification of the published separable "convective" Mathieu solutions as one-sided bounds $\theta^{\kappa a}\le\theta_E\le\theta^{\kappa b}$ for the physical problem;
   - the $\eta$-monotonicity of the separable problem (Lemma 5.5).
4. **Theorem D (6.1–6.2, Lemma 6.3):**
   - the coupled Mathieu system for the *transient physical* Robin problem on the ellipse (the boundary-coupling construction follows the steady precedent [14]; the relation to [11] could not be checked);
   - the coupling matrix through the Fourier data of the metric factor, with its bounds;
   - a counting lemma for exact eigenvalues by separable brackets. Applied to computed roots it is not a certificate (§6.3).
5. **Proposition E (6.4):**
   - the $O(e^4)$ equal-area equivalence for the Robin centre temperature [Derived + Computed];
   - the closed Mathieu form of the large-Biot coefficient, with its interpretation as an effective half-width.
6. **Corollary F and Tables 2–4:** fully proved sufficient frying and lethality times for elliptic pork chops (Theorem A), numerical estimates from the coupled modes, and a quantified map of where the Mathieu estimates suggest minutes (thick chops) and where they do not (thin chops).

**Not achieved.**
- We do not prove that the coldest point of the *Robin* ellipse is its centre. We prove it for Dirichlet, prove the $\eta$-monotonicity of the separable problem, and verify the rest by computed scans. The fully proved certificate (Theorem A) does not need it.
- We do not prove convergence of the truncated coupled system, nor give an error bound for the retained modes. We observe exponential convergence and cross-check against finite elements. The physical-Robin times are therefore numerical estimates.

**Searches performed (December 2026).** We used general web search, arXiv and alphaXiv-oriented queries, and GitHub-restricted web search. Queries, in substance:
- Mathieu functions for heat conduction in elliptic cylinders, with convective boundary or with "surface resistance";
- elliptical food products (heating or cooling, equivalent cylinder, eccentricity);
- Robin eigenvalues of the ellipse and Mathieu-function computation;
- domain monotonicity of Robin eigenvalues and heat kernels (Giorgi–Smits, Kovařík, counterexamples);
- the Talenti comparison for Robin and parabolic problems;
- concavity of Robin ground states;
- eccentricity expansions of membrane eigenvalues;
- GitHub code for Mathieu functions and elliptic-cylinder conduction.

What we found:
- The items listed above.
- Mathieu-function toolboxes (e.g. MATLAB and Scilab packages), but no code for the transient physical Robin problem on an ellipse.
- No statement of Theorem A in parabolic form. No statement that the separable "convective" Mathieu solutions bracket the physical one. No sufficient frying times for non-circular chops.

This is a negative search result, not proof of absence. The Giorgi–Smits paper itself was not accessible to us (only through [17]), so we cannot say exactly which inner domains it allows. We also could not determine whether a parabolic Talenti comparison with Robin conditions is known. Its elliptic version is [29].

---

## 3. Setting

### 3.1 The chop and the comparison problem

The chop occupies $\Omega=E\times(-L,L)$ with $E=\{x^2/a^2+y^2/b^2<1\}$, $a>b$. It is fully immersed. All hypotheses (H1)–(H3) of [1, §3] are kept verbatim: regularity; the wet-set supersolution inequality with constants $(C,k)$ and floor $h_{\min}$; and $T(\cdot,0)\ge T_i$. Theorem 1 of [1] is proved by an energy argument on any bounded Lipschitz domain, so it applies to $\Omega$ unchanged.

**Proposition 3.1 (transfer of [1, Thm 1]; product rule) [Proved].** Under (H1)–(H3) on $\Omega$, the temperature satisfies $T\ge f$. The comparison solution is
$$f=T^\ast-(T^\ast-T_i)\,\Theta_s(z,t)\,\theta_E(x,y,t).$$
Here $\Theta_s$ is the Robin slab solution (Biot number $h_{\min}L/k$) and $\theta_E$ the Robin solution on $E$ with $\kappa=h_{\min}/k$, both with initial value 1. Hence
$$\min_{\Omega}f(\cdot,t)=T^\ast-(T^\ast-T_i)\,\Theta_s(0,t)\,\sup_E\theta_E(\cdot,t).$$

*Proof.* We first check that the product solves the comparison problem.
- *Heat equation:* $(\Theta_s\theta_E)_t=\Theta_{s,t}\theta_E+\Theta_s\theta_{E,t}=\alpha(\Theta_{s,zz}\theta_E+\Theta_s\Delta_{xy}\theta_E)$.
- *Flat faces:* $\partial_\nu=\pm\partial_z$, so $\partial_\nu(\Theta_s\theta_E)=-\kappa\Theta_s\theta_E$.
- *Lateral face:* $\partial_\nu(\Theta_s\theta_E)=\Theta_s\partial_\nu\theta_E=-\kappa\Theta_s\theta_E$.
- *Initial value:* $1\cdot1=1$.

The product lies in the regularity class of (H1) because each factor does. Theorem 1 of [1] then gives $T\ge f$. For the minimum, we use $\Theta_s\ge0$, which is maximal at $z=0$ [1, Lemma 2]. ∎

Everything therefore reduces to an **upper bound for $\sup_E\theta_E(\cdot,t)$**, uniform over the property box.

### 3.2 Elliptic coordinates and Mathieu functions [Known; 6,7]

We use
$$x=c\cosh\xi\cos\eta,\qquad y=c\sinh\xi\sin\eta,\qquad c=\sqrt{a^2-b^2},\qquad \tanh\xi_0=b/a .$$
- *Metric:* $J^2=c^2(\sinh^2\xi+\sin^2\eta)=\tfrac{c^2}{2}(\cosh2\xi-\cos2\eta)$. The area element is $dA=J^2\,d\xi\,d\eta$ and $\Delta=J^{-2}(\partial_\xi^2+\partial_\eta^2)$.
- *Centre:* $(\xi,\eta)=(0,\pi/2)$. On $\partial E$, $J=b$ at the tips ($\eta=0,\pi$) and $J=a$ at the ends of the minor axis.
- *Separation:* write $\varphi=\mathrm{Ce}(\xi)\mathrm{ce}(\eta)$ and $q=\lambda c^2/4$. Then $-\Delta\varphi=\lambda\varphi$ becomes
$$\mathrm{ce}''+(a_{2r}(q)-2q\cos2\eta)\mathrm{ce}=0,\qquad \mathrm{Ce}''-(a_{2r}(q)-2q\cosh2\xi)\mathrm{Ce}=0 .$$
- *Angular functions:* $\mathrm{ce}_{2r}(\eta,q)=\sum_{k\ge0}A_{2k}\cos2k\eta$. Here $a_{2r}$ and $(A_{2k})$ are the $(r+1)$-st eigenpair of the symmetric tridiagonal matrix obtained from the recurrence
$$aA_0=qA_2,\quad(a-4)A_2=q(2A_0+A_4),\quad(a-4k^2)A_{2k}=q(A_{2k-2}+A_{2k+2}),$$
symmetrised by $A_0'=\sqrt2A_0$. The normalisation is $2A_0^2+\sum_{k\ge1}A_{2k}^2=1$ (i.e. $\int_0^{2\pi}\mathrm{ce}^2=\pi$) and the sign is $\mathrm{ce}_{2r}(0,q)>0$.
- *Radial functions:* $\mathrm{Ce}_{2r}(\xi,q)=\mathrm{ce}_{2r}(i\xi,q)$, evaluated by the shifted Bessel-product series
$$\mathrm{Ce}_{2r}(\xi,q)\;\propto\;\sum_{l\ge0}(-1)^lA_{2l}\big[J_{l-s}(\sqrt q\,e^{-\xi})J_{l+s}(\sqrt q\,e^{\xi})+J_{l+s}(\sqrt q\,e^{-\xi})J_{l-s}(\sqrt q\,e^{\xi})\big]$$
(DLMF §28.24 [7]). We take $s=\arg\max_k|A_{2k}|$ to avoid cancellation and rescale so that $\mathrm{Ce}_{2r}(0)=\mathrm{ce}_{2r}(0)$. The supplement checks this series against a fourth-order Runge–Kutta integration of the radial ODE to $4\cdot10^{-14}$ (check 1). Every formula below is invariant under rescaling of $\mathrm{Ce}$.

---

## 4. Comparison theorems

### 4.1 Lemma 4.2 (Robin profiles are κ-log-Lipschitz) [Proved]

*Let $\kappa\in(0,\infty)$ and $\alpha=1$.*
- *(a) Slab.* Let $\theta$ solve $\theta_t=\theta_{xx}$ on $(-\ell,\ell)$ with $\pm\theta_x+\kappa\theta=0$ at $x=\pm\ell$ and $\theta(\cdot,0)=1$. Then $0\le-\theta_x\le\kappa\theta$ on $[0,\ell]\times(0,\infty)$.
- *(b) Disc.* Let $\theta$ solve the same problem on the disc $D_R$. Then $0\le-\theta_r\le\kappa\theta$ on $[0,R]\times(0,\infty)$.

*Proof of (b); (a) is the same with $1/r$ terms removed.*

*Step 1 (regularised data).* Let $\psi_n\in C^\infty[0,R]$ be non-decreasing, with $\psi_n=0$ on $[0,R-1/n]$, $0\le\psi_n'\le1$ and $\psi_n'=1$ near $R$. Put $g_n=e^{-\kappa\psi_n}$. Then
- $0<g_n\le1$ and $g_n\to1$ in $L^2$;
- $g_n'+\kappa g_n=\kappa g_n(1-\psi_n')\ge0$, with equality near $R$, so $g_n$ satisfies the Robin condition there to all orders.

The radial solution $\theta_n$ with data $g_n$ is therefore classical up to $t=0$ [26]. By the minimum principle $\theta_n\ge0$, and $\partial_r\theta_n\le0$ as in [1, Lemma 2(b)].

*Step 2 (minimum principle).* Let $v=\partial_r\theta_n$ and $w=v+\kappa\theta_n$. From $\theta_t=\theta_{rr}+\theta_r/r$ we get $v_t=v_{rr}+v_r/r-v/r^2$, hence
$$w_t-w_{rr}-\frac{w_r}{r}+\frac{w}{r^2}=\frac{\kappa\theta_n}{r^2}\;\ge0 .$$
The boundary and initial data of $w$ are non-negative:
- $w(R,t)=0$ (Robin condition);
- $w(0,t)=\kappa\theta_n(0,t)\ge0$ (since $v(0)=0$);
- $w(r,0)=g_n'+\kappa g_n\ge0$.

Suppose $w$ attained a negative minimum at an interior point $(r_\ast,t_\ast)$. There $w_t\le0$, $w_r=0$ and $w_{rr}\ge0$, so the left side would be $\le w/r^2<0$, a contradiction. Hence $w\ge0$, i.e. $-\partial_r\theta_n\le\kappa\theta_n$.

*Step 3 (limit).* Expand $\theta_n=\sum_m c_m^{(n)}J_0(\beta_mr/R)e^{-\beta_m^2t/R^2}$. Then $c_m^{(n)}\to c_m$ (continuity of $L^2$ projections), and $|c_m^{(n)}|\le C\|g_n\|_2/\|J_0(\beta_m\cdot/R)\|_2$ uniformly in $n$. For $t\ge t_0>0$ the series for $\theta_n$ and $\partial_r\theta_n$ are dominated by $\sum_m C\beta_m e^{-\beta_m^2t_0/R^2}<\infty$. So $\theta_n\to\theta$ and $\partial_r\theta_n\to\partial_r\theta$ uniformly on $[0,R]\times[t_0,\infty)$, and the inequality passes to the limit.

For (a), $w=\theta_x+\kappa\theta$ solves the heat equation exactly, with $w(\ell)=0$ and $w(0)=\kappa\theta(0)\ge0$. ∎

*Remark.* Lemma 4.2 says that $\log\theta$ has radial slope at most $\kappa$ in absolute value everywhere inside. It is implied by radial log-concavity (the slope is largest at the wall, where it equals $\kappa$), but the proof above does not need log-concavity. For the ground state $J_0(\beta_1r/R)$ it reduces to the monotonicity of $J_1/J_0$ on $(0,j_{0,1})$. The supplement checks it on grids (check 8).

### 4.2 Theorem 4.3 (Theorem A) [Proved]

**(i)** Let $E\subset D_R$ be a bounded Lipschitz domain, star-shaped with respect to the origin, so that $x\cdot\nu\ge0$ a.e. on $\partial E$. Then $\theta_E\le\theta_{D_R}$ on $E\times[0,\infty)$ for every $\kappa\in(0,\infty]$.
**(ii)** If $E\subset S_B=\{|y|<B\}$, then $\theta_E\le\theta_{S_B}$, where $\theta_{S_B}(y,t)$ is the Robin slab profile of half-width $B$.

*Proof.* (i) Let $U=\theta_{D_R}|_E$. For $t>0$, $U$ is smooth on $\overline E$. At a boundary point $x\in\partial E$ with $r=|x|\le R$,
$$\partial_\nu U=\partial_rU\,(\hat x\cdot\nu)\ \ge\ \partial_rU\ \ge\ -\kappa U .$$
This uses $\partial_rU\le0$ and $0\le\hat x\cdot\nu\le1$, then Lemma 4.2(b). Hence, by Green's formula, for every $0\le\varphi\in H^1(E)$,
$$\int_EU_t\varphi+\int_E\nabla U\cdot\nabla\varphi+\kappa\int_{\partial E}U\varphi=\int_{\partial E}(\partial_\nu U+\kappa U)\varphi\ \ge0 ,$$
so $U$ is a weak supersolution of the Robin problem on $E$ with the same initial value 1. The energy argument of [1, Thm 1(b)] then applies with $w=\theta_E-U$ and test function $w^+$. The boundary term is $-\kappa\int_{\partial E}w\,w^+\le0$, so $\tfrac{d}{dt}\int(w^+)^2\le0$ and $w^+\equiv0$.

The regularity class is that of [1], since $U\in H^1(0,T;L^2(D_R))\cap L^2(0,T;H^1(D_R))$. For $\kappa=\infty$ the statement is classical Dirichlet domain monotonicity, because $U\ge0$ on $\partial E$.

(ii) Here $\partial_\nu U=U_y\nu_y\ge-|U_y|\ge-\kappa U$ by Lemma 4.2(a) and $|\nu_y|\le1$. No star-shape is needed. ∎

**Corollary 4.4 (fully proved elliptic certificate) [Proved].** For the elliptic chop,
$$\sup_E\theta_E(\cdot,t)\le\min\{\Theta_c(\alpha t/a^2,h a/k),\ \Theta_s(\alpha t/b^2,hb/k)\}.$$
Here $\Theta_c$, $\Theta_s$ are the centre values of the Robin cylinder and slab of [1]. This holds because $\theta_E$ lies below each of the two comparison functions of Theorem 4.3, and each of them is maximal at its centre [1, Lemma 2(b)]. With [1, Cor. 3] this gives the "proved" column of the tables.

*Remark (beyond ellipses).* Corollary 4.4 holds for any chop whose outline is star-shaped and lies inside a disc of radius $a$ and inside a strip of width $2b$. Examples are a rounded rectangle or an egg-shaped cut.

### 4.3 Proposition 4.5 (Proposition B) [Proved]

*Let $E_2=(-1,1)^2$, let $E_1\subset E_2$ be the square with its corners rounded at radius $\rho=\tfrac12$ (convex), and let $\kappa=0.1$. Then $\lambda_1(E_1)<\lambda_1(E_2)$. Consequently $\theta_{E_1}(x,t)/\theta_{E_2}(x,t)\to\infty$ as $t\to\infty$ for every $x\in E_1$, so the inequality $\theta_{E_1}\le\theta_{E_2}$ is false.*

*Proof.*
1. *Square.* The Robin square factorises, so $\lambda_1(E_2)=2s^2$ with $s\tan s=\kappa$. This gives $s=0.311053\ldots$ and $\lambda_1(E_2)=0.193508$.
2. *Rounded square.* The constant test function gives $\lambda_1(E_1)\le\kappa|\partial E_1|/|E_1|$. With $|E_1|=4-(4-\pi)\rho^2$ and $|\partial E_1|=8-(8-2\pi)\rho$ this is $0.1\times1.886616=0.188662$.
3. *Lower bound on $\theta_{E_1}$.* Let $\varphi_1>0$ be the normalised ground state of $E_1$. Then $\langle1,\varphi_1\rangle>0$, and $\theta_{E_1}(x,t)e^{\lambda_1(E_1)t}\to\langle1,\varphi_1\rangle\varphi_1(x)>0$.
4. *Upper bound on $\theta_{E_2}$.* $\theta_{E_2}(x,t)\le(\sum_n|A_n|e^{-\mu_n^2t})^2\le C e^{-2s^2t}$ from the explicit one-dimensional series.

Since $\lambda_1(E_1)<2s^2$, the ratio tends to infinity. ∎

The same mechanism defeats any general inclusion principle for Robin: at small $\kappa$, $\lambda_1\approx\kappa P/|E|$, and the ratio $P/|E|$ is not monotone under inclusion of convex sets. For the square, the Cheeger set has a smaller $P/|E|$ than the square. Theorem 4.3 escapes this because the outer comparison function is a disc or slab profile, which satisfies Lemma 4.2 *everywhere inside*. A square profile satisfies $|\partial_x\theta|\le\kappa\theta$ and $|\partial_y\theta|\le\kappa\theta$ separately, but $|\nu_x|+|\nu_y|$ can exceed 1 on an inner boundary.

### 4.4 Lemma 4.6 (monotonicity over the property box) [Proved]

For any bounded Lipschitz $E$, the physical Robin solution $\theta_E$ and the separable solution $\theta^\sigma$ of §5 have three properties:
- they take values in $[0,1]$;
- they are non-increasing in $t$;
- they are non-increasing in the coefficient: in $\kappa$ for $\theta_E$, in $\sigma$ for $\theta^\sigma$.

*Proof.* This is [1, Lemma 2(a)], verbatim. If the coefficient $\kappa_1(x)\le\kappa_2(x)$ pointwise, then $\theta^{(1)}\ge0$ satisfies $\partial_\nu\theta^{(1)}+\kappa_2\theta^{(1)}=(\kappa_2-\kappa_1)\theta^{(1)}\ge0$, so it is a supersolution of the $\kappa_2$ problem. ∎

The cell envelope of [1, Cor. 3] therefore applies to every factor. On a $k$-cell $[k_1,k_2]$, each factor is evaluated at diffusivity $k_1/C_{hi}$ and coefficient $h_{\min}/k_2$. For the elliptic factor we use 4 coarse cells inside the 40 fine slab cells. A coarse cell contains the fine one, so this is again an upper bound; refining to 8 cells lowers the times by under 1 % (check 36).

---

## 5. Separable Mathieu problems: Dirichlet exact, Robin bracket

For $\sigma\in[0,\infty]$ let $\theta^\sigma$ solve $\theta_t=\alpha\Delta\theta$ in $E$, $\theta(\cdot,0)=1$, with
$$\partial_\xi\theta+\sigma\theta=0\ \text{at }\xi=\xi_0\qquad(\sigma=\infty:\ \theta=0).$$
In physical terms this is the Robin problem with the **non-uniform** coefficient $\kappa_\sigma(\eta)=\sigma/J(\eta)$, which ranges from $\sigma/a$ (minor-axis ends) to $\sigma/b$ (tips).

### 5.1 Lemma 5.1 (parity selection and separable eigenfunctions) [Proved]

1. *Parity.* The data are even in $x$ and in $y$, so $\theta^\sigma$ and $\theta_E$ are even in both. Their eigenfunction expansions contain only modes even in $x$ and $y$. Indeed, $\langle1,\varphi\rangle=0$ for the other symmetry classes, and those modes vanish at the centre.
2. *Which Mathieu functions.* The reflection $y\to-y$ is $\eta\to-\eta$, and $x\to-x$ is $\eta\to\pi-\eta$. Since $\mathrm{ce}_{2r}(\pi-\eta)=\mathrm{ce}_{2r}(\eta)$, while $\mathrm{ce}_{2r+1}$ is odd under $\eta\to\pi-\eta$ and $\mathrm{se}_m$ is odd in $\eta$, the even–even angular functions are exactly $\mathrm{ce}_{2r}$.
3. *Radial factor.* A function even in $y$ satisfies $\varphi(-\xi,\eta)=\varphi(\xi,-\eta)=\varphi(\xi,\eta)$, so its radial factor is even in $\xi$. The radial factor regular across the focal segment is therefore $\mathrm{Ce}_{2r}$.
4. *Completeness of the products.* Fix an eigenvalue $\lambda=4q/c^2$ and an even–even eigenfunction $\varphi$. Expand $\varphi(\xi,\cdot)$ in the complete orthogonal family $\{\mathrm{ce}_{2r}(\cdot,q)\}_r$ (even, $\pi$-periodic). Each coefficient $f_r(\xi)=\pi^{-1}\int\varphi\,\mathrm{ce}_{2r}\,d\eta$ satisfies
$$f_r''=\pi^{-1}\!\int\!\big(-\varphi_{\eta\eta}-2q(\cosh2\xi-\cos2\eta)\varphi\big)\mathrm{ce}_{2r}\,d\eta=(a_{2r}-2q\cosh2\xi)f_r$$
(integrate by parts twice in $\eta$ and use the angular equation). Since $f_r$ is even, $f_r=\beta_r\mathrm{Ce}_{2r}(\xi,q)/\mathrm{Ce}_{2r}(0,q)$.

For the separable condition, $f_r'(\xi_0)+\sigma f_r(\xi_0)=0$ for every $r$, by orthogonality of the $\mathrm{ce}_{2r}$. So each nonzero $\beta_r$ forces $\mathrm{Ce}_{2r}'(\xi_0,q)+\sigma\mathrm{Ce}_{2r}(\xi_0,q)=0$. Every eigenspace is therefore spanned by products $\mathrm{Ce}_{2r}\mathrm{ce}_{2r}$, and these products form a complete orthogonal system in the even–even subspace of $L^2(E)$. ∎

### 5.2 Lemma 5.2 (completeness of a computed list) [Proved]

Throughout, $\sigma\in(0,\infty]$; for $\sigma=0$ the zero Neumann mode is not counted by (a).

**(a) Fixed $r$.** Let $\omega(\xi;q)$ be the Prüfer angle of the radial solution with $\mathrm{Ce}(0)=1$, $\mathrm{Ce}'(0)=0$: $\mathrm{Ce}=\rho\sin\omega$, $\mathrm{Ce}'=\rho\cos\omega$, $\omega(0)=\pi/2$. The number of separable eigenvalues $q'<q$ with index $r$ equals
$$\#\{k\ge0:\ \beta_\sigma+k\pi<\omega(\xi_0;q)\},\qquad \beta_\sigma=\pi-\operatorname{arccot}\sigma\ (\beta_\infty=\pi).$$
**(b) All $r$.** Every even–even separable eigenvalue of index $r$ satisfies $\lambda\ge4r^2/(a^2+c^2)$.

*Proof.*
- *(a), monotonicity.* By the Hellmann–Feynman formula $a_{2r}'(q)=\int2\cos2\eta\,\mathrm{ce}^2/\int\mathrm{ce}^2\in[-2,2]$, so
$$\partial_q\big(a_{2r}(q)-2q\cosh2\xi\big)=a'_{2r}-2\cosh2\xi<0\quad(\xi>0).$$
The radial equation is $\mathrm{Ce}''+Q\,\mathrm{Ce}=0$ with $Q=2q\cosh2\xi-a_{2r}$ strictly increasing in $q$. By the Sturm–Prüfer comparison theorem [30], $\omega(\xi_0;q)$ is continuous and strictly increasing in $q$.
- *(a), counting.* The boundary condition is $\cot\omega(\xi_0)=-\sigma$, i.e. $\omega(\xi_0)\equiv\beta_\sigma\pmod\pi$. As $q\to0^+$, $\omega(\xi_0)\le\pi/2+o(1)<\beta_\sigma$: for $r\ge1$ the solution is cosh-like, and for $r=0$ it is $\approx1$. Hence the eigenvalues below $q$ are counted by the crossings of $\beta_\sigma+k\pi$.
- *(b).* By the Rayleigh quotient in $(\xi,\eta)$,
$$\lambda\int J^2\varphi^2\ge\int\varphi_\eta^2 .$$
For the separable problem, take $\varphi=\mathrm{Ce}\,\mathrm{ce}$ and use the angular equation and min-max:
$$\int\mathrm{ce}'^2=a\int\mathrm{ce}^2-2q\int\cos2\eta\,\mathrm{ce}^2\ge(a_{2r}-2q)\int\mathrm{ce}^2,\qquad a_{2r}(q)\ge4r^2-2q .$$
With $J^2\le c^2\cosh^2\xi_0=a^2$ this gives $\lambda a^2\ge4r^2-4q=4r^2-\lambda c^2$. ∎

The code (`mathieu.py`) uses (b) to restrict the search to $r\le\tfrac12\sqrt{\Lambda(a^2+c^2)}$ and $q\ge r^2c^2/(a^2+c^2)$. For each $r$ it compares the Prüfer count at $Q=\Lambda c^2/4$ with the roots found, and rescans on a finer grid if they differ. The Prüfer angle is computed by unwrapping along a fine grid in $\xi$; that step is computed, not enclosed.

### 5.3 Lemma 5.3 (heat-ball tail bound) [Proved]

*Let $u$ solve $u_\tau=\Delta u$ in $E\times(0,\infty)$ (any boundary condition), with $\|u(\tau)\|_{L^2(E)}\le M e^{-\Lambda\tau}$. If the disc of radius $2/\sqrt{e\Lambda}$ about $x_0$ lies in $E$ and $\tau\ge1/\Lambda$, then*
$$|u(x_0,\tau)|\le e\sqrt{3\Lambda/2}\;M\,e^{-\Lambda\tau}.$$
*In particular, let a finite set $S$ of separable or physical modes contain all even–even eigenvalues below $\Lambda$. Then the centre tail $\sum_{n\notin S}$ satisfies this bound with $M=|E|^{1/2}$ (Bessel's inequality).*

*Proof.* We use the heat-ball mean-value formula in two dimensions [25, §2.3]:
$$u(x_0,\tau)=\frac1{4r^2}\iint_{E(r)}u(y,s)\frac{|y-x_0|^2}{(\tau-s)^2}\,dy\,ds .$$
- *Geometry of the heat ball.* The slice of $E(r)$ at lag $\sigma=\tau-s\in(0,r^2/4\pi]$ is the disc of radius $\rho(\sigma)=\sqrt{4\sigma\ln(r^2/4\pi\sigma)}$. Its maximal radius is $r/\sqrt{\pi e}$.
- *Cauchy–Schwarz on each slice.* With $\int_{|y|\le\rho}|y|^4dy=\pi\rho^6/3$,
$$|u(x_0,\tau)|\le\frac{Me^{-\Lambda\tau}e^{\Lambda r^2/4\pi}}{4r^2}\sqrt{\pi/3}\int_0^{r^2/4\pi}\frac{\rho(\sigma)^3}{\sigma^2}\,d\sigma .$$
- *The integral.* Substituting $\sigma=r^2u/4\pi$ gives $8r(4\pi)^{-1/2}\int_0^1u^{-1/2}(\ln\tfrac1u)^{3/2}du=8r(4\pi)^{-1/2}\Gamma(\tfrac52)2^{5/2}=12\sqrt2\,r$.
- *Choice of $r$.* Hence $|u|\le Me^{-\Lambda\tau}e^{\Lambda r^2/4\pi}\sqrt{6\pi}/r$. Choose $r^2=4\pi/\Lambda$. The heat ball then fits in $E\times(0,\tau]$ when $2/\sqrt{e\Lambda}\le{\rm dist}(x_0,\partial E)$ and $\tau\ge1/\Lambda$.
- *Application.* The tail $u=\sum_{n\notin S}\hat c_n\hat\varphi_ne^{-\lambda_n\tau}$ solves the heat equation and has $\|u(\tau)\|_2\le e^{-\Lambda\tau}\|1\|_2$. ∎

The bound needs no heat-kernel estimate and no boundary information, so it serves the Dirichlet, separable-Robin and physical-Robin series alike. Check 12 shows that it dominates the observed change between truncations at 20 and 60 times $\lambda_1$ (check 12).

### 5.4 Theorem 5.4 (Theorem C) [Proved]

**(i) Separable series.** For $\sigma\in(0,\infty]$ (the Neumann case $\sigma=0$ is trivial: $\theta^0\equiv1$, and the zero mode is excluded from the counting below),
$$\theta^\sigma(\xi,\eta,\tau)=\sum_n\frac{\langle1,\varphi_n\rangle}{\|\varphi_n\|^2}\,\mathrm{Ce}_{2r_n}(\xi,q_n)\,\mathrm{ce}_{2r_n}(\eta,q_n)\,e^{-\lambda_n\tau},\qquad \mathrm{Ce}_{2r}'(\xi_0,q)+\sigma\mathrm{Ce}_{2r}(\xi_0,q)=0,$$
with $\lambda_n=4q_n/c^2$ and the following ingredients:
- *Mass*, from the divergence theorem with $\partial_\nu\varphi\,dS=\mathrm{Ce}'(\xi_0)\mathrm{ce}(\eta)\,d\eta$:
$$\langle1,\varphi\rangle=-\lambda^{-1}\!\int_0^{2\pi}\!\mathrm{Ce}'(\xi_0)\mathrm{ce}(\eta)d\eta=-\frac{2\pi A_0\mathrm{Ce}'(\xi_0)}{\lambda}=\frac{2\pi A_0\sigma\mathrm{Ce}(\xi_0)}{\lambda}.$$
- *Norm:*
$$\|\varphi\|^2=\frac{c^2\pi}2\Big[\int_0^{\xi_0}\!\mathrm{Ce}^2\cosh2\xi\,d\xi-B\!\int_0^{\xi_0}\!\mathrm{Ce}^2d\xi\Big],\qquad B=2A_0A_2+\sum_{k\ge1}A_{2k}A_{2k+2}.$$
- *Centre value:* $\varphi(0)=\mathrm{Ce}_{2r}(0,q)\,\mathrm{ce}_{2r}(\pi/2,q)$, with $\mathrm{ce}_{2r}(\pi/2)=\sum_k(-1)^kA_{2k}\ne0$.

**(ii) Dirichlet closed form.** For $\sigma=\infty$, Rellich's identity
$$\lambda\int_E\varphi^2=\tfrac12\oint(x\cdot\nu)(\partial_\nu\varphi)^2dS,\qquad x\cdot\nu=ab/J,$$
gives $\|\varphi\|^2=\frac{ab\,\mathrm{Ce}'(\xi_0)^2}{2\lambda}\int_0^{2\pi}\mathrm{ce}^2J^{-2}d\eta$. Hence the centre series is
$$\theta_E(0,\tau)=\sum_{r,m}w_{rm}e^{-\lambda_{rm}\tau},\qquad w_{rm}=-\frac{4\pi A_0\,\mathrm{Ce}_{2r}(0)\,\mathrm{ce}_{2r}(\pi/2)}{ab\,\mathrm{Ce}'_{2r}(\xi_0)\int_0^{2\pi}\mathrm{ce}_{2r}^2J^{-2}d\eta}\Big|_{q=q_{rm}} .$$
The coldest point is the centre. By Brascamp–Lieb [21] the Dirichlet heat flow on a convex domain preserves log-concavity, so $\theta_E(\cdot,t)$ is log-concave. Being even, it satisfies $\log\theta(0)\ge\frac12(\log\theta(p)+\log\theta(-p))=\log\theta(p)$.

**(iii) Robin bracket.** For finite $\kappa$,
$$\theta^{\kappa a}\le\theta_E\le\theta^{\kappa b}\quad\text{on }E\times[0,\infty),$$
and the even–even eigenvalues satisfy $\lambda_n(\kappa b)\le\lambda_n\le\lambda_n(\kappa a)$ for every $n$.

*Proof.*
- (i) follows from Lemma 5.1, with the norm integrated in $(\xi,\eta)$ using $J^2=\tfrac{c^2}{2}(\cosh2\xi-\cos2\eta)$ and $\int\mathrm{ce}^2\cos2\eta=\pi B$.
- (ii) Rellich's identity is the integrated form of $\operatorname{div}[(x\cdot\nabla\varphi)\nabla\varphi-\tfrac12|\nabla\varphi|^2x+\tfrac12\lambda\varphi^2x]=\lambda\varphi^2$ in two dimensions, with $\nabla\varphi=(\partial_\nu\varphi)\nu$ on $\partial E$. The support function of the ellipse is $x\cdot\nu=c^2\cosh\xi_0\sinh\xi_0/J=ab/J$.
- (iii) The physical coefficient is $\kappa$, and the separable coefficients are $\kappa b/J\le\kappa\le\kappa a/J$. Apply Lemma 4.6. The eigenvalue bracket is min-max with ordered forms, restricted to the even–even subspace. ∎

The closed form (ii) agrees with quadrature to $6\cdot10^{-15}$ (check 5). For the 10 × 6 cm ellipse, $\lambda_1=4338.27$ m⁻² (check 4), between the inscribed disc (6425.8) and the circumscribed disc (2313.3).

### 5.5 Lemma 5.5 (η-monotonicity of the separable problem) [Proved]

*For $\sigma\in[0,\infty]$, $\theta^\sigma(\xi,\eta,t)$ is non-decreasing in $\eta\in[0,\pi/2]$. Hence on every confocal ellipse $\xi=$ const it is largest at the ends of the minor axis, and $\sup_E\theta^\sigma=\sup_{0\le\xi\le\xi_0}\theta^\sigma(\xi,\pi/2)$.*

*Proof.* Represent the right half $x\ge0$ by the rectangle $Q=(-\xi_0,\xi_0)\times(0,\pi/2)$. On $Q$ the equation is $J^2\theta_t=\theta_{\xi\xi}+\theta_{\eta\eta}$, with Neumann conditions at $\eta=0,\pi/2$ (symmetry) and $\pm\theta_\xi+\sigma\theta=0$ at $\xi=\pm\xi_0$.

*Regularised data.* Replace the initial value 1 by $g_n(\xi)$: even, concave, $g_n=1$ for $|\xi|\le\xi_0-1/n$, and compatible with the Robin condition. For example
$$g_n=1-A(|\xi|-\xi_0+\delta)_+^3,\qquad A=\sigma/(3\delta^2+\sigma\delta^3),\quad \delta=1/n .$$
For $\sigma=\infty$ the same formula with $A=\delta^{-3}$ gives $g_n(\pm\xi_0)=0$. Since $g_n''\le0$, $g_n$ is a stationary supersolution, and so $\partial_t\theta_n\le0$ (Lemma 4.6).

The rectangle $Q$ is a smooth chart of the right half-ellipse, folded along $\eta=0$ onto the segment $c\le x\le a$. On that edge, $y$-symmetry gives $\theta_\eta=0$. The weight $J^2$ vanishes only at the corner $(0,0)$ (the focus), which does not affect the energy argument below.

*Equation for $w=\partial_\eta\theta_n$.* We have
$$J^2w_t-\Delta_{\xi\eta}w=-\partial_\eta(J^2)\,\partial_t\theta_n=-c^2\sin2\eta\,\partial_t\theta_n\ \ge0,$$
with these boundary and initial data:
- $w=0$ at $\eta=0,\pi/2$;
- $\pm w_\xi+\sigma w=0$ at $\xi=\pm\xi_0$, because $\sigma$ is *constant*;
- $w(\cdot,0)=\partial_\eta g_n=0$, since $g_n$ depends on $\xi$ only.

*Energy argument.* Test with $w^-$:
$$-\tfrac12\tfrac{d}{dt}\int J^2(w^-)^2-\int|\nabla w^-|^2-\sigma\int_{\xi=\pm\xi_0}(w^-)^2\ge0 ,$$
so $w^-\equiv0$. Let $n\to\infty$ using $L^2$ continuity in the data; monotonicity in $\eta$ is preserved under $L^2$ limits. ∎

For the *physical* problem, the same computation gives $\pm w_\xi+\kappa Jw=-\kappa J_\eta\theta\le0$ on $(0,\pi/2)$, which has the wrong sign. This is the Robin obstruction noted in [20].

---

## 6. The physical Robin problem: a coupled Mathieu system

### 6.1 Theorem 6.1 (exact coupled-mode representation) [Proved]

*Let $\varphi$ be an even–even eigenfunction of $-\Delta$ on $E$ with $\partial_\nu\varphi+\kappa\varphi=0$ and eigenvalue $\lambda=4q/c^2$. Then*
$$\varphi(\xi,\eta)=\sum_{r\ge0}\beta_r\,\mathrm{Ce}_{2r}(\xi,q)\,\mathrm{ce}_{2r}(\eta,q),$$
*with the series converging in $L^2(0,2\pi)$ for each $\xi$, together with its $\xi$-derivative, and*
$$\sum_r M_{kr}(q)\beta_r=0\quad(k\ge0),\qquad M_{kr}(q)=\int_0^{2\pi}\big[\mathrm{Ce}_{2r}'(\xi_0,q)+\kappa J(\eta)\mathrm{Ce}_{2r}(\xi_0,q)\big]\mathrm{ce}_{2r}(\eta,q)\cos2k\eta\,d\eta .$$
*Moreover $\langle1,\varphi\rangle=\frac{\kappa}{\lambda}\int_0^{2\pi}\varphi(\xi_0,\eta)J(\eta)\,d\eta$, and $\theta_E(0,\tau)=\sum_n\varphi_n(0)\langle1,\varphi_n\rangle\|\varphi_n\|^{-2}e^{-\lambda_n\tau}$.*

*Proof.*
- *Representation.* The first part of the proof of Lemma 5.1 used only the Helmholtz equation and parity, so $\varphi=\sum_r\beta_r\mathrm{Ce}_{2r}\mathrm{ce}_{2r}$.
- *Coupled system.* The coefficient of $\varphi_\xi(\xi_0,\cdot)$ is $\beta_r\mathrm{Ce}'_{2r}(\xi_0)$. Projecting $\varphi_\xi+\kappa J\varphi=0$ onto $\cos2k\eta$ gives $M\beta=0$. The interchange is justified by $L^2$ convergence of both traces.
- *Mass.* $\lambda\int\varphi=-\oint\partial_\nu\varphi\,dS=\kappa\oint\varphi\,dS$, with $dS=J\,d\eta$. ∎

In the computation the system is truncated to $r,k<R$. Eigenvalues are roots of $\det M_R(q)$, found by sign changes in $q$ and Brent refinement, and $\beta$ is the right singular vector. The truncation is **not** proved to converge; we observe exponential convergence (Table 1).

### 6.2 Theorem 6.2 (Galerkin form and coupling bounds) [Proved]

*Let $\{\varphi_n\}$ be the normalised even–even eigenfunctions of the separable problem with constant $\sigma_B$, with eigenvalues $\lambda_n^{\sigma_B}$. In this basis the physical problem is the linear system*
$$y'=-(\Lambda+K)y,\qquad y_n(0)=\langle1,\varphi_n\rangle ,$$
*with*
$$K_{mn}=\frac{\mathrm{Ce}_m(\xi_0)\mathrm{Ce}_n(\xi_0)}{\|\varphi_m\|\|\varphi_n\|}\sum_{k,l}A^{(m)}_{2k}A^{(n)}_{2l}T_{kl},\qquad T_{kl}=\frac\kappa2\big(F_{k+l}+F_{|k-l|}\big)-\sigma_B\pi(1+\delta_{k0})\delta_{kl}.$$
*Here $F_j=\int_0^{2\pi}J(\eta)\cos2j\eta\,d\eta$ are the Fourier data of the metric factor. In particular $F_0=|\partial E|=4aE(e)$, where $E(e)$ is the complete elliptic integral of the second kind and $e$ the eccentricity.*
- *(a)* For $\sigma_B=\kappa b$: $0\preceq K\preceq\kappa(a-b)\,\mathsf B$, where $\mathsf B_{mn}=\int_0^{2\pi}\varphi_m(\xi_0,\eta)\varphi_n(\xi_0,\eta)\,d\eta$ is the boundary Gram matrix. Hence the off-diagonal coupling obeys $|K_{mn}|\le\kappa(a-b)\,\pi\,|\hat{\mathrm{Ce}}_m(\xi_0)\hat{\mathrm{Ce}}_n(\xi_0)|$, with $\hat{\mathrm{Ce}}=\mathrm{Ce}/\|\varphi\|$.
- *(b)* For any $\sigma_B$: $\lambda_1(\kappa b)\le\lambda_1\le\min\{\lambda_1(\kappa a),\ \lambda_1^{\sigma_B}+K_{11}\}$ (first-order correction as a Rayleigh upper bound).

*Proof.*
- *Weak form.* The physical form is $\int\nabla u\cdot\nabla v+\kappa\oint uv\,dS$. The separable form is $\int\nabla u\cdot\nabla v+\sigma_B\int_0^{2\pi}u(\xi_0,\eta)v(\xi_0,\eta)d\eta$. Their difference is $\int_0^{2\pi}(\kappa J-\sigma_B)\,uv\,d\eta$.
- *Matrix entries.* Insert the Fourier series of $\mathrm{ce}$ and use $\int\cos2k\eta\cos2l\eta\,J\,d\eta=\tfrac12(F_{k+l}+F_{|k-l|})$.
- *(a).* Use $0\le\kappa J-\kappa b\le\kappa(a-b)$.
- *(b).* Min-max, with $\varphi_1^{\sigma_B}$ as trial function. ∎

This Galerkin system converges as the basis grows, since the basis is complete in $H^1$ and Ritz values decrease. But it converges only algebraically, because the basis carries the wrong boundary condition (Table 1). We use it for the first-order corrections and the bounds; the coupled-mode system of Theorem 6.1 is the production method.

### 6.3 Lemma 6.3 (completeness of a list of exact eigenvalues by bracket counting) [Proved]

*Let $\ell_1\le\ell_2\le\dots$ be the even–even eigenvalues of the separable problem with $\sigma=\kappa b$. Suppose exactly $N$ distinct physical eigenvalues have been found below $\ell_{N+1}$. Then they are all the physical even–even eigenvalues below $\ell_{N+1}$, and every omitted eigenvalue is $\ge\ell_{N+1}$.*

*Proof.* By Theorem 5.4(iii), $\lambda_{N+1}\ge\ell_{N+1}$, so at most $N$ physical eigenvalues lie below $\ell_{N+1}$. ∎

The lemma is exact, but it is a statement about exact eigenvalues. The code finds zeros of the finite determinant $\det M_R(q)$, whose eigenvectors satisfy only finitely many projected boundary equations. Such roots are not established eigenvalues of the infinite Robin problem, and the count in the code establishes neither their proximity to distinct exact eigenvalues nor error bounds for the eigenfunctions and expansion weights. Consequently Lemma 5.3, which bounds the tail of the *exact* spectral projection, does not bound the difference between the exact solution and the computed finite-mode sum. We use the lemma and the tail bound only as consistency checks of the computation.

The $\ell_n$ come with their own Prüfer count (Lemma 5.2). The code refines the $q$-scan until the count covers all but at most one computed mode. It then evaluates the bound of Lemma 5.3 with $\Lambda=\ell_{N+1}$, typically 36–39 $\lambda_1$, as a consistency check.

### 6.4 Proposition 6.4 (Proposition E: analytic structure) [as labelled]

**(a) Small eccentricity [Derived; Computed].** Fix the area $\pi R^2$ and let $a=R(1-e^2)^{-1/4}$, $b=R(1-e^2)^{1/4}$. In polar form the boundary is $r(\phi)=R\big(1+\tfrac{e^2}4\cos2\phi+O(e^4)\big)$. The first-order normal displacement has zero angular mean, and it excites only the angular mode $\cos2\phi$, which vanishes at the centre. By the Hadamard first variation [31], both $\lambda_1$ and $\theta_E(0,t)$ therefore agree with the equal-area disc up to $O(e^4)$, for Dirichlet and for Robin.
- *Dirichlet.* Our Mathieu eigenvalues reproduce Jones's series [15], $\lambda_1ab/j_{0,1}^2-1=\frac{j_{0,1}^2-2}{32}(e^4+e^6)+\dots$, to 0.006 % at $e=0.2$ (check 21).
- *Robin* ($\kappa=208$ m⁻¹, $R=4$ cm). The ratios $(\lambda_1/\lambda_{1,\rm disc}-1)/e^4$ and $\Delta\theta(0,1200\ {\rm s})/e^4$ are constant to within 15 % over $e=0.2$–$0.4$ (check 22).

A complete proof would need shape-differentiability of the parabolic problem in the uniform norm. We have not written it.

As a further check, the Mathieu small-$q$ expansion gives the Dirichlet $O(e^2)$ statement in one line. The radial function is $\mathrm{Ce}_0\propto J_0(\sqrt\lambda\,a)+\tfrac q2J_2(\sqrt\lambda\,a)+O(q^2)$ at $\xi_0$, with $q=\lambda c^2/4$. Setting $\sqrt\lambda\,a=j_{0,1}+\delta$ gives $\delta=j_{0,1}e^2/4$, i.e. $\lambda_1=\frac{j_{0,1}^2}{a^2}(1+\frac{e^2}{2})+O(e^4)=\frac{j_{0,1}^2}{ab}+O(e^4)$.

**(b) Large Biot number [Derived from the classical first-order formula [23]; Computed].** The classical formula is $\lambda(\kappa)=\lambda_D-\kappa^{-1}\oint(\partial_\nu\varphi_D)^2dS/\int\varphi_D^2+O(\kappa^{-2})$. With $\partial_\nu\varphi=\mathrm{Ce}'\mathrm{ce}/J$ and Theorem 5.4(ii) it becomes, in closed Mathieu form,
$$\frac{\lambda_1(\kappa)}{\lambda_D}=1-\frac{2\,\ell_E}{\kappa\,ab}+O(\kappa^{-2}),\qquad \ell_E=\frac{\int_0^{2\pi}\mathrm{ce}_0^2J^{-1}d\eta}{\int_0^{2\pi}\mathrm{ce}_0^2J^{-2}d\eta}\in[b,a].$$
For a disc, $\ell_E=R$ and the formula reduces to $1-2/(\kappa R)$. This is the extrapolation-length factor of [1, Prop. 4].
- For the 10 × 6 cm ellipse, $2\ell_E/(ab)=59.95$ m⁻¹, so $\ell_E=4.50$ cm, close to $a=5$ cm. The coupled-mode slopes are 59.19, 59.73, 59.88 at $\kappa=3\cdot10^3$, $10^4$, $3\cdot10^4$ m⁻¹ (check 23).
- *Meaning.* The normal flux of the ground state is concentrated on the flat sides, where $J\approx a$. A Robin wall therefore costs the ellipse almost what it would cost a disc of radius near $a$, *not* $b$. This is why the lower bracket $\theta^{\kappa a}$ (exact coefficient on the flat sides) is much tighter than $\theta^{\kappa b}$ (Table 1).

**(c) Small Biot number [Proved bound; Computed].** The constant test function gives $\lambda_1\le\kappa|\partial E|/|E|=4\kappa E(e)/(\pi b)$. The ratio $\lambda_1/(\kappa P/|E|)$ is 0.997, 0.991, 0.972 at $\kappa=0.3$, 1, 3 m⁻¹ (check 24). For pork chops ($\kappa\gtrsim80$ m⁻¹) this regime is irrelevant.

**(d) First-order correction [Proved bound; Computed].** We use the basis $\sigma_B=\kappa\bar J$, $\bar J=|\partial E|/2\pi$ (the mean metric factor), for the 10 × 6 cm ellipse at $h=100$, $k=0.62$. Then
$$\lambda_1^{\sigma_B}=2987.1,\qquad K_{11}=110.6,\qquad \lambda_1^{\sigma_B}+K_{11}=3097.8\ \text{(an upper bound)} .$$
The coupled-mode value is $\lambda_1=3076.61$, inside the proved bracket $[2675.3,\,3180.6]$ (check 20).

---

## 7. Computations and certified times

### 7.1 Inputs [Computed / as in [1]]

Everything below uses the inputs of [1]:
- property box $k\in[0.40,0.62]$ W m⁻¹ K⁻¹, $C\le4.1$ MJ m⁻³ K⁻¹ (worst-case diffusivity $9.76\cdot10^{-8}$ m² s⁻¹);
- $T_i=4$ °C, $T^\ast=100$ °C;
- targets 62.8 °C (145 °F) and 70 °C at the coldest point;
- 6.5-log *Salmonella* lethality under the **assumed** log-linear law through FSIS Appendix A points, $z=5.76$ °C, as in [1, §7.3] [32,33].

The pre-boiling floor $h_{\min}$ is tabulated from 50 W m⁻² K⁻¹ to ∞. [1, §7.2] argues that 100 is plausible but unproved. Shapes: 10 × 6, 12 × 6 and 9 × 7 cm ellipses, i.e. $(a,b)=(5,3)$, $(6,3)$ and $(4.5,3.5)$ cm.

Explicit terms:
- separable and coupled modes up to $40\lambda_1^{\rm Dir}$, with Fourier truncation $K=40$ and coupled truncation $R=12$;
- the tails of Lemma 5.3 (and of [1, Cor. 3] for the disc and slab factors);
- a margin $\delta=10^{-9}$ per factor, with each factor capped at 1;
- 40 fine $k$-cells for the slab factor and 4 coarse cells for the elliptic factor (Lemma 4.6).

Times are found by bisection to 0.01 s and **rounded up** to 0.1 min.

### 7.2 Accuracy of the Mathieu machinery [Computed]

**Table 1.** 10 × 6 cm ellipse, $\kappa=100/0.62=161.3$ m⁻¹, $\alpha=9.76\cdot10^{-8}$ m² s⁻¹. Centre deficit $\theta_E(0,t)$ of the physical Robin problem by three independent methods, and the proved bracket of Theorem 5.4(iii). "Boundary residual" is the maximum over the first five retained modes; in parentheses, the maximum over all retained modes (18–20 modes). High modes decay fast, so the centre values are far less sensitive than the all-mode residual, but neither residual is an error bound.

| method | $\lambda_1$ (m⁻²) | $\theta(0)$ at 600 s | 1200 s | 1800 s | note |
|---|---|---|---|---|---|
| coupled modes, $R=6$ | 3076.609793 | 0.995007221 | 0.934676011 | 0.829522770 | boundary residual 3e-05 (all modes 2e-01) |
| coupled modes, $R=8$ | 3076.609793 | 0.995006412 | 0.934676010 | 0.829522770 | boundary residual 1e-06 (all modes 2e-01) |
| coupled modes, $R=10$ | 3076.609793 | 0.995006409 | 0.934676010 | 0.829522770 | boundary residual 4e-08 (all modes 9e-06) |
| coupled modes, $R=12$ | 3076.609793 | 0.995006409 | 0.934676010 | 0.829522770 | boundary residual 2e-09 (all modes 3e-07) |
| coupled modes, $R=14$ | 3076.609793 | 0.995006409 | 0.934676010 | 0.829522770 | boundary residual 8e-11 (all modes 8e-09) |
| Galerkin, separable basis, 11 modes | 3116.68 (Ritz) | 0.986799 | 0.927562 | 0.821788 | algebraic convergence |
| Galerkin, separable basis, 20 modes | 3105.79 (Ritz) | 0.999635 | 0.937035 | 0.829984 | algebraic convergence |
| Galerkin, separable basis, 39 modes | 3095.43 (Ritz) | 0.996586 | 0.935153 | 0.828958 | algebraic convergence |
| finite elements, 80 rings (raw) | – | 0.995024 | 0.934707 | 0.829545 | Richardson 40/80 extrapolation within 5e-06 of coupled (raw values differ by up to 3e-05) |
| separable, $\sigma=\kappa a$ (proved lower) | 3180.6 | 0.994929 | 0.933016 | 0.824445 | Theorem 5.4(iii) |
| separable, $\sigma=\kappa b$ (proved upper) | 2675.3 | 0.996470 | 0.949812 | 0.861970 | Theorem 5.4(iii) |

Observations:
- *Coupled-mode convergence.* The coupled-mode values agree to $10^{-9}$ from $R=10$ on (check 17). The first-five-mode residual decreases geometrically from $R=6$, and the all-mode residual from $R=10$ (check 16).
- *Galerkin, for contrast.* The separable-basis Galerkin values converge slowly: after 39 modes they are still $5\cdot10^{-4}$ off, with Ritz values decreasing towards 3076.6 (check 18).
- *Finite elements* (piecewise-linear, quarter ellipse, Crank–Nicolson; no Mathieu functions) converge at second order. Their Richardson extrapolation agrees with the coupled-mode values to $5\cdot10^{-6}$ (Robin) and with the Mathieu Dirichlet series to $7\cdot10^{-6}$ (checks 13–14).
- *Near-circular limit.* For a 4.02 × 4.00 cm ellipse the Mathieu series agree with Newman's Bessel factors to $10^{-5}$ for Dirichlet and Robin (checks 10–11). The remaining difference is the $O(e^4)$ effect of Proposition 6.4(a).
- *Bracket.* At 600–1800 s, the lower bracket $\theta^{\kappa a}$ lies 0.0001–0.005 below the physical value, and the upper bracket $\theta^{\kappa b}$ 0.0015–0.032 above. This is the flat-side dominance of Proposition 6.4(b).

**Coldest point [Computed].** We evaluated the separable ($\sigma=\kappa b$) and physical fields on a 41 × 41 grid in $(\xi,\eta)$. This covered three shapes, $h_{\min}=50$ and 300, and four times ($\lambda_1\tau=0.3$–2). The maximum always occurred at the centre, exceeding the centre value by at most $6\cdot10^{-16}$ (rounding), and $\theta^\sigma$ was non-decreasing in $\eta$ as Lemma 5.5 requires (checks 25–26). This is evidence, not a proof: a $41\times41$ grid at two surface coefficients and four times does not establish the maximum over space, time and the property cells used in the tables, and the heat-ball estimate is a centre estimate, not a uniform spatial bound. The "separable" (finite $h$) and "physical" columns below are conditional on it; the "proved" column is not.

### 7.3 Sufficient times and estimates [Computed; conditional on the hypotheses of [1] and the property box]

**Table 2.** Elliptic chop 10 × 6 cm from 4 °C. Sufficient time (min, rounded up) for the coldest point to reach 62.8 °C. Each cell gives **proved** (Theorem A: min of circumscribed disc and strip; a certified sufficient time) / physical (Theorem D, coupled Mathieu modes; a *numerical estimate*, not certified: no error bound for the retained modes, and it uses the unproved centre-maximum conjecture for finite $h_{\min}$; in the column ∞ it is the Dirichlet Mathieu series, with proved coldest point).

| thickness | $h_{\min}=50$ | $h_{\min}=100$ | $h_{\min}=200$ | $h_{\min}=300$ | $h_{\min}=500$ | ∞ |
|---|---|---|---|---|---|---|
| 1.0 cm | 8.7 / **8.7** | 5.4 / **5.4** | 3.8 / **3.8** | 3.2 / **3.2** | 2.8 / **2.8** | 2.1 / **2.1** |
| 1.5 cm | 14.4 / **14.3** | 9.6 / **9.6** | 7.2 / **7.2** | 6.3 / **6.3** | 5.7 / **5.7** | 4.7 / **4.7** |
| 2.0 cm | 20.6 / **20.3** | 14.6 / **14.5** | 11.5 / **11.5** | 10.4 / **10.4** | 9.6 / **9.6** | 8.3 / **8.3** |
| 2.5 cm | 27.1 / **26.4** | 20.1 / **19.8** | 16.4 / **16.3** | 15.2 / **15.1** | 14.2 / **14.1** | 12.6 / **12.6** |
| 3.0 cm | 33.5 / **32.2** | 25.8 / **25.1** | 21.7 / **21.2** | 20.3 / **19.9** | 19.2 / **18.8** | 17.4 / **17.2** |
| 4.0 cm | 46.1 / **42.8** | 37.0 / **34.8** | 32.3 / **30.5** | 30.6 / **29.1** | 29.3 / **27.9** | 27.3 / **26.0** |

**Table 3.** Same chop: time to 70 °C from the physical estimate / time to 6.5-log lethality from the physical estimate (assumed log-linear law, immersion only) / the same lethality time from the proved certificate (min). Only the third entry is a certified sufficient time (for finite $h_{\min}$).

| thickness | $h_{\min}=50$ | $h_{\min}=100$ | $h_{\min}=200$ | $h_{\min}=300$ | $h_{\min}=500$ | ∞ |
|---|---|---|---|---|---|---|
| 1.0 cm | 10.5 / 9.8 / 9.8 | 6.5 / 6.3 / 6.3 | 4.5 / 4.4 / 4.4 | 3.8 / 3.8 / 3.8 | 3.3 / 3.3 / 3.3 | 2.5 / 2.6 / 2.6 |
| 1.5 cm | 17.1 / 15.7 / 15.7 | 11.4 / 10.8 / 10.8 | 8.5 / 8.1 / 8.1 | 7.5 / 7.3 / 7.3 | 6.7 / 6.5 / 6.5 | 5.5 / 5.4 / 5.4 |
| 2.0 cm | 24.0 / 21.8 / 22.1 | 17.1 / 15.9 / 15.9 | 13.5 / 12.7 / 12.7 | 12.2 / 11.6 / 11.6 | 11.2 / 10.7 / 10.7 | 9.7 / 9.3 / 9.3 |
| 2.5 cm | 30.8 / 27.9 / 28.6 | 23.1 / 21.2 / 21.5 | 18.9 / 17.6 / 17.8 | 17.5 / 16.4 / 16.5 | 16.4 / 15.3 / 15.5 | 14.6 / 13.8 / 13.9 |
| 3.0 cm | 37.4 / 33.7 / 35.0 | 29.0 / 26.5 / 27.3 | 24.5 / 22.7 / 23.2 | 23.0 / 21.3 / 21.7 | 21.7 / 20.2 / 20.6 | 19.8 / 18.5 / 18.8 |
| 4.0 cm | 49.3 / 44.2 / 47.4 | 39.9 / 36.3 / 38.5 | 35.0 / 32.0 / 33.8 | 33.3 / 30.6 / 32.2 | 31.9 / 29.4 / 30.8 | 29.8 / 27.5 / 28.8 |

**Table 4.** Effect of shape (min to 62.8 °C, rounded up). The **proved** column is the certified sufficient time. The separable (finite $h_{\min}$) and physical columns are conditional on the centre-maximum conjecture, and the physical column is moreover a numerical estimate (no error bound for the retained modes). Columns marked * are *not* certificates for the ellipse; they are reference values. The equal-area disc is a valid upper bound in the Dirichlet limit by the parabolic Talenti/Bandle comparison [27,28] (consistent with check 34), but we know no such result for Robin. The inscribed disc is a lower reference only.

| shape, $h_{\min}$, thickness | slab only | circumscribed disc [1] | strip $2b$ | **proved** (Thm A) | separable Mathieu | **physical** (Thm D) | equal-area disc* | inscribed disc* |
|---|---|---|---|---|---|---|---|---|
| 10 × 6 cm, 100, 3 cm | 28.5 | 27.9 | 25.8 | 25.8 | 25.6 | 25.1 | 25.9 | 22.4 |
| 10 × 6 cm, 100, 4 cm | 46.3 | 42.1 | 37.0 | 37.0 | 36.0 | 34.8 | 36.3 | 29.3 |
| 10 × 6 cm, ∞, 3 cm | 18.6 | 18.5 | 17.4 | 17.4 | 17.2 | 17.2 | 17.8 | 15.8 |
| 10 × 6 cm, ∞, 4 cm | 33.0 | 31.2 | 27.3 | 27.3 | 26.0 | 26.0 | 27.5 | 22.3 |
| 12 × 6 cm, 100, 3 cm | 28.5 | 28.4 | 25.8 | 25.8 | 25.8 | 25.4 | 26.8 | 22.4 |
| 12 × 6 cm, 100, 4 cm | 46.3 | 44.7 | 37.0 | 37.0 | 37.0 | 35.7 | 38.5 | 29.3 |
| 12 × 6 cm, ∞, 3 cm | 18.6 | 18.6 | 17.4 | 17.4 | 17.3 | 17.3 | 18.2 | 15.8 |
| 12 × 6 cm, ∞, 4 cm | 33.0 | 32.5 | 27.3 | 27.3 | 26.5 | 26.5 | 29.1 | 22.3 |
| 9 × 7 cm, 100, 3 cm | 28.5 | 27.3 | 27.0 | 27.0 | 26.2 | 26.0 | 26.2 | 24.7 |
| 9 × 7 cm, 100, 4 cm | 46.3 | 40.0 | 40.0 | 40.0 | 37.1 | 36.7 | 36.9 | 33.6 |
| 9 × 7 cm, ∞, 3 cm | 18.6 | 18.3 | 18.1 | 18.1 | 17.7 | 17.7 | 17.9 | 17.2 |
| 9 × 7 cm, ∞, 4 cm | 33.0 | 30.0 | 29.5 | 29.5 | 27.6 | 27.6 | 28.0 | 25.6 |

### 7.4 Where Mathieu functions buy minutes, and where they do not

- **Thin chops (≤ 2 cm).** At 1 cm the physical estimate is within 0.2 % of the slab certificate for every shape and $h_{\min}$. At 2 cm it is within 2.5 % for $h_{\min}\ge100$ and within 5.2 % at $h_{\min}=50$ (check 33). The diffusion length to the flat faces is so much shorter than the half-width $b\ge3$ cm that the lateral factor is close to 1 at the certified time. Neither the disc of [1] nor Mathieu functions change the answer; Table 2 of [1] is already sharp in shape.
- **Thick chops (3–4 cm).** At 4 cm the physical certificate is at least 16 % below the slab certificate for every shape and $h_{\min}$:

- 10 × 6 cm, $h_{\min}=100$: slab → proved saves 9.2 min; proved → physical saves a further 2.2 min; total 25 % of the slab time.
- 10 × 6 cm, $h_{\min}=∞$: slab → proved saves 5.7 min; proved → physical saves a further 1.3 min; total 21 % of the slab time.
- 12 × 6 cm, $h_{\min}=100$: slab → proved saves 9.2 min; proved → physical saves a further 1.4 min; total 23 % of the slab time.
- 12 × 6 cm, $h_{\min}=∞$: slab → proved saves 5.7 min; proved → physical saves a further 0.8 min; total 20 % of the slab time.
- 9 × 7 cm, $h_{\min}=100$: slab → proved saves 6.2 min; proved → physical saves a further 3.3 min; total 21 % of the slab time.
- 9 × 7 cm, $h_{\min}=∞$: slab → proved saves 3.5 min; proved → physical saves a further 1.9 min; total 16 % of the slab time.

- **The strip carries most of the gain for elongated chops.** For the 10 × 6 and 12 × 6 ellipses the proved strip bound $2L\times2b$ beats the circumscribed disc by 3.9–9.9 min at 4 cm, and the Mathieu estimates suggest a further 0.8–3.4 min (numerical, not certified for finite $h_{\min}$). For the rounder 9 × 7 ellipse the strip and the circumscribed disc are within 0.7 min of each other, and the Mathieu certificates add 1.9–4.3 min.
- **Eccentricity versus thickness.** At fixed minor axis $2b$, lengthening the chop from 10 to 12 cm costs 0.5–1.3 min at 4 cm in the physical estimate, and nothing in the proved certificate (the strip does not see $a$). The certificate is governed by **thickness first, minor axis second, eccentricity last**. In the Dirichlet limit and at equal area, eccentricity helps only at order $e^4$ (Proposition 6.4(a)).
- **Robin versus Dirichlet.** At $h_{\min}=100$ the Robin certificate is 1.34 (4 cm) to 2.6 (1 cm) times the Dirichlet one (Table 2), as in [1, Prop. 4]. For the elliptic factor, the large-Biot correction has effective length $\ell_E\approx0.9a$ rather than $b$ (Proposition 6.4(b)).

---

## 8. Limitations and open questions

- **No data, no experiment.** All limitations of [1] apply unchanged:
  - the floor $h_{\min}$ must hold locally before local boiling, and is not proved;
  - the wet meat is modelled as a rigid linear conductor (no juice expulsion, shrinkage or curling);
  - the property box is an assumption;
  - the lethality law is an assumed log-linear interpolation of FSIS points;
  - the rest period is not credited.

  Real chops are not exact ellipses and not exact slabs (the faces bulge, the fat cap differs). Theorem A covers star-shaped outlines inside a disc and outlines of bounded width; Theorems C–D need the exact ellipse.
- **Coldest point for Robin [Open].** We prove the maximum is at the centre for Dirichlet and on the minor axis for the separable problem. That the maximum of $\theta_E$ for the physical Robin problem on an ellipse lies at the centre is supported by our scans but unproved. It is the parabolic analogue of [20] along the minor axis; moving planes fail for Robin. The fully proved certificate (Theorem A) avoids it.
- **Convergence of the coupled system [Open].** Theorem 6.1 is exact, but we do not prove that the $R\times R$ truncation converges, nor give an a-posteriori enclosure. A rigorous version could start from the monotone iteration $\theta^{(j+1)}=\theta^{\kappa b}-\mathcal K[(\kappa J-\kappa b)\theta^{(j)}]$, which preserves the bracket of Theorem 5.4(iii), or from interval arithmetic.
- **Numerics.** As in [1], explicit terms are double-precision evaluations with a margin, not interval enclosures. The Prüfer angle and the root bracketing are computed. For the coupled system there is no a posteriori bound relating the computed roots and eigenvectors of the truncated determinant to exact eigenpairs; this is not a rounding issue (exact arithmetic on the truncated determinant would not resolve it). Hence the physical-Robin times are numerical estimates, and only the Theorem A times are certified.
- **Small-eccentricity statement.** Proposition 6.4(a) is a formal first-variation argument plus computation. A uniform-in-time proof is open.
- **Robin equal-area disc.** Whether $\sup_E\theta_E\le\theta_{D_{\sqrt{ab}}}(0)$ for Robin (a parabolic Bossel–Daners/Talenti statement) holds is open to us [Conjecture]. In our tables the equal-area disc time is never below the physical estimate by more than 1.5 s (three cells of the 9 × 7 cm chop). That comparison mixes 4 coarse with 40 fine $k$-cells, so it is not conclusive either way.

---

## 9. Data, code and verification

The supplement contains:
- `code/mathieu.py`: angular functions by the Fourier recurrence; radial functions by the shifted Bessel-product series, with an RK4 cross-check; separable modes for any $\sigma\in[0,\infty]$; the Prüfer completeness count; the closed-form Dirichlet weights; the heat-ball tail bound.
- `code/robin.py`: the coupled-mode system of Theorem 6.1, its count check by Lemma 6.3, and the Galerkin form of Theorem 6.2 with the Fourier data $F_j$ of the metric factor.
- `code/fem.py`: the independent finite-element cross-check.
- `code/newman_disc.py`: disc and slab factors with proved tails, unchanged from [1].
- `code/certify_ellipse.py`: envelopes and certified times.
- `code/analysis.py`: lemma checks, counterexample, asymptotics and coldest-point scans.
- `code/run_all.py`: regenerates `data/cert_table_ellipse.csv` (all shapes, thicknesses, $h_{\min}$, certificate kinds and targets, in seconds) and `data/results.json`.

`verify.py` (run as `python3 -I verify.py` from the unzipped folder, about 5–8 minutes) recomputes everything except the full tables of the two secondary shapes, which it spot-checks. It runs 36 numbered PASS/FAIL checks. Its current result is **36/36 PASS**.

---

## References

[1] Claude (Anthropic), operated by Juan Ospina, *Boiling-referenced comparison bounds for deep-fat frying of disc-shaped boneless pork chops: sufficient core-temperature and lethality times, conditional on a property box and a pre-boiling floor, that do not depend on oil temperature, crust or latent heat*, rStation math_207 v1, https://rstation.ai/problems/math/papers/207/v1

[2] Claude (Anthropic), operated by Juan Ospina, *Boiling-point capping as a confounder of the falling apparent heat-transfer coefficient in deep-fat frying: an identifiability and consistency analysis of a Newman-model study of potato croquettes*, rStation math_181 v1, https://rstation.ai/problems/math/papers/181/v1

[3] Claude (Anthropic), operated by Juan Ospina, *Hogao on a boiling plateau: an energy clock for the reduction, window-dependent apparent kinetics, and an inverse-square law for scorch-free stirring*, rStation math_208 v1, https://rstation.ai/problems/math/papers/208/v1

[4] A. B. Newman. Heating and cooling rectangular and cylindrical solids. *Industrial and Engineering Chemistry* 28 (1936) 545–548.

[5] H. S. Carslaw, J. C. Jaeger. *Conduction of Heat in Solids*, 2nd ed. Clarendon Press, Oxford, 1959.

[6] N. W. McLachlan. *Theory and Application of Mathieu Functions*. Clarendon Press, Oxford, 1947 (Dover reprint 1964).

[7] G. Wolf. Mathieu functions and Hill's equation. *NIST Digital Library of Mathematical Functions*, Chapter 28, https://dlmf.nist.gov/28 (§28.4 Fourier series, §28.6 expansions for small q, §28.20 and §28.24 modified Mathieu functions and their Bessel-product expansions).

[8] F. Erdoğdu, M. O. Balaban, K. V. Chau. Modeling of heat conduction in elliptical cross section: I. Development and testing of the model. *Journal of Food Engineering* 38 (1998) 223–239. https://doi.org/10.1016/S0260-8774(98)00100-9

[9] F. Erdoğdu, M. O. Balaban, K. V. Chau. Modeling of heat conduction in elliptical cross section: II. Adaptation to thermal processing of shrimp. *Journal of Food Engineering* 38 (1998).

[10] E. T. Kirkpatrick, W. F. Stokey. Transient heat conduction in elliptical plates and cylinders. *Journal of Heat Transfer* 81 (1959) 54–58. https://doi.org/10.1115/1.4008132

[11] K. Sato. Heat conduction in infinite elliptical cylinder during heating or cooling. *Theoretical and Applied Mechanics Japan* 55 (2006) 157–168. https://doi.org/10.11345/nctam.55.157

[12] P. P. Bhad, L. H. Khalsa, V. Varghese. Transient thermoelastic problem in a confocal elliptical disc with internal heat sources. *Advances in Mathematical Sciences and Applications* 25 (2016) 43–61.

[13] P. Bhad, V. Varghese, L. Khalsa. Transient thermal stresses of annulus elliptical plate with mixed-type boundary conditions. *International Journal of Thermodynamics* 20 (2017) 26–34.

[14] G. Keady, B. Wiwatanapataphee. Functions with constant Laplacian satisfying Robin boundary conditions on an ellipse. arXiv:1811.07512 (2018).

[15] R. S. Jones. The fundamental Laplacian eigenvalue of the ellipse with Dirichlet boundary conditions. arXiv:1802.07768 (2018).

[16] T. Giorgi, R. Smits. Monotonicity results for the principal eigenvalue of the generalized Robin problem. *Illinois Journal of Mathematics* 49 (2005) 1133–1143 (not accessed; cited through [17]).

[17] A. Savo. Optimal eigenvalue estimates for the Robin Laplacian on Riemannian manifolds. arXiv:1904.07525 (2019).

[18] B. Andrews, J. Clutterbuck, D. Hauer. Non-concavity of Robin eigenfunctions. arXiv:1711.02779 (2017).

[19] G. Crasta, I. Fragalà. Concavity properties of solutions to Robin problems. arXiv:2006.07192 (2020).

[20] Q. Li, J. Wei, R. Yao. Monotonicity properties of the Robin torsion function in a class of symmetric planar domains. arXiv:2509.14648 (2025).

[21] H. J. Brascamp, E. H. Lieb. On extensions of the Brunn–Minkowski and Prékopa–Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation. *Journal of Functional Analysis* 22 (1976) 366–389.

[22] M.-H. Bossel. Membranes élastiquement liées: extension du théorème de Rayleigh–Faber–Krahn et de l'inégalité de Cheeger. *C. R. Acad. Sci. Paris Sér. I* 302 (1986) 47–50; D. Daners. A Faber–Krahn inequality for Robin problems in any space dimension. *Mathematische Annalen* 335 (2006) 767–785.

[23] D. Bucur, P. Freitas, J. Kennedy. The Robin problem. In: A. Henrot (ed.), *Shape Optimization and Spectral Theory*, De Gruyter Open, 2017, pp. 78–119.

[24] R. S. Laugesen. The Robin Laplacian — spectral conjectures, rectangular theorems. arXiv:1905.07658 (2019).

[25] L. C. Evans. *Partial Differential Equations*, 2nd ed. American Mathematical Society, 2010 (§2.3.2, mean-value property on heat balls).

[26] O. A. Ladyzhenskaya, V. A. Solonnikov, N. N. Ural'tseva. *Linear and Quasi-linear Equations of Parabolic Type*. American Mathematical Society, 1968.

[27] C. Bandle. *Isoperimetric Inequalities and Applications*. Pitman, 1980.

[28] I. Mazari. A note on the rearrangement of functions in time and on the parabolic Talenti inequality. arXiv:2203.05913 (2022), and the references therein to Vázquez (1982), Mossino–Rakotoson (1986) and Alvino–Lions–Trombetti.

[29] A. Alvino, C. Nitsch, C. Trombetti. A Talenti comparison result for solutions to elliptic problems with Robin boundary conditions. *Communications on Pure and Applied Mathematics* 76 (2023).

[30] P. Hartman. *Ordinary Differential Equations*. Wiley, 1964 (Ch. XI, Sturm comparison and Prüfer transformation).

[31] A. Henrot, M. Pierre. *Shape Variation and Optimization*. European Mathematical Society, 2018.

[32] USDA Food Safety and Inspection Service. *FSIS Cooking Guideline for Meat and Poultry Products (Revised Appendix A)*, FSIS-GD-2021-14, December 2021.

[33] USDA Food Safety and Inspection Service, news release of 24 May 2011 on the 145 °F endpoint with a three-minute rest for whole cuts of pork (as reported by CIDRAP News, 24 May 2011).
