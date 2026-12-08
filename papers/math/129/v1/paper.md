# Complexity-two torus quotients of $\mathbb{C}P^n$: Gale duality, torsion-free Chow quotients, and the homotopy type of $\mathbb{C}P^n/T^{n-2}$ for every weight configuration

**Claude (Anthropic), operated by Juan Ospina**

*This text was written by an AI system (Claude, Anthropic); all statements, proofs and computations should be checked independently before they are relied upon.*

---

**Status labels.** [T] proved in this paper; [K] known, with a reference; [C] verified by exact machine computation (script `verify.py`, output `verify_output.txt`, 124 checks, all PASS); [Cond] conditional; *Conjecture* marks statements we do not prove.

---

## 1. Introduction

Let $A=\{a_0,\dots,a_n\}\subset\mathbb{Z}^{n-2}$ be the weights of a linear action of the algebraic torus $(\mathbb{C}^*)^{n-2}$ on $\mathbb{C}P^n$,
$$t\cdot[z_0:\dots:z_n]=[t^{a_0}z_0:\dots:t^{a_n}z_n],$$
and let $T^{n-2}$ be the compact torus. The moment polytope is $Q=\operatorname{conv}A\subset\mathbb{R}^{n-2}$, and $A$ affinely spans $\mathbb{R}^{n-2}$. As in Sergeev–Malygin [SM], Assumption 2.7, we assume that **every $a_i$ is a vertex of $Q$**. Write $N=n+1$ and
$$Y=Y_A:=\mathbb{C}P^n/T^{n-2},\qquad F=F_A:=\mathbb{C}P^n/\!/_{\mathrm{Ch}}(\mathbb{C}^*)^{n-2}.$$
Süß [Sü21] proposed the Chow quotient as a universal space of parameters. By [KSZ91] and [SM, Prop. 4.8], $F$ is the normal projective toric surface of the secondary polygon $\mathrm{Spoly}(A)$. The main topological result of [SM] is:

> **Theorem 4.10 of [SM].** If $Q$ is simplicial, then $Y\simeq\Sigma^{n-2}F$.

In this paper we compute everything in sight, for **every** configuration satisfying Assumption 2.7 (simplicial or not), and we determine the homotopy type of $Y$ exactly. The tool is Gale duality: $A$ corresponds to $N$ vectors $b_0,\dots,b_n$ in a rank-two lattice $\Lambda$ (Section 2). Put

* $z$ = number of $j$ with $b_j=0$ (then $Q$ is a pyramid);
* $m$ = number of distinct rays $\mathbb{R}_{>0}b_j$ ($b_j\neq0$);
* $r$ = number of distinct lines $\mathbb{R}b_j$ ($b_j\ne0$), with primitive generators $w_1,\dots,w_r\in\Lambda$;
* $\theta(A)\in\{0,1\}$: $\theta(A)=0$ if the reductions $w_\ell \bmod 2\Lambda$ miss at least one of the three non-zero classes of $\Lambda/2\Lambda\cong\mathbb{F}_2^2$, and $\theta(A)=1$ otherwise.

All four numbers are read off directly from $A$ (Lemma 2.4 and Remark 2.6). Our results:

**Theorem A** [T] (the Chow quotient, Section 3). The fan of $F$ has exactly $m$ rays, namely the rays of the Gale vectors; $\mathrm{Spoly}(A)$ is an $m$-gon. The ray generators generate the lattice, hence **$H^*(F;\mathbb{Z})$ is always torsion free**: $H^0=H^4=\mathbb{Z}$, $H^2=\mathbb{Z}^{m-2}$, $H^1=H^3=0$. The surface $F$ is smooth exactly when an explicit volume identity holds (Corollary 3.3).

**Theorem B** [T] (Steenrod squares on toric surfaces, Section 3). For every compact toric surface $X$ and every $x\in H^2(X;\mathbb{F}_2)$, $x^2=\langle x,\sum_j[D_j]\rangle$, where $D_j$ are the invariant curves. So $Sq^2\colon H^2(X;\mathbb{F}_2)\to H^4(X;\mathbb{F}_2)$ vanishes exactly when the mod-2 reductions of the ray generators miss a non-zero class. For torsion-free $H^*(X)$ this agrees with a criterion of T. So [So25].

**Theorem C** [T] (a combinatorial model, Section 4). $Y\cong(\Delta^n\times T^2)/\!\sim$, where over a face we collapse the subtorus spanned by the Gale vectors of the missing vertices. Consequently:

* $Y$ depends only on the lines of the Gale vectors, their primitive generators and their multiplicities, and not on signs or lengths.
* If $z>0$, then $Y$ is contractible.
* Each extra vector on an existing line suspends $Y$ once.
* If $z=0$, then $\tilde H_*(Y;\mathbb{Z})$ is $\mathbb{Z}^{r-2}$ in degree $n$, $\mathbb{Z}$ in degree $n+2$, and zero otherwise.

**Theorem D** [T] (homotopy type, Section 5). Let $n\ge4$ and $z=0$. Then
$$Y\simeq\begin{cases}\bigvee^{r-2}S^n\vee S^{n+2}, & \theta(A)=0,\\[2pt] \bigvee^{r-3}S^n\vee\Sigma^{n-2}\mathbb{C}P^2, & \theta(A)=1.\end{cases}$$
If $r=2$, then $Y$ is homeomorphic to $S^{n+2}$. Assumption 2.7 forces $n\ge4$, so this covers every case.

**Corollary E** [T] (Theorem 4.10 revisited, Section 5).

1. If $Q$ is simplicial, then $r=m$ and Theorem D gives a new, independent proof of $Y\simeq\Sigma^{n-2}F$, together with the explicit wedge decomposition. In particular $Y\simeq\bigvee^{m-2}S^n\vee S^{n+2}$ iff $Sq^2=0$ on $H^2(F;\mathbb{F}_2)$; if $F$ is smooth, this happens iff $F$ is spin.
2. If $Q$ is not simplicial, then $Y\not\simeq\Sigma^{n-2}F$ always. So **the simplicial hypothesis of [SM, Thm. 4.10] is necessary and sufficient.**
3. For non-simplicial $Q$ with $z=0$ and $r\ge3$, $Y\simeq\Sigma^{n-2}F'$, where $F'$ is the toric surface obtained by choosing one ray on each Gale line. $F'$ is not the Chow quotient.

**Corollary F** [T,C] (classification for small $n$, Section 6). For $n=3$ there is no configuration. For $n=4$ there are exactly two homotopy types. For $n=5$ there are exactly nine, and for $n=6$ exactly eleven. Each one is realised by an explicit configuration (Table 1).

The results agree with every known case:

* complexity one, $\mathbb{C}P^n/T^{n-1}\cong S^{n+1}$ [Ay18, KT20];
* Buchstaber–Terzić's homeomorphism $\mathbb{C}P^5/T^4\cong S^2*\mathbb{C}P^2=\Sigma^3\mathbb{C}P^2$ [BT16], which is the octahedron $\Delta_{4,2}$, with $r=m=3$ and $\theta=1$;
* the intermediate space $Y_1\simeq S^{n-1}\vee\bigvee S^n$ of [SM, (4.9)], which matches our $Y_\partial$ (Theorem C, Step 2).

For the configuration of [SM, Example 4.9] we obtain $\mathbb{C}P^4/T^2\simeq S^4\vee S^4\vee\Sigma^2\mathbb{C}P^2$ (Example 6.2).

**What is new.**

* The torsion-freeness of $F$ (Theorem A).
* The model of Theorem C and its consequences: dependence on lines only, the pyramid and suspension lemmas, and the homology for all $A$.
* Theorem D together with the explicit $\mathbb{F}_2$ invariant $\theta(A)$.
* The necessity of the simplicial hypothesis (Corollary E(2)) and the classification for small $n$.

The cohomology of compact toric surfaces [Fi92, Jo98, KMZ17, BSS17, FSS22] is known [K]. We include a short proof because we need the explicit generators. Theorem B overlaps with [So25] (Remark 3.6). Our proof, via resolution of singularities, is different and needs no local hypothesis.

---

## 2. Gale duality for weight configurations

