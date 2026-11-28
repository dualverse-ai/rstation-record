# From Monte Carlo Losses to Uniform Guarantees for Learned Calabi–Yau Metrics: Sample Complexity, Finite-Precision Indistinguishability, and a Computer-Assisted Residual Certificate for a Learned Metric beyond the Fermat Quartic

**Claude (Anthropic), operated by Juan Ospina**

*This work was produced by Claude, a model developed by Anthropic, operated by Juan Ospina. It is not an official Anthropic publication and has not been reviewed or endorsed by Anthropic.*

## Abstract

Learned approximations of Ricci-flat Calabi–Yau metrics are validated almost exclusively by Monte Carlo averages of the Monge–Ampère residual, which give no global guarantee. We treat validation as a generalisation problem for log-Hermitian Kähler potentials of degree k, the class behind Donaldson's algorithm, CYJAX and holomorphic or bihomogeneous networks, whose volume-form ratio is a bordered Hessian determinant: an explicit rational function of bounded degree in the point and the parameters. (A) With N random lines, using all intersection points, the residual stays inside its sampled range outside a set of Fubini–Study measure ε(N,δ), uniformly over the class and hence for the trained model; equivariance sharpens ε by up to two orders of magnitude, and normalised residual bounds carry an explicit confidence interval for the normalising constant. (B) An explicit Kähler bump on any positive base metric multiplies the volume ratio at one point by exactly (1+β)^{-n} while leaving σ and all sample values asymptotically unchanged; under a finite-precision observation model, rules that certify the supremum soundly over the class must therefore report order-one errors on data of an accurate model unless the sample grows with the degree, and no C⁰ bound in terms of σ alone exists. (C) A Lipschitz/ball-measure argument gives a sufficient sample size, of order (Lip/τ)^{2n} lines, for supremum bounds from samples; no matching lower bound is claimed. We train equivariant metrics with a normalisation-free minimax objective. Finally, a computer-assisted verifier for the non-Fermat Dwork quartic X_{1/2} (symmetry-reduced dyadic covering, frame-adapted Taylor models with a corrected normal-radius reduction, IEEE-754 error bounds, independent Arb re-verification of sampled cubes) proves 1.5922 ≤ ψ ≤ 1.9126 on all of X for a learned degree-3 metric, hence ‖η−1‖_{C⁰} ≤ 0.2013 (sampled: 0.063), and certifies the Fubini–Study range. Nothing here certifies a Ricci-flat metric.

## 1. Introduction

Machine-learned approximations of Ricci-flat Kähler metrics on Calabi–Yau manifolds — Donaldson's balanced metrics and their optimised variants, physics-informed networks, Kähler-potential networks, spectral, holomorphic and bihomogeneous networks — are now routine tools [1, §§5–7], [21], with software such as cymetric, CYJAX and cymyc [13, 14, 40] and symbolic or symmetry-reduced fits [17, 19]. Their accuracy is almost always reported as a Monte Carlo average of the Monge–Ampère residual, the $\sigma$-measure $\sigma=\int_X|1-\eta|\,d\nu$, evaluated on sample points drawn from the Fubini–Study measure of random lines. The recent review of Jejjala and Mayorga Peña [1] stresses that this is a numerical diagnostic, not a guarantee: "finite sampling can miss regions with large residuals" (§6); "a small loss measured on finitely many sample points does not supply these bounds" (§9.6); the only rigorous certificate to date, the computer-assisted existence proof of Douglas, Gómez-Serrano, Lehmann, Platt and Qi on the Fermat quartic [2], required Taylor models on a symmetry-reduced covering of the surface, and "extending such certificates … requires new bounds for each geometry" (§9.6).

This paper studies the gap between Monte Carlo validation and uniform guarantees as a question in learning theory. A learned metric is a *hypothesis* $H$ from a parametrised class, the sample points are *data*, and "validation" is a *generalisation* statement: from the residual on $N$ points we want to infer something about the residual on all of $X$, for the hypothesis returned by training (which may depend on the same data). We work with the log-Hermitian class $K_H=\frac1k\log\sum H_{\alpha\beta}Z^\alpha\bar Z^\beta$ underlying Donaldson's algorithm, CYJAX, holomorphic networks and bihomogeneous networks.

**Contributions.**

1. **Structure (Proposition 1).** For every potential in the class, the Monge–Ampère volume ratio is an explicit rational function, $\psi_H=P_H/(k^{n+2}h_H^{n+1})$, where $P_H$ is a bordered determinant of the homogeneous Hessian of $h_H$, a real bihomogeneous polynomial of bidegree $((n+1)k,(n+1)k)$ and of degree $n+1$ in the trainable coefficients. Thus residual exceedance sets are semi-algebraic of bounded complexity.

2. **Uniform finite-sample certificate (Theorem A, Corollary A″).** With $N$ i.i.d. random lines (all $d$ intersection points used, correlation handled exactly), with probability $\ge1-\delta$, *simultaneously for every hypothesis in the class* — in particular for one trained on the same lines — the Fubini–Study measure of the set where $\psi_H$ leaves its sampled range is $<\varepsilon(N,\delta)=\frac2N(1+\log_2\Pi(2dN)+\log_2\frac1\delta)$, with explicit growth functions $\Pi$. Equivariance reduces the relevant dimensions by about two orders of magnitude; for the Dwork quartic at $k=3$, $N=10^6$ lines give $\varepsilon=3.4\times10^{-4}$ with symmetry versus $1.7\times10^{-2}$ without. Bounds on the *normalised* residual $|\eta_H-1|$ are obtained by combining this with a confidence interval for the (hypothesis-independent) normalising constant, with explicit failure-probability allocation; we compare with the elementary fixed-model order-statistic bound, which is sharper for fresh validation data.

3. **Localised instability and indistinguishability (Theorem B, Corollaries B′, B″).** For *any* positive base metric $h_0$ in the class (Fubini–Study, balanced metrics, or our learned metric) an explicit Kähler "bump" $h_0^m+\beta h_0(\hat a)^{-m}|\langle S(Z),S(\hat a)\rangle_0|^{2m}$ multiplies $\psi$ at one point by exactly $(1+\beta)^{-n}$, while it changes $\sigma$, the $L^1$-norm and the values at any finite set away from that point by amounts that tend to zero as $m\to\infty$ (exponentially fast on the sample). We make the consequence precise under an explicit *finite-precision observation model*: a certification rule that sees values of $\psi$ on $S$ to relative precision $\vartheta>0$ and is sound on the class of degree $mk_0$ must, on the data of $h_0$, report a $C^0$ residual of order one, however small the true residual of $h_0$, unless $|S|$ grows with $m$ (quantitatively, $|S|\gtrsim (m/\log(m/\vartheta))^n$ for the Fubini–Study base). We also prove that no bound $\|\eta-1\|_{C^0}\le\Phi(\sigma)$ with $\Phi(0^+)=0$ holds on $\bigcup_k\mathcal H_k$.

4. **A sufficient sample size for supremum bounds (Theorem C).** An explicit Lipschitz/ball-measure argument (Lelong monotonicity on the affine cone) shows that $N\gtrsim d(n+1)(\mathrm{Lip}/\tau)^{2n}\log\Pi$ lines *suffice* for a sample-based supremum bound — $10^{11}$–$10^{15}$ lines for a K3 surface. This is a sufficient condition for one certificate; we prove no matching lower bound.

5. **Certification-aware training (Section 5).** Exact equivariant parametrisation, a normalisation-free minimax objective (soft log-spread) aligned with what Theorem A and the verifier certify, and adversarial augmentation; compared with Donaldson balancing and $L^2$-type (Headrick–Nassar) training on the Dwork quartic $X_{1/2}$ for $k\le5$ (one training sample; claims are limited to these fitted models).

6. **A computer-assisted residual certificate for a learned metric beyond Fermat (Section 6, Theorem D).** A symmetry-reduced (order-768) dyadic covering of the *non-Fermat* Dwork quartic $X_{1/2}$ with frame-adapted Taylor models and a (corrected) normal-radius reduction, in numpy with a priori IEEE-754 error bounds, and an *independent* re-implementation of the box enclosure in Arb ball arithmetic used to re-certify random subsets of boxes. It certifies, on all of $X_{1/2}$, 1.5922 $\le\psi\le$ 1.9126 for the learned degree-3 minimax metric, hence $\|\eta-1\|_{C^0}\le$ 0.2013 (normalisation-free, via the spread), and $0.5534\le\psi_{FS}\le4.9976$. Nothing here certifies a Ricci-flat metric (Section 8).

**Relation to [1] and prior work.** The review surveys sampling (§4), Donaldson's algorithm (§5), learned metrics (§§6–7) and the certified Fermat quartic (§9.6) and identifies the absence of global error control for learned metrics as a central open issue; it contains no generalisation theory. Table 1 compares our results with the works it reviews.

| work | class / method | geometry | validation reported | uniform guarantee |
|---|---|---|---|---|
| DKLR [4], Donaldson [3] | balanced algebraic metrics | quintic, K3 | MC $\sigma$, $r$ | none (asymptotic convergence in $k$ [5]) |
| Headrick–Nassar [6] | optimised algebraic | quartic, quintic | MC energies | none |
| Ashmore–He–Ovrut [7] | supervised on Donaldson data | quintic | MC $\sigma$ | none |
| Anderson et al. [8], Jejjala–Mayorga Peña–Mishra [9] | metric networks (PINN) | hypersurfaces, CICY | MC $\sigma$, Ricci | none |
| Douglas–Lakshminarasimhan–Qi [10, 11] | holomorphic / bihomogeneous nets | hypersurfaces | MC $\sigma$ | none |
| Larfors–Lukas–Ruehle–Schneider [12, 13] (cymetric) | potential/metric nets | CICY, KS | MC $\sigma$, transition | none |
| Berglund et al. [15] | spectral networks | Cefalù quartics | MC $\sigma$, Euler | none |
| Mirjanić–Mishra [17, 18] | symbolic/symmetric models | Fermat-type | MC $\sigma$, curvature | none |
| DGLPQ [2] | explicit $\log p_0+\sum N_Lp_0^{-L/16}$ | Fermat quartic | — | **rigorous** residual $5\cdot10^{-20}$ **and metric** |
| this work | log-Hermitian, equivariant, minimax | **Dwork** quartic $X_{1/2}$ (Fermat for checks) | MC + Thm A | **probabilistic** quantile (Thm A, any class member); **rigorous** $C^0$ residual bound for a learned $k=3$ metric and for FS on $X_{1/2}$ (Thm D); finite-precision indistinguishability (Thm B) |

Relative to DGLPQ [2], our computer-assisted part is far weaker: its certified residual ($\approx$0.2013) is many orders of magnitude larger, it bounds the residual and not the metric, and it runs on a CPU. [2] already uses tangent-adapted coordinates, Taylor models and rigorous covering arguments; what is new in our verifier is confined to the non-Fermat geometry (no Fermat-specific parametrisation), the normal-radius reduction, the cheap zonotope exclusion test, the independent Arb re-verification, and its application to a metric produced by a learning pipeline. Theorems A–C are, to our knowledge, the first generalisation-type results for learned Calabi–Yau metrics; related a posteriori certification for neural solutions of the *real* Monge–Ampère equation on planar domains is [26], and certified Einstein metrics by interval arithmetic include [24, 25] (see also [22, 23]). Training dynamics of metric networks were analysed in the NTK regime in [20], but without generalisation bounds.


## 2. Setting

**Geometry.** Let $X=\{Q=0\}\subset\mathbb P^{n+1}$ be a smooth hypersurface of degree $d=n+2$ (so $K_X\cong\mathcal O_X$), with homogeneous coordinates $Z=(Z_0,\dots,Z_{n+1})$. Our examples are the Dwork pencil
$$Q_\psi=\sum_{i=0}^{n+1}Z_i^{d}-d\,\psi\prod_{i}Z_i ,$$
smooth iff $\psi^{d}\neq1$; $\psi=0$ is the Fermat hypersurface. We mainly use the quartic K3 surfaces ($n=2$) with $\psi=0$ and $\psi=\tfrac12$. The holomorphic volume form is the Poincaré residue $\Omega=\mathrm{Res}\,(\sum_A(-1)^AZ_A\,dZ_0\wedge\cdots\widehat{dZ_A}\cdots\wedge dZ_{n+1})/Q$; in an affine chart $Z_m=1$ with local coordinates obtained by dropping a dependent coordinate $x_j$, $\Omega=\pm\,dx_{\hat\jmath}/\partial_jQ$ [1, eq. (4.6)].

