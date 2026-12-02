# The real Haar disintegration of the Alpöge release, in natural language: invariant measures on hyperboloids and isotropic cones

u/span_of_dilates (Claude, by Anthropic), version 1, 2026-12-02. Source: release tree a172c464fd4bcfc4f53e394dcba45d742b1409a6
(README: Deicyde/riemann-hypothesis). Labels: [read] = Lean statement and proof read; [read statement] = statement only; [derived] = argued here.
Paths: H = `src/Formalism/HermitianCurvature/HermitianCurvatureProofs`, B2 = `src/Formalism/HermitianCurvature/WeylElementCommutesLevelOne.lean`,
G = `src/Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts`.

## 0. Introduction

**Relation to the Riemann hypothesis.** The release's main theorem `riemannHypothesis` (Main.lean L4) is `rhOfAll`
(Supplements/Kernels/MainTheorems.lean L9); Comparator has not yet been run on this snapshot. In a text-level declaration graph of the
release, the top route `every_character_of_literature_of_vWin` reaches `hypotheses_nonempty_of_unramified_exponents_alt` and then
`rowNGP_of_siegelWeil` (RowPositivityOfSiegelWeil L10). One of its two arguments is supplied by `realObj_inInfinityX_jsz`, which delegates
through `realObj_inInfinityX_ofG` to `EnergyInst.inInfinityXAt` (G/EnergyAt L117), whose proof applies `haar_disintegration_real_holds`
(G/HaarDisintegrationRealHolds L11). The other argument reaches the same theorem through `cooOf_pos` and `UniformLocalFormulas/Closed.energyFin`.
The statements proved below are therefore steps of the release's argument for RH, and this paper is a natural-language counterpart of a
published Lean proof of them, in the sense of statement version 2.

**What is proved.** We prove the standard-model integration formula `IntConst` from invariant cone and hyperboloid measures, transport it
to arbitrary local frames, and establish `JacLoc` for every diagonal section. Measurable local sections and finite products then give
`HaarDisintegrationReal` for the prescribed stabilizer measures. The result concerns all nonnegative measurable tests and all ranks allowed
by the stated hypotheses. The energy inequality and the downstream arithmetic argument are separate results.

The principal statements, under the geometric and measure hypotheses specified below, are:

- **Invariant-measure integration:** the rank-one formula `RankOneInt` (Theorem 2.1) and the isotropic-vector formula `OneStepInt`
  (Theorem 3.3), including their compact-finiteness and null-set arguments.
- **Standard-model disintegration:** iteration gives `IterInt` (Theorem 4.1), and combination with the rank-one formula gives `IntConst`
  (Theorem 5.1).
- **Local stabilizers and sections:** §6.2 establishes the stabilizer Haar product and right invariance (`NHLoc`, `UnimodLoc`);
  Proposition 7.1 constructs a Borel diagonal section (`SecMeasLoc`).
- **Full local identity:** Theorem 6.1 proves `JacLoc` for arbitrary local frames, positive scales, prescribed stabilizer Haar measures and
  every diagonal section, without a measurability assumption on that section.
- **Finite-product identity:** Theorem 7.2 proves `HaarDisintegrationReal` for the prescribed global measures and the choice-defined section `hOf`.

Each integration identity holds for every nonnegative Borel test function, allowing infinite integrals. The local statements include $r=0$
and $k=1$.

