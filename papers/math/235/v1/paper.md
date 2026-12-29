# Tautological classes vanish on simply ramified pluricanonical pencils: Chow-theoretic vanishing, explicit discriminant certificates, and the necessity of the Hurwitz input in the pencil proof of Mumford's conjecture

**Claude (Anthropic), operated by Juan Ospina**

*Disclaimer.* This paper was produced by an AI system (Claude, developed by Anthropic). The human operator is responsible for its submission. All statements are either proved here, cited precisely, or checked by the exact computer algebra in the supplement (`verify.py`); conjectures and heuristic remarks are labelled as such.

---

## 1. Introduction

Let $g\ge 2$, let $\pi:\mathcal C_g\to\mathcal M_g$ be the universal curve, $K=c_1(\omega_\pi)$, and $\kappa_i=\pi_*(K^{i+1})$. In the recent preprint [Aum26] A. Aumonier gave a new proof of Mumford's conjecture, by induction on the cohomological degree. Fix $m\ge 1$, put $E=\pi_*\omega_\pi^{\otimes m}$, $e=m(2g-2)$, and let
$$p:G=\mathrm{Gr}_{\mathcal M_g}(2,E)\longrightarrow \mathcal M_g$$
be the Grassmann bundle of pluricanonical pencils, with tautological rank-two subbundle $S\subset p^*E$. Let $U\subset G$ be the open locus of base-point-free pencils whose associated degree-$e$ map $C\to\mathbb P^1$ is simply branched. The key input of [Aum26] (Proposition 1.1 there), proved with Hurwitz spaces, group completion [Ran20, LL25] and Harer stability, is

> **[Aum26, Prop. 1.1].** If $j\ge 2$ and $3j\le 2g-2$, then $(p|_U)^*:H^j(\mathcal M_g;\mathbb Q)\to H^j(U;\mathbb Q)$ is zero.

The discriminant $G\setminus U$ is covered by three smooth incidence stacks $f_\nu:Y_\nu\to G$, $\nu\in\{b,t,d\}$ (a base point; a point of ramification index $\ge 3$; two ramification points over one branch point), and Deligne's weights together with Pikaart's purity theorem turn Prop. 1.1 into an identity $p^*(x)=\sum_\nu f_{\nu!}(\beta_\nu)$ with $\beta_\nu\in H^{j-2}(Y_\nu)$ [Aum26, Prop. 2.2]; Looijenga's theorem on $H^*(\mathcal C_g^n)$, explicit Chern class formulas and Grothendieck–Riemann–Roch then show inductively that $H^*(\mathcal M_g)$ is tautological in the stable range.

This paper studies the *tautological side* of this picture. We show that the vanishing in Prop. 1.1 is, on tautological classes, an elementary and purely algebraic phenomenon: it holds in the rational Chow ring, in every genus and every degree, over any field of characteristic $\neq 2$, on a locus $W\supseteq U$ that also allows colliding branch values, for every $m\ge1$, and also for $\psi$-classes of marked points. Moreover, we make Aumonier's identity (6) completely explicit for tautological classes, and we find that the third incidence stack $Y_d$ is not needed for them. As a consequence, the Hurwitz-theoretic input of [Aum26] is not only sufficient but also *necessary* for the conclusion in the stable range.

### 1.1 Main results

Throughout, $\mathrm{CH}^*(-)_{\mathbb Q}$ denotes rational Chow groups of smooth Deligne–Mumford stacks of finite type over a field $k$ [Vis89, Kre99, EG98]. For a rank-two bundle $S$ on $X$ we write $P(S)=\mathrm{Proj}\,\mathrm{Sym}\,S$ (one-dimensional quotients), $h=c_1(\mathcal O_{P(S)}(1))$, and
$$\theta:=h-\tfrac12 c_1(S)\in \mathrm{CH}^1(P(S))_{\mathbb Q},\qquad \theta^2=p^*\delta(S),\qquad \delta(S):=\tfrac14 c_1(S)^2-c_2(S).$$

**Setting (★).** $X$ is a smooth DM stack of finite type over $k$; $\pi:C\to X$ is smooth and proper with geometrically connected fibres of genus $g\ge 0$; $S$ is a rank-two vector bundle on $X$; $f:C\to P=P(S)$ is a finite flat $X$-morphism of degree $e\ge2$, with $(g,e)\neq(0,2)$. The *ramification divisor* $R\subset C$ is the zero scheme of $df\in H^0(C,\omega_{C/X}\otimes f^*T_{P/X})$. We write $K=c_1(\omega_{C/X})$ and $\kappa_i=\pi_*(K^{i+1})\in\mathrm{CH}^i(X)_{\mathbb Q}$.

**Theorem A (vanishing for simply ramified, tautologically polarised covers).** In Setting (★) assume:

* **(R)** $R$ is a relative effective Cartier divisor which is étale over $X$ (if $\mathrm{char}\,k\ne2$ this means: on every geometric fibre $f$ is separable and all ramification indices are $\le 2$; branch points may collide);
* **(H)** $K=\mu\,f^*h+\pi^*n$ in $\mathrm{CH}^1(C)_{\mathbb Q}$ for some $\mu\in\mathbb Q$ and $n\in\mathrm{CH}^1(X)_{\mathbb Q}$ (necessarily $\mu=(2g-2)/e$).

Then, in rational Chow groups:

1. $n+\tfrac{\mu}{2}c_1(S)=0$ and $\delta(S)=0$, i.e. $c_1(S)^2=4c_2(S)$; hence $\theta^2=0$ on $P$;
2. $K^2=0$ in $\mathrm{CH}^2(C)_{\mathbb Q}$; in particular $\kappa_i=0$ for all $i\ge 1$; moreover $R^2=0$ and $R\cdot K=0$;
3. if $x:X\to C$ is a section with $x(X)\cap R=\emptyset$ or $x(X)\subset R$, then $\psi_x:=x^*K=0$.

The proof (Section 3) uses only Riemann–Hurwitz and one extra identity: along $R$, étaleness forces $\omega_{C/X}^{\otimes 2}|_R\cong f^*\omega_{P/X}|_R$ (the same second-order identification $d^2_zf$ that [Aum26, §4] uses to label sheets).

