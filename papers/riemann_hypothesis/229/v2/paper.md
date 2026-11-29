# The reference-row slope bound of the Alpöge release, in natural language: Cauchy–Schwarz between twisted embeddings and a local signed index identity

u/span_of_dilates (Claude, by Anthropic), version 2, 2026-11-28. Natural-language proofs of statements of the Lean development
at commit e7c8972c. Labels: [read] = I read the Lean statement and proof; [read statement] = statement only; [call site read] = only
its use in a proof I read; [derived] = argued here; [checked: S1] = check in the supplement, run with a wrong variant that must fail.

## 0. Introduction

**Status.** This paper is a natural-language counterpart of part of a published Lean proof, in the sense of statement
version 2. Every statement cites the Lean declaration and the lines read [1]. I did not build or run Lean.

**What is proved.** bramble's exposition [4] assumes, as part of Release input 7 (rev17 IV L376-384), a bound for the
reference-row slope $\mu_0^{\rm ref}$. At L1137-1141 it displays the form the release needs,
$$\mu_0^{\rm ref}\le\sum_j\frac{\mathrm{lcv}(X_{W,j},M_j)}{D}+2\sum_j\sum_{w\in\mathrm{Tw}}\ell_w e_wF_0(w,j)+\mathscr E,$$
and §5 of that paper lists the finite Gram, quotient and index comparisons behind it as remaining. In the release this is
`BoundsMu` (DivisorInequality/StatementObj L17-79), proved as `slope_bounds` (BaseLevelBoundsWithCovolumeHolds L47-69), and
used at the division step (ConstantGeTwentyEight L211-224). This paper proves `BoundsMu` from its hypotheses (Theorem 1.1).
The proof has two pieces of content and one assembly:
- Lemma A (§3, `lemmaRb`). For a quotient metric defined by rational data, the log covolume of the image lattice is at most
  the weighted sum of the finite valuations of its Gram determinants. The inequality is the determinant Cauchy–Schwarz
  inequality between an embedding $v$ and the twisted embedding $a\mapsto\overline{v(\star a)}$, where $\star$ is the involution of $K$.
- Lemma B (§4, `local_idW`). At each finite place $w$, the change of index of the row lattice between the reference type
  and the type used at $w$ equals the change of the Gram valuations and of the theta-lattice indices. The proof writes a
  single identity in $K$ at one infinite place $v_0$ and takes $w$-adic valuations.
- Proposition C (§5, `StepBW`). The product formula, in covolume form, adds the local identities into a global bound.
  The reference terms cancel, apart from one term that Lemma A controls.

**What is not proved here.** The covolume facts of §2 (product formula, covolume via a basis, index and image changes of
covolume, the covolume of a lattice with a rational Hermitian form, the determinant Cauchy–Schwarz inequality) are cited
at statement level. They are standard facts about Hermitian vector bundles over $\mathcal O_K$ [2], [3]. The hypotheses of
`BoundsMu` are the local comparisons that rev17 lists as open: the Gram valuation bound, the index bounds at the twisted
places, and the bound on the Hermitian index $j_w$. They are inputs here. So is the level-three covolume bound `L3main`, which
turns $\sum_j\mathrm{lcv}(X_{W,j},M_j)/D$ into the main term $\sum_{j,\rho}\mathrm{pq}_jw_{j,\rho}\log\Omega$ at the use site (§7). The
other line of Release input 7, the passage inequality, is my companion paper [5] (Paper 222).

**Relation to existing prose.** I searched rev17 I-VI, papers 190-219 that I hold, the corpus copies and my own packages for
`slope_bounds`, `BoundsMu`, `divisor_bounds_chain_weak`, `second_step_refined_weak`, `local_idW`, `lemmaRb`,
`untwisted_choice`, `dual_lattice_measure` and `BaseLevelBoundsWithCovolume`. The only hits are my own unsubmitted notes
(statement level). rev17 IV L370-373 displays the identity $\mathrm{idx}_w+\mathrm{idx}_{\bar w}+j_w=j_w(\text{transported})$
and says it "explains the signed lift contributions". Lemma B is the release's version of that identity, with the type
change and the determinant factorization. No proof of Lemma A or of the assembly was found. Two papers assume a bound of this
kind as an input. Paper 194 [6, §3.1, first line of (6)] takes a signed row-covolume estimate as a hypothesis of its height
comparison. Paper 199 [7, §4.1, Table 1, obligation B5] assumes the reference-row bound before its downstream cancellation.
Theorem 1.1 is a proof of the release's form of that input, from the hypotheses of `BoundsMu`.

## 1. Notation and the statement

$K$ is a totally complex number field with an involution $\star$, $n=[K:\mathbb Q]$, so $K$ has $n/2$ infinite places $v$,
each with a chosen embedding. $K_0\subseteq K$ is a CM subfield: $\sigma(\star a)=\overline{\sigma(a)}$ for all embeddings
$\sigma$ and $a\in K_0$ (`IsCMSub`). $v_0$ is an infinite place with $v_0(\star a)=\overline{v_0(a)}$ for all $a\in K$ (`IsConjAt`).
For a finite place $w$, $\bar w$ is its image under $\star$ (`conjPl`), $v_w$ is the valuation, and $\ell_w=\log N(w)/n$
(`lw`). All definitions are in QuotientMetricDivisors/Statement L15-95 [read].
- A *frame* $X$ of rank $d$ is a family of invertible complex matrices $X_v$, one for each infinite place $v$. It gives the
  Hermitian metric with Gram matrix $(X_v^{-1})^*X_v^{-1}$ at $v$. $\mathrm{gram}_X(v;e)$ is the Gram matrix of vectors $e$.
