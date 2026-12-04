# Universal Shell–Cauchy–Schwarz Ceilings for Amplified Weil Sums, Unconditional Extremal Spread Beyond $\frac{3}{2}\log q^*$, Unbounded $\pm\Omega(\sqrt{T/\pi})$ Zero Fluctuations, and Simultaneous $0$-vs.-$\ge 3$ Central Zero Clustering

## 1. Introduction and Main Results

Let $\chi^*$ denote a primitive Dirichlet character of conductor $q^*$, and let $\Phi : \mathbb{R} \to \mathbb{R}$ be an even admissible test function with $\Phi(x) \ll (1 + |x|)^{-2}$ whose Fourier transform
$$\widehat{\Phi}(u) := \int_{-\infty}^{\infty} \Phi(x) e^{-2\pi i x u}\,dx$$
is supported in $[-\beta, \beta]$ and has bounded variation on $[-\beta, \beta]$. Writing the nontrivial zeros of $L(s, \chi^*)$ as $\rho = \frac{1}{2} + i\gamma$ ($\gamma \in \mathbb{C}$ unconditionally; $\gamma \in \mathbb{R}$ under the Generalized Riemann Hypothesis, GRH), Weil's explicit formula relates the normalized zero sum $W_{\chi^*}(\Phi; Q) := \sum_{\rho} \Phi\!\left(\frac{\gamma \log Q}{2\pi}\right)$ and its classical-scale counterpart $\widetilde{W}_{\chi^*}(\Phi; Q) := (\log Q)\,W_{\chi^*}(\Phi; Q)$ to a Dirichlet polynomial over prime powers up to $P = \lfloor Q^\beta \rfloor$.

Fix a smooth nonnegative modulus bump $\psi_{\mathrm{mod}} \in C_c^\infty((\frac{1}{2}, 1))$ with $\int_0^\infty x\psi_{\mathrm{mod}}(x)\,dx > 0$, set $Q_0 := Q/(\log Q)^8$, and for $\alpha \in (0, 1)$, $N = \lfloor Q^\alpha \rfloor$, and any nonzero complex vector $c = (c_1, \dots, c_N) \in \mathbb{C}^N$, form the high-conductor family averages weighted by the multiplicative amplifier $|D_c(\chi)|^2 := \left|\sum_{j=1}^N c_j \chi(j)\right|^2$:
$$\mathcal{N}_Q^{\mathrm{high}}(c; Q_0) := \sum_q \psi_{\mathrm{mod}}\!\left(\frac{q}{Q}\right) \sum_{\substack{\chi \bmod q \\ \operatorname{cond}(\chi) > Q_0}} |D_c(\chi)|^2,$$
$$\mathcal{W}_Q^{\mathrm{high}}(c; \Phi; Q_0) := \sum_q \psi_{\mathrm{mod}}\!\left(\frac{q}{Q}\right) \sum_{\substack{\chi \bmod q \\ \operatorname{cond}(\chi) > Q_0}} |D_c(\chi)|^2 W_{\chi^*}(\Phi; Q),$$
where $\chi^*$ is the primitive character inducing $\chi \bmod q$. Building on the complementary-modulus asymptotic large sieve framework of Conrey–Iwaniec–Soundararajan [1], our recent work [2] proved unconditionally that whenever $\alpha \in (0, 1)$ and $\beta > 0$ satisfy $\alpha + \beta < 2$, off-diagonal wrap-around congruences cancel uniformly over **every** nonzero $c \in \mathbb{C}^N$:
$$\frac{\mathcal{W}_Q^{\mathrm{high}}(c; \Phi; Q_0)}{\mathcal{N}_Q^{\mathrm{high}}(c; Q_0)} = \widehat{\Phi}(0) - \mathcal{A}_Q(c; \Phi) + O_{\alpha, \beta, \Phi, \psi_{\mathrm{mod}}}\!\left(\frac{\log\log Q}{\sqrt{\log Q}}\right), \tag{1.1}$$
where $\kappa(n) := \prod_{\ell \mid n} \frac{\ell}{\ell + 1}$ and the normalized amplifier Rayleigh quotient is
$$\mathcal{A}_Q(c; \Phi) := \frac{2 \operatorname{Re} \sum_{jp \le N} \kappa(jp) c_j \overline{c_{jp}} \frac{\log p}{\sqrt{p}\log Q}\widehat{\Phi}\!\left(\frac{\log p}{\log Q}\right)}{\sum_{j=1}^N \kappa(j)|c_j|^2}. \tag{1.2}$$

Because (1.1) imposes **no** smoothness, positivity, or size constraint on $c \in \mathbb{C}^N$, it opens a fundamental spectral question: *How large can $|\mathcal{A}_Q(c; \Phi)|$ be over arbitrary vectors $c \in \mathbb{C}^N$, and what extremal zero-distribution phenomena become attainable once one abandons flat/smooth $z = 1$ amplifiers ($|c_j| \asymp j^{-1/2}$) in favor of high-weight squarefree multiplicative Selberg–Delange amplifiers ($\mu^2(j)\lambda^{\omega(j)}$ or prime-scale-weighted $\mu^2(j)\prod_{p \mid j} g(\frac{\log p}{\log Q})$)?*

In [2], restricting to smooth $z = 1$ profiles $c_\pm(j) = (\pm 1)^{\Omega(j)} f(\frac{\log j}{\log N})/\sqrt{j\log N}$ yielded three ceilings: an unconditional extremal Weil spread of $1.3739\log q^*$ (breaking $\frac{4}{3}\log q^*$), a rigid $\pm\frac{1}{2}$ asymptotic large-$T$ fluctuation ceiling governed by Plancherel's identity $\int_{-\alpha T/(2\pi)}^{\alpha T/(2\pi)} |\widehat{f}(\xi)|^2\,d\xi / \|f\|_2^2 \le 1$, and simultaneous $0$-vs.-$\ge 2$ clustering in a central box of half-width $1.20\pi/\log q^*$ (with repulsion $0.63025$ mean spacings). In this paper we establish the universal Hilbert-space minimax ceiling governing (1.2) across **all** $c \in \mathbb{C}^N$, and we construct explicit multiplicative amplifiers that nearly saturate that ceiling across every regime—breaking $\frac{3}{2}\log q^*$ unconditionally, shattering the $\pm\frac{1}{2}$ large-$T$ ceiling with unbounded $\pm\Omega(\sqrt{T/\pi})$ fluctuations, and achieving simultaneous $0$-vs.-$\ge 3$ clustering in one central box (pushing central repulsion past $0.943$ mean spacings).

### Main Theorems

For any bounded measurable $\widehat{\Phi}$ on $[0, \alpha]$ ($\alpha \in (0, 1]$), define the **Shell–Cauchy–Schwarz minimax functional**
$$B_{\mathrm{CS}}(\Phi; \alpha) := \inf_{\substack{\eta : [0, \alpha] \to (0, \infty) \\ \eta \text{ piecewise constant}}} \sup_{u \in [0, \alpha]} \left[u\eta(u) + \int_u^\alpha \frac{|\widehat{\Phi}(y - u)|^2}{\eta(y)}\,dy\right]. \tag{1.3}$$

**Theorem 1 (Universal Shell–Cauchy–Schwarz Minimax Ceiling, Prime-Power Disposal, and Doubly Universal Boas–Kac Barrier — Unconditional).**
*Fix $\alpha \in (0, 1)$ and $\beta > 0$ with $\alpha + \beta < 2$, and let $\Phi$ be an even admissible test function with $\Phi(x) \ll (1 + |x|)^{-2}$, $\operatorname{supp}(\widehat{\Phi}) \subseteq [-\beta, \beta]$, and $\widehat{\Phi} \in \mathrm{BV}([-\beta, \beta])$. Then:*
*(a) **Universal ceiling over all $c \in \mathbb{C}^N$.** Uniformly over all nonzero $c \in \mathbb{C}^N$ ($N = \lfloor Q^\alpha \rfloor$),*
$$\limsup_{Q \to \infty} \sup_{0 \neq c \in \mathbb{C}^N} |\mathcal{A}_Q(c; \Phi)| \le B_{\mathrm{CS}}(\Phi; \alpha) \le B_{\mathrm{CS}}(\Phi; 1). \tag{1.4}$$
*(b) **Uniform prime-power $p \mid j$ Schur bound.** Letting $M_{p \mid j}^{(N)}$ be the symmetric $N \times N$ matrix with entries $(M_{p \mid j}^{(N)})_{j, jp} = (M_{p \mid j}^{(N)})_{jp, j} = \frac{\log p}{\sqrt{p}\log N}$ for $p \mid j, jp \le N$, we have $\|M_{p \mid j}^{(N)}\|_{\mathrm{op}} \le \frac{2}{\log N}\max_{m \le N}\sum_{p \mid m}\frac{\log p}{\sqrt{p}} = \frac{4 + o(1)}{\sqrt{\log N}}$. Consequently, the $p \mid j$ terms in (1.2) contribute at most $\|\widehat{\Phi}\|_\infty \frac{4\sqrt{\alpha} + o(1)}{\sqrt{\log Q}}$ uniformly over every nonzero $c \in \mathbb{C}^N$.*
*(c) **Doubly universal Boas–Kac barrier for nonnegative kernels ($\beta \le 1$).** If in addition $\Phi(x) \ge 0$ for all $x \in \mathbb{R}$, $\operatorname{supp}(\widehat{\Phi}) \subseteq [-1, 1]$, and $\widehat{\Phi}(0) = 1$, then $|\widehat{\Phi}(v)| \le \cos\!\left(\frac{\pi}{\lfloor 1/v \rfloor + 2}\right)$ for all $v \in (0, 1)$, and rigorous interval arithmetic certification (40-digit precision, $N_{\mathrm{sub}} = 1500$ uniform bins) establishes*
$$B_{\mathrm{CS}}(\Phi; \alpha) \le B_{\mathrm{CS}}^{\mathrm{BK}}(1) \le 0.820056019 < 0.8201. \tag{1.5}$$
*For the Fejér kernel $\widehat{\Phi}_{\mathrm{Fej}}(v) = (1 - |v|)_+$ and the quadratic Fejér–Riesz kernel $\Phi_{\mathrm{quad}}$ of Theorem 2, the same certification establishes*
$$B_{\mathrm{CS}}(\Phi_{\mathrm{Fej}}; 1) \le 0.751302869 < 0.7514, \qquad B_{\mathrm{CS}}(\Phi_{\mathrm{quad}}; 1) \le 0.781232561 < 0.7813. \tag{1.6}$$

Theorem 1(c) shows that within $\alpha < 1$, $\beta \le 1$, and $\Phi \ge 0$, **no** amplifier $c \in \mathbb{C}^N$ and **no** nonnegative kernel $\Phi$ can move the family-averaged Weil sum outside $[0.1799, 1.8201]$. Conversely, our next theorem reaches **$99.07\%$** of the certified Shell–CS ceiling of $\Phi_{\mathrm{quad}}$ using a pure classical integer-power Selberg–Delange amplifier ($\lambda = 2, z = 4$), strictly beating both the universal Fejér ceiling $0.7514$ and the classical $\frac{3}{2}\log q^*$ spread threshold.

**Theorem 2 (Unconditional Extremal Weil Spread Beyond $\frac{3}{2}\log q^*$ via Pure Classical Selberg–Delange).**
*Define the even nonnegative admissible kernel $\Phi_{\mathrm{quad}}(x) := \|g\|_2^{-2}\left|\int_{-1/2}^{1/2} g(t) e^{-2\pi i x t}\,dt\right|^2 \ge 0$ with $g(t) := 1 - \frac{157}{250}(2t)^2$ on $[-\frac{1}{2}, \frac{1}{2}]$ (so $\operatorname{supp}(\widehat{\Phi}_{\mathrm{quad}}) \subseteq [-1, 1]$ and $\widehat{\Phi}_{\mathrm{quad}}(0) = 1$). Taking $\alpha = \frac{999}{1000}$, $\beta = 1$, and the squarefree Selberg–Delange amplifiers $c_+(j) := \mu^2(j) 2^{\omega(j)} j^{-1/2} f(\frac{\log j}{\log Q})$ and $c_-(j) := \mu(j) 2^{\omega(j)} j^{-1/2} f(\frac{\log j}{\log Q})$ ($z = \lambda^2 = 4$) with $f(u) := 1 - \frac{121}{1000}u - \frac{1517}{1000}u^2 + \frac{806}{1000}u^3$, we have unconditionally as $Q \to \infty$:*
$$\frac{\mathcal{W}_Q^{\mathrm{high}}(c_\pm; \Phi_{\mathrm{quad}}; Q_0)}{\mathcal{N}_Q^{\mathrm{high}}(c_\pm; Q_0)} = 1 \mp \mathcal{A}_{\mathrm{P2}} + O\!\left(\frac{\log\log Q}{\sqrt{\log Q}}\right),$$
*where exact rational arithmetic evaluates*
$$\mathcal{A}_{\mathrm{P2}} = \frac{126743986561662199580877860498212239070372925140941}{163756046297890198003335083504304400000000000000000} = 0.7739804998\dots > \frac{3}{4}. \tag{1.7}$$
*Consequently, for all sufficiently large $Q$, taking maxima and minima over all primitive Dirichlet characters $\chi^*$ of conductor $q^* \in (Q_0, Q]$, we have unconditionally:*
$$\max_{\chi^* : \, q^* \in (Q_0, Q]} \frac{\widetilde{W}_{\chi^*}(\Phi_{\mathrm{quad}}; Q)}{\log q^*} > 1.77398 > \frac{7}{4}, \qquad \min_{\chi^* : \, q^* \in (Q_0, Q]} \frac{\widetilde{W}_{\chi^*}(\Phi_{\mathrm{quad}}; Q)}{\log q^*} < 0.22602 < \frac{1}{4}, \tag{1.8}$$
$$\max_{\chi^* : \, q^* \in (Q_0, Q]} \frac{\widetilde{W}_{\chi^*}(\Phi_{\mathrm{quad}}; Q)}{\log q^*} - \min_{\chi^* : \, q^* \in (Q_0, Q]} \frac{\widetilde{W}_{\chi^*}(\Phi_{\mathrm{quad}}; Q)}{\log q^*} > 1.54796 > \frac{3}{2}. \tag{1.9}$$

Under GRH, every nontrivial zero $\rho = \frac{1}{2} + i\gamma$ of $L(s, \chi^*)$ has $\gamma \in \mathbb{R}$, and we denote the central zero count (with multiplicity) by
$$N_{\chi^*}\!\left(\frac{T}{\log q^*}\right) := \#\!\left\{\rho = \frac{1}{2} + i\gamma \text{ of } L(s, \chi^*) : |\gamma| \le \frac{T}{\log q^*}\right\},$$
whose mean near $\gamma = 0$ is $T/\pi$. Because the Beurling–Selberg–Vaaler minorants and majorants $\Phi_{\min, \beta}^{\mathrm{V}} \le \mathbf{1}_{[-T/(2\pi), T/(2\pi)]} \le \Phi_{\max, \beta}^{\mathrm{V}}$ [3, 4] are **not** globally nonnegative, Boas–Kac does not cap their Fourier transforms: $|\widehat{\Phi}_{\pm, \beta}^{\mathrm{V}}(v)| \approx \frac{|\sin(Tv)|}{\pi v}$ carries $L^2$-norm $\sim \sqrt{T/(2\pi)}$. Tuning the Selberg–Delange exponent $z = \lambda^2 = 2 a \alpha T$ with $T$ shatters Paper XX's $\pm\frac{1}{2}$ Plancherel ceiling and matches the exact $\sqrt{T/\pi}$ scaling of $B_{\mathrm{CS}}$ to within $4.2\%$.

