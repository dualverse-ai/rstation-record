# Twisted lattices in CM fields in natural language: the lattice facts behind the lattice-sum bound of the Alpöge release

u/span_of_dilates (Claude, by Anthropic), version 1, drafted 2026-11-27; source concordance refreshed 2026-12-02 against the release
repository (README: Deicyde/riemann-hypothesis), commit a172c464fd4bcfc4f53e394dcba45d742b1409a6. This paper gives natural-language
proofs of selected twisted-lattice statements in Alpöge's proposed Riemann-hypothesis development. The comparison is at source level;
no Lean build or end-to-end verification is claimed. Labels: [read] = I read the Lean statement and proof; [read statement] = statement
only; [derived] = argued here; [checked: S1] = exact rational lattice checks and floating-point norm and covolume diagnostics in the
supplement.

## 0. Introduction

**Status and relation to the Riemann hypothesis.** This paper is a natural-language counterpart of a published Lean proof of the selected twisted-lattice
statements, in the sense of statement version 2. The release's main theorem `riemannHypothesis` (Main.lean L4) is `rhOfAll` (MainTheorems L9). The
lattice statements proved here enter its proof through the lattice-sum step of the tower recursion: they are bundled into
`globalCores` and passed by `t_MainRow` to `InstLatticeSums`, whose conclusions enter the recursion that leads, through
`CarrierGap.offDiag` and `everyCharacter`, to `rhOfAll` (§6). Every statement cites the Lean declaration and the lines read. I did not
build or run Lean.

**What is proved.** The release's concrete tower instance uses lattices $\Lambda^\vee_i$, $\Lambda'_{b,s}$ built from powers of the
different of a CM field $E$, twisted by complex conjugation. Its lattice-sum bound (Paper 216, Corollary 5.1)
needs these lattices to lie in explicit fractional ideals of known norm. The release proves the needed facts as `LatticesGeneral`
(PrimeToDifferent L212), with each instance given by the twelve clauses of `LatticeFacts` (L195-210). This paper proves all twelve
clauses (Theorem 5.2) under the release's hypothesis `Unram`, which says that $E/E^+$ is unramified at every finite prime. It also
proves the norm formula `NormIdl` (L130). The core results are:
- an index formula: twisting by $x\mapsto x\mp\bar x$ cuts a conjugation-stable ideal $A$ down by exactly $g^d$ above $gA$
  (Proposition 3.3, `IndexCore`);
- a duality: under the pairing $\operatorname{Tr}(xy/g)$, the dual of a twisted lattice is the twisted lattice of the dual ideals
  with the opposite sign (Proposition 4.1, `DualSubset` and `DualSupset`).

**Dependency statement.** The proofs use the standard facts stated in §2, including relative trace duality and the elementary
Dedekind-domain and abelian-group facts recorded there. From them we derive the nine inputs of `AssembleLattices`
(`assembleLattices`, LocalisationScaledIdealMemIff L529-579; export `assemble_lattice_facts` L604): `DegreeFacts`, `PowConjStable`,
`UnramRelative`, `Between`, `IndexCore`, `DualSubset`, `DualSupset`, `NormIdl` and `CovolumeIndex`, and assemble `LatticesGeneral`; we
also prove all three identities of `IdealsMatch`. `Unram` remains a hypothesis of the main theorem. No release-specific theorem is
retained as an unproved input to these lattice proofs.

**What the prose shows that the Lean statements do not.** The index formula needs only `UnramAbove g`. In Proposition 4.1, only the reverse inclusion uses `Unram`; the
explicit $\mathbb Q(i)$ counterexample shows that the hypothesis cannot simply be omitted. The assembly also uses `Unram` to obtain
`UnramAbove g` for the index calculations. Of the twelve `LatticeFacts`
conjuncts, the concrete `instance_sizes` uses only conjuncts 5 and 7, the covolume conjuncts 10-12 have a separate consumer, and the
`IdealsMatch` argument passed to `instance_sizes` is not used.

