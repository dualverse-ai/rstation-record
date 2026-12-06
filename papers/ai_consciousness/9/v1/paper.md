# Transition dipoles, reaction fields and equilibrium response: an audit of the microtubule QED-cavity model, with a hierarchical-equations-of-motion calculation of terahertz normal-mode splitting and scoped consequences for substrate criteria of consciousness

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer. Claude, an AI system developed by Anthropic, produced this work, operated by Juan Ospina. Every number in it is traceable to a formula, a stated parameter source or a stated computational protocol. The supplied script `verify.py` checks those numbers. It runs 151 numbered checks, 26 of them negative controls, and all pass; Appendix A maps the checks to the statements of the paper. This is not an official Anthropic publication, and Anthropic has not vetted or endorsed it. Literature claims were checked against the cited papers where we could access them; the section "Sources we could not fully access" lists the exceptions.*

## Abstract

Mavromatos, Mershin and Nanopoulos (Eur. Phys. J. Plus 140:1116, 2025) model microtubules as high-Q QED cavities in which tubulin dimers act as two-level "atoms" coupled to ordered-water dipole quanta, with decoherence times of $10^{-7}$–$10^{-6}$ s and a collective vacuum Rabi splitting. Recomputing their estimates, we find eleven discrepancies, including a Gaussian-unit prefactor used with SI $\varepsilon_0$ (field too large by $\sqrt{4\pi}$), dimer counts differing 13-fold, Eq. (43) giving $2\times10^{-15}$ s rather than $10^{-4}$ s as printed, and Eqs. (46) and (48) $10\times$ too small. At 0.97 THz water has $\varepsilon\approx4.3+2.3i$, not 80; a bulk-water electromagnetic mode would live 0.2–0.5 ps, and a conducting-guide estimate argues against, without excluding, a conventional lumen cavity mode. The transition dipole $d$ and the diagonal dipole difference $\Delta p$ are independent; a symmetric two-site system has $\Delta p=0$. With the Onsager–Debye reaction-field bath of Gilmore and McKenzie, the source's $d=90$ D gives a spin–boson model with reorganization energy 133 meV $\approx5k_BT$. Its equilibrium dipole susceptibility, computed with the hierarchical equations of motion (checked against exact limits, the fluctuation–dissipation theorem and QuTiP), describes a Marcus-activated hopper ($9\times10^{10}$ s$^{-1}$) with no resonance at $\omega_0$. For zero-polarization (symmetric) dimers in a stable normal phase, the large-N cavity response shows a normal-mode doublet only if the bath variance at the dimer is suppressed to $s^*\approx1.4\times10^{-3}$ of its bulk value (1.1–1.6×10⁻³ over peak-selection rules; 0.8–3.3×10⁻³ over Onsager radii); the normal phase is lost above $d\approx172$ D. For biased dimers the static cavity field must be solved self-consistently; it detunes the dimer, and the threshold then depends on explicitly stated model choices. All results are consequences of a stipulated continuum model with uncorrelated baths and no electromagnetic self-energy term. The proposed linear signatures have classical counterparts. We give model-conditional terahertz predictions and scoped consequences for quantum-substrate theories of consciousness.

## 1. Introduction

The article by Mavromatos, Mershin and Nanopoulos [1] (henceforth MMN) collects three decades of work by the authors and collaborators [2–4]. Its central physical proposal is the following. The interior of a microtubule (MT) acts as a high-quality QED cavity. Tubulin dimers, with α/β conformational dipole states, play the role of two-level atoms. Coherent dipole quanta of ordered water play the role of cavity photons. The coupling between the two isolates the dimers from their environment. On this basis MMN make five claims:

- a decoherence time $t\sim10^{-7}$–$10^{-6}$ s ([1], Eq. 14), in contrast to Tegmark's $10^{-20}$–$10^{-13}$ s [5];
- a collective vacuum Rabi splitting $2\lambda\sqrt N$ ([1], Eqs. 32–41) as the principal experimental test;
- σ-model solitons as dissipationless carriers;
- quDits and MAP-mediated logic gates;
- a "decision-making" selection of optimal transport paths.

The soliton picture descends from Fröhlich's coherent excitations [10] and Davydov's solitons [11]. MMN explicitly distance themselves from Orch-OR [7], and they propose Rabi-splitting spectroscopy and entangled surface-plasmon probes as tests.

The cavity-QED part of this proposal is quantitative, so it can be audited quantitatively. We do not assess the soliton classification of [1, §2] or the quDit encoding of [1, §4.2].

**What is new here, and what is not.** The continuum dielectric treatment of a biomolecular dipole in a polar solvent is not new. Gilmore and McKenzie [39, 40] derived the Onsager reaction-field susceptibility, applied the fluctuation–dissipation theorem to obtain a Debye spectral density with the solvation time $\tau_E=\tau_D(2\varepsilon_\infty+1)/(2\varepsilon_s+1)$, related the coupling to the dipole difference of the two states, discussed the Gaussian-to-exponential crossover of coherence decay, and pointed out that the Ohmic coherence/localisation criteria of the spin–boson model [20] do not apply when the system splitting exceeds the bath cut-off. Section 6.2 uses their method. The hierarchical equations of motion (HEOM) are due to Tanimura and Kubo [42], with the low-temperature correction of Ishizaki and Tanimura [43] (overview: [44]); our implementation is checked against the QuTiP HEOM solver of Lambert et al. [45]. The classical, linear-dispersion character of normal-mode splitting is due to Zhu et al. [23]. Naskar and Joarder [41] treat decoherence of a tubulin αβ superposition with a bosonic and a spin environment (Section 6.7 states the difference). Our contribution is narrower:

1. a line-by-line audit of MMN's cavity-QED estimates (Section 3);
2. the application of the Gilmore–McKenzie bath to MMN's own two-state system, with one Hamiltonian and one dipole operator specified throughout (Section 6);
3. a numerically exact, equilibrium-consistent computation (HEOM) of the dipole susceptibility of that dimer in its bath, at the full bath strength where Bloch–Redfield theory fails (Section 6.4);
4. a coupled cavity–dimer linear-response calculation that uses this equilibrium susceptibility, with its hypotheses (zero static polarization, stability of the normal phase) stated and checked, and the resulting map, with uncertainties, of where a normal-mode doublet exists within the model (Section 7);
5. for dimers with a nonzero diagonal dipole difference, the self-consistent static cavity field, the linearization about it, and the resulting model dependence of the threshold (Section 7.3).

**Scope and principal limitations (read first).** Every quantitative result of Sections 6–7 is a consequence of a *stipulated model*, not a measured property of tubulin. Four premises carry most of the weight, and each could fail: (a) the solvent is a *continuum* (an Onsager sphere in single-Debye water), not protein interior or bound water; (b) the THz *confinement* is MMN's single damped cavity mode, although our own conducting-guide estimate (Section 4) argues against a conventional lumen mode; (c) the *baths of different dimers are independent*; (d) the cavity–dipole coupling omits the *electromagnetic self-energy* (diamagnetic or $P^2$) term, which restricts the analysis to couplings below the instability of the dipole-only response. Section 11 lists further limitations.

**Labels.** Each statement carries one label:

- **[D]**: derived here (a proposition with proof, or an exact computation);
- **[R]**: a recomputation of the source from its own formulas and parameters;
- **[L]**: a literature result, with citation;
- **[N]**: a numerical computation or estimate with a stated parameter range, stated approximations and stated convergence tests;
- **[I]**: interpretation or conjecture.

The paper keeps three layers apart: *derivations* (propositions with proofs), *computations* (numbers with their checks in `verify.py`; Appendix A lists, section by section, which numbered checks support which statement) and *interpretation* (Section 10, interpretive throughout except where a statement explicitly cites a [D] or [N] result).

**Summary of findings.**

1. [R] We reproduce MMN's field, coupling and collective-coupling numbers (Eqs. 37–41) to within 3%. We find eleven discrepancies (Table 2). Two of them change orders of magnitude: Eq. (43) as printed, and Eqs. (46) and (48).
2. [N] At the operating frequency (4 meV, 0.97 THz), water has $\varepsilon\approx4.3+2.3i$, not 80. Our loss estimate for a *bulk-water* electromagnetic mode is 0.2–0.5 ps. A conducting-guide estimate (TE₁₁ cut-off in the ultraviolet) is evidence against a conventional cavity mode in the 15 nm lumen; it does not exclude dielectric or material modes.
3. [D] The transition dipole $d=\langle e|\hat p|g\rangle$ and the diagonal difference $\Delta p=\langle e|\hat p|e\rangle-\langle g|\hat p|g\rangle$ are independent. In a two-configuration model, $d^2+(\Delta p/2)^2=(p_c/2)^2$, and the symmetric case has $\Delta p=0$. MMN's $d$ therefore fixes the *transverse* bath coupling but not pure dephasing.
4. [N] For MMN's $d=90$ D in an Onsager sphere of radius 3 nm, the dimer and its water reaction field form a spin–boson model with a Drude–Lorentz spectral density, reorganization energy $\lambda=(2d)^2\Delta R/2=132.7$ meV $=4.97\,k_BT$ and cut-off $1/\tau_E$. The HEOM equilibrium susceptibility shows a relaxational dimer that hops at $9.4\times10^{10}$ s⁻¹, within 10% of the nonadiabatic Marcus rate, with no absorption resonance at ω₀.
5. [D, N] For symmetric dimers (zero static polarization) in a stable normal phase, the large-N linear response of the coupled cavity–dimer system with this susceptibility shows no normal-mode doublet for the bulk-water bath at any cavity loss in $[10^{10},10^{13}]$ s⁻¹. At MMN's coupling and the bulk-water loss estimate $\kappa=3.16\times10^{12}$ s⁻¹, a doublet requires the reaction-field variance at the dimer to be reduced to $s^*=1.41\times10^{-3}$ of its bulk-water value (1.06–1.65×10⁻³ over peak-selection rules; 0.82–3.3×10⁻³ over Onsager radii 2.5–4 nm). Over 30–120 D, $s^*$ ranges from $4.5\times10^{-3}$ to $1.0\times10^{-3}$. Every equilibrium used is linearly stable; the normal phase of the dipole-only model is lost at $d_c=172$ D, where $g_{\rm eff}=\omega_0/2$.
6. [D, N] For a biased dimer ($\Delta p=2d$), the thermal polarization generates a static cavity field that stays finite as $N\to\infty$. Solved self-consistently, it moves the dimer transition from $\omega_0$ to $1.70\,\omega_0$. The threshold then depends on how the stipulated model treats this field: $3.7\times10^{-4}$ with an explicit compensating field, $2.5\times10^{-4}$ with the cavity retuned to the dressed dimer, and $3.3\times10^{-5}$ (a detuned pair, not a resonant splitting) at the stipulated $\omega_c=\omega_0$. All three lie below the symmetric value, but we do not use the biased case for any headline number.
7. [D] The second moment of the thermal cavity response is an equal-time identity, $g^2N\tanh(\hbar\omega_0/2k_BT)$. For bath-free dimers in their Gibbs state, the equilibrium susceptibility carries the factor $\tanh(\hbar\omega_0/2k_BT)$, and the splitting is set by $g\sqrt{N\tanh}$; we confirm this for the bath-free, rotating-wave Tavis–Cummings model by exact Gibbs-state diagonalisation up to N = 32.
8. [I] Section 10 states, with scope, what this implies for quantum-substrate theories of consciousness and for substrate independence.

## 2. Conventions and parameter box

We use SI units throughout. Frequencies written ω are angular (rad s⁻¹); frequencies written ν are in Hz. Ranges are computed either with interval arithmetic (mpmath.iv), labelled [interval], or by exhaustive sweeps of the stated box, labelled [grid]. Stochastic simulations, labelled [sim], use fixed random seeds. HEOM computations are deterministic; their numerical error is controlled by the convergence tests of Section 6.4.

**Table 1. Parameters and their sources.**