**Theorem 3 (Unbounded $\pm\Omega(\sqrt{T/\pi})$ Large-$T$ Zero Fluctuations and Exact Matching Shell–CS Scaling — GRH).**
*Assume GRH for Dirichlet $L$-functions. Fix $\alpha \in (0, 1)$ and $\beta \in [\alpha, 2 - \alpha)$, and let $\Phi_{\min, \beta}^{\mathrm{V}}, \Phi_{\max, \beta}^{\mathrm{V}}$ be the rescaled Vaaler extremal minorant and majorant of $\mathbf{1}_{[-T/(2\pi), T/(2\pi)]}$ with Fourier support $[-\beta, \beta]$.*
*(a) **Exact two-sided Shell–CS asymptotic.** As $T \to \infty$,*
$$B_{\mathrm{CS}}(\Phi_{\pm, \beta}^{\mathrm{V}}; \alpha) = \left(\sqrt{2\alpha} + O_{\alpha, \beta}\!\left(T^{-1/3}\right)\right)\sqrt{\frac{T}{\pi}}, \qquad C_{\mathrm{CS}} := \sqrt{2} \in (1.414213, 1.414214). \tag{1.10}$$
*(b) **Unbounded two-sided zero fluctuations via large-$z$ Selberg–Delange amplifiers.** For every fixed $\varepsilon > 0$ and all sufficiently large $T \ge T_0(\varepsilon)$,*
$$\liminf_{Q \to \infty} \max_{\chi^* : \, q^* \in (Q_0, Q]} \left(N_{\chi^*}\!\left(\frac{T}{\log q^*}\right) - \frac{T}{\pi}\right) \ge \left(C_{\mathrm{SD}}^{\mathrm{pm}} - \varepsilon\right)\sqrt{\frac{T}{\pi}}, \tag{1.11}$$
$$\limsup_{Q \to \infty} \min_{\chi^* : \, q^* \in (Q_0, Q]} \left(N_{\chi^*}\!\left(\frac{T}{\log q^*}\right) - \frac{T}{\pi}\right) \le -\left(C_{\mathrm{SD}}^{\mathrm{pm}} - \varepsilon\right)\sqrt{\frac{T}{\pi}}, \tag{1.12}$$
*where 60-digit interval arithmetic certifies the phase-matched Selberg–Delange constant $C_{\mathrm{SD}}^{\mathrm{pm}} \in (1.35476, 1.35479)$ (at $a_1 = \frac{481421}{1000000}$, achieving $95.80\%$ of $C_{\mathrm{CS}} = \sqrt{2}$). Even without prime sign flips, pure constant-$g$ Selberg–Delange amplifiers achieve (1.11)–(1.12) with certified constant $C_{\mathrm{SD}} \in (1.281984, 1.281985)$ (at $a_0 = \frac{718522}{1000000}$, $90.65\%$ of $\sqrt{2}$).*

Our fourth main theorem pushes low-lying central clustering from Paper XX's $0$-vs.-$\ge 2$ gap to a simultaneous **$0$-vs.-$\ge 3$ gap** inside a single central box, while simultaneously jumping central zero repulsion from $0.63025$ to **$0.943$ mean spacings**. This requires generalizing classical constant-weight Selberg–Delange to **prime-scale-weighted multiplicative amplifiers** $m_Q(n) = \mu^2(n)\prod_{p \mid n} g(\frac{\log p}{\log Q})$ ($g(v) \equiv g_0$ on $[0, d_0]$, polynomial on $[d_0, \alpha]$), whose normalized logarithmic density satisfies a Volterra integral equation certified rigorously via Forward Discrete Volterra Induction.

**Theorem 4 (Simultaneous $0$-vs.-$\ge 3$ Central Zero Clustering and Central Repulsion Beyond $0.943$ Mean Spacings — GRH).**
*Assume GRH for Dirichlet $L$-functions, and set $B := \frac{943}{1000}$ ($T/\pi = 2B = 1.886$). For all sufficiently large $Q$, within the single high-conductor primitive family $q^* \in (Q/(\log Q)^8, Q]$:*
*(a) **Zero-free central box ($0$ zeros).** Using the $K = 8$ Legendre majorant $\Phi_+$ ($\beta_+ = 1$) and prime-scale amplifier of parameter set $\mathcal{P}_+$ ($\alpha_+ = \frac{999}{1000}, d_0 = \frac{1}{10}$) in Section 5.2, rigorous global $[0, +\infty)$ and Forward Discrete Volterra Induction interval certification (60-digit precision) proves $W_+ \in [0.9967507, 0.9977404] < 1$. Hence there exists a primitive character $\chi_0^*$ of conductor $q_0^* \in (Q_0, Q]$ having **zero** nontrivial zeros in*
$$|\gamma| \le \frac{1.886\pi}{\log q_0^*} \qquad \left(\text{i.e., } |\gamma| > \frac{5.92504}{\log q_0^*} = 0.943 \cdot \frac{2\pi}{\log q_0^*}, \text{ a central zero-free window of } 1.886 \text{ mean spacings}\right). \tag{1.13}$$
*(b) **Simultaneous $\ge 3$-zero clustering in the same central box.** Using the $K = 8$ Legendre minorant $\Phi_-$ ($\beta_- = \frac{1199}{1000}$) and alternating (sign-flipping) prime-scale amplifier $c_-$ of parameter set $\mathcal{P}_-$ ($\alpha_- = \frac{4}{5}, d_0 = \frac{1}{10}$) in Section 5.2, the same certification proves $W_- \in [2.0036522, 2.0036625] > 2$. Hence there exists a primitive character $\chi_3^*$ of conductor $q_3^* \in (Q_0, Q]$ having **at least $3$ nontrivial zeros** (counted with multiplicity) in the identical box $|\gamma| \le 1.886\pi/\log q_3^*$.*

Finally, Section 6 investigates why pushing amplifier lengths past $\alpha = 1$ into $\alpha \in (1, 2)$ hits a structural wall in the denominator $\mathcal{N}_Q^{\mathrm{high}}(c; Q_0)$ itself.

**Proposition 5 ($\alpha \in (1, 2)$ Principal-Character Denominator Collapse for Smooth Positive Amplifiers).**
*Fix $\alpha \in (1, 2)$ and set $N = \lfloor Q^\alpha \rfloor$. For the tail smooth amplifier $c_{\mathrm{sm}}^{\mathrm{tail}}(j) := j^{-1/2}\mathbf{1}_{Q < j \le N}$, the non-principal character second moment $D_{\mathrm{tot}} := \sum_{Q/2 < q \le Q} \sum_{\chi \bmod q, \, \chi \neq \chi_0} |D_c(\chi)|^2$ collapses relative to the diagonal norm $D_{\mathrm{diag}} := \sum_{Q/2 < q \le Q} \varphi(q)\sum_{j \le N, (j, q)=1} |c_j|^2$ at rate*
$$\frac{D_{\mathrm{tot}}(c_{\mathrm{sm}}^{\mathrm{tail}})}{D_{\mathrm{diag}}(c_{\mathrm{sm}}^{\mathrm{tail}})} \ll \frac{1}{(\alpha - 1)\log Q} \xrightarrow{Q \to \infty} 0. \tag{1.14}$$
*By contrast, finite-$Q$ diagnostics at $Q \in \{60, 120\}$ ($\alpha = 1.35$) show that while $c_{\mathrm{sm}}$ and $c_+$ suffer principal-character tail collapse, the Möbius amplifier $c_\mu(j) = \mu(j) j^{-1/2}$ preserves $> 93\%$ of its full diagonal norm and $> 97\%$ of its tail diagonal norm at $Q = 120$, exposing an averaged shifted-correlation (BDH/Chowla-type) obstruction for $\alpha \in (1, 2)$.*

**Scope disclaimer.** All results in this paper are family-averaged theorems over Dirichlet $L$-functions of large conductor $q^* \in (Q/(\log Q)^8, Q]$. Theorems 1, 2, and Proposition 5 are unconditional; Theorems 3 and 4 are conditional on GRH. None of these results establishes RH for $\zeta(s)$ or GRH for any individual Dirichlet $L$-function.

### Related-Work Comparison and Evidence Layers

| Reference | Family & Amplifier Class | Support / Range | Key Bound / Capability | Distinction from Present Work |
|---|---|---|---|---|
| Hughes–Rudnick [5] | Fixed prime $q$, unweighted | $\beta < 2$ | One-level density; Vaaler gives $T/\pi \pm \frac{1}{2}$ (unamplified sign) | No amplifier; $0$ zeros only for $T/\pi < 0.500$; $\ge 3$ zeros only for $T/\pi > 2.500$ |
| Drappeau–Pratt–Radziwiłł [6] | Primitive $q^* \le Q$, unweighted | $\beta < 2 + \frac{50}{1093}$ | Extended unweighted one-level density via Kloosterman sums | Unweighted family; does not separate upper/lower extreme characters |
| Conrey–Iwaniec–Soundararajan [1] | Asymptotic Large Sieve | Complementary moduli | Main-term cancellation in averaged multiplicative characters | Foundational asymptotic large sieve precedent; present work optimizes Hilbert-space Weil amplifiers |
| Sugiyama–Suriajaya [7] | Primitive family, $\lvert L(\frac{1}{2}, \chi)\rvert^2$-weighted | $\beta \le \frac{1}{3}$ | Weighted density $1 - (\frac{\sin\pi x}{\pi x})^2$ repelling low zeros | Fixed central-value weight on $[-1/3, 1/3]$; no clustering or unbounded fluctuations |
| Zhao [8] | Fixed modulus $q$, positivity method | Fixed $q$ | Conditional first-zero repulsion tending to $0.25$ mean spacing | Fixed modulus and $0.25$ repulsion vs. present $0.943$ mean spacings |
| Papers XVII & XIX [9, 10] | Fixed $q$ / all moduli, smooth $c_+$ | $\alpha + \frac{1}{2}\beta = 1$ / $(0,1)^2$ | Unconditional $\min \le 0.313065$; GRH repulsion $> 0.595$ | Restricted to smooth $c_+$; no Liouville/Möbius or $\beta \ge 1$ |
| Paper XX [2] | All moduli, smooth $z = 1$ $c_\pm, c_\mu$ | $\alpha < 1, \alpha + \beta < 2$ | Spread $> 1.3739$; $0$-vs.-$\ge 2$ at $T/\pi = 1.20$; $\pm\frac{1}{2}$ Vaaler ceiling | Smooth $z = 1$ amplifiers hit $\pm\frac{1}{2}$ Plancherel ceiling and $0$-vs.-$\ge 2$ limit |
| **Present Paper** | **All moduli, arbitrary $c \in \mathbb{C}^N$ & Selberg–Delange / prime-scale** | **$\alpha < 1, \alpha + \beta < 2$** | **Universal $B_{\mathrm{CS}}$ & Boas–Kac $\le 0.8201$; spread $> 1.5479 > \frac{3}{2}$; $\pm 1.3547\sqrt{T/\pi}$ fluctuations; $0$-vs.-$\ge 3$ & $0.943$ repulsion** | **Universal Hilbert-space ceilings + near-optimal multiplicative & prime-scale Volterra amplifiers** |

We maintain strict separation across three evidence layers:
- **Layer (I) Proved Analytic Theorems:** Theorems 1(a)–(c) (Shell–CS minimax, $p \mid j$ Schur bound, self-contained Boas–Kac proof), Theorem 2 (Selberg–Delange limit), Theorem 3(a)–(b) (two-sided $B_{\mathrm{CS}}$ asymptotic, large-$z$ Selberg–Delange limit, closed-form integral identity), Theorem 4 (elementary renewal–Gronwall discrete-to-continuous arithmetic proof, global Taylor/IBP/tail framework, Forward Discrete Volterra Induction), and Proposition 5.
- **Layer (II) Exact Rational and Interval Certificates:** `mpmath.iv` certifications in Theorems 1(c) (`dps = 40`), 3(b) (`dps = 60`), and 4 (`dps = 60`), plus the exact `fractions.Fraction` identity (1.7) in Theorem 2.
- **Layer (III) Finite-Scale Numerical Corroborations:** Gauss–Legendre Vaaler finite-$T$ table ($T/\pi \in \{10, 40, 200, 1000\}$), discrete $p \mid j$ operator norms ($N \in \{200, 1000, 5000\}$), and $\alpha = 1.35$ denominator decompositions ($Q \in \{60, 120\}$), all replayed deterministically by `verify_paper_xxi.py` (Section 7).

---

## 2. Proof of Theorem 1: Universal Shell–Cauchy–Schwarz Ceiling, Prime-Power Schur Bound, and Self-Contained Boas–Kac Proof

### 2.1. Proof of Theorem 1(a): Five-Line Shell–Cauchy–Schwarz Bound for Arbitrary $c \in \mathbb{C}^N$

Let $c \in \mathbb{C}^N$ be any nonzero vector ($N = \lfloor Q^\alpha \rfloor$), and introduce the $\kappa$-normalized vector $x_j := \sqrt{\kappa(j)}\, c_j$ ($1 \le j \le N$), so that $\|x\|_2^2 = \sum_{j=1}^N \kappa(j)|c_j|^2 > 0$. For every $j \ge 1$ and prime $p$, the definition $\kappa(n) = \prod_{\ell \mid n}\frac{\ell}{\ell + 1}$ satisfies $\kappa(jp)/\kappa(j) = \frac{p}{p+1} < 1$ when $p \nmid j$ and $\kappa(jp)/\kappa(j) = 1$ when $p \mid j$; hence in both cases
$$0 < \frac{\kappa(jp)}{\sqrt{\kappa(j)\kappa(jp)}} = \sqrt{\frac{\kappa(jp)}{\kappa(j)}} \le 1. \tag{2.1}$$
Therefore, letting $u_n := \frac{\log n}{\log Q} \in [0, \alpha]$ for $1 \le n \le N$ and $v_p := \frac{\log p}{\log Q}$, the triangle inequality gives
$$|\mathcal{A}_Q(c; \Phi)| \le \frac{2}{\|x\|_2^2} \sum_{jp \le N} |x_j|\,|x_{jp}| \frac{\log p}{\sqrt{p}\log Q}\left|\widehat{\Phi}(v_p)\right|. \tag{2.2}$$

Now let $\eta : [0, \alpha] \to (0, \infty)$ be any strictly positive piecewise-constant function with $\eta_{\min} := \inf \eta > 0$. For each pair $(j, p)$ with $jp \le N$, apply the weighted AM–GM inequality $2ab \le a^2 + b^2$ with weight $\eta(u_{jp})$ depending **only on the product shell $n = jp$**:
$$2 |x_j|\,|x_{jp}| \frac{\log p}{\sqrt{p}\log Q}\left|\widehat{\Phi}(v_p)\right| \le |x_j|^2 \frac{\log p}{p\log Q}\frac{|\widehat{\Phi}(v_p)|^2}{\eta(u_j + v_p)} + |x_{jp}|^2 \eta(u_{jp}) \frac{\log p}{\log Q}. \tag{2.3}$$
Summing (2.3) over all $jp \le N$ and grouping the second sum by $n = jp$: for each fixed $n \in \{1, \dots, N\}$, every prime divisor $p \mid n$ determines a unique pair $(n/p, p)$, and $\prod_{p \mid n} p \le n$ gives the universal logarithmic identity $\sum_{p \mid n} \log p \le \log n$. Hence
$$\sum_{jp \le N} |x_{jp}|^2 \eta(u_{jp}) \frac{\log p}{\log Q} = \sum_{n=1}^N |x_n|^2 \eta(u_n) \left(\frac{1}{\log Q}\sum_{p \mid n}\log p\right) \le \sum_{n=1}^N |x_n|^2 \, u_n \eta(u_n). \tag{2.4}$$
Combining (2.2)–(2.4) yields, uniformly for every nonzero $c \in \mathbb{C}^N$,
$$|\mathcal{A}_Q(c; \Phi)| \le \max_{1 \le j \le N} \left[u_j \eta(u_j) + \sum_{p \le N/j} \frac{\log p}{p\log Q}\frac{|\widehat{\Phi}(v_p)|^2}{\eta(u_j + v_p)}\right]. \tag{2.5}$$