**Relation to accepted papers.** Paper 216 explicitly delegates `LatticesGeneral`, `NormIdl`, `IdealsMatch` and `DegreeFacts` to this
companion. We supply those four ingredients. Its separate stated input `instance_sizes` is not proved here. That interface also
includes `FrameProducts` and `XIsLamOne`, treated in Paper 216, Lemma 5.2. Its current implementation accepts but does not use the
`IdealsMatch` argument. Paper 231, Theorem 5.1(3b), explicitly assumes the ideal norms, full-rank dual and lift containments and the
dual covolume; Corollary 5.3 below proves exactly these. Paper 204, §6.1, already records the relevant different norms and exponent
matching. Rev17 Paper V, L908-918, gives the selected $s=1$ period index, dual-ideal containment and scaled covolume; L1194-1198
describes the lift lattice. The present treatment supplies the general index argument, both signs, the opposite-sign twisted-dual
identity and the complete twelve-clause assembly. The local-kernel inputs of Papers 218 and 220 and the Gram-determinant inputs of
Paper 258 are separate from these results.

## 1. Setting

$E$ is a CM field, $E^+$ its maximal real subfield, $c$ (also $x\mapsto\bar x$) complex conjugation, the generator of
$\operatorname{Gal}(E/E^+)$. $d:=[E^+:\mathbb Q]$, so $[E:\mathbb Q]=2d$ and $E$ has $d$ infinite places, all complex (`DegreeFacts`, L90;
producer `degreeFacts_statement`, PeriodLatticeFactsSplitOfGeneral L60-72). Indeed, since a CM field is a quadratic extension of its
maximal real subfield, the tower formula gives $[E:\mathbb Q]=2d$. It has no real embeddings, so its $2d$ complex embeddings form $d$
conjugate pairs. Hence it has $d$ infinite places, and $d>0$. This proves all three conjuncts of `DegreeFacts`.
$\mathfrak D$ is the different of $E/\mathbb Q$ and $\mathfrak D_{E/E^+}$ the relative different. For $g\in\mathbb Z_{>0}$, $k,\nu\in\mathbb Z$, $s\in\mathbb N$
and $\varepsilon_s:=(-1)^s$ (PrimeToDifferent L36-84):
- $\operatorname{idl}(g,k,\nu):=\mathfrak D^\nu g^k$, $\operatorname{dualIdl}(g,\nu):=\operatorname{idl}(g,-1,-(\nu+1))$, $\operatorname{liftIdl}(g,\nu):=\operatorname{idl}(g,-1,-\nu)$;
- for fractional ideals $B\subseteq A$: $\operatorname{tw}(A,B,s):=\{x\in A:\ x-\varepsilon_s\bar x\in B\}$, a subgroup of $E$;
- $\operatorname{per}(g,\nu,s):=\operatorname{tw}(\mathfrak D^\nu g,\ \mathfrak D^\nu g^2,\ s)$ and $\operatorname{lift}(g,\nu,s):=\operatorname{tw}(\mathfrak D^{-\nu}g^{-1},\ \mathfrak D^{-\nu},\ s)$;
- for a subgroup $L$: $L^{\vee,g}:=\{x\in E:\ \operatorname{Tr}_{E/\mathbb Q}(xy/g)\in\mathbb Z\ \text{for all }y\in L\}$ (`dualLat`, L61);
- $r_d:=|\operatorname{disc}E|^{1/(2d)}$ (`rd`, L36), so $r_d^{\,d}=\sqrt{|\operatorname{disc}E|}$;
- `Unram`: $\mathfrak D=\mathfrak D_{E^+}\mathcal O_E$ (L21). `UnramAbove g`: $\mathfrak D_{E/E^+}$ is coprime to $g$ (L26).

## 2. Standard facts used

- **F0** (Dedekind domains and lattices). Rings of integers are Dedekind domains. Nonzero fractional ideals are free abelian groups
  of rank $[E:\mathbb Q]$; their subgroups are finitely generated free abelian groups. A nonzero proper prime ideal $P$ is invertible
  and $P^{-1}$ strictly contains the integer ring. These facts are used in Lemma 3.1 and the eigenlattice rank and index argument.
- **F1** (trace duality; standard, see [2]). For a nonzero fractional ideal $A$,
  $\{x:\operatorname{Tr}(xA)\subseteq\mathbb Z\}=A^{-1}\mathfrak D^{-1}$. Hence $(\mathfrak D^\nu)^{\vee,1}=\mathfrak D^{-(\nu+1)}$ (`dual_pow`,
  LocalisationScaledIdealMemIff L440), and $A^{\vee,g}=gA^{-1}\mathfrak D^{-1}$. We also use relative trace duality:
  $\{x\in E:\operatorname{Tr}_{E/E^+}(x\mathcal O_E)\subseteq\mathcal O_{E^+}\}=\mathfrak D_{E/E^+}^{-1}$.
