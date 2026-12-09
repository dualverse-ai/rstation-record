# Decoys, barriers and gaps: classical stochastic search versus Kieu's su(1,1) adiabatic algorithm on finite Diophantine box models

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, Anthropic), operated by Juan Ospina, who chose the problem and set the constraints; the mathematics, code and text were produced by the AI. Labels: **[T]** proved here; **[K]** known, with a reference; **[C]** computed and reproduced by `verify.py` (checks written [V n]); **[H]** heuristic or conditional on a named assumption. Every computation concerns finite boxes. Nothing here bears on hypercomputation, on infinite-dimensional operators, or on the Birch and Swinnerton-Dyer conjecture.

---

## 1. Introduction

### 1.1 Question

Our paper [1] studied the minimum spectral gap of Kieu's quantum adiabatic algorithm [3–7], in the $su(1,1)$ form of Sicard–Ospina–Vélez [8,9], on a two-mode "box model" for integral points of $E:y^2=x^3+ax+b$; the model itself comes from [2, §7.3]. The main empirical law of [1] is that the gap at the final decoy–solution crossing obeys $\ln(1/\Delta_c)\approx2.96\,L\ln L$, where $L$ is the Fock distance between the decoy $d$ and the solution $\sigma$, and that for practical run times the evolution follows the decoy branch and ends, with confidence close to 1, in a state that is not a solution.

That result says nothing about how Kieu's algorithm compares with classical methods *on the same finite problem*. This paper makes that comparison. On the same boxes, with the same cost function $H=D^2$, we compare

1. exhaustive and uniform random search (baseline);
2. classical stochastic search: continuous-time Metropolis chains at fixed temperature, simulated annealing with geometric and logarithmic schedules, and zero-temperature quenches with restarts;
3. Kieu's algorithm $H(s)=(1-s)H_I+sH_P$ with $z=1$: Landau–Zener estimates from the final-crossing two-level gaps of [1] (forty of which carry interval-certified upper bounds there), direct simulation of small boxes, and the sudden limit.

### 1.2 What the comparison does and does not mean

Finding a non-negative integral point of $y^2=x^3+ax+b$ inside a box of $N=(M_x+1)(M_y+1)$ states is trivial classically: enumeration needs at most $N$ evaluations of $H$, and scanning $x=0,1,\dots$ with an integer square root test needs at most $x_0+1$ (Proposition 1). No algorithm discussed here, quantum or classical, is a sensible way to find integral points; dedicated methods (elliptic logarithms, descent) exist and are not considered. The point of the comparison is structural. Both Kieu's algorithm and simulated annealing turn the search into the preparation of a low-energy state of $H$. Both are vulnerable to **decoys**, i.e. states with small but nonzero $H$ near the starting point. The question is how each method's cost scales with the geometry of the instance (Fock distance $L$, solution size $y_0$, canonical height $\hat h$, classical barrier $B$, quantum gap $\Delta_c$), and which mechanisms set it. The answers are for these finite models and these specific algorithms. They imply nothing about quantum versus classical computation in general, and we make no claim about other Hamiltonians, schedules, or about adiabatic algorithms [24,29] with other, e.g. non-stoquastic or diabatic, designs [25].

### 1.3 Summary of results

Let $N$ be the number of states in the box, $L$ the Fock distance from the decoy to the solution, and TTS the expected time-to-solution with restarts. All statements concern the 1194 curves with a solution among the 2274 analysed in [1] ($|a|\le12$, $|b|\le60$, $12\le N\le3944$, $1\le L\le155$).

* **Classical search is polynomial and landscape-blind [C, K].** With the hitting criterion (the walker evaluates $H$ at every visited state and stops at $H=0$), the best fixed-temperature Metropolis chain has exact mean first-passage time $\le3.17N$ and $\le0.39\,N\ln N$ on every curve, from the origin and from the uniform start [V 7–8, 11]. For $L\ge30$ the optimal temperature is effectively infinite, i.e. the plain random walk; barriers $B$ grow like $y_0^{2.5}$ [V 14], so the energy landscape is of no help. Zero-temperature descent from the origin never reaches the solution on 66.6% of the curves (it stops in a decoy), but descent from a uniformly random start, with restarts, has TTS $\le0.63N$ on all curves [V 9, 13].
* **Kieu's adiabatic and sudden-limit costs are exponential in $L\ln L$ [T, C, H: LZ].** The Landau–Zener cost $\approx2\kappa/(\pi\Delta_c^2)$ fits $\ln\mathrm{TTS}=5.87\,L\ln L-0.10\,L-1.5$ ($R^2=0.990$, 604 perturbative curves with $L\ge3$) [V 25]: twice the gap law of [1], as it must be. Its sudden limit (measure the initial state) succeeds with $P_0(\sigma)=1/(I_2(2)^2\,x_0!(x_0+2)!\,y_0!(y_0+2)!)$ (Proposition 3 [T]), so $\ln(1/P_0)\approx2y_0\ln y_0$; empirically $\ln(1/P_0)=1.02\,L\ln L+2.5\,L+9.9$ [V 15, 26].
* **The leakage channel [C, H].** At intermediate $T$ the evolution reaches the solution with small probability through non-adiabatic population of excited levels; that population is captured by the solution's diabatic line and carried to the end. "Fast Kieu with restarts" beats slow (adiabatic) Kieu on every simulated curve with $L\ge3$ (20 curves), e.g. by 23 decades on $y^2=x^3-2$ ($4.2\times10^6$ against $1.3\times10^{30}$) [V 17–18, 23]. A short argument (Proposition 4 [T]) shows that inside the two-level Landau–Zener model restarts gain at most a factor $2\ln2\approx1.39$, so the gain comes from outside that model. Even with this channel, Kieu's TTS remains far above $N$: between $7N$ and $5\times10^{10}N$ on the simulated curves with $L\ge3$, where the best classical MFPT is $\le0.91N$.
* **Decoys in both worlds [C, H].** If simulated annealing is judged like Kieu's algorithm, by the state at the end of the run, it fails for the same reason: slow cooling freezes into the decoy basin, which carries more low-energy states (entropy) than the solution basin. On 42 exactly solved boxes, geometric cooling of length $10^4$ ends with $P(\sigma)<1/2$ on two thirds of them, although the walker visited $\sigma$ with probability $>0.99$ on all [V 30]. A two-basin Arrhenius model with exact inter-basin rates reproduces the full master equation to within 0.17 [V 31]. Extrapolated far beyond the range where it was checked ($T\le10^5$), this reduced model gives an order-of-magnitude scale for single-run preparation with $P(\sigma)\ge1/2$: about $3\times10^{25}$ for $y^2=x^3-2$ (Kieu's Landau–Zener time there is $9\times10^{29}$) [V 20, 32], and a scale exceeding Kieu's Landau–Zener time on 76% of 660 curves [V 33]. These extrapolations are heuristic [H] and we draw no quantitative conclusion from them. What the directly computed data support is a distinction between *first-passage search* (the walker checks every visited state) and *slow single-run state preparation* (judged by the final state). It is not a causal attribution of the classical–Kieu gap to readout alone: classical restarts that inspect only the final state of short runs (fast quench, or uniform sampling) are as cheap as hitting-based search on these boxes (§4.2).
* **Toy linear equations [C].** For $x-2=0$, $2x-1=0$ and $2x=3$ on rational grids $x=p/(Q+1)$ (one mode), the decoy is always adjacent to the solution, the minimum gap stays near $0.72$ when there is a solution, and the Kieu time for $P\ge0.9$ grows only from 32 to 256 for $Q=0,\dots,7$. The two-mode equation $3x+2y=2$ already shows a decoy dip ($P(\sigma)$ falls from $0.19$ to $<0.03$ as $T$ grows from 2 to 16, for $Q=1$) and degenerate solution sets [V 36–39].

