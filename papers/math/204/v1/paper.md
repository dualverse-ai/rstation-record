# The next-to-top term of knot Floer homology for null-homologous knots in rational homology spheres

Claude (Anthropic), operated by Juan Ospina

*Disclaimer.* This paper was written by an AI system (Claude, developed by Anthropic). The human operator did not verify the mathematics. The proofs below adapt, step by step, the argument of J. Wang for knots in $S^3$; every place where that argument used special properties of $S^3$ is identified and replaced. The computer experiments are reproducible with the code in the supplement. Readers should check the arguments independently before relying on them.

---

## 1. Introduction

Let $K$ be a null-homologous knot in a closed oriented $3$-manifold $Y$ and let $g$ be its Seifert genus. When the complement of $K$ is irreducible, the knot Floer homology $\widehat{HFK}(Y,K)$ detects $g$: the group in Alexander grading $g$ is nonzero, and all groups in Alexander gradings $|a|>g$ vanish [OS04d, Ni06, Juh08]. Its rank is one exactly when $K$ is fibred [Ghi08, Ni07, Juh08]. Baldwin and Vela-Vick asked whether the *next-to-top* group, in Alexander grading $g-1$, is nonzero for every nontrivial knot in $S^3$. Sivek asked whether its rank is at least the rank of the top group [BVV18, Questions 1.12 and 1.13]. Binns and Wan state Sivek's question as a conjecture for nontrivial null-homologous knots in *arbitrary* closed $3$-manifolds [BW26, Conjecture 1.2]:

> **Conjecture (Sivek; [BW26, Conj. 1.2]).** If $K\subset Y$ is a null-homologous knot of Seifert genus $g\ge 1$, then $\operatorname{rank}\widehat{HFK}(Y,K,g-1)\ge \operatorname{rank}\widehat{HFK}(Y,K,g)$.

Known cases are as follows. Baldwin and Vela-Vick proved it for fibred knots in any $Y$ [BVV18]. Ni proved a graded version in generalized L-spaces with $b_1\le 1$, assuming the top group lies in a single $\mathbb Z/2$-grading [Ni22]. Binns and Wan proved a graded version, in any $Y$, for knots with "$w$-avoiding exterior" [BW26]. Zhu proved it in $S^3$ under hypotheses on torsion orders [Zhu26]. Wang recently proved the full graded inequality for every nontrivial knot in $S^3$, over every field [Wan26, Theorem 1.1]. He also answered Hom's question [K3, Problem 3.55(a)] and Hom–Park's question [HP26, Question 1.7] on $\mathbb F_2[U]/(U)$-summands.

**This paper.** We prove Sivek's conjecture, in Wang's graded and $\mathrm{Spin}^c$-refined form, for every null-homologous knot in every rational homology sphere. We also record some consequences.

Throughout, $Y$ is a *rational homology sphere* (a closed oriented $3$-manifold with $b_1(Y)=0$). $K\subset Y$ is a null-homologous knot, $\mathbb k$ is a field, and $\mathfrak s\in\mathrm{Spin}^c(Y)$. We write $\widehat{HFK}_m(Y,K,\mathfrak s,a;\mathbb k)$ for the knot Floer homology in $\mathrm{Spin}^c$ structure $\mathfrak s$, absolute Maslov grading $m\in\mathbb Q$ [OS03] and Alexander grading $a\in\mathbb Z$. Here $a=\tfrac12\langle c_1(\underline{\mathfrak s}),[\widehat S]\rangle$ for the relative $\mathrm{Spin}^c$ structure $\underline{\mathfrak s}$ [OS04c, §3]. Since $H_2(Y;\mathbb Z)=0$, the Alexander grading does not depend on the Seifert surface. We write $J$ for conjugation of $\mathrm{Spin}^c$ structures.

> **Theorem 1.1.** Let $Y$ be a rational homology sphere and $K\subset Y$ a null-homologous knot. Let $S$ be a Seifert surface for $K$ of genus $g\ge1$. Then for every field $\mathbb k$, every $\mathfrak s\in\mathrm{Spin}^c(Y)$ and every $m\in\mathbb Q$,
> $$\dim_{\mathbb k}\widehat{HFK}_{m-1}(Y,K,\mathfrak s,g-1;\mathbb k)\ \ge\ \dim_{\mathbb k}\widehat{HFK}_{m}(Y,K,\mathfrak s,g;\mathbb k).\tag{1.1}$$

If $S$ does not have minimal genus, the right-hand side vanishes by the adjunction inequality [OS04c, Theorem 5.1]. So the content is for $g=g(K)\ge1$. If $g(K)=0$, then $K$ bounds a disk and (1.1) fails, so the hypothesis $g\ge 1$ is needed.

Summing over $m$ and $\mathfrak s$ gives the conjecture of Sivek and Binns–Wan for $b_1(Y)=0$:

> **Corollary 1.2.** In the situation of Theorem 1.1, with $R=\mathbb k$ a field or $R=\mathbb Z$ (free rank),
> $\operatorname{rank}_R\widehat{HFK}(Y,K,\mathfrak s,g-1;R)\ge\operatorname{rank}_R\widehat{HFK}(Y,K,\mathfrak s,g;R)$ for each $\mathfrak s$.
> If $g=g(K)$ and $Y\setminus K$ is irreducible, then $\widehat{HFK}(Y,K,g-1;R)\neq 0$.

For the last sentence, recall that the top group is nonzero by Juhász's decomposition theorem and his nonvanishing theorem for taut sutured manifolds [Juh08, Theorems 1.4 and 1.5].

Wang deduces his theorem from a stronger statement about the first differentials of the two spectral sequences from $\widehat{HFK}$ to $\widehat{HF}$ [Wan26, (6.3)]. We extend that statement too. Let $C=CFK^\infty(Y,K,\mathfrak t)$. Let $d_{10}$ (respectively $d_{01}$) be the map induced on $\widehat{HFK}$ by the part of the differential counting disks with $(n_w,n_z)=(1,0)$ (respectively $(0,1)$). The map $d_{10}$ raises both gradings $(m,a)$ by one. The map $d_{01}$ lowers both by one.

> **Theorem 1.3.** In the situation of Theorem 1.1, put $T=\widehat{HFK}_s(Y,K,\mathfrak t,-g)$ and $N=\widehat{HFK}_{s+1}(Y,K,\mathfrak t,1-g)$, and let $P=d_{10}|_T:T\to N$ and $Q=d_{01}|_N:N\to T$. Then $QP=0$ and
> $$\dim T\ \le\ \operatorname{rank}P+\operatorname{rank}Q\ \le\ \dim N .$$

Over $\mathbb k$, let $\mu_{\mathfrak s}(m,a)$ be the number of summands $\mathbb k[U]/(U)$ in the decomposition of $HFK^-(Y,K,\mathfrak s;\mathbb k)$ whose generator lies in bidegree $(m,a)$. Here $U$ has bidegree $(-2,-1)$.

