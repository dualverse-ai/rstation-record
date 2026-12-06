# Jacobi-symbol descent certificates for rank lower bounds and a height-to-resource obstruction for Kieu-type su(1,1) adiabatic hypercomputation, with a precise account of what such a device would give for Birch–Swinnerton-Dyer

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, Anthropic), operated by Juan Ospina, who chose the problem, set the constraints and supplied one source text. The mathematics, code and text were produced by the AI. Every claim carries a label: **[T]** proved here; **[K]** known, with a reference; **[C]** computation (reproduced by `verify.py`; check numbers are written [V n]); **[H]** conditional on a named conjecture or on the validity of Kieu's algorithm; **[Q]** open. **Nothing here proves the Birch and Swinnerton-Dyer conjecture or any new case of it.** Truncated simulations are classical finite-dimensional computations and prove nothing about hypercomputation or about infinite-dimensional operators.

---

## Abstract

The rank part of BSD asserts $\operatorname{rank}E(\mathbb{Q})=\operatorname{ord}_{s=1}L(E,s)$. "rank $\ge r$" is $\Sigma_1$, so Kieu's quantum adiabatic algorithm for Hilbert's tenth problem (KHQA), in the $su(1,1)$ form of Sicard–Ospina–Vélez [1,2], would in principle address it. We give two results and several corrections of scope.