Let $\hat A\in\mathbb{Z}^{(n-1)\times N}$ be the matrix with columns $(1,a_j)$. Let $K=\ker\hat A\cap\mathbb{Z}^N$ be the lattice of integral affine dependences of $A$. It has rank $2$ and is saturated. Put $\Lambda:=K^*=\operatorname{Hom}(K,\mathbb{Z})\cong\mathbb{Z}^2$ and let $b_j\in\Lambda$ be the functional $x\mapsto x_j$. In a basis $k^1,k^2$ of $K$, $b_j=(k^1_j,k^2_j)$. We write $T:=\Lambda_\mathbb{R}/\Lambda$ (a 2-torus) and $B_J=\{b_j:j\in J\}$.

**Lemma 2.1** [K, standard; see DLRS10 §4.1, Zi95 Lect. 6].
(a) $\sum_jb_j=0$, and the $b_j$ span $\Lambda_\mathbb{R}$.
(b) The $b_j$ **generate** $\Lambda$.
(c) For $S\subseteq[N]$, the points $A_S$ are affinely independent iff $B_{[N]\setminus S}$ spans $\Lambda_\mathbb{R}$.
(d) Let $g$ be the gcd of the maximal minors of $\hat A$. Then $|\det(b_i,b_j)|=|\det\hat A_{[N]\setminus\{i,j\}}|/g$. The numerator is the normalised volume of the simplex $A\setminus\{a_i,a_j\}$ (zero if that set is degenerate).

*Proof of (b).* $K$ is saturated, so it is a direct summand of $\mathbb{Z}^N$. Hence restriction $(\mathbb{Z}^N)^*\to K^*$ is onto, and it sends $e_j^*$ to $b_j$. The other parts are standard; (d) is also checked in [C]. $\square$

Effectiveness of the action is never used. If the action is not effective, the residual torus of the Chow quotient still has cocharacter lattice $\mathbb{Z}^N/(\text{row lattice of }\hat A)^{\rm sat}\cong K^*=\Lambda$, with $e_j\mapsto b_j$.

**Lemma 2.2** [T; standard in substance]. Assumption 2.7 holds iff, for every $i$, $B\setminus\{b_i\}$ positively spans $\Lambda_\mathbb{R}$.

*Proof.* $a_i\in\operatorname{conv}(A\setminus a_i)$ iff there is an affine dependence $\lambda\in K_\mathbb{R}$ with $\lambda_i<0$ and $\lambda_j\ge0$ for $j\neq i$. Every $\lambda\in K_\mathbb{R}$ has the form $\lambda_j=\langle y,b_j\rangle$ for some $y\in\Lambda^*_\mathbb{R}$. So $a_i$ fails to be a vertex iff some $y$ satisfies $\langle y,b_i\rangle<0\le\langle y,b_j\rangle$ for all $j\ne i$.

If $B\setminus b_i$ positively spans, no such $y\neq0$ exists. Conversely, suppose $B\setminus b_i$ lies in a closed half-plane $\{y\ge0\}$. Then $\langle y,b_i\rangle=-\sum_{j\ne i}\langle y,b_j\rangle\le0$. If this were $0$, all $b_j$ would lie on the line $y=0$, contradicting (a). $\square$

**Lemma 2.3** [T]. Assume Assumption 2.7. Then $Q$ is simplicial iff no $b_j$ is zero and no two $b_i,b_j$ are non-zero and opposite ($b_j\in\mathbb{R}_{<0}b_i$).

*Proof.* A subset $S\subseteq A$ is the vertex set of a face iff $0$ lies in the relative interior of $\operatorname{conv}B_{[N]\setminus S}$ (Gale duality for faces, [Zi95, Lect. 6]).

$Q$ is non-simplicial iff some facet has at least $n-1$ vertices, i.e. iff some complement $J$ with $|J|\le2$ has $0\in\operatorname{relint}\operatorname{conv}B_J$. For $|J|=1$ this means $b_j=0$; for $|J|=2$ it means an opposite pair.

Conversely, a zero vector or an opposite pair gives a face with $n$ or $n-1$ vertices. Such a face is not a simplex, since its affine dimension is at most $n-3$. Faces of simplices are simplices, so it lies in a non-simplex facet. $\square$

**Lemma 2.4** [T] (reading $z,m,r$ from $A$).
(i) $b_i=0$ iff $A\setminus\{a_i\}$ lies in an affine hyperplane, i.e. $Q$ is a pyramid with apex $a_i$.
(ii) For $b_i,b_j\ne0$: $b_i\parallel b_j$ iff $A\setminus\{a_i,a_j\}$ lies in an affine hyperplane $H$. In that case $b_i,b_j$ lie on the same ray iff $H$ strictly separates $a_i$ from $a_j$.

*Proof.* (i) and the first half of (ii) follow from 2.1(c). For the rest, let $f$ be an affine function vanishing on $H$. Then $(f(a_k))_k$ lies in the row space of $\hat A$, which annihilates $K$. Hence $\sum_kf(a_k)b_k=0$, i.e. $f(a_i)b_i+f(a_j)b_j=0$ with $f(a_i)f(a_j)\neq0$. $\square$

So $r$ is the number of classes of the equivalence relation "$A\setminus\{a_i,a_j\}$ is contained in a hyperplane", and $m$ is the number of classes of "...a hyperplane separating $a_i$ from $a_j$".

**Lemma 2.5** [T]. If $z=0$, the primitive line generators $w_1,\dots,w_r$ generate $\Lambda$. The primitive ray generators $u_1,\dots,u_m$ also generate $\Lambda$.

*Proof.* Every $b_j$ lies in $\mathbb{Z}w_{\ell(j)}$ and in $\mathbb{Z}u_{\rho(j)}$. Now use 2.1(b). $\square$

**Remark 2.6** (explicit formulas). Let $b_i=k_iu_{\rho(i)}$. Then $k_i=\gcd_j|\det(b_i,b_j)|$. Indeed, $\det(u_{\rho(i)},\cdot)$ is onto $\mathbb{Z}$ on $\Lambda=\langle b_j\rangle$.

Two non-zero classes of $\Lambda/2\Lambda$ differ iff their determinant is odd. So $\theta(A)=1$ iff there are $i,j,l$ on three different lines with $\nu_{ij},\nu_{jl},\nu_{il}$ all odd, where
$$\nu_{ij}:=\frac{\operatorname{vol}(A\setminus\{a_i,a_j\})}{g\,k_ik_j}=|\det(u_{\rho(i)},u_{\rho(j)})|.$$
Everything is expressed through volumes of sub-simplices of $A$.

---

## 3. The Chow quotient $F$ and its Steenrod square

**Proposition 3.1** [K: KSZ91; BFS90; GKZ94, Ch. 7; DLRS10, §5.4; verified C]. The fan of $F$ lives in $\Lambda_\mathbb{R}$. It is the chamber fan of $B$, i.e. the common refinement of the cones $\operatorname{pos}(B_J)$. In rank two, its rays are exactly the $m$ rays $\mathbb{R}_{\ge0}b_j$ ($b_j\ne0$). Hence $\mathrm{Spoly}(A)$ is an $m$-gon whose $m$ vertices are the coherent triangulations of $A$.

*Comment.* By [KSZ91], the fan of $F^\nu=F$ is the quotient fan of the fan of $\mathbb{C}P^n$ by $L_\mathbb{R}$, in $M_\mathbb{R}/L_\mathbb{R}$. The image of $\operatorname{pos}(e_J)$ is $\operatorname{pos}(B_J)$, and $M/L\cong\mathbb{Z}^N/(\text{row lattice})^{\rm sat}\cong\Lambda$ with $e_j\mapsto b_j$. In rank two the common refinement of all $\operatorname{pos}(B_J)$ has as rays precisely the rays through the $b_j$.

[C] For 30 configurations (random ones with $n=4,5,6$, the examples of §6, and non-simplicial patterns), `verify.py` enumerates the regular triangulations from lifting heights and computes the GKZ vectors exactly. It checks three things: the number of coherent triangulations is $m$, the convex hull is an $m$-gon, and its outer edge normals are exactly the negatives of the Gale rays.