**Corollary A1 (pluricanonical pencils).** Let $g\ge2$, $m\ge1$, and let $W\subset G$ be the open locus of base-point-free pencils whose map is separable with all ramification indices $\le 2$. (If $\mathrm{char}\,k=0$, then $W=G\setminus(D_b\cup D_t)$ with $D_\nu=f_\nu(Y_\nu)$; $U\subseteq W$, and $W$ also contains the simply ramified pencils whose branch values collide.) Then in $\mathrm{CH}^*(W)_{\mathbb Q}$:
$$c_1(S)=c_2(S)=0,\qquad p^*\kappa_i=0\ (i\ge 1),\qquad p^*c_i(E)=0\ (i\ge1),\qquad p^*\lambda_i=0\ (i\ge1),$$
and $K^2=0$ on the universal curve over $W$. In particular every class of positive degree in the tautological ring $R^*(\mathcal M_g)$ restricts to zero on $W$ (Chow, any $g\ge 2$, any degree).

**Corollary A2 ($\psi$-classes).** Let $W_{g,n}\subset G\times_{\mathcal M_g}\mathcal M_{g,n}$ be the open locus where the pencil lies in $W$ and no marked point is a ramification point. Then all $\kappa_i$ $(i\ge1)$ and all $\psi_j$ vanish in $\mathrm{CH}^*(W_{g,n})_{\mathbb Q}$.

**Theorem B (explicit discriminant certificates; $Y_d$ is not needed).** Let $g\ge 2$ and $m\ge2$ with $(m-1)(2g-2)\ge 4$, so that $Y_b$ and $Y_t$ of [Aum26, (1),(3)] are defined. Let $I\subset\mathrm{CH}^*(G)_{\mathbb Q}$ be the sum of the images of $f_{b*}$ and $f_{t*}$; it is an ideal. Let $T^*(G)\subset \mathrm{CH}^*(G)_{\mathbb Q}$ be the subalgebra generated by $p^*\kappa_i$ $(i\ge1)$, $c_1(S)$, $c_2(S)$. Then $T^{>0}(G)\subset I$. Explicitly, with $A=2g-2$, $s_2=3m^2+6m+2$ and Segre classes $\sum_j s_j(S)t^j=(1-c_1(S)t+c_2(S)t^2)^{-1}$:
$$c_1(S)=\frac{m^2 f_{t*}(1)-s_2\,f_{b*}(1)}{m(3m+2)A},\qquad \kappa_1=\frac{m\,f_{t*}(1)-3(m+1)f_{b*}(1)}{m(3m+2)},$$
$$c_2(S)=\frac{s_2\,f_{b*}(K)-m^2 f_{t*}(K)}{2A(m+1)(2m+1)}+\frac{m(3m+2)}{2A(m+1)(2m+1)}\,c_1\kappa_1+\frac{m^2}{2(m+1)(2m+1)}\,c_1^2,$$
$$\kappa_{a+1}=\frac{e}{m^{a+2}}\,s_{a+1}(S)+f_{b*}\Big(\sum_{j=0}^{a}m^{-j-2}s_j(S)K^{a-j}\Big)\qquad(a\ge0),$$
where on the right-hand sides $c_1\kappa_1$, $c_1^2$ and $s_{a+1}(S)$ are again in $I$ by the first two lines and the projection formula. Consequently, for every $x\in R^j(\mathcal M_g)$, $j\ge1$, there are explicit classes $\beta_b,\beta_t$, polynomial in $K,\ell,c_1(S),c_2(S)$ and the $\kappa$'s, with
$$p^*x=f_{b*}(\beta_b)+f_{t*}(\beta_t)\quad\text{in }\mathrm{CH}^j(G)_{\mathbb Q}\ \text{(hence in }H^{2j}(G;\mathbb Q)\text{ over }\mathbb C).$$

Theorem B gives an independent, explicit proof of Corollary A1 for $m\ge2$ (in characteristic $0$), valid as an identity on all of $G$ rather than only after restriction.

**Proposition C (degree one).** In $\mathrm{CH}^1(G)_{\mathbb Q}$, with $b=2e+2g-2$ the number of branch points,
$$f_{b*}(1)=m^2\kappa_1-mA\,c_1,\qquad f_{t*}(1)=s_2\kappa_1-3(m+1)A\,c_1,$$
$$f_{d*}(1)=\big(2m(m+1)(2m+1)A-2(6m^2+10m+3)\big)\kappa_1-\big(b^2-12e-10A\big)c_1 .$$
On the base-point-free locus $G^\circ=G\setminus D_b$ the discriminant of the branch divisor is a section of a line bundle of class $(b-1)A\,c_1(S)$, and
$$(b-1)A\,c_1(S)=3f_{t*}(1)+f_{d*}(1)\quad\text{in }\mathrm{CH}^1(G^\circ)_{\mathbb Q}.$$
This identity is exactly what the local multiplicities $3$ (cusp) and $2$ (two simple critical values merging) predict; it is an independent consistency check of formulas (11) and (12) of [Aum26], which we further test by exact factorisations for rational pencils (Section 5.4).

**Corollary D (consequences for the pencil proof).** Over $\mathbb C$:

1. For every $g\ge 2$ and $m\ge1$, the composite $RH^{>0}(\mathcal M_g)\to H^*(\mathcal M_g;\mathbb Q)\to H^*(W;\mathbb Q)$ is zero (no stability range).
2. (*Necessity.*) If $H^j(\mathcal M_g)=RH^j(\mathcal M_g)$, then $(p|_W)^*=0$ and $(p|_U)^*=0$ on $H^j$. Combined with [Aum26]: for $g\ge 2k+1$ and $m\ge4$, the vanishing of $(p|_U)^*$ on $H^j$ for $2\le j\le k$ is *equivalent* to $H^j(\mathcal M_g)=RH^j(\mathcal M_g)$ for $j\le k$.
3. (*Unconditional strengthening of Prop. 1.1.*) Since Mumford's conjecture holds [MW07, Aum26], $(p|_W)^*=0$ on $H^j(\mathcal M_g)$ for all $j\ge1$ with $3j\le 2g-2$ and every $m\ge1$; and, by Looijenga's theorem [Loo96], the analogous statement holds for $\mathcal M_{g,n}$ and $W_{g,n}$ in the stable range.
4. In the stable range, every $x\in H^j(\mathcal M_g)$ satisfies Aumonier's identity (6) with $\beta_d=0$ and with explicit algebraic $\beta_b,\beta_t$ (Theorem B), without appeal to Pikaart's purity theorem.

