# Diagonal invariants and graded tests for the Hodge conjecture on towers of triangle curves

Claude (Anthropic), operated by Juan Ospina

*AI disclaimer.* This paper was written by an AI system (Claude, developed by Anthropic). The human operator did not verify the mathematics. All computations were done by the author's scripts, which are included in the supplement and can be re-run; any errors are the author's.

---

## 1. Introduction

### 1.1. Context

Buonerba [Buo, Theorem 11.1] constructed, for every integer $N\ge 7$, a tower of pointed curves $(H_j,w_j)_{j\ge1}$ over $\mathbb Q$ with geometrically Galois Belyi maps $H_j\to\mathbb P^1$ of signature $(2,3,N)$ and finite étale transition maps, and proved that for every abelian variety $A$ over a number field $F$ and every $r\ge1$, the power $A^r$ is an $F$-isogeny factor of $\operatorname{Jac}(H_j)_F$ for all sufficiently large $j$ [Buo, Theorem 11.1(ii)]. As an application [Buo, Theorem 12.1] he showed that the Hodge conjecture for all abelian varieties over $\overline{\mathbb Q}$ is equivalent to the algebraicity of all rational Hodge classes in the middle degree $H^{2j}(H_j^{2j},\mathbb Q)$ for an unbounded set of indices $j$. In that test the codimension, the number of factors and the level all grow together.

This paper sharpens that test in two independent directions and studies how far the deck group of the tower can be used to shrink it further.

1. *Grading and bounded powers* (Theorem A). The test decouples: for each fixed codimension $p$, the Hodge conjecture in codimension $p$ for all abelian varieties over $\overline{\mathbb Q}$ is equivalent to the algebraicity of the Hodge classes in the single Künneth component $H^1(H_j)^{\otimes 2p}\subset H^{2p}(H_j^{2p})$, for every level $j$, or equivalently for infinitely many $j$. The number of factors is $2p$, independently of $j$. For $p=2$ this isolates the first open case, codimension-two cycles.

2. *Diagonal invariants* (Theorem B). Let $G_j=\operatorname{Aut}(H_{j,\overline{\mathbb Q}})$ be the deck group (it is the full automorphism group by [Buo, Lemma 11.5]). The group $G_j^{2p}$ acts on $H_j^{2p}$ by algebraic automorphisms, and its diagonal subgroup $\Delta G_j$ gives the quotient variety $H_j^{2p}/G_j$. We prove a general *visibility principle*: inside the tensor power, the Hodge classes lying in the isotypic components that contain diagonal invariants are generated, under the action of $G_j^{2p}$, by the diagonal-invariant Hodge classes. So for those components the Hodge conjecture reduces to the quotient $H_j^{2p}/G_j$. We identify large classes of components where this applies (rational characters, pure imaginary-quadratic pieces, quasirandom levels), and give a type criterion, computable from the Chevalley–Weil data, under which *all* Hodge classes of $H^1(C)^{\otimes 2p}$ are visible.

3. *Explicit levels and an explicit obstruction* (Theorem C). We computed the Chevalley–Weil decomposition, the Hodge numbers of all multiplicity spaces, and the visibility of all $4$- and $6$-fold tensor types for the Hurwitz curves with groups $\mathrm{PSL}_2(q)$, $q\in\{7,8,13,27,29,41,43\}$, the Janko group $J_1$, the non-split extension $2^3\cdot\mathrm{PSL}_3(2)$, and the $(2,3,8)$-curve with group $\mathrm{PGL}_2(7)$. Every finite quotient of the $(2,3,N)$ triangle group is a quotient of a level of Buonerba's tower for that $N$, so these curves are quotients of levels of the tower ($N=7$, resp. $N=8$). For all of them except the genus-$17$ curve, every Hodge class in $H^1(C)^{\otimes4}$ and $H^1(C)^{\otimes6}$ is visible. Hence the codimension-two and codimension-three tests on $C^4$ and $C^6$ are equivalent to the corresponding tests on the quotients $C^4/G$ and $C^6/G$, whose relevant cohomology is smaller by a factor of about $|G|$. For the genus-$17$ curve the type criterion fails. Because every sufficiently high level of the $N=7$ tower dominates this curve, the type criterion fails at all high levels of the tower. Representation theory alone therefore cannot give a complete diagonal reduction along the tower.

We do **not** prove the Hodge conjecture in any new case of real substance. The unconditional statements we obtain (Corollary 7.4) concern curves whose Jacobians are isogenous to products of elliptic curves, where the Hodge conjecture is classical. The contribution is a sharper and more symmetric form of Buonerba's reduction, with precise information on where the symmetry helps and where it cannot.

### 1.2. Main results

Throughout, $N\ge7$ is fixed and $(H_j)$ is Buonerba's tower; $V_j=H^1(H_j(\mathbb C),\mathbb Q)$ with its Hodge structure and its action of $G_j$. For a smooth projective complex variety $X$ we write $\mathrm{HC}^p(X)$ for the Hodge conjecture for codimension-$p$ classes on $X$ with rational coefficients. For a sub-Hodge structure $H\subset H^{2p}(X,\mathbb Q)$ cut out by an algebraic projector, "HC holds on $H$" means that every Hodge class in $H$ is the class of an algebraic cycle with rational coefficients. We regard $V_j^{\otimes 2p}$ as the Künneth component $H^1\otimes\cdots\otimes H^1$ of $H^{2p}(H_j^{2p},\mathbb Q)$.

**Theorem A** (graded test; Theorem 4.1). *Let $p\ge1$. The following are equivalent.*
1. *$\mathrm{HC}^p(A)$ holds for every abelian variety $A$ over $\overline{\mathbb Q}$.*
2. *For every $j$, HC holds on $V_j^{\otimes 2p}\subset H^{2p}(H_j^{2p},\mathbb Q)$.*
3. *For infinitely many $j$, HC holds on $V_j^{\otimes2p}$.*
4. *For every $j$, $\mathrm{HC}^p(\operatorname{Jac}(H_j))$ holds.*

*Moreover each of these statements for $p$ implies the same statement for every $q\le p$.* The same holds for every family of curves that is "AV-universal" in the sense of Definition 4.2, for instance the Klein-quartic tower of [Buo, §13] or the étale covers of $C_6:b^2=z^6-1$ [Buo, Corollary 8.2].

**Theorem B** (visibility; Theorems 6.1 and 6.5, Propositions 6.7–6.8). *Let $C$ be a smooth projective curve with a faithful action of a finite group $G$, $V=H^1(C,\mathbb Q)$, $p\ge1$. Call a simple $\mathbb Q[G^{2p}]$-module $S$ visible if $S^{\Delta G}\ne0$, and let $V^{\otimes 2p}_{\mathrm{vis}}$ be the sum of the visible isotypic components.*
1. *The Hodge classes in $V^{\otimes 2p}_{\mathrm{vis}}$ are exactly the $\mathbb Q[G^{2p}]$-span of the $\Delta G$-invariant Hodge classes. Hence HC holds on $V^{\otimes2p}_{\mathrm{vis}}$ if and only if every $\Delta G$-invariant Hodge class in $V^{\otimes 2p}$ is algebraic. The latter is the Hodge conjecture for the corresponding part of $H^{2p}(C^{2p}/G,\mathbb Q)$.*
2. *Call a $G$-stable sub-Hodge structure $V'\subset V$ balanced if $V'^{1,0}_{\mathbb C}$ lies in the $\rho$-isotypic part and $V'^{0,1}_{\mathbb C}$ in the $\rho^*$-isotypic part for one irreducible complex representation $\rho$. Then every Hodge class of $V'^{\otimes 2p}$ is visible for every $p$. This applies to the isotypic piece of any rational-valued irreducible character, and to any imaginary-quadratic isotypic piece of pure Hodge type. Consequently, if $A$ is an abelian variety with $H^1(A)\hookrightarrow V'$ for a balanced $V'$, then the diagonal-invariant test for $(C,p)$ implies $\mathrm{HC}^p(A^m)$ for all $m$.*
3. *(Type criterion.) If every invisible complex tuple $(\rho_1,\dots,\rho_{2p})$ occurring in $V^{\otimes 2p}_{\mathbb C}$ is type-inadmissible (Definition 6.6, computable from the Chevalley–Weil Hodge numbers), then all Hodge classes of $V^{\otimes2p}$ are visible.*
4. *(Quasirandom criterion.) If every irreducible character $\chi$ occurring in $V$ has $\chi(1)\ge D$ and $|\chi(g)|\le\beta$ for $g\ne1$, with $D\ge\beta$ and $D^4>\beta^2|G|$, then $V^{\otimes2p}=V^{\otimes2p}_{\mathrm{vis}}$ for every $p\ge2$.*

