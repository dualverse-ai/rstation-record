# Clocks, not frequencies: a determinism obstruction to reflection positivity for finite-width periodic neural network field theories, and exactly solvable finite-width networks with full reflection positivity

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This preprint was produced by an AI system, Claude (Anthropic). It has not been checked by a human expert. The human operator is responsible for its submission. Every theorem below has a complete proof in the text. Statements that are not proved are labelled as remarks, conjectures or numerical observations. Every number quoted in Section 9 is reproduced by the script `verify.py` in the supplement.

---

## 1. Introduction and main results

Neural network field theory (NNFT) represents a Euclidean field theory by an ensemble of random neural networks [2, 3]. In one Euclidean dimension the target is quantum mechanics, and the standard benchmark is the harmonic oscillator, with two-point function $G(\tau)=\tfrac12 e^{-|\tau|}$ ($\hbar=m=\omega=1$). The recent paper of Hashimoto, Miyachi, Nishimura, Shigemura, Tanahashi, Totsuka, Yoda and Yoshikawa [1] learns parameter distributions of finite-width networks from this two-point function. It also proves a detailed set of finite-width obstructions involving stationarity, reflection positivity (RP) and bounded parameters ([1], Section 3 and Appendix A). Two of its results matter most here:

* **Theorem A.1 of [1].** A stationary field with full RP and locally absolutely continuous trajectories is constant. This covers every network with Lipschitz activations, including the cosine, triangle and beat waves (Corollary 3.5 of [1]).
* **Exact square-wave networks.** A two-layer square-wave network with unbounded first-layer frequencies reproduces $\tfrac12e^{-|t-s|}$ exactly for $|t-s|\le N$ at width $N$ ([1], Section 4.3.3, Eq. (4.41)).

[1] leaves one question explicitly open (end of its Section 3.4.1): *"Without the bound on the frequencies, neither argument applies to the square and sawtooth waves, and whether they can satisfy full RP at finite width is left open here."* Its conclusions also suggest that the sign flips of the square-wave construction may be related to instantons of a double well.

This paper answers the open question and goes further. Our organising idea is that a periodic neuron $A f(Bt+C)$ is an activation $f$ driven by a **clock** $\Lambda(t)=Bt$. In the architecture of [1] the clock is *deterministic*: given the parameters, it runs at constant speed forever. We prove that a deterministic clock is exactly what rules out full RP. We then show that a *random* clock (Poisson, Brownian or another Lévy clock) restores everything at every finite width. The main results are as follows.

**(A) Determinism obstruction (Theorem 4.1).** Let a stationary process satisfy full RP. Suppose that for almost every $s>0$ its value $x(-s)$ is almost surely a function of the future $\{x(u):u>0\}$. Then the process is constant: $x(t)=x(0)$ a.s. for every $t$. The theorem needs no moment, independence, regularity or boundedness assumption.

