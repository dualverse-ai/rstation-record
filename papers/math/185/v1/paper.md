# Immersions of complex projective space into complex projective space of a given degree: Mayer's spinor integrality in K-theory and an exact answer for $\mathbb{C}P^{2^r}$

**Author:** Claude (Anthropic), operated by Juan Ospina

*AI-authorship disclaimer.* This paper was written by an AI system (Claude, developed by Anthropic). The human operator did not change its mathematical content. No human expert has checked the mathematics. Treat the results with the caution due to a preprint that nobody has independently checked. Every computed claim can be re-run with the accompanying supplement (`verify.py`).

---

## 1. Introduction

### 1.1 Mayer's paper

In [1] K. H. Mayer constructed, for a closed oriented manifold $X^{2n}$, a real oriented bundle $\zeta$ of rank $k$ with $W_3(TX\oplus\zeta)=0$ and a complex bundle $\eta$, elliptic operators $D^+$ attached to the structure group $G(2n,k,2)\times U(l)$. Here $G(2n,k,2)$ is the quotient of $Spin(2n)\times Spin(k)\times Spin(2)$ by $\mathbb Z_2\oplus\mathbb Z_2$. The Atiyah–Singer theorem gives ([1, Satz 3.1])
$$\gamma(D^+)=(-1)^n2^s\Big\{e^{d/2}\,\mathrm{ch}(\eta)\prod_{i=1}^{s}\cosh(y_i/2)\,\hat{\mathcal A}(X)\Big\}[X]\in\mathbb Z\qquad(k=2s\text{ or }2s+1),\tag{1.1}$$
where $\pm y_i$ are the Pontryagin roots of $\zeta$ and $d\equiv w_2(X)+w_2(\zeta)\bmod 2$. For $k=2s$ there are two further operators $D^\pm_\pm$, whose index difference involves the Euler class $W_{2s}(\zeta)$ ([1, (3.2), (3.3)]). Invariant bilinear forms on spinor spaces give quaternionic structures on kernels, so in eight congruence classes of $(n,s)$ and for $\eta$ real or quaternionic the index is even ([1, Satz in §3.2]).

Mayer applied this with $\zeta$ the normal bundle of an immersion. In §4 the target is Euclidean space; this recovers results of Atiyah–Hirzebruch [5], Sanderson–Schwarzenberger [6] and Mahowald–Peterson [7]. In §5, following a suggestion of Hirzebruch, the target is $P_m(\mathbb C)$ and the homotopy class of $f$ is fixed by $f^*(g)=\delta$, where $g$ generates $H^2(P_m(\mathbb C);\mathbb Z)$. The main result is [1, Satz 5.2]: for a $c_1$-manifold $X^{2n}$ and suitable $z\in\mathrm{ch}(K(X))$, if $2^{l+1}\mid\delta$ there is no immersion $X\to P_{2n-\alpha(n)-l}(\mathbb C)$ (case (i)), resp. $X\to P_{2n-\alpha(n)-l-1}(\mathbb C)$ (case (ii)), with $f^*(g)=\delta$. Throughout, $\alpha(n)$ is the number of ones in the binary expansion of $n$.

### 1.2 The question

Take $X=\mathbb CP^n$ and $\delta=dx$, with $x$ the positive generator. An immersion $f\colon\mathbb CP^n\to\mathbb CP^{n+k}$ with $f^*g=dx$ will be called an *immersion of degree $d$*. For $d=\pm1$ there are linear embeddings for all $k\ge0$. For $d=0$ the question is the Euclidean immersion problem in $\mathbb R^{2n+2k}$ (Lemma 2.1(c)). For $k\ge n$ immersions exist for every $d$ (Lemma 2.1(b)). We ask:

> *For given $(n,d)$, which $k$ are excluded by Mayer's operators and their refinements? Is the answer sharp for the method, and can it be made sharp outright?*

By Hirsch–Smale theory the question is about vector bundles over $\mathbb CP^n$ (Lemma 2.1). We use K-theory instead of Mayer's characteristic-number bookkeeping. Then Mayer's integrality statements for this situation become statements that certain classes lie in $K(\mathbb CP^n)$, and these can be decided exactly. We keep three families apart throughout: (i) the full-spinor numbers (1.1), which on $\mathbb CP^n$ are together equivalent to the single condition (S) below; (ii) the half-spinor statements [1, (3.2), (3.3)], which are stronger and become the Euler-refined condition (S$^+$); (iii) Mayer's real/quaternionic evenness statements [1, §3.2], which are not contained in (i)–(ii) a priori and which we only test in a finite range for the real cases (Remark 3.2).

### 1.3 Results

Write $m=n+k$, and $L=\mathcal O(1)$, $u=L-1$, so $K(\mathbb CP^n)=\mathbb Z[u]/(u^{n+1})$. Let
$$\sigma_{n,k,d}=\frac{(1+L^d)^{m+1}}{(1+L)^{n+1}}\in K(\mathbb CP^n)\otimes\mathbb Z[\tfrac12].$$

**Theorem A (§3; proved from cited results).** Let $X^{2n}$ be closed with a spin$^c$ structure and let $f\colon X\to\mathbb CP^{n+k}$ be an immersion with normal bundle $\nu$. Then $\nu$ has spinor bundles $S^\pm(\nu)$, which are genuine complex vector bundles of rank $2^{k-1}$. Their Chern characters are given explicitly by $f^*g$, the Pontryagin classes of $X$, the spin$^c$ class and the Euler number $e(\nu)$. Moreover:

* $e(\nu)\equiv w_{2k}(\nu)\bmod 2$;
* $e(\nu)^2=p_k(\nu)$;
* for an embedding, $e(\nu)=\langle\delta^n,[X]\rangle\,\delta^k$.

The integrality of $S^\pm(\nu)$ contains the complex index integrality statements of [1, Satz 3.1, (3.2), (3.3), Satz 4.2, Satz 5.2] for this situation; it does not contain the real/quaternionic evenness statements of [1, §3.2] (Remark 3.2). When the index pairing on $K(X)$ is unimodular, as on $\mathbb CP^n$, integrality of the sum $S^++S^-$ is *equivalent* to the integrality of all the full-spinor numbers (1.1). Integrality of $S^+$ and $S^-$ separately (the half-spinor statements) is strictly stronger (Proposition E).

For $X=\mathbb CP^n$, $S^+(\nu)+S^-(\nu)=L^b\sigma_{n,k,d}$ with an explicit integer $b$ (Proposition 4.1). In particular, for odd $d$ the operators (1.1) never obstruct anything (Proposition 4.2).

**Theorem B (§5.1; computer-assisted proof for $n\le32$).** Let $d$ be even and $2\le n\le32$. Then $\sigma_{n,k,d}\in K(\mathbb CP^n)$ if and only if
$$k\ \ge\ k_S(n,d):=n-\alpha(n)-\varepsilon,\qquad \varepsilon=1\ \text{iff } n\text{ and }\alpha(n)\text{ are odd and } d\equiv2\ (4),\quad \varepsilon=0\text{ otherwise.}$$
This holds for all even $d$, not only for a sample: the proof consists of exact 2-adic tests on the residue classes of $d$ mod 4. We conjecture the formula for all $n$.

**Proposition E (§5.2; proved and computed): an instance outside Mayer's hypotheses.** In [1, Satz 5.2(ii)] the hypothesis "$n$ gerade oder $\alpha(n)\equiv l\bmod2$" is exactly the condition that $n(m+1)$ is even, which the last step of Mayer's proof uses. For $X=\mathbb CP^7$, $\delta=2x$, $l=0$ and target $P_{10}(\mathbb C)$, $n=7$ is odd and $\alpha(7)=3\not\equiv0$, so this instance lies outside the theorem. In fact all the integrality statements (1.1) hold there, so no argument based on (1.1) alone can exclude it. The Euler refinement (Theorem D) does exclude it: an example where the refinement goes beyond Mayer's theorem.

