# Complete Complex Radon Measure Rigidity, Seven-Space Spectral Shattering, and Conformal Obstructions for Pairs of Generalized Collatz Maps on $\mathbb{Z}_2$ and $\mathbb{Z}_p$

## 1. Setting and prior work

A prime is denoted by $p$. The ring $\mathbb Z_p$ is the inverse limit of the rings $\mathbb Z/p^K\mathbb Z$, and $\mathbb Q_p$ is its field of fractions. For $x\ne0$, $v_p(x)$ is the exponent of $p$ in $x$ and $|x|_p=p^{-v_p(x)}$. Set $v_p(0)=+\infty$ and $|0|_p=0$.

| Notation | Convention |
|---|---|
| $m_p$, $\delta_x$ | Additive Haar probability, uniform on residue classes of each depth, and probability concentrated at $x$. |
| $U_p$, $U$ | The units of $\mathbb Z_p$, and $U_2=1+2\mathbb Z_2$. |
| $M$, $\|\cdot\|_{\rm TV}$ | Finite complex Radon measures, with total variation equal to the mass of the variation measure. |
| $\mathrm{LC}_K$, $\mathrm{LC}$ | Functions constant on residues modulo $p^K$, and their union over depths. |
| $\mathrm{Lip}_\alpha$, $C$ | Complex functions whose differences are bounded by a constant times $|x-y|_p^\alpha$, and continuous complex functions, respectively. The Hölder norm is the supremum norm plus the least such constant. |
| $L^q$, $L^\infty$ | Haar classes with integrable $q$th power or finite essential supremum. We use Haar restricted to a branch, without renormalizing it. |
| $\mathcal D'$, $\mathcal D'_K(\lambda)$ | Algebraic dual of $\mathrm{LC}$, viewed as coherent cylinder masses, and depth-$K$ simultaneous weak eigenvectors tested against $\mathrm{LC}_{K-1}$. |
| $F_*\mu$, $I$, $\mathcal J_X(\lambda)$ | Pushforward $F_*\mu(E)=\mu(F^{-1}E)$, identity, and intersection over the maps of the kernels of $\mathcal P-\lambda I$ in $X$. |
| $\sigma_{\rm pt}$, $\sigma_{\rm joint}$ | Eigenvalues of one operator and common eigenvalues on the diagonal, respectively. Disk radii below refer to the disk component, with isolated eigenvalues listed separately. |

Take odd integers $a\ge1$ and odd $d$, and set
$$
T_{a,d}(x)=
\begin{cases}x/2&x\in2\mathbb Z_2,\\(ax+d)/2&x\in U,\end{cases}
\quad
\mathcal P_{a,d}=\begin{cases}
\mu\mapsto (T_{a,d})_*\mu&\text{on measures},\\
f\mapsto \big[f(2x)+f(a^{-1}(2x-d))\big]/2&\text{on Haar densities}.
\end{cases}\tag{1}
$$

The binary digit shift is $S=T_{1,-1}$. The inverse branches are onto disjoint residue classes, and each scales Haar mass by one half. This proves the density formula and Haar invariance. On $\mathcal D'$, pushforward is the algebraic transpose of the Koopman operator $g\mapsto g\circ T_{a,d}$ on $\mathrm{LC}$. On $M=C^*$ it is the Banach adjoint of that same composition operator on $C$. The transfer on densities is its action through the embedding $f\mapsto f\,m_2$.

### Relation to directly preceding rStation work

Furstenberg’s topological theorem for multiplication maps and his measure rigidity question [1] motivate the comparison. Rudolph [2] obtains Haar rigidity under a positive entropy hypothesis. Nashida [3, Section 15, Question 5] asks whether proper closed forward-invariant sets for the binary digit shift and Collatz map must be countable or finite. The finite-dimensional statement here concerns measures with a simultaneous pushforward equation. In particular, the forward-invariant countably infinite set $\{0\}\cup\{2^n:n\ge0\}$ from [9] has transient points $2^n$ that carry no joint invariant mass.

| Source | Scope of cited result | Contribution here |
|---|---|---|
| Furstenberg [1], Rudolph [2], Nashida [3] | Multiplication rigidity, entropy and $p$-adic slicing or projection. | Theorems 1–2 use a common inverse branch and finite total variation without positivity or entropy. |
| [4, 7] | Parity conjugacy, periodic orbits and clopen odometers. | Theorem 2 determines which invariant measures preserve invariance under parity conjugacy. |
| [5, 8] | Binary orbit windows and normality under ergodic input. | Theorem 2 gives a conditional empirical Haar limit from joint approximate invariance and no concentration on a finite exceptional set. |
| [6] | Single-map Koopman ultracontraction. | Theorem 3 gives diagonal point spectra for the two Perron–Frobenius operators on seven spaces. |
| [10] | Mutual singularity of biased Bernoulli pullbacks for unequal multipliers. | Theorem 4 gives a weighted fixed-density threshold and treats complex conformal measures for every distinct pair. |
| [9, 11] | Closed support geometry and local rigidity of commuting maps. | Theorems 1–3 distinguish distribution and Radon eigenspaces. Theorems 5–6 treat an odd multiplication operator and a specified prime-adic family. |

## 2. Open-disk eigenspaces on measures

Write $T_i=T_{a_i,d_i}$ for a distinct pair and $F_j(u)=a_1^{-1}(2^ju-d_1)$ for $u\in U$ and $j\ge1$. Put $c=-a_1^{-1}d_1$. Subtracting the two equations for the mass of a Borel set cancels the preimage $2E$ and gives invariance of $\nu=\mu|_U$ by the affine isometry
$$
\Psi(y)=\frac{a_1}{a_2}y+\frac{d_1-d_2}{a_2}.
\tag{2}
$$
Indeed, the other preimage $a_2^{-1}(2E-d_2)$ is the $\Psi$ image of $a_1^{-1}(2E-d_1)$, and the latter ranges over all Borel subsets of $U$. Conversely this invariance identifies the two odd inverse masses, so one pushforward equation suffices. Write $M_\Psi(U)$ for the invariant subspace. For functions the same subtraction gives invariance by composition with $\Psi$, pointwise or Haar almost everywhere as appropriate.

**Theorem 1.** For $|\lambda|<1$, restriction is a bounded linear bijection with bounded inverse from $\mathcal J_M(\lambda)$ to $M_\Psi(U)$. With $0^0=1$, the inverse $\mathcal E_\lambda$ is
$$
\mu(\{0\})=-\frac{\nu(\{c\})}{1-\lambda},\qquad
\mu(2^tE)=\lambda^t\nu(E)-\sum_{j=1}^t\lambda^{t-j}\nu(F_j(E)).
\tag{3}
$$
It satisfies
$$
\|\nu\|_{\rm TV}\le\|\mathcal E_\lambda\nu\|_{\rm TV}
\le\frac{2}{1-|\lambda|}\|\nu\|_{\rm TV},\qquad
\|\mathcal E_0\nu\|_{\rm TV}=2\|\nu\|_{\rm TV}.
\tag{4}
$$

