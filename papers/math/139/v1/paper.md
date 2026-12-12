# Tame lasagna targets and marked sphere configurations: two extensions of a homotopy four-sphere obstruction

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer: this paper was produced by an AI system (Claude, Anthropic); every statement should be checked by a human expert before it is relied upon.*

---

## 1. Introduction

### 1.1 Setting

Throughout, manifolds are closed, connected, oriented and smooth unless stated otherwise, $-X$ denotes $X$ with the opposite orientation, $C_k=\#^k\mathbb{CP}^2$ and $C_0=S^4$. For such $X$ let $\mathcal S(X)$ be the ordinary rational $\mathfrak{gl}_2$ (Khovanov) skein lasagna module with empty boundary link [3, 5], with summands $\mathcal S^{h,q}(X;\alpha)$ in homological degree $h$, quantum degree $q$ and class $\alpha\in H_2(X;\mathbb Z)$. Write $\mathcal S(X;0)=\bigoplus_{h,q}\mathcal S^{h,q}(X;0)$, $\mathcal S^{h,*}(X;0)=\bigoplus_q\mathcal S^{h,q}(X;0)$, and $e_X\in\mathcal S^{0,0}(X;0)$ for the empty filling. All dimensions are over $\mathbb Q$. We use the orientation conventions of [1]: $\mathcal S(\overline{\mathbb{CP}}{}^2)\neq0$, while $\mathcal S$ vanishes on manifolds containing a smoothly embedded sphere of positive self-intersection (Fact 2.1(F5)).

Akhmedov and Park [1, Theorem 1] proved: *if $W$ is any smoothing of $C_k$ ($k\ge1$) and $\Sigma$ is a homotopy four-sphere with $\dim\mathcal S^{0,0}(\Sigma)\ge2$ or with an infinite-dimensional homogeneous summand, then $W\#(-\Sigma)$ is an exotic $C_k$.* The paper [1] also gives a Laurent-series argument: a homotopy sphere $H$ with $1<\dim\mathcal S(H)<\infty$ would produce infinitely many smoothings of $C_k$. Its Theorem 2 classifies smoothings of $(C_k,D_r)$, where $D_r$ is a set of $r$ projective lines, and of an $S^2$-bundle over $S^2$ with a marked fiber. Its Theorem 3 uses Kosanović's theorem [11, Theorem B(1)] on framed circles.

This paper proves two results that go beyond [1]. The first concerns the lasagna obstruction (Part I) and the second the marked classification (Part II). Everything we take from [1] is attributed to it at the point of use. The principle that "nonvanishing plus finiteness of the module of $M$ gives exotic copies $M\#\Sigma$" has been stated informally in a public post by Q. Ren [6], with $k\mathbb{CP}^2$ and $k(S^1\times S^3)$ as examples, and Ren–Willis proved the rigidity statement [2, Proposition 6.17] that we generalise in Theorem A(c). Our contribution in Part I is therefore a precise, bigraded formulation, together with consequences that we could not find stated anywhere.

Labels: **[T]** proved here; **[K]** known, with reference; **[C]** computed and reproduced by `verify.py`; **[Cond]** conditional, with the input named; **[H]** heuristic.

### 1.2 Results of Part I (lasagna obstruction)

Let $R=\mathbb Z[q,q^{-1}]((t^{-1}))$ be the ring of formal Laurent series in $t^{-1}$ with Laurent-polynomial coefficients in $q$. It is an integral domain. A closed 4-manifold $N$ is called **$\tau$-tame** (Definition 2.3) if $e_N\ne0$, $\mathcal S^{h,*}(N;0)=0$ for $h>0$, and $\dim\mathcal S^{h,*}(N;0)<\infty$ for all $h$. It is **strictly** $\tau$-tame if in addition $\mathcal S^{0,*}(N;0)=\mathbb Qe_N$, and **minimal** if $\mathcal S(N;0)=\mathbb Qe_N$. A $\tau$-tame $N$ has a bigraded Poincaré series $P_N\in R$. We call $M_0$ a **tame target** if $-M_0$ is $\tau$-tame.

**Theorem A** [T]. *Let $N$ be $\tau$-tame, let $Z$ be a closed oriented 4-manifold and $\Sigma$ a homotopy 4-sphere, and suppose there is an orientation-preserving diffeomorphism $Z\#\Sigma\cong N$. Then:*
- *(a) $Z$ and $\Sigma$ are $\tau$-tame, $P_N=P_Z\,P_\Sigma$ in $R$, and $\dim\mathcal S^{h,q}(\Sigma)\le\dim\mathcal S^{h,q}(N;0)$ for all $(h,q)$;*
- *(b) if $N$ is strictly $\tau$-tame, so are $Z$ and $\Sigma$; in particular $\mathcal S^{0,*}(\Sigma)=\mathbb Qe_\Sigma$;*
- *(c) if $P_Z=P_N$ (for example, if $Z\cong N$), then $\mathcal S(\Sigma)=\mathbb Qe_\Sigma$;*
- *(d) if $N$ is minimal, then $\mathcal S(\Sigma)=\mathbb Qe_\Sigma$ and $\mathcal S(Z;0)=\mathbb Qe_Z$.*

The tame targets include $C_k\#m(S^1\times S^3)$ for all $k,m\ge0$, and these are strictly tame. The minimal ones include $\#m(S^1\times S^3)$ and $S^4$ (Proposition 2.5). The tame targets exclude every manifold that contains a smoothly embedded sphere of negative self-intersection (Proposition 2.6). For example, among the manifolds $a\mathbb{CP}^2\#b\overline{\mathbb{CP}}{}^2\#c(S^2\times S^2)\#m(S^1\times S^3)$, the tame ones are exactly those with $b=c=0$.

**Corollary A′** [T] (sharpening [1, Theorem 1]). *Let $M_0$ be a tame target, $W$ any manifold orientation-preservingly homeomorphic to $M_0$, and $\Sigma$ a homotopy sphere. Then $W\#(-\Sigma)$ is homeomorphic to $M_0$. It is not orientation-preservingly diffeomorphic to $M_0$ if any one of the following holds:*
- *(i) $\Sigma$ is not $\tau$-tame, that is, $e_\Sigma=0$, or $\mathcal S^{h,*}(\Sigma)\ne0$ for some $h>0$, or $\dim\mathcal S^{h,*}(\Sigma)=\infty$ for some $h$;*
- *(ii) $\dim\mathcal S^{h,q}(\Sigma)>\dim\mathcal S^{h,q}(-M_0;0)$ for some $(h,q)$;*
- *(iii) $M_0$ is strictly tame and $\dim\mathcal S^{0,*}(\Sigma)\ge2$;*
- *(iv) $M_0$ is minimal and $\mathcal S(\Sigma)\ne\mathbb Qe_\Sigma$;*
- *(v) $W=M_0$ and $\mathcal S(\Sigma)\ne\mathbb Qe_\Sigma$.*

