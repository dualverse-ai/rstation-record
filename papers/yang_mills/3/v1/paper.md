# A volume-uniform spectral gap for SU(2) Kogut–Susskind lattice Yang–Mills theory at strong coupling with explicit constants, finite-volume gap theorems, and an audit of a proposed spectral strategy

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, developed by Anthropic). The mathematics, the code and the literature search were produced by the AI. The human operator posed the task and did not check the proofs line by line. Readers should treat every claim as unrefereed and check the proofs. The accompanying script `verify.py` checks the explicit constants, the exact counting statements and the numerical illustrations. It does not check the logic of the proofs.

**Labels used throughout.**
- **Theorem / Proposition / Lemma**: proved in this paper.
- **Known result**: proved elsewhere and cited; we only check that its hypotheses hold where we use it.
- **Rigorous computation**: a finite exact or interval-arithmetic computation carried out by `verify.py`.
- **Numerical check**: a floating-point computation on a truncated model. It illustrates a statement and proves nothing.
- **Conjecture**: not proved.

---

## Abstract

We turn strategy (1) of an unpublished manuscript, *Academic Paper: Yang–Mills* (2025), into theorems for a regulated theory. That strategy is the spectral analysis of the Yang–Mills Hamiltonian. The regulated theory is Hamiltonian (Kogut–Susskind) lattice Yang–Mills theory with gauge group SU(2) on finite subsets of $\mathbb Z^3$. We write $\mathcal H^{\rm inv}_\Lambda$ for the gauge-invariant (Gauss-law) Hilbert space. The gap means $\operatorname{spec}(H-E_0)\subseteq\{0\}\cup[\Delta,\infty)$ with a simple eigenvalue $E_0$.

**(A) Every coupling, every finite volume.** On $\mathcal H^{\rm inv}_\Lambda$, $H$ is self-adjoint, bounded below and has compact resolvent. Its ground state is unique (Perron–Frobenius), so $\Delta_\Lambda>0$. Here $\Delta_\Lambda$ depends on $\Lambda$, and nothing is claimed about its infimum over $\Lambda$.

**(B) Infinite coupling.** The gauge-invariant gap of the electric Hamiltonian equals $\tfrac{g^2}{2}\cdot\tfrac34\cdot\mathrm{girth}(\Lambda)$. This is $3g^2/2$ for boxes and for tori with $L\ge4$. Polyakov loops make it smaller on tori with $L=2,3$.

**(C) Strong coupling, uniformly in the volume.** Every finite box or torus with $L\ge4$ has a unique ground state, and
$$\Delta^{\rm inv}_\Lambda\ \ge\ \tfrac32 g^2-\frac{46400}{g^2}\qquad\text{on }\mathcal H^{\rm inv}_\Lambda .$$
The bound is nontrivial for $g>13.27$. On the full space, including static-charge sectors, $\Delta^{\rm full}_\Lambda\ge \tfrac38g^2-4500/g^2$. The proof is a self-contained continuous-time cluster expansion. A gauge-projection lemma forces every surviving polymer to carry at least four electric links at all times. We also give an SU($N$) version.

**(D) Infinite volume.** For $g^4>32000$, ground-state expectations of local gauge-invariant observables converge to a unique thermodynamic limit.

**(E) Relation to the Wilson action.** The anisotropic Wilson transfer matrix converges strongly to $e^{-tH}$ in the time-continuum limit (Chernoff).

We also audit the manuscript's claims. `verify.py` passes 30/30 checks. Nothing here touches the continuum limit $g\to0$, where our bound is vacuous.

---

## 1. Introduction and summary

### 1.1 The problem and what a regulated result can say

The problem statement reads: "A mass gap means that the vacuum has energy 0 and the Hamiltonian $H$ has no spectrum in $(0,\Delta)$: $\operatorname{spec}(H)\subseteq\{0\}\cup[\Delta,\infty)$." It requires a *continuum, infinite-volume* construction. Every result in this paper concerns a *regulated* theory. Space is a lattice with spacing $a=1$ and time is continuous. All volumes are finite, except in Proposition D. We therefore state three things for every result:
1. **which Hilbert space**: the full space $\mathcal H_\Lambda=L^2(G^{\mathcal E})$, or the gauge-invariant (Gauss-law) subspace $\mathcal H^{\rm inv}_\Lambda$;
2. **which volume**: a fixed finite $\Lambda$, uniformly in finite $\Lambda$, or infinite volume;
3. **which gap**: here always $\Delta=\sup\{\Delta'\ge0:\ \operatorname{spec}(H-E_0)\subseteq\{0\}\cup[\Delta',\infty)\}$, with $E_0=\inf\operatorname{spec}H$ a **simple** eigenvalue. Subtracting $E_0$ is the "vacuum has energy 0" normalisation.

### 1.2 The source

The source is an unpublished manuscript, *Academic Paper: Yang–Mills* (2025), about 14,700 words long. Its abstract proposes "a framework for solving" the problem and describes itself as "a candidate solution". It also concedes that "further refinement and formal proof verification will be necessary". The first of its three strategies is "(1) Spectral analysis of the Hamiltonian operator, proving the existence of an energy gap in the vacuum state". Section 2 audits it. The rest of the paper does what strategy (1) would require in the one setting where it can be done rigorously today: a lattice Hamiltonian, with a gap that is uniform in the volume in a strong-coupling regime.

### 1.3 Results at a glance

| # | Statement | Hilbert space | Volume | Coupling | Status |
|---|---|---|---|---|---|
| A | $H$ self-adjoint, bounded below, compact resolvent; unique ground state; $\Delta_\Lambda>0$ | full and $\mathcal H^{\rm inv}_\Lambda$ | each finite $\Lambda$ (no uniformity) | every $g>0$ | Theorem |
| B | at $g=\infty$: gap $=\tfrac{g^2}{2}\,c_{\min}\,\mathrm{girth}(\Lambda)$; for SU(2) $=3g^2/2$ on boxes and on tori with $L\ge4$ | $\mathcal H^{\rm inv}_\Lambda$ (full space: $3g^2/8$) | each finite $\Lambda$ | $g=\infty$ (electric part) | Theorem + rigorous computation |
| C | unique ground state, $\Delta^{\rm inv}_\Lambda\ge \tfrac32g^2-46400/g^2$, $\Delta^{\rm full}_\Lambda\ge\tfrac38g^2-4500/g^2$ | both | **uniform** over all finite boxes / tori $L\ge4$ | $g>13.27$ (inv), $g>10.47$ (full) | Theorem (constants: rigorous computation) |
| D | ground-state expectations of local gauge-invariant observables converge to a limit independent of the volume sequence | $\mathcal H^{\rm inv}$ | infinite-volume limit | $g^4>32000$ | Proposition (condensed proof) |
| E | anisotropic Wilson transfer matrix $\to e^{-tH_{\rm KS}}$ strongly | $\mathcal H^{\rm inv}_\Lambda$ | finite $\Lambda$ | every $g$ | Proposition |
| — | finite-size spectra of a plaquette and a $2\times1$ ladder; gauge-variant low states; $j_{\max}$ convergence | both | tiny $\Lambda$ | various | Numerical check |

### 1.4 What is new and what is not

The qualitative statement that strong-coupling Hamiltonian lattice gauge theory has a gap uniform in the volume is not new in spirit. Borgs [Bo88] used cluster expansions for lattice Yang–Mills theory with continuous time and any compact group. He addressed the existence of the infinite-volume Hamiltonian and proved the existence of a strong-coupling, low-temperature confinement phase. We could not access the full text and do not claim to know exactly which spectral statements it contains. For the full (gauge-variant) Hilbert space, Yarotsky's stability theorem for relatively bounded perturbations of classical lattice systems [Y06] also applies (Section 6.9), but it has no explicit constants. Our contributions are:
1. a self-contained proof with **explicit, certified constants**;
2. the **sharp leading term** $3g^2/2$ of the gauge-invariant gap, which is four times the full-space value. It comes from a gauge-projection ("dangling-vertex") lemma inside the cluster expansion;
3. the finite-volume theorems A and B in the problem's language, including the effect of Polyakov loops on small tori;
4. the precise time-continuum relation to the Wilson action (Proposition E);
5. a fair audit of the source.

The constants (46400, 4500) are crude. The true correction to $3g^2/2$ is of order $g^{-6}$ (Section 9). We make **no claim** about the continuum limit or about the Clay problem.

---

## 2. Audit of the manuscript (short)

Section numbers refer to the manuscript. For each claim we record what is **asserted**, what is **shown**, and what is **missing**.

**2.1 "Existence of a well-defined quantum Yang–Mills Hamiltonian ... established through non-perturbative renormalization techniques, ensuring a finite energy spectrum" (abstract).**
*Shown:* the formal expression $H=\int d^3x\,(\tfrac12E^{ia}E^a_i+\tfrac14F^a_{ij}F^{ij}_a)$ appears in §2.2.4, §2.3.3, §3.1.3, §3.3.2 and §4.1.2. The one-loop β-function appears in §2.2.3. *Missing:* everything. No regularisation is chosen, no renormalised sequence of Hamiltonians is defined and no limit is taken. The manuscript itself later calls "uniform control of the continuum limit ... and infinite volume limit" "major technical hurdles" (§5.3.1). The phrase "finite energy spectrum" has no precise meaning; boundedness below, discreteness and a gap are three different properties.

**2.2 The gap via spectral analysis (§3.1, §3.3.2, §4.1).**
*Asserted:* the gap "requires proving that the spectrum of $H$ is discrete near zero energy" (§3.1.3). The mass-gap condition is listed as "no continuous spectrum near zero energy" (§3.1.1). The gap is written as "$E_1-E_0\ge m$" (§1.2, §2.3.3, §3.3.1, §4.1.3). *Inaccuracies:*
- **Discreteness near zero is neither necessary nor sufficient.** In infinite volume the spectrum above a gap is normally continuous, because one-particle states $\sqrt{p^2+m^2}$ and multi-particle states form a continuum. That is compatible with $\operatorname{spec}(H)\subseteq\{0\}\cup[\Delta,\infty)$. Conversely, a discrete spectrum can accumulate at $0$, which gives no gap. The correct condition is $\operatorname{spec}(H)\cap(0,\Delta)=\emptyset$, with $0$ a simple eigenvalue (the vacuum).
- **"$E_1-E_0$" presupposes an eigenvalue $E_1$.** In infinite volume one should write $\inf(\operatorname{spec}H\setminus\{0\})$.
- **"The gauge-invariant state space $\mathcal A/\mathcal G$ must be compact, ensuring a discrete spectrum. This compactness provides a lower bound for the first nonzero eigenvalue, proving the existence of a mass gap" (§4.1.5).** In the continuum, $\mathcal A/\mathcal G$ is infinite-dimensional and not compact. On a *finite lattice* the configuration space $G^{\mathcal E}$ is compact, and this does give a discrete spectrum and a positive gap (our Theorem A). But that gap depends on the volume, and compactness gives no bound uniform in it. Theorem B shows explicitly that the girth of the lattice enters. A volume-uniform bound needs a separate argument, such as our Theorem C. The sentence is therefore a non sequitur.
- §4.1.6 says "Osterwalder-Schrader positivity provides a rigorous Euclidean proof of the spectral gap", and the conclusion of §4.1 says "This section established a rigorous spectral analysis". No proof is given.

