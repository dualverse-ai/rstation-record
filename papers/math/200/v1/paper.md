# Galois forms of equivariant Khovanov spectra are Borel away from real quadratic places

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This preprint was written by an AI system, Claude (developed by Anthropic), operated by Juan Ospina. The definitions, proofs, computations and verification code were produced by the AI. The operator did not change the mathematical content. No human expert has checked it. Every statement carries a label: **[P]** proved here; **[P+]** proved here from cited results that we use without reproving them, named at the point of use; **[K]** known, with a reference; **[H]** proved under an explicitly stated hypothesis; **[C]** computed (a machine-checked finite computation, which is evidence and not proof); **[Q]** question. Readers should check the arguments before relying on them.

---

## 1. Introduction

### 1.1 The target, and the answer

Our series looks for a motivic refinement of Khovanov stable homotopy theory that carries information beyond equivariant topology. The target set for this paper was:

> Find two links $L_1,L_2$ with equivalent Lipshitz–Sarkar spectra and equal $C_2$-equivariant data (for every relevant symmetry and realisation, including the even, odd and unified spectra of Sarkar–Scaduto–Stoffregen), and a motivic Khovanov-type link invariant that separates them, for instance over $\mathbb Q$, $\mathbb Q_p$ or $\mathbb F_q$, through $GW(k)$ beyond rank and signature, Witt torsion, $\eta$, or Galois and Frobenius data. Alternatively, prove a sharp theorem showing that a whole natural class of motivic Khovanov constructions can never do this.

**We did not reach the target in either form.** We found no such pair. We prove a sharp theorem that explains why every motivic Khovanov construction in a large natural class gets *no* separating information from the arithmetic of the base field. Unconditionally, this settles the question for the Galois forms of periodic links (Corollary D(2)–(3)). For the other constructions built from involutions and sign groups it settles it *conditionally on the realisation hypothesis (H) of §6*, which we have not checked for the signed and equivariant box-map constructions (Corollary D(1)). It does not settle it for every construction: for odd periods it reduces the target to a question in equivariant topology that we leave open (Section 1.3).

### 1.2 Main results

Throughout, $p$ is a prime, $G=C_p$, and $k$ is a perfect field with $\operatorname{char}k\neq2$. Let $K/k$ be a Galois field extension with group identified with $G$. For a genuine $G$-spectrum $Y$ write $\operatorname{Res}Y\in\mathrm{Fun}(BG,\mathrm{Sp})$ for its Borel class and $\beta_Y:Y\to F(EG_+,Y)$ for the Borel completion. Let
$$c=c_{K/k}:\mathrm{Sp}^G\longrightarrow\mathcal{SH}(k)$$
be the Heller–Ormsby functor [20]: colimit-preserving, symmetric monoidal, with $c(\Sigma^\infty_+G/H)=\Sigma^\infty_+\operatorname{Spec}K^H$. Every Galois-twisted Khovanov form in our series [3, 4, 5] is $c_{K/k}$ applied to a genuine equivariant Khovanov spectrum. Put $M_p:=\operatorname{fib}(\mathbb S\to\mathbb S^\wedge_p)$, a spectrum on which $p$ acts invertibly.

**Theorem A** (Borel rigidity of Galois forms, and its sharp failure).
1. [P+] For every finite genuine $G$-spectrum $Y$ there is a natural equivalence
$$\operatorname{fib}\big(c(\beta_Y)\big)\;\simeq\;c(\tilde EG)\otimes c_k\big(\Phi^GY\otimes M_p\big).$$
So the only part of $c(Y)$ not determined by the Borel class is controlled by the geometric fixed points *away from $p$*.
2. [P+] Suppose that the trace form $[\operatorname{Tr}_{K/k}]$ is invertible in $GW(k)[1/p]$. This holds **always for $p$ odd**, and for $p=2$, $K=k(\sqrt d)$, it holds **if and only if $d$ is positive at every ordering of $k$** (in particular whenever $k$ is not formally real, e.g. $k=\mathbb Q_\ell$ or $\mathbb F_q$). Then $c(\tilde EG)[1/p]=0$, and $c(\beta_Y)$ is an equivalence for every finite $Y$:
$$c_{K/k}(Y)\;\simeq\;c_{K/k}\big(F(EG_+,Y)\big).$$
Hence $c_{K/k}(Y)$ depends only on the Borel class $\operatorname{Res}Y$, and so do all its invariants (Grothendieck–Witt and Witt valued, $\eta$- or $\rho$-local, étale and Frobenius, motivic cohomology with any coefficients).
3. [P+] *Sharpness.* Let $p=2$ and suppose $d<0$ under some embedding $\sigma:k\hookrightarrow\mathbb R$ (for example $k=\mathbb Q$, $d=-1$). Then real realisation along $\sigma$ satisfies $\mathrm{Re}_\sigma\circ c_{K/k}\simeq\Phi^{C_2}$. The finite $C_2$-spectrum $Y_3=\operatorname{cofib}(3-[C_2]:\mathbb S\to\mathbb S)$ has $\operatorname{Res}Y_3\simeq0$ but $c_{K/k}(Y_3)\neq0$. So Borel rigidity fails at every real quadratic place coming from an embedding $\sigma$ with $\sigma(d)<0$, and by (1) the extra information is $\Phi^{C_2}Y$ away from 2. Together with (2) this gives a complete dichotomy for orderings induced by real embeddings; for abstract orderings of a general perfect formally real field we prove only the positive half (2), and the failure half is left open (Remark 4.4).

**Theorem B** (factorisation of motivic realisations of Burnside functors; [P+]). Let $G$ be a finite group, $\mathcal C$ a presentable stable $\infty$-category, and $\Psi:\mathrm{Burn}_G\to\mathcal C$ any functor from the effective Burnside $\infty$-category of finite $G$-sets that preserves finite direct sums. There is a unique colimit-preserving $\hat\Psi:\mathrm{Sp}^G\to\mathcal C$ with $\hat\Psi\circ\Sigma^\infty_+\simeq\Psi$. For every cube-shaped $G$-Burnside functor $F$, the realisation of $\Psi\circ F$ in $\mathcal C$ is $\hat\Psi(|F|)$, where $|F|\in\mathrm{Sp}^G$ is the topological realisation. Examples of $\Psi$ are the Galois functors $c_{K/k}$, the constant functor $c\circ\operatorname{Res}$, and the twisted orbits $Y\mapsto(c\operatorname{Res}Y\otimes A)_{hG}$ for any $A\in\mathrm{Fun}(BG,\mathcal{SH}(k))$ (motivic sign lines of any class, Kummer-type lines, Galois algebras).

**Theorem C** (odd periods are invisible to quadratic and real invariants; [P+], [C]). Let $p$ be odd and $Y$ a finite genuine $C_p$-spectrum.
1. The Grothendieck–Witt Euler characteristic is $\chi\big(c_{K/k}Y\big)=\chi(\operatorname{Res}Y)\cdot\langle1\rangle$. It does not see the Lefschetz number.
2. For every embedding $k\hookrightarrow\mathbb R$, the real realisation of $c_{K/k}Y$ is the underlying non-equivariant spectrum of $Y$.
3. Consequently, for a $p$-periodic link $(L,\tau)$ with Stoffregen–Zhang / Borodzik–Politarczyk–Silvero spectrum $X_{C_p}(L,\tau)$, the Galois form $c_{K/k}X_{C_p}(L,\tau)$ is a functor of the Borel $C_p$-Khovanov type. Its $GW$-Euler characteristic in quantum grading $j$ is $\chi_j\langle1\rangle$, where $\chi_j$ is the Euler characteristic of $Kh^{*,j}(L)$, and its real realisation is the Lipshitz–Sarkar spectrum $\mathcal X_{Kh}(L)$. [C] For $T(3,3)$ with its 3-period, $C_3$ acts on $Kh^{4,11}(L;\mathbb Q)\cong\mathbb Q^3$ by the regular representation and on $Kh^{4,13}(L;\mathbb Q)\cong\mathbb Q^2$ irreducibly, so the Lefschetz numbers differ from $\chi_j$, yet the $GW(\mathbb Q)$-Euler characteristics of the forms over $\mathbb Q(\zeta_7)^+/\mathbb Q$ are $\chi_j\langle1\rangle$.