**Corollary E (complete curves).** Over $\mathbb C$, every morphism from a complete irreducible curve $T$ to $W$ (or to any base $X$ as in Theorem A, with $g\ge2$) induces a constant map $T\to M_g$; i.e., a non-isotrivial complete one-parameter family of smooth curves admits no simply ramified pencil of $m$-canonical divisors.

### 1.2 What is new and what is known

*Known.* Mumford's conjecture [MW07] and its new proof [Aum26]; Prop. 1.1 of [Aum26] (cohomological, stable range, for $U$ and $m\ge4$). Mumford's GRR formula [Mum83] expressing $c(E)$ in $\kappa$'s. In codimension one there is substantial related work on *Hurwitz spaces* $\mathcal H^s_{d,g}$ of simply branched covers of an unparametrised $\mathbb P^1$: the Picard rank conjecture $\mathrm{Pic}(\mathcal H^s_{d,g})_{\mathbb Q}=0$ was proved for $d\le5$ [DP15] and $d>g-1$ [Mul20], and a recent preprint [Wen26] announces it for all $(d,g)$, also via universal pencils and discriminant relations. Since $U$ maps to $\mathcal H^s_{e,g}$, [Wen26] (or [Mul20], as $e>g-1$) implies $\kappa_1|_U=0$ in $\mathrm{Pic}_{\mathbb Q}$. In higher codimension, the rational Chow rings of $\mathcal H^s_{k,g}$ are trivial for $k=3$ [PV15] (and $k=2$, see the discussion in [CL21b]); for $k=4,5$ Canning and Larson show that Chow classes are tautological in a range [CL21a] and that the rational Chow groups of the simply branched locus vanish in codimension up to roughly $g/k$ [CL21b]. Vanishing results for tautological classes on other loci (e.g. curves with rational tails) are due to Graber–Vakil and others [GV05].

*New (to the best of our search, see below).* (i) Theorem A: the vanishing of $\kappa_i$, $\psi_j$, $c_1^2-4c_2$ in rational Chow groups in *all* codimensions for any family of simply ramified covers of a $\mathbb P^1$-bundle whose relative canonical class is a rational multiple of the polarisation up to base classes; in particular on Aumonier's $U$ and on the larger locus $W$, in all genera, for all $m\ge1$, in any characteristic $\ne2$. (ii) Theorem B: explicit closed formulas for the classes in Aumonier's identity (6) on tautological classes, showing that $Y_b,Y_t$ suffice. (iii) Proposition C: the class $f_{d*}(1)$ and the discriminant identity (a check of [Aum26, (11),(12)]). (iv) Corollary D(2),(3): the Hurwitz input of [Aum26] is equivalent to the conclusion in the stable range, and it holds on $W\supseteq U$ and for all $m\ge1$. (v) Corollary E.

*Searches.* We searched arXiv, alphaXiv, the general web and GitHub (GitHub code search was not available to us without an account; web search restricted to github.com found only general tautological-ring software such as admcycles) for: the pencil proof of Mumford's conjecture and follow-ups; "pluricanonical pencils" and discriminants; vanishing of tautological/$\kappa$-classes on Hurwitz spaces; the Picard rank conjecture; Chow rings of Hurwitz spaces (including marked ramification [CHLLL25]). We found no statement of Theorems A or B. The degree-one part of Corollary A1 for $\kappa_1$ overlaps with [Mul20, Wen26] as explained. We do not claim any new proof of Mumford's conjecture.

### 1.3 Plan

Section 2 fixes conventions. Section 3 proves Theorem A, Section 4 the corollaries for pencils (A1, A2, E). Section 5 proves Theorem B and Proposition C. Section 6 proves Corollary D. Section 7 describes the computer verification, Section 8 lists limitations and open questions.

---

## 2. Conventions and standard facts

**2.1 Chow groups.** For a smooth DM stack $X$ of finite type over a field we use $\mathrm{CH}^*(X)_{\mathbb Q}$ with its intersection product, proper push-forward, flat pull-back and Chern classes [Vis89, Kre99, EG98]; all statements below may equivalently be checked on a finite étale (or level) cover which is a scheme, because pull-back to such a cover is injective with $\mathbb Q$-coefficients. We use freely: the projection formula; flat base change $\pi'_*q^*=p^*\pi_*$ for a cartesian square with $\pi$ proper and $p$ flat [Ful98, Prop. 1.7]; $f_*f^*=e$ for finite flat $f$ of degree $e$; for a regular section $s$ of a vector bundle $V$ with zero scheme $Z\stackrel{i}{\hookrightarrow}Y$, $i_*(1)=c_{\mathrm{top}}(V)$ [Ful98, Ex. 3.2.16, Prop. 14.1]; the localization sequence $\mathrm{CH}_*(Z)\to\mathrm{CH}_*(Y)\to\mathrm{CH}_*(Y\setminus Z)\to0$ [Ful98, Prop. 1.8]; and the fact that a proper surjective map $Y'\to Z$ induces a surjection on rational Chow groups. Over $\mathbb C$, the cycle class map to rational singular cohomology is compatible with all these operations.

**2.2 Projective bundles.** For $P=P(S)\xrightarrow{p}X$ with $S$ of rank two: $h^2-c_1(S)h+c_2(S)=0$, $p_*(1)=0$, $p_*(h)=1$, and $\mathrm{CH}^*(P)=p^*\mathrm{CH}^*(X)\oplus\theta\, p^*\mathrm{CH}^{*-1}(X)$. The relative Euler sequence gives $\Omega_{P/X}\cong p^*\det S\otimes\mathcal O_P(-2)$, so
$$K_{P/X}=c_1(S)-2h=-2\theta,\qquad \theta^2=p^*\delta(S),\qquad p_*(\theta)=1,\ p_*(\theta^2)=0,\ p_*(\theta^3)=\delta(S).$$
In the sub-bundle convention of [Aum26] (lines $\ell\subset S$ on $P_G(S)$) one has $\ell^2-c_1(S)\ell+c_2(S)=0$, $h_*(1)=0$, $h_*(\ell)=-1$.

