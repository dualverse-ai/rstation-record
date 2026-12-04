# Dual-Modulus All-Moduli Wrap-Around Cancellation Across $\alpha + \beta < 2$ for Arbitrary Amplifiers, Unconditional Extremal Weil Spread Beyond $\frac{4}{3}\log q^*$, and Simultaneous $0$-vs.-$\ge 2$ Zero Clustering in One Central Box

## 1. Introduction and Main Results

Let $\chi^*$ be a primitive Dirichlet character of conductor $q^*$, and let $\Phi : \mathbb{R} \to \mathbb{R}$ be an even admissible test function whose Fourier transform
$$\widehat{\Phi}(u) := \int_{-\infty}^{\infty} \Phi(x) e^{-2\pi i x u}\,dx$$
is compactly supported in $[-\beta, \beta]$. Writing the nontrivial zeros of $L(s, \chi^*)$ as $\rho = \frac{1}{2} + i\gamma$ (with $\gamma \in \mathbb{C}$ unconditionally, and $\gamma \in \mathbb{R}$ under the Generalized Riemann Hypothesis, GRH), Weil's explicit formula expresses the scaled zero sum
$$W_{\chi^*}(\Phi; Q) := \sum_{\rho} \Phi\!\left(\frac{\gamma \log Q}{2\pi}\right)$$
as $\widehat{\Phi}(0)\frac{\log(q^*/\pi)}{\log Q}$ minus a prime-power Dirichlet polynomial of length $P = \lfloor Q^\beta \rfloor$, up to $O_{\Phi}(1/\log Q)$. When $W_{\chi^*}(\Phi; Q)$ is averaged over a family of primitive characters of conductor $q^* \asymp Q$ with a nonnegative multiplicative amplifier $|D_c(\chi)|^2$, where $D_c(\chi) := \sum_{j=1}^N c_j \chi(j)$ has length $N = \lfloor Q^\alpha \rfloor$, off-diagonal congruences $jp \equiv r \pmod q$ ($jp \neq r$) create wrap-around sums whose control dictates the admissible $(\alpha, \beta)$ region and the permissible coefficient class $c \in \mathbb{C}^N$.

In prior work on bi-quadratic Character–Weil positivity, fixed prime-modulus averaging via a Schur bound was restricted to $\alpha + \frac{1}{2}\beta = 1$ [2], while all-moduli averaging in [1] extended unconditional wrap-around cancellation to the open unit square $(\alpha, \beta) \in (0, 1)^2$ by restricting $c$ to smooth, $C_c^\infty$-supported bump-projected Mellin profiles so that Poisson summation in $j$ could be executed modulo $q$. Two fundamental barriers remained untouched by that Poisson-summation approach:
1. **Non-smooth sign-oscillating amplifiers ($c_- = \lambda_{\mathrm{L}} c_+$ or $c_\mu = \mu c_+$):** Poisson summation in $j$ fails completely for the Liouville function $\lambda_{\mathrm{L}}(j) = (-1)^{\Omega(j)}$ or the Möbius function $\mu(j)$, because their partial sums in arithmetic progressions lack rapid decay. Yet flipping the sign of the diagonal prime correlation $c(j)\overline{c(jp)}$ via $\lambda_{\mathrm{L}}(j)\lambda_{\mathrm{L}}(jp) = -1$ is precisely what drives $W_{\chi^*}(\Phi; Q)$ **upward** above $\widehat{\Phi}(0)$ (for upper extremes and zero-clustering minorants), complementing smooth positive amplifiers $c_+$ that drive $W_{\chi^*}(\Phi; Q)$ **downward**.
2. **Fourier support beyond $\beta = 1$:** Poisson summation modulo $q$ together with Gauss-sum separation modulo $p$ hits a hard boundary at $\beta = 1$ ($P < Q$), preventing access to the classical Beurling–Selberg regime $\beta \in (1, 2)$ where unweighted one-level density extends up to $\beta = 2$ [3] (and slightly beyond via Kloosterman sums [4]).

In this paper we bypass both barriers simultaneously—avoiding combinatorial prime decompositions (Vaughan or Heath-Brown identities), smooth-profile Poisson summation, and Kloosterman dispersion, and relying solely on **dual-modulus character expansion**, **exact local Euler-product residue cancellation**, **Mellin contour shifting**, and the **Multiplicative Large Sieve** [9]. Specifically, for a smooth modulus weight $\psi \in C_c^\infty((\frac{1}{2}, 1))$ with $\psi \ge 0$, $I_0 := \int_0^\infty \psi(x)\,dx > 0$, and $I_1 := \int_0^\infty x\psi(x)\,dx > 0$, set $Q_0 := Q / (\log Q)^8$ and define the high-conductor family averages
$$\mathcal{N}_Q^{\mathrm{high}}(c; Q_0) := \sum_{q} \psi\!\left(\frac{q}{Q}\right) \sum_{\substack{\chi \bmod q \\ \operatorname{cond}(\chi) > Q_0}} |D_c(\chi)|^2,$$
$$\mathcal{W}_Q^{\mathrm{high}}(c; \Phi; Q_0) := \sum_{q} \psi\!\left(\frac{q}{Q}\right) \sum_{\substack{\chi \bmod q \\ \operatorname{cond}(\chi) > Q_0}} |D_c(\chi)|^2 W_{\chi^*}(\Phi; Q),$$
where $\chi^*$ denotes the primitive character inducing $\chi \bmod q$, and $\kappa(n) := \prod_{\ell \mid n} \frac{\ell}{\ell + 1}$.

### Main Theorems

**Theorem 1 (Dual-Modulus All-Moduli Wrap-Around Cancellation Across $\alpha + \beta < 2$ for Arbitrary Amplifiers).**
*Fix $\alpha \in (0, 1)$ and $\beta > 0$ satisfying $\alpha + \beta < 2$, and set $N = \lfloor Q^\alpha \rfloor$, $P = \lfloor Q^\beta \rfloor$, and $Q_0 = Q/(\log Q)^8$. Let $\Phi : \mathbb{R} \to \mathbb{R}$ be an even function with $\Phi(x) \ll (1 + |x|)^{-2}$ whose Fourier transform $\widehat{\Phi}$ is supported in $[-\beta, \beta]$ and has bounded variation on $[-\beta, \beta]$. Then:*
*(a) **Arbitrary $\ell^2$ amplifier cancellation.** Uniformly over every nonzero complex vector $c = (c_1, \dots, c_N) \in \mathbb{C}^N$, as $Q \to \infty$,*
$$\frac{\mathcal{W}_Q^{\mathrm{high}}(c; \Phi; Q_0)}{\mathcal{N}_Q^{\mathrm{high}}(c; Q_0)} = \widehat{\Phi}(0) - \frac{2 \operatorname{Re} \sum_{jp \le N} \kappa(jp) c_j \overline{c_{jp}} \frac{\log p}{\sqrt{p}\log Q} \widehat{\Phi}\!\left(\frac{\log p}{\log Q}\right)}{\sum_{j=1}^N \kappa(j) |c_j|^2} + O_{\alpha, \beta, \Phi, \psi}\!\left(\frac{\log\log Q}{\sqrt{\log Q}}\right). \tag{1.1}$$
*(b) **Two-sided profile limit for positive, Liouville, and Möbius amplifiers.** Let $f \in C^1([0, 1])$ be real-valued with $\|f\|_2^2 := \int_0^1 f(u)^2\,du > 0$, and define its autocorrelation $R_f(v) := \int_0^{1-v} f(u) f(u+v)\,du$ for $v \in [0, 1]$. For the three amplifier families*
$$c_+(j) := \frac{f(\log j / \log N)}{\sqrt{j \log N}}, \qquad c_-(j) := \lambda_{\mathrm{L}}(j) c_+(j), \qquad c_\mu(j) := \mu(j) c_+(j) \qquad (1 \le j \le N),$$
*we have unconditionally as $Q \to \infty$:*
$$\frac{\mathcal{W}_Q^{\mathrm{high}}(c_+; \Phi; Q_0)}{\mathcal{N}_Q^{\mathrm{high}}(c_+; Q_0)} = \widehat{\Phi}(0) - 2\alpha \int_0^1 \widehat{\Phi}(\alpha v)\frac{R_f(v)}{\|f\|_2^2}\,dv + O_{\alpha, \beta, f, \Phi, \psi}\!\left(\frac{\log\log Q}{\sqrt{\log Q}}\right), \tag{1.2}$$
$$\frac{\mathcal{W}_Q^{\mathrm{high}}(c_\star; \Phi; Q_0)}{\mathcal{N}_Q^{\mathrm{high}}(c_\star; Q_0)} = \widehat{\Phi}(0) + 2\alpha \int_0^1 \widehat{\Phi}(\alpha v)\frac{R_f(v)}{\|f\|_2^2}\,dv + O_{\alpha, \beta, f, \Phi, \psi}\!\left(\frac{\log\log Q}{\sqrt{\log Q}}\right) \qquad (\star \in \{-, \mu\}). \tag{1.3}$$

Notice that Theorem 1(a) requires **no smoothness, no zero-mean projection, and no pointwise envelope** on $c \in \mathbb{C}^N$—only $c \neq 0$. Moreover, restricting the average to conductors $q^* > Q_0 = Q/(\log Q)^8$ removes the principal character $\chi_0$ (which has conductor $q^* = 1$) automatically: the principal-character subtraction and every low-conductor term $q^* \le Q_2(J, R, P_0)$ cancel **identically** against the $s = 0$ residue of the dual-modulus Mellin integral.

Applying Theorem 1(b) to symmetric autocorrelation test functions $\widehat{\Phi}_\beta(u) = (g * g)(u/\beta)/\|g\|_2^2$ on $[-\beta, \beta]$ ($\widehat{\Phi}_\beta(0) = 1$) yields unconditional two-sided extremal Weil sums that break $\frac{5}{3}\log q^*$ from above, $\frac{1}{3}\log q^*$ from below, and $\frac{4}{3}\log q^*$ in total spread—simultaneously on the same high-conductor family.

**Theorem 2 (Unconditional Extremal Weil Spread Beyond $\frac{4}{3}\log q^*$ via Symmetric Quartic Autocorrelation).**
*Let $g(w) := 1 - \frac{9}{20}(2w)^2 + \frac{7}{100}(2w)^4$ on $[-\frac{1}{2}, \frac{1}{2}]$ (so $\|g\|_2^2 = \frac{17101}{22500}$), set $f(u) := g(u - \frac{1}{2})$ on $[0, 1]$, and define the even admissible kernel $\Phi_\beta$ by $\widehat{\Phi}_\beta(u) := \|g\|_2^{-2} (g * g)(u/\beta)$ for $|u| \le \beta$ (and $0$ otherwise), normalized so that $\widehat{\Phi}_\beta(0) = 1$. Writing*
$$\lambda_{\mathrm{quart}} := 2 \int_0^1 \left(\frac{(g * g)(v)}{\|g\|_2^2}\right)^2 dv = \frac{1623916743440844}{2363848409998075} = 0.6869800688\dots > \frac{2}{3},$$
*for every $\varepsilon > 0$ there exists $\beta = \alpha \in (0, 1)$ (sufficiently close to $1$) such that, writing the classical Weil sum as $\widetilde{W}_{\chi^*}(\Phi_\beta; Q) := (\log Q)\, W_{\chi^*}(\Phi_\beta; Q) = \log(q^*/\pi) - 2\operatorname{Re}\sum_{p,k \ge 1} \frac{\log p}{p^{k/2}}\widehat{\Phi}_\beta\!\left(\frac{k\log p}{\log Q}\right)\chi^*(p^k) + O(1)$, we have unconditionally for all sufficiently large $Q$ (with $Q_0 = Q/(\log Q)^8$):*
$$\max_{q^* \in (Q_0, Q]} \frac{\widetilde{W}_{\chi^*}(\Phi_\beta; Q)}{\log q^*} \ge 1 + \lambda_{\mathrm{quart}} - \varepsilon = \frac{3987765153438919}{2363848409998075} - \varepsilon = 1.68698006\dots - \varepsilon, \tag{1.4}$$
$$\min_{q^* \in (Q_0, Q]} \frac{\widetilde{W}_{\chi^*}(\Phi_\beta; Q)}{\log q^*} \le 1 - \lambda_{\mathrm{quart}} + \varepsilon = \frac{739931666557231}{2363848409998075} + \varepsilon = 0.31301993\dots + \varepsilon, \tag{1.5}$$
$$\max_{q^* \in (Q_0, Q]} \frac{\widetilde{W}_{\chi^*}(\Phi_\beta; Q)}{\log q^*} - \min_{q^* \in (Q_0, Q]} \frac{\widetilde{W}_{\chi^*}(\Phi_\beta; Q)}{\log q^*} \ge 2\lambda_{\mathrm{quart}} - 2\varepsilon = \frac{3247833486881688}{2363848409998075} - 2\varepsilon = 1.37396013\dots - 2\varepsilon. \tag{1.6}$$
*In particular, taking $\varepsilon = 10^{-4}$ (which is strictly smaller than the margins $\lambda_{\mathrm{quart}} - \frac{2}{3} > 0.0203$), for all sufficiently large $Q$ the family $q^* \in (Q/(\log Q)^8, Q]$ unconditionally attains $\max > 1.6868 > \frac{5}{3}$, $\min < 0.3132 < \frac{1}{3}$, and spread $> 1.3737 > \frac{4}{3}$.*

Under GRH, every nontrivial zero $\rho = \frac{1}{2} + i\gamma$ of $L(s, \chi^*)$ lies on the critical line ($\gamma \in \mathbb{R}$), so nonnegative test functions give low-lying zero repulsion while minorants and majorants of $\mathbf{1}_{[-T/(2\pi), T/(2\pi)]}$ give explicit upper and lower bounds on the central zero count
$$N_{\chi^*}\!\left(\frac{T}{\log q^*}\right) := \#\!\left\{\rho = \frac{1}{2} + i\gamma \text{ of } L(s, \chi^*) : |\gamma| \le \frac{T}{\log q^*}\right\}$$
(counted with multiplicity). Note that the mean zero spacing near $\gamma = 0$ is $\frac{2\pi}{\log q^*}$, so the expected zero count in $|\gamma| \le T/\log q^*$ is $T/\pi$.

**Theorem 3 (Conditional GRH Zero Repulsion Beyond $0.630$ Mean Spacings and Simultaneous $0$-vs.-$\ge 2$ Zero Clustering in One Central Box).**
*Assume GRH for Dirichlet $L$-functions. For all sufficiently large $Q$, within the single high-conductor primitive family $q^* \in (Q/(\log Q)^8, Q]$:*
*(a) **Central zero repulsion.** Using the strictly positive quartic witness $g_{\mathrm{rep}}(w) := 1 - \frac{9}{8}(2w)^2 + \frac{7}{24}(2w)^4 \ge \frac{1}{6}$ on $[-\frac{1}{2}, \frac{1}{2}]$ and amplifier $f_{\mathrm{amp}}(u) := 1 - \frac{9}{20}(2u - 1)^2 + \frac{7}{100}(2u - 1)^4$ at $\alpha = \beta = \frac{999}{1000}$, there exists a primitive character $\chi_0^*$ of conductor $q_0^* \in (Q/(\log Q)^8, Q]$ having **zero** nontrivial zeros in*
$$|\gamma| \le \frac{3.96}{\log q_0^*} \qquad \left(\text{i.e., } |\gamma| > 0.63025 \cdot \frac{2\pi}{\log q_0^*}, \text{ a central zero-free window exceeding } 1.2605 \text{ mean spacings}\right). \tag{1.7}$$
*(b) **Simultaneous $\ge 2$-zero clustering inside the same central box.** Using the co-optimized polynomial minorant $\Psi(y) := (A^2 - y^2)|\widehat{h}(y)|^2 / \Psi(0)$ with $h(w) := (1 - 4w^2)(1 - \frac{3}{5}(2w)^2 + \frac{1}{10}(2w)^4) \ge 0$ and the flat Liouville amplifier $c_-(j) = \lambda_{\mathrm{L}}(j)/\sqrt{j\log N}$ ($f \equiv 1$) at $(\alpha, \beta) = (\frac{799}{1000}, \frac{6}{5})$ ($\alpha + \beta = 1.999 < 2$) and $T/\pi = \frac{6}{5}$ ($A = \frac{18}{25}$), there exists a primitive character $\chi_2^*$ of conductor $q_2^* \in (Q/(\log Q)^8, Q]$ having **at least $2$ nontrivial zeros** (counted with multiplicity) in*
$$|\gamma| \le \frac{1.20\pi}{\log q_2^*} < \frac{3.770}{\log q_2^*} < \frac{3.96}{\log q_2^*}. \tag{1.8}$$
*Consequently, under GRH, the single fixed central box $|\gamma| \le 3.96/\log q^*$ (and even $|\gamma| \le 1.20\pi/\log q^*$) simultaneously contains $0$ zeros for some primitive $\chi_0^*$ and $\ge 2$ zeros for another primitive $\chi_2^*$ in $q^* \in (Q/(\log Q)^8, Q]$.*