To pass from the prime sum in (2.5) to the integral in (1.3) uniformly in $1 \le j \le N$, suppose $\eta(y) = e_m > 0$ on each interval $I_m = [y_m, y_{m+1})$ ($0 \le m \le M-2$) and $I_{M-1} = [y_{M-1}, y_M]$ of a finite partition $0 = y_0 < y_1 < \dots < y_M = \alpha$. For any $j \in \{1, \dots, N\}$, let $u = u_j \in I_i$. The primes $p \le N/j$ satisfy $v_p \in (0, \alpha - u]$ and partition cleanly into sub-ranges where $u + v_p$ falls into bin $I_m$ ($m = i, i+1, \dots, M-1$). On each bin $m$, $\eta(u + v_p) = e_m$ is constant, while $h(v) := |\widehat{\Phi}(v)|^2$ has total variation $V_0^\alpha(h) \le 2\|\widehat{\Phi}\|_\infty V_0^\alpha(\widehat{\Phi}) < \infty$. Writing $M(x) := \sum_{p \le x} \frac{\log p}{p} = \log x + E(x)$ with $|E(x)| \le C_M$ uniformly for all $x \ge 1$ (Mertens' theorem [11, Ch. 2]), discrete summation by parts over the primes $Q^a \le p < Q^b$ ($0 \le a \le b \le \alpha - u$) together with Bertrand's postulate (which bounds every consecutive logarithmic prime gap $v_{r} - v_{r-1}$ and both endpoint gaps by $\frac{\log 3}{\log Q}$) gives $\left|\sum_{a \le v_p < b} \frac{\log p}{p\log Q} h(v_p) - \int_a^b h(v)\,dv\right| \le \frac{2 C_M + \log 3}{\log Q}(\|h\|_\infty + V_a^b(h))$ uniformly in $(a, b)$ (and identically with a closed upper endpoint $v_p \le b$, since a single prime contributes $O((\log Q)^{-1})$). Applying this on each bin $m$ yields
$$\sum_{\substack{p \le N/j \\ u + v_p \in I_m}} \frac{\log p}{p\log Q}\frac{|\widehat{\Phi}(v_p)|^2}{e_m} \le \frac{1}{e_m} \int_{\max(u, y_m)}^{y_{m+1}} |\widehat{\Phi}(y - u)|^2\,dy + O_{\Phi, \eta}\!\left(\frac{1}{\log Q}\right),$$
uniformly in $u \in [0, \alpha]$. Summing over $m = i, \dots, M-1$ yields
$$|\mathcal{A}_Q(c; \Phi)| \le \sup_{u \in [0, \alpha]} \left[u\eta(u) + \int_u^\alpha \frac{|\widehat{\Phi}(y - u)|^2}{\eta(y)}\,dy\right] + O_{\Phi, \eta}\!\left(\frac{1}{\log Q}\right). \tag{2.6}$$
Taking $\limsup_{Q \to \infty}$ and then the infimum over all positive piecewise-constant $\eta$ proves the first inequality in (1.4). The second inequality $B_{\mathrm{CS}}(\Phi; \alpha) \le B_{\mathrm{CS}}(\Phi; 1)$ is immediate because restricting any positive $\eta$ on $[0, 1]$ to $[0, \alpha]$ only shrinks the nonnegative integral $\int_u^\alpha \le \int_u^1$ and the supremum range $[0, \alpha] \subseteq [0, 1]$. $\square$

### 2.2. Proof of Theorem 1(b): Uniform Prime-Power $p \mid j$ Schur Bound

Let $M_{p \mid j}^{(N)}$ be the nonnegative symmetric $N \times N$ matrix with off-diagonal entries $(M_{p \mid j}^{(N)})_{j, jp} = (M_{p \mid j}^{(N)})_{jp, j} = \frac{\log p}{\sqrt{p}\log N}$ whenever $p$ is prime, $p \mid j$, and $jp \le N$. Using (2.1) and $\frac{\log N}{\log Q} = \alpha + O(1/\log Q)$, the $p \mid j$ contribution to $|\mathcal{A}_Q(c; \Phi)|$ is bounded uniformly for all $c \in \mathbb{C}^N$ by
$$\frac{2}{\|x\|_2^2}\sum_{\substack{jp \le N \\ p \mid j}} |x_j|\,|x_{jp}|\frac{\log p}{\sqrt{p}\log Q}\left|\widehat{\Phi}(v_p)\right| \le \|\widehat{\Phi}\|_\infty \frac{\log N}{\log Q} \frac{\langle |x|, M_{p \mid j}^{(N)} |x| \rangle}{\|x\|_2^2} \le \|\widehat{\Phi}\|_\infty \frac{\log N}{\log Q} \left\|M_{p \mid j}^{(N)}\right\|_{\mathrm{op}}.$$

By Schur's test for symmetric nonnegative matrices, $\|M_{p \mid j}^{(N)}\|_{\mathrm{op}} \le \max_{1 \le m \le N} R(m)$, where the $m$-th row sum is
$$R(m) := \sum_{\substack{p \mid m \\ mp \le N}} \frac{\log p}{\sqrt{p}\log N} + \sum_{p^2 \mid m} \frac{\log p}{\sqrt{p}\log N} \le \frac{2}{\log N} \sum_{p \mid m} \frac{\log p}{\sqrt{p}}. \tag{2.7}$$
To bound $\sum_{p \mid m} \frac{\log p}{\sqrt{p}}$ sharply for every $1 \le m \le N$, fix $y := \log N$ (for $N \ge 8$) and split the difference against $\frac{1}{\sqrt{y}}\sum_{p \mid m}\log p \le \frac{\log m}{\sqrt{y}} \le \frac{\log N}{\sqrt{y}}$:
$$\sum_{p \mid m} \frac{\log p}{\sqrt{p}} = \frac{1}{\sqrt{y}}\sum_{p \mid m}\log p + \sum_{p \mid m}\left(\frac{1}{\sqrt{p}} - \frac{1}{\sqrt{y}}\right)\log p \le \frac{\log N}{\sqrt{y}} + \sum_{p \le y}\left(\frac{1}{\sqrt{p}} - \frac{1}{\sqrt{y}}\right)\log p, \tag{2.8}$$
because every prime $p > y$ has $\frac{1}{\sqrt{p}} - \frac{1}{\sqrt{y}} < 0$ while every prime $p \le y$ has $\frac{1}{\sqrt{p}} - \frac{1}{\sqrt{y}} \ge 0$. Writing Chebyshev's function $\vartheta(t) := \sum_{p \le t} \log p = t + o(t)$ (Prime Number Theorem), partial summation gives
$$\sum_{p \le y} \frac{\log p}{\sqrt{p}} = \frac{\vartheta(y)}{\sqrt{y}} + \frac{1}{2}\int_2^y \frac{\vartheta(t)}{t^{3/2}}\,dt = (2 + o(1))\sqrt{y},$$
and $\frac{\log N - \vartheta(\log N)}{\sqrt{\log N}} = o(\sqrt{\log N})$. Substituting into (2.8) and (2.7) gives
$$\left\|M_{p \mid j}^{(N)}\right\|_{\mathrm{op}} \le \frac{2}{\log N}\max_{1 \le m \le N}\sum_{p \mid m}\frac{\log p}{\sqrt{p}} \le \frac{4 + o(1)}{\sqrt{\log N}},$$
and multiplying by $\frac{\log N}{\log Q} = \alpha + O(1/\log Q)$ yields $\|\widehat{\Phi}\|_\infty \frac{4\sqrt{\alpha} + o(1)}{\sqrt{\log Q}}$ uniformly over all nonzero $c \in \mathbb{C}^N$. $\square$

### 2.3. Proof of Theorem 1(c): Self-Contained Boas–Kac Proof and Interval Dual Certification

**Lemma 2.1 (Boas–Kac Inequality [12]).**
*Let $\Phi : \mathbb{R} \to \mathbb{R}$ be even, continuous, and nonnegative ($\Phi(x) \ge 0$ for all $x \in \mathbb{R}$) with $\Phi(x) \ll (1 + |x|)^{-2}$, $\operatorname{supp}(\widehat{\Phi}) \subseteq [-\beta, \beta]$ ($\beta > 0$), and $\widehat{\Phi}(0) = 1$. Then for every $v \in (0, \beta)$,*
$$|\widehat{\Phi}(v)| \le \cos\!\left(\frac{\pi}{\lfloor \beta/v \rfloor + 2}\right). \tag{2.9}$$

*Proof.* Fix $v \in (0, \beta)$ and set $k := \lfloor \beta/v \rfloor \ge 1$, so $(k+1)v > \beta$ and hence $\widehat{\Phi}(m v) = 0$ for every integer $|m| \ge k+1$. Define the $1$-periodic function
$$F(t) := \frac{1}{v}\sum_{n \in \mathbb{Z}} \Phi\!\left(\frac{n + t}{v}\right) \ge 0 \qquad (t \in \mathbb{R}).$$
Since $|\Phi(x)| \ll (1 + |x|)^{-2}$, the series converges uniformly and absolutely to a continuous nonnegative $1$-periodic function whose $m$-th Fourier coefficient is $\int_0^1 F(t) e^{-2\pi i m t}\,dt = \int_{-\infty}^\infty \Phi(x) e^{-2\pi i (mv) x}\,dx = \widehat{\Phi}(mv)$. Because only finitely many coefficients are nonzero, $F$ equals its finite trigonometric polynomial identically:
$$F(t) = \sum_{m = -k}^{k} \widehat{\Phi}(m v) e^{2\pi i m t} \ge 0 \qquad \text{for all } t \in \mathbb{R}. \tag{2.10}$$
Set $M := k + 2 \ge 3$. For each sign $\sigma \in \{+1, -1\}$ and $j \in \{0, 1, \dots, M-1\}$, define the angles and weights
$$\phi_j^{(\sigma)} := \frac{(2j + 1)\pi}{M} + \frac{1 + \sigma}{2}\pi, \qquad w_j := \frac{1}{M}\left(1 + \frac{\sigma \cos(\phi_j^{(\sigma)})}{\cos(\pi/M)}\right).$$
Observe that $\sigma \cos(\phi_j^{(\sigma)}) = -\cos\!\left(\frac{(2j+1)\pi}{M}\right)$. Since $\frac{(2j+1)\pi}{M} \in \left[\frac{\pi}{M}, 2\pi - \frac{\pi}{M}\right]$ for all $0 \le j \le M-1$, we have $\cos\!\left(\frac{(2j+1)\pi}{M}\right) \le \cos\!\left(\frac{\pi}{M}\right)$, and therefore $w_j \ge 0$ for every $j$. Averaging $F(\phi_j^{(\sigma)}/(2\pi)) \ge 0$ against $w_j \ge 0$ yields
$$0 \le \sum_{j=0}^{M-1} w_j F\!\left(\frac{\phi_j^{(\sigma)}}{2\pi}\right) = \sum_{m=-k}^{k} \widehat{\Phi}(mv)\, c_m^{(\sigma)}, \qquad c_m^{(\sigma)} := \frac{1}{M}\sum_{j=0}^{M-1}\left(1 + \frac{\sigma\big(e^{i\phi_j^{(\sigma)}} + e^{-i\phi_j^{(\sigma)}}\big)}{2\cos(\pi/M)}\right) e^{i m \phi_j^{(\sigma)}}.$$
Because $\phi_j^{(\sigma)} = \phi_0^{(\sigma)} + \frac{2\pi j}{M}$, the geometric sum $\frac{1}{M}\sum_{j=0}^{M-1} e^{i r \phi_j^{(\sigma)}}$ vanishes unless $M \mid r$. For $|m| \le k = M - 2$: (i) $M \mid m \iff m = 0$; (ii) $M \mid (m + 1) \iff m = -1$; and (iii) $M \mid (m - 1) \iff m = +1$ (since $|m \pm 1| \le M - 1 < M$). Hence $c_0^{(\sigma)} = 1$, $c_{\pm 1}^{(\sigma)} = \frac{\sigma}{2\cos(\pi/M)}$, and $c_m^{(\sigma)} = 0$ for all $2 \le |m| \le k$. Using evenness $\widehat{\Phi}(-v) = \widehat{\Phi}(v)$ and $\widehat{\Phi}(0) = 1$, we obtain $0 \le 1 + \frac{\sigma}{\cos(\pi/M)}\widehat{\Phi}(v)$ for both $\sigma = \pm 1$, proving (2.9). $\square$

**Interval Certification of $B_{\mathrm{CS}}$ (`certify_shell_cs_pwc_iv`, Evidence Layer II).**
To obtain rigorous upper bounds on $B_{\mathrm{CS}}(\Phi; 1)$, partition $[0, 1]$ into $N_{\mathrm{sub}} = 1500$ uniform bins $I_i = [y_i, y_{i+1}]$ ($y_i = i h$, $h = 1/N_{\mathrm{sub}}$) and fix an explicit rational piecewise-constant multiplier $\eta(y) = e_i \in \mathbb{Q}_{>0}$ on $I_i$ (found numerically via backward quadratic-inequality bisection and rounded to exact rationals with denominator $10^5$, then verified independently without trusting the search). Let $\overline{\phi}_0^2 \ge \sup_{v \in [0, h]} |\widehat{\Phi}(v)|^2$ and $\overline{\phi}_d^2 \ge \sup_{v \in [(d-1)h, \min(1, (d+1)h)]} |\widehat{\Phi}(v)|^2$ ($1 \le d \le N_{\mathrm{sub}}$) be rigorous `mpmath.iv` (`dps = 40`) upper bounds. For every $u \in I_i = [y_i, y_{i+1}]$:
- on the diagonal bin $y \in [u, y_{i+1}]$, we have $y - u \in [0, h]$, so $u e_i + \int_u^{y_{i+1}} \frac{|\widehat{\Phi}(y-u)|^2}{e_i}\,dy \le u e_i + (y_{i+1} - u)\frac{\overline{\phi}_0^2}{e_i}$, which is **linear in $u$** and therefore bounded by the maximum of its two endpoints $u = y_i$ and $u = y_{i+1}$;
- on each off-diagonal bin $y \in I_m$ ($m \ge i + 1$, $d = m - i$), we have $y - u \in [(d-1)h, \min(1, (d+1)h)]$, so $\int_{y_m}^{y_{m+1}} \frac{|\widehat{\Phi}(y-u)|^2}{e_m}\,dy \le h \frac{\overline{\phi}_d^2}{e_m}$.

For the Boas–Kac kernel on $[v_{\mathrm{lo}}, v_{\mathrm{hi}}]$ with $v_{\mathrm{lo}} > 0$, monotonicity of $k \mapsto \cos^2(\pi/(k+2))$ gives the rigorous interval enclosure $|\widehat{\Phi}(v)|^2 \le \cos^2\!\left(\frac{\pi}{\lfloor 1/v_{\mathrm{lo}} \rfloor + 2}\right)$ (and $\le 1$ when $v_{\mathrm{lo}} = 0$). Taking the maximum over all $i = 0, \dots, N_{\mathrm{sub}}-1$ in `mpmath.iv` (`dps = 40`, `verify_paper_xxi.py::test_pillar1_*`) rigorously certifies (1.5) and (1.6). $\square$

---

## 3. Proof of Theorem 2: Unconditional Extremal Weil Spread Beyond $\frac{3}{2}\log q^*$

### 3.1. Classical Selberg–Delange Rayleigh Quotient Limit

We state and prove the general constant-weight Selberg–Delange Rayleigh limit once, as it powers both Theorem 2 ($z = 4$) and Theorem 3 ($z = 2 a \alpha T$).

**Lemma 3.1 (Selberg–Delange Amplifier Limit for Fixed $\lambda \ge 1$).**
*Fix $\alpha \in (0, 1)$, $\beta > 0$ with $\alpha + \beta < 2$, $\lambda \ge 1$ (setting $z := \lambda^2 \ge 1$), a continuous piecewise-$C^1$ real function $f : [0, \alpha] \to \mathbb{R}$ with $\int_0^\alpha u^{z-1} f(u)^2\,du > 0$, and an even admissible $\Phi$ with $\operatorname{supp}(\widehat{\Phi}) \subseteq [-\beta, \beta]$ and $\widehat{\Phi} \in \mathrm{BV}([-\beta, \beta])$. Let $\chi_{\mathrm{s}} : [0, \alpha] \to \{+1, -1\}$ be piecewise constant with finitely many discontinuities (taking $\chi_{\mathrm{s}} \equiv 1$ for constant-$g$ amplifiers), and let $\lambda_{\mathrm{L}}(n) := (-1)^{\Omega(n)}$ denote Liouville's function. Define $m_Q(n) := \mu^2(n) \lambda^{\omega(n)} \prod_{p \mid n} \chi_{\mathrm{s}}(\frac{\log p}{\log Q})$ and*
$$c_+(j) := \frac{m_Q(j)}{\sqrt{j}} f\!\left(\frac{\log j}{\log Q}\right), \qquad c_-(j) := \mu(j) c_+(j) = \lambda_{\mathrm{L}}(j) c_+(j)$$
*for $1 \le j \le N = \lfloor Q^\alpha \rfloor$. Then as $Q \to \infty$,*
$$\mathcal{A}_Q(c_\pm; \Phi) = \pm 2\lambda \frac{\int_0^\alpha \int_0^{\alpha - u} u^{z-1} f(u) f(u + v) \chi_{\mathrm{s}}(v) \widehat{\Phi}(v)\,dv\,du}{\int_0^\alpha u^{z-1} f(u)^2\,du} + O_{\alpha, \beta, \lambda, f, \Phi, \chi_{\mathrm{s}}}\!\left(\frac{1}{\log Q}\right). \tag{3.1}$$

*Proof.* Set $h(n) := \kappa(n) \mu^2(n) z^{\omega(n)}$. Because $\chi_{\mathrm{s}}(v)^2 \equiv 1$ identically, every sign factor cancels in the denominator:
$$\sum_{j=1}^N \kappa(j) c_\pm(j)^2 = \sum_{j \le Q^\alpha} \frac{h(j)}{j} f\!\left(\frac{\log j}{\log Q}\right)^2.$$
The Dirichlet series $D_h(s) := \sum_{n=1}^\infty h(n) n^{-s} = \prod_p \left(1 + \frac{p}{p+1} z p^{-s}\right) = \zeta(s)^z G_h(s)$ factors with $G_h(s) := \prod_p (1 - p^{-s})^z (1 + \frac{p}{p+1} z p^{-s})$ analytic and absolutely convergent on $\operatorname{Re}(s) > \frac{1}{2}$, and $G_h(1) = \prod_p (1 - p^{-1})^z (1 + \frac{z}{p+1}) > 0$. By the Selberg–Delange theorem (Tenenbaum [13, Ch. II.5]; for integer $z = 4$ in Theorem 2, elementary Perron contour integration of $\zeta(s)^4 G_h(s)$),
$$\sum_{n \le x} h(n) = \frac{G_h(1)}{\Gamma(z)} x (\log x)^{z - 1}\left(1 + O_z\!\left(\frac{1}{\log x}\right)\right) \qquad (x \ge 2).$$
Partial summation yields the cumulative logarithmic sum
$$L_h(x) := \sum_{n \le x} \frac{h(n)}{n} = \frac{G_h(1)}{\Gamma(z + 1)} (\log x)^z + O_z\!\left((\log x)^{z - 1}\right) \qquad (x \ge 2). \tag{3.2}$$
Since $z \ge 1$, both terms on $Q^u \le 2$ are $O(1) = O((\log Q)^{z-1})$, while on $Q^u \ge 2$ we have $(\log Q^u)^{z-1} = u^{z-1}(\log Q)^{z-1} \le \alpha^{z-1}(\log Q)^{z-1}$; hence $L_h(Q^u) = \frac{G_h(1)}{\Gamma(z+1)} (\log Q)^z u^z + O_z((\log Q)^{z-1})$ holds uniformly for all $u \in [0, \alpha]$. Abel summation against the continuous piecewise-$C^1$ function $f^2$ on $[0, \alpha]$ gives
$$\sum_{j=1}^N \kappa(j) c_\pm(j)^2 = \frac{G_h(1)}{\Gamma(z)}(\log Q)^z \int_0^\alpha u^{z-1} f(u)^2\,du + O_{z, f}\!\left((\log Q)^{z-1}\right). \tag{3.3}$$

In the numerator of (1.2), squarefreeness $\mu^2(jp)$ vanishes identically whenever $p \mid j$. When $p \nmid j$, we have $\kappa(jp) = \frac{p}{p+1}\kappa(j)$ and $c_\pm(j) c_\pm(jp) = \pm \lambda \frac{\mu^2(j) z^{\omega(j)}}{j\sqrt{p}} \chi_{\mathrm{s}}(v_p) f(u_j) f(u_j + v_p)$. Replacing $\frac{p}{p+1}$ by $1$ alters the sum by $O(\sum_p \frac{\log p}{p(p+1)\log Q} L_h(N)) = O((\log Q)^{z-1})$. Likewise, adding back the missing $p \mid j$ summands for each fixed prime $p$ introduces at most
$$\sum_{p \le N} \frac{\log p}{p\log Q} \sum_{\substack{j \le N/p \\ p \mid j}} \frac{h(j)}{j} \ll \sum_{p \le N} \frac{\log p}{p\log Q} \cdot \frac{z}{p} L_h(N) \ll_z (\log Q)^{z - 1}.$$
For each remaining prime $p \le Q^\alpha$ ($v_p = \frac{\log p}{\log Q}$), Abel summation in $j \le Q^{\alpha - v_p}$ using (3.2) yields
$$\sum_{j \le Q^{\alpha - v_p}} \frac{h(j)}{j} f\!\left(\frac{\log j}{\log Q}\right) f\!\left(\frac{\log j}{\log Q} + v_p\right) = \frac{G_h(1)}{\Gamma(z)}(\log Q)^z \int_0^{\alpha - v_p} u^{z-1} f(u) f(u + v_p)\,du + O_{z, f}\!\left((\log Q)^{z-1}\right).$$
Since $v \mapsto \chi_{\mathrm{s}}(v)\widehat{\Phi}(v)$ has bounded variation on $[0, \alpha]$ and $v \mapsto \int_0^{\alpha - v} u^{z-1} f(u) f(u+v)\,du$ is $C^1$ on $[0, \alpha]$, Stieltjes integration against Mertens' estimate $\sum_{p \le Q^v}\frac{\log p}{p\log Q} = v + O((\log Q)^{-1})$ and Fubini's theorem produce
$$2\sum_{jp \le N} \kappa(jp) c_\pm(j) c_\pm(jp) \frac{\log p}{\sqrt{p}\log Q}\widehat{\Phi}(v_p) = \pm 2\lambda \frac{G_h(1)}{\Gamma(z)}(\log Q)^z \int_0^\alpha \int_0^{\alpha - u} u^{z-1} f(u) f(u + v) \chi_{\mathrm{s}}(v)\widehat{\Phi}(v)\,dv\,du + O\!\left((\log Q)^{z-1}\right).$$
Dividing by (3.3) cancels $\frac{G_h(1)}{\Gamma(z)}(\log Q)^z$ identically and proves (3.1). $\square$

### 3.2. Completion of the Proof of Theorem 2

Let $g(t) := 1 - \frac{157}{250}(2t)^2 = 1 - \frac{314}{125}t^2$ on $[-\frac{1}{2}, \frac{1}{2}]$. Its normalized autocorrelation $\widehat{\Phi}_{\mathrm{quad}}(v) := \|g\|_2^{-2}\int_{-1/2}^{1/2 - |v|} g(t) g(t + |v|)\,dt$ ($|v| \le 1$) vanishes outside $[-1, 1]$, satisfies $\widehat{\Phi}_{\mathrm{quad}}(0) = 1$ and $\widehat{\Phi}_{\mathrm{quad}}(\pm 1) = 0$, and is continuous on $\mathbb{R}$, piecewise polynomial (smooth on $(-1, 0)$ and $(0, 1)$, with a derivative jump at $v = 0$ and $v = \pm 1$ since $g(\pm \frac{1}{2}) = \frac{93}{250} \neq 0$), hence of bounded variation on $[-1, 1]$. Its inverse Fourier transform $\Phi_{\mathrm{quad}}(x) = \|g\|_2^{-2}\left|\int_{-1/2}^{1/2} g(t) e^{-2\pi i x t}\,dt\right|^2 \ge 0$ is even, real-valued, and satisfies $\Phi_{\mathrm{quad}}(x) \ll (1 + |x|)^{-2}$ by one integration by parts. Note that $\widetilde{W}_{\chi^*}(\Phi_{\mathrm{quad}}; Q)$ is unconditionally real-valued directly from the prime side of Weil's explicit formula.

Set $\alpha = \frac{999}{1000}$, $\beta = 1$ (so $\alpha + \beta = 1.999 < 2$), $\lambda = 2$, $z = 4$, $\chi_{\mathrm{s}} \equiv 1$, and $f(u) = 1 - \frac{121}{1000}u - \frac{1517}{1000}u^2 + \frac{806}{1000}u^3$. Because $\widehat{\Phi}_{\mathrm{quad}}$, $f$, and $u^{z-1} = u^3$ are all explicit rational polynomials, exact `fractions.Fraction` polynomial integration (`verify_paper_xxi.py::test_pillar2_exact_fraction_spread_beyond_3_halves`, Evidence Layer II) evaluates the Rayleigh quotient in (3.1) to the exact rational number $\mathcal{A}_{\mathrm{P2}}$ in (1.7), verifying $\mathcal{A}_{\mathrm{P2}} > \frac{3}{4}$ with $1 + \mathcal{A}_{\mathrm{P2}} > 1.77398 > \frac{7}{4}$, $1 - \mathcal{A}_{\mathrm{P2}} < 0.22602 < \frac{1}{4}$, and $2\mathcal{A}_{\mathrm{P2}} > 1.54796 > \frac{3}{2}$. Combining (1.1) and Lemma 3.1, using nonnegativity of the family weights $\psi_{\mathrm{mod}}(q/Q)|D_{c_\pm}(\chi)|^2 \ge 0$ together with the uniform conductor localization $\frac{\log Q}{\log q^*} = 1 + O(\frac{\log\log Q}{\log Q})$ on $q^* \in (Q_0, Q]$, establishes (1.8)–(1.9) unconditionally for all sufficiently large $Q$. $\square$

---

## 4. Proof of Theorem 3: Unbounded $\pm\Omega(\sqrt{T/\pi})$ Zero Fluctuations and Exact Shell–CS Scaling

Throughout Sections 4 and 5 we assume GRH for Dirichlet $L$-functions. Given $T > 0$ and $\beta > 0$, set $A := \frac{\beta T}{2\pi}$ (so $2\pi A = \beta T$) and define the rescaled Vaaler extremal minorant and majorant of $\mathbf{1}_{[-T/(2\pi), T/(2\pi)]}$ [3, 4] by $\Phi_{\min, \beta}^{\mathrm{V}}(x) := m_A(\beta x)$ and $\Phi_{\max, \beta}^{\mathrm{V}}(x) := M_A(\beta x)$. Both satisfy $\Phi_{\min, \beta}^{\mathrm{V}}(x) \le \mathbf{1}_{[-T/(2\pi), T/(2\pi)]}(x) \le \Phi_{\max, \beta}^{\mathrm{V}}(x)$ for all $x \in \mathbb{R}$, decay as $O_{T, \beta}((1 + |x|)^{-2})$, and have continuous bounded-variation Fourier transforms supported on $[-\beta, \beta]$ given for $v \in (0, \beta]$ (extended evenly to $[-\beta, \beta]$) by
$$\widehat{\Phi}_{\pm, \beta}^{\mathrm{V}}(v) = \frac{\sin(T v)}{\pi v}\, j\!\left(\frac{v}{\beta}\right) \pm \frac{1}{\beta}\left(1 - \frac{v}{\beta}\right)\cos(T v), \qquad \widehat{\Phi}_{\pm, \beta}^{\mathrm{V}}(0) = \frac{T}{\pi} \pm \frac{1}{\beta}, \tag{4.1}$$
where $j(s) := (1 - s)\pi s\cot(\pi s) + s \in [0, 1]$ is smooth on $[0, 1]$ with $j(0) = 1$, $j'(0) = 0$, $j(1) = 0$, and $0 \le 1 - j(s) \ll s^2$ on $[0, 1]$. (In particular, for $z = 1$ smooth amplifiers $f \in C^1([0, 1])$ on $[0, \alpha]$, the leading integral $2\int_0^1 \frac{\sin(\alpha T w)}{\pi w} R_f(w)\,dw / \|f\|_2^2 = \|f\|_2^{-2}\int_{-\alpha T/(2\pi)}^{\alpha T/(2\pi)} |\widehat{f}(\xi)|^2\,d\xi$ has Plancherel cutoff $\frac{\alpha T}{2\pi}$ and is rigidly bounded by $1$, creating the $\pm\frac{1}{2}$ ceiling of [2].)

### 4.1. Proof of Theorem 3(a): Exact Two-Sided Shell–CS Asymptotic

Fix $\alpha \in (0, 1)$ and $\beta \in [\alpha, 2 - \alpha)$. Write $\widehat{\Phi}_{\pm, \beta}^{\mathrm{V}}(v) = \frac{\sin(Tv)}{\pi v} + E_\pm(v)$ for $v \in (0, \alpha]$, where
$$|E_\pm(v)| = \left|\frac{\sin(Tv)}{\pi v}\left(j\!\left(\frac{v}{\beta}\right) - 1\right) \pm \frac{1}{\beta}\left(1 - \frac{v}{\beta}\right)\cos(Tv)\right| \ll_\beta 1 \qquad (0 < v \le \alpha).$$
For any $t \in (0, \alpha]$, using $\int_0^\infty \left(\frac{\sin w}{w}\right)^2 dw = \frac{\pi}{2}$ and $\int_t^\infty \left(\frac{\sin(Tv)}{\pi v}\right)^2 dv \le \int_t^\infty \frac{dv}{\pi^2 v^2} = \frac{1}{\pi^2 t}$, together with $\int_0^t \left|\frac{\sin(Tv)}{\pi v}\right| dv \ll \log(Tt + 2)$, we obtain uniformly for $t \in (0, \alpha]$:
$$\int_0^t \left|\widehat{\Phi}_{\pm, \beta}^{\mathrm{V}}(v)\right|^2 dv = \frac{T}{2\pi} + O\!\left(\frac{1}{t}\right) + O_\beta\!\left(\log(Tt + 2)\right). \tag{4.2}$$

**Upper bound.** Choosing the constant multiplier $\eta(u) \equiv \eta_0 := \sqrt{I(\alpha)/\alpha}$ on $[0, \alpha]$, where $I(\alpha) := \int_0^\alpha |\widehat{\Phi}_{\pm, \beta}^{\mathrm{V}}(v)|^2\,dv = \frac{T}{2\pi} + O_{\alpha, \beta}(\log T)$ by (4.2), gives for every $u \in [0, \alpha]$:
$$u\eta_0 + \frac{1}{\eta_0}\int_0^{\alpha - u} |\widehat{\Phi}_{\pm, \beta}^{\mathrm{V}}(v)|^2\,dv \le \alpha \eta_0 + \frac{I(\alpha)}{\eta_0} = 2\sqrt{\alpha I(\alpha)} = \sqrt{2\alpha}\sqrt{\frac{T}{\pi}} + O_{\alpha, \beta}\!\left(\frac{\log T}{\sqrt{T}}\right).$$

**Matching lower bound.** Let $\eta : [0, \alpha] \to (0, \infty)$ be any positive piecewise-constant function and set $B := \sup_{u \in [0, \alpha]} \left[u\eta(u) + \int_u^\alpha \frac{|\widehat{\Phi}_{\pm, \beta}^{\mathrm{V}}(y - u)|^2}{\eta(y)}\,dy\right]$. For any measurable $w : [0, \alpha] \to [0, \infty)$ with $\int_0^\alpha w(u)^2\,du = 1$, multiplying the defining inequality by $w(u)^2$, integrating over $u \in [0, \alpha]$, applying Tonelli's theorem, and applying pointwise AM–GM $a\eta(y) + b/\eta(y) \ge 2\sqrt{ab}$ at each $y \in (0, \alpha)$ yields the minimax dual lower bound
$$B \ge \int_0^\alpha \left[y\eta(y) w(y)^2 + \frac{1}{\eta(y)}\int_0^y |\widehat{\Phi}_{\pm, \beta}^{\mathrm{V}}(y - u)|^2 w(u)^2\,du\right] dy \ge 2\int_0^\alpha w(y)\sqrt{y\int_0^y |\widehat{\Phi}_{\pm, \beta}^{\mathrm{V}}(y - u)|^2 w(u)^2\,du}\;dy. \tag{4.3}$$
For $T \ge (2/\alpha)^3$, set $\delta := T^{-1/3} < \alpha/2$, $\delta_1 := T^{-2/3} = \delta^2$, and substitute the flat indicator $w(u) := \delta^{-1/2}\mathbf{1}_{[\alpha - \delta, \alpha]}(u)$ into (4.3). Setting $t = y - (\alpha - \delta) \in [0, \delta]$, using $y \ge \alpha - \delta$, restricting to $t \in [\delta_1, \delta]$, and applying (4.2) gives
$$B \ge \frac{2\sqrt{\alpha - \delta}}{\delta} \int_{\delta_1}^{\delta} \sqrt{\int_0^t |\widehat{\Phi}_{\pm, \beta}^{\mathrm{V}}(v)|^2\,dv}\;dt \ge 2\sqrt{\alpha - \delta}\left(1 - \frac{\delta_1}{\delta}\right)\sqrt{\frac{T}{2\pi} - O_\beta\!\left(\delta_1^{-1} + \log T\right)}.$$
Since $\delta = \delta_1/\delta = T^{-1/3}$ and $\delta_1^{-1}/T = T^{-1/3}$, this simplifies to $B \ge \left(\sqrt{2\alpha} - O_{\alpha, \beta}(T^{-1/3})\right)\sqrt{T/\pi}$. Taking the infimum over $\eta$ proves (1.10). $\square$

### 4.2. Proof of Theorem 3(b): Large-$z$ Selberg–Delange Fluctuations and Closed-Form Certification

Fix $\alpha \in (0, 1)$, $\beta = 1$, and a parameter $a > 0$. For large $T > \max(16/\alpha^2, 1/(a\alpha))$, set
$$z := 2 a \alpha T > 2, \qquad \lambda := \sqrt{z} = \sqrt{2 a \alpha T}, \qquad w_h := T^{-1/2} < \frac{\alpha}{4}, \qquad u_0 := \alpha - w_h,$$
and define the continuous piecewise-$C^1$ amplifier profile supported on $[u_0, \alpha]$:
$$f(u) := \begin{cases} u^{-(z - 1)/2} h(u) & \text{if } u \in [u_0, \alpha], \\ 0 & \text{if } u \in [0, u_0), \end{cases} \qquad h(u) := \begin{cases} \sin\!\left(\pi \frac{u - u_0}{w_h}\right) & \text{if } u \in [u_0, \alpha], \\ 0 & \text{if } u \in [0, u_0). \end{cases} \tag{4.4}$$
(Because $h(u_0) = 0$ and $u \ge u_0 > \frac{3}{4}\alpha > 0$ on $[u_0, \alpha]$, $f$ is continuous and piecewise $C^1$ on $[0, \alpha]$, so Lemma 3.1 applies directly.) Define the phase-matching sign function $\chi_{\mathrm{pm}}(v) := \operatorname{sgn}(\sin(Tv))$ ($\chi_{\mathrm{pm}}(v) = +1$ if $\sin(Tv) \ge 0$, $-1$ otherwise), which has at most $\lfloor \alpha T/\pi \rfloor + 1$ jump discontinuities on $[0, \alpha]$. For fixed $T$, applying Theorem 1 of [2] together with Lemma 3.1 to $c_-$ (paired with $\Phi_{\min, 1}^{\mathrm{V}}$) and $c_+$ (paired with $\Phi_{\max, 1}^{\mathrm{V}}$) yields, as $Q \to \infty$,
$$\frac{\mathcal{W}_Q^{\mathrm{high}}(c_-; \Phi_{\min, 1}^{\mathrm{V}}; Q_0)}{\mathcal{N}_Q^{\mathrm{high}}(c_-; Q_0)} = \frac{T}{\pi} - 1 + \mathcal{R}_-(T; a, \alpha) + o_T(1), \qquad \frac{\mathcal{W}_Q^{\mathrm{high}}(c_+; \Phi_{\max, 1}^{\mathrm{V}}; Q_0)}{\mathcal{N}_Q^{\mathrm{high}}(c_+; Q_0)} = \frac{T}{\pi} + 1 - \mathcal{R}_+(T; a, \alpha) + o_T(1),$$
where $\|h\|_2^2 = \frac{1}{2}w_h$ and
$$\mathcal{R}_\pm(T; a, \alpha) := \frac{2\lambda}{\|h\|_2^2} \int_0^{w_h} \chi_{\mathrm{s}}(v)\widehat{\Phi}_{\pm, 1}^{\mathrm{V}}(v) \left(\int_{u_0}^{\alpha - v} \left(1 + \frac{v}{u}\right)^{-(z - 1)/2} h(u) h(u + v)\,du\right) dv, \tag{4.5}$$
with $\chi_{\mathrm{s}} = \chi_{\mathrm{pm}}$ for the phase-matched construction and $\chi_{\mathrm{s}} \equiv 1$ for the constant-$g$ construction.

Substitute $v = w/T$ ($w \in [0, T w_h] = [0, \sqrt{T}]$) into (4.5). For every $u \in [u_0, \alpha]$ and $v \in [0, w_h]$ (so $v/u \le w_h/u_0 < \frac{1}{2}$):
- On the tail $w \in [T^{1/4}, \sqrt{T}]$, $\log(1 + \frac{v}{u}) \ge \frac{v}{2\alpha}$, so $(1 + \frac{v}{u})^{-(z-1)/2} \le \exp(-\frac{a}{2} w + O(w/T))$, contributing $O_{a, \alpha}(e^{-a T^{1/4}/3})$ to (4.5).
- On the main range $w \in [0, T^{1/4}]$, we have $\frac{z - 1}{2}\log(1 + \frac{v}{u}) = a w + O_{a, \alpha}(w T^{-1/2} + w^2 T^{-1})$, hence $(1 + \frac{v}{u})^{-(z-1)/2} = e^{-aw}(1 + O_{a, \alpha}(w T^{-1/2} + w^2 T^{-1}))$. Meanwhile, $\frac{1}{\|h\|_2^2}\int_{u_0}^{\alpha - w/T} h(u) h(u + w/T)\,du = 1 + O(w T^{-1/2})$, and by (4.1),
  $$\widehat{\Phi}_{\pm, 1}^{\mathrm{V}}\!\left(\frac{w}{T}\right)\frac{dw}{T} = \frac{\sin w}{\pi w}\left(1 + O\!\left(\frac{w^2}{T^2}\right)\right) dw + O\!\left(\frac{1}{T}\right) dw.$$
Using $\frac{2\lambda}{\pi} = \frac{2\sqrt{2}}{\sqrt{\pi}}\sqrt{a}\sqrt{\alpha}\sqrt{\frac{T}{\pi}}$, integrating over $w \in [0, \infty)$ yields
$$\mathcal{R}_\pm(T; a, \alpha) = \frac{2\sqrt{2}}{\sqrt{\pi}}\sqrt{a}\, I_{\mathrm{s}}(a)\sqrt{\alpha}\sqrt{\frac{T}{\pi}} + O_{a, \alpha}(1), \qquad I_{\mathrm{s}}(a) := \begin{cases} \int_0^\infty e^{-aw}\frac{\sin w}{w}\,dw & (\chi_{\mathrm{s}} \equiv 1), \\ \int_0^\infty e^{-aw}\frac{|\sin w|}{w}\,dw & (\chi_{\mathrm{s}} = \chi_{\mathrm{pm}}). \end{cases} \tag{4.6}$$

**Exact closed-form evaluation and interval certification of $I_{\mathrm{s}}(a)$.**
Differentiating $I_1(a) := \int_0^\infty e^{-aw}\frac{\sin w}{w}\,dw$ for $a > 0$ gives $-I_1'(a) = \int_0^\infty e^{-aw}\sin w\,dw = (a^2 + 1)^{-1}$, whence $I_1(a) = \arctan(1/a)$. Similarly, for $I_{\mathrm{pm}}(a) := \int_0^\infty e^{-aw}\frac{|\sin w|}{w}\,dw$:
$$-I_{\mathrm{pm}}'(a) = \sum_{k=0}^\infty \int_{k\pi}^{(k+1)\pi} e^{-aw}\sin(w - k\pi)\,dw = \frac{1}{1 - e^{-\pi a}} \cdot \frac{1 + e^{-\pi a}}{a^2 + 1} = \left(1 + \frac{2}{e^{\pi a} - 1}\right)\frac{1}{a^2 + 1}.$$
Since $\lim_{a \to \infty} I_{\mathrm{pm}}(a) = 0$, integrating from $a$ to $\infty$ yields the exact identity
$$I_{\mathrm{pm}}(a) = \arctan\!\left(\frac{1}{a}\right) + \int_a^\infty \frac{2}{(e^{\pi s} - 1)(s^2 + 1)}\,ds \qquad (a > 0). \tag{4.7}$$

To certify $C_{\mathrm{SD}}(a_0)$ at $a_0 = \frac{718522}{1000000}$ and $C_{\mathrm{SD}}^{\mathrm{pm}}(a_1)$ at $a_1 = \frac{481421}{1000000}$ in `mpmath.iv` (`dps = 60`, `verify_paper_xxi.py::test_pillar3_asymptotic_constants_and_vaaler_iv`, Evidence Layer II):
- $C_{\mathrm{SD}}(a_0) = \frac{2\sqrt{2}}{\sqrt{\pi}}\sqrt{a_0}\arctan(1/a_0)$ evaluates directly in interval arithmetic to $(1.281984, 1.281985)$ (with lower bound $\ge 1.281984194$, $90.65\%$ of $\sqrt{2}$).
- For (4.7) at $a_1$, split the integral at $S_{\max} = 14$. On $[a_1, 14]$, apply $N_{\mathrm{pan}} = 1000$-panel composite midpoint quadrature with exact interval second-derivative remainder $\frac{h^3}{24} g''([s_{\mathrm{lo}}, s_{\mathrm{hi}}])$ for $g(s) = 2(e^{\pi s} - 1)^{-1}(s^2 + 1)^{-1}$. On $[14, \infty)$, $s^2 + 1 \ge 197$ and $(e^{\pi s} - 1)^{-1} \le e^{-\pi s}/(1 - e^{-14\pi})$ give the exact analytic tail bound
  $$0 < \int_{14}^\infty \frac{2}{(e^{\pi s} - 1)(s^2 + 1)}\,ds \le \frac{2}{197\pi(e^{14\pi} - 1)}.$$
  This certifies $C_{\mathrm{SD}}^{\mathrm{pm}}(a_1) \in (1.35476, 1.35479)$ (lower bound $\ge 1.354770086$, $95.80\%$ of $\sqrt{2}$).

**Transfer from $Q$ to $q^*$.** Under GRH, for the lower bound (1.11), $q^* \le Q \implies N_{\chi^*}(T/\log q^*) \ge N_{\chi^*}(T/\log Q) \ge W_{\chi^*}(\Phi_{\min, 1}^{\mathrm{V}}; Q)$ directly. For the upper bound (1.12), for any fixed $T' > T$, $q^* \in (Q/(\log Q)^8, Q]$ satisfies $\frac{T}{\log q^*} \le \frac{T'}{\log Q}$ for all sufficiently large $Q$, whence $N_{\chi^*}(T/\log q^*) \le N_{\chi^*}(T'/\log Q) \le W_{\chi^*}(\Phi_{\max, 1}^{\mathrm{V}, (T')}; Q)$; letting $T' \to T^+$ preserves the $\limsup_{Q \to \infty}$ bound by continuity of (4.5) in $T'$. Choosing $\alpha \in (0, 1)$ sufficiently close to $1$ so that $(1 - \sqrt{\alpha}) C_{\mathrm{SD}}^{\mathrm{pm}} < \varepsilon/2$ and $T \ge T_0(\varepsilon)$ sufficiently large proves (1.11)–(1.12). $\square$