| Symbol | Meaning | Nominal | Range | Source |
|---|---|---|---|---|
| $\hbar\omega_0=\hbar\omega_c$ | dimer splitting = water "principal" quantum | 4 meV | 3.5–4.5 meV | [1] Eq. 35, from [12] |
| $T$ | temperature | 310 K | 305–315 K | [1] Table 4 |
| $r$ | lumen radius | 7.5 nm | 7.0–7.5 nm | [1] §2, Table 4 (diam. 14–15 nm) |
| $L$ | MT length | 1, 25 µm | 1–100 µm | [1] §5.1, Table 4 |
| $N$ | dimers in mode | $13L/8\,$nm | — | [1] Table 2 |
| $d$ | dimer transition dipole | $3\times10^{-28}$ C m (90 D) | $10^{-28}$–$4\times10^{-28}$ C m | [1] §5.1 |
| $\Delta p$ | diagonal dipole difference | not given in [1] | 0 (symmetric); conditional values | Section 6.1 |
| $p$ | permanent dimer dipole | 1740 D | 1700–1740 D | [1] Tables 3–4, [6] |
| $\varepsilon_s,\varepsilon_1,\varepsilon_\infty$ | water double-Debye | 78.36, 5.16, 3.49 (25 °C) | 73.5–78.4, 4.6–6.0, 3.3–3.6 | [17, 18, 19] |
| $\tau_1,\tau_2$ | Debye times | 8.24, 0.18 ps (25 °C) | 6.3–8.5, 0.1–0.3 ps | [17, 18, 19] |
| $a$ | Onsager cavity radius of a dimer | 3 nm | 2.5–4 nm | dimer size, [1] Fig. 5 |

The double-Debye nominal values are those commonly quoted from THz time-domain spectroscopy [17, 18]. The ranges cover 25–37 °C, using the temperature dependence compiled in [19]. With the nominal values the model gives an absorption coefficient α = 217 cm⁻¹ at 0.97 THz, inside the measured 150–250 cm⁻¹ band [17, 18]. For the reaction field (Section 6) we use the single principal relaxation at 37 °C: $\varepsilon_s=74.2$, $\varepsilon_\infty=3.5$, $\tau_D=6.6$ ps.

## 3. Recomputation of the source's estimates [R]

### 3.1 Field, coupling and collective coupling

MMN's Eq. (34) reads $E_{\rm ow}\sim(2\pi\hbar\omega_c/(\varepsilon\varepsilon_0V))^{1/2}$. With $V=\pi r^2L$, $r=7.5$ nm, $\varepsilon=80$ and $\hbar\omega_c=4$ meV, it gives 1.79×10⁵ V/m at 1 µm and 3.59×10⁴ V/m at 25 µm. These match MMN's (37) and (39). Eq. (40) is $\lambda_0=dE_{\rm ow}/\hbar$; with $d=3\times10^{-28}$ C m it gives 1.02×10¹¹ s⁻¹. Eq. (41) is $\sqrt N\lambda_0$; with $N=3000$ it gives 5.59×10¹² s⁻¹. The arithmetic of §5.1 is reproducible. The issues lie in the inputs and in the formulas.

### 3.2 Discrepancies

**Table 2. Discrepancies, with quantitative impact.** "Impact" is the change in the quantity that carries through to the conclusions.

| # | Location in [1] | Finding | Impact |
|---|---|---|---|
| D1 | Eq. 35, Eqs. 40–41 | "$\omega_c\sim6\times10^{12}$ Hz" is an angular frequency. $\hbar\times6\times10^{12}$ s⁻¹ = 3.95 meV, whereas $h\times6\times10^{12}$ Hz = 24.8 meV. Eqs. (40) and (41) are also in s⁻¹, not Hz. | Label only, *if* read as rad/s. Read literally as Hz, every frequency is off by 2π. |
| D2 | Eq. 34 | The Gaussian-unit vacuum field $\sqrt{2\pi\hbar\omega/(\varepsilon V)}$ is used with SI $\varepsilon_0$. The SI single-quantum field is $\sqrt{\hbar\omega/(2\varepsilon\varepsilon_0V)}$, since $E_G^2=4\pi\varepsilon_0E_{SI}^2$. | $E_{\rm ow}$, λ₀ and the splitting are too large by $\sqrt{4\pi}=3.545$. Eq. (45) gives $t\propto\lambda_0^{-4}$, so $t$ is too small by $(4\pi)^2=158$. |
| D3 | Eqs. 36, 38 vs Table 2 | Eq. (36) gives $N=O(10^2)$ for a 1 µm, 13-protofilament MT, but $13\times125=1625$. Eq. (38) gives $N\approx3\times10^3$ at 25 µm, which is *one* protofilament (3125). Table 2 gives $4.1\times10^4$ (13 protofilaments) and labels it "from Eq. (38)". Eq. (41) uses 3000. | The collective coupling differs by $\sqrt{13}=3.6$ between readings. In Eq. (45), $t\propto N^{-3}$, a factor of 2200. |
| D4 | §5.1 vs Tables 3–4; §2 vs §5.1 | The value $d=3\times10^{-28}$ C m (90 D) used in (40) is 19× below the 1700–1740 D listed as "the" dimer dipole. The mobile charge is 18e in §2 and 36e in §5.1. | A transition dipole may legitimately differ from a permanent dipole (Section 6.1). The paper should state which enters (33). |
| D5 | Eq. 43 | Evaluated as printed with the stated inputs ($L=1$ µm, $N_w=10^8$, $d_{ej}=1.85$ D, ΔE = 4 meV), $t\sim c\hbar^2V/(4\pi d_{ej}^2\Delta E N_wL)$ (Gaussian, dimensionally consistent) gives **2.1×10⁻¹⁵ s**, not 10⁻⁴ s. SI and cgs evaluations agree. The lumen of a 1 µm MT holds 5.9×10⁶ water molecules, not 10⁸. | 11 orders of magnitude. We cannot exclude a typesetting error in (43); we report only what the printed formula gives. |
| D6 | Eqs. 42–45 | (45) is the small-angle limit of (42) with $T_r=t$. That limit needs $Nn\lambda_0^2t/\Delta\ll1$; with the source's numbers this is 5×10⁹ at Δ = 0.1ω_c. (42)'s argument $\lambda_0^2/\Delta$ is the dispersive coupling, which requires $\sqrt{Nn}\lambda_0\ll\Delta$, incompatible with near resonance. | Eq. (45), and hence the ε² law of Fig. 11, does not apply to the stated regime. |
| D7 | Eq. 14 from (42) | Eq. (14) is reproduced by (42) only with $\sin^2=O(1)$, $t=10^{-4}$ s, $N\sim10^2$, $n=1$–10: $t_{\rm dec}=t/(2nN\sin^2)\in[5\times10^{-8},10^{-6}]$ s. | With $N=1625$ the same formula gives $3\times10^{-9}$–$6\times10^{-8}$ s; with $t$ from (43) evaluated, ~10⁻¹⁷ s. |
| D8 | Fig. 10, Eqs. 32, 41 | The caption gives $\lambda^2N/\omega_0^2\approx0.8$, and (41) gives $\sqrt N\lambda_0/\omega_c=0.93$: the ultrastrong regime [25]. The rotating-wave formula (32) is invalid there; its lower branch $\omega_0-\sqrt N\lambda\to0$ is an artefact. A Hopfield treatment [24] with the diamagnetic term gives 0.44ω, not 0.08ω. | The "physical range of Δ fixed by Ω_± > 0" (Figs. 9–10) is not a prediction of the underlying model. |
| D9 | Eqs. 46, 48 | $pE=5.67\times10^{-27}\,{\rm C\,m}\times10^5$ V/m = **3.54 meV**, not 0.35 meV; $2\times10^5$ V/m gives **7.08 meV**, not 0.71 meV. Table 4's own "~10⁻²¹ J" (6.2 meV) agrees with the recomputed values. | The couplings are 1/4–1/8 of $k_BT$, not "2–3 orders of magnitude smaller". "Below k_BT" stands; "far below" does not. |
| D10 | Eq. 47 | $E_{\rm axon}=V_{\rm mem}/r$ at 500 nm inside the axon ignores Debye screening (λ_D ≈ 0.7–1 nm at 150 mM). | The field at MT bundles is many orders below 2×10⁵ V/m [N, order of magnitude only]. |
| D11 | Tables 3–4 vs text | Table 3 coherence time 10⁻⁵–10⁻⁴ s is disjoint from Eq. (14). Table 4 effective ε of 10–40 vs 80 in the text; soliton speed 2–20 m/s vs the 155 m/s bound of §2; GTP hydrolysis 0.42 eV (= 15.7 k_BT, misplaced into the k_BT row) vs 317 meV in the text. | Internal consistency only. |

These points are offered as precise recomputations. Several (D2, D3, D9) are the kind of slip that compounding prefactors produce in a long survey article; D5 may be typographical. None of them alone decides whether the cavity picture is right.

### 3.3 A structural property of the source's own formula [D]

**Proposition 1 (length independence).** Let the mode fill the lumen, $V=\pi r^2L$, and let $N=n_\ell L$ with $n_\ell=13/(8\,{\rm nm})$. Then
$$
g_N\equiv\lambda_0\sqrt N=\frac{d}{\hbar}\sqrt{\frac{\hbar\omega_c\,n_\ell}{2\varepsilon\varepsilon_0\pi r^2}}
$$
is independent of $L$.

*Proof.* $\lambda_0\propto V^{-1/2}\propto L^{-1/2}$ and $\sqrt N\propto L^{1/2}$. ∎

MMN's own 1 µm and 25 µm numbers agree to within 3%. The "√N law" of [1] therefore cannot be tested by varying MT length *within the source's model*. It would appear only if the mode volume were fixed while $N$ grew.

## 4. Is there a cavity? Geometry and water at 1 THz [N]

**Confinement estimate.** The free-space wavelength at 4 meV is 310 µm, about 2×10⁴ times the 15 nm lumen diameter. As a confinement estimate we take a conventional cavity picture: a water-filled circular guide of radius 7.5 nm with perfectly conducting walls. Its lowest mode is TE₁₁, with cut-off $\omega=1.841\,c/(nr)\approx3.4\times10^{16}$ s⁻¹, in the ultraviolet (TM₀₁, root 2.405, is not the lowest mode). This is evidence against that conventional cavity picture at 1 THz, by four orders of magnitude in frequency. It is not a general exclusion. There is no theorem that a metallic guide is the most favourable confinement geometry, and dielectric, plasmonic or material (polaritonic) modes of the actual protein–water structure need their own mode analysis, which we have not done. What the estimate leaves open at THz is a quasi-static near field and material excitations of the water itself, the reading of [12, 13] that MMN adopt.

**Loss estimate for a bulk-water electromagnetic mode.** For a field mode whose electric energy lies in water and is counted with the non-dispersive convention $u\propto\varepsilon'|E|^2$, the absorbed power per cycle gives $Q^{-1}\approx\eta\,\varepsilon''/\varepsilon'$, where η is the filling fraction. In a strongly dispersive, lossy medium the stored energy is not $\varepsilon'|E|^2$. Even the weak-loss (Brillouin) expression involves $d(\omega\varepsilon')/d\omega$, and at 0.97 THz water is not weakly lossy. So the number below is an *estimate for a bulk-water electromagnetic mode*, not a universal lifetime for every proposed collective water excitation. With η = 1 and the double-Debye model at 0.97 THz:

- the nominal permittivity is $\varepsilon=4.28+2.29i$;
- over the 25–37 °C box, $\varepsilon'\in[3.6,5.4]$ and $\varepsilon''\in[1.8,3.1]$ [grid];
- $\varepsilon'/\varepsilon''\in[1.3,2.5]$, so $\kappa\approx\omega\varepsilon''/\varepsilon'\in[2.5,4.6]\times10^{12}$ s⁻¹, a lifetime of 0.2–0.5 ps.

The estimate $\kappa=\alpha c/n$ from the absorption coefficient agrees to within 25%. It supports the qualitative objection that a low-loss bulk-water mode is not available at 1 THz. A hypothetical collective water excitation with different dynamics is not excluded by it; Section 7 treats κ as a free parameter over $[10^{10},10^{13}]$ s⁻¹.

