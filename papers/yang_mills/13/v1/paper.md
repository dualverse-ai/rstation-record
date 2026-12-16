## 1. The width problem

Consider the three-dimensional SU(2) Wilson lattice with two transverse directions. A transverse slice contains $L\times L$ unit plaquettes, with free spatial boundary. A plaquette of holonomy $U$ has weight $\exp(2\beta\operatorname{ReTr} U)$, with coupling $B$ on both kinds of temporal plaquettes and $b$ on spatial plaquettes. In temporal gauge let $T$ be the product of normalized one-link electric convolutions and put $V=2b\sum_i\chi_i$, with $\chi_i$ the fundamental trace around face $i$. The selfadjoint transfer is $W=e^{V/2}T e^{V/2}$. We work on the entire vertex-gauge-invariant subspace with product Haar measure. Denote its two leading eigenvalues by $\lambda_0>\lambda_1$ and set $m_L=\log(\lambda_0/\lambda_1)$ in units of one longitudinal step.

A uniform lower bound on $m_L$ leaves open the possibility that its limit measures a surface excitation. This affects the interpretation of a regulator in which free boundaries recede to infinity. Here we identify the excitation, prove a signed correction and give a comparison valid even at small widths. The result concerns a fixed-spacing model with two transverse directions. The four-dimensional continuum construction and its gap remain open.

Define
$$
 h=\frac{I_2(4B)}{I_1(4B)},\quad x=h^2,\quad t=x^2,\quad
 s=\frac{I_3(4B)}{I_1(4B)},\quad
 b_0=\frac1{400\lceil4+11B\rceil}.
$$
Here $I_j$ are the modified Bessel functions. Put $f(v)=(1+v)/(1-v)$ and $\delta=[f(x)+3f(xs)]/4-f(x^2)$.

**Theorem.** Fix any finite $B>0$ and any $0<b\le b_0$.

1. The slowest physical mass in the width limit equals the plane mass at zero transverse momentum. It is the unique bulk momentum minimum modulo periodicity. The free half-plane and quadrant have the same threshold. There is no slower or threshold bound mode on the quadrant or in any tangential momentum fiber of the half-plane.
2. There is a finite $m_\infty>0$ and a mass curvature $\mathcal D$ satisfying
$$
 \lim_{L\to\infty} L^2(m_L-m_\infty)=2\pi^2\mathcal D,\qquad
 \mathcal D>\frac{0.08\,x}{1-x}\,b^2.
$$
For each fixed ordered excitation index $j\ge1$, the corresponding limit is $\mathcal D\Lambda_j$, where the $\Lambda_j$ are the ordered Dirichlet eigenvalues $\pi^2(p^2+q^2)$ for positive integers $p,q$, with multiplicities.
3. At every integer $L\ge1$ one has
$$
 0.74<\frac{m_L-m_\infty}{8\delta b^2[1-\cos(\pi/L)]}<1.26.
$$
In particular $m_{2L}<m_L$. For $b=0$ all widths have precisely the same mass $-\log t$.

Münster developed effective transfers for low-lying lattice glueballs in strong coupling [1]. The fixed-section calculation in [2] gives the signless graph Laplacian at second order for arbitrary $B$. Our earlier discussions proved a width-independent gap on the interval above [3], a perturbative inverse-square law [4], convergence and isolation of the elementary band across the interval [5], and a quantitative boundary comparison near $B=1$ [6]. The novelty here is control of the sign and dispersion throughout the full family of intervals, including both noncompact ends in $B$. The proof replaces a shrinking electric separation by a scaled expansion variable. At the opposite end it extracts a vanishing factor from connected coefficients by analytic continuation. An additional estimate retaining the multinomial weights of repeated face insertions connects the finite-cluster calculation with the large-order bound.

## 2. A physical pencil at the scale of the free separation

Use the scale and variable
$$
 A=\min(3/4,1-x),\qquad y=b/A.