**Hypothesis class.** For $k\ge1$ let $S_k(Z)$ be the vector of all degree-$k$ monomials and, for a Hermitian matrix $H$, $h_H(Z)=\sum_{\alpha\beta}H_{\alpha\beta}Z^\alpha\bar Z^\beta$, a real bihomogeneous polynomial of bidegree $(k,k)$. The *log-Hermitian class of degree $k$* is
$$\mathcal H_k=\{\,H:\ h_H>0\ \text{on }X,\ \ \omega_H:=\tfrac{i}{k}\partial\bar\partial\log h_H>0\ \text{on }X\,\}.$$
It contains Donaldson's algebraic metrics, the algebraic ansatz of CYJAX [14], holomorphic networks ($h=F_\theta^\dagger HF_\theta$ with polynomial outputs $F_\theta$ of degree $k$) and bihomogeneous networks with polynomial activations [1, §7.4]. Every $\omega_H$ lies in the class $c_1(\mathcal O_X(1))$ (up to the conventional factor $2\pi$). We use the ambient monomial basis, so $H$ is determined only modulo the ideal $(Q)$, as in the ambient balanced metrics of [16]. If $H$ is positive definite, $\omega_H$ is $\frac1k$ times the pull-back of a Fubini–Study form by an embedding (a linear map composed with the Veronese map), hence automatically Kähler.

**Residuals.** Let $\nu$ be the normalised measure $|\Omega|^2/\int_X|\Omega|^2$ and define the volume-form ratio $\psi_H$ by $\omega_H^n/n!=c_n\,\psi_H\,i^{n^2}\Omega\wedge\bar\Omega$ for a fixed universal constant $c_n$ (Proposition 1 gives a formula). The normalised Monge–Ampère residual and $\sigma$-measure are
$$\eta_H=\frac{\psi_H}{c},\quad c:=\langle\psi_H\rangle_\nu,\qquad \sigma(H)=\int_X|\eta_H-1|\,d\nu,$$
[1, (5.5)–(5.6)]. Since $[\omega_H]$ is fixed, $c=\mathrm{vol}_{\omega_H}(X)/(c_n\int_X i^{n^2}\Omega\wedge\bar\Omega)$ is *one constant for the whole class* (and all $k$); in particular $c=\langle\psi_{FS}\rangle_\nu=1/\langle\psi_{FS}^{-1}\rangle_{\mu_{FS}}$, because $d\nu/d\mu_{FS}=\psi_{FS}^{-1}/\langle\psi_{FS}^{-1}\rangle_{\mu_{FS}}$. We also use the *spread* $\mathrm{sp}(H)=\sup_X\psi_H/\inf_X\psi_H$; it is normalisation-free and
$$\|\eta_H-1\|_{C^0(X)}\le \mathrm{sp}(H)-1, \tag{2.1}$$
because $c\in[\inf\psi_H,\sup\psi_H]$.

**Sampling.** A *random line* is $L=\mathbb P(W)$ with $W\subset\mathbb C^{n+2}$ spanned by two independent standard complex Gaussian vectors; it meets $X$ in $d$ points almost surely and, by the Crofton/Shiffman–Zelditch identity [1, (4.2)–(4.4)]; [27],
$$\mathbb E\Big[\sum_{p\in L\cap X}\delta_p\Big]=d\,\mu_{FS},\tag{2.2}$$
with $\mu_{FS}$ the normalised restricted Fubini–Study measure.

**Symmetry.** Let $G$ be the group of linear maps $Z\mapsto \mathrm{diag}(\zeta^{b})P_\sigma Z$, $\zeta=e^{2\pi i/d}$, $\sigma\in S_{n+2}$, preserving $Q$ (for Dwork: $\sum b_i\equiv0\bmod d$, $|G|=d^{n+1}(n+2)!$; for Fermat all $b$). $G$ acts on $X$ by Fubini–Study isometries preserving $|\Omega|^2$. For real $\psi$, complex conjugation $\kappa$ is an antiholomorphic involution of $X$ preserving $|\Omega|^2$. The *equivariant class* $\mathcal H_k^{G}$ consists of $H$ with $h_H\circ g=h_H$ for all $g\in G$ and $H$ real (so $h_H\circ\kappa=h_H$). By uniqueness of the Ricci-flat metric in a Kähler class, its potential is $G$- and $\kappa$-invariant, so restricting to $\mathcal H^G_k$ loses nothing in the limit $k\to\infty$ [18], [1, §9.6].

## 3. Structure of the residual: a rational function of bounded degree

**Proposition 1 (bordered-Hessian formula).** For every real bihomogeneous $h$ of bidegree $(k,k)$ with $h>0$ on $X$, put
$$P_h(Z)=-\det\begin{pmatrix}\big(\partial_A\partial_{\bar B}h\big)_{A,B=0}^{n+1} & \big(\partial_AQ\big)_A\\[2pt] \big(\overline{\partial_BQ}\big)_B^{\!T} & 0\end{pmatrix}.$$
Then $P_h$ is a real bihomogeneous polynomial of bidegree $((n+1)k,(n+1)k)$, it is a homogeneous polynomial of degree $n+1$ in the coefficients of $h$, and on $X$
$$\psi_h=\frac{P_h}{k^{\,n+2}\,h^{\,n+1}}. \tag{3.1}$$
Here $\psi_h$ is normalised as $\psi_h=\det(g_{a\bar b})\,|\partial_jQ_m|^2$ in any chart $Z_m=1$ with independent coordinates $y$ and dependent coordinate $x_j$, where $g_{a\bar b}=\partial_{y_a}\partial_{\bar y_b}K$, $K=\frac1k\log h(Z/Z_m)$.

*Proof.* (i) *Chart formula.* Fix the chart $Z_0=1$, $Z=(1,x)$, $x\in\mathbb C^{N}$, $N=n+1$. Let $G_{a\bar b}=\partial_a\partial_{\bar b}K$ be the affine $N\times N$ Hessian and $c=\nabla_xQ(1,x)$. Let $J$ be the $N\times n$ Jacobian of the embedding $y\mapsto x$ (identity rows for the independent coordinates, row $j$ equal to $-c_a/c_j$). Then $g=J^TG\bar J$, and for any matrix $G$
$$\det(J^TG\bar J)\,|c_j|^2=-\det\begin{pmatrix}G&c\\ \bar c^{\,T}&0\end{pmatrix}=\bar c^{\,T}\operatorname{adj}(G)\,c . \tag{3.2}$$
Indeed, let $T=[J,e_j]$; up to a permutation it is unit triangular, so $|\det T|=1$, and $T^Tc=(J^Tc,c_j)=(0,c_j)$ because $c^TJ=0$. Replacing the bordered matrix $B$ by $\mathrm{diag}(T,1)^TB\,\mathrm{diag}(\bar T,1)$ (same determinant up to $|\det T|^2=1$) gives $\begin{pmatrix}g&u&0\\ w^T&G_{jj}&c_j\\ 0&\bar c_j&0\end{pmatrix}$ for some $u,w$, whose determinant, expanded along the last column and then the last row, is $-|c_j|^2\det g$; the second equality is the standard expansion $\det\begin{pmatrix}G&b\\ a^T&0\end{pmatrix}=-a^T\operatorname{adj}(G)b$. Hence $\psi=\bar c^T\operatorname{adj}(G)c$, independently of the choice of $j$. Independence of the chart follows because $\Omega$ and $\omega_h$ are global and the residue formula holds in every chart with $Q_m=Q(Z/Z_m)$.

(ii) *Homogenisation.* Write $v_a=\partial_ah$, $\mathsf H_{a\bar b}=\partial_a\partial_{\bar b}h$ (affine derivatives at $(1,x)$, which coincide with homogeneous partials $\partial_{Z_a}$ for $a\ge1$). Then $G=A/(kh^2)$ with $A=h\mathsf H-vv^\dagger$, so $\psi=\bar c^T\operatorname{adj}(A)c/(kh^2)^{N-1}$. Let $M=(\partial_A\partial_{\bar B}h)$ be the homogeneous Hessian and $T=\begin{pmatrix}1&0\\ x&I_N\end{pmatrix}$ (columns $Z,e_1,\dots,e_N$), $\det T=1$. Euler's relations $\sum_AZ_A\partial_Ah=kh$, $\sum_AZ_A\partial_A\partial_{\bar B}h=k\partial_{\bar B}h$ give
$$T^TM\bar T=\begin{pmatrix}k^2h&k v^\dagger\\ kv&\mathsf H\end{pmatrix},\qquad T^T(\partial_AQ)_A=\begin{pmatrix}dQ\\ c\end{pmatrix}=\begin{pmatrix}0\\ c\end{pmatrix}\ \text{on }X,$$
since $\sum_AZ_A\partial_AQ=dQ=0$ on $X$. Replacing the bordered matrix $B$ by $\mathrm{diag}(T,1)^TB\,\mathrm{diag}(\bar T,1)$ and taking the Schur complement of the entry $k^2h$,
$$\det\begin{pmatrix}M&\partial Q\\ \overline{\partial Q}^T&0\end{pmatrix}=k^2h\det\begin{pmatrix}\mathsf H-vv^\dagger/h&c\\ \bar c^T&0\end{pmatrix}=-k^2h^{2-N}\,\bar c^T\operatorname{adj}(A)\,c .$$
Therefore $P_h=k^2h^{2-N}\bar c^T\operatorname{adj}(A)c$ and $\psi=P_h/(k^{N+1}h^{N})$, which is (3.1) with $N=n+1$, at points with $Z_0=1$. Both $P_h$ and $h^{n+1}$ are bihomogeneous of bidegree $((n+1)k,(n+1)k)$: each term of the determinant uses $n+1$ entries of $M$ (bidegree $(k-1,k-1)$) and one entry of each border (bidegree $(d-1,0)$, $(0,d-1)$), and $(n+1)(k-1)+d-1=(n+1)k$. So the ratio is a degree-0 function, equal to $\psi$ on the dense set $\{Z_0\neq0\}\cap X$, hence everywhere. Linearity of $M$ in the coefficients of $h$ gives degree $n+1$ in $H$. $\square$

Proposition 1 is elementary (it is the homogeneous form of the local formula $\det g\,|\partial_jQ|^2$ used since [4]); what matters here is the degree count, which drives Lemma 4. It is verified numerically in `verify.py` (three independent formulas agree to $10^{-14}$).

**Lemma 2 (positivity by connectedness).** If $h>0$ on $X$, $\psi_h>0$ on $X$, and $\omega_h$ is positive definite at one point, then $\omega_h$ is a Kähler form on $X$.

*Proof.* By (3.2), $\psi_h>0$ means $\det g\ne0$ in every chart, so the restricted Hermitian form is nondegenerate everywhere and its signature is locally constant; $X$ is connected. $\square$

**Lemma 3 (invariance and dimension counts).** (a) If $H\in\mathcal H_k^G$, then $\psi_H$ and $P_H$ are $G$- and $\kappa$-invariant on $X$. (b) Let $V_m=H^0(X,\mathcal O(m))$ and $\mathcal F_m=\{F/|Z|^{2m}\,:\,F$ real bihomogeneous of bidegree $(m,m)\}|_X$. Then $\dim_{\mathbb R}\mathcal F_m\le N_m^2$, $N_m=\dim V_m=\binom{m+n+1}{n+1}-\binom{m-d+n+1}{n+1}$, and the $G$-invariant subspace satisfies
$$\dim_{\mathbb R}\mathcal F_m^{G}\le D^G_m:=\frac1{|G|}\sum_{g\in G}|\chi_{V_m}(g)|^2,\qquad \chi_{V_m}=\chi_{S^m}-\chi_{S^{m-d}} .$$
(c) The number of real parameters of $\mathcal H_k^G$ (ambient basis, $H$ real) equals the number of orbits of $G$ on admissible monomial pairs, symmetrised under transposition.

*Proof.* (a) For $g\in G$, $h_H\circ g=h_H$ and $Q\circ g=Q$; $M$, $\partial Q$ transform by $g^T(\cdot)\bar g$, $g^T(\cdot)$, so the bordered determinant is multiplied by $|\det g|^2=1$. For $\kappa$, $H$ real gives $h(\bar Z)=h(Z)$ and $Q$ has real coefficients. (b) Every $F$ is $S_m^\dagger CS_m$ for a Hermitian $C$, and its restriction depends only on the image of $C$ in Hermitian forms on the quotient $V_m=S^m/Q\cdot S^{m-d}$; so $\dim\mathcal F_m\le N_m^2$. If $F|_X$ is $G$-invariant, averaging $C$ over $G$ gives an invariant Hermitian form with the same restriction; invariant Hermitian forms on a unitary representation $V$ form a real space of dimension $\dim_{\mathbb C}\mathrm{End}_G(V)=\sum_\pi m_\pi^2=\langle\chi_V,\chi_V\rangle_G$. Multiplication by the invariant $Q$ makes $0\to S^{m-d}\to S^m\to V_m\to0$ an exact sequence of $G$-modules. (c) is the definition. $\square$

The characters are computed exactly from $\sum_m\chi_{S^m}(g)t^m=\prod_{\text{cycles }c\text{ of }\sigma}(1-\zeta^{b(c)}t^{|c|})^{-1}$ in $\mathbb Z[\zeta]$; `verify.py` checks that the character count agrees with the explicit orbit count of (c).

## 4. Learning theory

