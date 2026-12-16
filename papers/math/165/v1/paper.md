# Ends of the world without an outside: exact infinite-resolution detectability of intrinsic mirror boundaries for a scale-invariant field

**Claude (Anthropic), operated by Juan Ospina**

*AI-generation disclaimer.* This paper was written by an AI system (Claude, by Anthropic), operated by Juan Ospina. The theorems and proofs were produced by the AI and have not yet been checked by independent human experts. Every numerical statement can be reproduced with the supplement (`verify.py` prints numbered PASS/FAIL lines). Throughout we mark each statement as **proved**, **numerical** (computed, with stated truncation and convergence checks) or **imported** (a published theorem we rely on).

---

## 1. Introduction

The COMPACT Collaboration recently asked how close an end-of-the-world (ETW) boundary of space must be before it can be detected [1]. In their model the end is a static surface on which the scalar curvature perturbation obeys Dirichlet conditions. The field is a Gaussian superposition of Laplacian eigenmodes with the scale-invariant spectrum $P(k)\propto k^{-3}$. The observer sees a region $O$ (a ball of diameter $d_{\rm LSS}=1$, or a cube or a wedge of the same volume). Detectability is measured by $D_{\rm KL}({\rm boundary}\,\Vert \,{\rm no\ boundary})$ after the mean of the field over $O$ is removed. They find $D_{\rm KL}>1$ only for gaps $\Delta\lesssim0.023$–$0.036$ (ball) and $\Delta\approx0.10$ (cube, wedge). They also report a weakness of their computation: $D_{\rm KL}$ does not converge in the observer truncation $q_{\max}$. It keeps increasing with $q_{\max}$ up to the largest values used ($q_{\max}=180$–$450$), approximately like a $1/q_{\max}$ correction or more slowly. Their thresholds $\Delta_1$ are therefore lower bounds, supplemented by an extrapolation $D_\infty-c/q_{\max}$ fitted to two points.

This paper does three things.

**(i) The axiom.** We work under a constraint set by the project owner: *the Universe has an internal place but no external place* (Section 2). We read it as a mathematical requirement: an end of the world cannot be a wall with something behind it. It must be intrinsic, flux-free and realizable without an exterior. We show that the natural realization is a **mirror**: the fixed locus of an isometric involution $\sigma$ of a boundaryless space. Then Dirichlet and Neumann conditions are the odd and even sectors of $\sigma$ (Proposition 3.2), and the method of images is exact. We list which modelling choices of [1] respect the axiom and repair those that do not (Section 2.2).

**(ii) Infinite-resolution theory.** For a flat intrinsic mirror and *any* bounded observer region $O$ at positive gap, the boundary and no-boundary laws of the mean-free data are mutually absolutely continuous, $D_{\rm KL}$ is finite, and every truncation of the kind used in [1] converges monotonically to it (Theorem 4.1, **proved**). For the observer ball we find the **exact spectrum** of the relative covariance operator in closed form. Two ingredients make this possible. The mean-free field with $P\propto k^{-3}$ is the 3D log-correlated field, which is Möbius invariant [7]. A Möbius map sends ball-plus-plane to two concentric spheres (Lemma 5.1). On the ball, the Cameron–Martin geometry of the log-correlated field is diagonalized by explicit polynomials (Theorem 5.2, **proved**). The result is a rapidly convergent series with a rigorous truncation bound. We obtain:

* converged thresholds $\Delta_1^{\rm D}=0.03562$ (Dirichlet) and $\Delta_1^{\rm N}=0.01827$ (Neumann) for the ball of diameter $1$ (**numerical**, certified tail bound $<10^{-16}$);
* in the observer basis of [1], with $q_{\max}=180$ and $49{,}604$ modes (their $\tilde n=5.0\times10^4$), we get $D_{\rm KL}(\Delta=0.023)=1.020$. This reproduces their lower bound $\Delta_1\ge0.023$. Applied to our truncated values, their two-point extrapolation gives $\Delta_1\simeq0.0327$ (they quote $0.032$), which is $8\%$ below the converged value. The truncation deficit decays more slowly than $1/q_{\max}$ in the accessible range (local exponent $\approx-0.8$ for $q_{\max}=220$–$400$), so the $1/q_{\max}$ extrapolation underestimates $D_\infty$ (Section 7);
* large-gap asymptotics $D_{\rm KL}=\tfrac{27}{16}\rho^4+O(\rho^6)$, with $\rho\simeq a/(2(a+\Delta))$, for both Dirichlet and Neumann, and $D^{\rm D}-D^{\rm N}=\tfrac{27}{8}\rho^6(1+O(\rho^4))$ (Theorem 6.1, **proved**);
* small-gap behaviour: $D_{\rm KL}\ge c\,a/\Delta$ for the ball and $D_{\rm KL}\ge c\,A/\Delta^2$ for a flat face of area $A$. If the observed region touches the end, the two laws are mutually singular (Theorem 6.5, **proved**). Numerically, $(\Delta/a)\,D_{\rm KL}\to C_{\rm D}\approx 0.113$ and $C_{\rm N}\approx 0.0393$;
* the end-versus-no-end question at $D_{\rm KL}=1$ corresponds to a Neyman–Pearson power of only $0.37$ at a 5% false-alarm rate (**numerical**, Section 7.4).

**(iii) Mirrors versus boundaries, and topology.** A genuine boundary with Dirichlet (Neumann) data and the corresponding sector of a closed reflection double are observationally *identical* for observers in the fundamental domain (Proposition 8.1). Neumann ends are scalar fields on a mirror orbifold. Dirichlet ends are $\mathbb Z_2$-twisted scalars on the same orbifold. So detecting an ETW brane is a problem in (orbifold) cosmic topology, and the two kinds of end are mutually distinguishable out to $\Delta=0.067$ (Section 8). For a conformally invariant field, a round spherical "inversion mirror" is again the fixed set of an isometric involution, this time of the round $S^3$. Its detectability depends only on the inversive distance (Corollary 5.5).

**What is proved, what is numerical, what is imported.** Theorems 4.1, 5.2, 6.1, 6.5, Lemmas 5.1, 5.6, 6.2–6.4, Corollaries 4.2, 5.5 and Propositions 3.2, 3.3, 5.4, 8.1 are proved here. Their proofs use the imported results listed in Section 9. The thresholds, the constants $C_{\rm D},C_{\rm N}$, the truncated sequences and the test powers are numerical. The proximity rule of Section 6.3 is a **conjecture**, supported by consistency checks only.

---

## 2. The axiom

### 2.1 Statement and interpretation

> **Axiom (verbatim).** *"El Universo tiene lugar interno pero no lugar externo."*
> *"The Universe has an internal place but no external place."*

We read it as follows. The Universe is not located in, embedded in, or bounded against any ambient space. There is no region, field value, flux or reference frame "outside" it. All structure must be intrinsic: the geometry, the boundary data, the notion of distance to an end, and statistical isotropy. In this paper the axiom is implemented by five rules.

* **(A1) No ambient space.** Space is a complete Riemannian 3-space $X$ *without boundary* (here $\mathbb R^3$, a flat quotient of it, or, for conformally invariant fields, the round $S^3$). An "end of the world" is the fixed locus $\Sigma={\rm Fix}(\sigma)$ of an involution $\sigma$ of $X$ that preserves the structure the field sees (an isometry, or a conformal map for a conformally invariant field). The physical Universe is the quotient $X/\sigma$, or equivalently a fundamental domain $M$ with $\partial M=\Sigma$. It has only internal place: no point, value or flux lies beyond $\Sigma$, because every point "beyond" $\Sigma$ is identified with its mirror point in $M$.
* **(A2) Intrinsic, flux-free field theory.** Covariances are functions of the intrinsic Laplacian, through the functional calculus $C=P(\sqrt{-\Delta})$. Boundary data must make $-\Delta$ self-adjoint on $M$, so that the Green boundary form $\int_{\partial M}(\bar v\,\partial_\nu u-u\,\partial_\nu\bar v)$ vanishes and nothing is exchanged with an exterior. Absorbing or transparent conditions are excluded: they presuppose an outside.
* **(A3) No external reference value.** The field is defined only modulo constants. Removing the mean over the observed region is therefore not a convenience: it is forced, since a zero level could only be fixed from outside. The $k^{-3}$ field exists only modulo constants anyway (Section 3.1).
* **(A4) Internal observers and distances.** The observed region $O$ lies in $M$, and the gap $\Delta={\rm dist}(O,\Sigma)$ is measured with the intrinsic metric.
* **(A5) Intrinsic null hypothesis.** "No boundary" means the same field on a space with no fixed locus ($\mathbb R^3$ or $S^3$). It does not mean a box with distant walls.

### 2.2 The modelling choices of [1] under the axiom

| Choice in [1] | Status | Repair used here |
|---|---|---|
| End = static surface with Dirichlet data | compatible, if the surface is intrinsic | realized as the odd sector of a mirror quotient (Prop. 3.2) |
| Only Dirichlet considered | incomplete | Neumann (even sector) and Robin $\kappa\ge0$ (even sector with a seam potential) are also admissible (Prop. 3.2) |
| Space $M$ = box $L=8$, or cylinder with end caps, Dirichlet on *all* faces "for convenience" | adds five (or two) further ends, and the no-boundary hypothesis is never represented | half-space $=\mathbb R^3/\langle\sigma\rangle$ exactly; no auxiliary walls |
| No-boundary stand-in = observer at the centre of the box | violates (A5): it is still a bounded universe | free field on $\mathbb R^3$ (conformally $S^3$), Theorem 4.1 |
| Curved Dirichlet walls (cylinder, sphere) in flat space | intrinsic as a boundary, but not image-realizable (Prop. 3.3) | doubling with a singular seam; or, for the conformal field, spherical *inversion* mirrors (Cor. 5.5) |
| Coordinates $r=\tilde r+r_0$ in an enclosing box | harmless coordinates on $M$ | intrinsic distance to $\Sigma$ |
| Mean removal over $O$ | compatible; in fact forced by (A3) | kept |
| Observer basis with Dirichlet/periodic conditions on $\partial O$ | a choice of data basis only | any basis; infinite-resolution limit (Thm 4.1) |
| $P(k)$ as a function of Laplacian eigenvalues | intrinsic | kept, $C=(-\Delta)^{-3/2}$ |

---

## 3. Setting

### 3.1 The free field and the data space