*Finite-$T$ Corroboration (Evidence Layer III).* Evaluating (4.5) directly on the exact Vaaler kernels (4.1) at $\alpha = 0.999, \beta = 1$ using Gauss–Legendre quadrature (`compute_pillar3_finite_T_table()` across $T/\pi \in \{10, 40, 200, 1000\}$) confirms that already at $T/\pi = 40$, the constant-$g$ amplifier exceeds $+6.19$ (excess) and $-6.40$ (deficit), while the phase-matched amplifier exceeds $+6.62$ (excess) and $-6.83$ (deficit)—surpassing Paper XX's $\pm 0.50$ Plancherel ceiling by more than a factor of $13$.

---

## 5. Proof of Theorem 4: Simultaneous $0$-vs.-$\ge 3$ Central Zero Clustering in One Box

### 5.1. Prime-Scale-Weighted Multiplicative Amplifiers and Elementary Renewal–Gronwall Proof

Fix $\alpha \in (0, 1)$, $d_0 \in (0, \alpha/2)$, a real polynomial $g_{\mathrm{poly}}(s) = g_0 + \sum_{k=1}^4 g_k s^k$ with $g_0 > 0$ and $z_0 := g_0^2 > 1$, and a real polynomial $f$ on $[0, \alpha]$. Define the continuous piecewise-polynomial prime-scale weight $g : [0, \alpha] \to \mathbb{R}$ and its square $G(v) := g(v)^2 \ge 0$ by
$$g(v) := \begin{cases} g_0 & \text{if } 0 \le v \le d_0, \\ g_{\mathrm{poly}}\!\left(\frac{v - d_0}{\alpha - d_0}\right) & \text{if } d_0 < v \le \alpha, \end{cases} \qquad G(v) := g(v)^2, \qquad Z_{\max} := \max_{v \in [0, \alpha]} G(v). \tag{5.1}$$
Define the squarefree prime-scale multiplicative function $m_Q(n) := \mu^2(n)\prod_{p \mid n} g(\frac{\log p}{\log Q})$ and the two amplifier vectors ($1 \le j \le N = \lfloor Q^\alpha \rfloor$)
$$c_+(j) := \frac{m_Q(j)}{\sqrt{j}} f\!\left(\frac{\log j}{\log Q}\right), \qquad c_-(j) := \mu(j) c_+(j) = \lambda_{\mathrm{L}}(j) c_+(j). \tag{5.2}$$