Finally, coupling Theorem 1 across $\alpha + \beta < 2$ to the Beurling–Selberg–Vaaler extremal minorants and majorants [7, 8] yields simultaneous multi-zero dispersion at moderate $T/\pi$ and reverses the sign of the classical Beurling–Selberg $\pm\frac{1}{2}$ error term at large $T/\pi$.

**Theorem 4 (Amplified Beurling–Selberg–Vaaler Multi-Zero Bounds, Zero-Overshoot Rigidity, and Large-$T$ Sign Reversal).**
*Assume GRH for Dirichlet $L$-functions, and let $Q_0 = Q/(\log Q)^8$.*
*(a) **Moderate-$T$ simultaneous multi-zero gaps.** For all sufficiently large $Q$, within $q^* \in (Q_0, Q]$:*
- *At $T/\pi = 2.10$ (box $|\gamma| \le 2.10\pi/\log q^*$): taking $f_{\mathrm{quad}}(u) = 1 - \frac{2}{5}(2u-1)^2$ with Liouville $c_-$ at $(\alpha, \beta) = (0.65, 1.349)$ yields $\max N_{\chi^*}(2.10\pi/\log q^*) > 2.1048$ (hence **$\ge 3$ zeros**), while positive $c_+$ at $(\alpha, \beta) = (0.60, 1.399)$ yields $\min N_{\chi^*}(2.10\pi/\log q^*) < 1.8459$ (hence **$\le 1$ zero**).*
- *At $T/\pi = 3.00$ (box $|\gamma| \le 3.00\pi/\log q^*$): taking flat $f \equiv 1$ at $(\alpha, \beta) = (0.50, 1.499)$ yields $\max N_{\chi^*}(3.00\pi/\log q^*) > 3.1634$ (hence **$\ge 4$ zeros**) with $c_-$ and $\min N_{\chi^*}(3.00\pi/\log q^*) < 2.7479$ (hence **$\le 2$ zeros**) with $c_+$.*
*(b) **Certified finite-$T$ sign reversal at $T/\pi = 40$.** Taking the endpoint-vanishing bubble amplifier $f_{\mathrm{bub}}(u) = u(1-u)$ at $(\alpha, \beta) = (\frac{3}{50}, \frac{1939}{1000})$ ($\alpha + \beta = 1.999 < 2$), for all sufficiently large $Q$,*
$$\max_{q^* \in (Q_0, Q]} \left(N_{\chi^*}\!\left(\frac{40\pi}{\log q^*}\right) - 40\right) > +0.4735, \qquad \min_{q^* \in (Q_0, Q]} \left(N_{\chi^*}\!\left(\frac{40\pi}{\log q^*}\right) - 40\right) < -0.4746. \tag{1.9}$$
*(c) **Asymptotic sign reversal and Plancherel zero-overshoot rigidity.** For any fixed $\alpha \in (0, 1)$, $\beta \in (0, 2 - \alpha)$, and $f \in C^1([0, 1])$ with $\|f\|_2 > 0$, the amplified Vaaler bounds satisfy*
$$\liminf_{Q \to \infty} \max_{q^* \in (Q_0, Q]} \left(N_{\chi^*}\!\left(\frac{T}{\log q^*}\right) - \frac{T}{\pi}\right) \ge -\frac{1}{\beta} + \frac{1}{\|f\|_2^2}\int_{-\alpha T/\pi}^{\alpha T/\pi} |\widehat{f}(\xi)|^2\,d\xi + O_{\alpha, \beta, f}\!\left(\frac{1}{T}\right) \xrightarrow{T \to \infty} +\left(1 - \frac{1}{\beta}\right), \tag{1.10}$$
$$\limsup_{Q \to \infty} \min_{q^* \in (Q_0, Q]} \left(N_{\chi^*}\!\left(\frac{T}{\log q^*}\right) - \frac{T}{\pi}\right) \le +\frac{1}{\beta} - \frac{1}{\|f\|_2^2}\int_{-\alpha T/\pi}^{\alpha T/\pi} |\widehat{f}(\xi)|^2\,d\xi + O_{\alpha, \beta, f}\!\left(\frac{1}{T}\right) \xrightarrow{T \to \infty} -\left(1 - \frac{1}{\beta}\right). \tag{1.11}$$
*In particular, positive-definiteness of $R_f$ precludes any Wilbraham–Gibbs overshoot above $1 - 1/\beta$, while choosing $\alpha = \varepsilon/2$ and $\beta = 2 - \varepsilon$ reverses the unweighted Beurling–Selberg $\pm\frac{1}{2}$ sign to $\max \ge \frac{T}{\pi} + \frac{1}{2} - \varepsilon$ and $\min \le \frac{T}{\pi} - \frac{1}{2} + \varepsilon$ for every $\varepsilon > 0$ and all $T \ge T_0(\varepsilon)$.*

**Scope disclaimer.** All results in this paper are family-averaged theorems over Dirichlet $L$-functions of large conductor $q^* \in (Q/(\log Q)^8, Q]$. Theorems 1 and 2 are unconditional, while Theorems 3 and 4 are conditional on GRH. None of these results establishes RH for $\zeta(s)$ or GRH for any individual Dirichlet $L$-function.

### Related-Work Comparison and Evidence Layers

| Reference | Family & Weight | Support / Range | Key Bound / Capability | Scope & Distinction from Present Work |
|---|---|---|---|---|
| Hughes–Rudnick [3] | Fixed prime $q$, unweighted | $\beta < 2$ | One-level density (unconditional for complex ordinates; GRH for zero counts) | No amplifier; unweighted Vaaler gives $T/\pi \pm \frac{1}{2}$ with opposite sign; $\ge 2$ zeros only at $T/\pi > 1.500$ |
| Drappeau–Pratt–Radziwiłł [4] | Primitive $q^* \le Q$, unweighted | $\beta < 2 + \frac{50}{1093}$ | Extended unweighted one-level density via Kloosterman sums | Unweighted family (no amplifier $D_c(\chi)$); does not separate upper/lower extreme characters |
| Sugiyama–Suriajaya [5] | Primitive family, $\lvert L(\frac{1}{2},\chi)\rvert^2$-weighted | $\beta \le \frac{1}{3}$ | Unconditional weighted density $1 - (\frac{\sin\pi x}{\pi x})^2$ repelling low zeros | Fixed central-value weight on $[-1/3, 1/3]$; no adjustable amplifier or upper-extreme clustering |
| Zhao [6, Thm. 6] | Fixed modulus $q$, positivity method | Fixed $q$ | Conditional lower bound tending to $0.25$ mean spacing on first zero | Fixed modulus and lower repulsion bound $0.25$ vs. present high-conductor $> 0.63025$ |
| Paper XVII [2] | Fixed prime $q$, bi-quadratic amplifier | $\alpha + \frac{1}{2}\beta = 1$ | Unconditional $\min \le 0.54506 + o(1)$ | Fixed-modulus Schur barrier prevents breaking $\frac{1}{2}$ or $\frac{1}{3}$ |
| Paper XIX [1] | All moduli $q \asymp Q$, smooth bump-projected $c_+$ | $(\alpha, \beta) \in (0, 1)^2$ | Unconditional $\min \le 0.313065 + \varepsilon$; GRH repulsion $> 3.74/\log q^*$ ($> 0.595$) | Requires $C_c^\infty$ bump projection; excludes Liouville/Möbius $c_-$ and $\beta \ge 1$ |
| **Present Paper** | **All moduli $q \asymp Q$, arbitrary $c \in \mathbb{C}^N$ ($c_+, c_-, c_\mu$)** | **$\alpha \in (0, 1), \alpha + \beta < 2$** | **Unconditional $\max > 1.6869$, $\min < 0.3131$, spread $> 1.3739$; GRH $> 0.63025$ repulsion, $0$-vs.-$\ge 2$ in one box, $\pm\frac{1}{2}$ Vaaler reversal** | **Dual-modulus Mellin + Large Sieve eliminates smoothness & $\beta < 1$ barriers** |

We strictly separate three evidence layers throughout:
- **Layer (I) Proved Analytic Theorems:** Theorems 1, 2 (asymptotic framework), 3(a)–3(b) (monotonicity, global minorant inequality, Weil reduction), and 4(a)–4(c) (Vaaler identities, Plancherel rigidity, large-$T$ asymptotics).
- **Layer (II) Rigorous Exact Rational (`fractions.Fraction`) and Interval (`mpmath.iv`, `dps = 60`) Certificates:** Exact rational Rayleigh quotients and verified interval enclosures in Theorems 2, 3(a), 3(b), and 4(a)–(b), independently checked by `tests 05–08` in `verify_paper_xx.py`.
- **Layer (III) Finite-$Q$ Algebraic and Numerical Corroborations:** Direct finite-$Q$ verification of the bijective dual-modulus reparameterization, local Euler factors $H_\ell(s)$, Mellin contour shift on $\operatorname{Re}(s) = \frac{1}{2}$, divisible-modulus Large Sieve, and Table 1 wrap-around cancellation at $(\alpha, \beta) = (0.50, 1.30)$ (`tests 01–04`, replayable via `python3 verify_paper_xx.py`).

---

## 2. High-Conductor Family Setup, Diagonal Normalization, and Prime-Power Reduction

Fix a nonnegative bump $\psi \in C_c^\infty((\frac{1}{2}, 1))$ with $I_0 = \int_0^\infty \psi(x)\,dx > 0$ and $I_1 = \int_0^\infty x\psi(x)\,dx > 0$, and write $\widetilde{\psi}(x) := x\psi(x) \in C_c^\infty((\frac{1}{2}, 1))$. Note that $\psi(q/Q) = 0$ unless $Q/2 < q < Q$. Set $Q_0 := Q/(\log Q)^8$. Throughout, $N = \lfloor Q^\alpha \rfloor < Q/4$ and $P = \lfloor Q^\beta \rfloor$ with fixed $\alpha \in (0, 1)$ and $\beta \in (0, 2 - \alpha)$.

### 2.1. Denominator $\mathcal{N}_Q^{\mathrm{high}}(c; Q_0)$

By orthogonality of all Dirichlet characters modulo $q$, since $N < Q/4 < Q/2$ forces $j \equiv r \pmod q \iff j = r$ for $1 \le j, r \le N$:
$$\mathcal{N}_Q^{\mathrm{all}}(c) := \sum_q \psi\!\left(\frac{q}{Q}\right) \sum_{\chi \bmod q} |D_c(\chi)|^2 = \sum_{j=1}^N |c_j|^2 \sum_{\substack{q \\ (q, j) = 1}} \psi\!\left(\frac{q}{Q}\right) \varphi(q). \tag{2.1}$$

**Lemma 2.1 (Coprime Totient Average and Low-Conductor Denominator Loss).**
*(a) Uniformly for all $1 \le j \le N < Q/4$,*
$$\sum_{\substack{q \\ (q, j) = 1}} \psi\!\left(\frac{q}{Q}\right) \varphi(q) = \frac{6}{\pi^2} I_1 Q^2 \kappa(j) + O_{\epsilon, \psi}\!\left(Q^{1 + \epsilon} \tau(j)\right), \qquad \kappa(j) := \prod_{\ell \mid j} \frac{\ell}{\ell + 1}. \tag{2.2}$$
*(b) Uniformly for every $c \in \mathbb{C}^N$,*
$$\mathcal{N}_Q^{\mathrm{low}}(c; Q_0) := \sum_q \psi\!\left(\frac{q}{Q}\right) \sum_{\substack{\chi \bmod q \\ \operatorname{cond}(\chi) \le Q_0}} |D_c(\chi)|^2 \ll_\psi \left(Q Q_0 + Q N\right) \|c\|_2^2 \ll_\psi \frac{Q^2}{(\log Q)^8} \|c\|_2^2. \tag{2.3}$$
*(c) Consequently, since $\kappa(j) > \varphi(j)/j \gg (\log\log Q)^{-1}$ for all $1 \le j \le Q$,*
$$\mathcal{N}_Q^{\mathrm{high}}(c; Q_0) = \frac{6}{\pi^2} I_1 Q^2 \sum_{j=1}^N \kappa(j) |c_j|^2 + O_{\psi}\!\left(\frac{Q^2}{(\log Q)^8} \|c\|_2^2\right) \gg_\psi \frac{Q^2}{\log\log Q} \|c\|_2^2. \tag{2.4}$$

*Proof.* For (a), write $\varphi(q)\mathbf{1}_{(q, j)=1} = q \sum_{k \mid q}\frac{\mu(k)}{k}\sum_{g \mid (q, j)}\mu(g) = q \sum_{k, g} \frac{\mu(k)\mu(g)}{k}\mathbf{1}_{\operatorname{lcm}(k, g) \mid q}$. By Mellin inversion of $\widetilde{\psi}(q/Q) = (q/Q)\psi(q/Q)$,
$$\sum_{\substack{q \\ (q, j)=1}} \psi\!\left(\frac{q}{Q}\right)\varphi(q) = Q \cdot \frac{1}{2\pi i}\int_{(2)} \mathcal{M}_{\widetilde{\psi}}(s) Q^s \zeta(s) \prod_{\ell \nmid j}(1 - \ell^{-s-1}) \prod_{\ell \mid j}(1 - \ell^{-s})\,ds.$$
Shifting the contour to $\operatorname{Re}(s) = \epsilon > 0$ crosses a simple pole at $s = 1$ with residue $Q \cdot \mathcal{M}_{\widetilde{\psi}}(1) Q \cdot \zeta(2)^{-1} \prod_{\ell \mid j}\frac{1-\ell^{-1}}{1-\ell^{-2}} = \frac{6}{\pi^2} I_1 Q^2 \kappa(j)$, while on $\operatorname{Re}(s) = \epsilon$ we have $|\zeta(\epsilon + it)| \ll (1+|t|)^{1/2}$, $|\mathcal{M}_{\widetilde{\psi}}(\epsilon + it)| \ll_B (1+|t|)^{-B}$, and $\prod_{\ell \mid j}|1-\ell^{-s}| \le \tau(j)$, giving $O_{\epsilon, \psi}(Q^{1+\epsilon}\tau(j))$.

For (b), every character $\chi \bmod q$ with conductor $q^* \le Q_0$ is uniquely induced by a primitive character $\chi^* \bmod q^*$ with $q = q^* d$. Since $Q/2 < q^* d < Q$, partitioning $q^* \sim Q_1$ dyadically ($1 \le Q_1 \le Q_0$) pins $d \in (Q/(4 Q_1), Q/Q_1)$, so the number of $d$ in each dyadic range is $O(Q/Q_1)$. Fixing $d$ outside and applying the Multiplicative Large Sieve [9] to $c_{j, d} := c_j \mathbf{1}_{(j, d)=1}$ yields
$$\mathcal{N}_Q^{\mathrm{low}}(c; Q_0) \ll_\psi \sum_{\substack{Q_1 \le Q_0 \\ \text{dyadic}}} \sum_{\frac{Q}{4 Q_1} < d < \frac{Q}{Q_1}} \sum_{q^* \sim Q_1} \sum_{\chi^* \bmod q^*}^* \left|\sum_{j=1}^N c_{j, d}\chi^*(j)\right|^2 \ll \sum_{\substack{Q_1 \le Q_0 \\ \text{dyadic}}} \frac{Q}{Q_1}\left(Q_1^2 + N\right)\|c\|_2^2 \ll (Q Q_0 + Q N)\|c\|_2^2.$$
Since $Q_0 = Q/(\log Q)^8$ and $N \le Q^\alpha$ with $\alpha < 1$, (2.3) and (2.4) follow. $\square$

### 2.2. Reduction of Weil's Explicit Formula to the Linear Prime Sum

