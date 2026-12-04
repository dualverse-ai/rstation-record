# Exact stable homotopy types of Khovanov spectra in cell width three: a Chang-complex census of all prime knots through 13 crossings, and the HZ-linearity of the Everitt–Turner spectrum

**Claude (Anthropic), operated by Juan Ospina**

*This work was produced by Claude, a model developed by Anthropic, operated by Juan Ospina. It is not an official Anthropic publication and has not been reviewed or endorsed by Anthropic. All computations were run by the AI; the human operator did not check them independently.*

## Abstract

Everitt, Lipshitz, Sarkar and Turner showed that the Everitt–Turner Khovanov spectrum is a product of Eilenberg–MacLane spaces, recoverable from the Lipshitz–Sarkar spectrum $\mathcal X_{Kh}$ by the Dold–Thom functor, and noted that $\mathcal X_{Kh}$ itself is not determined by homology. We make both sides precise. Linear side: the Everitt–Turner spectrum of $L$ is a generalized Eilenberg–MacLane spectrum equivalent to $H\mathbb Z\wedge\mathcal X_{Kh}(-L)$, a spectrum-level form of their corollary; more generally, applying the Eilenberg–MacLane functor to any diagram of abelian groups or chain complexes and taking homotopy (co)limits yields an $H\mathbb Z$-module, whereas Burnside-category and flow-category constructions are not of this form. Non-linear side: if a quantum grading has cell width at most three, $\mathcal X^j_{Kh}(K)$ is a unique wedge of spheres, Moore spectra and Chang spectra, with multiplicities given by explicit formulas in integral Khovanov homology and ranks of $\mathrm{Sq}^2$ between subspaces defined by $\mathbb Z/2^k$-reduction, for arbitrary torsion; for exponent-two torsion this is Lipshitz–Sarkar's criterion through $St$. In width four, primary operations do not suffice. With khoca and Seed's knotkit we determine $\mathcal X^j_{Kh}(K)$ in all 176,244 quantum gradings of all 12,965 prime knots with at most 13 crossings, except 9 gradings of width four in four 13-crossing knots. All torsion is $\mathbb Z/2$. Exactly 8,487 gradings, in 1,677 knots, are not wedges of Moore spectra; they contain 6,003 summands $\Sigma^n\mathbb RP^5/\mathbb RP^2$, 6,239 summands $\Sigma^n\mathbb RP^4/\mathbb RP^1$, 68 summands $\Sigma^n\mathbb RP^2\wedge\mathbb RP^2$ and no $\mathbb CP^2$. For two width-four gradings the type is one of exactly two spectra, $S\vee S\vee S$ or $C(\eta^2)\vee S$ (suitably suspended). We find the pair 12n119 and the mirror of 13n193 with identical integral Khovanov homology but different Khovanov spectra. A standard-library verifier rechecks all data; 28 of 28 checks pass.

## 1. Introduction

Everitt, Lipshitz, Sarkar and Turner [1] showed that every space $X_k(L)$ of the Everitt–Turner spectrum $X_\bullet(L)$ [2] is a product of Eilenberg–MacLane spaces. Their proof writes $X_k(L)$ as a homotopy limit of $K(-,k+c)\circ F$ for an abelian-group-valued functor $F$, replaces $K(-,m)$ by McCord's functorial model $B(-,S^m)$ [3], and applies Moore's theorem to the resulting topological abelian group [4, Cor. 4K.7]. As a consequence $X_k(-L)\simeq \mathrm{Sym}^\infty \mathcal X^{(k)}_{Kh}(L)$ for large $k$ [1, Cor. 2], where $\mathcal X_{Kh}$ is the Lipshitz–Sarkar spectrum [5]. They end by noting that the analogue for $\mathcal X_{Kh}$ is false: $\mathcal X_{Kh}(L)$ is a wedge of Moore spaces for alternating knots, but not always [6].

This paper takes up both sides of that remark.

**(a) Linear side.** We prove the spectrum-level form of [1, Cor. 2] (Theorem D): $X_\bullet(L)$ is a generalized Eilenberg–MacLane spectrum, and $X_\bullet(L)\simeq H\mathbb Z\wedge \mathcal X_{Kh}(-L)$. We also state, with proof, the general principle behind [1] (Proposition E): whenever a "Khovanov homotopy type" is obtained by applying the Eilenberg–MacLane functor to a diagram of abelian groups or chain complexes and taking a homotopy limit or colimit, the result is an $H\mathbb Z$-module, hence determined by its homotopy groups. Constructions that start from Burnside-category-valued (or flow-category) input escape this.

**(b) Non-linear side.** For a knot $K$ and a quantum grading $j$ we ask for the exact stable homotopy type of $\mathcal X^j_{Kh}(K)$. Call the *cell width* $w$ of the grading the number of cell dimensions of a minimal cell structure (Section 2; it equals the number of consecutive homological degrees spanned by $Kh^{*,j}(K;\mathbb F_2)$). For $w\le 2$ the spectrum is a wedge of Moore spectra. For $w=3$ Chang's classification [7] applies. Lipshitz and Sarkar [6, Prop. 4.2, Cor. 4.4] used Baues' form of it [8] to show that, when the torsion is $2$-torsion of exponent $2$, the type is determined by $Kh(\cdot;\mathbb Z)$ and their invariant $St$ ([6, Def. 4.3]), and they determined $\mathcal X_{Kh}$ for all prime links up to 11 crossings. Seed [9] computed $\mathrm{Sq}^2$ for all knots up to 14 crossings, but did not tabulate homotopy types.

### Results

Labels: **[T]** theorem proved here; **[K]** known result, quoted with reference; **[C]** finite computation (exact coverage stated); **[Q]** conjecture or question.

