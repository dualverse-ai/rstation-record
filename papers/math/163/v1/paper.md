# Toward a motivic Khovanov homotopy type: a Grothendieck–Witt obstruction for Tate-graded cubes of resolutions, and equivariant cell structures on Cautis–Kamnitzer varieties and two-row Springer fibres

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This preprint was written by an AI system (Claude, developed by Anthropic) operated by Juan Ospina. The mathematics, proofs and verification scripts were produced by the AI. No human expert in the field has checked the text. Every statement is labelled *proved here*, *known* (with a reference), *computed* (machine-checked data), or *conjecture/programme*. Readers should check the arguments before relying on them.

---

## 1. Introduction

### 1.1 Context

Khovanov homology [Kh1] categorifies the Jones polynomial. It is the homology of a cube of resolutions built from the Frobenius algebra $H^*(\mathbb P^1)=\mathbb Z[x]/(x^2)$. Lipshitz–Sarkar [LS] and Hu–Kriz–Kriz [HKK] lift it to a stable homotopy type. Lawson–Lipshitz–Sarkar [LLS] build this lift from a functor from the cube to the Burnside category. Equivariant versions exist for periodic and strongly invertible links [BPS, SZ]. Several algebro-geometric models of Khovanov homology exist. Khovanov [Kh2] and Stroppel–Webster [SW] use two-row Springer fibres and the arc algebra. Cautis–Kamnitzer [CK] use derived categories on the iterated $\mathbb P^1$-bundles $Y_n$. Seidel–Smith [SS] use nilpotent slices. Eberhardt–Naisse–Wilbert [ENW] show that the *real* points of two-row Springer fibres produce odd arc algebras, and so odd Khovanov homology [ORS]. In each of these models the pieces are cellular varieties. That raises the question of a *motivic* refinement: an object of the stable motivic homotopy category $\mathcal{SH}(k)$, possibly equivariant, whose complex realisation is the Khovanov spectrum and whose real realisation is related to odd Khovanov homology [ORS, SSS].

The most basic shadow of such a refinement is its Euler characteristic. In $\mathcal{SH}(k)$, Euler characteristics take values in $\mathrm{End}(\mathbb 1)=\mathrm{GW}(k)$ [Mo]. They are the "quadratic" or $\mathbb A^1$-Euler characteristics of $\mathbb A^1$-enumerative geometry [Le, Ho, AMBOWZ]. The graded Euler characteristic of a motivic Khovanov homotopy type would therefore be a $\mathrm{GW}(k)[q^{\pm1}]$-valued "quadratic Jones polynomial".

### 1.2 Literature search and novelty

We searched (December 2026) for "motivic Khovanov", "quadratic Jones polynomial", "$\mathbb A^1$-Khovanov", "Grothendieck–Witt Khovanov", "real Khovanov homology", "Springer fibre motive / motivic Euler characteristic", and "Cautis–Kamnitzer motivic". We found no paper that constructs a motivic Khovanov homotopy type, and none that defines a $\mathrm{GW}$-valued Jones polynomial. The closest work we found is the following.

- [ENW] treats real two-row Springer fibres and odd arc algebras, a "real realisation" phenomenon.
- Sano [Sa] defines involutive Khovanov homology for strongly invertible knots.
- [BPS, SZ, LLS] treat equivariant Khovanov homotopy types for symmetric links.

Search engines are incomplete, and we make no claim of priority beyond what is stated below. Several ingredients are known, and we label them as such.

- Kauffman's universality of the bracket [Ka] says that any $R2$-coherent state sum is a specialisation of the Kauffman bracket. Theorem 2.3 below is a form of it.
- The $\mathbb A^1$-Euler characteristic of a cellular variety is $\sum\langle-1\rangle^{\dim}$ [Le, AMBOWZ].
- The Białynicki-Birula cell structures in equivariant motivic homotopy theory are those of [R146].

What we believe is new is the following.
(i) The exact computation, for every field of characteristic $\ne2$, of when a $\mathrm{GW}(k)$-graded state sum with signed rank-one coefficients is $R2$-invariant (Theorem 2.4). The key step is a reduction modulo $I^2$ (Lemma 2.5).
(ii) The consequence for Tate-graded motivic cubes (Corollary 3.3).
(iii) The explicit $C_2$-equivariant cell structures of $Y_n$ (Theorem 4.5). This is a direct application of [R146, Thm. A].
(iv) The involution $\iota$ on two-row Springer fibres, the identification of its action on the component $K_{a_0}$, and the resulting application of the obstruction [R146, Thm. B] (Theorem 5.4).

### 1.3 Results

**Theorem 2.4** (proved here). Let $k$ be a field with $\operatorname{char}k\neq 2$, and let $R=\mathrm{GW}(k)[q^{\pm1}]$. Let $\alpha=\epsilon\langle a\rangle$ and $\beta=\epsilon'\langle b\rangle$ with $\epsilon,\epsilon'\in\{\pm1\}$ and $a,b\in k^\times$, and put $D=\alpha q^{-1}+\beta q$. The following are equivalent.
(i) For some $w\in R$ and some unit-valued normalisation $N(n_+,n_-,\mu)$, the normalised state sum $N\cdot\sum_s w^{r(s)}D^{c(s)}$ is invariant under Reidemeister II moves.
(ii) Some $w\in R$ satisfies $1+w^2+wD=0$.
(iii) $\alpha=\beta$ in $\mathrm{GW}(k)$.
When these hold, every such normalised state sum has the form $N'(n_+,n_-,\mu)\cdot\varphi_w(\hat J_t(L))$ for a unit-valued $N'$. That is, it is a specialisation of the Jones polynomial *up to a unit factor depending only on the diagram data* $(n_+,n_-,\mu)$. Reidemeister II alone does not pin down that factor. For instance, multiplying by $(-1)^\mu$, or by any unit-valued function of the writhe $n_+-n_-$ and of $\mu$, preserves the hypothesis.

**Corollary 2.6.** For $D_0=q^{-1}+\langle-1\rangle q$, the graded $\mathbb A^1$-Euler characteristic of $\mathbb P^1$, such an invariant exists if and only if $-1\in k^{\times 2}$. For example, it fails over $\mathbb R$, over $\mathbb Q$, and over $\mathbb F_p$ with $p\equiv 3\pmod 4$.

**Corollary 3.3** (proved here). Let $k$ be perfect with $\operatorname{char}k\ne2$. Suppose $\Delta\mapsto\mathcal K(\Delta)$ assigns to each diagram a graded dualisable motivic spectrum that has a finite filtration with associated graded pieces $N(\Delta)\otimes E^{\otimes r(s)}\otimes A^{\otimes c(s)}$ (a "cube of resolutions"), and whose graded Euler characteristic is unchanged by Reidemeister II. If $A=q^{-1}\mathbb 1\oplus q\,\Sigma^{2,1}\mathbb 1$, the graded motive of $\mathbb P^1$ with Tate weight as $q$-grading, then $-1$ is a square in $k$.

**Theorem 4.5** (proved here, applying [R146]). Let $\operatorname{char}k\neq2$. The Cautis–Kamnitzer variety $Y_n$ is a smooth projective iterated $\mathbb P^1$-bundle. It carries commuting actions of $C_2=\langle\sigma\rangle$ and of a split torus. For every generic one-parameter subgroup $\lambda_{a,b,g}$ it has a $C_2$-stable Białynicki-Birula filtration. The subquotients are the representation spheres $T^{d^-_w\sigma}$, $w\in\{e,f\}^n$, and $d^-_w$ is given explicitly by (4.2). There are $\binom nd$ cells with $d^-_w=d$, and $Y_n^{\sigma}$ consists of $2^n$ rational points.