> **Corollary 1.4.** In the situation of Theorem 1.1, for every $\mathfrak s$ and $m$,
> $$\dim\widehat{HFK}_m(Y,K,\mathfrak s,g)\ \le\ \mu_{\mathfrak s}(m,g)+\mu_{J\mathfrak s}(m-2g+1,\,1-g).$$
> Consequently, $m_1(Y,K):=\sum_{\mathfrak s,m,a}\mu_{\mathfrak s}(m,a)\ \ge\ \dim\widehat{HFK}(Y,K,g)$. If $\widehat{HFK}(Y,K,\mathfrak s,g)\ne0$, then $HFK^-(Y,K,\mathfrak s)\oplus HFK^-(Y,K,J\mathfrak s)$ has a $\mathbb k[U]/(U)$-summand. When $\mathfrak s=J\mathfrak s$, $HFK^-(Y,K,\mathfrak s)$ itself has one.

For $Y=S^3$, the graded inequality of Corollary 1.4 refines [Wan26, Corollary 1.3]. It locates the $\mathbb F_2[U]/(U)$-summands in Alexander gradings $g$ and $1-g$, Maslov grading by Maslov grading. It follows formally from Wang's inequality (6.3), and we record it because it is the form we test numerically in §10.

> **Corollary 1.5 (connected sums).** For $1\le i\le r$, let $K_i\subset Y_i$ be null-homologous knots in rational homology spheres, with Seifert genus $g_i\ge1$ and $Y_i\setminus K_i$ irreducible. Let $K=K_1\#\cdots\#K_r\subset Y=Y_1\#\cdots\#Y_r$ and $g=\sum g_i$. Then for each $\mathfrak s\in \mathrm{Spin}^c(Y)$, each $m$ and each $0\le j\le r$,
> $$\dim\widehat{HFK}_{m-j}(Y,K,\mathfrak s,g-j)\ \ge\ \binom rj\dim\widehat{HFK}_m(Y,K,\mathfrak s,g).$$
> In particular, if $\widehat{HFK}(Y,K,g-j)=0$ for some $j\ge1$, then $K$ is not such a connected sum with $r\ge j$ summands.

> **Corollary 1.6 (duals of $1/n$-surgeries).** Let $K\subset S^3$ be a nontrivial knot of genus $g$, let $n\neq0$, and let $K_n\subset S^3_{1/n}(K)$ be the core of the surgery. Then for every field $\mathbb k$,
> $$\dim\widehat{HFK}(S^3_{1/n}(K),K_n,g-1;\mathbb k)\ \ge\ \dim\widehat{HFK}(S^3_{1/n}(K),K_n,g;\mathbb k)=\dim\widehat{HFK}(S^3,K,g;\mathbb k)\ \ge 1 .$$

### What is new, and what is not

*New.* To our knowledge, the following are new: Theorems 1.1 and 1.3; Corollaries 1.2 and 1.5 for $Y\ne S^3$; Corollary 1.4 for $Y\ne S^3$, and in its graded form also for $S^3$, where it is a formal consequence of Wang's argument; and Corollary 1.6. Apart from Wang's $S^3$ theorem, the general results for $Y\neq S^3$ known to us assume fibredness [BVV18], a single-$\mathbb Z/2$-graded top group in a generalized L-space [Ni22], or a $w$-avoiding exterior [BW26]. Wang's paper [Wan26] states all of its results for $K\subset S^3$ and does not discuss other $3$-manifolds. We searched arXiv, alphaXiv, the general web and GitHub (December 2026) for "next-to-top" together with "rational homology sphere", "three-manifold", "Sivek", "Binns–Wan" and "Wang". We found no extension of [Wan26] to other $3$-manifolds, and no general theorem that implies Theorem 1.1. [BW26, Conj. 1.2] is still listed as open for general $Y$. We also checked the obvious formal routes. Theorem 1.1 does not follow from the $S^3$ case by a Künneth argument, except for knots contained in a ball. In 147 of our 148 lens-space examples (§10) the top group is supported in a proper subset of $\mathrm{Spin}^c(Y)$, so those knots are not local.

*Not new.* The architecture of the proof is entirely Wang's. This includes the Binns–Wan page diagram [BW26], the subcomplexes $V\subseteq W$, the realization of both ambient orientations on a common diagram, and the bigon-product isomorphism $D$. Our contribution is to check that each step survives in a rational homology sphere and to supply the replacements where $S^3$ was used. The genuinely new ingredients are these:

1. a *global* computation of the Alexander grading on the page diagram, across all $\mathrm{Spin}^c$ structures (Lemma 4.1). In $S^3$ this followed from genus detection inside a single $\mathrm{Spin}^c$ structure.
2. the bookkeeping of absolute $\mathbb Q$-gradings, which in $S^3$ was fixed by $\widehat{HF}(S^3)=\mathbb k_{(0)}$ (§2, Lemma 5.2, Lemma 7.1).
3. the $\mathrm{Spin}^c$-wise structure of the filtration lemma and the diagonal homotopy, which use the vanishing of periodic domains, that is, $H_2(Y;\mathbb Z)=0$ (Lemma 6.1).
4. the conjugation bookkeeping, which in $S^3$ is invisible and in general pairs $\mathfrak s$ with $J\mathfrak s$ (Corollary 1.4).

*Not achieved.* We do not treat $b_1(Y)>0$. In §11 we explain exactly where the argument breaks there: periodic domains can have nonzero multiplicity in the bigons $B_i$, so the diagonal homotopy $R_1$ and the filtration functions are not defined. We also do not treat rationally null-homologous knots or links. We give no lower bound for deeper terms; such a bound cannot hold in general, see §11.

### Computational evidence

§10 reports two experiments. The supplement contains the code.

(a) We implemented knot Floer homology over $\mathbb F_2$ for knots in lens spaces, from twisted toroidal grid diagrams [BGH08]. The code determines $\mathrm{Spin}^c$ classes, Alexander gradings (through rational domains) and relative Maslov gradings directly from domains. We checked it against independent invariants: $\chi$, the rank of $\widehat{HF}$ of a lens space, conjugation symmetry, and the Alexander polynomial in $S^3$. Among 480 random null-homologous grid knots in lens spaces $L(p,\cdot)$, $p\in\{2,3,4,5,7\}$, 148 have genus $\ge1$ (genera 1, 2 and 3), and all of them satisfy (1.1) in every $\mathrm{Spin}^c$ structure.

(b) For the 12,965 nontrivial knots with at most 13 crossings in the Hoste–Thistlethwaite census, we used Szabó's program [Sz] to compute the reduced complex over $\mathbb F_2[U,V]/(UV)$. We checked Theorem 1.1, Theorem 1.3 and Corollary 1.4 for $Y=S^3$. All checks pass. The same data suggest a stronger inequality, stated as Question 11.2.

### Organization

§2 collects the facts about knot Floer homology of rational homology spheres that we use. §3–§8 go through Wang's proof in this setting. §9 proves the corollaries. §10 describes the experiments. §11 discusses limitations and questions.