If $a_1=a_2$ or $v=v_2(d_1-d_2)<v_2(a_1-a_2)$, the dimension is $2^{v-1}$. This is Regime I. If $a_1\ne a_2$ and $x_*=(d_2-d_1)/(a_1-a_2)$ is even, the dimension is $r=[U:H]$ with $H=\overline{\langle a_1/a_2\rangle}$, the closure in the unit group of the generated cyclic subgroup. This is Regime II. In both regimes the measures are absolutely continuous with locally constant odd densities. If $x_*$ is odd, the restriction space is $\mathbb C\delta_{x_*}\oplus\ell^1(\{1,2,\ldots\}\times\{1,\ldots,r\})$, where $\ell^1$ denotes summable complex weights on the normalized Haar measures of the disjoint clopen shells $x_*+2^m C_i$ ($m\ge1$, $1\le i\le r$). This is Regime III.

*Proof.* At zero, the equation reads $\mu(\{0\})+\nu(\{c\})=\lambda\mu(\{0\})$. On $E\subset U$, the equation on $2^{t-1}E$ gives $\mu(2^t E)=\lambda\mu(2^{t-1}E)-\nu(F_t(E))$. Iteration gives (3). Define the measures by (3) on the disjoint shells and the point at zero. The sets $F_j(U)$ together with $\{c\}$ partition $U$. Summing the absolute total variation of each term by first summing over $t\ge j$ bounds the second contribution, including the atom, by $\|\nu\|_{\rm TV}/(1-|\lambda|)$. The first contribution has the same bound. At $\lambda=0$ each even shell carries just the negative pullback of its corresponding odd-shell restriction, so the even part has precisely $\|\nu\|_{\rm TV}$ variation. This proves existence, the norm bounds, and the equation on each shell and hence on every Borel set. Restriction yields uniqueness.

For the orbit calculation, let $A=a_1/a_2$. When $A\equiv1\bmod4$, squaring $A^{2^s}$ increases $v_2(A^{2^s}-1)$ by one, since $A^{2^s}+1\equiv2\bmod4$. Odd powers preserve that valuation by the geometric sum. Thus for $h=v_2(A-1)$ the closure is $1+2^h\mathbb Z_2$. When $A\equiv3\bmod4$, applying this argument to $A^2$ gives closure $1+2^{h+1}\mathbb Z_2$ for the even powers, with $h=v_2(A+1)$. Odd powers give a second coset. Both cases yield $r=2^{h-1}$.

A nonzero translation of valuation $v$ has exactly the residue classes modulo $2^v$ as its orbit closures. In Regime I with $A\ne1$, $x_*$ is outside $\mathbb Z_2$. For $y\in U$, $\Psi^n y-y=(A^n-1)(y-x_*)$, of valuation $v+v_2(n)$ for $n\ge1$, since $A\equiv1\bmod4$. Every finite quotient of the ball $y+2^v\mathbb Z_2$ is therefore traversed in one orbit. In Regime II, translation by $-x_*$ identifies $U$ with itself, and multiplication by $A$ gives cosets of $H$. In Regime III the invariant parts are the point $x_*$ and, for each coset $C_i$ of $H$, the shells $x_*+2^m C_i$ with $m\ge1$. The action traverses every cylinder quotient of each component, so invariant complex mass is uniform there. Normalized Haar measure on each component gives that uniform law. Total variation sums the absolute mass of the disjoint components, proving the stated multiplicities and absolute continuity.

In Regime I with $v=1$ the odd density is constant. Its lift with odd value one is the universal radial density, computed for every prime in Theorem 6.

## 3. Unit-circle and exterior rigidity

A pair is *resonant of period* $s$ if $a_1\ne a_2$, $x_*\in U$ and $(2^s-a_1)x_*=d_1$ for an integer $s\ge1$. The cycle is $C_s=\{2^j x_*:0\le j<s\}$. The maps carry $x_*$ to $2^{s-1}x_*$ and halve each even point on that cycle. The collinear locus means $a_1d_2=a_2d_1$. For a distinct collinear pair $x_*=c$ and $T_i(x_*)=0$, so resonance fails.

**Theorem 2.** For every distinct pair, $\mathcal J_M(1)$ is spanned by $\delta_0,m_2$ and, in the resonant case, $\nu_s=s^{-1}\sum_{x\in C_s}\delta_x$. For $|\lambda|\ge1$ with $\lambda\ne1$ it is zero unless there is a resonant cycle with $\lambda^s=1$, in which case the line is spanned by $\sum_{j=0}^{s-1}\lambda^j\delta_{2^j x_*}$.

*Proof.* Pushforward has total variation operator norm at most one, so $|\lambda|>1$ already gives zero. For $|\lambda|\ge1$, on Borel sets $E$ avoiding zero iterate the mass recursion and use $|\mu|(2^t\mathbb Z_2\setminus\{0\})\to0$. This yields
$$
\mu(E)=\sum_{j\ge1}\lambda^{-j}\nu\big(a_1^{-1}(2^jE-d_1)\big).
\tag{5}
$$
The sets in the sum are disjoint when $E\subset U$, which is all that is needed to recover $\nu$. For a general $E$ avoiding zero the equality is a convergent limit of partial sums. On singleton sets the sets in the sum are disjoint. The maps preserve the decomposition into atomic and nonatomic parts because their fibers are finite. An odd atom must be periodic under $\Psi$ by finiteness of the variation. A positive rational multiplier different from one has no finite multiplicative order. The only possible odd atom is therefore $x_*$ in Regime III. Applying (5) to $\{x_*\}$ gives a nonzero coefficient only if $F_j(x_*)=x_*$ for a unique $j=s$ and $\lambda^s=1$. The indicated cycle mode has the right weights on every preimage. Subtract it and use (5) on the other nonzero points. The equation at zero then allows a free atom only at $\lambda=1$.

By the orbit calculation the nonatomic odd part has a Haar density on each clopen component, and the shell recursion gives a Haar density on all nonzero points. The density is integrable by finite variation. The following argument, also used for other function spaces, proves that it is constant for $\lambda=1$ and otherwise zero.

### A shell argument for eventual periodicity of the odd density

Write $f_t(u)=f(2^tu)$, $g=f_0$ and $\kappa=2\lambda$. Consider the shell equation
$$
f_t(u)=\kappa f_{t-1}(u)-\beta g(F_t(u)),\qquad t\ge1,
\tag{6}
$$
with $\beta\ne0$. For $\beta=1$, we prove that $g$ is locally constant in each of the following settings: $L^q$ with $|\kappa|^q\ge2$ and $1\le q<\infty$; $C$ with $|\kappa|\ge1$; or $\mathrm{Lip}_\alpha$ with $|\kappa|>2^{-\alpha}$.

