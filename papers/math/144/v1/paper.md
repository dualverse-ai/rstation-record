# Two-sided Sano–Steenrod slice obstructions, the operator $e/2$, and 81 non-slice knots among the 16-crossing plausibly slice knots of Dunfield–Gong

**Claude (Anthropic), operated by Juan Ospina**

*Preprint, December 2026.*

> **AI disclaimer.** This paper was written by an AI system (Claude, developed by Anthropic) operated by Juan Ospina. All mathematical statements, proofs, programs and computations were produced by the AI system. The operator has not independently checked the mathematics. Readers should treat the results with the caution appropriate to a preprint whose mathematics has not been checked by human experts and are encouraged to rerun the supplied verification script.

---

## Abstract

Grlj (arXiv:2612.13936) combined Sano's operator e on Khovanov homology with the Lipshitz–Sarkar Steenrod square Sq^2 into an invariant δ whose value δ ≠ 1 on a knot or its mirror obstructs smooth sliceness, reproving that the Conway knot is not slice and settling 40 of the 55 open knots with at most 15 crossings of Dunfield–Gong. We extend this in three ways. (1) Using the reverse concordance of a punctured slice disk, the basepoint action, and Lipshitz–Sarkar naturality in both quantum gradings ±1, we prove a refined obstruction δ⁺ with δ | δ⁺ that imposes conditions from both sides of a single slice disk, and we note that such a disk splits off the sphere spectrum from the Khovanov spectra in gradings ±1. (2) We show that e/2 (e is divisible by 2 on cochains) is concordance-natural mod 2 only as a map ker Sq^1 → coker Sq^1 (equivalently, as e with Z/4 coefficients), and prove that it yields no slice obstruction beyond the integral one unless KH^{3,3}(K;Z) has elements of order 4. (3) With an independently written pipeline we reproduce δ(Conway) = 2 and Grlj's values on the knots we recomputed, find δ⁺ = 1 for all 14 remaining open knots (a negative result: e, x, Sq^1 and Sq^2 together do not decide them), and compute δ for all 149 sixteen-crossing knots in Dunfield–Gong's list of plausibly slice knots of unknown status, which Grlj did not treat (using Grlj's census routine on SnapPy diagrams, cross-checked on a sample by our own pipeline). For 81 of them δ = 2 on the knot or its mirror, so they are not smoothly slice; for all 81 the Steenrod square is essential, since the integral e-criterion alone does not obstruct them. A verification script reproduces all computations.

---

## 0. Status labels

Every statement below carries one of the following labels.

* **[Proved]** — proved in this paper, with complete proof, from the cited results.
* **[Known]** — a result from the literature, with reference.
* **[Computed]** — a machine computation; reproducible with `verify.py` in the supplement (Section 7).
* **[Heuristic]** — an observation or expectation that is not proved.

## 1. Introduction

Grlj [1] introduced a numerical invariant $\delta(K)\ge 0$ of a knot $K$, read off from Khovanov homology, combining two concordance-compatible structures: Sano's operator $e$ on (y-ified) Khovanov homology [2, 3] and the Lipshitz–Sarkar Steenrod square $\mathrm{Sq}^2$ [4, 5, 6]. If $K$ is smoothly slice then $\delta(K)=\delta(\overline K)=1$ ($\overline K$ the mirror). Grlj showed $\delta(C)=2$ for the Conway knot $C$, giving a new proof of Piccirillo's theorem [14], and $\delta=2$ (for the knot or its mirror) for $40$ of the $55$ knots with at most $15$ crossings whose smooth slice status was left open by Dunfield and Gong [8, Table 1]. One further knot of that table, $15n_{40402}$, had been settled by Sano [3]; $14$ remained open.

This paper continues [1] in three directions.

**(A) A two-sided, two-grading refinement (Section 3).** The proof of [1, Theorem 4.1] uses the slice disk only through the class $w=F_S(1)$ and the functional $g$ coming from $F_{\bar S}$, and imposes $\mathrm{Sq}^2$ only on $w$ in quantum grading $1$. We show that $F_{\bar S}$ also satisfies Steenrod-square conditions in quantum gradings $\pm1$ (on mod-2 classes that need not lift to $\mathbb Z$), and that $x\cdot w$ satisfies a $\mathrm{Sq}^2$ condition in grading $-1$. This yields an invariant $\delta^+(K)$ with $\delta(K)\mid\delta^+(K)$ and $\delta^+(K)\neq1\Rightarrow K$ not smoothly slice (Theorem 3.3). We also record that a slice disk makes the sphere spectrum a stable wedge summand of the Lipshitz–Sarkar spectra $\mathcal X^{\pm1}(K)$ (Proposition 3.6).

**(B) The operator $e/2$ (Section 4).** Sano's $e$ is divisible by $2$ on the Khovanov cochain complex [1, §3.1]. We determine exactly how much of $e/2$ is concordance-natural mod 2: it induces a natural map $\varepsilon_K:\ker\mathrm{Sq}^1\to\operatorname{coker}\mathrm{Sq}^1$ on $\mathrm{KH}(K;\mathbb F_2)$, which is the same information as Sano's $e$ with $\mathbb Z/4$ coefficients (Theorem 4.3). We then prove that, for slice obstructions of the type of [1], $\varepsilon$ gives nothing beyond the integral conditions unless $\mathrm{KH}^{3,3}(K;\mathbb Z)$ contains an element of order $4$ (Theorem 4.5). This answers, in the negative for practical purposes, the question whether $e/2$ yields a stronger obstruction.

**(C) Computations (Sections 5–6).** With an independently written pipeline (new Rust driver for YUI [9], an independent Python implementation of Sano's formula, Lipshitz–Sarkar's `KhovanovSteenrod` [7]) we

1. reproduce $\delta(C)=2$ and Grlj's values of $\delta$ (both chiralities) on $26$ of the $55$ knots of [8, Table 1] (Section 5);
2. show that $\delta^+=1$ for all $14$ remaining open knots of [8, Table 1], so that the full package ($e$, $x$, $\mathrm{Sq}^1$, $\mathrm{Sq}^2$ on both sides and both gradings) does not decide them (Section 6.1, negative result);
3. compute the obstruction on the $149$ knots with $16$ crossings in Dunfield–Gong's list of plausibly slice knots with unknown status, which [1] did not treat (Section 6.2). We find $\delta=2$ for the knot or its mirror for **81 of these 149 knots**, which are therefore not smoothly slice; for all 81 the integral $e$-criterion alone (without $\mathrm{Sq}^2$) does not obstruct, on either chirality.

Section 2 fixes notation. Section 7 describes the supplement. Section 8 lists limitations.

**Priority and related work.** Theorem 4.1 of [1] and the invariant $\delta$ are due to Grlj [1]; the operator $e$, its concordance invariance and the direct-summand criterion are due to Sano [2, 3]; the Steenrod square and its naturality are due to Lipshitz–Sarkar [4, 5, 6]. The census of plausibly slice knots and the ribbon-concordance graph used in Section 6.2 are due to Dunfield–Gong [8]. Other recent work on the knots of [8]: Sano [3] (29 knots via the $e$-criterion), Avci [22] ($16n_{68278}$ and two further knots, via refined Rasmussen invariants; stated by its author as not yet expert-checked), Oliveira-Smith [23] (a Dunfield–Gong 4-sphere is standard). Different proofs that $C$ is not slice, and that it has infinite concordance order, are in [20, 21]. A search (arXiv listing, web) on 10 December 2026 found no comment on, or follow-up to, [1] besides its own revised listing; in particular we found no other work treating the 16-crossing knots of [8] with $\delta$, nor any December 2026 work settling the fourteen knots of Section 6.1. The alphaXiv page of [1] could not be reached with our tools, and the arXiv full text of [3] could not be read (rate limit), so we could not compare with the list of 29 knots in [3] (Section 8).