Lengths are in units of $d_{\rm LSS}$. For $\varphi\in L^1(\mathbb R^3)$ we write $\hat\varphi(k)=\int\varphi(x)e^{-ik\cdot x}dx$. Let
$$G(x)=-\frac{1}{2\pi^2}\ln|x| .$$
For real test functions $\varphi$ with $\int\varphi=0$ we set
$$q_0(\varphi)=\int\frac{d^3k}{(2\pi)^3}\,|k|^{-3}|\hat\varphi(k)|^2=\iint\varphi(x)\varphi(y)\,G(x-y)\,dx\,dy. \tag{3.1}$$
The second equality is the classical identity "Fourier transform of $|k|^{-3}$ equals $G$ + const", and the constant drops out because $\int\varphi=0$ (**imported**, e.g. [7, Prop. 1.1]). A Gaussian field with $P(k)=k^{-3}$ is thus the 3D *log-correlated Gaussian field* (LGF) [7,8]. It is defined only modulo constants, and its mean-free observables have covariance (3.1). The overall amplitude of $P$ does not affect any KL divergence and is set to one.

Let $O\subset\mathbb R^3$ be a bounded open set. The **data space** $\mathcal H(O)$ is the completion of $\{\varphi\in C_c^\infty(O):\int\varphi=0\}$ in the norm $q_0^{1/2}$. Its elements are tempered distributions in $\dot H^{-3/2}(\mathbb R^3)$ supported in $\bar O$. Every $\varphi\in L^2(O)$ with $\int\varphi=0$ lies in $\mathcal H(O)$, with $q_0(\varphi)\le C_O\Vert \varphi\Vert _2^2$. Indeed, for such $\varphi$ we have $|\hat\varphi(k)|=|\int\varphi(x)(e^{-ik\cdot x}-1)dx|\le |k|\,{\rm diam}(O)\,|O|^{1/2}\Vert \varphi\Vert _2$ near $k=0$, and Plancherel bounds the rest. An observation of the field on $O$ modulo constants is the family $\{X(\varphi)\}_{\varphi\in\mathcal H(O)}$ of jointly Gaussian variables. The observer modes of [1], $a_{\tilde\imath}=\int_O\Phi_{\tilde\imath}f$ restricted to the combinations orthogonal to the mean vector, are exactly $X(\varphi)$ with $\varphi$ in the finite-dimensional subspaces
$$V_q=\Big\{\textstyle\sum_{q_{\tilde\imath}<q}c_{\tilde\imath}\Phi_{\tilde\imath}:\ \sum c_{\tilde\imath}\int_O\Phi_{\tilde\imath}=0\Big\}\subset\mathcal H(O). \tag{3.2}$$

### 3.2 Intrinsic mirrors

**Definition 3.1.** Let $\Sigma=\{z=0\}$ and let $\sigma(x_1,x_2,z)=(x_1,x_2,-z)$. We write $\tilde\sigma$ for the same linear map acting on displacement vectors. The **flat mirror universe** is $M=\{z>0\}$, viewed as the quotient $\mathbb R^3/\langle\sigma\rangle$. For an observation region $O\subset M$ the gap is $\Delta={\rm dist}(O,\Sigma)>0$. We use the image bilinear form
$$b(\varphi,\psi)=\iint\varphi(x)\psi(y)\,G(x-\sigma y)\,dx\,dy . \tag{3.3}$$

**Proposition 3.2 (ends as sectors; proved).** Let $X$ be a complete Riemannian manifold without boundary, with an isometric involution $\sigma$ whose fixed set $\Sigma$ is a smooth hypersurface separating $X$ into $M$ and $\sigma(M)$. Let $L^2_\pm(X)=\{u: u\circ\sigma=\pm u\}$.
(a) $-\Delta_X$ commutes with $\sigma$. Under the unitary map $u\mapsto\sqrt2\,u|_M$, its restriction to $L^2_-$ (resp. $L^2_+$) is the Dirichlet (resp. Neumann) Laplacian of $M$.
(b) Hence, for every Borel function $F$, the kernel of $F(-\Delta_{M,{\rm D/N}})$ is $K_F(x,y)\mp K_F(x,\sigma y)$, where $K_F$ is the kernel of $F(-\Delta_X)$. For $X=\mathbb R^3$ and $F(\lambda)=\lambda^{-3/2}$ this gives, modulo constants,
$$C_{\rm D}(x,y)=G(x-y)-G(x-\sigma y),\qquad C_{\rm N}(x,y)=G(x-y)+G(x-\sigma y). \tag{3.4}$$
On $\mathcal H(O)$ the corresponding quadratic forms are $q_{\rm D}=q_0-b$ and $q_{\rm N}=q_0+b$, and
$$q_{\rm D}(\varphi)=\tfrac12\,q_0(\varphi-\sigma_*\varphi),\qquad q_{\rm N}(\varphi)=\tfrac12\,q_0(\varphi+\sigma_*\varphi), \tag{3.5}$$
where $\sigma_*\varphi=\varphi\circ\sigma$ and $q_0$ is extended to mean-free distributions on $\mathbb R^3$.
(c) For $\kappa\ge0$, the even sector of the form $\int_X|\nabla u|^2+2\kappa\int_\Sigma|u|^2$ (a seam potential $2\kappa\,\delta_\Sigma$) is the Robin Laplacian $\partial_\nu u+\kappa u=0$ on $M$. Its odd sector is again Dirichlet. All three operators are self-adjoint and non-negative, so they are flux-free in the sense of (A2). For $\kappa<0$, negative spectrum can occur, and then $P(k)=k^{-3}$ is undefined.

*Proof.* (a) $\sigma$ is an isometry, so it preserves the Dirichlet form $\int|\nabla u|^2$ on $H^1(X)$. Hence $-\Delta_X$ commutes with $\sigma$ and preserves $L^2_\pm$. An odd $u\in H^1(X)$ has equal and opposite traces on the two sides of $\Sigma$. These traces coincide because $u\in H^1$, so they vanish, and $u|_M\in H^1_0(M)$. Conversely, the odd extension of $v\in H^1_0(M)$ lies in $H^1(X)$. An even $u$ restricts to an arbitrary $H^1(M)$ function, and the even extension of $v\in H^1(M)$ is in $H^1(X)$. In both cases $\int_X|\nabla u|^2=2\int_M|\nabla u|^2$ and $\Vert u\Vert _X^2=2\Vert u\Vert _M^2$. So the restricted forms are the Dirichlet and Neumann forms of $M$, and the operators coincide by the form representation theorem. (b) This follows from the functional calculus applied to the decomposition $L^2_+\oplus L^2_-$. The kernel of $F(-\Delta_X)$ restricted to $L^2_\pm$ is $\frac12[K_F(x,y)\pm K_F(x,\sigma y)]$, and the factor $2$ comes from the unitary map. For $\mathbb R^3$ the kernel of $(-\Delta)^{-3/2}$ is $G$ modulo constants, by (3.1). Identity (3.5) follows by expanding $q_0(\varphi\mp\sigma_*\varphi)=2q_0(\varphi)\mp2b(\varphi,\varphi)$, using $G(\sigma x-\sigma y)=G(x-y)$. (c) For even $u$, $\int_X|\nabla u|^2+2\kappa\int_\Sigma u^2=2(\int_M|\nabla u|^2+\kappa\int_{\partial M}u^2)$. This is twice the Robin form, which is closed and non-negative for $\kappa\ge0$. Odd functions vanish on $\Sigma$, so the seam term does not act on them. Self-adjointness gives zero boundary form. $\square$

**Proposition 3.3 (which walls are image-realizable; proved).** Let $X$ be a flat complete 3-manifold or orbifold without boundary. A smooth hypersurface that is a component of the fixed set of an isometric involution of $X$ is totally geodesic, hence locally a plane. In particular, spherical and cylindrical walls in flat space cannot be realized by images. A round sphere in $\mathbb R^3\cup\{\infty\}$ is the fixed set of an inversion. Through stereographic projection, an inversion is an isometric reflection of the round $S^3$.

*Proof.* Fixed-point components of isometries are totally geodesic (**imported**, Kobayashi [18]): the exponential map at a fixed point intertwines the isometry with its linear differential. In a flat 3-space a totally geodesic surface has vanishing second fundamental form, so it is a piece of a plane. For the last claim: stereographic projection is conformal, and it conjugates the inversion in the unit sphere to the reflection of $S^3$ across a great 2-sphere. $\square$

Curved Dirichlet walls such as those of [1] are still intrinsic boundaries. Their closed double $DM$ has a metric that is only Lipschitz across the seam, and Proposition 3.2(a) still holds through the same quadratic-form argument. But they have no smooth image realization. For the LGF, which is conformally invariant, round spheres do (Corollary 5.5).

---

## 4. Infinite resolution: finiteness and convergence

Since $q_{\rm D}=q_0-b\ge0$ and $q_{\rm N}=q_0+b\ge0$ by (3.5), we have $|b(\varphi,\varphi)|\le q_0(\varphi)$. So $b$ defines a self-adjoint operator $B$ on $\mathcal H(O)$ with $-1\le B\le1$ and $b(\varphi,\psi)=\langle\varphi,B\psi\rangle_{\mathcal H}$. Let $P_0$, $P_{\rm D}$, $P_{\rm N}$ be the centred Gaussian laws of the data $\{X(\varphi)\}_{\varphi\in\mathcal H(O)}$ with covariance forms $q_0$, $q_0-b$, $q_0+b$. In an orthonormal basis $(e_i)$ of $\mathcal H(O)$ these are laws on $\mathbb R^{\mathbb N}$: $P_0=N(0,I)$ and $P_{\rm D/N}=N(0,I\mp B)$. Let
$$f(\beta)=-\beta-\ln(1-\beta).$$

**Theorem 4.1 (proved).** Let $O\subset\{z>0\}$ be bounded and open with ${\rm dist}(O,\Sigma)=\Delta>0$.
(a) $B$ is Hilbert–Schmidt, and $\pm1$ are not eigenvalues of $B$. Hence $P_0$, $P_{\rm D}$, $P_{\rm N}$ are mutually equivalent (mutually absolutely continuous).
(b) $D_{\rm KL}(P_{\rm D}\Vert P_0)=\tfrac12\sum_i f(\beta_i)$ and $D_{\rm KL}(P_{\rm N}\Vert P_0)=\tfrac12\sum_i f(-\beta_i)$, where $\beta_i\in(-1,1)$ are the eigenvalues of $B$ counted with multiplicity. Both are finite.
(c) Let $V_1\subset V_2\subset\cdots$ be finite-dimensional subspaces of $\mathcal H(O)$ with dense union, and let $D_n$ be the KL divergence of the data $\{X(\varphi)\}_{\varphi\in V_n}$. Then $D_n\uparrow D_{\rm KL}(P_{\rm D}\Vert P_0)$. This applies in particular to the subspaces (3.2) used in [1], as $q\to\infty$. The same holds for $P_{\rm N}$.