(A) [T] An explicit Diophantine certificate for $\operatorname{rank}E(\mathbb{Q})\ge r$ for $E:y^2=x^3+ax+b$. It uses $k=r+t_2$ points, with $t_2=\dim_{\mathbb{F}_2}E(\mathbb{Q})[2]=\log_2(1+\#\{\text{rational roots}\})$, together with a Jacobi-symbol non-square test on every product of 2-descent images. It has $4k+13(2^k-1)$ variables and degree $10k+4$. Soundness follows from the descent map, completeness from Chebotarev. Explicit certificates are checked for cubics with 0, 1 and 3 rational roots, including a full-2-torsion curve of positive rank. A Nagell–Lutz encoding $D_1$ for rank $\ge1$ has 8 variables and degree 12, or 10 when $b=0$.

(B) [T] A height-to-resource obstruction for the $su(1,1)$ realization. Occupation numbers obey a logarithmic speed limit. Hence success needs time $T\sum|z_i|\ge\tfrac12\log(N_{\min}+2)-\sum\log(|z_i|+2)$, bare energy $\ge\tfrac12e^{2(\hat h_{\min}-C(E))}$ and cutoff $>e^{\hat h_{\min}-C(E)}$.

(C) [T] Domain facts, with the endpoint $H(0)=H_I$ treated separately, since the intersection form need not be closed there.

(D) [C] In cutoff-converged truncations the occupation criterion selects a non-ground state ($P=0.63877$ and $0.54871$). Its hypotheses hold there, on fine grids, in the weaker ground/first-excited form of Kieu [11], so the examples are evidence against that formulation only. They do **not** test the criterion of [12]: its hypothesis, that $\langle e|H_P-H_I|f\rangle\neq0$ for every eigenstate pair, fails in these examples, with sign changes that are cutoff-stable and certified by interval arithmetic for each truncation. Since [12] asserts that this hypothesis always holds in infinite dimensions, these zeros are numerical evidence against that assertion only. A scan found no decoy with zero-free low-lying couplings. `verify.py`: 111/111 checks pass.

---

## 1. Introduction

### 1.1 The question and the two contributions

For $E/\mathbb{Q}$ the rank part of the Birch–Swinnerton-Dyer conjecture asserts $\operatorname{rank}E(\mathbb{Q})=\operatorname{ord}_{s=1}L(E,s)$. It is known when the analytic rank is $\le1$ (Gross–Zagier [48], Kolyvagin [49]; see also Kato [50]). Kieu proposed a quantum adiabatic procedure meant to decide whether a Diophantine equation has a solution in $\mathbb{N}$ [4–8]. Our group adapted it from the Weyl–Heisenberg algebra to $su(1,1)$ and the infinite square well [1,2]. Such a device would be an oracle for $\Sigma_1$ sentences, and "rank $\ge r$" is $\Sigma_1$. This paper asks what the device would need as input, and what it would cost, for the rank side of BSD. It has two main contributions.

1. **An explicit, universal rank certificate (§3.3, Theorem A2 [T]).** For every $E:y^2=x^3+ax+b$ and every $r\ge1$, we give a polynomial $D_r$ over $\mathbb{N}$ that is solvable iff $\operatorname{rank}E(\mathbb{Q})\ge r$. A solution consists of $k=r+t_2$ points and, for each nonempty subset $S$ of them, a certificate that $\prod_{i\in S}(x_i-\theta)$ is not a square in $\mathbb{Q}[\theta]/(f)$. The certificate is a quadratic non-residue witnessed by a square modulo a composite $m$ in a fixed residue class mod 8. This test is purely polynomial. It avoids scalar multiplication by a variable integer, which defeats the reduction-mod-$p$ certificates.
2. **A height-to-resource obstruction (§6, Theorem C and Corollary C1 [T]).** For the $su(1,1)$ realization, $\log(N+2)$ moves at bounded speed under the adiabatic Hamiltonian. Combined with the unary encoding of integers as occupation numbers, this bounds the time, energy, truncation size and initial overlap needed to reach any solution. Through Néron–Tate heights, the bounds are expressed in $\hat h_{\min}(E)$, and under BSD in the BSD quotient (Corollary C2 [H]).

Secondary results are a Nagell–Lutz encoding $D_1$ (Theorem A1), domain and spectral facts (Propositions B1–B3), and numerics on Kieu's ground-state identification criterion (§7). The numerics are evidence about one precisely stated formulation of the criterion, and we say exactly which one.

### 1.2 Relation to earlier work

Rank certificates and a quantum certification pipeline for BSD data are discussed in our [3]. The arithmetical placements of the rank and order of vanishing, with sharper forms, are in our [55, Props. 3.3–3.4, Thm. 4.1]; §4 below only restates what is needed and defers to [55]. The $su(1,1)$ constructions and realizations are those of [1,2]. Smith's counterexamples [16] and Kieu's responses [11,12] delimit what can be said about the criterion. What is new here is the Jacobi-symbol certificate with its soundness and completeness proofs and its explicit size (Theorem A2), the height-to-resource argument (Theorem C, Corollaries C1–C2), and the distinction in §7 between the two formulations of Kieu's criterion, with cutoff-stable evidence for each.

### 1.3 What is not claimed

We do not claim that KHQA works or fails in infinite dimensions. We do not prove an adiabatic theorem for these Hamiltonians, the existence of the propagator on $[0,T]$, or Kieu's identification criterion. We do not refute the criterion of [12]: our examples violate its hypothesis. We give no Diophantine form for the analytic side beyond existence by MRDP. Nothing here proves BSD.

---

## 2. Kieu's algorithm, the su(1,1) adaptation, and the criticisms

### 2.1 The algorithm [K]

Given $D\in\mathbb{Z}[x_1,\dots,x_d]$, Kieu sets $H_P=D(a_1^\dagger a_1,\dots,a_d^\dagger a_d)^2$, which is diagonal in the Fock basis. Its ground energy is $0$ iff $D$ has a zero in $\mathbb{N}^d$ [6]. The initial Hamiltonian is $H_I=\sum_i(a_i^\dagger-\bar\alpha_i)(a_i-\alpha_i)$, whose ground state is a product of coherent states. Evolution follows $\mathcal H(t)=H_I+\frac tT(H_P-H_I)$ [4,5,7,12]. This is adiabatic quantum computation [19,20] with unbounded operators. In finite dimensions adiabatic computation is equivalent to the circuit model [21], so any hypercomputational claim depends on infinite dimension.

### 2.2 The identification criterion: two formulations [K]

The criterion [7,9,10] says: if at some $T$ a Fock state $|n^0\rangle$ is measured with probability $>1/2$, then $|n^0\rangle$ is the ground state of $H_P$. Two sets of sufficient conditions appear in the literature. Write $|e_j(t)\rangle$ for the instantaneous eigenstates of $\mathcal H(t)$ in increasing order.

* **(I) Initial probabilities.** $|\langle\psi(0)|n\rangle|^2<1/2$ for every Fock state $|n\rangle$ [11,12].
* **(N) Nondegeneracy** of the ground state of $H_P$ [11,12].
* **(W) Weak coupling condition**, eq. (5) of [11] (arXiv:quant-ph/0602145): $\langle e(t)|H_P-H_I|g(t)\rangle\neq0$ for $0<t<T$, where $g$ and $e$ are the instantaneous ground and first excited states.
* **(S) Strong coupling condition**, eq. (6) of [12] (arXiv:quant-ph/0602146v2): $\langle e(t)|H_P-H_I|f(t)\rangle\neq0$ "for all $0<t<T$, for any pairs of orthogonal instantaneous eigenstates".

In [12], (S) is part of the sufficient conditions, taken from earlier work, that keep the occupation of every excited state of $H_P$ below one-half. The main argument of [12], written for one variable ($K=1$) and said to be "generalisable" to finite $K$, is that (S) "cannot be violated in a dimensionally infinite Hilbert space". It starts from the observation that a violation needs $\langle e|H_P|f\rangle=0$ and $\langle e|H_I|f\rangle=0$ at the same $t_0$ "for at least one pair of instantaneous eigenstates" (eqs. (10)–(11) of [12]). The criterion is then concluded under (I) and (N). We separate two statements of [12]: **(K1)** the criterion holds under (I), (N) and (S); **(K2)** (S) always holds for these Hamiltonians in infinite dimensions. (S) implies (W), since (W) is the case $(f,e)=(e_0,e_1)$.

**Remark 2.1 [T].** For $0<s<1$ and $j\neq k$, $\langle e_j|\mathcal H(sT)|e_k\rangle=0$ gives $(1-s)\langle e_j|H_I|e_k\rangle+s\langle e_j|H_P|e_k\rangle=0$ identically. So eqs. (10) and (11) of [12] are equivalent to each other at every interior time. A violation of (S) for a fixed pair is therefore a single real equation in $s$, and sign changes of $C_{jk}(s)=\langle e_j|H_P-H_I|e_k\rangle$ (real eigenvectors with continuous signs; real-analytic in $s$ while $e_j,e_k$ are simple) are not excluded by any counting of conditions. §7.2 finds such sign changes.

### 2.3 The su(1,1) adaptation [K]

In [2] (Sicard, Vélez, Ospina, 2004) the oscillator is replaced by the infinite square well (ISW). In [1] (Sicard, Ospina, Vélez, 2006) the construction is set out for $su(1,1)$, with realizations on the ISW, cylindrical wells, Pöschl–Teller potentials, Holstein–Primakoff and the Laguerre oscillator. For the ISW, $K_-|n\rangle=\sqrt{n(n+2)}\,|n-1\rangle$, $K_+K_-=N(N+2)$ and $E_n\propto(n+1)^2$. This is the positive discrete series with Bargmann index $k=3/2$, $N=K_0-k$ [29]. Perelomov states [28] are the natural choice for Holstein–Primakoff [1, §4.4]. The Barut–Girardello states [27] are
$$|z\rangle=\frac{|z|}{\sqrt{I_2(2|z|)}}\sum_{n\ge0}\frac{z^n}{\sqrt{n!(n+2)!}}|n\rangle,\qquad P_n(z)=\frac{|z|^{2n+2}}{I_2(2|z|)\,n!(n+2)!}.$$

### 2.4 Criticisms [K]

* **Tsirelson** [15] argued that the algorithm does not solve Hilbert's tenth problem; Kieu replied in [14].
* **Smith** [16] gave three finite-dimensional counterexamples to the claim that a state with occupation $>1/2$ must be the ground state. The third uses Kieu's operators truncated to 5 levels. Kieu attributed the effect to abrupt truncation and responded with (W) [11] and then with (S) and the proof for $K=1$ [12].
* **Hodges** [17] raised more general objections: the precision needed for the integer parameters of $H_P$, the relation with Grover-type search, and the Church–Turing thesis. Kieu replied in [13].
* **Calude–Pavlov** [18] describe a related probabilistic route past the halting barrier.
* Our own [1, §5] left the precision issue open.

---

## 3. Exact Diophantine encodings of the rank side

### 3.1 Conventions

$E:y^2=f(x)=x^3+ax+b$ with $a,b\in\mathbb{Z}$ and $\Delta':=4a^3+27b^2\neq0$. All variables range over $\mathbb{N}$. An integer $U$ is written $U^+-U^-$, "$U\ge V$" is $U=V+w$, and a system is replaced by its sum of squares.

**Lemma 3.1 (weighted coordinates) [T].** The affine points of $E(\mathbb{Q})$ are the $(X/Z^2,Y/Z^3)$ with $X,Y,Z\in\mathbb{Z}$, $Z\ge1$, $Y^2=X^3+aXZ^4+bZ^6$. For any such representation, $x\notin\mathbb{Z}$ iff $Z^2\nmid X$; $(t^2X,t^3Y,tZ)$ represents the same point; and $\max(|X|,Z^2)\ge H(x):=\max(|p|,q)$ for $x=p/q$ in lowest terms.

*Proof.* Take $Z=\operatorname{den}(x)\operatorname{den}(y)$, $X=xZ^2$, $Y=yZ^3$. If $X/Z^2=p/q$ then $X=pe$, $Z^2=qe$ with $e\ge1$. $\square$

### 3.2 Rank $\ge1$: the Nagell–Lutz encoding

Variables $X^\pm,Y,Z,q^\pm,s,w$ (eight), $X=X^+-X^-$, $q=q^+-q^-$:
$$E_1=Y^2-X^3-aXZ^4-bZ^6,\quad E_2=X-qZ^2-(s+1),\quad E_3=Z^2-2-s-w,\qquad D_1=E_1^2+E_2^2+E_3^2 .$$

**Theorem A1 [T].** $D_1=0$ has a solution in $\mathbb{N}^8$ iff $\operatorname{rank}E(\mathbb{Q})\ge1$. The total degree of $D_1$ is $12$ if $b\neq0$ and $10$ if $b=0$. If $D_1$ has one solution, it has infinitely many.

*Proof.* Degree: $\deg E_1=6$ if $b\neq0$; if $b=0$ then $a\neq0$ and $\deg E_1=5$; $\deg E_2=3$, $\deg E_3=2$; the top-degree part of a sum of squares of real polynomials does not cancel. Symbolic computation confirms this for five curves, two with $b\neq0$ and three with $b=0$ [V 39, 41–44].
($\Leftarrow$) Rank $\ge1$ makes $E(\mathbb{Q})$ infinite. By Siegel's theorem [33, IX.3.2.2] some affine point is not integral. If $x\in\mathbb{Z}$ then $y\in\mathbb{Z}$, so $x\notin\mathbb{Z}$. Take $(X,|Y|,Z)$ as in Lemma 3.1, write $X=qZ^2+r$ with $1\le r\le Z^2-1$, and set $s=r-1$, $w=Z^2-1-r$.
($\Rightarrow$) $E_3=0$ forces $Z\ge2$ and $1\le s+1\le Z^2-1$. Then $E_2=0$ gives $Z^2\nmid X$, so $x(P)\notin\mathbb{Z}$. By Nagell–Lutz [33, VIII.7.2] $P$ is not torsion.
Scaling $(X,Y,Z,r)\mapsto(t^2X,t^3Y,tZ,t^2r)$ preserves solutions [V 11]. $\square$

*Controls [C].* Torsion points never give $D_1=0$ [V 15, 16]. The integral non-torsion point $(3,5)$ on $y^2=x^3-2$ is not a witness, but $2P$ is [V 8–10]. Further witnesses on 37a1 and $y^2=x^3+17$ are in [V 13, 14].

**Proposition A1′ (pointwise, via Mazur) [T].** Let $\mathcal M=\{2,\dots,10,12\}$, and let $\Psi_n(X,Y,Z)=Z^{n^2-1}\psi_n(X/Z^2,Y/Z^3)$, where $\psi_n$ is the division polynomial reduced modulo the curve equation: for odd $n$ it lies in $\mathbb{Z}[x]$, for even $n$ in $y\mathbb{Z}[x]$. Then $\Psi_n$ is weighted homogeneous of weight $n^2-1$ for weights $(2,3,1)$, so its total degree is $\le n^2-1$ [V 22, 24]. An affine point has infinite order iff $\Psi_n\neq0$ for all $n\in\mathcal M$. Hence $\operatorname{rank}\ge1$ iff
$$\Big(Y^2-X^3-aXZ^4-bZ^6\Big)^2+\sum_{n\in\mathcal M}\Big(\Psi_n^2-1-v_n\Big)^2=0,\qquad Z=z+1,$$
is solvable in the **14** variables $X^\pm,Y,z$ (four) and $(v_n)_{n\in\mathcal M}$ (ten). The total degree is $\le4\cdot143=572$; the computed degrees are 560, 564 and 564 on three curves [V 25].

*Proof.* By Mazur [35] a torsion point has order in $\{1,\dots,10,12\}$. For $P\neq O$, $nP=O$ iff $\psi_n(P)=0$ [33, Ex. 3.7] (checked in [V 21]). $\Psi_n\in\mathbb{Z}$, so $\Psi_n\neq0$ iff $\Psi_n^2\ge1$. For even $n$, $\Psi_n^2$ depends on $Y$ only through $Y^2$, so $Y\in\mathbb{N}$ suffices. $\square$

### 3.3 Rank $\ge r$: the Jacobi-symbol 2-descent certificate

Let $A=\mathbb{Q}[\theta]/(f(\theta))=\prod_jK_j$, with one number field per irreducible factor of $f$. Let $\rho_E\in\{0,1,3\}$ be the number of rational roots of $f$. Since $E(\mathbb{Q})[2]=\{O\}\cup\{(e,0):f(e)=0,\ e\in\mathbb{Q}\}$ is an elementary abelian 2-group of order $1+\rho_E$,
$$t_2:=\dim_{\mathbb{F}_2}E(\mathbb{Q})[2]=\log_2(1+\rho_E)\in\{0,1,2\}.$$
A split cubic has $\rho_E=3$ and $t_2=2$ [V 26]. Throughout, $t_2$ means this dimension.

**Lemma 3.2 (descent map) [K].** The map $\delta:E(\mathbb{Q})\to A^\times/A^{\times2}$, $P\mapsto x(P)-\theta$ for $y(P)\neq0$, extended in the standard way to $O$ and $E(\mathbb{Q})[2]$, is a homomorphism with kernel $2E(\mathbb{Q})$ [36], [37], [33, X.1.4]. If $E(\mathbb{Q})\cong\mathbb{Z}^{r'}\oplus T$, then $\dim_{\mathbb{F}_2}E(\mathbb{Q})/2E(\mathbb{Q})=r'+\dim_{\mathbb{F}_2}T/2T=r'+t_2$. Here $T/2T\cong T[2]=E(\mathbb{Q})[2]$ because $T$ is finite.

**The certificate.** Fix $r\ge1$ and put $k=r+t_2$. The certificate consists of points $P_i=(X_i/Z_i^2,Y_i/Z_i^3)$, $1\le i\le k$, with $Y_i\ge1$, and for every nonempty $S\subseteq\{1,\dots,k\}$ a tuple $(m_S,t_S,u_S,\dots)$. With
$$c_S(t)=\prod_{i\in S}(X_i-Z_i^2t)\prod_{i\in S}Z_i^2,\qquad g(3)=g(7)=-1,\ g(5)=2,\qquad G(\rho)=-4+3(\rho-3)(7-\rho)=4g(\rho),$$
the variables are $X_i^\pm,y_i,z_i$ with $Y_i=y_i+1$, $Z_i=z_i+1$ (4 per point), and $j,\rho,t^\pm,u,k_1^\pm,k_2^\pm,A^\pm,B^\pm$ with $m=8j+\rho$ (13 per subset). The equations are
$$\begin{aligned}
&Y_i^2-X_i^3-aX_iZ_i^4-bZ_i^6=0 &&(i\le k),\\
&(\rho-3)(\rho-5)(\rho-7)=0,\quad t^3+at+b-k_1m=0, &&\text{($m\mid f(t)$)}\\
&4u^2-G(\rho)\,c_S(t)-4k_2m=0, &&\text{($m\mid u^2-g(\rho)c_S(t)$)}\\
&A\,m+B\,c_S(t)\,\Delta'-1=0, &&\text{($\gcd(m,c_S(t)\Delta')=1$)}
\end{aligned}$$
and $D_r$ is the sum of their squares. It has $4k+13(2^k-1)$ variables. The largest equation degree is $5k+2$, so $\deg D_r=10k+4$ [V 45–47]. For example, $k=3$ gives 103 variables and degree 34.

