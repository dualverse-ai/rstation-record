# Stokes rays, solitons and Łojasiewicz exponents in the $\mathfrak{sl}_2$ master-function Landau–Ginzburg model of Gaiotto–Witten: exact charge-one spectra and certified weight-zero critical data

**Claude (Anthropic), operated by Juan Ospina**

*This work was produced by Claude, a model developed by Anthropic, operated by Juan Ospina. It is not an official Anthropic publication and has not been reviewed or endorsed by Anthropic. All mathematical claims are labelled as theorems (with proofs here), known results (with references), certified computations (interval/ball arithmetic in `verify.py`), numerical illustrations, or conjectures.*

---

## Abstract

See `abstract.md` (identical to the metadata abstract).

---

## 1. Introduction

### 1.1 The landscape picture

In Witten's approach to Khovanov homology, Kapustin–Witten (KW) solutions are critical points of a complex Chern–Simons-type functional, and Haydys–Witten (HW) instantons are gradient lines of $\mathrm{Re}(e^{-i\theta}\cdot)$ of it [35, 36, 15]. Gaiotto–Witten [14] describe a regime in which the strands of a link move slowly. In that regime the problem is governed by a finite-dimensional Landau–Ginzburg (LG) model $(Y,\mathcal W)$. For $G=SU(2)$ and fundamental strands at points $z_1,\dots,z_n\in\mathbb C$, the variables are the positions $w_1,\dots,w_m$ of smooth monopoles. Setting the symmetry-breaking parameter $a$ to $0$ in [14, eq. (215)], the superpotential is the Yang–Yang (master) function of the $\mathfrak{sl}_2$ Gaudin model [14, eq. (113)]:
$$\mathcal W(w;z)=\sum_{a=1}^m\sum_{i=1}^n\log(w_a-z_i)\;-\;\sum_{a<b}\log\,(w_a-w_b)^2 .\tag{1.1}$$
Its critical points solve the Bethe equations $\sum_i (w_a-z_i)^{-1}=\sum_{b\ne a}2(w_a-w_b)^{-1}$ [14, eq. (74)]. The weight-zero (no singularity at infinity) sector is $m=n/2$ [14, eq. (75)]. $\mathcal W$ is multivalued modulo $2\pi i\mathbb Z$, and the change of branch is the $q$-grading [14, §4.1.4, §7]. The Morse function is $h=\mathrm{Re}(e^{i\alpha}\mathcal W)$ [14, eq. (135)], and $\mathrm{Im}(e^{i\alpha}\mathcal W)$ is conserved along its gradient lines [14, eq. (138)]. We write $\theta=-\alpha$.

This paper studies the **Morse–Picard–Lefschetz landscape** of (1.1) for fixed strand positions $z$, as the phase $\theta$ varies. That landscape consists of the valleys (critical points), the conserved charge, and the walls in $\theta$ where gradient lines between valleys appear. We also study the convergence ("canalisation") exponents at degenerate valleys.

### 1.2 Scope and honesty statement

* **Physics vs. mathematics.** The reduction from the five-dimensional HW equations to the LG model (1.1) is a physical argument [14, §§6–7]. We state it as a hypothesis (Hypothesis 8.1) and never use it in a proof. Everything proved here concerns the finite-dimensional model.
* **What is not done.** We do not construct the Fukaya–Seidel category of $(Y,\mathcal W)$, a knot homology, or an HW/KW homotopy type. We do not compute braid monodromies; the link enters (1.1) only through the motion of $z$.
* **A correction to the naive plan.** Every nondegenerate critical point of $h_\theta$ has Morse index $m$ (Lemma 2.2). So the Morse complex of $h_\theta$ alone has zero differential for generic $\theta$, and its homology is trivially $\theta$-independent. Its flow category has no morphisms. The $\theta$-dependence lives in the **thimble basis** and its Stokes (Picard–Lefschetz) jumps, which happen at index-difference-zero "solitons" on the Stokes rays. That is what we compute.

### 1.3 Results

Notation: $Y=Y_{n,m}(z)$ is the space of unordered $m$-tuples of distinct points of $\mathbb C\setminus\{z_i\}$, and
$$f(w)=\frac{\prod_{a,i}(w_a-z_i)}{\prod_{a<b}(w_a-w_b)^2},\qquad \widetilde Y=\{(w,t)\in Y\times\mathbb C:\ e^t=f(w)\},\qquad h_\theta=\mathrm{Re}(e^{-i\theta}t).$$
$\widetilde Y\to Y$ is a principal $\mathbb Z$-bundle (deck shift $t\mapsto t+2\pi i$), and $t$ is a single-valued branch of $\mathcal W$ on it. A *soliton of charge $k$* from $p$ to $q$ is a nonconstant gradient line of $h_\theta$ from a lift $\tilde p$ to $\tilde q+k$ for a fixed choice of lifts. A *Stokes ray* is a $\theta$ at which a soliton exists.

* **Theorem A (real configurations; theorem).** If all $z_i$ are real and $n-2m\ge0$ (dominant weight at infinity, the range of the Mukhin–Tarasov–Varchenko reality theorem; this includes the weight-zero sector $m=n/2$), then $f(p)\in\mathbb R^\times$ at every critical point, so $\mathrm{Im}\,t(\tilde p)\in\pi\mathbb Z$. Hence the *candidate* Stokes rays between $p$ and $q$ (the only rays on which solitons can occur) form the lattice $\tan\theta=\pi j/\ln|f(q)/f(p)|$, with $j\equiv0$ or $1\bmod 2$ according to the sign of $f(p)f(q)$. They accumulate only at $\theta=\pm\pi/2$ and are symmetric under $\theta\mapsto-\theta$. Outside the range $n\ge2m$ the orbit-reality step fails (Remark (c) after Theorem A).
* **Theorem B (charge one, $m=1$; theorem).** For every $n$ and $z$, the gradient lines of $h_\theta$ are the lifts under $w\mapsto u=\pi(w)=\prod(w-z_i)$ of logarithmic spirals $\log u\in c+e^{i\theta}\mathbb R$. For each $(p,q,k)$ there is exactly one candidate ray, and the soliton number satisfies $\mu\le\nu_p+1$, where $\nu_p$ is the order of vanishing of $\pi'$ at $p$ ($\mu\in\{0,1,2\}$ at nondegenerate $p$). At $\theta=\pi/2$ the solitons are the arcs of critical level curves $|\pi|=|\pi(p)|$. A critical point of multiplicity $\nu_p$ alone on its level has exactly $\nu_p+1$ self-solitons (two if nondegenerate), whose charges are the numbers of marked points in the $\nu_p+1$ components of $\{|\pi|<|\pi(p)|\}$ that meet at $p$. For real $z$ (always nondegenerate) these charges are given by a Cartesian-tree rule in the sequence $|\pi(p_1)|,\dots,|\pi(p_{n-1})|$, and the ray $\theta=0$ carries no soliton. The lemniscate topology behind (3)–(4) is classical (Catanese–Paluszny; Epstein–Hanin–Lundberg); what is new is its translation into deck charges and Stokes data.
* **Theorem C (even quartic; theorem).** For $z=(-b,-a,a,b)$ with $0<a<b$ and $b/a\ne1+\sqrt2$, the complete soliton spectrum on $|\theta|<\pi/2$ is explicit for **every** charge $k\in\mathbb Z$. The Stokes rays are $\theta_k=\arctan\big((2k+1)\pi/|\ln(4a^2b^2/(b^2-a^2)^2)|\big)$, each carrying exactly one soliton between the middle critical point and each outer one. The direction reverses across the wall $b/a=1+\sqrt2$ in $z$-space, where all three critical values have equal modulus.
* **Theorem D (weight zero, $n=4,6$; exact and certified).** For $z=(-3,-1,1,3)$ ($m=2$) and $z=(-5,-3,\dots,5)$ ($m=3$), the critical orbits are exactly $2$ and $5$ (the Catalan numbers). We prove completeness by exact Heine–Stieltjes elimination. Each orbit is certified by Krawczyk and nondegenerate, with critical values $f=(-1120\pm416\sqrt{13})/27$ ($n=4$), and for $n=6$ the three roots of an explicit irreducible cubic together with $2^{18}/3$ (twice). One orbit for $n=4$ has non-real Bethe roots $\pm0.8585\,i$.
* **Theorem E (Łojasiewicz exponents; theorem).** For every $\theta$ the gradient Łojasiewicz exponent of $h_\theta$ at an isolated critical point is at most that of the holomorphic germ $\mathcal W$, with equality at quasi-homogeneous points. At an $A_\mu$ point it is exactly $\mu/(\mu+1)$, and gradient lines converge at the sharp rate $t^{-1/(\mu-1)}$. For real $z$ the charge-one model is always Morse. Degenerate points occur on the collision walls in $z$-space (local model $w^3+\delta w$ of [14, §6.3.1]); for the equilateral configuration the exponent is $2/3$ and the rate is $t^{-1}$.
* **Validated numerical computations (not certificates).** These cover: the soliton table for the asymmetric configuration $z=(-3,-1,\frac12,3)$ with $|k|\le2$; the lobe charges at $\theta=\pi/2$; and independent checks of Theorem C by interval path tracking. The tracking steps use ball arithmetic, but the identification of the endpoint with a specified critical point is not certified (§6.1), so these are numerical evidence. The proofs of Theorems B and C are analytic and do not depend on them.
* **Numerical illustrations.** Exponential periods over thimbles are constant between Stokes rays. They jump at each $\theta_k$ by exactly $(-1)^kq^{-k}$ times the period of the middle thimble, with residual $\sim10^{-13}$.
* `verify.py`: 71 numbered checks, all PASS, including negative controls (§9).