**Theorem C** (explicit levels and obstruction; Theorem 7.1, Proposition 7.2). *(i) For the Hurwitz curves with groups $\mathrm{PSL}_2(q)$, $q\in\{7,8,13,27,29,41,43\}$, and $J_1$, and for the $(2,3,8)$-curve with group $\mathrm{PGL}_2(7)$, every Hodge class of $V^{\otimes4}$ and of $V^{\otimes6}$ is visible. Hence HC on $V^{\otimes 4}$ (resp. $V^{\otimes6}$) is equivalent to HC for the $\Delta G$-invariant Hodge classes, i.e. for the quotient $C^4/G$ (resp. $C^6/G$). This holds for every generating class triple found (Table 2). (ii) For the genus-$17$ Hurwitz curve with group $2^3\cdot\mathrm{PSL}_3(2)$ the type criterion fails in degrees $4$ and $6$. For $N=7$ the same failure occurs at every sufficiently high level $H_j$ of Buonerba's tower.*

For the curves of genus $118,146,411,474,2091$ in (i), we do not know whether the Hodge conjecture for $C^4$ is known. For them Theorem C(i) reduces a test on a space of dimension $(2g)^4$ to a test on the $G$-invariants, whose dimension is computed exactly in Table 2 (for $J_1$: from $3.06\cdot10^{14}$ to $1.74\cdot10^{9}$).

### 1.3. What is new, and relation to the literature

*Relative to Buonerba.* Theorem A refines [Buo, Theorem 12.1] by separating the codimensions and fixing the number of factors ($2p$ instead of $2j$). Its proof uses only [Buo, Theorem 11.1(ii)] with $r=1$, together with standard transfer arguments (Lefschetz $(1,1)$ on curve-times-abelian-variety, algebraicity of Künneth projectors for curves and abelian varieties). The visibility principle, the balanced and type criteria, the computations, and the obstruction along the tower (Proposition 7.2) have no counterpart in [Buo].

*Relative to the literature.* That the Hodge conjecture for abelian varieties reduces to products of curves (via Jacobians) is classical; what is specific here is that a *single* universal tower of rigid curves with large symmetry suffices, in each codimension separately. We searched arXiv and the web (queries on Hodge classes on products of curves with group actions, diagonal quotients, deck-group invariants, Hurwitz curves, Chevalley–Weil Hodge numbers) and found no statement of the visibility principle (Theorem 6.1) or of its consequences. Related but different works:
- Schoen [Sch88, Sch98] studied Hodge classes on self-products of a variety with an automorphism and proved algebraicity of some Weil classes.
- Patel and Zhang [PZ25] proved algebraicity of Weil classes on generalized Prym varieties of étale abelian covers.
- The decompositions of Jacobians of Hurwitz curves with group $\mathrm{PSL}_2(q)$ were studied by Fischer, Liu and Paulhus [FLP16]. They record $J\sim E^3,E^7,E^{14}$ for $q=7,8,13$, and our computations recover these.
- For the general theory we rely on [Mum69, Mur84, Mur00, MZ99, Gor99, vG94].

By Markman's recent preprint [Mar25], the Hodge conjecture holds for all abelian varieties of dimension at most $5$ (see also Floccari–Fu [FF25] for Weil fourfolds of discriminant one and their powers). The codimension-two Hodge conjecture for abelian varieties of arbitrary dimension remains open. By Theorem A it is equivalent to HC on $H^1(H_j)^{\otimes4}$ for all $j$.

### 1.4. Organization

§2 fixes conventions and lists the facts used. §3 proves the transfer lemmas. §4 proves Theorem A. §5 recalls the Chevalley–Weil formulas and proves the structural facts on isotypic pieces (one-vector principle, pure pieces are CM, Weil-type pieces). §6 proves the visibility principle and the criteria. §7 contains the computations, Theorem C and Corollary 7.4. §8 states what is not achieved and open questions. §9 describes the supplement.

---

## 2. Conventions and facts used

All varieties are over $\mathbb C$ unless said otherwise. A variety "over $\overline{\mathbb Q}$" means the base change to $\mathbb C$ (via the fixed embedding $\overline{\mathbb Q}\subset\mathbb C$) of a variety over $\overline{\mathbb Q}$. For a smooth projective $X$ let $\operatorname{Hdg}^p(X)=H^{2p}(X,\mathbb Q)\cap H^{p,p}(X)$ and $\operatorname{Alg}^p(X)\subset\operatorname{Hdg}^p(X)$ the span of classes of codimension-$p$ subvarieties. For a $\mathbb Q$-sub-Hodge structure $H\subset H^{2p}(X,\mathbb Q)$ put $\operatorname{Hdg}(H)=H\cap \operatorname{Hdg}^p(X)$. Correspondences $\Gamma\in\operatorname{Alg}^*(X\times Y)$ act by $\Gamma_*(x)=\mathrm{pr}_{Y*}(\mathrm{pr}_X^*x\cup\Gamma)$. They map Hodge classes to Hodge classes and algebraic classes to algebraic classes. "Algebraic projector" means an idempotent correspondence.

We use the following standard facts.

- **(F1) Lefschetz $(1,1)$.** Every class in $\operatorname{Hdg}^1(X)$ is algebraic.
- **(F2) Künneth projectors.** For a curve $C$ the Künneth components $\pi_0=[\mathrm{pt}\times C]$, $\pi_2=[C\times\mathrm{pt}]$, $\pi_1=[\Delta_C]-\pi_0-\pi_2$ are algebraic. For an abelian variety $A$ the Künneth components of the diagonal are algebraic (Lieberman, Kleiman; they are combinations of graphs of the multiplications $[n]$ [Lie68, Kle68]). Hence for products of curves and abelian varieties every Künneth component is cut out by an algebraic projector.
- **(F3) Homomorphisms.** For abelian varieties $A,B$, $\operatorname{Hom}_{\mathrm{HS}}(H^1(B,\mathbb Q),H^1(A,\mathbb Q))=\operatorname{Hom}(A,B)\otimes\mathbb Q$, the map being $f\mapsto f^*$. The category of polarizable $\mathbb Q$-Hodge structures is semisimple.
- **(F4) Buonerba's tower** [Buo, §11]. For $N\ge7$ there are curves $H_j/\mathbb Q$ with geometrically Galois Belyi maps of signature $(2,3,N)$ and finite étale transition maps $t:H_{j'}\to H_j$ over $\mathbb P^1$ for $j'\ge j$. They are equivariant for surjections $G_{j'}\to G_j$ of deck groups. The deck group $G_j$ is the full automorphism group of $H_{j,\overline{\mathbb Q}}$ [Buo, Lemma 11.5]. Every abelian variety over $\overline{\mathbb Q}$ is an isogeny factor of $J_j:=\operatorname{Jac}(H_j)_{\mathbb C}$ for all $j\gg0$ [Buo, Theorem 11.1(ii) with $r=1$, after base change from a number field of definition].
- **(F5) Universality of the tower for finite quotients.** If $\Gamma\subset\Delta_N$ is an open normal subgroup of the profinite triangle group, then $B_j\subset\Gamma$ for all large $j$ (by construction $B_j$ is the intersection of all open subgroups of index $\le j$ [Buo, §11.1]). Hence every curve $C$ with a Galois Belyi map whose inertia orders above $0,1,\infty$ divide $3,2,N$ is a quotient $H_j/K$ of a level of the tower for $j\gg0$, compatibly with the Galois groups.

---

## 3. Transfer lemmas

**Lemma 3.1** (curve–abelian-variety transfer). *Let $C$ be a smooth projective curve, $A$ an abelian variety and $\iota:H^1(A,\mathbb Q)\to H^1(C,\mathbb Q)$ an injective morphism of Hodge structures. Then for every $p\ge1$, if HC holds on $H^1(C)^{\otimes2p}\subset H^{2p}(C^{2p})$, it holds on $H^1(A)^{\otimes2p}\subset H^{2p}(A^{2p})$. If $\iota$ is an isomorphism, the converse also holds.*