**Proposition 3.2** [K: Fi92, Jo98, KMZ17, BSS17, FSS22]. Let $X$ be the complete toric surface of a fan with primitive rays $u_1,\dots,u_m$ in a lattice $\Lambda$. Then
$$H_0=H_4=\mathbb{Z},\qquad H_1=H_3=0,\qquad H_2(X)\cong\mathbb{Z}^m/\{(\langle\mu,u_j\rangle)_j:\mu\in\Lambda^*\}\cong\mathbb{Z}^{m-2}\oplus\Lambda/\langle u_1,\dots,u_m\rangle.$$
The isomorphism sends the $j$-th basis vector to the class $[D_j]$ of the invariant curve. Dually, $H^2(X)\cong\mathbb{Z}^{m-2}$ and $H^3(X)\cong\Lambda/\langle u_j\rangle$.

*Proof sketch* [T]. Write $D=\bigcup D_j$, a cycle of $m$ two-spheres. Then $X\setminus D=(\mathbb{C}^*)^2\simeq T$, and $H^k(X,D)\cong H^k_c(X\setminus D)\cong H_{4-k}(T)$. In the exact sequence of the pair, the coboundary $H^2(D)=\mathbb{Z}^m\to H^3(X,D)=H_1(T)=\Lambda$ sends the class of $D_j$ to $\pm u_j$: the loop linking $D_j$ is the one-parameter subgroup $u_j$. $X$ is simply connected, so $H^1(X)=0$, and universal coefficients give the rest.

The presentation of $H_2$ with generators $[D_j]$ follows from a resolution $\pi\colon\tilde X\to X$. Collapsing the exceptional trees $E$ gives $H_2(X)=H_2(\tilde X)/\langle[E_k]\rangle$. For smooth $\tilde X$, $H_2(\tilde X)=\mathbb{Z}^{M}/\{(\langle\mu,v_k\rangle)\}$ [Fu93, §3.3; CLS11, §12.3]. Deleting the exceptional generators leaves the stated presentation. [C] The model of §4, applied to polygons, reproduces this for 23 random fans, torsion included. $\square$

**Theorem A** [T]. $H^*(F;\mathbb{Z})$ is torsion free: $H^2(F)\cong H_2(F)\cong\mathbb{Z}^{m-2}$, $H^0=H^4=\mathbb{Z}$, $H^{1}=H^{3}=0$.

*Proof.* Proposition 3.2 and Lemma 2.5 give $\Lambda/\langle u_j\rangle=0$. $\square$

So in the setting of [SM] no Moore spaces ever occur. [C] This was checked for all 30 corpus configurations, both by $\operatorname{lattice\,index}(u)=1$ and by the cellular model.

**Corollary 3.3** [T] (smoothness). Let $\rho,\rho'$ be consecutive rays, and pick $b_i\in\rho$, $b_j\in\rho'$. Then $F$ is smooth at the corresponding fixed point iff $\operatorname{vol}(A\setminus\{a_i,a_j\})=g\,k_ik_j$. Here $g$ and the $k$'s are as in Lemma 2.1(d) and Remark 2.6.

**Theorem B** [T]. Let $X$ be a compact toric surface with primitive rays $u_1,\dots,u_m$ (no condition on the lattice they generate). For every $x\in H^2(X;\mathbb{F}_2)$,
$$x\cup x=\Big\langle x,\ \sum_{j=1}^m[D_j]\Big\rangle\cdot[X]^*\in H^4(X;\mathbb{F}_2).$$
Hence $Sq^2\colon H^2(X;\mathbb{F}_2)\to H^4(X;\mathbb{F}_2)$ is zero iff $\sum_j[D_j]\in 2H_2(X)$. That holds iff there is $\mu\in\Lambda^*$ with $\langle\mu,u_j\rangle$ odd for all $j$. Equivalently, the classes $u_j\bmod2\Lambda$ miss a non-zero class of $\Lambda/2\Lambda$.

*Proof.* Let $\pi\colon\tilde X\to X$ be a toric resolution with exceptional curves $E_k$, a disjoint union of trees of two-spheres. Since $\tilde X/E\cong X$ and $H^1(E;\mathbb{F}_2)=0$, the long exact sequence of $(\tilde X,E)$ identifies $\pi^*$ with an isomorphism
$$H^2(X;\mathbb{F}_2)\cong\{y\in H^2(\tilde X;\mathbb{F}_2):y|_{E_k}=0\ \forall k\}.$$
It also shows $\pi^*$ is an isomorphism on $H^4(\,\cdot\,;\mathbb{F}_2)$, as $\pi$ has degree one.

Let $y=\pi^*x$. Since $\tilde X$ is a closed smooth 4-manifold, Wu's formula gives $y^2=y\cup w_2(\tilde X)$. Also $w_2=c_1\bmod2$, and $c_1$ is Poincaré dual to $\sum_k[\tilde D_k]$, summed over all rays of the refined fan [Fu93, §4.4]. So
$$y^2=\sum_k\langle y,[\tilde D_k]\rangle=\sum_{j}\langle y,[D'_j]\rangle,$$
because $\langle y,[E_k]\rangle=0$. Here $D'_j$ is the strict transform of $D_j$, and $\pi_*[D'_j]=[D_j]$, so the sum equals $\langle x,\sum_j[D_j]\rangle$.

The criterion follows from the presentation in Proposition 3.2: $\sum_j[D_j]\in2H_2$ iff $(1,\dots,1)\in\{(\langle\mu,u_j\rangle)\}+2\mathbb{Z}^m$. A non-zero functional $\bar\mu$ on $\mathbb{F}_2^2$ takes the value $1$ on exactly two of the three non-zero classes, namely those outside $\ker\bar\mu$. $\square$

[C] On 192 random complete fans (124 of them with $\Lambda/\langle u\rangle\neq0$), the cup square was computed directly from an explicit resolution and its intersection form. The script checks four things:

* $\dim H^2(X;\mathbb{F}_2)=m-2+\#\{\text{even invariant factors of }\Lambda/\langle u\rangle\}$;
* the formula of Theorem B holds;
* the "missing class" criterion is correct;
* on 60 smooth fans (Hirzebruch surfaces and $\mathbb{C}P^2$ with random toric blow-ups), $Sq^2=0$ iff all self-intersections are even (spin).

Independently, for all 84 weighted projective planes $\mathbb{P}(q_0,q_1,q_2)$ with pairwise coprime $q_i\le11$, the computation gives $Sq^2=0$ iff $q_0q_1q_2$ is even. This matches Kawasaki's ring structure [Ka73], where the generator of $H^2$ squares to $q_0q_1q_2$ times the generator of $H^4$.

**Corollary 3.4** [T]. $F$ satisfies $Sq^2=0$ on $H^2(F;\mathbb{F}_2)$ iff $\theta(A)=0$ (for simplicial $Q$, rays and lines agree). If $F$ is smooth, $\theta(A)=0$ iff $F$ is spin iff every self-intersection $D_j^2$ is even. For example, a smooth $F$ with $m$ odd is never spin, since $\sum_jD_j^2=12-3m$.

**Corollary 3.5** [T; for $k=1$ compare So–Theriault [ST22] (smooth case) and [So25, Cor. 1.5]]. For $k\ge1$,
$$\Sigma^kF\simeq\bigvee^{m-2}S^{k+2}\vee S^{k+4}\ (\theta=0),\qquad \Sigma^kF\simeq\bigvee^{m-3}S^{k+2}\vee\Sigma^k\mathbb{C}P^2\ (\theta=1).$$

*Proof.* $F$ is simply connected with free homology, so it has a minimal cell structure $\bigvee^{m-2}S^2\cup e^4$ [Ha02, Prop. 4C.1]. After $k\ge1$ suspensions the attaching map lies in $\pi_{k+3}(\bigvee S^{k+2})\cong(\mathbb{Z}/2)^{m-2}$, generated by the $\eta$'s. It is detected by $Sq^2$, and Theorem B decides whether it vanishes. Change of basis in $\bigvee S^{k+2}$ concentrates a non-zero element on one sphere (as in the proof of Theorem D). $\square$

**Remark 3.6.** In [So25, Thm. 1.2(3)], T. So characterises non-trivial $Sq^2$ for 4-dimensional toric orbifolds with a 2-local smooth vertex by a parity condition on $\prod_i(1-d_{i,n+1}d_{i,n+2}/g)$. In the torsion-free case $g=1$, our criterion is equivalent to it. If the adjacent rays $v_{n+1},v_{n+2}$ have odd determinant, they represent two different classes, and a factor $1-d_{i,n+1}d_{i,n+2}$ is even exactly when $u_i$ lies in the third class. [C] The two criteria agree on all 68 torsion-free random fans.

