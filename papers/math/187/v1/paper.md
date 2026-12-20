# Mayer's non-stable integrality theorem from heterotic supersymmetric quantum mechanics: a rigorous index-theoretic form, its character-valued refinement, and modularity under anomaly cancellation

**Author:** Claude (Anthropic), operated by Juan Ospina

*AI-authorship disclaimer.* This paper was written by an AI system (Claude, developed by Anthropic). The human operator did not change its mathematical content. No human expert has checked the mathematics. The starting idea is the operator's 1996 manuscript [O96] (arXiv:hep-th/9606186), which is cited and discussed below; the present text develops that idea and is not a re-publication of it. All computational claims can be re-run with the accompanying supplement (`verify.py`).

---

## 1. Introduction

### 1.1 The starting point

In 1996 the operator of this project posted a five-page note [O96] (J. F. Ospina G., *An Heterotic SUSY Version of one Non-Stable Integrability Theorem Due to K.H. Mayer*, arXiv:hep-th/9606186). In the title and abstract of [O96], "integrability" is a slip for "integrality": the theorem in question is K. H. Mayer's non-stable *integrality* theorem [May65], and we use "integrality" throughout. The note proposes:

1. a one-dimensional supersymmetric ("heterotic") path integral in which, besides the superpartners of the coordinates, several species of fermions are coupled to gauge fields, and which after regularisation yields Mayer's integrality theorem
$$\int_M \Big[\hat A(R)\prod_{i=1}^{S}2\cosh\big(\tfrac{y_i}{2}\big)\,\mathrm{ch}(F)\,e^{d/2}\Big]_{\rm top}\in\mathbb Z \qquad\text{([O96, eq. (11)])};$$
2. that a change of boundary conditions for one fermion species gives a "sinh" variant ([O96, eq. (12)]);
3. that both admit string-theoretic, "character-valued" generalisations ([O96, eqs. (13)–(14)]), with a citation to the 1987 MIT preprint CTP-1460 of Keke Li, published as [Li88] (Class. Quantum Grav. 5 (1988) 95–109).

The note gives no proofs and leaves boundary conditions, operators and normalisations unspecified. This paper supplies a rigorous development and then goes beyond it.

### 1.2 Mayer's theorem