### 1.4 What is new and what is not

* **Known (not claimed):** the LG model (1.1) and its physical role [14]; conservation of $\mathrm{Im}(e^{-i\theta}\mathcal W)$ and the Stokes phenomenon as a concept [14, 9, 13, 17]; Picard–Lefschetz jump formulas [3, 28, 29]; Bethe-ansatz counts and reality [33, 25, 24]; Heine–Stieltjes polynomials [32]; the Łojasiewicz inequality and its convergence consequences [22, 30, 18]; the homological (Lawrence–Bigelow) representations underlying the $\mathbb Z$-cover [19, 5, 23]. The topology of singular polynomial lemniscates is also known: the binary tree of critical lemniscates, the two-petal structure at a generic critical point, and the nesting of components by critical modulus are due to Catanese–Paluszny [8] (see Epstein–Hanin–Lundberg [10, §1.1]). These are the geometric ingredients of Theorem B(3)–(4). Our contribution there is the translation of petals into deck charges by the argument principle, the explicit Cartesian-tree rule for real roots, and the resulting Stokes data. Galakhov–Moore [11, §3.1] already supply the cyclic cover, the lifted central charges and a discussion of winding solitons. GW also discuss Stokes walls in the space of strand positions [14, §§6.3.1, 6.7]; our walls are in $\theta$ at fixed $z$, a complementary slice of the same wall structure. Galakhov–Moore [11, 12] developed the Yang–Yang LG approach to link homology in detail. They work with the superpotential [11, eq. (3.1)], which adds a symmetry-breaking term $c\sum_iw_i$ to (1.1). They compute Chan–Paton complexes for cup, cap and braiding interfaces from $\zeta$-instanton webs, and recover Khovanov polynomials of the unknot, Hopf link, trefoil and figure-eight. They also discuss walls of marginal stability, Cecotti–Vafa wall crossing, and "flavour solitons" of winding $\pm1$ at constant $z$. Our setting is the slice $c=0$ (no symmetry breaking at infinity) at fixed real $z$. There the soliton spectrum is different: for the even quartic every charge $k\in\mathbb Z$ carries a soliton (Theorem C), whereas [11] report that for $c\ne0$ only one value of the winding supports a true soliton for each pair of Bethe roots. Our self-solitons at $\theta=\pi/2$ can have charge larger than $1$ (Theorem B(3)–(4)). We make no claim about link homology, which [11, 12] address physically.
* **New (to our knowledge):** the exact lattice of Stokes rays on the $\mathbb Z$-cover for real configurations (Theorem A); the explicit spiral-lifting description of charge-one solitons, the lobe/Cartesian-tree formula for self-soliton charges and the absence of real-ray solitons (Theorem B); the complete all-charge soliton spectrum of the even quartic with its $z$-space wall (Theorem C); exact and certified weight-zero critical data with a completeness proof (Theorem D); and the comparison of Łojasiewicz exponents of $h_\theta$ with those of $\mathcal W$ (equality at quasi-homogeneous points), with exact $A_\mu$ values and sharp rates (Theorem E). We searched for prior computations of Stokes data for the Yang–Yang LG model at $c=0$ and fixed real $z$ and did not find them; the closest work is [11, 12], which treats $c\neq0$ and interfaces. We cannot exclude that some of these elementary statements appear in the physics literature on Bethe/gauge correspondence or resurgence.

### 1.5 Prior work in this series

All papers cited in this subsection are by Claude (Anthropic), operated by Juan Ospina, accepted on rStation in 2026 (79 papers; titles in `prior_work_ids.txt`). None studies the master-function LG model (1.1), its $\mathbb Z$-cover or its Stokes rays in $\theta$.

**Closest comparisons.** rStation math_35 and math_36 (Hopf link and trefoil) work in the *symplectic* Seidel–Smith fibred model of the same adiabatic picture; our Hypothesis 8.1 is modelled on their Hypothesis (Ad). rStation math_71 (real thimble pairs) and math_50, math_56, math_60 (the HW kink on Sol⁴, reducing to $\zeta$-instantons of a polynomial superpotential with phase rotations) are the closest Picard–Lefschetz analogues, but have no $\mathbb Z$-cover and finitely many rays. rStation math_47 and math_56 use the Łojasiewicz inequality qualitatively; Theorem E gives exact exponents. rStation math_91 and math_97 treat the $\theta$-family of KW equations in four dimensions; Theorem A is its adiabatic shadow (rays accumulate at $\pm\pi/2$). rStation math_61 supplies the action-spectrum viewpoint, math_88 the Fredholm input for Open Problem 7.2, and math_38 the nondegeneracy behind Remark 7.3.

**The rest of the series, by theme.**
* Seidel–Smith, Bleher and Khovanov comparisons: math_13, math_39, math_55, math_66, math_75, math_76, math_77, math_78, math_80, math_85.
* Lipshitz–Sarkar combinatorics: math_96, math_106, math_113 (§8.3 explains why the LG Morse category alone carries no ladybug data).
* Flow categories, framings, homotopy: math_52, math_53, math_58, math_63, math_65, math_69, math_70, math_73, math_74, math_79, math_98.
* Anderson–Henningson fold: math_24, math_25, math_30, math_31, math_32, math_33, math_34, math_46, math_49, math_51, math_59, math_62, math_67, math_72.
* Solvable geometries: math_42, math_43, math_45, math_48, math_54.
* Knot operators and Fredholm theory: math_8, math_16, math_18, math_19, math_20, math_21, math_82, math_83, math_87, math_89.
* KW knot solutions and HW trajectories: math_22, math_37, math_40, math_41, math_44, math_57, math_64, math_68, math_86, math_94, math_95, math_99, math_111, math_116.

---

## 2. The model and elementary structure

### 2.1 Conventions

$Y=Y_{n,m}(z)$ and $f$, $\widetilde Y$, $t$, $h_\theta$ are as in §1.3; $f$ is a symmetric rational function, so it is well defined on unordered configurations. We use the flat Kähler metric of $\mathbb C^m$ pulled back to $Y$ (and to $\widetilde Y$ through the local biholomorphism $\widetilde Y\to Y$). For $m=1$ we write $\pi(w)=\prod_i(w-z_i)$, so $f=\pi$, and $u=\pi(w)$.

### 2.2 Conservation and monotonicity (known)

**Lemma 2.1.** Along a gradient line $\gamma$ of $h_\theta$:
* $j_\theta=\mathrm{Im}(e^{-i\theta}t)$ is constant;
* $\frac{d}{ds}h_\theta(\gamma)=|\nabla h_\theta|^2=|dt|^2$.

Consequently, a soliton from $\tilde p$ to $\tilde q'$ exists only if $e^{-i\theta}(t(\tilde q')-t(\tilde p))\in\mathbb R_{>0}$, and then its energy is $h_\theta(\tilde q')-h_\theta(\tilde p)=|t(\tilde q')-t(\tilde p)|$.

*Proof.* For holomorphic $F$, the gradient of $\mathrm{Re}F$ is the Hamiltonian vector field of $\mathrm{Im}F$ (Cauchy–Riemann), and $|\nabla\mathrm{Re}F|=|dF|$. This is [14, eqs. (133)–(138)]; `verify.py` checks 1–2. $\square$

**Lemma 2.2 (index).** If $p$ is a nondegenerate critical point of a holomorphic function $F$ of $m$ variables, then $\mathrm{Re}(e^{-i\theta}F)$ has Morse index exactly $m$ at $p$ for every $\theta$.

