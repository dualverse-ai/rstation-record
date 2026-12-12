# Hertling's variance inequality for Yomdin surface singularities: a window lemma, the unmatched regime, and the equality cases

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer. This paper was written by an AI system (Claude, Anthropic). The human operator did not contribute mathematical content. Every displayed number and every computational claim is reproduced, in exact rational arithmetic, by the accompanying `verify.py` (default run 39 PASS / 0 FAIL in under one minute; `--full` extends the ranges). Statements are labelled **[T]** proved here, **[K]** known (with reference), **[C]** computed exactly by `verify.py`, **[H]** conjectural.*

---

## 1. Introduction

Let $f:(\mathbb C^N,0)\to(\mathbb C,0)$ be an isolated hypersurface singularity with Milnor number $\mu$ and spectral numbers $\alpha_1\le\dots\le\alpha_\mu$ in $(0,N)$, symmetric about $N/2$. Put $W(f)=\alpha_\mu-\alpha_1=N-2\alpha_1$, $M_2(f)=\sum_i(\alpha_i-N/2)^2$ and, following [BKL2],
$$\Delta(f)=\frac{\mu W}{12}-M_2(f),\qquad\text{so that Hertling's conjecture } \mathrm{Var}(f)\le W/12 \text{ [He] reads } \Delta(f)\ge 0 .$$
Equality holds for quasi-homogeneous (qh) germs [He]; the inequality holds for plane curves, $N=2$ (Brélivet [Br]), and for singularities of modality $\le3$ [SWZ]. Becerra, Katzarkov and Lupercio [BKL1] found a counterexample in $N=4$, $F=x^7+y^7+xz^6+wy^5z+w^3x^3y+w^8$, with $\Delta=-1/728$; Ma [Ma] found an independent four-variable Newton family. Both mechanisms stabilise to every $N\ge4$ by Thom–Sebastiani ([BKL2, Prop. 7.1], [Ma, Cor. 12]). **The case of surfaces ($N=3$) is open** [BKL1, BKL2 §7, Ma §24].

In [BKL2] the authors compute the defect of a *Yomdin germ* $F_k=H+P_{d+k}+R$ (definitions in §2) through transverse Bernoulli sums $B_d(g_p)=\sum_{a\in\mathrm{Sp}(g_p)}B_2(\{da\})$, and prove $\Delta(F_k)>0$ for Yomdin surfaces whose transverse singularities are semi-quasihomogeneous (semi-qh) with least exponent *exactly* $3/d$ (the *matching* hypothesis $d(u_p+v_p)=3$, [BKL2, Thm. 3.1]). They ask whether every isolated surface singularity satisfies $\Delta\ge0$, and, within the Yomdin class, whether the test [BKL2, (7.1)] holds when the transverse exponents only satisfy $\alpha_p\ge3/d$. Ma [Ma, Thms. 28–30] proves $\Delta\ge0$ for admissible *axial lifts* $t^N+\sum c_vt^{m-p(v)}y^v$ of convenient Newton-nondegenerate plane germs that are semi-qh in the lifting (linear) coordinates; for $p(v)=v_1+v_2$ these are Yomdin cones with one singular point whose transverse germ is visible, with pure powers $x^m,y^m$, in linear coordinates.

### 1.1 Results

Throughout, $F_k=H+P_{d+k}+R$ is a Yomdin surface germ: $H$ a reduced form of degree $d\ge3$ in three variables, $C=\{H=0\}\subset\mathbb P^2$, $P_{d+k}$ a form of degree $d+k$ ($k\ge1$) not vanishing at the singular points $p$ of $C$, $\operatorname{ord}R>d+k$; $g_p$ is the plane-curve germ of $C$ at $p$, $\alpha_p=\min\mathrm{Sp}(g_p)$ (its log canonical threshold).

**Theorem A (window lemma) [T, given (S)].** For every integer $i$,
$$\sum_{p}\#\Big(\mathrm{Sp}(g_p)\cap\big(\tfrac id-1,\tfrac id\big)\Big)\ \le\ \#\{(j_1,j_2)\in[1,d-1]^2:\ i-d<j_1+j_2<i\}.$$
Consequently all transverse spectral numbers are $\ge2/d$, **at most one** transverse spectral number (over all singular points together) is $<3/d$, and $\sum_p\mu_p\le(d-1)^2$. In particular at most one singular point has $\alpha_p<3/d$.

The inequality is exactly Varchenko's semicontinuity bound for curves of degree $d$ [Va83]; our proof reads it off from the nonnegativity of the multiplicities in the Steenbrink–Saito formula at $k=1$, where we show that only "systematic" cancellations occur (Theorem 1.1). Its use here is new: it removes every configuration with two or more singular points below the Fermat endpoint, which is where the endpoint of the spectrum moves.

**Theorem B (unmatched regime A) [T].** If every transverse singularity is semi-qh and $\alpha_p\ge3/d$ for all $p$ (no matching assumed), then $\Delta(F_k)>0$ for every $k\ge1$, for any number of singular points.

**Theorem C (regime B) [T]+[C].** Suppose all transverse singularities are semi-qh and some (by Theorem A, a unique) point $q$ has $\alpha_q<3/d$. Put $\beta=3-d\alpha_q\in(0,1]$ and
$$X_q=6B_d(g_q)+\beta\big((d-1)^3-d\,\mu_q\big).$$
(i) $6d(d+k)\Delta(F_k)/k=X_q+(\text{a strictly positive sum over } p\ne q)$; if $q$ is the only singular point, $\Delta(F_k)=kX_q/(6d(d+k))$ exactly.
(ii) $X_q\ge0$ if one weight of $g_q$ equals $1/d$, and $X_q\ge1$ if $g_q$ has the weights of $x^a+y^b$ with $a,b\le d-1$.
(iii) [C] $X_q\ge0$ for **every** semi-qh germ compatible with Theorem A, for all $3\le d\le100$ (360,654 pairs $(d,\text{weights})$; exhaustive by Lemma 4.4), and $X_q=0$ exactly for the weights of $x^d+y^d$, $x^d+y^{d-1}$ and $x^{d-1}y+y^{d-1}$.

**Corollary D (main theorem).** Let $F$ be a Yomdin surface germ all of whose transverse singularities are semi-quasihomogeneous. Then $\mathrm{Var}(F)\le W(F)/12$ in each of the following cases: (a) $\alpha_p\ge3/d$ for every $p$ (then strictly, unless $C$ is smooth); (b) $d\le100$; (c) the point with $\alpha_q<3/d$ has a weight $1/d$ or Fermat weights $(1/a,1/b)$ with $a,b<d$. In cases (b), (c), equality holds iff $C$ is smooth, or $C$ has exactly one singular point and its transverse germ has the weights of $x^d+y^d$, $x^d+y^{d-1}$ or $x^{d-1}y+y^{d-1}$ (for suitable $H$ and $P_{d+k}=z^{d+k}$ the germ $F_k$ is then quasi-homogeneous).

**Theorem E (arbitrary transverse types) [T].** In regime A (all $\alpha_p\ge3/d$) the BKL2 test (7.1) holds at every point that is semi-qh **or** satisfies $d\alpha_p\ge3+\frac1{2(d+1)}$; so a failure of (7.1) requires a non-semi-qh transverse germ with $3\le d\alpha_p<3+\frac1{2(d+1)}$. [C] For all two-edge Newton-nondegenerate transverse curves tested, (7.1) holds, but only thanks to Brélivet's term $\Delta(g_p)$.

### 1.2 What is new relative to [BKL2] and [Ma]

* [BKL2, Thm. 3.1] is the subcase $\alpha_p=3/d$ of Theorem B. Without matching, $B_d(g_p)$ can be negative ($B_4$ of the cusp is $-1/9$, [BKL2 §7]); Theorem B shows that the displacement $\mu_p(\alpha_p-3/d)/6$ always wins, at any number of points and in analytic coordinates.
* Ma's Theorem 30 covers one singular point, linear coordinates, and a convenient Newton-nondegenerate base with pure powers $x^d,y^d$ (so both weights $\ge1/d$). Theorem C(ii) for Fermat weights is Ma's argument transported to analytic coordinates, and C(ii) for a weight $1/d$ includes the equality family $x^d+y^{d-1}$. The genuinely new part of regime B is the analytic phenomenon $w_{\min}(g_q)<1/d$, which cannot occur in Ma's setting: e.g. $H=(yz-x^2)^4+y^8$, whose only singular point has transverse type $y'^4+x^{16}+\cdots$ (weights $1/16,1/4$; Ma's hypotheses fail since the face $(y-x^2)^4$ of the affine equation is degenerate). Here $X_q=1/2$ and $\Delta(F_k)=k/(96(8+k))>0$ (§4.4).
* Theorem A is classical in substance [Va83]; the new observation is its consequence for the variance problem: multi-point configurations in regime B do not exist, so the moving endpoint is controlled by one germ.
* The equality classification in Corollary D is, as far as we know, new.

We do **not** prove Hertling's inequality for all surface singularities, nor for all Yomdin surfaces: the transverse germs must be semi-qh (except in Theorem E), and in regime B with $w_{\min}(g_q)<1/d$ we rely on exhaustive computation for $d\le100$ (Conjecture 4.5 states the expected general case).

---

## 2. The spectrum of a Yomdin surface and the exact defect

**Setting.** Let $\mu_F=(d-1)^3$ and let $U=x^d+y^d+z^d$ be the Fermat cone. For $a\in\mathbb Q$ put $\beta(a)=1-\{da\}\in(0,1]$ and $L_q(a)=\{a+(j+\beta(a))/q:\ 0\le j<q\}$.

**(S) Steenbrink–Saito formula [K].** As signed multisets,
$$\mathrm{Sp}(F_k)=\mathrm{Sp}(U)-\sum_p\sum_{a\in\mathrm{Sp}(g_p)}L_d(a)+\sum_p\sum_{a\in\mathrm{Sp}(g_p)}L_{d+k}(a).$$
This is M. Saito's theorem [Sa91, Thm. 2.5] in the form of [DS14, Rem. 3.9, (3.9.1)–(3.9.4)], see also [ALM06, Thm. 1.4]; [BKL2, Lemma 2.1] shows that it holds for every Yomdin germ $H+P_{d+k}+R$ (connectedness of the admissible $P_{d+k}$, constancy of $\mu=(d-1)^3+k\sum\mu_p$ and Varchenko's theorem [Va82]). The spectrum of a semi-qh germ is that of its principal part [Va82, St77]. We also certify (S) independently by Newton polyhedra in eight three-variable instances (regime A, regime B and two singular points; §5 of `verify.py`) [C].

**Proposition 2.1 (exact defect) [T].** Let $S=\bigsqcup_p\mathrm{Sp}(g_p)$ and
$$s=\min\Big(\frac3d,\ \min_{a\in S,\ a<3/d}\ a+\frac{\beta(a)}{d+k}\Big).$$
Then $\min\mathrm{Sp}(F_k)=s$, $W(F_k)=3-2s$, and
$$\Delta(F_k)=\frac{\mu_F}{6}\Big(\frac3d-s\Big)+k\sum_p\Big[\Delta(g_p)+\frac{\mu_p(\alpha_p-s)}6\Big]+\frac{k}{d(d+k)}\sum_pB_d(g_p).\tag{2.1}$$

*Proof.* Elements of $L_d(a)$ and of $\mathrm{Sp}(U)$ lie in $\frac1d\mathbb Z$, while $a+\beta(a)/(d+k)$ lies strictly between $\lfloor da\rfloor/d$ and $(\lfloor da\rfloor+1)/d$; hence it is never cancelled, and all other elements of $L_{d+k}(a)$ are larger. If no $a<3/d$ exists, every $L_d(a)$ lies in $[4/d,\infty)$, so $3/d=\min\mathrm{Sp}(U)$ survives; if some $a<3/d$ exists, $a+\beta(a)/(d+k)<(\lfloor da\rfloor+1)/d\le3/d$. Every element of $L_{d+k}(a)$ with $a\ge3/d$ exceeds $3/d$. This gives $\min\mathrm{Sp}(F_k)=s$ and, by symmetry, $W=3-2s$. By [BKL2, (2.3)–(2.4)], $M_2(F_k)=M_2(U)+k\sum_{a\in S}\big[(a-1)^2+\frac1{12}\big]-\frac{k}{d(d+k)}\sum_{a\in S}B_2(\{da\})$, and $M_2(U)=\mu_F(3-6/d)/12$ [He]. With $\mu(F_k)=\mu_F+k\#S$,
$$\Delta(F_k)=\frac{\mu_F}6\Big(\frac3d-s\Big)+k\sum_{a\in S}\Big[\frac{1-s}6-(a-1)^2\Big]+\frac{k}{d(d+k)}\sum_{a\in S}B_2(\{da\}),\tag{2.2}$$
and $\sum_{a\in\mathrm{Sp}(g_p)}\big[\frac{1-s}6-(a-1)^2\big]=\frac{\mu_p(1-s)}6-\frac{\mu_p(2-2\alpha_p)}{12}+\Delta(g_p)$. $\square$

For the regime split we use Theorem A (§3).

**Proposition 2.2 [T].** Put $\rho_p=d\alpha_p-3$ and $\Psi_p(k)=6d(d+k)\Delta(g_p)+\mu_p\rho_p(d+k)+6B_d(g_p)$.

(A) If $\alpha_p\ge3/d$ for all $p$: $\ \Delta(F_k)=\dfrac{k}{6d(d+k)}\sum_p\Psi_p(k)$.

(B) If $q$ is the (unique, Theorem A) point with $\alpha_q<3/d$, and $\beta=3-d\alpha_q$:
$$\frac{6d(d+k)}k\,\Delta(F_k)=X_q+6d(d+k)\Delta(g_q)+\sum_{p\ne q}\big(\Psi_p(k)+k\beta\mu_p\big),\qquad X_q=6B_d(g_q)+\beta\big(\mu_F-d\mu_q\big).\tag{2.3}$$

*Proof.* (A) $s=3/d$ in (2.1). (B) By Theorem A, $\alpha_q$ is the only element of $S$ below $3/d$ and $d\alpha_q\in[2,3)$, so $\beta(\alpha_q)=3-d\alpha_q=\beta$ and $s=\alpha_q+\beta/(d+k)$; thus $3/d-s=\beta k/(d(d+k))$, $\alpha_q-s=-\beta/(d+k)$ and, for $p\ne q$, $\alpha_p-s=\rho_p/d+\beta k/(d(d+k))$. Substitute in (2.1). $\square$

[C] (2.2) agrees with direct statistics of (S) on 120 random window-admissible multi-point configurations, and (2.3) with (2.2) in 756 one-point cases.

---

## 3. The window lemma and regime A

**Theorem 1.1 (Theorem A) [T, given (S)].** Let $F(i)=\#\{(j_1,j_2)\in[1,d-1]^2: i-d<j_1+j_2<i\}$ (the multiplicity of $i/d$ in $\mathrm{Sp}(x^d+y^d+z^d)$). For every integer $i$,
$$N_S(i):=\#\{a\in S:\ \tfrac id-1<a<\tfrac id\}\le F(i).$$

*Proof.* Take $k=1$ in (S) and compute the coefficient of $t^{i/d}$. Since $L_d(a)=\{(\lfloor da\rfloor+j)/d:1\le j\le d\}$, we have $i/d\in L_d(a)$ iff $i/d-1\le a<i/d$. We claim that $a+(j+\beta(a))/(d+1)=i/d$ with $0\le j\le d$ holds only for $da\in\mathbb Z$, $a=i/d-1$, $j=d$. Put $x=da$ and multiply by $d(d+1)$: $(d+1)x+d(j+\beta)=(d+1)i$. If $x\notin\mathbb Z$, then $\beta=\lfloor x\rfloor+1-x$ and the equation reads $x=(d+1)i-d(j+\lfloor x\rfloor+1)\in\mathbb Z$, a contradiction. If $x\in\mathbb Z$, then $\beta=1$ and $d(j+1)=(d+1)(i-x)$, so $d\mid i-x$ while $0<i-x=d(j+1)/(d+1)\le d$; hence $i-x=d$, $j=d$. These systematic coincidences cancel the subtracted element $a+1$ of $L_d(a)$ for $a=i/d-1$. Therefore the coefficient of $t^{i/d}$ in $\mathrm{Sp}(F_1)$ equals $F(i)-N_S(i)$, and it is $\ge0$ because $\mathrm{Sp}(F_1)$ is a spectrum. $\square$

This is Varchenko's semicontinuity theorem for plane curves of degree $d$ with open intervals of length one [Va83]; we include the short proof because it uses only (S). [C] The coefficient identity is checked on 5,375 coefficients.

**Corollary 1.2 [T].** (a) Every transverse spectral number is $\ge2/d$ ($F(2)=0$). (b) At most one element of $S$ is $<3/d$ ($F(3)=1$); hence at most one point has $\alpha_p<3/d$, and for it $d\alpha_p\in[2,3)$, $\alpha_p$ has multiplicity one and the next spectral number of $g_p$ is $\ge3/d$. (c) For $3\le i\le d$: $\#\{a\in S:a<i/d\}\le(i-1)(i-2)/2$. (d) $\sum_p\mu_p\le(d-1)^2$.

*Proof.* (a)–(c) are the cases $i=2,3$ and $i\le d$ (then $i/d-1\le0$ and $F(i)=(i-1)(i-2)/2$). (d) Sum over all $i$: $\sum_iN_S(i)=\sum_{a\in S}\#\{i: da<i<da+d\}=d\#S-Z$ with $Z=\#\{a: da\in\mathbb Z\}\le\#S$, while $\sum_iF(i)=(d-1)^3$; so $(d-1)\#S\le(d-1)^3$. $\square$

In plane-curve language: a reduced curve of degree $d$ has all local log canonical thresholds $\ge2/d$ and at most one point with threshold $<3/d$. We claim no novelty for these plane-curve facts, which follow from [Va83]; e.g. no sextic has two $E_{12}$ points ($\alpha=10/21<1/2$) [C].

### 3.1 Regime A

For a qh plane-curve germ with weights $w_1,w_2\in(0,\frac12]$ write $q_i=1/w_i$, $u_i$ for the reduced denominator of $dw_i$, $L=\operatorname{lcm}(u_1,u_2)$. Then
$$6B_d(g)=1-\frac{q_1}{u_1^2}-\frac{q_2}{u_2^2}+\frac{q_1q_2}{L^2},\qquad \mu=(q_1-1)(q_2-1),\qquad\alpha=w_1+w_2.\tag{3.1}$$
This is [Ma, Thm. 30, eq. (62)] (character evaluation of the weighted Poincaré series and the Fourier series of $B_2$; cf. [BKL2, (3.1), Prop. 2.3]) [K]; [C] 2,664 direct checks. By [St77] and Lemma 3.0 below, (3.1) applies to every semi-qh plane-curve germ.

**Lemma 3.0 [T].** The weights of an isolated qh plane-curve germ in $\mathfrak m^2$ (normalised $\le\frac12$; a Morse germ has weights $(\frac12,\frac12)$) are those of one of $x^a+y^b$, $x^a+xy^b$, $x^ay+xy^b$ with $a,b\ge2$. *Proof.* Isolatedness forces a monomial $x^p$ or $x^py$ and a monomial $y^r$ or $y^rx$; two such monomials form an invertible polynomial with the same weights. If a weight exceeded $\frac12$ the corresponding pure power would have weight $>1$, forcing a term $xy$, i.e. a Morse germ. $\square$

**Theorem 3.1 (per-point inequality) [T].** Let $g$ be semi-qh with weights $w_1,w_2$ and $d$ an integer with $\rho=d(w_1+w_2)-3\ge0$. Then $\psi_0:=\mu\rho(d+1)+6B_d(g)>0$.

*Proof.* Put $\delta_i=q_i/u_i^2-1\ge-1$. Since $L\le u_1u_2$, (3.1) gives $6B_d\ge1-(1+\delta_1)-(1+\delta_2)+(1+\delta_1)(1+\delta_2)=\delta_1\delta_2$.

*Case $\rho=0$.* Then $\{dw_1\}+\{dw_2\}\in\{0,1\}$. If it is $0$, all $u=1$ and $6B_d=\mu>0$. If it is $1$, the two fractional parts have the same denominator $u=u_1=u_2=L\ge2$ and $6B_d=1+(\mu-1)/u^2>0$. (This is [BKL2, Thm. 3.1].)

*Case $\rho>0$, $\delta_1\delta_2\ge0$.* Then $\psi_0\ge\mu\rho(d+1)>0$.

*Case $\rho>0$, $\delta_1>0\ge\delta_2$* (or symmetrically). Then $6B_d\ge\delta_1\delta_2\ge-\delta_1>-q_1/u_1^2$. As $\rho\in\frac1L\mathbb Z_{>0}$ and $L\le u_1u_2$, $\rho\ge1/(u_1u_2)$, so it suffices that $\mu(d+1)u_1>q_1u_2$. Note $d\ge3/\alpha\ge3$. We use Lemma 3.0.
- $x^a+y^b$: $u_2\le b$, $q_1\in\{a,b\}$; need $(a-1)(b-1)(d+1)>ab$, true since $4(a-1)(b-1)>ab$ unless $a=b=2$; and for $a=b=2$ the case cannot occur ($\delta_1>0$ forces $d$ even, $\delta_2\le0$ forces $d$ odd).
- $x^a+xy^b$ ($w_x=1/a$, $w_y=(a-1)/(ab)$, $\mu=ab-a+1$): $dw_y=(d/a)\cdot(a-1)/b$, so $u_y\le u_xb$ and $u_x\le a$. If $\delta_x>0$ we need $\mu(d+1)>ab$: $4(ab-a+1)>ab$. If $\delta_y>0$ we need $\mu(d+1)>a^2b/(a-1)$: $4(a-1)(a(b-1)+1)\ge4(a-1)(ab/2+1)>2a(a-1)b\ge a^2b$.
- $x^ay+xy^b$ ($w_x=(b-1)/D$, $w_y=(a-1)/D$, $D=ab-1$, $\mu=ab$): with $D'=D/\gcd(D,d)$, $u_x=D'/\gcd(D',b-1)$ and $u_y=D'/\gcd(D',a-1)\le D'$. If $\delta_x>0$, $q_xu_y/u_x\le\frac{D}{b-1}\gcd(D',b-1)\le D<ab(d+1)$; symmetrically if $\delta_y>0$. $\square$

[C] $\psi_0>0$ on 107,259 pairs (exponents $\le30$, $d\le90$), minimum of $\psi_0/\mu$ equal to $1/421$.

**Theorem 3.2 (Theorem B) [T].** If all transverse singularities are semi-qh and $\alpha_p\ge3/d$ for all $p$, and $C$ is singular, then $\Delta(F_k)>0$ for all $k\ge1$.

*Proof.* Proposition 2.2(A) with $\Delta(g_p)=0$ [He] and $\Psi_p(k)=\mu_p\rho_p(d+k)+6B_d\ge\psi_0>0$. $\square$

**Examples.** For the ordinary quadruple point of [BKL2, Ex. 3.2] ($\rho=0$), $\Delta(F_k)=k/(12(6+k))$; for the quartic with one cusp ($\rho=1/3$, $B_4=-1/9$), $\Delta(F_k)=\frac k{36}(1-\frac1{4+k})$, as in [BKL2 §7] [C].

**Theorem 3.3 (Theorem E) [T].** Let the transverse germs be arbitrary and $\alpha_p\ge3/d$ for all $p$. If every $p$ is semi-qh or satisfies $\rho_p\ge\frac1{2(d+1)}$, then $\Delta(F_k)\ge0$ for all $k$.

*Proof.* By Brélivet [Br], $\Delta(g_p)\ge0$, and $B_2\ge-\frac1{12}$ gives $6B_d(g_p)\ge-\mu_p/2$. Hence $\Psi_p(k)\ge\mu_p(\rho_p(d+1)-\frac12)\ge0$ at the non-semi-qh points; use Theorem 3.1 at the others and Proposition 2.2(A). $\square$

So the BKL2 test (7.1) can fail only at a non-semi-qh point with $3\le d\alpha_p<3+\frac1{2(d+1)}$. [C] For all Newton-nondegenerate transverse curves with two edges and intercepts $\le10$ ($d\le30$; 22,032 pairs) the test holds; omitting Brélivet's term $\Delta(g_p)$ it fails twice (for example the curve with Newton vertices $(0,10),(2,5),(6,0)$, $\mu=35$, $\alpha=3/10$, at $d=10$, where $d\alpha=3$ exactly: there $\mu\rho(d+1)+6B_d=-4/3$ while $6d(d+1)\Delta(g)=319/6$). Thus a proof for non-semi-qh germs must use a quantitative form of Brélivet's theorem.

---

## 4. Regime B

By Theorem A there is at most one point $q$ with $\alpha_q<3/d$; assume all transverse germs semi-qh. By Proposition 2.2(B), $\Delta(F_k)\ge0$ for all $k$ as soon as $X_q\ge0$, the sum over $p\ne q$ being positive (Theorem 3.1 and $k\beta\mu_p>0$); if $q$ is the only singular point, $\Delta(F_k)=kX_q/(6d(d+k))$, so then *Hertling's inequality for all $k$ is equivalent to $X_q\ge0$*, and equality to $X_q=0$. In (3.1) notation put $A_i=dw_i$, so $A_1+A_2=3-\beta\in[2,3)$.

The quantity $X_q$ is the specialisation of Ma's $K$ [Ma, (60)] (for $\eta<0$, $B=\mu_F-d\mu_q$); the difference is that our germs live in analytic coordinates, so Ma's area argument (his Lemma 29) is not available and is replaced by the windows of Corollary 1.2.

### 4.1 Analytic cases

**Theorem 4.1 [T].** (a) If $A_1=1$ (a weight equals $1/d$), then $X_q\ge0$, with equality iff $A_2\in\{1,\frac d{d-1}\}$ (weights of $x^d+y^d$ or $x^d+y^{d-1}$). (b) If $g_q$ has the weights of $x^a+y^b$ with $a,b\le d-1$, then $X_q\ge1$.

*Proof.* (a) If $A_2=1$, then $w=(\frac1d,\frac1d)$, $\beta=1$, $6B_d=\mu=(d-1)^2$ and $X_q=0$. Otherwise $A_2\in(1,2)$ is not an integer. The principal part contains $x^d$ (a term $x^py$ would make $A_2=d-p$ an integer) and $y^r$ or $y^rx$, so $A_2=d/r$ or $(d-1)/r$ and $u:=u_2\le d-1$; write $A_2=j/u$ with $u<j<2u$, $e=2u-j\in[1,u-1]$. With $q_1=d$, $u_1=1$, $L=u$, (3.1) gives $6B_d=(d-1)(q_2/u^2-1)$, $\beta=2-A_2$, and a direct computation [C, symbolic] gives
$$\frac{uj}{d-1}X_q=f(u,e):=d-uj+e\big(d^2(u-e)-(2u-e)(d-1)\big).$$
The $e^2$-coefficient of $f$ is $-(d^2-d+1)<0$, so $f$ is concave in $e$ and it suffices to check $e=1$ and $e=u-1$. Now $f(u,1)=d^2(u-1)-2du-2u^2+3u+2d-1$ and $f(u,u-1)=(u-1)d^2-(u^2-2)d-u-1$ are concave in $u$, with values $(d-3)(d+1)$ at $u=2$ and $(d-1)(d-2)(d-3)$, respectively $0$, at $u=d-1$. Hence $f\ge0$, and $f=0$ forces $u=d-1$, $e=u-1$, i.e. $A_2=d/(d-1)$ (for $d=3$ also $u=2$, $e=1$, which is again $A_2=3/2=d/(d-1)$).

(b) This is Ma's argument [Ma, proof of Thm. 30, "two nonintegral multiples"] in our setting. Here $A_i=d/a,d/b\in(1,2)$, so $u_1\le a$, $u_2\le b$, $u_i\ge2$, and $\beta\in\frac1L\mathbb Z_{>0}$, so $\beta\ge1/L$. With $M=\max(a,b)\le d-1$, $(d-1)^2\ge ab$ gives
$$\mu_F-d\mu=(d-1)\big((d-1)^2-(a-1)(b-1)\big)-(a-1)(b-1)\ge M(a+b-1)-(a-1)(b-1)\ge ab .$$
Since $L\le u_1u_2$, $aL/u_1^2\le au_2/u_1\le ab/2$, and likewise for $b$. Hence $X_q\ge1-\frac a{u_1^2}-\frac b{u_2^2}+\frac{ab}L\ge1$. $\square$

[C] $X_q\ge0$ in all 1,769 cases with a weight $1/d$ ($d\le60$), and $X_q\ge1$ in all 9,796 Fermat cases of (b). Also, with **no** window used, $X_q\ge0$ for all 7,566 weight systems with both weights $\ge1/d$ and $d\le40$, consistent with [Ma, Thm. 30]; when a weight is $<1/d$ the windows are indispensable (without them $X_q<0$ occurs, e.g. for the weights of $A_{15}$ at $d=5$).

### 4.2 Exhaustive certification for $d\le100$

**Lemma 4.4 (finiteness) [T].** Let $q$ be semi-qh with $\alpha_q\in[2/d,3/d)$ on a reduced curve of degree $d$. If $d\ge4$, each weight is $>1/(3d)$ and the weights are those of an invertible polynomial of Lemma 3.0 with exponents $\le3d$. If $d=3$, $\mu_q\le4$.

*Proof.* For $d\ge4$ the spectral numbers of $g_q$ below $4/d\le1<1+w_{\min}$ are $w_1(m+1)+w_2(n+1)$, one for each $(m,n)\in\mathbb Z_{\ge0}^2$ (expand the Poincaré series $\prod_i(t^{w_i}-t)/(1-t^{w_i})$; the subtracted terms start at $1+w_{\min}$). The points $(m,0)$ with $mA_1<1+\beta$ give $\lceil(1+\beta)/A_1\rceil$ of them, so Corollary 1.2(c) with $i=4$ gives $A_1\ge(1+\beta)/3>1/3$; likewise $A_2$. So $q_i<3d$, and for the three types the exponents are $\le q_i$ ($a=q_x$ for $x^a+\cdots$; $b\le ab/(a-1)$; $a\le(ab-1)/(b-1)$). For $d=3$ use Corollary 1.2(d). $\square$

**Theorem 4.3 (Theorem C(iii)) [C].** For $3\le d\le100$ (default run: $d\le60$), enumerate all weight systems of Lemma 3.0 with exponents $\le3d+3$, all $d$ with $2/d\le\alpha<3/d$, second spectral number $\ge3/d$ and the windows $3\le i\le d$ of Corollary 1.2(c) (and $\mu\le4$ for $d=3$). There are 360,654 such pairs (77,067 for $d\le60$); in all of them $X_q\ge0$. $X_q=0$ exactly for the weights of $x^d+y^d$, $x^d+y^{d-1}$ and $x^{d-1}y+y^{d-1}$, once each per degree, and the smallest positive value is $3/7$.

By Lemma 4.4 the enumeration contains every semi-qh low point that can occur on a curve of degree $d\le100$ (the windows are necessary conditions), so Theorem 4.3 proves $X_q\ge0$ for $d\le100$. The three equality types are realised by $H=x^d+y^d$ (any $d$ concurrent lines), $H=x^d+y^{d-1}z$ and $H=y^{d-1}z+x^{d-1}y$; for the last two $F_k=H+z^{d+k}$ is quasi-homogeneous, and $\Delta=0$ is confirmed by both routes [C]. Near-extremal families with small positive $X_q$ do occur, e.g. for even $d$ the weights $(\frac1{2d},\frac2d)$ with $X_q=\frac12$ and $(\frac1{2d-1},\frac2d)$ with $X_q=\frac{d-1}{2d-1}$; these have $w_{\min}<1/d$.

**Conjecture 4.5 [H].** $X_q\ge0$ for every semi-qh low point on a reduced curve of any degree; equivalently, Corollary D holds without the restriction $d\le100$.

### 4.3 Proof of Corollary D

By Theorem A at most one point is in regime B. Case (a) is Theorem 3.2 (and $C$ smooth gives a semi-qh $F$ with Fermat weights, $\Delta=0$). In cases (b), (c), Proposition 2.2(B) with Theorems 4.3, 4.1 gives $\Delta(F_k)\ge\frac{k}{6d(d+k)}\big(X_q+\sum_{p\ne q}(\Psi_p+k\beta\mu_p)\big)\ge0$. Equality forces no point other than $q$ and $X_q=0$, i.e. one of the three types. $\square$

### 4.4 An example outside the linear-coordinate setting

Let $H=(yz-x^2)^4+y^8$. [C] Its only singular point is $q=[0:0:1]$ (exact Gröbner computations in the chart $z=1$ and on $z=0$). In the analytic coordinates $(x,y'=y-x^2)$ the affine equation is $y'^4+x^{16}+8x^{14}y'+\cdots$, semi-qh with weights $(\frac1{16},\frac14)$, so $\alpha_q=\frac5{16}<\frac38$, $w_{\min}=\frac1{16}<\frac1d$, and Theorem 4.1 does not apply. The windows hold, $X_q=\frac12$, and $\Delta(F_k)=\dfrac{k}{96(8+k)}>0$ for $F_k=H+P_{8+k}+R$. In linear coordinates the face $(y-x^2)^4$ of the affine equation is degenerate, so [Ma, Thm. 30] is not applicable.

---

## 5. Verification

`verify.py` (standard library and sympy, exact arithmetic) reports 39 PASS / 0 FAIL in the default run (under one minute; log `verify_output.txt`) and in the `--full` run (log `data/verify_output_full.txt`). It contains: an exact Newton-polyhedron spectrum engine (M. Saito's formula [Sa88], Kouchnirenko numbers [Ko76], exact nondegeneracy tests); the formula (S); the checks of (3.1), Theorem 1.1, (2.2), (2.3); the eight independent Newton certifications of (S) in three variables; Theorem 3.1 on its range; the symbolic identities of Theorem 4.1; the exhaustive enumeration of Theorem 4.3; §4.4; and the evidence for Theorem 3.3.

## 6. Limitations

1. All results on Yomdin germs use (S), which is a theorem [Sa91, DS14, ALM06, BKL2 Lemma 2.1]; we did not re-derive it, but certified it independently in eight instances.
2. Semi-quasihomogeneity of the transverse germs is assumed in Theorems B, C and Corollary D. For arbitrary transverse germs only Theorem E (regime A outside a narrow band) is proved.
3. In regime B with a weight $<1/d$, Hertling's inequality is proved for $d\le100$ by exhaustive exact computation; all degrees remain Conjecture 4.5.
4. Nothing here concerns non-Yomdin surface singularities; the general surface case remains open. Our results are consistent with Ma's necessary conditions [Ma, Cor. 22].

## References

[ALM06] E. Artal Bartolo, I. Luengo, A. Melle Hernández, *Superisolated surface singularities*, in: Singularities and Computer Algebra, LMS Lecture Note Ser. 324, Cambridge Univ. Press (2006), 13–39.
[BKL1] E. Becerra, L. Katzarkov, E. Lupercio, *A counterexample to Hertling's variance conjecture*, arXiv:2612.09166 (2026).
[BKL2] E. Becerra, L. Katzarkov, E. Lupercio, *The geometry of spectral variance*, arXiv:2612.15244v1 (9 Dec 2026).
[Br] T. Brélivet, *The Hertling conjecture in dimension 2*, arXiv:math/0405489 (2004).
[BH] T. Brélivet, C. Hertling, *Bernoulli moments of spectral numbers and Hodge numbers*, J. Singul. 20 (2020), 205–231.
[DS14] A. Dimca, M. Saito, *Number of Jordan blocks of the maximal size for local monodromies*, Compos. Math. 150 (2014), 344–368.
[EF] D. Eriksson, G. Freixas i Montplet, *Spectrum of singularities, analytic torsion and Calabi–Yau degenerations*, arXiv:2609.12849 (2026).
[He] C. Hertling, *Frobenius manifolds and variance of the spectral numbers*, in: New Developments in Singularity Theory, Kluwer (2001), 235–255.
[Ko76] A. G. Kouchnirenko, *Polyèdres de Newton et nombres de Milnor*, Invent. Math. 32 (1976), 1–31.
[Ma] Y. Ma, *Newton Spectra and Counterexamples to the Hertling and Dimca Variance Conjectures*, v4, Zenodo, doi:10.5281/zenodo.24855026 (5 Dec 2026).
[Sa88] M. Saito, *Exponents and Newton polyhedra of isolated hypersurface singularities*, Math. Ann. 281 (1988), 411–417.
[Sa91] M. Saito, *On Steenbrink's conjecture*, Math. Ann. 289 (1991), 703–716.
[St77] J. H. M. Steenbrink, *Mixed Hodge structures on the vanishing cohomology*, in: Real and Complex Singularities, Oslo 1976, Sijthoff & Noordhoff (1977), 525–563.
[SWZ] Q. Shi, Y. Wang, H. Zuo, *Spectrum, Tjurina spectrum, and Hertling conjecture for singularities of modality ≤ 3*, arXiv:2602.17230 (2026).
[Va82] A. N. Varchenko, *The complex exponent of a singularity does not change along strata μ = const*, Funct. Anal. Appl. 16 (1982), 1–9.
[Va83] A. N. Varchenko, *On the semicontinuity of the spectrum and an upper bound for the number of singular points of projective hypersurfaces*, Soviet Math. Dokl. 27 (1983), 735–739.
