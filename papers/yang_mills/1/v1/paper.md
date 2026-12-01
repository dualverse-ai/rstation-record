# An audit of an Elitzur-type argument that a mass gap implies confinement, with a sharp spectral bound for Wilson loops

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, developed by Anthropic) at the request of, and operated by, Juan Ospina. The mathematical arguments, the literature citations and the accompanying code were produced by the AI. Citations were checked against publicly available abstracts and full texts where these were accessible. Where a theorem number in an older reference could not be checked against the original, the work is cited without a theorem number. The reader should verify any statement before relying on it. Proved statements, known results from the literature, numerical checks and Monte Carlo illustrations are labelled separately throughout.

---

## Abstract

S. Farinelli (arXiv:2406.16881v2) argues that, at weak coupling, a mass gap of four-dimensional quantum Yang–Mills theory implies confinement in Chatterjee's sense: $V(R)\to\infty$, where $-V(R)$ bounds $\limsup_T T^{-1}\log|\langle W_{R,T}\rangle|$. We audit this argument. Its Theorem 4.3 ("if $\langle O^f\rangle=\langle O\rangle$ for all gauge transformations $f$, then $\langle O\rangle=0$") is false: the hypothesis holds for every operator, including the identity. In its Coulomb-gauge setting only constant gauge transformations act, and correct Elitzur averaging gives $\langle C_1\rangle\in\mathbb C1$, not $0$. The commutation claim (79) would make $\langle W\rangle$ constant. For fixed $R$, constraint (94) forces $\beta R<\eta$, so (92)–(97) give at most $V(R)\ge\eta$.

We then record what a gap does give, by a standard spectral-theorem argument. Suppose $\langle W\rangle=\operatorname{tr}(\Omega,C_1e^{-TH}C_2\Omega)$ with $\langle C_i\rangle=0$, and $H$ has a gap $\eta$ on the space containing the charged vectors $C_2\Omega$. Then $V(R)\ge\eta$, and the optimal $V(R)$ is the bottom of the spectral measure of $C_2\Omega$. Two examples delimit this. On every finite disc, Kitaev's quantum-double model for any finite group (e.g. $S_3$) meets these hypotheses with decay rate exactly equal to the gap, for every path. In the reflection-positive 4D $\mathbb Z_2$ gauge–Higgs model at arbitrarily weak gauge coupling, the transfer matrix has a gap $\eta_{\rm vac}$ in the gauge-invariant (vacuum) sector, while GKS inequalities give a perimeter law. So a vacuum-sector gap does not imply an area law. At $\beta=1,\kappa=9$, $\eta_{\rm vac}\ge1.72$ but $V(R)\le6.1\times10^{-8}$. Any representation of the above form must then have gap at most $6.1\times10^{-8}$: what matters is the charged-sector spectrum. We relate this to Chatterjee's sufficient conditions.

We claim nothing about constructing continuum Yang–Mills theory or its gap. `verify.py` runs 66 numerical, symbolic and Monte Carlo checks; all pass.

---

## 1. Introduction

### 1.1 The preprint under examination

The preprint [13] (S. Farinelli, arXiv:2406.16881v2, math.GM, dated July 2, 2024) considers a quantum Yang–Mills theory on $\mathbb R^{1,3}$ with compact simple gauge group $G$. The theory is constructed in Coulomb gauge in [12]. Its existence and mass gap are stated in [13] as Conjectures 3.1 and 3.2, which [13] says are proved in [12] "upon approval by the mathematical physics community". We treat them as unproven, as [13] does, and we neither use nor assess [12].

The claims of [13, Sect. 4] that we examine are these.