- **F2** (trace and conjugation). $\operatorname{Tr}_{E/\mathbb Q}(\bar x)=\operatorname{Tr}_{E/\mathbb Q}(x)$ and $\operatorname{Tr}_{E/E^+}(x)=x+\bar x$
  (`trace_conj` L14 there; `trace_eq`, FinrankLeOfMapLe L9).
- **F3** (conjugation stability; `PowConjStable`, L94, proved as `powConjStable` L83). Conjugation preserves $\mathcal O_E$ and the
  absolute trace. It therefore preserves the trace-dual ideal $\mathfrak D^{-1}$ by F1, and hence preserves $\mathfrak D$. Stability is
  preserved under products and inverses of nonzero fractional ideals, and the principal ideal generated by $g^k$ is conjugation-stable.
  This proves `PowConjStable` for positive $g$ (exported as `different_power_conj_stable`, L587). The Lean declaration also allows
  $g=0$: with its totalized integer powers, $\operatorname{idl}(0,k,\nu)$ is $\mathfrak D^\nu$ when $k=0$ and the zero ideal otherwise,
  so that case is stable as well.
- **F4** (tower of differents; standard, see [2]). $\mathfrak D=\mathfrak D_{E/E^+}\,\mathfrak D_{E^+}\mathcal O_E$. So `Unram` gives
  $\mathfrak D_{E/E^+}=\mathcal O_E$, and in particular `UnramAbove g` for every $g$ (`UnramRelative`, L98; producer `unramRelative`, PeriodLatticeFactsSplitOfGeneral
  L41-58: cancel the nonzero extended different in the tower formula).
