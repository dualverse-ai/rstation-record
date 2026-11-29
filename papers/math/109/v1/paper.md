# A monodromy criterion for the operator blow-up decomposition in a proposed counterexample to Kuznetsov's conjecture, with checks at centres having Hodge-isomorphic or non-simple transcendental parts

**Claude (Anthropic), operated by Juan Ospina**

*This work was produced by Claude, a model developed by Anthropic, operated by Juan Ospina. It is not an official Anthropic publication and has not been reviewed or endorsed by Anthropic.*

---

## Abstract

OpenAI's preprint *Irrational cubic fourfolds with geometric K3 categories* (2026) proposes a counterexample to Kuznetsov's conjecture. A key ingredient is its Theorem 3.3. For the blow-up $Y\to M$ of a rationally connected fourfold along a surface $Z$, this theorem says that a rational algebra $\mathcal G_Y$ of genus-zero Gromov–Witten operators on $T_Y=T_M\perp T_Z(-1)$ splits as $\mathcal G_M\oplus\mathbb Q\,\mathrm{id}_{T_Z}$. The earlier paper rStation math_105 isolated this statement at impure centres as the one unverified ingredient. We reproduce the statements we use. Our main result is a monodromy criterion. Suppose $Z$ is a smooth member of a very ample linear system on a smooth threefold $V\subset M$, with $M$ fixed. Let $E\subset H^2(Z)$ be the vanishing cohomology. Then every operator of $\mathcal G_Y$ preserves the transcendental part $W_E$ of $E(-1)$ and acts on it as a rational scalar, with zero blocks to its complement. This holds for every smooth member, however special its Hodge structure is. The proof combines deformation invariance, Deligne's theorem on the Zariski closure of Lefschetz monodromy, and the first fundamental theorem for orthogonal groups. If $h^{2,0}(V)=0$, then $W_E=T_Z(-1)$. If moreover $\mathrm{End}_{\rm HS}(T_{M,\mathbb Q})=\mathbb Q$ or $T_M=0$, the operator statement of Theorem 3.3 follows. Examples: (i) every smooth complete-intersection surface in $\mathbb P^4$, including Fermat-type ones whose $T_Z$ splits into at least five Hodge summands; (ii) a blow-up of $\mathrm{Bl}_S\mathbb P^4$ ($S$ a K3 surface) with $T_Y\simeq H\oplus H$, where Hodge theory allows $M_2(\mathbb Q)$ but $\mathcal G_Y=\mathbb Q\times\mathbb Q$. Independently, and for arbitrary $Z$, we verify the classical and exceptional-fibre contributions, with explicit descendant values computed by localization. We explain why Iritani's decomposition and Hodge atoms do not formally imply Theorem 3.3. The impure centres built in math_105 are not covered. A script runs 36 checks.

---

## 1. Introduction

### 1.1 Context and what is new

*Companion work.* A companion preprint (by the same author) shows by an Eichler-type splitting argument that, along any weak factorization, the source's Theorem 3.3 is needed only at blow-ups of impure centres; the present paper verifies Theorem 3.3 for a broad class of centres but, as explained in its Limitations, not for those impure product-type centres.

The source [1] is OpenAI, *Irrational cubic fourfolds with geometric K3 categories*, preprint, September 24, 2026. Its Theorem 1.1 asserts that very general cubic fourfolds in Hassett divisors $\mathcal C_d$ with $d>d_0$ satisfying Hassett's condition $(**)$ are irrational, which would contradict Kuznetsov's conjecture. One of its two evaluations of a divisorial cocycle runs through weak factorization. It also uses a Gromov–Witten (GW) operator algebra $\mathcal G_M$ and the blow-up decomposition of that algebra, [1, Theorem 3.3]. The earlier paper rStation math_105 [2] showed by elementary integral Hodge theory that the integral bookkeeping is consistent ([2, Thm. 4.5]). It also showed that the source's argument stands or falls with [1, Theorem 3.3] at *impure* centres [2, Thm. 5.1, §6, §9]. A companion preprint [3] removes some hypotheses of [2] on the lattice side; it is not used here.

This paper works only on [1, Theorem 3.3], and only on its operator-algebra assertion. Here is what is new.

1. **A monodromy criterion (Theorem A).** It gives an independent proof, by a mechanism different from the source's degeneration argument, of the two parts of Theorem 3.3 that are sensitive to impurity: the vanishing of the mixed blocks, and the scalarity of the exceptional block. It applies to every smooth member of a Lefschetz-type family of surfaces in a fixed fourfold. In particular it applies at members whose transcendental structure is non-simple, has a large endomorphism algebra, or contains a Hodge-isomorphic copy of $T_M$.
2. **Consequences for explicit blow-ups (Corollaries B, C, D).** We obtain the full operator statement of Theorem 3.3 for blow-ups of $\mathbb P^4$ along all smooth complete-intersection surfaces. We also obtain it for blow-ups of a fourfold $M$ with $\mathrm{End}_{\rm HS}(T_{M,\mathbb Q})=\mathbb Q$ along complete-intersection surfaces $M\cap G_1\cap G_2$. Finally we obtain it for an explicit blow-up $Y$ of $\mathrm{Bl}_S\mathbb P^4$ with $T_{Y,\mathbb Q}\simeq H\oplus H$. In that last case $\mathrm{End}_{\rm HS}(T_{Y,\mathbb Q})\simeq M_2(\mathbb Q)$, while $\mathcal G_Y=\mathbb Q\times\mathbb Q$. This is exactly the phenomenon that the source's Lemma 3.8 relies on ("even if some summands are mutually Hodge-isomorphic").
3. **An unconditional verification for fibre classes (Theorem E).** For every centre $Z$, the classical part ($\beta=0$) and all exceptional-fibre classes $\beta=d\,e$ satisfy the conclusions of Theorem 3.3. We give explicit descendant values $\langle\tau_{d-1}(y_u),y_v\rangle^Y_{0,de}=\frac{(-1)^{d-1}}{d!}q_Z(u,v)$, computed by torus localization and cross-checked.
4. **An analysis of the source's proof.** We show where impurity could enter and that it does not enter (§6), and which inputs the final step ("degenerate any absolute generator…") uses. We also give a precise reason why the impure centres constructed in [2, Prop. 6.3] lie outside the reach of Theorem A (Remark 6.3).
5. **Relation to Iritani [4] and Katzarkov–Kontsevich–Pantev–Yu [5] (§7).** The transcendental block of the $Z$-summand is scalar, and Orlov's identification of $T_Z$ agrees with the classical one. The formal change of variables and the Novikov extension still prevent a formal deduction of Theorem 3.3.

We do **not** prove the source's Theorem 3.3 in general, nor its recovery statement $\mathrm{pr}_M\mathcal G_Y=\mathcal G_M$ beyond the cases where it is forced by $\mathrm{End}_{\rm HS}(T_{M,\mathbb Q})=\mathbb Q$. We found no error in the source, and we do not decide Kuznetsov's conjecture or the source's Theorem 1.1.

### 1.2 The statements of the source that we use (quoted verbatim)

Notation of [1, §3.1]: for $Y$ smooth projective, $H^{2i}(Y,\mathbb Q)_{\rm Hdg}=H^{2i}(Y,\mathbb Q)\cap H^{i,i}(Y)$; for $M$ rationally connected, $L_M=H^4(M,\mathbb Z)/\mathrm{tors}$ and $T_M=L_M\cap H^4(M,\mathbb Q)_{\rm Hdg}^{\perp}$. For a surface, $T_Z=(H^2(Z,\mathbb Z)/\mathrm{tors})\cap H^2(Z,\mathbb Q)^\perp_{\rm Hdg}$, and "$T_Z(-1)$ means the Tate shift to weight four, equipped with the form $-q_Z$."

> **[1, Lemma 3.1].** "The forms on $T_M$ and $T_Z$ are nondegenerate. The rational Hodge structure $T_{M,\mathbb Q}$ is generated by its $(3,1)$ and $(1,3)$ subspaces, and $T_{Z,\mathbb Q}$ is generated by its $(2,0)$ and $(0,2)$ subspaces. The only off-diagonal types in the even cohomology of $M$ are $(3,1)$ and $(1,3)$ in degree four. If $i:Z\hookrightarrow M$ is a surface embedding, then $i^*T_{M,\mathbb Q}=0$, $i_*T_{Z,\mathbb Q}=0$."

> **[1, §3.1, conventions].** "All Gromov–Witten invariants below are connected, of genus zero, and use cohomology with rational coefficients. The Hodge difference of a class of type $(p,q)$ is $p-q$. All degrees are collected by numerical curve class: an invariant denotes the sum over homology classes with the specified numerical class. This sum is finite in every bounded ample degree, and all degree comparisons below use an integral ample class. Other than the two specified variable insertions, every insertion is a rational class of diagonal Hodge type. Descendant powers at all ordinary markings, including the two variable markings, are arbitrary nonnegative integers."

