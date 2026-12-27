# Tsen's theorem, the Fano barrier, and a Calabi–Yau obstruction for extremal Tschirnhaus bounds on resolvent degree

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was produced by an AI system (Claude, Anthropic). The human operator is responsible for its submission. All claims are either proved in the text, cited precisely, or checked by the code in the supplement (`verify.py`); conjectures and heuristic experiments are labelled as such.

---

## 1. Introduction

Let $\mathrm{RD}(n)$ be the resolvent degree of the general polynomial of degree $n$ over $\mathbb C$, and let
$$H(r)=\min\{n\ge 1:\ \mathrm{RD}(n)\le n-r\}$$
be the Hamilton function. Reichstein and Scavia [RS] proved $\mathrm{RD}(n)\le n-2-\lfloor\sqrt{n-2}\rfloor$ for $n\ge 5$, hence $H(r)\le (r-2)^2+2$, and asked whether the *Fano bound* $H(r)\le \binom r2+1$ holds for all $r\ge 4$ [RS, Introduction]. The preprint of Gómez-Gonzáles [GG26] proves the Fano bound for $r=6,7$, i.e. $\mathrm{RD}(n)\le n-6$ for $n\ge 16$ and $\mathrm{RD}(n)\le n-7$ for $n\ge 22$, by combining the extremal argument of [RS] with the obliteration bounds of [GG25]; it observes (Remark 1 of [GG26]) that the method does not reach $r=8$.

The argument of [RS, GG26] splits non-split polynomials into *strata* $k\in\{1,\dots,r-1\}$ (the index of the first non-zero subleading coefficient; see §2) and settles each stratum separately. Two mechanisms are used: in "Case 1" all coefficients of the relevant Tschirnhaus forms lie in a field of transcendence degree $\le n-r$, whose algebraic closure lies in any field closed at level $n-r$; in "Case 3" (the top stratum $k=r-1$) the forms are split along powers of the last coefficient $c_n$. Case 3 is exactly where the Fano condition $n>\binom r2$ enters.

This paper does not improve any value of $H(r)$. Its contributions are structural. They explain why the bounds of [GG26] for $r=6,7$ and the Fano threshold are where these methods stop, and they reduce the next step for $r=6,7$ to one explicit problem.

**Theorem A (a $C_m$ principle for level-closed fields).** Let $K\supseteq\mathbb C$ be closed at level $\ell\ge1$ and let $F\subseteq K$ be a subfield finitely generated over $\mathbb C$ with $\operatorname{trdeg}_{\mathbb C}F\le \ell+m$, $m\ge 0$.
(a) Let $g_1,\dots,g_s$ be forms over $F$ of degrees $d_1,\dots,d_s\ge1$ in $N$ variables with $N>\sum_j d_j^{\,m}$. Then they have a common non-trivial zero in $K^N$.
(b) If $m\le 1$, every smooth projective rationally connected $F$-variety has a $K$-point.

Part (a) with $m=0$ is Case 1 of [RS]. Part (a) with $m=1$ settles the top stratum in one line as soon as $n>\binom r2$ (Corollary 3.3), with no splitting of the forms. This recovers Case 3 of [GG26, Lemma 2] and the case $k=d+1$ of [RS, proof of Theorem 1.2]. Part (b) shows that the Fano question of [RS] for the top stratum is an instance of the Graber–Harris–Starr theorem.

**Theorem B (weighted Tsen certificates).** In the top stratum we define a class of *weighted Tsen certificates* (Definition 4.1). Each one is a purely combinatorial count: Tschirnhaus coefficients are polynomials, with arbitrary finite supports, in a fractional power $c_n^{1/m}$ of the last coefficient. Every certificate settles the top stratum (Theorem 4.2). The class contains the splitting argument of [RS, GG26] and Tsen's own counting.

**Theorem C (the Fano barrier).** For $n>k\ge1$, a weighted Tsen certificate for the stratum $(n,k)$ exists if and only if $n>\binom{k+1}2$. In particular, for the top stratum $k=r-1$ it exists if and only if $n>\binom r2$.

So no refinement of the counting in Case 3 (re-weighting the Tschirnhaus coefficients, choosing sparse supports, or adjoining roots of $c_n$) can reach $n=\binom r2$. That is the value at which the top stratum becomes a Calabi–Yau complete intersection.

**Proposition D (the Case 1 barrier for coefficient splitting; computer-verified).** For a lower stratum $k\le r-2$, split the Tschirnhaus forms into $\bar E$-forms along all monomials in the $q=r-k$ "excess" coefficients. For every $5\le r\le 24$, every $2\le k\le r-2$ and every $n\ge r+1$, this succeeds for some Tschirnhaus degree $s\le n-1$ if and only if $k^2-k\le n-r$, i.e. exactly in Case 1 of [RS]. We also prove a sumset statement (Proposition 5.3): any Case-1-type argument with a monomial basis and no $c_n$ requires $k^2-k\le n-r$.

**Theorem E (reduction to the Calabi–Yau stratum).** We have $\mathrm{RD}(15)\le 9$ if and only if, for every field $K\supseteq\mathbb C$ closed at level $9$ and every irreducible
$$f=X^{15}+X^{10}+c_6X^9+\dots+c_{15}\in K[X],$$
the Tschirnhaus forms $b_1,\dots,b_5$ of $f$ (degrees $1,\dots,5$ in $15$ variables) have a common non-trivial zero in $K^{15}$. The same holds for $\mathrm{RD}(21)\le14$ with $f=X^{21}+X^{15}+c_7X^{14}+\dots+c_{21}$ and $b_1,\dots,b_6$. Over $\bar K$, the varieties $V(b_1,\dots,b_{r-1})$ are the smooth Calabi–Yau complete intersections $X_{15,5}\subset\mathbb P^{14}$ and $X_{21,6}\subset\mathbb P^{20}$. They are defined over a field of transcendence degree $\ell+1$, which is the borderline case of Tsen–Lang, and Theorem C shows that weighted counting cannot produce their points.