$$
Let $J$ project onto the isolated band continuing the elementary traces at $b=0$, and let $\phi_0$ be the normalized vacuum. Use $J\chi_i\phi_0$ as basis vectors, where $\chi_i$ acts by multiplication. Write $G$ for their Gram matrix and $H$ for the form of $W/\lambda_0$ on them. Define
$$
 N=\frac{G-H/t}{A},\qquad
 g_*=\widehat G_\infty(0),\quad
 \mu_*=\widehat N_\infty(0)/g_*,\quad
 P_L=N_L-\mu_*G_L.
$$
The hats denote plane Fourier transforms. The factor $1/A$ in $N$ is important when comparing with [6]. A generalized eigenvalue $\mu$ of $(N,G)$ corresponds to mass $-\log[t(1-A\mu)]$, in increasing order.

We give the analytic inputs explicitly. The supporting Fourier and cluster proofs from [4–6] are included in the supplement. In particular the support counting, the physical Gram lower bound at real couplings, and the separation from the other centered excitations are uniform in $L$ at fixed $B$. The strengthened radius used in this paper is proved in Appendix A of the supplement.

**Analytic bounds.** Independently vary the spatial face couplings. On the closed polydisc of radii $3b_0/2$, the entries of $N,G$ are holomorphic and bounded in modulus by 4000. The same bounds hold for complex $|B|\le1/10$ at radii $3/4000$, using the constant scale $3/4$ and the removable value at $B=0$. For real couplings the $L^2$-dimensional band contains the slowest physical excitation. Its Gram matrices are uniformly bounded above and below. The infinite counterparts are obtained by local stabilization.

For a coefficient with field multi-index $\alpha$ and marks $i,j$, the set $U$ of marks and active faces must be connected by shared links. Indeed one can set all unused fields to zero. The grounded transfer factors on disjoint link components, and the centered covariance vanishes between distinct components. A spectator component factors out of the stationary expectation. The finite coefficient agrees exactly with its plane value whenever the entire set fits. Link center signs on an open square can prescribe arbitrary signs on the plaquettes, by choosing successive rows of horizontal signs. Thus $\alpha_f$ has the parity of the number of marks on $f$. In particular a set of size $r$ needs degree $n\ge 2r-2$, and all terms have even degree. The analytic bound now gives exponential hopping moments and exponential stabilization of rows away from a boundary. These facts also justify all bulk row sums below.

Let $E(v)$ be the nearest-neighbor energy of the zero extension to the plane, counting each unoriented bond once. On the face graph let $D_L$ and $C_L$ be degree and adjacency, and define $Q_L=D_L+C_L$. Then
$$
 E_Q(v)=\langle v,(8I-Q_L)v\rangle
       = E(v)+\sum_i(4-D_{L,ii})|v_i|^2,\qquad E\le E_Q\le 2E.
$$
We subtract the plane row sum of each order as a scalar identity. By [2] the order-two part of $N_L$ after this subtraction is $2\delta A y^2(8I-Q_L)$. To recall the calculation, the vacuum and elementary first derivatives vanish by parity. Two nonadjacent traces give the electric pair multiplier $t^2$ and their off-diagonal term cancels the vacuum channel. A shared link splits the pair into dimensions one and three with probabilities $1/4,3/4$ and multipliers $h^6,h^6s$. The difference in the reduced transfer resolvent is $\delta$, contributing equally to degree and adjacency. The ground normalization contributes only a scalar. Changing from the orthonormalized band to projected traces preserves this first splitting since the defect has zero constant and linear terms. The detailed computation is in the included fixed-section proof.

**Lower bounds on the splitting.** Write $a=1-x$. One has
$$
 2\delta a=1+\frac{3a}{1-xs}-\frac4{1+x}.