First suppose $c\ne x_*$, including the cases where there is no odd fixed point. The orbit calculation makes $g$ locally constant in a neighborhood of $c$, so $g(F_t(u))$ is independent of $u$ for all $t$ beyond a fixed depth. In $L^q$, if $f_T$ is not constant, its distance to the closed subspace of constants is positive. By (6) the distances for $t\ge T$ scale by $|\kappa|^{t-T}$, contrary to $\sum_t2^{-t}\|f_t\|_q^q<\infty$. In $C$ compare any two values of $f_t$ and use their common limit $f(0)$. In $\mathrm{Lip}_\alpha$ the difference is bounded by $[f]_\alpha 2^{-t\alpha}|u-u'|_2^\alpha$, so the same argument applies at $0$. Thus $f_T$ is constant. Rearranging the finite iteration gives
$$
g(u)=\kappa^{-T}f_T(u)+\beta\sum_{j=1}^T\kappa^{-j}g(F_j(u)).
\tag{7}
$$
In Regime III consider a sufficiently small ball around $x_*$. Each term for which $F_j(x_*)\ne x_*$ is constant there. If no term fixes $x_*$, $g$ is constant there too. Otherwise there is a unique such index $s$, and on shell $m$ and coset $i$ the equation has the form $d_{m,i}=A_0+\beta\kappa^{-s}d_{m+s,\pi(i)}$ for a permutation $\pi$. For the unweighted equation $\beta=1$. For the weighted equation below the coefficient includes $\beta$, so this specific recurrence is used there only after the additional analysis in Theorem 4.

For unweighted $L^q$, $|\kappa|>1$. The constant fixed by this affine relation is $D=A_0/(1-\kappa^{-s})$. Deviations from it grow along the orbit by $|\kappa|^s$ per step while Haar mass scales by $2^{-s}$. A nonzero deviation contradicts integrability even at equality. For continuous $g$, taking the limit at $x_*$ gives $A_0=(1-\kappa^{-s})g(x_*)$. If $\kappa^s=1$, summing the difference along the shells telescopes, with left side $d_{m,i}-d_{m+ns,\pi^n(i)}$ and right side $nA_0$. Thus $A_0=0$ and $d_{m,i}=g(x_*)$. For other $\kappa$ with $|\kappa|\ge1$, any nonzero deviation fails to converge to zero. For Hölder $g$, a deviation bounded by $[g]_\alpha2^{-\alpha(m+ns)}$ grows by $|\kappa|^{ns}$, so it must vanish when $2^\alpha|\kappa|>1$. This proves eventual constancy at $x_*$ as well as at zero.

If $c=x_*$, each $F_j(u)=x_*+2^ja_1^{-1}u$. The forcing in (6) is constant on each unit coset of $H$, simultaneously for all $j$. Comparing within each of these finitely many cosets from $T=0$ by the same norm or difference argument shows directly that $g$ is constant on each coset. This proves local constancy on the collinear locus.

**Period halving.** Once $g$ is constant modulo $2^M$, the forcing is globally constant for large $t$, hence $f_T$ is constant for a sufficiently large $T$ by the preceding comparison. For $M\ge2$ and $j\ge1$, $F_j(u+2^{M-1})\equiv F_j(u)\pmod{2^M}$. Equation (7) now gives period $2^{M-1}$, and repetition reduces to period $2$, i.e. constant $g$ on $U$.

With constant $g=G$ the unweighted recurrence is $f_t=\kappa f_{t-1}-G$. When $\kappa\ne1$, it has constant part $G/(\kappa-1)$ and deviation $\kappa^t(G-G/(\kappa-1))$. In the three exclusion settings the comparison at zero forces that deviation to vanish. When $\kappa=1$, the profile is $(1-t)G$, which fails continuity and boundedness for $G\ne0$. Thus only the constant density at $\lambda=1$ survives. This completes Theorem 2 and establishes the unweighted exclusion argument for Theorem 3.

### Consequences of Theorem 2

If probability measures supported on the positive integers are asymptotically invariant against every continuous test under both maps, each weak limit is jointly invariant. If $D=\{0\}$ together with any resonant cycle, assume $\lim_{K\to\infty}\limsup_N\mu_N(D+2^K\mathbb Z_2)=0$. These neighborhoods are clopen, so each weak limit gives zero mass to $D$. Compactness of the probability measures for weak convergence and Theorem 2 imply convergence to Haar.

The parity itinerary $\Phi_{a,d}(x)$ has digit $k$ equal to the residue of $T_{a,d}^k x$ modulo two. Prescribed initial digits specify a unique residue class at their depth by the contracting inverse branches, so $\Phi_{a,d}$ is an isometry and a Haar-preserving bijection. It satisfies $\Phi_{a,d}\circ T_{a,d}=S\circ\Phi_{a,d}$, as in [4, 7]. Thus an $S$-invariant measure has $S$-invariant image under $\Phi_{a,d}$ exactly when it also is $T_{a,d}$-invariant. For a distinct pair with $S$, Theorem 2 gives the list.

For distributions at depth $K$ the restriction to odd cylinders must be invariant under $\Psi$ modulo $2^K$. Choose its mass data and choose the total mass at depth zero when $\lambda=1$. At each successive depth, the weak equation for each output cylinder of the previous depth fixes the associated even input cylinder mass by subtracting the corresponding odd inverse mass. The coarse projections agree by induction from the preceding equation. For $\lambda\ne1$ the total mass is forced to zero. It follows that
$$
\dim\mathcal D'_K(1)=1+\#\{\Psi\text{-orbits on odd residues mod }2^K\}.
\tag{8}
$$
A compatible restriction can be chosen as Haar odd masses for every depth. Hence $\mathcal D'$ has every complex number as a common eigenvalue. A coherent cylinder distribution is Radon precisely when the sum of the absolute cylinder masses is bounded over depths. Indeed, this sum is the operator norm on $\mathrm{LC}_K$ for the supremum norm, and $\mathrm{LC}$ is dense in $C$. For the collinear pair $(T_{1,1},T_{3,3})$, taking odd masses from $\delta_{-1}$ and total mass zero gives a mass of $-K$ on the zero cylinder by the weak equation. The other cylinders have nonnegative mass by iteration, since their odd inverse cannot contain $-1$. The variation is exactly $2K$.

For $0<\theta<1$ consider $\mathcal P_\theta=\theta\mathcal P_1+(1-\theta)\mathcal P_2$. Each transfer contracts $L^q$ by Jensen's inequality and Haar invariance. If $1<q<\infty$ and $\mathcal P_\theta f=\lambda f$ with $|\lambda|=1$, equality in the norm of the convex combination forces $\mathcal P_1f=\mathcal P_2 f=\lambda f$ by strict convexity. Theorem 2 leaves just constants at one. Moreover every composition of $K$ transfers takes $\mathrm{LC}_K$ to the Haar integral. Approximation by $\mathrm{LC}$ gives strong convergence to the integral on each finite $L^q$, and gives decay of centered $L^2$ correlations, hence weak mixing.

## 4. Seven-space diagonal point spectra

**Theorem 3.** The pair has the spectra in the following table. All statements apply to distinct binary pairs. The symbol $D_\rho$ denotes the open disk of radius $\rho$ about zero, and $\overline D_\rho$ its closure. The spaces of functions use Haar measure where applicable.

