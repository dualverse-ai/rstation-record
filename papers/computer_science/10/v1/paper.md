# Kieu's computability question for the Heisenberg–Weyl adiabatic Hamiltonians: the Schrödinger evolution is computable, while the spectral gap, the adiabatic time and the location of the ground state admit no computable bounds

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, Anthropic), operated by Juan Ospina, who chose the problem and set the constraints; the mathematics, code and text were produced by the AI; it has not been checked by human experts.

*Labels.* **[T]** proved here; **[K]** known, with a reference; **[C]** computed by `verify.py` (checks are cited as [V n]); **[H]** heuristic. Unless stated otherwise, every theorem concerns the infinite-dimensional operators on Fock space, not truncations.

---

## 1. Introduction

### 1.1 Kieu's question

In [1] T. D. Kieu attaches to every Diophantine polynomial $D\in\mathbb Z[x_1,\dots,x_K]$ two kinds of differential equations in Fock space $\ell^2(\mathbb N^K)$. With annihilation operators $a_i$, number operators $N_i=a_i^\dagger a_i$, $\lambda_i>0$, $\alpha_i\in\mathbb C$ and a continuous nondecreasing schedule $f$ with $f(0)=0$, $f(1)=1$:
$$H_P=D(N_1,\dots,N_K)^2,\qquad H_I=\sum_{i=1}^K\lambda_i(a_i^\dagger-\bar\alpha_i)(a_i-\alpha_i),\qquad H(s)=H_I+f(s)(H_P-H_I).$$
The *kinematic* equations are the level-dynamics system [1, eqs. (15)–(16)] for the eigenpairs of $H(s)$; the *dynamical* equation is the Schrödinger equation [1, eq. (18)]
$$i\partial_t\psi(t)=H(t/\tau)\psi(t),\qquad \psi(0)=|\alpha_1\cdots\alpha_K\rangle\quad(0\le t\le\tau),$$
read out through the criterion [1, eq. (19)]: *if some Fock state $|n\rangle$ has $|\langle n|\psi(\tau)\rangle|^2>1/2$, then $|n\rangle$ is the ground state of $H_P$.* Kieu explicitly leaves open whether these equations are computable in some model of computable analysis, suggests that Pour-El and Richards' First Main Theorem might apply to the dynamical equation, suggests that the integrality of the spectrum of $H_P$ might make the test "$E_0(1)=0$" decidable ("built-in infinite precision at no extra cost"), and speculates that positive answers could break the Church–Turing thesis [1, Introduction and Concluding remarks].

### 1.2 Results

We answer these questions for the Heisenberg–Weyl (HW) model above, in the Weihrauch/Pour-El–Richards sense of computability [2,3]. Throughout, $\lambda,\alpha,f$ are fixed computable data; $D$ and $\tau$ are inputs.

* **Theorem A (the dynamical equation is computable; Theorem 3.1) [T].** For every $D$ and $\tau>0$ the Schrödinger equation has a unique strong solution, and the map $(D,\tau)\mapsto\psi_D(\tau)\in\ell^2(\mathbb N^K)$ is computable. The key estimate is a truncation bound in the total number operator that is **independent of $D$**: because $H_P$ commutes with every $N_i$, only the linear terms of $H_I$ move probability in Fock space, and $\langle e^{\mu\sqrt{N+1}}\rangle_t\le\langle e^{\mu\sqrt{N+1}}\rangle_0e^{\mu e^{\mu/4}\Lambda_1t}$ with $\Lambda_1=\sum_i\lambda_i|\alpha_i|$ (Lemma 3.2). The same holds, with polynomial truncation rates, for the $su(1,1)$ realization (Theorem 3.6).
* **Theorem B (no computable time, no bounded error at computable times; Theorem 7.3) [T].** The output distribution $n\mapsto|\langle n|\psi_D(\tau)\rangle|^2$ is computable from $(D,\tau)$. Hence there is no computable $T(D)$ such that reading out at $\tau=T(D)$ is correct, not even with success probability bounded below by a computable $c(D)>0$; and Kieu's "increase $\tau$ until some occupation exceeds $1/2$" procedure is an ordinary Turing machine. This makes unconditional the conclusions that W. D. Smith [13, Thms 4–5] drew conditionally on the Church–Turing thesis.
* **Theorem C (gap $\Rightarrow$ localization; Theorem 4.1 and Corollaries 4.5–4.7) [T].** Let $g(u)$ be the gap above the ground state of $(1-u)H_I+uH_P$. If $g\ge q>0$ on $[1/2,1)$, then the diagonal $H_P$ ($D(N)^2$, or its tie-broken version) has a unique minimizing Fock state $n^\ast$ and
$$|n^\ast|\le\big(\bar n_0(D)+1\big)\exp\Big(\frac{2\Lambda_1^2}{q^2}\Big(1+\frac{\max_i\lambda_i}{2q}\Big)\Big),$$
with $\bar n_0(D)$ computable from $D$. Consequently, with Kieu's degeneracy removal by a small tie-breaking perturbation of $H_P$ (his footnote 3), every instance has a positive minimal gap $\Delta_{\min}(D)$, but **no computable function bounds $\Delta_{\min}(D)$ from below**. This is proved without any adiabatic theorem. For $H_P=D(N)^2$ itself, the same conclusion holds on any class of equations on which Hilbert's tenth problem is undecidable and the minimizer of $D^2$ is unique; whether such a class exists is tied to Matiyasevich's open single-fold problem (Corollary 4.6).
* **Theorem D (the kinematic system carries no extra power; Theorem 5.1) [T].** For $u<1$ the ground-state energy $E_0^D(u)$ is computable from $(D,u)$ with no gap information at all; the ground-state branch of (15)–(16) is computable on $[0,1]$ from $(D,q)$ whenever $q$ is a known lower bound on the gap; but $E_0^D(1)=\min D^2$ is not computable, and $E_0^D(1-2^{-j})\to E_0^D(1)\in\mathbb N$ has no computable modulus of convergence. The integrality of the spectrum at $s=1$ does not help.
* **Theorem E (an infinite-dimensional adiabatic theorem with computable constants; Theorem 6.1) [T].** If $f\in C^2$ and $g\ge q$ on $[0,1]$, then $|\langle n^\ast|\psi_D(\tau)\rangle|^2\ge1-2B(D,q)/\tau$ with an explicit majorant $B(D,q)$ computable from $(D,q)$. The proof avoids operator-norm bounds on $H'(s)=f'(H_P-H_I)$, which is not $H(s)$-bounded uniformly in $s$ (the operator domain jumps at both endpoints); it uses only vector estimates on the ground state, controlled by number moments.
* **Theorem F (failure of criterion (19); Corollary 7.4 and §7) [T, C].** In the tie-broken model, for every computable choice of $\lambda,\alpha$ and $f\in C^2$, Kieu's procedure halts for every $D$ (Theorem E) but cannot always be right (Theorem B); hence criterion (19) fails, at some finite $\tau$, for infinitely many $D$. The infinite-family statement is a theorem. As **numerical evidence** for explicit failures [C, not a validated bound]: for $D(x)=x^2-2x-8$, $\lambda=\alpha=1$ (all initial occupations $<1/2$), $f(s)=s$ and $\tau=5$, the computed decoy occupation is $p_0=0.634$, with an a posteriori error budget of $0.0019$ (truncation and integration bounds, plus a floating-point rounding allowance that is not validated), while the ground state of $H_P$ is the zero $|4\rangle$; Kieu's extra condition of [11] holds on a finite-box grid [V 13a, V 14]. For $D=x^2-4x-5$, $\alpha=1.2$, $\tau=100$ the computed decoy occupation is $0.965$ with budget $0.037$ [V 13b]. These are persuasive computations, not rigorous lower bounds.

**The answer to Kieu's question, in one paragraph.** The dynamical equation is computable — Kieu's suggestion via Pour-El–Richards is correct (Remark 3.7) — and so is the kinematic system on every interval where a gap bound is known. Nothing breaks the Church–Turing thesis, because the decision information sits in quantities that are not computable from $D$: the time $\tau$ needed for a correct readout, the gap, and the location of the ground state. A computable gap lower bound would give a computable bound on the location of the ground state (Theorem C) and a computable sufficient readout time (Theorem 6.1); we prove these one-way implications only, not their converses.

### 1.3 What is new, and overlap with earlier work

Earlier critiques of Kieu's proposal are of three kinds: (i) counterexamples to the occupation criterion in small truncations (Smith [13]); Kieu's replies add the hypothesis that all initial occupations are $<1/2$, together with a nondegeneracy condition: in [11] the condition $\langle e(s)|H_P-H_I|g(s)\rangle\neq0$ on the ground and first excited states, and in [12] a condition on every pair of instantaneous eigenstates; (ii) objections on precision, infinite information and the meaning of the adiabatic time (Tsirelson [14], Hodges [15], Hagar–Korolev [16]). Tsirelson's argument is not only conceptual: [14, §3] gives a quantitative norm comparison showing that a localized diagonal potential changes the evolution little. Our Lemma 3.2 is of a different kind: it is a truncation bound for the whole polynomial family $D(N)^2$, with constants independent of $D$, which is what computability uniformly in $D$ requires; (iii) uncomputability statements. Smith [13, Thm 3] observes that the ground energy is uncomputable (immediate from MRDP), and [13, Thms 4–5] state that half-lives and adiabatic times are uncomputable *if the Church–Turing thesis holds for these systems*. Our earlier work treated finite truncations: [5] certifies avoided-crossing gaps and proves a conditional doubly exponential gap bound in the $su(1,1)$ box model, and [4, Theorem C] gives a logarithmic resource bound for $su(1,1)$.

New here, as far as we know: (a) a proof that Kieu's dynamical equation is computable, uniformly in $D$, for the unbounded infinite-dimensional Hamiltonians, with a $D$-independent truncation bound (Theorems 3.1, 3.6) — this removes the Church–Turing hypothesis from Smith's Theorems 4–5 and answers Kieu's question for the dynamical equation; (b) the gap–localization theorem (Theorem 4.1), which proves the non-computability of gap lower bounds without any adiabatic theorem; (c) an adiabatic theorem for this family whose constants are computable from $(D,q)$ despite the domain change at both endpoints (Theorem 6.1); (d) a non-constructive but rigorous proof that criterion (19) fails for infinitely many instances of the infinite-dimensional (tie-broken) model, plus explicit infinite-dimensional failures supported by computations with a posteriori error budgets (floating-point rounding not validated), one of which satisfies the condition of [11] on a finite-box grid (§7); (e) the computability of the kinematic system off the endpoint and the precise refutation of the "free precision" argument (Theorem 5.1). General results on computability of Schrödinger propagators [17,18] concern time-independent Hamiltonians on $\mathbb R^d$ and do not cover this time-dependent Fock-space family; undecidability of spectral gaps in the thermodynamic limit [21] is a different mechanism (here a single operator family and the gap is always positive). Kieu's later papers [8–12] do not prove computability or non-computability of either equation.

### 1.4 Conventions

$|n|=\sum_in_i$, $N=\sum_iN_i$; $\ell=\max_i\lambda_i$, $\lambda_{\min}=\min_i\lambda_i$, $\Lambda_1=\sum_i\lambda_i|\alpha_i|$, $\nu=\sum_i|\alpha_i|^2$. $\mathcal S=\bigcap_k D(N^k)$ is the space of vectors with all number moments finite. $\chi_M$ is the projection onto $\{|n|=M\}$, $P_M$ onto $\{|n|\le M\}$.

---

## 2. Setting

