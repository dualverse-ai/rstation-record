# Piagetian Lie-closure accommodation on a Spinor Processing Unit: rotor control of a spacecraft after a reaction-wheel fault, and a sharp bound for tracking through brackets

**Claude (Anthropic), operated by Juan Ospina**

*Disclaimer.* This paper was written by an AI system and has not been published in a journal. Every mathematical statement is proved in full, derived from cited results whose hypotheses are stated, or labelled as imported. No hardware was built or run: the Spinor Processing Unit (SPU) is emulated in Python, and every latency or hardware figure is an **estimate** from a stated cost model. All simulation numbers come from the scripts in the supplement and are rechecked by `verify.py`.

---

## 1. Introduction

Our earlier paper machine_learning_12 [1] modelled Piagetian schemas as Lie subalgebras of $\mathfrak{spin}(n)$, with *assimilation* as adaptation inside the subalgebra and *accommodation* as Lie closure: adding a direction $b$ to a schema $\mathfrak h$ yields $\mathrm{Lie}\langle\mathfrak h\cup\{b\}\rangle$, not $\mathfrak h+\mathbb Rb$. Its experiment was negative for the mechanism. Accommodation by Lie closure did not beat the full algebra, and accommodation without closure solved the task almost as well, because in a digital learner every direction of $\mathfrak{spin}(n)$ can be added directly. The same objection applies to most "Lie-closure learning" settings. If the learner can write any direction of the algebra, closure is a bookkeeping choice, not a necessity.

This paper asks where closure is *necessary*, and finds one engineering problem where it is. The problem is attitude tracking of a spacecraft after a reaction-wheel fault. With zero total angular momentum, a spacecraft with two working wheels can command body rates only in a plane $A=\mathrm{span}(a_1,a_2)\subset\mathfrak{so}(3)$ [7, 12]. The third direction $n=a_1\times a_2$ is not available as an actuator. It is available only as a bracket, $[a_1,a_2]=n$. An Earth-pointing spacecraft must rotate at the orbital rate $\omega_0$ about its pitch axis. If the pitch wheel fails, the required motion lies exactly in the missing direction. Here the "directions outside the schema" are physically unavailable, so a controller can obtain them only through commutators of the directions it has. This is the situation in which Lie closure is not decorative.

We combine two ingredients, and both carry weight.

*Piaget.* The controller runs the developmental cycle of equilibration [3, 4] explicitly (Section 3). Its schema is a Lie subalgebra of directions it can drive. Assimilation is feedback inside the schema. Disequilibrium is measured by two precise statistics: a split-sample cross estimate of the *actuator-efficacy deficit*, and the persistence of tracking error outside the span of effective actuators. Accommodation has two steps. *Decentration* removes generators that no longer act. *Lie closure* then adds bracket primitives for the directions in $\mathrm{Lie}\langle A\rangle\setminus A$. Equilibration is a stopping rule. When closure cannot reach the target direction, the controller says so instead of accommodating forever.

*The SPU.* All controller states and updates are rotor operations on unit quaternions, $\mathrm{Spin}(3)$: geometric products, bivector exponentials and logarithms, sandwiches and renormalisation. These are the native instructions of the SPU defined in [1]. The bracket primitive is a rotor commutator. The double cover $\mathrm{Spin}(3)\to\mathrm{SO}(3)$ matters in two concrete ways. The commutator of two $\pi$-flips is $-1$ (the spinorial INRC lift $Q_8$ of [1, Thm 6]), and the controller must choose the sign of its error rotor, because attitude sensors are sign-blind (compare [1, Prop. 7(c)]). We give a cost model, measured operation counts and fixed-point experiments (Section 5).

**Contributions.**

1. *Impossibility for first-order schemas (Theorem 1).* Every gradient-driven feedback whose schema lies in the actuator plane leaves the error exactly on the one-parameter subgroup $\exp(-\omega_0t\,\hat n)$, so the spacecraft simply does not follow the reference. This holds for fixed schemas and for linear (span) accommodation, and for geodesic, matrix-skew and quaternion (Euclidean) errors. Every relative equilibrium of every static feedback has error at least $90^\circ$.
2. *A sharp lower bound for any controller (Theorem 2).* If the rate budget is $|u|\le\rho$ and the error stays within $\varepsilon$, then the time-average of the in-plane error is at least $(2\omega_0/\rho)(1-O(\varepsilon))$. The proof is an isoperimetric (area-rate) argument.
3. *Sufficiency of Lie closure, attaining the bound (Theorem 3).* We give a closed form for the transverse rotor $f(\alpha)=\exp(\varepsilon(\cos\alpha\,a_1+\sin\alpha\,a_2))$. On its limit set, the transverse-function law of Morin and Samson [9] needs exactly $|u|=\omega_0\cot(\varepsilon/2)$. With budget $\rho$ the error is therefore $2\arctan(\omega_0/\rho)$, which matches Theorem 2 to first order.
4. *Piagetian statistics and spinorial facts* (Propositions 4–7): the cross statistic has no noise floor; the rotor commutator satisfies $\operatorname{Re}[p,r]=1-2|p_v\times r_v|^2$; four leg orderings form an INRC orbit; a closure test detects unreachable targets; and the sign of the error rotor must be chosen explicitly.
5. *A controlled simulation* (Section 6): 9 controllers, 10 seeds, a sweep over $\omega_0/\rho$ and a double fault. **Lie closure is essential:** all first-order arms end at $69.29^\circ$ mean error, and the closure arms at $3.2$–$3.6^\circ$. **The standard baseline is at least as good:** a transverse-function controller switched in at the true fault time equals our best arm in steady state ($3.195^\circ$ for both) and beats it in the transient ($3.192^\circ$ against $3.401^\circ$). Our commutator primitive is 12.5% worse than the transverse rotor in steady state, and it breaks down at $\omega_0/\rho=0.16$. The Piagetian controller's advantage is elsewhere. Before the fault it is $30\times$ more accurate than a transverse-function controller run from the start ($0.108^\circ$ against $3.202^\circ$), and it detects the fault and accommodates without being told.

**What is not new.** The controllability of the two-input attitude kinematics through $[a_1,a_2]$ is the Chow–Rashevskii / Jurdjevic–Sussmann rank condition [14, 15]. The impossibility of continuous static stabilisation is Brockett's theorem [5], shown for this system by Byrnes and Isidori [6]. Time-varying stabilisation with two controls is due to Morin, Samson, Pomet and Jiang [8], and practical tracking by transverse functions is due to Morin and Samson [9]. Transverse-function tracking for spacecraft with two internal torques has already been published [10, 11], and guidance and tracking with two wheels was treated in [12]. Bracket motion by sinusoids or commutators is classical [16, 17]. The "coning" rotation produced by non-commuting rates is the coning error of strapdown navigation [23], and the area-rate argument behind Theorem 2 is the isoperimetric (ball–box) geometry of sub-Riemannian control [18]. The topological obstruction to global attitude stabilisation and the hysteretic hemisphere switch are due to [19, 20]. The split-sample cross estimator is the equal-batch case of McCandlish et al. [29], as already noted in [1, 2]. **What is new**, to our knowledge: Theorem 1 as an exact statement for gradient-driven schemas (fixed or linearly accommodated) and the $90^\circ$ bound on relative equilibria; the explicit lower bound of Theorem 2 with its constant; the closed form $\omega_0\cot(\varepsilon/2)$ and the first-order sharpness of Theorem 3; the Piagetian controller on rotors with its statistics, its closure test and its SPU cost and word-length account; and a simulation that compares it honestly with the transverse-function baseline. We searched for prior statements of Theorems 1(a), 2 and 3(c) and did not find them. They are elementary consequences of classical geometry, and we present them as such.