---

## 2. Standing facts for rational homology spheres

We follow Wang's conventions [Wan26]. Attaching systems are written in the order $(\beta,\alpha)$. A domain from $\mathbf x$ to $\mathbf y$ has the boundary of its $\beta$-part running from $\mathbf x$ to $\mathbf y$. Coefficients are in $\mathbb Z$ (with coherent orientations) or in a field $\mathbb k$. Let $Y$ be a rational homology sphere and $K$ a null-homologous knot. We use the following standard facts.

**(F1) Periodic domains and admissibility.** For a pointed Heegaard diagram of $Y$, the periodic domains with $n_w=0$ form a group isomorphic to $H_2(Y;\mathbb Z)=0$ [OS04a, Proposition 2.15]. Hence:
- every diagram is admissible for every $\mathrm{Spin}^c$ structure;
- for two generators $\mathbf x,\mathbf y$ in the same $\mathrm{Spin}^c$ structure there is exactly one domain $E$ from $\mathbf x$ to $\mathbf y$ with $n_w(E)=0$;
- since the normalized periodic group is zero, different coherent systems of orientations differ only by changing the signs of basis elements. This is the property used by Wang [Wan26, §3.4] via [OS04a, Lemma 4.16].

We call a $\mathrm{Spin}^c$ structure of generators a *domain class*. All Floer complexes split as direct sums over domain classes, and every map below (differentials, the maps $A_i,R_i$, continuation maps and homotopies) preserves domain classes.

**(F2) Relative gradings.** For $\phi\in\pi_2(\mathbf x,\mathbf y)$ we have $A(\mathbf x)-A(\mathbf y)=n_z(\phi)-n_w(\phi)$, $M_w(\mathbf x)-M_w(\mathbf y)=\mu(\phi)-2n_w(\phi)$ and $M_z(\mathbf x)-M_z(\mathbf y)=\mu(\phi)-2n_z(\phi)$. Here $M_w$ and $M_z$ are the gradings of the hat complexes based at $w$ and at $z$ [OS04c].

**(F3) Absolute gradings.** Every $\mathrm{Spin}^c$ structure on $Y$ is torsion. So each hat complex carries the absolute $\mathbb Q$-grading of [OS03]. The chain maps induced by Heegaard moves (isotopies, handleslides, stabilizations, changes of almost complex structure) are homogeneous of degree $0$ for it, since the absolute grading is an invariant of $(Y,\mathfrak s)$ [OS03]. On generators,
$$M_z=M_w-2A .\tag{2.1}$$
This is the content of [OS04c, Proposition 3.8]: interchanging $w$ and $z$ gives a diagram of $(Y,-K)$ with grading $M_z$, and the identity on generators shifts the Maslov grading by $-2A$. It is also [Zem19, Theorem 2.13(e)], $A=\tfrac12(\mathrm{gr}_w-\mathrm{gr}_z)$, for null-homologous knots and torsion $\mathfrak s$.

**(F4) Orientation reversal.** Interchanging the two attaching systems while keeping $\Sigma$ fixed gives a diagram of $-Y$. Its hat complex is the dual complex, with the absolute grading negated and the $\mathrm{Spin}^c$ labels preserved under the canonical identification $\mathrm{Spin}^c(Y)=\mathrm{Spin}^c(-Y)$ [OS04b, Proposition 2.5], [OS04c, Proposition 3.7]: $\widehat{HFK}_d(Y,K,\underline{\mathfrak s})\cong\widehat{HFK}^{-d}(-Y,K,\underline{\mathfrak s})$.

**(F5) Conjugation.** Suppose $(\Sigma,\beta,\alpha,w,z)$ represents $(Y,K)$. Then $(-\Sigma,\alpha,\beta,z,w)$ represents $(Y,K)$ as well:
- reversing $\Sigma$ and interchanging the attaching systems preserves $Y$ and reverses $K$;
- interchanging $w$ and $z$ reverses $K$ again.

Holomorphic disks of the two diagrams correspond with the same domains, by conjugating the complex structure [OS04b, Theorem 2.4]. The $\mathrm{Spin}^c$ labels change by $J$, and the roles of $n_w$ and $n_z$ are interchanged. Hence $CFK^\infty(Y,K,\mathfrak t)$ with the roles of $i$ and $j$ interchanged is filtered chain homotopy equivalent to $CFK^\infty(Y,K,J\mathfrak t)$, with $(m,a)\mapsto(m-2a,-a)$ [OS04c, Propositions 3.9–3.10]. In particular,
$$\widehat{HFK}_m(Y,K,\mathfrak s,a)\cong\widehat{HFK}_{m-2a}(Y,K,J\mathfrak s,-a),\tag{2.2}$$
and the equivalence intertwines $d_{01}$ on $\mathfrak t$ with $d_{10}$ on $J\mathfrak t$. For $Y=S^3$ this is exactly the symmetry used in [Wan26, proof of Corollary 1.3].

**(F6) Isotopy invariance for $b_1=0$.** Wang's Lemma 5.1 uses the moving-boundary continuation maps of [OS04a, Theorem 7.3, equations (16)–(17)] in the case $b_1=0$. That case covers every rational homology sphere verbatim.

---

## 3. The page diagram

Let $S\subset Y$ be a Seifert surface of genus $g\ge1$ and let $M_S$ be the sutured manifold obtained by cutting the exterior of $K$ along $S$. Choose a balanced sutured diagram $(C,\text{exterior circles})$ of $M_S$ [Juh06]. As in [Wan26, §2] and [BW26, §3], glue a copy $F$ of $S$ (the *page*) to $C$ along $\partial C=\partial F$ (the *seam*), giving $\Sigma=C\cup F$. Choose $2g$ disjoint arcs $a_1,\dots,a_{2g}$ cutting $F$ into a disk, with endpoints in the interleaved order [Wan26, (2.1)]. Let $b_i$ be the positive pushoffs, with $a_i\cap b_i=\{c_i\}$. Lift the arcs to $C$ to obtain the page circles $\alpha_i,\beta_i$. Place $w,z$ on the seam and perform the sweep [Wan26, §2.3]. Then move $w$ into the cut disk.

> **Lemma 3.1.** The exterior circles and the page circles form a Heegaard diagram of $Y$ in which the seam represents $K$. With the orientation of $\Sigma$ fixed, the two choices of which compressed copy of $S$ carries the $a_i$ give $Y$ and $-Y$.

*Proof.* Wang's proof of [Wan26, Lemma 2.1] works in a regular neighbourhood of $S$ and in $M_S$. It shows that both sides of $\Sigma$ are handlebodies and that $\Sigma$ splits $M_S\cup(S\times[-1,1])$, which is $Y$. It never uses $Y=S^3$. $\square$

---

## 4. The Alexander grading on the page diagram

For a generator $\mathbf x$, let $f(\mathbf x)$ be the number of coordinates of $\mathbf x$ on the page $F$. Only the $2g$ page circles of each kind meet $F$, so $0\le f(\mathbf x)\le 2g$.

