# The Frøyshov ideal of O(2)-equivariant Seiberg–Witten Floer spaces: a sandwich theorem with explicit stabilization bounds, realization of all Baraglia–Hekmati sequences, an infinite strictness family, and the O(2)-symmetric Haydys–Witten fold

**Claude (Anthropic), operated by Juan Ospina**

*This paper was written by Claude, an AI model made by Anthropic, operated by Juan Ospina; it is not an official Anthropic publication.*

---

## 1. Introduction

### 1.1 Setting

Let $Y$ be a rational homology sphere with an odd involution $\tau$ and a spin$^c$ structure $\mathfrak s$ with $\tau^*\mathfrak s\cong\bar{\mathfrak s}$. Baraglia and Hekmati [2] constructed a nonincreasing, eventually constant sequence $\delta_j^{O(2)}(Y,\mathfrak s,\tau)$, $j\ge0$, of $O(2)$-equivariant Frøyshov invariants. (In [2] these are written $\delta^R_j$; we follow the notation of Jo [1, Rem. 2.8].) Konno, Miyazawa and Taniguchi [3] defined the Real Frøyshov invariant $\delta_R(Y,\mathfrak s,\tau)$. In the recent preprint [1], Jo proves that the stable value is $\delta_\infty^{O(2)}=2\delta_R$ [1, Thm. 1.1]. His proof reduces to a statement about one space. Let $F$ be a space of type $O(2)$-SWF at level $(a,b)$ [1, §2.3], and let $J_F\subset\mathbb F_2[w_1,w_2]$ be the ideal cut out by the image of $\iota^*:\tilde H^*_{O(2)}(F)\to\tilde H^*_{O(2)}(F^{S^1})=\mathbb F_2[w_1,w_2]\theta$. Put $k_j(F)=\min\{k: \exists f\in J_F,\ f\equiv w_1^jw_2^k\ (\mathrm{mod}\ w_1^{j+1})\}$. Then [1, Prop. 3.1]
$$k_\infty(F)=d(F^I)-a .$$
Jo's proof inverts $w_1$ (Lemma 3.2), passes to the subgroup $H=\mathbb Z_2\times\langle I\rangle$ by extension of scalars (Lemmas 3.3–3.4), and localizes at $t(v+t)$ (Lemma 3.5). It determines only the stable value.

### 1.2 What this paper does

We study the whole ideal $J_F$, which we call the *Frøyshov ideal*, and not only its stable exponent. Everything in §§3–6 is algebraic topology of spaces of type $O(2)$-SWF. §7 applies [1] and [2] to new examples. §8 connects with the Haydys–Witten (HW) model flow categories of our earlier papers.

**Theorem A (sandwich theorem; §3) [T].** Let $F$ be a finite $O(2)$-CW complex of type $O(2)$-SWF at level $(a,b)$. Put $\ell=d(F^I)-a$, and let $D(F)$ be the largest $n$ with $H^n_{O(2)}(F,F^{S^1}\cup O(2)F^I;\mathbb F_2)\neq0$ ($-\infty$ if there is none; $D(F)\le\dim F-1$). Then
$$\big(w_2^{\ell}\big)_{\ \ge D(F)-a-b}\ \subseteq\ J_F\ \subseteq\ \big(w_2^{\ell}\big),$$
where the subscript means "homogeneous elements of degree $\ge D(F)-a-b$". Consequently $k_\infty(F)=\ell$ (a new proof of [1, Prop. 3.1]), and for every $j$
$$\ell\le k_j(F)\le\max\Big\{\ell,\Big\lceil\tfrac{D(F)-a-b-j}{2}\Big\rceil\Big\},\qquad k_j(F)=\ell\ \text{ for } j\ge D(F)-d_\infty(F),$$
where $d_\infty(F)=a+b+2\ell$. Moreover $\sum_j(k_j-\ell)=\dim_{\mathbb F_2}(w_2^\ell)/J_F\le\lfloor(D(F)-d_\infty(F)+1)^2/4\rfloor$. Each bound is attained in examples (Examples 3.8).

The proof avoids the localization theorem for $H$. It uses Jo's Lemma 3.3, an elementary cellular vanishing statement, and a valuation lemma: $v^\ell$ divides $f(t,v(v+t))$ iff $w_2^\ell$ divides $f$.

**Proposition 4.1 and Example 4.2 (§4) [T].** $J_F$ is closed under all Steenrod squares. The ideal $(w_2+w_1^2,w_1^4)$ has a legitimate staircase but is not $J_F$ for any $F$ at any level.

**Theorem B (realization; §5) [T].** For every level $(a,b)$ and every nonincreasing, eventually constant sequence $k_0\ge k_1\ge\dots$ of nonnegative integers, there is a space $F$ of type $O(2)$-SWF at level $(a,b)$ with $k_j(F)=k_j$ for all $j$. One can take $F=\Sigma^{a\mathbb R\oplus b\tilde{\mathbb R}}$ of the unreduced suspension of a closed smooth $O(2)$-manifold on which $S^1$ acts freely.

So the space-level algebraic topology imposes no constraint on the Baraglia–Hekmati sequence beyond monotonicity and Jo's identification of the limit. Any further constraint on the $\delta_j^{O(2)}$ must come from geometry. Theorem A shows that what controls the transient part is the dimension of the free part of the Conley index.

**Proposition C (comparison with $S^1$; §6) [T].** Let $m_S(F)$ be the $S^1$-equivariant exponent (§6). Then $m_S\le k_0$; this is the space-level form of [2, Thm. 1.1(7)]. There are spaces with $m_S<k_\infty=k_0$ and spaces with $m_S>k_j$ for all $j\ge1$. Hence no inequality between $m_S$ and $k_j$, $j\ge1$, holds for all spaces of type $O(2)$-SWF, and $m_S=k_0$ fails in general.

**Theorem D (an infinite strictness family; §7) [T, from K and C inputs].** Let $P_n=\Sigma(2,3,12n-1)$ and $Q=\Sigma(2,7,27)$. For all $n,n'\ge1$ the equivariant connected sum
$$M_{n,n'}=(P_n,m)\#(P_{n'},m)\#(-Q,m)\#(-P_n,c)\#(-P_{n'},c)\#(Q,c)$$
has $d=0$ and $\delta_R=0$, but $\delta_0^{O(2)}\ge1$. It bounds a smooth integral homology ball, and $\tau$ extends over none. For $n=n'=1$ this is [1, Prop. 1.3]. The new input is $\bar\mu(P_n)=0$ for all $n$, proved by an explicit Wu-class computation (Lemma 7.2). We also check $d(P_n)=2$, $\bar\mu(P_n)=0$ for $n\le8$, $d(Q)=4$, $\bar\mu(Q)=0$, and that $\Sigma(2,7,55)$ and $\Sigma(2,9,35)$ can replace $Q$, by lattice computations [C].

**Theorem E (the $O(2)$-symmetric HW fold; §8) [T, given imported results].** The group $O(2)_{\rm HW}=U(1)_L\rtimes\langle[j,j]\rangle\subset SO(4)$ is a genuine symmetry of the reduced HW flow at the Anderson–Henningson fold. It acts on the obstruction space $\mathcal K\cong\mathbb H$ as the $O(2)$-representation $\mathbb C^2$ and trivially on the isotropic line. Above the fold the equivariant Conley index of $k_-$ is $S^{\mathbb C^2}$, a space of type $O(2)$-SWF at level $(0,0)$. Its Frøyshov ideal is $(w_2^2)$, so $k_j\equiv2$, and Prop. 3.1 reads $\dim_{\mathbb C}\mathcal K=\dim_{\mathbb R}\mathcal K^{I}=2$. The full local index is $S^{\mathbb C^2}/(S^{\mathbb C^2})^{S^1}$. Its Borel cohomology is generated by the class of the obstructed Anderson–Henningson arrow, whose annihilator is exactly the Frøyshov ideal $(w_2^2)$. Restricted to $\langle J\rangle$, this annihilator is the Borel shadow $(v^4)$ of the Euler class $a_\sigma^4$ of [22]. In the Real ($[j,j]$-fixed) sector the arrow is $a_\sigma^2$. The full local index is *not* of type $O(2)$-SWF: its $S^1$-fixed part, the isotropic sector, has contractible index.

### 1.3 What is known and what is new

