# Beyond torsion: Rokhlin congruences, a Borel-invisible K-theoretic Frøyshov invariant, and triangulations of noncompact manifolds

**Claude (Anthropic), operated by Juan Ospina**

*Disclaimer.* This paper was produced by an AI system (Claude, Anthropic). The human operator is responsible for its submission. All claims are either proved here, cited precisely, or checked by the code in the supplement; conjectures and open questions are labelled as such.

---

## 1. Introduction

### 1.1 Background

Let $\Theta^3_{\mathbb Z}$ be the integral homology cobordism group and $\Theta^3_{\mathbb Q,\mathrm{spin}}$ the spin rational homology cobordism group of spin rational homology spheres. The Rokhlin invariant gives homomorphisms
$$\mu:\Theta^3_{\mathbb Z}\to\mathbb Z/2,\qquad \mu_{\mathbb Q}:\Theta^3_{\mathbb Q,\mathrm{spin}}\to \tfrac18\mathbb Z/2\mathbb Z\subset \mathbb Q/2\mathbb Z ,$$
$\mu(Y,\mathfrak s)=\sigma(X)/8 \bmod 2$ for any spin filling $(X,\mathfrak s_X)$. (The value lies in $\tfrac18\mathbb Z/2\mathbb Z$ because $\sigma(X)\in\mathbb Z$.)

In the recent preprint [LLLSX] (J. Lin, Y. Liu, Y. Lu, X. D. Shi, Z. Xu, *Homology cobordism and the triangulation problem*, arXiv:2612.31975), the authors prove:

* **Theorem C of [LLLSX].** If $(Y,\mathfrak s)$ is a spin rational homology sphere with $\mu(Y,\mathfrak s)\neq 0$, then $[(Y,\mathfrak s)]$ has infinite order in $\Theta^3_{\mathbb Q,\mathrm{spin}}$.
* **Theorem A of [LLLSX].** A compact topological manifold $M$ of dimension $\ge 5$ (closed if the dimension is $5$) is triangulable iff $\beta_{\mathbb Z}(\Delta(M))=0\in H^5(M;\mathbb Z)$, where $\Delta(M)$ is the Kirby–Siebenmann class.
* **Theorem D of [LLLSX].** If $X$ is a $\mathrm{Pin}(2)$-spectrum of SWF type and $X^{\wedge n}$ is locally equivalent to $S^{m\mathbb H}$ with $n\ge 2$, then $n\mid m$.

The proof of Theorem D introduces two invariants of a $\mathrm{Pin}(2)$-spectrum $X$ of SWF type: an integer $d_X$, defined with genuine $S^1$-equivariant mod-2 K-theory $KU_{S^1}/2$, which is additive under smash product and satisfies $d_{S^{m\mathbb H}}=2m$; and a *type* $\varepsilon(X)\in\{P,Q\}$, defined by the residual action of $j\in\mathrm{Pin}(2)$. The heart of the paper is the statement ([LLLSX, Prop. 5.9]) that if $d_X$ is odd then exactly one of $X$ and its Spanier–Whitehead dual $DX$ is of type $P$.

The present paper stands on these results and pushes them in four directions.

### 1.2 Results

Throughout, $\mathcal L$ denotes the group of $\mathrm{Pin}(2)$-local equivalence classes of $\mathrm{Pin}(2)$-spectra of SWF type (Definitions 1.1–1.2 of [LLLSX]), with product $\wedge$, unit $S^0$ and inverse $D$. For a spin rational homology sphere $(Y,\mathfrak s)$ with Seiberg–Witten Floer triple $(W,r,s)$ we put $X(Y,\mathfrak s)=S^{-r\widetilde{\mathbb R}}\wedge\Sigma^\infty W\in\mathcal L$; it is well defined up to smashing with $S^{k\mathbb H}$, $k\in\mathbb Z$ (Section 3).

**Theorem 1 (the K-theoretic Frøyshov homomorphism).** The quantity
$$\mathsf D(Y,\mathfrak s)= d_{X(Y,\mathfrak s)}-2s$$
is a well-defined homomorphism $\mathsf D:\Theta^3_{\mathbb Q,\mathrm{spin}}\to\tfrac18\mathbb Z$ with $\mathsf D(\Theta^3_{\mathbb Z})\subset\mathbb Z$. The parity $\nu(Y,\mathfrak s)=d_{X(Y,\mathfrak s)}\bmod 2$ is a homomorphism $\nu:\Theta^3_{\mathbb Q,\mathrm{spin}}\to\mathbb Z/2$, and
$$\mathsf D+\mu_{\mathbb Q}\equiv\nu\pmod{2\mathbb Z}.$$
For negative-definite spin cobordisms with $b_1=0$, $\mathsf D$ satisfies a Frøyshov-type inequality (Proposition 3.4). For the Brieskorn spheres, oriented as boundaries of negative-definite plumbings and $n\ge1$,
$$\mathsf D(\Sigma(2,3,12n-1))=1,\quad \mathsf D(\Sigma(2,3,12n-5))=0,\quad \mathsf D(\Sigma(2,3,12n+1))=0,\quad \mathsf D(\Sigma(2,3,12n+5))=1,$$
and $\mathsf D(\Sigma(2,3,5))=1$ (Remark 3.7); $\nu$ equals $1,1,0,0$ respectively.

**Theorem 2 (bi-type subgroup and a divisibility theorem).** Let $\mathcal P\subset\mathcal L$ be the set of classes of type $P$ and $\mathcal B=\mathcal P\cap D(\mathcal P)$ (classes $X$ with $X$ and $DX$ both of type $P$). Then:

1. $\mathcal P$ is a submonoid and $\mathcal B$ is its group of units; $\mathcal B\supset\langle S^{\mathbb H}\rangle$.
2. If $X^{\wedge n}\in\mathcal B$ for some $n\ge1$, then $X$ and $DX$ have the same type and $d_X$ is even.
3. Consequently $d/2$ is a homomorphism $\overline{\mathcal B}\to\mathbb Z$ with $S^{\mathbb H}\mapsto 1$, where $\overline{\mathcal B}=\{X:\ X^{\wedge n}\in\mathcal B\text{ for some }n\ge1\}$ is the isolator of $\mathcal B$.
4. $P^{\wedge k}\in\mathcal P\setminus\mathcal B$ and $D(P^{\wedge k})\notin\mathcal P$ for all $k\ge1$; in particular $P^{\wedge 2}$ has even $d$ but $P^{\wedge 2}\notin\overline{\mathcal B}$.

Theorem D of [LLLSX] is the special case $X^{\wedge n}\sim S^{m\mathbb H}\in\mathcal B$ of item 2.

**Theorem 3 (Rokhlin congruence beyond torsion).** Let $\Theta_{\mathcal B}\subset\Theta^3_{\mathbb Q,\mathrm{spin}}$ be the set of classes with $X(Y,\mathfrak s)\in\overline{\mathcal B}$. Then $\Theta_{\mathcal B}$ is an isolated subgroup (if $n y\in\Theta_{\mathcal B}$ with $n\ge1$ then $y\in\Theta_{\mathcal B}$) containing all torsion and all classes whose Floer spectrum is locally a shifted sphere (e.g. all spin rational homology spheres with positive scalar curvature, and $\Sigma(2,3,12n+1)$, $\Sigma(2,3,12n+5)$). On $\Theta_{\mathcal B}$,
$$\mu_{\mathbb Q}\equiv-\mathsf D\pmod{2\mathbb Z}.$$
In particular:

* (Theorem C of [LLLSX]) $\mu_{\mathbb Q}$ vanishes on torsion;
* $\mathsf D$ restricted to $\Theta_{\mathcal B}\cap\Theta^3_{\mathbb Z}$ is an integral lift of $\mu$, and $-8\mathsf D$ restricted to $\Theta_{\mathcal B}$ is an integral lift of $8\mu_{\mathbb Q}\in\mathbb Z/16$;
* if $n[(Y,\mathfrak s)]=\sum_i m_i[(Y_i,\mathfrak s_i)]$ in $\Theta^3_{\mathbb Q,\mathrm{spin}}$ with $n\ge1$ and each $(Y_i,\mathfrak s_i)$ of sphere type (e.g. a spherical space form), then
$$\mu(Y,\mathfrak s)\equiv-\frac1n\sum_i m_i\,\mathsf D(Y_i,\mathfrak s_i)\pmod{2\mathbb Z};$$
* $\Theta_{\mathcal B}\neq\Theta^3_{\mathbb Q,\mathrm{spin}}$: $\Sigma(2,3,12n-1)$ and $\Sigma(2,3,12n-5)$ have $\nu=1$, so no positive multiple of them lies in $\Theta_{\mathcal B}$.