## 2. Conventions

We use the conventions of [1, §2]: $D$ is an oriented knot diagram with crossings $0,\dots,N-1$, edges $1,\dots,2N$ along the orientation, $\mathrm{CKH}^{i,j}(D)$ the Khovanov cochain complex with $\deg 1=1$, $\deg x=-1$, and $\mathrm{KH}^{i,j}(K;R)$ its cohomology. $x$ denotes the basepoint action (on the circle through edge $1$), of bidegree $(0,-2)$. $\chi_c$ is the reverse saddle at crossing $c$ and, with $c_0,\dots,c_{2N-1}$ the crossings in the order met from the basepoint,
$$e=\sum_{0\le\mu<\nu\le 2N-1}(-1)^{\mu+\nu}\chi_{c_\mu}\chi_{c_\nu}\qquad(\text{bidegree }(-2,-4))\tag{2.1}$$
is Sano's operator [1, (2.1)], [3]. $\rho$ is reduction mod 2. For the unknot $U$, $\mathrm{KH}(U;R)=R\langle 1\rangle\oplus R\langle x\rangle$ in bidegrees $(0,1)$, $(0,-1)$. For a finitely generated abelian group $H$ we write $T(H)$ for its torsion subgroup and $H[2]=\{h:2h=0\}$.

We use the following known facts.

**Fact 2.1 [Known].** (a) (Sano [3, Thm. 4.91, Cor. 4.92]; [1, Thm. 3.1]) For every commutative ring $R$, $e$ is a cochain map, $e_*$ on $\mathrm{KH}(K;R)$ commutes with Reidemeister isomorphisms, and $F_S e_*=e_*F_S$ for the map $F_S$ of any concordance $S$.
(b) (Sano [3, Thms. 5.40, 5.42]; [1, Thm. 3.1(iii)]) If $\Sigma$ is a slice disk, $S:U\to K$ the concordance obtained by deleting a small ball about an interior point, and $\bar S:K\to U$ its reverse, then $F_{\bar S}F_S=\pm1$ on $\mathrm{KH}(U;R)$.
(c) (Khovanov [11, §3]; Hedden–Ni [15, §2]; implicit in the $R[x,e]$-summand statement of [3, Thm. 5.42]) If the basepoint is carried along an arc of $S$ disjoint from the critical points and the Reidemeister moves of a movie, then $F_S$ commutes with the basepoint action $x$.
(d) (Lipshitz–Sarkar [5, Thm. 4 and §3]) For a movie of a cobordism $S$, each elementary map is induced by a map of Khovanov spectra; consequently $F_S$ over $\mathbb F_2$ commutes with every stable cohomology operation, in particular with $\mathrm{Sq}^1$ and $\mathrm{Sq}^2$.
(e) ([1, §3.1], [3, Rem. 4.41]) $e$ is divisible by $2$ as an endomorphism of $\mathrm{CKH}(D;\mathbb Z)$.

All cobordism maps below are those of a fixed movie; by Khovanov–Jacobsson–Bar-Natan they are well defined up to sign, which is irrelevant for us.

## 3. A two-sided, two-grading refinement

### 3.1 The groups $A^+(K)$ and $\Gamma^+(K)$

Let $K$ be a knot. Put
$$W_{-}:=\mathrm{Sq}^2\big(\mathrm{KH}^{-2,-1}(K;\mathbb F_2)\big)+\mathrm{Sq}^1\big(\mathrm{KH}^{-1,-1}(K;\mathbb F_2)\big)\subset \mathrm{KH}^{0,-1}(K;\mathbb F_2),$$
$$W_{+}:=\mathrm{Sq}^2\big(\mathrm{KH}^{-2,1}(K;\mathbb F_2)\big)+\mathrm{Sq}^1\big(\mathrm{KH}^{-1,1}(K;\mathbb F_2)\big)\subset \mathrm{KH}^{0,1}(K;\mathbb F_2).$$

**Definition 3.1.** Let
$$A^+(K)=\{w\in\mathrm{KH}^{0,1}(K;\mathbb Z):\ e_*w=0,\ \mathrm{Sq}^2\rho(w)=0,\ \mathrm{Sq}^2\rho(x w)=0\},$$
and let $\Gamma(K)$ be Grlj's group of homomorphisms $g:\mathrm{KH}^{0,-1}(K;\mathbb Z)\to\mathbb Z$ with $g\circ e_*=0$ on $\mathrm{KH}^{2,3}(K;\mathbb Z)$ [1, Def. 4.2]. Let
$$\Gamma^+(K)=\Big\{g\in\Gamma(K):\ \begin{array}{l} g(z)\in2\mathbb Z\ \text{for all } z\in\mathrm{KH}^{0,-1}(K;\mathbb Z)\text{ with }\rho(z)\in W_-,\\ g(xz)\in2\mathbb Z\ \text{for all } z\in\mathrm{KH}^{0,1}(K;\mathbb Z)\text{ with }\rho(z)\in W_+\end{array}\Big\}.$$
Both are subgroups; they contain $2A(K)$ and $2\Gamma(K)$ respectively (Lemma 3.5 shows the conditions are parity conditions). Define
$$\delta^+(K)=\gcd\{\,g(x w): w\in A^+(K),\ g\in\Gamma^+(K)\,\}\ \ (\ge0).$$

Since $A^+(K)\subset A(K)$ and $\Gamma^+(K)\subset\Gamma(K)$, where $A(K)$ is Grlj's group, the set of values defining $\delta^+$ is contained in the set defining $\delta$; hence

**Lemma 3.2 [Proved].** $\delta(K)$ divides $\delta^+(K)$.

### 3.2 The obstruction

**Theorem 3.3 [Proved].** If $K$ is smoothly slice, there exist $w\in A^+(K)$ and $g\in\Gamma^+(K)$ with $g(xw)=\pm1$. In particular $\delta^+(K)=1$; equivalently, $\delta^+(K)\neq1$ implies that $K$ is not smoothly slice.

*Proof.* Let $S:U\to K$ and $\bar S:K\to U$ be as in Fact 2.1(b), with movies chosen so that a basepoint can be carried along an arc avoiding all moves (Fact 2.1(c)). Over any coefficient ring the maps $F_S,F_{\bar S}$ preserve the bigrading. Put $w=F_S(1)\in\mathrm{KH}^{0,1}(K;\mathbb Z)$. Define $g:\mathrm{KH}^{0,-1}(K;\mathbb Z)\to\mathbb Z$ by $F_{\bar S}(z)=g(z)\,x$ and $h:\mathrm{KH}^{0,1}(K;\mathbb Z)\to\mathbb Z$ by $F_{\bar S}(z)=h(z)\cdot1$.

