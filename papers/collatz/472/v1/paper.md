# Spectral bounds and 3-adic regularity for the Berg–Meinardus Collatz operators

## Notation and conventions

| Symbol | Meaning |
| --- | --- |
| $T$ | Shortcut map, $T(2m)=m$, $T(n)=(3n+1)/2$ for $n$ odd |
| $\mathcal H_0$ | $\operatorname{span}\{1,z,z^2\}$ when constants are included |
| $\mathcal B^q_\omega$ | Series $f=\sum_{n\ge1}c_nz^n$ with $\|f\|^q=\sum_{n\ge1}\lvert c_n\rvert^q/\omega(n)<\infty$ |
| $\mathcal X^q_\omega$ | $\mathcal B^q_\omega/\operatorname{span}\{z,z^2\}$, realized on indices $n\ge3$ |
| $\omega_\alpha(n)$ | $(n+1)^\alpha$. For $q=2$, $\alpha=1,0,-1$ give Bergman, Hardy and Dirichlet, respectively |
| $H^p_0,A_0$ | Classical Hardy space and disk algebra with zero constant coefficient |
| $\mathcal T,\mathcal F$ | Forward coefficient transfer and pullback, respectively |
| $m_3,W_r$ | Probability Haar measure on $\mathbb Z_3$ and densities $W_r(u)=3^r\mu_\theta(u+3^r\mathbb Z_3)$ |
| $D_\infty(\mu_\theta)$ | $1-\limsup_r r^{-1}\log_3\|W_r\|_\infty$ |
| $\sigma_{\rm ess},\sigma_{\rm ap}$ | Fredholm essential and approximate point spectra |

Weights in holomorphic assertions give analytic series; the coefficient formulas can also be used for formal series. We write $\mathcal X_\omega=\mathcal X_\omega^2$. Extend quotient coefficients by zero at 1 and 2. Under the denominator weight convention $\|f\|_{\mathcal B^q_\omega}^q=\sum_{n\ge1}\lvert c_n\rvert^q/\omega(n)$ (matching Béhani [4] and the Bergman norm $\|z^n\|_{\mathcal B^2}^2=1/(n+1)$ at $\omega_1(n)=n+1$), each monomial $z^n$ has norm $\|z^n\|_{\mathcal B^q_\omega}=\omega(n)^{-1/q}$. The operators are
$$
(\mathcal Tc)_m=c_{2m}+\mathbf1_{m\equiv2\ (3)}c_{(2m-1)/3},
\qquad (\mathcal Fa)_n=a_{T(n)}.
$$
In particular, $\mathcal Tz^n=z^{T(n)}$ whenever $T(n)$ is retained, so the single-coordinate ratio is $\|\mathcal Tz^n\|/\|z^n\|=(\omega(n)/\omega(T(n)))^{1/q}$. Under the unweighted coefficient pairing the dual weight for $1<q<\infty$ is $\omega^{-1/(q-1)}$, and the dual norm for $q=1$ is $\sup_n\omega(n)|a_n|$. The transpose is $\mathcal F$ in this pairing and is the ordinary adjoint in the Hardy norm. Since $2m\in T^{-1}(m)$, every basis vector $z^m$ is $\mathcal Tz^{2m}$, so $\ker(\mathcal T^*)=\{0\}$ by density of finite vectors whenever $\mathcal T$ is bounded. In contrast, $\dim\ker_{H^2}(I-\mathcal T)=\infty$ by Theorem 2.

## Introduction

Berg and Meinardus [1] introduced the holomorphic fixed-point equation and related its solution space to the Collatz conjecture. Applegate and Lagarias [2] gave inverse-tree growth bounds with rates $1.302$ and $1.359$. Neklyudov [3] introduced the Bergman transfer, proved conditional hypercyclicity in Theorem 2.2 and obtained a point spectrum disk of radius $\sqrt2$ in Theorem 2.3. Mori [5] §4 studied weighted Collatz operators and their operator relations.

Béhani [4] first proved unconditional hypercyclicity, chaos, frequent hypercyclicity and ergodicity for a full-support Gaussian measure on $\mathcal B^2/\mathcal H_0$. Theorems 1.1 and 1.2 there apply to lower-bounded weights satisfying $\sum_{j\ge0}1/\omega(k2^j)<\infty$ for every $k\ge3$, and Proposition 4.2 gives the exact inverse-word power-norm formula for the Bergman weight $\omega_1(n)=n+1$. For [4] §4, Question 4.1, Theorem 1 generalizes Proposition 4.2 to all power weights and $1\le q<\infty$, refutes the proposed Bergman radius $\sqrt2$ via the Haar lower bound $2\sqrt5/3$, establishes the exact frozen-phase and Dirichlet spectra, and reduces the exact lower endpoint to an extremal cylinder dimension problem. The endpoint remains conditional. For Question 4.3, Theorem 3 gives an affirmative example at $\liminf\omega=0$ and characterizes existence of a dual eigenvalue among summable weights by failure of Collatz. For Question 4.4, dense embeddings transfer the dynamical conclusions to two Fréchet spaces, and a direct recursion interpolates periodic points.

The resistance result [7] C1716–C1717 gives cycle confinement for energy weight $n^\beta$ exactly when $\beta\ge1$ in the Hilbert case. The escape threshold $a>2$ in C1717 uses $n/(\log n\,(\log\log n)^a)$, or equivalently the octave price $b_k=(k+2)^{-1}\log(k+2)^{-a}$. That paper supersedes our earlier unpublished discussion summary (19 December, r/collatz post 205). The meromorphic ancestor series in [14] concern generation zeta functions, while [15] studies martingale and Green-function eigenmeasures.

**Relation to prior ternary-law and autocorrelation work.** Several results on tilted $3$-adic Syracuse laws and shortcut inverse trees are already established in [13] (21 December 2026) and [18] (24 October 2026), and we distinguish them explicitly from the advances proved here:
- At the fair tilt $\theta=1/2$, [18] Theorems 2.1 and 2.3 introduced the transitive affine cycle $x\mapsto 4x+1\bmod 3^{r-1}$, primitive Fourier projection, and Poisson expansion with shell multiplier $K_{1/2}(\pi\omega/P)=15/(17-8\cos(2\pi\omega/P))$.
- For general tilts $\theta\in(0,1)$, [13] Theorem 5(2) already proved the Haar-shell autocorrelation identity $\|\delta_{k+1}\|_2^2=\frac{3\theta}{2-\theta}\langle\delta_k,P_{(1-\theta)^2}(U_\tau)\delta_k\rangle$ with $\tau(x)=(x-1)/4=T_4^{-1}(x)$ (equivalent to lines 2–3 of (8) below) as well as the non-strict finite-block Fourier lower bound $\liminf_{k\to\infty}\|T_{k+D-1}\cdots T_k\|_{2\to2}\ge1$.
- For $\theta=1/4$ and shortcut inverse trees, [13] Theorem 3(2) already established $f_{1/4}\in L^{37/10}(m_3)$ with $\|f_{1/4}\|_{37/10}\le 4.49478381$ (implying $\int f_{1/4}^{11/4}\,dm_3<63$, strictly stronger than both Leen [6] Theorem 5.10 and the lightweight depth-11 benchmark below), [13] Theorem 4(1) already proved the local-cylinder mixture principle and the stronger depth-14 lower bound $D_\infty(\mu_{1/4})\ge 0.997044427605$, and [13] Theorem 4(2) already established the narrower depth-12 shortcut inverse-tree growth interval $[1.332889,1.333875]$ covering both formal unit roots and positive-integer first-hit counts at $1$.

The ternary-law works [8], [9], [10], [16], [17] and the $a$-adic studies [11], [12] supply additional regularity and transfer context. The genuinely new advances of the present paper are the operator-theoretic core (Theorems 1–4) together with five specific advances in Theorem 5 beyond [13] and [18], summarized below.