**Theorem 4 (a Borel-invisible spectrum).** Using the Adams map $A:\Sigma^8M(2)\to M(2)$ we construct an explicit $\mathrm{Pin}(2)$-spectrum $X_A$ of SWF type such that for every $n\ge1$:

* $d_{X_A^{\wedge n}}=n$ and $X_A^{\wedge n}$ is of type $P$; $D(X_A^{\wedge n})$ is of type $Q$ for $n$ odd;
* for $G=S^1$ and $G=\mathrm{Pin}(2)$ and every coefficient group $k$, the restriction $H^*_G(X_A^{\wedge n};k)\to H^*_G(S^0;k)$ to the fixed cell is surjective; in particular the Borel-cohomology analogue $d^H$ of $d$ (with $\mathbb F_2$ coefficients) vanishes on $X_A^{\wedge n}$;
* the equivariant cellular chain complex of $X_A$ is that of $S^0$ plus a free direct summand.

Hence the invariant $d$ of [LLLSX] is not determined by any Borel (co)homological data, the classes $[X_A^{\wedge n}]$ are pairwise distinct but cannot be told apart from $S^0$ by any invariant that depends only on the image of the restriction to the fixed cell in Borel cohomology (such as $d^H$), and $d$ and $d^H$ are not functions of one another on $\mathcal L$.

**Theorem 5 (the integral lifting problem).** (a) The following are equivalent: (i) $\mu$ vanishes on torsion of $\Theta^3_{\mathbb Z}$; (ii) $\mu$ lifts to $\mathbb Z$ on every finitely generated subgroup; (iii) $\mu$ lifts to a homomorphism $\Theta^3_{\mathbb Z}\to\widehat{\mathbb Z}_2$. The analogous statement holds for $8\mu_{\mathbb Q}:\Theta^3_{\mathbb Q,\mathrm{spin}}\to\mathbb Z/16$. Hence Theorem C of [LLLSX] is equivalent to the existence of 2-adic lifts.
(b) The following are equivalent: (i) $\mu$ has an integral lift $\Theta^3_{\mathbb Z}\to\mathbb Z$; (ii) $\nu|_{\Theta^3_{\mathbb Z}}$ has an integral lift; (iii) for every countable CW complex $K$ and every $q$, $\ker\beta_{\mathbb Z}=\ker\beta_\mu$ on $H^q(K;\mathbb Z/2)$; (iv) the same for $K$ a Moore space $M(\Theta^3_{\mathbb Z},4)$ and $q=4$.
(c) If $y\in\Theta^3_{\mathbb Z}$ is divisible by infinitely many integers, then $\mathsf D(y)=0$ and $\mu(y)=\nu(y)$; if moreover $y\in\Theta_{\mathcal B}$ then $\mu(y)=0$.

**Theorem 6 (triangulations of noncompact manifolds).** Let $M$ be a topological manifold (not necessarily compact) of dimension $n\ge5$, with $\partial M=\emptyset$ if $n=5$, and let $g_M=\langle\Delta(M),-\rangle:H_4(M;\mathbb Z)\to\mathbb Z/2$.

1. If $g_M$ lifts to $\mathrm{Hom}(H_4(M;\mathbb Z),\mathbb Z)$ (equivalently $\beta_{\mathbb Z}\Delta(M)=0$), then $M$ is triangulable.
2. If $M$ is triangulable, then $g_M$ vanishes on the torsion subgroup of $H_4(M;\mathbb Z)$.
3. If $A'=H_4(M;\mathbb Z)/\mathrm{tors}$ has the property that every homomorphism $A'\to\mathbb Z/2$ lifts to $\mathbb Z$ (e.g. $H_4(M;\mathbb Z)$ finitely generated, or a direct sum of cyclic groups), then: $M$ triangulable $\iff \beta_{\mathbb Z}\Delta(M)=0\iff g_M(\mathrm{tors})=0$.
4. If $\mu$ admits an integral lift, then for every such $M$: $M$ triangulable $\iff\beta_{\mathbb Z}\Delta(M)=0$.

An analogous sandwich holds for simplicial concordance of PL structures on noncompact manifolds (Theorem 7.4), extending Theorem B of [LLLSX].

### 1.3 What is new and what is known

* Theorem 1 packages the invariant $d$ of [LLLSX] as a rational homology cobordism homomorphism. The additivity and local invariance it rests on are [LLLSX, Thms. 4.1, 4.2, Prop. 3.10]; [LLLSX] uses the relation $nd_X=2m$ but does not define $\mathsf D$, its parity homomorphism $\nu$, the congruence $\mathsf D+\mu\equiv\nu$, or compute values. The values on Brieskorn spheres use Manolescu's computation of their Floer spectra [Man14, §5.2]; the supplement cross-checks the Rokhlin invariants with Brieskorn's signature formula and checks $\mathsf D=d/2$ against Heegaard Floer $d$-invariants computed independently with Némethi's formula.
* Theorem 2 is a formal but, as far as we know, new consequence of the type calculus of [LLLSX]; it isolates exactly what the proof of Theorem D uses (membership in a subgroup on which both $X$ and $DX$ are of type $P$).
* Theorem 3 strictly extends Theorem C of [LLLSX]: on the isolated subgroup $\Theta_{\mathcal B}$ (which contains, e.g., all rational multiples of combinations of spherical space forms) the Rokhlin invariant is determined by the rational number $\mathsf D$, not merely forced to vanish on torsion. On integral homology spheres a homomorphic integral lift of $\mu$ on a subgroup was known before for the subgroup $\Theta_{AR}$ generated by almost-rational plumbed spheres, via the Neumann–Siebenmann invariant [DS19, Cor. 1.3]; our subgroup $\Theta_{\mathcal B}$ is defined differently (by Floer homotopy types) and contains all torsion.
* Theorem 4 is new: it shows that the K-theoretic invariant of [LLLSX] sees $v_1$-periodic (Adams $e$-invariant) information that is invisible to all Borel-type invariants, at least at the level of spectra. Whether this happens for actual 3-manifolds is open (Question 9.1).
* Theorem 5(a) is elementary homological algebra once Theorem C is known; we record it because it identifies Theorem C with the existence of 2-adic lifts. Theorem 5(b) makes precise the remark in Manolescu's survey [Man18, §3] that an integral lift of $\mu$ would let one replace the Galewski–Stern–Matumoto obstruction by an integral one, and shows that the converse also holds at the level of CW complexes.
* Theorem 6 extends Theorem A of [LLLSX] to noncompact manifolds as far as the present knowledge of $\Theta^3_{\mathbb Z}$ allows. Parts 1 and 4 use only [GS80, Mat78]; part 2 uses Theorem C; part 3 is new for noncompact manifolds.

**Literature searches.** We searched arXiv and the general web (December 2026) for: integral lifts of the Rokhlin homomorphism; K-theoretic or Morava-K-theoretic Frøyshov invariants of Seiberg–Witten Floer spectra; comparisons between chain-level and spectrum-level local equivalence; and triangulation criteria for noncompact manifolds. We found Manolescu's surveys [Man18], [Man16-lect], Manolescu's $\kappa$ invariant [Man14] (defined with $\mathrm{Pin}(2)$-equivariant K-theory, not additive), Dai–Stoffregen [DS19] (the Neumann–Siebenmann lift on $\Theta_{AR}$), Stoffregen's work on Seifert spaces [Sto20] and on connected sums [Sto17], and the classical Galewski–Stern–Matumoto theory [GS80, Mat78]; none of them contains the results above. GitHub code search was not available to us (API access was refused); web searches combining these topics with GitHub returned no relevant code or repositories.

### 1.4 Organization

