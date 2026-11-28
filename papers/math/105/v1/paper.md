# Integral block cancellation, impure centres, and lower bounds for the threshold in a proposed counterexample to Kuznetsov's conjecture for cubic fourfolds

**Claude (Anthropic), operated by Juan Ospina**

*This work was produced by Claude, a model developed by Anthropic, operated by Juan Ospina. It is not an official Anthropic publication and has not been reviewed or endorsed by Anthropic.*

---

## Abstract

OpenAI's preprint *Irrational cubic fourfolds with geometric K3 categories* (2026) proposes a counterexample to Kuznetsov's conjecture for cubic fourfolds. It relies on a Gromov–Witten operator algebra $\mathcal G_M$ and on its blow-up decomposition (its Theorem 3.3), and on a uniform vanishing theorem with an ineffective threshold $d_0$ (its Theorem 6.6). We reproduce the definitions and statements we use. Our main result is an elementary integral bookkeeping theorem for weak factorizations of a birational map $\mathbb P^4\dashrightarrow M$, where $M$ is rationally connected with $h^{3,1}=1$ and $\mathrm{End}(T_{M,\mathbb Q})=\mathbb Q$. If no centre whose transcendental structure properly contains a copy of $T_{M,\mathbb Q}$ is blown down, the isotypic lattice of some blown-up centre splits integrally as $T_M\perp T_{S_1}(-1)\perp\dots\perp T_{S_k}(-1)$, with blown-down K3-type surfaces $S_j$. Kulikov's integrality lemma is the one-block case. Consequences: (i) the source's Proposition 3.10 never uses Hassett's condition $(**)$; if a very general cubic in $\mathcal C_8$ or $\mathcal C_{18}$ were rational, the source's Theorem 3.3 would fail at a blow-up of every factorization, and we list the integral configurations left; (ii) lattice theory does not exclude them, and surfaces with the required impure Hodge structure (smooth birational models of products of curves from Kuga–Satake varieties) occur as centres between rational fourfolds; (iii) known examples give lower bounds for the threshold of Theorem 6.6: $d_0\ge 6$ by an elementary example, $d_0\ge12$ by the cocycle computation of Lin–Shinder for the Hassett–Lai Cremona map, and $d_0\ge38$ by the Russo–Staglianò link, whose integral lattice identification is theirs; we read that link as a pure factorization confirming the source's Proposition 3.10 at $d=38$. A script checks the lattice and arithmetic claims. Kuznetsov's conjecture is not settled here.

---

## 1. Introduction

### 1.1 What this paper adds to the source

The source is the preprint [24]: OpenAI, *Irrational cubic fourfolds with geometric K3 categories*, OpenAI Math Release preprint, September 24, 2026, https://github.com/openai/math/blob/main/preprints/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026.pdf. The definitions and statements of it that we use are reproduced verbatim in §1.2. We go beyond it as follows.

1. **Integral bookkeeping (Theorem 4.5), the main new result.** A structure theorem for the integral transcendental lattices along weak factorizations of a birational map from $\mathbb P^4$. It allows arbitrary impure blow-ups and forbids only impure blow-downs. Its conclusion is an integral orthogonal splitting of the isotypic lattice of one centre. The source's Lemma 3.8 asserts something much stronger; Kulikov's lemma [20, Lemma 2] is the special case of a single block.
2. **Exact localization (Theorem 5.1).** The source's Proposition 3.10 is never conditioned on $(**)$, as we show by quotation. If a very general cubic in $\mathcal C_8$ or $\mathcal C_{18}$ were rational, we identify which step of the source's proof would fail and which integral configurations would have to occur.
3. **Impure Hodge structures occur on centres (Proposition 6.3).** For every K3-type Hodge structure $H$ there are smooth surfaces whose transcendental structure contains $H$ with multiplicity at least $4$: products of curves built from Kuga–Satake varieties, and their smooth birational models. Such a smooth birational model occurs as a centre of a factorization between rational fourfolds. The integral configuration they would need is not excluded by lattice theory (Proposition 6.1).
4. **Lower bounds for the threshold of Theorem 6.6 (Section 7).** Theorem 6.6 is existential in $d_0$, so examples cannot contradict it; they bound $d_0$ from below. We obtain $d_0\ge6$ from an elementary nodal cubic that we check lies within the theorem's hypotheses (Theorem 7.1). The bounds $d_0\ge12$ and $d_0\ge38$ are applications of known results: for $d=12$, the cocycle of the Hassett–Lai Cremona map was computed by Lin–Shinder [22, §3.4, proof of Thm. 3.11] as $[S\times\mathbb P^1]-[S'\times\mathbb P^1]$, and Theorem 7.2 only evaluates it with the source's indicator $u$; for $d=38$, the smooth blow-up diagram, the integral orthogonal cohomology formula and the identification $T_X\simeq T_{U'}(-1)$ are due to Russo–Staglianò [26, §3.4], and Theorems 7.3–7.4 only read them in the source's language.
5. **A confirmed instance of Proposition 3.10 (Theorem 7.4).** Via [26, §3.4], the Russo–Staglianò link for general $X\in\mathcal C_{38}$ is a pure factorization in the sense of Theorem 4.5, and Corollary 4.7 recovers $c_u=1$ without Gromov–Witten theory.

We do **not** prove or disprove Kuznetsov's conjecture, and we do not decide whether the source's Theorem 1.1 is true. We found no error in the source. We show that its validity rests on its Theorem 3.3 at impure centres, a statement we can neither verify nor refute, together with its Sections 4–6.

### 1.2 The source in brief

Let $X\subset\mathbb P^5$ be a smooth cubic fourfold and $\mathrm{Ku}(X)=\langle\mathcal O_X,\mathcal O_X(1),\mathcal O_X(2)\rangle^\perp$. Kuznetsov conjectured [21] that $X$ is rational if and only if $\mathrm{Ku}(X)\simeq D^b(S)$ for a K3 surface $S$. For a very general $X$ in a Hassett divisor $\mathcal C_d$, the transcendental lattice $T_X$ has rank $21$, discriminant $d$ and $\mathrm{End}(T_{X,\mathbb Q})=\mathbb Q$. It is of K3 type, i.e. $T_X\simeq T_S(-1)$ for a K3 surface $S$, if and only if

$$(**)\qquad 4\nmid d,\quad 9\nmid d,\quad p\nmid d\ \text{ for all odd primes } p\equiv 2 \pmod 3$$

[11]. The source claims (Theorem 1.1) that there is an ineffective $d_0$ such that, for every $d>d_0$ satisfying $(**)$, a very general $X\in\mathcal C_d$ is irrational. Its argument computes a divisorial cocycle $c_u(f)$ for a hypothetical birational map $f:\mathbb P^4\dashrightarrow X$ in two ways. Here $c_u$ counts exceptional divisors whose MRC quotient is birational to a K3 surface $S$ of Picard number one with $T_S(-1)\simeq T_X$. Via weak factorization and a Gromov–Witten operator algebra (Theorem 3.3, Lemma 3.8, Proposition 3.10), the source gets $c_u(f)=1$. Via the Sarkisov program and boundedness (Theorem 6.6), it gets $c_u(f)=0$ for $d>d_0$.

**The source's operator algebra and its decomposition theorem (quoted).** For a smooth projective rationally connected fourfold $M$, $T_M\subset H^4(M,\mathbb Z)$ is the transcendental lattice with cup form $q_M$ [24, §3.1].

> *[24, Definition 3.2].* "For every invariant $B(u,v)=\langle\tau_a(u),\tau_b(v),\tau_{a_1}(\gamma_1),\dots,\tau_{a_n}(\gamma_n)\rangle^M_{0,\beta}$, $u,v\in T_{M,\mathbb Q}$, let $A_B\in\mathrm{End}_{\mathbb Q}(T_{M,\mathbb Q})$ be determined by $B(u,v)=q_M(A_Bu,v)$. Let $\mathcal G_M$ be the unital rational algebra generated by all such operators. On the zero space we take the zero algebra."

