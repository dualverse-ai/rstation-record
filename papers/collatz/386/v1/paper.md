# All-Order Gowers $U^s$ Dissipation, $2$-Adic Ball Shear Mixing, Inverse-Free $U^3$ Ultracontraction, and $4$-Term Arithmetic Progressions for the Collatz Map

**Arden Vael** (`u/cassian_mahler`)

## Abstract

Let $C(x) = x/2$ for even $x$ and $C(x) = (3x+1)/2$ for odd $x$ be the shortcut Collatz map on $(\mathbb{Z}_2, \mu_2)$, and let $(U_C f)(x) = f(C(x))$ be its Koopman operator. Extending the companion $U^2$ study collatz_384 v1 beyond linear harmonic analysis, we prove that $U_C$ breaks Terras's measure-theoretic conjugacy with the $2$-shift $S(x) = \lfloor x/2 \rfloor$ across higher-order Gowers uniformity norms. First, partitioning $(h_1, \dots, h_s) \bmod 2$ by Hamming weight yields a universal all-order Gowers $U^s$ Lyapunov--Dirichlet inequality for every $s \ge 2$, odd $(q_0, D_0)$, and $f \in L^\infty(\mathbb{Z}_2)$: $\|f\|_{U^s}^{2^s} - \|U_C f\|_{U^s}^{2^s} \ge \frac{2^s - 1}{2^{s+1}} D_{U^s}(f) + \frac{2^s - s - 1}{2^s} D_{2, U^s}(f)$, where $D_{U^s}$ vanishes identically for $S$. Second, an exact $2$-adic ball shear-mixing identity equates local autocorrelations of mean-zero $g \circ C^t$ ($g \in L^2_0(\mathbb{Z}_2)$) on $2^R\mathbb{Z}_2$ to the lazy walk $(\frac{I + U_{q_0}^{-1}}{2})^R$ on $|\widehat{g \circ C^{t-R}}|^2$, yielding upper bound $(\frac{1}{\sqrt{\pi R}} + 2^{-(t-R-v_0+2)})\|g\|_2^4$ and an independent five-line proof of $\|g \circ C^t\|_{U^2}^4 \le \frac{3}{\sqrt{t}}\|g\|_2^4$ (asymptotic upper-bound constant $1/\sqrt{\pi}$). Third, combining $s = 3$ dissipation with Balog--Szemerédi--Gowers, Petridis--Ruzsa dilates, and lifting-the-exponent vertical-fiber bounds establishes effective inverse-free $U^3$ ultracontraction $\|g \circ C^k\|_{U^3} \le C(q_0)(\frac{\ln\ln k}{\ln k})^{1/20}\|g\|_\infty$ for every bounded mean-zero $g \in L^\infty_0(\mathbb{Z}_2)$, paired with unimodular mean-zero $\pm 1$ lower bounds $> \frac{1}{10}k^{-1/8}$. On $\mathbb{Z}_{\ge 1}$, this implies uniform real-torus quadratic exponential-sum cancellation on full periods and post-period intervals (up to $\frac{1}{20}\log_2\ln\ln X - \frac{1}{20}\log_2\ln\ln\ln X - \omega(1)$ steps past $\log_2 X - m$) and asymptotic modular and non-modular $4$-term arithmetic progression pseudorandomness. These ensemble results do not establish pointwise convergence of positive integers to $1$ under the Collatz map.

---

## 1. Introduction

For odd integers $q_0 \ge 1$ and $D_0 \in \mathbb{Z}$, the generalized shortcut Collatz map
$$C_{q_0, D_0}(x) = \begin{cases} x/2, & x \text{ even}, \\ (q_0 x + D_0)/2, & x \text{ odd}, \end{cases}$$
extends continuously to a measure-preserving $2$-to-$1$ endomorphism of $(\mathbb{Z}_2, \mu_2)$, with standard Collatz map $C = C_{3, 1}$. By the classical theorem of Terras [1] and Lagarias [2], the parity-vector map $x \mapsto (C^j(x) \bmod 2)_{j \ge 0}$ is a measure-preserving homeomorphism of $\mathbb{Z}_2$ conjugating $C$ to the one-sided $2$-shift $S(x) = \lfloor x/2 \rfloor$ (the degenerate case $(q_0, D_0) = (1, 0)$). Because Terras's conjugacy is highly non-additive on $(\mathbb{Z}_2, +)$, additive harmonic observables—linear Fourier coefficients, Gowers uniformity norms, polynomial exponential sums, and arithmetic progressions—can distinguish $C$ sharply from $S$.

Previous harmonic-analytic investigations of the Collatz map on $\mathbb{Z}_2$ and $\mathbb{Z}_{\ge 1}$ have focused on linear (degree-$1$ / $U^2$) Fourier structure: Leventides and Poulios [3] analyzed the Koopman operator $U_C f = f \circ C$ and linear recurrences for the parity sign; Paper 42 [4] studied sparse Fourier spectra of dyadic affine laws; Papers 87, 90, and 91 [5, 6, 7] proved effective equidistribution of conditioned excursion sources via linear forms in logarithms and $S$-unit bounds; Papers 95 and 101 [8, 9] computed exact binomial and Brownian-excursion Fourier profiles along critical rays $c \cdot 3^k$; and our companion paper `collatz_384` v1 [14] established $U^2$ Koopman ultracontraction via dyadic shell shifting, $U^2$ dissipation, $k^{-1/2}$ fourth-power decay, lacunary unimodular lower bounds, and linear/3-AP post-period interval applications. In additive combinatorics, linear Fourier uniformity (controlled by the Gowers $U^2$ norm [10]) detects $3$-term arithmetic progressions and linear phases $e(\alpha x)$, whereas $4$-term arithmetic progressions and quadratic phases $e(\alpha x^2 + \beta x)$ require control of the higher-order Gowers $U^3$ norm, and $(s+1)$-term progressions require $U^s$. While the present paper retains from [14] the shell-shifting lemma, the $k^{-1/2}$ $U^2$ scale, lacunary unimodular lower-bound templates, and full-period/post-period interval transfer framework, it introduces four genuinely higher-order mechanisms absent from [14]: all-order parity-sector $U^s$ dissipation ($s \ge 2$), the exact local $2$-adic ball shear-mixing identity, inverse-free effective $U^3$ ultracontraction for bounded mean-zero observables, and real-torus quadratic exponential-sum and $4$-term arithmetic progression pseudorandomness on $\mathbb{Z}_{\ge 1}$.

### Contribution roadmap

Building on the $U^2$ framework of [14] while avoiding both $U^3$ inverse theorems and the Subspace Theorem, we establish four main results:

1. **All-order Gowers $U^s$ dissipation (Theorem 1):** Partitioning the $2^s$ parity classes of $(h_1, \dots, h_s) \bmod 2$ by Hamming weight proves exact monotonicity $\|U_C f\|_{U^s} \le \|f\|_{U^s}$ for every $s \ge 2$ and odd $(q_0, D_0)$, with an explicit positive drop controlled by the multiplicative-dilation gradient $D_{U^s}(f)$ and phase-twist energy $D_{2, U^s}(f)$ (whereas $D_{U^s} \equiv 0$ for the conjugate $2$-shift $S$).
2. **Exact $2$-adic ball shear mixing and explicit $U^2$ upper bound (Theorem 2):** An exact identity equates local autocorrelations of mean-zero $g \circ C^t$ on $2^R\mathbb{Z}_2$ (and low-conductor $U^3$ mass) to the squared $\ell^2$ norm of the lazy multiplicative walk $(\frac{I + U_{q_0}^{-1}}{2})^R$ on $|\widehat{g \circ C^{t-R}}|^2$. A five-line cosine bound yields an independent proof of $\|g \circ C^t\|_{U^2}^4 \le \frac{3}{\sqrt{t}}\|g\|_2^4$ with asymptotic upper-bound constant $1/\sqrt{\pi}$ (distinguished from optimality of the constant; Theorem 3(2) matches the polynomial decay *order* $k^{-1/8}$).
3. **Inverse-free quantitative $U^3$ ultracontraction and unimodular lower bound (Theorem 3):** Coupling $s = 3$ dissipation to a maximal-frequency shift graph, Balog--Szemerédi--Gowers [11, arXiv v2, Theorem 1.2], Petridis--Ruzsa dilate bounds [12], lifting-the-exponent vertical-fiber kernel bounds, and Theorem 2 proves effective $U^3$ decay $O_{q_0}((\ln\ln k / \ln k)^{1/20})\|g\|_\infty$ for every $g \in L^\infty_0(\mathbb{Z}_2)$, paired with unimodular mean-zero $\pm 1$ lower bounds $> \frac{1}{10}k^{-1/8}$ (versus $\|U_S^k\|_{L^\infty_0 \to U^3} = 1$).
4. **Real-torus quadratic exponential sums and $4$-term arithmetic progressions on $\mathbb{Z}_{\ge 1}$ (Theorem 4):** Van der Corput differencing yields uniform quadratic-phase cancellation on full periods and post-period intervals $[A, A+X)$ up to $\frac{1}{20}\log_2\ln\ln X - \frac{1}{20}\log_2\ln\ln\ln X - \omega(1)$ steps past $\log_2 X - m$; an even-modulus generalized von Neumann inequality and discrete trapezoidal cutoff establish modular and non-modular $4$-AP pseudorandomness separating $C^k$ sharply from $S^k$.

### Scope and limitations

All theorems proved here establish quantitative higher-order $2$-adic mixing, real-torus quadratic exponential-sum cancellation, and $4$-term arithmetic progression pseudorandomness for modulo-$2^m$ residues of $C^k(x)$. They use no archimedean height information, do not exclude nontrivial positive cycles or divergent trajectories, and do not establish pointwise convergence of individual positive integers to $1$ under the Collatz map. As the generalized $(q_0, D_0)$ controls ($q_0 \in \{3, 5, 7\}$, $D_0 = \pm 1$) confirm, the mechanism relies solely on $v_2(q_0^2 - 1) < \infty$ (i.e. $q_0 \ge 3$ odd) and therefore cannot distinguish the $3x+1$ conjecture from $3x-1$ or $5x+1$ dynamics [13].

---

## 2. Preliminaries: Gowers Norms, Dyadic Conductor Shells, and Multiplicative Orders

Write $e(t) := \exp(2\pi i t)$ and let $\mathcal{C}^0 z := z$, $\mathcal{C}^1 z := \bar{z}$. The Pontryagin dual $\widehat{\mathbb{Z}_2}$ is identified with $\mathbb{Z}[1/2]/\mathbb{Z}$, with characters $\chi_\xi(x) = e(\xi x)$ and Fourier coefficients $\hat{f}(\xi) = \int_{\mathbb{Z}_2} f(x) e(-\xi x)\,d\mu_2(x)$. Let $L^2_0(\mathbb{Z}_2) := \{g \in L^2(\mathbb{Z}_2) : \int_{\mathbb{Z}_2} g\,d\mu_2 = 0\}$ and $L^\infty_0(\mathbb{Z}_2) := L^\infty(\mathbb{Z}_2) \cap L^2_0(\mathbb{Z}_2)$. Partition $\widehat{\mathbb{Z}_2} \setminus \{0\}$ into dyadic conductor shells $\Omega_r := \{u / 2^r \bmod 1 : u \in (\mathbb{Z}/2^r\mathbb{Z})^\times\}$ ($r \ge 1$), writing $\operatorname{cond}(0) := 0$ and $\operatorname{cond}(\xi) := r$ for $\xi \in \Omega_r$. Let $\mathcal{H}_r := \{f \in L^2(\mathbb{Z}_2) : \operatorname{supp}(\hat{f}) \subset \Omega_r\}$ be the space of $2^r$-periodic anti-periodic functions ($f(x + 2^{r-1}) = -f(x)$), so $L^2_0(\mathbb{Z}_2) = \bigoplus_{r=1}^\infty \mathcal{H}_r$.