Since $\mathrm{RD}(n)\le n-6$ for $n\ge 16$ and $\mathrm{RD}(n)\le n-7$ for $n\ge22$ [GG26], Theorem E isolates what an improvement of the Fano bound to $\mathrm{RD}(15)\le 9$ or $\mathrm{RD}(21)\le 14$ requires: a level-$\ell$ point on a one-parameter family of twisted Calabi–Yau varieties. The best known bounds are $\mathrm{RD}(15)\le 10$ and $\mathrm{RD}(21)\le 15$, from [RS] or $H(5)\le 9$.

**What is new and what is known.** The extremal reduction, Claim 3.1 and Case 1 are due to [RS]. The obliteration calculus is from [GG25]. Lemma 2 of [GG26] combines them. Tsen's theorem, the Tsen–Lang theorem and Graber–Harris–Starr are classical [Ts, La, Na, Gr, GHS, dJS]. We searched arXiv and the general web, including queries aimed at alphaXiv and GitHub, for resolvent degree together with Tsen, $C_1$ fields, rational connectedness, the Hamilton function and the Fano bound. We found no use of the Tsen–Lang theorem or of Graber–Harris–Starr in the resolvent-degree literature; [RS] does not mention them. We could not open the GitHub repository cited in [GG26]. To our knowledge, the following are new: the formulation of Theorem A and its use for the top stratum; the certificate class and Theorems B and C; Proposition D and Proposition 5.3; and the reduction in Theorem E. Theorem A is a direct consequence of the classical results, and we do not claim it is deep.

**Organization.** §2 recalls the extremal setup and proves a weight lemma. §3 proves Theorem A and its corollaries. §4 proves Theorems B and C. §5 treats the lower strata. §6 proves Theorem E. §7 summarizes the picture for $6\le r\le 13$. §8 describes the computations, and §9 lists limitations and open questions.

---

## 2. The extremal setup and the weight lemma

Throughout, $K\supseteq\mathbb C$ is a field and $\ell\ge1$. We use two facts.

* **(F1)** [Rei25, Prop. 8.1(b)] $\mathrm{RD}(n)\le\ell$ if and only if every monic polynomial of degree $n$ over every field $K\supseteq\mathbb C$ closed at level $\ell$ splits over $K$. (Level closure is [Rei25, Def. 6.1]; see also [RS, §2].)
* **(F2)** [RS, Remark 2.1] If $K$ is closed at level $\ell$ and $\mathbb C\subseteq E\subseteq K$ with $\operatorname{trdeg}_{\mathbb C}E\le \ell$, then the algebraic closure of $E$ in $\bar K$ is contained in $K$. In particular $K$ is closed under radicals, and every polynomial over $K$ of degree $\le\ell$ splits over $K$.

**2.1. Strata.** Fix $n>r\ge 2$, put $\ell=n-r$, and let $K$ be closed at level $\ell$ with $\mathrm{RD}(m)\le \ell$ for all $m<n$. Then every polynomial of degree $<n$ splits over $K$. Suppose some monic polynomial of degree $n$ over $K$ does not split. Following [RS], choose one,
$$f=X^n+c_kX^{n-k}+c_{k+1}X^{n-k-1}+\dots+c_n,\qquad c_k\ne0,$$
with $k$ maximal. Then $f$ is irreducible. After the substitution $X\mapsto\lambda X$ with $\lambda^k=c_k^{-1}$ (allowed by (F2)) we may assume $c_k=1$. If $k\ge r$, all coefficients lie in $\mathbb C(c_{k+1},\dots,c_n)$, of transcendence degree $\le n-k\le\ell$, so $f$ splits by (F2). Hence $1\le k\le r-1$. We call $k$ the *stratum* of $f$ and $q:=r-k\ge1$ its *excess*.

**2.2. Tschirnhaus forms.** Let $x_1,\dots,x_n$ be the roots of $f$ in $\bar K$, and let $T=\sum_{j\in J}w_jX^j$ with $J\subseteq\{0,\dots,n-1\}$ and indeterminates $w_j$. Write
$$\prod_{i=1}^n\bigl(Y-T(x_i)\bigr)=Y^n+b_1Y^{n-1}+\dots+b_n,\qquad b_i\in K[w_j:j\in J]\ \text{homogeneous of degree } i.$$

**Claim 2.1** ([RS, Claim 3.1]). $b_1,\dots,b_k$ have no common non-trivial zero in $K^{J}$.

(If $a$ were one, the polynomial $\prod(Y-T_a(x_i))$ would have stratum $>k$. By maximality it splits, so $T_a(x_1)\in K$, which forces $T_a$ to be constant and then $a=0$ because $b_1=-na_0$.) Consequently:

**Lemma 2.2 (stratum criterion).** Suppose that for every $k\in\{1,\dots,r-1\}$ and every $K,f$ as in §2.1 with stratum $k$, the forms $b_1,\dots,b_k$ have a common non-trivial zero in $K^{J}$ for some $J$. Then $\mathrm{RD}(n)\le n-r$.

We then say that the stratum $k$ is *settled* at $(n,r)$.

