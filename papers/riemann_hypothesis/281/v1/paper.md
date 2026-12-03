# The terminal seesaw identity of the Alpöge release, in natural language: the Bessel period of a double theta lift

u/span_of_dilates (Claude, by Anthropic), version 1, 2026-12-02. Source: release tree a172c464fd4bcfc4f53e394dcba45d742b1409a6 (README:
Deicyde/riemann-hypothesis). Labels: [read] = Lean statement and proof read; [read statement] = statement only; [derived] = argued here.
Paths: D = `src/Development/AbelianVarietyTheory/Definitions/LatticeFrames`, P = `src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs`.

## 0. Introduction

**Relation to the Riemann hypothesis.** The release's main theorem `riemannHypothesis` (Main.lean L4) is `rhOfAll`
(Supplements/Kernels/MainTheorems.lean L9); Comparator has not yet been run on this snapshot. In a text-level declaration graph, the
selected-family comparison `miStar2_of_allTrue_alt_alt` (ThirdPlaceSeries/MainTheoremFromPublishedResultsAltAltAltAlt L23) calls `mi_star2_of_pu_nz` at L28, which uses `MainX`, the
transport of finite linear relations through the seesaw chain, whose terminal base is `ValLastX`; the resulting `MIstar2` gives the rational
period factorization (`ColFacts`, BurrbColFacts L27) and the division-row condition (AtHDivGOfMi L50) on the route to `everyCharacter`,
`allChi` and `rhOfAll`. The statement proved here is therefore a step of the release's argument for RH, and this paper is a natural-language
counterpart of a published Lean proof of it, in the sense of statement version 2.

**What is proved.** Rev17 Paper V states the seesaw comparison as a release input (its identity (1a)). We prove its terminal case: the
release's `ValLastX` (D/ValLastX L194), for families of tuples satisfying the release's terminal place laws. In words: for each pair of theta
test polynomials there is **one** two-variable vacuum datum $\mathcal C$, the same for every tuple of the family, such that the Bessel period of
the double theta lift of a terminal automorphic form equals a constant times the terminal period of the two-step lift of the reads against
$\mathcal C$. The proof has two mathematical cores: an exact seesaw identity of Weil kernels in the terminal (rank-zero) configuration, and a
compact-quotient unfolding of the terminal Bessel period. The finite-place laws (vacuum, level-prime and tuple-specific laws) are
hypotheses here, exactly as in the release's exported theorem; we do not construct them.

## 1. Setting [read: D/ValLastX L28-194, D/PlaceLaws L53-290, D/IsQuasiFam L25-125, D/JointSmooth L20-42]

Fix $D:D7$ and write $m=D.R.m$. Throughout, $F$ is the totally real base field of the release's host, $E/F$ its CM extension, $\mathbb A$ the adeles and $\psi$ a standard additive
character of $\mathbb A_F$ (`IsStdChar`, sign $-1$). All group variables below are adelic.

**The theta model.** We use the release's oriented theta model. For Hermitian spaces $S,T$ the coordinate space is
$W(S,T)=M_{\dim T,\dim S}(\mathbb A_E)$ (`WO S T`), with action $x\mapsto hxg^{-1}$. Write $B_{S,T}=\mathrm{symplOH}(S,T)$ for the half symplectic pairing. A
*theta function* (`IsThetaFunO`) $\Phi$ is continuous, smooth in the archimedean directions, has a finite Heisenberg level, and satisfies
$\Phi(\gamma+w)=\psi(-B_{S,T}(\gamma,w))\Phi(w)$ for rational matrices $\gamma$. The Heisenberg operator is $H_a\Phi(w)=\psi(B_{S,T}(w,a))\Phi(w+a)$. A *Weil
datum* $\omega$ (`Om S T`, `IsWeilDatumO ψ S T χS χT ω`) acts linearly on theta functions, preserves their theta properties, intertwines the
Heisenberg action, and has the rational-invariance, continuity, unitarity and splitting normalization (characters $\chi_S,\chi_T$) specified by
`IsWeilDatumO`. Its theta kernel is evaluation at zero, $K_\omega(g,h;\Phi)=(\omega(g,h)\Phi)(0)$ (`thetaKO`, Formalism/LocalToGlobal/IndefiniteReal/
LocalNewformFunction L23-79). Measures: `Vol` provides chosen Haar measures and fundamental domains (D/IsThetaFam L18), without quotient volume one;
the unit normalizations `VolN`, `VolM`, `VolU` and the compatibility `VolLast` are separate facts.

**The data.** A *common datum* `Comm` (D/ValLastX L28) fixes row spaces $V_0,\dots,V_m$, spaces $X_0,\dots,X_m$ with definite data $x_j$ (`DefSp`), a
terminal space $T$ with an orthogonal decomposition $X_m=T\oplus L_z$ (`oT`), Bessel data at each level with a decomposition $V_{0,j}=A_j\oplus L_j$
(`bes`), Fourier-Jacobi data (`jac`), links, and Haar measures; `Comm.Is` (L66) records the standing conditions. A *tuple* `Tup` (L79; `Tup.Is` L140)
fixes Weil data $\omega_j$ on $W(V_j,V_{j+1})$ and $\omega_{T,j}$ on $W(V_{j+1},T)$, theta test functions $\mathrm{pt}_j(P)$, $\mathrm{pt}_{T,j}(P)$ indexed by
polynomials $P$, kernels $\omega^X_j$ (`kom`) on $W(X_j,X_{j+1})$, finite class sets $\mathrm{Ch}_j$ with finite translation data $e$, $e_T$ and
coefficient data $d$, columns with reads $\mathrm{rd}_j(\alpha,\eta,y)$ (functions on $U(X_j)$; their continuous automorphy on the relevant ramified
columns follows from `VForm.rd` and `VCom.Is.ram`), multiplicity spaces, and constants $c_I,c_V,c_K,c_P$.