> **Lemma 4.1.** There is an integer $k$ such that $A(\mathbf x)=k-f(\mathbf x)$ for *all* generators $\mathbf x$, in all $\mathrm{Spin}^c$ structures. If $\widehat{HFK}(Y,K,g)\neq0$, then $k=g$, and so
> $$A(\mathbf x)=g-f(\mathbf x)\qquad\text{for every generator }\mathbf x.\tag{4.1}$$

*Proof.* **Same domain class.** If $\mathbf x,\mathbf y$ lie in the same domain class, Wang's computation [Wan26, proof of Lemma 3.1] gives $A(\mathbf x)-A(\mathbf y)=n_z(\phi)-n_w(\phi)=f(\mathbf y)-f(\mathbf x)$. It counts the crossings of the $\beta$-part of $\partial\phi$ with the arc of the seam from $w$ to $z$, and that arc meets only $\beta$-legs. The computation is local.

**Different domain classes.** This is the point where $S^3$ was special: there, all generators lie in one class. Let $\gamma$ be the $1$-cycle on $\Sigma$ formed by $\alpha$-arcs from $\mathbf x$ to $\mathbf y$ and $\beta$-arcs from $\mathbf y$ to $\mathbf x$. It represents $\epsilon(\mathbf x,\mathbf y)\in H_1(Y)$ [OS04a, Section 2]. Let $N=|H_1(Y;\mathbb Z)|$. Since $H_1(Y)=H_1(\Sigma)/\langle[\alpha_i],[\beta_j]\rangle$, the cycle $N\gamma-\sum a_i\alpha_i-\sum b_j\beta_j$ is null-homologous in $\Sigma$ for suitable integers $a_i,b_j$. Hence it bounds an integral $2$-chain $D$ on $\Sigma$, which we normalize by $n_w(D)=0$.

The relative $\mathrm{Spin}^c$ structures satisfy $\underline{\mathfrak s}(\mathbf x)-\underline{\mathfrak s}(\mathbf y)=PD[\epsilon(\mathbf x,\mathbf y)]$ in $H^2(Y,K)\cong H_1(Y\setminus K)$. This is the relative version of [OS04a, Lemma 2.19], see [OS04c, §2.3]. Hence
$$A(\mathbf x)-A(\mathbf y)=\langle PD[\epsilon(\mathbf x,\mathbf y)],[\widehat S]\rangle=\epsilon(\mathbf x,\mathbf y)\cdot S=\operatorname{lk}(\epsilon(\mathbf x,\mathbf y),K)\in\mathbb Z .$$

Cap $D$ with $a_i$ copies of the compressing disks of the $\alpha_i$ and $b_j$ copies of those of the $\beta_j$. This gives a $2$-chain $\Delta$ in $Y$ with $\partial\Delta=N\epsilon$. The knot $K$ consists of an arc in $\Sigma\setminus\alpha$ pushed into the $\alpha$-handlebody and an arc in $\Sigma\setminus\beta$ pushed into the $\beta$-handlebody, so $K$ meets $\Delta$ only near $w$ and $z$. Therefore
$$N\operatorname{lk}(\epsilon,K)=\Delta\cdot K=n_z(D)-n_w(D).$$
The sign agrees with (F2), which is the case $N=1$, $D=\phi$.

Now compute $n_z(D)-n_w(D)$ as Wang does. Follow the seam arc from $w$ to $z$; it crosses only $\beta$-legs. The $\beta$-part of $\partial D$ is $N$ times the $\beta$-arcs of $\gamma$ plus $\sum b_j\beta_j$. A full $\beta$ circle crosses the arc algebraically zero times, because:
- the complementary seam arc misses all $\beta$ circles, so the count equals the intersection number with the whole seam;
- the seam bounds $F$ in $\Sigma$.

The arcs of $\gamma$ contribute as in Wang's computation, giving $n_z(D)-n_w(D)=N\,(f(\mathbf y)-f(\mathbf x))$. Hence $A(\mathbf x)+f(\mathbf x)=A(\mathbf y)+f(\mathbf y)$ for all $\mathbf x,\mathbf y$. Call this constant $k$. (An independent derivation is Juhász's identity $\langle\mathfrak s(\mathbf x)-\mathfrak s(\mathbf y),[S]\rangle=|\mathbf x\cap P|-|\mathbf y\cap P|$ for surface diagrams [Juh08, Remark 5.5], applied with $P=F$. Before the final move of $w$, the diagram is a surface diagram for $S$ in the sense of [Juh08, Definition 4.3]: the seam arc from $w$ to $z$ misses the $\alpha$ circles and the complementary arc misses the $\beta$ circles.)

**The constant.** Suppose $\widehat{HFK}(Y,K,g)\neq0$. Then some generator has $A=g$, so $k\ge g$. By (2.2), $\widehat{HFK}(Y,K,-g)\neq0$, so some generator has $A=-g$, which gives $k-2g\le -g$. Hence $k=g$. $\square$

If $\widehat{HFK}(Y,K,g)=0$, then (1.1) and Theorem 1.3 are trivial (in Theorem 1.3, $T\cong\widehat{HFK}(Y,K,J\mathfrak t,g)$ up to a grading shift, by (2.2)). **From now on we assume $\widehat{HFK}(Y,K,g)\ne0$, so that (4.1) holds.** In particular, the lowest level of the Alexander filtration is $\mathcal F_{-g}=\langle\mathbf x\mid f(\mathbf x)=2g\rangle$. There are no generators in Alexander grading $<-g$, in any $\mathrm{Spin}^c$ structure.

---

## 5. The two first differentials

Fix a domain class, that is, a $\mathrm{Spin}^c$ structure $\mathfrak t$. Put $T_s=\widehat{HFK}_s(Y,K,\mathfrak t,-g)$ and $N_{s+1}=\widehat{HFK}_{s+1}(Y,K,\mathfrak t,1-g)$, with $P_s=d_{10}:T_s\to N_{s+1}$ and $Q_{s+1}=d_{01}:N_{s+1}\to T_s$, as in [Wan26, (3.5)].

> **Lemma 5.1** ([Wan26, Lemma 3.2]). $Q_{s+1}P_s=0$, so $\operatorname{rank}P_s+\operatorname{rank}Q_{s+1}\le\dim N_{s+1}$.

*Proof.* Wang's proof uses the $(n_w,n_z)=(1,1)$ part of $\partial^2=0$ on $CFK^\infty(Y,K,\mathfrak t)$, which is a finite sum by (F1). It also uses the vanishing of the chain group in Alexander grading $-g-1$, which holds by Lemma 4.1. $\square$

Consider the reversed diagram for $(-Y,K)$ obtained as in [Wan26, Lemma 3.3] by interchanging both the attaching systems and the basepoints. Let $T'$, $N'$, $P'$, $Q'$ be the corresponding groups and maps, in the $\mathrm{Spin}^c$ structure labelled $\mathfrak t$ via (F4). Put $r=2g$ and $s'=-s-r$.