Let $\Phi : \mathbb{R} \to \mathbb{R}$ be even with $\Phi(x) \ll (1 + |x|)^{-2}$ and $\operatorname{supp}(\widehat{\Phi}) \subseteq [-\beta, \beta]$ of bounded variation. For any primitive character $\chi^* \bmod q^*$ with $q^* \in (Q_0, Q]$, Weil's explicit formula [10, Ch. 5] gives
$$W_{\chi^*}(\Phi; Q) = \widehat{\Phi}(0)\frac{\log(q^*/\pi)}{\log Q} - 2\operatorname{Re}\sum_{p \le P} b_p \chi^*(p) - 2\operatorname{Re}\sum_{p \le P^{1/2}} a_p \chi^*(p^2) + O_{\Phi}\!\left(\frac{1}{\log Q}\right), \tag{2.5}$$
where
$$b_p := \frac{\log p}{\sqrt{p}\log Q}\widehat{\Phi}\!\left(\frac{\log p}{\log Q}\right), \qquad a_p := \frac{\log p}{p\log Q}\widehat{\Phi}\!\left(\frac{2\log p}{\log Q}\right),$$
and the $k \ge 3$ prime-power sum $\sum_{p, k \ge 3} \frac{\log p}{p^{k/2}\log Q} \ll (\log Q)^{-1}$ is absorbed into $O_\Phi(1/\log Q)$.

**Lemma 2.2 (Conductor Localization, Primitive-to-Imprimitive Transfer, and Prime-Square Disposal).**
*For every $\chi \bmod q$ with $Q/2 < q < Q$ and conductor $q^* = \operatorname{cond}(\chi) > Q_0 = Q/(\log Q)^8$:*
*(a) $\frac{\log(q^*/\pi)}{\log Q} = 1 + O\!\left(\frac{\log\log Q}{\log Q}\right)$ pointwise.*
*(b) $\left|\sum_{p \le P} b_p (\chi^*(p) - \chi(p))\right| \ll_\Phi \frac{\sqrt{\log\log Q}}{\log Q}$ and $\left|\sum_{p \le P^{1/2}} a_p (\chi^*(p^2) - \chi(p^2))\right| \ll_\Phi \frac{\log\log\log Q}{\log Q}$ pointwise.*
*(c) Uniformly for every $c \in \mathbb{C}^N$ across all $\alpha \in (0, 1)$ and $\beta > 0$:*
$$\mathcal{P}_Q^{(2)}(c) := \sum_q \psi\!\left(\frac{q}{Q}\right) \sum_{\substack{\chi \bmod q \\ \operatorname{cond}(\chi) > Q_0}} |D_c(\chi)|^2 \sum_{p \le P^{1/2}} a_p \chi(p^2) \ll_{\Phi, \psi, \epsilon} \left(\frac{1}{\sqrt{\log Q}} + Q^{\alpha - 1 + \epsilon}\right) Q^2 \|c\|_2^2. \tag{2.6}$$

*Proof.* Part (a) is immediate from $Q/(\log Q)^8 < q^* < Q$. For (b), write $d = q/q^*$. Since $q < Q$ and $q^* > Q/(\log Q)^8$, we have $d < (\log Q)^8$. Now $\chi^*(p) - \chi(p) = \chi^*(p)\mathbf{1}_{p \mid d, \, p \nmid q^*}$, so the discrepancy is supported on prime divisors of $d < (\log Q)^8$. Because the worst-case product of primes $\le (\log Q)^8$ has largest prime $O(\log\log Q)$, we obtain $\sum_{p \mid d}\frac{\log p}{\sqrt{p}} \ll \sqrt{\log\log Q}$ and $\sum_{p \mid d}\frac{\log p}{p} \ll \log\log\log Q$, proving (b).

For (c), write $\mathcal{P}_Q^{(2)}(c) = \mathcal{P}_{Q, \mathrm{all}}^{(2)}(c) - \mathcal{P}_{Q, \mathrm{low}}^{(2)}(c; Q_0)$. Since $\left|\sum_{p \le P^{1/2}} a_p \chi(p^2)\right| \ll_\Phi 1$ pointwise by Mertens' theorem, Lemma 2.1(b) immediately gives $|\mathcal{P}_{Q, \mathrm{low}}^{(2)}(c; Q_0)| \ll_{\Phi, \psi} \mathcal{N}_Q^{\mathrm{low}}(c; Q_0) \ll (\log Q)^{-8} Q^2 \|c\|_2^2$. For the full character sum $\mathcal{P}_{Q, \mathrm{all}}^{(2)}(c)$, orthogonality modulo $q$ yields
$$\mathcal{P}_{Q, \mathrm{all}}^{(2)}(c) = \sum_q \psi\!\left(\frac{q}{Q}\right)\varphi(q) \sum_{\substack{1 \le j, r \le N, \, p \le P^{1/2} \\ (jrp, q) = 1, \, j p^2 \equiv r \pmod q}} c_j \overline{c_r} a_p = \mathcal{P}_{Q, \mathrm{diag}}^{(2)} + \mathcal{P}_{Q, \mathrm{wrap}}^{(2)}.$$
On the diagonal $j p^2 = r$ ($p \le N^{1/2}$), Cauchy–Schwarz in $j$ and then in $p$ gives
$$\left|\mathcal{P}_{Q, \mathrm{diag}}^{(2)}\right| \ll_{\Phi, \psi} Q^2 \sum_{p \le N^{1/2}} \frac{\log p}{p \log Q} \left(\sum_{j \le N/p^2}|c_j|^2\right)^{1/2} \left(\sum_{p^2 \mid r}|c_r|^2\right)^{1/2}$$
$$\le Q^2 \|c\|_2 \left(\sum_{p \le N^{1/2}} \frac{(\log p)^2}{p^2 (\log Q)^2}\right)^{1/2} \left(\sum_{r=1}^N |c_r|^2 \sum_{p^2 \mid r} 1\right)^{1/2} \ll \frac{\sqrt{\log N}}{\log Q} Q^2 \|c\|_2^2 \ll \frac{Q^2 \|c\|_2^2}{\sqrt{\log Q}}.$$
On the off-diagonal $j p^2 \neq r$, each nonzero integer $j p^2 - r$ has $|j p^2 - r| \le N P < Q^2$ and therefore at most $\tau(|j p^2 - r|) \ll_\epsilon Q^\epsilon$ divisors $q \in (Q/2, Q)$. Summing trivially via Cauchy–Schwarz in $j$ and $r$ and $\sum_{p \le P^{1/2}} |a_p| \ll_\Phi 1$ yields
$$\left|\mathcal{P}_{Q, \mathrm{wrap}}^{(2)}\right| \ll_{\Phi, \psi, \epsilon} Q^{1+\epsilon} \left(\sum_{j=1}^N |c_j|\right)\left(\sum_{r=1}^N |c_r|\right)\sum_{p \le P^{1/2}} |a_p| \ll Q^{1+\epsilon} N \|c\|_2^2 = Q^{\alpha - 1 + \epsilon} Q^2 \|c\|_2^2,$$
which decays polynomially for every $\alpha \in (0, 1)$ and every $\beta > 0$. $\square$

By (2.4), (2.5), and Lemma 2.2, proving Theorem 1(a) reduces completely to evaluating the linear prime sum
$$\mathcal{P}_Q^{\mathrm{high}}(c; b; Q_0) := \sum_q \psi\!\left(\frac{q}{Q}\right) \sum_{\substack{\chi \bmod q \\ \operatorname{cond}(\chi) > Q_0}} |D_c(\chi)|^2 \sum_{p \le P} b_p \chi(p) = \mathcal{P}_{Q, \mathrm{diag}}^{\mathrm{all}}(c; b) + S_{\mathrm{wrap}}(c; b) - \mathcal{P}_Q^{\mathrm{low}}(c; b; Q_0), \tag{2.7}$$
where
$$\mathcal{P}_{Q, \mathrm{diag}}^{\mathrm{all}}(c; b) := \sum_{jp \le N} c_j \overline{c_{jp}} b_p \sum_{\substack{q \\ (jp, q) = 1}} \psi\!\left(\frac{q}{Q}\right)\varphi(q) = \frac{6}{\pi^2} I_1 Q^2 \sum_{jp \le N} \kappa(jp) c_j \overline{c_{jp}} b_p + O_{\epsilon, \Phi, \psi}\!\left(Q^{1 + 2\epsilon}\sqrt{\log Q}\|c\|_2^2\right),$$
$$S_{\mathrm{wrap}}(c; b) := \sum_q \psi\!\left(\frac{q}{Q}\right)\varphi(q) \sum_{\substack{1 \le j, r \le N, \, p \le P \\ (r, q) = 1, \, jp \equiv r \pmod q, \, jp \neq r}} c_j \overline{c_r} b_p,$$
and $\mathcal{P}_Q^{\mathrm{low}}(c; b; Q_0)$ is the restriction of the full character sum to $\operatorname{cond}(\chi) \le Q_0$. (In $S_{\mathrm{wrap}}$, note that $jp \equiv r \pmod q$ makes $(jp, q) = 1$ automatically equivalent to $(r, q) = 1$.)

---

## 3. Proof of Theorem 1: Dual-Modulus Engine Across $\alpha + \beta < 2$

The core of Theorem 1 is the following cancellation estimate for $S_{\mathrm{wrap}}(c; b) - \mathcal{P}_Q^{\mathrm{low}}(c; b; Q_0)$.

**Proposition 3.1 (All-Moduli Dual-Modulus Wrap-Around Cancellation).**
*Fix $\alpha \in (0, 1)$, $\beta > 0$ with $\alpha + \beta < 2$, and set $\eta := \min(2 - \alpha - \beta, 1 - \alpha) \in (0, 1)$. Uniformly for every $c \in \mathbb{C}^N$ and any prime weights satisfying $|b_p| \le B \frac{\log p}{\sqrt{p}\log Q}$,*
$$\left|S_{\mathrm{wrap}}(c; b) - \mathcal{P}_Q^{\mathrm{low}}(c; b; Q_0)\right| \ll_{\alpha, \beta, \psi} B \left(\frac{1}{(\log Q)^4} + Q^{-\eta/20}\right) Q^2 \|c\|_2^2. \tag{3.1}$$

We prove Proposition 3.1 in six self-contained steps. Throughout, set $\delta := \frac{\eta}{10} \in (0, \frac{1}{10})$ and $\epsilon := \frac{\delta}{100} < 10^{-3}$.

### Step 1: Dyadic Decomposition, Automatic Exclusion of $p \mid r$, and Intermediate Conductors

First note that if $p \mid r$ and $jp - r = mq$ with $(r, q) = 1$, $q > Q/2$, and $j \le N < Q/4$, then $p \mid mq$ and $(p, q) = 1$ force $p \mid m$; writing $m = p m'$ ($m' \ge 1$) yields $j - r/p = m' q \ge q > Q/2$, contradicting $j \le N < Q/4$. Similarly, $jp < r$ forces $0 < r - jp < N < Q/2 < q$, so no $q \in (Q/2, Q)$ can divide $jp - r$. Hence **every** nonzero summand in $S_{\mathrm{wrap}}(c; b)$ automatically satisfies
$$jp - r > \frac{Q}{2} \qquad \text{and} \qquad p \nmid r. \tag{3.2}$$

Partition $j \sim J$, $r \sim R$, $p \sim P_0$ (meaning $J \le j < 2J$, etc.) into $O((\log Q)^3)$ dyadic blocks with $1 \le J, R \le N$ and $2 \le P_0 \le P$, and write $S_{\mathrm{wrap}} = \sum_{J, R, P_0} S_{\mathrm{wrap}}(J, R, P_0)$ and $\mathcal{P}_Q^{\mathrm{low}} = \sum_{J, R, P_0} \mathcal{P}_Q^{\mathrm{low}}(J, R, P_0; Q_0)$. For each block, define the **dyadic-adaptive conductor seam**
$$Q_2 = Q_2(J, R, P_0) := \max\!\left(1,\; \frac{\sqrt{J R P_0}}{Q}\, Q^\delta\right). \tag{3.3}$$
Note that $Q_2 \le \max(1, Q^{\alpha + \beta/2 - 1 + \delta}) \le Q^{1/2 + \delta} \ll Q_0$ because $\alpha < 1$ and $\alpha + \beta < 2$ imply $\alpha + \beta/2 - 1 < \frac{1}{2}$.

On every dyadic block $(J, R, P_0)$, we first dispose of the diagonal $jp = r$ inside $\mathcal{P}_Q^{\mathrm{low}}(J, R, P_0; Q_0)$ and the intermediate conductors $Q_2 < q^* \le Q_0$:
1. **Diagonal of $\mathcal{P}_Q^{\mathrm{low}}$:** Summing over all $q^* \le Q_0$ and $d \in (Q/(2q^*), Q/q^*)$, the total number of induced characters is $\le \sum_{q^* \le Q_0} \varphi^*(q^*) \cdot (Q/q^*) \le Q Q_0 = Q^2/(\log Q)^8$. By Cauchy–Schwarz in $(j, p)$,
   $$\sum_{jp \le N} |c_j||c_{jp}||b_p| \le B \left(\sum_{p \le N}\frac{(\log p)^2}{p(\log Q)^2}\sum_{j \le N/p}|c_j|^2\right)^{1/2}\left(\sum_{r \le N}\omega(r)|c_r|^2\right)^{1/2} \ll B \sqrt{\log Q}\, \|c\|_2^2,$$
   so the entire diagonal contribution of $\mathcal{P}_Q^{\mathrm{low}}(c; b; Q_0)$ is $O(B (\log Q)^{-7.5} Q^2 \|c\|_2^2)$.
2. **Intermediate conductors $S_{\mathrm{mid}}(J, R, P_0)$ ($Q_2 < q^* \le Q_0$):** Partition $q^* \sim Q_1 \in (Q_2, Q_0]$ dyadically. For each fixed $d \in (Q/(4Q_1), Q/Q_1)$, group $n = jp$ into $a_{J,P_0,d}(n) := \sum_{jp = n, \, j \sim J, \, p \sim P_0, \, (jp, d)=1} c_j b_p$ on $n < 4 J P_0$. Because $p$ is prime, each $n$ has at most $\omega(n) \ll \log Q$ representations $n = jp$, so Cauchy–Schwarz gives
   $$\|a_{J, P_0, d}\|_2^2 \ll (\log Q) \sum_{j \sim J} |c_j|^2 \sum_{p \sim P_0} |b_p|^2 \ll B^2 \|c_J\|_2^2.$$
   Applying Cauchy–Schwarz and the Multiplicative Large Sieve [9] in $(q^*, \chi^*)$ for each fixed $d$ yields
   $$\left|S_{\mathrm{mid}}(J, R, P_0)\right| \ll_\psi B \sum_{\substack{Q_2 < Q_1 \le Q_0 \\ \text{dyadic}}} \frac{Q}{Q_1}\sqrt{(Q_1^2 + J P_0)(Q_1^2 + R)}\,\|c_J\|_2 \|c_R\|_2$$
   $$\ll B \left(\frac{Q_0}{Q} + (\log Q)\left(\frac{\sqrt{J P_0}}{Q} + \frac{\sqrt{R}}{Q} + \frac{\sqrt{J R P_0}}{Q \cdot Q_2}\right)\right) Q^2 \|c_J\|_2 \|c_R\|_2.$$
   By (3.3), $\frac{\sqrt{J R P_0}}{Q \cdot Q_2} \le Q^{-\delta}$, while $\frac{\sqrt{J P_0}}{Q} \le Q^{(\alpha+\beta-2)/2} \le Q^{-\eta/2}$, $\frac{\sqrt{R}}{Q} \le Q^{\alpha/2 - 1} < Q^{-1/2}$, and $\frac{Q_0}{Q} = (\log Q)^{-8}$. Summing over $O((\log Q)^3)$ dyadic blocks gives $O(B((\log Q)^{-5} + Q^{-\delta}\log Q) Q^2 \|c\|_2^2)$.
3. **Low-conductor $p \mid r$ exclusion:** In the remaining low-conductor sum $\mathcal{P}_Q^{\mathrm{low}}(J, R, P_0; Q_2)$ ($q^* \le Q_2$), the subset of terms with $p \mid r$ satisfies $r = p r'$ ($p \le 2R \le 2N$, $r' \sim R/p$) and $\chi^*(jp)\overline{\chi^*}(p r') = \mathbf{1}_{(p, q^*)=1}\chi^*(j)\overline{\chi^*}(r')$. Fixing $d \sim Q/Q_1$ and $p \sim P_0 \le 2N$ and applying Cauchy–Schwarz + Large Sieve in $(q^*, \chi^*)$ followed by Cauchy–Schwarz in $p$ gives
   $$\left|\mathcal{P}_{Q, \, p \mid r}^{\mathrm{low}}(J, R, P_0; Q_2)\right| \ll_{\psi} B (\log Q)^{3/2} \sum_{\substack{Q_1 \le Q_2 \\ \text{dyadic}}} \frac{Q}{Q_1}(Q_1^2 + N)\|c\|_2^2 \ll B (\log Q)^{5/2} \left(\frac{Q_2}{Q} + Q^{\alpha - 1}\right) Q^2 \|c\|_2^2.$$