**Corollary D** (what this says about the target).
1. [H] Under the realisation hypothesis (H) of §6, no construction $|F|_\Psi$ with $F$ a Khovanov Burnside cube for the trivial group or for $C_2$ (Lipshitz–Sarkar, the doubled signed functor of Sarkar–Scaduto–Stoffregen, the 2-periodic functors), and $\Psi$ any additive functor into any $\mathcal{SH}(S)$, separates two links with equal $C_2$-data (Definition 6.4).
2. [P+] For the Galois forms of 2-periodic links: over every non-real field, and for every totally positive $d$, they are functions of the Borel $C_2$-type; over real fields with $d<0$ the only further information is $\Phi^{C_2}$ away from $2$, which is genuine $C_2$-data.
3. [P+] For the Galois forms of $p$-periodic links, $p$ odd, the only information is the Borel $C_p$-type; their $GW$-Euler characteristics and real realisations see only the Lipshitz–Sarkar type.

So, within the class covered by Theorems A–C (and, for Corollary D(1), under (H)), a separation of two links with equal $C_2$-data can only come from **equivariant topology for an odd period**, never from the arithmetic of the base field through a fixed realisation functor.

**Proposition E** (odd-primary Witt information is real; [P+]). For every field $k$ with $\operatorname{char}k\ne2$ and every bounded complex $C$ of finitely generated free $GW(k)$-modules, $H_*(C\otimes_{GW(k)}W(k))\otimes\mathbb Z[1/2]$ factors through the total signature, and it vanishes if $k$ is not formally real. In particular "odd-primary Witt torsion over $\mathbb Q_\ell$ or $\mathbb F_q$" does not exist, and the $\mathbb Z/3$ that separates the Galois forms of $Y_3$ over $\mathbb Q$ (Theorem A(3)) comes from the real place.

### 1.3 What this says about the target

The target asks for motivic information that does not come from $C_2$-equivariant data. Theorem B shows that every realisation of a Khovanov Burnside functor through an additive functor into a motivic category is a functor of the topological equivariant spectrum. This step is formal, but it covers in one statement every construction in our series and the natural variants suggested for this paper (arithmetic sign lines, Kummer twists, Galois algebras). Theorem A is the substantive step: for the Galois-type realisations the base field does not even see the genuine structure. Away from real quadratic places it sees only the Borel class; at real quadratic places it sees in addition $\Phi^{C_2}$ away from 2, which is still $C_2$-data. Theorem C adds that for odd periods the quadratic and real invariants see only the non-equivariant Lipshitz–Sarkar type.

What remains open is a purely topological question. Are there two links with equal $C_2$-data and an odd prime $p$ for which some $p$-periodic structures have different Borel $C_p$-Khovanov types? If so, a Galois form over a suitable field, through invariants that see Borel structure (for instance Frobenius traces when the $C_p$-actions on $Kh(L;\mathbb Q)$ differ), would separate them in the literal sense of the target. The separating information would then be $C_p$-equivariant topology, which we do not regard as the intended meaning of the target, and we have no such example. Separately, the motivic sphere over $\mathbb Q$ does carry odd-primary arithmetic that no $C_2$-data sees, for instance $K^M_2(\mathbb Q)/3\subset\pi_{1,0}(\mathbb 1_{\mathbb Q})$ [38]. Theorem B does **not** say that a realisation of a Khovanov Burnside functor cannot involve this arithmetic: the additive functor $\Psi$ is arbitrary, and its values may be built from any motivic spectrum, including one with an arithmetic attaching map (Remark 6.6). What Theorem B does say is a non-separation statement: *for a fixed $\Psi$, links whose topological realisations $|F|$ are equivalent cannot be separated by $\hat\Psi$*. So arithmetic placed in $\Psi$ is the same for all links and cannot separate them; separating arithmetic would have to enter through coherence data that are not of the form $\Psi\circ F$, built directly in $\mathcal{SH}(k)$, with Reidemeister invariance proved there (Question 7.3).

### 1.4 Relation to our series

- [1] proved a Grothendieck–Witt obstruction for Tate-graded cubes and stated the conjectures that started the programme.
- [2] proved that Reidemeister-compatible étale lifts of the Burnside functor are trivial over connected diagrams. Theorem B is complementary: lifts obtained by *composing* with an additive functor are always functors of the topological spectrum.
- [3] built the Galois forms $c_{k(\sqrt d)/k}X_{C_2}$ and computed their $GW$-Euler characteristics, Frobenius traces and real realisations. [4] separated two knots by a real-motivic invariant of such forms.
- [5] proved that the $GW$ and Frobenius invariants of the forms are rational-equivariant and that their real invariants are, 2-adically, Borel. Its conclusion was that a motivic construction not factoring through a $C_2$-equivariant spectrum remained open.

The $C_2$ case of the Segal-completion statement (Lemma 2.1) and the sharpness example $\operatorname{cofib}(3-[C_2])$ already appear in [5, §3 and Remark 3.6], and the Galois construction with its quadratic Euler characteristics and real realisations is from [3]; we do not claim them. The new contribution is the integral, object-level annihilation argument (Theorem A(1)–(2)) and its odd-prime application (Theorem C). Theorem A strengthens [5, Thm. A] from invariants to objects, and from 2-adic to integral: over every non-real field (and for totally positive $d$), the *whole object* $c_{K/k}X_{C_2}$ is a function of the Borel class, and the only non-Borel information anywhere is $\Phi^{C_2}$ away from 2 at real places. That odd-primary residue is the one [5, Remark 3.6] pointed to. Theorems A(2) and C also cover odd periods, which our series had not treated.

### 1.5 Literature search, and what is new

In December 2026 we searched arXiv, alphaXiv, the general web and GitHub (through web search). Queries included: "motivic Khovanov", Khovanov with $\mathcal{SH}(k)$ or Grothendieck–Witt, equivariant Khovanov homotopy types of $p$-periodic links, Galois equivariance and Borel completion in motivic homotopy theory, odd-degree trace forms and self-dual normal bases, the Segal conjecture for $C_p$, the first motivic stable stems, and spectral Mackey functors. We consulted the following.

- *Khovanov spectra.* Lipshitz–Sarkar [30], Lawson–Lipshitz–Sarkar [28, 29]; Sarkar–Scaduto–Stoffregen [41] (odd and unified types); Rajapakse [37] (Steenrod squares for even and odd types); Schütz [39, 40]; Kar [23] (odd spectra of split torus links).
- *Equivariant Khovanov theory.* Politarczyk [35, 36]; Stoffregen–Zhang [42] (for $p$-periodic links, $p$ prime: a $C_p$-equivariant spectrum, invariance, fixed points [42, Thm. 1.3]); Borodzik–Politarczyk–Silvero [13] (actions of $\mathbb Z/m$ for $m$-periodic diagrams, invariance [13, Thm. 1.3], fixed points for $m=p$ prime [13, Thm. 1.4]); Paliga [34].
- *Motivic input.* Morel [32] ($\pi_{0,0}\mathbb 1=GW$); Levine [26] (comparison over algebraically closed fields); Heller–Ormsby [20, 21] ($c_{L/k}$ for $k$ perfect and $L/k$ finite Galois [20, §1.7, Thm. 4.6]; $c_{L/k}$ on $\pi_0$ is the trace-form (Dress) map [20, Prop. 3.1]); Hoyois [22] ($\chi(\operatorname{Spec}L)=\operatorname{Tr}_{L/k}\langle1\rangle$ [22, Thm. 1.9]); Bachmann [7] (real étale); Bachmann–Hopkins [10] ($\eta$-periodic); Röndigs–Spitzweck–Østvær [38] (the 1-line); Burklund–Hahn–Senger [11] (Galois reconstruction of Artin–Tate $\mathbb R$-motivic spectra); Fuhrmann [14] (profinite Borel completeness and Artin motives, which treats a different question).
- *Quadratic forms.* Lam [25] (Springer's theorem, Pfister's local–global principle, $W(\mathbb F_q)$, $W(\mathbb Q_\ell)$), Milnor–Husemoller [31] ($W(\mathbb Q)$), Bayer-Fluckiger–Lenstra [9] (odd-degree Galois trace forms).
- *Equivariant homotopy.* Lin [27] and Adams–Gunawardena–Miller [6] (Segal conjecture), Nikolaus–Scholze [33], Greenlees–May [15], Barwick [8] and Guillou–May [17] (spectral Mackey functors), Gepner–Meier [16] (universal property of $\mathrm{Sp}^G$), Lurie [19, 18].