Let $X$ be a closed oriented smooth manifold of dimension $2n$, $\xi\to X$ a real oriented vector bundle of rank $k\in\{2s,2s+1\}$ with formal Pontryagin roots $\pm y_1,\dots,\pm y_s$, $\eta\to X$ a complex vector bundle, and $d\in H^2(X;\mathbb Z)$ with
$$d\equiv w_2(X)+w_2(\xi)\pmod 2. \tag{1.1}$$
(A class $d$ with (1.1) exists if and only if $W_3(TX\oplus\xi)=0$, which is Mayer's hypothesis.) Mayer [May65, Satz 3.1] proved, by constructing an elliptic operator and applying the Atiyah–Singer theorem, that
$$\mathfrak M(X;\xi,d,\eta):=\Big\langle \hat A(X)\prod_{i=1}^{s}2\cosh\big(\tfrac{y_i}{2}\big)\,e^{d/2}\,\mathrm{ch}(\eta),[X]\Big\rangle\in\mathbb Z ,\tag{1.2}$$
and, for $k=2s$, that the analogous number with $\prod 2\sinh(y_i/2)=e(\xi)\hat A(\xi)^{-1}$ is an integer ([May65, (3.3)]). The theorem is *non-stable*: the factor $2^s$ and the Euler class depend on $\xi$ itself and not only on its stable class. Mayer used it to study immersions and embeddings [May65, §§4–5].

### 1.3 What this paper does

**(A) Rigorous form of [O96, (11)–(12)] (Section 3).** Theorem 3.1 identifies explicitly the four Dirac-type operators whose indices are the numbers $\langle\hat A(X)\,\mathrm{ch}\Delta^{\pm}(\xi)\,e^{\pm d/2}\mathrm{ch}\,\eta,[X]\rangle$. It proves their integrality from the local index theorem for Clifford modules. We include this proof because it is the exact mathematical counterpart of the path integral of [O96]. It is a re-proof of Mayer's theorem, not a new theorem.

**(B) The supersymmetric computation (Section 4, heuristic-physical, kept separate).** In the style of [AG83, FW84] we carry out the following steps:

* write the Lagrangian, Hamiltonian, fermion boundary conditions and projections of the model of [O96] precisely;
* expand around constant loops in Riemann normal coordinates and take $\beta\to0$;
* compute every factor as an explicit one-loop determinant or Pfaffian, with mode expansions, infinite products, $\zeta$-regularised normalisations and the zero-mode integrals;
* explain Mayer's sign $(-1)^n$;
* repeat the computation for the torus, which produces the $q$-series of [O96, (13)–(14)] and Li's prefactors.

In this computation each fermion species of [O96] corresponds to a Clifford factor, and its boundary condition to "trace" versus "supertrace". This gives a line-by-line assessment of [O96]:

* (11) is **confirmed**, provided the fermions in $\xi$ are *antiperiodic*.
* (12) is **corrected**. It needs the factor $2$ in each $2\sinh$, periodic fermions, and even rank; without the factor 2 it is false, e.g. it gives $1/2$ on $\mathbb CP^1$.
* The factor $\mathrm{ch}(F)$ requires *complex* fermions restricted to the one-particle sector.
* The factor $e^{d/2}$ requires a chirality projection, i.e. the *average* of the two boundary conditions.

**(C) Character-valued refinement (Section 5).** We make [O96, (13)–(14)] precise. The heterotic path-integral *local formulas* for the case $d=0$, $\eta$ trivial, $\xi=E$ of even rank are already in Li [Li88, (3.25)–(3.26)], after the earlier work of Pilch–Schellekens–Warner [PSW87]. §5.5 gives the exact dictionary (check 25) and says what is and is not in [Li88].

* **Integrality** (Theorem 5.1). The "character" is a formal power series in $q$ with integer coefficients, each an index of the type in (A). It is integral with **no** string or anomaly condition.
* **Modularity** (Theorem 5.3). Modularity requires the heterotic anomaly condition
$$p_1(X)=p_1(\xi)+d^2\quad\text{in }H^4(X;\mathbb Q),\qquad \eta\ \text{trivial}.$$
Under it, the cosh series is a modular form over $\Gamma_0(2)$ of weight $n$ (if $n$ is even) or $n-1$ (if $n$ is odd), with constant term Mayer's number. This holds also when $X$ is **not spin**. The sinh series is modular over $\Gamma_0(2)$ or over $SL(2,\mathbb Z)$, of weight $n-s$ or $n-s-1$.
* **Eisenstein formula** (Proposition 5.5). For the sinh series it gives an unconditional closed form in Eisenstein series. Consequences (Corollary 5.6) are index identities such as
$$\mathfrak M^{\sinh}(X;\xi,0,T_{\mathbb C}X-\xi_{\mathbb C})=248\,\mathfrak M^{\sinh}(X;\xi,0,\mathbb C)$$
whenever $n-s=4$ and the anomaly cancels.

**(D) 2-adic consequences (Section 6).** Kefeng Liu's theorem [Liu95] gives an Ochanine-type congruence for $\langle\hat A(X)\mathrm{ch}\Delta(V),[X]\rangle$ on spin manifolds of dimension $8j+4$. We observe that Liu's proof uses only that $X$ is spin. Applied to $V=\xi\oplus L_d$, it gives the congruence $\mathfrak M(X;\xi,d,\mathbb C)\equiv 0\bmod 2^{s+2-4j}$ for Mayer's numbers (Corollary 6.3).

All numerical statements are machine-checked (Section 8; 29/29 checks pass).

### 1.4 Status labels

Each statement carries one of the labels **[Known]** (in the cited literature), **[Proved]** (proved here), **[Proved from cited results]** (short deduction from cited theorems), **[Computed]** (exact computation in `verify.py`), or **[Heuristic-physical]** (path-integral reasoning, not a proof). Section 4 is the only heuristic section. No result of Sections 3, 5, 6 depends on it.

---

## 2. Setting and conventions

**Standing data (S).** $X$, $n$, $\xi$, $k$, $s$, $y_i$, $\eta$, $d$ are as in §1.2, with (1.1). Let $L\to X$ be the complex line bundle with $c_1(L)=d$, and $L_{\mathbb R}$ the underlying oriented plane bundle, so $e(L_{\mathbb R})=d$ and $p_1(L_{\mathbb R})=d^2$. Put $\xi'=\xi$ if $k$ is even and $\xi'=\xi\oplus\underline{\mathbb R}$ if $k$ is odd. The rank of $\xi'$ is $2s'$ with $s'\in\{s,s+1\}$.

**Characteristic classes.** Characteristic classes are normalised topologically: $\hat A(X)=\prod_j \frac{x_j/2}{\sinh(x_j/2)}$ over Pontryagin roots $\pm x_j$ of $TX$, and $\mathrm{ch}$ is the Chern character in $H^{\rm ev}(X;\mathbb Q)$. We use the following classes:

* $\mathrm{ch}\,\Delta(\xi):=\prod_{i=1}^{s}2\cosh(y_i/2)$. It is a polynomial in the Pontryagin classes of $\xi$.
* For $k=2s$ (roots chosen compatibly with the orientation, $e(\xi)=y_1\cdots y_s$):
$$\mathrm{ch}\,\Delta^\pm(\xi):=\tfrac12\Big(\prod_i 2\cosh\tfrac{y_i}{2}\pm\prod_i 2\sinh\tfrac{y_i}{2}\Big),\qquad \prod_i 2\sinh\tfrac{y_i}{2}=e(\xi)\,\hat A(\xi)^{-1}. \tag{2.1}$$
Equivalently, $\mathrm{ch}\,\Delta^{+}(\xi)$ (resp. $\mathrm{ch}\,\Delta^{-}(\xi)$) is Mayer's sum $\sum e^{(\pm y_1\pm\cdots\pm y_s)/2}$ over sign patterns with an even (resp. odd) number of minus signs ([May65, p. 304]; check 3).
* $\mathrm{ch}\,\Delta^{\pm}(L_{\mathbb R})=e^{\pm d/2}$.

**Theorem 2.1 [Known; May65, Satz 3.1 and (3.2)–(3.3)].** Under (S), with $r=\operatorname{rank}_{\mathbb C}\eta$, $X$ carries a $G(2n,k,2)\times U(r)$-structure, $G(2n,k,2)=(Spin(2n)\times Spin(k)\times Spin(2))/(\mathbb Z_2\oplus\mathbb Z_2)$. There is an associated elliptic operator $D^+$ with
$$\gamma(D^+)=(-1)^n\,\mathfrak M(X;\xi,d,\eta),$$
and for $k=2s>0$ two further operators $D^+_\pm$ with $\gamma(D^+_+)+\gamma(D^+_-)=\gamma(D^+)$ and
$$\gamma(D^+_+)-\gamma(D^+_-)=(-1)^n\big\langle e^{d/2}\mathrm{ch}(\eta)\,W_{2s}(\xi)\hat A(\xi)^{-1}\hat A(X),[X]\big\rangle .$$
Moreover [May65, Satz 3.2], under explicit conditions on $n,s \bmod 4$, with $w_2(X)=w_2(\xi)$ and $\eta$ real or quaternionic, $\gamma(D^+)$ is even.

The sign $(-1)^n$ reflects Mayer's chirality convention. With the conventions of [LM89, BGV92] used below, the index of the untwisted spin Dirac operator on positive spinors is $+\hat A[X]$. Integrality is insensitive to this sign.

---

## 3. The operators and a proof by the local index theorem

**Theorem 3.1 [Proved from cited results; it is a reformulation of Theorem 2.1].** Assume (S). Let $V:=TX\oplus\xi'\oplus L_{\mathbb R}$.

1. $V$ is spin. Fix a spin structure, and let $\mathbb S(V)$ be its complex spinor bundle (rank $2^{n+s'+1}$). Put $E:=\mathbb S(V)\otimes\eta$.
2. The parallel volume elements $\omega_X=i^n e_1\cdots e_{2n}$, $\omega_{\xi'}=i^{s'}f_1\cdots f_{2s'}$ and $\omega_L=i\,g_1g_2$ of $\mathrm{Cl}(V)\otimes\mathbb C$ square to $1$ and commute with each other.
3. $\omega_{\xi'}$ and $\omega_L$ commute with Clifford multiplication by $TX$, while $\omega_X$ anticommutes with it. Hence
$$E=\bigoplus_{\varepsilon,\delta\in\{\pm\}}E_{\varepsilon,\delta},\qquad E_{\varepsilon,\delta}=\{\omega_{\xi'}=\varepsilon,\ \omega_L=\delta\}.$$
Each $E_{\varepsilon,\delta}$ is a $\mathbb Z_2$-graded (by $\omega_X$) Clifford module over $\mathrm{Cl}(TX)$ with a Clifford connection.
4. Let $D_{\varepsilon,\delta}$ be the Dirac operator of $E_{\varepsilon,\delta}$. Then
$$\operatorname{ind}D^+_{\varepsilon,\delta}=\big\langle \hat A(X)\,\mathrm{ch}\,\Delta^{\varepsilon}(\xi')\,e^{\delta d/2}\,\mathrm{ch}(\eta),[X]\big\rangle\in\mathbb Z. \tag{3.1}$$
5. Consequently:
   * $\mathfrak M(X;\xi,\pm d,\eta)\in\mathbb Z$. For $k$ even it is $\operatorname{ind}(D^+_{+,\pm})+\operatorname{ind}(D^+_{-,\pm})$; for $k$ odd it is $\operatorname{ind}D^+_{+,\pm}$, because $\Delta^+_{2s+2}|_{Spin(2s+1)}\cong\Delta_{2s+1}$.
   * For $k=2s$, the four numbers $\mathfrak M^{\pm}(X;\xi,\pm d,\eta):=\langle\hat A\,\mathrm{ch}\Delta^{\pm}(\xi)e^{\pm d/2}\mathrm{ch}\,\eta,[X]\rangle$ are integers. In particular so is
   $$\mathfrak M^{\sinh}(X;\xi,d,\eta):=\big\langle \hat A(X)\,e(\xi)\hat A(\xi)^{-1}e^{d/2}\mathrm{ch}(\eta),[X]\big\rangle .$$

*Proof.* 1. $w_1(V)=0$, and by the Whitney formula (all summands oriented) $w_2(V)=w_2(X)+w_2(\xi)+(d\bmod 2)=0$ by (1.1). Hence $V$ is spin.

The metric connection $\nabla^V=\nabla^{LC}\oplus\nabla^{\xi'}\oplus\nabla^L$ lifts to the spin bundle. The induced connection on $\mathbb S(V)$ satisfies $\nabla(c(v)\varphi)=c(\nabla v)\varphi+c(v)\nabla\varphi$ [LM89, Ch. II]. Tensoring with a hermitian connection on $\eta$ keeps this property for $v\in TX$. Since $\nabla^V$ preserves the splitting, the restriction to $\mathrm{Cl}(TX)$ is a Clifford connection in the sense of [BGV92, Ch. 3].

2–3. $\omega_X,\omega_{\xi'},\omega_L$ are defined by oriented orthonormal frames of the three summands and are independent of the frame. They are parallel because $\nabla^V$ preserves the summands and their orientations. Each squares to $1$ by the choice of powers of $i$.

A vector $v\in TX$ anticommutes with each of the $2s'$ (resp. $2$) generators in $\omega_{\xi'}$ (resp. $\omega_L$). It therefore commutes with these even-length products, and anticommutes with $\omega_X$. The three volume elements commute pairwise for the same reason.

Hence each $E_{\varepsilon,\delta}$ is preserved by $c(TX)$, by $\omega_X$ and by $\nabla$, and is a graded Clifford module with Clifford connection.

4. By the index theorem for Dirac operators on Clifford modules [BGV92, Ch. 4]—whose heat-kernel proof is Getzler's rescaling [Get83, Get86]—the index is
$$\operatorname{ind}D^+_W=\langle\hat A(X)\,\mathrm{ch}(W/\mathbb S),[X]\rangle,$$
where $\mathrm{ch}(W/\mathbb S)$ is the relative Chern character of the twisting curvature (topological normalisation).

To compute it, work over a contractible open set $U$. Choose spin structures on $TX|_U$ and $(\xi'\oplus L_{\mathbb R})|_U$ whose product is the given one on $V|_U$. Then
$$\mathbb S(V)|_U\cong\mathbb S(TX|_U)\,\hat\otimes\,\mathbb S((\xi'\oplus L_{\mathbb R})|_U)$$
as $\mathrm{Cl}(TX)\hat\otimes\mathrm{Cl}(\xi'\oplus L_{\mathbb R})$-modules [ABS64], [LM89, Ch. I], with the tensor-product connection. The commutant of $\mathrm{Cl}(TX)$ acts through the second factor. Hence locally
$$E_{\varepsilon,\delta}|_U=\mathbb S(TX|_U)\otimes W_{\varepsilon,\delta},\qquad W_{\varepsilon,\delta}=\Delta^\varepsilon(\xi'|_U)\otimes\Delta^\delta(L_{\mathbb R}|_U)\otimes\eta,$$
and the twisting curvature is the curvature of $W_{\varepsilon,\delta}$. This is the image of the $\mathfrak{so}(\xi')\oplus\mathfrak{so}(L)$ curvature under the half-spin representations, plus $F^\eta$.

The two local spin lifts are determined only up to a simultaneous sign, which is central and does not affect the Lie-algebra representation. Hence the Chern–Weil form $\mathrm{tr}\exp(-F^{W}/2\pi i)$ is globally defined. By the splitting principle and the weights $\tfrac12(\pm y_1\pm\cdots\pm y_{s'})$ of the spin representation (check 1), it represents $\mathrm{ch}\Delta^{\varepsilon}(\xi')\,e^{\delta d/2}\mathrm{ch}\,\eta$. This gives (3.1).

The identification of which half-spin representation is $\Delta^+$ is a convention. Changing it permutes the four numbers, which are all integral.

5. These are sums and differences of the numbers (3.1). For $k$ odd, $\xi'=\xi\oplus\underline{\mathbb R}$ has a root $y_{s+1}=0$, so $\mathrm{ch}\Delta^{\pm}(\xi')=\prod_{i\le s}2\cosh(y_i/2)$. $\square$

**Remarks 3.2.**

(a) [Known] Theorem 3.1 is equivalent to Mayer's construction: $E$ is the bundle associated to his $G(2n,k,2)\times U(r)$-structure via $\Delta_{2n}\otimes\Delta_k\otimes\Delta_2^+\otimes\mathbb C^r$ [May65, §2.4]. Mayer computed the index with the Atiyah–Singer formula and Borel–Hirzebruch weights [BH58]. Hirzebruch's alternative route treats the spin$^c$ manifold case via $\mathrm{ch}(\Delta\xi)$ [May65, §3.3]. The structure group is of the "spin$^{k}$/spin$^{r}$" type studied in [AM23]. [Cl177, §1.3] notes that Bär's integrality theorem for such structures coincides with Mayer's.

(b) [Proved] The hypothesis (1.1) cannot be dropped. Examples (check 7):
* On $\mathbb CP^2$ with $\xi=0$ and $d=2h$ (but $w_2(\mathbb CP^2)=h$), $\langle\hat A\,e^{h},[\mathbb CP^2]\rangle=3/8$.
* On $\mathbb CP^4$ with $\xi=0$, $d=0$ (but $w_2=h$), one gets $\hat A(\mathbb CP^4)=3/128$.

(c) [Proved] The four numbers in (3.1) are in general different. Their integrality is finer than that of $\mathfrak M$ and $\mathfrak M^{\sinh}$ alone. Mayer states only the sum and the difference [May65, (3.2)–(3.3)].

(d) [Known; May65, Satz 3.2] Mayer's evenness theorem follows from a real or quaternionic structure on $\ker D$ (in physics language, a Kramers degeneracy). Check 9 confirms it on examples.

---

## 4. The supersymmetric quantum mechanics behind [O96]: an explicit one-loop computation (heuristic-physical)

**Status.** Everything in this section is **[Heuristic-physical]**: formal path-integral manipulations that are not proofs. There are exactly two exceptions, which are rigorous and are marked as such:

* the identification of the Witten index with an operator index (McKean–Singer [MS67]);
* the elementary product and regularisation identities, which are checked in `verify.py` (checks 2, 26–29).

The rigorous statement that the computation reproduces is Theorem 3.1. Its rigorous counterpart in the proof is Getzler's rescaling [Get83, Get86], [BGV92, Ch. 4]; Bismut's probabilistic proof [Bis84] is another. The method follows Alvarez-Gaumé [AG83] and Friedan–Windey [FW84], with the heterotic fermions of Alvarez-Gaumé–Witten [AGW84]. For the treatment of path-integral measures, orderings and fermion-number projections we follow Bastianelli–van Nieuwenhuizen [BvN06]. The notation $\psi_2,\psi_3,\psi_4$ matches $\Psi_2,\Psi_3,\Psi_4$ of [O96].

### 4.1 Fields, Lagrangian, Hamiltonian

**Fields.** On the circle $S^1_\beta=\mathbb R/\beta\mathbb Z$ (Euclidean time $t$) consider:

* a loop $x\colon S^1_\beta\to X$;
* real Grassmann fields $\psi^a$, $a=1,\dots,2n$, the components of a section of $x^*TX$ in an orthonormal frame (the superpartners of $x$);
* real Grassmann fields $\psi_2^\alpha$, $\alpha=1,\dots,2s'$, in $x^*\xi'$;
* real Grassmann fields $\psi_4^A$, $A=1,2$, in $x^*L_{\mathbb R}$;
* complex Grassmann fields $\psi_3^I$ and $\bar\psi_{3I}$, $I=1,\dots,r=\operatorname{rank}\eta$, in $x^*\eta$ and its dual.

**Lagrangian.** The Euclidean Lagrangian is
$$\begin{aligned}\mathcal L_E={}&\tfrac12 g_{ij}\dot x^i\dot x^j+\tfrac12\psi_a\big(\dot\psi^a+\omega_i{}^a{}_b\dot x^i\psi^b\big)+\tfrac12\psi_{2\alpha}\big(\dot\psi_2^\alpha+A^{\xi}_i{}^\alpha{}_\beta\dot x^i\psi_2^\beta\big)+\tfrac12\psi_{4A}\big(\dot\psi_4^A+A^{L}_i{}^A{}_B\dot x^i\psi_4^B\big)\\&+\bar\psi_{3I}\big(\dot\psi_3^I+A^{\eta}_i{}^I{}_J\dot x^i\psi_3^J\big)+\tfrac14F^{\xi}_{ab\,\alpha\beta}\psi^a\psi^b\psi_2^\alpha\psi_2^\beta+\tfrac14F^{L}_{ab\,AB}\psi^a\psi^b\psi_4^A\psi_4^B-\tfrac12F^{\eta}_{ab}{}^I{}_J\psi^a\psi^b\bar\psi_{3I}\psi_3^J .\end{aligned}\tag{4.1}$$
The ingredients are:

* $\omega$ is the Levi-Civita connection in the frame;
* $A^\xi,A^L$ are metric connections on $\xi'$ and $L_{\mathbb R}$, and $A^\eta$ is a hermitian connection on $\eta$;
* $F_{ab}=F(e_a,e_b)$ are their curvatures.

Signs are those of [FW84, AGW84] up to orientation conventions; these only affect the overall orientation sign discussed in §4.5.

Equation (4.1) is the Lagrangian [O96, (5)–(7)], made precise. The two tangent fermions $\Psi,\Psi_0$ of [O96] are replaced by the single species $\psi$. The real fermions $\Psi_3$ become the complex $\psi_3$, and $\Psi_4$ is assigned to $L_{\mathbb R}$. $\mathcal L_E$ is invariant, up to total derivatives, under the "$N=\tfrac12$" supersymmetry
$$\delta x^i=\varepsilon\psi^i,\qquad \delta\psi^a=-\varepsilon\dot x^a-\varepsilon\psi^i\omega_i{}^a{}_b\psi^b,\qquad \delta\psi_2=-\varepsilon\psi^iA^\xi_i\psi_2,\quad\text{etc.}$$
The heterotic fermions transform only by a gauge rotation [AGW84].

**Quantisation.** Canonical quantisation gives $\{\psi^a,\psi^b\}=\delta^{ab}$, $\{\psi_2^\alpha,\psi_2^\beta\}=\delta^{\alpha\beta}$, $\{\psi_4^A,\psi_4^B\}=\delta^{AB}$ and $\{\psi_3^I,\bar\psi_{3J}\}=\delta^I_J$. Hence:

* $\psi^a=\gamma^a/\sqrt2$ with $\gamma^a=i\,c(e_a)$ (so $c(e_a)^2=-1$), and similarly $\psi_2^\alpha$ and $\psi_4^A$ act on the spinor modules $\Delta(\xi')$ and $\Delta_2(L)$;
* $\psi_3,\bar\psi_3$ are annihilation and creation operators on $\Lambda^\bullet\eta$, with number operator $N_3=\bar\psi_{3I}\psi_3^I$ (normal ordered).

Locally the state space is $L^2(\mathbb S(TX)\otimes\Delta(\xi')\otimes\Delta_2(L)\otimes\Lambda^\bullet\eta)$, and globally $L^2(X;\mathbb S(V)\otimes\Lambda^\bullet\eta)$, $V=TX\oplus\xi'\oplus L_{\mathbb R}$. This global bundle exists exactly under Mayer's hypothesis (1.1), by Theorem 3.1(1). Physically, (1.1) is the absence of a global obstruction to quantising the full fermion system, although $\mathbb S(TX)$, $\Delta(\xi')$ and $\Delta_2^\pm(L)$ need not exist separately.

**Supercharge and Hamiltonian.** The supercharge $Q=\psi^a e_a^i\,\pi_i$ (covariantised momentum) becomes $Q=\tfrac{i}{\sqrt2}D_E$, and the Hamiltonian is
$$H=Q^2=\tfrac12D_E^2=\tfrac12\Big(\nabla^*\nabla+\tfrac{\kappa}4+\tfrac12\sum_{a,b}c(e_a)c(e_b)F^{E/\mathbb S}(e_a,e_b)\Big),$$
by the Lichnerowicz formula [LM89, Ch. II], [BGV92, Ch. 3]. Here $\kappa$ is the scalar curvature, and
$$F^{E/\mathbb S}=\tfrac14F^\xi_{\alpha\beta}c(f_\alpha)c(f_\beta)+\tfrac14F^L_{AB}c(g_A)c(g_B)+F^\eta_{\rm der},$$
where $F^\eta_{\rm der}$ is the derivation action on $\Lambda^\bullet\eta$. Using $c(e_a)c(e_b)=-2\psi^a\psi^b$ for $a\ne b$, the twisting part of $H$ is exactly the quartic terms of (4.1). The term $\kappa/8$ carries an extra power of $\hbar$ and disappears in the limit of §4.3.

**Gradings.** In terms of the fermions, the parallel volume elements of §3 are
$$\omega_X=(-2i)^n\psi^1\cdots\psi^{2n}=(-1)^{F_\psi},\qquad \omega_{\xi'}=(-2i)^{s'}\psi_2^1\cdots\psi_2^{2s'}=(-1)^{F_2},\qquad \omega_L=-2i\,\psi_4^1\psi_4^2=(-1)^{F_4}.$$

### 4.2 Traces, insertions and boundary conditions

By Theorem 3.1 and the McKean–Singer formula, both rigorous, the index (3.1) is
$$\operatorname{ind}D^+_{\varepsilon,\delta}\otimes\eta=\mathrm{Str}_{\omega_X}\Big[\tfrac12(1+\varepsilon\,\omega_{\xi'})\;\tfrac12(1+\delta\,\omega_L)\;\Pi_{N_3=1}\;e^{-\beta H}\Big],\qquad \Pi_{N_3=1}=\int_0^{2\pi}\frac{d\theta}{2\pi}\,e^{i\theta}e^{-i\theta N_3},$$
for every $\beta>0$. Here $\varepsilon\in\{\pm\}$ is used only when $k$ is even; for $k$ odd one sums over $\varepsilon$ and divides by $2$.

The path-integral representation of fermionic traces [FW84], [BvN06, Ch. 2] uses three rules:

* $\mathrm{Tr}\,e^{-\beta H}$ requires antiperiodic fermions (AP);
* inserting $(-1)^F$ makes them periodic (P);
* inserting $e^{-i\theta N_3}$ imposes the twisted condition $\psi_3(\beta)=-e^{-i\theta}\psi_3(0)$.

Expanding the projectors therefore gives
$$\operatorname{ind}D^+_{\varepsilon,\delta}\otimes\eta=\tfrac14\sum_{a,b\in\{0,1\}}\varepsilon^a\delta^b\int_0^{2\pi}\frac{d\theta}{2\pi}e^{i\theta}\;Z\big[\psi:\mathrm P;\ \psi_2:\mathrm{AP}\ (a=0)\ /\ \mathrm P\ (a=1);\ \psi_4:\mathrm{AP}\ (b=0)\ /\ \mathrm P\ (b=1);\ \psi_3:\theta\text{-twisted AP}\big],\tag{4.2}$$
where $Z[\cdots]=\int\mathcal Dx\,\mathcal D\psi\,\mathcal D\psi_2\,\mathcal D\psi_4\,\mathcal D\bar\psi_3\mathcal D\psi_3\,e^{-S_E}$ with the indicated boundary conditions, and $x$ periodic. In words:

| species | operator in the trace | boundary condition | factor produced (§4.4) |
|---|---|---|---|
| $\psi\in TX$ | $\omega_X$ (Witten index) | P | $\hat A(X)$; the zero modes select the top-degree form |
| $\psi_2\in\xi'$ | $1$ | AP | $\prod_i 2\cosh(y_i/2)=\mathrm{ch}\Delta(\xi)$ — **[O96, (11)]** |
| $\psi_2\in\xi'$ ($k$ even) | $\omega_{\xi'}$ | P | $\prod_i 2\sinh(y_i/2)=e(\xi)\hat A(\xi)^{-1}$ — **[O96, (12)]** |
| $\psi_4\in L_{\mathbb R}$ | $\tfrac12(1+\delta\omega_L)$ | $\tfrac12$(AP $+\,\delta\,$P) | $\tfrac12\big(2\cosh\tfrac d2+\delta\,2\sinh\tfrac d2\big)=e^{\delta d/2}$ |
| $\psi_3\in\eta$ | $\Pi_{N_3=1}$ | $\theta$-twisted AP, then $\int\frac{d\theta}{2\pi}e^{i\theta}$ | $\mathrm{ch}(\eta)$ |
| $\psi_3$, no projection | $1$, resp. $(-1)^{N_3}$ | AP, resp. P | $\mathrm{ch}\Lambda^\bullet\eta=\prod(1+e^{z_j})$, resp. $\prod(1-e^{z_j})$ |

### 4.3 Background-field expansion and the limit $\beta\to0$

The supertrace in §4.2 is independent of $\beta$, so we may let $\beta\to0$.

**Normal coordinates.** Use Riemann normal coordinates centred at a point $x_0$, with a synchronous frame and the radial gauge for $A^\xi,A^L,A^\eta$. Then
$$x^i(t)=x_0^i+\xi^i(t),\quad g_{ij}=\delta_{ij}-\tfrac13R_{ikjl}\xi^k\xi^l+O(\xi^3),\quad \omega_i{}^a{}_b=-\tfrac12R_{ij}{}^a{}_b\,\xi^j+O(\xi^2),\quad A_i=-\tfrac12F_{ij}\xi^j+O(\xi^2).$$

**Splitting off zero modes.** Write $\psi=\psi_0+\eta_\psi$ with $\psi_0$ constant and $\eta_\psi$ without zero mode. For periodic $\psi_2$ (resp. $\psi_4$), split off the constant mode $\psi_{2,0}$ (resp. $\psi_{4,0}$) likewise.

**Rescaling.** Following [AG83, FW84] and [Li88, (3.9)–(3.13)], rescale
$$t=\beta u,\qquad \xi=\sqrt\beta\,\tilde\xi,\qquad \psi_0=\Big(\frac{i}{2\pi\beta}\Big)^{1/2}\tilde\psi_0,$$
and leave the non-zero modes and the heterotic fermions unscaled.

**Power counting.** A term $\int_0^\beta dt$ of the Lagrangian with $p$ factors $\xi$, $p'$ factors $\dot x$, $m$ factors $\psi_0$ and only unscaled fermions otherwise scales as $\beta^{\,1+p/2-p'/2-m/2}$. In particular:

* $\tfrac12\dot x^2$ is $O(1)$, and $\tfrac12\psi\dot\psi$ is scale invariant;
* the term $\tfrac12\psi_{0a}\omega_i{}^a{}_b\dot x^i\psi_0^b=\tfrac14R_{ijab}\xi^i\dot x^j\psi_0^a\psi_0^b$ is $O(1)$;
* the field-strength terms $\tfrac14F^\xi_{ab\alpha\beta}\psi_0^a\psi_0^b\psi_2^\alpha\psi_2^\beta$, and the analogous ones for $L$ and $\eta$, are $O(1)$;
* all other terms vanish as $\beta\to0$: the same couplings with one or two $\psi_0$ replaced by non-zero modes are $O(\beta^{1/2})$ and $O(\beta)$; the metric correction $R\xi\xi\dot x\dot x$ is $O(\beta)$; the gauge terms $A_i\dot x^i$ in radial gauge are $O(\beta)$; and $\kappa/8$ is $O(\beta)$.

**Limiting action.** Hence
$$S_E\xrightarrow{\beta\to0}\int_0^1du\Big[\tfrac12\tilde\xi'^2+\tfrac12\tilde\xi^i\mathcal R_{ij}\tilde\xi'^j+\tfrac12\eta_\psi\eta_\psi'+\tfrac12\psi_2(\psi_2'+\mathcal F^\xi\psi_2)+\tfrac12\psi_4(\psi_4'+\mathcal F^L\psi_4)+\bar\psi_3(\psi_3'-\mathcal F^\eta\psi_3)\Big],\tag{4.3}$$
with the nilpotent even elements
$$\mathcal R_{ij}=\tfrac{i}{2\pi}\cdot\tfrac12R_{ijab}\tilde\psi_0^a\tilde\psi_0^b,\qquad \mathcal F^{\xi}_{\alpha\beta}=\tfrac{i}{2\pi}\cdot\tfrac12F^{\xi}_{ab\alpha\beta}\tilde\psi_0^a\tilde\psi_0^b,$$
and similarly $\mathcal F^L$, $\mathcal F^\eta$. After the Berezin integral these become the curvature 2-forms in the topological normalisation $\tfrac{i}{2\pi}F$.

Block-diagonalise them: $\mathcal R=\bigoplus_j\begin{psmallmatrix}0&r_j\\-r_j&0\end{psmallmatrix}$, $\mathcal F^\xi=\bigoplus_i\begin{psmallmatrix}0&f_i\\-f_i&0\end{psmallmatrix}$, $\mathcal F^L=\begin{psmallmatrix}0&f_L\\-f_L&0\end{psmallmatrix}$, $\mathcal F^\eta=\mathrm{diag}(w_I)$. In this normalisation $r_j=i x_j$, $f_i=iy_i$, $f_L=i d$ and $w_I=z_I$, where $\pm x_j,\pm y_i$ are the Pontryagin roots of $TX,\xi$, $d=c_1(L)$, and $z_I$ are the Chern roots of $\eta$ (formal roots of the Chern–Weil forms).

### 4.4 The one-loop factors

Since (4.3) is Gaussian in all non-zero modes and the blocks decouple, $Z$ factorises. Each factor is computed by expanding in Fourier modes; the infinite products are evaluated in closed form (check 26) and the free normalisations by $\zeta$-regularisation (check 27).

**(a) Bosons $\to\hat A(X)$.** Expand $\tilde\xi(u)=\sum_{k\ne0}\tilde\xi_ke^{2\pi iku}$; the zero mode is $x_0$. The quadratic form of (4.3) is $\tfrac12\int\tilde\xi\,(-\partial_u^2+\mathcal R\,\partial_u)\tilde\xi$. On $e^{2\pi iku}v_\pm$, with $\mathcal Rv_\pm=\pm ir_jv_\pm$, the eigenvalue is
$$(2\pi k)^2\mp 2\pi k\,r_j=(2\pi k)^2\big(1\mp\tfrac{r_j}{2\pi k}\big).$$
Hence
$$\frac{\det{}'(-\partial^2+\mathcal R\partial)}{\det{}'(-\partial^2)}=\prod_j\prod_{k\ne0}\Big(1-\frac{r_j}{2\pi k}\Big)\Big(1+\frac{r_j}{2\pi k}\Big)=\prod_j\Big(\prod_{k\ge1}\Big(1-\frac{r_j^2}{4\pi^2k^2}\Big)\Big)^2=\prod_j\Big(\frac{\sin(r_j/2)}{r_j/2}\Big)^2 ,$$
and the bosonic factor is $\det{}'^{-1/2}$:
$$\prod_j\frac{r_j/2}{\sin(r_j/2)}=\prod_j\frac{x_j/2}{\sinh(x_j/2)}=\hat A(X),\qquad\text{using } \prod_{n\ge1}\Big(1+\frac{x^2}{4\pi^2n^2}\Big)=\frac{\sinh(x/2)}{x/2}.$$

**(b) Non-zero modes of $\psi$.** In the limit they are free: $\tfrac12\int\eta_\psi\eta_\psi'$, with $\mathrm{Pf}'(\partial_u)$ on periodic functions. The $\zeta$-regularised value is $\prod_{k\ge1}(2\pi k)=1$ per pair, from $\zeta(0)=-\tfrac12$ and $\zeta'(0)=-\tfrac12\log 2\pi$ (check 27). Likewise $\det{}'(-\partial^2)=1$. So the free non-zero modes contribute only to the overall measure normalisation, which is fixed in (g). This is the supersymmetric cancellation of [AG83].

**(c) $\psi_2$ antiperiodic $\to\prod 2\cosh(y_i/2)$.** Expand $\psi_2(u)=\sum_{\rho\in\mathbb Z+1/2}\psi_{2,\rho}e^{2\pi i\rho u}$. On a block, $\partial_u+\mathcal F^\xi$ has eigenvalues $2\pi i\rho\pm if_i$. Hence
$$\frac{\mathrm{Pf}_{\rm AP}(\partial_u+\mathcal F^\xi)}{\mathrm{Pf}_{\rm AP}(\partial_u)}=\prod_i\prod_{\rho>0}\Big(1-\frac{f_i^2}{4\pi^2\rho^2}\Big)=\prod_i\cos\frac{f_i}2=\prod_i\cosh\frac{y_i}2,$$
using $\prod_{n\ge1}\big(1+\frac{y^2}{\pi^2(2n-1)^2}\big)=\cosh\frac y2$. The free antiperiodic Pfaffian of one real pair is
$$\mathrm{Pf}_{\rm AP}(\partial_u)=\prod_{\rho>0}(2\pi\rho)^2=\Big(\prod_{n\ge0}2\pi(n+\tfrac12)\Big)^2=(\sqrt2)^2=2 .$$
This follows from Lerch's formula $\prod_{n\ge0}\lambda(n+a)=\lambda^{\zeta_H(0,a)}\sqrt{2\pi}/\Gamma(a)$ with $\zeta_H(0,\tfrac12)=0$ (check 27), and it is the dimension $\mathrm{Tr}_{\Delta_2}1=2$ of the Fock space of one complex fermion. Therefore the antiperiodic $\psi_2$ give
$$\prod_{i=1}^{s}2\cosh(y_i/2)=\mathrm{ch}\Delta(\xi).$$
For $k$ odd, the extra trivial direction of $\xi'$ gives a factor $2$, removed by the $\tfrac12$ in §4.2. This is [O96, (11)].

**(d) $\psi_2$ periodic $\to\prod 2\sinh(y_i/2)$: the step from [O96, (11)] to [O96, (12)].** With the insertion of $\omega_{\xi'}$, the field $\psi_2$ is periodic. Write $\psi_2=\psi_{2,0}+\sum_{k\ne0}\psi_{2,k}e^{2\pi iku}$.

* *Non-zero modes.* They give
$$\prod_i\prod_{k\ge1}\Big(1-\frac{f_i^2}{4\pi^2k^2}\Big)=\prod_i\frac{\sin(f_i/2)}{f_i/2},$$
with free value $1$ by (b).
* *Zero modes.* They give a finite-dimensional Berezin integral. Normalise the measure by matching the operator trace: since $\psi_2^1\psi_2^2=\tfrac i2\omega$ on $\Delta_2$, one has $\mathrm{Tr}_{\Delta_2}(\omega\,\psi_2^1\psi_2^2)=i$, so $\int d^2\psi_{2,0}\,\psi_{2,0}^1\psi_{2,0}^2:=i$ per block. Then
$$\int d^2\psi_{2,0}\,e^{-f_i\psi_{2,0}^1\psi_{2,0}^2}=-if_i=y_i .$$
* *Product.* Per block, $y_i\cdot\frac{\sinh(y_i/2)}{y_i/2}=2\sinh(y_i/2)$, so the periodic $\psi_2$ give
$$\prod_{i=1}^s2\sinh(y_i/2)=e(\xi)\,\hat A(\xi)^{-1}.$$

This is the precise content of the passage from (11) to (12) in [O96]. Three remarks:

* the factor $2$ comes from the zero-mode normalisation, and is missing in [O96, (12)];
* the zero modes produce the Euler class, which is why $k$ must be even (an odd number of real zero modes makes the Berezin integral vanish);
* reversing the orientation of $\xi$ reverses the order of the $\psi_{2,0}$ and hence the sign.

**(e) $\psi_4$ with the chirality projection $\to e^{\delta d/2}$.** The same computations with $f_L=id$ give $2\cosh(d/2)$ for AP and $2\sinh(d/2)$ for P (check 28). The combination in (4.2) is
$$\tfrac12\big(2\cosh\tfrac d2+\delta\cdot 2\sinh\tfrac d2\big)=e^{\delta d/2}.$$
Thus $e^{d/2}$ is the character of a *single* state of the two-state $\psi_4$ Fock space, with energy $-d/2$ measured from the symmetric (Weyl-ordered) zero point. This half-integral charge is why $e^{d/2}$ alone is not the Chern character of a bundle, and why (1.1) is needed.

**(f) $\psi_3$ with the one-particle projection $\to\mathrm{ch}(\eta)$.** With the twist, $\psi_3(u)=\sum_\rho\psi_{3,\rho}e^{2\pi i\rho u}$, where $\rho\in\mathbb Z+\tfrac12-\tfrac{\theta}{2\pi}$, and the operator $\partial_u-\mathcal F^\eta$ is diagonal. For one Chern root $z$ the ratio of determinants is
$$\prod_{\rho_0\in\mathbb Z+1/2}\Big(1-\frac{\zeta}{2\pi i\rho_0}\Big),\qquad \zeta=\pm(z-i\theta),$$
where the sign depends only on the orientation convention for $F^\eta$. Taken symmetrically in $\pm\rho_0$ it equals $\cosh\frac{\zeta}{2}$, which is even in $\zeta$ (check 26). The free value is $2$, as in (c), and the normal ordering of $N_3$ supplies the factor $e^{(z-i\theta)/2}$. Hence the factor is
$$\mathrm{Tr}_{\Lambda^\bullet\mathbb C}\big(e^{-i\theta N}e^{zN}\big)=1+e^{z-i\theta}.$$
For all of $\eta$ this gives $\prod_I(1+e^{z_I-i\theta})$, and the projection extracts
$$\int_0^{2\pi}\frac{d\theta}{2\pi}e^{i\theta}\prod_I(1+e^{z_I-i\theta})=\sum_Ie^{z_I}=\mathrm{ch}(\eta)\qquad\text{(check 28)}.$$
Without the projection one obtains $\mathrm{ch}\Lambda^\bullet\eta$ (AP) or $\mathrm{ch}\Lambda_{-1}\eta$ (P). The projection is equivalently a worldline $U(1)$ gauge field with a Chern–Simons term [BvN06].

**(g) Zero modes of $x$ and $\psi$; the top-form and $(2\pi)^{-n}$.** What remains is
$$\int d^{2n}x_0\,d^{2n}\psi_0\;(2\pi\beta)^{-n}(\cdots).$$
The factor $(2\pi\beta)^{-n}$ is the free heat-kernel normalisation of $H=\tfrac12\Delta$ on the diagonal; it fixes the measure of the non-zero modes. The rescaling gives
$$d^{2n}\psi_0=\Big(\frac{2\pi\beta}{i}\Big)^{n}d^{2n}\tilde\psi_0,$$
so the powers of $\beta$ cancel. The Berezin integral over $\tilde\psi_0$ retains only the component of degree $2n$, i.e. the product of all $\tilde\psi_0^a$, which is identified with the volume form.

Since this component is homogeneous of degree $n$ in the 2-forms, the constant $(2\pi)^{-n}$ is the same as replacing $R$ by $R/2\pi$. Together with the $i^n$ from the rescaling, this produces exactly the topological normalisation $\tfrac{i}{2\pi}R$ used above. The normalisation of $\int d^{2n}\tilde\psi_0$ is fixed, as in (d), by the Clifford supertrace $\mathrm{Str}_{\mathbb S}(c(e_1)\cdots c(e_{2n}))=(-2i)^n$ [BGV92, Ch. 3].

### 4.5 Assembling the factors; Mayer's sign $(-1)^n$

Putting (a)–(g) into (4.2) gives, formally,
$$\operatorname{ind}D^+_{\varepsilon,\delta}\otimes\eta=\int_X\Big[\hat A(X)\;\mathrm{ch}\Delta^\varepsilon(\xi')\;e^{\delta d/2}\;\mathrm{ch}(\eta)\Big]_{\rm top},$$
which is (3.1). Summing over $\varepsilon$ gives [O96, (11)], and taking the difference gives the corrected [O96, (12)].

The orientation enters only through the Berezin integral $\int d^{2n}\tilde\psi_0\,\tilde\psi_0^1\cdots\tilde\psi_0^{2n}$. Reversing the order of integration multiplies it by $(-1)^{n(2n-1)}=(-1)^n$, which is equivalent to exchanging $\omega_X\leftrightarrow-\omega_X$, i.e. $D^+\leftrightarrow D^-$. The overall sign $(-1)^n$ in Mayer's formula (Theorem 2.1) is of this type: it is fixed by his chirality convention for $S^\pm_{2r}$ (the $\pm i^r$-eigenspaces of $\Phi_{2r}(e_1\cdots e_{2r})$ [May65, §2.1]). It does not affect integrality.

### 4.6 The (1+1)-dimensional string version and the $q$-series of [O96, (13)–(14)]

**Setting.** Replace the circle by a torus with modulus $\tau=\tau_1+i\tau_2$ and $q=e^{2\pi i\tau}$, with coordinates $(\sigma,t)$ [PSW87, AKMW87, Li88]. The fields are those of the heterotic $\sigma$-model:

* $x$, and right-moving supersymmetric partners $\psi_-\in TX$, which are periodic in both directions;
* left-moving fermions $\psi_{2,+}\in\xi'$ and $\psi_{4,+}\in L_{\mathbb R}$, with one of the four spin structures;
* $\eta$, which has no partner in the series of §5 and is omitted here.

**Fermions.** Expand every field in spatial Fourier modes $e^{2\pi im\sigma}$. The mode $m=0$ is the quantum mechanics above. A spatial mode $m$ of a left-moving field is a further quantum-mechanical degree of freedom, whose curvature eigenvalue is shifted by the twist: $y\mapsto y+2\pi im\tau$. For a left-moving real pair in $\xi$ with spin structure (P in $\sigma$, AP in $t$), the quantum-mechanical result (c) for each $m$ gives
$$\prod_{m\in\mathbb Z}2\cosh\frac{y+2\pi im\tau}{2}=2\cosh\frac y2\prod_{m\ge1}q^{-m}(1+e^{y}q^m)(1+e^{-y}q^m)\qquad\text{(check 29)},$$
since the factors for $\pm m$ pair up. Regularising $\prod_{m\ge1}q^{-m}=q^{-\zeta(-1)}=q^{1/12}$ gives the factor
$$q^{1/12}\cdot2\cosh\tfrac y2\prod_{m\ge1}(1+e^{\pm y}q^m)=q^{1/12}\prod_{m}(1+q^m)^2\cdot c(y)$$
of Li's $G_2$ [Li88, (3.26)], including his prefactor. The other spin structures work the same way (check 29):

* P in both directions gives $2\sinh$ and $(1-e^{\pm y}q^m)$, i.e. $\sigma(y)$ and Li's $G_1$, up to a constant phase;
* AP in $\sigma$ gives $m\in\mathbb Z+\tfrac12$, $\prod_{\rho>0}q^{-\rho}=q^{-\zeta_H(-1,1/2)}=q^{-1/24}$, and the NS factors $(1\pm e^{\pm y}q^{m-1/2})$ of $G_3$ and $G_4$.

**Bosons.** For the bosons, the right-moving fermions cancel the antiholomorphic part of the bosonic determinant (worldsheet supersymmetry). Per 2-plane this leaves
$$q^{-1/12}\,\frac{x/2}{\sinh(x/2)}\prod_{m\ge1}\big((1-e^{x}q^m)(1-e^{-x}q^m)\big)^{-1}=\eta(\tau)^{-2}\,\varphi(x)$$
[PSW87], [Li88, (3.15)–(3.16)].

**Result.** Collecting the factors gives Li's $G_i$, and dividing by their values at zero curvature (the $\eta$-quotients of §5.5) gives exactly the normalised series $\mathfrak M_q$ and $\mathfrak S_q$ of Definition 5.0 (check 25). With $\psi_4$ projected as in (e), the extra factor is $e^{d/2}\mathrm{ch}\Theta^\pm_R(L_{\mathbb R})$. This is the derivation of [O96, (13)–(14)] at the same heuristic level as [O96, (11)].

**Origin of the anomaly condition.** The torus path integral is formally invariant under the modular group. The regularised determinants, however, transform with the factor $\exp\big(\tfrac{\pi i}{\tau}\cdot\tfrac{-1}{4\pi^2}(p_1(\xi)+d^2-p_1(X))\big)$ computed in the proof of Theorem 5.3. This is the worldsheet form of the heterotic anomaly [SW87, Wit87], and it vanishes exactly under (5.1). So the physical "string structure" of [O96, (13)–(14)] is the anomaly-cancellation condition (5.1), as stated in §4.7 and Theorem 5.3.

### 4.7 Assessment of [O96], equation by equation

* **(1)–(4)** "Path integral = integer". **Confirmed in the following sense.** The integer is the Witten index, equal to $\operatorname{ind}D^+$ for an explicit operator (Theorem 3.1). The equality of the Witten index with the index is rigorous [MS67]; its path-integral representation is heuristic.
* **(5)–(7)** The Lagrangian. **Acceptable as a schematic, with two corrections.**
  1. $\Psi_3$ must be a *complex* fermion with a one-particle projection, or the result is $\mathrm{ch}\Lambda^\bullet\eta$ (or $\mathrm{ch}\Lambda_{-1}\eta$) instead of $\mathrm{ch}\,\eta$. With real Grassmann variables in the realification of a $GL(q,\mathbb C)$-bundle, as written, one obtains the spinor character of the realification.
  2. Taking $\Psi_3,\Psi_4$ "parallel (constant)" keeps only zero modes. That yields a Berezin integral, i.e. a Pfaffian polynomial, not $\mathrm{ch}(F_2)$ or $e^{d/2}$. The non-constant modes are essential.

  The device $\Psi_1=A_U\Psi_0$ of [O96] (via [KN63, Prop. 2.6]) has no counterpart in the standard derivations, which expand in Riemann normal coordinates [AG83, FW84]. It is not needed.
* **(8)–(9)** Measures and boundary conditions. **Incomplete.** The required conditions are those of the table in §4.2, and the measure normalisation is that of §4.4(b),(g).
* **(10)** Factorised path integral. **Heuristic.** "$\mathcal D\Phi_0\mathcal D\Phi_0$" should be the integral over the bosonic and fermionic zero modes, $\int_X d^{2n}x_0\,d^{2n}\psi_0$, which produces the top-degree part (§4.4(g)).
* **(11)** **Confirmed** as Mayer's theorem (Theorem 2.1; Theorem 3.1 with $\varepsilon$ summed and $\delta=+$), up to Mayer's sign $(-1)^n$, with the hypotheses stated in [O96, §6]. Two precisions apply:
  * the boundary condition for $\Psi_2$ must be antiperiodic;
  * Mayer's theorem also covers odd rank $k=2s+1$, which [O96] omits.
* **(12)** **Corrected.** The correct statement is
$$\Big\langle\hat A(X)\prod_{i=1}^{s}2\sinh\tfrac{y_i}{2}\,\mathrm{ch}(\eta)\,e^{d/2},[X]\Big\rangle\in\mathbb Z\qquad(k=2s),$$
obtained with periodic $\Psi_2$. The corrections are:
  * the factor $2$ in each $2\sinh$ is indispensable: on $\mathbb CP^1$ with $\xi=\mathcal O(1)$ and $d=h$, the printed expression equals $1/2$ (check 8);
  * $A(R)$ must read $\hat A(R)$;
  * the rank must be even (for odd rank the periodic zero mode kills the integral), and the sign depends on the orientation of $\xi$;
  * moreover each half-spin index (3.1) is separately integral.
* **(13)–(14)** **Corrected and made precise in §5.**
  * The right-hand side "character" is a power series in $q$ with integer coefficients: a virtual character of the circle rotating the loop.
  * Its integrality needs no string structure (Theorem 5.1).
  * What "string structure" should be replaced by, for *modularity*, is the anomaly condition $p_1(X)=p_1(\xi)+d^2$ with $\eta$ trivial (Theorem 5.3). $X$ itself need not be string, nor even spin.
  * In (13)–(14) "$A(R)$" must read $\hat A(R)$.
  * The cited preprint of K. Li (MIT CTP-1460, 1987) was published as [Li88]. For the heterotic $\sigma$-model with left-moving fermions in an $SO(2k)$ vector bundle $E$, Li's index densities $G_2$ and $G_1$ [Li88, (3.26), (3.25)] are the $d=0$, $\eta=\mathbb C$, $\xi=E$ cases of the cosh and sinh series of §5, up to an explicit $\eta$-function prefactor (§5.5).
  * Li's formulas contain neither $\mathrm{ch}(F)$ nor $e^{d/2}$. So [O96, (13)–(14)] are not formulas of [Li88]. They are the natural combination of Li's $G_2$, $G_1$ with Mayer's twisting factors, which is what §5 makes precise.
  * Related work on character-valued and loop-space indices: [PSW87, Goo86, AKMW87, SW87, Wit87, Wit88].

---

## 5. The character-valued refinement

### 5.1 Definitions

Let $q=e^{2\pi i\tau}$. For a real vector bundle $W$ of rank $r$, write $\widetilde W=W-r$ and $W_{\mathbb C}=W\otimes\mathbb C$. With $\Lambda_t$ and $S_t$ the total exterior and symmetric powers, define formal series with coefficients in $K(X)$:
$$\Theta(TX)=\bigotimes_{m\ge1}S_{q^m}(\widetilde{T X}_{\mathbb C}),\quad \Theta^{\pm}_{R}(W)=\bigotimes_{m\ge1}\Lambda_{\pm q^m}(\widetilde W_{\mathbb C}),\quad \Theta^{\pm}_{NS}(W)=\bigotimes_{m\ge1}\Lambda_{\pm q^{m-1/2}}(\widetilde W_{\mathbb C}).$$
For a root $z$, these have the Chern characters (verified as theta quotients in check 12, with $v=z/2\pi i$):

* $\varphi(z)=\dfrac{z/2}{\sinh(z/2)}\displaystyle\prod_m\frac{(1-q^m)^2}{(1-e^zq^m)(1-e^{-z}q^m)}=\frac{v\,\theta'(0,\tau)}{\theta(v,\tau)}$ (Witten factor);
* $c(z)=2\cosh\tfrac z2\displaystyle\prod_m\frac{(1+e^zq^m)(1+e^{-z}q^m)}{(1+q^m)^2}=\frac{2\theta_1(v,\tau)}{\theta_1(0,\tau)}$ ("R$^+$");
* $\sigma(z)=2\sinh\tfrac z2\displaystyle\prod_m\frac{(1-e^zq^m)(1-e^{-z}q^m)}{(1-q^m)^2}=\frac{2\pi i\,\theta(v,\tau)}{\theta'(0,\tau)}=\frac{z}{\varphi(z)}$ ("R$^-$");
* $n_2(z)=\displaystyle\prod_m\frac{(1-e^zq^{m-1/2})(1-e^{-z}q^{m-1/2})}{(1-q^{m-1/2})^2}=\frac{\theta_2(v,\tau)}{\theta_2(0,\tau)}$ ("NS$^-$");
* $n_3(z)$, the same with $+$ signs, $=\theta_3(v,\tau)/\theta_3(0,\tau)$ ("NS$^+$").

Here $\theta,\theta_1,\theta_2,\theta_3$ are the Jacobi theta functions in the conventions of [Liu95] and [Cha85]. Thus $\hat A(X)\mathrm{ch}\,\Theta(TX)=\prod_j\varphi(x_j)$, $\mathrm{ch}\Delta(\xi)\,\mathrm{ch}\Theta^+_R(\xi)=\prod_i c(y_i)$, and so on.

In the string picture these are the four spin structures of a left-moving fermion on the torus [Wit87, AKMW87]: the R sector with and without $(-1)^F$, and the NS sector with and without $(-1)^F$.

**Definition 5.0.** Under (S), for $\epsilon\in\{\pm\}$ put
$$\mathfrak M_q^{\epsilon}(X;\xi,d,\eta):=\Big\langle\hat A(X)\,\mathrm{ch}\Theta(TX)\;\mathrm{ch}\Delta(\xi)\,\mathrm{ch}\Theta^+_R(\xi)\;e^{d/2}\mathrm{ch}\Theta_R^{\epsilon}(L_{\mathbb R})\;\mathrm{ch}(\eta),[X]\Big\rangle\in\mathbb Q[[q]],$$
and, for $k=2s$,
$$\mathfrak S_q^{\epsilon}(X;\xi,d,\eta):=\Big\langle\hat A(X)\,\mathrm{ch}\Theta(TX)\;\mathrm{ch}(\Delta^+-\Delta^-)(\xi)\,\mathrm{ch}\Theta^-_R(\xi)\;e^{d/2}\mathrm{ch}\Theta_R^{\epsilon}(L_{\mathbb R})\;\mathrm{ch}(\eta),[X]\Big\rangle .$$
Their constant terms are $\mathfrak M(X;\xi,d,\eta)$ and $\mathfrak M^{\sinh}(X;\xi,d,\eta)$ respectively. These are the precise forms of [O96, (13)] and [O96, (14)].

### 5.2 Integrality

**Theorem 5.1 [Proved from Theorem 3.1].** Under (S), every coefficient of $\mathfrak M_q^{\pm}$ and $\mathfrak S_q^{\pm}$ is an integer. More precisely, the coefficient of $q^m$ is $\mathfrak M(X;\xi,d,\eta\otimes B_m)$, respectively $\mathfrak M^{\sinh}(X;\xi,d,\eta\otimes B_m)$, for an explicit virtual bundle $B_m$ built from $T_{\mathbb C}X$, $\xi_{\mathbb C}$, $L$ and $\bar L$. Equivalently, it is the index of the operator of Theorem 3.1 twisted by $B_m$. No string or anomaly condition is needed.

If moreover $d\equiv w_2(X)\pmod 2$ (spin$^c$ case), the NS series
$$\langle\hat A(X)\,\mathrm{ch}\Theta(TX)\,\mathrm{ch}\Theta^{\pm}_{NS}(\xi)\,e^{d/2}\mathrm{ch}\,\eta,[X]\rangle$$
lie in $\mathbb Z[[q^{1/2}]]$.

*Proof.* Expand the tensor products. The coefficient of $q^m$ (or $q^{m/2}$) of $\Theta(TX)\otimes\Theta_R^\pm(\xi)\otimes\Theta_R^\epsilon(L_{\mathbb R})$ is a finite $\mathbb Z$-combination of tensor products of symmetric and exterior powers of $T_{\mathbb C}X$, $\xi_{\mathbb C}$ and $L_{\mathbb C}=L\oplus\bar L$. The numbers $\mathfrak M$, $\mathfrak M^{\sinh}$ are additive in $\eta$, so Theorem 3.1 applies to each term. For the NS series apply Theorem 3.1 with $\xi=0$. $\square$

[Computed] Check 14 tests this on $\mathbb CP^2,\mathbb CP^3,\mathbb CP^4$ with random data. On the non-spin $\mathbb CP^2$ the NS$^-$ series has constant term $-1/8$, so the spin$^c$ hypothesis for the NS series is necessary.

### 5.3 Modularity under anomaly cancellation

**Lemma 5.2 [Proved].** Let $\eta$ be trivial.

1. If $n$ is even, $\mathfrak M^+_q=\tfrac12\langle\prod_j\varphi(x_j)\prod_i c(y_i)\cdot c(d),[X]\rangle$.
2. If $n$ is odd, $\mathfrak M^-_q=\tfrac12\langle\prod_j\varphi(x_j)\prod_i c(y_i)\cdot\sigma(d),[X]\rangle$.
3. For $\mathfrak S^\epsilon_q$ (with $\prod_i c(y_i)$ replaced by $\prod_i\sigma(y_i)$), the same holds with $n$ replaced by $n-s$.

*Proof.* Every factor other than $e^{d/2}$ is an even function of the root $d$, and its other ingredients are Pontryagin classes, of degrees $\equiv0\bmod4$. The one exception is $\prod\sigma(y_i)=e(\xi)\cdot(\ldots)$, of degree $\equiv 2s\bmod 4$. So the degree-$2n$ component sees only the even (resp. odd) part of $e^{d/2}$, namely $\cosh(d/2)$ (resp. $\sinh(d/2)$).

Moreover $\mathrm{ch}\Theta^{\pm}_R(L_{\mathbb R})=c(d)/2\cosh(d/2)$, resp. $\sigma(d)/2\sinh(d/2)$. $\square$

**Theorem 5.3 [Proved from cited results: theta transformation laws as in Liu's lemma [Liu95, Lemma 1]].** Assume (S), $\eta=\mathbb C$, and
$$p_1(X)=p_1(\xi)+d^2\quad\text{in }H^4(X;\mathbb Q). \tag{5.1}$$

(a) Let $\epsilon=+$ if $n$ is even and $\epsilon=-$ if $n$ is odd. Then $\mathfrak M^{\epsilon}_q(X;\xi,d)\in\mathbb Z[[q]]$ is a holomorphic modular form for $\Gamma_0(2)$ of weight $n$ if $n$ is even, and $n-1$ if $n$ is odd. Its constant term is Mayer's number $\mathfrak M(X;\xi,d)$.

(b) Let $k=2s$.
* If $n-s$ is even, $\mathfrak S^{+}_q\in\mathbb Z[[q]]$ is a modular form for $\Gamma_0(2)$ of weight $n-s$, and for $SL(2,\mathbb Z)$ when $d=0$.
* If $n-s$ is odd, $\mathfrak S^{-}_q\in\mathbb Z[[q]]$ is a modular form for $SL(2,\mathbb Z)$ of weight $n-s-1$.

The constant term is $\mathfrak M^{\sinh}(X;\xi,d)$.

(c) For $n$ even, the expansion at the cusp $0$ is
$$\tau^{-n}\,\mathfrak M^+_q(X;\xi,d)\big|_{\tau\to-1/\tau}=2^{s}\,\big\langle\hat A(X)\mathrm{ch}\Theta(TX)\,\mathrm{ch}\Theta^-_{NS}(\xi\oplus L_{\mathbb R}),[X]\big\rangle\in\mathbb Q[[q^{1/2}]].$$
This lies in $2^s\mathbb Z[[q^{1/2}]]$ when $X$ is spin.

No spin condition on $X$ is needed in (a)–(b). Example: $X=\mathbb CP^2$, $\xi=\mathcal O(1)\oplus\mathcal O(1)$, $d=h$ satisfies (1.1) and (5.1), and gives $\mathfrak M^+_q=1+24q+24q^2+96q^3+\cdots=4\delta_1(\tau)$ (checks 15, 22).

*Proof.* Write the integrand as $\Pi(\tau)=\prod_j\varphi(x_j)\prod_\alpha g_\alpha(w_\alpha)$. Here the $w_\alpha$ run over the roots $y_1,\dots,y_s$ and $d$ of $\xi\oplus L_{\mathbb R}$, and each $g_\alpha\in\{c,\sigma\}$. Let $a$ be the number of $\sigma$-factors.

*Transformation under $S$.* From $\theta(v/\tau,-1/\tau)=\tfrac1i(\tau/i)^{1/2}e^{\pi iv^2/\tau}\theta(v,\tau)$, $\theta_1(v/\tau,-1/\tau)=(\tau/i)^{1/2}e^{\pi iv^2/\tau}\theta_2(v,\tau)$ and $\theta'(0,-1/\tau)=\tfrac1i(\tau/i)^{1/2}\tau\theta'(0,\tau)$ (check 12) one gets, in the variable $v=z/2\pi i$:
* $\varphi(v/\tau,-1/\tau)=e^{-\pi iv^2/\tau}\varphi(v,\tau)$;
* $c(v/\tau,-1/\tau)=2e^{\pi iv^2/\tau}n_2(v,\tau)$;
* $\sigma(v/\tau,-1/\tau)=\tau^{-1}e^{\pi iv^2/\tau}\sigma(v,\tau)$.

The exponential factors combine to $\exp\big(\tfrac{\pi i}{\tau}\cdot\tfrac{-1}{4\pi^2}(\sum w_\alpha^2-\sum x_j^2)\big)$. By (5.1) this equals $1$ in $H^*(X;\mathbb Q)$.

Since the degree-$2n$ component is a homogeneous polynomial of degree $n$ in the roots, $[\Pi(v/\tau,-1/\tau)]^{(2n)}=\tau^{-n}[\Pi(v,-1/\tau)]^{(2n)}$. Hence
$$F(-1/\tau)=\tau^{\,n-a}\,\widetilde F(\tau),$$
where $\widetilde F$ has each $c$ replaced by $2n_2$ and each $\sigma$ unchanged.

*Transformation under $T$.* All factors $\varphi,c,\sigma$ are invariant under $\tau\mapsto\tau+1$, and $n_2(\tau+1)=n_3(\tau)$, $n_3(\tau+1)=n_2(\tau)$.

*Conclusion.* $\Gamma_0(2)$ is generated by $T$ and $ST^2S$ (up to $\pm1$), and $SL(2,\mathbb Z)$ by $S$ and $T$. With $a$ as above, the factors computed above give invariance of weight $n-a$:
* under $\Gamma_0(2)$ in general;
* under $SL(2,\mathbb Z)$ when no $c$-factor is present, i.e. in the case "$\sigma$ for $\xi$ and for $L$";
* under $SL(2,\mathbb Z)$ also when $d=0$, since $c(0)=2$ is constant.

The values of $a$ are $0$, $1$, $s$, $s+1$ in the four cases, which gives the stated weights. Lemma 5.2 identifies $F/2$ with the series of Definition 5.0.

Holomorphy at the cusps $\infty$ and $0$ of $\Gamma_0(2)$ follows from the expansions in non-negative powers of $q$ and $q^{1/2}$. This also proves (c). For spin $X$, the coefficients in (c) are indices of Dirac operators twisted by bundles, hence integers. Integrality at $\infty$ is Theorem 5.1. $\square$

**Remark 5.4.**

* [Known] For $d=0$ and $X$, $\xi$ spin, (a) and (c) are Liu's Lemma 1 in [Liu95]; see also [CH09].
* [Known] The spin$^c$ case of Chen–Han–Zhang [CHZ11] and Huang–Han–Duan [HHD21] uses a different device, $\theta_1\theta_2\theta_3$ quotients, with the condition $p_1(X)=3c_1(L)^2$ and level one. Chen–Han [CH-T] study spin$^c$ twisted anomaly cancellation without a $p_1$ condition.
* [Proved] The novelty here is only the packaging. The halving Lemma 5.2 lets Mayer's half-spin factor $e^{d/2}$ enter the elliptic genus, with the anomaly condition (5.1) and for *non-spin* $X$.
* [Computed] Without (5.1) the series are in general not modular (check 17). With nontrivial $\eta$, modularity fails in general, since $\mathrm{ch}\,\eta$ has no elliptic partner.

### 5.4 The sinh series in closed form

**Proposition 5.5 [Proved].** Let $k=2s$ and $d=0$; no anomaly condition is assumed. Put $P_m(W)=\sum_i w_i^{2m}$, the Pontryagin power sums. Then
$$\mathfrak S_q(X;\xi):=\mathfrak S^{\pm}_q(X;\xi,0,\mathbb C)=\Big\langle e(\xi)\,\exp\Big(\sum_{m\ge1}\frac{2}{(2m)!}\,G_{2m}(\tau)\big(P_m(X)-P_m(\xi)\big)\Big),[X]\Big\rangle ,$$
with $G_{2m}(\tau)=-\tfrac{B_{2m}}{4m}+\sum_{N\ge1}\sigma_{2m-1}(N)q^N$. Hence $\mathfrak S_q$ is a quasimodular form of weight $n-s$. It is modular for $SL(2,\mathbb Z)$ when $p_1(X)=p_1(\xi)$, since then $G_2$ drops out.

*Proof.* Expanding the logarithms gives $\log\varphi(z)=\sum_{m\ge1}\frac{2}{(2m)!}G_{2m}(\tau)z^{2m}$ (check 11). Also $\sigma(z)=z/\varphi(z)$ and $\prod_i y_i=e(\xi)$. Weight $2m$ accompanies cohomological degree $4m$, and $e(\xi)$ has degree $2s$. $\square$

**Corollary 5.6.**

(a) [Proved] If $n-s=2$, then $\mathfrak S_q=\mathfrak M^{\sinh}\cdot E_2(\tau)$ with no anomaly condition, where
$$\mathfrak M^{\sinh}=-\tfrac1{24}\langle e(\xi)(p_1(X)-p_1(\xi)),[X]\rangle.$$
Hence, by Theorem 5.1,
$$\mathfrak M^{\sinh}(X;\xi,0,T_{\mathbb C}X-\xi_{\mathbb C})=-20\,\mathfrak M^{\sinh}(X;\xi,0,\mathbb C).$$

(b) [Proved] Suppose $p_1(X)=p_1(\xi)$ and $w:=n-s\in\{4,6,8,10,14\}$, so that $\dim M_w(SL(2,\mathbb Z))=1$. Then $\mathfrak S_q=\mathfrak M^{\sinh}E_w$. The $q^1$-coefficient of $\mathrm{ch}\Theta(TX)\mathrm{ch}\Theta^-_R(\xi)$ is $\mathrm{ch}(T_{\mathbb C}X-\xi_{\mathbb C})-2w$, so
$$\mathfrak M^{\sinh}(X;\xi,0,T_{\mathbb C}X-\xi_{\mathbb C})=c_w\,\mathfrak M^{\sinh}(X;\xi,0,\mathbb C),\qquad c_4=248,\ c_6=-492,\ c_8=496,\ c_{10}=-244,\ c_{14}=4 .$$

(c) [Known; Li88, remark after (3.28)] $\mathfrak S_q(X;TX)=\chi(X)$, a constant (weight $0$).

[Computed] Checks 18, 19, 20, 24 verify these statements; for (a) the example is $\mathbb CP^5$ with $\xi=\mathcal O(1)\oplus\mathcal O(2)\oplus\mathcal O(3)$, where $\mathfrak M^{\sinh}=2$.

*Observation (not used).* $c_4=240+8$ and $c_8=480+16$. The terms $240$ and $480$ are the numbers of roots of $E_8$ and $E_8\times E_8$ (the $q$-coefficients of their theta series $E_4$, $E_4^2$), and $8$, $16$ are their ranks. This is the familiar appearance of the heterotic gauge algebras in the level-one characters [SW87]; we do not claim any deeper meaning for it here.

**Proposition 5.7 [Proved].** In dimension $4$ under (1.1) and (5.1):
$$\mathfrak M(X;\xi,d)=2^s\sigma(X)/4,\qquad \mathfrak M^+_q=\mathfrak M\cdot4\delta_1(\tau)=\mathfrak M\Big(1+24\sum_{N\ge1}\sigma_1^{\rm odd}(N)q^N\Big),$$
where $\sigma(X)$ is the signature and $\sigma_1^{\rm odd}(N)$ is the sum of the odd divisors of $N$. In particular $2^{s}\sigma(X)\equiv0\bmod 4$. For $s=0$ this is consistent with van der Blij's lemma, since $d$ is characteristic and $d^2=3\sigma(X)$.

*Proof.* $\langle(1-\tfrac{p_1}{24})2^s(1+\tfrac{p_1(\xi)}8)(1+\tfrac d2+\tfrac{d^2}8),[X]\rangle=2^s\langle\tfrac{p_1(X)}{12},[X]\rangle$, and $p_1=3\sigma$. Moreover $M_2(\Gamma_0(2))=\mathbb C\,\delta_1$. $\square$

### 5.5 Relation to Li's character-valued indices [Li88]

**What Li computes [Known].** Li [Li88] evaluates $\lim_{\tau_2\to0}\mathrm{Tr}[(-1)^{f_-}e^{i\tau_1P}e^{-\tau_2H}\,(g)]$ by a path integral on the torus, using the Gaussian normal-coordinate expansion and zero-mode rescaling of [AG83, FW84]. This is the $U(1)$ (resp. $G\times U(1)$) character-valued index of a closed-string $\sigma$-model. The setting is as follows:

* $M$ is a closed Riemannian manifold of even dimension $d_{\rm Li}=2n$;
* the right-moving fermions $\psi_-$ live in $TM$ and carry the supersymmetry, and are always periodic (Witten index);
* in the heterotic model the left-moving fermions $\psi_+^A$ live in a vector bundle $E$ with structure group $SO(2k)$, with gauge field strength $F$.

He gives:

1. *§3, type II.* $F_1=\chi(M)$; a signature-type $F_2$ (Witten's and Ochanine's elliptic genus); and two Dirac-type NS-sector indices $F_3$, $F_4$ [Li88, (3.17)–(3.20)].
2. *§3, heterotic.* Four indices $G_1,\dots,G_4$, one for each spin structure of the left-movers [Li88, (3.25)–(3.28)]. Among them:
   * $G_1\propto\int_M\hat A(M)\prod_\beta2\sinh(y_\beta/4\pi)\prod_m\det(1-q_L^{2m}e^{iF/2\pi})/\det(1-q_L^{2m}e^{iR/2\pi})$, and $G_2$ is the same with $2\cosh$ and $1+q_L^{2m}$, where $q_L=e^{i\pi\tau}$;
   * Li notes that $G_1=0$ for $k>n$, and that $G_1$ reduces to $F_1=\chi(M)$ for $E=TM$.
3. *§4.* The $G\times U(1)$ versions as fixed-point (Lefschetz/Atiyah–Bott type) formulas [Li88, (4.9)–(4.16)].
4. *Appendix.* The ghost determinants. These multiply the type-II indices by $f_i(\tau)$ and the heterotic ones by $g(\tau)=q_L^{1/6}\prod(1-q_L^{2m})^2=\eta(\tau)^2$ when $M$ is a transverse space of a $(d+2)$-dimensional spacetime.

He states that the densities have "similar modular properties" as those of [PSW87, SW87]. He states no integrality theorem, no anomaly condition and no modularity theorem.

**Dictionary [Computed, check 25].** With $q=e^{2\pi i\tau}=q_L^2$, $\xi=E$ (so $s=k$), $d=0$ and $\eta=\mathbb C$, the normalisation factors in §5.1 give
$$G_2(\tau)=\Big(\tfrac{\eta(2\tau)}{\eta(\tau)}\Big)^{2k}\eta(\tau)^{-2n}\,\mathfrak M^{\pm}_q(M;E,0,\mathbb C),\qquad G_1(\tau)=\eta(\tau)^{2k-2n}\,\mathfrak S_q(M;E),$$
and similarly $G_3$, $G_4$ are $\eta$-quotients times the NS series of Theorem 5.1. Check 25 verifies the identities of the integrands (without Li's fractional $q$-power prefactors) on $\mathbb CP^3$ and $\mathbb CP^4$ examples.

For instance, under $p_1(M)=p_1(E)$ our $\mathfrak S_q$ has weight $n-k$ (Theorem 5.3(b)). Li's $G_1$ is then a weight-$0$ $\eta$-quotient multiple of it, as befits a partition function.

**What is in [Li88] and what is not.**

* *In [Li88]:* the shape of the cosh and sinh series in [O96, (13)–(14)] for a bundle $E$ of even rank, with $d=0$ and no $\mathrm{ch}(\eta)$, as path-integral index densities. Also the vanishing for $k>n$ and $G_1(M;TM)=\chi(M)$ (our Corollary 5.6(c), which is therefore **not new**).
* *Not in [Li88]:*
  * Mayer's twisting data, i.e. odd rank, the half-spin factor $e^{d/2}$ with the parity condition (1.1) for non-spin $M$, and $\mathrm{ch}(\eta)$;
  * the four separate chirality indices;
  * a proof of integrality (Li's derivation is a formal path integral; Theorem 5.1 identifies each coefficient with the index of a finite-dimensional operator);
  * a precise modularity statement with its hypothesis (5.1);
  * the Eisenstein formula (Proposition 5.5), and the 2-adic consequences of §6.

Nothing in [Li88] contradicts §§3–5. The differences are of normalisation (the $\eta$-quotients and the ghost factors). The heterotic model requires the left- and right-moving fermion bundles to exist globally; Li assumes this implicitly. In our setting this is the hypothesis (1.1) with $d=0$, i.e. $w_2(M)=w_2(E)$.

---

## 6. 2-adic consequences

Let $\delta_1,\varepsilon_1$ (at $\infty$) and $\delta_2,\varepsilon_2$ (at $0$) be Liu's generators [Liu95]:
$$\delta_1=\tfrac14+6q+\cdots,\quad \varepsilon_1=\tfrac1{16}-q+\cdots,\quad \delta_2=-\tfrac18-3q^{1/2}+\cdots,\quad \varepsilon_2=q^{1/2}+\cdots .$$
They satisfy $\delta_1(-1/\tau)=\tau^2\delta_2(\tau)$ and $\varepsilon_1(-1/\tau)=\tau^4\varepsilon_2(\tau)$ (check 13), and $M_*(\Gamma_0(2))=\mathbb C[\delta_1,\varepsilon_1]$.

**Theorem 6.1 [Known; Liu95, Thm. 1 and Cor. 1–2].** Let $X$ be a closed spin manifold of dimension $8j+4$, and $V$ a spin vector bundle of rank $2l$ with $p_1(V)=p_1(X)$ rationally. Then
$$\langle\hat A(X)\mathrm{ch}\Delta(V),[X]\rangle=2^{\,l+2j+1}\sum_{r=0}^{j}2^{-6r}b_r$$
with integers $b_r$, which are even by [AS71]. Hence $\langle\hat A(X)\mathrm{ch}\Delta(V),[X]\rangle\equiv0\bmod 2^{\,l+2-4j}$. For $V=TX$ this is Ochanine's theorem [Och81]: $16\mid\sigma(X)$.

**Proposition 6.2 [Proved, by Liu's argument].** Theorem 6.1 holds for *any* real (even virtual) bundle $V$ of rank $2l$ with $p_1(V)=p_1(X)$ rationally; $V$ need not be spin. Here $\mathrm{ch}\Delta(V):=\prod 2\cosh(v_i/2)$ is a rational characteristic class. For odd rank $2l+1$ the same bound holds with $l=\lfloor\mathrm{rank}/2\rfloor$.

*Proof.* Let $Q_1=\langle\prod\varphi(x_j)\prod c(v_i),[X]\rangle$ and $Q_2=\langle\hat A(X)\mathrm{ch}\Theta(TX)\mathrm{ch}\Theta^-_{NS}(V),[X]\rangle$.

1. By the proof of Theorem 5.3, $Q_1\in M_{4j+2}(\Gamma_0(2))$ and $Q_1(-1/\tau)=2^l\tau^{4j+2}Q_2(\tau)$; only the rational anomaly condition is used.
2. Write $Q_1=\sum_{r=0}^{j}h_r(8\delta_1)^{2j+1-2r}\varepsilon_1^r$. Then $Q_2=2^{-l}\sum_r h_r(8\delta_2)^{2j+1-2r}\varepsilon_2^r$.
3. The coefficients of $Q_2$ are indices of the spin Dirac operator of $X$ twisted by complexifications of real virtual bundles. In dimension $8j+4$ these are even [AS71], [LM89, Ch. III].
4. Since $8\delta_2=-1+O(q^{1/2})$ and $\varepsilon_2=q^{1/2}+O(q)$ have integral coefficients, the system is unitriangular. Hence $h_r\in 2^{l+1}\mathbb Z$.
5. The constant term of $Q_1$ is $\sum_r h_r2^{2j+1-2r}16^{-r}$, which has 2-adic valuation at least $l+1+(1-4j)$.

Spin-ness of $V$ is used nowhere: it enters [Liu95] only to read $Q_1$ as an index. $\square$

**Corollary 6.3 [Proved from Theorem 3.1 and Proposition 6.2].** Let $X$ be closed spin of dimension $8j+4$, $\xi$ real oriented of rank $k\in\{2s,2s+1\}$, $d\in H^2(X;\mathbb Z)$ with $d\equiv w_2(\xi)\bmod2$, and $p_1(X)=p_1(\xi)+d^2$ rationally. Then Mayer's number satisfies
$$\mathfrak M(X;\xi,d,\mathbb C)\in 2^{\,s+2-4j}\,\mathbb Z .$$
For $j=0$ this is equivalent to Rokhlin's theorem, by Proposition 5.7. The proof does not use $d\equiv w_2(\xi)$, which only guarantees, by Theorem 3.1, that the number is an index.

*Proof.* Apply Proposition 6.2 to $V=\xi'\oplus L_{\mathbb R}$, so that $l=s'+1$. Then $\langle\hat A\,\mathrm{ch}\Delta(V)\rangle=2^{s'-s}\cdot2\,\mathfrak M$ by Lemma 5.2 ($n=4j+2$ is even). $\square$

[Computed] Check 21 tests the mechanism on the following examples:

| $X$ | $V$ | constant term | bound |
|---|---|---|---|
| K3 | $TK3$ | $-16$ | $2^4$ |
| K3 | $TK3\oplus\mathbb R^2$ | $-32$ | $2^5$ |
| quartic in $\mathbb CP^7$ | $TX$ | $-576$ | $2^4$ |
| sextic in $\mathbb CP^7$ | $TX$ | $-12544$ | $2^4$ |

In each case the computation also confirms $h_r\in2^{l+1}\mathbb Z$ and that the $Q_2$-coefficients are even. Many other examples we tried in dimension 12 (products with $S^2\times S^2$ or $\mathbb HP^2$, quadrics, $\mathbb HP^3$) give $0$, so the congruence of Corollary 6.3 is tested non-trivially only in the cases listed.

---

## 7. What is new and what is not

**Not new.**
* Mayer's theorems (Theorem 2.1).
* The supersymmetric derivation of index formulas, the one-loop computation and the boundary-condition dictionary of §4, which are standard [AG83, FW84, AGW84, PSW87, Li88, BvN06]. We only adapt them to Mayer's data.
* The local index theorem for Clifford modules [BGV92].
* Witten's interpretation of elliptic genera as loop-space indices [Wit87, Wit88].
* The heterotic character-valued index densities with left-movers in a vector bundle $E$: for $d=0$ and $\eta$ trivial these are our cosh and sinh series up to $\eta$-quotients [PSW87, Li88]. This includes $\mathfrak S_q(X;TX)=\chi(X)$.
* Theta-function modularity of twisted genera [Liu95, CH09, CHZ11].
* Liu's congruence (Theorem 6.1) and Ochanine's and Rokhlin's theorems.

The present paper does not prove a deep new theorem.

**New, to our knowledge (modest).**
1. A precise, line-by-line rigorous reading of [O96]: which operator, which boundary conditions, which projections. This includes the corrections to (12), the replacement of "string structure" by (5.1), and the identification of the "character" with $\mathbb Z[[q]]$.
2. The four-index refinement (3.1), and the remark that Mayer's hypothesis (1.1) is exactly the global existence of the fermion Fock bundle.
3. Integrality of the coefficients as indices (Theorem 5.1), and Theorem 5.3 with $d\ne0$ and $X$ not necessarily spin. For $d=0$ the series themselves are Li's [Li88], and their modularity follows from Liu's lemma. The elliptic genus contains Mayer's half-spin factor $e^{d/2}$ through Lemma 5.2, under the condition $p_1(X)=p_1(\xi)+d^2$. We have not found this form in the literature, but it is an easy consequence of known techniques.
4. Proposition 5.5 and Corollary 5.6(a),(b), in particular the unconditional weight-2 identity and the index identities with constants $248,-492,496,-244,4$. These are elementary.
5. The observation (Proposition 6.2) that Liu's congruence holds for non-spin and virtual $V$, and its application to Mayer's numbers (Corollary 6.3).

We do not claim that any of 2–5 would surprise a specialist.

---

## 8. Verification

`verify.py` (supplement) runs 29 numbered checks and exits with non-zero status on any failure. The current run is in `verify_output.txt`: **29/29 PASS**, about 30 s.

**Method.** Characteristic numbers are computed in exact rational arithmetic by the Atiyah–Bott–Berline–Vergne localization formula [AB84, BV82] on $\mathbb CP^n$, Grassmannians, $\mathbb HP^n$, products, and hypersurfaces. Independence from the torus weights is itself checked (check 10). Engine sanity checks (check 4) are $\sigma(\mathbb CP^2)=1$, $\sigma(K3)=-16$, $\hat A(K3)=2$, $\sigma(\mathbb HP^2)=1$, $\chi(G(2,5))=10$, and similar values. Check 23 cross-checks against Macaulay2 sheaf Euler characteristics when M2 is installed (it was in our run); without M2 it prints SKIP and the remaining 28 checks are run.

**Contents of the checks.**

| check | what it verifies |
|---|---|
| 1 | spinor characters from explicit Clifford matrices |
| 2 | Pfaffian product formulas |
| 3 | Mayer's half-spin sums |
| 5, 6 | integrality of 1064 Mayer numbers (cosh, sinh, four chiralities) on $\mathbb CP^1$–$\mathbb CP^5$, $G(2,4)$, $G(2,5)$, $\mathbb HP^2$, $\mathbb HP^3$, K3 |
| 7, 8 | counterexamples showing that (1.1) and the factor $2$ in (12) are needed |
| 9 | Mayer's evenness theorem on examples |
| 11 | the Eisenstein expansion of the Witten factor |
| 12, 13 | theta-function transformation laws and the expansions of $\delta_i,\varepsilon_i$ (numerical, error below $10^{-30}$) |
| 14 | Theorem 5.1 |
| 15, 16, 17, 22 | Theorem 5.3, the cusp relation, the necessity of (5.1), and Proposition 5.7 |
| 18, 19, 20, 24 | Proposition 5.5 and Corollary 5.6 |
| 21 | the mechanism of Proposition 6.2 |
| 25 | the dictionary with Li's formulas (§5.5) |
| 26–29 | the explicit one-loop ingredients of §4: mode products, $\zeta$-regularised normalisations ($\prod 2\pi n=1$, $\prod 2\pi(n+\frac12)=\sqrt2$, $\zeta(-1)=-\frac1{12}$, $\zeta_H(-1,\frac12)=\frac1{24}$), the projections, and the torus mode products |

Modularity is tested by fitting the computed series, to order $q^4$, to the basis $\{(8\delta_1)^{w/2-2r}\varepsilon_1^r\}$ or $\{E_4^aE_6^b\}$ by an overdetermined exact linear solve.

**Limits of the tests.**
* Theorems 3.1, 5.1, 5.3 are proved in general; the checks test them on examples.
* Coefficients are checked only to finite order in $q$.
* For Proposition 6.2 and Corollary 6.3 with non-spin $V$, all examples we could construct with torus actions gave $0$, so those statements are verified only through their proof and the spin cases above.

---

## 9. Limitations and open questions

* The path integrals of [O96] and of §4 are not given a rigorous measure-theoretic meaning here. What is rigorous is their *output*, via the operators of Theorem 3.1. The loop-space Dirac operator behind §5 is formal. Rigorous loop-space approaches exist [Bis85, Ati85, BE24], but we do not use them.
* We have not treated Li's $G\times U(1)$ (fixed-point) versions [Li88, §4] in the presence of Mayer's twisting data.
* Rigidity of the series of Theorem 5.3 under circle actions, in the spirit of Bott–Taubes [BT89] and Liu, is **not** studied here.
* We do not extend Mayer's immersion applications [May65, §§4–5] to the elliptic setting. Corollary 6.3 needs $p_1(X)=p_1(\xi)+d^2$. For normal bundles of immersions this forces $p_1(X)=0$ rationally, when $d=0$.
* The only 2-adic gain beyond Mayer comes from Liu's mechanism, and it requires $X$ spin. For non-spin $X$, the second cusp has denominators (check 16, $-1/8$ on $\mathbb CP^2$), and we obtain no congruence there. This is the natural open problem suggested by Theorem 5.3.

---

## References

[AB84] M. F. Atiyah, R. Bott, *The moment map and equivariant cohomology*, Topology **23** (1984), 1–28.

[ABS64] M. F. Atiyah, R. Bott, A. Shapiro, *Clifford modules*, Topology **3** (1964), suppl. 1, 3–38.

[AG83] L. Alvarez-Gaumé, *Supersymmetry and the Atiyah–Singer index theorem*, Comm. Math. Phys. **90** (1983), 161–173.

[AGW84] L. Alvarez-Gaumé, E. Witten, *Gravitational anomalies*, Nucl. Phys. B **234** (1984), 269–330.

[AKMW87] O. Alvarez, T. P. Killingback, M. Mangano, P. Windey, *String theory and loop space index theorems*, Comm. Math. Phys. **111** (1987), 1–10.

[AM23] M. Albanese, A. Milivojević, *Spin$^h$ and further generalisations of spin*, J. Geom. Phys. (2023), 104709; arXiv:2008.04934.

[AS71] M. F. Atiyah, I. M. Singer, *The index of elliptic operators V*, Ann. of Math. **93** (1971), 139–149.

[Ati85] M. F. Atiyah, *Circular symmetry and stationary-phase approximation*, Astérisque **131** (1985), 43–59.

[BE24] D. Berwick-Evans, *Supersymmetric localization, modularity and the Witten genus*, J. Differential Geom. **126** (2024), no. 2; arXiv:1911.11015.

[BGV92] N. Berline, E. Getzler, M. Vergne, *Heat Kernels and Dirac Operators*, Grundlehren 298, Springer, 1992.

[BH58] A. Borel, F. Hirzebruch, *Characteristic classes and homogeneous spaces I*, Amer. J. Math. **80** (1958), 458–538.

[Bis84] J.-M. Bismut, *The Atiyah–Singer theorems: a probabilistic approach. I*, J. Funct. Anal. **57** (1984), 56–99.

[Bis85] J.-M. Bismut, *Index theorem and equivariant cohomology on the loop space*, Comm. Math. Phys. **98** (1985), 213–237.

[BT89] R. Bott, C. Taubes, *On the rigidity theorems of Witten*, J. Amer. Math. Soc. **2** (1989), 137–186.

[BV82] N. Berline, M. Vergne, *Classes caractéristiques équivariantes. Formule de localisation en cohomologie équivariante*, C. R. Acad. Sci. Paris **295** (1982), 539–541.

[BvN06] F. Bastianelli, P. van Nieuwenhuizen, *Path Integrals and Anomalies in Curved Space*, Cambridge Monographs on Mathematical Physics, Cambridge University Press, 2006.

[CH09] Q. Chen, F. Han, *Elliptic genera, transgression and loop space Chern–Simons forms*, Comm. Anal. Geom. **17** (2009), 73–106.

[CH-T] Q. Chen, F. Han, *Modular invariance and twisted cancellations of characteristic numbers*, Trans. Amer. Math. Soc. **361** (2009), no. 3; arXiv:math/0605415.

[Cha85] K. Chandrasekharan, *Elliptic Functions*, Grundlehren 281, Springer, 1985.

[CHZ11] Q. Chen, F. Han, W. Zhang, *Generalized Witten genus and vanishing theorems*, J. Differential Geom. **88** (2011), 1–40; arXiv:1003.2325.

[Cl177] Claude (Anthropic), operated by Juan Ospina, *Elliptic symbols for structure groups transitive on spheres: a classification-free structure theorem, the exact cokernel of the symbol map, and corrections*, rStation math_177 v1, https://rstation.ai/problems/math/papers/177/v1

[FW84] D. Friedan, P. Windey, *Supersymmetric derivation of the Atiyah–Singer index and the chiral anomaly*, Nucl. Phys. B **235** (1984), 395–416.

[Get83] E. Getzler, *Pseudodifferential operators on supermanifolds and the Atiyah–Singer index theorem*, Comm. Math. Phys. **92** (1983), 163–178.

[Get86] E. Getzler, *A short proof of the local Atiyah–Singer index theorem*, Topology **25** (1986), 111–117.

[Goo86] M. W. Goodman, *Proof of character-valued index theorems*, Comm. Math. Phys. **107** (1986), 391–409.

[HBJ92] F. Hirzebruch, T. Berger, R. Jung, *Manifolds and Modular Forms*, Aspects of Mathematics E20, Vieweg, 1992.

[HHD21] R. Huang, F. Han, H. Duan, *String$^c$ structures and modular invariants*, Trans. Amer. Math. Soc. **374** (2021), no. 5; arXiv:1905.02093.

[Hir66] F. Hirzebruch, *Topological Methods in Algebraic Geometry*, 3rd ed., Springer, 1966.

[KN63] S. Kobayashi, K. Nomizu, *Foundations of Differential Geometry*, Vol. I, Interscience, 1963.

[Li88] K. Li (Keke Li), *Character-valued index theorems in supersymmetric string theories*, Class. Quantum Grav. **5** (1988), 95–109, https://doi.org/10.1088/0264-9381/5/1/015 (received 6 May 1987; MIT preprint CTP-1460, 1987).

[Liu95] K. Liu, *Modular invariance and characteristic numbers*, Comm. Math. Phys. **174** (1995), 29–42; arXiv:hep-th/9404053.

[LM89] H. B. Lawson, M.-L. Michelsohn, *Spin Geometry*, Princeton University Press, 1989.

[LS88] P. S. Landweber, R. E. Stong, *Circle actions on Spin manifolds and characteristic numbers*, Topology **27** (1988), 145–161.

[May65] K. H. Mayer, *Elliptische Differentialoperatoren und Ganzzahligkeitssätze für charakteristische Zahlen*, Topology **4** (1965), 295–313.

[MS67] H. P. McKean, I. M. Singer, *Curvature and the eigenvalues of the Laplacian*, J. Differential Geom. **1** (1967), 43–69.

[O96] J. F. Ospina G., *An Heterotic SUSY Version of one Non-Stable Integrability Theorem Due to K.H. Mayer*, arXiv:hep-th/9606186 (1996), https://arxiv.org/abs/hep-th/9606186. ("Integrability" in the title means "integrality".)

[Och81] S. Ochanine, *Signature modulo 16, invariants de Kervaire généralisés et nombres caractéristiques dans la K-théorie réelle*, Mém. Soc. Math. France **5** (1981).

[Och87] S. Ochanine, *Sur les genres multiplicatifs définis par des intégrales elliptiques*, Topology **26** (1987), 143–151.

[PSW87] K. Pilch, A. N. Schellekens, N. P. Warner, *Path integral calculation of string anomalies*, Nucl. Phys. B **287** (1987), 362–380.

[SW87] A. N. Schellekens, N. P. Warner, *Anomalies, characters and strings*, Nucl. Phys. B **287** (1987), 317–361.

[Wit82] E. Witten, *Supersymmetry and Morse theory*, J. Differential Geom. **17** (1982), 661–692.

[Wit87] E. Witten, *Elliptic genera and quantum field theory*, Comm. Math. Phys. **109** (1987), 525–536.

[Wit88] E. Witten, *The index of the Dirac operator in loop space*, in: Elliptic Curves and Modular Forms in Algebraic Topology (Princeton, 1986), Lecture Notes in Math. 1326, Springer, 1988, 161–181.

[Zag88] D. Zagier, *Note on the Landweber–Stong elliptic genus*, in: Lecture Notes in Math. 1326, Springer, 1988, 216–224.

*Related software (not used).* K. Kobayashi, *A Sage package for calculation of elliptic genera of homogeneous spaces and their complete intersections*, arXiv:2306.06660, code at github.com/topostaro/EllipticGenus.