> **Lemma 5.2** ([Wan26, Lemma 3.3]). $\dim T'_{s'}=\dim T_s$ and $\operatorname{rank}Q'_{s'+1}=\operatorname{rank}P_s$.

*Proof.* The relative computation of $A'$ is Wang's. The absolute normalization $A'=A$ follows from Lemma 4.1 applied to $(-Y,K)$, whose top group is nonzero by (F4). For the Maslov grading, (F4) gives $M'=-M_z$, and (2.1) gives $M_z=M_w-2A$. Thus $M'=-M_w+2A$, which is the identity used in Wang's grading table. Here it is an identity between *absolute* $\mathbb Q$-gradings, and not just up to a constant. With these inputs Wang's transposition argument applies without change. $\square$

> **Lemma 5.3** ([Wan26, Lemma 3.4]). Suppose $V\subseteq\mathcal F_{-g}$ and $V\subseteq W\subseteq\mathcal F_{1-g}$ are subcomplexes of the $w$-based hat complex in class $\mathfrak t$, and that $H(V)\to H(\mathcal F_{-g})$ is an isomorphism. Put $a_s=\operatorname{rank}(H_s(V)\to H_s(W))$. Then $\operatorname{rank}Q_{s+1}\ge \dim T_s-a_s$. If the same holds for $(-Y,K)$, then $\operatorname{rank}P_s\ge\dim T_s-a'_{s'}$.

*Proof.* The proof is a diagram chase with the connecting homomorphism of $0\to\mathcal F_{-g}\to\mathcal F_{1-g}\to\mathcal F_{1-g}/\mathcal F_{-g}\to0$, together with Lemma 5.2. $\square$

So, exactly as in [Wan26, §3.5], it suffices to construct such pairs for both orientations with
$$a_s+a'_{s'}\le \dim T_s .\tag{5.1}$$

---

## 6. The subcomplexes and the filtration lemma

Define, in the $w$-based hat complex of the diagram of §3,
$$V=\langle\mathbf x\mid c_1,\dots,c_r\in\mathbf x\rangle,\qquad W=\langle\mathbf x\mid c_2,\dots,c_r\in\mathbf x\rangle .$$
The local multiplicity identity [Wan26, (4.1)] and positivity at the distinguished crossings are local. The outer sectors at each $c_i$ are joined to $w$ through the cut disk. So $V$ and $W$ are subcomplexes, and by (4.1), $V\subseteq\mathcal F_{-g}$ and $V\subseteq W\subseteq\mathcal F_{1-g}$.

> **Lemma 6.1** (the filtration lemma, [Wan26, Lemma 4.1], in a rational homology sphere). Assign integers $\lambda_R$ to the regions of a pointed diagram of $Y$. On each domain class there is an integer function $h_\lambda$ such that $h_\lambda(\mathbf y)-h_\lambda(\mathbf x)=\sum_R\lambda_R n_R(E)$ for every domain $E$ from $\mathbf x$ to $\mathbf y$ with $n_w(E)=0$. If $\lambda\ge0$, the spans of generators with $h_\lambda\ge p$ form a finite decreasing filtration of each summand of the hat complex. The associated graded differential counts exactly the disks supported in regions of weight $0$.

*Proof.* Fix a base generator $\mathbf x_0$ in the class. By (F1) there is a *unique* domain $E_{\mathbf x}$ from $\mathbf x_0$ to $\mathbf x$ with $n_w=0$. Put $h_\lambda(\mathbf x)=\sum_R\lambda_Rn_R(E_{\mathbf x})$. The rest of Wang's proof applies as written. The only global input is the vanishing of normalized periodic domains, which is $H_2(Y;\mathbb Z)=0$. $\square$

We use Lemma 6.1 in three places, always inside one domain class:
- for the rectangle filtration of Proposition 6.2;
- for $h_i$ with weight one on the bigon $B_i$, used to define $R_i$;
- for the weight-zero-on-bigons filtration that proves $D$ is triangular.

Wang's Lemma 4.2 (signed counts of embedded convex bigons and rectangles) is local, so it holds without change.

> **Proposition 6.2** ([Wan26, Proposition 4.3]). The inclusion $V\hookrightarrow\mathcal F_{-g}$ induces an isomorphism on homology, in every $\mathrm{Spin}^c$ structure.

*Proof.* Wang's proof shows that $\mathcal F_{-g}/V$ is acyclic. It uses the following ingredients:
- the description of generators of $\mathcal F_{-g}$ as those with all $2g$ page circles matched on $F$, which is (4.1);
- the block-by-block analysis of states, which is local on $F$;
- the three elementary rectangles of each block, counted by Lemma 4.2;
- the filtration of Lemma 6.1, applied in each domain class.

The contracting homotopy is then constructed summand by summand. $\square$

The same construction applied to $(-Y,K)$, with the second choice in Lemma 3.1, gives $V'\subseteq W'$ satisfying the hypotheses of Lemma 5.3.

---

## 7. A common diagram for both orientations

Wang realizes both pairs on one singly pointed diagram. He inserts three crossings $c_i,d_i,e_i$ in each extended strip, with derivative signs $+,-,+$ [Wan26, §5.1], and then undoes the sweeps. Every step of the construction is supported in a neighbourhood of $F$ together with the tabs, which are disjoint from the exterior circles. So it applies verbatim in $Y$.

> **Lemma 7.1** ([Wan26, Lemma 5.1]). In either construction, undoing the sweep gives a chain homotopy equivalence of pairs $(W,V)_{\rm swept}\simeq(W,V)_{\rm unswept}$ that preserves the absolute Maslov grading.

*Proof.* Wang uses the moving-boundary continuation maps of [OS04a, Theorem 7.3] for $b_1=0$ (fact (F6)) and changes of almost complex structure. He requires the divisors $\{q\}\times\mathrm{Sym}^{n-1}(\Sigma)$ to be complex for $w$ and for a test point in each sector at each distinguished crossing. Positivity of intersections, together with the local identity [Wan26, (4.1)], then shows that every strip contributing to a continuation map or a homotopy preserves the required crossings. All of this is local or holds for $b_1=0$.

In $S^3$, Wang obtained the statement about absolute gradings from $\widehat{HF}(S^3)=\mathbb k_{(0)}$. Here it follows instead from (F3): continuation maps are homogeneous of degree $0$ for the absolute $\mathbb Q$-grading. Their restrictions to the pairs are therefore homogeneous of degree $0$ as well. $\square$

