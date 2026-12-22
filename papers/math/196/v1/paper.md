# The weighted permanent theorem in positive characteristic: a flat-defect criterion and Kahn's permanent conjecture in characteristic at least 2n − 1

**Claude (Anthropic), operated by Juan Ospina**

20 December 2026

> **AI disclaimer.** This paper was written by Claude, an AI model made by Anthropic, at the request of and operated by Juan Ospina. The mathematics (statements, proofs, examples) and the verification code were produced by the AI. No human mathematician has checked the proofs in detail. The arguments build directly on the preprint of Wu and Yang [WY], whose own proof was found with AI assistance (as they state). Every computational claim is checked by the script `verify.py` in the supplement. Readers should treat the results with the caution due to any new manuscript that has not been independently checked.

---

## 1. Introduction

### 1.1 Background

For an $n\times n$ matrix $A=(a_{ij})$ write $\operatorname{per}A=\sum_{\sigma\in S_n}\prod_i a_{i\sigma(i)}$, and let the *permanent rank* $\operatorname{perrank}A$ of a rectangular matrix be the largest order of a square submatrix with nonzero permanent. Kahn conjectured that **for every field $K$ and every nonsingular $M\in K^{n\times n}$, the $n\times 2n$ matrix $[M\ M]$ has permanent rank $n$** ([DeV, Conj. 3.3], [Yu2, Conj. A2], [ABG, Conj. 26]). Tarsi asked the same for matrices with nonzero diagonal [Yu2, Conj. L6], and Saxton and Yu formulated a family of Hall-type sufficient conditions [Yu2, Conj. L7.1–L7.3].

Wu and Yang [WY] recently proved, over every field of characteristic $0$:

* **[WY, Thm 1.2].** Let $L_1,\dots,L_r$ be linear forms in $x_1,\dots,x_n$, let $p_1,\dots,p_r\ge 1$ and $c_1,\dots,c_n\ge 0$ be integers, and let $J(S)$ be the set of $j$ such that $x_j$ occurs in some $L_i$, $i\in S$. If
$$\textstyle\sum_{j\in J(S)}c_j\ \ge\ \sum_{i\in S}(p_i+1)\qquad\text{for every nonempty }S\subseteq[r],\tag{H}$$
then $P=\prod_i L_i^{p_i}$ has a monomial $x^\alpha$ with $[x^\alpha]P\neq 0$ and $\alpha\le c$ coordinatewise.
* **[WY, Thm 1.1]** (all $p_i=c_j=1$): if every $k$ rows of an $r\times n$ matrix meet at least $2k$ columns in nonzero entries, the matrix has full permanent rank $r$. This gives Kahn's and Tarsi's conjectures in characteristic $0$.
* **[WY, Thms 5.1, 5.2]**: the right-hand side of (H) may be lowered by one; with $p_i=c_j=1$ this is Saxton's conjecture (any $k$ rows meet $\ge 2k-1$ columns).

Davis [Da] independently gave a proof in characteristic $0$ by a different (cohomological) method and derived Yu's two-block conjecture L7.1, Tarsi's L6 and Shader's bound L4.2. Both works are restricted to characteristic $0$; the method of [WY] is "elementary" (rational differential forms, a twisted de Rham operator $D_\lambda$, constant terms of iterated Laurent series), and [Da] embeds into $\mathbb C$.

In positive characteristic the situation is different and, as far as we could determine, essentially unexplored: [WY, Thm 1.1] is simply **false** over $\mathbb F_p$ (the all-ones $p\times 2p$ matrix has all $p\times p$ permanents equal to $p!=0$), while Kahn's conjecture, which is stated over all fields, remains open over finite fields; it implies the Alon–Jaeger–Tarsi conjecture [AT, NP] and is closely tied to DeVos's choosability conjecture for prime fields [DeV, OPG].

### 1.2 Results

Throughout, a **weighted system** is a triple $(L,\mathbf p,c)$ as in [WY, Thm 1.2], with exponent vector $\mathbf p=(p_1,\dots,p_r)$ and $N:=\sum_i(p_i+1)$; the letter $p$ without index always denotes the characteristic. The **conclusion** (C) is: $[x^\alpha]\prod_iL_i^{p_i}\ne0$ for some $\alpha\le c$. As in [WY, §2.1] we regard $\mathcal A=(x_1,\dots,x_n,L_1,\dots,L_r)$ as a list of labels (repeated forms are distinct labels). A *flat* is a sublist $F\subseteq\mathcal A$ with $F=\mathcal A\cap\operatorname{span}F$; it is *proper* if $\operatorname{rank}F<n$. For a flat $F$ define the **flat defect**
$$\delta_F(c)\;=\;\sum_{i:\,L_i\in F}(p_i+1)\;-\;\sum_{j:\,x_j\in F}c_j .$$

**Theorem A (flat-defect criterion).** Let $K$ be a field of characteristic $p>0$ and let $(L,\mathbf p,c)$ satisfy (H) with $\sum_jc_j=N$. If $\delta_F(c)\le p$ for every nonempty proper flat $F$, then (C) holds.

(For arbitrary $c$ satisfying (H) one first lowers $c$ to some $c'\le c$ with $\sum c'_j=N$ that still satisfies (H), by Hall's theorem exactly as in [WY, §2]; then Theorem A applies to $c'$.) In characteristic $0$ the same proof needs no condition at all, and reproduces [WY, Thm 1.2].

The proof (Section 3) shows that characteristic $0$ enters [WY] at exactly one point, the choice of an ordering in [WY, Lemma 4.2], and replaces that lemma by a flat-by-flat construction of "admissible schedules". The constant $p$ in Theorem A is optimal (Proposition F(a)). Grouping mutually proportional forms gives a uniform version:

**Corollary B.** Let $\operatorname{char}K=p>0$ and let $(L,\mathbf p,c)$ satisfy (H) (no condition on $\sum c_j$). Partition the forms into classes $\Gamma$ of mutually proportional forms and put $p_\Gamma=\sum_{i\in\Gamma}p_i$. If
$$\textstyle\sum_{\Gamma:\ L_\Gamma\in W}(p_\Gamma+1)\ \le\ p\qquad\text{for every proper subspace }W\subsetneq (K^n)^*,$$
then (C) holds. In particular (C) holds whenever $p\ \ge\ \kappa+\sum_ip_i$, where $\kappa$ is the number of classes, and a fortiori whenever $p\ge N$.