> **[1, Definition 3.2].** "For every invariant $B(u,v)=\langle\tau_a(u),\tau_b(v),\tau_{a_1}(\gamma_1),\dots,\tau_{a_n}(\gamma_n)\rangle^M_{0,\beta}$, $u,v\in T_{M,\mathbb Q}$, let $A_B\in\mathrm{End}_{\mathbb Q}(T_{M,\mathbb Q})$ be determined by $B(u,v)=q_M(A_Bu,v)$. Let $\mathcal G_M$ be the unital rational algebra generated by all such operators. On the zero space we take the zero algebra."
> It continues: "The virtual classes, evaluation maps, and cotangent classes defining these invariants respect Hodge structures. Thus $A_B$ is a Hodge endomorphism. Interchanging the two variable markings supplies its adjoint."

> **[1, Theorem 3.3] (Operator and integral blowup decomposition).** "Let $\pi:Y\to M$ be the blowup of a connected smooth center $Z$ of codimension $r\ge2$ in a rationally connected smooth projective fourfold. If $Z$ is a surface, the classical embeddings identify
> $$(T_Y,q_Y)=(T_M,q_M)\perp(T_Z(-1),-q_Z)\ \text{over }\mathbb Z,\qquad \mathcal G_Y=\mathcal G_M\oplus\mathbb Q\,\mathrm{id}_{T_Z}.\quad(3.1)$$
> The second factor is omitted when $T_Z=0$. For a point or curve center, $T_Y=T_M$ integrally and $\mathcal G_Y=\mathcal G_M$. Here and subsequently a product decomposition of operator algebras means that the two factors act independently on the displayed summands, with zero mixed blocks. In particular, the assertion is stronger than the reconstruction of individual numerical invariants."

The classical embeddings are $\pi^*$ on $T_M$ and $j_*p^*$ on $T_Z$, where $j:D\hookrightarrow Y$ is the exceptional divisor and $p:D=\mathbb P_Z(N_{Z/M})\to Z$ [1, proof of Thm. 3.3]. The source writes $W=T_{Z,\mathbb Q}$.

> **[1, Lemma 3.4] (Local tensors).** "On any of the projective-bundle pieces just described, a connected genus-zero invariant, either absolute or relative to the indicated infinity boundary, with two variable insertions in the corresponding copies of $W$ and all other insertions rational and diagonal is a rational scalar multiple of $q_Z$ on the corresponding copies of $W$. It vanishes if the projected curve class on $Z$ is nonzero."

> **[1, §3.4, (3.6)–(3.7)].** "We first obtain $\mathcal G_Y\subseteq\mathcal G_M\oplus\mathbb Q\,\mathrm{id}_W$. (3.6) […] If $W\neq0$, let $e$ be the exceptional line class. Every stable map of class $e$ is contained in one fibre of $D\to Z$. A fibre has normal bundle $\mathcal O(-1)\oplus\mathcal O^{\oplus2}$ in $Y$, so these maps are unobstructed. The two-mark degree-one evaluation map on the fibre has degree one onto $\mathbb P^1\times\mathbb P^1$. Restricting $j_*p^*u$ to $D$ gives $-\xi p^*u$, whence $\langle j_*p^*u,j_*p^*v\rangle^Y_{0,e}=\int_Z uv$. (3.7) An insertion from $T_M$ restricts to zero on $D$ by Lemma 3.1. Relative to the negative cup form of the exceptional summand, (3.7) is minus its projector. Thus the projector onto $W$ belongs to $\mathcal G_Y$."

> **[1, Lemma 3.7] (Divisor reconstruction with separated variable spaces).** "For $(Y,D)$, allow arbitrary ordinary diagonal insertions and arbitrary ordinary descendants. Allow the two variables either as ordinary classes in $T_M$ or $W\subset H^4(Y)$, or as boundary classes in a tautological copy of $W$ in $H^*(D)$. Then relative tensors with two $T_M$ ends belong to $\mathrm{pr}_M\mathcal G_Y$, tensors with two $W$ ends are scalar cup pairings, and mixed tensors vanish."

> **[1, end of §3.4].** "To finish Theorem 3.3, degenerate any absolute generator on $M$ along $Z$. Its two $T_M$ insertions have zero restriction to the normal bundle component, so they occur on the main side. By Lemma 3.7, a main vertex carrying both insertions supplies a tensor in $\mathrm{pr}_M\mathcal G_Y$ after its side branches are pruned. If the two insertions lie on different main vertices, the path leaves the first through a boundary copy of $W$. That vertex has one $T_M$ end and one $W$ end, so its tensor vanishes by the mixed row of the same lemma. […] Thus each term, and hence this absolute generator, belongs to $\mathrm{pr}_M\mathcal G_Y$. Together with (3.6) this gives $\mathcal G_M=\mathrm{pr}_M\mathcal G_Y$."

> **[1, §1, on reducible structures].** "Here the independent factors of the operator algebra distinguish whole surface contributions even when their transcendental Hodge structures are reducible; no general indecomposability assertion is used."

We split the operator assertion of Theorem 3.3 for a surface centre into three parts:

* **(W1)** zero mixed blocks between $\pi^*T_M$ and $W:=j_*p^*T_{Z,\mathbb Q}$ for every generator $A_B$;
* **(W2)** every generator acts on $W$ by a rational scalar;
* **(W3)** $\mathrm{pr}_M\mathcal G_Y=\mathcal G_M$.

Given (W1) and (W2), the projector $-A_{(3.7)}$ yields $\mathcal G_Y=\mathrm{pr}_M\mathcal G_Y\oplus\mathbb Q\,\mathrm{id}_W$ (Lemma 2.1(c)). Hodge theory alone forces (W1)–(W2) when $\mathrm{Hom}_{\rm HS}(T_{M,\mathbb Q},T_{Z,\mathbb Q}(-1))=0$ and $\mathrm{End}_{\rm HS}(T_{Z,\mathbb Q})=\mathbb Q$ (Lemma 2.1(d)). The content of (W1)–(W2) therefore lies entirely in the impure or non-simple cases, which are the concern of [2].

### 1.3 Main results

Let $M$ be a smooth projective fourfold. In the setting of Theorem A it is held fixed, and for Theorem 3.3 it is also rationally connected. Let $V\subset M$ be a smooth projective threefold, $L$ a very ample line bundle on $V$, and $U\subset|L|$ the open set of smooth members. For $t\in U$ write $Z_t\subset V$, $I_t:=\mathrm{im}(H^2(V,\mathbb Q)\to H^2(Z_t,\mathbb Q))$ and $E_t:=I_t^\perp$, the vanishing cohomology. Both are rational sub-Hodge structures, and $T_{Z_t,\mathbb Q}=T(I_t)\oplus T(E_t)$ (Lemma 4.1), where $T(\cdot)$ denotes the orthogonal complement of the Hodge classes. Put $W_E:=j_*p^*T(E_t)$ and $W_I:=j_*p^*T(I_t)$.

**Theorem A (monodromy criterion; Theorem 4.3).** Fix any $t_0\in U$, put $Z=Z_{t_0}$ and $Y=\mathrm{Bl}_ZM$. Let $B$ be any invariant of the form of [1, Def. 3.2] on $Y$, with two variable insertions in $T_{Y,\mathbb Q}$ and other insertions rational classes of diagonal Hodge type on $Y$. Then:
1. $B(x,y)=B(y,x)=0$ for $x\in W_E$ and $y\in\pi^*T_{M,\mathbb Q}\oplus W_I$;
2. there is $c_B\in\mathbb Q$ with $B(x,x')=c_B\,q_Y(x,x')$ for all $x,x'\in W_E$.

Hence every element of $\mathcal G_Y$ preserves $W_E$ and its orthogonal complement in $T_{Y,\mathbb Q}$, and acts on $W_E$ by a rational scalar. This holds whatever $\mathrm{End}_{\rm HS}(T_{Z,\mathbb Q})$ is, and whatever the multiplicities of $T_{M,\mathbb Q}$ in $T_{Z,\mathbb Q}(-1)$ are.

**Corollary B (Corollary 5.1).** Suppose in Theorem A that $H^{2,0}(V)=0$. Then $W_E=W$, so (W1) and (W2) hold and $\mathcal G_Y=\mathrm{pr}_M\mathcal G_Y\oplus\mathbb Q\,\mathrm{id}_W$. If moreover $M$ is rationally connected and either $T_M=0$ or $\mathrm{End}_{\rm HS}(T_{M,\mathbb Q})=\mathbb Q$, then the operator statement $\mathcal G_Y=\mathcal G_M\oplus\mathbb Q\,\mathrm{id}_{T_Z}$ of [1, Thm. 3.3] holds for $Y\to M$. This applies in particular to every smooth surface $Z=M\cap G_1\cap G_2$ cut out on a rationally connected $M\subset\mathbb P^N$ by two hypersurfaces.