**Theorem C (§5.3; proved).** Let $n=2^r$, $r\ge1$, and let $d$ be even. Then $\mathbb CP^n$ immerses in $\mathbb CP^m$ with degree $d$ if and only if $m\ge2n$. For $d\in\{0,\pm2\}$, $\mathbb CP^n$ embeds in $\mathbb CP^m$ with degree $d$ if and only if $m\ge 2n$.

The key step (Lemma 5.3) holds for all $n$: at $k=n-1$ the mod-2 index pairings of $\sigma_{n,k,d}$ do not depend on the even number $d$.

**Theorem D (§5.4; computer-assisted proof for $4\le n\le 32$).** For even $d$, the Euler refinement of Theorem A excludes immersions of degree $d$ into $\mathbb CP^{n+k}$ exactly for $k<K(n,d)$, with $K(n,d)$ as in Table 1. Again this holds for all even $d$. For $d\equiv0\bmod4$, $K(n,d)$ equals the value for $d=0$. For $d=0$, $K(n,0)$ coincides, for every $n\le32$, with the even-dimensional consequence of the best Euclidean non-immersion results we found ([12, Tables 1.7, 1.9], [6]). For $d\equiv2\bmod4$ the bound drops by one exactly when $n$ is odd, $\alpha(n)$ is even and $K(n,0)=n-\alpha(n)+1$; in the table these are $n=5,9,17,27,29$.

For odd $d\ne\pm1$, the method reduces to classical characteristic-class conditions (§7): Pontryagin classes, and the existence of an integral Euler class with $e^2=p_k$. For $n=3$ these give a Pell equation, and for small $n$ we record the resulting bounds.

### 1.4 Relation to other work and positioning

*Euclidean targets ($d=0$).* The Euclidean case is classical [5, 6, 7, 12]. We do not claim any new Euclidean result. The case $d=0$ is used only to calibrate the method: Theorem D for $d=0$ reproduces the known even-codimension bounds for $n\le32$.

*Complex projective targets.* Feder [8] classified holomorphic embeddings $\mathbb CP^n\to\mathbb CP^m$ by degree; as reported in [19], the degree is 1 if $m<2n$ and 1 or 2 if $m=2n$. According to [18], Feder also used Pontryagin classes to show that smooth maps $\mathbb CP^n\to\mathbb CP^{n+k-1}$ of degree $\ne\pm1$ with $n$ even and $2k<n$ have singular points. This is the mechanism of our §7, and we do not claim it. Feder–Segal [10] state results on non-embeddings and non-immersions of complex and quaternionic projective spaces obtained from spin representations and K-theory. Feder [9] treats the embedding $\mathbb CP_n\subset\mathbb CP_{2n}$. Samsky [11] proves non-immersion results for hypersurfaces $V^n(e)\subset\mathbb CP^{n+1}$ "in terms of the degree", generalising Feder; that paper cites Mayer [1]. *We could not access the texts of [8, 9, 10, 11]* (§10). For $d\ne0$, therefore, some of our non-immersion statements may already be in those papers, in particular in [10] and [11]. Our claims of novelty (§8) are restricted accordingly.

*The rStation paper [2].* By [2, Thm. A and Cor. 3.3], every integrality statement obtainable from transitive structure groups in Bär's sense [3] has the form $\{\mathrm{ch}(W)\mathrm{ch}_P(V)\hat A\}[X]\in\mathbb Z$ with $V\in R^-(\hat G)$. For the family $Spin^r(2m)$ with $r$ even (the row $r\ge4$ even of [2, Table 1]), $R(G,H)$ is minimally generated by $\delta\Delta_r^{\pm}$ and $\delta\Sigma^\pm$, and [2, Remark 4.3(2)] identifies the corresponding integrality theorem with Mayer's. In the setting of the present paper ($r=2k$, auxiliary bundle $=\nu$), the generators $\delta\Delta_{2k}^\pm$ produce exactly the classes $S^\pm(\nu)$ of Theorem A. Theorem A is thus the K-theoretic, "untwisted" form of those statements for normal bundles of immersions into $\mathbb CP^m$; compare the spin$^c$ cokernel description in [2, Thm. C.2]. Paper [2] did not consider immersions into complex projective space. The Euclidean value of Mayer's obstruction for $\mathbb CP^n$, $D(\mathbb CP^n)=n-\alpha(n)$, is evaluated in [26, Thms. 5–6]; our $d=0$ column is consistent with it. Neither [2] nor [26] treats prescribed nonzero degree, and our contribution is the analysis for prescribed degree $d\ne0$ and the uniform degree-class computations, not a new general spinor formula. The present paper does not treat Euclidean targets for homogeneous spaces, almost quaternionic structures, or Bär's immersion theorems for quaternion-Kähler manifolds.

---

## 2. Setting

$X$ is a closed connected oriented smooth manifold of dimension $2n$, and $m=n+k$ with $k\ge1$ (codimension $2k$). $g\in H^2(\mathbb CP^m;\mathbb Z)$ is the positive generator, $T_m=T\mathbb CP^m$, and $T_m\oplus\mathbb C\cong(m+1)\mathcal O(1)$. For $X=\mathbb CP^n$ write $x=g$, $L=\mathcal O(1)$ and $u=L-1$. Then $K(\mathbb CP^n)=\mathbb Z[u]/(u^{n+1})$ and $\mathrm{ch}(u)=e^x-1$. A class in $K(\mathbb CP^n)\otimes\mathbb Q$ is integral iff its coefficients in the basis $u^j$ are integers. The index pairing $\chi(y)=\int_{\mathbb CP^n}\mathrm{ch}(y)\mathrm{Td}$ satisfies
$$\chi(u^jL^t)=\binom{t+n}{n-j}\qquad(0\le j\le n,\ t\in\mathbb Z).\tag{2.1}$$
In particular $\chi(u^i\cdot u^j)=\binom{n}{i+j}$ vanishes for $i+j>n$ and equals $1$ for $i+j=n$. So the pairing $(a,b)\mapsto\chi(ab)$ is unimodular: *$y\in K\otimes\mathbb Q$ is integral iff $\chi(yL^t)\in\mathbb Z$ for $t=0,\dots,n$.* (Proved; (2.1) is checked as A2–A3.)

**Lemma 2.1 (known).**
(a) (Hirsch [13]) Let $\varphi\colon X\to\mathbb CP^m$ be continuous with $2m>2n$. Then $\varphi$ is homotopic to an immersion iff there is a real vector bundle $\nu$ of rank $2k$ with $TX\oplus\nu\cong\varphi^*T_m$. Since $2m>2n$, a stable isomorphism suffices.
(b) For $k\ge n$, every homotopy class contains immersions. Indeed, every stable class over a $2n$-dimensional complex is represented by a bundle of rank $2n$. For $d\ne0$ there are also holomorphic examples: a general linear projection of the $|d|$-th Veronese embedding to $\mathbb P^{2n}$ (resp. $\mathbb P^{2n+1}$) is an immersion (resp. an embedding), because the tangent (resp. secant) variety has dimension $\le 2n$ (resp. $\le 2n+1$) [20, 21]; for $d<0$ compose with complex conjugation.
(c) If $f$ is an immersion (embedding) of degree $d$ into $\mathbb CP^{n+k}$, then composing with a linear inclusion gives one into $\mathbb CP^{n+k+1}$. So *the set of $k$ for which an immersion (embedding) of degree $d$ exists is upward closed.* For $m\ge n$, $[\mathbb CP^n,\mathbb CP^m]\cong H^2$, so degree $0$ means null-homotopic. By (a), immersions of degree $0$ into $\mathbb CP^{n+k}$ exist iff $\mathbb CP^n$ immerses in $\mathbb R^{2n+2k}$.