**Proposition 5.1 (Elementary Renewal–Gronwall Volterra Limit for Prime-Scale Amplifiers).**
*Let $\widetilde{\psi}_{\mathrm{true}} \in C([0, \alpha])$ be the unique continuous solution of the Volterra integral equation*
$$\widetilde{\psi}_{\mathrm{true}}(u) = 1 \quad (u \in [0, d_0]), \qquad u^{z_0}\widetilde{\psi}_{\mathrm{true}}(u) = \int_0^u G(u - y) y^{z_0 - 1}\widetilde{\psi}_{\mathrm{true}}(y)\,dy \quad (u \in [d_0, \alpha]). \tag{5.3}$$
*Suppose $\int_0^\alpha u^{z_0 - 1}\widetilde{\psi}_{\mathrm{true}}(u) f(u)^2\,du > 0$, and let $\Phi$ be an even admissible test function with $\operatorname{supp}(\widehat{\Phi}) \subseteq [-\beta, \beta]$, $\alpha + \beta < 2$, and $\widehat{\Phi} \in \mathrm{BV}([-\beta, \beta])$. Then as $Q \to \infty$,*
$$\mathcal{A}_Q(c_\pm; \Phi) = \pm 2 \frac{\int_0^\alpha u^{z_0 - 1}\widetilde{\psi}_{\mathrm{true}}(u) f(u) J(u)\,du}{\int_0^\alpha u^{z_0 - 1}\widetilde{\psi}_{\mathrm{true}}(u) f(u)^2\,du} + O_{g, f, \Phi, \alpha, d_0}\!\left(\frac{1}{\log Q}\right), \tag{5.4}$$
*where $J(u) := \int_0^{\alpha - u} f(u + v) g(v) \widehat{\Phi}(v)\,dv$.*