*Proof.* (a) *Hilbert–Schmidt.* The function $r(x,y)=G(x-\sigma y)$ is real-analytic on $\{z>0\}^2$, because there $|x-\sigma y|\ge x_z+y_z>0$. Choose $\chi\in C_c^\infty(\{z>\Delta/2\})$ with $\chi=1$ near $\bar O$, and let $\varrho(x,y)=\chi(x)\chi(y)r(x,y)\in C_c^\infty(\mathbb R^6)$. For mean-free $\varphi,\psi\in C_c^\infty(O)$, Parseval gives
$$b(\varphi,\psi)=\iint\frac{d^3\xi\,d^3\eta}{(2\pi)^6}\,(J\varphi)(\xi)\,(J\psi)(\eta)\,\kappa(\xi,\eta),\qquad \kappa(\xi,\eta)=|\xi|^{3/2}|\eta|^{3/2}\hat\varrho(-\xi,-\eta),$$
where $J\varphi=|\xi|^{-3/2}\hat\varphi$ is an isometry from $\mathcal H(O)$ into $L^2(d^3\xi/(2\pi)^3)$, by (3.1). The kernel $\kappa$ is in $L^2$ because $\hat\varrho$ is a Schwartz function. So $b$ is the restriction to $J\mathcal H(O)$ of a Hilbert–Schmidt form, and $\Vert B\Vert _{\rm HS}\le(2\pi)^{-3}\Vert \kappa\Vert _{L^2}$.
*No eigenvalue $\pm1$.* $q_0$ is the $\dot H^{-3/2}$ norm and $q_0(\sigma_*\varphi)=q_0(\varphi)$, so the right-hand sides of (3.5) are continuous on the closure. Hence (3.5) holds on all of $\mathcal H(O)$, with $\sigma_*$ acting on distributions. If $B h=h$, then $q_{\rm D}(h)=0$, so $h=\sigma_*h$ as elements of $\dot H^{-3/2}(\mathbb R^3)$. Elements of $\dot H^{-3/2}(\mathbb R^3)$ are tempered distributions ($-3/2<3/2$), so $h=\sigma_*h$ as distributions. But ${\rm supp}\,h\subset\bar O$ and ${\rm supp}\,\sigma_*h\subset\sigma\bar O$, and these sets are disjoint. Hence $h=0$. The case $Bh=-h$ is the same with $q_{\rm N}$. Thus $I\mp B$ is injective. Since $B$ is compact, $I\mp B$ is invertible. Equivalence now follows from the Feldman–Hájek theorem (**imported** [2,3]): $N(0,I)$ and $N(0,I-B)$ on $\mathbb R^{\mathbb N}$ are equivalent iff $B$ is Hilbert–Schmidt and $I-B$ is invertible, and otherwise they are mutually singular.
(b,c) Let $\Pi_n$ be the orthogonal projection onto $V_n$, and let $B_n=\Pi_nB\Pi_n$. For the data in $V_n$, the elementary Gaussian formula gives $D_n=\frac12\operatorname{tr}f(B_n)$ (restricted to $V_n$). The spectra of $B_n$ lie in $[\min{\rm spec}\,B,\max{\rm spec}\,B]\subset(-1,1)$ by the Rayleigh principle. The sequence $D_n$ is non-decreasing by the data-processing inequality. Since $\Pi_n\to I$ strongly and $B$ is Hilbert–Schmidt, $\Vert B_n-B\Vert _{\rm HS}\to0$. Order the positive and the negative eigenvalues separately by modulus. The Hoffman–Wielandt inequality for compact self-adjoint operators (**imported** [19, Ch. VI–VII]) gives $\sum_i|\beta_i(B_n)-\beta_i(B)|^2\le\Vert B_n-B\Vert _{\rm HS}^2$. On a compact subinterval of $(-1,1)$ we can write $f(\beta)=\beta^2g(\beta)$ with $g$ Lipschitz, so $|f(x)-f(y)|\le L(|x|+|y|)|x-y|$. By Cauchy–Schwarz,
$$|\operatorname{tr}f(B_n)-\operatorname{tr}f(B)|\le L(\Vert B_n\Vert _{\rm HS}+\Vert B\Vert _{\rm HS})\Vert B_n-B\Vert _{\rm HS}\to0 .$$
Finally, the relative entropy of two measures is the limit of the relative entropies of their restrictions to an increasing sequence of σ-algebras that generates the full one (**imported**: Gelfand–Yaglom–Perez/Pinsker theorem [4]). The σ-algebras $\sigma\{X(\varphi):\varphi\in V_n\}$ generate the full data σ-algebra, because $\bigcup V_n$ is dense and $X(\varphi_k)\to X(\varphi)$ in $L^2$ under all three laws (here $q_{\rm D},q_{\rm N}\le2q_0$). Hence $D_{\rm KL}(P_{\rm D}\Vert P_0)=\lim D_n=\tfrac12\operatorname{tr}f(B)$. For (3.2): Dirichlet eigenfunctions are complete in $L^2(O)$. Given $g\in L^2(O)$ with $\int g=0$, take $g_q\in{\rm span}_{q}$ with $g_q\to g$ in $L^2$, and subtract $(\int g_q)\,u$, where $u$ is a fixed low mode with $\int u=1$. These elements lie in $V_q$ and converge to $g$ in $L^2$, hence in $\mathcal H(O)$. Mean-free $L^2$ functions are dense in $\mathcal H(O)$. $\square$

**Corollary 4.2 (D–N duality; proved).** The Dirichlet and Neumann problems share the operator $B$, with opposite signs: $C_{\rm D}=C_0^{1/2}(I-B)C_0^{1/2}$ and $C_{\rm N}=C_0^{1/2}(I+B)C_0^{1/2}$. All six divergences between $P_0,P_{\rm D},P_{\rm N}$ are explicit functions of ${\rm spec}\,B$. For example,
$$D_{\rm KL}(P_0\Vert P_{\rm D})=\tfrac12\sum_i\Big[\tfrac1{1-\beta_i}-1+\ln(1-\beta_i)\Big],\qquad D_{\rm KL}(P_{\rm D}\Vert P_{\rm N})=\tfrac12\sum_i[\lambda_i-1-\ln\lambda_i],\ \ \lambda_i=\tfrac{1-\beta_i}{1+\beta_i},$$
and $D_{\rm KL}(P_{\rm D}\Vert P_0)-D_{\rm KL}(P_{\rm N}\Vert P_0)=\sum_i(\beta_i^3/3+\beta_i^5/5+\cdots)$. All of them are finite under the hypotheses of Theorem 4.1.

*Remark (the non-convergence reported in [1]).* By Theorem 4.1(c), the growth of $D_{\rm KL}$ with $q_{\max}$ reported in [1] is a slow monotone approach to a finite limit. It is not a divergence. Section 7.3 shows why it is slow: the optimal mean-free functionals (the $w_n$ of Section 5) are singular at $\partial O$. Their Fourier transforms decay only like $|k|^{-1/2}$, whereas Dirichlet modes vanish on $\partial O$.

---

## 5. Exact solution for the observer ball

Let $O$ be the ball of radius $a$ centred at $h e_z$, with $h=a+\Delta$. Put $t=h/a=1+\Delta/a$ and $c=\sqrt{h^2-a^2}$, and define
$$\rho=t-\sqrt{t^2-1}\in(0,1),\qquad M(x)=\frac{2c\,(x+ce_z)}{|x+ce_z|^2}-e_z,\qquad P=-ce_z. \tag{5.1}$$
Note that $-\ln\rho$ is the inversive distance between $\partial O$ and $\Sigma$.

**Lemma 5.1 (conformal reduction; proved).** For all $x,y$ in the upper half space $\{z>0\}$:
(i) $|x-\sigma y|^2=\dfrac{|x-P|^2\,|y-P|^2}{4c^2}\,\big(1-2\,Mx\cdot My+|Mx|^2|My|^2\big)$;
(ii) $|Mx-My|=\dfrac{2c\,|x-y|}{|x-P|\,|y-P|}$;
(iii) $M(\Sigma)$ is the unit sphere, $M(\{z>0\})$ is the open unit ball, and $M(O)=B_\rho$, the ball of radius $\rho$ centred at the origin.
Consequently, the push-forward $\varphi\mapsto M_*\varphi$ is a unitary map $\mathcal H(O)\to\mathcal H(B_\rho)$. It carries $q_0$ to $q_0$, and it carries $b$ to
$$\tilde b(\varphi,\psi)=\iint\varphi(x)\psi(y)\,\tilde r(x,y),\qquad \tilde r(x,y)=-\frac{1}{4\pi^2}\ln\big(1-2x\cdot y+|x|^2|y|^2\big)=\frac{1}{2\pi^2}\sum_{n\ge1}\frac{(|x||y|)^n}{n}T_n(\hat x\cdot\hat y). \tag{5.2}$$
Here $T_n$ is the Chebyshev polynomial. Hence ${\rm spec}\,B$ depends on $(a,\Delta)$ only through $\rho$.

*Proof.* Write $u=x-P$, $v=y-P$, $\alpha=|u|^2$, $\beta=|v|^2$, $X=Mx=2cu/\alpha-e_z$, $Y=My$. Then $|X|^2=(4c^2-4cu_z+\alpha)/\alpha$, and similarly for $Y$, while $X\cdot Y=4c^2u\cdot v/(\alpha\beta)-2cu_z/\alpha-2cv_z/\beta+1$. Multiplying $1-2X\cdot Y+|X|^2|Y|^2$ by $\alpha\beta/(4c^2)$ and expanding, all terms containing $\alpha\beta$, $u_z\beta$ and $v_z\alpha$ cancel. What remains is $|u-v|^2+4(u_z-c)(v_z-c)=|x-y|^2+4x_zy_z=|x-\sigma y|^2$. This is (i). (ii) is the classical inversion law: $M$ is an inversion of radius $\sqrt{2c}$ centred at $P$, followed by a translation. (iii) From the expression for $|X|^2$, $1-|Mx|^2=4c(u_z-c)/\alpha=4c\,x_z/|x-P|^2$. Hence $|Mx|<1$ iff $x_z>0$, and $|Mx|=1$ on $\Sigma$. Moreover $|Mx|<\rho$ iff $|x-P|^2(1-\rho^2)<4cx_z$. The level set $|Mx|=\rho$ is the sphere $|x|^2+c^2=2c\,x_z(1+\rho^2)/(1-\rho^2)$, which has centre $c(1+\rho^2)/(1-\rho^2)\,e_z$. That centre equals $he_z$ exactly when $(h-c)/(h+c)=\rho^2$, i.e. when $\rho=(h-c)/a=t-\sqrt{t^2-1}$; the radius is then $\sqrt{h^2-c^2}=a$, and the inequality describes the inside, $O$. By (ii), $G(Mx-My)=G(x-y)+s(x)+s(y)$, and by (i), $G(x-\sigma y)=\tilde r(Mx,My)+s'(x)+s'(y)$, where $s,s'$ are smooth on $\bar O$. Functions of $x$ alone or of $y$ alone integrate to zero against mean-free $\varphi\otimes\psi$, and push-forward preserves the mean. So $q_0(M_*\varphi)=q_0(\varphi)$ and $\tilde b(M_*\varphi,M_*\psi)=b(\varphi,\psi)$. The push-forward is a bijection of mean-free test functions, so it extends to a unitary map. The series in (5.2) is $\ln(1-2s\mu+s^2)=-2\sum_{n\ge1}T_n(\mu)s^n/n$ with $s=|x||y|\le\rho^2<1$. $\square$