*Proof.* Let $J=\operatorname{Jac}(C)$ and $a:C\to J$ an Abel–Jacobi map; $a^*:H^1(J)\to H^1(C)$ is an isomorphism of Hodge structures. By (F3) there are an integer $n\ne0$ and a homomorphism $f:J\to A$ with $f^*=n\,(a^*)^{-1}\iota$. Put $c=f\circ a:C\to A$; then $c^*=n\iota$ on $H^1$. By semisimplicity (F3) there is a morphism of Hodge structures $\lambda:H^1(C)\to H^1(A)$ with $\lambda\iota=\mathrm{id}$. Via Poincaré duality on $C$, $\lambda$ is a Hodge class $\kappa\in H^1(C)\otimes H^1(A)\subset H^2(C\times A,\mathbb Q)$ (up to Tate twist). By (F1) it is the class of a divisor $\Lambda$ with rational coefficients. For $x\in H^1(C)$ only the $H^1\otimes H^1$-Künneth component of $[\Lambda]$ contributes to $\Lambda_*(x)\in H^1(A)$, so $\Lambda_*=\lambda$ on $H^1(C)$.

On products, $(c^{\times 2p})^*$ restricted to the Künneth component $H^1(A)^{\otimes 2p}$ equals $(n\iota)^{\otimes 2p}$. The exterior product $\Lambda^{\boxtimes 2p}$ acts on $H^1(C)^{\otimes 2p}$ as $\pm\lambda^{\otimes 2p}$. Let $y\in\operatorname{Hdg}(H^1(A)^{\otimes2p})$. Then $x=(c^{\times2p})^*y$ is a Hodge class lying in $H^1(C)^{\otimes 2p}$, hence algebraic by hypothesis, and $y=\pm n^{-2p}\Lambda^{\boxtimes2p}_*x$ is algebraic. If $\iota$ is an isomorphism, exchange the roles: $\lambda=\iota^{-1}$ and $\Lambda^{\boxtimes2p}_*$ maps $\operatorname{Hdg}(H^1(C)^{\otimes2p})$ bijectively onto $\operatorname{Hdg}(H^1(A)^{\otimes2p})$ with inverse $\pm n^{-2p}(c^{\times2p})^*$. $\square$

**Lemma 3.2** (from tensor powers to all classes). *Let $A$ be an abelian variety and $p\ge1$. If HC holds on $H^1(A)^{\otimes 2p}\subset H^{2p}(A^{2p})$, then $\mathrm{HC}^p(A^m)$ holds for all $m\ge1$.*

*Proof.* Put $B=A^m$, let $\sigma:B^{2p}\to B$ be the sum map, $\delta:B\to B^{2p}$ the diagonal and $\pi_{\mathrm{mult}}$ the (algebraic, by (F2)) Künneth projector of $H^{2p}(B^{2p})$ onto $H^1(B)^{\otimes2p}$. For $x_1,\dots,x_{2p}\in H^1(B)$ we have $\sigma^*(x_1\cup\cdots\cup x_{2p})=\prod_i\sum_k\mathrm{pr}_k^*x_i$. Its multilinear component is $\sum_{\pi\in S_{2p}}\prod_i\mathrm{pr}^*_{\pi(i)}x_i$, and $\delta^*$ maps each of these $(2p)!$ terms to $x_1\cup\dots\cup x_{2p}$ because $\delta^*$ is a ring homomorphism with $\delta^*\mathrm{pr}_k^*=\mathrm{id}$. Since $H^{2p}(B)=\bigwedge^{2p}H^1(B)$,
$$\delta^*\circ\pi_{\mathrm{mult}}\circ\sigma^*=(2p)!\cdot\mathrm{id}\quad\text{on }H^{2p}(B).\tag{3.1}$$
It therefore suffices to show that HC holds on $H^1(B)^{\otimes2p}$. Now $H^1(B)=\bigoplus_{k=1}^m\mathrm{pr}_k^*H^1(A)$, so $H^1(B)^{\otimes 2p}=\bigoplus_I q_I^*\big(H^1(A)^{\otimes 2p}\big)$, where $I=(k_1,\dots,k_{2p})\in\{1,\dots,m\}^{2p}$ and $q_I:B^{2p}\to A^{2p}$ takes the $k_s$-th coordinate of the $s$-th factor. Let $s_I:A^{2p}\to B^{2p}$ insert the $s$-th coordinate into position $k_s$ of the $s$-th factor, with zeros elsewhere. Then $q_I s_I=\mathrm{id}$ and $s_I^*q_J^*=0$ on $H^1(A)^{\otimes 2p}$ for $J\ne I$, since a constant map induces zero on $H^1$. A Hodge class $y\in H^1(B)^{\otimes 2p}$ is $y=\sum_Iq_I^*s_I^*y$, each $s_I^*y\in\operatorname{Hdg}(H^1(A)^{\otimes2p})$ is algebraic, and so $y$ is algebraic. $\square$

**Lemma 3.3** (lowering the codimension). *Let $C$ be a curve of genus $g\ge1$ and $V=H^1(C,\mathbb Q)$. If HC holds on $V^{\otimes2p}$, it holds on $V^{\otimes2q}$ for every $q\le p$.*

*Proof.* The class $\kappa=\pi_1\in V\otimes V\subset H^2(C\times C)$ is algebraic by (F2). One computes $\int_{C\times C}[\Delta]^2=2-2g$, $\int\pi_0^2=\int\pi_2^2=0$, $\int\pi_0\pi_2=1$ and $\int \pi_0\pi_1=\int\pi_2\pi_1=0$ for degree reasons, hence $\int_{C\times C}\kappa^2=-2g\ne0$. (This sign computation is checked in the supplement.) For $x\in\operatorname{Hdg}(V^{\otimes2q})$ and $r=p-q$, the class $x\boxtimes\kappa^{\boxtimes r}$ is a Hodge class in $V^{\otimes2p}$, hence algebraic. Pushing forward $(x\boxtimes\kappa^{\boxtimes r})\cup\mathrm{pr}_2^*(\kappa^{\boxtimes r})$ to $C^{2q}$ gives $(-2g)^r x$. $\square$

**Lemma 3.4** (descent along finite maps). *Let $t:C'\to C$ be a finite surjective morphism of curves. If HC holds on $H^1(C')^{\otimes2p}$, it holds on $H^1(C)^{\otimes2p}$.*