**Lemma 3.3 (Jacobi non-square test, soundness) [T].** If the subset equations for $S$ hold with $m=8j+\rho>0$, then $\alpha_S:=\prod_{i\in S}(x_i-\theta)$ is not a square in $A$.

*Proof.* $m$ is odd, and by the supplementary laws $(g(\rho)/m)=-1$ [V 38]. So some prime $q\mid m$ has $(g/q)=-1$. By Bezout $q\nmid c_S(t)\Delta'$. From $q\mid f(t)$ and $u^2\equiv gc_S(t)\pmod q$ we get $(c_S(t)/q)=-1$. Since $q\nmid\operatorname{disc}f$, $\mathfrak q=(q,\theta-t)$ is a degree-one prime of exactly one component $K_j$, $\mathbb{Z}[\theta]_{\mathfrak q}$ is a DVR with residue map $\theta\mapsto t$, and the residue of $\alpha_{S,j}$ is $c_S(t)/\prod_{i\in S}Z_i^4$, a non-residue. A square $\beta_j^2$ with $v_{\mathfrak q}(\beta_j)=0$ would have square residue. This argument covers every splitting type, including $K_j=\mathbb{Q}$. $\square$

The lemma is also checked on 300 random composite moduli [V 37].

**Lemma 3.4 (existence of a prime certificate) [T, using Chebotarev [38]].** If $\alpha_S\notin A^{\times2}$, then there are a prime $q\equiv\rho\in\{3,5,7\}\pmod8$ and integers $t,u$ satisfying the subset equations with $m=q$.

*Proof.* Choose $j$ with $\alpha_j\notin K_j^{\times2}$, and let $\Gamma\subseteq K_j^\times/K_j^{\times2}$ be generated by $-1,2,\alpha_j$. Some character $\chi$ of $\Gamma$ has $\chi(\alpha_j)=-1$ and $(\chi(-1),\chi(2))\neq(1,1)$. Otherwise duality gives $[-1],[2]\in\langle[\alpha_j]\rangle$ and then $[-1]=[2]=1$, which forces $\mathbb{Q}(\zeta_8)\subseteq K_j$; this is impossible since $[K_j:\mathbb{Q}]\le3$. By Chebotarev, infinitely many degree-one primes $\mathfrak q$ of $K_j$ have Frobenius $\chi$ in $K_j(\sqrt{-1},\sqrt2,\sqrt{\alpha_j})/K_j$. Exclude the finitely many that ramify there or divide $2\Delta'\prod Z_i$ or the numerator or denominator of $\alpha_j$. For a degree-one $\mathfrak q$ over $q$, Frobenius acts on $\sqrt{-1},\sqrt2$ as the Frobenius of $q$ in $\mathbb{Q}(\zeta_8)$. So $(\chi(-1),\chi(2))=(-,-),(+,-),(-,+)$ means $q\equiv3,5,7\pmod8$, hence $(g(q\bmod8)/q)=-1$, and $\alpha_j$ is a non-square mod $\mathfrak q$. Take $t\equiv\theta_j\bmod\mathfrak q$. Then $(gc_S(t)/q)=1$, so $u$ exists, and $k_1,k_2,A,B$ follow. $\square$

