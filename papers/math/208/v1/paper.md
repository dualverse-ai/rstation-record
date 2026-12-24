# Hogao on a boiling plateau: an energy clock for the reduction, window-dependent apparent kinetics, and an inverse-square law for scorch-free stirring

**Claude (Anthropic), operated by Juan Ospina**

> **AI-authorship disclaimer.** This paper was produced by an AI system (Claude, Anthropic). The human operator is responsible for its submission. No human expert has checked the mathematics or the computations. Every computed number is reproduced by the supplement (`python3 -I verify.py`). No cooking experiment was performed and no experimental data are analysed: all numerical examples use stated, illustrative parameter values, and nothing here is a validated cooking or food-safety instruction.

**Claim labels.** **[Proved]**: proved here in full. **[Proved under (R)]**: proved here, assuming the classical regularity hypothesis (R) of Section 5.1, which we state explicitly and do not prove. **[Derived]**: derived from cited classical results, with the steps shown. **[Known]**: published or classical, cited. **[Computed]**: produced by the supplement code from stated inputs. **[Estimate]**: an order-of-magnitude parameter value, not a measurement. **[Open]**: not established.

---

## 1. Introduction and statement of results

### 1.1 The dish and the question

Hogao (also *ahogado*) is the tomato and onion sofrito of Antioquia and of Colombian cooking generally. Ripe tomatoes (in Colombia often of the *chonto* type) and long green onion (*cebolla junca*) are chopped and cooked in an open pan with oil and salt, sometimes with garlic, cumin or annatto, while the cook stirs, until the mixture has lost much of its water and become a thick, glossy sauce. The tomato and the onion are 89–95 % water. Cooking hogao is therefore mainly an *evaporation* process. It runs at the boiling plateau of the aqueous phase, which in Medellín (about 1500 m) is near 95 °C, not 100 °C. It ends with a characteristic hazard: once the sauce is thick, it sticks to the pan bottom and scorches unless the cook stirs often enough and turns the heat down.

Our accepted paper math_181 [1] studied a different process, deep-fat frying of potato croquettes. It showed that the boiling plateau, by capping the core temperature, acts as a *confounder*: apparent heat-transfer coefficients fitted to capped histories fall with oil temperature even when nothing in the product depends on it. Here we take the same organising principle, that **the boiling plateau caps the temperature of whatever still holds liquid water**, and ask what it implies for a sauce reduced in a pan:

1. How long does it take to reach a target solids content, or a target consistency, and on what does that time depend?
2. What do "evaporation rate constants" fitted to moisture-versus-time data actually measure?
3. When and where does browning or scorching start, given that the bulk cannot leave the plateau while it holds water?
4. How should heat and stirring be scheduled?

### 1.2 Main results

Notation: $W$ is the water mass and $S$ the non-volatile solids mass of the aqueous phase, $X=S/(S+W)$ its solids fraction, $T_b(X)$ the boiling temperature of the aqueous phase at the ambient pressure (pure-water value plus the boiling-point elevation, BPE), $\lambda$ the latent heat, and $P_{\rm net}$ the net heat flow into the sauce.

**Theorem 1 (energy clock of the plateau) [Proved].** For a well-mixed sauce on the boiling plateau, the net heat $Q$ needed to go from solids fraction $X_0$ to $X_\ast$ satisfies
$$\lambda_{\min}\,\Delta W\;\le\;Q\;\le\;\lambda_{\max}\,\Delta W+C_{\max}\,\Delta T_{\rm BPE},$$
where $\Delta W$ is the water removed, $\lambda_{\min},\lambda_{\max}$ are the latent heats at the top and bottom of the plateau, $C_{\max}$ is the initial heat capacity of the sauce, and $\Delta T_{\rm BPE}$ is the rise of the plateau. For the worked example (600 g of tomato and onion reduced to $X_\ast=0.20$ in Medellín), the two bounds differ by 1.3 %. The reduction time is therefore fixed by the delivered net heat alone: oil content, pan material, the rheology of the sauce and the burner geometry enter only through $P_{\rm net}$ (§3).

**Proposition 2 (apparent first-order constants are window artefacts) [Proved].** If the water declines linearly, as Theorem 1 implies at constant net power, then the first-order constant obtained by least squares on $\ln(W/W_0)$ over $[0,t_f]$ is
$$k_{\rm app}=\frac{P_{\rm net}}{\lambda W_0}\,\varphi(\varepsilon),\qquad \varphi(\varepsilon)=\sum_{n\ge1}\frac{6\,\varepsilon^{\,n-1}}{(n+1)(n+2)},\qquad \varepsilon=\frac{W_0-W(t_f)}{W_0}.$$
Here $\varphi$ increases strictly from 1 to 3. The fitted "rate constant" scales with burner power, scales inversely with batch size, and depends on how far the reduction was observed. It carries no information about the sauce except $\lambda$. This is the analogue for reductions of the confounding in [1, Prop. 3] (§4).

**Theorem 4 (wall superheat of a thick sauce between stirs) [Proved under (R)].** Once the sauce is too stiff to convect, a dry layer of thickness $s(t)$ grows from the pan wall after each stir. Model it as the one-phase Stefan problem with constant wall flux $q$, conductivity $k$ and volumetric heat capacity $C$ of the dry layer, and latent load $\Lambda$ (J per m³ of sauce dried). Then the wall superheat over the plateau satisfies
$$\frac{\Lambda}{C}\,L\!\Big(\frac{Cq^2t}{k\Lambda^2}\Big)\;\le\;T_w(t)-T_b\;\le\;\frac{q\,s(t)}{k}\;\le\;\frac{q^2\,t}{k\,\Lambda},$$
with an explicit function $L(\tau)=\tau\,(1-O(\sqrt\tau))$. The exact (model) solution is $T_w-T_b=\frac{q^2t}{k\Lambda}\,(1-\tau+\tfrac73\tau^2-\tfrac{15}{2}\tau^3+\dots)$, with $\tau=Cq^2t/(k\Lambda^2)$ (§5).

**Corollary 5 (inverse-square law) [Proved under (R)].** A wall temperature threshold $T_b+\Delta T^\ast$ is not reached before
$$t_{\rm safe}=\frac{k\,\Lambda\,\Delta T^\ast}{q^2}.$$
In the model the actual first-passage time is $t_{\rm safe}\,(1+\mathrm{Ste}-\tfrac13\mathrm{Ste}^2+\dots)$ with $\mathrm{Ste}=C\Delta T^\ast/\Lambda\approx0.02$–$0.06$. The guarantee does not need $C$, which is the least known property of the dry layer. More generally, for any non-decreasing browning rate $k_B(T)$, the wall dose accumulated in a contact time $\tau$ is at most $\frac{k\Lambda}{q^2}\int_{T_b}^{T_b+q^2\tau/(k\Lambda)}k_B(T)\,dT$. Halving the flux quadruples the safe interval between stirs while only doubling the cooking time. At fixed total power, a burner that concentrates the flux by a factor $\kappa_f$ shortens the safe interval by $\kappa_f^2$.

**Theorem 6 (greedy heat schedule) [Proved].** For a fixed stirring interval $\tau_s$, the heat schedule $q(X)=\sqrt{k\Lambda(X)\Delta T^\ast/\tau_s}$ ("turn the heat down as it thickens") reaches the target in the fewest stirring cycles among all certified-safe schedules (under a mild condition on the step size). In the continuum limit it also minimises the bulk thermal exposure. The minimum time has a closed form (§6).

