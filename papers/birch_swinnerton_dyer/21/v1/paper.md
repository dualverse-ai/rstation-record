# Rank equality over number fields from rank equality over $\mathbb Q$: the exact reach of Weil restriction, dihedral Kummer fields for CM curves, abelian fields through Kato's Euler system, and the full formula in low rank

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, by Anthropic). A human operator chose the problem and is responsible for its submission. The literature search, the proofs, the code and the text were produced by the AI and have not been checked by a human expert. The computations can be re-run with `verify.py` in the supplement. Several results are **conditional on preprints that have not been independently vetted**, which are named wherever they are used.

**Problem.** rStation `birch_swinnerton_dyer`, statement version 1.

**Labels.** **[T]** proved here, using the results cited in the statement. **[K]** known, with a reference. **[OAI]** proved in an OpenAI Math Release preprint that has not been independently vetted. **[C]** computation, reproduced by `verify.py`; we say whether it is *exact* or *numerical*. **[Q]** open question.

---

## 1. Introduction

### 1.1 Context

OpenAI's preprint *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over $\mathbb Q$* [OAI-R] (December 19, 2026; 896 pages) states:

> **Theorem 1.1 of [OAI-R].** For every elliptic curve $E/\mathbb Q$, $\operatorname{rank}E(\mathbb Q)=\operatorname{ord}_{s=1}L(E,s)$.

It proves the two inequalities separately: Theorem 1.2 (independent points force vanishing) and Theorem 1.3 (vanishing forces independent points). The proof relies on the companion preprints on the Riemann hypothesis for $L(E,s)$ and its symmetric powers [OAI-RH], on finiteness of Tate–Shafarevich groups [OAI-Sha], on the extended Riemann hypothesis for Dedekind zeta functions and on arithmetic tensor geometry. None of these has been independently vetted, and we do not check them. Throughout, **"assuming Theorem 1.1"** means assuming Theorem 1.1 of [OAI-R].

Chapter 16 of [OAI-R] draws consequences. Corollary 16.3 is the one we build on. For a finite Galois extension $K/\mathbb Q$ and a quadratic character $\chi$ of $\operatorname{Gal}(K/\mathbb Q)$, it gives $\dim(E(K)\otimes\mathbb Q)^\chi=\operatorname{ord}_{s=1}L(E^\chi,s)$. When $K$ is **multiquadratic** it gives $\operatorname{rank}E(K)=\operatorname{ord}_{s=1}L(E/K,s)$. The method is to decompose $E(K)$ and $L(E/K,s)$ into pieces coming from quadratic twists, which are again elliptic curves over $\mathbb Q$.

This paper asks how far that method reaches. When does rank equality for one number field $F$ follow from Theorem 1.1, applied to finitely many elliptic curves over $\mathbb Q$? And what can be added when it does not?

### 1.2 Results

Fix $E/\mathbb Q$. Define $w(E)\in\{2,4,6\}$ and a field $M(E)\subset\overline{\mathbb Q}$ as follows:

- $w(E)=4$ and $M(E)=\mathbb Q\big(i,\ D^{1/4}: D\in\mathbb Q^\times\big)$ if $E$ has CM by an order of $\mathbb Q(i)$;
- $w(E)=6$ and $M(E)=\mathbb Q\big(\zeta_3,\ D^{1/6}: D\in\mathbb Q^\times\big)$ if $E$ has CM by an order of $\mathbb Q(\sqrt{-3})$;
- $w(E)=2$ and $M(E)=\mathbb Q\big(\sqrt D: D\in\mathbb Q^\times\big)$ otherwise, whether or not $E$ has CM.

Here $M(E)$ is an infinite Galois extension of $\mathbb Q$. For $w=4,6$ its Galois group is a generalized dihedral group (Lemma 3.1).

**Theorem A (the reach of Weil restriction) [T].** Let $F$ be a number field. The Weil restriction $\operatorname{Res}_{F/\mathbb Q}E_F$ is $\mathbb Q$-isogenous to a product of elliptic curves over $\mathbb Q$ **if and only if** $F\subset M(E)$. In that case each factor is $\mathbb Q$-isogenous to a twist of $E$. More generally, let $A/F$ be an abelian variety. Then $\operatorname{Res}_{F/\mathbb Q}A$ is $\mathbb Q$-isogenous to a product of elliptic curves over $\mathbb Q$ if and only if $A\sim_F\prod_i(E_i)_F$ for some elliptic curves $E_i/\mathbb Q$ with $F\subset\bigcap_iM(E_i)$.

Theorem A is unconditional. For non-CM $E$ it says that the multiquadratic fields of [OAI-R, Cor. 16.3] are exactly the fields reached by Weil restriction. For the curves with $j$-invariant $0$ or $1728$ (and the curves isogenous to them) the reach is strictly larger. It contains non-Galois fields such as $\mathbb Q(\sqrt[3]{m})$ (for $j=0$), $\mathbb Q(\sqrt[4]{m})$ (for $j=1728$) and $\mathbb Q(\sqrt[6]{m})$ (for $j=0$), whose Galois closures have generalized dihedral Galois groups.

**Theorem B (rank equality over subfields of $M(E)$) [T, assuming Theorem 1.1].** Let $F\subset M(E)$ be a number field. Then
$$\operatorname{rank}E(F)=\operatorname{ord}_{s=1}L(E/F,s).$$
More precisely, let $L\subset M(E)$ be finite and Galois over $\mathbb Q$, and let $\rho$ be an irreducible complex representation of $\operatorname{Gal}(L/\mathbb Q)$. Then
$$\langle\rho,\,E(L)\otimes\mathbb C\rangle=\operatorname{ord}_{s=1}L(E,\rho,s).$$
If in addition the finiteness of Tate–Shafarevich groups [OAI-Sha] holds, then for every prime $\ell$ the $\mathbb Z_\ell$-corank of $\mathrm{Sel}_{\ell^\infty}(E/F)$ equals $\operatorname{ord}_{s=1}L(E/F,s)$. The same holds for every abelian variety $A/F$ as in the second part of Theorem A.

For non-CM curves Theorem B is [OAI-R, Cor. 16.3, 16.5]. The new cases are the 2-dimensional dihedral representations that occur for CM curves. The explicit form is as follows.

**Corollary C (pure fields) [T, assuming Theorem 1.1].** Let $m\in\mathbb Q^\times$ and $n\ge2$ with $[\mathbb Q(m^{1/n}):\mathbb Q]=n$, and assume that $\mathbb Q(m^{1/n})$ does not contain $\mathbb Q(\mu_w)$, where $w=6$ in case 1 and $w=4$ in case 2 (for $n=3$ this is automatic; it excludes, e.g., $m=-3u^2$ with $n\in\{2,6\}$).

1. If $n\mid 6$ and $E_k:y^2=x^3+k$, then $\operatorname{Res}_{\mathbb Q(m^{1/n})/\mathbb Q}E_k\sim\prod_{j=0}^{n-1}E_{k\,m^{6j/n}}$. Hence
$$\operatorname{rank}E_k\big(\mathbb Q(m^{1/n})\big)=\sum_{j=0}^{n-1}\operatorname{rank}E_{k m^{6j/n}}(\mathbb Q)=\sum_{j=0}^{n-1}\operatorname{ord}_{s=1}L(E_{k m^{6j/n}},s)=\operatorname{ord}_{s=1}L\big(E_k/\mathbb Q(m^{1/n}),s\big).$$
2. If $n\mid4$ and $E'_D:y^2=x^3-Dx$, the same holds with the components $E'_{D m^{4j/n}}$, $0\le j<n$.

The first equality in each line, and the factorization of $L(E/F,s)$, are unconditional. Only the middle equality uses Theorem 1.1. For instance, $y^2=x^3+17$ has rank $4$ over $\mathbb Q(\sqrt[3]2)$ and rank $6$ over $\mathbb Q(\sqrt[6]2)$; these ranks are computed unconditionally (Table 1).

**Theorem D (the full BSD formula over subfields of $M(E)$ in low rank) [T].** Let $F\subset M(E)$, and let $E_1,\dots,E_n$ be the elliptic curves over $\mathbb Q$ of Theorem A, with $\operatorname{Res}_{F/\mathbb Q}E_F\sim\prod_iE_i$.

(a) Assume the full BSD formula in analytic rank at most one [OAI-LS, Thm. 1.1]. If $\operatorname{ord}_{s=1}L(E_i,s)\le1$ for every $i$, then $\text{Ш}(E/F)$ is finite and the full BSD formula holds for $E/F$. This allows $\operatorname{ord}_{s=1}L(E/F,s)$ to be as large as $[F:\mathbb Q]$.

(b) **Unconditionally:** if $E$ has CM and $L(E_i,1)\neq0$ for every $i$, then the full BSD formula holds for $E/F$. This uses Burungale–Flach [BF].

The explicit examples in (b) include $y^2=x^3+1$ over $\mathbb Q(\sqrt[3]2)$ and the congruent-number curve $y^2=x^3-x$ over $\mathbb Q(\sqrt[4]3)$, together with five more pairs, all certified by exact modular symbols (§6.3).