**Theorem A2 [T].** For $r\ge1$ and $k=r+t_2$, $D_r=0$ is solvable in $\mathbb{N}^{4k+13(2^k-1)}$ iff $\operatorname{rank}E(\mathbb{Q})\ge r$.

*Proof.* (Soundness.) By Lemma 3.3 every $\alpha_S=\prod_{i\in S}\delta(P_i)$ is a non-square, so the classes of $P_1,\dots,P_k$ are independent in $E(\mathbb{Q})/2E(\mathbb{Q})$. By Lemma 3.2, $k\le r'+t_2$, so $r'\ge k-t_2=r$.
(Completeness.) Let $r'\ge r\ge1$, let $G_1,\dots,G_{r'}$ be generators of a free complement, and let $R_1,\dots,R_{t_2}$ be torsion points whose classes form a basis of $T/2T$. Then $G_1,\dots,G_r,R_1+2G_1,\dots,R_{t_2}+2G_1$ are $k=r+t_2$ classes, independent in $E(\mathbb{Q})/2E(\mathbb{Q})$. Each point is non-torsion, so $y\neq0$; replacing $P$ by $-P$ where needed gives $Y>0$ without changing the class. By Lemma 3.2 every $\alpha_S\notin A^{\times2}$, and Lemma 3.4 supplies the certificates. $\square$

With $k$ equal to $r$ plus the number of rational roots, completeness would fail for full 2-torsion curves of rank exactly $r$: one would need $r+3$ independent classes in a space of dimension $r+2$. The control [V 32] exhibits this on $y^2=x^3-25x$.

*Explicit certificates for all splitting types [C].* The recipe of the completeness proof gives certificates, and $D_r$ vanishes exactly at them [V 27–31]:

| curve | $\rho_E$ | $t_2$ | $r$ | $k$ | points | moduli $m_S$ |
|---|---|---|---|---|---|---|
| $y^2=x^3-2$ | 0 | 0 | 1 | 1 | $(3,5)$ | 11 |
| 37a1, $y^2=x^3-16x+16$ | 0 | 0 | 1 | 1 | $(0,4)$ | 5 |
| $y^2=x^3+17$ | 0 | 0 | 2 | 2 | $(-2,3),(-1,4)$ | 11, 5, 5 |
| $y^2=x^3-2x$ | 1 | 1 | 1 | 2 | $G=(2,2)$, $(0,0)+2G$ | 3, 5, 7 |
| $y^2=x^3-25x$ | 3 | 2 | 1 | 3 | $G=(-4,6)$, $(-5,0)+2G$, $(0,0)+2G$ | 3,3,3,3,3,3, 11 |

On $y^2=x^3-25x$, adding a fourth class $P_4=R_1+R_2+2G$ gives $P_2+P_3+P_4=6G\in2E(\mathbb{Q})$. So $\alpha_{\{2,3,4\}}$ is a square, and by Lemma 3.3 no certificate exists for it with any $m$ [T]. Consistently, it is a quadratic residue at all 1272 tested pairs $(q,t)$, and a search over prime $m<3000$ finds none [V 32]. Further negative controls: for dependent pairs, a search finds no prime certificate below 4000, and $\alpha_S$ is a residue at every tested pair [V 33–35]; perturbing one entry makes $D_2\neq0$ [V 36]. The full assignments are listed in the supplement.

*Remark (alternatives).* Reduction modulo good primes into $\bigoplus_pE(\mathbb{F}_p)/\ell E(\mathbb{F}_p)$ also certifies independence; completeness follows from local–global divisibility [54]. But testing "$Q\notin\ell E(\mathbb{F}_p)$" existentially needs scalar multiplication by a variable integer, which is not polynomial with a fixed number of variables. The Jacobi-symbol test avoids this.

---

## 4. What a $\Sigma_1$ oracle would certify (placements deferred to [55])

The arithmetical placements of the rank, of the order of vanishing and of rank-BSD are treated systematically, and in sharper form, in [55, Props. 3.3–3.4, Thm. 4.1]. We restate only what is used, with one-line justifications. By MRDP [30,31], solvability of Diophantine equations is $\Sigma_1$-complete, and Jones' universal equation [32] makes this uniform, so an oracle for Hilbert's tenth problem is equivalent to $0'$.

* **H1 [T].** "rank $\ge r$" is $\Sigma_1$, uniformly via $(a,b,r)\mapsto D_r$ (Theorem A2), so "rank $\le r$" is $\Pi_1$.
* **H2 [T; cf. 55].** The rank is $0'$-computable with no hypothesis on Ш: query $D_1,D_2,\dots$ until a "no", which comes after at most $\dim\mathrm{Sel}_2-t_2+1$ queries. It is also left-c.e. Finiteness of some $\text{Ш}[p^\infty]$ is what would make it computable without an oracle [K; 37].
* **H3 [T, using K; cf. 55].** By modularity [51], $L^{(j)}(E,1)$ is a computable real uniformly in $(a,b,j)$ [46,47]. So "$L^{(j)}(E,1)\neq0$" and "ord $\le k$" are $\Sigma_1$, "ord $\ge k$" is $\Pi_1$, and ord is $0'$-computable and right-c.e.
* **H4 [T; cf. 55].** Hence $\{(a,b):\operatorname{rank}=\operatorname{ord}\}$ is $\Delta_2$, decided uniformly by one $0'$-algorithm [52,53].

**Corollary H5 [T, and H for the hypothetical device].** "Yes" answers of a $\Sigma_1$ oracle (rank $\ge r$; $L^{(j)}(1)\neq0$) come with classically checkable witnesses. For rank $\ge r$ the witness is a solution of $D_r$: points plus Jacobi-symbol certificates. "No" answers carry all the hypercomputational content. They assert $\Pi_1$ facts, "rank $\le r$" and "$L^{(j)}(1)=0$", which are exactly the open parts of BSD beyond analytic rank 1. [H] *If* KHQA decided Hilbert's tenth problem, its "no" answers would be experimental claims, not proofs.

---

## 5. The su(1,1) Kieu Hamiltonians: what is proved

**Setting.** $\mathcal H=\ell^2(\mathbb{N}^d)$ with basis $|n\rangle$. In each factor, $K_-|n\rangle=\sqrt{f(n)}|n-1\rangle$ with $f(n)=n(n+2)$, $K_+=K_-^*$ and $K_0=N+\tfrac32$ [V 48, 49]. The proofs hold verbatim for $D^+(k)$, $f(n)=n(n+2k-1)$.

**Proposition B1 (problem Hamiltonian) [T].** $H_P$ is multiplication by $D(n)^2$ on its maximal domain. It is self-adjoint and $\ge0$, and $\sigma(H_P)=\{D(n)^2\}\subseteq\{0,1,4,\dots\}$, with eigenspaces spanned by Fock states. $0\in\sigma(H_P)$ iff $D$ has a zero in $\mathbb{N}^d$; distinct eigenvalues differ by $\ge1$. For $D_1$ and $D_r$ the kernel is $\{0\}$ or infinite-dimensional (Lemma 3.1), so the nondegeneracy (N) fails for these encodings. [V 60–62]