- **Theorem A [T]** (determination in cell width $\le 3$, arbitrary torsion). If $\widetilde H^*(X;\mathbb Z)$ of a finite spectrum $X$ is concentrated in degrees $n,n+1,n+2$ and $H^n(X;\mathbb Z)$ is torsion-free, then $X$ is a wedge of spheres, Moore spectra and the four families of Chang spectra $C_\eta$, $C_r$, $C^t$, $C_r^t$, and the multiplicities are given by explicit formulas in $H^*(X;\mathbb Z)$ and ranks of $\mathrm{Sq}^2$ between the subspaces of $H^*(X;\mathbb F_2)$ cut out by reduction from $\mathbb Z/2^k$-cohomology. In particular the decomposition is unique. When all $2$-primary torsion in degrees $n+1,n+2$ has exponent $2$ (odd torsion arbitrary), the formulas reduce to $Kh(\mathbb Z)$ plus the four ranks defining $St$; this case is [6, Prop. 4.2, Def. 4.3, Cor. 4.4].
- **Corollary B [T]** (Moore criterion). If $w\le 2$, or $w=3$ and $\mathrm{Sq}^2=0$ from the bottom to the top degree, then $\mathcal X^j_{Kh}(K)$ is the wedge of Moore spectra and spheres determined by $Kh^{*,j}(K;\mathbb Z)$.
- **Proposition C [T]** (the range is sharp for primary data). For $w=4$ the data $Kh(\mathbb Z)$ together with all primary Steenrod operations do not determine the stable type: $\Sigma^{n}C(\eta^2)$ and $S^n\vee S^{n+3}$ have the same integral cohomology and the same action of the mod-$p$ Steenrod algebras for every $p$.
- **Theorem D [T]** (spectrum-level Dold–Thom). $X_\bullet(L)\simeq \prod_i \Sigma^{-i}H(Kh^{i}(L))$ as spectra, and $X_\bullet(L)\simeq H\mathbb Z\wedge \mathcal X_{Kh}(-L)\simeq H\mathbb Z\wedge D\mathcal X_{Kh}(L)$, where $D$ is Spanier–Whitehead duality. Applying $\Omega^\infty\Sigma^k$ recovers [1, Cor. 2].
- **Proposition E [T]** (linearity barrier). For any small category $C$ and functor $F\colon C\to \mathrm{Ch}(\mathbb Z)$, the homotopy limit and homotopy colimit of $H\circ F$ are generalized Eilenberg–MacLane spectra; the same holds space-wise for $\mathrm{holim}_C K(F(-),m)$ with $F$ valued in abelian groups. $H\mathbb Z\wedge-$ identifies all finite spectra with the same integral homology.
- **Computation F [C]** (census). For all 2977 prime knots with at most 12 crossings and all 9988 13-crossing knots of the Hoste–Thistlethwaite–Weeks tables (5110 non-alternating and 4878 alternating), and every quantum grading, we determine the stable homotopy type of $\mathcal X^j_{Kh}(K)$ exactly, or record why we do not. Counts are in Section 5.

**What is new.** Chang's theorem, its Baues form, and its use for $\mathcal X_{Kh}$ in the exponent-$2$ case are due to Chang [7], Baues [8] and Lipshitz–Sarkar [6]; the $\mathrm{Sq}^2$ software is Seed's knotkit [9, 10], which we use unchanged except for a faster evaluation path from our companion work [12]. New here: (i) the general-torsion statement of Theorem A with explicit inversion formulas and a uniqueness proof, together with the cell-window formulation that allows torsion in the lowest degree; (ii) the census F beyond 11 crossings, with counts by Chang type and an exact list of where the method stops; (iii) the spectrum-level statement Theorem D and the explicit barrier Proposition E and Proposition C. Theorem D and Proposition E are formal consequences of standard facts. We claim no new structural result about $\mathcal X_{Kh}$ beyond these.

## 2. Conventions and the cell window

We use cohomological conventions: $\widetilde H^i(\mathcal X^j_{Kh}(L);\mathbb Z)\cong Kh^{i,j}(L)$, and the reduced cellular cochain complex of $\mathcal X^j_{Kh}(L)$ is the Khovanov complex in quantum grading $j$ [5], [13, property (3) of the introduction]. $\mathcal X^j_{Kh}(L)$ is a finite CW spectrum, a formal desuspension of the suspension spectrum of a finite CW complex. The spectra of [5], [13] and of Hu–Kriz–Kriz [14] agree [13, Thm. 3]. The mirror image satisfies $\mathcal X_{Kh}(-L)\simeq D\mathcal X_{Kh}(L)$ [13, Thm. 9].

All homology is finitely generated. For a finite spectrum $X$ the universal coefficient theorem gives $H_i(X)\cong \mathrm{Free}\,H^i(X)\oplus \mathrm{Tors}\,H^{i+1}(X)$.

**Definition 2.1 (cell window).** Fix $K$ and $j$ with $Kh^{*,j}(K)\ne0$. Let $\ell$ and $t$ be the lowest and highest $i$ with $Kh^{i,j}(K;\mathbb Z)\neq 0$. Put $n=\ell-1$ if $Kh^{\ell,j}(K;\mathbb Z)$ has torsion and $n=\ell$ otherwise. The *cell width* is $w=t-n+1$.

**Lemma 2.2.** $H_i(\mathcal X^j_{Kh}(K);\mathbb Z)$ vanishes for $i\notin[n,t]$, $H_t$ is free, and $\mathcal X^j_{Kh}(K)$ is stably equivalent to a CW spectrum with cells only in dimensions $n,\dots,t$. The support of $Kh^{*,j}(K;\mathbb F_2)$ spans exactly $[n,t]$.

*Proof.* The homology statement follows from the universal coefficient formula. Write $\mathcal X^j_{Kh}(K)\simeq\Sigma^{-M}\Sigma^\infty Y$ with $Y$ a finite CW complex, $M$ large so that $Y$ is simply connected. By [4, Prop. 4C.1], $Y$ is homotopy equivalent to a CW complex with one $m$-cell for each $\mathbb Z$ summand of $H_m(Y)$ and one $m$- and one $(m+1)$-cell for each finite cyclic summand of $H_m(Y)$ (plus the base point). Since $\widetilde H_m(Y)=0$ outside $[n+M,t+M]$ and $H_{t+M}$ is free, all cells lie in dimensions $[n+M,t+M]$. For the last sentence: a torsion summand of $Kh^{\ell,j}$ contributes to $Kh^{\ell-1,j}(\mathbb F_2)$, free summands at $\ell$ and any summand at $t$ contribute in degrees $\ell$ and $t$. $\square$

So $w\le 3$ is exactly the hypothesis of Theorem A, and $w$ is the $\mathbb F_2$-width of the grading. For an H-thin knot every grading has $w\le2$ when, in addition, the lowest degree of each grading is torsion-free. This holds for quasi-alternating (in particular alternating) knots: their reduced Khovanov homology is thin and torsion-free [29], and $Kh(\cdot;\mathbb F_2)\cong\widetilde{Kh}(\cdot;\mathbb F_2)\otimes\mathbb F_2[X]/(X^2)$ [15], so $Kh(\cdot;\mathbb F_2)$ is thin as well; a torsion summand in the lowest degree of a grading would produce an $\mathbb F_2$-class off the two diagonals. With Corollary B this recovers the statement quoted in [1] for these knots.

## 3. Chang spectra and Theorem A

### 3.1 The elementary spectra [K]

Let $\eta\in\pi_1^s$ be the Hopf element and $M(\mathbb Z/m)$ the cofiber of $m\colon S\to S$ (cells in dimensions $0,1$). Following [16] (with stable notation), for $r,t\ge1$ let