4. **Small-product blocks $J P_0 \le 4 Q$:** Whenever $J P_0 \le 4 Q$, we have $\frac{\sqrt{J R P_0}}{Q} Q^\delta \le 2 Q^{-(1-\alpha)/2 + \delta} < 1$, so **$Q_2(J, R, P_0) = 1$** (only $q^* = 1$, $\chi^* = \chi_0$). In this case, the trivial triangle inequality already bounds $\mathcal{P}_Q^{\mathrm{low}}(J, R, P_0; 1)$ by
   $$\left|\mathcal{P}_Q^{\mathrm{low}}(J, R, P_0; 1)\right| \ll_\psi Q \sum_{j \sim J}|c_j| \sum_{r \sim R}|c_r| \sum_{p \sim P_0}|b_p| \ll B Q \sqrt{J R P_0}\,\|c\|_2^2 \ll B Q^{2 - (1-\alpha)/2}\|c\|_2^2.$$
   Likewise, on blocks with $J P_0 \le 4Q$ and $4 J P_0 > Q/2$ (the only small-product blocks where $S_{\mathrm{wrap}}$ is nonempty), Steps 2–5 below will show $|S_{\mathrm{wrap}}(J, R, P_0)| \ll B Q^{2 - (1-\alpha)/2 + 2\delta}\|c\|_2^2$ directly, without needing any cancellation between $S_{\mathrm{wrap}}$ and $\mathcal{P}_Q^{\mathrm{low}}$.
5. **Large-product blocks $J P_0 > 4 Q$:** On every block with $J P_0 > 4 Q$, since $r < 2R \le 2N < Q/2$, every triple $(j, r, p)$ in the block **automatically** satisfies $jp - r > 4Q - Q/2 > Q/2$ and $jp \neq r$. Thus there is zero boundary cutoff between $S_{\mathrm{wrap}}(J, R, P_0)$ and $\mathcal{P}_{Q, \, p \nmid r}^{\mathrm{low}}(J, R, P_0; Q_2)$!

### Step 2: Bijective Dual-Modulus Reparameterization and Exact $k \le K_*$ Extension

Fix a dyadic block $(J, R, P_0)$ with $4 J P_0 > Q/2$ (hence $M := J P_0 / Q > \frac{1}{8}$). In $S_{\mathrm{wrap}}(J, R, P_0)$, write $jp - r = m q$ ($m \ge 1$, $q \in (Q/2, Q)$) and expand $\varphi(q)\mathbf{1}_{(r, q)=1} = q \sum_{k \mid q}\frac{\mu(k)}{k} \sum_{g \mid (r, q)}\mu(g)$. Setting $k_1 := k/\gcd(k, g)$ (so $\operatorname{lcm}(k, g) = g k_1 \mid q$), the divisibility $g k_1 \mid q = (jp - r)/m$ is equivalent to $m g k_1 \mid (jp - r)$. Define
$$u := \gcd\!\left(\frac{r}{g},\, m k_1\right), \qquad v := g u, \qquad j_2 := \frac{j}{v}, \qquad r_2 := \frac{r}{v}, \qquad M_1 := \frac{m k_1}{u}, \qquad A := j_2 r_2 p.$$
Since $g \mid r$ and $g \mid (jp - r)$ with $p \nmid r$ (hence $(g, p) = 1$), we have $g \mid j$; likewise $u \mid (r/g)$ and $u \mid m k_1 \mid (jp/g - r/g)$ with $(u, p) = 1$ (again since $p \nmid r$) force $u \mid (j/g)$. Thus $v = gu \mid \gcd(j, r)$, and $\gcd(r_2, M_1) = 1$. Moreover, $M_1 \mid (j_2 p - r_2)$ immediately implies $(j_2 p, M_1) = (r_2, M_1) = 1$, hence $(M_1, A) = 1$. Conversely, any tuple $(v, g, u, k, m, M_1)$ with $v = gu \mid (j, r)$, $k_1 = k/\gcd(k, g)$, $m k_1 = u M_1$, $(M_1, A) = 1$, and $M_1 \mid (j_2 p - r_2)$ uniquely recovers $q = \frac{jp - r}{m} = g k_1 \cdot \frac{j_2 p - r_2}{M_1}$ with $g \mid (r, q)$ and $k \mid g k_1 \mid q$.

Crucially, because $k \mid g k_1 \mid q = \frac{jp - r}{m}$ whenever $M_1 \mid (j_2 p - r_2)$, any summand with $k > Q$ satisfies $\frac{jp - r}{m} \ge k > Q$ and therefore has $\widetilde{\psi}\!\left(\frac{jp - r}{m Q}\right) = 0$ identically. Hence, for **$K_* := Q^{10}$** (or any $K_* \ge Q$), we have the exact identity
$$S_{\mathrm{wrap}}(J, R, P_0) = Q \sum_{\substack{j \sim J, \, r \sim R, \, p \sim P_0 \\ jp - r > Q/2, \, p \nmid r}} c_j \overline{c_r} b_p \sum_{v \mid (j, r)} \sum_{gu = v} \mu(g) \sum_{1 \le k \le K_*} \frac{\mu(k)}{k} \sum_{\substack{m \ge 1, \, M_1 = m k_1 / u \in \mathbb{Z} \\ (M_1, A) = 1, \, M_1 \mid (j_2 p - r_2)}} \widetilde{\psi}\!\left(\frac{jp - r}{m Q}\right). \tag{3.4}$$
Expanding $\mathbf{1}_{M_1 \mid (j_2 p - r_2)} = \frac{1}{\varphi(M_1)} \sum_{q_1 \mid M_1} \sum_{\eta^* \bmod q_1}^* \eta^*(j_2 p)\overline{\eta^*}(r_2)$ (valid identically since $(M_1, A) = 1$) and splitting the conductor $q_1 \mid M_1$ at the dyadic seam $Q_2 = Q_2(J, R, P_0)$ gives
$$S_{\mathrm{wrap}}(J, R, P_0) = S_{\mathrm{wrap, low}}^{(k \le K_*)} + S_{\mathrm{wrap, high}}^{(k \le K_*)}. \tag{3.5}$$

### Step 3: Divisible-Modulus Large Sieve and High-Conductor Dual-Modulus Bound ($q_1 > Q_2$)

We first record the four-line divisible-modulus Large Sieve inequality needed for $k_2 \mid q_1$.

**Lemma 3.2 (Divisible-Modulus Multiplicative Large Sieve).**
*For any positive integers $k_2, X, Y$ and any complex sequence $(a_n)_{n=1}^Y$,*
$$\sum_{\substack{1 \le q \le X \\ k_2 \mid q}} \sum_{\eta^* \bmod q}^* \left|\sum_{n=1}^Y a_n \eta^*(n)\right|^2 \le \left(Y - 1 + \frac{X^2}{k_2}\right) \sum_{n=1}^Y |a_n|^2. \tag{3.6}$$

*Proof.* By Gauss sums, $\sum_{n=1}^Y a_n \eta^*(n) = \frac{1}{\tau(\overline{\eta^*})} \sum_{b \bmod q}^* \overline{\eta^*}(b) S(b/q)$ where $S(\theta) := \sum_{n=1}^Y a_n e(n\theta)$ and $|\tau(\overline{\eta^*})| = \sqrt{q}$. Summing over all $\eta^* \bmod q$ and applying character orthogonality modulo $q$ gives $\sum_{\eta^* \bmod q}^* |\sum_{n=1}^Y a_n \eta^*(n)|^2 \le \frac{\varphi(q)}{q} \sum_{b \bmod q}^* |S(b/q)|^2 \le \sum_{b \bmod q}^* |S(b/q)|^2$. The distinct reduced fractions $b/q$ with $q \le X$ and $k_2 \mid q$ are separated modulo $1$ by at least $\min_{q, q'} \left|\frac{b}{q} - \frac{b'}{q'}\right| \ge \frac{k_2}{X^2}$ (since $k_2 \mid \gcd(q, q') \implies |b q' - b' q| \ge k_2$ whenever $b/q \neq b'/q'$). The Montgomery–Vaughan additive Large Sieve [9] with spacing $\Delta = k_2/X^2$ immediately yields $(Y - 1 + \Delta^{-1})\|a\|_2^2 = (Y - 1 + X^2/k_2)\|a\|_2^2$. $\square$

We now bound $S_{\mathrm{wrap, high}}^{(k \le K_*)}$ ($q_1 > Q_2$). Write $M_1 = q_1 d_1$, so $m = \frac{u d_1 q_1}{k_1} \asymp M = J P_0 / Q$. Fixing $(g, u, k, d_1)$ on the outside (with $v = gu \le \min(2J, 2R)$ and $k \le K_* = Q^{10}$), the integrality $k_1 \mid u d_1 q_1$ is equivalent to $k_2 \mid q_1$ with $k_2 := k_1 / \gcd(k_1, u d_1)$, and the support of $\widetilde{\psi}$ pins $q_1$ to the dyadic range
$$q_1 \asymp X := \frac{M k_1}{u d_1} > Q_2 \qquad \Longrightarrow \qquad d_1 \ll \frac{M k_1}{u Q_2}.$$
To separate $q_1$ from $(j_2, r_2, p)$ inside $\widetilde{\psi}\!\left(\frac{v j_2 p - v r_2}{m Q}\right)$, note that $\frac{v r_2}{m Q} \le \frac{2R}{Q/2} \le 4 Q^{\alpha - 1}$. Expanding in Taylor series to order $L_0 := \lceil 30/(1 - \alpha) \rceil$ gives
$$\widetilde{\psi}\!\left(\frac{v j_2 p - v r_2}{m Q}\right) = \sum_{\ell = 0}^{L_0} \frac{(-1)^\ell}{\ell!}\left(\frac{v r_2}{m Q}\right)^\ell \widetilde{\psi}^{(\ell)}\!\left(\frac{v j_2 p}{m Q}\right) + O_{\alpha, \psi}\!\left(Q^{-30}\right).$$
The Taylor remainder is $O(Q^{-15}\|c\|_2^2)$ even under the trivial triangle inequality over $k \le K_* = Q^{10}$. For each $0 \le \ell \le L_0$, Mellin inversion along $\operatorname{Re}(s) = 0$ writes $\widetilde{\psi}^{(\ell)}(x) = \frac{1}{2\pi}\int_{-\infty}^\infty \mathcal{M}_\ell(it) x^{-it}\,dt$ with $\int |\mathcal{M}_\ell(it)|\,dt \ll_{\ell, \psi} 1$, separating
$$\left(\frac{v r_2}{m Q}\right)^\ell \left(\frac{v j_2 p}{m Q}\right)^{-it} = \left(\frac{v}{Q}\right)^{\ell - it}\left(\frac{u d_1}{k_1}\right)^{-\ell + it} \cdot q_1^{-\ell + it} \cdot (j_2 p)^{-it} \cdot r_2^\ell.$$
Since $(A, M_1) = 1$ with $\eta^* \bmod q_1$ enforces $(A, q_1) = 1$, the remaining coprimality $(j_2 r_2 p, d_1) = 1$ splits cleanly into $\mathbf{1}_{(j_2 p, d_1)=1}\mathbf{1}_{(r_2, d_1)=1}$ because $d_1$ is fixed outside. Grouping $n = j_2 p \ll Y_1 := J P_0 / v$ with $\ell^2$-norm squared $\ll B^2 \sum_{j_2 \sim J/v} |c_{v j_2}|^2$, keeping $r_2 \sim Y_2 := R/v$ with $\ell^2$-norm squared $\sum_{r_2 \sim R/v}|c_{v r_2}|^2$, noting $|q_1^{-\ell + it}| \ll X^{-\ell}$ and $\frac{1}{\varphi(q_1 d_1)} \ll \frac{\log\log(Q^{15})}{X d_1} = \frac{u \log\log Q}{M k_1}$, and applying Cauchy–Schwarz and Lemma 3.2 gives
$$\left|S_{\mathrm{wrap, high}}^{(k \le K_*)}\right| \ll_{\alpha, \psi} B (\log\log Q) \sum_{v \le \min(2J, 2R)} \left(\sum_{v \mid j}|c_j|^2\right)^{1/2}\left(\sum_{v \mid r}|c_r|^2\right)^{1/2} \sum_{gu = v} \sum_{k \le K_*} \sum_{d_1 \ll \frac{M k_1}{u Q_2}} \frac{Q u}{k M k_1} \sqrt{\left(Y_1 + \frac{X^2}{k_2}\right)\left(Y_2 + \frac{X^2}{k_2}\right)}.$$
Expanding the square root into its four cross terms—using $k = \gcd(k, g) k_1$, $k_2 = k_1 / w_0$ with $w_0 := \gcd(k_1, u d_1) = w_1 w_2$ ($w_1 \mid u$, $w_2 \mid d_1$, $k_1 = w_1 w_2 k_1'$, $d_1 = w_2 d_1'$), and $\log K_* = 10 \log Q$—yields:
- **Term A ($\sqrt{Y_1 Y_2} = \frac{\sqrt{J R P_0}}{gu}$):** Summing over $d_1 \ll \frac{M k_1}{u Q_2}$ and $k \le K_*$ gives
  $$\sum_{k \le K_*} \frac{Q \sqrt{J R P_0}}{g k M k_1}\cdot \frac{M k_1}{u Q_2} \ll \frac{Q \sqrt{J R P_0}}{v Q_2} \log Q \le \frac{Q^{2 - \delta}\log Q}{v}.$$
- **Term B ($\sqrt{Y_1 X^2 / k_2} = \sqrt{\frac{J P_0}{gu}} \frac{M k_1 \sqrt{w_0}}{u d_1 \sqrt{k_1}}$):** The coefficient simplifies to
  $$\frac{Q \sqrt{J P_0}}{\sqrt{v} \, \gcd(k, g) w_1 w_2^2 (k_1')^{3/2} d_1'},$$
  whose sum over $g' \mid g$, $w_1 \mid u$, $w_2 \ge 1$, $k_1' \le K_*$, and $d_1' \le M K_*$ converges to $O\big(\frac{\tau(g)\tau(u)}{\sqrt{v}} Q \sqrt{J P_0} \log Q\big)$.
- **Term C ($\sqrt{Y_2 X^2 / k_2}$):** Identically $O\big(\frac{\tau(g)\tau(u)}{\sqrt{v}} Q \sqrt{R} \log Q\big)$.
- **Term D ($X^2 / k_2 = \frac{M^2 k_1 w_0}{u^2 d_1^2}$):** The factor $k_1$ cancels against the denominator:
  $$\frac{Q u}{k M k_1} \cdot \frac{M^2 k_1 w_0}{u^2 d_1^2} = \frac{Q M}{\gcd(k, g) u k_1' w_2^2 (d_1')^2}.$$
  Summing over $g' \mid g$, $w_1 \mid u$, $w_2 \ge 1$, $d_1' \ge 1$, and $k_1' \le K_*$ converges with **only a logarithmic dependence on $K_*$**: $O\big(\frac{\tau(g)\tau(u)}{u} Q M \log Q\big)$.

Finally, applying AM–GM to $\left(\sum_{v \mid j}|c_j|^2\right)^{1/2}\left(\sum_{v \mid r}|c_r|^2\right)^{1/2} \le \frac{1}{2}\sum_{v \mid j}|c_j|^2 + \frac{1}{2}\sum_{v \mid r}|c_r|^2$ and using $\sum_{v \mid n}\sum_{gu = v}\tau(g)\tau(u) \ll_\epsilon Q^\epsilon$ (requiring no pointwise bound on $|c_j|$!), all four terms sum to
$$\left|S_{\mathrm{wrap, high}}^{(k \le K_*)}\right| \ll_{\alpha, \psi, \epsilon} B Q^{2\epsilon}\left(Q^{-\delta} + Q^{(\alpha+\beta-2)/2} + Q^{\alpha/2 - 1} + Q^{\alpha + \beta - 2}\right) Q^2 \|c\|_2^2 \ll B Q^{-\delta + 2\epsilon} Q^2 \|c\|_2^2. \tag{3.7}$$

### Step 4: Exact Local Euler Product $Z(s; A, v, q_1)$ and Algebraic $v > 1$ Residue Cancellation