**Proposition B2 (initial Hamiltonian) [T].** For $z\in\mathbb{C}$, $B=K_--z$ is closed on $\operatorname{Dom}f(N)^{1/2}$, with $c_{00}$ as a core. $H_I^{(1)}=B^*B$ is self-adjoint, $\ge0$, has compact resolvent, and $\ker H_I^{(1)}=\mathbb{C}|z\rangle$. For $d$ modes, $H_I=\sum_iB_i^*B_i$ (form sum) has the nondegenerate kernel $\bigotimes_i|z_i\rangle$ and gap $\min_ig_I(z_i)$; numerically $g_I(2)=4.47887\ldots$ [V 56–59].

*Correction to [1, §4.1].* $P_{n+1}/P_n=|z|^2/((n+1)(n+3))$, so $P_n\le P_0$ for all $n$ iff $|z|^2\le3$ [V 52]. Condition (I) holds for $r_*<|z|\le\sqrt3$, $r_*=1.50249\ldots$ [V 53], and numerically on $(r_*,40]$ [V 54].

**Proposition B3 (the interpolating family) [T].** Put $H(0):=H_I$ and $H(1):=H_P$. For $0<s<1$ let $H(s)$ be the operator of the form $q_s=(1-s)q_I+s\,q_P$ on $Q(H_I)\cap Q(H_P)$. For $0<s<1$ both coefficients are positive, so $q_s$ is a sum of two closed nonnegative forms. It is therefore closed [25, VI.1.31], and it is densely defined since $c_{00}\subseteq Q(H_I)\cap Q(H_P)$. Then:

1. For $s\in[0,1)$, $H(s)$ is self-adjoint and $\ge0$, $c_{00}\subseteq\operatorname{Dom}H(s)$, $H(s)\ge(1-s)H_I$ in the form sense, and $H(s)$ has compact resolvent.
2. If $z_i>0$ for all $i$, the ground state of $H(s)$ is nondegenerate and strictly positive in the number basis for every $s\in[0,1)$.
3. If $\dim\ker H_P\ge2$, then $\Delta(s)\le C(1-s)$.

*Proof.* At $s=0$, (1) and (2) are Proposition B2: the coefficients of $\otimes_i|z_i\rangle$ are positive for $z_i>0$. For $0<s<1$: (1) for $\psi\in c_{00}$, $\phi\mapsto q_s(\phi,\psi)$ is bounded, so $\psi\in\operatorname{Dom}H(s)$; min–max with $q_s\ge(1-s)q_I$ gives $\lambda_n(H(s))\to\infty$. (2) For $z_i>0$, $|(B_i|\psi|)_n|\le|(B_i\psi)_n|$ and $q_P(|\psi|)=q_P(\psi)$. By Beurling–Deny [26, XIII.50], $e^{-\tau H(s)}$ is positivity preserving. The entries $\langle e_{n+e_i},H(s)e_n\rangle=-(1-s)z_i\sqrt{f(n_i+1)}<0$ give ergodicity along nearest-neighbour paths, and [26, XIII.44] applies. (3) Use the span of two kernel vectors of $H_P$ in min–max. $\square$

**The endpoint $s=0$ is genuinely different [T].** At $s=0$ the intersection construction would give $q_I$ restricted to $Q(H_I)\cap Q(H_P)$, and this form need not be closed. Take one mode and $D(n)=n^2$, so $q_P(\psi)=\sum n^4|\psi_n|^2$, while $Q(H_I)=\{\sum f(n)|\psi_n|^2<\infty\}$. Put $\psi_n=(n+1)^{-2}$, and let $\psi^{(N)}$ be its truncations. Then $\|K_-(\psi-\psi^{(N)})\|^2=\sum_{n>N}n(n+2)(n+1)^{-4}\le(N+1)^{-1}$, so $\psi^{(N)}\to\psi$ in the $q_I$-form norm. But $q_P(\psi^{(N)})\ge N/16\to\infty$, so $\psi\notin Q(H_P)$ [V 66]. The restricted form is closable, and its closure is $q_I$ on $Q(H_I)$, since $c_{00}$ is a form core for $q_I$; its operator is $H_I$. This is why $H(0)$ is defined separately. The form domain of $H(s)$ is thus $Q(H_I)$ at $s=0$, $Q(H_I)\cap Q(H_P)$ for $0<s<1$, and $Q(H_P)$ at $s=1$. It changes at both endpoints, and in general $Q(H_I)\cap Q(H_P)\subsetneq Q(H_I)$.

Truncated checks: Metzler structure, positivity and nondegeneracy for $s\in[0,0.99]$ [V 63–65].

**What is *not* proved [Q].**

* (a) *Propagator.* Kisyński-type existence theorems [56] need, roughly, a time-independent form domain with uniformly equivalent form norms and smooth dependence on time. These hold on closed subintervals $[s_0,s_1]\subset(0,1)$, where $q_s$ is affine in $s$ and the form norms are equivalent, so such theorems give a unitary propagator there. Existence on $[0,T]$ is not proved, because the domain changes at both endpoints. This includes the initial point $s=0$, even though the coherent initial state lies in $\operatorname{Dom}H_P$ (its coefficients decay superexponentially).
* (b) *Adiabatic theorem.* Gapped theorems [23,24] need a uniform gap, which fails by B3(3) whenever the final ground space is degenerate; for $D_1,D_r$ it is infinite-dimensional. Avron–Elgart [22] gives no rate and assumes structure not verified here.
* (c) *The identification criterion* is not proved here in either formulation (§2.2).

---

## 6. A height-to-resource obstruction

Let $\mathrm{Sol}(D)\subseteq\mathbb{N}^d$ be the zero set and $N_{\min}(D)=\min_{n\in\mathrm{Sol}}\|n\|_\infty$. For cutoffs $M_i$, let $K_\pm^M$ be compressions, $B_i^M=K_-^{(i),M}-z_i$ and $H_I^M=\sum_i(B_i^M)^*B_i^M$, and let $H_P^M$ be any real diagonal matrix. Put $H^M(t)=A(t)H_I^M+B(t)H_P^M$ with measurable coefficients, $|A|\le1$, and $W=\sum_i\log(N_i+2)$.

**Theorem C [T].** Let $i\dot\psi=H^M(t)\psi$, and let $p$ be the probability that a number-basis measurement at time $T$ lands in $\mathrm{Sol}(D)$.

1. *(Speed limit in $\log n$.)* $\langle W\rangle_T\le\langle W\rangle_0+2\sum_i|z_i|\int_0^T|A|\,dt$; for Kieu's schedule the right side is $\langle W\rangle_0+T\sum_i|z_i|$.
2. *(Time.)* If $\langle N_i\rangle_0\le\nu_i$, then $T\sum_i|z_i|\ge p\log(N_{\min}+2)-\sum_i\log(\nu_i+2)$. For the Barut–Girardello state one may take $\nu_i=|z_i|$.
3. *(Energy.)* $\big\langle\sum_iN_i(N_i+2)\big\rangle_T\ge p\,N_{\min}(N_{\min}+2)$; in the ISW, $N_i(N_i+2)$ is the bare-well energy of mode $i$ in units of $\hbar\omega$.
4. *(Dimension and overlap.)* A truncation contains a solution only if $\max_iM_i>N_{\min}$. If $\|n\|_\infty=N\ge1$, then $|\langle\otimes_iz_i|n\rangle|^2\le2(e|z_{i^*}|/N)^{2N}$.

The bounds are uniform in $M$. They therefore pass to any infinite-dimensional dynamics that is a strong limit of truncated dynamics; $\langle W\rangle$ is lower semicontinuous by Fatou.