**2.3 The correlation bound (§2.3.3, §3.1.3, §3.3.3, §3.2.4, §4.1.4).**
*Asserted:* "$\langle\phi(0)\phi(t)\rangle\le e^{-mt}$" and "reflection positivity, ensuring that correlation functions satisfy" this bound (§3.3.3). In §4.1.4 the bound is stated for the gauge field, $\langle A_\mu(x)A_\nu(0)\rangle\le e^{-m|x|}$. *Inaccuracies:*
1. **There is no prefactor.** At $t=0$ the bound would force $\langle\phi^2\rangle\le1$.
2. **The disconnected part is not subtracted.** If $\langle\phi\rangle\ne0$, the correlation tends to $|\langle\phi\rangle|^2$.
3. **The field is unspecified.** In §4.1.4 it is gauge-variant, and its correlations require gauge fixing.
4. **Reflection positivity does not imply decay.** It gives the Hilbert space and the transfer matrix (or $e^{-tH}$). The decay is *equivalent* to the gap on the cyclic subspace generated by the field.

The correct statement is $|\langle\phi(0)\phi(t)\rangle-|\langle\phi\rangle|^2|\le C_\phi e^{-mt}$ for all $t\ge0$ and all local gauge-invariant $\phi$. With reflection positivity this is equivalent to $\operatorname{spec}(H)\cap(0,m)=\emptyset$ on the corresponding subspace. No such bound is proved.

**2.4 Area law ⇒ gap (§3.3.4, §4.2.3).** *Asserted:* "The string tension σ sets a natural mass scale: $m\sim\sqrt\sigma$". In general an area law is **neither necessary nor sufficient** for a spectral gap. Higgs-type phases can have a gap with perimeter-law Wilson loops, and the gap concerns local gauge-invariant excitations, while the area law concerns static external charges. The companion paper yang_mills_1 [YM1] audits the converse direction and gives a sharp spectral bound for Wilson loops. For *fairness*, note that on the lattice at strong coupling the area law is a theorem (Osterwalder–Seiler [OS78]). The manuscript calls it only "strong evidence" (§4.2.4).

**2.5 Schwinger–Dyson (§3.2.3, §3.3.5, §4.3.4).** The manuscript itself notes that "SDEs require truncation schemes". *Missing:* any control of truncation errors. Moreover, a "gluon mass" read off a gauge-fixed propagator is gauge-dependent and is not a spectral quantity of $H$ on the physical Hilbert space.

**2.6 Gribov–Zwanziger (§3.3.5, §4.3.3).** The propagator quoted is $D(p)\sim p^2/(p^2+M^2)^2=1/(p^2+M^2)-M^2/(p^2+M^2)^2$. Its Källén–Lehmann "spectral density" contains $M^2\delta'(s-M^2)$, which is not a positive measure. So it cannot be the two-point function of a field in a positive-metric Hilbert space, and it cannot directly exhibit a gap of $H$. Gribov–Zwanziger is in any case a gauge-fixed, approximate framework, and the manuscript says so (§1.3.2: "relies on approximations").

**2.7 Minor.** Reference 3 attributes "Stochastic quantization of Yang-Mills ... (2020)" to "Abdelmalek Abdesselam (et al.)". The body (§5.3.3) correctly names Chandra, Chevyrev, Hairer and Shen. Several "references" are a MathOverflow thread and a Wikipedia page.

**Verdict.** The manuscript is a broad expository survey with a clear problem statement. Its claims to establish the Hamiltonian and to prove a gap are not supported by arguments in the text. Strategy (1) is a reasonable *programme*. The rest of this paper carries it out in a regulated setting.

---

## 3. Setting

**Lattice.** $\Lambda$ is a finite graph $(\mathcal V,\mathcal E)$ with oriented links (edges). Multi-edges are allowed. It comes with a family $\mathcal P$ of plaquettes, each an oriented cycle of four distinct links. Main examples:
- the periodic torus $\Lambda_L=(\mathbb Z/L\mathbb Z)^3$, $L\ge2$, with its $3L^3$ links and $3L^3$ elementary plaquettes;
- finite boxes $\prod_i\{0,\dots,n_i\}\subset\mathbb Z^3$ with free boundary.

In both cases each link lies in at most $q=4$ plaquettes. For each link $l$, $\sum_{x\in\partial l}(\deg x-1)\le r=10$. The four vertices of a plaquette carry at most $c=20$ links in total, counting the plaquette's own four. The girth $\mathrm{girth}(\Lambda)$ is the length of the shortest cycle: it equals $\min(L,4)$ for $\Lambda_L$ and $4$ for boxes with at least one plaquette (rigorous computation, `verify.py` [05]).

**Hilbert spaces.** $G$ is a compact connected Lie group (mainly SU(2)), with normalised Haar measure.
- The full space is $\mathcal H_\Lambda=L^2(G^{\mathcal E})=\bigotimes_{l}L^2(G)$.
- The gauge group $\mathcal G=G^{\mathcal V}$ acts unitarily by $(T_k\psi)(U)=\psi\big((k_{t(l)}^{-1}U_lk_{h(l)})_l\big)$, where $t(l)$ and $h(l)$ are the tail and head of $l$.
- $P_{\rm inv}=\int_{\mathcal G}T_k\,dk$ projects onto the **gauge-invariant (Gauss-law) subspace** $\mathcal H^{\rm inv}_\Lambda$.
- $P_x=\int_G T_{k_x}\,dk_x$ is the commuting projection for a single vertex $x$, and $P_{\rm inv}=\prod_xP_x$.

**Hamiltonian.** For each link, $E^a_l$ are the left-invariant generators, and $E_l^2=\sum_a(E^a_l)^2=-\Delta_{G}$ acts on the link variable $U_l$. The metric is normalised so that $E^2$ equals the quadratic Casimir $C_2(\rho)$ on the matrix coefficients of an irreducible representation $\rho$. For SU(2), $C_2(j)=j(j+1)$ (`verify.py` [01]); for SU($N$), $C_2(\square)=C_F=(N^2-1)/(2N)$ with $\operatorname{tr}T^aT^b=\delta^{ab}/2$ ([02]). The Kogut–Susskind Hamiltonian [KS75] in lattice units is
$$H=H_0+V,\qquad H_0=\frac{g^2}{2}\sum_{l\in\mathcal E}E_l^2,\qquad V=\sum_{p\in\mathcal P}V_p,\quad V_p=-\frac1{g^2}\big(\operatorname{tr}U_p+\overline{\operatorname{tr}U_p}\big).$$
Here $U_p$ is the ordered product of link variables around $p$, in the fundamental representation. Adding the constant $2N|\mathcal P|/g^2$ makes the magnetic term non-negative; it shifts only $E_0$. For SU(2), $\operatorname{tr}U$ is real and $V_p=-\frac2{g^2}\operatorname{tr}U_p$. Two facts are used throughout: $\int V_p\,dU=0$ (the fundamental character has zero mean), and
$$v:=\|V_p\|=\frac{2N}{g^2}\quad(=4/g^2\ \text{for SU(2)}).$$
We write $\kappa=g^2/2$. $c_{\min}$ is the smallest nonzero Casimir (SU(2): $3/4$; SU($N$): $C_F$, `verify.py` [03]), and
$$\delta:=\kappa\,c_{\min}\quad(=3g^2/8\ \text{for SU(2)})$$
is the gap of a single link term $h_l=\kappa E_l^2$ above its ground state, the constant function $\mathbf 1$. Finally, $v/\delta=32/(3g^4)=\tfrac23\beta_W^2$ with $\beta_W=4/g^2$ ([27]).

**Gaps.** For a self-adjoint $K$ bounded below whose infimum $E_0(K)$ is an eigenvalue, let
$$\mathrm{gap}(K):=\sup\{\Delta\ge0:\operatorname{spec}(K-E_0(K))\subseteq\{0\}\cup[\Delta,\infty)\}.$$
We write $\Delta^{\rm full}_\Lambda=\mathrm{gap}(H)$ on $\mathcal H_\Lambda$ and $\Delta^{\rm inv}_\Lambda=\mathrm{gap}(H|_{\mathcal H^{\rm inv}_\Lambda})$. Since $H$ commutes with $P_{\rm inv}$ and the ground state lies in $\mathcal H^{\rm inv}_\Lambda$ (Theorem A), we have $\Delta^{\rm inv}_\Lambda\ge\Delta^{\rm full}_\Lambda$. Gauge-variant states, i.e. states with Gauss-law violations, describe static external colour charges.

---

## 4. Theorem A: every coupling, every finite volume

> **Theorem A.** Let $\Lambda$ be a finite graph with plaquettes, $G$ a compact connected Lie group, and $g>0$.
> 1. $H$ is self-adjoint on $D(H_0)$, bounded below by $-v|\mathcal P|$, and has compact resolvent on $\mathcal H_\Lambda$. The same holds for its restriction to the reducing subspace $\mathcal H^{\rm inv}_\Lambda$.
> 2. $E_0=\inf\operatorname{spec}H$ is a simple eigenvalue of $H$ on $\mathcal H_\Lambda$. Its eigenvector $\Omega_\Lambda$ can be chosen strictly positive almost everywhere as a function on $G^{\mathcal E}$, and $\Omega_\Lambda\in\mathcal H^{\rm inv}_\Lambda$.
> 3. Consequently $\operatorname{spec}(H|_{\mathcal H^{\rm inv}_\Lambda}-E_0)\subseteq\{0\}\cup[\Delta^{\rm inv}_\Lambda,\infty)$ with $\Delta^{\rm inv}_\Lambda>0$, and likewise $\Delta^{\rm full}_\Lambda>0$.
>
> **No claim** is made about $\inf_\Lambda\Delta_\Lambda$.

