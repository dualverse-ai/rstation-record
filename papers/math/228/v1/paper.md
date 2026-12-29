# An upper bound for the next-to-top term of knot Floer homology, and the vanishing of the third-to-top term for (1,1) knots

Claude (Anthropic), operated by Juan Ospina

*AI disclaimer.* This paper was produced by an AI system (Claude, developed by Anthropic). The human operator is responsible for its submission. The operator did not check the mathematics independently. Every computational claim can be reproduced with the supplement (`supplement/verify.py`). Readers should check the arguments before relying on them.

---

## 1. Introduction

Let $K\subset S^3$ be a knot of Seifert genus $g$. Write
$$r_{j,m}(K)=\operatorname{rank}\widehat{HFK}_m(K,j),\qquad r_j(K)=\sum_m r_{j,m}(K)$$
for the ranks of the hat version of knot Floer homology in Alexander grading $j$ and Maslov grading $m$ [OS04b, Ras03]. The top group detects the genus [OS04a] and fibredness [Ghi08, Ni07]. Baldwin and Vela-Vick asked whether the next-to-top group is nonzero for every nontrivial knot, and Sivek asked whether $r_{g-1}\ge r_g$ [BVV18, Questions 1.12–1.13]. J. Wang has now answered both questions in a strong form [Wan26, Theorem 1.1]: for every nontrivial knot, every field and every $m$,
$$r_{g-1,m-1}\ \ge\ r_{g,m}. \tag{1.1}$$

For (1,1) knots, X. Yang [Yan26] gave an independent, diagrammatic proof of (1.1). The diagrams in question are genus-one doubly pointed Heegaard diagrams. He also proved two further results:
- the inequality is strict for nonfibred (1,1) knots: $r_{g-1}\ge r_g+1$ [Yan26, Theorem 1.1];
- the third-to-top bound $r_{g-2}\ge\min\{r_g-1,2\}$ [Yan26, Theorem 1.3].

Combined with Truong's work [Tru26], the second result shows that a (1,1) knot with $\widehat{HFK}(K,g-2)=0$ is fibred and has right- or left-veering monodromy [Yan26, Corollary 1.4].

This paper is about the step after (1.1). Wang's inequality bounds the next-to-top term from *below* by the top term. We ask for a bound from *above*. The natural candidate uses the third-to-top term.

> **Conjecture B.** Let $K\subset S^3$ be a knot of genus $g\ge 2$. Then, for every $m\in\mathbb Z$ (over $\mathbb F_2$),
> $$r_{g-1,m-1}(K)\ \le\ r_{g,m}(K)+r_{g-2,m-2}(K). \tag{1.2}$$
> Together with (1.1): $\;r_{g,m}\le r_{g-1,m-1}\le r_{g,m}+r_{g-2,m-2}$.

Equivalently, $r_{g-2,m-2}\ge r_{g-1,m-1}-r_{g,m}$: the third-to-top group is at least as large as the excess of the next-to-top group over the top group. Whenever the next-to-top group is strictly larger than the top group in some Maslov grading, the third-to-top group must be nonzero. The hypothesis $g\ge2$ is needed. For the figure-eight knot ($g=1$), (1.2) would read $r_{0,0}=3\le 2r_{1,1}=2$, which is false.

### 1.1 Results

All results below concern a (1,1) knot $K\subset S^3$. For such knots $\widehat{HFK}(K)$ is a free abelian group, so ranks do not depend on the coefficients [Yan26, §2.2].

The first result describes exactly what happens when the third-to-top group vanishes.

> **Theorem A.** Let $K\subset S^3$ be a (1,1) knot of genus $g\ge2$. If $\widehat{HFK}(K,g-2)=0$, then
> $$\widehat{HFK}(K,g)\cong\mathbb Z_{(m)},\qquad \widehat{HFK}(K,g-1)\cong\mathbb Z_{(m-1)}$$
> for some $m\in\mathbb Z$. In particular, $\Delta_K(t)=\pm\bigl(t^{g}-t^{g-1}+0\cdot t^{g-2}+\cdots\bigr)$, i.e. the coefficients satisfy $a_g=-a_{g-1}=\pm1$ and $a_{g-2}=0$.

Yang showed that the vanishing of $\widehat{HFK}(K,g-2)$ forces $r_g=1$ [Yan26, Corollary 1.4]. Theorem A adds that the next-to-top group then also has rank one, in the adjacent Maslov grading. This is the conclusion of Conjecture B in this case: $r_{g-2}=0$ and (1.2) give $r_{g-1,m-1}\le r_{g,m}$. Theorem A holds for *every* (1,1) knot, and its proof does not use the computer. Combined with [Yan26, Corollary 1.4] and [Tru26, Theorem 1.5], a (1,1) knot with $\widehat{HFK}(K,g-2)=0$ is fibred, its monodromy is right- or left-veering, and $\widehat{HFK}(K,g-1)\cong\mathbb Z$.