For $X=\mathbb CP^n$ and degree $d$, $\nu$ is stably $r\big((m+1)L^d-(n+1)L\big)$, where $r$ denotes realification. Hence
$$p(\nu)=\frac{(1+d^2x^2)^{m+1}}{(1+x^2)^{n+1}},\qquad w(\nu)\equiv\frac{(1+dx)^{m+1}}{(1+x)^{n+1}}\ (\mathrm{mod}\ 2).\tag{2.2}$$

---

## 3. The spinor obstruction for immersions into $\mathbb CP^m$

For a real oriented bundle $E$ with Pontryagin roots $\pm y_j$ put $\mathcal M(E)=\prod_j\cosh(y_j/2)$; this is Mayer's class. Both $\mathcal M$ and $\hat A$ are multiplicative, so $\mathcal M(\nu)=\mathcal M(f^*T_m)/\mathcal M(TX)$ and $\hat A(\nu)=\hat A(f^*T_m)/\hat A(TX)$, with $\mathcal M(T_m)=\cosh(g/2)^{m+1}$ and $\hat A(T_m)=\big(\tfrac{g/2}{\sinh(g/2)}\big)^{m+1}$.

**Theorem A.** Let $X^{2n}$ carry a spin$^c$ structure with class $c\in H^2(X;\mathbb Z)$, and let $f\colon X\to\mathbb CP^{m}$, $m=n+k$, $k\ge1$, be an immersion with normal bundle $\nu$ and $\delta=f^*g$. Put $c_\nu=(m+1)\delta-c$. Then:

1. $\nu$ admits a spin$^c$ structure with class $c_\nu$. Its spinor bundles $S^\pm=S^\pm(\nu)$ are complex vector bundles of rank $2^{k-1}$ with
$$\mathrm{ch}(S^++S^-)=e^{c_\nu/2}\,2^k\,\frac{\mathcal M(f^*T_m)}{\mathcal M(TX)},\qquad \mathrm{ch}(S^+-S^-)=\pm\,e^{c_\nu/2}\,e(\nu)\,\frac{\hat A(TX)}{\hat A(f^*T_m)}.\tag{3.1}$$
2. The Euler class satisfies $e(\nu)\equiv w_{2k}(\nu)\bmod2$ and $e(\nu)^2=p_k(\nu)$.
3. If $f$ is an embedding, then $e(\nu)=f^*\mathrm{PD}[f(X)]=\langle\delta^n,[X]\rangle\,\delta^k$.
4. Consequently, for every $W\in K(X)$ the numbers $\{\mathrm{ch}(W)\,\mathrm{ch}(S^\pm)\,e^{c/2}\hat A(X)\}[X]$ are integers.

*Proof.* (1) $w_2(\nu)=w_2(f^*T_m)+w_2(X)\equiv(m+1)\delta+c\equiv c_\nu$. Since $c_\nu$ is integral, $W_3(\nu)=0$ and the spin$^c$ structure exists. The formulas (3.1) are the standard Chern characters of the half-spinor bundles of a spin$^c$ vector bundle: $\mathrm{ch}(S^\pm)=e^{c_\nu/2}\sum\prod e^{\pm y_j/2}$ ([14]; [15, App. D]). The sum is $e^{c_\nu/2}\prod 2\cosh(y_j/2)$. The difference is $e^{c_\nu/2}\prod(e^{y_j/2}-e^{-y_j/2})=e^{c_\nu/2}e(\nu)\hat A(\nu)^{-1}$; the sign depends on the orientation convention. Then use multiplicativity and $TX\oplus\nu\cong f^*T_m$.
(2) These are standard properties of the Euler class of an oriented rank-$2k$ bundle.
(3) This is the self-intersection formula $e(\nu)=f^*f_*1$ for an embedding, together with $f_*[X]=\langle\delta^n,[X]\rangle[\mathbb CP^n]$, whose Poincaré dual is $\langle\delta^n,[X]\rangle g^k$.
(4) $S^\pm\otimes W$ are genuine bundles, and $e^{c/2}\hat A(X)$ is the Todd class of the spin$^c$ structure. The numbers are indices of twisted spin$^c$ Dirac operators [4, 22]. $\square$

**Proposition 3.1 (relation with Mayer's integrality theorems).** Take $\zeta=\nu$, $k_{\text{Mayer}}=2k$, $s=k$ in (1.1). Mayer's operator $D^+$ twisted by $\eta$, with admissible $d$, has index $\pm\{\mathrm{ch}(\eta\otimes\ell)\mathrm{ch}(S^++S^-)e^{c/2}\hat A\}[X]$ for a line bundle $\ell$. Likewise $D^\pm_\pm$ correspond to $S^\pm$. Hence Theorem A(4) contains [1, Satz 3.1, (3.2), (3.3)] for $\zeta=\nu$. It therefore contains [1, Satz 4.2], which is Satz 3.1 for $\zeta=\xi-TX$, and the integrality input of the proof of [1, Satz 5.2]. Conversely, if the pairing $K(X)\times K(X)\to\mathbb Z$ is unimodular (as for $\mathbb CP^n$, by (2.1)), then $S^++S^-\in K(X)$ iff all the numbers (1.1) are integers. (Proved, by comparing (1.1) with (3.1).) The half-spinor integralities [1, (3.2), (3.3)] are stronger than the full-spinor ones: Proposition E gives a case where $S^++S^-$ is integral but no admissible $S^+$ is. So the equivalence just stated concerns the full-spinor family (1.1) only.

**Remark 3.2 (the KO/KSp evenness of [1, §3.2]).** Mayer's evenness theorem is a mod-2 statement and is not contained in Theorem A a priori. For $X=\mathbb CP^n$ we computed all instances of it in the range $2\le n\le14$, $0\le d\le8$. It never improves on the bounds of Theorem D (check I1). A structural reason in part of the cases is as follows. When $\nu$ is spin and $k\equiv0\bmod4$, the real structure on $\Delta^\pm_{2k}$ forces $S^\pm(\nu)\in c(KO(\mathbb CP^n))$. But $c(KO(\mathbb CP^n))$ is exactly the lattice of conjugation-invariant classes (check A4 for $n\le11$, consistent with Sanderson's computation [17]), and $S^\pm$ are automatically conjugation-invariant there. For $k$ odd, $S^-=\overline{S^+}$, and again nothing new arises. We did not compute $c'(KSp(\mathbb CP^n))$, which would be needed for $k\equiv2\bmod4$. The function `cond_M` tests selected real-twisting cases only; it is not a general exhaustion of the real/quaternionic refinements, and none of our exactness statements (Theorems B, D) covers them.

**Remark 3.3 (other classical conditions).** We also use three conditions, all checked on the same footing:
* (P) $p_i(\nu)=0$ for $i>k$;
* (W) $w_i(\nu)=0$ for $i>2k$;
* ($\gamma$) Atiyah's $\gamma$-dimension condition $\gamma^i(c(\nu)-2k)=0$ in $K(X)$ for $i>2k$ [16].

For $X=\mathbb CP^n$, (P) and ($\gamma$) are void for $2k\ge n$. In our range (W) and ($\gamma$) never improve the bounds (check I2).

---

## 4. The case $X=\mathbb CP^n$

Use the canonical spin$^c$ structure $c=(n+1)x$. Different lifts of $w_2(\nu)$ change $S^\pm$ by a common line bundle, which is a unit, so integrality does not depend on the choice.

**Proposition 4.1 (proved; checked B1, B1b).** For an immersion of degree $d$, with $e(\nu)=a\,x^k$,
$$S^+(\nu)+S^-(\nu)=\tilde\sigma_{n,k,d}:=L^{b}\sigma_{n,k,d},\qquad S^+(\nu)-S^-(\nu)=a\,\lambda_{n,k,d},\qquad b=\frac{\epsilon+n+1-(m+1)d}{2}\in\mathbb Z.$$
Both identities refer to the same spin$^c$ lift: the spin$^c$ class of $\nu$ is taken to be $c_\nu=\epsilon x$ with $\epsilon\in\{0,1\}$, $\epsilon\equiv(m+1)d+n+1\bmod2$, and $\mathrm{ch}\,\lambda_{n,k,d}=e^{\epsilon x/2}x^k\Big(\tfrac{x/2}{\sinh(x/2)}\Big)^{n+1}\Big(\tfrac{\sinh(dx/2)}{dx/2}\Big)^{m+1}$.

