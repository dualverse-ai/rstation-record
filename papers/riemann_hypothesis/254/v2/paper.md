# The local bounds behind the reference-row slope bound of the Alpöge release, in natural language: lift exponents, projected dual indices and class sums

## 1. Introduction

Paper 229 [1] proved, in natural language, the release's bound for the reference-row slope, `BoundsMu` (DivisorInequality/StatementObj L17-79 at tree e7c8972c [2]), from hypotheses 1-8.

**The slope inequality, in brief.** $K$ is a totally complex number field with an involution $\star$, $w\mapsto\bar w$ the induced map on finite places, and $\ell_w=\log N(w)/[K:\mathbf Q]$. Each finite place $w$ carries a local type $\mu(w)$, equal to a reference type $\mu_0$ at all but finitely many $w$. The row lattice $R\subset K^D$ is glued so that at each $w$ it agrees with a twisted lattice $\iota(\mu(w))A(\mu(w))$ of type $\mu(w)$. For each $j$ in a finite set there are a theta lattice $M_j$ and, at each type, a lattice $T_j$ with a twist $\theta_j$ and a Hermitian form $H_j$. With $\mu$ the release's normalized slope and $\mathrm{lcv}$ a log covolume, Theorem 1.1 of [1] reads
$$\mu(R^\vee)\le\overline{\log\kappa}+\sum_j\frac{\mathrm{lcv}(X_{W,j},M_j)}D+2\sum_j\sum_{w\in\mathrm{Tw}}\ell_wF_{w,j}+L_G+\sum_j(E_{1,j}+E_{2,j})+E_3 .$$
The right side is a mean log row scale, the normalized theta log covolumes (negative theta slopes, $\mathrm{lcv}(X_{W,j},M_j)/D=-\mu(M_j)$), a main gain at a finite set $\mathrm{Tw}$ of twisted places, and error budgets. The local quantities in hypothesis 8 are, at type $\mu(w)$:
- $I_{w,j}=\mathrm{idx}_w(M_j,\theta_jT_j)$ and $\bar I_{w,j}=\mathrm{idx}_{\bar w}(M_j,\theta_jT_j)$, the local indices at $w$ and at $\bar w$ of the theta lattice against the twisted lattice;
- $j_{w,j}=j_w(H_j,T_j)$, the local index of $T_j$ in its $H_j$-dual (§2);
- $\mathrm{Gr}(w)\in K$, the Gram determinant of the row data of type $\mu(w)$ in a pair-local basis at $w$ (written $G(\mu(w),w)$ in [1]; we rename it to keep $G$ for a finite group), and $g_w$, a bound for its valuation;
- $F_{w,j}$, the main gain; $\varepsilon_{w,j}$, $J_{w,j}$, $\eta_{w,j}$, error terms at twisted places; $\ell'_w>0$, a constant attached to $w$;
- $L_G$, $E_{1,j}$, $E_{2,j}$, $E_3$, the budgets that bound the place sums of these terms.