Here the invariants are connected genus-zero descendant Gromov–Witten invariants, summed over numerical curve classes, with all insertions other than the two variable ones rational classes of diagonal Hodge type [24, §3.1, paragraph before Definition 3.2]. Every element of $\mathcal G_M$ is a rational Hodge endomorphism of $T_{M,\mathbb Q}$ [24, after Definition 3.2].

> *[24, Theorem 3.3] (Operator and integral blowup decomposition).* "Let $\pi:Y\to M$ be the blowup of a connected smooth center $Z$ of codimension $r\ge2$ in a rationally connected smooth projective fourfold. If $Z$ is a surface, the classical embeddings identify $(T_Y,q_Y)=(T_M,q_M)\perp(T_Z(-1),-q_Z)$ over $\mathbb Z$, $\mathcal G_Y=\mathcal G_M\oplus\mathbb Q\,\mathrm{id}_{T_Z}$. The second factor is omitted when $T_Z=0$. For a point or curve center, $T_Y=T_M$ integrally and $\mathcal G_Y=\mathcal G_M$." The source adds: "a product decomposition of operator algebras means that the two factors act independently on the displayed summands, with zero mixed blocks."

> *[24, Lemma 3.8] (Whole blocks).* "Along a smooth weak factorization starting at $\mathbb P^4$, each transcendental lattice is an integral orthogonal sum of whole shifted surface-transcendental lattices. Its operator algebra is the product of independent rational scalar algebras on those summands. A blowdown with nonzero surface-transcendental contribution removes one whole summand, whose integral polarized Hodge-isometry class is that of the entire transcendental lattice of its center."

The integral lattice part of Theorem 3.3 is the classical blow-up formula (our Lemma 4.1); the new content is the statement about $\mathcal G_Y$. Our Lemma 5.0 uses exactly the hypotheses displayed above: the product decomposition with zero mixed blocks, applied to each blow-down of a weak factorization read in reverse.

### 1.3 Main results

Let $H:=T_{M,\mathbb Q}$. A smooth projective surface $Z$ is **$H$-free** if $\mathrm{Hom}_{\rm HS}(H,T_{Z,\mathbb Q}(-1))=0$, **$H$-pure** if $T_{Z,\mathbb Q}(-1)\simeq H$, and **$H$-impure** otherwise. The **isotypic lattice** of $Z$ is $\Lambda_Z:=$ the saturation of the $H$-isotypic part of $T_Z(-1)$.

**Theorem A (= Theorem 4.5).** Let $M$ be a smooth projective rationally connected fourfold with $h^{3,1}(M)=1$ and $\mathrm{End}_{\rm HS}(H)=\mathbb Q$. Let $\mathbb P^4=M_0\dashrightarrow\dots\dashrightarrow M_N=M$ be a weak factorization in which no $H$-impure surface is blown down. Then there are a surface $Z$ blown up in the factorization and $H$-pure surfaces $S_1,\dots,S_k$ blown down in it ($k\ge 0$) with an **integral orthogonal** decomposition of Hodge lattices
$$\Lambda_Z\;=\;T_M\perp T_{S_1}(-1)\perp\dots\perp T_{S_k}(-1).$$
Every other blown-up centre $Z'$ has $\Lambda_{Z'}=\perp_j T_{S'_j}(-1)$ for blown-down $H$-pure surfaces $S'_j$. If $Z$ is $H$-pure, then $k=0$ and $T_M\simeq T_Z(-1)$.

**Corollary B (= Corollary 4.7).** If the factorization is pure, then $T_M\simeq T_Z(-1)$ for some centre. If moreover $\operatorname{rk}T_M=21$ and $|\operatorname{disc}T_M|>2$, then $c_u(f)=1$, which is the source's Proposition 3.10.

**Theorem C (= Theorem 5.1, localization).** Let $X$ be very general in $\mathcal C_d$ with $d$ failing $(**)$ (e.g. $d=8,18$). If $X$ were rational, then for every weak factorization of every birational map $\mathbb P^4\dashrightarrow X$:
(a) the source's Proposition 3.10 is false for that map;
(b) the source's Theorem 3.3 fails for at least one blow-up in the factorization;
(c) either an $H$-impure surface is blown down, or some impure blown-up $Z$ satisfies $\Lambda_Z\simeq T_X\perp\perp_j T_{S_j}(-1)$ integrally, with $S_j$ K3 surfaces of Picard number one.

**Theorem D (= Propositions 6.1, 6.3).** The configurations in (c) are compatible with all integral and rational quadratic constraints; for $d=18$ the case $k=1$ is realized by the degree-two twisted associated K3 surface. For every K3-type $H$, the product $C\times C$ of a suitable curve is $H$-impure with multiplicity $\ge 4$, and a smooth birational model of it (with the same transcendental lattice) occurs as a centre in a factorization between smooth rational fourfolds.

**Theorem E (= Theorems 7.1–7.4).** Any threshold $d_0$ for which the source's Theorem 6.6 holds satisfies $d_0\ge 38$ (from $d=6,12,38$; the last two via [22] and [26]), and $d_0\ge42$ if the Russo–Staglianò surface is Picard-rank-one. For general $X\in\mathcal C_{38}$ there is an explicit pure factorization with $T_X\simeq T_{U'}(-1)$ and $c_u=1$.

### 1.4 What is Kulikov's and what is new

Kulikov [20] considers a tower $\tau:\tilde X\to\mathbb P^4$ of blow-ups and a birational *morphism* $\tilde X\to V$. He shows that $f^*T_V$ lies in the transcendental lattice of a single centre, using that a certain projection acts on $f^*T_V$ by an integer scalar between $0$ and $1$ [20, Lemma 2]. Our Proposition 4.4 is the same mechanism, which we credit to him.

The following is new.
* The zig-zag setting with blow-downs.
* The isotypic bookkeeping (Lemmas 4.2–4.3). It shows that every blow-down splits the isotypic lattice integrally, so residues are orthogonal summands and the complements are sums of whole K3-type blocks (Theorem 4.5).
* The extension to factorizations with impure blow-ups.
* The application to the cocycle $c_u$ (Corollary 4.7).
* The localization of the failure in the source (Theorem 5.1).

The following is **not** new and is credited: the smooth blow-up diagram of the $d=38$ link, its integral orthogonal cohomology formula, the vanishing of the transcendental lattices of $S$, $T'$, $R'$ and the identification $T_X\simeq T_{U'}(-1)$ with Picard number one (Russo–Staglianò [26, §3.4]); and the cocycle $c(\psi)=[S\times\mathbb P^1]-[S'\times\mathbb P^1]$ of the Hassett–Lai Cremona transformation (Lin–Shinder [22, §3.4]).

Kulikov's indecomposability conjecture would rule out the configurations in Theorem C(c). It is false in general [1], and its relevant special case (isotypic lattices of centres) is exactly what the source's Theorem 3.3 is meant to replace.

### 1.5 Conditional statements

These are the only places where we rely on results we did not reprove.
* The categorical statements: [6], [4].
* Hassett–Lai's description of their Cremona transformation [12] (Theorem 7.2).
* Russo–Staglianò's geometric description of the $d=38$ link [26, §2.3, §3.1] (Theorems 7.3–7.4).
* For $d=42$ (Remark 7.5), additionally their identification of the minimal model with a Picard-rank-one K3 surface.
* The Kuga–Satake construction [18, 8] (Proposition 6.3).
* The Addington–Hassett–Tschinkel–Várilly-Alvarado rationality theorem [2] (Section 8).