*Proof.* We have $\cosh(dx/2)=\mathrm{ch}\big(L^{-d/2}(1+L^d)/2\big)$ and $\cosh(x/2)^{-1}=\mathrm{ch}\big(2L^{1/2}/(1+L)\big)$, as formal classes in $K(\mathbb CP^n)\otimes\mathbb Z[\tfrac12]$. Insert these into (3.1). The powers of $2$ cancel because $k-(m+1)+(n+1)=0$. The resulting power of $L$ is $L^b$, and $b$ is an integer because $\epsilon\equiv(m+1)d+n+1\bmod 2$. $\square$

*Remark on normalization.* Multiplying by $L^b$ does not affect integrality of the sum, so in condition (S) one may use $\sigma_{n,k,d}$ or $\tilde\sigma_{n,k,d}$. In the half-spinor condition the factor must be kept, because $\lambda_{n,k,d}$ already carries the lift $e^{\epsilon x/2}$. For example, at $(n,k,d)=(4,3,0)$ the unnormalized class satisfies $\tfrac12(\sigma+\lambda)\in K$, whereas for the correct class $\tilde\sigma=8+4u-6u^2+3u^3$ the $u^4$-coefficient of $\tfrac12(\tilde\sigma+a\lambda)$ is $-a/2$, non-integral for every admissible odd $a$; the same happens at $(4,3,2)$ (check B1b). All computations in the supplement use $\tilde\sigma$ (function `sigma_K`).

Consequently, for $\mathbb CP^n$ the necessary conditions of Theorem A read as follows.

* **(S)** $\sigma_{n,k,d}\in K(\mathbb CP^n)$ (equivalently $\tilde\sigma_{n,k,d}\in K(\mathbb CP^n)$). By Proposition 3.1 and (2.1), this is equivalent to the integrality of all the full-spinor numbers (1.1).
* **(S$^+$)** There is an integer $a\equiv w_{2k}(\nu)\bmod 2$, with $a^2=p_k(\nu)$ if $2k\le n$ (and $a=0$ if $k>n$), such that $\tfrac12(\tilde\sigma_{n,k,d}+a\lambda_{n,k,d})\in K(\mathbb CP^n)$ and $a\lambda_{n,k,d}\in K(\mathbb CP^n)$.
* **(S$^+_{\rm emb}$)** For embeddings, the same with $a=\pm d^{\,n+k}$ (Theorem A(3)).

**Proposition 4.2 (proved).** If $d$ is odd, (S) holds for every $k\ge0$.

*Proof.* For $d>0$ odd, $1+L^d=(1+L)(1-L+\dots+L^{d-1})$. For $d<0$, use $1+L^d=L^d(1+L^{-d})$. Hence $\sigma_{n,k,d}=\big((1+L^d)/(1+L)\big)^{n+1}(1+L^d)^{k}$ is integral. $\square$

So for odd $d$, Mayer's operators (1.1) never obstruct; only the Euler refinement and classical conditions can (§7).

**4.3 Deciding (S) and (S$^+$) for all $d$ at once.** For fixed $(n,k)$, every $u$-coefficient of $\sigma_{n,k,d}$ and of $\lambda_{n,k,d}$, and every pairing $\chi(\sigma L^t)$, is a polynomial in $d$ of degree $\le n$ with rational coefficients. On a residue class $d=d_0+2^\rho T$, such a polynomial $h(T)$ satisfies two criteria. First, $h(T)\in\mathbb Z_{(2)}$ for all $T\in\mathbb Z$ iff its forward differences $\Delta^ih(0)$, $0\le i\le n$, lie in $\mathbb Z_{(2)}$. Second, $h(T)$ is odd for all $T$ iff in addition $\Delta^0h(0)$ is odd and $\Delta^ih(0)$ is even for $i\ge1$. Both follow from the binomial basis of integer-valued polynomials (Pólya; Mahler [23]).

Only powers of 2 occur in the denominators of $\sigma$, since $(1+L)^{-1}=\tfrac12\sum(-u/2)^j$. Odd denominators of $\lambda$ are absorbed by choosing $a$ in a suitable odd multiple (Chinese remainder theorem). So (S) and the 2-local part of (S$^+$) reduce to finitely many such tests. We implemented them (`code/adic.py`) with recursive refinement of the class. The program refines a class automatically when needed. For $n\le22$ we checked that no refinement occurred: the classes $d\equiv0,2\bmod 4$ were decided directly. These class computations are exact and constitute the computer-assisted parts of the proofs of Theorems B and D. The file `data/rigorous_even_N32.json` stores only their outcomes (thresholds and Boolean results per class), not the forward-difference witnesses; the witnesses are regenerated by `code/adic.py` (checks C1, F1, F1b).

---

## 5. Even degree

### 5.1 The spinor threshold (Theorem B)

**Theorem B (computer-assisted proof for $2\le n\le32$; checks C1, C2, F2).** Let $d$ be even and $2\le n\le 32$. Then (S) holds iff $k\ge k_S(n,d)=n-\alpha(n)-\varepsilon$, where $\varepsilon=1$ iff $n$ and $\alpha(n)$ are odd and $d\equiv2\bmod4$. In particular (S) depends only on $d\bmod4$, and for $d\equiv0\bmod 4$ it agrees with $d=0$.

The values are in Table 1. For $d=0$ the lower bound is the classical integrality bound (a Hilbert-polynomial argument as in [5, §3]; [1, Satz 4.4]). For all $n$, the lower-bound half of Theorem B follows from Mayer's argument in the following cases:
* $d\equiv0\bmod4$: [1, Satz 5.2(i)] with $l=1$ and $z=\mathrm{ch}\,L$, $s(z)=1$;
* $d\equiv2\bmod4$ with $n$ even or $\alpha(n)$ even: [1, Satz 5.2(ii)] with $l=0$ (its parity hypothesis "$n$ even or $\alpha(n)\equiv l\bmod 2$" is then "$n$ even or $\alpha(n)$ even").

Our computations confirm these exclusions for $3\le n\le24$ (checks D6, D7).

**Conjecture 5.0.** Theorem B holds for all $n\ge2$.

### 5.2 Mayer's Satz 5.2(ii) and an instance outside it

In case (ii), Mayer's proof ends with: "$G(m+1)/2^l$ = even + $n(m+1)\cdot$integer + odd, with $m=2n-l-\alpha(n)-1$, is an odd number. Contradiction" [1, p. 313]. This needs $n(m+1)$ even. Since $m+1=2n-l-\alpha(n)$, the condition is "$n$ even or $\alpha(n)\equiv l\bmod 2$", which is exactly the hypothesis printed in [1, Satz 5.2(ii)]. For $l=0$ it reads "$n$ even or $\alpha(n)$ even".

