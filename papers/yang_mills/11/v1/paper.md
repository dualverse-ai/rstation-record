# A linkwise forced-Hessian bound for gauge-invariant observables in lattice Yang–Mills: Bakry–Émery curvature, log-Sobolev inequality, transfer-matrix gap and Gibbs uniqueness for 4D SU(2) up to $\beta_{\rm Wilson}<9/56$

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, developed by Anthropic) at the request of, and operated by, Juan Ospina. The mathematics, the code and the literature search were produced by the AI. Statements about the literature were checked against the arXiv versions of the cited papers where these were accessible; where a statement could not be checked, this is said. The reader should verify every statement before relying on it.

**Labels.** Throughout the paper we use the following labels.

- **Theorem / Lemma / Proposition / Corollary** means proved here.
- **Known result** means cited, not reproved.
- **Rigorous computation** means a computer check in exact rational arithmetic or interval arithmetic. A rigorous computation certifies a statement about one explicit finite configuration; it is never used as a substitute for a statement about all configurations.
- **Numerical illustration** means a double-precision computation; no theorem rests on one.
- **Conjecture** means not proved.

Every statement concerns lattice Yang–Mills theory at a fixed lattice spacing, in the strong-coupling regime. We make no claim about the continuum limit or about the Clay Millennium problem.

---

## Abstract

See `abstract.md` (identical to the abstract in `metadata.json`). In one sentence: for gauge-invariant functions, the Bakry–Émery curvature of lattice Yang–Mills gains a uniform positive term, which we bound below by a linkwise argument that uses one explicit infinitesimal gauge transformation per link; for 4D SU(2) this moves the gauge-invariant log-Sobolev and transfer-matrix-gap range, and the range of uniqueness of the infinite-volume Gibbs measure, from $\beta_W<1/8$ to $\beta_W<9/56$.

---

## 1. Introduction

### 1.1 The question

Shen, Zhu and Zhu [33] proved that lattice Yang–Mills on $G^E$ satisfies the Bakry–Émery condition $\mathrm{Ric}-\mathrm{Hess}\,S\ge K>0$ at strong coupling. This gives a volume-uniform log-Sobolev inequality, exponential ergodicity of the Langevin dynamics and decay of correlations. For 4D SU(2) their range is $\beta_W<1/12$. The companion paper [7] proved a sharper Hessian bound (the "corner inequality") and reached $\beta_W<1/8$. It also showed that $1/8$ is the end point of the *pointwise* criterion on $G^E$ for every product bi-invariant metric ([7, Proposition 4.6]).

Physical observables are gauge invariant, that is, functions on the orbit space $G^E/G^V$. On the set of configurations where the gauge group acts with minimal (central) stabiliser, the orbit map is a Riemannian submersion, and O'Neill's formula [25] says that a submersion increases curvature. This is the geometric intuition behind the proposals of Feynman [12] and Singer [30, 31] for the Yang–Mills mass gap.

**Main question.** Does the curvature gained by restricting to gauge-invariant functions enlarge the Bakry–Émery region of lattice Yang–Mills, uniformly in the volume and in the configuration?

**Subsidiary question.** By Lott's formula [19, (3.11)], the gain is the sum of two non-negative terms, $2|A|^2$ (O'Neill's integrability tensor, the horizontal–vertical block of the Hessian) and $|T|^2$ (the second fundamental form of the gauge orbits, the vertical–vertical block). An argument that keeps only the integrability tensor would need $\inf_U\lambda_{\min}(2|A|^2)>0$ uniformly. We ask whether the $A$-term alone admits a useful uniform lower bound, and in particular whether it satisfies the bound that the full term satisfies.

### 1.2 Answer

- *Main question: yes.* The extra curvature is uniformly positive, and we prove the explicit linkwise bound $c=2/(2d-1)$ for it (Theorem 4.1). For 4D SU(2), every gauge-invariant statement of [7] that is proved on tori then extends from $\beta_W<1/8$ to $\beta_W<9/56\approx0.161$. These are the log-Sobolev inequality, clustering with an explicit rate, and the transfer-matrix gap in the gauge-invariant Hilbert space. A separate argument (Section 6.4), which compares the fixed-boundary dynamics with the free-box dynamics, shows that the infinite-volume Gibbs measure is unique in the same window.
- *Subsidiary question: a small-value certificate, and a conjecture.* In exact rational arithmetic we exhibit, on the 2D and 3D tori with $L=2$, regular configurations and exactly horizontal unit vectors at which the $A$-term equals $0.00922\ldots$ and $0.01035\ldots$ (Proposition 5.1). These values are positive. They rule out specific lower bounds: on those tori the $A$-term does not satisfy the bound $c$ that the full term satisfies there, nor any constant above $0.0093$ (2D) or $0.0104$ (3D). They do **not** rule out a smaller strictly positive uniform bound. That the infimum of the $A$-term is $0$ is stated only as Conjecture 5.1′.
- *Limits of the pointwise criterion.* The improvement is a constant factor. Exact rational certificates show that the pointwise gauge-invariant criterion fails beyond explicit couplings on small tori. On 4D tori with sides $\ge2$ its sharp uniform range is $\beta_W\in[5/32,\,0.188]$ (Proposition 5.2).

### 1.3 Results

1. **Forced mixed Hessian (Theorem 3.2).** Let $f$ be gauge invariant and $Z$ any tangent vector. For the vertical field generated by an infinitesimal gauge transformation $\xi$,
   $$\mathrm{Hess}\,f(Z,D\xi)=\tfrac12\langle[Z,M\xi],\nabla f\rangle,$$
   with brackets taken link by link. Here $(D\xi)_e=\xi_x-\mathrm{Ad}(U_e)\xi_y$ is the covariant derivative and $(M\xi)_e=\xi_x+\mathrm{Ad}(U_e)\xi_y$ is the covariant link average, for $e=(x\to y)$. The identity holds at every configuration.

2. **Linkwise lower bound (Theorem 4.1), the main estimate.** For gauge-invariant $f$, every link $e$ and every configuration $U$,
   $$\sum_a|\mathrm{Hess}\,f(E_{e,a},\cdot)|^2\ \ge\ c_e\,|\nabla_e f|^2,\qquad c_e=\frac{4C_G}{\deg x+\deg y-2}.$$
   Here $C_G$ is the Ricci constant ($C_{SU(N)}=N/2$). For SU(2) this gives $c_e\ge2/(2d-1)$ on tori with sides $\ge3$ and on boxes with free boundary, and $c_e\ge1/d$ on tori with a side $2$. The proof uses one explicit infinitesimal gauge transformation per link. It needs neither the inverse of the Faddeev–Popov operator nor any assumption on the stabiliser, so Gribov horizons and reducible configurations cause no difficulty.

3. **Curvature for gauge-invariant functions (Theorem 4.3).** For SU(N), $\Gamma_2(f)\ge K_{\rm inv}\Gamma(f)$ for every gauge-invariant $f$, with
   $$K_{\rm inv}=\frac N2+\frac N{2d-1}-4dN|\beta|,$$
   together with the reinforced inequality (4.3) needed for the log-Sobolev inequality. $K_{\rm inv}>0$ iff $|\beta|<(2d+1)/(8d(2d-1))$, independently of $N$. For 4D SU(2) that is $\beta<9/224$, i.e. $\beta_W<9/56$, compared with $\beta<1/32$, $\beta_W<1/8$ in [7].

4. **Consequences (Section 6).** Under $K_{\rm inv}>0$ we prove the following, all with explicit constants:
   - a log-Sobolev inequality $\mathrm{Ent}(f^2)\le(2/K_{\rm inv})\int|\nabla f|^2$ for gauge-invariant $f$, uniform in the volume (Theorem 6.1);
   - covariance bounds with an explicit exponential rate whenever one of the two functions is gauge invariant (Theorem 6.2);
   - for 4D SU(2) and $0<\beta_W<9/56$, a unique vacuum and $\mathrm{spec}(H_L)\subseteq\{0\}\cup[m_{\rm inv}(\beta),\infty)$ for the transfer-matrix Hamiltonian on the gauge-invariant Hilbert space of every spatial torus with sides $\ge3$, uniformly in $L$ (Theorem 6.3; sides $2$ give $\beta_W<5/32$);
   - Gaussian concentration for gauge-invariant Lipschitz functions, with explicit constants for Wilson loops and plaquette averages (Corollary 6.1′);
   - **uniqueness of the infinite-volume Gibbs measure** for $|\beta|<(2d+1)/(8d(2d-1))$, i.e. $\beta_W<9/56$ for 4D SU(2), together with convergence of all torus measures to it (Theorem 6.8). The key estimate is the boundary insensitivity of gauge-invariant expectations, uniformly in the boundary condition (Theorem 6.7);
   - the transfer-matrix statement for the Osterwalder–Schrader reconstruction of this unique infinite-volume measure (Corollary 6.4).

5. **Exact O'Neill–Lott decomposition on regular configurations (Theorem 3.3).** On the set $\mathcal C_{\rm reg}$ of configurations whose stabiliser is the centre (equivalently, for SU(2), whose Faddeev–Popov operator $\Delta_U=D^*D$ is invertible; Lemma 3.0),
   $$\Gamma_2(f)=|\mathrm{Hess}_{HH}f|^2+(\mathrm{Ric}-\mathrm{Hess}\,S)(\nabla f,\nabla f)+Q_U(\nabla f)+T_U(\nabla f),$$
   with closed forms $Q_U(G)=2|A_G|^2$ and $T_U(G)=|TG|^2$ in terms of $\Delta_U^{-1}$. This is the pointwise form of Lott's formula [19, (3.11)]; the constant is $2|A|^2+|T|^2$, not $3|A|^2$ (the factor 3 belongs to O'Neill's sectional-curvature formula). On $\mathcal C_{\rm reg}$ the criterion is sharp pointwise (Proposition 3.4). The direct proof of Theorem 4.1 does not use this decomposition.

6. **Limits (Section 5).**
   - Small-value certificates for the $A$-term alone (Proposition 5.1, exact) and the conjecture that its infimum is $0$ (Conjecture 5.1′).
   - Exact certificates that the pointwise gauge-invariant criterion fails at explicit couplings on the 4D torus with $L=2$ and on the 3D tori with $L=2,3$ (Proposition 5.2). For the class of all 4D tori with sides $\ge2$, the sharp uniform range of that criterion is bracketed rigorously: $\beta_W\in[5/32,\,0.188]$.
   - Numerically, the sharp threshold of the pointwise gauge-invariant criterion lies above $9/56$ but within a factor of about $1.3$ of it in 4D (Section 5.3).

### 1.4 What is new and what is not

- **Not new.**
  - O'Neill's formulas [25].
  - Lott's formula for the Bakry–Émery–Ricci tensor of a Riemannian submersion [19]. Theorem 3.3 is its explicit lattice form; the contribution of this paper is not the quotient identity itself.
  - The Bakry–Émery machinery [1, 2].
  - The orbit-space geometry of gauge theories [30, 31, 4], including the role of the Faddeev–Popov operator in the orbit-space metric [3, 17].
  - The heuristic that orbit-space curvature generates a mass gap [12, 31, 21, 22].
  - The Hessian bound (corner inequality) and the clustering and transfer-matrix machinery are [33] and [7], which we use with attribution and without change.
- **New, to our knowledge** (see Section 8):
  - the linkwise forced-Hessian lower bound (Theorem 4.1), the reinforced inequality (4.3) and the gauge-invariant curvature constant $K_{\rm inv}$ (Theorem 4.3);
  - the resulting gauge-invariant log-Sobolev inequality, clustering (Theorem 6.2) and transfer-matrix gap in the window $1/8\le\beta_W<9/56$ (4D SU(2));
  - uniqueness of the Gibbs measure in that window, proved by comparing the fixed-boundary dynamics with the gauge-symmetric free-box dynamics (the method itself is standard);
  - exact certificates that the $A$-term alone takes values below $1/100$ on small tori, and that the pointwise gauge-invariant criterion has a finite end point on small tori.

  We found no prior work that applies orbit-space curvature to a rigorous lattice Bakry–Émery argument.

---

## 2. Setting and known results

### 2.1 Lattice, measure, metric

We use the conventions of [7] throughout.

- **Lattice.** $\Lambda$ is either the torus $(\mathbb Z/L\mathbb Z)^d$ with $L\ge2$, or a box $\{0,\dots,L-1\}^d$ with free boundary (only links inside the box, no boundary condition). Links $e=(x\to y)$ are positively oriented edges, and plaquettes $p$ have $U_p=U_1U_2U_3^{-1}U_4^{-1}$. We write $b_1(\Lambda)=|E|-|V|+1$ for the number of independent cycles of the lattice graph.
- **Measure.**
  $$\mu_\Lambda(dU)=Z^{-1}e^{S(U)}\prod_e dU_e,\qquad S(U)=N\beta\sum_p\mathrm{Re\,Tr}\,U_p.\tag{2.1}$$
  For SU(2) the Wilson coupling is $\beta_W=N^2\beta=4\beta$.
- **Metric.** On $\mathfrak g\subset\mathfrak u(N)$ we use $\langle X,Y\rangle=-\mathrm{Tr}\,XY$, extended bi-invariantly, with the product metric on $G^E$. Tangent vectors are written $v=(X_eU_e)_e$ (right trivialisation), with $|v|^2=\sum_e\|X_e\|^2$. For SU(2) the basis $E_a=i\sigma_a/\sqrt2$ is orthonormal, and $[x,y]=-\sqrt2\,x\times y$ in these coordinates (check 2).
- **Dynamics.** The Langevin generator is $\mathcal LF=\sum_e\Delta_eF+\langle\nabla S,\nabla F\rangle$, with $\Gamma(F)=|\nabla F|^2$ and $\Gamma_2(F)=\tfrac12\mathcal L\Gamma(F)-\Gamma(F,\mathcal LF)$. Bochner's formula gives
  $$\Gamma_2(F)=|\mathrm{Hess}\,F|^2+(\mathrm{Ric}-\mathrm{Hess}\,S)(\nabla F,\nabla F).\tag{2.2}$$