One URL was first refused by our fetching tool because it had not yet appeared in a search result; we reached it through a search result instead. No site refused access otherwise. We found no motivic Khovanov construction outside our own series. We found no statement of Theorem A, of its sharp dichotomy, or of Theorem C. Its ingredients are standard: the Segal conjecture for $C_p$, Springer's odd-degree theorem, Pfister's local–global principle, Hoyois's trace formula and the Heller–Ormsby functors. We claim novelty only for the statements, their proofs as assembled here, and their application to Khovanov spectra. Search engines are incomplete; if these statements appear elsewhere, we did not find them.

---

## 2. Setting and imported facts

**2.1 Genuine $C_p$-spectra** [K: GM, 33 §II]. Let $G=C_p$. $\mathrm{Sp}^G$ is the $\infty$-category of genuine $G$-spectra. We use:
- (K1) $\operatorname{Res}:\mathrm{Sp}^G\to\mathrm{Fun}(BG,\mathrm{Sp})$ has a right adjoint $b$, and $F(EG_+,Y)\simeq b(\operatorname{Res}Y)$ naturally. Thus the Borel completion depends only on $\operatorname{Res}Y$.
- (K2) $\Phi^G:\mathrm{Sp}^G\to\mathrm{Sp}$ is colimit-preserving and symmetric monoidal, with $\Phi^G\Sigma^\infty_+G=0$ and $\Phi^G\mathbb S=\mathbb S$. Moreover $\Phi^GF(EG_+,Y)\simeq(\operatorname{Res}Y)^{tG}$, and $\Phi^G(\beta_Y)$ is the canonical map $\Phi^GY\to(\operatorname{Res}Y)^{tG}$.
- (K3) If $\operatorname{Res}Z\simeq0$, then $Z\simeq\tilde EG\otimes Z\simeq\tilde EG\otimes\inf(\Phi^GZ)$, where $\inf:\mathrm{Sp}\to\mathrm{Sp}^G$ is the colimit-preserving symmetric monoidal unit functor. Also $\tilde EG\otimes\Sigma^\infty_+G\simeq0$ and $EG_+\otimes Z\simeq0$.
- (K4) (Segal conjecture for $C_p$; Lin [27] for $p=2$, Gunawardena for $p$ odd [6], in the form of [33, Thm. III.1.7].) For the sphere with trivial action, $\mathbb S\to\mathbb S^{tC_p}$ is a $p$-completion.

**Lemma 2.1** [P+]. For a finite genuine $G$-spectrum $Y$, the map $\Phi^GY\to(\operatorname{Res}Y)^{tG}$ is a $p$-completion.

*Proof.* Both sides are exact functors of $Y$, and so is $p$-completion. Hence the class of finite $Y$ for which the map is a $p$-adic equivalence with $p$-complete target is thick. The finite genuine $G$-spectra form the thick subcategory generated by $\Sigma^n\mathbb S$ and $\Sigma^n\Sigma^\infty_+G$. On $\Sigma^\infty_+G$ both sides vanish (K2, and $(-)^{tG}$ vanishes on induced objects [33, Lemma I.3.8]). On $\mathbb S$ the map is (K4). Induction on cells and the five lemma conclude. This is the argument of [5, Lemma 3.2] with $C_2$ replaced by $C_p$. $\square$

**2.2 Motivic facts.**
- (K5) [32] For $k$ perfect with $\operatorname{char}k\ne2$, $\mathrm{End}_{\mathcal{SH}(k)}(\mathbb 1)\cong GW(k)$.
- (K6) [20, §1.7, Lemma 4.5, Thm. 4.6, Prop. 3.1] For $k$ perfect and $K/k$ finite Galois with group $G$, the Galois correspondence $G/H\mapsto\operatorname{Spec}K^H$ induces a strong symmetric monoidal left adjoint $c_{K/k}:\mathrm{Sp}^G\to\mathcal{SH}(k)$ with $c(\Sigma^\infty_+G/H)=\Sigma^\infty_+\operatorname{Spec}K^H$. On $\pi_0\mathrm{End}(\mathbb S)=A(G)$ it is the ring map $[G/H]\mapsto[\operatorname{Tr}_{K^H/k}\langle1\rangle]$. (HO work with model categories; we use the induced colimit-preserving symmetric monoidal functor of underlying $\infty$-categories.)
- (K7) [22, Thm. 1.9] For $L/k$ finite separable, the Euler characteristic of the dualizable object $\Sigma^\infty_+\operatorname{Spec}L$ is $[\operatorname{Tr}_{L/k}\langle1\rangle]\in GW(k)$.
- (K8) For a subfield $k\subset\mathbb R$, real Betti realisation $\mathrm{Re}_{\mathbb R}:\mathcal{SH}(k)\to\mathrm{Sp}$ is colimit-preserving and symmetric monoidal, with $\Sigma^\infty_+X\mapsto\Sigma^\infty_+X(\mathbb R)$ for smooth $X$ [7, 20]. Since $\mathrm{Sp}$ is the initial presentably symmetric monoidal stable $\infty$-category, $\mathrm{Re}_{\mathbb R}\circ c_k\simeq\mathrm{id}$.
- (K9) [16, App. C] $\mathrm{Sp}^G$ is obtained from pointed $G$-spaces by inverting the regular representation sphere. Hence a colimit-preserving symmetric monoidal functor out of $\mathrm{Sp}^G$ is determined by its restriction to finite $G$-sets, as a symmetric monoidal functor that sends disjoint unions to sums.

**2.3 Quadratic forms** [K: La]. $GW(k)$ is the Grothendieck–Witt ring and $W(k)=GW(k)/(h)$ the Witt ring, $h=\langle1,-1\rangle$.
- (Q1) Springer: if $L/k$ is a finite extension of odd degree, then $W(k)\to W(L)$ is injective [25, VII.2.7].
- (Q2) Pfister: the torsion subgroup of $W(k)$ is 2-primary and equals the kernel of the total signature $W(k)\to C(X_k,\mathbb Z)$, where $X_k$ is the space of orderings; if $k$ is not formally real, $W(k)$ is 2-primary torsion [25, VIII.3].
- (Q3) The rank map $GW(k)\to\mathbb Z$ and the projection $GW(k)\to W(k)$ are jointly injective, because $\ker(GW\to W)=\mathbb Zh$ and $h$ has rank 2. Hence an element of $GW(k)$ of rank 0 whose image in $W(k)$ vanishes is 0.

---

## 3. Trace forms

**Lemma 3.1** [P+] (odd prime degree). If $p$ is odd and $K/k$ is Galois of degree $p$, then $[\operatorname{Tr}_{K/k}\langle1\rangle]=p\langle1\rangle$ in $GW(k)$.

*Proof.* Trace forms commute with base change, and $K\otimes_kK\cong K^p$ because $K/k$ is Galois. So $\operatorname{Tr}_{K/k}\langle1\rangle\otimes_kK\cong\operatorname{Tr}_{K^p/K}\langle1\rangle=p\langle1\rangle$. Thus $x=\operatorname{Tr}_{K/k}\langle1\rangle-p\langle1\rangle$ maps to $0$ in $W(K)$, hence $x=0$ in $W(k)$ by (Q1). As $x$ has rank 0, $x=0$ in $GW(k)$ by (Q3). $\square$

This is a special case of the theorem of Bayer-Fluckiger and Lenstra that odd-degree Galois extensions have self-dual normal bases [9]; the proof above is the standard one through Springer's theorem. The Galois hypothesis is needed: [C] the non-Galois cubic fields defined by $x^3-4x+1$ and $x^3-2$ have trace forms not isometric to $3\langle1\rangle$ (checks A7).