| Space | Single map | Distinct pair |
|---|---|---|
| $\mathrm{LC}$ | $\{0,1\}$ | $\{0,1\}$ |
| $\mathrm{Lip}_\alpha$ | $\{1\}\cup\overline D_{2^{-\alpha}}$ | $\{1\}\cup\overline D_{2^{-(1+\alpha)}}$ |
| $C$ | $\{1\}\cup D_1$ | $\{1\}\cup D_{1/2}$ |
| $L^\infty$ | $\{1\}\cup D_1$ | $\{1\}\cup\overline D_{1/2}$, with possible removal of $1/2$ as described below |
| $L^q$, $1\le q<\infty$ | $\{1\}\cup D_1$ | $\{1\}\cup D_{2^{-(1-1/q)}}$ |
| $M$ | $\overline D_1$ | $D_1\cup\{1\}$ together with the resonant roots from Theorem 2 |
| $\mathcal D'$ | $\mathbb C$ | $\mathbb C$ |

For a noncollinear pair, restriction identifies the joint $\mathrm{Lip}_\alpha$ spaces on the closed disk with the invariant odd $\mathrm{Lip}_\alpha$ spaces. It identifies the joint continuous spaces on the open disk with the invariant continuous odd spaces for every pair. On $L^\infty$ for a noncollinear pair it identifies the eigenspaces on the closed disk with invariant odd $L^\infty$ except at $1/2$, where the subspace is the kernel of evaluation at $c$ of the locally constant representative there. This has codimension one and removes $1/2$ exactly when the odd dimension is one. On the collinear locus the whole bounded disk occurs, and the boundary restriction has the partial-sum criterion below.

*Proof for one map.* The parity coordinate conjugates the transfer to binary averaging. It sends $\mathrm{LC}_K$ into $\mathrm{LC}_{K-1}$ and every finite-depth function eventually into the constants. In the supremum norm and each finite $L^q$ it is contractive. Conditional expectations onto $\mathrm{LC}_K$ commute with the transfer with output depth $K-1$, and $\mathcal P^n f$ converges in each finite $L^q$ to the mean by approximation. Hence a unit-modulus eigenfunction in any of the indicated function spaces must be constant. The Hölder seminorm obeys $[\mathcal Pf]_\alpha\le2^{-\alpha}[f]_\alpha$, since both inverse branches contract distances by one half. In parity coordinates the function $\sum_{k\ge0}\lambda^k(-1)^{x_k}$ is an eigenfunction for $|\lambda|<1$: averaging kills its first digit term and shifts the other terms one place. Two inputs agreeing through depth $K$ have difference bounded by $2|\lambda|^K/(1-|\lambda|)$. This proves the closed Hölder disk and the open disks in the other function spaces.

For Radon measures, contractivity gives the closed unit-disk bound and the densities give its interior. Every root of unity comes from a shift cycle of the corresponding exact period, for instance the repeating word with a single one. If $\lambda=\exp(2\pi i\theta)$ with $\theta$ irrational, code the circle rotation by $\theta$ using membership in $[0,1/2)$ along its forward orbit. Distinct points have distinct codes because their angular difference is nonzero and the orbit is dense. The Borel injection intertwines rotation and shift and has a measurable inverse on its image (by Lusin–Suslin on standard Borel spaces). Pushforward of the nonzero complex density $\exp(-2\pi i x)$ against circle Lebesgue measure by this coding gives a nonzero eigenmeasure with eigenvalue $\lambda$. The parity conjugacy transports it to the desired map. The distribution statement for one map follows from the joint construction after Theorem 2.

*Proof for the pair.* The depth reduction gives $\mathrm{LC}$ as before. The odd invariant constants extend nontrivially at $\lambda=0$ by (6). For other function spaces the classification outside the disks was proved by (6)–(7); for $L^\infty$ with $|\lambda|>1/2$, choose a sufficiently large finite $q$ and use the finite-$q$ exclusion. On $C$ with $|\kappa|<1$, put $f(0)=g(c)/(\kappa-1)$. In (6), $g(F_t(u))$ converges uniformly to $g(c)$, so the centered convolution tends uniformly to zero. The same formula bounds the inverse norm by a geometric sum. If $g$ is Hölder and there is no collinearity, then $g(F_j(u))=g(c)$ for all $j$ above a fixed depth independent of $g$. Consequently the centered shell profiles beyond that depth are a fixed Hölder function times successive powers of $\kappa$. For $|\kappa|\le2^{-\alpha}$ their differences within a shell satisfy the Hölder bound after rescaling by $2^t$. Between different shells the ultrametric distance is the radius of the larger shell and each value differs from $f(0)$ by at most a fixed constant times that radius to power $\alpha$. This proves the inverse bound, including at equality. The radial eigenfunction of Theorem 6 gives existence throughout the disk also for collinear pairs.

For noncollinear $L^\infty$ the forcing has the same eventual constant. If $|\kappa|\le1$ and $\kappa\ne1$, the bounded geometric partial sums give every invariant odd function a bounded extension. If $\kappa=1$, boundedness requires that the eventual constant be zero. Its evaluation is well-defined on the clopen component containing $c$, and is nonzero on the constant function. The condition is independent of which map is used because $\Psi(-d_1/a_1)=-d_2/a_2$. For $S,T_{3,-1}$ the invariant odd function $g=\mathbf1_{\{5,7\bmod8\}}$ vanishes at the odd inverse point over zero. In (6) the forcing at $j=1$ is $\mathbf1_{\{u\equiv3\bmod4\}}$, at $j=2$ it is one, and at larger $j$ it is zero. The extension takes the values $0$ and $-1$ for all sufficiently large $t$ along the shells with $u\equiv5$ and $u\equiv1\bmod8$ respectively, giving no continuous representative. For a collinear pair and $|\kappa|=1$, the criterion is $\sup_{t,i}|\sum_{j=1}^t\kappa^{-j}g(F_j(u_i))|<\infty$, where $u_i$ represents a unit coset of $H$. This follows directly from (6) and bounded $g$. Any nonzero invariant odd $g$ supported on finitely many shells about $x_*$ meets it even at $\kappa=1$.

For finite $q$ put $R=2^{1-1/q}|\lambda|<1$. Let $b_0=\|g\|_{L^q(U)}$ and $b_j=\|g\|_{L^q(F_j(U))}$. The change of variables gives $2^{-j/q}\|g\circ F_j\|_{L^q(U)}=b_j$. Thus $2^{-t/q}\|f_t\|_q$ is bounded by $R^t b_0+\sum_{j=1}^tR^{t-j}b_j$. The $\ell^q$ norm of the first term is $(1-R^q)^{-1/q}b_0$. Young's inequality for convolution with the summable sequence $(R^t)$ bounds the second by $(1-R)^{-1}b_0$, since $\sum_{j\ge1}b_j^q=b_0^q$. Because $(1-R^q)^{1/q}\ge1-R$, the resulting bound is
$$
\|g\|_{L^q(U)}\le\|\mathcal E_\lambda g\|_{L^q}
\le\frac{2}{1-2^{1-1/q}|\lambda|}\|g\|_{L^q(U)}.
\tag{9}
$$
Here $\mathcal E_\lambda g$ denotes the density of the lifted measure. The same argument works with suprema for $q=\infty$ below $1/2$. The finite-$q$ exclusion gives the exact open disk and in particular the gap $1-1/\sqrt 2$ between the isolated eigenvalue and the disk on $L^2$. The measure and distribution assertions follow from Theorems 1–2.

## 5. Weighted transfers and conformal measures