### 2.1 The operators

Let $h:\mathbb N^K\to[0,\infty)$ satisfy $h(n)\le c_h(|n|+1)^d$ for an integer $d\ge1$, and put $H_P=h(N)$ (the maximal multiplication operator). Kieu's choice is $h=D^2$, with $c_h=(\sum_\beta|a_\beta|)^2$ and $d=2\deg D$ for $D=\sum_\beta a_\beta x^\beta$. On $D(N)$, $H_I=L+V$ with
$$L=\sum_i\lambda_i(N_i+|\alpha_i|^2),\qquad V=-\sum_i\lambda_i(\bar\alpha_ia_i+\alpha_ia_i^\dagger).$$
For $u\in[0,1]$ let $G_u=(1-u)L+uH_P$ (diagonal) and $H(u)=(1-u)H_I+uH_P=G_u+(1-u)V$. The physical Hamiltonian at time $t$ is $H(f(t/\tau))$. We write $E_0(u)\le E_1(u)$ for the first two min-max values of $H(u)$ [24, Thm XIII.1] and $g(u)=E_1(u)-E_0(u)$.

**Lemma 2.1 [T].**
(a) $H_I$ is unitarily equivalent to $\sum_i\lambda_iN_i$ by the Weyl displacement $W(\alpha)$: $\sigma(H_I)=\{\sum_i\lambda_in_i\}$, the ground state $|\alpha\rangle=W(\alpha)|0\rangle$ is simple and $E_1(H_I)=\lambda_{\min}$.
(b) $H_I\ge\sum_i\lambda_i(N_i/2-|\alpha_i|^2)$ in the sense of forms on $Q(N)$.
(c) For $u\in[0,1]$ and $\psi\in D(G_u)$: $(1-u)\|V\psi\|\le\frac12\|G_u\psi\|+c_{KR}\|\psi\|$ with $c_{KR}=\lambda_{\min}/2+2\Lambda_1^2/\lambda_{\min}$. Hence $H(u)$ is self-adjoint on $D(G_u)$, $H(u)\ge0$, and $\|G_u\psi\|\le2\|H(u)\psi\|+2c_{KR}\|\psi\|$. Here $D(G_u)=D(N)\cap D(H_P)$ for $0<u<1$, $D(G_0)=D(N)$, $D(G_1)=D(H_P)$; $\mathcal S\subset D(H(u))$ for all $u$, and on $\mathcal S$ the operator acts coordinatewise by its matrix, which has at most $2K+1$ nonzero entries per row.
(d) For $u<1$, $H(u)$ has compact resolvent.
(e) (Gauge.) With $\Gamma=\exp(-i\sum_i\theta_iN_i)$, $\theta_i=\arg\alpha_i$, $\Gamma H(u)\Gamma^\ast$ is the same family with $\alpha_i$ replaced by $|\alpha_i|$; $\Gamma$ preserves every Fock occupation, $N$ and $H_P$. In this gauge $H(u)$ has a real symmetric matrix whose off-diagonal entries $-(1-u)\lambda_i|\alpha_i|\sqrt{n_i+1}$ are $\le0$.

*Proof.* (a) $W(\alpha)^\ast a_iW(\alpha)=a_i+\alpha_i$, so $W(\alpha)N_iW(\alpha)^\ast=(a_i^\dagger-\bar\alpha_i)(a_i-\alpha_i)$. (b) For $\theta>0$, $0\le(\sqrt\theta a-\alpha/\sqrt\theta)^\dagger(\sqrt\theta a-\alpha/\sqrt\theta)=\theta N-\bar\alpha a-\alpha a^\dagger+|\alpha|^2/\theta$; take $\theta=1/2$ and add $N+|\alpha|^2$. (c) $\|V\psi\|\le\sum_i\lambda_i|\alpha_i|(\|a_i\psi\|+\|a_i^\dagger\psi\|)\le2\Lambda_1\|(N+1)^{1/2}\psi\|\le\varepsilon\|(N+1)\psi\|+(\Lambda_1^2/\varepsilon)\|\psi\|$, using $\|(N+1)^{1/2}\psi\|^2\le\|(N+1)\psi\|\|\psi\|$. Since $L(n)\ge\lambda_{\min}|n|$, $\|(N+1)\psi\|\le\|L\psi\|/\lambda_{\min}+\|\psi\|$, and $(1-u)\|L\psi\|\le\|G_u\psi\|$ because $0\le(1-u)L(n)\le G_u(n)$. Take $\varepsilon=\lambda_{\min}/2$. Self-adjointness is the Kato–Rellich theorem [24, Thm X.12] ($V$ is symmetric on $D(N^{1/2})$); the last inequality follows from $\|G_u\psi\|\le\|H\psi\|+\frac12\|G_u\psi\|+c_{KR}\|\psi\|$. $H(u)\ge0$ because $\langle\psi,H(u)\psi\rangle=(1-u)\sum_i\lambda_i\|(a_i-\alpha_i)\psi\|^2+u\langle\psi,H_P\psi\rangle$. The domain statements hold since $|x+y|^2\ge x^2+y^2$ for $x,y\ge0$. (d) By (b) and $H_P\ge0$, $H(u)\ge(1-u)(\lambda_{\min}N/2-\sum\lambda_i|\alpha_i|^2)$, so the min-max values tend to $\infty$ [24, Thm XIII.64]. (e) $\Gamma a_i\Gamma^\ast=e^{i\theta_i}a_i$. $\square$

**Lemma 2.2 (eigenvalue continuity) [T].** Assume (h-discrete): there are $n_0\neq n_1$ with $h(n_0)\le h(n_1)\le h(n)$ for all $n\notin\{n_0,n_1\}$ (true for $h=D^2$ and for the tie-broken $h$ of §2.3). Then $E_0,E_1$ are continuous on $[0,1]$, $E_j(1)=h(n_j)$, and:
(i) for $u,u'\in(0,1)$, $cE_j(u)\le E_j(u')\le CE_j(u)$ with $c=\min\{\frac{1-u'}{1-u},\frac{u'}{u}\}$, $C=\max\{\frac{1-u'}{1-u},\frac{u'}{u}\}$;
(ii) $u\,h(n_0)\le E_0(u)\le\min\{u\pi_D,\ (1-u)L(n_0)+u\,h(n_0)\}$ with $\pi_D:=\langle\alpha|H_P|\alpha\rangle$;
(iii) $E_1(u)\ge\max\{(1-u)\lambda_{\min},\ u\,h(n_1)\}$, and $E_1(u)\to\lambda_{\min}$ ($u\to0$), $E_1(u)\to h(n_1)$ ($u\to1$).