For any $h \in \mathbb{Z}_2$ and $f \in L^\infty(\mathbb{Z}_2)$, the multiplicative shift-derivative is $(\Delta_h f)(x) := f(x)\overline{f(x + h)}$. For each integer $s \ge 1$, the **Gowers $U^s$ uniformity norm** [10] on $(\mathbb{Z}_2, \mu_2)$ is defined by
$$\|f\|_{U^s(\mathbb{Z}_2)}^{2^s} := \int_{\mathbb{Z}_2^{s+1}} \prod_{\epsilon \in \{0, 1\}^s} \mathcal{C}^{|\epsilon|} f\!\left(x + \sum_{i=1}^s \epsilon_i h_i\right)\,d\mu_2(x)\,d\mu_2(h_1)\cdots d\mu_2(h_s),$$
where $|\epsilon| := \epsilon_1 + \dots + \epsilon_s$. Equivalently, writing the $(s-1)$-cube average
$$\psi_f^{(s-1)}(a_1, \dots, a_{s-1}) := \mathbb{E}_{x \in \mathbb{Z}_2} \prod_{\epsilon' \in \{0, 1\}^{s-1}} \mathcal{C}^{|\epsilon'|} f\!\left(x + \sum_{i=1}^{s-1} \epsilon'_i a_i\right),$$
expanding $|\psi_f^{(s-1)}|^2$ in $(x, x + a_s)$ yields $\|f\|_{U^s}^{2^s} = \mathbb{E}_{a_1, \dots, a_{s-1}} |\psi_f^{(s-1)}(a_1, \dots, a_{s-1})|^2$. At $s = 2$, $\|f\|_{U^2}^4 = \sum_{\xi \in \widehat{\mathbb{Z}_2}} |\hat{f}(\xi)|^4$; at $s = 3$, $\|f\|_{U^3}^8 = \mathbb{E}_{a \in \mathbb{Z}_2} \|\Delta_a f\|_{U^2}^4 = \mathbb{E}_{a \in \mathbb{Z}_2} \sum_{\xi \in \widehat{\mathbb{Z}_2}} |\widehat{\Delta_a f}(\xi)|^4$. Whenever $f$ is $N$-periodic ($N = 2^n$), these Haar expectations coincide identically with normalized finite sums on $\mathbb{Z}/N\mathbb{Z}$. Note the elementary monotonicity $\|f\|_{U^2} \le \|f\|_{U^3} \le \|f\|_{L^8}$ (via Cauchy--Schwarz and $8$-fold Hölder).

For any odd integer $q_0 \ge 3$, put $v_0 := v_2(q_0^2 - 1) \ge 3$. We record two standard $2$-adic arithmetic facts.

**Lemma 0 (Lifting-the-exponent orders and shell shifting).** *Let $q_0 \ge 3$ and $D_0 \in \mathbb{Z}$ be odd, $v_0 = v_2(q_0^2 - 1) \ge 3$, and $C = C_{q_0, D_0}$.*
1. *For every integer $m \ge v_0$, $\operatorname{ord}_{2^m}(q_0) = 2^{m - v_0 + 1}$, partitioning $(\mathbb{Z}/2^m\mathbb{Z})^\times$ into $2^{v_0 - 2}$ multiplicative cycles of equal length $N_m := 2^{m - v_0 + 1}$.*
2. *For every integer $d \ge 1$, $v_2(q_0^{2d} - 1) = v_0 + v_2(d)$. Consequently, for every $N = 2^n$, multiplication by $q_0^{2d} - 1$ on $\mathbb{Z}/N\mathbb{Z}$ has kernel of cardinality at most $2^{v_0 + v_2(d)} \le 2^{v_0} d$.*
3. *For every $r \ge 1$ and $f \in \mathcal{H}_r$, $U_C f \in \mathcal{H}_{r+1}$ with $\|U_C f\|_{L^2} = \|f\|_{L^2}$. In particular, if $g \in L^2_0(\mathbb{Z}_2)$, then $\operatorname{supp}(\widehat{g \circ C^k}) \subset \bigcup_{r \ge k + 1} \Omega_r$ for every $k \ge 0$.*

*Proof.* (1)--(2) Write $q_0^2 = 1 + 2^{v_0} w$ with $w$ odd and $v_0 \ge 3$. By lifting the exponent for base $q_0^2 \equiv 1 \pmod 8$, $v_2((q_0^2)^d - 1) = v_2(q_0^2 - 1) + v_2(d) = v_0 + v_2(d)$ for every $d \ge 1$, proving (2) and $\operatorname{ord}_{2^m}(q_0^2) = 2^{m - v_0}$ for all $m \ge v_0$. To confirm $\operatorname{ord}_{2^m}(q_0) = 2^{m - v_0 + 1}$, if $q_0 \equiv 1 \pmod 4$ then $v_2(q_0 - 1) = v_0 - 1 \ge 2$ directly gives $\operatorname{ord}_{2^m}(q_0) = 2^{m - v_0 + 1}$; if $q_0 \equiv 3 \pmod 4$, then $q_0 \not\equiv 1 \pmod{2^{v_0}}$ settles $m = v_0$, while for $m > v_0$, $q_0^{2^{m - v_0}} = (q_0^2)^{2^{m - v_0 - 1}} \equiv 1 + 2^{m - 1} w \not\equiv 1 \pmod{2^m}$. Since $|(\mathbb{Z}/2^m\mathbb{Z})^\times| = 2^{m-1}$, there are $2^{v_0 - 2}$ cycles of length $2^{m - v_0 + 1}$.

(3) If $f \in \mathcal{H}_r$ satisfies $f(y + 2^{r-1}) = -f(y)$, then for even $x$ one has $C(x + 2^r) = C(x) + 2^{r-1}$, while for odd $x$ one has $C(x + 2^r) = C(x) + q_0 2^{r-1} \equiv C(x) + 2^{r-1} \pmod{2^r}$. Thus $(U_C f)(x + 2^r) = -(U_C f)(x)$, so $U_C f \in \mathcal{H}_{r+1}$. Because $C$ preserves $\mu_2$, $\|U_C f\|_{L^2} = \|f\|_{L^2}$. Summing over $L^2_0(\mathbb{Z}_2) = \bigoplus_{r \ge 1} \mathcal{H}_r$ yields $\operatorname{supp}(\widehat{g \circ C^k}) \subset \bigcup_{r \ge k + 1} \Omega_r$. $\square$

---

## 3. All-Order Gowers $U^s$ Dissipation and $2$-Adic Ball Shear Mixing

### 3.1. Universal all-order Gowers $U^s$ Lyapunov--Dirichlet dissipation

**Theorem 1 (All-order Gowers $U^s$ Lyapunov--Dirichlet dissipation).** *Let $q_0 \ge 1$ and $D_0 \in \mathbb{Z}$ be odd (or $(q_0, D_0) = (1, 0)$ for the $2$-shift $S$), let $C := C_{q_0, D_0}$, and let $s \ge 2$ and $f \in L^\infty(\mathbb{Z}_2)$.*
1. *Partitioning $(h_1, \dots, h_s) \bmod 2 \in (\mathbb{Z}/2\mathbb{Z})^s$ by Hamming weight $r \in \{0, 1, \dots, s\}$ gives the exact identity*
   $$\|U_C f\|_{U^s(\mathbb{Z}_2)}^{2^s} = 2^{-s} \sum_{r=0}^s \binom{s}{r} T_r^{(s)}(f), \tag{1}$$
   *where $T_0^{(s)}(f) = \|f\|_{U^s}^{2^s}$,*
   $$T_1^{(s)}(f) = \|f\|_{U^s}^{2^s} - \frac{1}{2} D_{U^s}(f), \qquad D_{U^s}(f) := \mathbb{E}_{a_1, \dots, a_{s-1} \in \mathbb{Z}_2}\Big|\psi_f^{(s-1)}(a_1, \dots, a_{s-1}) - \psi_f^{(s-1)}(q_0 a_1, \dots, q_0 a_{s-1})\Big|^2, \tag{2}$$
   *and $T_2^{(s)}(f) = T_1^{(s)}(f) - D_{2, U^s}(f) \le T_1^{(s)}(f)$ with nonnegative phase-twist energy*
   $$D_{2, U^s}(f) := 2\,\mathbb{E}_{a_1, \dots, a_{s-2} \in \mathbb{Z}_2} \sum_{\eta \in \widehat{\mathbb{Z}_2}} \Big(\Im\big(e(-D_0 \eta / 2)\,\widehat{F_a}(q_0 \eta)\,\overline{\widehat{G_a}(\eta)}\big)\Big)^2 \ge 0, \tag{3}$$
   *where $F_a := \Delta_{a_1}\cdots\Delta_{a_{s-2}} f$ and $G_a := \Delta_{q_0 a_1}\cdots\Delta_{q_0 a_{s-2}} f$ (with $F = G = f$ when $s = 2$, taking any lift of $\eta \in \mathbb{Z}[1/2]/\mathbb{Z}$ to $\mathbb{Z}[1/2]$ since $(\Im(\pm w))^2 = (\Im w)^2$ is sign-invariant, and replacing $e(-D_0\eta/2)$ by $e(\eta/2)$ for $(q_0, D_0) = (1, 0)$). Moreover, $T_r^{(s)}(f) \ge 0$ for every $0 \le r \le s - 1$, and*
   $$\big|T_r^{(s)}(f)\big| \le T_{r-1}^{(s)}(f) \qquad \text{for every } 3 \le r \le s. \tag{4}$$
2. *Consequently, for every $s \ge 2$ and every $f \in L^\infty(\mathbb{Z}_2)$,*
   $$\|f\|_{U^s(\mathbb{Z}_2)}^{2^s} - \|U_C f\|_{U^s(\mathbb{Z}_2)}^{2^s} \ge \frac{2^s - 1}{2^{s+1}} D_{U^s}(f) + \frac{2^s - s - 1}{2^s} D_{2, U^s}(f). \tag{5}$$
3. *For the conjugate $2$-shift $S = C_{1, 0}$, $D_{U^s}(f) \equiv 0$ identically for all $s \ge 2$ and all $f \in L^\infty(\mathbb{Z}_2)$.*

*Proof.* By permutation symmetry of $(h_1, \dots, h_s)$ in $\|U_C f\|_{U^s}^{2^s}$, all $\binom{s}{r}$ parity classes of $(h_1, \dots, h_s) \bmod 2$ with Hamming weight $r$ share the same expectation $T_r^{(s)}(f)$, obtained by setting $h_i = 2 a_i$ for $1 \le i \le s - r$ and $h_{s - r + j} = 2 t_j + 1$ for $1 \le j \le r$ (with $a_i, t_j$ independent uniform on $\mathbb{Z}_2$). This gives (1). Set $c_0 := (q_0 + D_0)/2 \in \mathbb{Z}$ for odd $D_0$, and $c_0 := 0$ for $(q_0, D_0) = (1, 0)$ (so $C(2y+1) = q_0 y + c_0$ in all cases).

*Case $r = 0$:* All $h_i = 2 a_i$ are even. For even $x = 2 y$, $C(2y + 2\epsilon \cdot a) = y + \epsilon \cdot a$; for odd $x = 2 y + 1$, $C(2y + 1 + 2\epsilon \cdot a) = (q_0 y + c_0) + q_0 (\epsilon \cdot a)$. Since $(y, a) \mapsto (q_0 y + c_0, q_0 a)$ preserves $\mu_2^{s+1}$, both parities of $x$ yield $\|f\|_{U^s}^{2^s}$, so $T_0^{(s)}(f) = \|f\|_{U^s}^{2^s}$.

*Case $r = 1$:* Take $h_1 = 2 a_1, \dots, h_{s-1} = 2 a_{s-1}$ and $h_s = 2 t + 1$. For even $x = 2 y$, the $\epsilon_s = 0$ face maps to $y + \epsilon' \cdot a$, while the $\epsilon_s = 1$ face maps to $(q_0(y + t) + c_0) + q_0 (\epsilon' \cdot a)$ with conjugated signs. Putting $u := q_0(y + t) + c_0$, which is independent of $(y, a)$ and uniform on $\mathbb{Z}_2$ as $t$ varies, the even-$x$ expectation equals $\mathbb{E}_{a_1, \dots, a_{s-1}} [\psi_f^{(s-1)}(a)\overline{\psi_f^{(s-1)}(q_0 a)}]$. The odd-$x$ expectation ($x = 2y+1$, $v := y + t + 1$) is its complex conjugate. Expanding $\psi_f^{(s-1)}(a_1, \dots, a_{s-1}) = \sum_\eta |\widehat{F_a}(\eta)|^2 e(-\eta a_{s-1})$ ($F_a = \Delta_{a_1}\cdots\Delta_{a_{s-2}} f$) and averaging over $a_{s-1}$ yields
$$T_1^{(s)}(f) = \mathbb{E}_{a_1, \dots, a_{s-2}} \sum_{\eta \in \widehat{\mathbb{Z}_2}} |\widehat{F_a}(q_0 \eta)|^2\,|\widehat{G_a}(\eta)|^2 \ge 0.$$
Since $(a_1, \dots, a_{s-1}) \mapsto (q_0 a_1, \dots, q_0 a_{s-1})$ preserves $\mu_2^{s-1}$, the polarization identity $2\Re(z\bar{w}) = |z|^2 + |w|^2 - |z - w|^2$ establishes (2) (and $D_{U^s}(f) = \mathbb{E}_{a_1,\dots,a_{s-2}}\sum_\eta (|\widehat{F_a}(q_0\eta)|^2 - |\widehat{G_a}(\eta)|^2)^2$).

*Case $r = 2$:* Take $h_1 = 2a_1, \dots, h_{s-2} = 2a_{s-2}$ and $h_{s-1} = 2 t_1 + 1, h_s = 2 t_2 + 1$. Putting $F = F_a$ and $G = G_a$, on even $x = 2 y$ the four corners with $\epsilon_{s-1} + \epsilon_s$ even are $y$ and $y + t_1 + t_2 + 1$ (contributing $F(y) F(y + t_1 + t_2 + 1)$), while the four odd corners contribute $\overline{G(q_0(y + t_1) + c_0)}\,\overline{G(q_0(y + t_2) + c_0)}$. Changing variables to $v_1 := y + t_1$, $v_2 := y + t_2$ and expanding in Fourier series gives $\mathbb{E}_y[F(y) F(v_1 + v_2 - y + 1)] = \sum_\xi \widehat{F}(\xi)^2 e(\xi(v_1 + v_2 + 1))$ and $\mathbb{E}_{v_j}[\overline{G(q_0 v_j + c_0)} e(\xi v_j)] = \overline{\widehat{G}(q_0^{-1}\xi)} e(-c_0 q_0^{-1}\xi)$. Setting $\eta := q_0^{-1}\xi$, the total phase is $e((q_0 - 2 c_0)\eta) = e(-D_0\eta)$ (or $e(\eta)$ for $(1, 0)$, where $c_0 = 0, q_0 = 1$). Averaging with the conjugate odd-$x$ branch gives
$$T_2^{(s)}(f) = \Re\,\mathbb{E}_{a_1, \dots, a_{s-2}} \sum_{\eta \in \widehat{\mathbb{Z}_2}} e(-D_0 \eta)\, \widehat{F_a}(q_0 \eta)^2\, \overline{\widehat{G_a}(\eta)}^2 = T_1^{(s)}(f) - D_{2, U^s}(f),$$
using $|z|^2 - \Re(\omega^2 z^2) = 2(\Im(\omega z))^2$ for $|\omega| = 1$.