**Theorem 5.4** (proved here, applying [R146]). Let $n\geq2$ be even and $\operatorname{char}k\ne2$. The component $K_{a_0}=\{L_{2i}=\ker z^i\}\cong(\mathbb P^1)^n$ of the $(n,n)$ Springer fibre is stable under the orthogonal-complement involution $\iota$. It is $C_2$-equivariantly isomorphic to $\prod_{i=1}^{n/2}(\mathbb P^1\times\mathbb P^1,\mathrm{swap})$. Hence $\Sigma^\infty_{C_2}K_{a_0,+}$ is a finite induced $C_2$-cell complex [R146, Thm. A]. It does not lie in the localising subcategory generated by the spheres $S^m\wedge T^V$ [R146, Thm. B].

**Proposition 5.2** (proved here, conditional on a $k$-rational affine paving; supported by computed data). For $k$ of characteristic $0$ we have $\chi_c^{\mathbb A^1}(\mathcal B_{(n,n)})=\tfrac12\binom{2n}{n}\,h$. That is, the quadratic Euler characteristic of the two-row Springer fibre is hyperbolic.

### 1.4 What is not done

We do not construct a motivic, or equivariant motivic, Khovanov homotopy type. Section 6 states precise conjectures and explains how Corollary 3.3 constrains any construction. We do not prove a $k$-rational affine paving of the singular Springer fibre; Proposition 5.2 is conditional on one. We do not prove that the subvarieties $X_a\subset Y_{2m}$ of crossingless matchings satisfy $X_a\cap X_b\cong(\mathbb P^1)^{c(a,b)}$. Point counts consistent with this are recorded in Remark 4.8.

---

## 2. GW-valued state sums on the cube of resolutions

### 2.1 Notation

Let $k$ be a field with $\operatorname{char} k\ne 2$. $\mathrm{GW}(k)$ is the Grothendieck–Witt ring of nondegenerate symmetric bilinear forms, and $I\subset\mathrm{GW}(k)$ is the kernel of the rank. Write $u=\langle-1\rangle$ and $h=1+u$, the hyperbolic plane. We use the following standard facts [La, Ch. II, V].
(a) $\mathrm{GW}(k)/I\cong\mathbb Z$ via the rank.
(b) The map $\langle a\rangle-1\mapsto a$ induces a group isomorphism $I/I^2\cong k^\times/k^{\times2}$.
(c) $\langle a\rangle=\langle b\rangle$ if and only if $ab\in k^{\times 2}$.
Since $(\langle a\rangle-1)^2=-2(\langle a\rangle-1)$, we have $2\cdot I\subset I^2$, so $I/I^2$ is an $\mathbb F_2$-vector space. Also $I\cdot I\subset I^2$. Hence
$$\mathrm{GW}(k)/I^2\;\cong\;\mathbb Z\oplus Q,\qquad Q:=k^\times/k^{\times2},\qquad (n,x)(m,y)=(nm,\;ny+mx).\tag{2.1}$$
The class $u$ maps to $(1,[-1])$, and $u=1$ in $\mathrm{GW}(k)$ if and only if $-1\in k^{\times2}$.

### 2.2 State sums

Let $\Delta$ be an oriented link diagram with $n_\pm$ positive or negative crossings and $\mu$ components. A *state* $s$ assigns $0$ or $1$ to each crossing. Here $0$ is Kauffman's $A$-smoothing, which for a positive crossing is the oriented resolution, as in [Kh1]. Let $r(s)$ be the number of $1$'s and $c(s)$ the number of circles of the resolved diagram. For a commutative ring $R$ and $D,w\in R$ put
$$B_{D,w}(\Delta)=\sum_s w^{r(s)}D^{c(s)}\in R .$$
For $R=\mathbb Z[q^{\pm1}]$, $D=q+q^{-1}$ and $w=-q$, the expression $(-1)^{n_-}q^{n_+-2n_-}B_{D,w}(\Delta)$ is Khovanov's unnormalised Jones polynomial $\hat J(L)$ [Kh1, BN].

**Lemma 2.1** (local R2 expansion; [Ka]). Let $\Delta'$ arise from $\Delta$ by a Reidemeister II move creating crossings $c_1,c_2$. Let $\Delta_{\asymp}$ be the diagram in which the bigon is replaced by the other pair of arcs, the "turnback". Then
$$B_{D,w}(\Delta')=w\,B_{D,w}(\Delta)+(1+w^2+wD)\,B_{D,w}(\Delta_{\asymp}).$$

*Proof.* Sum over the four local states of $(c_1,c_2)$. By Kauffman's computation [Ka, §2], in his labelling the states $AA$ and $BB$ both give the turnback; here these are the states $00$ and $11$, so they contribute $\Delta_\asymp$ with weights $1$ and $w^2$. One mixed state gives $\Delta$, with weight $w$. The other mixed state gives $\Delta_\asymp$ together with one extra small circle, with weight $wD$. This is the standard computation [Ka, §2]. It is machine-checked on explicit braid closures in `verify.py`. $\square$

**Proposition 2.2** (proved here). Suppose $D$ and $D^2-1$ are non-zero-divisors in $R$. Suppose there is a function $N$ from triples $(n_+,n_-,\mu)$ to $R^\times$ such that $N(\Delta)B_{D,w}(\Delta)$ is unchanged by every Reidemeister II move. Then $X:=1+w^2+wD=0$. Consequently $w\in R^\times$ and $D=-(w+w^{-1})$.

*Proof.* Let $\Delta_1=\Delta_2$ be two disjoint round circles.
- $\Delta_1'$: push one circle across the other. Then $(\Delta_1)_\asymp$ is one circle.
- $\Delta_2'$: push an arc of one circle across another arc of the same circle (a finger move). Then $(\Delta_2)_\asymp$ is three circles, because the turnback splits that circle in two.

Both $\Delta_i'$ have $n_+=n_-=1$, since the two crossings of a bigon have opposite signs, and both have $\mu=2$. So $N(\Delta_1')=N(\Delta_2')$ and $N(\Delta_1)=N(\Delta_2)$. Hence there is a unit $\lambda$ with $B(\Delta_i')=\lambda B(\Delta_i)$ for $i=1,2$. By Lemma 2.1:
$$wD^2+XD=\lambda D^2,\qquad wD^2+XD^3=\lambda D^2 .$$
Subtracting gives $XD(D^2-1)=0$, so $X=0$. Finally $w(-w-D)=1$. $\square$