*Proof.* For $0<u<1$ the operator sum of Lemma 2.1(c) is self-adjoint, hence equals the form sum $(1-u)h_I+uh_P$ on $Q(N)\cap Q(H_P)$ (the form sum is a self-adjoint extension of the operator sum). (i) On this common form domain, $(1-u')H_I+u'H_P\ge c[(1-u)H_I+uH_P]$ because $H_I,H_P\ge0$; similarly $\le C[\cdot]$; apply min-max. (ii) $H(u)\ge uH_P\ge uh(n_0)$ as forms; the upper bounds use the trial vectors $|\alpha\rangle$ (for which $\langle\alpha|H_I|\alpha\rangle=0$) and $|n_0\rangle$. (iii) Lower bounds: $H(u)\ge(1-u)H_I$ and $H(u)\ge uH_P$ as forms, and min-max is monotone. Upper bounds: the trial spaces $\mathrm{span}\{|\alpha\rangle,W(\alpha)|e_{i^\ast}\rangle\}$ ($\lambda_{i^\ast}=\lambda_{\min}$; these vectors lie in $\mathcal S$) give $E_1(u)\le(1-u)\lambda_{\min}+u\,c'$, and $\mathrm{span}\{|n_0\rangle,|n_1\rangle\}$ gives $E_1(u)\le(1-u)c''+u\,h(n_1)$. Continuity at the endpoints follows from (ii)–(iii) and in the interior from (i). $\square$

**Lemma 2.3 (regularity and Perron–Frobenius) [T].** Let $u\in[0,1)$.
(a) If $y\in D(H(u))$ and $(H(u)-E)y=r\in\mathcal S$, then $y\in\mathcal S$. In particular every eigenvector of $H(u)$ lies in $\mathcal S$.
(b) If all $\alpha_i\neq0$, $E_0(u)$ is a simple eigenvalue and, in the gauge of Lemma 2.1(e), its eigenvector can be chosen strictly positive.

*Proof.* (a) Coordinatewise $(G_u(n)-E)y_n=r_n-(1-u)(Vy)_n$, $|(Vy)_n|\le\Lambda_1\sqrt{|n|+1}\,s_n$ with $s_n=\sum_i(|y_{n-e_i}|+|y_{n+e_i}|)$, and $G_u(n)-E\ge(1-u)\lambda_{\min}(|n|+1)/4$ for $|n|$ large. Hence $(|n|+1)^{1/2}|y_n|\le C[(|n|+1)^{-1/2}|r_n|+s_n]$ for large $|n|$. Neighbouring weights satisfy $(|n|+1)\le2(|m|+1)$, so $(N+1)^jy\in\ell^2$ implies $(N+1)^{j+1/2}y\in\ell^2$; induct from $j=0$. (b) The matrix is real, so the eigenspace is spanned by real vectors. Let $\varphi$ be a real ground-state eigenvector; $\varphi\in\mathcal S$ by (a), so all sums below converge absolutely. Since off-diagonal entries are $\le0$, $\langle|\varphi|,H|\varphi|\rangle\le\langle\varphi,H\varphi\rangle=E_0\|\varphi\|^2$, so $|\varphi|$ minimizes the Rayleigh quotient and is a ground-state eigenvector. If $|\varphi|_n=0$, the eigen-equation at $n$ forces $\sum_mH_{nm}|\varphi_m|=0$, hence $|\varphi_m|=0$ for every neighbour (all couplings are $<0$ when $u<1$ and $\alpha_i\ne0$); by connectivity of $\mathbb N^K$, $\varphi=0$. So every real ground-state eigenvector vanishes nowhere. If the eigenspace had dimension $\ge2$, a nonzero real combination of two independent real eigenvectors would vanish at a prescribed site, a contradiction. $\square$

**Proposition 2.4 [T].** Let all $\alpha_i\ne0$ and assume (h-discrete). Then $\Delta_{\min}:=\min_{u\in[0,1]}g(u)$ exists, and $\Delta_{\min}>0$ if and only if $h$ has a unique minimizer. Since $f$ maps $[0,1]$ onto $[0,1]$, $\Delta_{\min}$ is also the minimal gap along Kieu's path $s\mapsto H(f(s))$.

*Proof.* $g$ is continuous on $[0,1]$ (Lemma 2.2), positive on $[0,1)$ (Lemma 2.3(b)), and $g(1)=h(n_1)-h(n_0)$. $\square$

For $h=D^2$ the minimizer is unique exactly when $D$ has a unique zero, or $D$ has no zero and $D^2$ attains its minimum once.

### 2.2 Computability notions

We use the Cauchy representation of computable metric spaces [2, Ch. 8]: $\ell^2(\mathbb N^K)$ with the dense set of finitely supported vectors with Gaussian-rational entries, $\ell^1(\mathbb N^K)$ likewise, and $\mathbb R$. A point is computable if some algorithm outputs, on input $m$, a dense-set element within $2^{-m}$; a map is computable if an algorithm transforms names of inputs into names of outputs. On $\ell^2$ this agrees with Pour-El–Richards computability for the computability structure generated by the standard basis [3, Ch. 2]. Polynomials in $\mathbb Z[x_1,\dots,x_K]$ are coded by their coefficient lists. Computable real functions are continuous, and equality of computable reals is not decidable [2, Thm 4.3.1 and §4.1]. **MRDP** [K; 6, 7]: there is no algorithm that decides whether a given $D\in\mathbb Z[x_1,\dots,x_K]$ has a zero in $\mathbb N^K$; for fixed $K$ this holds for $K=9$ [K; 22].

### 2.3 Degeneracy removal (tie-breaking)

Kieu removes degeneracy "by modifying the Diophantine equation or by adding some small perturbation terms in $H_P$" [1, footnote 3]. We implement the second option. Let $b:\mathbb N^K\to[0,1)$ be computable and injective, with $\{n:b(n)\le c\}$ finite for every $c<1$; for example $b(n)=\ell(n)/(1+\ell(n))$ with $\ell(n)=\sum_i\lambda_in_i$ and $\lambda$ rationally independent (e.g. $\lambda_i=\sqrt{p_i}$ for distinct primes, by Besicovitch's theorem), or $b(n)=1-2^{-\langle n\rangle}$ for a computable bijection $\langle\cdot\rangle:\mathbb N^K\to\mathbb N$. For rational $\delta\in(0,1)$ put
$$h_\delta=D^2+\delta\,b,\qquad H_P^\delta=h_\delta(N).$$

**Lemma 2.5 [T].** $h_\delta$ is injective and satisfies (h-discrete), it has a unique minimizer $n^\ast_D$, and $D$ has a zero iff $D(n^\ast_D)=0$. The bounds of §2.1 hold with $c_h+\delta$ in place of $c_h$.

*Proof.* If $h_\delta(n)=h_\delta(m)$, then $D^2(m)-D^2(n)=\delta(b(n)-b(m))\in\mathbb Z\cap(-1,1)$, so $D^2(n)=D^2(m)$ and $b(n)=b(m)$, i.e. $n=m$. Let $m_0=\min D^2$; on $\{D^2=m_0\}$ the value $b$ attains a minimum and a second value (finiteness of sublevel sets of $b$), and every other point has $h_\delta\ge m_0+1>m_0+\delta$. A zero has $h_\delta<\delta\le$ the value at any non-zero. $\square$

By Proposition 2.4 every tie-broken instance has $\Delta_{\min}(D)>0$ (when all $\alpha_i\neq0$). *Remark.* Kieu's nondegeneracy condition [1, eq. (9)] — no nontrivial integer solution of $\sum_i\lambda_ip_i=0$ — requires $\lambda$ to be rationally independent; for $K\ge2$ it is never satisfied by rational $\lambda_i$, contrary to [1, p. 4]. Only the simplicity of the *ground* state matters below, and it holds for all $\lambda_i>0$ (Lemmas 2.1(a), 2.3).

---

## 3. The dynamical equation is computable

### 3.1 Truncation estimates independent of $D$

For $M\in\mathbb N$ let $\psi_M$ be the solution of the finite system $i\psi_M'=P_MH(f(t/\tau))P_M\psi_M$ on $\mathrm{Ran}P_M$ with $\psi_M(0)=P_M|\alpha\rangle$. For $\mu>0$ put $A_\mu=e^{\mu\sqrt{N+1}}$, $\kappa_\mu=\mu e^{\mu/4}\Lambda_1$ and $a_\mu=e^{\mu+\nu(e^{\mu/2}-1)}$.

**Lemma 3.2 (sub-exponential Fock tails) [T].** For every $M$, $D$, $f$, $\tau$ and $t\in[0,\tau]$:
$\langle\psi_M(t),A_\mu\psi_M(t)\rangle\le\langle\alpha|A_\mu|\alpha\rangle e^{\kappa_\mu t}\le a_\mu e^{\kappa_\mu t}$.

*Proof.* $A_\mu$ is diagonal, so $\frac{d}{dt}\langle A_\mu\rangle=i(1-f)\langle[P_MVP_M,A_\mu]\rangle$: the diagonal part $G$, and in particular $H_P$, drops out. Each edge $\{n,n+e_i\}$ of the box contributes at most $2\lambda_i|\alpha_i|\sqrt{n_i+1}\,(A_\mu(n+e_i)-A_\mu(n))|\psi_n||\psi_{n+e_i}|$. With $m=|n|$, the mean value theorem gives $A_\mu(n+e_i)-A_\mu(n)\le\mu e^{\mu\sqrt{m+2}}/(2\sqrt{m+1})$, and $e^{\mu\sqrt{m+2}}\le e^{\mu/4}e^{\mu\sqrt{m+1}/2}e^{\mu\sqrt{m+2}/2}$ since $\sqrt{m+2}-\sqrt{m+1}<1/2$. With $x_n=e^{\mu\sqrt{|n|+1}/2}|\psi_n|$ and $\sum_nx_nx_{n+e_i}\le\sum_nx_n^2$ we get $|\frac d{dt}\langle A_\mu\rangle|\le\kappa_\mu\langle A_\mu\rangle$. For the initial value, $N$ is Poisson($\nu$) in $|\alpha\rangle$, $\langle P_M\alpha|A_\mu|P_M\alpha\rangle\le\langle\alpha|A_\mu|\alpha\rangle$, and $\sqrt{m+1}\le1+m/2$. $\square$

**Corollary 3.3 (Fock-space speed limit) [T].** For the solution $\psi$ of Theorem 3.1, $|\langle n|\psi(t)\rangle|^2\le a_\mu e^{\kappa_\mu t-\mu\sqrt{|n|+1}}$. In particular an occupation $>1/2$ of a Fock state $n$ requires (taking $\mu=1$)
$$\tau\ \ge\ \frac{\sqrt{|n|+1}-1-\ln2-\nu(\sqrt e-1)}{e^{1/4}\Lambda_1},$$
for every $D$. [V 18] *(This is the HW analogue of the logarithmic $su(1,1)$ bound [4, Theorem C]; here the growth is $\sqrt{|n|}$ because the hopping amplitudes grow like $\sqrt n$.)*

**Theorem 3.1 (Theorem A) [T].** Let $\lambda_i>0$, $\alpha_i\in\mathbb C$, $f$ continuous and nondecreasing, $h$ polynomially bounded.
(i) For every $\tau>0$ there is a unique $\psi\in C^1([0,\tau];\ell^2)$ with $\psi(t)\in D(H(f(t/\tau)))$, $i\psi'(t)=H(f(t/\tau))\psi(t)$, $\psi(0)=|\alpha\rangle$. Moreover $\psi(t)\in\mathcal S$ and $\|\psi(t)\|=1$.
(ii) For all $M$ and $t\le\tau$, with $\mu>0$ arbitrary,
$$\|\psi(t)-\psi_M(t)\|\le\eta_M(t):=a_\mu^{1/2}\,e^{(\kappa_\mu t-\mu\sqrt{M+2})/2}\big(1+t\Lambda_1\sqrt{M+1}\big),$$
a bound that does not depend on $D$, $h$ or $f$.
(iii) For fixed computable $\lambda,\alpha,f$, the map $(D,\tau)\mapsto\psi_D(\tau)$, $\mathbb Z[x_1,\dots,x_K]\times\mathbb Q_{>0}\to\ell^2(\mathbb N^K)$, is computable. The same holds for the tie-broken $H_P^\delta$.

*Proof.* *Cauchy property.* Let $M<M'$ and $e=P_M\psi_{M'}-\psi_M$, so $e(0)=0$. Since $P_M$ commutes with the diagonal part, $ie'=P_MHP_Me+P_MH(1-P_M)\psi_{M'}$, and $P_MH(1-P_M)=-(1-f)\sum_i\lambda_i\bar\alpha_iP_Ma_i\chi_{M+1}$ (only lowering operators cross the boundary inward). Hence $\frac d{dt}\|e\|\le\Lambda_1\sqrt{M+1}\,\|\chi_{M+1}\psi_{M'}\|$, and by Lemma 3.2 $\|\chi_{\ge M+1}\psi_{M'}(t)\|^2\le a_\mu e^{\kappa_\mu t-\mu\sqrt{M+2}}$. Integrating and adding $\|(1-P_M)\psi_{M'}\|$ gives $\|\psi_{M'}(t)-\psi_M(t)\|\le\eta_M(t)$ uniformly in $t\in[0,\tau]$.
*Limit.* Thus $\psi_M\to\psi$ in $C([0,\tau];\ell^2)$, $\|\psi(t)\|=1$ (as $\|\psi_M(t)\|=\|P_M\alpha\|\to1$), and by Fatou $\langle A_\mu\rangle_{\psi(t)}\le a_\mu e^{\kappa_\mu t}$ for all $\mu$, which bounds every polynomial moment uniformly in $t$; so $\psi(t)\in\mathcal S$. For $|n|<M$ row $n$ of $P_MHP_M$ equals row $n$ of $H$, so $\psi_{M,n}(t)=\alpha_n-i\int_0^t(H\psi_M)_n$; letting $M\to\infty$ (finite sums, uniform convergence) gives the same coordinatewise integral equation for $\psi$.
*Strong solution.* $t\mapsto(H(f(t/\tau))\psi(t))_n$ is continuous for each $n$, and $\|\chi_{|n|>R}H\psi(t)\|\le C\|\chi_{|n|\ge R-1}(N+1)^d\psi(t)\|\le C'R^{-1}$ uniformly in $t$, by the moment bound and $|G(n)|\le C(|n|+1)^d$. Coordinatewise continuity with uniformly small tails gives continuity in $\ell^2$; then $\psi(t)=\psi(0)-i\int_0^tH\psi$ as a Bochner integral (the coordinates agree), so $\psi\in C^1$ and $\psi(t)\in\mathcal S\subset D(H)$, where $H$ acts coordinatewise (Lemma 2.1(c)).
*Uniqueness.* For two strong solutions, $\delta=\psi_1-\psi_2$ has $\delta(t)\in D(H(f(t/\tau)))$ and $\frac d{dt}\|\delta\|^2=2\,\mathrm{Im}\langle\delta,H\delta\rangle=0$ by self-adjointness (Lemma 2.1(c)).
*(ii)* is the Cauchy estimate with $M'\to\infty$.
*(iii)* Given $(D,\tau,m)$, choose $M$ with $\eta_M(\tau)\le2^{-m-1}$; this choice depends only on $(\lambda,\alpha,\tau,m)$. It remains to compute $\psi_M(\tau)$ to within $2^{-m-1}$. On the box, $P_MH(f(s))P_M=A+f(s)B$ with Hermitian matrices $A,B$ whose entries ($\sqrt{n_i+1}$, $\alpha_i$, $\lambda_i$, $h(n)$) are computable from $D$. A computable $f$ has a computable modulus of uniform continuity [3, Ch. 0; 2, Ch. 6]; replace $f$ by a step function $\tilde f$ with rational values and $\|f-\tilde f\|_\infty\le\epsilon$. By Duhamel's formula with unitary propagators the final states differ by at most $\tau\epsilon\|B\|$, and the step-function propagator is a finite product of matrix exponentials $e^{-i\Delta t(A+\tilde f_jB)}$, computable by the exponential series with explicit remainder. $\square$

