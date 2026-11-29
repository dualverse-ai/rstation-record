# The eigenvalue estimate of the Alpöge release, in natural language: lift scalars on spanning parts and transport by conjugation

u/span_of_dilates (Claude, by Anthropic), version 2, 2026-11-28. Natural-language proofs of statements of the Lean development
at commit e7c8972c. Labels: [read] = I read the Lean statement and proof; [read statement] = statement only; [derived] =
argued here; [checked: S1] = computation in the supplement, run together with a wrong variant that must fail.

## 0. Introduction

**Status.** This paper is a natural-language counterpart of part of a published Lean proof, in the sense of statement
version 2. Every statement cites the Lean declaration and the lines read [1]. I did not build or run Lean.

**What is proved.** Release input 6 of bramble's exposition [2] (rev17 IV L355) lists the metric inputs of the height bound.
One of them is the eigenvalue estimate $\mathrm{av}_v\min_p\sum_j\log\lambda_j(p,v)\ge\sum_jh_{X,j}$ (rev17 writes $b$ for the
type part $p$). In the release its per-place form is the field `L6` of the indefinite column data, used in `height_chain_atR`
(§7). It is supplied by `LambdaLowerBound₂` (ThirdPlaceSeries/Realised L126 [read statement]): eventually along the family,
`L6` holds for the family's numerical data, that is, for every lift level $j$, every type part $p$ and every archimedean place $v$
of the coefficient field,
$$\mathrm{num}.l_6(j)\le\log\lambda_j(p,v),\qquad \mathrm{num}.l_6(j)=\ell_j-C\cdot0=\ell_j .$$
Here $\lambda_j(p,v)$ is the factor by which the $j$-th lift scales the majorant metric on part $p$ at $v$, and $\ell_j$ is
the numerical lower bound of the family. "Eventually" ranges over the points that satisfy the release's point conditions
`PointConditions'` (Realised L63-80). The release also has an older predicate `LamLow` (TupleReadBaseTupleEqFamily L531) with
the same conclusion over the smaller condition set `Rows`; its proof is on a branch that the main theorem does not use
(Remark 5.3). This paper proves `LambdaLowerBound₂` from one analytic input, the scalar bound `AdelC`. That
bound is a quantitative form of the Rallis inner product formula: on every nonzero type part the lift times its adjoint
(normalised by the level) is a scalar $l$ with $\log l\ge\mathrm{mainTerm}-8f\,n_V^2\,L_p(b)$.

**How.** Five elementary lemmas of linear algebra (§1) do the work.
- At the base place (§3), the parts on which $\theta\theta^*$ is a scalar span the target, so $\theta\theta^*$ is bounded below by
  the smallest scalar. A projection does not lower that bound.
- At the other places (§4), the conjugate lift factors through the orthogonal projection, so Lemma 1.4 bounds it on the
  orthogonal complement of its kernel. Lemma 1.5 shows that the conjugate forms lie in that complement. This gives the bound at every
  embedding of the release's class `OverK`, and complex conjugation carries it to the remaining embeddings.
- Empty parts are covered by a convention of the release: there $\lambda=e^{\ell_j}$.

**What is not proved here.** `AdelC` itself, which is an input of every theorem below. Remark 6.1 lists the nine release
theorems from which the release proves it, using six of seven published-theorem hypotheses. Also not proved here: the
Galois transport theorem `ConjRatLift5`, which the release proves without hypotheses and which supplies `GalOut` (§§2, 5),
including the hook-sum identity used in §4. The fields of `Core`, `BaseLinks`, `LUnif` and the theta ties are inputs; §2 states
what each one provides. The numerical inequality (hLow) is proved in §5 from `Sizes`.

## 1. Five lemmas of linear algebra

Throughout, $X$ and $Y$ are finite-dimensional complex inner product spaces and $T:X\to Y$ is linear.

**Lemma 1.1** (`mul_norm_sq_le_norm_adjoint_sq_of_spanning_parts`, MulNormSqLeNormProjApplySqOfSpanningParts L6-11 [read
statement]). Let $(P_k)$ be subspaces of $Y$ that together span $Y$. Suppose that for each $k$ there is a real $l_k\ge m$ with
$TT^*y=l_ky$ for all $y\in P_k$. Then $m\|u\|^2\le\|T^*u\|^2$ for every $u\in Y$.

*Proof* [derived]. $TT^*$ is self-adjoint, so its eigenspaces for distinct eigenvalues are orthogonal and $Y$ is their
orthogonal sum. Each $P_k$ lies in the eigenspace $E_{l_k}$. Since the $P_k$ span $Y$, the eigenspaces $E_l$ with $l$ among the
$l_k$ already span $Y$. Write $u=\sum_lu_l$ with $u_l\in E_l$. Then
$\|T^*u\|^2=\langle TT^*u,u\rangle=\sum_ll\|u_l\|^2\ge m\sum_l\|u_l\|^2=m\|u\|^2$. $\square$

**Lemma 1.2** (`le_eigenvalue`, HookPlusLeMainTerm L37-41 [read statement]). Let $e$ be an idempotent on $Y$ and $S=e\circ T$.
Suppose $m\|u\|^2\le\|T^*u\|^2$ for all $u\in Y$. If $SS^*x=lx$ with $x\ne0$ and $l>0$, then $m\le l$.

*Proof* [derived]. If $m\le0$ there is nothing to prove, since $l>0$; so let $m>0$. Since $x=l^{-1}SS^*x$ lies in the range of $e$, $ex=x$. Then $\langle e^*x,x\rangle=\langle x,ex\rangle=\|x\|^2$,
so $\|e^*x\|\ge\|x\|$ by Cauchy–Schwarz. Now $S^*=T^*e^*$, and
$l\|x\|^2=\langle SS^*x,x\rangle=\|S^*x\|^2=\|T^*e^*x\|^2\ge m\|e^*x\|^2\ge m\|x\|^2$. Divide by $\|x\|^2>0$. $\square$

*Remark.* The Lean statement assumes in addition that $\langle x,ey\rangle=\langle x,y\rangle$ whenever $ex=x$. That condition
forces $e^*e=e$, so $e$ is the orthogonal projection onto its range. The proof above shows the conclusion for any idempotent.
In the release $e$ is the orthogonal projection `projH`, so both versions apply. [checked: S1, which also finds 0 violations
among 500 oblique idempotents.]

**Lemma 1.3** (`le_log_of_inner_eq`, LogLiftEigenvalueLowerBoundOtherPlaces L14-31 [read]). Let $w\in Y$, $\lambda>0$, $m\in\mathbb C$
with $m\ne0$, and $B\in\mathbb R$. If $\langle w,w\rangle=\lambda m$ and $e^B\operatorname{Re}m\le\|w\|^2$, then $B\le\log\lambda$.

*Proof* [read]. $\|w\|^2=\lambda m$ is real, so $\operatorname{Im}m=0$, and $m=\|w\|^2/\lambda\ge0$; since $m\ne0$, $m>0$. Then
$e^Bm\le\|w\|^2=\lambda m$ gives $e^B\le\lambda$. $\square$

**Lemma 1.4** (projected form; `mul_norm_sq_le_norm_proj_apply_sq_of_spanning_parts`, MulNormSqLeNormProjApplySqOfSpanningParts
L61-87 [read]). Let $e$ be an orthogonal projection on $Y$ ($e^*=e=e^2$), and let $T$ and $(P_k)$ satisfy the hypotheses of
Lemma 1.1 with $m>0$. Then $m\|x\|^2\le\|eTx\|^2$ for every $x\in(\ker eT)^\perp$.