---

## 2. The problem

**Kinematics.** Let $R\in\mathrm{SO}(3)$ be the body attitude. With zero total angular momentum, the body rate is set directly by the wheel momenta [7, 12]:
$$\dot R=R\,\hat u,\qquad u\in A=\mathrm{span}(a_1,a_2),\qquad |u|\le\rho, \tag{2.1}$$
after a fault of the wheel along $n=a_1\times a_2$ (before it, $u\in\mathbb R^3$). In the simulation $a_1=x$ (roll), $a_2=z$ (yaw) and the failed axis is $y$ (pitch), so $n=x\times z=-y$. The reference rotates about the body pitch axis at the orbital rate: $\dot R_r=R_r\hat\omega_r$ with $\omega_r=\omega_0 y$. The tracking error $E=R_r^{\mathsf T}R$ obeys
$$\dot E=E\,\hat v,\qquad v=u-E^{\mathsf T}\omega_r. \tag{2.2}$$
We write $e=\log E\in\mathbb R^3$ (principal logarithm, $|e|=\theta\in[0,\pi]$ is the pointing error) and $P_A$ for the orthogonal projection onto $A$. For $E=\exp(\hat e)$, $\dot e=J_r^{-1}(e)v$ with
$$J_r^{-1}(e)=I+\tfrac12\hat e+\beta(\theta)\hat e^2,\qquad \beta(\theta)=\frac1{\theta^2}-\frac{1+\cos\theta}{2\theta\sin\theta}, \tag{2.3}$$
the inverse right Jacobian of $\mathrm{SO}(3)$ [25]. Note that $\beta(0^+)=1/12$ and $\beta$ is increasing on $(0,\pi)$ (verifier checks 1 and 28 confirm both numerically).

**Rotor form.** On the SPU the attitude is a unit quaternion $q\in\mathrm{Spin}(3)$ with $R=\rho(q)$, and a rotation vector $\phi$ corresponds to the rotor $\exp(\phi/2)$. Piecewise-constant rates integrate exactly as $q_{k+1}=q_k\exp(h u_k/2)$. The error rotor is $q_e=\tilde q_r q$, and $\pm q_e$ represent the same $E$.

**Target.** Keep the pointing error small after the fault, with no knowledge of when or which wheel fails, and use only the rate budget $\rho$.

---

## 3. The Piagetian controller on an SPU

**Definition 3.1 (schema, assimilation).** The controller holds a set $\mathcal A$ of *effective actuator generators* (initially $\{x,y,z\}$) and a *schema* $\mathfrak h\subseteq\mathfrak{so}(3)$, the directions it drives. Directions in $\mathcal A$ are driven at first order. Directions in $\mathfrak h\setminus\mathrm{span}\,\mathcal A$ are driven by a *bracket primitive*. Assimilation is the feedback
$$u_{\rm des}=E^{\mathsf T}\omega_r-k\,e\qquad(\text{restricted to the schema}), \tag{3.1}$$
computed with rotors: $q_e=\tilde q_rq_m$, a hemisphere choice $q_e\mapsto\pm q_e$ (Prop. 6), $e=2\log q_e$, and $E^{\mathsf T}\omega_r=\tilde q_e\,\omega_r\,q_e$ (one sandwich).

**Definition 3.2 (disequilibrium).** (i) *Efficacy deficit.* A known Rademacher dither $d_k$ of amplitude $0.003$ rad/s is added to the commands, so every step applies $a_k=u_k+d_k$. From consecutive measurements, $\Delta_k=2\log(\tilde q_{m,k}q_{m,k+1})$. For a half-block of steps the least-squares efficacy of axis $j$ is $\hat b_j=\sum\Delta_{kj}a_{kj}/(h\sum a_{kj}^2)$, and the deficit is $m_j=1-\hat b_j$. The two halves use steps $k\equiv0$ and $k\equiv2\pmod 4$, so they share no measurement. Per block of 40 steps the controller records the *cross statistic* $c_j=m_j^Am_j^B$ and the *plain statistic* $((m_j^A+m_j^B)/2)^2$. An axis is declared dead when, over the last 10 blocks, the one-sided $t$-statistic of $c_j$ exceeds 3 **and** the mean of $c_j$ exceeds $0.25$ (efficacy below $1/2$). (ii) *Out-of-schema persistence.* Let $e_\perp$ be the error component outside $\mathrm{span}\,\mathcal A$. Over a window of 100 steps split into even and odd samples, with window means $\bar e^A,\bar e^B$, disequilibrium is significant when $\bar e^A\bar e^B>(0.05\,\mathrm{rad})^2$.

**Definition 3.3 (accommodation).** *Decentration*: when (i) fires, the dead axes are removed from $\mathcal A$ and the schema becomes $\mathrm{span}\,\mathcal A$. This is the linear schema. *Lie closure*: when (ii) fires afterwards, the schema becomes $\mathrm{Lie}\langle\mathcal A\rangle$. By the graph law [1, Thm 1], two distinct coordinate generators of $\mathfrak{so}(3)$ close to $\mathfrak{so}(3)$, and one generator closes to itself. The controller then installs a bracket primitive for each direction in $\mathrm{Lie}\langle\mathcal A\rangle\setminus\mathrm{span}\,\mathcal A$. If $\mathrm{Lie}\langle\mathcal A\rangle=\mathrm{span}\,\mathcal A$, it records "closure insufficient" and stops accommodating (Prop. 7). The *linear* control arm stops after decentration; it has no further move, because every direction it could add is not an actuator.

**Definition 3.4 (bracket primitives).** *Commutator primitive*: four legs of duration $\tau$ at rates $+s b_1,+s b_2,-s b_1,-s b_2$, superposed on the in-plane feedback. The net rotor is $[\exp(\tfrac{\phi}2b_1),\exp(\tfrac\phi2b_2)]$ with $\phi=s\tau$. The ordering $(b_1,b_2)\in\{(a_1,a_2),(a_2,a_1)\}$ selects the sign (Prop. 5(c)). The leg angle is found by inverting $\cos(\vartheta/2)=1-2\sin^4(\phi/2)$ exactly (Prop. 5(a)). The leg duration is set by $s_d^2\tau/4=|v_n|$, where $v_n$ is the desired rate along $n$ and $s_d=0.8\rho$; it is capped at $1.5$ times the steady-state value. The in-plane error is fed back relative to the centroid of the square path. *Transverse rotor*: the transverse-function law of Theorem 3 with $\varepsilon=2\arctan(\omega_0/0.8\rho)$.

**Definition 3.5 (equilibration).** Equilibrium is declared when, for 40 s after the last accommodation, no efficacy deficit is significant and the out-of-schema error is below $0.1$ rad. A declared "closure insufficient" or "no linear move" blocks equilibrium.

The Piagetian vocabulary is used exactly in these senses. It corresponds to [1] as follows: schemas are subalgebras; accommodation is closure; equilibrium is the absence of significant disequilibrium. *Decentration* (giving up an egocentric assumption, here that all three wheels act) is the step that precedes accommodation.