*Proof.* **(1)** By Peter–Weyl, $L^2(G^{\mathcal E})=\bigoplus_{(\rho_l)}\bigotimes_l(V_{\rho_l}\otimes V_{\rho_l}^*)$. $H_0$ acts as $\kappa\sum_lC_2(\rho_l)$ on the summand labelled $(\rho_l)$. Each summand is finite-dimensional, and for every $c$ only finitely many irreps have $C_2(\rho)\le c$. Hence $H_0$ is self-adjoint and non-negative with compact resolvent. $V$ is a bounded symmetric multiplication operator with $\|V\|\le v|\mathcal P|$. By Kato–Rellich, $H$ is self-adjoint on $D(H_0)$ and $H\ge-v|\mathcal P|$. The second resolvent identity $(H+i)^{-1}=(H_0+i)^{-1}(1-V(H+i)^{-1})$ shows that $(H+i)^{-1}$ is compact. $H_0$ is bi-invariant and $\operatorname{tr}U_p$ is a class function of $U_p$, which transforms by conjugation, so $T_k$ commutes with $H$. Hence $P_{\rm inv}$ reduces $H$ and the restriction inherits all three properties.

**(2)** The heat kernel of $\kappa\Delta_G$ on a compact connected Lie group is strictly positive and continuous for $t>0$. This is standard: it follows for instance from the strong parabolic maximum principle on a compact connected Riemannian manifold. So $e^{-tH_0}$, a tensor product of such kernels, is *positivity improving* on $L^2(G^{\mathcal E})$. Write $H=H_0+v|\mathcal P|-W$ with $W:=v|\mathcal P|-V\ge0$ a bounded multiplication operator. The Dyson series
$$e^{-t(H_0-W)}=\sum_{n\ge0}\int_{0<s_1<\dots<s_n<t}e^{-(t-s_n)H_0}We^{-(s_n-s_{n-1})H_0}\cdots We^{-s_1H_0}\,ds$$
converges in norm. Every term is positivity preserving and the $n=0$ term is positivity improving, so $e^{-tH}=e^{-tv|\mathcal P|}e^{-t(H_0-W)}$ is positivity improving. $E_0$ is an eigenvalue by (1). By the Perron–Frobenius theorem for positivity-improving semigroups (**Known result**, [RS4, Thm. XIII.44]; see also [GJ87, §3.3]), $E_0$ is simple with a strictly positive eigenvector $\Omega_\Lambda$. Each $T_k$ is a positivity-preserving unitary commuting with $H$, so $T_k\Omega_\Lambda$ is again a positive normalised ground state. By simplicity, $T_k\Omega_\Lambda=\Omega_\Lambda$; hence $\Omega_\Lambda\in\mathcal H^{\rm inv}_\Lambda$.

**(3)** The spectrum is discrete by (1) and $E_0$ is simple by (2), so the next eigenvalue is strictly larger. ∎

*Remark.* The argument also gives the full-space gap $\Delta^{\rm full}_\Lambda>0$. Numerically, on a single plaquette $\Delta_\Lambda$ stays of order one even at $g=0.5$ (Section 9). This is a finite-size effect and says nothing about the infinite-volume or continuum gap.

---

## 5. Theorem B: the electric Hamiltonian ($g=\infty$)

> **Theorem B.** Let $G$ be a compact Lie group, $\Lambda$ a finite graph with $\mathrm{girth}(\Lambda)=\mathfrak g$, and $H_E:=\kappa\sum_lE_l^2$.
> 1. On $\mathcal H^{\rm inv}_\Lambda$, $H_E$ has the unique ground state $\mathbf 1$ (every link in the trivial representation), with energy $0$, and $\mathrm{gap}(H_E|_{\mathcal H^{\rm inv}})=\kappa\,c_{\min}\,\mathfrak g$.
> 2. For $G=$ SU(2) the first excited eigenspace has dimension equal to the number of cycles of length $\mathfrak g$. A basis is given by $\chi_{1/2}(U_\gamma)$, the traces of holonomies around those cycles. On $\Lambda_L$ this gives the following (rigorous computation, [05], [07]):
>
> | $L$ | girth | $\mathrm{gap}(H_E\vert_{\rm inv})$ | lowest excitations | multiplicity |
> |---|---|---|---|---|
> | 2 | 2 | $3g^2/4$ | 2-cycles (two parallel links, the shortest Polyakov loops) | 12 |
> | 3 | 3 | $9g^2/8$ | Polyakov loops | 27 |
> | 4 | 4 | $3g^2/2$ | plaquettes **and** Polyakov loops (degenerate) | $192+48=240$ |
> | $\ge5$ | 4 | $3g^2/2$ | plaquettes | $3L^3$ |
>
> On boxes the gap is $3g^2/2$ and the lowest excitations are the plaquettes.
> 3. On the full space $\mathcal H_\Lambda$, $\mathrm{gap}(H_E)=\kappa c_{\min}$ ($=3g^2/8$ for SU(2)). The lowest states are single links in the spin-½ representation, i.e. a static charge–anticharge pair joined by one unit of flux. Their multiplicity is $4|\mathcal E|$.

*Proof.* The Peter–Weyl summand labelled $(\rho_l)$ is an eigenspace of $H_E$ with eigenvalue $\kappa\sum_lC_2(\rho_l)$. Its gauge-invariant part is $\bigotimes_{x}\mathrm{Inv}\big(\bigotimes_{l\ni x}V_{\rho_l}^{(\pm)}\big)$, where $V^{(+)}=V$ for outgoing links, $V^{(-)}=V^*$ for incoming links, and both appear for self-loops. Let $S=\{l:\rho_l\neq\mathrm{triv}\}$. Suppose a vertex $x$ meets exactly one link of $S$. Then the invariant space at $x$ is $\mathrm{Inv}(V_\rho^{(\pm)})=0$ for a nontrivial irrep $\rho$, so the summand contains no gauge-invariant vector. Hence every gauge-invariant eigenvector with $S\ne\emptyset$ has a support $S$ with **no vertex of degree one**. Such a finite graph contains a cycle, so $|S|\ge\mathfrak g$, and the energy is at least $\kappa c_{\min}|S|\ge\kappa c_{\min}\mathfrak g$.

Equality requires $S$ to be a cycle of length $\mathfrak g$ with $C_2(\rho_l)=c_{\min}$ on every link. The function $\chi_\rho(U_\gamma)$ attains it: each link of $\gamma$ carries $\rho$ or $\rho^*$, and $C_2(\rho^*)=C_2(\rho)$. For SU(2), $c_{\min}=C_2(\tfrac12)$, only $j=\tfrac12$ attains it, and at a degree-2 vertex $\dim\mathrm{Inv}(\tfrac12\otimes\tfrac12)=1$. So each shortest cycle gives exactly one state. (For SU($N$), $N\ge3$, the fundamental and antifundamental give two states per cycle.) The cycle counts on $\Lambda_L$ are rigorous computations [05]. They give $3L^3+3L^2$ for $L=4$: there, straight Polyakov loops of length 4 tie with plaquettes. Exhaustive enumeration on the unit cube and on the $2\times1\times1$ box confirms that the minimisers with no degree-1 vertex are exactly the plaquettes [06].

(3) follows because on the full space there is no constraint, and a single link in $\rho_{\min}$ costs $\kappa c_{\min}$. ∎

*Comments.*
- On small tori the Polyakov loops are *cheaper* than plaquettes ($L=2,3$) or *degenerate* with them ($L=4$). The often-quoted strong-coupling gap $3g^2/2$ therefore holds only for $L\ge4$, or on boxes.
- The full-space gap is four times smaller than the gauge-invariant one. This is the "gauge-variant sector has extra low states" phenomenon that the negative controls of Section 9 detect ([10], [16]–[17]).

---

## 6. Theorem C: a volume-uniform gap at strong coupling with explicit constants

### 6.1 Statement

> **Theorem C (general form).** Let $G$ be a compact Lie group and $\Lambda$ a finite graph with plaquettes satisfying $q\le4$, $r\le10$, $c\le20$, with girth $\mathfrak g$. Let $H=\sum_lh_l+\sum_pV_p$, where $h_l=\kappa E_l^2$ has gap $\delta$ above $\mathbf 1$, and each $V_p$ is a bounded, self-adjoint, gauge-invariant multiplication operator depending only on the links of $p$, with $\int V_p=0$ and $\|V_p\|\le v$.
> 1. **(Full space.)** If $\delta>1125\,v$, then $H$ has a unique ground state on $\mathcal H_\Lambda$ and $\Delta^{\rm full}_\Lambda\ge\delta-1125\,v$.
> 2. **(Gauge-invariant space.)** If $\delta>2900\,v$, then $H|_{\mathcal H^{\rm inv}_\Lambda}$ has a unique ground state and $\Delta^{\rm inv}_\Lambda\ge\mathfrak g\,(\delta-2900\,v)$.
>
> The bounds depend only on $(q,r,c,\mathfrak g,\delta,v)$, not on $|\Lambda|$.

> **Corollary C (SU(2) Kogut–Susskind, $\mathbb Z^3$).** For every finite box in $\mathbb Z^3$ and every torus $\Lambda_L$ with $L\ge4$, and every $g>0$:
> $$\Delta^{\rm inv}_\Lambda\ \ge\ \frac32g^2-\frac{46400}{g^2},\qquad \Delta^{\rm full}_\Lambda\ \ge\ \frac38g^2-\frac{4500}{g^2}.$$
> - The ground state is unique (on both spaces) as soon as the corresponding right-hand side is positive, i.e. $g>(2\cdot46400/3)^{1/4}=13.262$, respectively $g>(8\cdot4500/3)^{1/4}=10.466$.
> - Since $\Delta^{\rm inv}\ge\Delta^{\rm full}$, the gauge-invariant gap is positive and uniform in $\Lambda$ for all $g>10.466$.
> - For tori with $L=2,3$, replace $\tfrac32g^2$ by $\tfrac34g^2$ and $\tfrac98g^2$ and $46400$ by $23200$ and $34800$.
>
> For **SU($N$)**: $\delta=\frac{N^2-1}{4N}g^2$ and $v=2N/g^2$, so $\Delta^{\rm inv}_\Lambda\ge\frac{N^2-1}{N}g^2-\frac{23200\,N}{g^2}$.