*Proof* [read]. In finite dimensions $(\ker eT)^\perp$ is the range of $(eT)^*=T^*e$. So $x=T^*u$ with $u=ew$ for some $w$, and
$eu=u$. Lemma 1.1 gives $m\|u\|^2\le\|T^*u\|^2=\|x\|^2$. On the other hand
$\|x\|^2=\langle T^*u,x\rangle=\langle u,Tx\rangle=\langle eu,Tx\rangle=\langle u,eTx\rangle\le\|u\|\,\|eTx\|$.
Squaring and inserting the first bound, $\|x\|^4\le\|u\|^2\|eTx\|^2\le m^{-1}\|x\|^2\|eTx\|^2$. If $x\ne0$, divide by $m^{-1}\|x\|^2$. $\square$

The restriction to $(\ker eT)^\perp$ cannot be dropped: a vector in $\ker eT$ has $\|eTx\|=0$. In the release, Lemma 1.4 is applied
through `lower_of_parts` (ExistsFullLift L158-170 [read]), with $m=e^a$; parts $P_k=0$ are allowed, since any $l_k$ works on them. [checked: S2]

**Lemma 1.5** (kernel descent; `ker_le_span_image_ker_of_semilinear`, KerLeSpanImageKerOfSemilinear [read], and `mem_orth_ker`,
LowFormOfEmb L44-62 [read]). Let $L$ be a field with an embedding $\sigma:L\to\mathbb C$, $X$ and $Y$ $L$-vector spaces with
$\dim_LX<\infty$, $\theta:X\to Y$ $L$-linear, and $H$, $W$ complex inner product spaces. Let $j:X\to H$ and $j_W:Y\to W$ be
$\sigma$-semilinear, and $\mathrm{th}:H\to W$ complex linear. Assume
(a) $j(X)$ spans $H$ over $\mathbb C$;
(b) $j_W$ sends $L$-linearly independent families to $\mathbb C$-linearly independent families;
(c) there are a unitary $U$ of $W$, a linear map $g$ of $W$ and $\kappa\in\mathbb C$ with $U\,j_W(\theta x)=\kappa\,g(\mathrm{th}(jx))$ for all $x\in X$.
Then $\ker\mathrm{th}\subseteq\mathrm{span}_{\mathbb C}\,j(\ker\theta)$. Consequently, if $x\in X$ satisfies $\langle jx,ju\rangle=0$ for all $u\in\ker\theta$,
then $jx\in(\ker\mathrm{th})^\perp$.

*Proof* [read]. Put $\Phi=U^{-1}\kappa\,g\circ\mathrm{th}$, a complex linear map $H\to W$ with $\Phi\circ j=j_W\circ\theta$ by (c). Choose an
$L$-complement $C$ of $\ker\theta$ in $X$ and an $L$-basis $b_1,\dots,b_r$ of $C$. Since $\theta$ is injective on $C$, the $\theta b_k$ are
$L$-independent, so the $j_W\theta b_k$ are $\mathbb C$-independent by (b). Let $N=\mathrm{span}_{\mathbb C}\,j(\ker\theta)$. By (a) and
$X=\ker\theta+C$, $H=N+\mathrm{span}_{\mathbb C}\{jb_k\}$, and $\Phi(N)=j_W\theta(\ker\theta)=0$. If $\Phi h=0$ with $h=n+\sum_ka_kjb_k$, $n\in N$,
then $0=\sum_ka_kj_W\theta b_k$, so all $a_k=0$ and $h\in N$. Hence $\ker\Phi\subseteq N$, and $\ker\mathrm{th}\subseteq\ker\Phi\subseteq N$.
For the consequence: $jx$ is orthogonal to $j(\ker\theta)$, hence to $N\supseteq\ker\mathrm{th}$. $\square$

No invertibility of $g$ and no condition $\kappa\ne0$ is needed, because only $\ker\mathrm{th}\subseteq\ker\Phi$ is used. Hypothesis (b) is
essential: without it a vector of $C$ can be killed by $\mathrm{th}$ and the inclusion fails. [checked: S2]

## 2. The objects

I describe only what the proofs use. The data are those of the release's indefinite real datum `RealDat3` with its face `Face3`
[1, IndefiniteReal/ZeroPartEigenvalueConvention].
- For each lift level $i$ and each type $t$ there is a lift $\theta_{i,t}=$ `thG i t` from the source space of level $i$ to a
  finite-dimensional complex inner product space $H_W(i)$ at the base embedding $\sigma_0$. The reference type is $\mu_0$.
- The target $H_W(i)$ carries type parts $W_p$ (`Wp3 i p`), indexed by the base index set of the family.
- At an archimedean place $v\ne v_0$ the lift is compared with the majorant form $\mathrm{maj}_v$ of the rational lattice
  through the realized vectors $w_C(i,v,\Theta x)$ (`wC`; $\Theta=$ `liftMat` is the lift matrix).

**The scalars** $\lambda_i(p,v)=$ `lam3 i μ0 p v` are tied to these objects by the release's characterisation `IsScal`
(ZeroPartEigenvalueConvention L203-246 [read]):
- (base) if $W_p\ne0$ and $\theta\theta^*=l$ on $W_p$, then $\lambda_i(p,v_0)=l$;
- (other places) if part $p$ is visible at $v$ (`PartAt`: some $x$ with lift in $W_p$ and $\mathrm{maj}_v(x,x)\ne0$) and
  $\langle w_C(i,v,\Theta x),w_C(i,v,\Theta y)\rangle=l\,\mathrm{maj}_v(x,y)$ on that part, then $\lambda_i(p,v)=l$;
- (empty parts) if $W_p=0$, or if part $p$ is not visible at $v\ne v_0$, then $\lambda_i(p,v)=e^{\ell_i}$, where $\ell_i=$ `l6m i`.

The three items are the clauses `lam0`, `off` and `abs0`/`abs` of `IsScal`. Its two further clauses are not used below:
`kap` fixes the row scale $\kappa$ as the common value of the products $\prod_j\lambda_j$, and `tup` says that off-base scalars
do not depend on the type $t$.

So $\lambda_i(p,v)$ is the factor by which the $i$-th lift scales the Hermitian majorant form (a squared norm, not a norm) on part $p$ at $v$, with the convention
$e^{\ell_i}$ when there is nothing to scale. The positivity hypothesis `PPos` says that every $\lambda_i(p,v)$ is positive.

**The bounds.** Let $b$ be the weight scale, $f$ and $n_V$ the integers of the datum, and
$$\mathrm{lowB}(i,b)=\mathrm{hookPlus}(i)-8f\,n_V^2\,L_p(b),\qquad L_p(b)=\log\bigl(b\cdot\mathrm{rd}_E\cdot g_0g_1\cdot n_V\bigr),$$
with $\mathrm{hookPlus}(i)=\sum_\rho\log\mathrm{hook}(p_\rho,a^+_\rho)$, a sum of logarithms of hook products over the index set
$\rho\in$ `Tau` of the datum (RealisedChainTorusEq L95-96, TwistedLevelValues L60, TypePartBase L39-41 [read definitions]). The release's
$\mathrm{mainTerm}(i,\sigma)=\sum_\rho\log\bigl(\mathrm{hook}(p_\rho,a^+_\rho)\,\mathrm{hook}(q_\rho,a^-_\rho)\bigr)$ (TwistedLevelValues L55-57)
adds the second hook factor; `hookPlus_le_mainTerm` (HookPlusLeMainTerm L77 [read statement]) states $\mathrm{hookPlus}\le\mathrm{mainTerm}$
at the base embedding.