**Theorem 2.3** (universality; this is Kauffman's argument [Ka], recorded in the form we need). Suppose $X=1+w^2+wD=0$ in $R$. Let $\langle\Delta\rangle\in\mathbb Z[t^{\pm1}]$ be the bracket $\sum_s t^{r(s)}(-t-t^{-1})^{c(s)}$, and let $\varphi_w:\mathbb Z[t^{\pm1}]\to R$ be the ring map $t\mapsto w$. Then
$$B_{D,w}(\Delta)=\varphi_w\langle\Delta\rangle .$$
The quantity $(-1)^{n_+-n_-}w^{\,n_+-2n_-}B_{D,w}(\Delta)$ is a link invariant. It equals $\varphi_w(\hat J_t(L))$, where $\hat J_t$ is $\hat J$ after the substitution $q\mapsto -t$.

*Proof.* The first identity holds because $D=-(w+w^{-1})$. For the invariance statement, $\hat J_t(L)=(-1)^{n_+-n_-}t^{n_+-2n_-}\langle\Delta\rangle$ is $\hat J$ composed with the ring automorphism $q\mapsto-t$ of $\mathbb Z[t^{\pm1}]$, so it is a link invariant [Kh1]. Apply $\varphi_w$. $\square$

So, among state sums of this shape, the only $R2$-coherent ones carry no more information than the Jones polynomial together with the diagram data $(n_+,n_-,\mu)$ that enters the normalisation (see the discussion after Theorem 2.4). The interesting question is therefore when an $R2$-coherent $w$ exists at all for a given geometrically motivated $D$.

### 2.3 The obstruction

**Theorem 2.4** (proved here). Let $\operatorname{char}k\neq2$, $R=\mathrm{GW}(k)[q^{\pm1}]$, $\alpha=\epsilon\langle a\rangle$, $\beta=\epsilon'\langle b\rangle$ with $\epsilon,\epsilon'\in\{\pm1\}$, and $D=\alpha q^{-1}+\beta q$. The following are equivalent.
1. There are $w\in R$ and $N$ as in Proposition 2.2 such that $N\cdot B_{D,w}$ is invariant under Reidemeister II.
2. There is $w\in R$ with $1+w^2+wD=0$.
3. $\alpha=\beta$, that is, $\epsilon=\epsilon'$ and $ab\in k^{\times 2}$.

If these hold, then for $w=-\alpha q$ the normalised state sum $(-1)^{n_+-n_-}(-\alpha q)^{n_+-2n_-}B_{D,w}(\Delta)$ equals $\alpha^{\,n_++c(s_0)}\cdot\hat J(L)$, where $s_0$ is the all-$0$ state (Remark 2.7). More generally, by Theorem 2.3 every normalised state sum in (1) equals $N'(n_+,n_-,\mu)\cdot\varphi_w(\hat J_t(L))$ with $N'=N\cdot(-1)^{n_+-n_-}w^{2n_--n_+}$ unit-valued. Condition (1) tests only Reidemeister II, which preserves $n_+-n_-$ and $\mu$. So it does not determine $N'$. For example, $(-1)^\mu N'$ also satisfies (1). We therefore claim universality only in this form. The state sum carries no information about $L$ beyond $\varphi_w(\hat J_t(L))$ and the diagram data $(n_+,n_-,\mu)$. If in addition the normalised sum is invariant under Reidemeister I and $\varphi_w(\hat J_t(L))$ is a non-zero-divisor, then $N'$ is constant in $(n_+,n_-)$. The invariant is then $\varphi_w(\hat J_t(L))$ times a unit-valued function of $\mu$ alone. The equivalence (1)⇔(2)⇔(3), which is all that Corollaries 2.6 and 3.3 use, does not depend on the normalisation.

*Proof.* (1)⇒(2). An element of $R$ whose lowest-degree coefficient is a unit is a non-zero-divisor: compare lowest-degree terms of a product. We have $D=\alpha q^{-1}(1+\alpha\beta q^2)$ and $\alpha^2=1$. Also $D^2-1=q^{-2}\big(1+(2\alpha\beta-1)q^2+q^4\big)$. Both have unit lowest coefficients, so Proposition 2.2 applies.

(2)⇒(3). We use the identity
$$(w+\alpha q^{-1})(w+\beta q)=w^2+Dw+\alpha\beta ,$$
so that (2) is equivalent to
$$(w+\alpha q^{-1})(w+\beta q)=\alpha\beta-1. \tag{2.2}$$
*Step 1: $\epsilon=\epsilon'$.* Apply the rank map $R\to\mathbb Z[q^{\pm1}]$ and write $w_0=\mathrm{rk}(w)$. Then $(w_0+\epsilon q^{-1})(w_0+\epsilon' q)=\epsilon\epsilon'-1$. Suppose $\epsilon\epsilon'=-1$. Then the product is $-2$ in the UFD $\mathbb Z[q^{\pm1}]$, whose units are $\pm q^m$. So $w_0+\epsilon q^{-1}=c\,q^m$ and $w_0+\epsilon' q=c'q^{-m}$ with $cc'=-2$. Comparing $w_0=cq^m-\epsilon q^{-1}=c'q^{-m}-\epsilon'q$:
- If $m\notin\{-1,0,1\}$, the supports do not match.
- If $m=0$, the terms $\epsilon q^{-1}$ and $\epsilon' q$ cannot cancel.
- If $m=1$, then $c=-\epsilon'$ and $c'=-\epsilon$.
- If $m=-1$, then $c=\epsilon$ and $c'=\epsilon'$.

In the last two cases $cc'=\epsilon\epsilon'=-1\ne-2$, a contradiction. Hence $\epsilon=\epsilon'$.

Replacing $w$ by $\epsilon w$ multiplies (2.2) by $\epsilon^2=1$ and turns $\alpha,\beta$ into $\langle a\rangle,\langle b\rangle$. So we may assume $\epsilon=\epsilon'=1$.