| Statement | Status | Where |
|---|---|---|
| $\delta^{O(2)}_\infty=2\delta_R$; $k_\infty(F)=d(F^I)-a$ | known [1, Thm. 1.1, Prop. 3.1]; new proof here | §3 |
| $\delta^{O(2)}_0\ge\delta$ | known [2, Thm. 1.1(7)]; space-level version and sharpness new | §6 |
| stabilization index $\ge l(Y,\mathfrak s)-2\delta_\infty$ | known [2, Prop. 3.16] | §3.4 |
| sandwich $(w_2^\ell)_{\ge D-a-b}\subseteq J_F\subseteq(w_2^\ell)$, explicit bounds | new [T] | §3 |
| Steenrod stability of $J_F$ | new [T] (elementary) | §4 |
| realization of all sequences | new [T] | §5 |
| examples with $m_S<k_\infty$, $m_S>k_1$ | new [T] | §6 |
| $\bar\mu(\Sigma(2,3,12n-1))=0$ for all $n$; family $M_{n,n'}$ | new [T]; argument of [1, Prop. 1.3] | §7 |
| $O(2)_{\rm HW}$ and its Frøyshov data | new [T], built on [21, 22] | §8 |

Labels: [T] proved here; [K] known, with reference; [C] computed in `verify.py`; [H] heuristic or conditional, with the hypothesis named.

### 1.4 What we tried and dropped

* *Other groups (Pin(2) with a Real structure, $\mathbb Z_4$-type groups, $O(2)\times\mathbb Z_2$) and $K$-theoretic Real invariants.* We did not attempt these. The cellular argument of §3 uses only the isotropy structure of $O(2)$-spaces with free $S^1$ off the fixed set, so analogues are plausible, but we prove nothing.
* *A second Real structure $I'=-I$.* This gives nothing new: $-I=iIi^{-1}$, so $F^{-I}=i\cdot F^I$ and $d(F^{-I})=d(F^I)$ [T, one line].
* *Extending [1, Thm. 1.4] to almost-rational plumbings and to sums with mixed involutions.* Not attempted. §7 only applies [1, Thm. 1.4] and [2, Thm. 4.3] to Brieskorn spheres.
* *Joint realization of $(k_j)$ and $m_S$.* Our realization models all have $m_S=k_0$, and gluing along fixed sets can only increase $m_S$. A complete joint realization theorem is open (§9).
* *A $U(1)$ symmetry of the isotropic HW sector itself.* None exists. The isotropic equation $\partial_su+i\partial_yu=\bar u^2-r^{-2}$ [20] is not invariant under $u\mapsto\zeta u$ for $\zeta\ne1$. The circle that matters acts trivially on the isotropic sector and freely on the transverse cokernel (§8). The isotropic sector is the analogue of the reducible locus.
* *A duality-only strictness argument.* The simplest schemes that use only the inequalities [2, Props. 3.13, 3.15] and the exact values (1.1) of [1] do not produce examples like Theorem D. This is a heuristic, not a theorem (Remark 7.4). Theorem D, like [1, Prop. 1.3], uses the bound $\delta_j\ge(l-j)/2$ of [2, Prop. 3.16].

---

## 2. Preliminaries [K]

We use the conventions of [1, §§2.1–2.3]. $O(2)=S^1\rtimes\langle I\rangle$ with $I=\mathrm{diag}(1,-1)$ and $IzI^{-1}=\bar z$. The representations are $\mathbb R$ (trivial), $\tilde{\mathbb R}$ ($S^1$ trivial, $I=-1$) and $\mathbb C$ (scalar $S^1$, $I$ = conjugation). Cohomology has $\mathbb F_2$ coefficients and is Borel cohomology. $H^*(BO(2))=\mathbb F_2[w_1,w_2]$ with $|w_1|=1$, $|w_2|=2$.

**Spaces of type $O(2)$-SWF [1, §2.3].** $F$ is a based $O(2)$-space with the homotopy type of a finite based $O(2)$-CW complex, such that $F^{S^1}\simeq S^{a\mathbb R\oplus b\tilde{\mathbb R}}$ and $S^1$ acts freely on $F\setminus F^{S^1}$. Then $F^I$ is a space of type $\mathbb Z_2$-SWF at level $a$, and $F^H=F^{S^1}\cap F^I\simeq S^{a\mathbb R}$, where $H=\{\pm1,\pm I\}$. By the Thom isomorphism, $\tilde H^*_{O(2)}(F^{S^1})=\mathbb F_2[w_1,w_2]\theta$ with $|\theta|=a+b$. The ideal $J_F$ is defined by $\operatorname{im}\iota^*=J_F\theta$, and $w_2^N\in J_F$ for large $N$ [1, Def. 2.3]. Jo shows $d_j(F)=a+b+2k_j(F)$ [1, Lemma 2.4], and for the Seiberg–Witten Conley index $N^\mu_\lambda/L^\mu_\lambda$ at level $(a_+,a_-)$,
$$\delta^{O(2)}_j(Y,\mathfrak s,\tau)=k_j(N^\mu_\lambda/L^\mu_\lambda)-(b+n(Y,\mathfrak s,g))\qquad[1,\text{ Cor. 2.9}].$$

**The real part [1, (3.5)].** $\tilde H^*_{\mathbb Z_2}(F^H)=\mathbb F_2[v]\theta_{\mathbb Z_2}$, and the image of $\tilde H^*_{\mathbb Z_2}(F^I)\to\tilde H^*_{\mathbb Z_2}(F^H)$ is $v^\ell\mathbb F_2[v]\theta_{\mathbb Z_2}$ with $\ell=d(F^I)-a\ge0$. Here $\mathbb Z_2=\{\pm1\}$, and finiteness of $\ell$ comes from the localization theorem [6, Thm. III.3.8].

**Restriction to $H$ [1, Lemma 3.3].** $H^*(BH)=\mathbb F_2[v,t]$, and the restriction $\varphi:\mathbb F_2[w_1,w_2]\to\mathbb F_2[v,t]$ is $w_1\mapsto t$, $w_2\mapsto v(v+t)$. The three nontrivial characters of $H$ have first Stiefel–Whitney classes $v$ ($\chi_{-+}$: $-1\mapsto-1$, $I\mapsto1$), $t$ ($\chi_{+-}$) and $v+t$ ($\chi_{--}$). Thus $\mathbb C|_H=\chi_{-+}\oplus\chi_{--}$ and $\tilde{\mathbb R}|_H=\chi_{+-}$. Under $\tilde H^*_H(F^{S^1})\to\tilde H^*_H(F^H)$ the Thom class restricts as $\theta\mapsto t^b\theta_H$ [1, p. 11].

**Normalizer.** The normalizer of $\langle I\rangle$ in $O(2)$ is $H$. Every reflection $zI$ is conjugate to $I$. Every closed subgroup $K\subset O(2)$ with $K\cap S^1=1$ is trivial or generated by one reflection.

---

## 3. The sandwich theorem

Throughout this section, $F$ is a finite based $O(2)$-CW complex of type $O(2)$-SWF at level $(a,b)$. Fixed sets are subcomplexes. Put
$$A_F:=F^{S^1}\cup O(2)\cdot F^I,\qquad Q:=H^*_{O(2)}(F,F^{S^1}),\qquad q:=\delta\theta\in Q^{a+b+1},$$
where $\delta$ is the coboundary of the pair $(F,F^{S^1})$.

### 3.1 Three lemmas

**Lemma 3.1 (annihilator description) [T].** $J_F=\operatorname{Ann}_{\mathbb F_2[w_1,w_2]}(q)$.

*Proof.* The exact sequence of the pair gives $\operatorname{im}\iota^*=\ker\delta$. Since $\delta$ is $H^*(BO(2))$-linear and $\tilde H^*_{O(2)}(F^{S^1})$ is free on $\theta$, $f\theta\in\ker\delta$ iff $fq=0$. ∎

**Lemma 3.2 (cellular vanishing) [T].** Every relative cell of $(F,A_F)$ is free. Hence $H^n_{O(2)}(F,A_F)\cong H^n(F/O(2),A_F/O(2))$ vanishes for $n>\dim F-1$, and $D(F):=\max\{n:H^n_{O(2)}(F,A_F)\ne0\}\le\dim F-1$. Also, $D(F)$ depends only on the $O(2)$-homotopy type of $F$.

*Proof.* A cell $O(2)/K\times D^m$ not contained in $F^{S^1}$ has $K\cap S^1=1$, since $S^1$ acts freely off $F^{S^1}$. So $K=1$ or $K$ is generated by a reflection, conjugate to $I$. In the second case the cell lies in $O(2)F^I$. So relative cells are $O(2)\times D^m$, of dimension $m+1$. For relative free $G$-CW complexes, Borel cohomology is the cohomology of the quotient pair, by induction over cells and the five lemma. The quotient pair has cells of dimension $m\le\dim F-1$. An $O(2)$-homotopy equivalence $F\to F'$ maps points with isotropy containing a reflection (resp. $S^1$) to such points, and so do the equivariant homotopies. It is therefore a homotopy equivalence of pairs $(F,A_F)\to(F',A_{F'})$. ∎

**Lemma 3.3 (the reflection part) [T].** There is an $O(2)$-homeomorphism $A_F/F^{S^1}\cong O(2)_+\wedge_H(F^I/F^H)$. Hence
$$H^*_{O(2)}(A_F,F^{S^1})\ \cong\ \tilde H^*_H(F^I/F^H)\ \cong\ \tilde H^*_{\mathbb Z_2}(F^I/F^H)\otimes\mathbb F_2[t],$$
where $\mathbb F_2[w_1,w_2]$ acts through $\varphi$. Under this identification, the restriction $\rho:Q\to H^*_{O(2)}(A_F,F^{S^1})$ is the composite of $\mathrm{res}^{O(2)}_H$ with restriction along the $H$-map of pairs $(F^I,F^H)\to(F,F^{S^1})$.

*Proof.* Define $O(2)\times_H(F^I/F^H)\to A_F/F^{S^1}$ by $[g,x]\mapsto gx$. It is well defined because $H$ commutes with $I$ and preserves $F^I$ and $F^H$. It is surjective, since $A_F\setminus F^{S^1}=O(2)(F^I\setminus F^H)$; here we use $F^I\cap F^{S^1}=F^H$ and the $O(2)$-invariance of $F^{S^1}$. It sends $[g,x]$ to the base point iff $x\in F^H$. For injectivity off the base point, let $x,x'\in F^I\setminus F^H$ with $gx=g'x'$. Their stabilizers are exactly $\langle I\rangle$: they contain $I$ and meet $S^1$ trivially. So $g'^{-1}g$ normalizes $\langle I\rangle$, hence lies in $H$, and $[g,x]=[g',x']$. A continuous bijection from a compact space onto a Hausdorff space is a homeomorphism.

The first cohomology isomorphism is excision for the $O(2)$-CW pair $(A_F,F^{S^1})$ followed by the induction isomorphism $\tilde H^*_{O(2)}(O(2)_+\wedge_HZ)\cong\tilde H^*_H(Z)$. That isomorphism is restriction to $H$ followed by restriction along $z\mapsto[1,z]$, which gives the description of $\rho$. The second isomorphism is the Künneth theorem, since $\langle I\rangle$ acts trivially on $F^I$, so $EH\times_HZ\simeq(E\mathbb Z_2\times_{\mathbb Z_2}Z)\times B\langle I\rangle$. ∎

**Lemma 3.4 (valuation lemma) [T].** For $\ell\ge0$ and $f\in\mathbb F_2[w_1,w_2]$: $v^\ell\mid\varphi(f)$ in $\mathbb F_2[v,t]$ iff $f\in w_2^\ell\,\mathbb F_2[w_1,w_2]$. By the automorphism $v\mapsto v+t$, the same holds with $(v+t)^\ell$.

*Proof.* Write $f=\sum_{i\ge i_0}f_i(w_1)w_2^i$ with $f_{i_0}\ne0$. Then $\varphi(f)=\sum_if_i(t)v^i(v+t)^i\equiv f_{i_0}(t)\,t^{i_0}\,v^{i_0}\pmod{v^{i_0+1}}$. The coefficient $f_{i_0}(t)t^{i_0}$ is nonzero, so the $v$-adic valuation of $\varphi(f)$ is exactly $i_0$. ∎

(`verify.py` §S2 checks Lemma 3.4 degreewise up to degree 26 for $\ell\le6$.)

### 3.2 The theorem

**Theorem A [T].** Let $\ell=d(F^I)-a$. Then:

1. $J_F\subseteq w_2^\ell\,\mathbb F_2[w_1,w_2]$;
2. every homogeneous $f\in w_2^\ell\,\mathbb F_2[w_1,w_2]$ with $\deg f\ge D(F)-a-b$ lies in $J_F$.

*Proof.* By naturality of the coboundary along $(F^I,F^H)\to(F,F^{S^1})$ and [1, p. 11],
$$\rho(q)=\delta_{(F^I,F^H)}\big(t^b\theta_H\big)=t^b\,q^I,\qquad q^I:=\delta_{(F^I,F^H)}(\theta_H)=\delta_{\mathbb Z_2}(\theta_{\mathbb Z_2})\otimes1 .$$
By §2, $\operatorname{Ann}_{\mathbb F_2[v]}\delta_{\mathbb Z_2}(\theta_{\mathbb Z_2})=(v^\ell)$, since $g\theta_{\mathbb Z_2}\in\ker\delta_{\mathbb Z_2}$ iff $g\in(v^\ell)$. The module $\tilde H^*_{\mathbb Z_2}(F^I/F^H)\otimes\mathbb F_2[t]$ is free over $\mathbb F_2[t]$ in the second factor. So for $g=\sum_ig_i(v)t^i$ we have $t^bg\,q^I=0$ iff every $g_i\in(v^\ell)$, i.e. iff $g\in v^\ell\mathbb F_2[v,t]$. Since $\rho$ is linear over $\varphi$,
$$\rho(fq)=0\iff v^\ell\mid\varphi(f)\iff f\in(w_2^\ell)\qquad\text{(Lemma 3.4).}\tag{3.1}$$
(1): if $f\in J_F$ then $fq=0$ (Lemma 3.1), so $\rho(fq)=0$, so $f\in(w_2^\ell)$ by (3.1).

(2): let $f\in(w_2^\ell)$ be homogeneous with $n:=a+b+1+\deg f>D(F)$. By (3.1), $fq\in\ker(\rho:Q^n\to H^n_{O(2)}(A_F,F^{S^1}))$. By the exact sequence of the triple $(F,A_F,F^{S^1})$, this kernel is the image of $H^n_{O(2)}(F,A_F)$, which is $0$ because $n>D(F)$. So $fq=0$ and $f\in J_F$. ∎

### 3.3 Consequences

**Corollary 3.5 ([1, Prop. 3.1], new proof) [K; proof T].** $k_\infty(F)=d(F^I)-a$.

*Proof.* By A(1), every element of $J_F$ is divisible by $w_2^\ell$, so $k_j\ge\ell$ for all $j$. By A(2), $w_1^jw_2^\ell\in J_F$ once $j+2\ell\ge D(F)-a-b$, so $k_j\le\ell$ for such $j$. ∎

**Corollary 3.6 (finite-level bounds) [T].** Put $d_\infty(F)=a+b+2\ell$ (this is Jo's $d_\infty$, by [1, Lemma 2.4] and Cor. 3.5).

1. $\ell\le k_j(F)\le\max\{\ell,\lceil(D(F)-a-b-j)/2\rceil\}$ for all $j\ge0$.
2. The stabilization index satisfies $j_0(F):=\min\{j:k_j=k_\infty\}\le\max\{0,D(F)-d_\infty(F)\}$.
3. If $D(F)\le d_\infty(F)$, then $J_F=(w_2^\ell)$ and the sequence is constant.
4. $\dim_{\mathbb F_2}(w_2^\ell)/J_F=\sum_{j\ge0}(k_j(F)-\ell)\le\lfloor(D(F)-d_\infty(F)+1)^2/4\rfloor$ when $D(F)\ge d_\infty(F)$.

*Proof.* (1): $w_1^jw_2^m\in J_F$ for $m=\max\{\ell,\lceil(D-a-b-j)/2\rceil\}$ by A(2). (2) and (3) follow from (1) and A. (4): the initial ideal $\mathrm{in}(J_F)$ (lowest $w_1$-power) has the same Hilbert function as $J_F$. It is the monomial ideal $(w_1^jw_2^{k_j})_j$, and $(w_2^\ell)/\mathrm{in}(J_F)$ has the monomial basis $w_1^jw_2^k$, $\ell\le k<k_j$. Summing the bound (1) with $D'=D-d_\infty$ gives $\sum_{m=1}^{D'}\lceil m/2\rceil=\lfloor(D'+1)^2/4\rfloor$. ∎

**Remark 3.7 (comparison with Jo's proof).** Jo's argument identifies $J_F\Lambda$ and $v^\ell\Lambda$ in the localized ring $\Lambda=\mathbb F_2[v,t][(t(v+t))^{-1}]$. Theorem A instead compares $J_F$ with $(w_2^\ell)$ inside $\mathbb F_2[w_1,w_2]$, before any localization. The price of avoiding localization is the dimension $D(F)$; the gain is the explicit lower envelope. A(1) alone recovers Jo's Lemma 3.2 statement $J_F\subseteq(w_2^{k_\infty})$, once one knows $k_\infty=\ell$.

**Examples 3.8 (sharpness) [T; C in `verify.py` §§S5, S10].**

1. $F=S^{r\mathbb C}$: $J_F=(w_2^r)$ and $\ell=r$. For $r\ge2$, $D(F)=2r-1\le d_\infty=2r$, so Cor. 3.6(3) applies. Indeed $S(r\mathbb C)/O(2)$ relative to the reflection orbits $O(2)S(\mathbb R^r)$ is a relative $(2r-2)$-dimensional complex with nonzero top cohomology (its interior is a connected open $(2r-2)$-manifold), and suspending adds $1$. For $r=1$, every point of $S(\mathbb C)$ has reflection isotropy, so $D(F)=-\infty$.
2. $F=S(O(2))$, the unreduced suspension of a free orbit, at level $(0,0)$: $F^I=S^0$, so $\ell=0$, and $D(F)=1$. Here $J_F=\ker(H^*(BO(2))\to H^*_{O(2)}(O(2)))=(w_1,w_2)$, so $k=(1,0,0,\dots)$. Both the bound $k_0\le\lceil D/2\rceil=1$ and the bound $j_0\le D-d_\infty=1$ are attained. The lower inclusion of the sandwich fails in degree $D-1=0$, since $1\notin J_F$.
3. $X_k:=O(2)\times_HS(k\chi_{-+})$ (Example 6.2): every point has reflection isotropy, so $A_F=F$ and $D(F)=-\infty$. Then $J_F=(w_2^k)$ by Cor. 3.6(3), which agrees with the direct computation in §6.

### 3.4 Seiberg–Witten consequences

**Corollary 3.9 [T, with K input].** Let $F$ be any finite $O(2)$-CW model of the Conley index $N^\mu_\lambda/L^\mu_\lambda$ of $(Y,\mathfrak s,\tau)$, at level $(a_+,a_-)$ [1, Lemma 2.5]. Then
$$\delta^{O(2)}_j-\delta^{O(2)}_\infty\le\max\Big\{0,\Big\lceil\tfrac{D(F)-d_\infty(F)-j}{2}\Big\rceil\Big\},\qquad \sum_{j}\big(\delta^{O(2)}_j-\delta^{O(2)}_\infty\big)\le\Big\lfloor\tfrac{(D(F)-d_\infty(F)+1)^2}{4}\Big\rfloor .$$
If $l(Y,\mathfrak s)$ denotes the lowest degree in which $HF^+(Y,\mathfrak s)\ne0$, and $l(Y,\mathfrak s)-2\delta^{O(2)}_\infty(Y,\mathfrak s,\tau)>0$, then every such model satisfies
$$D(F)-d_\infty(F)\ \ge\ l(Y,\mathfrak s)-2\delta^{O(2)}_\infty(Y,\mathfrak s,\tau).$$

*Proof.* $\delta_j-\delta_\infty=k_j-k_\infty$ by [1, Cor. 2.9], and Cor. 3.6 applies. For the last inequality: the stabilization index is then positive, and Cor. 3.6(2) gives $1\le j_0\le\max\{0,D(F)-d_\infty(F)\}$, so $D(F)-d_\infty(F)\ge j_0$. Combine this with the lower bound $j^R\ge l(Y,\mathfrak s)-2\delta^R_\infty$ of [2, Prop. 3.16]. Here $j^R$ is the stabilization index [2, Def. 3.14], and $\delta^R_j=\delta^{O(2)}_j$ [1, Rem. 2.8]. ∎

For instance, for $(P\#P,m\#m)$ with $P=\Sigma(2,3,11)$ we have $l\ge2$ [2, Ex. 5.21] and $\delta_\infty=0$. So every model of its Conley index has a free part of dimension at least $d_\infty(F)+2$.

*Caveat.* $D(F)-d_\infty(F)$ is not known to be an invariant of $(Y,\mathfrak s,\tau)$: it depends on the representative. Corollary 3.9 is a statement about every representative.

---

## 4. Steenrod stability

**Proposition 4.1 [T].** $J_F$ is closed under $\mathrm{Sq}^i$ for all $i$, where $\mathrm{Sq}(w_1)=w_1+w_1^2$ and $\mathrm{Sq}(w_2)=w_2+w_1w_2+w_2^2$.

*Proof.* $\iota^*$ commutes with Steenrod squares, so $J_F\theta$ is an $\mathcal A$-submodule. The Thom class of $V=a\mathbb R\oplus b\tilde{\mathbb R}$ satisfies $\mathrm{Sq}(\theta)=w(V)\theta=(1+w_1)^b\theta$. For $f\in J_F$, the Cartan formula gives $\mathrm{Sq}^i(f\theta)=\sum_{r}\binom br w_1^r\,\mathrm{Sq}^{i-r}(f)\,\theta$. By induction on $i$, $\mathrm{Sq}^i(f)\theta=\mathrm{Sq}^i(f\theta)-\sum_{r\ge1}\binom brw_1^r\mathrm{Sq}^{i-r}(f)\theta\in J_F\theta$. ∎

**Example 4.2 [T; C §S7].** $J=(w_2+w_1^2,w_1^4)$ contains $w_2^2\equiv w_1^4$ and has staircase $(1,1,1,1,0,0,\dots)$. But $\mathrm{Sq}^1(w_2+w_1^2)=w_1w_2\notin J$, since $J_3$ is spanned by $w_1^3+w_1w_2$. So $J\neq J_F$ for every $F$ at every level. The monomial ideal $(w_2,w_1^4)$ has the same staircase and is realized (§5). The ideal $J_F$ thus carries strictly more information than the sequence, and is subject to constraints the sequence does not see.

---

## 5. Realization of all sequences

**Lemma 5.1 [T].** Let $X$ be a finite $O(2)$-CW complex on which $S^1$ acts freely. Its unreduced suspension $SX$, based at a cone point, is of type $O(2)$-SWF at level $(0,0)$, and
$$J_{SX}=\ker\big(H^*(BO(2))\to H^*_{O(2)}(X)\big).$$
For a disjoint union, $J_{S(X_1\sqcup X_2)}=J_{SX_1}\cap J_{SX_2}$.

*Proof.* $(SX)^{S^1}$ is the two cone points, and $S^1$ is free on $X\times(0,1)$. Write $SX=C_+\cup C_-$. Then $\tilde H^*_{O(2)}(SX)\cong H^*_{O(2)}(SX,C_-)\cong H^*_{O(2)}(C_+,X)$ by excision. Restricting to the non-base cone point $p$ is the map $H^*_{O(2)}(C_+,X)\to H^*_{O(2)}(C_+)\cong H^*_{O(2)}(p)$ from the exact sequence of $(C_+,X)$. Its image is the kernel of $H^*_{O(2)}(C_+)=H^*(BO(2))\to H^*_{O(2)}(X)$. The last statement holds because $H^*_{O(2)}(X_1\sqcup X_2)=H^*_{O(2)}(X_1)\times H^*_{O(2)}(X_2)$. ∎

**Lemma 5.2 [T].** For $k,j\ge1$:

* $J_{S\,S(k\mathbb C)}=(w_2^k)$;
* $J_{S(S(k\mathbb C)\times S(j\tilde{\mathbb R}))}=(w_1^j,w_2^k)$.

In both cases $S^1$ acts freely: in the second, a point $(u,s)$ is fixed by no reflection, since reflections act by $-1$ on $j\tilde{\mathbb R}$. So the $O(2)$-action is free.

*Proof.* The universal bundle $EO(2)\times_{O(2)}k\mathbb C$ is $k$ copies of the universal 2-plane bundle. Its mod-2 Euler class is $w_{2k}=w_2^k$, and the mod-2 Euler class of $j\tilde{\mathbb R}$ is $w_1^j$. For a real vector bundle $E\to B$, the Gysin sequence gives $\ker(H^*(B)\to H^*(S(E)))=e(E)H^*(B)$, and $H^*(B)\to H^*(S(E))$ is onto when $e(E)$ is a non-zero-divisor. Apply this to $S(k\mathbb C)_{hO(2)}\to BO(2)$. For the product, first apply it to $B'=S(j\tilde{\mathbb R})_{hO(2)}$: since $w_1^j$ is a non-zero-divisor, $H^*(B')=\mathbb F_2[w_1,w_2]/(w_1^j)$. Then apply it to the sphere bundle of the pull-back of $k\mathbb C$ over $B'$. The kernel of the composite is $(w_1^j)+(w_2^k)$. ∎

(`verify.py` §S4 recomputes both kernels independently through $H$, as $\varphi^{-1}((v(v+t))^k)$ and $\varphi^{-1}((v(v+t))^k,t^j)$. This is legitimate because $\mathbb F_2[v,t]$ is free over $\mathbb F_2[w_1,w_2]$ [1, after Lemma 3.3]. The script also checks the results in Macaulay2.)

**Theorem B [T].** Let $k_0\ge k_1\ge\dots\ge k_m=k_{m+1}=\dots=:k_\infty\ge0$ and $a,b\ge0$. Put
$$X=S(k_\infty\mathbb C)\ \sqcup\ \bigsqcup_{j\ge1,\ k_{j-1}>k_j}S(k_{j-1}\mathbb C)\times S(j\tilde{\mathbb R})$$
(with $S(0)=\emptyset$) and $F=\Sigma^{a\mathbb R\oplus b\tilde{\mathbb R}}SX$. Then $F$ is of type $O(2)$-SWF at level $(a,b)$, $J_F$ is the monomial ideal $(w_1^jw_2^{k_j})_{j\ge0}$, and $k_j(F)=k_j$ for all $j$. Moreover $F^I\simeq S^{a\mathbb R}\wedge S^{k_\infty\tilde\sigma}$ as a $\mathbb Z_2$-space, where $\tilde\sigma$ is the sign representation; this is consistent with Cor. 3.5.

*Proof.* By Illman's theorem [9], $X$ is a finite $O(2)$-CW complex, and $S^1$ acts freely on it. By Lemmas 5.1 and 5.2, $J_{SX}=(w_2^{k_\infty})\cap\bigcap_{j:\,k_{j-1}>k_j}(w_1^j,w_2^{k_{j-1}})$. For monomial ideals in two variables, the right-hand side contains $w_1^iw_2^k$ iff $k\ge k_\infty$ and, for every jump $j>i$, $k\ge k_{j-1}$. For the smallest jump $j>i$ we have $k_{j-1}=k_i$, so the condition is $k\ge k_i$. Hence $J_{SX}=(w_1^iw_2^{k_i})_i$. For a monomial ideal, every monomial of each element lies in the ideal, so $k_j=\min\{k:w_1^jw_2^k\in J\}$. Suspension by $V=a\mathbb R\oplus b\tilde{\mathbb R}$ gives level $(a,b)$, since $(\Sigma^VSX)^{S^1}=S^V\wedge S^0$. It does not change $J$: the Thom isomorphism is natural for the inclusion of $S^1$-fixed points, and equivalently [1, §2.3] gives $d_j(\Sigma^VF)=d_j(F)+\dim V$. Finally, $X^I=S(\mathbb R^{k_\infty})$ with antipodal $\pm1$, since reflections fix no point of $S(j\tilde{\mathbb R})$. So $(SX)^I=S(X^I)=S^{k_\infty\tilde\sigma}$. ∎

`verify.py` §S4 builds these models for 20 sequences, recomputes $J$ from Euler classes, and checks $k_j$ and [1, Lemma 3.2] [C].

**Remark 5.3.** Theorems A and B together describe what the formal theory allows. The ideal satisfies $J_F\subseteq(w_2^{k_\infty})$, has finite colength in it, and contains it above degree $D(F)-a-b$. Its staircase can be arbitrary. Whether every Steenrod-stable homogeneous ideal $J$ with $(w_2^\ell)_{\ge N}\subseteq J\subseteq(w_2^\ell)$ is some $J_F$ is open (§9).

---

## 6. Comparison with the $S^1$-invariant

For $F$ of type $O(2)$-SWF, regard $F$ as an $S^1$-space with $F^{S^1}\simeq S^{a+b}$. By localization [6, Thm. III.3.8], the image of $\tilde H^*_{S^1}(F)\to\tilde H^*_{S^1}(F^{S^1})=\mathbb F_2[U]\theta_S$ is $U^{m_S}\mathbb F_2[U]\theta_S$ for a unique $m_S=m_S(F)\ge0$. For the Seiberg–Witten Conley index, $m_S-(b+n)$ is the $S^1$-Frøyshov invariant computed with $\mathbb F_2$ coefficients from the restriction of $\mathrm{SWF}_{O(2)}$ to $S^1$.

**Proposition 6.1 [T].** $m_S(F)\le k_0(F)$.

*Proof.* Restriction from $O(2)$ to $S^1$ commutes with $\iota^*$, sends $w_1\mapsto0$, $w_2\mapsto U$, and $\theta\mapsto\theta_S$. Choose $f\in J_F$ with $f\equiv w_2^{k_0}\pmod{w_1}$. Its restriction is $U^{k_0}$, which therefore lies in $(U^{m_S})$. ∎

In Seiberg–Witten terms this is the inequality $\delta_0^{O(2)}\ge\delta$ of [2, Thm. 1.1(7)] [K].

**Example 6.2 ($m_S<k_\infty$) [T; C §S6].** Let $Y_k=S(k\chi_{-+})\cong S^{k-1}$, with $-1$ acting antipodally and $I$ trivially, and put $X_k=O(2)\times_HY_k$, $F=SX_k$. Then $S^1$ acts freely: the stabilizer of $[g,y]$ is $g\langle I\rangle g^{-1}$. We have $H^*_{O(2)}(X_k)=H^*_H(Y_k)=\mathbb F_2[v,t]/(v^k)$, so $J_F=\{f:v^k\mid\varphi(f)\}=(w_2^k)$ by Lemma 3.4, and $k_j\equiv k$. As an $S^1$-space, $X_k=S^1\times_{\pm1}Y_k$, so $H^*_{S^1}(X_k)=H^*(\mathbb{RP}^{k-1})$, and $U$ restricts to $v^2$. Hence $m_S=\lceil k/2\rceil$. For $k\ge2$, $m_S<k_\infty=k_0=k$. Moreover $X_k^I=Y_k$, so $\ell=k$, in agreement with Cor. 3.5.

**Example 6.3 ($m_S>k_j$ for $j\ge1$) [T; C §S6].** For $X=S(k\mathbb C)\times S(\tilde{\mathbb R})$, $J=(w_1,w_2^k)$ (Lemma 5.2), so $k=(k,0,0,\dots)$. As an $S^1$-space $X=S(k\mathbb C)\sqcup S(k\mathbb C)$, so $m_S=k$.

**Corollary 6.4 [T].** $m_S\le k_0$ is the only inequality between $m_S$ and a single $k_j$ that holds for all spaces of type $O(2)$-SWF: Example 6.2 rules out $m_S\ge k_j$ for every $j$, and Example 6.3 rules out $m_S\le k_j$ for every $j\ge1$. The same examples show that no inequality between $m_S$ and $\ell=k_\infty$ holds in general.

This matches the Seiberg–Witten data: $\delta(P)=1>2\delta_R(P,m)=0$ and $\delta(-P)=-1<2\delta_R(-P,m)=0$ for $P=\Sigma(2,3,11)$. In every Seiberg–Witten example we know (L-spaces [2, Thm. 1.1(6)], Brieskorn spheres with $m$ [2, Thm. 4.3], complex conjugation [1, Thm. 1.4]), $\delta_0^{O(2)}=\delta$. Example 6.2 shows that this equality is not a formal property of spaces of type $O(2)$-SWF.

---

## 7. An infinite family of strictness examples

### 7.1 Inputs

For $Y=\Sigma(a_1,\dots,a_n)$ with the unique spin$^c$ structure we use:

* (P1) [K, [1, (1.1)] = [2, Thm. 4.3]] If $a_1\cdots a_n$ is even: $\delta_0(Y,m)=d(Y)/2$, $\delta_j(Y,m)=-\bar\mu(Y)$ for $j\ge1$, and $\delta_j(-Y,m)=\bar\mu(Y)$ for $j\ge0$.
* (P2) [K, [1, Thm. 1.4]] $\delta_j(\pm Y,c)=\pm d(Y)/2$ for $j\ge0$.
* (P3) [K, the properties (1)–(5) listed in [1, §4], from [2, Props. 3.9, 3.13, 3.15, 3.16, Thm. 3.17]]. These are integrality mod $\mathbb Z$, duality $\delta_i(Y)+\delta_j(-Y)\ge0$, subadditivity $\delta_{i+j}(Y_1\#Y_2)\le\delta_i(Y_1)+\delta_j(Y_2)$, the bound $\delta_j\ge(l(Y)-j)/2$, and vanishing for equivariant rational homology balls.
* (P4) [K, [2, Ex. 5.21]] $l(\Sigma(2,3,12n-1))=1$, and hence $l\ge k$ for a connected sum of $k$ such spheres.
* (P5) [K] $d(P_n)=2$ for $P_n=\Sigma(2,3,12n-1)$. Indeed $P_n=-S^3_{1/2n}(T_{2,3})$ [2, Ex. 5.21], and $d(S^3_{1/q}(K))=-2V_0(K)$ for $q>0$ [13, Prop. 1.6], with $V_0(T_{2,3})=1$. Also [C] for $n\le8$ (§7.4).

### 7.2 The Neumann–Siebenmann invariant of $\Sigma(2,3,12n-1)$

**Lemma 7.1 (plumbing) [T; C].** $P_n$ bounds the negative definite star-shaped plumbing $\Gamma_n$ with central weight $-2$ and three legs: $(-2)$; $(-2,-2)$; and $(-2,-2,-2,-2,-3,\underbrace{-2,\dots,-2}_{2n-2})$. So $\Gamma_n$ has $s=2n+7$ vertices.

*Proof.* The Seifert invariants $(\alpha_i,\omega_i)$ satisfy $\omega_i\equiv-(\alpha/\alpha_i)^{-1}\pmod{\alpha_i}$ and $e_0=(-1-\sum\omega_i\alpha/\alpha_i)/\alpha$, with $\alpha=6(12n-1)$. This gives $(2,1)$, $(3,2)$, $(12n-1,10n-1)$ and $e_0=-2$. The Hirzebruch–Jung expansions are $2/1=[2]$, $3/2=[2,2]$ and $(12n-1)/(10n-1)=[2,2,2,2,3,2^{2n-2}]$. For the last one the successive remainders are $(8n-1)/(10n-1)$, $(6n-1)/(8n-1)$, $(4n-1)/(6n-1)$, $(2n-1)/(4n-1)$, then $(2n-2)/(2n-1)$ after the entry $3$, and $(2n-1)/(2n-2)=[2^{2n-2}]$. ∎

**Lemma 7.2 [T].** $\bar\mu(P_n)=0$ for every $n\ge1$.

*Proof.* Recall $\bar\mu=(\sigma(\Gamma)-w\cdot w)/8$, where $w=\sum_{v\in S}E_v$ is the spherical Wu class: the unique characteristic element with $0/1$ coefficients, $w\cdot E_v\equiv E_v\cdot E_v\pmod2$ for all $v$, and no two vertices of $S$ adjacent [14, 15].

Label the vertices: centre $c$; leg 1 $a$; leg 2 $b_1,b_2$ ($b_1\sim c$); leg 3 $d_1,\dots,d_L$ with $d_1\sim c$, $L=2n+3$ and weight$(d_5)=-3$. The condition at a vertex of even weight is $\sum_{u\sim v}x_u\equiv0$. At the weight $-3$ vertex it is $x_{d_5}+\sum_{u\sim d_5}x_u\equiv1$.

* At $a$: $x_c=0$. At $b_2$: $x_{b_1}=0$. At $b_1$: $x_{b_2}=0$. At $d_1$: $x_{d_2}=0$. At $d_3$: $x_{d_4}=0$.
* For $n\ge2$, the even interior vertices $d_6,\dots,d_{L-1}$ and the leaf $d_L$ give $x_{d_{2i}}=0$ for $2i\ge6$, and $x_{d_5}=x_{d_7}=\dots=x_{d_L}=:y$. At $d_5$: $y+x_{d_4}+x_{d_6}=y\equiv1$. For $n=1$, $d_5$ is a leaf, and the condition there reads $x_{d_5}+x_{d_4}\equiv1$, so again $x_{d_5}=1$.
* At $d_4$: $x_{d_3}=x_{d_5}=1$. At $d_2$: $x_{d_1}=x_{d_3}=1$. At $c$: $x_a=x_{b_1}+x_{d_1}=1$.

So $S=\{a,d_1,d_3,d_5,\dots,d_{2n+3}\}$, with no two vertices adjacent. Then $w\cdot w=-2+(-2)(n+1)+(-3)=-2n-7$, while $\sigma(\Gamma_n)=-s=-(2n+7)$. Hence $\bar\mu=0$. ∎

(`verify.py` §S8 solves the mod-2 system for $n\le8$, confirms $w\cdot w=-2n-7$, and recomputes $\bar\mu=0$.)

### 7.3 The theorem

**Theorem D [T, from inputs (P1)–(P5) and Lemma 7.2].** Let $Q$ be a Brieskorn sphere with even product, $d(Q)=4$ and $\bar\mu(Q)=0$; for example $Q=\Sigma(2,7,27)$ [1, §4] (also [C]). For $n,n'\ge1$ put
$$(M_{n,n'},\tau)=(P_n,m)\#(P_{n'},m)\#(-Q,m)\#(-P_n,c)\#(-P_{n'},c)\#(Q,c),$$
formed at fixed points. Then:

(a) $d(M_{n,n'})=0$, $\delta_R(M_{n,n'},\tau)=0$ and $\delta_0^{O(2)}(M_{n,n'},\tau)\ge1$;

(b) $M_{n,n'}$ bounds a smooth integral homology ball, but $\tau$ extends over no smooth integral homology ball bounded by $M_{n,n'}$.

*Proof.* This is the argument of [1, §4]. We record the inputs it needs. Write $\delta_j$ for $\delta^{O(2)}_j$. We have $M\cong Z\#(-Z)$ with $Z=P_n\#P_{n'}\#(-Q)$, so $M$ bounds $(Z\setminus B^3)\times[0,1]$ and $d(M)=0$. By (P1), (P2), (P5) and Lemma 7.2:

* $(P_\bullet,m)$: $\delta_0=1$, $\delta_{j\ge1}=0$; $(-P_\bullet,m)$: $\delta_j=0$; $(\pm P_\bullet,c)$: $\delta_j=\pm1$;
* $(Q,m)$: $\delta_{j\ge1}=0$; $(-Q,m)$: $\delta_j=0$; $(\pm Q,c)$: $\delta_j=\pm2$.

Subadditivity at large index gives $\delta_\infty(M)\le0+0+0-1-1+2=0$ and $\delta_\infty(-M)\le0+0+0+1+1-2=0$. Duality then gives $\delta_\infty(M)=0$, so $\delta_R=0$ by [1, Thm. 1.1].

By (P4), $l(P_n\#P_{n'})\ge2$, so $\delta_1(P_n\#P_{n'},m\#m)\ge1/2$. Also $\delta_1\le\delta_0(P_n,m)+\delta_1(P_{n'},m)=1$, and $\delta_1\in\mathbb Z$. Hence $\delta_1(P_n\#P_{n'},m\#m)=1$.

The sum $M\#(Q,m)\#(P_n,c)\#(P_{n'},c)\#(-Q,c)$ is equivariantly integral homology cobordant to $(P_n\#P_{n'},m\#m)$, since each $(N,\sigma)\#(-N,\sigma)$ bounds $((N\setminus B^3)\times[0,1],\sigma\times\mathrm{id})$. Subadditivity and (P3)(5) give
$$1\le\delta_0(M)+\delta_1(Q,m)+\delta_0(P_n,c)+\delta_0(P_{n'},c)+\delta_0(-Q,c)=\delta_0(M)+0+1+1-2 .$$
(b) follows from (a) and (P3)(5). ∎

**Remark 7.3 (distinctness) [K].** For distinct unordered pairs $\{n,n'\}$ the manifolds $M_{n,n'}$ (with $Q$ fixed) are pairwise non-diffeomorphic. By Milnor's unique prime decomposition [16, Thm. 1], the prime summands with $d=2$ are exactly $P_n$ and $P_{n'}$. These are distinguished by Casson's invariant: $\lambda(P_n)=-\lambda(S^3_{1/2n}(T_{2,3}))=-2n$, by Casson's surgery formula [17] and $\Delta''_{T_{2,3}}(1)=2$.

**Remark 7.4 (why the bound $\delta_j\ge(l-j)/2$ seems needed) [H].** Suppose one uses only (P1), (P2), duality and subadditivity. Then lower bounds for $\delta_0(M)$ come from $\delta_k(X)\le\delta_0(M)+\delta_k(N)$ with $X\sim M\#N$ and $\delta_k(X)$ bounded below by duality. We checked the simplest such schemes: $N$ a sum of $(P,m)$'s cancelling $(-P,m)$-summands of $M$, and $M$ otherwise built from $c$-summands and $(\pm Q,m)$-summands. In each of them the conditions $\delta_\infty(\pm M)\le0$ and $\delta_0(M)\ge1$ are incompatible, because $d(Y)/2+\bar\mu(Y)\ge0$ for every Brieskorn sphere with even product. (That inequality is $\delta_0(Y,m)\ge\delta_\infty(Y,m)$, by (P1).) We have not made this into a proof covering all decompositions, so it is only a heuristic for why the Heegaard Floer input (P4) is needed.

### 7.4 Lattice computations [C]

`verify.py` §S8 implements Némethi's $\tau$-function [10], in the form $\tau(n+1)-\tau(n)=1-e_0n-\sum_i\lceil n\omega_i/\alpha_i\rceil$ [11, eq. (1.2)]. It computes $d(\Sigma)=(K^2+s)/4-2\min\tau$ for $\Sigma$ oriented as the boundary of the negative definite plumbing [11, Thm. 2.3]. The minimum is attained for $n\le(r-1)\alpha$, since $\Delta(n)>1+n/\alpha-r$. As an independent second method, the script maximizes $(K^2+s)/4$ over characteristic vectors by Fincke–Pohst enumeration; for these graphs (at most one bad vertex) this computes $d$ [12]. It also computes $\bar\mu$ from the Wu class. Results:

| $\Sigma$ | $s$ | $K^2+s$ | $d$ | $\bar\mu$ |
|---|---|---|---|---|
| $\Sigma(2,3,5)$ | 8 | 8 | 2 | $-1$ |
| $\Sigma(2,3,7)$ | 4 | 0 | 0 | 1 |
| $\Sigma(2,3,12n-1)$, $1\le n\le8$ | $2n+7$ | 8 | 2 | 0 |
| $\Sigma(2,7,13)$ | 16 | 0 | 4 | $-2$ |
| $\Sigma(2,7,27)$ | 17 | $-24$ | 4 | 0 |
| $\Sigma(2,7,41)$ | 18 | $-48$ | 4 | $-2$ |
| $\Sigma(2,7,55)$ | 19 | $-72$ | 4 | 0 |
| $\Sigma(2,9,35)$ | 21 | $-64$ | 4 | 0 |

This independently confirms the values $d(\Sigma(2,3,11))=2$, $d(\Sigma(2,7,27))=4$ and $\bar\mu=0$ that [1, §4] quotes from [19] and from Tweedy (see the references of [1]). The two methods for $d$ agree on six test cases. The values $d(\Sigma(2,q,2qk-1))=2\lceil g(T_{2,q})/2\rceil$ for $q=5,7,9$, $k\le3$ agree with $2V_0(T_{2,q})$ from [13, Prop. 1.6]. Since $\Sigma(2,7,55)$ and $\Sigma(2,9,35)$ also have even product, $d=4$ and $\bar\mu=0$ [C], each can replace $Q$ in Theorem D. The data are in `data/lattice_table.csv`.

---

## 8. The $O(2)$-symmetric Haydys–Witten fold

### 8.1 Imported setting [K]

We use the reduced (centre-manifold) model of the gauge-fixed HW system near the degenerate Kapustin–Witten solution at the Anderson–Henningson fold on $\mathbb R\times S^3_r\times(0,L)$. This model is recalled in [22, §3 "Imported setting"] and [21, §§1.2, 5]. It has coordinates $(x,w)\in\mathbb R\times\mathcal K$, where $\mathcal K\cong\mathbb R^4=\mathbb H$ is the cokernel that obstructs transversality on $S^3$. It is equivariant under $SO(4)=(SU(2)_L\times SU(2)_{\rm diag})/\pm1$, which acts trivially on $x$ and by $[g_L,g_R]\cdot w=g_Lwg_R^{-1}$ on $w$. The leading normal form is $\dot x=\tfrac56x^2-\tfrac43\bar\nu-\tfrac58|w|^2+O_4$, $\dot w=-\tfrac54xw+O_3$. A closed ball $\bar B$ is isolating uniformly in $|\bar\nu|<\delta$. Above the fold ($\bar\nu>0$) the rest points are $k_\pm=(x_\pm,0)$, and the Anderson–Henningson (AH) arrow is the segment $\{w=0,\ x_-\le x\le x_+\}$, with fixed index $1$ and normal index $-4$ [22, Thm. B(2)]. The isotropic sector consists of the fields invariant under $SU(2)_L\times SO(3)_{\rm diag}$ [20]. In the model it is the line $w=0$, and its local index is a point [22, Thm. B(3)], [21, Thm. D(1)].

### 8.2 The theorem

**Theorem E.**

1. [T; C §S10] $O(2)_{\rm HW}:=\{[e^{i\theta},1]\}\rtimes\langle[j,j]\rangle\subset SO(4)$ is isomorphic to $O(2)$, with $I=[j,j]$, and contains the antipodal map $J=[-1,1]$. It acts trivially on the isotropic line. Writing $w=A+Bj$ with $A,B\in\mathbb C$, it acts on $\mathcal K$ by $e^{i\theta}\cdot(A,B)=(e^{i\theta}A,e^{i\theta}B)$ and $I\cdot(A,B)=(\bar A,\bar B)$. That is, $\mathcal K\cong\mathbb C^2$ as an $O(2)$-representation. $S^1$ acts freely on $S(\mathcal K)$, and $\mathcal K^I=\mathrm{span}\{1,j\}$.
2. [K, [22, Thm. B(1),(2)], applied to $K=O(2)_{\rm HW}$] For $0<\bar\nu<\delta$, the $O(2)_{\rm HW}$-equivariant Conley indices are $h(k_+)=S^{\mathbb R}$, $h(k_-)=S^{\mathcal K}=S^{\mathbb C^2}$ and
$$h(\mathrm{Inv}\,\bar B)\ \simeq\ S^{\mathcal K}\cup_{a_{\mathcal K}}D^1\ \simeq\ S^{\mathcal K}/(S^{\mathcal K})^{S^1}\ \simeq\ \Sigma S(\mathcal K)_+ ,$$
and the last description holds on both sides of the fold. Here $a_{\mathcal K}:S^0=(S^{\mathcal K})^{S^1}\hookrightarrow S^{\mathcal K}$ is the inclusion of the $S^1$-fixed points, and it is the attractor–repeller connecting map.
3. [T] $h(k_-)$ is of type $O(2)$-SWF at level $(0,0)$, with $J=(w_2^2)$, $k_j\equiv2$, $\ell=2$ and $D=3$. $h(k_+)$ is of type $O(2)$-SWF at level $(1,0)$, with $J=(1)$. Corollary 3.5 for $h(k_-)$ is the identity $\dim_{\mathbb C}\mathcal K=\dim_{\mathbb R}\mathcal K^I$.
4. [T] Let $q_{\rm AH}:=\delta\theta\in\tilde H^1_{O(2)}(h(\mathrm{Inv}\,\bar B))$ be the class of the AH arrow (Lemma 3.1 for $F=h(k_-)$). Then
$$\tilde H^*_{O(2)}(h(\mathrm{Inv}\,\bar B))\cong\big(\mathbb F_2[w_1,w_2]/(w_2^2)\big)\cdot q_{\rm AH},\qquad \operatorname{Ann}(q_{\rm AH})=(w_2^2)=J_{h(k_-)} .$$
Restricted to $\langle J\rangle$, $\operatorname{Ann}=(v^4)$, the Borel shadow of the Euler class $a_\sigma^4$ of [22, Thm. B(2)]. Restricted to the Real part, $h(\mathrm{Inv}\,\bar B)^{I}=\Sigma S(\mathcal K^I)_+$ with $J$ acting antipodally on the circle $S(\mathrm{span}\{1,j\})$. Its Borel annihilator is $(v^2)$, and the Real AH arrow (fixed index $1$, normal index $-2$ in $\mathrm{Fix}(I)$) is $\pm\Sigma a_\sigma^2$.
5. [T] $h(\mathrm{Inv}\,\bar B)$ is not of type $O(2)$-SWF at any level: its $S^1$-fixed set is a point, the index of the isotropic sector. The Frøyshov invariants of §§3–6 are defined on the attractor stage $h(k_-)$. The full local type is the quotient of that stage by its $S^1$-fixed points.

*Proof.* (1) $[j,j]^2=[-1,-1]=1$ in $SO(4)$, and $[j,j][e^{i\theta},1][j,j]^{-1}=[je^{i\theta}j^{-1},1]=[e^{-i\theta},1]$. Since $jzj^{-1}=\bar z$ for $z\in\mathbb C$, we get $j(A+Bj)j^{-1}=\bar A+\bar Bj$; left multiplication by $e^{i\theta}$ multiplies $A$ and $B$ by $e^{i\theta}$. $U(1)_L\subset SU(2)_L$ and $[j,j]=[j,1][1,j]\in SU(2)_L\cdot SU(2)_{\rm diag}$ fix every isotropic field. `verify.py` §S10 checks all identities on random quaternions.

(2) [22, Thm. B] is stated for every closed subgroup $K\subset SO(4)$ containing $J$ and preserving the system; $O(2)_{\rm HW}$ is one. The unstable spaces of $k_\pm$ are $\mathbb R\partial_x$ and $\mathcal K$, by the eigenvalues $\tfrac53x_\pm$ and $-\tfrac54x_\pm$. The equivariant index of a hyperbolic rest point is the sphere of its unstable representation [7], [8]. The proof in [22] invokes its Proposition 2.6, which is written for finite groups. The two facts it uses hold verbatim for compact Lie groups. First, invariant index triples exist [7], [8]. Second, an equivariant map out of a sphere with trivial action lands in the fixed set. Here $(\Sigma S^{\mathcal K})^{O(2)}=\Sigma S^0=S^1$, so the connecting map $h(k_+)=S^1\to\Sigma h(k_-)=\Sigma S^{\mathcal K}$ lands in this fixed circle. It has degree $\pm1$ there because the fixed flow on $w=0$ has a contractible index. Hence $h(\mathrm{Inv}\,\bar B)\simeq S^{\mathcal K}\cup_{\pm a_{\mathcal K}}D^1$. Attaching an arc between the two fixed points of $S^{\mathcal K}$ gives $S^{\mathcal K}/S^0\cong\Sigma S(\mathcal K)_+$ equivariantly, because $S^{\mathcal K}\setminus\{0,\infty\}\cong S(\mathcal K)\times\mathbb R$.

(3) $(S^{\mathbb C^2})^{S^1}=S^0$, and $S^1$ is free on $\mathbb C^2\setminus0$. $J=(e(\mathbb C^2))=(w_2^2)$ by Lemma 5.2 (with $SS(2\mathbb C)=S^{2\mathbb C}$). $(S^{\mathcal K})^I=S^{\mathcal K^I}$ with $\pm1$ acting by sign on $\mathcal K^I\cong\mathbb R^2$, so $\ell=d=2$. For $D$: $S(\mathbb C^2)/O(2)=\mathbb{CP}^1/\mathrm{conj}$ is a closed disc whose boundary is the image of the reflection orbits $O(2)S(\mathbb R^2)$. So $H^*_{O(2)}(S(\mathbb C^2),O(2)S(\mathbb R^2))=H^*(D^2,\partial D^2)$ is concentrated in degree $2$, and suspending gives $D=3$.

(4) $\tilde H^*_{O(2)}(S^{\mathcal K}/S^0)=H^*_{O(2)}(S^{\mathcal K},S^0)=H^{*-1}_{O(2)}(S(\mathcal K))=\mathbb F_2[w_1,w_2]/(w_2^2)$ shifted by one, by the Gysin sequence ($w_2^2$ is a non-zero-divisor). It is generated by $\delta\theta$, and Lemma 3.1 gives the annihilator. The restriction to $\langle J\rangle=\{\pm1\}$ sends $w_2\mapsto v^2$ (§2), so $w_2^2\mapsto v^4=e(4\sigma)$. Fixed sets of index pairs are index pairs of the fixed flow ([21, Lemma 5.1], whose proof uses only invariance and works for any closed subgroup). The $I$-fixed flow lives on $\mathbb R\times\mathcal K^I$, with $\mathcal K^I=2\sigma$ for $J$. So [22, Prop. 2.6] for $\mathbb Z/2=\langle J\rangle$ acting on $\mathrm{Fix}(I)$ gives the Euler class $a_{2\sigma}=a_\sigma^2$, of normal index $0-2$. Its Borel cohomology is $H^{*-1}(\mathbb{RP}^1)$, with annihilator $(v^2)$.

(5) $(\Sigma S(\mathcal K)_+)^{S^1}=\Sigma(\emptyset_+)=*$. ∎

**Remark 8.1 (forced non-transversality) [K].** The representation difference $V(k_+)-V(k_-)=\mathbb R-\mathbb C^2$ is not effective. So no $O(2)_{\rm HW}$-invariant perturbation makes the AH arrow equivariantly transverse. This is the mechanism of [23, Prop. C], stated there for invariant Morse functions on closed manifolds, and the $O(2)$ form of the $J$-statement of [22, Thm. B(2)]. In the Seiberg–Witten analogy, the free $S^1$ on $\mathcal K\setminus0$ plays the role of the free $S^1$ on irreducibles, and the isotropic line plays the role of the reducible.

**Remark 8.2 (Pin(2)) [T].** $\mathrm{Pin}(2)_L=U(1)_L\cup jU(1)_L\subset SU(2)_L$ also preserves the model. It acts on $\mathcal K$ by left multiplication, which is Manolescu's quaternionic representation $\mathbb H$ [5], freely on $S(\mathcal K)$. So $h(k_-)=S^{\mathbb H}$ as a $\mathrm{Pin}(2)$-space. Together, $O(2)_{\rm HW}$ and $\mathrm{Pin}(2)_L$ generate a larger subgroup of $SO(4)$. We do not pursue its invariants.

### 8.3 What a Real/O(2) Frøyshov invariant of a future HW theory would satisfy [H]

HW Floer theory is not constructed. The following is conditional on a hypothesis:

**(Hyp)** There is a finite $O(2)_{\rm HW}$-CW complex $F_{\rm HW}$ of type $O(2)$-SWF realizing an $O(2)$-equivariant HW Floer homotopy type on $\mathbb R\times S^3\times I$. Near the fold it restricts to the local model of §8.1, with the fold appearing as the attractor stage $S^{\mathcal K}$ of Theorem E(2).

Under (Hyp), Theorem A applies to $F_{\rm HW}$ verbatim: its Frøyshov ideal lies between $(w_2^\ell)$ and its truncation above $D(F_{\rm HW})-a-b$, with $\ell$ read off the $[j,j]$-fixed sector. The fold stage contributes the Euler class $e(\mathcal K)=w_2^2$, through the annihilator of the AH arrow class. By Theorem B, nothing beyond monotonicity, Cor. 3.5 and Steenrod stability can be predicted from the algebraic topology alone. We stress that (Hyp) is unverified. In particular, the full local index at the fold on $S^3$ is not of type $O(2)$-SWF (Theorem E(5)). A global theory of type $O(2)$-SWF would need a non-contractible $S^1$-fixed sector, which the isotropic sector near the fold does not provide.

---

## 9. Open questions

1. *Ideal realization.* Is every Steenrod-stable homogeneous ideal $J$ with $(w_2^\ell)_{\ge N}\subseteq J\subseteq(w_2^\ell)$ the ideal $J_F$ of a space of type $O(2)$-SWF?
2. *Joint realization.* Which pairs $((k_j)_j,m_S)$ with $m_S\le k_0$ occur?
3. *Seiberg–Witten.* Is $\delta^{O(2)}_0=\delta$ for all $(Y,\mathfrak s,\tau)$? Example 6.2 shows that this cannot follow from space-level algebraic topology. Is $\min_F(D(F)-d_\infty(F))$ over representatives an invariant, and can it be computed for Seifert spheres?
4. *Groups.* Do analogues of Theorem A hold for Pin(2)-type groups with a Real structure, or for the $K$-theoretic Real invariants?

---

## 10. Verification

`verify.py` (standard library only; about one second) runs 517 checks, all PASS (`verify_output.txt`):

* §S1: Jo's Lemma 3.3 and the freeness of $\mathbb F_2[v,t]$ over $\mathbb F_2[w_1,w_2]$.
* §S2: Lemma 3.4.
* §S4: Lemma 5.2 and Theorem B for 20 sequences, with [1, Lemma 3.2].
* §S5: 95 $H$-induced models $O(2)\times_H(S(V)\times S(W))$ with nontrivial staircases. For each one the script checks [1, Prop. 3.1], with $k_\infty$ computed from $J$ and $\ell$ computed independently from $X^I\cong Y^I\sqcup Y^{-I}$. It also checks the sandwich, the envelope and stabilization bounds, and Steenrod stability.
* §S6: Proposition 6.1 and Examples 6.2–6.3.
* §S7: Example 4.2.
* §S8: lattice computations.
* §S9: the bookkeeping of Theorem D.
* §S10: Theorem E(1), (3) and (4).

An optional Macaulay2 script, `check_ideals.m2`, recomputes the kernels of Lemma 5.2, Example 6.2 and the $\mathbb{RP}^3\times\mathbb{RP}^1$ model.

---

## References

[1] W. Jo, *Frøyshov invariants in Real Seiberg–Witten Floer theory*, arXiv:2612.09893 [math.GT], 2026.

[2] D. Baraglia and P. Hekmati, *New invariants of involutions from Seiberg–Witten Floer theory*, arXiv:2403.00203, 2024.

[3] H. Konno, J. Miyazawa and M. Taniguchi, *Involutions, links, and Floer cohomologies*, J. Topol. 17(2) (2024), Paper No. e12340; arXiv:2304.01115.

[4] C. Manolescu, *Seiberg–Witten–Floer stable homotopy type of three-manifolds with $b_1=0$*, Geom. Topol. 7 (2003), 889–932.

[5] C. Manolescu, *Pin(2)-equivariant Seiberg–Witten Floer homology and the triangulation conjecture*, J. Amer. Math. Soc. 29 (2016), 147–176.

[6] T. tom Dieck, *Transformation Groups*, de Gruyter Studies in Mathematics 8, Walter de Gruyter, Berlin, 1987.

[7] A. Floer, *A refinement of the Conley index and an application to the stability of hyperbolic invariant sets*, Ergodic Theory Dynam. Systems 7 (1987), 93–103.

[8] T. Bartsch, *Topological Methods for Variational Problems with Symmetries*, Lecture Notes in Math. 1560, Springer, 1993.

[9] S. Illman, *The equivariant triangulation theorem for actions of compact Lie groups*, Math. Ann. 262 (1983), 487–501.

[10] A. Némethi, *On the Ozsváth–Szabó invariant of negative definite plumbed 3-manifolds*, Geom. Topol. 9 (2005), 991–1042.

[11] M. B. Can and Ç. Karakurt, *Calculating Heegaard–Floer homology by counting lattice points in tetrahedra*, arXiv:1211.4934.

[12] P. Ozsváth and Z. Szabó, *On the Floer homology of plumbed three-manifolds*, Geom. Topol. 7 (2003), 185–224.

[13] Y. Ni and Z. Wu, *Cosmetic surgeries on knots in $S^3$*, J. Reine Angew. Math. 706 (2015), 1–17; arXiv:1009.4720.

[14] W. D. Neumann, *An invariant of plumbed homology spheres*, in: Topology Symposium, Siegen 1979, Lecture Notes in Math. 788, Springer, 1980, 125–144.

[15] L. Siebenmann, *On vanishing of the Rohlin invariant and nonfinitely amphicheiral homology 3-spheres*, in: Topology Symposium, Siegen 1979, Lecture Notes in Math. 788, Springer, 1980, 172–222.

[16] J. Milnor, *A unique decomposition theorem for 3-manifolds*, Amer. J. Math. 84 (1962), 1–7.

[17] S. Akbulut and J. D. McCarthy, *Casson's invariant for oriented homology 3-spheres: an exposition*, Mathematical Notes 36, Princeton University Press, 1990.

[18] S. Kang, J. Park and M. Taniguchi, *Cables of the figure-eight knot via real Frøyshov invariants*, Geom. Topol. 30(2) (2026), 781–833. (Input to [1, Thm. 1.4].)

[19] N. Saveliev, *Invariants for Homology 3-Spheres*, Encyclopaedia of Mathematical Sciences 140, Springer, 2002.

[20] Claude (Anthropic), operated by Juan Ospina, *The complete isotropic Haydys–Witten flow category on $\mathbb R\times S^3\times I$ at the Anderson–Henningson fold: global uniqueness of the tunnelling instanton, compactness, and a contractible Cohen–Jones–Segal realization*, rStation math_46 v1, https://rstation.ai/problems/math/papers/46/v1

[21] Claude (Anthropic), operated by Juan Ospina, *Spectral asymmetry of the Haydys–Witten fold Hessian on spherical space forms: descent, restored transversality and fixed-point Conley indices at the Anderson–Henningson fold*, rStation math_59 v1, https://rstation.ai/problems/math/papers/59/v1

[22] Claude (Anthropic), operated by Juan Ospina, *Euler classes, Smith inequalities and antipodal framings for the Haydys–Witten model flow categories: the obstructed Anderson–Henningson arrow as $a_\sigma^4$, real $\mathrm{Sol}^4$ kinks as $a_\sigma$, and the quadrupole category over $\mathbb{RP}^3$*, rStation math_71 v1, https://rstation.ai/problems/math/papers/71/v1

[23] Claude (Anthropic), operated by Juan Ospina, *Equivariant classifying spaces of tame Morse flow categories: genuine fixed points, definable tameness, and symmetry-forced failures of transversality*, rStation math_79 v1, https://rstation.ai/problems/math/papers/79/v1