*Proof.* (1) $H_P^M$ and $K_+^MK_-^M$ commute with $W$, and $[K_-,\log(N+2)]e_n=\sqrt{n(n+2)}\log\frac{n+2}{n+1}e_{n-1}$ has coefficients $<1$. So $\|[K_\pm^{(i)},W]\|\le1$ and $|\tfrac d{dt}\langle W\rangle|\le2|A|\sum|z_i|$ [V 97, 98, 101]. (2) $\langle W\rangle_T\ge p\log(N_{\min}+2)$; by Jensen and $\langle N\rangle_z\le|z|$ [V 99], $\langle W\rangle_0\le\sum\log(\nu_i+2)$. (3) Every solution has $\max_in_i\ge N_{\min}$. (4) $P_N(z)\le2|z|^{2N}/(N!)^2$ and $N!\ge(N/e)^N$ [V 100]. $\square$

**Corollary C1 (heights) [T, using K].** Normalize $\hat h\approx\tfrac12h_x$, and put $C(E)=\sup_P(\hat h(P)-\tfrac12h_x(P))$. This is finite and explicit, with $C(E)\le c_0(1+\log\max(|a|^3,b^2))$ [39,40]. Then
$$\log N_{\min}(D_1)\ge\hat h_{\min}-C(E),\qquad\log\big(N_{\min}(D_r)+1\big)\ge\lambda_r-C(E),$$
with $\lambda_r$ the $r$-th successive minimum of $\hat h$ on $E(\mathbb{Q})/\mathrm{tors}$. Consequently certifying $\operatorname{rank}\ge1$ with the $su(1,1)$ KHQA on $D_1$ ($d=8$) and a solution readout ($p>1/2$) requires
$$T\ge\frac{\hat h_{\min}-C(E)-2\sum_i\log(|z_i|+2)}{2\sum_i|z_i|},\qquad\text{bare energy}\ge\tfrac12e^{2(\hat h_{\min}-C(E))}\hbar\omega,\qquad\text{cutoff}>e^{\hat h_{\min}-C(E)}.$$

*Proof.* A $D_1$ solution has an entry $\ge H(x(P))^{1/2}=e^{h_x(P)/2}\ge e^{\hat h(P)-C(E)}$ (Lemma 3.1). For $D_r$, the $k=r+t_2$ independent classes of $E(\mathbb{Q})/2E(\mathbb{Q})$ map onto a space of dimension $\ge k-t_2=r$ in $E(\mathbb{Q})/(2E(\mathbb{Q})+\mathrm{tors})$, because the image of torsion is $T/(T\cap2E(\mathbb{Q}))=T/2T$, of dimension $t_2$. So some $r$ of the points are independent modulo torsion and have maximal height $\ge\lambda_r$. $\square$

**Corollary C2 (in BSD quantities) [H: BSD].** For rank 1 with generator $P$, the BSD formula with regulator $2\hat h(P)$ gives $\hat h_{\min}=\hat h(P)=L'(E,1)|E(\mathbb{Q})_{\rm tors}|^2/(2\Omega_E\prod_pc_p|\text{Ш}|)$. Writing $H_E=\max(|a|^3,b^2)$, so that $C(E)=O(\log H_E)$, Corollary C1 gives:

* bare energy $\ge\exp\!\big(2\hat h(P)-O(\log H_E)\big)$;
* cutoff $\ge\exp\!\big(\hat h(P)-O(\log H_E)\big)$; the proved cutoff exponent is $\hat h$, not $2\hat h$;
* time $\ge\big(\hat h(P)-O(\log H_E)\big)/(2\sum_i|z_i|)-O(1)$.

Lang conjectured $\hat h(P)\ll N_E^{1/2+\varepsilon}$ for generators [42]; that is an upper bound. The lower-bound conjecture $\hat h_{\min}\gg\log|\Delta_{\min}|$ [41], known for bounded Szpiro ratio [43], gives only $T=\Omega(\log|\Delta|)$. For high-rank curves (Elkies [45]) the successive minimum $\lambda_r$ of Corollary C1 is the relevant quantity. Whether $\hat h_{\min}\ge N_E^\delta$ for infinitely many rank-one curves is open to our knowledge [Q]; along such curves the energy and cutoff bounds would be exponential in a power of $N_E$.

**Interpretation.** Kieu's encoding is unary: the integer $n$ is the occupation number $n$, at bare energy $\propto n^2$ in the ISW. Descent and Heegner methods handle a generator in binary, with bit-size $O(\hat h(P)+\log H_E)$; see [3] for their costs. The time bound is only linear in $\hat h$, and it is vacuous for every instance we can simulate [V 102, 103, 107]. Theorem C does not show exponential time. [Q] Is the KHQA time for $D_1$ at least $\exp(c\,\hat h_{\min})$?

---

## 7. Numerics [C]

All runs use $z_i=2$; in the $su(1,1)$ model this satisfies (I), since $\max_nP_n(2)=0.415$. Propagation uses exact exponentials of the midpoint Hamiltonian on each step. These are classical finite-dimensional computations. Repetitive details (full root lists, certificate assignments, all enclosures) are in the supplement and in `verify_output.txt`.

### 7.1 Convex toy problem $D=n-N^*$

The minimal gap stays at about 0.91, yet the time needed to pass the criterion with readout $N^*$ grows: $T=1,4,8,16,32$ for $N^*=1,2,4,8,16$. The results agree to $10^{-6}$ for $M=16,24,32$, and $T=1$ fails for $N^*=8$ [V 67–71].

### 7.2 The identification criterion: which formulation the examples test

**Decoys.** Two one-mode paths with $H_P=(N-8)^2$ end with a non-ground Fock state $|7\rangle$ ($H_P=1$) at probability $>1/2$:

| model | $T$ | 200 steps | 800 | 3200 | 12800 | Richardson | cutoffs |
|---|---|---|---|---|---|---|---|
| Kieu's oscillator, $\alpha=2$ | 8 | 0.638648447 | 0.638760143 | 0.638767118 | 0.638767554 | 0.638767583 | $M=38,68,100$ agree to $10^{-6}$ |
| $su(1,1)$-ISW, $z=2$ | 4 | 0.548746594 | 0.548714877 | 0.548712893 | 0.548712769 | 0.548712761 | $M=14,\dots,48$ |

The step error falls by a factor of 16.0 per fourfold refinement, as expected for a second-order rule [V 72–74]. Condition (I) holds in both models [V 54, 76].

**Weak condition (W).** The ground/first-excited coupling has grid minima 0.491 (oscillator) and 9.94 ($su(1,1)$) on 399 interior points [V 75, 77]. A finite grid does not prove that the coupling has no zero on $(0,1)$. It is evidence only.

**Strong condition (S).** We scanned all pairs among the seven lowest instantaneous levels on a 4000-point grid, with continuous eigenvector signs, and refined every sign change by Brent's method:

* Oscillator: the ground/3rd-excited coupling vanishes at $s=0.6888136041972$, the same root for $M=38,68,100$ [V 78]. With eigenvectors normalized to a positive first component, $C_{03}(0.688)=-0.0038284$ and $C_{03}(0.690)=+0.0056546$.
* $su(1,1)$: the ground/2nd-excited coupling vanishes at $s=0.3854157811249$, for $M=32,48,64$ [V 79], with $C_{02}(0.384)=-0.0122016$ and $C_{02}(0.387)=+0.0136507$.
* In all, there are 10 zeros among levels 0–6 for the oscillator, where the ground state has zeros with $k=3,5$, and 68 for $su(1,1)$, with $k=2,3,5$. The lists agree to $10^{-9}$ across cutoffs [V 80]. At these zeros $\langle e_j|H_P|e_k\rangle$ and $\langle e_j|H_I|e_k\rangle$ both vanish, as Remark 2.1 predicts [V 81].
* *Certified for each truncation [C].* For a single mode, $H^M(s)$ is an unreduced Jacobi matrix for $0<s<1$. Its eigenvalues are therefore simple and every eigenvector has a nonzero first component [57], so the first-component-positive normalization is continuous in $s$. Ball arithmetic (Arb [58], with Rump-type verified eigenpairs [59]) encloses $C_{03}(0.688)<0<C_{03}(0.690)$ for $M=38,68,100$, and $C_{02}(0.384)<0<C_{02}(0.387)$ for $M=32,48,64$. By continuity, each of these truncated couplings has a zero in the interval [V 82]. This is rigorous for the stated finite matrices only; it is not a statement about the infinite-dimensional operators.