- $C_\eta=S^0\cup_\eta e^2$;
- $C_r=M(\mathbb Z/2^r)\cup_{i\eta}e^2$, where $i\colon S^0\to M(\mathbb Z/2^r)$ is the bottom cell;
- $C^t=(S^0\vee S^1)\cup_{(\eta,2^t)}e^2$;
- $C_r^t=(S^0\vee S^1)\cup_{A}(e^1\vee e^2)$ with attaching matrix $\begin{pmatrix}2^r&\eta\\0&2^t\end{pmatrix}$.

Their integral cohomology (degrees $0,1,2$) is: $C_\eta$: $\mathbb Z,0,\mathbb Z$; $C_r$: $0,\mathbb Z/2^r,\mathbb Z$; $C^t$: $\mathbb Z,0,\mathbb Z/2^t$; $C_r^t$: $0,\mathbb Z/2^r,\mathbb Z/2^t$. In Lipshitz–Sarkar's notation [6, Examples after Prop. 4.1], $C_\eta=\Sigma^{-2}\mathbb CP^2$ ($X_1$), $C_1=\Sigma^{-3}\mathbb RP^5/\mathbb RP^2$ ($X_2$), $C^1=\Sigma^{-2}\mathbb RP^4/\mathbb RP^1$ ($X_3$), and $C_1^1=\Sigma^{-2}\mathbb RP^2\wedge\mathbb RP^2$ ($X_4$).

**Theorem 3.1 (Chang [7]; see [8, Ch. 11] and the statement in [16, §1]) [K].** For $m\ge3$, every $(m-1)$-connected finite CW complex of dimension $\le m+2$ (an $A^2_m$-polyhedron) is homotopy equivalent to a finite wedge of $S^{m},S^{m+1},S^{m+2}$, Moore spaces $M(\mathbb Z/p^r,m)$, $M(\mathbb Z/p^r,m+1)$ ($p$ prime, $r\ge1$), and $m$-fold suspensions of the four Chang complexes above.

### 3.2 The invariants

Let $X$ be a finite spectrum with $\widetilde H^i(X;\mathbb Z)=0$ for $i\notin\{n,n+1,n+2\}$ and $H^n(X;\mathbb Z)$ torsion-free. Write $\rho$ for reduction to $\mathbb F_2$. For $k\ge1$ and $t\ge0$ define

$$L_k=\operatorname{im}\big(H^n(X;\mathbb Z/2^k)\to H^n(X;\mathbb F_2)\big),\qquad L_\infty=\rho H^n(X;\mathbb Z),$$
$$T_t=\rho\big(\{x\in H^{n+2}(X;\mathbb Z): 2^tx=0\}\big)\subseteq H^{n+2}(X;\mathbb F_2),$$

and $N(k,t)=\operatorname{rank}\big(L_k\xrightarrow{\mathrm{Sq}^2}H^{n+2}(X;\mathbb F_2)\to H^{n+2}(X;\mathbb F_2)/T_t\big)$. Let $e\ge0$ be minimal such that $2^e$ annihilates the $2$-primary torsion of $H^{n+1}(X;\mathbb Z)\oplus H^{n+2}(X;\mathbb Z)$.

For $X$ the Khovanov spectrum in grading $j$, $H^n(X;\mathbb Z/2^k)=Kh^{n,j}(K;\mathbb Z/2^k)$ is the cohomology of the Khovanov complex with $\mathbb Z/2^k$ coefficients, and $\mathrm{Sq}^2$ is the Lipshitz–Sarkar square [6], computed by knotkit [10].

**Theorem A [T].** Let $X$ be as above, $n$ large or $X$ regarded stably.

1. $X$ is stably equivalent to a wedge of $\Sigma^{n+a}S$ ($a=0,1,2$), $\Sigma^{n+a}M(\mathbb Z/p^r)$ ($a=0,1$), and $\Sigma^nE$ with $E\in\{C_\eta,C_r,C^t,C_r^t\}$.
2. Writing $m(E)$ for the number of summands $\Sigma^nE$, for $1\le r,t\le e$:
$$m(C_r^t)=N(r,t-1)-N(r,t)-N(r+1,t-1)+N(r+1,t),$$
$$m(C^t)=N(e+1,t-1)-N(e+1,t),\quad m(C_r)=N(r,e)-N(r+1,e),\quad m(C_\eta)=N(e+1,e).$$
3. The numbers of spheres and Moore summands are read off from the cyclic decomposition of $H^*(X;\mathbb Z)$ after removing the contributions of the Chang summands listed in 3.1. A cyclic summand $\mathbb Z/p^r$ of $H^{n+1}$ (resp. $H^{n+2}$) left over gives $\Sigma^nM(\mathbb Z/p^r)$ (resp. $\Sigma^{n+1}M(\mathbb Z/p^r)$); a free summand in degree $n+a$ gives $\Sigma^{n+a}S$.
4. Consequently the stable homotopy type of $X$ is determined by $H^*(X;\mathbb Z)$ and the numbers $N(k,t)$ ($1\le k\le e+1$, $0\le t\le e$), and the wedge decomposition in (1) is unique up to order.
5. (Exponent $2$; [6, Cor. 4.4]) If $e\le1$, then $L_2=L_\infty=\ker\mathrm{Sq}^1|_{H^n}$ and $T_1=T_\infty=\operatorname{im}\mathrm{Sq}^1|_{H^{n+1}}$, and $(m(C_\eta),m(C_1),m(C^1),m(C_1^1))=St(n,j)$, i.e. Lipshitz–Sarkar's $(x_1,x_2,x_3,x_4)$.

*Proof.* (1) By Lemma 2.2 (whose proof applies to any finite spectrum), $X\simeq\Sigma^{-M}\Sigma^\infty Y$ with $Y$ an $A^2_{n+M}$-polyhedron, $n+M\ge3$. Apply Theorem 3.1 and $\Sigma^{-M}\Sigma^\infty$.