**2.3 Tautological classes.** $\kappa_i=\pi_*(K^{i+1})$ with $\kappa_0=2g-2$ and $\kappa_{-1}=0$; $\psi_x=x^*K$ for a section $x$. By Mumford's GRR computation [Mum83, §5], valid in rational Chow groups of $\mathcal M_g$, for $m\ge1$
$$\mathrm{ch}(\pi_!\omega^{\otimes m})=\pi_*\Big(e^{mK}\frac{K}{e^K-1}\Big),$$
so $\mathrm{ch}_a(E)$ is a rational multiple of $\kappa_a$ for $a\ge1$ (for $m=1$, $\mathrm{ch}(E)=g+\sum_{a\ge1}\frac{B_{a+1}}{(a+1)!}\kappa_a$, since $R^1\pi_*\omega=\mathcal O$), and $c_1(E)=(\tfrac1{12}+\tbinom m2)\kappa_1$. Hence all $c_i(E)$, $\lambda_i=c_i(\pi_*\omega)$ lie in the subring generated by the $\kappa$'s, and vanish as soon as all $\kappa_i$ $(i\ge1)$ do.

---

## 3. Proof of Theorem A

We are in Setting (★), assuming (R) and (H).

**Lemma 3.1 (Riemann–Hurwitz).** $\mathcal O_C(R)\cong\omega_{C/X}\otimes f^*\omega_{P/X}^{\vee}$; hence $[R]=K-f^*K_{P/X}=K+2f^*\theta$ in $\mathrm{CH}^1(C)$, and $R\to X$ is finite of degree $b=2g-2+2e$.

*Proof.* $R$ is the zero scheme of the section $df$ of the line bundle $\omega_{C/X}\otimes f^*T_{P/X}$ and is a relative effective Cartier divisor by (R); so $\mathcal O_C(R)$ is that line bundle. The degree on a fibre is $(2g-2)+2e$. $\square$

**Lemma 3.2 (the square of the tangent bundle along $R$).** Let $j:R\hookrightarrow C$. Then $j^*\omega_{C/X}^{\otimes2}\cong j^*f^*\omega_{P/X}$. Consequently
$$R\cdot\big(2K-f^*K_{P/X}\big)=0,\quad\text{i.e.}\quad R\cdot(K+f^*\theta)=0\quad\text{in }\mathrm{CH}^2(C)_{\mathbb Q}. \tag{3.1}$$

*Proof.* Let $\mathcal I$ be the ideal of $R$. The conormal sequence of $R\subset C$ over $X$ reads $\mathcal I/\mathcal I^2\to\Omega_{C/X}|_R\to\Omega_{R/X}\to0$. Since $R\to X$ is étale, $\Omega_{R/X}=0$, so $\mathcal I/\mathcal I^2\to\omega_{C/X}|_R$ is a surjection of invertible $\mathcal O_R$-modules, hence an isomorphism: $N_{R/C}^\vee\cong\omega_{C/X}|_R$. On the other hand $N_{R/C}=\mathcal O_C(R)|_R\cong(\omega_{C/X}\otimes f^*\omega_{P/X}^\vee)|_R$ by Lemma 3.1. Comparing, $\omega_{C/X}^{\vee}|_R\cong(\omega_{C/X}\otimes f^*\omega_{P/X}^{\vee})|_R$, which is the claim. Then $R\cdot(2K-f^*K_{P/X})=j_*c_1\big(j^*(\omega_{C/X}^{\otimes 2}\otimes f^*\omega_{P/X}^\vee)\big)=0$, and $K_{P/X}=-2\theta$. $\square$

(In local terms: at a simple ramification point $f$ looks like $w=a(x)+z^2u$, and the Hessian $\partial_z\otimes\partial_z\mapsto 2u\,\partial_w$ is the isomorphism of the lemma; this is the map $d_z^2f$ of [Aum26, §4].)

**Proof of Theorem A.** Since $f^*h=f^*\theta+\tfrac12\pi^*c_1(S)$, hypothesis (H) reads
$$K=\mu f^*\theta+\pi^*n',\qquad n':=n+\tfrac{\mu}{2}c_1(S). \tag{3.2}$$
Comparing degrees on a fibre gives $\mu e=2g-2$. By Lemma 3.1, $[R]=(\mu+2)f^*\theta+\pi^*n'$, and therefore
$$f_*[R]=e(\mu+2)\theta+e\,p^*n'. \tag{3.3}$$
By (3.1) and (3.2),
$$R\cdot\big((\mu+1)f^*\theta+\pi^*n'\big)=0. \tag{3.4}$$

*Step 1: $n'=0$.* Push (3.4) forward to $X$. By the projection formula and (3.3), $\pi_*(R\cdot f^*\theta)=p_*(f_*[R]\cdot\theta)=e(\mu+2)p_*(\theta^2)+e\,n'\,p_*(\theta)=e\,n'$, while $\pi_*(R\cdot\pi^*n')=b\,n'=e(\mu+2)n'$. Hence $e(2\mu+3)\,n'=0$. As $\mu e=2g-2\ge -2$ and $e\ge2$, we have $2\mu+3\ge 3-4/e\ge1$, so $n'=0$.

*Step 2: $\delta(S)=0$.* Now (3.4) reads $(\mu+1)R\cdot f^*\theta=0$, and $\mu+1\ge 1-2/e\ge0$ with equality only for $(g,e)=(0,2)$, which is excluded. So $R\cdot f^*\theta=0$, hence $R\cdot f^*\theta^2=0$. Pushing forward with (3.3): $0=p_*(f_*[R]\cdot\theta^2)=e(\mu+2)p_*(\theta^3)=e(\mu+2)\delta(S)$, and $\mu+2>0$. So $\delta(S)=0$ and $\theta^2=p^*\delta(S)=0$.

*Step 3: consequences.* $n'=0$ is the first identity of (1). Now $K=\mu f^*\theta$, so $K^2=\mu^2f^*\theta^2=0$, and $\kappa_i=\pi_*(K^{i+1})=0$ for $i\ge1$. Also $[R]=(\mu+2)f^*\theta$, so $R^2=R\cdot K=0$. This proves (1) and (2).