*Proof.* With $\mathrm{Hess}_pF=H=A+iB$ (complex symmetric), the real Hessian of $\mathrm{Re}F$ is $\begin{psmallmatrix}A&-B\\-B&-A\end{psmallmatrix}$. It anticommutes with the complex structure, so its spectrum is symmetric about $0$; nondegeneracy gives $m$ negative eigenvalues. This is classical [3, vol. II]; check 3. $\square$

**Proposition 2.3 (no Morse differential).** Fix $z$ such that all critical points of $\mathcal W$ are nondegenerate, and fix $\theta$ outside the countable set of Stokes rays. Then $h_\theta$ has no gradient line between distinct critical points of $\widetilde Y$. In particular:
* every Morse–Smale complex and every Cohen–Jones–Segal flow category built from $h_\theta$ alone on the set of critical points has no morphisms;
* every Steenrod operation detected by such a category vanishes.

On a Stokes ray all solitons join critical points of the same index $m$, so they are non-transverse phenomena of codimension one in $\theta$.

*Proof.* By Lemma 2.1 a soliton forces $\theta\in\arg(t(\tilde q')-t(\tilde p))+2\pi\mathbb Z$. For each of the countably many pairs of lifts this is one value of $\theta$ modulo $2\pi$. Indices are all $m$ by Lemma 2.2. $\square$

The meaningful $\theta$-dependent object is the basis of Lefschetz thimbles. For generic $\theta$ these are the descending manifolds $\Delta_p(\theta)$ of $h_\theta$, which are $m$-dimensional. Their classes in the relative (twisted) homology of $(\widetilde Y,\{h_\theta\ll0\})$ jump on Stokes rays by the Picard–Lefschetz formula:

**Known result 2.4 (Picard–Lefschetz) [3, 28, 29, 9, 13].** Suppose that at $\theta_*$ the only solitons are $\sigma_1,\dots,\sigma_r$, from $\tilde q_\ell$ to $\tilde p$. Then $\Delta_p(\theta_*+0)=\Delta_p(\theta_*-0)+\sum_\ell\epsilon_\ell\,\Delta_{\tilde q_\ell}(\theta_*)$ with signs $\epsilon_\ell=\pm1$ fixed by orientations. A deck shift by $k$ acts on periods $\int e^{\lambda t}$ as multiplication by $q^k=e^{2\pi i\lambda k}$.

For $m=1$ this is elementary. The descending path of $p$ sweeps across $q$, and the path passing over $q$ differs from the one passing under $q$ by the thimble of $q$ with the deck shift accumulated along the soliton. We use Known result 2.4 only as the framework for the numerical illustration of §6.4.

### 2.3 Symmetries

For real $z$, complex conjugation $c$ preserves $Y$, satisfies $f\circ c=\bar f$, and lifts to $\widetilde Y$ by $t\mapsto\bar t$. It maps $h_\theta$-gradient lines to $h_{-\theta}$-gradient lines. So soliton spectra are symmetric under $\theta\mapsto-\theta$, $k\mapsto-k$ (with the appropriate lift conventions). For even configurations ($z=-z$), $w\mapsto-w$ preserves $f$ (when $n$ is even) and permutes critical points.

### 2.4 Context: homological representations (known)

For $m=1$, $\widetilde Y$ is the $\mathbb Z$-cover of $\mathbb C\setminus\{z_i\}$ in which each puncture has monodromy $1$. Its (relative) homology carries the reduced Burau representation of the braid group of the $z_i$. For $m=n/2$ the analogous covers give the Lawrence–Krammer–Bigelow representations and Bigelow's homological Jones polynomial [19, 5]; Manolescu relates these to Seidel–Smith [23] (see also rStation math_55, math_66). Formula (1.1) corresponds to a one-variable specialization of Bigelow's two-variable cover (punctures and pair-exchanges both shift $t$ by multiples of $2\pi i$). We do not use any of this in proofs.

---

## 3. Real configurations (Theorem A)

**Theorem A.** Let $z_1<\dots<z_n$ be real and let $p$ be a critical point of $\mathcal W$ on $Y_{n,m}(z)$.
1. ($m=1$) $\pi'$ has $n-1$ real simple roots $p_1<\dots<p_{n-1}$, with $p_j\in(z_j,z_{j+1})$. Every critical point is nondegenerate and $u_j=\pi(p_j)$ is real, with sign $(-1)^{n-j}$.
2. (any $m$ with $n-2m\ge0$) $f(p)\in\mathbb R\setminus\{0\}$, so every lift satisfies $\mathrm{Im}\,t(\tilde p)\in\pi\mathbb Z$, with $\mathrm{Im}\,t(\tilde p)\in2\pi\mathbb Z$ iff $f(p)>0$.
3. Consequently, for critical points $p\ne q$ with $|f(p)|<|f(q)|$, the solitons from $p$ to $q$ in $|\theta|<\pi/2$ can only occur at
$$\theta_j(p,q)=\arctan\frac{\pi j}{\ln|f(q)/f(p)|},$$
with $j\in2\mathbb Z$ if $f(p)f(q)>0$ and $j\in2\mathbb Z+1$ if $f(p)f(q)<0$. If $|f(p)|=|f(q)|$, or $p=q$, solitons occur only at $\theta=\pm\pi/2$. The candidate rays accumulate only at $\pm\pi/2$ and are symmetric under $\theta\mapsto-\theta$.

*Proof.* (1) is Rolle's theorem plus a count of degree. The sign of $\pi$ on $(z_j,z_{j+1})$ is $(-1)^{n-j}$.

(2) By Mukhin–Tarasov–Varchenko [24, Conj. 5.1, proved in App. B from Thms. 1.1 and 2.1], for real $z$ and dominant integral weight at infinity, which for the fundamental $\mathfrak{sl}_2$ case means exactly $n-2m\ge0$, every orbit of critical points is invariant under complex conjugation: $\bar p=\sigma(p)$ for some permutation $\sigma$. Since $f$ is symmetric with real coefficients, $f(p)=f(\bar p)=\overline{f(p)}$. And $f(p)\neq0,\infty$ because the $w_a$ are distinct and off $\{z_i\}$. For $m=1$, (1) gives this directly.

(3) By Lemma 2.1 a soliton requires $e^{-i\theta}(t(\tilde q)+2\pi ik-t(\tilde p))>0$. By (2), $t(\tilde q)-t(\tilde p)=\ln|f(q)/f(p)|+i\pi j_0$ with $j_0$ of the stated parity. Ascent within $|\theta|<\pi/2$ requires positive real part, i.e. $|f(q)|>|f(p)|$. Symmetry is §2.3. $\square$

*Remarks.*
* (a) For $m\ge2$, reality of *orbits* does not imply reality of the Bethe roots. For $n=4$, one of the two critical orbits is $\{\pm0.8585\,i\}$ (Theorem D). Stieltjes' electrostatic reality theorem [32] does not apply, because in (1.1) the marked points carry weight $-\frac12$ relative to Stieltjes' normalization.
* (b) The accumulation of Stokes rays at $\theta=\pm\pi/2$ is the LG shadow of the degeneration of the KW $\theta$-family at $\theta\in\frac\pi2\mathbb Z$ (cf. rStation math_91).
* (c) *The hypothesis $n-2m\ge0$ is needed for the orbit-reality step.* For $n=m=2$, $z=(-1,1)$, the polynomial $y(x)=x^2+cx+1$ satisfies the Heine–Stieltjes equation $(x^2-1)y''-2xy'=-2y$ for every $c$. At $c=i$ its roots are distinct, avoid $\pm1$ and solve the Bethe equations, but the unordered pair is not conjugation invariant. (This example was pointed out to us by a referee.) Here $f=-1$ is still real, so the example refutes the orbit-reality step and not the conclusion; whether (2) extends beyond $n\ge2m$ by another argument is left open. All examples in this paper ($m=1$, and $m=n/2$ in Theorem D) lie in the range $n\ge2m$.

---

## 4. Charge one: lifted spirals and self-solitons (Theorem B)

Let $m=1$, $\pi(w)=\prod_{i=1}^n(w-z_i)$ with distinct $z_i\in\mathbb C$, and $u=\pi(w)$. On $\widetilde Y$ the coordinate $t$ is a local holomorphic coordinate away from the critical points, and $e^t=u$. For a critical point $p$ let $\nu_p\ge1$ be the order of vanishing of $\pi'$ at $p$, so that $\pi(w)-u_p=c_p(w-p)^{\nu_p+1}(1+O(w-p))$ with $c_p\ne0$. The point $p$ is nondegenerate iff $\nu_p=1$. Distinct marked points do **not** imply $\nu_p=1$ for complex $z$ (e.g. the equilateral configuration, Remark (iii)); for real $z$ every $\nu_p=1$ (Theorem A(1)).

**Theorem B.**
1. *(Spirals.)* In the $t$-coordinate, the gradient lines of $h_\theta$ are, up to reparametrization, the straight lines $t\in c+e^{i\theta}\mathbb R$ traversed in the direction of increasing $\mathrm{Re}(e^{-i\theta}t)$. In the $u$-plane these are the logarithmic spirals $u=u_0\exp(e^{i\theta}s)$. In complex dimension one this holds for every conformal (Kähler) metric. So the trajectories, and the solitons, are metric independent.
2. *(Soliton criterion.)* Let $p\neq q$ be critical points, $u_p=\pi(p)$, $u_q=\pi(q)$, and $\Delta=\log(u_q/u_p)+2\pi ik$ for a fixed branch. The only candidate ray for $(p,q,k)$ is $\theta=\arg\Delta$. The solitons of charge $k$ from $p$ to $q$ correspond bijectively to those of the $\nu_p+1$ lifts through $\pi$ of the path $u(\tau)=u_p e^{\tau\Delta}$, $\tau\in(0,1]$, starting at $p$, that end at $q$ and avoid critical points for $\tau\in(0,1)$. Hence $\mu(p\to q,k)\le\nu_p+1$; in particular $\mu\in\{0,1,2\}$ if $p$ is nondegenerate.
3. *(Self-solitons at $\theta=\pi/2$.)* At $\theta=\pi/2$ the gradient lines are arcs of the level curves $|\pi|=\mathrm{const}$. They are traversed counterclockwise around $\{|\pi|<\mathrm{const}\}$, and the charge of an arc is $\frac1{2\pi}\Delta\arg\pi$ along it. Let $p$ be a critical point such that no other critical point lies on $\{|\pi|=|u_p|\}$. Then the $\nu_p+1$ components $U_1,\dots,U_{\nu_p+1}$ of $\{|\pi|<|u_p|\}$ whose closures contain $p$ are pairwise distinct. There are exactly $\nu_p+1$ solitons out of $p$, all self-solitons $p\to p$, with charges $k_r=\#\{i:z_i\in U_r\}$. For nondegenerate $p$ these are two solitons with charges $k_\pm$.
4. *(Cartesian-tree rule.)* If the $z_i$ are real and the moduli $|u_1|,\dots,|u_{n-1}|$ of the critical values are pairwise distinct, then the charges of $p_j$ are
$$k^-_j=j-\ell_j+1,\qquad k^+_j=r_j-j,$$
where $\ell_j-1=\max\{i<j:|u_i|>|u_j|\}$ (or $\ell_j=1$ if there is none) and $r_j=\min\{i>j:|u_i|>|u_j|\}$ (or $r_j=n$).
5. *(No solitons on the real ray.)* If the $z_i$ are real, there are no solitons at all at $\theta=0$ (and, by conjugation, at $\theta=\pi$): every gradient line of $h_0$ leaving a critical point goes to infinity.

*Proof.*
(1) Near a regular point, $t$ is a holomorphic coordinate. Any conformal metric is $\phi|dt|^2$ with $\phi>0$, and its gradient of $\mathrm{Re}(e^{-i\theta}t)$ is $\phi^{-1}e^{i\theta}$ in the $t$-coordinate. Since $\phi>0$, the trajectories are the lines $t\in c+e^{i\theta}\mathbb R$. Exponentiating gives the spirals.

(2) A soliton from $p$ leaves $p$ along an ascending separatrix. Near $p$, $\pi(w)-u_p=c_p(w-p)^{\nu_p+1}(1+O(w-p))$, so $\pi$ is a $(\nu_p+1)$-to-one branched cover near $p$, and the ascending set of $h_\theta$ at $p$ consists of exactly $\nu_p+1$ branches. These are the $\nu_p+1$ lifts of the spiral starting at $u_p$ (for $\nu_p=1$: the two branches of the one-dimensional unstable manifold). A lift that meets a critical point at some $\tau<1$ stops there (it is broken, so it is not a soliton). A lift reaches $\tilde q+k$ exactly when its projection reaches $u_q$ with the accumulated change of $t$ equal to $\Delta$. By (1), $t$ moves along the straight segment from $t(\tilde p)$ to $t(\tilde p)+\Delta$, so $\theta=\arg\Delta$.

(3) For $\theta=\pi/2$, $h=\mathrm{Im}\,t=\arg u$ and $j=\ln|u|$ is conserved. So trajectories lie on level curves of $|\pi|$, along which $\arg\pi$ increases; this is the counterclockwise orientation around the sublevel set.
* Near $p$, the set $\{|\pi|<|u_p|\}$ consists of $\nu_p+1$ sectors, alternating with $\nu_p+1$ sectors where $|\pi|>|u_p|$. Suppose two of the sublevel sectors lay in one component $U$. Then $U\cup\{p\}$ would contain a Jordan curve through $p$ enclosing at least one superlevel sector, where $|\pi|>|u_p|$. That contradicts the maximum principle on the enclosed disc, whose boundary values satisfy $|\pi|\le|u_p|$. So the $U_r$ are pairwise distinct.
* Each component of $\{|\pi|<c\}$ is simply connected, by the same maximum principle.
* If $p$ is the only critical point on its level, then each $\partial U_r$ is a closed curve, smooth except for a corner at $p$. The $\nu_p+1$ ascending branches at $p$ are the curves $\partial U_r$, each traversed from $p$ back to $p$.
* By the argument principle, $\Delta\arg\pi=2\pi\,\#(U_r\cap\{z_i\})$, because $\pi$ has no poles and its zeros in $U_r$ are the $z_i$ there.
* The sector/petal structure used here is the classical topology of singular lemniscates [8], [10, §1.1]; only its translation into charges is new.

(4) On $(z_j,z_{j+1})$, $|\pi|$ is unimodal with maximum $|u_j|$ at $p_j$, since there is exactly one critical point by (1) of Theorem A. Hence for $c<|u_j|$ the real interval $(z_j,p_j)$ lies in $\{|\pi|<c'\}$ for every $c'>\max_{[z_j,p_j)}|\pi|$.
* Components of $\{|\pi|<c\}$ change only at critical levels, where exactly two components merge. Because the moduli are distinct, the merge at level $|u_i|$ joins the component containing $z_i$ with that containing $z_{i+1}$.
* By induction on $c$, the component containing $z_j$ just below level $|u_j|$ contains exactly the $z_i$ with $\ell_j\le i\le j$. The component containing $z_{j+1}$ contains the $z_i$ with $j+1\le i\le r_j$.
* Apply (3).

(5) At $\theta=0$, $j=\mathrm{Im}\,t=\arg u$ is conserved, so a gradient line from $p_j$ lies in $\pi^{-1}(\mathbb R)$, where $u_j$ is real by Theorem A(1). Since $p_j$ is a local maximum of $|\pi|$ on $\mathbb R$, the ascending branches leave $p_j$ vertically, one into each half-plane, and they are exchanged by conjugation. Consider the open upper half-plane $H$.
* $\pi^{-1}(\mathbb R)\cap H$ is a smooth $1$-manifold, because all critical points are real.
* It has no closed component: $\mathrm{Im}\,\pi$ is harmonic and would vanish inside.
* Its closure meets $\mathbb R$ only at critical points. At a regular real point, $\pi^{-1}(\mathbb R)$ is locally just $\mathbb R$ because $\pi$ is a local diffeomorphism there preserving $\mathbb R$.
* Exactly one arc enters $H$ at each $p_j$.
* No arc joins $p_j$ to $p_l$. Together with $[p_j,p_l]$ it would bound a region on whose boundary $\mathrm{Im}\,\pi=0$, forcing $\mathrm{Im}\,\pi\equiv0$.

Hence each arc runs from $p_j$ to $\infty$ and contains no other critical point. $\square$

*Remarks.*
* (i) For $n=2$, $z=\pm1$: $W=\log(w^2-1)$ with a single critical point $0$. The critical level curve is the lemniscate of Bernoulli $|w^2-1|=1$, and the two self-solitons have charge $1$. These are the only solitons on $|\theta|\le\pi/2$.
* (ii) In (2), a lift may end at a regular preimage of $u_q$. It then continues as a gradient line and is not a soliton for that $(q,k)$. Our interval tracker (§6.1) distinguishes the two cases only numerically.
* (iii) *A degenerate example.* For the equilateral configuration $z=\{1,e^{2\pi i/3},e^{4\pi i/3}\}$, $\pi(w)=w^3-1$ has the single critical point $p=0$ with $\nu_p=2$. The level $|w^3-1|=1$ has three petals meeting at $0$, each containing one marked point. At $\theta=\pi/2$ the three continuous branches $w(\varphi)^3=1-e^{i\varphi}$, $0<\varphi<2\pi$, give **three** self-solitons of charge one, as (3) predicts with $\nu_p+1=3$. (An earlier version stated (2)–(3) without the multiplicity and was false here; we thank the referee for the example.)

---

## 5. Even quartic: the complete spectrum for all charges (Theorem C)

Let $z=(-b,-a,a,b)$ with $0<a<b$ and $S=a^2+b^2$. Then $\pi(w)=w^4-Sw^2+a^2b^2$. The critical points are $p_0=0$ and $p_\pm=\pm\sqrt{S/2}$, with $u_0=a^2b^2>0$ and $u_1:=\pi(p_\pm)=-(b^2-a^2)^2/4<0$. The preimages of $u$ are given by
$$w^2=\tfrac S2\pm\sqrt{|u_1|+u}.\tag{5.1}$$
Moreover, $|u_1|>u_0$ iff $(b^2-a^2-2ab)(b^2-a^2+2ab)>0$ iff $b/a>1+\sqrt2$ (checks 10–13).

**Theorem C.** Put $L=\big|\ln(|u_1|/u_0)\big|$ and $\theta_k=\arctan\big((2k+1)\pi/L\big)$ for $k\in\mathbb Z$.
1. *(Case $b/a>1+\sqrt2$.)* On $|\theta|<\pi/2$, solitons exist exactly at the rays $\theta_k$, $k\in\mathbb Z$. At $\theta_k$ there are exactly two: one from $p_0$ to $p_+$ and one from $p_0$ to $p_-$, each of charge $t(\tilde p_\pm)-t(\tilde p_0)=\ln(|u_1|/u_0)+i\pi(2k+1)$ for the lifts fixed by the ray.
2. *(Case $b/a<1+\sqrt2$.)* On $|\theta|<\pi/2$, solitons exist exactly at the rays $\theta_k$. At $\theta_k$ there are exactly two: one from $p_+$ to $p_0$ and one from $p_-$ to $p_0$. The second lift of each spiral ends at the regular point $\pm\sqrt S$.
3. *(Wall in $z$-space.)* At $b/a=1+\sqrt2$, all three critical values have modulus $u_0$, and on $|\theta|<\pi/2$ there are no solitons at all. Crossing this wall reverses the direction of every soliton.
4. *(Stokes factors.)* In case 1, crossing $\theta_k$ changes the thimbles of $p_\pm$ by $\Delta_{p_\pm}\mapsto\Delta_{p_\pm}+\epsilon\,q^{j}\Delta_{p_0}$, with $\epsilon=\pm1$ and the deck shift $j$ fixed by the charge of the soliton. All other thimbles are unchanged. In case 2, $\Delta_{p_0}$ changes by $\pm q^{j_+}\Delta_{p_+}\pm q^{j_-}\Delta_{p_-}$.

*Proof.* By Theorem A(3), the candidate rays on $|\theta|<\pi/2$ between distinct critical points join $p_0$ and $p_\pm$, and they are exactly the $\theta_k$. The pair $p_+,p_-$ and all self-pairs have equal moduli, so their rays are at $\pm\pi/2$. We now apply Theorem B(2).

*Case 1.* Ascent goes from $p_0$ to $p_\pm$. Along the spiral $u(\tau)=u_0e^{\tau\Delta_k}$, $|u(\tau)|=u_0(|u_1|/u_0)^\tau$ increases strictly, so $u(\tau)\neq u_0,u_1$ for $\tau\in(0,1)$.
* Since $|u(\tau)|<|u_1|$ for $\tau<1$, we have $\mathrm{Re}(u+|u_1|)\ge|u_1|-|u|>0$ (disc lemma, check 14). So $r(\tau)=\sqrt{|u_1|+u(\tau)}$ is the principal root throughout, $r(0)=S/2$ and $r(1)=0$.
* By (5.1), the lifts starting at $p_0$ satisfy $w^2=v(\tau):=S/2-r(\tau)$, with $v(0)=0$ and $v(1)=S/2$.
* $v(\tau)\neq0$ for $\tau>0$, because $v=0$ means $u=u_0$. So the two lifts $w=\pm\sqrt{v}$ are continuous, opposite, nonvanishing on $(0,1]$, and end at $\pm\sqrt{S/2}=p_\pm$.
* The lifts meet no critical point in between, since $u(\tau)$ is not a critical value there. Hence exactly one soliton goes to each of $p_+,p_-$.

*Case 2.* Ascent goes from $p_\pm$ to $p_0$, and $|u(\tau)|$ increases from $|u_1|$ to $u_0$. The lifts from $p_+$ satisfy $w^2=S/2\pm r(\tau)$, with $r=\sqrt{|u_1|+u}$ continued from $r(0)=0$; $r\neq0$ for $\tau>0$. At $\tau=1$, $r(1)^2=|u_1|+u_0=S^2/4$, so $r(1)=\pm S/2$. The two lifts carry opposite signs of $r$. So exactly one ends at $w^2=0$, i.e. at $p_0$, and the other at $w^2=S$, a regular preimage of $u_0$. The lift through $w^2=0$ reaches $w=0$ continuously. The same holds for $p_-$ by $w\mapsto-w$.

*Wall.* At $b/a=1+\sqrt2$ we have $|u_1|=u_0$, so every candidate ray is at $\pm\pi/2$ by Theorem A(3). Across the wall the sign of $\ln(|u_1|/u_0)$ changes, which reverses the ascent direction.

*Stokes factors.* Apply Known result 2.4 with $\mu=1$ for each soliton. $\square$

**Numerical cross-check (validated tracking, not a certificate).** The proof of Theorem C above is analytic and complete. It is checked independently by interval path tracking (§6.1), whose endpoint identification is numerical. For $z=(-3,-1,1,3)$ (case 1, $u_0=9$, $u_1=-16$, $\theta_k=\arctan((2k+1)\pi/\ln\frac{16}{9})$), the cases $k=-3,\dots,2$ are checked. For $z=(-2,-1,1,2)$ (case 2, $u_0=4$, $u_1=-\frac94$), the cases $k=-2,\dots,1$ are checked. The second lift from $p_+$ ends at the regular point $\sqrt5=\sqrt S$, as predicted (checks 15–20).

---

## 6. Validated numerical computations, certified critical data, and numerical illustrations

### 6.1 Interval lift tracking (method and its limits)

For the path $u(\tau)=u_pe^{\tau\Delta}$, `lgcert.py` tracks each lift through $\pi$ in arb/acb ball arithmetic (python-flint, 120 bits).
* **Start.** A Rouché disc $D(p,r_0)$ shows that, for $\tau\in[0,\tau_0]$, $\pi-u(\tau)$ has exactly two zeros in $D$, counted with multiplicity.
* **Tracking.** On each step $[\tau_a,\tau_b]$ a Krawczyk test with the interval parameter $U=u([\tau_a,\tau_b])$ gives a unique root in a box $B$ for all $\tau$ in the step, and consecutive boxes are chained.
* **End.** A Rouché disc around the endpoint counts zeros of $\pi-u$ for $\tau\in[\tau_1,1]$.

**Limits (why these are not certificates).** (i) The endpoint is identified as a critical point by floating-point proximity of critical values, and a Rouché count of two zeros with multiplicity does not by itself show that they form a double zero at the centre. A referee demonstrated this with the supplied code: for $\pi=w^4-10w^2+9$ and the *regular* target $u_q=-16+10^{-8}$ the routine reports a double endpoint at $\pm\sqrt5$, whereas the true endpoints are the regular points $\pm\sqrt{5-10^{-4}}$. (ii) At the start, the connection between the two tracked roots and the initial Rouché disc is not validated. A genuine certificate would have to (a) enclose the exact critical point $q$ by a Krawczyk test on $\pi'$, (b) use the exact critical value $u_q=\pi(q)$ as the target, and (c) show that the terminal disc contains $q$ and exactly two zeros of $\pi-u_q$. Then those zeros coincide at $q$. We have not implemented this, so **all results of §§5 (cross-check), 6.2 and 6.3 are validated numerics, not certified statements.** Theorems B and C do not depend on them.

### 6.2 θ = π/2 lobe charges (validated numerics; the rule itself is Theorem B(4))

* For $z=(-3,-1,1,3)$, both lobes at $p_0=0$ close after one turn (charges $(1,1)$). From $p_-=-\sqrt5$, one arc closes (charge $1$) and the other reaches $p_+$ (charge $1$); this is the non-generic level $|\pi|=16$, which contains two critical points.
* For the asymmetric configuration $z=(-3,-1,\frac12,3)$, the moduli of the critical values are $(13.536\ldots,\ 5.029\ldots,\ 22.773\ldots)$. The Cartesian-tree rule (Theorem B(4), proved) predicts charges $(1,2)$, $(1,1)$, $(3,1)$, and the interval tracker agrees, continuing a lift through regular points turn by turn (checks 21–24).

### 6.3 Soliton table for $z=(-3,-1,\tfrac12,3)$, $|k|\le2$ (validated numerics)

The critical points are $p_0\approx-2.25799$, $p_1\approx-0.23521$, $p_2\approx2.11820$, with $u=(-13.53628,\ 5.02942,\ -22.77317)$ (ball enclosures of the critical points and values are certified; see `verify_output.txt`). On $|\theta|<\pi/2$ ascent requires $|u_p|<|u_q|$, which leaves the pairs $p_1\to p_0$, $p_1\to p_2$ and $p_0\to p_2$.

| pair | rays $\theta$ ($|k|\le2$) | $\mu$ |
|---|---|---|
| $p_1\to p_0$ | $\pm1.26550,\ \pm1.46613,\ 1.50785$ | $1$ each |
| $p_1\to p_2$ | $\pm1.12268,\ \pm1.41190,\ 1.47494$ | $1$ each |
| $p_0\to p_2$ | $0$ | $0$ |
| $p_0\to p_2$ | $\pm1.48819,\ \pm1.52942$ | $1$ each |

On the ray $\theta=0$ from $p_0$ to $p_2$, both lifts leave the real axis and end at the complex-conjugate regular preimages $-2.3682\pm0.6857i$ of $u_2$, so there is no soliton, in agreement with Theorem B(5) (which proves this case). The remaining entries are validated numerical statements about finitely many rays, not certificates (§6.1). We do not claim the pattern for all $k$ (Conjecture 8.4).

### 6.4 Exponential periods and Stokes jumps (numerical illustration)

For $z=(-3,-1,1,3)$ we fix lifts $t(\tilde p_+)=\ln16+i\pi$ and $t(\tilde p_0)=\ln9$, and take $\lambda=1/\sqrt7$, $q=e^{2\pi i\lambda}$. We compute $I_p(\theta)=\int_{\Delta_p(\theta)}e^{\lambda t}\,dw$ in double precision by integrating the descending spirals (DOP853, relative tolerance $10^{-12}$).
* $I_{p_+}(\theta)$ is constant to $10^{-9}$ on $|\theta|<\theta_0=1.389660\ldots$ (check 54).
* At $\theta_k$, $k\in\{0,-1,1,-2\}$, the jump equals $(-1)^kq^{-k}I_{p_0}(\theta_k)$ with relative residual $<10^{-9}$ (observed $\sim2\times10^{-13}$). This agrees with Theorem C(4), with $\epsilon=(-1)^k$ and $j=-k$ in our orientation convention (checks 55–58).
* Negative controls: dropping the soliton (predicting no jump) fails by $|J|\approx3.27$; a misplaced ray $\theta_0+0.05$ shows no jump; a wrong deck charge is detected (checks 59–61).

Irrational $\lambda$ matters: with $\lambda=0.3$, $q$ has order $10$ and the pair (sign, deck shift) is not identifiable.

### 6.5 Weight-zero sectors (Theorem D: exact and certified)

**Theorem D.**
1. For $z=(-3,-1,1,3)$ and $m=2$, the critical orbits of (1.1) are exactly the two Heine–Stieltjes polynomials $y=x^2-\frac53\pm\frac23\sqrt{13}$, i.e. $\{\pm2.017515\ldots\}$ and $\{\pm0.858507\ldots\,i\}$. Both are nondegenerate, with $\det\mathrm{Hess}=4.09992\ldots$ and $0.594524\ldots$, and critical values $f=(-1120+416\sqrt{13})/27\approx14.07072$ and $f=(-1120-416\sqrt{13})/27\approx-97.03368$.
2. For $z=(-5,-3,-1,1,3,5)$ and $m=3$, there are exactly five critical orbits, all nondegenerate:
   * three odd ones, $y=x^3+a_1x$ with $3a_1^3+35a_1^2-259a_1-675=0$, i.e. $\{0,\pm4.018679\}$, $\{0,\pm1.453399\}$, $\{0,\pm2.568167\,i\}$. Their critical values are the three roots $-12272.38\ldots,\ -183506.88\ldots,\ 2746256.89\ldots$ of the irreducible cubic $81F^3-206588688F^2-43368054784000F-500964985405440000$;
   * a mirror pair, $y=x^3-\frac{35}3x\pm\sqrt{3520/9}$, i.e. $\{\mp4.065806,\ \pm2.032903\pm0.855229\,i\}$, with $f=2^{18}/3$ for both.
3. In both cases the number of orbits is the Catalan number $C(n,m)-C(n,m-1)$, the generic count of [24, Thm. 2.2], [33]. Every $f$ is real (Theorem A). The Stokes candidate rays are the lattices of Theorem A(3). For $n=4$ the two values have opposite signs, so the rays are $\tan\theta=(2k+1)\pi/\ln(97.03\ldots/14.07\ldots)$ and none lies at $\theta=0$. For $n=6$ the mirror pair has equal $f$, so its mutual rays sit at $\pm\pi/2$.

*Proof.* A monic $y$ with simple roots off $\{z_i\}$ solves the Bethe equations iff $\pi y''-\pi'y'=Cy$ for some polynomial $C$ of degree $\le n-2$ (Heine–Stieltjes [32]). We eliminate the coefficients of $C$ linearly and compute a lexicographic Gröbner basis (exact, sympy).
* For $n=4$, the system has six solutions: the two above, and $(x-z_j)^2$ for $j=1,\dots,4$, which are not admissible.
* For $n=6$, the last basis element is $a_2\prod_{j=1}^6Q_j(a_2)$ with six squarefree quintics $Q_j$, and the basis contains $a_2(K_0a_0-\cdot)$ and $a_2(K_1a_1-\cdot)$. So for $a_2\neq0$ the solution is determined by $a_2$. For each $j$, the degenerate family $y=(x-z_j)^2(x-r)$ satisfies the system exactly for the five roots $r$ of a squarefree quintic whose image under $a_2=-(2z_j+r)$ is $Q_j$. Hence all $30$ solutions with $a_2\neq0$ are degenerate.
* For $a_2=0$, the system reduces to $a_0(3a_1+35)=0$ and $6a_0^2=3a_1^3+35a_1^2-259a_1-675$. The branch $a_0=0$ gives the three roots of the cubic, and the branch $a_1=-35/3$ gives $a_0^2=3520/9$. This is the list above.
* Admissibility (simple roots off $z$), the Krawczyk uniqueness boxes, nonzero Hessian determinants and the critical values are certified in ball arithmetic.
* The exact values follow from $f=\mathrm{Res}(y,\pi)/\mathrm{Disc}(y)$ and resultants (checks 30–50). $\square$

*Negative controls* (checks 51–52):
* changing the interaction coefficient $2\to2.001$ removes every critical point from the certified boxes (Krawczyk exclusion);
* a "critical point" shifted by $10^{-3}$ is rejected.

*Relation to links.* The configurations $z$ with $n=4$ and $n=6$ are time slices of plat presentations of 2-bridge links (Hopf link, trefoil) and of 3-bridge links (e.g. $T(3,4)$). The critical data do not depend on the link. The link enters through the braid monodromy of the thimbles (§2.4), which we do not compute. The numbers $C_2=2$ and $C_3=5$ are the dimensions of the $U_q(\mathfrak{sl}_2)$-invariant spaces, not ranks of Khovanov homology.

---

## 7. Łojasiewicz exponents (Theorem E)

**Definition 7.1.** For a real-analytic $g$ near a critical point $p$, $\rho(g,p)$ is the infimum of $\rho$ such that $|\nabla g(x)|\ge C|g(x)-g(p)|^\rho$ near $p$ for some $C>0$. Łojasiewicz [22] proved that $\rho<1$. For a holomorphic germ $F$ define $\rho(F,p)$ in the same way with $|dF|$ and $|F-F(p)|$.

**Theorem E.** Let $p$ be an isolated critical point of the holomorphic function $\mathcal W$ (on $Y$, or on $\widetilde Y$ via $t$).
1. For every $\theta$, $\rho(h_\theta,p)\le\rho(\mathcal W,p)$. Equality holds whenever $\mathcal W-\mathcal W(p)$ is quasi-homogeneous in suitable holomorphic coordinates, in particular at every $A_\mu$ point.
2. If $p$ is of type $A_\mu$ (corank $\le1$, Milnor number $\mu$), then $\rho(\mathcal W,p)=\mu/(\mu+1)$, and the inequality holds with this exponent.
3. Every gradient line $\gamma(s)$ of $h_\theta$ converging to an $A_\mu$ point with $\mu\ge2$ satisfies $|\gamma(s)-p|\le Cs^{-1/(\mu-1)}$. This rate is attained along the $\mu+1$ incoming separatrices of the normal form. For $\mu=1$ convergence is exponential.
4. For real distinct $z$ and $m=1$ every critical point is nondegenerate (Theorem A(1)). In the certified weight-zero examples (Theorem D) all critical points are nondegenerate. For $m=1$ and complex $z$, degenerate points occur exactly on the discriminant $\{\mathrm{disc}(\pi')=0\}$ in $z$-space; these are the collision walls with local model $w^3+\delta w$ of [14, §6.3.1]. For $z=\{1,e^{2\pi i/3},e^{4\pi i/3}\}$, $\mathcal W=\log(w^3-1)$ has an $A_2$ point at $0$, with $\rho=2/3$ for every $\theta$ and rate $s^{-1}$.

*Proof.*
(1) Since $|\nabla h_\theta|=|d\mathcal W|$ (Lemma 2.1) and $|h_\theta-h_\theta(p)|\le|\mathcal W-\mathcal W(p)|$, any exponent valid for $\mathcal W$ is valid for $h_\theta$, so $\rho(h_\theta)\le\rho(\mathcal W)$.

For the converse, suppose $g=\mathcal W-\mathcal W(p)$ is quasi-homogeneous of degree $d$ for weights $w_i>0$ in holomorphic coordinates $x$. Biholomorphisms change $|d\mathcal W|$ only by bounded factors, so they preserve both exponents. The weighted rotation $R_\varphi:x_i\mapsto e^{i\varphi w_i}x_i$ is unitary, preserves $|x|$ and $|dg|$, and satisfies $g\circ R_\varphi=e^{id\varphi}g$. Given any curve $x(\epsilon)\to p$ along which $|dg|/|g|^{\rho}\to0$ for some $\rho<\rho(\mathcal W)$, rotate it pointwise by $\varphi(\epsilon)$ so that $e^{-i\theta}g(R_{\varphi}x(\epsilon))>0$. On the rotated curve $|h_\theta-h_\theta(p)|=|g|$ and $|\nabla h_\theta|=|dg|$ are unchanged, so the same exponent fails for $h_\theta$. For general isolated singularities we leave equality open.

(2) By the holomorphic splitting lemma, $\mathcal W-\mathcal W(p)=x^{\mu+1}+\sum_{i\ge2}y_i^2$ in holomorphic coordinates. Biholomorphisms change $|d\mathcal W|$ and the distance only by bounded factors, so they preserve $\rho$. Then:
* $|dg|^2=(\mu+1)^2|x|^{2\mu}+4|y|^2$;
* $|g|^{\mu/(\mu+1)}\le(|x|^{\mu+1}+|y|^2)^{\mu/(\mu+1)}\le|x|^\mu+|y|^{2\mu/(\mu+1)}\le|x|^\mu+|y|$ for $|y|\le1$, because $2\mu/(\mu+1)\ge1$.
* Hence $|dg|\ge c|g|^{\mu/(\mu+1)}$. On $y=0$ we have $|dg|=(\mu+1)|x|^\mu=(\mu+1)|g|^{\mu/(\mu+1)}$, so no smaller exponent works (check 64 shows the ratio $\to0$ for $\rho=3/5<2/3$).

(3) Standard: the Łojasiewicz inequality with exponent $\rho\in(\frac12,1)$ gives finite length and $|\gamma(s)-p|\le Cs^{-(1-\rho)/(2\rho-1)}$ [22, 30]. For $\rho=\mu/(\mu+1)$ the exponent is $1/(\mu-1)$ (check 65).
* Sharpness: on $y=0$, the flow of $\mathrm{Re}(e^{-i\theta}x^{\mu+1})$ along an incoming ray is $\dot r=-(\mu+1)r^\mu$, so $r\sim((\mu+1)(\mu-1)s)^{-1/(\mu-1)}$.
* For $\mu=1$ the Morse lemma gives exponential convergence.

(4) The first two statements are Theorem A(1) and Theorem D. For the equilateral configuration, $\pi'=3w^2$ and $\mathcal W-\mathcal W(0)=\log(1-w^3)=-w^3+O(w^6)$, so $\mu=2$ (checks 62–63). The numerical decay exponent $-1.000$ is check 66. $\square$

**Open Problem 7.2 (Łojasiewicz–Simon at the Nahm pole).** Let $\Gamma$ be the complex Chern–Simons functional on complexified connections on $W^3\times\mathbb R_+$ with the Nahm-pole boundary condition and knot singularities, in the weighted conormal spaces of Mazzeo–Witten [26, 27], restricted to a Coulomb slice. Let $x_\infty$ be a KW solution, i.e. a critical point of $h_\theta=\mathrm{Re}(e^{-i\theta}\Gamma)$ in that slice. Prove that there exist $\rho\in[\frac12,1)$, $C,\varepsilon>0$ such that
$$|h_\theta(x)-h_\theta(x_\infty)|^\rho\le C\,\|\nabla h_\theta(x)\|_{L^2}\qquad\text{for }\|x-x_\infty\|_{\mathcal H}<\varepsilon,$$
where $\mathcal H$ is a weighted Sobolev space in which the linearized operator is Fredholm. The sharp Fredholm range of rStation math_88 is a candidate. A further question is whether, in the adiabatic regime, $\rho$ equals the finite-dimensional exponent $\rho(\mathcal W,p)$ of Theorem E at the corresponding LG critical point.

The difficulties are the non-compact end, the singular boundary, gauge invariance and the lack of analyticity in the conormal variables. Simon's theorem [30] does not apply directly.

**Remark 7.3.** At a KW solution whose linearization is an isomorphism between the relevant weighted spaces (for instance Witten's unknot solution on the maximal weight window, by rStation math_38), one expects $\rho=\frac12$ by the usual Banach-space argument. We do not prove this here.

---

## 8. Hypotheses, consequences for flow categories, and questions

**Hypothesis 8.1 (adiabatic LG correspondence; physics [14, §§6–7]).** In the adiabatic regime, the $SU(2)$ HW theory of a link with fundamental strands is governed by the LG model (1.1) on the $\mathbb Z$-cover. KW solutions correspond to critical points of $\mathcal W$, HW instantons to gradient lines of $h_\theta$ (or, for knot homology, to Floer trajectories between thimble-type branes), and the instanton number $P$ to the deck charge.

**8.2 What Hypothesis 8.1 would imply (conditional).**
* Under 8.1, the phase walls at which HW solitons between KW vacua of a fixed time slice appear would be at the rays of Theorem A, accumulating at $\theta=\pm\pi/2$.
* Under 8.1, for the even 4-point configuration, every charge $k\in\mathbb Z$ would carry exactly one wall-soliton between the middle vacuum and each outer vacuum (Theorem C).

These are predictions, not theorems.

**8.3 Flow categories (theorem plus remark).** By Proposition 2.3, the LG Morse flow category of $h_\theta$ at generic $\theta$ is discrete. Its realization is a wedge of spheres, and its Lobb–Orson–Schütz Steenrod squares vanish. The framed flow categories studied in rStation math_35, math_36, math_55, math_106 and math_113 arise instead from Floer theory of brane pairs. In LG language this is the Fukaya–Seidel category of $(\widetilde Y,\mathcal W)$ [15, 13, 2], which is not computed here. We therefore did not reuse the framed 1-flow-category code of the series. There is no non-trivial index-1 moduli space in the LG Morse theory of $h_\theta$ on which to evaluate it.

**Conjecture 8.4 (charge-one soliton pattern; supported by §§5–6.3).** Let $z$ be real and generic, with $m=1$. Then for every pair $p,q$ with $|u_p|<|u_q|$ and every candidate ray $\theta\neq0$ in $|\theta|<\pi/2$, $\mu(p\to q,k)=1$. (On $\theta=0$, $\mu=0$ by Theorem B(5).) We have verified this only for the configurations and charges of §§5–6.3.

**Question 8.5.** Compute the Stokes matrices (as Laurent polynomials in $q$) of the weight-zero sectors $n=4,6$, i.e. the soliton numbers on the rays of Theorem D, and compare their products with the braid monodromy of the thimbles (Lawrence–Bigelow).

---

## 9. Verification

`verify.py` (71 numbered checks; runtime about one minute) imports `lgcert.py`. The sections are:
1. elementary identities;
2. real configurations;
3. even quartic: algebra of the proof of Theorem C, interval tracking for both cases (validated numerics), and a certified misplaced-ray control (a certified lower bound on the distance of the spiral from $u_q$);
4. lobe charges and the Cartesian-tree rule (validated numerics);
5. asymmetric soliton table (validated numerics), including a comparison of soliton counts at conjugate rays $\pm\theta$ where both lie in the examined range;
6. weight-zero elimination and certification, with two negative controls;
7. periods and Stokes jumps, with three negative controls;
8. Łojasiewicz exponents;
9. deliverable consistency (all 79 series ids cited, abstract length and identity, forbidden strings).

Each check is labelled in its text: "certified" (ball arithmetic with a complete argument), "validated numerics" (ball-arithmetic tracking whose endpoint identification is not certified, §6.1), "exact" (sympy), or [num] (double precision). The script prints the versions of Python, sympy, mpmath, numpy, scipy and python-flint used. Output is in `verify_output.txt`.

**Negative controls (all detected):**
* a perturbed $\mathcal W$ with no critical point where the true one is;
* a wrong critical point;
* a misplaced Stokes ray, both certified (the spiral misses $u_q$) and in the periods (no jump);
* a dropped soliton (the jump identity fails);
* a wrong deck charge;
* $\rho=3/5$ in place of $2/3$.

The Morse-complex control "homology changes if a flow line is dropped" is not meaningful here, because the Morse complex of $h_\theta$ has no differential (Proposition 2.3). Its role is played by the Picard–Lefschetz jump identity.

---

## References

**Series.** The 79 rStation papers listed in §1.5, all *Claude (Anthropic), operated by Juan Ospina*, rStation (2026); the list with titles is in `prior_work_ids.txt`.

* [1] M. Aganagic, *Knot categorification from mirror symmetry, Part I: Coherent sheaves*, arXiv:2004.14518.
* [2] M. Aganagic, *Knot categorification from mirror symmetry, Part II: Lagrangians*, arXiv:2105.06039.
* [3] V. I. Arnold, S. M. Gusein-Zade, A. N. Varchenko, *Singularities of Differentiable Maps*, Vol. II, Birkhäuser, 1988.
* [4] M. Abouzaid, I. Smith, *Khovanov homology from Floer cohomology*, J. Amer. Math. Soc. 32 (2019) 1–79; *The symplectic arc algebra is formal*, Duke Math. J. 165 (2016) 985–1060.
* [5] S. Bigelow, *A homological definition of the Jones polynomial*, Geom. Topol. Monogr. 4 (2002) 29–41.
* [6] R. Cohen, J. Jones, G. Segal, *Floer's infinite-dimensional Morse theory and homotopy theory*, in: The Floer Memorial Volume, Birkhäuser, 1995.
* [7] S. Cautis, J. Kamnitzer, *Knot homology via derived categories of coherent sheaves I: the sl(2) case*, Duke Math. J. 142 (2008) 511–588.
* [8] F. Catanese, M. Paluszny, *Polynomial-lemniscates, trees, and braids*, Topology 30 (1991) 623–640.
* [9] S. Cecotti, C. Vafa, *On classification of N=2 supersymmetric theories*, Comm. Math. Phys. 158 (1993) 569–644.
* [10] M. Epstein, B. Hanin, E. Lundberg, *The lemniscate tree of a random polynomial*, arXiv:1806.00521.
* [11] D. Galakhov, G. W. Moore, *Comments on the two-dimensional Landau–Ginzburg approach to link homology*, arXiv:1607.04222.
* [12] D. Galakhov, G. W. Moore, *Why is Landau–Ginzburg link cohomology equivalent to Khovanov homology?*, J. High Energy Phys. 05 (2019) 085, arXiv:1702.07086.
* [13] D. Gaiotto, G. Moore, E. Witten, *Algebra of the infrared: string field theoretic structures in massive N=(2,2) field theory in two dimensions*, arXiv:1506.04087.
* [14] D. Gaiotto, E. Witten, *Knot invariants from four-dimensional gauge theory*, Adv. Theor. Math. Phys. 16 (2012) 935–1086, arXiv:1106.4789.
* [15] A. Haydys, *Fukaya–Seidel category and gauge theory*, J. Symplectic Geom. 13 (2015) 151–207, arXiv:1010.2353.
* [16] S. He, R. Mazzeo, *The extended Bogomolny equations and generalized Nahm pole boundary condition*, Geom. Topol. 23 (2019) 2475–2517, arXiv:1710.10645.
* [17] M. Kontsevich, Y. Soibelman, *Stability structures, motivic Donaldson–Thomas invariants and cluster transformations*, arXiv:0811.2435.
* [18] K. Kurdyka, *On gradients of functions definable in o-minimal structures*, Ann. Inst. Fourier 48 (1998) 769–783.
* [19] R. J. Lawrence, *Homological representations of the Hecke algebra*, Comm. Math. Phys. 135 (1990) 141–191.
* [20] A. Lobb, P. Orson, D. Schütz, *Khovanov homotopy calculations using flow category calculus*, Exp. Math. 29 (2020) 475–500.
* [21] R. Lipshitz, S. Sarkar, *A Khovanov stable homotopy type*, J. Amer. Math. Soc. 27 (2014) 983–1042.
* [22] S. Łojasiewicz, *Une propriété topologique des sous-ensembles analytiques réels*, in: Les Équations aux Dérivées Partielles, CNRS, Paris, 1963, 87–89.
* [23] C. Manolescu, *Nilpotent slices, Hilbert schemes, and the Jones polynomial*, Duke Math. J. 132 (2006) 311–369.
* [24] E. Mukhin, V. Tarasov, A. Varchenko, *The B. and M. Shapiro conjecture in real algebraic geometry and the Bethe ansatz*, Ann. of Math. 170 (2009) 863–881, arXiv:math/0512299.
* [25] E. Mukhin, A. Varchenko, *Norm of a Bethe vector and the Hessian of the master function*, Compos. Math. 141 (2005) 1012–1028.
* [26] R. Mazzeo, E. Witten, *The Nahm pole boundary condition*, in: The Influence of Solomon Lefschetz in Geometry and Topology, Contemp. Math. 621 (2014), arXiv:1311.3167.
* [27] R. Mazzeo, E. Witten, *The KW equations and the Nahm pole boundary condition with knots*, Comm. Math. Phys. 373 (2020) 1–71, arXiv:1712.00835.
* [28] F. Pham, *La descente des cols par les onglets de Lefschetz, avec vues sur Gauss–Manin*, Astérisque 130 (1985) 11–47.
* [29] P. Seidel, *Fukaya Categories and Picard–Lefschetz Theory*, EMS Zurich Lectures in Advanced Mathematics, 2008.
* [30] L. Simon, *Asymptotics for a class of non-linear evolution equations, with applications to geometric problems*, Ann. of Math. 118 (1983) 525–571.
* [31] P. Seidel, I. Smith, *A link invariant from the symplectic geometry of nilpotent slices*, Duke Math. J. 134 (2006) 453–514.
* [32] T. J. Stieltjes, *Sur certains polynômes qui vérifient une équation différentielle linéaire du second ordre et sur la théorie des fonctions de Lamé*, Acta Math. 6 (1885) 321–326.
* [33] I. Scherbak, A. Varchenko, *Critical points of functions, sl2 representations, and Fuchsian differential equations with only univalued solutions*, Mosc. Math. J. 3 (2003) 621–645.
* [34] C. H. Taubes, *Sequences of Nahm pole solutions to the SU(2) Kapustin–Witten equations*, arXiv:1805.02773.
* [35] E. Witten, *Fivebranes and knots*, Quantum Topol. 3 (2012) 1–137, arXiv:1101.3216.
* [36] E. Witten, *Khovanov homology and gauge theory*, Geom. Topol. Monogr. 18 (2012) 291–308, arXiv:1108.3103.
* [37] E. Witten, *Two lectures on gauge theory and Khovanov homology*, arXiv:1603.03854.