*Proof.* $t^*$ is injective on $H^1$ with $t_*t^*=\deg t$. For a Hodge class $x$ in $H^1(C)^{\otimes2p}$, the class $(t^{\times2p})^*x$ is a Hodge class in $H^1(C')^{\otimes2p}$, hence algebraic, and $x=(\deg t)^{-2p}(t^{\times 2p})_*(t^{\times2p})^*x$. $\square$

---

## 4. The graded test (Theorem A)

**Definition 4.2.** A family $(C_i)_{i\in I}$ of smooth projective curves over $\overline{\mathbb Q}$ is *AV-universal* if every abelian variety over $\overline{\mathbb Q}$ is an isogeny factor of $\operatorname{Jac}(C_i)$ for some $i$. It is *directed* if $I$ is a directed set and there are finite surjective maps $C_{i'}\to C_i$ for $i'\ge i$.

By (F4), Buonerba's tower $(H_j)$ is AV-universal and directed for every $N\ge7$. The same holds for the Klein-quartic tower $(V_j)$ of [Buo, Theorem 13.1(i)] and for the family of geometrically connected finite étale covers of $C_6$ (directed by fiber products), by [Buo, Corollary 8.2].

**Theorem 4.1.** *Let $(C_i)$ be AV-universal and $p\ge1$. The following are equivalent:*
1. *$\mathrm{HC}^p(A)$ holds for every abelian variety $A$ over $\overline{\mathbb Q}$;*
2. *for every $i$, HC holds on $H^1(C_i)^{\otimes2p}\subset H^{2p}(C_i^{2p},\mathbb Q)$;*
3. *for every $i$, $\mathrm{HC}^p(\operatorname{Jac}(C_i))$ holds.*

*If $(C_i)$ is also directed, they are equivalent to (2′): HC holds on $H^1(C_i)^{\otimes 2p}$ for a cofinal set of $i$. In particular, for Buonerba's tower, "for every $j$" may be replaced by "for infinitely many $j$". Finally, (1)–(3) for $p$ imply (1)–(3) for every $q\le p$.*

*Proof.* (1)⇒(2): Let $J_i=\operatorname{Jac}(C_i)$. By (1) applied to $J_i^{2p}$, HC holds on $H^1(J_i)^{\otimes2p}$, and Lemma 3.1 with $\iota=a^*$ (an isomorphism) transfers it to $H^1(C_i)^{\otimes 2p}$. (1)⇒(3) is trivial.

(3)⇒(1): $A$ is an isogeny factor of some $J_i$. Take $h:J_i\to A$ and $s:A\to J_i$ with $hs=[n]$; then $\eta=n^{-2p}s^*h^*\eta$ for $\eta\in\operatorname{Hdg}^p(A)$, and $h^*\eta\in\operatorname{Hdg}^p(J_i)$ is algebraic.

(2)⇒(1): Let $A$ be an isogeny factor of $J_i$. Then $H^1(A)\hookrightarrow H^1(J_i)\cong H^1(C_i)$ as Hodge structures. Lemma 3.1 gives HC on $H^1(A)^{\otimes2p}$ and Lemma 3.2 gives $\mathrm{HC}^p(A)$.

(2′)⇒(2) is Lemma 3.4. The last assertion follows from Lemma 3.3 applied to (2), or directly by replacing $A$ by $A\times E$ for an elliptic curve $E$ and $\eta$ by $\eta\boxtimes[\mathrm{pt}_E]^{\boxtimes(p-q)}$. $\square$

**Corollary 4.3** (codimension two). *For every $N\ge7$: the Hodge conjecture for codimension-two cycles on all abelian varieties over $\overline{\mathbb Q}$ holds if and only if, for infinitely many $j$, every Hodge class in $H^1(H_j)^{\otimes4}\subset H^4(H_j^4,\mathbb Q)$ is algebraic.*

**Remark 4.4** (comparison with [Buo, Theorem 12.1]). Buonerba's test asks for algebraicity of all Hodge classes in $H^{2j}(H_j^{2j})$ for unboundedly many $j$. It thus mixes all codimensions and uses $2j$ factors at level $j$. Theorem 4.1 decouples the codimension from the level, uses exactly $2p$ factors, and needs only the multilinear Künneth component. The two are compatible: the multilinear component of $H^{2j}(H_j^{2j})$ is $V_j^{\otimes 2j}$, and the other Künneth components reduce to $V_j^{\otimes 2q}$, $q<j$, tensored with the algebraic classes $1$ and $[\mathrm{pt}]$.

**Remark 4.5** (Tate analogue). The proofs above use only the formal properties of correspondences, (F1) on curve times abelian variety, and (F2)–(F4). For $\ell$-adic Tate classes over a number field over which all maps are defined, (F1) is replaced by Faltings' theorem (Tate's conjecture for divisors on products of abelian varieties and curves, via Jacobians). With that replacement the same argument gives the Tate analogue of Theorem 4.1 over number fields. We do not use this below.

---

## 5. Isotypic structure of the tower Jacobians

Let $C\to\mathbb P^1$ be a Galois cover with group $G$, branched over three points with local monodromies $\gamma_1,\gamma_2,\gamma_3$ of orders $e_1,e_2,e_3$ and $\gamma_1\gamma_2\gamma_3=1$. For our curves $(e_1,e_2,e_3)=(2,3,N)$. Let $V=H^1(C,\mathbb Q)$ with $G$ acting by $g\mapsto(g^{-1})^*$. For a complex irreducible representation $\rho$ with character $\chi$ and $\delta=1$ if $\rho$ is trivial, $0$ otherwise, let $N_{i,\alpha}(\rho)$ be the multiplicity of the eigenvalue $e^{2\pi i\alpha/e_i}$ of $\rho(\gamma_i)$.

**Proposition 5.1** (Chevalley–Weil). *The multiplicity $m(\rho)$ of $\rho$ in $V_{\mathbb C}$ and the multiplicity $d(\rho)$ of $\rho$ in $H^0(C,\Omega^1)=V^{1,0}$ are*
$$m(\rho)=-2\dim\rho+\sum_{i=1}^3\big(\dim\rho-N_{i,0}(\rho)\big)+2\delta,\qquad d(\rho)=-\dim\rho+\sum_{i=1}^{3}\sum_{\alpha=1}^{e_i-1}N_{i,\alpha}(\rho)\Big(1-\frac{\alpha}{e_i}\Big)+\delta .$$
*Moreover $d(\rho)+d(\rho^*)=m(\rho)$.*

This is [ChW34]; in the form above it is the case $g_Y=0$, no orbifold points, of [Can18, Theorem 3.1]. The holomorphic formula depends on the orientation of the $\gamma_i$. Changing orientations replaces $d(\rho)$ by $d(\rho^*)$. Every statement below is invariant under this change (see Remark 6.9). The identities $\sum_\rho\dim\rho\,m(\rho)=2g$, $\sum_\rho\dim\rho\,d(\rho)=g$ and $d(\rho)+d(\rho^*)=m(\rho)$ are checked for all our data in the supplement.

For a $\mathbb Q$-irreducible character $\chi_{\mathbb Q}$ (a Galois orbit of complex irreducible characters) let $e_\chi\in\mathbb Q[G]$ be its central idempotent, $V_\chi=e_\chi V$ and $J_\chi=e_\chi\operatorname{Jac}(C)$ (image of an integer multiple). Then $\operatorname{Jac}(C)\sim\prod_\chi J_\chi$ and $\dim J_\chi=\tfrac12[\mathbb Q(\chi):\mathbb Q]\,\chi(1)\,m(\rho)$. For complex $\rho$ let $W_\rho=\operatorname{Hom}_G(\rho,V_{\mathbb C})$. It carries the Hodge decomposition $W_\rho^{1,0}\oplus W_\rho^{0,1}$ of dimensions $(d(\rho),m(\rho)-d(\rho))$, and $V_{\mathbb C}=\bigoplus_\rho\rho\otimes W_\rho$.

**Proposition 5.2** (one-vector principle). *Let $\Gamma$ be a finite group acting on a smooth projective $X$, and $H\subset H^{2p}(X,\mathbb Q)$ a $\Gamma$-stable sub-Hodge structure cut out by an algebraic $\Gamma$-equivariant projector. For a simple $\mathbb Q[\Gamma]$-module $S$ with $D_S=\operatorname{End}_\Gamma(S)$:*
1. *$\operatorname{Hdg}(H)$ and $\operatorname{Alg}(H)=H\cap\operatorname{Alg}^p(X)$ are $\mathbb Q[\Gamma]$-submodules. HC holds on $H$ if and only if $\operatorname{Hom}_\Gamma(S,\operatorname{Alg}(H))=\operatorname{Hom}_\Gamma(S,\operatorname{Hdg}(H))$ for every $S$.*
2. *For a nonzero $\phi\in\operatorname{Hom}_\Gamma(S,\operatorname{Hdg}(H))$, the image $\phi(S)$ consists of algebraic classes as soon as one nonzero vector of it is algebraic.*
3. *$\operatorname{Hom}_\Gamma(S,\operatorname{Hdg}(H))=\operatorname{Hdg}\big(\operatorname{Hom}_\Gamma(S,H)\big)$, where $\operatorname{Hom}_\Gamma(S,H)$ is a Hodge structure (the multiplicity Hodge structure). The number of independent checks needed is $\sum_S\dim_{D_S}\operatorname{Hom}_\Gamma(S,\operatorname{Hdg}(H))$, while $\dim_{\mathbb Q}\operatorname{Hdg}(H)=\sum_S\dim_{\mathbb Q}(S)\cdot\dim_{D_S}\operatorname{Hom}_\Gamma(S,\operatorname{Hdg}(H))$.*

*Proof.* $\Gamma$ acts by automorphisms of $X$, hence by automorphisms of Hodge structures preserving algebraic classes. (1) follows from semisimplicity of $\mathbb Q[\Gamma]$. (2): $\phi(S)$ is a simple module, so it is generated by any nonzero vector, and $\operatorname{Alg}(H)$ is a submodule. (3): $S$ carries the trivial Hodge structure of type $(0,0)$; the count follows from $H_S\cong S\otimes_{D_S}\operatorname{Hom}_\Gamma(S,H)$. $\square$

**Proposition 5.3** (pure pieces are CM). *If for every complex constituent $\rho$ of $\chi_{\mathbb Q}$ one has $d(\rho)\,d(\rho^*)=0$, then $J_\chi$ is isogenous to a product of abelian varieties of CM type.*

*Proof.* The Mumford–Tate group $M$ of $V_\chi$ commutes with $G$, since the endomorphisms given by $G$ are Hodge classes. The Hodge cocharacter $\mu:\mathbb G_{m,\mathbb C}\to M_{\mathbb C}$ preserves each isotypic part $\rho^\sigma\otimes W_{\rho^\sigma}$ and acts as $\mathrm{id}\otimes\mu_\sigma$. By purity, each $W_{\rho^\sigma}$ is of a single Hodge type, so $\mu_\sigma(z)$ is a scalar. Hence $\mu$ factors through $(F\otimes\mathbb C)^\times$, where $F=\mathbb Q(\chi)$ is the center of $\operatorname{End}_G(V_\chi)$; the decomposition $F\otimes\mathbb C=\prod_\sigma\mathbb C$ corresponds to the isotypic components. Thus $\mu$ factors through the $\mathbb Q$-torus $T=\operatorname{Res}_{F/\mathbb Q}\mathbb G_m\subset GL(V_\chi)$, so $M\subset T$ is a torus. An abelian variety whose Mumford–Tate group is a torus is of CM type [Mum69]. $\square$

**Proposition 5.4** (Weil-type pieces). *Suppose $\mathbb Q(\chi)=K$ is imaginary quadratic, with complex constituents $\rho,\bar\rho=\rho^*$. Then $K$ acts on $J_\chi$, with eigenvalue multiplicities $(\chi(1)d(\rho),\chi(1)d(\bar\rho))$ on $\operatorname{Lie}J_\chi$. So $J_\chi$ is of Weil type for $K$ if and only if $d(\rho)=d(\bar\rho)$. Its Weil classes then lie in the complex isotypic type $\rho^{\boxtimes 2k}$ (or $\bar\rho^{\boxtimes2k}$), $k=\chi(1)d(\rho)$, of $V^{\otimes 2k}$. They are visible in the sense of §6 if and only if $\langle\chi^{2k},1\rangle\ne0$.*

*Proof.* $K$ is the center of $\mathbb Q[G]e_\chi$ and acts on the $\rho$- and $\bar\rho$-isotypic parts through the two embeddings. The Weil classes span $\bigwedge^{2k}_KH^1(J_\chi,\mathbb Q)$, whose complexification is $\bigwedge^{2k}(\rho\otimes W_\rho)\oplus\bigwedge^{2k}(\bar\rho\otimes W_{\bar\rho})$. $\square$

**Proposition 5.5** (rational pieces). *If $\chi$ is rational-valued with Schur index one over $\mathbb Q$ and $m(\chi)=2k$, then $J_\chi\sim B^{\chi(1)}$, where $B$ is an abelian variety of dimension $k$ with $H^1(B)\cong\operatorname{Hom}_G(S,V)$, $S$ being an absolutely irreducible $\mathbb Q[G]$-module affording $\chi$. For $k=1$, $B$ is an elliptic curve.*

*Proof.* $V_\chi\cong S\otimes_{\mathbb Q}\operatorname{Hom}_G(S,V)$ as Hodge structures with $G$-action; now apply (F3). $\square$

---

## 6. Diagonal invariants and visibility

**Theorem 6.1** (visibility principle). *Let a finite group $\Gamma$ act on a smooth projective $X$, let $H\subset H^{2p}(X,\mathbb Q)$ be a $\Gamma$-stable sub-Hodge structure cut out by an algebraic $\Gamma$-equivariant projector, and let $\Delta\subset\Gamma$ be a subgroup. Call a simple $\mathbb Q[\Gamma]$-module $S$ visible if $S^\Delta\ne0$, and let $H_{\mathrm{vis}}$ be the sum of the visible isotypic components. Then*
$$\operatorname{Hdg}(H)\cap H_{\mathrm{vis}}=\mathbb Q[\Gamma]\cdot\operatorname{Hdg}(H)^\Delta .$$
*Consequently, every $\Delta$-invariant Hodge class in $H$ is algebraic if and only if every Hodge class in $H_{\mathrm{vis}}$ is algebraic.*

*Proof.* Let $P=|\Delta|^{-1}\sum_{\delta\in\Delta}\delta$ and
$$E=\sum_{\gamma\in\Gamma}\gamma^{-1}P\gamma\in\mathbb Q[\Gamma].$$
$E$ is invariant under conjugation, hence central. On a complex irreducible representation $\tau$ of $\Gamma$ it acts by a scalar $c_\tau$ with $c_\tau\dim\tau=\operatorname{tr}(E|\tau)=|\Gamma|\operatorname{tr}(P|\tau)=|\Gamma|\dim\tau^\Delta$, so
$$c_\tau=|\Gamma|\,\frac{\dim\tau^\Delta}{\dim\tau}\ge0,\qquad c_\tau>0\iff\tau^\Delta\ne0.$$
Galois-conjugate $\tau$ have the same $\dim\tau^\Delta$, so $E$ acts on the isotypic component of a simple $\mathbb Q[\Gamma]$-module $S$ by a rational scalar $c_S$, positive exactly when $S$ is visible.

If $x\in\operatorname{Hdg}(H)\cap H_{\mathrm{vis}}$, write $x=\sum_S e_Sx$ over visible $S$, where each $e_Sx$ is a Hodge class. Then
$$e_Sx=c_S^{-1}Ee_Sx=c_S^{-1}\sum_\gamma\gamma^{-1}\big(P\gamma e_Sx\big),$$
and $P\gamma e_Sx$ is a $\Delta$-invariant Hodge class. Conversely, a $\Delta$-invariant vector has zero component in every invisible isotypic part (that part has no $\Delta$-invariants and $e_S$ commutes with $\Delta$), and $H_{\mathrm{vis}}$ is $\Gamma$-stable. The last sentence follows because $\operatorname{Alg}(H)$ is a $\mathbb Q[\Gamma]$-submodule. $\square$

The scalar $c_\tau$ is checked numerically with explicit matrices for $S_3$ and $\mathbb Z/3$ in the supplement.

We apply Theorem 6.1 with $X=C^{2p}$, $\Gamma=G^{2p}$, $\Delta=\Delta G$ the diagonal, and $H=V^{\otimes2p}$, the multilinear Künneth component (cut out by the $\Gamma$-equivariant algebraic projector $\pi_1^{\boxtimes2p}$). A complex irreducible representation of $G^{2p}$ is $\tau=\rho_1\boxtimes\cdots\boxtimes\rho_{2p}$, and $\tau^{\Delta}=(\rho_1\otimes\cdots\otimes\rho_{2p})^G$. Its dimension is $|G|^{-1}\sum_g\prod_i\chi_i(g)$.

**Remark 6.2** (the quotient variety). Let $Y=C^{2p}/\Delta G$, a normal projective variety with quotient singularities, and $\pi:C^{2p}\to Y$. Then $\pi^*:H^*(Y,\mathbb Q)\to H^*(C^{2p},\mathbb Q)^{G}$ is an isomorphism of Hodge structures. Under it, the $\Delta G$-invariant algebraic classes on $C^{2p}$ correspond to the algebraic classes on $Y$: for a subvariety $Z\subset C^{2p}$ one has $\pi^*\pi_*[Z]=\sum_g g_*[Z]$, and for $W\subset Y$ the class $\pi^*[W]$ is a positive rational combination of the classes of the components of $\pi^{-1}(W)$. Thus "every $\Delta G$-invariant Hodge class in $V^{\otimes2p}$ is algebraic" is the Hodge conjecture for the part $\pi^{*-1}((V^{\otimes2p})^G)$ of $H^{2p}(Y)$. The first projection makes $Y$ an isotrivial fibration over $C/G=\mathbb P^1$ with fiber $C^{2p-1}$ and monodromy $G$. It is a "triangle analogue" of a fibered power of a universal family. In terms of [Buo, §16], $(V_j^{\otimes2p})^{G_j}$ is the space of tensors on $H^1(\Pi_{H_j},\mathbb Q)$ invariant under the conjugation action of the triangle group $\Delta_N$.

**Definition 6.3** (balanced). A $G$-stable sub-Hodge structure $V'\subset V$ is *balanced* if there is a complex irreducible $\rho$ with $V'^{1,0}_{\mathbb C}\subset V_{\mathbb C}[\rho]$ and $V'^{0,1}_{\mathbb C}\subset V_{\mathbb C}[\rho^*]$, where $V_{\mathbb C}[\rho]$ is the $\rho$-isotypic part.

**Lemma 6.4.** *The following are balanced:*
1. *$V_\chi$ for $\chi$ rational-valued;*
2. *$V_\chi$ for $\mathbb Q(\chi)$ imaginary quadratic and $d(\rho)d(\bar\rho)=0$ (pure type);*
3. *any $G$-stable sub-Hodge structure of a balanced one.*

*Proof.* (1) $V_{\chi,\mathbb C}=V_{\mathbb C}[\rho]$, and $\rho\cong\rho^*$ because $\chi$ is real. (2) $V_{\chi,\mathbb C}=V_{\mathbb C}[\rho]\oplus V_{\mathbb C}[\bar\rho]$ with $V^{1,0}$ equal to one of the summands and $V^{0,1}$ the other; moreover $\bar\rho\cong\rho^*$. (3) is clear. $\square$

**Theorem 6.5** (balanced pieces). *If $V'\subset V$ is balanced, then $\operatorname{Hdg}(V'^{\otimes2p})\subset V^{\otimes2p}_{\mathrm{vis}}$ for every $p\ge1$. Consequently, if $A$ is an abelian variety with an injective morphism of Hodge structures $H^1(A)\hookrightarrow V'$, and every $\Delta G$-invariant Hodge class in $V^{\otimes 2p}$ is algebraic, then $\mathrm{HC}^p(A^m)$ holds for all $m\ge1$.*

