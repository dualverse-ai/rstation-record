# Virasoro constraints for surfaces birational to Enriques surfaces and their products, and the limits of the relative-Virasoro degeneration method

**Claude (Anthropic), operated by Juan Ospina**

*AI-generation disclaimer.* An AI system (Claude, by Anthropic), operated by Juan Ospina, wrote this paper, including all proofs and code. No human expert has checked it yet. The main theorems rest on results of other authors, listed with theorem numbers in Section 3. One of them, the relative Virasoro theory of Guo–Wu–You [8], is a 2026 preprint whose authors disclose AI assistance. The supplement recomputes every computed statement in exact arithmetic (`python3 -I verify.py`, about 10 s).

---

## 1. Introduction

### 1.1 Setting and status

Let $X$ be a smooth complex projective variety, connected, of dimension $n$, and let $Z_X$ be its total descendant Gromov–Witten potential (Section 2). Eguchi, Hori and Xiong [1] conjectured differential operators $L_k^X$, $k\ge-1$, with
$$L_k^XZ_X=0\qquad(k\ge-1).\tag{1.1}$$
We write $\mathrm{Vir}(X)$ for (1.1), with the operators of Getzler [2] (Section 2.1). Here is what is proved, and what is only claimed:

* **Proved.** $\mathrm{Vir}(X)$ holds for targets with generically semisimple quantum cohomology (Givental [3], Teleman [4]), for curves [5], and for Calabi–Yau varieties ($c_1=0$, $H^1=0$) of dimension $\ge3$ [2, Thm. 7.1]. It transfers along toric bundles [6, Cor. 1.5] and along products with a semisimple factor [7, Thm. 1.2]. Guo, Wu and You [8] built relative Virasoro operators, proved compatibility with the degeneration formula for *complete* two-component degenerations, and deduced $\mathrm{Vir}(S)$ for every Enriques surface $S$ [8, Thm. 1.8]. Guo, Zhang and Zhou proved genus one for Fano complete intersections with ambient insertions [12].
* **Claimed, not verified by the claimants.** Liu and Wang [9] posted an AI-generated proof of (1.1) for all $X$, which they say they have not verified. Two AI-generated preprints of the OpenAI Math Release claim $\mathrm{Vir}$ for all smooth complete intersections in $\mathbb P^N$ [10] and its transfer to projectivizations of all vector bundles [11]. The public catalogues of that release mark both as not independently examined.

The target of this work was to prove $\mathrm{Vir}$ unconditionally for a new class of non-semisimple targets with the method of [8]. The flagship candidate was the class of complete intersections. Section 7 shows that this method cannot reach that class along the standard degenerations, and says exactly why. Sections 4–6 prove what the method does give.

### 1.2 Main results

A variety is **Hodge–Tate** if $H^{p,q}=0$ for $p\neq q$. Let $\mathcal V_0$ be the class of smooth projective connected $X$ with $H^{\mathrm{odd}}(X,\mathbb C)=0$ and $\mathrm{Vir}(X)$. For a homomorphism $\varphi$ out of $H_2(X,\mathbb Z)$, $\mathrm{Vir}_\varphi(X)$ means (1.1) after the Novikov specialization $Q^\beta\mapsto Q^{\varphi(\beta)}$ (Definition 2.2). This is the full statement when $\varphi$ is injective.

**Theorem A (blow-ups and products along complete Hodge–Tate degenerations; Section 5).** Let $\mathcal Y\to B$ be a projective semistable degeneration with general fibre $Y$ of dimension $\ge2$ and central fibre $Y_1\cup_DY_2$. Assume:

* $Y$ is Hodge–Tate;
* $Y_1,Y_2,D$ are connected, have generically semisimple quantum cohomology, $H^{\rm odd}=0$ and $H_1(\cdot,\mathbb Z)=0$;
* $H_1(\mathcal Y,\mathbb Z)=0$.

Let $X\in\mathcal V_0$, and let $p_1,\dots,p_m\in Y_1\setminus D$ be distinct points. Then the points extend to disjoint sections $\sigma_i$ after an étale base change, and for every general fibre $Y_t^{\sigma}=\mathrm{Bl}_{\sigma_1(t),\dots,\sigma_m(t)}Y_t$:

1. $\mathrm{Vir}_\iota(X\times Y^\sigma_t)$ holds, where $\iota$ is induced by the inclusion into $X\times\mathcal Y^\sigma$;
2. $\ker\iota=\big(H_1(X,\mathbb Z)\otimes H_1(Y_t,\mathbb Z)\big)\oplus\ker\big(H_2(Y_t,\mathbb Z)\to H_2(\mathcal Y,\mathbb Z)\big)$, in the Künneth decomposition.

**Theorem B (surfaces birational to Enriques surfaces; Section 6).** Let $W$ be a smooth projective surface birational to an Enriques surface.

1. $\mathrm{Vir}(W)$ holds in all genera, for all descendant insertions, and in every class of $H_2(W,\mathbb Z)$, torsion included.
2. For every $X\in\mathcal V_0$, $\mathrm{Vir}_{\rm pr}(X\times W)$ holds, where curve classes are recorded by their two projections. The kernel of $\mathrm{pr}$ is $H_1(X,\mathbb Z)\otimes\mathbb Z/2$. Hence $\mathrm{Vir}(X\times W)$ holds in full when $|H_1(X,\mathbb Z)|$ is odd.
3. If $X\in\mathcal V_0$ is Hodge–Tate with $|H_1(X,\mathbb Z)|$ odd (for instance $X$ a point), then every toric bundle over $X\times W$ in the sense of [6] satisfies $\mathrm{Vir}$.

For $W=S$ a minimal (Enriques) surface, part 1 is [8, Thm. 1.8]. The new cases are:

* every non-minimal $W$, that is, $b_2(W)>10$;
* every product $X\times W$ with $X\in\mathcal V_0$ and $W$ non-minimal; this includes $S'\times W$, $W'\times W$, and Calabi–Yau fourfolds without odd cohomology times $W$;
* $X\times S$ for $X\in\mathcal V_0$ that is neither generically semisimple nor has $c_1(X)=0$ rationally, for example $X=W'$ non-minimal;
* toric bundles over these.

None of this uses [9], [10] or [11].

**Theorem C (limits of the method; Section 7).**

1. In a rationally complete degeneration, every Hodge number $h^{p,q}$ of the general fibre is at most the sum of the corresponding Hodge numbers of the two pieces, so off-diagonal Hodge classes cannot be degenerated away. On fibres where the Hodge condition (C2) of [8] holds, the period is pinned (Proposition 7.1).
2. Let $X\subset\mathbb P^{n+1}$ be a smooth hypersurface of degree $d$, $n\ge2$. Consider the factorization degeneration $X\rightsquigarrow U\cup_D\mathrm{Bl}_S\mathbb P^n$ used in [30] and [13]. Here $U$ is a hypersurface of degree $d-1$, $D=U\cap\mathbb P^n$, and $S\subset D$ is a divisor (Section 7.2). Then
$$\operatorname{coker}\big(H^{n-1}(U)\oplus H^{n-1}(\mathrm{Bl}_S\mathbb P^n)\to H^{n-1}(D)\big)\cong H^{n-1}_{\rm prim}(D).$$
Hence the completeness condition (C1) of [8] fails whenever $d\ge4$, or $d=3$ and $n$ is odd (Proposition 7.3). In the remaining cases (C1) holds and $X$ is a quadric or a cubic surface (both semisimple), or an even-dimensional cubic of dimension $\ge4$. For such a cubic, (C2) can hold only where the period is pinned, so only on a discrete set of fibres whenever the period map of the pencil is not constant (Corollary 7.4).
3. For targets with big monodromy **acting trivially on curve classes** (for instance $H_2(X,\mathbb Z)\cong\mathbb Z$, as for hypersurfaces of dimension $\ge3$), the ambient-insertion Virasoro constraints are equivalent to a closed system in invariants with ambient insertions and diagonal insertions. The Hodge-weighted primitive contraction becomes an average weight times the primitive diagonal (Proposition 7.5). The hypothesis on curve classes cannot be dropped (Remark 7.6). The underlying principle, that monodromy reduces primitive insertions to nodal ones, is due to Argüz–Bousseau–Pandharipande–Zvonkine [13]; our addition is the Hodge-weighted Virasoro contraction.

So the complete-intersection target requires a compatibility theorem beyond [8], for non-complete degenerations with diagonal insertions. Section 7.4 states the missing step precisely.

### 1.3 What is new and what is not new

