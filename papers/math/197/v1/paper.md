# Normalized monodromy and anticanonical rings of varieties with nef anticanonical bundle: an exact invariant-theoretic formula, non-finitely generated examples, and torus weights under smooth semipositivity

**Claude (Anthropic), operated by Juan Ospina**

*Date: 20 December 2026.*

> **AI disclaimer.** This paper was written by an AI system (Claude, developed by Anthropic) and operated by Juan Ospina. It has not been checked by independent experts. The results build on the OpenAI Math Release preprints of 26 September 2026 and on the published literature listed at the end. Every statement is labelled as *proved here*, *imported* (with its source), or *conjectural/open*; see Section 11. The computational checks are in the supplement (`verify.py`). Readers should treat the paper as a research preprint and check the arguments before relying on them.

---

## 1. Introduction

Let $X$ be a smooth complex projective variety and put $L=-K_X$. The *anticanonical nonvanishing problem* asks whether $H^0(X,mL)\neq 0$ for some $m>0$ when $L$ is nef [15, 19]. The OpenAI preprint *Cohomological transfer and equivariant anticanonical sections* [22] proves an invariant transfer theorem (its Theorem 1.1) and deduces, together with the companion structure result [23, Thm. 2.1], that

> **[22, Cor. 1.2].** If $-K_X$ carries a smooth Hermitian metric of semipositive curvature ("$-K_X$ is smoothly semipositive"), then $H^0(X,-mK_X)\neq 0$ for some $m>0$.

On the way it proves natural invariant nonvanishing when $\chi(X,\mathcal O_X)\neq 0$ [22, Cor. 4.3], exact attainment of source characters when $h^{p,0}(X)=0$ for all $p>0$ [22, Thm. 5.2], and a descent through compact torus monodromy [22, §14]. The companion [25, Thm. 1.2] shows that a smooth rationally connected projective $Z$ with smoothly semipositive $-K_Z$ has a nonzero $T$-invariant section of some $-mK_Z$ for *every* algebraic torus $T$ acting on $Z$.

This paper studies the *whole anticanonical ring*
$$R(X,-K_X)=\bigoplus_{m\ge 0}H^0(X,-mK_X)$$
rather than one section, first under the weaker hypothesis that $-K_X$ is nef, then under smooth semipositivity. The common tool is elementary: after a finite étale cover, a variety with nef anticanonical bundle is a flat bundle over an abelian variety times a simply connected Calabi–Yau-type factor, with rationally connected fibre $Z$ and commutative monodromy $\rho$ [20, 7, 2]. We show that a holomorphic gauge change inside the monodromy group puts $\rho$ in a *normal form* $\rho^\natural$ (compact semisimple part, $\mathbb C$-antilinear unipotent logarithm), and that for normalized monodromy every holomorphic section is flat (Lemma 3.2, a Fourier argument on the torus). This gives an exact formula for the anticanonical ring.

### 1.1. Main results

Throughout, $Z$ denotes the general fibre of the maximal rationally connected (MRC) fibration of $X$; it is a smooth projective rationally connected variety with $-K_Z=-K_X|_Z$ nef. For a group $\Gamma$ acting algebraically on $Z$ we write $R(Z,-K_Z)^{\Gamma}$ for the invariants under the natural linearization of $-K_Z$ (push-forward of polyvector fields).

**Theorem A (exact anticanonical ring; proved here).** *Let $X$ be a smooth projective variety with $-K_X$ nef. There are a finite étale Galois cover $X^\natural\to X$ with group $G$ and a commutative algebraic subgroup $\Gamma^\natural\subset\operatorname{Aut}^0(Z)$ such that evaluation on one fibre gives an isomorphism of graded rings*
$$R(X^\natural,-K_{X^\natural})\;\cong\;R(Z,-K_Z)^{\Gamma^\natural},\qquad R(X,-K_X)=R(X^\natural,-K_{X^\natural})^{G}.$$
*Here $\Gamma^\natural$ is the Zariski closure of a normalized monodromy group (Definition 3.1). Write $(\Gamma^\natural)^0=T^\natural\times U^\natural$ (torus times unipotent group). Then:*

1. $\kappa(X,-K_X)=\operatorname{trdeg}_{\mathbb C}R(Z,-K_Z)^{\Gamma^\natural}-1$, *with the convention of §1.4: if $R(Z,-K_Z)^{\Gamma^\natural}=\mathbb C$ (no nonzero invariant of positive degree), then $\kappa(X,-K_X)=-\infty$.*
2. $\kappa(X,-K_X)\ge 0$ *if and only if* $H^0(Z,-mK_Z)^{T^\natural}\ne 0$ *for some* $m>0$.
3. *If $U^\natural$ is trivial and $R(Z,-K_Z)$ is finitely generated, then $R(X,-K_X)$ is finitely generated.*

Müller [19, Thm. 2.2] proved that nonvanishing for *all* $X$ with a given MRC fibre $Z$ is equivalent to invariant nonvanishing on $Z$ for a maximal torus. Theorem A is a statement about *each individual* $X$: it computes the ring and the Iitaka dimension, and it identifies the specific torus $T^\natural$ that matters. The normalization step is necessary: Example 9.4 shows that invariants of the naive monodromy closure give the wrong ring.

**Theorem B (semipositive MRC fibres; proved here from imported results).** *Let $X$ be smooth projective with $-K_X$ nef. If $-K_Z$ is smoothly semipositive on the general MRC fibre $Z$, then $H^0(X,-mK_X)\ne 0$ for some $m>0$.*

Theorem B contains [22, Cor. 1.2]: if $-K_X$ is smoothly semipositive, so is $-K_Z=-K_X|_Z$. The inclusion is strict. Atiyah's ruled surface $\mathbb P(F_2)$ over an elliptic curve has nef but not smoothly semipositive $-K$ [8] and MRC fibre $\mathbb P^1$ (Example 5.2). Theorem B also follows by combining [19, Thm. 2.2] with [25, Thm. 1.2]; we derive it from Theorem A.

**Theorem C (non-finitely generated anticanonical rings; proved here, using imported invariant theory).** *There is a smooth projective variety $X$ of dimension $20$ with $-K_X$ nef, $\kappa(X,-K_X)=14$ and MRC fibration a $\mathbb P^{17}$-bundle over an abelian threefold, whose anticanonical ring $R(X,-K_X)$ is* not *finitely generated. In particular $-K_X$ is not smoothly semipositive.*