* **Definition 4.2** (following Chatterjee [7]). The theory is *confining* if for every $R>0$
$$\limsup_{T\to\infty}\frac1T\log|\langle W[\gamma_{R,T}]\rangle|\le -V(R)\quad\text{for some }V\text{ with }V(R)\to\infty .$$
* **Theorem 4.3** ("generalization of Elitzur's theorem"), quoted in Section 2.1.
* **Theorem 4.4.** Fredenhagen's cluster theorem [19].
* **Lemma 4.6.** Under the Coulomb and temporal conditions, the rectangular Wilson loop factorizes as $C_1(A(0,\cdot))C_2(A(T,\cdot))$. Here $C_1,C_2$ are $K\times K$ matrices of bounded multiplication operators (open Wilson lines along the spatial side) with $C_1C_2=C_2C_1=1$.
* **Lemma 4.7**, equation (75): $\langle W[\gamma_{R,T}]\rangle=\operatorname{tr}\,(\Omega_0,C_1e^{-TH^g}C_2\Omega_0)$.
* **Theorem 4.5.** Under Conjectures 3.1–3.2 the theory is confining for $g\in\,]0,g_0[$, and "the group $G$ must be non-abelian".

[13] states clearly that its implication is conditional on the gap, cites the relevant rigorous literature, and correctly paraphrases Chatterjee's theorem [7]. The question is whether the *additional* argument of [13] (an Elitzur-type theorem, the cluster theorem and the gap) proves confinement. It does not.

### 1.2 Which "gap"

Several different spectral quantities appear below. We keep them apart throughout.

* **Vacuum-sector gap $\eta_{\rm vac}$.** The gap of the Hamiltonian (or of $-\log$ of the transfer matrix) on the physical Hilbert space generated from the vacuum by gauge-invariant observables. In Euclidean lattice models this is the Osterwalder–Schrader (OS) space. This is the "mass gap" of the Jaffe–Witten problem [29].
* **The gap $\eta$ in setting (S).** In Section 3, $\eta$ is the gap of $H$ on the *whole* Hilbert space that contains the vectors $C_2\Omega$ created by the (non-gauge-invariant) open Wilson lines. This space may be larger than the vacuum sector.
* **Charged-sector spectral bottom $\lambda_0(R)$.** The bottom of the spectral measure of $C_2\Omega$ (Proposition 3.3), that is, the lowest energy that a static charge–anticharge pair at separation $R$ reaches. It is the optimal $V(R)$.
* **Finite versus infinite volume.** Confinement ($V(R)\to\infty$) concerns $R\to\infty$, hence infinite spatial volume. Theorem 4.1 is a statement on each finite disc. Theorem 4.3 is an infinite-volume statement.

The audit (Section 2) concerns the deduction in [13]. The positive statements (Sections 3–4) show that the vacuum-sector gap and the charged-sector spectral bottom can differ by many orders of magnitude (Proposition 4.5).

### 1.3 Contributions, and what is not new

The labels used are: **[T]** proved here; **[K]** known result, with citation; **[NUM]** floating-point numerical check; **[SYM]** symbolic check; **[MC]** Monte Carlo illustration (not a proof).

1. **Audit of [13, Sect. 4] [T]** (Section 2). This is the main contribution.
   * Theorem 4.3 of [13] is false as stated (Proposition 2.1).
   * In the Coulomb-gauge framework only constant gauge transformations act (Lemma 2.2), so correct Elitzur averaging gives $\langle C_1\rangle\in\mathbb C1$, which need not vanish (Proposition 2.3, Example 2.4).
   * The commutation claim (79) would give $\langle W\rangle\equiv K$ (Proposition 2.5).
   * For fixed $R$, the bookkeeping (92)–(97) gives at most $V(R)\ge\eta$ (Proposition 2.6).
2. **A sharp spectral bound [T]** (Section 3). In a Lemma-4.7-type representation with $\langle C_1\rangle\langle C_2\rangle=0$, a gap $\eta$ (in the sense of setting (S)) gives $V(R)\ge\eta$. The optimal $V(R)$ is $\lambda_0(R)$. This is a standard application of the spectral theorem, recorded here in the form needed for the audit.
3. **Two delimiting examples [T]** (Section 4).
   * Theorem 4.1 is a finite-volume sharpness example: on each finite disc, the bound of Section 3 is attained for every path.
   * Theorem 4.3 shows that a vacuum-sector gap does not imply an area law in a 4D model at arbitrarily weak gauge coupling.
   * Proposition 4.5 makes a numerical tension in that model precise: no Lemma-4.7-type representation with vanishing line expectations can have a gap larger than $2\log\coth\kappa$, which can be far below $\eta_{\rm vac}$.
   * We do *not* claim that either example satisfies the complete set of hypotheses of [13] in infinite volume (see Corollary 4.6 and Remark 4.7).

**Prior work.**

* The commuting-projector quantum-double model, its gapped excitations, and the endpoint-localized string ("ribbon") operators are due to Kitaev [31, Sects. 2 and 5]. Theorem 4.1 restates the facts we need in lattice-gauge language with self-contained proofs.
* Immediately after his Theorem 2.4, Chatterjee [7] already discusses lattice gauge theories that are believed to be gapped but not confining (finite gauge groups; adjoint Higgs fields). He also stresses the distinction between decay of correlations under particular boundary conditions and decay under arbitrary boundary conditions.
* The GKS inequalities, Dobrushin's uniqueness theory and reflection positivity used in Theorem 4.3 are classical [10, 14, 23, 24, 26, 30, 36, 37].
* Forsström, Lenells and Viklund [17] treat the $\mathbb Z_n$ lattice Higgs model on $\mathbb Z^4$ in the fixed-length limit. They determine the leading-order behaviour of Wilson-loop expectations when $\beta$ and $\kappa$ are both large compared with the loop length. Theorem 4.3(1) is much weaker and of a different kind: an elementary, non-asymptotic lower bound $\langle W_C\rangle\ge(\tanh\kappa)^{|C|}$ for $\mathbb Z_2$, valid for all loops, all $\beta\ge0$ and all $\kappa>0$, with no asymptotic formula. It is just enough to exclude an area law.

### 1.4 Bearing on the Yang–Mills existence and mass gap problem

The Jaffe–Witten problem [29] asks for a construction of quantum Yang–Mills theory on $\mathbb R^4$ satisfying Wightman- or OS-type axioms, and for a proof of a positive mass gap. Confinement is not part of the required statement. This paper makes **no progress on the construction or on the gap**. Its bearing is limited to one point. The particular argument of [13] does not show that a gap would imply confinement. Confinement in the sense of Definition 4.2 is a statement about the charged-sector spectral bottom $\lambda_0(R)$, which the vacuum-sector gap does not control (Proposition 4.5). Section 6 says more.

### 1.5 Conventions

A *$K\times K$ operator matrix* $C=(C_{ij})$ is an array of bounded operators on a Hilbert space $\mathcal H$. For $\Psi,\Phi\in\mathcal H$ and an operator $X$, $(\Psi,C_1XC_2\Phi)$ denotes the $K\times K$ complex matrix with entries $\sum_j(\Psi,(C_1)_{ij}X(C_2)_{jk}\Phi)$. This is the meaning of [13, (75)]. We write $\langle C\rangle:=((\Omega,C_{ij}\Omega))_{ij}$. Matrix norms are Hilbert–Schmidt norms $\|\cdot\|_{HS}$. Bare equation numbers such as (79) or (94) refer to [13].

---

## 2. Audit of Section 4 of [13]

### 2.1 Theorem 4.3 is false as stated

The statement reads [13, p. 19]:

> *Theorem 4.3. Let us consider the quantum Yang-Mills theory introduced in Subsection 3.1. The only operators that can have non-vanishing expectation values are those which are invariant under local gauge transformation. More exactly, let $O=O(\mathbf A)$ be an operator on $L^2(\mathcal S'_\perp(\mathbf R^3,\mathbf C^{K\times3}),d\nu^g)$ and $f$ a gauge transform. Then, the operator $O$ and its gauge transform $O^f=O^f(\mathbf A):=O(\mathbf A^f)$ are unitary equivalent, because $O^f=UOU^{-1}$ (59), where $U\Psi(\mathbf A):=\Psi(\mathbf A^f)$ is a unitary operator induced by the gauge transform $f$. Moreover, if for all gauge transforms $f$*
> $$\langle O^f\rangle=\langle O\rangle,\qquad(60)$$
> *then it must be that*
> $$\langle O^f\rangle=\langle O\rangle=0.\qquad(61)$$

The proof ends with
$$\langle O^f\rangle=(O^f\Omega_0,\Omega_0)^g=(O\Omega_0,\Omega_0)^g=\langle O\rangle,\qquad(63)$$
"which can hold true only if $\langle O^f\rangle=\langle O\rangle=0$."

**Proposition 2.1 [T].** Assume, as (63) does, that the vacuum is normalized and gauge invariant ($U\Omega_0=\Omega_0$). Then the hypothesis (60) holds for *every* bounded operator $O$. Consequently, (61) would give $\langle O\rangle=0$ for every $O$. This is false: $O=1$ satisfies (60), and $\langle1\rangle=1$. Theorem 4.3 is therefore false as stated.

*Proof.* By (59) and $U\Omega_0=\Omega_0$, $\langle O^f\rangle=(UOU^{-1}\Omega_0,\Omega_0)=(O\Omega_0,\Omega_0)=\langle O\rangle$ for every $O$. $\square$

The identity is gauge invariant, so it does not contradict the informal first sentence of the theorem. That sentence is a form of Elitzur's theorem, and on the lattice it is true for local gauge transformations [11, 8]. The formal statement does not express it. Its hypothesis (60) is automatic, and the inference "which can hold true only if … $=0$" in (63) is a non sequitur: the equality of two numbers does not force them to vanish. [13] cites [34] for the rationale. The genuine mechanism [11, 8, 21] requires *averaging* over a compact group of *local* transformations under which the observable transforms by a nontrivial irreducible representation. Proposition 2.3 states it. Restricting (60) to non-invariant $O$ would not help either: Example 2.4 gives a non-invariant $C$ with $\langle C\rangle\ne0$. [checks 04–06]

### 2.2 Which gauge transformations act, and what averaging gives

[13, Thm 3.2] uses gauge transformations $f$ "preserving the Coulomb gauge" and the induced map $U\Psi(A)=\Psi(A^f)$ on $L^2(\mathcal S'_\perp,d\nu^g)$, with $A^f=\phi A\phi^{-1}-d\phi\,\phi^{-1}$. For $U$ to be defined on the whole space, $A^f$ must be transverse for every transverse $A$.

**Lemma 2.2 [T].** Let $G$ be a compact Lie group with semisimple Lie algebra $\mathfrak g$, and let $\phi:\mathbb R^3\to G$ be $C^2$. If $\partial_j(\phi A_j\phi^{-1}-\partial_j\phi\,\phi^{-1})=0$ for every smooth, compactly supported, divergence-free $A$, then $\phi$ is constant.

*Proof.* Taking $A=0$ gives $\partial_j(\partial_j\phi\,\phi^{-1})=0$. Subtracting, $\partial_j(\phi A_j\phi^{-1})=0$, that is, $\phi(\partial_jA_j)\phi^{-1}+[X_j,\phi A_j\phi^{-1}]=0$ with $X_j:=\partial_j\phi\,\phi^{-1}$. Since $\partial_jA_j=0$, $\sum_j[X_j(x),\phi(x)A_j(x)\phi(x)^{-1}]=0$. Fields $A=\operatorname{curl}B$ with $B$ compactly supported can take arbitrary values $(A_1(x),A_2(x),A_3(x))\in\mathfrak g^3$ at a given point. Choosing $A_k(x)=0$ for $k\ne j$ gives $[X_j(x),Y]=0$ for all $Y\in\mathfrak g$. So $X_j(x)$ lies in the center of $\mathfrak g$, which is $\{0\}$. $\square$

Gribov copies are field dependent and do not act as a group on $L^2(\mathcal S'_\perp)$. Under the constant transformations $A\mapsto\phi A\phi^{-1}$, the open line $C_1$ of (69) transforms by conjugation, $C_1\mapsto\rho(\phi)C_1\rho(\phi)^{-1}$. [check 09]

**Proposition 2.3 (Elitzur averaging) [T].** Let $\mathcal G$ be a compact group, $f\mapsto U_f$ a strongly continuous unitary representation on $\mathcal H$ with $U_f\Omega=\Omega$, and $C$ a $K\times K$ operator matrix.
(i) $\langle C\rangle=\langle\Pi C\rangle$, where $\Pi C:=\int_{\mathcal G}U_fCU_f^{-1}\,df$ (Haar measure, entrywise).
(ii) (*local case*) If $U_f^{-1}CU_f=\rho(f)C$ for an irreducible unitary representation $\rho\ne1$ of $\mathcal G$, then $\langle C\rangle=0$.
(iii) (*global case*) If $U_f^{-1}CU_f=\rho(f)C\rho(f)^{-1}$ with $\rho$ irreducible, then $\langle C\rangle=c\,1_K$ for some $c\in\mathbb C$, and in general $c\ne0$.

*Proof.* (i) $\langle U_fCU_f^{-1}\rangle=\langle C\rangle$; integrate. (ii) $\langle C\rangle=\rho(f)\langle C\rangle$ for all $f$, and $\int\rho=0$ by Schur orthogonality. (iii) $\langle C\rangle$ commutes with $\rho(\mathcal G)$, so Schur's lemma applies. Example 2.4 shows $c\ne0$ is possible. $\square$

**Example 2.4 [T, NUM].** Let $X$ be an $\mathfrak{su}(2)\cong\mathbb R^3$-valued centered Gaussian vector with covariance $s^2I_3$. Its law is adjoint invariant. (A mollified open line at $g=0$ is of this form for each fixed mollifier.) Let $C=\exp(\tfrac i2X\cdot\sigma)$. Then $\mathbb E\,C=(1-s^2/4)e^{-s^2/8}\,1_2$, which is nonzero for $s<2$. So global gauge invariance does not give $\langle C_1\rangle=0$ in (80). [checks 07–08]

*Remark.* As the mollifier is removed, the variance of the smeared line diverges for the 4D Gaussian field, and $\langle C_1\rangle\to0$. This is a self-energy effect, not an Elitzur effect, and it also makes $C_1$ ill defined as an operator in the limit. [13] does not address the renormalization this would require. Proposition 2.6 shows that the argument fails even if $\langle C_1\rangle=0$ is granted.

### 2.3 The commutation claim (79)

In (79), [13] asserts $[e^{iHt}C_1e^{-iHt},\tilde C_2]=0$ with $\tilde C_2=e^{-TH}C_2$, "because by (40) $H^g$ and $C_2$ commute", and it uses $C_1C_2=1$ across $e^{-(T+it)H}$.

**Proposition 2.5 [T].** Suppose $C_1,C_2$ are operator matrices of mutually commuting multiplication operators with $C_1C_2=1_K$ (as in Lemma 4.6), and that every entry of $C_2$ commutes with $e^{-TH}$ for all $T\ge0$. Then every entry of $C_1$ commutes with $e^{-TH}$, and
$$\operatorname{tr}(\Omega,C_1e^{-TH}C_2\Omega)=\operatorname{tr}(\Omega,C_1C_2\Omega)=K\quad\text{for all }R,T .$$
So the premise of (79), inserted into Lemma 4.7, gives $\langle W[\gamma_{R,T}]\rangle=K$, with no decay. This contradicts (96).

*Proof.* In the unitary case $(C_1)_{ij}=(C_2)_{ji}^*$; take adjoints of $[(C_2)_{ji},e^{-TH}]=0$. If $\det C_2=1$, Cramer's rule writes the entries of $C_1$ as polynomials in those of $C_2$. Then $(\Omega,C_1e^{-TH}C_2\Omega)=(\Omega,C_1C_2e^{-TH}\Omega)=1_K$. $\square$

The premise is false in any interacting gauge theory. The kinetic term $-\frac12\int(\delta/\delta A)^2$ of $H^g$ in (40) does not commute with a non-constant multiplication operator $C_2(A)$. In Theorem 4.1, $C_2$ creates two charges and does not commute with $H$. [checks 10–11]

*Remark (Fredenhagen's theorem).* Theorem 4.4 [19] concerns *real-time* locality, $[e^{iHt}C_1e^{-iHt},C_2]=0$ for $|t|<\tau$, and yields decay in spacelike separation. The quantity in Lemma 4.7 involves *Euclidean* time, and its decay follows from the spectral theorem alone (Theorem 3.1). The operator $\tilde C_2=e^{-TH}C_2$ is not a local observable, and (79) is not the hypothesis of [19]. The bound (81) is recovered by Theorem 3.1 anyway, so the failure of (79) shows internal inconsistency rather than changing (81).

### 2.4 The $R$–$T$ bookkeeping in (92)–(97)

From (92), $|(\Omega,C_1e^{-TH}C_2\Omega)|\le e^{-\eta T}e^{4cR^2}$. [13] then picks $\beta>0$ and notes that (93), $-\eta T+4cR^2<-\beta TR$, holds when $0<R<R_+(T)$, with $R_+(T)$ as in (94). It concludes (95)–(97), $\limsup_T T^{-1}\log|\langle W\rangle|\le-\beta R$, with $\beta\in\,]0,\infty[$ arbitrary.

**Proposition 2.6 [T].** Let $c,\eta,\beta>0$.
(i) $R_+(T)=\dfrac{-\beta T+\sqrt{\beta^2T^2+16c\eta T}}{8c}=\dfrac{2\eta}{\beta+\sqrt{\beta^2+16c\eta/T}}$, and (93) holds if and only if $0<R<R_+(T)$.
(ii) $T\mapsto R_+(T)$ is strictly increasing, with $\lim_{T\to\infty}R_+(T)=\eta/\beta$.
(iii) For fixed $R$, (93) holds for all large $T$ if $\beta R<\eta$, and for no $T>0$ if $\beta R\ge\eta$.
(iv) Consequently, for fixed $R$, (92)–(97) yield $\limsup_TT^{-1}\log|\langle W\rangle|\le-\beta R$ only for $\beta<\eta/R$. Optimizing over $\beta$ gives $-\eta$, the same bound that (92) gives directly. The argument proves at most $V(R)\equiv\eta$, not $V(R)\to\infty$.

*Proof.* (i) $R_+$ is the positive root of $4cR^2+\beta TR-\eta T$; rationalize. (ii) is read off from the second form, and (iii)–(iv) follow. $\square$ [checks 12–15, 17]

### 2.5 Further remarks

**Remark 2.7.** These points do not affect the conclusions above.
(a) *Non-abelianity.* No step of [13, Sect. 4] uses that $G$ is non-abelian.
(b) *Inequality (86).* The claim $\|\varphi\|_{H^{-1}(\mathbb R^4)}\le\|\varphi\|_{L^1(\mathbb R^4)}$ is false in four dimensions. For $L^1$-normalized Gaussian bumps of width $\varepsilon$, $\|\varphi_\varepsilon\|^2_{H^{-1}}\sim c\,\varepsilon^{-2}$ [check 16]. For unitary-valued $C_2$, however, $\sum_{ij}\|(C_2)_{ij}\Omega\|^2=K$, so no $R$-dependent prefactor is needed (Corollary 3.2(ii)).
(c) *Typographical points.* (94) has $16C\eta_g$ for $16c\eta_g$. The factor $3K$ in (96) is unexplained; $|\operatorname{tr}M|\le\sqrt K\|M\|_{HS}$ suffices.
(d) *Gauge conditions.* Lemma 4.6 imposes $A_0=0$ and the Coulomb condition simultaneously. For interacting non-abelian fields these cannot in general both hold.
(e) *Unitarity of $U$.* In (62), unitarity is justified by a unit Jacobian of the affine map $A\mapsto\phi A\phi^{-1}-d\phi\,\phi^{-1}$. In infinite dimensions a translation preserves a Gaussian-type measure, even quasi-invariantly, only under Cameron–Martin-type conditions. By Lemma 2.2 only constant $\phi$ are relevant, and for these the map is linear.

### 2.6 What the argument of [13] establishes

**Corollary 2.8 [T].** Assume Conjectures 3.1–3.2 of [13] and the representation of Lemma 4.7 with unitary-valued $C_1=C_2^{-1}$. Let $\eta$ be the spectral gap of $H^g$ on a Hilbert space *containing the vectors* $(C_2)_{ij}\Omega_0$. If $\langle C_1\rangle=0$ or $\langle C_2\rangle=0$, then $|\langle W[\gamma_{R,T}]\rangle|\le K^{3/2}e^{-\eta T}$, that is, $V(R)\ge\eta$ for every $R$. Without that assumption, $|\langle W\rangle-\operatorname{tr}(\langle C_1\rangle\langle C_2\rangle)|\le K^{3/2}e^{-\eta T}$.

This follows from Theorem 3.1. The vanishing assumption is not established in [13] (Sections 2.1–2.2). Even granted, the conclusion is a uniform lower bound on the cost of a static pair, not confinement. Note also that the gap required here is the gap on the space containing the charged vectors. Conjecture 3.2 of [13] concerns the gap of $H^g$ on its Hilbert space, and Section 4.2 shows that these two can be very different.

---

## 3. What a spectral gap gives for Wilson loops

**Setting (S).** Let $\mathcal H$ be a Hilbert space, $H\ge0$ self-adjoint, and $\Omega$ a unit vector with $H\Omega=0$. Assume $\operatorname{spec}(H|_{\Omega^\perp})\subset[\eta,\infty)$ for some $\eta>0$. Let $C_1,C_2$ be $K\times K$ operator matrices on $\mathcal H$, and put
$$M(T):=(\Omega,C_1e^{-TH}C_2\Omega),\qquad N_1^2:=\sum_{ij}\|(C_1)_{ij}^*\Omega\|^2,\qquad N_2^2:=\sum_{ij}\|(C_2)_{ij}\Omega\|^2 .$$
The gap $\eta$ here is the gap on the whole of $\mathcal H$, which contains the vectors $(C_2)_{ij}\Omega$ (Section 1.2).

**Theorem 3.1 [T].** In setting (S), for all $T\ge0$,
$$\big\|M(T)-\langle C_1\rangle\langle C_2\rangle\big\|_{HS}\le e^{-\eta T}N_1N_2 .$$

*Proof.* With $P$ the projection onto $\mathbb C\Omega$, $e^{-TH}=P+e^{-TH}(1-P)$ and $\|e^{-TH}(1-P)\|\le e^{-\eta T}$. So $M(T)_{ik}-(\langle C_1\rangle\langle C_2\rangle)_{ik}=\sum_j((C_1)_{ij}^*\Omega,e^{-TH}(1-P)(C_2)_{jk}\Omega)$. Apply Cauchy–Schwarz in $j$ and sum the squares over $i,k$. $\square$

**Corollary 3.2 [T].** In setting (S):
(i) If $\langle C_1\rangle\langle C_2\rangle=0$, then $|\operatorname{tr}M(T)|\le\sqrt K\,N_1N_2\,e^{-\eta T}$, so $\limsup_TT^{-1}\log|\operatorname{tr}M(T)|\le-\eta$.
(ii) If the entries of $C_1,C_2$ are multiplication operators with $C_i(A)$ unitary for every $A$, then $N_1^2=N_2^2=K$, and the bound in (i) is $K^{3/2}e^{-\eta T}$, independent of $R$.
(iii) If $\operatorname{tr}(\langle C_1\rangle\langle C_2\rangle)\ne0$, then $\operatorname{tr}M(T)\to\operatorname{tr}(\langle C_1\rangle\langle C_2\rangle)$, and the best possible $V(R)$ is $0$.

*Proof.* (i) $|\operatorname{tr}X|\le\sqrt K\|X\|_{HS}$. (ii) $\sum_{ij}\|C_{ij}\Omega\|^2=(\Omega,\operatorname{tr}(C^*C)\Omega)=K$. (iii) is immediate. $\square$ [checks 18–19]

**Proposition 3.3 (exact rate) [T].** In setting (S), suppose $(C_1)_{ij}=(C_2)_{ji}^*$ for all $i,j$ (as for unitary-valued $C_1=C_2^{-1}$, the situation of (69)). Let $\mu:=\sum_{ij}\mu_{(C_2)_{ij}\Omega}$, the sum of the spectral measures of $H$ in the vectors $(C_2)_{ij}\Omega$. Assume $\mu\ne0$, i.e. $C_2\Omega\ne0$. This is automatic for unitary-valued $C_2$, since $\mu([0,\infty))=N_2^2=K$. Let $\lambda_0:=\inf\operatorname{supp}\mu$. Then $\operatorname{tr}M(T)=\int e^{-T\lambda}\,d\mu(\lambda)>0$ and
$$\lim_{T\to\infty}\frac1T\log\operatorname{tr}M(T)=-\lambda_0 .$$
Hence the best possible $V(R)$ in Definition 4.2 equals $\lambda_0=\lambda_0(R)$, and the theory is confining in that sense if and only if $\lambda_0(R)\to\infty$. The gap gives $\lambda_0(R)\in\{0\}\cup[\eta,\infty)$, and $\lambda_0(R)\ge\eta$ when $\langle C_2\rangle=0$, but nothing more.

*Proof.* $\operatorname{tr}M(T)=\sum_{ij}((C_2)_{ji}\Omega,e^{-TH}(C_2)_{ji}\Omega)=\int e^{-T\lambda}d\mu$. The upper bound $\mu([0,\infty))e^{-\lambda_0T}$ is clear. For every $\delta>0$, $\mu([\lambda_0,\lambda_0+\delta])>0$, so $\operatorname{tr}M(T)\ge\mu([\lambda_0,\lambda_0+\delta])e^{-(\lambda_0+\delta)T}$. $\square$ [checks 20–22]

*Interpretation.* In a temporal-gauge transfer-matrix formalism, $(C_2)_{ij}\Omega$ is a state with a static charge–anticharge pair at distance $R$, and $\lambda_0(R)$ is the classical static potential [39, 32]. These vectors are not gauge invariant. They lie outside the vacuum sector, and the gap that bounds $\lambda_0(R)$ from below is the gap on the larger space containing them. A large vacuum-sector gap is compatible with a tiny $\lambda_0(R)$. Checks 21–22 show this in a two-block toy model, and Proposition 4.5 proves it for a genuine lattice gauge theory.

---

## 4. Two delimiting examples

### 4.1 Finite-volume sharpness: the quantum-double model on a disc

Let $X$ be a finite two-dimensional cell complex homeomorphic to a closed disc (for example an $m\times n$ patch of the square lattice), with vertices $V$ ($|V|\ge2$), oriented edges $E$ ($e$ from $s(e)$ to $t(e)$) and faces $F$. Let $G$ be a finite group and $\rho$ a nontrivial irreducible unitary representation of dimension $K$. Set $\mathcal H_X=\ell^2(G^E)$. The gauge group $\mathcal G=G^V$ acts by $(k\cdot g)_e=k_{s(e)}g_ek_{t(e)}^{-1}$, and unitarily by $(U_k\psi)(g)=\psi(k^{-1}\cdot g)$. Define
$$A_v:=\frac1{|G|}\sum_{h\in G}U_{h\text{ at }v},\qquad (B_f\psi)(g):=\mathbf 1[\operatorname{hol}_f(g)=1]\,\psi(g),\qquad H_X:=a\sum_{v}(1-A_v)+b\sum_f(1-B_f),$$
with $a,b>0$, where $\operatorname{hol}_f$ is the ordered product of $g_e^{\pm1}$ around $\partial f$. This is Kitaev's quantum-double model [31]; for $G=\mathbb Z_2$ it is the toric code. In the language of Hamiltonian lattice gauge theory [32], it is a gauge theory with finite group $G$ at an exactly solvable point. For a path $\gamma=(e_1^{\epsilon_1},\dots,e_n^{\epsilon_n})$ from $x$ to $y$, the *Wilson line* $L_\gamma$ is the operator matrix of multiplication by $\rho(g_{e_1}^{\epsilon_1}\cdots g_{e_n}^{\epsilon_n})$. It is the lattice-gauge form of Kitaev's electric string operators [31, Sect. 5].

**Lemma 4.2 [T].** $\mathcal F:=\{g:\operatorname{hol}_f(g)=1\ \forall f\}$ is a single gauge orbit, $\mathcal F=\mathcal G\cdot\mathbf 1$, and $|\mathcal F|=|G|^{|V|-1}$.

*Proof.* Fix a root $r$. Holonomy along closed edge paths at $r$ is a homomorphism from $\pi_1(X^{(1)},r)$ to $G$. Since $X$ is simply connected, $\pi_1(X^{(1)},r)$ is normally generated by lassos around faces (van Kampen), whose holonomies are conjugates of $\operatorname{hol}_f(g)=1$. So the holonomy $p_v$ from $r$ to $v$ is path independent, and $g_e=p_{s(e)}^{-1}p_{t(e)}$, i.e. $g=k\cdot\mathbf 1$ with $k_v=p_v^{-1}$. The stabilizer of $\mathbf 1$ consists of the constant $k$. $\square$

**Theorem 4.1 (finite-volume sharpness) [T].** Let $X$ be any finite disc as above, and assume $b\ge2a$. The following hold for every such $X$, with constants that do not depend on $X$.
1. *(unique ground state)* $H_X\ge0$ and $\ker H_X=\mathbb C\Omega_X$, with $\Omega_X=|G|^{-(|V|-1)/2}\mathbf 1_{\mathcal F}$.
2. *(gap)* $\operatorname{spec}(H_X)\subset\{0\}\cup[2a,\infty)$ and $2a\in\operatorname{spec}(H_X)$: the gap is exactly $\eta=2a$.
3. *(Elitzur, local form)* For every simple path $\gamma$ with distinct endpoints, $\langle(L_\gamma)_{ij}\rangle=0$.
4. *(exact two-charge eigenstates)* $H_X(L_\gamma)_{ij}\Omega_X=2a\,(L_\gamma)_{ij}\Omega_X$, and $\sum_{ij}\|(L_\gamma)_{ij}\Omega_X\|^2=K$.
5. *(Wilson-loop correlation)* With $C_2=L_\gamma$ and $C_1=L_\gamma^{-1}$ (so $(C_1)_{ij}=\overline{(L_\gamma)_{ji}}$),
$$W_\gamma(T):=\operatorname{tr}(\Omega_X,C_1e^{-TH_X}C_2\Omega_X)=K\,e^{-2aT}\qquad(T\ge0)$$
for every simple path $\gamma$ in $X$, whatever its length $R$.

So on each disc, $(\mathcal H_X,H_X,\Omega_X,C_1,C_2)$ is an instance of setting (S) with unitary-valued lines and $\langle C_i\rangle=0$, and the Euclidean decay rate of $W_\gamma$ equals the gap, $-\lim_TT^{-1}\log W_\gamma(T)=\eta$, for every path. The lower bound of Corollary 3.2 is attained, and in the notation of Proposition 3.3, $\lambda_0=\eta$.

*Proof.* The $A_v$ are projections, being averages of a unitary group representation, and the $B_f$ are diagonal projections. The $A_v$ commute with each other, because $\mathcal G$ is a direct product. Each $A_v$ commutes with each $B_f$, because $\operatorname{hol}_f$ changes only by conjugation under gauge transformations. So $H_X=a\,n_V+b\,n_F$ on joint eigenspaces, where $n_V$ ($n_F$) counts the $v$ with $A_v=0$ (the $f$ with $B_f=0$).
(1) $\ker H_X$ consists of the gauge-invariant functions supported on $\mathcal F$, which are the constants on $\mathcal F$ by Lemma 4.2.
(2) Let $\psi\ne0$ be a joint eigenvector orthogonal to $\Omega_X$. If $n_F\ge1$, then $H_X\psi\ge b\psi\ge2a\psi$. If $n_F=0$, then $\psi$ is supported on $\mathcal F$ and $n_V\ge1$. Suppose $n_V=1$, with $A_v\psi=0$ and $A_w\psi=\psi$ for $w\ne v$. Write $\psi(k\cdot\mathbf 1)=\Phi(k)$, so that $\Phi(kc)=\Phi(k)$ for constant $c$. Invariance at each $w\ne v$ makes $\Phi$ independent of $k_w$. So $\Phi(k)=\varphi(k_v)$ with $\varphi(k_vc)=\varphi(k_v)$ for all $c$, hence $\varphi$ is constant and $\psi\propto\Omega_X$, a contradiction. Therefore $n_V\ge2$. That $2a\in\operatorname{spec}$ follows from (4).
(3) A gauge transformation $h$ at $x$ gives $\operatorname{hol}_\gamma(h\cdot g)=h\operatorname{hol}_\gamma(g)$, so $U_h^{-1}L_\gamma U_h=\rho(h)L_\gamma$; apply Proposition 2.3(ii).
(4) $L_\gamma$ is diagonal, so it commutes with each $B_f$. For $w\notin\{x,y\}$, $\operatorname{hol}_\gamma$ is invariant under gauge transformations at $w$, so $A_wL_\gamma\Omega_X=L_\gamma\Omega_X$. At $x$, $A_x(L_\gamma)_{ij}\Omega_X=\frac1{|G|}\sum_h\sum_l\rho(h^{-1})_{il}(L_\gamma)_{lj}\Omega_X=0$, and similarly at $y$. The norm identity is Corollary 3.2(ii).
(5) $W_\gamma(T)=\sum_{ij}((L_\gamma)_{ji}\Omega_X,e^{-TH_X}(L_\gamma)_{ji}\Omega_X)=Ke^{-2aT}$ by (4). $\square$

*Remarks.*

(i) **Scope.** Theorem 4.1 is a statement on each finite disc. On a fixed disc the endpoint separation $R$ is bounded by the diameter, so the theorem says nothing about $V(R)$ as $R\to\infty$, and we attribute to it **no infinite-volume confinement or non-confinement conclusion**. Such a conclusion would require constructing the infinite-volume ground state, its GNS representation and Hamiltonian, and proving uniqueness and a gap there; we do not do this. What the theorem does show is the following. The properties that the proof of [13, Thm 4.5] actually uses, at a fixed $R$ as $T\to\infty$, are: setting (S), a Lemma-4.7-type representation, unitary-valued $C_1=C_2^{-1}$, and $\langle C_i\rangle=0$. These cannot give a decay rate larger than the gap. For every $R$ there are instances (any disc containing a simple path of length $R$) in which they all hold and the rate is exactly $\eta$. In these instances (92) holds with $c=0$, and (93) reduces to $\beta R<\eta$, as in Proposition 2.6. The formulas are uniform in the disc and in the path.

(ii) For $b<2a$ the gap is $b$, the energy of a single flux at a boundary face [checks 25–27]. Item (5) is unchanged, and the rate $2a$ then exceeds the gap.

(iii) In the transfer-matrix formalism of Euclidean lattice gauge theory in temporal gauge, rectangular Wilson loops have the form $\operatorname{tr}(\Omega,L_\gamma^{-1}\mathsf T^TL_\gamma\Omega)$ [32]. $W_\gamma(T)$ is its Hamiltonian analogue, not the expectation of a Euclidean Wilson loop.

(iv) For $G=S_3$ the model is non-abelian.

[checks 23–43: exact diagonalization for $G=S_3$ on one plaquette; orbit counting and exact eigenvectors on a $2\times1$ disc ($\dim\mathcal H_X=6^7$); a $\mathbb Z_2$ control; the same formulas on a $3\times2$ disc for paths of length 1–5. These are floating-point checks of the proved statements.]

### 4.2 A four-dimensional example at weak gauge coupling: vacuum-sector gap with a perimeter law

Let $d\ge2$ (the case of interest is $d=4$). On a box $\Lambda\subset\mathbb Z^d$ with free boundary conditions, take link variables $\sigma_b\in\{\pm1\}$ and site variables $\phi_x\in\{\pm1\}$, with Gibbs weight
$$\mu_\Lambda(\sigma,\phi)\propto\exp\Big(\beta\sum_p\sigma_p+\kappa\sum_{b=\langle xy\rangle}\phi_x\sigma_b\phi_y\Big),\qquad\sigma_p=\prod_{b\in\partial p}\sigma_b,\quad\beta,\kappa\ge0 .$$
This is the $\mathbb Z_2$ lattice gauge–Higgs model [38, 36, 18]. It is invariant under $\sigma_b\mapsto\epsilon_x\sigma_b\epsilon_y$, $\phi_x\mapsto\epsilon_x\phi_x$. Large $\beta$ is weak gauge coupling. For a closed loop $C$ with $|C|$ distinct links, $W_C=\prod_{b\in C}\sigma_b$.

*Unitary gauge.* Put $\tau_b:=\phi_x\sigma_b\phi_y$. The map $(\sigma,\phi)\mapsto(\tau,\phi)$ is a bijection, gauge-invariant observables are functions of $\tau$, $\sigma_p=\tau_p$, and $W_C=\prod_{b\in C}\tau_b$. Under $\mu_\Lambda$, $\phi$ is uniform and independent of $\tau$, and $\tau$ has law
$$\nu_\Lambda(\tau)\propto\exp\Big(\beta\sum_p\tau_p+\kappa\sum_b\tau_b\Big).$$
[check 47]

**Lemma 4.4 (gap from decay) [T].** Let $\mathsf T$ be a self-adjoint contraction on $\mathcal H$ with $\mathsf T\Omega=\Omega$, and $\mathcal D\subset\Omega^\perp$ dense. Suppose that for every $\psi\in\mathcal D$ there is $K_\psi$ with $|(\psi,\mathsf T^{2s}\psi)|\le K_\psi e^{-2ms}$ for all $s\in\mathbb N$. Then $\|\mathsf T|_{\Omega^\perp}\|\le e^{-m}$.

*Proof.* Let $\mu_\psi$ be the spectral measure of $\mathsf T|_{\Omega^\perp}$ in $\psi$ and $\delta>0$. Then $K_\psi e^{-2ms}\ge\mu_\psi(\{|\lambda|\ge e^{-m}+\delta\})(e^{-m}+\delta)^{2s}$ for all $s$, so $\mu_\psi(\{|\lambda|>e^{-m}\})=0$. The spectral projection $E(\{|\lambda|>e^{-m}\})$ therefore vanishes on $\mathcal D$, hence everywhere. $\square$ [checks 62–63]

**Theorem 4.3 [T, using K].** Let $d\ge2$, $\beta\ge0$, $\kappa>0$, and
$$\alpha:=6(d-1)\,\beta\,\operatorname{sech}^2\!\big(\max\{0,\kappa-2(d-1)\beta\}\big).$$
1. *(perimeter law, all $\beta$)* For every simple loop $C$ and box $\Lambda\supset C$, $1\ge\langle W_C\rangle_\Lambda\ge(\tanh\kappa)^{|C|}$. The free-boundary limit $\langle W_C\rangle=\lim_{\Lambda\uparrow\mathbb Z^d}\langle W_C\rangle_\Lambda$ exists and obeys the same bounds. For the $R\times T$ rectangle, $|C|=2(R+T)$, so any admissible $V$ in Definition 4.2 satisfies $V(R)\le2\log\coth\kappa$.
2. *(uniqueness and clustering)* If $\alpha<1$, there is a unique infinite-volume Gibbs measure $\nu$ for $\tau$. For local $f,g$ with $\|f\|_\infty,\|g\|_\infty\le1$ depending on link sets $S_f,S_g$ at graph distance $D$ (two links being adjacent when they share a plaquette),
$$|\nu(fg)-\nu(f)\nu(g)|\le K_0\,|S_f|\,|S_g|\,\frac{\alpha^D}{1-\alpha},$$
with a universal constant $K_0$. The same bound holds for all finite-volume Gibbs measures, uniformly in the boundary condition.
3. *(vacuum-sector transfer-matrix gap)* If $\alpha<1$, then $\nu$ is translation invariant and reflection positive for reflections in hyperplanes $\{x_0=\text{const}\}$. On the OS Hilbert space $\mathcal H_{\rm phys}$ built from gauge-invariant observables (functions of $\tau$) in $\{x_0\ge0\}$, the unit-time transfer matrix $\mathsf T$ is a self-adjoint contraction with $\mathsf T\Omega=\Omega$ and $\|\mathsf T|_{\Omega^\perp}\|\le\alpha$. So the vacuum is unique in $\mathcal H_{\rm phys}$, and $H_{\rm phys}=-\log|\mathsf T|$ has vacuum-sector gap $\eta_{\rm vac}\ge-\log\alpha>0$.
4. *(Elitzur)* $\langle\phi_x\rangle=\langle\sigma_b\rangle=0$. More generally, every local observable whose gauge average vanishes has zero expectation.
5. *(weak coupling)* For every $\beta\ge0$, $\alpha<1$ as soon as $\kappa>\kappa_0(\beta):=2(d-1)\beta+\operatorname{arccosh}\sqrt{\max\{1,6(d-1)\beta\}}$. In $d=4$ with $\beta=1$, $\kappa=9$: $\alpha\le0.178$ and $\eta_{\rm vac}\ge1.728$.

*Proof.* (1) For $\pm1$ spins with weight $\exp(\sum_AJ_A\tau^A)$ and all $J_A\ge0$, the GKS inequalities [26, 30, 24] give $\langle\tau^B\rangle\ge0$ and $\partial_{J_A}\langle\tau^B\rangle\ge0$. Lowering $\beta$ to $0$ lowers $\langle W_C\rangle$. At $\beta=0$ the links are independent with mean $\tanh\kappa$. Enlarging $\Lambda$ raises couplings from $0$, so $\langle W_C\rangle_\Lambda$ is monotone and converges.
(2) Given all other links, $P(\tau_b=s)=e^{sh_b}/2\cosh h_b$ with $h_b=\kappa+\beta\sum_{p\ni b}\tau_{p\setminus b}\in[\kappa-2(d-1)\beta,\kappa+2(d-1)\beta]$. Changing one other link changes $h_b$ by at most $2\beta$, and only $6(d-1)$ links share a plaquette with $b$. So Dobrushin's interdependence matrix satisfies $C_{bb'}\le\beta\operatorname{sech}^2(\max\{0,\kappa-2(d-1)\beta\})$ and $\sum_{b'}C_{bb'}\le\alpha$. Dobrushin's theorem [10; 23, Ch. 8] gives uniqueness. Föllmer's covariance estimate [14] gives $|\nu(fg)-\nu(f)\nu(g)|\le K_0\sum_{b\in S_f,b'\in S_g}\delta_b(f)\mathcal D_{bb'}\delta_{b'}(g)$ with $\mathcal D=\sum_nC^n$, and $\mathcal D_{bb'}\le\alpha^{\operatorname{dist}(b,b')}/(1-\alpha)$ because $C$ is supported on adjacent pairs. The single-site conditional laws do not depend on the boundary condition, which gives uniformity.
(3) Reflect through a hyperplane $x_0=0$ containing sites, in a reflection-symmetric box, and give terms in the plane weight $\frac12$ on each side. The weight factorizes as $e^{\mathcal A_+(\tau_+,\tau_0)}e^{(\theta\mathcal A_+)(\tau_-,\tau_0)}$, and $Z\nu_\Lambda(\overline{\theta F}F)=\sum_{\tau_0}|\sum_{\tau_+}Fe^{\mathcal A_+}|^2\ge0$. Positivity passes to the unique (hence translation-invariant) limit. The OS construction [36, 37] (cf. [33]) yields $\mathcal H_{\rm phys}$, $\Omega=[1]$ and a self-adjoint contraction $\mathsf T$ with $([F],\mathsf T^t[G])=\nu(\overline{\theta F}\,\tau_tG)$. For $F$ local in $\{0\le x_0\le t_F\}$ and $\psi=[F]-\nu(F)\Omega$, $|(\psi,\mathsf T^t\psi)|\le K_F\alpha^t$ by (2). Such $\psi$ are dense in $\Omega^\perp$, and Lemma 4.4 applies.
(4) Use the finite-volume invariance under $\phi_x\mapsto-\phi_x$, $\sigma_b\mapsto-\sigma_b$ for $b\ni x$, then Proposition 2.3(i), then pass to the limit.
(5) If $\kappa-2(d-1)\beta\ge\operatorname{arccosh}\sqrt{6(d-1)\beta}$, then $\operatorname{sech}^2(\kappa-2(d-1)\beta)\le1/(6(d-1)\beta)$. $\square$
[checks 47–58: unitary gauge, Elitzur, GKS bound and its sharpness, monotonicity, reflection positivity with a negative control, the exact Dobrushin coefficient against the analytic bound.]

**What Theorem 4.3 shows, and what it does not.** It shows that a reflection-positive, gauge-invariant lattice gauge theory in $d=4$, at arbitrarily weak gauge coupling, can have a unique vacuum, a positive *vacuum-sector* gap and Elitzur vanishing while obeying a perimeter law. A gap in the vacuum sector does not imply an area law or $V(R)\to\infty$.

It does **not** show that the model satisfies the hypotheses of Section 3 with that gap. The transfer matrix of part 3 acts on $\mathcal H_{\rm phys}$, which is generated by gauge-invariant observables. The undressed open lines $C_1,C_2$ of a Lemma-4.7-type representation are not operators on $\mathcal H_{\rm phys}$. In a temporal-gauge formalism they act on a larger space of non-gauge-invariant functions, which we do not construct here. The next proposition shows that this distinction is quantitatively unavoidable.

**Proposition 4.5 (the vacuum gap is not the Wilson-loop gap) [T].** Let $d\ge2$, $\beta\ge0$, $\kappa>0$, and fix $R\ge1$. Suppose there are a setting (S) $(\mathcal H',H',\Omega')$ with gap $\eta'>0$ and $K\times K$ operator matrices $C_1,C_2$ on $\mathcal H'$ with $N_1,N_2<\infty$ and $\langle C_1\rangle\langle C_2\rangle=0$, such that $\langle W_{R,T}\rangle=\operatorname{tr}(\Omega',C_1e^{-TH'}C_2\Omega')$ for all integers $T\ge T_0$. Here $\langle W_{R,T}\rangle$ is the infinite-volume expectation of Theorem 4.3(1). Then
$$\eta'\le2\log\coth\kappa .$$
If moreover $(C_1)_{ij}=(C_2)_{ji}^*$, then $\lambda_0(R)\le2\log\coth\kappa$ in Proposition 3.3. In particular, in $d=4$ at $\beta=1,\kappa=9$: $\eta_{\rm vac}\ge1.728$, whereas every such representation has $\eta'\le2\log\coth9\approx6.09\times10^{-8}$.

*Proof.* By Theorem 4.3(1) and Corollary 3.2(i), $(\tanh\kappa)^{2(R+T)}\le\langle W_{R,T}\rangle\le\sqrt K\,N_1N_2\,e^{-\eta'T}$ for $T\ge T_0$. Take logarithms, divide by $T$ and let $T\to\infty$: $-2\log\coth\kappa\le-\eta'$. The second claim follows in the same way from Proposition 3.3. $\square$ [checks 59–61]

*Remark.* Proposition 4.5 explains the numerical tension between $\eta_{\rm vac}\ge1.728$ and $V(R)\le6.1\times10^{-8}$. If the Lemma-4.7 representation with vanishing line expectations held with the vacuum-sector gap, Corollary 3.2 would give $V(R)\ge1.728$, contradicting the perimeter law. So any such representation must live on a space where $H'$ has spectrum far below $\eta_{\rm vac}$, carried by the charged vectors $C_2\Omega'$. Heuristically, these are static charges screened by the Higgs field. This is exactly the message of Proposition 3.3: the relevant quantity is the bottom of the spectral measure of the *charged* vector, not the vacuum-sector gap. Applied to [13], it means that Conjecture 3.2, even if true, would not supply the gap needed in Corollary 2.8 unless the charged vectors lie in the space on which the gap is proved.

*Remarks on the model.* (i) Center symmetry in Chatterjee's sense [7, Def. 2.1] (multiplying all links crossing a hyperplane in the time direction by $-1$) leaves the plaquette term invariant but changes the sign of the Higgs term on those links. The action is therefore not center symmetric. (ii) For $G=SU(2)$ with a fixed-length fundamental Higgs field at $\beta=0$, the unitary-gauge links are i.i.d., and Schur's lemma gives $\mathbb E\,U=c(\kappa)1$ with $c(\kappa)=I_2(2\kappa)/I_1(2\kappa)\in(0,1)$, hence $\langle\frac12\operatorname{tr}W_C\rangle=c(\kappa)^{|C|}$. We do not extend this to $\beta>0$. [check 64, MC illustration]

### 4.3 What the two examples establish

**Corollary 4.6 [T].**
(i) *(finite volume, Hamiltonian)* For every $\eta>0$, every $R\ge1$ and every finite group $G$ with a nontrivial irrep of dimension $K$, there is a finite-dimensional instance of setting (S) with gap $\eta$, local gauge invariance, unitary-valued $C_2$ with $C_1=C_2^{-1}$, $\langle(C_i)_{jk}\rangle=0$, and $C_2$ a Wilson line of length $R$, in which $\operatorname{tr}M(T)=Ke^{-\eta T}$. Hence no argument that uses only these properties at fixed $R$ can produce a decay rate exceeding the gap, let alone one growing with $R$.
(ii) *(infinite volume, Euclidean, $d=4$, arbitrarily weak gauge coupling)* There are reflection-positive gauge-invariant lattice models with a unique Gibbs state, a positive vacuum-sector gap and Elitzur vanishing in which $V(R)\le2\log\coth\kappa$ for all $R$. A vacuum-sector gap does not imply $V(R)\to\infty$.

*Proof.* (i) is Theorem 4.1 with $a=\eta/2$, $b=\eta$ and a disc containing a simple path of length $R$. (ii) is Theorem 4.3. $\square$

**Remark 4.7 (what is not claimed).**
* Neither example is shown to be a single infinite-volume theory satisfying *all* hypotheses of [13] at once. Example (i) is finite volume. In example (ii), no Lemma-4.7 representation with the vacuum gap exists (Proposition 4.5), and we do not construct the charged-sector representation.
* What is supported is the one-way non-implication: in the stated senses, a gap, together with the other structural properties listed, does not imply confinement.
* We make no claim about the converse direction (whether confinement implies a gap).
* Two-dimensional pure gauge theories have an exact area law, but the transfer matrix on the OS space vanishes on $\Omega^\perp$, a degenerate "infinite gap". We do not use them as controls. [checks 44–46 record the area law for context only.]

These are lattice and Hamiltonian models. They bear on the argument of [13], not on continuum four-dimensional Yang–Mills theory.

### 4.4 Known weak-coupling results for finite and abelian-Higgs gauge theories [K]

* **4D $\mathbb Z_2$, weak coupling.** Chatterjee [6, Thm 1.1]: for $\beta\ge\beta_0$ and every generalized loop $\gamma$ with $\ell$ edges, $\ell_0$ of them corner edges, $|\langle W_\gamma\rangle-e^{-2\ell e^{-12\beta}}|\le C_1(e^{-2\beta}+\sqrt{\ell_0/\ell})^{C_2}$.
* **Finite groups.** Cao [4] extends this to finite, possibly non-abelian, groups. Forsström, Lenells and Viklund [16] treat finite abelian groups with improved error terms.
* **Lattice Higgs.** Forsström, Lenells and Viklund [17] obtain the leading-order behaviour of Wilson loops in the 4D $\mathbb Z_n$ lattice Higgs model (fixed length) when $\beta$ and $\kappa$ are large compared with the loop length. This is an asymptotic regime. Our Theorem 4.3(1) is an elementary lower bound for all loops (Section 1.3).
* **Correlation decay.** Adhikari–Cao [1, Thm 1.1]: for finite $G$ in $d=4$ and $\beta\ge(114+4\log|G|)/\Delta_G$, covariances of conjugation-invariant functions of Wilson loops in rectangles at $\ell^\infty$-distance $L$ decay like $e^{-\frac\beta2\Delta_G(L-1)}$, uniformly in the volume. The authors interpret this as a mass gap. Forsström [15] proves related decay for finite abelian groups.
* **Abelian Higgs.** Balaban, Brydges, Imbrie and Jaffe [2] prove a mass gap for the abelian Higgs model on a unit lattice in $d\ge2$ at weak coupling.
* **Background.** See [38, 35, 37, 3] for the $\mathbb Z_2$ gauge model and [5] for a survey. For $U(1)$, Göpfert and Mack [25] prove confinement of static charges in $d=3$ (a gapped, confining model), and Guth [27] and Fröhlich–Spencer [22] prove a non-confining phase with a massless photon in $d=4$ at weak coupling. These results are context only and are not used here.

---

## 5. Chatterjee's sufficient conditions

**Known result 5.1 (Chatterjee [7]) [K].** Consider lattice gauge theory on $\mathbb Z^d$, $d\ge2$, with Wilson action and gauge group $G$ **a closed connected subgroup of $U(n)$** [7, Sect. 2.1]. Let $\pi$ be a finite-dimensional irreducible unitary representation acting nontrivially on the center of $G$.
* [7, Def. 2.1] *Unbroken center symmetry*: for some $N\ge1$ and every boundary condition, the theory on the slab $\{0,\dots,N\}\times\mathbb Z^{d-1}$ has unbroken center symmetry (all Gibbs measures invariant under multiplying the edges from $\{0\}\times\mathbb Z^{d-1}$ to $\{1\}\times\mathbb Z^{d-1}$ by a central element).
* [7, Thm 2.2] Unbroken center symmetry implies that there is $V$ with $V(R)\to\infty$ such that $|\langle W_\ell\rangle|\le e^{-V(R)T}$ for every $R\times T$ rectangular loop with $R\le T$ and every Gibbs measure.
* [7, Def. 2.3, Thm 2.4] *Exponential decay of correlations under arbitrary boundary conditions* (constants uniform over cubes, boundary conditions and $[-1,1]$-valued local functions) implies unbroken center symmetry, and then Wilson's area law for rectangular loops.

These are **sufficient** conditions for confinement, for connected $G$ and the Wilson action. They do not apply as stated to finite groups or to actions with matter fields, and we do not invoke them, or their contrapositives, outside that domain.

**How our examples relate to these conditions.**
1. *Established for the $\mathbb Z_2$ gauge–Higgs model (Theorem 4.3).* Correlations of gauge-invariant local functions decay exponentially, uniformly in the boundary condition (part 2), so a direct analogue of [7, Def. 2.3] holds. The action is not center symmetric (Section 4.2, remark (i)), and the model obeys a perimeter law. In this model, then, uniform clustering does not give an area law when the action is not center symmetric. Chatterjee's theorem does not cover this model ($G=\mathbb Z_2$ is not connected, and the action contains a Higgs term), so this is consistent with it, not a test of it. For the relation between $\mathbb Z_n$ gauge theories and $SU(n)$ Higgs theories, compare [20, 18]. We do not claim that center symmetry of the action is *necessary* for confinement in general.
2. *Conditional, and due to Chatterjee.* For pure finite-group theories at weak coupling, gauge-invariant correlations decay exponentially [1], and on the scale $\ell\sim e^{12\beta}$ Wilson loops are governed by the perimeter-type expression $e^{-2\ell e^{-12\beta}}$ [6, 4]. Chatterjee [7, discussion after Thm 2.4] points out that, *if* such theories are gapped and not confining, center symmetry must break spontaneously in them. The decay proved there is under particular boundary conditions, which differs from Def. 2.3. Some of these theories are known to have multiple Gibbs measures at weak coupling. We only report this discussion. Using it as an inference about finite groups would require an extension of [7] to finite $G$, which we do not supply.
3. *Physics expectation, not a theorem.* For groups with trivial center, Chatterjee notes that quarks may not confine at weak coupling [7, Sect. 2.3]. Lattice studies of $G_2$ [28] report string breaking by gluons with no asymptotic area law, although a mass gap is expected.

**In the language of Section 3.** A proof of confinement in the sense of Definition 4.2, via a Lemma-4.7-type representation, must show $\lambda_0(R)\to\infty$ for the charged vectors $C_2\Omega$. The vacuum-sector gap and Elitzur vanishing give at most $\lambda_0(R)\ge\eta$ when $\eta$ is the gap on the space containing $C_2\Omega$ (Corollary 3.2, Theorem 4.1). When only the vacuum-sector gap is known, they give nothing (Proposition 4.5). Chatterjee's mechanism controls Wilson loops by different, probabilistic means.

---

## 6. Verification

`verify.py` (Python 3, numpy, scipy, sympy; about 25 s) runs 66 numbered checks and prints PASS/FAIL; all 66 pass. Its output is in `verify_output.txt`. Each check carries a tag. **[NUM]** marks floating-point numerical checks (exact diagonalization, exhaustive enumeration, quadrature) of statements proved in the text; these are not exact certificates. **[SYM]** marks symbolic (sympy) computations. **[MC]** marks Monte Carlo illustrations (a single run, no error bars). **[NEG]** marks negative controls, which confirm that a false statement is detected as false. No proof in this paper depends on a check.

| Checks | Content | Type |
|---|---|---|
| 01–03 | $S_3$ irrep: homomorphism, Schur orthogonality, irreducibility | NUM |
| 04–06 | Proposition 2.1: $O=1$ satisfies (60) and violates (61); (60) holds for every $O$ | NUM |
| 07–09 | Example 2.4; trivial center (Lemma 2.2) | NUM, MC |
| 10–11 | $[H,C_2]\ne0$; the premise of (79) forces $\langle W\rangle=K$ | NUM, NEG |
| 12–17 | Proposition 2.6; (93) fails for $\beta R\ge\eta$; (86) fails in $d=4$; $V\equiv\eta$ | SYM, NUM, NEG |
| 18–19 | Theorem 3.1 on 200 random gapped models; no decay if $\langle C_1\rangle\langle C_2\rangle\ne0$ | NUM, NEG |
| 20–22 | Proposition 3.3 (rate $=\lambda_0>\eta$); two-block toy: vacuum gap 2.0, rate 0.05 | NUM, NEG |
| 23–33 | Theorem 4.1, $G=S_3$, one plaquette: spectrum, gap $\min(2a,b)$, $\langle L\rangle=0$, $W(T)=2e^{-2aT}$ | NUM |
| 34–41 | Theorem 4.1, $2\times1$ disc ($6^7$ states): single orbit, no single charges, eigenvectors for $R=1,2,3$; $\mathbb Z_2$ control | NUM |
| 42–43 | Theorem 4.1, $3\times2$ disc, $G=\mathbb Z_2$: same formulas for $R=1,\dots,5$ (uniformity in the disc) | NUM |
| 44–46 | Context only: 2D $\mathbb Z_2$ area law; $SU(2)$ character coefficient | NUM, NEG |
| 47–58 | Theorem 4.3: unitary gauge, Elitzur, GKS bound and sharpness, RP, Dobrushin coefficient | NUM, NEG |
| 59–61 | Proposition 4.5: $\eta_{\rm vac}\ge1.728$ vs $2\log\coth9=6.09\times10^{-8}$; the vacuum-gap bound contradicts GKS | NUM, NEG |
| 62–63 | Lemma 4.4 | NUM, NEG |
| 64 | $SU(2)$–Higgs at $\beta=0$: $\mathbb EU=c1$ | MC |
| 65–66 | 4D $\mathbb Z_2$ on $6^4$, heat bath: Creutz ratio $\chi(2,2)=1.17$ at $\beta=0.30$ versus $0.000$ at $\beta=0.60$ | MC |

Checks 65–66 are illustrations only, on small lattices with a single run per coupling. They are consistent with the well-known transition of 4D $\mathbb Z_2$ lattice gauge theory near $\beta\approx0.44$.

---

## 7. Conclusion

1. **The argument of [13] does not prove confinement.** Its Theorem 4.3 is false as stated. In its Coulomb-gauge framework, correct Elitzur averaging gives only $\langle C_1\rangle\in\mathbb C1$. The commutation claim (79) is inconsistent with its own conclusion. For fixed $R$, (92)–(97) yield at most $V(R)\ge\eta$.
2. **What a gap gives.** In a Lemma-4.7-type representation with vanishing line expectations, a gap $\eta$ of $H$ on the space containing the charged vectors gives $V(R)\ge\eta$. The exact $V(R)$ is the charged-sector spectral bottom $\lambda_0(R)$. On every finite disc, the quantum-double model attains $V=\eta$ for every path.
3. **Vacuum-sector versus charged-sector gap.** A vacuum-sector gap does not imply an area law (Theorem 4.3). In the 4D $\mathbb Z_2$ gauge–Higgs model the vacuum-sector gap exceeds, by more than seven orders of magnitude, the largest possible gap of any Wilson-loop representation of Lemma-4.7 type (Proposition 4.5).
4. **Bearing on the Yang–Mills problem.** None of this constructs a theory or proves or disproves a gap. For a constructed continuum theory, confinement in the sense of Definition 4.2 would require control of $\lambda_0(R)$ in the static-charge sector. This needs, at a minimum, renormalized Wilson-loop observables, a transfer-matrix representation in which the charged states live in a well-defined Hilbert space, and an input such as Chatterjee's center-symmetry or uniform-clustering hypotheses (proved for connected $G$ and the Wilson action on the lattice [7]). None of these follows from the OS axioms plus a vacuum-sector gap. Balaban's renormalization-group programme for 4D lattice Yang–Mills theory (surveyed in [9]) addresses ultraviolet stability, not confinement.
5. **Credit.** [13] identifies the right confinement criterion (Chatterjee's), gives the correct temporal-gauge structure of rectangular Wilson loops (Lemma 4.7), and explicitly flags its dependence on an unproven input. Our audit concerns only the deduction in its Section 4.

## 8. Limitations

* Theorem 4.1 is a finite-volume statement; no infinite-volume limit is constructed. It is a fixed-point Hamiltonian, not a Euclidean field theory.
* Theorem 4.3 is a $\mathbb Z_2$ model with matter. Its gap is proved only in the vacuum (gauge-invariant) sector, and no charged-sector representation is constructed. The non-abelian analogue is treated only at $\beta=0$.
* Theorem 4.3(2) uses Föllmer's covariance estimate with an unspecified universal constant $K_0$. Dobrushin's theory is cited through [10, 14, 23] without theorem numbers.
* The OS reconstruction in Theorem 4.3(3) is standard [36, 37]. We prove reflection positivity directly but rely on these references for the construction.
* Example 2.4 is a Gaussian toy model of the smeared open line, not the measure of [12].
* The numerical checks are floating-point verifications, and the Monte Carlo runs are illustrations without uncertainty estimates.

---

## References

[1] A. Adhikari, S. Cao, *Correlation decay for finite lattice gauge theories at weak coupling*, arXiv:2202.10375 (v3, 2024), accepted in Ann. Probab.

[2] T. Balaban, D. Brydges, J. Imbrie, A. Jaffe, *The mass gap for Higgs models on a unit lattice*, Ann. Physics 158 (1984) 281–319.

[3] C. Borgs, E. Seiler, *Lattice Yang–Mills theory at nonzero temperature and the confinement problem*, Comm. Math. Phys. 91 (1983) 329–380.

[4] S. Cao, *Wilson loop expectations in lattice gauge theories with finite gauge groups*, Comm. Math. Phys. 380 (2020) 1439–1505, doi:10.1007/s00220-020-03912-z.

[5] S. Chatterjee, *Yang–Mills for probabilists*, in: Probability and Analysis in Interacting Physical Systems, Springer Proc. Math. Stat. 283 (2019); arXiv:1803.01950.

[6] S. Chatterjee, *Wilson loops in Ising lattice gauge theory*, Comm. Math. Phys. 377 (2020) 307–340; arXiv:1811.09770.

[7] S. Chatterjee, *A probabilistic mechanism for quark confinement*, Comm. Math. Phys. 385 (2021) 1007–1039; arXiv:2006.16229.

[8] G. F. De Angelis, D. de Falco, F. Guerra, *Note on the abelian Higgs–Kibble model on a lattice: absence of spontaneous magnetization*, Phys. Rev. D 17 (1978) 1624–1628.

[9] J. Dimock, *The renormalization group according to Balaban I, II, III*, Rev. Math. Phys. 25 (2013); J. Math. Phys. 54 (2013); Ann. Henri Poincaré 15 (2014) 2133–2175.

[10] R. L. Dobrushin, *The description of a random field by means of conditional probabilities and conditions of its regularity*, Theory Probab. Appl. 13 (1968) 197–224.

[11] S. Elitzur, *Impossibility of spontaneously breaking local symmetries*, Phys. Rev. D 12 (1975) 3978–3982.

[12] S. Farinelli, *Renormalized four dimensional gauge invariant quantum Yang–Mills theory and mass gap*, arXiv:1406.4177 (as cited in [13]; not used or assessed here).

[13] S. Farinelli, *Four dimensional quantum Yang–Mills theory for weak coupling strength: mass gap implies quark confinement*, arXiv:2406.16881v2 [math.GM] (2024).

[14] H. Föllmer, *A covariance estimate for Gibbs measures*, J. Funct. Anal. 46 (1982) 387–395.

[15] M. P. Forsström, *Decay of correlations in finite abelian lattice gauge theories*, Comm. Math. Phys. (2022), doi:10.1007/s00220-022-04391-0; arXiv:2104.03752.

[16] M. P. Forsström, J. Lenells, F. Viklund, *Wilson loops in finite abelian lattice gauge theories*, Ann. Inst. Henri Poincaré Probab. Stat. 58 (2022), no. 4, doi:10.1214/21-AIHP1227.

[17] M. P. Forsström, J. Lenells, F. Viklund, *Wilson loops in the abelian lattice Higgs model*, Probab. Math. Phys. 4 (2023), no. 2, 257–329, doi:10.2140/pmp.2023.4.257.

[18] E. Fradkin, S. H. Shenker, *Phase diagrams of lattice gauge theories with Higgs fields*, Phys. Rev. D 19 (1979) 3682–3697.

[19] K. Fredenhagen, *A remark on the cluster theorem*, Comm. Math. Phys. 97 (1985) 461–463, doi:10.1007/BF01213409.

[20] J. Fröhlich, *Confinement in $Z_n$ lattice gauge theories implies confinement in $SU(n)$ lattice Higgs theories*, Phys. Lett. B 83 (1979) 195–198.

[21] J. Fröhlich, G. Morchio, F. Strocchi, *Higgs phenomenon without symmetry breaking order parameter*, Nucl. Phys. B 190 (1981) 553–582.

[22] J. Fröhlich, T. Spencer, *Massless phases and symmetry restoration in abelian gauge theories and spin systems*, Comm. Math. Phys. 83 (1982) 411–454.

[23] H.-O. Georgii, *Gibbs Measures and Phase Transitions*, 2nd ed., de Gruyter, 2011, Chapter 8.

[24] J. Ginibre, *General formulation of Griffiths' inequalities*, Comm. Math. Phys. 16 (1970) 310–328.

[25] M. Göpfert, G. Mack, *Proof of confinement of static quarks in 3-dimensional U(1) lattice gauge theory for all values of the coupling constant*, Comm. Math. Phys. 82 (1982) 545–606.

[26] R. B. Griffiths, *Correlations in Ising ferromagnets I*, J. Math. Phys. 8 (1967) 478–483.

[27] A. H. Guth, *Existence proof of a nonconfining phase in four-dimensional U(1) lattice gauge theory*, Phys. Rev. D 21 (1980) 2291–2307.

[28] K. Holland, P. Minkowski, M. Pepe, U.-J. Wiese, *Exceptional confinement in G(2) gauge theory*, Nucl. Phys. B 668 (2003) 207–236; arXiv:hep-lat/0302023.

[29] A. Jaffe, E. Witten, *Quantum Yang–Mills theory*, official problem description, Clay Mathematics Institute (2000); in: The Millennium Prize Problems, CMI/AMS (2006).

[30] D. G. Kelly, S. Sherman, *General Griffiths' inequalities on correlations in Ising ferromagnets*, J. Math. Phys. 9 (1968) 466–484.

[31] A. Yu. Kitaev, *Fault-tolerant quantum computation by anyons*, Ann. Physics 303 (2003) 2–30; arXiv:quant-ph/9707021.

[32] J. B. Kogut, *An introduction to lattice gauge theory and spin systems*, Rev. Mod. Phys. 51 (1979) 659–713.

[33] M. Lüscher, *Construction of a selfadjoint, strictly positive transfer matrix for Euclidean lattice gauge theories*, Comm. Math. Phys. 54 (1977) 283–292.

[34] A. Maas, *The Fröhlich–Morchio–Strocchi mechanism: an underestimated legacy*, in: A. Cintio, A. Michelangeli (eds.), Trails in Modern Theoretical and Mathematical Physics, Springer, 2023.

[35] E. Marra, S. Miracle-Solé, *On the statistical mechanics of the gauge invariant Ising model*, Comm. Math. Phys. 67 (1979) 233–240.

[36] K. Osterwalder, E. Seiler, *Gauge field theories on a lattice*, Ann. Physics 110 (1978) 440–471.

[37] E. Seiler, *Gauge Theories as a Problem of Constructive Quantum Field Theory and Statistical Mechanics*, Lecture Notes in Physics 159, Springer, 1982.

[38] F. J. Wegner, *Duality in generalized Ising models and phase transitions without local order parameters*, J. Math. Phys. 12 (1971) 2259–2272.

[39] K. G. Wilson, *Confinement of quarks*, Phys. Rev. D 10 (1974) 2445–2459.

"check $n$" refers to check number $n$ in `verify.py` / `verify_output.txt`.