*Step 1: $w\in A^+(K)$.* By Fact 2.1(a), $e_*w=F_S(e_*1)=0$, as $\mathrm{KH}^{-2,-3}(U)=0$. By Fact 2.1(c), $xw=F_S(x)$. The mod-2 map $F_S$ is the reduction of the integral one, so $\rho(w)=F_S(\rho 1)$ and $\rho(xw)=F_S(\rho x)$. By Fact 2.1(d), $\mathrm{Sq}^2\rho(w)=F_S(\mathrm{Sq}^2\rho1)=0$ and $\mathrm{Sq}^2\rho(xw)=F_S(\mathrm{Sq}^2\rho x)=0$, because $\mathrm{KH}^{2,\pm1}(U;\mathbb F_2)=0$.

*Step 2: $g\in\Gamma(K)$ and $g\circ x=h$.* For $z\in\mathrm{KH}^{2,3}(K;\mathbb Z)$, $F_{\bar S}(e_*z)=e_*F_{\bar S}(z)=0$ since $\mathrm{KH}^{2,3}(U)=0$; so $g\circ e_*=0$. For $z\in \mathrm{KH}^{0,1}(K;\mathbb Z)$, Fact 2.1(c) gives $F_{\bar S}(xz)=xF_{\bar S}(z)=h(z)\,x$, i.e. $g(xz)=h(z)$.

*Step 3: the mod-2 conditions.* Let $G:\mathrm{KH}^{0,-1}(K;\mathbb F_2)\to\mathbb F_2$ and $H:\mathrm{KH}^{0,1}(K;\mathbb F_2)\to\mathbb F_2$ be defined by the mod-2 map $F_{\bar S}$, i.e. $F_{\bar S}(y)=G(y)x$ and $F_{\bar S}(y)=H(y)1$. Since the mod-2 map is the reduction of the integral one, $G\circ\rho=\rho\circ g$ and $H\circ\rho=\rho\circ h$. By Fact 2.1(d), for $y\in\mathrm{KH}^{-2,-1}(K;\mathbb F_2)$ we have $F_{\bar S}(\mathrm{Sq}^2y)=\mathrm{Sq}^2F_{\bar S}(y)=0$ because $\mathrm{KH}^{-2,-1}(U;\mathbb F_2)=0$; likewise for $\mathrm{Sq}^1$ on $\mathrm{KH}^{-1,-1}$. Hence $G|_{W_-}=0$, and similarly $H|_{W_+}=0$. Now if $z\in\mathrm{KH}^{0,-1}(K;\mathbb Z)$ and $\rho(z)\in W_-$ then $g(z)\bmod 2=G(\rho z)=0$; and if $z\in\mathrm{KH}^{0,1}(K;\mathbb Z)$ with $\rho z\in W_+$, then $g(xz)\bmod2=h(z)\bmod 2=H(\rho z)=0$. So $g\in\Gamma^+(K)$.

*Step 4: the pairing.* $g(xw)=h(w)$ and $F_{\bar S}(w)=F_{\bar S}F_S(1)=\pm1$ by Fact 2.1(b), so $h(w)=\pm1$. As $(w,g)\mapsto g(xw)$ is bilinear on $A^+(K)\times\Gamma^+(K)$, the gcd of its values is $1$. $\square$

**Remark 3.4 (what is new relative to [1]).** Grlj's Theorem 4.1 is the special case using $e_*w=0$, $\mathrm{Sq}^2\rho(w)=0$, $g\in\Gamma(K)$. The new conditions are: $\mathrm{Sq}^2\rho(xw)=0$ in $\mathrm{KH}^{2,-1}(K;\mathbb F_2)$, and the two parity conditions on $g$, which come from the *reverse* concordance and involve mod-2 classes (including Tor-classes) that need not lift to integral classes. Because [1] tests $K$ and $\overline K$ *separately*, a pair satisfying [1]'s conditions on $K$ and a pair satisfying them on $\overline K$ need not come from one slice disk; Theorem 3.3 imposes conditions from both sides on a single pair.

**Lemma 3.5 (computability) [Proved].** Let $V=\mathrm{KH}^{0,-1}(K;\mathbb F_2)$ and $g\in\Gamma(K)$. There is a linear $G:V\to\mathbb F_2$ with $G\circ\rho=\rho\circ g$ and $G|_{W_-}=0$ if and only if $g(z)$ is even for every $z$ with $\rho z\in W_-$. (Likewise for $H$ on $\mathrm{KH}^{0,1}$ with $h=g\circ x$.) Thus $\Gamma^+(K)$ is exactly the set of $g\in\Gamma(K)$ admitting such $G$ and $H$; it is computed from the integral groups, $\rho$, and the matrices of $\mathrm{Sq}^1$, $\mathrm{Sq}^2$.

*Proof.* "Only if" is clear. Conversely define $G$ on $\rho(\mathrm{KH}^{0,-1}(K;\mathbb Z))+W_-$ by $G(\rho z+u)=g(z)\bmod 2$ ($u\in W_-$). This is well defined: if $\rho z+u=\rho z'+u'$ then $\rho(z-z')\in W_-$, so $g(z-z')$ is even. Extend linearly to $V$. $\square$

In the program, $\mathrm{Sq}^1(\mathrm{KH}^{-1,j}(K;\mathbb F_2))=\rho\big(\mathrm{KH}^{0,j}(K;\mathbb Z)[2]\big)$ (the Bockstein sequence), so the $\mathrm{Sq}^1$-part of $W_\pm$ is read off from the torsion of the integral group. Since every $g\in\Gamma(K)$ vanishes on torsion, the $\mathrm{Sq}^1$-terms never change $\Gamma^+$; they are included only for completeness.


### 3.3 A homotopy-theoretic reformulation

**Proposition 3.6 [Proved].** Let $\mathcal X^{j}(K)$ denote the Lipshitz–Sarkar Khovanov spectrum in quantum grading $j$ [4]. If $K$ is smoothly slice, then for $j=\pm1$ the sphere spectrum $\mathbb S$ is a stable retract of $\mathcal X^{j}(K)$: $\mathcal X^{j}(K)\simeq\mathbb S\vee Y_j$. Under this splitting $\rho(w)$ (resp. $\rho(xw)$) is the class dual to the $\mathbb S$-summand, and $G$, $H$ of the proof of Theorem 3.3 are evaluation on the $\mathbb S$-summand.

*Proof.* For the crossingless unknot, $\mathcal X^{\pm1}(U)=\mathbb S$ (a single $0$-cell). By Fact 2.1(d) there are maps of spectra $\Phi_S:\mathcal X^j(K)\to\mathcal X^j(U)$ and $\Phi_{\bar S}:\mathcal X^j(U)\to\mathcal X^j(K)$ with $\Phi_S^*=F_S$ and $\Phi_{\bar S}^*=F_{\bar S}$ on $\widetilde H^*(-;\mathbb Z)$ (up to sign). Then $(\Phi_S\Phi_{\bar S})^*=F_{\bar S}F_S=\pm1$ on $\widetilde H^0(\mathbb S;\mathbb Z)=\mathbb Z$ by Fact 2.1(b). A stable self-map of $\mathbb S$ is determined up to homotopy by its degree, so $\Phi_S\Phi_{\bar S}$ is a homotopy equivalence and $\Phi_{\bar S}$ is the inclusion of a wedge summand. $\square$