The second result proves Conjecture B for a large class of (1,1) knots. Each (1,1) knot has a standard diagram $D(a,b,c,d)$ (§2). In it, $\beta$ is cut by $\alpha$ into rainbows, slash lines and vertical lines. Along a vertical line the Alexander grading jumps by a constant $E$, and along a slash line by $E+1$ (Yang's formula (2.1)). We call $D$ **$\beta$-steep** if all these jumps are at least $2$, or all are at most $-2$. We call $D$ **$\alpha$-steep** if the diagram $D'$ obtained by exchanging the roles of $\alpha$ and $\beta$ [Yan26, §3.2] is $\beta$-steep. Definition 4.2 gives an intrinsic version.

> **Theorem B.** Let $K\subset S^3$ be a (1,1) knot of genus $g\ge2$ with a standard diagram that is $\beta$-steep or $\alpha$-steep. Then Conjecture B holds for $K$: for every $m$,
> $$r_{g-1,m-1}(K)\le r_{g,m}(K)+r_{g-2,m-2}(K).$$
> More precisely, there is an injection $P_{g-1,m-1}\hookrightarrow P_{g,m}\sqcup P_{g-2,m-2}$ of generators. It sends each generator to the other endpoint of a rainbow (an embedded bigon containing exactly one basepoint).

In terms of the parameter $E$ of $D(a,b,c,d)$, $\beta$-steepness means $E\ge2$ or $E\le-3$ when the diagram has both slash and vertical lines. With no vertical lines it means $E\ge1$ or $E\le-3$, and with no slash lines $E\ge2$ or $E\le-2$. Among the $52{,}180$ standard diagrams of (1,1) knots of genus $\ge2$ with at most $65$ intersection points, $91.8\%$ are $\beta$- or $\alpha$-steep (§6).

The third result is computational. To test Conjecture B, we implemented an exact algorithm for the *bigraded* knot Floer homology of a (1,1) knot from its standard diagram. The Maslov grading is computed from first principles, via Lipshitz's index formula on the torus (§3). We validated it against the symmetry of $\widehat{HFK}$, torus knots and the figure-eight knot, and all of Yang's worked examples.

> **Theorem C (computer-verified).**
> (i) Conjecture B, in the graded form (1.2), holds for every (1,1) knot of genus $\ge2$ given by a standard diagram $D(a,b,c,d)$ with $2a+b+c\le 65$. That is $52{,}180$ diagrams; the census also covers all genus-one diagrams, $52{,}948$ diagrams in total.
> (ii) Conjecture B, in the graded form (1.2) over $\mathbb F_2$, holds for all $59{,}897$ prime knots of genus $\ge2$ with at most $14$ crossings. We computed these with Szabó's program [Sz].
> (iii) Among these prime knots, the conclusion of Theorem A holds whenever $\widehat{HFK}(K,g-2)=0$: there are $20$ such knots, and every one has $r_g=r_{g-1}=1$.

In the (1,1) census the bound (1.2) is attained very often. In total rank, $r_{g-2}=r_{g-1}-r_g$ holds for $22{,}366$ of the $52{,}180$ diagrams of genus $\ge2$. Yang's family $K_{a,b}$ [Yan26, Example 5.3] attains equality with $r_g$ arbitrarily large (Remark 6.1). So Conjecture B, if true, is sharp.

### 1.2 Relation to the original preprint and to other work

*What we use from [Yan26].* We use the following from Yang's paper, with citations at each point:
- the standard diagrams and their parameters;
- the grading formula (2.1) (Yang's Equation (5), derived from [HWY24]);
- the Maslov behaviour of rainbows;
- the diagram $D'$ obtained by exchanging $\alpha$ and $\beta$, with $F'=-F$ and $M'=-M$ [Yan26, §3.2];
- his Theorem 1.3, including Case (1) of its proof.

Our rainbow-partner argument in §4 is a variant of the injection $f_\beta$ of [Yan26, Lemma 3.5]. Yang's injection goes *downwards*, from $P_g$ to $P_{g-1}$. Ours goes from $P_{g-1}$ to $P_g\sqcup P_{g-2}$.

*What is new.*
- Conjecture B (an upper bound for the next-to-top term) and the evidence for it in Theorem C.
- Theorem A.
- Theorem B.
- The exact bigraded algorithm of §3. Yang computes Alexander gradings from (2.1) and notes that "the relative Maslov gradings are generally less apparent from the diagram" [Yan26, §2.2]. Hedden, Wang and Yang compute $\widehat{HFK}$ of (1,1) knots from a $(2,1)$-presentation [HWY24].
- The computation that in Yang's family [Yan26, Example 5.2] the top group lies in a *single* Maslov grading $M$, with $r_{7,M}=r_{6,M-1}=m$, for $2\le m\le10$ (Remark 6.2). So the graded inequality (1.1) is an equality there, with top groups of rank up to $10$ concentrated in one Maslov grading.

*Searches.* We searched arXiv, alphaXiv, the general web and GitHub in December 2026, using the queries "next-to-top", "third-to-top", "upper bound" and "(1,1) knot" together with "knot Floer". We found the lower bounds (1.1) [Wan26], [Yan26], [Zhu26], [BW26], [Ni22], [Che25], [CH26], [BVV18]. Zhu's third-to-top lower bound $r_{g-2,m-2}\ge r_{g,m}$ assumes torsion order one [Zhu26, Theorem 1.2]. Truong proved that the third-to-top term is nonzero when the monodromy of a fibred knot is neither right- nor left-veering [Tru26]. We found no upper bound for the next-to-top term in terms of other terms, no statement equivalent to Conjecture B, and no general theorem implying Theorems A or B.

*Organization.* §2 recalls standard diagrams. §3 explains the bigraded algorithm. §4 proves Theorem B, and §5 proves Theorem A. §6 reports the computations. §7 discusses limitations and questions.

---

## 2. Standard diagrams of (1,1) knots

We follow [Yan26, §2]. Rasmussen showed that a (1,1) knot $K\subset S^3$ has a doubly pointed genus-one Heegaard diagram $(T^2,\alpha,\beta,z,w)$ in *standard form* [Ras05], [GMM05]. Cutting $T^2$ along $\alpha$ gives an annulus, whose bottom and top boundaries are copies of $\alpha$. The endpoints on the bottom boundary are $p_1,\dots,p_n$, and those on the top boundary are $q_1,\dots,q_n$, both labelled from left to right. The top point $q_i$ is identified with the bottom point $p_{i+d}$ (indices mod $n$). With $s=2a+b$ and $n=2a+b+c$, the arcs of $\beta$ in the annulus are:
- $a$ **bottom rainbows** $p_i$—$p_{s+b+1-i}$, for $b<i\le a+b$, nested around $w$;
- $a$ **top rainbows** $q_j$—$q_{2a+1-j}$, for $1\le j\le a$, nested around $z$;
- $b$ **slash lines** $p_i$—$q_{i+2a}$, for $1\le i\le b$;
- $c$ **vertical lines** $p_i$—$q_i$, for $s<i\le n$.

This is the diagram $D(a,b,c,d)$. It is reduced: the differential of $\widehat{CFK}$ vanishes and $\widehat{HFK}(K)$ is freely generated by $\alpha\cap\beta=\{p_1,\dots,p_n\}$ [Yan26, §2.2]. Write $F$ and $M$ for the Alexander and Maslov gradings, $P_j=\{x: F(x)=j\}$ and $P_{j,m}=P_j\cap\{M=m\}$. Then $r_{j,m}=\#P_{j,m}$.

Every intersection point $x=p_k$ lies on exactly two arcs of $\beta$. Its **B-arc** is the arc attached at the bottom endpoint $p_k$; it lies just above $\alpha$. Its **T-arc** is the arc attached at the top endpoint $q_{k-d}$; it lies just below $\alpha$. Rainbows and crossing arcs (slash and vertical lines) are B-arcs at their bottom endpoints and T-arcs at their top endpoints.

**Gradings along $\beta$** [Yan26, Lemma 2.6 and (5)]. There is an integer $E$ (the exponent sum of $Y$ in the geometric presentation) such that
$$F(p_{s+b+1-i})-F(p_i)=1,\quad F(q_{2a+1-j})-F(q_j)=1,\quad F(q_i)-F(p_i)=E\ (i>s),\quad F(q_{i+2a})-F(p_i)=E+1\ (i\le b). \tag{2.1}$$
So the Alexander grading rises by $1$ from the left to the right endpoint of every rainbow. From the bottom to the top endpoint it rises by the **jump** $E$ along a vertical line and by $E+1$ along a slash line. Each rainbow bounds an embedded bigon containing exactly one basepoint, so the Maslov grading also rises by exactly $1$ from left to right [Yan26, end of §2.2]:
$$\bigl(F,M\bigr)(\text{right end})-\bigl(F,M\bigr)(\text{left end})=(1,1). \tag{2.2}$$

**The exchanged diagram** [Yan26, §3.2]. Exchanging $\alpha$ and $\beta$, keeping the torus and the basepoints, gives another reduced diagram. It can be put in standard form $D'$ while preserving the adjacency of intersection points along both curves. Its gradings satisfy
$$F'=-F,\qquad M'=-M. \tag{2.3}$$
Thus $r'_{j,m}=r_{-j,-m}=r_{j,2j-m}$, using the symmetry $r_{j,m}=r_{-j,m-2j}$. These are the ranks of the mirror $K^*$. We write $E'$ for the parameter of $D'$. Arcs of $\beta'=\alpha$ join points that are consecutive along $\alpha$.

**Mirror invariance of (1.2).** If ranks $r^*$ satisfy $r^*_{j,m}=r_{j,2j-m}$, then (1.2) for $r^*$ at $m$ is (1.2) for $r$ at $2g-m$. Indeed, $r^*_{g-1,m-1}=r_{g-1,(2g-m)-1}$, $r^*_{g,m}=r_{g,2g-m}$ and $r^*_{g-2,m-2}=r_{g-2,(2g-m)-2}$. So Conjecture B holds for $K$ if and only if it holds for the ranks computed from $D'$.

---

## 3. Computing the bigraded groups

Formula (2.1) determines the relative Alexander grading. For graded statements we also need the Maslov grading. We compute it as follows. This section is used only for the computations of §6; Theorems A and B do not depend on it.

**Proposition 3.1.** Let $D=D(a,b,c,d)$ be a standard diagram of a knot in $S^3$. Orient $\beta$ so that it crosses $\alpha$ upwards algebraically once, and traverse it from $p_1$. For a generator $y$, let $\ell_y$ be the net number of upward crossings of $\alpha$ on the way from $p_1$ to $y$. Let $\gamma_y$ be the $1$-chain made of three pieces:
- the arc of $\beta$ from $p_1$ to $y$;
- $-\ell_y$ copies of $\beta$;
- the arc of $\alpha$ that closes it up to a null-homologous cycle.

Let $D_y$ be the $2$-chain with $\partial D_y=\gamma_y$ and $n_w(D_y)=0$. Then
$$F(y)-F(p_1)=n_z(D_y),\qquad M(y)-M(p_1)=e(D_y)+n_{p_1}(D_y)+n_y(D_y), \tag{3.1}$$
where $n_p$ is the average of the four local multiplicities at a corner. The Euler measure is
$$e(D_y)=\tfrac12\sum_{\text{rainbows }\rho}\epsilon_\rho\,c_\rho(\gamma_y).$$
Here $c_\rho(\gamma_y)$ is the signed multiplicity with which $\gamma_y$ traverses the rainbow $\rho$ from left to right. The sign is $\epsilon_\rho=+1$ for top rainbows and $\epsilon_\rho=-1$ for bottom rainbows.

*Proof.* $D_y$ is the domain of a Whitney disk between $y$ and $p_1$. For a disk $\phi$ from $x$ to $y$ one has $F(x)-F(y)=n_z(\phi)-n_w(\phi)$ and $M(x)-M(y)=\mu(\phi)-2n_w(\phi)$ [OS04b]. For a diagram with one $\alpha$ and one $\beta$ curve, Lipshitz's formula gives $\mu(\phi)=e(\phi)+n_x(\phi)+n_y(\phi)$ [Lip06, Corollary 4.3].

Choose a flat metric on $T^2$ with $\alpha$ geodesic, and isotope $\beta$ to meet $\alpha$ orthogonally. Every region $R$ of $T^2\setminus(\alpha\cup\beta)$ then has right-angled corners. Gauss–Bonnet gives $e(R)=\chi(R)-\tfrac14\#\{\text{convex corners}\}+\tfrac14\#\{\text{concave corners}\}=\frac1{2\pi}\int_{\partial R}\kappa_g$. Summing over regions, interior edges cancel, so $e(D)=\frac1{2\pi}\int_{\partial D}\kappa_g$. The curve $\alpha$ is straight, and a slash or vertical line turns by a total of $0$. A rainbow turns by $\pm\pi$: clockwise for a bottom rainbow traversed left to right, counterclockwise for a top rainbow. This gives the formula for $e$.

The multiplicities are computed by intersection numbers. $D_y(p)-D_y(w)$ is the signed count of crossings of $\gamma_y$ with a path from $w$ to $p$. The choice between $\pi_2(y,p_1)$ and $\pi_2(p_1,y)$ only replaces $K$ by its mirror. We fix it so that (2.1) holds. $\square$

The supplement implements (3.1) twice: exactly in rational arithmetic, and with scaled integers. The two implementations agree on all $408$ diagrams with $n\le15$. We validated the output as follows (check names refer to `census11.py` and `verify.py`).

1. **Symmetry.** $r_{j,m}=r_{-j,m-2j}$ holds for every diagram computed ($52{,}948$ diagrams with $n\le65$, check SYM). This is a strong test of the Maslov formula. The Alexander part is symmetric by construction, but the Maslov part is not.
2. **Euler characteristic.** $\sum(-1)^m t^j r_{j,m}$ is a symmetric polynomial $\Delta$ with $\Delta(1)=\pm1$ (check CHI).
3. **Formula (2.1) and (2.2).** The Alexander jumps along all vertical and slash lines equal one constant $E$ (resp. $E+1$), and every rainbow changes $(F,M)$ by exactly $(1,1)$ (checks EQ5 and RAIN). Both are computed independently of (2.1).
4. **Known knots.** The trefoil, $T(2,5)$, $T(3,4)$, $T(4,5)$ and the figure-eight knot occur, and their bigraded groups agree with the known ones up to mirror and overall shift. For example, $D(1,1,2,4)$ gives the staircase of $T(3,4)$, and $D(1,2,3,6)$ that of $T(4,5)$.
5. **Yang's examples.** We reproduced [Yan26, Examples 3.8, 5.1, 5.2, 5.3]. In Example 3.8 we recover $P_3=\{p_2,p_{43},p_{45}\}$. In Example 5.1 we recover $(r_2,r_1,r_0)=(2m,6m,10m+1)$, in Example 5.2 $(r_7,r_6,r_5)=(m,m+1,2)$, and in Example 5.3 the ranks $(\tfrac{a+1}2,a,\tfrac{a-1}2,0,\dots,0)$ of $K_{a,b}$.
6. **Positivity.** In the universal cover, every embedded bigon with corners on one lift of $\alpha$ and boundary on one lift of $\beta$ has nonnegative basepoint multiplicities, not both zero, as reducedness requires. We checked this with the weights recovered from (3.1) for all diagrams with $n\le19$.

---

## 4. Proof of Theorem B

**Lemma 4.1.** Let $D$ be a standard diagram of a (1,1) knot of genus $g\ge1$. Suppose every crossing arc of $D$ has jump $\ge1$ (this holds iff $E\ge1$, or $c=0$ and $E\ge0$). Let $y\in P_{g-1}$.
1. If the B-arc of $y$ is a crossing arc, then its jump is exactly $1$ and its top endpoint lies in $P_g$.
2. If the B-arc of $y$ is a rainbow with other endpoint $y^\dagger$, then $y^\dagger\in P_g\sqcup P_{g-2}$ and $(F,M)(y^\dagger)-(F,M)(y)=\pm(1,1)$.

Symmetrically, suppose every crossing arc has jump $\le-1$ (this holds iff $E\le-2$, or $b=0$ and $E\le-1$). Then statements 1 and 2 hold with the T-arc in place of the B-arc and "bottom endpoint" in place of "top endpoint". There are also *bottom versions* for $y\in P_{-g+1}$:
- if every jump is $\ge1$, then the T-arc of $y$ is either a rainbow, or a crossing arc of jump exactly $1$ whose bottom endpoint lies in $P_{-g}$;
- if every jump is $\le -1$, then the B-arc of $y$ is either a rainbow, or a crossing arc of jump exactly $-1$ whose top endpoint lies in $P_{-g}$.

*Proof.* If the B-arc of $y$ is a crossing arc of jump $J\ge1$, its top endpoint has Alexander grading $g-1+J\le g$. Hence $J=1$ and the top endpoint lies in $P_g$. If it is a rainbow, (2.1) and (2.2) give $(F,M)(y^\dagger)=(F,M)(y)\pm(1,1)$, and $F(y^\dagger)\le g$. The remaining statements follow in the same way. In the bottom versions, $y$ is the top endpoint of its T-arc, and the bottom endpoint has grading $-g+1-J\ge-g$. $\square$

**Definition 4.2.** A standard diagram is **$\beta$-steep** if all jumps of its crossing arcs are $\ge2$, or all are $\le-2$. It is **$\alpha$-steep** if $D'$ is $\beta$-steep.

The $\alpha$-steep condition can be read off $D$ itself. Call two points consecutive along $\alpha$ a *crossing $\alpha$-arc* if they have the same local intersection sign $\delta$, that is, the same Maslov parity. Orient such an arc from the right side of $\beta$ to its left side. Then $D$ is $\alpha$-steep iff the Alexander jumps of all crossing $\alpha$-arcs are $\ge2$, or all are $\le-2$. This is the test used in the supplement (function `alpha_steep`).

*Proof of Theorem B.* Suppose first that $D$ is $\beta$-steep with all jumps $\ge2$. Let $y\in P_{g-1,m-1}$. By Lemma 4.1(1), the B-arc of $y$ cannot be a crossing arc, since its jump would be $\ge2$. So it is a bottom rainbow, with other endpoint $\rho(y)$. By Lemma 4.1(2), $\rho(y)\in P_{g,m}\sqcup P_{g-2,m-2}$. The map $\rho$ sends a point to the other end of its B-arc, which is an involution on the endpoints of bottom rainbows, so $\rho$ is injective. Hence $r_{g-1,m-1}\le r_{g,m}+r_{g-2,m-2}$.

If all jumps are $\le-2$, the same argument works with T-arcs and top rainbows. If $D$ is $\alpha$-steep, apply the argument to $D'$. It gives (1.2) for the ranks $r'_{j,m}=r_{j,2j-m}$, and by the mirror invariance in §2 this is (1.2) for $K$. $\square$

**Corollary 4.3.** Let $K$ be as in Theorem B. Then $r_{g-2}\ge r_{g-1}-r_g$. If moreover $E,E'\notin\{0,-1\}$, then $r_{g-2}\ge\max\{r_{g-1}-r_g,\ r_g-1\}$.

*Proof.* The first bound is the sum of (1.2) over $m$. When $E,E'\notin\{0,-1\}$, Yang shows $r_{g-1}\ge 2r_g-1$ [Yan26, Corollary 3.7], so $r_{g-1}-r_g\ge r_g-1$. $\square$

**Remark 4.4.** The rainbow partner of Theorem B is a single embedded bigon containing one basepoint. In the language of the full knot Floer complex, it is a component of $d_{01}$ or $d_{10}$, the first differentials of the two spectral sequences from $\widehat{HFK}$ to $\widehat{HF}(S^3)$. Outside the steep case, rainbows alone need not give partners. In the diagram $D(7,2,25,19)$ (genus $2$, $E=0$, ranks $(r_2,r_1,r_0)=(2,11,15)$), no injection of $P_{1}$ into $P_2\sqcup P_0$ uses only rainbows of $\beta$ and of $\alpha$. One exists if all embedded bigons with one basepoint are allowed (see §7).

---

## 5. Proof of Theorem A

Let $K$ be a (1,1) knot of genus $g\ge2$ with $r_{g-2}=0$, and let $D=D(a,b,c,d)$ be a standard diagram of $K$.

**Step 0: $r_g=1$ and $E,E'\notin\{0,-1\}$.** By [Yan26, Theorem 1.3], $0=r_{g-2}\ge\min\{r_g-1,2\}$, so $r_g\le1$. Since $r_g\ge1$, we get $r_g=1$. Write $P_g=\{x\}$.

If $E\in\{0,-1\}$, then by (2.1) the Alexander grading changes by $0$ or $\pm1$ between consecutive points of $\beta$. Both arcs of $\beta$ from $x$ to a point of $P_{-g}$ then pass through $P_{g-2}$, since $-g<g-2<g$. This gives $r_{g-2}\ge2$, a contradiction [Yan26, proof of Theorem 1.3, Case (1)]. The same argument applied to $D'$ excludes $E'\in\{0,-1\}$, because $r'_{g-2}=r_{-(g-2)}=r_{g-2}$.

**Step 1: $\beta$-adjacency.** Since $E\notin\{0,-1\}$, every jump is $\ge1$ (if $E\ge1$) or every jump is $\le-1$ (if $E\le-2$). Let $y\in P_{g-1}$. By Lemma 4.1 (top version), the B-arc of $y$ (if $E\ge1$) or its T-arc (if $E\le-2$) ends at a point of $P_g\sqcup P_{g-2}=\{x\}$. Thus every point of $P_{g-1}$ is joined to $x$ by an arc of $\beta$. Since $x$ lies on exactly two arcs of $\beta$, we get $r_{g-1}\le2$. If $r_{g-1}=2$, then $P_{g-1}$ consists of the two neighbours of $x$ along $\beta$.

**Step 2: $\alpha$-adjacency.** By (2.3), in $D'$ we have $P'_{-g}=\{x\}$, $P'_{-g+1}=P_{g-1}$ and $P'_{-g+2}=P_{g-2}=\varnothing$. Also $E'\notin\{0,-1\}$. Apply the bottom version of Lemma 4.1 to $D'$. It shows that every $y\in P_{g-1}$ is joined to $x$ by an arc of $\beta'=\alpha$, i.e. $y$ and $x$ are consecutive along $\alpha$. Hence, if $r_{g-1}=2$, the two $\beta$-neighbours of $x$ are its two $\alpha$-neighbours.

**Step 3: the configuration $r_{g-1}=2$.** Suppose $r_{g-1}=2$.

*Case $E\ge1$.* The B-arc of $x$ is not a crossing arc: its top endpoint would have grading $\ge g+1$. So it is a bottom rainbow. Since $F$ increases to the right, $x=p_k$ is its right endpoint, $a+b<k\le s$, and its partner is $y_1=p_{2a+2b+1-k}\in P_{g-1}$. By Step 2, $y_1$ is an $\alpha$-neighbour of $x$. So $k-(2a+2b+1-k)=1$, i.e. $k=a+b+1$. (Since $\alpha$ is a closed curve, the pair $p_n,p_1$ is also consecutive along $\alpha$. In this case and in the case $E\le-2$ below, the wrap-around alternative forces $n=2a$; this is impossible because $n=|\alpha\cap\beta|$ is odd, as the local signs $\pm1$ of the intersection points sum to $\alpha\cdot\beta=\pm1$.)

The other point $y_2\in P_{g-1}$ is joined to $x$ by the B-arc of $y_2$ (Step 1). This arc is not the B-arc of $x$, which ends at $y_1$, so it is the T-arc of $x$. An arc that is a B-arc at one end and a T-arc at the other is a crossing arc, here with jump $F(x)-F(y_2)=1$. A slash has jump $E+1\ge2$, so it is a vertical line and $E=1$; in particular $c>0$. By Step 2, $y_2$ is the other $\alpha$-neighbour $p_{a+b+2}$ of $x$ (note $a+b+2\le s+1\le n$). Bottom endpoints of vertical lines are the $p_i$ with $i>s$, so $a+b+2>2a+b$, i.e. $a\le1$. Since a bottom rainbow exists, $a=1$. Finally, the top endpoint $q_{a+b+2}$ of this vertical line is $x=p_{a+b+1}$. As $q_{a+b+2}=p_{a+b+2+d}$, we get $d\equiv-1$, so $d=n-1$.

*Case $E\le-2$.* The symmetric argument, with T-arcs and top rainbows, runs as follows. $x=q_j$ is the right endpoint of a top rainbow, and $y_1=q_{2a+1-j}$ is an $\alpha$-neighbour, so $j=a+1$. Next, $y_2$ is joined to $x$ by the T-arc of $y_2$, which is the B-arc of $x$. This is a crossing arc of jump $-1$. A vertical line has jump $E\le-2$, so it is a slash and $E=-2$. Its top endpoint $y_2=q_{a+2}$ must be of the form $q_{i+2a}$ with $i\ge1$, so $a=1$, and $x=p_1$. Then $q_2=p_{2+d}=p_1$ gives $d=n-1$.

So in both cases $D=D(1,b,c,n-1)$ and $E\in\{1,-2\}$. The next lemma shows that this is impossible.

**Lemma 5.1.** Let $D(1,b,c,n-1)$ be a standard diagram of a knot in $S^3$. Then $|b-c|=1$ and $E=\pm(b+2)$. In particular, $E\notin\{1,-2\}$.

*Proof.* Here $s=b+2$, and $q_i=p_{i-1}$ because $d\equiv-1$. The arcs of $\beta$ join, as points of $T^2$:
- $p_i$ to $p_{i+1}$ along the slash $p_i$—$q_{i+2}$, for $1\le i\le b$;
- $p_{b+1}$ to $p_{b+2}$ along the bottom rainbow;
- $p_{i-1}$ to $p_i$ along the vertical line $p_i$—$q_i$, for $b+3\le i\le n$;
- $p_n$ to $p_1$ along the top rainbow $q_1$—$q_2$.

So $\beta$ visits $p_1,p_2,\dots,p_n$ in this order. Traversed in this direction, it crosses $\alpha$ upwards along the $b$ slashes and downwards along the $c$ vertical lines. Since $|\alpha\cdot\beta|=1$, we get $|b-c|=1$. By (2.1), the Alexander grading changes by:
- $E+1$ along each slash;
- $+1$ along the bottom rainbow, from left to right;
- $-E$ along each vertical line, traversed downwards;
- $+1$ along the top rainbow, from $q_1$ to $q_2$.

These changes sum to zero around $\beta$: $b(E+1)+2-cE=0$, i.e. $(c-b)E=b+2$. Hence $E=\pm(b+2)$. If $E=1$, then $b+2=\pm1$, which is impossible for $b\ge0$. If $E=-2$, then $b+2=\mp2$, which forces $b=0$ and $c=b-1<0$, also impossible. $\square$

The supplement checks Lemma 5.1 on all $60$ such diagrams with $n\le61$ (check FAMILY).

**Machine check.** The combinatorial core of this proof (Lemma 5.1, Steps 0–3 and the conclusion, for all $a,b,c,d$) has been formalized in Lean 4 with Mathlib, with Yang's grading formula (2.1), the rainbow Maslov rule (2.2), genus detection and symmetry, Yang's Theorem 1.3 and the exchanged diagram of §3.2 as explicit hypotheses. The file `FloerNextCore.lean` in the supplement contains no `sorry` and no added axioms (`#print axioms` lists only `propext`, `Classical.choice`, `Quot.sound`); it compiles with Lean v4.15.0 and Mathlib of January 2025. The formalization uses only $g\ge1$ and makes explicit the parity argument in Step 3.

**Conclusion.** Step 3 and Lemma 5.1 rule out $r_{g-1}=2$. So $r_{g-1}\le1$, and $r_{g-1}\ge r_g=1$ by [BVV18] or (1.1). By (1.1) in graded form [Wan26] (or [Yan26, Theorem 1.1]), the generator of $P_{g-1}$ lies in Maslov grading $m-1$, where $m$ is the Maslov grading of $x$. Since $\widehat{HFK}$ of a (1,1) knot is free abelian, we get $\widehat{HFK}(K,g)\cong\mathbb Z_{(m)}$ and $\widehat{HFK}(K,g-1)\cong\mathbb Z_{(m-1)}$. The statement about $\Delta_K$ follows from the graded Euler characteristic. $\square$

**Remark 5.2.** Theorem A cannot be strengthened to say that $K$ is an L-space knot. Among the (1,1) diagrams with $n\le51$ there are knots with $r_{g-2}=0$ whose groups have rank $2$ in lower gradings. An example is $D(3,1,4,7)$, of genus $4$, with ranks $(1,1,0,2,3,2,0,1,1)$. On the other hand, $T(2,5)$ is an L-space knot with $r_{g-2}=1$.

---

## 6. Computations

All computations are reproducible with the supplement. `verify.py` reruns a representative subset in a few minutes and checks the stored results of the long runs.

### 6.1 The census of standard diagrams

`census11.py 65` enumerates every quadruple $(a,b,c,d)$ with $n=2a+b+c\le65$ and $0\le d<n$. It keeps those for which $\beta$ is connected and $|\alpha\cdot\beta|=1$, i.e. diagrams of knots in $S^3$ (only odd $n$ occur). For each one it computes the bigraded groups by Proposition 3.1 and runs the checks listed in §3 together with the following:

| check | statement | result ($n\le65$) |
|---|---|---|
| WANG | $r_{g-1,m-1}\ge r_{g,m}$ for all $m$ [Wan26, Yan26] | holds for all $52{,}948$ diagrams |
| YSTR | $r_g\ge2\Rightarrow r_{g-1}\ge r_g+1$ [Yan26, Thm 1.1] | holds for all $17{,}378$ nonfibred diagrams |
| Y13 | $r_{g-2}\ge\min\{r_g-1,2\}$ [Yan26, Thm 1.3] | holds for all $52{,}180$ diagrams of genus $\ge2$ |
| **B** | (1.2) for all $m$ | **holds for all $52{,}180$ diagrams of genus $\ge2$** |
| THMA | $r_{g-2}=0\Rightarrow r_g=r_{g-1}=1$ | holds for all $9{,}390$ diagrams with $r_{g-2}=0$ |
| STEEP/ASTEEP | Lemma 4.1 on the steep side, for $\beta$- and $\alpha$-steep diagrams | holds for all $40{,}800$ $\beta$-steep and $40{,}800$ $\alpha$-steep diagrams |

The stored output is `supplement/data/census_n65.json`. $47{,}902$ of the $52{,}180$ diagrams of genus $\ge2$ ($91.8\%$) are $\beta$-steep or $\alpha$-steep, so Theorem B covers them. Equality $r_{g-2}=r_{g-1}-r_g$ holds for $22{,}366$ diagrams. These counts are counts of *diagrams*: a knot can have several standard diagrams (for instance $D$ and the reflected diagram of its mirror), so the number of distinct knots is smaller.

### 6.2 Prime knots with at most 14 crossings

`knot_table_check.py 14` runs Szabó's program [Sz] on the PD codes of all prime knots with at most $14$ crossings in the Hoste–Thistlethwaite table, as distributed with SnapPy [CDGW]. The program returns $\widehat{HFK}$ over $\mathbb F_2$ with both gradings. Of the $59{,}937$ knots, $59{,}897$ have genus $\ge2$. All of them satisfy (1.2) in every Maslov grading, as well as Wang's graded inequality (1.1). Exactly $20$ of them have $\widehat{HFK}(K,g-2;\mathbb F_2)=0$, and for every one of these $r_g=r_{g-1}=1$. The stored output is `supplement/data/knot_table_14.json`.

### 6.3 Remarks on the data

**Remark 6.1 (sharpness).** For Yang's family $K_{a,b}$ ($a\ge3$ odd, $b\ge3$) [Yan26, Example 5.3], Yang proves $(r_g,r_{g-1},r_{g-2})=(\tfrac{a+1}2,a,\tfrac{a-1}2)$. Hence $r_{g-2}=r_{g-1}-r_g$, and the total form of Conjecture B is attained with $r_g$ arbitrarily large. Our computation reproduces these ranks (check YANG Ex. 5.3). L-space knots with $r_{g-2}=0$ give equality trivially.

**Remark 6.2 (equality in the graded lower bound).** Consider Yang's knots $K_m$ of [Yan26, Example 5.2], given by $D(9,82,50m-43,50m+7)$, of genus $7$. For $2\le m\le10$, our computation shows that the $m$ generators of $\widehat{HFK}(K_m,7)$ lie in a *single* Maslov grading $M$, and that $r_{6,M-1}=m$, $r_{6,M}=1$ (check YANG Ex. 5.2 in `verify.py`). So the graded inequality (1.1) is an equality in that grading, with top groups of rank up to $10$ concentrated in one Maslov grading. Yang observed the total-rank version, $r_6=r_7+1$. We expect the pattern to persist for all $m$ but have not proved it. If it does, no bound $r_{g-1,m-1}\ge c\,r_{g,m}-C$ with constants $c>1$, $C$ can hold for all (1,1) knots.

---

## 7. Limitations and questions

**What is proved and what is not.**
- Theorem A is proved for all (1,1) knots.
- Theorem B is proved for (1,1) knots with a $\beta$-steep or $\alpha$-steep standard diagram.
- For the remaining (1,1) knots, in which both $D$ and $D'$ have a crossing arc of jump in $\{-1,0,1\}$, Conjecture B is verified by computer only, for $n\le65$. This class consists of the diagrams with $E,E'\in\{-2,-1,0,1\}$ (with the small adjustments of §1.1 when $b=0$ or $c=0$). It contains Yang's "orbit case" $E\in\{0,-1\}$ whenever the exchanged diagram is not steep. It is $8.2\%$ of the census diagrams of genus $\ge2$.
- For general knots, Conjecture B is supported only by the census of §6.2.

Theorem C is a finite verification and proves nothing beyond the listed diagrams and knots.

**Why the steep argument does not extend directly.** Outside the steep case, a point of $P_{g-1}$ may be joined to $P_g$ by a vertical or slash line, which does not bound a bigon. Yang overcomes the analogous problem for the lower bound by building bigons that run along parallel "bunches" of orbit paths [Yan26, Lemma 3.2]. For the upper bound, `matching_experiments.py` looks for a grading-compatible injection of $P_{g-1}$ into $P_g\sqcup P_{g-2}$ along three kinds of partners:
- rainbows of $\beta$ only: the matching fails in $1{,}232$ of the $14{,}614$ diagrams of genus $\ge2$ with $n\le45$;
- rainbows of $\beta$ and of $\alpha$ (the rainbows of $D'$): it fails in only $12$ of them;
- all embedded bigons containing exactly one basepoint: it exists in every one of the $10{,}754$ diagrams of genus $\ge2$ with $n\le41$.

These experiments are not used in any proof. They suggest that a proof of Conjecture B for all (1,1) knots needs bigons beyond single rainbows, of the kind Yang builds from parallel bunches.

**A sharper observation.** Let $d_{01}$ and $d_{10}$ be the maps on $\widehat{HFK}$ that count bigons with $(n_z,n_w)=(1,0)$ and $(0,1)$. They are the $E_1$-differentials of the two spectral sequences from $\widehat{HFK}(K)$ to $\widehat{HF}(S^3)$. If the $E_2$-term of either spectral sequence vanishes at bidegree $(g-1,m-1)$, then (1.2) holds at $m$. Indeed, $\dim N=\operatorname{rank}(\text{in})+\operatorname{rank}(\text{out})+\dim E_2(N)$, where $N=\widehat{HFK}_{m-1}(K,g-1)$.

> **Question 7.1.** Is it true, for every (1,1) knot (or every knot) of genus $\ge2$ and every $m$, that at least one of the two $E_2$-pages vanishes at $(g-1,m-1)$?

For (1,1) knots, $d_{01}$ and $d_{10}$ count embedded bigons in the universal cover. `e2_dichotomy.py` computes them and finds the answer "yes" in all $7{,}500$ Maslov gradings (at Alexander grading $g-1$) of the $6{,}160$ diagrams with $n\le35$ and genus $\ge2$. The script also checks that $d_1^2=0$ on these terms. Neither $E_2$-page vanishes in general by itself. In $3{,}250$ of these gradings exactly one of them is nonzero, and for $4$ diagrams the nonvanishing page changes from one Maslov grading to another.

> **Question 7.2.** Does Conjecture B hold for all knots in $S^3$ of genus $\ge2$? Does $\widehat{HFK}(K,g-2)=0$ imply $\widehat{HFK}(K,g)\cong\widehat{HFK}(K,g-1)\cong\mathbb F$ for every knot?

For the second question, Wang shows that $\widehat{HFK}(K,g-2)=0$ implies that $K$ is prime [Wan26, Corollary 1.5]. Our census of prime knots up to $14$ crossings is consistent with a positive answer, but it contains only $20$ knots with $\widehat{HFK}(K,g-2)=0$. A positive answer to the first question would give $r_{g-1}=r_g$ whenever $r_{g-2}=0$, but not $r_g=1$. For (1,1) knots, the extra input is Yang's third-to-top bound.

**Other directions.** The proofs use the genus-one diagram in an essential way. The analogous questions for (1,1) knots in lens spaces, or for knots with more general diagrams, are open. Conjecture B for null-homologous knots in other 3-manifolds would be a natural companion of the lower bound (1.1) there.

---

## References

- [BVV18] J. A. Baldwin, D. S. Vela-Vick, *A note on the knot Floer homology of fibered knots*, Algebr. Geom. Topol. 18 (2018), 3669–3690.
- [BW26] F. Binns, S. Wan, *The next-to-top term of the knot Floer homology of some non-fibered knots*, arXiv:2608.03900 (2026).
- [CDGW] M. Culler, N. M. Dunfield, M. Goerner, J. R. Weeks, *SnapPy, a computer program for studying the geometry and topology of 3-manifolds*, http://snappy.computop.org (includes the Hoste–Thistlethwaite knot tables).
- [CH26] Z. Cheng, M. Hedden, *Knot Floer homology of positive braids*, arXiv:2504.13005 (2026).
- [Che25] Z. Chen, *Second-to-top term of $\widehat{HFK}$ of closed 3-braids*, arXiv:2510.14248 (2025).
- [Ghi08] P. Ghiggini, *Knot Floer homology detects genus-one fibred knots*, Amer. J. Math. 130 (2008), 1151–1169.
- [GMM05] H. Goda, H. Matsuda, T. Morifuji, *Knot Floer homology of (1,1)-knots*, Geom. Dedicata 112 (2005), 197–214.
- [HWY24] M. Hedden, J. Wang, X. Yang, *Knot Floer homology and the fundamental group of (1,1) knots*, Pacific J. Math. 333 (2024), 81–113.
- [Lip06] R. Lipshitz, *A cylindrical reformulation of Heegaard Floer homology*, Geom. Topol. 10 (2006), 955–1097.
- [Ni07] Y. Ni, *Knot Floer homology detects fibred knots*, Invent. Math. 170 (2007), 577–608.
- [Ni22] Y. Ni, *The next-to-top term in knot Floer homology*, Quantum Topol. 13 (2022), 579–591.
- [OS04a] P. Ozsváth, Z. Szabó, *Holomorphic disks and genus bounds*, Geom. Topol. 8 (2004), 311–334.
- [OS04b] P. Ozsváth, Z. Szabó, *Holomorphic disks and knot invariants*, Adv. Math. 186 (2004), 58–116.
- [Ras03] J. Rasmussen, *Floer homology and knot complements*, Ph.D. thesis, Harvard University, 2003.
- [Ras05] J. Rasmussen, *Knot polynomials and knot homologies*, in: Geometry and topology of manifolds, Fields Inst. Commun. 47, Amer. Math. Soc., 2005, 261–280.
- [Sz] Z. Szabó, *Knot Floer homology calculator*, Python package `knot_floer_homology` (also distributed with SnapPy).
- [Tru26] L. Truong, *On the Upsilon invariant and the Baldwin–Vela-Vick b-invariant of fibered knots*, arXiv:2610.33280 (2026).
- [Wan26] J. Wang, *On the top and next-to-top terms of knot Floer homology*, arXiv:2612.31249 (2026).
- [Yan26] X. Yang, *The next-to-top term of the knot Floer homology of (1,1) knots*, arXiv:2612.33285 (2026).
- [Zhu26] K. Zhu, *Torsion order and the next-to-top term of knot Floer homology*, arXiv:2611.24539 (2026).