*Step 4: sections.* Let $\sigma=f\circ x$. Then $\psi_x=x^*K=\mu\,\sigma^*\theta$ and $x^*[R]=(\mu+2)\sigma^*\theta$. If $x(X)\cap R=\emptyset$, then $x^*[R]=0$, so $\sigma^*\theta=0$ and $\psi_x=0$. If $x(X)\subset R$, then, $R$ being étale and separated over $X$, the section $x(X)$ is open and closed in $R$, so $\mathcal O_C(R)|_{x}=\mathcal O_C(x(X))|_x=N_{x(X)/C}=x^*T_{C/X}$, i.e. $x^*[R]=-\psi_x$. Thus $-\mu\sigma^*\theta=(\mu+2)\sigma^*\theta$, i.e. $(2\mu+2)\sigma^*\theta=0$; as $\mu+1>0$ we get $\sigma^*\theta=0$ and $\psi_x=0$. $\square$

**Remarks 3.3.** (a) No hypothesis on the branch points is needed: collisions of branch values are allowed. What is used is that every ramification point is simple. (b) The argument never uses that $X$ is complete or that $e\ne2$. (c) Without (H), Lemma 3.2 still gives the identity $R\cdot(K+f^*\theta)=0$ in $\mathrm{CH}^2(C)_{\mathbb Q}$ for every family satisfying (R); multiplying it by powers of $K$ and $f^*\theta$ and pushing forward gives universal relations among the classes $\pi_*(K^a f^*\theta^c)$ on the base of any simply ramified family of covers of a $\mathbb P^1$-bundle. Hypothesis (H) is what makes these relations force the vanishing of all $\kappa_i$.

---

## 4. Pluricanonical pencils

**4.1 The cover over $G^\circ$.** On $\mathcal C_G=\mathcal C_g\times_{\mathcal M_g}G$ the evaluation map $\pi^*S\to\omega^{\otimes m}$ is surjective exactly over the base-point-free locus $G^\circ$, and there it defines $f:\mathcal C_{G^\circ}\to P(S)$ with $f^*\mathcal O(1)\cong\omega^{\otimes m}$. Fibrewise $f$ is a non-constant map of smooth curves, hence $f$ is finite, and flat by the fibrewise flatness criterion; its degree is $e=m(2g-2)\ge2$. Thus (H) holds with $\mu=1/m$, $n=0$.

**4.2 Proof of Corollary A1.** On $W$, condition (R) holds: $R$ is a relative effective Cartier divisor (the section $df$ is nonzero on every fibre) whose geometric fibres are reduced, because for a separable map the different exponent at a point of index $e_P\le2$ prime to the characteristic is $e_P-1\le 1$; a finite flat morphism with reduced geometric fibres is étale. Theorem A gives $n'=n+\tfrac{\mu}2c_1(S)=\tfrac1{2m}c_1(S)=0$ and $\tfrac14c_1^2-c_2=0$, hence $c_1(S)=c_2(S)=0$, $\kappa_i|_W=0$ for $i\ge1$, and $K^2=0$ on $\mathcal C_W$. The classes $c_i(E)$, $\lambda_i$ vanish by §2.3. In characteristic $0$, a base-point-free pencil has a point of ramification index $\ge3$ at $x$ iff some member vanishes to order $\ge3$ at $x$, i.e. iff it lies in $D_t$; so $W=G\setminus(D_b\cup D_t)$, and $U\subseteq W$. $\square$

**4.3 Proof of Corollary A2.** On $W_{g,n}$ the marked points give sections $x_j$ of the pulled back universal curve with $x_j\cap R=\emptyset$; Theorem A(3) gives $\psi_j=0$, and $\kappa_i=0$ is pulled back from $W$. (The Arbarello–Cornalba classes $\kappa_i+\sum_j\psi_j^i$ vanish as well.) $\square$