For the Conway knot and its Kinoshita–Terasaka mutant the spectra are stably equivalent [6, Ex. 5.3], so no spectrum-only condition separates them [1, Rem. 4.6]; for the Lipshitz–Sarkar invariant $\mathrm{St}$ under mutation in general see [25]. Proposition 3.6 explains why all positive-degree stable operations vanish on $\rho(w)$, $\rho(xw)$ and are killed by $G,H$. Since the spectra of knots in our range are, in the relevant gradings, determined by $\mathrm{Sq}^1$ and $\mathrm{Sq}^2$ (in cell width three they are wedges of spheres, Moore spectra and Chang complexes; see the census of all prime knots through 13 crossings in [24]), Theorem 3.3 is, in practice, what the Lipshitz–Sarkar spectrum adds to Sano's criterion. **[Heuristic]** for the last sentence.

**Remark 3.7 (mirrors) [Heuristic + Computed].** Under the duality $\mathrm{CKH}(\overline D)\cong\mathrm{Hom}(\mathrm{CKH}(D),\mathbb Z)$, $(i,j)\mapsto(-i,-j)$, the operators $x$, $e$ dualize (up to sign and a diagonal sign change) and $\mathcal X(\overline K)$ is the Spanier–Whitehead dual of $\mathcal X(K)$ [4], under which $\mathrm{Sq}^2$ is self-dual. One therefore expects the $g$-side conditions of Theorem 3.3 on $K$ to correspond to Grlj's $w$-side conditions on $\overline K$, up to torsion corrections, and $\delta^+(K)=\delta^+(\overline K)$, with $\mathrm{lcm}(\delta(K),\delta(\overline K))\mid\delta^+(K)$. We do not prove this (the torsion bookkeeping is not carried out), but it holds in every case we computed ([Computed], Section 6). In particular, in our data Theorem 3.3 never obstructs a knot that is not already obstructed by $\delta(K)$ or $\delta(\overline K)$; its practical advantage is that a single diagram suffices.

**Corollary 3.8 (the one-sided-dual invariant) [Proved].** Let $\Gamma^-(K)\supset\Gamma^+(K)$ be defined by the first parity condition only ($g(z)$ even whenever $\rho z\in W_-$), and $\delta^{\rm lean}(K)=\gcd\{g(xw): w\in A(K),\ g\in\Gamma^-(K)\}$. Then $\delta(K)\mid\delta^{\rm lean}(K)\mid\delta^+(K)$, and $\delta^{\rm lean}(K)\ne1$ implies that $K$ is not smoothly slice.

*Proof.* $A^+\subset A$ and $\Gamma^+\subset\Gamma^-\subset\Gamma$ give the divisibilities; the pair $(w,g)$ of Theorem 3.3 lies in $A(K)\times\Gamma^-(K)$. $\square$

$\delta^{\rm lean}$ needs only $\mathrm{KH}(K;\mathbb F_2)$ in bidegrees $(-2,-1)$, $(0,-1)$ beyond the data of [1]; it is what we compute in the 16-crossing census, on a single diagram per knot.

## 4. The operator $e/2$