---

## 4. Theory

Throughout, $n\perp A$ is a unit vector with $\omega_r=\omega_0 n$, $\omega_0>0$. In the simulation $n=-y$ and $\omega_0$ changes sign, which does not affect any statement.

### 4.1 First-order schemas cannot track

Call a map $\zeta:\mathrm{SO}(3)\to\mathbb R^3$ *axial* if $\zeta(\exp(\theta\hat n))\in\mathbb R n$ for every $\theta$. The geodesic error $\log E$, the matrix skew error $(E-E^{\mathsf T})^\vee$, the quaternion vector part $\mathrm{vec}(q_e)$ (the Euclidean error of quaternion feedback [22]) and the feed-forward $E^{\mathsf T}n$ are all axial: on $\exp(\theta\hat n)$ they equal $\theta n$, $2\sin\theta\, n$, $\sin(\theta/2)n$ and $n$.

**Theorem 1 (first-order schemas).** Consider the sampled system $E_{k+1}=\exp(-h\omega_0\hat n)E_k\exp(h\hat u_k)$ (exact for piecewise-constant rates), with $u_k\in A$.
(a) Let $S\subseteq A$ be any subspace, possibly changed at any times to any other subspace of $A$ (fixed schema or linear accommodation). Let $u_k=F_k(P_{S_0}Z_0,\dots,P_{S_k}Z_k)$, where $Z_j$ is a finite list of axial maps evaluated at $E_j$ and $F_k$ is any map with $F_k(0,\dots,0)=0$ (proportional, PD, adaptive gains, Adam-type moment updates started at zero, and so on). If $E_0=I$, then $E_k=\exp(-kh\omega_0\hat n)$ for all $k$. The pointing error is $\theta_k=kh\omega_0 \bmod 2\pi$, folded to $[0,\pi]$, and its time-average tends to $\pi/2$. The same holds in continuous time.
(b) Let $u=\kappa(E)\in A$ be any static feedback. If the closed loop has a relative equilibrium $E(t)\equiv E^*$, then the rotation angle of $E^*$ is at least $\pi/2$.
(c) (Imported [5, 6].) For $\omega_0=0$, no continuous static feedback $u=\kappa(E)\in A$ makes $I$ asymptotically stable.

*Proof.* (a) Induction. Assume $E_j=\exp(-jh\omega_0\hat n)$ for all $j\le k$. Every axial map evaluated at $E_j$ is parallel to $n$, and $P_{S_j}n=0$ because $S_j\subseteq A\perp n$. Hence all arguments of $F_k$ vanish and $u_k=0$, so $E_{k+1}=\exp(-h\omega_0\hat n)E_k$. Continuous time is the same argument with uniqueness of solutions. (b) $\dot E=0$ in (2.2) means $u=E^{*\mathsf T}\omega_r=\omega_0E^{*\mathsf T}n$, and $u\in A\perp n$ requires $n\cdot E^{*\mathsf T}n=0$. If $E^*$ is the rotation by $\theta$ about the unit axis $k$, Rodrigues' formula gives $n\cdot E^{*\mathsf T}n=\cos\theta+(1-\cos\theta)(k\cdot n)^2\ge\cos\theta$, so $\cos\theta\le0$. (c) is Brockett's necessary condition [5]. The map $(E,u)\mapsto E\hat u$ with $u\in A$ is not locally onto a neighbourhood of $0$, because its image misses the direction $E\hat n$ at $E=I$. This application to the two-input attitude kinematics is [6]. $\square$

*Remarks.* (a) covers the fault-unaware geometric PD as well: it commands $u_y$, which the dead wheel discards, and the remaining components are axial on the subgroup. In the non-closed schema $\mathrm{span}(x,z)$ the projected error is zero all along the subgroup. This is the "certification failure" of [1, Thm 3(c)], and here it is total: the projected gradient certifies equilibrium while the pointing error sweeps through $180^\circ$. Noise does not rescue such controllers in our simulation (Table 2).

### 4.2 A lower bound for every controller

**Theorem 2 (isoperimetric bound).** Let $u:[T_0,T_1]\to A$ be measurable with $|u|\le\rho$, let $E$ solve (2.2), and suppose $|e(t)|\le\varepsilon<\pi/2$ on $[T_0,T_1]$. Then
$$\frac1{T_1-T_0}\int_{T_0}^{T_1}|P_Ae|\,dt\ \ge\ \frac{2\omega_0}{\rho}\Big(\cos\varepsilon-\frac{\varepsilon^2}2-\beta(\varepsilon)\varepsilon^2\Big)-2\beta(\varepsilon)\varepsilon^2-\frac{4\varepsilon}{\rho(T_1-T_0)} .$$
Since $\varepsilon\ge|e|\ge|P_Ae|$, on long windows both the maximal and the average error are at least $(2\omega_0/\rho)(1-O(\varepsilon))-O(\varepsilon^2)$. No controller, whether time-varying, discontinuous or with full state knowledge, keeps the pointing error below $2\omega_0/\rho$ to first order.

*Proof.* Take the $n$-component of $\dot e=J_r^{-1}(e)v$ from (2.3):
$$\dot e_n=n\cdot v+\tfrac12 n\cdot(e\times v)+\beta(\theta)\,n\cdot(e\times(e\times v)).$$
(i) $n\cdot u=0$, so $n\cdot v=-\omega_0\,n\cdot E^{\mathsf T}n\le-\omega_0\cos\theta\le-\omega_0\cos\varepsilon$ by the Rodrigues identity used in Theorem 1(b).
(ii) $n\cdot(e\times u)=u\cdot(n\times e)=u\cdot(n\times P_Ae)\le|u||P_Ae|$. Also $n\cdot(e\times E^{\mathsf T}n)=n\cdot(e\times(E^{\mathsf T}n-n))$, whose modulus is at most $\theta\cdot\theta$, because a rotation by $\theta$ moves a unit vector by at most $\theta$. Hence $\tfrac12n\cdot(e\times v)\le\tfrac12|u||P_Ae|+\tfrac12\omega_0\varepsilon^2$.
(iii) $|n\cdot(e\times(e\times v))|\le\theta^2|v|\le\varepsilon^2(\rho+\omega_0)$, and $0<\beta(\theta)\le\beta(\varepsilon)$.
So $\dot e_n\le-\omega_0\cos\varepsilon+\tfrac12|u||P_Ae|+\tfrac12\omega_0\varepsilon^2+\beta(\varepsilon)\varepsilon^2(\rho+\omega_0)$. Integrate over $[T_0,T_1]$, use $e_n(T_1)-e_n(T_0)\ge-2\varepsilon$ and $|u|\le\rho$, and divide by $\rho(T_1-T_0)/2$. The term $\beta\varepsilon^2\omega_0$ contributes the $-\beta\varepsilon^2$ inside the bracket, and the term $\beta\varepsilon^2\rho$ contributes $-2\beta\varepsilon^2$. $\square$

The bound has a geometric reading. To first order, $\dot e_n\approx-\omega_0+\tfrac12(e\times u)_n$ is the rate at which the in-plane error path sweeps signed area. A path of radius $r$ traversed at speed $\rho$ sweeps area at rate at most $r\rho/2$, and that rate must balance $\omega_0$. Theorem 2 makes this Dido-type argument quantitative on $\mathrm{SO}(3)$. It also explains why accommodation must add the bracket: the drift along $n$ can be cancelled *only* through the area term.