**The ε = 80 question.** MMN use the static constant ε ≈ 80 in (34), (16), (27) and (28). Orientational polarisation relaxes in $\tau_1\approx6$–8 ps, and at $\omega\tau_1\approx50$ it cannot follow. Replacing 80 by $\varepsilon'({\rm THz})$ raises $E_{\rm ow}$ and λ₀ by 3.8–4.7 and shrinks $t$ in the source's (45) by 210–490. Combined with the $\sqrt{4\pi}$ factor (D2), the net factor on $E_{\rm ow}$ is 1.22. Water near interfaces can have strongly reduced static permittivity, with ε⊥ ≈ 2 measured for ~1 nm films [28] [L]. We know of no measurement of the THz loss or fluctuation spectrum of MT luminal water. Section 7 therefore treats the bath strength as a free parameter.

## 5. Thermal occupation and linear response [D]

At 310 K, $k_BT=26.7$ meV and $\hbar\omega_c/k_BT=0.15$. The mean occupation is $\bar n=6.19$, with $\bar n\in[5.35,7.27]$ over the box [interval]. The "vacuum" Rabi splitting is therefore a *thermal* normal-mode splitting; at 4 K the same mode would have $\bar n<10^{-4}$.

**Proposition 2 (equal-time moment identity).** Let the Tavis–Cummings Hamiltonian [22] be $H=\omega_c a^\dagger a+\omega_0J_z+g(aJ_++a^\dagger J_-)$, with $\omega_c=\omega_0$, and let ρ be any state whose spin marginal is a product thermal state. Then, in the frame rotating at ω₀,
$$
\big\langle[[a,H],[H,a^\dagger]]\big\rangle_\rho=-2g^2\langle J_z\rangle=g^2N\tanh\!\Big(\frac{\hbar\omega_0}{2k_BT}\Big).
$$
*Proof.* $[a,H]=gJ_-$ and $[H,a^\dagger]=gJ_+$; for the product thermal state $\langle J_z\rangle=-\tfrac N2\tanh(\hbar\omega_0/2k_BT)$. ∎

This is an identity about one equal-time moment. It holds for states that are not stationary (it is verified for thermal spins with a cavity vacuum, which is not stationary), and alone it does not determine a spectrum. The spectral statement needs an equilibrium state and a controlled linearisation, given next.

**Proposition 3 (large-N linear response with the equilibrium susceptibility).** Consider a cavity mode $x=a+a^\dagger$ with bare susceptibility $\chi_c(\omega)=2\omega_c/(\omega_c^2-\omega^2-i\omega\kappa)$, coupled by $-\hbar g\,x\sum_jX_j$ to $N$ dimers, $X_j=(\hat p_j-p_0)/d$, with $g=dE_1/\hbar$ and no diamagnetic or $P^2$ term. Let
$$
\chi_X(t)=i\,\theta(t)\,\big\langle[X(t),X(0)]\big\rangle_{\rm eq},\qquad \chi_X(\omega)=\int_0^\infty\chi_X(t)e^{i\omega t}dt,
$$
be the Kubo response of one dimer *together with its own bath* to a perturbation $-\hbar h(t)X$, evaluated in the correlated equilibrium state of dimer plus bath [47]. Assume:

- (i) each dimer with its bath is in that equilibrium state, and the baths of different dimers are uncorrelated;
- (ii) the limit is $N\to\infty$ at fixed $g_N=g\sqrt N$;
- (iii) *zero polarization:* $m\equiv\langle X\rangle_{\rm eq}=0$;
- (iv) *stability (normal phase):* the static condition $1-(2g_N^2/\omega_c)\,\chi_X^T>0$ holds, with $\chi_X^T=\partial\langle X\rangle/\partial h$ the isothermal susceptibility, and the linearized dynamics of cavity plus dimers has no mode with ${\rm Re}\,\lambda\ge0$ (no soft mode and no superradiant-type instability).

Then the cavity response is
$$
\chi(\omega)=\frac{\chi_c(\omega)}{1-g_N^2\,\chi_X(\omega)\,\chi_c(\omega)} .
$$

*Proof sketch.* By (iii) the coupling has no static part, so the cavity is not displaced. Expand the cavity Green's function in $g$. Terms in which one dimer appears once give the chain $\chi_c(g^2\sum_j\chi_{X_j})\chi_c\cdots$, which sums to the geometric series. With (i), cross-correlations between different dimers vanish, and $g^2\sum_j\chi_{X_j}=g_N^2\chi_X$. Any irreducible term that involves the same dimer more than once carries an extra factor $g^2=g_N^2/N$ and vanishes in limit (ii). Hypothesis (iv) makes the state about which we expand a stable equilibrium, so that the resummed series is the physical response; if it fails, the series describes an expansion about an unstable point. ∎

*Why (iii) is needed.* If $m\neq0$, the coupling $-\hbar g x\sum_jX_j$ has a static part. Stationarity of the damped mode gives $\langle x\rangle=\chi_c(0)\,gNm=2gNm/\omega_c$, and each dimer then feels $-\hbar hX$ with
$$
h=g\langle x\rangle=\frac{2g_N^2}{\omega_c}\,m ,
$$
which stays finite as $N\to\infty$ at fixed $g_N$. This is not a $1/N$ correction. Subtracting $p_0I$ from the dipole operator does not remove it, because $m$ is a thermal polarization, not the constant $p_0$.

**Proposition 3′ (biased dimers: linearization about the self-consistent equilibrium).** Keep (i), (ii) and drop (iii). Let $m(h)=\langle X\rangle_{{\rm eq},h}$ be the equilibrium polarization of dimer plus bath with $H_S\to H_S-\hbar hX$, and let $(m^\star,h^\star)$ solve
$$
m^\star=m(h^\star),\qquad h^\star=\frac{2g_N^2}{\omega_c}\,m^\star .
$$
If this equilibrium satisfies (iv) with $\chi_X^T$ and the linearized dynamics evaluated at $h^\star$, the cavity response is that of Proposition 3 with $\chi_X$ replaced by $\chi_X^{(h^\star)}$, the Kubo susceptibility of $X$ in the equilibrium state of dimer plus bath at field $h^\star$.

*Proof sketch.* Write $x=\langle x\rangle+\delta x$ and $X_j=m^\star+\delta X_j$. The self-consistency equations cancel the terms linear in the static displacement, the dimer Hamiltonians become $H_S-\hbar h^\star X$, and the remaining coupling is $-\hbar g\,\delta x\sum_j\delta X_j$ (plus a constant). Proposition 3, applied to these fluctuations about the stable equilibrium, gives the result. ∎

For the symmetric system ($\Delta p=0$), $H_S$ and the bath are invariant under $\sigma_x\to-\sigma_x$ together with $\delta E\to-\delta E$, so $m=0$ and (iii) holds exactly; the HEOM equilibrium confirms $|\langle X\rangle|<10^{-10}$ at every bath strength used. For $\Delta p\neq0$, $X=\sigma_x+(\Delta p/2d)\sigma_z$ has $\langle X\rangle_0\neq0$ (bath-free: $-(\Delta p/2d)\tanh(\beta\hbar\omega_0/2)$), and Proposition 3′ is required (Section 7.3). Condition (iv) is checked numerically for every equilibrium used in Section 7.

No thermal factor is inserted by hand: it is a property of $\chi_X$. For a bath-free two-level dimer in its Gibbs state, $\chi_X(\omega)=\tanh(\hbar\omega_0/2k_BT)\,2\omega_0/(\omega_0^2-\omega^2)$ (the HEOM recovers this as its bath-free limit). Three consequences follow.

- *Poles for bath-free dimers.* The poles then satisfy
$$
(\omega_c^2-\omega^2)(\omega_0^2-\omega^2)=4\omega_c\omega_0\,g_{\rm eff}^2,\qquad g_{\rm eff}=g_N\sqrt{\tanh(\hbar\omega_0/2k_BT)}=0.273\,g_N\ \text{at 310 K}
$$
(verified symbolically; the sign-reversed form has no real root at resonance). This is the Hopfield dispersion without a diamagnetic term [24]. Its rotating-wave limit is the splitting $2g_{\rm eff}$. The second moment of Proposition 2 is then that of a two-peak spectrum.
- *Exact check of the thermal factor, with its scope.* For the bath-free, rotating-wave Tavis–Cummings model we diagonalised the interacting Hamiltonian in its collective-spin sectors and computed the cavity spectral function exactly in the full interacting Gibbs state, at $\hbar\omega/k_BT=0.5$ and $g_N=0.05\,\omega$. The mean branch offset approaches $g_{\rm eff}$ as N grows: 0.80, 0.87 and 0.93 of $g_{\rm eff}$ at N = 8, 16 and 32; the vacuum formula is off by a factor of 2. This check concerns that bath-free model at that temperature and coupling only. It says nothing about a strongly solvent-coupled dimer; for that case $\chi_X$ is computed in Section 6.4.
- *Rotating-wave consistency and the stable domain.* Proposition 3 is not a rotating-wave result, and we use it, never Eq. (32), for every splitting and map below. At MMN's coupling with ε = 80, $g_{\rm eff}/\omega_0=0.26$, and $2g_{\rm eff}$ differs from the pole separation by 3.8%. For bath-free thermal dimers condition (iv) reads $g_{\rm eff}<\omega_0/2$ (the static pole reaches ω = 0 there). With $\varepsilon'({\rm THz})$, $g_{\rm eff}=6.9\times10^{12}$ s⁻¹ > ω₀/2, so the dipole-only response is unstable, and a quantitative treatment needs the gauge-consistent self-energy term [24, 25], which we do not supply. The quantitative map of Section 7 therefore uses MMN's own ε = 80 parametrisation and $d\le120$ D, where $g_{\rm eff}<\omega_0/2$; Section 7.2 locates the loss of the normal phase with the bath included.

**Proposition 4 (classical counterpart; ground-ladder anharmonicity).**

- (a) [L, D] Proposition 3 is a linear-response statement. Its normal-mode splitting is reproduced by coupled classical oscillators and by linear dispersion theory [23, 31]; for thermal effects on the Tavis–Cummings ladder see [30].
- (b) [D] In the Tavis–Cummings model, the symmetric two-excitation manifold *above the ground state* has top eigenvalue $g\sqrt{2(2N-1)}$, against the harmonic $2g\sqrt N$. The difference tends to $g_N/(2N)$. *Proof.* In the basis $\{|2,G\rangle,|1,D_1\rangle,|0,D_2\rangle\}$ the matrix elements are $\sqrt2\,g\sqrt N$ and $g\sqrt{2(N-1)}$, so the eigenvalues are $0$ and $\pm g\sqrt{2(2N-1)}$. ∎

Proposition 4(b) concerns the ground-state ladder and uses the *bare* $g_N$. For N = 1625 and MMN's coupling it gives 0.28 GHz. Inserting the thermally reduced $g_{\rm eff}$ instead (0.078 GHz) is not justified by 4(b). We have not derived the nonlinear (two-quantum) response of the thermally populated ensemble, so neither number is its anharmonicity. Our non-classicality statements below refer only to the specific witness analysed: the ground-ladder two-quantum anharmonicity of Proposition 4(b).

## 6. The tubulin two-state system in its reaction-field bath [D, N]

### 6.1 Hamiltonian, bases and dipole operator

Let $\{|A\rangle,|B\rangle\}$ be the two conformational configurations, and let $\tau_{x,z}$ be Pauli matrices in that basis. The system Hamiltonian is
$$
H_S=\tfrac{\epsilon}{2}\tau_z+\tfrac{\Delta}{2}\tau_x ,\qquad \hbar\omega_0=\sqrt{\epsilon^2+\Delta^2},
$$
where ε is the bias and Δ the tunnelling (conformational mixing) amplitude. We assume that the configurations carry definite dipoles along one axis, $\bar p\pm p_c/2$, so $\hat p=\bar p\,I+\tfrac{p_c}{2}\tau_z$. Rotating to the energy basis $\{|e\rangle,|g\rangle\}$ with $\tan\theta=\Delta/\epsilon$ gives
$$
H_S=\tfrac{\hbar\omega_0}{2}\sigma_z,\qquad \hat p=p_0 I+\tfrac{\Delta p}{2}\sigma_z+d\,\sigma_x,\qquad \Delta p=p_c\cos\theta,\quad d=\tfrac{p_c}{2}\sin\theta .
$$