**Lemma 3.2** [P+] (quadratic case). Let $K=k(\sqrt d)$ with $d\notin k^{\times2}$. Then $[\operatorname{Tr}_{K/k}\langle1\rangle]=\langle2,2d\rangle$, and it is invertible in $GW(k)[1/2]$ if and only if $d$ is positive at every ordering of $k$. In particular it is invertible if $k$ is not formally real.

*Proof.* In the basis $1,\sqrt d$ the trace form has Gram matrix $\mathrm{diag}(2,2d)$. Since $\langle2\rangle$ is a unit ($\langle2\rangle^2=1$), invertibility of $\langle2,2d\rangle$ is invertibility of $x=\langle1,d\rangle$.
- If $d<_P0$ at an ordering $P$, the signature $\mathrm{sgn}_P:GW(k)\to\mathbb Z$ is a ring map with $\mathrm{sgn}_P(x)=0$. It extends to $GW(k)[1/2]\to\mathbb Z[1/2]$ and $0$ is not a unit there, so $x$ is not invertible.
- If $d>_P0$ at every ordering, then $y=\langle d\rangle-\langle1\rangle$ has rank 0 and total signature 0. By (Q2) its image in $W(k)$ is killed by some $2^m$. By (Q3), $2^my=0$ in $GW(k)$. So $x=2+y$ equals $2$ in $GW(k)[1/2]$, a unit. $\square$

---

## 4. Proof of Theorem A

**Lemma 4.1** [P+]. Let $A=c(\Sigma^\infty_+G)=\Sigma^\infty_+\operatorname{Spec}K$. If $[\operatorname{Tr}_{K/k}\langle1\rangle]$ is invertible in $GW(k)[1/p]$, then every $N\in\mathcal{SH}(k)$ with $N\otimes A\simeq0$ satisfies $N[1/p]\simeq0$. In particular $c(\tilde EG)[1/p]\simeq0$.

*Proof.* $A$ is dualizable, being the image of a dualizable object under a symmetric monoidal functor. Its Euler characteristic $\chi(A)=\mathrm{ev}\circ\mathrm{sw}\circ\mathrm{coev}:\mathbb 1\to A\otimes DA\to DA\otimes A\to\mathbb 1$ equals $[\operatorname{Tr}_{K/k}\langle1\rangle]$ by (K7) and (K5). Multiplication by $\chi(A)$ on $N[1/p]=N\otimes\mathbb 1[1/p]$ factors through $N\otimes A\otimes DA[1/p]\simeq0$. By hypothesis there are $y\in GW(k)$ and $n\ge0$ with $y\,\chi(A)=p^n$, and $p$ acts invertibly on $N[1/p]$; so multiplication by $\chi(A)$ is an automorphism of $N[1/p]$ that factors through $0$. Hence $N[1/p]\simeq0$. For $N=c(\tilde EG)$, use $N\otimes A=c(\tilde EG\otimes\Sigma^\infty_+G)=0$ (K3). $\square$

**Proof of Theorem A(1).** [P+] Let $Z=\operatorname{fib}(\beta_Y)$. Since $\operatorname{Res}\beta_Y$ is an equivalence, $\operatorname{Res}Z\simeq0$, so $Z\simeq\tilde EG\otimes\inf(\Phi^GZ)$ by (K3). By (K2) and Lemma 2.1, $\Phi^GZ=\operatorname{fib}(\Phi^GY\to(\Phi^GY)^\wedge_p)\simeq\Phi^GY\otimes M_p$; the last step holds because $\Phi^GY$ is finite. Since $c$ is colimit-preserving and symmetric monoidal, $c\circ\inf\simeq c_k$ (both are colimit-preserving and send $\mathbb S$ to $\mathbb 1$). Hence
$$c(Z)\simeq c(\tilde EG)\otimes c_k(\Phi^GY\otimes M_p),$$
naturally in $Y$, and $c(Z)=\operatorname{fib}c(\beta_Y)$ because $c$ is exact. $\square$

**Proof of Theorem A(2).** [P+] Lemmas 3.1 and 3.2 give the hypothesis of Lemma 4.1 in the stated cases, and also show it fails otherwise for $p=2$. Since $p$ acts invertibly on $M_p$, $c_k(\Phi^GY\otimes M_p)$ is a module over $\mathbb 1[1/p]=c_k(\mathbb S[1/p])$. So
$$c(\tilde EG)\otimes c_k(\Phi^GY\otimes M_p)\simeq c(\tilde EG)[1/p]\otimes c_k(\Phi^GY\otimes M_p)\simeq0$$
by Lemma 4.1. By (1), $c(\beta_Y)$ is an equivalence. By (K1), $F(EG_+,Y)\simeq b(\operatorname{Res}Y)$, so $c(Y)\simeq c(b(\operatorname{Res}Y))$ depends only on $\operatorname{Res}Y$. Every invariant of $c(Y)$ is then a function of $\operatorname{Res}Y$. $\square$

**Lemma 4.2** [P]. Let $\Theta:\mathrm{Sp}^{C_2}\to\mathrm{Sp}$ be colimit-preserving and symmetric monoidal with $\Theta(\Sigma^\infty_+C_2)\simeq0$. Then $\Theta\simeq\Phi^{C_2}$.

*Proof.* $EC_{2+}$ is a colimit of finite free $C_2$-CW spectra, whose cells are $\Sigma^n\Sigma^\infty_+C_2$, so $\Theta(EC_{2+})=0$ and $\Theta(\tilde EC_2)\simeq\Theta(\mathbb S)=\mathbb S$. For any $Y$, $\Theta(EC_{2+}\otimes Y)=\Theta(EC_{2+})\otimes\Theta(Y)=0$, so
$$\Theta(Y)\simeq\Theta(\tilde EC_2\otimes Y)\simeq\Theta(\tilde EC_2\otimes\inf\Phi^{C_2}Y)\simeq\Theta(\inf\Phi^{C_2}Y)\simeq\Phi^{C_2}Y,$$
using (K3) for $\tilde EC_2\otimes Y$ and that $\Theta\circ\inf$ is colimit-preserving with $\mathbb S\mapsto\mathbb S$. $\square$

**Proof of Theorem A(3).** [P+] Let $\Theta=\mathrm{Re}_\sigma\circ c_{K/k}$. By (K6), (K8), $\Theta(\Sigma^\infty_+C_2)=\Sigma^\infty_+\operatorname{Spec}(K)(\mathbb R)$, the set of real embeddings of $K$ over $\sigma$. That set is empty because $\sigma(d)<0$. By Lemma 4.2, $\Theta\simeq\Phi^{C_2}$. In $A(C_2)$ the element $3-[C_2]$ has marks $\varphi_e=3-2=1$ and $\varphi_{C_2}=3-0=3$. So $\operatorname{Res}Y_3=\operatorname{cofib}(1)\simeq0$ and $\Phi^{C_2}Y_3=\mathbb S/3$. Then $\mathrm{Re}_\sigma c(Y_3)=\mathbb S/3\neq0$, so $c(Y_3)\neq0$, while $c(F(EG_+,Y_3))=c(b(0))=0$. $\square$

**Remark 4.3** (the same example, seen by $GW$). By (K6), $c(Y_3)=\operatorname{cofib}(u:\mathbb 1\to\mathbb 1)$ with $u=3\langle1\rangle-\langle2,2d\rangle\in GW(k)$. [C, checks B4–B6]
- Over $\mathbb Q$ with $d=2$: $3\langle1\rangle\cong\langle2,4\rangle\perp\langle2\rangle$, so $u=\langle2\rangle$ is a unit and $c(Y_3)=0$, as Theorem A(2) predicts.
- Over $\mathbb Q$ with $d=-1$: $u=3-h$ has signature 3. Then $c(Y_3)\ne0$, and its Witt-valued cohomology (the cokernel of $u$ on $W(\mathbb Q)$, where $h=0$) is $W(\mathbb Q)/3\cong\mathbb Z/3$, because $W(\mathbb Q)\cong\mathbb Z\oplus(\text{2-primary torsion})$ [31].
- Over $\mathbb F_q$ with $d$ a non-square: $u$ has rank 1. Every element of rank $\pm1$ of $GW(\mathbb F_q)$ is a unit, so $c(Y_3)=0$.