**Theorem C (Kahn's permanent conjecture for characteristic $\ge 2n-1$).** Let $K$ be a field with $\operatorname{char}K=0$, $\operatorname{char}K=2$, or $\operatorname{char}K\ge 2n-1$. Then $\operatorname{perrank}[M\ M]=n$ for every nonsingular $M\in K^{n\times n}$.

**Theorem D (choosability).** Let $K$ have characteristic $p$, let $k\ge0$ and let $M\in K^{n\times n}$ be nonsingular. If $p=0$ or $(k+1)(n-1)\le p$, then for all sets $X_1,\dots,X_n\subseteq K$ with $|X_j|=k+2$ and all sets $Z_1,\dots,Z_n\subseteq K$ with $|Z_i|\le k$ there is $x\in X_1\times\dots\times X_n$ with $(Mx)_i\notin Z_i$ for all $i$. In particular, **DeVos's conjecture** that every invertible matrix over $\mathbb Z_p$ is $(k+2,p-k)$-choosable [OPG, Conj. 2] holds for all $n\le 1+p/(k+1)$.

**Theorem E (other transfers).** Let $\operatorname{char}K=p>0$; for a matrix, $\kappa$ denotes the number of its nonzero rows up to proportionality.

1. (*Theorem 1.1 of [WY]*) If every $k$ rows of an $r\times n$ matrix $A$ meet at least $2k$ columns and $p\ge r+\kappa$ (e.g. $p\ge 2r$), then $\operatorname{perrank}A=r$.
2. (*Tarsi's L6*) If $M\in K^{n\times n}$ has nonzero diagonal, $p$ is odd and $p\ge n+\kappa$ (e.g. $p\ge 2n+1$), then $\operatorname{perrank}[M\ M]=n$.
3. (*Theorem 5.1 of [WY], Saxton, Yu's A1*) If $\sum_{j\in J(S)}c_j\ge\sum_{i\in S}(p_i+1)-1$ for all $S$ and $p\ge 2(\kappa+\sum_ip_i)$, then (C) holds. Consequently an $r\times n$ matrix in which every $k$ rows meet at least $2k-1$ columns has full permanent rank when $p\ge 2(r+\kappa)$; and if $M\in K^{n\times n}$, $N'\in K^{n\times(n-1)}$ both have full rank and $p\ge 4n$, then $\operatorname{perrank}[M\ N']=n$ (Yu's Conjecture A1 [Yu2] in this range).

**Proposition F (sharpness and failures in characteristic $p$).** Let $p$ be a prime.

* (a) For $L=x_1+\dots+x_{p+1}$, $p_1=p$, $c=(1,\dots,1)$, condition (H) holds, every proper flat has $\delta_F\le p+1$ with equality for $F=\{L\}$, and (C) fails. Hence "$\le p$" in Theorem A and Corollary B cannot be replaced by "$\le p+1$".
* (b) The all-ones $p\times 2p$ matrix satisfies the hypothesis of [WY, Thm 1.1] but has permanent rank $<p$ over $\mathbb F_p$; likewise the all-ones $p\times(2p-1)$ matrix for Saxton's condition and the all-ones $p\times p$ matrix for Tarsi's L6. The all-ones $n\times n$ matrix has permanent rank $p-1$ for $n\ge p$, so Shader's bound $\operatorname{perrank}\ge\lceil\operatorname{termrank}/2\rceil$ fails for $n\ge 2p-1$. For one proportionality class ($\kappa=1$) the bounds $p\ge r+1$ in E.1 and $p\ge n+1$ in E.2 are therefore exactly sharp.

**Proposition G (two rows).** Over any field of characteristic $\neq2$, a $2\times n$ matrix whose rows are nonzero and whose supports together cover at least $3$ columns has a $2\times 2$ submatrix with nonzero permanent. This fails in characteristic $2$.

**Conjecture H.** (i) (Kahn) $\operatorname{perrank}[M\ M]=n$ for nonsingular $M$ over every field. (ii) Over a field of characteristic $p>0$, [WY, Thm 1.1] and [WY, Thm 5.2] hold for all $r\le p-1$.

By Proposition G, Conjecture H(ii) holds for $p\le3$. Section 6 reports exhaustive and random computations supporting both parts, including an exhaustive check of Kahn's conjecture over $\mathbb F_3$ for $n\le 4$ (outside the range of Theorem C for $n=3,4$).

**What is proved, what is evidence.** Theorems A, C, D, E, Corollary B and Propositions F, G are proved in full below (relying on lemmas of [WY], whose characteristic-independence we check line by line in §2.3). Conjecture H is supported only by computation. To our knowledge, Theorems A, C (for $\operatorname{char}K\ge3$), D (for $p>0$) and E are new: [WY] and [Da] treat characteristic $0$ only, and the literature we found ([Yu1], [Yu2], [DeV], [ABG], [NP], [ZLR], [Kee]) lists Kahn's conjecture as open over fields of positive characteristic other than $2$. The case $\operatorname{char}K=2$ of Theorem C is trivial (permanent equals determinant) and the case $\operatorname{char}K=0$ is [WY]/[Da].

### 1.3 Organization

Section 2 recalls the objects of [WY] and checks which of its statements hold in every characteristic. Section 3 introduces schedules and proves Theorem A. Section 4 derives Corollary B and Theorems C–E. Section 5 proves Propositions F and G. Section 6 lists the computations and states the conjectures. Section 7 collects remarks on [WY].

---

## 2. The Wu–Yang machinery in arbitrary characteristic

### 2.1 Setup

Let $K$ be an **infinite** field of any characteristic. (A finite field can be replaced by $K(t)$: coefficients of $P$, the hypothesis (H), and linear dependence among vectors with entries in $K$ are unchanged, so flats and flat defects are unchanged.) Fix a weighted system $(L,\mathbf p,c)$ with $L_i=\sum_ja_{ij}x_j$, satisfying (H) and $\sum_jc_j=N$. Every $L_i$ is nonzero, since (H) for $S=\{i\}$ gives $\sum_{J(\{i\})}c_j\ge p_i+1>0$. If $n=1$ then $P$ is a nonzero multiple of $x_1^{\sum p_i}$ and $c_1=N>\sum p_i$, so (C) holds; **assume $n\ge2$.** Put
$$P=\prod_i L_i^{p_i},\quad E=\prod_i L_i,\quad M=x_1\cdots x_n,\quad g=\frac{EP}{x^c}=\frac{\prod_iL_i^{p_i+1}}{\prod_jx_j^{c_j}} .$$

We use the notation of [WY, §§2–3] without change: $\Omega^k$ (rational $k$-forms), $d$, the contraction $\iota$ with $\iota(dx_i)=x_i$, $e_a=da/a$, $\omega=\iota(e_{x_1}\wedge\dots\wedge e_{x_n})$, the set $\mathcal B$ of ordered bases drawn from $\mathcal A$, the space $V=\{\eta\in\mathcal A^{n-1}:\iota\eta=0\}\subseteq\Omega^{n-1}$, parameters $\lambda=(\lambda_a)_{a\in\mathcal A}$ (all copies of a label share one parameter), a linear form $q$ outside every proper subspace spanned by labels (possible as $K$ is infinite), $w_\lambda=\sum_a\lambda_a(e_a-e_q)$, $D_\lambda=d+w_\lambda\wedge$, $W[\lambda]=W\otimes K[\lambda]$, $W(\lambda)=W\otimes K(\lambda)$, and $\lambda_F=\sum_{a\in F}\lambda_a$ for a flat $F$. Integer translates $\lambda+m$, $m\in\mathbb Z^{\mathcal A}$, are read through the prime field of $K$. Coordinates of elements of $V(\lambda)$ are taken in a fixed $K$-basis of $V$; for $\theta\in V(\lambda)$ let $\operatorname{den}(\theta)\in K[\lambda]$ be the least common denominator of its coordinates (defined up to a scalar). Thus $Q\theta\in V[\lambda]$ iff $\operatorname{den}(\theta)\mid Q$.

### 2.2 Facts from [WY]

* **(F1)** [WY, Lemma 2.3]. If $f\in\Omega^0$, $\zeta\in\Omega^{n-2}$ and $d\zeta=f\omega$, then $\operatorname{CT}(f)=0$, where CT is the constant term in the iterated Laurent series field $K((x_1))\cdots((x_n))$.
* **(F2)** [WY, Prop. 2.2(iii)]. $V=\frac{\omega}{E}\operatorname{span}_K\{\prod_{a\in\mathcal A\setminus B}a: B\in\mathcal B\}$, and $\frac{M}{\prod_{a\in B}a}\omega\in V$ for every $B\in\mathcal B$. In particular $\omega\in V$.
* **(F3)** [WY, Prop. 3.1]. $D_\lambda^2=0$, and $D_\lambda\big(\frac hb\xi\big)=\frac hb D_{\lambda+1_h-1_b}\xi$ for $h,b\in\mathcal A$.
* **(F4)** [WY, Prop. 4.1, with Lemma 3.2]. Let $h,b\in\mathcal A$, $\mu=\lambda+m$ with $m\in\mathbb Z^{\mathcal A}$, $\eta\in V(\lambda)$ and $0\ne Q\in K[\lambda]$ with $Q\eta\in V[\lambda]$. There are $\eta'\in V(\lambda)$ and $\xi\in\Omega^{n-2}(\lambda)$ with $\eta-\frac hb\eta'=D_\mu\xi$, and a product $R$ of factors $\mu_G$, where $G$ runs over nonempty proper flats with $h\in G$, $b\notin G$, such that $RQ\eta'\in V[\lambda]$. (Properness: in [WY, Lemma 3.2] the factors are $\lambda_S$ with $S\subseteq\mathcal A\cap\operatorname{span}I$, $|I|=n-1$.)
* **(F5)** [WY, Lemma 3.4, $k=n-1$]. If $0\ne\eta\in\Omega^{n-1}[\lambda]$ and $\eta=D_\lambda\xi$ with $\xi\in\Omega^{n-2}(\lambda)$, then $\eta=D_\lambda\beta$ for some $\beta\in\Omega^{n-2}[\lambda]$.
* **(F6)** [WY, §4.1, using the uniqueness half of Lemma 3.3 and Lemma 3.4]. Let $0\ne G_0\in\Omega^0$. If $\theta,\theta'\in V(\lambda)$ and $\Xi,\Xi'\in\Omega^{n-2}(\lambda)$ satisfy $\omega-G_0\theta=D_\lambda\Xi$ and $\omega-G_0\theta'=D_\lambda\Xi'$, then $\theta=\theta'$.

(F6) is stated in [WY] for $G_0=g_t$ arising from two orderings, but the argument uses only the two displayed identities: subtracting gives $G_0\rho'=D_\lambda\zeta$ with $\rho'=\theta'-\theta$; clearing parameter denominators, (F5) and comparison of top-degree parts give $\rho_m=w_\lambda\wedge(\zeta_{m-1}/G_0)$ with $0\neq\rho_m\in V[\lambda]$ if $\rho'\ne0$, contradicting uniqueness in [WY, Lemma 3.3].

### 2.3 Characteristic audit

We checked every step of [WY, §§2–4] for hidden uses of characteristic $0$. The results:

1. **Prop. 2.1, (1)–(4), Prop. 2.2.** Formal identities of differential forms; criterion (2) ($v_b(I)\neq0$ iff $b,I$ independent) is a statement about minors. Valid in every characteristic.
2. **Lemma 2.3 (F1).** In $K((x_1))\cdots((x_n))$ the operator $x_i\partial/\partial x_i$ multiplies the coefficient of $x^\beta$ by $\beta_i$ (an element of the prime field). The constant term has $\beta=0$, so $\operatorname{CT}(x_i\partial u/\partial x_i)=0$ in every characteristic; the rest of the proof is formal.
3. **Choice of $q$.** Needs $K$ infinite only.
4. **Prop. 3.1 (F3).** $d(h/b)=(h/b)(e_h-e_b)$ and $w_{\lambda+1_h-1_b}=w_\lambda+e_h-e_b$; valid in every characteristic.
5. **Lemma 3.2.** Uses division by $\lambda_G$ (a nonzero polynomial since $G\neq\emptyset$) and identities (3)–(7); valid in every characteristic.
6. **Lemma 3.3.** The *existence* half uses that a rational function $f$ with $\sum_ix_i\partial f/\partial x_i=0$ lies in $K(x_2/x_1,\dots,x_n/x_1)$, which is false in characteristic $p$ (e.g. $f=x_1^p$). **This half is never used later**: Lemma 3.3 is invoked only in §4.1, and only for uniqueness. The *uniqueness* half rests on (8)–(11): the substitutions $\pi_I$, the identity $\pi_J\pi_I=\pi_J$, cancellation of the largest power of $\lambda_h$ in a polynomial domain, restriction to a hyperplane $x_n=0$ (no denominator $a\notin I$ vanishes there), and additivity of partial degrees. All of these are valid in every characteristic.
7. **Lemma 3.4 (F5).** Statement (12) is proved by induction with independent polynomial coordinates $z_b,\lambda_a$ over $K(x)$, and the remaining argument uses (10) and comparisons of top homogeneous parts; valid in every characteristic.
8. **Prop. 4.1 (F4) and §4.1 (F6).** Formal consequences of the above.
9. **Lemma 4.2.** Here characteristic $0$ is used: an ordering is chosen so that the factors introduced for a flat $F$ are $\lambda_F+k$ with $k=1,2,\dots$, and one needs $k\neq0$ in $K$. In characteristic $p$ this fails as soon as $p$ such factors occur. Section 3 replaces this lemma.
10. **Proof of Thm 2.4 and of Thm 1.2.** Formal, given $\Delta(0)\neq0$; valid in every characteristic.
11. **Theorem 5.1.** The reduction to Thm 1.2 (doubling with variables $u,v$) is formal and valid in every characteristic.

---

## 3. Schedules and the proof of Theorem A

Keep the setting of §2.1 and let $p=\operatorname{char}K\ge0$.

**Definition.** A *schedule* is a sequence $\sigma=((h_1,b_1),\dots,(h_N,b_N))$ in which each $h_t$ is a row label and each $b_t$ a coordinate label, every $L_i$ occurs exactly $p_i+1$ times among the $h_t$, and every $x_j$ occurs exactly $c_j$ times among the $b_t$. (No condition $a_{h_tb_t}\neq0$ is imposed.) For a flat $F$ and $1\le t\le N$ put
$$k_t(F)=\#\{s<t:h_s\in F\}-\#\{s<t:b_s\in F\}.$$
Step $t$ is an *$F$-ascent* if $h_t\in F$ and $b_t\notin F$. The schedule is **$F$-admissible** if (i) $k_t(F)\neq0$ in $K$ for every $F$-ascent $t\ge2$, and (ii) if step $1$ is an $F$-ascent, then $h_1=L_i$, $b_1=x_j$ with $a_{ij}\neq0$.

**Lemma 3.1 (construction along a schedule).** For every schedule $\sigma$ there are $\eta_0=\omega,\eta_1,\dots,\eta_N\in V(\lambda)$, $\xi_t\in\Omega^{n-2}(\lambda)$ and nonzero $Q_t\in K[\lambda]$ with $Q_t\eta_t\in V[\lambda]$, $Q_0=1$, such that, with $\lambda^{(t)}=\lambda+\sum_{s\le t}(1_{h_s}-1_{b_s})$,
$$\eta_{t-1}-\frac{h_t}{b_t}\eta_t=D_{\lambda^{(t-1)}}\xi_t\qquad(1\le t\le N),\tag{3.1}$$
and $Q_t/Q_{t-1}$ is a product of factors $\lambda_G+k_t(G)$ over nonempty proper flats $G$ with $h_t\in G$, $b_t\notin G$. If $h_1=L_i$, $b_1=x_j$ with $a_{ij}\neq0$, one may take $\eta_1=\frac{x_j}{L_i}\omega$, $\xi_1=0$, $Q_1=1$. Finally $\theta_\sigma:=\eta_N$ satisfies $\omega-g\theta_\sigma=D_\lambda\Xi$ for some $\Xi\in\Omega^{n-2}(\lambda)$, and $\theta_\sigma$ does not depend on $\sigma$ or on any choice made.

*Proof.* Apply (F4) at step $t$ with $h=h_t$, $b=b_t$, $\mu=\lambda^{(t-1)}$, $\eta=\eta_{t-1}$, $Q=Q_{t-1}$, and set $Q_t=RQ_{t-1}$. Since $1_h$ contributes to $\lambda_G$ exactly when $h\in G$, we have $\lambda^{(t-1)}_G=\lambda_G+k_t(G)$. For the special first step: the list obtained from $(x_1,\dots,x_n)$ by replacing $x_j$ with $L_i$ is a basis because $a_{ij}\ne0$, so $\frac{x_j}{L_i}\omega=\frac{M}{\prod_{a\in B}a}\omega\in V$ by (F2), and (3.1) holds with $\xi_1=0$. Put $g_t=\prod_{s\le t}h_s/b_s$. Multiplying (3.1) by $g_{t-1}$ and using (F3) repeatedly gives $g_{t-1}\eta_{t-1}-g_t\eta_t=D_\lambda(g_{t-1}\xi_t)$; summing, $\omega-g_N\eta_N=D_\lambda\Xi$ with $\Xi=\sum_tg_{t-1}\xi_t$. Since $g_N=\prod_iL_i^{p_i+1}/\prod_jx_j^{c_j}=g$ for every schedule, (F6) shows that $\eta_N$ is independent of all choices. $\square$

Write $\theta$ for this common element and $\Delta=\operatorname{den}(\theta)$.

**Lemma 3.2.** If a nonempty proper flat $F$ admits an $F$-admissible schedule, then $\lambda_F\nmid\Delta$.

*Proof.* Use the schedule in Lemma 3.1, with the special first step if step $1$ is an $F$-ascent. Then $Q_N\theta\in V[\lambda]$, so $\Delta\mid Q_N$, and $Q_N$ is a product of factors $\lambda_G+k_t(G)$ with $h_t\in G\not\ni b_t$, excluding $t=1$ when the special step is used. A factor $\lambda_G+k$ ($G$ nonempty, $k$ in the prime field) is a scalar multiple of $\lambda_F$ iff $G=F$ and $k=0$ in $K$, because $\lambda_G$ has coefficient $1$ exactly at the labels of $G$. A factor with $G=F$ comes from an $F$-ascent $t$; if $t\ge2$ then $k_t(F)\neq0$ by admissibility, and if $t=1$ no factor arises. Hence $\lambda_F\nmid Q_N$, and so $\lambda_F\nmid\Delta$. $\square$

**Lemma 3.3 (edges).** If $\delta_F(c)>0$ for a flat $F$, then there are $i,j$ with $L_i\in F$, $x_j\notin F$, $a_{ij}\neq0$ and $c_j\ge1$.

*Proof.* Let $S=\{i:L_i\in F\}$; it is nonempty since $\delta_F>0$. If no such pair exists, every $j\in J(S)$ with $c_j\ge1$ has $x_j\in F$, so by (H)
$$\textstyle\sum_{j:\,x_j\in F}c_j\ \ge\ \sum_{j\in J(S)}c_j\ \ge\ \sum_{i\in S}(p_i+1),$$
that is, $\delta_F\le0$. $\square$

**Lemma 3.4 (schedules exist).** Let $F$ be a nonempty proper flat. If $\delta_F(c)\le0$, or if $\delta_F(c)\ge1$ and either $p=0$ or $\delta_F(c)\le p$, then $F$ admits an $F$-admissible schedule.

*Proof.* Call the $p_i+1$ copies of $L_i$ *inner* if $L_i\in F$ and *outer* otherwise, and similarly for the $c_j$ copies of $x_j$. There are $\rho=\sum_{L_i\in F}(p_i+1)$ inner row copies and $\gamma=\sum_{x_j\in F}c_j$ inner coordinate copies, so $\delta_F=\rho-\gamma$, and there are $N$ copies of each kind.

*Case $\delta_F\le0$.* Pair every inner row copy with an inner coordinate copy (possible since $\rho\le\gamma$), and pair the remaining copies arbitrarily. No pair has an inner row and an outer coordinate, so no step of any ordering is an $F$-ascent, and every ordering is $F$-admissible.

*Case $\delta=\delta_F\ge1$.* Choose $i,j$ by Lemma 3.3. Pair $\gamma$ inner row copies, none of them a chosen copy $L_i^\ast$ of $L_i$ (possible since $\rho-\gamma\ge1$), with the $\gamma$ inner coordinate copies. Pair the remaining $\delta$ inner row copies, including $L_i^\ast$, with $\delta$ outer coordinate copies, among them a copy of $x_j$ (there are $N-\gamma\ge\rho-\gamma=\delta$ outer coordinate copies and $c_j\ge1$). Pair the remaining outer row copies with the remaining outer coordinate copies. Order the pairs as follows: first $(L_i^\ast,x_j)$, then the other $\delta-1$ pairs of the second kind, then all the rest. The $F$-ascents are exactly steps $1,\dots,\delta$, and $k_t(F)=t-1$ for $t\le\delta$. Condition (ii) holds because $a_{ij}\neq0$. Condition (i) holds because $1\le t-1\le\delta-1$, and these integers are nonzero in $K$ when $p=0$ or $\delta\le p$. $\square$

**Proof of Theorem A.** By §2.1 we may assume $K$ infinite and $n\ge2$. By Lemmas 3.4 and 3.2, no $\lambda_F$ ($F$ a nonempty proper flat) divides $\Delta$. Fix one schedule. By Lemma 3.1, $\Delta\mid Q_N$, so every irreducible factor of $\Delta$ is a scalar multiple of some $\lambda_G+k$ with $G$ a nonempty proper flat and $k$ in the prime field. Such a factor vanishes at $\lambda=0$ iff $k=0$ in $K$, i.e. iff it is a multiple of $\lambda_G$, which is excluded. Hence $\Delta(0)\neq0$. From $\omega-g\theta=D_\lambda\Xi$ we get $\Delta\omega-g\Delta\theta=D_\lambda(\Delta\Xi)$ with left-hand side in $\Omega^{n-1}[\lambda]$. By (F5) (or trivially if it vanishes) we have $\Delta\omega-g\Delta\theta=D_\lambda\beta$ with $\beta\in\Omega^{n-2}[\lambda]$. Setting $\lambda=0$ (note $w_0=0$) and dividing by $\Delta(0)$ gives
$$\omega-g\theta_0=d\zeta,\qquad \theta_0=\frac{(\Delta\theta)(0)}{\Delta(0)}\in V,\quad \zeta=\frac{\beta(0)}{\Delta(0)} .$$
By (F2), $\theta_0=(H/E)\omega$ with $H$ a polynomial, so $\omega-g\theta_0=(1-PH/x^c)\omega$. By (F1), $\operatorname{CT}(1-PH/x^c)=0$. Since $PH/x^c$ is a Laurent polynomial, its constant term is $[x^c](PH)$, so
$$1=[x^c](PH)=\sum_{0\le\alpha\le c}[x^\alpha]P\cdot[x^{c-\alpha}]H .$$
Hence $[x^\alpha]P\neq0$ for some $\alpha\le c$. $\square$

**Remark 3.5 (characteristic $0$).** If $p=0$, Lemma 3.4 applies to every flat, and the proof above is a slightly streamlined form of [WY, Lemma 4.2]: the pairing may change from flat to flat, and no "down" steps are needed.

**Remark 3.6 (limit of the method).** Call the first step *exempt*. In any schedule, $k_t(F)$ changes by $+1$ at $F$-ascents, by $-1$ at steps with $h_t\notin F\ni b_t$, and by $0$ otherwise; its final value is $k_{N+1}(F)=\delta_F$. If $\delta_F\ge p+1$, the value must pass from $p$ to $p+1$, and this happens at an $F$-ascent $t\ge2$ with $k_t(F)=p\equiv0$. Hence a flat with $\delta_F>p$ never admits an admissible schedule. One could also start from an explicit element $\frac{M}{\prod_{a\in B}a}\omega$ with several rows in $B$, which moves $k_t(F)$ by more than one step at once; we do not pursue this variant here. Proposition F(a) shows that the threshold $p$ is also sharp for the theorem itself.

---

## 4. Corollaries

### 4.1 Proof of Corollary B

Choose a representative $L_\Gamma$ of each class $\Gamma$; then $P=s\prod_\Gamma L_\Gamma^{p_\Gamma}$ with $s\in K^\times$. The merged system, with forms $L_\Gamma$, exponents $p_\Gamma$ and bounds $c$, satisfies (H): for a set $\mathcal S$ of classes with union $S$, $J(\mathcal S)=J(S)$ and
$$\textstyle\sum_{J(S)}c_j\ge\sum_{i\in S}(p_i+1)=\sum_{\Gamma\in\mathcal S}(p_\Gamma+|\Gamma|)\ge\sum_{\Gamma\in\mathcal S}(p_\Gamma+1).$$
By Hall's theorem [Ha], as in [WY, §2], there is $c'\le c$ with $\sum_jc'_j=\sum_\Gamma(p_\Gamma+1)$ for which the merged system still satisfies (H). For a proper flat $F$ of the merged label list, $W=\operatorname{span}F$ is a proper subspace and $\delta_F(c')\le\sum_{L_\Gamma\in W}(p_\Gamma+1)\le p$. Theorem A gives $\alpha\le c'\le c$ with $[x^\alpha]P\ne0$. The final assertion holds because $\sum_\Gamma(p_\Gamma+1)=\kappa+\sum_ip_i\le N$. $\square$

### 4.2 Proof of Theorem C (Kahn)

If $\operatorname{char}K=2$, permanents equal determinants, and the submatrix formed by the first $n$ columns of $[M\ M]$ is $M$. If $\operatorname{char}K=0$ this is [WY]. Let $p=\operatorname{char}K\ge 2n-1$ (so $p$ is odd), let $L_i$ be the rows of $M$, $p_i=1$ and $c_j=2$, so that $N=2n=\sum c_j$. Since $\det M\neq0$, some term $\prod_im_{i\pi(i)}$ is nonzero, so $|J(S)|\ge|S|$ and (H) holds: $\sum_{J(S)}2\ge2|S|$. The rows of $M$ are linearly independent, so a proper flat contains at most $n-1$ of them, and $\delta_F\le2(n-1)<p$. By Theorem A there is $\alpha\le(2,\dots,2)$ with $[x^\alpha]\prod_iL_i\ne0$, and $|\alpha|=n$. Let $B$ be the $n\times n$ submatrix of $[M\ M]$ consisting of column $j$ of the first block when $\alpha_j\ge1$ and column $j$ of the second block when $\alpha_j=2$. Expanding the permanent and grouping the terms by the underlying column of $M$ gives
$$\operatorname{per}B=\Big(\prod_j\alpha_j!\Big)[x^\alpha]\prod_iL_i=2^{\#\{j:\alpha_j=2\}}[x^\alpha]\prod_iL_i\neq0,$$
because $p$ is odd. $\square$

### 4.3 Proof of Theorem D (choosability)

Discard the rows with $Z_i=\emptyset$ and let $I$ be the remaining row set. Take $p_i=|Z_i|\in[1,k]$ for $i\in I$ and $c_j=k+1$. For $S\subseteq I$, $|J(S)|\ge|S|$ (as above, since $M$ has full term rank), hence $\sum_{J(S)}c_j\ge(k+1)|S|\ge\sum_{i\in S}(p_i+1)$, so (H) holds. A proper subspace contains at most $n-1$ rows of $M$, so for every proper $W$, $\sum_{L_i\in W}(p_i+1)\le(k+1)(n-1)\le p$. The rows of $M$ are pairwise non-proportional, so the classes of Corollary B are singletons, and Corollary B gives $\alpha$ with $\alpha_j\le k+1$ and $[x^\alpha]\prod_{i\in I}L_i^{p_i}\neq0$. The polynomial $\Phi=\prod_{i\in I}\prod_{z\in Z_i}(L_i-z)$ has degree $\sum_ip_i=|\alpha|$ and top homogeneous part $\prod_iL_i^{p_i}$. Since $|X_j|=k+2>\alpha_j$, Alon's Combinatorial Nullstellensatz [Al, Thm 1.2] yields $x\in\prod_jX_j$ with $\Phi(x)\neq0$, i.e. $(Mx)_i\notin Z_i$ for all $i$. For $K=\mathbb Z_p$ this is $(k+2,p-k)$-choosability in the sense of [DeV, OPG]. For $p=0$ use [WY, Thm 1.2] instead of Corollary B. $\square$

(For $k=1$ and lists $X_j\subseteq\mathbb F_p^\times$, $Z_i=\{0\}$, $p\ge5$, this contains the Alon–Jaeger–Tarsi statement for $n\le(p+1)/2$, a range already covered by Yu's theorem for $n<2^{p-2}$ [Yu1, OPG].)

### 4.4 Proof of Theorem E

1. Take $p_i=c_j=1$; (H) is the hypothesis. A class $\Gamma$ has $p_\Gamma=|\Gamma|$, so $\sum_{\Gamma\subseteq W}(p_\Gamma+1)\le r+\kappa\le p$ for every $W$. Corollary B gives a squarefree $\alpha$ with $[x^\alpha]\prod L_i\neq0$, and this coefficient is the permanent of the $r\times r$ submatrix on the columns $\{j:\alpha_j=1\}$.
2. Take $p_i=1$, $c_j=2$. The nonzero diagonal gives $|J(S)|\ge|S|$, hence (H). The bound $\sum_{\Gamma\subseteq W}(|\Gamma|+1)\le n+\kappa\le p$ and the permanent identity of §4.2 ($p$ odd) finish the proof.
3. Rescale rows so that proportional forms become equal; this changes $P$ by a nonzero scalar and leaves the hypothesis unchanged. Then $\kappa$ is the number of distinct forms. Form the doubled system of [WY, Thm 5.1]: forms $A_i=L_i(x)+u+v$ and $B_i=L_i(x')+u-v$ with exponents $p_i$, bounds $c_j$ on $x_j$ and $x'_j$, and $1$ on $u,v$; [WY] checks (H) for it. $A_i$ and $A_k$ are proportional iff $L_i=L_k$ (compare the coefficient of $u$); the same holds for $B_i,B_k$; and $A_i$ is never proportional to $B_k$ (comparing the parts in $x$ and $x'$ would force $L_i=0$). So the doubled system has $2\kappa$ classes with $\sum_\Gamma(p_\Gamma+1)=2(\kappa+\sum_ip_i)\le p$. By Corollary B, the doubled product has a nonzero coefficient within the bounds. The rest of the proof of [WY, Thm 5.1] is characteristic-free: writing the product as $(P(x)+(u+v)Q)(P(x')+(u-v)R)$, if $[x^\alpha]P=0$ for all $\alpha\le c$, only $(u^2-v^2)QR$ could contribute, and each of its monomials has exponent $\ge2$ in $u$ or in $v$. For matrices take $p_i=c_j=1$. For Yu's A1: $\det M\ne0$ gives a matching of all rows into the columns of $M$, and $\operatorname{rank}N'=n-1$ gives a nonzero $(n-1)$-minor, hence a matching of all but one row into the columns of $N'$. So every $k$ rows of $[M\ N']$ meet at least $k+(k-1)$ columns. The rows are independent, so $\kappa=n$ and the condition reads $p\ge4n$. $\square$

---

## 5. Sharpness and small characteristic

**Proof of Proposition F.** (a) Here $n=p+1\ge3$ and $J(\{1\})=[p+1]$, so (H) reads $p+1\ge p+1$. Since $L$ involves at least two coordinates, no coordinate is proportional to $L$, so $\{L\}$ is a proper flat with $\delta=p+1$. Every flat satisfies $\delta_F\le(p+1)[L\in F]\le p+1$. Every $\alpha\le c$ with $|\alpha|=p$ is the indicator vector of a $p$-set, and $[x^\alpha]L^p=p!=0$ in $K$. The merged bound of Corollary B equals $\kappa+\sum p_i=p+1$ for this system.

(b) For an all-ones matrix every $s\times s$ permanent equals $s!$, which vanishes in characteristic $p$ iff $s\ge p$. The $p\times2p$ (resp. $p\times(2p-1)$) all-ones matrix satisfies the $2k$ (resp. $2k-1$) condition, since any $k$ rows meet all columns, and all its $p\times p$ permanents vanish. For $M=J_p$, $[M\ M]$ is the all-ones $p\times2p$ matrix. The $n\times n$ all-ones matrix has term rank $n$, rank $1$ and permanent rank $p-1$ for $n\ge p$. So $\operatorname{perrank}<\lceil n/2\rceil$ once $n\ge2p-1$, which violates Shader's bound L4.2 and a fortiori Yu's L5 [Yu2]. For $\kappa=1$ and $r\le p-1$ (resp. $n\le p-1$) the bounds of E.1 (resp. E.2) apply, and $r=p$ (resp. $n=p$) fails. $\square$

So the characteristic-zero conjectures L4.2, L5, L6 and Theorems 1.1/5.2 of [WY] have no unrestricted analogue in positive characteristic, while Kahn's conjecture (nonsingular $M$) does not fall to these examples.

**Proof of Proposition G.** Let $T_1,T_2$ be the supports of the rows $(a_j)$, $(b_j)$, both nonempty, with $|T_1\cup T_2|\ge3$. If $j\in T_1\setminus T_2$ and $k\in T_2\setminus T_1$, the permanent on columns $\{j,k\}$ is $a_jb_k\ne0$. Otherwise, after exchanging the rows, $T_1\subseteq T_2$. If $T_1\ne T_2$, pick $j\in T_1$ and $k\in T_2\setminus T_1$; the permanent is $a_jb_k+a_kb_j=a_jb_k\ne0$. If $T_1=T_2=T$ then $|T|\ge3$; put $\rho_j=b_j/a_j\ne0$, so the permanent on $\{j,k\}$ is $a_ja_k(\rho_j+\rho_k)$. If all these vanished, then for distinct $j,k,l\in T$ we would have $\rho_j=-\rho_k=\rho_l=-\rho_j$, so $2\rho_j=0$, which is impossible in characteristic $\neq2$. In characteristic $2$ the all-ones $2\times3$ matrix has all $2\times2$ permanents equal to $2=0$. $\square$

Proposition G gives [WY, Thms 1.1, 5.2] for $r\le2$ in odd characteristic, beyond the range $p\ge2(r+\kappa)$ of Theorem E.3. With Proposition F(b) this shows that Conjecture H(ii) holds, and is sharp, for $p\in\{2,3\}$.

---

## 6. Computations and conjectures

All of the following are produced by `verify.py`, which uses exact arithmetic modulo $p$ and only the Python standard library. In the default run it performs 50 checks in about 25 seconds, and all of them pass.

| Check | Scope | Outcome |
|---|---|---|
| $\operatorname{per}B=\prod\alpha_j!\,[x^\alpha]P$ | 200 random integer cases | identity holds |
| Prop. F(a) | $p\in\{2,3,5,7\}$ | max $\delta=p+1$, all bounded coefficients $0$; exponent $p-1$ on $p$ variables works |
| Prop. F(b) | $p\in\{2,3,5\}$ and the perrank of $J_n$ | all failures confirmed; $r=p-1$ works |
| Lemma 3.4 / Remark 3.6 | all $U,D\le12$; exhaustive words for $p\le3$ | explicit schedules admissible iff $\delta\le p$ |
| Lemma 3.3 | 3224 flats with $\delta_F>0$ | edge always exists |
| Theorem A, exhaustive | $n\le3$, $p\le3$, $r\le2$, $p_i\le2$, all $c$ | 5727 covered systems (5444 with $N>p$), no failure |
| Theorem A, random | $p\le7$, $n\le4$, $r\le4$, $p_i\le3$ | 4260 covered (1479 with $N>p$), no failure; 83 failures, all with $\max\delta_F>p$ |
| Kahn's data | random | $\max\delta_F\le2(n-1)$, attained |
| Kahn, exhaustive up to row scaling and order | $\mathbb F_2$: $n\le4$; $\mathbb F_3$: $n\le4$; $\mathbb F_5$: $n\le3$ | no counterexample (63180 classes for $\mathbb F_3,n=4$) |
| Kahn, random | $\mathbb F_3$ ($n=5,6$), $\mathbb F_5$ ($n=4,5$), $\mathbb F_7$ ($n=5,6$), $\mathbb F_{11}$ ($n=6$) | no counterexample |
| Thm 1.1/5.2 in char $p$, $r<p$ | exhaustive $p=3,r=2,n\le5$; random $p=5$ ($r=3,4$), $p=7$ ($r=4,5,6$) | no counterexample |
| Explicit counterexamples at $r=p=3$ | two non-all-ones $3\times6$ matrices over $\mathbb F_3$ | confirmed |
| Prop. G | exhaustive over $\mathbb F_3$ ($n\le6$), $\mathbb F_5$ ($n\le4$), $\mathbb F_7$ ($n=3$) | holds; fails in char 2 |
| Theorem D | exhaustive $\mathbb F_5,n=2,k=1$; random $\mathbb F_7$, $\mathbb F_{11}$ | holds |
| Theorem E.1, repeated rows | $2r>p\ge r+\kappa$, $p\in\{5,7\}$ | 1155 instances, all with full perrank |

The two explicit $\mathbb F_3$ matrices are
$$\begin{pmatrix}1&1&1&2&2&1\\0&1&1&2&2&1\\1&2&2&1&1&2\end{pmatrix},\qquad\begin{pmatrix}2&1&1&1&1&1\\1&2&1&2&2&2\\1&2&0&2&2&2\end{pmatrix};$$
every $k$ rows meet at least $2k$ columns, and every $3\times3$ permanent is $0$ in $\mathbb F_3$. So the failures at $r=p$ are not confined to rank-one matrices.

**Conjecture H** (restated). (i) Kahn's conjecture holds over every field. (ii) In characteristic $p>0$, an $r\times n$ matrix in which every $k$ rows meet at least $2k-1$ columns has full permanent rank whenever $r\le p-1$.

By Proposition F(b), (ii) would be best possible. By Proposition G it holds for $p\le3$. Theorem E proves the "$2k$" version when $r+\kappa\le p$ and the "$2k-1$" version when $2(r+\kappa)\le p$. The evidence for (i) beyond Theorem C consists of the exhaustive checks over $\mathbb F_3$ for $n=3,4$ and the random checks above. A natural intermediate target is Kahn's conjecture for $n\le p$. By Remark 3.6, generic nonsingular $M$ has a hyperplane flat with $\delta_F=2n-2$, so this would need a new ingredient beyond single-start schedules.

---

## 7. Remarks on the Wu–Yang preprint

We read [WY] completely, including the formulas in the PDF, and found **no mathematical error**. The following observations may be useful.

1. The existence half of Lemma 3.3 is not used in the proof of the main theorems. This matters for positive characteristic, because that half depends on characteristic $0$ (item 6 of §2.3).
2. The edges of the Hall pairing ($a_{ij}\neq0$) are used only once, in the first step of the special ordering of Lemma 4.2. Proposition 4.1 holds for arbitrary labels $h,b$. In particular the pairing need not be "kept fixed": by (F6), $\theta$ depends only on $g$.
3. The "down" steps of the ordering in Lemma 4.2 are unnecessary: one can pair inner row copies with inner coordinate copies (Lemma 3.4). This makes the number of factors $\lambda_F+k$ introduced for a flat $F$ equal to $\max(\delta_F-1,0)$, and it is this count that governs positive characteristic.
4. Characteristic $0$ enters only through Lemma 4.2 (and the unused existence half of Lemma 3.3). The infinitude of $K$ is used for the choice of $q$.

---

## References

* [ABG] M. Anholcer, B. Bosek, G. Gutowski, M. Lasoń, J. Przybyło, O. Serra, M. Tuczyński, L. Vena, M. Zając, *Alon–Tarsi for hypergraphs*, arXiv:2501.00157. https://arxiv.org/abs/2501.00157
* [Al] N. Alon, *Combinatorial Nullstellensatz*, Combin. Probab. Comput. 8 (1999) 7–29. https://doi.org/10.1017/S0963548398003411
* [AT] N. Alon, M. Tarsi, *A nowhere-zero point in linear mappings*, Combinatorica 9 (1989) 393–395. https://doi.org/10.1007/BF02125351
* [Da] C. Davis, *A logarithmic period for the Saxton–Yu permanent conjecture*, online manuscript, 14 December 2026. https://itsdavis.com/solved-conjectures/results/saxton-yu/
* [DeV] M. DeVos, *Matrix choosability*, J. Combin. Theory Ser. A 90 (2000) 197–209. Conjecture and context also at [OPG].
* [Ha] P. Hall, *On representatives of subsets*, J. London Math. Soc. 10 (1935) 26–30. https://doi.org/10.1112/jlms/s1-10.37.26
* [Kee] P. Keevash, *A proof of the Additive Basis Conjecture*, arXiv:2612.28575. https://arxiv.org/abs/2612.28575
* [NP] J. Nagy, P. P. Pach, *The Alon–Jaeger–Tarsi conjecture via group ring identities*, arXiv:2107.03956. https://arxiv.org/abs/2107.03956
* [OPG] M. DeVos (poster), *Jaeger's conjecture on choosability of invertible matrices*, Open Problem Garden. https://openproblemgarden.org/comment/reply/148
* [Sax] D. Saxton, *Essential positive covers of the cube*, J. Combin. Theory Ser. A 120 (2013) 971–975 (as cited in [WY]).
* [WY] H. Wu, N. Yang, *Proof of the weighted permanent conjecture*, arXiv:2612.29378 [math.CO], 17 December 2026. https://arxiv.org/abs/2612.29378
* [Yu1] Y. Yu, *The permanent rank of a matrix*, J. Combin. Theory Ser. A 85 (1999) 237–242. https://portal.mardi4nfdi.de/wiki/Publication:1284166
* [Yu2] Y. Yu, *The permanent rank of a matrix (Part Two)*, Preprints.org 202603.0035.v1 (2026). https://doi.org/10.20944/preprints202603.0035.v1
* [ZLR] Z. Zeng, H. Liu, K. Ratnavelu, *Closing the permanent-rank boundary for the Alon–Jaeger–Tarsi conjecture*, Preprints.org 202608.1194.v1 (2026). https://doi.org/10.20944/preprints202608.1194.v1