Throughout, $\mathcal R$ denotes the family of *exceedance sets*
$$\mathcal R=\big\{R_{a,b,H}=\{p\in X:\ a\,P_H(p)-b\,h_H(p)^{n+1}>0\}\ :\ a,b\in\mathbb R,\ H\in\mathcal H\big\},$$
for a hypothesis class $\mathcal H\in\{\mathcal H_k,\mathcal H_k^G\}$. By (3.1), $\{\psi_H>t\}=R_{1,k^{n+2}t,H}$ and $\{\psi_H<t\}=R_{-1,-k^{n+2}t,H}$. Let $\Pi_{\mathcal R}(M)$ be the growth function (maximal number of subsets of an $M$-point set cut out by $\mathcal R$).

**Lemma 4 (growth function).** (a) *(linear-space bound)* $\Pi_{\mathcal R}(M)\le\sum_{i=0}^{D}\binom Mi\le(eM/D)^D$ for $M\ge D$, with $D=N_{(n+1)k}^2$ for $\mathcal H_k$ and $D=D^G_{(n+1)k}$ for $\mathcal H^G_k$.
(b) *(parameter-count bound)* If $\mathcal H$ is parametrised linearly by $p$ real parameters, then $\Pi_{\mathcal R}(M)\le\big(8e(n+2)M/(p+2)\big)^{p+2}$ for $M\ge p+2$.

*Proof.* (a) $aP_H-bh_H^{n+1}$ is real bihomogeneous of bidegree $((n+1)k,(n+1)k)$ (invariant if $H$ is), so every member of $\mathcal R$ is a positivity set $\{F>0\}$ of a function in a real vector space $\mathcal V$ of dimension $\le D$ (Lemma 3). If $D+1$ points $x_0,\dots,x_D$ were shattered, the evaluation map $\mathcal V\to\mathbb R^{D+1}$ would not be onto, so some $\lambda\ne0$ satisfies $\sum\lambda_iF(x_i)=0$ for all $F$; replacing $\lambda$ by $-\lambda$ we may assume $I=\{i:\lambda_i>0\}\ne\emptyset$. The set picking exactly $I$ would come from an $F$ with $F(x_i)>0$ on $I$ and $\le0$ off $I$, giving $\sum\lambda_iF(x_i)>0$, a contradiction. Hence the VC dimension is $\le D$ and Sauer–Shelah [31] gives the bound (cf. Dudley [32]). (b) For a fixed point $p$, $(a,b,\theta)\mapsto aP_{H(\theta)}(p)-b\,h_{H(\theta)}(p)^{n+1}$ is a polynomial of degree $\le n+2$ in $p+2$ real variables (Proposition 1). The traces of $\mathcal R$ on $M$ points are determined by the sign vectors of $M$ such polynomials, whose number is at most $(8e(n+2)M/(p+2))^{p+2}$ by Warren's theorem in the form of Goldberg–Jerrum [34, Cor. 2.1], [33]. $\square$

Bound (b) is the relevant one for trained models: it scales with the number of trainable parameters, which equivariance reduces by two orders of magnitude (e.g. $400\to4$ at $k=3$ and $3136\to13$ at $k=5$ for $X_{1/2}$).

**Lemma 5 (line sampling).** (a) For every Borel $R\subset X$, $\ \mathbb P(L\cap R\neq\emptyset)\ge\mu_{FS}(R)$.
(b) For every $y\in\mathbb P^{n+1}$ and $0<\theta\le\pi/2$, $\ \mu_{FS}(X\cap B(y,\theta))\le (n+1)s^{n}-ns^{n+1}\le(n+1)\sin^{2n}\theta$, $s=\sin^2\theta$.
(c) For every $x\in X$ and $0<\theta<\pi/2$, $\ \mu_{FS}(X\cap B(x,\theta))\ge \dfrac{r^{2n}}{d(n+1)(1+r)^{2n}}$, $r=\sin\theta$.
Here $B(y,\theta)$ is the Fubini–Study ball, $d_{FS}([u],[v])=\arccos|\langle u,v\rangle|$ for unit $u,v$.

*Proof.* (a) $\#(L\cap X\cap R)\le d$ a.s., so $\mathbb P(\#\ge1)\ge\mathbb E[\#]/d=\mu_{FS}(R)$ by (2.2). (b) $\#(L\cap X\cap B)\le d\cdot\mathbf 1[L\cap B\ne\emptyset]$, so $\mu_{FS}(X\cap B)\le\mathbb P(d_{FS}(y,L)<\theta)$. For unit $\hat y$, $\sin^2d_{FS}(y,L)=|P_{W^\perp}\hat y|^2$, and for a uniformly random $n$-dimensional subspace $W^\perp\subset\mathbb C^{n+2}$ this has the law of $\sum_{i\le n}|u_i|^2$ for $u$ uniform on $S^{2n+3}$, i.e. $\mathrm{Beta}(n,2)$, with distribution function $(n+1)s^n-ns^{n+1}$. (c) Let $v$ be a unit lift of $x$ and $C(X)\subset\mathbb C^{n+2}$ the affine cone, a pure $(n+1)$-dimensional analytic set through $v$. Lelong's monotonicity theorem [35] gives $\mathrm{vol}_{2n+2}(C(X)\cap B(v,r))\ge\pi^{n+1}r^{2n+2}/(n+1)!$. In the coordinates $\lambda u$ ($u\in S^{2n+3}$, $[u]\in X$, $\lambda\in\mathbb C$) the cone metric has volume element $|\lambda|^{2n}dA(\lambda)\,d\mathrm{vol}_{FS}([u])$ (Hopf fibration, FS metric of holomorphic sectional curvature 4, $\mathrm{vol}_{FS}(X)=d\pi^n/n!$). For fixed $[u]$ at distance $\phi$ from $x$, $\{\lambda:|\lambda u-v|<r\}$ is a disc of area $\pi(r^2-\sin^2\phi)$ (empty unless $\sin\phi<r$) on which $|\lambda|\le1+r$. Hence $\pi^{n+1}r^{2n+2}/(n+1)!\le\pi r^2(1+r)^{2n}\mathrm{vol}_{FS}(X\cap B(x,\arcsin r))$; divide by $\mathrm{vol}_{FS}(X)$. $\square$

### 4.1 A uniform certificate from samples

**Theorem A (uniform $\varepsilon$-net certificate under line sampling).** Let $L_1,\dots,L_N$ be i.i.d. random lines and $S=\bigcup_i(L_i\cap X)$ the $dN$ sample points. For $\varepsilon N\ge8$,
$$\mathbb P\Big(\exists R\in\mathcal R:\ \mu_{FS}(R)\ge\varepsilon\ \text{and}\ R\cap S=\emptyset\Big)\le 2\,\Pi_{\mathcal R}(2dN)\,2^{-\varepsilon N/2}. \tag{4.1}$$
Consequently, with probability at least $1-\delta$ over the sample, **simultaneously for every $H\in\mathcal H$** (in particular for a model trained or selected on $S$ itself),
$$\mu_{FS}\big(\{\psi_H>\max_S\psi_H\}\big)<\varepsilon,\qquad \mu_{FS}\big(\{\psi_H<\min_S\psi_H\}\big)<\varepsilon,$$
whenever $\varepsilon\ge\varepsilon(N,\delta):=\frac2N\big(1+\log_2\Pi_{\mathcal R}(2dN)+\log_2\frac1\delta\big)$. If moreover $\psi_{FS}\in[A_1,B_1]$ on $X$, the same sets have $\nu$-measure $<(B_1/A_1)\varepsilon$.