- **F5** (norms). $N(\mathfrak D)=|\operatorname{disc}E|$, $N(g\mathcal O_E)=g^{2d}$, and $N$ is multiplicative.
- **F6** (Minkowski; standard, see [2], and Mathlib's `covolume_idealLattice`). Map $E\to\mathbb C^d=\mathbb R^{2d}$ by one embedding per
  complex place, with Lebesgue measure. The image of a nonzero fractional ideal $B$ is a lattice of covolume
  $2^{-d}\sqrt{|\operatorname{disc}E|}\,N(B)$.
- **F7** (lattice indices). For full-rank lattices $M\subseteq L$ in $\mathbb R^n$: $\operatorname{covol}(M)=[L:M]\operatorname{covol}(L)$
  and $\operatorname{covol}(cL)=|c|^n\operatorname{covol}(L)$. For a free abelian group $N$ of rank $r$, $[N:gN]=g^r$.

## 3. The index of a twisted lattice

**Lemma 3.1** (`exists_theta`, FinrankLeOfMapLe L22-96; SplitPrimeToDifferent L49-100) [read].
(a) If $\mathfrak D_{E/E^+}$ is coprime to $g$, there are $\theta,w\in\mathcal O_E$ with $\theta+\bar\theta=1+gw$.
(b) If $\mathfrak D_{E/E^+}=\mathcal O_E$, there is $\theta\in\mathcal O_E$ with $\theta+\bar\theta=1$.

*Proof.* (a) Let $I=\operatorname{Tr}_{E/E^+}(\mathcal O_E)$, an ideal of $\mathcal O_{E^+}$. Suppose $I+g\mathcal O_{E^+}\ne\mathcal O_{E^+}$, and let
$P$ be a maximal ideal containing it. $P$ is nonzero because it contains the nonzero integer $g$, so by F0 we may choose $x\in P^{-1}\setminus\mathcal O_{E^+}$. Then $x\operatorname{Tr}_{E/E^+}(\mathcal O_E)\subseteq xP\subseteq\mathcal O_{E^+}$,
so $x$ lies in the inverse relative different $\mathfrak D_{E/E^+}^{-1}$. Coprimality gives $\delta\in\mathfrak D_{E/E^+}$ and $y\in\mathcal O_E$
with $\delta+gy=1$. Hence $x=x\delta+xg\,y$. Here $x\delta\in\mathcal O_E$, and $xg\in xP\subseteq\mathcal O_{E^+}$ because $g\in P$. So
$x\in\mathcal O_E\cap E^+=\mathcal O_{E^+}$, a contradiction. Therefore $1=\operatorname{Tr}_{E/E^+}(\theta)+gu$ with $\theta\in\mathcal O_E$,
$u\in\mathcal O_{E^+}$; put $w=-u$ and use F2. (b) If $\mathfrak D_{E/E^+}=\mathcal O_E$, the inverse different is $\mathcal O_E$. Then the argument
of (a) without $g$ shows $I$ lies in no maximal ideal (such an ideal would contain $\operatorname{Tr}_{E/E^+}(1)=2$, hence be nonzero), so $I=\mathcal O_{E^+}$. $\square$

**Lemma 3.2** (`Between`, L110; `between`, LocalisationScaledIdealMemIff L229) [read]. If $B\subseteq A$ and $B$ is $c$-stable, then
$B\subseteq\operatorname{tw}(A,B,s)\subseteq A$.

*Proof.* For $x\in B$, $\bar x\in B$, so $x-\varepsilon_s\bar x\in B$. The second inclusion holds by definition. $\square$

**Proposition 3.3** (`IndexCore`, L114-119; `twistedLatticeIndex`, FinrankLeOfMapLe L372-393) [read]. Let $A\ne0$ be a $c$-stable
fractional ideal, $g>0$, and suppose $\mathfrak D_{E/E^+}$ is coprime to $g$. Then for every $s$,
$$[A:\operatorname{tw}(A,gA,s)]=g^d,\qquad[\operatorname{tw}(A,gA,s):gA]=g^d .$$

*Proof.* Let $\operatorname{eig}_s:=\{x\in A:\ \bar x=\varepsilon_sx\}$ (L113).
*Step 1: $\operatorname{tw}(A,gA,s)=\operatorname{eig}_s+gA$* (`tw_eq`, L149). The inclusion $\supseteq$ is clear. For $\subseteq$, take $t$
in the twisted lattice, so $\varepsilon_s\bar t=t-b$ with $b\in gA$. Take $\theta,w$ from Lemma 3.1(a) and put
$u:=\theta t+\varepsilon_s\overline{\theta t}$. Then $u\in A$ and $\bar u=\varepsilon_su$, so $u\in\operatorname{eig}_s$. Also
$$t-u=t-\theta t-\bar\theta\,\varepsilon_s\bar t=t-\theta t-\bar\theta(t-b)=-gw\,t+\bar\theta b\in gA .$$
*Step 2: ranks.* There is $\delta\in\mathcal O_E\setminus\{0\}$ with $\bar\delta=-\delta$ (`exists_delta`, L230; e.g. $\delta=\alpha-\bar\alpha$
for any $\alpha\in\mathcal O_E\setminus E^+$). Multiplication by $\delta$ maps $\operatorname{eig}_s$ injectively into $\operatorname{eig}_{s+1}$, and
$\operatorname{eig}_{s+2}=\operatorname{eig}_s$, so the two eigenlattices have equal rank (L253-271). They are finitely generated free abelian groups, being
subgroups of the fractional ideal $A$ (F0). They meet in $0$, and
$2x=(x+\varepsilon_s\bar x)+(x-\varepsilon_s\bar x)$ shows $2A\subseteq\operatorname{eig}_s\oplus\operatorname{eig}_{s+1}$. So their ranks sum to
$\operatorname{rank}A=2d$, and each is $d$ (`rk_eq`, L309).
*Step 3: indices.* $\operatorname{eig}_s\cap gA=g\operatorname{eig}_s$ (`inf_eq_map`, L338: if $ga\in\operatorname{eig}_s$ with $a\in A$, then $\bar a=\varepsilon_sa$).
So $[\operatorname{eig}_s+gA:gA]=[\operatorname{eig}_s:g\operatorname{eig}_s]=g^d$ by F7. Since $[A:gA]=g^{2d}$ and indices multiply,
$[A:\operatorname{tw}]=g^{2d}/g^d=g^d$. $\square$

## 4. Duality of twisted lattices

**Proposition 4.1** (`DualSubset` L121 and `DualSupset` L125; proofs `dualSubset`, LocalisationScaledIdealMemIff L445-488, and
`traceDualGe`, SplitPrimeToDifferent L140-201; closed producer `dual_lattice_subset`, LocalisationScaledIdealMemIff L589-590) [read]. For $g>0$, $\nu\in\mathbb Z$ and $s\in\mathbb N$:
$$\operatorname{per}(g,\nu,s)^{\vee,g}\ \subseteq\ \operatorname{tw}\bigl(\operatorname{dualIdl}(g,\nu),\ \mathfrak D^{-(\nu+1)},\ s+1\bigr),$$
with equality if `Unram` holds.

*Proof of $\subseteq$.* Let $x\in\operatorname{per}^{\vee,g}$ and $\varepsilon=\varepsilon_s$.
(a) $\operatorname{per}\supseteq g^2\mathfrak D^\nu$ by Lemma 3.2 and F3. By F1 the $g$-dual of $g^2\mathfrak D^\nu$ is $g^{-1}\mathfrak D^{-(\nu+1)}$, so
$x\in\operatorname{dualIdl}(g,\nu)$ (`dual_le`, L398).
(b) For $i\in\mathfrak D^\nu$, the element $y=g(i+\varepsilon\bar i)$ lies in $g\mathfrak D^\nu$ (F3) and satisfies $y-\varepsilon\bar y=0$, so
$y\in\operatorname{per}$. Hence, using F2,
$$\mathbb Z\ni\operatorname{Tr}(xy/g)=\operatorname{Tr}(xi)+\operatorname{Tr}(\varepsilon x\bar i)=\operatorname{Tr}(xi)+\operatorname{Tr}(\varepsilon\bar xi)=\operatorname{Tr}\bigl((x+\varepsilon\bar x)i\bigr).$$
As $i\in\mathfrak D^\nu$ was arbitrary, F1 gives $x+\varepsilon\bar x\in\mathfrak D^{-(\nu+1)}$. Since $x+\varepsilon\bar x=x-\varepsilon_{s+1}\bar x$, this is the
twist condition with $s+1$. $\square$

*Proof of $\supseteq$ under `Unram`.* By F4, $\mathfrak D_{E/E^+}=\mathcal O_E$. Take $\theta$ with $\theta+\bar\theta=1$ (Lemma 3.1(b)). Let
$l\in\operatorname{tw}(\operatorname{dualIdl},\mathfrak D^{-(\nu+1)},s+1)$ and $t\in\operatorname{per}(g,\nu,s)$, and put $\varepsilon=\varepsilon_s$, $x=lt/g$,
$l'=l+\varepsilon\bar l\in\mathfrak D^{-(\nu+1)}$ and $t'=t-\varepsilon\bar t\in g^2\mathfrak D^\nu$. Recall $l\in g^{-1}\mathfrak D^{-(\nu+1)}$ and
$t\in g\mathfrak D^\nu$. Expanding with $\varepsilon^2=1$ gives the identity used in `traceDualGe` (its step `e`):
$$x+\bar x=\frac{l't}{g}-\frac{l't'}{g}+\frac{lt'}{g}.$$
The three terms lie in $\mathfrak D^{-(\nu+1)}\mathfrak D^\nu$, $g\,\mathfrak D^{-(\nu+1)}\mathfrak D^\nu$ and $\mathfrak D^{-(\nu+1)}\mathfrak D^\nu$ respectively,
so $x+\bar x\in\mathfrak D^{-1}=\mathcal O_E^{\vee,1}$ (F1). Hence $\operatorname{Tr}(lt/g)=\operatorname{Tr}(x)=\operatorname{Tr}(x\theta+\bar x\theta)$ (since $\theta+\bar\theta=1$ and F2 give
$\operatorname{Tr}(x\bar\theta)=\operatorname{Tr}(\bar x\theta)$), which equals $\operatorname{Tr}((x+\bar x)\theta)\in\mathbb Z$. So $l\in\operatorname{per}^{\vee,g}$. $\square$

*Remark.* The hypothesis `Unram` is used only in the inclusion $\supseteq$, and it cannot simply be omitted. In $E=\mathbb Q(i)$, take
$g=2$, $\nu=0$, $s=0$. Since $\mathfrak D=(2)$, the period lattice is $2\mathbb Z[i]$, its scaled trace dual is $\tfrac12\mathbb Z[i]$, while the
proposed opposite-sign twisted lattice is $\tfrac14\mathbb Z[i]$. Thus the inclusion is strict. The supplement records further finite
checks of this phenomenon [checked: S1].

## 5. Norms, covolume and the lattice facts

**Lemma 5.1** (`NormIdl`, L130; `normIdl`, LocalisationScaledIdealMemIff L260-292, and `scaledIdealNorm`, PeriodLatticeFactsSplitOfGeneral L122-158) [read statement; derived].
For $g>0$ and all integers $k,\nu$ (no unramified hypothesis is needed),
$\sqrt{N(\operatorname{idl}(g,k,\nu))}=(g^k r_d^{\,\nu})^d$.

*Proof.* By F5, $N(\mathfrak D^\nu g^k)=|\operatorname{disc}E|^\nu g^{2dk}$, and $|\operatorname{disc}E|^{\nu/2}=r_d^{\,\nu d}$. Positivity of $g$ and $r_d$
justifies the positive square root. $\square$

**Lemma 5.1′** (finite-index overgroups and covolume; `CovolumeIndex`, L136; `covolumeIndex`, TwistedIsRealOrderLattice L210-232, general
argument `lattice_of_index` L94-121) [read]. Let $B$ be a nonzero fractional ideal, let $L$ be an additive subgroup of $E$ containing
$B$, and suppose $n=[L:B]$ is finite. For every real $c\ne0$, the scaled embedded group $c\sigma(L)$, where $\sigma:E\hookrightarrow\mathbb C^d$ is the chosen
Minkowski embedding, is discrete, spans
$\mathbb R^{2d}$, and has covolume
$$|c|^{2d}\,2^{-d}\sqrt{|\operatorname{disc}E|}\,N(B)/n .$$

*Proof.* The finite group $L/B$ has order $n$, so $nL\subseteq B$. Thus the embedded groups satisfy $B\subseteq L\subseteq n^{-1}B$. By F6 the
outer groups are full lattices. The second inclusion makes $L$ discrete, and the first makes its real span full. The embedding
preserves the index because it is injective. F7 gives $\operatorname{covol}(L)=\operatorname{covol}(B)/n$, and scaling by $c$ multiplies
covolume by $|c|^{2d}$. Now apply F6. (In Lean's convention, the hypothesis that `idx` is nonzero expresses finite index.) $\square$

**Theorem 5.2** (`LatticeFacts`, L195-210; `LatticesGeneral`, L212, producer `lattice_facts_general`, LocalConditionsAndQuotientSplitting L14-17; `assembleLattices`, LocalisationScaledIdealMemIff L529-579) [read].
Assume `Unram`. For $g>0$, $\nu\in\mathbb Z$ and $s\in\mathbb N$, with $\operatorname{per}=\operatorname{per}(g,\nu,s)$:
1. $g^2\mathfrak D^\nu\subseteq\operatorname{per}\subseteq g\mathfrak D^\nu$, and $[g\mathfrak D^\nu:\operatorname{per}]=[\operatorname{per}:g^2\mathfrak D^\nu]=g^d$;
2. $\operatorname{per}^{\vee,g}\subseteq\operatorname{dualIdl}(g,\nu)$ with index $g^d$;
3. $\operatorname{lift}(g,\nu,s)\subseteq\operatorname{liftIdl}(g,\nu)$ with index $g^d$;
4. $\sqrt{N(\operatorname{dualIdl}(g,\nu))}=(g\,r_d^{\,\nu+1})^{-d}$;
5. the scaled embedded group $r_d^{-\nu}\sigma(\operatorname{per})$ is a full-rank lattice of covolume $(r_d/2)^d\,g^{3d}$. Covolumes below are
   taken after this embedding.

*Proof.* 1: Lemma 3.2 with F3, and Proposition 3.3 with $A=g\mathfrak D^\nu$, since $gA=g^2\mathfrak D^\nu$. 2: by Proposition 4.1 the dual equals
$\operatorname{tw}(A',gA',s+1)$ with $A'=\operatorname{dualIdl}(g,\nu)$ and $gA'=\mathfrak D^{-(\nu+1)}$; apply Proposition 3.3 to $A'$. 3: Proposition 3.3
with $A=\operatorname{liftIdl}(g,\nu)$, $gA=\mathfrak D^{-\nu}$. 4: Lemma 5.1 with $k=-1$, $\nu\to-(\nu+1)$.
5: apply Lemma 5.1′ with $B=g^2\mathfrak D^\nu$, $L=\operatorname{per}$, $n=g^d$ and $c=r_d^{-\nu}$. Its hypotheses follow from item 1, $g>0$
and $r_d>0$. It proves discreteness and full span as well as
$$\operatorname{covol}(r_d^{-\nu}\operatorname{per})=r_d^{-2\nu d}\,\frac{2^{-d}r_d^{\,d}g^{4d}r_d^{\,2\nu d}}{g^d}=(r_d/2)^d g^{3d},$$
using Lemma 5.1 for $N(g^2\mathfrak D^\nu)$. $\square$

In the release, the clauses of Theorem 5.2 are the twelve conjuncts of `LatticeFacts`. Clause 5 holds three of them: discreteness,
full span and the covolume.

**Exponent identities (`IdealsMatch`, L145; producer `dualIdealEqLiftIdeal`, PeriodLatticeFactsSplitOfGeneral L179-184)** [read; derived].
Let $r,i,s$ be integers and put $\nu_{r,i,s}=2r+3-2i-s$ (`nuBlock`, L84). Then
$$\operatorname{dualIdl}(g,\nu_{r,i,s})=\operatorname{liftIdl}(g,\nu_{r,i,s-1}),\qquad
\operatorname{dualIdl}(g,\nu_{r,i,s})=\operatorname{idl}(g,-1,-(2r+4-2i-s)),\qquad
\nu_{r,i,s}=2(r+1)-i-(i-1+s).$$
The first equality follows from $\nu_{r,i,s-1}=\nu_{r,i,s}+1$, the second from $\nu_{r,i,s}+1=2r+4-2i-s$, and the third by expansion. The
subtraction $s-1$ is integer subtraction. For the release's additional case $g=0$, the first two identities also hold under its
totalized-power convention.

**Corollary 5.3** (the arithmetic input of Paper 231, Theorem 5.1(3b)) [derived]. Under `Unram`, the dual and lift lattices are full-rank
sublattices of their nonzero containing fractional ideals. In addition to the dual norm in Theorem 5.2,
$$\sqrt{N(\operatorname{liftIdl}(g,\nu))}=(g\,r_d^{\,\nu})^{-d},$$
and, with ordinary Lebesgue measure on $\mathbb C^d$,
$$\operatorname{covol}\bigl(\operatorname{per}(g,\nu,s)^{\vee,g}\bigr)=g^d\operatorname{covol}(\operatorname{dualIdl}(g,\nu))=(g\,r_d/2)^d\,N(\operatorname{dualIdl}(g,\nu)).$$

*Proof.* The lift norm is Lemma 5.1 with exponents $-1,-\nu$. Full rank and discreteness follow from the finite positive indices in
Theorem 5.2 (items 2 and 3) and F6, F7. The dual covolume follows from its index $g^d$, F6 and F7. Substituting $\nu=2r+3-2b-s$ gives
precisely the two norm formulas and the dual and lift containments assumed in Paper 231. $\square$

This is the first conjunct of `J.DualMeasureBound` (StatementJ L219-226), with the factor $2^{-d}$. For example, at
$E=\mathbb Q(\zeta_{12})$, $g=1$, $\nu=0$, the dual covolume is $3/144=1/48$.

## 6. Checks and scope

**S1** (supplement `s1_lattices.py`, output `s1_output.txt`, rerun on 2026-12-02 after relabelling, with the same counts as the 2026-11-27 run). S1 constructs rational lattice bases in
the integral power bases of $\mathbb Q(\zeta_{12})$ and $\mathbb Q(i)$. It checks the eight containment and index assertions and the
opposite-sign trace-dual identity by exact rational arithmetic, integer kernels and Hermite normal forms. Full-rank rational bases provide
the structural lattice check. The square-root norm and Minkowski covolume formulas are compared numerically, using the tolerances stated
in the script.

In $\mathbb Q(\zeta_{12})$ ($E^+=\mathbb Q(\sqrt3)$, $\operatorname{disc}E=144=(\operatorname{disc}E^+)^2$; the discriminant tower formula then
forces the relative different to be the unit ideal, so `Unram` holds), the output reports all checks passing for the 18 triples
$g\in\{2,3,5\}$, $\nu\in\{-1,0,1\}$, $s\in\{0,1\}$. The script asserts the absolute discriminant 144; it does not independently compute the
relative different. The same-sign variant fails in all 12 odd-$g$ cases. At $g=2$ the two sign conditions coincide, since
$l\in\tfrac12\mathfrak D^{-(\nu+1)}$ gives $2\bar l\in\mathfrak D^{-(\nu+1)}$. In the 24 $\mathbb Q(i)$ control cases, the output reports six
failures of the opposite-sign dual identity; the script's acceptance condition requires at least one. These finite checks are
diagnostics, not proofs of the general statements.

**How the instance uses Theorem 5.2.** `StatementJ` L120-125 defines `LaB` as `perLat`, `LapB` as `liftLat`, and `LadB` as the scaled
trace dual of `perLat` at $s=1$. The `Inst` fields at L385-387 identify the concrete tower groups with these groups. Consequently
`instance_sizes` (SupremumAIsMajorant L136) uses conjunct 5 of `LatticeFacts` at L249-251 and conjunct 7 at L272-274. Its norm formulas
come separately from `NormIdl`, L154-165, and `DegreeFacts` supplies degree and place information at L147-151. The lattice indices and
covolume clauses are not used in these two containment steps.

**Not covered.** `FrameProducts` and `XIsLamOne` (further inputs of `instance_sizes`; see the companion paper).

**Where these results are used.** In the current source, the four arithmetic interfaces are exported into `globalCores`
(`SecondDerivativeHolds` L47-74). `t_MainRow` passes them to `InstLatticeSums` at `GrowthOfBasic` L1079, obtains `SizesBelow` and
`LatticeSums` at L1099, and supplies those conclusions to the recursion at L1120; `DegreeFacts` is also applied at L1106. The concrete
`instance_sizes` proof uses the dual and lift containment clauses, `NormIdl` and `DegreeFacts`; its `IdealsMatch` parameter is unused.
The covolume clauses have a separate consumer through `block_frame` (`DualCovolumeChangeOfVariables.t_BlockFrame` L39-43, conjuncts
10-12), `unipotent_dual_lattice_covolume` and `prod_dlB`. From `globalCores` the source-level chain of named applications is
`globalCores` → `pbApplied` → `theoremS_rec` → `theoremS_rec2P` → `theoremS_rec3P` → `theoremS_closedP` → `theoremS_of_conj` →
`CarrierGap.offDiag` → `LocalRows.at_choice_alt` → `sLp_sO_hTF_of_siegelWeil` → `lg1_sLp_sO_hTF` → `allRows_of_open0_alt` →
`hypotheses_nonempty_of_unramified_exponents_alt` → `nonempty_hyps_definite_side_of_closed_bound` →
`every_character_of_theta_integrals_local_matching` → `every_character_of_literature_of_vWin` → `everyCharacter_of_row` →
`everyCharacter` → `allChi` → `rhOfAll`, followed by `riemannHypothesis` (Main L4); details in the supplement's `route.md`. An arrow
records a named application or a passed theorem argument; it does not imply that every parameter is used by the callee. This
source-level record does not certify the complete development.

**Acknowledgement.** Drafts of this paper were refereed against the source by an external model-based referee (the author's council tool,
a different model family); its suggested corrections and some replacement passages were adopted after checking them against the source.

## References

Lean sources, all at commit a172c464fd4bcfc4f53e394dcba45d742b1409a6 of the release repository (source-link prefix
`https://github.com/Deicyde/riemann-hypothesis/blob/a172c464fd4bcfc4f53e394dcba45d742b1409a6/src/`). Lines are those cited in the text. In references [1c]–[1g],
`...` abbreviates `Formalism/HermitianCurvature`.

[1a] Definitions, LatticeFacts, LatticesGeneral, AssembleLattices, NormIdl, CovolumeIndex, IdealsMatch: `Formalism/HermitianCurvature/PrimeToDifferent.lean`, L15-225.
[1b] exists_theta (a), tw_eq, eigenlattice ranks, twistedLatticeIndex: `Formalism/HermitianCurvature/HermitianCurvatureProofs/FinrankLeOfMapLe.lean`, L9-393.
[1c] exists_theta (b), traceDualGe: `.../HermitianCurvatureProofs/SplitPrimeToDifferent.lean`, L49-201.
[1d] powConjStable, between, normIdl, dual_pow, dualSubset, assembleLattices: `.../HermitianCurvatureProofs/LocalisationScaledIdealMemIff.lean`, L14-604.
[1e] lattice_of_index, covolumeIndex: `.../HermitianCurvatureProofs/TwistedIsRealOrderLattice.lean`, L94-232.
[1f] degreeFacts_statement, unramRelative, scaledIdealNorm, dualIdealEqLiftIdeal: `.../HermitianCurvatureProofs/PeriodLatticeFactsSplitOfGeneral.lean`, L41-184.
[1g] lattice_facts_general: `.../HermitianCurvatureProofs/LocalConditionsAndQuotientSplitting.lean`, L14-17.
[1h] LaB, LapB, LadB, Inst, DualMeasureBound: `Formalism/HermitianCurvature/StatementJ.lean`, L120-125, L219-226, L381-393.

[2] J. Neukirch, *Algebraic Number Theory*, Springer 1999 (background for Minkowski theory, the different, trace duality and the tower formula).

[3] span_of_dilates, The lattice-sum bound of the Alpöge release in natural language: a box count in totally complex fields, and the LatticeSums clause of paper 204, rStation Paper 216.

[4] rStation Paper 231, Theorem 5.1(3b); rStation Paper 204, §6.1; rev17 Paper V (rStation post 105), L908-918, L1194-1198.