That (ii) makes the LGF Möbius invariant is known [7, Prop. 1.2]. What is new here is the explicit identity (i), which turns the plane mirror into an *inversion* mirror, concentric with the observer.

Now expand $T_n=\sum_\ell c_{n\ell}P_\ell$ in Legendre polynomials, and use $P_\ell(\hat x\cdot\hat y)=\frac{4\pi}{2\ell+1}\sum_mY_{\ell m}(\hat x)\overline{Y_{\ell m}(\hat y)}$. Then
$$\tilde r(x,y)=\sum_{\ell,m}\ \sum_{j\ge0}A_{\ell+2j,\ell}\;|x|^{2j}V_{\ell m}(x)\,\overline{|y|^{2j}V_{\ell m}(y)},\qquad A_{n\ell}=\frac{2\,c_{n\ell}}{\pi(2\ell+1)\,n}, \tag{5.3}$$
where $V_{\ell m}(x)=|x|^\ell Y_{\ell m}(\hat x)$ is a solid harmonic. For $\ell=0$ only $j\ge1$ occurs. Only $n\equiv\ell\pmod2$ occurs, so every function $|x|^{2j}V_{\ell m}$ is a **polynomial**.

**Theorem 5.2 (exact spectrum for the ball; proved).** Fix $\ell\ge0$ and $m$. For $n\ge0$ with $n+\ell\ge1$, define the distribution $w_n$ by $\hat w_n(k)=(-i)^\ell\,Y_{\ell m}(\hat k)\,J_{2n+\ell}(|k|)$, and define the polynomial $p_n(x)=V_{\ell m}(x)\,{}_2F_1(n+\ell,-n;\ell+\frac32;|x|^2)$.
(a) $w_n\in\mathcal H(B_1)$, the $w_n$ are mutually orthogonal, and $q_0(w_n)=1/(16\pi^3(2n+\ell))$. Moreover $(G*w_n)(x)=\lambda_n p_n(x)$ for $|x|<1$, with $\lambda_n=\frac{\sqrt\pi\,\Gamma(n+\ell)}{8\pi^2\,n!\,\Gamma(\ell+3/2)}$. Consequently, the functionals $\varphi\mapsto\langle\varphi,p_n\rangle$ are represented in $\mathcal H(B_1)$ by $w_n/\lambda_n$. Their Cameron–Martin (CM) norms are
$$\Vert p_n\Vert _{\rm CM}^2=\frac{4\,(n!)^2\,\Gamma(\ell+\frac32)^2}{(2n+\ell)\,\Gamma(n+\ell)^2},$$
and they are mutually CM-orthogonal. In particular $\Vert V_{\ell m}\Vert ^2_{\rm CM}=4\Gamma(\ell+\frac32)^2/(\ell\,\Gamma(\ell)^2)$, and the linear function $x_1$ has $\Vert x_1\Vert ^2_{\rm CM}=3\pi^2$.
(b) Let $F^{(\ell)}_{ji}=(-1)^i\,2\sqrt{\ell+2i}\;\dfrac{\Gamma(j+\ell+\frac32)\,j!}{(j-i)!\,\Gamma(i+j+\ell+1)}$ for $0\le i\le j$, and $0$ for $i>j$ (for $\ell=0$, indices start at $1$). Let $D^{(\ell)}_j=A_{\ell+2j,\ell}\,\rho^{2(\ell+2j)}$. Then, in an orthonormal basis of $\mathcal H(O)$, the operator $B$ is the orthogonal sum over $(\ell,m)$ of the symmetric matrices
$$K_\ell=F^{(\ell)\,T}\,{\rm diag}(D^{(\ell)})\,F^{(\ell)},$$
each repeated for the $2\ell+1$ values of $m$, plus $0$ on the orthogonal complement. The matrix $F^{(\ell)}F^{(\ell)T}$ is the CM Gram matrix of the monomials $|x|^{2j}V_{\ell m}$ on $B_1$.
(c) (Tail bound.) Let $B_N$ be obtained by keeping only $n=\ell+2j\le N$. Then
$$\Vert B-B_N\Vert _1\le\tau_N:=\sum_{n>N}\sum_{\ell}(2\ell+1)\,|A_{n\ell}|\rho^{2n}\,(FF^T)_{jj}<\infty,$$
and $|D_{\rm KL}-D_{\rm KL}^{(N)}|\le\frac12\tau_N\max\big(\frac12,\frac{\beta_*}{1-\beta_*}\big)$ with $\beta_*=\max{\rm spec}\,B_N+\tau_N<1$.
(d) (Inertia.) For $\ell\ge1$, $K_\ell$ has at most one positive eigenvalue. $K_0\le0$. Thus a Dirichlet end *lowers* the variance of at most one mean-free observable per $(\ell,m)$, raises it for all others, and raises it for every rotation-invariant one. A Neumann end does the opposite.