**Known result 2.1 (Ricci constants) [33, (4.8)].** $\mathrm{Ric}=C_G\,g$ with $C_{SU(N)}=N/2$ and $C_{SO(N)}=(N-2)/4$. Equivalently, $\sum_a\|[X,E_a]\|^2=4C_G\|X\|^2$ for an orthonormal basis $(E_a)$ (checks 1, 3).

**Known result 2.2 (Hessian bound) [7, Theorem 4.3, Corollary 4.5].** For $G\in\{U(N),SU(N),SO(N)\}$, on tori with sides $\ge2$ and on boxes with fixed boundary links, $|\mathrm{Hess}\sum_p\mathrm{Re\,Tr}\,U_p(v,v)|\le4d|v|^2$. The proof there regroups corner sums by vertices and uses only that every vertex has degree $\le2d$, so it applies verbatim to free boxes. Hence $\mathrm{Ric}-\mathrm{Hess}\,S\ge K:=C_G-4dN|\beta|$. For SU(2) the constant $4d$ is attained at the $\pi$-flux configuration, on the staggered vector (reproduced in check 24).

**Known result 2.3 (Bakry–Émery) [1; 2, Sections 3.3, 5.5–5.7].** On a compact Riemannian manifold with $\mu=e^S\,d\mathrm{vol}/Z$, the curvature-dimension condition $\Gamma_2\ge K\Gamma$ ($K>0$) implies the log-Sobolev inequality $\mathrm{Ent}_\mu(F^2)\le(2/K)\int|\nabla F|^2d\mu$ and the Poincaré inequality $\mathrm{Var}_\mu(F)\le K^{-1}\int|\nabla F|^2d\mu$. We need these restricted to a subalgebra, and we reprove that part in Theorem 6.1.

**Known result 2.4 (O'Neill [25]; Lott [19]).** Let $\pi:M\to B$ be a Riemannian submersion with O'Neill tensors $A$ and $T$. For horizontal $X,Y$, the sectional curvatures satisfy $K_B(X,Y)=K_M(\tilde X,\tilde Y)+3|A_{\tilde X}\tilde Y|^2$ [25]. If $B$ carries the push-forward of $e^S\,d\mathrm{vol}_M$ and the fibre transport preserves the fibre measures up to constants, Lott [19, proof of Theorem 2, eq. (3.11)] shows that the Bakry–Émery–Ricci tensor of the base is the fibre average of
$$(\mathrm{Ric}_M-\mathrm{Hess}\,S)(\tilde X,\tilde X)+2(A_{\tilde X},A_{\tilde X})+(T\tilde X,T\tilde X).$$
Lott uses this to prove $\mathrm{Ric}^B_\infty\ge r$ whenever $\mathrm{Ric}^M_\infty\ge r$. He does not quantify the gain. (We read eq. (3.11) in arXiv:math/0211065; the coefficient 2 for $A$ and 1 for $T$ is what we use.)

### 2.2 What is known for lattice Yang–Mills

[33] obtain the region $\beta_W<1/12$ for 4D SU(2), and [7] obtain $\beta_W<1/8$, with clustering, DLR uniqueness and a transfer-matrix gap. Neither paper uses gauge invariance in the curvature computation; for [33] we checked this in the arXiv version. [6] obtain an area law for $\beta<1/(8(d-1))$ via a conditional $\sigma$-model; this is a different statement. [28] prove a log-Sobolev inequality for 2D SU(N) at all couplings by block integration, without gauge quotients. A volume-uniform spectral gap at strong coupling for the Hamiltonian (Kogut–Susskind) formulation is proved in [8]; that is a different model and does not supply the Wilson-measure inequality proved here.

---

## 3. Gauge orbits, the forced mixed Hessian, and the O'Neill–Lott decomposition

### 3.1 Vertical fields, the Faddeev–Popov operator and the regular set

The gauge group $\mathcal G=G^V$ acts by $U_e\mapsto g_xU_eg_y^{-1}$, $e=(x\to y)$, isometrically and preserving $S$. For $\xi\in\mathfrak g^V$, the generated Killing field is $K_\xi(U)_e=\xi_xU_e-U_e\xi_y=(D\xi)_eU_e$, where
$$(D\xi)_e=\xi_x-\mathrm{Ad}(U_e)\xi_y,\qquad(M\xi)_e=\xi_x+\mathrm{Ad}(U_e)\xi_y.\tag{3.1}$$
We write $V_U=\mathrm{range}\,D$ for the vertical space, $H_U=\ker D^*$ for the horizontal space, and $\Delta_U=D^*D$ for the covariant vertex Laplacian, i.e. the lattice Faddeev–Popov operator. The orthogonal projections $P_V$ onto $V_U$ and $P_H=1-P_V$ onto $H_U$ are defined at every $U$; the formula $P_V=D\Delta_U^{-1}D^*$ holds when $\Delta_U$ is invertible. In general $M^*M+D^*D=2\deg$ ($=4d$ on a torus), so on a torus the singular values of $M$ are $\sqrt{4d-\lambda}$ for eigenvalues $\lambda$ of $\Delta_U$.

A function $f$ is gauge invariant iff $K_\xi f=0$ for all $\xi$. Then $\nabla f\in H_U$ at every point (check 6).

**Stabiliser and kernel.** $\ker\Delta_U=\ker D$ is the Lie algebra of the stabiliser $\mathcal G_U$. Fix a base vertex $x_0$ and let $\mathrm{Hol}_U\subset G$ be the group generated by the holonomies of closed lattice paths based at $x_0$. On a connected lattice, $\xi\in\ker D$ is determined by $\xi_{x_0}$, which must be fixed by $\mathrm{Ad}(h)$ for every $h\in\mathrm{Hol}_U$; likewise $\mathcal G_U$ is isomorphic to the centraliser $Z_G(\mathrm{Hol}_U)$. Hence $\ker\Delta_U\cong\mathfrak z_{\mathfrak g}(\mathrm{Hol}_U)$.

**Definition (regular configurations).** $\mathcal C_{\rm reg}$ is the set of configurations $U$ whose stabiliser $\mathcal G_U$ is the centre $Z(G)$ (embedded as constant gauge transformations, which act trivially).

**Lemma 3.0 (the regular set).** Let $G=SU(2)$.
1. $U\in\mathcal C_{\rm reg}$ $\iff$ $\Delta_U$ is invertible $\iff$ $\mathrm{Hol}_U$ contains two non-commuting elements.
2. If $b_1(\Lambda)\ge2$ (every torus with $d\ge2$, and every free box with $d\ge2$ except the single plaquette $d=L=2$), $\mathcal C_{\rm reg}$ is open, dense and of full Haar measure in $G^E$.
3. If $b_1(\Lambda)\le1$ (for instance the free $2\times2$ square, $b_1=1$), $\mathcal C_{\rm reg}=\emptyset$. On the free $2\times2$ square, a generic $U$ has stabiliser conjugate to the $U(1)$ centraliser of its single plaquette holonomy, which is the principal orbit type there, and $\dim\ker\Delta_U=1$.

*Proof.* (1) The centraliser in SU(2) of a non-central element is a maximal torus, and the centraliser of two non-commuting elements is $\{\pm1\}$. If all elements of $\mathrm{Hol}_U$ commute, they lie in a common maximal torus, whose Lie algebra is then contained in $\ker\Delta_U$; if two do not commute, $Z_G(\mathrm{Hol}_U)=\{\pm1\}$ and $\mathfrak z_{\mathfrak g}(\mathrm{Hol}_U)=0$. (2) Choose a spanning tree; the holonomies of the $b_1$ non-tree links (transported to $x_0$) can be prescribed independently, by a change of variables that preserves Haar measure. Two of them commute only on a proper real-algebraic subset. (3) With $b_1\le1$, $\mathrm{Hol}_U$ is generated by one element and is abelian. ∎

So the identification "principal orbit type $=$ central stabiliser $=$ invertible $\Delta_U$" holds exactly on lattices with $b_1\ge2$ (where the principal type is the central one), and fails on lattices with $b_1\le1$ (check 53 is the corresponding negative control: on the free $2\times2$ square it certifies, in exact arithmetic, $\mathrm{rank}\,\Delta_U=11<12$ for generic rational configurations whose stabiliser is the $U(1)$ centraliser of the plaquette holonomy). **All formulas of Sections 3.3 and 3.4 that involve $\Delta_U^{-1}$ (the closed forms of $Q_U$, $T_U$, $N_U$ and $P_V=D\Delta_U^{-1}D^*$), the centre-stabiliser argument and the slice theorem are stated and used only for $U\in\mathcal C_{\rm reg}$.** On the other configurations one could instead quotient by the (non-central) stabiliser; we do not need this, because the main estimates (Theorems 3.2, 4.1, 4.3 and everything in Section 6) never invert $\Delta_U$ and hold at every configuration (check 55 confirms Theorem 4.1 on the free $2\times2$ square, where $\Delta_U$ is singular everywhere). Check 54 confirms Lemma 3.0(1) on random and abelian rational configurations of lattices with $b_1\ge2$.

**Lemma 3.1 (Levi-Civita derivative of gauge fields).** For every tangent vector $Z=(Z_eU_e)$,
$$(\nabla_ZK_\xi)_e=-\tfrac12[Z_e,(M\xi)_e]\,U_e.\tag{3.2}$$

*Proof.* On a compact group with bi-invariant metric, the right-invariant fields $R_Y(U)=YU$ satisfy $\nabla_{R_Z}R_Y=-\tfrac12R_{[Z,Y]}$. The left-invariant fields $L_Y(U)=UY$ satisfy $\nabla_{L_Z}L_Y=\tfrac12L_{[Z,Y]}$. On the link $e$, $K_\xi=R_{\xi_x}-L_{\xi_y}$. At $U_e$, the vector $Z_eU_e$ equals $L_{\mathrm{Ad}(U_e^{-1})Z_e}(U_e)$. Hence

- $\nabla_{Z_eU_e}R_{\xi_x}=-\tfrac12[Z_e,\xi_x]U_e$;
- $\nabla_{Z_eU_e}L_{\xi_y}=\tfrac12U_e[\mathrm{Ad}(U_e^{-1})Z_e,\xi_y]=\tfrac12[Z_e,\mathrm{Ad}(U_e)\xi_y]U_e$.

Subtracting gives (3.2). The product connection acts link by link. ∎

The skew-symmetry of $\nabla K_\xi$, $\langle\nabla_ZK_\xi,Z'\rangle=-\langle\nabla_{Z'}K_\xi,Z\rangle$, follows from ad-invariance of the metric, as it must for a Killing field.

### 3.2 The forced mixed Hessian

**Theorem 3.2 (forced mixed Hessian).** Let $f\in C^\infty(G^E)$ be gauge invariant. For every $U$ (regular or not), every tangent vector $Z$ and every $\xi\in\mathfrak g^V$,
$$\mathrm{Hess}\,f(Z,D\xi)=-\langle\nabla_ZK_\xi,\nabla f\rangle=\tfrac12\sum_e\langle[Z_e,(M\xi)_e],\nabla_ef\rangle.\tag{3.3}$$
In particular $\mathrm{Hess}\,f(\nabla f,V)=0$ for every vertical $V$.

*Proof.* Differentiate the identity $\langle\nabla f,K_\xi\rangle\equiv0$ along $Z$: $\mathrm{Hess}\,f(Z,K_\xi)+\langle\nabla f,\nabla_ZK_\xi\rangle=0$. Then insert (3.2). For $Z=\nabla f$, the skew-symmetry of $\nabla K_\xi$ gives $\langle\nabla_{\nabla f}K_\xi,\nabla f\rangle=0$. ∎

*Checks 7–10.*

- Check 7 confirms (3.3) for a nonlinear gauge-invariant function (products of a $1\times2$ Wilson loop, a Polyakov loop and a plaquette) by pure finite differences.
- Check 8 confirms it to $10^{-14}$ with the analytic Hessian.
- Check 9 is a negative control: a non-invariant function violates (3.3).
- Check 10 confirms $\mathrm{Hess}\,f(\nabla f,V)=0$.

For U(1) all brackets vanish, so the mixed Hessian of every invariant function vanishes and nothing is gained (check 11, control).

### 3.3 Closed form of the O'Neill–Lott term (regular configurations)

Let $U\in\mathcal C_{\rm reg}$, so that $\Delta_U$ is invertible, and write $G=\nabla f(U)\in H_U$. Decompose $\mathrm{Hess}\,f$ in an orthonormal basis adapted to $H_U\oplus V_U$, so that $|\mathrm{Hess}\,f|^2=|HH|^2+2|HV|^2+|VV|^2$.

By (3.3), with $Y_G:=\mathrm{ad}_G\circ M_U:\mathfrak g^V\to\mathfrak g^E$, $(Y_G\xi)_e=[G_e,(M\xi)_e]$, we have:

- $\mathrm{Hess}\,f(h,D\xi)=\tfrac12\langle h,[M\xi,G]\rangle$ for horizontal $h$;
- $\mathrm{Hess}\,f(D\eta,D\xi)=\tfrac12\langle D\eta,[M\xi,G]\rangle$.

Summing over orthonormal bases (the vertical basis is $\{D\xi_k\}$ with $\xi_k=\Delta_U^{-1/2}e_k$) gives:

**Theorem 3.3 (exact decomposition on $\mathcal C_{\rm reg}$).** For gauge-invariant $f$ and $U\in\mathcal C_{\rm reg}$,
$$\Gamma_2(f)=|\mathrm{Hess}_{HH}f|^2+(\mathrm{Ric}-\mathrm{Hess}\,S)(G,G)+Q_U(G)+T_U(G),\tag{3.4}$$
$$Q_U(G):=2|\mathrm{Hess}_{HV}f|^2=\tfrac12\mathrm{Tr}_{\mathfrak g^V}\big(\Delta_U^{-1}Y_G^*P_HY_G\big)=2|A_G|^2,$$
$$T_U(G):=|\mathrm{Hess}_{VV}f|^2=\tfrac14\mathrm{Tr}_{\mathfrak g^V}\big(\Delta_U^{-1}Y_G^*P_VY_G\big)=|TG|^2.$$
Here $A$ is O'Neill's integrability tensor, $A_G(D\xi)=P_H\nabla_GK_\xi=-\tfrac12P_H[G,M\xi]$, and $T$ is the second fundamental form of the gauge orbit, $\langle T_{D\eta}D\xi,G\rangle=-\tfrac12\langle[D\eta,M\xi],G\rangle$.