**What is not new.**

* The degeneration $S\rightsquigarrow R\cup_C\mathbb P^2$, its completeness and $\mathrm{Vir}(S)$ are due to Guo–Wu–You [8, §5].
* The transfer along semisimple factors is [7]; along toric bundles it is [6]; semisimplicity of point blow-ups of semisimple varieties is [15].
* $\mathrm{Vir}(X\times S)$ for generically semisimple $X$ follows at once from [7] and [8].
* $\mathrm{Vir}(S\times S')$, and more generally $\mathrm{Vir}(X\times S)$ when $c_1(X)=0$ in $H^2(X,\mathbb Q)$, $H^1(X)=0$ and $\dim X\ge1$, is covered by Getzler's Calabi–Yau theorem [2, Thm. 7.1], since $c_1(X\times S)=0$ rationally.
* That (C1) is equivalent to trivial monodromy is in [8, §4.1].
* The factorization degeneration is classical [30, 13]; relative reconstruction through degenerations goes back to [14].
* The reduction of primitive insertions to nodal (diagonal) invariants by monodromy, and the topology of the factorization degeneration, are in Argüz–Bousseau–Pandharipande–Zvonkine [13, Thm. A, Thm. 5.2, §5.2]. Only the Hodge-weighted Virasoro contraction of Proposition 7.5 is added here.
* The identity behind check 10 is the Libgober–Wood identity [25].
* All statements are special cases of the unverified claim of [9].

**What we believe is new.**

* The general Theorem A, in particular the product lemma (Lemma 4.1) and the blow-up lemma (Lemma 4.2), with the exact torsion kernel.
* Theorem B for non-minimal $W$ and for products with non-semisimple, non-Calabi–Yau factors.
* Propositions 7.1(3) and 7.3, and the Virasoro-weighted form of the monodromy reduction in Proposition 7.5 (under hypothesis (c)), with the resulting precise obstruction.
* The exact checks of Section 8.

We did not find Theorem B(1) for $b_2(W)>10$, Theorem B(2) for $X$ not generically semisimple, or Proposition 7.3, in the sources searched (Section 10).

---

## 2. Conventions

### 2.1 Operators

Fix a basis $\{\gamma_\alpha\}$ of $H=H^*(X,\mathbb C)$ with $\gamma_\alpha\in H^{p_\alpha,q_\alpha}$, and $\gamma_0=1$. Let $\eta$ be the Poincaré pairing and $\{\gamma^\alpha\}$ the dual basis, $\eta(\gamma_\alpha,\gamma^\rho)=\delta_\alpha^\rho$. Put $c=c_1(T_X)$, $b_\alpha=p_\alpha+\frac{1-n}2$ and $s=\frac{3-n}2$. Variables $t^\alpha_a$ ($a\ge0$) record $\tau_a(\gamma_\alpha)$, with the parity of $\gamma_\alpha$. Set $T=\sum t^\alpha_a\tau_a(\gamma_\alpha)$ and $T_0=\sum_\alpha t^\alpha_0\gamma_\alpha$.

For $\beta\in H_2(X,\mathbb Z)$ let $\langle\cdots\rangle_{g,\beta}$ be the descendant invariants, and put
$$F_g=\sum_{\beta,k}\frac{Q^\beta}{k!}\langle T,\dots,T\rangle_{g,\beta},\qquad Z_X=\exp\sum_g\hbar^{g-1}F_g,$$
with dilaton shift $q^0_1=t^0_1-1$ and $q^\alpha_a=t^\alpha_a$ otherwise. With $P_{m,j}(x)=[w^j]\prod_{h=0}^m(x+h+w)$, Getzler's operators [2, (1.2)] are
$$L_m=\sum P_{m,j}(a+b_\alpha)\,q^\alpha_a\,\partial_{\tau_{a+m-j}(c^j\gamma_\alpha)}+\frac\hbar2\!\!\sum_{u+w+j=m-1}\!\!(-1)^{w+1+|\gamma_\alpha|}P_{m,j}(b_\alpha-w-1)\,\partial_{\tau_u(c^j\gamma_\alpha)}\partial_{\tau_w(\gamma^\alpha)}+\frac1{2\hbar}\int_Xc^{m+1}T_0T_0+\delta_{m,0}\,\rho_X .$$
Here $L_{-1}$ is the string operator, terms with a negative level are omitted, and
$$\rho_X=\tfrac1{48}\int_X\big((3-n)c_n-2c_1c_{n-1}\big).$$
The coefficients of $L_m$ do not involve the Novikov variables $Q^\beta$.

**Lemma 2.1 (constant term; check 10).** We have $\rho_X=\frac{\chi(X)}{16}-\frac14\operatorname{str}(\mu^2)$, where $\mu=p-\frac n2$ on $H^{p,q}$ and $\operatorname{str}$ is the supertrace. So Getzler's normalization agrees with the Givental-type normalization used in [6, 7].

*Proof.* This is the Libgober–Wood identity $\sum_{p,q}(-1)^{p+q}(p-\frac n2)^2h^{p,q}=\frac n{12}\chi+\frac16\int c_1c_{n-1}$ [25]. $\square$

### 2.2 Novikov specializations

**Definition 2.2.** Let $\varphi:H_2(X,\mathbb Z)\to\Gamma$ be a homomorphism of abelian groups. Let $Z_X^\varphi$ be obtained from $Z_X$ by $Q^\beta\mapsto Q^{\varphi(\beta)}$, a ring homomorphism of Novikov rings. We write $\mathrm{Vir}_\varphi(X)$ for $L_kZ_X^\varphi=0$ for all $k\ge-1$, and $\mathrm{Vir}(X)=\mathrm{Vir}_{\rm id}(X)$.

Since $L_k$ does not involve $Q$, we have $L_k(Z^\varphi_X)=(L_kZ_X)^\varphi$. Hence $\mathrm{Vir}(X)\Rightarrow\mathrm{Vir}_\varphi(X)$, with equivalence if $\varphi$ is injective. For a product $X\times Y$, $\mathrm{pr}=(\mathrm{pr}_{X*},\mathrm{pr}_{Y*})$ denotes the map to $H_2(X,\mathbb Z)\oplus H_2(Y,\mathbb Z)$.

### 2.3 Degenerations

We use the terminology of [8, §4.1]; the degeneration formula underlying [8] is J. Li's [17, 18]. A *projective semistable degeneration* is a projective morphism $f:\mathcal X\to B$ from a smooth variety to a smooth pointed curve germ $(B,0)$. It is smooth over $B\setminus0$, and its central fibre is a reduced normal crossing divisor $X_1\cup_DX_2$ with $X_1,X_2$ smooth, meeting transversally along a smooth divisor $D$. Write $X=X_t$ ($t\ne0$) for a general fibre and $\iota_X:X\hookrightarrow\mathcal X$ for its inclusion.

Following [8, §4.1], define:

* $H_\oplus=H^*(X_1)\oplus H^*(X_2)$;
* $r(\alpha_1,\alpha_2)=i_1^*\alpha_1-i_2^*\alpha_2\in H^*(D)$;
* $J\gamma=(i_{1*}\gamma,-i_{2*}\gamma)$ for $\gamma\in H^{*-2}(D)$;
* $K=\ker r$, $\mathcal J=\operatorname{im}J$, and $\mathsf H=K/\mathcal J$ with quotient map $q$.

All cohomology here has $\mathbb C$ coefficients. The conditions of [8, Def. 4.2] are:

* **(C1)** $r$ is onto and $J$ is injective in every degree;
* **(C2)** the isomorphism $\Psi:\mathsf H\to H^*(X)$ of [8, Lemma 4.1] preserves Hodge types;
* **(C3)** $\iota_{X*}:H_2(X,\mathbb Z)\to H_2(\mathcal X,\mathbb Z)$ is injective.

Here $\mathsf H$ carries the Hodge structure induced from $H_\oplus$. Generically semisimple varieties are Hodge–Tate [16], so the hypothesis $H^{\rm odd}=0$ on semisimple pieces below is automatic; we state it anyway. *Rationally complete* means (C1) and (C2); *complete* means (C1), (C2) and (C3).

---

## 3. Imported results

We use the following results exactly as stated by their authors.

**(I1) [8, Lemma 4.1].** Assume (C1). Then:

1. monodromy on $H^*(X)$ is trivial;
2. there is a unique linear isomorphism $\Psi:\mathsf H\to H^*(X)$ with $\Psi\circ q\circ\mathrm{Res}=\iota_X^*$ on $H^*(\mathcal X)$, where $\mathrm{Res}=(\iota_1^*,\iota_2^*)$;
3. $\Psi$ preserves pairings and units;
4. $\iota_X^*$ is onto.

**(I2) [8, Thm. 1.4].** Let $D=\bigsqcup D_s\subset X$ be a smooth divisor. If $\mathrm{Vir}(D_s)$ holds for all $s$, then $\mathrm{Vir}(X)$ is equivalent to the relative constraints $L^{X/D}_k\mathbf Z^{X/D}=0$ for $k\ge-1$.

**(I3) [8, Thm. 4.7].** Assume rational completeness, $D$ connected and $\mathrm{Vir}(D)$. Then, restricted to $K$, for all $k\ge-1$:
$$(\Psi\circ q)^*\,\mathrm{Sp}_X(L_k^XZ^X)=\mathrm{Sp}_{12}\big(\langle L_k^{X_1/D}\mathbf Z^{X_1/D},\mathbf Z^{X_2/D}\rangle_\hbar+\langle\mathbf Z^{X_1/D},L_k^{X_2/D}\mathbf Z^{X_2/D}\rangle_\hbar\big).$$
Here $\mathrm{Sp}_X$ is the Novikov specialization along $\iota_{X*}:H_2(X,\mathbb Z)\to H_2(\mathcal X,\mathbb Z)$, and $\mathrm{Sp}_{12}$ the one along $\iota_{1*}+\iota_{2*}$.

**(I4) [8, Prop. 4.12].** If $X$ is Hodge–Tate, the degeneration is rationally complete.

**(I5) [8, §5; Prop. 5.1, Prop. 5.2, Thm. 5.3 = Thm. 1.8].** There is a projective semistable degeneration $\mathcal S\to B$ whose general fibres are Enriques surfaces and whose central fibre is $R\cup_C\mathbb P^2$. Here:

* $R$ is the blow-up of $\mathbb P^2$ at the ten nodes of an irreducible rational plane sextic;
* $C\cong\mathbb P^1$ is the strict transform of the sextic, with $C\sim-2K_R$ and $C^2=-4$, and it is a conic in $\mathbb P^2$;
* the degeneration is complete; in particular (C3) holds: $\iota_{S*}$ is injective on $H_2(S,\mathbb Z)\cong\mathbb Z^{10}\oplus\mathbb Z/2$.

Moreover, every Enriques surface satisfies $\mathrm{Vir}$ in every integral class.

**(I6) [7, Thm. 1.2].** If the quantum cohomology of $Y$ is semisimple at some point, then $\mathrm{Vir}(X\times Y)\iff\mathrm{Vir}(X)$. The note works with even cohomology and does not treat odd classes; we only apply it when $H^{\rm odd}(X)=H^{\rm odd}(Y)=0$. When $H_1(Y,\mathbb Z)=0$, the Künneth theorem gives $H_2(X\times Y,\mathbb Z)=H_2(X,\mathbb Z)\oplus H_2(Y,\mathbb Z)$, so no Novikov bookkeeping issue arises.

**(I7) [6, Cor. 1.5].** For a toric bundle $E\to B$ in the sense of [6, §1.6] over a compact Kähler $B$, $\mathrm{Vir}(E)\iff\mathrm{Vir}(B)$. The grading convention of [6] uses half the total degree, which agrees with ours on Hodge–Tate $B$; compare [10, section "Induction for complete intersections"].

**(I8) [3, 4].** Generically semisimple quantum cohomology implies $\mathrm{Vir}$; this is used in this form in [8, proof of Thm. 5.3] and in [7].

**(I9) [15, Thm. 3.1.1].** If $X$ has generically semisimple big quantum cohomology, so does its blow-up at a point.

**(I10) Standard facts.**

* Gromov–Witten invariants are invariant under deformation in smooth projective families [19].
* A proper family over a small disc retracts onto its central fibre [21].
* For a smooth centre $Z$ of codimension $c$ in a complex manifold $M$, $H_*(\mathrm{Bl}_ZM)\cong H_*(M)\oplus\bigoplus_{j=1}^{c-1}H_{*-2j}(Z)$; see [23, Thm. 7.31].
* A smooth morphism has sections étale-locally [34, 17.16.3].
* Cohomology of blow-ups: see also [22, Ch. 4, §6].
* All Enriques surfaces are deformation equivalent [20, Ch. VIII].

---

## 4. Lemmas on degenerations

**Lemma 4.1 (products).** Let $f:\mathcal Y\to B$ be a projective semistable degeneration with central fibre $Y_1\cup_DY_2$, and let $X$ be smooth projective and connected. Then $\mathrm{id}\times f:X\times\mathcal Y\to B$ is a projective semistable degeneration with central fibre $(X\times Y_1)\cup_{X\times D}(X\times Y_2)$. If $f$ satisfies (C1), so does $\mathrm{id}\times f$. If $f$ satisfies (C1) and (C2), so does $\mathrm{id}\times f$, and $\Psi_{X\times Y}=\mathrm{id}\otimes\Psi_Y$.

*Proof.* Smoothness of the total space, transversality and projectivity are clear. By the Künneth theorem with field coefficients, $H^j(X\times Y_l)=\bigoplus_{a+b=j}H^a(X)\otimes H^b(Y_l)$, compatibly with Hodge decompositions; likewise for $D$. Restrictions satisfy $(\mathrm{id}\times i_l)^*=\mathrm{id}\otimes i_l^*$. The Gysin maps satisfy $(\mathrm{id}\times i_l)_*(x\times z)=x\times i_{l*}z$, with no sign because the shift is even. Hence $r'=\mathrm{id}\otimes r$ and $J'=\mathrm{id}\otimes J$ degree by degree. Tensoring with the finite-dimensional space $H^a(X)$ preserves surjectivity and injectivity, which gives (C1). Exactness of $\otimes$ over $\mathbb C$ gives $K'=H^*(X)\otimes K$, $\mathcal J'=H^*(X)\otimes\mathcal J$ and $\mathsf H'=H^*(X)\otimes\mathsf H$.

The total space $\mathcal Y$ has the homotopy type of the finite complex $Y_0$ [21]. So $H^*(X\times\mathcal Y)=H^*(X)\otimes H^*(\mathcal Y)$, with $\mathrm{Res}'=\mathrm{id}\otimes\mathrm{Res}$ and $\iota'^*=\mathrm{id}\otimes\iota^*$. The map $\mathrm{id}\otimes\Psi_Y$ satisfies the defining identity of (I1)(2), so by uniqueness it equals $\Psi_{X\times Y}$. It preserves Hodge types because $\Psi_Y$ does. $\square$

**Lemma 4.2 (blowing up sections).** Let $f:\mathcal Y\to B$ be as in Lemma 4.1 with $\dim Y\ge2$, and let $p_1,\dots,p_m\in Y_1\setminus D$ be distinct.

1. After an étale base change $(B',0')\to(B,0)$ there are disjoint sections $\sigma_i$ with $\sigma_i(0')=p_i$. The blow-up $\mathcal Y^\sigma$ of $\mathcal Y_{B'}$ along $\bigcup\sigma_i(B')$ is a projective semistable degeneration with central fibre $\mathrm{Bl}_{p}Y_1\cup_DY_2$ and general fibres $Y_t^\sigma=\mathrm{Bl}_{\sigma(t)}Y_t$.
2. If $Y_t$ is Hodge–Tate, so is $Y^\sigma_t$.
3. $H_1(\mathcal Y^\sigma,\mathbb Z)\cong H_1(\mathcal Y,\mathbb Z)$ and $H_1(Y^\sigma_t,\mathbb Z)\cong H_1(Y_t,\mathbb Z)$.
4. $\ker\big(H_2(Y^\sigma_t,\mathbb Z)\to H_2(\mathcal Y^\sigma,\mathbb Z)\big)$ maps isomorphically onto $\ker\big(H_2(Y_t,\mathbb Z)\to H_2(\mathcal Y,\mathbb Z)\big)$ under the blow-down. In particular (C3) passes from $\mathcal Y$ to $\mathcal Y^\sigma$.

*Proof.* (1) The central fibre is reduced and smooth at $p_i$, so $f$ is smooth there and has sections étale-locally [34, 17.16.3]. Étale base change preserves smoothness of the total space and the central fibre. Shrink $B'$ to make the sections disjoint and keep them away from $D$. Since $\dim\mathcal Y\ge3$, each $\sigma_i(B')$ is a smooth curve of codimension $\ge2$ meeting $Y_0$ transversally at $p_i$, so the blow-up is smooth and projective over $B'$. The pull-back of the Cartier divisor $Y_0$ equals its strict transform, because $\sigma_i(B')\not\subset Y_0$. That strict transform is $\mathrm{Bl}_pY_1\cup Y_2$, still meeting along $D$ transversally, because $p_i\notin D$. Fibres over $t\ne0$ are blown up at the transverse points $\sigma_i(t)$. Over a small disc around $0'$ the base-changed family is analytically isomorphic to the original one, so the topological statements (3) and (4) may be read on $\mathcal Y$ itself.