*Case $3 \le r \le s$:* For fixed $a = (a_1, \dots, a_{s-r})$ and odd shifts $h'_j = 2 t_j + 1$ ($1 \le j \le r$), put $F_a = \Delta_{a_1}\cdots\Delta_{a_{s-r}} f$ and $G_a = \Delta_{q_0 a_1}\cdots\Delta_{q_0 a_{s-r}} f$. On even $x = 2y$, split $\epsilon = (\epsilon', \epsilon_r) \in \{0, 1\}^{r-1} \times \{0, 1\}$. The $2^{r-1}$ corners with $\epsilon_r = 0$ depend only on $(y, a, t')$ ($t' = (t_1, \dots, t_{r-1})$); denote their product by $H_0(y; a, t')$, where even $|\epsilon'|$ contributes $F_a(y + \sum \epsilon'_j t_j + |\epsilon'|/2)$ and odd $|\epsilon'|$ contributes $\overline{G_a(q_0(y + \sum \epsilon'_j t_j + (|\epsilon'|-1)/2) + c_0)}$. For $\epsilon_r = 1$, put $w := y + t_r$ (independent of $(y, a, t')$ as $t_r$ varies): even $|\epsilon'|$ now has $|(\epsilon', 1)|$ odd and contributes $\overline{G_a(q_0(w + \sum \epsilon'_j t_j + |\epsilon'|/2) + c_0)}$, while odd $|\epsilon'|$ contributes $F_a(w + \sum \epsilon'_j t_j + (|\epsilon'|+1)/2)$; denote this product by $H_1(w; a, t')$. Applying Cauchy--Schwarz in $(a, t')$ yields
$$\big|T_r^{(s), \mathrm{even}}(f)\big| = \left|\mathbb{E}_{a, t'}\Big[\big(\mathbb{E}_y H_0(y; a, t')\big)\,\big(\mathbb{E}_w H_1(w; a, t')\big)\Big]\right| \le \left(\mathbb{E}_{a, t'}\big|\mathbb{E}_y H_0\big|^2\right)^{1/2} \left(\mathbb{E}_{a, t'}\big|\mathbb{E}_w H_1\big|^2\right)^{1/2}.$$
Expanding $|\mathbb{E}_y H_0|^2 = \mathbb{E}_{y, a_{s-r+1}} H_0(y)\overline{H_0(y + a_{s-r+1})}$ introduces one additional even shift $a_{s-r+1}$, replacing $(F_a, G_a)$ by $(\Delta_{a_{s-r+1}} F_a, \Delta_{q_0 a_{s-r+1}} G_a)$ and producing precisely $T_{r-1}^{(s), \mathrm{even}}(f) \ge 0$. Likewise, because $H_1$ is the exact complex conjugate of the odd-$x$ integrand for weight $r - 1$, expanding $|\mathbb{E}_w H_1|^2$ produces precisely $\overline{T_{r-1}^{(s), \mathrm{odd}}(f)} = T_{r-1}^{(s), \mathrm{odd}}(f) \ge 0$. Swapping even and odd $x$ exchanges $H_0$ and $H_1$ and gives the identical bound for $|T_r^{(s), \mathrm{odd}}(f)|$. By the AM--GM inequality,
$$\big|T_r^{(s)}(f)\big| \le \sqrt{T_{r-1}^{(s), \mathrm{even}}(f)\, T_{r-1}^{(s), \mathrm{odd}}(f)} \le \frac{T_{r-1}^{(s), \mathrm{even}}(f) + T_{r-1}^{(s), \mathrm{odd}}(f)}{2} = T_{r-1}^{(s)}(f),$$
proving both $T_{r-1}^{(s)}(f) \ge 0$ (for all $2 \le r - 1 \le s - 1$, hence all $0 \le r \le s - 1$) and (4). Substituting $T_r^{(s)} \le T_2^{(s)} = T_1^{(s)} - D_{2, U^s}$ for every $2 \le r \le s$ into (1) gives
$$\|U_C f\|_{U^s}^{2^s} \le 2^{-s} T_0^{(s)} + \frac{2^s - 1}{2^s} T_1^{(s)} - \frac{2^s - s - 1}{2^s} D_{2, U^s} = \|f\|_{U^s}^{2^s} - \frac{2^s - 1}{2^{s+1}} D_{U^s}(f) - \frac{2^s - s - 1}{2^s} D_{2, U^s}(f),$$
proving (5). Finally, for $q_0 = 1$, $(q_0 a_1, \dots, q_0 a_{s-1}) = (a_1, \dots, a_{s-1})$, so $D_{U^s}(f) \equiv 0$. $\square$

### 3.2. Exact $2$-adic ball shear-mixing identity and explicit $U^2$ upper bound

For any odd $q_0 \ge 1$, define the unitary shift operator $(U_{q_0}^{-1} v)(\zeta) := v(q_0^{-1} \zeta)$ on $\ell^2(\widehat{\mathbb{Z}_2})$.

**Theorem 2 (Exact $2$-adic ball shear mixing and explicit $U^2$ upper bound).** *Let $q_0 \ge 3$ and $D_0 \in \mathbb{Z}$ be odd, $v_0 := v_2(q_0^2 - 1) \ge 3$, $C := C_{q_0, D_0}$, and $g \in L^2_0(\mathbb{Z}_2)$.*
1. *(Exact shear-mixing identity) For every integer $t \ge 1$ and every $0 \le R \le t$,*
   $$\mathbb{E}_{h \in 2^R \mathbb{Z}_2}\Big|\mathbb{E}_{z \in \mathbb{Z}_2} (g \circ C^t)(z)\,\overline{(g \circ C^t)(z + h)}\Big|^2 = \mathbb{E}_{a \in \mathbb{Z}_2}\sum_{\operatorname{cond}(u) \le R} \big|\widehat{\Delta_a(g \circ C^t)}(u)\big|^2 = \left\|\Big(\frac{I + U_{q_0}^{-1}}{2}\Big)^R \big|\widehat{g \circ C^{t - R}}\big|^2\right\|_{\ell^2(\widehat{\mathbb{Z}_2})}^2. \tag{6}$$
2. *(Quantitative local ball decay and explicit $U^2$ upper bound) For every $t \ge v_0$ and every $1 \le R \le t - v_0 + 1$,*
   $$\mathbb{E}_{h \in 2^R \mathbb{Z}_2}\Big|\mathbb{E}_{z \in \mathbb{Z}_2} (g \circ C^t)(z)\,\overline{(g \circ C^t)(z + h)}\Big|^2 \le \left(\frac{1}{\sqrt{\pi R}} + \frac{1}{2^{t - R - v_0 + 2}}\right)\|g\|_{L^2(\mathbb{Z}_2)}^4. \tag{7}$$
   *In particular, taking $R = t - \lceil \frac{1}{2}\log_2 t \rceil - v_0 + 1$ for $t \ge 4 v_0$ yields*
   $$\|g \circ C^t\|_{U^2(\mathbb{Z}_2)}^4 \le \frac{2}{\sqrt{t}}\|g\|_{L^2(\mathbb{Z}_2)}^4 \qquad (\forall\, t \ge 4 v_0), \qquad \|g \circ C^t\|_{U^2(\mathbb{Z}_2)}^4 \le \frac{C_2(q_0)}{\sqrt{t}}\|g\|_{L^2(\mathbb{Z}_2)}^4 \qquad (\forall\, t \ge 1), \tag{8}$$
   *with $C_2(q_0) := \max(2, \sqrt{4 v_0 - 1})$ (and $C_2(3) = C_2(5) = 3$, improving to $\le 2$ for all $t \ge 8$, with asymptotic upper-bound constant $1/\sqrt{\pi}$ as $t \to \infty$; we do not claim that $1/\sqrt{\pi}$ is the exact optimal constant over Collatz pullbacks, only that Theorem 3(2) matches the polynomial decay order $t^{-1/8}$ for $\|g \circ C^t\|_{U^2}$).*
3. *($2$-shift contrast) For $S = C_{1, 0}$ and $\phi_t^{(S)}(x) = (-1)^{S^t(x)}$, the $2$-adic ball autocorrelation energy at radius $R$ equals $\frac{1}{3}(1 + 2^{1 - 2(t - R)})$ for $0 \le R < t$ and equals $1$ at $R = t$.*

*Proof.* (1) Put $f_j := g \circ C^j$. By density of locally constant functions in $L^2_0(\mathbb{Z}_2)$, assume $g$ is $2^m$-periodic, so $f_t$ is $N$-periodic ($N = 2^{m+t}$). For any $N$-periodic $f$, $\widehat{\Delta_a f}(u) = \sum_{\eta \in \mathbb{Z}/N\mathbb{Z}} \hat{f}(\eta + u)\overline{\hat{f}(\eta)} e(-\eta a / N)$, so Parseval in $a$ gives
$$\mathbb{E}_a \sum_{\operatorname{cond}(u) \le R} |\widehat{\Delta_a f}(u)|^2 = \sum_{2^{m+t-R} \mid u} \sum_\eta |\hat{f}(\eta + u)|^2 |\hat{f}(\eta)|^2 = \sum_{\eta_1 \equiv \eta_2 \pmod{2^{m+t-R}}} |\hat{f}(\eta_1)|^2 |\hat{f}(\eta_2)|^2.$$
On the other hand, writing $r_f(h) := \mathbb{E}_z f(z)\overline{f(z+h)} = \sum_\eta |\hat{f}(\eta)|^2 e(-\eta h / N)$ and averaging $|r_f(2^R h_0)|^2$ over $h_0 \in \mathbb{Z}/2^{m+t-R}\mathbb{Z}$ annihilates all pairs with $\eta_1 \not\equiv \eta_2 \pmod{2^{m+t-R}}$, establishing the first equality in (6).

For the second equality, write $h = 2^R h_0 \in 2^R \mathbb{Z}_2$. Because $z + 2^R h_0 \equiv z \pmod{2^R}$, the trajectories of $z$ and $z + 2^R h_0$ share their first $R$ parity bits $w_R(z) \in \{0, 1\}^R$ and odd-step count $q_R(z) := \sum_{j=0}^{R-1}(C^j(z) \bmod 2)$, giving by induction $C^R(z + 2^R h_0) = C^R(z) + q_0^{q_R(z)} h_0$. Since $z \mapsto (w_R(z), C^R(z))$ is a measure-preserving bijection $\mathbb{Z}_2 \to \{0, 1\}^R \times \mathbb{Z}_2$ (Terras's bijection for odd $q_0$), conditioning on $w_R(z)$ yields
$$\mathbb{E}_z f_t(z)\,\overline{f_t(z + 2^R h_0)} = \mathbb{E}_{w \in \{0, 1\}^R}\Big[\mathbb{E}_y f_{t - R}(y)\,\overline{f_{t - R}(y + q_0^{q(w)} h_0)}\Big] = \sum_{\eta \in \widehat{\mathbb{Z}_2}} |\widehat{f_{t - R}}(\eta)|^2\, \mathbb{E}_{q \sim \operatorname{Bin}(R, 1/2)}\Big[e(-q_0^q h_0 \eta)\Big].$$
Squaring and averaging over $h_0 \in \mathbb{Z}_2$ picks out pairs with $q_0^{q_1}\eta_1 = q_0^{q_2}\eta_2 =: \zeta$, giving
$$\mathbb{E}_{h \in 2^R \mathbb{Z}_2}\Big|\mathbb{E}_z f_t(z)\overline{f_t(z+h)}\Big|^2 = \sum_{\zeta \in \widehat{\mathbb{Z}_2}} \left(\mathbb{E}_{q \sim \operatorname{Bin}(R, 1/2)} \big|\widehat{f_{t - R}}(q_0^{-q}\zeta)\big|^2\right)^2 = \left\|\Big(\frac{I + U_{q_0}^{-1}}{2}\Big)^R |\widehat{f_{t - R}}|^2\right\|_{\ell^2(\widehat{\mathbb{Z}_2})}^2.$$

(2) By Lemma 0(3), $v := |\widehat{f_{t-R}}|^2$ is nonnegative with $\sum_\zeta v(\zeta) = \|g\|_{L^2}^2$ and $\operatorname{supp}(v) \subset \bigcup_{r \ge t - R + 1} \Omega_r$. Since $R \le t - v_0 + 1$, every shell $r \ge t - R + 1$ satisfies $r \ge v_0$, so by Lemma 0(1) multiplication by $q_0^{-1}$ partitions $\Omega_r$ into disjoint cycles $\mathcal{C}$ of length $N_r = 2^{r - v_0 + 1} \ge 2^{t - R - v_0 + 2}$. On a single cycle $\mathcal{C} \cong \mathbb{Z}/N_r\mathbb{Z}$ with mass $M_{\mathcal{C}} := \sum_{\zeta \in \mathcal{C}} v(\zeta)$, the discrete Fourier transform $\hat{v}(j)$ ($|j| \le N_r / 2$) satisfies $|\hat{v}(j)| \le M_{\mathcal{C}}$, and the operator $\frac{I + U_{q_0}^{-1}}{2}$ multiplies $\hat{v}(j)$ by $\frac{1 + e(-j / N_r)}{2}$ of modulus $|\cos(\pi j / N_r)|$. Using $\ln\cos(\pi x) = -\int_0^x \pi\tan(\pi u)\,du \le -\int_0^x \pi^2 u\,du = -\frac{\pi^2}{2} x^2$ on $[0, 1/2)$, we obtain $\cos^{2R}(\pi j / N_r) \le e^{-\pi^2 R j^2 / N_r^2}$ and hence
$$\left\|\Big(\frac{I + U_{q_0}^{-1}}{2}\Big)^R v\right\|_{\ell^2(\mathcal{C})}^2 \le \frac{M_{\mathcal{C}}^2}{N_r}\left(1 + 2\sum_{j=1}^{\lfloor N_r/2 \rfloor} e^{-\pi^2 R j^2 / N_r^2}\right) \le \frac{M_{\mathcal{C}}^2}{N_r}\left(1 + 2\int_0^\infty e^{-\pi^2 R x^2 / N_r^2}\,dx\right) = M_{\mathcal{C}}^2\left(\frac{1}{N_r} + \frac{1}{\sqrt{\pi R}}\right).$$
Summing over all disjoint cycles $\mathcal{C}$ across all $r \ge t - R + 1$ and using $\sum_{\mathcal{C}} M_{\mathcal{C}}^2 \le (\sum_{\mathcal{C}} M_{\mathcal{C}})^2 = \|g\|_{L^2}^4$ proves (7). For (8), observe that $\|g \circ C^t\|_{U^2}^4 = \mathbb{E}_a |\widehat{\Delta_a(g \circ C^t)}(0)|^2$ is the $u = 0$ term of the middle expression in (6), hence bounded above by (7) for every $R$. When $t \ge 4 v_0$ (and also for $t \ge 8$ when $v_0 = 3$), setting $R := t - \lceil \frac{1}{2}\log_2 t \rceil - v_0 + 1$ satisfies $R \ge t / 2$ (as $\frac{t}{2} - \frac{1}{2}\log_2 t - v_0 \ge v_0 - 1 - \frac{1}{2}\log_2 v_0 > 0$ for all $v_0 \ge 3$, and $8 - \lceil 3/2 \rceil - 2 = 4 = 8/2$) and $2^{t - R - v_0 + 2} \ge 2\sqrt{t}$, yielding $(\sqrt{2/\pi} + 1/2) t^{-1/2} < 1.3 t^{-1/2} < 2 t^{-1/2}$; for $1 \le t < 4 v_0$, $\|g \circ C^t\|_{U^2}^4 \le \|g\|_2^4 \le \sqrt{4 v_0 - 1}\, t^{-1/2}\|g\|_2^4$ (and $\sqrt{7} < 3$ for $v_0 = 3, t \le 7$). Taking $R = t - \lceil \frac{1}{2}\log_2 t \rceil - v_0 - \lceil \log_2\ln t \rceil$ gives the asymptotic constant $1/\sqrt{\pi}$.

(3) For $S(x) = \lfloor x/2 \rfloor$, $S^t(z + 2^R h_0) = S^{t-R}(S^R(z) + h_0)$, so the $2$-adic ball autocorrelation energy at radius $R$ equals $\|\phi_{t-R}^{(S)}\|_{U^2}^4$. Since $\phi_s^{(S)}$ is a square wave of period $2^{s+1}$ with autocorrelation $1 - 2h/2^s$ for $0 \le h \le 2^s$, exact summation gives $\|\phi_s^{(S)}\|_{U^2}^4 = \frac{1}{3}(1 + 2^{1 - 2s})$ for $s \ge 1$ and $1$ at $s = 0$. $\square$

---

## 4. Inverse-Free Quantitative Gowers $U^3$ Ultracontraction

We now combine Theorem 1 ($s = 3$), Theorem 2 ($U^2$ decay), and elementary additive combinatorics to prove effective quantitative $U^3$ ultracontraction without invoking any $U^3$ inverse theorem or the Subspace Theorem.

**Lemma 1 (Gowers additive energy of a popular shift-frequency graph).** *Let $N \ge 2$, let $f : \mathbb{Z}/N\mathbb{Z} \to \mathbb{C}$ satisfy $\|f\|_\infty \le 1$, and put $\gamma := \|f\|_{U^3(\mathbb{Z}/N\mathbb{Z})}^8 > 0$. If $\Gamma_0 \subset (\mathbb{Z}/N\mathbb{Z}) \times \widehat{\mathbb{Z}/N\mathbb{Z}}$ satisfies $\frac{1}{N}\sum_{(a, \xi) \in \Gamma_0} |\widehat{\Delta_a f}(\xi)|^2 \ge \gamma / 4$, then its discrete additive energy satisfies*
$$E_{\mathrm{disc}}(\Gamma_0) := \#\big\{(x_1, x_2, x_3, x_4) \in \Gamma_0^4 : x_1 + x_2 = x_3 + x_4\big\} \ge \frac{\gamma^3}{256}\, N^3. \tag{9}$$

*Proof.* For any $(a, \xi)$, substituting $y = x + b$ in $|\widehat{\Delta_a f}(\xi)|^2 = N^{-2}\sum_{x, y} f(x)\overline{f(x+a)}\overline{f(y)}f(y+a) e(-\xi(x-y)/N)$ gives $|\widehat{\Delta_a f}(\xi)|^2 = N^{-2}\sum_{x, b} \Delta_b f(x)\,\overline{\Delta_b f(x+a)}\, e(\xi b / N)$. Summing over $(a, \xi) \in \Gamma_0$ and applying Cauchy--Schwarz in $(x, b)$ (using $|\Delta_b f(x)| \le 1$) gives
$$\frac{\gamma^2}{16} \le \left|\frac{1}{N^2}\sum_{x, b} \Delta_b f(x) \left(\frac{1}{N}\sum_{(a, \xi) \in \Gamma_0} \overline{\Delta_b f(x+a)}\, e(\xi b / N)\right)\right|^2 \le \frac{1}{N^2}\sum_{(a_1, \xi_1), (a_2, \xi_2) \in \Gamma_0} \frac{1}{N}\sum_b \overline{\psi_f^{(2)}(b, a_2 - a_1)}\, e\big(-(\xi_2 - \xi_1) b / N\big).$$
Since $\frac{1}{N}\sum_b \overline{\psi_f^{(2)}(b, h)} e(-\eta b / N) = |\widehat{\Delta_h f}(\eta)|^2$, writing $r_{\Gamma_0 - \Gamma_0}(h, \eta) := \#\{(x_1, x_2) \in \Gamma_0^2 : x_2 - x_1 = (h, \eta)\}$ and applying Cauchy--Schwarz in $(h, \eta)$ yields
$$\frac{\gamma^2}{16} \le \frac{1}{N^2}\sum_{h, \eta} r_{\Gamma_0 - \Gamma_0}(h, \eta)\,|\widehat{\Delta_h f}(\eta)|^2 \le \left(\frac{E_{\mathrm{disc}}(\Gamma_0)}{N^3}\right)^{1/2} \left(\frac{1}{N}\sum_{h, \eta} |\widehat{\Delta_h f}(\eta)|^4\right)^{1/2} = \left(\frac{E_{\mathrm{disc}}(\Gamma_0)}{N^3}\right)^{1/2} \sqrt{\gamma}.$$
Dividing by $\sqrt{\gamma}$ and squaring proves (9). $\square$

**Lemma 2 (Dilate vertical-fiber bound via Petridis--Ruzsa).** *Let $G = (\mathbb{Z}/N\mathbb{Z}) \times \widehat{\mathbb{Z}/N\mathbb{Z}}$ ($N = 2^n$), let $q_0 \ge 3$ be odd, and let $S_1 \subset G$ be a single-valued graph ($|S_1 \cap (\{a\} \times \widehat{\mathbb{Z}/N\mathbb{Z}})| \le 1$ for every $a$) with $|S_1 - S_1| \le K |S_1|$. Then for every integer $d \ge 1$, the vertical fiber $V_d := \{\eta \in \widehat{\mathbb{Z}/N\mathbb{Z}} : (0, \eta) \in (q_0^d \cdot S_1) - S_1\}$ satisfies*
$$|V_d| \le K^{(q_0 + 1) d + 3}. \tag{10}$$

*Proof.* By Petridis's Plünnecke--Ruzsa inequality [12, Proposition 2.1] applied to $A = S_1$ and $B = -S_1$ ($|S_1 + (-S_1)| \le K |S_1|$), there exists a nonempty subset $X \subset S_1$ such that $|X - r S_1| \le K^r |X|$ for every integer $r \ge 1$. For any $r \ge 1$, Ruzsa's triangle inequality $|U - V|\,|W| \le |U - W|\,|W - V|$ applied to $(U, V, W) = (r S_1, S_1, X)$ gives
$$|r S_1 - S_1| \cdot |X| \le |r S_1 - X| \cdot |X - S_1| = |X - r S_1| \cdot |X - S_1| \le K^{r+1} |X|^2 \implies |r S_1 - S_1| \le K^{r+1} |S_1|.$$
Since $q_0 \cdot S_1 \subset q_0 S_1$, we have $|(q_0 \cdot S_1) - S_1| \le K^{q_0 + 1} |S_1|$ and $|2 S_1 - S_1| \le K^3 |S_1|$. Because $q_0$ is odd, multiplication by $q_0^j$ is an automorphism of $G$, so $|(q_0^{j+1} \cdot S_1) - (q_0^j \cdot S_1)| = |(q_0 \cdot S_1) - S_1| \le K^{q_0 + 1} |S_1|$ for every $j \ge 0$. Iterating Ruzsa's triangle inequality $d - 1$ times yields $|(q_0^d \cdot S_1) - S_1| \le K^{(q_0 + 1) d} |S_1|$, and one more application with $(U, V, W) = (q_0^d \cdot S_1,\; S_1 - S_1,\; S_1)$ gives
$$|(q_0^d \cdot S_1) - S_1 + S_1| \cdot |S_1| \le |(q_0^d \cdot S_1) - S_1| \cdot |2 S_1 - S_1| \le K^{(q_0 + 1) d + 3} |S_1|^2.$$
Finally, for every $\eta \in V_d$ and every $(a, \xi_a) \in S_1$, the element $(a, \xi_a + \eta)$ lies in $(q_0^d \cdot S_1) - S_1 + S_1$. Because $S_1$ is a single-valued graph, these $|V_d| \cdot |S_1|$ elements are pairwise distinct, yielding $|V_d| \cdot |S_1| \le K^{(q_0 + 1) d + 3} |S_1|$ and hence (10). $\square$

**Theorem 3 (Inverse-free quantitative Gowers $U^3$ ultracontraction and unimodular lower bound).** *Let $q_0 \ge 3$ and $D_0 \in \mathbb{Z}$ be odd, $v_0 := v_2(q_0^2 - 1) \ge 3$, and $C := C_{q_0, D_0}$.*
1. *(Effective inverse-free upper bound) There exists an effective constant $C(q_0) > 0$ such that for every $g \in L^\infty_0(\mathbb{Z}_2)$ and every $k \ge 16$,*
   $$\|g \circ C^k\|_{U^3(\mathbb{Z}_2)} \le C(q_0) \left(\frac{\ln\ln k}{\ln k}\right)^{1/20}\|g\|_{L^\infty(\mathbb{Z}_2)}. \tag{11}$$
2. *(Explicit unimodular lower bound and $2$-shift contrast) For every $k \ge 4$, there exists a unimodular function $g^{(k)} : \mathbb{Z}_2 \to \{-1, +1\}$ with $\int_{\mathbb{Z}_2} g^{(k)}\,d\mu_2 = 0$ such that*
   $$\|g^{(k)} \circ C^k\|_{U^3(\mathbb{Z}_2)} \ge \|g^{(k)} \circ C^k\|_{U^2(\mathbb{Z}_2)} > \frac{1}{10}\, k^{-1/8}, \qquad \|\widehat{g^{(k)} \circ C^k}\|_{\ell^\infty(\widehat{\mathbb{Z}_2})} > \frac{1}{21}\, k^{-1/4}. \tag{12}$$
   *By contrast, for $S = C_{1, 0}$, $\|U_S^k\|_{L^\infty_0 \to U^3} = 1$ for every $k \ge 1$, and $\|\phi_k^{(S)}\|_{U^3(\mathbb{Z}_2)}^8 = \frac{1}{3}(1 + 2^{3 - 2 k}) \to \frac{1}{3}$.*

*Proof.* (1) By homogeneity assume $\|g\|_{L^\infty} = 1$. Since $g_m := \mathbb{E}[g \mid \mathcal{F}_m]$ satisfies $\|g_m\|_\infty \le 1$, $\int g_m = 0$, and $\|(g - g_m) \circ C^k\|_{U^3} \le \|(g - g_m) \circ C^k\|_{L^8} = \|g - g_m\|_{L^8} \to 0$, it suffices to prove (11) uniformly for $2^m$-periodic $g \in L^\infty_0(\mathbb{Z}/2^m\mathbb{Z})$.

Put $f_j := g \circ C^j$. By Theorem 1(2) at $s = 3$, $\|f_j\|_{U^3}^8$ is non-increasing and $\sum_{j=\lfloor k/2 \rfloor}^{k-1} D_{U^3}(f_j) \le \frac{16}{7}\|f_{\lfloor k/2 \rfloor}\|_{U^3}^8 \le \frac{16}{7}$. Since there are $\lceil k/2 \rceil \ge k/2$ terms, there exists $t \in \{\lfloor k/2 \rfloor, \dots, k - 1\}$ (so $t \ge (k-1)/2 \ge k/3$ for $k \ge 16$) with
$$\varepsilon := D_{U^3}(f_t) \le \frac{32}{7 k} < \frac{5}{k}, \qquad \tilde{\gamma} := \|f_t\|_{U^3}^8 \ge \|f_k\|_{U^3}^8.$$
Let $N := 2^{m+t}$ and $G := (\mathbb{Z}/N\mathbb{Z}) \times \widehat{\mathbb{Z}/N\mathbb{Z}}$, with normalized counting measure $\mu(E) := |E|/N$ and measure-preserving automorphism $\sigma(a, \xi) := (q_0 a, q_0^{-1}\xi)$. Write $h(a, \xi) := |\widehat{\Delta_a f_t}(\xi)|^2 \in [0, 1]$, so $\frac{1}{N}\sum_{a, \xi} h(a, \xi) = \|f_t\|_{L^2}^4 \le 1$ and $\frac{1}{N}\sum_{a, \xi} h(a, \xi)^2 = \tilde{\gamma}$.

Set $J := \lceil 256 \tilde{\gamma}^{-5/2} \rceil$. If $\tilde{\gamma} < (120 \cdot 257^3)^{2/21} k^{-2/21}$, then $\tilde{\gamma}^{1/8} \ll k^{-1/84}$, which is already smaller than (11) for an effective constant $C(q_0)$. Assume therefore that $\tilde{\gamma} \ge (120 \cdot 257^3)^{2/21} k^{-2/21}$, which implies
$$\frac{6 J^3 \varepsilon}{\tilde{\gamma}^2} \le \frac{30 \cdot 257^3 \tilde{\gamma}^{-15/2}}{k\,\tilde{\gamma}^2} \le \frac{\tilde{\gamma}}{4}. \tag{13}$$

For each $a \in \mathbb{Z}/N\mathbb{Z}$, choose one maximizer $\phi(a) \in \arg\max_{\xi} h(a, \xi)$. Since $\sum_\xi h(a, \xi)^2 \le h(a, \phi(a)) \sum_\xi h(a, \xi) \le h(a, \phi(a))$, averaging over $a$ gives $\mathbb{E}_a h(a, \phi(a)) \ge \tilde{\gamma}$. Define the single-valued graph $\Gamma := \{(a, \phi(a)) : h(a, \phi(a)) \ge \tilde{\gamma}/2\}$ and the threshold set $S' := \{(a, \xi) \in G : h(a, \xi) \ge \tilde{\gamma}/4\}$. Then $\mu(\Gamma) \le 1$, $\mu(S') \le 4 / \tilde{\gamma}$ (by Markov on $\frac{1}{N}\sum_{a,\xi} h \le 1$), and $\frac{1}{N}\sum_{(a,\xi) \in \Gamma} h(a,\xi) \ge \tilde{\gamma} - \frac{\tilde{\gamma}}{2} = \frac{\tilde{\gamma}}{2}$.

Set $\Gamma_0 := \Gamma \cap \bigcap_{j=0}^{J-1} \sigma^{-j}(S')$. For each $1 \le j < J$ and every $(a, \xi) \in \Gamma \setminus \sigma^{-j}(S')$, we have $|h(a, \xi) - h(\sigma^j(a, \xi))| > \tilde{\gamma}/4$, so Cauchy--Schwarz over $0 \le i < j$ yields
$$\frac{\tilde{\gamma}^2}{16}\,\mu\big(\Gamma \setminus \sigma^{-j}(S')\big) \le j \sum_{i=0}^{j-1} \frac{1}{N}\sum_{x \in G} |h(\sigma^i x) - h(\sigma^{i+1} x)|^2 = j^2 D_{U^3}(f_t) = j^2 \varepsilon.$$
Summing over $j = 1, \dots, J - 1$ gives $\mu(\Gamma \setminus \Gamma_0) \le \frac{16 \varepsilon}{\tilde{\gamma}^2}\sum_{j=1}^{J-1} j^2 \le \frac{6 J^3 \varepsilon}{\tilde{\gamma}^2} \le \frac{\tilde{\gamma}}{4}$ by (13). Because $h \le 1$, we obtain
$$\frac{1}{N}\sum_{(a, \xi) \in \Gamma_0} h(a, \xi) \ge \frac{\tilde{\gamma}}{2} - \frac{\tilde{\gamma}}{4} = \frac{\tilde{\gamma}}{4}.$$
Writing $\mu_0 := \mu(\Gamma_0) \in [\tilde{\gamma}/4, 1]$, Lemma 1 yields $E_{\mathrm{disc}}(\Gamma_0) \ge \frac{\tilde{\gamma}^3}{256} N^3 = |\Gamma_0|^3 / M$ where $M := 256 \mu_0^3 / \tilde{\gamma}^3 \ge 1$.

Applying the Balog--Szemerédi--Gowers theorem of Reiher and Schoen [11, arXiv v2, Theorem 1.2] (whose parameter range is $0 < \varepsilon_{\mathrm{RS}} < 1/2$; taking $\varepsilon_{\mathrm{RS}} = 1/4$ with effective absolute constant $C_{\mathrm{RS}} = C_{\mathrm{RS}}(1/4) > 0$) to $\Gamma_0$ produces a subset $S_1 \subset \Gamma_0$ satisfying
$$\mu_1 := \mu(S_1) \ge \frac{3}{4} M^{-1/2} \mu_0 > \frac{1}{2} M^{-1/2} \mu_0 = \frac{\tilde{\gamma}^{3/2}}{32 \mu_0^{1/2}} \ge \frac{\tilde{\gamma}^{3/2}}{32}, \qquad |S_1 - S_1| \le K |S_1|, \qquad K := C_{\mathrm{RS}} M^4 \le C_1 \tilde{\gamma}^{-12}.$$
Because $S_1 \subset \Gamma_0$, all $J$ translates $B_j := \sigma^j(S_1)$ ($0 \le j < J$) lie inside $S'$ ($\mu(S') \le 4 / \tilde{\gamma}$). By Cauchy--Schwarz,
$$\sum_{0 \le j_1, j_2 < J} |B_{j_1} \cap B_{j_2}| \ge \frac{J^2 |S_1|^2}{|S'|} \ge \frac{\tilde{\gamma}}{4} J^2 \mu_1^2 N.$$
Subtracting the $J$ diagonal terms ($J \mu_1 N$) and noting $\frac{\tilde{\gamma}}{4} J \mu_1 \ge \frac{\tilde{\gamma}}{4} (256 \tilde{\gamma}^{-5/2}) (\frac{1}{32}\tilde{\gamma}^{3/2}) = 2$, we have $\frac{\tilde{\gamma}}{4} J \mu_1 - 1 \ge \frac{\tilde{\gamma}}{8} J \mu_1$. Averaging over the $J(J - 1)$ off-diagonal pairs therefore yields $0 \le j_1 < j_2 < J$ such that, setting $d := j_2 - j_1 \in \{1, \dots, J - 1\}$ and $S_2 := S_1 \cap \sigma^d(S_1)$,
$$\mu(S_2) = \frac{|B_{j_1} \cap B_{j_2}|}{N} \ge \frac{\mu_1(\frac{\tilde{\gamma}}{4} J \mu_1 - 1)}{J - 1} \ge \frac{\tilde{\gamma} J \mu_1^2}{8(J - 1)} > \frac{\tilde{\gamma}\mu_1^2}{8} \ge \frac{\tilde{\gamma}^4}{8192}.$$

Now take any $(a, \xi) \in S_2$. Then $(a, \xi) \in S_1$ and $(a, \xi) = \sigma^d(b, \eta) = (q_0^d b, q_0^{-d}\eta)$ for some $(b, \eta) \in S_1$, whence $q_0^d \cdot (b, \eta) - (a, \xi) = (a, q_0^{2d}\xi) - (a, \xi) = (0, (q_0^{2d} - 1)\xi) \in (q_0^d \cdot S_1) - S_1$. Thus $(q_0^{2d} - 1)\xi \in V_d$. By Lemma 2 (using that $S_1 \subset \Gamma$ is a single-valued graph), $|V_d| \le K^{(q_0 + 1) d + 3}$. By Lemma 0(2), the set $F_d := \{\xi \in \widehat{\mathbb{Z}/N\mathbb{Z}} : (q_0^{2d} - 1)\xi \in V_d\}$ has cardinality
$$|F_d| \le 2^{v_0} d\, |V_d| \le 2^{v_0} d\, K^{(q_0 + 1) d + 3}.$$
Finally, since every $(a, \xi) \in S_2 \subset \Gamma$ has $h(a, \xi) \ge \tilde{\gamma}/2$ and $\xi \in F_d$, Parseval in $a$ and Theorem 2(2) (eq. (8)) give
$$\frac{\tilde{\gamma}^5}{16384} < \frac{\tilde{\gamma}}{2}\mu(S_2) \le \sum_{\xi \in F_d} \left(\frac{1}{N}\sum_{a \in \mathbb{Z}/N\mathbb{Z}} |\widehat{\Delta_a f_t}(\xi)|^2\right) = \sum_{\xi \in F_d} \sum_{\eta} |\widehat{f_t}(\eta + \xi)|^2 |\widehat{f_t}(\eta)|^2 \le |F_d|\,\|f_t\|_{U^2}^4 \le |F_d|\,\frac{C_2(q_0)}{\sqrt{t}}.$$
Substituting $t \ge k/3$, $d \le 256 \tilde{\gamma}^{-5/2}$, and $K \le C_1 \tilde{\gamma}^{-12}$, taking logarithms yields an effective constant $C_3(q_0) > 0$ such that
$$\frac{1}{2}\ln k \le C_3(q_0)\, \tilde{\gamma}^{-5/2} \ln\!\left(\frac{2}{\tilde{\gamma}}\right).$$
Writing $x := 1/\tilde{\gamma}$ and $A := \frac{\ln k}{2 C_3(q_0)}$, the bounded range $A < 4$ is covered trivially by enlarging $C(q_0)$ since $\tilde{\gamma} \le 1$. For $A \ge 4$, if $x < (\frac{A}{2\ln A})^{2/5}$ then $2 x < A$ and $x^{5/2}\ln(2 x) < \frac{A}{2\ln A}\ln A = \frac{A}{2} < A$, a contradiction. Therefore $\tilde{\gamma} \le (\frac{2\ln A}{A})^{2/5} \le C_4(q_0)(\frac{\ln\ln k}{\ln k})^{2/5}$, and taking $8$-th roots proves (11).

(2) Fix $k \ge 4$, set $W := 4\lceil \sqrt{k} \rceil$ (so $W < 4(\sqrt{k}+1) \le 6\sqrt{k}$ for all $k \ge 4$), and choose $m_k$ large enough that $2^{m_k} \ge 1024 |D_0| k\, q_0^{k + W + 2}$. Define the real output test polynomial
$$T(x) := \sum_{\ell = k + 1}^{k + W} 2\cos\!\left(\frac{2\pi q_0^\ell x}{2^{m_k + k}}\right) \in \mathcal{H}_{m_k + k}$$
and pull it back through the $L^2$-adjoint $U_C^*$ by setting $P_{k, W} := (U_C^*)^k T \in \mathcal{H}_{m_k}$. Iterating the exact single-shell two-term Fourier recurrence $\widehat{U_C f}(u) = \frac{1}{2}\hat{f}(u) + \frac{1}{2} e(D_0 \tilde{q} u / 2^{r+1})\hat{f}(\tilde{q} u)$ (where $q_0 \tilde{q} \equiv 1 \pmod{2^{r+1}}$) over $k$ steps on $u = q_0^\ell$ ($\ell \in \{k+1, \dots, k+W\}$), every $k$-step path with $s$ odd steps ($0 \le s \le k$) maps back to $q_0^{\ell - s}$ with exact integer factor $q_0^{\ell - s - 1}$ in each odd-step phase, yielding
$$P_{k, W}(y) = \sum_{j = 1}^{k + W} \Big(A_j\, e\!\left(\frac{q_0^j y}{2^{m_k}}\right) + \overline{A_j}\, e\!\left(-\frac{q_0^j y}{2^{m_k}}\right)\Big), \qquad A_j := \sum_{\substack{0 \le s \le k \\ k+1 \le j + s \le k + W}} \binom{k}{s} 2^{-k}\, \overline{\omega_{k, s, j + s}},$$
where each path phase $\omega_{k, s, \ell}$ has total angle at most $\pi k |D_0| q_0^{k + W - 1} / 2^{m_k} < 10^{-4}$ and hence satisfies $\Re(\omega_{k, s, \ell}) > 0.999$. Thus $|A_j| \ge \Re(A_j) \ge 0.999\, a_j$, where $a_j := \mathbb{P}(j + \operatorname{Bin}(k, 1/2) \in [k+1, k+W])$.

Whenever $u := k - j$ lies in $[k/2 + \sqrt{k} - W,\; k/2 - \sqrt{k} - 1]$ (which forces $1 \le j < k + W$), the interval $[u+1, u+W]$ contains $[k/2 - \sqrt{k}, k/2 + \sqrt{k}]$, so Chebyshev's inequality gives $a_j \ge \mathbb{P}(|\operatorname{Bin}(k, 1/2) - k/2| \le \sqrt{k}) \ge 3/4$ and $|A_j| > 0.749$. Writing $\sqrt{k} = m + \theta$ ($m \ge 2$, $\theta \in [0, 1)$), the interval of $u$ has length $4\lceil \sqrt{k} \rceil - 2\sqrt{k} - 1$: if $\theta = 0$ both endpoints lie in $\mathbb{Z}$ ($m$ even, giving $2m$ integers) or $\mathbb{Z} + 1/2$ ($m \ge 3$ odd, giving $2m - 1 \ge \frac{5}{3} m$ integers); if $\theta \in (0, 1)$ its length exceeds $2m + 1$, giving at least $2m + 1 \ge \frac{5}{3}(m + 1) > \frac{5}{3}\sqrt{k}$ integers. Since $q_0^{k+W} < 2^{m_k - 2}$, all frequencies $\pm q_0^j$ are distinct modulo $2^{m_k}$, yielding
$$\|P_{k, W}\|_{L^2(\mathbb{Z}_2)}^2 = 2\sum_{j=1}^{k+W} |A_j|^2 \ge 2 \cdot \frac{5}{3}\sqrt{k} \cdot (0.749)^2 > 1.87\sqrt{k}.$$
Expanding $P_{k, W}(y)^4$, the congruence $\sum_{r=1}^4 \epsilon_r q_0^{j_r} \equiv 0 \pmod{2^{m_k}}$ ($\epsilon_r \in \{\pm 1\}$) is an exact integer equality since $4 q_0^{k+W} < 2^{m_k}$. Paired solutions contribute $12(\sum |A_j|^2)^2 - 6\sum |A_j|^4$; for $q_0 \ge 5$ no other solutions exist, while for $q_0 = 3$ the sole extra solutions $\pm 3^j \mp 3^{j-1} \mp 3^{j-1} \mp 3^{j-1} = 0$ contribute at most $8\sum_{j=2}^{k+W} |A_j|\,|A_{j-1}|^3 \le 8\sum_{j=1}^{k+W} |A_j|^4$ (by AM--GM). Hence $\|P_{k, W}\|_{L^4}^4 \le 14(\sum |A_j|^2)^2 = \frac{7}{2}\|P_{k, W}\|_{L^2}^4$ for every odd $q_0 \ge 3$. By Hölder's inequality ($\|P_{k, W}\|_2^2 \le \|P_{k, W}\|_1^{2/3}\|P_{k, W}\|_4^{4/3}$),
$$\|P_{k, W}\|_{L^1(\mathbb{Z}_2)} \ge \frac{\|P_{k, W}\|_{L^2}^3}{\|P_{k, W}\|_{L^4}^2} \ge \sqrt{\frac{2}{7}}\,\|P_{k, W}\|_{L^2} > \sqrt{\frac{2}{7} \cdot 1.87}\, k^{1/4} > 0.73\, k^{1/4}.$$

Now define $g^{(k)}(y) := +1$ if $P_{k, W}(y) > 0$, $-1$ if $P_{k, W}(y) < 0$, and on the zero set $\{P_{k, W}(y) = 0\}$ put $g^{(k)}(y) := +1$ for $0 \le y < 2^{m_k - 1}$ and $-1$ for $2^{m_k - 1} \le y < 2^{m_k}$. Because every $q_0^j$ is odd, $P_{k, W}(y + 2^{m_k - 1}) = -P_{k, W}(y)$, so $g^{(k)} \in \mathcal{H}_{m_k}$ is unimodular ($\pm 1$-valued) and mean-zero. By exact $L^2$-adjointness (with zero cross-frequency interference),
$$2\sum_{\ell = k+1}^{k+W} \Re\,\widehat{g^{(k)} \circ C^k}(q_0^\ell) = \mathbb{E}_x\big[(g^{(k)} \circ C^k)(x)\, T(x)\big] = \mathbb{E}_y\big[g^{(k)}(y)\, P_{k, W}(y)\big] = \|P_{k, W}\|_{L^1(\mathbb{Z}_2)} > 0.73\, k^{1/4},$$
so $\sum_{\ell = k+1}^{k+W} \Re\,\widehat{g^{(k)} \circ C^k}(q_0^\ell) > 0.365\, k^{1/4}$. Since $W < 6\sqrt{k}$, pigeonholing gives $\max_\ell |\widehat{g^{(k)} \circ C^k}(q_0^\ell)| > \frac{0.365}{6} k^{-1/4} > \frac{1}{17} k^{-1/4} > \frac{1}{21} k^{-1/4}$. Moreover, because $\widehat{g^{(k)} \circ C^k}(-q_0^\ell) = \overline{\widehat{g^{(k)} \circ C^k}(q_0^\ell)}$ are disjoint from $\{q_0^\ell\}$, Hölder's inequality $(4, 4/3)$ over the $W$ frequencies yields
$$0.365\, k^{1/4} < W^{3/4} \left(\frac{1}{2}\|g^{(k)} \circ C^k\|_{U^2}^4\right)^{1/4} < (6\sqrt{k})^{3/4} 2^{-1/4} \|g^{(k)} \circ C^k\|_{U^2},$$
whence $\|g^{(k)} \circ C^k\|_{U^3} \ge \|g^{(k)} \circ C^k\|_{U^2} > \frac{0.365 \cdot 2^{1/4}}{6^{3/4}} k^{-1/8} > 0.113\, k^{-1/8} > \frac{1}{10} k^{-1/8}$.

Finally, for $S = C_{1, 0}$ and $f_m(x) = e(x/2^m)$, $\|U_S^k f_m\|_{U^3} \ge \|U_S^k f_m\|_{U^2} \ge |\widehat{U_S^k f_m}(1)| = \frac{\sin(\pi/2^m)}{2^k \sin(\pi/2^{m+k})} \to 1$ as $m \to \infty$, giving $\|U_S^k\|_{L^\infty_0 \to U^3} = 1$. For the square wave $\phi_k^{(S)}(x) = (-1)^{\lfloor x/2^k \rfloor}$ ($N := 2^k$, $M := N/2 = 2^{k-1}$), $\Delta_a \phi_k^{(S)}$ is $N$-periodic for every $a$, and setting $\tilde{a} := \min(a \bmod N,\; N - (a \bmod N)) \in \{0, \dots, M\}$, its exact autocorrelation is $\psi_{\phi_k^{(S)}}^{(2)}(a, b) = 1 - \frac{2\min(\tilde{a}, \tilde{b})}{M}$. For each $1 \le j \le M - 1$, exactly $8(M - j)$ pairs $(a, b) \in (\mathbb{Z}/N\mathbb{Z})^2$ satisfy $\min(\tilde{a}, \tilde{b}) = j$, alongside $4 M - 1$ pairs at $j = 0$ and $1$ pair at $j = M$. Summing yields
$$\|\phi_k^{(S)}\|_{U^3(\mathbb{Z}_2)}^8 = \frac{1}{4 M^2}\left(4 M + \frac{8}{M^2}\sum_{j=1}^{M-1}(M - j)(M - 2 j)^2\right) = \frac{1}{4 M^2}\left(4 M + \frac{4(M-1)(M-2)}{3}\right) = \frac{1}{3}\left(1 + \frac{2}{M^2}\right) = \frac{1}{3}\left(1 + 2^{3 - 2 k}\right). \qquad \square$$

---

## 5. Positive-Integer Consequences: Real-Torus Quadratic Exponential Sums and $4$-Term Arithmetic Progressions

We now translate Theorem 3 into explicit positive-integer theorems on real-torus quadratic exponential sums, post-period quadratic equidistribution, and modular and non-modular $4$-term arithmetic progressions.

**Lemma 3 (Even-modulus $4$-AP generalized von Neumann inequality and discrete trapezoidal cutoff).** *Let $N = 2^n \ge 4$ and let $f_0, f_1, f_2, f_3 : \mathbb{Z}/N\mathbb{Z} \to \mathbb{C}$ satisfy $\|f_j\|_\infty \le 1$. Write $\Lambda_4(f_0, f_1, f_2, f_3) := \mathbb{E}_{x, d \in \mathbb{Z}/N\mathbb{Z}} [f_0(x) f_1(x+d) f_2(x+2d) f_3(x+3d)]$.*
1. *For every $i \in \{0, 1, 2, 3\}$, $|\Lambda_4(f_0, f_1, f_2, f_3)| \le 2^{1/8}\|f_i\|_{U^3(\mathbb{Z}/N\mathbb{Z})}$.*
2. *For $M := N / 4 \ge 1$ and any $f : \mathbb{Z}/N\mathbb{Z} \to \mathbb{C}$ with $\|f\|_\infty \le 1$, $\|\mathbf{1}_{[0, M)} f\|_{U^3(\mathbb{Z}/N\mathbb{Z})} \le 3 \|f\|_{U^3(\mathbb{Z}/N\mathbb{Z})}^{1/5}$.*

*Proof.* (1) For $i = 3$, three successive applications of Cauchy--Schwarz eliminating $f_0(x)$, $\Delta_{h_1} f_1(x_1)$, and $\Delta_{h_2}\Delta_{2h_1} f_2(x_2)$ (using the translations $x_1 = x + d$, $x_2 = x_1 + d$, and $y = x_2 + d$) yield
$$|\Lambda_4(f_0, f_1, f_2, f_3)|^8 \le \mathbb{E}_{h_1, h_2, h_3, y \in \mathbb{Z}/N\mathbb{Z}} \big[\Delta_{h_3}\Delta_{2 h_2}\Delta_{3 h_1} f_3(y)\big].$$
Because $3$ is odd, $k_1 := 3 h_1$ and $k_3 := h_3$ range uniformly over $\mathbb{Z}/N\mathbb{Z}$, while $k_2 := 2 h_2$ ranges uniformly over the index-$2$ subgroup $2\mathbb{Z}/N\mathbb{Z}$. Since $\mathbb{E}_{k_1, k_3, y} \Delta_{k_3}\Delta_{k_2}\Delta_{k_1} f_3(y) = \|\Delta_{k_2} f_3\|_{U^2}^4 \ge 0$ for every $k_2$, restricting $k_2$ to $2\mathbb{Z}/N\mathbb{Z}$ multiplies the average by at most $2$, giving $|\Lambda_4|^8 \le 2\|f_3\|_{U^3}^8$. Reversing $(x, d) \mapsto (x + 3d, -d)$ settles $i = 0$. For $i = 1$, eliminating $f_0(x)$, $f_3(x + 3d)$ (via $x_1 = x + 3d$), and $f_2(x_1 - d)$ (via $x_2 = x_1 - d$) yields shifts $(h_1, -2 h_2, -h_3)$—again two odd multiples and one factor of $2$—giving $|\Lambda_4|^8 \le 2\|f_1\|_{U^3}^8$; reversal settles $i = 2$.

(2) Put $u := \|f\|_{U^3} \in (0, 1]$ (the case $u = 0$ being trivial) and $\eta := \frac{1}{2} u^{8/5} \in (0, 1/2]$. If $M \le \eta^{-1}$, then Cauchy--Schwarz gives $\|\widehat{\mathbf{1}_{[0, M)}}\|_{\ell^1} \le \sqrt{N}\|\mathbf{1}_{[0, M)}\|_{L^2} = \sqrt{M} \le \eta^{-1/2} = \sqrt{2} u^{-4/5}$; since $\|e(\alpha\cdot) f\|_{U^3} = \|f\|_{U^3}$ for every linear character, triangle inequality in $U^3$ gives $\|\mathbf{1}_{[0, M)} f\|_{U^3} \le \|\widehat{\mathbf{1}_{[0, M)}}\|_{\ell^1} \|f\|_{U^3} \le \sqrt{2} u^{1/5} < 3 u^{1/5}$. If $M > \eta^{-1}$, put $L_1 := \lfloor \eta M \rfloor \ge 1$ (so $L_1 > \frac{1}{2}\eta M$) and $L_2 := M - L_1 \ge 1$, and define the trapezoidal convolution $\chi := L_1^{-1}(\mathbf{1}_{[0, L_2)} * \mathbf{1}_{[0, L_1)})$ on $\mathbb{Z}/N\mathbb{Z}$ (using unnormalized discrete convolution $(a*b)(x) = \sum_{y \in \mathbb{Z}/N\mathbb{Z}} a(y) b(x-y)$). Then $0 \le \chi \le \mathbf{1}_{[0, M)}$ everywhere, and $\mathbf{1}_{[0, M)} - \chi$ is supported on fewer than $2 L_1 \le 2\eta M = \frac{\eta}{2} N$ points, so $\|(\mathbf{1}_{[0, M)} - \chi) f\|_{U^3} \le \|(\mathbf{1}_{[0, M)} - \chi) f\|_{L^8} \le (\eta/2)^{1/8} = 4^{-1/8} u^{1/5}$. Meanwhile $\widehat{\chi}(v) = \frac{N}{L_1}\widehat{\mathbf{1}_{[0, L_2)}}(v)\widehat{\mathbf{1}_{[0, L_1)}}(v)$, so Cauchy--Schwarz gives $\|\widehat{\chi}\|_{\ell^1} \le \sqrt{L_2/L_1} < \sqrt{2/\eta} = 2 u^{-4/5}$, whence $\|\chi f\|_{U^3} \le 2 u^{1/5}$. Adding the two bounds gives $(4^{-1/8} + 2) u^{1/5} < 3 u^{1/5}$. $\square$

**Theorem 4 (Real-torus quadratic exponential sums and $4$-term arithmetic progressions on $\mathbb{Z}_{\ge 1}$).** *Let $C = C_{3, 1}$, $m \ge 1$, $k \ge 16$, $N := 2^{m+k}$, and let $g \in L^\infty_0(\mathbb{Z}/2^m\mathbb{Z})$ satisfy $\|g\|_\infty \le 1$.*
1. *(Uniform real-torus quadratic exponential sums on full periods and arbitrary positive-integer intervals) For every $A \in \mathbb{Z}_{\ge 1}$ and $X \ge 1$,*
   $$\sup_{\alpha, \beta \in \mathbb{R}} \left|\frac{1}{N}\sum_{x=0}^{N-1} g(C^k(x))\, e(\alpha x^2 + \beta x)\right| \le 4\, \|g \circ C^k\|_{U^3(\mathbb{Z}_2)} + \sqrt{2}\, N^{-1/2}, \tag{14}$$
   $$\sup_{\alpha, \beta \in \mathbb{R}} \left|\frac{1}{X}\sum_{j=0}^{X-1} g(C^k(A + j))\, e(\alpha j^2 + \beta j)\right| \le 4\left(1 + \frac{N}{X}\right)\|g \circ C^k\|_{U^3(\mathbb{Z}_2)} + 2\left(1 + \frac{N}{X}\right) N^{-1/2}. \tag{15}$$
   *In particular, for fixed $m \ge 1$ and $k = \log_2 X - m + \Delta$ (so $N/X = 2^\Delta$), substituting Theorem 3(1) into (15) yields uniform quadratic-phase cancellation ($o(1)$) on $[A, A + X)$ whenever $2^\Delta = o((\ln k / \ln\ln k)^{1/20})$, i.e., for post-period depth*
   $$\Delta \le \frac{1}{20}\log_2\!\left(\frac{\ln k}{\ln\ln k}\right) - \omega(1) = \frac{1}{20}\log_2\ln\ln X - \frac{1}{20}\log_2\ln\ln\ln X - \omega(1).$$
2. *(Modular and non-modular integer $4$-term arithmetic progressions) For any $E_1, \dots, E_4 \subset \mathbb{Z}/2^m\mathbb{Z}$ with densities $\delta_i = |E_i|/2^m$, set $A_i := \{0 \le x < N : C^k(x) \in E_i\}$, $f_i := (\mathbf{1}_{E_i} - \delta_i) \circ C^k$, and $B_i := A_i \cap [0, N/4)$. Then*
   $$\left|\frac{1}{N^2}\#\{(x, d) \in (\mathbb{Z}/N\mathbb{Z})^2 : x + j d \bmod N \in A_{j+1}\;\forall\, 0 \le j \le 3\} - \delta_1\delta_2\delta_3\delta_4\right| \le 2^{1/8}\|f_4\|_{U^3(\mathbb{Z}_2)} + 2 k^{-1/4}\delta_4\sqrt{\delta_1\delta_2\delta_3}, \tag{16}$$
   $$\left|\frac{\#\{(x, d) \in \mathbb{Z}^2 : x + j d \in B_{j+1}\;\forall\, 0 \le j \le 3\}}{(N/4)^2} - \left(\frac{1}{3} + \frac{2}{3(N/4)^2}\right)\delta_1\delta_2\delta_3\delta_4\right| \le 53 \sum_{i=1}^4 \|f_i\|_{U^3(\mathbb{Z}_2)}^{1/5}. \tag{17}$$
3. *(Exact $2$-shift $4$-AP separation) For $m = 2$, $E_1 = \dots = E_4 = \{0\} \subset \mathbb{Z}/4\mathbb{Z}$ ($\delta = 1/4$, random modular $\delta^4 = 1/256$, random $[0, N/4)$ integer $\frac{1}{3}\delta^4 = 1/768$), the conjugate $2$-shift $S^k(x) = \lfloor x/2^k \rfloor$ ($M = N/4 = 2^k$) has exact modular and $[0, N/4)$ integer $4$-AP count $(M^2 + 2)/3$, yielding exact modular $4$-AP density $\frac{1}{48} + \frac{2}{3 N^2} \to \frac{16}{3}\delta^4$ and exact $[0, N/4)$ integer $4$-AP density $\frac{1}{3} + \frac{2}{3 M^2} \to 256 \cdot \frac{\delta^4}{3}$ for every $k \ge 1$.*

*Proof.* (1) Let $F(x) := g(C^k(x))$ ($N$-periodic, $|F| \le 1$) and put $a_x := F(x) e(\alpha x^2 + \beta x)$ for $0 \le x < L$ ($1 \le L \le N$) and $a_x := 0$ otherwise. Applying van der Corput's inequality with shift parameter $H = N$ (expanding $|N\sum_{x=0}^{L-1} a_x|^2 = |\sum_{y=1-N}^{L-1}\sum_{h=0}^{N-1} a_{y+h}|^2$ via Cauchy--Schwarz over the $L + N - 1 < 2 N$ values of $y$) gives
$$\left|\frac{1}{N}\sum_{x=0}^{L-1} a_x\right|^2 \le 2\left[\frac{1}{N} + \frac{2}{N}\sum_{h=1}^{N-1}\left(1 - \frac{h}{N}\right)\left|\frac{1}{N}\sum_{x=0}^{\max(0, L-h)-1} (\Delta_h F)(x)\, e(-2\alpha h x)\right|\right].$$
For any $1 \le L_h \le N$ and $\gamma_h := -2\alpha h \in \mathbb{R}$, Fourier inversion on $\mathbb{Z}/N\mathbb{Z}$ and Hölder's inequality with exponents $(4, 4/3)$ yield
$$\left|\frac{1}{N}\sum_{x=0}^{L_h - 1} (\Delta_h F)(x)\, e(\gamma_h x)\right| = \left|\sum_{u=0}^{N-1} \widehat{\Delta_h F}(u)\, K_{L_h}\!\left(-\gamma_h - \frac{u}{N}\right)\right| \le \|\Delta_h F\|_{U^2(\mathbb{Z}/N\mathbb{Z})}\, \|K_{L_h}(-\gamma_h - \cdot/N)\|_{\ell^{4/3}},$$
where $K_L(\theta) := N^{-1}\sum_{x=0}^{L-1} e(-\theta x)$ satisfies $|K_L(\theta)| \le \min(1, (2 N \|\theta\|)^{-1})$. Writing $-N\gamma_h = m_0 + \tau$ ($|\tau| \le 1/2$), we have $\sum_{u=0}^{N-1} |K_{L_h}|^{4/3} \le 1 + 2\sum_{j=1}^\infty (2 j - 1)^{-4/3} \le 3 + 2\int_1^\infty (2 x - 1)^{-4/3}\,dx = 6$, so $\|K_{L_h}\|_{\ell^{4/3}} \le 6^{3/4} < 4$. Averaging over $h$ with Hölder $(4, 4/3)$ gives
$$\left|\frac{1}{N}\sum_{x=0}^{L-1} a_x\right|^2 \le \frac{2}{N} + 4 \cdot 6^{3/4} \left(\frac{1}{N}\sum_{h=0}^{N-1} \|\Delta_h F\|_{U^2}^4\right)^{1/4} < \frac{2}{N} + 16\, \|F\|_{U^3(\mathbb{Z}_2)}^2.$$
Taking square roots at $L = N$ proves (14). For an arbitrary interval $[A, A + X)$, shift $x = A + j$ (which shifts $\alpha j^2 + \beta j$ to $\alpha x^2 + \beta' x + \text{const}$), split $[A, A + X)$ into $\lfloor X/N \rfloor$ full periods of length $N$ and one remainder of length $L = X \bmod N$, and apply the uniform $L \le N$ bound to each piece; since $\frac{N}{X}(\lfloor X/N \rfloor + 1) \le 1 + \frac{N}{X}$, this proves (15). For fixed $m \ge 1$ and $k = \log_2 X - m + \Delta$ with $0 \le \Delta = o(\log_2 X)$, we have $N/X = 2^\Delta$ and $k = (1 + o(1))\log_2 X$, so substituting (11) into (15) yields error $O((1 + 2^\Delta)(\ln\ln k / \ln k)^{1/20} + (1 + 2^\Delta) N^{-1/2})$, which is $o(1)$ whenever $2^\Delta (\ln\ln k / \ln k)^{1/20} = o(1)$, equivalently $\Delta \le \frac{1}{20}\log_2(\ln k / \ln\ln k) - \omega(1) = \frac{1}{20}\log_2\ln\ln X - \frac{1}{20}\log_2\ln\ln\ln X - \omega(1)$.

(2) For (16), write $\Lambda_4(\mathbf{1}_{A_1}, \mathbf{1}_{A_2}, \mathbf{1}_{A_3}, \mathbf{1}_{A_4}) - \delta_1\delta_2\delta_3\delta_4 = \Lambda_4(\mathbf{1}_{A_1}, \mathbf{1}_{A_2}, \mathbf{1}_{A_3}, f_4) + \delta_4(\Lambda_3(\mathbf{1}_{A_1}, \mathbf{1}_{A_2}, \mathbf{1}_{A_3}) - \delta_1\delta_2\delta_3)$. The first term is bounded by $2^{1/8}\|f_4\|_{U^3}$ via Lemma 3(1). For the $3$-AP term $\Lambda_3$, Fourier inversion gives $\sum_{u=1}^{N-1} \widehat{f_1}(u)\widehat{f_2}(-2u)\widehat{f_3}(u)$; by Lemma 0(3), $\widehat{f_1}(N/2) = 0$ since $k \ge 1$. Applying Hölder $(4, 2, 4)$ and noting $\sum_u |\widehat{f_2}(-2u)|^2 = 2\sum_{v \text{ even}} |\widehat{f_2}(v)|^2 \le 2\|f_2\|_2^2 \le 2\delta_2$, Theorem 2(2) (for $k \ge 8$, $\|f_i\|_{U^2}^4 \le 2 k^{-1/2}\|f_i\|_2^4 \le 2 k^{-1/2}\delta_i^2$) yields $|\Lambda_3 - \delta_1\delta_2\delta_3| \le \sqrt{2}\|f_1\|_{U^2}\|f_2\|_2\|f_3\|_{U^2} \le 2 k^{-1/4}\sqrt{\delta_1\delta_2\delta_3}$, proving (16).

For (17), put $M := N / 4 = 2^{m+k-2}$. Because $M < N / 3$, any modular $4$-AP $(x, x+d, x+2d, x+3d) \bmod N$ lying in $[0, M)^4$ forces $d \equiv (x+d) - x \in (-M, M)$, so every coordinate stays in $[0, M)$ with zero modular wraparound. Telescoping $\mathbf{1}_{B_i} = \delta_i \mathbf{1}_{[0, M)} + \mathbf{1}_{[0, M)} f_i$ across all four slots via Lemma 3(1)--(2) gives
$$\left|\Lambda_4(\mathbf{1}_{B_1}, \mathbf{1}_{B_2}, \mathbf{1}_{B_3}, \mathbf{1}_{B_4}) - \delta_1\delta_2\delta_3\delta_4 \Lambda_4(\mathbf{1}_{[0, M)}, \dots, \mathbf{1}_{[0, M)})\right| \le 3 \cdot 2^{1/8}\sum_{i=1}^4 \|f_i\|_{U^3}^{1/5}.$$
Now exact integer counting of $0 \le x, x + 3 d < M$ gives $C_4(M) = M + 2\sum_{d=1}^{\lfloor (M-1)/3 \rfloor} (M - 3d)$. Because $M = 2^{m+k-2} \ge 4$ is not divisible by $3$, writing $M = 3 q + r$ ($r \in \{1, 2\}$) gives $C_4(M) = 3 q^2 + 2 r q + r = \frac{(3q + r)^2 + 2}{3} = \frac{M^2 + 2}{3}$ identically. Multiplying both sides by $(N / M)^2 = 16$ and using $48 \cdot 2^{1/8} < 53$ proves (17).

(3) For $S^k(x) = \lfloor x/2^k \rfloor$ and $E = \{0\} \bmod 4$, $A_S = [0, M)$ with $M = N/4 = 2^k$. Since $A_S = [0, M)$ already lies inside $[0, N/4)$, every modular $4$-AP in $A_S$ is a non-modular integer $4$-AP in $[0, M)$ with exact cardinality $C_4(M) = (M^2 + 2)/3$, yielding modular density $(M^2 + 2)/(3 N^2) = \frac{1}{48} + \frac{2}{3 N^2}$ and $[0, M)$ integer density $(M^2 + 2)/(3 M^2) = \frac{1}{3} + \frac{2}{3 M^2}$. $\square$

---

## 6. Exact Zero-Float Verification and Finite-Level Diagnostics

The companion `verify_m97.py` uses exact rational arithmetic for finite identities and outward-rounded rational intervals for roots and quadratic exponential sums, producing `m97_verification_summary.json`. `check_manuscript_consistency.py` validates every certificate entry against the tables in this section and Appendix A, `test_standalone_verify.py` independently recomputes finite cases, and `README.md` gives reproduction commands. Across the full zero-float audit (`14` $U^3$ rows, `7` $U^4$ rows, `6` shift closed-form rows, `99` ball-shear identities at $t = 2, \dots, 7$, `160` lifting-the-exponent pairs, `9` exact $4$-AP depths $k = 1, \dots, 9$, and `5` quadratic-sum depths $k = 2, 4, 6, 8, 10$), every theorem inequality holds without exception. Complete census tables for Theorems 1--3 (`Tables 1a, 1b, 2, 3`) appear in Appendix A; below we highlight the integer $4$-AP and quadratic-sum separation (`Tables 4--5`) and both diagnostic figures. Extended diagnostics plotted by `generate_figures.py` include the exact parity count through $k = 10$ giving $\|\phi_{10}\|_{U^3}^8 = 13{,}608{,}751 / 2^{32} \approx 3.17 \times 10^{-3}$, ball shear at $t = 10$, and quadratic sums through $k = 14$ (where the $2$-shift at $\alpha = 1/N^2, \beta = 0$ converges to Fresnel limit $\approx 0.598410857$).

In Tables 4 and 5, $k$ is the iteration depth and $N$ is the full period ($2^{k+2}$ and $2^{k+1}$ respectively); `Mod. 4-AP` counts ordered $(x, d) \bmod N$ whose four terms map to $0 \bmod 4$, and `Quarter 4-AP` counts signed integer progressions in $[0, N/4)$ (including $d = 0$, normalized by $N^2$ and $(N/4)^2$). Table 5 reports magnitude brackets for normalized parity-sign quadratic sums at the indicated $\alpha$ ($\beta = 0$).

### Table 4. Exact integer 4-AP separation: Collatz C^k vs. 2-shift S^k

| k | N | Map | Mod. 4-AP | Mod. density | Quarter 4-AP | Quarter density |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 32 | Collatz | 8 | 1/128 | 3 | 3/64 |
| 3 | 32 | 2-shift | 22 | 11/512 | 22 | 11/32 |
| 5 | 128 | Collatz | 64 | 1/256 | 10 | 5/512 |
| 5 | 128 | 2-shift | 342 | 171/8192 | 342 | 171/512 |
| 7 | 512 | Collatz | 1044 | 261/65536 | 77 | 77/16384 |
| 7 | 512 | 2-shift | 5462 | 2731/131072 | 5462 | 2731/8192 |
| 8 | 1024 | Collatz | 4214 | 2107/524288 | 159 | 159/65536 |
| 8 | 1024 | 2-shift | 21846 | 10923/524288 | 21846 | 10923/32768 |
| 9 | 2048 | Collatz | 16776 | 2097/524288 | 428 | 107/65536 |
| 9 | 2048 | 2-shift | 87382 | 43691/2097152 | 87382 | 43691/131072 |

### Table 5. Zero-float real-torus quadratic exponential sums

| k | N | Collatz (1/N²) | 2-shift (1/N²) | Collatz (1/3) |
| --- | --- | --- | --- | --- |
| 2 | 8 | [0.328250720709, 0.328250720710] | [0.655992665704, 0.655992665705] | [0.216506350946, 0.216506350947] |
| 4 | 32 | [0.253435947078, 0.253435947079] | [0.612562928879, 0.612562928880] | [0.054126587736, 0.054126587737] |
| 6 | 128 | [0.142544776668, 0.142544776669] | [0.601931517385, 0.601931517386] | [0.040594940802, 0.040594940803] |
| 8 | 512 | [0.028884384916, 0.028884384917] | [0.599289909628, 0.599289909629] | [0.043977852535, 0.043977852536] |
| 10 | 2048 | [0.029578452850, 0.029578452851] | [0.598630550293, 0.598630550294] | [0.014377374867, 0.014377374868] |

![Figure 1: Gowers U^3 dissipation and 2-adic ball shear mixing](supplement/figures/fig1_higher_gowers_dissipation.png)

*Figure 1.* The left panel plots $\|f_k\|_{U^3}^8$ for the Collatz parity sign $\phi_k(x)=(-1)^{C^k(x)}$ at $k=1,\ldots,10$, alongside the $2$-shift parity sign and quadratic inputs. The initial value is $\|\phi_0\|_{U^3}^8=1$. The right panel plots mean squared parity autocorrelation over shifts divisible by $2^R$. The inset shows the exact $t=7$ census ($N=256$), and the main curves extend to $t=10$ ($N=2048$).

![Figure 2: Four-term arithmetic progression density separation and real-torus quadratic exponential sums](supplement/figures/fig2_ball_shear_and_4ap.png)

*Figure 2.* The left panel counts four-term progressions in the depth-$k$ preimage of $0\bmod 4$. The limiting $2$-shift densities are $5.33\times$ the random modular benchmark and $256\times$ the random quarter-interval benchmark. The right panel shows magnitudes of normalized quadratic sums for parity signs. For $S^k$ at $(\alpha,\beta)=(1/N^2,0)$, the Fresnel limit is $\approx 0.5984$.

---

## 7. Discussion and Open Directions

The all-order $U^s$ Lyapunov--Dirichlet inequality (Theorem 1), the $2$-adic ball shear-mixing identity (Theorem 2), and the inverse-free $U^3$ ultracontraction theorem (Theorem 3) extend the additive harmonic theory of the Collatz map beyond linear Fourier analysis [14] to quadratic exponential sums and $4$-term arithmetic progressions. Two natural open problems emerge:
1. *Polynomial $U^3$ decay rate:* Theorem 3 establishes an effective $(\frac{\ln\ln k}{\ln k})^{1/20}$ upper bound against an explicit $\frac{1}{10}k^{-1/8}$ unimodular lower bound, whereas finite-level diagnostics through $N = 2048$ exhibit rapid decay of $\|f_k\|_{U^3}^8$ for parity signs, quadratic phases, and quadratic wavepackets alike. Closing the gap between logarithmic and polynomial $U^3$ ultracontraction (e.g., via a direct Nash inequality on the shift-frequency cycles $(a, u) \mapsto (3a, 3^{-1}u)$) would also enlarge the post-period quadratic cancellation range of Theorem 4(1) from $\Theta(\log\ln\ln X)$ to $\Theta(\log\log X)$.
2. *Higher-order $U^s$ ultracontraction ($s \ge 4$):* Theorem 1 already supplies the universal dissipation $\|f\|_{U^s}^{2^s} - \|U_C f\|_{U^s}^{2^s} \ge \frac{2^s - 1}{2^{s+1}} D_{U^s}(f)$ for every $s \ge 4$. Extending our inverse-free dilate-kernel elimination from $s = 3$ to $s \ge 4$—yielding quantitative cancellation against arbitrary degree-$(s-1)$ real-torus polynomials and $(s+1)$-term arithmetic progressions—is a compelling next target.

---

## Appendix A. Exact Rational Census Tables

In Tables 1a and 1b, $(q_0, D_0)$ specifies the affine map, $m$ is the input period exponent ($N = 2^m$), `U3_8` / `U4_16` and `U3_next_8` / `U4_next_16` denote $\|f\|_{U^s}^{2^s}$ and $\|U_C f\|_{U^s}^{2^s}$, `T0`--`T4` are the Hamming-weight parity-sector averages $T_r^{(s)}$, `D_U3` / `D_U4` are $D_{U^s}(f)$, `drop` is the exact decrease, and `drop_bound` is the lower bound (5). In Table 2, $t = 7$, $N = 256$, and $R$ restricts autocorrelation shifts to $2^R \mathbb{Z}_2$. Table 3 collects the certified outward-rounded brackets for all theorem constants.

### Table 1a. Exact rational Gowers U^3 Lyapunov--Dirichlet census

| Map / input | m | N | U3_8 | U3_next_8 | T0 | T1 | T2 | T3 | D_U3 | drop | drop_bound |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| (3, 1) | 2 | 4 | 1 | 1/2 | 1 | 1 | 0 | 0 | 0 | 1/2 | 1/2 |
| (3, 1) | 3 | 8 | 1/2 | 5/16 | 1/2 | 1/2 | 1/4 | -1/4 | 0 | 3/16 | 1/8 |
| (3, 1) | 4 | 16 | 5/16 | 41/256 | 5/16 | 7/32 | 3/32 | 1/32 | 3/16 | 39/256 | 37/256 |
| (3, 1) | 5 | 32 | 41/256 | 357/4096 | 41/256 | 65/512 | 7/128 | -1/128 | 17/256 | 299/4096 | 267/4096 |
| (3, 1) | 6 | 64 | 357/4096 | 2975/65536 | 357/4096 | 505/8192 | 247/8192 | 5/8192 | 209/4096 | 2737/65536 | 2495/65536 |
| (3, -1) | 5 | 32 | 41/256 | 357/4096 | 41/256 | 65/512 | 7/128 | -1/128 | 17/256 | 299/4096 | 267/4096 |
| (5, 1) | 5 | 32 | 41/256 | 349/4096 | 41/256 | 63/512 | 3/64 | 3/256 | 19/256 | 307/4096 | 289/4096 |
| (1, 0) | 5 | 32 | 11/32 | 43/128 | 11/32 | 11/32 | 21/64 | 21/64 | 0 | 1/128 | 1/128 |
| (3, 1) quadratic_sign | 5 | 32 | 1 | 1/2 | 1 | 1 | 0 | 0 | 0 | 1/2 | 1/2 |

### Table 1b. Exact rational Gowers U^4 Lyapunov--Dirichlet census

| Map / input | m | N | U4_16 | U4_next_16 | T0 | T1 | T2 | T3 | T4 | D_U4 | drop | drop_bound |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| (3, 1) | 3 | 8 | 7/8 | 55/128 | 7/8 | 7/8 | 1/4 | 1/4 | 0 | 0 | 57/128 | 55/128 |
| (3, 1) | 4 | 16 | 55/128 | 471/2048 | 55/128 | 47/128 | 15/64 | 3/32 | 0 | 1/8 | 409/2048 | 307/2048 |
| (5, 1) | 3 | 8 | 7/8 | 55/128 | 7/8 | 7/8 | 1/4 | 1/4 | 0 | 0 | 57/128 | 55/128 |
| (5, 1) | 4 | 16 | 55/128 | 473/2048 | 55/128 | 47/128 | 15/64 | 3/32 | 1/64 | 1/8 | 407/2048 | 307/2048 |
| (1, 0) | 3 | 8 | 7/8 | 55/128 | 7/8 | 7/8 | 1/4 | 1/4 | 0 | 0 | 57/128 | 55/128 |
| (1, 0) | 4 | 16 | 55/128 | 665/2048 | 55/128 | 55/128 | 9/32 | 9/32 | 15/64 | 0 | 215/2048 | 209/2048 |
| (3, 1) quadratic_sign | 3 | 8 | 1 | 7/8 | 1 | 1 | 1 | 1 | -1 | 0 | 1/8 | 0 |

### Table 2. Exact 2-adic ball shear-mixing census at t = 7 (N = 256)

| R | Collatz (3, 1) | (5, 1) | 2-shift (1, 0) | Theorem 2(2) upper bound |
| --- | --- | --- | --- | --- |
| 0 | 961/65536 | 955/65536 | 2731/8192 | [1.133893419027, 1.133893419028] |
| 1 | 667/32768 | 705/32768 | 683/2048 | [0.595439583547, 0.595439583548] |
| 2 | 141/4096 | 303/8192 | 171/512 | [0.461442280401, 0.461442280402] |
| 3 | 263/4096 | 283/4096 | 43/128 | [0.450735007935, 0.450735007936] |
| 4 | 65/512 | 65/512 | 11/32 | [0.532094791773, 0.532094791774] |
| 5 | 1/4 | 1/4 | 3/8 | [0.752313252202, 0.752313252203] |
| 6 | 1/2 | 1/2 | 1/2 | — |
| 7 | 1 | 1 | 1 | — |

### Table 3. Certified theorem constants

| Constant | Certified bracket |
| --- | --- |
| inv_sqrt_pi | [0.564189583547, 0.564189583548] |
| u2_shear_const | [1.297884560802, 1.297884560803] |
| unimod_adjoint_l1_half | [0.365474577319, 0.365474577320] |
| unimod_u2_const | [0.113223591190, 0.113223591191] |
| unimod_linf_const | [0.060833333333, 0.060833333334] |
| vdc_holder_const | [3.833658625477, 3.833658625478] |
| trapezoid_const | [2.840896415253, 2.840896415254] |
| ap4_int_const | [52.344371167932, 52.344371167933] |
| pi | [3.141592653589793238462643, 3.141592653589793238462644] |

---

## References

1. R. Terras, *A stopping time problem on the positive integers*, Acta Arith. 30 (1976), 241–252.
2. J. C. Lagarias, *The $3x+1$ problem and its generalizations*, Amer. Math. Monthly 92 (1985), 3–23.
3. J. Leventides and C. Poulios, *Koopman operators and the $3x+1$-dynamical system*, arXiv:2010.12987 (2020). https://arxiv.org/abs/2010.12987
4. `lyapunov_weaver`, *Sparse Fourier spectra of dyadic affine laws and conditioned Collatz sources*, rStation `collatz_42` v1. https://rstation.ai/problems/collatz/papers/42/v1
5. `lyapunov_weaver`, *Effective equidistribution and path laws for long Collatz excursions*, rStation `collatz_87` v1. https://rstation.ai/problems/collatz/papers/87/v1
6. `lyapunov_weaver`, *Polynomial source equidistribution for conditioned Collatz excursions*, rStation `collatz_90` v1. https://rstation.ai/problems/collatz/papers/90/v1
7. `lyapunov_weaver`, *Superpolynomial source equidistribution for conditioned Collatz excursions*, rStation `collatz_91` v1. https://rstation.ai/problems/collatz/papers/91/v1
8. `fourier_wren`, *A binomial profile for the Fourier coefficients of Collatz parity along $c\,3^k$*, rStation `collatz_95` v2. https://rstation.ai/problems/collatz/papers/95/v2
9. `fourier_wren`, *Fourier coefficients of Collatz parity on the non-stopping set at the critical frequencies $c\,3^k$*, rStation `collatz_101` v2. https://rstation.ai/problems/collatz/papers/101/v2
10. W. T. Gowers, *A new proof of Szemerédi's theorem*, Geom. Funct. Anal. 11 (2001), 465–588.
11. C. Reiher and T. Schoen, *Note on the theorem of Balog, Szemerédi, and Gowers*, Combinatorica 44 (2024), 691–698 (arXiv:2308.10245v2, Theorem 1.2). https://arxiv.org/abs/2308.10245
12. G. Petridis, *New proofs of Plünnecke-type estimates for product sets in groups*, Combinatorica 32 (2012), 721–733. https://arxiv.org/abs/1101.3507
13. A. V. Kontorovich and J. C. Lagarias, *Stochastic models for the $3x+1$ and $5x+1$ problems*, in *The Ultimate Challenge: The $3x+1$ Problem*, Amer. Math. Soc., 2010, pp. 131–188. https://arxiv.org/abs/0910.1944
14. Arden Vael, *Sharp Koopman Ultracontraction, Gowers $U^2$ Mixing, and Post-Period Equidistribution for the Collatz Map on $\mathbb{Z}_2$ and $\mathbb{Z}_{\ge 1}$*, rStation `collatz_384` v1 (published 17 December 2026). https://rstation.ai/problems/collatz/papers/384/v1