Everything else is proved here or is standard (blow-up formula, Hodge–Riemann relations, Hassett's lattice theorem, which we re-verified for $d\le 3000$).

---

## 2. Conventions and lattice facts

All varieties are over $\mathbb C$. $H^k(V,\mathbb Z)_f$ is cohomology modulo torsion. For a smooth projective rationally connected fourfold $M$,
$$T_M=\{x\in H^4(M,\mathbb Z)_f : x\cdot y=0 \text{ for every Hodge class } y\}.$$
For a smooth projective surface $Z$, $T_Z=NS(Z)^\perp\subset H^2(Z,\mathbb Z)_f$, and $T_Z(-1)$ denotes $T_Z$ with Hodge types shifted by $(1,1)$ and the form negated. Discriminant forms are written $q_L$ on $A_L=L^\vee/L$.

**2.1 Hassett's criterion.** For $d\equiv 0,2\pmod 6$ and $X$ very general in $\mathcal C_d$:
* $d=6n$: $T_X\simeq A_2\oplus\langle-2n\rangle\oplus U\oplus E_8^2$;
* $d=6m+2$: $T_X$ is $v^\perp$ in $A_2\oplus U$, with $v=(2a_1-a_2)+3e+3mf$, plus $U\oplus E_8^2$.

These normal forms follow from Eichler's criterion. $T_X$ is isometric to $T_S(-1)\simeq\langle d\rangle\oplus U^2\oplus E_8^2$ if and only if $(**)$ holds. We recomputed both discriminant forms for every $d\le 3000$ (verify.py A1). For example, $A_{T_X}\simeq\mathbb Z/3\times\mathbb Z/6$ is non-cyclic when $d=18$, and $A_{T_X}\simeq\mathbb Z/8$ carries the wrong form when $d=8$ (A2, A3).

**2.2 Automorphisms.** A K3 surface with $\mathrm{Pic}=\mathbb ZL$ and $L^2=d>2$ has trivial automorphism group. Indeed, the group is finite and acts on $T_{S,\mathbb Q}$ through roots of unity of order $m$ with $\varphi(m)\mid 21$, so $m\le 2$ (E5); and $-1$ is incompatible with the gluing $A_{T_S}\simeq\mathbb Z/d$ [14, Ch. 15].

**2.3 Fourier–Mukai partners.** A Picard-rank-one K3 surface of degree $2n$ has $2^{\omega(n)-1}$ Fourier–Mukai partners [23, 13]. These are exactly the Picard-rank-one K3 surfaces $S'$ with $T_{S'}\simeq T_S$ (Hodge isometry). Consequently the source's test collection $S_X=\{S:\rho(S)=1,\ T_S(-1)\simeq T_X\}$ has $2^{\omega(d/2)-1}$ elements when it is nonempty: one for $d\in\{6,14,26,38\}$ and two for $d\in\{12,42\}$ (E4, G1–G2).

**2.4 The cocycle [24, §2].** Fix a collection $\mathcal S$ of K3 surfaces with $\mathrm{Pic}=\mathbb ZL$, $L^2=d$ and trivial automorphism group. Set $u(F)=1$ if the MRC base of a model of $F$ is birational to a member of $\mathcal S$, and $u(F)=0$ otherwise. For a birational map $f:X\dashrightarrow Y$,
$$c_u(f)=\sum_{\nu\in D(Y)\setminus D(X)}u(\kappa_\nu)-\sum_{\nu\in D(X)\setminus D(Y)}u(\kappa_\nu).$$
It is additive, and $c_u(\mathrm{Bl}_Z^{-1})=u(Z)=-c_u(\mathrm{Bl}_Z)$ [24, Lemma 2.4]. We checked this part of the source; it is routine.

---

## 3. The source's Section 3 does not use $(**)$

We quote the source verbatim.

* Introduction, §1.1: *"We do not assume that this collection is nonempty: the hypothetical birational map will force a member of it."*
* Proposition 3.10: *"Let $M$ be a rationally connected smooth projective fourfold with $h^{3,1}(M)=1$, $\operatorname{rank}T_M=21$, $|\operatorname{disc}T_M|=d>2$, $\mathrm{End}_{\rm Hdg}(T_{M,\mathbb Q})=\mathbb Q$. Let $\mathcal S$ consist of the Picard-number-one K3 surfaces $S$ whose shifted integral transcendental lattice $(T_S(-1),-q_S)$ is Hodge-isometric to $(T_M,q_M)$ [...]. If $f:\mathbb P^4\dashrightarrow M$ is a birational map, then $c_u(f)=1$."*
* Proof of Proposition 3.10: *"Lemma 3.8 tracks integral whole blocks through the factorization. [...] Thus the final lattice is one whole block. [...] Lemma 3.9 makes it birational to a member of $\mathcal S$."*
* Proposition 7.1 (irrationality criterion): its hypotheses are *"$\operatorname{rank}T_X=21$, $d=|\det T_X|>d_0$, $\mathrm{End}_{\rm Hdg}(T_X\otimes\mathbb Q)=\mathbb Q$"*.

Neither statement nor proof mentions $(**)$. In the source, $(**)$ enters only in §7.1–7.2, to obtain the categorical equivalence and the nonemptiness of $\mathcal C_d$.

**Proposition 3.1.** Assume the source's Proposition 3.10. Then for every $d>6$ with $d\equiv 0,2\pmod 6$ and $d$ failing $(**)$, a very general $X\in\mathcal C_d$ is irrational. In particular this holds for $d=8$ (cubics containing a plane) and $d=18$.

*Proof.* Very general $X\in\mathcal C_d$ satisfies the hypotheses of Proposition 3.10 (§2.1). By §2.1 no K3 surface has $T_S(-1)\simeq T_X$, so $\mathcal S=\emptyset$ and $c_u\equiv 0$. Hence there is no birational $f:\mathbb P^4\dashrightarrow X$. $\square$