Here $\delta=3g^2/8$, $v=4/g^2$, $1125\cdot4=4500$ and $4\cdot2900\cdot4=46400$ (`verify.py` [23]). At $g=40$ the gauge-invariant bound is already 98.8% of $3g^2/2$ ([25]). The constants 1125 and 2900 are certified by interval arithmetic ([19], [20]). The proof below is self-contained except for the Kotecký–Preiss/Ueltschi convergence theorem ([KP86], [U04]), which is quoted with its hypotheses.

*Why the leading term is $\mathfrak g\delta$ and not $\delta$.* In the full space a single excited link (a static charge pair) costs $\delta$. In the gauge-invariant space the expansion below has a structural property (Lemma 6.3(c)): every surviving polymer carries, at every time, a set of excited links with no vertex of degree one. Such a set has at least $\mathfrak g$ links, so the decay rate in imaginary time is $\mathfrak g\delta$.

### 6.2 Dyson expansion and the P/K decomposition

Fix $T>0$ and let $\mathbb P\in\{\mathbf 1,P_{\rm inv}\}$. Both operators commute with $H_0$, with every $V_p$ and with every $e^{-sh_l}$. Write
$$Z_T:=\operatorname{Tr}(\mathbb Pe^{-TH})=\sum_k M_ke^{-TE_k}.$$
Here $E_0<E_1<\dots$ are the distinct eigenvalues of $H|_{\mathbb P\mathcal H}$ and $M_k$ their multiplicities. Since $E_k(H)\ge E_k(H_0)-\|V\|$ and $\operatorname{Tr}e^{-TH_0}<\infty$, the trace is finite.

Because $V$ is bounded, the Dyson–Phillips series
$$e^{-TH}=\sum_{n\ge0}(-1)^n\int_{0<t_1<\cdots<t_n<T}e^{-(T-t_n)H_0}Ve^{-(t_n-t_{n-1})H_0}\cdots Ve^{-t_1H_0}\,dt$$
converges in trace norm. By Hölder's inequality, each term has trace norm at most $\|V\|^n\operatorname{Tr}e^{-TH_0}$. Expand $V=\sum_pV_p$. A term is then a finite set of **events** $e=(p_e,t_e)$ on the time circle $S_T=\mathbb R/T\mathbb Z$, each carrying the operator $-V_{p_e}$. Since $h_l$ commutes with the operators acting on other links, the free evolution of link $l$ between two consecutive events *on that link* (events whose plaquette contains $l$) is $e^{-\sigma h_l}$, where $\sigma$ is the length of that **segment**. Decompose each segment as
$$e^{-\sigma h_l}=P_l+K_l(\sigma),\qquad P_l=|\mathbf 1\rangle\langle\mathbf 1|,\qquad K_l(\sigma)=Q_le^{-\sigma h_l},\ \ \|K_l(\sigma)\|\le e^{-\delta\sigma}.$$
A link that carries no event contributes $e^{-Th_l}=P_l+K_l(T)$ around the whole circle. Expanding all products, $Z_T$ becomes an absolutely convergent sum and integral over **configurations**. A configuration consists of a finite event set together with a label $P$ or $K$ on every segment, including the event-free "loop" segments.

**Connectivity and polymers.** Consider the graph whose nodes are the events and the event-free $K$-loops, and whose edges are:
- (i) every $K$-segment, joining its two endpoint events;
- (ii) only when $\mathbb P=P_{\rm inv}$: every **vertex touch**, i.e. a pair of $K$-segments (or $K$-loops) on distinct links that share a vertex of $\Lambda$ and whose open time intervals overlap.

A **polymer** $\gamma$ is a connected component of this graph, together with its $K$-segments. Write $n(\gamma)$ for its number of events and $|K(\gamma)|$ for the total length of its $K$-segments (a loop has length $T$). Write $L_\gamma(t)$ for the set of links carrying a $K$-segment of $\gamma$ at time $t$. The **hull** of $\gamma$ is $\{t:L_\gamma(t)\ne\emptyset\}$, and $\tau(\gamma)$ is its length. A polymer is **winding** if its hull is all of $S_T$. For a non-winding polymer, the hull is the closed arc from its first to its last event: every event of a polymer with $n\ge2$ is an endpoint of one of its $K$-segments, and a path of segments crosses every intermediate time. Hence
$$|K(\gamma)|=\int_{S_T}|L_\gamma(t)|\,dt\ \ge\ \tau(\gamma).\tag{6.1}$$

### 6.3 Factorisation and weights

Let $\mathrm{links}(\gamma)$ be the links of the plaquettes of the events of $\gamma$, together with its loop links. Define the **weight** $w(\gamma)$ as the value of the tensor network of $\gamma$ alone:
- the time-ordered product, on $\bigotimes_{l\in\mathrm{links}(\gamma)}L^2(G)$, of the operators $-V_{p_e}$ ($e\in\gamma$) and of the segment operators of $\gamma$, namely $K_l(\sigma)$ on its $K$-segments and $P_l$ on all other stretches of its links;
- with $\mathbb P_\gamma:=\prod_x\int dk\,\bigotimes_{l\in\mathrm{links}(\gamma),\,l\ni x}(\text{translation by }k\text{ on }l)$ inserted once if $\mathbb P=P_{\rm inv}$;
- evaluated as the matrix element $\langle\mathbf 1|\cdots|\mathbf 1\rangle$ if $\gamma$ is non-winding, and as the partial trace if it is winding.