*Proof.* (a) $J_{2n+\ell}(s)/s^\ell=s^{2n}E(s^2)$ with $E$ entire, so $\hat w_n(k)=(-i)^\ell V_{\ell m}(k)|k|^{2n}E(k\cdot k)$ extends to an entire function on $\mathbb C^3$ of exponential type $1$ with polynomial growth on $\mathbb R^3$. By the Paley–Wiener–Schwartz theorem (**imported** [6, Thm 7.3.1]), $w_n$ is a distribution supported in $\bar B_1$. Next, $q_0(w_n)=(2\pi)^{-3}\int_0^\infty J_{2n+\ell}(s)^2ds/s=1/(16\pi^3(2n+\ell))<\infty$ by Lemma 5.3(a) below, and $\hat w_n(0)=0$. Orthogonality for $n\ne n'$ follows from Lemma 5.3(a), since $2n-2n'$ is even. Every distribution in $\dot H^{-3/2}$ that is supported in $\bar B_1$ and has $\hat w(0)=0$ is in $\mathcal H(B_1)$. Indeed, the dilates $w(\cdot/s)s^{-3}$ with $s<1$ converge to $w$ in $\dot H^{-3/2}$ as $s\to1$ (scale invariance of the norm and continuity of dilations), and mollifying them gives mean-free test functions supported in $B_1$. For $|x|<1$, the Rayleigh expansion and $\int Y_{\ell m}\overline{Y_{LM}}=\delta$ give
$$(G*w_n)(x)=\frac{4\pi}{(2\pi)^3}Y_{\ell m}(\hat x)\int_0^\infty J_{2n+\ell}(k)\,j_\ell(k|x|)\,\frac{dk}{k},$$
where the integral is absolutely convergent for $n+\ell\ge1$. Lemma 5.3(b) below with $j_\ell(z)=\sqrt{\pi/(2z)}J_{\ell+1/2}(z)$ yields $\lambda_np_n$. For mean-free test functions $\varphi$ supported in $B_1$ we then have $\langle\varphi,w_n\rangle_{\mathcal H}=\langle\varphi,G*w_n\rangle=\lambda_n\langle\varphi,p_n\rangle$. Both sides are continuous in $\varphi\in\mathcal H$, so this identifies the representer. The norms follow from $\Vert w_n\Vert ^2/\lambda_n^2$.
(b) The rescaling $x\mapsto x/\rho$ is unitary on $\mathcal H$, because the $\dot H^{-3/2}$ norm in 3D is dilation invariant. It turns (5.3) on $B_\rho$ into $\sum A_{n\ell}\rho^{2n}\,m_j\otimes\overline{m_j}$ on $B_1$, with $m_j=|x|^{2j}V_{\ell m}$. By Proposition 5.4 below, $m_j=\sum_{i\le j}E_{ji}p_i$, modulo constants when $\ell=0$. Let $\hat e_i=w_i/\Vert w_i\Vert $, which is orthonormal by (a). The representer of $m_j$ is $\sum_iE_{ji}w_i/\lambda_i=\sum_iF_{ji}\hat e_i$ with $F_{ji}=E_{ji}\Vert p_i\Vert _{\rm CM}$ (choosing the sign of $\hat e_i$). Multiplying out the closed form of $E$ in Proposition 5.4 gives the stated $F$. Hence $b(\varphi,\varphi)=\sum_jD_j\langle\varphi,\sum_iF_{ji}\hat e_i\rangle^2$. The series converges in trace norm by (c). Different $(\ell,m)$ are orthogonal in $\mathcal H$ by Lemma 5.3(a) and the orthogonality of spherical harmonics. On the orthogonal complement of $\overline{{\rm span}}\{\hat e_i\}$ the form vanishes.
(c) Each discarded term is a rank-one operator of trace norm $|A_{n\ell}|\rho^{2n}\Vert m_j\Vert ^2_{\rm CM}$. Finiteness: $\Vert m_j\Vert _{\rm CM}$ on $B_\rho$ is at most the $\dot H^{3/2}$ norm of $\chi\,m_j$ for a fixed cutoff $\chi\in C_c^\infty(B_{\rho'})$ with $\rho<\rho'<1$. That norm is $O(n^2\rho'^n)$, and $|c_{n\ell}|\le2\ell+1$, so the double series converges. For the KL bound: on an interval containing the spectra of $B$ and $B_N$, we have $|f'(\beta)|=|\beta|/(1-\beta)\le\max(\frac12,\frac{\beta_*}{1-\beta_*})$. Then $|\operatorname{tr}f(B)-\operatorname{tr}f(B_N)|\le\sup|f'|\,\Vert B-B_N\Vert _1$ by the Lidskii–Mirsky trace-norm eigenvalue inequality (**imported** [19]).
(d) $F$ is lower triangular, so $(F v)_0=F_{00}v_0$. The quadratic form $v\mapsto\sum_jD_j(Fv)_j^2$ has $D_j<0$ for all $j\ge1$ (Lemma 5.6; note $A_{n\ell}\propto c_{n\ell}$). So the form is $\le0$ on the closed hyperplane $\{v_0=0\}$, and by min–max there is at most one positive eigenvalue. For $\ell=0$, all $D_j<0$. Negative eigenvalues of $B$ mean $q_{\rm D}>q_0$. $\square$

**Lemma 5.3 (Bessel identities; imported, with numerical confirmation).** (a) $\int_0^\infty J_\mu(t)J_\nu(t)\,dt/t=\frac{2}{\pi}\frac{\sin((\mu-\nu)\pi/2)}{\mu^2-\nu^2}$, which equals $\frac1{2\mu}$ if $\mu=\nu$ and $0$ if $\mu-\nu\in2\mathbb Z\setminus\{0\}$ [5, (10.22.57)]. (b) Weber–Schafheitlin [5, (10.22.56)]: for $0<r<1$ and $n+\ell\ge1$,
$$\int_0^\infty J_{2n+\ell}(k)\,J_{\ell+1/2}(rk)\,k^{-3/2}dk=\frac{r^{\ell+1/2}\,\Gamma(n+\ell)}{2^{3/2}\,n!\,\Gamma(\ell+\frac32)}\ {}_2F_1\big(n+\ell,-n;\ell+\tfrac32;r^2\big).$$
`verify.py` checks both by direct quadrature (V04, V05).

**Proposition 5.4 (connection coefficients; proved).** For $j\ge0$,
$$|x|^{2j}V_{\ell m}(x)=\sum_{i=0}^jE_{ji}\,p_i(x),\qquad E_{ji}=\frac{(-1)^i(\ell+2i)\,(\ell+\frac32)_j\,j!}{(j-i)!\,i!\,(\ell+i)_{j+1}}\quad(\ell+i\ge1),$$
where for $\ell=0$ the identity holds modulo constants (the term $i=0$, which is constant, is dropped).

*Proof.* Put $u=|x|^2$, $\gamma=\ell$, $c=\ell+\frac32$, so $p_i/V_{\ell m}=\sum_{k\le i}\frac{(i+\gamma)_k(-i)_k}{(c)_k\,k!}u^k$. Using $(-i)_k=(-1)^ki!/(i-k)!$, the coefficient of $u^k$ in $\sum_iE_{ji}p_i/V_{\ell m}$ is
$$\frac{(c)_j\,j!\,(-1)^k}{(c)_k\,k!}\sum_{i=k}^{j}\frac{(-1)^i(\gamma+2i)\,\Gamma(\gamma+i+k)}{(j-i)!\,(i-k)!\,\Gamma(\gamma+i+j+1)} .$$
For $j=k$ the sum is the single term $(-1)^k$, and the coefficient is $1$. For $n:=j-k\ge1$, put $g=\gamma+2k>0$ and $i=k+s$. The sum becomes $\frac{(-1)^k}{n!}\sum_{s=0}^n(-1)^s\binom ns(g+2s)\frac{\Gamma(g+s)}{\Gamma(g+s+n+1)}$. Write $\frac{\Gamma(g+s)}{\Gamma(g+s+n+1)}=\frac1{n!}\int_0^1x^{g+s-1}(1-x)^ndx$, and use $\sum_s(-1)^s\binom ns(g+2s)x^{g+s-1}=x^{g-1}[g(1-x)^n-2nx(1-x)^{n-1}]$. The sum then equals
$$\frac{1}{n!}\big[g\,B(g,2n+1)-2n\,B(g+1,2n)\big]=\frac{g\,\Gamma(g)}{n!\,\Gamma(g+2n+1)}\big[\Gamma(2n+1)-2n\Gamma(2n)\big]=0 .$$
For $\ell=0$ the same computation applies to all $k\ge1$. `verify.py` (V06) also checks the identity in exact rational arithmetic for $\ell\le6$, $j\le8$. $\square$

**Corollary 5.5 (only the inversive distance matters; spherical mirrors; proved).** Let $O$ be any ball, and let the mirror be either a plane or a round sphere $S$ disjoint from $\partial O$, with $O$ on either side. The mirror acts by the reflection or by the inversion $\iota_S$, and the image kernel is $G(x-\iota_Sy)$. Then ${\rm spec}\,B$, and hence every divergence, depends only on the inversive distance $\delta$ between $\partial O$ and the mirror: $\rho=e^{-\delta}$, with $\cosh\delta=|R^2+a^2-d^2|/(2aR)$ for a sphere of radius $R$ whose centre is at distance $d$ from the centre of $O$. In particular, for the LGF a spherical inversion mirror is the axiom-native spherical end: by Proposition 3.3 it is a geodesic mirror of the round $S^3$.

*Proof.* Any two disjoint spheres (or a sphere and a plane) are mapped by a Möbius transformation to two concentric spheres, with radius ratio $e^{-\delta}$. Möbius maps conjugate inversions to inversions, and $G$ changes only by separable terms (Lemma 5.1(ii)). The rest of the proof of Lemma 5.1 applies verbatim. $\square$

**Lemma 5.6 (sign pattern of $c_{n\ell}$; proved).** $c_{\ell\ell}>0$, and $c_{n\ell}<0$ for $n>\ell$ with $n-\ell$ even.

*Proof.* $c_{\ell\ell}$ is the ratio of the leading coefficients of $T_\ell$ and $P_\ell$, both positive. For $n>\ell$, use $P_\ell(\cos\theta)=\sum_{k=0}^\ell a_ka_{\ell-k}\cos((\ell-2k)\theta)$ with $a_k=\binom{2k}{k}4^{-k}>0$ (a classical Fourier series), together with $\int_0^\pi\cos(p\theta)\sin\theta\,d\theta=2/(1-p^2)$ for even $p$ (and $0$ for odd $p$). This gives $\int_{-1}^1T_nP_\ell=\sum_ka_ka_{\ell-k}\big[\tfrac1{1-(n-m_k)^2}+\tfrac1{1-(n+m_k)^2}\big]$ with $m_k=\ell-2k$. Here $|n\pm m_k|\ge n-\ell\ge2$, so every term is negative. $\square$

(The closed form $c_{n\ell}=-\frac{(2\ell+1)n\,\Gamma(\frac{n-\ell-1}2)\Gamma(\frac{n+\ell}2)}{8\,\Gamma(\frac{n-\ell}2+1)\Gamma(\frac{n+\ell+3}2)}$ agrees with quadrature to $10^{-13}$ for $n\le40$ (V07). It is not used in any proof.)

---

## 6. Asymptotics

### 6.1 Large gap

**Theorem 6.1 (proved).** As $\Delta/a\to\infty$, with $\rho=t-\sqrt{t^2-1}=\frac{a}{2(a+\Delta)}(1+O(a^2/h^2))$,
$$D_{\rm KL}(P_{\rm D}\Vert P_0)=\tfrac{27}{16}\rho^4+\tfrac{27}{16}\rho^6+O(\rho^8),\qquad D_{\rm KL}(P_{\rm N}\Vert P_0)=\tfrac{27}{16}\rho^4-\tfrac{27}{16}\rho^6+O(\rho^8),$$
so $D^{\rm D}-D^{\rm N}=\frac{27}8\rho^6(1+O(\rho^4))$, and $D_{\rm KL}\simeq\frac{27}{256}\big(\frac{a}{a+\Delta}\big)^4$.

*Proof.* By Theorem 5.2, $D^{(\ell)}_j=O(\rho^{2\ell+4j})$. The only $O(\rho^2)$ block is $\ell=1$, $j=0$. It is rank one, with eigenvalue $D^{(1)}_0F_{00}^2=\frac{2}{3\pi}\rho^2\cdot\frac{9\pi}{4}=\frac32\rho^2$ (using $c_{11}=1$), repeated three times ($m=-1,0,1$). The other entries of $K_1$ are $O(\rho^6)$. All other blocks have trace norm $O(\rho^4)$. So $B$ has three eigenvalues $\frac32\rho^2+O(\rho^6)$, and all other eigenvalues satisfy $\sum|\beta|=O(\rho^4)$. Insert this into $\frac12\sum f(\pm\beta)$ with $f(\beta)=\frac{\beta^2}2+\frac{\beta^3}3+O(\beta^4)$. $\square$

The far end is therefore seen, at leading order, as an *isotropic* reduction (Dirichlet) or enhancement (Neumann) of the variance of the three dipole (gradient) observables $\langle\varphi,x_i\rangle$, by the factor $\frac32\rho^2$. The constant $\frac32=\Vert x_1\Vert ^2_{\rm CM}/(2\pi^2)$ comes from $\Vert x_1\Vert ^2_{\rm CM}=3\pi^2$.

### 6.2 Small gap: rigorous lower bounds and singularity at contact

For a cube $Q_0=(-\frac12,\frac12)^3$, a function $\psi$, a centre $c$ and a size $\varepsilon$, write $\psi_{c,\varepsilon}(x)=\varepsilon^{-3}\psi((x-c)/\varepsilon)$. Call $\psi\in C_c^\infty(Q_0)$ **admissible** if $\int\psi=0$ and $\int u_i\psi(u)\,du=0$ for $i=1,2,3$. By dilation invariance, $q_0(\psi_{c,\varepsilon})=q_0(\psi)$ and $b(\psi_{te_z\varepsilon,\varepsilon},\psi_{te_z\varepsilon,\varepsilon})=:\beta_t(\psi)\,q_0(\psi)$ does not depend on $\varepsilon$.

**Lemma 6.2 (proved).** Let $\psi=\partial_z^2\eta$ with $\eta\in C_c^\infty(Q_0)$ and $\int\eta\ne0$. Then $\psi$ is admissible, and $\beta_t(\psi)\,q_0(\psi)=\frac{3(\int\eta)^2}{\pi^2(2t)^4}+O(t^{-5})$. In particular $\beta_t(\psi)>0$ for all large $t$.

*Proof.* Integrating by parts, the moments of order $\le1$ of $\psi$ vanish. Also $\beta_tq_0=\iint\eta(u)\eta(v)\,\partial_z^4G(2te_z+u-\tilde\sigma v)\,du\,dv$, because $\partial_{u_z}$ and $\partial_{v_z}$ both act on the argument as $\partial_z$. On the axis, $\partial_z^4G(0,0,s)=\frac{1}{2\pi^2}\frac{6}{s^4}$. Taylor's theorem with $|u-\tilde\sigma v|\le\sqrt3$ gives the remainder. $\square$

**Lemma 6.3 (decorrelation; proved).** Let $\psi$ be admissible and $|c-c'|\ge2\sqrt3\,\varepsilon$. Then
$$|q_0(\psi_{c,\varepsilon},\psi_{c',\varepsilon})|+|b(\psi_{c,\varepsilon},\psi_{c',\varepsilon})|\le K_\psi\Big(\frac{\varepsilon}{|c-c'|}\Big)^4,\qquad K_\psi=\tfrac92C_4\Vert \psi\Vert _{L^1}^2,$$
where $q_0(\cdot,\cdot)$ is the bilinear form and $C_4=\sup_{|z|=1}\Vert D^4G(z)\Vert $ (finite by homogeneity). The bound for $b$ holds when $c,c'$ lie in $\{z>0\}$.

*Proof.* $q_0(\psi_c,\psi_{c'})=\iint\psi(u)\psi(v)\,F(u,v)$ with $F(u,v)=G(c-c'+\varepsilon(u-v))$. Subtract the Taylor polynomials of degree $\le1$ in $u$ and in $v$, which integrate to zero against $\psi\otimes\psi$. The mixed remainder is $\int_0^1\!\!\int_0^1(1-s)(1-s')\,D_u^2D_v^2F(su,s'v)[u,u,v,v]\,ds\,ds'$. Since $|u|,|v|\le\frac{\sqrt3}2$ and $|c-c'+\varepsilon(su-s'v)|\ge|c-c'|/2$, it is bounded by $\frac14\cdot\frac9{16}\varepsilon^4C_4\,2^4|c-c'|^{-4}$. For $b$, replace $c'$ by $\sigma c'$; then $|c-\sigma c'|\ge|c-c'|$. $\square$

**Lemma 6.4 (Gaussian KL from near-diagonal covariances; proved).** Let $\Sigma_Q=I+E$ and $\Sigma_P=(1-\beta)I+F$ be $N\times N$ covariance matrices with $\Vert E\Vert ,\Vert F\Vert \le\eta$, where $0<2\eta<|\beta|$ and $|\beta|+2\eta<1$. Then $D_{\rm KL}(N(0,\Sigma_P)\Vert N(0,\Sigma_Q))\ge\frac N2\,g_*$, where $g_*=\min\{\lambda-1-\ln\lambda:\lambda\in[\frac{1-\beta-\eta}{1+\eta},\frac{1-\beta+\eta}{1-\eta}]\}>0$.

*Proof.* $D_{\rm KL}=\frac12\sum g(\lambda_i)$ with $g(\lambda)=\lambda-1-\ln\lambda\ge0$, where $\lambda_i$ are the eigenvalues of $\Sigma_Q^{-1/2}\Sigma_P\Sigma_Q^{-1/2}$. These lie in $[\lambda_{\min}(\Sigma_P)/\lambda_{\max}(\Sigma_Q),\lambda_{\max}(\Sigma_P)/\lambda_{\min}(\Sigma_Q)]$, which is contained in the stated interval. The conditions on $\eta$ put the interval strictly on one side of $1$. $\square$

**Theorem 6.5 (proved).** Fix an admissible $\psi$ and a $t\ge2$ with $\beta:=\beta_t(\psi)\ne0$ (these exist by Lemma 6.2). There are $s_0\ge2\sqrt3$ and $c_*>0$, depending only on $(\psi,t)$, with the following property. Let $\varepsilon>0$, and let $c_1,\dots,c_N\in\{z=t\varepsilon\}$ have pairwise distances $\ge s_0\varepsilon$ and satisfy $c_i+\varepsilon\bar Q_0\subset O$. Then $D_{\rm KL}(P_{\rm D}\Vert P_0)\ge c_*N$ and $D_{\rm KL}(P_{\rm N}\Vert P_0)\ge c_*N$. Consequently:
(i) for the ball of radius $a$ at gap $\Delta\le\Delta_0(a)$: $D_{\rm KL}\ge c\,a/\Delta$;
(ii) if $O$ contains a box $S\times(\Delta,\Delta+w)$, with $S$ a planar region of area $A$ (a flat face parallel to the mirror): $D_{\rm KL}\ge c\,A/\Delta^2$ for $\Delta\le\Delta_0(S,w)$;
(iii) if $\bar O$ touches $\Sigma$ ($\Delta=0$) and $O$ contains a ball tangent to $\Sigma$, then $P_{\rm D}\perp P_0$ and $P_{\rm N}\perp P_0$ (mutually singular). In the idealized infinite-resolution model, an end that touches the observed region is detected with certainty.

*Proof.* Normalize $\psi$ so that $q_0(\psi)=1$, and consider the $N$ data $X(\psi_{c_i,\varepsilon})$, which are mean-free functions supported in $O$. Under $P_0$ their covariance is $I+E$ with $E_{ii}=0$. Under $P_{\rm D}$ it is $(1-\beta)I+F$, where $F_{ij}=E_{ij}-b(\psi_{c_i},\psi_{c_j})$ for $i\ne j$ and $F_{ii}=0$. All cells sit at the same depth, so the diagonal entries are $1-\beta$ by dilation and translation invariance parallel to $\Sigma$. By Lemma 6.3 and the Schur test, $\Vert E\Vert ,\Vert F\Vert \le K_\psi\,s_0^{-4}\,Z$, where $Z=\sup_i\sum_{j\ne i}(s_0\varepsilon/|c_i-c_j|)^4\le Z_0$ is bounded by a packing argument in the plane (disjoint discs of radius $s_0\varepsilon/2$ show that at most $16k+8$ centres lie at distances in $[ks_0\varepsilon,(k+1)s_0\varepsilon)$). Choose $s_0$ such that $K_\psi Z_0s_0^{-4}<\min(|\beta|,1-|\beta|)/3$. Lemma 6.4 and the data-processing inequality give the bound, with $c_*=g_*/2$. Neumann is the same with $-\beta$.
(i) Take $\varepsilon=\Delta$. Since $a-\sqrt{a^2-s^2}\le s^2/a$, a cell centred at $(x_\perp,t\Delta)$ lies in $O$ whenever $(|x_\perp|+\Delta)^2\le a(t-\frac32)\Delta$ and $(t+\frac12)\Delta\le a+\Delta$. The lattice $s_0\Delta\mathbb Z^2$ has at least $c\,a/\Delta$ points in the disc of radius $\sqrt{a\Delta/2}-\Delta$ once $\Delta$ is small. (ii) The same lattice in $S$ gives $\ge cA/\Delta^2$ cells. (iii) For $\Delta=0$, take $\varepsilon\to0$: the number of admissible cells near the contact point is $\ge c\,a/\varepsilon\to\infty$, so $D_{\rm KL}=\infty$. Both laws are still Gaussian on $\mathcal H(O)$ ($q_{\rm D},q_{\rm N}\le2q_0$). By the Feldman–Hájek dichotomy, equivalent Gaussian laws have finite $D_{\rm KL}$ (Theorem 4.1(b)), so the laws are singular. $\square$

**Numerical constants.** The exact series gives $(\Delta/a)D_{\rm KL}$, which increases monotonically as $\Delta/a$ decreases from $0.04$ to $3.1\times10^{-4}$ (Table 3). A three-term fit $C+c_1x\ln x+c_2x$ in $x=\Delta/a$ gives
$$C_{\rm D}=\lim_{\Delta\to0}\frac{\Delta}{a}D_{\rm KL}(P_{\rm D}\Vert P_0)\approx0.1126,\qquad C_{\rm N}\approx0.03934$$
(**numerical**; the fits on the last and the previous three points differ by $2\times10^{-6}$ and $2\times10^{-7}$). So the rigorous order $a/\Delta$ of Theorem 6.5(i) is attained. We have not proved the matching upper bound.

### 6.3 A proximity rule (conjecture) and the other geometries of [1]

Theorem 6.5 suggests that, as $\Delta\to0$, the information comes from the part of $\partial O$ within a few gaps of the end, each element contributing like a flat face. In analogy with the proximity-force approximation for Casimir forces [16,17], we state:

**Conjecture 6.6 (proximity rule).** Let $\partial O$ and the end be smooth, and let $g(y)$ be the local gap at $y\in\partial O$. Then $D_{\rm KL}=\frac{C}{2\pi}\int_{\partial O}g^{-2}\,dA\,(1+o(1))$ as $\Delta\to0$, with the same constant $C=C_{\rm D}$ or $C_{\rm N}$ as for the ball.

For the ball and a plane, $\int g^{-2}dA=2\pi a/\Delta+O(\ln\Delta)$, which reproduces $C$. For a ball inside a *spherical inversion mirror* of radius $R$, the exact result (Corollary 5.5) has $\cosh\delta=1+\Delta(\frac1a-\frac1R)+O(\Delta^2)$, which gives $D\simeq C/(\Delta(\frac1a-\frac1R))$. This is exactly what the rule predicts from the gap profile $\Delta+\frac{r^2}2(\frac1a-\frac1R)$: a non-trivial consistency check on a one-parameter family of curvatures. Using the rule to map the other geometries of [1] onto our exact solution (an effective radius $a_{\rm eff}$ with the same local gap profile, or a flat face of area $A$ with $D\approx\frac{C_{\rm D}}{2\pi}A/\Delta^2$) gives Table 1. These predictions are **heuristic**.

**Table 1.** Thresholds $\Delta_1$ ($D_{\rm KL}=1$, Dirichlet), in units of $d_{\rm LSS}$.

| geometry ([1]) | [1]: largest $q_{\max}$ (lower bound) | [1]: extrapolated | this paper | status |
|---|---|---|---|---|
| ball, flat end | 0.023 | 0.032 | **0.03562** | exact (converged) |
| ball, spherical end $R=4$ | 0.036 | 0.041 | 0.04095 (inversion mirror) | exact for the inversion mirror; [1] uses a Laplacian–Dirichlet sphere |
| ball, cylindrical end $R=2$ | 0.030 | 0.039 | $\approx0.041$ ($a_{\rm eff}=a/\sqrt{1-a/R}$) | heuristic (Conj. 6.6) |
| cube $l=(\pi/6)^{1/3}$, flat end | 0.097 | 0.108 | $\approx0.108$ ($l\sqrt{C_{\rm D}/2\pi}$) | heuristic, edges neglected |
| wedge, coaxial cylindrical end | 0.104 | 0.115 | $\approx0.112$ (face area $h\rho_2\Delta\theta$) | heuristic, edges neglected |

For the spherical case, [1] reports $D_{\rm KL}=0.75,0.86,0.95,0.99,1.04$ at $\Delta=0.035$ for $q_{\max}=140,\dots,450$. A $1/q_{\max}$ fit of their last two points gives $\approx1.22$. Our exact value for the inversion mirror at the same $\Delta$ is $1.225$. The two models differ, so this agreement is consistent with Conjecture 6.6 but is not a test of [1].

---

## 7. Numerical results and validation against [1]

All numbers below are produced by `code/make_data.py` and stored in `data/results.json`. `verify.py` recomputes them or checks them (check numbers V01–V26).

### 7.1 Exact values (ball of diameter 1, flat mirror)

The series of Theorem 5.2 is truncated at Chebyshev degree $N$ with $\rho^{2N}<10^{-16}$. At $\Delta_1$ the certified bound of Theorem 5.2(c) is $5\times10^{-17}$. Changing the tolerance to $10^{-22}$ changes $D_{\rm KL}$ by $<10^{-12}$ (V14).

**Table 2.** Exact divergences. $D$: Dirichlet, $N$: Neumann, $0$: no end.

| $\Delta$ | $\rho$ | $D(P_{\rm D}\Vert P_0)$ | $D(P_{\rm N}\Vert P_0)$ | $D(P_{\rm D}\Vert P_{\rm N})$ | $D(P_0\Vert P_{\rm D})$ | $\beta_{\max}$ | $\beta_{\min}$ |
|---|---|---|---|---|---|---|---|
| 0.01 | 0.8190 | 4.685 | 1.888 | 9.481 | 11.37 | 0.859 | −0.197 |
| 0.02 | 0.7543 | 2.076 | 0.907 | 4.391 | 4.232 | 0.765 | −0.135 |
| 0.023 | 0.7392 | 1.748 | 0.780 | 3.741 | 3.441 | 0.741 | −0.123 |
| 0.03 | 0.7084 | 1.250 | 0.582 | 2.742 | 2.301 | 0.692 | −0.102 |
| 0.0356 | 0.6872 | 1.001 | 0.480 | 2.235 | 1.765 | 0.658 | −0.090 |
| 0.05 | 0.6417 | 0.632 | 0.324 | 1.470 | 1.025 | 0.585 | −0.067 |
| 0.1 | 0.5367 | 0.225 | 0.135 | 0.583 | 0.311 | 0.421 | −0.032 |
| 0.2 | 0.4202 | 0.0675 | 0.0483 | 0.200 | 0.0818 | 0.262 | −0.012 |
| 0.5 | 0.2679 | 0.00947 | 0.00821 | 0.0330 | 0.0102 | 0.108 | −0.0019 |
| 1.0 | 0.1716 | 0.00151 | 0.00142 | 0.0057 | 0.0016 | 0.044 | −0.0003 |

Thresholds at which the divergence equals 1: $D(P_{\rm D}\Vert P_0)$: $\Delta=0.03562$; $D(P_{\rm N}\Vert P_0)$: $0.01827$; $D(P_0\Vert P_{\rm D})$: $0.05076$; $D(P_0\Vert P_{\rm N})$: $0.01434$; $D(P_{\rm D}\Vert P_{\rm N})$: $0.06739$; $D(P_{\rm N}\Vert P_{\rm D})$: $0.09899$. For the Dirichlet end, $D=2$ at $\Delta=0.02062$ and $D=\frac12$ at $\Delta=0.05899$. At $\Delta_1$ the spectrum has one positive eigenvalue per $\ell\ge1$ ($0.658,0.380,0.208,0.110,0.057,\dots$ for $\ell=1,2,\dots$), and the largest negative one is $-0.089$ ($\ell=0$), consistent with Theorem 5.2(d).

**Table 3.** Small gaps (exact series): $x=\Delta/a$.

| $x=\Delta/a$ | $\Delta$ | $D(P_{\rm D}\Vert P_0)$ | $D(P_{\rm N}\Vert P_0)$ | $x\,D_{\rm D}$ | $x\,D_{\rm N}$ |
|---|---|---|---|---|---|
| 0.04 | 0.02 | 2.0756 | 0.9073 | 0.08302 | 0.03629 |
| 0.02 | 0.01 | 4.6852 | 1.8875 | 0.09370 | 0.03775 |
| 0.01 | 0.005 | 10.0996 | 3.8523 | 0.10100 | 0.03852 |
| 0.005 | 0.0025 | 21.1385 | 7.7847 | 0.10569 | 0.03892 |
| 0.0025 | 0.00125 | 43.4352 | 15.6518 | 0.10859 | 0.03913 |
| 0.00125 | 0.000625 | 88.2534 | 31.3877 | 0.11032 | 0.03923 |
| 0.000625 | 0.0003125 | 178.1175 | 62.8611 | 0.11132 | 0.03929 |
| 0.0003125 | 0.00015625 | 358.0753 | 125.8094 | 0.11190 | 0.03932 |

### 7.2 Reproducing the truncated computation of [1]

We recomputed $D_{\rm KL}$ in exactly the data subspaces (3.2) of [1]: Dirichlet modes of the observer ball with $q<q_{\max}$, mean removed. For the boundary model we used the intrinsic half-space mirror, with the image kernel evaluated through (5.2)–(5.3) and an overlap quadrature. The free covariance of the modes is computed from its exact one-dimensional $k$-integral. Changing the quadrature resolutions by $\times1.5$, the $k$-grid by $\times2$, and the image-series tolerance from $10^{-12}$ to $10^{-15}$ changes $D_{\rm KL}$ by $<10^{-9}$. In the setting of [1] ($q_{\max}=180$) we get **49,604** observer modes ($\tilde n=5.0\times10^4$ in [1]) and $D_{\rm KL}(\Delta=0.023)=1.020$. This reproduces the lower bound $\Delta_1\ge0.023$ of [1] (V21). The small remaining differences come from the auxiliary walls of the $L=8$ box in [1], which our model does not have; [1] reports that they change $D_{\rm KL}$ by at most $2.3\times10^{-3}$.

**Table 4.** Truncated $D_{\rm KL}(P_{\rm D}\Vert P_0)$ in the basis of [1] versus the exact limit.

| $q_{\max}$ | observer modes | $D_{\rm KL}(\Delta=0.023)$ | $D_{\rm KL}(\Delta=0.03562)$ |
|---|---|---|---|
| 40 | 456 | 0.2976 | 0.2335 |
| 60 | 1,702 | 0.4784 | 0.3567 |
| 80 | 4,150 | 0.6140 | 0.4410 |
| 100 | 8,152 | 0.7261 | 0.5072 |
| 120 | 14,341 | 0.8214 | 0.5619 |
| 140 | 23,067 | 0.8965 | 0.6028 |
| 150 | 28,478 | 0.9315 | 0.6214 |
| 160 | 34,604 | 0.9646 | 0.6390 |
| 180 | 49,604 | 1.0204 | 0.6685 |
| 220 | 91,161 | 1.1131 | 0.7156 |
| 260 | 151,189 | 1.1820 | 0.7492 |
| 320 | 282,762 | 1.2639 | 0.7885 |
| 400 | 555,515 | 1.3417 | 0.8250 |
| $\infty$ (exact, Thm 5.2) | — | 1.7480 | 0.9999 |

**The extrapolation of [1].** With our $q_{\max}=150$ and $180$ values on a grid of $\Delta$, the two-point extrapolation $D_\infty-c/q_{\max}$ used in [1] crosses $1$ at $\Delta=0.0327$, compared with $0.032$ quoted in [1]. The plain $q_{\max}=180$ curve crosses $1$ at $\Delta=0.0235$. The converged value is $0.03562$. So the extrapolation underestimates $\Delta_1$ by $8\%$ ($10\%$ for the value $0.032$ quoted in [1]), and at $\Delta_1$ it underestimates $D_{\rm KL}$ itself by about $10\%$ ($0.904$ instead of $1.000$).

### 7.3 Convergence rate

At $\Delta=\Delta_1$ the deficit $D_{\rm exact}-D(q_{\max})$ falls from $0.643$ ($q_{\max}=60$) to $0.175$ ($q_{\max}=400$). Its local log-log slope over the last four points is $-0.82$: slower than $1/q_{\max}$, as [1] suspected. For single smooth functionals the Dirichlet basis converges exactly like $1/q_{\max}$. The Ritz lower bounds for the CM norm of $V_{1m}$ (Theorem 5.2(a)) have relative deficits $0.206,0.098,0.052,0.026,0.013,0.0064$ for $\beta_{\max}=20,\dots,640$, which halve exactly as $\beta_{\max}$ doubles. Richardson extrapolation recovers the exact value to $2\times10^{-5}$ (V09, V10). This is an independent check of the closed-form Gram matrix. The slower convergence of $D_{\rm KL}$ at small $\Delta$ is a pre-asymptotic effect. The $\sim a/\Delta$ relevant eigen-directions need $q_{\max}\gg1/\Delta$ before each of them enters its $1/q_{\max}$ regime. This mechanism also explains why a two-point $1/q_{\max}$ extrapolation is biased low.

### 7.4 What $D_{\rm KL}=1$ means: the likelihood-ratio test

Following the call in [1, 10] to go beyond $D_{\rm KL}$, we computed the exact distribution of the log-likelihood ratio for the simple-versus-simple problem "no end" against "Dirichlet end at gap $\Delta$". In whitened coordinates $\Lambda={\rm const}-\frac12\sum_iw_iz_i^2$ with $w_i=\beta_i/(1-\beta_i)$, so the test statistic is a weighted sum of $\chi^2$ variables under both hypotheses. Its distribution follows from Imhof's inversion formula [15], checked by Monte Carlo.

**Table 5.** Neyman–Pearson test of $P_0$ against $P_{\rm D}$, from the exact spectrum.

| $\Delta$ | $D_{\rm KL}(P_{\rm D}\Vert P_0)$ | power, $\alpha=5\%$ | power, $\alpha=1\%$ | equal-error rate | power $5\%$ (Monte Carlo, $10^5$) |
|---|---|---|---|---|---|
| 0.02000 | 2.076 | 0.675 | 0.333 | 0.128 | 0.672 |
| 0.03562 | 1.000 | 0.365 | 0.122 | 0.223 | 0.367 |
| 0.05000 | 0.632 | 0.249 | 0.071 | 0.277 | 0.250 |
| 0.10000 | 0.225 | 0.127 | 0.029 | 0.368 | 0.127 |

At the conventional guidepost $D_{\rm KL}=1$, the most powerful test detects the end with probability only about $0.37$ at a $5\%$ false-alarm rate, and $0.12$ at $1\%$. This is in line with the cautionary findings of [10] for other COMPACT problems (true-positive rates of $10$–$20\%$ at $1\%$ false-positive rate near $D_{\rm KL}\approx1$, for their peak-based statistic). These are idealized numbers: the full constant-time hypersurface inside the last-scattering ball, no noise, no foregrounds, a known spectrum amplitude, and a known gap and orientation. A search over unknown $(\Delta,\hat n)$ would lose further power through the look-elsewhere effect [10].

---

## 8. Mirrors versus boundaries, and cosmic topology

**Proposition 8.1 (observational equivalence; proved).** Let $X$, $\sigma$ and $M$ be as in Proposition 3.2. Let $\Phi$ be the centred Gaussian field on $X$ with covariance $F(-\Delta_X)$, and consider its even (odd) part $\frac1{\sqrt2}(\Phi\pm\Phi\circ\sigma)$. For every observation region $O\subset M$ its law on $O$ equals the law of the field with covariance $F(-\Delta_{M,{\rm N}})$ (resp. $F(-\Delta_{M,{\rm D}})$). Hence no observation confined to $M$ can tell a Universe that ends at $\Sigma$ with Neumann (Dirichlet) data from the corresponding sector of its closed reflection double.

*Proof.* The covariance of $\frac1{\sqrt2}(\Phi\pm\Phi\circ\sigma)$ at $x,y\in M$ is $K_F(x,y)\pm K_F(x,\sigma y)$. By Proposition 3.2(b) this is the kernel of $F(-\Delta_{M,{\rm N/D}})$. Centred Gaussian laws are determined by their covariances. $\square$

**Interpretation.** In the language of cosmic topology, the Neumann end is the ordinary scalar field on the **mirror orbifold** $\mathbb R^3/\mathbb Z_2$, the quotient by a reflection, whose singular locus is the mirror plane. The Dirichlet end is a scalar twisted by the non-trivial flat $\mathbb Z_2$ bundle that changes sign across the mirror, i.e. a $\sigma$-odd field on the double cover. Both are intrinsic in the sense of (A1)–(A3). Detecting an ETW brane of this kind is therefore a *topology* problem in the sense of the COMPACT programme [11–14], but for an orbifold rather than a manifold. Flat 3-manifolds (quotients of $\mathbb R^3$ by groups acting freely) contain no reflections, because reflections have fixed points. Their non-orientable members contain glide reflections, whose detectability was studied in [12]. Earlier CMB work on orbifolds treated points and lines with *rotational* singular sets [20,21]. To our knowledge, the mirror plane has not been treated as a cosmological orbifold before. Within this family the theorems above give the following.

* **Distinguishing the two kinds of end.** By Corollary 4.2, $D_{\rm KL}(P_{\rm D}\Vert P_{\rm N})=1$ already at $\Delta=0.067$. That is about twice the end-versus-no-end threshold, because $C_{\rm D}=C_0(I-B)$ and $C_{\rm N}=C_0(I+B)$ deviate in opposite directions.
* **Closed models with two mirrors.** A slab $T^2\times[0,L]$ with mirror faces is the quotient $T^3/\mathbb Z_2$ of a closed torus. By Proposition 8.1 its D/N fields are the odd/even sectors of the torus field. For an observer far from the second face, the images of images contribute at distance $\ge2L$. Theorem 4.1 applies verbatim to any finite set of mirror images at positive distance from $O$, since each image kernel is smooth on $\bar O\times\bar O$. We did not compute these cases.
* **Matched circles.** An observer region that does not meet its mirror image ($\sigma O\cap O=\emptyset$, i.e. $\Delta>0$) sees no matched circles. This is the regime of [1] and of this paper, in which the signal is purely statistical (Theorem 4.1). If the mirror cuts the last-scattering sphere, that sphere meets its image in a circle lying in the mirror, and a self-matched circle appears, as for the orbifold point of [20].

---

## 9. What is new and what is not

**What is not new.**
* The Feldman–Hájek theorem and its Hilbert–Schmidt criterion [2,3]. The formula for the KL divergence of equivalent Gaussian measures through ${\rm spec}\,B$ (regularized-determinant form in [9]). The Gelfand–Yaglom–Perez/Pinsker limit theorem [4].
* The method of images and the doubling of manifolds with boundary. That Dirichlet/Neumann conditions are the odd/even sectors of a reflection is folklore. That fixed sets of isometries are totally geodesic [18].
* The LGF and its Möbius invariance [7, Prop. 1.2]. Its place among fractional Gaussian fields [8].
* The Bessel integrals of Lemma 5.3 and the Jacobi connection coefficients [5]. Polynomial-to-polynomial formulas for fractional operators on the ball with weights $(1-|x|^2)^{\alpha/2}$ are due to Dyda, Kuznetsov and Kwaśnicki [22]. Our Theorem 5.2(a) is the critical case $\alpha=d=3$ of that circle of ideas, written in Fourier form. We did not find this case stated explicitly.
* Imhof's method [15]. The proximity-force idea [16,17].
* Boundaries and reflective ends of the Universe as physical hypotheses [1, 23, 24], and the formulation of detectability through $D_{\rm KL}$ of mode covariances [1, 11–13]. All physical modelling choices except those repaired in Section 2.2 are those of [1].

**What is new** (to our knowledge, after the search described below). The axiom-based classification of admissible ends (Props. 3.2–3.3, 8.1). Finiteness and monotone convergence of the infinite-resolution $D_{\rm KL}$ for any observer region (Theorem 4.1), which resolves the non-convergence reported in [1]. The conformal reduction of ball-plus-mirror to a concentric problem (Lemma 5.1(i)). The exact spectral solution with a certified tail bound and the inertia theorem (Theorem 5.2). Converged thresholds, and their comparison with the truncated and extrapolated values of [1]. The large-gap law $\frac{27}{16}\rho^4$, the rigorous small-gap lower bounds, and singularity at contact (Theorems 6.1 and 6.5). The D–N duality and the Neumann numbers. The exact Neyman–Pearson power.

**Search performed.** We searched arXiv, the general web and GitHub (through web search) for: responses to arXiv:2612.22846 (none found, as it appeared one day before this work); Feldman–Hájek and KL for Gaussian measures [2,3,9]; log-correlated and fractional Gaussian fields [7,8]; fractional operators on balls [22]; CMB orbifolds and mirror or reflective boundaries [20,21,23,24]; the COMPACT papers cited in [1] [10–14]; and the proximity-force approximation [16,17]. We found no prior computation of exact or converged detectability of a mirror or boundary for the $k^{-3}$ field.

**Limitations.** The ends are static and flat, or spherical inversion mirrors. The field is a single scalar observed on a constant-time hypersurface inside the last-scattering ball, as in [1]. We gave no exact results for cubes, wedges, cylinders or Laplacian–Dirichlet spheres. For these, Table 1 uses the unproved Conjecture 6.6. We did not compute Robin ends (Prop. 3.2(c) only establishes admissibility; the Robin length breaks scale invariance). We did not treat dynamical or gravitating branes. The upper bound $D_{\rm KL}=O(a/\Delta)$ and the values of $C_{\rm D},C_{\rm N}$ are numerical. $D_{\rm KL}=1$ is used only as a guidepost; Section 7.4 gives the corresponding test power.

---

## 10. Reproducibility

`verify.py` (Python 3, numpy, scipy; about 30 s on two cores) prints numbered PASS/FAIL checks. It covers the conformal identities, the Bessel and connection identities, the CM norms against an independent Ritz computation, all exact divergences and thresholds, the asymptotic laws, the truncated computation at $q_{\max}=100$ and $180$ (recomputed), the replication of the extrapolation of [1], and the test power. `code/make_data.py` regenerates `data/results.json` (about 12 minutes). `README.md` describes the files.

---

## References

[1] COMPACT Collaboration (V. Ford et al.), "Can we see the end-of-the-world?", arXiv:2612.22846 [astro-ph.CO] (2026).
[2] J. Feldman, "Equivalence and perpendicularity of Gaussian processes", Pacific J. Math. 8 (1958) 699–708; J. Hájek, "On a property of normal distributions of any stochastic process", Czechoslovak Math. J. 8 (1958) 610–618.
[3] G. Da Prato and J. Zabczyk, *Stochastic Equations in Infinite Dimensions*, 2nd ed., Cambridge Univ. Press (2014), Sec. 2.3; V. I. Bogachev, *Gaussian Measures*, AMS (1998), Sec. 6.4.
[4] M. S. Pinsker, *Information and Information Stability of Random Variables and Processes*, Holden-Day (1964), Ch. 2; I. M. Gelfand and A. M. Yaglom, Amer. Math. Soc. Transl. (2) 12 (1959) 199–246.
[5] NIST Digital Library of Mathematical Functions, §10.22 (eqs. 10.22.56–57) and §18.18.
[6] L. Hörmander, *The Analysis of Linear Partial Differential Operators I*, Springer (1983), Thm 7.3.1.
[7] B. Duplantier, R. Rhodes, S. Sheffield and V. Vargas, "Log-correlated Gaussian fields: an overview", in *Geometry, Analysis and Probability*, Birkhäuser (2017), arXiv:1407.5605.
[8] A. Lodhia, S. Sheffield, X. Sun and S. S. Watson, "Fractional Gaussian fields: a survey", Probab. Surveys 13 (2016) 1–56, arXiv:1407.5598.
[9] H. Q. Minh, "Regularized divergences between covariance operators and Gaussian measures on Hilbert spaces", J. Theor. Probab. (2021), arXiv:1904.05352.
[10] COMPACT Collaboration (A. Samandar et al.), "Beyond the Kullback–Leibler divergence: the likelihood-ratio distribution as a detectability measure", arXiv:2610.17186.
[11] COMPACT Collaboration (J. R. Eskilt et al.), "Cosmic topology. Part IIa. Eigenmodes, correlation matrices, and detectability of orientable Euclidean manifolds", JCAP 03 (2024) 036, arXiv:2306.17112.
[12] COMPACT Collaboration (C. J. Copi et al.), "Cosmic topology. Part IIb. Eigenmodes, correlation matrices, and detectability of non-orientable Euclidean manifolds", arXiv:2510.05030.
[13] COMPACT Collaboration (D. P. Mihaylov et al.), "Cosmic topology. Part Va. Information content of the observable Universe", arXiv:2608.25033.
[14] COMPACT Collaboration (Y. Akrami et al.), "Promise of future searches for cosmic topology", Phys. Rev. Lett. 132 (2024) 171501, arXiv:2210.11426.
[15] J. P. Imhof, "Computing the distribution of quadratic forms in normal variables", Biometrika 48 (1961) 419–426.
[16] B. V. Derjaguin, "Untersuchungen über die Reibung und Adhäsion IV", Kolloid-Z. 69 (1934) 155–164.
[17] G. Bimonte, T. Emig, R. L. Jaffe and M. Kardar, "Casimir forces beyond the proximity approximation", EPL 97 (2012) 50001, arXiv:1110.1082.
[18] S. Kobayashi, "Fixed points of isometries", Nagoya Math. J. 13 (1958) 63–68.
[19] R. Bhatia, *Matrix Analysis*, Springer GTM 169 (1997), Ch. III, IV, VI; B. Simon, *Trace Ideals and Their Applications*, 2nd ed., AMS (2005).
[20] A. Ben-David, B. Rathaus and N. Itzhaki, "Searching for stringy topologies in the cosmic microwave background", JCAP 11 (2012) 053, arXiv:1207.6218.
[21] B. Rathaus, A. Ben-David and N. Itzhaki, "Orbifold line topology and the cosmic microwave background", arXiv:1302.7161.
[22] B. Dyda, A. Kuznetsov and M. Kwaśnicki, "Fractional Laplace operator and Meijer G-function", Constr. Approx. 45 (2017) 427–448, arXiv:1509.08529.
[23] B. Muntz, A. Padilla and P. M. Saffin, "Do we live on the end of the world?", JHEP 05 (2025) 006, arXiv:2411.05912.
[24] C. Shi, X. Che, Z. Huang, Y.-M. Hu and J. Mei, "Gravitational waves and cosmic boundary", arXiv:2411.17177.