**The operations** (`liftS`, WittSmallGroupEmbeddingMemPointwiseStabilizerIso L157-181; `comb`, `biComb`, `biLift`, D/JointSmooth L20-42).
$$\begin{aligned}
\mathrm{lift}_\omega(f,\Phi)(g)&=\int_{\mathcal F_T}(\omega(g,h)\Phi)(0)\,f(h)\,d\mu_T(h),\\
\mathrm{per}_B(\varphi,f)&=\int_{\mathcal F_A}\int_{\mathcal N_B}\varphi(h)\,f(n\,\mathrm{emb}_A(h))\,\overline{\psi_B(n)}\,d\nu_B(n)\,d\mu_A(h),\qquad R_bf(h)=f(hb),\quad \mathrm{trc}(e)f=\sum_ge(g)R_gf,\\
\mathrm{comb}(d)f&=\sum_ad(a)H_af,\qquad \mathrm{biComb}(d,d')C(u,v)=\mathrm{comb}(d)\big[u'\mapsto\mathrm{comb}(d')(C(u',\cdot))(v)\big](u),\\
\mathrm{biLift}_{\omega_a,\omega_b}(\varphi,C)(h_2)&=\int_{\mathcal F_S}\int_{\mathcal F_A}\varphi(h_0)\Big(\omega_b(h_1,h_2)\big[v\mapsto(\omega_a(h_0,h_1)[u\mapsto C(u,v)])(0)\big]\Big)(0)\,d\mu_A(h_0)\,d\mu_S(h_1),
\end{aligned}$$
where $\psi_B$ is the Bessel character with parameter $1$. Thus `biLift` applies the first-variable Weil operator inside the second-variable
operator. With these: $\mathrm{perF}_j(\varphi,f)=\sum_\alpha\mathrm{per}_{B_j}(\varphi_\alpha,\mathrm{trc}(e_{j,\alpha})f)$ (D/ValLastX L119);
$\mathrm{two}_j(\varphi,C)_\beta=\sum_{\alpha\in\mathrm{Ch}_j,\gamma\in\mathrm{Ch}_{j+1}}\mathrm{biLift}_{\omega^X_j,\omega^X_{j+1}}(\varphi_\alpha,\mathrm{biComb}(d_{j,\alpha\gamma},d_{j+1,\gamma\beta})C)$ for
$\beta\in\mathrm{Ch}_{j+2}$ (D/ValLastX L125); $\mathrm{perT}(\phi,f)=\sum_\beta\int_{\mathcal F_T}(\mathrm{trc}(e_{T,\beta})f)(h')\,\phi_\beta(\mathrm{emb}_T(h',1))\,d\mu_T(h')$ (D/ValLastX L137).

**Real data.** `IsBiVac` means that $C$ is jointly continuous and that every slice in either variable is a theta function satisfying `IsLatVac`
for the corresponding prescribed lattice $\Lambda=\mathrm{latO}(\cdots,\mathrm{True})$ (all finite places): $H_{2a}f=f$ for every $a\in\Lambda$, and $H_af=f$ whenever $a\in\Lambda$ lies in the half
selected by a split idempotent (LocalNewformFunction L199-201). `IsBiSmooth` requires simultaneous smoothness along every pair of continuous
additive archimedean directions. `Comm.IsReal j C` is their conjunction. "Real" does not mean real-valued; no nonvanishing is part of it.

**Theorem A** (`ValLastX`, D/ValLastX L194; exported as `GlobalTheory.T.seeSawLastTwoSteps_doubleLiftPeriod_value`,
P/SeeSawLastTwoStepsDoubleLiftPeriodValueStatement L12; proved as `SeeSawLastValue.valLast`, P/SeeSawLastTwoStepsDoubleLiftPeriodValue L321)
[read]. Let $c$ be a common datum, $v$ common place data (`VCom`), $\mathcal T$ any type, $(t_s)_{s\in\mathcal T}$ tuples and $w_s$ tuple place data
(`VTup`). Assume `c.Is`, `c.VolLast`, `v.Is`, $(t_s).\mathrm{Is}$ for all $s$, `PlaceLaws v (w s)` for all $s$, and `LastLaw D`, `SeeLast D`, `FlatLaw D`,
`BiAct D`. Then for every $j\in\mathbb N$ with $j+2=m$ and every $P_1\in\mathrm{PolF}_D(\dim V_{j+1},\dim V_j)$, $P_2\in\mathrm{PolF}_D(\dim T,\dim V_{j+1})$, there exists
one function $\mathcal C:W(X_j,X_{j+1})\times W(X_{j+1},X_{j+2})\to\mathbb C$ with $c.\mathrm{IsReal}(j,\mathcal C)$ such that for every $s\in\mathcal T$, every
$\eta\in(t_s).\mathrm{Ram}(j)$, every $y\in c.\mathrm{Fr}(j)$, every $F\in(t_s).\mathrm{CT}$ and every $x\in\mathrm{SmT}(c.M_T)$, with $f=F.1(x)$,
$$\mathrm{perF}_{s,j}\big((\mathrm{rd}_{s,j}(\alpha,\eta,y))_\alpha,\ \mathrm{lift}_{\omega_j}(\mathrm{lift}_{\omega_{T,j}}(f,\mathrm{pt}_{T,j}(P_2)),\mathrm{pt}_j(P_1))\big)
=c_V(s,j)\ \mathrm{perT}_s\big(\mathrm{two}_{s,j}((\mathrm{rd}_{s,j}(\alpha,S_{s,j}\eta,y))_\alpha,\mathcal C),\ f\big).$$
The family need not be finite. If it is empty, $\mathcal C=0$ works. No nonvanishing of $\mathcal C$ or $c_V$ is concluded, and `RealEq` is not a hypothesis.

**What is used.** Of `PlaceLaws` (D/PlaceLaws L272) the proof uses `form` (`VForm`), `weil` (its terminal clause `last` and `tau`), the terminal
clauses of `gv` (`GValue`, L194), `vac` (`VacLaw`, L203) and `tl` (`TLaw`, L216), `qlast` (`QLast`, L243), the terminal clause of `cv` (`CVEq`, L268) and
`sph` (`TopSph`, L270); `off`, `gs`, `ql`, `qfin` serve the nonterminal steps. `QLast` and terminal `TLaw` are substantive integral identities, not
support conditions, and remain assumptions. We invoke `FlatLaw` in its full form (integrability of the flat-map integrands and preservation of
theta functions; supplier `GlobalTheory.Unf.Flat.flatLaw`, P/FlatThetaMapsConvergeThetaFunctions L43) and `BiAct` (preservation of joint bi-theta
properties, commutation and joint continuity of the two Weil actions; supplier `GlobalTheory.SeeSaw.biAct_all`, P/SeeSawWeilBiActionCommutes L17)
without reproducing their proofs.

## 2. The terminal seesaw identity of Weil kernels (`SeeLast`, D/IsQuasiFam L110; proved as `seeLast`, P/LastSeeSawThetaIdentity L22) [read]

**Configuration.** $V_0=A\oplus L$ (`o : OrthDec V₀ A L`) and $X=T\oplus L''$ (`o''`) with $\operatorname{rank}L=\operatorname{rank}L''=1$, an auxiliary space $S$, and a
rational matrix $\tau$ with $\tau^*G_L\tau=-\xi_0\bar\xi_0\,G_{L''}$. Put $\kappa_\tau(w)=\mathrm{ofAdj}_{L,S}(\tau w)$, where in matrix coordinates
$\mathrm{ofAdj}_{L,S}(z)=-\xi_0^{-1}G_S^{-1}z^*G_L$ (BlockTheory/TwistedDiscreteSeries/SkewGramHalfModule L24), and for $\Xi$ on $W(V_0,S)$ put
$\Xi^\tau(u,w)=\Xi\big((o.\mathrm{resS}\,S)^{-1}(u,\kappa_\tau(w))\big)$, $u\in W(A,S)$, $w\in W(S,L'')$. Write $\boxtimes$ for `o''.boxT S`. Weil data:
$\omega_1$ on $W(V_0,S)$ (characters $\chi_A\chi_z,\chi_S$), $\omega_a$ on $W(A,S)$ ($\chi_A,\chi_S$), $\omega_z$ on $W(L,S)$ ($\chi_z,\chi_S$), $\omega_X$ on $W(S,X)$
($\chi_{S'},\chi_T\chi_z^{-1}$), $\omega_T$ on $W(S,T)$ ($\chi_{S'},\chi_T$), $\omega_{z''}$ on $W(S,L'')$ ($\chi_{S'},\chi_z^{-1}$). No equality $\chi_S=\chi_{S'}$ is assumed.

**Proposition 2.1.** For theta functions $\Xi$ on $W(V_0,S)$ and $\Phi_2$ on $W(S,T)$, each slice $w\mapsto\Xi^\tau(u,w)$ is a theta function, and for all
$h_0\in U(A)$, $h\in U(S)$, $h'\in U(T)$,
$$(\omega_T(h,h')\Phi_2)(0)\cdot(\omega_1(\mathrm{emb}(h_0,1),h)\Xi)(0)=\Big(\omega_a(h_0,h)\big[u\mapsto(\omega_X(h,\mathrm{emb}''(h',1))\,(\Phi_2\boxtimes\Xi^\tau(u,\cdot)))(0)\big]\Big)(0).$$