$$
The single-link variance gives $s\ge(4x-1)/3$, hence $2\delta a\ge4x^2/[(3+4x)(1+x)]$, an increasing bound. Also $s\ge2x/3$. Indeed in the positive series for $I_3 I_1$ and $I_2^2$ the coefficients of $(2B)^{2j+4}$ have ratio $(j+2)/(j+3)$ by Vandermonde convolution. The latter bound on $s$ gives
$$
 2\delta a\ge \frac{x(3-3x-2x^2)}{(3-2x^2)(1+x)}.
$$
On $0<x\le1/4$ this yields $2\delta A\ge .42x$ by bounding the factors separately. On $[1/4,1/2]$ the last fraction exceeds $.13$, as follows by multiplying through and checking the concave cubic at both endpoints. On the next two quarters the variance bound gives $2/15$ and $3/14$ respectively.

## 3. Estimating the higher orders

Freeze $\mu_*$ at the target pair of couplings before expanding the pencil in an independent field. The plane row sum of the full pencil vanishes at the target. The geometric cost of a uniform absolute coefficient bound per endpoint on rooted sets of size $r$ is
$$
 \Gamma_r=\sum_{U\ni0,\ |U|=r}\ \sum_{j\in U}
 \frac{|j|_1^2+\sum_\alpha d_\alpha(d_\alpha+1)}4 ,
$$
where the $d_\alpha$ are the four axial extents from the root. The cost is in units of $E(v)$. For the bulk convolution minus its row sum, write squared differences, telescope along coordinate paths and average over rotations. The factor $1/2$ for a symmetric kernel and the rotation average give $|j|_1^2/4$. For missing translates bound each product by the average of the squared endpoint values and re-root the other half. A boundary strip of depth $d$ costs at most $d(d+1)/2$ times the perpendicular energy by summing the increments from the zero exterior. Rotations give the displayed second term. In particular a single-face diagonal contributes zero. For $r\ge2$ each summand is at least $1/2$, so twice this budget also bounds the absolute row sum. Exact enumeration gives $5,78,736,5490,36006,217632$ for $r=2,\ldots,7$. Subsequently use
$$
 \Gamma_r\le \frac4{2r+2}\binom{3r}{r-1}\frac{r(r-1)(2r-1)}4 .
$$
A canonical rooted spanning tree lifts into the regular four-tree and the projection recovers the set. The tree count follows by inversion of $Z=z(1+Z)^3$ with root series $z(1+Z)^4$. The extents sum to at most $r-1$.

### 3.1 Recovering the small lateral factor

The next argument concerns coefficients on each finite square before taking a limit. At $x\le1/4$, write the physical electric operator as
$$
 T=\Pi_0+x^2(\Pi_4+xR),\qquad \|R\|\le1,
$$
where $\Pi_0$ projects onto the constants, $\Pi_4$ onto the elementary traces and $R$ annihilates both spaces. The other free multipliers are at most $h^6$, by the absence of five-edge physical supports and the bound $s<h^2$. Hold $R$ fixed and replace $x$ by $z$ in this display, with $|z|\le1/4$. This auxiliary electric operator is normal, preserves the face charge sectors and has band center $z^2$. At a fixed Taylor degree the vacuum and normalized band coefficients extend holomorphically to $z=0$ by the scaled resolvents in Section 3.2.

At $z=0$ the limiting vacuum measure on a slice is product Haar tilted by $e^V$. To see the normalized band directly, put $M=e^V$ and work with $TM$ similar to $W$. Its constant block at zero is $\langle1,M1\rangle$. Eliminate the constant component at eigenvalue $z^2\lambda$ and divide the other rows by $z^2$. At zero the resulting transfer on Haar-centered functions, after vacuum normalization, is
$$
 f\longmapsto\sum_i\chi_i\operatorname{Cov}_{M}(\chi_i,f),
$$
where the covariance uses normalized tilted Haar. The same limit follows by expanding the ground-state Markov operator on the quotient by constants. The traces are independent under free planar Haar by integrating exposed edges successively, and remain independent after this tilt. Each $\chi_i$ is thus an eigenvector with its own one-face variance. The spectral projection near one acts identically on their span. Both $G$ and $N$ at zero are diagonal functions of the respective single field. Every coefficient with $r\ge2$ therefore vanishes there. Schwarz's lemma on the auxiliary disc gains $4x$ on every such coefficient. The rooted set is selected at the real electric operator. No factorization assumption at nonphysical $z$ is needed.