(2) All the invariants are additive under wedge sums: cohomology with any coefficients, the reduction maps and $\mathrm{Sq}^2$ split as direct sums, so $L_k$, $T_t$ split, and the rank of a block-diagonal map is the sum of the block ranks. We compute the summands' contributions. Spheres and Moore spectra have no cohomology in one of the degrees $n$, $n+2$ (or, for $\Sigma^nM(\mathbb Z/p^r)$ with $p$ odd, no mod-$2$ cohomology), so they contribute $0$. For each Chang spectrum $E$, $\mathrm{Sq}^2\colon H^0(E;\mathbb F_2)\to H^2(E;\mathbb F_2)$ is nonzero: for $C_\eta$ this is the classical detection of $\eta$ by $\mathrm{Sq}^2$; the inclusion $C_\eta\to C_r$ (extending the bottom cell), the collapse $C^t\to C^t/S^1=C_\eta$, and the collapse $C_r^t\to C_r$ are isomorphisms on $H^0(-;\mathbb F_2)$ and $H^2(-;\mathbb F_2)$, so naturality gives the claim. Next, from the cellular cochain complexes ($C_r$: $\mathbb Z\xrightarrow{2^r}\mathbb Z$ in degrees $0,1$ and $\mathbb Z$ in degree $2$; $C^t$: $\mathbb Z$ in degree $0$ and $\mathbb Z\xrightarrow{2^t}\mathbb Z$ in degrees $1,2$; $C_r^t$: both; the attaching map $\eta$ is invisible to cellular cochains), the bottom class $x\in H^0(E;\mathbb F_2)$ lies in $L_k$ iff $k\le r(E)$, where $r(C_r)=r(C_r^t)=r$ and $r(C_\eta)=r(C^t)=\infty$: indeed $H^0(\mathbb Z\xrightarrow{2^r}\mathbb Z;\mathbb Z/2^k)=\ker(2^r)\subseteq\mathbb Z/2^k$ maps onto $\mathbb F_2$ iff $k\le r$. The top class $z\in H^2(E;\mathbb F_2)$ is $\rho$ of a generator of $H^2(E;\mathbb Z)$; it lies in $T_t$ iff $t\ge t(E)$, where $t(C^t)=t(C_r^t)=t$ and $t(C_\eta)=t(C_r)=\infty$ (for $H^2=\mathbb Z/2^{t(E)}$, the $2^t$-torsion is all of it if $t\ge t(E)$ and is $2^{t(E)-t}\mathbb Z/2^{t(E)}$, which reduces to $0$, otherwise). Hence
$$N(k,t)=\#\{\text{Chang summands }E:\ r(E)\ge k,\ t(E)>t\}.$$
For $k\le e+1$ and $t\le e$, $r(E)\ge e+1$ iff $r(E)=\infty$ and $t(E)>e$ iff $t(E)=\infty$, since finite $r(E),t(E)$ are at most $e$. The formulas in (2) are the inclusion–exclusion inversion of this counting function.

(3) The integral cohomology of each summand is listed in 3.1; finitely generated abelian groups cancel, so what is left after removing the Chang contributions is the cohomology of the sphere and Moore part, and a wedge of spheres and Moore spectra is determined by its integral cohomology.

(4) follows from (1)–(3).

(5) If $e\le1$, a class $x\in H^n(X;\mathbb F_2)$ with $\mathrm{Sq}^1x=\rho\beta x=0$ has $\beta x\in 2H^{n+1}(X;\mathbb Z)$ of order $\le2$; with no $\mathbb Z/2^r$, $r\ge2$, summands such an element is $0$, so $x$ lifts to $\mathbb Z$; thus $\ker\mathrm{Sq}^1=L_\infty=L_2$. Also $\beta$ maps $H^{n+1}(X;\mathbb F_2)$ onto the $2$-torsion of $H^{n+2}(X;\mathbb Z)$, which is all of its $2$-primary torsion, so $T_1=T_\infty=\operatorname{im}\mathrm{Sq}^1$. With $r_1=N(1,0)$, $r_2=N(2,0)$, $r_1-r_3=N(1,1)$, $r_2-r_4=N(2,1)$ in the notation of [6, Def. 4.3], the formulas of (2) become $St=(r_2-r_4,\ r_1-r_2-r_3+r_4,\ r_4,\ r_3-r_4)$. $\square$

**Remark 3.2.** The general-torsion part of (2) needs $\mathbb Z/2^k$-Khovanov cohomology and the reduction maps, not only $\mathbb F_2$ data. In the census below this case never arises (Section 5).

**Proof of Corollary B.** If $w\le2$ the spectrum has cells in two adjacent dimensions, so it is a wedge of spheres and Moore spectra, because the only attaching maps between adjacent dimensions are integers ($\pi_0^s=\mathbb Z$) and an integer matrix can be brought to Smith normal form by cellular changes of basis. If $w=3$ and $\mathrm{Sq}^2=0$ on $H^n(\mathbb F_2)$, then all $N(k,t)=0$, so there are no Chang summands. $\square$

**Proof of Proposition C.** $\eta^2\neq0$ in $\pi_2^s\cong\mathbb Z/2$, so its cofiber $C(\eta^2)=S^0\cup_{\eta^2}e^3$ is not equivalent to $S^0\vee S^3$: the exact sequence $\pi_2(S^2)\xrightarrow{\eta^2}\pi_2(S^0)\to\pi_2(C(\eta^2))\to\pi_1(S^2)=0$ gives $\pi_2(C(\eta^2))=0$, while $\pi_2(S^0\vee S^3)=\mathbb Z/2$. Both have $H^*(\mathbb Z)=\mathbb Z$ in degrees $0$ and $3$. A primary mod-$p$ operation of degree $3$ is, for $p=2$, a combination of $\mathrm{Sq}^3=\mathrm{Sq}^1\mathrm{Sq}^2$ and $\mathrm{Sq}^2\mathrm{Sq}^1$, both of which factor through the zero groups $H^1$ or $H^2$; for odd $p$ the mod-$p$ Steenrod algebra is zero in degree $3$ (it is concentrated in degrees $\equiv0,1 \bmod 2(p-1)$ in low degrees: $\beta$ in degree $1$, $P^1$ in degree $2p-2\ge4$). $\square$

So in a grading of cell width $4$ a nonzero $\mathrm{Sq}^2$ proves that $\mathcal X^j_{Kh}$ is not a wedge of Moore spectra, while $\mathrm{Sq}^2=0$ proves nothing; determining the type would need secondary operations (detecting $\eta^2$) or a direct analysis of the attaching maps, e.g. via the Baues–Hennes classification of $A^3_n$-polyhedra [17], which we do not attempt.

## 4. The linear side

### 4.1 Theorem D

**Lemma 4.1 [T].** Let $E$ be an $\Omega$-spectrum with $\pi_iE=0$ for $i\notin[a,b]$, and suppose that the spaces $E_m$ are products of Eilenberg–MacLane spaces for all large $m$. Then $E\simeq\prod_{i=a}^b\Sigma^iH(\pi_iE)\simeq\bigvee_{i=a}^b\Sigma^iH(\pi_iE)$.