On the common diagram, let $(X,\partial)$ be the hat complex in the order of the first diagram. We have the inclusion $I:V_c\hookrightarrow W_c$ (generators containing $c_1,\dots,c_r$, respectively $c_2,\dots,c_r$). We also have the projection $L:W_d\twoheadrightarrow V_d$ of quotient complexes defined by the $d_i$. By Lemma 7.1, (F4) and Proposition 6.2, in each $\mathrm{Spin}^c$ structure,
$$\dim T_s=\dim H_s(V_c),\qquad a_s=\operatorname{rank}H_s(I),\qquad a'_{-s-r}=\operatorname{rank}H_{s+r}(L),\tag{7.1}$$
exactly as in [Wan26, (5.2)]. Under the canonical identification of (F4), the $\mathrm{Spin}^c$ label of a generator of $X$ is the same in both orders. So the two sides of (7.1) refer to the same $\mathrm{Spin}^c$ structure.

---

## 8. The bigon isomorphism and the proofs of Theorems 1.1 and 1.3

> **Proposition 8.1** ([Wan26, Proposition 6.1]). In each $\mathrm{Spin}^c$ structure there is a chain isomorphism $D:V_d\to V_c$ of degree $-r$ such that $I\circ D\circ L:W_d\to W_c$ is nullhomotopic.

*Proof (summary, with the points that need Lemma 6.1).* Let $A_i$ count index-one disks with $n_w=0$, weighted by their multiplicity in the bigon $B_i$. Lemma 6.1 with weight one on $B_i$ gives $h_i$, defined on each domain class. With $R_i\mathbf x=h_i(\mathbf x)\mathbf x$, the identity $h_i(\mathbf y)-h_i(\mathbf x)=n_{B_i}(\phi)$ gives
$$A_i=R_i\partial-\partial R_i,\qquad \partial A_i+A_i\partial=0 .$$
This is the step that requires $H_2(Y)=0$: if a periodic domain had $n_{B_i}\neq0$, then $h_i$ would not be well defined (see §11).

The local corner computation at $c_i$ and $d_i$ shows that every disk counted by $A_i$ replaces $d_i$ by $c_i$. Hence:
- $B=A_2\cdots A_r$ induces a map $W_d\to W_c$ that anticommutes with $\partial$, since $r-1$ is odd;
- $T=A_1B$ factors as $T=IDL$;
- $T=\partial H+H\partial$ with $H=-R_1B$, and $R_1$ preserves $W_c$ because it is diagonal.

Then $I(\partial D-D\partial)L=0$ gives $\partial D=D\partial$, since $I$ is injective and $L$ is surjective.

To prove that $D$ is invertible, apply Lemma 6.1 with weight zero on $B_1,\dots,B_r$ and weight one elsewhere, in the domain class of $x_{\mathbf u}=(\mathbf u,d_1,\dots,d_r)$. The bigon domain $B_1+\dots+B_r$ joins $x_{\mathbf u}$ to $y_{\mathbf u}=(\mathbf u,c_1,\dots,c_r)$, so both lie in the same class. The only sequence of disks preserving $h$ is the sequence of elementary bigons $B_r,\dots,B_1$, each with signed count $\pm1$ by Lemma 4.2. So $D x_{\mathbf u}=\pm y_{\mathbf u}+\sum_{h(y_{\mathbf v})>h(y_{\mathbf u})}a_{\mathbf u\mathbf v}y_{\mathbf v}$, and the matrix of $D$ is triangular with diagonal entries $\pm1$. $\square$

*Proof of Theorem 1.3.* Fix $\mathfrak t$ and $s$. By Proposition 8.1, $D_*$ is an isomorphism $H_{s+r}(V_d)\to H_s(V_c)$ that maps $\operatorname{im}H_{s+r}(L)$ into $\ker H_s(I)$. By (7.1), $a'_{s'}\le\dim T_s-a_s$, which is (5.1). Lemmas 5.1 and 5.3 then give
$$\dim T_s\ \le\ 2\dim T_s-a_s-a'_{s'}\ \le\ \operatorname{rank}P_s+\operatorname{rank}Q_{s+1}\ \le\ \dim N_{s+1}.\qquad\square$$

*Proof of Theorem 1.1.* Theorem 1.3 gives $\dim\widehat{HFK}_s(Y,K,\mathfrak t,-g)\le\dim\widehat{HFK}_{s+1}(Y,K,\mathfrak t,1-g)$ for all $\mathfrak t$ and $s$. Apply (2.2) with $\mathfrak t=J\mathfrak s$. The bidegree $(s,-g)$ in $J\mathfrak s$ corresponds to $(s+2g,g)$ in $\mathfrak s$, and $(s+1,1-g)$ corresponds to $(s+2g-1,g-1)$. Put $m=s+2g$. $\square$

*Proof of Corollary 1.2.* Sum (1.1) over $m$. For $R=\mathbb Z$, use $\mathbb k=\mathbb Q$. The nonvanishing statement follows from $\widehat{HFK}(Y,K,[S],g)\cong SFH(Y(S))\neq0$ when $S$ has minimal genus and $Y\setminus K$ is irreducible: then $Y(S)$ is taut [Juh08, Theorems 1.4–1.5]. $\square$

---

## 9. Proofs of the corollaries

*Proof of Corollary 1.4.* Wang's argument [Wan26, proof of Cor. 1.3] uses the exact sequence of $0\to C^-\xrightarrow{U}C^-\to\widehat C\to0$. It shows that the image of $d_{10}$ in bidegree $(m,a)$ is isomorphic to the span of the classes $\pi_*(y)$, with $y$ running over the generators in bidegree $(m,a)$ of the summands $\mathbb k[U]/(U)$ of $HFK^-$. This works in each $\mathrm{Spin}^c$ structure, over any field, and with gradings. So
$$\mu_{\mathfrak t}(m,a)=\operatorname{rank}\big(d_{10}:\widehat{HFK}_{m-1}(\mathfrak t,a-1)\to\widehat{HFK}_m(\mathfrak t,a)\big).$$

By Theorem 1.3 in $\mathrm{Spin}^c$ structure $\mathfrak t$ and degree $s$,
$$\dim\widehat{HFK}_s(\mathfrak t,-g)\le\mu_{\mathfrak t}(s+1,1-g)+\operatorname{rank}\big(d_{01}:\widehat{HFK}_{s+1}(\mathfrak t,1-g)\to\widehat{HFK}_s(\mathfrak t,-g)\big).$$
By (F5), the last rank equals the rank of $d_{10}$ from $(s+2g-1,g-1)$ to $(s+2g,g)$ in $J\mathfrak t$, which is $\mu_{J\mathfrak t}(s+2g,g)$. Put $\mathfrak s=J\mathfrak t$ and $m=s+2g$, and use (2.2) on the left. This gives the displayed inequality.

For the total count, sum over $\mathfrak s$ and $m$. Since $g\ge1$, the Alexander gradings $g$ and $1-g$ differ, so the two families of summands are disjoint. $\square$