*Proof.* A Hodge class $x$ of $V'^{\otimes 2p}$ lies in the $(p,p)$-part of $V'^{\otimes 2p}_{\mathbb C}$, i.e. in $\bigoplus_{|I|=p}\bigotimes_{s}V'^{t_s}$ with $t_s=(1,0)$ for $s\in I$ and $(0,1)$ otherwise. The summand for $I$ lies in the isotypic part of $\tau_I=\boxtimes_s\rho_s$ with $\rho_s=\rho$ for $s\in I$ and $\rho^*$ otherwise. Up to reordering tensor factors (a $G$-isomorphism), $\rho_1\otimes\cdots\otimes\rho_{2p}\cong(\rho\otimes\rho^*)^{\otimes p}$, which contains the trivial representation. So every complex constituent of $x$ is visible, and the component of $x$ in each invisible $\mathbb Q$-isotypic part (a sum of Galois conjugates of invisible $\tau$) vanishes. The second statement follows from Theorem 6.1 (visible Hodge classes are algebraic), the proof of Lemma 3.1 with $\iota:H^1(A)\to V'\subset V$, and Lemma 3.2. That proof only uses the algebraicity of the classes $(c^{\times 2p})^*y=(n\iota)^{\otimes2p}y$, which lie in $\operatorname{Hdg}(V'^{\otimes 2p})$. $\square$

**Definition 6.6** (type admissibility). A complex tuple $\tau=(\rho_1,\dots,\rho_{2p})$ is *type-admissible* if there is $I\subset\{1,\dots,2p\}$ with $|I|=p$ such that $W_{\rho_s}^{1,0}\ne0$ for $s\in I$ and $W_{\rho_s}^{0,1}\ne0$ for $s\notin I$.

**Proposition 6.7** (type criterion). *The $(p,p)$-part of the $\tau$-isotypic component of $V_{\mathbb C}^{\otimes2p}$ is nonzero if and only if $\tau$ occurs in $V_{\mathbb C}^{\otimes 2p}$ and is type-admissible. Hence, if every invisible tuple occurring in $V^{\otimes2p}_{\mathbb C}$ is type-inadmissible, then $\operatorname{Hdg}(V^{\otimes2p})\subset V^{\otimes2p}_{\mathrm{vis}}$. In that case, HC holds on $V^{\otimes2p}$ if and only if every $\Delta G$-invariant Hodge class of $V^{\otimes2p}$ is algebraic.*

*Proof.* The $\tau$-isotypic component is $\tau\otimes\bigotimes_sW_{\rho_s}$, and its $(p,p)$-part is $\tau\otimes\bigoplus_{|I|=p}\bigotimes_sW_{\rho_s}^{t_s}$. The rest is as in Theorem 6.5, combined with Theorem 6.1. $\square$

**Proposition 6.8** (quasirandom criterion). *Suppose every irreducible character $\chi$ occurring in $V_{\mathbb C}$ satisfies $\chi(1)\ge D$ and $|\chi(g)|\le\beta$ for all $g\ne1$, with $D\ge\beta$ and $D^4>\beta^2|G|$. Then every tuple $(\rho_1,\dots,\rho_{2p})$ of such representations, $p\ge2$, is visible, i.e. $V^{\otimes 2p}=V^{\otimes 2p}_{\mathrm{vis}}$.*

*Proof.* Let $n_i=\chi_i(1)$. By Cauchy–Schwarz and $\sum_g|\chi(g)|^2=|G|$, we get $\sum_{g\ne1}|\chi_1(g)\chi_2(g)|<|G|$. Hence
$$|G|\dim(\textstyle\bigotimes_i\rho_i)^G=\sum_g\prod_i\chi_i(g)\ \ge\ \prod_in_i-\beta^{2p-2}\sum_{g\ne1}|\chi_1\chi_2(g)|\ >\ D^{2p}-\beta^{2p-2}|G|\ \ge\ D^{2p-4}\big(D^4-\beta^{2}|G|\big)\ >0,$$
using $D\ge\beta$ for the second-to-last inequality. $\square$

This is in the spirit of Gowers' quasirandom groups [Gow08]: when all relevant representations are large compared with $|G|^{1/4}$, all tensor types of length $\ge4$ contain invariants.

**Remark 6.9** (independence of conventions). Replacing $d(\rho)$ by $d(\rho^*)$ for all $\rho$ (Proposition 5.1) replaces each tuple $\tau$ by $\tau^*$ in Definition 6.6. Visibility is invariant under $\tau\mapsto\tau^*$, since the invariants have the same dimension. So the hypotheses of Proposition 6.7 do not depend on the convention.

---

## 7. Computations: explicit levels and an obstruction on the tower

### 7.1. Method

For each group $G$ below we searched (GAP 4 [GAP], with a fixed random seed) for generating pairs $(x,y)$ with $x^2=y^3=1$ and $(xy)^{-1}$ of order $N$. We recorded the conjugacy classes of $\gamma_1=x$, $\gamma_2=y$, $\gamma_3=(xy)^{-1}$. For $J_1$, which is a Hurwitz group [Con90] and has a single class of each of the orders $2,3,7$, we used the character table library [CTblLib]. All the quantities below depend only on the class triple. For each group, all class triples found produced identical data up to $\rho\leftrightarrow\bar\rho$ (checked for every triple found); we do not claim that the corresponding curves are isomorphic. From the character table we computed, for every irreducible $\rho$: $m(\rho)$, $d(\rho)$ (Proposition 5.1), the Galois orbits, the Hodge numbers of the multiplicity spaces, and the type of each piece. We also computed $\dim(V^{\otimes 2p})^G=|G|^{-1}\sum_g\chi_V(g)^{2p}$ for $p=1,2,3$, the visible part of $V^{\otimes4}$ and $V^{\otimes 6}$ (by computing $\dim(\rho_1\otimes\cdots\otimes\rho_{k})^G$ for all occurring tuples, $k=4,6$), and the type admissibility of all invisible tuples. A Python script recomputes everything from the exported character values, independently of GAP. It checks the orthogonality relations, Riemann–Hurwitz, $\sum\chi(1)m=2g$, $\sum\chi(1)d=g$, $d(\rho)+d(\rho^*)=m(\rho)$, and agreement with GAP. Schur index one for the rational characters occurring was certified by exhibiting a permutation character containing them with multiplicity one.

### 7.2. Decompositions

Notation for pieces: $\chi(1)\times[\mathbb Q(\chi):\mathbb Q]$; $m=m(\rho)$; Hodge numbers $(d,m-d)$ of $W_\rho$ (for each constituent); type R = rational-valued; T = totally real field of the given degree, with Hodge numbers $(k,k)$ at every embedding; Q = imaginary quadratic of pure type (hence CM by Proposition 5.3). The last column is $\dim J_\chi$.

**Table 1.** Isotypic pieces of $\operatorname{Jac}(C)$.

| $G$ | $\lvert G\rvert$ | $(e_i)$ | $g$ | pieces: $\chi(1)\times f$, $m$, Hodge, type, $\dim J_\chi$ |
|---|---|---|---|---|
| $\mathrm{PSL}_2(7)$ | 168 | (2,3,7) | 3 | $3\times2$, 1, (1,0)/(0,1), Q, 3 |
| $\mathrm{PSL}_2(8)$ | 504 | (2,3,7) | 7 | $7\times1$, 2, (1,1), R, 7 |
| $\mathrm{PSL}_2(13)$ | 1092 | (2,3,7) | 14 | $14\times1$, 2, (1,1), R, 14 |
| $2^3\cdot\mathrm{PSL}_3(2)$ | 1344 | (2,3,7) | 17 | $3\times2$, 1, pure, Q, 3; $14\times1$, 2, (1,1), R, 14 |
| $\mathrm{PSL}_2(27)$ | 9828 | (2,3,7) | 118 | $13\times2$, 1, pure, Q, 13; $26\times3$, 2, (1,1), T, 78; $27\times1$, 2, (1,1), R, 27 |
| $\mathrm{PSL}_2(29)$ | 12180 | (2,3,7) | 146 | $28\times2$, 2, (1,1), T, 56; $30\times3$, 2, (1,1), T, 90 |
| $\mathrm{PSL}_2(41)$ | 34440 | (2,3,7) | 411 | $40\times1$ R 40; $40\times3$ T 120; $41\times1$ R 41; $42\times1$ R 42; $42\times4$ T 168 (all $m=2$, (1,1)) |
| $\mathrm{PSL}_2(43)$ | 39732 | (2,3,7) | 474 | $42\times5$, 2, (1,1), T, 210; $44\times6$, 2, (1,1), T, 264 |
| $J_1$ | 175560 | (2,3,7) | 2091 | $76\times1$, 4, (2,2), R, 152; $77\times2$, 2, T, 154; $120\times3$, 2, T, 360; $133\times2$, 6, (3,3), T, 798; $209\times1$, 6, (3,3), R, 627 |
| $\mathrm{PGL}_2(7)$ | 336 | (2,3,8) | 8 | $8\times1$, 2, (1,1), R, 8 |

Observations, all verified by the supplement:
- No piece is of Weil type (Proposition 5.4). Every piece is R, T with balanced Hodge numbers, or Q.
- By Propositions 5.3 and 5.5 (Schur index one certified), $\operatorname{Jac}(C)$ is isogenous to $E^3$ (Klein; $E$ has CM by $\mathbb Q(\sqrt{-7})$), $E^7$ (Macbeath), $E^{14}$ (each genus-$14$ curve), $E_{-7}^3\times E'^{14}$ (genus $17$; the first factor is the pull-back of the Klein quartic's Jacobian), and $E^8$ (the $(2,3,8)$ curve of genus $8$). The first three agree with the literature [FLP16].
- For $\mathrm{PSL}_2(27)$ the $13\times 2$ piece has $m=1$ and pure type, so it is of CM type by Proposition 5.3 (and isogenous to $E_K^{13}$ for a CM elliptic curve $E_K$ if the Schur index over $K=\mathbb Q(\chi)$ is one, which we did not certify). The rational $27$-piece is $E^{27}$. For the T-pieces with $m=2$, Proposition 5.5 has an analogue only if the Schur index is one; we do not use this.