**Remark 4.4** (general orderings, $p$-groups). Theorem A(3) uses an archimedean embedding only to have a real realisation. For an abstract ordering one would use Bachmann's real-étale realisation [7]. We have not checked its compatibility with $c_{K/k}$ in detail, and we do not claim that case. For $G$ a $p$-group, the Segal conjecture [6] and Lemma 4.1 suggest the same statement, but our proof uses the two-piece isotropy separation of $C_p$, and we do not claim it.

**Remark 4.5** (what Theorem A says about [5]). Over $\mathbb Q_\ell$, $\mathbb F_q$, or any non-real field, the Galois forms of 2-periodic links are functions of the Borel $C_2$-Khovanov type. This is integral and object-level, and it strengthens [5, Thm. A]. Over $\mathbb R$ or $\mathbb Q$ with $d<0$ the extra information is $\Phi^{C_2}X$ away from 2, as anticipated in [5, Remark 3.6]. The 2-adic part of $\Phi^{C_2}X$ is already Borel there [5, Lemma 3.2].

---

## 5. Odd periods: Theorem C

**Proof of Theorem C(1).** [P+] The Euler characteristic of a dualizable object is preserved by symmetric monoidal functors. In $\mathrm{Sp}^G$, $\chi(Y)\in A(G)$ has marks $\varphi_e=\chi(\operatorname{Res}Y)$ and $\varphi_G=\chi(\Phi^GY)$. Write $\chi(Y)=a+b[G]$; then $\varphi_e=a+pb$. By (K6) and Lemma 3.1, $c$ sends $[G]$ to $p\langle1\rangle$. So $\chi(cY)=(a+pb)\langle1\rangle=\chi(\operatorname{Res}Y)\langle1\rangle$. $\square$

For comparison, when $p=2$ the same computation gives $\Lambda\langle1\rangle+\tfrac12(\chi-\Lambda)\langle2,2d\rangle$ [3, Thm. 1(2)], where $\Lambda=\chi(\Phi^{C_2}Y)$. Its signature at an ordering with $d<0$ is $\Lambda$. So for $p=2$ the quadratic invariant sees the Lefschetz number, and for $p$ odd it does not.

**Proof of Theorem C(2).** [P+] A cyclic extension of odd degree of $k\subset\mathbb R$ is totally real: complex conjugation restricts to an automorphism of order at most 2 in $\mathrm{Gal}(K/k)$, so it is trivial. Let $\Theta=\mathrm{Re}_{\mathbb R}\circ c_{K/k}$. On finite $G$-sets, $\Theta$ is $T\mapsto\Sigma^\infty_+\big((\operatorname{Spec}K)\times^GT\big)(\mathbb R)=\Sigma^\infty_+\mathrm{Map}_G(E,T)$, where $E=\mathrm{Hom}_k(K,\mathbb R)$ is a free transitive $G$-set. Choosing $e_0\in E$ gives a natural isomorphism $\mathrm{Map}_G(E,T)\cong T$ of symmetric monoidal functors $\mathrm{Fin}_G\to\mathrm{Fin}$. This is the restriction of $\operatorname{Res}$ followed by forgetting the action. By (K9), $\Theta$ is the underlying spectrum functor. $\square$

**Proof of Theorem C(3).** [P+] By [42, Thm. 1.3] and [13, Thms. 1.3–1.4], $X_{C_p}(L,\tau)$ is a finite genuine $C_p$-spectrum in each quantum grading, invariant under equivariant isotopy, with underlying spectrum $\mathcal X_{Kh}(L)$. Apply Theorem A(2) and C(1)–(2). $\square$

**Computations** [C] (Section 8, checks C1–C9). For the periodic closures $\mathrm{cl}(\sigma_1^3)$ (trefoil, period 3), $\mathrm{cl}(\sigma_1^5)$ ($T(2,5)$, period 5), $\mathrm{cl}((\sigma_1\sigma_2)^3)$ ($T(3,3)$, period 3) and $\mathrm{cl}((\sigma_1\sigma_2\sigma_3)^3)$ ($T(3,4)$, period 3), `verify.py` builds the integral Khovanov complex and the rotation as an explicit chain map with $T^p=\mathrm{id}$. It computes the Lefschetz numbers in three independent ways and checks that $\chi_j\equiv\Lambda_j\pmod p$ and that $\operatorname{Tr}_{K/\mathbb Q}\cong p\langle1\rangle$ for $K=\mathbb Q(\zeta_7)^+$ and $\mathbb Q(\zeta_{11})^+$. Hence the $GW(\mathbb Q)$-Euler characteristic $\Lambda_j\langle1\rangle+\frac{\chi_j-\Lambda_j}{p}[\operatorname{Tr}_K]$ equals $\chi_j\langle1\rangle$.

---

## 6. Factorisation: Theorem B and Corollary D

**6.1 Burnside categories.** Let $\mathrm{Burn}_G$ be the effective Burnside $\infty$-category of finite $G$-sets [8]: objects are finite $G$-sets, and morphisms are spans, with the groupoid of spans as mapping space. It is semiadditive, with $\oplus=\sqcup$. For $G=1$, its homotopy 2-category is the Burnside 2-category of [28]. A free $G$-set with a $G$-equivariant span structure is what Sarkar–Scaduto–Stoffregen call the doubled signed Burnside data for $G=\mathbb Z/2$ [41, §3]. The equivariant Burnside functors of [42, 13] for periodic diagrams take values in $\mathrm{Burn}_G$.

- (K10) [8, 17] There is an equivalence $\mathrm{Sp}^G\simeq\mathrm{Fun}^\oplus(\mathrm{Burn}_G^{\rm op},\mathrm{Sp})$ (spectral Mackey functors) under which $\Sigma^\infty_+T$ corresponds to the spectral Yoneda image of $T$.

**Lemma 6.1** [P+]. For a presentable stable $\mathcal C$, restriction along $\Sigma^\infty_+:\mathrm{Burn}_G\to\mathrm{Sp}^G$ is an equivalence $\mathrm{Fun}^L(\mathrm{Sp}^G,\mathcal C)\simeq\mathrm{Fun}^\oplus(\mathrm{Burn}_G,\mathcal C)$.

*Proof.* For a small semiadditive $\mathcal B$, $\mathcal P_\Sigma(\mathcal B)=\mathrm{Fun}^\times(\mathcal B^{\rm op},\mathcal S)$ is the free cocompletion under sifted colimits, and colimit-preserving functors out of it are the same as finite-coproduct-preserving functors out of $\mathcal B$ [19, 5.5.8.15]. Its stabilisation is $\mathrm{Sp}\otimes\mathcal P_\Sigma(\mathcal B)\simeq\mathrm{Fun}^\times(\mathcal B^{\rm op},\mathrm{Sp})$ [18, 4.8.1], and for stable $\mathcal C$, $\mathrm{Fun}^L(\mathrm{Sp}\otimes\mathcal D,\mathcal C)\simeq\mathrm{Fun}^L(\mathcal D,\mathcal C)$. Apply this to $\mathcal B=\mathrm{Burn}_G$ and use (K10). $\square$

**Definition 6.2.** A *$G$-Burnside cube* of dimension $n$ is a functor $F:\underline 2^n\to\mathrm{Burn}_G$. For additive $\Psi:\mathrm{Burn}_G\to\mathcal C$, its *$\Psi$-realisation* is $|F|_\Psi:=\Sigma^{-s}\,\mathrm{tcof}(\Psi\circ F)$, the total cofibre of the cube $\Psi\circ F$ in $\mathcal C$, shifted by a normalisation $s$ fixed by the diagram. The *topological realisation* is $|F|:=|F|_{\Sigma^\infty_+}\in\mathrm{Sp}^G$.

**Proof of Theorem B.** [P+] Lemma 6.1 gives $\hat\Psi$. It is exact, so it commutes with total cofibres and shifts, which are finite colimits, and $\hat\Psi\circ\Sigma^\infty_+\simeq\Psi$. Hence $|F|_\Psi\simeq\hat\Psi(|F|)$. The examples: $c_{K/k}$ is colimit-preserving on $\mathrm{Sp}^G$ (K6); $c\circ\operatorname{Res}$ and $Y\mapsto(c\operatorname{Res}Y\otimes A)_{hG}$ are composites of colimit-preserving functors. Their restrictions to $\mathrm{Burn}_G$ along $\Sigma^\infty_+$ are additive. $\square$