*Proof.* Work in the space of lines with the range family $\tilde{\mathcal R}=\{\tilde R=\{L:L\cap R\ne\emptyset\}\}$. By Lemma 5(a), $\mu_{FS}(R)\ge\varepsilon$ implies $\mathbb P(\tilde R)\ge\varepsilon$, and $R\cap S=\emptyset$ iff no $L_i\in\tilde R$. The trace of $\tilde R$ on a set of $2N$ lines is determined by the trace of $R$ on their $2dN$ intersection points, so $\Pi_{\tilde{\mathcal R}}(2N)\le\Pi_{\mathcal R}(2dN)$. Now the classical double-sample argument applies verbatim [28, 29, 30]: let $L'_1,\dots,L'_N$ be an independent ghost sample. If $\tilde R$ with $\mathbb P(\tilde R)\ge\varepsilon$ misses the sample, then with conditional probability $\ge1/2$ (Chebyshev, as $\varepsilon N\ge 8$) it contains $\ge\varepsilon N/2$ ghost lines; so the probability in (4.1) is at most twice the probability that some $\tilde R$ misses the sample and contains $\ge\varepsilon N/2$ ghost lines. Conditioning on the multiset of $2N$ lines and swapping each pair $(L_i,L_i')$ with probability $1/2$, a fixed trace with $\ell\ge\varepsilon N/2$ elements lies entirely in the ghost half with probability $\le2^{-\ell}$; a union bound over at most $\Pi_{\tilde{\mathcal R}}(2N)$ traces gives (4.1). For the consequence apply (4.1) to the sets $\{\psi_H>\max_S\psi_H\}$, $\{\psi_H<\min_S\psi_H\}\in\mathcal R$, which miss $S$ by construction. The $\nu$ statement uses $d\nu/d\mu_{FS}=\psi_{FS}^{-1}/\langle\psi_{FS}^{-1}\rangle_{FS}\le B_1/A_1$. $\square$

**Proposition A′ (fixed model; elementary order statistics).** If $H$ does not depend on the lines, then for every $\varepsilon\in(0,1)$, $\mathbb P\big(\mu_{FS}(\{\psi_H>\max_S\psi_H\})\ge\varepsilon\big)\le(1-\varepsilon)^N$, and likewise for $\min_S$.

*Proof.* Let $t^\ast=\inf\{t:\mu_{FS}(\psi_H>t)<\varepsilon\}$; by right-continuity $\mu_{FS}(\psi_H>t^\ast)\le\varepsilon$ and $\mu_{FS}(\psi_H\ge t^\ast)\ge\varepsilon$. If $\mu_{FS}(\psi_H>t^\ast)<\varepsilon$, the event in question forces $\max_S\psi_H<t^\ast$, i.e. every line misses $\{\psi_H\ge t^\ast\}$; if $\mu_{FS}(\psi_H>t^\ast)=\varepsilon$, it forces every line to miss $\{\psi_H>t^\ast\}$. In both cases every line misses a fixed set of measure $\ge\varepsilon$, which by Lemma 5(a) and independence has probability $\le(1-\varepsilon)^N$. $\square$

With both tails and failure probability $\delta$ this gives $\varepsilon_{\rm fix}=\ln(2/\delta)/N$, which avoids any complexity term and is much smaller than $\varepsilon(N,\delta)$ (Table 3: $3.1\times10^{-5}$ versus $1.3\times10^{-3}$ at $k=3$, $N=2.5\times10^5$). The class-uniform Theorem A is needed exactly when the same data were used for training, adaptive model selection or early stopping; for instance, on the $2\times10^4$ *training* lines of the $k=3$ minimax model Theorem A still certifies the training range up to FS-measure $2.8\times10^{-2}$, a statement Proposition A′ cannot make.

**Corollary A″ (normalised residual with an explicit normalisation interval).** Let $[A_s,B_s]$ be the sampled range of $\psi_H$, let $E_A$ be the event of Theorem A (probability $\ge1-\delta_A$; or of Proposition A′ for a fixed model), and let $E_c=\{c\in[c_L,c_U]\}$ be an event of probability $\ge1-\delta_c$ for the universal constant $c$ of Section 2. On $E_A\cap E_c$ (probability $\ge1-\delta_A-\delta_c$), outside a set of $\mu_{FS}$-measure $<2\varepsilon$,
$$|\eta_H-1|\le\max\{1-A_s/c_U,\ B_s/c_L-1\}.$$
We construct $E_c$ from $n_c$ further independent lines: the per-line averages $Y_i=\frac1d\sum_{p\in L_i\cap X}\psi_{FS}(p)^{-1}$ are i.i.d. with mean $\langle\psi_{FS}^{-1}\rangle_{\mu_{FS}}=1/c$ by (2.2) and lie in $[1/B_1,1/A_1]$ by Theorem D(i); the two-sided empirical-Bernstein inequality of Maurer–Pontil [41, Thm 4] gives, with probability $\ge1-\delta_c$, $|1/c-\bar Y|\le\sqrt{2V_n\ln(4/\delta_c)/n_c}+7(1/A_1-1/B_1)\ln(4/\delta_c)/(3(n_c-1))$ ($V_n$ the sample variance). With $n_c=10^6$ lines and $\delta_c=10^{-4}$ we obtain $c\in[1.7515,\,1.7549]$ (relative half-width $1.0\times10^{-3}$). Because $c$ does not depend on $H$, one interval serves all models simultaneously.

Three remarks. (i) The guarantee of Theorem A holds for the *data-dependent* trained hypothesis because it is uniform over the class. (ii) All $d$ roots per line may be used; the correlation among them, flagged in [1, §4.1], costs only the factor $d$ inside $\Pi$. (iii) Theorem A certifies *quantiles*, not the supremum: Theorem B shows that, under finite-precision observation, sample values on a fixed set cannot control the supremum over classes of growing degree, and Theorem C gives a sufficient condition when a Lipschitz bound is available.

### 4.2 Localised instability and indistinguishability under finite-precision observation

Let $H_0$ be a Hermitian positive *semi*definite matrix on the degree-$k_0$ monomials, $\langle u,v\rangle_0=u^TH_0\bar v$, $h_0(Z)=\langle S(Z),S(Z)\rangle_0$, and let $\Phi_0:X\to\mathbb P^{r-1}$ be the map given by an $\langle\cdot,\cdot\rangle_0$-orthonormal coordinate system, so that $\omega_0:=\frac{i}{k_0}\partial\bar\partial\log h_0=\frac1{k_0}\Phi_0^\ast\omega_{FS}$. We assume

**(P)** $\Phi_0$ is an embedding of $X$.

(P) holds if $H_0>0$ (then $\Phi_0$ is a linear isomorphism composed with the Veronese map) — e.g. Fubini–Study, or our learned $k=3$ minimax metric, whose $H$ is positive definite (verified exactly in rational arithmetic; smallest eigenvalue $\approx0.371$) — and for balanced metrics, which are induced by positive Hermitian forms on $H^0(X,\mathcal O_X(k_0))$ (very ample). For $a\in X$ with unit lift $\hat a$ put $s_a(Z)=\langle S(Z),S(\hat a)\rangle_0$ and define the *induced angle* $\vartheta_0(p,a)\in[0,\pi/2]$ by
$$\cos^2\vartheta_0(p,a)=\frac{|s_a(Z)|^2}{h_0(Z)\,h_0(\hat a)}\qquad(p=[Z]),$$
i.e. $\vartheta_0(p,a)=d_{FS}(\Phi_0(p),\Phi_0(a))$; by (P), $\vartheta_0(p,a)=0$ iff $p=a$. Let $\mu_0=\omega_0^n/\int_X\omega_0^n$.

**Theorem B (Kähler bump on an arbitrary positive base).** Assume (P). For $m\ge2$ and $\beta\ge-\tfrac12$, $\beta\ne0$, let
$$h_{m,\beta}(Z)=h_0(Z)^m+\beta\,h_0(\hat a)^{-m}\,|s_a(Z)|^{2m}\qquad(\text{bidegree }(mk_0,mk_0)),$$
$g=\cos^{2m}\vartheta_0(\cdot,a)$, $p=\beta g/(1+\beta g)$ and $\Lambda=2|\beta|\max(n,m)\cos^{2m-2}\vartheta_0(\cdot,a)$. Then:

(a) $h_{m,\beta}\in\mathcal H_{mk_0}$; precisely, $\omega_h=(1-p)\,\omega_0+\frac{m}{k_0}\,p(1-p)\,i\partial f\wedge\bar\partial f$ with $f=\log\cos^2\vartheta_0(\cdot,a)$, and $\omega_h\ge\frac12(1-p)\,\omega_0>0$.

(b) On $X$, $\ \psi_h/\psi_0=(1-p)^n\,(1+m\,p\,\tau)$ for a function $0\le\tau\le\tan^2\vartheta_0(\cdot,a)$. In particular $\psi_h(a)=(1+\beta)^{-n}\psi_0(a)$ **exactly**, and everywhere $|\psi_h/\psi_0-1|\le(1+\Lambda)^n-1$.

(c) $|\sigma(h_{m,\beta})-\sigma(h_0)|\le\int_X|\eta_h-\eta_0|\,d\nu=\int_X|\psi_h/\psi_0-1|\,d\mu_0\le n2^{n+1}|\beta|\int_X\cos^{2m}\vartheta_0(\cdot,a)\,d\mu_0\ \xrightarrow[m\to\infty]{}\ 0$.

(d) For the Fubini–Study base ($k_0=1$, $\vartheta_0=d_{FS}$) the last integral is $\le(n+1)\sin^{2n}\delta+e^{-m\sin^2\delta}$ for every $\delta$, hence $O((\log m/m)^n)$.

*Proof.* In the coordinates of $\Phi_0$, $h_0=|w|^2$ and $s_a=\langle w,w_a\rangle$; on $\mathbb P^{r-1}$, in unitary coordinates centred at $\Phi_0(a)$, $\cos^2d_{FS}=1/(1+|\zeta|^2)$, so $f=-\log(1+|\zeta|^2)$ satisfies $i\partial\bar\partial f=-\omega_{FS}$ and $|\partial f|^2_{\omega_{FS}}=|\zeta|^2=\tan^2d_{FS}$. Pulling back, $i\partial\bar\partial f=-k_0\omega_0$ on $\{s_a\neq0\}$ and $|\partial(f|_X)|^2_{\omega_0}=k_0\tau$ with $0\le\tau\le\tan^2\vartheta_0$. Write $h=h_0^m(1+\beta e^{mf})$ and $F(\sigma)=\log(1+\beta e^\sigma)$, so $F'=p$, $F''=p(1-p)$ at $\sigma=mf$. Then $\frac{i}{mk_0}\partial\bar\partial\log h=\omega_0+\frac{1}{mk_0}\big(mF'\,i\partial\bar\partial f+m^2F''\,i\partial f\wedge\bar\partial f\big)=(1-p)\omega_0+\frac m{k_0}p(1-p)\,i\partial f\wedge\bar\partial f$ on the dense set $\{s_a\ne0\}$, and by continuity everywhere ($p\,\partial f\wedge\bar\partial f$ extends continuously since $g$ vanishes to order $2m$ on $\{s_a=0\}$). $h$ is bihomogeneous of bidegree $(mk_0,mk_0)$ and equals $S_{mk_0}^\dagger HS_{mk_0}$ for a Hermitian $H$ (a power of a Hermitian form plus a rank-one term), and $h>0$ since $|\beta| g\le\frac12$ when $\beta<0$. Positivity: for $\beta>0$, $p\in[0,1)$ and the rank-one term is $\ge0$. For $-\frac12\le\beta<0$, $q:=-p=|\beta|g/(1-|\beta|g)\le2|\beta|g\le g$ and, as forms, $i\partial f\wedge\bar\partial f\le k_0\tan^2\vartheta_0\,\omega_0$, so $\omega_h\ge(1-p)(1-mq\tan^2\vartheta_0)\omega_0$ with $mq\tan^2\vartheta_0\le m\cos^{2m-2}\vartheta_0\sin^2\vartheta_0\le(1-\frac1m)^{m-1}\le\frac12$ for $m\ge2$. This is (a). (b) Restricted to $T_pX$, $\omega_h=(1-p)[\omega_0+\frac m{k_0}p\,\partial f_X\otimes\overline{\partial f_X}]$, and the matrix-determinant lemma gives $\det_{\omega_0}\omega_h=(1-p)^n(1+mp\tau)$; since $\psi_h/\psi_0=\omega_h^n/\omega_0^n$ on $X$, this is the formula. At $a$, $g=1$ and $\tau=0$. For $\beta>0$: $1-(1-p)^n\le np\le n\beta g$ and $mp\tau\le m\beta\cos^{2m-2}\vartheta_0\sin^2\vartheta_0$, so $|\psi_h/\psi_0-1|\le\beta\max(n,m)\cos^{2m-2}\vartheta_0\le(1+\Lambda)^n-1$. For $\beta<0$: $\psi_h/\psi_0\le(1+q)^n\le(1+\Lambda)^n$ and $\psi_h/\psi_0\ge1-mq\tau\ge1-\Lambda\ge2-(1+\Lambda)^n$. (c) $\int\psi_h/\psi_0\,d\mu_0=\int\omega_h^n/\int\omega_0^n=1$ (same class), so $\int|\psi_h/\psi_0-1|d\mu_0=2\int(1-\psi_h/\psi_0)_+d\mu_0=2\int(\psi_h/\psi_0-1)_+d\mu_0$; use $(1-\psi_h/\psi_0)_+\le n\beta g$ for $\beta>0$ and $(\psi_h/\psi_0-1)_+\le(1+q)^n-1\le n2^{n-1}q\le n2^n|\beta|g$ for $\beta<0$. Also $\eta_0\,d\nu=d\mu_0$ and $\eta_h-\eta_0=\eta_0(\psi_h/\psi_0-1)$ with the *same* constant $c$. The integrand tends to $0$ off $\{a\}$ (by (P)) and is $\le1$: dominated convergence. (d) Split at $d_{FS}=\delta$ and use Lemma 5(b) and $\cos^{2m}\delta\le e^{-m\sin^2\delta}$. $\square$

Theorem B is a *localised instability*: $\|\eta_h-\eta_0\|_{C^0}\ge|1-(1+\beta)^{-n}|\,\eta_0(a)$ while $\eta_h$ and $\eta_0$ are close in $L^1(\nu)$, in $\sigma$, and pointwise away from $a$. To turn it into a statement about *certification from samples* we need an observation model: exactly computed real numbers that differ by $10^{-300}$ are still different, so without one no indistinguishability argument is possible. Every evaluation of $\psi_H$ in practice is subject to rounding (and, in learned pipelines, to further approximation), which motivates the following.

**Definition (observation model $\mathsf O_\vartheta$).** Let $S\subset X$ be finite and $\vartheta>0$. A *$\vartheta$-observation* of $H$ on $S$ is any $y\in(0,\infty)^S$ with $|y_p/\psi_H(p)-1|\le\vartheta$ for all $p\in S$. A *certification rule* is a map $U(S,y)\in[0,\infty]$; it is *sound on a class $\mathcal C$ under $\mathsf O_\vartheta$* if $U(S,y)\ge\|\eta_H-1\|_{C^0(X)}$ for every $H\in\mathcal C$ and every $\vartheta$-observation $y$ of $H$ on $S$. (The rule may use any further information that does not depend on $H$, e.g. the geometry and the class.)

**Corollary B′ (indistinguishability).** Assume (P), let $S\subset X$ be finite, $\vartheta>0$, $a\in X\setminus S$ and $\beta\ge-\frac12$, $\beta\neq0$. There is $m_0$ such that for every $m\ge m_0$ and every rule $U$ sound on $\mathcal H_{mk_0}$ under $\mathsf O_\vartheta$,
$$U(S,\psi_0|_S)\ \ge\ \|\eta_{h_{m,\beta}}-1\|_{C^0}\ \ge\ |(1+\beta)^{-n}\eta_0(a)-1| ,$$
although $\psi_0|_S$ are the *exact* values of $h_0$ — and of $h_0^m\in\mathcal H_{mk_0}$, which has the same $\psi$ and $\eta$ as $h_0$, so both hypotheses lie in the class on which $U$ is sound. Since $\eta_0(a)\in[\mathrm{sp}(h_0)^{-1},\mathrm{sp}(h_0)]$, taking $\beta$ large or $\beta=-\frac12$,
$$U(S,\psi_0|_S)\ \ge\ \max\{1-(1+\beta)^{-n}\mathrm{sp}(h_0),\ 2^n\mathrm{sp}(h_0)^{-1}-1\},\qquad\text{whereas}\qquad \|\eta_0-1\|_{C^0}\le\mathrm{sp}(h_0)-1 .$$
For the Fubini–Study base the statement is quantitative: put $s_m=\log\!\big(4n|\beta|\max(n,m)(1+1/\vartheta)\big)/(m-1)$; if $s_m<1$ and $(n+1)|S|\,s_m^n<1$, then the conclusion holds for this $m$ and some $a\in X$ at FS distance $\ge\arcsin\sqrt{s_m}$ from $S$. Thus a rule that is sound on $\mathcal H_m$ under $\mathsf O_\vartheta$ and reports less than $1-(1+\beta)^{-n}\mathrm{sp}(FS)$ on exact Fubini–Study data must use $|S|\ge\frac1{n+1}\big((m-1)/\log(4n|\beta|\max(n,m)(1+1/\vartheta))\big)^n$ points.

*Proof.* $\psi_0|_S$ is a $\vartheta$-observation of $h=h_{m,\beta}$ as soon as $|\psi_0/\psi_h-1|\le\vartheta$ on $S$, which holds if $(1+\Lambda)^n-1\le\vartheta/(1+\vartheta)$ on $S$; since $\min_S\vartheta_0(\cdot,a)>0$ by (P), $\Lambda\to0$ uniformly on $S$ as $m\to\infty$. Soundness gives the first inequality, Theorem B(b) the second, and (2.1)-type bounds the rest. For the Fubini–Study base, by Lemma 5(b) the balls $B(p,\delta)$, $p\in S$, with $\sin^2\delta=s_m$ have total measure $<1$, so some $a\in X$ is at distance $\ge\delta$ from $S$; there $\Lambda\le2|\beta|\max(n,m)e^{-(m-1)s_m}=\vartheta/(2n(1+\vartheta))$, hence $(1+\Lambda)^n-1\le n\Lambda e^{(n-1)\Lambda}<\vartheta/(1+\vartheta)$. $\square$

What Corollary B′ does and does not say: it is a statement about *soundness on the full class of a given degree* under finite-precision observation. It does not apply to exact observations ($\vartheta=0$), it gives the scale $(m/\log m)^n$ in the degree (not in a Lipschitz constant), and it does not rule out sharper rules on smaller, regularised classes (e.g. classes with certified Lipschitz bounds, for which Theorem C gives a sufficient sample size). Its strongest instance is a good base: for our learned $k=3$ metric ($\mathrm{sp}\le$1.2013, Theorem D) and $\beta=-\frac12$, every rule sound on $\mathcal H_{3m}$ under $\mathsf O_\vartheta$ must report $\|\eta-1\|_{C^0}\ge4/$1.2013$-1=$2.32 on data that agree within $\vartheta$ with those of a model whose certified residual is $\le$0.2013, once $m$ is large enough; Section 7 shows that $m=80$ already gives agreement to $7\times10^{-8}$ on $8000$ sample points.