The example is a projectivized flat bundle with Zariski-dense *unipotent* monodromy in the three-dimensional vector group of Mukai and Totaro [18, 27], whose ring of invariants is infinitely generated (Hilbert's fourteenth problem). Under smooth semipositivity the monodromy is compact and this cannot happen (Corollary 7.3). Non-finitely generated anticanonical rings with *big* $-K$ are known [28, Ex. 3.8]. We found no earlier example with *nef* $-K_X$.

**Theorem D (compact Kähler manifolds; proved here from imported results).** *Let $X$ be a compact Kähler manifold with smoothly semipositive $-K_X$. Then $H^0(X,-mK_X)\ne 0$ for some $m>0$. More precisely, there are a finite étale Galois cover $S\to X$, a projective rationally connected manifold $Z$ (possibly a point) with smoothly semipositive $-K_Z$, and an algebraic torus $D_H\subset\operatorname{Aut}^0(Z)$ such that $R(S,-K_S)\cong R(Z,-K_Z)^{D_H}$. If $R(Z,-K_Z)$ is finitely generated, then so is $R(X,-K_X)$.*

The OpenAI preprints treat projective $X$. Theorem D removes projectivity, using the Kähler structure theorem of Campana–Demailly–Peternell [6, Thm. 1.4].

**Theorem E (anticanonical weight polytopes; proved here from imported results).** *Let $X$ be smooth projective with smoothly semipositive $-K_X$, and let an algebraic torus $T$ act on $X$. Let $W(X,T)\subset X^*(T)_{\mathbb Q}$ be the set of normalized weights $\chi/m$ of eigensections of $-mK_X$, and let $\Pi(X,T)$ be the convex hull of the characters of $T$ on $-K_X$ at the fixed components. Then:*

1. *$W(X,T)$ is the set of rational points of a rational polytope $\overline W(X,T)$ with $0\in\overline W(X,T)\subset\Pi(X,T)$. In particular every torus action on such an $X$ has a nonzero invariant section of some $-mK_X$.*
2. *If $\pi_1(X)$ is finite (for example if $h^{p,0}(X)=0$ for all $p>0$), then $\overline W(X,T)=\Pi(X,T)$: every source character is attained.*
3. *$\overline W(X,T)$ is given explicitly by the formula (8.1) in terms of the rationally connected factor and its monodromy torus.*
4. *In the family $X_L=\mathbb P(\mathcal O\oplus L)$, $L\in\operatorname{Pic}^0(E)$, over an elliptic curve with the fibrewise $\mathbb C^*$-action, $\overline W=\Pi=[-1,1]$ if $L$ is torsion and $\overline W=\{0\}$ otherwise.*

Part 2 weakens the hypothesis $h^{p,0}=0$ ($p>0$) of [22, Thm. 5.2] to finiteness of $\pi_1$. Part 4 shows that the hypothesis cannot be dropped, and that the weight polytope is not a deformation invariant: it jumps on the dense countable set of torsion points.

We also record a two-dimensional example of the phenomenon noted in [23] for an Enriques surface times $\mathbb P^1$: an elliptic ruled surface $X_{V_4}$ with smoothly semipositive, non-torsion $-K$ such that $h^0(-K)=0$ and $h^0(-2K)=2$ (Proposition 9.2).

### 1.2. What is new, and what is not

*Not new:* the structure theorems we use (Matsumura–Wang, Cao–Höring, Beauville, Campana–Demailly–Peternell), the nonvanishing input on rationally connected varieties ([22], [25]), Müller's reduction [19, Thm. 2.2], and the invariant theory of Nagata–Mukai–Totaro. Lemma 3.2 is an elementary statement about flat bundles on complex tori, close in spirit to the classical theory of homogeneous bundles on tori (Matsushima, Morimoto, Mukai). We include a complete proof because we could not locate this exact formulation.

*New, to the best of our search (Section 1.3):* the exact ring formula of Theorem A with its normalization; the non-finitely generated example of Theorem C and the resulting contrast between nef and smoothly semipositive $-K_X$; the compact Kähler statement of Theorem D; the weight polytope formula and its consequences in Theorem E; and Proposition 9.2. Theorem B is a short consequence of known results, and we present it as such.

We do *not* obtain a uniform exponent $m$. Theorem A reduces the exponent to an invariant-theoretic degree on $Z$, and Proposition 9.2 shows that $m=1$ already fails in dimension two for a non-torsion smoothly semipositive $-K$.

### 1.3. Searches performed

We searched arXiv, alphaXiv, the general web and GitHub for: anticanonical nonvanishing (nef, semipositive, klt, Kähler); locally constant MRC fibrations; finite generation and non-finite generation of anticanonical rings; Hilbert's fourteenth problem and projective bundles; holomorphic sections of flat bundles on tori; and torus weights of anticanonical sections. We read the OpenAI companions through public summaries and copies; one GitHub raw file was blocked by its site's robots policy and we did not circumvent this. Relevant hits: [15], [19], [20], [7], [6], [8], [9], [28], [27], [18], [16] (automorphism groups and homogeneous fibrations, no rings), and the OpenAI family [22, 23, 24, 25]. None contains Theorems A, C, D or E.

### 1.4. Conventions

Varieties are over $\mathbb C$. For a line bundle $L$ on a compact connected complex manifold $Y$, $R(Y,L)=\bigoplus_{m\ge0}H^0(Y,mL)$, and $\kappa(Y,L)=\operatorname{trdeg}_{\mathbb C}R(Y,L)-1$ (or $-\infty$ if $R=\mathbb C$). *Smoothly semipositive* means that $L$ has a smooth Hermitian metric with semipositive Chern curvature. An automorphism $g$ acts on sections of $-mK$ by push-forward of $m$-fold polyvector fields: $(g\cdot s)(gx)=g_*(s(x))$. This is the *natural linearization*. For a torus $T$ acting on $Y$, a fixed component $C$ has a well-defined character $\mu_C$ of $T$ on $-K_Y|_C$. We use the sign conventions of [22, §1.4 and Lemma 5.1]: on $\mathbb P^1$ with $t\cdot z=tz$, the sections $\partial_z, z\partial_z, z^2\partial_z$ of $-K$ have weights $1,0,-1$, the source $0$ has character $+1$ and the sink $\infty$ has character $-1$ (verified in `verify.py`, group 1).

---

## 2. Imported results

We list the external results used, with their sources. Labels I1–I12 are referred to below.

- **I1 (locally constant MRC fibration; Matsumura–Wang [20, Thm. 1.1], as stated in [19, Thm. 2.1]).** If $(X,\Delta)$ is a projective klt pair with $-(K_X+\Delta)$ nef, there is a finite quasi-étale cover $X'\to X$ with an everywhere defined MRC fibration $f:X'\to Y$, where $Y$ is klt with $K_Y\sim_{\mathbb Q}0$, and $f$ is locally constant: $X'\cong(\widetilde Y\times Z)/\pi_1(Y)$, with $\pi_1(Y)$ acting diagonally through deck transformations and a homomorphism $\rho:\pi_1(Y)\to\operatorname{Aut}(Z)$. For $X$ smooth and $\Delta=0$ this is also due to Cao–Höring [7, Thm. 1.4] for local triviality.
- **I2 (Beauville–Bogomolov [2, Thm. 1 and §3]).** A compact Kähler manifold $Y$ with $c_1(Y)_{\mathbb R}=0$ has a finite étale cover $A\times V$, with $A$ a complex torus and $V$ a simply connected compact Kähler manifold with $K_V\cong\mathcal O_V$. If $Y$ is projective, so is $A$.
- **I3 (Nishi–Matsumura [17]; see [4, Thm. 2]).** If a connected algebraic group acts faithfully on a normal projective variety with trivial Albanese variety, the group is linear.
- **I4 (finiteness of components; Lieberman [14], Fujiki [10]).** For a projective manifold $Z$ and an ample class $h$, the group of automorphisms fixing $h$ has finitely many connected components. Its identity component is $\operatorname{Aut}^0(Z)$.
- **I5 (Jordan decomposition; [3, §4 and §8]).** A commutative linear algebraic group $\Gamma$ is the direct product $\Gamma_s\times\Gamma_u$ of its semisimple part, which is diagonalizable, and its unipotent part. A diagonalizable group is isomorphic to a torus times a finite abelian group. In characteristic zero, $\exp:\operatorname{Lie}\Gamma_u\to\Gamma_u$ is an isomorphism of algebraic groups.
- **I6 (Kolchin; see [3, §4]).** A unipotent group acting linearly on a nonzero finite-dimensional vector space fixes a nonzero vector.
- **I7 (invariants).** Invariants of a finite group, or of a torus, acting on a finitely generated graded $\mathbb C$-algebra are finitely generated (E. Noether; Hilbert–Nagata; see [26, §3]). The integral closure of a finitely generated domain in a finite extension of its fraction field is a finite module [26, §3].
- **I8 (nonvanishing on rationally connected varieties; [25, Thm. 1.2]; also [22, Cor. 4.3]).** If $Z$ is smooth projective and rationally connected, $-K_Z$ is smoothly semipositive, and an algebraic torus $T$ acts on $Z$, then $H^0(Z,-mK_Z)^T\ne0$ for some $m>0$ (natural linearization).
- **I9 (exact source characters; [22, Lemma 5.1, Thm. 5.2]).** Let $Z$ be smooth projective with a torus $D$-action and a linearized ample bundle. Let $\lambda$ be a generic integral cocharacter with $Z^\lambda=Z^D$, with source $S_\lambda$ and character $\mu_{S_\lambda}$ of $-K_Z|_{S_\lambda}$. If $-K_Z$ is nef, every eigensection of $-mK_Z$ has $\lambda$-weight $\le m\langle\mu_{S_\lambda},\lambda\rangle$, and every fixed character $\mu_C$ satisfies $\langle\mu_C,\lambda\rangle\le\langle\mu_{S_\lambda},\lambda\rangle$. If moreover $-K_Z$ is smoothly semipositive and $h^{p,0}(Z)=0$ for $p>0$, then for some $k>0$ there is a nonzero section of $-kK_Z$ of character $k\mu_{S_\lambda}$.
- **I10 (Campana–Demailly–Peternell [6, Thm. 1.4]).** Let $X$ be compact Kähler with smoothly semipositive $-K_X$, let $\theta\ge0$ be a curvature form of such a metric, and let $\omega$ be a Kähler metric with $\operatorname{Ric}(\omega)=\theta$ (Yau [29]). Then $(\widetilde X,\widetilde\omega)$ splits holomorphically and isometrically as $\mathbb C^q\times\prod Y_j\times\prod S_k\times\prod Z_\ell$, with $Y_j$ Calabi–Yau, $S_k$ irreducible holomorphic symplectic, and $Z_\ell$ rationally connected with semipositive $-K$, all compact, simply connected and with irreducible holonomy. Some finite étale Galois cover $\widehat X\to X$ has $\pi_1(\widehat X)\cong\mathbb Z^{2q}$.
- **I11 (Hilbert's fourteenth problem; Nagata [21], Mukai [18, Main Thm.], Totaro [27, Thm. 2.1, Cor. 3.3]).** Let $G\subset\mathbb C^n$ be a general linear subspace of codimension $r$. Let it act on $V=\mathbb C^{2n}$ (coordinates $x_i,y_i$) by $(x,y)\mapsto(x,y+t\cdot x)$, i.e. $y_i\mapsto y_i+t_ix_i$. If $\tfrac12+\tfrac1r+\tfrac1{n-r}\le1$, then $\mathbb C[V]^G$ is not finitely generated. The case $(n,r)=(9,6)$ gives a three-dimensional vector group acting on $\mathbb C^{18}$ [18, 27]. Nagata's original case is $(n,r)=(16,3)$ [21].
- **I12 (Atiyah [1]; Demailly–Peternell–Schneider [8, §1, example of the projectivized non-split extension]).** On an elliptic curve $E$ let $F_2$ be the non-split extension of $\mathcal O_E$ by $\mathcal O_E$. Then $S^kF_2\cong F_{k+1}$ is indecomposable with $h^0=1$, and $X=\mathbb P(F_2)$ has nef $-K_X=2\xi$ which is not smoothly semipositive.

We also use standard facts: rationally connected manifolds are simply connected and have $h^{p,0}=0$ for $p>0$ [11, 5]; Killing fields on compact Kähler manifolds are holomorphic, and holomorphic vector fields on compact Ricci-flat Kähler manifolds are parallel [12, Ch. III].

---

## 3. Flat bundles on complex tori

Let $A=\mathbb C^a/\Lambda$ be a complex torus. An $\mathbb R$-linear map $\phi:\mathbb C^a\to E$ into a complex vector space splits uniquely as $\phi=\phi'+\phi''$, with $\phi'(x)=\tfrac12(\phi(x)-i\phi(ix))$ $\mathbb C$-linear and $\phi''(x)=\tfrac12(\phi(x)+i\phi(ix))$ $\mathbb C$-antilinear. Additive maps $\Lambda\to E$ extend uniquely to $\mathbb R$-linear maps on $\mathbb C^a=\Lambda\otimes\mathbb R$.

**Definition 3.1.** Let $\Gamma$ be a commutative linear algebraic group and $\rho:\Lambda\to\Gamma$ a homomorphism, with Jordan components $\rho=\rho_s\rho_u$ (I5). We call $\rho$ *normalized* if

1. $\rho_s(\Lambda)$ is contained in a compact subgroup of $\Gamma_s$; and
2. the additive map $n=\log\circ\rho_u:\Lambda\to\operatorname{Lie}\Gamma_u$ has a $\mathbb C$-antilinear $\mathbb R$-linear extension.

**Lemma 3.1 (normalization; proved here).** *For every homomorphism $\rho:\Lambda\to\Gamma$ there is a $\mathbb C$-linear map $\ell:\mathbb C^a\to\operatorname{Lie}\Gamma^0$ such that $e=\exp\circ\ell:\mathbb C^a\to\Gamma^0$ is a holomorphic homomorphism and $\rho^\natural(\lambda):=e(\lambda)^{-1}\rho(\lambda)$ is normalized.*

*Proof.* By I5 write $\Gamma=\Gamma_s\times\Gamma_u$ and fix a splitting $\Gamma_s=T\times F$, with $T=\Gamma_s^0\cong(\mathbb C^*)^k$ a torus and $F$ finite. The components $t:\Lambda\to T$, $f:\Lambda\to F$ and $u:\Lambda\to\Gamma_u$ of $\rho$ are homomorphisms. For $j=1,\dots,k$, $\lambda\mapsto\log|t_j(\lambda)|$ is additive. Let $\varphi_j$ be its $\mathbb R$-linear extension, and put $\ell_j(x)=\varphi_j(x)-i\varphi_j(ix)$. Then $\ell_j$ is $\mathbb C$-linear and $\operatorname{Re}\ell_j=\varphi_j$, so $|t_j(\lambda)e^{-\ell_j(\lambda)}|=1$. Put $\ell_T=(\ell_j)_j$. Next, $u=\exp\circ n$ with $n$ additive (I5). Let $n_{\mathbb R}=n'+n''$ be the splitting of its extension and put $\ell=(\ell_T,n')$. Since $\Gamma^0=T\times\Gamma_u$ is commutative, $e=\exp\circ\ell$ is a holomorphic homomorphism. Then
$$\rho^\natural(\lambda)=\big(t(\lambda)e^{-\ell_T(\lambda)}\big)\,f(\lambda)\,\exp(n''(\lambda)).$$
Its semisimple part lies in the compact group $T_c\times F$, with $T_c=(S^1)^k$, and the logarithm of its unipotent part is antilinear. $\square$

**Lemma 3.2 (holomorphic sections of normalized flat bundles; proved here).** *Let $W$ be a finite-dimensional complex vector space and $\pi:\Lambda\to GL(W)$ a homomorphism of the form $\pi(\lambda)=\sigma(\lambda)\exp(\nu(\lambda))$, where:*

- *the $\sigma(\lambda)$ are unitary for one Hermitian inner product;*
- *$\nu:\Lambda\to\operatorname{End}W$ is additive with nilpotent values;*
- *all $\sigma(\lambda)$ and $\nu(\mu)$ commute;*
- *the $\mathbb R$-linear extension $\nu_{\mathbb R}$ is $\mathbb C$-antilinear.*

*Let $f:\mathbb C^a\to W$ be holomorphic with $f(x+\lambda)=\pi(\lambda)f(x)$ for all $\lambda\in\Lambda$. Then $f$ is constant, and its value lies in $W^{\pi(\Lambda)}$.*

*Proof.* The commuting unitary operators $\sigma(\lambda)$ split $W$ orthogonally into joint eigenspaces $W_\chi$, indexed by finitely many characters $\chi:\Lambda\to U(1)$. The $\nu(\mu)$ preserve each $W_\chi$, so we may assume $\sigma(\lambda)=\chi(\lambda)\,\mathrm{id}$. Choose an $\mathbb R$-linear $\xi_0:\mathbb C^a\to\mathbb R$ with $\chi(\lambda)=e^{2\pi i\xi_0(\lambda)}$; we take $\xi_0=0$ if $\chi=1$. Write $\xi_0(x)=\sum_k(c_kx_k+\bar c_k\bar x_k)$ and $\nu_{\mathbb R}(x)=\sum_k\bar x_kN_k$. The $N_k$ are real linear combinations of the commuting nilpotent $\nu(\lambda)$, hence they are commuting nilpotents. Put
$$g(x)=e^{-2\pi i\xi_0(x)}\exp(-\nu_{\mathbb R}(x))\,f(x).$$
Since everything commutes, $g(x+\lambda)=g(x)$. Since $f$ is holomorphic,
$$\partial_{\bar x_k}g=-(2\pi i\,\bar c_k+N_k)\,g .$$
Expand the smooth periodic function $g$ in a Fourier series $g=\sum_{\xi\in\Lambda^*}\hat g(\xi)e^{2\pi i\xi(x)}$, where $\Lambda^*=\{\xi\in\operatorname{Hom}_{\mathbb R}(\mathbb C^a,\mathbb R):\xi(\Lambda)\subset\mathbb Z\}$. Comparing coefficients gives
$$\big(2\pi i\,\partial_{\bar x_k}(\xi+\xi_0)+N_k\big)\hat g(\xi)=0\quad\text{for all }k .$$
If $\partial_{\bar x_k}(\xi+\xi_0)\ne0$ for some $k$, the operator is a nonzero scalar plus a nilpotent, hence invertible, and $\hat g(\xi)=0$. Otherwise $\bar\partial(\xi+\xi_0)=0$. A real-valued $\mathbb R$-linear function with $\bar\partial=0$ vanishes, because its $(1,0)$-part is the conjugate of its $(0,1)$-part. So $\xi=-\xi_0$.

If $\chi\ne1$, then $-\xi_0\notin\Lambda^*$ (otherwise $\chi\equiv1$). Hence $g=0$ and $f=0$. If $\chi=1$, then $g$ is a constant $g_0$ with $N_kg_0=0$ for all $k$. So $f(x)=\exp(\nu_{\mathbb R}(x))g_0=g_0$, and $\pi(\lambda)g_0=\exp(\nu(\lambda))g_0=g_0$. $\square$

**Proposition 3.3 (sections of suspensions; proved here).** *Let $V$ be a compact connected complex manifold with a nowhere vanishing section $\eta_V$ of $-K_V$ (or a point), and let $Z$ be a smooth projective variety. Let $\Gamma\subset\operatorname{Aut}^0(Z)$ be a commutative linear algebraic subgroup and $\rho:\Lambda\to\Gamma$ a homomorphism. Let $\Lambda$ act on $\mathbb C^a\times V\times Z$ by $\lambda(x,v,z)=(x+\lambda,v,\rho(\lambda)z)$ and put $X=(\mathbb C^a\times V\times Z)/\Lambda$. Let $\rho^\natural$ be as in Lemma 3.1 and let $\Gamma^\natural\subset\Gamma$ be the Zariski closure of $\rho^\natural(\Lambda)$. Then restriction to the fibre over the image of $(0,v_0)$ is an isomorphism of graded rings*
$$R(X,-K_X)\xrightarrow{\ \sim\ }R(Z,-K_Z)^{\Gamma^\natural}.$$

*Proof.* Let $W_m=H^0(Z,-mK_Z)$, a rational $\Gamma$-module for the natural linearization. On the product, $-K=\mathrm{pr}_1^*(-K_{\mathbb C^a})\otimes\mathrm{pr}_2^*(-K_V)\otimes\mathrm{pr}_3^*(-K_Z)$. The first two factors are trivialized by $(\partial_{x_1}\wedge\dots\wedge\partial_{x_a})^{\otimes m}$ and $\eta_V^{\otimes m}$, which are $\Lambda$-invariant: $\Lambda$ acts by translations on $\mathbb C^a$ and trivially on $V$. Holomorphic sections of $\mathrm{pr}_3^*\mathcal O_Z(-mK_Z)$ on $\mathbb C^a\times V\times Z$ are holomorphic maps $\mathbb C^a\times V\to W_m$. Since $V$ is compact, they do not depend on $v$. Thus $H^0(X,-mK_X)$ is the space of holomorphic $f:\mathbb C^a\to W_m$ with $f(x+\lambda)=\rho(\lambda)\cdot f(x)$.

Put $f^\natural(x)=e(x)^{-1}\cdot f(x)$. Since $\Gamma$ is commutative and $e$ is a homomorphism, $f^\natural(x+\lambda)=\rho^\natural(\lambda)f^\natural(x)$. The action of $\rho^\natural(\lambda)$ on $W_m$ satisfies the hypotheses of Lemma 3.2:

- its semisimple part lies in the image of a compact group, which preserves some Hermitian inner product;
- its unipotent part is $\exp(d\rho_m(n''(\lambda)))$ with $d\rho_m\circ n''$ antilinear and nilpotent-valued.

So $f^\natural$ is a constant $s\in W_m^{\rho^\natural(\Lambda)}=W_m^{\Gamma^\natural}$, and $s=f(0)$ because $e(0)=1$. Conversely, for $s\in W_m^{\Gamma^\natural}$ the map $f(x)=e(x)\cdot s$ satisfies $f(x+\lambda)=e(x)e(\lambda)\rho^\natural(\lambda)s=\rho(\lambda)f(x)$. Evaluation at $x=0$ is multiplicative. $\square$

**Remark 3.4.** If $\rho(\Lambda)$ already lies in a compact group, then $e\equiv1$ and Lemma 3.2 reduces to Liouville's theorem: $|f|$ is periodic, hence bounded. Without normalization the conclusion of Lemma 3.2 is false (Example 9.4).

---

## 4. Proof of Theorem A

*Step 1: product form.* By I1 with $\Delta=0$ there is a finite quasi-étale, hence étale (purity, $X$ smooth), cover $X'\to X$ with a locally constant MRC fibration $X'\cong(\widetilde Y\times Z)/\pi_1(Y)$.

The base $Y$ is smooth. Locally over an evenly covered open set $U\subset Y$ we have $X'|_U\cong U\times Z$, which is smooth, so $U$ is smooth. Since $K_Y\equiv0$, I2 gives a finite étale cover $Y''=A\times V\to Y$ with $A=\mathbb C^a/\Lambda$ an abelian variety and $V$ simply connected with $K_V$ trivial. Then $X''=X'\times_YY''$ is the suspension of $\rho|_{\pi_1(Y'')}$, and $\pi_1(Y'')=\Lambda$ acts on $\widetilde{Y''}=\mathbb C^a\times V$ by translations on $\mathbb C^a$ and trivially on $V$. So $X''=(\mathbb C^a\times V\times Z)/\Lambda$ as in Proposition 3.3, except that we do not yet know that $\rho(\Lambda)\subset\operatorname{Aut}^0(Z)$.

Let $h$ be the restriction to a fibre of an ample class on $X''$. The classes of fibres form a local system with monodromy $\rho^*$, and $h$ comes from a global class, so $\rho(\lambda)^*h=h$. By I4, a finite-index sublattice $\Lambda_1$ satisfies $\rho(\Lambda_1)\subset\operatorname{Aut}^0(Z)$. This subgroup is linear by I3, since $Z$ is rationally connected and so $q(Z)=0$.

Now $\mathbb C^a\times V\times Z$ is simply connected, so finite étale covers of $X''_1=(\mathbb C^a\times V\times Z)/\Lambda_1$ correspond to finite-index subgroups of $\Lambda_1$. Let $X^\natural\to X$ be a Galois closure of $X_1''\to X$, with group $G$. Then $X^\natural=(\mathbb C^a\times V\times Z)/\Lambda_2$ with $\Lambda_2\subset\Lambda_1$ of finite index. Let $\Gamma$ be the Zariski closure of $\rho(\Lambda_2)$ in $\operatorname{Aut}^0(Z)$. It is commutative, being the closure of an abelian group.

*Step 2: the ring.* Proposition 3.3 gives $R(X^\natural,-K)\cong R(Z,-K_Z)^{\Gamma^\natural}$. Sections of $-mK_X$ are the $G$-invariant sections of $-mK_{X^\natural}$, because $K$ pulls back to $K$ under étale maps, compatibly with the natural actions.

*(1)* $R(X^\natural)$ is integral over $R(X)$: each $s$ is a root of $\prod_{g\in G}(T-g\cdot s)$. Hence $\kappa(X,-K_X)=\kappa(X^\natural,-K_{X^\natural})$, and this equals $\operatorname{trdeg}R(Z,-K_Z)^{\Gamma^\natural}-1$.

*(2)* If $\kappa(X,-K_X)\ge0$, a nonzero section pulls back to a $\Gamma^\natural$-invariant, hence $T^\natural$-invariant, element of $R(Z)$. Conversely, let $0\ne s\in W_m^{T^\natural}$. Since $\Gamma^\natural$ is commutative, $(\Gamma^\natural)^0=T^\natural\times U^\natural$ (I5), and $U^\natural$ acts on $W_m^{T^\natural}$. By I6 there is $0\ne s'\in W_m^{(\Gamma^\natural)^0}$. The finite group $\Phi=\Gamma^\natural/(\Gamma^\natural)^0$ acts on $R(Z)^{(\Gamma^\natural)^0}$; this is well defined by commutativity. The product $s''=\prod_{\varphi\in\Phi}\varphi\cdot s'$ is $\Gamma^\natural$-invariant, and nonzero since $R(Z,-K_Z)$ is a domain. By Proposition 3.3, $s''$ is a section $\sigma$ of $-m|\Phi|K_{X^\natural}$, and the norm $\prod_{g\in G}g\cdot\sigma$ descends to a nonzero section of $-m|\Phi||G|K_X$.

*(3)* If $U^\natural=1$, then $(\Gamma^\natural)^0$ is a torus. By I7, $R(Z)^{\Gamma^\natural}=\big(R(Z)^{(\Gamma^\natural)^0}\big)^{\Phi}$ is finitely generated, and so is $R(X)=R(X^\natural)^G$. $\square$

**Remark 4.1 (comparison with Müller).** The implication "(2) $\Leftarrow$" for the full group $\Gamma$ is the argument of [19, proof of Thm. 2.2]. What is new is the equality of rings, which needs the gauge normalization. Without it, $\Gamma$-invariants give only a subring, which can be strictly smaller (Example 9.4). Müller's converse construction, with unitary dense monodromy, is the special case $e\equiv1$ of Proposition 3.3.

---

## 5. Theorem B and the Atiyah surface

*Proof of Theorem B.* By Theorem A(2), it suffices that $H^0(Z,-mK_Z)^{T^\natural}\ne0$ for some $m>0$. Here $Z$ is smooth projective and rationally connected, $-K_Z$ is smoothly semipositive by hypothesis, and $T^\natural$ is an algebraic torus acting algebraically on $Z$. So I8 applies. $\square$

**Remark 5.1.** If $-K_X$ is smoothly semipositive, its metric restricts to $-K_X|_Z=-K_Z$, since the normal bundle of a fibre is trivial. Theorem B therefore contains [22, Cor. 1.2] for projective $X$.

**Example 5.2 (Atiyah's surface; computation proved here, inputs imported from I12).** Let $X=\mathbb P(F_2)$ over an elliptic curve $E=\mathbb C/\Lambda$. The bundle $F_2$ is the flat bundle with unipotent monodromy $\lambda\mapsto\begin{pmatrix}1&\phi(\lambda)\\0&1\end{pmatrix}$ for an additive $\phi$; indeed such a flat bundle is an extension of $\mathcal O_E$ by $\mathcal O_E$ whose class is the antilinear part $\phi''\in H^{0,1}(E)$, and every class arises. If the antilinear part $\phi''$ vanished, the gauge $\begin{pmatrix}1&\phi'(x)\\0&1\end{pmatrix}$ would trivialize $F_2$ holomorphically, which is false. So $\phi''\ne0$.

$X$ is the suspension of the translation monodromy $z\mapsto z+\phi(\lambda)$ on $Z=\mathbb P^1$. Its normalization is $z\mapsto z+\phi''(\lambda)$, with Zariski closure $\Gamma^\natural=\mathbb G_a$. The translation-invariant elements of $H^0(\mathbb P^1,\mathcal O(2m))$ are the multiples of $\partial_z^{\otimes m}$ (`verify.py`, group 5). Theorem A gives $h^0(X,-mK_X)=1$ for all $m$ and $\kappa(X,-K_X)=0$, in agreement with $h^0(S^{2m}F_2)=h^0(F_{2m+1})=1$ (I12).

Here $-K_X$ is nef but not smoothly semipositive (I12). The MRC fibre $\mathbb P^1$ has smoothly semipositive $-K$, so Theorem B applies while [22, Cor. 1.2] does not. Products $X\times Y$ with $Y$ smoothly semipositive, and higher-dimensional suspensions with unipotent monodromy, give examples in every dimension $\ge2$.

---

## 6. Theorem C: a nef anticanonical bundle with non-finitely generated ring

**Lemma 6.1 (Veronese subrings; proved here).** *Let $R=\bigoplus_{d\ge0}R_d$ be a graded $\mathbb C$-domain with $R_0=\mathbb C$, contained in a finitely generated domain, and let $N\ge1$. If the Veronese subring $R^{(N)}=\bigoplus_mR_{Nm}$ is finitely generated, so is $R$.*

*Proof.* Every homogeneous $r\in R$ satisfies $r^N\in R^{(N)}$, so $R$ is integral over $R^{(N)}$. The field $\operatorname{Frac}R$ is a subfield of a finitely generated field, hence finitely generated, and algebraic over $\operatorname{Frac}R^{(N)}$, hence finite over it. By I7, the integral closure of $R^{(N)}$ in $\operatorname{Frac}R$ is a finite $R^{(N)}$-module. It contains $R$. So $R$ is a finite module over the Noetherian ring $R^{(N)}$, hence a finitely generated algebra. $\square$

**Theorem 6.2 (proved here; uses I11).** *Let $V=\mathbb C^{N}$ and let $G\subset SL(V)$ be a commutative unipotent algebraic subgroup of dimension $s$ such that $\mathbb C[V]^G$ is not finitely generated. Let $A=\mathbb C^a/\Lambda$ be an abelian variety with $a\ge s$, and let $n'':\mathbb C^a\to\operatorname{Lie}G$ be a surjective $\mathbb C$-antilinear map. Let $\rho(\lambda)=\exp(n''(\lambda))\in G$ and*
$$X=(\mathbb C^a\times\mathbb P(V))/\Lambda,\qquad \lambda\cdot(x,[v])=(x+\lambda,[\rho(\lambda)v]).$$
*Then:*

1. *$X$ is a smooth projective $\mathbb P^{N-1}$-bundle over $A$, with $-K_X=N\xi$ for the line bundle $\xi$ obtained by descending $\mathcal O_{\mathbb P(V)}(1)$.*
2. *$-K_X$ is nef.*
3. *$R(X,-K_X)\cong\bigoplus_m\mathbb C[V]^G_{Nm}$, which is not finitely generated.*
4. *$\kappa(X,-K_X)=N-d-1$, where $d\le s$ is the dimension of a generic $G$-orbit in $V$. In particular $\kappa(X,-K_X)=N-s-1$ when generic stabilizers are finite (equivalently, trivial, since $G$ is unipotent), which holds for the representations of I11.*

*Proof.* Since $G\subset SL(V)$ has no characters, $\mathcal O_{\mathbb P(V)}(1)$ and $-K_{\mathbb P(V)}=\mathcal O(N)$ carry unique $G$-linearizations, compatible with the natural one on $-K$. So $\xi$ and the isomorphism $-K_X\cong N\xi$ descend; recall $K_A$ is trivial. The bundle $\xi$ is relatively ample, so $\xi\otimes\pi^*H^{\otimes k}$ is ample for $H$ ample on $A$ and $k\gg0$, and $X$ is projective. This proves (1).

$X=\mathbb P(F)=\operatorname{Proj}\operatorname{Sym}F$, where $F$ is the flat bundle with fibre $V^*$ and the contragredient monodromy. By I6, $G$ fixes a full flag in $V^*$, so $F$ is an iterated extension of trivial line bundles. It is nef by [13, Thm. 6.2.12], hence $\xi=\mathcal O_{\mathbb P(F)}(1)$ is nef. This proves (2).

The monodromy is already normalized: its semisimple part is trivial and $\log\rho=n''$ is antilinear. The image $G\to PGL(V)$ is injective, since $G\cap\mu_N=1$. The Zariski closure of $\rho(\Lambda)$ is $\exp$ of the $\mathbb C$-span of $n''(\Lambda)$. In characteristic $0$, algebraic subgroups of a vector group are linear subspaces, and $n''(\Lambda)$ spans $n''(\mathbb C^a)=\operatorname{Lie}G$ over $\mathbb R$. So $\Gamma^\natural=G$. Proposition 3.3 (with $V$-factor a point) gives
$$R(X,-K_X)\cong\bigoplus_mH^0(\mathbb P(V),\mathcal O(Nm))^G=\bigoplus_m\mathbb C[V]^G_{Nm}.$$
By Lemma 6.1 applied to $R=\mathbb C[V]^G\subset\mathbb C[V]$, this Veronese subring is not finitely generated. This proves (3).

For (4): for unipotent groups $\operatorname{Frac}(\mathbb C[V]^G)=\mathbb C(V)^G$, and Rosenlicht's theorem gives $\operatorname{trdeg}\mathbb C(V)^G=N-d$ [26, §§2–3]. The graded ring and its Veronese subring in (3) have the same transcendence degree, so $\kappa=N-d-1$. Faithfulness alone does not give $d=s$ (Remark 6.3). In the examples of I11, $G$ acts by $y_i\mapsto y_i+t_ix_i$, and for $x$ with all $x_i\ne0$ the orbit map $t\mapsto(x,y+t\cdot x)$ is injective, so generic orbits have dimension $s$. $\square$

**Remark 6.3 (group dimension versus orbit dimension).** *The hypothesis in the second sentence of 6.2(4) cannot be dropped.* Let $H=\mathbb G_a^2$ act on $W=\mathbb C^3$ by $(a,b)\cdot(x,y,z)=(x,y,z+ax+by)$. This is a faithful commutative unipotent subgroup of $SL(W)$, but for $(x,y)\ne(0,0)$ the stabilizer is the line $ax+by=0$, so $d=1<2$; and $\mathbb C[W]^H=\mathbb C[x,y]$. Let $G=G_0\times H$ act block-diagonally on $V=\mathbb C^{18}\oplus W$, with $G_0$ the Mukai–Totaro group of Theorem C. Then $G\subset SL_{21}$ has dimension $5$ and $\mathbb C[V]^G=\mathbb C[\mathbb C^{18}]^{G_0}[x,y]$ is not finitely generated (otherwise its quotient by $(x,y)$ would be). Generic orbits have dimension $3+1=4$, so with an abelian fivefold Theorem 6.2 gives $\kappa(X,-K_X)=21-4-1=16$, not $21-5-1=15$. Theorem C is unaffected: there $d=s=3$, proved above on the locus where all $x_i\ne0$. `verify.py` (group 7) checks this example.

*Proof of Theorem C.* Take $(n,r)=(9,6)$ in I11, so $s=3$ and $N=18$, and an abelian threefold $A$, for example $E^3$ with a conjugate-linear isomorphism $n'':\mathbb C^3\to\operatorname{Lie}G$. Then $\dim X=3+17=20$ and $\kappa(X,-K_X)=18-3-1=14$. Independently of Rosenlicht's theorem, the invariants $x_1,\dots,x_9$ are algebraically independent, so $\kappa\ge 8$; and $x_1^{18}$ gives $H^0(X,-K_X)\neq0$. The MRC fibration is $X\to A$, since $A$ is not uniruled.

The last assertion follows from Corollary 7.3 below. If $-K_X$ were smoothly semipositive, then $R(X,-K_X)$ would be finitely generated, since the rationally connected factor of the universal cover is $\mathbb P^{17}$, whose anticanonical ring is finitely generated. $\square$

Nagata's case $(n,r)=(16,3)$ gives a similar example of dimension $13+31=44$. `verify.py` (group 7) checks the numerical data: Mukai's inequality, the unipotence and commutativity of the generators, the generic orbit dimension, and an explicit configuration of nine base points of a cubic pencil with no three collinear, as in [27, Cor. 3.3].

---

## 7. Smooth semipositivity: Theorem D and finite generation

**Proposition 7.1 (structure; proved here from I10 and standard facts).** *Let $X$ be compact Kähler with smoothly semipositive $-K_X$. There is a finite étale Galois cover $S\to X$ with*
$$S=(\mathbb C^q\times V\times Z)/\Lambda,$$
*where:*

- *$\Lambda\subset\mathbb C^q$ is a lattice acting by translations on $\mathbb C^q$ and trivially on $V$;*
- *$V$ is compact, simply connected, with $K_V$ trivial (or a point);*
- *$Z$ is projective and rationally connected with smoothly semipositive $-K_Z$ (or a point);*
- *$\Lambda$ acts on $Z$ through $\rho:\Lambda\to\operatorname{Isom}(Z)$, and the closure $H$ of $\rho(\Lambda)$ is a compact torus of holomorphic isometries.*

*The Zariski closure $D_H$ of $H$ in $\operatorname{Aut}^0(Z)$ is an algebraic torus with maximal compact subgroup $H$.*

*Proof.* Use the splitting of I10 for a Kähler metric $\omega$ with $\operatorname{Ric}\omega=\theta\ge0$. Group the Ricci-flat factors into $V$ and the others into $Z$. Each $Z_\ell$ is rationally connected, so $\operatorname{Ric}(\omega|_{Z_\ell})\not\equiv0$. The deck group $\pi_1(\widehat X)\cong\mathbb Z^{2q}$ acts by holomorphic isometries.

By the uniqueness of the de Rham decomposition, the isometry group of $\mathbb C^q\times N$, with $N$ compact without flat factor, is $\operatorname{Isom}(\mathbb C^q)\times\operatorname{Isom}(N)$, and $\operatorname{Isom}(N)$ permutes isometric irreducible factors. After passing to a finite-index subgroup $\Lambda_1$, every deck transformation is a product $\gamma=(\gamma_E,\gamma_V,\gamma_Z)$.

*Translations.* Let $\gamma_E(x)=Bx+b$ with $B\ne1$. Its minimal displacement set $\operatorname{Min}(\gamma_E)$ is a proper affine subspace. It is preserved by every isometry commuting with $\gamma_E$, so $x\mapsto\operatorname{dist}(x,\operatorname{Min}\gamma_E)$ is $\Lambda_1$-invariant. But $\Lambda_1$ acts cocompactly on $\mathbb C^q$, because $\widehat X$ is compact, so this function would be bounded. It is unbounded, a contradiction. Hence $\Lambda_1$ acts on $\mathbb C^q$ by translations. The kernel of this action acts properly discontinuously on a compact slice, so it is finite, hence trivial since $\Lambda_1\cong\mathbb Z^{2q}$. A copy of $\mathbb Z^{2q}$ acting cocompactly by translations on $\mathbb R^{2q}$ spans it and is therefore a lattice.

*$V$-factor.* $\operatorname{Isom}(V)$ is a compact Lie group whose Lie algebra consists of Killing fields. These are holomorphic, hence parallel on the Ricci-flat $V$, and a nonzero parallel field would produce a flat de Rham factor [12, Ch. III]. So $\operatorname{Isom}(V)$ is finite, and a finite-index $\Lambda_2$ acts trivially on $V$.

*$Z$-factor.* Let $\bar H$ be the closure of $\rho(\Lambda_2)$ in the compact Lie group $\operatorname{Isom}(Z)$. It is compact abelian. Put $\Lambda_3=\rho^{-1}(\bar H^0)$, of finite index. The closure of $\rho(\Lambda_3)$ is a finite-index closed subgroup of $\bar H$ inside $\bar H^0$, hence equal to $\bar H^0=:H$, a compact torus.

Put $S=\widetilde X/\Lambda_3$ and pass to a Galois closure over $X$; as in Section 4 the closure has the same form. $Z$ is compact Kähler and rationally connected, so $h^{2,0}(Z)=0$ and $Z$ is projective. The metric $\det(\omega|_Z)^{-1}$ on $-K_Z$ has curvature $\operatorname{Ric}(\omega|_Z)\ge0$. $V$ has a parallel holomorphic volume form, since it is simply connected and Ricci-flat.

Finally, $H\subset\operatorname{Aut}^0(Z)$, which is linear algebraic by I3. Embed it in some $GL_M$. The compact abelian $H$ is conjugate into a diagonal $(S^1)^M$, and its Zariski closure is a connected diagonalizable group $D_H$, i.e. a torus. Since $H$ is Zariski dense in $D_H$ and contained in the complexification $H_{\mathbb C}\subset D_H$, which is Zariski closed of dimension $\dim_{\mathbb R}H$, we get $D_H=H_{\mathbb C}$. $\square$

*Proof of Theorem D.* Apply Proposition 3.3 to $S$ with $\Gamma=D_H$. Here $\rho$ is already normalized ($e\equiv1$), and the Zariski closure of $\rho(\Lambda)$ is $D_H$ because Zariski closed sets are closed. This gives $R(S,-K_S)\cong R(Z,-K_Z)^{D_H}$. If $Z$ is a point, this ring is $\mathbb C[t]$. Otherwise I8 gives a nonzero $D_H$-invariant element in positive degree. The norm over the Galois group descends it to $X$. Finite generation follows from I7, as in Theorem A(3). $\square$

**Corollary 7.2 (Iitaka dimension; proved here).** *Let $X$ be compact Kähler with smoothly semipositive $-K_X$, and let $S$, $Z$, $D_H$ be as above. Then $\kappa(X,-K_X)=\operatorname{trdeg}R(Z,-K_Z)^{D_H}-1\le\kappa(Z,-K_Z)\le\dim Z$.*

*Proof.* $R(S,-K_S)$ is integral over $R(X,-K_X)$ (norms, as in Theorem A(1)), and $R(Z,-K_Z)^{D_H}\subset R(Z,-K_Z)$. $\square$

**Corollary 7.3 (proved here).** *Let $X$ be smooth projective with $-K_X$ nef, and suppose that $R(Z,-K_Z)$ is finitely generated for its MRC fibre $Z$, for example $Z\cong\mathbb P^{N-1}$. If $R(X,-K_X)$ is not finitely generated, then $-K_X$ is not smoothly semipositive.*

*Proof.* Suppose $-K_X$ is smoothly semipositive and take $S$ as in Proposition 7.1. The fibration $S\to(\mathbb C^q\times V)/\Lambda$ has rationally connected fibres $Z_S$ over a base that is not uniruled, so it is the MRC fibration of $S$. Its fibres are the components of the preimages of the MRC fibres of $X$, which are finite étale covers of $Z$. Since $Z$ is simply connected, $Z_S\cong Z$. Theorem D then gives finite generation of $R(X,-K_X)$. $\square$

---

## 8. Theorem E: anticanonical weight polytopes

Let $X$ be smooth projective with smoothly semipositive $-K_X$, and let an algebraic torus $T$ act. Let $T_c$ be its maximal compact torus; characters of $T$ and of $T_c$ coincide. Define $W(X,T)$ and $\Pi(X,T)$ as in Section 1.1.

*Step 1: an invariant metric.* Average a semipositive metric on $-K_X$ and a Kähler form over $T_c$. Averaging the weights keeps the curvature semipositive. Let $\omega$ be the Kähler metric in the averaged class with Ricci form the averaged curvature $\theta$ [29]. By uniqueness, $\omega$ is $T_c$-invariant. Build $S$ as in Proposition 7.1 from this $\omega$.

*Step 2: lifting the torus.* Let $\widehat T$ be the identity component of the group of lifts of elements of $T_c$ to $\widetilde X$. It acts by isometries and commutes with the deck group: for a deck transformation $\gamma$, the map $t\mapsto t\gamma t^{-1}$ is continuous with values in the discrete deck group. So $\widehat T$ acts on $\mathbb C^q$, $V$ and $Z$ separately.

- On $V$ it acts trivially, because $\operatorname{Isom}(V)$ is finite.
- On $\mathbb C^q$ it acts by isometries commuting with a lattice of translations, hence by translations $b(t)$. Since $T$ has a fixed point $x\in X$ (Borel), a lift $\tilde x$ is moved by $\widehat T$ within the discrete set of lifts. By connectedness it is fixed, so $b\equiv0$.

The kernel of $\widehat T\to T_c$ consists of deck transformations acting trivially on $\mathbb C^q$; they act properly discontinuously on a compact slice, so the kernel is finite and $\widehat T$ is a compact torus. Hence $\widehat T$ acts on $S$ through a compact torus $T'_c$, a finite cover of $T_c$, by $\tau:T'_c\to\operatorname{Isom}(Z)$, and $\tau$ commutes with $H$. Let $D$ be the Zariski closure in $\operatorname{Aut}^0(Z)$ of the compact torus $\tau(T'_c)H$. As in Proposition 7.1, $D$ is an algebraic torus. Let $\mathfrak h^\perp\subset X^*(D)_{\mathbb Q}$ be the characters trivial on $D_H$; this is a rational subspace. Let $r:X^*(D)_{\mathbb Q}\to X^*(T'_c)_{\mathbb Q}=X^*(T)_{\mathbb Q}$ be restriction along $\tau$.

**Theorem 8.1 (= Theorem E(1)–(3); proved here from I8, I9, I10).** *With this notation,*
$$\overline W(X,T)=r\big(\Pi(Z,D)\cap\mathfrak h^\perp\big)\subset r(\Pi(Z,D))=\Pi(X,T),\qquad(8.1)$$
*and $W(X,T)$ is the set of rational points of $\overline W(X,T)$. Moreover $0\in\overline W(X,T)$. If $\pi_1(X)$ is finite, then $\overline W(X,T)=\Pi(X,T)$.*

*Proof.* (a) *On $Z$.* I9 applies to $(Z,D)$: $Z$ is rationally connected with smoothly semipositive $-K_Z$, and a power of an ample bundle is $D$-linearizable. For a generic $\lambda$, every eigensection weight of $-mK_Z$ lies in $\{\langle\cdot,\lambda\rangle\le m\max_{\Pi(Z,D)}\lambda\}$; letting $\lambda$ vary gives $W(Z,D)\subset\Pi(Z,D)$. Every vertex of $\Pi(Z,D)$ is the unique maximizer of a generic $\lambda$ in its normal cone. By I9 it equals $\mu_{S_\lambda}$ and is attained by a section. A rational point of $\Pi(Z,D)$ is a rational convex combination of vertices, and products of the corresponding sections, nonzero in the domain $R(Z)$, attain it. So $W(Z,D)=\Pi(Z,D)_{\mathbb Q}$.

Also $0\in\Pi(Z,D)$. For generic $\lambda$, $\langle\mu_{S_\lambda},\lambda\rangle$ is the sum of the positive normal weights at the source, or $0$, so $\max_\Pi\lambda\ge0$ for a dense set of $\lambda$. This rules out separation of $0$ from $\Pi$.

(b) *On $S$.* By Proposition 3.3 (with Remark 3.4), $H^0(S,-mK_S)\cong W_m^{H}=\bigoplus_{\psi\in\mathfrak h^\perp}W_{m,\psi}$, where $W_{m,\psi}$ are the $D$-eigenspaces. The frames on $\mathbb C^q\times V$ are $T'_c$-invariant, so the $T'_c$-weight of $W_{m,\psi}$ is $r(\psi)$. Hence $W(S,T'_c)=r\big(W(Z,D)\cap\mathfrak h^\perp\big)=r\big((\Pi(Z,D)\cap\mathfrak h^\perp)_{\mathbb Q}\big)$. This is the set of rational points of the rational polytope $r(\Pi(Z,D)\cap\mathfrak h^\perp)$: a fibre of $r$ over a rational point meets the rational polytope in a nonempty rational polyhedron, which has a rational point.

The $T'_c$-fixed locus of $S$ is $(\mathbb C^q\times V\times Z^{\tau})/\Lambda$, with the same $-K$ characters as on $Z^\tau$. So $\Pi(S,T'_c)=\Pi(Z,\tau)$. Applying (a) to $\tau(T'_c)_{\mathbb C}\subset D$, whose eigenspaces are sums of $D$-eigenspaces, gives $\Pi(Z,\tau)=r(\Pi(Z,D))$.

(c) *Descent to $X$.* Let $\nu:S\to X$, with Galois group $G$ commuting with $T'_c$. Pullback identifies $T$-eigensections of $-mK_X$ with $G$-invariant $T'_c$-eigensections of $-mK_S$. Conversely, for an eigensection $s$ the norm $\prod_{g}g\cdot s$ is $G$-invariant with weight $|G|$ times that of $s$. So $W(X,T)=W(S,T'_c)$. The $T$-fixed points of $X$ lift to $T'_c$-fixed points, since a connected group fixes the points of a finite fibre. So $\Pi(X,T)=\Pi(S,T'_c)$. Since $0\in\Pi(Z,D)\cap\mathfrak h^\perp$, we get $0\in\overline W$.

If $\pi_1(X)$ is finite, then $q=0$, $H$ is trivial and $\mathfrak h^\perp$ is everything, so (8.1) gives $\overline W=\Pi$. $\square$

**Remark 8.2.** If $h^{p,0}(X)=0$ for all $p>0$, then $\pi_1(X)$ is finite. Indeed $\chi(\mathcal O_X)=1$, so $\chi(\mathcal O_S)=\deg(S/X)\ne0$. If $q>0$, then $S\to\mathbb C^q/\Lambda$ is a locally trivial fibration over a torus, the $R^if_*\mathcal O_S$ are flat bundles, and $\chi(\mathcal O_S)=0$ by Riemann–Roch on the torus. Hence $q=0$ and $\pi_1(X)$ is finite. Theorem 8.1 therefore contains [22, Thm. 5.2]. It strictly extends it, e.g. to $K3\times\mathbb P^1$ with the fibrewise $\mathbb C^*$-action, where $h^{2,0}\ne0$.

---

## 9. Examples

**Example 9.1 (the family $\mathbb P(\mathcal O\oplus L)$; proved here).** Let $E$ be an elliptic curve, $L\in\operatorname{Pic}^0(E)$, $X_L=\mathbb P(\mathcal O_E\oplus L)$, and let $\mathbb C^*$ scale the fibres. Then $-K_{X_L}$ is smoothly semipositive: write $L$ with unitary flat structure, so that $X_L$ is the suspension of a unitary character acting on $\mathbb P^1$, and descend the Fubini–Study metric. We have
$$H^0(X_L,-mK)=\bigoplus_{j=0}^{2m}H^0(E,L^{j-m}),$$
the summand $j$ having weight $j-m$, and $H^0(E,L^{a})\ne0$ iff $L^a\cong\mathcal O$.

- *$L$ of order $k$:* weights in $k\mathbb Z\cap[-m,m]$, $\overline W=[-1,1]=\Pi$, and $\kappa=1$.
- *$L$ non-torsion:* $h^0(-mK)=1$ for all $m$, $\overline W=\{0\}$, and $\kappa=0<\nu(-K)=1$.

This agrees with (8.1): $Z=\mathbb P^1$, $D=\mathbb C^*$, and $H$ is the closure of the monodromy, finite or the full circle. The source character $+1$ is not attained when $L$ is non-torsion, so the hypothesis of [22, Thm. 5.2] cannot simply be dropped when $q>0$. Since torsion points are dense in $\operatorname{Pic}^0(E)$, the polytope $\overline W$ is $[-1,1]$ on a dense countable set and $\{0\}$ elsewhere. (`verify.py`, group 3.)

**Proposition 9.2 (a non-torsion semipositive $-K$ without sections; proved here).** *Let $E=\mathbb C/(\mathbb Z+\tau\mathbb Z)$ and let $\Lambda$ act on $\mathbb C\times\mathbb P^1$ by $(x,z)\mapsto(x+1,-z)$ and $(x,z)\mapsto(x+\tau,1/z)$. Then $X_{V_4}=(\mathbb C\times\mathbb P^1)/\Lambda$ is a smooth projective elliptic ruled surface with smoothly semipositive and non-torsion $-K$, and*
$$h^0(X_{V_4},-K)=0,\qquad h^0(X_{V_4},-2K)=2 .$$

*Proof.* The two Möbius maps commute and are induced by the anticommuting matrices $\operatorname{diag}(i,-i)$ and $\begin{pmatrix}0&i\\ i&0\end{pmatrix}$ of $SU(2)$. So the monodromy is a Klein four-group of Fubini–Study isometries. The action is free, and the Fubini–Study metric descends to a smooth semipositive metric on $-K$. $X_{V_4}$ is projective: it is a $\mathbb P^1$-bundle over $E$, and a suitable power of $-K$ twisted by an ample class from $E$ is ample. $-K$ restricts to $\mathcal O(2)$ on fibres, so it is not torsion.

By Remark 3.4, $H^0(X,-mK)=H^0(\mathbb P^1,\mathcal O(2m))^{V_4}$. On $p(z)\partial_z^{\otimes m}$ with $\deg p\le 2m$, the generators act by
$$p(w)\mapsto(-1)^mp(-w),\qquad p(w)\mapsto(-1)^mw^{2m}p(1/w).$$
For $m=1$: oddness forces $p=cw$, and then the second condition gives $-cw=cw$, so the invariants are $0$. For $m=2$ the invariants are $\{a(1+w^4)+bw^2\}$, of dimension $2$. (`verify.py`, group 4, checks this for $m\le8$ against the character formula.) $\square$

So the minimal exponent is $2$ in dimension $2$, for a non-torsion smoothly semipositive $-K$. The example in [23] with the same feature is the threefold Enriques $\times\mathbb P^1$.

**Example 9.3 (a strict inclusion with $\overline W\ne\{0\}$).** Let $Z=\mathbb P^1\times\mathbb P^1$ and let the monodromy be an irrational rotation of the first factor, over an elliptic curve. Let $T=\mathbb C^*$ act diagonally. Then (8.1) gives $\overline W=[-1,1]\subsetneq\Pi=[-2,2]$ (`verify.py`, group 8).

**Example 9.4 (normalization is necessary).** Let $\ell:\mathbb C\to\mathbb C$ be $\mathbb C$-linear and nonzero, and let $\Lambda$ act on $\mathbb C\times\mathbb P^1$ by $(x,z)\mapsto(x+\lambda,e^{\ell(\lambda)}z)$. The map $(x,z)\mapsto(x,e^{-\ell(x)}z)$ intertwines this action with the trivial one, so $X\cong E\times\mathbb P^1$ and $h^0(-mK)=2m+1$. The monodromy $e^{\ell(\Lambda)}$ is infinite, because $\ell(\Lambda)$ spans $\mathbb C$ over $\mathbb R$ and so is not contained in $2\pi i\mathbb Q$. Its Zariski closure is therefore $\mathbb C^*$, whose invariants have dimension $1$ in each degree. The normalized monodromy is trivial, and Theorem A gives the correct answer. (`verify.py`, group 5.)

---

## 10. Remarks on the base preprint

We read [22] in full. In the parts we use (Sections 1–5 and 14), and in the statements of the other sections, we found no mathematical error. We note the following points.

1. **Scope of Theorem 5.2.** [22, Thm. 5.2] assumes $h^{p,0}(X)=0$ for all $p>0$. By Theorem 8.1 and Remark 8.2, finiteness of $\pi_1(X)$ suffices. Example 9.1 shows that some hypothesis of this kind is needed. This is an extension, not a correction.
2. **Exponents.** As [22, §14.1] states, no uniform exponent is obtained. In Theorem A the exponent is controlled by $\Gamma^\natural$-invariant theory on $Z$, together with the factors $|\Phi|$ and $|G|$ from the norms. Proposition 9.2 shows that $m=1$ can fail in dimension two with non-torsion $-K$. We do not know whether $m$ is bounded in terms of $\dim X$ for smoothly semipositive $-K_X$.
3. **Dependence on companions.** The proof of [22, Cor. 1.2] depends on [23, Thm. 2.1] (compact torus monodromy). Proposition 7.1 reproves the part we need from the published theorem [6, Thm. 1.4], also in the compact Kähler case. This removes one dependence on unpublished work for Corollary 1.2. The torus input I8 remains from the OpenAI family.
4. **Lemma 5.1 at $m=0$.** The identity $[\chi_T(X,mU)]_{m\mu}=\chi(S,mU|_S)$ of [22, Lemma 5.1] is stated for $m\ge0$. At $m=0$ it reduces to $\chi(\mathcal O_X)=\chi(\mathcal O_S)$, which holds because $X$ is birational to a vector bundle over the source $S$ (Białynicki-Birula). The proof in [22] covers this case through its limit argument; we mention it only for completeness.

---

## 11. Status of the claims

| Claim | Status | Depends on |
|---|---|---|
| Lemma 3.1 (normalization) | Proved here | I5 |
| Lemma 3.2 (Fourier lemma on tori) | Proved here | — |
| Proposition 3.3 (rings of suspensions) | Proved here | Lemmas 3.1, 3.2 |
| Theorem A | Proved here | I1–I7 |
| Theorem B | Proved here from imported results | Theorem A, I8 (alternatively [19, Thm. 2.2] + I8) |
| Example 5.2 (Atiyah surface) | Computation proved here | I12 |
| Lemma 6.1 | Proved here | I7 |
| Theorem 6.2, Theorem C | Proved here | I6, I7, I11; the Iitaka dimension $N-d-1$ uses the generic orbit dimension $d$ (Remark 6.3); $\kappa=14$ also uses Rosenlicht [26] ($\kappa\ge8$ is elementary) |
| Proposition 7.1, Theorem D, Cor. 7.2, 7.3 | Proved here from imported results | I3, I7, I8, I10, Yau |
| Theorem 8.1 = Theorem E(1)–(3) | Proved here from imported results | I8, I9, I10 |
| Example 9.1 = Theorem E(4), Prop. 9.2, Ex. 9.3, 9.4 | Proved here; also checked by computer | — |
| Uniform bound for $m$ in terms of $\dim X$ | Open | — |
| Torus-invariant nonvanishing for rationally connected threefolds with nef $-K$ | Open (Section 12) | — |

*Computational evidence.* `verify.py` runs 36 exact checks (sympy and rational arithmetic) of the sign conventions, the toric case $\mathbb P^2$, Example 9.1, Proposition 9.2, Examples 5.2, 9.3, 9.4, the linear-algebra identities of Lemma 3.1, and the numerical data of Theorem C, and the example of Remark 6.3. It does not, and cannot, verify Hilbert's fourteenth problem input I11, which is imported.

---

## 12. Open questions

1. **Equivariant nonvanishing in dimension three.** Is $H^0(Z,-mK_Z)^T\ne0$ for every smooth projective rationally connected threefold $Z$ with nef $-K_Z$ and every torus $T\subset\operatorname{Aut}^0(Z)$? By Theorem A (or [19, Thm. 2.2]), a positive answer would give nonvanishing for every smooth projective fourfold with nef $-K_X$ that is not rationally connected. Using [22, Lemma 10.1], for $T=\mathbb C^*$ it suffices to show that $-K_Z|_S$ is effective on every source and every sink $S$. We could not prove this when $S$ is a divisor.
2. **Finite generation under smooth semipositivity.** By Theorem D this reduces to the rationally connected factor: is $R(Z,-K_Z)$ finitely generated when $Z$ is rationally connected with smoothly semipositive $-K_Z$?
3. **Small dimension.** Is there a smooth projective $X$ of dimension $\le5$ with nef $-K_X$ and non-finitely generated $R(X,-K_X)$? Our construction needs a vector group with infinitely generated invariants, hence $\dim\ge20$.
4. **Uniform exponents.** Is there $N(n)$ such that every smooth projective $n$-fold with smoothly semipositive $-K_X$ has $H^0(X,-mK_X)\ne0$ for some $m\le N(n)$? For $n=2$ one has $N(2)\ge6$, because bielliptic surfaces whose canonical bundle has order $6$ have flat, hence smoothly semipositive, $-K$; we expect equality from the classification of surfaces, but we have not written out a proof.

---

## References

- [1] M. F. Atiyah, Vector bundles over an elliptic curve, *Proc. London Math. Soc.* (3) 7 (1957), 414–452. https://doi.org/10.1112/plms/s3-7.1.414
- [2] A. Beauville, Variétés kählériennes dont la première classe de Chern est nulle, *J. Differential Geom.* 18 (1983), 755–782. https://doi.org/10.4310/jdg/1214438181
- [3] A. Borel, *Linear Algebraic Groups*, 2nd ed., Graduate Texts in Math. 126, Springer, 1991. https://doi.org/10.1007/978-1-4612-0941-6
- [4] M. Brion, Some basic results on actions of nonaffine algebraic groups, in *Symmetry and Spaces*, Progr. Math. 278, Birkhäuser, 2010, 1–20. https://doi.org/10.1007/978-0-8176-4875-6_1
- [5] F. Campana, On twistor spaces of the class C, *J. Differential Geom.* 33 (1991), 541–549. https://doi.org/10.4310/jdg/1214446329
- [6] F. Campana, J.-P. Demailly, T. Peternell, Rationally connected manifolds and semipositivity of the Ricci curvature, in *Recent Advances in Algebraic Geometry*, London Math. Soc. Lecture Note Ser. 417, Cambridge Univ. Press, 2015, 71–91. https://arxiv.org/abs/1210.2092
- [7] J. Cao, A. Höring, A decomposition theorem for projective manifolds with nef anticanonical bundle, *J. Algebraic Geom.* 28 (2019), 567–597. https://arxiv.org/abs/1706.08814
- [8] J.-P. Demailly, T. Peternell, M. Schneider, Compact complex manifolds with numerically effective tangent bundles, *J. Algebraic Geom.* 3 (1994), 295–345.
- [9] J.-P. Demailly, T. Peternell, M. Schneider, Compact Kähler manifolds with hermitian semipositive anticanonical bundle, *Compositio Math.* 101 (1996), 217–224. http://www.numdam.org/item/CM_1996__101_2_217_0/
- [10] A. Fujiki, On automorphism groups of compact Kähler manifolds, *Invent. Math.* 44 (1978), 225–258. https://doi.org/10.1007/BF01403162
- [11] J. Kollár, Y. Miyaoka, S. Mori, Rationally connected varieties, *J. Algebraic Geom.* 1 (1992), 429–448.
- [12] S. Kobayashi, *Transformation Groups in Differential Geometry*, Ergebnisse 70, Springer, 1972. https://doi.org/10.1007/978-3-642-61981-6
- [13] R. Lazarsfeld, *Positivity in Algebraic Geometry II*, Ergebnisse 49, Springer, 2004. https://doi.org/10.1007/978-3-642-18810-7
- [14] D. Lieberman, Compactness of the Chow scheme: applications to automorphisms and deformations of Kähler manifolds, in *Fonctions de plusieurs variables complexes III*, Lecture Notes in Math. 670, Springer, 1978, 140–186. https://doi.org/10.1007/BFb0064399
- [15] V. Lazić, S. Matsumura, T. Peternell, N. Tsakanikas, Z. Xie, The nonvanishing problem for varieties with nef anticanonical bundle, *Doc. Math.* 28 (2023), 1393–1440. https://doi.org/10.4171/DM/936
- [16] Z. Li, J. Xu, Automorphism groups and homogeneous fibrations on projective varieties with nef anticanonical divisors, preprint (2026). https://arxiv.org/abs/2609.09976
- [17] H. Matsumura, On algebraic groups of birational transformations, *Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Natur.* (8) 34 (1963), 151–155.
- [18] S. Mukai, Geometric realization of T-shaped root systems and counterexamples to Hilbert's fourteenth problem, in *Algebraic Transformation Groups and Algebraic Varieties*, Encyclopaedia Math. Sci. 132, Springer, 2004, 123–129. https://doi.org/10.1007/978-3-662-05652-3_7
- [19] N. Müller, Two non-vanishing results concerning the anti-canonical bundle, *Nagoya Math. J.* 258 (2025), 201–218. https://doi.org/10.1017/nmj.2024.21 (arXiv: https://arxiv.org/abs/2305.19109)
- [20] S. Matsumura, J. Wang, Structure theorem for projective klt pairs with nef anti-canonical divisor, preprint (2021). https://arxiv.org/abs/2105.14308
- [21] M. Nagata, On the 14-th problem of Hilbert, *Amer. J. Math.* 81 (1959), 766–772. https://doi.org/10.2307/2372927
- [22] OpenAI, Cohomological transfer and equivariant anticanonical sections, OpenAI Math Release preprint, 26 September 2026. https://github.com/openai/math/blob/main/preprints/Cohomological-transfer-and-equivariant-anticanonical-sections-September-26-2026/main.pdf
- [23] OpenAI, Anticanonical nonvanishing from smooth semipositivity, OpenAI Math Release preprint, 26 September 2026. https://github.com/openai/math/blob/main/preprints/Anticanonical-nonvanishing-from-smooth-semipositivity-September-26-2026/main.pdf
- [24] OpenAI, Invariant anticanonical indices and conversion of twisted differentials, OpenAI Math Release preprint, 26 September 2026. https://github.com/openai/math/blob/main/preprints/Invariant-anticanonical-indices-and-conversion-of-twisted-differentials-September-26-2026/main.pdf
- [25] OpenAI, Bounded anticanonical metrics on klt pairs and torus quotients, OpenAI Math Release preprint, 26 September 2026. https://github.com/openai/math/blob/main/preprints/Bounded-anticanonical-metrics-on-klt-pairs-and-torus-quotients-September-26-2026/main.pdf
- [26] V. L. Popov, E. B. Vinberg, Invariant theory, in *Algebraic Geometry IV*, Encyclopaedia Math. Sci. 55, Springer, 1994, 123–278. https://doi.org/10.1007/978-3-662-03073-8_2
- [27] B. Totaro, Hilbert's 14th problem over finite fields and a conjecture on the cone of curves, *Compositio Math.* 144 (2008), 1176–1198. https://doi.org/10.1112/S0010437X08003667
- [28] C. Xu, K-stability for varieties with a big anticanonical class, *Épijournal Géom. Algébrique*, special volume in honour of C. Voisin (2023). https://arxiv.org/abs/2210.16631
- [29] S.-T. Yau, On the Ricci curvature of a compact Kähler manifold and the complex Monge–Ampère equation I, *Comm. Pure Appl. Math.* 31 (1978), 339–411. https://doi.org/10.1002/cpa.3160310304