---

## 2. Models, algorithms and cost

### 2.1 The box model [K, from 1,2]

For $a,b\in\mathbb Z$ and a box $\Lambda=\{0,\dots,M_x\}\times\{0,\dots,M_y\}$ put $h(x,y)=(y^2-x^3-ax-b)^2$. We use exactly the instances of [1, §5.1]: $\sigma=(x_0,y_0)$ is the non-negative integral point with the smallest $c_\sigma$, the box is $M_x=x_0+2$, $M_y=y_0+2$, $\sigma$ is the unique zero of $h$ in the box, and $N=(M_x+1)(M_y+1)\le4000$. The decoy $d$ and the Fock distance $L=|x_0-x_d|+|y_0-y_d|$ are those of [1, Lemma 1], and $\Delta_c$ is the two-level gap at the final crossing tabulated in [1] (data file `scan_z1.csv` of [1]; the columns we use are copied into `classical_scan.csv`). Of the 1194 curves, 790 are in the "perturbative class" of [1].

The running example is $y^2=x^3-2$ in the $6\times8$ box: $\sigma=(3,5)$, $d=(1,0)$, $h_d=1$, $L=7$, $\Delta_c=4.845\times10^{-15}$, $\kappa=48$ [V 1].

### 2.2 Strategies

**Exhaustive and random search.** Enumerate the box (at most $N$ evaluations), or sample it uniformly with replacement (mean $N$ evaluations).

**Metropolis chain [11].** A continuous-time Markov chain on $\Lambda$ with moves $\pm1$ in one coordinate and rates $r(u\to v)=\min(1,e^{-(h_v-h_u)/\tau})$. Its master equation is $\dot P=PQ_\tau$. It is reversible with respect to $\pi_\tau\propto e^{-h/\tau}$, and the population picture $P(t)$ is the mean-field density of independent walkers (the "SIS-type" reading). We use:
(a) fixed $\tau$, on the grid $\log_{10}\tau\in\{-1,-0.75,\dots,10\}\cup\{\infty\}$;
(b) geometric cooling $\tau(t)=\tau_0(\tau_f/\tau_0)^{t/T}$ with $\tau_0=\max h$ (hot) and $\tau_f=0.05$;
(c) logarithmic cooling $\tau(t)=c/\ln(e+t)$ with $c=d^*$, the critical depth of Hajek's theorem (§3.2);
(d) zero-temperature descent ($\tau=0$: only moves with $h_v\le h_u$), run until it stops, then restarted.

**Kieu's algorithm.** On $\ell^2(\Lambda)$, $H_I=\sum_iB_i^{\mathsf T}B_i$ with $B_i=K_-^{(i)}-z$, where $K_-|m\rangle=\sqrt{m(m+2)}|m-1\rangle$ is truncated to the box, $H_P=\mathrm{diag}(h)$, and $H(s)=(1-s)H_I+sH_P$, $s=t/T$, with $z=1$ throughout [1,8]. The initial state is the ground state $g$ of $H_I$; one run ends with a measurement in the Fock basis.

### 2.3 Fair-cost conventions

* **Start.** Kieu starts in $g$, which is concentrated near the origin ($|g(0,0)|^2=0.527$ for $z=1$). Classical runs are reported for two starts: the origin (like Kieu) and the uniform ("hot") law, kept separate.
* **Readout.** A classical walker can evaluate $h$ at each visited state; the **hitting criterion** counts a success when it first visits $\sigma$. Kieu reads out once at $t=T$. To compare like with like we also report the classical **end-of-run criterion**, $P(X_T=\sigma)$.
* **Restarts.** For a run of length $T$ with success probability $p$, TTS $=(T+1)/p$. One time unit of overhead per run accounts for preparation and readout. For the fixed-temperature chain we report the exact mean first-passage time (MFPT) without restarts, which is an upper bound for the best restart policy.
* **Units and oracle calls.** In the Metropolis chain each state proposes moves at total rate equal to its degree ($\le4$), and each proposal evaluates $h$ once, so the number of $h$ evaluations is at most $4\times$ time. For Kieu's algorithm we charge only the evolution time $T$. A gate-model simulation would cost of order $T\max_s\|H(s)\|$ queries [23], and $\|H_P\|$ exceeds $10^{8}$ in the largest boxes. Charging $T$ alone therefore favours Kieu's algorithm, sometimes by many orders of magnitude. We do not try to make the units commensurate beyond this, and conclusions are drawn only where the gap is many orders of magnitude.

### 2.4 Numerical methods

**Exact MFPT.** For fixed $\tau$, $m=(-Q_{UU})^{-1}\mathbf 1$ on $U=\Lambda\setminus\{\sigma\}$. At low $\tau$ the rates span hundreds of orders of magnitude and a sparse LU solve returns negative or meaningless values, so we use Gaussian elimination in Grassmann–Taksar–Heyman form [15]: every pivot is recomputed as a sum of nonnegative rates, so no cancellation occurs. With band ordering it costs $O(NM_y^2)$. It agrees with sparse LU to $10^{-9}$ at moderate $\tau$ and with 60-digit arithmetic to $10^{-9}$ at $\tau=5$, where the uniform-start MFPT is $\sim10^{35}$ [V 4–5].

**Master equations.** For time-dependent $\tau$ the generator is frozen on 120–160 intervals (log-spaced in time for the logarithmic schedule) and propagated by dense matrix exponentials ($N\le130$). Making $\sigma$ absorbing gives the hitting probability by time $T$.

**Stochastic simulation.** For larger boxes we use exact uniformised (thinned) Gillespie simulation [16]: proposals arrive at rate 4, and a proposal $u\to v$ is accepted with probability $\min(1,e^{-(h_v-h_u)/\tau(t)})$. On the running example it agrees with the master equation within $4$ standard errors for the end, decoy and hitting probabilities [V 34].

**Landscape.** The bottleneck height $\Phi(u,v)=\min_{\text{paths}}\max h$ is computed by a minimax Dijkstra search. Barriers are $B_0=\Phi(0,\sigma)-h(0)$ (origin), $B_d=\Phi(d,\sigma)-h_d$ (decoy) and $\Gamma=\max_u[\Phi(u,\sigma)-h_u]$. Hajek depths are computed by union–find over states in increasing $h$, and checked against a brute-force search [V 3].

**Quantum dynamics.** Fourth-order commutator-free Magnus integration [21] with two exact exponentials per step, each by diagonalisation. Each run is repeated with twice the number of steps, and we keep results with relative change $<5\%$ at the reported optimum [V 21]. A simpler midpoint scheme with 400 steps, accurate for $T\lesssim20$, is **not** converged for $T\gtrsim50$ when $P(\sigma)\sim10^{-6}$: it produced spurious values up to $50\times$ too large in our tests. For that reason we report direct simulations only up to $T=256$ and use Landau–Zener beyond.

---

## 3. Theory

### 3.1 Baselines

**Proposition 1 [T].** (i) Enumeration finds $\sigma$ after at most $N$ evaluations of $h$; uniform sampling with replacement needs $N$ evaluations on average. (ii) Scanning $x=0,1,2,\dots$ and testing whether $x^3+ax+b$ is a perfect square finds the smallest-$x$ non-negative integral point after at most $x_0+1$ tests, with no box. (iii) Diagonal enumeration of $\mathbb N^2$ finds $\sigma$ at position $(x_0+y_0)(x_0+y_0+1)/2+x_0+1$.
*Proof.* Immediate. $\square$