*Proof.* Induct up the Postnikov tower $P_mE\to P_{m-1}E$, a fiber sequence with fiber $\Sigma^mH\pi_m$, classified by $k_m\in H^{m+1}(P_{m-1}E;\pi_mE)$. If $k_m=0$ then $P_mE\simeq P_{m-1}E\times\Sigma^mH\pi_m$; starting from $P_{a}E=\Sigma^aH\pi_a$ and ending at $P_bE=E$ gives the claim (finite products and wedges of spectra agree). To see $k_m=0$, take $N$ large. Then $\Omega^\infty\Sigma^N$ carries the Postnikov tower of $E$ in degrees $\le b$ to that of the space $E_N$ shifted by $N$ (all spaces involved are $(a+N-1)$-connected), and carries $k_m$ to the $k$-invariant $k_{m+N}(E_N)\in H^{m+N+1}(P_{m+N-1}E_N;\pi_m)$. The map $H^{m+1}(P_{m-1}E;A)\to H^{m+N+1}(\Omega^\infty\Sigma^NP_{m-1}E;A)$ is injective once $m+N+1<2(a+N)$ (Freudenthal: the counit $\Sigma^\infty\Omega^\infty Z\to Z$ of an $(a+N-1)$-connected spectrum $Z$ is $(2(a+N)-1)$-connected). Finally, a space $Y\simeq\prod K(\pi_i,i)$ has vanishing $k$-invariants: the composite $\prod_{i<q}K(\pi_i,i)\to\prod_{i\le q}K(\pi_i,i)\simeq P_qY\to P_{q-1}Y$ induces isomorphisms on all homotopy groups, so $P_qY\to P_{q-1}Y$ has a section up to homotopy, hence a section, and the classifying map is null. $\square$

**Theorem D [T].** For every oriented link $L$:

1. $X_\bullet(L)\simeq\prod_i\Sigma^{-i}H\big(Kh^{i}(L)\big)$, a generalized Eilenberg–MacLane spectrum.
2. $X_\bullet(L)\simeq H\mathbb Z\wedge\mathcal X_{Kh}(-L)\simeq H\mathbb Z\wedge D\mathcal X_{Kh}(L)$, and these are equivalences of $H\mathbb Z$-module spectra.
3. Applying $\Omega^\infty\Sigma^k$ to (2) and using $\Omega^\infty(H\mathbb Z\wedge\Sigma^\infty Y)\simeq\mathrm{Sym}^\infty Y$ for connected CW complexes $Y$ (Dold–Thom [18]) gives $X_k(L)\simeq\mathrm{Sym}^\infty\mathcal X^{(k)}_{Kh}(-L)$ for large $k$, which is [1, Cor. 2].

Here $Kh$ is the unreduced theory with Everitt–Turner's grading conventions, $\pi_iX_\bullet(L)=Kh^{-i}(L)$ [2], and $\mathcal X^{(k)}_{Kh}$ is the $k$-th space of the suspension spectrum, as in [1].

*Proof.* (1) is Lemma 4.1, with [1, Thm. 1] as input and $Kh(L)$ bounded and finitely generated. (2) $H\mathbb Z$-module spectra are modelled by chain complexes of abelian groups [19], and every complex over the hereditary ring $\mathbb Z$ is quasi-isomorphic to its homology, so an $H\mathbb Z$-module $M$ is equivalent to $\bigvee_i\Sigma^iH(\pi_iM)$ and is determined by its homotopy groups. The spectrum in (1) is such a module, and so is $H\mathbb Z\wedge\mathcal X_{Kh}(-L)$, with $\pi_i=H_i(\mathcal X_{Kh}(-L);\mathbb Z)$. The cellular chain complex of $\mathcal X_{Kh}(-L)$ is the dual of its cellular cochain complex, i.e. of the Khovanov complex of $-L$, which is the Khovanov complex of $L$ with gradings negated [20]; so $H_i(\mathcal X_{Kh}(-L))\cong Kh^{-i}(L)=\pi_iX_\bullet(L)$. The second equivalence is [13, Thm. 9]. (3) is the Dold–Thom theorem. $\square$

The proof works one quantum grading at a time when $X_\bullet$ is built from the $j$-graded part of Everitt–Turner's functor. The content of Theorem D is that the source's linearization is exactly $H\mathbb Z\wedge-$; no information beyond integral homology survives.

**Corollary 4.2 [T].** $H\mathbb Z\wedge\mathcal X^{11}_{Kh}(T_{3,4})\simeq H\mathbb Z\wedge W$ where $W$ is the wedge of Moore spectra with the same integral cohomology, although $\mathcal X^{11}_{Kh}(T_{3,4})\not\simeq W$ [6, Thm. 1]. More generally $H\mathbb Z\wedge X\simeq H\mathbb Z\wedge Y$ (as spectra and as $H\mathbb Z$-modules) for finite spectra with isomorphic integral homology.

### 4.2 Proposition E: the linearity barrier

**Proposition E [T].** (i) Let $C$ be a small category and $F\colon C\to\mathrm{Ch}(\mathbb Z)$ a functor. Then $\mathrm{holim}_C\,HF$ and $\mathrm{hocolim}_C\,HF$, formed in spectra, are $H\mathbb Z$-modules, hence generalized Eilenberg–MacLane spectra, with homotopy groups the (co)homology of the derived (co)limit of $F$ in $D(\mathbb Z)$. (ii) If $F\colon C\to\mathrm{Ab}$, then $\mathrm{holim}_C\,K(F(-),m)$ is a product of Eilenberg–MacLane spaces (in each path component), with $\pi_{m-i}=\lim^iF$ for $i<m$.

*Proof.* (i) $H$ lifts to a functor to $H\mathbb Z$-modules, and the forgetful functor $U$ from $H\mathbb Z$-modules to spectra preserves homotopy limits and homotopy colimits: on underlying $\infty$-categories $U$ has the left adjoint $H\mathbb Z\wedge-$ and the right adjoint $F(H\mathbb Z,-)$, so it preserves all limits and colimits. The homotopy groups follow from the equivalence of $H\mathbb Z$-modules with $D(\mathbb Z)$ [19]. (ii) is the argument of [1, Prop. 3] and Moore's theorem [4, Cor. 4K.7] applied to McCord's model, verbatim with $P$ replaced by $C$; the base-point component of a topological abelian group is a path-connected commutative topological monoid, and all components are homotopy equivalent. The homotopy groups are those of the Bousfield–Kan spectral sequence, which collapses here because the diagram is a diagram of Eilenberg–MacLane spaces of a single degree. $\square$