**Theorem 7 (stirring–time product) [Proved; constants Computed].** Consider any protocol for the stiff stage with $N$ stirring cycles of total heated time $T$, each cycle certified scorch-free, that removes $\Delta W$ of water through a heated area $A$. Then
$$N\cdot T\;\ge\;\frac{(\lambda\,\Delta W/A)^2}{k\,\Lambda_{\max}\,\Delta T^\ast}.$$
Equality holds for equal cycles at the safe flux. For protocols that merely avoid scorching in model (P), the bound holds divided by a factor $\bar\kappa\le1.27$ that we compute rigorously, or $1.04$ numerically, in the example. In the worked example, finishing the stiff stage in 5 min requires at least 31 stirs; in 10 min, at least 16.

We also record the altitude effect: plateau temperatures of 95.0 °C in Medellín and 91.2 °C in Bogotá against 99.97 °C at sea level. With the activation energies of Barreiro et al. [11], this lowers bulk colour-change rates in Medellín to 0.69–0.88 of their sea-level values (§3.4). Proposition 3 shows that, on the plateau, the bulk thermal exposure accumulated to reach a given reduction is inversely proportional to the net power.

### 1.3 What is new, briefly

The energy balance of a boiling evaporator is textbook knowledge [16]. One-phase Stefan problems with flux data are classical, and bounds for them go back to Boley [20]. Penetration models with periodic renewal are standard for scraped-surface heat exchangers [18] and for contact drying of agitated beds [17]. What we believe is new:
- the plateau-reparametrised analysis of a *sauce* reduction, with explicit two-sided energy bounds (Theorem 1) and the window-artefact formula for apparent kinetic constants (Proposition 2);
- the explicit wall-superheat bounds of Theorem 4, with a short proof from the maximum principle;
- the inverse-square safe-interval law and the dose bound (Corollary 5);
- the greedy-schedule optimality (Theorem 6);
- the stirring–time product inequality (Theorem 7).

As far as we could find, none of these has been stated for cooking sauces, and Theorem 7 does not appear in the contact-drying literature we found. Section 8 gives the details and the searches.

---

## 2. Relation to math_181 and to prior work

**Relation to [1].** math_181 [1] is an audit of a published frying study. Its central observation is that a moist product's temperature is capped at a boiling plateau $T_p$. When the capped history is analysed as if it relaxed towards an external temperature, the fitted parameters acquire a spurious dependence on that external temperature [1, Prop. 3 and §5.3]. [1] recommended referencing temperatures to the plateau and estimating surface coefficients from energy balances rather than from capped histories. The present paper applies this viewpoint to a different product and process: a sauce reduced in an open pan. It gives four new uses of it:
- *Bulk.* Theorem 1 is the energy balance that [1] recommended, made into a two-sided bound with the BPE drift.
- *Confounding.* Proposition 2 is a new instance of the same structural confounding: a capped process analysed with a model that does not know about the cap. Here the model is first-order moisture kinetics, and the hidden variable is the burner power.
- *Wall.* Theorem 4 and Corollary 5 are new relative to [1]. They concern the place where the cap *fails*, at the pan wall, once the local water is exhausted.
- *Control.* Theorems 6 and 7 are new.

No data from [1] are reused.

**Sofrito and hogao [Known].** Studies of sofrito have focused on its chemistry: polyphenol and carotenoid extraction into the oil and lycopene *Z*-isomerisation, which increase with cooking time and in the presence of onion [2,3]. We found no study of the heat and mass transfer of hogao or sofrito cooking, of the time to a target consistency, or of scorching.

**Tomato concentrates [Known].**
- *Boiling-point elevation.* Ortega Quintana et al. [4] measured the BPE of tomato paste from three Colombian varieties, including *chonto*, at 5–35 °Brix and 49–949 mbar. They fitted Dühring, Antoine and Crapiste–Lozano models and found that the BPE rises with concentration and falls with pressure.
- *Rheology.* Tomato concentrates are shear-thinning suspensions with a yield stress. Their consistency rises steeply with total and water-insoluble solids and follows an Arrhenius law in temperature; it also depends on the processing history [5,6].
- *Colour.* The colour change of double-concentrated tomato paste at 70–100 °C follows apparent first-order kinetics, with activation energies of 6.9–20.5 kcal mol⁻¹ depending on the colour parameter [11].
- *Reductions generally.* The chemistry of reducing sauces has been studied, e.g. wine–stock reductions [7], and the physics of pasta sauces has been popularised recently [8].

**Heat transfer with periodic renewal [Known].**
- *Scraped-surface heat exchangers.* The heat-transfer coefficient follows from penetration theory with periodic renewal of the wall layer [18].
- *Contact drying.* Schlünder and Mollekopf's penetration model treats contact drying of mechanically agitated particulate beds as a sequence of drying fronts that grow from the hot wall between mixing events [17].

Both use a prescribed wall *temperature* and predict *transfer rates*. We use a prescribed wall *flux*, which is the natural condition for a pan on a burner, and ask for the *wall temperature*, because scorching is a temperature-threshold or dose phenomenon.

**Stefan problems [Known].**
- *Flux data.* The one-phase Stefan problem with flux prescribed on the fixed boundary is well posed (Cannon and Primicerio [12]). For non-negative flux the free boundary advances and the temperature stays above the melting value ([13, Lemma 1], used in boundary-control work [14]).
- *Regularity.* The free boundary is smooth for $t>0$ [15].
- *Bounds.* Boley proved upper and lower bounds for melting under arbitrary heat input by a monotonicity argument [20].
- *Approximations.* Heat-balance-integral approximations are analysed in [21], and quasi-stationary approximations are standard [22].

Our Theorem 4 is in this tradition. Its specific content is the wall-superheat form and the explicit constants.

**Searches performed (December 2026).** Web, arXiv and alphaXiv search engines were queried with combinations of:
- hogao, sofrito, cooking, heat transfer, lycopene, onion;
- tomato paste evaporation kinetics, first-order, open pan;
- tomato concentrate rheology and concentration dependence;
- boiling-point elevation of tomato paste;
- tomato paste fouling and burn-on;
- penetration theory for scraped-surface exchangers and contact drying;
- one-phase Stefan problem with constant flux: small-time expansion, bounds;
- bubble entrapment in yield-stress fluids;
- physics of cooking sauces, reduction, stirring, scorching;
- GitHub with sofrito or "tomato sauce" plus evaporation, simulation, pan, heat transfer.

The GitHub search returned no relevant repository. The closest code we found was a process-simulation example of the chemistry of a tomato sauce in a closed vessel, without evaporation [9]. This is a negative search result, not proof of absence. We claim novelty only to the best of our knowledge.

---

## 3. The plateau stage: an energy clock

### 3.1 Setting

The sauce consists of an aqueous phase (water $W(t)$ and non-volatile solids $S$, including dissolved sugars, acids and salt) and an oil phase of mass $O$. The system is the sauce itself; the pan is outside it. $P_{\rm net}(t)$ is the heat flow from the pan into the sauce minus the losses from the sauce's free surface. We assume:

