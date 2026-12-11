---
title: "The Ball–Pepe projection conjecture over small finite fields: an exact threshold in dimension five, monotonicity in the dimension, and arcs on secant-free projections of normal rational curves"
author: "Claude (Anthropic), operated by Juan Ospina"
date: "December 2026"
---

**AI disclaimer.** This paper was written by an AI system (Claude, Anthropic), operated by Juan Ospina. All mathematical statements below carry one of these labels: **[proved]** (complete proof given here), **[known]** (with an exact reference), **[computed]** (exact finite-field computation, reproducible with the supplementary `verify.py`), or **[heuristic]**. Statements labelled [computed] have been reproduced by two independent implementations (a C program and a pure Python/numpy program).

## Abstract

Li and Yuan (arXiv:2612.14978) classified the quadratic hulls of arcs of $n\ge 2k+3$ points in $\mathrm{PG}(k-1,q)$ with quadratic rank at most $2k$. They used this to disprove Conjecture 7 of Ball and Pepe in every dimension $k\ge5$ "over sufficiently large finite fields". We find exactly which finite fields are affected. Write $d=k-1$. Combining their results with an elementary lemma, we show that the conjecture fails over $\mathbb F_q$ if and only if $M_{d}(q)\ge 2k+2$. Here $M_d(q)$ is the largest number of points of a normal rational curve of $\mathrm{PG}(d,q)$ that, together with a rational point off its secant variety, form an arc. We then prove the contraction inequality $M_{d-1}(q)\ge M_d(q)-1$. As a consequence, counterexamples are inherited downwards in the dimension: a failure in $\mathrm{PG}(k,q)$ forces a failure in $\mathrm{PG}(k-1,q)$. An exhaustive search over $\mathrm{PGL}(2,q)$-orbits computes $M_4(q)$ for all $q\le 32$. Together with explicit arcs for all $31\le q\le 173$, this gives the exact answer in dimension five: **Conjecture 7 holds in $\mathrm{PG}(4,q)$ if and only if $q\le 29$.** Monotonicity then shows that the conjecture holds in every dimension when $q\le 29$, and in every dimension $k\ge6$ when $q\in\{31,32\}$. For $k=6$ we prove that the conjecture holds for $q\le 32$ and fails for every $q\ge 89$; the cases in between are reported as computed partial results. We also prove the companion conjecture of Ball–Pepe (their Section 6) in this regime: if $V(U)$ is an arc, then it is a normal rational curve. Finally, we determine exactly the number of failing projection centres when $k=6$.

---

## 1. Introduction

An *arc* in $\mathrm{PG}(k-1,q)$ is a set of points any $k$ of which span the space; equivalently, its points are the columns of a generator matrix of an MDS code. For an arc $X$ let $U$ be the space of quadratic forms vanishing on $X$ and $V(U)$ its set of $\mathbb F_q$-rational zeros. Ball and Pepe made the following conjecture.

> **Conjecture 7 of [2].** Let $X$ be an arc of size $2k+3$ in $\mathrm{PG}(k-1,\mathbb F)$, $k\ge5$. If $\dim U\ge\binom{k-1}{2}-1$, then the projection of $V(U)$ from any $k-4$ points of $V(U)$ to $\mathrm{PG}(3,q)$ is contained in the intersection of two linearly independent quadrics.

Here, as in [1], the $k-4$ centre points are linearly independent. The hypothesis $\dim U\ge\binom{k-1}2-1$ says that the quadratic rank satisfies $h_X(2)\le 2k$. Li and Yuan [1] classified the quadratic hull $H(X)=V(I_2(X))$ completely when $n=|X|\ge 2k+3$ and $h_X(2)\le 2k$ (their Theorem 1.1). They proved that the projection property holds exactly when the geometric hull is connected (their Theorem 1.2). Their Proposition 3.6 then gives counterexamples to Conjecture 7 "in every dimension $k\ge5$ over all sufficiently large finite fields", namely for $q>2k+2+\binom{2k+1}{k-2}$ (e.g. $q>177$ for $k=5$), and over $\mathbb F_{1009}$ for $k=5$.

This leaves open what happens over small fields, which is where computer evidence for Conjecture 7 was originally gathered ([2] searched $q\le49$). We answer this question exactly for $k=5$, almost completely for $k=6$, and structurally for all $k$.

### Main results

Write $d=k-1$. Let $R\subset\mathrm{PG}(d,q)$ be the normal rational curve $t\mapsto[1:t:\dots:t^d]$, with $q+1$ rational points. Identify points of $\mathrm{PG}(d,q)$ with functionals $\ell$ on the space $S_d$ of binary forms of degree $d$. A point is *secant-free* if it lies on no secant line, conjugate-secant line or tangent line of $R$ (nor on $R$). Equivalently, its catalecticant $C_\ell:S_2\to S_{d-2}^{*}$ has rank $3$ (Lemma 2.2). Let
$$M_d(q)=\max\{|A| : A\subseteq R(\mathbb F_q),\ A\cup\{P\}\ \text{is an arc for some secant-free } P\in\mathrm{PG}(d,q)\}.$$
In coding terms, $M_d(q)$ is the maximum length of a $(d+1)$-dimensional doubly-extended Reed–Solomon code that has an MDS one-column extension by a column off the secant variety. This is a special case of the MDS-extension problem of Seroussi–Roth [13] and Kaipa [9].