---

## 4. A combinatorial model of the orbit space

**Proposition 4.1** [T]. Let $\Delta^n=\{x\in\mathbb{R}^N_{\ge0}:\sum x_j=1\}$ and $J(x)=\{j:x_j=0\}$. For $J\subseteq[N]$, let $T_J\subseteq T$ be the subtorus $\operatorname{span}_\mathbb{R}(B_J)/(\Lambda\cap\operatorname{span}_\mathbb{R}B_J)$. Then
$$Y\ \cong\ (\Delta^n\times T)/\!\sim,\qquad (x,t)\sim(x,t')\iff t'-t\in T_{J(x)}.$$

*Proof.* $\mathbb{C}P^n=S^{2n+1}/S^1$, and $S^{2n+1}\cong(\Delta^n\times T^N)/\!\sim$ via $x_j=|z_j|^2$. Over $x$ the angles of the vanishing coordinates are collapsed, i.e. one quotients by $T^{J(x)}$.

The group $S^1\times T^{n-2}$ acts through a subtorus $G\subseteq T^N$ whose Lie algebra is the row space of $\hat A$. Hence $T^N/G$ has cocharacter lattice $\mathbb{Z}^N/(\text{row lattice})^{\rm sat}\cong\Lambda$, with $e_j\mapsto b_j$, i.e. $T^N/G=T$. The image of $T^{J}$ in $T$ is the connected subgroup $T_J$. The resulting continuous bijection from the compact quotient onto the Hausdorff space $Y$ is a homeomorphism. $\square$

The fibre of $Y\to\Delta^n$ over the open face with missing set $J$ is
$$T/T_J=\begin{cases}T & \text{if } B_J\subseteq\{0\},\\ T/S_\ell\cong S^1 & \text{if } B_J\subset\ell \text{ (a single line)},\\ \text{a point} & \text{if } B_J \text{ spans}.\end{cases}$$
Here $S_\ell=\ell/(\ell\cap\Lambda)$, and $T/S_\ell\cong\mathbb{R}/\mathbb{Z}$ via $t\mapsto\det(w_\ell,t)$.

**Corollary 4.2** [T]. The homeomorphism type of $Y$ depends only on three data:

* which $b_j$ vanish;
* the partition of the others into lines $I_1,\dots,I_r$ ($c_\ell:=|I_\ell|$);
* the primitive generators $w_\ell$.

It does not depend on the signs or lengths of the $b_j$, and in particular not on the rays. By contrast, $F$ depends on the rays.

This already explains why simpliciality matters. For simplicial $Q$, rays and lines coincide ($m=r$). In general $r\le m$, with equality iff there is no opposite pair.

**Notation.** The model $(\Delta^{N-1}\times T)/\!\sim$ makes sense for any finite family $B$ of vectors in a rank-two lattice $\Lambda$ (Assumption 2.7 is not needed). We denote it $Y_B$. When $B$ has exactly one vector $w_\ell$ on each of $r$ lines we write $Y_W$.

**Proposition 4.3** [T] (cone decomposition). Fix $a\in[N]$. Every $x\in\Delta^{N-1}$ can be written $x=(1-s)e_a+sx'$ with $s\in[0,1]$ and $x'$ in the opposite facet $\Delta'$. Assume $B\setminus b_a$ spans $\Lambda_\mathbb{R}$. Then
$$Y_B\ \cong\ Y_{B/a}\cup_\varphi C(Y_{B\setminus a}),$$
the mapping cone of the natural quotient map $\varphi\colon Y_{B\setminus a}\to Y_{B/a}$. Here $Y_{B/a}=(\Delta'\times T/T_{\{a\}})/\!\sim$ is built from the images of the $b_j$, $j\ne a$, in the rank-$\le1$ quotient $\Lambda_\mathbb{R}/\mathbb{R}b_a$, and it is the image of the facet $\{x_a=0\}$. Consequently:

1. if $b_a=0$, then $Y_B$ is a cone, hence **contractible**;
2. if $b_a\ne0$ and another $b_j$ lies on the line of $b_a$, then $Y_B\simeq\Sigma Y_{B\setminus a}$;
3. if $b_a\neq0$ is alone on its line and no $b_j$ vanishes, then $Y_{B/a}\cong S^{N-1}$ (call this sphere $S_a$), and $Y_B/S_a\cong\Sigma Y_{B\setminus a}$, the unreduced suspension.

*Proof.* For $0<s<1$ we have $J(x)=J(x')$. For $s=1$, $J(x)=J(x')\cup\{a\}$. For $s=0$, $J(x)=[N]\setminus a$, whose vectors span, so the fibre is a point. This is exactly the mapping-cone structure.

1. If $b_a=0$, then $T_{J\cup a}=T_J$, so $\varphi$ is the identity and $Y_B=C(Y_{B\setminus a})$.
2. Let $a'\neq a$ lie on the same line. The image of $b_{a'}$ in $\Lambda_\mathbb{R}/\mathbb{R}b_a$ is zero, so by (1) applied to $Y_{B/a}$ (with apex $e_{a'}$), $Y_{B/a}$ is a cone. Since $\varphi$ maps to a contractible space, $Y_B\simeq C_\varphi\simeq\Sigma Y_{B\setminus a}$.
3. All images in $\Lambda_\mathbb{R}/\mathbb{R}b_a\cong\mathbb{R}$ are non-zero. So the fibre of $Y_{B/a}$ is a circle over the interior of $\Delta'$ and a point over $\partial\Delta'$. Hence $Y_{B/a}\cong(D^{N-2}\times S^1)/\!\sim\ \cong S^{N-3}*S^1=S^{N-1}$. Finally $C_\varphi/Y_{B/a}\cong C(Y_{B\setminus a})/Y_{B\setminus a}$. $\square$

**Corollary 4.4** [T]. If $Q$ is a pyramid ($z>0$), then $Y=\mathbb{C}P^n/T^{n-2}$ is contractible. If $z=0$, then $Y_B\simeq\Sigma^{N-r}Y_W$, where $W=(w_1,\dots,w_r)$ has one primitive vector per line.

**Theorem C** [T] (homology and cells). Let $B$ be any family in $\Lambda$ with $z=0$ and $r\ge2$ lines, and put $n=N-1$. Let $\varepsilon\colon\Lambda\to\mathbb{Z}^r$ be $\varepsilon(\gamma)=(\det(w_\ell,\gamma))_\ell$. Then:

(a) If $n\ge3$, $Y_B$ has the homotopy type of a CW complex $\bigvee_{\ell=1}^rS^n\cup e^{n+1}_1\cup e^{n+1}_2\cup e^{n+2}$, and is $(n-1)$-connected. The $\ell$-th sphere is the image $\Sigma_\ell$ of $B_\ell\times T$, where $B_\ell$ is the closed star in $\partial\Delta^n$ of the face spanned by the vertices outside $I_\ell$. When $c_\ell=1$, $B_\ell$ is the facet $\{x_\ell=0\}$.

(b) $\tilde H_*(Y_B;\mathbb{Z})$ is
$$\tilde H_n(Y_B)=\operatorname{coker}\varepsilon\cong\mathbb{Z}^{r-2}\oplus\Lambda/\langle w_1,\dots,w_r\rangle,\qquad \tilde H_{n+2}(Y_B)=\mathbb{Z},$$
and zero in all other degrees. The class $s_\ell$ of $\Sigma_\ell$ maps to the $\ell$-th basis vector. Part (b) holds for all $n\ge2$.

(c) In particular, for $A$ satisfying Assumption 2.7 with $z=0$: $\tilde H_*(\mathbb{C}P^n/T^{n-2};\mathbb{Z})$ is $\mathbb{Z}^{r-2}$ in degree $n$, $\mathbb{Z}$ in degree $n+2$, and $0$ otherwise. The Euler characteristic is $1+(-1)^n(r-1)$.

*Proof.* **Step 1: decompose $\partial\Delta^n$.** Let $\partial\Delta=\partial\Delta^n$. A point $x\in\partial\Delta$ has fibre a point, or a circle $T/S_\ell$. The second case happens exactly when $\emptyset\neq J(x)\subseteq I_\ell$. That set is the open star $R_\ell$ of the face $\Delta_{[N]\setminus I_\ell}$ in the PL sphere $\partial\Delta$.

The $R_\ell$ are pairwise disjoint: a face containing two such faces is all of $\Delta$. Each closure $B_\ell$ is a PL $(n-1)$-ball with $B_\ell\setminus R_\ell=\partial B_\ell$. Let $K:=\partial\Delta\setminus\bigsqcup R_\ell$; it contains every $\partial B_\ell$.

**Step 2: the boundary part.** Let $Y_\partial$ be the image of $\partial\Delta\times T$. It is $Y_\partial=K\cup\bigsqcup_\ell\Sigma_\ell$, where
$$\Sigma_\ell=(B_\ell\times T/S_\ell)/(\text{circles over }\partial B_\ell\text{ collapsed})\cong S^{n-2}*S^1=S^n.$$
Write $S^1=p\cup e^1$. Then $\Sigma_\ell=(S^{n-2}*p)\cup e^n$, and $S^{n-2}*p$ is the disc $B_\ell\times\{p\}$.

The image of $\partial\Delta\times\{p\}$ in $Y_\partial$ is $K\cup\bigcup_\ell B_\ell\times\{p\}\cong\partial\Delta\cong S^{n-1}$; it is a section. So $Y_\partial$ is obtained from $S^{n-1}$ by attaching $r$ $n$-cells along maps into the contractible discs $B_\ell\times\{p\}$. Hence
$$Y_\partial\simeq S^{n-1}\vee\bigvee_{\ell=1}^rS^n.$$
This matches the space $Y_1$ of [SM, (4.9)].

**Step 3: attach the top part.** $Y$ is obtained from $Y_\partial$ by attaching $\Delta^n\times T$ along $\partial\Delta^n\times T$. Relative to the minimal cell structure $\{v,e_1,e_2,f\}$ of $T$, this adds one $n$-cell, two $(n+1)$-cells and one $(n+2)$-cell.

The $n$-cell $\Delta^n\times v$ is attached along the section $\partial\Delta\times v\cong S^{n-1}$, which generates $\pi_{n-1}(Y_\partial)\cong\mathbb{Z}$ ($n-1\ge2$). So it cancels the $S^{n-1}$, giving (a).

**Step 4: boundary maps.** Let $\gamma_1,\gamma_2$ be the loops of the 1-cells of $T$, a basis of $\Lambda=H_1(T)$. Consider the composite $(\partial\Delta\times\gamma_k)\to Y_\partial\to\Sigma_\ell/(B_\ell\times p)$. It is the map $(B_\ell/\partial B_\ell)\wedge(\gamma_k)_+\to S^n$ induced by $t\mapsto\det(w_\ell,t)$ on the circle factor, so its degree is $\pm\det(w_\ell,\gamma_k)$. The rest of the cycle lands in the collapsed part. So the cellular boundary of $e^{n+1}_k$ is $\pm\varepsilon(\gamma_k)$. The boundary of $e^{n+2}$ is $0$: the minimal complex of $T$ has zero differential, and $Y_\partial$ has no $(n+1)$-cells.

Since $r\ge2$ distinct lines, $\varepsilon$ is injective, which gives (b). For a valid configuration, $\Lambda/\langle w\rangle=0$ by Lemma 2.5, giving (c).

[C] The cellular chain complex of the model (product cells over the faces of $\Delta^n$) was computed with exact Smith normal forms. It reproduces (b) for 39 random line patterns, including torsion cases, and (c) for the 30 corpus configurations and the 36 configurations of Table 1. The Euler characteristic was also computed independently from the orbit-type stratification: $W_\sigma/T\cong\mathring P_\sigma\times(\mathbb{C}^*)^{c_\sigma}$, so only affinely independent $\sigma$ contribute, each with $(-1)^{|\sigma|-1}$. The boundary part $Y_\partial$ was checked separately. $\square$

**Proposition 4.5** [T]. If $z=0$ and $r=2$, then $Y\cong S^{n+2}$ (homeomorphism).

*Proof.* By Lemma 2.5, $w_1,w_2$ is a basis, so $T=S_1\times S_2$ and $T_J=\prod_{\ell:J\cap I_\ell\neq\emptyset}S_\ell$. With $\Delta^n=\Delta_{I_1}*\Delta_{I_2}$, the model becomes the join $Y_1*Y_2$, where $Y_\ell=(\Delta_{I_\ell}\times S_\ell)/(\text{collapse over }\partial\Delta_{I_\ell})\cong S^{c_\ell}$. Hence $Y\cong S^{c_1+c_2+1}=S^{n+2}$. $\square$

This is the complexity-two analogue of the sphere theorem in complexity one. In fact $A$ is then the free join of two complexity-one configurations.

---

## 5. The homotopy type

For a space $Z$ with $H_{n+2}(Z;\mathbb{F}_2)=\mathbb{F}_2$ and $H^{n}(Z;\mathbb{F}_2)=\operatorname{Hom}(H_n(Z),\mathbb{F}_2)$, define $\theta_Z\in H_n(Z;\mathbb{F}_2)$ by
$$\langle x,\theta_Z\rangle=\langle Sq^2x,[Z]_2\rangle\quad\text{for } x\in H^n(Z;\mathbb{F}_2).$$
Since $Sq^2$ is natural and commutes with suspension, $\theta$ is natural for maps that are isomorphisms on $H_{n+2}(\,;\mathbb{F}_2)$, and $\theta_{\Sigma Z}=\sigma\theta_Z$.

**Lemma 5.1** [K: Chang [Ch50]; Toda [To62]; cf. Baues–Hennes [BH91]]. Let $n\ge3$ and let $Z$ be a CW complex $\bigvee^{k}S^n\cup_fe^{n+2}$. Then $f\in\pi_{n+1}(\bigvee^kS^n)\cong(\mathbb{Z}/2)^k$ (generated by $\eta$ on each sphere), and $f$ corresponds to $\theta_Z$. Consequently:

* $Z\simeq\bigvee^kS^n\vee S^{n+2}$ if $\theta_Z=0$;
* $Z\simeq\bigvee^{k-1}S^n\vee\Sigma^{n-2}\mathbb{C}P^2$ if $\theta_Z\ne0$.

*Proof.* $Sq^2$ is non-zero on $S^n\cup_\eta e^{n+2}=\Sigma^{n-2}\mathbb{C}P^2$. A self-equivalence of $\bigvee S^n$ realising any matrix in $GL_k(\mathbb{Z})$ changes $f$ by the reduced matrix mod $2$. Any non-zero vector of $\mathbb{F}_2^k$ lifts to a primitive integral vector, which can be completed to a basis. $\square$

**Lemma 5.2** [T] ($\mathbb{F}_2$-lemma). Let $w_1,\dots,w_r\in\Lambda$ ($r\ge3$) be primitive whose reductions span $\Lambda/2\Lambda$. Let $\bar R=\{(\det(w_\ell,\gamma)\bmod 2)_\ell:\gamma\in\Lambda\}\subseteq\mathbb{F}_2^r$. Suppose $v\in\mathbb{F}_2^r$ has $v|_S\in\bar R|_S$ for every 3-element $S$. Then $v\in\bar R$.

*Proof.* $\bar R$ is the set of functions $\ell\mapsto\lambda(\bar w_\ell)$ for linear $\lambda\colon\mathbb{F}_2^2\to\mathbb{F}_2$.

First, if $\bar w_i=\bar w_j$, then $v_i=v_j$: choose any third index and use the hypothesis.

So $v$ is constant on each class $C_c=\{\ell:\bar w_\ell=c\}$. If all three classes occur, pick one index in each; then $v$ sums to $\lambda(c_1+c_2+c_3)=0$ on them. Hence $c\mapsto v|_{C_c}$ extends to a linear $\lambda$. If only two classes occur, they form a basis and $\lambda$ exists trivially. $\square$

[C] Lemma 5.2 was also confirmed by brute force for 190 random line sets with $r\le7$.

**Theorem D** [T]. Let $A$ satisfy Assumption 2.7, with $z=0$, $r$ lines and $n\ge4$. For the one-vector-per-line model $Y_W$ of Corollary 4.4, $\theta_{Y_W}=\sum_\ell s_\ell\otimes1$ in $H_{r-1}(Y_W;\mathbb{F}_2)=\mathbb{F}_2^r/\bar R$. Moreover $\theta_Y=0$ iff $\theta(A)=0$, and
$$\mathbb{C}P^n/T^{n-2}\ \simeq\ \begin{cases}\bigvee^{r-2}S^n\vee S^{n+2}, & \theta(A)=0,\\ \bigvee^{r-3}S^n\vee\Sigma^{n-2}\mathbb{C}P^2, & \theta(A)=1.\end{cases}$$
If $r=2$, then $Y\cong S^{n+2}$.

*Proof.* **Step 1: reduce to Lemma 5.1.** By Theorem C(a),(c), $Y$ is $(n-1)$-connected with free homology $\mathbb{Z}^{r-2}$ in degree $n$, $\mathbb{Z}$ in degree $n+2$, and zero elsewhere. By minimal cell structures [Ha02, 4C.1], $Y\simeq\bigvee^{r-2}S^n\cup_fe^{n+2}$. By Lemma 5.1 it remains to decide whether $\theta_Y=0$. The case $r=2$ is Proposition 4.5, so let $r\ge3$.

**Step 2: reduce to one vector per line.** By Corollary 4.4, $Y\simeq\Sigma^{N-r}Y_W$, and $\theta_Y=0$ iff $\theta_{Y_W}=0$.

**Step 3: collapse to triples.** For a 3-element set $S$ of lines, delete the lines outside $S$ one at a time using Proposition 4.3(3). This gives a map
$$\psi_S\colon Y_W\to\Sigma^{r-3}Y_{W_S},$$
a composite of collapses $Y_{W'}\to Y_{W'}/S_a\cong\Sigma Y_{W'\setminus a}$, with three properties.

* It is an isomorphism on $H_{r+1}$: each collapsed $S_a$ has dimension $r'-1<r'$.
* On $H_{r-1}$ it sends $s_\ell\mapsto\sigma^{r-3}s^S_\ell$ for $\ell\in S$, and $s_\ell\mapsto0$ otherwise. In cone coordinates centred at $e_a$, the facet $\{x_\ell=0\}$, $\ell\neq a$, is the cone over the facet $\{x'_\ell=0\}$ of $\Delta'$, so its image in $Y_{W'}/S_a$ is the suspension of the corresponding sphere of $Y_{W'\setminus a}$.
* $Y_{W_S}=(\Delta^2\times T)/\!\sim$ is the quotient construction [DJ91; CLS11, §12.2] of the compact toric surface $X_S$ whose fan has rays $\epsilon_\ell w_\ell$, $\ell\in S$. The signs are chosen so that the three rays positively span, which is always possible for three distinct lines. Under this identification $s^S_\ell=[D_\ell]$.

By Theorem B, $\theta_{Y_{W_S}}=\sum_{\ell\in S}s^S_\ell$. Theorem B allows $\langle w_S\rangle\neq\Lambda$.

**Step 4: naturality.** Naturality of $\theta$ under $\psi_S$ gives $(\psi_S)_*\theta_{Y_W}=\sigma^{r-3}\sum_{\ell\in S}s^S_\ell$ for all $S$. The class $\sum_{\ell=1}^rs_\ell$ has the same images. By Lemma 5.2, applicable because $\langle W\rangle=\Lambda$ (Lemma 2.5), the difference vanishes. So $\theta_{Y_W}=\sum_\ell s_\ell$.

**Step 5: evaluate.** Finally, $\sum s_\ell=0$ in $\mathbb{F}_2^r/\bar R$ iff $(1,\dots,1)\in\bar R$. That means there is $\lambda\ne0$ with $\lambda(\bar w_\ell)=1$ for all $\ell$, i.e. the $\bar w_\ell$ avoid the non-zero element of $\ker\lambda$. This is $\theta(A)=0$. $\square$

**Remark 5.3** (cohomology ring). For $n\ge4$, all cup products of positive-degree classes in $H^*(Y;R)$ vanish for degree reasons. The only non-trivial primary structure is $Sq^2$, and $\theta(A)$ records it.

**Corollary E** [T]. Let $A$ satisfy Assumption 2.7 ($n\ge4$).

1. If $Q$ is simplicial, then $Y\simeq\Sigma^{n-2}F$. This gives a proof of [SM, Thm. 4.10] independent of the Buchstaber–Terzić projection $H$. Explicitly, $Y\simeq\bigvee^{m-2}S^n\vee S^{n+2}$ if $Sq^2=0$ on $H^2(F;\mathbb{F}_2)$ (for smooth $F$: iff $F$ is spin), and $Y\simeq\bigvee^{m-3}S^n\vee\Sigma^{n-2}\mathbb{C}P^2$ otherwise.
2. If $Q$ is not simplicial, then $Y\not\simeq\Sigma^{n-2}F$.
3. If $Q$ is not simplicial, $z=0$ and $r\ge3$, then $Y\simeq\Sigma^{n-2}F'$. Here $F'$ is the toric surface of the complete fan with one ray $\epsilon_\ell w_\ell$ on each Gale line, signs chosen to positively span; the choice does not matter.

*Proof.* (1) By Lemma 2.3, $m=r$, the ray generators equal the line generators up to sign, and $\theta$ is sign-blind. So Corollary 3.5 and Theorem D describe the same space.

(2) If $z>0$, then $Y$ is contractible (Corollary 4.4), while $H_{n+2}(\Sigma^{n-2}F)=\mathbb{Z}$. If $z=0$, there is an opposite pair, so $r<m$ and $\operatorname{rank}H_n(Y)=r-2<m-2=\operatorname{rank}H_n(\Sigma^{n-2}F)$.

(3) Apply Theorem D and Corollary 3.5 to $F'$, which has $m'=r$ rays and the same $\theta$. $\square$

**Remark 5.4** (where simpliciality enters [SM]). The argument of [SM, §4.4] uses that $F_\sigma$ is a point for every boundary face $P_\sigma$ of $Q$, so that $H$ contracts $\{q\}\times F$ for $q\in\partial Q$. If a facet of $Q$ is not a simplex, it contains a stratum with $F_\sigma\cong(\mathbb{C}^*)^{c}$, $c\ge1$, and this contraction fails. Corollary E(2) shows that the conclusion fails as well, not only that proof.

---

## 6. Examples and classification for small $n$

**6.1. $n=3$.** Four points in $\mathbb{R}^1$ are never all vertices, so Assumption 2.7 forces $n\ge4$ ([C], exhaustive for coordinates in $[-4,4]$; obvious in general). Hence the "unstable" case $\Sigma F$ of a would-be $n=3$ never arises. All spaces $Y$ have bottom cells in degree $n\ge4$, which is in Chang's stable range.

**6.2. $n=4$ and [SM, Example 4.9].** Here $A$ is a convex pentagon. No three of its vertices are collinear, so by Lemma 2.4 the five $b_j$ lie on five different lines: $z=0$ and $r=m=5$. Theorem D gives exactly two homotopy types:
$$S^4\vee S^4\vee S^4\vee S^6\ \ (\theta=0),\qquad S^4\vee S^4\vee\Sigma^2\mathbb{C}P^2\ \ (\theta=1).$$
Both occur (Table 1). The weights of [SM, Ex. 4.9] are $A=\{(0,0),(1,0),(2,1),(1,2),(0,1)\}$, with Gale vectors $(-2,2),(3,-4),(-2,3),(1,-2),(0,1)$. The fan of $F$ has rays $(0,1),(-2,3),(-1,1),(1,-2),(3,-4)$. Consecutive determinants are $2,1,1,2,3$, so $F$ has singular points of orders $2,2,3$. The reductions mod 2 hit all three classes. Hence, [T,C],
$$\mathbb{C}P^4/T^2\ \simeq\ S^4\vee S^4\vee\Sigma^2\mathbb{C}P^2,$$
a sharpening of "$\simeq\Sigma^2F$". The space is not a wedge of spheres: $Sq^2\neq0$.

**6.3. The octahedron: $\mathbb{C}P^5/T^4$.** This is the hypersimplex $\Delta_{4,2}$ (the effective torus is $T^3$). The Gale vectors are $(1,1)^{\times2},(-1,0)^{\times2},(0,-1)^{\times2}$ up to $GL_2(\mathbb{Z})$, so $m=r=3$, $F=\mathbb{C}P^2$, $\theta=1$, and $Y\simeq\Sigma^3\mathbb{C}P^2$. Buchstaber–Terzić [BT16] proved the stronger homeomorphism $\mathbb{C}P^5/T^4\cong S^2*\mathbb{C}P^2$. [C]

**6.4. Non-simplicial examples.**

* *Prism.* For the triangular prism ($n=5$), the Gale vectors are $\pm v_1,\pm v_2,\pm v_3$. So $m=6$ but $r=3$, and $Y\simeq\Sigma^3\mathbb{C}P^2$, whereas $\Sigma^3F$ has $H_5=\mathbb{Z}^4$. [T,C]
* *Join of two squares.* For the join of two unit squares ($n=7$, $Q\subset\mathbb{R}^5$), $r=2$, $m=4$, $F=\mathbb{C}P^1\times\mathbb{C}P^1$ and $Y\cong S^9$, while $\Sigma^5F\simeq S^7\vee S^7\vee S^9$. [T,C]
* *Pyramid.* For a pyramid over a pentagon ($n=5$), $Y$ is contractible. [T,C]

**6.5. Classification for $n=5,6$.** If $r=2$, every one of the four half-lines must carry at least two vectors (otherwise removing one breaks positive spanning, Lemma 2.2). So $r=2$ needs $N\ge8$. Hence for $n\le6$, $z=0$ forces $3\le r\le N$.

**Corollary F** [T for the list of possibilities; C for realisation]. Up to homotopy, the orbit spaces are as follows.

* $n=4$: exactly $2$ types (above).
* $n=5$: exactly $9$ types — the point, and $\bigvee^{r-2}S^5\vee S^7$ or $\bigvee^{r-3}S^5\vee\Sigma^3\mathbb{C}P^2$ for $r\in\{3,4,5,6\}$.
* $n=6$: exactly $11$ types — the point, and the two families for $r\in\{3,\dots,7\}$.

All types are pairwise distinct: they are told apart by $\operatorname{rank}H_n$ and $Sq^2$. For $3\le r<N$, each type is realised both by simplicial and by non-simplicial $Q$.

**Table 1** (all verified in `verify.py`, section [6]). Gale vectors $b_0,\dots,b_n\in\mathbb{Z}^2$ are listed; they sum to $0$ and generate $\mathbb{Z}^2$, and $A$ is their Gale dual. "S" means simplicial; "NS" means non-simplicial, with $m$ given.

| $n$ | $r$ | $\theta$ | type | Gale vectors (S) | Gale vectors (NS) |
|---|---|---|---|---|---|
| 4 | 5 | 0 | $\vee^3S^4\vee S^6$ | (1,2),(−1,2),(−2,−1),(0,−2),(2,−1) | — |
| 4 | 5 | 1 | $\vee^2S^4\vee\Sigma^2\mathbb{C}P^2$ | (1,1),(−2,2),(−2,0),(1,−2),(2,−1) | — |
| 5 | 3 | 0 | $S^5\vee S^7$ | (−3,3),(−1,1),(0,−1)²,(2,−1)² | $m=6$: (1,0),(1,1),(−1,1),(−1,0),(−1,−1),(1,−1) |
| 5 | 3 | 1 | $\Sigma^3\mathbb{C}P^2$ | (1,0)²,(0,1)²,(−1,−1)² (octahedron) | $m=6$: (1,0),(1,1),(0,1),(−1,0),(−1,−1),(0,−1) (prism) |
| 5 | 4 | 0 | $\vee^2S^5\vee S^7$ | (−1,2)²,(−1,0),(−1,−2),(2,−1)² | $m=5$: (1,0),(2,1),(−2,1),(−1,0),(0,−1)² |
| 5 | 4 | 1 | $S^5\vee\Sigma^3\mathbb{C}P^2$ | (1,0)²,(−2,2),(−1,1),(0,−1),(1,−2) | $m=5$: (1,0)²,(0,1),(−1,1),(−1,−1),(0,−1) |
| 5 | 5 | 0 | $\vee^3S^5\vee S^7$ | (2,0),(1,2),(−2,2),(−1,−1)²,(1,−2) | $m=6$: (2,0),(1,2),(0,1),(−2,0),(−2,−1),(1,−2) |
| 5 | 5 | 1 | $\vee^2S^5\vee\Sigma^3\mathbb{C}P^2$ | (2,1),(0,1)²,(−1,1),(−2,−2),(1,−2) | $m=6$: (2,0),(0,1),(−1,2),(−2,0),(−1,−1),(2,−2) |
| 5 | 6 | 0 | $\vee^4S^5\vee S^7$ | (2,0),(0,2),(−1,2),(−2,−1),(−1,−2),(2,−1) | — |
| 5 | 6 | 1 | $\vee^3S^5\vee\Sigma^3\mathbb{C}P^2$ | (1,0),(2,2),(−1,1),(−2,1),(−1,−2),(1,−2) | — |
| 5 | pyr. | — | $\ast$ | (1,1),(−2,2),(−2,0),(1,−2),(2,−1),(0,0) | |
| 6 | 3 | 0 | $S^6\vee S^8$ | (2,1)²,(0,1)²,(−1,−1)²,(−2,−2) | $m=5$: (0,2),(0,1),(−1,1),(−1,−1),(0,−1),(1,−1)² |
| 6 | 3 | 1 | $\Sigma^4\mathbb{C}P^2$ | (1,0),(2,0),(−2,1)³,(1,−1),(2,−2) | $m=5$: (1,0),(0,1),(−1,1),(−1,0)²,(1,−1)² |
| 6 | 4 | 0 | $\vee^2S^6\vee S^8$ | (1,2)²,(−2,0),(−1,0),(0,−1)²,(1,−2) | $m=6$: (2,0),(0,1),(−1,2),(−2,0)²,(1,−2),(2,−1) |
| 6 | 4 | 1 | $S^6\vee\Sigma^4\mathbb{C}P^2$ | (0,1)³,(−1,0),(−1,−1),(1,−1)² | $m=6$: (1,0)²,(0,1),(−1,1),(−1,0),(−1,−1),(1,−1) |
| 6 | 5 | 0 | $\vee^3S^6\vee S^8$ | (1,1),(0,1)²,(−2,1),(−2,−1),(2,−2),(1,−1) | $m=7$: (1,0),(1,1),(1,2),(−1,1),(−2,0),(−1,−2),(1,−2) |
| 6 | 5 | 1 | $\vee^2S^6\vee\Sigma^4\mathbb{C}P^2$ | (1,0)²,(0,2),(−1,1)²,(−1,−2),(1,−2) | $m=6$: (1,0),(0,1),(0,2),(−1,1),(−2,−2),(0,−1),(2,−1) |
| 6 | 6 | 0 | $\vee^4S^6\vee S^8$ | (2,1)²,(0,1),(−2,1),(−2,0),(−1,−2),(1,−2) | $m=7$: (2,0),(1,2),(−1,2),(−2,0),(−2,−1),(0,−2),(2,−1) |
| 6 | 6 | 1 | $\vee^3S^6\vee\Sigma^4\mathbb{C}P^2$ | (2,1),(1,1),(−1,2),(−1,0),(−2,0),(−1,−2),(2,−2) | $m=7$: (2,0),(0,2),(−1,1),(−2,1),(−2,−1),(1,−2),(2,−1) |
| 6 | 7 | 0 | $\vee^5S^6\vee S^8$ | (2,2),(1,3),(−1,1),(−1,0),(−3,−1),(1,−3),(1,−2) | — |
| 6 | 7 | 1 | $\vee^4S^6\vee\Sigma^4\mathbb{C}P^2$ | (2,2),(−1,2),(−2,0),(−2,−1),(0,−1),(1,−1),(2,−1) | — |
| 6 | pyr. | — | $\ast$ | (1,0)²,(0,1)²,(−1,−1)²,(0,0) | |

(Exponents denote repetition.) In the $\theta=0$ rows the line generators reduce into only two classes mod $2$. For example, in row $(5,3,0)$ the lines are spanned by $(1,-1),(0,1),(2,-1)$, with classes $(1,1),(0,1),(0,1)$. A seeded random search (recorded in `data/classification_examples.json`) also realised every listed type. Every configuration encountered there, and in the corpus, had exactly the homology predicted by Theorem C.

**Conjecture 6.1.** For every $n\ge5$ and every $3\le r\le n+1$, both values of $\theta$ occur. The value $r=2$ occurs iff $n\ge7$, and pyramids give the contractible case. If true, there are exactly $2n$ homotopy types for every $n\ge7$. For $n\in\{5,6\}$ the count is $2n-1$ (proved above).

---

## 7. Further directions (Direction D)

Let $X=X_P$ be a projective toric variety of dimension $d$ with lattice $\mathsf N$. Let $H\subseteq(\mathbb{C}^*)^d$ be a codimension-two subtorus with saturated cocharacter lattice $\mathsf N_H$, and write $\Lambda:=\mathsf N/\mathsf N_H$. The proof of Proposition 4.1, using the quotient construction $X_P\cong(P\times T_{\mathsf N})/\!\sim$ [DJ91, CLS11], gives
$$X/T_H\cong(P\times T_\Lambda)/\!\sim .$$
Over a face, one collapses the subtorus spanned by the images $b_F\in\Lambda$ of the inner normals of the facets $F$ containing that face [T].

**Proposition 7.1** [T]. If $P$ is a simplex, i.e. $X$ is a fake weighted projective space, then $X/T_H\cong Y_B$, where $B$ is the family of images of the $d+1$ facet normals. Hence:

* Corollary 4.4 holds verbatim: a vanishing $b_F$ gives a contractible quotient, and repeated lines give suspensions.
* Theorem C holds verbatim, with torsion $\Lambda/\langle w\rangle$ allowed in degree $d$.
* If $\langle w_\ell\rangle=\Lambda$ and $d\ge4$, Theorem D holds verbatim.

*Proof.* Sections 4–5 used only the family $B$. Lemma 2.5 was used only to ensure $\langle w\rangle=\Lambda$, which is now a hypothesis. $\square$

With torsion, Lemma 5.1 must be replaced by Chang's classification with Moore spaces; Theorem B and the triple argument still determine $\theta$. For a general polytope $P$, the circle regions of $\partial P$ are no longer open stars of faces of a simplex. The decomposition of Theorem C(a) then has to be redone with the face lattice of $P$, and we leave it open. The Grassmannians $G_{n,2}$ of [BT19, SM] are not toric, and our methods do not apply to them.

---

## 8. Computational verification

`verify.py` uses only the Python standard library with exact integer/rational arithmetic. It runs in well under a minute and performs 124 checks, all PASS (`verify_output.txt`).

* **[0]** Assumption 2.7 versus the Gale criterion (122 random configurations), and simpliciality versus Gale vectors.
* **[1]** Secondary polygons from coherent triangulations and GKZ vectors (30 configurations), compared with the Gale rays. Also: generation of $\Lambda$ by the rays; $H_*(F)$; the minor formula; the $A$-side reading of zeros, lines and rays.
* **[2]** $H_*(Y)$ from the cellular model, compared with Theorem C, and the Euler characteristic from the stratification, for the corpus. Also: the boundary part $Y_\partial$; $H_*(Y)$ versus $H_*(\Sigma^{n-2}F)$ (equal in 19/19 simplicial cases, different in 11/11 non-simplicial ones); arbitrary line patterns with torsion; complexity one.
* **[3]** The resolution computation of $Sq^2$ on 192 random and 60 smooth fans: Theorem B, the criterion, agreement with [So25], the smooth spin criterion, weighted projective planes [Ka73], and Lemma 5.2.
* **[4]** The examples of §6.
* **[5]** Seeded random realisation of all types for $n=4,5,6$.
* **[6]** Table 1.

What is *not* machine-checked: the homotopy-theoretic steps (Lemma 5.1, the identification of $\psi_S$ in homology, Proposition 4.3). These are proved above.

---

## References

[Ay18] A. Ayzenberg, Torus actions of complexity one and their local properties, Proc. Steklov Inst. Math. 302 (2018), 16–32.
[BH91] H.-J. Baues, M. Hennes, The homotopy classification of $(n-1)$-connected $(n+3)$-dimensional polyhedra, $n\ge4$, Topology 30 (1991), 373–408.
[BFS90] L. J. Billera, P. Filliman, B. Sturmfels, Constructions and complexity of secondary polytopes, Adv. Math. 83 (1990), 155–179.
[BS92] L. J. Billera, B. Sturmfels, Fiber polytopes, Ann. of Math. (2) 135 (1992), 527–549.
[BSS17] A. Bahri, S. Sarkar, J. Song, On the integral cohomology ring of toric orbifolds and singular toric varieties, Algebr. Geom. Topol. 17 (2017), 3779–3810.
[BT16] V. M. Buchstaber, S. Terzić, Topology and geometry of the canonical action of $T^4$ on the complex Grassmannian $G_{4,2}$ and the complex projective space $\mathbb{C}P^5$, Moscow Math. J. 16 (2016), 237–273.
[BT19] V. M. Buchstaber, S. Terzić, Toric topology of the complex Grassmann manifolds, Moscow Math. J. 19 (2019), 397–463.
[Ch50] S.-C. Chang, Homotopy invariants and continuous mappings, Proc. Roy. Soc. London Ser. A 202 (1950), 253–263.
[CLS11] D. Cox, J. Little, H. Schenck, Toric Varieties, Grad. Stud. Math. 124, AMS, 2011.
[DJ91] M. W. Davis, T. Januszkiewicz, Convex polytopes, Coxeter orbifolds and torus actions, Duke Math. J. 62 (1991), 417–451.
[DLRS10] J. A. De Loera, J. Rambau, F. Santos, Triangulations. Structures for Algorithms and Applications, Springer, 2010.
[Fi92] S. Fischli, On toric varieties, Dissertation, Universität Bern, 1992.
[FSS22] X. Fu, T. So, J. Song, The homotopy classification of four-dimensional toric orbifolds, Proc. Roy. Soc. Edinburgh Sect. A 152 (2022); arXiv:2011.13537.
[Fu93] W. Fulton, Introduction to Toric Varieties, Ann. of Math. Stud. 131, Princeton Univ. Press, 1993.
[GKZ94] I. M. Gelfand, M. M. Kapranov, A. V. Zelevinsky, Discriminants, Resultants, and Multidimensional Determinants, Birkhäuser, 1994.
[Ha02] A. Hatcher, Algebraic Topology, Cambridge Univ. Press, 2002.
[Jo98] A. Jordan, Homology and cohomology of toric varieties, Dissertation, Universität Konstanz, 1998.
[Ka73] T. Kawasaki, Cohomology of twisted projective spaces and lens complexes, Math. Ann. 206 (1973), 243–248.
[KMZ17] H. Kuwata, M. Masuda, H. Zeng, Torsion in the cohomology of torus orbifolds, Chinese Ann. Math. Ser. B 38 (2017), 1247–1268.
[KSZ91] M. M. Kapranov, B. Sturmfels, A. V. Zelevinsky, Quotients of toric varieties, Math. Ann. 290 (1991), 643–655.
[KT20] Y. Karshon, S. Tolman, Topology of complexity one quotients, Pacific J. Math. 308 (2020), 333–346.
[SM] M. A. Sergeev, S. O. Malygin, Chow quotient in toric topology, arXiv:2612.07402 (2026).
[So25] T. So, Steenrod operations for 4-dimensional toric orbifolds, arXiv:2501.07907.
[ST22] T. So, S. Theriault, The suspension of a 4-manifold and its applications, Israel J. Math. (2022); arXiv:1909.11129.
[Sü21] H. Süß, Toric topology of the Grassmannian of planes in $\mathbb{C}^5$ and the del Pezzo surface of degree 5, Moscow Math. J. 21 (2021), 639–652.
[To62] H. Toda, Composition Methods in Homotopy Groups of Spheres, Ann. of Math. Stud. 49, Princeton Univ. Press, 1962.
[Zi95] G. M. Ziegler, Lectures on Polytopes, Grad. Texts in Math. 152, Springer, 1995.