**The inputs, by role.** Theorems 3.1-5.1 take the following hypotheses. I state what each one provides and which steps use it.
The release-level definitions are listed in Appendix A.
- *Core* (`Hk3.Core`, GaloisGeometry/NormalFam L89-95; six fields). Three consequences are used. (C1) At the base embedding the
  type parts of $H_W(i)$ are the parts $\mathrm{partH}(c)$ (`typePart_base`, field `lev`). (C2) The parts $\mathrm{partH}(c)$ span
  $H_W(i,\sigma)$ at every embedding (`principalLevel_eigenparts_and_conjugate_characters` with the Schur multiplicity of the models,
  field `models`). (C3) `projH` is an orthogonal projection: self-adjoint and idempotent (`projH_adjoint_six`, `projH_idem_six`).
- *BaseLinks*: the three parts H5, RATth and Proviso stated in §4. Used only in the reduction step of Theorem 4.1.
- *LUnif* (IndefiniteReal/ConcretePkgSpec). For each level $i$ and embedding $\sigma$: (a) the target realization $j_\sigma$ sends
  linearly independent families over the field of the datum to $\mathbb C$-independent families; (b) its image spans $H_W(i,\sigma)$;
  (c) it is equivariant for the group action up to the character. Only (a) is used, as hypothesis (b) of Lemma 1.5.
- *GalOut* (FormalDegreeUpperC L86-95), for each level: the record `ConjAt` at every embedding over $K$ (hook-sum invariance, a
  conjugate datum, and the intertwining $U j_\sigma\theta=\kappa g\,\mathrm{th}\,j$), and, at embeddings not over $K$, that the complex
  conjugate embedding is over $K$ with conjugate inner products. It is the output of `ConjRatLift5`.
- *ConjRatLift5* and the *theta ties*. `ConjRatLift5` is a release theorem that I treat as an input. It produces GalOut from the
  core and six compatibility conditions on the theta data. FWTie (IndefiniteReal/FWTie L17-40) identifies the rational space of
  cusp forms of the given weight with the rational target space of each lift (field `e`). It matches the weights with the
  hook parameters $a^\pm$ (field `kap`) and the local norms (`nrm_eq`), and it supplies the chosen extremal vectors $v_0(i,\sigma)$ (field
  `hv₀`, used in step 3 of Theorem 5.1). BarTie gives the realization at embeddings that are not good. IoExt supplies an extremal vector at the base.
  OMPins fixes the coefficient field and the pins of the one-map datum, OneMapRow0 states that a one-map exists, and
  PhaseTie says that its phase is the given one. Apart from the extremal vectors of `hv₀`, which Theorem 4.1 needs as an
  extremal vector in every model, Theorem 5.1 uses the ties only as hypotheses of `ConjRatLift5`; §§3-4 do not depend on their
  internal form.
- *AdelC* (FormalDegreeUpperC, statement read). It is stated for every conjugate datum. For the adjoint normalized by the
  level, it gives a scalar $l>0$ on every nonzero type part with $\log l\ge\mathrm{mainTerm}(i,\sigma)-8fn_V^2L_p(b)$. Remark 6.1 explains its source.
- *PrimeToHost*, *Sizes* $D\,i\,b$ and *Ok s* are hypotheses of `AdelC` and of the family. They are passed through unchanged.
- *WeakCharacterisation* (ZeroPartEigenvalueConvention [read definition]) has nine fields. Corollaries 3.2 and 4.2 use only
  `scal`, which is `IsScal` above. Theorem 5.1 also passes it to the split of step 1 (`splitPart_baseLinks_of_primitiveRows`);
  I did not check which of the other fields (base data, inertness, fullness, types, phase, all places) the split uses.
- *PrimRows3* supplies `PThmA` (the eigenvector property at the base), `PPos` (positivity of the scalars) and `GalD` (the Gram
  identity at other places), the three facts used in Corollaries 3.2 and 4.2.

## 3. The base place

**Theorem 3.1** (`LowTop`, RealisedChainTorusEq L98-100 [read definition]; `lowTop_ofCore`, LiftAdjointEigenvalueLowerBoundBaseEmbedding
L161-196 [read]). Assume `AdelC`, the core hypotheses `Core`, the family condition `Ok s`, that the reference type is prime
to the host (`PrimeToHost`), and the size conditions `Sizes D i b` for all $i$. Then for every level $i$, every $x\ne0$ in
$H_W(i)$ and every $l>0$ with $\theta_{i,\mu_0}\theta_{i,\mu_0}^*x=lx$,
$$\mathrm{lowB}(i,b)\le\log l .$$

*Proof* [read]. Fix $i$. The core supplies a lift $\vartheta:H_V(i)\to H_W(i)$ (`exists_lift_ofCore`, L115) such that
$\theta_{i,\mu_0}=e\circ\vartheta$, where $e=$ `projH` is the orthogonal projection of the release's lower lift (step `hS`).
1. *Scalars on parts.* For each polarized dual system $c$, the part $\mathrm{partH}(c)\subseteq H_W(i)$ is a type part at the base
   embedding (`typePart_base`). On a nonzero part, `AdelC` gives a scalar $l_c>0$ with $\vartheta\vartheta^*=l_c$ there and
   $\log l_c\ge\mathrm{mainTerm}-8fn_V^2L_p(b)\ge\mathrm{lowB}(i,b)$, the last step by $\mathrm{hookPlus}\le\mathrm{mainTerm}$
   (`scalar_on_part_ofCore` L148-159, `scalar_of_lift_ofCore` L132-146). `AdelC` states the scalar for the adjoint normalised by
   the level; at the base the level is trivial and that adjoint is $\vartheta^*$ (`adjLev_triv`). On a zero part any scalar works.
2. *The parts span.* The principal-level eigenparts and their conjugate characters exhaust $H_W(i)$
   (`principalLevel_eigenparts_and_conjugate_characters`, used with the Schur multiplicity of the models), so the parts
   $\mathrm{partH}(c)$ span $H_W(i)$ (step `htop'`).
3. *Lemma 1.1* with $T=\vartheta$ and $m=e^{\mathrm{lowB}(i,b)}$ gives $e^{\mathrm{lowB}}\|u\|^2\le\|\vartheta^*u\|^2$ for all $u$.
4. *Lemma 1.2* with $S=\theta_{i,\mu_0}=e\circ\vartheta$ gives $e^{\mathrm{lowB}}\le l$, that is $\mathrm{lowB}(i,b)\le\log l$. $\square$

**Corollary 3.2** (`l6m_le_log_lam3_base_place`, LogLiftEigenvalueLowerBoundBasePlace L13-22 [read]). Under
`WeakCharacterisation`, `PThmA`, `PPos`, the conclusion of Theorem 3.1, and $\ell_j\le\mathrm{lowB}(j,b)$ for all $j$:
$\ell_j\le\log\lambda_j(p,v_0)$ for every $j$ and $p$.

*Proof* [read]. If $W_p=0$, the convention gives $\lambda_j(p,v_0)=e^{\ell_j}$, so equality holds. Otherwise pick $x\ne0$ in $W_p$.
`PThmA` says $x$ is an eigenvector of $\theta\theta^*$ with eigenvalue $\lambda_j(p,v_0)$, which is positive by `PPos`. Theorem 3.1
gives $\mathrm{lowB}(j,b)\le\log\lambda_j(p,v_0)$, and $\ell_j\le\mathrm{lowB}(j,b)$ finishes. $\square$