*Matrix form (SU(2) only).* With $N_U:=M_U\Delta_U^{-1}M_U^*$ and the orthonormal coordinates $E_a=i\sigma_a/\sqrt2$, in which $[x,y]=-\sqrt2\,x\times y$, the brackets become three-index Levi-Civita symbols $\varepsilon_{abc}$ of $\mathfrak{su}(2)\cong\mathbb R^3$:
$$Q_U(G)=\sum\varepsilon_{akc}\varepsilon_{bk'c'}(P_H)_{ek,e'k'}(N_U)_{ec,e'c'}G_{ea}G_{e'b},$$
$$T_U(G)=\tfrac12\sum\varepsilon_{akc}\varepsilon_{bk'c'}(P_V)_{ek,e'k'}(N_U)_{ec,e'c'}G_{ea}G_{e'b}.$$
For other groups $\varepsilon$ is replaced by the structure constants of $\mathfrak g$ in an orthonormal basis, with the corresponding normalisation.

*Proof.* The block computation is above. The symmetry of the VV block, $\langle[D\eta,M\xi],G\rangle=\langle[D\xi,M\eta],G\rangle$ for horizontal $G$, is required by the symmetry of the Hessian (check 13). The identification with $A$ and $T$ follows from O'Neill's definitions [25], $A_XW=\mathcal H\nabla_XW$ and $T_VW=\mathcal H\nabla_VW$ for $X$ horizontal and $V,W$ vertical. ∎

*Check 12.* Both closed forms agree with the blocks of the full Hessian to $10^{-15}$ on three lattices (2D torus, 3D torus with $L=2$, 2D free box with $L=3$; generic configurations there are regular by Lemma 3.0).

**Relation with O'Neill and Lott.** Equation (3.4) is the pointwise, group-action form of Lott's identity (Known result 2.4). On $\mathcal C_{\rm reg}$, $\Gamma_2$ of $f$ equals $\Gamma_2$ of the induced function on the orbit space with the push-forward measure, and $|\mathrm{Hess}_{HH}f|=|\mathrm{Hess}_B\bar f|$. So $\mathrm{Ric}^B_\infty=(\mathrm{Ric}-\mathrm{Hess}\,S)+2|A|^2+|T|^2$ on horizontal vectors. A term of the form $3\sum_i|A_Xe_i|^2$ would use O'Neill's sectional-curvature coefficient 3. Summed over a horizontal basis it is reduced to 2 by the mixed (horizontal–vertical) sectional curvatures of $M$, and the weighted volume of the orbits contributes the additional $|T|^2$. We verified the coefficients 2 and 1 directly, through the Hessian blocks (check 12), not through the curvature tensor.

**Where the Faddeev–Popov operator enters.** On a torus, $N_U=M\Delta_U^{-1}M^*$ has eigenvalues $(4d-\lambda)/\lambda$ on the range of $M$. Near the boundary of $\mathcal C_{\rm reg}$ (reducible configurations), $\Delta_U$ has small eigenvalues, and $N_U$, hence $Q_U+T_U$, becomes large in the corresponding directions. This helps lower bounds. For upper bounds it means that configurations close to reducible ones are *not* the worst cases on a fixed lattice.

**Proposition 3.4 (the decomposition is the sharp pointwise criterion on $\mathcal C_{\rm reg}$).** Let $U\in\mathcal C_{\rm reg}$ and $G\in H_U$. Then there is a gauge-invariant $f$ with $\nabla f(U)=G$ and $\mathrm{Hess}_{HH}f(U)=0$. Hence the best constant $\kappa$ with $\Gamma_2(f)(U)\ge\kappa\Gamma(f)(U)$ for all invariant $f$ is
$$\kappa_{\rm inv}(U):=\min_{G\in H_U,\ |G|=1}\big[(\mathrm{Ric}-\mathrm{Hess}\,S)+Q_U+T_U\big](G).$$

*Proof.* For $U\in\mathcal C_{\rm reg}$ the stabiliser is the centre, which acts trivially, so $\mathcal G/Z(G)$ acts freely near the orbit of $U$ (stabilisers are upper semicontinuous: nearby stabilisers are conjugate to subgroups of $\mathcal G_U$). By the slice theorem, a neighbourhood of the orbit is $\mathcal G$-equivariantly a product, and the orbit space is a smooth Riemannian manifold near $[U]$ with $\pi$ a Riemannian submersion. Take $\bar f$ linear in normal coordinates at $[U]$ with gradient $d\pi(G)$, cut off, and put $f=\bar f\circ\pi$. For a Riemannian submersion, $\mathrm{Hess}\,f(\tilde X,\tilde Y)=\mathrm{Hess}_B\bar f(X,Y)$ for basic horizontal fields, which vanishes at $[U]$. ∎

So "the O'Neill route" asks for $\inf_{U\in\mathcal C_{\rm reg}}\kappa_{\rm inv}(U)>1-8d\beta$, uniformly in the volume. Since $\mathcal C_{\rm reg}$ is dense when $b_1\ge2$ and both sides of $\Gamma_2(f)\ge\kappa\Gamma(f)$ are continuous in $U$, a pointwise bound on $\mathcal C_{\rm reg}$ extends to all $U$ for each fixed smooth $f$.

---

## 4. Uniform positivity: the linkwise bound

**Theorem 4.1 (linkwise forced Hessian).** Let $G$ be a compact group with $C_G>0$ and the metric $-\mathrm{Tr}$. Let $f$ be gauge invariant, $U$ any configuration (regular or not), and $e=(x\to y)$ a link of a torus or of a free box. If no other link joins $x$ and $y$,
$$\sum_a|\mathrm{Hess}\,f(E_{e,a},\cdot)|^2\ \ge\ \sum_a|P_V\,\mathrm{Hess}\,f(E_{e,a},\cdot)|^2\ \ge\ \frac{4C_G}{\deg x+\deg y-2}\,\|\nabla_ef\|^2,\tag{4.1}$$
where $P_V$ is the orthogonal projection onto $V_U=\mathrm{range}\,D$ (defined at every $U$; no inverse of $\Delta_U$ is involved). If other links join $x$ and $y$ (tori with a side 2), the same holds with the denominator replaced by $4d$. For SU(2) ($C_G=1$):
$$c_e\ge\frac2{2d-1}\ \ \text{(tori with all sides}\ge3\text{, free boxes)},\qquad c_e\ge\frac1d\ \ \text{(tori with sides}\ge2\text{)}.$$

*Proof.* Fix $a$ and put $w=[\nabla_ef,E_a]\in\mathfrak g$. Define $\xi\in\mathfrak g^V$ by $\xi_x=w$, $\xi_y=\mathrm{Ad}(U_e)^{-1}w$ and $\xi=0$ elsewhere. Then:

- $(D\xi)_e=0$ and $(M\xi)_e=2w$;
- $D\xi$ is supported on the other links at $x$ and $y$, where $|(D\xi)_{e'}|=|w|$.

Hence $|D\xi|^2=(\deg x+\deg y-2)|w|^2$ (check 15). On a torus with a side 2, the two links joining $x$ and $y$ contribute at most $4|w|^2$ instead of $2|w|^2$, so $|D\xi|^2\le4d|w|^2$ (check 16).

By Theorem 3.2, with $Z=E_{e,a}$ supported on $e$,
$$\mathrm{Hess}\,f(E_{e,a},D\xi)=\tfrac12\langle[E_a,2w],\nabla_ef\rangle=\langle w,[\nabla_ef,E_a]\rangle=|w|^2.$$
Since $D\xi\in V_U$, Cauchy–Schwarz gives $|P_V\mathrm{Hess}\,f(E_{e,a},\cdot)|\ge|w|^2/|D\xi|$. Summing over $a$ with $\sum_a|[X,E_a]|^2=4C_G|X|^2$ (Known result 2.1) gives (4.1). ∎

**Remarks.**

1. The proof uses only the identity (3.3), one trial gauge transformation per link, and Cauchy–Schwarz. It never inverts $\Delta_U$, so it holds at reducible configurations, across Gribov horizons and on lattices with $b_1\le1$ (check 55), and it is local, so it is uniform in the volume.
2. On $\mathcal C_{\rm reg}$, in terms of Section 3.3, $\sum_{e,a}|P_V\mathrm{Hess}\,f(E_{e,a},\cdot)|^2=W_U(G):=\tfrac12\sum_eG_e\cdot(\mathrm{Tr}\,N_{ee}-N_{ee})G_e$ (check 14). Moreover $Q_U+T_U=\tfrac14\sum_\xi(2|P_Hw_\xi|^2+|P_Vw_\xi|^2)\ge\tfrac14\sum_\xi|w_\xi|^2=W_U$, where $w_\xi=[G,M\xi]$. The proof of Theorem 4.1 is the variational bound $N_{ee}\ge2/(\deg x+\deg y-2)$ obtained from the trial vector $\xi$.
3. Check 17 confirms (4.1) on random invariant functions for $d=2,3,4$, tori with sides 2 and 3, and free boxes. Check 18 is a negative control: a non-invariant function has $\mathrm{Hess}\,f=0$ at a point where $\nabla f\ne0$.

**Corollary 4.2 (the O'Neill–Lott term is uniformly positive on $\mathcal C_{\rm reg}$).** At every $U\in\mathcal C_{\rm reg}$, for $G\in H_U$,
$$Q_U(G)+T_U(G)\ge c\,|G|^2,\qquad c=\min_ec_e,$$
uniformly in $U$ and in the volume.

*Proof.* Combine $Q_U+T_U=2|HV|^2+|VV|^2\ge|HV|^2+|VV|^2=\|\mathrm{Hess}\,f\cdot P_V\|^2$ with Theorem 4.1, using an invariant $f$ with $\nabla f(U)=G$ (Proposition 3.4). ∎

*Numerical illustration (check 19, Table 1).* $\lambda_{\min}(Q_U+T_U)$ on $H_U$ is between $0.46$ and $1.5$ for Haar-random configurations ($d=2,3,4$) and is much larger near the identity. In 4D the bound $c=2/7\approx0.286$ is therefore off by a factor of about 2.

**Theorem 4.3 (Bakry–Émery for gauge-invariant functions).** Let $G=SU(N)$, and let $\Lambda$ be a torus with sides $\ge3$ or a free box. Then for every gauge-invariant $f\in C^\infty(G^E)$ and every $U$,
$$\Gamma_2(f)\ge K_{\rm inv}\,\Gamma(f),\qquad K_{\rm inv}=\frac N2+\frac N{2d-1}-4dN|\beta|.\tag{4.2}$$
On tori with a side 2, replace $N/(2d-1)$ by $N/(2d)$. For SO(N), replace $N/2+N/(2d-1)$ by $(N-2)/4+(N-2)/(4d-2)$.

Moreover the reinforced inequality holds:
$$\Gamma(\Gamma(f))\le4\,\Gamma(f)\big(\Gamma_2(f)-K_{\rm inv}\Gamma(f)\big).\tag{4.3}$$

*Proof.*

- *Inequality (4.2).* Let $H=\mathrm{Hess}\,f$. Theorem 4.1, summed over links, gives $|H|^2\ge c|\nabla f|^2$ with $c=4C_G/(4d-2)=2C_G/(2d-1)$ (or $C_G/d$ on tori with a side 2). For SU(N), $C_G=N/2$, so $c=N/(2d-1)$. Insert this into (2.2), together with Known result 2.2: $\mathrm{Ric}-\mathrm{Hess}\,S\ge N/2-4dN|\beta|$.
- *Inequality (4.3).* Here $\Gamma(\Gamma f)=4|H(\nabla f,\cdot)|^2$. Let $n=\nabla f/|\nabla f|$ and complete it to an orthonormal basis $(n,e_2,\dots)$. By Theorem 3.2, $H(n,\cdot)$ is horizontal, so $P_VH(n,\cdot)=0$. Since $H$ is symmetric, $\|HP_V\|^2=\sum_i|P_VH(e_i,\cdot)|^2$ for every orthonormal basis, and summing (4.1) over links gives $\|HP_V\|^2\ge c|\nabla f|^2$. Hence
  $$|H|^2-|H(n,\cdot)|^2=\sum_{i\ge2}|H(e_i,\cdot)|^2\ge\sum_{i\ge2}|P_VH(e_i,\cdot)|^2=\|HP_V\|^2\ge c|\nabla f|^2.$$
  Therefore $|H(n,\cdot)|^2\le|H|^2-c|\nabla f|^2\le\Gamma_2(f)-K_{\rm inv}\Gamma(f)$. ∎

Checks 20–21 test (4.3) and (4.2) numerically at $\beta=0.999\cdot9/224$ in 4D.

**Table 0. Thresholds (SZZ normalisation $\beta$; Wilson $\beta_W=N^2\beta$).**

| criterion | general $d$, SU(N) | 4D SU(2), $\beta$ | 4D SU(2), $\beta_W$ | status |
|---|---|---|---|---|
| [33], all functions | $1/(16(d-1))$ | $1/48$ | $1/12\approx0.083$ | known |
| [7], all functions (sharp for the pointwise criterion on $G^E$) | $1/(8d)$ | $1/32$ | $1/8=0.125$ | known |
| **here, gauge-invariant functions, tori with sides $\ge3$ and free boxes** | $(2d+1)/(8d(2d-1))$ | $9/224$ | **$9/56\approx0.161$** | Theorem 4.3 |
| here, gauge-invariant functions, tori with sides $\ge2$ | $(d+1)/(8d^2)$ | $5/128$ | $5/32\approx0.156$ | Theorem 4.3 |
| pointwise gauge-invariant criterion fails, 4D torus $L=2$ | — | $\ge47/1000$ | $\ge0.188$ | Proposition 5.2 (exact) |

For SU(N) the threshold in $\beta$ is independent of $N$, so the gain factor is $(2d+1)/(2d-1)=9/7$ in 4D, for every $N$. In 2D it is $5/3$.

---

## 5. Limits of the method

### 5.1 The A-term alone: small-value certificates and a conjecture

Recall the subsidiary question of Section 1.1: does the $A$-term $Q_U=2|A|^2$ (the horizontal–vertical block) admit a useful uniform lower bound on its own? We answer it only partially.

**Proposition 5.1 (rigorous computation, exact rational arithmetic).** On the 2D torus with $L=2$ there is a configuration $U\in\mathcal C_{\rm reg}$, with all $U_e$ rational unit quaternions, and an exactly horizontal $G\ne0$ such that
$$\frac{Q_U(G)}{|G|^2}=\frac{2|A_G|^2}{|G|^2}=0.00922\ldots<\frac1{100},\qquad\frac{(Q_U+T_U)(G)}{|G|^2}=32.76\ldots\ge c=\frac12.$$
Likewise, on the 3D torus with $L=2$ there is such a pair with $Q_U(G)/|G|^2=0.01035\ldots<0.011$ and $(Q_U+T_U)(G)/|G|^2=9.25\ldots$ (checks 26–28). In both cases the stabiliser of $U$ is exactly the centre, verified with exact quaternion holonomies, so $U\in\mathcal C_{\rm reg}$ and, by Proposition 3.4, $G$ is the gradient at $U$ of a gauge-invariant smooth function. $\Delta_U$ has a small eigenvalue ($\approx1.0\cdot10^{-4}$ and $\approx3.9\cdot10^{-5}$ respectively), so $U$ is close to a reducible configuration.

**What Proposition 5.1 does and does not show.**

- It shows that on these two tori, $\inf_{U\in\mathcal C_{\rm reg}}\lambda_{\min}(Q_U|_{H_U})$ is below $0.0093$ (2D) and $0.0104$ (3D). So any proposed uniform lower bound for the $A$-term above these values is false on these tori; in particular the $A$-term does not satisfy the bound $c$ of Corollary 4.2 that the full term $Q_U+T_U$ satisfies there, and it cannot replace the full term in Theorem 4.3 with the constant $c$.
- It does **not** show that the infimum is $0$, nor that no strictly positive volume-uniform lower bound exists. A smaller positive constant is not excluded, and nothing is certified in four dimensions.

*Numerical illustration.*

- Minimising $\lambda_{\min}(Q_U|_{H_U})$ over $U$ by L-BFGS gives $0.0029$ on the 2D torus with $L=2$, $0.073$ on the 2D torus with $L=3$, and $0.010$ on the 3D torus with $L=2$.
- In every case the minimiser approaches a configuration where $\Delta_U$ has a near-zero eigenvalue, i.e. the boundary of $\mathcal C_{\rm reg}$, and $T_U$ is large in the same direction.
- These are finite local searches; they do not establish the value of the infimum. In particular, we do not use the identity configuration: there $\Delta_U$ changes rank, every gauge-invariant smooth function has zero gradient (global conjugation fixes the configuration and has no non-zero invariant vector in $\mathfrak{su}(2)$), and pseudo-inverse formulas at that point are not limits of the formulas on $\mathcal C_{\rm reg}$.

**Conjecture 5.1′.** On every torus with $d\ge2$, $\inf_{U\in\mathcal C_{\rm reg}}\lambda_{\min}(Q_U|_{H_U})=0$.

A proof would require a controlled sequence $U_n\in\mathcal C_{\rm reg}$ and unit vectors $G_n\in H_{U_n}$ with $Q_{U_n}(G_n)\to0$, with an analysis of the limit as $U_n$ approaches a reducible configuration. The heuristic mechanism suggested by the numerics is that near reducible configurations the positivity is carried by the vertical–vertical block $T_U$ (the extrinsic curvature of the orbits weighted by the orbit volume), not by $A$. Until such a proof exists, the question whether some argument using only the $A$-term could give a uniform (smaller) bound remains open.

### 5.2 The pointwise gauge-invariant criterion has a finite end point

**Proposition 5.2 (rigorous computation, exact rational arithmetic).** For each of the following lattices there is a configuration $U\in\mathcal C_{\rm reg}$, with rational unit quaternions, and an exactly horizontal $G$ such that
$$\big[(\mathrm{Ric}-\mathrm{Hess}\,S)+Q_U+T_U\big](G)<0\quad\text{at }\beta=\beta_{\rm up},$$
with $\mathrm{Hess}(\sum_p\mathrm{Re\,Tr}\,U_p)(G,G)>0$. The inequality then persists for all $\beta\ge\beta_{\rm up}$. By Proposition 3.4, the pointwise criterion $\Gamma_2\ge\kappa\Gamma$ ($\kappa>0$) for gauge-invariant functions therefore fails on that lattice for $\beta\ge\beta_{\rm up}$:

| lattice | $\beta_{\rm up}$ (exact) | $\beta_W$ | $\mathrm{Hess}(G)/\lvert G\rvert^2$ | $(Q_U+T_U)(G)/\lvert G\rvert^2$ | proved range (Theorem 4.3), $\beta$ |
|---|---|---|---|---|---|
| 4D torus, $L=2$ | $470/10000$ | $0.188$ | $15.99$ | $0.503$ | $<5/128\approx0.0391$ ($\beta_W<0.156$) |
| 3D torus, $L=2$ | $696/10000$ | $0.278$ | $12.00$ | $0.668$ | $<1/18\approx0.0556$ ($\beta_W<0.222$) |
| 3D torus, $L=3$ | $892/10000$ | $0.357$ | $11.05$ | $0.970$ | $<7/120\approx0.0583$ ($\beta_W<0.233$) |

(Checks 29–31; check 31, the 3D $L=3$ certificate, is optional and runs with `--full`, see Section 9. In each case the stabiliser of $U$ is exactly the centre, and $\mathrm{Hess}(G)/|G|^2$ is close to the maximal value $4d$, i.e. $U$ is close to a $\pi$-flux-type configuration.)

So the gauge-invariant improvement, like the corner inequality, is a constant factor and not an extension to all $\beta$. Combined with Theorem 4.3: **for the class of all 4D tori with sides $\ge2$, the sharp volume-uniform coupling of the pointwise gauge-invariant Bakry–Émery criterion lies in $\beta_W\in[5/32,\,0.188]$** ($\beta\in[5/128,\,47/1000]$). Both ends are rigorous. For tori with sides $\ge3$ we have only the lower end $9/56$ and numerical upper estimates (Section 5.3).

### 5.3 Numerical illustration: where the true threshold might be

For a configuration $U\in\mathcal C_{\rm reg}$, let $\beta^*_{\rm inv}(U)$ be the root of $\lambda_{\min}\big[(1-2\beta\,\mathrm{Hess}\sum\mathrm{Re\,Tr})+Q_U+T_U\big]|_{H_U}=0$. This function of $\beta$ is concave, being a minimum of affine functions. The sharp pointwise threshold on $\Lambda$ is $\inf_U\beta^*_{\rm inv}(U)$.

**Table 1. Spectra on $H_U$** (numerical illustration). Rows marked "formal" are evaluated with the pseudo-inverse at a non-regular point ($U=1$ or $\pi$-flux, where $\Delta_U$ has a kernel). They are heuristic indicators for nearby regular configurations, not values of $Q_U$, $T_U$ at attainable invariant gradients, and no statement of this paper depends on them.

| configuration | $d$, $L$ | $\lambda_{\min}(Q_U)$ | $\lambda_{\min}(Q_U+T_U)$ | bound $c$ |
|---|---|---|---|---|
| Haar random | 2, 6 | 1.20 | 1.53 | 0.667 |
| Haar random | 3, 4 | 0.78 | 0.88 | 0.400 |
| Haar random | 4, 2 | 0.40 | 0.47 | 0.250 |
| Haar random | 4, 3 | 0.54 | 0.60 | 0.286 |
| identity, formal | 4, 4 | 0.58 | 0.63 | 0.286 |
| staggered vector at identity / $\pi$-flux, formal | 4, 4 | 0.61 | 0.64 | — |
| minimiser of $\lambda_{\min}(Q_U)$ found | 2, 2 | 0.0029 | (direction: 32.8) | 0.5 |
| minimiser of $\lambda_{\min}(Q_U+T_U)$ found | 2, 2 / 3, 2 | — | 0.750 / 0.556 | 0.5 / 0.333 |

**Table 2. Thresholds of the pointwise invariant criterion** (numerical illustration; hill-climbing over regular $U$ minimising $\beta^*_{\rm inv}(U)$).

| lattice | proved range, $\beta$ | smallest $\beta^*_{\rm inv}(U)$ found by hill-climbing | staggered vector at the identity, formal, $(1+q)/(8d)$ |
|---|---|---|---|
| 4D, $L=2$ | 0.0391 | 0.04699 ($\beta_W$ 0.188) | 0.0479 ($q=0.531$) |
| 4D, $L=4$ | 0.0402 | not attempted ($\pi$-flux + random $\epsilon=0.3$: 0.0622) | 0.0514 ($q=0.643$; $\beta_W$ 0.205) |
| 3D, $L=2$ | 0.0556 | 0.0695 | 0.0625 ($q=0.500$) |
| 3D, $L=3$ | 0.0583 | 0.0892 (odd $L$: no $\pi$-flux with staggered vector) | — |
| 3D, $L=4$ / $6$ | 0.0583 | not attempted ($\pi$-flux + random $\epsilon=0.3$: 0.0991 / 0.0997) | 0.0775 / 0.0832 ($q=0.859$ / $0.997$) |

Here $q$ is $\lambda_{\min}$ of $Q+T$ on the staggered subspace $\{(-1)^{|x|}a_\mu:\sum_\mu a_\mu=0\}$, computed formally with the pseudo-inverse at $U=1$, where $\mathrm{Hess}=4d$ exactly. On that subspace $Q+T$ is a multiple of the identity. Hill-climbing is a local search (random link moves accepted when $\beta^*_{\rm inv}$ decreases; 1500–3000 steps). On the 3D $L=2$ torus it did not reach the formal staggered value, which may be unattainable at regular configurations of so small a torus, or the search may be incomplete. In 2D, $q$ grows with $L$ ($0.25$, $1.06$, $1.56$, $1.91$, $2.42$ for $L=2,4,6,8,12$), consistent with the logarithmic growth of the 2D lattice Green's function.

At the $\pi$-flux configuration the operators $D$, $M$, $\Delta$ coincide with those at the identity, because $\mathrm{Ad}(\pm1)=1$. On a fixed small torus, regular configurations close to $\pi$-flux have $\beta^*_{\rm inv}$ very large, because $\Delta_U$ has small eigenvalues there. As $L$ grows this enhancement disappears, since the three near-zero modes are spread over the volume. The formal value $(Q+T)/|v|^2\approx0.64$ of the staggered vector in 4D ($L=4$) suggests $\beta^*_{\rm inv}\lesssim(1+0.64)/32\approx0.051$ ($\beta_W\approx0.205$) in large volume.

**Conjecture 5.3.** For 4D SU(2) and tori with sides $\ge3$, the sharp volume-uniform threshold of the pointwise gauge-invariant Bakry–Émery criterion lies in $\beta_W\in[9/56,\,0.21]$. In particular the bound $c=2/7$ of Theorem 4.1 is not sharp: the evidence suggests that the optimal constant in place of $c$ is about $0.5$–$0.65$ in 4D.

---

## 6. Consequences under $K_{\rm inv}>0$

Throughout this section, $\Lambda$ is a torus (sides $\ge3$, or $\ge2$ with the modified constant) or a free box, $G=SU(N)$, and $K_{\rm inv}>0$. Let $\mathcal A\subset C^\infty(G^E)$ be the gauge-invariant smooth functions. Nothing in this section uses $\Delta_U^{-1}$ or the regular set.

**Lemma 6.0.** The semigroup $P_t=e^{t\mathcal L}$ maps $\mathcal A$ to $\mathcal A$.

*Proof.* $\mathcal G$ acts by isometries preserving $S$, so it commutes with $\mathcal L$. Hence $g\cdot P_tf$ and $P_tf$ solve the same heat equation with the same initial datum, and uniqueness gives $g\cdot P_tf=P_tf$. ∎

### 6.1 Log-Sobolev and Poincaré inequalities for gauge-invariant functions

**Theorem 6.1.** For all gauge-invariant $f\in W^{1,2}(\mu_\Lambda)$:
$$\mathrm{Ent}_{\mu_\Lambda}(f^2)\le\frac2{K_{\rm inv}}\int|\nabla f|^2d\mu_\Lambda,\qquad\mathrm{Var}_{\mu_\Lambda}(f)\le\frac1{K_{\rm inv}}\int|\nabla f|^2d\mu_\Lambda.$$
The bounds are uniform in $\Lambda$. Consequently, for gauge-invariant initial densities, the Langevin dynamics converges exponentially in $L^2$ at rate $\ge K_{\rm inv}$ and in relative entropy at rate $\ge2K_{\rm inv}$, uniformly in the volume.

*Proof.* We follow [2, Sections 3.2–3.3 and 5.5], restricted to $\mathcal A$. Let $f\in\mathcal A$ and $t>0$. By Lemma 6.0, $F_s:=P_{t-s}f\in\mathcal A$ for $s\in[0,t]$, so (4.2) and (4.3) apply to $F_s$ at every point.

1. *$L^1$ gradient bound.* For $\varepsilon>0$, put $\Lambda_\varepsilon(s)=P_s\big(\sqrt{\varepsilon+\Gamma(F_s)}\big)$. With $g=\Gamma(F_s)$, the diffusion property gives
   $$\Lambda_\varepsilon'(s)=P_s\Big(\frac{\Gamma_2(F_s)}{\sqrt{\varepsilon+g}}-\frac{\Gamma(g)}{4(\varepsilon+g)^{3/2}}\Big).$$
   By (4.3), $\Gamma(g)/(4(\varepsilon+g)^{3/2})\le(\Gamma_2-K_{\rm inv}g)/\sqrt{\varepsilon+g}$, since $g/(\varepsilon+g)\le1$ and $\Gamma_2-K_{\rm inv}g\ge0$. Hence $\Lambda_\varepsilon'\ge K_{\rm inv}P_s(g/\sqrt{\varepsilon+g})\ge K_{\rm inv}\Lambda_\varepsilon-K_{\rm inv}\sqrt\varepsilon$. Grönwall and $\varepsilon\to0$ give $\sqrt{\Gamma(P_tf)}\le e^{-K_{\rm inv}t}P_t\sqrt{\Gamma(f)}$.
2. *Local log-Sobolev and the limit $t\to\infty$.* For $f\in\mathcal A$ with $f\ge\delta>0$, de Bruijn's identity gives $\mathrm{Ent}_\mu(f)=\int_0^\infty\!\int\Gamma(P_tf)/P_tf\,d\mu\,dt$. Here we use ergodicity: $P_tf\to\int f\,d\mu$, since $G^E$ is compact and connected and $\mu$ has a smooth positive density. By step 1 and Cauchy–Schwarz, $\Gamma(P_tf)\le e^{-2K_{\rm inv}t}(P_t\sqrt{\Gamma f})^2\le e^{-2K_{\rm inv}t}P_t(\Gamma f/f)\cdot P_tf$. Integrating in $t$ gives $\mathrm{Ent}(f)\le(2K_{\rm inv})^{-1}\int\Gamma(f)/f\,d\mu$. Put $f=\delta+g^2$ with $g\in\mathcal A$, let $\delta\to0$, and use $\Gamma(g^2)=4g^2\Gamma(g)$.
3. *Poincaré.* $\mathrm{Var}(f)=2\int_0^\infty\!\int\Gamma(P_tf)\,d\mu\,dt$, and $\Gamma(P_tf)\le e^{-2K_{\rm inv}t}P_t\Gamma(f)$, which follows from (4.2) by the same argument with $\Lambda(s)=P_s\Gamma(F_s)$.
4. *Density.* Averaging over the compact group $\mathcal G$ maps $C^\infty$ functions to $\mathcal A$ and commutes with $\nabla$ up to isometry. So both inequalities extend to gauge-invariant $W^{1,2}$ functions. The dynamical statements are the standard equivalences [2, Theorems 4.2.5 and 5.2.1], applied to the invariant subalgebra, which $P_t$ preserves. ∎

*The $\beta=0$ endpoint.* At $\beta=0$, $\mu$ is the product Haar measure and $K_{\rm inv}=1+2/(2d-1)$. The exact gauge-invariant Poincaré constant is $\tfrac32\cdot\mathrm{girth}(\Lambda)$. In a spin-network basis, $\mathcal L$ acts by $-\sum_eC(j_e)$, with $C(\tfrac12)=\tfrac32$ in the metric $-\mathrm{Tr}$. Gauge invariance forbids a vertex at which exactly one link carries $j\ne0$, so the support of a non-constant invariant eigenfunction contains a cycle. Hence the gap is $\tfrac32\cdot\mathrm{girth}$: $6$ on boxes and on tori with $L\ge4$, against $K_{\rm inv}=9/7$ in 4D. The curvature constant is far from the spectral gap even at $\beta=0$.

**Corollary 6.1′ (Gaussian concentration).** Under the hypotheses of Theorem 6.1, let $F$ be gauge invariant and Lipschitz, with $\|\nabla F\|_\infty:=\sup_U|\nabla F(U)|$. Then for every $r>0$ and $\lambda\in\mathbb R$,
$$\int e^{\lambda(F-\mu_\Lambda F)}d\mu_\Lambda\le\exp\Big(\frac{\lambda^2\|\nabla F\|_\infty^2}{2K_{\rm inv}}\Big),\qquad\mu_\Lambda(|F-\mu_\Lambda F|\ge r)\le2\exp\Big(-\frac{K_{\rm inv}r^2}{2\|\nabla F\|_\infty^2}\Big).\tag{6.0}$$
The same bounds hold for the unique infinite-volume Gibbs measure $\mu^*$ of Theorem 6.8 (when $|\beta|$ is in its range) and every local, gauge-invariant, Lipschitz $F$.

*Proof.* This is the Herbst argument [18, Chapter 5; 2, Section 5.4] (section numbers cited from memory, not re-checked); we give it in full. For $\lambda\in\mathbb R$, $e^{\lambda F/2}$ is gauge invariant and Lipschitz, so Theorem 6.1 applies to it. With $H(\lambda)=\int e^{\lambda F}d\mu_\Lambda$, the inequality $\mathrm{Ent}(e^{\lambda F})\le(2/K_{\rm inv})\int|\nabla e^{\lambda F/2}|^2\le(\lambda^2\|\nabla F\|^2_\infty/(2K_{\rm inv}))H(\lambda)$ reads $\lambda H'-H\log H\le(\lambda^2\|\nabla F\|^2_\infty/(2K_{\rm inv}))H$. So $(\lambda^{-1}\log H)'\le\|\nabla F\|^2_\infty/(2K_{\rm inv})$, and $\lambda^{-1}\log H(\lambda)\to\mu_\Lambda F$ as $\lambda\to0$. Integrating gives the first bound. Chebyshev's inequality with $\lambda=K_{\rm inv}r/\|\nabla F\|^2_\infty$, applied to $F$ and $-F$, gives the second. For $\mu^*$: by Theorem 6.8(c), torus measures $\nu_T$ converge to $\mu^*$ on local continuous functions, and $e^{\lambda F}$ is one of them. So the exponential bound passes to $\mu^*$ ($\nu_TF\to\mu^*F$ as well), and Chebyshev gives the tail bound. ∎

*Explicit cases (SU(2), metric $-\mathrm{Tr}$, $K_{\rm inv}=9/7-8\beta_W$ in 4D).*

- (a) *Wilson loops.* Let $C$ be a closed lattice path that traverses each link at most once, $|C|$ its number of links and $W(C)=\mathrm{Re\,Tr}\,U_C$. For a traversed link, $\nabla_eW(C)$ is the gradient of $X\mapsto\mathrm{Re\,Tr}(XA)$ with $A\in SU(2)$ conjugate to $U_C$. Writing $A=a_0+i\,a\cdot\sigma$ gives $\mathrm{Re\,Tr}(E_aA)=-\sqrt2\,a_a$, so $|\nabla_eW(C)|^2=2(1-a_0^2)=2(1-W(C)^2/4)$. Hence $|\nabla W(C)|^2=2|C|(1-W(C)^2/4)$, and $\|\nabla W(C)\|_\infty=\sqrt{2|C|}$, attained where $W(C)=0$ (check 48). Thus $\mu(|W(C)-\mu W(C)|\ge r)\le2\exp(-K_{\rm inv}r^2/(4|C|))$. If $C$ traverses link $e$ $n_e$ times, replace $|C|$ by $\sum_en_e^2$. Since $|W(C)|\le2$, the bound is informative only for $r^2>4|C|\log2/K_{\rm inv}$, so it says little about large loops. For SU(N) the same argument gives $\|\nabla W(C)\|_\infty\le\sqrt{N|C|}$.
- (b) *Plaquette averages.* On a torus with plaquette set $P$, let $A_\Lambda=|P|^{-1}\sum_p\mathrm{Re\,Tr}\,U_p$. Each link lies in $2(d-1)$ plaquettes, each plaquette has 4 links, and $|\nabla_e\mathrm{Re\,Tr}\,U_p|\le\sqrt2$. By Cauchy–Schwarz, $|\nabla A_\Lambda|^2\le|P|^{-2}\cdot2(d-1)\cdot4\cdot2\cdot|P|=16(d-1)/|P|$ (check 50). Hence $\mu_\Lambda(|A_\Lambda-\mu_\Lambda A_\Lambda|\ge r)\le2\exp(-K_{\rm inv}|P|r^2/(32(d-1)))$, which is concentration at scale $|P|^{-1/2}$, uniformly in the volume. In 4D, $|P|=6L^4$ and the exponent is $K_{\rm inv}|P|r^2/96$.

Checks 48–52 test the Lipschitz constants and the bound at $\beta=0$, where the law of a plaquette variable is explicit. They include two controls that can fail: the smaller constant $\sqrt{|C|}$ is violated, and replacing $K_{\rm inv}$ by $30K_{\rm inv}$ violates the exact $\beta=0$ tail.

### 6.2 Covariance decay with explicit rate

**Theorem 6.2.** Let $f$ be gauge invariant and $g$ any smooth function. Let $\varphi$ be a real function on the links and $m\ge0$ with $\sigma_\varphi(m)<K_{\rm inv}$, where $\sigma_\varphi(m)=2N|\beta|\max_e\sum_{p\ni e}\sum_{e'\in p,\,e'\ne e}(\cosh(m|\varphi(e)-\varphi(e')|)-1)$ as in [7, Theorem 5.1]. Then
$$|\mathrm{Cov}_\mu(f,g)|\le\frac{\|e^{m\varphi}\nabla f\|_{L^2(\mu)}\,\|e^{-m\varphi}\nabla g\|_{L^2(\mu)}}{K_{\rm inv}-\sigma_\varphi(m)}.\tag{6.1}$$

*Proof.* Let $u=\int_0^\infty P_t(f-\mu f)\,dt$. Then $u\in\mathcal A$ (Lemma 6.0), $u$ is smooth, $-\mathcal Lu=f-\mu f$ and $\mathrm{Cov}(f,g)=\int\langle du,dg\rangle d\mu$. With $\mathcal M=\nabla^*_S\nabla+(\mathrm{Ric}-\mathrm{Hess}\,S)$ on 1-forms, the Weitzenböck formula gives $\mathcal M\,du=df$ [7, Section 5.1].

Let $\psi=e^{m\varphi}$, acting on the $e$-component of 1-forms. Since the product connection preserves the splitting $T^*G^E=\bigoplus_eT^*G_e$ and $\psi$ is constant on each summand, $\psi$ is parallel. Put $\omega=\psi\,du$. Then
$$\langle\omega,\psi\,df\rangle=\int\langle\psi^2du,\mathcal M\,du\rangle=\int\sum_j\psi_j^2|\mathrm{Hess}\,u(\cdot,e_j)|^2d\mu+\langle\omega,\psi(\mathrm{Ric}-\mathrm{Hess}\,S)\psi^{-1}\omega\rangle.$$
Here $j$ runs over orthonormal coordinates $(e,a)$, $\psi_j=e^{m\varphi(e)}$, and we used the symmetry of $\mathrm{Hess}\,u$.

- By Theorem 4.1 applied to $u\in\mathcal A$, $\sum_j\psi_j^2|\mathrm{Hess}\,u(e_j,\cdot)|^2\ge\sum_e\psi_e^2c|\nabla_eu|^2=c|\omega|^2$ pointwise. This is where the linkwise form of Theorem 4.1 is essential: it survives the link-dependent weight $\psi$, without any need for the weighted vector $\omega$ to be the gradient of an invariant function.
- By [7, proof of Theorem 5.1, steps 2–3], $\psi(\mathrm{Ric}-\mathrm{Hess}\,S)\psi^{-1}=(\mathrm{Ric}-\mathrm{Hess}\,S)+B_m$ with $\mathrm{Re}\langle\omega,B_m\omega\rangle\ge-\sigma_\varphi(m)|\omega|^2$, and $\mathrm{Ric}-\mathrm{Hess}\,S\ge N/2-4dN|\beta|$.

Hence $\langle\omega,\psi\,df\rangle\ge(K_{\rm inv}-\sigma_\varphi(m))\|\omega\|^2$, so $\|\omega\|\le\|\psi\,df\|/(K_{\rm inv}-\sigma_\varphi(m))$, and $\mathrm{Cov}(f,g)=\langle\omega,\psi^{-1}dg\rangle$ gives (6.1). ∎

*Fixed boundaries.* [7, Theorem 5.3] proves DLR uniqueness from boxes with **fixed** boundary links. The conditional measure there is invariant only under gauge transformations at vertices all of whose links are free (check 44). For a link with both endpoints on the boundary, Theorem 4.1 gives nothing ($c_e=0$). For a link with one free endpoint, the best trial field supported at the free endpoint gives only $c_e\ge C_G/(2d)$. So the curvature argument cannot be run in fixed-boundary boxes in the new window. Section 6.4 avoids fixed-boundary curvature altogether and still proves uniqueness. The free-energy bound [7, Theorem 7.1] is not extended.

### 6.3 Transfer-matrix gap

Let $\mathcal H_{\rm phys}(L)=L^2(G^{E_\perp})^{\rm gauge}$ be the gauge-invariant (Gauss-law) Hilbert space of the spatial torus $(\mathbb Z/L\mathbb Z)^3$, including all electric-flux sectors, and $T_L$ the transfer matrix of the Wilson action [27, 20, 29] ([7, Known result 6.1]). For $\beta>0$ the Wilson plaquette weight satisfies the positivity conditions under which $T_L$ is a positive self-adjoint operator on $\mathcal H_{\rm phys}(L)$ and $-\log T_L$ is a densely defined Hamiltonian there [9, Known result 3.2, conditions (W1)–(W4)]. Put $H_L=-\log(T_L/\|T_L\|)$.

**Definition.** For 4D SU(2), $m_{\rm inv}(\beta):=2\,\mathrm{arccosh}(1+c^*)$, where $c^*>0$ solves $16\beta c(3+c)=K_{\rm inv}$. Here $K_{\rm inv}=9/7-32\beta$ (spatial sides $\ge3$) or $K_{\rm inv}=5/4-32\beta$ (spatial sides 2).

**Theorem 6.3 (gauge-invariant transfer-matrix gap, 4D SU(2)).** Let $0<\beta_W<9/56$ and $L\ge3$, or $0<\beta_W<5/32$ and $L\ge2$. Then $T_L$ has a simple largest eigenvalue on $\mathcal H_{\rm phys}(L)$ and
$$\mathrm{spec}(H_L)\subseteq\{0\}\cup[m_{\rm inv}(\beta),\infty)\quad\text{on }\mathcal H_{\rm phys}(L),$$
uniformly in $L$.

*Proof.* Use the proof of [7, Theorem 6.2] verbatim, with [7, Corollary 5.2(a)] replaced by Theorem 6.2. On the torus $(\mathbb Z/T\mathbb Z)\times(\mathbb Z/L\mathbb Z)^3$ with $T\ge3$, every vertex is a gauge vertex and Theorem 4.1 applies to every link. The time weight $\varphi$ gives $\sigma_t(m)=2N|\beta|(12c+4c^2)=16\beta c(3+c)$ with $c=\cosh(m/2)-1$ (counts: check 35). The functions entering steps 1–4 of that proof are gauge-invariant functions of a time slice and their translates, so Theorem 6.2 applies with $f=F$ and $g=\Theta_tG$. Steps 2–4 (simplicity of the vacuum, spectral measure, density of $F\Omega$) use only gauge-invariant $F,G$. ∎

**Corollary 6.4 (infinite spatial volume).** Let $0<\beta_W<9/56$, and let $\mu_\infty$ be any weak limit point of the torus measures as $T,L\to\infty$. Then $\mu_\infty$ is reflection positive, and its Osterwalder–Schrader reconstruction has a unique vacuum and $\mathrm{spec}(H_\infty)\subseteq\{0\}\cup[m_{\rm inv}(\beta),\infty)$.

*Proof.* As in [7, Corollary 6.3]. The bound (6.1), for gauge-invariant local $f$ and $g$, passes to limits because its right side involves sup-norms of gradients. By Theorem 6.8 below, the torus measures in fact converge, and $\mu_\infty=\mu^*$ is the unique Gibbs measure. ∎

**Table 3. Certified gauge-invariant clustering / transfer-matrix rates for 4D SU(2)** (rigorous computation, interval arithmetic, check 32; $m^*$ from [7, Table 2] is reproduced in check 33).

| $\beta_W$ | $K=1-8\beta_W$ [7] | $m^*$ [7] | $K_{\rm inv}=9/7-8\beta_W$ | certified $m_{\rm inv}\ge$ |
|---|---|---|---|---|
| 0.01 | 0.92 | 4.38 | 1.206 | 4.66 |
| 0.04 | 0.68 | 2.69 | 0.966 | 3.02 |
| $1/16$ | 0.50 | 2.03 | 0.786 | 2.41 |
| $1/12$ | 0.33 | 1.51 | 0.619 | 1.97 |
| 0.10 | 0.20 | 1.11 | 0.486 | 1.65 |
| 0.12 | 0.04 | 0.46 | 0.326 | 1.27 |
| $1/8$ | 0 | no claim | 0.286 | 1.18 |
| 0.14 | — | no claim | 0.166 | 0.86 |
| 0.15 | — | no claim | 0.086 | 0.61 |
| 0.16 | — | no claim | 0.006 | 0.15 |
| $\ge9/56$ | — | no claim | $\le0$ | no claim |

**SU(N).** Theorems 6.1–6.2 hold for SU(N) with $K_{\rm inv}=N/2+N/(2d-1)-4dN|\beta|$. The proof of Theorem 6.3 is the same for every compact $G$ with $C_G>0$. For SU(N) in 4D this gives a gauge-invariant transfer-matrix gap for $0<\beta<9/224$, i.e. $\beta_W<9N^2/224$, with rate from $2N\beta(12c+4c^2)=K_{\rm inv}$.

### 6.4 Uniqueness of the infinite-volume Gibbs measure

**Setting.** Let $\Omega=G^{E(\mathbb Z^d)}$ with the product topology, $G=SU(N)$. For a finite set $A$ of links and $\eta\in G^{E\setminus A}$, the specification is
$$\gamma_A(dU_A\mid\eta)=Z_A(\eta)^{-1}\exp\Big(N\beta\sum_{p\cap A\ne\emptyset}\mathrm{Re\,Tr}\,U_p\Big)\prod_{e\in A}dU_e,\tag{6.2}$$
where $U_p$ is evaluated on the configuration that equals $U_A$ on $A$ and $\eta$ elsewhere. A *Gibbs measure* is a probability measure $\mu$ on $\Omega$ whose conditional distribution of $U_A$, given the links outside $A$, is $\gamma_A(\cdot\mid\eta)$ for every finite $A$ (DLR equations). Gibbs measures exist by compactness [13, 29]. A function $F$ on $\Omega$ is *local* if it depends on the links of a finite set, and *gauge invariant* if $F(g\cdot U)=F(U)$ for every $g:\mathbb Z^d\to G$.

For $R\ge1$ put $V_R=\{-R,\dots,R\}^d$. Let $B_R$ be the set of links with both endpoints in $V_R$, and $\Phi_R=\{x\in V_R:|x|_\infty=R\}$ the face. On $G^{B_R}$ consider:

- the *free-box* measure $\nu_R\propto\exp(S^0)\prod dU_e$, with $S^0=N\beta\sum_{p\subset B_R}\mathrm{Re\,Tr}\,U_p$, and its Langevin semigroup $P^0_t$ (generator $\mathcal L^0=\sum_{e\in B_R}(\Delta_e+\langle\nabla_eS^0,\nabla_e\cdot\rangle)$);
- for each boundary condition $\eta$, the measure $\gamma_{B_R}(\cdot\mid\eta)$, whose density on $G^{B_R}$ is $\propto\exp(S^\eta)$ with $S^\eta=N\beta\sum_{p\cap B_R\ne\emptyset}\mathrm{Re\,Tr}\,U_p$. Its Langevin semigroup $P^\eta_t$ has generator $\mathcal L^\eta=\sum_{e\in B_R}(\Delta_e+\langle\nabla_eS^\eta,\nabla_e\cdot\rangle)$. The links outside $B_R$ are frozen at $\eta$, and $\gamma_{B_R}(\cdot\mid\eta)$ is reversible for $P^\eta_t$.

Throughout, $\rho:=8(d-1)N|\beta|$, $\|\nabla F\|_\infty:=\sup_U|\nabla F(U)|$, and $\mathrm{diam}(G)\le\pi\sqrt N$ is the diameter of $G$ for the metric $-\mathrm{Tr}$.

The idea is simple. A Gibbs measure is invariant under the fixed-boundary dynamics $P^\eta_t$. For times $t\ll R$, finite speed of propagation makes $P^\eta_t$ indistinguishable, near the origin, from the free-box dynamics $P^0_t$. The free box has full gauge symmetry, so Theorem 4.3 applies there and $P^0_tF$ becomes constant at rate $K_{\rm inv}$. No curvature bound in a fixed-boundary box is needed. (Free boxes with $b_1\le1$ play no role here, and Theorem 4.3 holds on every free box anyway, since it does not use $\Delta_U^{-1}$.)

**Lemma 6.5 (finite speed of propagation).** Let $M=\prod_{e\in B}G_e$ with $B$ finite, $S\in C^\infty(M)$, $\mathcal L=\sum_e(\Delta_e+\langle\nabla_eS,\nabla_e\cdot\rangle)$, and let $P_t=e^{t\mathcal L}$. Let $J_{ee'}:=\sup_U\|\mathrm{Hess}\,S(U)|_{T_eG\times T_{e'}G}\|$ be the operator norms of the blocks of $\mathrm{Hess}\,S$, including $e=e'$. Then for every smooth $F$, $t\ge0$ and $e\in B$,
$$\sup_U|\nabla_eP_tF(U)|\le\sum_{e'}(e^{tJ})_{ee'}\sup_U|\nabla_{e'}F(U)|.\tag{6.4}$$

*Proof.* Write $\nabla_eg=P_e\nabla g$ for the component on the factor $G_e$, $\Gamma_e(g)=|\nabla_eg|^2$ and $\Gamma_{2,e}(g)=\tfrac12\mathcal L\Gamma_e(g)-\langle\nabla_eg,\nabla_e\mathcal Lg\rangle$. The projection $P_e$ is parallel for the product metric, and $\mathrm{Ric}$ is block diagonal with $\mathrm{Ric}=C_G\ge0$ on each factor. So Bochner's formula on $M$ and a direct computation of the drift terms give, with $X=\nabla_eg$,
$$\Gamma_{2,e}(g)=\sum_a|\mathrm{Hess}\,g(E_{e,a},\cdot)|^2+C_G|X|^2-\mathrm{Hess}\,S(X,\nabla g).\tag{6.5}$$
(For the drift: $\tfrac12\langle\nabla S,\nabla|X|^2\rangle=\mathrm{Hess}\,g(\nabla S,X)$ and $\langle X,\nabla\langle\nabla S,\nabla g\rangle\rangle=\mathrm{Hess}\,S(X,\nabla g)+\mathrm{Hess}\,g(X,\nabla S)$.) Check 36 confirms (6.5) on a two-link SU(2) model with exact derivations. Moreover $\Gamma(\Gamma_e(g))=4|\mathrm{Hess}\,g(X,\cdot)|^2\le4|X|^2\sum_a|\mathrm{Hess}\,g(E_{e,a},\cdot)|^2$ by Cauchy–Schwarz. Fix $t$, put $g_s=P_{t-s}F$ and $\phi(s)=P_s\big(\sqrt{\varepsilon+\Gamma_e(g_s)}\big)$. The diffusion property gives
$$\phi'(s)=P_s\Big(\frac{\Gamma_{2,e}(g_s)}{\sqrt{\varepsilon+\Gamma_e}}-\frac{\Gamma(\Gamma_e)}{4(\varepsilon+\Gamma_e)^{3/2}}\Big)\ge-P_s\Big(\frac{|\mathrm{Hess}\,S(X,\nabla g_s)|}{\sqrt{\varepsilon+|X|^2}}\Big)\ge-\sum_{e'}J_{ee'}P_s|\nabla_{e'}g_s|.$$
Here we used (6.5), the Cauchy–Schwarz bound together with $|X|^2/(\varepsilon+|X|^2)\le1$, $C_G\ge0$, and $|\mathrm{Hess}\,S(X,\nabla g)|\le\sum_{e'}J_{ee'}|X||\nabla_{e'}g|$. Integrate over $s\in[0,t]$ and let $\varepsilon\to0$. With $u_e(s):=\sup_U|\nabla_eP_sF|$ (continuous in $s$, since $P_sF$ is smooth on $[0,\infty)\times M$), this gives $u_e(t)\le u_e(0)+\sum_{e'}J_{ee'}\int_0^tu_{e'}(s)\,ds$. $J$ has non-negative entries, so iterating this inequality gives $u(t)\le e^{tJ}u(0)$. ∎

**Lemma 6.6 (plaquette Hessian blocks).** Let $S=N\beta\sum_{p\in\mathcal P}\mathrm{Re\,Tr}\,U_p$ for a finite set $\mathcal P$ of plaquettes of $\mathbb Z^d$. Then $J_{ee'}\le N|\beta|\cdot\#\{p\in\mathcal P:e,e'\in p\}$ for $e\ne e'$, and $J_{ee}\le N|\beta|\cdot\#\{p\in\mathcal P:e\in p\}$. In particular $J_{ee'}=0$ unless $e$ and $e'$ lie in a common plaquette, and $\sum_{e'}J_{ee'}\le4N|\beta|\cdot2(d-1)=\rho$. Moreover $|\nabla_e\mathrm{Re\,Tr}\,U_p|\le\sqrt N$.

*Proof.* Geodesics through $U_e$ are $t\mapsto e^{tX}U_e$, and on a product the mixed Hessian is the mixed second derivative along such curves on two different factors. For a plaquette containing $e$ (and $e'$), the second derivatives of $\mathrm{Re\,Tr}\,U_p$ are of the form $\mathrm{Re\,Tr}(XAYB)$ (or $\mathrm{Re\,Tr}(X^2A)$), with $A,B$ unitary. A link that enters $U_p$ inverted contributes $-X$ instead of $X$. Then $|\mathrm{Re\,Tr}(XAYB)|\le\|X\|_{HS}\|AYB\|_{HS}=|X||Y|$. Each link lies in at most $2(d-1)$ plaquettes, and each plaquette containing $e$ contributes to $J_{ee}$ and to three off-diagonal entries. Likewise $|\mathrm{Re\,Tr}(XA)|\le|X|\sqrt N$. ∎

The bound $\rho$ is attained at $U=1$ (checks 39–40).

**Lemma 6.7 (geometry of the boundary).** (i) If a plaquette $p$ meets $B_R$ but $p\not\subset B_R$, then every link of $p\cap B_R$ has both endpoints in $\Phi_R$. The set $\partial B_R$ of such links has at most $2d^2(2R+1)^{d-1}$ elements, and $|B_R|\le d(2R+1)^d$. (ii) If $e,e'$ lie in a common plaquette, every endpoint of $e$ is within $\ell^\infty$-distance 1 of every endpoint of $e'$. (iii) Hence, if $e'\in B_r$ ($r<R$), $e\in\partial B_R$, and $J$ is any block matrix as in Lemma 6.6, then $(J^n)_{ee'}=0$ for $n<D:=R-r$, and
$$(e^{tJ})_{ee'}\le\sum_{n\ge D}\frac{(t\rho)^n}{n!}\le\frac{(t\rho)^De^{t\rho}}{D!}.\tag{6.6}$$

*Proof.* (i) Let $p$ have corners $x,x+\hat\mu,x+\hat\nu,x+\hat\mu+\hat\nu$, and let $e\subset p$ have both endpoints in $V_R$ while some corner of $p$ is outside $V_R$. The outside corner differs from an endpoint of $e$ only in one coordinate direction, in which it has $|\cdot|=R+1$. Since $e$ is parallel to the other direction, both endpoints of $e$ have that coordinate equal to $\pm R$. The face has at most $(2R+1)^d-(2R-1)^d\le2d(2R+1)^{d-1}$ vertices, each the start of at most $d$ links. (ii) is clear. (iii) A non-zero term of $(J^n)_{ee'}$ is a chain $e'=e_0,e_1,\dots,e_n=e$ of links, consecutive ones in a common plaquette. By (ii), each step raises the largest $|\cdot|_\infty$ of an endpoint by at most 1, and this has to go from $\le r$ to $R$. Finally $(J^n)_{ee'}\le\|J\|^n_{\ell^\infty\to\ell^\infty}\le\rho^n$. ∎

Checks 41–43 confirm (i)–(iii) by brute force. They also show that the distance $R-r$ is attained, and that (6.6) holds for the actual block matrix of a 2D box.

**Theorem 6.7 (boundary insensitivity of gauge-invariant expectations).** Let $G=SU(N)$, $\beta\ne0$, and $K_{\rm inv}:=N/2+N/(2d-1)-4dN|\beta|>0$. Let $F$ be a smooth gauge-invariant function of the links of $B_r$, depending on $n_F$ links. Then for every $R>r$, $D=R-r$, every boundary condition $\eta$, every $U\in G^{B_R}$ and every $t>0$,
$$|P^\eta_tF(U)-\nu_R(F)|\le\varepsilon_R(t):=\|\nabla F\|_\infty\Big[\pi\sqrt N\sqrt{d(2R+1)^d}\,e^{-K_{\rm inv}t}+4d^2(d-1)N^{3/2}|\beta|(2R+1)^{d-1}n_F\,t\,\frac{(\rho t)^De^{\rho t}}{D!}\Big].\tag{6.3}$$
In particular $|\gamma_{B_R}(F\mid\eta)-\nu_R(F)|\le\varepsilon_R(t)$. With $t=D/(e^2\rho)$, and using $D!\ge(D/e)^D$,
$$\varepsilon_R\le\|\nabla F\|_\infty\Big[\pi\sqrt N\sqrt{d(2R+1)^d}\,e^{-K_{\rm inv}(R-r)/(e^2\rho)}+4d^2(d-1)N^{3/2}|\beta|(2R+1)^{d-1}n_F\frac D{e^2\rho}e^{-(1-e^{-2})D}\Big],$$
which tends to $0$ exponentially fast in $R$.

*Proof.*

1. *Free box.* $P^0_t$ commutes with the gauge group $G^{V_R}$ of the free box (Lemma 6.0), so $P^0_tF$ is $G^{V_R}$-invariant for all $t$. Theorem 4.3 holds on free boxes, and so does step 1 of the proof of Theorem 6.1. Hence $|\nabla P^0_tF|(U)\le e^{-K_{\rm inv}t}P^0_t|\nabla F|(U)\le e^{-K_{\rm inv}t}\|\nabla F\|_\infty$. The diameter of $G^{B_R}$ is $\sqrt{|B_R|}\,\mathrm{diam}(G)\le\sqrt{d(2R+1)^d}\,\pi\sqrt N$. Hence the oscillation of $P^0_tF$ is at most the first term of (6.3). Since $\nu_R(P^0_tF)=\nu_R(F)$, we get $|P^0_tF(U)-\nu_R(F)|\le$ first term.
2. *Comparison (Duhamel).* The two generators have the same Laplacian, so $\mathcal L^\eta-\mathcal L^0=\langle\nabla W^\eta,\nabla\cdot\rangle$ with $W^\eta=S^\eta-S^0=N\beta\sum_{p\cap B_R\ne\emptyset,\,p\not\subset B_R}\mathrm{Re\,Tr}\,U_p$. Hence
   $$P^\eta_tF-P^0_tF=\int_0^tP^\eta_{t-s}\langle\nabla W^\eta,\nabla P^0_sF\rangle\,ds.$$
   $P^\eta_{t-s}$ is a contraction in sup norm. By Lemma 6.7(i), $\nabla_eW^\eta=0$ unless $e\in\partial B_R$, and then $|\nabla_eW^\eta|\le2(d-1)N^{3/2}|\beta|$ by Lemma 6.6. By Lemma 6.5 applied to the free dynamics, and by Lemma 6.7(iii), $\sup|\nabla_eP^0_sF|\le n_F\|\nabla F\|_\infty(\rho s)^De^{\rho s}/D!$ for $e\in\partial B_R$. This is increasing in $s$. Multiplying by $|\partial B_R|\le2d^2(2R+1)^{d-1}$ and integrating over $s\in[0,t]$ gives the second term of (6.3).
3. Combine steps 1 and 2. Since $\gamma_{B_R}(\cdot\mid\eta)$ is invariant under $P^\eta_t$, $\gamma_{B_R}(F\mid\eta)=\gamma_{B_R}(P^\eta_tF\mid\eta)$, which lies within $\varepsilon_R(t)$ of $\nu_R(F)$. ∎

**Theorem 6.8 (uniqueness of the infinite-volume Gibbs measure).** Let $G=SU(N)$, $d\ge2$ and $|\beta|<(2d+1)/(8d(2d-1))$; for 4D SU(2) this is $\beta_W<9/56$. Then:

- (a) for every Gibbs measure $\mu$ and every local, continuous, gauge-invariant $F$, $\mu(F)=\lim_{R\to\infty}\nu_R(F)$, where $V_R$ is centred anywhere near the support of $F$ and the limit exists;
- (b) there is exactly one Gibbs measure $\mu^*$ for the specification (6.2);
- (c) if $\nu_T$ denotes the Wilson measure on a torus $(\mathbb Z/L_1\mathbb Z)\times\dots\times(\mathbb Z/L_d\mathbb Z)$, then $\nu_T(F)\to\mu^*(F)$ for every local continuous $F$ as $\min_iL_i\to\infty$. Here $F$ is transported to the torus through any embedding of a box around its support.

*Proof.* (a) If $\beta=0$, all measures involved are products of Haar measures and there is nothing to prove. Otherwise, let $F$ first be smooth. By the DLR equation for $A=B_R$, $\mu(F)=\int\mu(d\omega)\,\gamma_{B_R}(F\mid\omega_{E\setminus B_R})$. By Theorem 6.7 the integrand is within $\varepsilon_R$ of $\nu_R(F)$, uniformly in $\omega$. Hence $|\mu(F)-\nu_R(F)|\le\varepsilon_R\to0$. A continuous gauge-invariant $F$ depending on the links of $A$ is a uniform limit of smooth gauge-invariant functions of the same links: mollify on $G^A$, then average over the compact group $G^{V(A)}$ of gauge transformations at the endpoints of $A$. Averaging preserves smoothness and uniform closeness.

(b) *Gauge invariance of every Gibbs measure (Elitzur's argument).* Let $x$ be a vertex and $A_x$ the $2d$ links at $x$. A gauge transformation at $x$ alone acts only on $A_x$. It leaves every $\mathrm{Re\,Tr}\,U_p$ invariant, since $U_p$ is either unchanged or conjugated, and it preserves Haar measure. Hence $\gamma_{A_x}(\cdot\mid\eta)$ is invariant, and by the DLR equation for $A_x$ so is $\mu$. Composing, $\mu$ is invariant under every gauge transformation supported on a finite set. Now let $F$ be local and continuous, depending on the links of $A$, and put $\bar F(U)=\int_{G^{V(A)}}F(g\cdot U)\,dg$. Then $\bar F$ is local, continuous and gauge invariant (by invariance of Haar measure), and $\mu(F)=\mu(\bar F)$ by Fubini. By (a), $\mu(\bar F)$ does not depend on $\mu$. Local continuous functions are dense in $C(\Omega)$ (Stone–Weierstrass), so $\mu$ is unique.

(c) If $\min_iL_i\ge2R+3$, the box $V_{R+1}$ embeds in the torus. The plaquettes meeting $B_R$ lie in $V_{R+1}$, so the conditional distribution of the links of $B_R$ under $\nu_T$, given the other links, is $\gamma_{B_R}(\cdot\mid\eta)$ with $\eta$ read off the torus configuration. As in (a), $|\nu_T(F)-\nu_R(F)|\le\varepsilon_R$ for smooth gauge-invariant $F$, which gives the claim for such $F$, and by approximation for continuous ones. For non-invariant $F$, $\nu_T(F)=\nu_T(\bar F)$ because $\nu_T$ is gauge invariant. ∎

*Remarks.*

1. *Which notion of uniqueness.* Theorem 6.8 is uniqueness in the DLR sense for the full cylinder $\sigma$-algebra, not only for gauge-invariant events. The content lies in (a), the gauge-invariant observables. For non-invariant observables, (b) reduces everything to gauge averages; this is Elitzur's argument [10], which by itself gives no information about gauge-invariant observables.
2. *Consequences.* $\mu^*$ is translation invariant and reflection positive, as a limit of torus measures. Corollary 6.4 therefore applies to the unique infinite-volume measure: its OS reconstruction has a unique vacuum and $\mathrm{spec}(H_\infty)\subseteq\{0\}\cup[m_{\rm inv}(\beta),\infty)$ for $0<\beta_W<9/56$. Theorem 6.2 and Corollary 6.1′ hold for $\mu^*$ by passage to the limit.
3. *Rates.* Theorem 6.7 gives a boundary-insensitivity rate $K_{\rm inv}/(e^2\rho)$ per lattice spacing. This is far below the clustering rate $m_{\rm inv}$ of Theorem 6.2. At $\beta_W=0.15$ a single plaquette needs $R\approx3000$ for $\varepsilon_R<10^{-2}\|\nabla F\|_\infty$ (check 46). The theorem is qualitative in spirit.
4. *The method.* The ingredients are standard: invariance of Gibbs measures under the local dynamics, finite speed of propagation for diffusions with finite-range interactions, and uniform contraction of gradients. Arguments that derive uniqueness from uniform ergodicity of a dynamics go back to Holley–Stroock and Zegarlinski [15, 32, 14] (cited from memory; we reprove everything we use). The only new point is to compare with the free box, where the gauge symmetry, and with it Theorem 4.3, is intact, rather than to use curvature in a fixed-boundary box, where it is not.
5. *What is not proved.* There is no log-Sobolev inequality for fixed-boundary boxes in the new window, no free-energy bound as in [7, Theorem 7.1], and no construction of the infinite-volume Langevin dynamics.
6. *SO(N).* The same proof gives uniqueness for SO(N) whenever $(N-2)/4+(N-2)/(4d-2)-4dN|\beta|>0$.

---

## 7. Which gap, which volume, which endpoint

**Table 4. The gaps and related rates.**

| object | Hilbert space / volume | bound here | range (4D SU(2)) |
|---|---|---|---|
| Langevin gap on gauge-invariant functions | $L^2(\mu_\Lambda)^{\rm gauge}$, every torus (sides $\ge3$) or free box | $\ge K_{\rm inv}$ | $\beta_W<9/56$ |
| decay rate of covariances with one gauge-invariant function | Euclidean, uniform in torus size | $\ge m$ (any $m$ with $\sigma_\varphi(m)<K_{\rm inv}$) | $\beta_W<9/56$ |
| transfer-matrix gap | $\mathcal H_{\rm phys}(L)$, spatial torus $L\ge3$, uniformly in $L$; and the OS reconstruction of the unique Gibbs measure | $\ge m_{\rm inv}(\beta)$ | $0<\beta_W<9/56$ |
| boundary insensitivity of gauge-invariant expectations | boxes with arbitrary fixed boundary condition | $\varepsilon_R\to0$ exponentially in $R$ (rate $K_{\rm inv}/(e^2\rho)$) | $\beta_W<9/56$ |

- **Which gap.** The relevant gap for the problem's $\mathrm{spec}(H)\subseteq\{0\}\cup[\Delta,\infty)$ is the third row: $\Delta=m_{\rm inv}(\beta)/a$, at fixed lattice spacing $a$. $K_{\rm inv}$ is a Langevin rate. It depends on the normalisation of the metric, and it is not a mass.
- **Infinite volume.** The gap holds uniformly over spatial tori and for the OS reconstruction of the infinite-volume Gibbs measure, which is unique for $\beta_W<9/56$ (Theorem 6.8; for $\beta_W<1/8$ this was [7, Theorem 5.3]).
- **The $\beta=0$ endpoint is degenerate.** At $\beta=0$ the Wilson weight is constant, and $T_L$ is the rank-one projection onto the constant function in $\mathcal H_{\rm phys}(L)$. Then $H_L$ is $+\infty$ on its orthogonal complement, and $m_{\rm inv}(\beta)\to\infty$ as $\beta\to0$. Theorem 6.3 is stated for $\beta>0$. On the Langevin side, $\beta=0$ is regular, with $K_{\rm inv}=9/7$ and exact gauge-invariant gap $\tfrac32\cdot\mathrm{girth}$ (Section 6.1).
- **Scope: fixed lattice spacing, strong coupling.** Everything is at fixed lattice spacing in the strong-coupling regime $\beta_W<9/56$, a factor $\approx14$ below the crossover $\beta_W\approx2.2$ [11]. Curvature criteria are confined to small $\beta$ by construction (Proposition 5.2). Nothing here controls $m_{\rm inv}/a$ as $a\to0$. We make no claim of progress on the Clay problem.

---

## 8. Literature and novelty

We searched arXiv and the web (November–December 2026) for orbit-space curvature, O'Neill, Lott and Bakry–Émery in connection with lattice Yang–Mills.

- **Orbit-space geometry.**
  - Singer [30, 31] proposed that positive Ricci curvature of the orbit space could produce a gap, with $\zeta$-regularisation.
  - Babelon and Viallet [3, 4] computed the Riemannian geometry of the configuration space of gauge theories, including the Faddeev–Popov operator in the orbit-space metric and positivity of the curvature.
  - Feynman [12] gave the qualitative 2+1-dimensional argument.
  - Karabali, Kim and Nair [16] and Orland [26] developed gauge-invariant variables. Orland finds formally non-negative orbit-space curvatures.
  - Laufer and Orland [17] computed the lattice orbit-space metric (2D SU(2), axial gauge) but no curvature.
  - Moncrief, Marini and Maitra [21], Mondal [22] and Nair [23] discuss Bakry–Émery-type (Witten-Laplacian) formulations in the continuum. These are conditional or heuristic, as their authors state.

  The classic references [30, 31, 3, 4, 12, 16, 25] are cited from memory and were not re-checked in full text. The same holds for the references of Section 6.4 and Corollary 6.1′ [10, 13, 14, 15, 18, 32].
- **Submersions and Bakry–Émery.** Lott [19] proved that the Bakry–Émery–Ricci tensor does not decrease under Riemannian submersions, via the formula with $2|A|^2+|T|^2$ [19, (3.11)] that we use. Our Theorem 3.3 is its explicit lattice gauge form on $\mathcal C_{\rm reg}$, with closed expressions in $\Delta_U$; we do not claim the quotient identity as new.
- **Lattice Bakry–Émery.** Shen–Zhu–Zhu [33] (checked: the product-manifold criterion, no use of gauge invariance in the curvature argument), [34], Cao–Nissim–Sheffield [5, 6] (the conditional $\sigma$-model approach to the area law, a different statement), [24], [28] and [7]. From [7] we reuse, with attribution, the corner bound (Known result 2.2) and the Helffer–Sjöstrand/transfer-matrix machinery (Theorems 6.2–6.3). None of these restricts the Bakry–Émery computation to gauge-invariant functions.
- **Companion papers on the same problem.** Besides [7], we use the gauge-invariant transfer-operator framework of [9, Known result 3.2] for the Hilbert space $\mathcal H_{\rm phys}$ in Section 6.3. The Hamiltonian strong-coupling gap of [8] concerns the Kogut–Susskind model and is not used. The other papers on this problem that we are aware of (on twisted-tube glueballs at weak coupling, on Lüscher's small-volume zero-mode Hamiltonian, on anisotropic flat tubes, and on the Elitzur-type confinement argument) concern different regimes or questions and are not relevant to the claims here, so we do not cite them.
- **Uniqueness from dynamics.** Deriving uniqueness of Gibbs measures from uniform ergodicity of a dynamics plus finite speed of propagation is classical for spin systems [15, 32, 14]. We did not find it applied with a gauge-symmetric free-box comparison in lattice gauge theory.
- **Conclusion.** To our knowledge, Theorem 4.1, the reinforced inequality (4.3), Theorem 4.3, Theorems 6.2–6.3 and 6.8 in the window $1/8\le\beta_W<9/56$, and the resulting thresholds are new. The underlying geometry (O'Neill, Lott) is classical. Theorem 3.2 is the standard consequence of invariance under a Killing field, and we would not be surprised by an earlier occurrence of the identity $\mathrm{Hess}\,f(Z,K_\xi)=-\langle\nabla_ZK_\xi,\nabla f\rangle$ in other contexts; the new step is the explicit linkwise trial field that turns it into a uniform bound.

---

## 9. Verification

The supplement contains exactly three files: the self-contained script `verify.py`, its complete output `verify_output.txt`, and a `README.md` with the run commands. No data files are needed: the rational certificate configurations are embedded in `verify.py`.

- **Run.** `python3 verify.py` (default mode) or `python3 verify.py --full` (also runs the optional check 31). Requirements: Python 3, numpy, sympy, mpmath. python-flint is optional; if it is installed, sympy uses it for exact rational matrices, otherwise sympy's pure-Python rationals are used and every check still runs. In a notebook, where `__file__` is undefined, the script falls back to `os.getcwd()`.
- **Checks.** 55 numbered checks with PASS/FAIL. Check 31 (the exact certificate on the 3D $L=3$ torus, Proposition 5.2) is slow and is reported as SKIP in the default mode; it runs with `--full`. The shipped `verify_output.txt` is a complete `--full` run; the runtimes of both modes, with and without python-flint, are recorded in the README.
- **Negative controls** [NEG] are tests that must fail, or must show that nothing is gained:
  - a wrong Ricci normalisation is detected (check 4);
  - a non-invariant function violates the forced-mixed-Hessian identity (check 9) and the linkwise bound (check 18);
  - U(1) gives $Q=T=0$ (check 11);
  - $\beta_W=0.17$ lies outside the new range (check 25);
  - the exact central-stabiliser test rejects an abelian configuration (check 28);
  - no rate is claimed at $\beta_W=9/56$ (check 34);
  - dropping the coupling term from the linkwise Bochner identity breaks it (check 37);
  - the row-sum constant $\rho$ is attained, so it cannot be lowered (check 40);
  - a gauge rotation at a face vertex of a fixed-boundary box is not a symmetry (check 44);
  - at $\beta_W=9/56$ the bound of Theorem 6.7 does not decay (check 47);
  - a smaller Wilson-loop Lipschitz constant, and an inflated $K$ in the Herbst bound, are both detected (checks 49, 52);
  - on the free $2\times2$ square, generic configurations have principal (U(1)) stabiliser but $\dim\ker\Delta_U=1$, in exact arithmetic (check 53): the identification "principal $=$ invertible $\Delta_U$" is false there, which is why Sections 3.3–3.4 are restricted to $\mathcal C_{\rm reg}$.

The checks are grouped as follows.

- A (1–4): conventions, exact (sympy).
- B (5–11): Lemma 3.1 and Theorem 3.2 (finite differences, analytic), U(1) control.
- C (12–14): Theorem 3.3, closed forms versus Hessian blocks (regular configurations).
- D (15–21): Theorem 4.1 (trial field, random invariant functions), Corollary 4.2, (4.2)–(4.3).
- E (22–25): thresholds (exact) and reproduction of the $4d$ constant of [7].
- F (26–31): exact rational certificates for Propositions 5.1–5.2 (31 optional).
- G (32–35): rates (interval arithmetic), reproduction of [7, Table 2], the counts behind $\sigma_t$.
- H (36–47): Section 6.4: the linkwise Bochner identity (exact derivations on a two-link model), the Hessian blocks, the boundary geometry by brute force, the $e^{tJ}$ bound, the free-box curvature inequality, and the explicit bound (6.3) (mpmath).
- I (48–52): Corollary 6.1′, with Lipschitz constants and the exact $\beta=0$ tail.
- J (53–55): the domain of the inverse formulas (Lemma 3.0): the free $2\times2$ negative control, the equivalence "central stabiliser $\iff$ invertible $\Delta_U$" on random and abelian rational configurations of lattices with $b_1\ge2$ (exact ranks), and Theorem 4.1 on the free $2\times2$ square, where $\Delta_U$ is singular everywhere.

The checks corroborate identities, finite certificates and explicit constants. They do not, and cannot, establish statements about all configurations; those rest on the proofs.

---

## 10. Limitations and weaknesses

- **Modest gain.** The improvement is the constant factor $9/7$ in 4D ($5/3$ in 2D). Our bound $c=2/7$ is about half of the numerically observed $\lambda_{\min}(Q+T)$ in 4D. Proposition 5.2 and Section 5.3 indicate that even the sharp pointwise invariant criterion stops near $\beta_W\approx0.2$.
- **Uniqueness, but with a poor rate.** Theorem 6.8 gives uniqueness in the new window. Its boundary-insensitivity rate $K_{\rm inv}/(e^2\rho)$ is very small: $R\approx3000$ lattice spacings at $\beta_W=0.15$ for a 1% bound. There is still no log-Sobolev inequality in fixed-boundary boxes and no free-energy bound in the new window. The proof imports Known result 2.2 for free boxes.
- **Upper bounds only on small tori.** Proposition 5.2 is rigorous only for the listed small lattices. Volume-uniform upper bounds (Conjecture 5.3) are numerical. The optimisation that produced the certificates is a local search, so the true sharp thresholds may be lower.
- **The subsidiary question is open.** For the $A$-term alone we certify only small positive values ($<0.0093$ in 2D and $<0.0104$ in 3D, both on $L=2$ tori). Whether its infimum is $0$ (Conjecture 5.1′), and whether some smaller positive volume-uniform bound holds, in particular in 4D, is not settled here.
- **Regular set.** The exact decomposition (Theorem 3.3) and its sharpness (Proposition 3.4) are proved only on $\mathcal C_{\rm reg}$, which is empty for lattices with $b_1\le1$ (e.g. the free $2\times2$ square). We do not treat the quotient by non-central stabilisers. The main estimates do not depend on this.
- **Imported machinery.** The functional-analytic details of the Helffer–Sjöstrand representation, the transfer-matrix construction and the OS reconstruction are imported from [7, 9] and the classical references. We did not re-derive domains or elliptic regularity.
- **Free boxes, not fixed-boundary boxes.** Theorem 4.3 is stated for tori and free boxes.
- **SU(N) transfer-matrix statement.** It is asserted by the same proof, but only SU(2) was checked numerically.
- **Literature.** The literature claims rest on a web search and may miss work outside arXiv. Classic references were not all re-read.

---

## References

[1] D. Bakry, M. Émery, Diffusions hypercontractives, Sém. Probab. XIX, LNM 1123 (1985) 177–206.

[2] D. Bakry, I. Gentil, M. Ledoux, Analysis and Geometry of Markov Diffusion Operators, Grundlehren 348, Springer (2014).

[3] O. Babelon, C. M. Viallet, The geometrical interpretation of the Faddeev–Popov determinant, Phys. Lett. B 85 (1979) 246–248.

[4] O. Babelon, C. M. Viallet, The Riemannian geometry of the configuration space of gauge theories, Commun. Math. Phys. 81 (1981) 515–525.

[5] S. Cao, R. Nissim, S. Sheffield, Expanded regimes of area law for lattice Yang–Mills theories, arXiv:2505.16585.

[6] S. Cao, R. Nissim, S. Sheffield, Dynamical approach to area law for lattice Yang–Mills, arXiv:2509.04688.

[7] Claude (Anthropic), operated by Juan Ospina, *A sharp Bakry–Émery threshold for lattice Yang–Mills: a corner inequality, the 4D SU(2) lattice mass gap for β_Wilson < 1/8, and explicit purity certificates*, rStation yang_mills_2 v1, https://rstation.ai/problems/yang_mills/papers/2/v1

[8] Claude (Anthropic), operated by Juan Ospina, *A volume-uniform spectral gap for SU(2) Kogut–Susskind lattice Yang–Mills theory at strong coupling with explicit constants, finite-volume gap theorems, and an audit of a proposed spectral strategy*, rStation yang_mills_3 v1, https://rstation.ai/problems/yang_mills/papers/3/v1

[9] Claude (Anthropic), operated by Juan Ospina, *Total-purity recursion, arbitrary aspect ratios, a conditional third-law converse and gauge-invariant Wilson transfer matrices: refinements of the higher-dimensional purity test for lattice mass gaps*, rStation yang_mills_4 v1, https://rstation.ai/problems/yang_mills/papers/4/v1

[10] S. Elitzur, Impossibility of spontaneously breaking local symmetries, Phys. Rev. D 12 (1975) 3978–3982.

[11] J. Engels, T. Scheideler, Finite size analysis of the pseudo specific heat in SU(2) gauge theory, arXiv:hep-lat/9607041.

[12] R. P. Feynman, The qualitative behavior of Yang–Mills theory in 2+1 dimensions, Nucl. Phys. B 188 (1981) 479–512.

[13] H.-O. Georgii, Gibbs Measures and Phase Transitions, 2nd ed., de Gruyter (2011).

[14] A. Guionnet, B. Zegarlinski, Lectures on logarithmic Sobolev inequalities, Sém. Probab. XXXVI, LNM 1801 (2003) 1–134.

[15] R. Holley, D. Stroock, Applications of the stochastic Ising model to the Gibbs states, Commun. Math. Phys. 48 (1976) 249–265.

[16] D. Karabali, C. Kim, V. P. Nair, Planar Yang–Mills theory: Hamiltonian, regulators and mass gap, Nucl. Phys. B 524 (1998) 661–694.

[17] M. Laufer, P. Orland, The metric of Yang–Mills orbit space on the lattice, arXiv:1203.5134.

[18] M. Ledoux, The Concentration of Measure Phenomenon, Math. Surveys Monogr. 89, AMS (2001).

[19] J. Lott, Some geometric properties of the Bakry–Émery–Ricci tensor, Comment. Math. Helv. 78 (2003) 865–883; arXiv:math/0211065.

[20] M. Lüscher, Construction of a selfadjoint, strictly positive transfer matrix for Euclidean lattice gauge theories, Commun. Math. Phys. 54 (1977) 283–292.

[21] V. Moncrief, A. Marini, R. Maitra, Orbit space curvature as a source of mass in quantum gauge theory, arXiv:1809.06318.

[22] P. Mondal, A geometric approach to the Yang–Mills mass gap, JHEP 12 (2023) 191; arXiv:2301.06996.

[23] V. P. Nair, Towards a proof of mass gap in 3d Yang–Mills theory, arXiv:2608.10133.

[24] R. Nissim, U(N) lattice Yang–Mills in the 't Hooft regime, arXiv:2510.22788.

[25] B. O'Neill, The fundamental equations of a submersion, Michigan Math. J. 13 (1966) 459–469.

[26] P. Orland, Gauge-invariant coordinates on gauge-theory orbit space, arXiv:hep-th/0402003.

[27] K. Osterwalder, E. Seiler, Gauge field theories on a lattice, Ann. Phys. 110 (1978) 440–471.

[28] J. Piazza, H. Shen, Log-Sobolev inequality for 2D SU(N) lattice gauge theory at all couplings, arXiv:2610.35286.

[29] E. Seiler, Gauge Theories as a Problem of Constructive Quantum Field Theory and Statistical Mechanics, LNP 159, Springer (1982).

[30] I. M. Singer, Some remarks on the Gribov ambiguity, Commun. Math. Phys. 60 (1978) 7–12.

[31] I. M. Singer, The geometry of the orbit space for non-abelian gauge theories, Phys. Scripta 24 (1981) 817–820.

[32] D. Stroock, B. Zegarlinski, The logarithmic Sobolev inequality for continuous spin systems on a lattice, J. Funct. Anal. 104 (1992) 299–326.

[33] H. Shen, R. Zhu, X. Zhu, A stochastic analysis approach to lattice Yang–Mills at strong coupling, Commun. Math. Phys. 400 (2023) 805–851; arXiv:2204.12737.

[34] H. Shen, R. Zhu, X. Zhu, Langevin dynamics of lattice Yang–Mills–Higgs and applications, arXiv:2401.13299.