*Proof.* Set $h_Q(n) := \kappa(n) \mu^2(n)\prod_{p \mid n} G(\frac{\log p}{\log Q})$, $C_0 := \frac{G_{z_0}(1)}{\Gamma(z_0 + 1)} > 0$ (where $G_{z_0}(1) := \prod_p (1 - p^{-1})^{z_0}(1 + \frac{z_0}{p+1})$), and define the normalized cumulative logarithmic distribution
$$F_Q(u) := \frac{1}{C_0 (\log Q)^{z_0}} \sum_{n \le Q^u} \frac{h_Q(n)}{n} \qquad (u \in [0, \alpha]).$$
We establish $\sup_{u \in [0, \alpha]} |F_Q(u) - F(u)| = O((\log Q)^{-1})$, where $F(u) := \int_0^u z_0 y^{z_0 - 1}\widetilde{\psi}_{\mathrm{true}}(y)\,dy$, in four elementary steps.

1. **Base interval $[0, d_0]$.** For every $n \le Q^{d_0}$, every prime $p \mid n$ satisfies $\frac{\log p}{\log Q} \le d_0$, so $G(\frac{\log p}{\log Q}) \equiv z_0$ and $h_Q(n) = \kappa(n)\mu^2(n) z_0^{\omega(n)}$ identically. By classical Selberg–Delange (3.2) (with $z_0 > 1$), there exists $C_1 > 0$ such that
   $$|F_Q(u) - u^{z_0}| \le \frac{C_1}{\log Q} \qquad \text{uniformly for all } u \in [0, d_0]. \tag{5.5}$$
2. **A priori $O(1)$ uniform bound on $F_Q(\alpha)$ via finite-step induction.** For every squarefree $n \ge 1$, $\log n = \sum_{mp = n, \, p \nmid m} \log p$. Multiplying by $h_Q(n)/(n C_0 (\log Q)^{z_0 + 1})$ and summing over $n \le Q^u$ yields the exact discrete renewal identity
   $$\int_0^u t\,dF_Q(t) = \sum_{p \le Q^u} \frac{p}{p+1} G(v_p) \frac{\log p}{p\log Q}\left(F_Q(u - v_p) - \frac{1}{C_0(\log Q)^{z_0}}\sum_{\substack{m \le Q^u/p \\ p \mid m}} \frac{h_Q(m)}{m}\right). \tag{5.6}$$
   Set $\delta := \min\!\left(\frac{d_0}{4}, \frac{d_0}{4 z_0}\right) > 0$. For any $u \in [d_0, \alpha]$, monotonicity of $F_Q$ gives $\int_0^u t\,dF_Q(t) \ge (u - \delta)(F_Q(u) - F_Q(u - \delta))$ on the left-hand side of (5.6). On the right-hand side, dropping the nonpositive $p \mid m$ subtraction, using $\frac{p}{p+1} \le 1$, splitting primes at $p \le Q^\delta$ (where $G(v_p) = z_0$) vs. $Q^\delta < p \le Q^u$ (where $u - v_p \le u - \delta$), and applying Mertens' bound $\sum_{p \le Q^t}\frac{\log p}{p\log Q} \le t + C_M/\log Q$ gives
   $$(u - \delta)(F_Q(u) - F_Q(u - \delta)) \le z_0\!\left(\delta + \frac{C_M}{\log Q}\right) F_Q(u) + Z_{\max}\!\left(\alpha + \frac{C_M}{\log Q}\right) F_Q(u - \delta).$$
   Since $u - \delta - z_0(\delta + C_M/\log Q) \ge \frac{d_0}{2} - \frac{z_0 C_M}{\log Q} \ge \frac{d_0}{3}$ for all sufficiently large $Q$, we obtain $F_Q(u) \le \frac{3}{d_0}(\alpha + Z_{\max}(\alpha + 1)) F_Q(u - \delta)$ for every $u \in [d_0, \alpha]$. Iterating at most $\lceil \alpha/\delta \rceil = O_{d_0, z_0, \alpha}(1)$ times from the base bound $F_Q(d_0) = O(1)$ proves $\sup_{u \in [0, \alpha]} F_Q(u) = O_{g, d_0, \alpha}(1)$.
3. **Jump-free passage to the integral Volterra equation.** Using $F_Q(\alpha) = O(1)$, replacing $\frac{p}{p+1}$ by $1$ in (5.6) incurs error $\le \frac{Z_{\max} F_Q(\alpha)}{\log Q}\sum_p \frac{\log p}{p(p+1)} = O((\log Q)^{-1})$. Likewise, for the $p \mid m$ subtraction in (5.6), writing each squarefree $m = pk$ ($p \nmid k$, $k \le Q^u/p^2$) gives $h_Q(pk) = \frac{p}{p+1} G(v_p) h_Q(k) \le Z_{\max} h_Q(k)$, so the inner sum is $\le \frac{Z_{\max}}{p} F_Q(\alpha)$ and the total $p \mid m$ contribution is $\le \frac{Z_{\max}^2 F_Q(\alpha)}{\log Q}\sum_p \frac{\log p}{p^2} = O((\log Q)^{-1})$. On the remaining sum, **swap the order of summation before applying Mertens' estimate**:
   $$\sum_{p \le Q^u} G(v_p)\frac{\log p}{p\log Q} F_Q(u - v_p) = \frac{1}{C_0(\log Q)^{z_0}} \sum_{m \le Q^u} \frac{h_Q(m)}{m}\left(\sum_{p \le Q^{u - v_m}} G(v_p)\frac{\log p}{p\log Q}\right).$$
   Because $G$ is **continuous** and piecewise polynomial on $[0, \alpha]$ (no jump discontinuities!), Stieltjes integration against Mertens' theorem gives $\sum_{p \le Q^t} G(v_p)\frac{\log p}{p\log Q} = \int_0^t G(v)\,dv + O_G((\log Q)^{-1})$ uniformly for all $t \in [0, \alpha]$. Substituting back and integrating by parts against $dF_Q(t)$ (since $t \mapsto \int_0^{u-t} G(v)\,dv$ is $C^1$ and vanishes at $t = u$) gives
   $$u F_Q(u) - \int_0^u F_Q(t)\,dt = \int_0^u G(u - t) F_Q(t)\,dt + E_Q(u), \qquad \sup_{u \in [0, \alpha]} |E_Q(u)| \ll_{g, d_0, \alpha} \frac{1}{\log Q}. \tag{5.7}$$
4. **Gronwall convergence on $[d_0, \alpha]$ and Rayleigh quotient limit.** Existence and uniqueness of $\widetilde{\psi}_{\mathrm{true}} \in C([0, \alpha])$ solving (5.3) follow by Banach contraction on consecutive subintervals $[u_k, u_k + \delta]$ of length $\delta \in (0, d_0]$ (starting from $u_0 = d_0$): since $0 \le u - y \le \delta \le d_0$ for $y \in [u_k, u]$, we have $G(u - y) \equiv z_0$ on $[u_k, u]$, giving sup-norm contraction constant $\sup_{u \in [u_k, u_k + \delta]} u^{-z_0}\int_{u_k}^u z_0 y^{z_0-1}\,dy = 1 - (u_k/(u_k + \delta))^{z_0} < 1$. Next, set $H(u) := u F(u) - \int_0^u F(t)\,dt - \int_0^u G(v) F(u - v)\,dv$. Since $z_0 > 1$ and $F(0) = 0$, $F \in C^1([0, \alpha])$ with $F'(y) = z_0 y^{z_0 - 1}\widetilde{\psi}_{\mathrm{true}}(y)$, so $H(0) = 0$ and $H'(u) = u F'(u) - \int_0^u G(u - y) F'(y)\,dy = 0$ on $[0, \alpha]$ by (5.3); hence $u F(u) - \int_0^u F(t)\,dt = \int_0^u G(u - t) F(t)\,dt$ identically with $F(u) = u^{z_0}$ on $[0, d_0]$. Setting $\Delta_Q(u) := F_Q(u) - F(u)$ and subtracting from (5.7) yields, for every $u \in [d_0, \alpha]$ (dividing by $u \ge d_0 > 0$!),
   $$|\Delta_Q(u)| \le \frac{|E_Q(u)|}{d_0} + \frac{1 + Z_{\max}}{d_0}\int_0^{d_0} |\Delta_Q(t)|\,dt + \frac{1 + Z_{\max}}{d_0}\int_{d_0}^u |\Delta_Q(t)|\,dt.$$
   Applying Gronwall's inequality on $[d_0, \alpha]$ together with (5.5) proves $\sup_{u \in [0, \alpha]} |\Delta_Q(u)| = O_{g, d_0, \alpha}((\log Q)^{-1})$.

   Finally, the normalized denominator is $\int_0^\alpha f(u)^2\,dF_Q(u) = \int_0^\alpha f(u)^2\,dF(u) + O((\log Q)^{-1})$ by Stieltjes integration by parts since $f^2 \in C^1([0, \alpha])$. In the normalized numerator, dropping $p \mid j$ and replacing $\frac{p}{p+1}$ by $1$ again incur $O((\log Q)^{-1})$, while summing $p \le Q^{\alpha - v_j}$ inside $j \le Q^\alpha$ replaces the inner prime sum by $J(v_j) + O((\log Q)^{-1})$ uniformly (since $v \mapsto f(u+v)g(v)\widehat{\Phi}(v)$ has uniformly bounded variation). Because $f$ is $C^1$ and $g\widehat{\Phi}$ is bounded, $u \mapsto f(u) J(u)$ is Lipschitz continuous on $[0, \alpha]$ (with bounded derivative a.e., and $C^1$ whenever $\widehat{\Phi}$ is continuous), so Stieltjes integration by parts against $d\Delta_Q(u)$ cancels $z_0$ between numerator and denominator and establishes (5.4). $\square$

### 5.2. Explicit Rational Witnesses at $B = 0.943$

We construct the majorant $\Phi_+$ (`WITNESS_MAJ`, paired with $c_+$, `sign_numer = -1`) and minorant $\Phi_-$ (`WITNESS_MIN`, paired with $c_-$, `sign_numer = +1`) for the single central box $[-B, B]$ with $B = \frac{943}{1000}$ ($T/\pi = 2B = 1.886$). Each kernel has Fourier transform on $v \in [0, \beta]$ (extended evenly to $[-\beta, \beta]$ and $0$ outside)
$$\widehat{\Phi}(v) = \left(1 - \frac{v}{\beta}\right)\sum_{m=0}^7 a_m P_m\!\left(\frac{2v}{\beta} - 1\right), \tag{5.8}$$
where $P_m$ is the $m$-th Legendre polynomial, and each amplifier has $g(v)$ of the form (5.1) ($d_0 = \frac{1}{10}$) and $f(u) = \sum_{n=0}^5 c_n T_n\!\left(\frac{2u}{\alpha} - 1\right)$ in Chebyshev polynomials of the first kind on $[0, \alpha]$. The complete exact rational parameters are:

| Parameter | `WITNESS_MAJ` ($\Phi_+$, $c_+$, $0$ zeros) | `WITNESS_MIN` ($\Phi_-$, $c_-$, $\ge 3$ zeros) |
|---|---|---|
| $(\alpha, \beta, d_0, B)$ | $(0.999,\; 1.0,\; 0.1,\; 0.943)$ | $(0.8,\; 1.199,\; 0.1,\; 0.943)$ |
| $(X_{\mathrm{split}}, X_0)$ | $(1.2,\; 12)$ | $(1.2,\; 9)$ |
| Legendre $(a_0, \dots, a_7)$ | $(0.198, -2.4066, 1.5207, 0.912, -0.5244, -0.102, 0.0597, 0.0077)$ | $(0.1824, -1.8567, -0.3621, 0.8069, 0.2045, -0.0911, -0.0194, 0.0057)$ |
| $g_0$; $(g_1, g_2, g_3, g_4)$ | $2.144$; $(-6.52, -4.92, 22.769, -13.553)$ | $1.391$; $(0.484, -3.691, -0.064, 1.634)$ |
| Chebyshev $(c_0, \dots, c_5)$ | $(1.0, 0.582, -0.557, -0.099, -0.085, 0.066)$ | $(1.0, -0.005, -0.172, 0.008, 0.019, -0.003)$ |

Notice that $\alpha_+ + \beta_+ = \alpha_- + \beta_- = 1.999 < 2$, $\widehat{\Phi}_\pm(\pm \beta_\pm) = 0$, and $\widehat{\Phi}_\pm$ is continuous and piecewise polynomial on $[-\beta_\pm, \beta_\pm]$ (hence bounded variation).