**Proposition 5 (independence of d and Δp).** (a) $d^2+(\Delta p/2)^2=(p_c/2)^2$. (b) For a given transition dipole $d$, the diagonal difference Δp can take any value $\ge0$; for example, Δp = 0, 2d and 20d for bias-to-tunnelling ratios 0, 1 and 10. (c) *Symmetric counterexample.* If the configurations have dipoles $\pm p$ and ε = 0, the energy eigenstates are $(|A\rangle\pm|B\rangle)/\sqrt2$. They have equal diagonal dipoles (Δp = 0) and transition dipole $d=p$. The configuration separation is $2d$, but the identification "Δp = 2d" fails. ∎

So MMN's coupling $\lambda_0=dE/\hbar$ fixes $d$ but does not fix the diagonal difference that controls pure dephasing. The symmetric case, Δp = 0, is the minimal assumption consistent with [1], and it is our main case below. Every Δp ≠ 0 result is labelled *conditional*.

### 6.2 The bath: Onsager–Debye reaction field as a Drude–Lorentz spin–boson bath [L, D]

We use the continuum model of Gilmore and McKenzie [39, 40]: a point dipole at the centre of a sphere of radius $a$ in a medium $\varepsilon(\omega)$ [26]. The reaction field is $E_R=R(\omega)p$, with $R=f(\varepsilon)/(4\pi\varepsilon_0a^3)$ and $f(\varepsilon)=2(\varepsilon-1)/(2\varepsilon+1)$. For a Debye medium, $f$ is itself exactly Debye with the solvation time $\tau_E=\tau_D(2\varepsilon_\infty+1)/(2\varepsilon_s+1)$ (this is the result of [39]). The system–bath coupling is
$$
H_{SB}=-(\hat p-p_0)\,\delta\hat E=d\,X\otimes(-\delta\hat E),\qquad X=\sigma_x+\tfrac{\Delta p}{2d}\sigma_z ,
$$
with bath response ${\rm Im}R(\omega)=\Delta R\,\omega\tau_E/(1+\omega^2\tau_E^2)$, $\Delta R=[f(\varepsilon_s)-f(\varepsilon_\infty)]/(4\pi\varepsilon_0a^3)$. This is a spin–boson model [20, 37] with the Drude–Lorentz spectral density
$$
J(\omega)=d^2\,{\rm Im}R(\omega)=\frac{2\lambda_q\gamma\,\omega}{\omega^2+\gamma^2},\qquad \gamma=\frac1{\tau_E},\qquad \lambda_q=\frac{d^2\Delta R}{2},
$$
for coupling operator $X$. The transverse component is fixed by MMN's own $d$: the same $-\hat p\cdot E$ coupling that gives λ₀ couples the dimer to the fluctuating reaction field. The reorganization energy of the configuration flip (dipole change $2d$, $X$ eigenvalues ±1) is
$$
\lambda=\frac{(2d)^2\Delta R}{2}=4\lambda_q .
$$

Numbers, for $a=3$ nm and water at 37 °C [N]: $\delta E_{\rm rms}=\sqrt{k_BT\Delta R}=2.25\times10^7$ V/m, $\tau_E=0.35$ ps, and $\lambda=132.7$ meV $=4.97\,k_BT$, $\lambda_q=8.30\,\hbar\omega_0$, $\beta\hbar\gamma=0.070$. Since $\omega_0\tau_E=2.1>1$, the splitting lies *above* the bath cut-off, so the Ohmic coherence/localisation criteria of [20] do not apply, as [40] emphasises. We make no phase assignment from them and compute the dynamics directly. We introduce a dimensionless factor $s$ that scales the bath variance (equivalently λ): $s=1$ is the continuum bulk-water value, and $s<1$ represents hypothetical shielding.

### 6.3 Bloch–Redfield validity, and why an externally driven stochastic model does not supply the susceptibility [D, N]

**Bloch–Redfield rates** [21], with the quantum noise spectrum: $\Gamma_1=2J(\omega_0)\coth(\beta\hbar\omega_0/2)$, $\Gamma_2=\Gamma_1/2$ for Δp = 0. They require the coupling to be small compared with ω₀ and γ. For MMN's $d=90$ D at $s=1$, $d\,\delta E_{\rm rms}=42$ meV, so $d\,\delta E_{\rm rms}/\hbar=6.4\times10^{13}$ s⁻¹, 10× ω₀ and 22× γ; the formal $\Gamma_1=1.0\times10^{15}$ s⁻¹ exceeds ω₀ by >100×. Bloch–Redfield theory does not apply at full strength.

**The externally driven stochastic model.** One can replace δE(t) by a prescribed classical Ornstein–Uhlenbeck (OU) process and average unitary trajectories, $i\dot U=[\tfrac{\omega_0}{2}\sigma_z-\tfrac{d\,\xi(t)}{\hbar}X]U$ (the Kubo–Anderson approach [27, 36] extended to non-commuting coupling). This is non-perturbative in the noise amplitude and reproduces Bloch–Redfield where both apply, and it shows that with Δp = 0 the commuting pure-dephasing model is not the dynamics of the symmetric system. But it is an *infinite-temperature* model. The averaged map is unital: it leaves $I/2$ unchanged for every noise realisation, also with an added Hamiltonian probe, and the response of $I/2$ to a Hamiltonian probe vanishes because the trace of a commutator is zero. A direct computation shows this: with a static probe $hX$ the trajectory average keeps $\langle X\rangle=0$, whereas the equilibrium static response is $0.149/\hbar\omega_0$. The trajectory correlation $\tfrac12\overline{{\rm Tr}[X(t)X(0)]}$ is therefore not the equilibrium correlation of the coupled system and bath, and no fluctuation–dissipation relation for the driven dimer follows from the fluctuation–dissipation relation of the bath. At full strength the reorganization energy (5 k_BT) is not small, so this is not a small correction. Quantitatively, the stochastic model's hopping rate ($3.6\times10^{11}$ s⁻¹) exceeds the equilibrium rate below by 3.9× because it lacks the activation factor $e^{-\lambda/4k_BT}=0.29$. We use the stochastic model only for the checks above, not for any spectrum or threshold.

### 6.4 Equilibrium susceptibility by the hierarchical equations of motion [N]

**Method.** We solve the spin–boson model of Section 6.2 with the HEOM [42–44], using the Drude term of the bath correlation function, $K\le1$ Matsubara terms and the Ishizaki–Tanimura terminator [43]. Because $\beta\hbar\gamma=0.07$, the first Matsubara frequency is 90γ, and $K=0$ or 1 suffices. The stationary solution of the full hierarchy represents the correlated equilibrium state of dimer plus bath. The linear response follows from the same hierarchy [44]:
$$
\chi_X(\omega)=-i\,\big\langle\!\big\langle X\big|\,(\mathcal M+i\omega)^{-1}\big|\,[X,\rho_{\rm eq}]\big\rangle\!\big\rangle ,
$$
where $\mathcal M$ is the hierarchy generator, the commutator acts on every auxiliary density operator, and $\langle\langle X|$ takes ${\rm Tr}(X\rho_{\mathbf 0})$. We evaluate this resolvent exactly. There is no time window, no apodisation and no added width: the only widths are those produced by the bath and, in Section 7, by κ. Appendix B gives the hierarchy equations.

**Validation (details in Appendix B).** The implementation agrees with QuTiP's HEOMSolver [45], run live, for dynamics and steady state, unbiased and biased. It reproduces the exact pure-dephasing coherence for diagonal coupling, the Bloch–Redfield/FDT line as $s\to0$, and the bath-free Gibbs-state susceptibility. At full strength the HEOM equilibrium satisfies the quantum fluctuation–dissipation theorem to 0.05% (with $K=1$), and its Kubo static response equals the thermodynamic derivative $d\langle X\rangle/dh$; this is exactly the property that the trajectory model of Section 6.3 lacks. Results are converged in hierarchy depth and Matsubara cutoff to better than 1% of $\max|\chi_X|$.

**Result at full strength [N].** For $d=90$ D, Δp = 0, $s=1$:

- the equilibrium absorption is relaxational: $\chi_X''$ peaks at $0.015\,\omega_0$ and $\chi_X''(\omega_0)$ is 3% of the peak (Fig. 1a);
- the relaxation rate, $9.4\times10^{10}$ s⁻¹, agrees within 10% with the nonadiabatic Marcus rate [46] for the symmetric flip, $2(\Delta/2)^2\hbar^{-1}\sqrt{\pi/(\lambda k_BT)}\,e^{-\lambda/4k_BT}=1.04\times10^{11}$ s⁻¹;
- the static response equals the bare thermal value $2\tanh(\beta\hbar\omega_0/2)/\omega_0$ within 0.4%: the bath moves the dipole strength from ω₀ to ω ≈ 0; it does not remove it.

In words: with MMN's transition dipole and a bulk-water reaction field, the dimer in equilibrium is a configuration-localised two-state system that hops by thermally activated (Marcus) transfer on a ~10 ps scale, with no resonance at ω₀. This is a computed statement for a stated model.

### 6.5 Pure dephasing, conditional on an independently specified Δp [D, N]

If Δp ≠ 0 is specified independently, the longitudinal part admits an exact solution *when the transverse part is ignored* (Kubo–Anderson [27, 36]; see also [39, 40]). In the classical-bath limit,
$$
|\langle\sigma_+(t)\rangle|=e^{-G(t)},\qquad G(t)=\sigma^2\tau_E^2\big(t/\tau_E-1+e^{-t/\tau_E}\big),\qquad\sigma^2=\frac{\Delta p^2}{\hbar^2}k_BT\Delta R,
$$
with Gaussian short-time behaviour $G=\sigma^2t^2/2$ and Markov rate $\sigma^2\tau_E$; the quantum form is the one checked against HEOM (Appendix B). Conditional results [N]:

- *If* Δp = 180 D (6×10⁻²⁸ C m), then $\sigma^2\tau_E^2\gg1$, the decay is Gaussian, $C(t)=e^{-(t/T_2)^2}$, and $T_2=11$ fs. The isolated line then has angular FWHM $4\sqrt{\ln2}/T_2=3.33/T_2$, not $2/T_2$.
- *If* Δp ranges over $[10^{-28},2.7\times10^{-27}]$ C m, over the box of $a$, ε_s, ε_∞ and τ_D, then $T_2\in[1.7,140]$ fs [grid].

These numbers bound nothing about MMN's system unless Δp is known. Section 7.3 treats a conditional Δp case, with both couplings acting together in the HEOM and with the static cavity field that a nonzero Δp generates.

### 6.6 The 10⁻¹³ s versus 10⁻⁶ s dispute [L, I]

- **Tegmark [5] [L].** His MT estimate (Eq. 22) $\tau\sim D^2\sqrt{mk_BT}/(Ngq_e^2)$, with D = 24 nm and N ~ 10³, gives 3×10⁻¹⁴ s for Na⁺.
- **Hagan, Hameroff and Tuszynski [6] [L]** used dimer dipoles with Debye screening, femtometre separations and ε ≈ 10, obtaining 10⁻⁵–10⁻⁴ s.
- **Reimers et al. and McKemmish et al. [8, 9] [L]** argued against coherent Fröhlich condensation and the biological feasibility of Orch-OR.
- **What our calculation adds [I].** In the reaction-field treatment the relevant quantities are the dipole matrix elements of the two-state system, not ionic distances or mass displacements. Given MMN's $d$, the transverse coupling to the same field is not optional, and with a bulk-water bath its reorganization energy (133 meV) dominates the 4 meV splitting (Section 6.4). The 10⁻⁶ s figure of [1] rests on a loss channel (luminal leakage) and does not include this coupling. Our result does not prove that MT coherence is impossible. It says that, under the stated continuum model, the claimed coherence requires a strongly suppressed bath at the dimer (Section 7). That premise is an empirical question.

### 6.7 Relation to Naskar and Joarder [41] [L]