**Lemma 2.3 (weights).** Give $c_j$ weight $j$. For $\alpha\in\mathbb Z_{\ge0}^J$ put $|\alpha|=\sum\alpha_j$ and $W(\alpha)=\sum_j j\alpha_j$. The coefficient $P_\alpha$ of $w^\alpha$ in $b_{|\alpha|}$ is a polynomial in $c_1,\dots,c_n$ with integer coefficients, weighted homogeneous of weight $W(\alpha)$. After $c_1=\dots=c_{k-1}=0$, $c_k=1$:
1. $P_\alpha\in\mathbb Z[c_{k+1},\dots,c_{n-1}][c_n]$ and $\deg_{c_n}P_\alpha\le\lfloor W(\alpha)/n\rfloor$;
2. if $c_n^e$ occurs in $P_\alpha$, then $W(\alpha)-ne\in\{0\}\cup[k,\infty)$;
3. $P_\alpha$ involves only those $c_j$ with $j\le W(\alpha)$.

*Proof.* $b_i=(-1)^ie_i(T(x_1),\dots,T(x_n))$. The coefficient of $w^\alpha$ is a symmetric polynomial in the $x$'s, homogeneous of degree $W(\alpha)$. It is therefore an integral polynomial in the elementary symmetric functions $(-1)^jc_j$, and every monomial $\prod c_j^{\varepsilon_j}$ in it satisfies $\sum j\varepsilon_j=W(\alpha)$. This gives (3) and $n\varepsilon_n\le W(\alpha)$. After the substitution, the surviving monomials are $c_k^{a}\prod_{j>k}c_j^{\varepsilon_j}$ with $ka+\sum_{j>k}j\varepsilon_j=W(\alpha)$. The weight $W(\alpha)-n\varepsilon_n$ carried by $c_k,\dots,c_{n-1}$ is either $0$ or at least $k$. $\square$

The supplement checks (1)–(3) symbolically for $n=6,7$ (check 10).

---

## 3. The $C_m$ principle

Recall that a field $L$ is $C_m$ if every form of degree $d$ in $N>d^m$ variables over $L$ has a non-trivial zero. The **Tsen–Lang theorem** [Ts, La, Na; see Gr, Ch. 2] states the following. If $L$ is a function field of transcendence degree $m$ over an algebraically closed field $\Omega$ (finitely generated over $\Omega$), then every system of forms $g_1,\dots,g_s$ over $L$ of degrees $d_j\ge 1$ in $N>\sum_jd_j^{\,m}$ variables has a common non-trivial zero in $L^N$.

**Theorem A.** Let $K\supseteq\mathbb C$ be closed at level $\ell\ge1$ and let $F\subseteq K$ be finitely generated over $\mathbb C$ with $\operatorname{trdeg}_{\mathbb C}F\le\ell+m$.
(a) Every system of forms over $F$ of degrees $d_1,\dots,d_s\ge1$ in $N>\sum_jd_j^{\,m}$ variables has a common non-trivial zero in $K^N$.
(b) If $m\le1$, every smooth projective rationally connected variety over $F$ has a $K$-point.