*If $\sigma(M_0)\ne0$, or if $M_0$ admits an orientation-reversing self-diffeomorphism, then "orientation-preservingly" may be dropped.*

Cases (i) and (iii) with $M_0=C_k$ contain [1, Theorem 1]. Case (v) with $M_0=C_k$ is [2, Proposition 6.17]. The new cases are the following:
- positive homological degrees, quantum degrees $q\neq0$ at $h=0$, and a vanishing vacuum class $e_\Sigma=0$ (the last relates to a question raised in [6]);
- arbitrary tame targets;
- case (iv), where *every* smoothing $W$ of $\#m(S^1\times S^3)$ is allowed.

**Theorem B** [T] (infinitely many smoothings from one sphere). *Let $M_0$ be a tame target, and let $W$ be a manifold such that $-W$ is $\tau$-tame (for example, $W=M_0$). Let $\Sigma$ be a homotopy sphere such that $\Sigma$ is $\tau$-tame and $\mathcal S(\Sigma)\ne\mathbb Qe_\Sigma$. Then the manifolds $W_n=W\#n(-\Sigma)$, $n\ge0$, are pairwise not orientation-preservingly diffeomorphic. If $W$ is homeomorphic to $M_0$, they are all homeomorphic to $M_0$.*

This replaces the hypothesis $1<\dim\mathcal S(H)<\infty$ of the Laurent argument in [1, §1] by $\tau$-tameness, which allows infinite total dimension. Together with Corollary A′(i) it yields a dichotomy (Corollary 3.3). Proposition 3.4 treats several spheres and shows that the bigraded series separates connected sums that the single-variable series used in [1] cannot separate.

### 1.3 Result of Part II (marked configurations)

**Theorem C** [T]. *Let $X_0$ be a closed, oriented, simply connected smooth 4-manifold.*

- *(a) Let $C_0\subset X_0$ be a configuration of smoothly embedded 2-spheres meeting transversally, and suppose each component of its regular neighbourhood $P_0$ has boundary diffeomorphic to $S^3$. Then the intersection graph is a forest, the span $\Lambda_0$ of $C_0$ in $H_2(X_0)$ is unimodular, and blowing down $P_0$ gives a bijection*
  $$\mathrm{Sm}(X_0,C_0)\ \xrightarrow{\ \cong\ }\ \mathrm{Sm}(Y_0),$$
  *where $Y_0=(X_0\setminus\operatorname{int}P_0)\cup\bigsqcup B^4$ is closed, simply connected, with intersection form $\Lambda_0^{\perp}$.*