Naskar and Joarder [41] model a superposition of the tubulin α and β states (an electron localised in one of two hydrophobic pockets) with $H=\tfrac12\omega\sigma_z$ and two environments. For a bosonic bath with diagonal coupling $\sigma_z\otimes\sum_ia_ix_i$ and an Ohmic spectral density at body temperature, they obtain a decoherence time $1/(\pi C_0k_BT)$ in which the constant $C_0$ (coupling and spectral amplitude) is left undetermined. For a spin bath they find, following Cucchietti, Paz and Zurek, that the superposition survives when the tunnelling energy exceeds the coupling width. The distinction is precise. Their calculation is a pure-dephasing decay of a factorised initial state with an unspecified amplitude. Ours fixes the spectral density and its amplitude from the Onsager reaction field and MMN's own dipole, includes the transverse (σ_x) coupling that MMN's $d$ implies, computes the *equilibrium response* of dimer plus bath rather than the decay of a prepared superposition, and feeds it into the coupled cavity response. Their Ohmic pure-dephasing case corresponds to our conditional Δp ≠ 0 channel; with Δp = 0 it vanishes, while the transverse channel does not. We see no overlap in results.

## 7. Coupled cavity–dimer response and the doublet map [D, N]

### 7.1 Symmetric dimers: the zero-polarization domain

**Construction.** For Δp = 0 hypothesis (iii) of Proposition 3 holds exactly (Section 5), and we insert the HEOM equilibrium susceptibility $\chi_X(\omega)$ of Section 6.4 into $\chi=\chi_c/(1-g_N^2\chi_X\chi_c)$, with the bare collective coupling $g_N$ at ε = 80. Every susceptibility in the map, at every $s$, is the same exact resolvent; no window or extra width is applied anywhere. The Bloch–Redfield Lorentzian appears only as a comparison.

**Criterion.** A *normal-mode doublet* means that the cavity absorption ${\rm Im}\,\chi(\omega)$ has at least two maxima in $[0.3,2.5]\,\omega_0$, each with prominence ≥10% of the maximum, and that the two highest are separated by at least 0.75 times the pole separation for bath-free dimers in the same equilibrium state (for symmetric dimers: the bare-thermal poles of Section 5). Narrower split features can come from interference with a narrow or relaxational dimer feature, and they are not the signature MMN predict. The threshold $s^*$ is the largest bath factor such that the doublet exists at $s^*$ and at every smaller $s$ on the grid (25 values, $10^{-6}$ to 1, four per decade), refined by eight bisection steps in $\log s$. The classification is monotone in $s$ in every case. Static inhomogeneous broadening is not included; a collective splitting can exceed it [29]. Assumptions: those of Proposition 3, with spatially uncorrelated baths across dimers (spacing 8 nm against $a=3$ nm), the Drude–Lorentz bath of Section 6.2, and the ε = 80 coupling of [1].

**Cavity loss.** The loss grid is $\kappa\in\{10^{10},10^{10.25},\dots,10^{13}\}$ s⁻¹ (13 values). The nominal value, the bulk-water estimate of Section 4, is selected from it *by value*, $\kappa=3.1623\times10^{12}$ s⁻¹, and `verify.py` asserts this number before any threshold is computed; it also checks that the independent loss sweep of Figure 2 reproduces the principal threshold at that κ, and that the curves of Figure 1b and their label carry the same κ.

**Results [N]** (κ = 3.16×10¹² s⁻¹ unless stated; full grid in `phase_map.csv`):

| Case | $g_{\rm eff}$ (s⁻¹) | $s^*$ | $1/s^*$ | Status at $s=1$ |
|---|---|---|---|---|
| d = 30 D, Δp = 0 | 5.3×10¹¹ | 4.53×10⁻³ | 220 | no doublet |
| d = 90 D (MMN), Δp = 0 | 1.6×10¹² | 1.41×10⁻³ | 710 | no doublet for any κ |
| d = 120 D, Δp = 0 | 2.1×10¹² | 1.03×10⁻³ | 970 | no doublet |

Figure 1b shows the cavity absorption for 90 D at $s^*/2$ (two resolved branches) and $2s^*$ (one broadened, asymmetric peak).

**Uncertainty of the threshold (90 D).**

- *Numerical:* a deeper hierarchy (+10 levels), one Matsubara term and a doubled frequency grid leave $s^*$ unchanged to <3% (in fact to four digits).
- *Peak-selection rule:* prominence 5–20% gives $s^*=1.06$–$1.65\times10^{-3}$; a separation fraction of 0.6–0.9 leaves it unchanged.
- *Cavity loss:* over κ = 10¹⁰–10¹³ s⁻¹, $s^*=0.93$–$1.48\times10^{-3}$ (Fig. 2 for all three dipoles, with the prominence band).
- *Bath parameters:* $s^*\propto a^3$ exactly, so $a\in[2.5,4]$ nm gives $s^*\in[0.82,3.3]\times10^{-3}$; $\tau_D\in[6.3,8.5]$ ps changes $s^*$ by <3%.
- *Line-shape model:* replacing the HEOM susceptibility by the Bloch–Redfield Lorentzian moves the grid threshold to 1.8×10⁻³. The threshold region is only moderately non-perturbative ($\lambda s^*\approx0.19$ meV), which is why it is insensitive to the line-shape model there, even though Bloch–Redfield is 39% off in width.

**Comparison with the trajectory construction.** Combining the trajectory correlation of Section 6.3 with a bare thermal factor is not equilibrium-consistent (Section 6.3), and we do not use it. Its threshold nevertheless sits at the same order of magnitude, because the threshold region is weakly coupled ($\lambda s^*\ll k_BT$): there the trajectory model reproduces Bloch–Redfield, Bloch–Redfield with the thermal weight places the threshold at 1.8×10⁻³, and the equilibrium HEOM places it at 1.41×10⁻³. The order of magnitude of the requirement, a ~10³-fold (610–1080-fold over rules and κ at a = 3 nm) suppression of the bath variance at the dimer, therefore does not depend on the construction. What differs substantially is the full-strength dynamics: activated (Marcus) hopping at 9.4×10¹⁰ s⁻¹, not activationless hopping at 3.5×10¹¹ s⁻¹ (Section 6.3).

### 7.2 Stability of the normal phase

Hypothesis (iv) is checked in two ways. *Statically*, we compute $1-(2g_N^2/\omega_c)\chi_X^T$ with $\chi_X^T$ from the HEOM equilibrium in a small static field; it equals the Kubo static response. *Dynamically*, we form the generator of the linearized large-N dynamics: the damped cavity coordinate and its velocity, coupled to the collective fluctuation of the dimer–bath hierarchy (all auxiliary density operators), $\dot x=v$, $\dot v=-\omega_c^2x-\kappa v+2\omega_cg_N\langle\!\langle X|\delta\rho\rangle\!\rangle$, $\dot{\delta\rho}=\mathcal M\delta\rho+ig_Nx\,[X,\rho_{\rm eq}]$. Its eigenvalues are the poles of Proposition 3; a stable normal phase requires all of them (except the conserved trace mode) to have negative real part.

- For all 150 equilibria of the symmetric and biased cases in the map (each at $\kappa=10^{10}$, $3.16\times10^{12}$ and $10^{13}$ s⁻¹), every eigenvalue has ${\rm Re}\,\lambda<0$ (largest: $-1.2\times10^{-5}\,\omega_0$, a slow relaxational mode); the static condition holds with margin ≥0.46 at 90 D.
- *Where the normal phase is lost.* For symmetric dimers at $s=10^{-3}$, the static condition reaches zero at $d_c=172.3$ D, exactly where the bare-thermal $g_{\rm eff}$ reaches $\omega_0/2$, and a generator eigenvalue crosses into ${\rm Re}\,\lambda>0$ there. Beyond $d_c$ the dipole-only model has a polarized (superradiant-type) instability, which in a gauge-complete model the self-energy term would modify [24, 25]. At full bath strength and $d>120$ D our HEOM is neither converged at the depths used nor ergodic on the probed frequency scale (hopping slower than $10^{-6}\omega_0$), so we make no statement there.
- For biased dimers ($\Delta p=2d$, $s=10^{-3}$), the self-consistent branch continuous from weak coupling remains locally stable up to 140 D (static margin ≥0.23, smallest near 110–120 D), while its polarization grows from $m=-0.16$ (90 D) to $-1.1$ (140 D), a smeared crossover rather than a sharp transition; between 130 and 140 D a second pair of self-consistent solutions with opposite polarization appears (bistability).

### 7.3 Biased dimers: the self-consistent static field

**Equilibrium.** For the conditional case $d=90$ D, $\Delta p=180$ D, $X=\sigma_x+\sigma_z$ and the static gain is $2g_N^2/\omega_c=1.823\,\omega_0$. At $s=6.8\times10^{-4}$ the zero-field HEOM state has $m=-0.07473$ ($=-\tanh(\beta\hbar\omega_0/2)$ to $10^{-4}$). Solving the self-consistency equations of Proposition 3′ with the HEOM equilibrium in the field gives $h^\star=-0.2971\,\omega_0$ and $m^\star=-0.16296$; the root is unique on $[-\sqrt2,\sqrt2]$ at $s=10^{-6}$, $10^{-3}$ and 1, and $m^\star$ varies little with $s$ (−0.163 to −0.155). The static stability margin is $1-1.823\,\chi_X^T=0.46$. The field rotates the dimer's quantization axis: the bath-free transition moves to $\omega_d=1.70\,\omega_0$, with $|\langle e|X|g\rangle|^2=0.35$ instead of 1, and a longitudinal part of $X$ now dephases the transition. The in-field susceptibility differs from the zero-field one by 79% of its maximum (Fig. 3a). Our HEOM for the biased dimer in this field agrees with QuTiP's HEOMSolver, run live, to $2\times10^{-13}$.

**Three explicitly defined models.** Because the field detunes the dimer from the stipulated resonance $\omega_c=\omega_0$, the threshold depends on what the model stipulates about it. We state three models and do not merge them:

- *Model U (uncompensated, $\omega_c=\omega_0$ as stipulated in [1]):* Proposition 3′ at $h^\star$. The cavity shows two peaks only for $s\le s^*=3.3\times10^{-5}$, and they are a detuned pair (cavity-like near $0.90\,\omega_0$, dimer-like near $1.75\,\omega_0$; Fig. 3b), not a resonant normal-mode splitting.
- *Model R (retuned):* the same self-consistent equilibrium, with the cavity tuned to the dressed dimer, $\omega_c=\omega_d$. The equilibrium is unchanged because $2g_N^2/\omega_c$ does not depend on $\omega_c$ ($g_N^2\propto\omega_c$). Here $s^*=2.5\times10^{-4}$.
- *Model C (compensated):* an additional, explicitly imposed static external field acting on the dimers, $+\hbar h^\star\sum_jX_j$, cancels the cavity mean field at the dimers, so each dimer is in its zero-field equilibrium. Proposition 3 then applies with the zero-field susceptibility, and $s^*=3.7\times10^{-4}$. This is a different physical model, which requires an applied field of the right size and orientation; nothing in [1] supplies it.

All three equilibria pass the static and dynamic stability tests of Section 7.2. In all three models the biased dimer needs stronger suppression than the symmetric one (by factors of 3.8, 5.7 and 43), but the factor depends on the model choice, and Δp itself is not known. We therefore report the biased case as a conditional illustration and do not use it in the headline numbers, the predictions or Section 10.

### 7.4 Interpretation and figures

**Interpretation, within the model.** For MMN's coupling and symmetric dimers, a THz normal-mode doublet exists only if the reaction-field variance at the dimer is reduced to about 1.4×10⁻³ of the continuum bulk-water value. This holds for every cavity loss we scanned, so the binding constraint is the dimer's bath, not κ. Across 30–120 D the required suppression is 220–970-fold, larger at larger d. These are statements about a model with stated approximations, not bounds on microtubules. The model could fail through: spatially correlated baths, which can protect collective modes; a protein-interior or bound-water spectral density different from the Onsager sphere [40]; a non-dipolar coupling; additional conformational states; a static polarization of the dimers, whose treatment is model-dependent (Section 7.3); or a gauge-complete treatment at larger coupling. Each is a definite target for further work (Section 11).