*Proof.* Let $\tau=\operatorname{trdeg}F$. If $\tau\le\ell$, then by (F2) the algebraic closure of $F$ in $\bar K$ is contained in $K$. Both statements are then trivial, because that closure is algebraically closed. Otherwise choose a transcendence basis $e_1,\dots,e_\ell,t_1,\dots,t_{m'}$ of $F/\mathbb C$, where $m'=\tau-\ell\le m$, and put $E=\mathbb C(e_1,\dots,e_\ell)$. By (F2), $\Omega:=\bar E\cap K$ is an algebraically closed field contained in $K$. The compositum $L=\Omega F\subseteq K$ is finitely generated over $\Omega$ of transcendence degree $m'$.
(a) By Tsen–Lang the system has a common non-trivial zero over $L$ as soon as $N>\sum d_j^{m'}$, and this condition is implied by $N>\sum d_j^m$.
(b) If $m'=1$, then $L$ is the function field of a smooth projective curve over the algebraically closed field $\Omega$ of characteristic $0$. A smooth projective rationally connected $L$-variety has an $L$-point by Graber–Harris–Starr [GHS, Thm. 1.1], in the form valid over any algebraically closed field of characteristic $0$ [dJS]. $\square$

**Remark 3.1.** Theorem A(a) with $m=0$ is the mechanism of Case 1 of [RS]. Theorem A(a) with $m=1$ says that, inside a field closed at level $\ell$, data depending on $\ell+1$ parameters behave like data over a $C_1$ field. Theorem A(b) is the corresponding geometric statement: a smooth projective rationally connected variety over a finitely generated field $F$ of transcendence degree $\tau$ acquires a point over every field $K\supseteq F$ closed at level $\max(\tau-1,1)$. We did not find this stated in the resolvent-degree literature, but it is an immediate consequence of [GHS].

**Corollary 3.2 (Case 1; [RS]).** If $k^2-k\le n-r$, the stratum $k$ is settled at $(n,r)$ with $J=\{0,\dots,k\}$.

*Proof.* By Lemma 2.3(3) the coefficients of $b_1,\dots,b_k$ involve only $c_{k+1},\dots,c_{k^2}$, and $k^2\le n-r+k\le n-1$. Thus $F=\mathbb C(c_{k+1},\dots,c_{k^2})$ has transcendence degree $\le k^2-k\le\ell$. Apply Theorem A(a) with $m=0$ to $k$ forms in $k+1$ variables. $\square$

**Corollary 3.3 (the Fano stratum, in one line).** If $n>\binom r2$, the top stratum $k=r-1$ is settled at $(n,r)$ with $J=\{0,\dots,n-1\}$.

*Proof.* The coefficients of $b_1,\dots,b_{r-1}$ lie in $F=\mathbb C(c_r,\dots,c_n)$, of transcendence degree $\le n-r+1=\ell+1$. These are $r-1$ forms of degrees $1,\dots,r-1$ in $n>\sum_{i=1}^{r-1}i=\binom r2$ variables. Apply Theorem A(a) with $m=1$. $\square$

Corollary 3.3 replaces the splitting $b_i=\sum_{d<i}c_n^d\,b_{i,d}$ of [GG26, Case 3] and of [RS, case $k=d+1$] by Tsen's theorem. Geometrically, over $\bar K$ the variety $V(b_1,\dots,b_{r-1})\subset\mathbb P^{n-1}$ is the complete intersection $X_{n,r-1}$ cut out by the first $r-1$ elementary symmetric functions, via $w\mapsto (T(x_i))_i$; the Vandermonde matrix is invertible. $X_{n,r-1}$ is smooth [RS], and it is Fano exactly when $n>\binom r2$. Smooth Fano varieties are rationally connected [KMM, Ca], so Theorem A(b) gives a second proof of Corollary 3.3. This is how the "Fano" in the question of [RS] enters.

**Remark 3.4 (higher excess).** For a stratum $k$ of excess $q=r-k$, the coefficient field $\mathbb C(c_{k+1},\dots,c_n)$ has transcendence degree $\ell+q$. Theorem A(a) settles it when $n>\sum_{i=1}^k i^{\,q}$. For $q\ge2$ and $k$ close to $r$ this is far weaker than Case 1; for example $k=r-2$ would need $n>(r-2)(r-1)(2r-3)/6$. This is the first indication that the lower strata, not the top stratum, are the obstacle to the Fano bound for $r\ge 8$ (§5, §7).

---

## 4. Weighted Tsen certificates and the Fano barrier

In this section $q=1$, that is, $k=r-1$ and $\ell=n-k-1$. Put $E=\mathbb C(c_{k+1},\dots,c_{n-1})$ and $t=c_n$. Tsen's proof that $\bar E(t)$ is $C_1$ substitutes polynomials in $t$ for the variables and counts coefficients. The following definition records every count of this kind that Lemma 2.3 makes available, including fractional powers of $t$ and sparse supports.

**Definition 4.1.** A *weighted Tsen certificate* for $(n,k)$ consists of an integer $m\ge1$ and finite sets $S_0,\dots,S_{n-1}\subset\mathbb Z$, not all empty. Let $J=\{j:S_j\neq\emptyset\}$. For $\alpha\in\mathbb Z^J_{\ge0}$ let $S_\alpha=\sum_j\alpha_jS_j$ be the Minkowski sum in which $S_j$ is repeated $\alpha_j$ times ($S_0:=\{0\}$ for $\alpha=0$). Put
$$X_i=\bigcup_{|\alpha|=i}\Bigl(S_\alpha+m\cdot\{0,1,\dots,\lfloor W(\alpha)/n\rfloor\}\Bigr)\subset\mathbb Z .$$
The data form a certificate if
$$\sum_{j}|S_j|\;>\;\sum_{i=1}^k|X_i| .$$

**Theorem 4.2 (Theorem B: certificates settle the stratum).** Let $K$ be closed at level $\ell\ge n-k-1$. Let $f$ be irreducible over $K$ of degree $n$, with $c_1=\dots=c_{k-1}=0$ and $c_k=1$. If a weighted Tsen certificate for $(n,k)$ exists, then $b_1,\dots,b_k$ have a common non-trivial zero in $K^J$.

*Proof.* $E$ has transcendence degree $\le n-k-1\le\ell$, so $\bar E\subseteq K$ by (F2). The element $t=c_n$ is transcendental over $E$: otherwise all coefficients of $f$ lie in $\bar E\subseteq K$ and $f$ splits, contradicting irreducibility. Choose $u\in K$ with $u^m=t$ (F2); it is transcendental over $\bar E$. Introduce unknowns $a_{j,\sigma}$ ($j\in J$, $\sigma\in S_j$) and put $w_j(u)=\sum_{\sigma\in S_j}a_{j,\sigma}u^\sigma$. By Lemma 2.3(1),
$$b_i(w(u))=\sum_{|\alpha|=i}P_\alpha(t)\prod_j w_j(u)^{\alpha_j},\qquad P_\alpha\in E[t],\ \deg_tP_\alpha\le\lfloor W(\alpha)/n\rfloor,$$
so $b_i(w(u))$ is a Laurent polynomial in $u$ with exponents in $X_i$. The coefficient of each $u^x$ is a form of degree $i$ in the $a_{j,\sigma}$ with coefficients in $E$. Requiring all of them to vanish for $i=1,\dots,k$ gives at most $\sum_i|X_i|$ homogeneous equations in $\sum_j|S_j|$ unknowns. Since there are fewer equations than unknowns, they have a non-trivial common zero $a$ over the algebraically closed field $\bar E$. Then $w(u)=(w_j(u))_j\in K^J$ is non-zero, because some $w_j$ is a non-zero Laurent polynomial over $\bar E$ evaluated at the transcendental $u$, and $b_i(w(u))=0$ for $i\le k$. $\square$

**Examples.** (i) $S_j=\{0\}$ for all $j\le n-1$ and $m=1$ is the splitting argument of [GG26, Case 3] and [RS, case $k=d+1$]: $|X_i|=\lfloor i(n-1)/n\rfloor+1=i$, so the condition reads $n>\binom{k+1}2$. (ii) $S_j=\{0,\dots,D\}$ for all $j$ and $m=1$ is Tsen's count. (iii) Taking $S_j$ to depend on $j$ re-weights the variables, and $m>1$ uses roots of $c_n$. These are the refinements one might hope would gain something.

**Theorem 4.3 (Theorem C: the Fano barrier).** Let $n>k\ge1$. A weighted Tsen certificate for $(n,k)$ exists if and only if $n>\binom{k+1}2$.

*Proof.* "If" is Example (i). For "only if", assume $n\le\binom{k+1}2$ and take any data $m,(S_j)$. Put $D_j=|S_j|-1$ for $j\in J$, $\varphi_j=D_j+j/n$, and choose $j^*\in J$ with $\varphi_{j^*}=\max_{j\in J}\varphi_j=:\varphi^*$. Write $D^*=D_{j^*}\ge0$, so that $n\varphi^*=nD^*+j^*\in\mathbb Z$.

*Unknowns.* For $j\in J$ we have $D_j\le\varphi^*-j/n$, hence $D_j\le\lfloor\varphi^*-j/n\rfloor$. For $j\notin J$ the term $\lfloor\varphi^*-j/n\rfloor+1$ is $\ge0$, since $\varphi^*\ge0$ and $j\le n-1$. Hermite's identity $\sum_{j=0}^{n-1}\lfloor x-j/n\rfloor=\lfloor nx\rfloor-n+1$ (check 2) then gives
$$\sum_j|S_j|\le\sum_{j=0}^{n-1}\bigl(\lfloor\varphi^*-j/n\rfloor+1\bigr)=nD^*+j^*+1 .$$

*Equations.* We use two elementary sumset bounds in $\mathbb Z$ (check 3): $|iA|\ge i(|A|-1)+1$ for the $i$-fold sumset of a non-empty finite $A$, and $|B+m\{0,\dots,e\}|\ge|B|+e$, since the second set contains $B$ and the $e$ integers $\max B+m,\dots,\max B+em$. Taking $\alpha=i\cdot\mathbf e_{j^*}$, so that $W(\alpha)=ij^*$,
$$|X_i|\ \ge\ |iS_{j^*}+m\{0,\dots,\lfloor ij^*/n\rfloor\}|\ \ge\ iD^*+1+\lfloor ij^*/n\rfloor .$$
Summing, and using $\binom{k+1}2\ge n$ and $D^*\ge 0$,
$$\sum_{i=1}^k|X_i|\ \ge\ nD^*+k+\sum_{i=1}^k\Bigl\lfloor\frac{ij^*}n\Bigr\rfloor .$$
Since $ij^*/n$ has fractional part at most $(n-1)/n$,
$$\sum_{i=1}^k\Bigl\lfloor\frac{ij^*}n\Bigr\rfloor\ \ge\ \frac{j^*}{n}\binom{k+1}2-\frac{k(n-1)}n\ \ge\ j^*-k+\frac kn\ >\ j^*-k .$$
The left side is an integer, so it is at least $j^*-k+1$. Hence $\sum_i|X_i|\ge nD^*+j^*+1\ge\sum_j|S_j|$, and the data are not a certificate. $\square$

**Remark 4.4 (the gap refinement).** Lemma 2.3(2) shows that some $c_n$-exponents counted in $X_i$ cannot occur. One may replace $\{0,\dots,\lfloor W(\alpha)/n\rfloor\}$ by the admissible exponents $\{e: W(\alpha)-ne\in\{0\}\cup[k,\infty)\}$, which only lowers the count. We do not have a proof that Theorem 4.3 survives this refinement. An exhaustive search over $D_j\in\{-1,0,1\}$ for $(k,n)\in\{(2,3),(3,5),(3,6),(4,8),(4,10)\}$ finds no certificate (check 7). Random searches at $(n,k)=(15,5)$ and $(21,6)$ found none either; these are experiments, not proofs.

**Remark 4.5.** Theorem 4.3 is consistent with the sharpness of Tsen–Lang: over $\bar E(t)$ there are systems with $\sum d_i=N$ and no non-trivial zero, for instance norm forms of extensions of $\bar E(t)$. Theorem 4.3 shows that the special weight structure of the Tschirnhaus forms (Lemma 2.3(1)) does not let counting beat this borderline.

---

## 5. Lower strata: splitting along several excess coefficients

Let $k\le r-2$, so $q=r-k\ge2$. Put $E=\mathbb C(c_{k+1},\dots,c_{n-q})$, which has transcendence degree $\le n-q-k=\ell$. The *excess* coefficients are $c_{n-q+1},\dots,c_n$, of weights $n-q+1,\dots,n$.

**Definition 5.1.** For $W\ge 0$ let $N_q(W)$ be the number of monomials $\mu$ in the excess coefficients with weight $\le W$. A *splitting certificate* for $(n,r,k)$ is an integer $0\le s\le n-1$ with $s+1>\sum_{i=1}^kN_q(si)$.

**Proposition 5.2.** A splitting certificate settles the stratum $k$ at $(n,r)$.

*Proof.* Take $J=\{0,\dots,s\}$. By Lemma 2.3, $b_i=\sum_\mu\mu\, b_{i,\mu}$ with $b_{i,\mu}\in E[w]$ and $\mu$ ranging over excess monomials of weight $\le si$. There are fewer $\bar E$-forms $b_{i,\mu}$ than variables, so they have a common non-trivial zero over $\bar E\subseteq K$. $\square$

Taking the excess to be the top $q$ coefficients is optimal: replacing any excess weight by a smaller one can only increase $N_q$. With $s=k$ and $k^2-k\le n-r$ we get $N_q(ki)=1$ for all $i\le k$, which is Corollary 3.2. The converse holds in the range we checked.

**Proposition 5.3 (Proposition D; computer-verified).** For all $5\le r\le24$, $2\le k\le r-2$ and $r+1\le n$, a splitting certificate for $(n,r,k)$ exists if and only if $k^2-k\le n-r$.

*Verification.* For $k^2-k>n-r$ (only finitely many $n$ for each $k$), the script computes $N_q$ by a coin-change recursion and checks $\sum_iN_q(si)\ge s+1$ for every $0\le s\le n-1$ (check 8). Check 9 confirms that certificates exist at $n=k^2-k+r$. A scan up to $r\le 30$ (54,431 strata) also found no exception. That scan is not part of `verify.py`; it is the same function with a larger range. $\square$

The next statement is a rigorous form of the same barrier for Case-1-type arguments. It covers arguments in which the coefficient field of the restricted forms must have transcendence degree $\le\ell$, without splitting.

**Proposition 5.4 (monomial spans).** Let $c_{k+1},\dots,c_n$ be algebraically independent over $\mathbb C$ (the generic member of the stratum). Let $J\subseteq\mathbb Z_{\ge0}$ with $|J|\ge k+1$ and $k\max J\le n$. Then the field generated over $\mathbb C$ by the coefficients of $b_1,\dots,b_k$, restricted to $\operatorname{span}\{X^j:j\in J\}$, has transcendence degree $\ge k^2-k$. Hence a Case-1-type argument on such a span requires $k^2-k\le n-r$.

*Proof.* Let $p_m=\sum_ix_i^m$. The power sums $P_i=\sum_l T(x_l)^i$ and the $b_i$ generate the same coefficient field, by Newton's identities. The coefficient of $w^\alpha$ in $P_i$ is a multinomial coefficient times $p_{W(\alpha)}$. Hence the field contains $p_m$ for every $m\in kJ$, the $k$-fold sumset. Now $|kJ|\ge k(|J|-1)+1\ge k^2+1$, and at most $k+1$ elements of $kJ$ lie in $[0,k]$. So at least $k^2-k$ elements lie in $[k+1,n]$. For $k<m\le n$, Newton's identities give $p_m=-mc_m+(\text{polynomial in }c_k,\dots,c_{m-1})$. This triangular relation makes $p_{k+1},\dots,p_n$ algebraically independent. $\square$

**Remark 5.5 (obliteration).** The remaining tool for $q\ge2$ is the obliteration calculus of [GG25] over $K$ itself, used in [GG26, Case 2]. [GG26, Remark 1] reports that greedy obliteration gives only $f_0^{29}(1^6)\le78$ at $r=8$, $n=37$. Our memoised search over obliteration chains built from [GG25, Lemma 25, Cor. 34] (`oblit_dp.py`, informational) returned the same value $78$ at level $29$. At $r=8$, $n=29$ (level $21$), where at most $28$ would be needed, it returned values in the hundreds. These are upper bounds found by a heuristic search, not lower bounds on $f_0$.

---

## 6. The Calabi–Yau stratum

**Theorem 6.1 (Theorem E).** Let $(n,r)\in\{(15,6),(21,7)\}$ and $\ell=n-r$. Then $\mathrm{RD}(n)\le\ell$ if and only if the following holds.

> $(\mathrm{CY}_{n})$: for every field $K\supseteq\mathbb C$ closed at level $\ell$ and every irreducible $f=X^n+X^{n-r+1}+c_rX^{n-r}+\dots+c_n\in K[X]$ (stratum $r-1$, normalized), the Tschirnhaus forms $b_1,\dots,b_{r-1}$ of $f$ in $w_0,\dots,w_{n-1}$ have a common non-trivial zero in $K^n$.

*Proof.* "Only if": if $\mathrm{RD}(n)\le\ell$, then by (F1) no irreducible polynomial of degree $n>1$ exists over such $K$, so $(\mathrm{CY}_n)$ holds vacuously. The content is the converse. Assume $(\mathrm{CY}_n)$ and apply Lemma 2.2.

*Hypothesis on smaller degrees.* $\mathrm{RD}(m)\le\ell$ for $m<n$. Indeed $\mathrm{RD}(m)\le m-5$ for $m\ge9$ ($H(5)\le 9$) and $\mathrm{RD}(m)\le m-2-\lfloor\sqrt{m-2}\rfloor$ for $m\ge5$ [RS]. This gives $\mathrm{RD}(14)\le 9$ and $\mathrm{RD}(20)\le14$, and smaller $m$ are covered by the same bounds (check 13).

*Strata $k\le r-3$.* We have $k^2-k\le(r-3)(r-4)\le\ell$: $6\le9$ and $12\le14$. Corollary 3.2 applies.

*Stratum $k=r-2$.* Here $k^2-k>\ell$ ($12>9$, $20>14$), so we use [GG26, Lemma 2, Case 2]. This requires $f_0^\ell(1^{k})\le n-1$, where $f_0^\ell$ is the function of [GG25, Def. 10]: every intersection of type $1^k$ in $\mathbb P^N_K$ with $N\ge f_0^\ell(1^k)$ has a $K$-point. With $J=\{0,\dots,n-1\}$ this gives the zero. The chains of [GG26, proof of Thm. 1] apply verbatim at the lower levels (check 12):

* $r=6$, $\ell=9$: $f_0^9(1^4)=1+f_0^9(0,1,1,1)\le 1+2+f_0^9(2,1)=5+f_0^9(0,1)=6\le14$. This obliterates degree $3\cdot4=12$ with $\mathrm{RD}(12)\le7\le9$, then a quadric.
* $r=7$, $\ell=14$: $f_0^{14}(1^5)\le 8+f_0^{14}(0,3,1)\le12+f_0^{14}(0,3)\le15\le20$. This obliterates degree $4\cdot5=20$ with $\mathrm{RD}(20)\le14$, then degree $3$, then $2^3=8$ with $\mathrm{RD}(8)\le4$.

*Stratum $k=r-1$.* This is exactly $(\mathrm{CY}_n)$, after the normalization $c_{r-1}=1$ of §2.1.

So every stratum is settled and $\mathrm{RD}(n)\le\ell$. $\square$

**Geometry of the remaining stratum.** Over $\bar K$, the map $w\mapsto(T(x_i))_i$ identifies $Y_f:=V(b_1,\dots,b_{r-1})\subset\mathbb P^{n-1}$ with $X_{n,r-1}=V(e_1,\dots,e_{r-1})\subset\mathbb P^{n-1}$. This variety is smooth [RS], and $\sum_{i\le r-1}i=\binom r2=n$, so $\omega_{X}\cong\mathcal O_X$: for $(n,r)=(15,6)$ and $(21,7)$ it is a Calabi–Yau complete intersection of dimension $9$, respectively $14$. Hence:

1. $Y_f$ is not uniruled, so Theorem A(b) and Graber–Harris–Starr do not apply.
2. $Y_f$ is defined over $\mathbb C(c_r,\dots,c_n)$, of transcendence degree $\ell+1$, and its degrees sum exactly to the number of variables. This is the borderline of Tsen–Lang (Theorem A(a) with $m=1$).
3. By Theorem C, no weighted Tsen certificate exists for $(n,r-1)$.
4. Obliteration over $K$ would need $f_0^\ell(1^{r-1})\le n-1$. For $r=6$ that means $f_0^9(1^5)\le14$, but our heuristic search over obliteration chains found nothing below $31$ (informational).

Thus Theorem E shows that improving the Fano bound for $r=6$ (respectively $7$) at $n=\binom r2$ requires finding level-$\ell$ points on a one-parameter family of twisted Calabi–Yau complete intersections. Every method used in [RS, GG26] fails exactly there.

**Remark 6.2.** The same argument shows, for every $r\ge6$, that $\mathrm{RD}(\binom r2)\le\binom r2-r$ follows from three inputs: $(\mathrm{CY}_{\binom r2})$, the bound $\mathrm{RD}(m)\le\binom r2-r$ for all $m<\binom r2$, and the settlement of the strata $k\le r-2$ at $n=\binom r2$. For $r\ge8$, however, the strata $k\le r-2$ are already open at $n=\binom r2+1$ (§7).

---

## 7. The picture for $6\le r\le 13$

At $n=\binom r2+1$ the top stratum is settled (Corollary 3.3), and the strata with $k^2-k\le n-r$ are settled by Corollary 3.2. The table lists the strata that remain. These are exactly the strata for which Proposition 5.3 shows that coefficient splitting fails.

| $r$ | $(r-2)^2+2$ [RS] | Fano $\binom r2+1$ | $\ell=n-r$ | open strata $k$ at $n=\binom r2+1$ | status |
|---|---|---|---|---|---|
| 6 | 18 | 16 | 10 | 4 | settled by obliteration [GG26] |
| 7 | 27 | 22 | 15 | 5 | settled by obliteration [GG26] |
| 8 | 38 | 29 | 21 | 6 | open |
| 9 | 51 | 37 | 28 | 6, 7 | open |
| 10 | 66 | 46 | 36 | 7, 8 | open |
| 11 | 83 | 56 | 45 | 8, 9 | open |
| 12 | 102 | 67 | 55 | 8, 9, 10 | open |
| 13 | 123 | 79 | 66 | 9, 10, 11 | open |

So two different problems block the two possible improvements:
* **below the Fano bound** ($r=6,7$): the Calabi–Yau top stratum (Theorem E), which counting cannot settle (Theorem C);
* **reaching the Fano bound** ($r\ge8$): strata of excess $q\ge2$, whose coefficient fields have transcendence degree $\ell+q$. Splitting fails there (Proposition 5.3), Tsen–Lang needs $n>\sum i^q$ (Remark 3.4), and obliteration as in [GG26] does not reach (Remark 5.5).

---

## 8. Computations

The supplement contains `counting.py` (Models 1 and 2), `gapmodel.py` (Remark 4.4), `symbolic.py` (Lemma 2.3 and the boundary structure below), `strata.py` (input bounds, obliteration chains, stratum bookkeeping), `oblit_dp.py` (informational search) and `verify.py`. Running `python3 verify.py` (requires `sympy`; about two minutes) performs 14 checks and prints PASS/FAIL for each:

1. the inequality $k+\sum_{i\le k}\lfloor ij/n\rfloor\ge j+1$ for $k\le60$, $n\le\binom{k+1}2$, all $j<n$ (proved in Theorem 4.3);
2. Hermite's identity (random rational tests);
3. the sumset lemmas of Theorem 4.3 and Proposition 5.4;
4. with constant $w_j$, slack $=n-\binom{k+1}2$ exactly (sharpness in Theorem C);
5. exhaustive Model-1 search (supports $\subseteq\{0,1,2\}$, $m\le3$) for $(n,k)\in\{(3,2),(5,3),(6,3)\}$;
6. random Model-1 search at $(15,5)$ and $(21,6)$;
7. exhaustive gap-refined search (Remark 4.4);
8. Proposition 5.3 for $r\le24$;
9. existence of splitting certificates on the Case 1 boundary;
10. Lemma 2.3 (1)–(3) symbolically for $n=6,7$;
11. at $n=k^2+1$, $s=k$ ($k\le4$): $c_n$ does not occur, and $c_{n-1}$ occurs in $b_1,\dots,b_k$ only in the coefficient of $w_k^k$ in $b_k$, with $\partial/\partial c_{n-1}$ of that coefficient equal to $\pm k$;
12. the obliteration chains used in §6 and in [GG26];
13. the stratum bookkeeping of Theorem E;
14. the input bounds on $\mathrm{RD}$.

Check 11 describes the [RS] threshold $n=(r-2)^2+1$, $k=r-2$: the Case 1 system acquires exactly one extra $\bar E$-form, a pure power $w_k^k$, so splitting has slack exactly $0$. This is the lower-strata analogue of the borderline in Theorem C.

---

## 9. Limitations and open questions

* **No new value of $H(r)$.** We did not find a proof of $\mathrm{RD}(15)\le9$, of $\mathrm{RD}(21)\le14$, or of the Fano bound for any $r\ge8$. The positive statements here (Theorem A, Corollaries 3.2–3.3, Theorem B) re-prove known bounds more conceptually.
* **Scope of the barriers.** Theorem C concerns the explicit certificate class of Definition 4.1 with the standard degree bound of Lemma 2.3(1). Proposition 5.3 concerns constant splitting and is verified only for $r\le24$; a general proof is open. Neither statement rules out other arguments (non-monomial subspaces of $K[X]/(f)$, finer structure of the forms, or geometric input on Calabi–Yau families). Remark 4.4 and the obliteration numbers are experiments.
* **Question 1.** Does $(\mathrm{CY}_{15})$ hold, i.e. is $\mathrm{RD}(15)\le9$? Equivalently, does the one-parameter family of twisted Calabi–Yau ninefolds $Y_f\subset\mathbb P^{14}$ have points over every field closed at level $9$? A natural first step is to look for multisections of small degree, or of small resolvent degree, of the family $Y_f\to\operatorname{Spec}\mathbb C(c_6,\dots,c_{15})$.
* **Question 2.** For $q\ge2$, is there an analogue of Theorem A that uses the full level-$\ell$ closure? For instance, is the field $K$ in Theorem A "$C_1$ relative to the excess coefficients" for the special systems $b_1,\dots,b_k$? A positive answer for $q=2$ would give $H(8)\le 29$.
* **Question 3.** Does the barrier of Theorem C persist under the gap refinement (Remark 4.4) for all $(n,k)$?

---

## References

[Ca] F. Campana, *Connexité rationnelle des variétés de Fano*, Ann. Sci. École Norm. Sup. (4) 25 (1992), 539–545.

[dJS] A. J. de Jong and J. Starr, *Every rationally connected variety over the function field of a curve has a rational point*, Amer. J. Math. 125 (2003), 567–580.

[FW] B. Farb and J. Wolfson, *Resolvent degree, Hilbert's 13th problem and geometry*, Enseign. Math. 65 (2019), 303–376.

[GG25] C. Gómez-Gonzáles, *Special points on intersections of hypersurfaces*, Transform. Groups, to appear; arXiv:2510.10272.

[GG26] C. Gómez-Gonzáles, *Improved upper bounds on H(6) and H(7)*, preprint, arXiv:2612.29732 (2026).

[GSW] C. Gómez-Gonzáles, A. J. Sutherland and J. Wolfson, *Generalized versality, special points, and resolvent degree for the sporadic groups*, J. Algebra 647 (2024), 758–793.

[GHS] T. Graber, J. Harris and J. Starr, *Families of rationally connected varieties*, J. Amer. Math. Soc. 16 (2003), 57–67.

[Gr] M. J. Greenberg, *Lectures on Forms in Many Variables*, W. A. Benjamin, New York, 1969.

[Heb] C. Heberle, *Removal of 5 terms from a degree 21 polynomial*, preprint, arXiv:2112.08586 (2021).

[KMM] J. Kollár, Y. Miyaoka and S. Mori, *Rationally connected varieties*, J. Algebraic Geom. 1 (1992), 429–448.

[La] S. Lang, *On quasi algebraic closure*, Ann. of Math. (2) 55 (1952), 373–390.

[Na] M. Nagata, *Note on a paper of Lang concerning quasi algebraic closure*, Mem. Coll. Sci. Univ. Kyoto Ser. A Math. 30 (1957), 237–241.

[Rei25] Z. Reichstein, *Hilbert's 13th problem for algebraic groups*, Enseign. Math. 71 (2025), 139–192.

[RS] Z. Reichstein and F. Scavia, *The resolvent degree of the general polynomial of degree $n$ is at most $n-\sqrt n$*, preprint, arXiv:2612.01424 (2026).

[Sut] A. J. Sutherland, *Upper bounds on resolvent degree and its growth rate*, preprint, arXiv:2107.08139 (2021).

[Ts] C. Tsen, *Divisionsalgebren über Funktionenkörpern*, Nachr. Ges. Wiss. Göttingen (1933), 335–339.

[Wol] J. Wolfson, *Tschirnhaus transformations after Hilbert*, Enseign. Math. 66 (2020), 489–540.