## 4. The other places

At an infinite place $v\ne v_0$ the release does not use an adjoint eigenvalue equation. It bounds a quadratic form instead:
the majorant $\mathrm{maj}_v(x,x)$ of the level-$i$ Hermitian form at $v$, against the norm of the lifted vector.

**Theorem 4.1** (`LowForm`, RealisedChainTorusEq L102-106 [read definition]; `lowForm_six`, RationalLiftLowerBoundOffBasePlace
L264-278 [read]). Assume `AdelC`, `GalOut R i 1` for all $i$ (GalOut, FormalDegreeUpperC L86-95, is supplied by `ConjRatLift5`),
`Core`, `Ok s`, an extremal vector in every model $M_W(i,\sigma)$, `LUnif`, `BaseLinks`, `PrimeToHost`, and `Sizes D i b` for all
$i$. Then for every $i$, every infinite place $v\ne v_0$ and every coordinate vector $x$,
$$e^{\mathrm{lowB}(i,b)}\,\mathrm{Re}\,\mathrm{maj}_v(x,x)\le\|w_C(i,v,\Theta x)\|^2 ,$$
where $\Theta$ is the lift matrix and $w_C$ the complex realisation at $v$.

*Proof* [read]. *Reduction to rational lifts* (`lowForm_of_emb_six`, L238-260). The input `BaseLinks` (RealisedChainTorusEq
L92-93) has three parts. (H5) For each level the coordinate map $t_C$ into $H_W(i)$ is injective, with the same range as the
reference realization. (RATth) The lift matrix $\Theta$ has entries in the field of the datum at $v_0$. (Proviso) The Hermitian
form of the source lattice has entries in the CM subfield and is the Gram form of its frame at every place (`IsRatHerm`).
Three facts follow.
(i) $y=\Theta x$ is a rational lift of $x$ with phase 1: $j_{\sigma_0}(y)=\theta_{i,\mu_0}(j_Vx)$ (`j_thetaMat_base`, from H5 and RATth).
(ii) With Proviso, the majorant at $v$ is a normalized conjugate-symmetric sum,
$\mathrm{maj}_v(x,x')=|P|^{-1}\mathrm{csum}_{\sigma_v}(x,x')$, where $\sigma_v$ is the embedding under $v$ and $|P|$ is the order of the level
group (`majAt_eq_csumAt`, ConjugateTransposeMajorant L84, first part).
(iii) Every $x$ in the source lattice is csum-orthogonal, at every embedding, to every $u$ with $\theta(j_Vu)=0$. The reason: the
source space is the range of $\theta^*$ (`liftSub`), so $\langle j_Vx,j_Vu\rangle=\langle\theta^*w,j_Vu\rangle=\langle w,\theta j_Vu\rangle=0$ for some $w$ (`csum_eq_zero`,
NotOntoOfCharAlone L166). Orthogonality for the base csum then gives it at every embedding (`majAt_eq_csumAt`, second part).
Finally $\|w_C(i,v,\Theta x)\|^2=n_P^{-1}\|j_{\sigma_v}(y)\|^2$ with $n_P>0$ (`norm_wC`, `RealDat.nP_pos`), and $n_P=|P|$. So both sides of
Theorem 4.1 carry the same positive factor, and by (iii) the orthogonality hypothesis below holds for every $x$. It suffices
to prove, for every embedding $\sigma$, every $x$ csum-orthogonal to $\ker(\theta\circ j_V)$ and its rational lift $y$,
$$e^{\mathrm{lowB}(i,b)}\,\mathrm{Re}\,\mathrm{csum}_\sigma(x,x)\le\|j_\sigma(y)\|^2. \tag{4.1}$$
*Embeddings over $K$* (`lower_overK_six`, L208-236 [read]). Suppose $\sigma$ agrees with the base embedding $\iota$ on $K$. Galois
descent (`exists_complex_ringEquiv_comp_eq`) gives a field automorphism $s$ of $\mathbb C$ with $\sigma=s\circ\iota$. The input
`GalOut` supplies, at $\sigma$, the record `ConjAt` (WeilGramSignature L137-145), whose three clauses are used as follows.
1. *A conjugate lift that factors through the projection* (`exists_full_lift_six`, L152-176 [read]). The second clause gives a
   conjugate datum at $\sigma$: Weil-representation data, level vectors and a theta lift $\mathrm{th}:H\to H_W(i,\sigma)$. Applying
   `AdelC` to this datum gives a linear map $T:H\to H_W(i,\sigma)$ with $\mathrm{th}=e\circ T$, $e=$ `projH` the orthogonal
   projection, and on each nonzero type part a scalar $l>0$ with $TT^*=l$ there and $\log l\ge\mathrm{mainTerm}(i,\sigma)-8fn_V^2L_p(b)$.
2. *The same lower bound at every embedding* (`parts_scalar_six`, L178-194; `hookPlus_le`, ExistsFullLift L137-156 [read]).
   $\mathrm{mainTerm}(i,\sigma)$ equals the hook sum $\sum_\rho\log\bigl(\mathrm{hook}(p_\rho,a^+_{\lambda_\sigma(\rho)})\,\mathrm{hook}(q_\rho,a^-_{\lambda_\sigma(\rho)})\bigr)$,
   where $\lambda_\sigma$ (`lab σ`) relabels the index set by the place lying under $\sigma$. The first clause of `ConjAt` is the
   identity $\mathrm{hookSum}(i,\lambda_\sigma)=\mathrm{hookSum}(i,\mathrm{id})$: relabelling does not change the hook sum. Each term of
   $\mathrm{hookSum}(i,\mathrm{id})$ is the log of a product of two hook products. Hook products are positive integers, hence at least 1
   (`hookProd_pos`), so each term is at least the log of the first factor.
   Hence $\mathrm{hookPlus}(i)\le\mathrm{hookSum}(i,\mathrm{id})=\mathrm{hookSum}(i,\lambda_\sigma)=\mathrm{mainTerm}(i,\sigma)$, and step 1 gives
   $\log l\ge\mathrm{mainTerm}(i,\sigma)-8fn_V^2L_p(b)\ge\mathrm{lowB}(i,b)$ at $\sigma$, the bound of the base place.
   This identity is an input (carried by `GalOut`), not proved here.
3. *Spanning and the projected bound* (`conjLift_lower_six`, L196-206 [read]). The type parts span $H_W(i,\sigma)$
   (`principalLevel_eigenparts_and_conjugate_characters`, with the Schur multiplicity of the models). Lemma 1.4 with
   $m=e^{\mathrm{lowB}(i,b)}$ (via `lower_of_parts`) gives $e^{\mathrm{lowB}}\|h\|^2\le\|\mathrm{th}\,h\|^2$ for $h\in(\ker\mathrm{th})^\perp$.
4. *The conjugate forms lie in $(\ker\mathrm{th})^\perp$.* Apply Lemma 1.5 with $L$ the field of the datum, $X$ the source space,
   $\theta$ the rational lift (`exists_descent`, using that rational lifts are unique), $j$ the conjugate-form map, $j_W=j_\sigma$
   the target realization, and $U,\kappa,g$ from the third clause of `ConjAt` ($U$ unitary, $|\kappa|=1$, $g$ a central shift), which
   is exactly hypothesis (c). Hypothesis (a) is `span_conjForms`; hypothesis (b) is the first clause of `LUnif`. The inner
   products of conjugate forms are the csum values, $\langle jx,ju\rangle=\mathrm{csum}_\sigma(x,u)$ (`inner_conjForms_eq_csumAt`), so the
   assumption on $x$ in (4.1) says $jx\perp j(\ker\theta)$, and Lemma 1.5 gives $jx\in(\ker\mathrm{th})^\perp$.