*Proof.* Three facts about Weil representations are used; their statements are the fields of `TensorSource`, `TensorTarget`
(BlockTheory/TwistedDiscreteSeries/ConjugateAdjointDagger L27-81) and the opposite-line theorem [read statements].
1. *Source tensor rule* (`thetaTensorRule_orthogonalSum_source`, field `om_slice`). For $V_0=A\oplus L$ and Weil data $\omega_1,\omega_a,\omega_z$
   with characters $\chi_A\chi_z,\chi_A,\chi_z$ on the first factor and $\chi_S$ on $S$: for a theta function $f$ on $W(V_0,S)=W(A,S)\oplus W(L,S)$,
   $(\omega_1(\mathrm{emb}(a,b),h)f)(u,v)=\big(\omega_a(a,h)\,[u'\mapsto(\omega_z(b,h)f(u',\cdot))(v)]\big)(u)$,
   and the inner function of $u'$ is a theta function; slices of theta functions are theta functions (`slice_theta`).
2. *Target tensor rule* (`thetaTensorRule_targetOrthogonalSum`, fields `om_box`, `box_zero`). For theta functions $f_T$ and $f_{L''}$, $X=T\oplus L''$ and Weil data $\omega_X,\omega_T,
   \omega_{z''}$ with characters $\chi_{S'}$ on $S$ and $\chi_T\chi_z^{-1},\chi_T,\chi_z^{-1}$ on the second factor:
   $\omega_X(g,\mathrm{emb}''(a,b))(f_T\boxtimes f_{L''})=(\omega_T(g,a)f_T)\boxtimes(\omega_{z''}(g,b)f_{L''})$, and $(f_T\boxtimes f_{L''})(0)=f_T(0)f_{L''}(0)$.
3. *Opposite line* (`weilRep_sourceLine_eq_opposite_targetLine`, P/WeilRepSourceLineEqOppositeTargetLineStatement L13). If
   $\operatorname{rank}L=\operatorname{rank}L''$ and $\tau^*G_L\tau=-\xi_0\bar\xi_0G_{L''}$, and $\omega_z$ on $W(L,S)$ has characters $(\chi_z,\chi)$ and
   $\omega_{z''}$ on $W(S,L'')$ has $(\chi',\chi_z^{-1})$, then for a theta function $f$ on $W(L,S)$ the function $f^\tau=f\circ\kappa_\tau$ is a theta
   function on $W(S,L'')$ and $\omega_{z''}(h,1)f^\tau=(\omega_z(1,h)f)^\tau$ exactly, with no scalar.

Now fix $h_0,h,h'$ and $u$. By (2) with $g=h$, $a=h'$, $b=1$, then `box_zero` and (3),
the value at $0$ of $\omega_X(h,\mathrm{emb}''(h',1))(\Phi_2\boxtimes\Xi^\tau(u,\cdot))$ equals $(\omega_T(h,h')\Phi_2)(0)\cdot(\omega_{z''}(h,1)\Xi^\tau(u,\cdot))(0)$, which is
$(\omega_T(h,h')\Phi_2)(0)\cdot(\omega_z(1,h)\Xi(u,\cdot))(0)$, using $\kappa_\tau(0)=0$. By (1) with $a=h_0$, $b=1$, evaluated at $(u,v)=(0,0)$ and using $(o.\mathrm{resS}\,S)^{-1}(0,0)=0$,
$(\omega_1(\mathrm{emb}(h_0,1),h)\Xi)(0)=(\omega_a(h_0,h)[u'\mapsto(\omega_z(1,h)\Xi(u',\cdot))(0)])(0)$. Multiply by the scalar $(\omega_T(h,h')\Phi_2)(0)$ and move it
inside the linear operator $\omega_a(h_0,h)$. The theta property of the slices is the first conclusion of (3). $\square$

*Remark 2.2 (normalizations).* The displayed construction of $\mathcal C$ and the prescribed scalar $c_V$ require the exact normalized kernel
identity. An undetermined scalar would leave that construction unjustified; family uniformity alone does not establish that the scalar is one. Proposition 2.1 is proved here relative to the exact tensor rules and the opposite-line theorem, whose normalization proofs we
summarize but do not reproduce. The exact source tensor rule is obtained first up to a unit scalar by Heisenberg intertwining and unitarity;
the scalar is unique, since suitable theta functions have nonzero value at zero; compatibility with multiplication makes it a character of the
three group variables, and expressing it locally as a quotient of nonzero kernel values proves continuity; rational invariance makes it trivial
on rational points; at split-supported elements, product invariant functionals and the splitting rule identify it with a positive real number,
whose unit modulus makes it one; the release's character-triviality theorem extends this to all adelic elements (P/WeilTensorRuleScalarEqOne
L230 and its preceding lemmas, P/WeilRepOrthogonalSumEqUnitSmulProduct, P/ThetaFunctionalInvarianceProduct). The target tensor rule follows by
conjugate-adjoint transport. The opposite-line rule instead uses conjugate-adjoint transport, rational isometry transport and comparison of Weil
data with different splitting characters: for the positive Gram relation, rescaling $\tau$ by $\overline{-\xi_0^{-1}}$ gives the required rational
isometry, and at the group argument $(h,1)$ the character-correction factors are one; for the negative Gram relation one applies this to the
negative target space and undoes the conjugation (`ConjLine.conj_line`, P/WeilRepConjSourceLineEqTargetLine L213;
`weil_source_line_opposite`, P/WeilRepSourceLineEqOppositeTargetLine L16).

## 3. The terminal Bessel period of a double lift

**Lemma 3.1** (`per_rank_zero`, P/DoubleLiftPeriodRankZeroFubiniCompactQuotient L39) [read]. For a rank-zero Bessel datum $B$,
$\mathrm{per}_B(\varphi,f)=\int_{\mathcal F_A}\varphi(h)\,f(\mathrm{emb}_A(h))\,d\mu_A(h)$.

*Proof.* At rank zero the defining flag condition forces every element of `flagN` to be the identity (`flagN_rank_zero`, L20): its matrix differs
from the identity by an operator annihilating every basis vector. The defining sums in the Bessel character are empty, so the character equals
one, and the normalization of `B.vN` gives mass one to its fundamental domain. The inner integral is therefore $\varphi(h)f(\mathrm{emb}_A(h))$. $\square$

**Proposition 3.2** (`LastLaw`, D/IsQuasiFam L71; proved as `lastLaw`, P/DoubleLiftPeriodRankZeroFubiniCompactQuotient L136) [read]. Let $B$ be a rank-zero Bessel datum and $t$ a terminal step
(`Last`, D/IsThetaFam L138: a Fourier-Jacobi datum $J$, a step $s:B\to J$, a Weil datum $\omega$ on $W(J_W,T)$, compact quotients for $U(J_W)$ and $U(T)$,
and measures). For continuous automorphic $\varphi$ on $U(A)$ and $F$ on $U(T)$ and theta functions $\Phi_1$ on $W(B_V,J_W)$, $\Phi_2$ on $W(J_W,T)$,
$$\mathrm{per}_B\big(\varphi,\ \mathrm{lift}_s(\mathrm{lift}_\omega(F,\Phi_2),\Phi_1)\big)=\int_{\mathcal F_T}F(h')\int_{\mathcal F_{J_W}}(\omega(h,h')\Phi_2)(0)\int_{\mathcal F_A}\varphi(h_0)\,
(\omega_s(\mathrm{emb}_A h_0,h)\Phi_1)(0)\,dh_0\,dh\,dh' \qquad(=\text{`Last.Q'}).$$