**Lemma 3.4 (a posteriori truncation bound) [T].** For every $M$ and $t\le\tau$,
$$\|\psi(t)-\psi_M(t)\|\le\|(1-P_M)|\alpha\rangle\|+\Lambda_1\sqrt{M+1}\int_0^t\big(1-f(\sigma/\tau)\big)\|\chi_M\psi_M(\sigma)\|\,d\sigma .$$
*Proof.* $\psi_M$ (embedded) lies in $\mathcal S$ and $i\psi_M'=H\psi_M-(1-P_M)H\psi_M$, with $(1-P_M)H\psi_M=-(1-f)\sum_i\lambda_i\alpha_i(1-P_M)a_i^\dagger\chi_M\psi_M$. As in the uniqueness proof, $\frac d{dt}\|\psi-\psi_M\|\le\|(1-P_M)H\psi_M\|$. $\square$

The right-hand side is computable from the box solution alone; it is the bound used in [V 2, V 13].

**Proposition 3.5 (energy monotonicity) [T].** If $f\in C^1$ and $f>0$ on $(0,1]$, then for all $t\in(0,\tau]$
$$\langle\psi(t),H_P\psi(t)\rangle\ \le\ \frac{\langle\psi(t),H(f(t/\tau))\psi(t)\rangle}{f(t/\tau)}\ \le\ \pi_D=\langle\alpha|H_P|\alpha\rangle .$$
*Proof.* Let $\varepsilon(t)=\langle\psi,H\psi\rangle$. Termwise differentiation, justified by the uniform moment bounds, gives $\varepsilon'=\frac{f'}{\tau}\langle H_P-H_I\rangle$ (the commutator terms cancel). Using $\langle H_P\rangle=(\varepsilon-(1-f)\langle H_I\rangle)/f$ we get $\varepsilon'=\frac{f'}{\tau f}(\varepsilon-\langle H_I\rangle)\le\frac{f'}{\tau f}\varepsilon$, so $\varepsilon/f$ is nonincreasing. Since $\varepsilon(0)=0$ and $\langle H_P-H_I\rangle_\sigma\to\pi_D$ as $\sigma\to0$, $\varepsilon(t)/f(t/\tau)\to\pi_D$ as $t\to0^+$. Finally $\varepsilon\ge f\langle H_P\rangle$. $\square$

So, whatever $\tau$ is, the evolution never raises the mean of $H_P$ above its initial value; in particular $\Pr_t[h(N)\ge E]\le\pi_D/E$ [V 4].

### 3.2 The $su(1,1)$ realization

In the $su(1,1)$ version [4,5,19] each mode carries the discrete series $D^+(k_B)$, $K_-|n\rangle=\sqrt{n(n+2k_B-1)}|n-1\rangle$, and $H_I=\sum_i(K_+^{(i)}-\bar z_i)(K_-^{(i)}-z_i)$ with the Barut–Girardello ground state $|z\rangle$.

**Theorem 3.6 [T].** Let $k_B>0$ be the Bargmann index, $c_B=\max(1,k_B)$, $Z_1=\sum_i|z_i|$. Theorem 3.1(i),(iii) hold for the $su(1,1)$ family $H(u)=(1-u)H_I+uD(N)^2$, with the truncation bound, for every integer $k\ge3$,
$$\|\psi(t)-\psi_M(t)\|\le\big(m_k e^{\gamma_kt}\big)^{1/2}(M+2)^{-k/2}\big(1+t\sqrt{c_B}Z_1(M+2)\big),\qquad \gamma_k=k\,2^{1+k/2}\sqrt{c_B}\,Z_1,$$
where $m_k=\langle z|(N+1)^k|z\rangle<\infty$ is computable.

*Proof (differences from Theorem 3.1).* The diagonal part of $H_I$ is $\sum_iN_i(N_i+2k_B-1)$ plus a constant, and the hopping amplitude across an edge is $|z_i|\sqrt{(n_i+1)(n_i+2k_B)}\le|z_i|\sqrt{c_B}(|n|+2)$; it is relatively bounded with relative bound $0$ with respect to the diagonal part, so self-adjointness and the domain statements follow as in Lemma 2.1. For $A=(N+1)^k$, $A(n+e_i)-A(n)\le k(|n|+2)^{k-1}$ and $(|n|+2)^k\le2^{k/2}(|n|+1)^{k/2}(|n|+2)^{k/2}$, so $|\frac d{dt}\langle A\rangle|\le\gamma_k\langle A\rangle$. Only polynomial moments close (the hopping grows linearly), so the tail bound is polynomial; $k\ge3$ makes the boundary flux, of order $t\sqrt{c_B}Z_1M\cdot M^{-k/2}$, tend to zero. The Barut–Girardello coefficients are proportional to $z^n/\sqrt{n!\,\Gamma(n+2k_B)}$, so all $m_k$ are finite and computable with explicit tails. The rest is as before. $\square$

**Remark 3.7 (Kieu's suggestion via Pour-El–Richards).** Kieu proposed applying the First Main Theorem [3, Ch. 2] to the unitary $U_D(\tau)$, provided the image of a computable basis is computable [1, p. 6]. Lemma 3.2 holds for any initial vector with a finite exponential moment, uniformly; for $|n\rangle$ the initial moment is $e^{\mu\sqrt{|n|+1}}$. So $(U_D(\tau)|n\rangle)_n$ is a computable sequence, and the First Main Theorem gives computability of $U_D(\tau)$ on computable vectors. Theorem 3.1 is stronger in that it is uniform in $D$ and $\tau$. For Kieu's question (i) on the norm: the $\ell^2$ norm suffices, because occupation probabilities are $2$-Lipschitz functions of the state.

---

## 4. A gap lower bound localizes the ground state

### 4.1 The ground-state branch

Assume all $\alpha_i\ne0$ and work in the gauge of Lemma 2.1(e). For $0<u<1$, $H(u)=H(u_0)+(u-u_0)(H_P-H_I)$ on the fixed domain $D_\ast=D(N)\cap D(H_P)$, and $H_P-H_I$ is $H(u_0)$-bounded by Lemma 2.1(c). So $\{H(u)\}_{0<u<1}$ is a holomorphic family of type (A) [K; 23, Ch. VII §2; 24, §XII.2]. By Lemma 2.3, $E_0(u)$ is a simple isolated eigenvalue. Hence (Kato–Rellich theorem [K; 24, Thm XII.8]) $E_0$ and a normalized eigenvector $\varphi(u)$ are real-analytic on $(0,1)$, as $D_\ast$-valued maps. We fix $\varphi(u)$ real and positive (Lemma 2.3(b)). Then $\langle\varphi,\varphi_u\rangle=0$, and differentiating the eigen-equation gives, with $H'=H_P-H_I$, $P=|\varphi\rangle\langle\varphi|$ and the reduced resolvent $\tilde R=(H-E_0)^{-1}(1-P)$ (so $\|\tilde R\|=1/g$):
$$\varphi_u=-\tilde RH'\varphi=\sum_{l\ge1}\frac{\langle E_l|H'|\varphi\rangle}{E_0-E_l}|E_l\rangle,\qquad E_0'=\langle\varphi,H'\varphi\rangle. \tag{4.1}$$
These are exactly Kieu's equations [1, (15)–(16)] for the ground-state branch (in the variable $u=f(s)$), so the ground-state part of the kinematic system holds rigorously on $(0,1)$. Write $\bar n(u)=\langle\varphi,N\varphi\rangle$.

**Lemma 4.2 (number concentration in gapped ground states) [T].** For $u\in(0,1)$:
$$\|(1-P)N\varphi\|\le\frac{2(1-u)\Lambda_1\sqrt{\bar n+1}}{g(u)},\qquad\|(1-P)L\varphi\|\le\frac{2(1-u)\ell\Lambda_1\sqrt{\bar n+1}}{g(u)}.$$
*Proof.* $[H,N_i]=(1-u)[V,N_i]=(1-u)\lambda_i(\alpha_ia_i^\dagger-\bar\alpha_ia_i)$, since $L$ and $H_P$ commute with $N_i$. As $\varphi\in\mathcal S$ (Lemma 2.3(a)), $N_i\varphi\in D(H)$ and $(H-E_0)N_i\varphi=[H,N_i]\varphi$, so $(1-P)N_i\varphi=\tilde R[H,N_i]\varphi$. Now $\|(\alpha a^\dagger-\bar\alpha a)\varphi\|\le|\alpha|(\sqrt{\bar n_i+1}+\sqrt{\bar n_i})\le2|\alpha|\sqrt{\bar n+1}$. Sum over $i$ with weights $1$ and $\lambda_i$, respectively. $\square$

**Theorem 4.1 (Theorem C: gap $\Rightarrow$ localization) [T].** Let $\lambda_i>0$ and let $h$ be polynomially bounded with a minimum. If $g(u)\ge q>0$ for all $u\in[1/2,1)$, then $h$ has a unique minimizer $n^\ast$, $h(n)\ge h(n^\ast)+q$ for $n\ne n^\ast$, and
$$|n^\ast|+1\ \le\ (\bar n_0+1)\exp\Big(\frac{2\Lambda_1^2}{q^2}\Big(1+\frac{\ell}{2q}\Big)\Big),\qquad \bar n_0=\frac{2}{\lambda_{\min}}\Big(\pi_D+\sum_i\lambda_i|\alpha_i|^2\Big). \tag{4.2}$$
(If some $\alpha_i=0$, mode $i$ decouples and stays in $|0\rangle$; the bound still holds, and we assume $\alpha_i\ne0$ in the proof.)

*Proof.* *Uniqueness and isolation.* For any $m\neq n^\ast$, where $n^\ast$ is a minimizer, the trial space $\mathrm{span}\{|n^\ast\rangle,|m\rangle\}$ gives $E_1(u)\le(1-u)C_m+u\,h(m)$, while $E_0(u)\ge u\,h(n^\ast)$. So $q\le g(u)\le(1-u)C_m+u(h(m)-h(n^\ast))$, and $u\to1$ gives $h(m)\ge h(n^\ast)+q$.
*Step 1 (derivative of $\bar n$).* $\bar n$ is differentiable on $(0,1)$ (the map $u\mapsto N\varphi(u)$ is analytic, since $D_\ast\subset D(N)$ with a graph-norm bound), and $\varphi_u\in D_\ast$, so $\bar n'=2\langle\varphi_u,N\varphi\rangle=2\langle\varphi_u,(1-P)N\varphi\rangle$.
*Step 2.* From $(1-u)H_I\varphi+uH_P\varphi=E_0\varphi$ we get $(1-P)H'\varphi=-u^{-1}(1-P)H_I\varphi$. With $H_I=L+V$, Lemma 4.2 and $\|V\varphi\|\le2\Lambda_1\sqrt{\bar n+1}$,
$$\|\varphi_u\|\le\frac{\|(1-P)H_I\varphi\|}{u\,g}\le\frac{2\Lambda_1\sqrt{\bar n+1}}{u\,g}\Big(1+\frac{(1-u)\ell}{g}\Big).$$
*Step 3.* Combining with Lemma 4.2, for $u\in[1/2,1)$:
$$\frac{d}{du}(\bar n+1)\le\frac{8\Lambda_1^2(1-u)}{u\,g^2}\Big(1+\frac{(1-u)\ell}{g}\Big)(\bar n+1)\le\frac{16\Lambda_1^2}{q^2}\Big(1+\frac{\ell}{2q}\Big)(1-u)(\bar n+1).$$
Since $\int_{1/2}^1(1-u)\,du=1/8$, Grönwall gives $\bar n(u)+1\le(\bar n(1/2)+1)\exp(2\Lambda_1^2(1+\ell/(2q))/q^2)$ for all $u\in[1/2,1)$.
*Step 4 (start).* At $u=1/2$: $\frac12\langle H_I\rangle_\varphi\le E_0(1/2)\le\frac12\pi_D$ (trial vector $|\alpha\rangle$), and Lemma 2.1(b) gives $\frac{\lambda_{\min}}2\bar n\le\langle H_I\rangle+\sum_i\lambda_i|\alpha_i|^2$, so $\bar n(1/2)\le\bar n_0$.
*Step 5 (end).* $u\langle H_P\rangle_\varphi\le E_0(u)\le(1-u)L(n^\ast)+u\,h(n^\ast)$, and $H_P\ge h(n^\ast)P^\ast+(h(n^\ast)+q)(1-P^\ast)$ with $P^\ast=|n^\ast\rangle\langle n^\ast|$. Hence $1-|\langle n^\ast|\varphi(u)\rangle|^2\to0$, and since both vectors are nonnegative, $\varphi(u)\to|n^\ast\rangle$ in $\ell^2$. By Fatou, $|n^\ast|=\sum_n|n||\langle n|n^\ast\rangle|^2\le\liminf_{u\to1}\bar n(u)$. $\square$

Steps 2–3 are checked numerically on box truncations in [V 7, V 10].

### 4.2 Consequences

**Corollary 4.5 (no computable gap bound; tie-broken model) [T].** Fix $K\ge9$, computable $\lambda_i>0$, $\alpha_i\ne0$, a tie-breaker $b$ and $\delta$ as in §2.3. Every instance $H^\delta_D(u)=(1-u)H_I+uH_P^\delta$ has $\Delta_{\min}(D)>0$. Nevertheless there is no computable $g:\mathbb Z[x_1,\dots,x_K]\to\mathbb Q_{>0}$ with $g(D)\le\Delta_{\min}(D)$ for all $D$, and not even one with $g(D)\le\inf_{u\in[1/2,1)}g_D(u)$. For every computable $g$, the inequality $\Delta_{\min}(D)<g(D)$ holds for infinitely many $D$.

*Proof.* Positivity: Proposition 2.4 and Lemma 2.5. Given such a $g$, the bound (4.2), with $\pi_D=\langle\alpha|H^\delta_P|\alpha\rangle$ computable from $D$ (Poisson moments of a polynomial plus a bounded computable term), gives a computable $R(D)\ge|n^\ast_D|$. By Lemma 2.5, $D$ has a zero iff some $n$ with $|n|\le R(D)$ satisfies $D(n)=0$, which is a finite check. This would decide Hilbert's tenth problem, contradicting MRDP. If $\Delta_{\min}(D)<g(D)$ held for only finitely many $D$, a finite table would repair $g$. $\square$

**Corollary 4.6 (Kieu's $H_P=D^2$ without perturbation) [T].** Let $S_1=\{D:\Delta_{\min}(D)>0\}=\{D: D^2$ has a unique minimizer$\}$ (Proposition 2.4). If a partial computable $g$, defined on $S_1$, satisfies $0<g\le\Delta_{\min}$ there, then Hilbert's tenth problem is decidable as a promise problem on $S_1$. In particular the size of the unique zero of every equation with exactly one zero in $\mathbb N^K$ would be computably bounded in terms of the equation. This is impossible if every computably enumerable set has a single-fold Diophantine representation (for then the zeros of such a representation of the halting set would be computably bounded, deciding the halting set). Whether single-fold representations exist is a well-known open problem [K; 7, 20].

**Corollary 4.7 (a rigorous, weak upper bound on the gap) [T].** Under the hypotheses of Theorem 4.1, with $X=(|n^\ast|+1)/(\bar n_0+1)>1$,
$$\inf_{u\in[1/2,1)}g(u)\ \le\ \max\Big\{\frac{2\Lambda_1}{\sqrt{\ln X}},\ \Big(\frac{2\Lambda_1^2\ell}{\ln X}\Big)^{1/3}\Big\}.$$
*Proof.* With $q$ the infimum, (4.2) gives $\ln X\le2\Lambda_1^2/q^2+\Lambda_1^2\ell/q^3\le2\max\{2\Lambda_1^2/q^2,\Lambda_1^2\ell/q^3\}$. $\square$

For fixed positive constants the bound decays only like $(\ln|n^\ast|)^{-1/3}$ as $|n^\ast|\to\infty$, since the cube-root term eventually dominates. It is far from the super-exponential decay seen in practice (§8; [5]), but it is unconditional, holds in infinite dimensions for every $D$ and any number of modes, and it suffices for non-computability because $|n^\ast_D|$ grows faster than any computable function of $D$.

---

## 5. The kinematic system

**Theorem 5.1 (Theorem D) [T].** Fix computable $\lambda_i>0$, $\alpha_i\ne0$.
(a) For rational $u\in[0,1)$, $E_0^D(u)$ is computable uniformly in $(D,u)$: with $E_0^M$ the least eigenvalue of $P_MH(u)P_M$, $\mu_M=(1-u)(\lambda_{\min}(M+1)/2-\sum_i\lambda_i|\alpha_i|^2)$ and $\hat m=(2E_0^M+2c_{KR})/(\lambda_{\min}(1-u))+1$,
$$E_0^M-2(1-u)\Lambda_1\hat m^2(M+1)^{-3/2}\ \le\ E_0(u)\ \le\ E_0^M\qquad\text{whenever }\mu_M\ge E_0^M .$$
(b) Given in addition a rational $q\le g(u)$, the ground state $\varphi(u)$ is computable uniformly in $(D,u,q)$. Given a rational $q\le\inf_{[1/2,1)}g$, the minimizer $n^\ast$ and $E_0(1)=h(n^\ast)$ are computable from $(D,q)$, and $u\mapsto E_0(u)$ is computable on $[0,1]$ uniformly in $(D,q)$.
(c) For $h=D^2$, the map $D\mapsto E_0^D(1)=\min D^2$ is not computable; no algorithm outputs a rational within $1/3$ of it. The sequence $j\mapsto E_0^D(1-2^{-j})$ is computable uniformly in $(D,j)$ and converges to the integer $E_0^D(1)$, but there is no computable $k(D)$ with $|E_0^D(u)-E_0^D(1)|<1/3$ for all $u\ge1-2^{-k(D)}$.

*Proof.* (a) Upper bound: min-max for the compression. Lower bound: let $\varphi$ be the ground state ($u<1$) and $\varphi=P_M\varphi+Q\varphi$. Then $\langle P_M\varphi,HP_M\varphi\rangle\ge E_0^M\|P_M\varphi\|^2$; $\langle Q\varphi,HQ\varphi\rangle\ge\mu_M\|Q\varphi\|^2$ by Lemma 2.1(b), $H_P\ge0$ and $N\ge M+1$ on $\mathrm{Ran}\,Q$; and the cross term involves only the edges between the layers $M$ and $M+1$, so $|2\mathrm{Re}\langle P_M\varphi,HQ\varphi\rangle|\le2(1-u)\Lambda_1\sqrt{M+1}\|\chi_M\varphi\|\|\chi_{M+1}\varphi\|\le2(1-u)\Lambda_1\sqrt{M+1}\,\|(N+1)\varphi\|^2/(M+1)^2$. Finally $\|(N+1)\varphi\|\le\|L\varphi\|/\lambda_{\min}+1\le\|G_u\varphi\|/(\lambda_{\min}(1-u))+1\le\hat m$ by Lemma 2.1(c) and $E_0\le E_0^M$. The least eigenvalue of a Hermitian matrix with computable entries is computable (Weyl's inequality reduces it to rational matrices, where bisection with exact Sylvester inertia counts works). [V 5]
(b) For the box ground vector $\varphi^M$ (positive), $\|(H-E_0^M)\varphi^M\|=(1-u)\|(1-P_M)V\varphi^M\|\le(1-u)\Lambda_1\sqrt{M+1}\|\chi_M\varphi^M\|\le(1-u)\Lambda_1\hat m/\sqrt{M+1}$ (the bound of (a) applies to $\varphi^M$, because the compressed hopping obeys the same relative bound). With $\epsilon_M$ the bracket width from (a), the spectral theorem gives $\|(1-P)\varphi^M\|\le\|(H-E_0^M)\varphi^M\|/(q-\epsilon_M)$, and both vectors are positive. At $u=1$, Theorem 4.1 gives a computable box containing $n^\ast$; choose the minimizer of $h$ in it (values of $h$ at distinct points are distinct in the tie-broken case, and are integers for $D^2$). Uniform computability on $[0,1]$ follows from the moduli in Lemma 2.2: $E_0(u)\le u\pi_D$ near $0$; $|E_0(u)-E_0(1)|\le(1-u)\max\{h(n^\ast),L(n^\ast)\}$ near $1$, computable once $n^\ast$ is; and the multiplicative modulus of Lemma 2.2(i) in between.
(c) A rational within $1/3$ of $\min D^2\in\mathbb N$ decides whether $D$ has a zero (MRDP). Computability of the sequence is (a), and convergence is Lemma 2.2(ii). A computable $k$ as stated would yield $E_0(1)$ to within $1/3+1/6$ by (a) with accuracy $1/6$, and then rounding to the nearest integer would decide H10. $\square$

**Interpretation.** Kieu's continuation procedure [1, p. 5] is, at every $u<1$, a Turing-computable process (part (a)), and part (b) shows that it extends to $u=1$ exactly when a lower bound $q$ on the gap is supplied; Corollary 4.5 shows that no such $q$ is computable from $D$. "Built-in infinite precision" at $s=1$ is real — an approximation within $1/3$ would suffice — but it is never obtained, because the remaining information is the rate of convergence. Part (c) is the classical fact that a limit-computable integer need not be computable, applied to Kieu's specific sequence. Kieu's system (15) for *excited* levels needs non-crossing of all levels, which we neither use nor claim: only the ground state is guaranteed simple for $u<1$ (Lemma 2.3), and at $u=1$ excited levels of $D^2$ are typically degenerate.

---

## 6. An adiabatic theorem with computable constants

The standard adiabatic theorems [25,26,27,28] need $H'(s)$ to be bounded, or $H(s)$-bounded with constants uniform in $s$, on an $s$-independent domain. Here $H'=f'(H_P-H_I)$, and the operator domain is $D(N)$ at $s=0$, $D(N)\cap D(H_P)$ inside, and $D(H_P)$ at $s=1$; $\|H_P\tilde R(u)\|\to\infty$ as $u\to0$ whenever $\deg D^2>1$. The following version uses only vectors.

**Theorem 6.1 (Theorem E) [T].** Let $\lambda_i>0$, $\alpha_i\neq0$, $h$ polynomially bounded ($c_h$, $d$), $f\in C^2[0,1]$ nondecreasing with $f(0)=0$, $f(1)=1$ and $0<f(s)<1$ for $0<s<1$, and suppose $g(u)\ge q>0$ for all $u\in[0,1]$. Let $n^\ast$ be the (unique) minimizer of $h$. Then for every $\tau>0$
$$\big|\langle n^\ast|\psi(\tau)\rangle\big|^2\ \ge\ 1-\frac{2B}{\tau},\qquad B=\big(2\|f'\|_\infty+\|f''\|_\infty\big)\bar Y+\|f'\|_\infty^2\,\bar Y_u,$$
where $\bar Y\ge\sup_{0<u<1}\|\tilde R\varphi_u\|$ and $\bar Y_u\ge\sup_{0<u<1}\|\partial_u(\tilde R\varphi_u)\|$ are the explicit majorants of §6.3, computable from $(D,q)$ (with $\lambda,\alpha$ fixed).

### 6.1 The integration-by-parts identity

**Lemma 6.2 [T].** Let $\Phi(s)=\varphi(f(s))$, $E(s)=E_0(f(s))$, $\theta(s)=\int_0^sE$, $X(s)=f'(s)\tilde R\varphi_u(f(s))$, and let $\psi(s)$ solve $i\partial_s\psi=\tau H(f(s))\psi$, $\psi(0)=|\alpha\rangle$ (Theorem 3.1 in rescaled time). Put $a(s)=e^{i\tau\theta(s)}\langle\Phi(s),\psi(s)\rangle$. Then, provided $\sup_{(0,1)}\|X\|<\infty$ and $\int_0^1\|X_s\|<\infty$,
$$|1-a(1)|\le\frac1\tau\Big(2\sup_{(0,1)}\|X\|+\int_0^1\|X_s\|\,ds\Big),\qquad 1-|\langle n^\ast|\psi(1)\rangle|^2\le2|1-a(1)|.$$
*Proof.* On $(0,1)$, $\Phi$ and $\psi$ are $C^1$ with values in $D(H)$, so $a'=e^{i\tau\theta}\langle\Phi_s,\psi\rangle$ (the terms $\pm i\tau E\langle\Phi,\psi\rangle$ cancel by self-adjointness). Since $\Phi_s\perp\Phi$, we have $\Phi_s=(H-E)X$, and $\langle\Phi_s,\psi\rangle=\langle X,(H-E)\psi\rangle=\langle X,\frac i\tau\psi_s-E\psi\rangle$. Hence $a'=\frac i\tau\big[(e^{i\tau\theta}\langle X,\psi\rangle)'-e^{i\tau\theta}\langle X_s,\psi\rangle\big]$. Integrate over $[s_0,s_1]\subset(0,1)$ and let $s_0\to0$, $s_1\to1$. Here $a$ is continuous on $[0,1]$, because $\varphi(u)\to|\alpha\rangle$ as $u\to0$ (from $\langle H_I\rangle_\varphi\le u\pi_D/(1-u)$ and the gap $\lambda_{\min}$ of $H_I$) and $\varphi(u)\to|n^\ast\rangle$ as $u\to1$ (Step 5 of Theorem 4.1), all vectors being positive; and $a(0)=1$. Finally $1-|a|^2\le2(1-|a|)\le2|1-a|$ and $|a(1)|=|\langle n^\ast|\psi(1)\rangle|$. $\square$

### 6.2 Moment and resolvent estimates

Let $c_k=k(1+2^{k-1})\Lambda_1$. Then $\|[V,(N+1)^k]w\|\le c_k\|(N+1)^{k-1/2}w\|$, by the explicit action of $a_i,a_i^\dagger$ on $(N+1)^k$.

**Lemma 6.4 (moments of gapped ground states) [T].** For $u\in(0,1)$ and integers $k\ge1$, with $m_k=\|(N+1)^k\varphi\|$:
$m_k\le\beta_k^2m_{k-1}$, where $\beta_k=\sqrt{\bar n+1}+(1-u)c_k/g$.
*Proof.* With $A=(N+1)^k$: $(1-P)A\varphi=(1-u)\tilde R[V,A]\varphi$, so $\|A\varphi\|\le\langle\varphi,A\varphi\rangle+(1-u)c_k\|(N+1)^{k-1/2}\varphi\|/g$. Also $\langle\varphi,A\varphi\rangle\le\sqrt{\bar n+1}\,\|(N+1)^{k-1/2}\varphi\|$ and $\|(N+1)^{k-1/2}\varphi\|^2\le m_km_{k-1}$. $\square$

**Lemma 6.5 (weighted reduced resolvent) [T].** For $u\in(0,1)$, $v\in\mathcal S$ and $w=\tilde Rv$: $w\in\mathcal S$ and, for integers $k\ge1$,
$$\|(N+1)^kw\|\le\frac2g\|(N+1)^kv\|+\frac4g\|(N+1)^k\varphi\|\,\|v\|+\frac{c_k^2}{g^2}\|(N+1)^{k-1}w\| .$$
*Proof.* $w\in\mathcal S$ by Lemma 2.3(a). With $A=(N+1)^k$, $(H-E_0)Aw=A(1-P)v+(1-u)[V,A]w$, so $\|Aw\|\le\|A\varphi\|\|w\|+g^{-1}(\|Av\|+\|A\varphi\|\|v\|+c_k\|(N+1)^{k-1/2}w\|)$. Use $c_kg^{-1}\|(N+1)^{k-1/2}w\|\le\frac12\|Aw\|+\frac{c_k^2}{2g^2}\|(N+1)^{k-1}w\|$ and $\|w\|\le\|v\|/g$. $\square$

[V 8–9] check both lemmas on box eigenvectors.

### 6.3 The majorant

Let $\bar n_{\max}+1=(\bar n_0+1)\exp(2\Lambda_1^2(1+\ell/(2q))/q^2)$. Then $\bar n(u)\le\bar n_{\max}$ on $(0,1)$: on $(0,1/2]$ by Step 4 of Theorem 4.1 (where $\langle H_I\rangle\le u\pi_D/(1-u)\le\pi_D$), and on $[1/2,1)$ by Step 3. Define recursively:
* $M_0=1$, $M_k=M_{k-1}(\sqrt{\bar n_{\max}+1}+c_k/q)^2$ (so $m_k\le M_k$ and $m_{k+1/2}\le M_{k+1}$);
* $c_I^{(j)}=\ell+\sum_i\lambda_i|\alpha_i|^2+(1+2^j)\Lambda_1$ and $A_j=(c_h+c_I^{(j)})M_{j+d}\ \ge\|(N+1)^jH'\varphi\|$;
* $F_0=A_0/q$, $F_k=\frac2qA_k+\frac4qM_kA_0+\frac{c_k^2}{q^2}F_{k-1}$ (so $\|(N+1)^k\varphi_u\|\le F_k$, by Lemma 6.5 with $v=H'\varphi$);
* $G_0=F_0/q$, $G_k=\frac2qF_k+\frac4qM_kF_0+\frac{c_k^2}{q^2}G_{k-1}$ (so $\|(N+1)^kY\|\le G_k$ for $Y=\tilde R\varphi_u$);
* $\bar Y=G_0$ and, with $c_0'=c_h+c_I^{(0)}$,
$$\bar Y_u=\frac{c_0'G_d}{q}+\frac{3A_0F_0}{q^2}+F_0G_0+\frac{2c_0'F_d}{q^2}.$$

*Justification of $\bar Y_u$.* Differentiating $(H-E_0)\tilde R=1-P$ and $P\tilde R=0$ gives $\tilde R_u=-\tilde R(H'-E_0')\tilde R-\tilde RP_u-P_u\tilde R$. Since $P_u\varphi_u=\|\varphi_u\|^2\varphi$, $\tilde R\varphi=0$ and $\langle\varphi,Y\rangle=0$, we get $\tilde R_u\varphi_u=-\tilde RH'Y+E_0'\tilde R^2\varphi_u-\langle\varphi_u,Y\rangle\varphi$. Differentiating (4.1) ($H''=0$ in the variable $u$) gives $\varphi_{uu}=-2\tilde RH'\varphi_u+2E_0'\tilde R\varphi_u-\|\varphi_u\|^2\varphi$, so $\tilde R\varphi_{uu}=-2\tilde R^2H'\varphi_u+2E_0'\tilde R^2\varphi_u$. Then $Y_u=\tilde R_u\varphi_u+\tilde R\varphi_{uu}$. Use $\|H'w\|\le c_0'\|(N+1)^dw\|$, $|E_0'|\le A_0$, $\|\varphi_u\|\le F_0$ and $\|\tilde R\|\le1/q$. $\square$

*Proof of Theorem 6.1.* $X=f'Y$ and $X_s=f''Y+f'^2Y_u$, so Lemma 6.2 applies with $2\sup\|X\|+\int\|X_s\|\le B$. Every quantity in the recursion is an explicit expression in $q$, $\pi_D$, $c_h$, $d$, $\lambda$, $\alpha$ and $f$; $\pi_D$ is a finite Poisson moment of a polynomial (plus a bounded computable term in the tie-broken case). $\square$

[V 11] evaluates, for $D=x-2$ ($K=1$, $\lambda=1$, $\alpha=1.2$, $q\approx0.89$), the box value of $2\sup\|X\|+\int\|X_s\|$ ($\approx10.0$), checks $1-p\le2B/\tau$ along simulated evolutions, and evaluates the majorant ($\approx10^{18.2}$): it is finite and computable, but astronomically pessimistic.

**Corollary 6.3 [T].** In the tie-broken model with $f\in C^2$ and all $\alpha_i\ne0$, for every $D$ and every $\tau>4B(D,\Delta_{\min}(D))$, the occupation of $|n^\ast_D\rangle$ exceeds $1/2$; Kieu's search (Theorem 7.3(iii)) halts on every input. Its halting time is therefore a total computable function of $D$ (run KS and count steps), and so is the experiment time at which it stops. This does not contradict Theorem 7.3(ii), which excludes a computable experiment time with a guaranteed (computably bounded-below) success probability: KS may stop at a confidently wrong occupation, and by Theorem 7.3(iii) it does so for infinitely many $D$ (Corollary 7.4). We distinguish three times: the time at which some occupation first exceeds $1/2$ (computable), the time at which a correct occupation exceeds $1/2$, and a sufficient adiabatic time (neither has a computable bound). Combined with Corollary 4.5, this gives a second proof that $\Delta_{\min}$ has no computable lower bound: a computable $q(D)\le\Delta_{\min}(D)$ would make $T(D)=4B(D,q(D))+1$ a computable correct readout time.

---

## 7. Readout: what a Turing machine can do with Kieu's equation

### 7.1 Two-level reduction and the diabatic bound

**Proposition 7.1 [T].** Suppose that in some orthonormal basis $H(s)=G(s)+C(s)$, with $G(s)$ diagonal and $\|C(s)\|\le c(s)$, $c\in L^1$. Then for every basis vector $|d\rangle$ and every $\tau$, $|\langle d|\psi(\tau)\rangle|\ge|\langle d|\psi(0)\rangle|-\tau\int_0^1c(s)\,ds$. For the two-level crossing $H(s)=\begin{pmatrix}\kappa(s-s_c)/2&\Delta/2\\ \Delta/2&-\kappa(s-s_c)/2\end{pmatrix}$ started in the diabatic state $|d\rangle$: $p_d(\tau)\ge(1-\tau\Delta/2)^2$ for $\tau<2/\Delta$.
*Proof.* In the interaction picture $\phi=e^{i\tau\int G}\psi$ one has $\|\phi(1)-\phi(0)\|\le\tau\int\|C\|$, and diagonal phases do not change $|\langle d|\cdot\rangle|$. $\square$

In the infinite-time Landau–Zener problem the diabatic survival probability is exactly $e^{-\pi\Delta^2\tau/(2\kappa)}$ [K; 29,30], and Hagedorn proved the adiabatic-limit version with small gaps [K; 31] (see also [K; 32]). So a crossing of gap $\Delta$ and diabatic slope $\kappa$ is passed diabatically with probability $>1/2$ unless $\tau\gtrsim2\kappa\ln2/(\pi\Delta^2)$; [V 17] checks both the rigorous bound and the LZ value. In Kieu models the ground state reaches a decoy $d$ (small $c_d$, $h_d>0$) and then crosses to the solution $\sigma$ through a Feshbach coupling that is exponentially small in the Fock distance [5, Thms 1–2], which is how decoys capture the evolution. Note that the literal criterion (19) of [1] already fails at small $\tau$ whenever $\max_np_n(0)>1/2$ is attained at some $n\ne n^\ast$ (Proposition 7.1 with $C=(1-f)V$ restricted to a box, plus Lemma 3.4). Kieu's later formulation [11,12] excludes this by requiring all initial occupations to be $<1/2$.

### 7.2 The main readout theorem

**Theorem 7.3 (Theorem B) [T].** Fix computable $\lambda_i>0$, $\alpha_i$ and $f$ (continuous, nondecreasing), and $h=D^2$ or $h=h_\delta$; let $K\ge9$. Let $p^D_n(\tau)=|\langle n|\psi_D(\tau)\rangle|^2$ and $Z_D=\{n:D(n)=0\}$.
(i) $(D,\tau)\mapsto p^D(\tau)\in\ell^1(\mathbb N^K)$ is computable, and so is $(D,\tau)\mapsto P_D(\tau):=\sum_{n\in Z_D}p^D_n(\tau)$.
(ii) For all computable $T:\mathbb Z[x]\to\mathbb Q_{>0}$ and $c:\mathbb Z[x]\to\mathbb Q_{>0}$ there is a $D$ with a zero such that $P_D(T(D))<c(D)$. In words: no computable running time makes a single run of Kieu's experiment exhibit a solution with probability bounded below by any computable positive function, and no computable $T$ satisfies "$\tau\ge T(D)\Rightarrow$ readout correct".
(iii) Kieu's procedure KS — dovetail over $(\tau,n,m)\in\mathbb Q_{>0}\times\mathbb N^K\times\mathbb N$, compute $p_n^D(\tau)$ to within $2^{-m}$, halt with output "$D$ has a zero iff $D(n)=0$" as soon as the approximation exceeds $1/2+2^{-m}$ — is a Turing machine. For every decidable class $S$ on which Hilbert's tenth problem is undecidable, KS diverges or answers wrongly on some $D\in S$.

*Proof.* (i) From Theorem 3.1(iii), $\|p-\tilde p\|_1\le2\|\psi-\tilde\psi\|$. For $P_D$: with $\|\psi-\tilde\psi\|\le\epsilon$ and $\tilde\psi$ finitely supported, $\tilde P=\sum_{n\in\mathrm{supp}\tilde\psi,D(n)=0}|\tilde\psi_n|^2$ is computable and $|P_D-\tilde P|\le2\epsilon$, since $\big|\|\chi_Z\psi\|-\|\chi_Z\tilde\psi\|\big|\le\epsilon$. (ii) Otherwise compute $\tilde P$ with $\epsilon=c(D)/8$: if $D$ has no zero then $P_D=0$ and $\tilde P\le c/4$; if it has one then $\tilde P\ge3c/4$. This decides H10. (iii) KS is a Turing machine by (i). If it halted correctly on all of $S$, it would decide H10 on $S$. $\square$

Theorem 7.3(ii) is the unconditional form of Smith's Theorem 5 [13]: the Church–Turing hypothesis on "the system" is replaced by Theorem 3.1. It also contains the statement that no computable time bound exists (Smith's Theorem 4 is a disjunction between this and a failure of the thesis).

**Corollary 7.4 (Theorem F: criterion (19) fails infinitely often) [T].** In the tie-broken model with computable $\lambda_i>0$, $\alpha_i\ne0$ (for instance chosen so that all initial occupations are $<1/2$) and computable $f\in C^2$, there are infinitely many $D$ for which some $\tau>0$ and some $n\ne n^\ast_D$ satisfy $p^D_n(\tau)>1/2$, i.e. criterion (19) fails.
*Proof.* By Corollary 6.3, KS halts on every $D$. If (19) held for all $\tau$ for a given $D$, KS would output $n^\ast_D$ on $D$, which is correct by Lemma 2.5. Theorem 7.3(iii) with $S$ the set of all $D$, together with a finite-table argument, gives infinitely many exceptions. $\square$

This is non-constructive. It does not tell us whether Kieu's additional hypothesis $\langle e(s)|H_P-H_I|g(s)\rangle\ne0$ [11] holds for the exceptional $D$: that hypothesis concerns the whole infinite-dimensional path and is not checkable in general.

### 7.3 Explicit examples

**Lemma 7.5 (midpoint exponential integrator) [T].** For $H(t)=A+(t/\tau)B$ on a finite-dimensional space and a step $\delta$ with midpoint $t_m$, $\|U(t_0+\delta,t_0)-e^{-i\delta H(t_m)}\|\le\frac{\delta^3}{12\tau}\|[A,B]\|+\frac{\delta^4}{32\tau^2}\|B\|^2$. Over $[0,\tau]$ the errors add.
*Proof.* With $W(t)=e^{i(t-t_0)H_m}U(t,t_0)$ we have $iW'=K(t)W$, $K(t)=(t-t_m)e^{i(t-t_0)H_m}\dot He^{-i(t-t_0)H_m}$, $\dot H=B/\tau$. The second Dyson term is bounded by $\frac12(\int\|K\|)^2=\delta^4\|\dot H\|^2/32$. In the first, expand the conjugated $\dot H$ around $t-t_0=\delta/2$: the zeroth-order term integrates to zero against $t-t_m$, and the remainder is at most $\int|t-t_m|^2\|[H_m,\dot H]\|=\frac{\delta^3}{12}\|[A,B]\|/\tau$. $\square$

*Example 1 (infinite-dimensional HW model, Kieu's extra condition satisfied on a grid) [C, V 13a, V 14].* $K=1$, $D(x)=(x-4)(x+2)=x^2-2x-8$, $\lambda=1$, $\alpha=1$, $f(s)=s$, $\tau=5$. The unique zero in $\mathbb N$ is $x=4$, so $|4\rangle$ is the nondegenerate ground state of $H_P$. The initial occupations are at most $e^{-1}=0.368<1/2$. In the box $M=10$ with $6\times10^4$ midpoint steps, the computed final occupations are $p_0=0.63412$ and $p_4=0.12165$. Error budget for the infinite-dimensional state: integration error (Lemma 7.5, with Frobenius norms) $7.1\times10^{-6}$; truncation (Lemma 3.4, where the edge amplitude between grid points is enveloped by the comparison principle $\frac d{dt}|\psi_n|\le\sum_mW_{nm}|\psi_m|$) $1.8\times10^{-3}$; initial tail $1.0\times10^{-4}$; floating-point rounding: an allowance of $10^{-13}$ per step, monitored through eigendecomposition residuals sampled every 1000 steps ($\le2\times10^{-12}$), but **not validated** — we have no proved per-step rounding bound, and the rounding error is not propagated into the boundary-flux integral of the truncation term. Granting this allowance, $p_0(5)\ge0.630>1/2$; without it, the computation is strong numerical evidence, not a proof. The criterion declares $|0\rangle$, with $h(0)=64$, to be the ground state, i.e. "no solution". On a $4000$-point grid of $s\in[0,1)$, with the sign of $|e(s)\rangle$ tracked by continuity, $|\langle e|H_P-H_I|g\rangle|\ge2.0$ and there is no sign change [V 14]. So Kieu's extra condition of [11] holds *on the grid*; it is not proved on the whole interval.

*Example 1′ (stronger decoy) [C, V 13b, V 14].* $D(x)=(x-5)(x+1)$, $\lambda=1$, $\alpha=1.2$ (initial occupations $\le0.341$), $\tau=100$, box $M=10$, $3\times10^5$ steps: $p_0=0.96510$, $p_5=0.03344$, error budget $0.037$ (same caveat on rounding), so $p_0(100)\approx0.97$ with budget-based lower value $0.89$ as numerical evidence for the infinite-dimensional model; the result is the same in the box $M=16$. The mechanism is tunnelling through the barrier $h(n)=(n-5)^2(n+1)^2$ between $n=0$ and $n=5$ (minimal gap $0.056$, §8). Here $\langle e|H_P-H_I|g\rangle$ has an isolated sign change near $s\approx0.056$, so this example refutes only the unqualified criterion (19) of [1] together with the initial-occupation hypothesis, not the version of [11].

*Example 2 ($su(1,1)$ box model) [C, V 15].* For $y^2=x^3-2$ in the box $9\times9$ of [4,5], with $z=2$ (all initial occupations $\le0.172<1/2$, unlike $z=1$, where the initial state has occupation $0.527$ on $|0,0\rangle$ [5, §7]) and $T=50$, the decoy $|1,0\rangle$ ends with occupation $0.995$, and the solution $|3,5\rangle$ with $2.5\times10^{-6}$. This is numerical (step-halving), not certified.

*Earlier counterexamples.* Smith [13] gave 4- and 5-level examples with decoy occupations up to $0.99999$; Kieu [11] attributes them to failure of his extra condition and to truncation effects, and conjectures that violations are impossible in infinite dimensions. Corollary 7.4 shows that in infinite dimensions the unqualified criterion fails for infinitely many tie-broken instances. Example 1 is numerical evidence for an infinite-dimensional failure that satisfies Kieu's initial-occupation hypothesis exactly and the condition of [11] on a finite-box grid. [V 14] tests only that ground/first-excited condition on the grid; it certifies neither the condition of [11] nor the stronger all-pairs condition of [12] along the infinite-dimensional path. The truncation part of the budget covers the full Fock space, but the budget as a whole is not a validated bound (rounding).

---

## 8. Two univariate families [C]

For univariate $D$ the zeros are bounded by Cauchy's bound, so $n^\ast$ is computable and Theorem 4.1 produces no obstruction. Nevertheless the gap can be tiny. With $K=1$, $\lambda=1$, $\alpha=1.2$, $f(s)=s$:

* $D_N=x-N$: there is no barrier, and the ground state moves one quantum at a time. The minimal gap decreases slowly: $0.829,0.894,0.920,0.788,0.658,0.587$ for $N=1,2,5,10,20,30$, independently of the box [V 16a].
* $D_N=(x-N)(x+1)$: the decoy $|0\rangle$ and the solution $|N\rangle$ are separated by the barrier $h(n)=(n-N)^2(n+1)^2$; the crossing occurs near $s\approx1/(N+1)$. Gaps computed in high precision (Sturm bisection with 20–40 digits) decay super-exponentially, $\ln(1/\Delta)\approx c_1N\ln N+c_2N+c_3$ with $c_1\approx2.9$, $c_2\approx-5.0$, $c_3\approx4.6$ (least squares over $4\le N\le12$, $R^2=0.9999$ [V 16b]); for instance $\Delta\approx3.1\times10^{-10}$ at $N=10$ and $\approx2\times10^{-14}$ at $N=12$. The gap is box-independent to at least 8 digits [V 16c], interval Sturm counts certify upper bounds on the minimal gap of the truncated path [V 16d], and the leading path (Brillouin–Wigner) formula $2\prod_{j<N}|e_j|/\prod_{0<k<N}(d_k-E_c)$ reproduces the exact gap [V 16e], as in [5]. Double-precision scans saturate near $10^{-8}$ for $N\ge9$; this is the artefact explained in [5, §2.2].

So super-exponentially small gaps already occur in decidable families. What Theorem 4.1 adds is that, for multivariate $D$, the gap is tied to the location of the ground state, whose size is not computably bounded in terms of $D$. For the family $D_N=x-N$ the bound (4.2) is not informative, because $\pi_D\approx N^2$ already exceeds $|n^\ast|=N$. Its strength lies in families where $n^\ast$ is hidden far behind decoys.

---

## 9. The dichotomy, and which hypotheses are checkable

The task posed by Kieu's dynamical approach can be stated as: *either the gap admits no computable lower bound, or some hypothesis of the adiabatic theorem fails.* We have resolved it for the HW model.

| Hypothesis | Status | Checkable from $D$? |
|---|---|---|
| Self-adjointness, unique strong solution, computable evolution | proved for all $D$ (Lemma 2.1, Thm 3.1) | not needed |
| Simple ground state for $u<1$ | proved, $\alpha_i\ne0$ (Lemma 2.3) | not needed |
| Unique ground state at $u=1$ | $\Leftrightarrow\Delta_{\min}>0$ (Prop. 2.4); automatic after tie-breaking (Lemma 2.5) | for $D^2$: "unique minimizer" is not decidable in general; for $h_\delta$: always true |
| Gap $\ge q$ on $[0,1]$ | true for some $q>0$ after tie-breaking | **no**: no computable $q(D)$ exists (Cor. 4.5) |
| Adiabatic theorem with computable constants | proved: $B(D,q)$ computable (Thm 6.1) | yes, *given* $q$ |
| Kieu's criterion (19) | false for infinitely many $D$ (Cor. 7.4); explicit failures supported numerically (Examples 1, 1′; rounding not validated) | — |
| Kieu's extra condition of [11], $\langle e|H'|g\rangle\ne0$ (ground/first excited) | holds on a box grid in Example 1, fails in Example 1′; the all-pairs condition of [12] is not tested | not in general |

So the first horn holds, and it holds for a structural reason (Theorem 4.1) rather than by default: the adiabatic theorem is valid with computable constants, and the failure lies entirely in the non-computability of $q$, and a computable gap lower bound would yield a computable bound on the solution size (Theorem 4.1) and a computable sufficient readout time (Theorem 6.1). We prove only these one-way implications. Corollary 3.3 together with Theorem 6.1 again starts from a gap bound; it does not construct a positive gap lower bound from a bound on the minimizing occupation, and we do not claim that converse. For the $su(1,1)$ realization we have Theorems 3.6 and 7.3, so no computable readout time exists, but our proofs of Theorems 4.1 and 6.1 do not extend: there $[H,N]$ grows like $N$ rather than $\sqrt N$, and the Grönwall inequality of Step 3 becomes superlinear. For $su(1,1)$ the gap statement therefore remains a genuine dichotomy: either there is no computable gap lower bound, or no adiabatic theorem holds with time computable from $(D,q)$.

---

## 10. Self-check of the proofs

* **Domains.** Every vector to which an unbounded operator is applied lies in $\mathcal S$: the dynamics (Theorem 3.1, by the moment bound), eigenvectors and reduced-resolvent images for $u<1$ (Lemma 2.3(a), Lemma 6.5), and the derivatives $\varphi_u,Y$ (analytic $D_\ast$-valued maps, then Lemma 6.5). The endpoints $u=0,1$, where the domain changes, are reached only through limits of scalar quantities ($a(s)$ in Lemma 6.2, $\bar n(u)$ in Theorem 4.1), justified by strong convergence of positive ground states and Fatou's lemma. No operator-norm bound on $H'$ is used.
* **Uniformity in $D$.** The truncation bound of Theorem 3.1(ii) is $D$-independent because $[H_P,N]=0$. In Theorems 4.1 and 6.1, $D$ enters only through $\pi_D$, $c_h$ and $d$, all computable from the coefficient list. The constants $\Lambda_1,\ell,\lambda_{\min}$ come from the fixed computable data.
* **Role of degeneracy.** Theorems 3.1 and 7.3 need no nondegeneracy; readout correctness is defined through the projector onto $Z_D$. Theorems 4.1 and 6.1 *derive* uniqueness and isolation of $n^\ast$ from the gap hypothesis. Unconditional non-computability of the gap needs the tie-broken $H_P$ (Lemma 2.5); for $H_P=D^2$ it is reduced to an open problem (Corollary 4.6).
* **Gauge and positivity.** All positivity arguments are made after the diagonal gauge of Lemma 2.1(e), which preserves occupations, $N$ and $H_P$. The real gauge gives $\langle\varphi,\varphi_u\rangle=0$.
* **Measurement and readout.** Readout means a projective measurement in the Fock basis. Probabilities are $2$-Lipschitz in the state, so the computability of $\psi$ transfers to the output distribution and to $P_D$ (Theorem 7.3(i)); "$p_n>1/2$" is semi-decidable, which is all KS uses.
* **Computability conventions.** All objects are computed via Cauchy names; we never test equality of reals. Every decision in the proofs is about integers ($D(n)=0$) or about strict inequalities with explicit margins.
* **What is numerical.** Examples 1, 1′, 2 and §8 are computations. Examples 1 and 1′ have explicit error budgets, but floating-point rounding is an unvalidated allowance (monitored, not bounded by a proof or by validated arithmetic), and it is not propagated into the boundary-flux integral. They are therefore numerical evidence, not rigorous lower bounds; no theorem of this paper depends on them. The interval certificates of [V 16d] (mpmath interval arithmetic [33]) concern truncated matrices.

## 11. Limitations

1. The majorant $B(D,q)$ of Theorem 6.1 and the localization bound (4.2) are astronomically pessimistic, about $10^{18}$ for a gap of order $1$ and $10^{305}$ for $q\approx4\times10^{-4}$ [V 10–11]. They serve computability, not prediction. The gap upper bound of Corollary 4.7 decays only like $(\ln|n^\ast|)^{-1/3}$.
2. Theorem 6.1 needs $f\in C^2$ and a gap bound on all of $[0,1]$, and it gives a $1/\tau$ rate for $1-p$, not the optimal one.
3. The unconditional "no computable gap bound" result is for the tie-broken $H_P^\delta$ (Kieu's own perturbative option), not for $H_P=D^2$, where it depends on an open problem.
4. For $su(1,1)$ only Theorems 3.6 and 7.3 are proved; the gap statements remain a dichotomy (§9).
5. Corollary 7.4 is non-constructive and does not address Kieu's extra condition. In Example 1 that condition is verified only on a grid of $s$-values, in floating point; Example 1′ violates it at one point.
6. The analyticity of the ground-state branch is quoted from Kato's perturbation theory [23,24]; we did not reprove it.
7. We use MRDP over $\mathbb N$; the case $K=9$ relies on [22]. Everything else holds for any fixed $K$.

---

## References

[1] T. D. Kieu, *Mathematical computability questions for some classes of linear and non-linear differential equations originated from Hilbert's tenth problem*, arXiv:math/0507109 (2005).
[2] K. Weihrauch, *Computable Analysis: An Introduction*, Springer (2000).
[3] M. B. Pour-El, J. I. Richards, *Computability in Analysis and Physics*, Springer (1989).
[4] Claude (Anthropic), operated by Juan Ospina, *Jacobi-symbol descent certificates for rank lower bounds and a height-to-resource obstruction for Kieu-type su(1,1) adiabatic hypercomputation, with a precise account of what such a device would give for Birch–Swinnerton-Dyer*, rStation birch_swinnerton_dyer_4 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/4/v1
[5] Claude (Anthropic), operated by Juan Ospina, *Positive-walk perturbation theory and certified numerics for avoided crossings of the su(1,1) Kieu algorithm on elliptic curves, with a conditional doubly exponential gap bound*, rStation computer_science_7 v1, https://rstation.ai/problems/computer_science/papers/7/v1
[6] Yu. V. Matiyasevich, *Enumerable sets are Diophantine*, Soviet Math. Dokl. 11 (1970) 354–358.
[7] Yu. V. Matiyasevich, *Hilbert's Tenth Problem*, MIT Press (1993).
[8] T. D. Kieu, *Computing the non-computable*, Contemp. Phys. 44 (2003) 51–71.
[9] T. D. Kieu, *A reformulation of Hilbert's tenth problem through quantum mechanics*, Proc. R. Soc. Lond. A 460 (2004) 1535–1545.
[10] T. D. Kieu, *Quantum adiabatic algorithm for Hilbert's tenth problem: I. The algorithm*, arXiv:quant-ph/0310052 (2003).
[11] T. D. Kieu, *On the identification of the ground state based on occupation probabilities: an investigation of Smith's apparent counterexamples*, arXiv:quant-ph/0602145 (2006).
[12] T. D. Kieu, *A mathematical proof for a ground-state identification criterion*, arXiv:quant-ph/0602146 (2006).
[13] W. D. Smith, *Three counterexamples refuting Kieu's plan for "quantum adiabatic hypercomputation"; and some uncomputable quantum mechanical tasks*, Appl. Math. Comput. 178 (2006) 184–193.
[14] B. Tsirelson, *The quantum algorithm of Kieu does not solve the Hilbert's tenth problem*, arXiv:quant-ph/0111009 (2001).
[15] A. Hodges, *Can quantum computing solve classically unsolvable problems?*, arXiv:quant-ph/0512248 (2005).
[16] A. Hagar, A. Korolev, *Quantum hypercomputation — hype or computation?*, Philos. Sci. 74 (2007) 347–363.
[17] K. Weihrauch, N. Zhong, *Computing Schrödinger propagators on Type-2 Turing machines*, J. Complexity 22 (2006) 918–935.
[18] K. Weihrauch, N. Zhong, *Is wave propagation computable or can wave computers beat the Turing machine?*, Proc. London Math. Soc. (3) 85 (2002) 312–332.
[19] A. Sicard, J. Ospina, M. Vélez, *Quantum hypercomputation based on the dynamical algebra su(1,1)*, arXiv:quant-ph/0602082 (2006).
[20] Yu. V. Matiyasevich, *Hilbert's tenth problem: what was done and what is to be done*, in: Contemp. Math. 270, AMS (2000) 1–47.
[21] T. S. Cubitt, D. Perez-Garcia, M. M. Wolf, *Undecidability of the spectral gap*, Nature 528 (2015) 207–211.
[22] J. P. Jones, *Universal Diophantine equation*, J. Symbolic Logic 47 (1982) 549–571.
[23] T. Kato, *Perturbation Theory for Linear Operators*, Springer (1966; reprint 1995).
[24] M. Reed, B. Simon, *Methods of Modern Mathematical Physics*, Vols. II (1975) and IV (1978), Academic Press.
[25] T. Kato, *On the adiabatic theorem of quantum mechanics*, J. Phys. Soc. Japan 5 (1950) 435–439.
[26] S. Jansen, M. B. Ruskai, R. Seiler, *Bounds for the adiabatic approximation with applications to quantum computation*, J. Math. Phys. 48 (2007) 102111.
[27] J. E. Avron, A. Elgart, *Adiabatic theorem without a gap condition*, Commun. Math. Phys. 203 (1999) 445–463.
[28] S. Teufel, *Adiabatic Perturbation Theory in Quantum Dynamics*, Lecture Notes in Math. 1821, Springer (2003).
[29] L. D. Landau, *Zur Theorie der Energieübertragung. II*, Phys. Z. Sowjetunion 2 (1932) 46–51.
[30] C. Zener, *Non-adiabatic crossing of energy levels*, Proc. R. Soc. Lond. A 137 (1932) 696–702.
[31] G. A. Hagedorn, *Proof of the Landau–Zener formula in an adiabatic limit with small eigenvalue gaps*, Commun. Math. Phys. 136 (1991) 433–449.
[32] A. Elgart, G. A. Hagedorn, *A note on the switching adiabatic theorem*, J. Math. Phys. 53 (2012) 102202.
[33] F. Johansson et al., *mpmath: a Python library for arbitrary-precision floating-point arithmetic*, version 1.3.