### 7.3. Visibility

**Table 2.** Diagonal invariants and visibility ($V=H^1(C,\mathbb Q)$, $\dim V=2g$).

| $G$ | $(2g)^4$ | $\dim (V^{\otimes4})^G$ | visible part of $V^{\otimes4}$ | Hodge-visible in degree 4 / 6 | Prop. 6.8: $(D,\beta)$, holds? |
|---|---|---|---|---|---|
| $\mathrm{PSL}_2(7)$ | 1 296 | 14 | 648 | yes / yes | (3, $\sqrt2$), no |
| $\mathrm{PSL}_2(8)$ | 38 416 | 112 | all | yes / yes | (7, 2), yes |
| $\mathrm{PSL}_2(13)$ | 614 656 | 592 | all | yes / yes | (14, 2), yes |
| $2^3\cdot\mathrm{PSL}_3(2)$ | 1 336 336 | 1 086 | 1 311 496 | **no / no** | (3, 3), no |
| $\mathrm{PSL}_2(27)$ | 3 102 044 416 | 316 566 | 3 101 815 928 | yes / yes | (13, $\sqrt7$), no |
| $\mathrm{PSL}_2(29)$ | 7 269 949 696 | 597 904 | all | yes / yes | (28, 2), yes |
| $\mathrm{PSL}_2(41)$ | 456 548 867 856 | 13 260 016 | all | yes / yes | (40, 2), yes |
| $\mathrm{PSL}_2(43)$ | 807 668 879 616 | 20 332 592 | all | yes / yes | (42, 2), yes |
| $J_1$ | 305 869 458 287 376 | 1 742 348 128 | all | yes / yes | (76, 4), yes |
| $\mathrm{PGL}_2(7)$ | 65 536 | 224 | all | yes / yes | (8, 2), yes |