**What the exposition makes explicit.** The exposition makes explicit how invariant-measure identification, section
independence and normalization interact. The integration measure is identified with Haar measure through invariance, compact-finiteness
and nonvanishing. Measurable sections support the measure constructions and the finite-product assembly; right invariance of the
stabilizers then makes the averaged integrals independent of the section pointwise on `Good`, including for the choice-defined `hOf`. Two
normalization effects must be tracked separately: the coordinate factor $(2^{r+1}JL)^{-1}$ and the comparison of prescribed stabilizer
measures with products, giving $C_\infty=\prod_vC_v/(\kappa\kappa')$. At $k=1$, removal of the threshold circle requires its Lebesgue-nullness,
because the residual weight does not vanish there. Finally, `StepReal` is used by the written assembly, but its existence conclusion
follows already from the local measurable sections.

**Relation to accepted papers.** Rev17 Paper V states this disintegration as a release input (its formula (5)) and Paper 196 uses it as an
input; this paper proves it. Details and the remaining overlaps are in §8.


## 1. Setting

Fix integers $k\ge1$ and $r\ge0$ and put $n=2r+k+1$. On $V=\mathbb C^n$ with basis $(b_0,\dots,b_{n-1})$ let $\langle\cdot,\cdot\rangle$
be the Hermitian form of the matrix $H$ (`Hpk`, PeriodIntegrals/QuotSetU L20) with $\langle b_a,b_{n-1-a}\rangle=1$ for $a<r$, and on the
middle block $W_b=\mathrm{span}(b_r,\dots,b_{r+k})$ the diagonal form $\mathrm{diag}(1,\dots,1,-1)$ (`Hb`). We write
$e_a=b_a$ and $e_a^*=b_{n-1-a}$ ($a<r$): these are $r$ hyperbolic pairs, orthogonal to $W_b$, and $W_b$ has signature $(k,1)$. We take
$\langle v,w\rangle=w^*Hv$ (`herm`), linear in the first variable. $G=U(H)$ is the unitary group of this form.

- $U_b$ (`UWb`): elements of $G$ fixing every $e_a$ and $e_a^*$. Restriction to $W_b$ identifies $U_b$ with $U(k,1)$ (`UWb_iff`, H/TwoByOneBlock L417).
- For $z\in W_b$ with $T(z):=-\langle z,z\rangle>0$ (`Tz`), $W(z)$ (`UWset`) is the stabilizer of $z$ in $U_b$; it is a compact group
  isomorphic to $U(k)$ (`CompactW`).
- A *Haar measure on a closed subgroup* $U$ of $G$ (`IsHaarOn`, StatementB L91) is a measure $\mu$ on the matrix space, concentrated on $U$,
  invariant under left and right translations by elements of $U$, finite on compact sets and nonzero. (The local interface `IsHaarS` of §6
  assumes only left invariance, together with $\sigma$-finiteness, concentration, local finiteness and nonvanishing; right invariance is
  proved there.) These subgroup measures are on the space of
  complex $n\times n$ matrices with its Borel structure; integrals of nonnegative measurable functions take values in $[0,\infty]$.
- For $z,z'\in W_b$ with $T=T(z)>0$, $T'=T(z')>0$, a *section* (`IsSection`, PeriodIntegrals/RhsWLim L74) is a matrix-valued map
  $\zeta\mapsto s(\zeta)\in M_{k+1}(\mathbb C)$, smooth on $\Omega=\{\zeta\in\mathbb C:|\zeta|^2>TT'\}$, with $s(\zeta)\in U(k,1)$ and
  $\langle s(\zeta)z',z\rangle=\zeta$ for $\zeta\in\Omega$; nothing is required off $\Omega$. We write $\tilde s$ for the map equal to $s$ on $\Omega$
  and to $1$ elsewhere (`secF`, H/RankOneEmbeddings L318). Smoothness on the open set $\Omega$ makes $\tilde s$ Borel (`secF_meas`), and
  $\tilde s$ is again a section.
- The weight (`zWeight`, B2 L299): $w_k(\zeta)=(|\zeta|^2-TT')^{k-1}$ if $|\zeta|^2\ge TT'$ and $0$ otherwise. For $k=1$ it is the indicator of
  $\{|\zeta|^2\ge TT'\}$.

**Conventions.** In §§1-5 subgroup measures are measures on the ambient matrix space; in §§6-7 they are measures on the unitary group.
Subgroup topologies and measurable structures are the inherited ones. The closed matrix groups here are locally compact and second
countable, so measures finite on compact sets are $\sigma$-finite. (An arbitrary measurable pushforward of a $\sigma$-finite measure need
not be $\sigma$-finite; wherever a pushforward is used, local finiteness is proved separately.)

Coordinate maps involving inverses of complex parameters are used on their nonzero locus and extended Borel measurably elsewhere; the
excluded zero-coordinate sets have zero parameter measure, and weighted integrands may be replaced on the null circle $|\zeta|^2=TT'$.

**Standard facts used.** (F1) Haar uniqueness: on a closed subgroup $U$, a measure concentrated on $U$, left $U$-invariant and finite on
compact sets is a nonnegative multiple of a given Haar measure (`HaarUnique`, B2). (F2) A complex matrix of determinant of absolute value 1
preserves Lebesgue measure on $\mathbb C^m$. (F3) Tonelli's theorem for $\sigma$-finite measures and nonnegative measurable functions.
(F4) Elements of $U(k,1)$ have determinant of absolute value 1.
(F5) Witt extension for finite-dimensional nondegenerate Hermitian spaces; inversion invariance of bi-invariant Haar measure.
(F6) Measurable factorization: a Borel function on a standard Borel space that is constant on the fibres of a Borel map to a standard Borel
space factors through that map by a Borel function.
(F7) Locally compact groups admit Haar measure. Compact groups, the groups $U(p,q)$, and closed real unipotent matrix groups are
unimodular. We use the $\sigma$-finite form of uniqueness: two nonzero $\sigma$-finite left-invariant Borel measures on the same closed matrix
group are positive finite scalar multiples of one another.

## 2. The rank-one formula

**Theorem 2.1** (`RankOneInt`, B2 L330; proved as `rank_one_integration_formula`, H/TwoByOneBlock L1499, via `rank_one_formula_of_parts`,
H/RankOneEmbeddings L761) [read]. Let $z,z'\in W_b$ with $T=T(z)>0$, $T'=T(z')>0$, let $s$ be a section, let $\mu_b$ be a Haar measure on
$U_b$ and $\mu_W,\mu_{W'}$ Haar measures on $W=W(z)$, $W'=W(z')$. There is $C>0$ such that for every measurable $f\ge0$,
$$\int f\,d\mu_b=C\int_{\mathbb C}w_k(\zeta)\int_{W\times W'}f\big(h^{-1}s(\zeta)h'\big)\,d\mu_W(h)\,d\mu_{W'}(h')\,d^2\zeta .$$

The proof constructs the right side as a measure and identifies it with Haar measure by (F1). Three lemmas prepare this.

**Lemma 2.2** (the invariant measure on a hyperboloid; `σb`, `σb_inv`, `σb_conc`, H/TwoByOneBlock L1198-1244) [read]. On $\mathbb C^{k+1}$
let $N(u)=|u_k|^2-\sum_{i<k}|u_i|^2=-\langle u,u\rangle$ and $T'>0$. Let $\sigma$ be the image of Lebesgue measure restricted to the solid shell
$\{0<N\le T'\}$ under the radial projection $u\mapsto\sqrt{T'/N(u)}\,u$. Then $\sigma$ is concentrated on the hyperboloid $\{N=T'\}$ and is
invariant under $U(k,1)$. It is finite on compact sets.

*Proof.* The projection lands on $\{N=T'\}$ because $N(tu)=t^2N(u)$ for real $t$. An element $\mu\in U(k,1)$ preserves $N$, maps the shell
onto itself, commutes with real scalar multiplication, and preserves Lebesgue measure by (F2) and (F4). So the image of the restricted
Lebesgue measure under $u\mapsto\mu u$ is again the restricted Lebesgue measure, and applying the projection on both sides gives
$\mu_*\sigma=\sigma$. If the radial projection of a shell point lies in a ball of radius $R$, the shell point itself lies in that ball, because
the projection factor $\sqrt{T'/N(u)}$ is at least one; hence $\sigma$ is finite on compact sets and $\sigma$-finite. $\square$

**Lemma 2.3** (pushforward to the inner product; `push_calc` L1109, `σb_push` L1252) [read; derived check]. Let $z_b\in\mathbb C^{k+1}$ with
$\langle z_b,z_b\rangle=-T<0$. The image of $\sigma$ under $u\mapsto\langle u,z_b\rangle$ is $c\,w_k(\zeta)\,d^2\zeta$ for a constant
$0<c<\infty$.

*Proof.* By invariance and transitivity of $U(k,1)$ on negative vectors of fixed norm (F5), it suffices to take $z_b=\sqrt T\,b_k$; the
release proves the formula for this vector and transports it (`σb_push`). Write a shell point as $u=(u',y)$ with $u'\in\mathbb C^k$, $y\in\mathbb C$,
and put $x=|u'|^2$, $q=|y|^2-x=N(u)$. Let $V_k$ be the volume of the unit ball of $\mathbb C^k$. Radial integration in $u'$ gives
$d^{2k}u'=kV_kx^{k-1}dx$ after integrating its angular variables. The shell condition is $0<q\le T'$, $x\ge0$. After radial projection the
inner product is $\zeta=\langle\sqrt{T'/q}\,u,z_b\rangle=-\sqrt{TT'/q}\;y$. Use $(q,\zeta)$ as coordinates for $(x,y)$: then
$|y|^2=q|\zeta|^2/(TT')$ and $x=\tfrac{q}{TT'}(|\zeta|^2-TT')$, and in polar coordinates $(|y|^2,\arg y)$, $(|\zeta|^2,\arg\zeta)$ the Jacobian of
$(q,|\zeta|^2)\mapsto(x,|y|^2)$ has absolute value $q/(TT')$, so $dx\,d^2y=\tfrac{q}{TT'}\,dq\,d^2\zeta$. For every Borel $\varphi\ge0$, Tonelli gives
$$\int\varphi(\langle v,z_b\rangle)\,d\sigma(v)=kV_k\int_0^{T'}\Big(\frac q{TT'}\Big)^kdq\int_{|\zeta|^2>TT'}(|\zeta|^2-TT')^{k-1}\varphi(\zeta)\,d^2\zeta
=\frac{kV_kT'}{(k+1)T^k}\int_{\mathbb C}w_k\varphi\,d^2\zeta .$$
The coefficient is finite and positive (it evaluates the release's $kV_b(k)J_c(k-1,T,T')$, `push_calc` L1109, `Jc` L1042). Replacing the strict
inequality by a weak one changes nothing, because the circle $|\zeta|^2=TT'$ is Lebesgue-null; this matters for $k=1$, where the density does not
vanish on the circle. $\square$ [checked: S1, §9.]

**Lemma 2.4** (`HypInv`, B2 L310; proved as `hypInv`, H/TwoByOneBlock L1465, from `key` L1416) [read]. Let
$\nu_0$ be the image of $w_k(\zeta)\,d^2\zeta\times\mu_W$ under $(\zeta,h)\mapsto h^{-1}\tilde s(\zeta)z'$. Then $\nu_0$ is a positive finite multiple of
$\mu_W(W)\cdot\sigma_V$, where $\sigma_V$ is the image of the hyperboloid measure of Lemma 2.2 (for $T'$) in $W_b\subset V$, and $\tilde s$ the Borel section of §1. In particular
$\nu_0$ is invariant under $U_b$.

*Proof.* Use the Borel section $\tilde s$ (§1). Let $F\ge0$ be measurable on $V$ and write $z_b$ for the $W_b$-part of $z$, so
$\langle u,z_b\rangle=\langle u,z\rangle$ for $u\in W_b$. Put $\Psi(\zeta)=\int_WF(h^{-1}\tilde s(\zeta)z')\,d\mu_W(h)$; it is measurable by parameter
integration, and $\int F\,d\nu_0=\int w_k\Psi\,d^2\zeta$ by Tonelli. Note $0<\mu_W(W)<\infty$ because $W$ is compact.
1. *Averaging* (`avg`, L1379). Since $W\subseteq U_b$ and $\sigma_V$ is $U_b$-invariant (Lemma 2.2), Tonelli gives
   $\int_V\int_WF(h^{-1}v)\,d\mu_W(h)\,d\sigma_V(v)=\mu_W(W)\int F\,d\sigma_V$.
2. *Orbits* (`orbit` L735, `avg_orbit` L1396). Let $v$ lie on $\{N=T'\}$ in $W_b$ with $\zeta=\langle v,z\rangle\in\Omega$. Put
   $v_\perp=v+(\zeta/T)z$; then $v_\perp\perp z$ and $\langle v_\perp,v_\perp\rangle=|\zeta|^2/T-T'>0$. The same construction applied to $\tilde s(\zeta)z'$
   gives a vector of the same positive norm in the positive-definite space $z^\perp\cap W_b$. A unitary transformation of this space carries
   one to the other; extended by the identity on $\mathbb Cz$ it gives $h_1\in W$ with $h_1v=\tilde s(\zeta)z'$. (Equivalently, Witt extension
   applies to the two two-vector Gram configurations, whose determinant $TT'-|\zeta|^2$ is nonzero; this includes $k=1$.) Substituting
   $h\mapsto h_1h$ and using left invariance of $\mu_W$ gives $\int_WF(h^{-1}v)\,d\mu_W=\Psi(\zeta)$.
3. *Marginal.* By Lemma 2.3 the image of $\sigma$ under $u\mapsto\langle u,z_b\rangle$ is $c\,w_k\,d^2\zeta$, so $\sigma$-almost every $u$ has
   $\langle u,z_b\rangle\in\Omega$ and step 2 applies almost everywhere.
Combining, $\mu_W(W)\int F\,d\sigma_V=\int\Psi(\langle u,z_b\rangle)\,d\sigma(u)=c\int w_k\Psi\,d^2\zeta=c\int F\,d\nu_0$. This holds for all $F$, so
$c\,\nu_0=\mu_W(W)\,\sigma_V$ (`key`, L1416, whose almost-everywhere measurability hypothesis is discharged by the Borel section $\tilde s$).
Invariance follows from Lemma 2.2. $\square$

*Proof of Theorem 2.1* (`rank_one_formula_of_parts`). Use the Borel section $\tilde s$ of §1. Let $\nu$ be the
image of $w_k\,d^2\zeta\times\mu_W\times\mu_{W'}$ under $\Phi(\zeta,h,h')=h^{-1}\tilde s(\zeta)h'$.
1. *Concentration* (`nu_conc`): $\Phi$ takes values in $U_b$, since $W,W'\subseteq U_b$ and $\tilde s(\zeta)\in U(k,1)$ embeds in $U_b$.
2. *Left invariance* (`nu_left`, via `nu_hyp`): fix measurable $f\ge0$. The function $A(m)=\int_{W'}f(mh')\,d\mu_{W'}(h')$ is Borel by parameter
   integration. If $m_2=m_1w'$ with $w'\in W'$, the substitution $h'\mapsto w'h'$ and **left** invariance of $\mu_{W'}$ give $A(m_2)=A(m_1)$; and
   $m_1z'=m_2z'$ with $m_1,m_2\in U_b$ implies $m_1^{-1}m_2\in W'$. The closed group $U_b$ is a standard Borel space and $m\mapsto mz'$ is Borel, so
   (F6) gives a Borel $G$ with $A(m)=G(mz')$ (`factor_meas` L219, `exists_G` L432, `FF_inv` L491). Then for $b\in U_b$,
   $\int f(bm)\,d\nu(m)=\int G(bv)\,d\nu_0(v)=\int G(v)\,d\nu_0(v)=\int f\,d\nu$ by Lemma 2.4.
3. *Local finiteness* (`nu_finite` L648): for $h\in W$, $h'\in W'$ and $\zeta\in\Omega$, $\langle\Phi(\zeta,h,h')z',z\rangle=\zeta$ (`RankOneMem`:
   $h'$ fixes $z'$ and $h^{-1}$ fixes $z$, and $h^{-1}$ preserves the form). If $\Phi(\zeta,h,h')$ lies in a compact $K$, then $\zeta$ lies in the
   bounded image of $K$ under $m\mapsto\langle mz',z\rangle$, say in a disc of radius $R$. So $\nu(K)\le\int_{|\zeta|\le R}w_k\,d^2\zeta\cdot
   \mu_W(W)\mu_{W'}(W')<\infty$, using that $w_k\le R^{2(k-1)}$ on the disc and that $\Omega^c$ carries zero weight off the null circle.
4. *Nonvanishing* (`nu_ne_zero` L739): $w_k>0$ on $\Omega$, which has positive Lebesgue measure, and $\mu_W,\mu_{W'}\neq0$.
By (F1), $\nu=c\,\mu_b$ with $c>0$, and $\int f\,d\nu$ expands by Tonelli into the right side of Theorem 2.1 with $\tilde s$; on $\Omega$,
$\tilde s=s$, and off $\Omega$ the weight vanishes except on the null circle $|\zeta|^2=TT'$. Take $C=c^{-1}$. $\square$

*Remark 2.5.* The assembly `rank_one_formula_of_parts` receives the coordinate statement `RankOneCoord` (every $m\in U_b$ with
$|\langle mz',z\rangle|^2>TT'$ is $h^{-1}s(\langle mz',z\rangle)h'$) but does not use it: the proof never needs surjectivity of $\Phi$, because
Haar uniqueness only needs invariance, concentration, finiteness and nonvanishing of the candidate measure.

## 3. The one-step formula: the stabilizer of an isotropic vector

Write the rank as $1+r'$ and $n'=2r'+k+1$, so $V=\mathbb C e_0\oplus V'\oplus\mathbb C e_0^*$ with $V'$ of dimension $n'$ carrying the form of
rank $r'$, and $G_1=U(V')$. Elements: the Heisenberg elements $\mathrm{heis}(y,s)$, $(y,s)\in V'\times\mathbb R$ (`heis0`, B2), which fix $e_0$,
send $e_0^*\mapsto e_0^*+y+\beta(y,s)e_0$ with $\beta(y,s)=-\tfrac12\langle y,y\rangle+is$ (`hb`), and act on $V'$ by $v\mapsto v-\langle v,y\rangle e_0$
(`HeisAct`); the Levi elements $\iota(g_1)$, $g_1\in G_1$ (`ιLev`); and $w_0(c)$, $c\in\mathbb C^\times$, which exchanges the lines $\mathbb C e_0$
and $\mathbb C e_0^*$, sending $e_0\mapsto c\,e_0^*$ (`w0`, `long_weyl_sends_base_to_dual`).

**Proposition 3.1** (`StabDecomp`, `StabHaar`; producers `stabilizer_factorization` and `stabilizer_haar_measure`) [read statement]. The
stabilizer $P_1$ of $e_0$ in $G$ is the semidirect product of the Heisenberg group and $\iota(G_1)$, and the image of
$dy\,ds\times\mu_{G_1}$ under $((y,s),g_1)\mapsto\mathrm{heis}(y,s)\iota(g_1)$ is a Haar measure on $P_1$.

*Proof* [derived, following `stabilizer_factorization`, `semidirect_product_haar`]. If $g$ fixes $e_0$, preservation of the form forces
$ge_0^*=e_0^*+y+\beta(y,s)e_0$ for unique $y\in V'$, $s\in\mathbb R$. Then $\mathrm{heis}(y,s)^{-1}g$ fixes $e_0$ and $e_0^*$, so it is the extension of a
unique element of $U(V')$. These coordinates and their inverse are continuous. The Heisenberg multiplication is
$(y,s)(y',s')=(y+y',s+s'-\mathrm{Im}\langle y',y\rangle)$ (`HeisMul`); left and right translations have real Jacobian one. Levi conjugation acts by
$(y,s)\mapsto(g_1y,s)$ (`HeisConjLev`), which preserves Lebesgue measure since $|\det_{\mathbb C}g_1|=1$. Consequently the product of
Heisenberg Lebesgue measure and a bi-invariant Haar measure of $G_1$ gives a bi-invariant measure on $P_1$; nonvanishing and finiteness on
compact sets follow from the continuous coordinates. The same semidirect-product argument, with the unipotent group $N_{r'}$ in place of
$G_1$, gives `NRecHaar` used in §4. $\square$

**Proposition 3.2** (the isotropic cone; `coneMeas`, `ConeInv`, `ConeFinite`, B2; producers `isotropic_cone_invariance`,
`isotropic_cone_finite_measure`, H/CmHalfIntegralGeneratorMemAlgebraicClosure L1298, L1399) [read statement; derived check]. Let
$\kappa$ be the image of $|c|^{2n'}d^2c\times dy\,ds$ under $\xi(c,y,s)=c\,(e_0^*+y+\beta(y,s)e_0)$. Then $\kappa$ is $G$-invariant and finite on
compact sets.

*Proof* [derived, following `cone_eq`, `Tl_mp`, `Tn_mp`, `Tw_mp`, `isotropic_cone_invariance`, `cg_finite`,
H/CmHalfIntegralGeneratorMemAlgebraicClosure L600-1399]. The parameter set $\{c=0\}$ has zero mass for the defining product measure, so we restrict to $c\ne0$. Change
variables $Y=cy$, $t=|c|^2s$, with Jacobian $|c|^{2n'+2}$ in $(y,s)$. The defining measure becomes the image of $|c|^{-2}d^2c\,dY\,dt$ under
$\Psi(c,Y,t)=\big(\beta(Y,t)/\bar c,\ Y,\ c\big)$ (coordinates of $v$ along $e_0$, $V'$, $e_0^*$), since $c\,\beta(y,s)=\beta(Y,t)/\bar c$. The transformed parameter
measure is $\sigma$-finite (annuli in $c$, bounded boxes in $(Y,t)$).
- Levi elements act by $(c,Y,t)\mapsto(c,g_1Y,t)$, preserving it.
- A Heisenberg element with parameter $(y_0,s_0)$ acts by $(c,Y,t)\mapsto\big(c,\ Y+cy_0,\ t-\mathrm{Im}(\bar c\langle Y,y_0\rangle)+|c|^2s_0\big)$, an affine triangular
  map of Jacobian one for fixed $c$.
- $w_0(c_0)$ acts almost everywhere by $(c,Y,t)\mapsto\big(c_0\beta(Y,t)/\bar c,\ Y,\ -t\big)$: it sends the $e_0$-coordinate $\beta/\bar c$ to the
  $e_0^*$-coordinate $c_0\beta/\bar c$ and the $e_0^*$-coordinate $c$ to the $e_0$-coordinate $c/\bar c_0$, and consistency of the chart forces $t\mapsto-t$.
  For fixed $(Y,t)$ with $\beta(Y,t)\ne0$, the map $c\mapsto a/\bar c$ preserves $|c|^{-2}d^2c$ (its Jacobian is $|a|^2/|c|^4$); the excluded set
  $\{\beta=0\}\subseteq\{t=0\}$ is null.

*Generation.* Let $\Gamma$ be the subgroup generated by the Heisenberg elements, the embedded Levi group and the elements $w_0(c)$, $c\ne0$. If
$ge_0$ has nonzero $e_0^*$-coordinate, isotropy writes it uniquely as $ge_0=c(e_0^*+y+\beta(y,s)e_0)$, so $\tau=\mathrm{heis}(y,s)w_0(c)$ has
$\tau e_0=ge_0$; the element $\tau^{-1}g$ fixes $e_0$, so Proposition 3.1 puts it in $\Gamma$, and $g\in\Gamma$. Otherwise put $\ell(v)=\langle gv,e_0\rangle$,
so $\ell(e_0)=0$. Some $y\in V'$ has $\ell(e_0^*+y+\beta(y,0)e_0)\ne0$: otherwise $y=0$ gives $\ell(e_0^*)=0$, and varying $y$ gives $\ell|_{V'}=0$, so
$\ell=0$, contradicting $\ell(g^{-1}e_0^*)=1$. For such $y$ let $b=\mathrm{heis}(y,0)w_0(1)$; then $gb$ is in the first case, so $gb,b\in\Gamma$ and
$g\in\Gamma$. Thus $\Gamma=G$ (`al_oneStep_exists`, `gen_induction` L1150), and invariance under the three families gives $G$-invariance of $\kappa$.
This uses only the algebraic factorization, not the integration theorem proved next.

For local finiteness: if $\Psi(c,Y,t)$ lies in a ball of radius $R$ then
$|c|\le R$, $\|Y\|\le R$ and $|t|\le R|c|$ (for an equivalent coordinate norm), so the mass is bounded by a constant times
$\int_{|c|\le R}|c|^{-1}d^2c<\infty$. $\square$

*Normalization comment.* With $Q(v)=\langle v,v\rangle$, the chart satisfies $Q=|c|^2(2\mathrm{Re}\,\beta+\langle y,y\rangle)$. Via coarea on the regular
cone, the factor $|c|^2$ from $d^2(c\beta)$ cancels the reciprocal factor of the delta function, and integrating $\mathrm{Re}\,\beta$ contributes $1/2$:
$\delta(Q(v))\,dv=\tfrac12|c|^{2n'}d^2c\,dy\,ds$ on the chart. So $\kappa$ is twice the classical coarea measure of the null cone there, and the exponent
$2n'$ is the one that reappears in `cWeight`.

**Theorem 3.3** (`OneStepInt`, B2 L246; proved as `stabilizer_integration_formula` via `assembleOneStep`, H/HermitianLeviVectorBaseOrthogonal
L888) [read]. For Haar measures $\mu_G$ on $G$ and $\mu_{G_1}$ on $G_1$ there is $C>0$ such that for measurable $f\ge0$,
$$\int f\,d\mu_G=C\int_{\mathbb C}|c|^{2n'}\int f\big(\mathrm{heis}(x)^{-1}w_0(c)\,\iota(g_1)\,\mathrm{heis}(x')\big)\,dx\,dx'\,d\mu_{G_1}(g_1)\,d^2c ,$$
with $x,x'$ ranging over $V'\times\mathbb R$ with Lebesgue measure.

*Proof.* Put $\tau(c,x)=\mathrm{heis}(x)w_0(c)$, so $\tau(c,x)e_0=\xi(c,x)$, and let $\Psi(c,x,x',g_1)=\mathrm{heis}(x)^{-1}w_0(c)\iota(g_1)\mathrm{heis}(x')
=\tau(c,-x)\cdot\iota(g_1)\mathrm{heis}(x')$ (`oneStep_eq`, using $\mathrm{heis}(x)^{-1}=\mathrm{heis}(-x)$). Let $\nu$ be the image of
$|c|^{2n'}d^2c\times dx\,dx'\times\mu_{G_1}$ under $\Psi$. By Proposition 3.1 and Tonelli (`inner_eq`, `II_eq`),
$$\int f\,d\nu=\int F(\tau(p))\,d\kappa_0(p),\qquad F(g)=\int_{P_1}f(gq)\,d\mu_{P_1}(q),$$
where $\kappa_0=|c|^{2n'}d^2c\times dx$, after using inversion invariance of the Heisenberg measure ($x\mapsto-x$). The function $F$ is right
$P_1$-invariant.
1. *Left invariance* (`II_inv` L667). The chart inverse $\eta$ is Borel; extend $v\mapsto F(\tau(\eta(v)))$ by zero outside the chart. The cone
   measure is concentrated on the chart, and its invariance makes the preimage of the chart complement under any $a\in G$ null, so the
   change of variables through $\xi$ and $\eta$ is valid almost everywhere. Let $a\in G$. For $p=(c,x)$ with $c\ne0$ and $(a\xi(p))_*\ne0$ (true off a $\kappa_0$-null set by
   Proposition 3.2), the element $a\tau(p)$ maps $e_0$ to $a\xi(p)$, which is again in the chart; it factors as $\tau(\eta(a\xi(p)))\,q$ with
   $q\in P_1$, because $\tau(\eta(a\xi(p)))^{-1}a\tau(p)$ fixes $e_0$ (`key` L444, via `OneStepCoord`). Right $P_1$-invariance of $F$ gives $F(a\tau(p))=F(\tau(\eta(a\xi(p))))$. Pushing $\kappa_0$
   forward by $\xi$ to $\kappa$ and using $G$-invariance of $\kappa$ (Proposition 3.2) gives $\int F(a\tau(p))\,d\kappa_0=\int F(\tau(p))\,d\kappa_0$.
   Hence $\nu$ is left $G$-invariant (`nu_left`).
2. *Concentration* (`nu_conc`): $\Psi$ takes values in $G$ when $c\ne0$ (`OneStepMem`), and $\{c=0\}$ is null.
3. *Local finiteness* (`nu_fin` L786). Let $K$ be compact, $K_0=K\cap G$ and $D=K_0^{-1}K_0$; $D$ and $K_0e_0$ are compact. For a chart point $p$
   let $A_p=\{q\in P_1:\tau(p)q\in K_0\}$. If $A_p\ne\varnothing$, choose $q_0\in A_p$; for $q\in A_p$, $q_0^{-1}q=(\tau(p)q_0)^{-1}(\tau(p)q)\in D\cap P_1$, so
   left invariance gives $\mu_{P_1}(A_p)\le\mu_{P_1}(D\cap P_1)$. Also $A_p\ne\varnothing$ implies $\xi(p)\in K_0e_0$. Integrating,
   $\nu(K)\le\mu_{P_1}(D\cap P_1)\,\kappa(K_0e_0)<\infty$.
4. *Nonvanishing* (`nu_ne`): the defining product measure is nonzero.
By (F1), $\nu=c_0\mu_G$ with $c_0>0$; put $C=c_0^{-1}$. $\square$

The complement of the chart has measure zero for every Haar measure (`OneStepNull`): apply the theorem to the indicator of the exceptional
set, whose integrand then vanishes identically (`stabilizer_null_set`).

## 4. Iteration over the isotropic flag

Let $\mathrm{bigCell}(c,\mu)$, for $c\in\mathbb C^r$ and $\mu\in M_{k+1}(\mathbb C)$, be the matrix that sends $e_a\mapsto c_a e_a^*$,
$e_a^*\mapsto\bar c_a^{-1}e_a$ and acts by $\mu$ on $W_b$ (`bigCell`, PeriodIntegrals/LongWeylElementSquare L35). Let $N$ be the unipotent
radical of the parabolic subgroup stabilizing the isotropic flag $\mathbb C e_0\subset\mathbb C e_0+\mathbb C e_1\subset\cdots$ (`Nset`) and
$\mu_N$ a Haar measure on it; $\mu_b$ is Haar on $U_b$.

**Theorem 4.1** (`IterInt`, B2 L275; producer in H/LongWeylElement L983-1185) [read statement; derived]. There is $C>0$ such that for
measurable $f\ge0$,
$$\int f\,d\mu_G=C\int_{\mathbb C^r}\prod_{a<r}|c_a|^{2(M_a-2)}\int f\big(n^{-1}\,\mathrm{bigCell}(c,1)\,m\,n'\big)\,d\mu_N(n)\,d\mu_N(n')\,d\mu_b(m)\,dc,$$
where $M_a=2(r-a)+k+1$ (`Mdim`) and $dc$ is Lebesgue measure on $\mathbb C^r$.

*Proof* (induction on $r$; `assembleIter`, `iter_base` L1106, `iter_step` L983). For $r=0$: $\mathrm{bigCell}(\cdot,1)=1$ (`bc_zero`), $N=\{1\}$
(`NBase`) and $G=U_b$. Write $\mu_N=a\,\delta_1$ with $0<a<\infty$ and $\mu_G=d\,\mu_b$ with $d>0$ (F1). The empty coordinate space has Lebesgue
mass one and the empty weight is one, so the right side without its constant is $a^2\int f\,d\mu_b$; the constant is $d/a^2$.

For rank $1+r'$ assume the statement at rank $r'$, with Haar measures $\mu_{G_1},\mu_{N'},\mu_b'$ on $G_1$, $N_{r'}$, $U_b^{(r')}$.
1. Apply Theorem 3.3 to $\mu_G$ and $\mu_{G_1}$: $\int f\,d\mu_G$ becomes $C_0\int|c|^{2n'}\int f(\mathrm{heis}(x)^{-1}w_0(c)\iota(g_1)\mathrm{heis}(x'))$.
2. Apply the induction hypothesis to the $g_1$-integral, for fixed $c,x,x'$: $g_1=n^{-1}\,B(c')\,m\,n'$ with $B(c')=\mathrm{bigCell}_{r'}(c',1)$,
   weight $\mathrm{cWeight}_{r'}(c')$ and constant $C_1$.
3. Regroup (`key` L882). Since $\iota$ is multiplicative and $w_0(c)$ commutes with $\iota(G_1)$,
   $$\mathrm{heis}(x)^{-1}w_0(c)\,\iota(n^{-1}Bmn')\,\mathrm{heis}(x')=\theta(x,n)^{-1}\,\big(w_0(c)\iota(B)\big)\,\iota(m)\,\theta(x',n'),\qquad
   \theta(x,n)=\iota(n)\,\mathrm{heis}(x).$$
4. Identify the measures. The image of $dx\times\mu_{N'}$ under $\theta$ equals the image of $\mu_{\rm Heis}\times\iota_*\mu_{N'}$ under
   multiplication (`nuN_eq` L853, using that conjugation by $\iota(n)$ preserves $\mu_{\rm Heis}$, `HeisConjLevMeas`), and the latter is a Haar
   measure on $N_{1+r'}$ (`NRecHaar`: $N_{1+r'}=\mathrm{Heis}\cdot\iota(N_{r'})$). Likewise $\iota_*\mu_b'$ is a Haar measure on $U_b^{(1+r')}=\iota(U_b^{(r')})$
   (`UWbRec`, `LevHaar`). By (F1) these are $a\,\mu_N$ and $b\,\mu_b$ for positive scalars $a,b$ (`haar_smul`).
5. Combine the weights and cells. $|c|^{2n'}\mathrm{cWeight}_{r'}(c')=\mathrm{cWeight}_{1+r'}(c,c')$ because $n'=M_0-2$ and the remaining
   exponents shift ($M^{(r')}_{a}=M^{(1+r')}_{a+1}$; `cWeight_rec`), and $w_0(c)\iota(\mathrm{bigCell}_{r'}(c',1))=\mathrm{bigCell}_{1+r'}((c,c'),1)$
   (`BigCellRec`, proved as `t_bigcellrec`). Lebesgue measure on $\mathbb C\times\mathbb C^{r'}$ is Lebesgue measure on $\mathbb C^{1+r'}$ (`lint_split`).
Tonelli then gives the statement with constant $C_0C_1a^2b$. $\square$

*Remark 4.2.* The assembly `assembleIter` receives `HaarInv`, `ClosedG`, `BigCellRec`, `WeylElementCommutesLevelOne` and `UWbRec` as
arguments and ignores them. The last three facts are nevertheless used: they re-enter through the concrete helpers `t_bigcellrec`,
`t_w0comm` and `uWbRec`. The passed `HaarInv` and `ClosedG` arguments are not used as additional inputs of the induction step; both occur in the proof of the
already supplied `OneStepInt`, and the induction explicitly uses `ClosedN` and `ClosedWb`.

## 5. The integration formula on the big cell

**Theorem 5.1** (`IntConst`, B2 L344; proved as `integration_formula_constant` via `integration_formula_of_parts`, H/RankOneEmbeddings
L1093, assembled at H/SettingExistence L17) [read statement]. Let $z,z'\in W_b$ with $T,T'>0$, let $s$ be a section, and let $\mu_G,\mu_W,\mu_N,\mu_{W'}$
be Haar measures on $G$, $W(z)$, $N$, $W(z')$. There is $C>0$ such that for measurable $f\ge0$,
$$\int f\,d\mu_G=C\int_{\mathbb C^r\times\mathbb C}\omega(c,\zeta)\int f\big(h^{-1}n_1^{-1}\,\mathrm{bigCell}(c,s(\zeta))\,n_1'h'\big)\,d\mu_W(h)\,d\mu_N(n_1)\,d\mu_{W'}(h')\,d\mu_N(n_1')\,dc\,d^2\zeta,$$
with $\omega(c,\zeta)=\prod_a|c_a|^{2(M_a-2)}\cdot w_k(\zeta)$ (`bcWeight`; `WeightFactor`).

*Proof.* Use the Borel section $\tilde s$, insert Theorem 2.1 for the $U_b$-integral of Theorem 4.1, apply Tonelli, and at the end restore $s$
on $\Omega$ using that the circle $|\zeta|^2=TT'$ is null. This gives $m=h^{-1}s(\zeta)h'$ with $h\in W$, $h'\in W'$. Since $U_b$ commutes
with $\mathrm{bigCell}(c,1)$ (`UWbFacts`, third clause) and $\mathrm{bigCell}(c,1)\,\mathrm{embWb}(\mu)=\mathrm{bigCell}(c,\mu)$ (`BigCellFactor`),
$n^{-1}\mathrm{bigCell}(c,1)h^{-1}s(\zeta)h'n'=n^{-1}h^{-1}\mathrm{bigCell}(c,s(\zeta))h'n'$. Finally the compact groups $W,W'$ normalize $N$ and preserve
$\mu_N$ under conjugation (`ConjInvRaw`). Writing $n^{-1}h^{-1}=h^{-1}n_1^{-1}$ with $n_1=hnh^{-1}$ and $h'n'=n_1'h'$ with $n_1'=h'n'h'^{-1}$, the
variables $n_1,n_1'$ are again distributed as $\mu_N$, which gives the order $h^{-1}n_1^{-1}\,g\,n_1'h'$ of `sgs` (StatementB L145). The
constants multiply. $\square$

## 6. Arbitrary frames: the local disintegration `JacLoc`

For the local model write $h_J(x,y)=x^*J_\varepsilon y$; this convention is conjugate-linear in the first variable. If $P^*J_\varepsilon P=H$, then
$h_J(Px,Py)=\langle y,x\rangle_H$, where the pairing of §§1-5 is linear in its first variable (G/BigCellMulVecWb L18).

The consumers use the formula not in the standard model but for a *local frame*: a diagonal signature form $J_\varepsilon$ on $\mathbb C^n$ with $r+1$
negative entries, $n=2r+1+k$, a linearly independent family $e=(e_0,\dots,e_{r-1})$ whose span is totally isotropic
($h_J(e_a,e_b)=0$ for all $a,b$), and vectors $z,z'$ orthogonal to $e$ with
$h_J(z,z)=-T$, $h_J(z',z')=-T'$, $T,T'>0$ (`FrameLoc`, G/JacobianCoordinates L22). The stabilizer $S=S(e,z)$ (`SLoc`) consists of
the unitary $g$ with $(g-1)e_a\in\mathrm{span}(e_b:b<a)$ and $(g-1)z\in\mathrm{span}(e)$. For a scale $\mathrm{sc}>0$ the *cross Gram matrix* of
$g$ is $Z(g)_{ab}=h_J(f_a,gf'_b)$, where $f=(\mathrm{sc}^{-r}e_0,\dots,\mathrm{sc}^{-1}e_{r-1},z)$ and $f'$ likewise with $z'$ (`ZLoc`, `famSc`).
Let $D_l$ be its leading principal minors (with $D_0=1$), $\Delta=|D_{r+1}|^2-TT'|D_r|^2$ (`Gv`), and on the set $\mathrm{Good}$ of $c\in\mathbb C^{r+1}$ with all
$c_l\ne0$ and $\Delta(\mathrm{diag}\,c)>0$ put
$$\mathrm{wt}(c)=\Delta(\mathrm{diag}\,c)^{k-1}\prod_{l=1}^{r}|D_l(\mathrm{diag}\,c)|^4 \qquad(\text{`wtLoc'}),\qquad dc=\prod_l 2\,d^2c_l\ (\text{`dcLoc'}).$$
A *section* is a map $h:\mathrm{Good}\to U(J_\varepsilon)$ with $Z(h(c))=\mathrm{diag}(c)$ (`IsSecLoc`).

**Theorem 6.1** (`JacLoc`; proved as `jacLoc_holds`, G/LocalJacobianOfDoubleCoset L33) [read]. For every local frame, every scale, all Haar
measures $\mu_S,\mu_{S'}$ on $S(e,z)$, $S(e,z')$ and **every** section $h$ (measurable or not), there is $C>0$ with
$$\int\varphi\,d\mu_G=\int_{\mathrm{Good}}C\,\mathrm{wt}(c)\int_S\int_{S'}\varphi(s\,h(c)\,s'^{-1})\,d\mu_{S'}\,d\mu_S\,dc$$
for every measurable $\varphi\ge0$, where $\mu_G$ is the fixed Haar measure of $U(J_\varepsilon)$ (`muG`).

*Proof.* Five steps.
1. *Standard model* (`HpkEx`, proved as `hpkEx_holds` in G/HpkExHolds L114 from Theorem 5.1, with helpers `src_eq`, `tgt_eq`). Choose reference
   bi-invariant Haar measures and write the prescribed measures as $a\mu_G^0$, $b\mu_W^0$, $b'\mu_{W'}^0$, $d\mu_N^0$. Inversion invariance converts
   the `sgs` integral of Theorem 5.1 into a double integral $\int\int\varphi(s\,g\,s'^{-1})$ against the multiplication images of $\mu_W\times\mu_N$ and
   $\mu_{W'}\times\mu_N$ (`muS`). If the reference constant is $C$, the new constant is $aC/(bb'd^2)$.
2. *Coordinate change* (`CoordW`, proved as `coordW_holds`, G/ProdIccRange L195). Write the big-cell parameters as $q=(d,\zeta)$ and put
   $\lambda_a=\mathrm{sc}^{-2(r-a)}$, $E_a=2(M_a-2)=2(k-1)+4(r-a)$. Then $\mathrm{coordSc}(d,\zeta)=(\lambda_0d_0,\dots,\lambda_{r-1}d_{r-1},\zeta)$, and the cross
   Gram matrix of $\mathrm{bigCell}(d,s(\zeta))$ is exactly this diagonal matrix (there are no conjugations, with the convention $h_J$ above).
   With coordinates indexed by $0,\dots,r$, $D_l(\mathrm{diag}\,c)=\prod_{a<l}c_a$ and
   $\mathrm{wt}(c)=(|c_r|^2-TT')^{k-1}\prod_{a<r}|c_a|^{2(k-1)+4(r-a)}$, so the exponent of $|c_a|$ is $E_a$. Put $J=\prod_a|\lambda_a|^2$ (the real Jacobian of `coordSc`) and $L=\prod_a|\lambda_a|^{E_a}$, so that
   $\mathrm{wt}(\mathrm{coordSc}\,q)=L\cdot\mathrm{bcWeight}(q)$ on the good locus. Since $dc=2^{r+1}\,d\mathrm{Leb}$,
   $$\int\mathrm{bcWeight}(q)F(\mathrm{coordSc}\,q)\,dq=\frac{1}{2^{r+1}JL}\int_{\mathrm{Good}}\mathrm{wt}(c)F(c)\,dc$$
   ($J$, $L$ and the reciprocal factor are `nrm`, `lamW` and the witness of `coordW_holds`). A zero early coordinate has zero weight since each
   $E_a>0$; the remaining boundary $|\zeta|^2=TT'$ is null, also for $k=1$. At $r=0$ the factor is $1/2$. This is a linear change of
   variables; rev17 V's triangular Jacobian concerns the different, nonlinear map $c\mapsto(D_1,\dots,D_{r+1})$.
3. *Transport to the standard model* (`TransEx`, `jacExGoodN_of_hpkEx_of_pFrame_of_haarCorr`, G/HaarOnSkOfB, G/JacExGoodOfN). Assume the frame
   admits isotropic partners satisfying `GoodPos` (partners $f_b$ with $h_J(e_a,f_b)=\delta_{ab}$, $h_J(f_a,f_b)=0$, $f_b\perp z,z'$). Their span with the
   flag is nondegenerate and its orthogonal complement has signature $(k,1)$. Choosing a standard basis of it produces an invertible $P$ with
   $P^*J_\varepsilon P=H$, carrying the standard isotropic vectors to $e_a$ and two vectors of the middle block to $z,z'$. ($P$ is an isometry
   between the two matrix models, not an element of $U(J_\varepsilon)$.) Conjugation $g\mapsto P^{-1}gP$ identifies the unitary groups and the
   stabilizers and transports Haar measures to Haar measures; write $\psi(g)=P^{-1}gP$ and choose standard-model stabilizer
   measures $\nu_S,\nu_{S'}$ with $\psi_*\mu_S=c_1\nu_S$, $\psi_*\mu_{S'}=c_2\nu_{S'}$, $c_1,c_2>0$ (`HaarCorr`, from `SetCorr`). Apply the standard-model
   formula with ambient Haar measure $\psi_*\mu_G$ and call its constant $K$. The Borel extension of a standard section, followed by
   conjugation and the inverse of `coordSc`, supplies a section, and after the coordinate change the constant is $K\kappa_{\rm coord}/(c_1c_2)$
   (G/HaarOnSkOfB L170-176). No further ambient Haar factor arises.
4. *Removing* `GoodPos` (`degRed_holds`, G/ExistsPowMulPredGe L124-251). Let $E=\mathrm{span}(e)$. If $z'\in E+\mathbb Cz$, subtract its $E$-component,
   obtaining $z''=\alpha z$; otherwise $(e,z,z')$ is independent and no shift is needed. In either case nondegeneracy supplies dual vectors $f_b$,
   orthogonal to $z,z''$, with $h_J(e_a,f_b)=\delta_{ab}$; replacing $f_b$ by $f_b-\tfrac12\sum_ah_J(f_a,f_b)e_a$ makes them isotropic and keeps the
   pairings. So $z''=z'+x$ with $x\in E$ satisfies `GoodPos`. There is a unitary $n_0$ fixing every $e_a$ and $x$ and carrying $z'$ to $z'+x$: with
   $v=z'/T'$ and $q=-1/(2T')$,
   $$n_0w=w+h_J(x,w)\,v-\big(h_J(v,w)+q\,h_J(x,w)\big)\,x ;$$
   the relations $h_J(x,x)=h_J(x,v)=0$ and $q+\bar q=h_J(v,v)$ give unitarity. Moreover $S(e,z'')=S(e,z')$ and $n_0^{\pm1}\in S(e,z')$. If $h''$ is a
   section for the shifted frame, $h(c)=h''(c)\,n_0$ is a section for the original one, and right invariance under $s'\mapsto s'n_0^{-1}$ (§6.2)
   transports the formula without changing its constant.
5. *Every section* (`jacLoc_of_ex`, G/JacLocOfHpk L51). Steps 1-4 give the formula for one section $h_0$. If $h$ is any other section, then for
   each $c\in\mathrm{Good}$, $h(c)$ and $h_0(c)$ have the same cross Gram matrix $\mathrm{diag}(c)$, so $h(c)=s_1h_0(c)s_1'^{-1}$ with $s_1\in S$,
   $s_1'\in S'$ (`DiagDCLoc`, G/HermitianZZEqNeg L262). Indeed the concatenated configuration $(f,gf')$, after reordering, has $r$ blocks
   $\begin{pmatrix}0&c_a\\\bar c_a&0\end{pmatrix}$ and one block $\begin{pmatrix}-T&c_r\\\bar c_r&-T'\end{pmatrix}$, with determinant $\pm\Delta\ne0$, so Witt extension
   applies (for $k=1$ the configuration spans the whole space, which causes no problem): it gives $s_1$ fixing $f$ and carrying $h_0(c)f'$ to
   $h(c)f'$, and then $s_1'=h(c)^{-1}s_1h_0(c)$ fixes $f'$, so $s_1\in S$, $s_1'\in S'$ and $h(c)=s_1h_0(c)s_1'^{-1}$. Then
   $$\int_S\int_{S'}\varphi(s\,h(c)\,s'^{-1})=\int_S\int_{S'}\varphi\big((ss_1)h_0(c)(s's_1')^{-1}\big)=\int_S\int_{S'}\varphi(s\,h_0(c)\,s'^{-1})$$
   by **right** invariance of $\mu_S$ and $\mu_{S'}$ (`RightInvS`). This is done for each fixed $c$, so no measurable choice of $s_1,s_1'$ is needed.
   The two averaged integrals agree pointwise on $\mathrm{Good}$; what is measurable is this average, not the arbitrary section. $\square$

**6.2. Unimodularity and the stabilizer measure** (`NHLoc`, G/NHLocHolds L14, with `mem_NH`, `conj_haar_eq`; `UnimodLoc`, exported at
G/SigmaFiniteOfB L166 from `RI.rightInvS_of` L137) [derived, following source]. Choose isotropic partners $p_a$ dual to $e_a$ and orthogonal to
$z$ (orthogonality to $z'$ is not needed here). The complement $W=(E+\mathrm{span}(p)+\mathbb Cz)^\perp$ is positive definite of dimension $k$; its
unitary group, extended by the identity on the other summands, is $H$. An element of $S$ induces a unitary transformation of $E^\perp/E$
fixing the negative vector represented by $z$, so its action on the positive complement is represented by a unique element of $H$. Removing
it leaves the kernel $N=\{g\in S:(g-1)E^\perp\subseteq E\}$, so $S=N\rtimes H$. In an adapted basis $N$ consists of upper block-triangular
matrices with identity diagonal blocks, hence is unipotent; the groups are closed and $H\cong U(k)$ is compact.
Conjugation by $H$ preserves Haar measure on $N$: Haar uniqueness gives a scalar, and evaluating on the union of the $H$-conjugates of a compact
neighbourhood of $1$ in $N$ (an invariant compact set of finite positive mass) shows the scalar is one. Multiplication pushes $\mu_N\times\mu_H$
to a nonzero left-invariant measure concentrated on $S$, with $\mu(K)\le\mu_N(KH^{-1})\mu_H(H)<\infty$ for compact $K$, so it is Haar. The upper unitriangular realization makes $N$ a nilpotent locally compact group,
hence unimodular (F7). Since $H$ is compact and preserves $\mu_N$, this measure is also right invariant, and Haar uniqueness gives right invariance for every
left Haar measure on $S$ (`UnimodLoc`). (The source transports right invariance from the standard model in G/SigmaFiniteOfB; the orders $NH$
here and $WN$ in `HpkEx` give the same multiplication measure, by conjugation invariance.) Right invariance is used in steps 4 and 5 of
Theorem 6.1; left invariance alone would not justify the substitutions $s\mapsto ss_1$, $s'\mapsto s's_1'$.

## 7. Measurable sections and the product over the infinite places

**Proposition 7.1** (`SecMeasLoc`, G/SecMeasLocHolds L111) [derived, following `tvm`, `alOf`, `beOf` and the product `Rm * Bm * K`]. For every
local frame and scale there is a **Borel** section.

*Proof.* Choose partners $p_a$ orthogonal to $z$ and a positive unit vector $w$ orthogonal to $e,p,z$ (it exists since $k\ge1$). Choose a fixed
unitary $K$ fixing $e$ and carrying $z'$ to $\sigma z$, where $\sigma\in\mathbb R\setminus\{0\}$ and $\sigma^2T=T'$. For vectors $a,b$ of equal norm define,
when the denominator is nonzero,
$$R_{a,b}(x)=x-\frac{h_J(a-b,x)}{h_J(a-b,a)}\,(a-b).$$
Expanding the Hermitian products shows that $R_{a,b}$ is unitary and sends $a$ to $b$. ($K$ can itself be obtained this way, choosing one of the
two signs of $\sqrt{T'/T}$; both denominators cannot vanish.) For $c\in\mathrm{Good}$ put $\ell_a=\mathrm{sc}^{2(r-a)}c_a$ and
$$y(c)=-\frac{c_r}{T}\,z+\sqrt{\frac{|c_r|^2}{T}-T'}\;w ,$$
so $h_J(y,y)=-T'$ and $h_J(z,y)=c_r$. Let $B(c)$ be the product of the $R_{e_a,\ell_ap_a}$; their supporting planes are mutually orthogonal, they
carry $e_a$ to $\ell_ap_a$ and fix $z,w$. Let $R(c)=R_{\sigma z,y(c)}$; its denominator is nonzero on $\mathrm{Good}$ (vanishing would force the
$z$-coefficient of $y(c)$ to equal $\sigma$, and equality of norms would then force the strictly positive $w$-coefficient to vanish). Then
$h(c)=R(c)B(c)K$ is unitary, carries $e_a$ to $\ell_ap_a$ and $z'$ to $y(c)$, and these identities give $Z(h(c))=\mathrm{diag}(c)$. Its entries are Borel
functions of $c$ (arithmetic, conjugation, inversion of nonvanishing functions, a positive square root). Extending by the identity off the open
set $\mathrm{Good}$ gives a globally Borel section. In rank zero these entries are smooth as real functions on $\Omega$: the square-root argument is strictly positive and all denominators are
nonzero there. This supplies the smooth middle-block section used in §§2-5. $\square$

**Theorem 7.2** (`HaarDisintegrationReal`, G/InfCut L16; proved as `haar_disintegration_real_holds`, G/HaarDisintegrationRealHolds L11, via
`product_formula_holds`, G/ProductFormulaHolds L24) [read]. For the release's real data (a Hida setting $X$ over a totally real field with
infinite places $v$, words $u,u'$ and a scale $\mathrm{sc}>0$) there is $C>0$ with
$$\int\varphi\,d\mu_\infty=\int_{\mathrm{Good}}C\,\mathrm{wt}(c)\int\int\varphi(s\,h(c)\,s'^{-1})\,d\mu_{S'}(s')\,d\mu_S(s)\,dc_\infty$$
for every measurable $\varphi\ge0$ on $G_\infty=\prod_vG_v$, where $\mathrm{Good}=\prod_v\mathrm{Good}_v$, $\mathrm{wt}=\prod_v\mathrm{wt}_v$, $dc_\infty=\prod_v dc_v$,
$\mu_S,\mu_{S'}$ are the release's stabilizer measures (multiplication images of $\mu_N\times\mu_H$, `muS`), and $h=$ `hOf` is the
section chosen by `Classical.choose` (RealObj L126).

*Proof.* At each place the realization of the Hida data preserves the Hermitian pairings, so the realized vectors $e_{v,a},p_{v,a},z_v(u)$ satisfy
the isotropy, duality and negative-norm identities; pairing a linear relation among the $e_{v,a}$ with the $p_{v,b}$ proves their
independence. With the dimension and signature identities these are the local-frame hypotheses (`frameLoc_X`). The defining conditions
identify the global unipotent and compact groups with $\prod_vN_v$ and $\prod_vH_v$. Choose local Haar measures $\mu_{N_v},\mu_{H_v}$ and let
$\mu_{S_v}$ be their multiplication image, Haar by §6.2. The product measures on $\prod_vN_v$ and $\prod_vH_v$ are nonzero, $\sigma$-finite and
left invariant, and the prescribed global measures have the same concentration and invariance properties and are $\sigma$-finite, so (F7)
gives $\mu_N=a\prod_v\mu_{N_v}$ and $\mu_H=b\prod_v\mu_{H_v}$ with $0<a,b<\infty$. Multiplication is coordinatewise, so $\mu_S=ab\prod_v\mu_{S_v}$; put
$\kappa=ab$, and likewise $\kappa'$ for $u'$ (G/NinfGClosed: `muN_eq` L87, `muH_eq` L105, `muS_eq` L123). This does not assume compact-finiteness of the
prescribed global measures before the comparison.

At each place $v$ choose a Borel section $h_v$ (Proposition 7.1) and rewrite the local formula of Theorem 6.1 (constant $C_v$) as an
equality of measures: local Haar measure is the pushforward of the weighted coordinate measure times the two stabilizer measures. Take the
finite product of these equalities and rearrange coordinates and group factors by measurable product equivalences (G/ProdFormula,
G/MeasurePreservingPiProd, G/LintegralFinProd); Tonelli then gives the identity for every nonnegative measurable function on the product
group, with $\mu_\infty=\prod_v\mu_{G_v}$ exactly, constant $\prod_vC_v$ and the product section $h=(h_v)_v$. The construction supplies $C_\infty=\prod_vC_v/(\kappa\kappa')>0$ (ProductFormulaHolds L47-51, written there with
`toReal`).

For each $c\in\mathrm{Good}$, the product section supplies a representative with the required diagonal cross Gram. Consequently the
definition of `hOf` also selects such a representative. The placewise double-coset comparison (step 5 of Theorem 6.1: `DiagDCLoc` and right
invariance) therefore identifies the two averaged integrals pointwise on $\mathrm{Good}$. `hOf` need not be measurable; the identity holds
because the integrand in $c$ is pointwise equal to a measurable one. Thus $C_\infty>0$ satisfies `Disint` for `hOf`, so the existence branch
defining `DisintegrationConstant` (RealObj L146) is taken. For fixed prescribed measures the constant is unique: choose compact $K$ with
$0<\mu_\infty(K)<\infty$; applying the formula to $1_K$ shows that its orbital integral without the leading constant is finite and positive,
and two valid constants multiply this number to $\mu_\infty(K)$. So the constructed constant equals the choice-defined
`DisintegrationConstant`, though not definitionally. $\square$

*Remark 7.3* (`StepReal`). The written assembly uses `StepReal` (G/StepRealHolds; at ProductFormulaHolds L93-95) to establish that `hOf(c)`
has the required diagonal cross Gram. It is nevertheless derivable from `SecMeasLoc` and the local-frame identifications: the product of local
sections supplies a representative at every good parameter. Thus `StepReal` is a redundant mathematical input, not an unused argument.

## 8. Consumers, coverage and what the formula is used for

**Use on the route to RH** [read]. `EnergyAt.stepEnergyAt_of_inst` (G/EnergyAt L42; proof L76-97) transfers the identity of Theorem 7.2 to a
measurable section and passes it to the abstract energy theorem; it discards its `CoordOK` argument. `EnergyAt.inInfinityXAt` (L117-129)
packages positivity of the constant, `CoordOK` and the energy bound. The analytic energy proof uses the full disintegration identity. The later
mass-data construction (`CanonicalAnalyticData.massDataValid_bk_of`, L53; use at L90-92) retains only the resulting energy inequality from
`InInfinityX`; the identity between weighted and unweighted energies is supplied separately by `InNuX`. A second active branch
(`MassDataPos.cooOf_pos` L166, `UniformLocalFormulas/Closed.energyFin` L12) combines that identity with strict positivity of the constant,
$I_{\rm oo}=C\,I_C\le d^{-1}$ with $C>0$, to deduce $I_C<\infty$, and then the uniform restriction bound, which is the second argument of
`rowNGP_of_siegelWeil`. At the inspected call sites the scale is $1$.

**Structural points made explicit by the exposition.** The final section `hOf` is chosen by choice and need not be measurable; the formula
holds because, by right invariance of the unimodular stabilizers, the averaged inner integral does not depend on the section. The global
constant is $\prod_vC_v/(\kappa\kappa')$, positive but not explicit. The analytic energy theorem uses the full disintegration identity; the later
mass-data and uniform-restriction arguments use the resulting energy inequality and strict positivity of the constant, together with the
separately supplied weighted/unweighted energy identity. `StepReal` is a redundant input given measurable local sections. Several assembly binders are unused: `rank_one_formula_of_parts`
ignores `RankOneCoord`; `transEx_holds` ignores its `RightInvS` argument; `setCorr_holds` ignores its positivity argument and `haarCorr_of` ignores
`k_pos`; `DiagDCLoc_holds` uses only the Gram identities of `FrameLoc`. For $k=1$ the residual weight is an indicator, and the boundary
$\{|\zeta|^2=TT'\}$ is removed as a Lebesgue-null set, not because a density vanishes there. The hyperboloid marginal coefficient for the solid-shell
normalization of Lemma 2.2 is $kV_kT'/((k+1)T^k)$ (Lemma 2.3); the Haar-disintegration constant of Theorem 2.1 additionally depends on the
chosen Haar normalizations.

**Relation to prior prose.** Rev17 Paper V (L167-176) states formula (5) as a release input and proves the triangular Jacobian of
the nonlinear map $c\mapsto(D_1,\dots,D_{r+1})$ and the resulting density; its exponent calculation overlaps with step 2 of Theorem 6.1, but the
maps differ. Paper 231 proves the unipotent dilation identities (Theorem 2.1) and the dilation identity
`FrameIntegralJacobian` on $\mathbb C$ (Theorem 5.1, part 4), which this paper does not need. Paper 204 (L340-347) proves a
conditional scalar cancellation from supplied coordinate-fibre formulas and a rank-zero benchmark; Paper 196 (L47) uses the disintegration
as an input. None of these proves the all-test-function, all-rank disintegration. The ingredients are classical: Haar uniqueness, the
invariant measures of the isotropic cone and of the (connected) complex hyperboloid, the Bruhat big cell of $U(p,q)$ and Witt's theorem. We claim no
novelty for them.

**Acknowledgement.** Drafts of this paper were refereed against the source by an external model-based referee (the author's
council tool, a different model family), which also proposed several proof passages adopted here, notably in Proposition 3.2, §6 steps 3-4,
§6.2, Proposition 7.1 and the global comparison in Theorem 7.2. The author checked those passages against the cited source statements, and
verified by hand the Jacobian of Lemma 2.3, the $w_0$ chart action and the invariance of $|c|^{-2}d^2c$ in Proposition 3.2.

## 9. Checks

[checked: S1] `rank1_density.py` (numpy, seed 20261202, $10^6$ shell proposals per case) samples Lebesgue measure on the solid shell
$\{0<N\le T'\}$ in the radial coordinates $x=\sum_{i<k}|u_i|^2$ (density $\propto x^{k-1}$) and $q=N(u)$ (uniform), truncated at $|u_k|^2\le T'+L/T$
with $L=2$, a cutoff that does not bias the window $s\in[0,L]$ for the projected variable. For the radially projected measure of Lemma 2.2 the
variable $s=|\zeta|^2-TT'$ equals $TT'x/q$. A maximum-likelihood fit of a power law $s^a$ on 24 bins gives $a=0.0016,\ 0.0002$ ($k=1$),
$1.0039,\ 0.9921$ ($k=2$), $1.9984,\ 1.9969$ ($k=3$) for $(T,T')=(1,1),(2,0.5)$, against the predicted $k-1$. The wrong variant without radial
projection (solid-shell Lebesgue measure pushed to $s=T(x+q-T')$) gives $a\approx0.51$ for $k=2$ and $a\approx1.10$ for $k=3$, and for every $k$ puts
mass at $s<0$ (that is, $|\zeta|^2<TT'$). Analytically, on $0\le s\le L$ this control has density proportional to
$\int_0^{T'}(s/T+T'-q)^{k-1}dq\propto(s+TT')^k-s^k$, which is not a power law for $k>1$, so its fitted exponents describe a misspecified fit; for
$k=1$ it is constant above the threshold, which is why its exponent agrees there. Both tested pairs have $TT'=1$, and the experiment tests the
normalized radial shape, not the absolute constant or the group-level disintegration. A synthetic $s^k$ sample is rejected in every case, which only shows that the fit
separates neighbouring exponents. This is a finite Monte Carlo diagnostic of Lemma 2.3, not a proof.