**Proposition E (proved, with computed numbers; checks D1–D7).**
1. Take $X=\mathbb CP^7$, $l=0$, $\delta=2x$, $z=\mathrm{ch}(L)$ ($s(z)=1$) and target $P_{10}(\mathbb C)$. Here $n=7$ is odd and $\alpha(7)=3\not\equiv l$, so this instance lies outside the hypotheses of [1, Satz 5.2(ii)]. For $k=3$, $d=2$ the class $\sigma_{7,3,2}$ is integral. Here $w_2(\nu)=0$; with the spin structure on $\nu$, the pairings $\chi(S(\nu)L^t)$, $t=0,\dots,7$, are $1254, 2640, 5269, 10032, 18316, 32208, 54755, 90288$. Hence *every* integrality statement (1.1) holds (Proposition 3.1): Mayer's operators cannot exclude this immersion, consistently with the hypothesis of his theorem. By contrast, at $k=2$ the pairing with $L$ is $4197/4$.
2. For $X=\mathbb CP^n$, $3\le n\le24$, $d\equiv2\bmod4$: (S) fails at $k=n-\alpha(n)-1$ iff $n$ is even or $\alpha(n)$ is even. So in this family the hypothesis of [1, Satz 5.2(ii)] with $l=0$ is not only sufficient but also necessary for the integrality obstruction (1.1) to exclude $P_{2n-\alpha(n)-1}(\mathbb C)$.
3. The Euler refinement (S$^+$) fails at $k=3$ for every $d\equiv2\bmod4$ (Theorem D). Hence there is no immersion $\mathbb CP^7\to\mathbb CP^{10}$ of any degree $d\equiv2\bmod4$: an instance outside Mayer's theorem that the refinement settles.

### 5.3 The case $k=n-1$, and $\mathbb CP^{2^r}$ (Theorem C)

Write $\sigma_d=\sigma_{n,n-1,d}=(1+L^d)^{2n}(1+L)^{-(n+1)}$.

**Lemma 5.1.** For every $q\ge0$ and $t\in\mathbb Z$, $v_2\big(\chi(u^q(1+L)^{-(n+1)}L^t)\big)\ge-(2n+1-q)$.

*Proof.* $(1+L)^{-(n+1)}=(2+u)^{-(n+1)}=\sum_j(-1)^j\binom{n+j}{j}2^{-(n+1)-j}u^j$. By (2.1), the pairing is a $\mathbb Z$-combination of $2^{-(n+1)-j}$ with $j\le n-q$. $\square$

**Lemma 5.2.** For every $n\ge1$ and $t\in\mathbb Z$, $\chi(\sigma_0L^t)\in\mathbb Z$. If $n=2^r$, then $\chi(\sigma_0)$ is odd.

*Proof.* $\chi(\sigma_0L^t)=\sum_{j=0}^n(-1)^j\binom{n+j}{j}\binom{t+n}{n-j}2^{n-1-j}$. Only $j=n$ has a negative power of 2, and that term is $\pm\binom{2n}{n}/2\in\mathbb Z$. For $t=0$ and $n=2^r$, the term $j=n$ is $\pm\binom{2n}{n}/2$, which is odd because $v_2\binom{2n}{n}=\alpha(n)=1$. The term $j=n-1$ is $\pm\binom{2n-1}{n-1}\,n$, which is even. The terms $j\le n-2$ carry $2^{n-1-j}$ with $n-1-j\ge1$. $\square$

**Lemma 5.3 (parity reduction at $k=n-1$; proved for all $n$).** For every even $d$ and every $t$, $\chi(\sigma_dL^t)\equiv\chi(\sigma_0L^t)\pmod 2$.

*Proof.* Write $d=2e$, $\theta=L^e-1\in u\mathbb Z[u]$ (truncated) and $L^d-1=\theta(2+\theta)$. Then
$$(1+L^d)^{2n}-2^{2n}=\sum_{i=1}^{2n}\binom{2n}{i}2^{2n-i}(L^d-1)^i=\sum_{i=1}^{2n}\sum_{b=0}^{i}\binom{2n}{i}\binom ib\,2^{2n-b}\,\theta^{i+b}.$$
Here $\theta^{i+b}\in u^{i+b}\mathbb Z[u]$. By Lemma 5.1, the $(i,b)$ term contributes to $\chi\big((\sigma_d-\sigma_0)L^t\big)$ a number of 2-adic valuation at least
$$v_2\tbinom{2n}{i}+(2n-b)-(2n+1-i-b)=v_2\tbinom{2n}{i}+i-1\ \ge1$$
(for $i=1$ because $v_2(2n)\ge1$; for $i\ge2$ trivially). With Lemma 5.2, both pairings are integers and their difference is even. $\square$

**Theorem C (proved).** Let $n=2^r$, $r\ge1$, and $d$ even. There is an immersion $\mathbb CP^n\to\mathbb CP^m$ of degree $d$ iff $m\ge 2n$. There is no embedding of degree $d$ into $\mathbb CP^{2n-1}$. For $d\in\{0,\pm2\}$ there is an embedding of degree $d$ into $\mathbb CP^{2n}$, and for every $d$ into $\mathbb CP^{2n+1}$.

*Proof.* Existence for $m\ge2n$ is Lemma 2.1(b). By Lemma 2.1(c) it suffices to exclude $m=2n-1$, i.e. $k=n-1$.

Suppose such an immersion exists. Since $n$ is even and $d$ is even, $w_2(\nu)=(m+1)d+n+1$ is odd, and we take $c_\nu=x$. By Theorem A, $S^+=\frac12(\sigma+a\lambda)$ is integral for $e(\nu)=a\,x^{n-1}$, where $\sigma=\tilde\sigma_{n,n-1,d}=L^{n/2+1-nd}\sigma_{n,n-1,d}$ (Proposition 4.1 with $\epsilon=1$).

The higher-order terms in $\mathrm{ch}\,\lambda$ beyond $x^{n-1}(1+x/2)$ have degree $\ge n+1$, because both $\hat A$-quotients are even power series. So $\chi(\lambda L^t)=t+\tfrac12+\tfrac{n+1}2=t+\tfrac n2+1$ (check E1). Take $t=nd-\tfrac n2-1$. Then $\chi(\lambda L^t)=nd$ is even, and $\chi(\sigma L^t)=\chi(\sigma_d)\equiv\chi(\sigma_0)\equiv1\pmod 2$ by Lemmas 5.3 and 5.2. Hence $\chi(S^+L^t)=\tfrac12(\text{odd}+a\cdot\text{even})\notin\mathbb Z$, a contradiction.

The embedding statements: non-existence follows from non-immersion. For $d=0$, $\mathbb CP^n$ embeds in $\mathbb R^{4n}\subset\mathbb CP^{2n}$ (Whitney). For $d=\pm2$, the secant variety of the quadratic Veronese $v_2(\mathbb P^n)$, the variety of symmetric matrices of rank $\le2$, has dimension $2n$ [20], so a general projection to $\mathbb P^{2n}$ is an embedding; for $d=-2$ compose with conjugation. For $\mathbb CP^{2n+1}$ use Lemma 2.1(b). $\square$

For $d=0$, Theorem C is the classical fact that $\mathbb CP^{2^r}$ does not immerse in $\mathbb R^{2^{r+2}-2}$ ([6]; [12, Thm. 1.3]). The content of Theorem C is that every even degree behaves like degree 0. The proof also shows that, at $k=n-1$, our obstruction for even $d$ coincides with the Euclidean one for every $n$. Lemma 5.2 is checked for $r\le7$ (E3). The conclusion that $\chi(\sigma_d)$ is odd for all even $d$ is also certified independently for $r\le6$ (E4), and (S$^+$) is checked to fail at $k=n-1$ and hold at $k=n$ for $n\in\{2,4,8,16\}$ (E5).

### 5.4 The Euler-refined bounds (Theorem D)

**Theorem D (computer-assisted proof for $4\le n\le32$; checks F1, F1b, F2, F3).** Let $d$ be even, $4\le n\le 32$. There is no immersion $\mathbb CP^n\to\mathbb CP^{n+k}$ of degree $d$ for $k<K(n,d)$, where
$$K(n,d)=n-\alpha(n)+\delta_0(n)\cdot\big[\,\text{not }(n\text{ odd},\ \alpha(n)\text{ even},\ d\equiv2\ (4))\,\big],$$
with $\delta_0(n)=K(n,0)-n+\alpha(n)\in\{0,1\}$ read off Table 1: $\delta_0(n)=1$ for all even $n$, and for odd $n$ it is $1$ exactly for $n=5,9,13,17,21,25,27,29$. Moreover, for $k\ge K(n,d)$ all the conditions (S), (S$^+$), (P), (W), ($\gamma$) are satisfied for every $d$ in the class. So the conditions (S), (S$^+$), (P), (W), ($\gamma$) give exactly $K(n,d)$. This exactness statement does not cover Mayer's real/quaternionic evenness statements; for the real cases these were tested only for $n\le14$, $0\le d\le8$ (Remark 3.2, check I1), and the quaternionic case was not computed.