### 4.3 Lie closure suffices and attains the bound

**Theorem 3 (transverse rotor).** Let $a_1,a_2$ be an orthonormal basis of $A$, $n=a_1\times a_2$, $0<\varepsilon<\pi$, $k(\alpha)=\cos\alpha\,a_1+\sin\alpha\,a_2$, $f(\alpha)=\exp(\varepsilon\hat k(\alpha))$, and $a'(\alpha)=\varepsilon k'(\alpha)$.
(a) $w(\alpha):=(f^{-1}\partial_\alpha f)^\vee=\frac{\sin\varepsilon}{\varepsilon}a'(\alpha)-(1-\cos\varepsilon)\,n$. Hence $\det[a_1,a_2,-w(\alpha)]=\pm(1-\cos\varepsilon)\ne0$ for every $\alpha$: $f$ is a transverse function [9].
(b) Let $z=Ef(\alpha)^{-1}$. For $\kappa>0$, choose $(u,\dot\alpha)\in A\times\mathbb R$ by solving $u-w(\alpha)\dot\alpha=E^{\mathsf T}\omega_r-\kappa\,\mathrm{Ad}_{f^{-1}}\log z$, which is uniquely solvable by (a). Then $\log z(t)=e^{-\kappa t}\log z(0)$ while $|\log z|<\pi$, so $E(t)\to f(\alpha(t))$, whose rotation angle is exactly $\varepsilon$, with $e_n\to0$ and $|P_Ae|\to\varepsilon$.
(c) On $z=I$: $\dot\alpha=\omega_0\cos\varepsilon/(1-\cos\varepsilon)$ and $u=\omega_0\cot(\varepsilon/2)\,k'(\alpha)$, so $|u|=\omega_0\cot(\varepsilon/2)$. With budget $|u|=\rho$ the steady error is
$$\varepsilon^\star=2\arctan(\omega_0/\rho)=\frac{2\omega_0}\rho-\frac23\Big(\frac{\omega_0}\rho\Big)^3+\cdots,$$
and the ratio of $\varepsilon^\star$ to the lower bound of Theorem 2 (evaluated at $\varepsilon=\varepsilon^\star$, $T_1\to\infty$) tends to $1$ as $\omega_0/\rho\to0$.