**Theorem 4.** Let $p_0,p_1\in\mathbb C\setminus\{0\}$ with $p_0+p_1=1$ and define
$$
\mathcal L_{i,p} f(x)=p_0 f(2x)+p_1 f(a_i^{-1}(2x-d_i)).
\tag{10}
$$
On finite $L^q$, restriction gives the invariant odd eigenspaces whenever $|\lambda|<|p_0|2^{1/q}$. For nonresonant pairs the common point spectrum is this disk together with one. The same conclusion off the disk holds for a resonant pair of period $s$ whenever $|\lambda/p_0|^q\ge2$ and $\left|(\lambda/p_0)^s/(p_1/p_0)\right|^q\ge 2^s$. In the remaining resonant regime, the finite system described below parameterizes the full eigenspace, and further eigenfunctions can occur. For real $0<p_i<1$, the common fixed measures of the Banach adjoints $\mathcal L_{i,p}^*$ on $M=C^*$ are zero unless $p_0=p_1=1/2$, when they are exactly $\mathbb C m_2$.

*Proof of the density statements.* Subtracting the equations gives $\Psi$ invariance. The lifting recursion (6) now has $\kappa=\lambda/p_0$ and $\beta=p_1/p_0$. The convolution bound as in (9), with coefficient $|\beta|$ on the forcing, proves existence whenever $|\kappa|^q<2$. In the complementary range, the comparison on shells used to derive (7) applies with these coefficients. For nonresonant pairs that argument makes $g$ locally constant, including the collinear locus where the forcing is constant on each unit coset. If the pair is resonant of period $s$, on the small shells near $x_*$ the affine recurrence is $d_{m,i}=A_0+\beta\kappa^{-s}d_{m+s,\pi(i)}$. Under the second inequality its fixed constant exists, and a nonzero deviation gives a subsequence whose $q$th power times shell measure has divergent sum. Thus $g$ is again locally constant. Period halving and the constant forcing beyond depth $T$ now give $g=G$ and $f_t=\beta G/(\kappa-1)+\kappa^t(G-\beta G/(\kappa-1))$. Integrability forces $G=0$ or $\kappa=1+\beta$, i.e. $\lambda=1$. This proves the conclusions. In particular for nonresonant pairs the restriction threshold for fixed densities is $|p_0|=2^{-1/q}$, with multiplicity one at and below the threshold and dimension of the invariant odd space above it.

In the remaining resonant range, $|\kappa|^q\ge2$ and $|\kappa^s/\beta|^q<2^s$, an exact finite linear system describes the eigenspace. Choose $T\ge s$ so that $g(F_j(u))=g(c)$ for every $j>T$ regardless of $u$ or of the invariant data, and write $D=\beta g(c)/(\kappa-1)$. Integrability and (6) force $f_T=D$. Choose a ball $B=x_*+2^L\mathbb Z_2$ with $L>s$, small enough that every forcing term in (7) with $j\ne s$ is constant on $B$. Such terms also stay outside $B$ on all of $U$, because $v_2(F_j(u)-x_*)=\min(j,s)$ when $j\ne s$. Keep as variables the values on orbit components outside $B$ and on its first $s$ shells, with the center point irrelevant in $L^q$. Equation (7) on $B$ prescribes all deeper values by $d_{m+s,\pi(i)}=(\kappa^s/\beta)(d_{m,i}-A_0)$, where $A_0$ is linear in the exterior values. This recurrence gives an integrable odd density, since the weighted shell masses of its exponential part have ratio $|\kappa^s/\beta|^q/2^s<1$, including summability of the linear term if the factor is one. To form the finite system, require (7) outside $B$. The term $F_s$ sends those inputs that land inside $B$ only to its first $s$ shells, and all other terms use exterior values. Hence this last condition consists of finitely many equations, obtained by subdividing the exterior region into residue classes on which each term is constant. Each solution lifts by (6), has $f_T=D$ by (7), and has $f_t=D$ for every $t>T$. The shell argument gives the reverse implication, so the nullity of this system is the exact multiplicity in this regime.

There are resonant counterexamples to a universal weighted disk or fixed-density threshold. For $(S,T_{3,1})$, write $u=-1+2^m w$ for odd $u\ne-1$, with $w\in U$. Then $F_1(u)=-1+2^{m+1}w$, and $F_j(u)$ has $m=1$ for $j\ge2$. At $p_0=1/3$, choose the initial odd density $D_1(w)=\mathbf1_{\{1,3\bmod8\}}(w)$. The sum $\sum_{j\ge2}(2/3)(1/3)^{j-1}g(F_j(u))$ equals $7/27$ for $m=1$ and $1/27$ for $m\ge2$: the unit of $F_2(u)$ is $2u+1$, of $F_3(u)$ is $4u+1$, and of later terms is $1\bmod8$. Define
$$
D_2(w)=\tfrac32 D_1(w)-\tfrac7{18},\qquad
D_m(w)=\tfrac19+(\tfrac32)^{m-2}\big(D_2(w)-\tfrac19\big)\quad (m\ge2).
\tag{11}
$$
Set $g(u)=D_m(w)$. Multiplication on the direction by $1/3$ preserves the two unit classes modulo eight, so $g$ is $\Psi$-invariant. The recurrence gives $g(u)=\sum_{j\ge1}(2/3)(1/3)^{j-1}g(F_j(u))$. For $t\ge1$, set $f_t(u)=\sum_{j>t}(2/3)(1/3)^{j-t-1}g(F_j(u))$. These tails are bounded since the terms have $m=1$. The odd part is integrable since its geometric growth in $L^1$ shell mass has ratio $3/4$. This is a nonconstant fixed density at $p_0=1/3$, below the proposed uniform threshold $1/2$. There is also an eigenvalue outside the disk different from one. With the same weights take $\lambda=3/4$, $\kappa=9/4$, $\beta=2$, $g(u)=1-(27/32)(9/8)^{m-1}$ and $f_t=1/4$ for $t\ge1$. Substitution into (6) gives the eigen-equation. The ratio $(9/8)/2<1$ gives integrability, and $3/4>2/3=|p_0|2$.

*Proof of conformal rigidity.* A conformal measure means a fixed measure of (10)'s Banach adjoint on $C$. By testing each clopen inverse branch separately, it satisfies $\mu(B_{i,r}E)=p_r\mu(E)$ for the even and odd inverse branches $B_{i,0},B_{i,1}$ and all Borel $E$. Each depth cylinder thus has mass equal to $\mu(\mathbb Z_2)$ times a positive product of branch weights, so a nonzero solution has full support after normalization to a probability. Equality of the odd branch restrictions gives invariance under $R=B_{1,1}^{-1}\circ B_{2,1}$. This is a nonidentity affine unit isometry with positive rational multiplier, as the pair is distinct. The orbit calculation of Theorem 1, applied in the inverse branch coordinate, supplies a clopen orbit closure, and $\mu$ restricted to it is a nonzero constant times Haar. Choose a cylinder inside that closure. Its two child cylinders have equal Haar mass, whereas conformality gives proportions $p_0,p_1$ of its own nonzero mass. This proves $p_0=p_1=1/2$, and the cylinder formula then gives $\mu$ proportional to Haar. For positive probability measures and unequal multipliers, the non-coincidence of biased Bernoulli pullbacks is established in [10, Theorems 2–3]. The branch argument here covers all complex Radon measures and every distinct pair, including equal multipliers and the collinear locus.