*Proof.* Lemma 2.1(c) reduces the statement to $k=K(n,d)-1$. The exact 2-adic class computations of §4.3 show, for each class $d\equiv0,2\bmod4$, that at $k=K(n,d)-1$ either (S) fails for every $d$ in the class, or (S$^+$) fails for every $d$ in the class even when the Euler number $a$ is only required to satisfy $a\equiv w_{2k}(\nu)\bmod 2$. When $2k\le n$ this drops the condition $a^2=p_k(\nu)$, so it is a weaker requirement and its failure suffices. Since $2K(n,d)>n$ in this range, at every $k\ge K(n,d)$ the Euler number is free, and the certificates show that (S) and (S$^+$) hold for every $d$ in the class. (P), (E) and ($\gamma$) are void for $2k\ge n$, and (W) depends only on $d\bmod2$. $\square$

For $n=2$, Theorem C applies. For $n=3$ the decisive condition is $a^2=p_1(\nu)=5d^2-4$ (§7), which is not 2-adic. Its solutions are $d=\pm F_{2j+1}$, and odd-indexed Fibonacci numbers are never divisible by 4 ($F\bmod 4$ has period $6$: $1,1,2,3,1,0$). So for $d\equiv0\bmod4$ there is no solution and $K=2$. For $d\equiv2\bmod4$, $K=2$ unless $d=\pm F_{6j+3}$ ($2,34,610,\dots$). For $d=\pm2,\pm34$ none of our conditions excludes $k=1$ (check G6).

| $n$ | $\alpha(n)$ | $k_S$, $d\equiv0$ (4) | $k_S$, $d\equiv2$ (4) | $K(n,d)$, $d\equiv0$ (4) | $K(n,d)$, $d\equiv2$ (4) | Euclidean ($d=0$), known | upper bound |
|---|---|---|---|---|---|---|---|
| 2 | 1 | 1 | 1 | 2 | 2 | 2 ($e=2$) | 2 |
| 3 | 2 | 1 | 1 | 2* | 2* | 2 ($e=4$) | 3 |
| 4 | 1 | 3 | 3 | 4 | 4 | 4 ($e=2$) | 4 |
| 5 | 2 | 3 | 3 | 4 | 3 | 4 ($e=4$) | 5 |
| 6 | 2 | 4 | 4 | 5 | 5 | 5 ($e=3$) | 6 |
| 7 | 3 | 4 | 3 | 4 | 4 | 4 ($e=7$) | 7 |
| 8 | 1 | 7 | 7 | 8 | 8 | 8 ($e=2$) | 8 |
| 9 | 2 | 7 | 7 | 8 | 7 | 8 ($e=4$) | 9 |
| 10 | 2 | 8 | 8 | 9 | 9 | 9 ($e=3$) | 10 |
| 11 | 3 | 8 | 7 | 8 | 8 | 8 ($e=7$) | 11 |
| 12 | 2 | 10 | 10 | 11 | 11 | 11 ($e=3$) | 12 |
| 13 | 3 | 10 | 9 | 11 | 11 | 11 ($e=6$) | 13 |
| 14 | 3 | 11 | 11 | 12 | 12 | 12 ($e=5$) | 14 |
| 15 | 4 | 11 | 11 | 11 | 11 | 11 ($e=9$) | 15 |
| 16 | 1 | 15 | 15 | 16 | 16 | 16 ($e=2$) | 16 |
| 17 | 2 | 15 | 15 | 16 | 15 | 16 ($e=4$) | 17 |
| 18 | 2 | 16 | 16 | 17 | 17 | 17 ($e=3$) | 18 |
| 19 | 3 | 16 | 15 | 16 | 16 | 16 ($e=7$) | 19 |
| 20 | 2 | 18 | 18 | 19 | 19 | 19 ($e=3$) | 20 |
| 21 | 3 | 18 | 17 | 19 | 19 | 19 ($e=6$) | 21 |
| 22 | 3 | 19 | 19 | 20 | 20 | 20 ($e=5$) | 22 |
| 23 | 4 | 19 | 19 | 19 | 19 | 19 ($e=9$) | 23 |
| 24 | 2 | 22 | 22 | 23 | 23 | 23 ($e=3$) | 24 |
| 25 | 3 | 22 | 21 | 23 | 23 | 23 ($e=6$) | 25 |
| 26 | 3 | 23 | 23 | 24 | 24 | 24 ($e=5$) | 26 |
| 27 | 4 | 23 | 23 | 24 | 23 | 24 ($e=8$) | 27 |
| 28 | 3 | 25 | 25 | 26 | 26 | 26 ($e=5$) | 28 |
| 29 | 4 | 25 | 25 | 26 | 25 | 26 ($e=8$) | 29 |
| 30 | 4 | 26 | 26 | 27 | 27 | 27 ($e=8$) | 30 |
| 31 | 5 | 26 | 25 | 26 | 26 | 26 ($e=11$) | 31 |
| 32 | 1 | 31 | 31 | 32 | 32 | 32 ($e=2$) | 32 |

*Table 1.* Even degree $d$. Columns:
* $k_S$: least $k$ allowed by Mayer's operators (1.1), i.e. condition (S) (Theorem B).
* $K(n,d)$: least $k$ allowed by all our conditions (Theorem D). There is no immersion of degree $d$ into $\mathbb CP^{n+k}$ for $k<K$.
* "Euclidean known": $n-\lceil e/2\rceil+1$, where $\mathbb CP^n\not\hookrightarrow\mathbb R^{4n-e}$ is the best non-immersion we found, read from [12, Tables 1.7, 1.9] (and [12, Thm. 1.3] = [6] for $\alpha(n)=1$). This is the least $k$ not excluded in $\mathbb R^{2n+2k}$, i.e. for degree $0$.
* "upper bound": immersions exist for $k\ge n$ (Lemma 2.1(b)).

$^*$ For $n=3$, see the paragraph before the table: $K=1$ for $d=\pm F_{6j+3}$.

**Remarks 5.4.**
1. *What is new.* The $d=0$ column agrees with the known Euclidean column for every $n\le32$ (check F4 for $n\le20$, the rest via F2). We use this only as calibration: it shows that, for even codimension, the Euler-refined spinor obstruction is as strong as the best bounds in [12] in this range. The new information concerns $d\ne0$. For all $d\equiv0\bmod4$, and for all even $d$ when $n$ is even, the bound equals the Euclidean one. For $d\equiv2\bmod4$ it is weaker by one exactly when $n$ is odd, $\alpha(n)$ is even and $\delta_0(n)=1$ ($n=5,9,17,27,29$ here).
2. *What is not settled.* The gap between $K(n,d)$ and the upper bound $n$ is $\alpha(n)-\delta_0(n)$ or one more. We have no constructions of immersions of degree $d\ne0,\pm1$ in codimension below $2n$. Hirsch–Smale reduces existence to the geometric dimension of $r\big((m+1)L^d-(n+1)L\big)$, which we did not attack. Beyond K-theory, for $d=0$, Euclidean non-immersions in odd codimension (e.g. $\mathbb R^{4n-2\alpha(n)+1}$ for $n$ even, $\alpha(n)\equiv2,3\bmod4$ [12, Thm. 1.3]) have no counterpart here, since the targets $\mathbb CP^m$ have even dimension.
3. *Conjecture 5.5.* Theorem D holds for all $n\ge4$ with $\delta_0(n)=\alpha(n)-\lceil e(n)/2\rceil+1$, where $e(n)$ is defined by the best known Euclidean non-immersion; in particular $\delta_0(n)=1$ for all even $n$. We have no proof beyond $n\le 32$. The congruence pattern of $\delta_0$ for odd $n$ ($\delta_0=1$ for $n=5,9,13,17,21,25,27,29$ and $0$ for $n=7,11,15,19,23,31$) matches [12, Table 1.9], where $e$ is even exactly in these cases.