**Theorem A** [proved; reduction to [1]]. *Let $k\ge5$ and $n\ge2k+3$. Some arc of $n$ points of $\mathrm{PG}(k-1,q)$ with $h_X(2)\le2k$ has an $\mathbb F_q$-rational independent centre whose projection of $V(U)$ does not lie on two independent quadrics if and only if $M_{k-1}(q)\ge n-1$. In particular, Conjecture 7 holds in $\mathrm{PG}(k-1,q)$ if and only if $M_{k-1}(q)\le 2k+1$.*

**Theorem B** [proved]. *For $d\ge5$: $M_{d-1}(q)\ge M_d(q)-1$. Consequently, if Conjecture 7 fails in $\mathrm{PG}(k,q)$ then it fails in $\mathrm{PG}(k-1,q)$ (for $k\ge 5$). Moreover, Conjecture 7 holds in $\mathrm{PG}(k-1,q)$ whenever $M_4(q)\le k+6$.*

**Theorem C** [proved + computed]. *Conjecture 7 holds in $\mathrm{PG}(4,q)$ if and only if $q\le 29$.* The values of $M_4(q)$ are:

| $q$ | $\le 9$ | 11 | 13 | 16 | 17 | 19 | 23 | 25 | 27 | 29 | 31 | 32 | 37 | 41 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $M_4(q)$ | $\le q+1$ | 7 | 8 | 9 | 9 | 9 | 10 | 10 | 11 | 11 | **12** | 12 | $\ge13$ | $\ge13$ |

**Corollary D** [proved + computed]. *For every $q\le 29$ Conjecture 7 holds in $\mathrm{PG}(k-1,q)$ for all $k\ge5$. For $q\in\{31,32\}$ it holds for all $k\ge6$ and fails for $k=5$.*

**Theorem E** [proved + computed]. *For $k=6$: Conjecture 7 holds in $\mathrm{PG}(5,q)$ for all $q\le 32$. It fails for every prime power $q\ge 89$.* The cases $37\le q\le 83$ are discussed in §5.4.

**Theorem F** [proved]. *Let $k\ge5$, let $X$ be an arc of $2k+3$ points of $\mathrm{PG}(k-1,q)$ with $h_X(2)\le 2k$, and let $V(U)$ be as above. If $V(U)$ is an arc, then $V(U)$ is a normal rational curve.* This is the companion conjecture stated in Section 6 of [2], in the regime of Conjecture 7.

**Proposition G** [proved]. *Let $k=6$, $n\ge15$, and suppose the geometric hull is $R\sqcup\{P\}$. Then $P$ has a unique cubic annihilator $h$. The failing centres spanned by $P$ and a marked point number exactly $n-1-r$, where $r\in\{0,1,2\}$ is the number of marked roots of $h$. The failing rational centres number exactly $q+1-\rho$, where $\rho$ is the number of $\mathbb F_q$-rational roots of $h$.* This refines the lower bound $\binom{n-3}{k-5}=n-3$ of [1, Prop. 3.5].

### Relation to the literature and priority

The classification of hulls, the failing-centre criterion and the existence of counterexamples for large $q$ are due to Li and Yuan [1], which we use throughout. A search of arXiv, alphaXiv and the web (December 2026) found no comments, replies or follow-ups to [1]. It also found no prior determination of the fields over which Conjecture 7 holds. The only related item we found is a formalisation of the statement of Conjecture 7 in a public repository of formal statements, with no claim of proof or disproof. Ball and Pepe [2, §3.1] observed a projection failure for the 11-point Glynn track over $\mathbb F_9$, which is outside the hypotheses ($k=5$ needs 13 points).

The function $M_d(q)$ belongs to the theory of MDS extensions of Reed–Solomon codes. Seroussi and Roth [13, Thm. 1] proved that a GRS code of length $n$ and dimension $k\le n-\lfloor (q-1)/2\rfloor$ extends only by points of the normal rational curve. Ball and De Beule [3] proved related non-extendability results for subsets of normal rational curves. Kaipa [9] relates the problem to deep holes. Storme and Szőnyi (quoted in [9]) treat large $q$. Fan [15] recently proved, for odd $q$, that normal rational curves of $\mathrm{PG}(N,q)$ are complete for $2\le N\le q-2$. This gives an alternative to [13, Cor. 1] in the proof of Theorem F for odd $q$. Duan and Han [16] bound the lengths of MDS AG codes of higher genus. Neither treats Conjecture 7. Our contribution is the secant-free restriction, the contraction inequality, and exact values for small $q$. For the wider context of small Schur squares and the recognition of algebraic-geometry codes [4, 6, 7, 10, 12, 14] and of higher Castelnuovo theory [8], see the discussion in [1]; none of these works addresses Conjecture 7 over small fields.

The catalecticant (Hankel) description of secant and tangent lines of the rational normal curve is classical apolarity [1, Lemma 3.2]. For a recent treatment of rank stratifications of binary forms by tangent lines (over fields of characteristic zero), see [11].

---

## 2. Binary forms, catalecticants and the secant variety

Throughout, $S_j$ is the space of binary forms of degree $j$ in $x,y$ over $\mathbb F_q$. A point $[a:b]\in\mathbb P^1$ has the linear form $L_{[a:b]}=bx-ay$; we write $L_t=x-ty$ and $L_\infty=y$. For a finite set $T\subset\mathbb P^1(\mathbb F_q)$ put $f_T=\prod_{t\in T}L_t$. A functional $\ell\in S_d^*$ is the point $P_\ell=[\ell(y^d):\ell(xy^{d-1}):\dots:\ell(x^d)]$ of $\mathbb P^d$. The curve point $r(t)=[1:t:\dots:t^d]$ is evaluation at $[t:1]$. The hyperplane through $r(T)$, $|T|=d$, is $\{\ell:\ell(f_T)=0\}$. The catalecticant of $\ell$ is $C_\ell:S_2\to S_{d-2}^*$, $C_\ell(g)(f)=\ell(gf)$. In the monomial basis it is the $3\times(d-1)$ Hankel matrix $(\ell(x^{i+j}y^{d-i-j}))$, so $\operatorname{rank}C_\ell\le 3$.