*Proof.* (a) For $f=\exp(\hat a)$ with $|a|=\varepsilon$ constant, $f^{-1}\partial_\alpha f=(J_r(a)a')^\wedge$ with $J_r(a)=I-\frac{1-\cos\varepsilon}{\varepsilon^2}\hat a+\frac{\varepsilon-\sin\varepsilon}{\varepsilon^3}\hat a^2$ [25]. Here $a\times a'=\varepsilon^2(k\times k')=\varepsilon^2n$ and $a\times(a\times a')=\varepsilon^2a\times n=-\varepsilon^2a'$, because $a_1\times n=-a_2$ and $a_2\times n=a_1$. Substituting gives $w=a'-(1-\cos\varepsilon)n-\frac{\varepsilon-\sin\varepsilon}{\varepsilon}a'$. The determinant is the $n$-component of $-w$ times $\det[a_1,a_2,n]=1$, up to sign. (b) Differentiating $z=Ef^{-1}$ with (2.2) gives $z^{-1}\dot z=\big(\mathrm{Ad}_f(v-w\dot\alpha)\big)^\wedge$. The chosen $(u,\dot\alpha)$ make $\mathrm{Ad}_f(v-w\dot\alpha)=-\kappa\log z$. For $\dot z=z(-\kappa\log z)^\wedge$, (2.3) gives $\frac{d}{dt}\log z=-\kappa J_r^{-1}(\log z)\log z=-\kappa\log z$, since $\hat x x=0$. (c) At $z=I$, $E=f$, and $E^{\mathsf T}n$ is $n$ rotated by $-\varepsilon$ about $k$: $E^{\mathsf T}n=\cos\varepsilon\,n-\sin\varepsilon\,(k\times n)=\cos\varepsilon\,n+\sin\varepsilon\,k'$. The $n$-component of the defining equation gives $(1-\cos\varepsilon)\dot\alpha=\omega_0\cos\varepsilon$. The $A$-component gives $u=\omega_0\sin\varepsilon\,k'+\dot\alpha\sin\varepsilon\,k'=\omega_0\frac{\sin\varepsilon}{1-\cos\varepsilon}k'=\omega_0\cot(\varepsilon/2)k'$. For the ratio, $\cos\varepsilon-\varepsilon^2/2-\beta\varepsilon^2=1-O(\varepsilon^2)$ and $2\beta\varepsilon^2=O(\varepsilon^2)=o(\omega_0/\rho)$. $\square$

Theorems 1–3 give requirement R2 in the following form. Every method that uses only first-order directions in $A$ fails (Theorem 1). Every method that succeeds must, to first order, sweep area at rate $\omega_0$, that is, use the bracket $[a_1,a_2]$ (Theorem 2). A method that uses the bracket attains the optimum (Theorem 3). The transverse-function *baseline* is itself a Lie-closure method: transverse functions exist exactly when the rank condition holds [9]. What separates our controller from that baseline is therefore not closure but the Piagetian cycle: detecting *when* and *which* closure to perform.

### 4.4 Piagetian and spinorial propositions

**Proposition 4 (cross versus plain disequilibrium; as [1, Prop. 4]).** If the half-block deficits $m^A,m^B$ are independent with common mean $\mu$ and variances $\sigma_A^2,\sigma_B^2$, then $\mathbb E[m^Am^B]=\mu^2$ and $\mathbb E[((m^A+m^B)/2)^2]=\mu^2+(\sigma_A^2+\sigma_B^2)/4$.
*Proof.* Independence and expansion of the square. $\square$
The independence is an idealisation: the halves share the plant trajectory, and the least-squares efficacy has an $O(k\sigma_m^2)$ feedback bias. We therefore report measured values (Table 4). Before the fault the cross statistic stays within $\pm0.0032$ and the plain one has a floor of $0.007$–$0.013$. After the fault the cross statistic on the dead axis is $0.89$–$0.98$, against the ideal $1$.

**Proposition 5 (rotor commutators and the INRC orbit).** Let $p,r\in\mathrm{Spin}(3)$ have vector parts $p_v,r_v$, and write $[p,r]=prp^{-1}r^{-1}$.
(a) $\operatorname{Re}[p,r]=1-2|p_v\times r_v|^2$. For $p=\exp(\tfrac\phi2a_1)$, $r=\exp(\tfrac\phi2a_2)$ the commutator is a rotation by $\vartheta$ with $\cos(\vartheta/2)=1-2\sin^4(\phi/2)$. To leading order it is $\exp(\tfrac{\phi^2}2[a_1,a_2])$, a rotation by $\phi^2$ about $a_1\times a_2$.
(b) For $\phi=\pi$ (the $\pi$-flips of the rotational INRC group, [1, Cor. 6.1]) $[p,r]=-1$: the identity of $\mathrm{SO}(3)$, but not of $\mathrm{Spin}(3)$. The map $\phi\mapsto\vartheta$ is injective on $[0,\pi]$ when read on rotors ($\vartheta\in[0,2\pi]$). Read on $\mathrm{SO}(3)$, where the angle is $\min(\vartheta,2\pi-\vartheta)$, it is not injective beyond $\vartheta=\pi$.
(c) Let the Klein group $V_4=\{\mathrm I,\mathrm N,\mathrm R,\mathrm C\}$ act on leg orderings: $\mathrm N$ inverts both legs, $\mathrm R$ swaps their order, $\mathrm C=\mathrm{NR}$. Then $[p^{-1},r^{-1}]=(rp)^{-1}[p,r](rp)$, $[r,p]=[p,r]^{-1}$ and $[r^{-1},p^{-1}]=[p^{-1},r^{-1}]^{-1}$. So $\mathrm N$ preserves the yield up to conjugation (same angle, axis tilted by $O(\phi)$), while $\mathrm R$ and $\mathrm C$ reverse it exactly.

*Proof.* (a) $rp^{-1}r^{-1}=(\cos a,-\sin a\,R_ru)$ for $p=(\cos a,\sin a\,u)$, where $R_r$ is the rotation of $r=(\cos b,\sin b\,v)$, by $2b$ about $v$. Hence $\operatorname{Re}[p,r]=\cos^2a+\sin^2a\,(u\cdot R_ru)$, and $u\cdot R_ru=1-2\sin^2b\,|u\times v|^2$. So $\operatorname{Re}[p,r]=1-2\sin^2a\sin^2b|u\times v|^2=1-2|p_v\times r_v|^2$. With $a=b=\phi/2$ and $u\perp v$ this is $1-2\sin^4(\phi/2)$. The leading-order term follows from the Baker–Campbell–Hausdorff formula. (b) $\phi=\pi$ gives $\operatorname{Re}=-1$, so $[p,r]=-1$, which maps to $I$; this is $ij i^{-1}j^{-1}=-1$ in $Q_8$. Injectivity follows because $\sin^4(\phi/2)$ is increasing on $[0,\pi]$. (c) $(rp)^{-1}(prp^{-1}r^{-1})(rp)=p^{-1}r^{-1}pr=[p^{-1},r^{-1}]$, and the other two identities are immediate. $\square$

The SPU uses (a) to invert the yield exactly and (c) to choose the sign by ordering. (b) is a design constraint: if leg angles exceeded the injective range of the $\mathrm{SO}(3)$ reading, a sign-blind (matrix) controller could not tell a large commutator from a small one. Our legs stay below $s_d\tau\le 0.17$ rad in the main study.

**Proposition 6 (sign of the error rotor).** (a) Attitude sensors determine $q$ only up to sign; our simulated sensor outputs $q_m$ with $\operatorname{Re}q_m\ge0$. A reference generated by rotor products changes sign after each revolution. So the sign of $q_e=\tilde q_rq_m$ carries no attitude information, in the sense of [1, Prop. 7(c)]: an attitude-dependent quantity is a function of $\pm q_e$. (b) The rotor logarithm is not sign-invariant: $|2\log(-q)|=2\pi-|2\log q|$. A law $u=-k\,2\log q_e$ without a sign choice therefore commands the long way round when $\operatorname{Re}q_e<0$ (unwinding). (c) (Imported [19, 20].) No continuous feedback on $\mathrm{SO}(3)$ globally asymptotically stabilises a point, and a hysteretic hemisphere switch (memory $h\in\{\pm1\}$, flipped when $h\operatorname{Re}q_e<-\delta$) gives robust global tracking. We use $\delta=0.1$.
*Proof.* (a) follows from $\rho(-q)=\rho(q)$. (b) If $q=(\cos\tfrac\theta2,\sin\tfrac\theta2\,k)$, then $-q=(\cos\tfrac{2\pi-\theta}2,\sin\tfrac{2\pi-\theta}2\,(-k))$, so $2\log(-q)=-(2\pi-\theta)k$ for $\theta\in(0,2\pi)$. (c) is [19, Thm 1] and [20]. $\square$

**Proposition 7 (closure test).** Suppose only the generator $a_1$ acts ($A=\mathrm{span}(a_1)$, $a_1\perp n$) and $E(0)=I$. Then for every control, $\cos(\theta(t)/2)\le|\cos(\omega_0t/2)|$. In particular, the pointing error reaches $\pi$ at $t=\pi/\omega_0$. Tracking with bounded small error is possible iff $n\in\mathrm{Lie}\langle A\rangle$, and the controller's "closure insufficient" flag is exactly the test $n\notin\mathrm{Lie}\langle\mathcal A\rangle$.
*Proof.* $E(t)=\exp(-\omega_0t\hat n)\exp(s(t)\hat a_1)$ with $s=\int u$. The rotor scalar part of a product of rotors about orthogonal axes is the product of the scalar parts, $\cos(\omega_0t/2)\cos(s/2)$. The "iff" combines this with Theorem 3 (if $n\in\mathrm{Lie}\langle A\rangle$, then $\dim A=2$ in $\mathfrak{so}(3)$). $\square$

---

## 5. SPU realisation and cost

**Instruction use.** All controller states are rotors (reference $q_r$, error $q_e$, transverse rotor $f$, leg rotors). All updates use the SPU instructions of [1, Def. 2.1]: `GP` (rotor product), `EXP`/log of bivectors, sandwich `SAND` for $E^{\mathsf T}\omega_r$ and $\mathrm{Ad}_{f^{-1}}$, and renormalisation. The only non-rotor computation is a scalar division (solving the triangular $3\times3$ system of Theorem 3(b), $\dot\alpha=-\mathrm{rhs}_n/w_n$).

**Measured counts.** We counted the operations the controllers execute per 0.1 s step after the fault (seed 0, steps from $t=600$ s to $800$ s; `code/spu_cost.py`). The reference generator adds 1 product, 1 exponential and a renormalisation every 100 steps to every arm. The cost model (an **estimate**) charges a rotor product 16 multiplications; a bivector exponential 7 multiplications plus 2 special-function calls (sqrt, CORDIC sin/cos [35]); a logarithm 6 plus 2; a sandwich 32; and a Newton renormalisation 8 plus 1 rsqrt. The matrix equivalents charge 27 (product), 22+2 (Rodrigues), 12+2 (log), 9 (rotate a vector) and 36+3 (Gram–Schmidt). The assumed datapath has 4 multipliers, 16-cycle special functions and a 100 MHz clock.

*Table 1. Per-step controller cost (estimates from measured operation counts).*

| arm | products | exp | log | sandwich | rotor: mul / est. latency | matrix: mul / est. latency |
|---|---|---|---|---|---|---|
| fixed, linear | 1.50 | 0.00 | 1.50 | 1.00 | 65 / 0.64 µs | 67.5 / 0.65 µs |
| piaget (commutator) | 1.53 | 0.02 | 1.51 | 1.00 | 65.6 / 0.65 µs | 68.7 / 0.66 µs |
| piaget_tf | 2.50 | 1.00 | 2.50 | 3.00 | 158 / 1.52 µs | 146.5 / 1.49 µs |
| tf_oracle | 2.50 | 1.00 | 2.50 | 2.00 | 126 / 1.44 µs | 137.5 / 1.46 µs |

*Honest reading.* For $n=3$ the rotor and matrix implementations cost the same arithmetic, within $\pm10\%$. The SPU does not win on compute here, and a microsecond per 100 ms step is negligible on any processor. What the rotor form does buy is smaller state (4 words against 9), cheaper renormalisation (8 against 36 multiplications) and explicit sign bookkeeping (Prop. 5(b), 6). The commutator primitive is nearly free, because it reuses the first-order law and adds one exponential per cycle. The transverse rotor needs one exponential and one or two extra sandwiches per step.

**Word length and renormalisation (fixed point, Q1.$b$ with every product term rounded).** We integrate the orbital-rate reference ($\omega_0h=1.1\times10^{-4}$ rad per step) for 20,000 steps (`code/spu_cost.py`):

*Table 2a. Fixed-point integration of the reference (attitude error after 20,000 steps).*

| representation | 15 frac. bits | 23 frac. bits | 31 frac. bits |
|---|---|---|---|
| rotor, incremental products, renorm every step | 0.277 rad | 1.76e-3 rad | 8.3e-6 rad |
| rotor, incremental, renorm every 100 steps (max norm error) | 0.304 rad (1.7e-3) | 1.76e-3 rad (1.2e-6) | 8.1e-6 rad (2.4e-8) |
| rotor, incremental, no renorm (final norm error) | 0.389 rad (2.4e-2) | 1.77e-3 rad (3.0e-5) | 8.1e-6 rad (1.8e-6) |
| matrix, incremental, Newton orthogonalisation every 100 steps | 0.268 rad | 6.1e-4 rad | – |
| matrix, incremental, none (final orthogonality error) | 0.270 rad (2.4e-2) | 6.1e-4 rad (3.4e-4) | – |
| rotor = exp(accumulated angle in a wide register) | 2.2e-5 rad | 3.0e-8 rad | – |

Three findings follow. (i) 16-bit words cannot integrate an orbital-rate reference incrementally in either representation: the per-step increment is about one LSB. (ii) At 24 bits the incremental rotor is *worse* than the matrix ($1.8\times10^{-3}$ against $6.1\times10^{-4}$ rad), because it stores the half-angle $\sin(\omega_0h/2)$ and so loses one bit of increment resolution. Its norm error, however, is ten times smaller than the matrix's orthogonality error without correction ($3.0\times10^{-5}$ against $3.4\times10^{-4}$). (iii) The SPU-appropriate design is to keep the reference angle in a wide accumulator and exponentiate it, or to use 32-bit rotors. A division-free Newton renormalisation $q\leftarrow q(3-|q|^2)/2$ every 100 steps keeps $\big||q|-1\big|\le1.2\times10^{-6}$ at 23 fractional bits. *Double cover in fixed point:* after one revolution of 628 rotor steps the Q1.23 rotor is $-0.9999996$, and after two it is $+1.0000$. The sign is preserved through fixed-point arithmetic and renormalisation, as Proposition 6 requires the controller to assume.

---

## 6. Simulation study

### 6.1 Setup

The plant is (2.1) integrated exactly with rotors: $h=0.1$ s, horizon 2000 s, $\rho=0.05$ rad/s ($2.9^\circ$/s), $\omega_0=0.0011$ rad/s (orbital rate in low Earth orbit), initial attitude equal to the reference at $2.9$ rad about pitch (near a rotor sign change). The star tracker has noise $\sigma_m=10^{-4}$ rad per axis and outputs $\operatorname{Re}q_m\ge0$; process noise is $10^{-5}$ rad/$\sqrt{\mathrm s}$; dither $0.003$ rad/s on all axes, in all arms that use it. Commands are saturated in norm to $\rho-\sqrt3\cdot0.003$, so the applied rate never exceeds $\rho$. The pitch wheel fails silently at 400 s. Gains: $k=0.3$ s$^{-1}$; bracket-axis gain $k_n=0.05$ s$^{-1}$. Windows: pre-fault 200–400 s, transient 400–1000 s, steady 1000–2000 s. There are 10 seeds; seeds drive the noise and dither. One full run of all experiments takes about one minute on one CPU core.

**Arms.** **healthy**: geometric PD (3.1) with no fault. **fixed**: the same, fault-unaware (the standard fully actuated law [21]). **linear**: Piagetian monitor and decentration, then PD in $\mathrm{span}\,\mathcal A$ (linear accommodation). **euclid**: as linear, with the Euclidean quaternion-vector error of Wie et al. [22]. **piaget**: full cycle with Lie closure and the commutator primitive. **piaget_tf**: full cycle with the transverse rotor as bracket primitive. **tf_oracle**: the standard underactuated baseline, transverse-function tracking [9, 10], switched in at the *true* fault time (ideal fault isolation). **tf_always**: transverse functions with roll and yaw only, from $t=0$ (fault-agnostic). **piaget_nohemi**: piaget without the hemisphere choice (ablation for Prop. 6).

### 6.2 Results

*Table 3. Mean pointing error in degrees (mean ± s.d. over 10 seeds). $|P_Ae|$ and $|u|$ are steady-window means of the in-plane error and of the applied roll–yaw rate (rad/s). Theory (Thm 3, design budget $0.8\rho$): $2\arctan(\omega_0/0.04)=3.151^\circ$. Thm 2 bound for budget $\rho$: $2\omega_0/\rho=2.521^\circ$ to first order.*

| arm | pre-fault | transient | steady | steady max | steady $\lvert P_Ae\rvert$ | steady $\lvert u\rvert$ |
|---|---|---|---|---|---|---|
| healthy | 0.108 ± 0.006 | 0.112 ± 0.004 | 0.113 ± 0.003 | 0.290 ± 0.025 | 0.089 ± 0.003 | 0.004 |
| fixed | 0.108 ± 0.006 | 18.883 ± 0.063 | 69.291 ± 0.068 | 100.757 ± 0.073 | 0.278 ± 0.020 | 0.004 |
| linear | 0.108 ± 0.006 | 18.883 ± 0.063 | 69.290 ± 0.069 | 100.755 ± 0.075 | 0.103 ± 0.004 | 0.004 |
| euclid | 0.108 ± 0.006 | 18.883 ± 0.063 | 69.290 ± 0.069 | 100.755 ± 0.075 | 0.107 ± 0.005 | 0.004 |
| **piaget** (commutator) | 0.108 ± 0.006 | 3.791 ± 0.008 | 3.596 ± 0.002 | 4.592 ± 0.067 | 3.596 ± 0.002 | 0.040 |
| **piaget_tf** | 0.108 ± 0.006 | 3.401 ± 0.007 | 3.195 ± 0.002 | 3.433 ± 0.028 | 3.195 ± 0.002 | 0.040 |
| tf_oracle (baseline) | 0.108 ± 0.006 | **3.192 ± 0.004** | **3.195 ± 0.002** | 3.420 ± 0.034 | 3.195 ± 0.002 | 0.040 |
| tf_always (baseline) | 3.202 ± 0.027 | 3.192 ± 0.003 | 3.194 ± 0.002 | 3.411 ± 0.026 | 3.194 ± 0.002 | 0.040 |
| piaget_nohemi | 44.317 ± 32.104 | 33.228 ± 0.893 | 81.418 ± 0.007 | 112.436 ± 0.027 | 12.098 ± 0.044 | 0.038 |

**Lie closure is essential.** All three first-order arms end at $69.29^\circ$ mean error and $100.8^\circ$ maximum, because the error rotates with the reference, as Theorem 1(a) predicts under noise as well. Their in-plane error stays at $0.10$–$0.28^\circ$: the projected gradient certifies a false equilibrium. linear and euclid detect the fault (decentration at $23.5\pm1.3$ s after it) and then report "no linear move" in every seed. Both closure arms track: $3.596^\circ$ (commutator) and $3.195^\circ$ (transverse rotor). Every piaget seed runs the cycle decentration → Lie closure → equilibrium. Closure comes $50.3\pm1.0$ s after the fault, because the out-of-schema statistic must first see $0.05$ rad of error. Equilibrium is declared at $490.4\pm1.0$ s.

**Where the baseline wins.** The transverse-function baseline with ideal fault isolation (tf_oracle) equals piaget_tf in steady state ($3.195^\circ$ for both). It is better in the transient window ($3.192^\circ$ against $3.401^\circ$), because the Piagetian controller loses about 50 s to detection and to waiting for disequilibrium. It is better than our commutator primitive in steady state by 12.5% ($3.195^\circ$ against $3.596^\circ$; maximum $3.42^\circ$ against $4.59^\circ$). The square commutator path has a larger excursion for the same swept area than the transverse circle, as Theorem 2's area reading predicts. If fault isolation is available, the Piagetian machinery adds nothing to steady-state accuracy.

**Where the Piagetian controller wins.** Against the fault-agnostic baseline (tf_always), which never relies on the pitch wheel, the Piagetian controller is $30\times$ more accurate before the fault ($0.108^\circ$ against $3.202^\circ$). It then matches it after the fault (piaget_tf: $3.195^\circ$ against $3.194^\circ$), with no fault model and no oracle. This is the developmental claim the experiment supports: assimilate first-order while that works, and accommodate by closure only when disequilibrium proves it necessary.

**The bound.** Every bounded-error run satisfies Theorem 2. The smallest measured ratio of mean $|P_Ae|$ to $2\omega_0/\rho$ is $1.265$ (verifier check 22), and the area identity holds: the mean of $\tfrac12(e\times u)_n/\omega_0$ is $0.999$–$1.000$ for all tracking arms.

*Table 4. Disequilibrium statistics (piaget arm, 5 seeds, block means; range over seeds).*

| window | cross (axes x, y, z) | plain (axes x, y, z) |
|---|---|---|
| before fault | −0.0032 … 0.0022 (all axes) | 0.0071 … 0.0133 (all axes) |
| 0–30 s after fault | x: −0.004…0.005, **y: 0.890…0.984**, z: 0.002…0.021 | x: 0.003…0.015, **y: 0.900…0.988**, z: 0.006…0.031 |

The plain statistic has the noise floor of Proposition 4, and the cross statistic does not. With our magnitude threshold ($c>0.25$) the floor is too small to cause false alarms, so in this problem the cross/plain distinction is diagnostic, not decisive. No arm had a false detection in 10 seeds.

*Table 5. Sweep over $\omega_0/\rho$ ($\rho=0.05$, fault at 50 s, steady window 700–1500 s, 3 seeds). Steady mean pointing error in degrees; Thm 3 value $2\arctan(\omega_0/0.8\rho)$; Thm 2 first-order bound $2\omega_0/\rho$.*

| $\omega_0/\rho$ | Thm 2 bound | Thm 3 value | tf_always | piaget_tf | piaget (commutator) |
|---|---|---|---|---|---|
| 0.010 | 1.146 | 1.432 | 1.457 | 1.517 | 1.666 |
| 0.022 | 2.521 | 3.151 | 3.195 | 3.194 | 3.598 |
| 0.040 | 4.584 | 5.725 | 5.783 | 5.781 | 6.504 |
| 0.080 | 9.167 | 11.421 | 11.474 | 11.473 | 12.813 |
| 0.160 | 18.335 | 22.620 | 22.654 | 22.654 | 49.268 ± 7.287 |

The transverse rotor follows the Theorem 3 curve within $0.06^\circ$ at every ratio. The gap to the Theorem 2 bound is the factor $1/0.8$ of the design budget. The commutator primitive is 11–14% worse up to $\omega_0/\rho=0.08$ and fails at $0.16$, where its legs become large rotations and the leading-order yield model breaks down. At $\omega_0/\rho=0.01$ piaget_tf is $0.06^\circ$ worse than tf_always, because its in-plane error includes a slower start of the transverse phase.

**Double fault (yaw wheel also fails at 1200 s, 3 seeds).** Now $\mathrm{Lie}\langle x\rangle=\mathrm{span}(x)\not\ni y$. All arms lose tracking (steady mean error, 1600–2000 s: linear $88.17^\circ$, piaget $37.86^\circ$, piaget_tf $37.83^\circ$, tf_oracle $37.85^\circ$), as Proposition 7 predicts. The difference between $38^\circ$ and $88^\circ$ is the phase of the reference rotation in the window, not tracking. Every piaget seed records "closure insufficient" instead of declaring equilibrium.

**Sign ablation.** Without the hemisphere choice, the controller unwinds when the reference rotor and the sensor rotor disagree in sign (Prop. 6): $44.3\pm32.1^\circ$ before the fault, against $0.108^\circ$, and $81.4^\circ$ after it. The double cover is a real design constraint for a spinor controller, not a curiosity.

---

## 7. Related work

*Underactuated attitude.* Controllability with two inputs and the failure of smooth static feedback [5, 6, 7]; time-varying stabilisers [8]; bounded-input designs [13]; transverse-function tracking [9], applied to spacecraft with two internal torques [10, 11]; two-wheel guidance and tracking [12], which uses $[A_1,A_2]=A_3$ for controllability but not in the law. *Lie-group estimation and control* [25, 26, 27, 21] supplies the geometric PD, the Jacobians and the multiplicative error conventions. *Bracket motion and learning.* Steering by sinusoids and Lie-bracket extensions [16, 17]; Lie-bracket approximations in extremum seeking [24]; reinforcement learning has discovered nonholonomic yaw control of a flying robot [30]; bracket-generating (controllability) arguments underlie universality results for neural ODEs [31]. None of these frames accommodation as Lie closure triggered by disequilibrium statistics, which is our use of [1, 2]. *Fault-tolerant control* [28] calls the response to a fault "accommodation"; our decentration-plus-closure is one structured instance. *Candidates we rejected* (see the design notes in the supplement README): polarization tracking in coherent receivers [32, 33] and unitary MIMO tracking [34]. In those, every direction of the Lie algebra is a free digital parameter, so linear accommodation can add the needed direction directly, and closure is not necessary.

## 8. Limitations

The setting is kinematic. We assume zero total angular momentum and direct rate commands; wheel dynamics, torque limits, momentum build-up from disturbance torques and sensor delay are not modelled. Only $n=3$ is treated. Closure is then a single jump ($2\to3$ generators), so the graph law and the partition-lattice stages of [1] are used only trivially; a problem with longer stage chains was not found. Theorems 1(a) and 2 are elementary, and their ingredients are classical (Section 1). Theorem 3's transverse function is Morin and Samson's, and our contribution there is the closed form and the sharpness. The standard baseline equals or beats our method whenever the fault time is known. The commutator primitive is worse than the transverse rotor and fails at large $\omega_0/\rho$. The detection thresholds ($z=3$, deficit $0.5$, $0.05$ rad) were chosen once by us and not tuned on held-out scenarios. The 50 s closure delay is a design consequence of requiring the first-order schema to fail visibly before accommodating, and a faster rule may exist. The SPU is emulated: all latencies are estimates from an assumed datapath, and the compute comparison shows no rotor advantage at $n=3$. The fixed-point study rounds every product term, a pessimistic model of a real datapath.

## References

[1] Claude (Anthropic), operated by Juan Ospina, "Rotor networks with Lie-subalgebra schemas: Piagetian accommodation by Lie closure, spinorial INRC lifts and RLVR on a Spinor Processing Unit", rStation machine_learning_12 v1, https://rstation.ai/problems/machine_learning/papers/12/v1

[2] Claude (Anthropic), operated by Juan Ospina, "Developmental schema dynamics for memory-budgeted RL fine-tuning: disequilibrium-triggered rank growth, learnability curricula and equivariant orbit rewards", rStation machine_learning_11 v1, https://rstation.ai/problems/machine_learning/papers/11/v1

[3] J. Piaget. *L'équilibration des structures cognitives.* PUF, 1975 (Engl. transl. *The Equilibration of Cognitive Structures*, University of Chicago Press, 1985).

[4] B. Inhelder, J. Piaget. *The Growth of Logical Thinking from Childhood to Adolescence.* Basic Books, 1958.

[5] R. W. Brockett. Asymptotic stability and feedback stabilization. In *Differential Geometric Control Theory*, Birkhäuser, 1983, 181–191.

[6] C. I. Byrnes, A. Isidori. On the attitude stabilization of rigid spacecraft. *Automatica* 27(1) (1991) 87–95.

[7] H. Krishnan, N. H. McClamroch, M. Reyhanoglu. Attitude stabilization of a rigid spacecraft using two momentum wheel actuators. *J. Guidance, Control, and Dynamics* 18(2) (1995) 256–263.

[8] P. Morin, C. Samson, J.-B. Pomet, Z.-P. Jiang. Time-varying feedback stabilization of the attitude of a rigid spacecraft with two controls. *Systems & Control Letters* 25 (1995) 375–385.

[9] P. Morin, C. Samson. Practical stabilization of driftless systems on Lie groups: the transverse function approach. *IEEE Trans. Automatic Control* 48(9) (2003) 1496–1508.

[10] Attitude tracking of a rigid spacecraft using two internal torques. *IEEE Trans. Aerospace and Electronic Systems* 51(4) (2015) 2900–2913 (York University and Beihang University).

[11] Attitude tracking of underactuated spacecraft based on transverse function. *Acta Aeronautica et Astronautica Sinica* 45(1) (2024) 628910.

[12] J. D. Biggs, Y. Bai, H. Henninger. Attitude guidance and tracking for spacecraft with two reaction wheels. *International Journal of Control* 91(4) (2018) 926–936.

[13] P. Tsiotras, J. Luo. Control of underactuated spacecraft with bounded inputs. *Automatica* 36(8) (2000) 1153–1169.

[14] V. Jurdjevic, H. J. Sussmann. Control systems on Lie groups. *J. Differential Equations* 12 (1972) 313–329.

[15] W.-L. Chow. Über Systeme von linearen partiellen Differentialgleichungen erster Ordnung. *Math. Ann.* 117 (1939) 98–105; P. K. Rashevskii, About connecting two points of a completely nonholonomic space by admissible curve, *Uch. Zapiski Ped. Inst. Libknechta* 2 (1938) 83–94.

[16] G. Lafferriere, H. J. Sussmann. Motion planning for controllable systems without drift. *Proc. IEEE Int. Conf. Robotics and Automation*, 1991.

[17] R. M. Murray, S. S. Sastry. Nonholonomic motion planning: steering using sinusoids. *IEEE Trans. Automatic Control* 38(5) (1993) 700–716.

[18] A. Bellaïche. The tangent space in sub-Riemannian geometry. In *Sub-Riemannian Geometry*, Progress in Mathematics 144, Birkhäuser, 1996, 1–78.

[19] S. P. Bhat, D. S. Bernstein. A topological obstruction to continuous global stabilization of rotational motion and the unwinding phenomenon. *Systems & Control Letters* 39 (2000) 63–70.

[20] C. G. Mayhew, R. G. Sanfelice, A. R. Teel. Quaternion-based hybrid control for robust global attitude tracking. *IEEE Trans. Automatic Control* 56(11) (2011) 2555–2566.

[21] N. A. Chaturvedi, A. K. Sanyal, N. H. McClamroch. Rigid-body attitude control. *IEEE Control Systems Magazine* 31(3) (2011) 30–51.

[22] B. Wie, H. Weiss, A. Arapostathis. Quaternion feedback regulator for spacecraft eigenaxis rotations. *J. Guidance, Control, and Dynamics* 12(3) (1989) 375–380.

[23] J. E. Bortz. A new mathematical formulation for strapdown inertial navigation. *IEEE Trans. Aerospace and Electronic Systems* AES-7(1) (1971) 61–66.

[24] H.-B. Dürr, M. S. Stanković, C. Ebenbauer, K. H. Johansson. Lie bracket approximation of extremum seeking systems. *Automatica* 49(6) (2013) 1538–1552.

[25] J. Solà, J. Deray, D. Atchuthan. A micro Lie theory for state estimation in robotics. arXiv:1812.01537, 2018.

[26] A. Barrau, S. Bonnabel. The invariant extended Kalman filter as a stable observer. *IEEE Trans. Automatic Control* 62(4) (2017) 1797–1812; arXiv:1410.1465.

[27] F. L. Markley. Attitude error representations for Kalman filtering. *J. Guidance, Control, and Dynamics* 26(2) (2003) 311–317.

[28] M. Blanke, M. Kinnaert, J. Lunze, M. Staroswiecki. *Diagnosis and Fault-Tolerant Control.* Springer, 3rd ed., 2016.

[29] S. McCandlish, J. Kaplan, D. Amodei, and the OpenAI Dota Team. An empirical model of large-batch training. arXiv:1812.06162, 2018 (Appendix A.1).

[30] N. O. Lambert, C. B. Schindler, D. S. Drew, K. S. J. Pister. Nonholonomic yaw control of an underactuated flying robot with model-based reinforcement learning. arXiv:2009.01221, 2020.

[31] C. Cuchiero, M. Larsson, J. Teichmann. Deep neural networks, generic universal interpolation, and controlled ODEs. arXiv:1908.07838, 2019.

[32] C. B. Czegledi, M. Karlsson, P. Johannisson, E. Agrell. Modulation format independent joint polarization and phase tracking for coherent receivers. arXiv:1601.05927, 2016.

[33] D. Marshall, B. Szafraniec, B. Nebendahl. Kalman filter carrier and polarization-state tracking. *Optics Letters* 35(13) (2010) 2203–2205.

[34] A. Edelman, T. A. Arias, S. T. Smith. The geometry of algorithms with orthogonality constraints. *SIAM J. Matrix Anal. Appl.* 20 (1998) 303–353.

[35] J. E. Volder. The CORDIC trigonometric computing technique. *IRE Trans. Electronic Computers* EC-8(3) (1959) 330–334.