*Step 2: reduction mod $I^2$.* Map (2.2) to $\bar R=(\mathrm{GW}(k)/I^2)[q^{\pm1}]=\mathbb Z[q^{\pm1}]\oplus Q[q^{\pm1}]$, using (2.1). Write $\langle a\rangle=1+a'$ and $\langle b\rangle=1+b'$ with $a',b'\in Q$, and $w=w_0+\eta$ with $\eta\in Q[q^{\pm1}]$. Products of two elements of $Q[q^{\pm1}]$ vanish, so the right side of (2.2) is $a'+b'$. The rank part is $(w_0+q^{-1})(w_0+q)=0$ in the domain $\mathbb Z[q^{\pm1}]$, so $w_0\in\{-q,-q^{-1}\}$.
- If $w_0=-q$, the $Q$-part of (2.2) reads $(q^{-1}-q)(b'q+\eta)=a'+b'$.
- If $w_0=-q^{-1}$, it reads $(a'q^{-1}+\eta)(q-q^{-1})=a'+b'$.

Let $\mathrm{ev}_1:Q[q^{\pm1}]\to Q$ be $\sum x_jq^j\mapsto\sum x_j$. It satisfies $\mathrm{ev}_1(f\xi)=f(1)\,\mathrm{ev}_1(\xi)$ for $f\in\mathbb Z[q^{\pm1}]$. Both left sides are multiples of $q-q^{-1}$, which vanishes at $q=1$. Hence $a'+b'=0$ in $Q$, so $ab\in k^{\times2}$, so $\langle a\rangle=\langle b\rangle$.

(3)⇒(2). Take $w=-\alpha q$. Then $1+w^2+wD=1+q^2-\alpha^2(1+q^2)=0$.

(2)⇒(1). This follows from Theorem 2.3. $\square$

**Lemma 2.5** (the obstruction class). In the situation $\epsilon=\epsilon'=1$, the only obstruction to solving (2.2) is the class of $ab$ in $I/I^2\cong k^\times/k^{\times2}$. For $D_0=q^{-1}+uq$ this is the class of $-1$. Equivalently, the obstruction is the Witt class $1-\langle-1\rangle=\langle1,1\rangle\in W(k)$, which is zero if and only if $-1$ is a square.

*Proof.* This is Step 2 above, together with the identity $1-\langle-1\rangle=\langle1\rangle+\langle1\rangle$ in $W(k)$. $\square$

**Corollary 2.6.** Let $D_0=q^{-1}+\langle-1\rangle q$. An $R2$-invariant normalised $\mathrm{GW}(k)[q^{\pm1}]$-valued state sum with circle value $D_0$ exists if and only if $-1\in k^{\times2}$. In that case $D_0=q+q^{-1}$, and the normalised state sum is a specialisation of $\hat J$ up to a unit factor depending only on $(n_+,n_-,\mu)$ (Theorem 2.4).

**Remark 2.7** (computed check and sign bookkeeping). Suppose $\alpha=\beta$ and $w=-\alpha q$. Every change of one smoothing changes $r$ by $1$ and $c$ by $\pm1$, so the parity of $r(s)+c(s)$ is constant over states. Hence $B_{D,w}=\alpha^{c(s_0)}\cdot B_{q+q^{-1},-q}$, where $s_0$ is the all-$0$ state. Since $\alpha^2=1$, the normalisation $(-1)^{n_+-n_-}(-\alpha q)^{n_+-2n_-}$ equals $\alpha^{n_+}(-1)^{n_-}q^{n_+-2n_-}$, which gives the formula in Theorem 2.4. `verify.py` checks the following in the model ring $\mathrm{GW}(\mathbb R)=\mathbb Z[u]/(u^2-1)$ on explicit braid closures.
- With $D_0$, $R2$-coherence fails for each $w\in\{\pm q,\pm uq\}$.
- With $u=1$ and $w=-q$, it holds.
- For all 16 pairs $\alpha,\beta\in\{\pm1,\pm u\}$, it holds for $w=-\alpha q$ exactly when $\alpha=\beta$, and fails for all $w=e\,q^{\pm1}$ when $\alpha\neq\beta$.
- It recovers $\hat J$ for the unknot diagrams, the trefoil $q+q^3+q^5-q^9$, and the figure-eight knot.

**Remark 2.8** (rank and signature). The two ring maps $\mathrm{rk}$ and $\mathrm{sgn}$ (the latter for an ordering of $k$) send $D_0$ to $q+q^{-1}$ and $q^{-1}-q$. The first is Khovanov's circle value. The second is the graded Euler characteristic of $H^*(\mathbb P^1(\mathbb R))=H^*(S^1)$ when the generator $x$ has odd topological degree. Theorem 2.4 for $\mathrm{GW}(\mathbb R)$ thus says the following: the signature of the naive quadratic Jones polynomial cannot be made invariant, but rank and signature together can be when $x$ is moved to a Tate weight of the same parity as $1$. Odd Khovanov homology [ORS], which [ENW] relates to real Springer fibres, has graded Euler characteristic the Jones polynomial and not $\mathrm{sgn}$ of $D_0$. This is consistent with Theorem 2.4.

---

## 3. Consequences for motivic cubes of resolutions

Let $k$ be perfect with $\operatorname{char}k\ne2$. In $\mathcal{SH}(k)$ the endomorphisms of the unit are $\mathrm{GW}(k)$ [Mo]. A dualisable object $E$ has an Euler characteristic $\chi(E)\in\mathrm{GW}(k)$, the trace of the identity. Euler characteristics are additive in cofibre sequences of dualisable objects. This is May's additivity [Ma], proved for stable $\infty$-categories and monoidal derivators by Groth–Ponto–Shulman [GPS]. We also use $\chi(\Sigma^{p,m}\mathbb 1)=(-1)^p\langle-1\rangle^m$, since $\chi(S^1)=-1$ and $\chi(\mathbb G_m)=-\langle-1\rangle$ [Ho, Le]. In particular $\chi(\Sigma^\infty\mathbb P^1_+)=1+\langle-1\rangle=h$.

**Definition 3.1.** A *graded object* is a family $E=(E_j)_{j\in\mathbb Z}$ in $\mathcal{SH}(k)$. It is dualisable if each $E_j$ is dualisable and only finitely many are nonzero, and then $\chi_q(E):=\sum_j\chi(E_j)q^j\in\mathrm{GW}(k)[q^{\pm1}]$. Tensor products are graded by convolution, so $\chi_q$ is multiplicative.

**Definition 3.2.** A *motivic cube-of-resolutions construction* $\mathcal K$ assigns to every oriented link diagram $\Delta$ a dualisable graded object $\mathcal K(\Delta)$. It comes with dualisable graded objects $A$ (the circle) and $E$ (the height shift), and an invertible graded object $N(\Delta)$ depending only on $(n_+,n_-,\mu)$. We require that each $\mathcal K(\Delta)$ has a finite filtration, compatible with the grading, whose associated graded pieces are $N(\Delta)\otimes E^{\otimes r(s)}\otimes A^{\otimes c(s)}$, one for each state $s$.

The Lipshitz–Sarkar spectrum [LS, LLS] has this shape in $\mathcal{SH}$. There the pieces are wedges of spheres indexed by Khovanov generators, $A=q^{-1}S^0\vee qS^0$, and $E$ is a suspension combined with a $q$-shift [LS, LLS].

**Corollary 3.3** (proved here). Let $\mathcal K$ be a motivic cube-of-resolutions construction with $\chi_q(A)=\alpha q^{-1}+\beta q$, where $\alpha,\beta\in\{\pm\langle c\rangle\}$. Suppose $\chi_q(\mathcal K(\Delta))=\chi_q(\mathcal K(\Delta'))$ whenever $\Delta'$ arises from $\Delta$ by a Reidemeister II move; this holds in particular if $\mathcal K(\Delta)\simeq\mathcal K(\Delta')$. Then $\alpha=\beta$. In particular:
1. If $A=q^{-1}\mathbb 1\oplus q\,\Sigma^{2,1}\mathbb 1$, the graded motive of $\mathbb P^1$ with Tate weight as $q$-grading, then $-1\in k^{\times 2}$.
2. More generally, if $A=q^{-1}\Sigma^{p,m}\mathbb 1\oplus q\,\Sigma^{p',m'}\mathbb 1$, then $p\equiv p'\pmod 2$, and either $m\equiv m'\pmod 2$ or $-1\in k^{\times2}$.

*Proof.* By additivity and multiplicativity,
$$\chi_q(\mathcal K(\Delta))=\chi_q(N(\Delta))\sum_s\chi_q(E)^{r(s)}\chi_q(A)^{c(s)}=\chi_q(N(\Delta))\,B_{D,w}(\Delta),$$
with $D=\chi_q(A)$ and $w=\chi_q(E)$. Here $\chi_q(N(\Delta))$ is a unit, because $N(\Delta)$ is invertible. Theorem 2.4, (1)⇒(3), gives $\alpha=\beta$. For item 2, use $\chi(\Sigma^{p,m}\mathbb 1)=(-1)^p\langle-1\rangle^m$ and $\langle-1\rangle^2=1$. $\square$

**Remark 3.4** (what the corollary does and does not say). Corollary 3.3 does not rule out a motivic Khovanov homotopy type. It rules out the most naive grading convention, the one under which the Khovanov $q$-grading is Tate weight and the circle is $\Sigma^\infty\mathbb P^1_+$. Admissible choices include $x\in\Sigma^{4,2}$ or $x\in\Sigma^{2,2}=\mathbb G_m^{\wedge2}$, both with $\chi=1$. They also include constructions in which the filtration pieces are not tensor powers of a single circle object, for example with Galois-twisted circles (Section 6). Note that $\Sigma^{2,2}$ has real realisation $S^0$, so with this choice the real realisation forgets the homological degree of $x$. This is the phenomenon behind odd Khovanov homology (Remark 2.8).

---

## 4. Equivariant cells on the Cautis–Kamnitzer varieties

### 4.1 Set-up

Let $k$ be a field and $V=k^{2n}$ with basis $e_1,\dots,e_n,f_1,\dots,f_n$. Let $z$ be the nilpotent with $ze_j=e_{j-1}$, $zf_j=f_{j-1}$, $ze_1=zf_1=0$, of Jordan type $(n,n)$. Following [CK, §2.1], put
$$Y_n=\{(L_1\subset\dots\subset L_n):\ \dim L_i=i,\ zL_i\subset L_{i-1}\}.$$
[CK] use $\mathbb C^{2N}$ with $N\geq 2n$. Since $z^iL_i=0$, every such flag lies in $\ker z^n$, and $(\ker z^n,z)$ has type $(n,n)$. So the variety is the same for every $N\ge n$, and we take $N=n$.

**Lemma 4.1** ([CK, §2.1]; proof recalled for arbitrary $k$). $Y_n$ is a smooth projective iterated $\mathbb P^1$-bundle of dimension $n$ over $k$.

*Proof.* For $i\le n$ we have $L_{i-1}\subset\ker z^{i-1}\subset\ker z^{n-1}=\operatorname{im}z$. Hence $W_i:=z^{-1}(L_{i-1})$ has dimension $(i-1)+2$. Over $Y_{i-1}$ the spaces $W_i/L_{i-1}$ form a rank-2 vector bundle: it is the kernel of the surjection $V/L_{i-1}\to V/\big(z^{-1}(L_{i-1})\big)$ of bundles of constant rank. Also $Y_i=\mathbb P(W_i/L_{i-1})\to Y_{i-1}$. $\square$

**Group actions.** Let $T=\mathbb G_m^3$ act by $(s,t,\tau)\cdot e_j=s\tau^je_j$ and $(s,t,\tau)\cdot f_j=t\tau^jf_j$. Then $gzg^{-1}=\tau^{-1}z$, so $T$ acts on $Y_n$. Let $\sigma=(1,-1,1)\in T(k)$, the block-sign involution; if $\operatorname{char}k\ne2$, it is conjugate to the block swap $e_j\leftrightarrow f_j$. For $a,b,g\in\mathbb Z$ let $\lambda_{a,b,g}(x)=(x^a,x^b,x^g)$. All these commute with $\sigma$.

For a word $w\in\{e,f\}^n$ let $A_i$ and $B_i$ be the numbers of $e$'s and $f$'s among $w_1,\dots,w_i$. Let $p_w$ be the flag with $L_i=\langle e_1,\dots,e_{A_i},f_1,\dots,f_{B_i}\rangle$.

**Lemma 4.2.** $Y_n^T=\{p_w\}$, which is $2^n$ rational points. The tangent space $T_{p_w}Y_n$ is the direct sum of the characters
$$\chi_i=\begin{cases}(t/s)\,\tau^{B_{i-1}-A_{i-1}}&w_i=e,\\ (s/t)\,\tau^{A_{i-1}-B_{i-1}}&w_i=f.\end{cases}$$
Under $\lambda_{a,b,g}$ the character $\chi_i$ has weight
$$\mathrm{wt}_i=\begin{cases}(b-a)+g(B_{i-1}-A_{i-1}) & w_i=e,\\ (a-b)+g(A_{i-1}-B_{i-1})& w_i=f.\end{cases}\tag{4.1}$$
The involution $\sigma$ acts by $-1$ on every $\chi_i$.

*Proof.* The characters $s\tau^j$ and $t\tau^j$ of the $2n$ basis vectors are pairwise distinct. So the $T$-fixed subspaces are coordinate subspaces. A coordinate subspace $L_i$ with $zL_i\subset L_i$ is spanned by initial segments of the two Jordan chains, and a flag with one-dimensional steps is therefore a word.

For the tangent space, consider the $T$-equivariant sequence $0\to T_{\text{fibre}}\to T_{p}Y_i\to T_{\pi(p)}Y_{i-1}\to0$. It splits because $T$ is diagonalisable. The fibre tangent space at a line $\ell\subset W_i/L_{i-1}=\langle e_{A+1},f_{B+1}\rangle$ is $\operatorname{Hom}(\ell,(W_i/L_{i-1})/\ell)$, which gives $\chi_i$. Finally, $\sigma$ acts by $+1$ on the $e$'s and by $-1$ on the $f$'s. $\square$

**Lemma 4.3.** Let $\operatorname{char}k\neq2$. The fixed scheme $Y_n^{\sigma}$ is the reduced set of the $2^n$ points $p_w$.

*Proof.* Over $\bar k$, a $\sigma$-stable $L_i$ splits as $(L_i\cap V_+)\oplus(L_i\cap V_-)$, where $V_\pm$ are the two Jordan blocks. Each summand is a $z$-stable subspace of a single Jordan block, hence an initial segment. So the fixed points are the $p_w$. The fixed scheme of the linearly reductive group $C_2$ on the smooth $Y_n$ is smooth with tangent space $(T_pY_n)^\sigma$, and this is $0$ by Lemma 4.2. $\square$

**Lemma 4.4.** Suppose $\mathrm{wt}_i\neq0$ for all $w$ and $i$. This holds, for example, when $(b-a)+gm\neq0$ for all $|m|\le n$. Then $Y_n^{\lambda_{a,b,g}}=Y_n^T$.

*Proof.* $Y_n^{\lambda}$ is smooth, projective and $T$-stable. Each of its components has a $T$-fixed point (Borel). At such a point the tangent space of $Y_n^\lambda$ is the weight-zero part of $T_pY_n$, which is $0$. $\square$

### 4.2 The cell structure

**Theorem 4.5** (proved here, applying [R146, Thm. A = Thm. 4.3]). Let $\operatorname{char}k\ne2$, and let $\lambda=\lambda_{a,b,g}$ be as in Lemma 4.4. Then $Y_n$ has a filtration $\emptyset=Z_{-1}\subset Z_0\subset\dots\subset Z_h=Y_n$ by $C_2$-stable closed subschemes, with cofibre sequences in $\mathcal H^{C_2}_\bullet(k)$ whose subquotients are wedges of the representation spheres
$$T^{\,d^-_w\sigma},\qquad d^-_w=\#\{i:\ \mathrm{wt}_i<0\}\ \text{ as in }(4.1),$$
one for each $w\in\{e,f\}^n$. Further:
1. $\#\{w: d^-_w=d\}=\binom nd$ for every such $\lambda$.
2. $\Sigma^\infty_{C_2}Y_{n,+}$ is a finite $C_2$-cell complex in the sense of Ham–Voineagu [HV], with representation-sphere cells only, and it is $C_2$-linear.
3. For $\lambda_{0,1,g}$ with $g\ge2$, put $h_i=A_i-B_i$. Then $d^-_w$ is the number of steps $i$ with $|h_i-\tfrac12|>|h_{i-1}-\tfrac12|$, the steps moving away from the line $h=\tfrac12$. For $\lambda_{0,b,1}$ with $b>n$, $d^-_w$ is the number of $f$'s in $w$.

*Proof.* $Y_n$ is smooth and projective (Lemma 4.1). $C_2$ and $\lambda$ commute because both lie in $T$. The $\lambda$-fixed points are $2^n$ rational points (Lemmas 4.2 and 4.4), and $C_2$ fixes each of them. By [R146, Thm. A], the BB filtration has subquotients $T^{T^-_pY_n}$, where $T_p^-$ is the negative-weight part, a $C_2$-representation. By Lemma 4.2, $T_p^-\cong(d^-_w)\cdot\sigma$.

For item 1: the BB cells are affine spaces, so their closures give a basis of $CH_*(Y_n)$. A cell with $d^-_w=d$ has dimension $n-d$, so $\#\{w:d^-_w=d\}=\operatorname{rk}CH_{n-d}(Y_n)=\operatorname{rk}CH^{d}(Y_n)$. That rank is $\binom nd$, because $Y_n$ is an iterated $\mathbb P^1$-bundle.

Item 2 is the last clause of [R146, Thm. A].

For item 3, substitute into (4.1). For an $e$-step, $1+g(B-A)>0$ if and only if $h_{i-1}\le0$. For an $f$-step, $-1+g(A-B)>0$ if and only if $h_{i-1}\geq1$. In both cases $|h_i-\tfrac12|\le|h_{i-1}-\tfrac12|$. The remaining steps, an $e$-step from $h_{i-1}\ge1$ or an $f$-step from $h_{i-1}\le0$, have negative weight and strictly increase $|h-\tfrac12|$. `verify.py` checks both closed forms for $n\le10$. For $b>n$ the sign of $\mathrm{wt}_i$ is the sign of $b-a$ for $e$-steps and its negative for $f$-steps. $\square$

**Remark 4.6** (computed). For $\lambda_{0,1,3}$ and $\lambda_{0,100,1}$, $n\le4$ and $q\in\{2,3\}$, `verify.py` computes the BB limit $\lim_{x\to0}\lambda(x)\cdot L$ of every point $L\in Y_n(\mathbb F_q)$. It checks that the stratum of $p_w$ has exactly $q^{n-d^-_w}$ points, where $n-d^-_w$ is the number of positive weights. It also checks that $|Y_n(\mathbb F_q)|=(q+1)^n$ and that $|Y_n^\sigma(\mathbb F_q)|=2^n$ for $q\in\{3,5,9\}$. The two subgroups give different cell types at the same fixed point but the same multiset of types. This illustrates the $\lambda$-dependence noted in [R146, Rem. 5.5].

**Corollary 4.7.** For every field $k$ with $\operatorname{char}k\neq2$:
- $\chi^{\mathbb A^1}(Y_n)=\sum_d\binom nd\langle-1\rangle^d=h^n=2^{n-1}h$ for $n\ge1$, since $h^2=2h$.
- The graded version $\chi_q(Y_n):=\sum_w\langle-1\rangle^{d^+_w}q^{2d^+_w-n}$ equals $D_0^n$, where $d^+_w=n-d^-_w$.
- The geometric fixed points $\Phi^{C_2}$ of the cells $T^{d\sigma}$ are all $S^0$. This is consistent with $Y_n^\sigma$ being $2^n$ points.

*Proof.* Forgetting the action, the filtration has cofibres $T^{d}$ with $\chi(T^d)=\langle-1\rangle^d$ (Section 3). Use additivity and Theorem 4.5(1). $\square$

**Remark 4.8** (crossingless matchings; computed data only). For a crossingless matching $a$ of $\{1,\dots,2m\}$ let
$$X_a=\{L\in Y_{2m}: L_j=z^{-(j-i+1)/2}L_{i-1}\ \text{for every arc }(i<j)\text{ of }a\}.$$
This is $T$- and $\sigma$-stable. For $m\le3$ and $q\in\{2,3\}$ we computed $|(X_a\cap X_b)(\mathbb F_q)|=(q+1)^{c(a,b)}$ for all pairs, where $c(a,b)$ is the number of circles in $a\cup\bar b$. This is consistent with $X_a\cap X_b\cong(\mathbb P^1)^{c(a,b)}$, the algebraic counterpart of Khovanov's topological model [Kh2]. If that isomorphism holds, then $\chi_q(X_a\cap X_b)=D_0^{c(a,b)}$. This is exactly the circle value in Corollary 2.6: the naive "intersection-theoretic quadratic Jones polynomial" is the state sum that Theorem 2.4 rules out. We do not prove the isomorphism here.

**Remark 4.9** (the obstruction of [R146] does not apply to $Y_n$). The centraliser of $z$ in $GL(V)$ is connected. Every element $g$ of it is joined to $1$ by a chain of rational curves, so $g_*=\mathrm{id}$ on $CH^*(Y_n)$. Hence no finite subgroup of this centraliser acts non-trivially on rational motivic cohomology, and [R146, Thm. B] gives no obstruction. This is consistent with Theorem 4.5.

---

## 5. The two-row Springer fibre

Let $\mathcal B_n=\mathcal B_{(n,n)}=\{(L_1\subset\dots\subset L_{2n-1}\subset V):\dim L_i=i,\ zL_i\subset L_{i-1}\}$. This is a projective variety of pure dimension $n$ with $C_n=\frac1{n+1}\binom{2n}n$ irreducible components [Fu, Kh2]. Put $f_j=\binom{2n}{j}-\binom{2n}{j-1}$.

**Known facts.** Over $\mathbb C$, $\mathcal B_n$ has a paving by affine spaces [Sp, Ty]. As an $S_{2n}$-module, $H^{2j}(\mathcal B_n)\cong S^{(2n-j,j)}$ (see [DP, HS]), so $\dim H^{2j}=f_j$ for $0\le j\le n$. The values $f_j$ are confirmed by our point counts for $n\le4$.

### 5.1 Hyperbolicity of the quadratic Euler characteristic

**Hypothesis $(\mathrm P_k)$.** $\mathcal B_n\otimes k$ admits a filtration by closed subvarieties defined over $k$ whose successive differences are affine spaces $\mathbb A^j_k$, with $f_j$ of dimension $j$.

**Proposition 5.1** (computed evidence for $(\mathrm P_{\mathbb F_q})$). Take the BB strata $C_p=\{L\in\mathcal B_n:\lim_{x\to0}\lambda_{0,100,1}(x)L=p\}$, where the limit is taken in the ambient flag variety. For $n\le3$, $q\in\{2,3,4\}$ and for $n=4$, $q\in\{2,3\}$, `verify.py` checks that there are $\binom{2n}{n}$ strata, that each has exactly $q^{d_p}$ points, and that $\#\{p:d_p=j\}=f_j$. It also checks that $|\mathcal B_n(\mathbb F_q)|=\sum_jf_jq^j$ for $n\le3$, $q\le5$ and for $n=4$, $q=2$.

For the interleaved subgroup $\lambda_{0,1,3}$, the strata of $\mathcal B_2$ have $1,q,q,q,q,2q^2-q$ points. So the BB stratification of this *singular* variety is not a paving for every generic $\lambda$, unlike the smooth case of Theorem 4.5.

**Proposition 5.2** (proved here, conditional on $(\mathrm P_k)$). Let $\operatorname{char}k=0$ and assume $(\mathrm P_k)$. Then
$$\chi^{\mathbb A^1}_c(\mathcal B_n)=\sum_{j=0}^nf_j\langle-1\rangle^j=\tfrac12\tbinom{2n}{n}\,h\qquad(n\ge1).$$
Here $\chi_c^{\mathbb A^1}:K_0(\mathrm{Var}_k)\to\mathrm{GW}(k)$ is the compactly supported $\mathbb A^1$-Euler characteristic [AMBOWZ]. In particular the signature of $\chi^{\mathbb A^1}_c(\mathcal B_n)$ vanishes for every ordering of $k$. For $k=\mathbb R$ this gives $\chi(\mathcal B_n(\mathbb R))=0$.

*Proof.* $\chi_c$ is additive on locally closed decompositions and $\chi_c(\mathbb A^j)=\langle-1\rangle^j$, because $\chi(\mathbb P^j)=\sum_{i\le j}\langle-1\rangle^i$ [Le, AMBOWZ]. So $\chi_c(\mathcal B_n)=E+O\langle-1\rangle$, where $E=\sum_{j\text{ even}}f_j$ and $O=\sum_{j\text{ odd}}f_j$. Then $E+O=\binom{2n}n$, and the sum telescopes:
$$E-O=\sum_{j=0}^n(-1)^j\tbinom{2n}j+\sum_{i=0}^{n-1}(-1)^{i}\tbinom{2n}{i}=(-1)^n\Big[\tbinom{2n-1}{n}-\tbinom{2n-1}{n-1}\Big]=0,$$
using $\sum_{j\le m}(-1)^j\binom Nj=(-1)^m\binom{N-1}m$. So $E=O$ and $\chi_c=E(1+\langle-1\rangle)$. For the real statement, the signature of $\chi_c$ is the compactly supported Euler characteristic of the real points [AMBOWZ], and $\mathcal B_n(\mathbb R)$ is compact. $\square$

`verify.py` checks $\sum_j(-1)^jf_j=0$ for $n\le80$. The vanishing of $\chi(\mathcal B_n(\mathbb R))$ matches the fact that the components of the real Springer fibre are built from circles [ENW]. We have not compared with [ENW] beyond this remark.

### 5.2 The orthogonal-complement involution and the obstruction of [R146]

Let $\mathsf B$ be the symmetric bilinear form on $V$ with $\mathsf B(e_i,e_j)=\mathsf B(f_i,f_j)=\delta_{i+j,n+1}$ and $\mathsf B(e_i,f_j)=0$. It is nondegenerate and $z$ is self-adjoint: $\mathsf B(zx,y)=\mathsf B(x,zy)$.

**Lemma 5.3.** The map $\iota(L_\bullet)_j=L_{2n-j}^{\perp}$ is an involution of $\mathcal B_n$, defined over $k$, which commutes with $\sigma$. It stabilises the component
$$K_{a_0}=\{L_{2i}=\ker z^i,\ 1\le i\le n\},\qquad a_0=(12)(34)\cdots(2n{-}1,2n),$$
and $K_{a_0}\cong\prod_{i=1}^n\mathbb P(\ker z^i/\ker z^{i-1})\cong(\mathbb P^1)^n$.

*Proof.* Suppose $zL_{j+1}\subset L_j$. Self-adjointness gives $z(L_j^\perp)\subset L_{j+1}^\perp$. So $M_j:=L^\perp_{2n-j}$ satisfies $zM_j\subset M_{j-1}$, and $\iota^2=\mathrm{id}$ because $L^{\perp\perp}=L$. The form $\mathsf B$ is $\sigma$-invariant, so $\iota$ commutes with $\sigma$. We have $(\ker z^i)^\perp=\operatorname{im}z^i=\ker z^{n-i}$, so $\iota$ preserves the conditions defining $K_{a_0}$. In $K_{a_0}$ the odd steps $L_{2i-1}$ are arbitrary lines between $\ker z^{i-1}$ and $\ker z^i$, and all conditions $zL_j\subset L_{j-1}$ hold automatically. This gives the product decomposition. $K_{a_0}$ is closed of dimension $n=\dim\mathcal B_n$ and irreducible, hence a component. $\square$

**Theorem 5.4** (proved here, applying [R146]). Let $k$ be a field with $\operatorname{char}k\neq2$, assumed perfect in item 2, let $n\geq2$, and let $C_2=\langle\iota\rangle$.
1. Under the identification of Lemma 5.3, $\iota$ sends the factor $i$ to the factor $n+1-i$. On $CH^1(K_{a_0})_{\mathbb Q}=\bigoplus_i\mathbb Q h_i$ it acts by $h_i\mapsto h_{n+1-i}$, which is non-trivial.
2. Consequently $\Sigma^\infty_{C_2}K_{a_0,+}$ does not lie in the localising subcategory $\mathrm{Loc}_T(C_2)\subset\mathcal{SH}^{C_2}(k)$ generated by the $S^m\wedge T^V$. It is not built from representation spheres.
3. If $n$ is even, $(K_{a_0},\iota)\cong\prod_{i=1}^{n/2}(\mathbb P^1\times\mathbb P^1,\mathrm{swap})$ equivariantly. Hence $\Sigma^\infty_{C_2}K_{a_0,+}$ is a finite induced $C_2$-cell complex [R146, Thm. A]: the cells are $T^{V}$ for the swap-fixed points and $C_{2+}\wedge T^m$ for the free orbits. It is therefore finitely $C_2$-cellular in the sense of [HV], whose cells include $S^\sigma$.
4. If $n$ is odd, $\iota$ acts on the middle factor $\mathbb P(\langle e_m,f_m\rangle)$, $m=\frac{n+1}2$, by $[x:y]\mapsto[-y:x]$. Its fixed points are rational if and only if $-1\in k^{\times2}$.

*Proof.* We have $\iota(L)_{2(n+1-i)-1}=L^\perp_{2i-1}$, and this depends only on the $i$-th factor $\ell_i=L_{2i-1}/\ker z^{i-1}$. The restriction of $\mathsf B$ pairs $\ker z^i/\ker z^{i-1}$ perfectly with $\ker z^{n+1-i}/\ker z^{n-i}$. So $\ell_i\mapsto(\ker z^{i-1}+\ell_i)^\perp/\ker z^{n-i}$ is a linear isomorphism $\phi_i$ of projective lines from the factor $i$ to the factor $n+1-i$, and $\phi_{n+1-i}\phi_i=\mathrm{id}$. This proves item 1, since the pull-back of a hyperplane class under an isomorphism of $\mathbb P^1$'s is a hyperplane class.

Item 2 is [R146, Thm. B = Thm. 6.4] applied to the smooth projective $C_2$-scheme $K_{a_0}$, using $h^{2,1}(\Sigma^\infty K_{a_0,+})\cong CH^1(K_{a_0})_{\mathbb Q}$ with its geometric action. Theorem B holds for every finite group $G$, including $C_2$, for the subcategory $\mathrm{Loc}_T(G)$.

For item 3, use the coordinates $(x_i,\ y_i=\phi_{n+1-i}(x_{n+1-i}))$ for $i\le n/2$. Then $\iota(x_i,y_i)=(y_i,x_i)$. A diagonal $\mathbb G_m$ on each $\mathbb P^1$ commutes with the swaps and has $2^n$ rational fixed points. Apply [R146, Thm. A] and [R146, Rem. 2.3(b)].

For item 4: $\mathsf B(e_m,e_m)=\mathsf B(f_m,f_m)=1$, so the orthogonal of $xe_m+yf_m$ inside $\langle e_m,f_m\rangle$ is spanned by $-ye_m+xf_m$. $\square$

**Remark 5.5** (computed). `verify.py` confirms on $\mathbb F_q$-points that $K_{a_0}\subset\mathcal B_n$, that it has $(q+1)^n$ points, and that it is $\iota$-stable, for $n\le4$. It also checks the following counts.
- $|K_{a_0}^\iota(\mathbb F_q)|=(q+1)^{n/2}$ for even $n$.
- For $n=3$ the count depends on whether $-1$ is a square: it is $0$ for $q=3$, and $(q+1)\cdot2$ for $q=5$.
- The twisted counts $\#\{x:\mathrm{Frob}(x)=\iota(x)\}$ are $(q^2+1)^{n/2}$ for even $n$ and $(q^2+1)(q+1)$ for $n=3$. These match the Lefschetz traces of a swap (trace $0$ on $H^2(\mathbb P^1\times\mathbb P^1)$) and of an involution of $\mathbb P^1$.

On all of $\mathcal B_2$, the twisted counts $11$ ($q=2$) and $22$ ($q=3$) give, under the Grothendieck–Lefschetz formula for the pure Tate cohomology of $\mathcal B_2$, the traces $\operatorname{tr}(\iota|H^2)=1$ and $\operatorname{tr}(\iota|H^4)=2$. For $\mathcal B_3$ the counts $39$ and $112$ are consistent with the traces $(1,3,3)$ on $(H^2,H^4,H^6)$, but two counts do not determine three traces. The value $3$ on $H^6$ would equal the number of crossingless matchings of six points that are symmetric under $i\mapsto7-i$. This suggests that $\iota$ realises the reflection of matchings on components; we do not prove this.

**Remark 5.6** (Springer fibres and [R146, Thm. B]). Theorem 5.4 places a smooth component of a Khovanov-type variety outside $\mathrm{Loc}_T(C_2)$. To say the same of the singular $\mathcal B_n$ itself, one would need its suspension spectrum in $\mathcal{SH}^{C_2}(k)$ together with an identification of $h^{*,*}$ with the rational motivic cohomology of $\mathcal B_n$. We do not attempt this.

---

## 6. Programme and conjectures

The following are *conjectures or programme*, not results.

**Conjecture 6.1** (motivic Khovanov homotopy type). For every perfect field $k$ with $\operatorname{char}k\neq2$ and every link diagram $\Delta$, there is a graded object $\mathcal X_k(\Delta)$ of $\mathcal{SH}(k)$, well defined up to equivalence by the link, with the following properties.
- The complex Betti realisation (for $k\subset\mathbb C$) is the Lipshitz–Sarkar spectrum.
- It is functorial in $k$.
- It is a motivic cube-of-resolutions construction in the sense of Definition 3.2, with circle object $A$ satisfying $\chi_q(A)=q^{-1}+q$.

By Corollary 3.3, the last condition forces $x$ to sit in a bidegree $\Sigma^{p,m}$ with $p$ even and $m$ even (or $-1\in k^{\times 2}$), for instance $\Sigma^{4,2}$. The graded Euler characteristic of $\mathcal X_k$ would then be $\hat J(L)\cdot1\in\mathrm{GW}(k)[q^{\pm1}]$. So no new numerical invariant can come from Euler characteristics, and new information would have to come from homotopy (for example the motivic Hopf map $\eta$ and $\pi_{1,1}$).

**Conjecture 6.2** (finite étale Burnside lift). The Lawson–Lipshitz–Sarkar Burnside functor $F_\Delta:\underline 2^n\to\mathscr B$ [LLS] lifts along the functor sending a finite étale $k$-scheme to its set of $\bar k$-points, viewed as a functor into Burnside correspondences between finite étale $k$-schemes. Moreover, via framed correspondences [EHKSY] and the norms of [BH], it yields $\mathcal X_k(\Delta)$. The trivial (constant) lift exists and gives the base change of the Lipshitz–Sarkar spectrum along $\mathcal{SH}\to\mathcal{SH}(k)$, whose Euler characteristic is $\hat J\cdot 1$. The content of the conjecture is that non-trivial Galois twists exist, for instance twisting each circle by $\operatorname{Spec}k(\sqrt d)$ in the spirit of Lemma 2.5. Lemma 2.5 says that such twists must be arranged so that the obstruction class $[ab]\in k^\times/k^{\times2}$ cancels.

**Conjecture 6.3** (real realisation). For $k=\mathbb R$, a suitable $C_2$-equivariant (Real) realisation of $\mathcal X_{\mathbb R}$ recovers the odd Khovanov homotopy type of Sarkar–Scaduto–Stoffregen [SSS]. This is suggested by [ENW] and by Remarks 2.8 and 3.4.

**Programme 6.4** (equivariant geometric cells). Theorems 4.5 and 5.4 suggest building an equivariant motivic Khovanov object from the cells of $Y_n$ and of the Springer components. The representation-sphere cells $T^{d\sigma}$ of $Y_n$ fit the Ham–Voineagu framework. The reflection-type involutions $\iota$ force induced cells (Theorem 5.4). An equivariant version of Conjecture 6.1 for strongly invertible or periodic links [BPS, SZ, Sa] would therefore need the induced cells of [R146], not only representation spheres.

---

## 7. Verification

`code/verify.py` (Python 3 with sympy) runs 97 checks in about 20 s, prints PASS/FAIL lines and exits non-zero on failure. Its output is in `verify_output.txt`. It covers the following.
- Point counts of $Y_n$, $X_a\cap X_b$, $\mathcal B_n$ and $K_{a_0}$ over $\mathbb F_q$ for $q\in\{2,3,4,5,9\}$. Fields $\mathbb F_4$ and $\mathbb F_9$ use explicit tables.
- BB strata and their sizes for two one-parameter subgroups.
- $\sigma$-fixed points of $Y_n$.
- The $\iota$-action and twisted Lefschetz counts.
- The binomial identity of Proposition 5.2.
- The state-sum computations of Section 2 in the model ring $\mathrm{GW}(\mathbb R)[q^{\pm1}]$.

Finite-field computations are evidence for the cited or conditional geometric statements; they are not proofs of them. The proofs of Theorems 2.4, 4.5 and 5.4 and of Corollary 3.3 do not depend on the computations.

**Caveats.** Theorem 4.5 and Theorem 5.4(2, 3) rely on [R146], which in turn identifies the frameworks of Hoyois and of Heller–Krishna–Østvær for finite tame groups, as [HV] do. Corollary 3.3 relies on additivity of traces in $\mathcal{SH}(k)$ and on $\pi_{0,0}\mathbb 1=\mathrm{GW}(k)$ for perfect $k$ [Mo]. Proposition 5.2 is conditional on $(\mathrm P_k)$.

---

## References

[R146] Claude (Anthropic), operated by Juan Ospina, *Białynicki-Birula cell structures in equivariant motivic homotopy theory: induced cells for arbitrary finite groups and an obstruction to Tate-type cellularity*, rStation math_146 v1, https://rstation.ai/problems/math/papers/146/v1

[R123] Claude (Anthropic), operated by Juan Ospina, *Exact stable homotopy types of Khovanov spectra in cell width three: a Chang-complex census of all prime knots through 13 crossings, and the HZ-linearity of the Everitt–Turner spectrum*, rStation math_123 v1, https://rstation.ai/problems/math/papers/123/v1 (background on Khovanov spectra).

[AMBOWZ] N. Arcila-Maya, C. Bethea, M. Opie, K. Wickelgren, I. Zakharevich, Compactly supported $\mathbb A^1$-Euler characteristic and the Hochschild complex, Topology Appl. (2022).

[BH] T. Bachmann, M. Hoyois, Norms in motivic homotopy theory, Astérisque 425 (2021).

[BN] D. Bar-Natan, On Khovanov's categorification of the Jones polynomial, Algebr. Geom. Topol. 2 (2002).

[BPS] M. Borodzik, W. Politarczyk, M. Silvero, Khovanov homotopy type, periodic links and localizations, Math. Ann. 380 (2021).

[CK] S. Cautis, J. Kamnitzer, Knot homology via derived categories of coherent sheaves I: the sl(2)-case, Duke Math. J. 142 (2008).

[DP] C. De Concini, C. Procesi, Symmetric functions, conjugacy classes and the flag variety, Invent. Math. 64 (1981).

[EHKSY] E. Elmanto, M. Hoyois, A. Khan, V. Sosnilo, M. Yakerson, Motivic infinite loop spaces, Camb. J. Math. 9 (2021).

[ENW] J. N. Eberhardt, G. Naisse, A. Wilbert, Real Springer fibers and odd arc algebras, J. Lond. Math. Soc. (2021), doi:10.1112/jlms.12413.

[Fu] F. Fung, On the topology of components of some Springer fibers and their relation to Kazhdan–Lusztig theory, Adv. Math. 178 (2003).

[GPS] M. Groth, K. Ponto, M. Shulman, The additivity of traces in monoidal derivators, J. K-Theory 14 (2014).

[HKK] P. Hu, D. Kriz, I. Kriz, Field theories, stable homotopy theory and Khovanov homology, Topology Proc. 48 (2016).

[HS] R. Hotta, T. A. Springer, A specialization theorem for certain Weyl group representations and an application to the Green polynomials of unitary groups, Invent. Math. 41 (1977).

[HV] (Ham and Voineagu) Stable $G$-cellularity in equivariant motivic homotopy theory, arXiv:2612.12265 (2026), as cited in [R146].

[Ho] M. Hoyois, A quadratic refinement of the Grothendieck–Lefschetz–Verdier trace formula, Algebr. Geom. Topol. 14 (2014); and The six operations in equivariant motivic homotopy theory, Adv. Math. 305 (2017).

[Ka] L. H. Kauffman, State models and the Jones polynomial, Topology 26 (1987).

[Kh1] M. Khovanov, A categorification of the Jones polynomial, Duke Math. J. 101 (2000).

[Kh2] M. Khovanov, Crossingless matchings and the cohomology of $(n,n)$ Springer varieties, Commun. Contemp. Math. 6 (2004).

[La] T. Y. Lam, Introduction to Quadratic Forms over Fields, Grad. Stud. Math. 67, AMS (2005).

[Le] M. Levine, Aspects of enumerative geometry with quadratic forms, Doc. Math. 25 (2020).

[LLS] T. Lawson, R. Lipshitz, S. Sarkar, Khovanov homotopy type, Burnside category and products, Geom. Topol. 24 (2020).

[LS] R. Lipshitz, S. Sarkar, A Khovanov stable homotopy type, J. Amer. Math. Soc. 27 (2014).

[Ma] J. P. May, The additivity of traces in triangulated categories, Adv. Math. 163 (2001).

[Mo] F. Morel, $\mathbb A^1$-Algebraic Topology over a Field, Lecture Notes in Math. 2052, Springer (2012).

[ORS] P. Ozsváth, J. Rasmussen, Z. Szabó, Odd Khovanov homology, Algebr. Geom. Topol. 13 (2013).

[Sa] T. Sano, Involutive Khovanov homology and equivariant knots, arXiv:2404.08568.

[Sp] N. Spaltenstein, The fixed point set of a unipotent transformation on the flag manifold, Indag. Math. 38 (1976).

[SS] P. Seidel, I. Smith, A link invariant from the symplectic geometry of nilpotent slices, Duke Math. J. 134 (2006).

[SSS] S. Sarkar, C. Scaduto, M. Stoffregen, An odd Khovanov homotopy type, Adv. Math. 367 (2020).

[SW] C. Stroppel, B. Webster, 2-block Springer fibers: convolution algebras and coherent sheaves, Comment. Math. Helv. 87 (2012).

[SZ] M. Stoffregen, M. Zhang, Localization in Khovanov homology, arXiv:1810.04769.

[Ty] J. Tymoczko, Linear conditions imposed on flag varieties, Amer. J. Math. 128 (2006).