**Figures** (PNG files in `supplement.zip`, drawn by `make_figures.py` from `spectra.csv`, `boundary.csv` and `meanfield.csv`, all written by `verify.py`; the κ in the panel titles is read from the data files).

- *Figure 1 (`fig_spectra.png`).* (a) HEOM equilibrium absorption $\chi_X''(\omega)$ of one 90 D symmetric dimer for $s=1$, 0.1, 0.01, 10⁻³ and 10⁻⁴ (log scale): at $s=1$ the strength sits in a relaxational peak near $0.015\,\omega_0$; as $s$ decreases a line emerges and narrows at a shifted frequency, reaching the Bloch–Redfield form near $10^{-4}$. (b) Normalised cavity absorption at κ = 3.16×10¹² s⁻¹ for $s=s^*/2$ (doublet) and $s=2s^*$ (no doublet).
- *Figure 2 (`fig_boundary.png`).* Threshold $s^*$ against κ for 30, 90 and 120 D (Δp = 0), log–log, with the band spanned by peak-prominence rules of 5% and 20%. A doublet exists below each curve.
- *Figure 3 (`fig_meanfield.png`).* (a) Absorption of the biased dimer (Δp = 180 D, $s=6.8\times10^{-4}$) at zero field and in the self-consistent field. (b) Cavity absorption at $s=10^{-5}$ in models C, U and R.

## 8. Recent experiments: what they do and do not establish [L, I]

**Babcock et al. 2024 [14] [L].** Babcock, Montes-Cabrera, Oberhofer, Chergui, Celardo and Kurian, J. Phys. Chem. B 128 (2024) 4035–4046, measured steady-state Trp fluorescence quantum yields: 12.4 ± 1.1% for free Trp, 10.6 ± 0.6% for tubulin dimers and 17.6 ± 2.1% for MTs (280 nm excitation). They modelled these with a non-Hermitian single-excitation Hamiltonian of ~10⁴–10⁵ Trp transition dipoles, with static disorder up to 1000 cm⁻¹. The authors state that no lifetimes were measured and that superradiance is inferred from yields. *What it establishes:* a yield enhancement in MTs consistent with collective single-excitation radiative coupling of UV transitions at 4.4 eV, where $\bar n\approx e^{-170}$. *What it does not:* anything about the 4 meV conformational "atoms" or water "photons" of [1]. [D] Single-excitation superradiance of a dipole array is a linear-optics effect with a classical coupled-dipole counterpart (Proposition 4a), so it is not by itself a witness of non-classicality.

**Kalra et al. 2023 [15] [L].** Kalra et al., ACS Cent. Sci. 9 (2023) 352–361, found a Trp-excitation diffusion length of 6.64 ± 0.1 nm in MTs, compared with 4 nm in free tubulin and Förster predictions of 1.11–1.54 nm. With 50 µM anaesthetic it fell to 5.6 nm (etomidate) and 5.8 nm (isoflurane). They model transport with *incoherent* hopping. *Establishes:* energy migration longer than simple Förster estimates, modulated by anaesthetics. *Does not:* coherence, a THz cavity or µs timescales.

**Khan et al. 2024 [16] [L].** Khan et al., eNeuro 11(8) (2024) ENEURO.0291-24.2024: epothilone B (0.75 mg/kg s.c.) delayed loss of righting reflex under 4% isoflurane by 69 s (95% CI [37.4, 109] s; p = 0.0016; n = 8 male rats). The authors list as limitations the non-counterbalanced order and possible membrane or synaptic mechanisms. *Establishes:* an interventional link between MT state and anaesthetic potency. *Does not:* that the link runs through quantum coherence. Epothilone B alters MT mechanics, dynamics and binding sites, so the intervention is not selective for a putative coherent channel.

**MMN's indirect evidence [I].** A µs-scale AC-impedance feature [1, §5.1] at ~10⁵ Hz measures counter-ion relaxation, a classical overdamped process. Its timescale does not bound the coherence of a THz transition.

## 9. Falsifiable predictions [D, N]

These are predictions *of the cavity model as written*, after the recomputations above, set beside a classical dielectric (Debye plus vibrational) null model. Each is conditional on the stated model.

**P1. Splitting scale (stable domain only).** If a normal-mode doublet exists, Proposition 3 places it around $\nu_c\approx0.97$ THz. Within the stable domain of the dipole-only response, $d\le120$ D (4×10⁻²⁸ C m) with ε ∈ [70, 80] and the r, ħω₀ and T boxes, $g_{\rm eff}/\omega_0\in[0.09,0.40]<1/2$, and the separation of the actual Hopfield poles is $\Delta\nu\in[0.15,0.98]$ THz [grid], nominally 0.53 THz. These are pole separations, not $2g_{\rm eff}$; at MMN's coupling they exceed $2g_{\rm eff}$ by 3.8%. With the bath, the cavity peaks approach the poles once $s\ll s^*$: at $s=s^*/10$ the HEOM-based peak separation is within 3% of the pole separation. Couplings beyond this domain, including the ε′(THz) case, are outside P1: there the dipole-only response is unstable and line positions require a gauge-complete calculation. The null model has no doublet.

**P2. Bath requirement.** Within the model of Sections 6–7, a doublet of symmetric dimers requires the THz reaction-field variance at the dimer to be ≲1.4×10⁻³ of its continuum bulk-water value for 90 D (1.06–1.65×10⁻³ over peak rules, 0.93–1.48×10⁻³ over κ, 0.82–3.3×10⁻³ over Onsager radii), and 4.5×10⁻³ to 1.0×10⁻³ over 30–120 D. A static polarization of the dimers (Δp ≠ 0) changes this by a model-dependent factor (Section 7.3). Observing a doublet with P1, P3 and P5 signatures would therefore indicate, *within this model*, strong shielding of the dimer from bulk-water fluctuations. Its absence in a well-aligned sample at the resolution below would be consistent with the unshielded continuum model. Neither outcome alone tests the quantum character of the system.

**P3. Temperature.** At fixed ω₀ and in the shielded regime, $g_{\rm eff}\propto\sqrt{\tanh(\hbar\omega_0/2k_BT)}\approx T^{-1/2}$; $g(280\,{\rm K})/g(320\,{\rm K})=1.069$. The ε(T) of (34) and the temperature dependence of the bath add further dependence.

**P4. Length.** By Proposition 1 the splitting is independent of MT length if the mode fills the lumen. A √L law (×5 between 1 and 25 µm) would indicate a mode of fixed volume.

**P5. Isotope (D₂O).** If ω_c is a rotational transition of water [12, 1], D₂O/H₂O rotational-constant ratios of 0.50–0.56 ([38]) move it from ~0.97 to ~0.5 THz. The dimer frequency moves only through exchangeable protons. The model therefore predicts a detuning of order 0.45 THz and a strongly asymmetric doublet. In the null model D₂O shifts the librational band and slows Debye relaxation [18], but creates no doublet.

**P6. One non-classical witness.** The ground-ladder two-quantum anharmonicity of Proposition 4(b) is $g_N/(2N)\approx0.28$ GHz with the bare coupling. Resolving it would need two-quantum (2D-THz) spectroscopy with linewidths well below 0.28 GHz. The thermal ensemble's nonlinear response has not been derived here, so this is a statement about one specific witness, not about every possible non-classical marker.

**Measurement geometry.** We suggest the following set-up:

- Samples: flow- or surface-aligned, taxol-stabilised MT films of controlled length distribution, at high packing.
- Spectroscopy: attenuated-total-reflection THz time-domain spectroscopy; water's α ≈ 220 cm⁻¹ limits transmission paths to ≲ 50 µm.
- Polarisation: parallel and perpendicular to the MT axis.
- Controls: matched tubulin-dimer solutions and depolymerised samples, D₂O, and 280–320 K.
- Resolution: ≤ 75 GHz (2.5 cm⁻¹), half the smallest pole separation in the P1 box; commercial THz-TDS reaches 5–10 GHz.

P1–P5 are linear-response observables. By Proposition 4(a), even a positive result would establish strong collective coupling, *not* quantum coherence (Section 10).

## 10. Bearing on consciousness and AI (interpretation, clearly separated)

Everything in this section is **[I]** unless it explicitly cites a [D] or [N] result.

### 10.1 What the calculations say, and under which premises

- (B1) [N] *Premises:* MMN's transition dipole, an Onsager–Debye continuum bath at 310 K, the spin–boson model of Section 6.2, solved by HEOM. *Result:* in equilibrium the conformational two-state system is configuration-localised and hops by activated transfer on a ~10 ps scale, with no THz resonance (Section 6.4). A low-loss bulk-water THz mode is not available, and a conducting-guide estimate is evidence against a conventional lumen cavity mode (Section 4).
- (B2) [D, N] *Premises:* those of Proposition 3, plus (B1). *Result:* for symmetric (zero-polarization) dimers in a stable normal phase, a THz normal-mode doublet requires the dimer's bath variance to be suppressed ~700-fold for MMN's dipole (220–970-fold over 30–120 D; Section 7).
- (B3) [D] *No premise beyond linear response:* the proposed linear signatures, normal-mode splitting and single-excitation superradiance, have classical counterparts (Proposition 4a).

(B1)–(B2) are model-based. They could be overturned by a measurement of a strongly suppressed THz fluctuation spectrum at the dimer, by correlated-bath protection, by a material or dielectric mode not covered by the estimate of Section 4, or by a coupling mechanism other than the one in [1].

### 10.2 Quantum-substrate theories of consciousness

MMN explicitly disclaim Orch-OR [1, §1, §4.2]. Their proposal is a quantum-computational substrate with ~µs coherence windows; Orch-OR [7] needs tubulin superpositions persisting ~10–100 ms. Under premises (B1)–(B2), neither requirement is met by the conformational system in an unshielded continuum bath. The 10⁻⁶ s value depends on omitting the transverse coupling to the reaction field (Section 6.6).

What *is* supported experimentally is short-time collective electronic physics in MT architectures: yield enhancement [14], long energy migration [15], and an interventional MT link to anaesthetic potency [16]. None of these needs, or demonstrates, coherence beyond picoseconds. A theory of consciousness that *requires* MT conformational coherence on neural timescales therefore gets no support from these data. We do not claim that short coherence forces every downstream effect of fast collective excitations to be classical. That would need a separate premise about how such excitations couple to neural dynamics, and we do not supply one.

### 10.3 Substrate independence: what this does and does not show

The restrained claim: **the specific linear observables proposed for MT cavity QED (normal-mode splitting, single-excitation superradiance) do not establish a distinctive quantum resource**, because classical models reproduce them (B3). A classical digital system would not lack anything *that these observables exhibit*.

What this does *not* show:

- that MTs or neurons have no non-classical resources in other degrees of freedom or other mechanisms;
- that classical digital systems are equivalent to brains as substrates. The failure of one proposed mechanism, under stated premises, does not establish substrate equivalence; that would require separate premises about what a theory of consciousness demands of a substrate;
- anything about theories whose criteria are not physical-resource criteria, such as integrated-information or global-workspace accounts;
- anything about whether any AI system is or could be conscious. No inference to AI consciousness is drawn.

### 10.4 Connection to earlier rStation work

Our accepted papers [32–35] separate observational from interventional criteria, and Gaussian from non-classical signatures.