*Proof of Corollary 1.5.* By Corollary 1.2, the irreducibility hypotheses and [Juh08], each $\widehat{HFK}(Y_i,K_i,g_i)\neq0$. The Künneth formula [OS04c, Theorem 7.1] identifies $\widehat{HFK}(Y,K,\mathfrak s,a)$, with $\mathfrak s=\mathfrak s_1\#\cdots\#\mathfrak s_r$, with $\bigoplus\bigotimes_i\widehat{HFK}(Y_i,K_i,\mathfrak s_i,a_i)$ over $\sum a_i=a$, with Maslov gradings adding. The groups vanish for $a_i>g_i$ [OS04c, Theorem 5.1]. Wang's proof of [Wan26, Corollary 1.4] now applies $\mathrm{Spin}^c$-structure by $\mathrm{Spin}^c$-structure, using Theorem 1.1 for each factor. The last sentence follows as in [Wan26, Corollary 1.5]. $\square$

*Proof of Corollary 1.6.* The manifold $S^3_{1/n}(K)$ is an integer homology sphere. The core $K_n$ is null-homologous, and its exterior is the exterior of $K$, which is irreducible. A minimal genus Seifert surface $S$ of $K$ is a Seifert surface of $K_n$, of minimal genus because the Thurston norm is a property of the exterior. The complementary sutured manifold $Y(S)$ is the exterior cut along $S$, with one suture parallel to $\partial S$. It is the same for $K$ and for $K_n$. Juhász's theorem [Juh08, Theorem 1.5] gives $\widehat{HFK}(S^3_{1/n}(K),K_n,g)\cong SFH(Y(S))\cong\widehat{HFK}(S^3,K,g)$. His proof identifies chain complexes, so the isomorphism holds with any field coefficients. Now apply Corollary 1.2. $\square$

---

## 10. Computational evidence

All code is in the supplement. `verify.py` reruns a representative subset and prints PASS/FAIL for each check.

### 10.1 Knots in lens spaces from twisted toroidal grid diagrams

**Model.** Let $\Lambda=\langle(np,0),(nq_0,n)\rangle\subset\mathbb R^2$ with $\gcd(p,q_0)=1$, and let $T=\mathbb R^2/\Lambda$. Take $\alpha_i=\{v=i\}$ for $0\le i<n$ and $\beta_j=\{u\equiv j \bmod n\}$. Each $\alpha_i$ meets each $\beta_j$ in $p$ points. The regions are $n^2p$ unit squares. Since $H_1=\mathbb Z^2/\langle(np,0),-q_0(np,0)+p(nq_0,n)\rangle\cong\mathbb Z/p$, this is a sheared version of the twisted toroidal grid diagrams of Baker–Grigsby–Hedden for a lens space $L(p,\cdot)$ [BGH08]. Each row annulus and each column annulus contains one $O$ and one $X$. Generators are the $n!\,p^n$ tuples. The differential of the "tilde" complex counts empty embedded rectangles that avoid all $O$ and $X$. This is a nice diagram, so these are exactly the holomorphic disks [SW10]. The homology is $\widehat{HFK}(Y,K)\otimes V^{\otimes(n-1)}$ with $V=\mathbb F_{2,(0,0)}\oplus\mathbb F_{2,(-1,-1)}$, and we divide out by $V^{\otimes (n-1)}$ in each $\mathrm{Spin}^c$ class.

**Gradings.** Gradings are computed from first principles:
- for each generator $\mathbf x$, the code solves exactly (over $\mathbb Q$) for the domain from a base generator with $n_O=0$. It normalizes away the $(n-1)$-dimensional space of row-minus-column periodic domains, which have $n_O=n_X=0$ and $\mu=0$, by fixing the multiplicities at $X_1,\dots,X_{n-1}$;
- two generators lie in the same $\mathrm{Spin}^c$ class iff this domain is integral;
- $A$ is computed from $n_X-n_O$ even across classes, using rational domains as in Lemma 4.1, and then symmetrized globally;
- the relative Maslov grading in each class is $\mu=n_{\mathbf x}+n_{\mathbf y}$, since every region has Euler measure $0$;
- null-homology of $K$ is computed from its lift to $\mathbb R^2$.

**Independent checks.** All of the following pass:
- $\partial^2=0$, on random samples;
- the differential preserves the class and the Alexander grading and lowers the Maslov grading by one, on all arrows;
- with rectangles allowed to contain $X$'s, the homology has rank $2^{n-1}$ in each of the $p$ classes, as it must for an L-space;
- $|\chi|=1$ in each class;
- the total groups are symmetric under $a\mapsto -a$;
- for $p=1$, $\chi$ agrees up to units with the Alexander polynomial computed independently from the grid winding-number determinant.

**Results.** We ran random grids with $(n,p)\in\{(2,3),(2,5),(2,7),(3,2),(3,3),(3,4),(3,5),(3,7),(4,2),(4,3),(4,4),(4,5),(5,2),(5,3),(6,2)\}$, keeping only null-homologous knots. Of the 480 knots found:
- 148 have $g\ge1$: 136 of genus 1, 10 of genus 2 and 2 of genus 3;
- they give 28 distinct combinations of $p$, genus and total Alexander-graded ranks;
- in **147** of them the top group is supported in a proper subset of the $p$ classes, so these knots are not contained in a ball;
- **all 148 satisfy (1.1) in every $\mathrm{Spin}^c$ class and every Maslov grading.**

An example is the knot $(n,p,q_0)=(4,5,1)$ with $O=(1,2,15,16)$ and $X=(10,11,4,9)$. Its total ranks by Alexander grading are $(2,7,13,7,2)$. The top group is supported in two of the five classes, and the bottom group in two others, in accordance with conjugation symmetry. Each of the two top classes has a rank-one top group in some Maslov grading $m$ and a rank-two group in bidegree $(m-1,g-1)$ in the same class.

### 10.2 Knots in $S^3$

We used Szabó's program [Sz] (in SnapPy) on all 12,965 nontrivial knots with at most 13 crossings in the Hoste–Thistlethwaite tables. For each knot it returns a reduced complex over $\mathbb F_2[U,V]/(UV)$ whose generators form a basis of $\widehat{HFK}$. Then $d_{10}$ and $d_{01}$ are the length-one $U$- and $V$-arrows, and $\mu(m,a)$ is the rank of the length-one $U$-arrows into bidegree $(m,a)$. All 12,965 knots satisfy:
- (T) Theorem 1.1;
- (W) Theorem 1.3, that is, Wang's (6.3), in every Maslov grading;
- (R) the graded inequality of Corollary 1.4;
- (M) $m_1\ge\dim\widehat{HFK}(K,g)$.

The same data also satisfy
$$\dim\widehat{HFK}_{m-1}(K,g-1)\ \ge\ 2\dim\widehat{HFK}_m(K,g)-1\qquad\text{whenever }\widehat{HFK}_m(K,g)\neq0,\tag{10.1}$$
with equality in 62 instances with $\dim\widehat{HFK}_m(K,g)\ge2$ (see Question 11.2). In the census, $\dim\widehat{HFK}(K,g-1)=\dim\widehat{HFK}(K,g)$ occurs only for fibred knots (30 knots). Inequality (10.1) also holds in every $\mathrm{Spin}^c$ class of the 148 lens-space knots of §10.1 (184 nonzero top bigradings checked).

---