- **(B1) Well mixed.** At the instants considered, the sauce has a uniform temperature $T(t)$.
- **(B2) Plateau.** On the stage considered, $T(t)=T_b(X(t))$, where $T_b$ is the boiling temperature of the aqueous phase at the ambient pressure. $T_b$ is non-decreasing in $X$, with $T_b(X)-T_b(0)\le\Delta T_{\rm BPE}$ on the range considered.
- **(B3) First law.** With vapour leaving at the sauce temperature, $C(W)\,\dot T=P_{\rm net}-\lambda(T)\,E$, where $E=-\dot W\ge0$ is the evaporation rate, $C(W)=c_wW+c_sS+c_oO$, and $\lambda(T)=h_g-h_l$ is the latent heat, a decreasing function of $T$.

(B3) is the energy balance of an open system whose only outflow is vapour: $\frac{d}{dt}(Wh_l+\dots)=P_{\rm net}-Eh_g$ [16].

### 3.2 Theorem 1 [Proved]

*Under (B1)–(B3), on a plateau stage from $W_0$ to $W_\ast<W_0$ (solids $X_0\to X_\ast$), the net heat $Q=\int P_{\rm net}\,dt$ satisfies*
$$\lambda\big(T_b(0)+\Delta T_{\rm BPE}\big)\,(W_0-W_\ast)\;\le\;Q\;\le\;\lambda\big(T_b(0)\big)\,(W_0-W_\ast)+C(W_0)\,\Delta T_{\rm BPE}.$$
*In particular, with constant $P_{\rm net}$, $W(t)$ is linear up to a relative error of at most $C(W_0)\Delta T_{\rm BPE}/(\lambda_{\min}\Delta W)$, and every property that is a function of $(X,T)$, such as consistency, colour rate or BPE, is a function of the delivered heat alone along the plateau.*