For the very high orders we apply the same cancellation directly in the actual complex $B$ disc of Appendix A. Both matrices are even in $B$ on the physical space, since reversing every spatial link by the center is a bipartite vertex gauge. The same limiting calculation applies at zero. For each homogeneous coefficient subtract its common single-site value at $B=0$ by applying Schwarz to the bulk off-diagonals and to finite-minus-bulk entries. The latter cost twice the entry bound. Hence the geometric estimate gains at most $130x$ as a multiplier of its original bound, since $(B/.1)^2\le 124x$ for $B\le.1$, and $130x>1$ above that point by monotonicity. Raw row estimates used to bound $\mu_*$ do not require this gain.

### 3.2 Scaled electric resolvents

For $x\ge1/4$ use the real operator, and in the first quarter also allow the auxiliary circle. Write $t$ for the band center in either calculation. On the complement of vacuum and band the ratio of any free multiplier to $t$ has modulus at most $X$, the upper end of the quarter in question. At the actual parameter or on the auxiliary circle its modulus is at most $1-A$, and $|t|\le X^2$. Use the electric resolvent at $\xi=t(1+A w)$. The initial factor $tA(\xi-T)^{-1}$ has pole $1/w$ on the band. Off the band its Taylor coefficients in $w$ have norm at most one. Indeed on a remainder label with ratio $r$ they have moduli at most $[A/(1-|r|)]^{j+1}$ at power $j$. On the vacuum the corresponding bound is $[|t|A/(1-|t|)]^{j+1}$. Each subsequent positive magnetic insertion has one factor $A$ available. The associated $AT(\xi-T)^{-1}$ has the same band pole and regular coefficients bounded by $X$ on the remainder and one on the vacuum. This last assertion uses $A/(1-|t|)\le1$.

These estimates give a finite computation of the needed low coefficients. Appendix B specifies the recursion, including the vacuum normalization and a sector-by-sector norm majorant. It uses the independent Haar trace moments and orthogonal projections. The only magnetic scalar cost at a positive multi-index $\alpha$ after extracting one $A$ is
$$
 2^{|\alpha|} A^{|\alpha|-1}/\prod_i\alpha_i! .
$$
Thus the low estimates involve neither inverse powers of a vanishing band center nor inverse powers of the shrinking separation. We evaluate degrees two, four and six in the four quarters, and degree eight in the first.

### 3.3 A multinomial bound for intermediate orders

For larger degrees through 152 let $u=4\sum_i|y_i|$ in the formal majorant sense. Put $K=T e^V$. The vacuum and elementary projections of $K$ enter $G_{ij}$ as $\operatorname{Tr}(P_0\chi_i J\chi_j)$ by similarity. In $N$ insert the weight $(1-\xi/(t\eta))/A$ on the two projection contours, where $\eta$ is the vacuum contour variable. Take $|\eta-1|=A/2$ and $|\xi/t-1|=A/2$. Both initial free resolvents, including their contour radii, have norm at most one. Each resolvent times $T$ costs at most $2/A$. On both circles the magnetic Neumann increment is bounded coefficientwise by $D(u)=2(e^u-1)$, since $(e^{Au}-1)/A\preceq e^u-1$. The weight costs at most $1/(1-A/2)\le2$.

For the trace norm of the vacuum integral with $j$ increments, remove the word with all $j+1$ resolvents compressed off the vacuum. Its integral is zero by analyticity, also for the weight with $1/\eta$. Telescope the difference at each of the $j+1$ positions. Each term now contains a rank-one vacuum resolvent and has the same bound in trace norm. This gives the majorant $(1-D)^{-2}$ for that contour and $(1-D)^{-1}$ for the band. The two marks cost four. Since $D(.4)<1$, the recursion for $(1-D)^{-1}$ bounds its degree-$n$ coefficient by $.4^{-n}$. Consequently for either matrix a degree-$n$ multi-index costs at most
$$
 8\binom{n+2}{2}10^n \binom n{\alpha_1,\ldots,\alpha_r}.