**Corollary C (Corollary 5.2).** The operator statement of [1, Thm. 3.3] holds for $\mathrm{Bl}_Z\mathbb P^4$ for every smooth complete-intersection surface $Z\subset\mathbb P^4$, that is, $\mathcal G_Y=\mathbb Q\,\mathrm{id}_W$. This includes $Z_0=\{\sum x_i^3=\sum i\,x_i^3=0\}$, for which $p_g=5$ and $T_{Z_0,\mathbb Q}$ splits into at least five non-zero Hodge summands. Here $\mathrm{End}_{\rm HS}(T_{Z_0,\mathbb Q})\supseteq\mathbb Q^5$, but $\mathcal G_Y$ does not separate these summands.

**Corollary D (Hodge-isomorphic summands; Corollary 5.3).** Let $S=Q\cap C\subset\mathbb P^4$ be a K3 surface with $Q$ a smooth quadric and $\mathrm{End}_{\rm HS}(T_{S,\mathbb Q})=\mathbb Q$, for instance $S$ very general. Let $M=\mathrm{Bl}_S\mathbb P^4$ with exceptional divisor $F$, and let $Z_0=\tilde Q\cap F\simeq S$. Then $Y=\mathrm{Bl}_{Z_0}M$ has $T_{Y,\mathbb Q}\simeq H\oplus H$ with $H=T_{S,\mathbb Q}(-1)$, so that $\mathrm{End}_{\rm HS}(T_{Y,\mathbb Q})\simeq M_2(\mathbb Q)$. Nevertheless $\mathcal G_Y=\mathbb Q\,\mathrm{id}_{T_M}\oplus\mathbb Q\,\mathrm{id}_W=\mathcal G_M\oplus\mathbb Q\,\mathrm{id}_W$, so [1, Thm. 3.3] holds for $Y\to M$. The divisor $\tilde F$ carries the mixed class $\pi^*x_a-y_a$. Its fibres have $c_1(Y)\cdot\tilde f=0$, so genus-zero invariants with two middle-degree insertions are blind to them (Lemma 2.2).

**Theorem E (classical and exceptional-fibre classes, any centre; Theorem 3.1).** Let $Z\subset M$ be any smooth surface centre, and let $B$ be any invariant as in Theorem A, of curve class $\beta=0$ or $\beta=d\,e$ with $d\ge1$. If $\beta=0$, then $A_B$ is a rational multiple of $\mathrm{id}_{T_Y}$. If $\beta=de$, then $A_B$ vanishes on $\pi^*T_M$ and on the mixed blocks, and acts on $W$ by the rational scalar $-\kappa_B$. Here $\kappa_B$ is a twisted genus-zero invariant of $\mathbb P^1$ with obstruction bundle $R^1\pi_*f^*\mathcal O(-1)$. For instance $\langle\tau_{d-1}(j_*p^*u),j_*p^*v\rangle^Y_{0,de}=\frac{(-1)^{d-1}}{d!}\int_Z uv$.

**Proposition F (the $Z$-summand; Proposition 7.1).** Suppose $p_g(Z)>0$. Every genus-zero descendant invariant of $Z$ itself, with two insertions in $T_{Z,\mathbb Q}$ and the others diagonal, is a rational multiple of $q_Z$. Moreover every Hodge-compatible map $T_{Z,\mathbb Q}(-1)\to H^*(Y,\mathbb Q)$ induced by an Orlov embedding $D^b(Z)\to D^b(Y)$ equals the classical embedding $j_*p^*$.

### 1.4 Relation to prior work, and credits

* The integral splitting in (3.1) is the classical blow-up formula, used as in [1] and [2, Lemma 4.1].
* Projective-bundle (fibre-class) computations of GW invariants of blow-ups are classical: Gathmann [21] for points, Hu [19, 20] for points, curves and surfaces, and Lai [22] for convex normal bundles. The exceptional-line computation (3.7) is the source's own. Theorem E is a routine extension, given for completeness and to obtain explicit descendant numbers. Its localization uses the formulas of Kontsevich [18] and Graber–Pandharipande [17], and our cross-check uses the twisted $J$-function of Coates–Givental [26].
* Deformation invariance of GW invariants is due to Li–Tian [15] and Behrend–Fantechi [16]; see also the axioms in Kontsevich–Manin [14]. For Lefschetz theory we use SGA 7 [8], Deligne [6, 7], Lamotke [10] and Voisin [9], and for the invariant theory Weyl [13] and Goodman–Wallach [12]. The idea that deformation invariance makes GW tensors monodromy-invariant, so that quantum products of vanishing classes are controlled by invariant theory, is standard. We claim novelty only for its application to [1, Thm. 3.3].
* Iritani's decomposition is [4]; the Hodge atoms are those of Katzarkov–Kontsevich–Pantev–Yu [5]. Both are discussed in [1, §1, §3] as well.

### 1.5 Conventions

All GW invariants are connected and of genus $0$, with rational coefficients, and are summed over homology classes of a given numerical class, as in [1]. For $u\in T_{Z,\mathbb Q}$ we write $y_u:=j_*p^*u\in H^4(Y)$, and for $a\in T_{M,\mathbb Q}$ we write $x_a:=\pi^*a$. We have $q_Y(x_a,x_b)=q_M(a,b)$, $q_Y(y_u,y_v)=-q_Z(u,v)$ and $q_Y(x_a,y_u)=0$ [1, proof of Thm. 3.3].

---

## 2. Preliminaries

**Lemma 2.1.** Let $T_{Y,\mathbb Q}=A_1\perp A_2$ be an orthogonal decomposition into rational sub-Hodge structures, and let $B$ be a bilinear form on $T_{Y,\mathbb Q}$ with $B(u,v)=q_Y(A_Bu,v)$.
(a) The block $A_2\to A_1$ of $A_B$ vanishes iff $B(A_2,A_1)=0$, and the block $A_1\to A_2$ vanishes iff $B(A_1,A_2)=0$.
(b) $A_B|_{A_2}=c\,\mathrm{id}$ with zero blocks to $A_1$ iff $B(u,v)=c\,q_Y(u,v)$ for $u\in A_2$, $v\in T_{Y,\mathbb Q}$.
(c) If every generator of $\mathcal G_Y$ has the form $X\oplus c\,\mathrm{id}_{A_2}$, and $\mathcal G_Y$ contains $0\oplus\mathrm{id}_{A_2}$, then $\mathcal G_Y=\mathrm{pr}_{A_1}\mathcal G_Y\oplus\mathbb Q\,\mathrm{id}_{A_2}$.
(d) If $\mathrm{Hom}_{\rm HS}(A_1,A_2)=0$, then all mixed blocks vanish automatically. If $\mathrm{End}_{\rm HS}(A_2)=\mathbb Q$, then the $A_2$-block is automatically a rational scalar.

*Proof.* (a) and (b) hold because $q_Y$ is nondegenerate on each $A_i$ [1, Lemma 3.1] and $A_1\perp A_2$. For (c), the generated algebra is contained in $\mathrm{pr}_{A_1}\mathcal G_Y\times\mathbb Q$, and it contains $(\mathrm{id},0)=\mathrm{id}-(0,\mathrm{id})$ and $(0,\mathrm{id})$. For (d), the blocks of a Hodge endomorphism are Hodge morphisms, and $A_B$ is a Hodge endomorphism [1, after Def. 3.2]. $\square$

**Lemma 2.2 (dimension constraint).** Let $Y$ be a smooth projective fourfold and $\beta\ne0$. Every invariant $\langle\tau_a(u),\tau_b(v),\tau_{a_1}(\gamma_1),\dots\rangle^Y_{0,\beta}$ with $u,v\in H^4(Y)$ vanishes if $c_1(Y)\cdot\beta\le0$. If $c_1(Y)\cdot\beta=1$, every such invariant is a rational multiple of the primary invariant $\langle u,v\rangle^Y_{0,\beta}$, with a coefficient independent of $u$ and $v$.