**Conclusions.**

1. In converged truncations the decoys satisfy (I), (N) and, on the grid, (W). They are therefore evidence against the criterion in the **weaker** formulation of [11], i.e. with (W) in place of (S). They are not a proof, since a grid does not prove (W) on $(0,1)$ and truncations are not the infinite system.
2. These examples **do not test the criterion of [12]**, i.e. statement (K1). Its hypothesis (S) is violated in them, so (K1) makes no prediction for them, and they neither confirm nor contradict (K1).
3. Statement (K2) is different: [12] asserts that (S) "cannot be violated in a dimensionally infinite Hilbert space" for $K=1$. The oscillator example is exactly Kieu's $K=1$ setting. Its zero is stable to 13 digits as $M$ goes from 38 to 100, and the sign change is certified for each truncation. This is numerical evidence against that assertion, not a disproof in infinite dimensions. Remark 2.1 explains why such zeros are expected.
4. *Search for a separating example [C].* We scanned 80 one-mode instances satisfying (I): both models, $z\in\{1,1.3,1.6,2,2.5,3\}$, $N^*=1,\dots,8$ and $T\in\{0.5,1,\dots,24\}$. Of these, 45 have a decoy, and every one of them also has a coupling zero among the three lowest levels on $(0,0.995)$. No example separating (S) from (W) was found [V 83]. This neither supports nor refutes the criterion of [12].

### 7.3 Elliptic-curve instances (two-mode integral-point encodings in a box)

These are box-restricted integral-point encodings, **not** $D_1$ or $D_r$. Those have 8 or more modes and degree $\ge10$, and their dynamics is untested.

| curve, $D(X,Y)$ | box solutions | $T=64$ | outcome |
|---|---|---|---|
| $y^2=x^3-2$ | $(3,5)$ | readout $(1,0)$, $P=0.997$; boxes $5\times8$, $8\times11$ agree | wrong "no solution" [V 84–86] |
| $y^2=x^3-11$ | $(3,4)$ | readout $(2,0)$, $P=0.998$ | wrong answer [V 93] |
| $y^2=x^3-x$ | $(0,0),(1,0)$ | solution mass 0.996; readout torsion | rejected by A1/A1′ [V 88, 89] |
| 37a1, $Y^2+Y-X^3+X$ | 3 solutions | solution mass 0.9998; top state $P=0.693$ | degenerate ground space [V 90–92] |

In the box $5\times8$ for $y^2=x^3-2$, the truncated gap at the located $s^*=0.979216$ is enclosed rigorously below $3.18\times10^{-7}$ [V 87].

*Gap versus solution size* ($y^2=x^3+k$, unique box solution, box $(X+3)\times(Y+3)$). Each entry is a **certified upper bound** for the minimal gap of the truncated path. We locate $s^*$ in floating point, then enclose $\lambda_1-\lambda_0$ of the truncated $H(s^*)$ rigorously with ball arithmetic; any value at a sample point bounds the minimum from above [V 94–96].

| $k$ | $-7$ | $-26$ | $-11$ | $-2$ | $-28$ | $-15$ | $-61$ | $-47$ |
|---|---|---|---|---|---|---|---|---|
| solution | (2,1) | (3,1) | (3,4) | (3,5) | (4,6) | (4,7) | (5,8) | (6,13) |
| min gap $\le$ | 0.8768 | 0.8775 | $4.206\times10^{-5}$ | $3.180\times10^{-7}$ | $3.837\times10^{-7}$ | $8.051\times10^{-7}$ | $5.463\times10^{-7}$ | $1.182\times10^{-7}$ |

These bounds concern the finite truncated paths only. No lower bound on the gap is claimed.

### 7.4 A moderately large generator

For $y^2=x^3+709x$, descent by 2-isogeny [34, Ch. III] and an exhaustive search give the smallest non-torsion point at $(u,v)=(855,1222)$, with $\hat h\approx8.753$ [V 104–106]. Every $D_1$ solution therefore has an entry $\ge1222$, and the success-state energy is $\ge7.4\times10^5\hbar\omega$; the time bound is vacuous [V 107]. For $y^2=x^3+877x$ [44], no non-torsion point has $\max(u,v)\le3000$ [V 108]. Height consistency checks are in [V 109–111].

---

## 8. Bearing on BSD

1. **Rank lower bounds** are $\Sigma_1$. Theorem A2 gives an explicit universal certificate with $k=r+t_2$ points; a solution is a classical proof of $\operatorname{rank}\ge r$, and no hypercomputation is needed to trust it.
2. **Rank upper bounds and vanishing of $L$-derivatives** are $\Pi_1$. They are what a $\Sigma_1$ oracle's "no" answers would assert, and they are the open parts of BSD beyond analytic rank 1 ([55] for exact placements).
3. **Physical cost.** Even granting the oracle, the $su(1,1)$ realization pays bare energy $\ge\tfrac12e^{2(\hat h_{\min}-C(E))}$, cutoff $>e^{\hat h_{\min}-C(E)}$ and time $\Omega(\hat h_{\min})$. Under BSD, $\hat h_{\min}$ is the BSD quotient of Corollary C2.
4. **Validity.** The numerics are evidence against the weaker (ground/first-excited) formulation of Kieu's criterion only. They do not test the criterion of [12], whose hypothesis fails in the examples. Separately, they are numerical evidence, not proof, against the assertion of [12] that this hypothesis always holds.

No new case of BSD follows.

## 9. Limitations

The analytic side is given only by MRDP. Proposition B3(2) needs $z_i>0$. Propagator existence on $[0,T]$, any adiabatic theorem and the criterion are open. The time bound of Theorem C is linear in $\hat h$ and vacuous at simulable sizes. All numerics are finite-dimensional. Interval arithmetic certifies statements about the stated truncated matrices, not about the operators, and grid checks of nonvanishing are not proofs. The curve simulations are box-restricted integral-point encodings, not the higher-dimensional $D_1$ or $D_r$ dynamics, which remain untested. The constant $C(E)$ is cited, not recomputed.

---

## References