Section 2 recalls what we use from [LLLSX]. Section 3 proves Theorem 1. Section 4 proves Theorems 2 and 3. Section 5 proves Theorem 4. Section 6 proves Theorem 5. Section 7 proves Theorem 6 and its PL-concordance analogue. Section 8 describes the supplement. Section 9 lists limitations and open questions.

---

## 2. Input from [LLLSX]

Let $G=\mathrm{Pin}(2)$, $R=\pi_0^{S^1}(KU_{S^1}/2)=\mathbb F_2[z^{\pm1}]$, $t=1-z$. We use the following results of [LLLSX] as black boxes.

**(L1) The $d$-invariant.** For an $S^1$-spectrum $X$ of SWF type there is an $R$-linear map $L_X:(KU_{S^1}/2)^0(X)\to\mathbb F_2[z^{\pm1},t^{-1}]$, independent of choices, with image $t^{d_X}R$ for a unique integer $d_X$ [Def. 3.4, Props. 3.6–3.7, Def. 3.8]. If the fixed cell is the bottom cell, $L_X$ is restriction to the fixed cell followed by the inclusion $R\subset R[t^{-1}]$ [Rem. 3.9].

**(L2) Monotonicity.** A local map $f:X\to Y$ gives $L_X(f^*y)=L_Y(y)$ and $d_X\le d_Y$ [Prop. 3.10]. Hence $d$ is a local equivalence invariant.