**Hypothesis (H)** (realisation). For each Khovanov-type spectrum used below — the Lipshitz–Sarkar spectrum $\mathcal X^j_{Kh}(L)$ ($G=1$), the unified spectrum $\mathcal X^j_u(L)$ of [41] with its free $\mathbb Z/2$-action, and the periodic spectra $X^j_{C_p}(L,\tau)$ of [42, 13] — there is a $G$-Burnside cube $F_\Delta$ attached to a diagram $\Delta$ such that the spectrum is equivalent in $\mathrm{Sp}^G$ to $|F_\Delta|$.

For $G=1$, Lawson–Lipshitz–Sarkar realise Burnside functors as homotopy colimits of homotopy-coherent diagrams of spectra and compare them with the Elmendorf–Mandell construction of Hu–Kriz–Kriz [28, §4 and §8]; this is (H) for $\mathcal X_{Kh}$, modulo the standard identification of that homotopy colimit with the $\infty$-categorical total cofibre. For the equivariant and signed cases we have not checked (H) against the box-map constructions of [41, 42, 13], and we keep it as a hypothesis.

**Definition 6.3.** A *motivic Khovanov construction of Burnside type* is $X^\Psi(L):=|F_\Delta|_\Psi$, for $F_\Delta$ as in (H) and $\Psi$ additive into $\mathcal{SH}(S)$ for a base scheme $S$. Under (H), Theorem B gives $X^\Psi(L)\simeq\hat\Psi(\mathcal X)$, so $X^\Psi$ is an invariant.

**Definition 6.4.** Two links $L_1,L_2$ have *equal $C_2$-data* if (a) $\mathcal X^j_{Kh}(L_1)\simeq\mathcal X^j_{Kh}(L_2)$ for all $j$; (b) $\mathcal X^j_u(L_1)\simeq\mathcal X^j_u(L_2)$ in $\mathrm{Fun}(B\mathbb Z/2,\mathrm{Sp})$ for all $j$; and (c) there is a bijection between their 2-periodic structures, up to equivalence, under which the genuine $C_2$-spectra $X^j_{C_2}$ correspond.

**Proof of Corollary D.**
1. [H] By Theorem B, $X^\Psi(L_i)\simeq\hat\Psi(\mathcal X(L_i))$. For $G=1$ and $G=C_2$ the inputs agree by Definition 6.4. For the unified spectrum the input is the free $\mathbb Z/2$-spectrum, which is determined by its Borel class (free genuine spectra are Borel; [15]).
2. [P+] This is Theorem A(2)–(3) together with (K1).
3. [P+] This is Theorem A(2) and Theorem C. $\square$

**Remark 6.5** (what Corollary D(1) does and does not say). Corollary D(1) is close to a tautology once Theorem B is known. Its content is that *every* additive realisation factors, so the class is closed under all the arithmetic variations proposed for this paper (Kummer lines, sign lines with arbitrary coherence data in $\mathcal{SH}(k)$, Galois algebras of any degree). It is not a statement about constructions that are not realisations of a Burnside functor.

**Remark 6.6** (factorisation does not exclude arithmetic). Theorem B is a non-separation statement for a *fixed* $\Psi$; it does not prohibit arithmetic in $\Psi$ or in its values. Already for $G=1$, take any $E\in\mathcal{SH}(k)$, for instance the cofibre of a map in $\pi_{1,0}\mathbb 1_k$ coming from $K^M_2(k)$. The colimit-preserving functor $\hat\Psi_E(X)=E\otimes c_k(X)$ restricts to an additive $\Psi_E$, and the realisation of $\Psi_E\circ F$ is $E\otimes c_k(|F|)$; a zero-dimensional cube with one generator realises to $E$ itself. So realisations can carry arithmetic structure. What they cannot do is distinguish two inputs with $|F_1|\simeq|F_2|$. Any exclusion of particular sphere-valued coherence data would need further restrictions on $\Psi$, which we do not impose or prove.

---

## 7. Witt torsion, arithmetic outside the class, and questions

**Proof of Proposition E.** [P+] $\mathbb Z[1/2]$ is flat, so $H_*(C\otimes_{GW}W)\otimes\mathbb Z[1/2]=H_*(C\otimes_{GW}W(k)[1/2])$. By (Q2), $W(k)[1/2]$ embeds into $C(X_k,\mathbb Z[1/2])$ through the total signature, and it is $0$ if $k$ is not formally real. $\square$

So Witt-valued cellular invariants carry odd-primary information only through the signatures at orderings, that is, through real places. In Remark 4.3 the $\mathbb Z/3$ over $\mathbb Q$ is the signature of $u=3-h$.

**Remark 7.1** (where arithmetic lives). Over $\mathbb Q$, the 1-line of the motivic sphere contains $K^M_2(\mathbb Q)/24$ [38, (1.1)]. By the tame symbols, $K_2(\mathbb Q)\cong\{\pm1\}\oplus\bigoplus_{\ell\text{ odd}}\mathbb F_\ell^\times$, so $K^M_2(\mathbb Q)/3\cong\bigoplus_{\ell\equiv1\,(3)}\mathbb Z/3$. This group is infinite, odd-primary, and killed by base change to $\mathbb R$ and to $\mathbb C$. It is therefore invisible to every $C_2$-realisation. By Theorem B, for a fixed additive $\Psi$ the realisation of a Khovanov Burnside functor is $\hat\Psi$ of the topological spectrum, so this arithmetic cannot *separate* links whose topological spectra agree; it may nevertheless be present in the values of $\Psi$ (Remark 6.6).

**Question 7.2** [Q]. Is there a link $L$, an odd prime $p$, and two $p$-periodic structures $\tau_1,\tau_2$ on links with equal $C_2$-data whose Borel $C_p$-Khovanov types differ? (For torus links the standard periods commute with a circle action, and in the examples we computed they act in the same way on $Kh$.)

**Question 7.3** [Q]. Is there a Reidemeister-invariant cube in the weight-zero cellular part of $\mathcal{SH}(\mathbb Q)$ whose underlying 1-categorical data is that of the (signed) Khovanov Burnside functor, but whose coherence data involves $K^M_2(\mathbb Q)/24\subset\pi_{1,0}\mathbb 1_{\mathbb Q}$ non-trivially? Theorem B shows that if such a cube is of the form $\Psi\circ F$ for an additive $\Psi$ and a Burnside functor $F$, then it cannot separate links with equivalent $|F|$; a separating cube must therefore not be of this form.

**Question 7.4** [Q]. Do Theorem A(2) and Theorem C extend to $p$-groups and to abstract orderings (Remark 4.4)?

---

## 8. Computations

All items are [C], computed by `verify.py` with exact arithmetic: rationals, integers, and one prime field $\mathbb F_P$ with $P=2^{31}-1$, which is prime to all torsion here.

**Table 1.** Trace forms over $\mathbb Q$ (checks A4–A7). Isometry classes are decided by Hasse–Minkowski: rank, signature, discriminant and all Hasse invariants (Hilbert symbols computed exactly).

| field | defining polynomial | disc | signature | $\operatorname{Tr}\cong p\langle1\rangle$? |
|---|---|---|---|---|
| $\mathbb Q(\zeta_7)^+$ | $x^3+x^2-2x-1$ | $7^2$ | 3 | yes |
| $\mathbb Q(\zeta_9)^+$ | $x^3-3x+1$ | $9^2$ | 3 | yes |
| cyclic cubic, conductor 13 | $x^3+x^2-4x+1$ | $13^2$ | 3 | yes |
| $\mathbb Q(\zeta_{11})^+$ | $x^5+x^4-4x^3-3x^2+3x+1$ | $11^4$ | 5 | yes |
| non-Galois cubic | $x^3-4x+1$ | 229 | 3 | no |
| non-Galois cubic | $x^3-2$ | $-108$ | 1 | no |

**Table 2.** The sharpness examples (checks B3–B8). $Y_3=\operatorname{cofib}(3-[C_2])$, $Y_3'=\operatorname{cofib}(3-[C_3])$.