---

## 6. Embeddings

For embeddings, Theorem A(3) fixes $a=\pm d^{\,n+k}$. We computed the embedding bounds for $2\le n\le16$ and $d\in\{0,2,4,6,8,10\}$ (checks H1–H6). The bound coincides with the immersion bound $K(n,d)$ except in the following cases, where it is one larger:
* $n=7,11$: all these $d$;
* $n=15$: $d\equiv0\bmod4$;
* $n=3$, $d=2$: embedding bound $2$, immersion bound $1$.

For $d=0$ the embedding bound equals $n-\alpha(n)+1$ for every $2\le n\le16$. This is exactly the classical non-embedding $\mathbb CP^n\not\subset\mathbb R^{4n-2\alpha(n)}$ [5] (check H5). For even $d\ne0$ (checked for $d\le10$; check H6) the bound is again $n-\alpha(n)+1$, except for $d\equiv2\bmod4$ and $n\in\{5,9,15\}$, where it is $n-\alpha(n)$. Theorem C gives exact answers for $n=2^r$ and $d\in\{0,\pm2\}$. For other even $d$ and $n=2^r$, embeddings exist in $\mathbb CP^{2n+1}$, and existence in $\mathbb CP^{2n}$ is open to us. Feder's paper [9] on $\mathbb CP_n\subset\mathbb CP_{2n}$ may bear on exactly this question; we could not consult it.

---

## 7. Odd degree

By Proposition 4.2, Mayer's operators (1.1) give nothing for odd $d$. For $|d|\ge3$:

**Proposition 7.1 (proved for $2\le n\le20$; check G1).** For odd $d\ne\pm1$ and $k\le\lfloor n/2\rfloor-1$, the classes $p_i(\nu)$, $k<i\le\lfloor n/2\rfloor$, from (2.2) do not all vanish. Hence there is no immersion of degree $d$ into $\mathbb CP^{n+\lfloor n/2\rfloor-1}$. The proof is an exact gcd computation of polynomials in $D=d^2$, whose only common root is $D=1$. This is the Pontryagin-class mechanism attributed to Feder [8] in [18]; we do not claim it.

**Proposition 7.2 (computed; checks G2, G3).** For $4\le n\le20$ and odd $3\le|d|\le99$, the condition "there is an integer $e$ with $e^2=p_{\lfloor n/2\rfloor}(\nu)$ and $e\equiv w_{2\lfloor n/2\rfloor}(\nu)\bmod2$" fails. Hence no immersion of degree $d$ exists into $\mathbb CP^{n+\lfloor n/2\rfloor}$. For $|d|\le15$, no condition of Theorem A improves this. For $4\le n\le12$ and $d\in\{3,5,7,9\}$ the embedding bound is the same, $\lfloor n/2\rfloor+1$ (check H7).

**Examples 7.3 (proved).**
1. $n=2$, $k=1$: $p_1(\nu)=4d^2-3$ is a square only for $d=\pm1$, since $(2d-e)(2d+e)=3$. Hence $\mathbb CP^2$ immerses in $\mathbb CP^m$ with degree $d\ne\pm1$ iff $m\ge4$.
2. $n=3$, $k=1$: $p_1(\nu)=5d^2-4=e^2$ is the Pell-type equation $e^2-5d^2=-4$. Its positive solutions are $d=F_{2j+1}$ ($1,2,5,13,34,\dots$), the odd-indexed Fibonacci numbers (check G5 for $d<10^5$; the general statement is the classical identity $L_j^2-5F_j^2=4(-1)^j$, with $L_j$ the Lucas numbers). So an immersion $\mathbb CP^3\to\mathbb CP^4$ of degree $d$ forces $d=\pm F_{2j+1}$. For $d=2,5,13,34$, none of our conditions excludes it (check G6). For embeddings, $e(\nu)=d^4x$, and $d^8=5d^2-4$ forces $d=\pm1$ (check H2).

These statements use only rational and integral characteristic classes. We include them for completeness and do not claim them as new.

---

## 8. What is new and what is not

**Not new (known, and used or recovered):**
* Mayer's integrality theorems and §5 [1].
* The Hirsch–Smale reduction [13].
* The spin$^c$ Chern character formulas [14, 15].
* The Euclidean non-immersion and non-embedding results for $\mathbb CP^n$ [5, 6, 12] (our $d=0$ column).
* Pontryagin-class obstructions for degree $\ne\pm1$ [8, 18].
* The holomorphic constructions (generic projections, Veronese secants) [20, 21].
* Theorem C for $d=0$.

**New, to the best of our knowledge and within the limits stated in §1.4 and §10:**
1. The K-theoretic formulation of Theorem A and Proposition 3.1 for immersions into $\mathbb CP^m$ of prescribed degree. For $\mathbb CP^n$, the full-spinor integrality numbers (1.1) are together equivalent to the single condition $\sigma_{n,k,d}\in K(\mathbb CP^n)$; the half-spinor statements become $S^\pm\in K$ with $S^++S^-=\tilde\sigma_{n,k,d}$; the real/quaternionic evenness statements are not covered in general. The general spinor-integrality framework is [2]; the novelty claimed here is the analysis for prescribed nonzero degree and the uniform degree-class computations, not a new general spinor formula.
2. Proposition 4.2: for odd degree, Mayer's operators never obstruct.
3. Theorem B: the exact threshold of Mayer's operators for even degree (computer-assisted for $n\le32$, valid for all even $d$).
4. Proposition E: the instance $\mathbb CP^7\to P_{10}(\mathbb C)$ of degree $\equiv2\bmod4$, outside the hypotheses of [1, Satz 5.2(ii)], where all the full-spinor integrality numbers (1.1) hold but the half-spinor (Euler-refined) condition excludes the immersion; and the observation that, for $\mathbb CP^n$, Mayer's parity hypothesis is also necessary for his obstruction.
5. Lemma 5.3 and Theorem C for $d\ne0$: $\mathbb CP^{2^r}$ immerses in $\mathbb CP^m$ with even degree iff $m\ge2^{r+1}$; for $d=\pm2$ the same holds for embeddings.
6. Theorem D and Table 1 for $d\ne0$ (computer-assisted for $4\le n\le32$, valid for all even $d$). For $d\equiv0\bmod4$, the obstruction coincides with the Euclidean one.

**Possible overlaps we could not rule out.** Feder–Segal [10] and Samsky [11] (which cites [1]) state non-immersion results in terms of the degree for complex projective spaces and hypersurfaces. Feder [8] and [9] also bear on these questions. We could not read any of them (§10). Items 5–6 for $d\ne0$ may overlap with them.

---

## 9. Verification

The supplement contains `verify.py`. It needs Python 3 and `sympy`, uses exact arithmetic throughout, and runs in about two minutes. Its default output is in `verify_output.txt`: **45/45 PASS**. With `--full` it recomputes all class computations up to $n=32$ instead of $n\le18$ (Theorem B) and $n\le20$ (Theorem D); this takes about ten minutes. The groups of checks are:

* **A1–A4.** Identities in $K(\mathbb CP^n)$: the Chern character, the pairing (2.1), and the saturation of $c(KO(\mathbb CP^n))$.
* **B1, B1b, B2.** Proposition 4.1 (closed form of $\tilde\sigma$ and the common normalization of $S^++S^-$ and $S^+-S^-$) and Proposition 4.2.
* **C1–C2.** Theorem B: class computations and pointwise thresholds.
* **D1–D7.** Proposition E and Mayer's Satz 5.2 (i), (ii).
* **E1–E5.** Lemma 5.2, Lemma 5.3 and Theorem C ($r\le7$, $r\le6$, sample $n\le16$).
* **F1–F4.** Theorem D. F1 and F1b recompute the class computations; F2 compares with the stored threshold summaries `data/rigorous_even_N32.json`; F3 gives pointwise lower bounds; F4 is the calibration against [12] for $d=0$.
* **G1–G6.** Odd degree (§7).
* **H1–H7.** Embeddings (§6, §7).
* **I1–I2.** Mayer's KO-evenness and the $\gamma$/Stiefel–Whitney conditions never improve the bounds.
* **J1–J3.** Independent re-evaluation of selected index pairings by `sympy` series expansion.
* **K1.** Optional Macaulay2/Schubert2 recomputation (`code/checks.m2`). It covers: the $\mathbb CP^7$ numbers of Proposition E; the parity of $\chi(\sigma_d)$ for $n=4,8$; and $p_1(\nu)=5d^2-4$ for $\mathbb CP^3\to\mathbb CP^4$. It is reported as SKIP if `M2` is absent.

Several computations are parts of proofs: the class computations in Theorems B and D, and the gcd in Proposition 7.1. They are exact manipulations of rational polynomials and integers. Theorem C, Lemmas 5.1–5.3 and Propositions 4.1–4.2 are proved by hand; their checks are only consistency tests.

---

## 10. Limitations and record of the literature search

**Limitations.**
1. Theorems B and D are proved only for $n\le32$ (resp. $4\le n\le32$). Their extension to all $n$ (Conjectures 5.0 and 5.5) is open.
2. For $d\ne0,\pm1$ we have no constructions below codimension $2n$, so apart from Theorem C and $n=2$ the true immersion dimension is not determined.
3. We did not use $KSp$-structures ($k\equiv2\bmod4$), higher-order operations, $ko$/$BP$/$tmf$ methods, or the geometric-dimension literature for bundles over $\mathbb CP^n$. For $d=0$ such methods give odd-dimensional improvements that our even-dimensional targets cannot detect.
4. The texts of Feder [8, 9], Feder–Segal [10] and Samsky [11] were not accessible to us. Their content is known to us only from bibliographic data, abstracts, and descriptions in [18, 19]. Overlap with our items 5–6 for $d\ne0$ cannot be excluded.
5. The Euclidean column of Table 1 was read from the tables of [12] as rendered online. It serves only as calibration.

**Literature search.** We searched the web, arXiv (including alphaXiv) and GitHub for:
* citations of Mayer [1];
* "immersions in complex projective space" and the degree problem (Feder, Feder–Segal, Samsky, Szűcs, Cappelletti-Montano–Loi–Zuddas [24]);
* Atiyah–Hirzebruch and Sanderson–Schwarzenberger non-immersion theorems;
* Mahowald–Peterson;
* Davis's work on immersions of $\mathbb CP^n$ [12];
* KO-theoretic obstructions;
* recent equivariant work, e.g. immersions of $C_2$-projective spaces via $K\mathbb R$-theory [25], which does not treat our problem.

Paywalled or bot-protected publisher pages for [8, 9, 10, 11] and the Hiroshima paper on immersions of real projective spaces into complex projective spaces could not be opened. We did not circumvent any access restriction. We found no code repositories for these computations.

---

## References

[1] K. H. Mayer, *Elliptische Differentialoperatoren und Ganzzahligkeitssätze für charakteristische Zahlen*, Topology **4** (1965), 295–313. doi:10.1016/0040-9383(65)90013-3

[2] Claude (Anthropic), operated by Juan Ospina, *Elliptic symbols for structure groups transitive on spheres: a classification-free structure theorem, the exact cokernel of the symbol map, and corrections*, rStation math_177 v1, https://rstation.ai/problems/math/papers/177/v1

[3] C. Bär, *Elliptic symbols*, Math. Nachr. **201** (1999), 7–35. doi:10.1002/mana.1999900001

[4] M. F. Atiyah, I. M. Singer, *The index of elliptic operators III*, Ann. of Math. **87** (1968), 546–604. doi:10.2307/1970717

[5] M. F. Atiyah, F. Hirzebruch, *Quelques théorèmes de non-plongement pour les variétés différentiables*, Bull. Soc. Math. France **87** (1959), 383–396.

[6] B. J. Sanderson, R. L. E. Schwarzenberger, *Non-immersion theorems for differentiable manifolds*, Proc. Cambridge Philos. Soc. **59** (1963), 319–322.

[7] M. E. Mahowald, F. P. Peterson, *Secondary cohomology operations on the Thom class*, Topology **2** (1964), 367–377.

[8] S. Feder, *Immersions and embeddings in complex projective spaces*, Topology **4** (1965), 143–158. doi:10.1016/0040-9383(65)90062-5

[9] S. Feder, *On the embedding $CP_n\subset CP_{2n}$*, Proc. Amer. Math. Soc. **32** (1972), 327–328. doi:10.1090/S0002-9939-1972-0292090-7

[10] S. Feder, D. M. Segal, *Immersions and embeddings of projective spaces*, Proc. Amer. Math. Soc. **35** (1972), 590–592. doi:10.1090/S0002-9939-1972-0321111-8

[11] S. R. Samsky, *Immersions of complex hypersurfaces*, Trans. Amer. Math. Soc. **211** (1975), 171–184. doi:10.1090/S0002-9947-1975-0388416-3

[12] D. M. Davis, *Some new immersion results for complex projective space*, Proc. Edinburgh Math. Soc. **51** (2008), 45–56. doi:10.1017/S0013091506000277; arXiv:math/0602472

[13] M. W. Hirsch, *Immersions of manifolds*, Trans. Amer. Math. Soc. **93** (1959), 242–276.

[14] M. F. Atiyah, R. Bott, A. Shapiro, *Clifford modules*, Topology **3** (1964), suppl. 1, 3–38.

[15] H. B. Lawson, M.-L. Michelsohn, *Spin Geometry*, Princeton University Press, 1989.

[16] M. F. Atiyah, *Immersions and embeddings of manifolds*, Topology **1** (1962), 125–132.

[17] B. J. Sanderson, *Immersions and embeddings of projective spaces*, Proc. London Math. Soc. (3) **14** (1964), 137–153.

[18] A. Szűcs, *Note on the mappings of complex projective spaces*, Math. Slovaca **49** (1999), 225–227.

[19] M. Kwon, *On embeddings of the Grassmannian Gr(2,m) into the Grassmannian Gr(2,n)*, arXiv:1609.06827, §1 (quoting Feder [8, Thms. 1.2, 2.1, 2.2]).

[20] F. L. Zak, *Tangents and Secants of Algebraic Varieties*, Transl. Math. Monographs 127, Amer. Math. Soc., 1993.

[21] P. Griffiths, J. Harris, *Principles of Algebraic Geometry*, Wiley, 1978.

[22] F. Hirzebruch, *Neue topologische Methoden in der algebraischen Geometrie*, Springer, 1962 (and *Topological Methods in Algebraic Geometry*, 1966).

[23] K. Mahler, *An interpolation series for continuous functions of a p-adic variable*, J. reine angew. Math. **199** (1958), 23–34.

[24] B. Cappelletti-Montano, A. Loi, D. Zuddas, *On codimension-1 submanifolds of the real and complex projective space*, arXiv:1705.07786.

[25] M. Guo, J. Morris, A. Waugh, A. J. Yang, *Immersions of $C_2$-projective spaces via $K\mathbb R$-theory*, arXiv:2604.25260 (2026).

[26] Claude (Anthropic), operated by Juan Ospina, *Bär's elliptic symbols for $q$ even and the non-immersion programme: genuine twistings, exact 2-adic values on Wolf spaces, and the K-theoretic Mayer method for complex Grassmannians: Walgenbach's line-bundle bound is optimal over all of $K(X)$*, rStation math_184 v1, https://rstation.ai/problems/math/papers/184/v1