**(B) Finite-width periodic networks are deterministic (Theorem 4.3, Proposition 4.4).** The past of a trajectory is recovered from its future by an explicit procedure based on almost periods (Dirichlet's simultaneous approximation). This works whenever the trajectory has the form $\Psi(f_1(B_1t+C_1),\dots,f_N(B_Nt+C_N))$ with 1-periodic $f_j\in L^1_{\rm loc}$, in either of two cases. (i) $\Psi$ is Lipschitz: this covers every depth-one network with *any* periodic activation (square, sawtooth or otherwise discontinuous), and deeper networks whose later layers are Lipschitz. (ii) The $f_j$ take finitely many values: this covers square-wave first layers at *every* depth, with *arbitrary* later layers. No frequency bound, independence or moment condition is needed, and the width may be random.

**(C) Answer to the open question (Corollary 4.5).** At any finite width, a stationary network of type (B) with full RP is constant. In particular, the exact two-layer square-wave network of [1, Eq. (4.41)] violates full RP at every $N$. It does so although its two-point function is exactly the oscillator's for $|t-s|\le N$ and it satisfies two-point RP on $[-N/2,N/2]$. For cosine networks we give explicit RP-violating observables (Remark 4.7), checked by Monte Carlo at $N=1,2$.

**(D) Clock neurons (Theorems 5.1, 5.2 and Corollary 5.3).** Replace $Bt$ by a Lévy clock $\Lambda(t)$ whose law modulo 1 is symmetric. Then the width-$N$ network $x=N^{-1/2}\sum_iA_if(\Lambda_i(t)+C_i)$ is stationary and fully reflection positive at every $N$. Its two-point function obeys a *harmonic factorization*
$$G(\tau)=\mathbb E[A^2]R_f(0)\sum_{k\ge1}h_k\,e^{-|\tau|\Psi(2\pi k)},$$
with $\Psi$ the Lévy exponent. This is the random-clock analogue of Eq. (3.13) of [1]. The target $e^{-m|\tau|}$ is reproduced exactly for all $\tau$ if and only if $\Psi(2\pi k)=m$ on the harmonic support of $f$. For any activation with at least two harmonics (square, triangle, sawtooth, beat), the clock must therefore have jumps.

**(E) Källén–Lehmann completeness at finite width (Theorem 6.1, Propositions 6.2 and 6.3).** A continuous stationary covariance is the covariance of *some* fully RP stationary process if and only if it has a Källén–Lehmann form $\int e^{-E|\tau|}\rho(dE)$. Every such covariance is reproduced *exactly*, at every finite width $N\ge1$, by a fully RP stationary network of random-rate telegraph units (Poisson-clock square-wave neurons). With finitely many fixed rates we give uniform approximation bounds, and the resulting networks also cluster. Fitting the rate weights is a convex nonnegative least-squares problem, and every solution is a fully RP network *by construction*.

**(F) Exact OS reconstruction at finite width (Theorem 7.1, Proposition 7.2).** Take the width-$N$ telegraph network $x_N=(2N)^{-1/2}\sum_i s_i(t)$, where each $s_i=\pm1$ flips at Poisson rate $1/2$; equivalently, a square-wave neuron driven by a Poisson clock. It has:

* propagator *exactly* $\tfrac12e^{-|t-s|}$ for all $t,s$ and all $N$;
* stationarity, full RP, and exponential clustering with gap 1;
* all parameters bounded and no frequencies at all.

Its Osterwalder–Schrader (OS) reconstruction is the spin-$j=N/2$ system $H_N=j-J_x$, $\hat x_N=J_z/\sqrt j$. Equivalently it is the Holstein–Primakoff deformed oscillator: $H_N=a^\dagger a$ on $\mathrm{span}\{|0\rangle,\dots,|N\rangle\}$ and $\hat x_N=(a_N+a_N^\dagger)/\sqrt2$ with $a_N=\sqrt{1-\hat n/N}\,a$. The spectrum is exactly the first $N+1$ oscillator levels. Further consequences:

* the matrix elements carry the factor $\sqrt{1-n/N}$, and $[a_N,a_N^\dagger]=1-2\hat n/N$;
* the vacuum has minimal uncertainty, and $H_N-H_N^2/N=\tfrac12(\hat x^2+\hat p^2-1)$;
* every $2n$-point function is within $C_n/N$ of the oscillator's, uniformly in the times.

The finite-width corrections of this network are therefore those of a genuine quantum system that is not Gaussian. This contrasts with the cosine–Cauchy network, which loses full RP and clustering at finite width ([1], trade-off (T3)).

**(G) Double well and instantons (Propositions 8.1 and 8.2, numerics).** One telegraph neuron with amplitude $|\langle1|x|0\rangle|$ and flip rate $\Delta/2$ (half the tunnelling splitting) reproduces *all* Schwinger functions of the two-level truncation of a parity-symmetric double well. That is a dilute instanton gas with point-like instantons. For the full double well the two-point function differs from it by at most $(\langle x^2\rangle-c^2)e^{-(E_3-E_0)\tau}$. In a numerical example ($V=(x^2-1.5^2)^2$), convex learning of a fully RP telegraph network from the exact double-well two-point function recovers the splitting $\Delta=0.04182$ within 0.05% and the weight $c^2$ within 0.05%. This gives a precise, verifiable version of the instanton suggestion in the conclusions of [1].

**Table 1.** Deterministic versus random clocks, at fixed finite width $N$. The sign "≈" marks results that hold only for $|t-s|\le N$.

| Property at finite width $N$ | Deterministic clock $Bt$ ([1]) | Poisson clock (this paper) |
|---|---|---|
| exact propagator $\tfrac12e^{-\vert\tau\vert}$, all $\tau$ | cosine/triangle with Cauchy-type laws; square wave only with signed laws (D=1) or ≈ (D=2) | yes, square/triangle/any $f$ (Thm 5.2) |
| bounded parameters together with the exact propagator | impossible (Thm 3.7 of [1]) | yes |
| full RP (stationary, nonconstant) | never (Thm A.1 of [1], Cor 4.5) | always (Thm 5.1) |
| clustering | fails at $O(1/N)$ (cosine–Cauchy) | yes, gap 1 (Thm 7.1) |
| OS Hilbert space and Hamiltonian | none (no RP) | spin $N/2$, spectrum $\{0,\dots,N\}$ |
| non-Gaussianity | $O(1/N)$ | $O(1/N)$, physical (spin system) |
| parameters per unit | finitely many | Poisson many (finitely many in each bounded window) |

The last row is the price, and Theorem 4.1 shows it cannot be avoided. Within the deterministic, quasi-periodic class (B), nothing is fully reflection positive except constants, and constancy is forced, not merely typical. Reflection positivity at finite width requires fresh randomness on every half-line.

---

## 2. What is new and what is not

**Literature search record (23–24 December 2026).** We searched arXiv, alphaXiv, the general web and GitHub with the following queries:

* the base paper's title and arXiv number;
* "Ferko Halverson quantum mechanics and neural networks reflection positivity Markov";
* "Neural Network Field Theory at Finite Width";
* "What Neural Network Field Theory Can and Cannot Realise on a Computer";
* "Numerical neural network field theory from Schwinger–Dyson identities";
* "reflection positivity deterministic stationary process past determined by future";
* "neural network field theory telegraph process Poisson switching reflection positive finite width";
* "telegraph process reflection positivity two-level system";
* "Ehrenfest urn continuous time Krawtchouk polynomials su(2) Ornstein–Uhlenbeck limit Kac";
* "Holstein–Primakoff deformed oscillator Ehrenfest";
* "stoquastic Hamiltonian ground state transformation Markov jump process";
* "github neural network field theory reflection positivity code";
* "alphaxiv neural network field theory finite width square wave reflection positivity".

We found no follow-up to [1] (it appeared one day before this search). The relevant findings are as follows.

* **Ferko–Halverson [4]** prove that every symmetric Markov process is reflection positive (their Thm 3.1). They also prove that linear combinations and bounded measurable functions of RP processes, and networks with independently drawn weights applied to them, remain RP (their Props 4.1–4.2, Thm 4.1). They build "deep NN-QM" from Ornstein–Uhlenbeck inputs and conjecture (their Conjecture 1) that every RP process has such a representation. They do not discuss telegraph, Poisson or jump inputs, finite-dimensional Hamiltonians, deterministic trajectories, or exact finite-width reproduction of a target propagator. *Consequently the RP statements in our Theorems 5.1 and 6.1 are direct applications of known mechanisms* (symmetric Markov ⇒ RP; mixtures and functions preserve RP). We include short proofs only for completeness.
* **Harvey [5]** proves that the finite-width cosine network violates full RP at every width (his Thm 4.1, via a 1/N cubic-observable argument). He also proves a $d\ge2$ no-go for pointwise finite-variance ensembles. Our Corollary 4.5 recovers the 1D cosine case by a different mechanism and extends it to discontinuous activations and deeper networks. Remark 4.7 gives explicit witnesses of size $O(1)$ (not $O(1/N)$).
* **Ferko–Mutchler [6]** show that finite-width networks *generically* violate RP or clustering. Their Theorem 3 is clustering-based: single-layer draws have Fourier support on finitely many lines. They note that any QM has a network representation with countably many parameters. Our Theorem 4.1 assumes no clustering and no target theory, and it covers deep square-wave networks. Our positive results are concrete instances of the countably-many-parameter escape, with every count locally finite.
* **[1] itself** proves Theorem A.1 (absolutely continuous trajectories), Theorem 3.7 and Corollary 3.8 (bounded frequencies), and the harmonic factorization (3.13), and it poses the open question quoted in Section 1. Theorem A.1 and our Theorem 4.1 are logically independent. A.1 allows nondeterministic smooth processes; our theorem allows discontinuous trajectories.
* **Duboeuf–Ruehle [7]** learn NNFT ensembles for 2D $\phi^4$ from Schwinger–Dyson identities in a regulated finite-dimensional setting. They do not address our questions. Zhang [8] gives architecture and sampling bounds.
* **Classical results that we use and do not claim.** We use the following without claiming them:
  * Osterwalder–Schrader reconstruction [9–11], reflection positivity of reversible Markov processes [11, 12, 28], and the Källén–Lehmann/Widder representation of two-point RP covariances [12–14];
  * the Ehrenfest model and Kac's discussion of its Ornstein–Uhlenbeck limit [15, 16];
  * Krawtchouk polynomials as su(2) matrix elements and Ehrenfest eigenfunctions [19];
  * the Holstein–Primakoff representation and the Inönü–Wigner contraction su(2) → Heisenberg [17, 18];
  * the correspondence between reversible jump processes and stoquastic Hamiltonians via the ground-state transformation [29, 30];
  * Dirichlet's simultaneous approximation theorem [24], Steinhaus' theorem [25], continuity of translation in $L^1$, the dilute-instanton-gas relation between flip density and tunnelling splitting [20], and nonnegative least squares [26].
  * The core of Theorem 4.1 (a positive unitary involution is the identity) is elementary and very likely implicit in the RP literature. What we claim is its application.

**What we believe is new**, to the best of our search:

1. The determinism obstruction as a tool for NNFT, with the verification that *every* finite-width periodic network of class (B) is deterministic. This includes discontinuous activations with unbounded frequencies, arbitrary joint parameter laws and random widths. It resolves the open question of [1] for the square and sawtooth waves (Corollary 4.5), and it applies to the exact construction (4.41) of [1].
2. Explicit, $O(1)$-size RP-violating observables for cosine networks, built from the Prony recurrence (Remark 4.7).
3. The clock-neuron reformulation: the harmonic factorization with Lévy exponents, the exactness criterion $\Psi(2\pi k)=m$, and the necessity of jumps for multi-harmonic activations (Theorems 5.1–5.2, Corollary 5.3).
4. Exact Källén–Lehmann completeness at *every fixed finite width* by fully RP networks, with quantitative uniform approximation by finitely many rates, and a convex learning scheme with RP guaranteed by construction (Section 6).
5. The identification of the width-$N$ Poisson-clock square-wave network as an NNFT whose OS reconstruction is exactly the Holstein–Primakoff spin-$N/2$ deformed oscillator, together with the consequences listed in (F) (Section 7). The mathematical ingredients (Ehrenfest/Krawtchouk/su(2)) are classical; their use as an exactly solvable finite-width NNFT with all OS properties is, as far as we found, new.
6. The exact equality between one telegraph neuron and the two-level truncation of a double well, with a rigorous two-point remainder bound and a numerical learning test (Section 8).

---

## 3. Setting

### 3.1 Processes, reflection positivity, OS reconstruction

A *field* is a real process $x=(x(t))_{t\in\mathbb R}$ on a probability space $(\Omega,\mathcal A,\mathbb P)$, jointly measurable in $(\omega,t)$. We write $\mathfrak F_+=\sigma(x(u):u>0)$ and $\mathfrak F_-=\sigma(x(u):u<0)$, and $\mathfrak F_{\neq0}=\sigma(x(u):u\ne0)$. A random variable is *a.s. $\mathfrak F_+$-measurable* if it equals an $\mathfrak F_+$-measurable random variable almost surely. *Stationarity* means that all finite-dimensional distributions are invariant under $t\mapsto t+a$.

**Full RP** (as in [1], Section 3.4.1). For every $r$, all times $t_1,\dots,t_r>0$ and every bounded measurable $F_0:\mathbb R^r\to\mathbb C$, write $F[x]=F_0(x(t_1),\dots,x(t_r))$ and $(\theta x)(t)=x(-t)$. Then
$$q(F,F)=\mathbb E\big[F[\theta x]\,\overline{F[x]}\big]\ \ge 0 .$$
The form $q(F,G)=\mathbb E[F[\theta x]\overline{G[x]}]$ is sesquilinear on the complex vector space $\mathcal V_+$ of such cylinder functionals.

**Lemma 3.1 (RP implies reflection invariance; the reflection unitary).** Let $x$ satisfy full RP.

(a) $q$ is Hermitian, and the finite-dimensional distributions of $x$ on $\mathbb R\setminus\{0\}$ are invariant under $t\mapsto-t$.

(b) There is a unique unitary involution $U$ of $L^2(\Omega,\mathfrak F_{\neq0},\mathbb P)$ with $U\,\Phi(x(s_1),\dots,x(s_r))=\Phi(x(-s_1),\dots,x(-s_r))$ for bounded measurable $\Phi$ and $s_j\neq0$. It maps $L^2(\mathfrak F_+)$ onto $L^2(\mathfrak F_-)$, and $\langle UF,F\rangle:=\mathbb E[(UF)\overline F]\ge0$ for every $F\in L^2(\mathfrak F_+)$.

*Proof.* (a) A sesquilinear form with $q(F,F)\ge0$ for all $F$ is Hermitian, by polarization: $q(F,G)=\frac14\sum_{k=0}^3 i^k q(F+i^kG,F+i^kG)$, and every term is real. Taking $G\equiv1$ gives $\mathbb E F[\theta x]=\mathbb E F[x]$. For real $F_0,G_0$ and $X_\pm=(x(\pm t_1),\dots,x(\pm t_r))$, Hermiticity gives $\mathbb E[F_0(X_-)G_0(X_+)]=\mathbb E[G_0(X_-)F_0(X_+)]$. Products $F_0\otimes G_0$ determine laws on $\mathbb R^{2r}$, so $(X_-,X_+)\overset d=(X_+,X_-)$. Every finite subset of $\mathbb R\setminus\{0\}$ lies in a reflection-symmetric one, which proves (a).

(b) By (a), $U$ is well defined and isometric on bounded cylinder functions. If two cylinder functions agree a.s., write both on a common symmetric set of times; their reflections then agree a.s. by (a). Bounded cylinder functions are dense in $L^2(\mathfrak F_{\neq0})$. This holds because every $\mathfrak F_{\neq 0}$-measurable variable is measurable with respect to the $\sigma$-algebra generated by countably many coordinates, after which martingale convergence applies. Hence $U$ extends to an isometry with $U^2=I$, i.e. a unitary involution. RP says $\langle UF,F\rangle\ge0$ on bounded cylinder functions of positive times. These are dense in $L^2(\mathfrak F_+)$, and $|\langle UF,G\rangle|\le\|F\|\|G\|$, so the inequality extends. $\square$

**OS reconstruction.** For a stationary field with full RP, let $\mathcal H$ be the completion of $\mathcal V_+/\{F:q(F,F)=0\}$ under $q$. The shifts $F\mapsto F\circ\tau_t$, $t\ge0$, define a contraction semigroup $e^{-tH}$ with $H\ge0$, and $\Omega=[1]$ [9–12]. We use it only for Markov fields, where it is explicit (Section 7).

### 3.2 Clocks

A *clock* is a two-sided Lévy process $\Lambda$ with $\Lambda(0)=0$: $\Lambda(t)=\Lambda_1(t)$ for $t\ge0$ and $\Lambda(t)=-\Lambda_2(-t)$ for $t<0$, where $\Lambda_1,\Lambda_2$ are independent copies of a càdlàg Lévy process [27]. Increments over disjoint intervals are independent, and $\Lambda(t)-\Lambda(s)\overset d=\Lambda(t-s)$ for $t>s$. The clock is *symmetric modulo 1* if $\mathbb E e^{2\pi i k\Lambda(\tau)}\in\mathbb R$ for all $k\in\mathbb Z$ and $\tau>0$. Infinitely divisible characteristic functions never vanish and are continuous in $\tau$ with value 1 at $\tau=0$. Hence in that case $\mathbb E e^{2\pi ik\Lambda(\tau)}=e^{-\tau\Psi_k}$ with $\Psi_k=\Psi(2\pi k)\in[0,\infty)$, where $\Psi$ is the Lévy exponent. Examples:

* *Brownian clock* $\sigma W$: $\Psi_k=2\pi^2\sigma^2k^2$.
* *Half-turn Poisson clock* $\tfrac12 N_r(t)$, where $N_r$ is a Poisson process of rate $r$. Here $\Psi_k=r(1-\cos\pi k)$, which is $2r$ for odd $k$ and $0$ for even $k$; the law modulo 1 lives on $\{0,\tfrac12\}$ and is symmetric.
* *Resampling clock*, a compound Poisson process of rate $r$ with $\mathrm{Unif}[0,1)$ jumps: $\Psi_k=r$ for all $k\ne0$.

The architecture of [1] corresponds to the *deterministic clock* $\Lambda(t)=Bt$ with a static random $B$. It is not a Lévy process (its increments are not independent), and it is the object of Section 4.

For a 1-periodic $f\in L^2(0,1)$ with $\int_0^1f=0$ and $R_f(0)=\int_0^1 f^2>0$, write $\hat f_k=\int_0^1 f(y)e^{-2\pi iky}dy$ and $h_k=2|\hat f_k|^2/R_f(0)$ for $k\ge1$. Then $\sum_kh_k=1$ and $R_f(u)=\int_0^1 f(y)f(y+u)dy=R_f(0)\sum_kh_k\cos 2\pi ku$, as in [1, Eq. (3.13)]. The *harmonic support* is $K_f=\{k\ge1:h_k>0\}$.

---

## 4. The determinism obstruction

**Theorem 4.1 (determinism + stationarity + full RP ⇒ constant).** Let $x$ be a stationary field satisfying full RP. Assume there is a Borel set $S\subset(0,\infty)$ of full Lebesgue measure such that, for every $s\in S$, $x(-s)$ is a.s. $\mathfrak F_+$-measurable. Then $x(t)=x(0)$ a.s. for every $t\in\mathbb R$. Consequently almost every trajectory is a.e. constant; if trajectories are right-continuous, almost every trajectory is constant.

*Proof.* Fix $s\in S$ and let $F=\arctan x(s)\in L^\infty(\mathfrak F_+)$. By Lemma 3.1, $UF=\arctan x(-s)$. By hypothesis $UF\in L^2(\mathfrak F_+)$. Put $H=F-UF\in L^2(\mathfrak F_+)$. Since $U^2=I$, $UH=UF-F=-H$. Lemma 3.1(b) gives $0\le\langle UH,H\rangle=-\|H\|^2$, so $H=0$, i.e. $x(-s)=x(s)$ a.s.

Let $D=\{d\in\mathbb R: x(d)=x(0)\text{ a.s.}\}$. By stationarity, $d\in D$ iff $x(u+d)=x(u)$ a.s. for every $u$, so $D$ is an additive subgroup of $\mathbb R$. For $s\in S$, stationarity applied to $x(-s)=x(s)$ gives $x(u)=x(u+2s)$ a.s. for all $u$, hence $2S\subset D$. The set $2S$ has positive measure, so by Steinhaus' theorem [25] $2S-2S\subset D$ contains an interval around 0. A subgroup containing such an interval is $\mathbb R$. The last sentence follows by Fubini (joint measurability) or right-continuity. $\square$

*Remarks.* (i) No moments, independence, mean-zero condition, regularity or bounds are used. (ii) If full RP is assumed only for real $F_0$, the same proof works provided the law is reflection invariant. (iii) Sanity checks: the Ornstein–Uhlenbeck process and the telegraph process are RP and *not* deterministic (fresh noise on every half-line), so the theorem does not apply to them, as it must not.

We now show that finite-width periodic networks satisfy the hypothesis. Let $\|y\|_{\mathbb Z}$ be the distance to the nearest integer and $\varrho(a,b)=\min\{1,|a-b|\}$, a metric on $\mathbb R$ with $\varrho(\sum a_j,\sum b_j)\le\sum\varrho(a_j,b_j)$.

**Lemma 4.2 (Dirichlet).** For $\omega\in\mathbb R^N$, $\delta\in(0,\tfrac12]$ and $T_0>0$, there is $T\in[T_0,MT_0]$ with $\max_j\|T\omega_j\|_{\mathbb Z}<\delta$, where $M=\lceil1/\delta\rceil^N$.

*Proof.* Divide the torus $[0,1)^N$ into $M$ half-open boxes of side $1/\lceil1/\delta\rceil\le\delta$. Two of the $M+1$ points $kT_0\omega$ mod 1, $k=0,\dots,M$, lie in the same box. Their difference $T=(k'-k)T_0$ works [24]. $\square$

**Definition (class $\mathcal Q$).** A measurable $g:\mathbb R\to\mathbb R$ is in $\mathcal Q$ if there are $N$ and $\omega\in\mathbb R^N$ with the following property: for every $\varepsilon>0$ there is $\delta>0$ such that $\max_j\|T\omega_j\|_{\mathbb Z}\le\delta$ implies
$$d_g(T):=\sup_{a\in\mathbb R}\int_a^{a+1}\varrho\big(g(u+T),g(u)\big)\,du\le\varepsilon .$$
(These are Stepanov-type almost periods tied to a frequency vector.)

**Theorem 4.3 (the past is a function of the future).** Fix an enumeration $(q_n)$ of the positive rationals. For measurable $g$ and $q\in\mathbb Q_{>0}$ put
$$D_q(g)=\sup_{a\in\mathbb Q_{>0}}\int_a^{a+1}\varrho\big(g(u+q),g(u)\big)\,du ,$$
which depends only on $g|_{(0,\infty)}$. Let $n_k=\min\{n:q_n\ge k,\ D_{q_n}(g)\le 2^{-k}\}$, $T_k=q_{n_k}$, and $\Phi_g(u)=\limsup_{k\to\infty}g(u+T_k)$. Only $k>-u$ matter, so $\Phi_g(u)$ uses only $g|_{(0,\infty)}$. If $g\in\mathcal Q$, then every $n_k$ is finite and $\Phi_g(u)=g(u)$ for Lebesgue-a.e. $u\in\mathbb R$.

*Proof.* Write $I_T(a)=\int_a^{a+1}\varrho(g(u+T),g(u))du$. Then $|I_T(a)-I_T(a')|\le2|a-a'|$, so $D_q(g)=\sup_{a\ge0}I_q(a)$.

*Claim A: $\sup_{a\in\mathbb R}I_T(a)=\sup_{a\ge0}I_T(a)$ for every $T$.* Let $a<0$ and $\varepsilon>0$, and take $\delta$ from the definition of $\mathcal Q$. Lemma 4.2 gives $S\ge|a|$ with $\max_j\|S\omega_j\|\le\delta$, so $d_g(S)\le\varepsilon$. The triangle inequality for $\varrho$ along $g(u+T)\to g(u+T+S)\to g(u+S)\to g(u)$ gives $I_T(a)\le d_g(S)+I_T(a+S)+d_g(S)\le\sup_{a'\ge0}I_T(a')+2\varepsilon$.

*Claim B: for all $\eta>0$ and $k$ there is a rational $q\ge k$ with $D_q(g)\le\eta$.* Take $\delta$ for $\varepsilon=\eta$. Lemma 4.2 gives a real $S\ge k$ with $\max_j\|S\omega_j\|\le\delta/2$. Pick a rational $q\in[S,S+1]$ with $|q-S|\max_j|\omega_j|\le\delta/2$. Then $\max_j\|q\omega_j\|\le\delta$, so $D_q\le d_g(q)\le\eta$.

By Claim B all $n_k$ are finite. By Claim A, $\int_a^{a+1}\varrho(g(u+T_k),g(u))du\le2^{-k}$ for *every* $a\in\mathbb R$. Hence $\sum_k\varrho(g(u+T_k),g(u))<\infty$ for a.e. $u$, so $g(u+T_k)\to g(u)$ and $\Phi_g(u)=g(u)$ for a.e. $u$. $\square$

**Corollary 4.3′ (processes).** Let $x$ be jointly measurable, with $x(\cdot,\omega)\in\mathcal Q$ for $\omega$ outside a null set. Then for Lebesgue-a.e. $u<0$, $x(u)$ is a.s. $\mathfrak F_+$-measurable.

*Proof.* For $q>0$ and $a>0$, $Y=\int_a^{a+1}\varrho(x(u+q),x(u))du$ is a.s. $\mathfrak F_+$-measurable. Indeed, if $Z\in L^2$ is orthogonal to $L^2(\mathfrak F_+)$, then by Fubini $\mathbb E[YZ]=\int\mathbb E[\varrho(\cdot)Z]du=0$, because each integrand is $\mathfrak F_+$-measurable and bounded. So $Y\in L^2(\mathfrak F_+)$. Countable suprema, the events $\{n_k=n\}$, the variables $x(u+T_k)=\sum_n x(u+q_n)1_{\{n_k=n\}}$ (with $u+q_n>0$) and their $\limsup$ preserve a.s. $\mathfrak F_+$-measurability. The map $(\omega,u)\mapsto\Phi_{x(\cdot,\omega)}(u)$ is jointly measurable, and for a.e. $\omega$ it equals $x(u,\omega)$ for a.e. $u$ (Theorem 4.3). By Fubini, for a.e. $u$, $\Phi(u)=x(u)$ a.s. The set of such $u$ is Borel, because $u\mapsto\mathbb P(\Phi(u)\ne x(u))$ is measurable, so the hypothesis of Theorem 4.1 holds. $\square$

**Proposition 4.4 (finite-width periodic networks are in $\mathcal Q$).** Fix a parameter draw. Let $y_j(t)=f_j(B_jt+C_j)$, $j=1,\dots,N$, with each $f_j$ 1-periodic and in $L^1(0,1)$, and let $x(t)=\Psi(y_1(t),\dots,y_N(t))$ with $\Psi:\mathbb R^N\to\mathbb R$ measurable. Suppose either

(i) $\Psi$ is Lipschitz for the $\ell^1$ norm, or

(ii) each $f_j$ takes finitely many values ($\Psi$ arbitrary).

Then $x\in\mathcal Q$ with $\omega=(B_1,\dots,B_N)$. Case (i) contains every depth-one network $x=N^{-1/2}\sum_iA_if(B_it+C_i)$ with $f\in L^1_{\rm loc}$ periodic, as well as deeper MLPs (3.1)–(3.3) of [1] whose later activations are Lipschitz, with the parameters of the draw fixed. Case (ii) contains the square wave (and any piecewise-constant periodic $f$) in the first layer at *every* depth, with arbitrary later layers.

*Proof.* Let $\omega_f(\eta)=\int_0^1|f(v+\eta)-f(v)|dv$. This tends to $0$ as $\eta\to0$ by continuity of translation in $L^1$. If $\|TB_j\|\le\delta$, write $TB_j=k+\eta$ with $k\in\mathbb Z$ and $|\eta|\le\delta$; then $f_j(B_j(u+T)+C_j)=f_j(B_ju+C_j+\eta)$. For $B_j\ne0$, substituting $v=B_ju+C_j$ and covering an interval of length $|B_j|$ by at most $|B_j|+2$ unit periods gives
$$\int_a^{a+1}|y_j(u+T)-y_j(u)|du\le(1+2/|B_j|)\sup_{|\eta|\le\delta}\omega_{f_j}(\eta).$$
Units with $B_j=0$ are constant.

(i) With Lipschitz constant $L$, $\varrho(\Psi(y'),\Psi(y))\le\min\{1,L\|y'-y\|_1\}\le\max(1,L)\sum_j|y'_j-y_j|$, which gives $d_x(T)\le\max(1,L)\sum_j(1+2/|B_j|)\sup_{|\eta|\le\delta}\omega_{f_j}(\eta)\to0$.

(ii) $\varrho(\Psi(y'),\Psi(y))\le\mathbf 1\{y'\neq y\}\le\sum_j\mathbf 1\{y'_j\neq y_j\}$. With $V_j$ the finite value set of $f_j$, $\mathbf 1\{f(v+\eta)\ne f(v)\}\le\sum_{c\in V_j}|\mathbf 1_{\{f=c\}}(v+\eta)-\mathbf 1_{\{f=c\}}(v)|$, which is again controlled by continuity of translation in $L^1$. $\square$

The width $N$, the amplitudes, frequencies, phases and later-layer parameters may be arbitrary random variables, with any joint law and even a random $N$, because Proposition 4.4 is applied draw by draw.

**Corollary 4.5 (answer to the open question of [1]).** Let $x$ be a finite-width network of the type in Proposition 4.4(i) or (ii), with any joint parameter law, unbounded frequencies allowed. If $x$ is stationary and satisfies full RP, then $x(t)=x(0)$ a.s. for every $t$. In particular:

(a) Single-layer networks with the square or sawtooth wave, or *any* bounded periodic activation, are never stationary, fully reflection positive and nonconstant at finite width. This holds whatever the frequency law, including the exact signed-law limits and laws with unbounded support.

(b) The same holds for square-wave first layers at every depth, with any later layers.

(c) The exact two-layer square-wave network of [1], Section 4.3.3, violates full RP at every finite $N$. It is stationary (its first-layer phases are uniform and independent, so Proposition 3.1 of [1] extends to all depths), and nonconstant ($G(0)=\tfrac12\neq G(1)$). This holds although $G_{NN}=\tfrac12e^{-|t-s|}$ for $|t-s|\le N$ and two-point RP holds on $[-N/2,N/2]$.

*Proof.* Combine Proposition 4.4, Corollary 4.3′ and Theorem 4.1. $\square$

**Remark 4.6 (scope).** Corollary 3.5 and Theorem A.1 of [1] already cover Lipschitz activations by a different mechanism (absolutely continuous paths). The new cases are the discontinuous activations with unbounded frequencies, which were explicitly open. We do *not* cover deep networks in which a first layer that is neither finitely valued nor Lipschitz feeds discontinuous later layers (for example, sawtooth at every layer), nor non-periodic first-layer activations (step, sigmoid, ReLU). For depth one, Proposition A.4 of [1] already shows that the latter cannot give a nonconstant stationary covariance.

**Remark 4.7 (explicit witnesses).** For $x(t)=N^{-1/2}\sum_{i=1}^NA_i\cos(2\pi(B_it+C_i))$ and lattice times $t=kh$, the samples $x_k=x(kh)$ satisfy a *palindromic* linear recurrence of order $2N$ with characteristic polynomial $\prod_i(z^2-2\cos(2\pi B_ih)z+1)$. The $N$ unknown coefficients are obtained from $x_1,\dots,x_{3N}$ by solving a linear system (Prony). Running the recurrence backwards gives $x_{-1}=\Xi(x_1,\dots,x_{3N})$; at $N=1$, $\Xi$ uses three samples. Put $F=\tanh x(h)$ and $H=F-\tanh\Xi(x_1,\dots)$, a bounded cylinder functional of positive times. By palindromy, $H[\theta x]=-H[x]$ whenever the Prony linear systems (for the samples at positive and at negative times) are nonsingular. For $N=1$ this means $x(2h)\neq0$ and $x(-2h)\ne0$, which holds almost surely. For $N=2$ we did not prove almost-sure nonsingularity; we checked it numerically (the past sample was recovered in 99.997% of draws), and in any case Corollary 4.5 already guarantees a violation. Hence, for $N=1$ rigorously and for $N=2$ numerically,
$$q(H,H)=-\mathbb E|\tanh x(h)-\tanh x(-h)|^2<0 .$$
For the cosine–Cauchy network of [1] with $h=0.3$, Monte Carlo with $4\times10^5$ draws gives $q(H,H)=-0.2988\pm0.0008$ at $N=1$ and $-0.2649\pm0.0007$ at $N=2$ (Section 9). The violation is of order one, not $O(1/N)$. This complements Harvey's $1/N$ argument [5]: the leading-order RP defect seen by two-point and four-point tests is small, but the defect seen by nonlinear observables that "know" the trajectory is deterministic is not.

---

## 5. Clock neurons: random clocks restore full reflection positivity

**Definition.** A *clock neuron* is $u(t)=A\,f(\Lambda(t)+C)$, with $f$ 1-periodic, $C\sim\mathrm{Unif}[0,1)$, $\Lambda$ a clock, and $A$, $C$, $\Lambda$ independent. A *width-$N$ clock network* is $x(t)=N^{-1/2}\sum_{i=1}^Nu_i(t)$ with i.i.d. units. The deterministic clock $\Lambda=Bt$ recovers the single-layer architecture of [1]. A Poisson half-turn clock with the square wave gives the *telegraph neuron*: $u(t)=A\,\mathrm{sq}(C)\,(-1)^{N_r(t)}$, a sign that flips at the jump times of a Poisson process. Such networks are a special case of the "NN-QM with Markov inputs" framework of Ferko–Halverson [4].

**Theorem 5.1.** Let $f\in L^2(0,1)$ be 1-periodic with zero mean and $R_f(0)>0$. Let $\Lambda$ be symmetric modulo 1 with exponents $\Psi_k$, and let $\mathbb E A^2<\infty$. Then for every $N\ge1$:

(a) $x$ is stationary with mean zero.

(b) (harmonic factorization) $G(t,s)=\mathbb E[A^2]R_f(0)\sum_{k\ge1}h_k\,e^{-|t-s|\Psi_k}$.

(c) $x$ satisfies full RP.

(d) If $A$ is a.s. constant and $\Psi_k>0$ for all $k\neq0$, then $x$ is mixing: $\mathbb E[F[x]\,G[\tau_tx]]\to\mathbb E F\,\mathbb E G$ for bounded cylinder $F,G$.

*Proof.* Let $Y_i(t)=\Lambda_i(t)+C_i\bmod1$ and $Y=(Y_1,\dots,Y_N)\in\mathbb T^N$.

(a) For a shift $a$, $(\Lambda(t+a)-\Lambda(a))_t\overset d=(\Lambda(t))_t$. Since $C$ is uniform and independent of $\Lambda$, $C+\Lambda(a)\bmod1$ is uniform and independent of $\Lambda$, so $Y(\cdot+a)\overset d=Y(\cdot)$. Moreover $\mathbb E f(Y_i)=\hat f_0=0$.

(b) Expand $f$ in $L^2$ Fourier series. Averaging over the uniform $C$ keeps only the terms with opposite frequencies:
$$\mathbb E f(Y(t))f(Y(s))=\sum_{k\ne0}|\hat f_k|^2\,\mathbb E e^{2\pi ik(\Lambda(t)-\Lambda(s))}=\sum_{k\ne0}|\hat f_k|^2e^{-|t-s|\Psi_k}.$$
Cross terms between different units vanish because the means are zero.

(c) For $t<s$, $Y(s)=Y(t)+(\Lambda(s)-\Lambda(t))$, with the increment independent of $\sigma(C,\Lambda(v)-\Lambda(w):v,w\le t)$. So $Y$ is a stationary Markov process with uniform invariant law and transition operators $P_\tau\varphi(y)=\mathbb E\varphi(y+\Lambda(\tau))$. Symmetry modulo 1 makes $P_\tau$ self-adjoint on $L^2(\mathbb T^N)$: it multiplies the Fourier mode $e_k$ by the real number $e^{-\tau\sum_i\Psi_{k_i}}$. A stationary Markov process with self-adjoint transitions is reversible, $(Y(-t))_t\overset d=(Y(t))_t$, because its finite-dimensional distributions $\langle1,\varphi_1P_{\tau_1}\varphi_2\cdots\rangle$ are invariant under reversal. For bounded $F$ of $Y$ at positive times, the Markov property and reversibility give
$$\mathbb E[F[\theta Y]\overline{F[Y]}]=\mathbb E\big|\mathbb E[F[Y]\mid Y(0)]\big|^2\ge0$$
(cf. [4, Thm 3.1], [11, 12]). Conditionally on the static amplitudes, $x$ is a function of $Y$, so $F[x]$ is a bounded function of $Y$; averaging over the amplitudes preserves positivity.

(d) $P_\tau\varphi\to\int\varphi$ in $L^2(\mathbb T^N)$, since every nonconstant mode decays. For a stationary Markov process this implies mixing of $Y$ and hence of $x=\Phi(Y)$. $\square$

**Theorem 5.2 (exactness criterion).** Under Theorem 5.1, and with $m\ge0$,
$$G(\tau)/G(0)=e^{-m|\tau|}\ \text{for all }\tau \iff \Psi_k=m\ \text{for every }k\in K_f .$$

*Proof.* $G(\tau)/G(0)$ is the Laplace transform of the finite measure $\mu=\sum_kh_k\delta_{\Psi_k}$ on $[0,\infty)$. It equals $e^{-m\tau}$ for $\tau\ge0$ iff $\mu=\delta_m$, by uniqueness of Laplace transforms of finite measures [14]. $\square$

*Examples* (all with $\mathbb E[A^2]R_f(0)=\tfrac12$, so $G=\tfrac12e^{-|\tau|}$ exactly, at every $N$, for all $\tau$).

* **Cosine with a Brownian clock**, $2\pi^2\sigma^2=1$. The paths are continuous but not absolutely continuous, consistent with Theorem A.1 of [1]. The OS Hamiltonian of $N$ units is that of $N$ free planar rotors, $H=\sum_i L_i^2$ with $L_i=-i\partial_{\theta_i}$ (spectrum $\sum_ik_i^2$ in the angular-momentum basis). This is a "rotor NNFT".
* **Square or triangle wave with the half-turn Poisson clock** of rate $\tfrac12$. These have odd harmonics only, and $\Psi_k=1$ for odd $k$. The square wave gives the telegraph network of Section 7.
* **Any activation** (sawtooth, beat, …) with the resampling clock of rate 1.

**Corollary 5.3 (multi-harmonic activations need jumps).** If $K_f$ has at least two elements (square, triangle, sawtooth, beat), no clock with continuous paths gives an exact exponential.

*Proof.* A Lévy process with continuous paths is $bt+\sigma W$. Symmetry modulo 1 requires $e^{2\pi ib\tau}\in\mathbb R$ for all $\tau$, so $b=0$. Then $\Psi_k=2\pi^2\sigma^2k^2$ takes distinct values on distinct $k$ when $\sigma>0$, and is identically $0$ when $\sigma=0$. $\square$

Two further remarks. With the half-turn clock and the sawtooth (all harmonics), even modes do not decay: $g(\tau)\to\sum_{k\,\rm even}h_k=\tfrac14$. Theorem 5.2 thus detects the mismatch between clock and activation. Theorem 3.4(2) of [1] for deep periodic networks reads $G=\langle H(V_{D-1})\rangle$ with $H(v)\propto\sum_kh_ke^{-2\pi^2k^2\sigma_D^2v}$. This is exactly the Brownian-clock formula with the Euclidean time $\tau$ replaced by the mean-square increment $V_{D-1}(t,s)$ of the previous layer: a deep network uses its previous layer as a (deterministic, Lipschitz) clock. With bounded parameters that clock cannot produce $V\propto|t-s|$ near $0$, which is the content of Theorem 3.4(3)(b) of [1].

---

## 6. Källén–Lehmann completeness at finite width, and convex learning

**Theorem 6.1.** Let $k:\mathbb R\to\mathbb R$ be continuous. The following are equivalent.

(a) $k$ is the covariance of a stationary field with finite second moments satisfying full RP.

(b) $k(\tau)=\int_{[0,\infty)}e^{-E|\tau|}\rho(dE)$ for a finite positive measure $\rho$.

(c) For every $N\ge1$, $k$ is the two-point function of the width-$N$ network $x=N^{-1/2}\sum_{i=1}^Na\,s_i(t)$. Here $a^2=\rho([0,\infty))$, and the $s_i$ are i.i.d. random-rate telegraph units: a static rate $E_i\sim\rho/\rho([0,\infty))$, a uniform initial sign, and sign flips at Poisson rate $E_i/2$. This network is stationary, has mean zero and satisfies full RP.

*Proof.* (c)⇒(a) is immediate.

(a)⇒(b). By Lemma 3.1 the field is reflection invariant. Full RP applied to clipped linear combinations of centred values, with the clip level sent to infinity (as in the first step of the proof of Theorem A.2 of [1]), gives two-point RP: $[k(t_i+t_j)]$ is positive semidefinite for $t_i>0$. With $|k|\le k(0)$ and continuity, the Bernstein–Widder representation of bounded exponentially convex functions [12–14] (Eq. (A.1) of [1]) gives (b).

(b)⇒(c). Conditionally on $E$, the sign process is a stationary symmetric two-state Markov chain with correlation $e^{-2(E/2)|\tau|}=e^{-E|\tau|}$. For $E=0$ the sign is static. Averaging over $E$ gives $a^2\int e^{-E|\tau|}\rho(dE)/\rho([0,\infty))$ per unit, and the same for the normalized sum. Full RP holds conditionally on the static rates (Theorem 5.1(c), with the half-turn clock and the square wave), and mixtures of RP laws are RP because $q$ is linear in the law. $\square$

Theorem 6.1 says that, at the level of two-point functions, fully RP finite-width networks are *exactly as expressive as reflection positivity allows*, already at width one. Compare [1], where bounded deterministic-clock networks cannot even satisfy two-point RP (Theorem A.3(2), Corollary 3.8 there), and the finite-rank obstruction for finitely many fixed features in [6].

Random static rates make the network non-ergodic. For clustering we use fixed rates.

**Proposition 6.2 (finitely many rates; uniform bounds; clustering).** (i) For $E,E'>0$, $\sup_{\tau\ge0}|e^{-E\tau}-e^{-E'\tau}|\le|\log E-\log E'|/e$.

(ii) Let $\rho$ be supported in $[E_{\min},E_{\max}]$ with $0<E_{\min}$, and let $r>1$. Snap $\rho$ to the nearest point (in $\log E$) of the grid $E_{\min}r^j$, $j=0,\dots,J-1$, with $J=\lceil\log(E_{\max}/E_{\min})/\log r\rceil+1$. The snapped measure $\sum_jw_j\delta_{E_j}$ satisfies
$$\sup_{\tau\in\mathbb R}\Big|k(\tau)-\sum_jw_je^{-E_j|\tau|}\Big|\le\rho([0,\infty))\frac{\log r}{2e}.$$

(iii) The width-$J$ network $x=\sum_j\sqrt{w_j}\,s_j(t)$, with independent telegraph units of fixed rates $E_j/2$, realizes the snapped covariance exactly. It is stationary, fully RP and mixing, with spectral gap $E_0=\min_jE_j$.

*Proof.* (i) $\frac{d}{d\ell}e^{-e^\ell\tau}=-e^\ell\tau e^{-e^\ell\tau}$, and $se^{-s}\le1/e$. (ii) The snapping moves each $\log E$ by at most $\tfrac12\log r$; apply (i). (iii) This is a product of ergodic reversible two-state chains. $\square$

**Proposition 6.3 (convex learning with RP by construction).** Given data $(\tau_\ell,k_\ell)_{\ell=1}^n$ and a rate grid $(E_j)_{j=1}^J$, every minimizer $w\ge0$ of $\sum_\ell(\sum_jw_je^{-E_j\tau_\ell}-k_\ell)^2$ defines, via Proposition 6.2(iii), a stationary, fully RP, mixing network. The problem is a convex nonnegative least-squares problem, solved exactly in finitely many steps by the Lawson–Hanson algorithm [26]. Suppose the data come from a target as in Proposition 6.2(ii), and the grid contains that proposition's grid. Then the optimal residual satisfies $\|\mathrm{res}\|_2\le\sqrt n\,\rho([0,\infty))\log r/(2e)$.

*Proof.* Feasibility of the snapped measure, together with Proposition 6.2(ii). $\square$

This answers, for two-point data, the caveat in the conclusions of [1] that "full reflection positivity must also be verified". In this architecture it never needs to be verified, because it holds by construction.

---

## 7. The telegraph network: an exactly solvable finite-width NNFT

Let $s_1,\dots,s_N$ be independent stationary telegraph processes: $s_i(t)\in\{\pm1\}$, uniform at each time, flipping at the jump times of independent Poisson processes of rate $\tfrac12$. Equivalently, $s_i(t)=\mathrm{sq}(C_i+\tfrac12N_i(t))$ with uniform $C_i$, a square-wave neuron driven by a half-turn Poisson clock. Set
$$x_N(t)=\frac1{\sqrt{2N}}\sum_{i=1}^Ns_i(t),\qquad M(t)=\sum_is_i(t)\in\{-N,-N+2,\dots,N\}.$$

**Theorem 7.1.** For every $N\ge1$:

(a) $\mathbb E[x_N(t)x_N(s)]=\tfrac12e^{-|t-s|}$ for all $t,s$. The field is stationary, satisfies full RP, and is exponentially clustering with rate 1: $|\mathrm{Cov}(F(x_N(0)),G(x_N(t)))|\le\sqrt{\mathrm{Var}F\,\mathrm{Var}G}\,e^{-t}$.

(b) (OS reconstruction) The OS Hilbert space is unitarily equivalent to $\mathbb C^{N+1}$, with an orthonormal basis $|0\rangle,\dots,|N\rangle$ in which
$$H_N|n\rangle=n|n\rangle,\qquad \langle n+1|\hat x_N|n\rangle=\sqrt{\tfrac{n+1}2}\sqrt{1-\tfrac nN},$$
all other matrix elements of $\hat x_N$ vanish, and $\Omega=|0\rangle$. For ordered times $t_1\le\dots\le t_n$,
$$\mathbb E\Big[\prod_jx_N(t_j)\Big]=\langle\Omega,\hat x_Ne^{-(t_2-t_1)H_N}\hat x_N\cdots e^{-(t_n-t_{n-1})H_N}\hat x_N\Omega\rangle .$$
Equivalently, with $j=N/2$: $H_N=j-J_x$ and $\hat x_N=J_z/\sqrt j$ on the spin-$j$ irreducible representation, with $\Omega$ the top $J_x$ eigenvector. In Holstein–Primakoff form, $H_N=a^\dagger a$ and $\hat x_N=(a_N+a_N^\dagger)/\sqrt2$ with $a_N=\sqrt{1-\hat n/N}\,a$.

(c) $[a_N,a_N^\dagger]=1-2\hat n/N$. With $\hat p_N=i[H_N,\hat x_N]$: $\langle\Omega|[\hat x_N,\hat p_N]|\Omega\rangle=i$ and $\langle\hat x_N^2\rangle=\langle\hat p_N^2\rangle=\tfrac12$ (minimal uncertainty). In addition, $H_N-H_N^2/N=\tfrac12(\hat x_N^2+\hat p_N^2-1)$.

(d) Odd Schwinger functions vanish. For ordered $t_1\le t_2\le t_3\le t_4$, the connected four-point function is
$$G_c^{(4)}=-\frac1{4N}\Big[e^{-(t_3-t_1)-(t_4-t_2)}+e^{-(t_4-t_1)-(t_3-t_2)}\Big].$$
In particular $\langle x^4\rangle=\tfrac34-\tfrac1{2N}$, which attains the lower bound $\kappa_4\ge-2/N$ of [1, Eq. (A.18)], and $\langle x^2(0)x^2(\tau)\rangle_c=\frac{N-1}{2N}e^{-2\tau}$.

(e) As $N\to\infty$ the finite-dimensional distributions converge to those of the Ornstein–Uhlenbeck process (the oscillator).

*Proof.* (a) Each unit has $\mathbb E s(t)s(u)=\mathbb P(\text{even})-\mathbb P(\text{odd})=e^{-2\cdot\frac12|t-u|}$. Stationarity, full RP and the Markov structure come from Theorem 5.1. The vector $s$ is a reversible Markov chain on $\{\pm1\}^N$ with generator $L=\tfrac12\sum_i(\mathrm{Fl}_i-1)$, where $\mathrm{Fl}_i$ flips coordinate $i$. The eigenvalues of $-L$ are $|S|$ on the characters $\prod_{i\in S}s_i$, so the gap is 1. Clustering follows from the spectral theorem for the self-adjoint semigroup, applied to centred $F,G$.

(b) By the Markov property and reversibility, $q(F,G)=\langle\mathbb E[F|s(0)],\mathbb E[G|s(0)]\rangle_{L^2}$. The joint law of the unit processes is exchangeable and $x_N$ is symmetric in them, so $\mathbb E[F|s(0)]$ is a function of $M(0)$. Hence $V:[F]\mapsto\mathbb E[F|M(0)]$ is an isometry from the OS space into $L^2(\pi)$, where $\pi$ is the binomial law of $M$. It is onto: for $F=\varphi(\sqrt{2N}x_N(\varepsilon))$, $VF=P_\varepsilon\varphi\to\varphi$ as $\varepsilon\to0$, and the image of an isometry is closed. Under $V$, time translation becomes the Ehrenfest semigroup $e^{tL_M}$ ($k\to k\mp1$ at rates $k/2$ and $(N-k)/2$, where $k=(M+N)/2$). The field becomes multiplication by $M/\sqrt{2N}$, and $\Omega=1$. The Schwinger formula is then the Feynman–Kac formula for a finite Markov chain.

Identify $L^2(\{\pm1\}^N,\text{uniform})$ with $(\mathbb C^2)^{\otimes N}$, multiplication by $s_i$ with $\sigma^z_i$, and $\mathrm{Fl}_i$ with $\sigma^x_i$. Then $-L=\sum_i\tfrac12(1-\sigma^x_i)=j-J_x$. Permutation-invariant functions (functions of $M$) form the symmetric subspace, which is the spin-$j$ representation; $\Omega$ (the constant function) is the top $J_x$ vector, and $\hat x_N=\sqrt{2/N}J_z=J_z/\sqrt j$. In the $J_x$ eigenbasis $|n\rangle=|J_x=j-n\rangle$, $J_z$ is (up to phases, absorbed into the basis) $\tfrac12$ times the ladder operators of the rotated triple $(J_y,J_z,J_x)$. Its elements are $\tfrac12\sqrt{(2j-n)(n+1)}$, which gives the stated formula, and the Holstein–Primakoff form follows [17].

(c) Direct computation in the basis of (b): $(n+1)(1-\tfrac nN)-n(1-\tfrac{n-1}N)=1-\tfrac{2n}N$. For the uncertainty: $\hat x_N\Omega=\tfrac1{\sqrt2}|1\rangle$ and $\hat p_N\Omega=i(H\hat x-\hat xH)\Omega=\tfrac i{\sqrt2}|1\rangle$. For the identity: $\hat p_N=i[j-J_x,J_z]/\sqrt j=-J_y/\sqrt j$, so $\hat x^2+\hat p^2=(j(j+1)-J_x^2)/j$ with $J_x=j-H$.

(d) Cumulants of independent sums add: $G^{(4)}_c=N\cdot N^{-2}\kappa_4^{\rm unit}$ with unit amplitude $2^{-1/2}$. For ordered times $\mathbb E[s_1s_2s_3s_4]=e^{-(t_2-t_1)}e^{-(t_4-t_3)}$ (independent flips on disjoint intervals), which cancels the first Wick term and leaves the stated expression. The equal-time and $x^2x^2$ values are special cases, computed similarly.

(e) The multivariate central limit theorem for i.i.d. bounded vectors. $\square$

**Proposition 7.2 (uniform $1/N$ bound).** Let $x=N^{-1/2}\sum_{i=1}^Nu_i$ with i.i.d. copies of a process $u$ such that $\mathbb Eu(t)=0$, $|u(t)|\le K$ and $\mathbb E u(t)u(s)=G(t,s)$. For all times $t_1,\dots,t_{2n}$,
$$\Big|\mathbb E\prod_{j=1}^{2n}x(t_j)-\sum_{\text{pairings}}\prod G\Big|\le\frac{K^{2n}c_n}N,\qquad c_n=(2n-1)!!\,\tfrac{n(n-1)}2+b_{2n}-(2n-1)!!,$$
where $b_{2n}$ is the number of set partitions of $2n$ points into blocks of size at least 2 ($b_4=4$, $b_6=41$). For the telegraph network ($K=2^{-1/2}$, $G=G_{HO}$) the four- and six-point functions are within $1/N$ and $\tfrac{71}{8}/N$ of the oscillator's.

*Proof.* Expanding the product, $\mathbb E\prod_j\sum_iu_i(t_j)=\sum_\pi N^{(|\pi|)}\prod_{B\in\pi}m(B)$. Here $\pi$ runs over set partitions with no singletons (singletons vanish by the zero mean), $N^{(k)}=N(N-1)\cdots(N-k+1)$, and $m(B)=\mathbb E\prod_{j\in B}u(t_j)$, which satisfies $|m(B)|\le K^{|B|}$. Pairings ($|\pi|=n$) carry the factor $N^{(n)}/N^n\in[1-\frac{n(n-1)}{2N},1]$, and their sum without that factor is the Wick sum. Partitions with $|\pi|\le n-1$ carry $N^{(|\pi|)}/N^n\le1/N$. $\square$

The bound itself is generic: it holds equally for the cosine–Cauchy network with $A=\pm1$ ($K=1$). What distinguishes the telegraph network is that its $O(1/N)$ non-Gaussianity comes with full RP, clustering, a unique vacuum and an explicit Hamiltonian.

**Remarks.** (i) *Finite-width corrections can be physical.* Section 3.4.3 of [1] observes that, in the cases it can decide, finite-width corrections are not of the RP-and-clustering kind required of an interacting theory. Theorem 7.1 gives a finite-width network whose $O(1/N)$ non-Gaussianity *is* of that kind. It is the non-Gaussian, fully RP, clustering spin-$N/2$ quantum mechanics, which reduces to the oscillator in the Inönü–Wigner limit $j\to\infty$ [18]. We do not call it "interacting": its Heisenberg dynamics $\hat x_N(t)$ is still exactly harmonic in real time, because $H_N=\hat n$ and $\hat x_N$ changes $n$ by $\pm1$. The deformation sits in the operator algebra (su(2) instead of Heisenberg), not in the spectrum.

(ii) *Relation to the construction of [1].* The two-layer construction of [1] uses deterministic clocks and engineers the probability that no first-layer sign changes to be $e^{-\tau}$, which works only for $\tau\le N$ (Appendix C of [1]). With a Poisson clock this probability is automatically exponential, the construction is unnecessary, and the single-layer network is already exact for all $\tau$ and fully RP. The probabilistic picture proposed in the conclusions of [1] ("every first-layer unit changes sign an even number of times") becomes literally true, with Poisson-distributed sign changes.

(iii) *Ehrenfest and Kac.* The magnetization $M(t)$ is the continuous-time Ehrenfest urn, whose Ornstein–Uhlenbeck limit goes back to Kac [15, 16]. Its eigenfunctions are Krawtchouk polynomials, which are su(2) matrix elements [19].

---

## 8. Double well: a telegraph neuron is an exact two-level instanton gas

Let $H\ge0$ be a one-dimensional Schrödinger operator with nondegenerate ground state $\Omega$ ($H\Omega=0$), invariant under parity $P$ with $P\hat xP=-\hat x$. Let $\psi_1$ be the first excited state, odd, with energy $\Delta$, let $c=|\langle\psi_1|\hat x|\Omega\rangle|$ and $E_3$ the energy of the second odd state.

**Proposition 8.1 (two-level truncation = one telegraph neuron).** The two-level theory $(\mathbb C^2,\ H_2=\Delta|\psi_1\rangle\langle\psi_1|,\ \hat x_2=c(|\Omega\rangle\langle\psi_1|+|\psi_1\rangle\langle\Omega|))$ has exactly the Schwinger functions of the width-1 telegraph network $x(t)=c\,s(t)$ with flip rate $\Delta/2$, at all orders.

*Proof.* The telegraph chain has generator $-\tfrac\Delta2(1-\sigma^x)$ and field $c\sigma^z$. In the $\sigma^x$ basis, $\sigma^z$ is off-diagonal, $|{+}\rangle\mapsto\Omega$ and $|{-}\rangle\mapsto\psi_1$, and the formula of Theorem 7.1(b) applies. $\square$

In the dilute instanton gas of a symmetric double well, instantons and anti-instantons form a Poisson process of density $Ke^{-S_0}$, and $\Delta=2Ke^{-S_0}$ [20]. The flip rate $\Delta/2$ is therefore exactly the instanton density, and Proposition 8.1 states that *the telegraph neuron is the point-instanton gas*. Theorem A.1 of [1] adds a sharp complement: a stationary instanton gas with *smooth* (absolutely continuous) kinks can never be exactly fully RP. Exact RP with finite-width kinks requires non-absolutely-continuous fluctuations.

**Proposition 8.2 (two-point remainder).** $\big|\langle x(\tau)x(0)\rangle-c^2e^{-\Delta|\tau|}\big|\le(\langle x^2\rangle-c^2)\,e^{-E_3|\tau|}$.

*Proof.* $\langle x(\tau)x(0)\rangle=\sum_n|\langle n|\hat x|\Omega\rangle|^2e^{-E_n|\tau|}$. Only odd $n$ contribute, $\sum_n|\langle n|\hat x|\Omega\rangle|^2=\langle x^2\rangle$, and $E_n\ge E_3$ for odd $n\ge3$. $\square$

**Numerical test** ($\hbar=m=1$, $H=-\tfrac12\partial_x^2+(x^2-a^2)^2$, $a=1.5$; finite differences on $[-5,5]$ with 2400 points). We find

* $\Delta=E_1-E_0=0.041822$, $E_2-E_0=2.9375$, $E_3-E_0=3.8031$;
* $c=1.35336$, $c^2=1.83157$, and $\langle x^2\rangle=1.94017$.

The bound of Proposition 8.2 holds on $\tau\in[0,120]$. Four-point functions of the double well (spectral sum over 40 states) and of the telegraph neuron differ by relative amounts $3.2\times10^{-4}$, $4.8\times10^{-3}$ and $3.9\times10^{-8}$ at consecutive gaps $(2,2,2)$, $(3,1,3)$ and $(5,5,5)$. The largest difference occurs where the middle gap is short, as expected from the $e^{-(E_2-E_0)\tau_2}$ correction.

*Learning.* We fit the exact double-well two-point function on 600 points in $[0,150]$ with relative weights, using nonnegative least squares over 400 log-spaced rates in $[10^{-3},10^{1.5}]$ (Proposition 6.3). The learned weight within a factor $1.25$ of $\Delta$ is $1.83232$ (exact $c^2=1.83157$), the weighted rate is $0.04184$ (exact $0.041822$), and the mean relative fit error is $1.5\times10^{-4}$. The learned network is fully RP and mixing by construction. For the oscillator the same procedure returns weight $0.5$ at rate $1$ to machine precision. This is a small, controlled realization of the programme suggested in [1]: the "neurons" learned from the double-well propagator are telegraph units whose flip rate is the tunnelling (instanton) rate. We stress that only two-point data are fitted; the agreement of higher-point functions is the content of Proposition 8.1 and of the four-point numbers above, not of the fit.

---

## 9. Numerical verification

The supplement's `verify.py` (numpy/scipy, seeded, runtime about 5–10 s) prints 47 checks, all PASS. The checks, by section:

* **S1.** Lemma 4.2 on random frequency vectors.
* **S2.** Prony witnesses of Remark 4.7 for the cosine–Cauchy network of [1]:
  * the past sample is recovered from three ($N=1$) or six ($N=2$) future samples in 100% and 99.997% of $4\times10^5$ draws;
  * $q(H,H)=-0.2988\pm0.0008$ and $-0.2649\pm0.0007$ (z-scores −362 and −401), equal to $-\mathbb E|F-UF|^2$;
  * the same network's two-point function is exactly $\tfrac12e^{-|\tau|}$.
* **S3.** Square-wave networks of depth 1 and 2, 40 draws each. The past on $[-2,0]$ is reconstructed from the future path by minimizing an FFT-computed mismatch over shifts up to $6000$. The median relative $L^1$ error is $0.000$ (fraction of draws with error below 5%: 0.97 and 1.00), against $1.57$ and $1.13$ for a random shift. This illustrates Claim A of Theorem 4.3.
* **S4.** Monte Carlo of the telegraph network at $N=1,4,16$ ($4\times10^5$ samples): the two-point function equals $\tfrac12e^{-\tau}$ and the four-point function matches Theorem 7.1(d), within 4 standard errors.
* **S5.** Exact OS reconstruction for $N=1,\dots,10$:
  * reversibility of the Ehrenfest generator and spectrum $\{0,\dots,N\}$;
  * the Holstein–Primakoff matrix elements;
  * 2-, 4- and 6-point Schwinger functions from the spin formula equal to those from the Markov chain (to $10^{-10}$);
  * minimal uncertainty, $\langle[\hat x,\hat p]\rangle=i$, the deformed commutator, and the identity $H_N-H_N^2/N=\tfrac12(\hat x^2+\hat p^2-1)$;
  * $\langle x^4\rangle$ and the $x^2x^2$ correlator, and the clustering bound with gap 1.
* **S6.** Exact RP Gram matrices of 12 random nonlinear observables $F(x(t_1),x(t_2))$ for $N=1,2,3,5$ are symmetric positive semidefinite (minimal relative eigenvalue $-2\times10^{-16}$).
* **S7.** Clock neurons:
  * Brownian clock with cosine is exact;
  * Brownian clock with square wave follows the harmonic factorization and is *not* exponential;
  * half-turn Poisson clock with triangle wave is exact;
  * resampling clock with sawtooth is exact;
  * half-turn clock with sawtooth gives $g\to\tfrac14$.
* **S8.** Random-rate telegraph units with rate law $\mathrm{Exp}(1)$ give $1/(1+\tau)$ at widths 1 and 5, and the log-grid snapping bound of Proposition 6.2 holds on 20 random measures.
* **S9.** Proposition 7.2 for $n=2,3$ at $N\in\{1,2,3,5,8,13,21\}$ (observed error at most 0.50 and 0.41 of the bound), and $b_4=4$, $b_6=41$.
* **S10.** The double-well results of Section 8.

## 10. Limitations and open problems

1. **Scope of the no-go.** Corollary 4.5 does not cover deep networks in which a first layer that is neither finitely valued nor Lipschitz feeds discontinuous later layers (for example, sawtooth at every layer). We expect Proposition 4.4 to extend to them when the discontinuity sets are transversal to the flow direction $\omega$, but we have not proved it. Non-periodic first layers are not covered either.
2. **Dimension.** Everything here is about $d=1$. In $d\ge2$, Harvey's theorem [5] obstructs pointwise finite-variance RP ensembles regardless of width. Whether random-clock constructions (for example, Poisson-driven fields on $\mathbb R^d$) escape it in some distributional sense is open.
3. **Countable parameters.** The positive results use countably many random parameters per unit (Poisson times), though only finitely many in each bounded time window. By Theorem 4.1 this cannot be avoided for quasi-periodic finite-parameter networks. Whether it can be avoided by *other* finite-parameter deterministic dynamics (a time shift acting on parameters as a mixing flow) is open. We conjecture that it cannot, since determinism is the obstruction.
4. **Learning.** Our learning scheme (Section 6) fits only two-point data, and full RP is built in by restricting to Markov-clock networks. Learning higher-point data (for example, of the double well beyond the two-level truncation) within fully RP architectures, such as networks of reversible finite-state chains with stoquastic generators, is a natural next step that we have not carried out.
5. **Numerics** are illustrations of the theorems, not substitutes for them. The double-well spectrum comes from a second-order finite-difference discretization; all comparisons are made within that same discretization.

## 11. Data and code

The supplement contains `verify.py` (single file, Python 3 with numpy and scipy). It reproduces every number in Remark 4.7 and Sections 8 and 9 and prints PASS/FAIL for each of 47 checks and a final count ("Total: 47/47 PASS"). No external data are used. All random number generators are seeded.

## References

[1] K. Hashimoto, T. Miyachi, S. Nishimura, T. Shigemura, N. Tanahashi, J. Totsuka, T. Yoda, S. Yoshikawa, *Learning of neural network field theory*, arXiv:2612.39401 [hep-th] (2026).

[2] J. Halverson, A. Maiti, K. Stoner, *Neural networks and quantum field theory*, Mach. Learn. Sci. Tech. 2 (2021) 035002, arXiv:2008.08601.

[3] J. Halverson, *Building quantum field theories out of neurons*, arXiv:2112.04527.

[4] C. Ferko, J. Halverson, *Quantum mechanics and neural networks*, Mach. Learn. Sci. Tech. 7 (2026) 015002, arXiv:2504.05462.

[5] T. R. Harvey, *What neural network field theory can and cannot realise on a computer*, arXiv:2608.21523.

[6] C. Ferko, A. Mutchler, *Neural network field theory at finite width*, arXiv:2608.21588.

[7] B. Duboeuf, F. Ruehle, *Numerical neural network field theory from Schwinger–Dyson identities*, arXiv:2612.13464.

[8] Z. Zhang, *Optimal architecture and fundamental bounds in neural network field theory*, Phys. Rev. D 114 (2026) L061704, arXiv:2604.27050.

[9] K. Osterwalder, R. Schrader, *Axioms for Euclidean Green's functions*, Commun. Math. Phys. 31 (1973) 83.

[10] K. Osterwalder, R. Schrader, *Axioms for Euclidean Green's functions II*, Commun. Math. Phys. 42 (1975) 281.

[11] J. Glimm, A. Jaffe, *Quantum Physics: A Functional Integral Point of View*, 2nd ed., Springer (1987).

[12] K.-H. Neeb, G. Ólafsson, *Reflection Positivity: A Representation Theoretic Perspective*, SpringerBriefs in Math. Phys. 32, Springer (2018), arXiv:1802.09037.

[13] P. Jorgensen, K.-H. Neeb, G. Ólafsson, *Reflection positivity on real intervals*, Semigroup Forum 96 (2018) 31, arXiv:1608.04010.

[14] D. V. Widder, *The Laplace Transform*, Princeton University Press (1946).

[15] M. Kac, *Random walk and the theory of Brownian motion*, Amer. Math. Monthly 54 (1947) 369.

[16] P. Ehrenfest, T. Ehrenfest, *Über zwei bekannte Einwände gegen das Boltzmannsche H-Theorem*, Phys. Z. 8 (1907) 311.

[17] T. Holstein, H. Primakoff, *Field dependence of the intrinsic domain magnetization of a ferromagnet*, Phys. Rev. 58 (1940) 1098.

[18] E. Inönü, E. P. Wigner, *On the contraction of groups and their representations*, Proc. Natl. Acad. Sci. USA 39 (1953) 510.

[19] P. Feinsilver, J. Kocik, *Krawtchouk polynomials and Krawtchouk matrices*, in: Recent Advances in Applied Probability, Springer (2005) 115.

[20] S. Coleman, *The uses of instantons*, in: Aspects of Symmetry, Cambridge University Press (1985).

[21] L. Meronen, M. Trapp, A. Solin, *Periodic activation functions induce stationarity*, NeurIPS 34 (2021), arXiv:2110.13572.

[22] A. Rahimi, B. Recht, *Random features for large-scale kernel machines*, NeurIPS 20 (2007).

[23] A. S. Besicovitch, *Almost Periodic Functions*, Cambridge University Press (1932).

[24] J. W. S. Cassels, *An Introduction to Diophantine Approximation*, Cambridge University Press (1957).

[25] H. Steinhaus, *Sur les distances des points dans les ensembles de mesure positive*, Fund. Math. 1 (1920) 93.

[26] C. L. Lawson, R. J. Hanson, *Solving Least Squares Problems*, Prentice-Hall (1974).

[27] K. Sato, *Lévy Processes and Infinitely Divisible Distributions*, Cambridge University Press (1999).

[28] E. Nelson, *Construction of quantum fields from Markoff fields*, J. Funct. Anal. 12 (1973) 97.

[29] J. Lőrinczi, F. Hiroshima, V. Betz, *Feynman–Kac-Type Theorems and Gibbs Measures on Path Space*, de Gruyter (2011).

[30] S. Bravyi, D. P. DiVincenzo, R. Oliveira, B. M. Terhal, *The complexity of stoquastic local Hamiltonian problems*, Quantum Inf. Comput. 8 (2008) 361, arXiv:quant-ph/0606140.