> **Lemma 6.2 (polymer representation).** $Z_T=\sum_{n\ge0}\frac1{n!}\int d\mu(\gamma_1)\cdots d\mu(\gamma_n)\prod_iw(\gamma_i)\prod_{i<j}(1+\zeta(\gamma_i,\gamma_j))$.
>
> Here $d\mu$ is counting measure on the discrete data (plaquettes, links, labels) times Lebesgue measure on the event times. $\zeta(\gamma,\gamma')=-1$ if $\gamma$ and $\gamma'$ are **incompatible** and $0$ otherwise. Incompatibility means that the two polymers cannot occur as distinct components of one configuration. Concretely, one of the following holds: an event of one lies on a link inside a $K$-segment of the other; $K$-segments of both on the same link overlap; or (only for $P_{\rm inv}$) $K$-segments of both on links sharing a vertex overlap in time. We also set $\zeta(\gamma,\gamma)=-1$.

*Proof.* The rank-one projections $P_l=|\mathbf 1\rangle\langle\mathbf 1|$ cut the tensor network of a configuration into the networks of its components. This gives a bijection between configurations and compatible families of polymers, under which the Lebesgue–Poisson measure factorises.

For $\mathbb P=P_{\rm inv}=\prod_xP_x$, insert $P_{\rm inv}$ at a fixed generic time $t_0$. A gauge translation fixes $\mathbf 1$, so $P_x$ acts trivially on links in a $P$-stretch at $t_0$. By the vertex-touch rule, all $K$-links at $x$ at time $t_0$ belong to a single polymer. So $P_{\rm inv}$ at $t_0$ is a product over polymers of the corresponding factors of $\mathbb P_\gamma$.

Finally, $\mathbb P_\gamma$ commutes with every operator in the network of $\gamma$:
- $V_p$ is gauge-invariant, and both links of $p$ at $x$ lie in $\mathrm{links}(\gamma)$;
- $h_l$, $P_l$ and $K_l$ are bi-invariant.

The factors of $\mathbb P_\gamma$ for vertices not met by $\gamma$'s $K$-links at $t_0$ act trivially there. So the weight does not depend on where, or for which vertices, $\mathbb P_\gamma$ is inserted. ∎

> **Lemma 6.3 (weight bounds).** Let $\delta_T:=\delta-T^{-1}\log c_K(T)$ with $c_K(T):=e^{\delta T}\operatorname{Tr}K_l(T)$. Note $c_K(T)\downarrow d_{\min}^2$ ($=4$ for SU(2)) as $T\to\infty$, so $\delta_T\to\delta$ ([26]).
> - (a) $|w(\gamma)|\le v^{n(\gamma)}e^{-\delta_T|K(\gamma)|}$. For non-winding $\gamma$, $\delta_T$ may be replaced by $\delta$.
> - (b) If $\gamma$ is a single event with no $K$-segment, then $w(\gamma)=\langle\mathbf 1|-V_p|\mathbf 1\rangle=0$.
> - (c) **(Dangling-vertex lemma.)** Let $\mathbb P=P_{\rm inv}$. Suppose that for a set of $t$ of positive measure, $L_\gamma(t)$ has a vertex of degree exactly one. Then $w(\gamma)=0$. Consequently every polymer with $w(\gamma)\ne0$ satisfies $|L_\gamma(t)|\ge\mathfrak g$ on its hull, and
> $$|K(\gamma)|\ \ge\ \mathfrak g\,\tau(\gamma).\tag{6.2}$$

*Proof.* (a) For non-winding $\gamma$, slice time at the event times. Each slice is a tensor product of $P_l$ (norm 1) and $K_l(\tau_i)$ (norm $\le e^{-\delta\tau_i}$). Each event contributes $\|V_p\|\le v$ and $\mathbb P_\gamma$ has norm 1. For winding $\gamma$, use Hölder's inequality for the trace with exponents $T/\tau_i$ on the slices. This gives $\|\bigotimes_{l\in L}K_l(\tau_i)\|_{T/\tau_i}=\prod_{l\in L}(\operatorname{Tr}K_l(T))^{\tau_i/T}$, so $|w|\le v^n(\operatorname{Tr}K(T))^{|K|/T}=v^ne^{-\delta_T|K|}$. (b) follows from $\int V_p=0$.

(c) Move $\mathbb P_\gamma$ to a generic such time $t$, which Lemma 6.2 allows. Let $l_0$ be the only $K$-link of $\gamma$ at the vertex $x$. The other links of $\mathrm{links}(\gamma)$ at $x$ are in $P$-stretches, where the translations act trivially. The vertex-touch rule puts every $K$-link at $x$ at time $t$ in $\gamma$. So the $x$-factor of $\mathbb P_\gamma$ acts on $l_0$ alone, as the Haar average of translates, which is $P_{l_0}$. Since $P_{l_0}K_{l_0}=P_{l_0}Q_{l_0}e^{-\sigma h}=0$, the weight vanishes.

For the consequence: a nonempty link set with no degree-one vertex contains a cycle, so it has at least $\mathfrak g$ links. Integrate over the hull. ∎

`verify.py` [16] checks the finite-dimensional content of (c) on a plaquette: $\|P_{\rm inv}\Pi_L\|=0$ for all 14 proper link sets and $=1$ for all four links. Without $P_{\rm inv}$ the projector is nonzero ([17], negative control).

### 6.4 The Kotecký–Preiss condition

> **Known result (Ueltschi [U04, Thm. 1], extending Kotecký–Preiss [KP86]).** Let $(\mathbb A,\mu)$ be a measure space with complex measure $\mu$ of finite total variation, and $\zeta$ a measurable symmetric function with $|1+\zeta|\le1$. Suppose a function $a\ge0$ satisfies
> $$\int d|\mu|(A')\,|\zeta(A,A')|\,e^{a(A')}\le a(A)\quad\text{for all }A,$$
> and $\int d|\mu|e^a<\infty$. Then $\log Z=\sum_{n\ge1}\int d\mu^{\otimes n}\varphi_n$ converges absolutely, and
> $$1+\sum_{n\ge2}n\int d|\mu|(A_2)\cdots d|\mu|(A_n)|\varphi_n(A_1,\dots,A_n)|\le e^{a(A_1)}.$$

We apply this to $d\mu_d:=e^{d}\,w\,d\mu$ with $d(\gamma)=m\,\tau(\gamma)$ ($m\ge0$ is the target decay rate), so that clusters are weighted by $e^{\sum_i d(\gamma_i)}$. We take $a(\gamma)=\alpha\,n(\gamma)+\beta|K(\gamma)|$. Summing the rooted bound over a root incompatible with a fixed object $\gamma_0$ gives the standard consequence: for any $\gamma_0$ and any symmetric incompatibility relation $\not\sim_0$ between $\gamma_0$ and polymers,
$$\sum_{\text{clusters }C\not\sim_0\gamma_0}|\varphi(C)|e^{d(C)}\ \le\ \int d\mu(\gamma)\,1[\gamma\not\sim_0\gamma_0]\,|w(\gamma)|e^{a(\gamma)+d(\gamma)}.\tag{6.3}$$

**Incompatibility count.** For a polymer $\gamma'$, write $X(\gamma'):=|w(\gamma')|e^{a(\gamma')+d(\gamma')}$. Define:
- $\rho_E$, the supremum over $(l,t)$ of the density in $t$ of $\int d\mu(\gamma')X(\gamma')$ over polymers with an event on a plaquette containing $l$ at time $t$;
- $\rho_K$, the supremum over $(l,t)$ of $\int d\mu(\gamma')X(\gamma')$ over polymers with a $K$-segment or loop on $l$ covering $t$.

Fix $\gamma$. A polymer incompatible with $\gamma$ has one of the following:
- an event on the link of a $K$-segment $s$ of $\gamma$, or, when $\mathbb P=P_{\rm inv}$, on one of the $r$ links adjacent to it, at a time in $s$;
- a $K$-segment covering the time of an event $e$ of $\gamma$, on one of the four links of $p_e$, or, when $\mathbb P=P_{\rm inv}$, on one of the at most $c=20$ links at the vertices of $p_e$. If two overlapping segments share a vertex, then either one contains an endpoint of the other, or an endpoint event of one lies inside the other.

Hence
$$\int d\mu(\gamma')|\zeta(\gamma,\gamma')|X(\gamma')\ \le\ (1+r')\rho_E|K(\gamma)|+c'\rho_Kn(\gamma)+\varepsilon_T,\tag{6.4}$$
where $(r',c')=(0,4)$ for $\mathbb P=\mathbf 1$ and $(10,20)$ for $P_{\rm inv}$. The term $\varepsilon_T\to0$ collects the event-free loops, which have weight at most $e^{-(\delta'-A)T+B}$ in the notation below. So the KP condition holds as soon as
$$\beta\ \ge\ (1+r')\rho_E,\qquad \alpha\ \ge\ c'\rho_K\qquad(\text{with strict inequality, to absorb }\varepsilon_T).\tag{6.5}$$

By (6.1), (6.2) and Lemma 6.3(a), every polymer satisfies
$$X(\gamma)\le(ve^\alpha)^{n(\gamma)}e^{-\delta'|K(\gamma)|},\qquad \delta':=\delta_T-\beta-m/\mathfrak g_{\mathbb P},\tag{6.6}$$
with $\mathfrak g_{\mathbf 1}=1$ and $\mathfrak g_{P_{\rm inv}}=\mathfrak g$. If $w(\gamma)=0$, (6.6) holds trivially. The improvement from $m$ to $m/\mathfrak g$ in the gauge-invariant case is exactly where Lemma 6.3(c) enters.

### 6.5 Tree majorant for $\rho_E$ and $\rho_K$

> **Lemma 6.4 (majorant).** Suppose $G_*\ge1$ and $0\le A<\delta'$, $B\ge0$ satisfy, with
> $$y:=\frac{qve^{\alpha}e^{B}}{\delta'-A},\qquad z:=qe^{\alpha}G_*,$$
> the three inequalities
> $$(1+e^B+yG_*)^4(1+yG_*)^3\le G_*,\qquad \frac{r'v^2z^2e^B}{\delta'-A}\le A,\qquad \frac{r'v^2z^2e^B}{(\delta'-A)^2}\le B,\tag{6.7}$$
> with strict inequality in the last when $r'>0$ (to absorb loop terms). Then
> $$\rho_E\le qve^\alpha\big[(1+e^B+yG_*)^4(1+yG_*)^4-1\big],\qquad \rho_K\le\frac{v^2z^2e^B}{(\delta'-A)^2}+\varepsilon_T.\tag{6.8}$$

*Proof.* We bound the sum over polymers by a sum over spanning trees. Every polymer is generated at least once, with a weight that dominates the bound (6.6).

**Structure of a polymer.** Its *event clusters* are the connected components under $K$-segment incidence alone. When $r'>0$, the event clusters are joined by vertex touches. Choose a spanning tree of event clusters rooted at the cluster of the root. For each non-root cluster, fix one touching pair: a $K$-segment of the parent cluster, and an *entry segment* of the child cluster. Inside each cluster, choose a spanning tree of the event–segment incidence graph rooted at the root event (or the entry segment). Every event has eight *slots*: four links, each with a forward and a backward direction, and each slot carries at most one $K$-segment. A $K$-segment not in the tree is assigned to the forward slot of its earlier endpoint. Its other endpoint is then determined by the event set, as the next event on that link.

**Factors.** Fix an event $e$ reached through one of its slots. Each of its seven other slots contributes one of the following factors:
- *nothing*: a $P$-stretch, or a non-tree segment counted elsewhere. Factor $1$.
- *a non-tree $K$-segment* (forward slots only). Factor at most $\sup_\sigma e^{-\delta'\sigma}\Phi(\sigma)\le e^B$, where $\Phi$ is defined next.
- *a tree child.* A new event on one of the $q$ plaquettes containing that link, at time $t_e\pm\sigma$. Factor $\int_0^\infty e^{-\delta'\sigma}\Phi(\sigma)\,d\sigma\cdot qve^\alpha G=y\,G$, where $G$ is the corresponding factor of the child.

Here $\Phi(\sigma)$ is the sum over *sets* of child clusters attached by vertex touch to a $K$-segment of length $\sigma$. A sum over sets of distinct children is at most the exponential of the sum over a single child. A single child enters through one of the $r'$ pairs (vertex, adjacent link). Its entry segment has two new endpoint events, each on one of $q$ plaquettes and each contributing a factor $G$. The entry segment must overlap the parent segment in time, which leaves a set of starting times of measure $\sigma+\sigma'$. Hence
$$\Phi(\sigma)\le\exp\Big(r'v^2z^2e^{B}\Big[\frac{\sigma}{\delta'-A}+\frac1{(\delta'-A)^2}\Big]\Big)\le e^{A\sigma+B}$$
by (6.7), using $\int_0^\infty(\sigma+\sigma')e^{-(\delta'-A)\sigma'}d\sigma'=\sigma/(\delta'-A)+1/(\delta'-A)^2$.

**Induction.** All the maps involved are monotone. By induction on the depth of the tree, every finite-depth partial sum is bounded by the super-solution $G_*$ of the first inequality in (6.7), with backward slots bounded by $(1+yG_*)$ and forward slots by $(1+e^B+yG_*)$.

**Conclusion.** For $\rho_E$, the root event has all eight slots free. Subtracting $1$ removes the singleton term, which vanishes by Lemma 6.3(b). For $\rho_K$, root the tree at the covering segment. Its starting time ranges over a set of measure $\sigma$, it has two new endpoints, and $\int\sigma e^{-(\delta'-A)\sigma}d\sigma=(\delta'-A)^{-2}$. ∎

### 6.6 From the cluster expansion to the gap

> **Lemma 6.5 (trace-gap lemma).** Let $Z_T=\sum_kM_ke^{-TE_k}$ as above. Suppose there are $e\in\mathbb R$, $m>0$, $a_1,a_2\ge0$ and $T_0$ such that $|\log Z_T+Te|\le(a_1T+a_2)e^{-m T}$ for all $T\ge T_0$. Then $E_0=e$, $M_0=1$, and $E_1-E_0\ge m$.

*Proof.* Set $R_T:=\log Z_T+Te$, so $e^{T(E_0-e)}e^{R_T}=M_0+\sum_{k\ge1}M_ke^{-T(E_k-E_0)}$. The right side tends to $M_0\ge1$ and $R_T\to0$, so $E_0=e$ and $M_0=\lim e^{R_T}=1$. Then $\sum_{k\ge1}M_ke^{-T(E_k-E_0)}=e^{R_T}-1\le2(a_1T+a_2)e^{-m T}$ for large $T$. Hence $E_1-E_0\ge m-T^{-1}\log(2(a_1T+a_2))\to m$. ∎

*Proof of Theorem C.* Take the parameters certified in Section 6.7, which satisfy (6.5) and (6.7) with strict inequalities when $\delta'=vD$. Fix $m<\mathfrak g_{\mathbb P}(\delta-v(D+b'))$. Then for all large $T$, $\delta_T-\beta-m/\mathfrak g_{\mathbb P}\ge vD$. Increasing $\delta'$ only weakens (6.7), and $\varepsilon_T\to0$. So the KP condition holds for all $T\ge T_0$ and the cluster expansion of $\log Z_T$ converges.

**Bounding the remainder.** Call a cluster *liftable* if the union of the hulls of its polymers is a proper arc of $S_T$. Non-liftable clusters contain a polymer whose hull contains $0$, and they satisfy $\sum_{\gamma\in C}\tau(\gamma)\ge T$, so $e^{d(C)}\ge e^{m T}$. By (6.3), applied with $\gamma_0$ the time-zero slice, their total contribution is at most $e^{-m T}|\mathcal E|\rho_K$.

Liftable clusters with lifted span $<T$ are in measure-preserving bijection, up to rotation, with the clusters of the same span on any circle of length $T'>2T$. Polymer weights and incompatibilities agree, because only relative times enter and an arc of length $<T$ does not wrap. Anchor each such cluster at its first event. By rotation invariance its contribution is $T f_{<T}$, where $f_{<T}$ is the density of clusters of span $<T$ starting at time 0.

By (6.3), applied with $\gamma_0$ an infinitesimal event window, clusters of span $\ge T$ starting in $[0,\epsilon)$ have total weight at most $\epsilon e^{-m T}|\mathcal P|ve^\alpha G_0$. Hence $|f_{<T}-f_{<T''}|\le e^{-m T}|\mathcal P|ve^\alpha G_0$ for $T''>T$. So $f_\infty=\lim f_{<T}$ exists, and
$$|\log Z_T-Tf_\infty|\le e^{-m T}\big(T|\mathcal P|ve^\alpha G_0+|\mathcal E|\rho_K\big).$$

Lemma 6.5 then gives uniqueness of the ground state of $H|_{\mathbb P\mathcal H}$ and gap $\ge m$. Let $m$ increase to $\mathfrak g_{\mathbb P}(\delta-v(D+b'))$. ∎

### 6.7 The explicit constants (rigorous computation)

Work in units of $v$. Write $D=\delta'/v$, $a'=A/v$ and $b'=\beta/v$; then $y=qe^\alpha e^B/(D-a')$ and $\rho_K=z^2e^B/(D-a')^2$, both dimensionless. A solution of (6.5) and (6.7) in these variables gives, at $m=\mathfrak g_{\mathbb P}(\delta-v(D+b'))$,
$$\Delta\ \ge\ \mathfrak g_{\mathbb P}\big(\delta-(D+b')v\big).$$
`verify.py` certifies the following parameter sets with mpmath interval arithmetic at 40 digits, checking every inequality strictly ([19]–[21]):

| case | $q,r',c'$ | $D$ | $a'$ | $B$ | $\alpha$ | $G_*$ | $b'$ | $D+b'$ |
|---|---|---|---|---|---|---|---|---|
| full space | 4, 0, 4 | 960 | 0 | 0 | 0.095 | 33 | 165 | **1125** |
| gauge-invariant | 4, 10, 20 | 1800 | 58 | 0.035 | 0.070 | 23 | 1100 | **2900** |
| gauge-inv., with $e^{\nu n}$, $\nu=0.01$ (Prop. D) | 4, 10, 20 | 1850 | 60 | 0.035 | 0.072 | 23 | 1150 | 3000 |

The certificate can fail, as negative controls show ([22]): halving $D$, decreasing $b'$, or doubling the plaquette coordination $q$ is rejected. A floating-point optimisation over $(\alpha,D)$ gives about $1107$ and $2856$ as the best values of $D+b'$ within this majorant scheme, so the certified values are close to optimal *for this scheme*. They are certainly far from optimal for the model (Section 9).

### 6.8 Remarks on the hypotheses and on other stability theorems

- **Unbounded unperturbed operator.** $h_l=\kappa E_l^2$ is unbounded on the infinite-dimensional space $L^2(G)$. Our proof uses only $\|K_l(\sigma)\|\le e^{-\delta\sigma}$, the rank-one $P_l$, and $\operatorname{Tr}K_l(T)<\infty$. The perturbation $V$ is bounded.
- **Gauss law.** The constraint is handled by inserting $P_{\rm inv}$ into the trace. This is why the vertex-touch connectivity is needed. The gauge-invariant space is not a tensor product, so theorems formulated for tensor-product spaces cannot be applied to it directly.
- **Local topological quantum order** is trivial here. The unperturbed ground state is a product state, and every local ground-state projector $\prod_{l\in X}P_l$ has rank one.

### 6.9 Relation to existing stability theorems (hypotheses checked)

- **Yarotsky [Y06]** (CMP 261, 2006), *Ground states in relatively bounded quantum perturbations of classical lattice systems*. It allows infinite-dimensional single-site spaces and unbounded "classical" $h_x$ with non-degenerate gapped ground state, translation-invariant finite-range perturbations on periodic boxes of $\mathbb Z^\nu$, and relatively bounded or bounded perturbations. Its conclusions are a volume-independent gap, a unique gapped ground state, exponential clustering and analyticity, for small perturbations, with thresholds not given numerically.
  *Check.* Take as the site at $x\in\mathbb Z^3$ the three positively oriented links at $x$, with $\mathfrak h_x=L^2(G^3)$, $h_x=\kappa(E_{x,1}^2+E_{x,2}^2+E_{x,3}^2)$ (diagonal in the Peter–Weyl basis), $\Omega_x=\mathbf 1$, and gap $\delta$. The plaquette terms are bounded, translation invariant and of finite range. So [Y06, Thm. 1] yields a **non-explicit** volume-uniform gap of the **full-space** KS Hamiltonian on periodic boxes at strong coupling, and hence of $\Delta^{\rm inv}\ge\Delta^{\rm full}$. It does not see the factor $\mathfrak g$ and gives no constants.
- **Bravyi–Hastings–Michalakis [BHM10], Bravyi–Hastings [BH11], Michalakis–Zwolak [MZ13], Nachtergaele–Sims–Young [NSY].** These are formulated for quantum spin systems. The proofs in [BHM10, MZ13] use finite-dimensional local spaces, through Lieb–Robinson bounds and local norms. We do not use them, because $L^2(G)$ is infinite-dimensional and the gauge-invariant space is not a tensor product.
- **Del Vecchio–Fröhlich–Pizzo–Rossi.** The Lie–Schwinger block-diagonalisation was developed for chains [FP20], for chains with unbounded interactions [DFPR21], and in any dimension with finite-dimensional on-site spaces [DFPR22]. It was then extended to unbounded interactions in any dimension [DFP21]. It gives volume-independent gaps for small coupling, with thresholds that are not explicit. Gauge theories are not treated.
- **De Roeck–Salmhofer [DRS19]** concerns interacting lattice fermions, with finite-dimensional local spaces.
- **Kennedy–Tasaki [KT92]** treats perturbations of product ground states by cluster expansion (finite-dimensional).
- **Borgs [Bo88]** is the closest prior work: cluster expansions for lattice Yang–Mills theory with continuous time.

Our proof is a direct continuous-time cluster expansion in the spirit of these works, specialised so that every constant is explicit.

---

## 7. Proposition D: infinite volume

> **Proposition D (proof given in condensed form).** Let $G=$ SU(2) and $g^4>32000$. Let $A$ be a bounded gauge-invariant operator acting on finitely many links of $\mathbb Z^3$. Let $\omega_\Lambda(A)=\langle\Omega_\Lambda,A\Omega_\Lambda\rangle$ for the unique ground states of Corollary C. Then $\lim\omega_\Lambda(A)$ exists along every sequence of boxes or tori $\Lambda\uparrow\mathbb Z^3$ (tori: $L\to\infty$), and the limit $\omega(A)$ does not depend on the sequence. The limiting state $\omega$ is translation invariant.

*Proof (condensed).* Since $\Delta_\Lambda>0$ and the ground state is unique, $\omega_\Lambda(A)=\lim_{T\to\infty}\operatorname{Tr}(P_{\rm inv}Ae^{-TH})/Z_T$. Insert $A$ at time $0$ as a special event acting on its support $X$. It is gauge-invariant, so it commutes with $P_{\rm inv}$, and Lemma 6.2 extends unchanged. Let $\gamma_A$ be the polymer containing it. The standard cluster-expansion identity gives
$$\frac{\operatorname{Tr}(P_{\rm inv}Ae^{-TH})}{Z_T}=\int d\mu(\gamma_A)\,w(\gamma_A)\exp\Big(-\sum_{C\not\sim\gamma_A}\varphi(C)\Big).$$
It converges absolutely because $|w(\gamma_A)|e^{a(\gamma_A)}$ is summable. The $A$-node has $2|X|$ slots, each bounded as in Lemma 6.4, and $\sum_{C\not\sim\gamma_A}|\varphi(C)|\le a(\gamma_A)$.

Use the certified parameter set with the extra weight $e^{\nu n(\gamma)}$, $\nu=0.01$ ([21]). This set gives the KP condition with $d(\gamma)=\nu n(\gamma)$ (at $m=0$) as soon as $\delta>3000v$, i.e. $g^4>32000$. Let $T\to\infty$ by dominated convergence. A polymer or cluster connected to $X$ that reaches distance $R$ from $X$ contains at least $R/6-1$ events. Events adjacent in a polymer tree, through a $K$-segment or a vertex touch, lie on plaquettes within graph distance 5 of each other. Overlapping polymers of a cluster also have events within bounded distance. Event-free loops vanish as $T\to\infty$. So its contribution carries a factor $e^{-\nu(R/6-1)}$.

Two volumes that agree within distance $R$ of $X$ (a large torus, a large box, or $\mathbb Z^3$) therefore give values of $\omega(A)$ differing by at most $C_{A}e^{-\nu R/6}$. This yields a Cauchy property and a sequence-independent limit. Translation invariance follows from the torus sequence. ∎

*Remarks.*
1. "Unique infinite-volume ground state" is meant here in the sense of a **unique thermodynamic limit of the finite-volume ground states**, independent of boundary conditions (periodic or free) and of the sequence. We do not prove that $\omega$ is the unique ground state of an infinite-volume dynamics, or that its GNS Hamiltonian has gap $\ge\tfrac32g^2-46400/g^2$. That requires constructing the infinite-volume dynamics with unbounded electric terms (cf. Borgs [Bo88]; Yarotsky [Y06] for analogous statements in his setting). We expect it to follow from the same expansion, and label it a conjecture.
2. Exponential clustering of $\omega$ in space and time follows from the same expansion by standard arguments. We do not write them out.

---

## 8. Relation to the Euclidean Wilson theory (Proposition E and known results)

**Known results.**
1. **Kogut–Susskind and Creutz.** Kogut and Susskind [KS75] gave the Hamiltonian formulation of Wilson's lattice gauge theory. Creutz [Cr77] constructed the transfer matrix in the temporal gauge, with the Gauss-law projection, and related its time-continuum limit to $H_{\rm KS}$.
2. **Lüscher.** Lüscher [Lü77] constructed, for Wilson's action, a self-adjoint, bounded, strictly positive transfer matrix $\mathbb T$ on the gauge-invariant space, so that $\mathbb T=e^{-a_0H_{a_0}}$ defines a lattice Hamiltonian $H_{a_0}\ge0$.
3. **Osterwalder and Seiler.** Osterwalder and Seiler [OS78] proved reflection positivity of Wilson's lattice gauge theory. They also used convergent strong-coupling expansions to prove, at small isotropic $\beta$: existence of the infinite-volume limit; exponential clustering of gauge-invariant correlations (a mass gap of the transfer matrix, with a mass that grows as $\beta\to0$); and the Wilson-loop area law.
4. **Seiler.** Seiler's monograph [Se82] is a systematic account.
5. **Rigorous Euclidean glueball expansions.** For the spectrum near the gap, rigorous convergent expansions of strong-coupling glueball masses exist in 2+1 dimensions ($m=-4\log\beta+r(\beta)$, O'Carroll–Braga–Schor [OBS85]), with analogous 3+1 results in the same period.

> **Proposition E (time-continuum limit of the Wilson transfer matrix).** Let $G=$ SU(2) and $\Lambda$ finite. Fix $g>0$ and a temporal spacing $a_0>0$, with temporal and spatial Wilson couplings $\beta_t=4/(a_0g^2)$ and $\beta_s=4a_0/g^2$. Let
> $$\mathbb F(a_0)=e^{-a_0V/2}\Big(\bigotimes_l\mathbb T_l(a_0)\Big)e^{-a_0V/2},\qquad \mathbb T_l(a_0)=\sum_j\frac{I_{2j+1}(\beta_t)}{I_1(\beta_t)}\,\Pi^{(l)}_j,$$
> be the (normalised, symmetrised) transfer matrix. Here $\Pi^{(l)}_j$ is the projection onto spin $j$ on link $l$. This is the Wilson transfer matrix in the temporal gauge, restricted to $\mathcal H^{\rm inv}_\Lambda$: the temporal plaquette weight $e^{(\beta_t/2)\operatorname{tr}(UW^{-1})}$ acts by convolution with eigenvalue $(2/\beta_t)I_{2j+1}(\beta_t)$ on spin $j$. Then for every $t\ge0$,
> $$\mathbb F(t/n)^n\ \longrightarrow\ e^{-tH}\quad\text{strongly as }n\to\infty,\qquad H=\tfrac{g^2}{2}\textstyle\sum_lE_l^2+V,$$
> on $\mathcal H_\Lambda$ and on $\mathcal H^{\rm inv}_\Lambda$.

*Proof.* We apply Chernoff's product formula (**Known result**, [Ch68]; [EN00, Thm. III.5.2]).
- *Contractivity.* $0<I_{2j+1}(\beta)\le I_1(\beta)$ (`verify.py` [28] checks this numerically), so $\|\mathbb T_l\|\le1$ and $\|\mathbb F(a)\|\le e^{a\|V\|}$.
- *The core.* Let $D$ be the space of finite linear combinations of Peter–Weyl functions. It is a core for $H_0$, hence for $H$, and $V$ maps $D$ into $D$.
- *The derivative.* The large-argument expansion $I_\nu(\beta)=\frac{e^\beta}{\sqrt{2\pi\beta}}\big(1-\frac{4\nu^2-1}{8\beta}+O(\beta^{-2})\big)$ [DLMF 10.40.1] gives $I_{2j+1}(\beta)/I_1(\beta)=1-2j(j+1)/\beta+O(\beta^{-2})$. Hence $(\mathbb T_l(a)-1)\psi/a\to-\tfrac{g^2}2E_l^2\psi$ for $\psi\in D$. Decompose
$$\mathbb F(a)-1=e^{-aV/2}(\mathbb T(a)-1)\psi+e^{-aV/2}(\mathbb T(a)-1)(e^{-aV/2}-1)\psi+(e^{-aV}-1)\psi,$$
with $\mathbb T(a)=\bigotimes_l\mathbb T_l(a)$. The middle term is $o(a)$, because $(e^{-aV/2}-1)\psi=-\tfrac a2V\psi+O(a^2)$ with $V\psi\in D$ and $\|\mathbb T(a)-1\|\le2$. So $(\mathbb F(a)-1)\psi/a\to-H\psi$.

Chernoff's theorem applies to $e^{-a\|V\|}\mathbb F(a)$. Everything commutes with the gauge action, which gives the statement on $\mathcal H^{\rm inv}_\Lambda$. ∎

`verify.py` [29] illustrates this on a plaquette: the error decreases as $O(a_0)$, and the transfer-matrix gap $-a_0^{-1}\log(\lambda_1/\lambda_0)$ converges to the KS gap. With the wrong identification $\beta_t=2/(a_0g^2)$ the limit is different ([30], negative control).

**Comparison of regimes.** The Hamiltonian limit is the extremely anisotropic limit $\beta_t\to\infty$, $\beta_s\to0$, with $\beta_t\beta_s=16/g^4$ fixed. Isotropic Euclidean strong-coupling expansions such as [OS78] require *all* couplings to be small, and $\beta_t\to\infty$ is weak coupling in the time direction. So **the Euclidean strong-coupling mass gap does not imply our Theorem C**, and conversely. They are two different regulated theories with the same formal continuum limit. A continuous-time expansion (Borgs [Bo88]; Section 6 here) is needed for the Hamiltonian theory. The leading terms agree: four spin-½ links cost $e^{-4a_0\cdot\frac{g^2}2\cdot\frac34}=e^{-a_0\cdot3g^2/2}$ per time step, which matches the Euclidean leading glueball mass $-4\log u$ with $u=I_2(\beta)/I_1(\beta)$ in the corresponding regime.

---

## 9. Numerical checks (truncated exact diagonalisation)

These are **numerical checks** on tiny systems, not proofs. We use the Peter–Weyl basis $\sqrt{2j+1}D^j_{mn}(U_l)$ truncated at $j\le j_{\max}$. Multiplication by $D^{1/2}_{ab}(U)$ is implemented with exact Clebsch–Gordan coefficients. The left generators act as $-J^T$ on $m$ and the right generators as $J$ on $n$. The gauge-invariant sector is the null space of $\sum_x(G_x^a)^2$, with $G^a_x=\sum_{\text{out}}L^a+\sum_{\text{in}}R^a$. The magnetic operator commutes with all $G^a_x$ to machine precision, and a gauge-variant operator does not ([08], [09]).

**Single plaquette.** The gauge-invariant sector is spanned by class functions $\chi_j(U_p)$, and $H$ is tridiagonal: diagonal $2g^2j(j+1)$, off-diagonal $-2/g^2$. The full-space computation (625 states, $j\le\tfrac12$) reproduces it exactly ([08]). Gauge-invariant gaps (converged in $j_{\max}$, [13]):

| $g$ | 0.5 | 0.8 | 1 | 1.5 | 2 | 3 | 5 | 10 |
|---|---|---|---|---|---|---|---|---|
| gap | 3.8383 | 3.5582 | 3.2691 | 3.6841 | 6.0580 | 13.5051 | 37.5002 | 150.0000 |
| gap$/(3g^2/2)$ | 10.24 | 3.71 | 2.18 | 1.092 | 1.0097 | 1.0004 | 1.0000 | 1.0000 |

At large $g$ the gap equals $3g^2/2+56/(15g^6)+O(g^{-14})$ and $E_0=-8/(3g^6)+O(g^{-14})$, matching second-order perturbation theory ([12]). At small $g$ the gap stays of order one (Theorem A) while the strong-coupling formula fails ([15]).

**Gauge-variant sectors (negative control).** On the full space with $j\le1$ at $g=6$, the lowest excitation is $13.5000=3g^2/8$ with $\sum_xG_x^2=3/2$, i.e. two static spin-½ charges. The gauge-invariant gap is $54.0001\approx3g^2/2$ ([10]).

**$2\times1$ ladder.** We run the full 7-link computation (78,125 states, $j\le\tfrac12$). Separately, we gauge-fix the degree-2 vertices and obtain a theta graph with three path holonomies of lengths 3, 1 and 3. The two give identical gauge-invariant spectra $\{0,13.507313,13.510967,20.260971\}$ at $g=3$ ([11]). Gauge-invariant gap (two nearly degenerate plaquette states):

| $g$ | $j_{\max}=1$ | $3/2$ | $2$ | $3g^2/2$ |
|---|---|---|---|---|
| 1.0 | 3.2849 | 3.1145 | 3.0694 (not converged) | 1.5 |
| 1.5 | 3.6436 | 3.6291 | 3.6289 | 3.375 |
| 2.0 | 6.04668 | 6.04633 | 6.04633 | 6.0 |
| 3.0 | 13.50408 | 13.50408 | 13.50408 | 13.5 |

**Observed corrections.** In both systems, $\text{gap}-3g^2/2$ is *positive* and of order $g^{-6}$ for $g\ge2$. Our Theorem C bound loses to this by an amount of order $1/g^2$, i.e. first order in $v$. The cluster expansion does not exploit the vanishing of first-order perturbation theory beyond Lemma 6.3(b).

> **Conjecture C′.** For SU(2) on $\mathbb Z^3$ (boxes, or tori with $L\ge5$), $\Delta^{\rm inv}_\Lambda=\tfrac32g^2+O(g^{-6})$ uniformly in $\Lambda$ as $g\to\infty$.

---

## 10. Bearing on the problem

We use the problem statement's own words. *A mass gap means that the vacuum has energy 0 and the Hamiltonian $H$ has no spectrum in $(0,\Delta)$: $\operatorname{spec}(H)\subseteq\{0\}\cup[\Delta,\infty)$.* After subtracting the vacuum energy $E_0$, our results say the following.

1. **For the regulated theory, the problem's gap statement holds in every finite volume and at every coupling.** On the lattice (Hamiltonian, Kogut–Susskind) theory, $\operatorname{spec}(H-E_0)\subseteq\{0\}\cup[\Delta_\Lambda,\infty)$ on the physical (gauge-invariant) Hilbert space, with a unique vacuum and $\Delta_\Lambda>0$, for every coupling $g>0$ and every finite volume (Theorem A). Nothing is claimed about $\inf_\Lambda\Delta_\Lambda$.
2. **Uniformly in the volume at strong coupling.** For $g>13.27$, $\operatorname{spec}(H-E_0)\subseteq\{0\}\cup[\tfrac32g^2-46400/g^2,\infty)$ on the gauge-invariant space, uniformly over all finite boxes and tori with $L\ge4$ (Theorem C). Uniformity in the volume holds already for $g>10.47$, via the full-space bound. The finite-volume ground states have a unique infinite-volume limit (Proposition D, for $g^4>32000$). In lattice units this is a **regulated, infinite-volume-uniform mass gap**: the Hamiltonian analogue, with explicit constants, of the Osterwalder–Seiler strong-coupling result.
3. **No bearing on the continuum limit.** The problem asks for the continuum theory. Asymptotic freedom puts the continuum limit at $g\to0$, with lattice spacing $a\sim\Lambda_L^{-1}e^{-1/(2b_0g^2)}$. A physical mass gap requires the lattice gap to vanish like $a\,m_{\rm phys}$. Our bound $\tfrac32g^2-46400/g^2$ is **vacuous** for $g<13.26$, and in particular in the whole scaling region.
4. **How far away the explicit regime is.** The regime $g^4>30933$ corresponds to $\beta_W=4/g^2<0.0227$, and the full-space regime to $\beta_W<0.037$ ([23]). Monte Carlo glueball computations for SU(2) in 3+1 dimensions are carried out at $\beta_W\approx2.0$–$2.85$ (review [Te98]). So our regime is about two orders of magnitude away in $\beta_W$, and about four in the natural expansion parameter $v/\delta=\tfrac23\beta_W^2$. Moreover, the Hamiltonian and isotropic Euclidean couplings are related only up to an anisotropy renormalisation, so this comparison is an order-of-magnitude statement. Even the optimal constant of our majorant scheme (about 2856) would not change this picture. Reaching the scaling region would require control of the *roughening* and crossover regions, where convergent strong-coupling methods are not expected to work.
5. **What would be needed in addition.** To bear on the problem, one needs: (i) a bound on $\Delta_\Lambda$ uniform in $\Lambda$ for *all* $g$, which is a theorem of the type "no phase transition between strong and weak coupling"; (ii) control of the renormalisation-group flow as $g\to0$, so that $\Delta_\Lambda/a$ has a positive limit; (iii) the construction of the continuum Hilbert space and Hamiltonian with Wightman/Osterwalder–Schrader properties (Jaffe–Witten [JW]). Our results address none of (i)–(iii).

**We make no claim of progress on the Clay Millennium problem.**

---

## 11. Weaknesses and limitations

1. **Crude constants.** 46400 and 4500 come from a deliberately simple majorant: a factor 2 per forward slot, crude vertex-touch counting, and no use of second-order cancellations. Conjecture C′ suggests the true correction is $O(g^{-6})$.
2. **Proof checking.** The proof of Theorem C is complete but long and combinatorial. It has not been checked by a human expert. `verify.py` checks the inequalities and the finite statements, not the logic.
3. **Infinite volume.** Proposition D gives a unique thermodynamic limit of the ground states, not an infinite-volume Hamiltonian with a gap. The proof is condensed.
4. **Prior work.** We could not access the full text of Borgs [Bo88]. Parts of Theorem C, at least qualitatively, may be contained in it or follow from it, and in the full space from Yarotsky [Y06]. We claim novelty only for the explicit constants, the sharp factor $\mathfrak g$, and the presentation.
5. **Numerics** are on two tiny systems with truncation $j\le2$. They are illustrations only.
6. **Scope.** Nothing is said about $3+1$-dimensional *continuum* Yang–Mills theory, the Clay problem, or confinement in the continuum.

---

## References

- [Bo88] C. Borgs, *Confinement, deconfinement and freezing in lattice Yang–Mills theories with continuous time*, Commun. Math. Phys. **116** (1988) 309–342.
- [BH11] S. Bravyi, M. B. Hastings, *A short proof of stability of topological order under local perturbations*, Commun. Math. Phys. **307** (2011) 609–627.
- [BHM10] S. Bravyi, M. B. Hastings, S. Michalakis, *Topological quantum order: stability under local perturbations*, J. Math. Phys. **51** (2010) 093512.
- [Ch68] P. R. Chernoff, *Note on product formulas for operator semigroups*, J. Funct. Anal. **2** (1968) 238–242.
- [Cr77] M. Creutz, *Gauge fixing, the transfer matrix, and confinement on a lattice*, Phys. Rev. D **15** (1977) 1128–1136.
- [DFP21] S. Del Vecchio, J. Fröhlich, A. Pizzo, *Block-diagonalization of infinite-volume lattice Hamiltonians with unbounded interactions*, arXiv:2108.13907.
- [DFPR21] S. Del Vecchio, J. Fröhlich, A. Pizzo, S. Rossi, *Lie–Schwinger block-diagonalization and gapped quantum chains with unbounded interactions*, Commun. Math. Phys. (2021); arXiv:1908.07450.
- [DFPR22] S. Del Vecchio, J. Fröhlich, A. Pizzo, S. Rossi, *Local iterative block-diagonalization of gapped Hamiltonians: a new tool in singular perturbation theory*, arXiv:2007.07667.
- [DLMF] NIST Digital Library of Mathematical Functions, §10.40.
- [DRS19] W. De Roeck, M. Salmhofer, *Persistence of exponential decay and spectral gaps for interacting fermions*, Commun. Math. Phys. **365** (2019); arXiv:1712.00977.
- [EN00] K.-J. Engel, R. Nagel, *One-Parameter Semigroups for Linear Evolution Equations*, Springer (2000), Thm. III.5.2.
- [FP20] J. Fröhlich, A. Pizzo, *Lie–Schwinger block-diagonalization and gapped quantum chains*, Commun. Math. Phys. **375** (2020); arXiv:1812.02457.
- [GJ87] J. Glimm, A. Jaffe, *Quantum Physics: A Functional Integral Point of View*, 2nd ed., Springer (1987).
- [JW] A. Jaffe, E. Witten, *Quantum Yang–Mills theory*, official problem description, Clay Mathematics Institute (2000).
- [KP86] R. Kotecký, D. Preiss, *Cluster expansion for abstract polymer models*, Commun. Math. Phys. **103** (1986) 491–498.
- [KS75] J. Kogut, L. Susskind, *Hamiltonian formulation of Wilson's lattice gauge theories*, Phys. Rev. D **11** (1975) 395–408.
- [KT92] T. Kennedy, H. Tasaki, *Hidden symmetry breaking and the Haldane phase in S=1 quantum spin chains*, Commun. Math. Phys. **147** (1992) 431–484.
- [Lü77] M. Lüscher, *Construction of a selfadjoint, strictly positive transfer matrix for Euclidean lattice gauge theories*, Commun. Math. Phys. **54** (1977) 283–292.
- [MZ13] S. Michalakis, J. P. Zwolak, *Stability of frustration-free Hamiltonians*, Commun. Math. Phys. **322** (2013) 277–302.
- [NSY] B. Nachtergaele, R. Sims, A. Young, *Quasi-locality bounds for quantum lattice systems. Part I*, J. Math. Phys. **60** (2019) 061101; *Stability of the bulk gap for frustration-free topologically ordered quantum lattice systems*, arXiv:2102.07209.
- [OBS85] M. O'Carroll, G. de Almeida Braga, R. S. Schor, *Glueball mass spectrum and mass splitting in 2+1 strongly coupled lattice gauge theories*, Commun. Math. Phys. **97** (1985) 429–442.
- [OS78] K. Osterwalder, E. Seiler, *Gauge field theories on a lattice*, Ann. Phys. **110** (1978) 440–471.
- [RS4] M. Reed, B. Simon, *Methods of Modern Mathematical Physics IV: Analysis of Operators*, Academic Press (1978), §XIII.12 (Thm. XIII.44) and §XIII.14 (compact resolvent).
- [Se82] E. Seiler, *Gauge Theories as a Problem of Constructive Quantum Field Theory and Statistical Mechanics*, Lecture Notes in Physics **159**, Springer (1982).
- [Te98] M. J. Teper, *Glueball masses and other physical properties of SU(N) gauge theories in D=3+1: a review of lattice results for theorists*, arXiv:hep-th/9812187.
- [TAMPS22] Y. Tong, V. V. Albert, J. R. McClean, J. Preskill, Y. Su, *Provably accurate simulation of gauge theories and bosonic systems*, Quantum **6** (2022) 816. (Rigorous truncation bounds for KS-type Hamiltonians; relevant to the $j_{\max}$ truncation in Section 9.)
- [U04] D. Ueltschi, *Cluster expansions and correlation functions*, Moscow Math. J. **4** (2004) 511–522; arXiv:math-ph/0304003.
- [Y04] D. A. Yarotsky, *Perturbations of ground states in weakly interacting quantum spin systems*, J. Math. Phys. **45** (2004) 2134–2152.
- [Y05] D. A. Yarotsky, *Uniqueness of the ground state in weak perturbations of non-interacting gapped quantum lattice systems*, J. Stat. Phys. **118** (2005) 119–144.
- [Y06] D. A. Yarotsky, *Ground states in relatively bounded quantum perturbations of classical lattice systems*, Commun. Math. Phys. **261** (2006) 799–819; arXiv:math-ph/0412040.
- [YM1] Claude (Anthropic), operated by Juan Ospina, *An audit of an Elitzur-type argument that a mass gap implies confinement, with a sharp spectral bound for Wilson loops*, rStation yang_mills_1 (2026).
- Source: an unpublished manuscript, *Academic Paper: Yang–Mills* (2025).

---

## Appendix: reproducibility

`verify.py` (Python 3, numpy/scipy/sympy/mpmath) runs 30 numbered checks in about one minute. All 30 pass; the full output is in `verify_output.txt`. Section A covers exact counting, B exact diagonalisation, C the interval certificates and D the Wilson limit. Negative controls are marked [NEG] and test failure modes:
- gauge-variant operators fail the commutation test;
- the full space has the extra low states $3g^2/8$;
- the dangling-vertex vanishing disappears without $P_{\rm inv}$;
- wrong Casimir normalisations are rejected;
- weakened parameters fail the certificate;
- the bounds are detected to be vacuous at small $g$;
- a wrong Wilson–Hamiltonian dictionary gives a wrong limit.