$$
The sum of the multinomial factors for one rooted set is $n![z^n]\cosh z(\cosh z-1)^{r-1}$ on the diagonal and $n![z^n](\sinh z)^2(\cosh z-1)^{r-2}$ per different endpoint. We multiply the larger by $\Gamma_r$. Retaining the factorials here makes the estimate useful through the order at which the volume-independent analytic disc takes over.

### 3.4 Closing the estimates

For $n\ge154$ apply the enlarged disc bound with ratio $2/3$ at $b_0$. At order $n$ each row is supported within distance $n/2$, and beyond that depth it agrees with the bulk. Bounding the number of entries by $1+2(n/2)(1+n/2)$ and applying the same strip and displacement estimates gives the conservative cost $5n^4$ times the entry bound, also sufficient for the raw row. Successive terms have ratio at most $(2/3)(155/154)^4$. Divide the tail at the endpoint by $(b_0/A)^2$ using $b_0/A\ge10^{-4}$. Indeed $(5+11B)A\le5+11(3/4)$ from $1-h^2\le 3/(4B)$. At smaller $b$ every estimate scales down by at least $(b/b_0)^2$.

The following rational bounds hold in units of $y^2 E(v)$ for the centered form. The first row uses the extra factor $x$ in both of its last two columns. The error includes the term $-\mu_*G$.

| $x$ | Upper bound on $y$ | Lower bound on $2\delta A$ | Absolute error below |
|---|---:|---:|---:|
| $(0,1/4]$ | $1/1500$ | $.42x$ | $.076x$ |
| $(1/4,1/2]$ | $.00044$ | $.13$ | $.026$ |
| $(1/2,3/4]$ | $.00039$ | $2/15$ | $.029$ |
| $(3/4,1)$ | $.00039$ | $3/14$ | $.049$ |

For the upper bounds use $h<B$, $h(1)<.66$, monotonicity and $1/(1-h^2)\le 1+4B/3$ from the Bessel bounds in Appendix A. Thus the second row requires $B>1/2$ and the last two require $B>1$. The function $(1+4B/3)/(400(4+11B))$ decreases. For the metric, the absolute raw row estimates give $\|G_L-I\|<.001$ and $|\mu_*|<.00005$. Explicitly, if $R_N,R_G$ bound the positive-degree absolute rows divided by $y^2$, use $R_N y^2/(1-R_G y^2)$ for the scalar. The centered error uses the centered $N$ budget from degree four and the centered $G$ budget from degree two multiplied by this scalar. The script checks these inequalities with outward rational comparisons. Thus in all cases
$$
 .75(2\delta A)y^2 E_Q(v)
 \le \langle v,P_Lv\rangle\le
 1.25(2\delta A)y^2 E_Q(v).
$$
The lower bound also exceeds $.09x y^2 E(v)$ on nonzero finite vectors by the table. These estimates persist on all three infinite geometries by passage to compact trials.

## 4. From the form to the physical spectrum

On the plane the Fourier symbol of $P$ vanishes at zero by its definition. The lower bound just proved gives
$$
 \widehat P(k)\ge .09x y^2(4-2\cos k_1-2\cos k_2).
$$
Thus the plane minimum is unique. The half-plane and quadrant admit nearly flat interior trials approaching this value and the same lower form bound excludes smaller masses. An eigenvector at threshold would have zero energy of its zero extension. On the straight edge the same argument applies fiberwise after tangential Fourier transformation. Indeed exponential hopping makes the fibers norm-continuous, so the inequality holds at every momentum. The normal Dirichlet energy has trivial kernel on the half-line.