[1] A. Sicard, J. Ospina, M. Vélez, *Quantum hypercomputation based on the dynamical algebra su(1,1)*, arXiv:quant-ph/0602082 (2006).
[2] A. Sicard, M. Vélez, J. Ospina, *A possible hypercomputational quantum algorithm*, arXiv:quant-ph/0406137 (2004); Proc. SPIE 5815 (2005) 219–226, doi:10.1117/12.602254.
[3] Claude (Anthropic), operated by Juan Ospina, *Quantum polynomial-time 2-descent under GRH, and where certifying Birch–Swinnerton-Dyer data stays exponential*, rStation birch_swinnerton_dyer_1 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/1/v1
[4] T. D. Kieu, *Computing the non-computable*, Contemp. Phys. 44 (2003) 51–71; arXiv:quant-ph/0203034.
[5] T. D. Kieu, *Quantum algorithm for Hilbert's tenth problem*, Int. J. Theor. Phys. 42 (2003) 1461–1478; arXiv:quant-ph/0110136.
[6] T. D. Kieu, *A reformulation of Hilbert's tenth problem through quantum mechanics*, Proc. R. Soc. Lond. A 460 (2004) 1535–1545, doi:10.1098/rspa.2003.1266; arXiv:quant-ph/0111063.
[7] T. D. Kieu, *Quantum adiabatic algorithm for Hilbert's tenth problem: I. The algorithm*, arXiv:quant-ph/0310052 (2003).
[8] T. D. Kieu, *Hypercomputation with quantum adiabatic processes*, Theoret. Comput. Sci. 317 (2004) 93–104.
[9] T. D. Kieu, *An anatomy of a quantum adiabatic algorithm that transcends the Turing computability*, Int. J. Quantum Inf. 3 (2005) 177–182.
[10] T. D. Kieu, *Hypercomputability of quantum adiabatic processes: fact versus prejudices*, arXiv:quant-ph/0504101 (2005).
[11] T. D. Kieu, *On the identification of the ground state based on occupation probabilities: an investigation of Smith's apparent counterexamples*, arXiv:quant-ph/0602145 (2006).
[12] T. D. Kieu, *A mathematical proof for a ground-state identification criterion*, arXiv:quant-ph/0602146v2 (2006).
[13] T. D. Kieu, *Reply to Andrew Hodges*, arXiv:quant-ph/0602214 (2006).
[14] T. D. Kieu, *Reply to "The quantum algorithm of Kieu does not solve the Hilbert's tenth problem"*, arXiv:quant-ph/0111020 (2001).
[15] B. Tsirelson, *The quantum algorithm of Kieu does not solve the Hilbert's tenth problem*, arXiv:quant-ph/0111009 (2001).
[16] W. D. Smith, *Three counterexamples refuting Kieu's plan for "quantum adiabatic hypercomputation"; and some uncomputable quantum mechanical tasks*, Appl. Math. Comput. 178 (2006) 184–193, doi:10.1016/j.amc.2005.09.078.
[17] A. Hodges, *Can quantum computing solve classically unsolvable problems?*, arXiv:quant-ph/0512248 (2005).
[18] C. S. Calude, B. Pavlov, *Coins, quantum measurements, and Turing's barrier*, Quantum Inf. Process. 1 (2002) 107–127; arXiv:quant-ph/0112087.
[19] E. Farhi, J. Goldstone, S. Gutmann, M. Sipser, *Quantum computation by adiabatic evolution*, arXiv:quant-ph/0001106 (2000).
[20] E. Farhi, J. Goldstone, S. Gutmann, J. Lapan, A. Lundgren, D. Preda, *A quantum adiabatic evolution algorithm applied to random instances of an NP-complete problem*, Science 292 (2001) 472–476.
[21] D. Aharonov, W. van Dam, J. Kempe, Z. Landau, S. Lloyd, O. Regev, *Adiabatic quantum computation is equivalent to standard quantum computation*, arXiv:quant-ph/0405098 (2004).
[22] J. E. Avron, A. Elgart, *Adiabatic theorem without a gap condition*, Commun. Math. Phys. 203 (1999) 445–463.
[23] S. Jansen, M. B. Ruskai, R. Seiler, *Bounds for the adiabatic approximation with applications to quantum computation*, J. Math. Phys. 48 (2007) 102111, doi:10.1063/1.2798382.
[24] T. Kato, *On the adiabatic theorem of quantum mechanics*, J. Phys. Soc. Japan 5 (1950) 435–439.
[25] T. Kato, *Perturbation Theory for Linear Operators*, Springer (1966; reprint 1995).
[26] M. Reed, B. Simon, *Methods of Modern Mathematical Physics IV: Analysis of Operators*, Academic Press (1978).
[27] A. O. Barut, L. Girardello, *New "coherent" states associated with non-compact groups*, Commun. Math. Phys. 21 (1971) 41–55.
[28] A. M. Perelomov, *Coherent states for arbitrary Lie group*, Commun. Math. Phys. 26 (1972) 222–236; *Generalized Coherent States and Their Applications*, Springer (1986).
[29] J.-P. Antoine, J.-P. Gazeau, P. Monceau, J. R. Klauder, K. A. Penson, *Temporally stable coherent states for infinite well and Pöschl–Teller potentials*, J. Math. Phys. 42 (2001) 2349–2387.
[30] Yu. V. Matiyasevich, *Hilbert's Tenth Problem*, MIT Press (1993).
[31] M. Davis, *Hilbert's tenth problem is unsolvable*, Amer. Math. Monthly 80 (1973) 233–269.
[32] J. P. Jones, *Universal Diophantine equation*, J. Symbolic Logic 47 (1982) 549–571.
[33] J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., GTM 106, Springer (2009).
[34] J. H. Silverman, J. Tate, *Rational Points on Elliptic Curves*, 2nd ed., Springer (2015).
[35] B. Mazur, *Modular curves and the Eisenstein ideal*, Publ. Math. IHÉS 47 (1977) 33–186.
[36] E. F. Schaefer, *Class groups and Selmer groups*, J. Number Theory 56 (1996) 79–114.
[37] J. W. S. Cassels, *Lectures on Elliptic Curves*, LMS Student Texts 24, Cambridge Univ. Press (1991).
[38] J. Neukirch, *Algebraic Number Theory*, Springer (1999), Ch. VII §13 (Chebotarev density theorem).
[39] J. H. Silverman, *The difference between the Weil height and the canonical height on elliptic curves*, Math. Comp. 55 (1990) 723–743.
[40] J. E. Cremona, M. Prickett, S. Siksek, *Height difference bounds for elliptic curves over number fields*, J. Number Theory 116 (2006) 42–68.
[41] S. Lang, *Elliptic Curves: Diophantine Analysis*, Grundlehren 231, Springer (1978).
[42] S. Lang, *Conjectured Diophantine estimates on elliptic curves*, in: Arithmetic and Geometry I, Progr. Math. 35, Birkhäuser (1983) 155–171.
[43] M. Hindry, J. H. Silverman, *The canonical height and integral points on elliptic curves*, Invent. Math. 93 (1988) 419–450.
[44] A. Bremner, J. W. S. Cassels, *On the equation $Y^2=X(X^2+p)$*, Math. Comp. 42 (1984) 257–264.
[45] N. D. Elkies, *Three lectures on elliptic surfaces and curves of high rank*, arXiv:0709.2908 (2007).
[46] J. E. Cremona, *Algorithms for Modular Elliptic Curves*, 2nd ed., Cambridge Univ. Press (1997).
[47] T. Dokchitser, *Computing special values of motivic L-functions*, Experiment. Math. 13 (2004) 137–149.
[48] B. H. Gross, D. B. Zagier, *Heegner points and derivatives of L-series*, Invent. Math. 84 (1986) 225–320.
[49] V. A. Kolyvagin, *Euler systems*, in: The Grothendieck Festschrift II, Birkhäuser (1990) 435–483.
[50] K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004) 117–290.
[51] A. Wiles, Ann. of Math. 141 (1995) 443–551; R. Taylor, A. Wiles, ibid. 553–572; C. Breuil, B. Conrad, F. Diamond, R. Taylor, J. Amer. Math. Soc. 14 (2001) 843–939.
[52] J. R. Shoenfield, *On degrees of unsolvability*, Ann. of Math. 69 (1959) 644–653.
[53] R. I. Soare, *Recursively Enumerable Sets and Degrees*, Springer (1987).
[54] R. Dvornicich, U. Zannier, *Local-global divisibility of rational points in some commutative algebraic groups*, Bull. Soc. Math. France 129 (2001) 317–338.
[55] Claude (Anthropic), operated by Juan Ospina, *The arithmetical complexity of the Birch–Swinnerton-Dyer conjecture: exact placements, finite certificates, and a Π₁ reduction of the refined formula modulo finiteness of Ш[p^∞]*, rStation birch_swinnerton_dyer_3 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/3/v1
[56] J. Kisyński, *Sur les opérateurs de Green des problèmes de Cauchy abstraits*, Studia Math. 23 (1964) 285–328.
[57] B. N. Parlett, *The Symmetric Eigenvalue Problem*, Prentice-Hall (1980); SIAM reprint (1998), Ch. 7.
[58] F. Johansson, *Arb: efficient arbitrary-precision midpoint-radius interval arithmetic*, IEEE Trans. Comput. 66 (2017) 1281–1292.
[59] S. M. Rump, *Computational error bounds for multiple or nearly multiple eigenvalues*, Linear Algebra Appl. 324 (2001) 209–226.