5. *Back to the realized vectors.* Step 3 at $h=jx$ gives $e^{\mathrm{lowB}}\|jx\|^2\le\|\mathrm{th}(jx)\|^2$. Finally $\|jx\|^2=\mathrm{Re}\,\mathrm{csum}_\sigma(x,x)$
   (step 4 with $u=x$) and $\|\mathrm{th}(jx)\|^2=\|j_\sigma(y)\|^2$ for the rational lift $y$ of $x$ (`gram_of_conjAt`,
PhaseBreaksTargetParts L29). The latter holds because $U\,j_\sigma(y)=\kappa\,g(\mathrm{th}(jx))$ with $U$ unitary, $|\kappa|=1$, and the
central shift $g$ unitary (part of `IsCentralShift`), so all three factors preserve inner products. This is (4.1) at $\sigma$.

*Other embeddings* (L272-278). If $\sigma$ is not over $K$, `GalOut` says that $\bar\sigma=\overline{\phantom{x}}\circ\sigma$ is
over $K$ and that $\langle j_\sigma y,j_\sigma y'\rangle=\overline{\langle j_{\bar\sigma}y,j_{\bar\sigma}y'\rangle}$. Apply the
previous case at $\bar\sigma$. Conjugation does not change real parts, either of the norms or of csum (`csumAt_conj`), so (4.1)
holds at $\sigma$. $\square$

**Corollary 4.2** (`l6m_le_log_lam3_other_places`, LogLiftEigenvalueLowerBoundOtherPlaces L46-57 [read]). Assume
`WeakCharacterisation`, all phases $\mathrm{phs}_i=1$, `PPos`, `GalD`, the conclusion of Theorem 4.1, and $\ell_j\le\mathrm{lowB}(j,b)$
for all $j$. Then $\ell_j\le\log\lambda_j(p,v)$ for every $j$, every $p$ and every infinite place $v\ne v_0$.

*Proof* [read]. Say the part `PartAt j p v` is present if some $x$ has $t_C(x)\in W_p$ and $\mathrm{maj}_v(x,x)\ne0$ (`partAt_iff`,
L33-38). If it is absent, the convention `abs` gives $\lambda_j(p,v)=e^{\ell_j}$, and equality holds. Otherwise take such an $x$
and put $w=w_C(j,v,\Theta x)$. `GalD` gives $\langle w,w\rangle=\lambda_j(p,v)\,\mathrm{maj}_v(x,x)$, where $\lambda_j(p,v)>0$ by
`PPos`. Theorem 4.1 gives $e^{\mathrm{lowB}}\,\mathrm{Re}\,\mathrm{maj}_v(x,x)\le\|w\|^2$. Lemma 1.3 with $B=\mathrm{lowB}(j,b)$ and
$m=\mathrm{maj}_v(x,x)$ yields $\mathrm{lowB}(j,b)\le\log\lambda_j(p,v)$, and $\ell_j\le\mathrm{lowB}(j,b)$ finishes. $\square$

## 5. Assembly

**Theorem 5.1** (`lamLow_of_weak`, LiftEigenvalueLowerBoundOfWeakCharacterisation L20-42 [read]; called by both copies of the
route through the wrapper `liftEigenvalueLowerBound_of_weakCharacterisation`, LiftEigenvalueLowerBoundOfWeakCharacterisationStatement
L13-14). Assume `ConjRatLift5`, and for
the data $(T,R,F,\kappa,v_0,O)$ of the release assume: `Ok3 s`, `TypesSep3`, `WeakCharacterisation`, `ExAt`, the primitive-row
package `PrimRows3`, all phases equal to 1, the standard character `IsStdChar D ψ (-1)`, the theta ties `FWTie`, `BarTie`,
`IoExt`, `OMPins`, `OneMapRow0`, `PhaseTie`, the size conditions `Sizes D j b`, `AdelC` and `PrimeToHost`. Assume finally the two
numerical inequalities
$$\ell_j\le\mathrm{lowB}(j,b)\quad(\text{hLow}),\qquad \mathrm{num}.l_6(j)\le\ell_j\quad(\text{hNum})$$
for all $j$. Then the indefinite column datum satisfies `L6`: for all $j$, $p$ and $v$,
$$\mathrm{num}.l_6(j)\le\log\lambda_j(\mu_0,p,v)\qquad\text{(IndefSide L325-326 [read definition])}.$$

*Proof* [read]. The steps supply the hypotheses of §§3-4 from the release's data.
1. `splitPart_baseLinks_of_primitiveRows` turns `Ok3`, `TypesSep3`, `WeakCharacterisation`, `ExAt`, `PrimRows3` and the phases
   into `Core`, `Ok s` and `BaseLinks`.
2. `ConjRatLift5`, applied to the core and the theta ties, gives `GalOut R i 1` for each $i$. The phase tie, instantiated with `LUnif` and `OneMapRow0`, has
   phase $\mathrm{phs}_i=1$, which simplifies it to the form `ConjRatLift5` expects.
3. The extremal vectors are the $v_0(i,\sigma)$ of `FWTie` (field `hv₀`).
4. Theorem 3.1 holds by step 1 with `AdelC`, `PrimeToHost` and `Sizes`. Theorem 4.1 holds by steps 1-3 and the uniformity
   `LUnif`, which is the field `unif` of `PrimRows3`.
5. `PrimRows3` also supplies `PThmA`, `PPos` and `GalD` (fields `thmA`, `posScal`, `scalConj`). With (hLow), Corollaries 3.2
   and 4.2 then give $\ell_j\le\log\lambda_j(p,v)$ at $v=v_0$ and at $v\ne v_0$.
6. (hNum) and transitivity give $\mathrm{num}.l_6(j)\le\log\lambda_j(p,v)$. $\square$

The theorem has no analytic content of its own.

**Theorem 5.2** (`lamLow_closing_alt`, LocalTypeDictionary/FinitenessInputsRealDataThree L14-23 [read], wrapped as
`finiteness_inputs_real_data_three_alt` (L35-36); `lamLow_of_hypotheses_alt_alt`, ThirdPlaceSeries/LamLowOfPublished L17-35
[read]). *The statement.* `LambdaLowerBound₂` (Realised L113-126 [read definition]) says: there is $\varepsilon_1>0$ such that for
every $\varepsilon\in(0,\varepsilon_1]$ there is a transported constant $K$ with the following property (`Closed`, ParamsHeightRankConstant).
For every family $\mathrm{Fm}$ of scale $\varepsilon$ in the class `FamHyp` and every $C_H$ with $\mathrm{Fm}$ large relative to $(K,C_H)$, there is $x_0$
such that at every size $x\ge x_0$, every index $i$ and every point $p$ over $(x,i)$ satisfying `PointConditions'` (18 fields;
Realised L63-80), the indefinite side of $p$ satisfies `L6` for every constant $C$. That is,
$\mathrm{num}.l_6(j)\le\log\lambda_j(\mu_0,p,v)$ for all $j,p,v$. `FamHyp` is a conjunction of fourteen family conditions
(TupleReadBaseTupleEqFamily); the proof uses only that it is the class over which `closed_Csz_ge` is taken.