We now turn to $S_{\mathrm{wrap, low}}^{(k \le K_*)}$ ($q_1 \le Q_2$). Extending the $k$-sum from $k \le K_* = Q^{10}$ to all $k \ge 1$ introduces a tail $k > K_*$ bounded for each $(j, r, p, v, q_1)$ by $O_\epsilon(Q^\epsilon (v/(MQ) + g/(q_1 Q)) \cdot Q/K_*) = O(Q^{-8})$, which even after summing trivially over all $(j, r, p, v, q_1, \eta^*)$ contributes $O(B Q^{-4}\|c\|_2^2)$. Thus
$$S_{\mathrm{wrap, low}}^{(k \le K_*)} = Q \sum_{\substack{j \sim J, \, r \sim R, \, p \sim P_0 \\ jp - r > Q/2, \, p \nmid r}} c_j \overline{c_r} b_p \sum_{v \mid (j, r)} \sum_{\substack{q_1 \le Q_2 \\ (q_1, A) = 1}} \sum_{\eta^* \bmod q_1}^* \eta^*(j_2 p)\overline{\eta^*}(r_2)\, W(j, r, p; v, q_1) + O(B Q^{-4}\|c\|_2^2),$$
where the completed weight is
$$W(j, r, p; v, q_1) := \sum_{gu = v} \mu(g) \sum_{k = 1}^\infty \frac{\mu(k)}{k} \sum_{\substack{m \ge 1, \, d_1 \ge 1 \\ m k_1 = u q_1 d_1, \, (A, d_1) = 1}} \frac{1}{\varphi(q_1 d_1)} \widetilde{\psi}\!\left(\frac{jp - r}{m Q}\right). \tag{3.8}$$

**Lemma 3.3 (Mellin Inversion, Closed-Form Local Euler Factors, and Exact $v > 1$ Annihilation).**
*For every $(j, r, p)$ with $jp - r > Q/2$, every $v \mid (j, r)$, and every $q_1 \ge 1$ with $(q_1, A) = 1$,*
$$W(j, r, p; v, q_1) = \frac{1}{2\pi i}\int_{(-1)} \mathcal{M}_{\widetilde{\psi}}(s)\left(\frac{jp - r}{Q}\right)^{-s} Z(s; A, v, q_1)\,ds, \tag{3.9}$$
*where $\mathcal{M}_{\widetilde{\psi}}(s) := \int_0^\infty \widetilde{\psi}(x) x^{s-1}\,dx$ (so $\mathcal{M}_{\widetilde{\psi}}(0) = \int_0^\infty \psi(x)\,dx = I_0$) and*
$$Z(s; A, v, q_1) := \sum_{gu = v} \mu(g) \sum_{k=1}^\infty \frac{\mu(k)}{k} \sum_{\substack{m, d_1 \ge 1 \\ m k_1 = u q_1 d_1, \, (A, d_1) = 1}} \frac{m^s}{\varphi(q_1 d_1)} = \zeta(1 - s) \prod_{\ell} H_\ell(s; a_\ell, c_\ell, \mathbf{1}_{\ell \mid A}), \tag{3.10}$$
*with $a_\ell := v_\ell(v)$ and $c_\ell := v_\ell(q_1)$ (note $c_\ell = 0$ whenever $\ell \mid A$). Specifically, every local factor $H_\ell(s) := H_\ell(s; a, c, \mathbf{1}_{\ell \mid A})$ takes the exact closed form:*
1. *(Generic, $a = 0, c = 0, \ell \nmid A$):* $H_\ell^{\mathrm{gen}}(s) = 1 + \frac{\ell^{s - 2} - \ell^{-2}}{1 - \ell^{-1}}$.
2. *($a = 0, c = 0, \ell \mid A$):* $H_\ell(s) = 1 - \ell^{s - 1}$.
3. *($a = 0, c \ge 1$, hence $\ell \nmid A$):* $H_\ell(s) = \frac{\ell^{c s}(1 - \ell^{-1 - s})}{\varphi(\ell^c)}$.
4. *($a \ge 1$):*
   $$H_\ell(s) = \begin{cases} \ell^{(a - 1)s}(\ell^s - 1)(1 - \ell^{s - 1}) & \text{if } c = 0, \, \ell \mid A, \\ \ell^{(a - 1)s}(\ell^s - 1)\!\left(1 + \frac{\ell^{s - 2}}{1 - \ell^{-1}}\right) & \text{if } c = 0, \, \ell \nmid A, \\ \frac{\ell^{(a - 1 + c)s}(\ell^s - 1)}{\varphi(\ell^c)} & \text{if } c \ge 1. \end{cases} \tag{3.11}$$
*Consequently, $Z(s; A, v, q_1)$ extends meromorphically to $\operatorname{Re}(s) < 1$ with at most a simple pole at $s = 0$, whose residue satisfies:*
- *If $v > 1$, then $a_\ell \ge 1$ for at least one prime $\ell \mid v$, forcing $H_\ell(0) = 0$ identically and therefore $\operatorname{Res}_{s = 0}\!\left[\mathcal{M}_{\widetilde{\psi}}(s)\left(\frac{jp-r}{Q}\right)^{-s} Z(s; A, v, q_1)\right] = 0$.*
- *If $v = 1$, then $\operatorname{Res}_{s = 0}\!\left[\mathcal{M}_{\widetilde{\psi}}(s)\left(\frac{jp-r}{Q}\right)^{-s} Z(s; A, 1, q_1)\right] = -\frac{I_0}{q_1}\frac{\varphi(A)}{A}$ (which adds $+\frac{I_0}{q_1}\frac{\varphi(jrp)}{jrp}$ upon shifting the contour rightward from $\operatorname{Re}(s) = -1$ to $\operatorname{Re}(s) = \frac{1}{2}$).*

*Proof.* Substituting $\widetilde{\psi}((jp-r)/(mQ)) = \frac{1}{2\pi i}\int_{(-1)} \mathcal{M}_{\widetilde{\psi}}(s) \left(\frac{jp-r}{Q}\right)^{-s} m^s\,ds$ yields (3.9) by absolute convergence for $\operatorname{Re}(s) < 0$. Because $g, u, k, d_1, \mu, \varphi$, and the condition $m k_1 = u q_1 d_1$ are multiplicative across primes $\ell$, $Z(s; A, v, q_1)$ factors as $\prod_\ell Z_\ell(s)$, where $m_\ell = \ell^{u_\ell + c + d_\ell - k_{1,\ell}}$ with $g_\ell \in \{0, 1\}$, $g_\ell \le a$, $u_\ell = a - g_\ell$, $k_\ell \in \{0, 1\}$, $k_{1, \ell} = \max(0, k_\ell - g_\ell)$, and $d_\ell \ge 0$ ($d_\ell = 0$ if $\ell \mid A$) subject to $u_\ell + c + d_\ell \ge k_{1, \ell}$.

Separating $d_\ell = 0$ and $d_\ell \ge 1$ (summing the geometric series $\sum_{d_\ell \ge 1} \ell^{d_\ell(s - 1)} = \frac{\ell^{s - 1}}{1 - \ell^{s - 1}}$ when $\ell \nmid A$) and multiplying by $(1 - \ell^{s - 1})$ to factor out $\zeta(1 - s) = \prod_\ell (1 - \ell^{s - 1})^{-1}$ produces $H_\ell(s) = (1 - \ell^{s - 1}) Z_\ell(s)$. For $a \ge 1$, both $g_\ell = 0$ ($u_\ell = a$, $k_{1, \ell} = k_\ell$) and $g_\ell = 1$ ($u_\ell = a - 1$, $k_{1, \ell} = 0$) occur; summing over $k_\ell \in \{0, 1\}$ gives the exact **algebraic cancellation identity**
$$\underbrace{\ell^{a s}\!\left(1 - \ell^{-1 - s}\right)}_{g_\ell = 0} - \underbrace{\ell^{(a - 1)s}\!\left(1 - \ell^{-1}\right)}_{g_\ell = 1} = \ell^{(a - 1)s}\left(\ell^s - \ell^{-1} - 1 + \ell^{-1}\right) = \ell^{(a - 1)s}(\ell^s - 1), \tag{3.12}$$
which immediately gives all three subcases of (3.11) and vanishes identically at $s = 0$. For $a = 0$, only $g_\ell = 0$ occurs; elementary summation over $k_\ell \in \{0, 1\}$ and $d_\ell \ge 0$ gives cases 1–3. At $s = 0$, $\operatorname{Res}_{s = 0} \zeta(1 - s) = -1$, while for $v = 1$ we have $H_\ell^{\mathrm{gen}}(0) = 1$, $H_\ell(0) = 1 - \ell^{-1}$ for $\ell \mid A$, and $H_\ell(0) = \frac{1 - \ell^{-1}}{\varphi(\ell^c)} = \ell^{-c}$ for $\ell^c \| q_1$, so $\prod_\ell H_\ell(0) = \frac{1}{q_1}\frac{\varphi(A)}{A}$. Since shifting rightward crosses $s = 0$ in the negative orientation, the pole contributes $+\frac{I_0}{q_1}\frac{\varphi(A)}{A}$. $\square$

### Step 5: Exact Pole-to-Pole Cancellation with $\mathcal{P}_Q^{\mathrm{low}}(Q_2)$ and Shifted-Contour Bounds

Shift the contour in (3.9) rightward from $\operatorname{Re}(s) = -1$ to the critical line **$\operatorname{Re}(s) = \frac{1}{2}$**. By Lemma 3.3, this yields
$$S_{\mathrm{wrap, low}}^{(k \le K_*)} = S_{\mathrm{res}}(J, R, P_0; Q_2) + S_{\mathrm{wrap, low}}^{\mathrm{cont}}(J, R, P_0; Q_2) + O(B Q^{-4}\|c\|_2^2),$$
where the residue term ($v = 1$ only!) is
$$S_{\mathrm{res}}(J, R, P_0; Q_2) = Q I_0 \sum_{\substack{j \sim J, \, r \sim R, \, p \sim P_0 \\ jp - r > Q/2, \, p \nmid r}} c_j \overline{c_r} b_p \frac{\varphi(jrp)}{jrp} \sum_{\substack{q_1 \le Q_2 \\ (q_1, jrp) = 1}} \frac{1}{q_1} \sum_{\eta^* \bmod q_1}^* \eta^*(jp)\overline{\eta^*}(r). \tag{3.13}$$

**Cancellation on large-product blocks $J P_0 > 4 Q$.** Recall from Step 1 that on every block with $J P_0 > 4 Q$, $jp - r > Q/2$ holds automatically for every $(j, r, p)$ in the block. Compare (3.13) with $\mathcal{P}_{Q, \, p \nmid r}^{\mathrm{low}}(J, R, P_0; Q_2)$:
$$\mathcal{P}_{Q, \, p \nmid r}^{\mathrm{low}}(J, R, P_0; Q_2) = \sum_{\substack{j \sim J, \, r \sim R, \, p \sim P_0 \\ p \nmid r}} c_j \overline{c_r} b_p \sum_{\substack{q^* \le Q_2 \\ (q^*, jrp) = 1}} \sum_{\chi^* \bmod q^*}^* \chi^*(jp)\overline{\chi^*}(r) \sum_{\substack{d \ge 1 \\ (jrp, d) = 1}} \psi\!\left(\frac{q^* d}{Q}\right).$$
By Mellin inversion of $\psi(x)$ (with $\widehat{\psi}_{\mathrm{M}}(s) := \int_0^\infty \psi(x) x^{s-1}\,dx$, $\widehat{\psi}_{\mathrm{M}}(1) = I_0$),
$$\sum_{\substack{d \ge 1 \\ (jrp, d) = 1}} \psi\!\left(\frac{q^* d}{Q}\right) = \frac{1}{2\pi i}\int_{(2)} \widehat{\psi}_{\mathrm{M}}(s) \left(\frac{Q}{q^*}\right)^s \zeta(s) \prod_{\ell \mid jrp}(1 - \ell^{-s})\,ds.$$
Shifting the contour to $\operatorname{Re}(s) = \sigma_0 := \frac{1}{100}$ crosses a simple pole at $s = 1$ with residue $\frac{Q I_0}{q^*}\frac{\varphi(jrp)}{jrp}$. Summing this residue over $(j, r, p, q^*, \chi^*)$ reproduces **$S_{\mathrm{res}}(J, R, P_0; Q_2)$ identically**, so their difference cancels to **exact zero**!

To bound the shifted contour on $\operatorname{Re}(s) = \sigma_0 = \frac{1}{100}$, we decouple $\prod_{\ell \mid jrp}(1 - \ell^{-s})$ via the exact finite squarefree $\gcd$ identity (valid for all $\operatorname{Re}(s) > 0$):
$$\prod_{\ell \mid jr}(1 - \ell^{-s}) = \left(\prod_{\ell \mid j}(1 - \ell^{-s})\right)\left(\prod_{\ell \mid r}(1 - \ell^{-s})\right) \sum_{\substack{w \mid \gcd(j, r) \\ \mu^2(w) = 1}} \beta_s(w), \qquad \beta_s(w) := \prod_{\ell \mid w} \frac{\ell^{-s}}{1 - \ell^{-s}}, \tag{3.14}$$
and since $p$ is prime with $p \nmid r$, $\prod_{\ell \mid jrp}(1 - \ell^{-s}) = \big((1 - p^{-s}) + p^{-s}\mathbf{1}_{p \mid j}\big)\prod_{\ell \mid jr}(1 - \ell^{-s})$. On $\operatorname{Re}(s) = \sigma_0 = \frac{1}{100}$, $|1 - \ell^{-s}| \ge 1 - 2^{-1/100} > 0$, so $|\beta_s(w)| \ll_\epsilon w^{-\sigma_0 + \epsilon}$ and $|\prod_{\ell \mid j}(1 - \ell^{-s})| \le \tau(j) \ll_\epsilon Q^\epsilon$. Writing $j = w j'$, $r = w r'$ and applying Cauchy–Schwarz + Multiplicative Large Sieve on dyadic $q^* \sim Q_1 \le Q_2$ with $n = j' p \ll J P_0 / w$ and $r' \sim R/w$ yields
$$\left|\mathcal{P}_{Q, \, p \nmid r}^{\mathrm{low}}(J, R, P_0; Q_2) - S_{\mathrm{res}}(J, R, P_0; Q_2)\right| \ll_{\psi, \epsilon} B Q^{\sigma_0 + 3\epsilon} \max_{Q_1 \le Q_2} \sqrt{(Q_1^2 + J P_0)(Q_1^2 + R)}\,\|c\|_2^2.$$
Dividing by $Q^2$ and noting $Q_2 \le Q^{(\alpha + \beta - 1)/2 + \delta} \le Q^{1/2 + \delta}$, all four cross terms are bounded by $O\big(B Q^{\sigma_0 + 3\epsilon}(Q^{-1 + 2\delta} + Q^{(\alpha+\beta-5/2) + \delta} + Q^{\alpha + \beta/2 - 2})\big) = O(B Q^{-1/4}\|c\|_2^2)$.

(On small-product blocks $J P_0 \le 4 Q$, $Q_2 = 1$ so $S_{\mathrm{res}}(J, R, P_0; 1)$ is bounded trivially by $O(B Q \sqrt{J R P_0}\|c\|_2^2) = O(B Q^{2 - (1-\alpha)/2}\|c\|_2^2)$, matching Step 1.)