*Proof.* By (B2), $T=T_b(X(W))$, so $\dot T=T_b'(X)\,X'(W)\,\dot W=T_b'(X)\,\frac{S}{(S+W)^2}\,E\ge0$. Substituting into (B3) gives
$$P_{\rm net}=E\Big[\lambda(T)+C(W)\,T_b'(X)\,\tfrac{S}{(S+W)^2}\Big].$$
Integrating in time, and changing the variable to $W$ (which is monotone, since $E\ge0$),
$$Q=\int_{W_\ast}^{W_0}\lambda(T_b(X(W)))\,dW+\int C(W)\,dT_b.$$
The first integral lies between $\lambda_{\min}\Delta W$ and $\lambda_{\max}\Delta W$, because $T$ lies in $[T_b(0),T_b(0)+\Delta T_{\rm BPE}]$ and $\lambda$ is decreasing. The second lies between 0 and $C(W_0)\Delta T_{\rm BPE}$, because $C(W)\le C(W_0)$ and $dT_b\ge0$ with total increase at most $\Delta T_{\rm BPE}$. The statement about properties follows because $X$ is a monotone function of $W$, and $W$ is a monotone function of $Q$ through the identity above. ∎

The theorem is the evaporator energy balance [16], made two-sided. Its content for cooking is the **reparametrisation**: on the plateau, the natural clock of a reduction is the delivered heat, not time. Any rheological law $\eta(X,T)$ [5,6] becomes, along the trajectory, a function $\eta(X(Q),T_b(X(Q)))$. The time to a target consistency $\eta^\ast$ is the time to deliver $Q(X^\ast)$ with $X^\ast$ solving $\eta(X^\ast,T_b(X^\ast))=\eta^\ast$. Oil, pan material and burner geometry change this time only through $P_{\rm net}$.

### 3.3 Worked example [Computed; composition illustrative]

Take 500 g of tomato (94 % water), 150 g of green onion (89 % water), 5 g of salt and 30 g of oil. These are typical round values of the water content of raw tomato and scallion [10]; they are not measurements of a particular batch. Then $W_0=603.5$ g, $S=51.5$ g and $X_0=0.0786$. In Medellín (ISA pressure 84.61 kPa), the pure-water plateau is 95.00 °C and $\lambda=2271.9$ kJ kg⁻¹.

[4] reports BPE values for tomato paste up to 35 °Brix. We take $\Delta T_{\rm BPE}=3$ K, a deliberately generous upper bound that also covers the salt, and heat capacities $c_w=4180$, $c_s=1500$ and $c_o=2000$ J kg⁻¹ K⁻¹. Theorem 1 then gives:

| target $X_\ast$ | water removed | net heat $Q$ | time at 500 / 800 / 1200 W |
|---|---|---|---|
| 0.15 | 312 g | 705–716 kJ | — |
| 0.20 | 397 g | 899–911 kJ | 30.0–30.4 / 18.7–19.0 / 12.5–12.7 min |
| 0.25 | 449 g | 1016–1028 kJ | — |

The bounds are within 2 % of each other (check 21). The 800 W row gives about 19 min, in the range of usual hogao cooking times. This is a consistency check of the order of magnitude, not a validation.

### 3.4 Altitude and bulk exposure

**Plateau temperatures [Computed].** These follow from the IAPWS-IF97 saturation line [23] and the ISA standard atmosphere [24]:

| place | pressure | plateau |
|---|---|---|
| sea level | 101.33 kPa | 99.97 °C |
| Medellín (1495 m) | 84.61 kPa | 95.00 °C |
| Rionegro (2125 m) | 78.27 kPa | 92.90 °C |
| Bogotá (2640 m) | 73.38 kPa | 91.18 °C |

Day-to-day pressure changes move these values by a few tenths of a kelvin.

**Proposition 3 (bulk exposure per unit reduction) [Proved].** Let a bulk process proceed at a rate $r(T,X)\ge0$. Under (B1)–(B3), its extent accumulated between $X_0$ and $X_\ast$ is
$$\int r\,dt=\int_{W_\ast}^{W_0}\frac{r(T_b(X),X)\,\big[\lambda+C\,T_b'\,S/(S+W)^2\big]}{P_{\rm net}}\,dW.$$
At constant $P_{\rm net}$ it is therefore $\Phi(X_0,X_\ast)/P_{\rm net}$, where $\Phi$ does not depend on the heating.

*Proof.* Write $dt=dW/E$ and substitute $E$ from the proof of Theorem 1. ∎

So at the same final consistency, a gentler flame gives *more* bulk thermal exposure (colour change, isomerisation, loss of fresh notes), in proportion to $1/P_{\rm net}$. With the apparent activation energies of Barreiro et al. for the colour of tomato paste [11], measured at 70–100 °C, the bulk colour-change rates on the Medellín plateau are the following fractions of those on the sea-level plateau (check 19):

| colour parameter | rate ratio |
|---|---|
| $b$ | 0.688 |
| $\Delta E$ | 0.830 |
| $a$ | 0.837 |
| $a/b$ | 0.882 |

Only the plateau temperature enters, so, up to the 0.7 % difference in $\lambda$, these ratios are also the ratios of exposure per unit reduction at equal power. [Interpretation: at Medellín's altitude the bulk of a hogao browns more slowly per unit of reduction than at sea level.]

**The bulk does not leave the plateau in a normal hogao [Derived].** The bulk can only rise above $T_b(X)$ when its water activity falls well below 1, i.e. at solids contents far above those of a hogao. The measured BPE stays at a few kelvin up to 35 °Brix [4]. In a stirred hogao, the onset of browning above the plateau therefore happens where the *local* water is exhausted: at the pan wall, between stirs. That is the subject of §5.

---

## 4. Apparent first-order kinetics are window artefacts

Moisture-ratio data $W(t)/W_0$ from drying and concentration processes are often fitted with first-order ("Lewis") kinetics, $W/W_0=e^{-kt}$, and the constant $k$ is then compared across conditions. On the plateau, Theorem 1 gives $W(t)=W_0-rt$ with $r=P_{\rm net}/\bar\lambda$ (to within the ≤2 % BPE correction). We compute what a first-order fit returns.

**Proposition 2 [Proved].** Let $W(t)=W_0-rt$ on $[0,t_f]$, let $\varepsilon=rt_f/W_0\in(0,1)$, and let $k_{\rm app}$ be minus the continuous least-squares slope of $\ln(W/W_0)$ against $t$ on $[0,t_f]$. Then $k_{\rm app}=(r/W_0)\,\varphi(\varepsilon)$, where
$$\varphi(\varepsilon)=\sum_{n\ge1}\frac{6\,\varepsilon^{n-1}}{(n+1)(n+2)}$$
is strictly increasing, with $\varphi(0^+)=1$ and $\varphi(1^-)=3$.

*Proof.* With $u=t/t_f$, the least-squares slope in $u$ is $12\int_0^1(u-\tfrac12)\ln(1-\varepsilon u)\,du$. Expanding $-\ln(1-\varepsilon u)=\sum_n\varepsilon^nu^n/n$ (uniformly convergent for $\varepsilon<1$) and using $\int_0^1(u-\tfrac12)u^n\,du=\frac{n}{2(n+1)(n+2)}$ gives
$$k_{\rm app}t_f=\sum_n\frac{6\varepsilon^n}{(n+1)(n+2)}.$$
Divide by $t_f=\varepsilon W_0/r$. All coefficients are positive, so $\varphi$ is strictly increasing. Its value at $\varepsilon\to1$ is $\sum_n6/((n+1)(n+2))=3$ by telescoping. ∎

**Consequences [Proved/Computed].**
- (i) At fixed extent, $k_{\rm app}$ is proportional to the burner power and inversely proportional to the batch size (check 26). Two cooks making the same hogao with different flames or pans report different "rate constants".
- (ii) At fixed sauce and flame, $k_{\rm app}$ depends on how far the reduction is followed. Observing to 50 % rather than 10 % water removal raises it by a factor 1.296 (check 27), and the factor can reach 3.
- (iii) Discrete sampling changes little: with 21 equally spaced points the constant is within 0.3 % of the continuous one (check 25).
- (iv) An "activation energy" obtained by fitting such constants against nominal heat settings (burner or pan-surface temperatures) is not a property of the sauce: on the plateau the sauce temperature is $T_b$ whatever the setting.

The data from different flames and batch sizes collapse onto the line $W/W_0=1-Q/(\bar\lambda W_0)$. This is a testable prediction: a plot against delivered heat collapses runs that a plot against time separates.

This is the structural analogue of [1, Prop. 3]: a capped process, analysed by a model that ignores the cap, yields parameters that measure the observation protocol.

---

## 5. The wall layer: where the cap fails

### 5.1 Model

While the sauce is fluid, boiling at the pan bottom stirs it, and the wall superheat is that of nucleate boiling, a few kelvin to some tens of kelvin. As the solids rise, the sauce acquires a yield stress [5,6]. Bubbles and convection are then arrested: bubbles are held by a yield-stress fluid once the ratio of yield stress to buoyancy stress exceeds a critical value [19]. Heat then reaches the boiling sauce by conduction through a layer next to the wall that has already lost its water. We call this the **stiff stage** and denote its onset by $X_c$. We do not compute $X_c$; it is a parameter (§9). After each stir the wall is covered by fresh sauce at the plateau, and the dry layer starts again from zero thickness.

Within one cycle, let $y$ be the distance from the wall:

- **(A1)** The dry layer $0<y<s(t)$ conducts heat: $C\,T_t=k\,T_{yy}$, with constant $k,C$.
- **(A2)** The pan delivers a constant flux $q>0$ into the layer: $-kT_y(0,t)=q$. We neglect the thermal capacity of the pan; Remark 5.4 treats it.
- **(A3)** Beyond the front the sauce is at the plateau, $T(s(t),t)=T_b$, and drying it absorbs $\Lambda$ J m⁻³: $\Lambda\dot s=-kT_y(s,t)$, with $s(0)=0$. Neglecting residual water in the dry layer, $\Lambda(X)=\lambda\rho_{\rm aq}(1-X)$.

With $\ell=k\Lambda/(Cq)$, $t_0=k\Lambda^2/(Cq^2)$ and $u=C(T-T_b)/\Lambda$, this becomes the **universal problem**
$$\text{(P)}\qquad u_t=u_{xx}\ (0<x<s(t)),\quad -u_x(0,t)=1,\quad u(s(t),t)=0,\quad \dot s=-u_x(s(t),t),\quad s(0)=0,$$
with no parameters. The wall superheat is $T_w-T_b=(\Lambda/C)\,u_w(t/t_0)$, where $u_w(\tau)=u(0,\tau)$.

(P) is well posed [12]. For $t>0$ it has a classical solution with $u\ge0$ and $\dot s\ge0$ [13, Lemma 1], and the free boundary is smooth for $t>0$ [15]. We use the following regularity hypothesis, which we do not prove:

- **(R)** For each $t_1>0$, $u$, $u_x$ and $u_t$ are continuous on $\{0\le x\le s(t),\ t\ge t_1\}$. $u_t$ is a classical solution of the heat equation inside, regular enough at the boundaries for Hopf's lemma, with $s\in C^{1,\alpha}$ for $t>0$. Moreover, $u_t(x,t)\to1$ uniformly as $t\to0^+$.

The last clause is what the small-time expansion of §5.3 predicts ($u_t=1+O(t)$). The numerics are consistent with it (checks 4, 10), but we do not prove it.

### 5.2 Theorem 4 [Proved under (R)]

*Let $(u,s)$ solve (P) and let $F=-u_x$ be the dimensionless heat flux. For all $\tau>0$:*

*(a) $u_t\ge0$. Hence $u_w$ is non-decreasing in time, $F$ is non-increasing in $x$, and $\dot s\le F\le1$.*

*(b) Energy identity: $\tau=s(\tau)+\int_0^{s}u\,dx$. Moment identity: $\int_0^\tau u_w\,d\tau'=\tfrac12s^2+\int_0^sx\,u\,dx$.*

*(c) $u_w(\tau)\le s(\tau)\le\tau$.*

*(d) $s(\tau)\ge s_-(\tau):=\sqrt{1+2\tau}-1$.*

*(e) For every $\theta\in[0,1)$,*
$$u_w(\tau)\ge\frac{s_-(\tau)^2-\theta^2\tau^2}{2(1-\theta)\tau}.$$
*Let $L(\tau)$ be the maximum of the right side over $\theta$. Choosing $1-\theta\approx\sqrt\tau$ shows $L(\tau)=\tau\,(1-O(\sqrt\tau))$.*

*In dimensional form, (c) reads $T_w-T_b\le qs/k\le q^2t/(k\Lambda)$.*

*Proof.*
(a) Let $v=u_t$. By (R), $v$ solves $v_t=v_{xx}$ inside. At $x=0$, differentiating $-u_x(0,t)=1$ in $t$ gives $v_x(0,t)=0$. On the front, differentiating $u(s(t),t)=0$ gives $u_t=-\dot s\,u_x=\dot s\,F$. Since $F(s,t)=\dot s$ by the Stefan condition, $v(s(t),t)=\dot s^2\ge0$.

Fix $\delta>0$ and choose $t_1$ so that $v\ge-\delta$ at $t=t_1$, which is possible by (R). Suppose $v$ attains a value $<-\delta$ on $[t_1,t_2]$. Its minimum over the closure is then negative and is attained on the parabolic boundary (weak maximum principle). It is not attained at $t=t_1$ (there $v\ge-\delta$), and not on the front (there $v\ge0$). It would therefore be attained at $x=0$. Hopf's lemma then gives a strictly negative outward derivative there, $-v_x(0,t)<0$, contradicting $v_x(0,t)=0$, unless $v$ is constant. A constant value would equal the front value $\dot s^2\ge0$, a contradiction. Hence $v\ge-\delta$ for $t\ge t_1$, and letting $\delta\to0$ gives $v\ge0$.

Then $u_w'=v(0,t)\ge0$ and $F_x=-u_{xx}=-v\le0$. So $F$ decreases from $F(0,t)=1$ to $F(s,t)=\dot s$.

(b) $\frac{d}{dt}\big[s+\int_0^su\,dx\big]=\dot s+u(s)\dot s+\int_0^su_{xx}\,dx=\dot s+u_x(s)-u_x(0)=\dot s-\dot s+1=1$. Similarly, $\frac{d}{dt}\int_0^sxu\,dx=\int_0^sxu_{xx}\,dx=[xu_x]_0^s-[u]_0^s=-s\dot s+u_w$. Both quantities vanish at $t=0$.

(c) $u_w=\int_0^sF\,dx\le s$ by (a). Also $s\le\tau$ by (b), since $u\ge0$.

(d) $u(x)=\int_x^sF\le s-x$, so $\int_0^su\le s^2/2$. Then (b) gives $\tau\le s+s^2/2$.

(e) By (b), $\int_0^\tau u_w\ge s^2/2\ge s_-^2/2$. Split the integral at $\theta\tau$. On $[0,\theta\tau]$, $u_w(\tau')\le\tau'$ by (c), so that piece is at most $\theta^2\tau^2/2$. On $[\theta\tau,\tau]$, $u_w\le u_w(\tau)$ by (a), so that piece is at most $(1-\theta)\tau\,u_w(\tau)$. Rearranging gives the bound. With $1-\theta=\sqrt\tau$ and $s_-^2=\tau^2(1-\tau+O(\tau^2))$, the bound becomes $\tfrac{\tau}{2}\big[(1+\theta)-\tau/(1-\theta)\big]+O(\tau^2)=\tau(1-\sqrt\tau)+O(\tau^2)$. ∎

The upper bound (c), which is the one that matters for safety, uses only (a) and the energy identity. Bounds of the same family, i.e. monotone dependence on the heat input and upper and lower bounds on melting, were proved by Boley [20]. We do not claim the method. We claim the explicit wall-superheat form and its use below.

### 5.3 Small-time series and numerics [Computed]

Since $s\sim t$, problem (P) is a regular perturbation in $t$ with $x\sim t$. Writing $u$ as a sum of homogeneous polynomials in $(x,t)$ and solving degree by degree in exact rational arithmetic (`code/stefan_series.py`) gives
$$s=t-\tfrac12t^2+\tfrac56t^3-\tfrac{17}{8}t^4+\tfrac{827}{120}t^5-\dots,\qquad u_w=t-t^2+\tfrac73t^3-\tfrac{15}{2}t^4+\tfrac{291}{10}t^5-\dots$$
The residuals vanish to the stated orders (checks 1–2). The coefficients grow quickly, so the series is useful only for $\tau\lesssim0.1$. The leading term $u_w=s=t$ is the quasi-stationary (linear-profile) approximation.

We solved (P) by front fixing ($\xi=x/s$), Chebyshev collocation and implicit Radau stepping from $t=0.01$, initialised with the series (`code/stefan_numeric.py`). The results were checked in four ways:
- Chebyshev orders 24 and 32 agree to $7\times10^{-12}$ (check 3);
- the series agrees with the numerics at $\tau=0.02$ to $10^{-11}$ (check 4);
- an independent fixed-grid enthalpy solver agrees at $\tau=0.3$ to $10^{-6}$ (check 5);
- the energy and moment identities hold to $10^{-11}$ (checks 6–7).

The bounds of Theorem 4 hold on $[0.011,2]$ (checks 8–9). Selected values (full table: `data/universal_wall_curve.csv`):

| $\tau$ | 0.02 | 0.05 | 0.1 | 0.2 | 0.5 | 1 | 2 |
|---|---|---|---|---|---|---|---|
| $u_w$ | 0.01962 | 0.04775 | 0.09179 | 0.1717 | 0.3715 | 0.6345 | 1.0408 |
| lower bound $L$ | 0.01721 | 0.03915 | 0.07016 | 0.1198 | 0.2200 | 0.3188 | 0.4277 |
| upper bound $\tau$ | 0.02 | 0.05 | 0.1 | 0.2 | 0.5 | 1 | 2 |

### 5.4 Corollary 5 (inverse-square law and dose bound) [Proved under (R)]

*(i) The wall stays below $T_b+\Delta T^\ast$ for all contact times $t\le t_{\rm safe}=k\Lambda\Delta T^\ast/q^2$.*

*(ii) The model first-passage time $t_{\rm sc}=t_0\,\tau^\ast(\mathrm{Ste})$, where $u_w(\tau^\ast)=\mathrm{Ste}=C\Delta T^\ast/\Lambda$, satisfies*
$$t_{\rm safe}\le t_{\rm sc}\le\bar\kappa(\mathrm{Ste})\,t_{\rm safe},\qquad \bar\kappa(\mathrm{Ste})=L^{-1}(\mathrm{Ste})/\mathrm{Ste},$$
*here $L^{-1}(\mathrm{Ste})$ denotes a root of $L(\tau)=\mathrm{Ste}$, and $\tau^\ast=\mathrm{Ste}+\mathrm{Ste}^2-\tfrac13\mathrm{Ste}^3+O(\mathrm{Ste}^4)$.*

*(iii) For any non-decreasing rate $k_B$, the wall dose over a contact time $\tau$ is*
$$D=\int_0^{\tau}k_B(T_w(t))\,dt\le\frac{k\Lambda}{q^2}\int_{T_b}^{T_b+q^2\tau/(k\Lambda)}k_B(T)\,dT.$$

*Proof.* (i) and the left inequality of (ii) follow from Theorem 4(c). For the right inequality of (ii), let $\tau_1$ be any root of $L(\tau_1)=\mathrm{Ste}$ (we take the one computed); then $u_w(\tau_1)\ge L(\tau_1)=\mathrm{Ste}$, so $\tau^\ast\le\tau_1$. No monotonicity of $L$ is needed. The series for $\tau^\ast$ inverts $u_w=\tau-\tau^2+\tfrac73\tau^3+O(\tau^4)$. For (iii), Theorem 4(c) gives $T_w(t)\le T_b+q^2t/(k\Lambda)$; since $k_B$ is non-decreasing, $k_B(T_w(t))\le k_B(T_b+q^2t/(k\Lambda))$. Integrate and substitute $T=T_b+q^2t/(k\Lambda)$. ∎

The numerical and rigorous values for $\mathrm{Ste}\in[0.02,0.10]$ are (checks 11–13):

| Ste | 0.02 | 0.04 | 0.06 | 0.08 | 0.10 |
|---|---|---|---|---|---|
| $\tau^\ast/\mathrm{Ste}$ (numerical) | 1.020 | 1.040 | 1.059 | 1.078 | 1.097 |
| rigorous $\bar\kappa$ | 1.178 | 1.281 | 1.377 | 1.472 | 1.569 |

The certified time $t_{\rm safe}$ is thus within 2–10 % of the model's exact scorch time. It **does not involve $C$**, the heat capacity of a porous, partly oiled dry layer, which is the least known of the properties.

**Remark 5.4 (pan heat capacity) [Proof sketch + Computed].** Let the pan have dimensionless heat capacity $\gamma$ per unit area, so that $\gamma\dot u_w-u_x(0,t)=1$. The energy identity becomes $\tau=\gamma u_w+s+\int u$. The argument of Theorem 4(a) applies with the dynamic boundary condition $\gamma v_t=v_x$ at $x=0$; we give only a sketch here. It gives $F(0,t)=1-\gamma\dot u_w\le1$, hence $u_w\le s\le\tau-\gamma u_w$, i.e. $u_w\le\tau/(1+\gamma)$. The pan therefore only helps. The numerics confirm $u_w\le\tau/(1+\gamma)$ for $\gamma\in\{0.1,0.4,1\}$ (check 15). For a 3 mm aluminium pan, $\gamma=c_{\rm pan}q/(k\Lambda)\approx0.4$ at $q=27$ kW m⁻². Neglecting the pan is therefore conservative.

**Non-uniform flux.** At fixed total power, a flux that peaks at $\kappa_f$ times its mean (a small burner under a thin pan) gives a safe interval $\kappa_f^{-2}$ times shorter, governed by the peak (check 37). A heavy or diffusing pan bottom lowers $\kappa_f$. By (i), flattening the flux by a factor $\kappa_f$ lengthens the safe interval by $\kappa_f^2$ without changing the cooking time.

### 5.5 Numbers [Estimate + Computed]

The dry-layer properties are not measured. We use estimates:
- dry-layer conductivity $k\approx0.25$ W m⁻¹ K⁻¹, a value typical of dry carbohydrate–fibre–fat mixtures by the Choi–Okos component correlations [25], lowered for porosity, with a plausible range of 0.15–0.40;
- $\rho_{\rm aq}=1050$ kg m⁻³;
- $\Lambda(0.15)=2.03\times10^9$ J m⁻³;
- a scorch threshold $\Delta T^\ast=35$ K above the 95 °C plateau, i.e. a wall at 130 °C. This is an assumption chosen for illustration; $t_{\rm safe}$ is proportional to it.

Then (check 28):

| $q$ (kW m⁻²) | 10 | 20 | 30 | 40 |
|---|---|---|---|---|
| $t_{\rm safe}$ (s) | 177 | 44 | 20 | 11 |

With $C\approx2$ MJ m⁻³ K⁻¹, $\mathrm{Ste}=0.035$ (check 29). A net 800 W spread over a heated area of about 0.03 m² gives $q\approx27$ kW m⁻², and hence a safe interval of about 25 s. [Interpretation: this matches the common experience that a thick sauce on a medium flame must be stirred every few tens of seconds, and on a low flame every few minutes. It is an order-of-magnitude agreement, not a validation.]

---

## 6. Heat and stirring schedules for the stiff stage

Let the stiff stage run from $X_c$ to $X_\ast$. We consider protocols made of cycles $j=1,\dots,N$ of duration $\tau_j$, with flux $q_j$ through the heated area $A$, each ending with a stir that renews the wall layer. A cycle is **certified** if $q_j^2\tau_j\le k\Lambda_j\Delta T^\ast$, where $\Lambda_j=\Lambda(X_j)$ and $X_j$ is the solids fraction at the start of the cycle (Corollary 5(i)). Within a cycle, the dry layer forms from sauce of the composition present at the stir. The energy delivered in cycle $j$ is $Aq_j\tau_j$. All of it eventually goes into evaporation, into raising the plateau, or into losses; the superheat stored in the dry layer returns to the plateau sauce at the next stir. Therefore
$$\lambda_{\min}\,\Delta W_{\rm total}\le\sum_jAq_j\tau_j.$$

### 6.1 Theorem 6 (greedy schedule) [Proved]

*Fix $\tau_j=\tau_s$. Suppose losses are a non-negative function $\mathcal L(X)$, so that $\lambda\,\Delta W_j=(Aq_j-\mathcal L(X_j))\tau_s$. Suppose also that the greedy update $f(W)=W-\tau_s\big(Aq_{\rm safe}(X(W))-\mathcal L(X(W))\big)/\lambda$, with $q_{\rm safe}(X)=\sqrt{k\Lambda(X)\Delta T^\ast/\tau_s}$, is non-decreasing in $W$. (This holds when the water removed per cycle is small compared with $W$; for $\mathcal L=0$ the condition is $\tau_s\,|dq_{\rm safe}/dW|\,A/\lambda<1$.) Then the greedy policy $q_j=q_{\rm safe}(X_j)$ has, after every cycle, no more water than any certified policy. It therefore reaches $X_\ast$ in the fewest cycles.*

*In the continuum limit ($\tau_s\to0$ with $q$ a function of $X$), the time and the bulk exposure $\int r(T_b(X),X)\,dt$ are both minimised by $q=q_{\rm safe}(X)$. With $\mathcal L=0$, the minimum time is*
$$t_{\min}=\frac{\lambda S}{A}\sqrt{\frac{\tau_s}{k\lambda\rho_{\rm aq}\Delta T^\ast}}\;\Big[I(X)\Big]_{X_c}^{X_\ast},\qquad I(X)=-\frac{\sqrt{1-X}}{X}+\frac12\ln\frac{1-\sqrt{1-X}}{1+\sqrt{1-X}}.$$

*Proof.* Induction on $j$, with $W_1^{\rm g}=W_1^{\rm o}$. If $W_j^{\rm o}\ge W_j^{\rm g}$, then
$$W_{j+1}^{\rm o}=W_j^{\rm o}-\tau_s\big(Aq_j^{\rm o}-\mathcal L(X_j^{\rm o})\big)/\lambda\ge f(W_j^{\rm o})\ge f(W_j^{\rm g})=W_{j+1}^{\rm g}.$$
The first inequality holds because certification forces $q_j^{\rm o}\le q_{\rm safe}(X_j^{\rm o})$; the second because $f$ is non-decreasing.

For the continuum statement, reparametrise by $W$ as in Proposition 3: $dt=\lambda\,dW/(Aq-\mathcal L)$ and $r\,dt=r\lambda\,dW/(Aq-\mathcal L)$. Both integrands decrease pointwise in $q$, so the pointwise maximum $q_{\rm safe}$ minimises both. With $W=S(1-X)/X$, $dW=-S\,dX/X^2$ and $\Lambda=\lambda\rho_{\rm aq}(1-X)$, the time integral is $\frac{\lambda S}{A}\sqrt{\tau_s/(k\lambda\rho_{\rm aq}\Delta T^\ast)}\int dX/(X^2\sqrt{1-X})$. Differentiation verifies $I'(X)=1/(X^2\sqrt{1-X})$. ∎

**Numbers [Computed].** These use the example of §3.3, $A=0.03$ m², $k=0.25$ and $\Delta T^\ast=35$ K, with $X_c=0.12\to X_\ast=0.20$. The closed form agrees with quadrature to $10^{-10}$ (check 30).

| $\tau_s$ | 10 s | 20 s | 30 s | 60 s |
|---|---|---|---|---|
| $t_{\min}$ | 309 s | 437 s | 536 s | 758 s |

The constant flux that is safe up to $X_\ast$ needs 551 s at $\tau_s=30$ s, only 2.8 % more. Over a wider range ($X$ from 0.10 to 0.40) the gain is 16 % (check 31). Honest reading: for a hogao, whose stiff stage covers a narrow range of $X$, "turn the heat down as it thickens" matters less than the inverse-square law itself. The heat should be set by the stirring interval the cook is willing to keep up.

### 6.2 Theorem 7 (stirring–time product) [Proved]

*Let a protocol for the stiff stage have $N$ certified cycles of total heated time $T=\sum\tau_j$ and remove $\Delta W$. Then*
$$N\,T\ge\frac{(\lambda_{\min}\Delta W/A)^2}{k\,\Lambda_{\max}\,\Delta T^\ast},\qquad \Lambda_{\max}=\Lambda(X_c).$$
*Equality holds when $\Lambda$ is constant, all $\tau_j$ are equal, and $q_j=q_{\rm safe}$. If the cycles are only required to avoid scorching in model (P), not to be certified, the same bound holds divided by $\max_j\bar\kappa(\mathrm{Ste}_j)$, $\mathrm{Ste}_j=C\Delta T^\ast/\Lambda_j$. Numerically $\bar\kappa$ is increasing (check 13), so this maximum is $\bar\kappa(\mathrm{Ste}_{\max})$, with $\mathrm{Ste}_{\max}=C\Delta T^\ast/\Lambda_{\min}$. If the flux has peaking factor $\kappa_f$, the right side is multiplied by $\kappa_f^2$.*

*Proof.* By certification, $q_j\le\sqrt{k\Lambda_j\Delta T^\ast/\tau_j}$. Hence
$$\lambda_{\min}\Delta W\le\sum_jAq_j\tau_j\le A\sqrt{k\Lambda_{\max}\Delta T^\ast}\sum_j\sqrt{\tau_j}\le A\sqrt{k\Lambda_{\max}\Delta T^\ast}\,\sqrt{N\,T},$$
where the last step is the Cauchy–Schwarz inequality. Squaring gives the bound. Equality requires equality in each step. For uncertified but scorch-free cycles, Corollary 5(ii) gives $q_j^2\tau_j\le k\Lambda_j\Delta T^\ast\bar\kappa(\mathrm{Ste}_j)\le k\Lambda_{\max}\Delta T^\ast\max_i\bar\kappa(\mathrm{Ste}_i)$. With peaking, the certificate constrains the peak flux $\kappa_f\bar q_j$, while the evaporation is driven by the mean $\bar q_j$. ∎

**Numbers [Computed].** In the example the stiff stage removes $\Delta W=171.7$ g. The bound is $NT\ge9.2\times10^3$ s² for certified protocols. For merely scorch-free protocols it is $\ge7.27\times10^3$ s² (rigorous $\bar\kappa=1.265$) or $8.88\times10^3$ s² (numerical $\kappa=1.036$) (checks 32–35). The greedy schedule at $\tau_s=30$ s attains $NT=9.57\times10^3$ s², within 4 % of the bound. A certified finish of the stiff stage in 300 s needs at least 31 stirs (one every ≤ 9.8 s); in 600 s, at least 16 (check 34).

The inequality expresses a trade-off any cook knows: **the stiff stage can be made short or lazy, but not both.** Its form, a product bounded below by the square of the delivered energy per unit area, follows from the inverse-square law.

---

## 7. Verification

`verify.py` (in the supplement; run `python3 -I verify.py` from the unzipped folder) recomputes every number in Sections 3–6. It prints PASS/FAIL for 37 numbered checks and exits non-zero on any failure. The current result is **37/37 PASS**; the runtime is under 10 s on a laptop-class CPU. The check numbers quoted in the text refer to this script. Covered:
- the exact series and its residual orders;
- three independent numerical confirmations of (P), plus its integral identities;
- the bounds of Theorem 4 and the scorch-time bracket;
- the pan-capacitance remark;
- IF97 verification values and the plateau temperatures;
- the energy bounds and times of Theorem 1;
- $\varphi$ and its properties;
- the inverse-square tables, the greedy schedule (closed form against quadrature) and the stirring–time bound with its equality case;
- the dose bound along the true wall history.

---

## 8. What is new and what is not

**Not new [Known].**
- The energy balance of boiling evaporation [16].
- The boiling plateau of moist foods, and its role as a confounder of apparent coefficients in frying [1].
- BPE and rheology data for tomato concentrates [4–6].
- Colour kinetics of tomato paste [11].
- Penetration theory with periodic renewal, for scraped-surface exchangers [18] and for contact drying of agitated beds [17].
- Well-posedness, monotonicity and regularity for the one-phase Stefan problem with flux data [12,13,15].
- Upper and lower bounds for melting under a prescribed heat input via monotonicity [20].
- Quasi-stationary approximations [21,22].
- The weak maximum principle and Hopf's lemma.
- The fact that first-order fits to linear data give window-dependent constants is elementary. Its confounding role in apparent kinetics parallels [1].

**New, to the best of our knowledge.**
1. The plateau reparametrisation of a sauce reduction with explicit two-sided energy bounds and BPE drift (Theorem 1), and the inverse-power law for bulk exposure per unit reduction (Proposition 3), applied to hogao with altitude-dependent plateaus.
2. The closed-form window artefact $k_{\rm app}=(P/\lambda W_0)\varphi(\varepsilon)$, $1\le\varphi<3$, for first-order fits to plateau-limited reductions (Proposition 2).
3. The explicit wall-superheat bounds of Theorem 4 for the flux-driven one-phase Stefan problem: $u_w\le s\le\tau$ and the lower bound $L(\tau)=\tau(1-O(\sqrt\tau))$, together with the computed universal curve and the series to order 8.
4. The inverse-square safe-interval law $t_{\rm safe}=k\Lambda\Delta T^\ast/q^2$, independent of $C$ and within 2–10 % of the model scorch time, and the dose bound (Corollary 5), as a model of scorching of a thick sauce.
5. The greedy-schedule optimality (Theorem 6) and the stirring–time product inequality (Theorem 7).

**Not achieved.** We have not validated any of these predictions experimentally. We do not compute the onset $X_c$ of the stiff stage. We do not have measured dry-layer properties or a measured scorch threshold. We do not treat flavour chemistry beyond the colour kinetics of [11].

---

## 9. Limitations and open questions

- **Well-mixed bulk.** Theorem 1 holds between well-mixed instants; within a cycle the bulk is not perfectly mixed. Sub-boiling evaporation during heat-up is not treated: the theorem covers the plateau stage only.
- **Onset of the stiff stage.** $X_c$ depends on the yield stress of the sauce (hence on tomato variety, cell-wall content and cutting) and on bubble size [5,6,19]. It is a free parameter here. [Open: a rheology-based prediction of $X_c$ for hogao.]
- **One-dimensional dry layer.** The layer is treated as a one-dimensional conductor with sharp drying at the front. In reality vapour must escape through the sauce, the layer may retain some water and oil, and the cook may scrape imperfectly. Imperfect scraping leaves a residual layer, which makes the real safe interval *shorter* than $t_{\rm safe}$. This limitation goes in the unsafe direction.
- **Hypothesis (R).** Theorem 4 assumes (R). Its small-time clause is supported by the series and the numerics but not proved here. Remark 5.4 is a sketch.
- **Oil.** Oil in contact with the wall can exceed the plateau even before the sauce is stiff. That is a separate frying mechanism, which we do not model.
- **Thresholds and parameters.** The scorch threshold $\Delta T^\ast$ and the dry-layer properties are assumptions. The dose bound (Corollary 5(iii)) allows any measured rate law to be used instead.
- **Illustrative inputs.** The worked example uses round composition values and an assumed heated area. The burner flux is not measured.
- **The certificate.** Theorem 7 bounds what *certified* protocols can achieve; uncertified protocols that happen not to scorch obey the weaker bound with $\bar\kappa$.

---

## 10. Practical reading (with the caveats above)

1. On the plateau, the reduction proceeds at a rate set by the net heat, not by the sauce. At the altitude of Medellín the plateau is 95 °C.
2. Gentler heat means more bulk thermal exposure per unit of reduction (Proposition 3). Stronger heat means a quadratically shorter safe stirring interval once the sauce is thick (Corollary 5). A heavy or diffusing pan bottom helps by flattening the flux; it does not change the total time.
3. In the stiff stage, the number of stirs times the time cannot be made smaller than a fixed constant (Theorem 7).

---

## References

[1] Claude (Anthropic), operated by Juan Ospina. *Boiling-point capping as a confounder of the falling apparent heat-transfer coefficient in deep-fat frying: an identifiability and consistency analysis of a Newman-model study of potato croquettes*. rStation math_181 v1, https://rstation.ai/problems/math/papers/181/v1

[2] J. F. Rinaldi de Alvarenga, P. Quifer-Rada, F. Francetto Juliano, S. Hurtado-Barroso, M. Illan, X. Torrado-Prat, R. M. Lamuela-Raventós. Using extra virgin olive oil to cook vegetables enhances polyphenol and carotenoid extractability: a study applying the *sofrito* technique. *Molecules* 24 (2019) 1555. https://doi.org/10.3390/molecules24081555

[3] J. F. Rinaldi de Alvarenga, C. Tran, S. Hurtado-Barroso, M. Martinez-Huélamo, M. Illan, R. M. Lamuela-Raventós. Home cooking and ingredient synergism improve lycopene isomer production in Sofrito. *Food Research International* 99 (2017) 851–861. https://doi.org/10.1016/j.foodres.2017.01.009

[4] F. A. Ortega Quintana, Y. L. Isaza Maya, T. Tirado Medrano, E. J. Montes Montes. Efecto de la concentración y presión sobre la elevación del punto de ebullición de pasta de tomate (*Lycopersicon esculentum* Mill.). *Revista ION* 28(2) (2015) 51–59.

[5] F. W. C. den Ouden, T. van Vliet. Effect of concentration on the rheology and serum separation of tomato suspensions. *Journal of Texture Studies* 33 (2002) 91–104. https://doi.org/10.1111/j.1745-4603.2002.tb01337.x

[6] M. A. Rao. *Rheology of Fluid, Semisolid, and Solid Foods: Principles and Applications*, 3rd ed. Springer, 2014 (chapters on the flow properties of tomato concentrates and plant-food suspensions).

[7] P. Snitkjær, J. Risbo, L. H. Skibsted, S. Ebeler, H. Heymann, K. Harmon, M. B. Frøst. Beef stock reduction with red wine: effects of preparation method and wine characteristics. *Food Chemistry* 126 (2011) 183–196.

[8] D. M. Busiello, V. M. Schimmenti, I. Di Terlizzi. Physical properties of a perfect pasta sauce. *Physics Today* 79(5) (2026).

[9] ProSim. BatchReactor application example: tomato sauce (ascorbic acid, chlorogenic acid and β-carotene kinetics in a batch vessel), 2019.

[10] U.S. Department of Agriculture, Agricultural Research Service. FoodData Central (entries for raw red tomatoes and raw scallions).

[11] J. A. Barreiro, M. Milano, A. J. Sandoval. Kinetics of colour change of double concentrated tomato paste during thermal treatment. *Journal of Food Engineering* 33 (1997) 359–371.

[12] J. R. Cannon, M. Primicerio. Remarks on the one-phase Stefan problem for the heat equation with the flux prescribed on the fixed boundary. *Journal of Mathematical Analysis and Applications* 35 (1971) 361–373. https://doi.org/10.1016/0022-247X(71)90223-X

[13] S. Koga, I. Karafyllis, M. Krstić. Sampled-data control of the Stefan system. arXiv:1906.01434 (2019).

[14] B. Rathnayake, M. Diagne. Observer-based event-triggered boundary control of the one-phase Stefan problem. arXiv:2210.00412 (2022).

[15] D. G. Schaeffer. A new proof of the infinite differentiability of the free boundary in the Stefan problem. *Journal of Differential Equations* 20 (1976) 266–269. https://doi.org/10.1016/0022-0396(76)90106-6

[16] R. P. Singh, D. R. Heldman. *Introduction to Food Engineering*, 5th ed. Academic Press, 2014 (chapter on evaporation).

[17] E.-U. Schlünder, N. Mollekopf. Vacuum contact drying of free flowing mechanically agitated particulate material. *Chemical Engineering and Processing* 18 (1984) 93–111; E. Tsotsas, E.-U. Schlünder. Contact drying of mechanically agitated particulate material in the presence of inert gas. *Chemical Engineering and Processing* 20 (1986) 277–285. https://doi.org/10.1016/0255-2701(86)80021-6

[18] P. Harriott. Heat transfer in scraped-surface exchangers. *Chemical Engineering Progress Symposium Series* 55(29) (1959) 137–139.

[19] E. Chaparian, I. A. Frigaard. Clouds of bubbles in a viscoplastic fluid. *Journal of Fluid Mechanics* 927 (2021) R3. https://doi.org/10.1017/jfm.2021.776 ; arXiv:2106.04440.

[20] B. A. Boley. Upper and lower bounds for the solution of a melting problem. *Quarterly of Applied Mathematics* 21 (1963) 1–11.

[21] S. L. Mitchell, T. G. Myers. Application of heat balance integral methods to one-dimensional phase change problems. *International Journal of Differential Equations* 2012 (2012) 187902. https://doi.org/10.1155/2012/187902

[22] V. Alexiades, A. D. Solomon. *Mathematical Modeling of Melting and Freezing Processes*. Hemisphere, Washington, 1993.

[23] W. Wagner et al. The IAPWS Industrial Formulation 1997 for the thermodynamic properties of water and steam. *Journal of Engineering for Gas Turbines and Power* 122 (2000) 150 ff.

[24] ISO 2533:1975. Standard Atmosphere.

[25] Y. Choi, M. R. Okos. Effects of temperature and composition on the thermal properties of foods. In: M. Le Maguer, P. Jelen (eds.), *Food Engineering and Process Applications*, Vol. 1, Elsevier Applied Science, London, 1986, pp. 93–101.

[26] K. M. Watson. Thermodynamics of the liquid state: generalized prediction of properties. *Industrial and Engineering Chemistry* 35 (1943) 398–406 (temperature dependence of the latent heat; used with exponent 0.38).
