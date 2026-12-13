# Linear subspaces of the singular locus and the exact determinantal complexity of sums of products of two quadrics

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This preprint was written by an AI system (Claude, Anthropic), operated by Juan Ospina. It has not yet been vetted by human experts. Every statement is marked as proved here, known (with a reference), or computed. All computations can be reproduced with the scripts in the supplement (`verify.py`, `independent/*.m2`).

---

## Abstract

Ju (arXiv:2612.16495) proved that a form $f$ of degree $d\ge4$ whose singular locus has codimension $c>4$ satisfies $\mathrm{dc}(f)\ge 1+\min_k\{k+\operatorname{codim}H_{2k}(f)\}$, where $H_{2k}(f)$ is the part of $\operatorname{Sing}(f)$ on which the Hessian has rank at most $2k$. Ju also showed that this bound never exceeds $\lceil 3c/2\rceil+1$. We observe that the variety in Ju's proof is always a linear subspace of $\operatorname{Sing}(f)$. This yields $\mathrm{dc}(f)\ge 1+\lceil\kappa(f)\rceil$, where $\kappa(f)$ is the minimum of $\operatorname{codim}V+\tfrac12\max_{p\in V}\operatorname{rank}H_f(p)$ over linear subspaces $V\subseteq\operatorname{Sing}(f)$. The invariant $\kappa$ is additive over sums in disjoint variables, and the $3c/2$ ceiling does not apply to it. We compute $\kappa$ exactly for a product of two nondegenerate quadrics and match it with a layered branching-program construction. As a result, for $r\ge3$ and $a\ge1$, $\mathrm{dc}\big(\sum_{i=1}^r(\sum_{j=1}^a x_{ij}x'_{ij})(\sum_{j=1}^a y_{ij}y'_{ij})\big)=(2a+1)r+1$. The case $a=1$ is Ju's $\mathrm{dc}(F_{r,4})=3r+1$. For $a\ge2$ this exact value is larger than every bound available from Alper-Bogart-Velasco ($2r+1$), from Ju's Hessian-rank-loci method ($\le 3r+1$), or from Mignon-Ressayre ($\le 2ar$). We also prove $\mathrm{dc}(\sum_{i=1}^r\mathrm{Det}_4(X_i))\ge 10r+1$ for $r\ge2$. On the negative side, the method gives exactly $3r+1$ for $F_{r,d}$ with $d\ge5$ and at most $16$ for $\mathrm{Perm}_5$, so Ju's Questions 1.7 and 1.8 remain open. All dimension counts, Hessian ranks and determinantal representations are verified by exact computation in Macaulay2 and sympy.

---

## 1. Introduction

### 1.1 Context

For a polynomial $f\in\mathbb C[x_1,\dots,x_N]$, the determinantal complexity $\mathrm{dc}(f)$ is the least $n$ such that $f=\det(M_0+\sum_i x_iM_i)$ with $M_i\in\mathbb C^{n\times n}$. We follow the conventions of [1]. Forms are concise, and $\operatorname{Sing}(f)=\{p:\nabla f(p)=0\}\subseteq\mathbb C^N$ is regarded as an affine cone. Codimensions are taken in $\mathbb C^N$. $H_f(p)$ is the Hessian matrix.

Two classical lower bounds are relevant here.

* **Alper–Bogart–Velasco (ABV) [2].** If $d\ge3$ and $c=\operatorname{codim}\operatorname{Sing}(f)>4$, then $\mathrm{dc}(f)\ge c+1$.
* **Mignon–Ressayre (MR) [3], extended to border complexity by Landsberg–Manivel–Ressayre [4].** $\mathrm{dc}(f)\ge\max_{p\in V(f)}\lceil\operatorname{rank}H_f(p)/2\rceil$. In particular this bound is at most $\lceil N/2\rceil$.

Ju [1] developed two refinements. The second one ([1, Thm 1.4]) is as follows. Let $H_{2k}(f)=\{p\in\operatorname{Sing}(f):\operatorname{rank}H_f(p)\le 2k\}$. If $d\ge4$ and $c>4$, then
$$\mathrm{dc}(f)\ \ge\ B(f):=1+\min_{k\ge0}\{k+\operatorname{codim}H_{2k}(f)\}. \tag{1.1}$$
Ju applied (1.1) to $F_{r,d}=\sum_{i=1}^r\prod_{j=1}^d x_{ij}$, obtaining $\mathrm{dc}(F_{r,d})\ge 3r+1$ for $d\ge4$ and hence $\mathrm{dc}(F_{r,4})=3r+1$ [1, Thm 1.5]. He also proved a **barrier** [1, Prop. 4.9]:
$$B(f)\le\min\{N+1,\ \lceil 3c/2\rceil+1\}. \tag{1.2}$$
So the method can never certify more than about $1.5$ times the ABV bound.

### 1.2 Results

**Theorem A (linear refinement; proved in §3).** Let $f\in\mathbb C[x_1,\dots,x_N]_d$ with $d\ge4$ and $\operatorname{codim}\operatorname{Sing}(f)>4$. For a linear subspace $V\subseteq\mathbb C^N$ put $\rho_V:=\max_{p\in V}\operatorname{rank}H_f(p)$, and set
$$\kappa(f):=\min\Big\{\operatorname{codim}V+\tfrac12\rho_V\ :\ V\subseteq\operatorname{Sing}(f)\ \text{a linear subspace}\Big\}\in\tfrac12\mathbb Z_{\ge0}.$$
Then
$$\mathrm{dc}(f)\ \ge\ 1+\lceil\kappa(f)\rceil .$$
In particular $\mathrm{dc}(f)\ge 1+\ell(f)$, where $\ell(f)$ is the least codimension of a linear subspace contained in $\operatorname{Sing}(f)$.

Theorem A is never weaker than (1.1). If $V\subseteq\operatorname{Sing}(f)$ is linear with $\rho_V\le 2k$, then $V\subseteq H_{2k}(f)$, so $\operatorname{codim}V\ge\operatorname{codim}H_{2k}(f)$. The proof is Ju's proof. The only new input is that the variety $V(I)$ produced there is cut out by linear forms, and that Ju's last step, which passes from $V(I)$ to the possibly non-linear and much larger variety $H_{2k}(f)$, can be skipped. This small change matters for two reasons. First, $\kappa$ is **additive** over sums in disjoint variables (Lemma 5.1). Second, (1.2) does not hold for $\kappa$. The analogue for $\kappa$ is $\kappa(f)\le\min\{N,\tfrac32\ell(f)\}$ (Proposition 7.1), and $\ell(f)$ can be much larger than $c$ when $\operatorname{Sing}(f)$ has non-linear components.

**Theorem B (exact values; proved in §5).** Let $r\ge3$. For $i=1,\dots,r$ let $q_i$ and $q_i'$ be nondegenerate quadratic forms in $\rho_i\ge2$ and $\rho_i'\ge2$ variables, respectively, with all $2r$ groups of variables disjoint. Put $G=\sum_{i=1}^r q_i q_i'$, $a_i=\lceil\rho_i/2\rceil$, $a_i'=\lceil\rho_i'/2\rceil$ and
$$\kappa_i=\min\{a_i+a_i'+1,\ \tfrac32\rho_i,\ \tfrac32\rho_i'\}.$$
Then
$$1+\Big\lceil\sum_{i=1}^r\kappa_i\Big\rceil\ \le\ \mathrm{dc}(G)\ \le\ 1+\sum_{i=1}^r(a_i+a_i'+1).$$
In particular, if $a_i+a_i'+1\le\frac32\min(\rho_i,\rho_i')$ for every $i$, then $\mathrm{dc}(G)=1+\sum_i(a_i+a_i'+1)$.

**Corollary B′.** For $r\ge3$ and $a\ge1$, let
$$G_{r,a}=\sum_{i=1}^r\Big(\sum_{j=1}^a x_{ij}x_{ij}'\Big)\Big(\sum_{j=1}^a y_{ij}y_{ij}'\Big)\in\mathbb C[4ar\text{ variables}]_4 .$$
Then $\mathrm{dc}(G_{r,a})=(2a+1)r+1$. For $a=1$, $G_{r,1}=F_{r,4}$, and this recovers [1, Thm 1.5(iv)].

For $a\ge2$ we compare with the general lower-bound methods (§5.3). $\operatorname{codim}\operatorname{Sing}(G_{r,a})=2r$, so ABV gives $2r+1$. By (1.2), Ju's bound $B(G_{r,a})\le 3r+1$. The MR/LMR bound is at most $N/2=2ar$, and exactly $2ar$ by check C4. The true value $(2a+1)r+1$ is larger than all three. Moreover $\mathrm{dc}(G_{r,a})/\operatorname{codim}\operatorname{Sing}(G_{r,a})\to a+\frac12$, so no bound of the form "constant $\times$ codim Sing" can be sharp in general.

**Proposition C (sums of determinants; §6).** For $r\ge2$ and $s\ge4$,
$$2r(s+1)+1\ \le\ \mathrm{dc}\Big(\sum_{i=1}^r\mathrm{Det}_s(X_i)\Big)\ \le\ (2^s-2)r+1 .$$
For $s=4$ this gives $10r+1\le\mathrm{dc}\le 14r+1$. For comparison, ABV gives $4r+1$, Ju's method gives at most $6r+1$, and MR/LMR gives at most $8r$.

**Negative findings (§7, proved).**

1. For $F_{r,d}$ with $d\ge5$, $\kappa(F_{r,d})=3r$, so Theorem A gives exactly Ju's $3r+1$. Theorem A does not answer [1, Question 1.7].
2. For $\mathrm{Perm}_m$, $\kappa(\mathrm{Perm}_m)\le 3m$. For $m=5$, Theorem A certifies at most $16$, the same as Ju's ceiling. It does not improve on [1, Question 1.8].

### 1.3 What is new compared with [1]

Theorem A is a modest strengthening of Ju's argument, and we present it as such. The substantive new content is the following.

* The additivity of $\kappa$ (Lemma 5.1).
* The complete computation of $\kappa$ for a product of two quadrics (Proposition 5.3) and for $\mathrm{Det}_s$ (Lemma 6.2).
* The layered upper-bound construction (Lemma 4.1), which matches these values.

Together these give the first family of exact determinantal complexities beyond the reach of every Hessian-type method in [1, 2, 3, 4]. They also show that the barrier (1.2) is a feature of passing to non-linear Hessian loci and not of the normal-form argument itself.

---

## 2. Preliminaries

**Normal form (known).** Let $f$ be homogeneous of degree $d\ge2$ with $\operatorname{codim}\operatorname{Sing}(f)>4$, and let $M$ be an $n\times n$ determinantal representation of $f$. Then $M(p)$ has rank $\ge n-1$ for every $p\in\mathbb C^N$, and in particular $\operatorname{rank}M(0)=n-1$ [2, Prop. 1], [1, Lemma 4.2]. After multiplying by constant invertible matrices and rescaling, we may write
$$M=\begin{pmatrix}0&b\\ c&I_{n-1}-D\end{pmatrix}, \tag{2.1}$$
where $b$ is a row, $c$ is a column, and $D$ is a square matrix of homogeneous linear forms [1, proof of Thm 1.4]. If $d\ge4$, then
$$b\cdot c\equiv0\quad\text{and}\quad bDc\equiv0, \tag{2.2}$$
by [5, proof of Thm 3.1], [1, Lemma 4.3], which give more generally $bD^jc\equiv0$ for $0\le j\le d-3$.

**Isotropic subspaces (known).** If $q$ is a nondegenerate quadratic form on $\mathbb C^\rho$ and $L$ is a linear subspace with $q|_L\equiv0$, then polarization gives $L\subseteq L^{\perp}$, so $\dim L\le\lfloor\rho/2\rfloor$. Equivalently, $\operatorname{codim}L\ge\lceil\rho/2\rceil$.

**Flanders' theorem (known [6]; see also [7]).** A linear subspace of $\mathbb C^{s\times s}$ in which every matrix has rank $\le t$ has dimension $\le st$.

---

## 3. Proof of Theorem A

The argument is Ju's proof of [1, Thm 1.4], stopped one step earlier. We give it in full because its conclusion is a different statement.

*Proof.* Let $n=\mathrm{dc}(f)$ and write $M$ in the normal form (2.1). Let $I\subseteq\mathbb C[x]$ be the ideal generated by the $2(n-1)$ linear forms in $b$ and $c$, and let $V:=V(I)=\ker\varphi$, where $\varphi(x)=(b(x),c(x))\in\mathbb C^{n-1}\times\mathbb C^{n-1}$. Then **$V$ is a linear subspace of $\mathbb C^N$**, and $\operatorname{codim}V=\dim\operatorname{Im}\varphi$.

*Step 1: $V\subseteq\operatorname{Sing}(f)$.* Every term of the Leibniz expansion of $\det M$ contains one entry from the first row and one from the first column. The $(1,1)$ entry is $0$, so every term is a product of an entry of $b$, an entry of $c$, and other factors. Hence $f\in I^2$ and $\nabla f\in I$, which gives $V\subseteq\operatorname{Sing}(f)$.

*Step 2: for every $p\in V$, $\operatorname{rank}H_f(p)\le 2(n-1-\operatorname{codim}V)$.* Fix $p\in V$ and put $J=I_{n-1}-D(p)$. Since $M(p)=\operatorname{diag}(0,J)$ has rank $\ge n-1$, $J$ is invertible. Since $b(p)=c(p)=0$ and $\det\begin{psmallmatrix}0&\beta\\ \gamma&A\end{psmallmatrix}=-\beta\,\operatorname{adj}(A)\,\gamma$, we get
$$f(p+tx)=-t^2\,b(x)\,\operatorname{adj}\big(J-tD(x)\big)\,c(x).$$
Comparing $t^2$-coefficients gives $\tfrac12H_f(p)(x,x)=-\det J\cdot b(x)J^{-1}c(x)$. So $\operatorname{rank}H_f(p)$ is the rank of the quadratic form $x\mapsto b(x)J^{-1}c(x)$.

Consider the quadratic form on $\mathbb C^{n-1}\times\mathbb C^{n-1}\times\mathbb C^N$
$$Q(u,v,x)=uJv+b(x)v+uc(x).$$
The substitution $u'=u+b(x)J^{-1}$, $v'=v+J^{-1}c(x)$ gives $Q=u'Jv'-b(x)J^{-1}c(x)$, so
$$\operatorname{rank}Q=2(n-1)+\operatorname{rank}H_f(p).$$

On the other hand, $Q$ vanishes on $L:=\operatorname{Im}\varphi\times\mathbb C^N$. Indeed,
$$Q(b(y),c(y),x)=b(y)Jc(y)+b(x)c(y)+b(y)c(x).$$
The last two terms cancel by polarizing $b\cdot c\equiv0$. For the first term, $b(y)Jc(y)=b(y)c(y)-b(y)D(p)c(y)$, and $b(y)D(p)c(y)=0$: this is the coefficient of $s$ in $b(y+sp)D(y+sp)c(y+sp)=b(y)D(y+sp)c(y)\equiv0$, which vanishes by (2.2) because $b(p)=c(p)=0$.

A quadratic form vanishing on a subspace $L$ of codimension $e$ has rank $\le 2e$. Here $e=2(n-1)-\dim\operatorname{Im}\varphi=2(n-1)-\operatorname{codim}V$. Combining with the rank formula,
$$2(n-1)+\operatorname{rank}H_f(p)\le 4(n-1)-2\operatorname{codim}V .$$

*Conclusion.* By Steps 1 and 2, $V$ is a linear subspace of $\operatorname{Sing}(f)$ with $n-1\ge\operatorname{codim}V+\tfrac12\rho_V\ge\kappa(f)$. Since $n-1$ is an integer, $n\ge1+\lceil\kappa(f)\rceil$. The last statement of the theorem follows from $\rho_V\ge0$. $\square$

**Remark 3.1.** For $p\in V\subseteq\operatorname{Sing}(f)$ with $V$ linear, differentiating $\nabla f\equiv0$ along $V$ gives $H_f(p)V=0$, so $\rho_V\le\operatorname{codim}V$. Hence $\operatorname{codim}V+\frac12\rho_V\le\frac32\operatorname{codim}V$. This is the source of the barrier in Proposition 7.1.

---

## 4. A matching upper-bound construction

**Lemma 4.1 (known in essence; cf. [8], [1, Lemma 4.5]).** Let $f_1,\dots,f_r$ be forms of degree $d\ge2$ in pairwise disjoint sets of variables. Suppose each $f_i$ is computed by a homogeneous layered algebraic branching program $\Gamma_i$ with $w_i$ internal vertices, in which every source-to-sink path has exactly $d$ edges labelled by linear forms. Then
$$\mathrm{dc}\Big(\sum_i f_i\Big)\le 1+\sum_i w_i .$$

*Proof.* Identify all sources and sinks with a single index $0$, and order the $m=\sum w_i$ internal vertices by layer. Let $b_v$ be the label of the edge source$\to v$, $c_v$ the label of $v\to$sink, and $D_{uv}$ the label of $u\to v$ (zero if there is no such edge). Then $D$ is strictly upper triangular. For
$$M=\begin{pmatrix}0&-b\\ c^{T}&I_m-D\end{pmatrix}$$
the Schur complement gives
$$\det M=\det(I-D)\cdot b(I-D)^{-1}c^T=\sum_{k\ge0}bD^kc^T .$$
Here $bD^kc^T$ is the sum of the weights of all source-to-sink paths with $k+2$ edges. Only $k=d-2$ contributes, and it gives $\sum_if_i$. $\square$

For a nondegenerate quadric of rank $\rho$, write $q=\sum_{j=1}^{\lfloor\rho/2\rfloor}x_{2j-1}x_{2j}$, plus $x_\rho^2$ if $\rho$ is odd. This is a sum of $a=\lceil\rho/2\rceil$ products of two linear forms. The ABP for $q\,q'$ has three internal layers of widths $a$, $1$ and $a'$:
$$\text{source}\xrightarrow{x_{2j-1}}u_j\xrightarrow{x_{2j}}\text{mid}\xrightarrow{y_{2k-1}}w_k\xrightarrow{y_{2k}}\text{sink}.$$
So $q\,q'$ has $w=a+a'+1$ internal vertices, and Lemma 4.1 gives the upper bound in Theorem B. The resulting matrices are checked symbolically in Macaulay2 and at random points (checks C1, C10).

---

## 5. Sums of products of two quadrics

### 5.1 Additivity

**Lemma 5.1 (additivity of $\kappa$; new).** Let $f=\sum_{i=1}^r f_i$, where the $f_i$ are forms of the same degree $d\ge3$ in pairwise disjoint groups of variables $z^{(i)}\in\mathbb C^{N_i}$. Put $\Sigma_i=\{\nabla f_i=0\}\subseteq\mathbb C^{N_i}$ and define $\kappa(f_i)$ by the same formula as $\kappa$, with $V$ ranging over linear subspaces of $\Sigma_i$. Then $\operatorname{Sing}(f)=\prod_i\Sigma_i$ and $\kappa(f)=\sum_i\kappa(f_i)$.

*Proof.* We have $\nabla f=(\nabla f_1,\dots,\nabla f_r)$, and by Euler's formula $f=0$ on $\{\nabla f=0\}$. This gives the product decomposition.

For "$\ge$": let $V\subseteq\operatorname{Sing}(f)$ be linear and let $\pi_i$ be the coordinate projections. Each $V_i:=\pi_i(V)$ is a linear subspace of $\Sigma_i$. Since $V\subseteq\prod V_i$, we have $\operatorname{codim}V\ge\sum\operatorname{codim}V_i$. Since $H_f$ is block diagonal, $\operatorname{rank}H_f(p)=\sum_i\operatorname{rank}H_{f_i}(p_i)$. The set where $\operatorname{rank}H_{f_i}$ attains its maximum on $V_i$ is dense and open in $V_i$. Its preimage in the irreducible space $V$ is open and nonempty, and the intersection of finitely many such preimages is nonempty, so $\rho_V=\sum_i\rho_{V_i}$.

For "$\le$": take $V=\prod V_i$ with each $V_i$ optimal. $\square$

The same argument, ignoring Hessians, shows that $\ell(f)=\sum_i\ell(f_i)$. Here $\ell$ is the least codimension of a linear subspace of $\operatorname{Sing}$ (respectively of $\Sigma_i$).

Hence, under the hypotheses of Theorem A, $\mathrm{dc}(\sum f_i)\ge 1+\lceil\sum_i\kappa(f_i)\rceil$. The hypothesis $\operatorname{codim}\operatorname{Sing}(f)=\sum_i\operatorname{codim}\Sigma_i>4$ can hold even when no single summand satisfies it.

### 5.2 One block: $g=q(x)\,q'(y)$

Let $q$ and $q'$ be nondegenerate quadrics on $\mathbb C^{\rho}$ and $\mathbb C^{\rho'}$, with $\rho,\rho'\ge2$. Put $a=\lceil\rho/2\rceil$ and $a'=\lceil\rho'/2\rceil$.

**Lemma 5.2 (singular locus and Hessian ranks).**

(i) $\Sigma(g):=\{\nabla g=0\}=\big(V(q)\times V(q')\big)\cup\big(\{0\}\times\mathbb C^{\rho'}\big)\cup\big(\mathbb C^{\rho}\times\{0\}\big)$, which has codimension $2$.

(ii) If $q(x)=q'(y)=0$ with $x\neq0$ and $y\ne0$, then $\operatorname{rank}H_g(x,y)=2$.

(iii) $\operatorname{rank}H_g(0,y)=\rho$ if $q'(y)\neq0$, and $\operatorname{rank}H_g(0,y)=0$ if $q'(y)=0$. The symmetric statement holds for $(x,0)$.

*Proof.* We have $\nabla g=(q'(y)\nabla q(x),\,q(x)\nabla q'(y))$, and $\nabla q(x)=0$ if and only if $x=0$. This gives (i). Next,
$$H_g=\begin{pmatrix}q'(y)H_q&\nabla q(x)\nabla q'(y)^T\\ \nabla q'(y)\nabla q(x)^T&q(x)H_{q'}\end{pmatrix}.$$
In case (ii) only the two off-diagonal rank-one blocks survive, and they are nonzero, so the rank is $2$. In case (iii) only $q'(y)H_q$ survives. $\square$