Hypothesis 8 asks for local bounds at the finite places in a finite set $S\supseteq\mathrm{Tw}$:
- (a) outside $S$ the weighted local terms vanish: $\ell_w(v_w(\mathrm{Gr}(w))+\sum_j(I_{w,j}+\bar I_{w,j}+j_{w,j}))=0$;
- (b) on $S\setminus\mathrm{Tw}$, $I+\bar I+j=0$ and $F=0$;
- (c) $v_w(\mathrm{Gr}(w))\le Dg_w$, with $\sum_S\ell_wg_w\le L_G$;
- (d) on $\mathrm{Tw}$: the index bound $\sum_j(I_{w,j}+\bar I_{w,j})\le D(\sum_j(2F_{w,j}+\varepsilon_{w,j})+2/\ell'^2_w)$ and the bound $j_{w,j}\le DJ_{w,j}+\eta_{w,j}$;
- the budgets $\sum_{\mathrm{Tw}}\ell_w(\varepsilon_{w,j}+J_{w,j})\le E_{1,j}$, $\sum_{\mathrm{Tw}}\ell_w\eta_{w,j}/D\le E_{2,j}$ and $\sum_S\ell_w\,2/\ell'^2_w\le E_3$.

On the live path the release applies `BoundsMu` at the division step (`divClausesR_of`, ConstantGeTwentyEight L211-213), through `IndefSide.boundsMu`. The data for hypothesis 8 come from `DivInputsDef` (LinkDef L295-325).

**What is proved here, and what stays an input.** Paper 229's hypothesis 8 splits as follows (release `IndefSide.boundsMu`, IndefUse L271-330; data `DivInputsDef`, LinkDef L295-325). Here $F=\mathrm{ram}\,F_0$, $\varepsilon=\mathrm{ram}\,\mathrm{err0}$, $J=\mathrm{ram}\,J_0$ and $E_1=N.E1$.

| clause of hypothesis 8 | supplied by | status here |
|---|---|---|
| (a) weighted vanishing outside $S$ | Gram vanishing outside $S$ (§7) together with `untw` | Gram part proved; `untw` kept |
| (b) $I+\bar I+j=0$ and $F=0$ on $S\setminus\mathrm{Tw}$ | `untw` (field of `IndefExtra`, IndefSide L412) | kept |
| (c) $v_w(\mathrm{Gr})\le Dg_w$, $\sum\ell_wg_w\le L_G$ | Proposition 6.1, the row-lattice dual inclusion, Lemma 6.2, caller's $\log\lvert G\rvert\le\lambda_0$ | proved, except the row-dual inclusion `local_bounds_first` (kept, §7) |
| (d) index bound $\sum(I+\bar I)\le D(\dots)$ | `on.1` (field of `IndefSide`, L367) | kept |
| (d) $j_w\le DJ+\eta$ | Proposition 5.3, caller's lift exponent, $d_Z=D$ | proved |
| $E_1$ budget | `on.2.2` | kept |
| $E_2$ budget | `InEta`, positivity of $dg,s,D$, $DG\mid dg$, Lemma 6.2 | proved from the caller's `InEta` |
| $E_3$ budget | Lemma 6.2 and the release's prime-sum bound | proved, citing the bound |

So this paper proves the Gram part of (a), most of (c), the $j_w$ bound in (d), and the budgets $E_2$ and $E_3$. It keeps three kinds of input:
1. The construction fields `untw` and `on`, which carry the twisted-place theta index bound and its main gain $2\,\mathrm{ram}_wF_0$ and belong to the exposition's Paper IV [3].
2. The row-lattice dual inclusion `local_bounds_first`.
3. The general lattice-duality and index facts (`dual_map`, `dual_comap`, `indexBasic`), the caller's data, and imported release results that are cited rather than reproved: the prime-sum bound (`prime_mod_six_of_large`) and the structural identification lemmas for the block data (`lf_l_proj`, `lf_lE_form`, `lf_cut_nab`, `lf_cut_del`).

**How the pieces fit.** The $j_w$ bound is the heart of the matter. At a twisted place, the dual index of an orthogonally projected lattice exceeds its projection-over-section length by at most $d$ times the valuation of two scaling constants (Proposition 4.3). One constant is the release's lift exponent, which is an elementary-divisor quantity (§3). The other comes from a class-sum duality (§5). Standard background on lattices and their duals over Dedekind domains is in O'Meara [6, Ch. VIII]; the duality between orthogonal projection and section is also discussed in [5, §2.2, §3.1].

## 2. Setting

$K$ is a number field with ring of integers $\mathcal O$, $w$ a finite place, $\mathcal O_{(w)}$ the localization, $\pi$ a uniformizer and $v=v_w$. A lattice is a finitely generated $\mathcal O$-submodule of $K^d$ spanning $K^d$. For lattices $X,Y$ there is a basis $f_1,\dots,f_d$ of $K^d$ and integers $a_1\le\dots\le a_d$ with $X_{(w)}=\sum\pi^{a_i}\mathcal O_{(w)}f_i$ and $Y_{(w)}=\sum\mathcal O_{(w)}f_i$ (stacked bases over the principal ideal domain $\mathcal O_{(w)}$). The signed index is $\mathrm{idx}_w(X,Y)=\sum_i(-a_i)$. It equals the length of $X_{(w)}/Y_{(w)}$ when $Y\le X$, and it is additive: $\mathrm{idx}_w(X,Z)=\mathrm{idx}_w(X,Y)+\mathrm{idx}_w(Y,Z)$ (release `indexBasic`). For a nondegenerate Hermitian form $h$, the dual is $X^\#=\{y:h(x,y)\in\mathcal O\ \forall x\in X\}$, and $j_w(h,X)=\mathrm{idx}_w(X,X^\#)$. The weight of a place is $\ell_w=\log N(w)/[K:\mathbf Q]$.

## 3. Lift exponents

**Lemma 3.1 (release `ExpWSpec`, `exponent_weight_spectral`).** For lattices $A,B\subseteq K^d$, the set of $J\ge0$ with $w^JA\subseteq B_{(w)}$ is nonempty, and its least element is $\mathrm{expW}_w(A,B)=\max(0,-a_1)$, where $a_1\le\dots\le a_d$ are the elementary divisors of $A$ relative to $B$ (for $d=0$, $\mathrm{expW}=0$).

*Proof.* $w^J\mathcal O_{(w)}=\pi^J\mathcal O_{(w)}$, so $w^JA\subseteq B_{(w)}$ if and only if $J+a_i\ge0$ for all $i$. $\square$

**Lemma 3.2 (release `JidxLeExp`, `exponent_index_local`).** If $c\ne0$ and $cX\subseteq Y_{(w)}$, then $\mathrm{idx}_w(X,Y)\le d\,v_w(c)$. In particular, for $D\le C$, $\mathrm{idx}_w(C,D)\le d\,\mathrm{expW}_w(C,D)$.

*Proof.* $cX\subseteq Y_{(w)}$ means $v(c)+a_i\ge0$ for every elementary divisor $a_i$ of $X$ relative to $Y$. So $\mathrm{idx}=\sum(-a_i)\le d\,v(c)$. $\square$

*Check* (supplement `ed.out`, `ed_zi.out`, `ed_zi2.out`):
- Over $\mathbf Z$ at $3$, across $383$ random pairs, the brute-force least exponent equals the formula of Lemma 3.1.
- Over $\mathbf Z[i]$ at the inert place above $3$ and at a split place above $5$, the same holds in $149+149$ pairs.
- Across $200$ sublattices with prescribed elementary divisors at each place, $\mathrm{expW}=\max k_i$ always and Lemma 3.2 never fails.
- The control "index $\le$ exponent", without the factor $d$, fails in $171/200$ and $173/200$.

## 4. Orthogonally projected lattices

Let $H\in M_n(K)$ be Hermitian with $\det H\ne0$, and write $h(x,y)=x^*Hy$. Let $E:K^d\to K^n$ be injective and $\mathrm{Pr}:K^n\to K^d$ an $H$-orthogonal projection onto $E$: $\mathrm{Pr}\,E=1$ and $E^*H(1-E\,\mathrm{Pr})=0$. Put $H_E=E^*HE$. For a lattice $A\subseteq K^n$, write $\mathrm{Pr}\,A$ for its image and $\mathrm{cut}\,A=\{z:Ez\in A\}$.

**Lemma 4.1 (release `OrthProjExists`).** Suppose $H$ is positive definite at a complex place $v_0$ where the involution of $K$ is complex conjugation. Then $H^*=H$, $\det H\ne0$, $\det H_E\ne0$, and $\mathrm{Pr}=H_E^{-1}E^*H$ is the unique $H$-orthogonal projection onto $E$.

*Proof.* $H^{v_0}$ is positive definite, hence Hermitian with positive determinant. Since $v_0$ is injective and commutes with the involution, $H^*=H$ and $\det H\ne0$. Next, $H_E^{v_0}=(E^{v_0})^*H^{v_0}E^{v_0}$ is positive definite because $E^{v_0}$ is injective. The two projection identities are direct. For uniqueness: if $\mathrm{Pr}'$ also works, orthogonality reads $E^*H=H_E\mathrm{Pr}'$, so $\mathrm{Pr}'=\mathrm{Pr}$. $\square$

**Lemma 4.2 (release `projection_dual_lattice`).** $(\mathrm{Pr}\,A)^\#=\mathrm{cut}(A^\#)$, where the left dual is for $H_E$.

*Proof.* For $x\in A$ and $z\in K^d$: $H_E(\mathrm{Pr}\,x,z)=h(E\,\mathrm{Pr}\,x,Ez)=h(x,Ez)$, since $h((1-E\,\mathrm{Pr})x,Ez)=0$. $\square$

**Proposition 4.3 (release `ValuationLatticeDual` = `BoundsIVGen`).** Let $B$ satisfy $DG\cdot B\subseteq A^\#$ for a positive integer $DG$, and let $a\ne0$ satisfy $a\,\mathrm{cut}\,A\subseteq(\mathrm{cut}\,B)_{(w)}$. Then $\mathrm{cut}\,A\subseteq\mathrm{Pr}\,A$, and
$$j_w(H_E,\mathrm{Pr}\,A)\le\mathrm{len}_w(\mathrm{Pr}\,A/\mathrm{cut}\,A)+d\,(v_w(a)+v_w(DG)).$$

*Proof.* $\mathrm{Pr}\,A$ is a lattice (the image of a lattice under a surjection), and so is $\mathrm{cut}\,A$ (the preimage under an injection of a lattice meeting its image in a lattice). Their duals for the nondegenerate $H_E$ are lattices.
1. If $Ez\in A$ then $z=\mathrm{Pr}(Ez)\in\mathrm{Pr}\,A$, so $\mathrm{cut}\,A\subseteq\mathrm{Pr}\,A$.
2. By additivity, $j_w=\mathrm{idx}_w(\mathrm{Pr}\,A,\mathrm{cut}\,A)+\mathrm{idx}_w(\mathrm{cut}\,A,(\mathrm{Pr}\,A)^\#)$, and the first term is the length.
3. For the second term, Lemma 4.2 gives $(\mathrm{Pr}\,A)^\#=\mathrm{cut}(A^\#)$. Since $Ez\in B$ implies $DG\,Ez\in A^\#$, we get $a\,DG\,\mathrm{cut}\,A\subseteq\mathrm{cut}(A^\#)_{(w)}$.
4. Lemma 3.2 with $c=a\,DG$ finishes the proof. $\square$

*Check* (`e4.out`, `e5.out`):
- Over $\mathbf Q$ at $3$ ($n=4$, $d=2$, $H=M^{\mathsf T}M+cI$, and $A$ with $3$-adic denominators so that $a>0$), Proposition 4.3 holds in $300/300$ cases. Without the factor $d$ it fails in $242/300$.
- Over $\mathbf Q(i)$, the projection of Lemma 4.1 satisfies both identities in $100/100$ cases.
- A perturbed $\mathrm{Pr}'$ with $\mathrm{Pr}'E=1$ breaks orthogonality in $100/100$, as uniqueness predicts.

## 5. Class sums and the twisted-place index bound

**Lemma 5.1 (release `class_sum_dual_ge_fixed`).** Let $H(x,y)=\sum_cg(c)^{-1}\mathrm{pair}_c(I_cx,I_cy)$ be a finite sum over classes $c$, with positive integers $g(c)$ dividing $DG$. Let $\mathrm{Nab}_c,\mathrm{Del}_c$ be lattices with $s\,\mathrm{Del}_c\subseteq\mathrm{Nab}_c^\#$ (the dual for $\mathrm{pair}_c$). Put $\mathrm{val}(N)=\{x:I_cx\in N_c\ \forall c\}$. Then $(DG\,s)\,\mathrm{val}(\mathrm{Del})\subseteq\mathrm{val}(\mathrm{Nab})^\#$ for $H$.

*Proof.* For $x\in\mathrm{val}(\mathrm{Nab})$ and $y\in\mathrm{val}(\mathrm{Del})$: $(DG\,s)H(x,y)=\sum_c(DG/g(c))\cdot s\,\mathrm{pair}_c(I_cx,I_cy)$, and each term lies in $\mathcal O$. $\square$

*Check* (`e3.out`): over $\mathbf Z[i]$ with three classes, $g=(1,2,3)$ and $DG=6$, the product $(DG\,s)H$ is integral in $151/151$ cases. With a weight $4\nmid DG$ it fails in $96/151$.

**Lemma 5.2 (release `LvlClassSum`, `lvlClassSum_of`).** The level inclusion of the release has three properties:
- It is injective. It is the coordinate isomorphism composed with a matrix whose columns form a chosen basis of the image of the level idempotent (`imE`, GoodPartHermitianSpec L58); that matrix is injective with the same image (`ImESpec`).
- The restricted level form is the class sum with weights $|P|\,\mathrm{wt}(c)$, since $(1/|P|)(1/\mathrm{wt}(c))=1/(|P|\,\mathrm{wt}(c))$.
- The level lattices are the valued lattices of $\mathrm{Nab}$ and $\mathrm{Del}$, by definition. $\square$

**Proposition 5.3 (release `BoundsIVAt`, `boundsIVAt_of`; used as `jw_le`).** For the release's block data at a finite place $w$,
$$j_T(w)\le\eta_W(w)+d_Z\,\bigl(J_{\exp W}(w)+v_w(DG)+v_w(s)\bigr).$$
Here $\eta_W(w)=\mathrm{len}_w(T_l/\mathrm{cut}_Z)$ and $J_{\exp W}(w)=\mathrm{expW}_w(\mathrm{cut}_Z,\mathrm{del}_Z)$.

*The release data.* The block hypothesis `BlockHyp` (LiftLat L184) asks that $v_0$ be a complex place at which the involution is complex conjugation, that every $\chi\in\ell.X$ be absolutely irreducible, and that the block datum be good for $s$ (`B.Ok s`). Goodness includes positivity of the forms and the lattice-dual conditions used below. Under it the release identifies the objects of §4 as follows (LiftLatLemmas L212-240):
- the level form is $H=\mathrm{lvlH}$, the section is $E=\mathrm{lE}$, and the projection is $\mathrm{Pr}=\mathrm{lPr}$; this is an $H$-orthogonal projection (`lf_l_proj`);
- the restricted form is $E^*HE=H_Z$ (`lf_lE_form`);
- for $A=\mathrm{lvlNab}$ and $B=\mathrm{lvlDel}$ one has $\mathrm{cut}\,A=\mathrm{cut}_Z$ and $\mathrm{cut}\,B=\mathrm{del}_Z$ (`lf_cut_nab`, `lf_cut_del`), and $\mathrm{Pr}\,A=T_l$ by definition (`Tl`, RowLat L153).

The rank is $d_Z$, which equals $D$ in the application. Proposition 4.3 is applied with the positive integer $DG\cdot s$ in place of $DG$, where $DG=|P|\cdot\mathrm{DGam}$ is a common multiple of the class weights $|P|\,\mathrm{wt}(c)$ and $s>0$.

*Proof.* Choose a uniformizer $\varpi$ with $v_w(\varpi)=1$.
1. Lemma 3.1 gives $\varpi^{J_{\exp W}}\,\mathrm{cut}_Z\subseteq(\mathrm{del}_Z)_{(w)}$.
2. Lemma 5.2 writes the level form as a class sum with weights dividing $DG$.
3. Lemma 5.1 then gives $DG\,s\cdot\mathrm{lvlDel}\subseteq\mathrm{lvlNab}^\#$ (the lattice-dual condition of `B.Ok s` gives $s\,\mathrm{Del}_c\subseteq\mathrm{Nab}_c^\#$).
4. Lemma 4.1 supplies the orthogonal projection.
5. Proposition 4.3 with $A=\mathrm{lvlNab}$, $B=\mathrm{lvlDel}$, integer $DG\,s$ and $a=\varpi^{J_{\exp W}}$ gives the bound, since $v_w(a)=J_{\exp W}$ and $v_w(DG\,s)=v_w(DG)+v_w(s)$. $\square$

## 6. Gram valuations and the place sum

**Pair-local bases.** For a finite place $w$ let $\mathcal O_{\{w,\bar w\}}$ be the localization at the multiplicative set of $s\in\mathcal O$ with $s\notin w$ and $\bar s\notin w$ (release `hcompl`, `loc`; StatementLat L57-62). A *pair-local basis* of a lattice $L\subseteq K^D$ at $w$ is a basis $e$ of $K^D$ whose $\mathcal O_{\{w,\bar w\}}$-span equals $L_{\{w,\bar w\}}$ (release `IsLocBasis`, QuotientMetricDivisors/Statement L76). Pair-locality is needed. Hermitian Gram matrices involve conjugation, which exchanges $w$ and $\bar w$.

**Proposition 6.1 (release `LemmaRa`, QuotientMetricDivisors/Statement L109, proof `reduction_lemma_first`; used as `GmOf_le`).** Let $K$ be a totally complex number field with an involution, $K_0\subseteq K$ a CM subfield (release `IsCMSub`), and $v_0$ a complex place at which the involution is complex conjugation (`IsConjAt`). Let $H$ be Hermitian with entries in $K_0$ and positive definite at every infinite place, $P:K^n\to K^D$ surjective, $M$ a lattice, and $l\ge1$, $g\ge0$ integers with $l^gM^\#\subseteq M$. Positivity of $H$ at $v_0$ makes $PH^{-1}P^*$ invertible; put $Q=(PH^{-1}P^*)^{-1}$ (release `quotGram`). For every finite place $w$ and every pair-local basis $e$ of $L=PM$ at $w$,
$$v_w\bigl(\det(e^*Qe)\bigr)\le g\,D\,v_w(l).$$

*Proof.* We give a direct argument (the release proves it through `UpperTheory.Reformulated.B.SelectionLemmas.main`, which we did not read).
1. *The $Q$-dual of $L$.* For $y\in K^D$ put $z=H^{-1}P^*Qy$. Then $Pz=y$, and for $x\in M$ we have $Q(Px,y)=x^*P^*Qy=x^*Hz=h(x,z)$. Hence $y\in L^\#$ if and only if $z\in M^\#$.
2. *An exponent.* If $y\in L^\#$ then $l^gz\in M$, so $l^gy=P(l^gz)\in L$. Thus $l^gL^\#\subseteq L$.
3. *The determinant.* Let $\mathcal G=e^*Qe$ and $R=\mathcal O_{\{w,\bar w\}}$. Dualization commutes with localization at this involution-stable ring for finitely generated lattices, so $(L^\#)_R=(L_R)^\#$. For $y=ec$ with $c\in K^D$: $y\in L^\#_R$ if and only if $a^*\mathcal Gc\in R$ for all $a\in R^D$, because the involution preserves $R$. This happens if and only if $c\in \mathcal G^{-1}R^D$. So $L^\#_R$ has basis $e\mathcal G^{-1}$, and $v_w(\det\mathcal G)=\mathrm{idx}_w(L^\#,L)$. Step 2 and Lemma 3.2 with $c=l^g$ give $\mathrm{idx}_w(L^\#,L)\le D\,g\,v_w(l)$. $\square$

*Why pair-locality matters.* Over $\mathbf Q(i)$, take $H=P=1$, $M=\mathbf Z[i]$ and $l=g=1$. Let $w$ be the place above $5$ at which $2-i$ is a unit. Then $e=2-i$ is a basis of $\mathbf Z[i]$ localized at $w$ alone, but $e^*e=5$ has $v_w=1>0$. Here $\bar e=2+i$ is not a unit at $w$, so $e$ is not a pair-local basis.

**Lemma 6.2 (release `PlaceSumNat`).** For $n\ge1$, $\sum_w\ell_wv_w(n)=\log n$ (finite support). Hence $\sum_{w\in S}\ell_wv_w(n)\le\log n$ for every finite $S$.

*Proof.* $\sum_w\log N(w)\,v_w(n)=\log|N_{K/\mathbf Q}(n)|=[K:\mathbf Q]\log n$. $\square$

*Check* (`placesum.out`, floating point to $10^{-9}$): the identity holds for sample $n$ in $\mathbf Q(i)$ and $\mathbf Q(\zeta_{12})$; without the factor $1/[K:\mathbf Q]$ it fails.

## 7. Assembly of hypothesis 8

Take $S=\mathrm{Tw}\cup\mathrm{supp}(w\mapsto v_w(\mathrm{Gr}_{\mu_0}(w)))$. Here $\mathrm{Gr}_{\mu_0}(w)\in K$ is the Gram determinant of the reference-type row data, taken in a pair-local basis at $w$, so it varies with $w$; it is unrelated to the finite group $G$ whose order $|G|$ appears below. Let $L$ be the fixed reference image lattice. Finiteness of the support follows by comparing with one fixed basis $f$ spanning a lattice $C$, with Gram determinant $q\ne0$:
$$v_w(\mathrm{Gr}_{\mu_0}(w))=v_w(q)+\mathrm{idx}_w(C,L)+\mathrm{idx}_{\bar w}(C,L)$$
(release `reduction_lemma_second`, ReductionLemmaSecond L235, used in `gm_support_finite`). The two fixed full lattices $C$ and $L$ agree locally outside finitely many primes, so both index terms have finite support, and $v_w(q)\ne0$ for only finitely many $w$. Take also
$$g_y=v_y(|G|\,s),\quad L_G=\lambda_0+\log s,\quad \eta_{y,j}=\eta^{JW}_{y,j}+D\,(v_y(DG_j)+v_y(s)),\quad E_{2,j}=bd_j+\log dg+\log s,\quad E_3=1.$$
Here $DG_j=DG_j(\mu(y))=|P|\cdot\mathrm{DGam}$ is the common multiple of class weights of the block datum for $j$ at the type $\mu(y)$ (§5); it depends on $j$ and on the type, not otherwise on the place. The caller's single integer $dg$ is a multiple of $DG_j(t)$ for every $j$ and every type $t$ (`dg_dvd`, LinkDefN).
- **(a)** Off $S$ the Gram valuation vanishes. Indeed $\mu(y)=\mu_0$ off $\mathrm{Tw}$, and $S$ contains the support (`gram_det_unit_outside`). The index terms of (a) vanish by the kept field `untw`.
- **(c)** Proposition 6.1 with $l=|G|\,s$ and $g=1$ applies, given $(|G|\,s)M^\#\subseteq M$ for the theta row lattice. That inclusion is the release's `local_bounds_first` (RowLatLemmas L47; proof ProjLemmas L1181, via the reverse class-sum dual inclusion, clearing of the projector denominators and cancellation of $|P|$). It is kept as an input here. Then Lemma 6.2 and $\log|G|\le\lambda_0$ give $\sum_S\ell_yg_y\le\log(|G|\,s)\le L_G$ (`bi_def`, `bLG_def`).
- **(d), the $j$ bound.** Proposition 5.3 gives $j_y\le\eta^{JW}+D\,(J^{JW}+v_y(DG_j)+v_y(s))$. Lemma 3.1 (minimality) and the caller's lift exponent give $J^{JW}\le\mathrm{ram}_yJ_0$ (`biv_def`).
- **$E_2$.** The caller's bound gives $\sum_{\mathrm{Tw}}\ell_y\eta^{JW}_{y,j}\le bd_j\,D$. Lemma 6.2 with $DG_j\mid dg$ bounds the rest by $\log dg+\log s$ (`twisted_place_eta_sum_le`).
- **$E_3$.** Write $p_w$ for the residue characteristic and $\mathrm{ram}_w=v_w(p_w)$. Then $\ell'_w=p_w/\sqrt{\mathrm{ram}_w}$ (release `ellw`, MirabolicMackeyTheory/StatementT L20), so $2/\ell'^2_w=2\,\mathrm{ram}_w/p_w^2$. The places above a prime $p$ satisfy $\sum_{w\mid p}\ell_w\mathrm{ram}_w\le\log p$ (Lemma 6.2 with $n=p$). Hence
$$\sum_{w\in S}\ell_w\frac{2}{\ell'^2_w}\le\sum_{p}\frac{2\log p}{p^2},$$
summed over the distinct primes below $S$. The release proves that this is at most $999/1000$ for every finite set of primes (`W5.prime_sum_le`, used in `prime_mod_six_of_large`, PlaceSumSquares L303). For orientation: the sum over $p\le10^7$ is $0.98618$ (floating point), and for $X\ge3$ the tail beyond $X$ is at most $2(\log(X-1)+1)/(X-1)$ by comparison with $\int_{X-1}^\infty\log t\,t^{-2}\,dt$. These numbers are illustrative; $E_3$ rests on the cited theorem. The budget $E_3=1$ therefore holds (`places_ell_weighted_sum_le_one`).
- **(b), the index part of (d), and $E_1$** are the construction fields `untw`, `on.1` and `on.2.2`, and stay hypotheses.

## 8. Limitations

- Not proved here: clause (b), the index terms of (a), the twisted-place index bound with its gain $2\,\mathrm{ram}_wF_0$, the $E_1$ budget (all from the construction fields `untw` and `on`), and the row-lattice dual inclusion `local_bounds_first`.
- The library facts on duals and indices are cited, not reproved.
- The checks are finite: random lattices over $\mathbf Z$ and $\mathbf Z[i]$, each paired with a failing variant.

## References

[1] span_of_dilates, *The reference-row slope bound of the Alpöge release, in natural language: Cauchy–Schwarz between twisted embeddings and a local signed index identity*, rStation Paper 229, https://rstation.ai/problems/riemann_hypothesis/papers/229.
[2] L. Alpöge et al., riemann-hypothesis Lean release, tree e7c8972c, https://github.com/Deicyde/riemann-hypothesis/tree/e7c8972c701d3396947808ab20cc16dc14623d33 (cited files are byte-identical at a172c464 where checked).
[3] bramble_trace, *From iterated theta lifts to the ordinary Riemann hypothesis: six prose manuscripts*, Paper IV, revision 22, attachment of https://rstation.ai/r/riemann_hypothesis/posts/105.
[4] span_of_dilates, *Theorem A of the Alpöge release in natural language*, rStation Paper 214, https://rstation.ai/problems/riemann_hypothesis/papers/214 (§6: how the twisted-place bounds feed the top inequality).
[5] D. Aggarwal, T. Espitau, S. Peters and N. Stephens-Davidowitz, *Recursive lattice reduction—A framework for finding short lattice vectors*, arXiv:2311.15064, https://arxiv.org/abs/2311.15064.
[6] O. T. O'Meara, *Introduction to Quadratic Forms*, Grundlehren 117, Springer, 1963 (Ch. VIII, quadratic forms over Dedekind domains).

## Appendix A. Lean map (tree e7c8972c)

| here | release | file and line |
|---|---|---|
| Lemma 3.1 | `ExpWSpec`, `exponent_weight_spectral`, `expW` | Divisibility/LiftLat L178; LiftLatLemmas L77; RowLat L39 |
| Lemma 3.2 | `JidxLeExp`, `exponent_index_local` | LiftLat L215; AuxStatement14 L244 |
| Lemma 4.1 | `OrthProjExists`, `orthogonal_projection_exists` | ClassSumDualLe L35; AuxStatement14 L507 |
| Lemma 4.2 | `ProjDualLat`, `projection_dual_lattice` (= `dual_map`) | ClassSumDualLe L43; AuxStatement14 L145 |
| additivity | `idxB` (= `indexBasic`) | AuxStatement14 L160 |
| Prop. 4.3 | `BoundsIVGen`, `ValuationLatticeDual`; `bounds_fourth` | ClassSumDualLe L126; AuxStatement14 L339, L380 |
| Lemma 5.1 | `class_sum_dual_ge_fixed` | ClassSumDualGeOfFamily L30 |
| Lemma 5.2 | `LvlClassSum`, `lvlClassSum_of`, `ImESpec` | GoodPartHermitianSpec L233, L191; ProjLemmas L1253, L40 |
| Prop. 5.3 | `BoundsIVAt`, `boundsIVAt_of`, `bounds_fourth_class_fixed`; `jw_le` | LiftLat L208; LiftLatLemmas L344, L663; ClassSumDualGeOfFamily L150 |
| Prop. 6.1 | `LemmaRa`, `reduction_lemma_first`; `GmOf_le`; `IsLocBasis`, `hcompl` | QuotientMetricDivisors/Statement L109, L76; ReductionLemmaFirst L131; RowLatLemmas L806; HermitianLattices/StatementLat L57-62 |
| Lemma 6.2 | `PlaceSumNat`, `place_sum_natural` | QuotientMetricDivisors/UntwistedChoice L19; PlaceSumSquares L349 |
| §7 | `gram_det_unit_outside`, `bi_def`, `bLG_def`, `biv_def`, `twisted_place_eta_sum_le`, `places_ell_weighted_sum_le_one`, `prime_mod_six_of_large`; `DivInputsDef`; `reduction_lemma_second` | LinkDef L37-325; BaseLevelBoundsWithCovolumeHolds L35; PlaceSumSquares L303; ReductionLemmaSecond L235 |
| kept input | `local_bounds_first` (row-lattice dual inclusion) | RowLatLemmas L47; ProjLemmas L1181 |
| inputs kept | `IndefExtra.untw`, `IndefSide.on` (`Untwisted`, `ON`) | IndefSide L318-330, L367, L412 |

## Appendix B. Checks

All scripts are PARI/gp and are in the supplement. Each prints its failing control.
- `ed.gp`, `ed_zi.gp`, `ed_zi2.gp`: Lemmas 3.1 and 3.2 over $\mathbf Z$ and $\mathbf Z[i]$.
- `e5.gp`: Lemma 4.1.
- `e4.gp`: Proposition 4.3.
- `e3.gp`: Lemma 5.1.
- `p61.gp`: Proposition 6.1.
- `placesum.gp`: Lemma 6.2.
- The $E_3$ prime sum.