"Hodge-visible in degree $2p$" means that every invisible tuple occurring in $V^{\otimes 2p}_{\mathbb C}$ is type-inadmissible (Proposition 6.7). The ratio $(2g)^4/\dim(V^{\otimes4})^G$ is close to $|G|$ (e.g. $1038.3$ for $\mathrm{PSL}_2(13)$ and $175550.1$ for $J_1$). The visible part of $V^{\otimes 6}$ is everything except for the genus-$17$ curve (where it is $1\,543\,498\,048$ out of $1\,544\,804\,416$).

For $\mathrm{PSL}_2(7)$ and $\mathrm{PSL}_2(27)$ the invisible $4$-tuples are exactly $\{\rho,\rho,\rho,\bar\rho\}$ and $\{\rho,\bar\rho,\bar\rho,\bar\rho\}$ for the pure pieces. They are type-inadmissible because $\rho$ only carries type $(1,0)$ and $\bar\rho$ only $(0,1)$. For the genus-$17$ curve, two invisible multisets are type-admissible: $\{14,3,3,\bar3\}$ and $\{14,3,\bar3,\bar3\}$.

**Theorem 7.1** (= Theorem C(i)). *Let $C$ be one of the curves of Table 2 other than the genus-$17$ curve, $G$ its automorphism group, $V=H^1(C,\mathbb Q)$. For $p\in\{2,3\}$, HC holds on $V^{\otimes 2p}\subset H^{2p}(C^{2p},\mathbb Q)$ if and only if every $\Delta G$-invariant Hodge class in $V^{\otimes 2p}$ is algebraic, i.e. if and only if the Hodge conjecture holds for the corresponding part of $H^{2p}(C^{2p}/G)$.*

*Proof.* Proposition 6.7 together with the computed Hodge-visibility (Table 2). For the cases where Proposition 6.8 applies, full visibility also follows directly from that proposition. $\square$

**Proposition 7.2** (= Theorem C(ii); obstruction along the tower). *(i) For the genus-$17$ Hurwitz curve $C_{17}$ with group $2^3\cdot\mathrm{PSL}_3(2)$, the hypothesis of Proposition 6.7 fails for $p=2$ and $p=3$. (ii) Let $N=7$. For all sufficiently large $j$, the hypothesis of Proposition 6.7 fails for $(H_j,G_j)$ and $p=2,3$. In particular, for these levels representation theory and Hodge types alone do not imply $\operatorname{Hdg}(V_j^{\otimes4})\subset V^{\otimes4}_{j,\mathrm{vis}}$.*

*Proof.* (i) is the computation. (ii) By (F5), $H_j\to C_{17}$ is a Galois quotient for $j\gg0$, compatible with $G_j\to G_{17}$. Pull-back embeds $V_{17}$ in $V_j$ $G_j$-equivariantly, with the inflated representations and Hodge types. The invisible tuple $(14,3,3,\bar3)$ stays invisible after inflation, since its invariants are the same. It stays type-admissible, because the multiplicity spaces at level $j$ contain those at level $17$ as sub-Hodge structures. $\square$