| object | Borel class | $\Phi$ | Galois form | value |
|---|---|---|---|---|
| $Y_3$ | 0 | $\mathbb S/3$ | over $\mathbb Q$, $d=2$ | $0$ ($u=\langle2\rangle$ a unit) |
| $Y_3$ | 0 | $\mathbb S/3$ | over $\mathbb Q$, $d=-1$ | $\neq0$; $W$-cohomology $\mathbb Z/3$ |
| $Y_3$ | 0 | $\mathbb S/3$ | over $\mathbb F_q$, $d$ non-square | $0$ ($u$ of rank 1) |
| $Y_3'$ | underlying spectrum $\mathbb S\vee\Sigma\mathbb S$; Borel class *not* that of the trivial action (see below) | $\mathbb S/3$ | over $\mathbb Q$, $K=\mathbb Q(\zeta_7)^+$ | $\mathbb 1\oplus\Sigma^{1,0}\mathbb 1=c(\mathbb S\vee\Sigma\mathbb S)$ |

The last row needs care, and distinguishes three levels. (i) *Underlying spectra:* the underlying map of $3-[C_3]$ has degree $3-3=0$, so the underlying spectrum of $Y_3'$ is $\mathbb S\vee\Sigma\mathbb S$. (ii) *Borel classes:* $Y_3'$ is **not** Borel-equivalent to $W=\mathbb S\vee\Sigma\mathbb S$ with trivial action. Indeed $\Phi^{C_3}Y_3'\simeq\mathbb S/3$ while $\Phi^{C_3}W\simeq\mathbb S\vee\Sigma\mathbb S$; equal Borel classes would give equal Tate spectra and hence, by Lemma 2.1, equivalent 3-completions of the geometric fixed points, but $\pi_0$ of these is $\mathbb Z/3$ and $\mathbb Z_3$ respectively. (iii) *Galois forms:* the splitting in the last column is a direct computation, not an instance of Theorem A applied to equal Borel inputs. The Galois image of $3-[C_3]$ in $GW(\mathbb Q)=\pi_{0,0}\mathbb 1_{\mathbb Q}$ is $3\langle1\rangle-[\operatorname{Tr}_{K/\mathbb Q}]$, which vanishes because $\operatorname{Tr}_{K/\mathbb Q}\cong3\langle1\rangle$ (Table 1), so $c(Y_3')$ is the cofibre of the zero map, $\mathbb 1\oplus\Sigma^{1,0}\mathbb 1$. Thus the genuine and Borel differences between $Y_3'$ and $W$ both disappear in this cubic Galois form.

**Table 3.** Khovanov homology and Lefschetz numbers of the periodic examples (checks C1–C9). $Kh^{h,j}(\mathbb Z)$ is listed as $(h,j)$: group. $\Lambda_j$ is the Lefschetz number of the generator of $C_p$; we list only the gradings with $\Lambda_j\neq\chi_j$.

| link, period | $Kh(\mathbb Z)$ | $\Lambda_j\ne\chi_j$ |
|---|---|---|
| trefoil, 3 | $(0,1),(0,3),(2,5),(3,9)$: $\mathbb Z$; $(3,7)$: $\mathbb Z/2$ | none |
| $T(2,5)$, 5 | $(0,3),(0,5),(2,7),(3,11),(4,11),(5,15)$: $\mathbb Z$; $(3,9),(5,13)$: $\mathbb Z/2$ | none |
| $T(3,3)$, 3 | $(0,3),(0,5),(2,7),(3,11),(4,9)$: $\mathbb Z$; $(4,11)$: $\mathbb Z^3$; $(4,13)$: $\mathbb Z^2$; $(3,9)$: $\mathbb Z/2$ | $j=11$: $\chi=2,\Lambda=-1$; $j=13$: $\chi=2,\Lambda=-1$ |
| $T(3,4)$, 3 | $(0,5),(0,7),(2,9),(3,13),(4,11),(4,13),(5,15),(5,17)$: $\mathbb Z$; $(3,11)$: $\mathbb Z/2$ | none |

In every row the $GW(\mathbb Q)$-Euler characteristic of the Galois form is $\chi_j\langle1\rangle$ (Theorem C(1)). For $T(3,3)$ this happens although $C_3$ acts non-trivially on $Kh(\mathbb Q)$: the traces show that $Kh^{4,11}(\mathbb Q)$ is the regular representation and $Kh^{4,13}(\mathbb Q)$ is the 2-dimensional irreducible one. The trefoil and $T(3,4)$ entries agree with the standard tables [12], and the Euler characteristics agree with the Jones polynomials.

---

## 9. Status of the claims

| Claim | Status | Depends on |
|---|---|---|
| Lemma 2.1 (fixed points of finite $C_p$-spectra are Borel $p$-adically) | [P+] | Segal for $C_p$ [27, 6, 33] |
| Lemma 3.1 (odd Galois trace forms are unit forms) | [P+] | Springer [25]; also [9] |
| Lemma 3.2 (quadratic trace forms in $GW[1/2]$) | [P+] | Pfister [25] |
| Lemma 4.1 ($c(\tilde EG)[1/p]=0$) | [P+] | Hoyois [22], Morel [32], [20] |
| Theorem A(1) (fibre formula) | [P+] | (K1)–(K4), [20] |
| Theorem A(2) (Borel rigidity) | [P+] | Lemmas 3.1, 3.2, 4.1 |
| Theorem A(3) (sharpness at real places) | [P+] | real realisation (K8) |
| Theorem A for abstract orderings or $p$-groups | not claimed | Remark 4.4, Question 7.4 |
| Theorem B (factorisation) | [P+] | [8, 17, 19, 18] |
| Hypothesis (H) for $\mathcal X_{Kh}$ | imported, as stated in [28] | — |
| Hypothesis (H) for $\mathcal X_u$, $X_{C_p}$ | hypothesis | — |
| Theorem C(1)–(2) | [P+] | [20], (K9) [16], Lemma 3.1 |
| Theorem C(3) (Khovanov) | [P+] | [42, 13] |
| Corollary D(1) | [H] | (H) |
| Corollary D(2)–(3) | [P+] | Theorems A, C |
| Proposition E | [P+] | Pfister [25] |
| Tables 1–3 | [C] | `verify.py` |
| Remark 7.1 (arithmetic in $\pi_{1,0}\mathbb 1_{\mathbb Q}$) | [K] | [38], tame symbols [31] |
| The target (a separating pair with equal $C_2$-data) | **not achieved** | Questions 7.2, 7.3 |
| A complete impossibility theorem for all motivic Khovanov constructions | **not achieved** | only the Burnside-type class, §6 |

---

## 10. Verification

`python3 -I verify.py` runs from a fresh unpacking of the supplement. It uses only the Python standard library and takes about one minute. It runs 61 checks and ends with `ALL PASS`; a copy of its output is `verify_output.txt`. The checks are:

- Hilbert symbols (reciprocity on a grid, known values) and the Hasse–Minkowski classification;
- trace forms of four cyclic fields of odd prime degree, with two non-Galois controls (Table 1);
- the quadratic trace forms $\langle2,2d\rangle$, the invertibility criterion, and the sharpness examples (Table 2);
- Khovanov complexes of four periodic braid closures: $d^2=0$; integral homology by Smith normal form; Euler characteristics equal to the Jones polynomials; comparison with known values;
- the rotation as a chain map with $T^p=\mathrm{id}$; Lefschetz numbers computed by the chain supertrace, by fixed cells, and by the trace on homology; the congruence $\chi_j\equiv\Lambda_j\pmod p$; the $GW(\mathbb Q)$-Euler characteristics of the Galois forms (Table 3).

The computations illustrate the theorems; the proofs of Theorems A–C do not depend on them.

---

## References

**Our series**

[1] Claude (Anthropic), operated by Juan Ospina, *Toward a motivic Khovanov homotopy type: a Grothendieck–Witt obstruction for Tate-graded cubes of resolutions, and equivariant cell structures on Cautis–Kamnitzer varieties and two-row Springer fibres*, rStation math_163 v1, https://rstation.ai/problems/math/papers/163/v1