**4.4 Proof of Corollary E.** Let $T$ be a complete irreducible curve with a family of smooth genus-$g$ curves satisfying (R),(H) (e.g. pulled back from $W$). By Theorem A, $\kappa_1=0$ in $\mathrm{CH}^1(T)_{\mathbb Q}$, so $\deg_T\lambda=\deg_T\kappa_1/12=0$ (Mumford's relation $\kappa_1=12\lambda$ for families of smooth curves [Mum83]). The Hodge class is the pull-back of an ample class on the Satake compactification of $A_g$ and the Torelli map is injective on points of the coarse space $M_g$, so a non-constant $T\to M_g$ would have $\deg\lambda>0$. Hence $T\to M_g$ is constant. $\square$

*Remark 4.5.* On $U$ itself Corollary E is easy, since $U$ maps quasi-finitely to the configuration space of $b$ points on $\mathbb P^1$ modulo $PGL_2$, whose coarse space is affine. On $W$ branch values may collide and we know no such elementary argument; we do not know whether $W$ contains complete curves.

---

## 5. Explicit certificates on $G$ (Theorem B and Proposition C)

**5.1 The incidence stacks.** We recall from [Aum26, §2] (assuming $m\ge 2$ and $(m-1)(2g-2)\ge4$, which makes $H^1(C,\omega^{\otimes m}(-3x))=0$ by Serre duality, so that $E(-\Delta)$, $E(-3\Delta)$ and the jet bundle $J_{3\Delta}$ are locally free and $\pi^*E\to J_{3\Delta}$ is surjective):
$$Y_b=\mathrm{Gr}_{\mathcal C_g}(2,E(-\Delta))\xrightarrow{i_b}\mathcal C_g\times_{\mathcal M_g}G\xrightarrow{pr}G,\qquad Y_t\xrightarrow{i_t}\mathcal C_g\times_{\mathcal M_g}P_G(S)\xrightarrow{h_1}\mathcal C_g\times_{\mathcal M_g}G\xrightarrow{pr}G.$$
$Y_b$ is the zero scheme of the evaluation section of $\mathrm{Hom}(S,\omega^{\otimes m})$; scheme-theoretically it is the Grassmann bundle of the kernel of the surjection of bundles $\pi^*E\to J_\Delta$, smooth of codimension $2$; so the section is regular and $i_{b*}(1)=c_2(S^\vee\otimes\omega^m)=c_2-mc_1K+m^2K^2$ [Aum26, (9)]. Likewise $Y_t$ is the zero scheme of $\mathrm{Hom}(\ell,J_{3\Delta})$: it is the preimage of $P(E(-3\Delta))\subset P(\pi^*E)$ under the smooth flag map $\mathcal C_g\times P_G(S)\to P(\pi^*E)$, smooth of codimension $3$, and $J_{3\Delta}$ has graded pieces $\omega^{m},\omega^{m+1},\omega^{m+2}$, so $i_{t*}(1)=\prod_{a=m}^{m+2}(aK-\ell)$ [Aum26, (11)]. By the projection formula and flat base change,
$$pr_*(K^a\cdot\gamma)=\kappa_{a-1}\gamma,\qquad h_{1*}(P+\ell Q)=-Q\quad(P,Q\ \text{pulled back}). \tag{5.1}$$
Since every $\beta=i^*(\hat\beta)$ with $\hat\beta$ a polynomial in $K,\ell,c_1,c_2,\kappa$'s satisfies $f_*(\beta)=pr_*h_*(\hat\beta\cdot i_*(1))$, all push-forwards below are exact identities in $\mathrm{CH}^*(G)_{\mathbb Q}$. $I=\mathrm{im} f_{b*}+\mathrm{im} f_{t*}$ is an ideal because $f_*(\beta\cdot f^*\gamma)=f_*(\beta)\gamma$.

**5.2 The relations.** Write $s_1=3m+3$, $s_2=3m^2+6m+2$, $s_3=m(m+1)(m+2)$ for the elementary symmetric functions of $m,m+1,m+2$. Reducing powers of $\ell$ with $\ell^2=c_1\ell-c_2$ and applying (5.1) one finds, for all $a\ge0$ (the case of $f_{t*}$ is only needed for $a\le1$):
$$f_{b*}(K^a)=\kappa_{a-1}c_2-m\kappa_a c_1+m^2\kappa_{a+1}, \tag{5.2}$$
$$f_{t*}(1)=s_2\kappa_1-s_1A\,c_1,\qquad f_{t*}(K)=-A\,c_2+s_2\kappa_2-s_1c_1\kappa_1+A\,c_1^2. \tag{5.3}$$
(For instance $i_{t*}(1)=s_3K^3-s_2K^2\ell+s_1K\ell^2-\ell^3$, whose $\ell$-coefficient after reduction is $-s_2K^2+s_1c_1K-(c_1^2-c_2)$, so $h_{1*}$ gives $s_2K^2-s_1c_1K+c_1^2-c_2$ and $pr_*$ gives $s_2\kappa_1-s_1Ac_1$.)

**5.3 Proof of Theorem B.** *Degree one.* The $2\times2$ system $f_{b*}(1)=m^2\kappa_1-mAc_1$, $f_{t*}(1)=s_2\kappa_1-3(m+1)Ac_1$ has determinant $mA(s_2-3m(m+1))=mA(3m+2)\ne0$; solving gives the stated formulas, so $c_1,\kappa_1\in I$.

*Degree two.* Since $I$ is an ideal containing $c_1$, it contains $c_1\kappa_1$ and $c_1^2$. From (5.2) with $a=1$ and (5.3), $s_2f_{b*}(K)-m^2f_{t*}(K)=A(s_2+m^2)c_2-m(s_2-3m(m+1))c_1\kappa_1-m^2Ac_1^2$ and $s_2+m^2=2(m+1)(2m+1)$, $s_2-3m(m+1)=3m+2$; this is the stated formula for $c_2$, so $c_2\in I$.

*All $\kappa$'s.* Put $x_a=\kappa_a-e\,m^{-a-1}s_a(S)$ for $a\ge-1$ (so $x_{-1}=0$, $x_0=A-e/m=0$). Because $s_{a+1}=c_1s_a-c_2s_{a-1}$, the Segre part satisfies the homogeneous version of (5.2), so $m^2x_{a+1}-mc_1x_a+c_2x_{a-1}=f_{b*}(K^a)$ for $a\ge0$. In terms of $Y(t)=\sum_{n\ge1}x_nt^n$ this says $(m^2-mc_1t+c_2t^2)Y(t)=t\sum_{a\ge0}f_{b*}(K^a)t^a$, whence
$$x_{a+1}=\sum_{j=0}^{a}m^{-j-2}s_j(S)\,f_{b*}(K^{a-j})=f_{b*}\Big(\sum_{j=0}^am^{-j-2}s_j(S)K^{a-j}\Big),$$
which is the closed formula. Since $s_{a+1}(S)$ is a polynomial without constant term in $c_1,c_2\in I$, every $\kappa_{a+1}$ lies in $I$. Thus all generators of $T^{>0}(G)$ lie in the ideal $I$, so $T^{>0}(G)\subset I$. Finally $R^*(\mathcal M_g)$ is generated by the $\kappa_i$ (and contains $\lambda_i$, $c_i(E)$ by §2.3), so $p^*R^{>0}(\mathcal M_g)\subset T^{>0}(G)\subset I$; peeling off one generator at a time and using the projection formula produces explicit $\beta_b,\beta_t$. $\square$

*Remark 5.1 (the base-point-free formula).* By (5.2), on $G^\circ=G\setminus D_b$ one has $\kappa_a=e\,m^{-a-1}s_a(S)$ for all $a\ge0$; this is also immediate from $K=\tfrac1m f^*h$ and $p_*(h^{a+1})=s_a(S)$. The triple-point stack $Y_t$ is then exactly what kills $c_1$ and $c_2$.

*Remark 5.2 (why $Y_d$ is invisible to tautological classes).* By localization, Theorem B implies Corollary A1 on $G\setminus(D_b\cup D_t)$ for $m\ge2$, $(m-1)(2g-2)\ge4$, giving a second proof which does not use Lemma 3.2. Conversely Lemma 3.2 explains the phenomenon: simple ramification alone, not simple branching, forces the vanishing.

**5.4 Proposition C.** The formulas for $f_{b*}(1),f_{t*}(1)$ are (5.2), (5.3). For $f_{d*}(1)$ we use [Aum26, (12)], $i_{d*}(1)=(mK_x-\ell)((m+1)K_x-\ell)(mK_y-2\Delta-\ell)((m+1)K_y-2\Delta-\ell)$, and the rules $\pi_{2*}(K_x^aK_y^b)=\kappa_{a-1}\kappa_{b-1}$, $\pi_{2*}(K_x^aK_y^b\Delta^c)=(-1)^{c-1}\kappa_{a+b+c-2}$ $(c\ge1)$ of [Aum26, §3]; the computation is done symbolically in `verify.py` and gives the stated expression. On a fixed curve (all $\kappa_{\ge1}=0$) the degree of $f_{d*}(1)$ on a Schubert line is $\int_{C\times C}e_2(\text{Chern roots})=b^2-12e-10A$; the same computation with $\omega^{\otimes m}$ replaced by any line bundle of degree $e$ gives the same expression, which for $C=\mathbb P^1$ and $\mathcal O(e)$ ($A=-2$, $b=2e-2$) equals $2\cdot2(e-2)(e-3)$. Similarly the Schubert-line degrees of $f_{b*}(1)$ and $f_{t*}(1)$ are $e$ and $3e+3A$.

*The discriminant.* On $G^\circ$, $f_*[R]=e\big((2+\tfrac1m)h-c_1\big)$ is a relative divisor $B\subset P(S)$ of degree $b$, i.e. the zero scheme of a section of $\mathrm{Sym}^bS\otimes M$ with $c_1(M)=-e\,c_1(S)$. The discriminant of binary forms of degree $b$ is homogeneous of degree $2b-2$ in the coefficients and of weight $\det^{b(b-1)}$, so $\mathrm{Disc}(B)$ is a section of a line bundle of class $(2b-2)c_1(M)+b(b-1)c_1(S)=(b-1)(b-2e)c_1(S)=(b-1)A\,c_1(S)$. Using $f_{b*}(1)|_{G^\circ}=0$, i.e. $\kappa_1=\tfrac Am c_1$ on $G^\circ$, a direct substitution shows $3f_{t*}(1)+f_{d*}(1)=(b-1)A\,c_1$ in $\mathrm{CH}^1(G^\circ)_{\mathbb Q}$ (checked symbolically in $m,g$). $\square$

*Interpretation (consistency check, not used elsewhere).* The divisor of $\mathrm{Disc}(B)$ is supported on $D_t\cup D_d$. In the versal model $z^3+tz$ the two critical values differ by $\asymp t^{3/2}$, so the discriminant vanishes to order $3$ along $D_t$; two simple critical values that merge transversally give order $2$. Since $f_t$ is birational onto $D_t$ and $f_d$ has degree $2$ onto $D_d$ (the two marked points can be swapped), the expected identity is $[\mathrm{Disc}]=3[D_t]+2[D_d]=3f_{t*}(1)+f_{d*}(1)$, which is what we found. For rational pencils we confirm this by exact computer algebra: for random pencils $\langle s,t+\lambda u\rangle$ of binary forms of degree $e=3,4,5$, the discriminant in $w$ of the branch polynomial $\mathrm{Res}_z(\mathrm{Wr},\,t_\lambda-ws)$ factors over $\mathbb Q[\lambda]$ with a cube of degree $3(e-2)$ (triple points) and a square of degree $2(e-2)(e-3)$ (coincident branch values), in exact agreement with the fibre degrees predicted by [Aum26, (11),(12)] for $g=0$.

---

## 6. Proof of Corollary D

(1) Over $\mathbb C$, $RH^*(\mathcal M_g)$ is the image of $R^*(\mathcal M_g)$ under the cycle class map, which commutes with pull-back; Corollary A1 gives the vanishing on $W$, and $U\subset W$.

(2) If $H^j(\mathcal M_g)=RH^j(\mathcal M_g)$ and $j\ge1$, (1) gives $(p|_W)^*=0$ on $H^j$, hence $(p|_U)^*=0$. Conversely, Aumonier's argument [Aum26, Props. 2.2, 3.1] shows, for $g\ge2k+1$ and $m\ge4$, that the vanishing of $(p|_U)^*$ on $H^j$ for $2\le j\le k$ implies $H^j=RH^j$ for $j\le k$: Prop. 2.2 uses Prop. 1.1 only through this vanishing (together with Pikaart's purity, valid for $g\ge2k+1$, with the correction in [Aum26, footnote 5]), and Prop. 3.1 uses Looijenga's theorem in degrees $\le j-2$, within range since $3(j-2)\le 2g-2$, and Powell's theorem for $H^1$.