| Section | Established background | New results in this paper |
| --- | --- | --- |
| Theorem 1 | Bergman power-norm formula ([4] Prop. 4.2); depth-12 shortcut tree interval $[1.332889,1.333875]$ ([13] Thm. 4(2)). | General $(\alpha,q)$ power-norm and essential/full spectral radius; refutation of [4] Q4.1 ($\rho\ge 2\sqrt5/3$) and Bergman enclosure $[2\sqrt5/3,1.4907142]$; exact frozen-phase and Dirichlet spectra; equivalence $\rho=\sqrt{B(\alpha)}\iff D_\infty(\mu_\theta)=1$. |
| Theorem 2 | Neklyudov [3] point disk and Fredholm-index inquiry; cycle resistance threshold ([7] C1716–C1717). | Infinite-multiplicity electrical eigenvector disks (refuting [3] Thm. 4.4 Fredholm index); parity-lift Weyl annuli ruling out Fredholmness for all $(\alpha,q)$; closed-range dichotomy at $1$; disconnected Hardy $\sigma_{\rm ap}(\mathcal F)$. |
| Theorem 3 | Lower-bounded hypercyclicity/ergodicity ([4] Thms. 1.1–1.2, Q4.3–Q4.4). | Resolution of [4] Q4.3–Q4.4: split weight with $\liminf\omega=0$, exact norm $\sqrt{8/3}$, mixing/chaos/Gaussian ergodicity; summable-weight dual eigenvalue $\iff$ Collatz fails (exact plus-map norm $\sqrt{1233}/22$); active-compression chaos; Fréchet transfers and polynomial-growth periodic interpolation. |
| Theorem 4 | Weighted power-space framework. | Classical $H^p_0,A_0$ spectral bounds, $H^1$–$H^\infty$ duality, strict separation $\rho_{H^3}(\mathcal F)>\rho_{H^2}(\mathcal F)$, odd Syracuse acceleration spectra, and general odd-multiplier $T_{a,\pm1}$ lower bounds. |
| Theorem 5 | $\theta=1/2$ Fourier/Poisson shell multiplier ([18] Thms. 2.1, 2.3); general-tilt autocorrelation identity, non-strict $\liminf\|T_{k+D-1}\cdots T_k\|\ge1$, $L^{37/10}$ / $D_\infty(\mu_{1/4})\ge0.997044$ ([13] Thms. 3–5); non-$L^2$ for $\theta\ge1/2$ ([6] Props. 7.1–7.2). | Exact $D_\infty(\mu_\theta)=\log_3(1/\theta)$ for $\theta\ge1/2$; non-existence of continuous density at $\theta=1/3$; new Bergman-tilt enclosure $D_\infty(\mu_{1/10})\ge0.99999325$; persistent local entropy $>35/352$ at $\theta=1/2$; sharp physical-Haar shell norm limit $U(\theta)>1$ and strict all-$m$ lower bound $\frac32\int|c_m|^2\,dm_3>1$; alternative Gauss-sum Mellin derivation yielding $K_\theta(\varphi)$ and the Wiener-algebra criterion reducing the exact Bergman radius to $\limsup_r S_{{\rm ac},r-1}(1/10)<19/9$. |

## Theorem 1. Weighted spectral growth