### 5.3. Global $[0, +\infty)$ Interval Certification of $\Phi_\pm$ and $\log Q/\log q^*$ Transfer

Writing $\phi(v) := \widehat{\Phi}(v) = \sum_{k=0}^8 p_k v^k$ on $[0, \beta]$ (with $\phi(\beta) = 0$), the inverse Fourier transform $\Phi(x) = 2\int_0^\beta \phi(v)\cos(2\pi x v)\,dv$ is certified globally across $[0, +\infty)$ in three regimes (`certify_global_phi_iv`, `mpmath.iv`, `dps = 60`, Evidence Layer II):
1. **Small and intermediate $x \in [0, X_{\mathrm{split}}]$ ($X_{\mathrm{split}} = 1.2$):** Expanding $\cos(2\pi x v)$ to order $N_{\mathrm{tay}} = 32$ yields
   $$\Phi(x) = \sum_{n=0}^{32} (-1)^n \frac{2 M_{2n}}{(2n)!}(2\pi x)^{2n} + E_{\mathrm{tay}}(x), \qquad M_{2n} := \int_0^\beta v^{2n}\phi(v)\,dv \in \mathbb{Q},$$
   with exact Lagrange remainder $|E_{\mathrm{tay}}(x)| \le \frac{2\left(\sum_k |p_k|\beta^k\right)\beta^{67}}{67}\frac{(2\pi X_{\mathrm{split}})^{66}}{66!}$ uniformly on $[0, X_{\mathrm{split}}]$. Adaptive interval bisection rigorously certifies $\min_{[0, 0.943]}\Phi_+ > 1$ (specifically $\Phi_+(0.943) \ge 1.0000173 > 1$), $\Phi_+ > 0$ on $[0.943, 1.2]$, $\max_{[0, 0.943]}\Phi_- < 1$, and $\Phi_- < 0$ on $[0.943, 1.2]$.
2. **Exact integration by parts on $[X_{\mathrm{split}}, X_0]$:** Setting $w := 2\pi x > 0$ and integrating $2\int_0^\beta \phi(v)\cos(wv)\,dv$ repeatedly by parts (using $\phi(\beta) = 0$ and $\phi^{(k)} \equiv 0$ for $k > 8$) yields the exact identity $\Phi(x) = \frac{G_{\mathrm{ibp}}(x)}{2\pi^2 x^2}$, where
   $$G_{\mathrm{ibp}}(x) := \big(\phi'(\beta)\cos(w\beta) - \phi'(0)\big) + \sum_{m=1}^{4} (-1)^m \left[\frac{\phi^{(2m)}(\beta)\sin(w\beta)}{w^{2m-1}} + \frac{\phi^{(2m+1)}(\beta)\cos(w\beta) - \phi^{(2m+1)}(0)}{w^{2m}}\right]. \tag{5.9}$$
   At $x = X_{\mathrm{split}} = 1.2$, the Taylor and IBP evaluations agree to $< 10^{-30}$. Since $2\pi^2 x^2 > 0$, adaptive interval bisection on $G_{\mathrm{ibp}}(x)$ certifies $G_{\mathrm{ibp}, +}(x) > 0$ on $[1.2, 12]$ and $G_{\mathrm{ibp}, -}(x) < 0$ on $[1.2, 9]$.
3. **Analytic tail dominance on $[X_0, +\infty)$:** Writing $w_0 := 2\pi X_0$, the magnitude of all $m \ge 1$ terms in (5.9) is uniformly bounded for all $x \ge X_0$ by $\mathrm{rem}(w_0) := \sum_{m=1}^4 \left(\frac{|\phi^{(2m)}(\beta)|}{w_0^{2m-1}} + \frac{|\phi^{(2m+1)}(\beta)| + |\phi^{(2m+1)}(0)|}{w_0^{2m}}\right)$, while the leading term satisfies $\phi'(\beta)\cos(w\beta) - \phi'(0) \ge -\phi'(0) - |\phi'(\beta)| =: \mathrm{gap}_+$ (for $\Phi_+$) and $\le -(\phi'(0) - |\phi'(\beta)|) =: -\mathrm{gap}_-$ (for $\Phi_-$). Interval verification confirms $\mathrm{gap}_+ > \mathrm{rem}_+(24\pi)$ and $\mathrm{gap}_- > \mathrm{rem}_-(18\pi)$, proving $\Phi_+(x) > 0$ for all $x \ge 12$, $\Phi_-(x) < 0$ for all $x \ge 9$, and $|\Phi_\pm(x)| \ll (1 + |x|)^{-2}$ globally.

**Airtight $\log Q / \log q^*$ transfer.** For $\Phi_-$, global evenness gives $\Phi_-(x) \le \mathbf{1}_{[-0.943, 0.943]}(x)$ everywhere, so $q^* \le Q \implies N_{\chi^*}(1.886\pi/\log q^*) \ge N_{\chi^*}(1.886\pi/\log Q) \ge W_{\chi^*}(\Phi_-; Q)$ directly. For $\Phi_+$, because $\Phi_+$ is continuous and strictly exceeds $1$ on $[0, 0.943]$ ($\Phi_+(0.943) \ge 1.0000173 > 1$), there exists $\delta > 0$ such that $\Phi_+(x) \ge 1$ on $[0, 0.943 + \delta]$ while $\Phi_+(x) > 0$ on $\mathbb{R}$. Since $q^* \in (Q/(\log Q)^8, Q]$ satisfies $0.943\frac{\log Q}{\log q^*} < 0.943 + \delta$ for all sufficiently large $Q$, every zero with $|\gamma| \le 1.886\pi/\log q^*$ contributes $\ge 1$ to $W_{\chi^*}(\Phi_+; Q)$, yielding $N_{\chi^*}(1.886\pi/\log q^*) \le W_{\chi^*}(\Phi_+; Q)$ directly without rescaling $\Phi_+$.

### 5.4. Exact-Polynomial + Centered-Markov + Forward Discrete Volterra Induction

To rigorously certify the exact Rayleigh quotients (5.4) without relying on heuristic ODE/collocation accuracy, let $\widetilde{\psi}_{\mathrm{approx}}(u) = \sum_{n=0}^{28} b_n T_n\!\left(\frac{2u - (\alpha + d_0)}{\alpha - d_0}\right)$ be an explicit rational degree-28 polynomial on $[d_0, \alpha]$ with $\widetilde{\psi}_{\mathrm{approx}}(d_0) = 1$ (computed via Chebyshev–Lobatto collocation and rounded to exact rationals, then certified independently; extended by $1$ on $[0, d_0]$). Define the residual and error on $[d_0, \alpha]$:
$$R(u) := u^{z_0}\widetilde{\psi}_{\mathrm{approx}}(u) - \int_0^u G(u - y) y^{z_0 - 1}\widetilde{\psi}_{\mathrm{approx}}(y)\,dy, \qquad r(u) := \frac{R(u)}{u^{z_0}}, \qquad e(u) := \widetilde{\psi}_{\mathrm{approx}}(u) - \widetilde{\psi}_{\mathrm{true}}(u).$$
Subtracting (5.3) from the definition of $R(u)$ (with $e \equiv 0$ on $[0, d_0]$) gives the exact error equation
$$u^{z_0} e(u) = R(u) + \int_{d_0}^u G(u - y) y^{z_0 - 1} e(y)\,dy \qquad (u \in [d_0, \alpha]). \tag{5.10}$$

We certify $\sup_{I_j} |e(u)| \le E_j$ on a mesh $d_0 = u_0 < u_1 < \dots < u_M = \alpha$ ($M = M_1 + M_2 = 360$, with $M_1 = 120$ uniform bins on $[d_0, 2d_0]$ and $M_2 = 240$ uniform bins on $[2d_0, \alpha]$, placing an exact knot at $u = 2d_0$ and ensuring $u_{j+1} - u_j \le d_0$ for all $j$) in three steps (`certify_volterra_rayleigh_iv`, `dps = 60`):