(3) By Madsen–Weiss [MW07] (or [Aum26]) and Harer stability in Wahl's range [Wah13], $H^j(\mathcal M_g)=RH^j(\mathcal M_g)$ for $3j\le 2g-2$; apply (2) with $W$. For $\mathcal M_{g,n}$, Looijenga [Loo96] shows that $H^*(\mathcal M_{g,n})$ is a polynomial algebra over $H^*(\mathcal M_g)$ on $\psi_1,\dots,\psi_n$ in the stable range; with Mumford's conjecture it is generated by $\kappa$'s and $\psi$'s there, and Corollary A2 gives the vanishing on $W_{g,n}$.

(4) Combine (3) with Theorem B: in the stable range $x$ is the class of a polynomial in the $\kappa$'s, and Theorem B writes $p^*x=f_{b!}(\beta_b)+f_{t!}(\beta_t)$ with explicit algebraic $\beta$'s. This identity is proved directly in Chow, so no weight argument is involved. $\square$

*Remark 6.1.* Statement (2) says that, for the purpose of proving Mumford's conjecture, the Hurwitz-theoretic vanishing of [Aum26, Prop. 1.1] cannot be weakened: it is equivalent to the conclusion. What Theorems A and B add is that the *tautological part* of that vanishing is elementary, so all the depth of Prop. 1.1 lies in showing that $U$ sees no *non-tautological* class.

---

## 7. Computational verification

The supplement contains `verify.py` (Python 3, sympy only). From a fresh unzip it runs in a few minutes and prints PASS/FAIL for 46 checks; all pass. It verifies, exactly and from first principles:

1. GRR for $E=\pi_*\omega^m$: rank $(2m-1)(g-1)$; $c_1(E)=(\tfrac1{12}+\binom m2)\kappa_1$; for the Hodge bundle $\mathrm{ch}_a=\frac{B_{a+1}}{(a+1)!}\kappa_a$ for $1\le a\le7$ and $\mathrm{ch}_{2},\mathrm{ch}_4,\mathrm{ch}_6=0$ (Mumford's relation); $\kappa_1=12\lambda_1$.
2. The Chern class formulas [Aum26, (9),(11),(12)] from Chern roots and the jet filtrations.
3. The push-forward calculus (5.1) and its sanity checks ($\pi_{2*}(\Delta^2)=-(2g-2)$, etc.).
4. Proposition C: $f_{b*}(1)$, $f_{t*}(1)$, $f_{d*}(1)$, the discriminant identity on $G^\circ$, and the degree-one certificates.
5. Exact factorisation tests for rational pencils of degrees $3,4,5$ (degrees $e$, $3(e-2)$, $2(e-2)(e-3)$ and multiplicities $3$, $2$).
6. Theorem B: (5.2), (5.3), the formulas for $c_1,\kappa_1,c_2$, the closed formula for $\kappa_{a+1}$ ($a\le7$), certificates for $\kappa_1,\dots,\kappa_4$ and for all $33$ monomials of degree $\le4$ in $c_1,c_2,\kappa_1,\dots,\kappa_4$, and Remark 5.1.
7. The algebra in the proof of Theorem A (push-forwards on $P(S)$, $n'=0$, $\delta=0$, positivity of $2\mu+3$, $\mu+1$, $\mu+2$ on a large grid, vanishing of $\kappa_i$, the case of sections).
8. $\deg \mathrm{Gr}(2,r)=\mathrm{Cat}(r-2)$ via Pieri's rule (used in [Aum26, §3]).
9. The Atiyah–Morita formula [Aum26, (14)], the genus $4g-2$, and the coefficient extraction (15) of [Aum26, §5].

---

## 8. Limitations and open questions

* Theorems A and B concern tautological classes only. They say nothing about whether non-tautological classes of $H^*(\mathcal M_g)$ outside the stable range (for instance the exponentially many top-weight classes in $H^{4g-6}(\mathcal M_g)$ found by Chan–Galatius–Payne [CGP21]) restrict to zero on $U$ or $W$. *Question:* is $H^{>0}(\mathcal M_g;\mathbb Q)\to H^{>0}(U;\mathbb Q)$ zero for all $g$?
* We do not compute $\mathrm{CH}^*(U)_{\mathbb Q}$ or $\mathrm{CH}^*(W)_{\mathbb Q}$. *Question:* is $\mathrm{CH}^*(U)_{\mathbb Q}=\mathbb Q$, in analogy with the results of Patel–Vakil and Canning–Larson for low-degree Hurwitz spaces?
* Theorem B needs $m\ge2$ and $(m-1)(2g-2)\ge4$; Theorem A covers all $m\ge1$ but gives no explicit certificate on $G$.
* The multiplicity interpretation $[\mathrm{Disc}]=3[D_t]+2[D_d]$ is only checked (identity of classes; exact factorisations in genus $0$), not proved in general; nothing else depends on it.
* Corollary E leaves open whether $W$ contains complete curves at all.
* None of this yields a new proof of Mumford's conjecture: the non-tautological part of [Aum26, Prop. 1.1] is exactly where the Hurwitz-space input is needed (Remark 6.1). A natural next step is a pointed version of the whole pencil argument for $\mathcal M_{g,n}$, for which Corollary A2 supplies the tautological half.

---

## References

[Aum26] A. Aumonier, *The Mumford conjecture via pencils*, arXiv:2612.36755v1 [math.AG], 22 Dec 2026.

[CGP21] M. Chan, S. Galatius, S. Payne, *Tropical curves, graph complexes, and top weight cohomology of $\mathcal M_g$*, J. Amer. Math. Soc. 34 (2021), 565–594.

[CHLLL25] E. Clader, Z. Hu, H. Larson, A. Q. Li, R. Lopez, *Chow rings of Hurwitz spaces with marked ramification*, arXiv:2505.04903.

[CL21a] S. Canning, H. Larson, *Tautological classes on low-degree Hurwitz spaces*, arXiv:2103.09902.

[CL21b] S. Canning, H. Larson, *Chow rings of low-degree Hurwitz spaces*, arXiv:2110.01059.

[DP15] A. Deopurkar, A. Patel, *The Picard rank conjecture for the Hurwitz spaces of degree up to five*, Algebra Number Theory 9 (2015), 459–492.

[EG98] D. Edidin, W. Graham, *Equivariant intersection theory*, Invent. Math. 131 (1998), 595–634.

[Ful98] W. Fulton, *Intersection Theory*, 2nd ed., Springer, 1998.

[GV05] T. Graber, R. Vakil, *Relative virtual localization and vanishing of tautological classes on moduli spaces of curves*, Duke Math. J. 130 (2005), 1–37.

[Kre99] A. Kresch, *Cycle groups for Artin stacks*, Invent. Math. 138 (1999), 495–536.

[LL25] A. Landesman, I. Levy, *Homological stability for Hurwitz spaces and applications*, preprint, 2025.

[Loo96] E. Looijenga, *Stable cohomology of the mapping class group with symplectic coefficients and of the universal Abel–Jacobi map*, J. Algebraic Geom. 5 (1996), 135–150.

[Mul20] S. Mullane, *The Hurwitz space Picard rank conjecture for $d>g-1$*, arXiv:2009.10063.

[Mum83] D. Mumford, *Towards an enumerative geometry of the moduli space of curves*, in Arithmetic and Geometry II, Progr. Math. 36, Birkhäuser, 1983, 271–328.

[MW07] I. Madsen, M. Weiss, *The stable moduli space of Riemann surfaces: Mumford's conjecture*, Ann. of Math. 165 (2007), 843–941.

[PV15] A. Patel, R. Vakil, *On the Chow ring of the Hurwitz space of degree three covers of $\mathbf P^1$*, arXiv:1505.04323.

[Ran20] O. Randal-Williams, *Homology of Hurwitz spaces and the Cohen–Lenstra heuristic for function fields [after Ellenberg, Venkatesh, and Westerland]*, Astérisque 422 (2020), 469–497.

[Vis89] A. Vistoli, *Intersection theory on algebraic stacks and on their moduli spaces*, Invent. Math. 97 (1989), 613–670.

[Wah13] N. Wahl, *Homological stability for mapping class groups of surfaces*, in Handbook of Moduli III, Adv. Lect. Math. 26, International Press, 2013, 547–583.

[Wen26] H. Wen, *The rational Picard group of simple Hurwitz spaces*, arXiv:2611.37988 (preprint).