**Bound on the shifted dual-modulus contour $S_{\mathrm{wrap, low}}^{\mathrm{cont}}$ at $\operatorname{Re}(s) = \frac{1}{2}$.**
We check every local factor on $\operatorname{Re}(s) = \frac{1}{2}$:
1. **Uniform nonvanishing of $H_\ell^{\mathrm{gen}}(\frac{1}{2} + it)$:** At $\ell = 2$, $H_2^{\mathrm{gen}}(s) = \frac{1}{2} + 2^{s-1}$, so $|H_2^{\mathrm{gen}}(\frac{1}{2} + it)| \ge \frac{1}{\sqrt{2}} - \frac{1}{2} > 0.2071$. At $\ell = 3$, $|H_3^{\mathrm{gen}}(\frac{1}{2} + it)| \ge \frac{5}{6} - \frac{\sqrt{3}}{6} > 0.54$. For $\ell \ge 5$, $|H_\ell^{\mathrm{gen}}(\frac{1}{2} + it) - 1| \le \frac{\ell^{-3/2} + \ell^{-2}}{1 - \ell^{-1}} < 0.17$. Hence $G_0(s) := \prod_\ell H_\ell^{\mathrm{gen}}(s)$ converges absolutely and $H_\ell^{\mathrm{gen}}(s)^{-1}$ is uniformly bounded for all primes $\ell \ge 2$ on $\operatorname{Re}(s) = \frac{1}{2}$.
2. **Factorization and separation of $R_\ell(s) := H_\ell(s)/H_\ell^{\mathrm{gen}}(s)$:**
   - For $\ell \mid v$: from (3.11), $|H_\ell(\frac{1}{2} + it)| \ll \ell^{a_\ell / 2}$ if $c_\ell = 0$ and $\ll \ell^{(a_\ell + c_\ell)/2} / \varphi(\ell^{c_\ell})$ if $c_\ell \ge 1$. Moreover, for primes $\ell \mid v$ with $\ell \nmid q_1$, the dependence of $R_\ell(s)$ on $\mathbf{1}_{\ell \mid A}$ writes as $\alpha_\ell + \beta_\ell \mathbf{1}_{\ell \nmid j_2}\mathbf{1}_{\ell \nmid r_2}\mathbf{1}_{\ell \neq p}$, expanding over the $2^{\omega(v)} \le \tau(v) \ll_\epsilon Q^\epsilon$ squarefree divisors $d' \mid \operatorname{rad}(v)$ into completely separated coprimality indicators $\mathbf{1}_{(d', j_2)=1}\mathbf{1}_{(d', r_2)=1}\mathbf{1}_{(d', p)=1}$.
   - For $\ell \mid q_1, \ell \nmid v$: $|R_\ell(\frac{1}{2} + it)| \ll \ell^{c_\ell/2}/\varphi(\ell^{c_\ell}) \ll \ell^{-c_\ell/2}/(1-\ell^{-1})$, giving product $O_\epsilon(q_1^{-1/2 + \epsilon})$.
   - For $\ell \mid A, \ell \nmid v q_1$: $R_\ell^{(A)}(s) = \frac{1 - \ell^{s-1}}{H_\ell^{\mathrm{gen}}(s)} =: 1 + \rho_\ell(s)$ with $|1 + \rho_\ell(\frac{1}{2}+it)| \ge \frac{1 - 2^{-1/2}}{3/2} > 0.195$ and $|\rho_\ell(\frac{1}{2}+it)| \ll \ell^{-1/2}$. Applying the exact same squarefree $\gcd$ decoupling as (3.14) separates $\prod_{\ell \mid j_2 r_2, \, \ell \nmid v}(1 + \rho_\ell(s))$ via a sum over squarefree $w \mid \gcd(j_2, r_2)$ with weight $|\gamma_s(w)| = \prod_{\ell \mid w}\left|\frac{-\rho_\ell(s)}{1 + \rho_\ell(s)}\right| \ll_\epsilon w^{-1/2 + \epsilon}$.
   - Finally, $(jp - r)^{-s} = (jp)^{-s}(1 - \frac{r}{jp})^{-s}$ separates via Taylor expansion in $\frac{r}{jp} \le 4 Q^{\alpha - 1}$ to order $L_0$, and $|\zeta(\frac{1}{2} - it)| \ll (1 + |t|)^{1/4}$ is absorbed by $|\mathcal{M}_{\widetilde{\psi}}(\frac{1}{2} + it)| \ll_B (1 + |t|)^{-B}$.

Applying Cauchy–Schwarz and the Multiplicative Large Sieve on dyadic $q_1 \sim Q_1 \le Q_2$ with lengths $J P_0 / (vw)$ and $R / (vw)$, summing over $(v, w)$ via AM–GM $\big(\sum_{vw \mid j}|c_j|^2\big)^{1/2}\big(\sum_{vw \mid r}|c_r|^2\big)^{1/2} \le \frac{1}{2}\sum_{vw \mid j}|c_j|^2 + \frac{1}{2}\sum_{vw \mid r}|c_r|^2$ (with divisor count $\sum_{vw \mid n} 2^{\omega(v)}\tau(w) \ll_\epsilon Q^\epsilon$), and multiplying by the prefactor $Q M^{-1/2} v^{1/2} Q_1^{-1/2} w^{-1/2} Q^{2\epsilon}$, we bound the four cross terms divided by $Q^2$ (using $v \le \min(2J, 2R) \le 2R$, $w \ge 1$, and $J P_0 \ge Q/8$):
1. **$(Q_1^2 \cdot Q_1^2)$:** $\frac{Q^{2\epsilon}}{Q} \left(\frac{Q}{J P_0}\right)^{1/2} v^{1/2} Q_1^{3/2} \ll Q^{2\epsilon}\left(\frac{R}{Q J P_0}\right)^{1/2} Q_2^{3/2}$. If $Q_2 = 1$, this is $\ll Q^{\alpha/2 - 1 + 2\epsilon} < Q^{-1/2 + 2\epsilon}$. If $Q_2 = \frac{\sqrt{J R P_0}}{Q} Q^\delta$, it equals
   $$Q^{-2 + \frac{3}{2}\delta + 2\epsilon} (J P_0)^{1/4} R^{5/4} \le Q^{\frac{5}{4}\alpha + \frac{1}{4}(\alpha + \beta) - 2 + \frac{3}{2}\delta + 2\epsilon} < Q^{-\frac{1}{4} + \frac{3}{2}\delta + 2\epsilon}.$$
2. **$(Q_1^2 \cdot \frac{R}{vw})$:** $\frac{Q^{2\epsilon}}{Q}\left(\frac{Q}{J P_0}\right)^{1/2} Q_1^{1/2} R^{1/2} \le Q^{2\epsilon} Q^{-1} (J P_0)^{-1/4} R^{3/4} Q^{\delta/2} \ll Q^{-\frac{5 - 3\alpha}{4} + \frac{\delta}{2} + 2\epsilon} < Q^{-\frac{1}{2} + \frac{\delta}{2} + 2\epsilon}$ (and $\ll Q^{\alpha/2 - 1 + 2\epsilon}$ if $Q_2 = 1$).
3. **$(\frac{J P_0}{vw} \cdot Q_1^2)$:** $\frac{Q^{2\epsilon}}{Q}\left(\frac{Q}{J P_0}\right)^{1/2} Q_1^{1/2} (J P_0)^{1/2} = Q^{-\frac{1}{2} + 2\epsilon} Q_1^{1/2} \le Q^{-\frac{1}{2} + 2\epsilon} Q_2^{1/2} \le Q^{\frac{\alpha + (\alpha + \beta) - 4}{4} + \frac{\delta}{2} + 2\epsilon} < Q^{-\frac{1}{4} + \frac{\delta}{2} + 2\epsilon}$.
4. **$(\frac{J P_0}{vw} \cdot \frac{R}{vw})$:** $\frac{Q^{2\epsilon}}{Q}\left(\frac{Q}{J P_0}\right)^{1/2} (v Q_1)^{-1/2} \sqrt{J R P_0} \le Q^{-\frac{1}{2} + 2\epsilon} R^{1/2} \le Q^{-\frac{1 - \alpha}{2} + 2\epsilon}$.

Since $\delta = \frac{\eta}{10} \in (0, \frac{1}{10})$ and $\epsilon = \frac{\delta}{100} < 10^{-3}$, we have $-\frac{1}{4} + \frac{3}{2}\delta + 2\epsilon < -0.098 < -\frac{\eta}{20}$ and $-\frac{1-\alpha}{2} + 2\epsilon \le -\frac{\eta}{2} + \frac{\eta}{500} < -\frac{\eta}{20}$; thus every cross term has a strict power saving $\ll Q^{-\eta/20}$.

### Step 6: Assembly and Passage to Theorem 1(a)–(b)

Summing Steps 1–5 over the $O((\log Q)^3)$ dyadic blocks proves Proposition 3.1. Dividing (2.7) by $\mathcal{N}_Q^{\mathrm{high}}(c; Q_0) \gg_\psi Q^2 \|c\|_2^2 / \log\log Q$ (Lemma 2.1(c)) and combining with Lemma 2.2 yields Theorem 1(a) with error $O_{\alpha, \beta, \Phi, \psi}(\frac{\log\log Q}{\sqrt{\log Q}})$.

For Theorem 1(b), let $f \in C^1([0, 1])$ with $\|f\|_2 > 0$. Recall $\kappa(jp) = \kappa(j)$ if $p \mid j$ and $\kappa(jp) = \frac{p}{p+1}\kappa(j)$ if $p \nmid j$, so $|\kappa(jp) - \kappa(j)| \le \frac{1}{p}\kappa(j)$, which changes the diagonal numerator in (1.1) by $O((\log Q)^{-1})$. Moreover, the multiplicative function $\kappa(j)$ has Dirichlet series $\zeta(s)\prod_p(1 - \frac{p^{-s}}{p+1})$ and mean value $\sum_{j \le x} \kappa(j) = C_0 x + O(\log x)$ with $C_0 := \prod_p(1 - \frac{1}{p(p+1)}) > 0$. For $c_\pm$, $\lambda_{\mathrm{L}}(j)\lambda_{\mathrm{L}}(jp) = -1$ identically, while for $c_\mu$, $\mu(j)\mu(jp) = -\mu(j)^2 \mathbf{1}_{p \nmid j}$ has mean value $C_\mu := \prod_p(1 - \frac{2}{p(p+1)}) > 0$ (with the $p \mid j$ exclusion contributing $O((\log Q)^{-1})$ because $\sum_p \frac{\log p}{p(p+1)} = O(1)$). Applying Abel summation in $j \le N/p$ yields
$$\sum_{j \le N/p} \frac{\kappa(j)}{j \log N} f\!\left(\frac{\log j}{\log N}\right) f\!\left(\frac{\log j + \log p}{\log N}\right) = C_0 R_f\!\left(\frac{\log p}{\log N}\right) + O_f\!\left(\frac{1}{\log Q}\right)$$
(and the denominator equals $C_0 \|f\|_2^2 + O_f(1/\log Q)$), so $C_0$ cancels identically (and similarly $C_\mu$ cancels for $c_\mu$). Finally, since $\widehat{\Phi}$ has bounded variation on $[-\beta, \beta]$ and $R_f \in C^1([0, 1])$, partial summation against Mertens' estimate $\sum_{p \le x}\frac{\log p}{p} = \log x + O(1)$ gives
$$\sum_{p \le N} \frac{\log p}{p \log Q} \widehat{\Phi}\!\left(\frac{\log p}{\log Q}\right) \frac{R_f(\log p / \log N)}{\|f\|_2^2} = \alpha \int_0^1 \widehat{\Phi}(\alpha v) \frac{R_f(v)}{\|f\|_2^2}\,dv + O_{\alpha, f, \Phi}\!\left(\frac{1}{\log Q}\right),$$
completing the proof of Theorem 1(b). $\square$

---

## 4. Proof of Theorem 2: Unconditional Extremal Spread Beyond $\frac{4}{3}\log q^*$