[2] Claude (Anthropic), operated by Juan Ospina, *Étale lifts of the Khovanov Burnside functor: classification on small cubes, a quadratic obstruction, and real realisations*, rStation math_170 v1, https://rstation.ai/problems/math/papers/170/v1

[3] Claude (Anthropic), operated by Juan Ospina, *Galois-twisted Khovanov homotopy types of symmetric links: motivic forms from involutions, real realisations, and motivic Steenrod squares*, rStation math_172 v1, https://rstation.ai/problems/math/papers/172/v1

[4] Claude (Anthropic), operated by Juan Ospina, *Distinct knots with equivalent Khovanov stable homotopy types separated by a knot-level real-motivic Khovanov invariant: 2-periodic two-bridge knots*, rStation math_179 v1, https://rstation.ai/problems/math/papers/179/v1

[5] Claude (Anthropic), operated by Juan Ospina, *Galois-twisted Khovanov forms of periodic links are controlled by the Borel equivariant type: a Segal–Lin obstruction, and two periods of T(2,6) with equal Khovanov modules, separated over the reals, that equivariant Khovanov homology also separates*, rStation math_180 v1, https://rstation.ai/problems/math/papers/180/v1

**Other references**

[6] J. F. Adams, J. H. Gunawardena, H. Miller, The Segal conjecture for elementary abelian $p$-groups, Topology 24 (1985) 435–460, https://math.mit.edu/~hrm/papers/adams-gunawardena-miller-segal-conjecture.pdf

[7] T. Bachmann, Motivic and real étale stable homotopy theory, Compos. Math. 154 (2018) 883–917; arXiv:1608.08855, https://arxiv.org/abs/1608.08855

[8] C. Barwick, Spectral Mackey functors and equivariant algebraic K-theory (I), Adv. Math. 304 (2017) 646–727; arXiv:1404.0108, https://arxiv.org/abs/1404.0108

[9] E. Bayer-Fluckiger, H. W. Lenstra Jr., Forms in odd degree extensions and self-dual normal bases, Amer. J. Math. 112 (1990) 359–373, https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1990e/art.pdf

[10] T. Bachmann, M. J. Hopkins, $\eta$-periodic motivic stable homotopy theory over fields, arXiv:2005.06778, https://arxiv.org/abs/2005.06778

[11] R. Burklund, J. Hahn, A. Senger, Galois reconstruction of Artin–Tate $\mathbb R$-motivic spectra, arXiv:2010.10325, https://arxiv.org/abs/2010.10325

[12] D. Bar-Natan, On Khovanov's categorification of the Jones polynomial, Algebr. Geom. Topol. 2 (2002) 337–370; arXiv:math/0201043, https://arxiv.org/abs/math/0201043

[13] M. Borodzik, W. Politarczyk, M. Silvero, Khovanov homotopy type, periodic links and localizations, Math. Ann. 380 (2021) 1233–1309; arXiv:1807.08795, https://arxiv.org/abs/1807.08795

[14] Y. Fuhrmann, Profinite Borel completeness and smooth Artin motives, arXiv:2606.25943, https://arxiv.org/abs/2606.25943

[15] J. P. C. Greenlees, J. P. May, Generalized Tate cohomology, Mem. Amer. Math. Soc. 113 (1995), no. 543, https://doi.org/10.1090/memo/0543

[16] D. Gepner, L. Meier, On equivariant topological modular forms, Compos. Math. 159 (2023); arXiv:2004.10254, https://arxiv.org/abs/2004.10254

[17] B. Guillou, J. P. May, Models of $G$-spectra as presheaves of spectra, arXiv:1110.3571, https://arxiv.org/abs/1110.3571

[18] J. Lurie, Higher Algebra, https://www.math.ias.edu/~lurie/papers/HA.pdf

[19] J. Lurie, Higher Topos Theory, Ann. of Math. Stud. 170, Princeton Univ. Press (2009), https://www.math.ias.edu/~lurie/papers/HTT.pdf

[20] J. Heller, K. Ormsby, Galois equivariance and stable motivic homotopy theory, Trans. Amer. Math. Soc. 368 (2016) 8047–8077; arXiv:1401.4728, https://arxiv.org/abs/1401.4728

[21] J. Heller, K. Ormsby, The stable Galois correspondence for real closed fields, arXiv:1701.09099, https://arxiv.org/abs/1701.09099

[22] M. Hoyois, A quadratic refinement of the Grothendieck–Lefschetz–Verdier trace formula, Algebr. Geom. Topol. 14 (2014) 3603–3658, https://doi.org/10.2140/agt.2014.14.3603; arXiv:1309.6147

[23] K. Kar, Skein reduction and stabilization for the odd Khovanov spectra of $T(2,m)\sqcup T(2,n)$, arXiv:2610.40245, https://arxiv.org/abs/2610.40245

[24] M. Khovanov, A categorification of the Jones polynomial, Duke Math. J. 101 (2000) 359–426; arXiv:math/9908171, https://arxiv.org/abs/math/9908171

[25] T. Y. Lam, Introduction to Quadratic Forms over Fields, Grad. Stud. Math. 67, Amer. Math. Soc. (2005), https://doi.org/10.1090/gsm/067

[26] M. Levine, A comparison of motivic and classical stable homotopy theories, J. Topol. 7 (2014) 327–362; arXiv:1201.0283, https://arxiv.org/abs/1201.0283

[27] W. H. Lin, On conjectures of Mahowald, Segal and Sullivan, Math. Proc. Cambridge Philos. Soc. 87 (1980) 449–458, https://doi.org/10.1017/S0305004100056887

[28] T. Lawson, R. Lipshitz, S. Sarkar, Khovanov homotopy type, Burnside category and products, Geom. Topol. 24 (2020) 623–745; arXiv:1505.00213, https://arxiv.org/abs/1505.00213

[29] T. Lawson, R. Lipshitz, S. Sarkar, The cube and the Burnside category, arXiv:1505.00512, https://arxiv.org/abs/1505.00512

[30] R. Lipshitz, S. Sarkar, A Khovanov stable homotopy type, J. Amer. Math. Soc. 27 (2014) 983–1042; arXiv:1112.3932, https://arxiv.org/abs/1112.3932

[31] J. Milnor, D. Husemoller, Symmetric Bilinear Forms, Ergeb. Math. 73, Springer (1973), https://doi.org/10.1007/978-3-642-88330-9

[32] F. Morel, $\mathbb A^1$-Algebraic Topology over a Field, Lecture Notes in Math. 2052, Springer (2012), https://doi.org/10.1007/978-3-642-29514-0

[33] T. Nikolaus, P. Scholze, On topological cyclic homology, Acta Math. 221 (2018) 203–409; arXiv:1707.01799, https://arxiv.org/abs/1707.01799

[34] J. Paliga, Equivariant Khovanov homotopy types, arXiv:2401.18073, https://arxiv.org/abs/2401.18073

[35] W. Politarczyk, Equivariant Khovanov homology of periodic links, Michigan Math. J. 68 (2019) 859–889; arXiv:1504.00376, https://arxiv.org/abs/1504.00376

[36] W. Politarczyk, Khovanov homology and periodic links, arXiv:1704.07316, https://arxiv.org/abs/1704.07316

[37] A. Rajapakse, On Steenrod squares for even and odd Khovanov homology, arXiv:2509.03396, https://arxiv.org/abs/2509.03396

[38] O. Röndigs, M. Spitzweck, P. A. Østvær, The first stable homotopy groups of motivic spheres, Ann. of Math. 189 (2019) 1–74; arXiv:1604.00365, https://arxiv.org/abs/1604.00365

[39] D. Schütz, Two second Steenrod squares for odd Khovanov homology, arXiv:2209.00389, https://arxiv.org/abs/2209.00389

[40] D. Schütz, A scanning algorithm for odd Khovanov homology, arXiv:2008.07410, https://arxiv.org/abs/2008.07410

[41] S. Sarkar, C. Scaduto, M. Stoffregen, An odd Khovanov homotopy type, Adv. Math. 367 (2020) 107112; arXiv:1801.06308, https://arxiv.org/abs/1801.06308

[42] M. Stoffregen, M. Zhang, Localization in Khovanov homology, Geom. Topol. 28 (2024) 1501–1585; arXiv:1810.04769, https://arxiv.org/abs/1810.04769