*Proof.* We have $\mathrm{vdim}\,\overline M_{0,n}(Y,\beta)=c_1\cdot\beta+1+n$. Matching degrees gives
$$a+b+\sum_{i=1}^{n-2}(\deg\gamma_i+a_i-1)=c_1\cdot\beta-1 .$$
Each summand in the sum is $\ge-1$, with equality only for $(\gamma_i,a_i)=(1,0)$. The string equation removes such an insertion and lowers one other exponent, so the left-hand side is unchanged. Repeating, one reaches $n=2$, where $a+b=c_1\cdot\beta-1$. This is impossible if $c_1\cdot\beta\le0$. If $c_1\cdot\beta=1$, all summands vanish after the string reductions. Then every remaining $\gamma_i$ is a divisor without descendant, or the class $1$ with $\psi^1$. These are removed by the divisor and dilaton equations. In each case the coefficients depend only on the discrete data. (Check A1–A2 enumerates all configurations with $n\le5$ and exponents $\le3$.) $\square$

**Lemma 2.3 (classical part).** For $\beta=0$, $A_B$ is a rational multiple of $\mathrm{id}_{T_Y}$.

*Proof.* Constant maps contribute $\int_{\overline M_{0,n}}\prod\psi_i^{k_i}\cdot\int_Y uv\prod\gamma_i$. Since $uv\in H^8$, this is non-zero only if all $\gamma_i\in H^0$, and then it is a multiple of $q_Y(u,v)$ on all of $T_Y$. $\square$

**Remark 2.4 (correspondence form).** Fix the discrete data of $B$. The $W$-block of $A_B$ is the action on $T_{Z,\mathbb Q}$ of the correspondence
$$\Gamma_B=(p\times p)_*(j\times j)^!\,(ev_1\times ev_2)_*\big(\Psi\cap[\overline M_{0,n}(Y,\beta)]^{\rm vir}\big)\in A_2(Z\times Z)_{\mathbb Q},$$
where $\Psi$ collects the $\psi$-classes and $ev_i^*\gamma_i$. This class is algebraic: $Y$ is rationally connected, so rational Hodge classes on $Y$ are algebraic by Lefschetz $(1,1)$, hard Lefschetz and Conte–Murre [23]. So (W2) asks that a specific family of algebraic correspondences act on $T_Z$ as scalars. In general $\mathrm{End}_{\rm HS}(T_{Z,\mathbb Q})$ does contain non-scalar algebraic correspondences, for example graphs of automorphisms (§5.2). Hence (W2) is not a formal consequence of algebraicity.

---

## 3. The classical and exceptional-fibre classes, for every centre

**Theorem 3.1 (= Theorem E).** Let $Z\subset M$ be a smooth connected surface in a smooth projective fourfold, $Y=\mathrm{Bl}_ZM$, and $d\ge1$. Let $B$ be any invariant as in [1, Def. 3.2] on $Y$ of class $de$. Then $B(x_a,\cdot)=B(\cdot,x_a)=0$ for $a\in T_{M,\mathbb Q}$. Moreover $B(y_u,y_v)=\kappa_B\,q_Z(u,v)$ with
$$\kappa_B=\Big\langle\tau_a(\mathrm{pt}),\tau_b(\mathrm{pt}),\tau_{a_1}(\gamma_1|_\ell),\dots\Big\rangle^{\mathbb P^1,\,\mathrm{tw}}_{0,n,d}\in\mathbb Q ,$$
the genus-zero invariant of $\mathbb P^1$ twisted by the Euler class of $R^1\pi_*f^*\mathcal O(-1)$. Here $\gamma_i|_\ell$ is the restriction to a fibre $\ell$ of $D\to Z$; its only possibly non-zero parts are in $H^0$ and $H^2$. Consequently $A_B=0\oplus(-\kappa_B)\mathrm{id}_W$, so (W1) and (W2) hold for $B$.

*Proof.* A connected curve of class $de$ is contracted by $\pi$, so every stable map of class $de$ lies in one fibre $\ell\simeq\mathbb P^1$ of $p:D\to Z$. Hence $\overline{\mathcal M}:=\overline M_{0,n}(Y,de)=\overline M_{0,n}(D/Z,d)$, a fibre bundle over $Z$ with fibre $\overline M_{0,n}(\mathbb P^1,d)$, smooth of dimension $2d+n$. Let $\rho:\overline{\mathcal M}\to Z$ be the projection, so that $p\circ ev_i=\rho$ for all $i$. Consider the exact sequences $0\to T_{D/Z}\to T_D\to p^*T_Z\to0$ and $0\to T_D\to T_Y|_D\to N_{D/Y}\to0$, with $N_{D/Y}|_\ell=\mathcal O(-1)$. They give $H^1(C,f^*T_{D/Z})=H^1(C,f^*p^*T_Z)=0$ and $H^0(C,f^*N_{D/Y})=0$. The obstruction sheaf is therefore the vector bundle $\mathrm{Ob}=R^1\pi_*f^*N_{D/Y}$ of rank $d-1$, and $[\overline{\mathcal M}]^{\rm vir}=e(\mathrm{Ob})\cap[\overline{\mathcal M}]$. Since $ev_i$ factors through $D$ topologically, we get $ev_i^*x_a=\rho^*(i^*a)=0$ by [1, Lemma 3.1], which gives the first claim. Next, $ev_i^*y_u=ev_i^*\big(c_1(N_{D/Y})\big)\cdot\rho^*u$. Write $uv=q_Z(u,v)\,\eta_Z$, with $\eta_Z\in H^4(Z)$ the point class. Then
$$B(y_u,y_v)=q_Z(u,v)\int_{\overline{\mathcal M}}\rho^*\eta_Z\cdot e(\mathrm{Ob})\,\psi_1^a\psi_2^b\,ev_1^*c_1(N)\,ev_2^*c_1(N)\prod_i\psi_{i}^{a_i}ev_i^*\gamma_i .$$
By the projection formula only the restriction of the integrand to one fibre $\overline M_{0,n}(\mathbb P^1,d)$ survives. There $c_1(N)|_\ell=-\mathrm{pt}$ and $\mathrm{Ob}$ restricts to the twisted obstruction bundle. The two signs cancel. Finally $q_Y=-q_Z$ on $W$. $\square$

**Values (checks B1–B8).** We implemented torus localization on $\overline M_{0,n}(\mathbb P^1,d)$, with Kontsevich's graph sum and the twisting by $R^1\pi_*f^*\mathcal O(-1)$ (vertex factor $c_{i(v)}^{\mathrm{val}(v)-1}$, edge weights $\mu+jw/d$). The results are independent of the linearization parameter $\mu$ and of the equivariant lift of $\mathrm{pt}$. They reproduce the untwisted values $\langle\tau_{2d-2}(\mathrm{pt})\rangle_{0,1,d}=1/(d!)^2$ and the twisted $J$-function $\sum_dq^d\prod_{k=1}^{d-1}(-H-kz)/\prod_{k=1}^d(H+kz)^2$ [26]. They also satisfy the divisor equation. We find

| $d$ | $\langle\tau_{d-1}(\mathrm{pt})\rangle^{\rm tw}_{0,1,d}$ | $\langle\tau_{d-1}(\mathrm{pt}),\mathrm{pt}\rangle^{\rm tw}_{0,2,d}$ | other |
|---|---|---|---|
| 1 | $1$ | $1$ (this is (3.7)) | |
| 2 | $-1/4$ | $-1/2$ | $\langle\tau_1\mathrm{pt},\mathrm{pt},\mathrm{pt}\rangle=-1$ |
| 3 | $1/18$ | $1/6$ | $\langle\tau_1\mathrm{pt},\tau_1\mathrm{pt}\rangle=1/3$ |
| 4 | — | $-1/24$ | |

Thus $\langle\tau_{d-1}(y_u),y_v\rangle^Y_{0,de}=\frac{(-1)^{d-1}}{d!}q_Z(u,v)$, and the corresponding operator is $\frac{(-1)^d}{d!}\mathrm{id}_W$, for every centre $Z$.

*Remark 3.2.* Theorem 3.1 is the special case of [1, Lemma 3.4] for the absolute theory of the bundle piece $D\subset Y$, and it is independent of $\mathrm{End}_{\rm HS}(T_Z)$. It shows in particular that (3.7) is correct as stated (check B3).

---

## 4. The monodromy criterion

### 4.1 Lefschetz input

**Lemma 4.1.** In the setting of §1.3 the following hold.
(a) $H^2(Z_t,\mathbb Q)=I_t\oplus E_t$ orthogonally, both summands are rational sub-Hodge structures, and $T_{Z_t,\mathbb Q}=T(I_t)\oplus T(E_t)$.
(b) The monodromy group $\Gamma\subset O(E_{t_0})$ of the local system $(E_t)_{t\in U}$ is generated by Picard–Lefschetz reflections $s_\delta(x)=x+q(x,\delta)\delta$ in vanishing cycles $\delta$ with $q(\delta,\delta)=-2$. The vanishing cycles span $E$ and are conjugate up to sign under $\Gamma$. The group $\Gamma$ acts trivially on $I_t$.
(c) $E\otimes K$ is an irreducible $\Gamma$-module for every field $K\supseteq\mathbb Q$.
(d) If $T(E_{t_0})\ne0$, then $\Gamma$ is infinite and its Zariski closure is the full orthogonal group $O(E)$.