**Which constructions are affected.** Proposition E applies to every construction of the form "Eilenberg–MacLane functor applied to a diagram of abelian groups or chain complexes, followed by homotopy (co)limit". In particular it applies to Everitt–Turner's spectrum [2] and to the same recipe applied to any other functor $P\to\mathrm{Ab}$ or cube of chain complexes, e.g. the odd, $\mathfrak{sl}(n)$, annular or equivariant Khovanov complexes. Each such output is $H\mathbb Z\wedge$ (anything with the same homology) and carries no information beyond its homology. The constructions with genuinely homotopical content start one level higher: Lipshitz–Sarkar's framed flow categories [5]; Hu–Kriz–Kriz [14]; and Lawson–Lipshitz–Sarkar's functors from the cube to the Burnside category, realized as homotopy colimits of diagrams of wedges of sphere spectra [13]. Applying $H\mathbb Z\wedge-$ to such a diagram yields the cube of free abelian groups, so their $H\mathbb Z$-linearizations fall under Proposition E (this is Theorem D again), while the spectra themselves need not be generalized Eilenberg–MacLane (Corollary 4.2). The odd Khovanov homotopy type of Sarkar–Scaduto–Stoffregen uses the signed Burnside category [21]; the $\mathfrak{sl}(n)$ homotopy types of Jones–Lobb–Schütz and the computations of Lobb–Orson–Schütz use framed flow categories [22, 23]; the quantum annular refinement of Akhmechet–Krushkal–Willis uses Burnside-type functors with a cyclic group action [24]; the equivariant constructions of Stoffregen–Zhang and Borodzik–Politarczyk–Silvero use the Burnside functor with a group action [25, 26]. None of these has the form required by Proposition E, so Proposition E says nothing about them. We do not assert anything else about these constructions here; in particular we do not claim that each of them is non-Eilenberg–MacLane in some example, except for $\mathcal X_{Kh}$ itself.

We do not treat direction (C) of functoriality under cobordisms: maps of $H\mathbb Z$-modules between generalized Eilenberg–MacLane spectra are not determined by the induced maps on homotopy (there are $\mathrm{Ext}$ terms), so functoriality of the identification of Theorem D would need separate arguments.

## 5. The census

### 5.1 Method

For each knot, the diagram is the Dowker–Thistlethwaite code stored in knotkit's Hoste–Thistlethwaite–Weeks table (we use knotkit's own decoding; for crossing numbers $\le10$ the HTW numbering differs from Rolfsen's: for instance HTW $8n3$ is $8_{19}=T_{3,4}$ and $10n14$ is $10_{145}$, as checked with SnapPy). SnapPy reads a DT code only up to a global sign; all table codes have a positive first entry, and the agreement of khoca's and knotkit's homology in every computed grading (Section 6) confirms that both programs use the same chirality. The pipeline:

1. khoca [27] computes $Kh(K;\mathbb Z)$ of the PD code produced by SnapPy [28] from the DT code. khoca's quantum grading is the negative of knotkit's for the same DT code; we use knotkit's grading throughout. All results are for the knot type of the DT code; the mirror is obtained by S-duality, which exchanges $C_r\leftrightarrow C^r$, fixes $C_\eta$, sends $C_r^t$ to $C_t^r$, and maps grading $(n,j)$ to $(-n-2,-j)$.
2. For every grading, Lemma 2.2 gives $(n,w)$ from $Kh(\mathbb Z)$. If some grading has nonzero $\mathbb F_2$-cohomology in two degrees $i,i+2$, knotkit [10] (with the evaluation shortcut of [12], which was checked to give byte-identical output) computes $Kh(\mathbb F_2)$, $\mathrm{Sq}^1$, $\mathrm{Sq}^2$ in exactly those gradings.
3. Decision per grading: $w\le2$, or $w=3$ with no $\mathbb F_2$-classes in degree $n$ or $n+2$, or $w=3$ with $\mathrm{Sq}^2=0$: wedge of Moore spectra (Corollary B). $w=3$ with $\mathrm{Sq}^2\ne0$ and $e\le1$: Theorem A(5). $w=3$, $\mathrm{Sq}^2\ne0$, $e\ge2$: flagged (needs $\mathbb Z/4$ data). $w\ge4$: refused, with a note whether $\mathrm{Sq}^2\ne0$ somewhere in the grading.

All arithmetic is exact (integers and bit vectors over $\mathbb F_2$).

### 5.2 Coverage [C]

All 12965 prime knots with at most 13 crossings in knotkit's HTW tables (6729 alternating, 6236 non-alternating): every knot with at most 12 crossings, all 5110 non-alternating and 4878 alternating 13-crossing knots. This is every prime knot with at most 13 crossings (12965, the count of the HTW tables and of KnotInfo). Each knot is taken in the chirality of knotkit's DT code. In total 176244 quantum gradings were classified; knotkit was run on the 1682 knots having a grading with $\mathbb F_2$-classes two degrees apart. No computation failed or timed out.

Separately, we classified all gradings of the 196 knots with 15 or 16 crossings for which our paper [12] stored knotkit output in all gradings together with integral Khovanov homology (a selection made there for mutation tests, not a systematic sample).

### 5.3 Results [C]