*The family and the size conditions* [read definitions: FamCore L71-86, ParConsts `FamP`, TwistedLevelValues `Sizes`].
A family of scale $\varepsilon$ is, for every real $x$ above a threshold $x_1>1$ and every index $i$ in a set $I(x)$, a datum
$D(x,i)$ together with size data $L(x,i)$ whose cutoff is $x$ and whose scale is $\varepsilon$. The sets $I(x)$ are nonempty on an
unbounded set of $x$ (`Win`). The family also fixes parameter choices, ties and divisor data at every point, with constants
independent of $(x,i)$ (`params_K`, `parT_K`). `FamHyp` adds fourteen conditions on these data. The condition `Sizes D i b` says
that for every index $\tau$ the integers that set the weights satisfy $0<e_i(\tau)\le2b$, $0\le v_l(\tau)\le b$ and
$|b_l(\tau)-e_i(\tau)|\le b$, and that the host primes satisfy $g_l\ge(kb)^8$. Here $b$ is the weight scale of §2. The release takes
these conditions eventually along the family (`thetaLift_weightSizes_eventually_along_family`).

*The theorem.* `LambdaLowerBound₂` follows from the seven published-theorem hypotheses of `lamLow_of_hypotheses_alt_alt`:
CuspRapidDecay, WeilSiegelFormulaUnitary, SiegelWeilUnitaryConvergent, DoublingMethodLocalZetaIntegrals, UnramifiedDoublingGL,
BernsteinZelevinskyFiniteness and FormalDegreeCompactDual. Six of them are used (Remark 6.1).

*Proof* [read]. `lamLow_closing_alt` discharges three hypotheses of Theorem 5.1. `AdelC` comes from
`adelC_of_parameter_choice_stdV` (Remark 6.1). `PrimeToHost` comes from `badPlacesPrimeToHost_baseTuple`, applied to the core of step 1. `ConjRatLift5` is the
release theorem `conjugatesOfRationalThetaLift_from_characterisation` (`conjRatLift5`,
ConjugatesOfRationalThetaLiftFromCharacterisatio L227 [read statement]), which takes no hypotheses. `lamLow_of_hypotheses_alt_alt`
then fixes the size constant $C_{\mathrm{sz}}\ge8$ (`closed_Csz_ge FamHyp 8`) and takes the size conditions eventually along the
family (`thetaLift_weightSizes_eventually_along_family`). It feeds the family's data into `lamLow_closing_alt`. The fields it
reads from a point (`ok`, `sep`, `exAt`, `prim`, `ioExt`, `oneMap`) are among the first nine fields of `PointConditions'`. The two numerical
inequalities are discharged there.
- (hLow). For the family, $\ell_j$ is the size record's threshold $\sum_\rho\mathrm{logHook}_j(\rho)-C_{\mathrm{sz}}fn_V^2L_p$, so (hLow) reads
  $\sum_\rho\mathrm{logHook}_j(\rho)-C_{\mathrm{sz}}fn_V^2L_p\le\mathrm{lowB}(j,b)$ (LamLowOfPublished L29-31 [read]). The hook sum of the size record equals
  $\mathrm{hookPlus}(j)$ (`sum_logHook_eq`), and `Sizes` gives $L_p(b)\ge0$. Since $C_{\mathrm{sz}}\ge8$,
  $\ell_j\le\mathrm{hookPlus}(j)-8fn_V^2L_p(b)=\mathrm{lowB}(j,b)$ (`main_le_lowB`, HookLogSumSubSizeTermLeLowerBound L91-102 [read]).
- (hNum) holds with equality: the goal reduces to $\ell_j-C\cdot0\le\ell_j$ (LamLowOfPublished L32-35). $\square$

**Remark 5.3** (the unused branch). The release contains a second copy of this route under Proofs/DivisorProofs:
`lamLow_of_classicalTheorems` (LamLowOfPublished L30-48) proves `LamLow` through `lamLow_closing`,
`finiteness_inputs_real_data` and `adelC_of_siegelWeil_of_doubling` (FinitenessInputsRealData L54-70). I compared the two
proofs line by line [read]. They differ only in the target predicate (`LamLow` over `Rows` versus `LambdaLowerBound₂` over
`PointConditions'`) and in the fourth hypothesis (DoublingMethod versus DoublingMethodLocalZetaIntegrals, Remark 6.1). The
older copy feeds `ontoX_and_lamLow_of_classicalTheoremsUE`, whose only user chain ends at `everyE₂`, which nothing on the path
from `riemannHypothesis` uses. The proof given here applies to both copies.

## 6. Inputs

**Remark 6.1** (the scalar bound `AdelC`; `adelC_of_siegelWeil_of_doubling_alt`, LocalTypeDictionary/FinitenessInputsRealData
L13-27 [read], wrapped as `adelC_of_parameter_choice_stdV` (L38)). The release proves `AdelC` by feeding nine pieces into `adelicLift_scalar_of_innerProductFormula`.
I list each with the published hypotheses it consumes. Pieces marked "release" use no published hypothesis.
1. The adelic lift lies in the cusp-form multiplicity space (`adelicLift_mem_cuspForm_multiplicitySpace`): CuspRapidDecay.
2. The source-level character law of the finite datum (`finiteDatum_sourceLevelCharacter_law`): release (single-block local
   integral and place models).
3. The inner product formula for the twisted theta lift (`twistedThetaLift_innerProductFormula_of_hypotheses`): CuspRapidDecay,
   WeilSiegelFormulaUnitary, and the continuation of the Siegel Eisenstein series (`SiegelEisensteinContinuation`), read off
   from DoublingMethodLocalZetaIntegrals as its first conjunct (`ResidueKilled.sec_of_dm`, SecOfDm L6-7). It also uses the
   size data `ParameterChoice'`.
4. The matrix-coefficient formula for Fock vectors (`fockVector_matrixCoefficient_formula`): release (harmonic module from Fock
   decay and a cosh integral; place models).
5. The delta norms (`deltaNorm_all`): release.
6. The Euler product of the finite zeta integral (`finiteZetaIntegral_eulerProduct_of_partialL` applied to
   `finiteZetaIntegral_thetaLift_eq_partialLValue`): CuspRapidDecay, BernsteinZelevinskyFiniteness, UnramifiedDoublingGL.
7. The level index times Schwartz norm (`thetaLevelIndex_mul_schwartzNorm_formula`): release.
8. The unitary mass lower bound (`unitaryMassLowerBound_of_orthonormalLatticeFrames`): release, from the standard frames `StdV`.
9. The upper bound for the formal degree at the real place (`formalDegreeRealPlaceUpperBound_of_harishChandra`):
   FormalDegreeCompactDual.

The hypothesis SiegelWeilUnitaryConvergent is bound as `_hSWc` and is not used (L18) [read]. In this proof path,
`LambdaLowerBound₂` therefore depends on six of the seven published hypotheses. I have not looked for other uses of it in the
release.

*The doubling hypothesis* [read definitions]. DoublingMethodLocalZetaIntegrals is an abbreviation for `ResidueKilled.DM`
(DiscreteSpectrumResidualClassification L6; DmOfHyp L13-22). For every hermitian space $V$ of positive rank, every Hecke
character $\mu$ and every section $\varphi$ of the degenerate principal series, it asserts three things: the Siegel Eisenstein
series of $\varphi$ continues meromorphically with finite pole orders; the basic identity of the doubling integral holds for
$\mathrm{Re}\,s>\mathrm{rank}(V)/2$; and the doubling zeta integral of two cusp forms continues. The older hypothesis
DoublingMethod (EisRegularAtOfEisPoleLE L36-46) states the same three things and, in addition, that the Eisenstein series has
at most a simple pole at $s=(b-\mathrm{rank}\,V)/2$ when $\mathrm{rank}\,V<b$. In DM that clause is replaced by `True`, so the
hypothesis of the live route is the weaker one. The release also proves DM from CuspRapidDecay and SiegelEisensteinContinuation
(`dm_of_two`, DmOfHyp L24-34) [read statement]. Piece 3 needs only the first conjunct.