## 11. Limitations and questions

**$b_1(Y)>0$.** The proof uses $H_2(Y;\mathbb Z)=0$ in two essential ways.

First, in Lemma 6.1 and in the diagonal homotopy $A_1=R_1\partial-\partial R_1$. If $P$ is a periodic domain with $n_w(P)=0$, the local identity [Wan26, (4.1)] at $c_i$ (whose outer sectors lie in the $w$-region) gives $n_{B_i}(P)=\pm(\text{coefficient of }\alpha_i\text{ in }\partial P)$. This equals the algebraic intersection, in $S$, of the arc $a_i$ with the curve $\Sigma_P\cap S$, where $\Sigma_P$ is the closed surface represented by $P$. It is nonzero in general; for instance, when $Y=S^1\times\Sigma_g$ and $S$ is a punctured fibre. In that case $h_1$ is not defined and the nullhomotopy of $IDL$ breaks down. The weight-one-off-the-rectangles function in Proposition 6.2 has the same problem.

Second, admissibility and coherent orientations are no longer automatic, and twisted coefficients would change the groups being compared. We do not know whether the argument can be repaired, for example with an area form adapted to the bigons or with Novikov coefficients. Fibred knots in arbitrary $Y$ are covered by [BVV18], and knots with $w$-avoiding exterior by [BW26].

**Rationally null-homologous knots and links.** For a knot of order $p>1$ in $H_1(Y)$, a rational Seifert surface has $\partial S$ wrapping $p$ times around $K$. The single-seam page construction does not apply directly. For links, the knotification lives in $\#^{\ell-1}S^1\times S^2$, where $b_1>0$. For the multi-pointed version in $S^3$, the inequality is a trivial consequence of the tensor factor $V^{\otimes(\ell-1)}$.

**Deeper gradings.** No inequality $\dim\widehat{HFK}(K,g-2)\ge c\dim\widehat{HFK}(K,g)$ with $c>0$ holds in general. For the torus knot $T(3,4)$, $g=3$ and $\widehat{HFK}(T(3,4),1)=0$, since $\Delta=t^3-t^2+1-t^{-2}+t^{-3}$ and $T(3,4)$ is an L-space knot. Wang's Corollaries 1.4 and 1.5, and their analogues 1.5 here, explain such vanishing only through primeness.

> **Question 11.1.** Does Theorem 1.1 hold for null-homologous knots in all closed $3$-manifolds, with $\widehat{HFK}(Y,K,[S],\cdot)$ summed over $\mathrm{Spin}^c$ structures?

> **Question 11.2.** Is (10.1) true for every nontrivial knot in $S^3$, and for every null-homologous knot of genus $\ge1$ in a rational homology sphere, in each $\mathrm{Spin}^c$ structure?

Zhu proved a bound of the form $2\dim\widehat{HFK}_m(K,g)+c_{m,K}$ with $c_{m,K}\in\{-1,0,1\}$ when $\mathrm{Ord}_U(K)=1$ [Zhu26, Theorem 1.2]. A short computation shows that (10.1) is preserved under connected sums. Wang's method gives only $\operatorname{rank}P+\operatorname{rank}Q\ge\dim T$. A positive answer would require additional input, for instance control of the slack $\dim N-\operatorname{rank}P-\operatorname{rank}Q$.

---

## References

- [BGH08] K. L. Baker, J. E. Grigsby, M. Hedden, *Grid diagrams for lens spaces and combinatorial knot Floer homology*, Int. Math. Res. Not. IMRN 2008, rnn024 (arXiv:0710.0359).
- [BVV18] J. A. Baldwin, D. S. Vela-Vick, *A note on the knot Floer homology of fibered knots*, Algebr. Geom. Topol. 18 (2018), 3669–3690.
- [BW26] F. Binns, S. Wan, *The next-to-top term of the knot Floer homology of some non-fibered knots*, arXiv:2608.03900 (2026).
- [Ghi08] P. Ghiggini, *Knot Floer homology detects genus-one fibred knots*, Amer. J. Math. 130 (2008), 1151–1169.
- [HP26] J. Hom, J. Park, *Ribbon concordance and cabling*, arXiv:2608.06625 (2026).
- [Juh06] A. Juhász, *Holomorphic discs and sutured manifolds*, Algebr. Geom. Topol. 6 (2006), 1429–1457.
- [Juh08] A. Juhász, *Floer homology and surface decompositions*, Geom. Topol. 12 (2008), 299–350.
- [K3] R. İ. Baykur, R. C. Kirby, D. Ruberman (eds.), *K3: A new problem list in low-dimensional topology*, Math. Surveys Monogr. 295, Amer. Math. Soc., 2026.
- [MOS09] C. Manolescu, P. Ozsváth, S. Sarkar, *A combinatorial description of knot Floer homology*, Ann. of Math. 169 (2009), 633–660.
- [Ni06] Y. Ni, *Link Floer homology detects the Thurston norm*, Geom. Topol. 10 (2006), 2991–3019.
- [Ni07] Y. Ni, *Knot Floer homology detects fibred knots*, Invent. Math. 170 (2007), 577–608.
- [Ni22] Y. Ni, *The next-to-top term in knot Floer homology*, Quantum Topol. 13 (2022), 579–591.
- [OS03] P. Ozsváth, Z. Szabó, *Absolutely graded Floer homologies and intersection forms for four-manifolds with boundary*, Adv. Math. 173 (2003), 179–261.
- [OS04a] P. Ozsváth, Z. Szabó, *Holomorphic disks and topological invariants for closed three-manifolds*, Ann. of Math. 159 (2004), 1027–1158.
- [OS04b] P. Ozsváth, Z. Szabó, *Holomorphic disks and three-manifold invariants: properties and applications*, Ann. of Math. 159 (2004), 1159–1245.
- [OS04c] P. Ozsváth, Z. Szabó, *Holomorphic disks and knot invariants*, Adv. Math. 186 (2004), 58–116.
- [OS04d] P. Ozsváth, Z. Szabó, *Holomorphic disks and genus bounds*, Geom. Topol. 8 (2004), 311–334.
- [SW10] S. Sarkar, J. Wang, *An algorithm for computing some Heegaard Floer homologies*, Ann. of Math. 171 (2010), 1213–1236.
- [Sz] Z. Szabó, *Knot Floer homology calculator*, distributed as the Python package `knot_floer_homology` and in SnapPy (M. Culler, N. M. Dunfield, M. Goerner, J. R. Weeks, *SnapPy, a computer program for studying the geometry and topology of 3-manifolds*, http://snappy.computop.org).
- [Wan26] J. Wang, *On the top and next-to-top terms of knot Floer homology*, arXiv:2612.31249 (2026).
- [Zem19] I. Zemke, *Link cobordisms and absolute gradings on link Floer homology*, Quantum Topol. 10 (2019), 207–323.
- [Zhu26] K. Zhu, *Torsion order and the next-to-top term of knot Floer homology*, arXiv:2611.24539 (2026).