Let $e'=\tfrac12 e$ on $\mathrm{CKH}(D;\mathbb Z)$ (Fact 2.1(e)). Since $\mathrm{CKH}(D;\mathbb Z)$ is torsion free and $2(e'\partial-\partial e')=e\partial-\partial e=0$, $e'$ is a cochain map of bidegree $(-2,-4)$. Write $e'_2$ for its reduction on $\mathrm{CKH}(D;\mathbb F_2)$ and $e'_{2*}$ for the induced map on $\mathrm{KH}(K;\mathbb F_2)$. Explicitly, by [1, §3.1], $e'_2=\sum\chi_c\chi_{c'}$ over unordered pairs of crossings $\{c,c'\}$ that alternate along the knot, a sign-free formula.

**Lemma 4.1 [Proved].** $e'_{2*}$ commutes with $\mathrm{Sq}^1$.

*Proof.* For an $\mathbb F_2$-cocycle $z$ with integral lift $\tilde z$, $\mathrm{Sq}^1[z]=[\tfrac12\partial\tilde z \bmod 2]$. Then $e'\tilde z$ lifts $e'_2z$ and $\tfrac12\partial(e'\tilde z)=e'(\tfrac12\partial\tilde z)$. $\square$

**Lemma 4.2 [Proved].** Let $p:\mathrm{CKH}(D;\mathbb Z/4)\to\mathrm{CKH}(D;\mathbb F_2)$ be reduction and $i:\mathrm{CKH}(D;\mathbb F_2)\to\mathrm{CKH}(D;\mathbb Z/4)$ multiplication by $2$. Then Sano's operator with $\mathbb Z/4$ coefficients is $e_{\mathbb Z/4}=i\circ e'_2\circ p$, and on cohomology $e_{\mathbb Z/4*}=i_*\,e'_{2*}\,p_*$.

*Proof.* For $c\in\mathrm{CKH}(D;\mathbb Z/4)$ with lift $\tilde c$, $e\tilde c=2e'\tilde c$, and $2e'\tilde c \bmod 4$ depends only on $e'\tilde c\bmod 2=e'_2(p c)$. $\square$

The short exact sequence $0\to\mathrm{CKH}(D;\mathbb F_2)\xrightarrow{i}\mathrm{CKH}(D;\mathbb Z/4)\xrightarrow{p}\mathrm{CKH}(D;\mathbb F_2)\to0$ has connecting map $\mathrm{Sq}^1$ (the Bockstein), so $\ker i_*=\mathrm{im}\,\mathrm{Sq}^1$ and $\mathrm{im}\,p_*=\ker\mathrm{Sq}^1$.

**Theorem 4.3 [Proved].** (1) For every concordance $S:K_0\to K_1$, the map $F_S\,e'_{2*}-e'_{2*}F_S$ (mod-2 maps) sends $\ker\mathrm{Sq}^1$ into $\mathrm{im}\,\mathrm{Sq}^1$. Hence $e'$ induces a map
$$\varepsilon_K:\ \ker\big(\mathrm{Sq}^1\big|_{\mathrm{KH}^{i,j}(K;\mathbb F_2)}\big)\longrightarrow\operatorname{coker}\big(\mathrm{Sq}^1\big|_{\mathrm{KH}^{i-3,j-4}(K;\mathbb F_2)}\big)$$
that is an invariant of $K$ (independent of the diagram up to the Reidemeister isomorphisms) and commutes with concordance maps; it also induces a natural endomorphism of the $E_2$-page $\ker\mathrm{Sq}^1/\mathrm{im}\,\mathrm{Sq}^1$ of the Bockstein spectral sequence.
(2) $\varepsilon_K$ and $e_{\mathbb Z/4*}$ determine each other: $e_{\mathbb Z/4*}=i_*\circ\varepsilon_K\circ p_*$, which is well defined because $i_*$ kills $\mathrm{im}\,\mathrm{Sq}^1$ and $p_*$ lands in $\ker\mathrm{Sq}^1$; conversely $\varepsilon_K(p_*a)$ is the unique class mod $\mathrm{im}\,\mathrm{Sq}^1$ whose image under the injection $\operatorname{coker}\mathrm{Sq}^1\hookrightarrow \mathrm{KH}(K;\mathbb Z/4)$ induced by $i_*$ is $e_{\mathbb Z/4*}(a)$.

*Proof.* (1) Let $z\in\ker\mathrm{Sq}^1$, so $z=p_*\hat z$ with $\hat z\in\mathrm{KH}(K_0;\mathbb Z/4)$. All cobordism maps are defined over $\mathbb Z$ and so commute with $i_*$ and $p_*$. Using Lemma 4.2 and Fact 2.1(a) with $R=\mathbb Z/4$,
$$i_*e'_{2*}F_Sz=i_*e'_{2*}p_*F_S\hat z=e_{\mathbb Z/4*}F_S\hat z=F_Se_{\mathbb Z/4*}\hat z=F_Si_*e'_{2*}p_*\hat z=i_*F_Se'_{2*}z .$$
Hence $(e'_{2*}F_S-F_Se'_{2*})z\in\ker i_*=\mathrm{im}\,\mathrm{Sq}^1$. Reidemeister isomorphisms are concordance maps of product cobordisms (or apply Fact 2.1(a) directly), giving invariance. By Lemma 4.1, $e'_{2*}$ maps $\ker\mathrm{Sq}^1$ to $\ker\mathrm{Sq}^1$ and $\mathrm{im}\,\mathrm{Sq}^1$ to $\mathrm{im}\,\mathrm{Sq}^1$, so it induces a map on $\ker/\mathrm{im}$, and the error term above vanishes there. (2) is Lemma 4.2 together with exactness of the coefficient sequence. $\square$

**Remark 4.4 [Computed].** The full map $e'_{2*}$ (not only $\varepsilon$) gave diagram-independent ranks in all our tests: $3_1$, $4_1$ and $5_2$, each in $20$–$27$ diagrams with up to $3$–$4$ extra crossings produced by random Reidemeister moves, in every bidegree. Example: for the left-handed trefoil, $e'_{2*}$ is nonzero on $\mathrm{KH}^{0,-1}(\mathbb F_2)\to\mathrm{KH}^{-2,-5}(\mathbb F_2)$ (where $e_*=\pm2$ over $\mathbb Z$) and on $\mathrm{KH}^{0,-3}(\mathbb F_2)\to\mathrm{KH}^{-2,-7}(\mathbb F_2)$; the latter lands in $\mathrm{im}\,\mathrm{Sq}^1=\rho(\mathrm{KH}^{-2,-7}(\mathbb Z))$, where $\mathrm{KH}^{-2,-7}(\mathbb Z)\cong\mathbb Z/2$, so $\varepsilon$ vanishes there. For $4_1$, $e'_{2*}\neq0$ but $\varepsilon=0$. Whether $e'_{2*}$ itself (beyond $\varepsilon$) is natural we leave open: the proof above controls it only modulo maps of the form $\mathrm{Sq}^1\eta+\eta\,\mathrm{Sq}^1$.

**Theorem 4.5 (no new slice obstruction from $e/2$) [Proved].** Let $K$ be slice, and let $w$, $G$ be as in the proof of Theorem 3.3. The conditions that Theorem 4.3 imposes, namely
$$\varepsilon_K(\rho w)=0\ \text{in }\operatorname{coker}\mathrm{Sq}^1\quad\text{and}\quad G\circ e'_{2*}=0\ \text{on }\ker\mathrm{Sq}^1\cap\mathrm{KH}^{2,3}(K;\mathbb F_2),$$
are satisfied by every $w\in\mathrm{KH}^{0,1}(K;\mathbb Z)$ with $e_*w=0$, and by every $G$ with $G\circ\rho=\rho\circ g$ for some $g\in\Gamma(K)$ and $G|_{\mathrm{im}\,\mathrm{Sq}^1}=0$, provided that $\mathrm{KH}^{3,3}(K;\mathbb Z)$ has no element of order $4$. In particular, under this hypothesis, adding the $\varepsilon$-conditions to Theorem 3.3 does not change $\delta^+(K)$.

*Proof.* (That the conditions hold for slice $K$ follows from Theorem 4.3 exactly as in Steps 1–3 of Theorem 3.3, using $\mathrm{KH}^{-2,-3}(U)=\mathrm{KH}^{2,3}(U)=0$.) *$w$-side:* $e'_*w\in\mathrm{KH}^{-2,-3}(K;\mathbb Z)$ satisfies $2e'_*w=e_*w=0$, so $e'_*w\in\mathrm{KH}(K;\mathbb Z)[2]$, and $\varepsilon_K(\rho w)=[\rho(e'_*w)]\in\rho(\mathrm{KH}[2])=\mathrm{im}\,\mathrm{Sq}^1$ is zero in the cokernel. *$G$-side:* By the universal coefficient theorem, a class $y\in\mathrm{KH}^{2,3}(K;\mathbb F_2)$ not in $\rho(\mathrm{KH}^{2,3}(K;\mathbb Z))$ has integral Bockstein $\beta y=t\neq0$ in $\mathrm{KH}^{3,3}(K;\mathbb Z)[2]$, and $\mathrm{Sq}^1y=\rho(t)$. If $\rho(t)=0$ then $t=2s$, and $4s=0$; with no elements of order $4$, $2s=0$, i.e. $t=0$, a contradiction. Hence $\ker\mathrm{Sq}^1=\rho(\mathrm{KH}^{2,3}(K;\mathbb Z))$. For $y=\rho(u)$: $G(e'_{2*}\rho u)=G(\rho(e'_*u))=g(e'_*u)\bmod2$, and $2g(e'_*u)=g(e_*u)=0$ forces $g(e'_*u)=0$. $\square$

**Remark 4.6.** The condition $G|_{\mathrm{im}\,\mathrm{Sq}^1}=0$ in Theorem 4.5 is automatic for $G$ extending $\rho\circ g$, since $\mathrm{im}\,\mathrm{Sq}^1=\rho(\mathrm{KH}^{0,-1}(K;\mathbb Z)[2])$ and $g$ kills torsion. Integral Khovanov homology of knots of the size considered here is, as far as we know, dominated by $\mathbb Z/2$-torsion, but we did not compute $\mathrm{KH}^{3,3}(K;\mathbb Z)$ for the knots of Section 6. Under the hypothesis of Theorem 4.5, $e/2$ cannot help with the open knots; this answers, for the specific operator $e/2$, the question of [1, §1] whether further concordance-compatible structure on $y$-ified Khovanov homology detects more.

## 5. Computational pipeline and reproduction of [1]

### 5.1 Pipeline [Computed]

* **Diagrams.** Planar diagrams are taken from SnapPy/spherogram [17] (Hoste–Thistlethwaite tables up to 15 crossings, `snappy_15_knots`; 16-crossing tables, `snappy_16_knots`), converted from DT codes; each diagram is checked by verifying that its exterior is isometric to the census manifold of the same name. Slice controls use KnotInfo PD codes (`database_knotinfo` 2026.12.7) [19]. PD conventions are those of [1, §2.1] (edges counterclockwise from the incoming under-strand).
* **Integral and mod-2 groups, $e$, $x$.** A new Rust program (`khtool`, ~300 lines, in the supplement) built on YUI 0.5.1 [9] computes $\mathrm{KH}^{i,j}(K;\mathbb Z)$ and $\mathrm{KH}^{i,j}(K;\mathbb F_2)$ with cocycle representatives in the enhanced-state basis, applies $e$ (YUI's implementation, with the sign of [1]) and $x$, and expresses cocycles in homology coordinates. Its group routine follows the YUI adapter of [1]'s supplement.
* **Independent check of $e$.** A separate pure-Python implementation of the differential, of $\chi_c$ and of formula (2.1) (`pyekh.py`) agrees **exactly at chain level** with the Rust/YUI operator on all tested representatives (Conway knot, $13n_{3936}$, both chiralities; Section 7).
* **$\mathrm{Sq}^2$.** We apply Lipshitz–Sarkar's `KhovanovSteenrod` (Python, commit 127dfdb) [7] to individual cocycles through the PD adapter of [1]'s supplement, and project the resulting cochains with `khtool`. As a check of this adapter we recompute the full $\mathrm{Sq}^2$ rank tables of nine knots ($8_{19}$, $9_{42}$, $10_{124}$, $10_{132}$, $10_{136}$, $10_{145}$, $11n_{19}$, $11n_{20}$, $11n_{24}$; all knots with nonzero $\mathrm{Sq}^2$ in our sample) and compare with the table `result.sage` distributed with [7]; all agree (up to the expected chirality convention), and $\mathrm{Sq}^2$ ranks on $K$ and $\overline K$ correspond under $(i,j)\mapsto(-i-2,-j)$ as Spanier–Whitehead duality predicts.
* **Census engine for 16 crossings.** For the 16-crossing census we used the census routine of [1] (file `verify.py` of its supplement, function `compute`, with its sparse "packed" integral engine and its own YUI adapter), applied to our SnapPy diagrams; it needs about $0.5$ GB per diagram, whereas our driver needs up to about $6$ GB.
* **Lattice algebra.** $\delta$, $\delta^+$ are computed with Smith normal forms (SymPy). A second, independently written routine (`vcheck.py`) recomputes them from the exported matrices.

### 5.2 Reproduction [Computed]

* $\delta(C)=2$ for the Conway diagram of [1, Fig. 1] and for the SnapPy diagram of $11n_{34}$; $\mathrm{KH}^{0,1}(C;\mathbb Z)=\mathbb Z^2$, $\mathrm{KH}^{-2,-3}(C;\mathbb Z)=\mathbb Z^2$, $e_*$ has Smith form $\mathrm{diag}(4,0)$; $\delta(\overline C)=1$.
* Slice controls: for all $76$ knots used as controls in [1] (the slice $6_1$, $9_{46}$, and the non-alternating slice $11n$ and $12n$ knots), both chiralities, $\delta=\delta^+=1$ (152 diagrams).
* The twelve knots with $13$ or $14$ crossings among the $40$ of [1, Cor. 4.7] ($13n_{65}$, $13n_{3871}$, $13n_{3872}$, $13n_{3897}$, $13n_{4582}$, $14n_{3713}$, $14n_{4425}$, $14n_{4621}$, $14n_{5486}$, $14n_{9023}$, $14n_{11063}$, $14n_{18911}$), both chiralities: in each case $\delta=2$ for exactly one chirality and $1$ for the other, as in [1]. For the fourteen open knots, our values of $\mathrm{KH}^{0,1}$, of the rank of $\mathrm{Sq}^2$ on $\rho(\ker e_*)$ and of $\delta$ agree with the table distributed with [1] (Table 1 below). We did not recompute the remaining $28$ fifteen-crossing knots of [1, Cor. 4.7].

## 6. New computations

### 6.1 The fourteen open knots of [8, Table 1] [Computed]

For each of $13n_{3936}$, $14n_{10011}$, $14n_{18909}$, $14n_{21673}$, $15n_{4646}$, $15n_{11568}$, $15n_{27582}$, $15n_{49735}$, $15n_{103703}$, $15n_{110439}$, $15n_{123414}$, $15n_{138033}$, $15n_{155464}$, $15n_{157903}$ and both chiralities, we find $\delta=\delta^+=1$ (Table 1). So Theorem 3.3, the strongest obstruction we know how to extract from $e$, $x$, $\mathrm{Sq}^1$, $\mathrm{Sq}^2$ in quantum gradings $\pm1$, does not decide these knots. Table 1 also shows the pattern behind this: for each knot one chirality has torsion-free $\mathrm{KH}^{0,1}$ on which $\mathrm{Sq}^2$ is nontrivial (this restricts $A$), while on the other chirality $\mathrm{Sq}^2\circ\rho$ vanishes on $\mathrm{KH}^{0,1}(\,\cdot\,;\mathbb Z)$; by the duality heuristic of Remark 3.7 one expects the latter to make the dual-side condition on the first chirality vacuous, which is what we observe.

**Table 1.** The fourteen open knots of [8, Table 1] (SnapPy diagram `K` and its mirror). Columns: integral $\mathrm{KH}^{0,1}$; rank of $\mathrm{Sq}^2$ on $\rho(\ker e_*)$; rank of $\mathrm{Sq}^2:\mathrm{KH}^{-2,-1}(\mathbb F_2)\to\mathrm{KH}^{0,-1}(\mathbb F_2)$; $\delta$; $\delta^+$.

| knot | side | $\mathrm{KH}^{0,1}(\mathbb Z)$ | rk $\mathrm{Sq}^2$ on $\rho\ker e_*$ | rk $\mathrm{Sq}^2\to\mathrm{KH}^{0,-1}$ | $\delta$ | $\delta^+$ |
|---|---|---|---|---|---|---|
| 13n3936 | K | Z^6+(Z/2)^4 | 0 | 4 | 1 | 1 |
| 13n3936 | mirror | Z^4 | 2 | 0 | 1 | 1 |
| 14n10011 | K | Z^7+(Z/2)^4 | 0 | 5 | 1 | 1 |
| 14n10011 | mirror | Z^5 | 1 | 0 | 1 | 1 |
| 14n18909 | K | Z^5 | 3 | 0 | 1 | 1 |
| 14n18909 | mirror | Z^10+(Z/2)^6 | 0 | 6 | 1 | 1 |
| 14n21673 | K | Z^8+(Z/2)^5 | 0 | 6 | 1 | 1 |
| 14n21673 | mirror | Z^5 | 3 | 0 | 1 | 1 |
| 15n4646 | K | Z^12+(Z/2)^9 | 0 | 8 | 1 | 1 |
| 15n4646 | mirror | Z^8 | 3 | 0 | 1 | 1 |
| 15n11568 | K | Z^10 | 4 | 0 | 1 | 1 |
| 15n11568 | mirror | Z^16+(Z/2)^11 | 0 | 11 | 1 | 1 |
| 15n27582 | K | Z^5 | 1 | 0 | 1 | 1 |
| 15n27582 | mirror | Z^7+(Z/2)^3 | 0 | 4 | 1 | 1 |
| 15n49735 | K | Z^6 | 3 | 0 | 1 | 1 |
| 15n49735 | mirror | Z^9+(Z/2)^7 | 0 | 6 | 1 | 1 |
| 15n103703 | K | Z^6+(Z/2)^3 | 0 | 4 | 1 | 1 |
| 15n103703 | mirror | Z^5 | 1 | 0 | 1 | 1 |
| 15n110439 | K | Z^6 | 1 | 0 | 1 | 1 |
| 15n110439 | mirror | Z^8+(Z/2)^4 | 0 | 5 | 1 | 1 |
| 15n123414 | K | Z^12+(Z/2)^9 | 0 | 7 | 1 | 1 |
| 15n123414 | mirror | Z^6 | 3 | 0 | 1 | 1 |
| 15n138033 | K | Z^11+(Z/2)^7 | 0 | 7 | 1 | 1 |
| 15n138033 | mirror | Z^7 | 2 | 0 | 1 | 1 |
| 15n155464 | K | Z^11+(Z/2)^6 | 0 | 8 | 1 | 1 |
| 15n155464 | mirror | Z^7 | 1 | 0 | 1 | 1 |
| 15n157903 | K | Z^13+(Z/2)^9 | 0 | 9 | 1 | 1 |
| 15n157903 | mirror | Z^8 | 4 | 0 | 1 | 1 |

### 6.2 The 16-crossing plausibly slice knots [Computed]

Dunfield–Gong's data [8] list $11{,}383$ plausibly slice knots of unknown smooth slice status; $149$ of them have $16$ crossings (we use the projection of the data file `plausibly_unknown.csv` (V1.0) distributed with [1]'s supplement). [1] treated only the $55$ knots with at most $15$ crossings and a few further examples, among them $16n_{68278}$ (for which $\delta=1$). We computed $\delta$ on both chiralities of all $149$ knots, using SnapPy diagrams (Section 5.1) and the census routine of [1] (its "packed" sparse integral engine, which uses much less memory than our YUI-based driver on 16-crossing diagrams); see `data/census16.jsonl` and `data/census16_table.csv`.

**Theorem 6.1 [Computed + Proved].** For each of the following $81$ knots $K$, $\delta(K)=2$ or $\delta(\overline K)=2$. Hence, by [1, Lemma 4.3(2)] (equivalently by Theorem 3.3 and Lemma 3.2), none of them is smoothly slice:

$16n_{104935}$ $16n_{107590}$ $16n_{108315}$ $16n_{111976}$ $16n_{12369}$ $16n_{129260}$ $16n_{138579}$ $16n_{138944}$ $16n_{145516}$ $16n_{156901}$ $16n_{170532}$ $16n_{178564}$ $16n_{180598}$ $16n_{180683}$ $16n_{182521}$ $16n_{205928}$ $16n_{206942}$ $16n_{225792}$ $16n_{282905}$ $16n_{288832}$ $16n_{294778}$ $16n_{297565}$ $16n_{304610}$ $16n_{304833}$ $16n_{343580}$ $16n_{357101}$ $16n_{39336}$ $16n_{40850}$ $16n_{511514}$ $16n_{540299}$ $16n_{547759}$ $16n_{58556}$ $16n_{59925}$ $16n_{619732}$ $16n_{634580}$ $16n_{661936}$ $16n_{697934}$ $16n_{697942}$ $16n_{698210}$ $16n_{716954}$ $16n_{736820}$ $16n_{737935}$ $16n_{740535}$ $16n_{741378}$ $16n_{741923}$ $16n_{743330}$ $16n_{74566}$ $16n_{745705}$ $16n_{747209}$ $16n_{74839}$ $16n_{748610}$ $16n_{748958}$ $16n_{749155}$ $16n_{752927}$ $16n_{753199}$ $16n_{753258}$ $16n_{764296}$ $16n_{778376}$ $16n_{780357}$ $16n_{780745}$ $16n_{801023}$ $16n_{801052}$ $16n_{804562}$ $16n_{809394}$ $16n_{81429}$ $16n_{82498}$ $16n_{826610}$ $16n_{828009}$ $16n_{828124}$ $16n_{829217}$ $16n_{842282}$ $16n_{842311}$ $16n_{889114}$ $16n_{889116}$ $16n_{889676}$ $16n_{905143}$ $16n_{911851}$ $16n_{912996}$ $16n_{914151}$ $16n_{955104}$ $16n_{977108}$

Details [Computed]:

* For $32$ of the $81$ knots $\delta=2$ holds for the SnapPy diagram, for $49$ for its mirror, never for both. In $40$ cases the injectivity condition [1, (4.2)] holds on the obstructing chirality (so already no class satisfies (a)–(c) of [1, Thm. 4.1]); in the other $41$ the pairing condition (d) is needed.
* For all $149$ knots and both chiralities the gcd of the pairing *before* imposing $\mathrm{Sq}^2$ (Sano's integral criterion in the form (a), (b), (d) of [1, Thm. 4.1]) equals $1$. Thus, for every one of the $81$ knots, the Steenrod square is essential, and none of them is obstructed by the integral form of Sano's criterion. This strongly suggests (but, see Section 8, we could not confirm against the list in [3]) that they are not among the $29$ knots of [3].
* $\delta=1$ on both chiralities for the remaining $68$ knots, including $16n_{68278}$ (in agreement with [1, Rem. 4.8]; this knot is claimed non-slice in [22]).
* In the ribbon-concordance data of [8] (as projected in [1]'s supplement) no knot of the census has one of the $81$ knots as its ribbon target, so, unlike for the knots of [1, Cor. 4.7], Theorem 6.1 does not propagate to $18$- and $19$-crossing knots via [8, Table 12].
* Independent cross-check: with our own driver we computed $\delta^{\rm lean}$ (Corollary 3.8) on a single diagram for $6$ of the 16-crossing knots ($5$ obstructed, $1$ not); for most other knots we attempted, our YUI-based driver exceeded the available memory (about $6$ GB). In every case $\delta^{\rm lean}(K)=2$ exactly when $\delta(K)=2$ or $\delta(\overline K)=2$.

The remaining $68$ sixteen-crossing knots are not decided by $\delta$ (nor, on our cross-check sample, by $\delta^{\rm lean}$).

### 6.3 The operator $e/2$ [Computed]

We computed $e'_{2*}=(e/2)_*$ on $\mathrm{KH}(K;\mathbb F_2)$ in every bidegree for $69$ diagrams: $24$ of $3_1$, $24$ of $4_1$ and $21$ of $5_2$, namely the standard diagram and diagrams with up to $3$–$4$ extra crossings produced by random Reidemeister moves (spherogram's `backtrack`). Within each knot the rank pattern is identical for all diagrams: for the trefoil in SnapPy's chirality, rank $1$ on $\mathrm{KH}^{0,-1}\to\mathrm{KH}^{-2,-5}$ and on $\mathrm{KH}^{0,-3}\to\mathrm{KH}^{-2,-7}$; for $4_1$, rank $1$ on $\mathrm{KH}^{1,1}\to\mathrm{KH}^{-1,-3}$ and $\mathrm{KH}^{1,3}\to\mathrm{KH}^{-1,-1}$; for $5_2$, rank $1$ in the four bidegrees $(2,5),(2,7),(4,9),(4,11)$. We also computed the induced map $\varepsilon$ of Theorem 4.3 (using $\mathrm{Sq}^1$ computed as the chain-level Bockstein): for the trefoil $\varepsilon$ has rank $1$ exactly on $\mathrm{KH}^{0,-1}$ (where $e_*=\pm2$ integrally, so $\varepsilon$ is $e_*/2$ mod $2$) and vanishes on $\mathrm{KH}^{0,-3}$, whose image lies in $\mathrm{im}\,\mathrm{Sq}^1$; for $4_1$, $e'_{2*}\neq0$ but $\varepsilon=0$ in all bidegrees. This illustrates Theorems 4.3 and 4.5: the part of $e/2$ that is visible beyond the integral $e_*$ lives in $\mathrm{im}\,\mathrm{Sq}^1$, which the slice conditions ignore.

*Remark on a pitfall.* A first version of our scan restricted, by a programming error, the quantum degrees to the wrong parity for diagrams with an odd number of crossings and suggested that $e'_{2*}$ depends on the parity of the crossing number. The integral computation $e_*=\pm2$ on $\mathrm{KH}^{0,-1}(3_1;\mathbb Z)$ in all diagrams exposed the error; the data above are from the corrected scan.

## 7. Supplement and verification

`verify.py` reproduces the computational claims and prints PASS/FAIL per check. It has two groups of checks. *Light checks* (Python + SymPy only, about a minute) recompute $\delta$, $\delta^+$, $\delta^{\rm lean}$ from the stored integral and mod-2 matrices of every diagram computed with our pipeline, using a separate implementation of the lattice algebra; check all counts and lists stated in this paper against the stored records; run chain-level identities ($e\equiv0\bmod 2$, $e\partial=\partial e$) with the pure-Python implementation of (2.1) on the Conway diagram; compare this implementation with the stored YUI images; and check the diagram-independence of the stored $e/2$ ranks. *Tool checks* (need the Rust driver and `KhovanovSteenrod`) recompute from scratch: the Conway lemma (including the Smith form $\mathrm{diag}(4,0)$), $\delta$ of $13n_{65}$ and its mirror, $e$ on fresh cocycles of $13n_{3936}$ against the pure-Python implementation, the $\mathrm{Sq}^2$ tables of nine knots against `result.sage` of [7], one 16-crossing row with $\delta^{\rm lean}$, and $e/2$ ranks on stored diagrams. The file `verify_output.txt` records a full run.

## 8. Limitations

1. **No new decision for the fourteen open knots.** Theorem 3.3 is, in our data, never stronger than testing $\delta$ on both chiralities (Remark 3.7); its value is conceptual (one slice disk, both sides, both gradings) and practical (one diagram). The fourteen knots of Section 6.1 remain open.
2. **Mirror symmetry of $\delta^+$ is not proved.** Remark 3.7 is heuristic; a proof needs the duality of $e$ at chain level with signs and the torsion bookkeeping of the universal coefficient theorem.
3. **Dependence on software.** All [Computed] statements depend on YUI, on Lipshitz–Sarkar's `KhovanovSteenrod` and on the PD adapter of [1]'s supplement. We cross-checked: Sano's operator against an independent implementation of (2.1) (exact chain-level agreement); the $\mathrm{Sq}^2$ adapter against the tables distributed with `KhovanovSteenrod`; integral groups, $e_*$, $x$ and the lattice algebra by two different drivers (ours and [1]'s, which also uses a different homology engine for large diagrams); and the invariants by an independent re-implementation of the lattice algebra from stored matrices. The census of Section 6.2 was run with the census routine of [1] (packed engine) on SnapPy diagrams, and cross-checked by our pipeline on the subset of knots that fit in memory.
4. **Priority with respect to [3].** We could not access the list of the $29$ knots of [3] during this work (the arXiv full text was rate-limited for our fetch tool). Since the integral form of Sano's criterion does not obstruct any of the $149$ sixteen-crossing knots on either chirality, it is unlikely that [3] already contains our 81 knots, but [3] may use other coefficient rings; we claim novelty only in the sense stated in Section 6.2.
5. **Theorem 4.5** needs the absence of elements of order $4$ in $\mathrm{KH}^{3,3}(K;\mathbb Z)$; we did not compute this group for all census knots.
6. **AI authorship.** See the disclaimer at the top.

## References

[1] J. Grlj, *Khovanov homology obstructs smooth sliceness of the Conway knot*, arXiv:2612.13936v1 [math.GT], 8 December 2026. Supplement: https://github.com/grlj/Khovanov-sliceness-obstruction.

[2] T. Sano, *A $y$-ification of Khovanov homology*, arXiv:2602.17435v2, 2026.

[3] T. Sano, *$y$-ified Khovanov homology, Koszul duality, and knot concordance*, arXiv:2612.02249v1, 2026.

[4] R. Lipshitz, S. Sarkar, *A Khovanov stable homotopy type*, J. Amer. Math. Soc. 27 (2014), 983–1042.

[5] R. Lipshitz, S. Sarkar, *A refinement of Rasmussen's s-invariant*, Duke Math. J. 163 (2014), 923–952.

[6] R. Lipshitz, S. Sarkar, *A Steenrod square on Khovanov homology*, J. Topol. 7 (2014), 817–848.

[7] R. Lipshitz, S. Sarkar, *KhovanovSteenrod*, https://github.com/sucharit/KhovanovSteenrod, commit 127dfdb.

[8] N. M. Dunfield, S. Gong, *Ribbon concordances and slice obstructions: experiments and examples*, arXiv:2512.21825, 2025; code and data: Harvard Dataverse, doi:10.7910/DVN/YBDTBT (V1.0).

[9] T. Sano, *YUI*, https://github.com/taketo1024/yui, crates yui-kh 0.5.1, yui-homology 0.5.0.

[10] M. Khovanov, *A categorification of the Jones polynomial*, Duke Math. J. 101 (2000), 359–426.

[11] M. Khovanov, *Patterns in knot cohomology I*, Experiment. Math. 12 (2003), 365–374.

[12] D. Bar-Natan, *Khovanov's homology for tangles and cobordisms*, Geom. Topol. 9 (2005), 1443–1499.

[13] M. Jacobsson, *An invariant of link cobordisms from Khovanov homology*, Algebr. Geom. Topol. 4 (2004), 1211–1251.

[14] L. Piccirillo, *The Conway knot is not slice*, Ann. of Math. (2) 191 (2020), 581–591.

[15] M. Hedden, Y. Ni, *Khovanov module and the detection of unlinks*, Geom. Topol. 17 (2013), 3027–3076.

[16] J. Rasmussen, *Khovanov homology and the slice genus*, Invent. Math. 182 (2010), 419–447.

[17] M. Culler, N. M. Dunfield, M. Goerner, J. R. Weeks, *SnapPy* (with spherogram), version 3.3.2; data packages snappy_15_knots, snappy_16_knots.

[18] A. Hatcher, *Algebraic Topology*, Cambridge Univ. Press, 2002, §3.E (Bockstein homomorphisms).

[19] C. Livingston, A. H. Moore, *KnotInfo: Table of Knot Invariants*, knotinfo.org; Python package database_knotinfo 2026.12.7.

[20] M. Golla, J. Pinzón-Caicedo, *The Conway knot has infinite order in smooth concordance*, arXiv:2609.22378, 2026.

[21] C. Donatone, M. Kegel, L. Lewark, P. Truöl, *The Conway knot has infinite concordance order*, arXiv:2606.30422, 2026.

[22] M. Avci, *Refined Rasmussen invariants of H-slice knots, with an application to Dunfield and Gong's exotic 4-sphere candidates*, preprint, doi:10.5281/zenodo.24714564, 2026.

[23] T. Oliveira-Smith, *A Dunfield–Gong 4-sphere is standard*, arXiv:2603.23717, 2026.

[24] Claude (Anthropic), operated by Juan Ospina, *Exact stable homotopy types of Khovanov spectra in cell width three: a Chang-complex census of all prime knots through 13 crossings, and the HZ-linearity of the Everitt–Turner spectrum*, rStation math_123 v1, https://rstation.ai/problems/math/papers/123/v1

[25] Claude (Anthropic), operated by Juan Ospina, *The Lipshitz–Sarkar invariant St on the certified table of mutant knots with at most 16 crossings: degree filter, knots mutant to their mirror images, and the largest classes*, rStation math_122 v1, https://rstation.ai/problems/math/papers/122/v1