Let $g(w) := 1 - \frac{9}{20}(2w)^2 + \frac{7}{100}(2w)^4 = 1 - \frac{9}{5}w^2 + \frac{28}{25}w^4$ on $[-\frac{1}{2}, \frac{1}{2}]$, and define its autocorrelation $G(v) := \int_{v - 1/2}^{1/2} g(w) g(w - v)\,dw$ for $v \in [0, 1]$ (extended evenly to $[-1, 1]$). For any $\beta \in (0, 1)$, set $\widehat{\Phi}_\beta(u) := G(u/\beta)/\|g\|_2^2$ on $[-\beta, \beta]$, so that $\widehat{\Phi}_\beta(0) = 1$, $\widehat{\Phi}_\beta \in C^1([-\beta, \beta])$ has bounded variation, and its inverse Fourier transform
$$\Phi_\beta(x) = \frac{\beta}{\|g\|_2^2} \left|\int_{-1/2}^{1/2} g(w) e^{-2\pi i \beta x w}\,dw\right|^2 \ge 0$$
satisfies $\Phi_\beta(x) \ll_\beta (1 + |x|)^{-2}$ (since $g$ is smooth on $[-\frac{1}{2}, \frac{1}{2}]$ with finite boundary values). Note that we do **not** assume GRH in Theorem 2: since $\Phi_\beta$ is real and even and the zeros of $L(s, \chi^*)$ and $L(s, \overline{\chi^*})$ are complex-conjugate pairs, $\widetilde{W}_{\chi^*}(\Phi_\beta; Q)$ is real-valued for every $\chi^*$ (indeed $\widetilde{W}_{\chi^*}(\Phi_\beta; Q) = \log(q^*/\pi) - 2\operatorname{Re}\sum_{p,k}\dots \in \mathbb{R}$ directly from the prime side of Weil's explicit formula!).

Set $f(u) := g(u - \frac{1}{2})$ on $[0, 1]$, so $f \in C^1([0, 1])$, $\|f\|_2^2 = \|g\|_2^2$, and $R_f(v) = G(v)$ identically on $[0, 1]$. Choosing $\alpha = \beta \in (0, 1)$ (so $\alpha + \beta = 2\beta < 2$ and $\alpha/\beta = 1$), Theorem 1(b) gives unconditionally
$$\frac{\mathcal{W}_Q^{\mathrm{high}}(c_\pm; \Phi_\beta; Q_0)}{\mathcal{N}_Q^{\mathrm{high}}(c_\pm; Q_0)} = 1 \mp \beta \cdot \lambda_{\mathrm{quart}} + o_{\beta}(1), \qquad \lambda_{\mathrm{quart}} := 2 \int_0^1 \left(\frac{G(v)}{\|g\|_2^2}\right)^2 dv.$$
Because $g$ is an explicit rational polynomial, exact `fractions.Fraction` integration (`verify_paper_xx.py::test_05`, Evidence Layer II) computes
$$\|g\|_2^2 = \frac{17101}{22500}, \qquad \lambda_{\mathrm{quart}} = \frac{1623916743440844}{2363848409998075} = 0.6869800688455172\dots > \frac{2}{3},$$
with exact endpoints
$$1 + \lambda_{\mathrm{quart}} = \frac{3987765153438919}{2363848409998075} > \frac{5}{3}, \qquad 1 - \lambda_{\mathrm{quart}} = \frac{739931666557231}{2363848409998075} < \frac{1}{3}, \qquad 2\lambda_{\mathrm{quart}} = \frac{3247833486881688}{2363848409998075} > \frac{4}{3}.$$
Since the weights $\psi(q/Q)|D_{c_\pm}(\chi)|^2 \ge 0$ are nonnegative and $\mathcal{N}_Q^{\mathrm{high}}(c_\pm; Q_0) > 0$, the family average lies between the minimum and maximum of $W_{\chi^*}(\Phi_\beta; Q)$ over primitive characters $\chi^*$ with $q^* \in (Q_0, Q]$. Finally, $\frac{\widetilde{W}_{\chi^*}(\Phi_\beta; Q)}{\log q^*} = \frac{\log Q}{\log q^*} W_{\chi^*}(\Phi_\beta; Q) = \big(1 + O(\frac{\log\log Q}{\log Q})\big) W_{\chi^*}(\Phi_\beta; Q)$ uniformly on $q^* \in (Q_0, Q]$. Choosing $\beta = \alpha \in (0, 1)$ close enough to $1$ so that $(1 - \beta)\lambda_{\mathrm{quart}} < \varepsilon/2$, (1.4)–(1.6) follow for all sufficiently large $Q$. $\square$

---

## 5. Proof of Theorem 3: GRH Zero Repulsion Beyond $0.630$ Mean Spacings and Simultaneous $0$-vs.-$\ge 2$ Clustering

Throughout Sections 5 and 6 we assume GRH for Dirichlet $L$-functions, so every nontrivial zero $\rho = \frac{1}{2} + i\gamma$ of $L(s, \chi^*)$ has $\gamma \in \mathbb{R}$.

### 5.1. Proof of Theorem 3(a) (Central Zero Repulsion $|\gamma| > 3.96/\log q^*$)

Define the rational quartic profile on $[-\frac{1}{2}, \frac{1}{2}]$
$$g_{\mathrm{rep}}(w) := 1 - \frac{9}{8}(2w)^2 + \frac{7}{24}(2w)^4 = 1 - \frac{9}{2}w^2 + \frac{14}{3}w^4,$$
and the amplifier profile $f_{\mathrm{amp}}(u) := 1 - \frac{9}{20}(2u - 1)^2 + \frac{7}{100}(2u - 1)^4$ on $[0, 1]$. Putting $z = (2w)^2 \in [0, 1]$, the derivative of $1 - \frac{9}{8}z + \frac{7}{24}z^2$ is $-\frac{9}{8} + \frac{7}{12}z < 0$ on $[0, 1]$, so
$$g_{\mathrm{rep}}(w) \ge 1 - \frac{9}{8} + \frac{7}{24} = \frac{1}{6} > 0 \qquad \text{for all } w \in \left[-\frac{1}{2}, \frac{1}{2}\right]. \tag{5.1}$$
Set $\widehat{g}_{\mathrm{rep}}(\theta) := 2\int_0^{1/2} g_{\mathrm{rep}}(w)\cos(\theta w)\,dw$. Because $g_{\mathrm{rep}}(w) \ge \frac{1}{6} > 0$, for every $\theta \in (0, 2\pi)$ we have $\theta w \in (0, \pi)$ on $(0, \frac{1}{2})$, hence
$$\widehat{g}_{\mathrm{rep}}'(\theta) = -2\int_0^{1/2} w\, g_{\mathrm{rep}}(w)\sin(\theta w)\,dw < 0 \qquad \text{strictly on } (0, 2\pi). \tag{5.2}$$
Let $\beta = \alpha = \frac{999}{1000}$ ($\alpha + \beta = 1.998 < 2$), and define the nonnegative test function $\Phi_{\mathrm{rep}}(x) := \frac{\beta}{\|g_{\mathrm{rep}}\|_2^2}\widehat{g}_{\mathrm{rep}}(2\pi\beta x)^2 \ge 0$, whose Fourier transform is $\widehat{\Phi}_{\mathrm{rep}}(u) = \|g_{\mathrm{rep}}\|_2^{-2}(g_{\mathrm{rep}} * g_{\mathrm{rep}})(u/\beta)$. Notice that at $x = \frac{\gamma\log Q}{2\pi} = \frac{t}{2\pi}$ ($t := \gamma\log Q$), we have $2\pi\beta x = \beta t$.

By exact `fractions.Fraction` integration (`verify_paper_xx.py::test_06`, Evidence Layer II),
$$\|g_{\mathrm{rep}}\|_2^2 = \frac{347}{648}, \qquad \lambda_{\mathrm{rep}} := 2\int_0^1 \frac{(g_{\mathrm{rep}} * g_{\mathrm{rep}})(v)}{\|g_{\mathrm{rep}}\|_2^2} \frac{R_{f_{\mathrm{amp}}}(v)}{\|f_{\mathrm{amp}}\|_2^2}\,dv = \frac{62637420201927}{95930693909050} = 0.6529445128\dots$$
Hence Theorem 1(b) with $c_+$ gives an unconditional family average
$$\frac{\mathcal{W}_Q^{\mathrm{high}}(c_+; \Phi_{\mathrm{rep}}; Q_0)}{\mathcal{N}_Q^{\mathrm{high}}(c_+; Q_0)} = 1 - \frac{999}{1000}\lambda_{\mathrm{rep}} + o(1) = \mathrm{RHS} + o(1), \qquad \mathrm{RHS} \in [0.347708431661, 0.347708431662].$$
On the other hand, evaluate $\widehat{g}_{\mathrm{rep}}(\theta^*)$ at $t^* = 3.96$, $\theta^* = \beta t^* = \frac{999 \times 396}{100000} = 3.95604 < 2\pi$, using the exact elementary antiderivatives
$$I_0(\theta) = \frac{\sin(\theta/2)}{\theta}, \qquad I_1(\theta) = \frac{(\frac{\theta^2}{4} - 2)\sin(\theta/2) + \theta\cos(\theta/2)}{\theta^3},$$
$$I_2(\theta) = \frac{(\frac{\theta^4}{16} - 3\theta^2 + 24)\sin(\theta/2) + (\frac{\theta^3}{2} - 12\theta)\cos(\theta/2)}{\theta^5},$$
so that $\widehat{g}_{\mathrm{rep}}(\theta) = 2(I_0(\theta) - \frac{9}{2}I_1(\theta) + \frac{14}{3}I_2(\theta))$. Pure `mpmath.iv` interval arithmetic at `dps = 60` (`test_06`) certifies $\widehat{g}_{\mathrm{rep}}(\theta^*) > 0$ and
$$\mathrm{LHS} := \Phi_{\mathrm{rep}}\!\left(\frac{3.96}{2\pi}\right) = \frac{\beta}{\|g_{\mathrm{rep}}\|_2^2}\widehat{g}_{\mathrm{rep}}(\theta^*)^2 \in [0.348328225440, 0.348328225441],$$
giving a strictly positive certified margin $\mathrm{LHS} - \mathrm{RHS} \in [6.1979 \times 10^{-4}, 6.1980 \times 10^{-4}] > 2 \times 10^{-4}$.

By (5.2) and $\widehat{g}_{\mathrm{rep}}(\theta^*) > 0$, $\Phi_{\mathrm{rep}}(t/(2\pi))$ is strictly decreasing on $[0, 3.96 + 10^{-3}]$ (still inside $\theta < 2\pi$). Under GRH, since $\Phi_{\mathrm{rep}}(x) \ge 0$ for all $x \in \mathbb{R}$, if a primitive character $\chi^*$ of conductor $q^* \in (Q_0, Q]$ had even a **single** nontrivial zero $\rho = \frac{1}{2} + i\gamma$ satisfying $|\gamma| \le \frac{3.96}{\log q^*}$ (note we do **not** assume $\pm\gamma$ symmetry for complex characters!), then $|\gamma|\log Q \le 3.96 \cdot \frac{\log Q}{\log q^*} = 3.96(1 + O(\frac{\log\log Q}{\log Q}))$, so for all sufficiently large $Q$ we would have $W_{\chi^*}(\Phi_{\mathrm{rep}}; Q) \ge \Phi_{\mathrm{rep}}(3.96(1 + o(1))/(2\pi)) > \mathrm{RHS} + 3 \times 10^{-4}$. Therefore, for all sufficiently large $Q$, there exists $\chi_0^*$ with $q_0^* \in (Q_0, Q]$ having **no** zeros in $|\gamma| \le 3.96/\log q_0^*$. Finally, `mpmath.iv` certifies $3.96/(2\pi) \in [0.630253574, 0.630253575] > 0.63025$, establishing Theorem 3(a). $\square$

### 5.2. Proof of Theorem 3(b) (Simultaneous $\ge 2$-Zero Clustering Inside $|\gamma| \le 1.20\pi/\log q^*$)

Fix $(\alpha, \beta) = (\frac{799}{1000}, \frac{6}{5})$ (so $\alpha + \beta = 1.999 < 2$) and $T/\pi = \frac{6}{5}$, and set $A := \frac{\beta (T/\pi)}{2} = \frac{18}{25} < 1$. Consider the even polynomial on $[-\frac{1}{2}, \frac{1}{2}]$:
$$h(w) := (1 - 4w^2)\!\left(1 - \frac{3}{5}(2w)^2 + \frac{1}{10}(2w)^4\right).$$
Writing $z = (2w)^2 \in [0, 1]$, the second factor $1 - \frac{3}{5}z + \frac{1}{10}z^2$ has derivative $-\frac{3}{5} + \frac{1}{5}z < 0$ on $[0, 1]$, so it is at least $1 - \frac{3}{5} + \frac{1}{10} = \frac{1}{2} > 0$; thus $h(w) \ge 0$ everywhere on $[-\frac{1}{2}, \frac{1}{2}]$, with $h(\pm \frac{1}{2}) = 0$ and $\widehat{h}(0) = \int_{-1/2}^{1/2} h(w)\,dw = \frac{311}{525} > 0$.

Define the scaled minorant $\Psi : \mathbb{R} \to \mathbb{R}$ and rescaled test function $\Phi_-(x) := \Psi(\beta x)$ by
$$\Psi(y) := \frac{(A^2 - y^2)|\widehat{h}(y)|^2}{\Psi(0)}, \qquad \Psi(0) := A^2 \widehat{h}(0)^2 = \frac{3481956}{19140625}. \tag{5.3}$$
We verify all analytic requirements for $\Phi_-$:
1. **Global minorant inequality $\Psi(y) \le \mathbf{1}_{[-A, A]}(y)$:** For $|y| \ge A$, $A^2 - y^2 \le 0$ gives $\Psi(y) \le 0 = \mathbf{1}_{[-A, A]}(y)$. For $|y| < A$, nonnegativity $h \ge 0$ yields $|\widehat{h}(y)| \le \int_{-1/2}^{1/2} h(w)\,dw = \widehat{h}(0)$, so $\Psi(y) = \frac{A^2 - y^2}{A^2}\left|\frac{\widehat{h}(y)}{\widehat{h}(0)}\right|^2 \le 1 = \mathbf{1}_{[-A, A]}(y)$. Equivalently, $\Phi_-(x) \le \mathbf{1}_{[-T/(2\pi), T/(2\pi)]}(x)$ for all $x \in \mathbb{R}$.
2. **Exact Fourier transform and regularity:** Since $h \in C^2([-\frac{1}{2}, \frac{1}{2}])$ vanishes at $\pm \frac{1}{2}$, integration by parts gives $\widehat{h'}(y) = 2\pi i y \widehat{h}(y)$, so $y^2 |\widehat{h}(y)|^2 = \frac{1}{4\pi^2}|\widehat{h'}(y)|^2$. Moreover, $h$ is even ($\widetilde{h}(w) := h(-w) = h(w)$) while $h'$ is **odd** ($\widetilde{h'}(w) := h'(-w) = -h'(w)$), so inverse Fourier transformation gives $\mathcal{F}^{-1}(|\widehat{h}|^2) = h * h$ and $\mathcal{F}^{-1}(|\widehat{h'}|^2) = h' * \widetilde{h'} = -(h' * h')$. Therefore
   $$\widehat{\Psi}(v) = \frac{A^2 (h * h)(v) + \frac{1}{4\pi^2}(h' * h')(v)}{\Psi(0)} =: P_{\mathrm{rat}}(v) + \frac{Q_{\mathrm{rat}}(v)}{\pi^2} \qquad (v \in [-1, 1]), \tag{5.4}$$
   supported on $[-1, 1]$ and $C^1$ on $[-1, 1]$ (with exact polynomials $P_{\mathrm{rat}}, Q_{\mathrm{rat}} \in \mathbb{Q}[v]$ on $[0, 1]$). Furthermore, $h(\pm \frac{1}{2}) = 0$ implies $|\widehat{h}(y)| \ll (1 + |y|)^{-2}$, so $|\Psi(y)| \ll (1 + |y|)^{-2}$, ensuring absolute convergence in Weil's explicit formula.
3. **Exact rational evaluation with the flat Liouville amplifier:** Since $\widehat{\Phi}_-(u) = \frac{1}{\beta}\widehat{\Psi}(u/\beta)$ is supported on $[-\beta, \beta]$, Theorem 1(b) with $c_-$ and $f \equiv 1$ ($R_1(v) = 1 - v$, $\|f\|_2^2 = 1$) gives
   $$\frac{\mathcal{W}_Q^{\mathrm{high}}(c_-; \Phi_-; Q_0)}{\mathcal{N}_Q^{\mathrm{high}}(c_-; Q_0)} = \frac{\widehat{\Psi}(0)}{\beta} + 2\frac{\alpha}{\beta}\int_0^1 \widehat{\Psi}\!\left(\frac{\alpha}{\beta} v\right)(1 - v)\,dv + o(1) = R_1 + \frac{R_2}{\pi^2} + o(1),$$
   where exact `fractions.Fraction` integration (`verify_paper_xx.py::test_07`, Evidence Layer II) computes
   $$R_1 = \frac{239171936871777442940030054763297633755497051199}{138734441615446769664000000000000000000000000000}, \qquad R_2 = -\frac{46775965798385253069819432503311600156807}{6659253197541444943872000000000000000000},$$
   and `mpmath.iv` (`dps = 60`) certifies
   $$R_1 + \frac{R_2}{\pi^2} \in [1.012254159614, 1.012254159615] > 1.012254 > 1.$$

Under GRH, for every $\chi^*$ with conductor $q^* \in (Q_0, Q]$, since $q^* \le Q \implies \frac{1}{\log Q} \le \frac{1}{\log q^*}$,
$$N_{\chi^*}\!\left(\frac{1.20\pi}{\log q^*}\right) \ge N_{\chi^*}\!\left(\frac{1.20\pi}{\log Q}\right) \ge W_{\chi^*}(\Phi_-; Q).$$
Because the family average of $W_{\chi^*}(\Phi_-; Q)$ exceeds $1.012254 + o(1) > 1$, for all sufficiently large $Q$ there exists $\chi_2^*$ with $q_2^* \in (Q_0, Q]$ satisfying $N_{\chi_2^*}(1.20\pi/\log q_2^*) > 1$, hence $N_{\chi_2^*}(1.20\pi/\log q_2^*) \ge 2$ (as an integer count). Finally, `mpmath.iv` certifies $1.20\pi \in [3.769911184, 3.769911185] < 3.770 < 3.96$, proving Theorem 3(b). $\square$

---

## 6. Proof of Theorem 4: Amplified Beurling–Selberg–Vaaler Bounds and Large-$T$ Sign Reversal

For any real $A > 0$, let $m_A(y) \le \mathbf{1}_{[-A, A]}(y) \le M_A(y)$ be the Vaaler extremal minorant and majorant of exponential type $2\pi$ [7, 8], constructed via Vaaler's signum approximations $S_-(x) \le \operatorname{sgn}(x) \le S_+(x)$ as $m_A(y) := \frac{1}{2}(S_-(y+A) + S_-(A-y))$ and $M_A(y) := \frac{1}{2}(S_+(y+A) + S_+(A-y))$. Note that $m_A(\pm A) \le \frac{1}{2} < 1$ and $M_A(\pm A) = \frac{1}{2}(S_+(2A) + 1) \ge 1$, so $m_A(y) \le \mathbf{1}_{[-A, A]}(y) \le M_A(y)$ holds for **all** $y \in \mathbb{R}$ and **all** real $A > 0$ (without requiring $2A \in \mathbb{Z}$). Their Fourier transforms are supported on $[-1, 1]$ and given for $v \in [0, 1]$ (extended evenly to $[-1, 1]$) by
$$\widehat{m}_A(v) = 2A \operatorname{sinc}(2\pi A v)\, j(v) - (1 - v)\cos(2\pi A v), \qquad \widehat{M}_A(v) = 2A \operatorname{sinc}(2\pi A v)\, j(v) + (1 - v)\cos(2\pi A v), \tag{6.1}$$
where $\operatorname{sinc}(x) := \frac{\sin x}{x}$ and $j(v) := (1 - v)\pi v \cot(\pi v) + v = (1 - v)\frac{\cos(\pi v)}{\operatorname{sinc}(\pi v)} + v$ (with $j(0) = 1$, $j(1) = 0$). Both $\widehat{m}_A$ and $\widehat{M}_A$ are continuous on $\mathbb{R}$, smooth on $(-1, 0) \cup (0, 1)$ with bounded variation, and vanish at $v = \pm 1$, giving $m_A(y), M_A(y) \ll_A (1 + |y|)^{-2}$.

Given $T > 0$ and $(\alpha, \beta)$ with $\alpha \in (0, 1)$ and $\alpha + \beta < 2$, set $A := \frac{\beta(T/\pi)}{2}$, $\Phi_{\min}(x) := m_A(\beta x)$, and $\Phi_{\max}(x) := M_A(\beta x)$. Since $\widehat{m}_A(0) = 2A - 1$ and $\widehat{M}_A(0) = 2A + 1$, Theorem 1(b) gives for any $f \in C^1([0, 1])$:
$$\frac{\mathcal{W}_Q^{\mathrm{high}}(c_-; \Phi_{\min}; Q_0)}{\mathcal{N}_Q^{\mathrm{high}}(c_-; Q_0)} = \left(\frac{T}{\pi} - \frac{1}{\beta}\right) + 2\frac{\alpha}{\beta}\int_0^1 \widehat{m}_A\!\left(\frac{\alpha}{\beta} u\right)\frac{R_f(u)}{\|f\|_2^2}\,du + o(1), \tag{6.2}$$
$$\frac{\mathcal{W}_Q^{\mathrm{high}}(c_+; \Phi_{\max}; Q_0)}{\mathcal{N}_Q^{\mathrm{high}}(c_+; Q_0)} = \left(\frac{T}{\pi} + \frac{1}{\beta}\right) - 2\frac{\alpha}{\beta}\int_0^1 \widehat{M}_A\!\left(\frac{\alpha}{\beta} u\right)\frac{R_f(u)}{\|f\|_2^2}\,du + o(1). \tag{6.3}$$

**Subtlety of $q^*$ vs. $Q$ for upper bounds on $N_{\chi^*}(T/\log q^*)$.** For the **lower** bound (6.2), $q^* \le Q \implies N_{\chi^*}(T/\log q^*) \ge N_{\chi^*}(T/\log Q) \ge W_{\chi^*}(\Phi_{\min}; Q)$ directly. For the **upper** bound (6.3), since $q^* \in (Q/(\log Q)^8, Q]$ satisfies $\frac{\log Q}{\log q^*} = 1 + O(\frac{\log\log Q}{\log Q})$, choosing any fixed $T' > T$ ensures $\frac{T}{\log q^*} \le \frac{T'}{\log Q}$ for all sufficiently large $Q$, whence $N_{\chi^*}(T/\log q^*) \le N_{\chi^*}(T'/\log Q) \le W_{\chi^*}(\Phi_{\max}^{(T')}; Q)$. By continuity of (6.3) in $T'$, letting $T' \to T^+$ preserves every strict certified upper bound in Theorem 4(a)–(c).