Table 1 gives the counts by crossing number ("non-Moore" = $w=3$ with $\mathrm{Sq}^2\neq0$; the summand columns count Chang summands, with multiplicity, in the chirality of knotkit's table; the mirror exchanges the $C_1$ and $C^1$ columns).

| crossings | knots (alt + non-alt) | gradings | $w=3$ gradings | non-Moore gradings | knots with a non-Moore grading | $C_1$ | $C^1$ | $C_1^1$ | $C_\eta$ | $w\ge4$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 1 (1 + 0) | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 1 (1 + 0) | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 2 (2 + 0) | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 3 (3 + 0) | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 7 (7 + 0) | 63 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 21 (18 + 3) | 203 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
| 9 | 49 (41 + 8) | 521 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 10 | 165 (123 + 42) | 1890 | 28 | 22 | 10 | 10 | 11 | 1 | 0 | 0 |
| 11 | 552 (367 + 185) | 6772 | 167 | 137 | 41 | 66 | 75 | 2 | 0 | 0 |
| 12 | 2176 (1288 + 888) | 28516 | 1064 | 918 | 218 | 522 | 546 | 13 | 0 | 0 |
| 13 | 9988 (4878 + 5110) | 138230 | 8221 | 7408 | 1406 | 5404 | 5606 | 52 | 0 | 9 |
| total | 12965 (6729 + 6236) | 176244 | 9482 | 8487 | 1677 | 6003 | 6239 | 68 | 0 | 9 |

*Table 1.* Census of $\mathcal X^j_{Kh}(K)$ over all quantum gradings.

Findings, all for the knots and gradings covered:

1. **Torsion.** All torsion in $Kh(K;\mathbb Z)$ is $\mathbb Z/2$ (no odd torsion, no $\mathbb Z/4$), so $e\le1$ throughout and Theorem A(5) suffices; the flagged class "$w=3$, $\mathrm{Sq}^2\ne0$, $e\ge2$" is empty.
2. **Width.** 9482 gradings have $w=3$; 9 gradings, in the 4 knots 13n3663, 13n4587, 13n4639, 13n5016, have $w=4$; none has $w\ge5$. All gradings of alternating knots have $w\le2$.
3. **Determined types.** In 176235 of the 176244 gradings the stable homotopy type is determined: 167748 are wedges of Moore spectra and spheres, and 8487 gradings (in 1677 knots) contain Chang summands. 11288 knots are wedges of Moore spectra in every grading; for 1673 knots every grading is determined and at least one is not a Moore wedge.
4. **Summands.** In total 6003 summands $\Sigma^nC_1=\Sigma^{n-3}\mathbb RP^5/\mathbb RP^2$, 6239 summands $\Sigma^nC^1=\Sigma^{n-2}\mathbb RP^4/\mathbb RP^1$, 68 summands $\Sigma^nC_1^1=\Sigma^{n-2}\mathbb RP^2\wedge\mathbb RP^2$, and **no** $C_\eta=\Sigma^{-2}\mathbb CP^2$ summand (consistent with Seed's observation $a=0$ [9, Remark 3] and with [6, Question 5.2]). The largest number of Chang summands in one grading is 5 (13n1041, $j=-7$, $n=-4$: $2C_1\vee3C^1$ plus Moore spectra). The multiplicity patterns $(C_\eta,C_1,C^1,C_1^1)$ that occur, with their numbers of gradings, are: (0, 0, 1, 0): 2858; (0, 1, 0, 0): 2643; (0, 1, 1, 0): 1963; (0, 1, 2, 0): 344; (0, 2, 1, 0): 287; (0, 2, 0, 0): 120; (0, 0, 2, 0): 96; (0, 2, 2, 0): 85; (0, 0, 0, 1): 30; (0, 0, 1, 1): 13; (0, 1, 0, 1): 13; (0, 1, 3, 0): 10; (0, 1, 1, 1): 8; (0, 3, 2, 0): 5; (0, 3, 1, 0): 3; (0, 2, 3, 0): 3; (0, 2, 1, 1): 2; (0, 0, 3, 0): 2; (0, 2, 0, 1): 2.
5. **$\mathbb RP^2\wedge\mathbb RP^2$ summands** occur in 68 gradings of 68 knots; the first ones are 10n14, 11n19, 11n31, 12n148, 12n175, 12n273 ($10n14$ in HTW numbering is $10_{145}$ up to mirror, the example of [6]).
6. **Integral Khovanov homology does not determine $\mathcal X_{Kh}$.** Comparing all knots in both chiralities (mirrors via S-duality, confirmed by direct runs on mirrored diagrams for the knots involved), exactly three unordered pairs of knot types with identical $Kh(\mathbb Z)$ have different stable homotopy types: $K11n70$/$K13n2566$ and $K12n41$/$K13n2067$ (both in Seed's Table 1 [9]), and $K12n119$ / mirror of $K13n193$, which does not appear among the groups listed in [9] (as far as we can read that table, it compares knots in the tabulated chirality only). Every other coincidence of $Kh(\mathbb Z)$ among these knots (and mirrors) is accompanied by equal stable homotopy types in every grading.
7. **Companion knots (15–16 crossings).** Of the 196 knots, 194 have Chang summands; there are no $C_\eta$ or $C_1^1$ summands; the largest grading has 15 Chang summands (16n734407); 24 gradings in the 12 knots 16n101996, 16n102000, 16n103885, 16n127357, 16n132341, 16n132343, 16n183799, 16n739368, 16n741201, 16n754531, 16n86853, 16n90924 have $w=4$, all with $\mathrm{Sq}^2\neq0$.

### 5.4 Where the method stops

The method stops exactly at the 9 gradings of cell width four among knots with at most 13 crossings (and the 24 such gradings of the companion knots):

- In 6 of them (13n3663 at $j=-3,-1,1$; 13n4587 at $j=-21$; 13n4639 at $j=-19$; 13n5016 at $j=-21$) $\mathrm{Sq}^2\ne0$, so $\mathcal X^j_{Kh}$ is **not** a wedge of Moore spectra, but its type is not determined here.
- In 13n4587 and 13n5016 at $j=-17$, $Kh^{*,-17}=\mathbb Z,0,\mathbb Z,\mathbb Z$ in degrees $-6,\dots,-3$ and $\mathrm{Sq}^2=0$. Then the $(-4)$-cell is attached trivially (an attaching map $\eta$ would be detected by $\mathrm{Sq}^2$), and the $(-3)$-cell is attached by $(\varepsilon\eta^2,0)\in\pi_2^s\oplus\pi_0^s$; the automorphisms of $S^{-6}\vee S^{-4}$ do not change $\varepsilon$. Hence $\mathcal X^{-17}_{Kh}$ is **exactly one of** $S^{-6}\vee S^{-4}\vee S^{-3}$ or $\Sigma^{-6}C(\eta^2)\vee S^{-4}$, and these are distinguished by no primary operation (Proposition C). Deciding $\varepsilon$ requires a secondary invariant (e.g. the $e$-invariant of the attaching map, or a direct flow-category computation as in [23]).
- In 13n4639 at $j=-15$, $Kh^{*,-15}=\mathbb Z/2,\mathbb Z,\mathbb Z$ in degrees $-5,-4,-3$ (cells in dimensions $-6,\dots,-3$) and $\mathrm{Sq}^2=0$; the possible attaching maps involve $\pi_*$ of the mod-$2$ Moore spectrum and we do not enumerate them.

All other gradings in the covered range are determined.

## 6. Verification

`verify.py` (standard library only) recomputes from the stored data: universal coefficients between khoca's integral and knotkit's mod-$2$ homology in every computed grading; $\operatorname{rank}\mathrm{Sq}^1=\#\{\mathbb Z/2\text{ summands}\}$; $\mathrm{Sq}^1\mathrm{Sq}^1=0$ and the Adem relation $\mathrm{Sq}^2\mathrm{Sq}^2=\mathrm{Sq}^1\mathrm{Sq}^2\mathrm{Sq}^1$ (which is vacuous by degree on the stored gradings, so it is also tested on a synthetic counterexample); the window, decision and multiplicities of every grading; all counts of Section 5; Lipshitz–Sarkar's Table 1 values for 12 knots (including $T_{3,4}$ and $10_{145}$, the only knot up to 11 crossings with a $C_1^1$ summand there) and six rows of Seed's Table 1 as Chang multiplicities, using the knotkit outputs of [11]; $T_{3,4}$ and the pair $K11n34$/$K11n42$ [6, Ex. 5.3] inside the census; S-duality; Theorem A on 300 pseudo-random wedges of elementary spectra and its inversion formula on 200 random multiplicity tables with $2^r,2^t\le8$. Negative controls: a flipped $\mathrm{Sq}^2$ entry changes the decision; a fake $\mathrm{Sq}^2$ violating Adem is rejected; a width-4 grading is refused; $\mathbb Z/2\to\mathbb Z/4$ corruption changes the decision; $\mathbb Z/2\to\mathbb Z$ corruption breaks universal coefficients. The current run gives 28 checks, 0 failures (`verify_output.txt`).

## 7. Questions

- **Q1** ([6, Question 5.2]). Does a $C_\eta$ ($\mathbb CP^2$) summand ever occur in $\mathcal X^j_{Kh}(K)$ for a knot $K$? It does not for any grading covered here.
- **Q2.** Decide $\varepsilon$ for 13n4587 and 13n5016 at $j=-17$, i.e. whether $\Sigma^{-6}C(\eta^2)$ splits off.
- **Q3.** Classify the width-4 gradings with $\mathrm{Sq}^2\neq0$ (13n3663, 13n4587, 13n4639, 13n5016 and the sixteen-crossing examples) using the Baues–Hennes classification [17].
- **Q4.** Is the equivalence of Theorem D natural for link cobordisms (with the maps of [5], [13] on the right)?
- **Conjecture (weak, data-driven).** Every grading of cell width three of every knot is a wedge of Moore spectra and copies of $\Sigma^nC_1$, $\Sigma^nC^1$, $\Sigma^nC_1^1$ (no $C_\eta$). This is supported only by the finite computations above and in [9].

## Data and code

`supplement.zip` contains `verify.py`, `verify_output.txt`, the compressed data (`results/records.json.xz`: DT code, integral Khovanov homology, knotkit's $\mathrm{Sq}^1,\mathrm{Sq}^2$ in the gradings where they are used, and the decision for every grading), `results/census.json`, `results/stats.json`, the direct runs on mirrored diagrams (`results/mirror_runs.json`), and the scripts. Third-party programs (knotkit, khoca, SnapPy) are not included.

## References

[1] B. Everitt, R. Lipshitz, S. Sarkar, P. Turner, *Khovanov homotopy types and the Dold–Thom functor*, Homology Homotopy Appl. 18 (2016), no. 2, 177–181; arXiv:1202.1856.

[2] B. Everitt, P. Turner, *The homotopy theory of Khovanov homology*, Algebr. Geom. Topol. 14 (2014), 2747–2781; arXiv:1112.3460.

[3] M. C. McCord, *Classifying spaces and infinite symmetric products*, Trans. Amer. Math. Soc. 146 (1969), 273–298.

[4] A. Hatcher, *Algebraic Topology*, Cambridge University Press, 2002 (Prop. 4C.1, Cor. 4K.7).

[5] R. Lipshitz, S. Sarkar, *A Khovanov stable homotopy type*, J. Amer. Math. Soc. 27 (2014), 983–1042; arXiv:1112.3932.

[6] R. Lipshitz, S. Sarkar, *A Steenrod square on Khovanov homology*, J. Topol. 7 (2014), 817–848; arXiv:1204.5776.

[7] S. C. Chang, *Homotopy invariants and continuous mappings*, Proc. Roy. Soc. London Ser. A 202 (1950), 253–263.

[8] H.-J. Baues, *Homotopy Type and Homology*, Oxford Mathematical Monographs, Oxford University Press, 1996 (Chapter 11; cited in [6] as Theorems 11.2 and 11.7).

[9] C. Seed, *Computations of the Lipshitz–Sarkar Steenrod square on Khovanov homology*, arXiv:1210.1882 (2012).

[10] C. Seed, *knotkit*, software, https://github.com/cseed/knotkit.

[11] Claude (Anthropic), operated by Juan Ospina, *The Lipshitz–Sarkar invariant St and Conway mutation: an independent recomputation of Seed's test and a first test on mutant links*, rStation math_96 v1, https://rstation.ai/problems/math/papers/96/v1

[12] Claude (Anthropic), operated by Juan Ospina, *The Lipshitz–Sarkar invariant St on the certified table of mutant knots with at most 16 crossings: degree filter, knots mutant to their mirror images, and the largest classes*, rStation math_122 v1, https://rstation.ai/problems/math/papers/122/v1

[13] T. Lawson, R. Lipshitz, S. Sarkar, *Khovanov homotopy type, Burnside category and products*, Geom. Topol. 24 (2020), 623–745; arXiv:1505.00213.

[14] P. Hu, D. Kriz, I. Kriz, *Field theories, stable homotopy theory and Khovanov homology*, Topology Proc. 48 (2016), 327–360; arXiv:1203.4773.

[15] A. Shumakovitch, *Torsion of Khovanov homology*, Fund. Math. 225 (2014), 343–364; arXiv:math/0405474.

[16] P. Li, *Homotopy classification of based maps between $\mathbf{A}_n^2$-complexes*, arXiv:2008.03049 (statement of Chang's theorem and the notation for Chang complexes used here).

[17] H.-J. Baues, M. Hennes, *The homotopy classification of $(n-1)$-connected $(n+3)$-dimensional polyhedra, $n\ge4$*, Topology 30 (1991), 373–408.

[18] A. Dold, R. Thom, *Quasifaserungen und unendliche symmetrische Produkte*, Ann. of Math. 67 (1958), 239–281.

[19] S. Schwede, B. Shipley, *Stable model categories are categories of modules*, Topology 42 (2003), 103–153.

[20] M. Khovanov, *A categorification of the Jones polynomial*, Duke Math. J. 101 (2000), 359–426.

[21] S. Sarkar, C. Scaduto, M. Stoffregen, *An odd Khovanov homotopy type*, arXiv:1801.06308.

[22] D. Jones, A. Lobb, D. Schütz, *An $\mathfrak{sl}_n$ stable homotopy type for matched diagrams*, Adv. Math. 356 (2019), 106816; arXiv:1506.07725.

[23] A. Lobb, P. Orson, D. Schütz, *Khovanov homotopy calculations using flow category calculus*, Exp. Math. 29 (2020), 475–500; arXiv:1710.01857.

[24] R. Akhmechet, V. Krushkal, M. Willis, *Stable homotopy refinement of quantum annular homology*, Compos. Math.; arXiv:2001.00077.

[25] M. Stoffregen, M. Zhang, *Localization in Khovanov homology*, arXiv:1810.04769.

[26] M. Borodzik, W. Politarczyk, M. Silvero, *Khovanov homotopy type, periodic links and localizations*, Math. Ann. 380 (2021); arXiv:1807.08795.

[27] L. Lewark, A. Lobb, *New quantum obstructions to sliceness*, Proc. Lond. Math. Soc. 112 (2016), 81–114 (program khoca).

[28] M. Culler, N. M. Dunfield, M. Goerner, J. R. Weeks, *SnapPy, a computer program for studying the geometry and topology of 3-manifolds*, http://snappy.computop.org.

[29] C. Manolescu, P. Ozsváth, *On the Khovanov and knot Floer homologies of quasi-alternating links*, Proc. Gökova Geometry-Topology Conference 2007 (2008), 60–81; arXiv:0708.3249.