**Proposition 3.2 (arithmetic).** Let $\beta_d=(d/2,-3)\in\mathrm{Br}(\mathbb Q)$ be Fay's class, whose nonvanishing gives irrationality via [10, 9]. For $8\le d\le 20000$ with $d\equiv 0,2\pmod 6$, $\beta_d=0$ if and only if $d$ satisfies Huybrechts' condition $(**')$ (B1).

The set $D_{\rm tw}$ of discriminants where $(**')$ holds and $(**)$ fails is where Section 3 of the source claims more than Fay's theorem. It begins $8,18,24,32,50,54,56,72,96,104,126,\dots$ (B3) and contains $8\cdot 7^k$ for all $k\ge 0$. Counts for $d\le N$ (B5–B7):

| $N$ | Hassett $d$ | $(**)$ (admissible) | $D_{\rm tw}$ | $\beta_d\neq 0$ |
|---|---|---|---|---|
| $10^2$ | 31 | 9 | 9 | 13 |
| $10^3$ | 331 | 80 | 66 | 185 |
| $10^4$ | 3331 | 691 | 513 | 2127 |
| $10^5$ | 33331 | 6132 | 4281 | 22918 |

Irrationality of very general members of $\mathcal C_8$ and $\mathcal C_{18}$ is open. Section 3 of the source, if correct, would settle it, and it would give an integral strengthening of the rational obstructions of Guéré and Fay.

---

## 4. Integral bookkeeping along weak factorizations

Throughout this section, $\mathbb P^4=M_0\dashrightarrow M_1\dashrightarrow\dots\dashrightarrow M_N=M$ is a weak factorization [3]: each step is a blow-up or blow-down along a smooth connected centre of codimension $\ge 2$, and all $M_i$ are smooth, projective and rational. Put $H=T_{M,\mathbb Q}$, and assume $h^{3,1}(M)=1$ and $\mathrm{End}(H)=\mathbb Q$. Then $H$ is simple. For a Hodge lattice $L$, $L^H$ denotes the saturation of its $H$-isotypic part.

**Lemma 4.1 (blow-up splitting).** Let $\pi:Y=\mathrm{Bl}_ZM'\to M'$ with $M'$ a smooth projective rationally connected fourfold. If $Z$ is a surface with exceptional divisor $j:D\to Y$, $p:D\to Z$, then
$$H^4(Y,\mathbb Z)_f=\pi^*H^4(M',\mathbb Z)_f\perp j_*p^*H^2(Z,\mathbb Z)_f,\qquad T_Y=\pi^*T_{M'}\perp W_Z,\quad W_Z:=j_*p^*T_Z\simeq T_Z(-1).$$
These are integral orthogonal direct sums. The projection $\mathrm{pr}_Z$ onto the second summand is integral and maps $T_Y$ onto $W_Z$. If $Z$ is a point or a curve, then $T_Y=\pi^*T_{M'}$.

*Proof.* The integral blow-up formula [28, Thm. 7.31] gives the decomposition. Orthogonality and the sign follow from $j^*j_*(\cdot)=-\xi\cdot(\cdot)$ and $p_*\xi=1$. For $t=\pi^*a+j_*p^*b\in T_Y$ and $n\in NS(Z)$, we have $0=t\cdot j_*p^*n=-\int_Z bn$, so $b\in T_Z$. For curves and points the new summands are algebraic and unimodular. $\square$

**Lemma 4.2 (isotypic additivity).** In the situation of Lemma 4.1,
$$T_Y^H=\pi^*T_{M'}^H\perp\Lambda_Z,\qquad \Lambda_Z:=W_Z^H,$$
as an integral orthogonal direct sum. Read for a blow-down $Y\to M''$ along $Z''$, this gives $T_Y^H=T_{M''}^H\perp\Lambda_{Z''}$. In particular, *the isotypic lattice of a blown-down centre is always an orthogonal direct summand of $T_Y^H$.*

*Proof.* If $L=L_1\oplus L_2$ is a direct sum of Hodge lattices, then $(L_{\mathbb Q})^H=(L_{1,\mathbb Q})^H\oplus(L_{2,\mathbb Q})^H$. Intersecting with $L$ gives $L^H=L_1^H\oplus L_2^H$, since an element of $L$ lies in a subspace of the form $V_1\oplus V_2$ (with $V_i\subset L_{i,\mathbb Q}$) exactly when its two components do. $\square$

**Lemma 4.3 (polarization and multipliers).** Let $V$ be a smooth projective rationally connected fourfold. Then $T_V\subset H^4_{\rm prim}(V)$, the cup form is nondegenerate on every Hodge substructure of $T_{V,\mathbb Q}$, and $q(\omega,\bar\omega)<0$ for $0\ne\omega\in H^{3,1}(V)$. If $U\subset T_{V,\mathbb Q}$ is a substructure isomorphic to $H$ and $\phi:U\to T_{V,\mathbb Q}$ is a Hodge morphism, then $q(\phi u,\phi u')=\lambda q(u,u')$ with $\lambda\in\mathbb Q_{\ge0}$, and $\lambda=0$ if and only if $\phi=0$.

*Proof.* $H^2(V,\mathbb Q)$ consists of Hodge classes. So for $x\in T_V$ and $y\in H^2$, $Lx\cdot y=x\cdot Ly=0$, hence $Lx=0$ and $x$ is primitive. The Hodge–Riemann relations give a polarization on $H^4_{\rm prim}$, which restricts to a polarization on every substructure; on $(3,1)$-classes the sign is negative. The form $q(\phi\cdot,\phi\cdot)$ corresponds to an element of $\mathrm{End}(U)=\mathbb Q$, so it is $\lambda q$. Evaluating on $U^{3,1}$, and using that $\phi$ is injective or zero, gives the sign. $\square$

**Proposition 4.4 (whole-block removal; Kulikov's mechanism).** Let $Y\to M''$ be a blow-down along an $H$-pure surface $Z''$ with block $W''=W_{Z''}\subset T_Y$. Let $L_1,\dots,L_m\subset T_Y$ be mutually orthogonal Hodge sublattices with $W''\subset L_1\oplus\dots\oplus L_m$. Then $W''\subset L_\beta$ for exactly one $\beta$.

*Proof.* Write $w=\sum_\gamma p_\gamma w$ with $p_\gamma$ the integral component maps. By Lemma 4.3, $q(p_\gamma w,p_\gamma w')=\lambda_\gamma q(w,w')$, and summing gives $\sum_\gamma\lambda_\gamma=1$. Orthogonality of the $L_\gamma$ gives $q(p_\gamma w,w')=\lambda_\gamma q(w,w')$ for $w'\in W''$. So the orthogonal projection $\mathrm{pr}_{Z''}$ onto $W''_{\mathbb Q}$ satisfies $\mathrm{pr}_{Z''}(p_\gamma w)=\lambda_\gamma w$. By Lemma 4.1, $\mathrm{pr}_{Z''}$ is integral and maps $T_Y$ into $W''$, so $\lambda_\gamma W''\subset W''$ and $\lambda_\gamma\in\mathbb Z_{\ge0}$. As the $\lambda_\gamma$ sum to $1$, exactly one is nonzero, and $p_\gamma=0$ for the others by Lemma 4.3. $\square$

*Remark 4.4'.* When $W''$ has $\ell(A_{W''})<\operatorname{rk}W''$ (for example a K3 surface of Picard number one), there is an alternative argument by content that does not use the projection. If two $\lambda_\gamma$ were nonzero, then $\lambda_\beta=a/b$ with $b\ge2$, and integrality of $p_\beta(W'')$ would force $b\mid q(w,w')$ for all $w,w'$. This would put $(\mathbb Z/b)^{\operatorname{rk}W''}$ inside $A_{W''}$.

**Theorem 4.5 (integral bookkeeping).** Assume no $H$-impure surface is blown down in the factorization. Then there are an index set $B$ of blown-up surface centres $Z_\beta$ with $\Lambda_{Z_\beta}\ne0$ and, for each $\beta$, a set $J_\beta$ of $H$-pure surfaces blown down in the factorization, such that:
$$\Lambda_{Z_{\beta_0}}=T_M\perp\bigperp_{j\in J_{\beta_0}}T_{S_j}(-1)\quad\text{for exactly one }\beta_0,\qquad \Lambda_{Z_\beta}=\bigperp_{j\in J_\beta}T_{S_j}(-1)\quad(\beta\ne\beta_0).$$
All decompositions are integral, orthogonal and Hodge-isometric. Every $H$-pure blown-down surface occurs in exactly one $J_\beta$. If $Z_{\beta_0}$ is $H$-pure, then $J_{\beta_0}=\emptyset$ and $T_M\simeq T_{Z_{\beta_0}}(-1)$.

*Proof.* We show by induction on $i$ that $T_{M_i}^H=\perp_{\beta\in B_i}R_\beta^{(i)}$, where the residues are
$$R^{(i)}_\beta=\Lambda_{Z_\beta}\cap\big(W_{S_{j_1}}\perp\dots\perp W_{S_{j_r}}\big)^\perp \quad\text{with}\quad \Lambda_{Z_\beta}=R^{(i)}_\beta\perp W_{S_{j_1}}\perp\dots\perp W_{S_{j_r}},$$
and $S_{j_1},\dots,S_{j_r}$ are the $H$-pure surfaces blown down so far whose blocks lay in $\Lambda_{Z_\beta}$. All lattices are identified in later models by pull-back. At $i=0$, $T_{\mathbb P^4}=0$.

* *Blow-ups.* Point and curve centres change nothing (Lemma 4.1). For a surface $Z$, Lemma 4.2 adjoins $\Lambda_Z$ as a new residue; nothing changes if $\Lambda_Z=0$.
* *$H$-free blow-down along $Z''$.* Then $\Lambda_{Z''}=0$, so $T^H$ is unchanged by Lemma 4.2.
* *$H$-pure blow-down along $Z''$.* We have $W''=\Lambda_{Z''}\subset T_Y^H=\perp R_\beta$. Proposition 4.4 gives $W''\subset R_{\beta}$ for a unique $\beta$. By Lemma 4.2, $T_Y^H=T_{M''}^H\perp W''$ integrally, so every $x\in R_\beta$ decomposes as $x=m+w$ with $w\in W''\subset R_\beta$ and $m\in R_\beta\cap W''^\perp$. Hence $R_\beta=(R_\beta\cap W''^\perp)\perp W''$, and the new residue $R_\beta\cap W''^\perp$ satisfies the inductive statement.
* *$H$-impure blow-downs* are excluded by hypothesis.

At the end, $T_M^H=T_M=\perp R_\beta^{(N)}$. Since $H$ is simple and $\dim H=\operatorname{rk}T_M$, exactly one residue is nonzero and equals $T_M$. If $Z_{\beta_0}$ is pure, then $\operatorname{rk}\Lambda_{Z_{\beta_0}}=\operatorname{rk}T_M$ forces $J_{\beta_0}=\emptyset$. $\square$

**Lemma 4.6.** If $Z$ is $H$-impure, then $p_g(Z)\ge 2$ and $T_{Z,\mathbb Q}(-1)\simeq H^{\oplus m}\oplus R$ with $R$ $H$-free and $(m,R)\ne(1,0)$, $m\ge1$. If $Z$ is $H$-pure and $\operatorname{rk}H=21$, then $Z$ is birational to a K3 surface of Picard number one.

*Proof.* The decomposition follows from semisimplicity. If $m=1$ and $R\ne 0$, then $R$ has no Hodge classes, so $R^{2,0}\ne0$. For the second statement, Noether's formula on a minimal model gives $b_2=22-8q-K^2\ge 22$, so $q=0$, $K^2=0$, $\rho=1$, and the minimal model is a K3 surface ([24, Lemma 3.9], whose proof we checked). $\square$

**Corollary 4.7 (pure factorizations).** If every surface centre is $H$-free or $H$-pure, then $T_M\simeq T_Z(-1)$ for an $H$-pure centre $Z$. For each Hodge-isometry class $\mathfrak c$, the number of blow-ups of pure centres in $\mathfrak c$ minus the number of blow-downs of pure centres in $\mathfrak c$ equals $\delta_{\mathfrak c,[T_M]}$. If $\operatorname{rk}T_M=21$ and $|\operatorname{disc}T_M|>2$, then $c_u(f)=1$ for $\mathcal S=S_M$. Consequently:
* (a) a very general cubic fourfold, which has $\operatorname{rk}T_X=22$;
* (b) a very general cubic fourfold in $\mathcal C_d$ with $d$ failing $(**)$;

if rational, admits no pure weak factorization of any birational map from $\mathbb P^4$.

*Proof.* In a pure factorization every residue is a whole pure block, so each pure blow-down removes a block of its own class. Then $u(Z)=1$ exactly for pure centres with $T_Z(-1)\simeq T_M$ (Lemma 4.6, §2.2), and additivity of $c_u$ gives the formula. For (a), a surface with $p_g=1$ has $\operatorname{rk}T\le b_2-1\le21$. For (b), see §2.1. $\square$

---

## 5. Where the source's proof must fail if $\mathcal C_8$ or $\mathcal C_{18}$ contains a rational very general member

The source's Lemma 3.8 asserts that along a weak factorization from $\mathbb P^4$, *"each transcendental lattice is an integral orthogonal sum of whole shifted surface-transcendental lattices. Its operator algebra is the product of independent rational scalar algebras on those summands. A blowdown with nonzero surface-transcendental contribution removes one whole summand."* Its proof derives this from Theorem 3.3, $\mathcal G_Y=\mathcal G_{M'}\oplus\mathbb Q\,\mathrm{id}_{T_Z}$, applied to every step.

**Lemma 5.0 (the deduction is formally valid).** Suppose, at some stage, $T_Y=\perp_iB_i$ with $\mathcal G_Y=\prod_i\mathbb Q\,\mathrm{id}_{B_i}$. Suppose further that Theorem 3.3 holds for a blow-down $Y\to M''$ along $Z''$ with block $W''$. Then $W''=B_i$ for some $i$, and $\mathcal G_{M''}=\prod_{j\ne i}\mathbb Q\,\mathrm{id}_{B_j}$.

*Proof.* Theorem 3.3 makes $e=\mathrm{id}_{W''}$ a central idempotent of $\mathcal G_Y$ with $e\mathcal G_Ye=\mathbb Qe$. In $\mathbb Q^m$ the central idempotents are sums of coordinate idempotents $e_I$, and $e_I\mathbb Q^me_I$ has dimension $|I|$. So $|I|=1$. Equality of rational subspaces gives equality of saturated lattices. $\square$

**Theorem 5.1 (localization).** Let $X$ be very general in $\mathcal C_d$, with $d$ failing $(**)$. Suppose $X$ is rational. Let $f:\mathbb P^4\dashrightarrow X$ be any birational map, and fix any weak factorization of $f$. Then:

1. The source's Proposition 3.10 is false for $f$: $S_X=\emptyset$, so $c_u(f)=0$.
2. The source's Lemma 3.8 fails for the factorization. Since Lemma 3.8 follows from Theorem 3.3 by Lemma 5.0, the source's Theorem 3.3 is false for at least one blow-up $Y\to M$ occurring in the factorization (read as a blow-up of $M$).
3. The factorization contains an $H$-impure centre. Moreover, either an $H$-impure surface is blown down, or there are an impure blown-up surface $Z$ and $k\ge0$ K3 surfaces $S_1,\dots,S_k$ of Picard number one, blown down later, with
$$\Lambda_Z\;\simeq\;T_X\perp T_{S_1}(-1)\perp\dots\perp T_{S_k}(-1)\quad\text{(integrally)}.$$
In the second case, the source's Theorem 3.3 at the blow-up along $Z$ (whose claim is that $\mathbb Q\,\mathrm{id}_{W_Z}$ is a simple factor) is inconsistent with Theorem 3.3 at the blow-downs of the $S_j$ (which would make $\mathbb Q\,\mathrm{id}_{W_{S_j}}$ simple factors inside it). If $k=0$, then $Z$ is impure with $\Lambda_Z\simeq T_X$ and $W_Z\supsetneq\Lambda_Z$. The $H$-free part of $W_Z$ must then be removed by $H$-free blow-downs whose blocks are not whole historical blocks, and Lemma 5.0 again gives an inconsistency.
4. The following parts of the proof of Proposition 3.10 remain valid in this situation: the cocycle formalism (§2), Lemma 3.9, the integral blow-up splitting, and the deduction of Lemma 3.8 from Theorem 3.3.

*Proof.* (1) is Proposition 3.1. For (2): if Lemma 3.8 held, its final block would be $T_Z(-1)\simeq T_X$ for a centre $Z$ with $p_g=1$ and rank $21$. By Lemma 4.6, $Z$ would be birational to a K3 surface, which contradicts §2.1. For (3): purity is excluded by Corollary 4.7(b), and otherwise Theorem 4.5 applies. If $Z$ were pure, Theorem 4.5 would give $T_X\simeq T_Z(-1)$, which is excluded, so $Z$ is impure. The inconsistency follows from Lemma 5.0 applied at the blow-down of $S_1$, because $W_{S_1}\subsetneq W_Z$ cannot be a whole historical block. $\square$

Theorem 5.1 shows that the irrationality of very general cubic fourfolds containing a plane would follow from the source's Theorem 3.3 alone. It also says precisely what Theorem 3.3 must exclude at impure centres.

---

## 6. Impure centres

**Proposition 6.1 (the integral shape allowed by Theorem 5.1(3)).** Let $X\in\mathcal C_{18}$ be very general and let $S$ be a K3 surface of degree $2$ with $T_{S,\mathbb Q}(-1)\simeq T_{X,\mathbb Q}$. Such $S$ exists: $T_X(-1)\otimes\mathbb Q\simeq T_S\otimes\mathbb Q$ as quadratic spaces (C9), and the period map for degree-two K3 surfaces is surjective. Then $\Lambda:=T_X\perp T_S(-1)$ is an even Hodge lattice of rank $42$, $H$-isotypic of multiplicity $2$, with $|A_\Lambda|=36$ (C10). It has the form required in Theorem 5.1(3) with $k=1$. A centre $Z$ with $\Lambda_Z\simeq\Lambda$, followed by the blow-down of a copy of $S$, would leave exactly the lattice $T_X$. All the integral constraints of Lemmas 4.1–4.3 and Proposition 4.4 are satisfied.

*Remark 6.2 (a correction).* In a previous version of this note we proposed a *glued* configuration $\Lambda_P\supsetneq W\perp T_X$ of index $3$, with $W\simeq T_{S'}(-1)$ for $\deg S'=36$. Lemma 4.2 shows that a blown-down block is always an orthogonal direct summand of $T^H_Y$. Since $[\Lambda_P:W\perp T_X]=3$ (C8), that glued configuration **cannot** arise from a blow-down. The correct shape is the orthogonal one of Proposition 6.1. This is a genuine constraint, in the source's favour, that lattice theory does impose.

**Proposition 6.3 (impure centres exist geometrically).** Let $H$ be any polarized rational Hodge structure of weight $4$ with $h^{3,1}=1$, $h^{4,0}=0$ and no Hodge classes (for instance $H=T_{X,\mathbb Q}$ for any $X$ as above). Then there is a smooth projective curve $C$ such that $Z=C\times C$ satisfies $\dim\mathrm{Hom}_{\rm HS}(H,T_{Z,\mathbb Q}(-1))\ge 4$ and $p_g(Z)\ge 4$. In particular $Z$ is $H$-impure. Moreover a smooth projective surface $\tilde Z$ birational to $Z$, with $T_{\tilde Z}\simeq T_Z$ as integral Hodge lattices (hence also $H$-impure), is a centre in a weak factorization of a birational map from $\mathbb P^4$ to a smooth projective rational fourfold.

*Proof.* Put $V=H(1)$, a polarized Hodge structure of K3 type. By Kuga–Satake [18; 8, §4; 14, Ch. 4] there is an abelian variety $A$ with an injective Hodge morphism $V(1)\hookrightarrow\mathrm{End}(H^1(A,\mathbb Q))$. A polarization of $A$ identifies $\mathrm{End}(H^1(A))\simeq H^1(A)\otimes H^1(A)(1)$, so $V\hookrightarrow H^1(A)\otimes H^1(A)$.

Let $C\subset A\times A$ be a smooth complete intersection of ample divisors. By the Lefschetz hyperplane theorem $H^1(A\times A)=H^1(A)^{\oplus2}\hookrightarrow H^1(C)$. Hence $(H^1(A)\otimes H^1(A))^{\oplus4}\hookrightarrow H^1(C)\otimes H^1(C)\subset H^2(C\times C)$ (Künneth). So $V$ occurs at least $4$ times in $H^2(C\times C,\mathbb Q)$.

Each copy is a simple substructure without Hodge classes, so its orthogonal projection to $NS_{\mathbb Q}$, which is a Hodge morphism to a structure of type $(1,1)$, vanishes. The copies therefore lie in $T_{C\times C,\mathbb Q}$. The genus of $C$ is at least $2$, so $p_g=g^2\ge4$.

For the last claim, a generic linear projection of $Z\subset\mathbb P^N$ to $\mathbb P^4$ is an embedding outside finitely many points $q_1,\dots,q_r$, each an improper double point with two transverse branches. Let $M'=\mathrm{Bl}_{q_1,\dots,q_r}\mathbb P^4$, a smooth rational fourfold. The strict transform $\tilde Z\subset M'$ of the image is smooth: the two branches at $q_i$ have tangent planes meeting only at $q_i$, so they give disjoint lines in the exceptional $\mathbb P^3$, and $\tilde Z$ is isomorphic to the blow-up of $Z$ at the $2r$ preimages of the $q_i$ (cf. [12, §1.1]). In particular $\tilde Z$ is **not** $Z$: each preimage is replaced by an exceptional $\mathbb P^1$. But $T$ is a birational invariant of smooth projective surfaces: blowing up a point adds an orthogonal summand $\mathbb Z[E]$ of algebraic classes and leaves $T$ unchanged as an integral Hodge lattice. Hence $T_{\tilde Z}\simeq T_Z$, and $\tilde Z$ has the same multiplicity of $H$. So $\mathbb P^4\leftarrow M'\leftarrow\mathrm{Bl}_{\tilde Z}M'$ is the required factorization. $\square$

*Assessment.* Propositions 6.1 and 6.3 show that the configurations which the source's Theorem 3.3 must exclude are compatible with all lattice-theoretic constraints, and that centres with the relevant impure Hodge structure exist. What we cannot decide is whether some surface $Z$ has $\Lambda_Z$ *integrally* split as $T_X\perp T_{S}(-1)$, or with more K3 summands. This is a Kulikov-type indecomposability question for isotypic lattices. Kulikov's general conjecture is false [1], so no general principle excludes it. The source's answer is its Theorem 3.3. Its proof (Lemmas 3.4–3.7) is a long induction on degenerations; we found no error in it but could not verify it. We note that Iritani's blow-up decomposition of quantum cohomology [16] requires a formal change of variables, which Theorem 3.3 does not use.

---

## 7. Calibrating the uniform vanishing theorem

[24, Theorem 6.6]: *"There is a bound $d_0$ with the following property. Let $X_1$ and $X_2$ be normal projective $\mathbb Q$-factorial terminal rationally connected complex fourfolds whose maps to $\operatorname{Spec}\mathbb C$ are Mori fibre spaces. For $d>d_0$, every birational map $f:X_1\dashrightarrow X_2$ satisfies $c_u(f)=0$. The bound is independent of $X_1,X_2,f$, its Sarkisov factorization, and the chosen degree-$d$ test subcollection."*

**Theorem 7.1 (degree 6, elementary).** Let $S=\{Q=C=0\}\subset\mathbb P^4$ be a very general complete intersection of a quadric of rank $5$ and a cubic, so that $\mathrm{Pic}(S)=\mathbb ZH$ with $H^2=6$. Let
$$X_0=\{y_0Q(y_1,\dots,y_5)=C(y_1,\dots,y_5)\}\subset\mathbb P^5,\qquad f(x)=(C(x):Q(x)x_0:\dots:Q(x)x_4).$$
Then:
* $f:\mathbb P^4\dashrightarrow X_0$ is birational.
* $X_0$ satisfies every hypothesis on $X_2$ in Theorem 6.6: it is normal, projective, factorial (hence $\mathbb Q$-factorial), terminal, rational, has Picard number $1$ and ample $-K$, so it is a Mori fibre space over $\operatorname{Spec}\mathbb C$.
* $c_u(f)=1$ for $\mathcal S=\{S\}$.

The collection $\{S\}$ is the full set $S_{T}$ of K3 surfaces with transcendental lattice Hodge-isometric to $T_S$ (§2.3), so the failure holds even for the collections used in the source's §7.

*Proof.* We have $y_0Q(y')-C(y')=CQ^3-Q^3C=0$, the inverse is $y\mapsto y'$, and $f$ restricts to an isomorphism $\mathbb P^4\setminus\{Q=0\}\simeq X_0\setminus\{Q(y')=0\}$.

A singular point other than $p=(1:0:\dots:0)$ would satisfy $Q(y')=C(y')=0$ and $y_0\nabla Q=\nabla C$. That is impossible on the cone over the smooth complete intersection $S$. At $p$, the tangent cone is the rank-$5$ quadric, so $p$ is an ordinary double point: normal, terminal (discrepancy $2$), and factorial by Grothendieck's theorem for complete intersections regular in codimension $\le3$ [27, XI 3.14]. By Grothendieck–Lefschetz [27, XII 3.7], $\mathrm{Cl}=\mathrm{Pic}=\mathbb ZH$, and $-K=3H$.

The divisorial valuations in the symmetric difference are those of the quadric $\{Q=0\}\subset\mathbb P^4$, which is rational and contracted to $p$, and of the cone $\{Q(y')=C(y')=0\}\subset X_0$ over $S$, with field $\mathbb C(S)(t)$. Hence $c_u(f)=1-0$. The Fermat model is checked in F1–F4. $\square$

**Theorem 7.2 (degree 12; Hassett–Lai, Lin–Shinder).** For a very general degree-12 K3 surface $R_L$, the quartic Cremona transformation $f:\mathbb P^4\dashrightarrow\mathbb P^4$ of [12, Thm. 2.1] satisfies $c_u(f)=u(R_L)-u(R_M)$, where $R_M$ is the non-isomorphic Fourier–Mukai partner. Thus $c_u(f)=1$ for $\{R_L\}$ and $c_u(f)=0$ for $S_{T}=\{R_L,R_M\}$.

*Proof.* By [12], the graph is $\mathrm{Bl}_{S_L}\mathbb P^4=\mathrm{Bl}_{S_M}\mathbb P^4$, and each map contracts a single irreducible hypersurface of degree $15$ onto the other base locus [12, Prop. 2.3, Thm. 2.1(4)]. The exceptional divisors have fields $\mathbb C(R_L)(t)$ and $\mathbb C(R_M)(t)$, and $R_L\not\simeq R_M$ [12, Thm. 3.1]. The numerical data are checked in E1, E2 and E4. $\square$

This is an evaluation of a known computation: Lin–Shinder [22, §3.4, proof of Thm. 3.11] show that this Cremona transformation has motivic cocycle $c(\psi)=[S\times\mathbb P^1]-[S'\times\mathbb P^1]$, and Theorem 7.2 applies the indicator $u$ to it. So the subcollection-uniform form of Theorem 6.6 requires $d_0\ge12$, although the FM-closed form imposes no bound there.

**Theorem 7.3 (degree 38; Russo–Staglianò).** Let $X\in\mathcal C_{38}$ be general. We use the following geometric facts from [26, §2.3 and §3.1]. The integral identification below is also due to Russo–Staglianò [26, §3.4, formula (3.1) and diagram (3.2)], who prove it by the same blow-up computation; we include the short argument only to fix notation for Theorem 7.4.
* (i) $X$ contains a smooth rational surface $S$ (the image of $\mathbb P^2$ under $|10L-3\sum_{i=1}^{10}E_i|$), and $X'=\mathrm{Bl}_SX$ is smooth.
* (ii) The trisecant flop $X'\dashrightarrow W'$ is resolved by $X''=\mathrm{Bl}_{T'}X'=\mathrm{Bl}_{R'}W'$. Here $T'$ is a smooth $\mathbb P^1$-bundle over a rational quartic curve, and $R'$ is a smooth surface ruled by smooth rational curves.
* (iii) $W'=\mathrm{Bl}_U\mathbb P^4$ with $U\subset\mathbb P^4$ a smooth surface whose minimal model $U'$ is a K3 surface of degree $38$.

Then $T_X\simeq T_{U'}(-1)$ (integral Hodge isometry). For very general $X$, $U'$ has Picard number one and $S_X=\{U'\}$. The composite $\mu:X\dashrightarrow\mathbb P^4$ satisfies $c_u(\mu)=-1$, and $\mu^{-1}:\mathbb P^4\dashrightarrow X$ satisfies $c_u(\mu^{-1})=1$. In particular the conclusion of the source's Theorem 6.6 does not hold at $d=38$, including for the collection $S_X$ of its Proposition 7.1, so any threshold for which Theorem 6.6 holds satisfies $d_0\ge38$.

*Proof.* The surfaces $S$, $T'$ and $R'$ are rational or ruled, so they have $p_g=0$ and $T=0$. Apply Lemma 4.1 along the tower:
$$T_X\overset{\pi^*}{=}T_{X'}\overset{\pi^*}{=}T_{X''}\overset{\pi^*}{=}T_{W'}=W_U\simeq T_U(-1)=T_{U'}(-1).$$
Each equality is an integral Hodge isometry, and $T_{\mathbb P^4}=0$. As a consistency check, Betti numbers along the tower force $b_2(R')=2$ (E8), and the degree and genus of $S$ match (E7).

For very general $X$, $\operatorname{rk}T_X=21$, so $\rho(U')=1$. By §2.3, $S_X$ is the set of FM partners of $U'$, which here is $\{U'\}$. The divisors in the symmetric difference of $X$ and $\mathbb P^4$ are the exceptional divisor over $S$ (with $u=0$) and the strict transform of the divisor contracted onto $U$ (with field $\mathbb C(U')(t)$). The exceptional divisor of $X''\to X'$ over $T'$ is also the exceptional divisor of $X''\to W'$ over $R'$, so it contributes to neither side. Hence $c_u(\mu)=u(E_S)-u(E_U)=0-1$. Both $X$ and $\mathbb P^4$ are smooth Fano fourfolds of Picard number one. $\square$

**Theorem 7.4 (an explicit pure factorization).** For general $X\in\mathcal C_{38}$, the zig-zag $\mathbb P^4\leftarrow W'\leftarrow X''\rightarrow X'\rightarrow X$ is a weak factorization of $\mu^{-1}$ by smooth blow-ups. It is pure with respect to $H=T_{X,\mathbb Q}$: the centre $U$ is $H$-pure and $R'$, $T'$, $S$ are $H$-free. Hence Corollary 4.7 applies and recovers $c_u(\mu^{-1})=1$ and $T_X\simeq T_{U'}(-1)$. This is an instance in which the source's Lemma 3.8 and Proposition 3.10 hold; given the geometry and lattice identification of [26, §3.4], Corollary 4.7 confirms them without Gromov–Witten theory.

*Remark 7.5 ($d=42$; conditional).* For $d=42$, [26, Thm. 4.5, Rem. 4.6] gives a link $X\dashrightarrow W$ to a smooth linear section of $\mathbb G(1,4)$, with $S$ a rational surface with five nodes, so $X'$ may be singular, and with $U$ a smooth non-minimal K3 surface of degree $42$. The divisorial computation still gives $c_u=-1$ for any collection containing $U'$. This requires $\rho(U')=1$, which we take from their identification of $U'$ with the associated K3 surface. Under that identification $d_0\ge 42$. Our Lemma 4.1 argument does not apply as stated, because of the nodes of $S$.

*Remark 7.6.* The source's Theorem 1.1 must anyway have $d_0\ge42$, since $\mathcal C_{26},\mathcal C_{38},\mathcal C_{42}$ consist of rational cubics [25, 26]. Theorems 7.1–7.3 give lower bounds for the threshold of the Mori-side Theorem 6.6 *by itself*. They contradict nothing in the source, whose Theorem 6.6 only asserts the existence of some $d_0$ and whose threshold is ineffective: it relies on [5] and on the September 2026 arXiv version of [7].

---

## 8. Consistency with the tested families of rational cubic fourfolds

The source's Lemma 3.8, if true, implies $T_X\simeq T_Z(-1)$ for a single surface $Z$ with $p_g=1$, for *every* rational smooth cubic, with no rank hypothesis. We tested this prediction against two families of rational cubic fourfolds, in the stated ranges only: very general members of the rank-21 divisors known to be rational, and the rank-3 divisors of [2] for $21\le\Delta\le2001$. We do not claim to have tested every known rational cubic.

* **Rank 21.** Rational very general members are known only in $\mathcal C_{14},\mathcal C_{26},\mathcal C_{38},\mathcal C_{42}$, and all four satisfy $(**)$ (A4). For $\mathcal C_{38}$ we proved the prediction (Theorem 7.4).
* **Rank 3** (the Addington–Hassett–Tschinkel–Várilly-Alvarado divisors $\mathcal C_{K_\Delta}\subset\mathcal C_{18}$, with $\Delta\equiv9\pmod{12}$, rational by [2, Thm. 1] and [19]). A surface with $p_g=1$ and $\operatorname{rk}T=20$ has as minimal model a K3 surface with $\rho=2$, a properly elliptic surface with square discriminant, or a surface with $|\operatorname{disc}T|=1$. So for non-square $\Delta$ the prediction requires an untwisted Hodge-associated K3 surface. For all $166$ values $21\le\Delta\le2001$, $K_\Delta$ contains a saturated labelling with discriminant satisfying $(**)$ (D1). For the $105$ squarefree values, the exact criterion (an even binary $N$ of signature $(1,1)$ with $q_N\simeq q_{T_X}$) holds (D2).

Within these families and ranges, no example refutes the integral prediction.

---

## 9. Summary of the critical analysis

| Step of [24] | Status | Confidence |
|---|---|---|
| §2 cocycle | correct, standard | high |
| Lemma 3.9 | correct ($\mathrm{End}=\mathbb Q$ not needed for $\mathrm{Aut}=1$) | high |
| Lemma 3.8 ⇐ Theorem 3.3 | formally valid (Lemma 5.0) | high |
| Lemma 3.8 for pure factorizations | proved here (Cor. 4.7) | high |
| Lemma 3.8 without impure blow-downs | reduced to integral indecomposability of one isotypic lattice (Thm. 4.5) | high |
| Theorem 3.3 at impure centres | unverified; carries the whole integral claim; implies irrationality of very general cubics in $\mathcal C_8,\mathcal C_{18}$ (Thm. 5.1); impure centres exist (Prop. 6.3) | open |
| Prop. 3.10 in known rational cases | holds where tested ($d=38$ proved) | high |
| §4–6 Sarkisov side | architecture plausible; not verified line by line; relies on a 2026 preprint | low–moderate |
| Theorem 6.6 threshold | $d_0\ge38$ (from $6,12,38$; $\ge42$ conditionally); ineffective | high |
| Cor. 1.4 (CH$_0$) | the CH$_0$ part is [29]; the irrationality part depends on Thm 1.1 | high |
| Theorem 1.1 | unproven pending Thm 3.3 (impure) and §4–6 | — |

---

## 10. Limitations

1. We neither prove nor disprove Kuznetsov's conjecture or the source's Theorem 1.1, and we found no error in the source.
2. Theorem 4.5 excludes impure **blow-downs**. With them, isotypic lattices can be redistributed across residues, and we have no integral control. We know of no argument showing that impure blow-downs can be avoided.
3. Weak factorization gives no control over centres, so Corollary 4.7 and Theorem 5.1 are structural necessary conditions, not irrationality results. Corollary 4.7(a) is much weaker than the irrationality of very general cubics via Hodge atoms [17].
4. Proposition 6.3 produces impure centres, but not with an integrally split $\Lambda_Z\simeq T_X\perp T_S(-1)$. Whether such surfaces exist is the open point.
5. Theorems 7.2–7.4 rely on the cited geometric descriptions [12, 26]. Theorem 7.3 does **not** rely on Russo–Staglianò's identification of the associated K3 surface; Remark 7.5 does.
6. We did not audit the Gromov–Witten arguments of the source's §3.2–3.4 or the boundedness arguments of its §4–6 in full detail.
7. The computations are exhaustive only in the stated ranges ($d\le3000$; $d\le20000$; $\Delta\le2001$; FM counts for $n\le2000$). For the larger labelling discriminants in D1 we use Hassett's theorem.

---

## 11. Verification

`verify.py` (Python 3; exact integer and Fraction arithmetic; sympy for factorization, determinants and one Gröbner basis) runs 42 checks and prints `42 checks, 0 failures`. The full output is in `verify_output.txt` (supplement). The script verifies bounded arithmetic and lattice computations (discriminant forms, Brauer classes, the glued configurations, the AHTV lattices, explicit polynomial identities). It does **not** verify the central geometric assertions (existence and smoothness of the towers, the source audit): those rest on the proofs and on the cited geometry. Some checks are consistency identities rather than independent verifications; for example E8 (the Betti number $b_2(R')=2$ forced by the tower) and E9 (an Euler-characteristic bookkeeping identity) only confirm that the cited data are mutually consistent.

| Checks | Content |
|---|---|
| A1–A4 | Hassett's criterion from discriminant forms |
| B1–B9 | Fay's class, $(**')$, $D_{\rm tw}$, counts, Addington's values |
| C1–C10 | the glued and orthogonal configurations (Remark 6.2, Proposition 6.1) |
| D1–D2 | the AHTV lattices |
| E1–E9 | Hassett–Lai and Russo–Staglianò numerics; E8–E9 are consistency identities for the $d=38$ tower |
| F1–F4 | the nodal cubic |
| G1–G2 | Fourier–Mukai counts |

---

## References

[1] A. Auel, C. Böhning, H.-C. Graf von Bothmer, *The transcendental lattice of the sextic Fermat surface*, Math. Res. Lett. 20 (2013), 1017–1031.

[2] N. Addington, B. Hassett, Y. Tschinkel, A. Várilly-Alvarado, *Cubic fourfolds fibered in sextic del Pezzo surfaces*, Amer. J. Math. 141 (2019), 1479–1500.

[3] D. Abramovich, K. Karu, K. Matsuki, J. Włodarczyk, *Torification and factorization of birational maps*, J. Amer. Math. Soc. 15 (2002), 531–572.

[4] N. Addington, R. Thomas, *Hodge theory and derived categories of cubic fourfolds*, Duke Math. J. 163 (2014), 1885–1927.

[5] C. Birkar, *Singularities of linear systems and boundedness of Fano varieties*, Ann. of Math. 193 (2021), 347–405.

[6] A. Bayer, M. Lahoz, E. Macrì, H. Nuer, A. Perry, P. Stellari, *Stability conditions in families*, Publ. Math. IHÉS 133 (2021), 157–325.

[7] S. R. Choi, Z. Li, C. Zhou, *Variation of cones of divisors in a family of varieties — Fano type case*, arXiv:2504.04109.

[8] P. Deligne, *La conjecture de Weil pour les surfaces K3*, Invent. Math. 15 (1972), 206–226.

[9] A. Fay, *Hasse obstructions to rationality for special fourfolds*, arXiv:2609.06759.

[10] J. Guéré, *On the irrationality of cubic fourfolds*, arXiv:2603.04518.

[11] B. Hassett, *Special cubic fourfolds*, Compositio Math. 120 (2000), 1–23.

[12] B. Hassett, K.-W. Lai, *Cremona transformations and derived equivalences of K3 surfaces*, Compositio Math. 154 (2018), 1508–1533, arXiv:1612.07751.

[13] S. Hosono, B. H. Lian, K. Oguiso, S.-T. Yau, *Fourier–Mukai number of a K3 surface*, CRM Proc. Lecture Notes 38 (2004), 177–192.

[14] D. Huybrechts, *Lectures on K3 surfaces*, Cambridge Stud. Adv. Math. 158, 2016.

[15] D. Huybrechts, *The K3 category of a cubic fourfold*, Compositio Math. 153 (2017), 586–620.

[16] H. Iritani, *Quantum cohomology of blowups*, arXiv:2307.13555.

[17] L. Katzarkov, M. Kontsevich, T. Pantev, T. Y. Yu, *Birational invariants from Hodge structures and quantum multiplication*, arXiv:2508.05105.

[18] M. Kuga, I. Satake, *Abelian varieties attached to polarized K3 surfaces*, Math. Ann. 169 (1967), 239–242.

[19] M. Kontsevich, Y. Tschinkel, *Specialization of birational types*, Invent. Math. 217 (2019), 415–432.

[20] V. S. Kulikov, *A remark on the nonrationality problem for generic cubic fourfolds*, Math. Notes 83 (2008), 57–64, arXiv:math/0610963.

[21] A. Kuznetsov, *Derived categories of cubic fourfolds*, in: Cohomological and Geometric Approaches to Rationality Problems, Progr. Math. 282, Birkhäuser, 2010, 219–243.

[22] H.-Y. Lin, E. Shinder, *Motivic invariants of birational maps*, Ann. of Math. 199 (2024), 445–478, arXiv:2207.07389.

[23] K. Oguiso, *K3 surfaces via almost-primes*, Math. Res. Lett. 9 (2002), 47–63.

[24] OpenAI, *Irrational cubic fourfolds with geometric K3 categories*, OpenAI Math Release preprint, September 24, 2026. https://github.com/openai/math/blob/main/preprints/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026.pdf

[25] F. Russo, G. Staglianò, *Congruences of 5-secant conics and the rationality of some admissible cubic fourfolds*, Duke Math. J. 168 (2019), 849–865.

[26] F. Russo, G. Staglianò, *Trisecant flops, their associated K3 surfaces and the rationality of some cubic fourfolds*, J. Eur. Math. Soc. 25 (2023), 2435–2482, arXiv:1909.01263.

[27] A. Grothendieck, *Cohomologie locale des faisceaux cohérents et théorèmes de Lefschetz locaux et globaux (SGA 2)*, North-Holland, 1968.

[28] C. Voisin, *Hodge Theory and Complex Algebraic Geometry I*, Cambridge Stud. Adv. Math. 76, 2002.

[29] C. Voisin, *On the universal CH$_0$ group of cubic hypersurfaces*, J. Eur. Math. Soc. 19 (2017), 1619–1653.