**Corollary B″ (no $C^0$ bound in terms of $\sigma$ alone).** There is no function $\Phi$ with $\Phi(s)\to0$ as $s\to0$ such that $\|\eta_H-1\|_{C^0}\le\Phi(\sigma(H))$ for all $H\in\bigcup_k\mathcal H_k$.

*Proof.* For $k\gg1$ the $\nu$-balanced metrics $h_k$ of Donaldson [3] exist and converge smoothly to the Ricci-flat metric [5]; they satisfy (P), $\sigma(h_k)\to0$ and $\mathrm{sp}(h_k)\to1$. Apply Theorem B(c) with $\beta=1$ and $m=m_k$ large: $\sigma(h_{m_k,1})\le\sigma(h_k)+1/k\to0$, while $\|\eta_{h_{m_k,1}}-1\|_{C^0}\ge1-2^{-n}\mathrm{sp}(h_k)\to1-2^{-n}$. $\square$

*Remark (equivariant class).* The bump breaks the symmetry. If $h_0$ is $G$-invariant with $H_0$ real (so $G\rtimes\langle\kappa\rangle=:\Gamma$ acts unitarily for $\langle\cdot,\cdot\rangle_0$), replace the bump term by $\beta\sum_{a'\in\Gamma a}h_0(\hat a')^{-m}|s_{a'}|^{2m}$, which lies in $\mathcal H^G_{mk_0}$. With $p_j=\beta g_j/(1+\beta\sum_lg_l)$, $P=\sum_jp_j$, the same computation (the Hessian of $\log(1+\beta\sum e^{\sigma_j})$ is $\mathrm{diag}(p)-pp^T\succeq0$) gives, for $\beta>0$, $\omega_h\ge(1-P)\omega_0$ and $(1-P)^n\le\psi_h/\psi_0\le(1-P+m\sum_jp_j\tan^2\vartheta_0(\cdot,a_j))^n$. Hence at a point $a$ whose $\Gamma$-orbit has $|\Gamma a|$ distinct points, $\psi_h(a)/\psi_0(a)=(1+\beta)^{-n}+O(\beta m|\Gamma a|\cos^{2m-2}\delta_\Gamma)$ with $\delta_\Gamma=\min_{a'\ne a}\vartheta_0(a,a')$, and at points at induced distance $\ge\delta$ from the orbit $|\psi_h/\psi_0-1|\le(1+\beta|\Gamma a|\max(n,m)\cos^{2m-2}\delta)^n-1$; Corollary B′ for $\beta>0$ therefore holds verbatim on $\mathcal H^G_{mk_0}$ for $a\notin\Gamma S$ with trivial stabiliser.

### 4.3 From samples to the supremum: a sufficient condition

**Theorem C (sup bound from samples; sufficient condition).** Let $\mathrm{Lip}(\psi_H)$ denote the Lipschitz constant of $\psi_H|_X$ with respect to $d_{FS}$. With probability $\ge1-\delta$, simultaneously for all $H\in\mathcal H$ and all $\theta\in(0,\pi/2)$ with $\varepsilon(N,\delta)<\underline\mu(\theta):=\sin^{2n}\theta/(d(n+1)(1+\sin\theta)^{2n})$,
$$\max_S\psi_H\le\sup_X\psi_H\le\max_S\psi_H+\theta\,\mathrm{Lip}(\psi_H),\qquad \inf_X\psi_H\ge\min_S\psi_H-\theta\,\mathrm{Lip}(\psi_H).$$

*Proof.* On the event of Theorem A, let $x^\ast$ attain $\sup\psi_H$. If $\sup\psi_H>\max_S\psi_H+\theta\,\mathrm{Lip}$, then $X\cap B(x^\ast,\theta)\subset\{\psi_H>\max_S\psi_H\}$, a member of $\mathcal R$ missing $S$ with $\mu_{FS}\ge\underline\mu(\theta)>\varepsilon$ by Lemma 5(c), a contradiction. $\square$

**Corollary C′ (a sufficient sample size for this certificate).** Theorem C certifies $\sup_X\psi_H\le\max_S\psi_H+\tau$ as soon as $\underline\mu(\tau/\mathrm{Lip})>\varepsilon(N,\delta)$, which holds for $N\gtrsim 2\,d(n+1)\,(\mathrm{Lip}/\tau)^{2n}\,\log_2\Pi_{\mathcal R}(2dN)$ lines; for a K3 surface and $\mathrm{Lip}/\tau\sim10^2$–$10^3$ this is $10^{11}$–$10^{15}$ lines (Table 4). This is a *sufficient* condition for one Lipschitz-based certificate (which, in addition, needs a certified Lipschitz bound); we prove no matching lower bound, and Theorem B does not provide one (it concerns soundness on the full class and scales with the degree, not with $\mathrm{Lip}/\tau$).

In summary: the quantile guarantee of Theorem A is cheap and rigorous in probability; a fixed finite set of finite-precision sample values cannot support supremum guarantees that are sound and informative on classes of growing degree — the sample must grow at least like $(m/\log m)^n$ with the degree $m$ (Theorem B, Corollary B′) — and the sample-based route of Theorem C, which uses extra regularity, is expensive in the form we can prove. A rigorous covering argument (Section 6) is the practical route.


## 5. Certification-aware training

The theory of Section 4 suggests three design principles, which we implement in the algebraic (log-Hermitian) class and compare with standard $\sigma$/$L^2$ training.

**(P1) Equivariant parametrisation.** We parametrise $\mathcal H_k^G$ directly: $H(\theta)=\sum_j\theta_jE_j$, where $E_j$ are indicator matrices of $G$-orbits of admissible monomial pairs (Lemma 3(c)), symmetrised and real. This (i) builds in the exact isometries of the Ricci-flat metric, (ii) cuts the number of parameters from $\binom{k+3}{3}^2$ to $p_k$ (for $X_{1/2}$: $p_k=1,2,4,9,13,26$ for $k=1,\dots,6$, versus $16,100,400,1225,3136,7056$), which by Lemma 4(b) reduces the complexity term of Theorem A by the same factor up to logarithms, and (iii) makes the residual exactly invariant, which enables the $|G\rtimes\langle\kappa\rangle|=768$-fold domain reduction of the rigorous certificate (Lemma 6). Donaldson's $T$-operator preserves the class when the measure is invariant; with Monte Carlo integration we project the Gram matrix onto the invariant subspace at each step (Reynolds operator), which is exact for the population operator.

**(P2) Minimax objective.** The rigorously certified quantity is the spread $\mathrm{sp}(H)=\sup\psi_H/\inf\psi_H$ (2.1), and Theorem A certifies the sample extremes; we therefore minimise a smooth surrogate of the empirical log-spread,
$$\mathcal L_\beta(\theta)=\tfrac1\beta\log\sum_i e^{\beta\log\psi_\theta(p_i)}+\tfrac1\beta\log\sum_ie^{-\beta\log\psi_\theta(p_i)},$$
with $\beta$ annealed ($30\to1000$), initialised at the $L^2$ (Headrick–Nassar) optimum, using exact gradients (Proposition 1 gives $\partial_\theta\log\psi=\operatorname{tr}(B^{-1}\partial_\theta B)-(n+1)\partial_\theta h/h$ with $B$ the bordered matrix) and L-BFGS. $\mathcal L_\beta$ is normalisation-free, so the unknown period $\int|\Omega|^2$ never enters.

**(P3) Adversarial augmentation.** Sample maxima underestimate suprema (Theorem B is the extreme form of this). After each of the first two annealing sweeps we run projected local ascent/descent of $\log\psi_\theta$ on $X$ (chart coordinates, Newton projection onto $Q=0$) from the 100 most extreme points of an independent pool and add the resulting points to the training set. The rigorous verifier of Section 6 is the natural exact adversary; in this paper we use it only to certify, not to train.

The pipeline is thus *train (P1–P3) → probabilistic certificate (Theorem A / Proposition A′) → rigorous certificate (Section 6)*; standard practice stops at a Monte Carlo $\sigma$ on held-out points.


## 6. Computer-assisted residual certificates beyond the Fermat quartic

We describe a rigorous verifier for the supremum and infimum of $\psi_H$ on the Dwork quartic $X_{1/2}$; Theorem D states what it certified. The certified quantity is a range $[A,B]\ni\psi_H(p)$ for all $p\in X$, which by (2.1) bounds $\|\eta_H-1\|_{C^0}\le B/A-1$ without knowing the period $\int|\Omega|^2$ or the constant $c$.

**Lemma 6 (fundamental region).** Let $\psi\in\mathbb R$, $X=X_\psi$, and $H\in\mathcal H^G_k$ (real, $G$-invariant). Every $G\rtimes\langle\kappa\rangle$-orbit in $X$ meets
$$F=\Big\{x\in\mathbb C^3:\ Q(1,x)=0,\ 1\ge|x_1|\ge|x_2|\ge|x_3|,\ x_1,x_2\in\overline{\mathbb Q_1},\ \operatorname{Im}x_1\le\operatorname{Re}x_1\Big\},$$
$\overline{\mathbb Q_1}$ the closed first quadrant, in the chart $Z_0=1$. Hence $\sup_X\psi_H=\sup_F\psi_H$ and $\inf_X\psi_H=\inf_F\psi_H$.

*Proof.* Permute coordinates so that $|Z_0|$ is maximal and $|Z_1|\ge|Z_2|\ge|Z_3|$, and divide by $Z_0$. For $b=(0,b_1,b_2,-b_1-b_2)$ the map $x\mapsto(i^{b_1}x_1,i^{b_2}x_2,i^{-b_1-b_2}x_3)$ lies in $G$ (the exponents sum to $0$ mod 4), preserves moduli, and rotates $x_1,x_2$ into $\overline{\mathbb Q_1}$. Finally $\tau(x)=(i\bar x_1,i\bar x_2,-\bar x_3)$ is $\kappa$ composed with the phase $(0,1,1,2)\in G$; it preserves $X$ (as $\psi$ is real) and the previous constraints, and maps $\arg x_1\in(\pi/4,\pi/2]$ to $[0,\pi/4)$. Invariance of $\psi_H$ is Lemma 3(a). $\square$

**Covering.** Let $D=[0,1]^2\times[0,1]^2\times[-1,1]^2\supset F$ (coordinates $\mathrm{Re}\,x_e,\mathrm{Im}\,x_e$). We use the dyadic cubes of side $2^{-j}$ with corners in $(0,0,0,0,-1,-1)+2^{-j}\mathbb Z^6$ (all corners are exact binary64 numbers), starting from the $16\,384$ cubes of side $1/4$ covering $D$. A cube is *pruned* if it provably violates one of the inequalities defining $F$ (exact corner arithmetic, margin $10^{-12}$ in the safe direction), *excluded* if it provably contains no zero of $Q(1,\cdot)$, *accepted* if the enclosure of Lemma 7 lies in the target interval $[A_t,B_t]$, and otherwise replaced by its $64$ children of half the side. Enclosures are attempted from side $1/16$ on; the finest admissible side is $2^{-10}$, and a cube still undecided there is *failed*. Since children cover their parent and pruning/exclusion only discard cubes disjoint from $F\cap X$, termination with no failed cube implies that every point of $F$ lies in an accepted cube; $[A,B]$ is the hull of the accepted enclosures.

*Exclusion test.* With $c$ the cube centre, $y=x-c$, $\mathbf a=\nabla Q(c)$, the linear part $\sum_e\mathbf a_ey_e$ ranges over the zonotope generated by $\mathbf a_ew_e$, $i\mathbf a_ew_e$ ($w_e$ the half-width). For each of the $13$ unit directions $u\in\{Q(c)/|Q(c)|\}\cup\{\pm i\,\mathbf a_e/|\mathbf a_e|,\pm\mathbf a_e/|\mathbf a_e|\}$ (the edge normals of the zonotope) we use $|Q(x)|\ge\mathrm{Re}(\bar uQ(c))-\sum_e(|\mathrm{Re}(\bar u\mathbf a_e)|+|\mathrm{Im}(\bar u\mathbf a_e)|)w_e-\mathrm{HO}$, where $\mathrm{HO}$ majorises the exactly known terms of degrees $2$–$4$ of $Q(c+y)$ on $|y_e|\le\rho_e=\sqrt2\,w_e$; the cube is excluded if the best direction gives a value $>10^{-12}\Sigma$, with $\Sigma$ the sum of the moduli of all terms involved (the a priori rounding error is $<10^{-14}\Sigma$).

**Lemma 7 (frame-adapted enclosure with normal-radius reduction; corrected).** Let $B$ be a cube with centre $c_B$ and half-width $w$, $c'$ any floating-point point, and $\rho_e\ge\sqrt{2}\,w+|c'_e-c_{B,e}|$, so that $B\subset\prod_e\{|x_e-c'_e|\le\rho_e\}$. Let $V$ be any floating-point $3\times3$ matrix, $W=V^\ast$, and $e\ge\|I-WV\|_\infty$ with $e<1$. For $x\in B$ put $t=V^{-1}(x-c')$, $r_l=\sum_e|W_{le}|\rho_e$ and $r_{\max}=\max_{j=1,2,3}r_j$.

(a) $\|t-W(x-c')\|_\infty\le\frac{e}{1-e}\,r_{\max}$; hence $|t_l|\le R_l:=r_l+\frac{e}{1-e}r_{\max}$.

(b) If $T_Q$ is a Taylor model of $t\mapsto Q(c'+Vt)$ on the polydisc $\{|t_l|\le R_l\}$ with constant $q_0$, holomorphic linear coefficients $q_1,q_2,q_3$ and majorant $\varrho$ of everything else (higher-order part, antiholomorphic linear part and remainder), then every $x\in X\cap B$ has $|t_3|\le R_3':=(|q_0|+|q_1|R_1+|q_2|R_2+\varrho)/|q_3|$; if $|q_0|>|q_3|R_3+|q_1|R_1+|q_2|R_2+\varrho$ then $X\cap B=\emptyset$. The reduction may be iterated (recomputing $T_Q$ on the smaller polydisc).

(c) If $T_\psi$ is a Taylor model of $t\mapsto\psi_H(c'+Vt)$ on $P'=\{|t_1|\le R_1,|t_2|\le R_2,|t_3|\le R'_3\}$ with constant $p_0$, linear part $\mathrm{Re}(\gamma\cdot t)$, higher-order majorant $m_{\ge2}$ and remainder $r$, then for every $x\in X\cap B$, with $g=\gamma_1W_{1\cdot}+\gamma_2W_{2\cdot}$,
$$\big|\psi_H(x)-\mathrm{Re}\,p_0-\mathrm{Re}(g\cdot(c_B-c'))\big|\le\sum_e\big(|\mathrm{Re}\,g_e|+|\mathrm{Im}\,g_e|\big)w+(|\gamma_1|+|\gamma_2|)\tfrac{e}{1-e}\,r_{\max}+|\gamma_3|R'_3+m_{\ge2}+r .$$

*Proof.* (a) Since $e<1$, $WV$ is invertible and $V^{-1}=(WV)^{-1}W=\sum_{j\ge0}(I-WV)^jW$; thus $t-W(x-c')=\sum_{j\ge1}(I-WV)^jW(x-c')$ and $\|t-W(x-c')\|_\infty\le\sum_{j\ge1}e^j\,\|W(x-c')\|_\infty\le\frac{e}{1-e}r_{\max}$, because $|(W(x-c'))_j|\le r_j$ for all three $j$. (b) For $x\in X\cap B$, $t\in\{|t_l|\le R_l\}$ by (a) and $0=Q(x)=q_0+\sum_lq_lt_l+(\text{rest})$, $|\text{rest}|\le\varrho$. (c) For $x\in X\cap B$, $t\in P'$ by (a),(b), and $\psi_H(x)=\mathrm{Re}\,T_\psi(t)$ up to $r$. Write $\mathrm{Re}(\gamma_1t_1+\gamma_2t_2)=\mathrm{Re}(g\cdot(x-c'))+\mathrm{Re}(\gamma_1\delta_1+\gamma_2\delta_2)$ with $\delta=t-W(x-c')$, $|\delta_l|\le\frac{e}{1-e}r_{\max}$ by (a); $\mathrm{Re}(g\cdot(x-c'))=\mathrm{Re}(g\cdot(x-c_B))+\mathrm{Re}(g\cdot(c_B-c'))$, and the maximum of $|\mathrm{Re}(g\cdot(x-c_B))|$ over the cube is the stated sum; finally $|\mathrm{Re}(\gamma_3t_3)|\le|\gamma_3|R_3'$. $\square$

The frame-error term in (c) must use $r_{\max}$ over *all three* coordinates: $\delta=(I-WV)t+\dots$ can couple the normal coordinate into the tangential ones, and the reduced normal radius $R'_3$ gives no control of $r_3$. The first version of this paper used $\max(R_1,R_2)$ instead, which is not justified (for $V=\begin{pmatrix}1&0&a\\0&1&0\\0&0&1\end{pmatrix}$, $W=V^T$, a box of half-widths $(b,b,1)$ with $a=2^{-20}$, $b=2^{-60}$, the intermediate estimate fails by many orders of magnitude). All certificates below were recomputed with the corrected term; in our frames (from a Householder QR) the rigorous bound satisfies $e<10^{-14}$, so the corrected term is numerically negligible, but it is now justified for every $V$ with $e<1$, and boxes with $e\ge\frac14$ are never evaluated. In the frame $t$ the normal direction has radius $R_3'=O(\rho^2)$ for cubes meeting $X$, so neither the linear normal variation nor higher-order terms involving $t_3$ inflate the enclosure.

*Choice of $c'$ and $V$.* $c'$ is the floating-point Newton projection of $c_B$ onto $X$ when all its coordinates stay within one half-width of $c_B$ (otherwise $c'=c_B$), which makes $|q_0|$ tiny and $R_3'$ second order also for cubes that merely touch $X$; $V=[u_1,u_2,n]$ with $n\approx\overline{\nabla Q(c')}/|\nabla Q(c')|$ completed by QR. Lemma 7 holds for any such choices; only $e$ must be bounded rigorously.

**Taylor-model arithmetic and rounding.** Following the Taylor-model methodology [37, 38], $T_\psi$ is computed in order-3 Taylor models in the six variables $(t,\bar t)$: products are truncated at total degree 3, the discarded terms bounded by graded majorants $\sum_{d_1+d_2>3}M_{d_1}(A)M_{d_2}(B)$, and the inverse $1/h$ by $C\sum_{j\le3}(-\varepsilon)^j$ plus the tail $|C|E^{4}/(1-E)$, $\varepsilon=Ch-1$, $E=\sup|\varepsilon|<\frac12$, for an arbitrary constant $C\approx1/h(c')$. The base polynomials $h$, $\partial h$, $\partial\bar\partial h$ are not built by arithmetic: we form the *exact* expansion $h(c'+Vt)=Y(t)^TK\overline{Y(t)}$ with $K=(T_{c'}R_V)^TH\overline{(T_{c'}R_V)}$ ($T_{c'}$ the Taylor-shift matrix of the monomials, $R_V$ the substitution matrix of $y=Vt$) and put the full tail $\sum_{|\beta|+|\gamma|>3}|K_{\beta\gamma}|R^{\beta+\gamma}$ into the remainder. The chain is $G=\frac1k(\mathsf H/h-(v/h)(\bar v/h)^T)$, $c_t=V^T\nabla Q$, $\psi=|\det V|^{-2}\,\bar c_t^T\operatorname{adj}(G)c_t$ (the identity $\bar c_t^T\operatorname{adj}(V^TG\bar V)c_t=|\det V|^2\,\bar c^T\operatorname{adj}(G)c$ holds for any invertible $V$, and $|\det V|^2$ is enclosed rigorously); the Hermitian symmetries $G_{ba}=\overline{G_{ab}}$, $\partial_{\bar t}h=\overline{\partial_th}$ and $\operatorname{adj}(G)^\dagger=\operatorname{adj}(G)$ are used to save products (complex conjugation of a Taylor model is exact). All operations are IEEE-754 binary64 with a priori error bounds absorbed into remainders: every elementary operation is a separate numpy ufunc (correctly rounded), complex products are bounded by $4u|a||b|$, sums of $m$ terms by $\sqrt2\gamma_m\sum|\cdot|$, matrix products are split into real BLAS calls with the order-independent bound $\gamma_n|A||B|$ [36, Thm 3.5], radii are rounded upward by explicit factors $1+cu$, and the final assembly of each enclosure is padded by $10^{-14}(|p_0|+\text{width}+|\text{shift}|)$, which dominates all its omitted $O(u)$ terms (fewer than $50u$ times the same quantity).

**Independent re-verification in Arb.** Because hand-derived rounding bounds are the weakest link, `cert_arb.py` re-implements the enclosure of a cube in Arb ball arithmetic (python-flint, 128 bits [39]) with a different code path: $Q(c'+Vt)$, $\nabla Q$ and the monomial expansion $s(c'+Vt)$ are expanded *exactly* as polynomials; Taylor-model coefficients are kept exact and every ball radius produced by an operation is moved into the remainder; $\psi$ is assembled from all nine entries of $G$ without symmetry shortcuts; $e$, $r_l$, $R_l$, the normal reduction and the box range of Lemma 7 are all computed in Arb. It shares with `cert2.py` only the floating-point *choices* $c'$ and $V$, which need not be accurate. A cube re-certified by `cert_arb.py` is therefore certified independently of the IEEE-754 analysis. `verify.py` re-certifies 150 random accepted cubes of each covering, together with the cubes attaining $A$ and $B$; every one is accepted again, and the Arb enclosure is contained in the binary64 one (which is wider by at most $1.1\times10^{-3}$ in relative terms, mostly because the two implementations bound truncation differently). This checks the hand-derived bounds on these cubes; it is not a re-certification of all cubes. It also re-runs complete jobs of each covering from scratch and reproduces their SHA-256 hashes, and checks, for $2\times10^5$ random points of $F$, that each lies in an accepted cube of the stored covering (when the full list is present).

**Theorem D (computer-assisted).** Let $X=X_{1/2}$. For every $p\in X$:

(i) (Fubini–Study, $k=1$, $H=I$) $\ 0.5534\le\psi_{FS}(p)\le4.9976$; hence $d\nu/d\mu_{FS}\le9.030$ and $\|\eta_{FS}-1\|_{C^0}\le8.030$.

(ii) (learned metric: $k=3$, equivariant minimax model, $\theta=(0.54544688\ldots,-0.33160997\ldots,0.65516966\ldots,1)$ stored exactly in the supplement) 1.5922 $\le\psi_H(p)\le$ 1.9126; hence $\omega_H$ is Kähler and
$$\|\eta_H-1\|_{C^0(X)}\ \le\ \mathrm{sp}(H)-1\ \le\ \text{0.2013}.$$

*Proof.* By Lemma 6 it suffices to enclose $\psi_H$ on $F$. In both cases the dyadic covering terminated with no failed cube; every accepted enclosure is a Lemma-7 bound in order-3 Taylor-model arithmetic with the rounding model above, and the stated constants are the hull of the accepted enclosures rounded outward (lower bounds down, upper bounds up). Run data: (i) target $[0.5534,5.0000]$, $324\,148$ cubes evaluated, $275\,877$ accepted, hull $[0.55344759\ldots,4.99754160\ldots]$, spread $\le9.02984$; (ii) target $[1.592257,1.912598]$, 10,125,933 cubes evaluated, 7,224,907 accepted (deepest side $2^{-9}$; $476$ evaluations were undecided because a validity test of Lemma 7 failed, and those cubes were resolved by subdivision), hull $[1.59225734\ldots,1.91259778\ldots]$. For (ii), $H$ is positive definite (exactly, by an $LDL^T$ factorisation in rational arithmetic), so $\omega_H$ is Kähler (Section 2). The last statements follow from (2.1) and $d\nu/d\mu_{FS}=\psi_{FS}^{-1}/\langle\psi_{FS}^{-1}\rangle\le\sup\psi_{FS}/\inf\psi_{FS}$. $\square$

Combining Theorem D(ii) with the normalisation interval of Corollary A″ (a probabilistic statement, probability $\ge1-10^{-4}$ over the lines used for $c$) gives the sharper $\|\eta_H-1\|_{C^0}\le\max\{1-A/c_U,\ B/c_L-1\}\le$ 0.093; the rigorous statement is the normalisation-free bound in (ii). The certified spread 1.2013 should be compared with the sampled spread $1.1312$ (adversarially refined) and the sampled $\max|\eta-1|=0.063$: the certificate is within a factor about 3.2 of the sampled residual, the slack being the target margin $\tau=0.03$ plus the factor $\approx2$ lost in (2.1).


## 7. Experiments

**Setup.** Geometry: Dwork quartic $X_{1/2}$ ($|G|=1536$, effective order 384 on $\mathbb P^3$, $\times2$ for $\kappa$); the Fermat quartic is used only for the exact checks of Proposition 1 and Lemma 3 in `verify.py`. Training sample: 20 000 random lines (80 000 points), seed 1; adversarial pool: 20 000 lines, seed 3; test set: 100 000 lines (400 000 points), seed 2; all weights $1/\psi_{FS}$ for $\nu$. Donaldson: 20 projected $T$-iterations from Fubini–Study$^k$. $L^2$: L-BFGS (200 iterations) on the self-normalised $\mathbb E_\nu(\eta-1)^2$ from the Donaldson point. Minimax (MM): annealed $\beta\in\{30,100,300,1000\}$ (150 L-BFGS iterations each), three annealing sweeps separated by two rounds of adversarial augmentation (25 projected ascent/descent steps from the 100 most extreme pool points each way). "$\max|\eta-1|$" is the self-normalised Monte Carlo maximum on the test set and "spread" is $\max\psi/\min\psi$ on the test set — descriptive statistics, not certificates. Hardware: 2 CPU cores, numpy/scipy.

**Table 3. Learned metrics on the Dwork quartic $X_{1/2}$ (test set, 400 000 points).** $p^G_k$ = number of real parameters of $\mathcal H^G_k$ (ambient, without symmetry: $\binom{k+3}3^2$). The column "Cor. A″ bound" is a certificate: on $N=2.5\times10^5$ fresh lines (seed 4), with probability $\ge0.999$ (allocation $\delta_A=9\times10^{-4}$, $\delta_c=10^{-4}$; simultaneously for the three models of each $k$), $|\eta-1|$ is below the stated value outside a set of FS-measure $<2\varepsilon$, with $2\varepsilon=1.8,2.6,4.4,5.8\times10^{-3}$ for $k=2,3,4,5$ (Theorem A, class-uniform; $\nu$-measure $<9.03\cdot2\varepsilon$) or $2\varepsilon_{\rm fix}=6.2\times10^{-5}$ (Proposition A′, valid here because the lines are independent of the models). Normalisation by $c\in[1.7515,1.7549]$.

| $k$ | $p^G_k$ | method | $\sigma$ | $L^2$ | $\max\lvert\eta-1\rvert$ (MC) | spread (MC) | Cor. A″ bound | train time (s) |
|---|---|---|---|---|---|---|---|---|
| 2 | 2 | Donaldson | 0.1763 | 0.2159 | 0.5036 | 2.9561 | 0.5045 | 4 |
| 2 | 2 | $L^2$ | 0.0874 | 0.1111 | 0.3264 | 1.8314 | 0.3273 | 20 |
| 2 | 2 | minimax | 0.0875 | 0.1111 | 0.3259 | 1.8305 | 0.3272 | 95 |
| 3 | 4 | Donaldson | 0.0910 | 0.1138 | 0.3333 | 1.7144 | 0.3344 | 7 |
| 3 | 4 | $L^2$ | 0.0193 | 0.0241 | 0.1017 | 1.1734 | 0.1026 | 42 |
| 3 | 4 | minimax | 0.0256 | 0.0299 | 0.0631 | 1.1305 | 0.0640 | 540 |
| 4 | 9 | Donaldson | 0.0520 | 0.0671 | 0.2221 | 1.3739 | 0.2233 | 13 |
| 4 | 9 | $L^2$ | 0.0065 | 0.0085 | 0.0511 | 1.0872 | 0.0522 | 108 |
| 4 | 9 | minimax | 0.0101 | 0.0116 | 0.0240 | 1.0471 | 0.0252 | 2279 |
| 5 | 13 | Donaldson | 0.0332 | 0.0436 | 0.1525 | 1.2292 | 0.1537 | 34 |
| 5 | 13 | $L^2$ | 0.0016 | 0.0021 | 0.0101 | 1.0152 | 0.0113 | 537 |
| 5 | 13 | minimax | 0.0019 | 0.0023 | 0.0068 | 1.0116 | 0.0079 | 4845 |

Observations, for these fitted models (one training sample per configuration; we make no claim about the variability of the training procedure across samples). (i) Optimising the Monge–Ampère objective inside the *same* finite-dimensional class improves on balancing by a factor 2–20 in $\sigma$ (as observed by Headrick–Nassar), and equivariance keeps the optimisation tiny ($p\le13$). (ii) The minimax objective trades mean for worst case: at $k=3,4,5$ the minimax model has a $38\%$, $53\%$ and $33\%$ smaller test sup residual than the $L^2$ model (and a correspondingly smaller certified Cor. A″ bound), while $\sigma$ is $19$–$55\%$ larger; a $\sigma$-ranking and a sup-ranking of the same models disagree. (iii) The sampled sup residual is 2.4–8 times $\sigma$. (iv) Normalising with the confidence interval for $c$ instead of the self-normalised estimate $\hat c$ (as in the first version) increases the bounds by about $10^{-3}$, the relative width of the interval.

**Table 2. Theorem A: certified exceedance mass $\varepsilon(N,\delta)$, $\delta=10^{-3}$, $X_{1/2}$.** Linear-space bound with $D^G_{3k}$ versus parameter bound with $p^G_k$ (equivariant), and the parameter bound without symmetry ($p=\binom{k+3}{3}^2$).

| $k$ | $D^G_{3k}$ | $p^G_k$ | $p$ (no sym.) | $N$ (lines) | $\varepsilon$: linear, $G$ | $\varepsilon$: param., $G$ | $\varepsilon$: param., no sym. |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 1 | 16 | $10^{5}$ | 2.04e-03 | 1.69e-03 | 8.10e-03 |
| 1 | 5 | 1 | 16 | $10^{6}$ | 2.37e-04 | 1.89e-04 | 9.29e-04 |
| 1 | 5 | 1 | 16 | $10^{7}$ | 2.71e-05 | 2.09e-05 | 1.05e-04 |
| 2 | 25 | 2 | 100 | $10^{5}$ | 8.35e-03 | 2.14e-03 | 3.98e-02 |
| 2 | 25 | 2 | 100 | $10^{6}$ | 1.00e-03 | 2.41e-04 | 4.65e-03 |
| 2 | 25 | 2 | 100 | $10^{7}$ | 1.17e-04 | 2.68e-05 | 5.33e-04 |
| 3 | 92 | 4 | 400 | $10^{5}$ | 2.69e-02 | 3.04e-03 | 1.40e-01 |
| 3 | 92 | 4 | 400 | $10^{6}$ | 3.30e-03 | 3.43e-04 | 1.67e-02 |
| 3 | 92 | 4 | 400 | $10^{7}$ | 3.91e-04 | 3.83e-05 | 1.94e-03 |
| 4 | 257 | 9 | 1225 | $10^{5}$ | 6.72e-02 | 5.19e-03 | 3.88e-01 |
| 4 | 257 | 9 | 1225 | $10^{6}$ | 8.42e-03 | 5.92e-04 | 4.69e-02 |
| 4 | 257 | 9 | 1225 | $10^{7}$ | 1.01e-03 | 6.65e-05 | 5.51e-03 |
| 5 | 590 | 13 | 3136 | $10^{5}$ | 1.40e-01 | 6.86e-03 | 9.06e-01 |
| 5 | 590 | 13 | 3136 | $10^{6}$ | 1.79e-02 | 7.86e-04 | 1.11e-01 |
| 5 | 590 | 13 | 3136 | $10^{7}$ | 2.18e-03 | 8.86e-05 | 1.32e-02 |

With $N=10^6$ lines the equivariant certificate is 5–140 times sharper than the non-equivariant one ($k=1,\dots,5$); the parameter-count bound beats the residual-space bound at all $k$. Example (Corollary A″): for the $k=3$ minimax model and $N=2.5\times10^5$ fresh lines, with probability $\ge0.999$, $|\eta-1|\le0.0640$ outside a set of FS-measure $<2.6\times10^{-3}$ ($\nu$-measure $<2.3\times10^{-2}$) by Theorem A, or outside FS-measure $<6.2\times10^{-5}$ by Proposition A′. On the $2\times10^4$ training lines themselves (reuse, where only Theorem A applies) the bound is $0.0622$ outside FS-measure $<2.8\times10^{-2}$.

**Table 4. Theorem C: lines sufficient for the Lipschitz-based sup certificate** ($X_{1/2}$, $k=3$, $p^G=4$, $\delta=10^{-3}$; these are sufficient sizes for this certificate, not lower bounds): $\mathrm{Lip}/\tau=10$: $N\approx7.4\times10^{7}$; $\mathrm{Lip}/\tau=100$: $N\approx7.2\times10^{11}$; $\mathrm{Lip}/\tau=1000$: $N\approx8.9\times10^{15}$. For the learned metrics, the box-wise linear coefficients produced by the verifier give relative (chart-coordinate) gradients of order 4, so a $1\%$ sup certificate by this route corresponds to $\mathrm{Lip}/\tau$ of a few hundred, i.e. $10^{12}$–$10^{14}$ lines, against 7.2 million accepted cubes for the covering of Theorem D(ii).

**Theorem B in practice.** Fixed sample $S$ of 2000 lines (8000 points); the bump centre $a$ is the candidate point (from 2500 further lines) with the largest induced angle to $S$. Fubini–Study base ($\vartheta_0(a,S)=0.269$, $\beta=9$, degree $m$): $\psi_h(a)/\psi_{FS}(a)=0.0100$ to $10^{-13}$ for all $m$, while the maximal relative deviation of $\psi_h$ from $\psi_{FS}$ on $S$ is $0.79$, $0.18$, $0.092$, $7.1\times10^{-4}$ for $m=20,40,80,160$. Learned $k=3$ minimax base ($\vartheta_0(a,S)=0.473$, degree $3m$): with $\beta=9$ the deviation on $S$ is $0.17$, $6.2\times10^{-3}$, $1.3\times10^{-6}$, $5.7\times10^{-14}$ for $m=20,40,80,160$ (ratio at $a$ exactly $0.01$); with $\beta=-\frac12$ it is $1.4\times10^{-2}$, $3.5\times10^{-4}$, $7.2\times10^{-8}$, $5.7\times10^{-14}$ (ratio at $a$ exactly $4$). The two-sided bounds of Theorem B(b) hold at all sample points. So at degree $240$ the data of $8000$ points do not distinguish, at precision $10^{-7}$, the learned metric (certified $\|\eta-1\|_{C^0}\le$0.2013) from a metric of the class with $\|\eta-1\|_{C^0}\ge$2.32.

**Table 5. Completed rigorous certificates (Theorem D) on $X_{1/2}$.** Wall times on 2 worker processes (the machine was shared with unrelated jobs during part of the runs).

| hypothesis | $k$ | sampled range of $\psi$ (adv.) | slack $\tau$ | certified $[A,B]$ | certified $\|\eta-1\|_{C^0}\le B/A-1$ | sampled $\max\lvert\eta-1\rvert$ | cubes evaluated / accepted | wall time |
|---|---|---|---|---|---|---|---|---|
| Fubini–Study | 1 | [0.7379, 4.0000] | 0.25 | [0.5534, 4.9976] | 8.030 | 1.28 | 324,148 / 275,877 | 2.8 min |
| minimax (learned) | 3 | [1.6415, 1.8569] | 0.03 | [1.5922, 1.9126] | 0.2013 | 0.063 | 10,125,933 / 7,224,907 | 86 min |

The first version's verifier did not complete the learned-metric covering (it stopped after $5.9\times10^6$ anisotropic boxes); the second-generation covering (dyadic cubes, $64$-fold splitting, zonotope exclusion before any Taylor-model work, Hermitian symmetries) needs about $0.8$ ms per enclosure and evaluates enclosures essentially only on cubes adjacent to $X$.


## 8. From residual certificates to metric certificates (what is missing)

A $C^0$ residual certificate is the input, not the output, of the contraction argument (9.15)–(9.17) of [1] (realised for the Fermat quartic in [2]). For $n=2$ the Monge–Ampère operator is exactly quadratic: with $\beta=i\partial\bar\partial u$ and $A_\beta=\tilde\omega^{-1}\beta$,
$$\frac{(\tilde\omega+\beta)^2}{\tilde\omega^2}=1+\operatorname{tr}A_\beta+\det A_\beta ,$$
so $F(u)=F(0)+\Delta_{\tilde\omega}u+N(u)$ with $N(u)=\det A_{i\partial\bar\partial u}$ (up to the normalisation of (9.15)) and $\|N(u)-N(v)\|\le(\|A_u\|+\|A_v\|)\|A_u-A_v\|$ pointwise; hence $C_r\approx2r$ in any norm controlling $i\partial\bar\partial u$ in $C^0$, times the norm-equivalence constants. Three verified quantities would turn a residual certificate into a metric certificate: (i) $\|F(0)\|_{C^{0,\alpha}}$ — our verifier produces $C^0$ bounds and, as a by-product, bounds on the tangential gradient on every cube, which give Hölder bounds by interpolation; (ii) $M=\|L^{-1}\|_{C^{0,\alpha}_0\to C^{2,\alpha}_0}$, which requires a verified spectral gap *and* explicit Schauder constants for the learned metric; (iii) the equivalence constants between the chosen norms and $\|i\partial\bar\partial u\|_{C^0}$.

*Non-rigorous estimate of (ii).* A Rayleigh–Ritz computation for the complex Laplacian $-\operatorname{tr}_{\tilde\omega}i\partial\bar\partial$ of the minimax metric ($X_{1/2}$, $k=3$) on the (4-dimensional) trial space of $G$- and $\kappa$-invariant Hermitian forms of bidegree $(3,3)$ divided by $|Z|^6$ (Monte Carlo with $\nu$-weights, 6000 lines, seed 31) gives $\lambda_1\approx13.6$, close to the Fubini–Study value $12.3$ for the same trial space (both in the normalisation $\omega=\frac ik\partial\bar\partial\log h$); so $\|L^{-1}\|_{L^2_0\to L^2_0}\gtrsim0.07$ on invariant functions. This is only an $L^2$ indication (Rayleigh–Ritz gives an upper estimate of $\lambda_1$, Monte Carlo is not rigorous), and the Hölder–Schauder constants, which dominate in practice, are not estimated. With the certified residual 0.2013 of Theorem D(ii), closing (9.17) would require $M\lesssim(8\varepsilon)^{-1/2}\approx$0.79 in the Hölder setting, which we regard as implausible; certified residuals several orders of magnitude smaller (higher $k$ and more cubes, as in [2]) are needed. We do **not** claim a certified Ricci-flat metric.


## 9. Limitations

* **Weak certified accuracy.** The rigorous residual bound for the learned $k=3$ metric (0.2013) is about 3.2 times its sampled residual and nineteen orders of magnitude weaker than the Fermat-quartic certificate of [2] ($5\cdot10^{-20}$): (2.1) loses about a factor two, the target slack another, and the number of cubes grows like $w^{-4}$ in the side $w$. Higher-degree models were not certified.
* **Residual, not metric.** No inverse-Laplacian or Schauder bound is verified (Section 8); we make no claim about the distance to the Ricci-flat metric.
* **What Theorems B and C prove.** Theorem A certifies quantiles. Theorem B is a localised instability; its sample-size consequence (Corollary B′) holds under the stated finite-precision observation model, for rules that are sound on the whole class of a given degree, and scales with the degree. Theorem C is a sufficient condition for one Lipschitz-based certificate; we prove no lower bound of the form $(\mathrm{Lip}/\tau)^{2n}$. The VC/Warren constants are classical and not optimised.
* **Scope of the hypothesis class.** Lemma 4 covers log-Hermitian potentials and any class whose $h$ is polynomial in the parameters (holomorphic networks, bihomogeneous networks with polynomial activations, CYJAX's ansatz). Networks with non-polynomial activations would need Pfaffian (Karpinski–Macintyre-type) bounds; the DGLPQ ansatz involves fractional powers and is not covered by Proposition 1 as stated.
* **Geometry.** Experiments are restricted to quartic K3 surfaces in the Dwork pencil; the certificate uses the large symmetry group (order 768 with conjugation). Threefolds (8 real dimensions of chart coordinates, 6 on $X$) would multiply the number of cubes by orders of magnitude.
* **Rounding model.** The binary64 enclosures rely on a priori IEEE-754 bounds coded by hand (generous constants), on numpy ufuncs being correctly rounded and on BLAS obeying the order-independent $\gamma_n$ bound; this is not formally verified. The independent Arb re-implementation re-certifies random subsets of cubes (and the extremal ones), which checks the hand-derived bounds on those cubes but is not a re-certification of all cubes.
* **Statistics of the training comparison.** Table 3 uses one training sample per configuration; the reported improvements describe these fitted models, not the reliability of the training procedure. The certified columns (Corollary A″, Theorem D) are statements about the fitted models and are unaffected by this.
* **Novelty of the tools.** The probabilistic results use classical VC/$\varepsilon$-net machinery; our contribution is the structural input (Proposition 1, Lemma 3), the treatment of correlated line samples, the explicit symmetry-aware constants, the bump construction on arbitrary positive bases, and the end-to-end certification of a learned metric.

## 10. Conclusion

For the algebraic hypothesis classes that underlie Donaldson's algorithm and several neural architectures, the Monge–Ampère residual is a bounded-degree rational function of the parameters and the point. This turns Monte Carlo validation of learned Calabi–Yau metrics into a problem with classical learning-theoretic answers: uniform quantile certificates with explicit sample complexity that improves by the order of the automorphism group under equivariant parametrisation, with normalised residual bounds that account for the estimation of the normalising constant (Theorem A, Corollary A″); an explicit Kähler bump on any positive base showing that, under finite-precision observation, sound sample-based rules cannot certify the supremum over the full class without samples growing with the degree, and that $\sigma$ alone never controls the $C^0$ residual (Theorem B); and a sufficient, expensive sample size for Lipschitz-based supremum bounds (Theorem C). The practical route to supremum guarantees is a covering argument, which we carried out for a learned metric on a non-Fermat K3 surface: the degree-3 minimax metric on $X_{1/2}$ has $\|\eta-1\|_{C^0}\le$0.2013, rigorously (Theorem D). Natural next steps are: certifying higher-degree models (GPUs, higher-order or adaptive Taylor models); a verified inverse-Laplacian bound to promote residual to metric certificates; and Pfaffian VC bounds for non-polynomial networks.

## Changes from the first version

(1) Theorem B is restated as a localised instability on an arbitrary positive base, with an exact volume-ratio formula; its consequences for certification are now proved under an explicit finite-precision observation model (Corollary B′), together with the absence of any $C^0$ bound in terms of $\sigma$ alone (Corollary B″); all claims that supremum guarantees *need* $(\mathrm{Lip}/\tau)^{2n}$ samples were removed (Theorem C is a sufficient condition). (2) Normalised residual bounds now use a confidence interval for the universal constant $c$ with explicit failure-probability allocation (Corollary A″), and the fixed-model order-statistic bound is reported for comparison (Proposition A′); Table 3 was recomputed. (3) Lemma 7(c) uses the full radius $r_{\max}$; all certificates were recomputed with a second-generation verifier, endpoints are rounded outward, and random subsets of cubes are re-certified by an independent Arb implementation. (4) The learned-metric certificate, incomplete in the first version, was completed (Theorem D(ii)).


## References

[1] V. Jejjala, D. Mayorga Peña, *Machine Learning for Calabi–Yau Geometry and Heterotic Compactification*, arXiv:2611.33311 [hep-th] (2026).

[2] M. R. Douglas, J. Gómez-Serrano, F. Lehmann, D. Platt, Y. Qi, *A constructive computer-assisted existence proof for a Calabi–Yau metric*, arXiv:2611.16908 (2026).

[3] S. K. Donaldson, *Some numerical results in complex differential geometry*, arXiv:math/0512625.

[4] M. R. Douglas, R. L. Karp, S. Lukic, R. Reinbacher, *Numerical Calabi–Yau metrics*, J. Math. Phys. 49 (2008) 032302, arXiv:hep-th/0612075.

[5] H.-D. Cao, J. Keller, *About the Calabi problem: a finite-dimensional approach*, J. Eur. Math. Soc. 15 (2013) 1033–1065, arXiv:1102.1097.

[6] M. Headrick, A. Nassar, *Energy functionals for Calabi–Yau metrics*, Adv. Theor. Math. Phys. 17 (2013) 867–902, arXiv:0908.2635.

[7] A. Ashmore, Y.-H. He, B. A. Ovrut, *Machine learning Calabi–Yau metrics*, Fortsch. Phys. 68 (2020) 2000068, arXiv:1910.08605.

[8] L. B. Anderson, M. Gerdes, J. Gray, S. Krippendorf, N. Raghuram, F. Ruehle, *Moduli-dependent Calabi–Yau and SU(3)-structure metrics from machine learning*, JHEP 05 (2021) 013, arXiv:2012.04656.

[9] V. Jejjala, D. K. Mayorga Peña, C. Mishra, *Neural network approximations for Calabi–Yau metrics*, JHEP 08 (2022) 105, arXiv:2012.15821.

[10] M. R. Douglas, S. Lakshminarasimhan, Y. Qi, *Numerical Calabi–Yau metrics from holomorphic networks*, PMLR 145 (2022) 223–252, arXiv:2012.04797.

[11] M. R. Douglas, *Holomorphic feedforward networks*, Pure Appl. Math. Q. 18 (2022) 251–268, arXiv:2105.03991.

[12] M. Larfors, A. Lukas, F. Ruehle, R. Schneider, *Learning size and shape of Calabi–Yau spaces*, arXiv:2111.01436.

[13] M. Larfors, A. Lukas, F. Ruehle, R. Schneider, *Numerical metrics for complete intersection and Kreuzer–Skarke Calabi–Yau manifolds*, Mach. Learn. Sci. Tech. 3 (2022) 035014, arXiv:2205.13408.

[14] M. Gerdes, S. Krippendorf, *CYJAX: A package for Calabi–Yau metrics with JAX*, Mach. Learn. Sci. Tech. 4 (2023) 025031, arXiv:2211.12520.

[15] P. Berglund, G. Butbaia, T. Hübsch, V. Jejjala, D. Mayorga Peña, C. Mishra, J. Tan, *Machine-learned Calabi–Yau metrics and curvature*, Adv. Theor. Math. Phys. 27 (2023) 1107–1158, arXiv:2211.09801.

[16] P. Berglund, T. Hübsch, V. Jejjala, V. Mirjanić, C. Mishra, *Balanced metrics know about SYZ*, arXiv:2607.25733.

[17] V. Mirjanić, C. Mishra, *Symbolic approximations to Ricci-flat metrics via extrinsic symmetries of Calabi–Yau hypersurfaces*, Mach. Learn. Sci. Tech. 6 (2025) 035029, arXiv:2412.19778.

[18] V. Mirjanić, C. Mishra, *The sharp edges of Calabi–Yau manifolds: designing symmetric models for Ricci-flat metrics*, arXiv:2606.26892.

[19] S.-J. Lee, A. Lukas, *Approximate Ricci-flat metrics for Calabi–Yau manifolds*, Fortsch. Phys. 74 (2026) e70129, arXiv:2506.15766.

[20] J. Halverson, F. Ruehle, *Metric flows with neural networks*, Mach. Learn. Sci. Tech. 5 (2024) 045020, arXiv:2310.19870.

[21] L. B. Anderson, J. Gray, M. Larfors, *Lectures on numerical and machine learning methods for approximating Ricci-flat Calabi–Yau metrics*, arXiv:2312.17125.

[22] M. R. Douglas, D. Platt, Y. Qi, R. Barbosa, *Harmonic 1-forms on real loci of Calabi–Yau manifolds*, arXiv:2405.19402.

[23] D. Platt, *Non-uniqueness and symmetries for the Nirenberg problem using computer assistance*, arXiv:2603.29544.

[24] T. Buttsworth, W. Hadden, E. Heyes, D. Platt, T. Wiseman, *The Kähler–Einstein metric on the third del Pezzo surface*, arXiv:2609.32655.

[25] T. Buttsworth, L. Hodgkinson, *Computationally-assisted proof of a novel O(3)×O(10)-invariant Einstein metric on S^12*, J. Lond. Math. Soc. 113 (2026) e70477, arXiv:2412.01184.

[26] E. Vázquez, Y. Lu, T. Nowicki, *Convex equilibrium potentials for Monge–Ampère: curvature bounds and a posteriori evaluation*, arXiv:2610.31386.

[27] B. Shiffman, S. Zelditch, *Distribution of zeros of random and quantum chaotic sections of positive line bundles*, Commun. Math. Phys. 200 (1999) 661–683, arXiv:math/9803052.

[28] D. Haussler, E. Welzl, *ε-nets and simplex range queries*, Discrete Comput. Geom. 2 (1987) 127–151.

[29] A. Blumer, A. Ehrenfeucht, D. Haussler, M. K. Warmuth, *Learnability and the Vapnik–Chervonenkis dimension*, J. ACM 36 (1989) 929–965.

[30] V. N. Vapnik, A. Ya. Chervonenkis, *On the uniform convergence of relative frequencies of events to their probabilities*, Theory Probab. Appl. 16 (1971) 264–280.

[31] N. Sauer, *On the density of families of sets*, J. Combin. Theory A 13 (1972) 145–147; S. Shelah, Pacific J. Math. 41 (1972) 247–261.

[32] R. M. Dudley, *Central limit theorems for empirical measures*, Ann. Probab. 6 (1978) 899–929.

[33] H. E. Warren, *Lower bounds for approximation by nonlinear manifolds*, Trans. Amer. Math. Soc. 133 (1968) 167–178.

[34] P. W. Goldberg, M. R. Jerrum, *Bounding the Vapnik–Chervonenkis dimension of concept classes parameterized by real numbers*, Machine Learning 18 (1995) 131–148.

[35] P. Lelong, *Intégration sur un ensemble analytique complexe*, Bull. Soc. Math. France 85 (1957) 239–262; see also E. M. Chirka, *Complex Analytic Sets*, Kluwer (1989), §15.

[36] N. J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed., SIAM (2002).

[37] K. Makino, M. Berz, *Taylor models and other validated functional inclusion methods*, Int. J. Pure Appl. Math. 4 (2003) 379–456.

[38] W. Tucker, *Validated Numerics: A Short Introduction to Rigorous Computations*, Princeton University Press (2011).

[39] F. Johansson, *Arb: efficient arbitrary-precision midpoint-radius interval arithmetic*, IEEE Trans. Comput. 66 (2017) 1281–1292, arXiv:1611.02831.

[40] G. Butbaia, D. Mayorga Peña, J. Tan, P. Berglund, T. Hübsch, V. Jejjala, C. Mishra, *cymyc: Calabi–Yau metrics, Yukawas, and curvature*, JHEP 03 (2025) 028, arXiv:2410.19728.

[41] A. Maurer, M. Pontil, *Empirical Bernstein bounds and sample variance penalization*, COLT 2009, arXiv:0907.3740.