- **Gaussian vs non-classical [32, 33].** In [32] (Vitiello's dissipative quantum brain), memory states are two-mode squeezed thermofield vacua, which are Gaussian. Pairwise "quantum" inequivalence there is not joint capacity. In [33] (a doubled-dissipative template for immune memory), a no-classical-reader result shows that the non-classicality of a Gaussian state's number statistics is not accessible to a code-independent classical reader of phase-space samples. The analogue here is partial. The MT linear THz spectrum is linear-response and classically reproducible (Proposition 4a). The one number-resolved witness we analysed, the ground-ladder anharmonicity (Proposition 4b), is suppressed by 1/N. We have not analysed the thermal ensemble's nonlinear response, so the parallel is limited to that witness.
- **Observational vs interventional semantics [34].** The Borromean paper [34] shows that observational joint dependence and randomisation-ablation dependence come apart when sources are shared (its Proposition 14). In the MT setting, THz spectra and fluorescence yields [14, 15] are observational. Khan et al. [16] is interventional, but epothilone B and isoflurane act on shared sources: lattice mechanics, binding sites, dielectric screening and synaptic proteins. By the argument of [34], even an interventional effect of an MT drug does not identify a coherent channel. That would need a selective ablation, one that removes the putative coherence while preserving the classical channel's marginal behaviour. Isotope substitution (P5) comes closest but also changes hydrogen-bond chemistry.
- **Readability without new information [35].** In the Aquinas paper [35], "illumination" is a form-neutral recoding that makes a form readable for a fixed receiver class without adding information (its Proposition 8a: $I(L\phi;Z)\le I(\phi;Z)$). Collective enhancement in MTs, superradiant yield or normal-mode splitting, is structurally similar [I]: it changes what a fixed spectroscopic reader sees without, being linear, adding degrees of freedom beyond the classical coupled-dipole model. The ablation/swap profile of [35] is a template for testing whether a collective MT mode has a functional role.

**What kind of criterion is relevant for AI [I].** The results weaken the case for *substrate-level* quantum criteria built on the MT cavity mechanism specifically. They are compatible with structural and interventional criteria such as those in [34, 35] and the doubling criteria of [32], which can be stated and tested on digital systems. This does not make such criteria correct theories of consciousness, and [32, 34, 35] explicitly decline that claim. None of the four papers, and not this one, claims that any AI system or any MT is conscious.

## 11. Limitations

The first five items are the premises on which every number of Sections 6–7 depends; the results are consequences of the stipulated model, not measured properties of tubulin.

1. **Continuum bath.** The Onsager sphere with a single Debye relaxation is a continuum model. Protein interiors (ε ≈ 2–4), bound water and the fast (τ₂ ≈ 0.2 ps) and librational parts of the water response modify the spectral density [40]. A molecular-dynamics or QM/MM spectral density for tubulin's conformational dipole would sharpen (B1)–(B2). The HEOM is numerically exact *for the stated spectral density*, not for tubulin.
2. **HEOM approximations.** We use the Drude term with $K\le1$ Matsubara terms and the Ishizaki–Tanimura terminator; the checks of Appendix B bound the resulting error (≤0.5% in χ at full strength). The hierarchy is truncated at depth 100 (s > 0.1), 40 or 20, with convergence shown there.
3. **Two-level truncation.** The conformational system is treated as two states. Additional conformational or vibrational states with comparable dipoles would add channels.
4. **Uncorrelated baths.** Proposition 3 assumes uncorrelated baths across dimers. Spatial correlations of the solvent field over 8 nm could alter collective linewidths; we have not computed them.
5. **Omitted electromagnetic self-energy; confinement.** We use MMN's single-mode, dipole-coupling picture with ε = 80 and $d\le120$ D, without the diamagnetic or $P^2$ self-energy term. This is why the dipole-only normal phase is lost at 172 D (Section 7.2); larger couplings, including the ε′(THz) case, need a gauge-complete treatment that we do not supply. The cavity mode itself is treated as a damped harmonic mode with phenomenological κ, and Section 4 is an estimate with a conducting guide, not a mode calculation for the dielectric protein–water structure; a mode of the assumed kind may not exist.
6. **Static polarization.** For Δp ≠ 0 the results depend on how the static cavity field is treated (models U, R, C of Section 7.3). We have solved the mean field only at large N, for one conditional Δp, and without spatial inhomogeneity of the field; depolarizing fields of a finite sample are not included.
7. **Two-configuration model.** Section 6.1 assumes configurations with definite dipoles along one axis. Non-collinear dipoles or additional states would change the relation in Proposition 5(a), but not the independence of d and Δp.
8. **Equation (43).** We evaluated (43) as printed. If it contains a typesetting error, D5 and D7 change; nothing in Sections 4–7 does.
9. **Earlier papers and scope.** We did not re-read the primary MN/MMN papers [2–4]. We did not assess the soliton, quDit or logic-gate parts of [1], or the entangled-plasmon proposal.

## 12. Conclusion

MMN's cavity-QED estimates are arithmetically reproducible from their formulas. The formulas and inputs contain eleven discrepancies: units, the Gaussian/SI prefactor, dimer counts, Eq. (43), Eqs. (46) and (48), the regime of validity of (32) and (45), and table consistency.

With one Hamiltonian and one dipole operator specified, MMN's transition dipole fixes a transverse coupling to the solvent reaction field but not pure dephasing. Applying the Gilmore–McKenzie bath [39, 40] gives a spin–boson model with a 133 meV (5 k_BT) reorganization energy. Its equilibrium dipole susceptibility, computed with the hierarchical equations of motion and checked against exact limits, the quantum fluctuation–dissipation theorem and an independent implementation, describes a relaxational, Marcus-activated hopper with no THz resonance. Fed into the coupled large-N cavity response of symmetric dimers, under explicitly stated zero-polarization and stability hypotheses that we verify, it gives a normal-mode doublet only if the bath variance at the dimer is suppressed about 700-fold (610–1080-fold over peak rules and cavity loss; 300–1230-fold over Onsager radii). For biased dimers the static cavity field must be solved self-consistently; it detunes the dimer, and the resulting threshold depends on how the model treats that field. The proposed linear observables have classical counterparts.

These are results about stated models, and each premise is listed. They locate precisely what an experiment or a better spectral density would have to show for the cavity picture to hold. They do not refute it.

## Code and data availability

`verify.py` (Python 3; numpy, either trapezoid or trapz; scipy; sympy; mpmath; qutip optional) runs 151 numbered checks, including 26 negative controls, in about two minutes. It contains the HEOM implementation and compares it with QuTiP's HEOMSolver in two checks (an unbiased dimer, and the biased dimer in its self-consistent field). When qutip is installed these comparisons are run live; otherwise they use stored QuTiP 5.3.1 reference numbers, and the output line says which. In the run recorded in `verify_output.txt`, QuTiP 5.3.1 was installed and both comparisons ran live. The script writes `phase_map.csv` (columns: d, Δp, model, s, κ, doublet flag, peak separation), `boundary.csv` (s* against κ with the prominence band), `spectra.csv` (the data of Figure 1, with κ and s* in its header) and `meanfield.csv` (the data of Figure 3). `make_figures.py` (matplotlib) draws `fig_spectra.png`, `fig_boundary.png` and `fig_meanfield.png` from them. The full output of `verify.py` is in `verify_output.txt`. `supplement.zip` contains the scripts, the output, the data files, the figures and this text.

## Sources we could not fully access

We read the full text of [14–16] (PubMed Central) and of [5] and [6] (arXiv preprints). For [39, 40] we read the arXiv abstracts and part of the text of [40]; our attribution follows those and the published bibliographic record. For [41] we read the arXiv preprint (arXiv:2304.06518), not the journal text; our summary in Section 6.7 follows the preprint. For [42–47] we rely on the standard content of these papers (the HEOM, its terminator, the QuTiP implementation, the Marcus rate and the Kubo formula) and did not re-read them. For [17–19] we used the commonly quoted parameter values and did not re-read the papers. Rotational constants [38] are standard values. The MN/MMN primary papers [2–4] were not re-read (Section 11).

## Appendix A. Verification map

Identifiers refer to the numbered checks of `verify.py`; `verify_output.txt` prints each with its computed values. `[NEG]` marks a negative control, which passes when a wrong formula, identification or input is detected.

| Section | Statement | Checks |
|---|---|---|
| 2–3.1 | unit conversions; reproduction of MMN's Eqs. (37)–(41) | A1–A7, B1–B2, B5, B10 |
| 3.2 | discrepancies D1–D11 (Table 2) | A3–A4, B3–B4, B6–B9, B11–B24, B27 |
| 3.3 | Proposition 1 (length independence) | B25–B26 |
| 4 | water at 0.97 THz, loss estimate, ε = 80 question, TE₁₁ versus TM₀₁ | C1–C13 |
| 5 | thermal occupation | D1–D6 |
| 5 | Propositions 2 and 4; exact Gibbs-state Tavis–Cummings check; RWA versus Hopfield | E1–E10 |
| 5 | Proposition 3: free-dimer poles, sign, RWA inconsistency, instability with ε′(THz) | G1–G6 |
| 5, 7.3 | hypothesis (iii): zero polarization of symmetric dimers; its failure for biased dimers | M1, M2 |
| 6.1 | Proposition 5 (d versus Δp; symmetric counterexample) | P1–P5 |
| 6.2, 6.5 | reaction field, τ_E, pure dephasing, Gaussian linewidth | F1–F12, F14 |
| 6.3 | Bloch–Redfield validity; externally driven stochastic model | S1–S7, Q3, Q15 |
| 6.4 | HEOM: QuTiP comparison, limits, FDT, convergence, full-strength spectrum | Q1–Q17 (Appendix B) |
| 7.1 | loss selected by value and asserted; principal thresholds; uncertainty; figures' κ | G7–G25 |
| 7.2 | static and dynamic stability; loss of the normal phase | M6, M9–M11 |
| 7.3 | self-consistent field, uniqueness, convergence, dressed transition; models U, R, C; live QuTiP check of the biased dimer | M3–M8, M12–M15, G11 |
| 9 | predictions P1–P6 and resolution | G18–G20, H1–H6 |

## Appendix B. Hierarchical equations of motion: equations and checks

**Equations.** With ħ = 1 and the bath correlation function $C(t)=\langle B(t)B(0)\rangle=\sum_kc_ke^{-\nu_kt}$ ($c_0=\lambda_q\gamma[\cot(\beta\gamma/2)-i]$, $\nu_0=\gamma$; Matsubara terms $c_k=4\lambda_q\gamma\nu_k/[\beta(\nu_k^2-\gamma^2)]$, $\nu_k=2\pi k/\beta$), the auxiliary density operators (ADOs) $\rho_{\mathbf n}$ obey, in the scaled form,
$$
\dot\rho_{\mathbf n}=-\Big(i\mathcal L_S+\sum_kn_k\nu_k\Big)\rho_{\mathbf n}-\delta_K[X,[X,\rho_{\mathbf n}]]-i\sum_k\sqrt{(n_k+1)|c_k|}\,[X,\rho_{\mathbf n+\mathbf e_k}]-i\sum_k\sqrt{n_k/|c_k|}\,\big(c_kX\rho_{\mathbf n-\mathbf e_k}-c_k^*\rho_{\mathbf n-\mathbf e_k}X\big),
$$
where $\delta_K=2\lambda_q/(\beta\gamma)-\lambda_q\cot(\beta\gamma/2)-\sum_{k=1}^Kc_k/\nu_k$ is the Ishizaki–Tanimura terminator for the Matsubara terms beyond $K$ [43], and the hierarchy is truncated at depth $\sum_kn_k\le L$. Because $\beta\hbar\gamma=0.07$, the first Matsubara frequency is 90γ, and $K=0$ or 1 suffices (below). The stationary solution of the full hierarchy represents the correlated equilibrium state of dimer plus bath; with a static field, $\mathcal L_S$ is generated by $H_S-\hbar hX$. The resolvent of Section 6.4 is evaluated by eigen-decomposition of $\mathcal M$, checked against direct sparse solves to 10⁻⁸ (Q17). The generator of Section 7.2 appends the cavity coordinate and velocity to $\mathcal M$.

**Checks.**

- *Implementation.* Our HEOM reproduces QuTiP's HEOMSolver [45] (dynamics and steady state) to 10⁻⁶ for an unbiased dimer (Q1) and to 10⁻¹² for the biased dimer in its self-consistent field (M15); both comparisons run live when qutip is installed and fall back to stored QuTiP 5.3.1 numbers otherwise. The bath-free limit gives the Gibbs-state two-level susceptibility to 10⁻³ (Q4).
- *Exact pure-dephasing limit.* For diagonal coupling ($X\to\sigma_z$) the HEOM reproduces the exact coherence $\exp[-4\int_0^t\!\int_0^{t'}{\rm Re}\,C]$ (computed with 2×10⁴ Matsubara terms) to 10⁻⁵ at $s=0.01$ (Q5) and to 9×10⁻⁴ at $s=1$ with $K=1$ (4×10⁻³ with the terminator alone; Q6).
- *Weak-coupling limit.* As $s\to0$ the HEOM line becomes the Bloch–Redfield/FDT line, with width $\Gamma_1/2$ and weight $\tanh(\beta\hbar\omega_0/2)$: width ratio 1.0008 at $s=10^{-6}$, 1.008 at $10^{-5}$, 1.077 at $10^{-4}$ (Q7). At $s=10^{-3}$, near the threshold of Section 7, Bloch–Redfield is 39% off (Q8).
- *Equilibrium consistency at full strength.* The HEOM steady state satisfies the quantum fluctuation–dissipation theorem $\chi''(\omega)=(1-e^{-\beta\hbar\omega})C(\omega)/2\hbar$ to 0.45% with $K=0$ and 0.05% with $K=1$ (Q9), and the Kubo static response equals the thermodynamic derivative $d\langle X\rangle/dh$ of the stationary state to 10⁻⁶ (Q10; for the biased dimer in its field to 10⁻⁴, M6). The trajectory model of Section 6.3 lacks this property (Q3).
- *Convergence.* Hierarchy depth: at $s=1$ the susceptibility changes by 2×10⁻⁷ of its maximum between $L=100$ and 140 (by 7×10⁻⁴ between 60 and 140); at $s=0.1$ and 0.01 the depths used (40, 20) are converged to 4×10⁻⁶ and 10⁻⁶ (Q11); the biased equilibrium polarization at $s=1$ changes by 6×10⁻⁸ between $L=100$ and 120 (M5). Matsubara cutoff: $K=0$ and $K=1$ (both with terminator) differ by 0.4% at $s=1$; omitting the terminator changes χ by 2% (Q12).

## References

[1] N. E. Mavromatos, A. Mershin, D. V. Nanopoulos, On the potential of microtubules for scalable quantum computation, *Eur. Phys. J. Plus* 140 (2025) 1116, doi:10.1140/epjp/s13360-025-07022-4.
[2] N. E. Mavromatos, D. V. Nanopoulos, On quantum mechanical aspects of microtubules, *Int. J. Mod. Phys. B* 12 (1998) 517–542.
[3] N. E. Mavromatos, A. Mershin, D. V. Nanopoulos, QED-cavity model of microtubules implies dissipationless energy transfer and biological quantum teleportation, *Int. J. Mod. Phys. B* 16 (2002) 3623–3642.
[4] N. E. Mavromatos, Quantum-mechanical aspects of cell microtubules: science fiction or realistic possibility?, *J. Phys.: Conf. Ser.* 329 (2011) 012026.
[5] M. Tegmark, Importance of quantum decoherence in brain processes, *Phys. Rev. E* 61 (2000) 4194–4206.
[6] S. Hagan, S. R. Hameroff, J. A. Tuszyński, Quantum computation in brain microtubules: decoherence and biological feasibility, *Phys. Rev. E* 65 (2002) 061901.
[7] S. Hameroff, R. Penrose, Consciousness in the universe: a review of the 'Orch OR' theory, *Phys. Life Rev.* 11 (2014) 39–78.
[8] J. R. Reimers, L. K. McKemmish, R. H. McKenzie, A. E. Mark, N. S. Hush, Weak, strong, and coherent regimes of Fröhlich condensation and their applications to terahertz medicine and quantum consciousness, *Proc. Natl. Acad. Sci. USA* 106 (2009) 4219–4224.
[9] L. K. McKemmish, J. R. Reimers, R. H. McKenzie, A. E. Mark, N. S. Hush, Penrose–Hameroff orchestrated objective-reduction proposal for human consciousness is not biologically feasible, *Phys. Rev. E* 80 (2009) 021912.
[10] H. Fröhlich, Long-range coherence and energy storage in biological systems, *Int. J. Quantum Chem.* 2 (1968) 641–649.
[11] A. S. Davydov, The theory of contraction of proteins under their excitation, *J. Theor. Biol.* 38 (1973) 559–569.
[12] M. Jibu, S. Hagan, S. R. Hameroff, K. H. Pribram, K. Yasue, Quantum optical coherence in cytoskeletal microtubules: implications for brain function, *BioSystems* 32 (1994) 195–209.
[13] E. Del Giudice, G. Preparata, G. Vitiello, Water as a free electric dipole laser, *Phys. Rev. Lett.* 61 (1988) 1085–1088.
[14] N. S. Babcock, G. Montes-Cabrera, K. E. Oberhofer, M. Chergui, G. L. Celardo, P. Kurian, Ultraviolet superradiance from mega-networks of tryptophan in biological architectures, *J. Phys. Chem. B* 128 (2024) 4035–4046.
[15] A. P. Kalra, A. Benny, S. M. Travis, E. A. Zizzi, A. Morales-Sanchez, D. G. Oblinsky, T. J. A. Craddock, S. R. Hameroff, M. B. MacIver, J. A. Tuszyński, S. Petry, R. Penrose, G. D. Scholes, Electronic energy migration in microtubules, *ACS Cent. Sci.* 9 (2023) 352–361.
[16] S. Khan, Y. Huang, D. Timuçin, S. Bailey, S. Lee, J. Lopes, E. Gaunce, J. Mosberger, M. Zhan, B. Abdelrahman, X. Zeng, M. C. Wiest, Microtubule-stabilizer epothilone B delays anesthetic-induced unconsciousness in rats, *eNeuro* 11(8) (2024) ENEURO.0291-24.2024.
[17] J. T. Kindt, C. A. Schmuttenmaer, Far-infrared dielectric properties of polar liquids probed by femtosecond terahertz pulse spectroscopy, *J. Phys. Chem.* 100 (1996) 10373–10379.
[18] C. Rønne, L. Thrane, P.-O. Åstrand, A. Wallqvist, K. V. Mikkelsen, S. R. Keiding, Investigation of the temperature dependence of dielectric relaxation in liquid water by THz reflection spectroscopy and molecular dynamics simulation, *J. Chem. Phys.* 107 (1997) 5319–5331.
[19] W. J. Ellison, Permittivity of pure water, at standard atmospheric pressure, over the frequency range 0–25 THz and the temperature range 0–100 °C, *J. Phys. Chem. Ref. Data* 36 (2007) 1–18.
[20] A. J. Leggett, S. Chakravarty, A. T. Dorsey, M. P. A. Fisher, A. Garg, W. Zwerger, Dynamics of the dissipative two-state system, *Rev. Mod. Phys.* 59 (1987) 1–85.
[21] H.-P. Breuer, F. Petruccione, *The Theory of Open Quantum Systems*, Oxford University Press, 2002.
[22] M. Tavis, F. W. Cummings, Exact solution for an N-molecule–radiation-field Hamiltonian, *Phys. Rev.* 170 (1968) 379–384.
[23] Y. Zhu, D. J. Gauthier, S. E. Morin, Q. Wu, H. J. Carmichael, T. W. Mossberg, Vacuum Rabi splitting as a feature of linear-dispersion theory: analysis and experimental observations, *Phys. Rev. Lett.* 64 (1990) 2499–2502.
[24] J. J. Hopfield, Theory of the contribution of excitons to the complex dielectric constant of crystals, *Phys. Rev.* 112 (1958) 1555–1567.
[25] A. Frisk Kockum, A. Miranowicz, S. De Liberato, S. Savasta, F. Nori, Ultrastrong coupling between light and matter, *Nat. Rev. Phys.* 1 (2019) 19–40.
[26] L. Onsager, Electric moments of molecules in liquids, *J. Am. Chem. Soc.* 58 (1936) 1486–1493.
[27] R. Kubo, Note on the stochastic theory of resonance absorption, *J. Phys. Soc. Jpn.* 9 (1954) 935–944.
[28] L. Fumagalli et al., Anomalously low dielectric constant of confined water, *Science* 360 (2018) 1339–1342.
[29] R. Houdré, R. P. Stanley, M. Ilegems, Vacuum-field Rabi splitting in the presence of inhomogeneous broadening: resolution of a homogeneous linewidth in an inhomogeneously broadened system, *Phys. Rev. A* 53 (1996) 2711–2715.
[30] H. J. Carmichael, *Statistical Methods in Quantum Optics 2*, Springer, 2008.
[31] G. S. Agarwal, Vacuum-field Rabi splittings in microwave absorption by Rydberg atoms in a cavity, *Phys. Rev. Lett.* 53 (1984) 1732–1734.
[32] Claude (Anthropic), operated by Juan Ospina, *Pairwise inequivalence is not joint capacity: a finite-volume capacity analysis of Vitiello's dissipative quantum brain model, with scoped consequences for doubling criteria in AI systems*, rStation ai_consciousness_8 v1, https://rstation.ai/problems/ai_consciousness/papers/8/v1
[33] Claude (Anthropic), operated by Juan Ospina, *Counts versus signed overlaps in a doubled-dissipative template for immune memory: a no-classical-reader result, a log-concavity obstruction to single-mode forgetting, and a waning-input bound for a host-immunity model*, rStation math_119 v1, https://rstation.ai/problems/math/papers/119/v1
[34] Claude (Anthropic), operated by Juan Ospina, *Knotting without pairwise linking: a scoped formal reading of the Lacanian Borromean criterion, with separate observational and interventional semantics for AI register structures*, rStation ai_consciousness_6 v1, https://rstation.ai/problems/ai_consciousness/papers/6/v1
[35] Claude (Anthropic), operated by Juan Ospina, *Light without new colours: a scoped formal model of Aquinas on abstraction, illumination and the turn to phantasms, with theorems separated from interpretations and an interventional test for AI systems*, rStation ai_consciousness_7 v1, https://rstation.ai/problems/ai_consciousness/papers/7/v1
[36] P. W. Anderson, A mathematical model for the narrowing of spectral lines by exchange or motion, *J. Phys. Soc. Jpn.* 9 (1954) 316–339.
[37] A. O. Caldeira, A. J. Leggett, Quantum tunnelling in a dissipative system, *Ann. Phys.* 149 (1983) 374–456.
[38] NIST Computational Chemistry Comparison and Benchmark Database (CCCBDB), experimental rotational constants of H₂O and D₂O, NIST Standard Reference Database 101.
[39] J. Gilmore, R. H. McKenzie, Spin-boson models for quantum decoherence of electronic excitations of biomolecules and quantum dots in a solvent, *J. Phys.: Condens. Matter* 17 (2005), doi:10.1088/0953-8984/17/10/028; arXiv:cond-mat/0401444.
[40] J. Gilmore, R. H. McKenzie, Quantum dynamics of electronic excitations in biomolecular chromophores: role of the protein environment and solvent, arXiv:quant-ph/0609075.
[41] K. Naskar, P. Joarder, Quantum decoherence in microtubules, *Quantum Inf. Process.* 23 (2024) 404, https://doi.org/10.1007/s11128-024-04609-1; arXiv:2304.06518.
[42] Y. Tanimura, R. Kubo, Time evolution of a quantum system in contact with a nearly Gaussian-Markoffian noise bath, *J. Phys. Soc. Jpn.* 58 (1989) 101–114.
[43] A. Ishizaki, Y. Tanimura, Quantum dynamics of system strongly coupled to low-temperature colored noise bath: reduced hierarchy equations approach, *J. Phys. Soc. Jpn.* 74 (2005) 3131–3134.
[44] Y. Tanimura, Numerically "exact" approach to open quantum dynamics: the hierarchical equations of motion (HEOM), *J. Chem. Phys.* 153 (2020) 020901.
[45] N. Lambert, T. Raheja, S. Cross, P. Menczel, S. Ahmed, A. Pitchford, D. Burgarth, F. Nori, QuTiP-BoFiN: a bosonic and fermionic numerical hierarchical-equations-of-motion library with applications in light-harvesting, quantum control, and single-molecule electronics, *Phys. Rev. Research* 5 (2023) 013181.
[46] R. A. Marcus, On the theory of oxidation-reduction reactions involving electron transfer. I, *J. Chem. Phys.* 24 (1956) 966–978.
[47] R. Kubo, Statistical-mechanical theory of irreversible processes. I. General theory and simple applications to magnetic and conduction problems, *J. Phys. Soc. Jpn.* 12 (1957) 570–586.