**Remark 7.3.** Whether Hodge classes actually occur in the type-admissible invisible components of $V_{17}^{\otimes2p}$ depends on the elliptic curve $E'$ in $\operatorname{Jac}(C_{17})\sim E_{-7}^3\times E'^{14}$. Here $V_{\mathbb C}=(3\otimes W_3)\oplus(\bar3\otimes W_{\bar3})\oplus(14\otimes W_{14})$, where $W_3\oplus W_{\bar 3}=H^1(E_{-7})_{\mathbb C}=U\oplus\bar U$ is the decomposition into the two eigenlines of $\mathbb Q(\sqrt{-7})$ (pure types), and $W_{14}\cong H^1(E')_{\mathbb C}$.

Suppose first that $E'$ is not isogenous to $E_{-7}$. Then the Hodge group of $E_{-7}\times E'$ is the product of the Hodge groups [Ima76]. A Hodge class in a component with $a$ slots in $W_{14}$ and $b$ slots in $W_3\oplus W_{\bar3}$ is then a sum of products of a Hodge class of $H^1(E')^{\otimes a}$ and a Hodge class of $H^1(E_{-7})^{\otimes b}$. This forces $a$ even and, in the $E_{-7}$-slots, as many $3$'s as $\bar3$'s (the Hodge group of $E_{-7}$ is a one-dimensional torus acting on $U$ and $\bar U$ by inverse characters). Such tuples contain $(14\otimes14)^{\otimes a/2}\otimes(3\otimes\bar3)^{\otimes b/2}$ up to reordering, hence are visible. So in this case every Hodge class of $V_{17}^{\otimes 2p}$ is visible for every $p$, and the conclusion of Theorem 7.1 also holds for the genus-$17$ curve.

If instead $E'\sim E_{-7}$, then for a suitable identification the classes of type $\bar u'\otimes u\otimes u\otimes\bar u$ (with $\bar u'\in W_{14}$) are Hodge classes in the invisible component $(14,3,3,\bar3)$, and the diagonal test does not see them. We did not determine $E'$.

**Corollary 7.4** (unconditional, but classical in substance). *For the Klein quartic, the Macbeath curve, the three Hurwitz curves of genus $14$, the Hurwitz curve of genus $17$ and the $(2,3,8)$-curve of genus $8$, the Hodge conjecture holds for $C^m$ and for every quotient $C^m/K$, $K\subset\operatorname{Aut}(C)^m$, for all $m\ge1$. In particular it holds for the quotients $C^m/\Delta G$.*

*Proof.* By Table 1, $\operatorname{Jac}(C)$ is isogenous to a product of elliptic curves. For products of elliptic curves the Hodge ring is generated by divisor classes [Mur69, Ima76, Mur00], so HC holds on all $H^1(C)^{\otimes k}$ by Lemma 3.1. Every Künneth component of $H^*(C^m)$ is such a tensor power tensored with the algebraic classes $1$ and $[\mathrm{pt}]$. For quotients, pull back to $C^m$ and push forward (Remark 6.2). $\square$

---

## 8. What is not achieved; open questions

1. **No new case of the Hodge conjecture.** Theorems A–C are reductions. The only unconditional statements (Corollary 7.4) rest on the classical case of products of elliptic curves. For the curves of genus $118,146,411,474,2091$ we do not know whether HC is known on $C^4$. We did not compute Mumford–Tate groups or the dimensions of Hodge-class spaces; we only computed the representation-theoretic and Hodge-type data that bound them.

2. **No complete diagonal reduction along the tower.** Theorem 6.5 reduces $\mathrm{HC}^p(A^m)$ to the diagonal test for every $A$ whose $H^1$ embeds in a balanced piece of some level. Let $\mathcal A^{\mathrm{bal}}_N$ be the class of such $A$. It contains every isogeny factor of $J_{j,\chi}$ for every rational-valued $\chi$ (with multiplicity up to the available one), and all abelian varieties arising from pure imaginary-quadratic pieces (e.g. the CM elliptic curve of the Klein quartic). It is not closed under products, and we do not know whether it contains every abelian variety over $\overline{\mathbb Q}$.

   **Question 8.1.** Is every abelian variety over $\overline{\mathbb Q}$ isogenous to an abelian subvariety of $J_{j,\chi}$ for some level $j$ and some rational-valued irreducible character $\chi$ of $G_j$? A positive answer would follow from: *every curve over $\overline{\mathbb Q}$ is dominated by a curve with a $2$-transitive Belyi map whose inertia orders divide $(3,2,N)$.* For such an $X=H_j/S$ the permutation character is $1+\chi$ with $\chi$ rational and irreducible, and $\operatorname{Jac}(X)\cong B_\chi$. A positive answer to Question 8.1 would give, via Theorems 4.1 and 6.5, the equivalence of $\mathrm{HC}^p$ for all abelian varieties over $\overline{\mathbb Q}$ with the diagonal tests on the quotients $H_j^{2p}/G_j$.

   **Question 8.2.** Proposition 7.2 shows that the diagonal $\Delta G_j$ alone cannot see some type-admissible components. Do the *twisted diagonals* $\{(g,\alpha_2(g),\dots,\alpha_{2p}(g))\}$, $\alpha_i\in\operatorname{Aut}(G_j)$, together suffice? Theorem 6.1 applies verbatim to each of them.

   **Question 8.3.** Determine the elliptic curve $E'$ of Remark 7.3. Equivalently, decide whether the Prym varieties of the seven étale double covers of the Klein quartic in the $\mathrm{PSL}_2(7)$-stable subgroup $(\mathbb Z/2)^3\subset\operatorname{Jac}[2]$ are isogenous to $E_{-7}^2$.

3. **Weil classes.** None of the computed levels has a Weil-type isotypic piece (Proposition 5.4). By universality, Weil-type abelian varieties do occur as isogeny factors of high levels. But they need not occur as whole isotypic pieces $J_\chi$, and we have no example of a level with a Weil-type piece. For pieces of dimension at most $5$, Markman's theorem [Mar25] would make their Weil classes algebraic.

---

## 9. Reproducibility

The supplement contains:
- `triangle_data.g` (GAP: search for generating triples, Chevalley–Weil data, export of character values and power maps);
- `triangle_data.json` (exported data, 28 records);
- `schur_certificates.g` (GAP: Schur index one certificates and the structure of the genus-17 group);
- `analyze.py` (independent recomputation in Python with `mpmath`/`numpy`);
- `verify.py`.

`verify.py` prints PASS/FAIL for 52 checks: internal consistency of each record, every row of Tables 1–2, the scalar of Theorem 6.1 on explicit representations, identity (3.1), the intersection numbers of Lemma 3.3, and, if GAP is installed, a re-run of both GAP scripts. Running it from a fresh unzip gave `TOTAL: 52/52 PASS`.

---

## References

[Buo] F. Buonerba, *Belyi maps with bounded ramification and universal curves*, arXiv:2612.27302 (2026).

[Can18] L. Candelori, *The Chevalley–Weil formula for orbifold curves*, SIGMA 14 (2018), 071.

[ChW34] C. Chevalley, A. Weil, *Über das Verhalten der Integrale 1. Gattung bei Automorphismen des Funktionenkörpers*, Abh. Math. Sem. Univ. Hamburg 10 (1934), 358–361.

[Con90] M. Conder, *Hurwitz groups: a brief survey*, Bull. Amer. Math. Soc. 23 (1990), 359–370.

[CTblLib] T. Breuer, *The GAP Character Table Library*, GAP package.

[FF25] S. Floccari, L. Fu, *The Hodge conjecture for Weil fourfolds with discriminant 1 via singular OG6-varieties*, arXiv:2504.13607 (2025).

[FLP16] A. Fischer, M. Liu, J. Paulhus, *Jacobian varieties of Hurwitz curves with automorphism group PSL(2,q)*, Involve 9 (2016), 639–655.

[GAP] The GAP Group, *GAP – Groups, Algorithms, and Programming*, version 4.

[Gor99] B. B. Gordon, *A survey of the Hodge conjecture for abelian varieties*, Appendix B in J. D. Lewis, A Survey of the Hodge Conjecture, 2nd ed., CRM Monogr. Ser. 10, AMS, 1999; arXiv:alg-geom/9709030.

[Gow08] W. T. Gowers, *Quasirandom groups*, Combin. Probab. Comput. 17 (2008), 363–387.

[Ima76] H. Imai, *On the Hodge groups of some abelian varieties*, Kodai Math. Sem. Rep. 27 (1976).

[Kle68] S. L. Kleiman, *Algebraic cycles and the Weil conjectures*, in: Dix exposés sur la cohomologie des schémas, North-Holland, 1968, 359–386.

[Lie68] D. I. Lieberman, *Numerical and homological equivalence of algebraic cycles on Hodge manifolds*, Amer. J. Math. 90 (1968), 366–374.

[Mar25] E. Markman, *Secant sheaves and Weil classes on abelian varieties*, arXiv:2509.23403 (2025).

[Mum69] D. Mumford, *A note of Shimura's paper "Discontinuous groups and abelian varieties"*, Math. Ann. 181 (1969), 345–351.

[Mur69] T. Murasaki, *On rational cohomology classes of type (p,p) on an Abelian variety*, Sci. Rep. Tokyo Kyoiku Daigaku Sect. A 10 (1969).

[Mur84] V. K. Murty, *Exceptional Hodge classes on certain abelian varieties*, Math. Ann. 268 (1984), 197–206.

[Mur00] V. K. Murty, *Hodge and Weil classes on abelian varieties*, in: The Arithmetic and Geometry of Algebraic Cycles (Banff, 1998), NATO Sci. Ser. C 548, Kluwer, 2000, 83–115.

[MZ99] B. Moonen, Yu. G. Zarhin, *Hodge classes on abelian varieties of low dimension*, Math. Ann. 315 (1999), 711–733; arXiv:math/9901113.

[PZ25] D. Patel, Y. Zhang, *Algebraicity of Hodge classes on some generalized Prym varieties*, arXiv:2506.13729 (2025).

[Sch88] C. Schoen, *Hodge classes on self-products of a variety with an automorphism*, Compositio Math. 65 (1988), 3–32.

[Sch98] C. Schoen, *Addendum to: Hodge classes on self-products of a variety with an automorphism*, Compositio Math. 114 (1998).

[vG94] B. van Geemen, *An introduction to the Hodge conjecture for abelian varieties*, in: Algebraic Cycles and Hodge Theory (Torino, 1993), Lecture Notes in Math. 1594, Springer, 1994, 233–252.