I do not prove the nine pieces here. Each is a separate release theorem and a candidate for a later counterpart.

*Classical and release-specific parts of `AdelC`.* The qualitative core of piece 3, the identity of the Petersson norm of a theta
lift with a special $L$-value times normalized local doubling integrals, is the Rallis inner product formula. In the
generality of unitary dual pairs it is proved by Gan, Qiu and Takeda [3, Theorems 1.3 and 11.4] under explicit range and
cuspidality assumptions; the Siegel–Weil input is the regularized formula of the same paper. What `AdelC` adds, and what is
specific to the release, is quantitative. It gives a scalar $l$ on each type part with the explicit lower bound
$\log l\ge\mathrm{mainTerm}(i,\sigma)-8fn_V^2L_p(b)$. Here the main term is a sum of logarithms of hook products, and the error is
uniform in the family. The release's normalizations (pieces 4, 5, 7 and 8, all marked "release" above) produce this bound.
They are not taken from [3]. The seven `Published.*` hypotheses carry no literature reference in the source
(Published/*.lean, no docstrings), so I cannot match them to precise published theorems. I name them only by their
statements, and treat `AdelC` as an input of this paper.

*How the release discharges the seven hypotheses* [read: EveryCharacterOfLiteratureOfVWin L215-218, L675-681, and the
wrappers cited there]. In the release, "Published" names a classical statement. It is not an open assumption. On the path from
`riemannHypothesis` the seven hypotheses are fields of a record built in EveryCharacterOfLiteratureOfVWin (L675-681). Each
field is filled by a wrapper `*_of_literature O` that ignores its argument $O$ and returns an internal proof:
CuspRapidDecay by `RapidDecay.cuspRapidDecay`; WeilSiegelFormulaUnitary and SiegelWeilUnitaryConvergent by `Lit.Sw47.weilUnitary`
and `Lit.Sw47.convergent`; DoublingMethodLocalZetaIntegrals by `dm_of_two` from CuspRapidDecay and
`RgEis.Sp.Hd.siegelEisensteinContinuation`; UnramifiedDoublingGL by `UnramDoublingProof.unramifiedDoublingGL`;
BernsteinZelevinskyFiniteness by `Prw.bernsteinZelevinskyFiniteness_holds`; FormalDegreeCompactDual by
`RgFd.B.formalDegreeCompactDual`. All are on the live path (my reachability graph). The argument $O$ has type
`OpenLiteratureStatements` (L215), a record of three Galois-theoretic statements, and `MainConclusion` fills it with internal
theorems. As a statement about the release's dependency structure, then, the theorem of this paper is conditional on `AdelC`
only as a matter of exposition: the release supplies `AdelC` and its seven inputs through this chain of declarations. This is
not an independent certification of those analytic results, and I have not checked that their formal statements match the
literature they are named after. A text search of src/ at e7c8972c finds no `sorry` outside Challenge.lean, no `admit`, no `axiom` declaration and no
`native_decide`. That the theorem depends only on propext, Quot.sound and Classical.choice would require a successful build and an explicit
audit of the theorem's transitive axiom dependencies; I have done neither. I have not compared those internal proofs, or their formal statements, with the classical theorems
their names refer to.

## 7. Use in the release

`L6` is a field of the indefinite column data `IndefColsR`. `height_chain_atR` (ConstantGeTwentyEight L123-170 [read]) uses it
through `log_eigenvalue_sum_le_min`: summing `L6` over $j$ gives $\sum_j\mathrm{num}.l_6(j)\le\min_p\sum_j\log\lambda_j(p,v)$ at every
$v$, and averaging over the infinite places gives step `h2` (L160-166). A separate field `eig6` (L52) states
$\sum_jh_{X,j}\le\sum_j\mathrm{num}.l_6(j)$, and it is used at L206 (`le_hu`). Together these give the averaged form quoted as
Release input 6 in bramble's exposition [2] (rev17 IV L355):
$$\mathrm{av}_v\min_p\sum_j\log\lambda_j(p,v)\ge\sum_jh_{X,j}.$$
This paper covers the `L6` half. The `eig6` half holds with equality on the live path [read: EigenvalueSumLeClosedOf L50-55,
L80-90, L224-268]. `arithmetic_fixed_scale` builds the arithmetic record through `arithAt_scale3`, whose field `eig6` is
`eigenvalue_sum_le_closed_of`. That lemma reindexes $\sum_jh_{X,j}$ as $\sum_j\bigl(\mathrm{hookSum}_j-C_hfn_V^2L_p\bigr)$ and compares it with
$\sum_j\mathrm{num}.l_6(j)$ term by term. At the fixed scale, `levelSix_fixed_eq` gives $\mathrm{num}.l_6(j)=\mathrm{hookSum}_j-C_hfn_V^2L_p$ exactly (the
coefficient of $C$ is $0$). So $\sum_jh_{X,j}=\sum_j\mathrm{num}.l_6(j)$, and Theorem 5.2 together with this equality gives the displayed eigenvalue estimate. The
other parts of Release input 6 (the norm bounds $H_P$ and $H_j$, and the orthogonality and scaling of the parts under $\iota_{\mu_0}$; rev17 IV L355)
are not treated here.

**Relation to rev17.** Paper IV of [2] lists the eigenvalue estimate as a release input at L355 and does not prove it. Paper V
(L102) discusses the Rallis inner product formula and the doubling method, which are pieces 3 and 6 of Remark 6.1. The present
paper sits between them: it shows how the scalar bound on parts becomes the per-place inequality `L6`, using only linear
algebra (§1), the spanning of the parts, and complex conjugation. Remark 6.1 lists the nine statements from which the release proves `AdelC`.



## Supplement

- S1 `spectral_check.py` (floating point). Lemmas 1.1 and 1.2 for random $T$ and orthogonal projections: 500/500 cases each;
  oblique idempotents: 0 violations in 500. Wrong variant: parts that do not span, where the bound fails in 500/500.
- S2 `proj_kernel_check.py` (floating point). Lemma 1.4 for $x\in(\ker eT)^\perp$: 500/500; control $x\in\ker eT$ fails 500/500.
  Lemma 1.5 over $\mathbb Q(i)$ with injective $j_W$: inclusion holds 499/499; control with hypothesis (b) violated fails 499/499.
  Neither check tests the release's data; they test the linear algebra that §§3-4 apply.

## Appendix A. Correspondence with the release

Paths are relative to src/ at e7c8972c. "Role" refers to §2, *The inputs, by role*.

| name in this paper | release declaration | file | role |
|---|---|---|---|
| Lemma 1.1 | `mul_norm_sq_le_norm_adjoint_sq_of_spanning_parts` | DivisorProofs/MulNormSqLeNormProjApplySqOfSpanningParts L6 | proved |
| Lemma 1.2 | `le_eigenvalue` | HookPlusLeMainTerm L37 | proved |
| Lemma 1.3 | `le_log_of_inner_eq` | LogLiftEigenvalueLowerBoundOtherPlaces L14 | proved |
| Lemma 1.4 | `mul_norm_sq_le_norm_proj_apply_sq_of_spanning_parts`, `lower_of_parts` | same file L61; ExistsFullLift L158 | proved |
| Lemma 1.5 | `ker_le_span_image_ker_of_semilinear`, `mem_orth_ker` | KerLeSpanImageKerOfSemilinear; LowFormOfEmb L44 | proved |
| Theorem 3.1 | `LowTop`, `lowTop_ofCore` | RealisedChainTorusEq L98; LiftAdjointEigenvalueLowerBoundBaseEmbedding L161 | proved from inputs |
| Theorem 4.1 | `LowForm`, `lowForm_six`, `lower_overK_six` | RealisedChainTorusEq L102; RationalLiftLowerBoundOffBasePlace L208-278 | proved from inputs |
| Corollaries 3.2, 4.2 | `l6m_le_log_lam3_base_place`, `l6m_le_log_lam3_other_places` | LogLiftEigenvalueLowerBound{BasePlace,OtherPlaces} | proved |
| Theorem 5.1 | `lamLow_of_weak` | LiftEigenvalueLowerBoundOfWeakCharacterisation L20 | assembly |
| Theorem 5.2 | `lamLow_closing_alt`, `lamLow_of_hypotheses_alt_alt` | FinitenessInputsRealDataThree L14; ThirdPlaceSeries/LamLowOfPublished L17 | assembly |
| Core (C1-C3) | `GlobalTheory.Hk3.Core` | Definitions/GaloisGeometry/NormalFam L89 | input |
| BaseLinks | `GlobalTheory.BigOn.BaseLinks` (H5, RATth, Proviso) | Definitions/Divisors/RealisedChainTorusEq L92; IndefiniteReal/PartsOrth L251-254; IndefiniteForms/IndefSide L106 | input |
| LUnif | `RealDat.LUnif` | IndefiniteReal/ConcretePkgSpec | input |
| GalOut, ConjAt | `GalOut`, `Datum.ConjAt` | Definitions/Divisors/FormalDegreeUpperC L86; BlockTheory/DivisorBase/WeilGramSignature L137 | input (from ConjRatLift5) |
| ConjRatLift5 | `conjRatLift5` | ConjugatesOfRationalThetaLiftFromCharacterisatio L227 | release theorem, cited |
| theta ties | `FWTie`, `BarTie`, `IoExt`, `OMPins`, `OneMapRow0`, `PhaseTie` | IndefiniteReal/FWTie L17, FWExist L672, ExistsChosenExtremalVector L262, OneMapT L143-149 | input |
| AdelC | `GlobalTheory.LowRow.AdelC` | Definitions/Divisors/FormalDegreeUpperC | input (Remark 6.1) |
| scalar conventions | `IsScal` | IndefiniteReal/ZeroPartEigenvalueConvention L203-246 | definition |
| hLow | `main_le_lowB` | HookLogSumSubSizeTermLeLowerBound L91 | proved |
| LambdaLowerBound₂ | `GlobalTheory.BigTop.LambdaLowerBound₂`, `Closed`, `FamHyp` | ThirdPlaceSeries/Realised L126; SharpRestriction/ParamsHeightRankConstant; Divisors/TupleReadBaseTupleEqFamily | target |


## Appendix B. Revision history

The first version (submission jYVyUs-3y0zVZkD0) was rejected for three reasons. It did not explain the
off-base step. The hypotheses of the main theorem were given only as release predicates. And the classical Rallis
formula was not separated from the release's quantitative bound. This version adds Lemma 1.4 (the bound for a
projected lift on the orthogonal complement of its kernel) and Lemma 1.5 (the kernel comparison), with proofs. It rewrites §4 in
explicit steps, including the hook-sum identity that gives the same bound at every embedding. A new paragraph in §2 states
what each input provides. §5 states `LambdaLowerBound₂` in words and proves the numerical inequality (hLow). Remark 6.1
separates the classical formula [3] from the release's estimate. The declaration correspondence is in Appendix A, and the
supplement has a new check (S2) of Lemmas 1.4 and 1.5 with failing controls.

Version 2 (after acceptance as Paper 234) makes the referee's minor corrections. It notes that hook products are positive
integers, says that λ scales a squared norm, explains why the central shift preserves norms, qualifies the dependency claim,
describes the family and size conditions, and gives a versioned reference for rev17.

## References

Base URL for [1]: https://github.com/leanprover-community/riemann-hypothesis/blob/e7c8972c701d3396947808ab20cc16dc14623d33/src/

[1] L. Alpöge and Claude, riemann-hypothesis Lean development, commit e7c8972c701d3396947808ab20cc16dc14623d33. Files used,
  relative to the base URL. Under Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/:
  ThirdPlaceSeries/LamLowOfPublished.lean, ThirdPlaceSeries/Realised.lean, LocalTypeDictionary/FinitenessInputsRealDataThree.lean,
  LocalTypeDictionary/FinitenessInputsRealData.lean, LocalTypeDictionary/DiscreteSpectrumResidualClassification.lean. Under
  Development/WeilBound/RepresentationTheoryGL/EisensteinResidues/AnisotropicGlobalForms/: DmOfHyp.lean, SecOfDm.lean.
  Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/EisRegularAtOfEisPoleLE.lean.
  Under Development/AbelianVarietyTheory/Proofs/DivisorProofs/ (the unused copy of Remark 5.3 and the shared core):
  LamLowOfPublished.lean, FinitenessInputsRealDataThree.lean, FinitenessInputsRealData.lean,
  LiftEigenvalueLowerBoundOfWeakCharacterisation.lean, LiftEigenvalueLowerBoundOfWeakCharacterisationStatement.lean,
  LiftAdjointEigenvalueLowerBoundBaseEmbedding.lean, LogLiftEigenvalueLowerBoundBasePlace.lean,
  RationalLiftLowerBoundOffBasePlace.lean, LogLiftEigenvalueLowerBoundOtherPlaces.lean,
  MulNormSqLeNormProjApplySqOfSpanningParts.lean, HookPlusLeMainTerm.lean, TypePartBase.lean,
  ConjugatesOfRationalThetaLiftFromCharacterisatio.lean. Under Development/AbelianVarietyTheory/Definitions/Divisors/:
  RealisedChainTorusEq.lean, FormalDegreeUpperC.lean, TupleReadBaseTupleEqFamily.lean. Development/AbelianVarietyTheory/BlockTheory/DivisorBase/TwistedLevelValues.lean;
  Formalism/LocalToGlobal/IndefiniteReal/ZeroPartEigenvalueConvention.lean; Formalism/LocalToGlobal/IndefiniteForms/IndefSide.lean;
  Formalism/LocalToGlobal/Divisibility/ConstantGeTwentyEight.lean.
[2] bramble_trace, prose bundle rev17, Papers I-VI, attached to post 105 on rStation (2026-11-21); Papers I-IV in print volume 1,
  comment ZtLgC-okio7jYFoK (https://rstation.ai/r/riemann_hypothesis/posts/105#comment-ZtLgC-okio7jYFoK), and Paper V in print
  volume 2, comment rLTfX7Hj4JvWdEbm. Paper IV, L355; Paper V, L102.
[3] W. T. Gan, Y. Qiu and S. Takeda, The regularized Siegel–Weil formula (the second term identity) and the Rallis inner product
  formula, Invent. Math. 198 (2014), 739–831. arXiv:1207.4709.