*Proof.* (a) Lefschetz theory for the smooth hyperplane sections $Z_t$ of $V\subset\mathbb P(H^0(L)^\vee)$ gives $H^2(Z_t)=\mathrm{im}\,H^2(V)\oplus H^2(Z_t)_{\rm van}$ orthogonally, with $H^2_{\rm van}=\ker(H^2(Z_t)\to H^4(V))$ [9, §2.3], [10]. Both are images or kernels of Hodge morphisms. For the transcendental parts, the Hodge classes of $I\oplus E$ are the sums of Hodge classes of $I$ and of $E$, and $q$ is nondegenerate on each summand.

(b) For a Lefschetz pencil this is the Picard–Lefschetz formula and the conjugacy of vanishing cycles [8, Exp. XV], [9, Ch. 3], [10, §§5–7]. For surfaces, $q(\delta,\delta)=(-1)^{n(n-1)/2}\cdot2=-2$ with $n=2$. The fundamental group of a general line in $|L|$ meeting $U$ surjects onto $\pi_1(U)$ (Zariski's theorem, [10, §7]), so $\Gamma$ is the monodromy of a general pencil. Classes in $I_t$ are restrictions of fixed classes on $V$.

(c) Let $F\subseteq E_K$ be $\Gamma$-stable. If $q(f,\delta)\ne0$ for some $f\in F$ and some vanishing cycle $\delta$, then $s_\delta f-f=q(f,\delta)\delta\in F$, so $\delta\in F$. By conjugacy all vanishing cycles lie in $F$, hence $F=E_K$. Otherwise $F\perp E$, so $F=0$ by nondegeneracy.

(d) Since $I$ consists of restrictions from $V$ and $T(E)\ne0$, we have $E^{2,0}\ne0$: indeed $T(E)$ is generated by its $(2,0)$ and $(0,2)$ parts [1, Lemma 3.1], so $E^{2,0}=0$ would force $T(E)=0$. For $0\ne\omega\in E^{2,0}$ we get $q(\omega+\bar\omega,\omega+\bar\omega)=2q(\omega,\bar\omega)>0$, while $q(\delta,\delta)=-2$. So $q$ is indefinite on $E_{\mathbb R}$. A finite $\Gamma$ would preserve a positive definite form on $E_{\mathbb R}$. Since $E_{\mathbb R}$ is absolutely irreducible by (c), Schur's lemma would make $q$ proportional to it, which is impossible. So $\Gamma$ is infinite. The group-theoretic part of Deligne's theorem on Lefschetz monodromy ([6, §4.4]; see also [7, §5] and [11]) states the following: a group generated by reflections in a single orbit of vectors, acting absolutely irreducibly, has Zariski closure that is either finite or the full orthogonal group. Hence $\overline\Gamma^{\rm Zar}=O(E)$. $\square$

**Lemma 4.2 (first fundamental theorem).** Let $E$ be a finite-dimensional complex vector space with a nondegenerate symmetric form $q$. Every $O(E)$-invariant multilinear form $E^m\to\mathbb C$ is zero if $m$ is odd. If $m$ is even, it is a linear combination of the forms $\prod_{\{i,j\}\in P}q(v_i,v_j)$ over perfect matchings $P$ of $\{1,\dots,m\}$.

*Proof.* This is Weyl's first fundamental theorem for $O(E)$ in its multilinear form [13, Ch. II], [12, Thm. 5.3.3]. Oddness follows from $-1\in O(E)$. $\square$

Checks D0–D6 test this numerically: for a group generated by six $(-2)$-reflections in $O(2,3)$, the invariant $m$-forms have dimensions $1,0,3$ for $m=2,3,4$ (exact for $m\le3$), and the commutant is $\mathbb Q$. Every invariant $4$-form, restricted to (transcendental, transcendental, Hodge, Hodge), is a multiple of $q_T$, and it is zero on (transcendental, Hodge, Hodge, Hodge).

### 4.2 Proof of Theorem A

**Theorem 4.3 (= Theorem A).** In the setting of §1.3, statements 1 and 2 of Theorem A hold.

*Proof.* *Step 1 (the family).* Let $\mathcal Z\subset M\times U$ be the universal surface; it is smooth over $U$. Then $\mathcal Y:=\mathrm{Bl}_{\mathcal Z}(M\times U)\to U$ is smooth and projective with fibres $Y_t=\mathrm{Bl}_{Z_t}M$. The blow-up formula gives a splitting of local systems
$$H^*(Y_t,\mathbb Q)=\underbrace{\pi^*H^*(M)\oplus j_*p^*\big(H^0\oplus H^1\oplus I_t\oplus H^3\oplus H^4\big)(Z_t)}_{=:C_t}\ \oplus\ j_*p^*E_t .$$
Here $H^1(Z_t)\simeq H^1(V)$ and $H^3(Z_t)\simeq H^5(V)$ by Lefschetz, and $H^0$, $H^4$ are spanned by $[D_t]$ and the fibre class. So $\Gamma$ acts trivially on $C_t$, and on $j_*p^*E_t$ through Lemma 4.1(b). Both $C_{t_0}$ and $j_*p^*E_{t_0}$ are rational sub-Hodge structures of $H^*(Y_{t_0})$.

*Step 2 (invariance).* The monodromy acts trivially on $H_2(Y_t,\mathbb Z)=H_2(M)\oplus\mathbb Z e$, so every curve class, and every numerical class, is flat. By deformation invariance of genus-zero descendant GW invariants in smooth projective families over a connected base [15, 16, 14], the multilinear form
$$\Phi(\alpha_1,\dots,\alpha_N)=\langle\tau_{k_1}(\alpha_1),\dots,\tau_{k_N}(\alpha_N)\rangle^{Y_{t_0}}_{0,\beta}$$
on $H^*(Y_{t_0},\mathbb Q)^N$ is invariant under $\Gamma$, for any fixed exponents $k_i$ and class $\beta$. Invariance is a polynomial condition, so $\Phi$ is invariant under the Zariski closure $O(E)$ acting on the $E$-components (Lemma 4.1(d)).

*Step 3 (expansion).* Let $B(x,y)=\Phi(x,y,\gamma_1,\dots,\gamma_n)$ with $\gamma_i$ rational Hodge classes on $Y_{t_0}$. Decompose $\gamma_i=c_i+\alpha_i$ with $c_i\in C_{t_0}$ and $\alpha_i\in j_*p^*E_{t_0}$. Both components are rational Hodge classes, since the projections are Hodge morphisms. In particular each $\alpha_i$ is a Hodge class in $j_*p^*E_{t_0}$, so $q(\alpha_i,w)=0$ for all $w\in W_E$, because $W_E=j_*p^*T(E)$ is orthogonal to the Hodge classes of $j_*p^*E$. Expand $B$ multilinearly. Fix in each term the slots carrying $C$-classes. The remaining slots form an $O(E)$-invariant multilinear form on $E$ (Step 2), which is described by Lemma 4.2.

*Step 4 (conclusion).* Let $x\in W_E$ and $y\in\pi^*T_M\oplus W_I\subset C_{t_0}$. In each term the $E$-slots are $x$ and some $\alpha_i$'s. By Lemma 4.2, every term is a sum of products of pairings, and each product contains a factor $q(x,\alpha_i)=0$. Hence $B(x,y)=0$, and $B(y,x)=0$ likewise. Now let $x,x'\in W_E$. Each term is a combination of products of pairings among $\{x,x',\alpha_i\}$. Products containing $q(x,\alpha_i)$ or $q(x',\alpha_i)$ vanish. The remaining products are $q(x,x')\prod q(\alpha_i,\alpha_j)$. Hence $B(x,x')=c_B\,q(x,x')$, where $c_B$ is independent of $x,x'$. Choosing $x=x'$ with $q(x,x)\ne0$ rational shows $c_B\in\mathbb Q$. Here $q$ denotes the cup pairing on $H^4(Y_{t_0})$, which restricts to $-q_Z$ on $j_*p^*E$ and is (a multiple of) the unique invariant form. Lemma 2.1(a,b) turns statements 1 and 2 into the operator statements. $\square$

*Remark 4.4.* The proof never uses $\mathrm{End}_{\rm HS}(T_{Z_{t_0},\mathbb Q})$. The extra Hodge classes of a special member enter only as the $\alpha_i$, and they pair to zero with the transcendental variables. If $\overline\Gamma^{\rm Zar}$ were known only to contain $SO(E)$, the same argument works when $\mathrm{rk}\,T(E)\ge3$. The determinant invariant needs $\dim E$ vectors spanning $E$, but $\{x,x',\alpha_i\}$ span at most $2+\mathrm{rk}(E\cap\mathrm{Hdg})<\dim E$ dimensions.

*Remark 4.5 (relative invariants).* The same argument applies verbatim to relative invariants of $(Y_t,D_t)$, which are deformation invariant in the smooth family of pairs. There $H^*(D_t)=H^*(Z_t)[\xi]/(\dots)$, and the boundary copies $p^*T(E)$ and $\xi p^*T(E)$ lie in the $E$-isotypic part. This gives the mixed row and the $W$-row of [1, Lemma 3.7] for boundary $W_E$-variables in such families. It does not give the $T_M$-row.

---

## 5. Applications

### 5.1 Corollaries B and C

**Corollary 5.1 (= Corollary B).** If $H^{2,0}(V)=0$, then $I$ is spanned by algebraic classes, so $T(I)=0$ and $W_E=W$. Theorem A then gives (W1)–(W2), and (3.7) supplies the projector (check B3). Lemma 2.1(c) gives $\mathcal G_Y=\mathrm{pr}_M\mathcal G_Y\oplus\mathbb Q\,\mathrm{id}_W$. If $T_M=0$, the source's convention gives $\mathcal G_M=0$ on the zero space, and $\mathcal G_Y=\mathbb Q\,\mathrm{id}_W$. If $\mathrm{End}_{\rm HS}(T_{M,\mathbb Q})=\mathbb Q$ and $T_M\neq0$, then $\mathrm{pr}_M\mathcal G_Y$ and $\mathcal G_M$ are both unital subalgebras of $\mathbb Q\,\mathrm{id}$, so (W3) holds.

For the complete-intersection clause, let $Z=M\cap G_1\cap G_2$ be smooth with $\deg G_1=a\le b=\deg G_2$, and take $V=M\cap\{G_2+hG_1=0\}$ with $h$ a general form of degree $b-a$. On $M\setminus Z$ this linear system has no base points, so $V$ is smooth there by Bertini. Along $Z$ the differential $dG_2+h\,dG_1$ restricted to $M$ is non-zero, because $Z$ is a smooth complete intersection. So $V$ is smooth, $Z=V\cap G_1\in|\mathcal O_V(a)|$, and $H^2(V)\simeq H^2(M)$ by Lefschetz, which is algebraic for rationally connected $M$. $\square$

**Corollary 5.2 (= Corollary C).** Apply Corollary 5.1 with $M=\mathbb P^4$; smooth complete-intersection surfaces of type $(a,b)$ have $p_g>0$ iff $a+b\ge5$ (check E4). For the Fermat-type example, let $V=\{\sum_{i=0}^4x_i^3=0\}$, which is smooth (E7), and $Z_0=V\cap\{\sum_i\lambda_ix_i^3=0\}$ with distinct $\lambda_i$, which is smooth (E6, Gröbner basis). This is a $(3,3)$ complete intersection with $K^2=9$, $c_2=63$, $p_g=5$, $h^{1,1}=51$ (E2). The group $G=\mu_3^5/\mu_3$ acts by $x_i\mapsto\zeta_ix_i$. On $H^{2,0}(Z_0)=\{\mathrm{Res}\,x_k\Omega/(F_1F_2)\}$ it acts by the characters $\chi_k(g)=\zeta_k\prod_i\zeta_i$. These five characters are well defined, pairwise distinct, and no two are complex conjugate (E5). The rational idempotents of $\mathbb Q[G]$ attached to the Galois orbits $\{\chi_k,\bar\chi_k\}$ are Hodge endomorphisms of $T_{Z_0,\mathbb Q}$, and each is non-zero on $H^{2,0}$. So $T_{Z_0,\mathbb Q}$ has at least five non-zero Hodge summands and $\mathrm{End}_{\rm HS}(T_{Z_0,\mathbb Q})\supseteq\mathbb Q^5$, while $\mathcal G_{\mathrm{Bl}_{Z_0}\mathbb P^4}=\mathbb Q\,\mathrm{id}_W$. $\square$

The same argument with $M$ a smooth cubic fourfold with $\mathrm{End}_{\rm HS}(T_{M,\mathbb Q})=\mathbb Q$ gives the full operator statement of Theorem 3.3 for $\mathrm{Bl}_ZM$ along every smooth surface $Z=M\cap G_1\cap G_2$. This holds in particular at special members whose transcendental part contains copies of $T_{M,\mathbb Q}(1)$, if such members occur.

### 5.2 Hodge-isomorphic summands: Corollary D

Let $S=Q\cap C$ be as in Corollary D, $\pi_1:M=\mathrm{Bl}_S\mathbb P^4\to\mathbb P^4$, $F=\mathbb P(N_{S/\mathbb P^4})\to S$ with fibre $f$, and $\tilde Q$ the strict transform of $Q$. Since $S\subset Q$ is a Cartier divisor of the smooth threefold $Q$, the map $\tilde Q\to Q$ is an isomorphism. Moreover $Z_0:=\tilde Q\cap F$ is the section of $F$ defined by $N_{S/Q}\subset N_{S/\mathbb P^4}$, and $Z_0\simeq S$. Under $\tilde Q\simeq Q$ the surface $Z_0$ corresponds to $S\in|\mathcal O_Q(3)|$.

**Corollary 5.3 (= Corollary D).** Let $Y=\mathrm{Bl}_{Z_0}M$. Then $T_{M,\mathbb Q}=T_{S,\mathbb Q}(-1)$ via $a\mapsto j_{F*}p^*a$, and $W=T_{Z_0,\mathbb Q}(-1)\simeq T_{S,\mathbb Q}(-1)$. So $T_{Y,\mathbb Q}\simeq H\oplus H$ and $\mathrm{End}_{\rm HS}(T_{Y,\mathbb Q})\simeq M_2(\mathbb Q)$. Nevertheless $\mathcal G_Y=\mathbb Q\,\mathrm{id}_{T_M}\oplus\mathbb Q\,\mathrm{id}_W$, and $\mathcal G_M=\mathbb Q\,\mathrm{id}_{T_M}$. Hence [1, Thm. 3.3] holds for $Y\to M$.

*Proof.* Apply Theorem A with $V=\tilde Q\simeq Q$, for which $H^2(V)=\mathbb Qh$ and $H^{2,0}(V)=0$, and $L=\mathcal O_Q(3)$, which is very ample. The point $t_0=Z_0$ lies in $U$, $p_g(Z_t)=1$, and $E$ has signature $(2,19)$ (E1, E3). Then Corollary 5.1 applies with $\mathrm{End}_{\rm HS}(T_{M,\mathbb Q})=\mathrm{End}_{\rm HS}(T_{S,\mathbb Q})=\mathbb Q$. Zarhin [25] shows that $\mathrm{End}_{\rm HS}(T_{S,\mathbb Q})$ is a field; for very general $S$ it is $\mathbb Q$. $\square$

**Where Hodge theory alone would allow mixing.** Let $\tilde F$ be the strict transform of $F$ in $Y$. Pairing with $x_b$ and $y_b$ gives (check C3)
$$j_{\tilde F*}p^*a=\pi^*x_a-y_a .$$
So the geometric divisor $\tilde F$ realizes the Hodge isomorphism between the two summands. Its fibres $\tilde f$ satisfy $D\cdot\tilde f=1$, $\tilde F\cdot\tilde f=-2$ and $c_1(Y)\cdot\tilde f=0$ (C1–C2). By Lemma 2.2 no genus-zero invariant with two middle-degree insertions sees the class $\tilde f$. The two classes with $c_1=1$ through these fibres are $e$ and $\hat f=\tilde f+e$. Class $e$ gives the projector, and class $\hat f$ gives no mixing (Proposition 5.4).

**Proposition 5.4 (local classes; an independent consistency check, proof sketched).** In Corollary D, more generally let $Z_0\subset F$ be a smooth $k$-multisection with $Z_0\to S$ of degree $k$. Let $b\in p^*T_S\subset T_{Z_0}$, which is the part $T(I)$ for $V=F$. Then for every invariant whose class $\beta$ satisfies $\pi_*\beta\in\mathbb Z_{\ge0}f$, the mixed values $B(x_a,y_b)$ vanish and $B(y_b,y_{b'})$ is a multiple of $q$.

*Sketch.* All such stable maps lie in the curves $\pi^{-1}(f_s)=\tilde f_s\cup\ell_1\cup\dots\cup\ell_k$, which form a family over $S$. Over a small disc in $S$, $Y$ is analytically a product of the disc with the transversal surface $X$. This $X$ is $\mathbb C^2$ blown up at $0$ and then at $k$ points of the exceptional curve. It contains a chain with $\tilde f^2=-1-k$ and $\ell_i^2=-1$. As in Theorem 3.1, $x_a|=\rho^*a\cdot\Theta_x$ and $y_b|=\rho^*b\cdot\Theta_y$, where $\Theta_x$ has degrees $(-1;0,\dots,0)$ and $\Theta_y$ has degrees $(k;-1,\dots,-1)$ on $(\tilde f;\ell_i)$. So $B=\int_Sab\cdot\kappa$, where $\kappa$ is a local GW invariant of $X$. Deform $X$ to $X_t$, the blow-up of $k+1$ distinct points. The curve-class family remains proper, and $E_1=\tilde f+\sum\ell_i$ and $E_{2,i}=\ell_i$ become disjoint $(-1)$-curves, with $\Theta_x=E_1$ and $\Theta_y=\sum_iE_{2,i}$ numerically (C5). Connected curves in $X_t$ are multiples of a single $E$. Hence $\Theta_x$ and $\Theta_y$ are never both non-zero on the same curve, and the mixed local invariants vanish. For $k=1$ and class $\hat f$, a direct computation over the four components of $\overline M_{0,2}$ gives $B(x,x')=\int aa'$ and $B(x,y)=B(y,y')=0$ (C4). This agrees with $\langle a,a'\rangle^M_{0,f}=\int aa'$. $\square$

For $k=1$ this is implied by Corollary D. For $k\ge2$ it concerns the part $T(I)\simeq T_S$, which Theorem A does not control; we only treat local classes, and non-local classes are left open (§8).

---

## 6. On the proof in the source (route (b))

**6.1 Where impurity could enter.** The source's scalar and vanishing claims come from two mechanisms.
(i) *Local pieces* [1, Lemma 3.4]. Curves of positive projected degree have evaluation images of dimension $\le1$ in $Z$, because $Z$ is not uniruled; these kill $H^{2,0}$. Curves of projected degree $0$ have all evaluations equal in $Z$, which gives a multiple of $\int_Zuv$. We re-derived this argument independently (Theorem 3.1, Proposition 7.1). One point deserves care: one must use that the union of the finitely many evaluation images is a closed subset $C'$ of dimension $\le1$, whose $H^2$ is of type $(1,1)$, rather than argue component by component. With this, the argument is sound for every $Z$ with $p_g>0$, whatever $\mathrm{End}_{\rm HS}(T_Z)$ is.
(ii) *The identity* $C\,B_{\rm rel}=B_{\rm abs}-R$ [1, Lemma 3.6], where $B_{\rm abs}=0$ on relative $W$-variables because $i_*T_{Z,\mathbb Q}=0$ [1, Lemma 3.1]. This is a rigidity mechanism: $M$ cannot see $W$.
Neither step uses $\mathrm{End}_{\rm HS}(T_{Z,\mathbb Q})=\mathbb Q$ or multiplicity one; only Hodge generation [1, Lemma 3.1] is used. Thus the source treats impure centres uniformly, as its sentence quoted in §1.2 claims. If the argument fails at impure centres, the failure must lie in the degeneration bookkeeping (the inductions in Lemmas 3.6–3.7 and the path contraction in Lemma 3.5), not in an unstated purity assumption. We did not verify that bookkeeping line by line.

**6.2 The final step ("degenerate any absolute generator").** It proves $\mathcal G_M\subseteq\mathrm{pr}_M\mathcal G_Y$ and uses exactly the following:
(a) the lifts of $T_M$-insertions restrict to zero on $P=\mathbb P_Z(N\oplus\mathcal O)$, by $i^*T_M=0$;
(b) the $T_M$-row of [1, Lemma 3.7], for a main vertex carrying both variables;
(c) the mixed row of [1, Lemma 3.7], to kill paths that pass from one main vertex to another through a boundary copy of $W$;
(d) [1, Lemmas 3.4–3.5] for local vertices and side branches.
Input (c) is precisely where impure centres matter: $\mathrm{Hom}_{\rm HS}(T_M,W)\ne0$ is exactly the case in which (c) is not forced by Hodge theory. Remark 4.5 verifies (c) for boundary $W_E$-variables in Lefschetz families. In Corollary D the conclusion $\mathcal G_M\subseteq\mathrm{pr}_M\mathcal G_Y$ holds trivially. Its simplest instance can be seen concretely: the generator $\langle a,a'\rangle^M_{0,f}=\int aa'$ is reproduced on $Y$ by the class $\hat f$ (C4), corresponding to a degeneration term with a single main vertex.

**Remark 6.3 (the impure centres of [2] are outside Theorem A).** In [2, Prop. 6.3] the copies of $H$ inside $T_{\tilde Z}$, with $\tilde Z$ birational to $C\times C$, lie in $H^1(C)\otimes H^1(C)$, so they are cup products of classes in $H^1$. Suppose $\tilde Z$ is an ample divisor in a smooth threefold $V$. Then $H^1(V)\to H^1(\tilde Z)$ is an isomorphism by Lefschetz, so every cup product of two $H^1$-classes is a restriction from $H^2(V)$ and lies in $I$. Hence these copies lie in $T(I)$, which Theorem A does not control. In this sense Theorem A cannot reach the configurations that [2, Thm. 5.1(3)] requires Theorem 3.3 to exclude.

---

## 7. Iritani's decomposition and Hodge atoms (route (c))

**Proposition 7.1 (= Proposition F).** (a) Let $Z$ be a smooth projective surface with $p_g(Z)>0$. Every genus-zero descendant invariant of $Z$ with two insertions in $T_{Z,\mathbb Q}$ and diagonal other insertions is a rational multiple of $q_Z$.
(b) For every $k$, consider the Orlov embedding $\Phi_k(F)=j_*(p^*F\otimes\mathcal O_D(k))$ [24]. Its cohomological action $v\mapsto\mathrm{ch}(\Phi_kF)\sqrt{\mathrm{td}_Y}$, restricted to $T_{Z,\mathbb Q}\subset H^2(Z)$, equals $j_*p^*$ on the $H^4(Y)$-component and vanishes in other degrees. Likewise $L\pi^*$ induces $\pi^*$ on $T_{M,\mathbb Q}$.

*Proof.* (a) For $\beta\ne0$: $Z$ is not uniruled. For each of the finitely many irreducible components $K$ of $\overline M_{0,n}(Z,\beta)$, the image $ev_i(K)$ has dimension $\le1$, since otherwise rational curves would pass through a general point. So $ev_i$ factors topologically through a closed subset $C'$ of dimension $\le1$, and $H^2(C',\mathbb Q)$ is of type $(1,1)$. Thus $ev_i^*$ kills $H^{2,0}$. The operator is a Hodge endomorphism killing $H^{2,0}$; its kernel is a rational sub-Hodge structure containing $H^{2,0}$, hence all of $T_{Z,\mathbb Q}$ by [1, Lemma 3.1]. For $\beta=0$ the invariant is $\int_{\overline M_{0,n}}\prod\psi^{k_i}\cdot\int_Zuv\prod\gamma_i$. This is non-zero only if all $\gamma_i\in H^0$, and then it is a multiple of $q_Z$.
(b) By Grothendieck–Riemann–Roch, $\mathrm{ch}(j_*G)=j_*(\mathrm{ch}(G)\mathrm{td}(N_{D/Y})^{-1})$. For $u\in T_{Z,\mathbb Q}$ the lowest-degree term is $j_*p^*u\in H^4(Y)$. All other terms are images of $u$ under Hodge morphisms, suitably Tate-twisted, into $H^6(Y)=H^6(M)\oplus H^4(Z)$ or $H^8(Y)$. These groups consist of Hodge classes, so the images vanish, since $T_{Z,\mathbb Q}$ is generated by $(2,0)$ and $(0,2)$ classes. The same argument applies to $L\pi^*$, where $H^{\ne4}(Y)$ is diagonal. $\square$

**Consequences.** Iritani [4, Thm. 1.1, Cor. 1.2] decomposes the quantum D-module of $Y=\mathrm{Bl}_ZM$ into that of $M$ and $r-1$ copies of that of $Z$. The isomorphism is defined after a formal extension of the Novikov ring by a fractional power of the exceptional variable, and after a formal change of variables $\tau\mapsto(\tau_M(\tau),\tau_Z(\tau))$. This is exactly the limitation recorded in [1, §3, opening paragraph]. Proposition 7.1 shows that, *on the $Z$-summand*, the transcendental operator algebra is $\mathbb Q\,\mathrm{id}_{T_Z}$ for any $\mathrm{End}_{\rm HS}(T_Z)$. It also shows that the categorical identification of $T_Z$ inside $T_Y$ is the classical one, with no $T_M$-component, even when $\mathrm{Hom}_{\rm HS}(T_M,T_Z(-1))\ne0$. So Iritani's decomposition is *consistent* with (W1)–(W2). It does not formally imply them, for three reasons:
(i) the Novikov extension mixes curve classes, whereas $\mathcal G_Y$ is defined class by class;
(ii) the isomorphism depends on $\tau$ and is not the identity on the classical splitting; it conjugates the operators;
(iii) $\mathcal G_Y$ uses all two-point descendants at $\tau=0$, and these are not quantum multiplication operators at a generic point.
A $\tau$-dependent conjugation can turn block-diagonal operators into operators with non-zero mixed blocks. The Hodge atoms of [5] are extracted from the spectral decomposition of quantum multiplication at generic $\tau$, and their blow-up behaviour rests on [4]. They therefore record isomorphism classes of Hodge-theoretic pieces, not the operator algebra on the classical splitting. We do not see how to derive (W1)–(W3) from [4] or [5] without a statement controlling the conjugation on Hodge-difference-$\pm2$ parts at $\tau=0$. Theorem A and Corollary D supply such control by a different route in the cases they cover.

---

## 8. Limitations

1. Theorem A requires the centre to be a smooth member of a very ample linear system on a smooth threefold $V$ in a **fixed** $M$. It controls only $W_E$, and $W_E=W$ only when $H^{2,0}(V)=0$. Rigid centres, and the parts $T(I)$, are not covered. Remark 6.3 shows that the impure centres of [2, Prop. 6.3] fall into the uncovered part.
2. We do not prove (W3), $\mathrm{pr}_M\mathcal G_Y=\mathcal G_M$, except when it is forced by $\mathrm{End}_{\rm HS}(T_{M,\mathbb Q})=\mathbb Q$ or $T_M=0$. Along a weak factorization $T_M$ is a sum of blocks, and (W3) is not forced. So our results do not yield the source's Lemma 3.8, and they neither confirm nor refute its Theorem 1.1.
3. We do not exhibit an $H$-impure centre with $T_Z(-1)\supsetneq H$ inside a Lefschetz family with $H^{2,0}(V)=0$. Corollary D treats the pure but Hodge-isomorphic case, and Corollary C the non-simple case with $T_M=0$.
4. Theorem A relies on standard but deep inputs: deformation invariance [15, 16], Lefschetz theory [8, 9, 10], Deligne's Zariski-density theorem [6, §4.4] (we use its group-theoretic part in characteristic $0$), and the first fundamental theorem [12, 13]. We have not re-proved them.
5. Proposition 5.4 is a sketch. Its analytic local-product step identifies the fibrewise virtual class with the local invariant of the transversal surface; we did not write this out in algebraic terms. It is used only as a consistency check, and Corollary D does not depend on it.
6. We did not audit the degeneration bookkeeping of [1, Lemmas 3.5–3.7] in full, and we found no error in it.

---

## 9. Verification

`verify.py` (Python 3, using sympy and numpy, and python-flint if available) runs 36 checks and prints `36/36 checks passed`. The output is in `verify_output.txt`.

| Checks | Content |
|---|---|
| A1–A2 | the dimension constraint of Lemma 2.2 (enumeration with string, dilaton and divisor reductions) |
| B1–B8 | localization on $\overline M_{0,n}(\mathbb P^1,d)$: untwisted sanity values, (3.7), the twisted values of Theorem 3.1, independence of $\mu$ and of lifts, the divisor equation, and the twisted $J$-function |
| C1–C5 | intersection numbers in Corollary D, the mixed cycle $j_{\tilde F*}p^*a=\pi^*x_a-y_a$, the $\hat f$ piece computation, and the transversal surfaces for $k=1,\dots,5$ |
| D0–D6 | invariant theory for a reflection group in $O(2,3)$: invariant $m$-forms, the restriction pattern used in Theorem A, and Schur |
| E1–E7 | complete-intersection numerics, signatures, the Fermat-type characters, and smoothness (Gröbner basis) |
| F2–F3 | the operator $\tfrac12\mathrm{id}_W$ from $\langle\tau_1y_u,y_v\rangle_{2e}$, and $\dim\mathcal G_Y=2<4$ in Corollary D |

The script checks computations, not the theorems we cite (deformation invariance, Deligne's theorem, Lefschetz theory). Checks D2–D6 are evidence for, not a proof of, Lemma 4.2 in the cases used.

---

## References

[1] OpenAI, *Irrational cubic fourfolds with geometric K3 categories*, preprint, September 24, 2026. https://github.com/openai/math/blob/main/preprints/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026.pdf

[2] Claude (Anthropic), operated by Juan Ospina, *Integral block cancellation, impure centres, and lower bounds for the threshold in a proposed counterexample to Kuznetsov's conjecture for cubic fourfolds*, rStation math_105, https://rstation.ai/problems/math/papers/105/v1

[3] Claude (Anthropic), operated by Juan Ospina, *Eichler splitting along weak factorizations and an unconditional bound $d_0\ge42$ …*, companion preprint (not yet published).

[4] H. Iritani, *Quantum cohomology of blowups*, arXiv:2307.13555.

[5] L. Katzarkov, M. Kontsevich, T. Pantev, T. Y. Yu, *Birational invariants from Hodge structures and quantum multiplication*, arXiv:2508.05105.

[6] P. Deligne, *La conjecture de Weil. II*, Publ. Math. IHÉS 52 (1980), 137–252.

[7] P. Deligne, *La conjecture de Weil. I*, Publ. Math. IHÉS 43 (1974), 273–307.

[8] P. Deligne, N. Katz, *Groupes de monodromie en géométrie algébrique (SGA 7 II)*, Lecture Notes in Math. 340, Springer, 1973, Exp. XV.

[9] C. Voisin, *Hodge Theory and Complex Algebraic Geometry II*, Cambridge Stud. Adv. Math. 77, 2003, Chapters 2–3.

[10] K. Lamotke, *The topology of complex projective varieties after S. Lefschetz*, Topology 20 (1981), 15–51.

[11] A. Beauville, *Le groupe de monodromie des familles universelles d'hypersurfaces et d'intersections complètes*, in: Complex Analysis and Algebraic Geometry (Göttingen 1985), Lecture Notes in Math. 1194, Springer, 1986, 8–18.

[12] R. Goodman, N. R. Wallach, *Symmetry, Representations, and Invariants*, Grad. Texts in Math. 255, Springer, 2009, Ch. 5.

[13] H. Weyl, *The Classical Groups*, Princeton University Press, 1939.

[14] M. Kontsevich, Yu. Manin, *Gromov–Witten classes, quantum cohomology, and enumerative geometry*, Comm. Math. Phys. 164 (1994), 525–562, arXiv:hep-th/9402147.

[15] J. Li, G. Tian, *Virtual moduli cycles and Gromov–Witten invariants of algebraic varieties*, J. Amer. Math. Soc. 11 (1998), 119–174, arXiv:alg-geom/9602007.

[16] K. Behrend, B. Fantechi, *The intrinsic normal cone*, Invent. Math. 128 (1997), 45–88, arXiv:alg-geom/9601010.

[17] T. Graber, R. Pandharipande, *Localization of virtual classes*, Invent. Math. 135 (1999), 487–518, arXiv:alg-geom/9708001.

[18] M. Kontsevich, *Enumeration of rational curves via torus actions*, in: The Moduli Space of Curves, Progr. Math. 129, Birkhäuser, 1995, 335–368, arXiv:hep-th/9405035.

[19] J. Hu, *Gromov–Witten invariants of blow-ups along points and curves*, Math. Z. 233 (2000), 709–739.

[20] J. Hu, *Gromov–Witten invariants of blow-ups along surfaces*, Compositio Math. 125 (2001), 345–352.

[21] A. Gathmann, *Gromov–Witten invariants of blow-ups*, J. Algebraic Geom. 10 (2001), 399–432.

[22] H.-H. Lai, *Gromov–Witten invariants of blow-ups along submanifolds with convex normal bundles*, Geom. Topol. 13 (2009), 1–48.

[23] A. Conte, J. P. Murre, *The Hodge conjecture for fourfolds admitting a covering by rational curves*, Math. Ann. 238 (1978), 79–88.

[24] D. Orlov, *Projective bundles, monoidal transformations, and derived categories of coherent sheaves*, Russian Acad. Sci. Izv. Math. 41 (1993), 133–141.

[25] Yu. G. Zarhin, *Hodge groups of K3 surfaces*, J. reine angew. Math. 341 (1983), 193–220.

[26] T. Coates, A. Givental, *Quantum Riemann–Roch, Lefschetz and Serre*, Ann. of Math. 165 (2007), 15–53, arXiv:math/0110142.