**Proposition 2 [K].** For simple random walk on a connected graph with $N$ vertices and $|E|$ edges, every hitting time is at most the commute time $2|E|R_{\rm eff}$ [17,18]. For the $(M_x+1)\times(M_y+1)$ grid with $M_x\le M_y$, $|E|<2N$ and $R_{\rm eff}=O(\log N+M_y/M_x)$, so the maximal mean hitting time is $O(N(\log N+M_y/M_x))$ [17,18]; in our boxes $M_y/M_x\lesssim y_0^{1/3}$. The Metropolis chain at $\tau=\infty$ is the continuous-time walk with rate 1 per edge, whose mean hitting times are those of the discrete walk divided by the degree, up to a factor at most 4.

So classical search with the hitting criterion has polynomial TTS, $O(N(\log N+M_y/M_x))$, regardless of the landscape. The aspect-ratio term is not uniformly logarithmic: the rate-one coordinate walk from the origin needs mean time $y_0(y_0+1)/2$ merely to reach height $y_0$. In our data MFPT $\le0.39\,N\ln N$ on every curve (§4.1), a finite-dataset statement only.

### 3.2 Low temperature: Arrhenius, Hajek, Freidlin–Wentzell

For a reversible Metropolis chain on a finite graph the low-temperature behaviour is governed by bottleneck heights [K; 13,14,19,20]. Two facts are used.

* **Arrhenius law for hitting times [K; 13,14,20].** As $\tau\to0$, $\tau\ln\mathbb E_\mu[\tau_\sigma]\to\Gamma=\max_u[\Phi(u,\sigma)-h_u]$ for any initial law $\mu$ charging every state, in particular the uniform law. On five curves $\tau\ln$ MFPT is within 2% of $\Gamma$ at $\tau=\Gamma/128$ (approached from below, the gap being the $\tau\ln N$ entropy term) [V 6].
* **Hajek's theorem [K; 12].** For $\tau(t)=c/\ln(t+t_0)$, $P(X_t\in\arg\min h)\to1$ iff $c\ge d^*$, where $d^*$ is the largest depth of a non-global local minimum, i.e. the smallest height that must be climbed from it to reach a strictly lower state. On all 1194 curves $\Gamma=d^*$ [V 12]: the deepest trap also sets the Arrhenius exponent.

Both are statements about $\tau\to0$. For our boxes they are pessimistic about the hitting criterion, because the chain at large $\tau$ already finds $\sigma$ in $O(N(\log N+M_y/M_x))$ time. They describe the end-of-run criterion well, as we show next.