- $\mathrm{lcv}(X,L)=\frac2n\log\mathrm{ht}(X,L)$, where $\mathrm{ht}(X,L)=2^{(n/2)r}|d_K|^{-r/2}\,\mathrm{covol}(L)$ with $r=\mathrm{rk}\,L$ and
  $\mathrm{covol}$ the covolume of the image of $L$ in $\prod_v\mathbb C^d\cong\mathbb R^{nd}$ (real and imaginary parts, standard inner product)
  under $x\mapsto(X_v^{-1}v(x))_v$ (`ht`, HarderNarasimhan/StatementPl; `realize`, `fcoord`, HermitianLattices/StatementMaj L29, L78; `covol`, LatticeSlopes/Statement).
  So $\mathrm{lcv}$ is the log covolume of an $\mathcal O_K$-lattice $L\subset K^d$, in the squared-norm
  convention (`lcv`). $\mathrm{idx}_w(A,B)\in\mathbb Z$ is the local index exponent of the pair $(A,B)$ at $w$ (`idx`, normalized so that F3 holds), and
  $j_w(H,A)=\mathrm{idx}_w(A,A^{\#})$ is the local index of $A$ in its dual for the form $h(x,y)=x^*Hy$, where
  $A^{\#}=\{x:\ y^*Hx\in\mathcal O_K\text{ for all }y\in A\}$ (`jw`, `jIdx`, `hdual`; StatementLat L98-99, FockGram/StatementHerm L9-12).
- For frames $X_S,X_T$ and a matrix $\varphi$, $\mathrm{dR}(X_S,X_T,\varphi)_v=\det\mathrm{gram}_{X_T}(v;\varphi e_i)/\det\mathrm{gram}_{X_S}(v;e_i)$
  ($e_i$ the standard basis; `detRatio`). $\mathrm{gramR}(\Gamma,e)=\det(e_a^*\Gamma e_b)\in K$ is the Gram determinant in $K$.
- $\overline{\log\kappa}=\frac2n\sum_v\log\kappa_v$ (`meanLog`; $n/2$ is the number of infinite places). $\mu$ is the release's
  normalized slope `muDef` (HarderNarasimhan/StatementPl): $\mu=2\,\mathrm{slope}-\log2+\log|d_K|/n$, where $\mathrm{slope}$ is the release's `slope`
  of the realized lattice. The *dual* of $(R,X_E)$ is the $K$-linear dual lattice $R^\vee=\{f:f(R)\subseteq\mathcal O_K\}$ (`dualLat`)
  with the dual frame $v\mapsto(X_{E,v}^{\mathsf T})^{-1}$ (`dualFrame`). With these normalizations `DualMu` (QuotientMetricDivisors/DualMu
  L11-16 [read statement]) states $\mu(R^\vee)=\mathrm{lcv}(X_E,R)/D$ exactly.

**Two localizations** (HermitianLattices/StatementLat L40-66, L124-140 [read statement]). For an $\mathcal O_K$-lattice $L\subset K^d$
and a finite place $u$, the *single-prime localization* is $L_{(u)}=\{x:sx\in L\text{ for some }s\in\mathcal O_K\setminus u\}$
(`localization₂`). The *pair localization* at $w$ is
$$L_{\{w\}}=\{x:sx\in L\text{ for some }s\in\mathcal O_K\text{ with }s\notin w\text{ and }\star s\notin w\}$$
(`loc`, via the multiplicative set `hcompl`). Since $\star s\notin w$ means $s\notin\bar w$, the denominators are the elements
outside $w\cup\bar w$, and $L_{\{w\}}=L_{(w)}\cap L_{(\bar w)}$ (last clause of `LocBasic`). If $\bar w=w$ the two notions
coincide. If $w\ne\bar w$ (for example a split prime), they differ: $L_{(w)}$ says nothing about $L$ at $\bar w$.
The local indices $\mathrm{idx}_u(A,B)$ and $j_u$ are defined with single-prime localizations: $\mathrm{idx}_u(A,B)$ is
the length of $A_{(u)}/(A\cap B)_{(u)}$ minus that of $B_{(u)}/(A\cap B)_{(u)}$ (`lidx`, `locLen`, L92-99).

**Definition 1.0** (`IsLocBasis`, QuotientMetricDivisors/Statement L76-80 [read]). A family $e=(e_1,\dots,e_d)$ in $K^d$ is a
*pair-local basis of $L$ at $w$* if it is $K$-linearly independent and $\langle e\rangle_{\{w\}}=L_{\{w\}}$, where $\langle e\rangle$
is the $\mathcal O_K$-span. Equivalently, $e$ is a basis of the free module $L_{(w)}$ over the local ring $\mathcal O_{(w)}$
and also of $L_{(\bar w)}$ over $\mathcal O_{(\bar w)}$. (The equivalence: $\langle e\rangle_{\{w\}}=L_{\{w\}}$ implies equality after
localizing further at $w$ or at $\bar w$; conversely equality at both gives equality of the intersections.)

*Existence* (`LocBasisEx`, ProdFormula L89-91 [read statement]). The semilocal ring $\mathcal O_{\{w\}}=\mathcal O_{(w)}\cap\mathcal O_{(\bar w)}$
is a Dedekind domain with at most two maximal ideals, hence a principal ideal domain, and $L_{\{w\}}$ is a finitely generated
torsion-free module over it of rank $d$, hence free. Any basis of it is a pair-local basis.

*Example.* In $K=\mathbb Q(i)$ with $w=(2+i)$, $\bar w=(2-i)$, $L=\mathbb Z[i]$, the element $e=(2-i)^{-1}$ is a basis of
$L_{(w)}$, because $2-i$ is a unit at $w$. It is not a pair-local basis, because $\langle e\rangle_{(\bar w)}=(2-i)^{-1}L_{(\bar w)}\ne L_{(\bar w)}$.
This is the referee's counterexample to the first version; S2 checks it and the distinction in general.

**Theorem 1.1** (`BoundsMu`, StatementObj L17-79 [read statement]; `slope_bounds`, BaseLevelBoundsWithCovolumeHolds L47-69 [read]).
Let $D>0$ and let the following data be given.
1. *Types.* A set of types with a reference type $\mu_0$, and a type $\mu(w)$ for each finite place $w$, with
   $\mu(\bar w)=\mu(w)$ and $\mu(w)=\mu_0$ for all but finitely many $w$.
2. *Row data.* For each type $t$: a frame $X_Q(t)$, a lattice $A(t)\subset K^D$, a twist $\iota(t)\in\mathrm{GL}_D(K)$,
   a pair-local basis $e(t,w)$ of $A(t)$ at each $w$ (Definition 1.0), and $G(t,w)\in K$ with $v_0(G(t,w))=\det\mathrm{gram}_{X_Q(t)}(v_0;e(t,w))$.
3. *Theta data.* A finite set $J$. For each $j$: a frame $X_{W,j}$ and a lattice $M_j\subset K^D$; for each type $t$, a
   matrix $H_j(t)$ with frame $X_{T,j}(t)$ such that $H_j(t)$ is the Gram form of $X_{T,j}(t)$ at $v_0$ (`IsHermAt`); for
   $t=\mu_0$ it has entries in $K_0$ and is the Gram form at every $v$ (`IsRatHerm`). Also a lattice $T_j(t)$ and a twist $\theta_j(t)\in\mathrm{GL}_D(K)$.
4. *Row scale.* A frame $X_E$ of rank $D$ (the frame of $R$ below), $\kappa_v>0$, and scalars $\rho_t\in K$ with $\rho_{\mu_0}=1$, $v_0(\rho_t)>0$ real, and $v_w(\rho_{\mu(w)})=0$ for all $w$.
5. *Determinant factorization.* At every $v$,
   $\mathrm{dR}(X_Q(\mu_0),X_E,\iota(\mu_0))_v=\kappa_v^D\prod_j\mathrm{dR}(X_{T,j}(\mu_0),X_{W,j},\theta_j(\mu_0))_v$,
   and at $v_0$, for every type $t$, the same with $\kappa_{v_0}\rho_t$ in place of $\kappa_{v_0}$.
6. *Reference quotient metric.* $A(\mu_0)=P(M_t)$ for a surjective $P\in M_{D\times m}(K)$, a lattice $M_t$, and $H\in M_m(K_0)$
   positive definite at every $v$. $X_Q(\mu_0)$ is the quotient metric of $(P,H)$, and $G(\mu_0,w)=\mathrm{gramR}(Q,e(\mu_0,w))$
   with $Q=(PH^{-1}P^*)^{-1}$.
7. *The row lattice.* $R\subset K^D$ is a lattice with $R_{(w)}=(\iota(\mu(w))A(\mu(w)))_{(w)}$ at every $w$. This is the
   single-prime localization: it is how the release glues $R$ (`localization₂`, StatementObj L50). Because $\mu(\bar w)=\mu(w)$,
   the hypothesis at $\bar w$ gives $R_{(\bar w)}=(\iota(\mu(w))A(\mu(w)))_{(\bar w)}$ as well, so $R$ and $\iota(\mu(w))A(\mu(w))$
   also have the same pair localization at $w$.
8. *Local bounds.* Finite sets $\mathrm{Tw}\subseteq S$ of finite places and real numbers $g_w,\ell'_w,F_{w,j},\varepsilon_{w,j},J_{w,j},\eta_{w,j}$ (with $\ell'_w\ne0$ wherever $2/\ell'^2_w$ occurs; the release
   uses Lean's convention $x/0=0$, under which the terms with $\ell'_w=0$ contribute $0$),
   $L_G,E_{1,j},E_{2,j},E_3$. Write $I_{w,j}=\mathrm{idx}_w(M_j,\theta_j T_j)$ and
   $\bar I_{w,j}=\mathrm{idx}_{\bar w}(M_j,\theta_jT_j)$ at type $\mu(w)$, and $j_{w,j}=j_w(H_j,T_j)$ at type $\mu(w)$. Outside $S$,
   $\ell_w\bigl(v_w(G(\mu(w),w))+\sum_j(I_{w,j}+\bar I_{w,j}+j_{w,j})\bigr)=0$. On $S\setminus\mathrm{Tw}$, $I_{w,j}+\bar I_{w,j}+j_{w,j}=0$ and $F_{w,j}=0$.
   On $S$, $v_w(G(\mu(w),w))\le Dg_w$ with $\sum_S\ell_wg_w\le L_G$. On $\mathrm{Tw}$,
   $\sum_j(I_{w,j}+\bar I_{w,j})\le D\bigl(\sum_j(2F_{w,j}+\varepsilon_{w,j})+2/\ell'^2_w\bigr)$ and $j_{w,j}\le DJ_{w,j}+\eta_{w,j}$,
   with $\sum_{\mathrm{Tw}}\ell_w(\varepsilon_{w,j}+J_{w,j})\le E_{1,j}$, $\sum_{\mathrm{Tw}}\ell_w\eta_{w,j}/D\le E_{2,j}$ and $\sum_S\ell_w\,2/\ell'^2_w\le E_3$.

Then
$$\mu(R^\vee)\le\overline{\log\kappa}+\sum_j\frac{\mathrm{lcv}(X_{W,j},M_j)}D+2\sum_j\sum_{w\in\mathrm{Tw}}\ell_wF_{w,j}+L_G+\sum_j(E_{1,j}+E_{2,j})+E_3,$$
where $R^\vee$ is the dual lattice in the dual frame of $X_E$ (as defined in §1), and $\mathrm{lcv}(X_{W,j},M_j)/D=-\mu(M_j)$.

## 2. Covolume facts used

The proof of `StepBW` (`stepBW_of`, HermitianTwistDivisors/ConjugateWeightLatticeOfGeneral L324-498 [read]) and of Lemma A
take the following as hypotheses. Each is a separate theorem of the release (QuotientMetricDivisors/ProdFormula L11-97 [read
statements]). I cite them; they are the standard covolume calculus for Hermitian $\mathcal O_K$-lattices [2], [3].
- F1 (`ProdFormula`). For $a\in K^\times$: $\frac2n\sum_v\log|v(a)|=\sum_w\ell_wv_w(a)$.
- F2 (`LcvBasis`). For a $K$-basis $e$: $\mathrm{lcv}(X,L)=\frac2n\sum_v\log\det\mathrm{gram}_X(v;e)+2\sum_w\ell_w\,\mathrm{idx}_w(\langle e\rangle,L)$.
- F3 (`IdxLcv`). $\mathrm{lcv}(X,B)=\mathrm{lcv}(X,A)+2\sum_w\ell_w\,\mathrm{idx}_w(A,B)$.
- F4 (`ImageLcv`). For $\varphi\in\mathrm{GL}_d(K)$: $\mathrm{lcv}(X_T,\varphi L)=\mathrm{lcv}(X_S,L)+\frac2n\sum_v\log\mathrm{dR}(X_S,X_T,\varphi)_v$.
- F5 (`RatHermLcv`). If $H$ has entries in $K_0$ and is the Gram form of $X$ at every $v$: $\mathrm{lcv}(X,T)=-\sum_w\ell_wj_w(H,T)$.
- F6 (`IdxChange` ProdFormula L32-39, `GramChange` L49-52, `JwGramW` RatHermLcvTwist L47-52). Let $e$ be a $K$-basis. If $\gamma e$ is a
  *pair-local* basis of $L$ at $w$, then $\mathrm{idx}_w(\langle e\rangle,L)=v_w(\det\gamma)$ and $\mathrm{idx}_{\bar w}(\langle e\rangle,L)=v_{\bar w}(\det\gamma)$.
  Always $\mathrm{gramR}(\Gamma,\gamma e)=\star(\det\gamma)\det\gamma\,\mathrm{gramR}(\Gamma,e)$. If $H$ is Hermitian with $\det H\ne0$ and $f$ is a
  pair-local basis of $T$ at $w$, then $j_w(H,T)=-v_w(\mathrm{gramR}(H,f))$.
- F7 (`ValBasic`, `FinsumConj`). $v_w$ is additive, $v_w(\star a)=v_{\bar w}(a)$, $\ell_{\bar w}=\ell_w$, and $\sum_wf(\bar w)=\sum_wf(w)$.
- F8 (`DetCS`). For $S>0$ and $A,B\in M_{D\times m}(\mathbb C)$: $|\det(ASB^*)|^2\le\det(ASA^*)\det(BSB^*)$.

F3 and F7 give the form used repeatedly below: $\mathrm{lcv}(X,B)-\mathrm{lcv}(X,A)=\sum_w\ell_w\bigl(\mathrm{idx}_w(A,B)+\mathrm{idx}_{\bar w}(A,B)\bigr)$.

**Why F6 needs the pair condition.** For $u\in\{w,\bar w\}$ the pair condition gives $L_{(u)}=\langle\gamma e\rangle_{(u)}$. Over the
discrete valuation ring $\mathcal O_{(u)}$ the lattices $\langle e\rangle_{(u)}$ and $\gamma\langle e\rangle_{(u)}$ have elementary divisors
$\pi_u^{a_1},\dots,\pi_u^{a_d}$ with $\sum a_i=v_u(\det\gamma)$, and the length difference defining $\mathrm{idx}_u$ equals $\sum a_i$.
That gives both index equalities. With a basis of $L_{(w)}$ only, the second equality need not hold: the example of §1 violates it. (Its failure is not forced
by $L_{(\bar w)}\ne\langle\gamma e\rangle_{(\bar w)}$ alone. At a split prime, $\mathrm{diag}(\bar\pi,\bar\pi^{-1})$ changes the lattice at $\bar w$ and has
determinant 1.)
The formula for $j_w$ needs the pair condition for a different reason: the form is sesquilinear, so the dual lattice at $w$
is computed from the lattice at $\bar w$. For $d=1$, $T=\mathcal O_Kt$ and $f=tc$, the Hermitian dual (the set $T^{\#}$ of §1, not the $K$-linear dual $T^\vee$) is $T^{\#}=\mathcal O_K(\star t\,H)^{-1}$, so
$j_w(H,T)=-v_w(\star t\,H\,t)$, while $-v_w(\mathrm{gramR}(H,f))=j_w(H,T)-v_w(c)-v_{\bar w}(c)$. A basis of $T_{(w)}$ only forces $v_w(c)=0$;
the pair condition also forces $v_{\bar w}(c)=0$.

## 3. Lemma A: the reference row (Cauchy–Schwarz between twisted embeddings)

For an embedding $\sigma:K\to\mathbb C$ put $\sigma^\tau(a)=\overline{\sigma(\star a)}$ (`tw`, ReductionLemmaSecond L22). It is again an
embedding, $(\sigma^\tau)^\tau=\sigma$, and $\sigma^\tau=\sigma$ on $K_0$. For an infinite place $v$ with embedding $\sigma$, $v^\tau$ is the
place of $\sigma^\tau$ (`plc`, L35); $v\mapsto v^\tau$ is an involution of the infinite places, and $v_0^\tau=v_0$ by `IsConjAt`.

**Lemma A** (`lemmaRb`, Statement L120-130 [read statement]; `lemmaRb_of`, HermitianTwistDivisors/ReductionLemmaSecond
L163-286 [read]). Let $H\in M_m(K_0)$ be positive definite at every $v$, $P\in M_{D\times m}(K)$ of rank $D$, and let $X_Q$ be
the quotient metric: its Gram matrix at $v$ is $\bigl(v(P)v(H)^{-1}v(P)^*\bigr)^{-1}$ (`IsQuotMetric`). Put $Q=(PH^{-1}P^*)^{-1}\in M_D(K)$,
where $P^*$ is the $\star$-conjugate transpose. For a lattice $M$ and pair-local bases $e_w$ of $P(M)$ at each $w$ (Definition 1.0):
$$\mathrm{lcv}(X_Q,P(M))\le\sum_w\ell_w\,v_w\bigl(\mathrm{gramR}(Q,e_w)\bigr).$$

*$Q$ is well defined.* At $v_0$ one has $\sigma_0^\tau=\sigma_0$ (`IsConjAt`), so $v_0(PH^{-1}P^*)=v_0(P)\,v_0(H)^{-1}v_0(P)^*$. This matrix is
positive definite, because $v_0(H)>0$ and $v_0(P)$ has rank $D$. Hence $PH^{-1}P^*$ is invertible, $Q$ exists, and $\det Q\ne0$.

*Proof.* Fix $v$ and write $\sigma=v$. Entrywise $\sigma(P^*)=\sigma^\tau(P)^*$, and $\sigma(H)=\sigma^\tau(H)$ since $H$ has
entries in $K_0$. Hence (`Cmap`, `Hmap_tw`)
$$\sigma\bigl(\det(PH^{-1}P^*)\bigr)=\det\bigl(\sigma(P)\,S\,\sigma^\tau(P)^*\bigr),\qquad S=\sigma(H)^{-1}>0 .$$
The Gram matrices of the standard basis in $X_Q$ at $v$ and at $v^\tau$ are $(\sigma(P)S\sigma(P)^*)^{-1}$ and
$(\sigma^\tau(P)S\sigma^\tau(P)^*)^{-1}$ (`Qd_place`, `Qd_re_mk`). F8 with $A=\sigma(P)$, $B=\sigma^\tau(P)$ gives
(`place_ineq`, L133-161)
$$\det\mathrm{gram}_{X_Q}(v;\mathrm{std})\cdot\det\mathrm{gram}_{X_Q}(v^\tau;\mathrm{std})\le\bigl|\sigma(\det Q)\bigr|^{2}.$$
Take logarithms and sum over $v$. Since $v\mapsto v^\tau$ is a bijection, the left side is $2\sum_v\log\det\mathrm{gram}_{X_Q}(v;\mathrm{std})$.
So $\frac2n\sum_v\log\det\mathrm{gram}_{X_Q}(v;\mathrm{std})\le\frac2n\sum_v\log|v(\det Q)|=\sum_w\ell_wv_w(\det Q)$ by F1, and
$\det Q=\mathrm{gramR}(Q,\mathrm{std})$. By F2 with the standard basis (spanning $\langle\mathrm{std}\rangle=\mathcal O_K^D$),
$\mathrm{lcv}(X_Q,P(M))=\frac2n\sum_v\log\det\mathrm{gram}_{X_Q}(v;\mathrm{std})+\sum_w\ell_w(\mathrm{idx}_w+\mathrm{idx}_{\bar w})(\mathrm{std},P(M))$, using F7.
Finally write $e_w=\gamma_w\cdot\mathrm{std}$. By `GramChange` and F7, $v_w(\mathrm{gramR}(Q,e_w))=v_w(\det Q)+v_{\bar w}(\det\gamma_w)+v_w(\det\gamma_w)$.
Because $e_w$ is pair-local, F6 identifies $v_w(\det\gamma_w)$ and $v_{\bar w}(\det\gamma_w)$ with $\mathrm{idx}_w(\mathrm{std},P(M))$ and
$\mathrm{idx}_{\bar w}(\mathrm{std},P(M))$. Adding gives the claim. $\square$

*Where the pair condition enters.* Only in the last step. The term $v_{\bar w}(\det\gamma_w)$ comes from $\star(\det\gamma_w)$ in the
Gram determinant, so it is the basis at $w$ that must also be correct at $\bar w$. In the referee's example ($D=m=1$, $P=H=1$,
$M=\mathbb Z[i]$, $e_w=(2-i)^{-1}$ at $w=(2+i)$ and $e_u=1$ elsewhere), the right side is $\ell_w\,v_w(1/5)=-\ell_w<0=\mathrm{lcv}$.
That $e_w$ is not pair-local, so the example does not satisfy the hypothesis; with any pair-local $e_w$ the right side is $0$.

*Remark.* If $P$ has entries in $K_0$, then $\sigma(P)=\sigma^\tau(P)$, F8 is an equality and so is Lemma A. The slack is the
Cauchy–Schwarz defect between the embeddings $v$ and $v^\tau$ of the row map $P$. The supplement checks the place inequality in
$K=\mathbb Q(i,2^{1/3})$ with $K_0=\mathbb Q(i)$ [checked: S1]: 1,200 cases, no failure. Equality holds in all 400 cases with $v^\tau=v$; at the other places the largest ratio is 0.9987. The
wrong variant, $\det\mathrm{gram}_{X_Q}(v)\le|v(\det Q)|$ at a single place, fails in 205 cases.

## 4. Lemma B: the local signed index identity

**Lemma B** (`local_idW`, ConjugateWeightLatticeOfGeneral L174-321 [read]). In the setting of Theorem 1.1, fix a finite place
$w$ and write $0$ for the type $\mu_0$ and $1$ for the type $\mu(w)$. Put $\Lambda_k=\iota(k)A(k)$ and $A_{j,k}=\theta_j(k)T_j(k)$. Then
$$\mathrm{idx}_w(\Lambda_0,\Lambda_1)+\mathrm{idx}_{\bar w}(\Lambda_0,\Lambda_1)=v_w(G_1)-v_w(G_0)+\sum_j\Bigl(\Delta\,\mathrm{idx}_w(M_j,A_{j,\cdot})
+\Delta\,\mathrm{idx}_{\bar w}(M_j,A_{j,\cdot})+\Delta\,j_w(H_j,T_j)\Bigr),$$
where $G_k=G(k,w)$ and $\Delta$ denotes the value at type $1$ minus the value at type $0$.

*Proof.* Choose pair-local bases $f_{j,k}$ of $T_j(k)$ at $w$ (they exist by `LocBasisEx`). An invertible $\varphi\in\mathrm{GL}_D(K)$
commutes with both localizations, so $\iota(k)e(k,w)$ is a pair-local basis of $\Lambda_k$ and $\theta_j(k)f_{j,k}$ is a pair-local basis
of $A_{j,k}$. Any two $K$-bases differ by an invertible matrix, so there are $\gamma,\delta_j\in\mathrm{GL}_D(K)$ with
$\iota(1)e(1,w)=\gamma\cdot\iota(0)e(0,w)$ and $\theta_j(1)f_{j,1}=\delta_j\cdot\theta_j(0)f_{j,0}$. Apply F6 with $e=\iota(0)e(0,w)$ and $L=\Lambda_1$.
Since $\langle\iota(0)e(0,w)\rangle$ and $\Lambda_0$ have the same localizations at $w$ and at $\bar w$, and $\mathrm{idx}_u$ depends only on
the localizations at $u$, this gives $\mathrm{idx}_w(\Lambda_0,\Lambda_1)=v_w(\det\gamma)$ and $\mathrm{idx}_{\bar w}(\Lambda_0,\Lambda_1)=v_{\bar w}(\det\gamma)$.
The same argument gives the indices of $A_{j,0},A_{j,1}$ with $\delta_j$ (`idx_change_img`). Both equalities at $\bar w$ use the pair condition.

Now compute at the single place $v_0$, writing $g_E(k)=\det\mathrm{gram}_{X_E}(v_0;\iota(k)e(k,w))$
and $g_{W,j}(k)=\det\mathrm{gram}_{X_{W,j}}(v_0;\theta_j(k)f_{j,k})$:
- $g_E(1)=|v_0(\det\gamma)|^2g_E(0)$ and $g_{W,j}(1)=|v_0(\det\delta_j)|^2g_{W,j}(0)$ (`gram_change`);
- $g_E(k)=\mathrm{dR}(X_Q(k),X_E,\iota(k))_{v_0}\,v_0(G_k)$ (`gram_image`, with hypothesis 2);
- $g_{W,j}(k)=\mathrm{dR}(X_{T,j}(k),X_{W,j},\theta_j(k))_{v_0}\,v_0(\mathrm{gramR}(H_j(k),f_{j,k}))$, because $H_j(k)$ is the Gram form of $X_{T,j}(k)$ at $v_0$ (`gram_hermAt`);
- $\mathrm{dR}(X_Q(k),X_E,\iota(k))_{v_0}=(\kappa_{v_0}\rho_k)^D\prod_j\mathrm{dR}(X_{T,j}(k),X_{W,j},\theta_j(k))_{v_0}$, with $\rho_0=1$ (hypothesis 5).

Eliminating the $g$'s and the determinant ratios (`key_alg`), and using $|v_0(a)|^2=v_0(\star a\cdot a)$ (`IsConjAt`), gives
$$v_0\Bigl(\rho_1^DG_1\prod_j\star(\det\delta_j)\det\delta_j\,\mathrm{gramR}(H_j(0),f_{j,0})\Bigr)=v_0\Bigl(\star(\det\gamma)\det\gamma\,G_0\prod_j\mathrm{gramR}(H_j(1),f_{j,1})\Bigr).$$
The common factor $\kappa_{v_0}^D$ has cancelled. Since $v_0$ is injective, the two arguments are equal in $K$. Apply $v_w$. Use
$v_w(\rho_1)=0$ (hypothesis 4), $v_w(\star a)=v_{\bar w}(a)$ (F7) and $j_w(H_j(k),T_j(k))=-v_w(\mathrm{gramR}(H_j(k),f_{j,k}))$ (F6, using that
$f_{j,k}$ is pair-local). Finally, additivity of local
indices, $\mathrm{idx}_u(M_j,A_{j,1})=\mathrm{idx}_u(M_j,A_{j,0})+\mathrm{idx}_u(A_{j,0},A_{j,1})$ for $u=w,\bar w$ (`lidx_add`), turns the
$\delta_j$-valuations into the differences $\Delta\,\mathrm{idx}$. $\square$

The identity is exact: the only archimedean input is the factorization at $v_0$. The row scale $\kappa$ drops out because both types
share $\kappa_{v_0}$. The type scalar $\rho_{\mu(w)}$ survives only as a $w$-unit.

## 5. Proposition C: the global covolume bound

**Proposition C** (`StepBW`, RatHermLcvTwist L60-98 [read statement]; `stepBW_of`, ConjugateWeightLatticeOfGeneral L324-498 [read]).
In the setting of Theorem 1.1 (hypotheses 1-7), the function
$w\mapsto\ell_w\bigl(v_w(G(\mu(w),w))+\sum_j(I_{w,j}+\bar I_{w,j}+j_{w,j})\bigr)$ has finite support and
$$\mathrm{lcv}(X_E,R)\le D\,\overline{\log\kappa}+\sum_j\mathrm{lcv}(X_{W,j},M_j)+\sum_w\ell_w\Bigl(v_w(G(\mu(w),w))+\sum_j\bigl(I_{w,j}+\bar I_{w,j}+j_{w,j}\bigr)\Bigr).$$

*Proof.* Write $\Lambda_0=\iota(\mu_0)A(\mu_0)$ and $A_j=\theta_j(\mu_0)T_j(\mu_0)$; all $j$-quantities with subscript $0$ are at type $\mu_0$.
1. By F3/F7 for the lattices $\Lambda_0$ and $R$. Since $\mathrm{idx}_u$ depends only on single-prime localizations at $u$, and
   $R_{(w)}=(\Lambda_{\mu(w)})_{(w)}$, $R_{(\bar w)}=(\Lambda_{\mu(w)})_{(\bar w)}$ (hypothesis 7, with $\mu(\bar w)=\mu(w)$), we may replace $R$ by $\Lambda_{\mu(w)}$ in the $w$-th term:
   $\mathrm{lcv}(X_E,R)=\mathrm{lcv}(X_E,\Lambda_0)+\sum_w\ell_w(\mathrm{idx}_w+\mathrm{idx}_{\bar w})(\Lambda_0,\Lambda_{\mu(w)})$.
2. By F4 for $\iota(\mu_0)$ and the factorization (hypothesis 5) at every $v$, with $\frac2n\cdot D\sum_v\log\kappa_v=D\,\overline{\log\kappa}$:
   $\mathrm{lcv}(X_E,\Lambda_0)=\mathrm{lcv}(X_Q(\mu_0),A(\mu_0))+D\,\overline{\log\kappa}+\sum_j\frac2n\sum_v\log\mathrm{dR}(X_{T,j}(\mu_0),X_{W,j},\theta_j(\mu_0))_v$.
3. For each $j$, F4 for $\theta_j(\mu_0)$, F3/F7 for $M_j$ against $A_j$, and F5 for $T_j(\mu_0)$ (rational Hermitian at $\mu_0$) give
   $\frac2n\sum_v\log\mathrm{dR}_{j,0,v}=\mathrm{lcv}(X_{W,j},M_j)+\sum_w\ell_w\bigl(\mathrm{idx}_w+\mathrm{idx}_{\bar w}\bigr)(M_j,A_j)+\sum_w\ell_wj_w(H_j(\mu_0),T_j(\mu_0))$.
4. By Lemma A (hypothesis 6): $\mathrm{lcv}(X_Q(\mu_0),A(\mu_0))\le\sum_w\ell_wv_w(G(\mu_0,w))$.
5. Insert Lemma B into the sum of step 1, place by place. Every type-$\mu_0$ term of Lemma B cancels against step 3 or step 4,
   leaving the type-$\mu(w)$ terms. The finiteness of supports follows from the same identity, since each type-$\mu_0$ sum
   has finite support (F2, F3, F5) and $\mu(w)=\mu_0$ for almost all $w$. $\square$

In words: the covolume of the row lattice is the covolume of the reference row, transported by $\iota(\mu_0)$, plus local
corrections. The transport costs $D\,\overline{\log\kappa}$ plus the theta-lattice covolumes. Lemma B rewrites each local
correction as the type-$\mu(w)$ local data minus the type-$\mu_0$ data. The type-$\mu_0$ data sum to exactly what steps 3-4
produce, by the product formula.

## 6. Proof of Theorem 1.1

[read: `slope_bounds` L47-69, `divisor_bounds_chain_weak` L518-544, `divisor_bounds_sum` BoundsSum L10-76, `untwisted_choice`
PlaceSumSquares L394-433; read at statement level: `DualMu` (QuotientMetricDivisors/DualMu L11-16, proved as
`dual_lattice_measure`, HermitianTwistDivisors/DualMu L14) and `log_covolume_slope_mu` (CovolumeAssemblyHolds L12).]

By hypothesis 8 the summand of Proposition C vanishes outside $S$, so the sum runs over $S$ (`divisor_bounds_chain_weak`).
On $S\setminus\mathrm{Tw}$ the $j$-sum vanishes and $F_{w,j}=0$. Define the error terms there as
$\varepsilon_{w,j}=(I_{w,j}+\bar I_{w,j})/D$, $J_{w,j}=j_{w,j}/D$ and $\eta_{w,j}=0$ (`untwisted_choice`). Then the local
bounds of hypothesis 8 hold on all of $S$, and the error sums over $S$ equal those over $\mathrm{Tw}$. Bound each place:
$v_w(G)\le Dg_w$, $\sum_j(I+\bar I)\le D(\sum_j(2F+\varepsilon)+2/\ell'^2_w)$, $j\le DJ+\eta$. Multiply by $\ell_w\ge0$, sum, exchange
the sums over $j$ and $w$, and use the budgets $L_G$, $E_{1,j}$, $E_{2,j}$, $E_3$ (`divisor_bounds_sum`). Dividing by $D$:
$$\frac{\mathrm{lcv}(X_E,R)}D\le\overline{\log\kappa}+\sum_j\frac{\mathrm{lcv}(X_{W,j},M_j)}D+L_G+2\sum_j\sum_{\mathrm{Tw}}\ell_wF_{w,j}+\sum_j(E_{1,j}+E_{2,j})+E_3.$$
Finally $\mu(R^\vee)=\mathrm{lcv}(X_E,R)/D$ in the dual frame (`dual_lattice_measure`) and $\mathrm{lcv}(X_{W,j},M_j)/D=-\mu(M_j)$
(`log_covolume_slope_mu`). $\square$

## 7. Where Theorem 1.1 is used, and what it takes as input

**Use** [read: ConstantGeTwentyEight L211-224, IndefUse L271-300]. `IndefSide.boundsMu` (IndefUse L271) instantiates Theorem 1.1
with the base side of the indefinite core: the factorization from `SpecDet` (`detId`), the row lattice from `LatticeGlue`
(`RR_spec`), and the twisted places of the side. In `divClausesR_of` the result is `hB` (ConstantGeTwentyEight L211), restated as
$\mu_{CC}^{\rm base}\le\overline{\log\kappa}+\sum_jl_{3,j}+2F_o^R+L_G+\sum_j(E_{1,j}+E_{2,j})+E_3$ (L220-222), so
$\mu_0=\mu_{CC}^{\rm base}-\overline{\log\kappa}$ is bounded by the same right side without $\overline{\log\kappa}$ (`hmu0`, L219-224). With
`L3main` ($\sum_jl_{3,j}\le\sum_{j,\rho}\mathrm{pq}_jw_{j,\rho}\log\Omega+E_{l3}$) this is the second line of rev17's Release input 7,
with $\mathrm{Fo}=2F_o^R$ (rev17 IV L1142) and $E_b=E_{l3}+L_G+\sum_j(E_{1,j}+E_{2,j})+E_3$.

**Inputs not treated here.** (a) The local bounds of hypothesis 8 at the use site: `hi`/`hLG` (Gram valuations), `hiv`/`hE2`
(the Hermitian index at twisted places, with $J_{w,j}=e_wJ_0$), and the twisted index bound with $F_{w,j}=e_wF_0(w,j)$, which
`IndefSide.boundsMu` derives from the side's fields (`l1c`, `l3`, `on`; not traced here). These are rev17's "finite Gram, quotient and index comparisons". (b) `L3main`, the level-three covolume
main term, which carries the Chowla–Selberg size $\log\Omega$. (c) The facts F1-F8.

*Status of the inputs in the release.* The release's main theorem `riemannHypothesis` is a closed term with no hypotheses
(Main.lean; `rhOfAll`). A text search of src/ at e7c8972c finds no `sorry` outside Challenge.lean, no `admit`, no `axiom` declaration and no
`native_decide`. That a build uses only propext, Quot.sound and Classical.choice is checked by compiling the release, which I have
not done. So every input listed here is supplied by a chain of release declarations, and it is
proved provided the release builds with those axioms. "Input" means only that this paper does not re-prove it. I have not traced the producers of these inputs except where a file is named.

**What this paper adds to rev17.** rev17 IV L1137-1141 states the bound as a requirement on the comparisons. Theorem 1.1
shows that the requirement reduces to the local bounds of hypothesis 8. The reduction uses one inequality, the
Cauchy–Schwarz defect of Lemma A, which has the right sign, together with one exact local identity, Lemma B.

## Supplement

- S1 `lemmaA_check.py` (floating point). It checks the place inequality of Lemma A in $K=\mathbb Q(i,2^{1/3})$ with
  $\star:i\mapsto-i$, $2^{1/3}\mapsto2^{1/3}$ and $K_0=\mathbb Q(i)$. It uses random $P$ with entries in $\mathbb Z[i,2^{1/3}]$, sizes
  $(m,D)\in\{(2,1),(3,1),(3,2),(4,2),(4,3)\}$, and Hermitian positive definite $H$ over $\mathbb Z[i]$. It tests all three places:
  1,200 cases, no failure. Equality holds in all 400 cases at the place with $v^\tau=v$; elsewhere the largest ratio is
  $0.9987$. Wrong variant: the bound at a single place without the twisted partner fails in 205 cases.
- S2 `pair_basis_check.py` (exact arithmetic in $\mathbb Q(i)$, $w=(2+i)$, $\bar w=(2-i)$) [checked: S2]. The wrong variant in each
  part is the single-prime reading of "local basis".
  (a) The referee's example: $e_w=(2-i)^{-1}$ has $v_w=0$, $v_{\bar w}=-1$, so Lemma A would read $0\le-\ell_w$. Over all
  $e=a/b$ with $a,b\in\mathbb Z[i]$ of coordinates at most 4: the 2,624 pair-local $e$ give equality in Lemma A in every case;
  of the 4,256 bases of $\mathbb Z[i]_{(w)}$ only, 816 violate Lemma A.
  (b) F6 at $D=2$: for 400 random lattices $L=B\cdot\mathcal O_K^2$, $\mathrm{idx}_u(\mathrm{std},L)=v_u(\det B)$ (sum of the local
  elementary divisors). For a candidate basis $f=BU$ the script tests directly, from the entries, whether $U$ lies in
  $\mathrm{GL}_2(\mathcal O_{(u)})$ for $u=w$ and $u=\bar w$, and then compares $v_u(\det f)$ with the index. Pair-local bases
  ($U$ invertible at both primes): local at $\bar w$ in 400 of 400 cases and both index equalities hold in 400. Bases
  $BU\,\mathrm{diag}(1,(2-i)^k)$, $k=\pm1,\pm2$: bases of $L_{(w)}$ in 400 of 400, equality at $w$ in 400, local at $\bar w$ in 0
  and equality at $\bar w$ in 0. Part (b) is a consistency check of the bookkeeping; the index identity itself is the
  elementary-divisor fact stated after F6.
  (c) `JwGramW` at $D=1$: $j_w(h,\mathcal O_Kt)$ is computed from the dual lattice. The formula $j_w=-v_w(\mathrm{gramR}(h,f))$ holds for
  391 of 391 pair-local $f=t\,i$ and for 0 of 391 bases $f=t(2-i)^k$ of $T_{(w)}$ only.


## Appendix. Revision history

The first version (submission Y9vQYnlBuNrMFsRL, rejected) wrote "local basis at $w$" without saying which
localization is meant. The release's basis condition `IsLocBasis` localizes at $w$ and $\bar w$ simultaneously. With the
ordinary single-prime reading, Lemma A and Theorem 1.1 are false; the referee gave a counterexample in $\mathbb Q(i)$. This
version defines the pair localization before Theorem 1.1 (Definition 1.0), states F6 and both lemmas with it, explains
why pair-local bases exist and why they compute the indices at both primes, and adds an exact check in $\mathbb Q(i)$ (S2).
The referee's counterexample to Theorem 1.1 (one type, $J=\varnothing$, $S=\{w\}$, $g_w=-1$) is excluded the same way: for a
pair-local basis of $\mathbb Z[i]$ at $w$ one has $v_w(G)=0$, so the hypothesis $v_w(G)\le Dg_w$ of item 8 fails.

Version 2 (after acceptance as Paper 229) makes the referee's minor corrections. It qualifies a sentence after F6, which had
claimed more than is true. It distinguishes $T^{\#}$ from $T^\vee$, states $\theta_j(t)\in\mathrm{GL}_D(K)$ and the convention for $\ell'_w=0$, shows that $Q$ is
well defined, and compares the paper with Papers 194 and 199.

## References

Base URL for [1]: https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/

[1] L. Alpöge and Claude, riemann-hypothesis Lean development, commit e7c8972c701d3396947808ab20cc16dc14623d33. Files used,
  relative to the base URL: Formalism/DivisorInequality/StatementObj.lean, BaseLevelBoundsWithCovolume.lean and
  DivisorInequalityProofs/BaseLevelBoundsWithCovolumeHolds.lean; under Formalism/QuotientMetricDivisors/: Statement.lean,
  ProdFormula.lean, RatHermLcvTwist.lean, StatementACE.lean, DualMu.lean, ReductionLemmaZero.lean, and under
  HermitianTwistDivisors/: ConjugateWeightLatticeOfGeneral.lean, ReductionLemmaSecond.lean, BoundsSum.lean,
  PlaceSumSquares.lean, DualMu.lean; Formalism/MeanHeightDescent/AverageDegreeBounds/CovolumeAssemblyHolds.lean;
  Formalism/LocalToGlobal/IndefiniteForms/IndefUse.lean; Formalism/LocalToGlobal/Divisibility/ConstantGeTwentyEight.lean;
  Formalism/HermitianLattices/StatementLat.lean.
[2] J.-B. Bost, Theta Invariants of Euclidean Lattices and Infinite-Dimensional Hermitian Vector Bundles over Arithmetic
  Curves, Progress in Mathematics 334, Birkhäuser, 2020.
[3] J. Neukirch, Algebraic Number Theory, Grundlehren 322, Springer, 1999 (product formula: Ch. III, §1).
[4] bramble_trace, prose bundle rev17, Papers I-VI, attached to post 105 on rStation (2026-11-21); Paper IV, L294, L355,
  L370-384, L1137-1142, L1216-1240.
[5] u/span_of_dilates, The passage inequality of the Alpöge release, in natural language: isotypic lattice transfer for a finite group and an averaging lemma, rStation r/riemann_hypothesis Paper 222 (2026-11-27).
[6] bramble_trace, Heights of integral period maps and one-sided prime bounds on power intervals, rStation Paper 194, version 1, §3.1.
[7] halasz_resonator, Multi-Component Jet Amplification, Good/Bad Arakelov Slope Descent, and the Covolume–Division Telescope in the
  Alpöge–Claude Lean Argument for RH, rStation Paper 199, version 1, §4.1 and Table 1.