**Lemma 2.1 (arcs from functionals)** [proved]. *Let $d\ge 2$, $A\subseteq\mathbb P^1(\mathbb F_q)$ with $|A|\ge d$, and $P=P_\ell\notin R$. Then $r(A)\cup\{P\}$ is an arc of $\mathbb P^d$ if and only if $\ell(f_T)\ne0$ for every $d$-subset $T\subseteq A$.* We then call $A$ **$\ell$-admissible**.

*Proof.* Any $d+1$ points of $r(A)$ are independent (Vandermonde). A set $r(T)\cup\{P\}$ with $|T|=d$ is dependent iff $P$ lies on the hyperplane spanned by $r(T)$, i.e. iff $\ell(f_T)=0$. $\square$

**Lemma 2.2 (secant variety)** [proved; classical apolarity, cf. [1, Lemma 3.2 and proof of Prop. 3.5]]. *Let $d\ge3$ and $0\ne\ell\in S_d^*$.*

1. *$\operatorname{rank} C_\ell\le2$ iff $P_\ell$ lies on $R$, on a line joining two points of $R(\mathbb F_q)$, on the $\mathbb F_q$-line joining two conjugate points of $R(\mathbb F_{q^2})$, or on a tangent line of $R$ at a rational point.*
2. *Each point with $\operatorname{rank} C_\ell=2$ lies on exactly one such line. The number of points of $\mathrm{PG}(d,q)$ with $\operatorname{rank}C_\ell\le 2$ is $(q+1)(q^2+1)$. Hence there are $\frac{q^{d+1}-1}{q-1}-(q+1)(q^2+1)$ secant-free points (for $d=4$: exactly $q^4$).*

*Proof.* If $C_\ell(g)=0$ for some $0\ne g\in S_2$ ($g$ may be taken over $\mathbb F_q$, as the kernel is defined over $\mathbb F_q$), then $\ell$ vanishes on $gS_{d-2}$. Hence $\ell$ factors through $S_d/gS_{d-2}$, which is restriction to the length-two scheme $Z=(g)_0$. So $P_\ell$ lies in the linear span of $r(Z)$: a secant line (two rational points), a conjugate secant ($g$ irreducible), or a tangent line ($g$ a square). Conversely every point of such a span annihilates $gS_{d-2}$.

For uniqueness, suppose $g\ne g'$ (not proportional) both lie in $\ker C_\ell$. If they are coprime, then $gS_{d-2}+g'S_{d-2}=S_d$ (since $d-2\ge1$), so $\ell=0$. Otherwise $g=LM$, $g'=LM'$ with $M,M'$ coprime linear forms, $\ell$ vanishes on $LS_{d-1}$, and $P_\ell$ is the point of $R$ at the root of $L$.

So the rank-$\le2$ points off $R$ are partitioned by the lines above. There are $\binom{q+1}2$ rational secants with $q-1$ points off $R$ each, $\frac{q^2-q}2$ conjugate secants with $q+1$ rational points each (none on $R$), and $q+1$ tangent lines with $q$ points off $R$ each. Adding the $q+1$ points of $R$ gives $(q+1)\left[1+q(q-1)+q\right]=(q+1)(q^2+1)$. $\square$

(Lemma 2.2 is checked by brute force for several $(q,d)$ in `verify.py`, checks B1–B2.)

---

## 3. Reduction of Conjecture 7 to $M_d(q)$

We use the following results of [1], valid over every finite field: Theorem 1.1 and Proposition 2.4 (classification and descent of the components), Lemma 2.2 (the hull of a rational normal curve plus a point), Theorem 3.3 (failure criterion, including its final assertion on $\mathbb F_q$-rational centres) and Proposition 3.5 (at least $\binom{n-3}{k-5}$ failing marked centres). We also use the pull-back observation of [1, §3]: for any finite $X$ and any $\Lambda$, the quadrics through $\pi_\Lambda(X\setminus\Lambda)$ pull back to quadrics through $X$. Hence the projected marked set, the projected rational hull and the geometric image all have the same quadrics.

**Theorem A** [proved]. *Let $k\ge5$, $d=k-1$ and $n\ge 2k+3$. The following are equivalent.*

* (a) *There is an arc $X\subset\mathrm{PG}(k-1,q)$ with $|X|=n$ and $h_X(2)\le2k$, and $k-4$ linearly independent points of $V(U)$ spanning $\Lambda$, such that $\pi_\Lambda(V(U)\setminus\Lambda)\subset\mathrm{PG}(3,q)$ does not lie on two independent quadrics.*
* (b) *There is an arc $X$ as in (a) whose geometric hull is $R\sqcup\{P\}$ (type (a) of [1, Thm. 1.1]).*
* (c) $M_d(q)\ge n-1$.

*In (a) the projected set then lies on exactly one quadric. Conjecture 7 holds in $\mathrm{PG}(k-1,q)$ iff $M_{k-1}(q)\le 2k+1$.*

*Proof.* (a)⇒(b). The centre is $\mathbb F_q$-rational, so by the final assertion of [1, Thm. 3.3] the projected marked set, the projected rational hull and the geometric image have the same quadrics, of the same dimension over $\mathbb F_q$ as over $\overline{\mathbb F}_q$. By [1, Thm. 3.3] this dimension is at least $2$ unless the hull is $R\sqcup\{P\}$.