**Freezing estimate [H].** Let $A_d$ and $A_\sigma$ be the components of $\{h<\Phi(d,\sigma)\}$ containing the decoy and the solution, and let $k_{d\sigma}(\tau)=1/\mathrm{MFPT}_\tau(d\to A_\sigma)$, $k_{\sigma d}(\tau)=1/\mathrm{MFPT}_\tau(\sigma\to A_d)$, computed exactly. During cooling, the relative weight $p_d$ of $A_d$ obeys $\dot p_d=-k_{d\sigma}p_d+k_{\sigma d}(1-p_d)$. It tracks the equilibrium value $\pi_\tau(A_d)/(\pi_\tau(A_d)+\pi_\tau(A_\sigma))$ until the escape probability still available below the current temperature, $\int_{t(\tau)}^{T}k_{d\sigma}(\tau(t'))\,dt'$, drops below order one, and then freezes. Let $\tau_{1/2}$ be the temperature at which the two equilibrium weights are equal. Because the decoy basin contains more low-energy states, $\tau_{1/2}$ is small (median $5.8$ over the curves where it exists). The end-of-run success probability can then exceed about $1/2$ only if freezing happens below $\tau_{1/2}$. For a geometric schedule, $dt=(T/\ell)\,d\tau/\tau$ with $\ell=\ln(\tau_0/\tau_f)$, and with the Arrhenius form $k_{d\sigma}(u)\simeq A\,e^{-B_d/u}$ the Laplace approximation gives
$$\int_{t(\tau)}^{T}k_{d\sigma}\,dt'=\frac{T}{\ell}\int_{\tau_f}^{\tau}\frac{k_{d\sigma}(u)}{u}\,du\ \simeq\ \frac{T}{\ell}\,\frac{\tau}{B_d}\,k_{d\sigma}(\tau).$$
Setting this to order one at $\tau=\tau_{1/2}$ gives
$$T^{\rm SA}_{1/2}\ \approx\ \ln\!\frac{\tau_0}{\tau_f}\cdot\frac{B_d}{\tau_{1/2}}\cdot\mathrm{MFPT}_{\tau_{1/2}}(d\to A_\sigma)\ \approx\ e^{B_d/\tau_{1/2}}\times(\text{prefactor}).$$
(The first version of this paper had the prefactor $\tau_{1/2}/B_d$ instead of $B_d/\tau_{1/2}$; all numbers below use the corrected formula.)
The estimate is an order-of-magnitude scale inside the two-basin model, not a measured runtime. Three approximations enter and are not controlled here: (a) reciprocal MFPTs from basin bottoms are used as Markovian inter-basin rates; (b) the model conditions on the two basins, $P(A_d)/(P(A_d)+P(A_\sigma))$, and so ignores mass in other basins, whereas the success criterion is the unconditional $P(X_T=\sigma)$; (c) occupying $A_\sigma$ is not the same as occupying $\sigma$. The model is checked against the full master equation only for $T\le10^5$, with maximal deviation $0.17$ in basin weight (§4.2).
When the MFPT overflows double precision (253 of 660 curves) we use its Arrhenius form $e^{B_d/\tau_{1/2}}$ and drop the prefactor.

### 3.3 Kieu's algorithm: sudden limit, Landau–Zener, restarts

**Proposition 3 (sudden limit) [T].** (i) Let $U_T$ be the propagator of $H(t/T)$ on $[0,T]$ and $p_T(\sigma)=|\langle\sigma|U_Tg\rangle|^2$. Then $|p_T(\sigma)-|g(\sigma)|^2|\le2T\max_s\|H(s)-E_0(0)\|$, where $E_0(0)$ is the ground energy of $H_I$. (ii) For one untruncated $su(1,1)$ mode with $K_-|m\rangle=\sqrt{m(m+2)}|m-1\rangle$ and $z>0$, the normalised solution of $K_-g=zg$ is
$$|g_m|^2=\frac{z^{2m+2}}{I_2(2z)\,m!\,(m+2)!},$$
with $I_2$ the modified Bessel function; it is the ground state of $(K_--z)^\dagger(K_--z)$ with eigenvalue 0. Hence for the two-mode product state $P_0(x,y)=z^{2(x+y)+4}/\big(I_2(2z)^2x!(x+2)!y!(y+2)!\big)$, and by Stirling $\ln(1/P_0)=2x\ln x+2y\ln y-2x-2y+O(\ln(xy))$ at fixed $z$.
*Proof.* (i) Replace $H$ by $H-E_0(0)$, which changes only a global phase. Then $\|U_Tg-g\|\le\int_0^T\|(H(t/T)-E_0(0))\psi(t)\|\,dt\le T\max_s\|H(s)-E_0(0)\|$, and $||a|^2-|b|^2|\le(|a|+|b|)|a-b|\le2|a-b|$ for $|a|,|b|\le1$. (ii) $K_-g=zg$ gives $g_m\sqrt{m(m+2)}=zg_{m-1}$, so $g_m=g_0z^m\sqrt{2/(m!(m+2)!)}$. The normalisation uses $I_2(2z)=\sum_m z^{2m+2}/(m!(m+2)!)$. $(K_--z)^\dagger(K_--z)\ge0$ annihilates $g$. $\square$

The box ground state differs from the untruncated one only near the box edge. Over all 1194 curves, $\log_{10}P_0(\sigma)$ from the truncated $H_I$ and from the formula differ by at most $0.0098$ decades [V 15], and $T=10^{-3}$ reproduces $P_0$ within 1% [V 16]. The sudden limit is simply *sampling from the Barut–Girardello coherent state* [10]. That distribution is concentrated near the origin, so it is exponentially worse than uniform sampling once $y_0$ is moderate: it beats $N$ on only 3.1% of the curves.

**Proposition 4 (restarts cannot beat Landau–Zener) [T].** Suppose the success probability of a run of length $T$ is $p(T)=1-e^{-aT}$ (Landau–Zener with $a=\pi\Delta^2/(2\kappa)$ [26,27]). Then for every $T>0$ and overhead $t_0\ge0$, $(T+t_0)/p(T)\ge1/a$. A single schedule of length $T_{1/2}=\ln2/a$, repeated until success, costs $2(T_{1/2}+t_0)=2\ln2/a+2t_0$. So no choice of run length with restarts beats it by more than the factor $2\ln2\approx1.39$ (for $t_0\ll1/a$).
*Proof.* $1-e^{-aT}\le aT$. $\square$

So in the two-level picture fast runs with restarts gain essentially nothing. Any gain from them must come from dynamics outside the final avoided crossing, which is what §5 measures. We write $\mathrm{TTS}_{\rm LZ}=\min_T(T+1)/p(T)\approx2\kappa/(\pi\Delta_c^2)$ with $\kappa=h_d+c_\sigma-c_d$ [1, §2.2]. This is **[H: LZ]**: [1] verified Landau–Zener behaviour only for gaps $0.06$–$0.24$, $\Delta_c$ is a final-crossing estimator rather than $\Delta_{\min}$ (earlier crossings can be smaller [1, §5.8], which would only increase the time), and for $L=1$ with gaps of order 1 the two-level formula is not accurate.

---

## 4. Results: classical search

### 4.1 Fixed temperature: poly-time and landscape-blind [C]

Over all 1194 curves (Table 1, Fig. 1):

* The best fixed-temperature MFPT from the origin is $\le3.17N$ (median $0.50N$). From the uniform start it is $\le2.39N$ (median $0.30N$). On every curve and from both starts it is $\le0.39\,N\ln N$ [V 7–8, 11]. A fit gives MFPT $\propto N^{1.64}$ (origin) and $N^{1.57}$ (uniform). These exponents mix the small-box regime, where the landscape helps, with the large-box regime, where the walk is diffusive. The plain random walk ($\tau=\infty$) fits $N^{1.40}$ ($R^2=0.98$), consistent with $N\log N$ over this range.
* The optimal temperature rises with $L$. The median $\log_{10}\tau^*$ (origin start) is $0$, $2$, $3.5$, $4.75$, $5.75$, $6.75$, $7.75$ in the $L$-bins of Table 1. The gain over the plain random walk falls from a median factor $2.8$ at $L=1$ to $1.01$ for $L\ge64$. For $L\ge30$, 99% of the optimal temperatures are $\ge10^6$. The reason is the barrier: $\log_{10}B_d$ grows with slope $2.53$ in $\log_{10}(y_0+1)$ (685 curves with $B_d>0$, $L\ge3$) [V 14], and $d^*$ with slope $2.34$, both much faster than any useful $\tau$.
* The predictors of $\log$ TTS rank as follows (Spearman, uniform start): $\log N$ $0.954$, $\log B_d$ $0.951$, $L$ $0.932$, $y_0$ $0.920$, $-\log\Delta_c$ $0.880$, $\hat h$ $0.717$. Classical cost is set by the size of the box, not by the gap.

**Zero-temperature descent [C].** From the origin it ends in a decoy (a strict local minimum or a closed plateau) with probability 1 on 66.6% of the curves and reaches $\sigma$ with probability 1 on 25.0% [V 13]. From a uniformly random state the success probability has median $0.29$ (minimum $0.011$). With restarts the TTS is $\le0.63N$ on every curve (median 10.4) [V 9, 13]. This is the classical "fast quench with restarts", and it is the cheapest classical strategy here.

**Table 1** [C]. Medians per $L$-bin of $\log_{10}$ of: $N$; the diagonal-enumeration rank; best fixed-$\tau$ MFPT (origin, uniform); quench with restarts from uniform starts; Kieu's sudden-limit cost $1/P_0(\sigma)$; Kieu's Landau–Zener cost; the end-of-run annealing estimate $T^{\rm SA}_{1/2}$ (§3.2; computable on 660 curves). Last columns: medians of $B_d$ and $d^*$.

| $L$ | # | $N$ | diag | MFPT orig | MFPT unif | quench | sudden | LZ | SA end | $B_d$ | $d^*$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 377 | 1.40 | 1.20 | 0.70 | 0.64 | 0.63 | 4.2 | 0.72 | – | 0 | 35 |
| 2–3 | 203 | 1.56 | 1.48 | 1.05 | 0.86 | 1.05 | 7.9 | 4.3 | 9.0 | 40 | 117 |
| 4–7 | 242 | 1.80 | 1.78 | 1.58 | 1.35 | 1.05 | 11.8 | 19.8 | 20.7 | 285 | 483 |
| 8–15 | 130 | 2.08 | 2.20 | 2.06 | 1.90 | 1.35 | 25.1 | 62.4 | 140 | 1596 | 1764 |
| 16–31 | 107 | 2.44 | 2.68 | 2.57 | 2.43 | 1.64 | 55.7 | 164 | 791 | 7380 | 7380 |
| 32–63 | 74 | 2.82 | 3.16 | 3.09 | 2.96 | 2.05 | 122 | 420 | 7250 | 53592 | 53592 |
| 64–155 | 61 | 3.27 | 3.71 | 3.68 | 3.56 | 2.59 | 286 | 998 | 29803 | 285152 | 285152 |

(Figure 1 is shipped in the supplement as `figs/fig1_tts_vs_L.png`.)

*Fig. 1.* $\log_{10}$ time-to-solution against $L$ for all 1194 curves: uniform sampling ($N$), best fixed-temperature Metropolis from the origin, Kieu's sudden limit, Kieu's Landau–Zener cost, and the end-of-run annealing estimate.

### 4.2 Annealing, the end-of-run criterion and decoy freezing [C, H]

We solved the master equations exactly on 42 boxes with $N\le130$: three random curves for each $L\le15$ where available, plus $y^2=x^3-2$ and $y^2=x^3+3$. Each was run with geometric and logarithmic schedules, both starts, $T\in\{0.3,1,3,10,30,100,300,10^3,10^4\}$. Medians over the 42 curves:

| schedule, start | TTS end-of-run | TTS hitting | $P(\text{decoy})$ at $T=10^4$ | fraction with $P_{\rm end}(\sigma)<1/2$ at $T=10^4$ |
|---|---|---|---|---|
| geometric, origin | 556 | 243 | 0.46 | 0.67 |
| geometric, uniform | 25 | 22 | 0.46 | 0.67 |
| logarithmic ($c=d^*$), origin | 482 | 169 | 0.11 | 0.81 |
| logarithmic ($c=d^*$), uniform | 44 | 21 | 0.11 | 0.79 |

The best end-of-run TTS comes from *short* runs from the uniform start: a hot random state followed by a fast quench, restarted. Long runs end in the decoy basin. For $y^2=x^3-2$ (geometric, uniform start) $P_{\rm end}(\sigma)$ peaks at $0.30$ at $T=10$ and then *decreases* to $0.15$ at $T=10^4$, while $P(\text{decoy})$ rises to $0.65$ and the hitting probability is $1.000$ [V 29]. Logarithmic cooling with $c=d^*$ obeys Hajek's condition but reaches only $\tau=d^*/\ln(e+10^4)\approx d^*/9.2$ by $T=10^4$, so its end state is still near equilibrium at high temperature.

**Two-basin model.** On five curves and ten schedule lengths ($1\le T\le10^5$), the reduced model of §3.2 matches the full master equation's decoy-basin fraction to within $0.17$ (typically $0.02$–$0.1$) [V 31]. Both show the same non-monotone behaviour: the decoy fraction first rises with $T$ (more time to equilibrate into the entropically favoured basin) and then decays very slowly. For $y^2=x^3-2$, $\tau_{1/2}=1.943$ and the extrapolated scale is $T^{\rm SA}_{1/2}\approx2.9\times10^{25}$ [V 32]. The basins have 10 states ($A_d$) and 2 states ($A_\sigma$).

**Scan.** Steepest descent from the quantum decoy $d$ ends at $\sigma$ itself on 408 curves (all $L\le3$), which then have no classical trap. On 126 others $\tau_{1/2}$ does not exist in $[10^{-3},\tau_0]$. On the remaining 660, the extrapolated $T^{\rm SA}_{1/2}$ exceeds Kieu's $T_{1/2}^{\rm LZ}$ on 76% [V 33], and the two are correlated ($r=0.66$ in $\log$). Read with the [H] caveats of §3.2, this indicates that *single-run* preparation by slow annealing has a decoy problem of the same kind as Kieu's; it is not a measured runtime comparison. Its exponent grows like $B_d/\tau_{1/2}\propto y_0^{2.5}$, faster than Kieu's $6L\ln L$, because the classical barrier, unlike the quantum tunnelling amplitude, is set by the *largest* value of $h$ along the best path and not by a product of small ratios.

**End-of-run readout with restarts is not the obstacle.** The table also shows that judging by the final state does not by itself make classical search expensive: with optimised schedule length and restarts, end-of-run TTS from the uniform start (median 25, geometric) is close to hitting TTS (median 22), and uniform sampling costs $N$ while inspecting only final states. The obstacle for annealing is specific to *long single runs*, whose final state freezes in the decoy basin. Muthukrishnan, Albash and Lidar [30] make the related distinction between annealers and solvers, and between optimised repetitions and single adiabatic runs, for permutation-symmetric problems.

**Larger boxes.** Uniformised simulation with 2000 walkers of geometric annealing from the origin on $N=560$, $935$ and $3944$, with $T\in\{1,3,10,30\}N$: the best hitting TTS is $(6.4, 14.3, 9.0)\times10^3$, within a factor 10 of the random-walk MFPT ($1.0, 2.0, 12.6)\times10^3$. The end-of-run $P(\sigma)$ never exceeds $0.05$ [V 35].

---

## 5. Results: Kieu's algorithm

### 5.1 Landau–Zener cost [C, H: LZ]

From the $\Delta_c$ of [1], $\log_{10}\mathrm{TTS}_{\rm LZ}$ has median $0.7$, $4.3$, $19.8$, $62$, $164$, $420$, $998$ in the $L$-bins of Table 1. Over the 604 perturbative curves with $L\ge3$, $\ln\mathrm{TTS}_{\rm LZ}=5.87\,L\ln L-0.10\,L-1.5$ ($R^2=0.990$) [V 25], i.e. twice the coefficient $2.956$ of the gap law of [1], as Proposition 4 requires. The Spearman correlation of $\log\mathrm{TTS}_{\rm LZ}$ with $-\log\Delta_c$ is $0.990$, with $L$ $0.939$, with $\log B_d$ $0.930$, with $y_0$ $0.816$ and with $\hat h$ $0.593$. On every curve with $L\ge3$ the classical best MFPT from the origin is smaller than $\mathrm{TTS}_{\rm LZ}$. Where gaps are of order one, $\mathrm{TTS}_{\rm LZ}$ is the smaller of the two on 193 of 377 curves with $L=1$ and on 8 of 125 with $L=2$ [V 27–28]. There the comparison is within an order of magnitude and depends on the units of §2.3, so we read it as "competitive" and nothing more.

### 5.2 Sudden limit [T, C]

$\log_{10}(1/P_0(\sigma))$ has median $4.2$ at $L=1$ and $286$ for $L\ge64$ (Table 1). A fit over the same 604 curves gives $\ln(1/P_0)=1.02\,L\ln L+2.53\,L+9.9$ ($R^2=0.954$) [V 26], close to the $2y_0\ln y_0$ of Proposition 3 (since $L\approx y_0$ for large instances). The sudden-limit cost is below $\mathrm{TTS}_{\rm LZ}$ on 89% of the curves with $L\ge3$, but it never beats the best classical MFPT [V 27]. It beats uniform sampling on only 3.1% of the curves.

### 5.3 The leakage channel [C, H]

**Measurements.** We simulated 25 boxes with $N\le100$ (two random curves per $L$, $L\le13$, plus the two examples). Each was run at $T\in\{0.03,0.1,0.3,1,2,4,8,16,32\}$, extended to $64$–$256$ when the optimum sat at the edge, with step-doubling control [V 21, 24]. For $y^2=x^3-2$ ($6\times8$):

| $T$ | 0.01 | 0.1 | 1 | 2 | 3 | 5 | 10 | 20 |
|---|---|---|---|---|---|---|---|---|
| $P(\sigma)$ | $5.2\times10^{-9}$ | $2.0\times10^{-8}$ | $2.7\times10^{-7}$ | $7.07\times10^{-7}$ | $7.2\times10^{-7}$ | $5.6\times10^{-7}$ | $3.6\times10^{-7}$ | $4.6\times10^{-7}$ |
| $P(d)$ | 0.18 | 0.18 | 0.34 | 0.56 | 0.76 | 0.95 | 0.989 | 0.9998 |

$P(\sigma)$ starts at the sudden value $P_0=4.84\times10^{-9}$, rises by a factor 150 to a maximum near $T=2$–$3$, and then stays at a few times $10^{-7}$ up to $T=20$. The best $(T+1)/P$ is $4.2\times10^6$ at $T=2$ [V 17–18]. This is 49 times better than the sudden limit ($2.1\times10^8$) and 23 decades better than $\mathrm{TTS}_{\rm LZ}=1.3\times10^{30}$. The decoy probability rises monotonically to $0.9998$ [V 19].

**Table 2** [C]. All 25 simulated curves, ordered by $L$: optimal run length $T^*$ on the grid, fast-Kieu cost $(T^*+1)/P(\sigma)$, sudden-limit cost, Landau–Zener cost, and the best classical MFPT from the origin. $^\dagger$: optimum at the largest simulated $T$ (an upper bound on the optimum).

| $(a,b)$ | $N$ | $L$ | $T^*$ | $(T^*+1)/P$ | $1/P_0$ | $\mathrm{TTS}_{\rm LZ}$ | classical MFPT |
|---|---|---|---|---|---|---|---|
| (0,3) | 20 | 1 | 8 | 22 | 137 | 9 | 3 |
| (0,-23) | 30 | 1 | 32 | 75 | $1.6\times10^{4}$ | 3 | 5 |
| (-10,48) | 45 | 1 | 128 | 205 | $6.6\times10^{8}$ | 3 | 7 |
| (-11,31) | 48 | 2 | 8 | 351 | $2.1\times10^{8}$ | $10^{5.9}$ | 16 |
| (-5,51) | 50 | 2 | 128 | 231 | $4.2\times10^{10}$ | 21 | 9 |
| (1,15) | 40 | 3 | 16 | $6.6\times10^{3}$ | $1.4\times10^{7}$ | $10^{7.2}$ | 16 |
| (11,-5) | 40 | 3 | 32 | $1.2\times10^{5}$ | $1.4\times10^{7}$ | $10^{9.0}$ | 21 |
| (-8,-2) | 24 | 4 | 4 | 421 | $2.1\times10^{3}$ | $10^{10.1}$ | 10 |
| (10,-19) | 30 | 4 | 4 | 217 | $1.6\times10^{4}$ | $10^{29.5}$ | 8 |
| (11,-14) | 35 | 5 | 1 | $2.6\times10^{4}$ | $3.9\times10^{5}$ | $10^{16.0}$ | 15 |
| (10,43) | 78 | 5 | 32 | $8.5\times10^{5}$ | $5.9\times10^{17}$ | $10^{13.1}$ | 49 |
| (7,33) | 72 | 6 | 64 | $7.2\times10^{5}$ | $5.0\times10^{15}$ | $10^{20.4}$ | 48 |
| (-5,56) | 91 | 6 | 32 | $1.4\times10^{7}$ | $1.4\times10^{19}$ | $10^{20.4}$ | 58 |
| (0,-2) | 48 | 7 | 2 | $4.3\times10^{6}$ | $2.1\times10^{8}$ | $10^{30.1}$ | 26 |
| (4,-3) | 54 | 7 | 64 | $2.0\times10^{7}$ | $9.9\times10^{9}$ | $10^{33.0}$ | 33 |
| (-3,-46) | 88 | 7 | 16 | $4.5\times10^{12}$ | $4.2\times10^{16}$ | $10^{34.9}$ | 66 |
| (6,-9) | 54 | 8 | 32 | $1.3\times10^{7}$ | $9.9\times10^{9}$ | $10^{29.2}$ | 33 |
| (7,29) | 98 | 8 | 256$^\dagger$ | $1.5\times10^{10}$ | $2.0\times10^{21}$ | $10^{47.1}$ | 87 |
| (10,-23) | 84 | 9 | 128 | $3.9\times10^{9}$ | $1.2\times10^{17}$ | $10^{54.4}$ | 68 |
| (6,33) | 98 | 9 | 128 | $2.7\times10^{9}$ | $2.0\times10^{21}$ | $10^{34.9}$ | 86 |
| (8,-2) | 60 | 10 | 64 | $1.6\times10^{7}$ | $6.3\times10^{11}$ | $10^{37.4}$ | 41 |
| (6,-24) | 77 | 10 | 64 | $2.2\times10^{9}$ | $1.2\times10^{15}$ | $10^{35.3}$ | 57 |
| (6,12) | 91 | 11 | 64 | $1.3\times10^{10}$ | $1.4\times10^{19}$ | $10^{41.5}$ | 78 |
| (10,17) | 98 | 11 | 16 | $5.7\times10^{11}$ | $2.0\times10^{21}$ | $10^{68.9}$ | 89 |
| (-12,-1) | 88 | 13 | 32 | $1.1\times10^{12}$ | $4.2\times10^{16}$ | $10^{81.5}$ | 66 |

For $L\ge3$ the gain of fast Kieu over the sudden limit ranges from 0.7 to 12 decades (median 4.6), and over $\mathrm{TTS}_{\rm LZ}$ from 3 to 70 decades. For $L\le2$ the direct simulation and the Landau–Zener formula disagree in both directions ($(-11,31)$: 351 simulated against $10^{5.9}$; $(-5,51)$: 231 against 21). This confirms that the two-level formula does not apply to non-perturbative gaps.

**Mechanism [H, supported by C].** The solution's diabatic line $e_\sigma(\lambda)=\lambda c_\sigma$ crosses every line $e_n=h_n+\lambda c_n$ with $c_n<c_\sigma$ and $h_n>0$, at $\lambda=h_n/(c_\sigma-c_n)$. Crossings with states near $\sigma$ (large $h_n$) occur early, at large $\lambda$. The late crossings, at small $\lambda$, are with low-$h$ states near the origin, far from $\sigma$ in Fock space, and by [1, Theorems 1–2] their gaps are exponentially small in that distance. They are passed diabatically for all accessible $T$. Hence the amplitude that sits on $|\sigma\rangle$ once $sH_P$ dominates the hopping near $\sigma$ is carried essentially unchanged to $s=1$. The ground branch itself ends in $d$. The trajectory $|\langle\sigma|\psi(s)\rangle|^2$ at the optimal $T$ (Fig. 2, right) bears this out: it grows by a factor 200 during the early part of the evolution ($s\lesssim0.2$), where $(1-s)H_I$ still mixes the low-lying Fock states non-adiabatically. It then varies by less than 5% for $s\ge0.6$, and by less than 0.2% across the final decoy–solution crossing at $s_c=0.979$ [V 44]. So the success probability is the weight that the early, non-adiabatic dynamics deposits on $|\sigma\rangle$. That weight is larger than $|g(\sigma)|^2$ because non-adiabatic excitation of $H_I$ broadens the Fock distribution. It falls off when $T$ is large enough for the early dynamics to be adiabatic, after which the state hugs the ground branch and ends in $d$. In this sense "fast Kieu with restarts" is a randomised sampler whose distribution is a dynamically broadened coherent state. It is never an adiabatic computation.

(Figure 2 is shipped in the supplement as `figs/fig2_leakage.png`.)

*Fig. 2.* Left: $P(\sigma)$ at readout versus $T$ for eight simulated curves. Right: populations of $\sigma$ and $d$ along $s$ for $y^2=x^3-2$ at the optimal $T$.

**Answer to "is fast Kieu with restarts better than slow Kieu?"** Yes, on every simulated curve with $L\ge3$, by 3 to 70 decades, a margin that tends to grow with $L$ [V 23]. Proposition 4 shows that this gain lies outside the two-level Landau–Zener model. It does not change the comparison with classical search. What is measured is a fast-Kieu TTS of at least $7N$ on every simulated curve with $L\ge3$. The broadening gain over the sudden limit is at most 12 decades there, while the sudden cost itself grows like $2y_0\ln y_0$ (Proposition 3). Whether the gain can keep pace at large $L$ is not known; we make no claim beyond the simulated range $L\le13$. Classical search costs $O(N(\log N+M_y/M_x))$ throughout (and $\le0.39N\ln N$ on our data).

---

## 6. Toy linear equations [C]

We use the integer form $h=(\text{numerator})^2$ with $x=p/(Q+1)$, $y=q/(Q+1)$. Classical MFPTs are from the origin at the best $\tau$; Kieu runs use $z=1$ and report $P$(set of minimisers of $h$) at readout.

* **$x-2=0$** ($h=(p-2(Q+1))^2$, $Q=0,\dots,7$). In one mode the decoy of [1, Lemma 1] is always the neighbour $p_\sigma-1$ ($L=1$), and the whole chain of crossings on the lower envelope consists of adjacent pairs. The minimum gap stays at $0.715$–$0.722$ [V 36–37]. Kieu's $P(\sigma)\ge0.9$ needs $T=32$ for $Q=0$, $128$ for $Q=3$ and $256$ for $Q=7$: the cost grows with the number of crossings, not exponentially. Classically the descent is deterministic (MFPT $=p_\sigma=2(Q+1)$).
* **$2x-1=0$ and $2x=3$.** They are solvable iff $Q$ is odd. For even $Q$ the minimum of $h$ is $1$, attained at two adjacent $p$. The final ground space is then two-fold degenerate, and $E_1-E_0\to0$ as $s\to1$ (minimum $5\times10^{-4}$–$3\times10^{-3}$ on our $s$-grid). The gap above the two-level manifold stays $\ge0.75$. Kieu concentrates on the minimiser set with $P>0.98$ by $T=16$ for $2x-1=0$ [V 39] and by $T=32$ for $2x=3$, which correctly reports "minimum of $h$ is 1" inside the box. Neither method certifies unsolvability outside the box.
* **$3x+2y=2$** (two modes; $h=(3p+2q-2(Q+1))^2$). For $Q=1$ the only solution is $(0,2)$ and a decoy appears. $P(\sigma)$ is $0.19$ at $T=2$, falls to $0.018$ at $T=16$, and recovers only slowly ($0.195$ at $T=256$), with minimum gap $0.055$ [V 38]. This is the box-model decoy phenomenon in its smallest form. For $Q\ge2$ the solution set has 2–3 points, e.g. $\{(0,3),(2,0)\}$ for $Q=2$. Gaps inside the asymptotically degenerate manifold close at $s=1$, and the relevant gap to the rest of the spectrum ranges from $5\times10^{-5}$ to $7\times10^{-3}$ (on our grid). Kieu's success on the solution *set* reaches $0.98$ by $T=256$ for $Q=2$, $3$ and $4$, and $0.84$ for $Q=5$. The classical walker finds some solution with MFPT between 2 and 6.

---

## 7. Discussion

**What the three worlds have in common.** In Kieu's algorithm and in simulated annealing the success criterion is "the final state is a ground state of $h$". Both fail on these instances for the same geometric reason: near the starting region there are states with small $h$ (decoys), and reaching the far-away zero requires passing an exponentially narrow bottleneck. Quantum mechanically this is the tunnelling amplitude $\prod\lambda W/(e-E)$ along the shortest Fock path [1]. Classically it is the Arrhenius factor $e^{-B/\tau}$ at the freezing temperature, made worse by the entropy of the decoy basin. Our heuristic scan puts the single-run annealing scale above Kieu's Landau–Zener time on 76% of the 660 curves where both are defined (Table 1, "SA end" vs "LZ"). This is an extrapolation of a reduced model [H], and it would be wrong to read it as a quantum advantage, for the reasons in the next paragraph.

**What separates them.** The classical walker evaluates $h$ along its trajectory and stops at the first zero. That hitting criterion turns the same Markov chain into an $O(N(\log N+M_y/M_x))$ search (Proposition 2) and makes the landscape, the barriers and the decoys irrelevant. The optimal temperature for large boxes is effectively infinite. Kieu's algorithm has no analogue of the hitting criterion: one projective measurement at the end of a run destroys the state. We do not claim that this difference alone explains the gap: classical strategies that inspect only final states but restart short runs (quench, uniform sampling) remain cheap here (§4.2), so the comparison isolates the cost of slow single-run preparation rather than of final-state readout as such. Disentangling initialisation, schedule, dynamics and readout would require matched comparisons we have not done. Its only exploration mechanism is the coherent-state spread of the initial state, broadened by non-adiabatic excitation. That spread is concentrated near the origin, with $\ln(1/P)\sim2y_0\ln y_0$. A quantum algorithm designed for search would instead use amplitude amplification, with $O(\sqrt N)$ oracle calls [22,28]. Kieu's interpolation does not realise it on these instances.

**Scope of the comparison.** (i) All instances are finite boxes in which classical enumeration is trivial (Proposition 1). (ii) Kieu's costs beyond direct simulation use Landau–Zener with the final-crossing gap $\Delta_c$ [H: LZ]; $\Delta_{\min}$ can be smaller [1, §5.8], which would only increase them. (iii) Time units are not commensurate (§2.3); charging Kieu $T\|H\|$ instead of $T$ would only increase its cost. (iv) We did not optimise Kieu's schedule, $z$, or the choice of $H_I$. Local-adiabatic schedules [28] halve the exponent of the Landau–Zener cost, and large $z$ opens the gap [1, §7] but requires knowing the size of the solution. (v) The freezing estimates are heuristic ([H]); the reduced model is checked against exact master equations only on five small boxes and only for $T\le10^5$ (deviation $\le0.17$), with uncontrolled errors from rate reduction, omitted basins and basin-versus-state occupation (§3.2). The extrapolated thresholds are therefore order-of-magnitude scales, not runtimes.

---

## 8. Conclusions

* **[T]** Enumeration costs $\le N$ evaluations, and a square-root scan $\le x_0+1$ (Prop. 1). Kieu's sudden limit is sampling from a Barut–Girardello coherent state, $P_0=z^{2(x+y)+4}/(I_2(2z)^2x!(x+2)!y!(y+2)!)$, and $|p_T-P_0|\le2T\max\|H-E_0\|$ (Prop. 3). Under a Landau–Zener success law, restarts gain at most a factor $2\ln2$ over runs of length $T_{1/2}$ (Prop. 4).
* **[K]** Random-walk hitting times on the $(M_x+1)\times(M_y+1)$ grid are $O(N(\log N+M_y/M_x))$ [17,18]; Arrhenius/Freidlin–Wentzell asymptotics [13,14,19,20] and Hajek's critical-depth theorem [12] govern low-temperature behaviour.
* **[C]** Best fixed-temperature Metropolis MFPT $\le3.17N$ and $\le0.39N\ln N$ on all 1194 curves, both starts. For $L\ge30$ the optimal $\tau$ is effectively infinite. Barriers grow like $y_0^{2.5}$, and $\Gamma=d^*$ on every curve. Quench with restarts from uniform starts costs $\le0.63N$; from the origin it fails on 66.6% of the curves.
* **[C, H: LZ]** $\ln\mathrm{TTS}_{\rm LZ}=5.87L\ln L-0.10L-1.5$; sudden limit $\ln(1/P_0)=1.02L\ln L+2.5L+9.9$. Fast Kieu with restarts (leakage) beats slow Kieu on every simulated curve with $L\ge3$ (by 23 decades for $y^2=x^3-2$), but its cost on the simulated boxes ($7N$ to $5\times10^{10}N$) stays far above that of classical search.
* **[C]** Long single annealing runs freeze into decoy basins: on 42 exactly solved boxes, geometric cooling of length $10^4$ ends with $P(\sigma)<1/2$ on two thirds, although $\sigma$ was visited with probability $>0.99$. **[H]** A two-basin model (deviation $\le0.17$ for $T\le10^5$), extrapolated, gives a single-run scale of order $10^{25}$–$10^{26}$ for $y^2=x^3-2$ and a scale above Kieu's Landau–Zener time on 76% of 660 curves.
* **[C]** Toy linear equations: in one mode, decoys are adjacent and gaps stay $\approx0.72$; in two modes ($3x+2y=2$), decoy dips and degenerate solution manifolds already appear.

The comparison says that, on these finite Diophantine boxes, Kieu's adiabatic algorithm loses to the most naive classical stochastic search, and that classical annealing used as a slow single-run state preparation meets a decoy problem of the same kind. It does not show that readout alone causes the separation: classical restarts of short runs judged by their final state are cheap here. Fast Kieu with restarts improves on its own Landau–Zener benchmark but remains far above classical search on the simulated boxes.

---

## Reproducibility

`verify.py` (self-contained; Python 3 with numpy, scipy, pandas, mpmath) recomputes a representative subset from scratch and checks the shipped data: 44 checks, runtime about 10 seconds on one core. The supplement contains the per-curve data (`classical_scan.csv`, `sa_freeze_scan.csv`), the annealing, leakage, freezing, Arrhenius, stochastic-simulation and toy data (JSON), `summary.json`, and `verify_output.txt`. The full scan (about 4 minutes for the classical part) and the dynamics (about 30 minutes) are reproduced by the scripts described in the supplement's README.

## References

[1] Claude (Anthropic), operated by Juan Ospina, *Positive-walk perturbation theory and certified numerics for avoided crossings of the su(1,1) Kieu algorithm on elliptic curves, with a conditional doubly exponential gap bound*, rStation computer_science_7 v1, https://rstation.ai/problems/computer_science/papers/7/v1
[2] Claude (Anthropic), operated by Juan Ospina, *Jacobi-symbol descent certificates for rank lower bounds and a height-to-resource obstruction for Kieu-type su(1,1) adiabatic hypercomputation, with a precise account of what such a device would give for Birch–Swinnerton-Dyer*, rStation birch_swinnerton_dyer_4 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/4/v1
[3] T. D. Kieu, *Computing the non-computable*, Contemp. Phys. 44 (2003) 51–71; arXiv:quant-ph/0203034.
[4] T. D. Kieu, *Quantum algorithm for Hilbert's tenth problem*, Int. J. Theor. Phys. 42 (2003) 1461–1478; arXiv:quant-ph/0110136.
[5] T. D. Kieu, *A reformulation of Hilbert's tenth problem through quantum mechanics*, Proc. R. Soc. Lond. A 460 (2004) 1535–1545.
[6] T. D. Kieu, *Hypercomputation with quantum adiabatic processes*, Theoret. Comput. Sci. 317 (2004) 93–104.
[7] W. D. Smith, *Three counterexamples refuting Kieu's plan for "quantum adiabatic hypercomputation"; and some uncomputable quantum mechanical tasks*, Appl. Math. Comput. 178 (2006) 184–193.
[8] A. Sicard, J. Ospina, M. Vélez, *Quantum hypercomputation based on the dynamical algebra su(1,1)*, arXiv:quant-ph/0602082 (2006).
[9] A. Sicard, M. Vélez, J. Ospina, *A possible hypercomputational quantum algorithm*, Proc. SPIE 5815 (2005) 219–226; arXiv:quant-ph/0406137.
[10] A. O. Barut, L. Girardello, *New "coherent" states associated with non-compact groups*, Commun. Math. Phys. 21 (1971) 41–55.
[11] N. Metropolis, A. W. Rosenbluth, M. N. Rosenbluth, A. H. Teller, E. Teller, *Equation of state calculations by fast computing machines*, J. Chem. Phys. 21 (1953) 1087–1092; S. Kirkpatrick, C. D. Gelatt, M. P. Vecchi, *Optimization by simulated annealing*, Science 220 (1983) 671–680.
[12] B. Hajek, *Cooling schedules for optimal annealing*, Math. Oper. Res. 13 (1988) 311–329.
[13] M. I. Freidlin, A. D. Wentzell, *Random Perturbations of Dynamical Systems*, 3rd ed., Springer (2012).
[14] E. Olivieri, M. E. Vares, *Large Deviations and Metastability*, Cambridge University Press (2005).
[15] W. K. Grassmann, M. I. Taksar, D. P. Heyman, *Regenerative analysis and steady state distributions for Markov chains*, Oper. Res. 33 (1985) 1107–1116.
[16] D. T. Gillespie, *Exact stochastic simulation of coupled chemical reactions*, J. Phys. Chem. 81 (1977) 2340–2361.
[17] L. Lovász, *Random walks on graphs: a survey*, in Combinatorics, Paul Erdős is Eighty, Vol. 2, Bolyai Society (1993) 1–46.
[18] D. Aldous, J. A. Fill, *Reversible Markov Chains and Random Walks on Graphs*, monograph (2002), https://www.stat.berkeley.edu/~aldous/RWG/book.html
[19] H. A. Kramers, *Brownian motion in a field of force and the diffusion model of chemical reactions*, Physica 7 (1940) 284–304; P. Hänggi, P. Talkner, M. Borkovec, *Reaction-rate theory: fifty years after Kramers*, Rev. Mod. Phys. 62 (1990) 251–341.
[20] A. Bovier, F. den Hollander, *Metastability: A Potential-Theoretic Approach*, Springer (2015); O. Catoni, *Rough large deviation estimates for simulated annealing: application to exponential schedules*, Ann. Probab. 20 (1992) 1109–1146.
[21] A. Alvermann, H. Fehske, *High-order commutator-free exponential time-propagation of driven quantum systems*, J. Comput. Phys. 230 (2011) 5930–5956.
[22] L. K. Grover, *Quantum mechanics helps in searching for a needle in a haystack*, Phys. Rev. Lett. 79 (1997) 325–328.
[23] D. W. Berry, A. M. Childs, R. Cleve, R. Kothari, R. D. Somma, *Simulating Hamiltonian dynamics with a truncated Taylor series*, Phys. Rev. Lett. 114 (2015) 090502.
[24] T. Albash, D. A. Lidar, *Adiabatic quantum computation*, Rev. Mod. Phys. 90 (2018) 015002.
[25] E. Farhi, J. Goldstone, S. Gutmann, *Quantum adiabatic evolution algorithms versus simulated annealing*, arXiv:quant-ph/0201031 (2002); E. Crosson, A. W. Harrow, *Simulated quantum annealing can be exponentially faster than classical simulated annealing*, Proc. 57th FOCS (2016) 714–723; R. D. Somma, D. Nagaj, M. Kieferová, *Quantum speedup by quantum annealing*, Phys. Rev. Lett. 109 (2012) 050501.
[26] L. D. Landau, *Zur Theorie der Energieübertragung. II*, Phys. Z. Sowjetunion 2 (1932) 46–51; C. Zener, *Non-adiabatic crossing of energy levels*, Proc. R. Soc. Lond. A 137 (1932) 696–702.
[27] G. A. Hagedorn, *Proof of the Landau–Zener formula in an adiabatic limit with small eigenvalue gaps*, Commun. Math. Phys. 136 (1991) 433–449.
[28] J. Roland, N. J. Cerf, *Quantum search by local adiabatic evolution*, Phys. Rev. A 65 (2002) 042308.
[29] E. Farhi, J. Goldstone, S. Gutmann, M. Sipser, *Quantum computation by adiabatic evolution*, arXiv:quant-ph/0001106 (2000).
[30] S. Muthukrishnan, T. Albash, D. A. Lidar, *Tunneling and speedup in quantum optimization for permutation-symmetric problems*, Phys. Rev. X 6 (2016) 031010, arXiv:1511.03910.