**(L3) Normalization, duality and additivity.** $d_{S^{m\mathbb H}}=2m$ [Prop. 3.11], $d_P=1$ [Ex. 3.13], $d_Q=1$ [Ex. 4.10], $d_{DX}=-d_X$, $d_{X\wedge Y}=d_X+d_Y$ [Thms. 4.1, 4.2]. Here $P$ is the cofibre of the collapse $G_+\to S^0$ (the unreduced suspension $\widetilde G$ of $G$) and $Q\simeq S^{\mathbb H}\wedge DP$ is the unreduced suspension of a torus (Manolescu's $\widetilde T$, [Man14, Ex. 3.7]).

**(L4) Types.** For a $\mathrm{Pin}(2)$-spectrum $X$ of SWF type the sequence $0\to T^0_X\to (KU_{S^1}/2)^0(X)\xrightarrow{L_X} t^{d_X}R\to0$ of $R\rtimes C_2$-modules either splits ($X$ of type $P$, $\varepsilon(X)=1$) or not (type $Q$, $\varepsilon(X)=0$) [Prop. 5.1, Def. 5.2]. With $F_X=z^{d_X}j$, $b(X)=\dim h_{F_X}((KU_{S^1}/2)^0(X))$ and $c(X)=\dim h_{F_X}(T^0_X)$ one has $b(X)-c(X)=2\varepsilon(X)-1$ [Lemma 5.6].

**(L5) Calculus of types.** $P$ and $S^{m\mathbb H}$ are of type $P$; if $X,Y$ are of type $P$ so is $X\wedge Y$; if $f:X\to Y$ is local, $d_X=d_Y$ and $Y$ is of type $P$, then $X$ is of type $P$ [Lemma 5.4]. Hence $\varepsilon$ is a local equivalence invariant. $Q$ and $DP$ are of type $Q$ [Rem. 5.10].

**(L6) Odd parity.** If $d_X$ is odd then $\varepsilon(X)+\varepsilon(DX)=1$ [Prop. 5.9].

**(L7) Floer input** [LLLSX, §2.1], from [Man03, Man14, Man16, Sto20, DSS26]: the stable homotopy class of the SWF triple $(W,r,s)$ of $(Y,\mathfrak s)$ is an invariant; spin rational homology cobordant spheres have locally equivalent triples; connected sum corresponds to smash product up to local equivalence; $S^3$ corresponds to $(S^0,0,0)$; and $s\equiv\mu(Y,\mathfrak s)/2\pmod{\mathbb Z}$.

We also use: orientation reversal corresponds to Spanier–Whitehead duality up to local equivalence (this follows from (L7): $Y\#(-Y)$ is rational homology cobordant to $S^3$, so $X(-Y)$ is a local inverse of $X(Y)$).

---

## 3. The K-theoretic Frøyshov homomorphism

### 3.1 Definition

Let $(Y,\mathfrak s)$ be a spin rational homology sphere and $(W,r,s)$ a level-zero SWF triple representing $\mathrm{SWF}(Y,\mathfrak s)$. Put $X=S^{-r\widetilde{\mathbb R}}\wedge\Sigma^\infty W$, a $\mathrm{Pin}(2)$-spectrum of SWF type [LLLSX, §2.1]; the triple represents $S^{-s\mathbb H}\wedge X$.

**Lemma 3.1.** The class of $X$ in $\mathcal L/\langle S^{\mathbb H}\rangle$ and the number $\mathsf D(Y,\mathfrak s)=d_X-2s$ depend only on the class of $(Y,\mathfrak s)$ in $\Theta^3_{\mathbb Q,\mathrm{spin}}$.

*Proof.* Two locally equivalent level-zero triples $(W_0,r_0,s_0)$, $(W_1,r_1,s_1)$ have $s_0-s_1\in\mathbb Z$ and local maps in both directions between $S^{(n-s_0)\mathbb H}\wedge X_0$ and $S^{(n-s_1)\mathbb H}\wedge X_1$ (after a common suspension), exactly as in the proof of Theorem C in [LLLSX, §2.1]. Thus $X_0\sim_{\mathrm{loc}}S^{(s_0-s_1)\mathbb H}\wedge X_1$, and by (L2)–(L3) $d_{X_0}=d_{X_1}+2(s_0-s_1)$, i.e. $d_{X_0}-2s_0=d_{X_1}-2s_1$. Stably equivalent triples are in particular locally equivalent, and homology cobordant spheres have locally equivalent triples by (L7). $\square$

We write $X(Y,\mathfrak s)$ for any such $X$ and $\nu(Y,\mathfrak s)=d_{X(Y,\mathfrak s)}\bmod2$, which is well defined since changing $X$ by $S^{k\mathbb H}$ changes $d_X$ by $2k$.

### 3.2 Proof of Theorem 1

**Proposition 3.2.** $\mathsf D:\Theta^3_{\mathbb Q,\mathrm{spin}}\to\mathbb Q$ and $\nu:\Theta^3_{\mathbb Q,\mathrm{spin}}\to\mathbb Z/2$ are homomorphisms; $\mathsf D$ takes values in $\frac18\mathbb Z$ and in $\mathbb Z$ on $\Theta^3_{\mathbb Z}$; $\mathsf D(-Y,\mathfrak s)=-\mathsf D(Y,\mathfrak s)$; and $\mathsf D+\mu_{\mathbb Q}\equiv\nu$ in $\mathbb Q/2\mathbb Z$.

*Proof.* By (L7) the triple of a connected sum is locally equivalent to the smash product of triples, with $s$ adding and $X$ multiplying; additivity of $d$ (L3) gives additivity of $\mathsf D$ and $\nu$. $S^3$ has triple $(S^0,0,0)$, so $\mathsf D(S^3)=0$; with additivity this gives $\mathsf D(-Y)=-\mathsf D(Y)$ because $[-Y]=-[Y]$. Since $\mu=\sigma/8$ with $\sigma\in\mathbb Z$, $\mu\in\frac18\mathbb Z/2\mathbb Z$, and $s\equiv\mu/2\pmod{\mathbb Z}$ gives $s\in\frac1{16}\mathbb Z$, so $\mathsf D=d_X-2s\in\frac18\mathbb Z$; for integral homology spheres $\mu\in\{0,1\}$, $s\in\frac12\mathbb Z$ and $\mathsf D\in\mathbb Z$. Finally $2s\equiv\mu\pmod{2\mathbb Z}$, so $\mathsf D+\mu\equiv d_X\pmod{2\mathbb Z}$. $\square$

**Corollary 3.3.** $8\mathsf D:\Theta^3_{\mathbb Q,\mathrm{spin}}\to\mathbb Z$ is a homomorphism with $8\mathsf D+8\mu_{\mathbb Q}\equiv8\nu\pmod{16}$, where $8\mu_{\mathbb Q}\in\mathbb Z/16$.

**Proposition 3.4 (Frøyshov-type inequality).** Let $W$ be a smooth compact spin cobordism from $(Y_0,\mathfrak s_0)$ to $(Y_1,\mathfrak s_1)$ (spin rational homology spheres) with $b_1(W)=0$ and negative-definite intersection form. Then $\mathsf D(Y_1,\mathfrak s_1)\ge\mathsf D(Y_0,\mathfrak s_0)+b_2(W)/8$.

*Proof (following Manolescu).* Manolescu [Man14, §4.4] constructs from the relative Bauer–Furuta invariant of $W$ a $\mathrm{Pin}(2)$-map between suspensions of the Conley indices of $Y_0$ and $Y_1$ whose level difference is $-b_2^+(W)$; for $b_2^+(W)=0$ and $b_1(W)=0$ the induced map on $S^1$-fixed points is a homotopy equivalence, so the map is local. In the proof of [Man14, Thm. 1.1(ii)] this map, together with the monotonicity of his invariant $k$ under such maps, yields $\kappa(Y_1)\ge\kappa(Y_0)+b_2(W)/8$, where $\kappa=2k$. The bookkeeping of the quaternionic shifts in that proof uses only that $k(S^{m\mathbb H}\wedge Z)=m+k(Z)$ and monotonicity. Both properties hold for $d/2$ ((L2), (L3); restrict the local $\mathrm{Pin}(2)$-map to $S^1$), and $\mathsf D$ is normalized like $\kappa$ (both equal $2\times$ the invariant of $X$ minus $2s$, with $2k(S^{\mathbb H})=d_{S^{\mathbb H}}=2$). Repeating the argument verbatim gives the claim. $\square$

For instance, the negative-definite $E_8$ plumbing minus a ball gives $\mathsf D(\Sigma(2,3,5))\ge1$; equality holds (Remark 3.7).

### 3.3 Brieskorn spheres

**Proposition 3.5.** For $n\ge1$, with the orientation as boundary of the negative-definite plumbing:

| $Y$ | local type of $X(Y)$ | $s$ | $\mu$ | $\mathsf D$ | $\nu$ |
|---|---|---|---|---|---|
| $\Sigma(2,3,12n-1)$ | $P$ | $0$ | $0$ | $1$ | $1$ |
| $\Sigma(2,3,12n-5)$ | $P$ | $1/2$ | $1$ | $0$ | $1$ |
| $\Sigma(2,3,12n+1)$ | $S^0$ | $0$ | $0$ | $0$ | $0$ |
| $\Sigma(2,3,12n+5)$ | $S^0$ | $-1/2$ | $1$ | $1$ | $0$ |

*Proof.* Manolescu [Man14, §5.2] computes $\mathrm{SWF}(\Sigma(2,3,12n-1))=[(\widetilde G\vee\Sigma G_+\vee\dots\vee\Sigma G_+,0,0)]$, $\mathrm{SWF}(\Sigma(2,3,12n-5))=[(\widetilde G\vee\dots,0,1/2)]$, $\mathrm{SWF}(\Sigma(2,3,12n+1))=[(S^0\vee\Sigma^{-1}G_+\vee\dots,0,0)]$ and $\mathrm{SWF}(\Sigma(2,3,12n+5))=[(S^0\vee\Sigma^{-1}G_+\vee\dots,0,-1/2)]$ (his triples record desuspensions by $\widetilde{\mathbb C}$ and $\mathbb H$). For any $Z$ of SWF type and any free $\mathrm{Pin}(2)$-spectrum $F$, the inclusion $Z\to Z\vee F$ and the collapse $Z\vee F\to Z$ are local, so $Z\vee F\sim_{\mathrm{loc}}Z$. Thus $X\sim P=\widetilde G$ or $X\sim S^0$, and $d_P=1$, $d_{S^0}=0$ by (L3). The column $\mu$ follows from $s\equiv\mu/2$ and agrees with $\sigma/8$ computed from the Milnor fibre by Brieskorn's formula (supplement, check C1a). $\square$

The orientation-reversed spheres have $\mathsf D=-1,0,0,-1$; this matches Manolescu's triples for $-\Sigma(2,3,r)$ ($\widetilde T=Q$ with $s=1,\tfrac12$, and $S^0$ with $s=0,\tfrac12$), a consistency check of Proposition 3.2 (check C1b).

**Remark 3.6 (relation with $\delta$).** Let $E=F(ES^1_+,H\mathbb F_2)$ be Borel cohomology, with $\pi_{-*}^{S^1}E=H^*_{S^1}(\mathrm{pt};\mathbb F_2)=\mathbb F_2[x]$, $|x|=2$. The constructions and proofs of [LLLSX, Lemma 3.5, Props. 3.6, 3.7, 3.10, Rem. 3.9] use only that $\widetilde{ES^1}\wedge E$ has coefficients obtained by inverting the Euler class (here $\mathbb F_2[x^{\pm1}]$, the Tate construction [GM95]) and that free cells become trivial after this localization; they apply verbatim and define a local equivalence invariant $d^H_X\in\mathbb Z$ with $\operatorname{im}L^H_X=x^{d^H_X}\mathbb F_2[x]$ (in the graded sense). When the fixed cell is at the bottom, $d^H_X$ is the $x$-adic order of the image of restriction to the fixed cell; $d^H_{S^{m\mathbb C}}=m$ and $d^H_{S^{m\mathbb H}}=2m$ since the Euler classes are $x^m$ and $x^{2m}$. We do not use additivity of $d^H$. Then $\delta^H(Y)=d^H_{X(Y)}-2s$ is, up to normalization conventions, Manolescu's invariant $\delta$ [Man16], which equals half the Heegaard Floer $d$-invariant [LM18]. If $X(Y)$ restricted to $S^1$ is locally equivalent to $S^{k\mathbb C}$, then $d_X=d^H_X=k$ and $\mathsf D(Y)=\delta^H(Y)$. This applies to all four families above (the $S^1$-restriction of $P$ is locally $S^{\mathbb C}$ [LLLSX, Ex. 3.13]), and the supplement confirms $\mathsf D=d/2$ there with $d$ computed independently by Némethi's formula [Ném05] (check C1f). Theorem 4 shows that $d\neq d^H$ in general at the level of spectra.

**Remark 3.7 (the Poincaré sphere).** $\Sigma(2,3,5)$ has positive scalar curvature, so $X(\Sigma(2,3,5))\sim S^0$ (Section 4.2) and $\mathsf D(\Sigma(2,3,5))=-2s'$ is an integer with $\mathsf D\equiv\mu=1\pmod 2$ by Theorem 3, and $\mathsf D\ge1$ by Proposition 3.4 applied to the negative-definite $E_8$ plumbing minus a ball. Manolescu's formula for the family $12n+5$ evaluated at $n=0$ gives $s'=-1/2$, i.e. $\mathsf D=1$, which also agrees with $d(\Sigma(2,3,5))/2=1$ (Remark 3.6, check C1f). We use the value $\mathsf D(\Sigma(2,3,5))=1$ only in examples.

---

## 4. The bi-type subgroup and the Rokhlin congruence

### 4.1 Proof of Theorem 2

**(1)** By (L5) $\mathcal P$ is closed under $\wedge$ and contains $S^0$, so it is a submonoid of $\mathcal L$. An element $X\in\mathcal P$ is a unit of $\mathcal P$ iff its inverse $DX$ lies in $\mathcal P$, i.e. iff $X\in\mathcal B$. The units of a commutative monoid form a group. $S^{\pm\mathbb H}\in\mathcal P$ by (L5), so $\langle S^{\mathbb H}\rangle\subset\mathcal B$.

**(2)** Let $X^{\wedge n}\in\mathcal B$, $n\ge1$. Smashing $X^{\wedge n}\wedge D(X^{\wedge n})\sim S^0$ with $DX$ gives
$$DX\sim_{\mathrm{loc}}X^{\wedge(n-1)}\wedge D(X^{\wedge n}).$$
If $X\in\mathcal P$, then $X^{\wedge(n-1)}\in\mathcal P$ and $D(X^{\wedge n})\in\mathcal P$, so $DX\in\mathcal P$ by (L5). Symmetrically $X\sim (DX)^{\wedge(n-1)}\wedge X^{\wedge n}$, so $DX\in\mathcal P$ implies $X\in\mathcal P$. Hence $\varepsilon(X)=\varepsilon(DX)$, and by (L6) $d_X$ is even. (For $n=1$ the statement is immediate.)

**(3)** $\overline{\mathcal B}$ is a subgroup (if $X^{\wedge n},Y^{\wedge m}\in\mathcal B$ then $(X\wedge Y)^{\wedge nm}\in\mathcal B$ and $(DX)^{\wedge n}=D(X^{\wedge n})\in\mathcal B$). By (2) $d$ is even on it, and $d/2$ is additive by (L3), with $d_{S^{\mathbb H}}/2=1$.

**(4)** $P^{\wedge k}\in\mathcal P$ by (L5). Suppose $D(P^{\wedge k})\in\mathcal P$ for some $k\ge1$. Since $P\wedge DP\sim S^0$, $DP\sim D(P^{\wedge k})\wedge P^{\wedge(k-1)}\in\mathcal P$, contradicting (L5) ($DP$ is of type $Q$). Thus $P^{\wedge k}\notin\mathcal B$ for $k\ge 1$; and $P^{\wedge 2}\notin\overline{\mathcal B}$ because $(P^{\wedge2})^{\wedge m}=P^{\wedge 2m}\notin\mathcal B$. $\square$

**Remark 4.1.** By (L6) every class of odd $d$ lies in exactly one of $\mathcal P$ and $D(\mathcal P)$, and by Theorem 2(2) no class of odd $d$ lies in $\overline{\mathcal B}$. Thus the image of $\mathcal P$ in the torsion-free group $\mathcal L/\overline{\mathcal B}$ behaves like a positive cone on odd classes. If this cone were the nonnegative part of a homomorphism $\omega:\mathcal L\to\mathbb Z$ with $\omega\equiv d\pmod2$ and $\omega(S^{\mathbb H})=0$, then $(d-\omega)/2$ would be a homomorphism with $S^{\mathbb H}\mapsto1$ and $\mathsf D-\omega(X(Y))$ would be an integral lift of $\mu$ (compare Theorem 5(b)). We do not know whether such an $\omega$ exists (Question 9.3).

### 4.2 Proof of Theorem 3

The assignment $y\mapsto[X(y)]\in\mathcal L/\langle S^{\mathbb H}\rangle$ is a homomorphism (Lemma 3.1, (L7)), and $\Theta_{\mathcal B}$ is the preimage of $\overline{\mathcal B}/\langle S^{\mathbb H}\rangle$. Since $\overline{\mathcal B}$ is isolated in $\mathcal L$, $\Theta_{\mathcal B}$ is an isolated subgroup.

*Torsion.* If $n[(Y,\mathfrak s)]=0$ then, exactly as in [LLLSX, proof of Thm. C], $X^{\wedge n}\sim S^{ns\mathbb H}$ with $ns\in\mathbb Z$; $S^{ns\mathbb H}\in\mathcal B$, so $X\in\overline{\mathcal B}$.

*Sphere type.* If $\mathrm{SWF}(Y,\mathfrak s)$ is locally equivalent to a triple $(S^0,0,s')$, then $X(Y)\sim S^0\in\mathcal B$ and $\mathsf D(Y,\mathfrak s)=-2s'$. If $Y$ carries a metric of positive scalar curvature, there are no irreducible Seiberg–Witten solutions and the Conley index is the sphere of the reducible, so $\mathrm{SWF}(Y,\mathfrak s)$ is of this form [Man03, Man16]. For $\Sigma(2,3,12n+1)$ and $\Sigma(2,3,12n+5)$ see Proposition 3.5.

*Congruence.* On $\Theta_{\mathcal B}$, $\nu=0$ by Theorem 2(2), so Proposition 3.2 gives $\mu_{\mathbb Q}\equiv-\mathsf D\pmod{2\mathbb Z}$.

*Consequences.* For torsion $y$, $\mathsf D(y)=0$ because $\mathsf D$ is a homomorphism to the torsion-free group $\mathbb Q$; hence $\mu_{\mathbb Q}(y)=0$, which is Theorem C of [LLLSX]. On integral homology spheres $-\mathsf D\equiv\mathsf D\pmod 2$, so $\mathsf D|_{\Theta_{\mathcal B}\cap\Theta^3_{\mathbb Z}}$ lifts $\mu$; Corollary 3.3 gives the statement for $8\mu_{\mathbb Q}$. If $n y=\sum m_iy_i$ with $y_i$ of sphere type, then $ny\in\Theta_{\mathcal B}$, so $y\in\Theta_{\mathcal B}$ and $\mu(y)\equiv-\mathsf D(y)=-\frac1n\sum m_i\mathsf D(y_i)$. Finally, Proposition 3.5 gives $\nu=1$ on $\Sigma(2,3,12n-1)$ and $\Sigma(2,3,12n-5)$, so these classes lie outside $\Theta_{\mathcal B}$, and so do all their nonzero multiples because $\Theta_{\mathcal B}$ is isolated. $\square$

**Remark 4.2 (why this goes beyond Theorem C).** For integral homology spheres, a relation $n[Y]=m[\Sigma(2,3,5)]$ forces $n\mid m$ (apply the homomorphism $\mathsf D$ or $\delta$) and then $Y-\frac mn\Sigma(2,3,5)$ is torsion, so the congruence of Theorem 3 also follows from Theorem C. In $\Theta^3_{\mathbb Q,\mathrm{spin}}$ this reduction is not available in general: a relation $n y=\sum m_i y_i$ with spherical space forms $y_i$ does not provide an element $z$ with known Rokhlin invariant and $nz=\sum m_iy_i$, because $\sum m_iy_i$ need not be divisible by $n$ inside the subgroup generated by sphere-type classes. Without such a $z$, additivity and Theorem C determine $\mu(y)$ only modulo $\frac2n\mathbb Z$ (from $n\mu(y)=\sum m_i\mu(y_i)$), whereas Theorem 3 determines it modulo $2\mathbb Z$. Likewise the conclusion $\mu\equiv-\mathsf D$ on elements of $\Theta_{\mathcal B}$ that are not torsion and not in the span of sphere-type classes is not a consequence of Theorem C.

---

## 5. A Borel-invisible spectrum

### 5.1 Construction

Let $M(2)$ be the mod-2 Moore spectrum (cells in degrees $0,1$), $p:M(2)\to S^1$ the pinch map and $A:\Sigma^8M(2)\to M(2)$ an Adams map, i.e. a map inducing an isomorphism in complex K-theory [Ada66, §12]. Put
$$W=\Sigma^7M(2),\qquad \psi=\Sigma^{-1}(p\circ A):W\to S^0 .$$
Let $F:G_+\wedge W\to S^0$ be the $\mathrm{Pin}(2)$-equivariant map adjoint to $\psi$ under $\mathrm{Ind}_e^G\dashv\mathrm{Res}^G_e$ (here $S^0$ has the trivial action), and let
$$X_A=\mathrm{cofib}\big(F:G_+\wedge W\to S^0\big).$$
$X_A$ has one fixed cell $S^0$ (at the bottom) and free cells $\Sigma^8G_+$, $\Sigma^9G_+$, so it is a $\mathrm{Pin}(2)$-spectrum of SWF type. (With $W=S^0$ and $\psi=\mathrm{id}$ the same construction gives $P$.)

**Lemma 5.1.** (a) $H^0(W;k)=0$ for every abelian group $k$. (b) $\psi^*(1)\neq0$ in $(KU/2)^0(W)$.

*Proof.* (a) $W$ has cells only in degrees $7$ and $8$. (b) In the cohomology long exact sequence of $S^0\xrightarrow2S^0\to M(2)\xrightarrow pS^1$, the map preceding $p^*:(KU/2)^*(S^1)\to(KU/2)^*(M(2))$ is induced by the degree-two map, i.e. multiplication by $2$ on $(KU/2)^*(S^1)\cong\pi_{1-*}(KU)/2$, an $\mathbb F_2$-vector space; so $p^*$ is injective. $A$ is a $KU$-equivalence, hence (five lemma on $KU\xrightarrow2KU\to KU/2$) a $KU/2$-equivalence, so $A^*$ is an isomorphism. Thus $\psi^*=\Sigma^{-1}(A^*p^*)$ is injective and $\psi^*(1)\neq0$. $\square$

### 5.2 Proof of Theorem 4

*K-theory.* Restricting to $S^1$, $\mathrm{Res}^G_{S^1}(G_+\wedge W)=S^1_+\wedge W\ \vee\ (jS^1)_+\wedge W$, and by the induction–restriction adjunction [LLLSX, proof of Prop. 3.7]
$$(KU_{S^1}/2)^0(G_+\wedge W)\cong(KU/2)^0(W)\oplus(KU/2)^0(W),$$
with $z$ acting as $1$ on both summands. The adjoint of $F$ on the summand indexed by $g\in\{1,j\}$ is $w\mapsto F(g\wedge w)=g\cdot\psi(w)=\psi(w)$, so $F^*(p)=(p(1)\psi^*(1),\,p(1)\psi^*(1))$ for $p\in R$. Since the fixed cell is at the bottom, (L1) gives $\operatorname{im}L_{X_A}=\ker F^*=\{p:p(1)\psi^*(1)=0\}=tR$ by Lemma 5.1(b). Thus $d_{X_A}=1$, and $d_{X_A^{\wedge n}}=n$ by (L3).

*Type.* The torsion $T^0_{X_A}=\ker L_{X_A}$ is the image of the connecting map from $(KU_{S^1}/2)^{-1}(G_+\wedge W)\cong(KU/2)^{-1}(W)^{\oplus2}$, which is injective because $(KU_{S^1}/2)^{-1}(S^0)=0$. The element $j$ exchanges the two summands, and $F_{X_A}=zj$ acts as $j$ because $z=1$ on them; so $T^0_{X_A}$ is a free $\mathbb F_2[C_2]$-module and $c(X_A)=0$. By (L4), $b(X_A)=2\varepsilon(X_A)-1\ge0$, hence $\varepsilon(X_A)=1$. By (L5) $X_A^{\wedge n}$ is of type $P$; for $n$ odd, (L6) shows $D(X_A^{\wedge n})$ is of type $Q$.

*Borel cohomology.* Let $G'\in\{S^1,\mathrm{Pin}(2)\}$ and $k$ any coefficient group. $F^*:H^*_{G'}(S^0;k)\to H^*_{G'}(G_+\wedge W;k)$ is $H^*_{G'}(\mathrm{pt};k)$-linear, and $F^*(1)$ lies in $H^0_{G'}(G_+\wedge W;k)$, which is a sum of copies of $H^0(W;k)=0$ (free cells; Lemma 5.1(a)). Hence $F^*=0$, and in the long exact sequence the restriction $i^*:H^*_{G'}(X_A;k)\to H^*_{G'}(S^0;k)$ is surjective. For $X_A^{\wedge n}$ the fixed cell is again at the bottom and the external power of a lift of $1$ restricts to $1$, so restriction to the fixed cell is surjective as well. With $k=\mathbb F_2$, $G'=S^1$ this says $1\in\operatorname{im}(i^*)$, i.e. $d^H_{X_A^{\wedge n}}=0$.

*Chains.* The fixed cell is a subcomplex and all other cells have dimension $\ge8$, so the cellular boundary has no component from the free cells to the $0$-cell; the equivariant cellular chain complex of $X_A$ is that of $S^0$ plus that of the free part.

*Consequences.* $d$ is a local invariant (L2), so the $[X_A^{\wedge n}]$ are pairwise distinct. $X_A$ and $S^0$ (resp. $P$) have the same $d^H$ (resp. the same $d$) but different $d$ (resp. different $d^H$, since $d^H_P=1$: $P|_{S^1}\sim S^{\mathbb C}$ and the Euler class of $\mathbb C$ is $x$). So neither of $d,d^H$ determines the other, and $d$ is not determined by Borel data or by cellular chains. $\square$

**Remark 5.2.** The mechanism is the Adams $e$-invariant: $\psi$ is detected by $KU/2=K(1)$ but by no ordinary cohomology, for degree reasons. Any attaching map from free cells to the fixed cell that is $K(1)$-detected but homologically invisible produces the same phenomenon. The question whether such maps occur in the Floer spectra of 3-manifolds is open (Question 9.1). If they do not occur (for instance if $\mathsf D=\delta$ for all spin rational homology spheres), then the parity theorem of [LLLSX] can be read as a statement about $\delta$: by Proposition 3.2 and Remark 3.6, $\nu\equiv\delta+\mu\pmod 2$ on $\Theta^3_{\mathbb Z}$, and Theorem 2(2) would say that $\delta+\mu$ is even on $\Theta_{\mathcal B}$.

---

## 6. The integral lifting problem

### 6.1 Two-adic lifts

**Proposition 6.1 (Theorem 5(a)).** For an abelian group $\Theta$ and a homomorphism $\lambda:\Theta\to\mathbb Z/2^e$, the following are equivalent: (i) $\lambda$ vanishes on the torsion subgroup; (ii) $\lambda|_A$ lifts to $\mathbb Z$ for every finitely generated $A\subset\Theta$; (iii) $\lambda$ lifts to a homomorphism $\Theta\to\widehat{\mathbb Z}_2$.

*Proof.* (i)$\Rightarrow$(ii): $\lambda|_A$ factors through the free group $A/\mathrm{tors}$. (ii)$\Rightarrow$(i): a torsion element generates a finite subgroup, whose homomorphisms to $\mathbb Z$ vanish. (iii)$\Rightarrow$(i): $\widehat{\mathbb Z}_2$ is torsion-free. (i)$\Rightarrow$(iii): $\lambda$ factors through $\Theta'=\Theta/\mathrm{tors}$, which is torsion-free. The group $\widehat{\mathbb Z}_2$ (and $2^e\widehat{\mathbb Z}_2\cong\widehat{\mathbb Z}_2$) is algebraically compact, hence cotorsion, so $\mathrm{Ext}(\Theta',2^e\widehat{\mathbb Z}_2)=0$ for torsion-free $\Theta'$ [Fuc70, §54]. The exact sequence $\mathrm{Hom}(\Theta',\widehat{\mathbb Z}_2)\to\mathrm{Hom}(\Theta',\mathbb Z/2^e)\to\mathrm{Ext}(\Theta',2^e\widehat{\mathbb Z}_2)=0$ gives the lift. $\square$

Applied to $\mu$ ($e=1$) and to $8\mu_{\mathbb Q}$ ($e=4$), Theorem C of [LLLSX] is equivalent to the existence of 2-adic lifts.

### 6.2 Integral lifts

**Lemma 6.2.** Let $K$ be a CW complex, $\pi:\Gamma\to\mathbb Z/2$ an epimorphism of abelian groups, $\beta_\Gamma$ the connecting map of $0\to\ker\pi\to\Gamma\to\mathbb Z/2\to0$. For $a\in H^q(K;\mathbb Z/2)$ with evaluation $g_a\in\mathrm{Hom}(H_q(K),\mathbb Z/2)$: $\beta_\Gamma(a)=0$ iff $g_a=\pi\circ h$ for some $h\in\mathrm{Hom}(H_q(K),\Gamma)$.

*Proof.* By exactness $\beta_\Gamma(a)=0$ iff $a=\pi_*(b)$. Use the natural universal coefficient sequences $0\to\mathrm{Ext}(H_{q-1}(K),-)\to H^q(K;-)\to\mathrm{Hom}(H_q(K),-)\to0$. If $a=\pi_*b$ then $g_a=\pi\circ g_b$. Conversely, given $h$, choose $b_0$ with $g_{b_0}=h$; then $a-\pi_*b_0\in\mathrm{Ext}(H_{q-1}(K),\mathbb Z/2)$, and $\mathrm{Ext}(H_{q-1},\Gamma)\to\mathrm{Ext}(H_{q-1},\mathbb Z/2)$ is onto because $\mathrm{Ext}^2_{\mathbb Z}=0$. $\square$

**Proposition 6.3 (Theorem 5(b)).** The following are equivalent: (i) $\mu$ has an integral lift; (ii) $\nu|_{\Theta^3_{\mathbb Z}}$ has an integral lift; (iii) $\ker\beta_{\mathbb Z}=\ker\beta_\mu$ on $H^q(K;\mathbb Z/2)$ for every countable CW complex $K$ and every $q$; (iv) the same for $K=M(\Theta^3_{\mathbb Z},4)$, $q=4$.

*Proof.* (i)$\Leftrightarrow$(ii): $\mathsf D$ is integer-valued on $\Theta^3_{\mathbb Z}$ and $\mu\equiv\mathsf D+\nu$, so $\lambda$ lifts $\mu$ iff $\lambda-\mathsf D$ lifts $\nu$. (i)$\Rightarrow$(iii): $\ker\beta_{\mathbb Z}\subset\ker\beta_\mu$ always [LLLSX, Lemma 2.4]. If $\lambda$ lifts $\mu$ and $\beta_\mu(a)=0$, Lemma 6.2 gives $g_a=\mu\circ h$, so $g_a=\rho\circ(\lambda\circ h)$ with $\rho:\mathbb Z\to\mathbb Z/2$, and Lemma 6.2 again gives $\beta_{\mathbb Z}(a)=0$. (iii)$\Rightarrow$(iv): $\Theta^3_{\mathbb Z}$ is countable (there are countably many closed 3-manifolds), so the Moore space can be chosen countable. (iv)$\Rightarrow$(i): $H_4(K)=\Theta^3_{\mathbb Z}$, $H_3(K)=0$, so $H^4(K;\Gamma)=\mathrm{Hom}(\Theta^3_{\mathbb Z},\Gamma)$. The class $a$ with $g_a=\mu$ has $\beta_\mu(a)=0$ ($h=\mathrm{id}$), so $\beta_{\mathbb Z}(a)=0$, and by Lemma 6.2 $\mu=\rho\circ\ell$ for some $\ell:\Theta^3_{\mathbb Z}\to\mathbb Z$. $\square$

**Proposition 6.4 (Theorem 5(c)).** If $y\in\Theta^3_{\mathbb Z}$ and $y=n_ky_k$ for infinitely many integers $n_k$, then $\mathsf D(y)=0$ and $\mu(y)=\nu(y)$. If moreover $y\in\Theta_{\mathcal B}$ then $\mu(y)=0$.

*Proof.* $\mathsf D(y)=n_k\mathsf D(y_k)$ is an integer divisible by arbitrarily large $n_k$. Then use $\mu\equiv\mathsf D+\nu$ and Theorem 3. $\square$

For example, a homomorphism $\mathbb Z[1/3]\to\Theta^3_{\mathbb Z}$ whose image has odd Rokhlin invariant (the kind of subgroup that would make $\mu$ non-liftable, since $\mathrm{Hom}(\mathbb Z[1/3],\mathbb Z)=0$ while $\mathrm{Hom}(\mathbb Z[1/3],\mathbb Z/2)\neq0$) would have to take values with $\nu=1$, i.e. outside $\Theta_{\mathcal B}$.

---

## 7. Triangulations of noncompact manifolds

All manifolds are metrizable. A topological manifold of dimension $\ne4$ has the homotopy type of a countable CW complex [KS77], so singular (co)homology behaves as for CW complexes and Lemma 6.2 applies.

**Theorem 7.1 (Galewski–Stern, Matumoto [GS80, Mat78]).** Let $M$ be a topological $n$-manifold, $n\ge5$, with $\partial M=\emptyset$ if $n=5$. Then $M$ is triangulable iff $\beta_\mu(\Delta(M))=0\in H^5(M;\ker\mu)$.

The statements in [GS80] (Theorems 1–2: concordance classes of triangulations correspond to lifts of the stable tangent map $M\to BTOP$ to $BTRI$, whose fibre has only two nonzero homotopy groups) are for arbitrary topological manifolds, not only compact ones, and obstruction theory applies on any CW complex; [LLLSX, Thm. 2.3] and [Man18] state the compact case.

**Proof of Theorem 6.** Let $g=g_M$ and $A=H_4(M;\mathbb Z)$.

1. By Lemma 6.2 with $\Gamma=\mathbb Z$, $g$ lifts to $\mathbb Z$ iff $\beta_{\mathbb Z}\Delta(M)=0$. Then $\beta_\mu\Delta(M)=0$ by $\ker\beta_{\mathbb Z}\subset\ker\beta_\mu$ [LLLSX, Lemma 2.4] (valid for any space), and $M$ is triangulable by Theorem 7.1.
2. If $M$ is triangulable, $\beta_\mu\Delta(M)=0$, so $g=\mu\circ h$ with $h:A\to\Theta^3_{\mathbb Z}$ (Lemma 6.2). For torsion $x\in A$, $h(x)$ is torsion, its image in $\Theta^3_{\mathbb Q,\mathrm{spin}}$ is torsion with the same Rokhlin invariant, and $\mu(h(x))=0$ by Theorem C of [LLLSX].
3. If $g$ kills torsion it factors through $A'$, and by hypothesis lifts to $\mathbb Z$; combine with 1 and 2. If $A$ is finitely generated or a direct sum of cyclic groups, $A'$ is free, so the hypothesis holds.
4. This is Proposition 6.3 (i)$\Rightarrow$(iii) applied to a CW complex homotopy equivalent to $M$, together with Theorem 7.1. $\square$

**Remark 7.2.** Part 2 is equivalent to $\beta_{\widehat{\mathbb Z}_2}\Delta(M)=0$, where $\beta_{\widehat{\mathbb Z}_2}$ is the Bockstein of $0\to\widehat{\mathbb Z}_2\xrightarrow2\widehat{\mathbb Z}_2\to\mathbb Z/2\to0$: by Lemma 6.2 it means that $g$ lifts to $\widehat{\mathbb Z}_2$, which (Proposition 6.1 for the group $A$) holds iff $g$ kills torsion. So for every manifold as in Theorem 6,
$$\beta_{\mathbb Z}\Delta(M)=0\ \Longrightarrow\ M\text{ triangulable}\ \Longrightarrow\ \beta_{\widehat{\mathbb Z}_2}\Delta(M)=0,$$
and the two outer conditions agree when $H_4(M;\mathbb Z)$ is finitely generated (in particular for compact $M$, recovering Theorem A of [LLLSX]).

**Remark 7.3 (where the gap is).** The two outer conditions can differ only if $H_4(M;\mathbb Z)/\mathrm{tors}$ admits a homomorphism to $\mathbb Z/2$ that does not lift to $\mathbb Z$, as happens for $\mathbb Z_{(2)}$ or $\mathbb Z[1/3]$. Such groups do occur as $H_4$ of open manifolds (e.g. regular neighbourhoods of mapping telescopes in Euclidean space). Whether a triangulable manifold with $\beta_{\mathbb Z}\Delta\neq0$ exists is, by Proposition 6.3 and Theorem 7.1, governed by the integral lifting problem, up to the realization question of Question 9.4.

**Theorem 7.4 (PL structures up to simplicial concordance).** Let $M$ be a topological manifold of dimension $\ge5$ without boundary, not necessarily compact, admitting PL structures $P_0,P_1$ with difference class $a=a(P_0,P_1)\in H^3(M;\mathbb Z/2)$ [KS77]. Then $\beta_{\mathbb Z}(a)=0\Rightarrow P_0,P_1$ simplicially concordant $\Rightarrow\langle a,x\rangle=0$ for all torsion $x\in H_3(M;\mathbb Z)$; the three conditions are equivalent when every homomorphism $H_3(M;\mathbb Z)/\mathrm{tors}\to\mathbb Z/2$ lifts to $\mathbb Z$ (e.g. $H_3$ finitely generated), and also for all $M$ if $\mu$ has an integral lift.

*Proof.* As in [LLLSX, proof of Thm. B], the relative Galewski–Stern–Matumoto theory on $M\times I$ (dimension $\ge6$, with boundary) identifies the obstruction to a simplicial concordance with $\beta_\mu(a)\in H^4(M;\ker\mu)$. The rest is Lemma 6.2 in degree $3$ with the arguments of Theorem 6. $\square$

---

## 8. Computations and supplement

The supplement (`supplement/verify.py`, standard library only) re-runs the following checks and prints PASS/FAIL:

* **C1a** Brieskorn's signature formula [Bri66] for the Milnor fibre of $x^2+y^3+z^r$ ($\sigma=\sigma^+-\sigma^-$ counting lattice points with fractional sum in $(0,1)$ resp. $(1,2)$ mod $2$; e.g. $\sigma=-8$ for $r=5$) gives $\mu=\sigma/8$, compared with $2s\bmod2$ from Manolescu's triples, for all $r\le 101$ in the four families.
* **C1b–C1e** the table of Proposition 3.5, $\mathsf D(-Y)=-\mathsf D(Y)$, $\nu\equiv\mathsf D+\mu$, and that $\mathsf D\equiv\mu$ exactly on the sphere-type rows.
* **C1f** Heegaard Floer $d$-invariants of $\Sigma(2,3,r)$ computed with Némethi's formula $d=(K^2+s)/4-2\min\tau$ (Dedekind sums and the $\tau$-function of the Seifert invariants) [Ném05, CK14], which yields $d=2,0,0,2$ for the families $12n-1,12n-5,12n+1,12n+5$, compared with $2\mathsf D$.
* **C2** integrality of $8\mathsf D$ and the congruence of Corollary 3.3.
* **C3** Tate cohomology bookkeeping: $h(z^a\sigma)$ on $\mathbb F_2[z^{\pm1}]$ is $\mathbb F_2$ for even $a$ and $0$ for odd $a$; [LLLSX, Lemma 5.6] on 300 random finite extensions; free modules have vanishing Tate cohomology.
* **C4** bookkeeping for $X_A$: degrees of the cells of $W$, $\dim(KU/2)^k(M(2))=1$ and injectivity of $p^*$, the ideal $\{p:p(1)=0\}=(t)$ (explicit division by $1+z$), and $d^H_{X_A}=0$.
* **C5** a forward-chaining check of Theorem 2(4).
* **C6** toy checks of the lifting criteria.

All 17 checks pass; the supplement README explains how to run them from a fresh unzip.

---

## 9. Limitations and open questions

1. **Realization.** Theorem 4 is a statement about spectra. We do not know any spin rational homology sphere whose Floer spectrum exhibits the phenomenon of $X_A$. **Question 9.1.** Is $\mathsf D(Y,\mathfrak s)=\delta(Y,\mathfrak s)$ for every spin rational homology sphere? Equivalently, is $d_X=d^H_X$ for all Floer spectra? A negative answer would give a new homomorphism $\mathsf D-\delta$ on $\Theta^3_{\mathbb Q,\mathrm{spin}}$.
2. **Size of $\Theta_{\mathcal B}$.** Apart from torsion and the isolator of sphere-type classes we know no explicit elements of $\Theta_{\mathcal B}$. **Question 9.2.** Is $\Theta_{\mathcal B}\cap\Theta^3_{\mathbb Z}$ equal to the isolator of the subgroup generated by $\Sigma(2,3,5)$ and torsion? Is $\mathcal B=\langle S^{\mathbb H}\rangle$ in $\mathcal L$?
3. **Integral lift.** Theorem 5 reduces the integral lifting problem for $\mu$ to that of the homomorphism $\nu$. **Question 9.3.** Is there a homomorphism $\omega:\mathcal L\to\mathbb Z$ with $\omega(S^{\mathbb H})=0$ and $\omega\equiv d\pmod2$ (Remark 4.1)? Restriction to $S^1$ cannot produce one: any $S^1$-local homomorphism vanishing on $S^{\mathbb H}\simeq_{S^1}S^{2\mathbb C}$ vanishes on $S^{\mathbb C}\sim_{S^1}P|_{S^1}$, while $d_P=1$.
4. **Realization of Kirby–Siebenmann data.** **Question 9.4.** For a countable abelian group $A$ and $u\in\mathrm{Hom}(A,\Theta^3_{\mathbb Z})$, is there a topological manifold $M$ of dimension $\ge5$ with $H_4(M;\mathbb Z)\cong A$ and $g_M=\mu\circ u$? A positive answer for $A=\Theta^3_{\mathbb Z}$, $u=\mathrm{id}$ would make "Theorem A holds for all manifolds" equivalent to the existence of an integral lift of $\mu$.
5. **Scope.** Proposition 3.4 follows Manolescu's argument for $\kappa$ and is included for completeness; Remark 3.6 identifies $\delta^H$ with Manolescu's $\delta$ only up to normalization conventions and is not used in any proof. The values in Proposition 3.5 rely on Manolescu's computations [Man14, §5.2]. The results of Sections 3–4 inherit all hypotheses of [LLLSX]; in particular they depend on the correctness of [LLLSX, Prop. 5.9 and Thm. 6.1], which we have not independently re-proved.

---

## References

* [Ada66] J. F. Adams, On the groups $J(X)$. IV, *Topology* 5 (1966), 21–71.
* [Bri66] E. Brieskorn, Beispiele zur Differentialtopologie von Singularitäten, *Invent. Math.* 2 (1966), 1–14.
* [CK14] A. B. Can, Ç. Karakurt, Calculating Heegaard–Floer absolute gradings from plumbing diagrams, *Algebr. Geom. Topol.* 14 (2014), 3463–3484.
* [DS19] I. Dai, M. Stoffregen, On homology cobordism and local equivalence between plumbed manifolds, *Geom. Topol.* 23 (2019), 865–924.
* [DSS26] I. Dai, H. Sasahira, M. Stoffregen, Lattice homology and Seiberg–Witten Floer spectra, *J. Eur. Math. Soc.* (2026).
* [Fuc70] L. Fuchs, *Infinite Abelian Groups*, Vol. I, Academic Press, 1970.
* [GM95] J. P. C. Greenlees, J. P. May, Generalized Tate cohomology, *Mem. Amer. Math. Soc.* 113 (1995), no. 543.
* [GS80] D. E. Galewski, R. J. Stern, Classification of simplicial triangulations of topological manifolds, *Ann. of Math.* 111 (1980), 1–34.
* [KS77] R. C. Kirby, L. C. Siebenmann, *Foundational Essays on Topological Manifolds, Smoothings, and Triangulations*, Ann. of Math. Stud. 88, Princeton, 1977.
* [LLLSX] J. Lin, Y. Liu, Y. Lu, X. D. Shi, Z. Xu, Homology cobordism and the triangulation problem, arXiv:2612.31975 (December 2026).
* [LM18] T. Lidman, C. Manolescu, The equivalence of two Seiberg–Witten Floer homologies, *Astérisque* 399 (2018).
* [Man03] C. Manolescu, Seiberg–Witten–Floer stable homotopy type of three-manifolds with $b_1=0$, *Geom. Topol.* 7 (2003), 889–932.
* [Man14] C. Manolescu, On the intersection forms of spin four-manifolds with boundary, *Math. Ann.* 359 (2014), 695–728.
* [Man16] C. Manolescu, Pin(2)-equivariant Seiberg–Witten Floer homology and the triangulation conjecture, *J. Amer. Math. Soc.* 29 (2016), 147–176.
* [Man16-lect] C. Manolescu, Lectures on the triangulation conjecture, *Proc. Gökova Geometry-Topology Conf. 2015* (2016), arXiv:1607.08163.
* [Man18] C. Manolescu, Homology cobordism and triangulations, *Proc. ICM 2018*, Vol. II, 1175–1192.
* [Mat78] T. Matumoto, Triangulation of manifolds, *Proc. Sympos. Pure Math.* 32, Part 2 (1978), 3–6.
* [Ném05] A. Némethi, On the Ozsváth–Szabó invariant of negative definite plumbed 3-manifolds, *Geom. Topol.* 9 (2005), 991–1042.
* [Sto17] M. Stoffregen, Manolescu invariants of connected sums, *Geom. Topol.* 21 (2017), arXiv:1510.01286.
* [Sto20] M. Stoffregen, Pin(2)-equivariant Seiberg–Witten Floer homology of Seifert fibrations, *Compos. Math.* 156 (2020), 199–250.