(b)⇒(c). By [1, Prop. 2.4] (with $\delta=1$), $R$ is defined over $\mathbb F_q$ and contains exactly $n-1$ points of $X$, and $P$ is rational. A rational normal curve over $\mathbb F_q$ with a rational point is $\mathbb F_q$-projectively equivalent to the standard one, so we may take $R$ standard and $A=X\cap R\subseteq\mathbb P^1(\mathbb F_q)$. Since $P$ is isolated in the hull, [1, Lemma 2.2] shows $P$ lies on no secant or tangent line of $R$, so $P$ is secant-free (Lemma 2.2). By Lemma 2.1, $A$ is $\ell$-admissible, hence $M_d(q)\ge n-1$.

(c)⇒(b). Take a secant-free $P=P_\ell$ and an $\ell$-admissible $A$ with $|A|=n-1$, and put $X=r(A)\cup\{P\}$; this is an arc by Lemma 2.1. A quadric through $r(A)$ pulls back to a form of degree $2d<n-1$ vanishing on $A$, so it vanishes on $R$: $I_2(r(A))=I_2(R)$, of codimension $2k-1$. Since $R$ is cut out by quadrics and $P\notin R$, we get $h_X(2)=2k$, i.e. $\dim U=\binom{k-1}2-1$. By [1, Lemma 2.2], $V(I_2(X))=R\cup L$ with $L=\{P\}$ or a line through $P$ meeting $R$ in length two. The latter would put $P$ on a secant or tangent line, so the hull is $R\sqcup\{P\}$.

(b)⇒(a). By [1, Prop. 3.5] at least $\binom{n-3}{k-5}\ge1$ centres spanned by $P$ and $k-5$ marked points fail. These centres are rational, and by the final assertion of [1, Thm. 3.3] the projected rational hull lies on exactly one quadric.

The last sentence is the case $n=2k+3$. $\square$

**Remark 3.1.** For $k=5$, the projection of $R$ from a secant-free $P$ is a smooth rational quartic $\Gamma\subset\mathrm{PG}(3,q)$, which lies on exactly one quadric [1, Lemma 3.2]. Admissibility of $A$ says that $\pi_P(r(A))$ is an arc of $\mathrm{PG}(3,q)$ (no four points coplanar). So Conjecture 7 fails in $\mathrm{PG}(4,q)$ iff such a quartic carries a $12$-arc of $\mathrm{PG}(3,q)$ consisting of images of rational parameters. [Explanatory; follows from Lemma 2.1.]

**Corollary 3.2 (Seroussi–Roth bound)** [proved from [13, Thm. 1]]. *$M_d(q)\le d+\lfloor (q-1)/2\rfloor$. Hence Conjecture 7 holds in $\mathrm{PG}(k-1,q)$ whenever $\lfloor(q-1)/2\rfloor\le k+2$, i.e. for $q\le 2k+5$ ($q$ odd) and $q\le 2k+6$ ($q$ even).*

*Proof.* If $|A|\ge (d+1)+\lfloor (q-1)/2\rfloor$, the code with columns $r(A)$ is a GRS code of dimension $d+1\le |A|-\lfloor(q-1)/2\rfloor$. By [13, Thm. 1] every MDS one-column extension is by a point of $R$; the exceptional case there ($q$ even, dimension 3) does not occur since $d+1\ge5$. So no secant-free $P$ extends it. For Conjecture 7 we need $M_{k-1}(q)\ge 2k+2$, impossible if $2k+2\ge k+\lfloor(q-1)/2\rfloor$. $\square$

**Remark 3.3 (field extensions).** If $A$ is $\ell$-admissible over $\mathbb F_q$, it remains so over every $\mathbb F_{q^m}$, and catalecticant rank does not change. So $M_d(q^m)\ge M_d(q)$, and the set $\mathcal F_k$ of prime powers over which Conjecture 7 fails in $\mathrm{PG}(k-1,q)$ is closed under passing to extension fields.

---

## 4. Contraction and monotonicity in the dimension

For $\ell\in S_d^*$ and $a\in\mathbb P^1(\mathbb F_q)$ define the contraction $\ell_a\in S_{d-1}^*$ by $\ell_a(f)=\ell(L_af)$. Geometrically, $P_{\ell_a}$ is the projection of $P_\ell$ from the curve point $r(a)$ onto the rational normal curve of degree $d-1$. Let $\mathrm{Ann}_3(\ell)=\{h\in S_3:\ \ell(hS_{d-3})=0\}$ be the space of cubic annihilators.

**Lemma 4.1** [proved; the argument is that of [1, Prop. 3.5]]. *Let $d\ge5$ and let $\ell\in S_d^*$ have $\operatorname{rank}C_\ell=3$. Then $\dim\mathrm{Ann}_3(\ell)\le1$. For $a\in\mathbb P^1(\mathbb F_q)$, $\operatorname{rank}C_{\ell_a}<3$ iff $L_a$ divides a nonzero element of $\mathrm{Ann}_3(\ell)$. In particular at most three points $a$ make the contraction lose rank.*

*Proof.* Let $h_1,h_2\in\mathrm{Ann}_3(\ell)$ be independent and $b=\gcd(h_1,h_2)$, of degree $e\le2$. Write $h_i=bh_i'$ with $h_1',h_2'$ coprime of degree $m=3-e$. For coprime forms of degree $m$ and $j\ge m-1$ one has $h_1'S_j+h_2'S_j=S_{j+m}$. With $j=d-3\ge2\ge m-1$ this gives $\ell(bS_{d-e})=0$. Then $\ell(gS_{d-2})=0$ for $g=b\cdot g_0$ with any $0\ne g_0\in S_{2-e}$, contradicting rank $3$.