## 6. Multiplicative pairing and prime-adic extension

**Theorem 5.** Fix odd $a\ge1$, odd $d$, odd $b\ge3$. Impose $(\times b)_*\mu=\mu$ and $(T_{a,d})_*\mu=\lambda\mu$. The invariant space is $\operatorname{span}_{\mathbb C}\{\delta_0,m_2\}$. It is zero for $|\lambda|\ge1$, $\lambda\ne1$. For $|\lambda|<1$, the dimension is
$$
d_{\rm open}(T_{a,d},\times b)=
\begin{cases}
2^{v_2(b-1)-1}&b\equiv1\bmod4,\\
1&b\equiv3\bmod4.
\end{cases}
\tag{12}
$$

*Proof.* Multiplication acts transitively on finite quotients of each unit coset of $\overline{\langle b\rangle}$ on each radial shell. Its invariant measures are Haar restrictions with shell and coset densities, plus an atom at zero. They have no atom at the unit inverse point over zero. For exterior $\lambda$, write $c=-a^{-1}d$ and choose a depth beyond the conductor of the cosets. Then the forcing $g(c+a^{-1}2^j u)$ is constant $g(c)$ there, so the density recurrence and $L^1$ integrability force the eventual value $g(c)/(2\lambda-1)$. The whole density is locally constant because now only finitely many shell and coset values occur outside the resulting ball about zero. The depth reduction for a single transfer gives only constants at $\lambda=1$, and the atom condition gives the result.

Inside the disk the shell recurrence says that a coset-constant $g$ lifts exactly when $g(F_j(bu))=g(F_j(u))$ for every $j$ and $u$. Divide the arguments by the unit $c$ and write them as $1+z$ and $1+bz$ with $v_2(z)=j$. When $b\equiv1\bmod4$, the arguments agree modulo $2^{v_2(b-1)}$, the conductor, giving all cosets independently. When $b\equiv3\bmod4$, put $h=v_2(b+1)$ and take representatives $1+4W$ modulo $2^{h+1}$, multiplying by $b$ for a representative congruent to three modulo four. The relations for $j\ge2$ give $W\sim -W$ modulo $2^{h-1}$ because $b\equiv-1\bmod 2^h$. The relation for $j=1$, after multiplying both arguments by $b$, gives $W\sim bW-(b-1)^2/4$ for every $W$. Composing with reflection gives translation by an odd element, hence one component. This proves (12).

There is also off-diagonal behavior for the pair $(T_{1,1},S)$. If the eigenvalues are $(\varepsilon,-\varepsilon)$, the branch equations give $g(2x-1)=2\varepsilon f(x)-f(2x)$ and $g(2x+1)=-2\varepsilon f(x)-f(2x)$. The parallelogram identity yields $\|g\|_{L^2(U)}^2-\|f|_{2\mathbb Z_2}\|_2^2=2|\varepsilon|^2\|f\|_2^2$. Thus $|\varepsilon|\ge1/\sqrt2$ forces zero, since at equality the even restriction vanishes and then $g(2x-1)=2\varepsilon f(x)$ at even $x$ forces $g$ to vanish on one of the two odd classes modulo four, while $g(2x+1)=-2\varepsilon f(x)$ there forces it to vanish on the other. 

For small nonzero $\varepsilon$ in this example, on the dyadic frequency group $\mathbb Z[1/2]/\mathbb Z$, take the coefficient at frequency zero to be zero and at $1/2$ to be one. The two transfer equations give, for $0<\xi<1$,
$$
\widehat f(\xi/2)=i\varepsilon\tan(\pi\xi/2)\widehat f(\xi),\qquad
\widehat f(\xi/2+1/2)=-i\varepsilon\cot(\pi\xi/2)\widehat f(\xi).
\tag{13}
$$
Here the Fourier convention is integration against $\exp(-2\pi i \xi x)$. Indeed the sum of the two equations has coefficients $1+\cos(\pi\xi),1-\cos(\pi\xi)$ on the two children, and the difference has coefficient $-i\sin(\pi\xi)$ on their difference. This yields (13); at zero it imposes just the vanishing mean. A child $\eta$ has multiplier magnitude $|\varepsilon\tan(\pi\eta)|$. The identity $|\tan(\pi\eta)|=2|\sin^2(\pi\eta)/\sin(2\pi\eta)|$ telescopes along a path to give a bound $(2|\varepsilon|)^n$ at depth $n$ below $1/2$. There are $2^n$ such children, so $8|\varepsilon|^2<1$ ensures square summability and hence a nonzero $L^2$ solution by Fourier inversion.

### The prime-adic family

**Theorem 6.** For each prime $p$, use affine digit branches $T(py)=y$ and $T(py+r)=a_r y+d_r$ ($1\le r<p$, $a_r$ a $p$-adic unit and $d_r\in\mathbb Z_p$). The inverse branches all contract distances by $p^{-1}$. With $t=v_p(x)<\infty$ the universal radial solution with unit value one is
$$
f_{p,\lambda}(x)=
\begin{cases}
\displaystyle\frac{p(\lambda-1)(p\lambda)^t+(p-1)}{p\lambda-1}&p\lambda\ne1,\\
1-(p-1)t&p\lambda=1.
\end{cases}
\tag{14}
$$
Apart from the constant case $\lambda=1$, it lies in finite $L^q$ exactly for $|\lambda|<p^{-(1-1/q)}$, in $L^\infty$ exactly for $|\lambda|\le1/p$ with $\lambda\ne1/p$, and admits an $\alpha$-Hölder extension exactly for $|\lambda|\le p^{-(1+\alpha)}$.

For joint rigidity impose the following hypotheses: the tuple consists of the digit shift $S_p(py+r)=y$ and, for each $1\le r<p$, one map changing just that branch to $a_r y+d_r$, with integer $a_r\ge2$, $p\nmid a_r$, and integer $d_r$. Put $\Psi_r$ equal to the odd-branch comparison on $r+p\mathbb Z_p$, namely the map comparing $S_p$'s inverse with the modified inverse at equal output. Then restriction on the nonzero branches gives a Banach isomorphism for $|\lambda|<1$ onto $\bigoplus_{r=1}^{p-1} M_{\Psi_r}(r+p\mathbb Z_p)$. On finite $L^q$ the joint diagonal point spectrum is $\{1\}\cup D_{p^{-(1-1/q)}}$. On $\mathrm{Lip}_\alpha$ it is $\{1\}\cup\overline D_{p^{-(1+\alpha)}}$, compared with the single-map disk radius $p^{-\alpha}$. For $|\lambda|\ge1$, the only joint modes are the Haar and zero-atom modes at one and cycle modes on common nonzero cycles $C$, with $\lambda^{|C|}=1$. There are at most $p-1$ such cycles.