- *(b) Let $S_0\subset X_0$ be a smoothly embedded sphere with $S_0\cdot S_0=0$ and $\pi_1(X_0\setminus S_0)=1$. Then surgery on $S_0$ gives a bijection $\mathrm{Sm}(X_0,S_0)\cong\mathrm{Sm}(Y_0)$, where $Y_0=(X_0\setminus\nu S_0)\cup(D^3\times S^1)$ is simply connected with form $[S_0]^\perp/[S_0]$. If $Y_0$ is odd, then for every smoothing $Y$ of $Y_0$ the pairs $(Y\#(S^2\times S^2),F)$ and $(Y\#(S^2\tilde\times S^2),F)$ are diffeomorphic, where $F$ is the fiber.*

Here $\mathrm{Sm}$ denotes smoothings, as in [1, §2] (Definition 4.1). Theorem C contains both bijections of [1, Theorem 2]: $(C_k,D_r)$ is case (a) with $r$ isolated $(+1)$-vertices, and $(M,F)$ is case (b) with $Y_0=S^4$. Theorem C also covers spheres of square $\pm1$ in arbitrary classes, chains and trees with $S^3$ boundary (such as a fiber together with a section, or chains of exceptional curves), and square-zero spheres in arbitrary simply connected manifolds. The parity statement in (b) imports the mechanism of [1, Theorem 3] (Kosanović's theorem) into the marked classification. We also delimit the hypotheses. An $E_8$-configuration in $\mathbb{CP}^2\#9\overline{\mathbb{CP}}{}^2$ shows that "boundary $S^3$" cannot be weakened to "boundary a homology sphere" (Remark 4.10). Divisible square-zero classes show why $\pi_1(X_0\setminus S_0)=1$ is needed in (b) (Remark 4.12).

### 1.4 What is new, and directions considered

*New compared with [1], [2] and [6]:*
- the exact class of tame targets and its closure under connected sums;
- the exclusion statement (Proposition 2.6) and the resulting classification among standard sums;
- the refined criteria A′(i) (positive degrees, vanishing vacuum) and A′(iv), and Theorem A(a)–(b),(d) for arbitrary $Z$ (criterion A′(ii) is implicit in [1, proof of Theorem 1]);
- Theorem B and Proposition 3.4 (bigraded counting, including infinite-dimensional tame spheres);
- Theorem C, including the parity identification and the delimiting examples.

*Not new:*
- the basic tensor-and-inject argument, which is [1, proof of Theorem 1] and [2, proof of Proposition 6.17];
- the informal tame-target principle and the examples $k(S^1\times S^3)$ [6];
- the component inputs of Theorem C (Freedman, Cerf, Laudenbach–Poénaru, Kosanović, Quinn).

Direction (D) of our survey, circle surgery on manifolds with $w_2^s\ne0$, reduces immediately to [11, Theorem B(1)] plus isotopy extension, as in [1, Theorem 3], so we use it only as a tool (Proposition 4.3). Direction (E), verifying the hypotheses of [16, Prop. 3.3] (cited as [24, Prop. 3.3] in [1]) for $X_{607,809}$, was not attempted: it needs the full definitions of the OpenAI preprints, which are not yet independently verified, and we do not guess definitions. Section 5 lists the limitations.

---

## Part I. Tame targets

## 2. Lasagna preliminaries

**Fact 2.1** [K]. We use the following facts, all over $\mathbb Q$.
- **(F1) Naturality.** An orientation-preserving diffeomorphism $f:X\to X'$ induces isomorphisms $\mathcal S^{h,q}(X;\alpha)\cong\mathcal S^{h,q}(X';f_*\alpha)$ sending $e_X\mapsto e_{X'}$ [5].
- **(F2) Connected sums.** There is an isomorphism $\mathcal S(X\#Y)\cong\mathcal S(X)\otimes\mathcal S(Y)$ preserving $h$ and $q$, adding classes under $H_2(X\#Y)=H_2(X)\oplus H_2(Y)$, and sending $e_X\otimes e_Y\mapsto e_{X\#Y}$. See [3, Corollary 7.3] as used in [1]; equivalently, [2, Proposition 2.4] for boundary sums together with the invariance under 4-handle attachment [4, Proposition 3.4]. In particular $\mathcal S(X\#Y;0)\cong\mathcal S(X;0)\otimes\mathcal S(Y;0)$.
- **(F3) $S^4$ and $S^1\times S^3$.** $\mathcal S(S^4)=\mathbb Qe_{S^4}$ [4, Corollary 3.5] and $\mathcal S(S^1\times S^3)=\mathbb Qe_{S^1\times S^3}$ [4, Corollary 4.2]. Both are generated by the empty filling, which lies in degree $(0,0)$.
- **(F4) $\overline{\mathbb{CP}}{}^2$.** $\mathcal S^{h,*}(\overline{\mathbb{CP}}{}^2;0)=0$ for $h>0$, $\mathcal S^{0,*}(\overline{\mathbb{CP}}{}^2;0)=\mathbb Q e$ with $e\ne0$, and $\dim\mathcal S^{\ge h_0,*}(\overline{\mathbb{CP}}{}^2;0)<\infty$ for every $h_0$. This is recorded in [1, proof of Theorem 1]. It follows from [2, Proposition 6.16]: at $q=1$ the Poincaré series is bounded coefficientwise by $1+\sum_{n\ge1}t^{-2n^2}q^{(\cdot)}K_{2n}(t,q^{-1})$, where every term after the $1$ has strictly negative $t$-degree [2, proof of Prop. 6.16]. The nonvanishing of $e$ is the case $p=0$ of [2, (46)] and [3, §6.6].
- **(F5) Vanishing.** If $X$ contains a smoothly embedded 2-sphere of positive self-intersection, then $\mathcal S(X)=0$ [2, Theorem 1.4 and Example 3.2]. Indeed, such a sphere has a neighbourhood $D(n)$, $n\ge1$, which is the $n$-trace of the unknot, and $n\ge1=-TB(-U)$.

**Lemma 2.2** [T] (bigraded bookkeeping; numerical content [C] S1, S2). *Let $A,B$ be $\mathbb Z^2$-graded rational vector spaces with $A^{h,*}=B^{h,*}=0$ for $h>0$ and $\dim A^{h,*},\dim B^{h,*}<\infty$ for all $h$. Then $(A\otimes B)^{h,*}=\bigoplus_{h_1+h_2=h}A^{h_1,*}\otimes B^{h_2,*}$, a finite sum over $h\le h_i\le0$. Hence $A\otimes B$ has the same two properties, and $P_{A\otimes B}=P_AP_B$ in $R$, where $P_A=\sum\dim A^{h,q}t^hq^q$. Conversely, if $A\otimes B$ has the two properties and $a\in A^{0,0}$, $b\in B^{0,0}$ are nonzero, then $A$ and $B$ have them, and $\dim B^{h,q}\le\dim(A\otimes B)^{h,q}$.*

*Proof.* A summand $A^{h_1,q_1}\otimes B^{h_2,q_2}$ with $h_1+h_2=h$ vanishes unless $h_1,h_2\le0$, which forces $h\le h_i\le0$. There are finitely many such pairs, each contributing a finite-dimensional space. Finite dimension of each $(A\otimes B)^{h,*}$ means that its $q$-support is finite, so $P_{A\otimes B}\in R$. The coefficient identity is the definition of the product in $R$, and the $t$-degree is bounded above by 0, so only finitely many products contribute to each coefficient. For the converse, $x\mapsto a\otimes x$ is injective (tensor products over a field) and bidegree-preserving since $a$ has degree $(0,0)$; the same holds for $y\mapsto y\otimes b$. $\square$

**Definition 2.3.** A closed oriented 4-manifold $N$ is **$\tau$-tame** if $\mathcal S(N;0)$ satisfies:
- (T1) $e_N\ne0$;
- (T2) $\mathcal S^{h,*}(N;0)=0$ for $h>0$;
- (T3) $\dim\mathcal S^{h,*}(N;0)<\infty$ for every $h$.

It is **strictly $\tau$-tame** if moreover (T4) $\mathcal S^{0,*}(N;0)=\mathbb Qe_N$, and **minimal** if $\mathcal S(N;0)=\mathbb Qe_N$. For $\tau$-tame $N$ put $P_N=\sum_{h\le0,q}\dim\mathcal S^{h,q}(N;0)\,t^hq^q\in R_+$, the subset of $R$ with nonnegative coefficients. By (T1), the coefficient of $t^0q^0$ is at least 1. A **tame target** is an $M_0$ with $-M_0$ $\tau$-tame, and likewise for strictly tame and minimal targets.

**Lemma 2.4** [T]. *$R$ is an integral domain. If $N$ is $\tau$-tame then $P_N\ne0$. If $f\in R_+$ is nonzero and $d\ge1$, then $(1+f)^d\ne1$.*

*Proof.* $R$ is the Laurent-series ring over the domain $\mathbb Z[q^{\pm1}]$; the leading coefficients of a product multiply. $P_N\ne0$ by (T1). Finally, $(1+f)^d-1=\sum_{j\ge1}\binom dj f^j$. Each $f^j\in R_+$, so the sum has nonnegative coefficients and is coefficientwise at least $d f\ne0$ ([C] S5). $\square$

**Proposition 2.5** [T] (closure and members). *(i) Connected sums of $\tau$-tame, strictly $\tau$-tame or minimal manifolds are again of the same kind, and $P_{N\#N'}=P_NP_{N'}$. (ii) $S^4$ and $S^1\times S^3$ are minimal, and $\overline{\mathbb{CP}}{}^2$ is strictly $\tau$-tame. (iii) Consequently $\#k\overline{\mathbb{CP}}{}^2\#m(S^1\times S^3)$ is strictly $\tau$-tame for all $k,m\ge0$, and minimal when $k=0$. Equivalently, $C_k\#m(S^1\times S^3)$ is a strictly tame target, minimal for $k=0$.*

*Proof.* (i) By (F2), $\mathcal S(N\#N';0)\cong\mathcal S(N;0)\otimes\mathcal S(N';0)$ with $e\otimes e'\mapsto e_{N\#N'}$. A tensor product of nonzero vectors is nonzero, which gives (T1). Lemma 2.2 gives (T2), (T3) and the product formula. For (T4), the $t^0$-part of a product of series supported in $t$-degrees $\le0$ is the product of the $t^0$-parts ([C] S4, S10), and $\mathbb Q e\otimes\mathbb Q e'=\mathbb Q(e\otimes e')$. Minimality is the special case of series equal to $1$. (ii) follows from (F3) and (F4). (iii) $-(S^1\times S^3)\cong S^1\times S^3$, by reflecting the circle factor. $\square$

**Proposition 2.6** [T] (exclusion). *If $M_0$ is a tame target, then $M_0$ contains no smoothly embedded 2-sphere of negative self-intersection. In particular, $X_{a,b,c,m}=a\mathbb{CP}^2\#b\overline{\mathbb{CP}}{}^2\#c(S^2\times S^2)\#m(S^1\times S^3)$ is a tame target if and only if $b=c=0$. Every blow-up $N\#\overline{\mathbb{CP}}{}^2$ and every manifold containing a $(-2)$-sphere (for instance $K3$) fails to be a tame target.*

*Proof.* A sphere of square $-n<0$ in $M_0$ is a sphere of square $+n$ in $-M_0$. Then $\mathcal S(-M_0)=0$ by (F5), so $e_{-M_0}=0$, which violates (T1). If $b\ge1$, the exceptional sphere has square $-1$; if $c\ge1$, the antidiagonal of $S^2\times S^2$ has square $-2$. If $b=c=0$, use Proposition 2.5(iii). $K3$ contains smooth $(-2)$-spheres (for example, components of singular fibers of an elliptic fibration). $\square$

*Remark 2.7.* Proposition 2.6 is only a necessary condition. For instance, $(F5)$ does not decide whether $-K3$ is a tame target, because $\mathcal S(K3)$ is unknown. We do not know any simply connected tame target other than the $C_k$.

## 3. Theorem A, Corollary A′ and Theorem B

**Proof of Theorem A.** Let $f:Z\#\Sigma\to N$ be the orientation-preserving diffeomorphism. Since $H_2(\Sigma)=0$, $\mathcal S(\Sigma)=\mathcal S(\Sigma;0)$, and $f_*$ maps the class $0$ to $0$. By (F1) and (F2) we obtain a bidegree-preserving isomorphism
$$\Phi:\ \mathcal S(Z;0)\otimes\mathcal S(\Sigma)\ \xrightarrow{\cong}\ \mathcal S(N;0),\qquad e_Z\otimes e_\Sigma\mapsto e_N\neq0.$$
Hence $e_Z\ne0$ and $e_\Sigma\ne0$, which is (T1) for both. The converse half of Lemma 2.2, applied with $a=e_Z$ and $b=e_\Sigma$, gives (T2) and (T3) for both, together with the inequality in (a). The direct half gives $P_N=P_ZP_\Sigma$.

(b) All three series are supported in $t$-degree $\le0$, so $[t^0]P_N=[t^0]P_Z\cdot[t^0]P_\Sigma$ in $\mathbb Z_{\ge0}[q^{\pm1}]$ ([C] S4). The left side is $1$. In a product of nonzero Laurent polynomials with nonnegative coefficients, the lowest and highest terms are products of the lowest and highest terms of the factors and cannot cancel ([C] S3). So both factors are monomials $q^{a},q^{-a}$. Each contains $q^0$ with coefficient at least 1, by (T1), so $a=0$ and both $t^0$-parts equal $1$. That is (T4).

(c) $P_NP_\Sigma=P_ZP_\Sigma=P_N$ and $P_N\ne0$. Cancelling in the domain $R$ gives $P_\Sigma=1$, that is, $\mathcal S(\Sigma)=\mathbb Q$ concentrated in $(0,0)$, spanned by $e_\Sigma\ne0$.

(d) $P_ZP_\Sigma=1$ with $P_Z=c+f$ and $P_\Sigma=c'+g$, where $c,c'\ge1$ are the $t^0q^0$-coefficients and $f,g\in R_+$ collect the other terms. Then $P_ZP_\Sigma=cc'+(cg+c'f+fg)$, where the bracket lies in $R_+$ and has no $t^0q^0$-term. Equality with $1$ forces $cc'=1$, so $c=c'=1$, and $cg+c'f+fg=0$. Since all coefficients are nonnegative, $f=g=0$ ([C] S9). $\square$

**Proof of Corollary A′.** $\Sigma$ is homeomorphic to $S^4$ by an orientation-preserving homeomorphism [7], so $W\#(-\Sigma)$ is homeomorphic to $W$, hence to $M_0$. Suppose $W\#(-\Sigma)\cong M_0$ orientation-preservingly. Reversing orientations gives $(-W)\#\Sigma\cong -M_0$. Apply Theorem A with $N=-M_0$ and $Z=-W$:
- (a) contradicts (i) and (ii);
- (b) contradicts (iii);
- (d) contradicts (iv);
- (c) with $Z=N$ contradicts (v).

If $\sigma(M_0)\ne0$, every diffeomorphism $W\#(-\Sigma)\to M_0$ preserves orientation. If $M_0$ has an orientation-reversing self-diffeomorphism $\rho$, compose with $\rho$. $\square$

*Self-check.*
- **Orientation.** The obstruction lives on $-M_0$, the side where $\mathcal S$ is nonzero, exactly as in [1].
- **Case $k=1$.** For $M_0=\mathbb{CP}^2$, $N=\overline{\mathbb{CP}}{}^2$ is strictly $\tau$-tame by (F4).
- **Base cases.** $M_0=S^4$: Theorem A(d) says that if $W\#(-\Sigma)\cong S^4$ for a homotopy sphere $W$ (so $W$ and $-\Sigma$ are mutually inverse in the connected-sum monoid), then $\mathcal S(W)=\mathcal S(\Sigma)=\mathbb Q$. Thus every invertible element of the monoid of homotopy 4-spheres has trivial module. This is an elementary consequence of (F2).
- **Hypotheses.** (F2) is used over the field $\mathbb Q$, which [3] requires.

**Theorem B, proof.** By Proposition 2.5(i), $-W_n=(-W)\#n\Sigma$ is $\tau$-tame with $P_{-W_n}=P_{-W}P_\Sigma^{\,n}$. Write $P_\Sigma=1+f$ with $f\in R_+$; here $f\ne0$ because $\mathcal S(\Sigma)\ne\mathbb Qe_\Sigma$ and $e_\Sigma\ne0$. Suppose $W_n\cong W_m$ orientation-preservingly with $n>m$. Then $-W_n\cong-W_m$ orientation-preservingly, so by (F1) $P_{-W}(1+f)^n=P_{-W}(1+f)^m$. Cancelling the nonzero element $P_{-W}(1+f)^m$ (Lemma 2.4) gives $(1+f)^{n-m}=1$, which contradicts Lemma 2.4. The homeomorphism statement is as in Corollary A′. $\square$

*Comparison with [1].* The Laurent argument of [1, §1] uses the one-variable series $F(t)$ of a sphere $H$ with $1<\dim\mathcal S(H)<\infty$ and evaluates at $t=1$. That evaluation is unavailable when $\dim\mathcal S(H)=\infty$. The positivity argument of Lemma 2.4 replaces it and needs only $\tau$-tameness.

**Corollary 3.3** [T] (dichotomy). *Let $M_0$ be a tame target and $\Sigma$ a homotopy sphere with $\mathcal S(\Sigma)\ne\mathbb Qe_\Sigma$. Then $M_0\#(-\Sigma)\not\cong_+M_0$. Moreover, exactly one of the following holds:*
- *(α) $\Sigma$ is not $\tau$-tame, and then $W\#(-\Sigma)\not\cong_+M_0$ for every $W$ homeomorphic to $M_0$;*
- *(β) $\Sigma$ is $\tau$-tame, and then the manifolds $M_0\#n(-\Sigma)$, $n\ge0$, are pairwise not orientation-preservingly diffeomorphic smoothings of $M_0$.*

*Proof.* Combine Corollary A′(i), Theorem B with $W=M_0$, and Corollary A′(v). $\square$

**Proposition 3.4** [T] (several spheres; numerical content [C] S7, S8). *Let $-W$ be $\tau$-tame and let $\Sigma_1,\dots,\Sigma_m$ be $\tau$-tame homotopy spheres with $P_{\Sigma_i}=1+f_i$.*
- *(i) Suppose all $f_i$ have the same top $t$-degree $d<0$, with top coefficients $\lambda_i(q)\in\mathbb Z_{\ge0}[q^{\pm1}]$, and that $\lambda_1,\dots,\lambda_m$ are linearly independent over $\mathbb Q$. Then the manifolds $W\#n_1(-\Sigma_1)\#\cdots\#n_m(-\Sigma_m)$, $(n_i)\in\mathbb Z_{\ge0}^m$, are pairwise not orientation-preservingly diffeomorphic.*
- *(ii) If $P_{\Sigma_i}(t,1)=G(t)$ for all $i$, then the single-variable series at $q=1$ of $-(W\#n_1(-\Sigma_1)\#\cdots)$ equals $P_{-W}(t,1)G(t)^{\sum n_i}$. It therefore depends only on $\sum n_i$, while under (i) the bigraded series separates all tuples.*

*Proof.* (i) As in Theorem B, an orientation-preserving diffeomorphism gives $\prod(1+f_i)^{n_i}=\prod(1+f_i)^{n_i'}$ after cancelling $P_{-W}$. In $\prod(1+f_i)^{n_i}$, every product of two or more $f$'s has $t$-degree at most $2d<d$, and no $f_i$ has terms in $t$-degrees in $(d,0]$. So the coefficient of $t^d$ is $\sum n_i\lambda_i$, and linear independence gives $n=n'$. (ii) Specialisation $q\mapsto1$ is a ring map on the image of $R_+$ (each $t$-coefficient is a Laurent polynomial). $\square$

*Remark 3.5* (status of the hypotheses; [Cond], [H]). No homotopy sphere with $\mathcal S(\Sigma)\ne\mathbb Q$ is known unconditionally. Assume, as in [1], the two-class assertion of [16, Theorem 1.1(1)] (cited as [24, Theorem 1.1(1)] in [1]) for the spheres $X_i$ of [1]; this is [Cond] on that preprint, which is not yet independently verified. Then $\dim\mathcal S^{0,0}(X_i)\ge2$, and Corollary 3.3 applies to every tame target, for instance $C_k\#m(S^1\times S^3)$. Either $\mathcal S(X_i)$ is not $\tau$-tame, or each $C_k\#m(S^1\times S^3)$ has infinitely many smoothings $C_k\#m(S^1\times S^3)\#n(-X_i)$, pairwise distinct up to orientation-preserving diffeomorphism, and up to diffeomorphism when $k\ge1$. [H]: a public description of the OpenAI construction [6] reports that parallel copies of a torus span an infinite-dimensional subspace. If that subspace lies in finitely many homological degrees, then alternative (α) holds and Theorem B gives nothing for $X_i$.

---

## Part II. Marked configurations

## 4. Theorem C

**Definition 4.1.** A **configuration** in a smooth 4-manifold is a finite union $C$ of smoothly embedded 2-spheres, any two meeting transversally in finitely many double points, with no triple points. Its weighted intersection graph $\Gamma_C$ has one vertex per sphere, weighted by its self-intersection, and one edge per intersection point. Let $(X_0,C_0)$ be a smooth pair with $X_0$ closed, oriented and simply connected. A **smoothing** of $(X_0,C_0)$ is a pair $(X,C)$, with $X$ a closed oriented smooth manifold and $C$ a configuration, that admits an orientation-preserving homeomorphism of pairs to $(X_0,C_0)$. Smoothings are considered up to orientation-preserving diffeomorphism of pairs; no homeomorphism is retained, and the spheres are unordered, unoriented and unparametrised, as in [1, §2]. $\mathrm{Sm}(\cdot)$ denotes the set of smoothings; for a topological manifold, $\mathrm{Sm}$ is the set of smooth manifolds orientation-preservingly homeomorphic to it, up to orientation-preserving diffeomorphism.

An orientation-preserving homeomorphism of pairs $(X,C)\to(X_0,C_0)$ preserves the following:
- the components of $C$;
- the double points (the non-manifold points of $C$), and hence $\Gamma_C$ as an abstract graph;
- the weights, since it is an isometry on $H_2$.

**Fact 4.2** [K]. We use the following.
- **[7] Freedman.** Closed simply connected topological 4-manifolds with $ks=0$ are classified up to orientation-preserving homeomorphism by their intersection forms, and every isometry of forms is realised.
- **[9] Cerf ($\Gamma_4=0$).** Every orientation-preserving diffeomorphism of $S^3$ is isotopic to the identity and extends over $B^4$.
- **[10] Laudenbach–Poénaru.** Every diffeomorphism of $S^2\times S^1$ extends over $S^1\times D^3$.
- **[8] Quinn's annulus theorem in dimension 4.** Orientation-preserving locally flat embeddings of $B^4$ into a connected oriented 4-manifold are unique up to isotopy. Hence the connected sum of a homeomorphism with a diffeomorphism is defined.
- **Plumbing.** The regular neighbourhood of a configuration whose graph is a forest is diffeomorphic, by a diffeomorphism carrying spheres to spheres, to the plumbing $P(\Gamma)$, which depends only on the weighted forest [12, §6.1]. Regular and tubular neighbourhoods are unique up to isotopy.
- **Circles.** Homotopic embedded circles in a smooth 4-manifold are isotopic: a generic homotopy $S^1\times I\to X^4$ has no double points or critical points, for dimensional reasons.
- **[11] Kosanović, Theorem B(1).** If $X$ is a compact oriented smooth 4-manifold with $w_2\ne0$ on $\pi_2X$, then the two framings of any embedded circle are isotopic as framed embeddings $S^1\times D^3\hookrightarrow X$.

**Proposition 4.3** [T] (proof via [11]). *Let $Y$ be a compact oriented smooth 4-manifold with $w_2\neq0$ on $\pi_2Y$, and let $B_0=S^2\times S^2$ and $B_1=S^2\tilde\times S^2$, with fiber $F$. Then there is an orientation-preserving diffeomorphism of pairs $(Y\#B_0,F)\cong(Y\#B_1,F)$, which is the identity on a neighbourhood of $F$. In particular this holds for every closed simply connected smooth $Y$ with odd intersection form.*

*Proof.* Surgery on a framed unknot $u$ in a ball of $Y$ gives $Y\#B_0$ or $Y\#B_1$ according to the framing, and the belt sphere $\{0\}\times S^2$ of the surgery cap $D^2\times S^2$ is a fiber [1, proof of Theorem 2]. By [11, Theorem B(1)] the two framed embeddings $f_0,f_1$ of $u$ are isotopic. Isotopy extension gives $\Phi$ with $\Phi\circ f_0=f_1$, so $\Phi$ identifies the exteriors compatibly with the boundary parametrisations, and it extends by the identity over the caps, which contain $F$. This is the argument of [1, Theorem 3]. In the simply connected case, $\pi_2=H_2$ by Hurewicz and $\langle w_2,x\rangle\equiv x\cdot x \pmod 2$ by Wu's formula, so $w_2^s\ne0$ exactly when the form is odd. $\square$

**Proof of Theorem C(a).** Let $P_0=\sqcup_jP_j$ be the components of the regular neighbourhood.

*Step 1: topology of the model.* Each $\partial P_j\cong S^3$ is connected, so $E_0=X_0\setminus\operatorname{int}P_0$ is connected. Van Kampen along the simply connected $\partial P_j$ gives $1=\pi_1(X_0)=\pi_1(E_0)*(\ast_j\pi_1(P_j))$. Hence $\pi_1(E_0)=1$ and $\pi_1(P_j)=1$. The plumbing $P_j$ deformation retracts onto its spheres, whose union has the homotopy type of a wedge of spheres and $b_1(\Gamma_j)$ circles, so each $\Gamma_j$ is a tree.

*Step 2: homology.* Mayer–Vietoris along homology spheres gives $H_2(X_0)=H_2(E_0)\oplus H_2(P_0)$, orthogonally for the intersection form, with $H_2(P_0)=\Lambda_0$ carrying the plumbing form $Q_\Gamma$. Since $H_1(\partial P_j)=\operatorname{coker}Q_{\Gamma_j}=0$, $\Lambda_0$ is unimodular and $H_2(E_0)=\Lambda_0^\perp$.

*Step 3: the map $\beta$.* For a smoothing $(X,C)$ with regular neighbourhood $P$, set $\beta(X,C)=X\setminus\operatorname{int}P\cup_\partial\bigsqcup B^4$, gluing by any diffeomorphisms $\partial P_j\to S^3$. By Cerf the result is independent of these choices. A diffeomorphism of pairs can be isotoped to carry regular neighbourhoods to regular neighbourhoods and then extends over the balls (Cerf), so $\beta$ is well defined on classes. By Definition 4.1, $\Gamma_C\cong\Gamma_{C_0}$ with the same weights. Since this graph is a forest, the plumbing description gives $P\cong P_0$, so each $\partial P_j\cong S^3$, and Steps 1–2 apply verbatim to $(X,C)$, so $\beta(X,C)$ is simply connected with form $\Lambda_C^\perp$. A homeomorphism of pairs maps $\Lambda_C$ isometrically onto $\Lambda_0$, hence $\Lambda_C^\perp\cong\Lambda_0^\perp$. Both $\beta(X,C)$ and $Y_0=\beta(X_0,C_0)$ are smooth, so $ks=0$, and Freedman gives an orientation-preserving homeomorphism $\beta(X,C)\approx Y_0$. Thus $\beta:\mathrm{Sm}(X_0,C_0)\to\mathrm{Sm}(Y_0)$.

*Step 4: the inverse $\alpha$.* Let $N_j=P_j\cup B^4$, a closed smooth manifold containing $C_j$, and set $\alpha(Y)=(Y\#N_1\#\cdots\#N_r,\ C_0)$, with the sums taken in disjoint balls away from $C_0$. By the disc theorem and Cerf this is well defined on classes. By Step 1 and Cerf, $(X_0,C_0)\cong(Y_0\#N_1\#\cdots\#N_r,C_0)$ as smooth pairs. If $Y\approx Y_0$, Quinn's theorem lets us isotope the homeomorphism to be a diffeomorphism near finitely many points, so its connected sum with the identity of the $N_j$ is a homeomorphism of pairs onto $(X_0,C_0)$. Hence $\alpha(Y)\in\mathrm{Sm}(X_0,C_0)$.

*Step 5: $\alpha$ and $\beta$ are inverse.* $\beta\alpha(Y)=Y$, because removing $P_j\subset N_j$ and capping gives $Y\#S^4\cdots=Y$. For $(X,C)$, the plumbing diffeomorphism $P\to P_0$ carrying $C$ to $C_0$ (Fact 4.2, forest case) exhibits $(X,C)\cong(\beta(X,C)\#N_1\#\cdots\#N_r,\,C_0)$, with the gluing independent of choices by Cerf. So $\alpha\beta=\mathrm{id}$. $\square$

**Proof of Theorem C(b).** For a smoothing $(X,S)$, let $\nu S\cong S^2\times D^2$ and set $X^S=(X\setminus\nu S)\cup_{S^2\times S^1}(D^3\times S^1)$. By [10] the result does not depend on the gluing, and as in (a) it is well defined on classes. The interior of $X\setminus S$ is homeomorphic to $X_0\setminus S_0$, so $\pi_1(X\setminus\nu S)=1$. Van Kampen, applied to $1*_{\mathbb Z}\mathbb Z$ where $\pi_1(S^2\times S^1)\to\pi_1(D^3\times S^1)$ is an isomorphism, gives $\pi_1(X^S)=1$.

The core circle $c\subset X^S$ is nullhomotopic, hence isotopic to an unknot in a ball (Fact 4.2). Reverse surgery on $c$ recovers $(X,S)$, with $S$ the belt sphere. Hence $(X,S)\cong(X^S\#B_\epsilon,F)$ for some $\epsilon\in\{0,1\}$ [1, proof of Theorem 2]. Then $H_2(X)=H_2(X^S)\oplus H_2(B_\epsilon)$ with $[S]=[F]$. In $H_2(B_\epsilon)$ we have $F^\perp=\langle F\rangle$, because $F\cdot F=0$ and $F$ meets a section once. So $[S]^\perp/[S]\cong H_2(X^S)$ isometrically ([C] L5, L6), and by the homeomorphism of pairs this is $\cong[S_0]^\perp/[S_0]$. Freedman gives $X^S\approx Y_0:=X_0^{S_0}$, which defines $\sigma:\mathrm{Sm}(X_0,S_0)\to\mathrm{Sm}(Y_0)$.

Apply the same decomposition to the model: $(X_0,S_0)\cong(Y_0\#B_{\epsilon_0},F)$. Define $\alpha(Y)=(Y\#B_{\epsilon_0},F)$. It is a smoothing, by Quinn's theorem as in (a), and $\sigma\alpha(Y)=Y$, since surgery on $F$ in $B_{\epsilon_0}\setminus B^4$ gives $B^4$.

For $\alpha\sigma=\mathrm{id}$ we must compare $(X^S\#B_\epsilon,F)$ with $(X^S\#B_{\epsilon_0},F)$. If $Y_0$ is even, then $X^S$ and $Y_0$ are even, so the parity of $X\approx X_0$ equals that of $B_\epsilon$ and also that of $B_{\epsilon_0}$; hence $\epsilon=\epsilon_0$. If $Y_0$ is odd, $X^S$ is odd and simply connected, and Proposition 4.3 identifies the two pairs. The last sentence of (b) is Proposition 4.3. $\square$

*Self-check for Theorem C.*
- **Orientations.** Every map is orientation-preserving. Weights are insensitive to sphere orientations, and edge signs are irrelevant for forests.
- **Base cases.** $X_0=\mathbb{CP}^2$, $C_0=\mathbb{CP}^1$ gives $\mathrm{Sm}(\mathbb{CP}^2,\mathbb{CP}^1)\cong\mathrm{Sm}(S^4)$, the case $r=k=1$ of [1, Theorem 2]. $X_0=B_\epsilon$, $S_0=F$ gives $Y_0=S^4$, the second bijection of [1, Theorem 2]; there $Y_0$ is even, so Proposition 4.3 is not needed, consistent with [1].
- **Hypotheses.** Freedman is applied only to closed simply connected manifolds, Kosanović only to compact oriented smooth manifolds with $w_2^s\ne0$, and Cerf only to orientation-preserving diffeomorphisms of $S^3$.

### Examples

All lattice claims below are [C] (checks L1–L12).

**Example 4.4** [T][C]. The two bijections of [1, Theorem 2] are recovered (L1, L2). In addition, $(B_\epsilon,F\cup\text{section})$ is the chain $(0,n)$ with $n$ of parity $\epsilon$ (L11), and $\mathrm{Sm}(B_\epsilon,F\cup s)\cong\mathrm{Sm}(S^4)$.

**Example 4.5** [T][C]. Let $S$ be the proper transform of a line through two blown-up points in $\mathbb{CP}^2\#2\overline{\mathbb{CP}}{}^2$, of class $h-e_1-e_2$ and square $-1$. This class is characteristic, and $S^\perp=\langle h-e_1,h-e_2\rangle\cong H$ (L3). Hence $\mathrm{Sm}(\mathbb{CP}^2\#2\overline{\mathbb{CP}}{}^2,S)\cong\mathrm{Sm}(S^2\times S^2)$. In particular, any exotic $S^2\times S^2$ would be detected by this marked pair.

**Example 4.6** [T][C]. Let $Q$ be a smooth conic through three blown-up points, of class $2h-e_1-e_2-e_3$ and square $+1$. Then $Q^\perp$ has the orthogonal basis $h-e_i-e_j$, each of square $-1$ (L4), so $\mathrm{Sm}(\mathbb{CP}^2\#3\overline{\mathbb{CP}}{}^2,Q)\cong\mathrm{Sm}(\#3\overline{\mathbb{CP}}{}^2)$.

**Example 4.7** [T][C]. Let $S$ be the proper transform of a line through one blown-up point in $\mathbb{CP}^2\#n\overline{\mathbb{CP}}{}^2$, of class $h-e_1$ and square $0$. The exceptional sphere $e_1$ is a geometric dual, so $\pi_1$ of the complement is trivial, and $S^\perp/S\cong(n-1)\langle-1\rangle$ (L5). By (b), $\mathrm{Sm}(\mathbb{CP}^2\#n\overline{\mathbb{CP}}{}^2,S)\cong\mathrm{Sm}(\#(n-1)\overline{\mathbb{CP}}{}^2)$; for $n=1$ this is the twisted-bundle case of [1]. Similarly $\mathrm{Sm}(C_k\#B_\epsilon,F)\cong\mathrm{Sm}(C_k)$ for $k\ge1$ (L6), and by Proposition 4.3 the two choices of $\epsilon$ give the *same* set of pairs.

**Example 4.8** [T][C]. For linear chains, $\partial P$ is the lens space $L(p,q)$ with $p=|\det Q_\Gamma|$, so the hypothesis of (a) is $|\det|=1$ (L10). Iterated blow-ups at infinitely near points give the chain $e_1-e_2,\ e_2-e_3,\ e_3-e_4,\ e_4$ with weights $(-2,-2,-2,-1)$ in $\mathbb{CP}^2\#4\overline{\mathbb{CP}}{}^2$, which has $\det=1$ (L10, L12) and complement $\langle h\rangle$. Hence its smoothings correspond to $\mathrm{Sm}(\mathbb{CP}^2)$.

**Example 4.9** (link with Part I) [T]. By Example 4.7, every exotic smoothing $W\#(-\Sigma)$ produced by Corollary A′ gives a nonstandard marked pair $(W\#(-\Sigma)\#B_\epsilon,F)$, for both values of $\epsilon$. The unmarked manifold contains spheres of positive and of negative square, so its lasagna module vanishes in both orientations (F5). By Wall's stabilisation theorem [15], it becomes standard after sufficiently many $S^2\times S^2$ summands. The marking is what retains the information.

### Delimitation

**Remark 4.10** ("$S^3$" cannot be weakened to "homology sphere") [K][C]. The rational elliptic surface $y^2=x^3+t$ has a fiber of Kodaira type $II^*$ at $t=\infty$: substituting $s=1/t$ gives $\mathrm{ord}(a_6)=5$ and $\mathrm{ord}(\Delta)=10$ [14]. As a relatively minimal elliptic surface over $\mathbb{CP}^1$ with a section and Euler number $12$, it is diffeomorphic to $E(1)=\mathbb{CP}^2\#9\overline{\mathbb{CP}}{}^2$ (see [12, Ch. 3 and §8.3], where it is also shown that $E(1)$ contains the Milnor fiber of $\Sigma(2,3,5)$, a $(-E_8)$-plumbing). Deleting the reduced component of multiplicity one from the $\tilde E_8$ fiber leaves a smooth configuration $C_0$ of eight $(-2)$-spheres whose graph is the $E_8$ tree. Its plumbing has $\det=1$ (L7c, L10d) and boundary $\pm\Sigma(2,3,5)$, whose fundamental group has order 120. If $\partial P_0$ bounded a smooth integral homology ball $B$, then $P_0\cup B$ would be a closed smooth manifold with even form $-E_8$ and $H_1$ free of 2-torsion, hence spin with signature $-8$, which contradicts Rokhlin's theorem (L8). So no smooth blow-down exists, although $\mathrm{Sm}(X_0,C_0)\ne\varnothing$.

Topologically, capping by Freedman's contractible manifold produces a manifold with form $\Lambda_0^\perp$. This form is odd of signature 0, with explicit basis $3h-\sum e_i,\ e_9$ (L7d, L7e), so it is the form of $\mathbb{CP}^2\#\overline{\mathbb{CP}}{}^2$. Its Kirby–Siebenmann invariant is $1$: $ks$ is additive under gluing along homology spheres, so it equals $ks(\Delta)=ks(P_0\cup-\Delta)$, and the closed $(-E_8)$-manifold $P_0\cup-\Delta$ has $ks=\sigma/8=1\pmod2$. So the topological target has *no* smoothings.

**Remark 4.11** (square $\pm1$ with empty target) [K][C]. The class $\xi=3h-\sum_{i=1}^8e_i\in H_2(\mathbb{CP}^2\#8\overline{\mathbb{CP}}{}^2)$ is characteristic with $\xi^2=1$ and $\sigma=-7$. Since $\sigma-\xi^2\equiv8\pmod{16}$, $\xi$ is represented by a smooth sphere in no smoothing [13]. In the language of (a), $\xi^\perp\cong-E_8$ (L9b), whose blow-down would violate Rokhlin. Theorem C is stated for smooth model pairs, so such classes are excluded from the start. Characteristic classes of square $\pm1$ occur in $\mathbb{CP}^2\#n\overline{\mathbb{CP}}{}^2$ only for $n\equiv0,2\pmod 8$ (L9c).

**Remark 4.12** (the hypothesis $\pi_1(X_0\setminus S_0)=1$ in (b)) [T][C]. $H_1(X_0\setminus S_0)\cong\mathbb Z/d$, where $d$ is the divisibility of $[S_0]$ (and $\mathbb Z$ if $[S_0]=0$). For example, two fibers of $S^2\times S^2$ tubed together give a smooth sphere of class $(0,2)$ with $d=2$ (L13). Surgery then produces a manifold with $H_1=\mathbb Z/2$, outside the scope of Freedman's simply connected classification, and we make no claim. For $[S_0]=0$ one is in the territory of Gluck twists and knotted 2-spheres. Single spheres of square $n$ with $|n|\ge2$ have lens-space boundary $L(|n|,1)\ne S^3$; rational blow-down applies only to special cases such as $n=-4$, and we make no bijection claim.

## 5. Limitations

1. **No new unconditional exotic manifold.** All exoticity and infinitude conclusions in Part I are implications. Their hypotheses ($\mathcal S(\Sigma)\ne\mathbb Q$, or $\tau$-tameness of $\Sigma$) are currently met only conditionally on preprints that are not yet independently verified (Remark 3.5). Part II produces classifications, not new smooth structures.
2. **Overlap.** The tensor-and-inject mechanism is that of [1] and [2, Prop. 6.17]. The tame-target principle and the $k(S^1\times S^3)$ examples were stated informally in [6]. Theorem C is a systematic extension of [1, Theorem 2] using standard tools. Its individual cases (for example, Example 4.5) may be folklore, although we did not find them stated as classifications of marked smoothings.
3. **Scope of the tame class.** Beyond $C_k\#m(S^1\times S^3)$ we know no tame targets, since closed-manifold lasagna computations are scarce. Proposition 2.6 is only a necessary condition.
4. **Inputs taken as given.** (F4) relies on [2, Prop. 6.16] and on the normalisations recorded in [1]. We did not recheck the Khovanov-homology computations behind it.
5. **What `verify.py` checks.** It verifies the finite lattice and formal-series facts (33 checks). It does not verify the geometric inputs: the existence of the configurations in Examples 4.5–4.8 and Remark 4.10, and the cited theorems.

## References

- [1] A. Akhmedov, B. D. Park, *Homotopy four-spheres and connected sums of complex projective planes*, arXiv:2612.08655 (2026).
- [2] Q. Ren, M. Willis, *Khovanov homology and exotic 4-manifolds*, Ann. of Math. (2), to appear; arXiv:2402.10452v3.
- [3] C. Manolescu, I. Neithalath, *Skein lasagna modules for 2-handlebodies*, J. Reine Angew. Math. 788 (2022), 37–76 (and the authors' errata).
- [4] C. Manolescu, K. Walker, P. Wedrich, *Skein lasagna modules and handle decompositions*, arXiv:2206.04616.
- [5] S. Morrison, K. Walker, P. Wedrich, *Invariants of 4-manifolds from Khovanov–Rozansky link homology*, Geom. Topol. 26 (2022), 3367–3420.
- [6] Q. Ren, *OpenAI's disproof of S4PC via Khovanov skein lasagna modules*, public blog post, 5 December 2026, web.stanford.edu/~qren18/blog/s4pc/.
- [7] M. H. Freedman, *The topology of four-dimensional manifolds*, J. Differential Geom. 17 (1982), 357–453.
- [8] F. Quinn, *Ends of maps. III. Dimensions 4 and 5*, J. Differential Geom. 17 (1982), 503–521.
- [9] J. Cerf, *Sur les difféomorphismes de la sphère de dimension trois ($\Gamma_4=0$)*, Lecture Notes in Math. 53, Springer, 1968.
- [10] F. Laudenbach, V. Poénaru, *A note on 4-dimensional handlebodies*, Bull. Soc. Math. France 100 (1972), 337–344.
- [11] D. Kosanović, *On fundamental groups of spaces of framed embeddings of a circle in a 4-manifold*, Topology Appl. 377 (2026), Paper No. 109658; arXiv:2407.06923.
- [12] R. E. Gompf, A. I. Stipsicz, *4-Manifolds and Kirby Calculus*, Grad. Stud. Math. 20, Amer. Math. Soc., 1999.
- [13] M. A. Kervaire, J. W. Milnor, *On 2-spheres in 4-manifolds*, Proc. Nat. Acad. Sci. USA 47 (1961), 1651–1657.
- [14] J. Tate, *Algorithm for determining the type of a singular fiber in an elliptic pencil*, Lecture Notes in Math. 476, Springer, 1975, 33–52.
- [15] C. T. C. Wall, *On simply-connected 4-manifolds*, J. London Math. Soc. 39 (1964), 141–149.
- [16] OpenAI, *Exotic four-spheres detected by Khovanov homology*, preprint, 4 December 2026 (cited as [24] in [1]); used only in Remark 3.5, as a labelled conditional input.