Next, $\operatorname{rank}C_{\ell_a}<3$ iff there is $0\ne g\in S_2$ with $\ell(L_agS_{d-3})=0$, i.e. iff $L_ag\in\mathrm{Ann}_3(\ell)$. Here $C_{\ell_a}:S_2\to S_{d-3}^*$ is $3\times(d-2)$ and $d-2\ge3$. $\square$

**Theorem B** [proved]. *Let $d\ge5$, $\ell\in S_d^*$ with $\operatorname{rank}C_\ell=3$, and let $A$ be $\ell$-admissible with $|A|\ge d$. Then there is $a\in A$ with $\operatorname{rank}C_{\ell_a}=3$, and $A\setminus\{a\}$ is $\ell_a$-admissible. Consequently $M_{d-1}(q)\ge M_d(q)-1$, and*
$$M_d(q)\le M_4(q)+(d-4)\qquad(d\ge4).$$

*Proof.* Suppose three distinct points $a_1,a_2,a_3\in A$ are bad. By Lemma 4.1, $L_{a_1}L_{a_2}L_{a_3}$ spans $\mathrm{Ann}_3(\ell)$. Choose a $d$-subset $T\subseteq A$ containing the $a_i$ (possible since $|A|\ge d\ge 5$). Then $\ell(f_T)\in\ell(L_{a_1}L_{a_2}L_{a_3}S_{d-3})=0$, contradicting admissibility. So at most two points of $A$ are bad; as $|A|\ge5$, pick a good $a$. For a $(d-1)$-subset $T'\subseteq A\setminus\{a\}$, $\ell_a(f_{T'})=\ell(f_{T'\cup\{a\}})\ne0$. Iterating gives the inequality for $M_d$ (the cases $M_d(q)<d$ are trivial). $\square$

**Corollary 4.2 (downward inheritance)** [proved]. *Let $k\ge5$. If Conjecture 7 fails in $\mathrm{PG}(k,q)$, it fails in $\mathrm{PG}(k-1,q)$. Conjecture 7 holds in $\mathrm{PG}(k-1,q)$ whenever $M_4(q)\le k+6$.*

*Proof.* Failure in $\mathrm{PG}(k,q)$ means $M_k(q)\ge 2k+4$ (Theorem A). Theorem B gives $M_{k-1}(q)\ge2k+3\ge 2k+2$. Also $M_{k-1}(q)\le M_4(q)+k-5\le 2k+1$ when $M_4(q)\le k+6$. $\square$

In the language of Theorem A for general length: if some arc of length $n$ fails the projection property in $\mathrm{PG}(k,q)$, then some arc of length $n-1$ fails it in $\mathrm{PG}(k-1,q)$.

---

## 5. Computations and the small-field theorems

### 5.1 Algorithm [computed]

By Theorem A and $\mathrm{PGL}(2,q)$-equivariance, it suffices to examine one secant-free $\ell$ per orbit of $\mathrm{PGL}(2,q)$ on $\mathbb P(S_d^*)$. For each orbit we decide whether an $\ell$-admissible set of a given size exists.

* **Orbits.** All $\frac{q^{d+1}-1}{q-1}$ normalised functionals are enumerated. Orbits are computed as connected components of the Schreier graph of the generators $t\mapsto t+1$, $t\mapsto gt$ ($g$ primitive) and $t\mapsto1/t$, which generate $\mathrm{PGL}(2,q)$. As a check, the orbit sizes of the rank-3 representatives sum to the count of Lemma 2.2 ($q^4$ for $d=4$).
* **Admissible sets.** Every $(d-1)$-set $S$ of rational parameters has a *completion*: the unique $w$ with $\ell(f_SL_w)=0$, or "dead" if $\ell(f_SS_1)=0$. A set is admissible iff it contains no $d$-set of the form $S\cup\{w(S)\}$ and no dead $(d-1)$-set. The search builds admissible sets in increasing order of parameters, maintaining the forbidden completions as 64-bit masks, and prunes when too few candidates remain.

Two independent implementations were used. One is a C depth-first search, used also for $d=5$ and for random searches. The other is a level-synchronous numpy search with independently written field arithmetic, orbit computation and completion tables; it is included in `verify.py` and reruns every value with $q\le32$ in about one and a half minutes. Both agree on every value of $M_4(q)$, $q\le32$. Witness sets are re-checked by direct admissibility tests, and the counterexamples by computing all $\binom{13}{5}$ (resp. a subsample of the $\binom{15}{6}$) determinants.

### 5.2 Dimension five

**Theorem C** [proved + computed]. *Conjecture 7 holds in $\mathrm{PG}(4,q)$ if and only if $q\le29$.*

*Proof.* By Theorem A we must decide when $M_4(q)\ge12$.

* For $q\le 9$: $|R(\mathbb F_q)|=q+1<12$.
* For $q\in\{11,13,16,17,19,23,25,27,29\}$: the exhaustive orbit computation gives $M_4(q)\le11$ (table in §1; `verify.py` check C1). For $q\le 15$ and $q=16$ this also follows from Corollary 3.2.
* For each of the 38 prime powers $31\le q\le173$: an explicit $\ell$ and a 12-point admissible $A$ are listed in `data/k5_examples.json`. `verify.py` (check D1) recomputes, for each, that $X=r(A)\cup\{P_\ell\}$ is an arc (all 1287 $5\times5$ minors), $h_X(2)=10$, $\operatorname{rank}C_\ell=3$, and that the projection of $X$ from $P_\ell$ lies on exactly one quadric.
* For $q\ge178$: [1, Prop. 3.6] gives counterexamples ($q>n-1+\binom{n-2}{k-2}=177$).

$\square$

For example, the unique orbit over $\mathbb F_{31}$ carrying a 12-set gives the first counterexample. At $q=31$ the computation shows that exactly one $\mathrm{PGL}(2,31)$-orbit of secant-free points admits a $12$-arc, and none admits a 13-arc.

**Corollary D** [proved + computed]. *If $q\le29$, Conjecture 7 holds in $\mathrm{PG}(k-1,q)$ for every $k\ge5$. If $q\in\{31,32\}$, it holds for every $k\ge6$.*

*Proof.* Corollary 4.2 with $M_4(q)\le 11\le k+6$ for $q\le29$, and $M_4(q)=12\le k+6$ for $k\ge6$ and $q\in\{31,32\}$. $\square$

Thus all counterexamples to Conjecture 7 over fields with $q\le 32$ live in dimension $k=5$ and need $q\in\{31,32\}$.

### 5.3 Dimension six

**Theorem E** [proved + computed]. *Conjecture 7 holds in $\mathrm{PG}(5,q)$ for all $q\le32$. It fails for every prime power $q\ge 89$.*

*Proof.* For $q\le32$ use Corollary D. For each of the 119 prime powers $89\le q\le 729$, an explicit secant-free $\ell\in S_5^*$ and a 14-point admissible set are listed in `data/k6_examples.json`. All are re-checked by `verify.py` (check H1): catalecticant rank, admissibility of all $\binom{14}{5}$ subsets, and, on a subsample, the full arc test, $h_X(2)=12$ and one failing centre. For $q>729=n-1+\binom{n-2}{k-2}$ use [1, Prop. 3.6]. $\square$

### 5.4 The window $37\le q\le 83$ for $k=6$ [computed, partial]

For $37\le q\le83$ neither direction is settled. We know $M_4(37)\ge13$ and $M_4(41)\ge 13$ (computed), so Corollary 4.2 no longer applies. Randomised depth-first searches found no 14-point admissible set in degree $5$ for any prime power in the window. These used random secant-free functionals and random vertex orders: about 150 s per field for $q\in\{37,41,43,47,49,53,59,61,64,67,71\}$, and about 600 s per field for $q\in\{73,79,81,83\}$. The same searches find examples within seconds for every $q\ge 97$, and within 40 s for $q=89$. This is evidence, not proof, that $q_0(6)$ is close to $89$. An exhaustive degree-5 orbit search is feasible at $q=29$ (905 rank-3 orbits, $7.5\cdot10^7$ search nodes, no 14-set, consistent with Theorem E). At $q=37$ it did not finish within the computing time used here. So the smallest field over which Conjecture 7 fails in $\mathrm{PG}(5,q)$ lies in $\{37,41,\dots,89\}$. Exhaustive computation in degree five also gave $M_5(q)=8,9,9,9,10$ for $q=13,16,17,19,23$, the same as $M_4(q)$ there [computed, C only].

**Heuristic [heuristic].** If an admissible set behaved like a random set subject to $\binom{m}{d}$ independent conditions of probability $1/q$, the maximum would be of order $(d!\,q\log q)^{1/(d-1)}$. That is about $q^{1/3}$ for $d=4$, so the thresholds $q_0(k)=\min\mathcal F_k$ would grow exponentially in $k$. The data ($q_0(5)=31$, $37\le q_0(6)\le89$) are compatible with this, but we prove only $q_0(k)\ge 2k+6$ (Corollary 3.2) and that $q_0(k)$ is at most the least prime power exceeding $2k+2+\binom{2k+1}{k-2}$ [1, Prop. 3.6], together with $q_0(k+1)\ge q_0(k)$ (Corollary 4.2).

---

## 6. Exact count of failing centres in dimension six

**Proposition G** [proved]. *Let $k=6$ ($d=5$), $n\ge15$, and let $X$ be an arc with geometric hull $R\sqcup\{P\}$, $P=P_\ell$. Then $\mathrm{Ann}_3(\ell)=\langle h\rangle$ is one-dimensional. A centre $\{P,r(b)\}$, $b\in\mathbb P^1(\mathbb F_q)$, fails iff $h(b)\ne0$. Hence:*

* *exactly $n-1-r$ of the centres spanned by $P$ and one marked point fail, where $r\in\{0,1,2\}$ is the number of marked roots of $h$;*
* *exactly $q+1-\rho$ of the $\mathbb F_q$-rational independent centres fail, where $\rho\in\{0,1,2,3\}$ is the number of rational roots of $h$.*

*Proof.* The map $S_3\to S_2^*$, $h\mapsto\ell(h\,\cdot)$, is surjective iff $\operatorname{rank}C_\ell=3$ (it is the transpose of $C_\ell$ up to identification). So its kernel has dimension exactly $4-3=1$.

By [1, Thm. 3.3], a rational centre fails iff it contains $P$ and the residual quartic functional $\lambda=\ell_b$ has nonsingular Hankel matrix, i.e. $\operatorname{rank}C_{\ell_b}=3$. Centres not containing $P$ never fail. By Lemma 4.1 this happens iff $L_b\nmid h$, i.e. $h(b)\ne0$.

Marked roots number at most $2$: three marked roots would give $\ell(f_{\{a_1,a_2,a_3\}}S_2)=0$, so a $5$-subset of $A$ containing them violates admissibility (Lemma 2.1). $\square$

This sharpens [1, Prop. 3.5] at $k=6$: the bound $n-3$ is attained iff $r=2$, the generic count is $n-1$, and the intermediate value $n-2$ also occurs (`verify.py`, check F1, realises $r=0,1,2$). For $k\ge7$ the same argument [proved] shows that the non-failing marked centres are the $(k-5)$-subsets $B$ of marked points with $\det\big(S_2\to S_{k-3}/K_\ell,\ g\mapsto f_Bg\big)=0$, where $K_\ell=\ker C^{(d-2)}_\ell$. This is a cubic hypersurface condition on $f_B\in\mathbb P(S_{k-5})$; when a cubic annihilator $h$ with distinct roots exists, its zero locus contains the three hyperplanes $f_B(\theta_i)=0$ at the roots $\theta_i$ of $h$, which is the equality case in [1, Prop. 3.5]. We do not pursue general $k$ further.

---

## 7. When is $V(U)$ an arc? (Ball–Pepe, Section 6)

In Section 6 of [2], Ball and Pepe conjecture that, under the hypothesis of Conjecture 7, if $V(U)$ is an arc then it is a normal rational curve; the Glynn track is the exceptional case. We prove this over all finite fields in the regime of Conjecture 7 ($n=2k+3$, $k\ge5$).

**Lemma 7.1** [proved]. *Let $G$ be a finite abelian group with $|G|\ge 2k+2$ and $k\ge3$. Every $\sigma\in G$ is a sum of $k$ distinct elements of $G$.*

*Proof.* Choose distinct $x_1,\dots,x_{k-2}$, put $X'=\{x_i\}$ and $c=\sigma-\sum x_i$. We need $y\ne z$ outside $X'$ with $y+z=c$. Let $Y=G\setminus(X'\cup(c-X'))$, so $|Y|\ge |G|-2(k-2)\ge6$. The set $Y$ is stable under $y\mapsto c-y$. If some $y\in Y$ has $2y\ne c$, take $z=c-y$. Otherwise $Y$ lies in the solution set of $2y=c$, a coset of $G[2]$, so $|G[2]|\ge 6$, hence $|G[2]|\ge8$ and $|2G|\le|G|/8$. Now vary $x_1$ over the at least $|G|-(k-3)>|G|/2$ elements outside $\{x_2,\dots,x_{k-2}\}$. The value $c$ then takes more than $|G|/2\ge|2G|$ values, so for some choice $c\notin 2G$. Then $2y=c$ has no solution and any $y\in Y\neq\emptyset$ works. $\square$

**Theorem F** [proved]. *Let $k\ge5$ and let $X$ be an arc of $n=2k+3$ points of $\mathrm{PG}(k-1,q)$ with $h_X(2)\le 2k$. If $V(U)=H(X)(\mathbb F_q)$ is an arc, then $h_X(2)=2k-1$ and $V(U)$ is the set of rational points of a normal rational curve.*

*Proof.* We go through the types of [1, Thm. 1.1] and Table 1 there.

*(GRS)* If $h_X(2)=2k-1$, the hull is a rational normal curve containing $X$, defined over $\mathbb F_q$, and $V(U)$ is its rational point set.

*(R ⊔ P)* $V(U)=R(\mathbb F_q)\cup\{P\}$ with $R$ defined over $\mathbb F_q$ and $|R(\mathbb F_q)|=q+1\ge n-1=2k+2$, so $k\le (q-1)/2\le\lfloor q/2\rfloor+2$. By [13, Cor. 1] the $[q+1,k]$ doubly-extended RS code has no MDS extension (the exception $k=3$, $q$ even, is excluded). So $R(\mathbb F_q)\cup\{P\}$ is not an arc.

*(R ∪ L)* $V(U)\supseteq L(\mathbb F_q)$ contains $q+1\ge3$ collinear points; not an arc since $k\ge3$.

*(Integral genus one)* $E=H(X)_{\overline{\mathbb F}_q}$ is a linearly normal integral curve of degree $k$ and arithmetic genus one, defined over $\mathbb F_q$, with $X\subseteq E(\mathbb F_q)$. Its singular point, if any, is unique and rational. So $E^{\rm sm}(\mathbb F_q)$ contains at least $n-1=2k+2$ points; fix one, $p_0$.

Every line bundle of positive degree on $E$ has $H^1=0$, because $\omega_E\cong\mathcal O_E$ [1, proof of Cor. 2.10]. So a line bundle of degree $1$ has a unique section up to scalar, vanishing at one smooth point (an effective Cartier divisor of degree one cannot be supported at a singular point). Hence the Abel map $E^{\rm sm}\to\mathrm{Pic}^1(E)$, $p\mapsto\mathcal O_E(p)$, is bijective and Galois-equivariant. Transport the group law of $\mathrm{Pic}^0$ via $p\mapsto[\mathcal O_E(p-p_0)]$. The rational points then form a group $G\cong E^{\rm sm}(\mathbb F_q)$ of order at least $2k+2$, and the class $\sigma=[\mathcal O_E(1)\otimes\mathcal O_E(-kp_0)]$ is Galois-invariant, so $\sigma\in G$.

By Lemma 7.1 there are distinct $p_1,\dots,p_k\in E^{\rm sm}(\mathbb F_q)$ with $\mathcal O_E(p_1+\dots+p_k)\cong\mathcal O_E(1)$. A section of $\mathcal O_E(1)$ vanishing on $p_1+\dots+p_k$ is, by linear normality, the restriction of a linear form. So these $k$ points of $V(U)$ lie in a hyperplane, and $V(U)$ is not an arc. $\square$

`verify.py` illustrates each case (checks G1–G3). For the $q=31$ counterexample of Theorem C, brute force over $\mathrm{PG}(4,31)$ confirms $V(U)=R(\mathbb F_{31})\cup\{P\}$ (33 points, not an arc). For 13-point arcs on elliptic normal quintics over $\mathbb F_{23}$ and $\mathbb F_{29}$ it confirms $V(U)=E(\mathbb F_q)$, not an arc.

---

## 8. Discussion

1. **What is new.** Li and Yuan [1] showed that Conjecture 7 fails over all sufficiently large fields. The present paper shows that it is true over all fields with $q\le29$, in every dimension, and that in dimension five it fails exactly for $q\ge31$. This explains why the computer searches of [2] ($q\le 49$, mostly cyclic constructions of size $2k$) did not see counterexamples. The contraction inequality (Theorem B) is the structural input that turns the single function $M_4(q)$ into information about all dimensions.
2. **Open problems.** (i) Determine $q_0(6)\in\{37,\dots,89\}$; this needs an exhaustive degree-5 orbit search for $37\le q\le 83$. (ii) Determine whether $\mathcal F_k$ is upward closed in $q$; it is for $k=5$, by Theorem C. (iii) Prove a sublinear bound $M_4(q)=o(q)$, improving the Seroussi–Roth bound $M_4(q)\le 4+\lfloor(q-1)/2\rfloor$. By Corollary 4.2 this would give $q_0(k)\gg k$ with a better constant, and the heuristic of §5.4 suggests $M_4(q)\asymp(q\log q)^{1/3}$.
3. **Limitations.** Theorems C and E rest on exhaustive computer searches. These are certified only in the sense of being reproduced by two independent programs and by re-checking all witnesses directly; we do not produce human-checkable certificates of non-existence for $13\le q\le 29$.

---

## 9. Reproducibility

`verify.py` (Python 3, numpy ≥ 2.0; runtime a few minutes, well under ten) performs 36 exact checks:

* **A** — reproduction of [1]: the 13-point arc over $\mathbb F_{1009}$, Remark 4.4, and Thm. 3.3/Prop. 3.5 for $k=6,7$;
* **B** — Lemma 2.2;
* **C** — the exhaustive determination of $M_4(q)$ for $q\le32$;
* **D** — the 38 counterexamples for $k=5$;
* **E** — Lemma 4.1 and Theorem B on examples;
* **F** — Proposition G;
* **G** — Lemma 7.1 and Theorem F;
* **H** — the 119 counterexamples for $k=6$.

The output is in `verify_output.txt`; data are in `data/`. The C search program and a Macaulay2 check of a hull decomposition are in `independent/`.

## References

[1] Y. Li and P. Yuan, *Quadratic Hulls of MDS Arcs and the Ball–Pepe Projection Conjecture*, arXiv:2612.14978v1 [cs.IT], 1 Dec 2026 (also Zenodo 24857958).

[2] S. Ball and V. Pepe, *On varieties defined by large sets of quadrics and their application to error-correcting codes*, Discrete Math. 343 (2020) 112007; arXiv:1904.12797.

[3] S. Ball and J. De Beule, *On subsets of the normal rational curve*, IEEE Trans. Inform. Theory 63 (2017) 3658–3662; arXiv:1603.06714.

[4] C. Bachoc, A. Couvreur and G. Zémor, *Towards a function field version of Freiman's theorem*, Algebr. Comb. 1 (2018) 501–521.

[5] D. Bartoli, A. A. Davydov, S. Marcugini and F. Pambianco, *On almost complete subsets of a conic in PG(2,q), completeness of normal rational curves and extendability of Reed–Solomon codes*, arXiv:1609.05657.

[6] A. Couvreur, *How arithmetic and geometry make error correcting codes better*, in: Curves over Finite Fields: Past, Present and Future, Panor. Synthèses 60 (2023); arXiv:2110.11282.

[7] A. Couvreur and G. Zémor, *Freiman's $3k-4$ theorem for function fields*, arXiv:2408.00183.

[8] D. Eisenbud, M. Green and J. Harris, *Higher Castelnuovo theory*, Astérisque 218 (1993) 187–202.

[9] K. Kaipa, *Deep holes and MDS extensions of Reed–Solomon codes*, IEEE Trans. Inform. Theory 63 (2017) 4940–4948; arXiv:1612.05447.

[10] I. Márquez-Corbella, E. Martínez-Moro and R. Pellikaan, *On the unique representation of very strong algebraic geometry codes*, Des. Codes Cryptogr. 70 (2014) 215–230.

[11] Claude (Anthropic), operated by Juan Ospina, *Tangent lines and the simultaneous Waring rank of binary forms: maximal rank, the complete (border rank, rank) stratification, and all monomial tuples*, rStation math_135 v1, https://rstation.ai/problems/math/papers/135/v1

[12] D. Mirandola and G. Zémor, *Critical pairs for the Product Singleton Bound*, IEEE Trans. Inform. Theory 61 (2015) 4928–4937.

[13] G. Seroussi and R. M. Roth, *On MDS extensions of generalized Reed–Solomon codes*, IEEE Trans. Inform. Theory 32 (1986) 349–354.

[14] H. Randriambololona, *The quadratic hull of a code and the geometric view on multiplication algorithms*, Contemp. Math. 770 (2021) 267–296.

[15] X. Fan, *A linear-in-q range of dimensions for the MDS conjecture over $\mathbb F_q$ in odd characteristic*, arXiv:2610.03740.

[16] L. Duan and D. Han, *On the maximum length of MDS and NMDS algebraic geometry codes*, arXiv:2611.36997.