The Macaulay2 primary decompositions for $(\rho,\rho')\in\{(2,2),(3,3),(4,4),(4,2),(6,4),(5,5)\}$ agree with (i) (check C9). The ranks in (ii) and (iii) are confirmed at random points (check C2).

**Proposition 5.3 ($\kappa$ of one block; new).**
$$\kappa(q\,q')=\min\{a+a'+1,\ \tfrac32\rho,\ \tfrac32\rho'\}.$$

*Proof.* "$\le$": the following linear subspaces realise the three values.

* $W=L\times L'$ with $L,L'$ maximal isotropic. Then $\operatorname{codim}W=a+a'$ and the generic rank is $2$, so the cost is $a+a'+1$.
* $W=\{0\}\times\mathbb C^{\rho'}$. Then $\operatorname{codim}W=\rho$ and the generic rank is $\rho$, so the cost is $\frac32\rho$.
* $W=\mathbb C^\rho\times\{0\}$, by symmetry, with cost $\frac32\rho'$.

"$\ge$": let $W\subseteq\Sigma(g)$ be linear. Since $W$ is irreducible, it lies in one of the three pieces of Lemma 5.2(i).

(A) $W\subseteq V(q)\times V(q')$, and both projections $\pi_xW$, $\pi_yW$ are nonzero. These projections are isotropic, so $\operatorname{codim}W\ge a+a'$. A generic point of $W$ has $x\ne0$ and $y\ne0$, so $\rho_W=2$ by Lemma 5.2(ii). The cost is $\ge a+a'+1$.

(B) $W\subseteq\{0\}\times\mathbb C^{\rho'}$. This also covers the case $\pi_xW=0$ in (A). There are two sub-cases.
  * If $\pi_yW\not\subseteq V(q')$, then $\rho_W=\rho$ and the cost is $\ge\rho+\rho/2$.
  * If $\pi_yW\subseteq V(q')$, then $\operatorname{codim}W\ge\rho+a'$ and $\rho_W=0$, so the cost is $\ge\rho+a'\ge a+a'+1$, because $\rho-a=\lfloor\rho/2\rfloor\ge1$.

(C) $W\subseteq\mathbb C^\rho\times\{0\}$: symmetric to (B). $\square$

### 5.3 Proof of Theorem B and comparison

*Proof of Theorem B.* By Lemma 5.1, $\operatorname{codim}\operatorname{Sing}(G)=\sum_i\operatorname{codim}\Sigma(q_iq_i')=2r>4$ for $r\ge3$. This is confirmed in Macaulay2 for $r=3$ and $(\rho,\rho')\in\{(2,2),(3,3),(4,4)\}$ (check C9). $G$ has degree $4$ and is concise. Theorem A, Lemma 5.1 and Proposition 5.3 give the lower bound. Lemma 4.1 gives the upper bound. $\square$

*Proof of Corollary B′.* Take $\rho_i=\rho_i'=2a$. Then $a+a+1=2a+1\le 3a=\frac32\rho_i$. $\square$

Further exact cases include $(\rho,\rho')=(6,4)$, for which $\kappa=6$ and $\mathrm{dc}=6r+1$. More generally, $(\rho,\rho')=(2a,2a')$ is exact whenever $a+a'+1\le 3\min(a,a')$. A non-exact case is $(3,3)$, where $\kappa=9/2$ and the bounds are $\lceil 9r/2\rceil+1\le\mathrm{dc}\le 5r+1$.

**Table 1.** Lower bounds for $G_{r,a}$, where $N=4ar$ and $\operatorname{codim}\operatorname{Sing}=2r$.

| method | bound for $G_{r,a}$ | $r=3,a=2$ | $r=3,a=3$ | $r=5,a=4$ |
|---|---|---|---|---|
| ABV [2] | $2r+1$ | 7 | 7 | 11 |
| Ju, Thm 1.4 [1] (via (1.2)) | $\le 3r+1$ | $\le10$ | $\le10$ | $\le16$ |
| MR/LMR [3,4] ($\le N/2$) | $\le 2ar$ | $\le12$ | $\le18$ | $\le40$ |
| Theorem A, linear part only: $1+\ell$ | $2ar+1$ | 13 | 19 | 41 |
| **Theorem A = exact value (Cor. B′)** | $(2a+1)r+1$ | **16** | **22** | **46** |

Check C4 confirms that $H_G$ has full rank $N$ at a point of $V(G)$, so the MR/LMR bound for $G_{r,a}$ is exactly $2ar$. Check C3 confirms that the inequality of Theorem A is an equality on the explicit representation of Lemma 4.1. There, $V(I)$ is the product of maximal isotropic subspaces, with codimension $\sum(a_i+a_i')$ and Hessian rank $2r$. In this sense the normal-form argument is sharp for this family.

---

## 6. Sums of determinants

**Lemma 6.1 (known/elementary).** For $s\ge3$, $\operatorname{Sing}(\mathrm{Det}_s)=\{\operatorname{rank}\le s-2\}$, which has codimension $4$. The rank of $H_{\mathrm{Det}_s}(X)$ is:

* $4$ if $\operatorname{rank}X=s-2$;
* $0$ if $\operatorname{rank}X\le s-3$;
* $2s$ if $\operatorname{rank}X=s-1$ [3];
* $s^2$ if $X$ is invertible.

*Proof of the two singular cases.* Write $X=P\operatorname{diag}(I_{s-2},0_2)Q$ with $P,Q$ invertible. Then $\det(X+E)=\det P\det Q\det(\operatorname{diag}(I,0)+E')$, where $E'=P^{-1}EQ^{-1}$. Its quadratic part is $\det P\det Q\cdot\det(E'_{22})$, where $E'_{22}$ is the lower-right $2\times2$ block of $E'$. The form $\det$ on $2\times2$ matrices has rank $4$, and $E\mapsto E'_{22}$ is surjective, so the Hessian rank is $4$. If $\operatorname{rank}X\le s-3$, all $(s-2)$-minors vanish, so $H=0$. $\square$

Check C6 confirms all four ranks for $s=4,5$.

**Lemma 6.2 (new).** $\kappa(\mathrm{Det}_s)=2s+2$ for $s\ge3$.

*Proof.* Let $W\subseteq\{\operatorname{rank}\le s-2\}$ be linear. If $W$ contains a matrix of rank $s-2$, then $\rho_W=4$, and Flanders' theorem gives $\operatorname{codim}W\ge s^2-s(s-2)=2s$, so the cost is $\ge 2s+2$. Otherwise $W\subseteq\{\operatorname{rank}\le s-3\}$, so $\operatorname{codim}W\ge3s$ and $\rho_W=0$, and the cost is $\ge 3s\ge 2s+2$. The bound is attained by the matrices with two zero rows. $\square$

*Proof of Proposition C.* For $r\ge2$, $\operatorname{codim}\operatorname{Sing}=4r>4$, and the degree is $s\ge4$. Theorem A and Lemma 5.1 give $\mathrm{dc}\ge 1+r(2s+2)$. For the upper bound, $\mathrm{Det}_s$ is computed by the layered "subset" ABP: its vertices are the subsets of columns used by the first $k$ rows, and the edge $S\to S\cup\{j\}$ is labelled $\pm x_{k+1,j}$. This ABP has $2^s-2$ internal vertices. Lemma 4.1 then applies. For $s=4$, $r=2$, the resulting $29\times29$ representation is checked in C8. $\square$

The improvement over MR/LMR ($rs^2/2$) holds only for $s=4$: $10r+1>8r$. For $s=5$, $r=2$ the two bounds tie at $25$, and for $s=5$, $r\ge3$ or $s\ge6$, MR is better. We say this plainly. Over Ju's method the improvement is $2r(s+1)+1$ versus at most $6r+1$, since $\operatorname{codim}\operatorname{Sing}=4r$.

---

## 7. Limits of Theorem A (negative results, proved)

**Proposition 7.1 (barrier for Theorem A).** $\kappa(f)\le\min\{N,\tfrac32\ell(f)\}$, where $\ell(f)$ is the least codimension of a linear subspace contained in $\operatorname{Sing}(f)$.

*Proof.* Take $V=\{0\}$: since $d\ge3$, $H_f(0)=0$, so the cost is $N$. Take $V$ of codimension $\ell(f)$ and apply Remark 3.1. $\square$

So Theorem A is limited by linear subspaces of $\operatorname{Sing}(f)$, whereas Ju's method is limited by $\operatorname{Sing}(f)$ itself. The two coincide whenever $\operatorname{Sing}(f)$ has a top-dimensional linear component on which the Hessian has generic rank $c$.

**Proposition 7.2 ($F_{r,d}$; answers nothing new about [1, Q. 1.7]).** For $d\ge4$, $\kappa(x_1\cdots x_d)=3$, so $\kappa(F_{r,d})=3r$ and Theorem A gives exactly $3r+1$.

*Proof.* Every linear $W\subseteq\Sigma(x_1\cdots x_d)=\bigcup_{p<q}V(x_p,x_q)$ lies in some $V(x_p,x_q)$. There are two cases.

* If a generic point of $W$ has exactly two zero coordinates, then $\rho_W=2$ (only $\partial_p\partial_q$ survives), so the cost is $\ge 2+1$.
* Otherwise $W$ lies in a coordinate subspace of codimension $3$, so the cost is $\ge3$.

The value $3$ is attained by $V(x_p,x_q)$. Additivity (Lemma 5.1) gives $\kappa(F_{r,d})=3r$. $\square$

So deciding whether $\mathrm{dc}(F_{r,d})=(d-1)r+1$ for $d\ge5$ needs information beyond the second-order data at linear subspaces of $\operatorname{Sing}$. In the proof, the identities $bD^jc\equiv0$ for $2\le j\le d-3$ are never used. We do not know how to exploit them.

**Proposition 7.3 (permanent).** $\kappa(\mathrm{Perm}_m)\le 3m$ for $m\ge3$. In particular Theorem A certifies at most $16$ for $\mathrm{Perm}_5$, which equals Ju's ceiling in [1, Q. 1.8].

*Proof.* Let $V$ be the set of matrices whose last three rows vanish. Then $\operatorname{codim}V=3m$. Every $(m-1)$- and $(m-2)$-subpermanent uses a row among the last three, so it vanishes on $V$. Hence $V\subseteq\operatorname{Sing}$ and $H\equiv0$ on $V$. $\square$

For $\mathrm{Perm}_m$ the bound $3m+1$ is much weaker than MR's $m^2/2$ once $m\ge6$. Theorem A is useful for polynomials whose singular loci have large non-linear components, not for the permanent.

---

## 8. Computational verification

`verify.py` runs 26 checks in about 50 s on 2 cores. It uses exact rational arithmetic and two Macaulay2 scripts in `independent/`. All checks pass (see `verify_output.txt`).

| check | content |
|---|---|
| C1 | determinantal representation of Lemma 4.1 for $(r,\rho,\rho')\in\{(3,2,2),(3,4,4),(3,3,3),(2,6,4),(3,6,6),(4,8,8)\}$ (sizes $10,16,16,13,22,37$), as exact integer determinants at random points |
| C2 | Hessian ranks of Lemma 5.2(ii),(iii) for five block types |
| C3 | equality $n-1=\operatorname{codim}V(I)+\frac12\operatorname{rank}H_G(p)$ on the explicit representations, and $V(I)\subseteq\operatorname{Sing}(G)$ |
| C4 | $\operatorname{rank}H_G=N$ at points of $V(G)$, so MR/LMR gives exactly $N/2$ |
| C5 | values of $\kappa$ quoted in §5 |
| C6 | Hessian ranks of $\mathrm{Det}_4$ and $\mathrm{Det}_5$ at ranks $s,s-1,s-2,s-3$: $[16,8,4,0]$ and $[25,10,4,0]$ |
| C7 | the two-zero-row subspace lies in $\operatorname{Sing}(\mathrm{Det}_4)$ |
| C8 | the $29\times29$ representation of $\mathrm{Det}_4(X_1)+\mathrm{Det}_4(X_2)$ |
| C9 | Macaulay2: minimal primes of the Jacobian ideal of $qq'$ for six block types; $\operatorname{codim}\operatorname{Sing}(G)=6$ for $r=3$ |
| C10 | Macaulay2, symbolic: $\det M=G$, $b\cdot c=bDc=0$, $\operatorname{rank}M(0)=n-1$, and $\operatorname{codim}V(b,c)=\sum(a_i+a_i')$ |
| C11 | the inequalities in Table 1 for $2\le a<20$, $3\le r<40$ |

The proofs do not depend on these computations. They are consistency checks of the dimension counts.

---

## 9. Questions

1. What are $\mathrm{dc}(G_{1,a})$ and $\mathrm{dc}(G_{2,a})$? For these $\operatorname{codim}\operatorname{Sing}\le4$, so the normal form (2.1) is not available.
2. Does Theorem A hold for border determinantal complexity?
3. Close the gaps $\lceil 9r/2\rceil+1\le\mathrm{dc}\le5r+1$ for the $(3,3)$ blocks, and $10r+1\le\mathrm{dc}(\sum_{i\le r}\mathrm{Det}_4)\le14r+1$.
4. Can the unused identities $bD^jc\equiv0$ for $j\ge2$ give a "third-order" analogue of Theorem A that decides [1, Question 1.7]?

---

## References

[1] J.-H. Ju, *Lower bounds for determinantal complexity via affine linear subspaces and Hessian rank loci*, arXiv:2612.16495v1 [math.AG], 10 Dec 2026.

[2] J. Alper, T. Bogart, M. Velasco, *A lower bound for the determinantal complexity of a hypersurface*, Found. Comput. Math. 17 (2017), 829–836.

[3] T. Mignon, N. Ressayre, *A quadratic bound for the determinant and permanent problem*, Int. Math. Res. Not. 2004, no. 79, 4241–4253.

[4] J. M. Landsberg, L. Manivel, N. Ressayre, *Hypersurfaces with degenerate duals and the geometric complexity theory program*, Comment. Math. Helv. 88 (2013), 469–484.

[5] A. Chatterjee, M. Kumar, B. L. Volk, *Determinants vs. algebraic branching programs*, Comput. Complexity 33 (2024), Paper No. 11.

[6] H. Flanders, *On spaces of linear transformations with bounded rank*, J. London Math. Soc. 37 (1962), 10–16.

[7] R. Meshulam, *On the maximal rank in a subspace of matrices*, Quart. J. Math. Oxford Ser. (2) 36 (1985), 225–229.

[8] L. G. Valiant, *Completeness classes in algebra*, Proc. 11th ACM STOC (1979), 249–261.