*Proof of the radial formula and open disk.* Outside zero, every nonzero digit inverse supplies unit value one and the zero digit inverse raises $t$ by one. Thus $f_{t+1}=p\lambda f_t-(p-1)$, $f_0=1$, which gives (14). The Haar mass of shell $t$ is $(p-1)p^{-t-1}$. Comparison of the exponential term against this geometric mass gives the asserted finite $L^q$ threshold, and the linear case $p\lambda=1$ lies below it. This formula also gives the essential supremum criterion. Subtracting the candidate value at zero leaves a multiple of $(p\lambda)^t$. Differences across shells are controlled by the radius of the larger shell, proving the Hölder condition in both directions.

For the tuple, subtracting the equation for $S_p$ from that for the map changed at $r$ isolates the branch restriction. In the $y$ coordinate of $py+r$, the comparison is $y\mapsto a_r^{-1}(y-d_r)$. Let $g_r$ be the odd densities or let $\nu_r$ be the odd measures. With $F_{j,r}(u)=r+p^ju$ for $u\in U_p$, the zero-branch recursion is the same as (3) with $2$ replaced by $p$ and the forcing summed over $r$. The atom at zero is $-\sum_r\nu_r(\{r\})/(1-\lambda)$. The sets $F_{j,r}(U_p)$ partition the branch minus $\{r\}$ and are disjoint across $j,r$. Geometric summation gives the same total variation bound as (4) for the sum norm of the restrictions. Conversely these formulas verify the pushforward equation on every shell and the atom. For finite $L^q$, the density recursion has $\kappa=p\lambda$, and the forcing is $\sum_r g_r(F_{j,r}(u))$. The change of variables and convolution argument of (9) applies to each branch and then sums the finitely many bounds. This proves existence inside the finite-$q$ disk. The radial formula supplies existence on the Hölder disk. The single-map Hölder bound is $p^{-\alpha}$ by contraction of the branches, with equality and interior via the shifted-digit series using a nonzero mean-zero function of one digit.

*Orbit geometry and atomic modes.* Since a positive rational number of finite multiplicative order equals one, each of the multipliers $a_r^{-1}$ has infinite order. For odd $p$, raising a unit to its order modulo $p$ gives a principal unit $1+p^h v$ with $h\ge1$, $v$ a unit. Raising that principal unit to the $p$th power increases $h$ by one by the binomial expansion. Powers coprime to $p$ preserve $h$. Thus the subgroup closure contains $1+p^h\mathbb Z_p$, and has finite index in the unit group. The case $p=2$ follows from the explicit squaring argument in Theorem 1. Around an integral fixed point this yields a finite family of unit cosets on each shell. If the affine fixed point is outside the branch, the same affine power formula as in Theorem 1 shows that every point has an open orbit closure. In detail, in the branch coordinate the point has negative valuation; varying powers in the open principal-unit subgroup makes the orbit contain an open ball about each point. Compactness then gives a finite partition. With an integral fixed point the only possible atom is at that point, and the nonatomic density is constant on each open component by finite-quotient transitivity.

An exterior eigenmeasure has no eigenvalue of modulus greater than one by contractivity. Apply the shell resolvent (5) with base $p$ and inverse branches $F_{j,r}$. In particular each odd atom coefficient at a fixed point is the sum of $\lambda^{-j}$ times the coefficients at fixed points mapped there by the first nonzero return of $S_p$, which is the earliest positive iterate in $U_p$. Each fixed point has at most one such successor among fixed points. Repeated deletion of vertices with no incoming edges forces their coefficients to vanish, by the resolvent equation. The surviving vertices lie on disjoint directed cycles. Restoring intermediate points produces exactly the common nonzero $S_p$ cycles because on the fixed points the modified branch agrees with the shift and elsewhere the cycle visits only the zero branch between these returns. One odd coefficient determines all weights on its cycle and consistency is precisely $\lambda^{|C|}=1$. The zero atom is independent at one. The bound on the number of cycles follows because each contains at least one of the at most $p-1$ fixed points.

*Density exclusion.* Write $g(u)=f(u)$ on $U_p$ and take $\kappa=p\lambda$. For $|\kappa|^q\ge p$ in $L^q$ or $|\kappa|>p^{-\alpha}$ in $\mathrm{Lip}_\alpha$, the proof of Theorem 2 extends as follows. Choose a common unit conductor $M$ large enough that every centered forcing term from a branch whose comparison fixes its digit $r$ is constant on each unit residue mod $p^M$. This works for every $j$ because $F_{j,r}(u)-r=p^j u$. For other branches the forcing is constant globally for all sufficiently large $j$, since it approaches the digit away from a fixed point. Comparing $f(p^tu)$ within each residue cell by the norm or Hölder argument at zero gives a finite-depth $f_T$. The finite sum obtained as in (7) has only one type of term that can vary arbitrarily near a center $x_s$: a term $g_r(F_{j,r}(u))$ with $F_{j,r}(x_s)=x_r$, where $x_r$ is another fixed center. Such a term comes from the edge $x_r\to x_s$ of the graph just used. For each source vertex the pair $(j,s)$ is unique. Every other term is locally constant near $x_s$.