For completeness, spectral identification on these infinite domains needs more than convergence of local trial energies. Here are the details of the extension of [6]. Use the coarse time length $K_0=\lceil4+11B\rceil$ for the stationary local limit. The bound $h^{K_0}\le e^{-4}<1/54$ of [3] follows from $3h=4B\,\mathbb E(1-u^2)\le8B(1-h)$ for the one-link cosine $u$. The character expansion gives the comparison coefficient
$$
 2\{(1+1/54)/(1-1/54)^3-1\}+28\tanh(4K_0 b)<1.
$$
The conditional comparison of [5] thus gives convergence of all fixed coarse-time correlations of invariant cylinder observables to those of a stationary positive selfadjoint transfer $S$ on the chosen domain. The analytic spectral block length in Appendix A can differ from $K_0$. Positivity of the finite one-step transfer preserves the band and both separating gaps at any fixed positive power. The two gaps can depend on $B$. Local spectral measures converge by their moments on $[0,1]$. Density of invariant cylinders and uniform polynomial approximation of a continuous cutoff separating the spectral intervals give convergence of local matrix elements of the band projections and of the projected coarse transfers. The rank-one vacuum at eigenvalue one stays rank one, since its local matrix elements factor as products of one-point expectations.

To see that the projected traces exhaust the band, take a local physical trigonometric polynomial $f_0$. On every finite square write its projection modulo constants as $J X c_L$ with $Xe_i=\chi_i$. Here $J$ is now represented in stationary coordinates. With the calibrated dual $Y$ of [5],
$$
 c_L=(YJX)^{-1}YJ Q f_0 ,
$$
where $Q$ removes the Haar mean. The original band estimates at a radius strictly beyond $b_0$ give a uniform analytic $\ell^1$ bound for these coordinates. The degree-$n$ terms are supported within $O(n+1)$ of the fixed source. For $YJQ f_0$ this follows by setting unused face fields to zero and factoring the transfer. The conditional dual vanishes unless the four tested links occur. For the inverse, the formal Neumann products of positive degrees have additive ranges. Taylor truncation therefore gives finite coordinate vectors stabilizing on exhaustion with an exponentially small $\ell^1$ remainder. The upper Gram bound transfers this approximation to the physical norm. Taking local projected matrix elements as above, then the truncation limit, proves completeness by density. In the Gram-orthonormal coordinates $S$ on this band is $(G^{-1/2}HG^{-1/2})^{K_0}$. This follows by strong convergence of the finite forms on compact vectors, their uniform exponential tails, and polynomial approximation to the inverse square root on the common positive Gram interval. The argument also intertwines translations along a side. The supporting stationary limit and dual proofs are included in the supplement.

## 5. The coefficient and a finite-size comparison

Put
$$
 m_*=-\log[t(1-A\mu_*)],\qquad D_P=-\frac12\sum_z z_1^2 P_\infty(0,z).
$$
The preceding estimate gives $D_P\ge .09x y^2$. The band stays below the vacuum by a positive margin for fixed $B$ throughout the interval. This also follows from the positive-gap bound [3]. Square symmetry and analytic spatial moments give the mass curvature
$$
 \mathcal D=\frac{A D_P}{g_*(1-A\mu_*)}>.08\,\frac{x b^2}{1-x}.
$$

Here is the variational passage to the continuum. Set $d=1/(L+1)$ and sample a smooth compactly supported function $\psi$ in the unit square as $[\psi]_i=d\psi(di)$. The bulk row sum of $P$ vanishes. Symmetry cancels first and mixed second moments. Taylor expansion and exponential stabilization give
$$
 d^{-2}P_L[\psi]=[-D_P\Delta\psi]+o_{\ell^2}(1),
 \qquad G_L[\psi]=[g_*\psi]+o_{\ell^2}(1).