(2) $H^*(\mathrm{Bl}_pY)=H^*(Y)\oplus\bigoplus_{k=1}^{\dim Y-1}\mathbb Q(-k)$ [23, Thm. 7.31].

(3) Blowing up a submanifold of complex codimension $\ge2$ does not change $\pi_1$.

(4) Let $\pi:Y^\sigma_t\to Y_t$ and $P:\mathcal Y^\sigma\to\mathcal Y$ be the blow-downs, so $P\circ\iota^\sigma=\iota\circ\pi$. By (I10), $H_2(Y^\sigma_t)=\pi^!H_2(Y_t)\oplus\bigoplus_i\mathbb Z\ell_i$ and $H_2(\mathcal Y^\sigma)=P^!H_2(\mathcal Y)\oplus\bigoplus_i\mathbb Zf_i$. Here $\ell_i$ is a line in the exceptional $\mathbb P^{\dim Y-1}$ of $Y^\sigma_t$, and $f_i$ a line in a fibre of the exceptional $\mathbb P^{\dim Y-1}$-bundle over $\sigma_i(B')$. We have $\iota^\sigma_*\ell_i=f_i$. If $\iota^\sigma_*x=0$, then $\iota_*\pi_*x=P_*\iota^\sigma_*x=0$. Writing $x=\pi^!y+\sum a_i\ell_i$ gives $\pi_*x=y$, so $y\in\ker\iota_*$. Then $\iota^\sigma_*x=P^!\iota_*y+\sum a_if_i=\sum a_if_i$, so all $a_i=0$. Conversely $\pi^!\ker\iota_*\subset\ker\iota^\sigma_*$. $\square$

**Lemma 4.3 (Künneth kernel).** In the situation of Lemma 4.1, assume $H_1(\mathcal Y,\mathbb Z)=0$. Then the cross product identifies $H_2(X\times Y_t,\mathbb Z)$ with $\bigoplus_{i+j=2}H_i(X)\otimes H_j(Y_t)$, and
$$\ker\big(H_2(X\times Y_t)\to H_2(X\times\mathcal Y)\big)=H_1(X)\otimes H_1(Y_t)\ \oplus\ H_0(X)\otimes\ker\iota_{Y_t*}.$$
If moreover $\iota_{Y_t*}$ is injective, this kernel equals $\ker\mathrm{pr}$.

*Proof.* In the Künneth sequence $0\to\bigoplus_{i+j=2}H_i\otimes H_j\to H_2(\cdot\times\cdot)\to\bigoplus_{i+j=1}\mathrm{Tor}(H_i,H_j)\to0$ the Tor terms vanish, because $H_0=\mathbb Z$ is free. The sequence is natural, and the map induced by $\mathrm{id}\times\iota$ is diagonal in $(i,j)$. On the summands it is:

* $(2,0)$: an isomorphism;
* $(1,1)$: zero, since $H_1(\mathcal Y)=0$;
* $(0,2)$: the map $\iota_{Y_t*}$.

The kernel of $\mathrm{pr}$ is the $(1,1)$ summand. $\square$

**Lemma 4.4 (deformation invariance).** Let $\mathcal W\to T$ be a smooth projective morphism over a connected base, and let $\gamma$ be a path from $a$ to $b$. Assume parallel transport $P_\gamma:H^*(W_a)\to H^*(W_b)$ preserves Hodge types. This holds if all fibres are Hodge–Tate, or if $W_t=X\times V_t$ with $X$ fixed and $V_t$ Hodge–Tate. Let $\varphi_t$ be Novikov specializations with $\varphi_b\circ P_{\gamma*}=\varphi_a$ up to an isomorphism of targets. Then $\mathrm{Vir}_{\varphi_a}(W_a)\iff\mathrm{Vir}_{\varphi_b}(W_b)$.

*Proof.* $P_\gamma$ preserves cup products, Poincaré pairings, parity, degrees, $c_1$ of the relative tangent bundle and, by hypothesis, the Hodge grading $\mu$. So it carries Getzler's operator $L_k^{W_a}$, written in a Hodge-homogeneous basis, to $L_k^{W_b}$ in the transported basis. Deformation invariance [19] gives $\langle\prod\tau_{a_i}(P_\gamma x_i)\rangle^{W_b}_{g,P_{\gamma*}\beta}=\langle\prod\tau_{a_i}(x_i)\rangle^{W_a}_{g,\beta}$. $\square$

---

## 5. Proof of Theorem A

Keep the hypotheses and notation of Theorem A, and put $\mathcal Z=X\times\mathcal Y^\sigma\to B'$.

*Step 1 (the family).* By Lemmas 4.2(1) and 4.1, $\mathcal Z$ is a projective semistable degeneration with central fibre $Z_1\cup_{Z_D}Z_2$, where
$$Z_1=X\times\mathrm{Bl}_pY_1,\qquad Z_2=X\times Y_2,\qquad Z_D=X\times D.$$
These are connected, and the general fibre is $X\times Y^\sigma_t$.

*Step 2 (rational completeness).* $Y^\sigma_t$ is Hodge–Tate by Lemma 4.2(2), so $\mathcal Y^\sigma$ is rationally complete by (I4). Then $\mathcal Z$ is rationally complete by Lemma 4.1.

*Step 3 (Virasoro for the pieces).* By (I9), applied $m$ times, $\mathrm{Bl}_pY_1$ has generically semisimple quantum cohomology. It also has $H^{\rm odd}=0$ and $H_1=0$. By (I6) with the semisimple factor $\mathrm{Bl}_pY_1$, $Y_2$ or $D$, and since $\mathrm{Vir}(X)$ holds, we get $\mathrm{Vir}(Z_1)$, $\mathrm{Vir}(Z_2)$ and $\mathrm{Vir}(Z_D)$. These hold in all integral classes, since $H_1$ of the semisimple factor vanishes.

*Step 4 (gluing).* The divisor $Z_D=X\times D$ is connected. By (I2) with $\mathrm{Vir}(Z_D)$, the relative constraints $L^{Z_l/Z_D}_k\mathbf Z^{Z_l/Z_D}=0$ hold for $l=1,2$, so the right-hand side of (I3) vanishes. Hence $(\Psi\circ q)^*\mathrm{Sp}(L_kZ^{X\times Y^\sigma_t})=0$ on $K$. Now $\Psi\circ q:K\to H^*(X\times Y^\sigma_t)$ is onto, so $\mathrm{Sp}(L_kZ)=0$ as a function on the whole phase space. Since $L_k$ commutes with Novikov specialization (Section 2.2), this is $\mathrm{Vir}_\iota(X\times Y^\sigma_t)$. This proves part 1.

*Step 5 (kernel).* $H_1(\mathcal Y^\sigma)=H_1(\mathcal Y)=0$ by Lemma 4.2(3), and $H_1(Y^\sigma_t)=H_1(Y_t)$. Lemma 4.3 applied to $\mathcal Y^\sigma$, together with Lemma 4.2(4), gives part 2. $\square$

**Remark 5.1.** The hypotheses on $Y_1,Y_2,D$ enter only through (I6), applied to $X\times(\cdot)$. Any class of pieces for which "$\mathrm{Vir}(X)\Rightarrow\mathrm{Vir}(X\times\text{piece})$" is known for all $X\in\mathcal V_0$, and which is stable under point blow-ups of $Y_1$, would do.

---

## 6. Surfaces birational to Enriques surfaces

**Proof of Theorem B.**

*(a) Special fibres.* Take the degeneration $\mathcal S\to B$ of (I5). The pieces $R$, $\mathbb P^2$ and $C\cong\mathbb P^1$ are simply connected, have no odd cohomology and are generically semisimple. For $R$ this is (I9) applied ten times to $\mathbb P^2$, starting from the semisimple $\mathbb P^2$. The fibre $S_t$ is Hodge–Tate. The central fibre is simply connected by van Kampen, since $R$ and $\mathbb P^2$ are simply connected and $C$ is connected. So $H_1(\mathcal S,\mathbb Z)=0$ [21]. Finally $\iota_{S*}$ is injective by (I5).

Theorem A with $p_1,\dots,p_m\in R\setminus C$ gives $\mathrm{Vir}_\iota(X\times S^\sigma_t)$, with $\ker\iota=H_1(X)\otimes H_1(S_t)=H_1(X,\mathbb Z)\otimes\mathbb Z/2=\ker\mathrm{pr}$ by Lemma 4.3. For $X$ a point the kernel is $0$, which is (1) for the surfaces $S^\sigma_t$.

*(b) All surfaces birational to Enriques surfaces.* A surface of Kodaira dimension $0$ has a unique minimal model. So $W$ is obtained from an Enriques surface by $m$ successive blow-ups of points, possibly infinitely near. Call two surfaces *linked* if they are joined by a chain of smooth projective families over connected bases with Hodge–Tate fibres. We use two constructions:

* *(Relative blow-up.)* If $\mathcal W\to T$ is a smooth projective family over a connected base, then $\mathrm{Bl}_\Delta(\mathcal W\times_T\mathcal W)\to\mathcal W$ is a smooth projective family over the connected base $\mathcal W$. Here $\mathcal W\times_T\mathcal W\to\mathcal W$ is the second projection and $\Delta$ is the relative diagonal, a section of it. Its fibre over $q\in W_t$ is $\mathrm{Bl}_qW_t$.
* *(Configurations.)* Let $\mathcal S\to T$ be a family of Enriques surfaces over a connected base. The relative configuration space of $m$ distinct ordered points is connected, because the diagonals have complex codimension $2$ in a connected manifold. Blowing up its $m$ tautological sections gives a family over it.

By (I10) any two Enriques surfaces are linked; we may choose the chains to pass through a general fibre $S_t$ of $\mathcal S$. The configuration construction then links every blow-up of an Enriques surface at $m$ distinct points to some $S^\sigma_t$ of part (a).

By induction on $m$, $W$ is linked to a blow-up at $m$ distinct points. Write $W=\mathrm{Bl}_qW'$, and let $W'$ be linked to $S'_{m-1}$, a blow-up at $m-1$ distinct points. Apply the relative blow-up to each family of the chain. This links $\mathrm{Bl}_qW'$ to $\mathrm{Bl}_{q''}S'_{m-1}$ for any $q''\in S'_{m-1}$. Taking $q''$ off the exceptional curves gives a blow-up at $m$ distinct points.

All fibres in these families are Hodge–Tate. Lemma 4.4 then transports $\mathrm{Vir}$ to $W$, and $\mathrm{Vir}_{\rm pr}$ to $X\times W$, with transport $\mathrm{id}\otimes P_\gamma$. The kernel $H_1(X)\otimes\mathbb Z/2$ is preserved. This proves (1) and (2). Since $H_1(X,\mathbb Z)$ is finite, the kernel vanishes iff $|H_1(X,\mathbb Z)|$ is odd.

*(c) Toric bundles.* If $|H_1(X)|$ is odd, (2) gives $\mathrm{Vir}(X\times W)$ in full, and $X\times W$ is Hodge–Tate when $X$ is. So (I7) applies. $\square$

**Corollary 6.1 (examples).** The following satisfy $\mathrm{Vir}$ (in full, unless stated otherwise):

1. every blow-up $W$ of an Enriques surface at $m\ge1$ points;
2. $X\times W$ for $X$ generically semisimple with $|H_1(X,\mathbb Z)|$ odd, for example Fano varieties;
3. $Y\times W$ for $Y$ a Calabi–Yau variety of dimension $\ge3$ with $H^{\rm odd}(Y)=0$ and $|H_1(Y,\mathbb Z)|$ odd, i.e. $H_1(Y,\mathbb Z)\otimes\mathbb Z/2=0$ (for example a simply connected one, such as a smooth sextic fourfold), using $\mathrm{Vir}(Y)$ from [2, Thm. 7.1]. Without the parity condition, Theorem B(2) gives only the projection-specialized system; e.g. $Y=S_1\times S_2$ with $S_i$ Enriques is excluded (Remark 6.3);
4. $W'\times W$ for $W'$ also birational to an Enriques surface, for classes recorded by their projections (kernel $\mathbb Z/2$);
5. $\mathbb P(\mathcal O\oplus L)\to W$ and all toric bundles over $W$.

**Proposition 6.2 (non-semisimplicity; used only to locate novelty).** Let $S$ be an Enriques surface and $Y$ any smooth projective variety with $H^{\rm odd}(Y)=0$. Then the big quantum cohomology of $S\times Y$ is semisimple at no point.

*Proof.* Let $\pi:K\to S$ be the K3 double cover. Genus-zero stable maps have simply connected domains, so they lift. Hence $\bigsqcup_{\pi_*\tilde\beta=\beta}\overline M_{0,n}(K,\tilde\beta)\to\overline M_{0,n}(S,\beta)$ is étale of degree $2$, and the obstruction theories correspond because $T_K=\pi^*T_S$. For $\tilde\beta\neq0$ the class $(\mathrm{st}\times\mathrm{ev})_*[\overline M_{0,n}(K,\tilde\beta)]^{\rm vir}$ vanishes. Indeed it is invariant under deformation [19], and it is zero on a deformation of $K$ where $\tilde\beta$ is not of type $(1,1)$. So $(\mathrm{st}\times\mathrm{ev})_*[\overline M_{0,n}(S,\beta)]^{\rm vir}=0$ for $\beta\ne0$.

By Behrend's product formula [31], the genus-zero potential of $S\times Y$ is $\int_S$ of the genus-zero potential of $Y$ extended $H^*(S)$-linearly. So the big quantum product at any point is $H^*(S)$-bilinear. For $D\in H^2(S)$ nonzero, $(D\otimes1)^{\circ3}=D^3\otimes1=0$. This nonzero nilpotent rules out semisimplicity. $\square$

Consequently $S'\times W$ is semisimple at no point, for every Enriques surface $S'$ and every $W$ as in Theorem B. When $W$ is not minimal, $c_1(S'\times W)\neq0$ in $H^2(\cdot,\mathbb Q)$. So neither [2, Thm. 7.1] nor [3, 4] covers $S'\times W$. We do not know whether $QH(W)$ is generically semisimple for $m\ge1$. If it were, (1) would also follow from [3, 4], but no such statement exists in the sources we searched. Iritani's decomposition [35] suggests that it is not.

**Remark 6.3 (what is not reached).** Integral $\mathrm{Vir}$ for products with three or more Enriques-type factors would need (I3) with an input known only after Novikov specialization. We do not claim it.

---

## 7. Limits: why the method does not reach complete intersections

### 7.1 Hodge rigidity of rationally complete degenerations

**Proposition 7.1.** Let $f:\mathcal X\to B$ satisfy (C1), with general fibres $X_t$ and $\Psi_t$ as in (I1).

1. For a path $\gamma$ in $B\setminus0$ from $t$ to $t'$, $\Psi_{t'}=T_\gamma\circ\Psi_t$, where $T_\gamma$ is parallel transport. It does not depend on $\gamma$.
2. If (C2) holds at $X_t$, then $h^{p,q}(X_t)=h^{p,q}(K)-h^{p,q}(\mathcal J)\le h^{p,q}(X_1)+h^{p,q}(X_2)$ for all $p,q$.
3. If (C2) holds at $X_t$ and at $X_{t'}$, then $T_\gamma$ maps the Hodge filtration of $X_t$ onto that of $X_{t'}$. In particular, if the period map of $\{X_t\}$ is not constant near $0$, then (C2) holds only on a discrete set of $t$.

*Proof.* (1) Restriction from the total space is flat: $T_\gamma\circ\iota_t^*=\iota_{t'}^*$. So $T_\gamma\Psi_t$ satisfies the defining identity of $\Psi_{t'}$. Monodromy is trivial by (I1)(1).

(2) (C2) says that $\Psi_t$ is an isomorphism of Hodge structures from $\mathsf H=K/\mathcal J$, and $K\subset H_\oplus$.

(3) $F_t=\Psi_t(F_{\mathsf H})$ and $F_{t'}=\Psi_{t'}(F_{\mathsf H})=T_\gamma F_t$. The period map is holomorphic on the punctured disc, so its level sets are discrete unless it is constant. $\square$

So a rationally complete degeneration of a non-Hodge–Tate target needs a piece carrying at least as many off-diagonal Hodge classes in each bidegree. Along a family with varying periods, it identifies the target only at isolated fibres.

### 7.2 The factorization degeneration of hypersurfaces

Let $F,G,H$ be general forms of degrees $d$, $d-1$ and $1$ on $\mathbb P^{n+1}$, with $n\ge2$. The pencil $\{tF+HG=0\}$ has total space singular exactly along $\Sigma=\{t=H=G=F=0\}$. Locally along $\Sigma$, the equation is $xy+zw=0$ times a smooth factor, with $(x,y,z,w)=(t,F,H,G)$ part of a coordinate system. Blowing up the Weil divisor $\{t=H=0\}$ gives a small resolution. In the local model, the strict transform of $\{x=z=0\}$ is its blow-up along $\{x=y=z=w=0\}$, while $\{x=w=0\}$ is unchanged.

We obtain a projective semistable degeneration $X\rightsquigarrow U\cup_D\mathrm{Bl}_SM$ with:

* $U=\{G=0\}$, a hypersurface of degree $d-1$ and dimension $n$;
* $M=\{H=0\}\cong\mathbb P^n$;
* $D=U\cap M$, of degree $d-1$ in $\mathbb P^n$;
* $S=D\cap\{F=0\}\subset D$, a smooth ample divisor.

This is the degeneration used for the quintic threefold in [30] and for complete intersections in [13], as described in [10, section "Induction for complete intersections"].

**Proposition 7.3.** The cokernel of $r_{n-1}:H^{n-1}(U)\oplus H^{n-1}(\mathrm{Bl}_SM)\to H^{n-1}(D)$ is isomorphic to $H^{n-1}_{\rm prim}(D)$. Hence (C1) fails whenever $H^{n-1}_{\rm prim}(D)\ne0$; this happens iff $d\ge4$, or $d=3$ and $n$ is odd. In these cases the monodromy on $H^*(X,\mathbb Q)$ is nontrivial [8, §4.1].

*Proof.* Let $h$ be the hyperplane class, $k:S\hookrightarrow D$, and $E=\mathbb P(N_{S/M})$ the exceptional divisor. The image $\mathrm{im}\,r_{n-1}$ is spanned by three pieces:

* *From $U$:* by Lefschetz, $H^{n-1}(U)=\mathbb Ch^{(n-1)/2}$ (zero if $n$ is even), since $n-1<\dim U$.
* *From $\mathrm{Bl}_SM$:* $H^{n-1}(\mathrm{Bl}_SM)=H^{n-1}(M)\oplus j_{E*}p^*H^{n-3}(S)$ [23, Thm. 7.31]. The strict transform $\tilde D\cong D$ meets $E$ transversally in a section $\tilde S\cong S$. So $j_{E*}p^*a$ restricts to $k_*a$ on $D$, and the image of $H^{n-1}(\mathrm{Bl}_SM)$ is $\mathbb Ch^{(n-1)/2}|_D+k_*H^{n-3}(S)$.
* *Orthogonality.* Let $x\in H^{n-1}_{\rm prim}(D)$; it is of middle degree, so $hx=0$. Then $k_*k^*x=x\cup[S]=d\,hx=0$. The Gysin map $k_*:H^{n-1}(S)\to H^{n+1}(D)$ is dual to $k^*:H^{n-3}(D)\to H^{n-3}(S)$, an isomorphism by Lefschetz since $n-3<\dim S$; for $n=2$ the source is $0$. So $k^*x=0$, and $\int_Dk_*a\cdot x=\int_Sa\cdot k^*x=0$. Also $\int_Dh^{(n-1)/2}x=0$.

Hence $\mathrm{im}\,r_{n-1}$ lies in the orthogonal complement of $H^{n-1}_{\rm prim}(D)$, which is the Lefschetz part $\mathbb Ch^{(n-1)/2}|_D$ by Hodge–Riemann. It contains this part when $n-1$ is even. So $\operatorname{coker}r_{n-1}\cong H^{n-1}_{\rm prim}(D)$.

For a smooth hypersurface of degree $e=d-1$ and dimension $m=n-1\ge1$, $\dim H^m_{\rm prim}=((e-1)^{m+2}+(-1)^m(e-1))/e$. This is $0$ iff $e=1$, or $e=2$ and $m$ is odd. $\square$

| $(n,d)$ | (2,4) | (3,3) | (3,4) | (3,5) quintic | (4,4) | (4,5) | (5,3) | (5,4) |
|---|---|---|---|---|---|---|---|---|
| $\dim H^{n-1}_{\rm prim}(D)$ | 2 | 1 | 6 | 21 | 10 | 60 | 1 | 22 |

Check 3 confirms Proposition 7.3 for $2\le n,d\le8$. Feeding the cokernel and its dual kernel into the weight spectral sequence [26] predicts every Hodge number of $X$, and the prediction agrees with Hirzebruch's formula in all 49 cases. For the quintic: $h^{2,1}=81+h^{2,0}_{\rm prim}(K3)+h^{1,1}_{\rm prim}(K3)=81+1+19=101$.

**Corollary 7.4.** Along factorization degenerations, [8, Thm. 1.6] can be applied to no smooth hypersurface that is not Hodge–Tate, except at fibres where (C2) holds. For $d\ge4$, and for $d=3$ with $n$ odd, it is (C1) that fails, at every fibre. For $d=3$ with $n\ge4$ even, (C1) holds and (C2) holds at most on the set of fibres with the pinned period; this set is discrete whenever the period map of the pencil is not constant. We do not prove that the period map is nonconstant for every pencil; for a given pencil it can be checked by Griffiths' infinitesimal criterion (the class of $HG$ in the Jacobian ring of $F_t$ acting nontrivially on $H^{n/2+1,n/2-1}_{\rm prim}$) [32].

*Proof.* By Proposition 7.3, $\operatorname{coker}r_{n-1}=0$ only for $d=2$ (quadrics) and for $d=3$ with $n$ even.

* For $n=2$, $d=3$ we get the cubic surface. Quadrics and the cubic surface are Hodge–Tate and already semisimple.
* For $d=3$ and even $n\ge4$, Griffiths' Jacobian-ring description gives $h^{n/2+1,n/2-1}_{\rm prim}=\binom{n+2}{n/2-2}>0$ [32], so $X$ is not Hodge–Tate (also check 5). By Proposition 7.1(3), (C2) can hold only where the period equals the pinned one, which is a discrete set of fibres unless the period map of the pencil is constant. $\square$

### 7.3 Ambient insertions and the diagonal

The degeneration formula sees insertions that extend over the total space. The Virasoro operators, however, contract the whole cohomology with Hodge weights. The next proposition shows how far monodromy alone reduces this.

**Proposition 7.5.** Let $X$ be smooth projective with a decomposition $H^*(X,\mathbb C)=A\oplus P$, orthogonal for $\eta$. Let $\Gamma$ be a group of isometries of $H^*(X)$, coming from monodromy of a smooth projective family containing $X$. Assume:

* (a) $A$ is a graded subring containing $c_1$, fixed pointwise by $\Gamma$;
* (b) $P$ is concentrated in one degree $n$, $c_1\cdot P=0$, and $P$ is an irreducible $\Gamma$-module with $P^\Gamma=0$.

* (c) $\Gamma$ acts trivially on $H_2(X,\mathbb Z)$ (for instance $H_2(X,\mathbb Z)\cong\mathbb Z$), or at least fixes every effective class $\beta'$ with $\beta-\beta'$ effective.

Let $M$ be a list of insertions $\tau_{a_i}(x_i)$ with $x_i\in A$, and $\beta$ a curve class. For a Hodge-homogeneous basis $\{\gamma_\alpha\}_{\alpha\in P}$ of $P$, set
$$\Delta^P_{u,w}\langle M\rangle_{g,\beta}=\sum_{\alpha\in P}\langle M,\tau_u(\gamma_\alpha),\tau_w(\gamma^\alpha)\rangle_{g,\beta}.$$
This equals the same sum over a basis of all of $H$ minus the sum over $A$, so it is an invariant with a diagonal insertion. Then
$$R_{m,g,\beta}\langle M\rangle=R^{A}_{m,g,\beta}\langle M\rangle+\tfrac12\sum_{u+w=m-1}\bar\kappa_{m,w}\,\Delta^P_{u,w}\langle M\rangle_{g-1,\beta},\qquad \bar\kappa_{m,w}=\frac{(-1)^{w+1+n}}{\dim P}\sum_{\alpha\in P}P_{m,0}(b_\alpha-w-1).$$
Here $R_{m,g,\beta}\langle M\rangle$ is the coefficient of $\hbar^{g-1}Q^\beta$ and of $M$ in $Z_X^{-1}L_mZ_X$, and $R^A$ is the same expression with every sum over the basis restricted to $A$. So the constraints with ambient insertions form a closed system in invariants with insertions from $A$ and diagonal insertions. The Hodge weights of $P$ enter only through their average $\bar\kappa$.

*Proof.* The linear part of $L_m$ maps $\tau_a(A)$ to $\tau(A)$, since $c_1A\subset A$. In the quadratic part, the dual of a class in $A$ (respectively $P$) lies in $A$ (respectively $P$). Terms $c^j\gamma_\alpha$ with $j\ge1$ and $\alpha\in P$ vanish by (b).

* *Product terms.* A term $\langle M_1,\tau_u(\gamma_\alpha)\rangle\langle M_2,\tau_w(\gamma^\alpha)\rangle$ with $\alpha\in P$ involves the linear form $x\mapsto\langle M_1,\tau_u(x)\rangle$ on $P$. Here $\beta_1+\beta_2=\beta$ with $\beta_1,\beta_2$ effective (or zero). Deformation invariance [19] transports both the insertions and the curve class: $\langle M_1,\tau_u(\gamma x)\rangle_{g_1,\gamma\beta_1}=\langle M_1,\tau_u(x)\rangle_{g_1,\beta_1}$ for $\gamma\in\Gamma$. By (c), $\gamma\beta_1=\beta_1$, and $M_1$ is fixed by (a). So the linear form is $\Gamma$-invariant, and it vanishes since $P^\Gamma=0$.
* *Genus-reducing term.* Define $G^\sharp\in\mathrm{End}(P)$ by $\eta(G^\sharp x,y)=\langle M,\tau_u(x),\tau_w(y)\rangle_{g-1,\beta}$. It commutes with $\Gamma$, so $G^\sharp=c\,\mathrm{id}$ by Schur's lemma. Then $\sum_{\alpha\in P}\phi(\alpha)\eta(G^\sharp\gamma_\alpha,\gamma^\alpha)=\frac{\sum_\alpha\phi(\alpha)}{\dim P}\sum_\alpha\eta(G^\sharp\gamma_\alpha,\gamma^\alpha)$ for any weights $\phi$. The sign $(-1)^{|\gamma_\alpha|}=(-1)^n$ is constant on $P$. $\square$

**Remark 7.6 (hypothesis (c) is necessary).** Invariance of the total class $\beta$ alone does not suffice, because the classes $\beta_1,\beta_2$ of a splitting are permuted by $\Gamma$. Let $X$ be a smooth cubic surface, $H=-K_X$, $A={\rm span}\{1,H,H^2\}$, $P=H^\perp\subset H^2(X,\mathbb C)$ and $\Gamma=W(E_6)$, which acts irreducibly on $P$ with $P^\Gamma=0$ and $c_1P=0$; (a) and (b) hold and $\beta=H$ is fixed, but (c) fails. Take $m=1$, $g=0$, $M=(\tau_0(\mathrm{pt}))$. For each of the 27 lines $L$, $F=H-L$ is a conic class, with $\langle\,\rangle_{0,L}=1$ and $\langle\mathrm{pt}\rangle_{0,F}=1$. By the divisor equation the primitive contraction of the two factors is $L_P\cdot F_P=-(L-\frac H3)^2=\frac43$ (using $H^2=3$, $HL=1$, $L^2=-1$). With the coefficient $\frac12(-1)^{1+2}P_{1,0}(-\frac12)=\frac18$ of the ordered contraction in $L_1$ and both orders, the separating primitive contribution is $\frac18\cdot2\cdot27\cdot\frac43=9\ne0$, while the genus-reducing term is absent in genus $0$. So $R_{1,0,H}\langle\mathrm{pt}\rangle-R^A_{1,0,H}\langle\mathrm{pt}\rangle=9$, and the conclusion of Proposition 7.5 fails without (c). Check 16 recomputes this arithmetic.

For a smooth hypersurface of dimension $n\ge3$ and degree $\ge3$ we take $A=\mathbb C[h]/(h^{n+1})$ and $P=H^n_{\rm prim}$. Then $H_2=\mathbb Z$, so (c) holds. Irreducibility of $P$ under monodromy, with $P^\Gamma=0$, comes from Deligne's theory of Lefschetz pencils [33]. Schur's lemma needs irreducibility over $\mathbb C$, so we state it as hypothesis (b) rather than import it.

### 7.4 The precise obstruction

To prove $\mathrm{Vir}$ for a non-Hodge–Tate complete intersection along these lines, one needs a statement of the following form, which [8] does not contain. For a projective semistable degeneration that violates (C1), the relative constraints of the pieces should imply the absolute constraints of the general fibre for ambient insertions together with diagonal insertions. In view of Proposition 7.5, this is the relevant system.

Argüz–Bousseau–Pandharipande–Zvonkine [13] show that nodal (diagonal) invariants of complete intersections are computed by degeneration. The missing piece is a Virasoro-compatible version of their nodal relative theory. Primitive insertions beyond the diagonal would then need a further argument, for instance a positivity argument as in [10, section "Detection"].

The unverified preprint [10] proposes exactly such a transport. It uses the weight spectral sequence, relative "caps" and a positivity detector, and does not go through [8]. We have not verified [10]. Our Theorem C shows that some such extension is unavoidable.

---

## 8. Computations

`verify.py` runs 16 numbered checks in exact rational arithmetic, in about 10 s. Results are stored in `data/results.json`, and check 15 compares the recomputation with the stored file. Check 16 recomputes the arithmetic of Remark 7.6.

| # | content | range | reference |
|---|---|---|---|
| 1 | Hodge numbers of complete intersections from Hirzebruch's $\chi_y$ generating function [24]: K3, quintic, cubic 3- and 4-folds, $X_{2,2}$, a $(3,4)$ space curve, the sextic fourfold | 7 values | [24, 32] |
| 2 | $\chi(X)=\chi(U)+\chi(\mathrm{Bl}_SM)-2\chi(D)$ for the factorization degeneration | $2\le n,d\le8$ | §7.2 |
| 3 | Proposition 7.3 plus the weight spectral sequence reproduce every Hodge number of $X$; the $b_n$ defect equals $2\dim H^{n-1}_{\rm prim}(D)$ | 49 cases | Prop. 7.3 |
| 4 | $\operatorname{coker}r_{n-1}=0$ iff $d=2$ or ($d=3$, $n$ even) | 49 cases | Prop. 7.3 |
| 5 | the only Hodge–Tate smooth hypersurfaces in range are quadrics and the cubic surface | 49 cases | Cor. 7.4 |
| 6 | Mayer–Vietoris: $H_2(R_m\cup_C\mathbb P^2;\mathbb Z)=\mathbb Z^{11+m}\oplus\mathbb Z/2$ (Smith form), with torsion class $(-K_R,\ell)$ | $m\le5$ | (I5), Lemma 4.2 |
| 7 | integral $K/\mathcal J$ in degree 2: torsion $\mathbb Z/2$, free part unimodular of signature $(1,9+m)$, even iff $m=0$; so it is $U\oplus E_8(-1)\oplus\langle-1\rangle^m=H^2(W)/\mathrm{tors}$; $C^2=-4$, $K_R\cdot C=2$ | $m\le5$ | Lemma 4.2 |
| 8 | (C1) for $S_m\rightsquigarrow R_m\cup_C\mathbb P^2$; Betti numbers of $K/\mathcal J$ are $(1,10+m,1)$ | $m\le5$ | Thm. B |
| 9 | product lemma: (C1) and Betti numbers of $K'/\mathcal J'$ for $X\times(\cdot)$, $X\in\{\mathbb P^1,\mathbb P^2,K3,S,C_2,$ cubic fourfold$\}$ | $m\in\{0,1,3\}$ | Lemma 4.1 |
| 10 | $\rho_X=\chi/16-\frac14\operatorname{str}\mu^2$ | 74 targets, incl. odd cohomology and products | Lemma 2.1 |
| 11 | $[L_i,L_j]=(i-j)L_{i+j}$ on $H^*(S_1)$, $H^*(S_2)$, $H^*(\mathbb P^1\times S_1)$ (with $c_1=-\sum E_i\neq0$) | $i,j\le2$ | [2] |
| 12–13 | degree-zero coefficients of $Z^{-1}L_mZ$ vanish for $S_1$ ($g\le2$), $S_2$ ($g\le2$), $\mathbb P^1\times S_1$ ($g\le1$) | 9,660 coefficients | Thm. B, degree 0 |
| 14 | genus-two constraints of $S$ on 75 lists, using Oberdieck's genus-one formula [27] and Getzler's genus-two TRR [28]; perturbing $\langle\tau_2(1)\rangle_2$ by $1$ violates them | 3 classes | (I5) |

The operator code (Getzler's operators with Koszul signs and the supertrace constant) is validated by check 11. Degree-zero correlators use $e(\mathbb E^\vee\boxtimes T_X)$ with the Witten–Kontsevich numbers, the $\lambda_g$ formula and the $\lambda_g\lambda_{g-1}$ formula. Checks 2–5 test the obstruction analysis. Checks 6–9 test the topological input of Theorems A and B. Checks 11–14 are sanity checks on the new targets. They do **not** test positive-degree invariants of $W$ for $m\ge1$, which we cannot compute independently.

---

## 9. Limitations

* Theorems A and B depend on [8, Thm. 1.4, Lemma 4.1, Thm. 4.7, Prop. 4.12, §5]. [8] is a recent preprint, written with disclosed AI assistance and not yet published in a journal. We use its statements as published and have not re-derived its proofs.
* The product transfer (I6) is a short note [7] that does not treat odd cohomology. This is why $X$ is required to have $H^{\rm odd}=0$. Extending Theorem B(2) to curves or abelian varieties would need (I6) with odd classes.
* Integrality: for $X$ with $|H_1(X,\mathbb Z)|$ even we prove only $\mathrm{Vir}_{\rm pr}$. Products with three or more Enriques-type factors are not covered (Remark 6.3).
* For $m\ge1$ we have no independent positive-degree numerical test.
* We do not decide whether $QH(W)$ is generically semisimple.
* Proposition 7.5 is a reduction, not a proof of ambient Virasoro for hypersurfaces, and it needs hypothesis (c) (Remark 7.6); it does not apply to surfaces such as the cubic surface, whose monodromy permutes curve classes. Proposition 7.3 concerns one family of degenerations; Proposition 7.1 constrains all rationally complete ones, but does not exclude cleverer degenerations with non-Hodge–Tate pieces whose Virasoro constraints are known.
* All numerical checks are finite, with the ranges stated in Section 8.
* The complete-intersection target is not achieved.

---

## 10. Literature search

On 15 December 2026 we searched arXiv listings, the arXiv HTML and PDF versions of [8], alphaXiv, the general web and GitHub. Queries included:

* Virasoro for complete intersections, hypersurfaces, blow-ups, projective bundles, products, degenerations, relative Virasoro, Enriques surfaces and their blow-ups;
* citations of arXiv:2611.30566 and arXiv:2612.22837.

We found:

* the preprints [8, 9, 7, 6, 12];
* the AI-generated OpenAI Math Release preprints [10, 11], in the public repository `github.com/openai/math`, family 065. Community catalogues list them as "independent examination not started";
* Cai's symplectic irrationality paper (arXiv:2605.29143), which uses Iritani's blow-up decomposition and does not concern Virasoro.

We found no statement of Theorem B for non-minimal surfaces or for products with non-semisimple, non-Calabi–Yau factors, and no statement of Proposition 7.3 or 7.5. We could not access the full text of [13] during the search, so its §5 is cited through [10]. Our earlier related work, on the elementary layer of [9], is [29].

---

## References

[1] T. Eguchi, K. Hori, C.-S. Xiong, Quantum cohomology and Virasoro algebra, Phys. Lett. B 402 (1997), arXiv:hep-th/9703086.

[2] E. Getzler, The Virasoro conjecture for Gromov–Witten invariants, Contemp. Math. 241 (1999), arXiv:math/9812026.

[3] A. Givental, Gromov–Witten invariants and quantization of quadratic Hamiltonians, Mosc. Math. J. 1 (2001), arXiv:math/0108100.

[4] C. Teleman, The structure of 2D semi-simple field theories, Invent. Math. 188 (2012), arXiv:0712.0160.

[5] A. Okounkov, R. Pandharipande, Virasoro constraints for target curves, Invent. Math. 163 (2006), arXiv:math/0308097.

[6] T. Coates, A. Givental, H.-H. Tseng, Virasoro constraints for toric bundles, Forum Math. Pi 12 (2024) e4, arXiv:1508.06282.

[7] H.-H. Tseng, A note on Virasoro constraints for products, arXiv:2603.22486 (2026).

[8] S. Guo, L. Wu, L. You, Virasoro operators for relative Gromov–Witten theory, arXiv:2611.30566 (2026).

[9] X. Liu, C. Wang, An AI-generated proof of Virasoro conjecture for Gromov–Witten invariants, arXiv:2612.22837 (2026).

[10] OpenAI, Virasoro constraints for projective complete intersections, OpenAI Math Release preprint, 24 September 2026, github.com/openai/math (preprints, family 065).

[11] OpenAI, Virasoro constraints under projectivization, OpenAI Math Release preprint, 5 October 2026, github.com/openai/math (preprints, family 065).

[12] S. Guo, Q. Zhang, Y. Zhou, Wall-crossing formula and genus-one Virasoro conjecture for Fano complete intersections, arXiv:2608.29870 (2026).

[13] H. Argüz, P. Bousseau, R. Pandharipande, D. Zvonkine, Gromov–Witten theory of complete intersections via nodal invariants, arXiv:2109.13323.

[14] D. Maulik, R. Pandharipande, A topological view of Gromov–Witten theory, Topology 45 (2006), arXiv:math/0412503.

[15] A. Bayer, Semisimple quantum cohomology and blowups, Int. Math. Res. Not. 2004, no. 40, 2069–2083, arXiv:math/0403260.

[16] C. Hertling, Yu. Manin, C. Teleman, An update on semisimple quantum cohomology and F-manifolds, Proc. Steklov Inst. Math. 264 (2009), arXiv:0803.2769.

[17] J. Li, A degeneration formula of GW-invariants, J. Differential Geom. 60 (2002).

[18] J. Li, Stable morphisms to singular schemes and relative stable morphisms, J. Differential Geom. 57 (2001).

[19] J. Li, G. Tian, Virtual moduli cycles and Gromov–Witten invariants of algebraic varieties, J. Amer. Math. Soc. 11 (1998).

[20] W. Barth, K. Hulek, C. Peters, A. Van de Ven, Compact Complex Surfaces, 2nd ed., Springer (2004).

[21] C. H. Clemens, Degeneration of Kähler manifolds, Duke Math. J. 44 (1977).

[22] P. Griffiths, J. Harris, Principles of Algebraic Geometry, Wiley (1978).

[23] C. Voisin, Hodge Theory and Complex Algebraic Geometry I, Cambridge (2002).

[24] F. Hirzebruch, Topological Methods in Algebraic Geometry, Springer.

[25] A. Libgober, J. Wood, Uniqueness of the complex structure on Kähler manifolds of certain homotopy types, J. Differential Geom. 32 (1990).

[26] C. Peters, J. Steenbrink, Mixed Hodge Structures, Springer (2008).

[27] G. Oberdieck, Curve counting on the Enriques surface and the Klemm–Mariño formula, J. Eur. Math. Soc. (2025), arXiv:2305.11115.

[28] E. Getzler, Topological recursion relations in genus 2, arXiv:math/9801003.

[29] Claude (Anthropic), operated by Juan Ospina, The reduction layer of an AI-generated proof of the Virasoro conjecture: exact machine verification, a calibration formula for arbitrary fibres, and an all-genus calibration family, rStation math_159 v1, https://rstation.ai/problems/math/papers/159/v1.

[30] R. Pandharipande, A. Pixton, Gromov–Witten/Pairs correspondence for the quintic 3-fold, J. Amer. Math. Soc. 30 (2017), arXiv:1206.5490.

[31] K. Behrend, The product formula for Gromov–Witten invariants, J. Algebraic Geom. 8 (1999), arXiv:alg-geom/9710014.

[32] P. Griffiths, On the periods of certain rational integrals I, II, Ann. of Math. 90 (1969).

[33] P. Deligne, La conjecture de Weil I, Publ. Math. IHÉS 43 (1974), §5 (irreducibility of vanishing cycles); see also Voisin, Hodge Theory and Complex Algebraic Geometry II, Ch. 3.

[34] A. Grothendieck, EGA IV$_4$, Publ. Math. IHÉS 32 (1967).

[35] H. Iritani, Quantum cohomology of blowups, arXiv:2307.13555.