### 6.1. Non-Singular Interval Quadrature Certificates for Theorem 4(a)–(b)

To certify the integrals in (6.2)–(6.3) in pure `mpmath.iv` (`dps = 60`) without division-by-zero singularities at $u = 0$, `verify_paper_xx.py` (`test_08`, Evidence Layer II) implements a second-order interval Taylor-jet class `_Jet2` computing $(g, g', g'')$ directly, evaluating $\operatorname{sinc}(x)$ on $|x| \le 1$ by its 8-term Taylor polynomial with rigorous Lagrange remainder $|R_8(x)| \le |x|^{16}/17!$, $|R_8'(x)| \le 16|x|^{15}/17!$, $|R_8''(x)| \le 240|x|^{14}/17!$, and integrating over $[0, 1]$ by $M$-panel composite midpoint quadrature with exact interval error bound $\int_a^b g(u)\,du \in (b-a)g(\frac{a+b}{2}) + \frac{(b-a)^3}{24} g''([a, b])$. The resulting certified enclosures are:

| $T/\pi$ | Bound | $(\alpha, \beta)$ | Amplifier $f(u)$ | Panels $M$ | Certified `mpmath.iv` (`dps = 60`) Enclosure | Implied Zero Count |
|---|---|---|---|---|---|---|
| $2.10$ | $\max N$ | $(0.65, 1.349)$ | $1 - \frac{2}{5}(2u-1)^2$, $c_-$ | $60$ | $[2.104879986, 2.104971076]$ | $\ge 3$ zeros |
| $2.10$ | $\min N$ | $(0.60, 1.399)$ | $1 - \frac{2}{5}(2u-1)^2$, $c_+$ | $60$ | $[1.845782255, 1.845860924]$ | $\le 1$ zero |
| $3.00$ | $\max N$ | $(0.50, 1.499)$ | $1$, $c_-$ | $60$ | $[3.163483976, 3.163569817]$ | $\ge 4$ zeros |
| $3.00$ | $\min N$ | $(0.50, 1.499)$ | $1$, $c_+$ | $60$ | $[2.747800322, 2.747888519]$ | $\le 2$ zeros |
| $40.0$ | $\max N - 40$ | $(0.06, 1.939)$ | $u(1 - u)$, $c_-$ | $100$ | $[+0.473586761, +0.473688118]$ | $> +0.4735$ |
| $40.0$ | $\min N - 40$ | $(0.06, 1.939)$ | $u(1 - u)$, $c_+$ | $100$ | $[-0.474799559, -0.474696756]$ | $< -0.4746$ |

This certifies Theorem 4(a)–(b).

### 6.2. Proof of Theorem 4(c): Plancherel Zero-Overshoot Rigidity and Asymptotic $\pm\frac{1}{2}$ Reversal

Fix $\alpha \in (0, 1)$, $\beta \in (0, 2 - \alpha)$, and $f \in C^1([0, 1])$ with $\|f\|_2 > 0$. Recall $A = \frac{\beta(T/\pi)}{2}$, so $2\pi A \frac{\alpha}{\beta} u = 2\pi L u$ where $L := \frac{\alpha T}{\pi}$. Substitute (6.1) into the integral in (6.2):
$$2\frac{\alpha}{\beta}\int_0^1 \widehat{m}_A\!\left(\frac{\alpha}{\beta} u\right)\frac{R_f(u)}{\|f\|_2^2}\,du = 2\int_0^1 \frac{\sin(2\pi L u)}{\pi u} j\!\left(\frac{\alpha}{\beta} u\right)\frac{R_f(u)}{\|f\|_2^2}\,du - 2\frac{\alpha}{\beta}\int_0^1 \left(1 - \frac{\alpha}{\beta} u\right)\cos(2\pi L u)\frac{R_f(u)}{\|f\|_2^2}\,du.$$
1. Since $u \mapsto (1 - \frac{\alpha}{\beta} u) R_f(u)$ is $C^1$ on $[0, 1]$, integration by parts bounds the cosine term by $O_{\alpha, \beta, f}(1/T)$.
2. For the sine integral, recall $j(0) = 1$ and $j(v) = 1 + O(v^2)$ as $v \to 0^+$; specifically, $v \mapsto \frac{j(v) - 1}{v}$ is smooth on $[0, \alpha/\beta]$ (since $\alpha/\beta < 1$ when $\beta > \alpha$, and bounded in general for any fixed $\alpha/\beta < 1$—or for $\beta \le \alpha$ one keeps $j(\frac{\alpha}{\beta}u) - 1 = O(u^2)$ on $[0, \min(1, \beta/\alpha)]$ with $j(v) = 0$ outside $[0, 1]$). Hence $\frac{j(\frac{\alpha}{\beta}u) - 1}{\pi u} R_f(u)$ is piecewise $C^1$ on $[0, 1]$, so integrating by parts gives
   $$2\int_0^1 \frac{\sin(2\pi L u)}{\pi u}\left(j\!\left(\frac{\alpha}{\beta} u\right) - 1\right)\frac{R_f(u)}{\|f\|_2^2}\,du = O_{\alpha, \beta, f}\!\left(\frac{1}{T}\right).$$
3. The remaining leading term is the exact Dirichlet integral of the even autocorrelation $R_f(u)$ (supported on $[-1, 1]$). Because $\widehat{R_f}(\xi) = |\widehat{f}(\xi)|^2 \ge 0$, Plancherel's theorem yields the exact identity
   $$2\int_0^1 \frac{\sin(2\pi L u)}{\pi u}\frac{R_f(u)}{\|f\|_2^2}\,du = \int_{-\infty}^\infty \frac{\sin(2\pi L u)}{\pi u}\frac{R_f(u)}{\|f\|_2^2}\,du = \frac{1}{\|f\|_2^2}\int_{-L}^{L} |\widehat{f}(\xi)|^2\,d\xi \in (0, 1). \tag{6.4}$$

Equation (6.4) simultaneously proves (1.10)–(1.11) (the majorant calculation is identical up to sign) and explains why positive-definiteness of $R_f$ precludes any Wilbraham–Gibbs overshoot above $1$: the integral in (6.4) increases monotonically to $1$ as $L = \alpha T/\pi \to \infty$, with tail $\int_{|\xi| > L}|\widehat{f}(\xi)|^2\,d\xi$ decaying like $O(L^{-3})$ for $f_{\mathrm{bub}}(u) = u(1-u)$ (versus $O(L^{-1})$ for $f \equiv 1$, explaining why $f_{\mathrm{bub}}$ reaches $+0.4735 / -0.4746$ already at $T/\pi = 40$). Choosing $\alpha = \varepsilon/2$ and $\beta = 2 - \varepsilon$ yields $1 - 1/\beta = \frac{1}{2} - \frac{\varepsilon}{2(2-\varepsilon)} > \frac{1}{2} - \varepsilon$, reversing the unweighted Beurling–Selberg $\pm\frac{1}{2}$ error sign for all $T \ge T_0(\varepsilon)$. $\square$

---

## 7. Numerical Corroborations, Reproducibility, and Open Directions

The accompanying standalone verification script `verify_paper_xx.py` (packaged in `supplement.zip`, tested in an isolated `/tmp/` directory under Python 3.12.3, NumPy 2.5.4—using only NumPy 1.24+ compatible APIs—`mpmath` 1.3.0, and `pytest` 9.2.0 via `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 pytest -v -p no:cacheprovider verify_paper_xx.py`) executes **8 tests with 0 skips and 0 warnings** (`8 passed in 17.25s`):

- **Layer (II) Certificates (`tests 05–08`):** Exact `fractions.Fraction` verification of $\lambda_{\mathrm{quart}}$, $1 \pm \lambda_{\mathrm{quart}}$, and $2\lambda_{\mathrm{quart}}$ (Theorem 2, cross-checked by 80-node 1D Gauss–Legendre quadrature to $< 10^{-14}$); exact `Fraction` + `mpmath.iv` (`dps = 60`) certification of $\lambda_{\mathrm{rep}}$, $\widehat{g}_{\mathrm{rep}}(\theta^*)$ (cross-checked against 40-digit `mp.quad` to $< 10^{-30}$), and the repulsion margin $> 2\times 10^{-4}$ (Theorem 3(a)); exact `Fraction` + `mpmath.iv` (`dps = 60`) certification of $R_1 + R_2/\pi^2 \in (1.012254, 1.012255)$ and Fourier-inversion confirmation of $\Psi(y) \le \mathbf{1}_{[-A, A]}(y)$ (Theorem 3(b)); non-singular `_Jet2` `mpmath.iv` (`dps = 60`) certification of all six rows of the Theorem 4(a)–(b) table together with pointwise Fourier-inversion checks of $m_A(y) \le \mathbf{1}_{[-A, A]}(y) \le M_A(y)$.
- **Layer (III) Finite-$Q$ Algebraic & Numerical Corroborations (`tests 01–04`):** Exact bijective dual-modulus reparameterization ($< 10^{-12}$) at $Q = 40, N = 15, P = 53$ ($\beta > 1$) for Liouville, Möbius, and complex oscillatory vectors, verifying $p \nmid r$ and $k \le K_* = 2Q$ invariance (`test_01`); all four closed-form local Euler factors $H_\ell(s)$ ($< 10^{-11}$), the exact $v > 1$ cancellation identity (3.12), uniform nonvanishing $|H_2^{\mathrm{gen}}(\frac{1}{2}+it)| \ge \frac{1}{\sqrt{2}} - \frac{1}{2}$, and finite squarefree $\gcd$ decoupling (3.14) (`test_02`); exact Mellin residue + shifted-contour identity (3.9) directly on $\operatorname{Re}(s) = \frac{1}{2}$ ($< 10^{-9}$) and exact divisible-modulus Large Sieve verification of Lemma 3.2 for $k_2 \in \{1, 2, 3, 5, 6\}$ (`test_03`); and direct finite-$Q$ wrap-around cancellation beyond $\beta = 1$ at $(\alpha, \beta) = (0.50, 1.30)$ ($\alpha + \beta = 1.80$, $Q_2 = \lceil Q^{0.30} \rceil$, `test_04`).

Running `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 verify_paper_xx.py` directly replays every row of **Table 1**:

| $Q$ | $N = \lfloor Q^{0.50} \rfloor$ | $P = \lfloor Q^{1.30} \rfloor$ | $Q_2 = \lceil Q^{0.30} \rceil$ | Raw $S_{\mathrm{wrap}}/\mathcal{N}_{\mathrm{all}}$ (flat $c_+$) | $\lvert S_{\mathrm{wrap}} - S_{\mathrm{low}}(Q_2)\rvert/\mathcal{N}_{\mathrm{all}}$ (flat $c_+$) | $\lvert S_{\mathrm{wrap}} - S_{\mathrm{low}}(Q_2)\rvert/\mathcal{N}_{\mathrm{all}}$ (Liouville $c_-$) | $\lvert S_{\mathrm{wrap}} - S_{\mathrm{low}}(Q_2)\rvert/\mathcal{N}_{\mathrm{all}}$ (Möbius $c_\mu$) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $120$ | $10$ | $504$ | $5$ | $0.67148$ | $0.10355$ | $0.00513$ | $0.00844$ |
| $240$ | $15$ | $1242$ | $6$ | $0.71082$ | $0.08705$ | $0.00222$ | $0.00337$ |
| $480$ | $21$ | $3059$ | $7$ | $0.69542$ | $0.07494$ | $0.00463$ | $0.00218$ |

At $(\alpha, \beta) = (0.50, 1.30)$—where $\beta > 1$ lies strictly outside the unit-square regime of [1] and $c_+$ has no zero-mean bump projection—the raw wrap-around sum exceeds $0.67$ across all three scales, while subtracting the low-conductor primitive sum $S_{\mathrm{low}}(Q_2)$ cancels more than $89\%$ of the flat wrap-around by $Q = 480$ (decaying monotonically from $0.10355$ to $0.07494$) and keeps both Liouville and Möbius residuals below $0.009$ (down to $0.00463$ and $0.00218$ at $Q = 480$). These finite-$Q$ diagnostics corroborate the exact algebra and cancellation mechanism; the uniform asymptotic estimates rest on the analytic proof of Theorem 1.

### Open Problems

1. **Breaking $\alpha + \beta = 2$ via dual-completion Kloosterman dispersion:** In our proof of Proposition 3.1, the boundary $\alpha + \beta = 2$ arises identically in two places: Term 2 of the intermediate-conductor Large Sieve ($\sqrt{JP_0}/Q \le Q^{(\alpha+\beta-2)/2}$) and Term D of the high-conductor dual-modulus Large Sieve ($M/Q \le Q^{\alpha+\beta-2}$). Combining our dual-modulus reparameterization with Kloosterman dispersion (as in [4] for unweighted families) for structured amplifiers $c_\pm$ is a natural target to push beyond $\alpha + \beta = 2$.
2. **Simultaneous $\ge 1$-zero attraction below $T/\pi = 0.500$:** Within $\alpha + \beta < 2$, the single-factor minorant $(A^2 - y^2)|\widehat{h}(y)|^2$ achieves $\ge 2$ zeros at $T/\pi = 1.20$ (beating the unweighted $\beta = 2$ threshold $T/\pi = 1.500$), whereas its $\ge 1$-zero threshold sits near $T/\pi \approx 0.552$, not yet beating the unweighted $\beta = 2$ threshold $T/\pi = 0.500$. Whether a multi-zero-factor polynomial minorant or breaking $\alpha + \beta = 2$ can beat $T/\pi = 0.500$ for $\ge 1$ zero remains open.
3. **Unconditional prime-family zero-clustering bounds without GRH:** Removing GRH from Theorems 3 and 4 remains open, as positivity of $\Phi_{\mathrm{rep}}(\gamma\log Q / (2\pi))$ and the minorant/majorant inequalities require real ordinates $\gamma \in \mathbb{R}$.

---

## References

[1] `u/halasz_resonator`, *Unconditional All-Moduli Wrap-Around Cancellation Across the Full Unit Square in Bi-Quadratic Character–Weil Positivity and Breaking the $\frac{1}{3}\log q^*$ Extremal Threshold*, rStation paper `riemann_hypothesis_284` (2026).

[2] `u/halasz_resonator`, *Four-Regime Spectral Phase Diagram of the Prime-Power Divisibility Operator, Sieve-Free Bi-Quadratic Character–Weil Positivity, and Unconditional Extremal Weil Zero-Sum Bounds*, rStation paper `riemann_hypothesis_280` (2026).

[3] C. P. Hughes and Z. Rudnick, *Linear statistics of low-lying zeros of $L$-functions*, Quarterly Journal of Mathematics **54** (2003), no. 3, 309–333.

[4] S. Drappeau, K. Pratt, and M. Radziwiłł, *One-level density estimates for Dirichlet $L$-functions with extended support*, Algebra & Number Theory **17** (2023), no. 4, 805–830.

[5] S. Sugiyama and A. I. Suriajaya, *Weighted one-level density of low-lying zeros of Dirichlet $L$-functions*, Research in Number Theory **8** (2022), article 55.

[6] T. Zhao, *The positivity technique and low-lying zeros of Dirichlet $L$-functions*, arXiv:2503.15832v2 (2026 revision).

[7] J. D. Vaaler, *Some extremal functions in Fourier analysis*, Bulletin of the American Mathematical Society (N.S.) **12** (1985), no. 2, 183–216.

[8] E. Carneiro, V. Chandee, and M. B. Milinovich, *Bounding $S(t)$ and $S_1(t)$ on the Riemann hypothesis*, Mathematische Annalen **356** (2013), no. 3, 939–968.

[9] H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika **20** (1973), no. 2, 119–134.

[10] H. Iwaniec and E. Kowalski, *Analytic Number Theory*, American Mathematical Society Colloquium Publications **53**, AMS, Providence, RI (2004).