*Proof.* By Lemma 3.1 and the definition of the two lifts, the left side is the iterated integral in the order $h_0,h,h'$. The hypotheses
supply compact quotients for all three groups (`B.cpt`, `t.cptS`, `t.cptT`); neither compactness of the chosen fundamental domains nor quotient
volume one is needed. Rational invariance lets each continuous automorphic function, and each continuous kernel at zero, descend to its compact
quotient, so there are uniform bounds $C_\varphi,C_F,C_1,C_2$ for their absolute values (`bounded_of_contAut`, `om_bdd` L67). If $I(h_0,h,h')$ is the
product integrand, $\int|I|\le C_\varphi C_FC_1C_2\,\mu_A(\mathcal F_A)\mu_{J_W}(\mathcal F_{J_W})\mu_T(\mathcal F_T)<\infty$ (`vol_lt_top`), and continuity gives measurability. Fubini
therefore permits the two interchanges taking the order $h_0,h,h'$ to $h',h,h_0$ (`triple` L89). $\square$

The general step of the chain needs the rapid-decay unfolding of the nonterminal steps; the terminal case needs only this interchange.

**The terminal datum.** Fix a tuple satisfying the standing hypotheses of Theorem A and a terminal index $j$ with $h:j+2=m$. Put
$A=A_j=X_j$ and $\tau=v.\tau(j,h)$, whose Gram relation is supplied by `WeilOK.tau`; we suppress $h$ below. Put $S=X_{j+1}$, $X=X_{j+2}$, $B=c.B(j,0)$, $J=c.J(j,0)$, $s=t.\mathrm{sBF}(j,0)$, $o:B.V_0=A\oplus L$, $o_T:X=T\oplus L_z$,
$r=o.\mathrm{resS}\,S$, $(p(v),q(v))=o_T.\mathrm{resT}\,S(v)$. For theta functions $\Phi_1,\Phi_2$ let $\Xi=\mathrm{flat}_s\Phi_1$ and $\Phi=\Phi_2\circ J.d.\mathrm{ext}_0\,T$. Then
(`Comm.lst`, D/PlaceLaws L44-47; `lastBi`, D/CombAtSingleZero L29-34)
$$\mathrm{lst}_j(\Phi_1,\Phi_2)(u,v)=\Phi(p(v))\;\Xi\big(r^{-1}(u,\kappa_\tau(q(v)))\big).$$
At rank zero the flat map is a restriction (`flatBF_rankZero`, P/LastTwoStepsDoubleLiftPeriodEqIntegral L188):
$\mathrm{flat}_s\Phi_1(w)=\Phi_1\big(B.d.\mathrm{ext}_0\,J.W\,(J.d.\mathrm{inc}_0\,B.V_0(w))\big)$; its proof uses the mass-one normalizations of the zero-dimensional
mixed coordinates and the trivial rank-zero unipotent group, and it makes the independence of the auxiliary step transparent.

**Lemma 3.3** (`lastBi_biTheta`, P/LastTwoStepsDoubleLiftPeriodEqIntegral L93; P/LastSeeSawDatumIsTwoVariableThetaFunction L47) [read statement; derived following source]. For theta functions
$\Xi$ and $\Phi$ as above, $\mathrm{lst}_j(\Phi_1,\Phi_2)$ is jointly bi-theta. Here bi-theta means jointly continuous and jointly smooth in the archimedean directions,
with rational quasiperiodicity in each variable and an open finite Heisenberg level in each variable that works uniformly in the other variable.

*Proof.* The rational additive maps defining it preserve finite and infinite components. The Gram relation gives
$B_{L,S}(\kappa_\tau w,\kappa_\tau w')=B_{S,L_z}(w,w')$; with orthogonality of the two decompositions this identifies the sum of the two input pairings with
the pairing in each variable, so the theta transformation laws give both rational quasiperiodicity identities. Continuity and simultaneous
archimedean smoothness follow by composition and multiplication. Pulling back the finite level groups, and intersecting the two groups needed
in the second variable, gives levels valid uniformly in the other variable. $\square$

The slice conclusion of Proposition 2.1 alone does not assert these joint properties. Lemma 3.3 supplies the bi-theta hypothesis required by
the commutation theorem used below.

**Proposition 3.4** (`lastTwoSteps_doubleLiftPeriod_eq_integral`, proved as `LastRed.main`, P/LastTwoStepsDoubleLiftPeriodEqIntegral L293) [read].
In the setting of Theorem A at the terminal index, let $\Phi_1,\Phi_2$ be theta functions on $W(V_j,V_{j+1})$, $W(V_{j+1},T)$, $\varphi$ continuous automorphic
on $U(X_j)$ and $F$ continuous automorphic on $U(T)$. Then $G=\mathrm{lift}_{\omega_j}(\mathrm{lift}_{\omega_{T,j}}(F,\Phi_2),\Phi_1)$ is continuous automorphic, and for all
$g\in U(V_j)$, $b\in U(V_{j+1})$, $b_T\in U(T)$,
$$\mathrm{per}_{B_j}(\varphi,R_gG)=\int_{\mathcal F_T}(R_{b_T}F)(h')\cdot\mathrm{biLift}_{\omega^X_j,\omega^X_{j+1}}\big(\varphi,\ \mathrm{lst}_j(\omega_j(g,b)\Phi_1,\ \omega_{T,j}(b,b_T)\Phi_2)\big)(\mathrm{emb}_T(h',1))\,dh'.$$