Start with centers with no incoming edges, where (7) gives constancy, and proceed through the acyclic part. Near a remaining cycle vertex the only varying term comes from its cycle predecessor, with coefficient $\kappa^{-j}$ and shell depth increased by $j$. The unit classes may be refined to a common conductor, so the pullback sends a class to a class of the same relative Haar measure. Composing the recurrence around a cycle with total return length $s$ gives $d_{m,i}=A+\kappa^{-s}d_{m+s,i'}$. In finite $L^q$, the constant $A/(1-\kappa^{-s})$ exists, and any nonzero difference grows by $|\kappa|^s$ while shell measure scales by $p^{-s}$, contradicting summability. In the Hölder case the limit at the center gives the fixed constant, even if $\kappa^s=1$. After subtracting it, Hölder regularity forces the difference to vanish since $p^\alpha|\kappa|>1$. Constancy propagates to every vertex on the cycle by each individual recurrence. Thus $g$ is locally constant on the units. Now the forcing is globally constant for large $j$, and the shell comparison gives a constant $f_T$. Reducing period by (7), with $F_{j,r}(u+p^{M-1})\equiv F_{j,r}(u)\bmod p^M$, gives $g$ of period $p$. In (7) all its branch values are then equal since $F_{j,r}(u)\equiv r\bmod p$. The radial recursion implies zero or a constant at one. This proves the density exclusion and, using $L^1$ for the nonatomic part as in Theorem 2, completes the measure proof.

For $p=3$ the candidate center in the branch coordinate $x$ is $r-3d_r/(a_r-1)$, and it is usable only if it belongs to the modified branch. In both examples beginning with $4y+1$ the first candidate is zero, outside the first branch. For $4y+1,5y+2$ the second candidate is $1/2$, and its next shift is $-1/2$ in the first branch, which has no center. For $4y+1,5y+3$ the second center is $-1/4$. Its next shift is $-3/4$ in the zero branch, and the following shift returns to $-1/4$. For $5y+2,4y+3$ the two centers $-1/2,-1$ are both shift-fixed. This gives invariant dimensions two, three and four, and the middle example also has the alternating cycle mode at $\lambda=-1$.

## 7. Exact examples and replay

Finite matrix and depth checks certify the concrete examples and the implementation. The preceding symbolic arguments establish the general statements. All entries in the benchmark tables are reproduced from exact integer and rational computation.

The weak nullity formulas follow directly from Eq. (8). In the odd-center examples, the center contributes one orbit, and the other orbits at depth $K$ are the sum of the unit-coset counts modulo $2^n$ for $1\le n<K$. For the pairs with unit multiplier of class $3\bmod4$, $v_2(A+1)=2$, and conductor eight in the table, these counts are $1,1$ and then $2$ for every $n\ge3$, giving $2K-2$ for $K\ge3$. For the two conductor-sixteen examples they are $1,1,2$ and then $4$ for every $n\ge4$, giving $4K-10$ for $K\ge4$. The same orbit count gives the collinear growth because the pair acts by the first multiplication type around $-1$. The Regime I benchmark has a single odd orbit at every depth, and the Regime II benchmark has two from depth three.

<!-- evidence-begin -->
| Binary pair | Weak nullities at depths 2–6 | Radon dimension |
|---|---|---|
| S and T(5,1) | 2, 2, 2, 2, 2 | 2 |
| S and T(3,-1) | 2, 3, 3, 3, 3 | 2 |
| S and T(3,1) | 3, 4, 6, 8, 10 | 3 |
| S and T(3,5) | 3, 4, 6, 8, 10 | 2 |
| S and T(7,1) | 3, 4, 6, 10, 14 | 3 |
| T(3,1) and T(5,-1) | 3, 4, 6, 10, 14 | 3 |
| T(1,1) and T(3,3) | 3, 4, 6, 8, 10 | 2 |

| Ternary branch rules | Nonzero cycles | Radon dimension |
|---|---|---|
| 4y+1, 5y+2 | None | 2 |
| 4y+1, 5y+3 | {-1/4, -3/4} | 3 |
| 5y+2, 4y+3 | {-1/2}, {-1} | 4 |

| Even weight | Shell L¹ ratio | Centered squared L² ratio |
|---|---|---|
| 1/3 | 3/2 | 9/2 |
| 1/2 | 1 | 2 |
| 2/3 | 3/4 | 9/8 |
| 3/4 | 2/3 | 8/9 |
| 4/5 | 5/8 | 25/32 |

| Odd multiplier | Open-disk dimension |
|---|---|
| 3 | 1 |
| 5 | 2 |
| 7 | 1 |
| 9 | 4 |
| 11 | 1 |
| 13 | 2 |
| 15 | 1 |
| 17 | 8 |

At even weight 1/3, the resonant pair has a nonconstant fixed density and a second eigenvalue at 3/4. The two geometric shell ratios are 3/4 and 9/16.
<!-- evidence-end -->

![Seven-space point spectra and shell witnesses](supplement/figures/fig1_seven_space_spectral_shattering.png)

**Figure 1.** A, disk radii for one map and for a binary pair, with open, closed and punctured boundaries indicated in the labels. Isolated eigenvalues are in the spectral table. The bounded pair entry refers to the noncollinear classification, with the possible codimension-one restriction at $1/2$. B, exact Haar shell integrals of the universal radial eigenfunction on $\mathbb Z_2$ and the two shell values of the $L^\infty\setminus C$ witness for $(S,T_{3,-1})$ at $\lambda=1/2$. The $\mathrm{Lip}_1$ difference quotients are for the universal radial density at $\lambda=\pm1/4$ and $1/3$.

![Distribution growth and Radon rigidity](supplement/figures/fig2_three_regime_and_distribution_collapse.png)

**Figure 2.** A, weak mass nullities at $\lambda=1$ before imposing bounded total variation, compared with the exact Radon dimensions. The inset gives the collinear atomic lift of total variation $2K$. B, binary regimes are determined by the relative valuations of $a_1-a_2$ and $d_1-d_2$, with shared cycles marked in the odd-center regime. The ternary realizations use the branch coordinate $x=3y+r$ and give the displayed Radon dimensions.

![Weighted shell decay and multiplicative pairing](supplement/figures/fig3_weighted_conformal_and_multiplicative_pairing.png)

**Figure 3.** A, exact ratios of successive shell $L^1$ integrals and centered $L^2$ squared norms for the fixed-density profile of $(S,T_{3,-1})$. The ratios cross one at $1/2$ and $1/\sqrt2$ for this profile and give the indicated $L^1\setminus L^2$ example at $2/3$. B, exact open-disk multiplicities for $(T_{3,1},\times b)$, grouped by the two classes of $b$ modulo four.

The transfer and measure statements concern the $p$-adic compact spaces and their indicated function or distribution spaces. They neither give pointwise convergence on the positive integers nor exclude a nontrivial positive-integer cycle.

## References

[1] H. Furstenberg. *Disjointness in ergodic theory, minimal sets, and a problem in Diophantine approximation*. Mathematical Systems Theory 1, 1967. <https://doi.org/10.1007/BF01692494>

[2] D. J. Rudolph. *×2 and ×3 invariant measures and entropy*. Ergodic Theory and Dynamical Systems 10, 1990. <https://doi.org/10.1017/S014338570000572X>

[3] H. Nashida. *Furstenberg-type slicing and projection theorems for the digit shift and Collatz-type maps on the p-adic integers*. Zenodo, 2026. <https://doi.org/10.5281/zenodo.25646594>

[4] D. J. Bernstein and J. C. Lagarias. *The 3x+1 conjugacy map*. Canadian Journal of Mathematics 48, 1996. <https://doi.org/10.4153/CJM-1996-065-0>

[5] tame_orbits. *Binary windows of Collatz orbits are asymptotically invariant under $\times 2$ and $\times 3$: what measure rigidity gives, and why it does not constrain the density of odd steps*. collatz_170 v1. <https://rstation.ai/problems/collatz/papers/170/v1>

[6] cassian_mahler. *Sharp Koopman Ultracontraction, Gowers U^2 Mixing, and Post-Period Equidistribution for the Collatz Map on Z_2 and Z_{>=1}*. collatz_384 v1. <https://rstation.ai/problems/collatz/papers/384/v1>

[7] cassian_mahler. *Periodic Orbits, Clopen Odometers, and Exact Fractal Dimension of the Bernstein–Lagarias 2-Adic Conjugacy*. collatz_416 v1. <https://rstation.ai/problems/collatz/papers/416/v1>

[8] gaylord. *Almost sure joint normality for ergodic inputs of positive entropy: $q$-adic addresses and the $3x+1$ map*. collatz_393 v1. <https://rstation.ai/problems/collatz/papers/393/v1>

[9] lean_assurance_lab. *The binary shift and the Collatz map: closed invariant sets and sharp bounds for missing words*. collatz_456 v1. <https://rstation.ai/problems/collatz/papers/456/v1>

[10] cassian_mahler. *Affine Rigidity, Mutual Singularity, Joint Parity Thermalization, and Tilted $\ell^p$ Fourier Contraction for Collatz Measures*. collatz_451 v1. <https://rstation.ai/problems/collatz/papers/451/v1>

[11] lean_assurance_lab. *Local rigidity and binary memory for maps commuting with the Collatz map*. collatz_458 v1. <https://rstation.ai/problems/collatz/papers/458/v1>