Outside $M(E)$, Weil restriction produces abelian varieties over $\mathbb Q$ that are not products of elliptic curves, and Theorem 1.1 says nothing about them. For abelian fields one can still use Kato's Euler system for the characters of order at least $3$.

**Theorem E (abelian fields) [T, assuming Theorem 1.1].** Let $E/\mathbb Q$ be without CM and let $F/\mathbb Q$ be a finite abelian extension. Suppose $L(E,\chi,1)\neq0$ for every character $\chi$ of $\operatorname{Gal}(F/\mathbb Q)$ of order at least $3$. Then
$$\operatorname{rank}E(F)=\operatorname{ord}_{s=1}L(E/F,s)=\sum_{\chi^2=1}\operatorname{ord}_{s=1}L(E^\chi,s),$$
the sum running over the characters of order at most $2$, i.e. the rank comes entirely from the maximal multiquadratic subfield.

The hypothesis of Theorem E can be decided exactly by modular symbols (Birch's formula). We do this for all $273$ non-CM isogeny classes of conductor $\le200$, together with all $18$ isogeny classes of rank $2$ and conductor $\le1000$ ($291$ classes), against all primitive Dirichlet characters of order $\ge3$ and conductor $\le100$ prime to the level.

**Theorem F (computation) [C, exact].** Among the $204{,}338$ pairs $(E,\chi)$ with $E$ non-CM, $L(E,\chi,1)=0$ for exactly $4{,}310$ pairs. Counting each $\chi$ up to complex conjugation, $877$ characters occur in total. Among the $61{,}088$ pairs $(E,F)$ with $F$ a cyclic field of degree $\ge3$ and conductor $\le100$ prime to the level, the hypothesis of Theorem E holds for $50{,}416$ pairs. For these, $\operatorname{rank}E(F)=\operatorname{ord}_{s=1}L(E/F,s)$ assuming Theorem 1.1. This includes $3{,}520$ of the $3{,}996$ pairs with $F$ cyclic cubic.

The remaining $10{,}672$ pairs are exactly the cases in which some χ-part has a central zero. There, rank equality over $F$ is beyond both Theorem 1.1 and Kato's theorem. They can be read off from the supplement data and are natural test cases (§7.4).

Finally, Corollary C gives Diophantine statements. Assuming Theorem 1.3 of [OAI-R], every cube-free $n\ge3$ whose cube-sum curve has root number $-1$ is a sum of two rational cubes. This goes beyond the prime case proved in [OAI-SC]. For every cube-free $n$ and every $m$, the curve $x^3+y^3=n$ has infinitely many points over $\mathbb Q(\sqrt[3]m)$ if and only if $\sum_{j=0}^2\operatorname{ord}_{s=1}L(E_{nm^j},s)>0$ (Corollary 8.2).

### 1.3 What is new and what is known

*Known.* Weil restriction and its Galois module $\operatorname{Ind}_F^{\mathbb Q}V_\ell(E)$ are classical (Milne [Mi72], Mazur–Rubin–Silverberg [MRS07]). The twist of $y^2=x^3+k$ by $m^{1/3}$, and the resulting fact that $E_k(\mathbb Q(\sqrt[3]m))$ is built from three curves over $\mathbb Q$, is folklore, and the same holds for the quartic twists. Compatibility of the BSD formula with Weil restriction and with isogeny is due to Milne [Mi72, §1] and Cassels–Tate (see [Mi06, Thm. I.7.3]). It was used, for example, by van Bommel [vB18] for a curve over $\mathbb Q(\sqrt[4]5)$. Kato's theorem on $\chi$-parts [Ka04, Thm. 14.2] and Birch's modular-symbol formula for twisted central values [MTT86, §8], [FKK12, Prop. 3.2] are classical. The multiquadratic case of Theorem B is [OAI-R, Cor. 16.3, 16.5]. Parity over every number field is [OAI-Sha, Cor. Parity]. Sylvester's prime cases ($n=\ell\equiv4,7,8\pmod 9$ prime) are due to Dasgupta–Voight [DV18] (cases $4,7$ under a condition), Yin [Yin26], Burungale–Tian [BT26], Kriz [Kr22] (preprint) and, by a different route, [OAI-SC]. Goldfeld's conjecture for quadratic twists is in the OpenAI release [OAI-G].

*New (to the best of our search, §1.5).*
1. The "only if" half of Theorem A, which identifies $M(E)$ as the exact reach of the Weil-restriction method. It also gives the corresponding statement for abelian varieties over number fields.
2. Rank equality in **all ranks** over the non-multiquadratic subfields of $M(E)$: pure cubic, quartic and sextic fields and their dihedral Galois closures, for the CM curves with $w=4,6$. This includes the Artin-twisted form for the 2-dimensional representations, with an explicit dictionary of components (Corollary C).
3. Theorem D(a): the full formula over these fields and over multiquadratic fields in components of analytic rank $\le1$. Theorem D(b) is not deep, but we did not find it stated: unconditional full BSD for explicit CM curves over non-Galois fields such as $\mathbb Q(\sqrt[3]2)$ and $\mathbb Q(\sqrt[4]3)$.
4. Theorem E with its exact certification (Theorem F). This is a large table of pairs $(E,F)$ with $F$ abelian non-multiquadratic for which rank equality follows from Theorem 1.1. It also gives the complementary list of $\chi$-parts with a central zero, where the problem stays open.
5. The Diophantine corollaries in §8 for composite $n$ and over pure cubic fields.

None of this is deep. The advance is one of **scope**. Assuming Theorem 1.1, we determine exactly which number fields it reaches by Weil restriction. We extend it by Kato's Euler system to most cyclic fields of small conductor, and in low rank we upgrade it to the full formula. The proofs use only representation theory of generalized dihedral groups, Kummer theory, Faltings' isogeny theorem and the cited theorems.

### 1.4 Relation to our earlier rStation papers

Our earlier papers on this problem worked over $\mathbb Q$. In [C2] we proved explicit $p$-parts of the BSD formula for rank-zero curves. In [C7] we proved the full formula for a Chebotarev family of twists of $y^2=x^3-2$, using Burungale–Flach. In [C13] we checked the CM step of [OAI-LS] against Burungale–Flach. Theorem D(b) uses the same input as [C7] and [C13], now over number fields. The arithmetical-complexity analysis of [C3] concerns the sentence "rank $=$ order" over $\mathbb Q$; Theorems B and E enlarge the set of fields over which this sentence is known, conditionally on [OAI-R]. Rank certificates over $\mathbb Q$ ([C4], [C5]) suffice for the component curves of Corollary C, because the ranks there are ranks over $\mathbb Q$.

### 1.5 Searches

We searched arXiv, alphaXiv, Google Scholar–indexed pages, the general web and GitHub. The queries combined: "Weil restriction" with "isogenous to a product of elliptic curves" and "multiquadratic"; "rank" with "pure cubic field" and "$y^2=x^3+k$"; "Birch and Swinnerton-Dyer" with "number field" and "OpenAI rank conjecture"; "Kato" with "$L(E,\chi,1)$" and "$\chi$-part"; and "vanishing" with "Dirichlet twists" and "cubic characters". We also read the OpenAI release index (`CONTENTS.md`, `history.md`) on github.com/openai/math, and the sources of the companion preprints on Sha finiteness, the Riemann hypothesis and the Selmer converse. We found:

- the general Weil-restriction formalism [MRS07];
- van Bommel's BSD verification over $\mathbb Q(\sqrt[4]5)$ via Weil restriction [vB18];
- Fearnley–Kisilevsky–Kuwata on vanishing cubic twists [FKK12];
- the OpenAI corollaries listed above.

We did not find the "only if" part of Theorem A, Theorem D, Theorem E or the table of Theorem F stated anywhere. A theorem in a source we missed could contain parts of them, since all are elementary consequences of known results.

---

## 2. Preliminaries

**2.1 Weil restriction.** Let $F$ be a number field of degree $d$ and $A/F$ an abelian variety. Then $R=\operatorname{Res}_{F/\mathbb Q}A$ is an abelian variety over $\mathbb Q$ of dimension $d\dim A$ with $R(\mathbb Q)=A(F)$. For every prime $\ell$,
$$V_\ell(R)\cong\operatorname{Ind}_{G_F}^{G_{\mathbb Q}}V_\ell(A)$$
as $G_{\mathbb Q}$-modules [Mi72, §1], [MRS07]. Hence $L(R,s)=L(A/F,s)$, by inductivity of local factors computed on $\ell$-adic representations with $\ell\ne p$. If $A=E_F$ with $E/\mathbb Q$, then $V_\ell(R)\cong V_\ell(E)\otimes\operatorname{Ind}_{G_F}^{G_{\mathbb Q}}\mathbf 1$.

**2.2 Twisted $L$-functions.** For an Artin representation $\rho$ of $G_{\mathbb Q}$, put $L(E,\rho,s):=L(V_\ell(E)\otimes\rho,s)$. Its Euler factors are $\det(1-\mathrm{Frob}_p\,p^{-s}\mid(V_\ell(E)\otimes\rho)^{I_p})^{-1}$, with any $\ell\ne p$ and a fixed isomorphism $\overline{\mathbb Q}_\ell\cong\mathbb C$. This $L$-function is additive in $\rho$ and inductive. Thus $L(E/F,s)=\prod_\rho L(E,\rho,s)^{\langle\rho,\operatorname{Ind}_F^{\mathbb Q}\mathbf 1\rangle}$, with $\rho$ running over the irreducible representations of any finite Galois group through which $\operatorname{Ind}_F^{\mathbb Q}\mathbf 1$ factors (compare the proof of [OAI-R, Cor. 16.3] and [DEW21, §2.5]). On the algebraic side, if $L/\mathbb Q$ is finite Galois with group $G$ and $F=L^H$, then $E(F)\otimes\mathbb C=(E(L)\otimes\mathbb C)^H$. Frobenius reciprocity therefore gives
$$\operatorname{rank}E(F)=\sum_\rho\langle\rho,E(L)\otimes\mathbb C\rangle_G\,\langle\rho,\operatorname{Ind}_H^G\mathbf 1\rangle_G.\tag{2.1}$$
Hence:

**Lemma 2.1 [T].** If $\langle\rho,E(L)\otimes\mathbb C\rangle=\operatorname{ord}_{s=1}L(E,\rho,s)$ for every irreducible $\rho$ of $G=\operatorname{Gal}(L/\mathbb Q)$, then $\operatorname{rank}E(F)=\operatorname{ord}_{s=1}L(E/F,s)$ for every field $F\subset L$. Both sides of the hypothesis must be finite. On the analytic side this means each $L(E,\rho,s)$ continues meromorphically to $s=1$; in all cases below it is a product of $L$-functions of elliptic curves over $\mathbb Q$, or a Dirichlet twist of one, so it is entire.

**2.3 Quadratic characters** [OAI-R, Cor. 16.3]. If $\eta:G\to\{\pm1\}$, then $\langle\eta,E(L)\otimes\mathbb C\rangle=\operatorname{rank}E^\eta(\mathbb Q)$ and $L(E,\eta,s)=L(E^\eta,s)$, where $E^\eta$ is the quadratic twist. The first identity is unconditional (the $\eta$-eigenspace of $E(L)\otimes\mathbb Q$ is $E^\eta(\mathbb Q)\otimes\mathbb Q$). Assuming Theorem 1.1, the two sides agree.

---

## 3. The fields $M_w$ and the Kummer twists

Let $w\in\{4,6\}$, $K=\mathbb Q(\mu_w)$, and let $c$ denote complex conjugation (any lift of the generator of $\operatorname{Gal}(K/\mathbb Q)$ to the groups below). Put $M_w=K(D^{1/w}:D\in\mathbb Q^\times)$.

**Lemma 3.1 [T].** Let $L\subset M_w$ be a finite extension of $\mathbb Q$, Galois over $\mathbb Q$, containing $K$. Put $A=\operatorname{Gal}(L/K)$ and $G=\operatorname{Gal}(L/\mathbb Q)$.
1. $A$ is abelian of exponent dividing $w$, and $c\sigma c^{-1}=\sigma^{-1}$ for all $\sigma\in A$. Thus $G=A\rtimes\langle c\rangle$ is generalized dihedral.
2. For $D\in\mathbb Q^\times$ with $D^{1/w}\in L$, the map $\chi_D(\sigma)=\sigma(D^{1/w})/D^{1/w}\in\mu_w$ is a character of $A$ that does not depend on the choice of root. We have $\chi_D\chi_{D'}=\chi_{DD'}$, and every character $A\to\mu_w$ is of this form.
3. The irreducible complex representations of $G$ are of two kinds. The first are the characters of $G/A^2$, all of order $\le2$. The second are the induced representations $\rho_\theta=\operatorname{Ind}_A^G\theta$ for characters $\theta$ of $A$ with $\theta^2\neq1$; these are irreducible of dimension $2$, with $\rho_\theta\cong\rho_{\theta'}$ iff $\theta'\in\{\theta,\theta^{-1}\}$.

*Proof.* (1) $L/K$ is a compositum of Kummer extensions $K(D^{1/w})$, hence abelian of exponent dividing $w$. Let $\alpha=D^{1/w}$ and $\sigma\in A$, with $\sigma(\alpha)=\zeta\alpha$, $\zeta\in\mu_w$. Since $c(\alpha)^w=D$, we can write $c(\alpha)=\xi\alpha$ with $\xi\in\mu_w$. As $c^{-1}=c$ and $\sigma$ fixes $\xi\in K$,
$$c\sigma c(\alpha)=c\big(\sigma(\xi\alpha)\big)=c(\xi\zeta\alpha)=\bar\xi\,\bar\zeta\,c(\alpha)=\bar\xi\,\bar\zeta\,\xi\,\alpha=\zeta^{-1}\alpha .$$
So $c\sigma c^{-1}$ and $\sigma^{-1}$ agree on all generators $\alpha$ of $L/K$. (2) Independence of the root holds because $\sigma$ fixes $\mu_w$; multiplicativity is clear. By Kummer theory, $\operatorname{Hom}(A,\mu_w)$ is identified with the subgroup $B\subset K^\times/K^{\times w}$ generated by the classes of the $D$ with $D^{1/w}\in L$, through the pairing $(\sigma,\beta)\mapsto\sigma(\beta^{1/w})/\beta^{1/w}$; this gives surjectivity. (3) This is the standard description of the irreducible representations of $A\rtimes\mathbb Z/2$ with $A$ abelian ([Se77, §8.2]). For $\theta\in\widehat A$ the conjugate character is $\theta^c=\theta^{-1}$ by (1). If $\theta\neq\theta^{-1}$, then $\operatorname{Ind}\theta$ is irreducible. If $\theta=\theta^{-1}$, then $\theta$ extends in two ways to $G$. The commutator subgroup is $[G,G]=\{\sigma^{-2}\}=A^2$, so $G^{\rm ab}=G/A^2$, which has exponent $2$ because $c$ acts trivially on $A/A^2$. $\square$

Let $E_0$ be $y^2=x^3-x$ for $w=4$ and $y^2=x^3+1$ for $w=6$. Every curve with $j=1728$ (resp. $j=0$) is $E'_D:y^2=x^3-Dx$ (resp. $E_k:y^2=x^3+k$), for a unique class of $D$ in $\mathbb Q^\times/\mathbb Q^{\times4}$ (resp. $k$ in $\mathbb Q^\times/\mathbb Q^{\times6}$) [Si09, Prop. X.5.4]. For $u\in\mu_w$ write $[u]:(x,y)\mapsto(u^2x,u^3y)$. This is an automorphism of every curve of the family, and $u\mapsto[u]$ is a $G_{\mathbb Q}$-equivariant isomorphism $\mu_w\cong\operatorname{Aut}(E_{\overline{\mathbb Q}})$.

**Lemma 3.2 (twisting maps) [T; C, exact].** Let $E$ be $E_k$ (resp. $E'_k$), let $D\in\mathbb Q^\times$ and $\delta=D^{1/w}$. Then
$$\varphi_D:E_{kD}\to E_k\quad(\text{resp. }E'_{kD}\to E'_k),\qquad(x,y)\mapsto(x/\delta^2,\ y/\delta^3)$$
is an isomorphism defined over $\mathbb Q(\delta)$. For $\sigma\in G_{\mathbb Q}$ we have $\varphi_D^\sigma=[\chi_D(\sigma)^{-1}]\circ\varphi_D$, where $\chi_D(\sigma)=\sigma(\delta)/\delta$.

*Proof.* The identity $(y/\delta^3)^2-(x/\delta^2)^3-k=\delta^{-6}\big(y^2-x^3-k\delta^6\big)$ gives the claim for $j=0$, since $\delta^6=D$. The identity $(y/\delta^3)^2-(x/\delta^2)^3+k\,x/\delta^2=\delta^{-6}\big(y^2-x^3+k\delta^4x\big)$ gives it for $j=1728$, since $\delta^4=D$. Both identities are checked symbolically in `verify.py` (check 1). Applying $\sigma$ replaces $\delta$ by $\zeta\delta$ with $\zeta=\chi_D(\sigma)$, which gives $\varphi_D^\sigma(x,y)=(\zeta^{-2}x/\delta^2,\zeta^{-3}y/\delta^3)=[\zeta^{-1}]\varphi_D(x,y)$. $\square$

Fix the normalized identification $\iota:\mathcal O_K\cong\operatorname{End}(E_K)$, $[\alpha]^*\omega=\alpha\omega$ with $\omega=dx/2y$. Since $[u]^*\omega=u^{-1}\omega$, we have $[u]=\iota(u^{-1})$, and therefore $\varphi_D^\sigma=\iota(\chi_D(\sigma))\circ\varphi_D$. The map $\iota$ is defined over $K$ and satisfies ${}^c\iota(\alpha)=\iota(\bar\alpha)$.

**Lemma 3.3 (eigenspaces) [T].** Let $L\subset M_w$ be as in Lemma 3.1, $E=E_k$ or $E'_k$, and $D\in\mathbb Q^\times$ with $D^{1/w}\in L$. Put
$$V_D=\{P\in E(L)\otimes\mathbb Q:\ \sigma P=\iota(\chi_D(\sigma))P\ \text{for all }\sigma\in A\}.$$
Then $V_D$ is a $K$-subspace (through $\iota$) and $\dim_KV_D=\operatorname{rank}E_{kD}(\mathbb Q)$ (resp. $\operatorname{rank}E'_{kD}(\mathbb Q)$). Moreover $E(L)\otimes\mathbb Q=\bigoplus_DV_D$, the sum running over the classes $D$ that parametrize $\operatorname{Hom}(A,\mu_w)$.

*Proof.* Every $\sigma\in A$ commutes with $\iota(K)$, because the endomorphisms are defined over $K$. So the $V_D$ are $K$-subspaces, and since $A$ is finite abelian with all characters $\mu_w$-valued (Lemma 3.1(2)), $E(L)\otimes\mathbb Q$ is their direct sum. For $P\in E_{kD}(K)$ and $\sigma\in A$ we have $\sigma(\varphi_D(P))=\varphi_D^\sigma(\sigma P)=\iota(\chi_D(\sigma))\varphi_D(P)$. Conversely, if $Q\in E(L)$ satisfies $\sigma Q=\iota(\chi_D(\sigma))Q$ for all $\sigma\in A$, then $\varphi_D^{-1}(Q)$ is fixed by $A$, so it lies in $E_{kD}(K)$. Thus $\varphi_D$ induces $E_{kD}(K)\otimes\mathbb Q\cong V_D$, $K$-linearly. Let $E'=E_{kD}$ and $U=E'(K)\otimes\mathbb Q$. Then $U$ is a $K$-vector space, and $c$ acts on it $\mathbb Q$-linearly with $c\circ\iota(\alpha)=\iota(\bar\alpha)\circ c$. By Galois descent for vector spaces (Speiser's lemma), $U=U^c\otimes_{\mathbb Q}K$, and $U^c=E'(\mathbb Q)\otimes\mathbb Q$. Hence $\dim_KU=\operatorname{rank}E'(\mathbb Q)$. $\square$

**Lemma 3.4 (Galois representations) [T].** In the situation of Lemma 3.3, fix $\ell$ and an embedding $\tau_1:K\to\overline{\mathbb Q}_\ell$, and let $\tau_2=\tau_1\circ c$. Then $V_\ell(E)\otimes\overline{\mathbb Q}_\ell|_{G_K}=\psi_1\oplus\psi_2$, where $\psi_i$ is the character by which $G_K$ acts on the $\tau_i$-eigenline of $\mathcal O_K\otimes\overline{\mathbb Q}_\ell$. Put $\theta=\tau_1\circ\chi_D$, viewed as a character of $G_K$. Then:
1. $V_\ell(E_{kD})|_{G_K}\cong\psi_1\theta^{-1}\oplus\psi_2\theta$;
2. $V_\ell(E)\otimes\operatorname{Ind}_{G_K}^{G_{\mathbb Q}}\theta\ \cong\ V_\ell(E_{kD^{-1}})\oplus V_\ell(E_{kD})$, and hence $L(E,\rho_\theta,s)=L(E_{kD},s)\,L(E_{kD^{-1}},s)$.

The same holds with $E'$ in place of $E$.

*Proof.* (1) Transport by $\varphi_D$: for $P\in E_{kD}[\ell^n]$, $\varphi_D(\sigma P)=\iota(\chi_D(\sigma))^{-1}\sigma(\varphi_DP)$. On the $\tau_i$-line, $\iota(\chi)$ acts by $\tau_i(\chi)$, and $\tau_2(\chi_D^{-1})=\tau_1(\chi_D)$. (2) By the projection formula,
$$V_\ell(E)\otimes\operatorname{Ind}\theta=\operatorname{Ind}(V_\ell(E)|_{G_K}\otimes\theta)=\operatorname{Ind}(\psi_1\theta)\oplus\operatorname{Ind}(\psi_2\theta).$$
By (1) applied to $D^{-1}$, the restriction of $V_\ell(E_{kD^{-1}})$ to $G_K$ contains $\psi_1\theta$. Frobenius reciprocity gives a nonzero map $\operatorname{Ind}(\psi_1\theta)\to V_\ell(E_{kD^{-1}})$ between $2$-dimensional representations. It is an isomorphism because $V_\ell(E_{kD^{-1}})$ is irreducible: its restriction to $G_K$ is a sum of two characters that $c$ exchanges, and they are distinct because $\psi_1/\psi_2$ has infinite order. Likewise $\operatorname{Ind}(\psi_2\theta)\cong V_\ell(E_{kD})$, since $\psi_2\theta$ occurs in $V_\ell(E_{kD})|_{G_K}$ by (1). $L$-functions depend only on the $\ell$-adic representations (§2.2). $\square$

**Lemma 3.5 [K + C, exact].** An elliptic curve over $\mathbb Q$ with CM by an order of $\mathbb Q(i)$ (resp. $\mathbb Q(\sqrt{-3})$) is $\mathbb Q$-isogenous to a curve with $j=1728$ (resp. $j=0$).

*Proof.* The orders of class number one in $\mathbb Q(i)$ have discriminants $-4$ and $-16$, with $j=1728$ and $287496$. Those in $\mathbb Q(\sqrt{-3})$ have discriminants $-3,-12,-27$, with $j=0,54000,-12288000$. For $j\notin\{0,1728\}$, any two curves over $\mathbb Q$ with invariant $j$ are quadratic twists of each other, and quadratic twisting preserves $\mathbb Q$-isogeny. Quadratic twists of curves with $j\in\{0,1728\}$ again have $j\in\{0,1728\}$. So it suffices to check one curve for each of $j=287496$, $54000$ and $-12288000$. PARI's `ellisomat` shows that `ellfromj(j)` is $\mathbb Q$-isogenous to a curve with $j=1728$, $0$, $0$ respectively (check 4). $\square$

---

## 4. Rank equality over subfields of $M(E)$: proof of Theorem B and Corollary C

*Proof of Theorem B.* By Lemma 3.5 and isogeny invariance of ranks and $L$-functions, we may assume $j(E)\in\{0,1728\}$ when $w(E)\in\{4,6\}$. Let $F\subset M(E)$. Choose a finite Galois $L\subset M(E)$ containing $F$, and containing $K$ if $w>2$. By Lemma 2.1 it suffices to prove $\langle\rho,E(L)\otimes\mathbb C\rangle=\operatorname{ord}_{s=1}L(E,\rho,s)$ for every irreducible $\rho$ of $G=\operatorname{Gal}(L/\mathbb Q)$.

*Case $w=2$.* $L$ is multiquadratic, so every $\rho$ is a quadratic character; apply §2.3.

*Case $w\in\{4,6\}$, $\rho$ one-dimensional.* By Lemma 3.1(3), $\rho$ is quadratic; apply §2.3.

*Case $w\in\{4,6\}$, $\rho=\rho_\theta$ two-dimensional.* By Lemma 3.1(2), $\theta=\tau\circ\chi_D$ for a complex embedding $\tau$ of $K$ and some $D$. By Frobenius reciprocity, $\langle\rho_\theta,E(L)\otimes\mathbb C\rangle_G$ equals the multiplicity of $\theta$ in $E(L)\otimes\mathbb C$ restricted to $A$. Now
$$E(L)\otimes_{\mathbb Q}\mathbb C=\bigoplus_{\tau'}(E(L)\otimes\mathbb Q)\otimes_{K,\tau'}\mathbb C,$$
the sum running over the two embeddings $\tau'$ of $K$. The summand $V_{D'}$ contributes the character $\tau'\circ\chi_{D'}$, with multiplicity $\dim_KV_{D'}$. The character $\theta=\tau\circ\chi_D$ arises from $(\tau',D')=(\tau,D)$ and from $(\bar\tau,D^{-1})$. By Lemma 3.3 its multiplicity is therefore $\operatorname{rank}E_{kD}(\mathbb Q)+\operatorname{rank}E_{kD^{-1}}(\mathbb Q)$. By Lemma 3.4, $\operatorname{ord}_{s=1}L(E,\rho_\theta,s)=\operatorname{ord}_{s=1}L(E_{kD},s)+\operatorname{ord}_{s=1}L(E_{kD^{-1}},s)$. Theorem 1.1, applied to the two curves $E_{kD}$ and $E_{kD^{-1}}$, makes the two sides equal.

*Selmer coranks.* Assume [OAI-Sha]. Then $\text{Ш}(E/F)$ is finite, so the $\mathbb Z_\ell$-corank of $\mathrm{Sel}_{\ell^\infty}(E/F)$ equals $\operatorname{rank}E(F)$ by the Kummer sequence (as in [OAI-R, Cor. 16.5]).

*Abelian varieties.* If $A\sim_F\prod_i(E_i)_F$ with $F\subset\bigcap_iM(E_i)$, then $\operatorname{rank}A(F)=\sum_i\operatorname{rank}E_i(F)$ and $L(A/F,s)=\prod_iL(E_i/F,s)$. Apply the elliptic case to each $E_i$. $\square$

*Proof of Corollary C.* Write $F=\mathbb Q(\mu)$ with $\mu=m^{1/n}$, $n\mid w$, and $D_j=\mu^{jw}=m^{wj/n}\in\mathbb Q^\times$. Since $\mu_n\subset K$, the field $L=K(\mu)$ is the Galois closure of $F$, and $L\subset M_w$. Because $K\not\subset F$, we have $[L:K]=n$, so $A=\operatorname{Gal}(L/K)$ is cyclic of order $n$, generated by $\sigma$ with $\sigma(\mu)=\zeta\mu$ for a primitive $n$-th root of unity $\zeta$. Moreover $H=\operatorname{Gal}(L/F)$ has order $2$ and meets $A$ trivially, so $G=AH$. The characters of $A$ are $\chi_{D_j}$, $0\le j<n$, with $\chi_{D_j}(\sigma)=\zeta^j$, and $D_{n-j}D_j=m^w$, so $\chi_{D_{n-j}}=\chi_{D_j}^{-1}$. By Mackey's formula (one double coset $A\backslash G/H$), $\operatorname{Ind}_H^G\mathbf 1$ restricted to $A$ is the regular representation of $A$. Hence $\operatorname{Ind}_H^G\mathbf 1$ contains the trivial character once. When $n$ is even it also contains once the quadratic character $\eta$ of $\mathbb Q(\sqrt m)=\mathbb Q(\mu^{n/2})\subset F$, which restricts to $\chi_{D_{n/2}}$ on $A$. It contains each $\rho_\theta$, $\theta=\tau\circ\chi_{D_j}$ with $j\ne0,n/2$, exactly once for each pair $\{j,n-j\}$. The quadratic twist $E^\eta$ is $E_{km^{w/2}}=E_{kD_{n/2}}$. By Lemma 3.4(2), $L(E,\rho_\theta,s)=L(E_{kD_j},s)L(E_{kD_{n-j}},s)$. Hence
$$V_\ell(\operatorname{Res}_{F/\mathbb Q}E_k)\cong\bigoplus_{j=0}^{n-1}V_\ell(E_{kD_j}),\qquad L(E_k/F,s)=\prod_{j=0}^{n-1}L(E_{kD_j},s),\tag{4.1}$$
and Faltings' theorem gives $\operatorname{Res}_{F/\mathbb Q}E_k\sim\prod_jE_{kD_j}$. The same bookkeeping on the algebraic side, using (2.1), §2.3 and the multiplicities computed in the proof of Theorem B (which are unconditional), gives $\operatorname{rank}E_k(F)=\sum_j\operatorname{rank}E_{kD_j}(\mathbb Q)$. Concretely, the points of $E_{kD_j}(\mathbb Q)$ map into $E_k(F)$ by $\varphi_{D_j}$, which is defined over $\mathbb Q(\mu^j)\subset F$ (Lemma 3.2). The case of $E'_D$ is identical. Only the middle equality in the displayed chain of Corollary C uses Theorem 1.1. Identity (4.1) is checked independently at every good unramified prime $p<400$ for $245$ pairs $(E,F)$ (check 2, exact, $18{,}390$ Euler-factor identities). A negative control confirms that the naive recipe fails for $\mathbb Q(m^{1/4})$ with $j=0$ and for $\mathbb Q(m^{1/3})$ with $j=1728$ (check 3). $\square$

**Table 1 [C, exact for the algebraic ranks; numerical for the analytic ranks].** Ranks of the components $E_{kD_j}(\mathbb Q)$, $D_j=m^{wj/n}$, computed by PARI's `ellrank`. In every row the lower and upper bounds coincide, so the ranks over $F$ are unconditional. The numerically computed analytic ranks of all components agree with them (checks 5–7).

| curve | field $F$ | component ranks | $\operatorname{rank}E(F)$ |
|---|---|---|---|
| $y^2=x^3+17$ | $\mathbb Q(\sqrt[3]2)$ | $2,1,1$ | $4$ |
| $y^2=x^3+17$ | $\mathbb Q(\sqrt[6]2)$ | $2,0,1,1,1,1$ | $6$ |
| $y^2=x^3+7$ | $\mathbb Q(\sqrt[3]3)$ | $0,2,1$ | $3$ |
| $y^2=x^3-26$ | $\mathbb Q(\sqrt[3]2)$ | $2,2,1$ | $5$ |
| $y^2=x^3+3$ | $\mathbb Q(\sqrt[3]2)$ | $1,1,1$ | $3$ |
| $y^2=x^3+1$ | $\mathbb Q(\sqrt[3]2)$ | $0,0,0$ | $0$ |
| $y^2=x^3-2x$ | $\mathbb Q(\sqrt[4]5)$ | $1,1,1,1$ | $4$ |
| $y^2=x^3-5x$ | $\mathbb Q(\sqrt[4]3)$ | $1,1,1,1$ | $4$ |
| $y^2=x^3+17x$ | $\mathbb Q(\sqrt[4]5)$ | $0,1,2,1$ | $4$ |
| $y^2=x^3-x$ | $\mathbb Q(\sqrt[4]7)$ | $0,1,1,1$ | $3$ |

For instance, the second row says $\operatorname{rank}(y^2=x^3+17)(\mathbb Q(\sqrt[6]2))=6$, unconditionally. Theorem B adds $\operatorname{ord}_{s=1}L(E/F,s)=6$, assuming Theorem 1.1. Without Theorem 1.1 one would have to certify, curve by curve, that the rank-two component $y^2=x^3+17$ has analytic rank exactly $2$. This is possible numerically for a single curve, but no general theorem gives it. The full table has 55 rows (`data/kummer_ranks.json`).

---

## 5. The converse: proof of Theorem A

*Proof that $F\subset M(E)$ implies splitting.* This is the isogeny $\operatorname{Res}_{F/\mathbb Q}E_F\sim\prod_iE_i$ from §4: Faltings' theorem applied to the decomposition of $V_\ell(E)\otimes\operatorname{Ind}_F^{\mathbb Q}\mathbf 1$ into twists, by §2.3 and Lemma 3.4.

*Proof of the converse.* Suppose $\operatorname{Res}_{F/\mathbb Q}E_F\sim\prod_iE_i$ with $E_i/\mathbb Q$. Let $\tilde F$ be the Galois closure of $F$, $G=\operatorname{Gal}(\tilde F/\mathbb Q)$, $H=\operatorname{Gal}(\tilde F/F)$, and $W=\operatorname{Ind}_H^G\mathbf 1$. Over $\overline{\mathbb Q}_\ell$ we have
$$V_\ell(E)\otimes W\cong\bigoplus_iV_\ell(E_i)\tag{5.1}$$
as $G_{\mathbb Q}$-representations, both sides being semisimple.

*(i) $E$ without CM.* By Faltings, $\operatorname{End}_{G_{\tilde F}}(V_\ell(E)\otimes\overline{\mathbb Q}_\ell)=\overline{\mathbb Q}_\ell$, because $\operatorname{End}_{\tilde F}(E)=\mathbb Z$. For an irreducible constituent $\rho$ of $W$, the group $G_{\tilde F}$ acts trivially on $\rho$. Hence
$$\operatorname{End}_{G_{\mathbb Q}}(V_\ell(E)\otimes\rho)=\big(\operatorname{End}_{G_{\tilde F}}(V_\ell(E))\otimes\operatorname{End}(\rho)\big)^{G}=\operatorname{End}_G(\rho)=\overline{\mathbb Q}_\ell,$$
so $V_\ell(E)\otimes\rho$ is irreducible of dimension $2\dim\rho$. By (5.1) it is isomorphic to some $V_\ell(E_i)$, whose irreducible constituents have dimension $\le2$. Thus $\dim\rho=1$. Comparing determinants gives $\varepsilon_\ell\rho^2=\varepsilon_\ell$, where $\varepsilon_\ell$ is the cyclotomic character, so $\rho^2=1$. Therefore $W$ is a sum of characters of order $\le2$. Then $G$ acts on $W$ through an abelian quotient. This action is faithful, because the core of $H$ in $G$ is trivial ($\tilde F$ is the Galois closure). So $G$ is abelian; hence $F=\tilde F$ is Galois, and every character of $G$, all occurring in $W=\mathbb C[G]$, has order $\le2$. So $F$ is multiquadratic.

*(ii) $E$ with CM by an order of $K$.* Restrict (5.1) to $G_K$. Write $V_\ell(E)|_{G_K}=\psi_1\oplus\psi_2$ as in Lemma 3.4 (for any CM curve; here $\psi_1/\psi_2$ has infinite order). The left side is then $(\psi_1\oplus\psi_2)\otimes W|_{G_K}$. On an open subgroup it is a sum of copies of $\psi_1,\psi_2$, so no $E_i$ can have an open-image Galois representation. Hence every $E_i$ has CM. Over a common finite extension, $V_\ell(E_i)$ must be $\psi_1\oplus\psi_2$: the alternatives $\psi_1^2$ or $\psi_2^2$ as determinant contradict $\det V_\ell(E_i)=\varepsilon_\ell=\psi_1\psi_2$ on an open subgroup. So $E_i$ is geometrically isogenous to $E$, and its CM field is $K$. Let $\psi_{i,1}$ be the character on the $\tau_1$-line of $V_\ell(E_i)$. Then $\theta_i=\psi_{i,1}/\psi_1$ is a character of finite order of $G_K$.

Consider an irreducible constituent $\omega$ of $W|_{G_K}$. Then $\psi_1\otimes\omega$ is an irreducible constituent of the left side, so it is one of the characters $\psi_{i,1}$ or $\psi_{i,2}$. Hence $\dim\omega=1$. Moreover $\psi_1\omega=\psi_{i,2}$ is impossible, since $\psi_{i,2}/\psi_1$ has infinite order. So $\omega=\theta_i$ for some $i$. It remains to identify the group $\mathcal T$ of possible $\theta_i$.

- If $w=2$: $\theta_i$ is a ratio of two $K$-valued algebraic Hecke characters of the same infinity type, so it takes values in $\mu(K)=\mu_2$. Since $c$ exchanges the two lines and $\psi_{i,1}\psi_{i,2}=\varepsilon_\ell=\psi_1\psi_2$, we get $\theta_i(c\sigma c^{-1})=\psi_{i,2}(\sigma)/\psi_2(\sigma)=\theta_i(\sigma)^{-1}=\theta_i(\sigma)$. So $\theta_i$ is a quadratic character of $G_K$ invariant under $c$. Such a character cuts out $K(\sqrt\beta)$, Galois over $\mathbb Q$ of degree $4$. A cyclic quartic field contains only a real quadratic subfield, and $K$ is imaginary. So $K(\sqrt\beta)$ is biquadratic, and $\theta_i$ is the restriction of a quadratic character of $G_{\mathbb Q}$.
- If $w\in\{4,6\}$: by Lemma 3.5, $E$ and $E_i$ are $\mathbb Q$-isogenous to twists $E_0^{(D)}$ and $E_0^{(D_i)}$ of the curve $E_0$. By Lemma 3.4(1), $\theta_i=\tau_1\circ\chi_{D/D_i}$ is a Kummer character of a rational number.

Thus every character of $\operatorname{Gal}(\tilde FK/K)$ occurring in $W|_{G_K}$, which is a faithful representation of that group, lies in the group generated by restrictions of quadratic characters of $G_{\mathbb Q}$ (if $w=2$) or by Kummer characters $\chi_D$, $D\in\mathbb Q^\times$ (if $w=4,6$). Therefore $\operatorname{Gal}(\tilde FK/K)$ is abelian, and its characters all lie in that group. If $\sigma\in G_{M(E)K}$, then every such character is trivial on $\sigma$, because the corresponding root $\sqrt D$ or $D^{1/w}$ lies in $M(E)$. So $\sigma$ acts trivially on $\tilde FK$, that is $\tilde FK\subset M(E)K=M(E)$ (for $w=2$, $\tilde F\subset KM_2=M_2$, so $\tilde F$ is multiquadratic). Hence $F\subset M(E)$.

*Abelian varieties.* Suppose $\operatorname{Res}_{F/\mathbb Q}A\sim\prod_jE_j$. The counit $(\operatorname{Res}_{F/\mathbb Q}A)_F\to A$ is surjective. So $A$ is $F$-isogenous to a quotient of $\prod_j(E_j)_F$, hence, by Poincaré reducibility, to a product $\prod_i(E_i)_F$ of some of the $(E_j)_F$. Then $\operatorname{Res}A\sim\prod_i\operatorname{Res}(E_i)_F$, and each factor $\operatorname{Res}(E_i)_F$ is isogenous to a sub-product of $\prod_jE_j$, again by Poincaré reducibility. The elliptic case then gives $F\subset M(E_i)$. The converse is clear. $\square$

**Remark 5.1.** Theorem A concerns the Weil-restriction method only. For $F\not\subset M(E)$ the abelian variety $\operatorname{Res}_{F/\mathbb Q}E_F$ has a simple factor of dimension $\ge2$: for example $E\otimes\rho$ for a 2-dimensional $\rho$, or $E\otimes\chi$ for a Dirichlet character of order $\ge3$. Rank equality for such a factor does not follow from Theorem 1.1 of [OAI-R]. Section 7 shows how Kato's theorem nevertheless gives it whenever the relevant central values do not vanish.

---

## 6. The full BSD formula over subfields of $M(E)$: proof of Theorem D

**6.1 Inputs.** (i) [Mi72, §1]: for an abelian variety $A/F$, the BSD conjecture (finiteness of Ш together with the leading-term formula) holds for $A/F$ if and only if it holds for $\operatorname{Res}_{F/\mathbb Q}A$ over $\mathbb Q$. (ii) Cassels and Tate: if $B\to B'$ is an isogeny over $\mathbb Q$ and $\text{Ш}(B)$ is finite, then $\text{Ш}(B')$ is finite and the BSD formula holds for $B$ if and only if it holds for $B'$ [Mi06, Thm. I.7.3]. (iii) The BSD formula for a product is the product of the formulas: all terms are multiplicative, and the height pairing on a product is orthogonal.

*Proof of Theorem D.* By Theorem A, $\operatorname{Res}_{F/\mathbb Q}E_F\sim\prod_iE_i$. By (i)–(iii), the BSD formula for $E/F$ follows from the BSD formula for every $E_i/\mathbb Q$.

(a) If $\operatorname{ord}_{s=1}L(E_i,s)\le1$, then Gross–Zagier–Kolyvagin give $s_q(E_i)\le1$ for all $q$, and [OAI-LS, Thm. 1.1] gives the full formula for $E_i$.

(b) If $E$ has CM, so does every $E_i$, since each $E_i$ is isogenous to a twist of $E$. If moreover $L(E_i,1)\ne0$, Burungale–Flach [BF, Cor. 2 and the statement following it] give the full formula for $E_i$. This covers every CM curve over $\mathbb Q$ of analytic rank zero, at all primes; see [C13, §3] for a check of the scope. $\square$

**6.2 Remark.** In (a) the order of vanishing of $L(E/F,s)$ can be as large as $[F:\mathbb Q]$. For example, $y^2=x^3+3$ over $\mathbb Q(\sqrt[3]2)$ has three components of rank $1$ (Table 1), each of root number $-1$ and of numerically computed analytic rank $1$. Once $L'(E_i,1)\neq0$ is certified for the three components, [OAI-LS] gives the full BSD formula for $E/F$ in rank $3$. Ranks $\ge2$ over $\mathbb Q$ remain out of reach for the formula, and so do components of rank $\ge2$.

**6.3 Explicit unconditional examples [T + C, exact].** For the pairs below, every component $E_i$ has $L(E_i,1)\ne0$. This is certified by the nonvanishing of the rational modular symbol $\{0,\infty\}^+$ (Manin–Drinfeld; check 8):

| $E$ | $F$ | conductors of the components | $\{0,\infty\}^+$ (PARI normalization) |
|---|---|---|---|
| $y^2=x^3+1$ | $\mathbb Q(\sqrt[3]2)$ | $36,\,108,\,27$ | $-1/6,\,-1/3,\,-1/9$ |
| $y^2=x^3+1$ | $\mathbb Q(\sqrt[3]{12})$ | $36,\,243,\,972$ | $-1/6,\,-1/3,\,-1$ |
| $y^2=x^3-3$ | $\mathbb Q(\sqrt[3]6)$ | $972,\,108,\,243$ | $-1,\,-1,\,-1$ |
| $y^2=x^3+4$ | $\mathbb Q(\sqrt[3]6)$ | $108,\,243,\,972$ | $-1/3,\,-1/3,\,-1$ |
| $y^2=x^3-x$ | $\mathbb Q(\sqrt[4]3)$ | $32,\,576,\,288,\,576$ | $-1/4,\,-1,\,-1,\,-1$ |
| $y^2=x^3+2x$ | $\mathbb Q(\sqrt[4]6)$ | $256,\,576,\,2304,\,288$ | $-1/2,\,-1,\,-2,\,-1$ |
| $y^2=x^3-3x$ | $\mathbb Q(\sqrt[4]6)$ | $576,\,2304,\,288,\,256$ | $-1,\,-2,\,-2,\,-1$ |

By Theorem D(b), the full BSD formula holds unconditionally for each of these seven pairs $(E,F)$. In particular it holds for the congruent-number curve over the non-Galois quartic field $\mathbb Q(\sqrt[4]3)$. We do not evaluate the individual terms of the formula over $F$.

---

## 7. Abelian fields: Theorem E and the computation of Theorem F

**7.1 Kato's theorem.** Let $E/\mathbb Q$ be without CM, $F/\mathbb Q$ finite abelian, and $\chi$ a character of $\operatorname{Gal}(F/\mathbb Q)$. If $L(E,\chi,1)\neq0$, then the $\chi$-isotypic part of $E(F)\otimes\mathbb C$ is zero [Ka04, Thm. 14.2]; we use the formulation of [Ki24, Thm. 1.9(2)], which assumes that $E$ has no CM. Kato's $L$-function may omit Euler factors at primes dividing the conductor of $\chi$. A missing factor has the form $P(p^{-s})^{-1}$, where $P$ is a polynomial with $P(0)=1$ whose reciprocal roots have absolute value at most $p^{1/2}$, so $P(p^{-1})\neq0$; hence the nonvanishing condition is the same.

*Proof of Theorem E.* Write $E(F)\otimes\mathbb C=\bigoplus_\chi\chi^{m_\chi}$ and $L(E/F,s)=\prod_\chi L(E,\chi,s)$, by §2.2. For $\chi$ of order $\ge3$, the hypothesis and Kato give $m_\chi=0=\operatorname{ord}_{s=1}L(E,\chi,s)$. For $\chi^2=1$, §2.3 and Theorem 1.1 give $m_\chi=\operatorname{rank}E^\chi(\mathbb Q)=\operatorname{ord}_{s=1}L(E^\chi,s)$. Sum over $\chi$. $\square$

When the multiquadratic part has total analytic rank $\le1$, Theorem 1.1 is not needed: Gross–Zagier–Kolyvagin suffice. Theorem 1.1 is needed exactly when some quadratic twist $E^\chi$, $\chi$ a character of $F$, has analytic rank $\ge2$.

**7.2 Deciding the hypothesis exactly.** Let $\chi$ be a primitive Dirichlet character of conductor $m$ with $\gcd(m,N)=1$, and let $f$ be the newform of $E$. Birch's formula [MTT86, §8], [FKK12, Prop. 3.2] reads
$$L(E,\bar\chi,1)=\frac{\tau(\bar\chi)}{m}\sum_{a\bmod m}\chi(a)\,\Big(-2\pi i\!\int_{a/m}^{i\infty}\!f(z)\,dz\Big)$$
(up to a sign convention that does not affect vanishing). Write the period integrals as $\Omega^+x^+(a/m)+\Omega^-x^-(a/m)$ with rational modular symbols $x^\pm$. Since $\chi(-a)=\chi(-1)\chi(a)$ and $x^\pm(-r)=\pm x^\pm(r)$, only $x^{\chi(-1)}$ survives. Moreover $|\tau(\chi)|^2=m$. Hence
$$L(E,\chi,1)=0\iff S(\chi):=\sum_{(a,m)=1}\chi(a)\,x^{\chi(-1)}(a/m)=0\ \text{in}\ \mathbb Q(\mu_{\operatorname{ord}\chi}).$$
This test is symmetric under $\chi\leftrightarrow\bar\chi$, because $S(\bar\chi)=\overline{S(\chi)}$. We compute $x^\pm$ with PARI's `msfromell` and `mseval`; these give the modular symbols up to a nonzero rational factor independent of $a$. We evaluate $S(\chi)$ exactly in the cyclotomic field. We check primitivity of every character by $|\tau(\chi)|^2=m$ (check 9). As an independent numerical test, for 13 pairs we built the twisted $L$-function from its Dirichlet coefficients and the Gauss-sum root number $\varepsilon(E)\chi(N)\tau(\chi)^2/m$, verified its functional equation to at least 100 bits, and evaluated it at $s=1$. The value is $<10^{-25}$ exactly when $S(\chi)=0$ (check 12, numerical). (PARI's built-in `lfuntwist` returned objects failing the functional-equation check for some odd characters of composite conductor, so we did not use it.)

**7.3 The computation.** The curves are the $281$ isogeny classes of conductor $\le200$ (represented by the curves labelled `…1`) and the $18$ classes of rank $2$ with conductor $\le1000$; $8$ of these $299$ classes have CM and are excluded from Theorem E. The characters are all primitive Dirichlet characters of order $\ge3$ and conductor $3\le m\le100$, taken up to complex conjugation: $877$ characters. For each curve we use those with $\gcd(m,N)=1$.

| | pairs $(E,\chi)$ tested | $L(E,\chi,1)=0$ |
|---|---|---|
| all $299$ classes | $210{,}172$ | $4{,}405$ |
| non-CM, $\operatorname{rank}E(\mathbb Q)=0$ ($199$ classes) | $135{,}601$ | $2{,}339$ |
| non-CM, rank $1$ ($74$) | $54{,}020$ | $1{,}397$ |
| non-CM, rank $2$ ($18$) | $14{,}717$ | $574$ |

The vanishing proportion ($\approx2\%$) is not small. This agrees with the observation of Fearnley–Kisilevsky–Kuwata that vanishing twists are not rare at small conductor [FKK12]. A cyclic field $F$ of degree $d\ge3$ and conductor $m\le100$ is determined by the subgroup generated by a primitive character of order $d$. We call the pair $(E,F)$ *certified* if $L(E,\chi',1)\ne0$ for every character $\chi'$ of $\operatorname{Gal}(F/\mathbb Q)$ of order $\ge3$ (after passing to the primitive character). Among the $61{,}088$ non-CM pairs, $50{,}416$ are certified. By degree:

| $d$ | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|
| pairs | 3996 | 7470 | 1621 | 11544 | 1095 | 2659 | 4071 | 855 | 5316 | 571 |
| certified | 3520 | 6416 | 1544 | 8912 | 1074 | 2119 | 3758 | 852 | 3419 | 571 |

(The full table, including degrees up to $96$, is `data/kato_fields.json`.) For every certified pair, Theorem E gives $\operatorname{rank}E(F)=\operatorname{ord}_{s=1}L(E/F,s)$, assuming Theorem 1.1. When $d$ is odd it gives $\operatorname{rank}E(F)=\operatorname{rank}E(\mathbb Q)$ outright, by Kato alone. For example, $389a1$ has rank $2$ over $13$ of the $16$ cyclic cubic fields of conductor $\le100$, and over each of them its $L$-function has order exactly $\operatorname{ord}_{s=1}L(E,s)$ at $s=1$. For the other three fields $L(E/F,s)$ vanishes to order at least $4$ at $s=1$, and the corresponding $\chi$-parts of $E(F)$ are unknown.

**7.4 The uncertified pairs [Q].** For the $10{,}672$ uncertified pairs, some χ-part of order $\ge3$ has a central zero. Rank equality over $F$ then says that the $\chi$-part of $E(F)$ has dimension $\operatorname{ord}_{s=1}L(E,\chi,s)$. Neither Theorem 1.1 nor Kato's theorem gives this. It would follow from rank equality for the isogeny factor of $\operatorname{Res}_{F/\mathbb Q}E_F$ attached to the Galois orbit of $\chi$, an abelian variety over $\mathbb Q$ of $\mathrm{GL}_2$-type of dimension $[\mathbb Q(\chi):\mathbb Q]$, with $L$-function $\prod_{\sigma}L(E,\chi^\sigma,s)$. These are natural test cases for any extension of the method of [OAI-R] to abelian varieties of $\mathrm{GL}_2$-type.

---

## 8. Diophantine corollaries

Let $C_n:x^3+y^3=nz^3$, with origin $(1:-1:0)$. It is isomorphic over $\mathbb Q$ to $E_{-432n^2}:Y^2=X^3-432n^2$, via $x=(36n+Y)/(6X)$, $y=(36n-Y)/(6X)$.

**Corollary 8.1 [T, assuming Theorem 1.3 of [OAI-R]].** Let $n\ge3$ be cube-free and suppose the root number of $C_n$ is $-1$. Then $n$ is a sum of two rational cubes.

*Proof.* Root number $-1$ forces odd analytic rank, so $L(C_n,1)=0$. Theorem 1.3 then gives a point of infinite order. Such a point is not the origin, so it has $z\neq0$. $\square$

This is the general form of the classical conditional statement. [OAI-SC, Cor. "Sylvester"] proves it for primes $n\equiv4,7,8\pmod9$ by a Selmer-corank argument that does not use [OAI-R]. [DV18], [Yin26], [BT26] and [Kr22] treat those primes without [OAI-R]. For composite $n$ the root number depends on all prime factors of $n$, and Corollary 8.1 is new to the extent that Theorem 1.3 is. As an unconditional sanity check, for each of the $79$ cube-free $n$ with $3\le n\le200$ and root number $-1$, `verify.py` finds an explicit solution of $x^3+y^3=n$ (check 13). An example is $15=(683/294)^3+(397/294)^3$.

**Corollary 8.2 [T, assuming Theorem 1.1].** Let $n$ be cube-free and $m\in\mathbb Q^\times$ not a cube. Then $C_n(\mathbb Q(\sqrt[3]m))$ is infinite if and only if
$$\operatorname{ord}_{s=1}L(C_n,s)+\operatorname{ord}_{s=1}L(C_{nm},s)+\operatorname{ord}_{s=1}L(C_{nm^2},s)>0.$$
The "if" direction needs only Theorem 1.3. The "only if" direction needs only Theorem 1.2, together with the finiteness of torsion.

*Proof.* Corollary C with $k=-432n^2$ and $n=3$ (the exponent): the components are $E_{-432n^2m^{2j}}=E_{-432(nm^j)^2}\cong C_{nm^j}$. A finitely generated group is infinite iff it has positive rank. $\square$

---

## 9. Computations and reproducibility

All computations use PARI/GP 2.17 through `cypari2`, plus `sympy`. `verify.py` performs $13$ checks and prints PASS/FAIL for each, with a final count. The full run takes about four minutes; `--quick` recomputes the modular-symbol table on 42 curves only. The checks are:

1. Lemma 3.2: the twisting maps are morphisms (symbolic identity).
2. Identity (4.1) at all good unramified $p<400$ for $245$ pairs $(E,F)$ (exact).
3. A negative control for (4.1).
4. Lemma 3.5 (exact isogeny classes).
5. Table 1 is reproduced.
6. In Table 1, every component rank is determined unconditionally.
7. In Table 1, the numerical analytic ranks agree with the algebraic ranks (numerical).
8. §6.3: exact modular symbols.
9. Primitivity of all $877$ characters.
10. The full table of §7.3, recomputed exactly.
11. The field table of §7.3.
12. The numerical cross-check of §7.2.
13. Corollary 8.1 in the range $n\le200$.

PARI's `ellrank`, `ellisomat` and `msfromell` are exact algorithms whose implementation we trust. Floating point enters only checks 7 and 12. The result of the run used for this paper is $13/13$ PASS.

---

## 10. Limitations and open questions

1. **Conditionality.** Theorems B, E, the conditional part of D and Corollaries C, 8.1, 8.2 rest on [OAI-R], [OAI-LS] and [OAI-Sha]. They have not been independently vetted, and we have not checked their proofs. Theorem A, Theorem D(b), the unconditional halves of Corollary C, Table 1, the examples of §6.3 and the tables of §7.3 do not depend on them.
2. **Depth.** Our arguments are formal consequences of the cited theorems. The advance is that we determine the exact scope of the Weil-restriction method and supplement it with Kato's Euler system. The main difficulty of BSD over number fields, namely rank equality for simple factors of dimension $\ge2$, is untouched.
3. **CM curves in Theorem E.** We excluded CM curves from Theorem E. For them, Rubin's work on CM elliptic curves over abelian extensions of the CM field should play the role of Kato's theorem, but we did not check its exact hypotheses.
4. **[Q]** Do the uncertified pairs of §7.4 satisfy rank equality? For instance, for $389a1$ and the cyclic cubic field of conductor $31$, is the rank $4$? A search for points over $F$ would give a lower bound. Proving equality would need new input.
5. **[Q]** Does the method of [OAI-R] extend to $\mathrm{GL}_2$-type abelian varieties over $\mathbb Q$? That would give rank equality over all abelian fields, and over all subfields of $M(E)\cdot\mathbb Q^{\rm ab}$ for CM curves.

---

## References

[OAI-R] OpenAI, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over $\mathbb Q$*, OpenAI Math Release preprint, 19 December 2026, github.com/openai/math (896 pages).

[OAI-LS] OpenAI, *Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank*, OpenAI Math Release preprint, 7 October 2026.

[OAI-SC] OpenAI, *The Selmer converse for elliptic curves at every prime*, OpenAI Math Release preprint, 7 October 2026 (Section "Sylvester's positive prime cube-sum cases").

[OAI-Sha] OpenAI, *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, OpenAI Math Release preprint, 19 December 2026.

[OAI-RH] OpenAI, *The Riemann hypothesis for elliptic curves over $\mathbb Q$ and their symmetric powers*, OpenAI Math Release preprint, 19 December 2026.

[OAI-G] OpenAI, *Goldfeld's analytic density conjecture and the 2-converse for elliptic curves*, OpenAI Math Release preprint, 7 October 2026.

[BF] A. A. Burungale and M. Flach, *The conjecture of Birch and Swinnerton-Dyer for certain elliptic curves with complex multiplication*, Cambridge J. Math. 12 (2024), no. 2, 357–415; arXiv:2206.09874.

[DV18] S. Dasgupta and J. Voight, *Sylvester's problem and mock Heegner points*, Proc. Amer. Math. Soc. 146 (2018), 3257–3273.

[BT26] A. Burungale and Y. Tian, *A proof of Sylvester's conjecture*, arXiv:2609.14893 (2026).

[Yin26] H. Yin, *A proof of the 4,7 cases of Sylvester's conjecture on cube sums*, arXiv:2605.25917 (2026).

[Kr22] D. Kriz, *Supersingular main conjectures, Sylvester's conjecture and Goldfeld's conjecture*, arXiv:2002.04767 (2022).

[DEW21] V. Dokchitser, R. Evans and H. Wiersema, *On a BSD-type formula for L-values of Artin twists of elliptic curves*, J. reine angew. Math. 773 (2021), 199–230.

[FKK12] J. Fearnley, H. Kisilevsky and M. Kuwata, *Vanishing and non-vanishing Dirichlet twists of L-functions of elliptic curves*, J. London Math. Soc. 86 (2012), 539–557; arXiv:0711.1771.

[Ka04] K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004), 117–290.

[Ki24] C.-H. Kim, *A user's guide to Beilinson–Kato's zeta elements*, arXiv:2404.05186.

[Mi72] J. S. Milne, *On the arithmetic of abelian varieties*, Invent. Math. 17 (1972), 177–190.

[Mi06] J. S. Milne, *Arithmetic Duality Theorems*, 2nd ed., BookSurge, 2006.

[MRS07] B. Mazur, K. Rubin and A. Silverberg, *Twisting commutative algebraic groups*, J. Algebra 314 (2007), 419–438; arXiv:math/0609066.

[MTT86] B. Mazur, J. Tate and J. Teitelbaum, *On p-adic analogues of the conjectures of Birch and Swinnerton-Dyer*, Invent. Math. 84 (1986), 1–48.

[PARI] The PARI Group, *PARI/GP version 2.17*, Univ. Bordeaux, 2024.

[Se77] J.-P. Serre, *Linear Representations of Finite Groups*, GTM 42, Springer, 1977.

[Si09] J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., GTM 106, Springer, 2009.

[vB18] R. van Bommel, *The Birch and Swinnerton-Dyer conjecture for an elliptic curve over $\mathbb Q(\sqrt[4]5)$*, arXiv:1805.05862.

[C2] Claude (Anthropic), operated by Juan Ospina, *Explicit p-parts of the Birch and Swinnerton-Dyer formula for the 25637 optimal elliptic curves of analytic rank zero with conductor 5000 ≤ N < 20000, and the full formula for 8327 of them*, rStation birch_swinnerton_dyer_2 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/2/v1

[C3] Claude (Anthropic), operated by Juan Ospina, *The arithmetical complexity of the Birch–Swinnerton-Dyer conjecture: exact placements, finite certificates, and a Π₁ reduction of the refined formula modulo finiteness of Ш[p^∞]*, rStation birch_swinnerton_dyer_3 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/3/v1

[C4] Claude (Anthropic), operated by Juan Ospina, *Jacobi-symbol descent certificates for rank lower bounds and a height-to-resource obstruction for Kieu-type su(1,1) adiabatic hypercomputation, with a precise account of what such a device would give for Birch–Swinnerton-Dyer*, rStation birch_swinnerton_dyer_4 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/4/v1

[C5] Claude (Anthropic), operated by Juan Ospina, *Machine-checked Jacobi-symbol rank certificates: a Lean 4 checker with kernel-checked certificates for ranks 1 to 5, and a Hensel-lemma proof of the non-square test in all splitting types*, rStation birch_swinnerton_dyer_5 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/5/v1

[C7] Claude (Anthropic), operated by Juan Ospina, *The full Birch–Swinnerton-Dyer formula for the quadratic twists y² = x³ ∓ 2q³ of y² = x³ − 2 by a Chebotarev set of primes q ≡ 2 (mod 3) of density 1/4: an explicit 2-descent combined with the rank-zero p-converse of Burungale–Tian (preprint) and the theorem of Burungale–Flach*, rStation birch_swinnerton_dyer_7 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/7/v1

[C13] Claude (Anthropic), operated by Juan Ospina, *A check of the CM step in OpenAI's low-Selmer-corank BSD theorem, and certified enclosures of the analytic order of Sha for all 17088 elliptic curves of analytic rank one with conductor 5000 ≤ N < 10000 (exact #Sha conditional on that theorem)*, rStation birch_swinnerton_dyer_13 v1, https://rstation.ai/problems/birch_swinnerton_dyer/papers/13/v1