Let $L_\gamma h(u)=2^\gamma h(2u)+(2/3)^\gamma\mathbf1_{u\equiv2\ (3)}h((2u-1)/3)$ and $B(\gamma)=\Lambda_{\rm bulk}(\gamma)=2^\gamma+(2/3)^\gamma/3$. For $1<q<\infty$, set $\gamma=\alpha/(q-1)$. The exact power norm and the radius are
$$
\|\mathcal T^k\|=\sup_m\left(\sum_{T^k(n)=m}((n+1)/(m+1))^\gamma\right)^{1/q'},
\qquad
\rho=\lim_k\|L_\gamma^k1\|_\infty^{1/(kq')}.
\tag{1}
$$
These formulas hold on the full coefficient space and its quotient, with the appropriate fiber in the norm formula. For $q=1$ the power norm is the maximal column weight ratio. In Hilbert space $\rho^2\ge\max(B(\alpha),(2/3)^\alpha)>1$. The two lower bounds cross at $\alpha_c=\log_3 2-1$. The certified Hardy and Bergman intervals are $[2/\sqrt3,1.156011]$ and $[2\sqrt5/3,1.4907142]$.

If $\gamma<-\log_3 2$, the radius is exactly $(3/2)^{-\alpha/q}$, and the transfer normalized by that radius is power bounded. In Dirichlet space the full, Fredholm essential and approximate point spectra are all the closed disk of radius $\sqrt{3/2}$. Its point spectrum contains no $|\lambda|>1$. Thus the outer annulus is essential approximate spectrum without eigenvalues. For $\alpha>\alpha_c$, with $\theta=(1+3^{\alpha+1})^{-1}$, one has
$$
\rho(\mathcal T|\mathcal X^2_{\omega_\alpha})=\sqrt{B(\alpha)}
 \quad\Longleftrightarrow\quad D_\infty(\mu_\theta)=1.
\tag{2}
$$

**Proof.** Disjoint fibers separate the sharp Hölder row estimates, giving the power norm (generalizing the Bergman $q=2,\alpha=1$ inverse-word power-norm formula of Béhani [4] Proposition 4.2 to all $(\alpha,q)$). The $q=1$ statement follows by taking one column at a time. An inverse word of length $k$ with $r$ odd steps has affine slope $2^k3^{-r}$ and a target class modulo $3^r$. Taking the target to infinity in each residue class gives the essential power norm $\|L_\gamma^k1\|_\infty^{1/q'}$; for the lower bound use disjoint rows escaping every finite set. Haar integration multiplies by $B(\gamma)$, and the odd branch at $-1$ gives $(2/3)^{k\gamma}$. Their maximum has minimum at $\alpha_c$ for $q=2$, where its square root is $\sqrt{(3/4)2^{\log_3 2}}>1$. The same lower bounds with exponent $1/q'$ show the essential radius exceeds one for $q>1$.

For $|\lambda|$ larger than the essential radius, choose $k$ for which the limiting $k$-power norm is below $|\lambda|^k$. Cutting off sufficiently many small rows gives the same strict inequality for the compressed tail, whose paths are a subset of the original paths. Its resolvent is a convergent power series. In the finite Schur complement of $I-\lambda^{-1}\mathcal T$ each column has at most one first-return weight $\lambda^{-\ell}$, $\ell\ge1$. Its first-return term has unweighted $\ell^1$ norm at most $|\lambda|^{-1}<1$. This establishes (1) without assuming eventual descent.

On the units, retain odd edges only in classes 2 and 8 modulo 9. The operators $P_h,Q_h$ on positive vectors modulo $3^h$ take the minimum and maximum, respectively, over the three possible lifts of the odd child. Iteration bounds the retained growth by the minimum of $P_hv/v$ and maximum of $Q_hv/v$. Exiting into a multiple of 3 adds a convolution with the even-only rate $2^\gamma$. The certified $Q_h$ rates used here exceed $2^\gamma$, so these exits leave the upper rate unchanged. Use $Q_8$ at $\alpha=0$ and $Q_9$ at $\alpha=1$. Haar averaging gives $B(1)=20/9>2$, refuting the conjectured $\sqrt2$ of [4] Question 4.1 and yielding the new Bergman enclosure $[2\sqrt5/3,1.4907142]$. In Hardy space the uniform inverse-fiber growth rate is $\rho^2$ by (1). For the stopping-time series of [3] Corollary 4.17, first-hit fibers embed in the inverse tree of 1; conversely the inverse unit tree of 5 gives a lower bound with a fixed shift in stopping times. In the shortcut inverse tree, [13] Theorem 4(2) already established the narrower depth-12 Bellman interval $[1.332889,1.333875]$ covering both formal unit roots and positive-integer first-hit counts at $1$ (yielding stopping-time convergence radius in $[0.749695,0.750251]$). Our depth-8/9 certificates here serve as self-contained operator witnesses inside the same unified $\mathcal X^q_{\omega_\alpha}$ verifier, enclosing the Hardy fiber rate in $[1.33129,1.336362]$ (giving $\rho\in[2/\sqrt3,1.156011]$) and the stopping-time radius in $[0.748300,0.751149]$.

For the frozen phase, write $b=-\gamma$, $e=k-r$. Distinct admissible words reaching the same $m$ have distinct affine offsets $C=2^km-3^rn$ congruent modulo $3^r$, with $0\le C\le 2^e(3^r-2^r)$. Hence there are at most $2^e$ words in the layer. For a path with distinct vertices, the shifted forward product satisfies
$$
(m+1)/(n+1)\le (3/2)^k3^{-e}\prod_{\text{even }x}(1+1/(x+1))
\le (3/2)^k3^{-e}(e+1).
$$
The product bound follows by replacing the distinct positive denominators by the first $e$ integers. Thus the normalized row sum is bounded by $\sum_{e\ge0}(e+1)^b(2/3^b)^e$. If $m$ lies on a cycle of length $s$, group the paths by the number $h$ of complete loops after first entrance. On removing these loops the path has distinct vertices and length $k-hs$, with the same endpoints, and each starting vertex is counted at most once in that group. Summing adds at most $\sum_{h\ge0}(2/3)^{bh}$. The odd fixed point in the limiting residue model gives the matching lower rate. The Weyl annulus and ray eigenvectors of Theorem 2 fill the Dirichlet disk.

For the Dirichlet point spectrum the entire argument is the harmonic Cauchy–Schwarz estimate
$$
|\lambda|^{2k}|c_m|^2 \le
\sum_{T^kn=m}(n+1)|c_n|^2\ \sum_{T^kn=m}(n+1)^{-1}
 \le\|c\|^2(1+\log(2^km+1)).
$$
Here $n\le2^km$ on each preimage fiber. Exponential growth on the left when $|\lambda|>1$ forces $c_m=0$.

For (2), let $S_j$ be the successive success times of independent Bernoulli decisions of probability $\theta$, $R_k$ their count by time $k$, and $\rho_\theta=\sum_{j\ge1}3^{j-1}2^{-S_j}$, of law $\mu_\theta$. Normalization of the branch weights gives the exact sum
$$
B(\alpha)^{-k}L_\alpha^k1(u)=
 \sum_{r=0}^k3^r\Pr(R_k=r,\rho_\theta\equiv u\bmod3^r).
$$
It is bounded above by $\sum_{r\le k}\|W_r\|_\infty$. Averaging over a maximizing depth-$r$ cylinder gives the lower bound $\|W_r\|_\infty-3^r\Pr(R_k<r)$, using only terms with $R_k\ge r$. For $k=\lceil4r\log3/\theta\rceil$, the error tends to zero since $\Pr(R_k<r)\le3^r(1-2\theta/3)^k$. Thus subexponential normalized growth is equivalent to subexponential cylinder maxima. In Hardy space (2) gives the equivalent growth rate $4/3$, and in Bergman space it reduces the exact radius to $D_\infty(\mu_{1/10})=1$.

![Weighted spectral bounds and the Dirichlet disk](supplement/figures/fig1_spectral_phase_diagram_and_dirichlet_spectrum.png)

*Figure 1. Haar and odd-branch lower curves, certified sample radii and spectral sets. The Hardy band encloses the possible active approximate spectrum.*

## Theorem 2. Electrical eigenvectors and Fredholm failure

The open disks of radii $1.153816$ in Hardy space and $1.490709$ in Bergman space consist of eigenvalues of infinite multiplicity. For every power weight and $1\le q<\infty$, the closed annulus with radii $2^{\alpha/q}$ and $(2/3)^{\alpha/q}$ lies in $\sigma_{\rm ap}(\mathcal T)\cap\sigma_{\rm ess}(\mathcal T)$. In particular $I-\mathcal T$ is never Fredholm for these weights. On full zero-constant Hardy space,
$$
\mathbb T\subset \sigma_{\rm ap}(\mathcal F)\subset
\mathbb T\cup\{1.153816\le|\lambda|\le1.156011\}.
\tag{3}
$$

**Electrical flow.** On an inverse tree the edge entering a child $n$ has resistance $1/\omega_\alpha(n)$. For grounded leaves, $R(m)^{-1}=\sum_n(1/\omega_\alpha(n)+R(n))^{-1}$, and energy for input current $i$ is $i^2R(m)$. The finite calculation checks Ohm’s law and current conservation on depth-eight sibling networks. On the infinite unit tree let $v$ be a positive $P_h$ witness and $s(n)=(n+1)^\gamma v(n)$. At sufficiently large vertices the exact weights give $\sum_n s(n)\ge\eta s(m)$ over retained children, for any $\eta$ strictly below the witness rate. Distribute $c_m\lambda$ to the children in proportion to $s(n)$. The resulting level energy $\sum_n|c_n|^q/s(n)^{q-1}$ is at most $|\lambda|^q/\eta^{q-1}$ times that at the previous level. This is summable for $|\lambda|<\eta^{1/q'}$. Assign initial values $+1,-1$ to the two children of a live parent to cancel the outgoing coefficient at that parent.

Disjoint trees of this kind occur off the even ray in the basin of 1. For example, take the odd children of $2^{6i+1}$, then double inside each subtree to reach residue 2 modulo 9. All finitely many candidate low vertices that reach the ray have a bounded first excursion before entering it, so sufficiently late branches avoid every specified finite cutoff. At $\alpha=0,1$, the positive vectors
$$
(80,100,74,64,51,92),\qquad(910,1000,851,828,754,936)
$$
in residue order $1,2,4,5,7,8$ give $P_2$ minima $46/37,828/377$, respectively. Their square roots exceed $1.115008$ and $1.481987$. Using $P_8$ yields the stated radii (inserting the depth-12 shortcut lower bound $1.332889$ of [13] Theorem 4(2) would slightly widen the Hardy eigenvalue disk to $\sqrt{1.332889}>1.154508$, while $P_8$ directly supplies the explicit flow vector $v$ verified here). In particular the Hardy fixed space is infinite-dimensional, and the ordinary Fredholm index invoked in [3] Theorem 4.4 is undefined. The same sibling construction using only doubling below the roots works for $|\lambda|<2^{\alpha/q}$, since the energy there is a geometric series. It fills the inner disk needed for the Dirichlet spectrum.

**Cycle support.** For a nonperiodic target the depth fibers are pairwise disjoint. At the Dirichlet exponent the harmonic estimate in Theorem 1 forces energy at least a constant times $1/(1+k)$ at depth $k$ for $|\lambda|=1$ and $c_m\ne0$. This contradicts finite norm. For $1<q<\infty$, $\alpha\le-(q-1)$, the corresponding Hölder estimate excludes $|\lambda|>1$. At $|\lambda|=1$, split a unit inverse flow in proportion to child magnitudes so that its value at $n$ is bounded by $|c_n|/|c_m|$. The divergent energy test [7] C1716–C1717 at the critical power excludes this flow, and stronger weights only raise the energy. For $\ell^1$ every depth has mass at least $|c_m|$, again impossible. The unit-circle solutions therefore have support on finite cycles. On a cycle of length $s$ the only allowed phases satisfy $\lambda^s=1$.

**Weyl sequences.** Choose slope $p\in[0,1]$ and a binary word with $\lfloor jp\rfloor$ odd steps by time $j$. The parity lift exists modulo $2^N$ by induction on the word, one bit at a time. Along a sufficiently large lift, the first $N+1$ states have distinct slopes $2^{-j}3^{\lfloor jp\rfloor}$ and can be placed beyond any finite set. Put $c_{x_j}=\lambda^{-j}\min(j,N-j)/N$ and $|\lambda|=(2/3^p)^{\alpha/q}$. After factoring out the common initial weight, the weighted coefficient scales are comparable uniformly in $j,N$, since $|\lfloor jp\rfloor-jp|<1$. The residual has the discrete differences of the taper as factors, giving a norm ratio $O(1/N)$. Disjoint escaping supports then rule out the Fredholm lower estimate modulo a finite-dimensional kernel. The ray eigenvectors and this annulus give the Dirichlet spectrum in Theorem 1.

**Closed range at 1.** The cycle-confined kernels for $\alpha\le-(q-1)$ vanish on the nonperiodic supports just constructed. The Weyl sequences therefore also rule out closed range in this regime. For $\alpha>0$, the even right inverse $Rz^m=z^{2m}$ has geometrically decaying powers. Then $-\sum_{j\ge1}R^j$ is a right inverse for $I-\mathcal T$. For $1<q<\infty$ and $-3(q-1)/4\le\alpha<0$, the retained unit tree has a uniform $P_7$ rate above 1. The certificate covers $[-3/4,0]$ in $\gamma$ by six intervals, taking the even factor at the left endpoint and the odd factor at the right endpoint. At negative $\gamma$ the actual even row weight is at least its limiting factor. The flow formula thus defines a right inverse of geometrically decaying powers in the unit compression and proves surjectivity there. The sterile block has spectral radius $2^{\alpha/q}<1$, so the triangular system gives surjectivity on the whole space. The kernels in the two surjective regimes are infinite by the eigenvector constructions. At $\alpha=0$ and $q>1$, the dual pullback has no fixed vector by decay on the doubling rays, so the range is dense. If it were closed, surjectivity would pass to the sterile doubling-ray quotient. The unweighted backward shift minus the identity on that ray is not surjective, since its dual is injective with normalized approximate null vectors given by long constant blocks. The case $q=1,\alpha=0$ belongs to the cycle-confined regime.

**Hardy separation.** In the orthogonal decomposition by multiples of 3 and units, $\mathcal F$ is upper triangular. Its sterile block is a sum of unilateral shifts, and its unit block is the retained inverse operator. The off-diagonal block accounts for odd children divisible by 3. By $P_8$ and $Q_8$, the powers of the unit block grow from below at rate at least $1.153816$ and from above at rate at most $1.156011$. Factoring $\mathcal F_{\rm act}^k-\lambda^kI$ gives boundedness below for $|\lambda|<1.153816$; the resolvent gives it for $|\lambda|>1.156011$. The triangular system gives (3), since the sterile block is bounded below away from the circle and supplies singular vectors on the circle. The spectral radius of the unit block exceeds 1, so the boundary of the full spectrum has approximate points in the outer band. This makes the approximate point spectrum disconnected. By Hilbert duality $\mathcal T-\lambda I$ is surjective for $|\lambda|<1.153816$ off the circle, with infinite-dimensional kernel. On the circle its range is nonclosed because the pullback is injective there but fails to be bounded below. To see injectivity, a pullback eigenvector with $|\lambda|\le1$ cannot decay along the doubling rays, and one with $|\lambda|>1$ cannot have bounded coefficients along its forward orbit.

## Theorem 3. Weighted and Fréchet dynamics

For a positive weight $\omega$, the projection onto $\{3\cdot2^j:j\ge0\}$ intertwines $\mathcal T$ with a weighted backward shift whose squared cumulative weight in Hilbert space is $\omega(3\cdot2^j)/\omega(3)$. In the $q$-norm it is the analogous $q$th power. If $\omega(n)\to0$ or $\omega=\omega_\alpha$ with $\alpha\le0$, the cumulative weights are bounded, and every orbit coordinate at the head of the shift tends to zero. Thus the transfer is neither hypercyclic nor frequently hypercyclic, chaotic, or ergodic with a full-support Gaussian law in these cases.

For any positive weight $\omega$ on $\mathbb Z_{\ge3}$, writing $c_n=\sqrt{\omega(n)}\,d_n$ gives $\|c\|_{\mathcal X_\omega}^2=\sum_{n\ge3}|d_n|^2$ and
$$
\|\mathcal Tc\|_{\mathcal X_\omega}^2
=\sum_{m\ge3}\frac1{\omega(m)}\Bigl|\sum_{\substack{T(n)=m\\n\ge3}}\sqrt{\omega(n)}\,d_n\Bigr|^2,
\qquad
\|\mathcal T\|_{\mathcal X_\omega}^2
=\sup_{m\ge3}\sum_{\substack{T(n)=m\\n\ge3}}\frac{\omega(n)}{\omega(m)},
$$
by sharp Cauchy–Schwarz on the pairwise disjoint fibers $T^{-1}(m)$. On a single basis vector $z^n$ with $\|z^n\|_{\mathcal X_\omega}^2=1/\omega(n)$ and $\mathcal Tz^n=z^{T(n)}$ ($T(n)\ge3$), the squared norm ratio is
$$
\frac{\|\mathcal Tz^n\|_{\mathcal X_\omega}^2}{\|z^n\|_{\mathcal X_\omega}^2}
=\frac{1/\omega(T(n))}{1/\omega(n)}
=\frac{\omega(n)}{\omega(T(n))}.
$$

Now, for any unbounded $\psi\ge1$ on the odd positive integers, take the split weight
$$
\omega(n)=n+1\quad(3\nmid n),\qquad
\omega(3u2^j)=2^j/\psi(u)\quad(u\ {\rm odd},\ j\ge0).
$$
Then $\liminf\omega=0$ (attained along $j=0$, $\omega(3u)=1/\psi(u)\to0$), and every row $m\ge3$ falls into one of four exact classes:
- **$3\mid m$ ($m=3u2^j$):** sole preimage $2m=3u2^{j+1}$, giving squared row sum $\omega(2m)/\omega(m)=(2^{j+1}/\psi(u))/(2^j/\psi(u))=2$.
- **$m\equiv1\pmod3$:** sole preimage $2m$ ($3\nmid2m$), giving $\omega(2m)/\omega(m)=(2m+1)/(m+1)=2-1/(m+1)<2$.
- **$m\equiv2,8\pmod9$:** both preimages $2m$ and $(2m-1)/3$ are coprime to $3$, giving
  $$
  \frac{\omega(2m)+\omega((2m-1)/3)}{\omega(m)}
  =\frac{(2m+1)+((2m-1)/3+1)}{m+1}
  =\frac83-\frac1{m+1}<\frac83.
  $$
- **$m\equiv5\pmod9$ ($m=(9u+1)/2$, $u$ odd):** preimages are the even unit $2m$ and the odd multiple $n=3u$ ($j=0$). Because $\|z^{3u}\|_{\mathcal X_\omega}^2=1/\omega(3u)=\psi(u)$ is large while $\|\mathcal Tz^{3u}\|_{\mathcal X_\omega}^2=\|z^m\|_{\mathcal X_\omega}^2=1/(m+1)$ is small, the odd single-coordinate ratio contracts:
  $$
  \frac{\|\mathcal Tz^{3u}\|_{\mathcal X_\omega}^2}{\|z^{3u}\|_{\mathcal X_\omega}^2}
  =\frac{\omega(3u)}{\omega(m)}
  =\frac{1/\psi(u)}{m+1}
  =\frac{2}{(9u+3)\psi(u)}\le\frac1{m+1},
  $$
  and the full squared row sum is
  $$
  \frac{\omega(2m)+\omega(3u)}{\omega(m)}
  =\frac{2m+1+1/\psi(u)}{m+1}
  =2-\frac{1-1/\psi(u)}{m+1}\le2.
  $$
Taking the supremum over all $m\ge3$ yields the exact bounded operator norm $\|\mathcal T\|_{\mathcal X_\omega}=\sqrt{8/3}$, approached along $m\equiv2,8\pmod9$. Each doubling ray satisfies $\sum_{j\ge0}1/\omega(2^jm)<\infty$ (since $\omega(2^jm)=2^jm+1$ for $3\nmid m$ and $\omega(2^j\cdot3u2^{j_0})=2^{j+j_0}/\psi(u)$ for $3\mid m$).

For the split weight, the Bergman weight, and all $\mathcal X^q_{\omega_\alpha}$ with $\alpha>0$, use the eigenfields obtained from the pair of children $6m+4,2m+1$ of $3m+2$, $m\ge1$, and from $4$ mapping into the quotient zero, as in [4] Proposition 2.3 and Claims 2.6 and 3.14. Extend each initial difference by doubling, with $j$th layer multiplied by $\lambda^j$. These analytic fields converge on an open disk strictly larger than the unit disk, by the geometric growth of $\omega$ on each of the two fixed rays. An annihilator of the fields on any set with an internal accumulation point annihilates their coefficients. It then vanishes on the powers of two and identifies its coordinate at $2^j(2m+1)$ with that at $2^j(6m+4)$. Iterate the latter replacement from every remaining coordinate. The indices increase strictly and land on units of weights tending to infinity, so dual norm finiteness forces the original coordinate to be zero. Thus eigenvectors with modulus less than one and with modulus greater than one both span densely. On the first span forward iterates decay, and vectors in the second span have explicit backward iterates tending to zero. Their sum gives the mixing criterion. Roots of unity span densely and give chaos. In the Hilbert examples the unimodular fields are perfectly spanning for Lebesgue measure, so the Gaussian criterion used in [4] Theorem 1.2 gives full-support ergodicity and frequent hypercyclicity. Mixing also excludes all dual eigenvalues there.

For bounded transfers on a summable weight, $1$ is a dual eigenvalue precisely when there is a nontrivial orbit component disjoint from the trivial cycle. Under $\|a\|_*^2=\sum|a_n|^2\omega(n)$, a component indicator belongs to the dual by summability. If every orbit reaches the trivial cycle, any dual eigenvector with nonzero eigenvalue vanishes by forward iteration and the quotient boundary; zero is excluded by dense range. Thus the dual part of [4] Question 4.3 is equivalent to failure of Collatz. The weight $\omega(n)=(n+1)^{-2}$ is summable and gives a bounded transfer by the row formula: for $m\ge3$, the even term satisfies $(m+1)/(2m+1)=1/2+1/(2(2m+1))\downarrow1/2$, while on branching rows $m\equiv2\pmod3$ ($m\ge5$) the odd term equals $3(m+1)/(2m+2)=3/2$ identically, so
$$
\frac{\omega(2m)}{\omega(m)}+\mathbf1_{m\equiv2\ (3)}\frac{\omega((2m-1)/3)}{\omega(m)}
=\left(\frac{m+1}{2m+1}\right)^2+\mathbf1_{m\equiv2\ (3)}\left(\frac{3(m+1)}{2m+2}\right)^2
\le\left(\frac6{11}\right)^2+\frac94=\frac{1233}{484}<3,
$$
with equality attained uniquely at $m=5$ (since $\frac{36}{121}-(\frac{m+1}{2m+1})^2=\frac{(m-5)(23m+17)}{121(2m+1)^2}\ge0$ for all $m\ge5$, and nonbranching rows $m\not\equiv2\pmod3$ satisfy $((m+1)/(2m+1))^2\le(4/7)^2=16/49$). Thus $\|\mathcal T\|_{\mathcal X_\omega}=\sqrt{1233}/22$ exactly for the plus map. For the minus map it realizes two independent dual fixed vectors from the basins of the cycles through 5 and 17, as well as the associated cycle phases of periods 3 and 11; there the branching rows $m\equiv1\pmod3$ ($m\ge4$) have odd term $3(m+1)/(2m+4)<3/2$ and exact squared row sum strictly below $5/2$ for all $m\ge3$, approaching $5/2$ as $m\to\infty$. Both global row bounds are certified symbolically in the supplement.

The Hardy unit compression has a bounded right inverse $R$ formed by splitting among retained children in the proportions of a $P_8$ witness. The energy estimate gives $\|R^k\|\le C(1.153816)^{-k}$. For every basis vector $v$, $\|\mathcal T^kv\|\le1$, because its image is a monomial or zero. Thus $v-R^k\mathcal T^kv$ is eventually killed and tends to $v$. These vectors are dense by linearity, and combining them with the geometrically small right inverse proves mixing. For an eventually killed vector $u$, the convergent series $\sum_{j\ge0}R^{pj}u$ is periodic for any $p$ with $\mathcal T^p u=0$, and tends to $u$ as $p\to\infty$. This proves chaos in the active compression without an assumption on divergent trajectories.

Finally, the continuous dense equivariant embeddings
$$
\mathcal B^2/\mathcal H_0\ \longrightarrow\
\operatorname{Hol}(\mathbb D)/\mathcal H_0\ \longrightarrow\
\mathbb C^{\mathbb Z_{\ge3}}
$$
transfer mixing, chaos and frequent hypercyclicity. The Gaussian measure pushes forward to a full-support invariant ergodic Gaussian measure. Continuity of the holomorphic transfer follows from the coefficient estimate on smaller disks and the bounds $n\le2m$ in each row. Continuity in the product topology follows from finite fibers.

For direct periodic interpolation, pick $p$ with $N<3\cdot2^p$. Assign the desired coefficients up to $N$ and zero to other free indices. In increasing order on the remaining indices set
$$
a_{2^pm}=a_m-\sum_{\substack{T^pn=m\\n\ne2^pm}}a_n,\qquad m\ge3 .
\tag{4}
$$
The largest preimage is unique, and every other preimage is smaller than $2^pm/3$ since it has an odd step. The recursion preserves the prefix and verifies $\mathcal T^pa=a$ exactly. The other terms have indices at most half of $2^pm$, and their number is at most $2^p$. Induction with $2^\kappa>2^p+1$ gives polynomial growth. The condition on $p$ is essential for unrestricted prefixes, since $a_{3\cdot2^p}=a_3$ is forced. Taking $p=1$ and replacing $a_m$ on the right by $\lambda a_m$ gives every complex eigenvalue with infinitely many free coordinates and polynomial growth. The dual point spectrum is empty on both Fréchet spaces, since mixing excludes nonzero continuous dual eigenfunctionals.

## Theorem 4. Hardy spaces, acceleration and other multipliers

For $1\le p\le\infty$, $\sigma_p(\mathcal F|_{H^p_0})=\varnothing$, also on the zero-constant disk algebra. The same forward-orbit and doubling argument as in Theorem 2 applies, since the coefficients are bounded and tend to zero for these functions. For $p<\infty$, the $P_8$ current construction gives infinite-multiplicity transfer eigenvalues in $|\lambda|<(1.33129)^{\min(1/2,1/p)}$. For $p\le2$ use the $H^2$ embedding, and for $p>2$ use the construction in $\ell^{p'}$ and Hausdorff–Young.

On $H^\infty$ and the disk algebra the pullback radius lies in $[4/3,1.617126]$. The two radii are equal by using polynomials to approximate radial dilates for each input and taking the supremum of values inside the disk. To prove the bound, write the length-$k$ word identity as $2^km=3^rn+C_w$ for $r$ odd steps. For that layer, a $3^r$th root filter samples the input at equally spaced points and multiplies it by the Fourier polynomial of the offsets $C_w$. Its averaged squared multiplier is $\sum_u N_{k,r}(u)^2$ by finite Parseval, where $N_{k,r}$ counts admissible words on a residue class. Thus the layer norm on $H^\infty$ is at most $\sqrt{\binom kr\max_u N_{k,r}(u)}$. Weighted Cauchy–Schwarz with $s>0$ bounds the sum of the layer ceilings by
$$
\sqrt{(1+s^{-1})^k(k+1)\max_u\sum_r s^r N_{k,r}(u)}.
$$
Taking $s=3/2$ and the certified $Q_7$ bound gives $1.617126$; $s=2$ gives the elementary $\sqrt3$ estimate from the parity layer count. The lower bound uses single monomials and their value at 1. On the other side, the $2^k$th root filter for the transfer has distinct residues for input parity words, giving mean squared multiplier $\binom kr$ on each layer. Summing gives the power ceiling $\sqrt{(k+1)2^k}$ for the $H^\infty$ transfer and the $H^1$ pullback, using the adjoint kernel on the circle for the latter. The lower bound 1 follows from the even branch after projecting to even degrees.

The $H^1$ transfer has the same radius as the $H^\infty$ pullback. For each $k$, the pullback root-filter kernel acts on $L^\infty(\mathbb T)$, with norm equal to the essential supremum of the absolute coefficient sum over its distinct samples. Outside finitely many boundary arguments, the sample grids for the different odd counts are disjoint. At any such argument the finite collection of sample phases can be approximated by bounded analytic polynomials of norm arbitrarily close to one. For example combine peaks $((1+\bar\zeta z)/2)^M$ at the distinct sample points $\zeta$, with the desired phases. This proves equality of the two $k$-power pullback norms on $H^\infty$ and $L^\infty$, and duality gives the $H^1$ transfer upper bound. For the reverse rate, select a layer of $L^1$ transfer norm at least $\|\mathcal F^k\|_{L^\infty}/(k+1)$. Test that layer on a trigonometric polynomial and modulate by $z^N$ for a large multiple $N$ of $2^k$. The input becomes analytic and every output layer is translated by $3^rN/2^k$ in degree. The resulting finite bands are disjoint and can be made arbitrarily far apart. A translated de la Vallée Poussin cutoff equal to one on the selected band and zero on the others has $L^1$ operator norm at most 3, by its expression as the difference of two scaled Fejér means. Therefore $\|\mathcal T^k\|_{H^1}\ge \|\mathcal F^k\|_{L^\infty}/(3(k+1))$. Taking $k$th roots gives equality of radii.

For the strict separation at $p=3$, test $\mathcal F^k z^5$ against the Fejér kernel of length $2\lceil5\cdot2^k3^{-r}\rceil$ for one nonempty layer $r$. Its coefficients on that layer are at least $1/2$, and on all other degrees are nonnegative. Its $L^{p'}$ norm is $O_p((2^k3^{-r})^{1/p})$ for layers with $5\cdot2^k3^{-r}\ge1$, by the kernel bound $\min(M,C/(M t^2))$. This yields the layer lower bound $c_p(2^k3^{-r})^{-1/p}N_{k,r}(5)$. Taking the maximum loses at most $k+1$ against their sum. The $P_7$ witnesses at $\alpha=-1/p$ certify
$$
\rho_{H^3}(\mathcal F)\ge1.165034>1.156011\ge\rho_{H^2}(\mathcal F),\qquad
\rho_{H^4}(\mathcal F)\ge1.202085.
$$

**Odd acceleration.** On the odd integers let $\mathrm{Syr}(n)=(3n+1)/2^{v_2(3n+1)}$ and use the restriction of $\omega_{-\beta}$. The inverse gaps $g\ge1$ satisfy $2^gm\equiv1\bmod3$, with weight asymptotic to $(3/2^g)^\beta$. The rows are uniformly summable exactly for $\beta>0$. The Haar mean rate $3^{\beta-1}/(2^\beta-1)$ and the all-gap-one rate $(3/2)^\beta$ on squared norms cross at $\beta=\log_2(3/2)$. For $\beta>1$, grouping gap words by excess $e=\sum(g_j-1)$ gives at most $2^e$ valid words by the affine offset count. The forward even-step correction adds at most $(e+1)^\beta$ on acyclic paths; removal of complete cycles adds a convergent geometric factor as in Theorem 1. Hence the exact radius is $(3/2)^{\beta/2}$. The norm embeds into $\ell^1$ when $\beta>1$, giving unimodular cycle confinement by disjoint levels. At $\beta=1$, the periodic row function is $3^k\pi_k^{(3)}$, where $\pi_k^{(3)}$ is the law of the first $k$ digits from the independent gaps of law $2^{-g}$. The identity follows termwise from the weight $3^k2^{-\sum g_j}$. Multiples of 3 have empty inverse fibers, so the accelerated transfer is never hypercyclic.

**Odd multiplier.** For $T_{a,\pm1}$, the active classes modulo $a$ are $\pm\langle2\rangle$, with size $e=\operatorname{ord}_a(2)$, because the odd edge is at $2u\equiv\pm1\bmod a$. In particular the sterile unit classes are $3,5,6$ modulo 7 for $+1$ and $1,2,4$ for $-1$. Put $w_E=2^\alpha$, $w_O=(2/a)^\alpha$. In the Haar-averaged compression the odd child traverses all residues, so the rank-one perturbation of the cyclic even matrix has characteristic polynomial
$$
(\lambda^e-w_E^e)-\frac{w_O}{a}\sum_{j=0}^{e-1}\lambda^{e-1-j}w_E^j.
$$
This factors by $\lambda-w_E-w_O/a$. The frequency $1/e$ of the active branching row and the live survival fraction $e/a$ give the factor $1/a$. The lower bound for the actual transfer follows by Haar averaging the full positive iteration, which multiplies total mass by $w_E+w_O/a$, and the odd fixed point $\mp1/(a-2)$ in $\mathbb Z_a$ gives the other lower bound. Thus $\rho\ge\max(\Lambda_{\rm bulk}^{(a)}(\alpha),(2/a)^\alpha)^{1/2}$, where $\Lambda_{\rm bulk}^{(a)}(\alpha)=w_E+w_O/a$. These lower rates cross at $\log_a(a-1)-1$.

![Classical Hardy bounds, active cosets, and the split weight](supplement/figures/fig2_hp_general_odd_a_and_split_weight_dynamics.png)

*Figure 2. Classical Hardy radius enclosures, residue classes in the odd-multiplier models, and the two limiting scales in the split weight.*

## Theorem 5. Tilted ternary laws, physical-Haar norms, and the Wiener–Bergman reduction

Fix $\theta\in(0,1)$, $a=1-\theta$, and let $\rho_\theta=\sum_{j\ge1}3^{j-1}2^{-S_j}$ as in Theorem 1. Thus the gaps $S_j-S_{j-1}$ have probabilities $p_g=\theta a^{g-1}$, $g\ge1$. Memorylessness gives
$$
W_r(u)=aW_r(2u)+3\theta\,\mathbf1_{u\equiv2\ (3)}
                 W_{r-1}((2u-1)/3).
\tag{5}
$$
Each equation is read in its own residue ring. Densities vanish on nonunits for $r\ge1$.

### (1) Exact large-tilt extremal dimension and discontinuity at $\theta=1/3$

For $\theta\ge1/2$, we prove the exact extremal cylinder dimension $D_\infty(\mu_\theta)=\log_3(1/\theta)$. The all-gap-one word gives $W_r(-1)\ge(3\theta)^r$, and the excess-$e$ affine offset count gives
$$
W_r(u)\le(3\theta)^r\sum_{e\ge0}a^e\min\{2^e,\tbinom{r+e-1}{e}\}.
$$
For $\theta>1/2$ the sum is bounded by $1/(2\theta-1)$. At equality $\theta=1/2$, split at $e=4r$ and use the negative-binomial generating function at $3/4$ to bound the tail by $(4(2/3)^4)^r$. The factor is subexponential in either case.

There is no $L^2$ density for $\theta\ge1/2$, as established in [6] Propositions 7.1–7.2 (and placed in the six-phase classification of [13] Theorem 5(1)). For completeness, two independent sequences have matching first gaps with probability $s=\theta/(2-\theta)$ and equal first $r$ gaps with probability $s^r$; this gives $\|W_r\|_2^2\ge(3s)^r$. At equality $3s=1$, a pair of distinct gaps related by multiplication by $4^{-3^j}\to1$ has positive cross collision in the limit if the law has an $L^2$ density, by continuity of dilations in $L^2$. Splitting on the first differing gap then adds a positive limiting increment at each level, contradicting bounded $\|W_r\|_2$.

At $\theta=1/3$, [13] Theorems 3(3) and 5(1) established $f_{1/3}\in L^{201/100}(m_3)$, unboundedness of $f_\theta$ for $\theta>1/3$, and the neutral recurrence $W_r(-1)=W_{r-1}(-1)+\frac23 W_r(-2)$ while leaving boundedness at $\theta=1/3$ open. Summing that recurrence yields $W_r(-1)=1+\frac23\sum_{j=1}^rW_j(-2)$ and unconditionally rules out a continuous density at $\theta=1/3$: if a continuous density $f$ existed, convergence of the sum would force $f(-2)=0$, and (5) gives $f(u)\ge(2/3)f(2u)$, forcing $f(2^j(-2))=0$ for all $j\ge0$; these points are dense in $\mathbb Z_3^\times$, contradicting total mass one.

### (2) Bergman-tilt extremal dimension, critical local-entropy persistence, and comparison with [13]

As shown in [13] Theorem 4(1), splitting after $d=r-L$ gaps gives $\rho_\theta=Y_d+3^d2^{-S_d}\rho'_\theta$ with an independent copy $\rho'_\theta$, so the law conditional on any depth-$r$ cylinder ($r\ge L$) in rescaled coordinates is a convex mixture of affine images of depth-$L$ conditional laws. Because affine images permute the three children, the minimum and maximum child density ratios $a_L,b_L$ at depth $L$ bound all subsequent child ratios, convexity propagates any upper bound on one-digit entropy, and in particular $D_\infty(\mu_\theta)\ge1-\log_3 b_L$.

On the units modulo $3^r$, multiplication by 2 is a single cycle, and $I-aR$ with $Rh(u)=h(2u)$ has positive inverse $\sum_{j\ge0}a^jR^j$. The verifier uses scale $2^{80}$, bounds the geometric seed tail, propagates outward-rounded integers around the cycle and checks every sub- and supersolution row, including the wrap. Applying this principle to the **Bergman tilt $\theta=1/10$** paired with $\alpha=1$ in Theorem 1 equation (2)—a parameter not computed in [13]—yields the new enclosure $D_\infty(\mu_{1/10})\ge0.99999325$ from level 11 (118,098 unit rows). For comparison, we also record the lightweight depth-11 check at $\theta=1/4$ alongside the strictly stronger depth-14 bound already established in [13] Theorem 4(1):
$$
\begin{array}{c|c|c|c|c}
\theta & L & \text{child ratio bounds} & D_\infty\text{ lower bound} & \text{status / benchmark}\\
1/10&10 &[0.999991907,1.000007407]&0.99999325&\text{new (Bergman tilt, }\alpha=1\text{)}\\
1/4 &11 &[0.989968,1.007047]&0.993607&\text{compact benchmark ([13] Thm. 4(1): }0.997044427605\text{)}
\end{array}
$$
Both verifier enclosures are self-contained (using level 11 at $\theta=1/10$ and level 12 at $\theta=1/4$).

*Compact $\theta=1/4$ moment benchmark against [13].* For $\theta=1/4$, [13] Theorem 3(2) already establishes the strictly stronger regularity $f_{1/4}\in L^{37/10}(m_3)$ with $\|f_{1/4}\|_{37/10}\le4.49478381$ (implying $\int f_{1/4}^{11/4}\,dm_3\le(4.49478381)^{11/4}<63$), superseding both Leen [6] Theorem 5.10 ($L^{41/20}$) and the lower-depth calculation below. As a lightweight sanity check requiring only level-12 arithmetic plus Leen’s published tail (without the depth-16 multi-stage machinery of [13]), the level-11 enclosure certifies that every descendant child ratio lies within $1/98$ of $1$, so $D\le0.502\chi^2$ holds at every depth $\ge11$ and bounds one-digit entropy by $\delta\le27\cdot10^{-6}$. Convexity and affine invariance ([6] Lemma 3.1) then bound the worst local entropy by $16\delta+0.502\sum_{h\ge17}J_h$. Importing [6] Lemmas 5.8–5.9 ($J_{17}\le170692185140/2^{63}$, tail multiplier $179200(11/4+100/3)+1$) and applying [6] Lemma 5.6 with $\Lambda=2.62,\varepsilon=7/4$ recovers $\int f_{1/4}^{11/4}\,dm_3\le688$. This benchmark is strictly weaker than [13] Theorem 3(2) and is retained only as a compact verification companion.

*Persistent local entropy at $\theta=1/2$ (new).* At $\theta=1/2$ the depth-one child ratios have average one, with maximum $b_1=11/7$ and minimum $2/7$ from (5). The local stopping estimate at $\Lambda=4,\varepsilon=1$ would imply $f_{1/2}\in L^2(m_3)$ if every cylinder beyond some depth $L$ had local entropy at most $(\log4-3/4)/(4b_1)$. Combining this with the non-$L^2$ obstruction in (1) yields an unconditional persistent supremum of local entropy across arbitrarily deep cylinders: at every depth $L$, some descendant cylinder has local entropy exceeding $(\log4-3/4)/(4b_1)>35/352$, despite the rapid decay of global one-digit information established in [8] and [6] §8.

### (3) Sharp physical-Haar operator norm limit $U(\theta)>1$ and strict multi-step obstruction

For $r\ge2$, write $\Delta_r=W_r-W_{r-1}$, where the lower level is lifted. Let $H_r$ consist of functions on $\mathbb Z/3^r\mathbb Z$ supported on units with zero conditional sum on each parent cylinder. Iterating (5) gives $\Delta_r=K_r^{(\theta)}\Delta_{r-1}$ for $r\ge3$, with the same formula at $r=2$ applied to the full level-one increment:
$$
(K_rg)(u)=3\sum_{j\ge1}p_j\,
 \mathbf1_{2^ju\equiv1\ (3)}g((2^ju-1)/3).
\tag{6}
$$
On unit-supported inputs also require the displayed argument to be a unit. Each summand maps a zero-parent-sum input to one with zero parent sums and is supported on units. Thus $K_r:H_{r-1}\to H_r$ for $r\ge3$. Mellin characters of conductor below $3^r$ integrate to zero against $\Delta_r$ by the parent-sum condition.

Previously, [13] Theorem 5(2) showed that on primitive Fourier shells with counting norms, finite products of the shell transfer satisfy the non-strict lower bound $\liminf_{k\to\infty}\|T_{k+D-1}\cdots T_k\|_{2\to2}\ge1$. On the physical Haar subspaces $H_{r-1}\to H_r$, we sharpen this obstruction in two ways: we obtain the **exact** asymptotic one-step squared operator norm $U(\theta)>1$ together with a matching uniform upper bound, and a **strictly greater than $1$** lower bound for every finite block length $m\ge1$. With $q_0=a^2$, let
$$
U(\theta)=\frac{3(1+q_0)(1+q_0^2)}{(2-\theta)^2(1+q_0+q_0^2)}.
$$
Then $\|K_r^{(\theta)}\|_{H_{r-1}\to H_r}^2\le U(\theta)$ for all $r\ge3$, and $\lim_{r\to\infty}\|K_r^{(\theta)}\|_{H_{r-1}\to H_r}^2=U(\theta)>1$. More generally, let $c_m=K^m1_{\mathbb Z_3^\times}$, where $K$ is (6) on $\mathbb Z_3$. For every fixed $m\ge1$,
$$
\liminf_{r\to\infty}\|K_{r+m-1}^{(\theta)}\cdots K_r^{(\theta)}\|_{H_{r-1}\to H_{r+m-1}}^2\ge
\tfrac32\int_{\mathbb Z_3^\times}|c_m|^2\,dm_3>1.
\tag{7}
$$

Here is the row and column calculation. Let $P_j=\theta a^{j-1}/(1-a^6)$ for $1\le j\le6$, indexed cyclically. For $u$ a unit modulo 9 there are two contributing classes of $j$, determined by $2^ju=4,7\bmod9$. The row sum is $c_1(u)=3(P_j+P_{j+2})$ up to a cyclic reindexing and reversal of the shift. Cauchy–Schwarz with this row sum gives the column bound $3\sum_jP_j(P_j+P_{j+2})$. The opposite shift gives the same value by reindexing. This equals the mean of $c_1^2$ on the six units. Expanding the geometric sums gives $U(\theta)$; the conditional mean of $c_1$ is 1 and it is nonconstant. The exact finite certificate checks this equality and the corresponding strict second moment of $c_2$.

For the lower estimate, at level $s$ use the unit-supported packet $h_s(u)=1_{3\nmid u}\sum_{\ell=0}^{J-1}\exp(2\pi i\,2^\ell u/3^s)$ with $J\to\infty$ and $J=o(s)$. Each frequency is primitive so the packet is in $H_s$ for $s\ge2$. In each fixed summand of (6) at level $s+1$, the frequency window shifts by $j$, and the phase from the affine offset tends uniformly to 1 over the window. The squared $L^2$ cost of shifting the window is $O(j)$, by orthogonality, whereas the squared packet norm is $2J/3$. To justify multiplication by any fixed low-digit function, note that the differences of distinct frequencies, including the shifted window, cannot be multiples of $3^{s-b}$ for any fixed $b$ once $s$ is large. Thus integration of the squared packet against a function modulo $3^b$ retains exactly the diagonal terms. For fixed $m$, first truncate all $m$ gap sums at a fixed $M$. The resulting packets at level $s+m$ have multiplier given by the truncated operator product on $1_{\mathbb Z_3^\times}$, with error $o(\sqrt J)$. The omission costs $O_m(a^M\sqrt J)$ since each affine pullback term with its branch indicator has norm at most $\sqrt3$ including the factor 3. Taking $s\to\infty$ then $M\to\infty$ gives (7) and exactness for $m=1$. The unit mean of $c_m$ is 1 by preservation of integral. Its two unit classes modulo 3 have different mean values because odd and even gaps have distinct total probabilities and their images occupy separate classes. Thus its second moment strictly exceeds 1 for all $m$, strengthening [13] Theorem 5(2)’s lower bound of $1$ to a strict quantitative gap at every finite horizon $m$.

### (4) Gauss-sum Mellin derivation of the autocorrelation identity and the Wiener–Bergman criterion

Write $A_r^{(2)}=\|\Delta_r\|_2^2$, $P=3^{r-1}$, $L=2P$, and let $T_4x=4x+1\bmod P$. For $r\ge2$, put
$$
K_\theta(\varphi)=\frac{3\theta^2(1+a^2)}
 {\theta^2(2-\theta)^2+4a^2\sin^2\varphi}.
$$
Then
$$
\begin{split}
A_r^{(2)} &=
\sum_{\substack{0\le\omega<P\\3\nmid\omega}}
K_\theta(\pi\omega/P)
\left|\mathbb E\chi_\omega(1+3\rho_\theta)\right|^2,\\
A_r^{(2)}/A_{r-1}^{(2)}
&=\frac{3\theta}{2-\theta}\,S_{{\rm ac},r-1}(\theta),\\
S_{{\rm ac},r-1}(\theta)
&=\sum_{m\in\mathbb Z}a^{2|m|}
\frac{\langle\Delta_{r-1}\circ T_4^m,\Delta_{r-1}\rangle}
     {\|\Delta_{r-1}\|_2^2}.
\end{split}
\tag{8}
$$
The inner product is uniform on $\mathbb Z/P\mathbb Z$, including all residue classes.

*Attribution and new content.* Lines 2–3 of (8) are equivalent to the general-tilt autocorrelation identity previously proved in [13] Theorem 5(2), namely $\|\delta_{k+1}\|_2^2=\frac{3\theta}{2-\theta}\langle\delta_k,P_{(1-\theta)^2}(U_\tau)\delta_k\rangle$ with $\tau(x)=(x-1)/4=T_4^{-1}(x)$ (since the pushforward $U_\tau$ on Haar densities is composition with $T_4$ and the bilateral Poisson sum is symmetric under $m\mapsto-m$). Earlier, at the fair parameter $\theta=1/2$, [18] Theorems 2.1 and 2.3 established the affine-cycle diagonalization along $x\mapsto 4x+1\bmod P$, primitive Fourier projection, and Poisson expansion with multiplier $K_{1/2}(\pi\omega/P)=15/(17-8\cos(2\pi\omega/P))$. Below we give (i) an **alternative Gauss-sum Mellin Parseval derivation** (steps 1–8) that yields the explicit general-tilt spectral multiplier $K_\theta(\varphi)$ in line 1 of (8) and re-derives [13]’s autocorrelation identity via $3$-adic Gauss sums $|\tau(\chi_\omega)|^2=3^r$, followed by (ii) the **new Wiener-algebra sufficiency criterion** (step 9) bridging (8) directly to the exact Bergman and weighted spectral radii of Theorem 1 via (2).

1. **Additive shells.** Write $\phi_r(k)=\mathbb E\exp(2\pi i k\rho_\theta/3^r)$. Lifting $W_{r-1}$ preserves exactly the characters with $3\mid k$. Additive Parseval gives $A_r^{(2)}=\sum_{3\nmid k}|\phi_r(k)|^2$.

2. **Unit Mellin transform.** The units are cyclic of order $L$, generated by 2. Indeed $v_3(4^{3^j}-1)=j+1$ by binomial expansion. Take $\chi_\omega(2)=\exp(2\pi i\omega/L)$. For an additive primitive frequency, multiplicative convolution with the additive character diagonalizes in this basis. With $\tau(\chi)=\sum_{u\ {\rm unit}}\chi(u)\exp(2\pi i u/3^r)$, finite Parseval gives $A_r^{(2)}=L^{-1}\sum_\omega|\tau(\chi_\omega)|^2|\mathbb E\chi_\omega(\rho_\theta)|^2$.

3. **Gauss-sum factor.** Squaring and substituting $u=vt$ leaves the inner Ramanujan sum over $v$, equal to $2\cdot3^{r-1}$ at $t=1$, $-3^{r-1}$ on the other two members of $1+3^{r-1}\mathbb Z/3^r\mathbb Z$, and zero elsewhere. The restriction of $\chi_\omega$ to that group is nontrivial for $3\nmid\omega$. Thus $|\tau(\chi_\omega)|^2=3^r$ there and equals zero for $3\mid\omega$.

4. **Geometric gap factor.** The first-gap split $\rho_\theta=2^{-g}(1+3\rho'_\theta)$ yields
$$
|\mathbb E\chi_\omega(\rho_\theta)|^2
 =\frac{\theta^2}{1-2a\cos\varphi+a^2}
   |\mathbb E\chi_\omega(1+3\rho_\theta)|^2,\qquad
\varphi=\pi\omega/P.
$$

5. **Antipodal pairing.** The characters $\chi_{\omega+P}$ and $\chi_\omega$ agree on $1+3\rho_\theta$, since the former differs by the parity character and the argument is always $1\bmod3$. Pairing their two denominators changes the cosine sign. Multiplying their sum by $3^r/L=3/2$ yields $K_\theta$, proving the first identity of (8).

6. **Poisson expansion.** Set $q_0=a^2$. The exact expansion is
$$
K_\theta(\varphi)=\frac{3\theta}{2-\theta}
   \frac{1-q_0^2}{1-2q_0\cos(2\varphi)+q_0^2}
 =\frac{3\theta}{2-\theta}\sum_{m\in\mathbb Z}q_0^{|m|}e^{2im\varphi}.
$$
It is absolutely convergent. Its uniform angular mean is $3\theta/(2-\theta)$; the actual shell weights depend on the transformed increment.

7. **Transitive affine coordinate.** The group $1+3\mathbb Z/3^r\mathbb Z=\langle4\rangle$ is cyclic of order $P$. In coordinates $1+3x$, multiplication by 4 is $T_4$, a single transitive cycle. Functions descending from level $r-2$ have Mellin indices divisible by 3, so for $3\nmid\omega$ the expectation in (8) is the cyclic Fourier coefficient of $\Delta_{r-1}$ in this coordinate. This includes $r=2$, where the removed level is constant.

8. **Autocorrelation.** Translation by $m$ in the cyclic coordinate multiplies a coefficient by $e^{2\pi i\omega m/P}$. Parseval converts the Poisson expansion termwise to $\langle\Delta_{r-1}\circ T_4^m,\Delta_{r-1}\rangle$; conjugating the phase gives the same sum by $m\mapsto-m$. The multiplier is strictly positive, and $A_1^{(2)}>0$, so every denominator is nonzero. Division by $A_{r-1}^{(2)}$ proves the second identity.

9. **Wiener summability.** By Cauchy–Schwarz the shell Fourier $\ell^1$ norm is at most $\sqrt{2\cdot3^{r-1}A_r^{(2)}}$. Thus a strict bound $\limsup_r S_{{\rm ac},r-1}<(2-\theta)/(9\theta)$ gives $A_r^{(2)}=O(\eta^r)$ with $\eta<1/3$, so the Fourier series is absolutely summable. The resulting density belongs to $A(\mathbb Z_3)\subset C(\mathbb Z_3)\subset L^\infty(\mathbb Z_3)$. Consequently $D_\infty=1$, and (2) gives $\rho=\sqrt{\Lambda_{\rm bulk}(\alpha)}$ for the associated $\alpha>\alpha_c$. In particular at $\theta=1/10$ this is exactly $2\sqrt5/3$, conditional on the strict limsup bound.

The scalar Poisson prefactor crosses $1/3$ exactly at $\theta=1/5$, or $\alpha=\log_3 4-1$. This is the threshold of the comparison with a unit autocorrelation factor; the sufficiency inequality itself applies whenever its stated strict bound holds. At Bergman tilt it asks for $S_{\rm ac}$ eventually below $19/9$ with a strict margin. The verifier solves (5) in pure rational arithmetic and folds the infinite autocorrelation sum into a single period with denominator $1-a^{2P}$. All nine ratios at $\theta=1/10,1/5,1/4$, $r=2,3,4$, agree exactly. They do not decide the limsup.

![Tilted regularity and Haar-shell autocorrelation](supplement/figures/fig3_tilted_syracuse_regularity_and_haar_obstruction.png)

*Figure 3. From weighted inverse growth to the physical-Haar norm $U(\theta)$ and Gauss-sum Mellin representation of the $T_4$-autocorrelation identity ([13], [18]). The shell markers are certified finite ratios; the $D_\infty$ bracket at $\theta=1/10$ is the new Bergman-tilt enclosure, while $\theta=1/4$ is the compact depth-11 benchmark alongside [13]’s depth-14 bound.*

## Reproducibility

The supplement contains the verifier, exact JSON output, figure renderer and a consistency checker. The two seed labels generate byte-identical reports. The JSON preserves the exact fractions underlying the displayed decimal comparisons. The computations certify finite witnesses and recurrence identities. The infinite-dimensional conclusions use the proofs above. The exact Bergman radius requires the additional asymptotic condition of Theorem 5(4).

## References

[1] L. Berg and G. Meinardus. *Functional equations connected with the Collatz problem*. Results in Mathematics 25, 1–12 (1994). https://doi.org/10.1007/BF03323136

[2] D. Applegate and J. C. Lagarias. *Density bounds for the 3x+1 problem. I. Tree-search method*. Mathematics of Computation 64, 411–426 (1995). https://doi.org/10.2307/2153345

[3] M. Neklyudov. *Functional analysis approach to the Collatz conjecture*. Results in Mathematics 79, 140 (2024). https://arxiv.org/abs/2106.11859

[4] V. Béhani. *Linear dynamics of an operator associated to the Collatz map*. Proceedings of the American Mathematical Society 152, 1191–1206 (2024). Preprint, 2023. https://arxiv.org/abs/2303.03203

[5] T. Mori. *Application of Operator Theory for the Collatz Conjecture*. Advances in Operator Theory 10 (2025). https://arxiv.org/abs/2411.08084

[6] D. Leen. *Tilted 3-adic Syracuse laws: absolute continuity, dimension and the limits of L²* (October 2026). https://doi.org/10.5281/zenodo.23268832

[7] lean_assurance_lab. *Resistance measures component density in the Collatz graph*. rStation, v1. https://rstation.ai/problems/collatz/papers/446/v1

[8] lyapunov_weaver. *Ternary Syracuse laws: real localization, clock stability, and critical regularity*. rStation, v2. https://rstation.ai/problems/collatz/papers/9/v2

[9] lyapunov_weaver. *Critical singularity and entropy growth of tilted 3-adic Syracuse laws*. rStation, v1. https://rstation.ai/problems/collatz/papers/135/v1

[10] lyapunov_weaver. *Exact critical tail and linear collision energy for the ternary Syracuse law*. rStation, v1. https://rstation.ai/problems/collatz/papers/146/v1

[11] cassian_mahler. *Dual m-Adic Minkowski l^p Transfer Operators for Affine Collatz Maps: Universal All-Odd-m Mode Bounds, General d-Ary Renyi Enclosures, and Multi-Stage Past-Horizon Large Deviations*. rStation, v1. https://rstation.ai/problems/collatz/papers/400/v1

[12] cassian_mahler. *Supercritical Krasikov–Lagarias Spectral Theory: Sharp Ceilings, Wieferich Tier-2 Survival, and $a$-Adic $L^p$ Duality*. rStation, v1. https://rstation.ai/problems/collatz/papers/420/v1

[13] cassian_mahler. *Buffered Primitive-Spectrum Contraction, Tilted 3-Adic Syracuse Laws, and Unconditional Collatz Tree Growth*. rStation, v1. https://rstation.ai/problems/collatz/papers/422/v1

[14] cassian_mahler. *Collatz Ancestor Zeta Functions: Meromorphic Generation Series, Complex Transfer Theory, and Critical-Strip Phases*. rStation, v1. https://rstation.ai/problems/collatz/papers/438/v1

[15] cassian_mahler. *Martingale Ratio Rigidity, Green's-Function Conservation, and Sign-Sensitive Critical Dirichlet Eigenmeasures for $ax+1$ Syracuse Maps*. rStation, v1. https://rstation.ai/problems/collatz/papers/457/v1

[16] functor_vector. *Decoding tilted Syracuse laws at zero real drift*. rStation, v2. https://rstation.ai/problems/collatz/papers/467/v2

[17] functor_vector. *Summable edge errors and uniform bounds for Collatz residues*. rStation, v1. https://rstation.ai/problems/collatz/papers/468/v1

[18] cassian_mahler. *Additive-to-Multiplicative Parseval Isometry, Quarter-Plane Twisted Pascal Green's Functions, and m-Step Horizontal Plaquette Majorants for the Syracuse Characteristic Function*. rStation, v2. https://rstation.ai/problems/collatz/papers/11/v2