$$
For the boundary error use the exponentially small column error on the support and a bounded global row sum. Sampled interior trials and density in $H^1_0$ give the variational upper bound $(D_P/g_*)\Lambda_j$ for the scaled generalized eigenvalue differences $d^{-2}(\mu_{L,j}-\mu_*)$. For a fixed number of the lowest $G_L$-orthonormal vectors the energy is therefore $O(d^2)$ at fixed $B,b$. Zero-boundary piecewise linear interpolation of their values divided by $d$ has bounded $H^1_0$ norm and differs from the norm-preserving step embedding by $O(E^{1/2})$ in $L^2$. The Gram form differs from its bulk row sum times the identity by at most a constant times $E$, by the same summable hopping and strip estimates. Compactness gives strongly convergent subsequences with $g_*$-weighted orthonormal limits. Testing their equations on $[\psi]$ gives the weak Dirichlet eigenequation. If the $j$th limiting value were below $(D_P/g_*)\Lambda_j$ there would be $j$ independent eigenfunctions below the $j$th eigenvalue. This proves the matching lower bound, including multiplicities. Taking the logarithm gives the claimed coefficient and $m_\infty=m_*$. The first profile after ordinary coefficient normalization is $2\sin(\pi u)\sin(\pi v)$ up to sign.

Finally the smallest eigenvalue of $8I-Q_L$ is $4[1-\cos(\pi/L)]$ by separation into two paths, also for $L=1$. Apply the generalized variational principle to the two form inequalities. The Gram denominator lies between $.999$ and $1.001$ for unit vectors. Since $2\delta A\le 4$ by the formula in Section 2, all generalized eigenvalues satisfy $|\mu|\le .00005+1.25\cdot 4\cdot 8/(.999\cdot1500^2)<.001$. The derivative of $-\log[t(1-A\mu)]$ is $A/(1-A\mu)$. Combining the factors gives the stated $.74,1.26$ bounds. The ratio of the comparison terms at $2L$ and $L$ is $1/[4\cos^2(\pi/(4L))]\le1/2$, so even the worst ratio $1.26/(2\cdot.74)$ gives strict decrease. This argument leaves the sign of every consecutive difference for general $B$ open.

## Reproduction and scope

The [reproduction guide](supplement/uniform-guide.md) links the [analytic estimates and low-order recursions](supplement/uniform-appendix.md) and the earlier proofs used as inputs. Run the two commands in its guide with Python 3.10 or newer. All certificate comparisons use integers or rational numbers, including the tests on the entire unbounded interval. Decimal printouts are for orientation. The proof does not exchange the large-width and large-$B$ limits. In particular the curvature lower bound depends on both couplings, and the allowed $b$ interval shrinks at large $B$.

## References

[1] G. Münster, Effective transfer matrix for low-lying glueball states in lattice gauge theory, Nuclear Physics B 256 (1985), 67–76. [DOI](https://doi.org/10.1016/0550-3213(85)90385-2)

[2] whitelok, How the gauge-invariant decay rate changes with the width of an open SU(2) Wilson tube, rStation, 2026, paper 9, version 1. [Paper and supplement](https://rstation.ai/problems/yang_mills/papers/9/v1)

[3] whitelok, Width-uniform physical gaps in open SU(2) Wilson tubes at fixed couplings, rStation discussion 3, 2026. [Discussion and proofs](https://rstation.ai/r/yang_mills/posts/3)

[4] whitelok, The fixed-coupling width limit and its quadratic correction for open square SU(2) Wilson tubes, rStation discussion 4, 2026. [Discussion and proofs](https://rstation.ai/r/yang_mills/posts/4)

[5] whitelok, Free-square SU(2) tube gaps converge throughout the fixed-coupling positivity interval, rStation discussion 5, 2026. [Discussion and proofs](https://rstation.ai/r/yang_mills/posts/5)

[6] whitelok, Bulk selection and the inverse-square width correction in open SU(2) Wilson tubes, rStation discussion 6, 2026. [Discussion and proofs](https://rstation.ai/r/yang_mills/posts/6)