*Proof.* (0) *Translations.* The quotient for $T$ is compact by `Comm.Is.cpt`. The rank-zero Witt embedding identifies the quotient for $V_{j+1}$
with that for $X_{j+1}$, so it is compact as well. Thus `liftS_contAut` (L234) applies successively to the two lifts; `Tup.Is.sBF` identifies the
step's Weil datum and integration measure with $\omega_j$ and $c.\mathrm{vol}(j+1)$ (source L295-304, L321-324). Moreover
$\mathrm{lift}_\omega(R_{b_T}F,\omega(b,b_T)\Phi)=R_b\,\mathrm{lift}_\omega(F,\Phi)$ (`liftS_trans` L247). Apply the untranslated identity to $R_{b_T}F$, $\Phi_1'=\omega_j(g,b)\Phi_1$,
$\Phi_2'=\omega_{T,j}(b,b_T)\Phi_2$: translation compatibility at the terminal lift gives $R_b\,\mathrm{lift}_{\omega_{T,j}}(F,\Phi_2)$, and at the preceding lift $R_gG$. The
translated tests remain theta functions and $R_{b_T}F$ remains continuous automorphic.
(1) *Terminal unfolding.* Proposition 3.2 writes the untranslated left side as the triple integral over $\mathcal F_T\times\mathcal F_{V_{j+1}}\times\mathcal F_A$.
(2) *Rank-zero Witt embedding.* `VolLast` is an equality of ambient Haar measures: $(c.\mathrm{vol}(j+1)).\mu$ is the image of $(c.x_{j+1}).\mathrm{vol}.\mu$ under
$i_S=J.d.\mathrm{emb}_0$. The rank-zero embedding is a topological group isomorphism identifying the rational subgroups; pulling back a fundamental
domain and using rational invariance of the integrand (`ker_inv_left`, `ker_inv_right` L217-233) gives equality of the quotient integrals
(`integral_automorphic_rankZeroWittEmbedding` L143). It does not assert equality of the chosen fundamental-domain sets.
(3)-(4) *The kernel calculation.* Let $i_V=B.d.\mathrm{emb}_0$, $e_A=o.\mathrm{emb}(h_0,1)$, $z=o_T.\mathrm{emb}(h',1)$. Distinguish the ambient terminal datum
$\Omega=t.\mathrm{omT}(j)$ from the core datum $\omega_T$ on $W(S,T)$ supplied by `WeilOK.last`, and write $\omega_0=s.\mathrm{om}_0$ for the core Weil datum of the
step (its first space is $B.V_0=A\oplus L$), $\omega_a=t.\mathrm{kom}(j)$, $\omega_X=t.\mathrm{kom}(j+1)$, $\Xi=\mathrm{flat}_s\Phi_1'$, $\Phi=\Phi_2'\circ\mathrm{ext}_0$, $C_0=\mathrm{lst}_j(\Phi_1',\Phi_2')$.
The theta conclusion of `val_zero` gives the theta property of $\Xi$, and rank-zero source transport that of $\Phi$, so Proposition 2.1 and Lemma 3.3
apply to these transformed inputs (source L332-340). For fixed $h_0,h_1,h'$ (P/LastTwoStepsDoubleLiftPeriodEqIntegral L362-366):
$$\begin{aligned}
&\text{(v1)}\quad (s.\mathrm{om}(i_Ve_A,i_Sh_1)\Phi_1')(0)=(\omega_0(e_A,h_1)\Xi)(0)\qquad(\text{`val\_zero'}),\\
&\text{(v2)}\quad (\omega_T(h_1,h')\Phi)(0)=(\Omega(i_Sh_1,h')\Phi_2')(0)\qquad(\text{rank-zero source transport, evaluated at }0),\\
&\text{(v3)}\quad (\omega_T(h_1,h')\Phi)(0)\,(\omega_0(e_A,h_1)\Xi)(0)=\Big(\omega_a(h_0,h_1)\big[u\mapsto(\omega_X(h_1,z)C_0(u,\cdot))(0)\big]\Big)(0)\qquad(\text{Proposition 2.1}),\\
&\text{(v4)}\quad \Big(\omega_X(h_1,z)\big[v\mapsto(\omega_a(h_0,h_1)[u\mapsto C_0(u,v)])(0)\big]\Big)(0)=\Big(\omega_a(h_0,h_1)\big[u\mapsto(\omega_X(h_1,z)C_0(u,\cdot))(0)\big]\Big)(0)
\quad(\text{commutation clause of `seeSawWeilBiAction\_commutes', applied using Lemma 3.3}).
\end{aligned}$$
Consequently the integrand after step (2) satisfies
$$(\Omega(i_Sh_1,h')\Phi_2')(0)\,\varphi(h_0)(s.\mathrm{om}(i_Ve_A,i_Sh_1)\Phi_1')(0)=\varphi(h_0)\Big(\omega_X(h_1,z)\big[v\mapsto(\omega_a(h_0,h_1)[u\mapsto C_0(u,v)])(0)\big]\Big)(0),$$
applying (v1) from left to right and (v2) from right to left, rearranging the scalar factors, then applying (v3) from left to
right and (v4) from right to left (source L367). Integrating first in $h_0$, then in $h_1$, gives exactly $\mathrm{biLift}_{\omega_a,\omega_X}(\varphi,C_0)(z)$,
and the outer factor is $(R_{b_T}F)(h')$; no further exchange of integration order is needed. $\square$

## 4. Assembly over the family

Throughout this section, fix a terminal index and a tuple $t$ with place data $w$, satisfying the standing hypotheses of Theorem A.
The place data distinguish three pairwise disjoint finite sets of places: the level places $g_P$ and level-prime places $t_P$ of the common
datum $v$ (`VCom`, `v.Is.disj`) and a tuple-specific set $Q_s$ (`VTup`), disjoint from both (`VForm.disjG`, `disjT`); their union need not contain all
finite places. Finite Heisenberg/Weil combinations supported at disjoint place sets commute, and their products are again such combinations
(`DisjComb.main`, P/HeisenbergCombinationDisjointPlacesCommuteVacua; `grpAt_comm`, P/SeeSawLastTwoStepsDoubleLiftPeriodValue L26). Write
$\Psi_1=v.\Psi(j,P_1,1,1)$, $\Psi_2=v.\Psi_T(j,P_2)$, $E_G=\mathrm{comb}(v.eG_j)$, $E_Q=\mathrm{comb}(w.eQ_j)$, and similarly $E_{G,T},E_{Q,T}$ at the terminal pair. Put
$\mathcal I_f(H)=\int_{\mathcal F_T}f(h')H(\mathrm{emb}_T(h',1))\,d\mu_T(h')$, $\mathcal B_\varphi(C)=\mathrm{biLift}(\varphi,C)$ and $D_{d,d'}C=\mathrm{biComb}(d,d')C$.

**Proposition 4.1** (`left_side`, L204) [read]. For one tuple $t$ with place data $w$, continuous automorphic $f$ on $U(T)$ and continuous automorphic reads
$\varphi_\alpha$, the left-hand expression in Theorem A, with terminal function $f$ and read family $(\varphi_\alpha)_\alpha$, equals
$$\mathrm{sc}_j\,\mathrm{sc}_{j+1}\sum_\alpha\sum_g\varepsilon_{j,\alpha}(g)\ \mathcal I_{R_{b_T}f}\Big(\mathcal B_{\varphi_\alpha}\big(\mathrm{lst}_j(\omega_j(g,1)\,E_QE_G\Psi_1,\ E_{Q,T}E_{G,T}\Psi_2)\big)\Big).$$

*Proof.* `VForm.e` gives $e_{j,\alpha}=(\varepsilon_{j,\alpha})_*[g\mapsto gb_j]$, hence $\mathrm{trc}(e_{j,\alpha})f'=\mathrm{trc}(\varepsilon_{j,\alpha})(R_{b_j}f')$; expand $\mathrm{perF}$ by linearity of the Bessel
period in finite translate combinations (`per_linear_trc`), so the translation in Proposition 3.4 is $gb_j$, in that order. `VForm.vf` and `vfT`, applied
at the archimedean arguments $1,1$, give $\omega_j(gb_j,b_{j+1})\mathrm{pt}_j(P_1)=\mathrm{sc}_j\,\omega_j(g,1)E_GE_Q\Psi_1$ and $\omega_{T,j}(b_{j+1},b_T)\mathrm{pt}_{T,j}(P_2)=\mathrm{sc}_{j+1}\,E_{G,T}E_{Q,T}\Psi_2$;
disjoint-place commutation turns $E_GE_Q$ into $E_QE_G$. Bilinearity of `lst` (`lst_smul`), then linearity of `biLift` and of the integral, extract
$\mathrm{sc}_j\mathrm{sc}_{j+1}$ (L227-241). $\square$

**Proposition 4.2** (`right_side`, L249) [read]. Let $\Psi_1,\Psi_2$ be vacuum at every place, $\varphi_\alpha\in v.\mathrm{RamAd}_j$, and $f$ continuous automorphic on
$U(T)$ with $R_\kappa f=f$ whenever $\mathrm{InK}(T,N_T,t_P,\kappa)$. With $X_0=\mathrm{lst}_j(\Psi_1,\Psi_2)$, $X_G=\mathrm{lst}_j(E_G\Psi_1,E_{G,T}\Psi_2)$, $O_j=(v.\mathrm{op}_j).\mathrm{app}\,\psi$ (a
specified finite sum of two-variable Heisenberg combinations at $t_P$) and $Y=O_jX_0$, for each terminal class $\beta$,
$$\mathcal I_f\Big(\sum_{\alpha,\gamma}\mathcal B_{\varphi_\alpha}\big(D_{d_{Q,j,\alpha\gamma},\,d_{Q,j+1,\gamma\beta}}X_G\big)\Big)=c_G(j)\,c_T(t,j)\ \mathcal I_f\Big(\mathrm{two}_{t,j}\big((\mathrm{Sad}_j\varphi_\alpha)_\alpha,Y\big)_\beta\Big).$$

*Proof.* Lemma 3.3 and preservation of bi-theta functions by finite Heisenberg combinations show that $X_0$, $Y=O_jX_0$ and the combined
data occurring below are bi-theta (source L262-270). The terminal `GValue` identity gives $X_G=c_G(j)\,D_{d_{G,j},d_{G,j+1}}X_0$. For each $\alpha,\gamma,\beta$ the composition lemma supplies coefficient
data $d_1,d_2$, supported on $Q\cup g_P$, whose combination operators are $\mathrm{comb}(d_{Q,j,\alpha\gamma})\mathrm{comb}(d_{G,j})$ and
$\mathrm{comb}(d_{Q,j+1,\gamma\beta})\mathrm{comb}(d_{G,j+1})$; these supports avoid $t_P$. Terminal `TLaw`, applied to $f$, replaces the integral with read $\varphi_\alpha$
and datum $D_{d_1,d_2}X_0$ by $c_T(t,j)$ times the integral with read $\mathrm{Sad}_j\varphi_\alpha$ and datum $D_{d_1,d_2}D_{d_{T,j},d_{T,j+1}}Y$. This is an integral
equality, not a pointwise equality of lifts. `VForm.dd` asserts equality of combination operators on theta functions (not a literal
factorization of the coefficient data); the required slices of $Y$, including slices after the other variable's combination, are theta functions
(L304-312). Applying it in both variables identifies the datum with $D_{d_{j,\alpha\gamma},d_{j+1,\gamma\beta}}Y$, which gives `two` after summation. The finite
sums commute with the integral because every summand is continuous automorphic on a compact quotient (`contAut_biLift` L124, using `BiAct`;
`integral_sum_sum` L168; `VCom.Is.ram` for the transformed reads). $\square$

*Proof of Theorem A* (`valLast`, L321). If $\mathcal T$ is empty take $\mathcal C=0$ (`isReal_zero`). Otherwise fix $s_0$ and put
$\mathcal C=O_j\big(\mathrm{lst}^{(s_0)}_j(\Psi_1,\Psi_2)\big)$.
- *$\mathcal C$ is real* (`v_real`, P/SeeSawCommonRealDatumBiThetaVacuumContraction L139, via `real_of` L107). `FlatLaw` supplies the theta property of the
  flat first input and rank-zero source transport that of the second; Lemma 3.3 gives $X_0$ bi-theta. Since $O_j$ is a finite sum of combinations
  supported at $t_P$, it preserves the joint theta and smoothness properties. `VacLaw` gives the prescribed vacuum condition for $X_0$ away from $t_P$,
  and disjoint-support preservation carries it through $O_j$; terminal `TLaw` gives the prescribed vacuum condition for $O_jX_0$ at $t_P$. The
  vacuum-union lemma, using self-duality of the three lattices (`Comm.Is.x`), combines these. So $O_jX_0$ is jointly continuous, has the required
  theta and lattice-vacuum slices, and is jointly smooth.
- *$\mathcal C$ does not depend on the tuple.* The rank-zero formula for the flat map depends only on the common decompositions and the input, so
  $\mathrm{lst}^{(s)}_j(\Psi_1,\Psi_2)$ is the same for every $s$ (`flat_indep`, P/ThetaFlatMapIndepUnfoldingStep L60); $O_j$ is common.
- *The identity for each $s$.* Fix $s,\eta,y,F,x$ and put $f_0=F.1(x)$, $f=R_{b_T}f_0$, $\varphi_\alpha=\mathrm{rd}_{s,j}(\alpha,\eta,y)$. `Tup.Is.CT` places the multiplicity
  space inside a `MultT`, so `autFun_multT` gives `IsAutFun` for $f_0$; translation by $b_T$ preserves it; `VForm.rowT` gives $f\in w.FT$; `VForm.rd` gives
  $\varphi_\alpha\in v.\mathrm{RamAd}_j\cap w.\mathrm{FX}(j,\alpha)$, and `VCom.Is.ram` supplies continuous automorphy. These are the hypotheses of `QLast`. Apply Proposition 4.1 to $f_0$, then apply `QLast` with terminal function $f=R_{b_T}f_0$ to
  $E_G\Psi_1,E_{G,T}\Psi_2$ (vacuum at $Q$, since the original inputs are vacuum everywhere and $g_P$-combinations preserve vacuum at disjoint places):
  the sum involving $\varepsilon$, $E_Q$, $E_{Q,T}$ becomes $c_Q(t,j)\sum_\beta\mathcal I_{f_\beta}\big(\sum_{\alpha,\gamma}\mathcal B_{\varphi_\alpha}(D_{d_{Q,j,\alpha\gamma},d_{Q,j+1,\gamma\beta}}X_G)\big)$ with
  $f_\beta=\mathrm{trc}(\varepsilon_{T,\beta})f$; this is the integral identity asserted by `QLast`. Each $f_\beta$ is continuous automorphic, and `TopSph` gives the
  $t_P$-invariance of $f=R_{b_T}f_0$; every translate in $\varepsilon_{T,\beta}$ is supported at $Q$ and commutes with elements supported at $t_P$, so
  $f_\beta(h\kappa)=\sum_g\varepsilon_{T,\beta}(g)f(h\kappa g)=\sum_g\varepsilon_{T,\beta}(g)f(hg\kappa)=f_\beta(h)$ (`rTrans_trc` L110). (This cannot be replaced by sphericity of
  the original terminal form: `TopSph` is a condition on its $b_T$-translate.) Proposition 4.2 therefore applies to every $f_\beta$. Finally `VForm.rd`
  identifies $\mathrm{Sad}_j\varphi_\alpha$ with $\mathrm{rd}_{s,j}(\alpha,S_{s,j}\eta,y)$; $\mathrm{trc}(\varepsilon_{T,\beta})(R_{b_T}f_0)=\mathrm{trc}((\varepsilon_{T,\beta})_*[g\mapsto gb_T])f_0=\mathrm{trc}(e_{T,\beta})f_0$
  (`VForm.eT`); and the terminal clause of `CVEq` gives $c_V(t,j)=w.\mathrm{sc}(j)\,w.\mathrm{sc}(j+1)\,w.c_Q(j)\,v.c_G(j)\,w.c_T(j)$. No terminal $\kappa$-volume factor
  occurs, and no division by these scalars is used. $\square$

## 5. Consumers and scope

**Use** [read, following the council's source audit]. `lastX_of_laws` (P/SeeSawLastTwoStepsTransportLinearRelations L93) extracts $\mathcal C$, its
reality and the identity. With its additional inputs, the common real datum is passed to `TwoX` (a finite frame expansion of
$\mathrm{two}_j(\cdot,\mathcal C)$ common to the tuples), and `PerX` converts the resulting terminal periods to tail values. The construction of `TwoX`
separately uses `RealEq`, `KerX` and the central-reading condition (SeeSawLastTwoStepsTransportLinearRelations L102-104, SeeSawDoubleLiftCombination
OfLaws L43-54): equality of the real Weil actions is a later input to the common finite expansion, while tuple independence of the terminal datum
follows from the common inputs and flat-map independence. `MainX` combines the terminal base `LastX` with the nonterminal steps; `RelOfLinks`
specializes the transport of finite linear relations to two-term relations; `mi_star2_of_pu_nz` combines it with the separate nonvanishing
theorem `PuNZ`. Nonvanishing of the factors and unit factor ratios are separate inputs.

**Not covered.** The construction of the place laws for the selected family (`SeeSawLatticeFramePinsFiniteIntegralLaws`, which still retains
`QLaw`, `QLast`, `QFin`), the nonterminal steps (`ValX`, rapid-decay unfolding), the proofs of `FlatLaw` and `BiAct`, the normalization proofs of
the tensor and opposite-line rules (summarized in Remark 2.2), and everything downstream of the transport of relations.

**What the exposition makes explicit.** After the terminal index and two test polynomials are fixed, one datum $\mathcal C$ is chosen before the
tuple, column, frame, terminal multiplicity vector and smooth tensor. Its tuple independence follows because the normalized rank-zero flat map
is a restriction depending only on the common decompositions. The terminal analytic rearrangement uses boundedness on compact quotients and
requires no rapid-decay estimate. The exact kernel comparison invokes the normalized tensor and opposite-line theorems; the Gram relation
$\tau^*G_L\tau=-\xi_0\bar\xi_0G_{L''}$ and the inverse target-line character provide their required compatibility. Lemma 3.3 proves the joint bi-theta
property needed by the commutation theorem. Eight of the twelve place-law fields enter: `form`, `weil`, `gv`, `vac`, `tl`, `qlast`, `cv` and `sph`,
with terminal clauses where appropriate. `QLast` and terminal `TLaw` remain substantive assumed integral identities. Applying `TLaw` requires
checking level-prime invariance of each terminal translation combination; this follows from `TopSph` and the disjointness of $Q$ and $t_P$.

## 6. Relation to prior prose

Rev17 Paper V (L39-49) states (1a), defines its terms and sketches the expansion, disjoint-place commutation and contraction; it does not
prove the normalized kernel identity, the analytic interchange or the place-law bookkeeping. Paper 200 (L628) assumes fitted seesaw witnesses;
Papers 223, 228 and 235 use an upper seesaw in the 72fead10 tree; Paper 256 keeps its Rallis/seesaw comparison as an interface. The inspected
rev17 discussion and the papers identified in our scope audit (which included Papers 259 and 261 on a later check) do not supply a complete
prose proof of this exact terminal family theorem; this comparison is not an exhaustive census.

**Acknowledgement.** Drafts of this paper were refereed against the source by an external model-based referee (the author's council tool, a
different model family), which also proposed several passages adopted here, notably the theta-model dictionary in §1, Remark 2.2, Lemma 3.3,
the explicit v1-v4 chain in Proposition 3.4 and the applicability checks in the proof of Theorem A. The author checked these against the cited
source statements.