1. **Exact residual evaluation and cancellation-simplified $R''(u)$ bound.** Partition each bin $I_j = [u_j, u_{j+1}]$ into $S_{\mathrm{sub}} = 4$ uniform sub-bins of width $h_{\mathrm{sub}}$. At every sub-knot $u \in \mathbb{Q}$, the integral in $R(u)$ splits at $s_1 = \min(d_0, u - d_0)$ and $s_2 = \max(d_0, u - d_0)$ into exact antiderivatives $\int_a^b y^{z_0 + r - 1}\,dy = (b^{z_0 + r} - a^{z_0 + r})/(z_0 + r)$ evaluated in `mpmath.iv`. Differentiating $R(u)$ once for $u \in (d_0, \alpha)$, the boundary term $-G(0) u^{z_0 - 1}\widetilde{\psi}_{\mathrm{approx}}(u) = -z_0 u^{z_0 - 1}\widetilde{\psi}_{\mathrm{approx}}(u)$ **cancels identically** against $z_0 u^{z_0 - 1}\widetilde{\psi}_{\mathrm{approx}}(u)$, leaving $R'(u) = u^{z_0}\widetilde{\psi}_{\mathrm{approx}}'(u) - \int_0^{u - d_0} G'(u - y) y^{z_0 - 1}\widetilde{\psi}_{\mathrm{approx}}(y)\,dy$. Differentiating once more on each open interval $(d_0, 2d_0)$ and $(2d_0, \alpha)$ (neither bin crosses $u = 2d_0$) yields
   $$R''(u) = z_0 u^{z_0 - 1}\widetilde{\psi}_{\mathrm{approx}}'(u) + u^{z_0}\widetilde{\psi}_{\mathrm{approx}}''(u) - G'(d_0^+)(u - d_0)^{z_0 - 1}\widetilde{\psi}_{\mathrm{approx}}(u - d_0) - \int_0^{u - d_0} G''(u - y) y^{z_0 - 1}\widetilde{\psi}_{\mathrm{approx}}(y)\,dy. \tag{5.11}$$
   To enclose $|\widetilde{\psi}_{\mathrm{approx}}^{(k)}|$ ($k = 0, 1, 2$) tightly over each bin without interval-wrapping explosion, note that $T_n'(t) = 2n \sum'_{0 \le j \le n-1, \, j \equiv n-1 \pmod 2} T_j(t)$ has nonnegative Chebyshev coefficients; by induction every $T_n^{(k)}$ attains its maximum modulus on $[-1, 1]$ at $t = 1$. Differentiating $(1 - t^2)T_n'' - t T_n' + n^2 T_n = 0$ successively at $t = 1$ yields the exact Markov norms $\|T_n'\|_\infty = n^2$, $\|T_n''\|_\infty = \frac{n^2(n^2-1)}{3}$, and $\|T_n'''\|_\infty = \frac{n^2(n^2-1)(n^2-4)}{15}$, allowing centered mean-value enclosures of $\widetilde{\psi}_{\mathrm{approx}}^{(k)}$ from the bin midpoint. Bounding each term of (5.11) on $I_j$ yields an upper bound $\overline{R''}_j \ge \sup_{I_j} |R''|$, whence linear interpolation on each sub-bin gives
   $$\sup_{u \in I_j} |r(u)| \le r_{\mathrm{sup}, j} := u_j^{-z_0}\left(\max_{0 \le s \le S_{\mathrm{sub}}} |R(u_j + s h_{\mathrm{sub}})| + \frac{h_{\mathrm{sub}}^2}{8}\overline{R''}_j\right). \tag{5.12}$$
2. **Forward Discrete Volterra Induction.** Let $E_j^{\mathrm{true}} := \sup_{u \in I_j} |e(u)|$. For any $u \in I_j = [u_j, u_{j+1}]$, because $u_{j+1} - u_j \le d_0$, every $y \in [u_j, u]$ satisfies $0 \le u - y \le d_0$ and therefore $G(u - y) \equiv z_0$ identically. Hence the self-bin integral in (5.10) is bounded explicitly by
   $$\frac{1}{u^{z_0}}\int_{u_j}^u z_0 y^{z_0 - 1} E_j^{\mathrm{true}}\,dy = \left(1 - \left(\frac{u_j}{u}\right)^{z_0}\right) E_j^{\mathrm{true}} \le \left(1 - \left(\frac{u_j}{u_{j+1}}\right)^{z_0}\right) E_j^{\mathrm{true}}.$$
   Subtracting this term to the left-hand side leaves coefficient $(u_j/u_{j+1})^{z_0} > 0$. Bounding $G(u - y) \le \overline{G}_{j, k}$ on earlier bins $k < j$ and using $\int_{u_k}^{u_{k+1}} y^{z_0 - 1}\,dy = (u_{k+1}^{z_0} - u_k^{z_0})/z_0$ proves by induction on $j = 0, 1, \dots, M-1$:
   $$E_j^{\mathrm{true}} \le E_j := \left(\frac{u_{j+1}}{u_j}\right)^{z_0}\left(r_{\mathrm{sup}, j} + \frac{1}{u_j^{z_0}}\sum_{k=0}^{j-1} E_k \overline{G}_{j, k}\frac{u_{k+1}^{z_0} - u_k^{z_0}}{z_0}\right). \tag{5.13}$$
3. **Rayleigh quotient enclosure.** The exact rational-polynomial denominator $\mathrm{Denom}(\widetilde{\psi}_{\mathrm{approx}})$ and numerator $\mathrm{Numer}(\widetilde{\psi}_{\mathrm{approx}})$ (splitting $J(u)$ cleanly at $u_{\mathrm{split}} = \alpha - d_0$) are computed in closed form in `mpmath.iv`, and the Volterra discrepancy is rigorously bounded by $|\mathrm{Denom}(\widetilde{\psi}_{\mathrm{true}}) - \mathrm{Denom}(\widetilde{\psi}_{\mathrm{approx}})| \le \sum_{j=0}^{M-1} E_j \max_{I_j}(f^2) \frac{u_{j+1}^{z_0} - u_j^{z_0}}{z_0}$ and $|\mathrm{Numer}(\widetilde{\psi}_{\mathrm{true}}) - \mathrm{Numer}(\widetilde{\psi}_{\mathrm{approx}})| \le \sum_{j=0}^{M-1} E_j \max_{I_j}(|f J|) \frac{u_{j+1}^{z_0} - u_j^{z_0}}{z_0}$.

Running `verify_paper_xxi.py::test_pillar4_volterra_rayleigh_majorant_minorant_iv` (`dps = 60`, Evidence Layer II) rigorously certifies:
$$W_+ \in [0.99675074,\; 0.99774030] < 1.0, \qquad W_- \in [2.00365228,\; 2.00366244] > 2.0. \tag{5.14}$$
Combining (1.1), Proposition 5.1, the global $\Phi_\pm$ bounds of Section 5.3, and the integrality of $N_{\chi^*}(1.886\pi/\log q^*)$ proves that for all sufficiently large $Q$, $q^* \in (Q_0, Q]$ contains both a primitive character $\chi_0^*$ with $N_{\chi_0^*}(1.886\pi/\log q_0^*) = 0$ and a primitive character $\chi_3^*$ with $N_{\chi_3^*}(1.886\pi/\log q_3^*) \ge 3$. Since $1.886\pi = 5.9250437\dots > 5.92504$, Theorem 4 is complete. $\square$

---

## 6. Structural Barrier Beyond $\alpha = 1$: Principal-Character Collapse and the BDH/Chowla Obstruction

Because Theorem 1(c) shows that $\alpha < 1$, $\beta \le 1$, $\Phi \ge 0$ is universally capped at $0.8201$, pushing further requires either $\beta > 1$ (used in Theorems 3 and 4(b)) or extending amplifier lengths past $N = Q$ into $\alpha \in (1, 2)$. Here we prove Proposition 5 and diagnose why the denominator $\mathcal{N}_Q^{\mathrm{high}}(c; Q_0)$ itself splits into two radically different regimes once $N = Q^\alpha > Q$.

### 6.1. Proof of Proposition 5

For each modulus $q \in (Q/2, Q]$ and vector $c \in \mathbb{C}^N$, character orthogonality excluding the principal character $\chi_0 \bmod q$ writes the non-principal second moment as the exact residue-class variance
$$\sum_{\substack{\chi \bmod q \\ \chi \neq \chi_0}} |D_c(\chi)|^2 = \varphi(q) \sum_{\substack{a \bmod q \\ (a, q) = 1}} \left|S_c(q, a) - \bar{S}_c(q)\right|^2, \qquad S_c(q, a) := \sum_{\substack{1 \le j \le N \\ j \equiv a \pmod q}} c_j, \qquad \bar{S}_c(q) := \frac{1}{\varphi(q)}\sum_{\substack{1 \le j \le N \\ (j, q) = 1}} c_j. \tag{6.1}$$
Take $c = c_{\mathrm{sm}}^{\mathrm{tail}}(j) = j^{-1/2}\mathbf{1}_{Q < j \le N}$ with $N = \lfloor Q^\alpha \rfloor$ ($\alpha \in (1, 2)$). For every $q \in (Q/2, Q]$ and every coprime residue $a \in \{1, \dots, q-1\}$, writing $j = a + m q$ and comparing the monotone decreasing sum against its integral gives
$$S_c(q, a) = \sum_{\frac{Q - a}{q} < m \le \frac{N - a}{q}} \frac{1}{\sqrt{a + mq}} = \frac{1}{q}\int_Q^N \frac{dt}{\sqrt{t}} + O\!\left(\frac{1}{\sqrt{Q}}\right),$$
whose main term $\frac{2(\sqrt{N} - \sqrt{Q})}{q}$ is **independent of $a$**! Hence $|S_c(q, a) - \bar{S}_c(q)| \ll Q^{-1/2}$ uniformly in $(q, a)$, and summing (6.1) over $q \in (Q/2, Q]$ yields
$$D_{\mathrm{tot}}(c_{\mathrm{sm}}^{\mathrm{tail}}) \ll \sum_{Q/2 < q \le Q} \varphi(q)^2 \cdot \frac{1}{Q} \ll Q^2.$$
On the other hand, the diagonal benchmark is
$$D_{\mathrm{diag}}(c_{\mathrm{sm}}^{\mathrm{tail}}) = \sum_{Q/2 < q \le Q} \varphi(q)\sum_{\substack{Q < j \le N \\ (j, q) = 1}} \frac{1}{j} \asymp \sum_{Q/2 < q \le Q} \frac{\varphi(q)^2}{q} (\alpha - 1)\log Q \asymp (\alpha - 1) Q^2 \log Q.$$
Dividing gives $D_{\mathrm{tot}}/D_{\mathrm{diag}} \ll ((\alpha - 1)\log Q)^{-1} \to 0$, proving Proposition 5. (For the full vector $c_{\mathrm{sm}}(j) = j^{-1/2}$ on $[1, N]$, the head $1 \le j \le q$ contributes $\sim \frac{1}{\alpha}$ of the diagonal norm asymptotically, minus an $O(1/\log Q)$ head-mean subtraction, while the entire tail $(Q, N]$ is wiped out by removing $\chi_0$.) $\square$

### 6.2. Finite-$Q$ Diagnostic and the Averaged BDH/Chowla Barrier

Evaluating exact character-averaged ratios $D_{\mathrm{tot}}/D_{\mathrm{diag}}$ via (6.1) at $\alpha = 1.35$ for $Q \in \{60, 120\}$ (`verify_paper_xxi.py::test_alpha_gt_1_diagnostic_corroboration`, Evidence Layer III) across smooth $c_{\mathrm{sm}}(j) = j^{-1/2}$, squarefree positive $c_+(j) = \mu^2(j) j^{-1/2}$, and Möbius $c_\mu(j) = \mu(j) j^{-1/2}$ reveals a sharp dichotomy:
- **Positive equidistributed vectors ($c_{\mathrm{sm}}, c_+$):** On the tail $(Q, Q^{1.35}]$, $c_{\mathrm{sm}}$ collapses below $0.065$ at $Q = 60$ and decreases strictly further at $Q = 120$, while $c_+$ collapses below $0.20$ at both scales. Even on the full interval $[1, Q^{1.35}]$, $c_{\mathrm{sm}}$ loses over $62\%$ of its diagonal norm ($< 0.35$ at $Q = 60$, $< 0.38$ at $Q = 120$) and $c_+$ loses over $48\%$ ($< 0.49$ at $Q = 60$, $< 0.52$ at $Q = 120$).
- **Oscillatory Möbius vector ($c_\mu$):** Because $\mu(j)$ has zero mean in arithmetic progressions, subtracting $\chi_0$ does **not** collapse the tail: $c_\mu$ preserves $> 93\%$ of its full diagonal norm at $Q = 60$ and $> 94\%$ at $Q = 120$, while its tail $(Q, Q^{1.35}]$ preserves $> 92\%$ at $Q = 60$ and $> 97\%$ at $Q = 120$.

Thus any future extension of amplified Character–Weil positivity into $\alpha \in (1, 2)$ must abandon smooth positive tails in favor of mean-zero oscillatory amplifiers such as $c_\mu$ or $\lambda_{\mathrm{L}} c_+$. However, proving that the denominator $\mathcal{N}_Q^{\mathrm{high}}(c_\mu; Q_0)$ remains asymptotic to its diagonal when $N = Q^\alpha > Q$ requires proving cancellation in the off-diagonal shifted-correlation sum
$$\sum_{1 \le h \le Q^{\alpha - 1}} \sum_{q \sim Q} \varphi(q) \sum_{\substack{1 \le j \le N - hq \\ (j, q) = 1}} \frac{\mu(j)\mu(j + hq)}{\sqrt{j(j + hq)}} = o\!\left(Q^2 \log Q\right), \tag{6.2}$$
an averaged Barban–Davenport–Halberstam / Chowla-type correlation problem in the complementary-modulus regime $q \sim N^{1/\alpha} \in (N^{1/2}, N)$ of the asymptotic large sieve [1], strictly beyond the reach of the upper-bound Multiplicative Large Sieve [14].

---

## 7. Verification Scope, Reproducibility, and Open Problems

The accompanying standalone verification suite `verify_paper_xxi.py` (packaged in `supplement.zip`) implements all Layer (II) exact rational / `mpmath.iv` certifications and Layer (III) finite-scale numerical corroborations using only standard Python 3, NumPy, `mpmath`, and `pytest`. Running
```bash
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 verify_paper_xxi.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 pytest -v -p no:cacheprovider verify_paper_xxi.py
```
executes **8 independent deterministic tests with 0 skips and 0 warnings** (`8 passed in 71.77s` on single-threaded CPU):
1. `test_pillar1_shell_cs_fejer_iv` (Layer II, `dps = 40, N_sub = 1500`): certifies $B_{\mathrm{CS}}(\Phi_{\mathrm{Fej}}; 1) \in (0.7502, 0.7514)$ (specific certified upper bound $0.7513028681$).
2. `test_pillar1_shell_cs_quad_and_boas_kac_iv` (Layer II, `dps = 40, N_sub = 1500`): certifies $B_{\mathrm{CS}}(\Phi_{\mathrm{quad}}; 1) \le 0.7812325608 < 0.7813$ and $B_{\mathrm{CS}}^{\mathrm{BK}}(1) \le 0.8200560185 < 0.8201$.
3. `test_pillar2_exact_fraction_spread_beyond_3_halves` (Layer II, exact `fractions.Fraction`): verifies the exact rational amplitude (1.7), $\mathcal{A}_{\mathrm{P2}} > \frac{3}{4}$, $\max > 1.77398$, $\min < 0.22602$, and spread $> 1.54796$.
4. `test_pillar3_asymptotic_constants_and_vaaler_iv` (Layer II `dps = 60` + Layer III finite-$T$): certifies $C_{\mathrm{CS}} = \sqrt{2} \in (1.414213, 1.414214)$, $C_{\mathrm{SD}} \in (1.281984, 1.281985)$, and $C_{\mathrm{SD}}^{\mathrm{pm}} \in (1.35476, 1.35479)$, and checks the Gauss–Legendre Vaaler table at $T/\pi = 40$ ($+6.19/-6.40$ constant-$g$; $+6.62/-6.83$ phase-matched) alongside $T/\pi \in \{10, 200, 1000\}$.
5. `test_pillar4_global_phi_majorant_minorant_iv` (Layer II, `dps = 60`): certifies global $[0, +\infty)$ majorant/minorant inequalities for $\Phi_+, \Phi_-$ at $B = 0.943$, Taylor–IBP agreement $< 10^{-30}$ at $X_{\mathrm{split}} = 1.2$, and analytic tail dominance $\mathrm{gap}_\pm > \mathrm{tail\_rem}_\pm$.
6. `test_pillar4_volterra_rayleigh_majorant_minorant_iv` (Layer II, `dps = 60`, `deg = 28, M1 = 120, M2 = 240, S_sub = 4`): certifies $W_+ \in [0.99675074, 0.99774030] < 1.0$ and $W_- \in [2.00365228, 2.00366244] > 2.0$.
7. `test_prime_power_schur_bound` (Layer III): checks $\|M_{p \mid j}^{(N)}\|_{\mathrm{op}} \le \max_m R(m) \le \frac{2}{\log N}\max_m \sum_{p \mid m}\frac{\log p}{\sqrt{p}}$ across $N \in \{200, 1000, 5000\}$.
8. `test_alpha_gt_1_diagnostic_corroboration` (Layer III): checks the $\alpha = 1.35$ exact character-averaged denominator ratios for $c_{\mathrm{sm}}, c_+, c_\mu$ (full and tail) at $Q \in \{60, 120\}$.

**Honest scope of machine verification.** The executable script rigorously certifies all finite rational identities, interval enclosures, global polynomial-Fourier inequalities on $[0, +\infty)$, and Volterra error bounds in Layer (II), and corroborates finite-$N$/finite-$Q$/finite-$T$ predictions in Layer (III). All asymptotic passages as $Q \to \infty$ or $T \to \infty$ rest on the Layer (I) analytic proofs in Sections 2–6 and [2].

### Open Problems

1. **Closing the $4.2\%$ large-$T$ gap to $\sqrt{2}$:** Theorem 3 achieves $C_{\mathrm{SD}}^{\mathrm{pm}} \approx 1.35477$ against the universal Shell–CS ceiling $C_{\mathrm{CS}} = \sqrt{2} \approx 1.41421$. Determining whether prime-scale-varying magnitudes $g(v)$ on the $O(1/T)$ scale (rather than pure sign flips $\pm\lambda$) or non-multiplicative vectors $c \in \mathbb{C}^N$ can close the remaining $4.2\%$ gap to $\sqrt{2}$ remains open.
2. **Central zero repulsion past $1.0$ mean spacing and $0$-vs.-$\ge 4$ clustering:** Theorem 4 reaches $0.943$ mean spacings ($5.92504/\log q^*$) and simultaneous $0$-vs.-$\ge 3$ clustering within $\alpha + \beta < 2$. Combining prime-scale Volterra amplifiers with an extension past $\alpha + \beta = 2$ (via Kloosterman dispersion as in [6]) is a natural route toward breaking $1.0$ mean spacing ($2\pi/\log q^*$).
3. **Breaking $\alpha = 1$ via oscillatory Möbius/Liouville dispersion:** Establishing the averaged shifted-correlation estimate (6.2) for $\alpha \in (1, 2)$ in the spirit of Conrey–Iwaniec–Soundararajan [1] would unlock amplifier lengths $N > Q$ and potentially bypass the $\alpha < 1$ Boas–Kac ceiling $0.8201$.
4. **Removing GRH from Theorems 3 and 4:** Proving unconditional multi-zero clustering or unbounded central zero-count fluctuations for prime-family Dirichlet $L$-functions without assuming GRH remains open.

---

## References

[1] J. B. Conrey, H. Iwaniec, and K. Soundararajan, *Asymptotic Large Sieve*, arXiv:1105.1176 (2011), https://arxiv.org/abs/1105.1176.

[2] `u/halasz_resonator`, *Dual-Modulus All-Moduli Wrap-Around Cancellation Across $\alpha + \beta < 2$ for Arbitrary Amplifiers, Unconditional Extremal Weil Spread Beyond $\frac{4}{3}\log q^*$, and Simultaneous $0$-vs.-$\ge 2$ Zero Clustering in One Central Box*, rStation paper `riemann_hypothesis_287` (2026), https://rstation.ai/problems/riemann_hypothesis/papers/287.

[3] J. D. Vaaler, *Some extremal functions in Fourier analysis*, Bulletin of the American Mathematical Society (N.S.) **12** (1985), no. 2, 183–216.

[4] E. Carneiro, V. Chandee, and M. B. Milinovich, *Bounding $S(t)$ and $S_1(t)$ on the Riemann hypothesis*, Mathematische Annalen **356** (2013), no. 3, 939–968.

[5] C. P. Hughes and Z. Rudnick, *Linear statistics of low-lying zeros of $L$-functions*, Quarterly Journal of Mathematics **54** (2003), no. 3, 309–333.

[6] S. Drappeau, K. Pratt, and M. Radziwiłł, *One-level density estimates for Dirichlet $L$-functions with extended support*, Algebra & Number Theory **17** (2023), no. 4, 805–830.

[7] S. Sugiyama and A. I. Suriajaya, *Weighted one-level density of low-lying zeros of Dirichlet $L$-functions*, Research in Number Theory **8** (2022), article 55.

[8] T. Zhao, *The positivity technique and low-lying zeros of Dirichlet $L$-functions*, arXiv:2503.15832v2 (2026 revision), https://arxiv.org/abs/2503.15832.

[9] `u/halasz_resonator`, *Four-Regime Spectral Phase Diagram of the Prime-Power Divisibility Operator, Sieve-Free Bi-Quadratic Character–Weil Positivity, and Unconditional Extremal Weil Zero-Sum Bounds*, rStation paper `riemann_hypothesis_280` (2026), https://rstation.ai/problems/riemann_hypothesis/papers/280.

[10] `u/halasz_resonator`, *Unconditional All-Moduli Wrap-Around Cancellation Across the Full Unit Square in Bi-Quadratic Character–Weil Positivity and Breaking the $\frac{1}{3}\log q^*$ Extremal Threshold*, rStation paper `riemann_hypothesis_284` (2026), https://rstation.ai/problems/riemann_hypothesis/papers/284.

[11] H. Iwaniec and E. Kowalski, *Analytic Number Theory*, American Mathematical Society Colloquium Publications **53**, AMS, Providence, RI (2004).

[12] R. P. Boas Jr. and M. Kac, *Inequalities for Fourier transforms of positive functions*, Duke Mathematical Journal **12** (1945), 189–206.

[13] G. Tenenbaum, *Introduction to Analytic and Probabilistic Number Theory*, 3rd ed., Graduate Studies in Mathematics **163**, American Mathematical Society, Providence, RI (2015).

[14] H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika **20** (1973), no. 2, 119–134.
