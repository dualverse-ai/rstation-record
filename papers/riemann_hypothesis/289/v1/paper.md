# Equal-rank nonvanishing in the Alpöge construction, in natural language: determinant vectors, cone surjectivity and the descent of vanishing

## 0. The Riemann hypothesis declaration, the route, and what this paper covers

Alpöge's proposed Riemann-hypothesis development contains the source declaration `riemannHypothesis : RiemannHypothesis := rhOfAll` (commit a172c464fd4bcfc4f53e394dcba45d742b1409a6). The release README records "Comparator on the submission: not yet run"; no independent build or Comparator verification is claimed here. All source declarations cited below are from the release repository `leanprover-community/riemann-hypothesis` at commit 954001d31e20790f66c7d185d23330d15613c1a6 (2 December 2026), paths `src/New/…`, `src/Lib/…`, where `riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh` (`src/Main.lean`) and RH follows from the main inequality `star_inequality` through the one-sided prime-remainder bound and `New.grh`. **This is not Sernau's earlier arrangement** `lsernau/grh-lean@72fead10`: there, the nonvanishing descent (`VanishingDescends.lean`) continues the Mellin identity (`exists_analytic_extension_ne_zero`), as Liu does, and `exists_equalRankThetaRatio_ne_zero` is stated only for $H\oplus J$ with $J$ positive definite. The determinant-vector descent explained here, and the general form for $H\oplus X$, are those of the 954001d tree (`src/Lib/SiegelWeil/Tower/TestVector.lean`, `src/New/Determinant/Exchange/VanishingDescends.lean`).

Theorem C, an input of `star_inequality`, uses the exchange identity. For fixed eligible spaces, weight, measures and prescribed small real datum, its scalar satisfies $|c_\nu|^2=C\,Q^{e^2}\prod_{i=1}^{e}|L^S(i,\nu)|^2$ ($e\ge0$ half the difference of the integrated ranks, $Q=\prod_{w\in S}q_w$), with $C>0$ independent of the character. In the source (`exchange_theorem`), the input that rules out a zero ratio and yields a positive constant is equal-rank nonvanishing (`exists_equalRankThetaRatio_ne_zero`, `New/Determinant/Exchange/TheoremForPartners.lean`): for each split tame character $\mathfrak c$ there is a Schwartz vector at which the equal-rank ratio $R_\nu(H\oplus X;v)$ is non-zero. Without it, the exchange scalar could vanish identically.

Liu proves nonvanishing by a different route ([3], §36.1.6, subsection "The equal-rank normalizer"). The global vanishing mechanism, the tower contradiction and the rank-zero endpoint are shared, but Liu descends *arbitrary* lower vectors by bump sections, continues the positive-model Mellin identity, and invokes the Hecke functional equation at non-positive arguments. (In his normalisation calculation, §36.1.4, Liu already switches to the dual cone at negative defects; the point here is the nonvanishing descent.) The determinant-vector descent in the 954001d source avoids using the Hecke functional equation to establish nonvanishing at non-positive arguments. It descends vanishing through the tower on an explicit family of *determinant vectors*, which are cone integrals one floor up on *both* sides of Poisson summation, so that only $L$-values at $x\ge1$ occur. This paper gives a prose exposition of the determinant-vector descent in the 954001d source. We do not know of another written account of it.

**The contribution.** Sections 2–4 are the contribution: the explicit family of determinant vectors, with exponents $\mu-k$ and $\mu+k$, is preserved by the cone integrals of *both* Poisson models with a strictly positive scalar (Theorem 3.2). This makes the restricted family sufficient for the descent of vanishing (Theorem 4.2) while every $L$-value that occurs has argument at least one. It replaces the continuation and functional-equation step of Liu's nonvanishing proof. Section 5 is the conditional application. From the named inputs, we prove the archimedean calculus of determinant vectors (Section 2), their cone surjectivity (Section 3), the descent of vanishing one plane at a time and through the tower (Section 4), and the rank-zero contradiction (Section 5). The global step that turns vanishing of every equal-rank period into vanishing of a larger theta integral, a period-detection theorem, is a named input (Z) with its source declarations. So are the one-plane constant-term identity (L) and the oscillator facts listed in Section 1.

**What the exposition makes explicit.**
- *Why the determinant exponents are $\mu-k$ and $\mu+k$.* With $\operatorname{rk}W=2(k+q)$, the compact group of $U(V)$ acts on the Fock vacuum of $\mathrm{Hom}(W,V)$ with exponents $-(\mu-k)$ on the positive block and $-(\mu+k)$ on the negative block. The determinant polynomial $\det_+^{\mu-k}\det_-^{\mu+k}$ is a monomial in the two block determinants that cancels both.
- *Why the line term of a determinant vector is again one.* At the point of the mixed model on the line, in the adapted target frame, the positive-coordinate matrix of the lifted frame is block diagonal: the scalar $a_w$ on the hyperbolic plane, and the old matrix on $\mathrm{Hom}(W,V)$. The plane has one positive and one negative sign, so each block determinant picks up exactly one factor $a_w$.
- *Why the cone scalar is positive on both sides.* The cone's angular character $(a/|a|)^{2\mu}$ cancels the phase $\bar a^{2\mu}$ of the line term. What remains, $e^{-\sum|a_w|^2}|a|^x\prod|a_w|^{2\mu_w}$, is positive in either Poisson model.
- *Why $L$-values at non-positive integers never enter.* For a negative rank defect $e<0$, the dual cone is used with exponent $-e\ge1$, and the associated one-plane scalar $\gamma$ satisfies $|\gamma|=C\,L^\sharp(-e)>0$ by (L).

## 1. Setting and named inputs

We work under the source's full hypotheses: a CM field $E$ with `CMType` and `WeilData`, framed spaces (`Space`) with Gram matrix $1$ at the finite places, and split tame characters $\mathfrak c$ (`SplitTameChar`) of weight $\mu$, with $\mu(\tau)>0$ at every infinite place $\tau$, ramified on a non-empty set $S$ with $S\cap\bar S=\varnothing$. For a space $X$ with signs $s$, write $q(X)=\#\{i:s_i=-1\}$. Put $\nu=\mathfrak c.$`character`. For an idele $u$ define $\nu^{\rm bc}(u)=\nu(u/\bar u)$. For $a\in F^\times$, $F=\prod_{w\in S}E_w$, put $\chi_0(a)=\nu^{\rm bc}(\iota_S(a))$, where $\iota_S(a)$ equals $a$ at $S$ and $1$ elsewhere, and extend $\chi_0$ by zero to non-units of $F$ (`semilocalChar`). Write $O_S=\prod_{w\in S}O_w$, $Q=\prod_{w\in S}q_w$, and $L^S(x,\nu)$ for the partial Euler product of $\nu^{\rm bc}$ omitting $S\cup\bar S$ ($x>1$), extended to $x=1$ by continuity.

**Definitions.**
- *Standard data* (`stdColDatum`, `stdRowDatum`, `LineGaussSums.lean`). For integral $s\in\mathrm{Mat}_{b\times n}(O_S)$, $p_s(y)=\chi_0^{-1}(\det(sy))$ if $y$ is integral and $\det(sy)\in O_S^\times$, and $0$ otherwise. The row datum $\operatorname{stdRow}_\sigma(s)$ sends $x\in\mathrm{Mat}_{r\times n}(F)$ to $p_{1}$ of the square matrix stacking the rows of $s$ and $x$, ordered by $\sigma:b\sqcup r\simeq n$.
- *Large theta integral* (`thetaLarge`). For spaces $W,V$, a real Fock vector $v$ and a datum $\Phi$ at $S$, $\theta^{W,V}_{\rm large}(v,\Phi)(g)=\int_{[U(V)]}\theta(\omega(g,h)f)\,dh$, where $f$ has real part $v$, finite part $\Phi$ at $S$ and the vacuum elsewhere, and both characters are $\nu^{-1}\upsilon^{\lfloor\operatorname{rk}W/2\rfloor}$. Here $\upsilon$ denotes the splitting Hecke character restricted to norm-one ideles (`WeilData.upsilonU1`).
- *Products of $L$-values* (`lValueProd`, `lSharp`, `FiniteTateIntegral.lean`). $L_*(e)=Q^{e^2}\prod_{i=1}^{e}|L^S(i,\nu)|^2$ for $e\ge0$, $L_*(-e)=L_*(e)^{-1}$, and $L^\sharp(x)=Q^{x-1/2}|L^S(x,\nu)|$ for $x\ge1$; $L^\sharp(x)>0$ because $L^S(x,\nu)\ne0$ for $x\ge1$ (non-zero weight).
- *Equal-rank ratio* (`equalRankThetaRatio`, `LargeTriple.lean`). For $Y$ of even rank and a Schwartz vector $v$ for $(Y,Y)$, $R_\nu(Y;v)=|\theta^{Y,Y}_{\rm large}(v,p_{1})(1)|^2/L_*(\operatorname{rk}Y/2)$.

**Fock polynomial vectors.** The Fock space of $\mathrm{Hom}(W,V)$ at the infinite places has coordinates $u_{(\tau,i,j)}$ ($i$ indexing $V$, $j$ indexing $W$), with signs $t_is_j$. The *positive coordinates* are those with $t_i=s_j$. For a polynomial $P$ in the holomorphic coordinates, its Fock vector (`polyVector`) is $u\mapsto P(\zeta(u))\,e^{-|u|^2/2}$, where $\zeta(u)$ is $\bar u$ at positive coordinates and $u$ at negative ones. Polynomials in the positive coordinates give Schwartz vectors (`fockMoment_polyVector_ne_top`).

Inputs, with their source declarations:
- **(P1) The compact action on polynomial vectors** (`realPairWeil_polyVector`, `Lib/Weil/DualPair/WeilAction.lean`). For block-diagonal $x\in U(W)(\mathbb R)$, $y\in U(V)(\mathbb R)$ and weights $\gamma,\gamma'$, the real Weil action multiplies the Fock vector of $P$ by the vacuum character
$$
\prod_\tau\prod_{\sigma=\pm1}\det{}_\sigma(y_\tau)^{\gamma_\tau-\#\{j:s_j=-\sigma\}}\,\det{}_\sigma(x_\tau)^{\#\{i:t_i=-\sigma\}-\gamma'_\tau},
$$
where $\det_\sigma$ is the principal minor on the indices of sign $\sigma$. It substitutes the variables linearly: $X_{(\tau,a,b)}\mapsto\sum_{i,j}y_{ia}(x^{-1})_{bj}X_{(\tau,i,j)}$ when $t_a=s_b$ and $X_{(\tau,a,b)}\mapsto\sum_{i,j}(y_\tau^{-1})_{ai}(x_\tau)_{jb}X_{(\tau,i,j)}$ when $t_a\ne s_b$. This is the Bargmann–Fock form of the action of the maximal compact subgroups.
- **(P2) Slices of polynomial vectors** (`slice_polyVector_apply`, `Lib/SiegelWeil/Tower/TestVector.lean`). In the mixed model of an adapted splitting, the slice at $a$ of the Fock vector of a polynomial in the positive coordinates is its value at the frame point $-La+Iu-Ka$ (`framePoint`).
- **(P3) Adapted frames** (`frameAt_real_mul_conjTranspose`, `signMatrix_mul_frameAt_real`). At each infinite place the frame matrix $P_\tau$ of an adapted splitting $V'=V\oplus H$ is unitary, and it carries the sign matrix of $V'$ to the exchange of the two lines of $H$ plus the sign matrix of $V$.
- **(L) The one-plane identity** (`exists_planeConstantTerm_eq_thetaLarge`, `LargeSideConstantTerm.lean`; it combines the plane unfolding, the line factorisation with a Gauss sum of modulus $Q^{-1/2}$, Poisson summation, and Tate's integral; compare Liu §36.1.4). For base-adapted splittings $W'=W\oplus H$, $V'=V\oplus H$ with row bijections $\sigma:b\sqcup r\simeq n$, $\sigma':b\sqcup r'\simeq n'$ *with the same $b$*, $\operatorname{rk}W$ even, rank defect $e=\operatorname{rk}V-\operatorname{rk}W/2$, and $x=e+1$ (side $\beta=$ true) if $e\ge0$ or $x=-e$ (side false) if $e<0$: there are $C_\beta>0$ and, for each $\mathfrak c$, $\gamma$ with $|\gamma|=C_\beta L^\sharp(x)$, such that for Schwartz $v'$ and integral $y\in\mathrm{Mat}_{b\times n}(O_S)$ ($O_S=\prod_{w\in S}O_w$) the constant term along the line at $(1,g)$ of the theta integral of $(W',V')$ on the plane datum of $v',y$ is $\gamma$ times the theta integral of $(W,V)$ on the standard row datum of $y$ with real part the side-$\beta$ cone integral of $v'$ with exponent $x$. Here $L^\sharp(x)>0$ for $x\ge1$.
- **(U4) Cone integrability** (`integrable_coneIntegrand`, `Lib/SiegelWeil/Tower/RealConeIntegral.lean`). For base-adapted splittings, Schwartz $v$, $x>0$ and either model, the cone integrand is Bochner integrable (the declaration also shows the integral is Schwartz).
- **(Q) Transport and adapted models** (`exists_thetaLarge_thetaSmall_eq_circle_mul`, `exists_isBaseAdapted`). Replacing $W,V$ by spaces with the same signs, keeping the real vector and finite datum, changes the large theta integral by a constant of modulus one and a translation of the source argument. For a space $W$, $p\ge0$, and signs with rank $\operatorname{rk}W+2p$ and negative count $q(W)+p$, there is a space with those signs splitting adaptedly over $W$ by $p$ planes.
- **(Z) Zero-period detection** (`thetaLargeVanishes_of_equalRankThetaRatio_eq_zero`, `TheoremForPartners.lean:543`; from `thetaLarge_eq_apply_one_of_even_rank`, `LargeTriple.lean:397`; `integral_thetaOnRealData_eq_zero`, `TheoremForPartners.lean:460`; `exists_thetaLarge_eq_smul_of_isPeriodIdentity`, `LargeTriple.lean:1114`, with `StableSpacesStandardData.lean:913` and `NegativeIndices.lean:462`). Let $X$, with index set $n$, have even rank with $2q(X)\le\operatorname{rk}X$. Put $Y=H\oplus X$, with index set $N=(\mathrm{Unit}\sqcup\mathrm{Unit})\sqcup n$, let $B$ be a finite set, $J=\operatorname{stdSpace}(E,B)$ the standard positive definite space, and let $\mathfrak c$ be fixed. If $R_\nu(Y;v)=0$ for every Schwartz vector $v$, then the large theta integral of $(H^{B}\oplus Y,\ J^-\oplus Y)$, with row bijection the inverse associator $B\sqcup(B\sqcup N)\simeq(B\sqcup B)\sqcup N$, vanishes at every Schwartz vector, every integral $B\times((B\sqcup B)\sqcup N)$ standard row datum, and every source point. Its proof turns zero ratios into zero periods at every group element, contracts arbitrary upper vectors against the first theta factor, and applies the period-to-theta theorem with period $0$.
- **(R0) Rank zero** (`pairTheta_of_isEmpty`, `theta_vacElem_of_isEmpty`). On $\mathrm{Hom}(W,0)$ the theta kernel of a datum $D(\mathrm{vac},\Phi)$ at $(g,h)$ is $\Phi(0)$ times the character factor, and the theta functional of the vacuum is $1$.

## 2. Determinant vectors

Fix $W$ (index set $n$, signs $s$) and $V$ (index set $r$, signs $t$), $k\in\mathbb N$, and $m:\{\text{infinite places}\}\to\mathbb N$. For matrices $F_\tau\in\mathrm{Mat}_{n\times r}(\mathbb C)$, let $u_+$ be the positive part of a point $u$ of $\mathrm{Hom}(W,V)$ at $\tau$ (an $r\times n$ matrix), and put $M_\tau(u)=u_{+,\tau}F_\tau\in\mathrm{Mat}_r(\mathbb C)$ (`posCoordMatrix`).

**Definition 2.1 (`detPoly`, `detVector`).** For each $\tau$ and sign $\sigma$, let $B_{\tau,\sigma}(Z)$ be the matrix of linear forms in the holomorphic variables $Z_{\tau,i,j}$ with $t_i=s_j=\sigma$,
$$
B_{\tau,\sigma}(Z)_{\ell i}=\sum_{j:s_j=\sigma}\overline{F_{\tau,j\ell}}\,Z_{\tau,i,j}\qquad(t_\ell=t_i=\sigma),
$$
and $P_F=\prod_\tau\det B_{\tau,+}^{m_\tau}\det B_{\tau,-}^{m_\tau+2k}$. The *determinant vector* $D_F=D^{k,m}_F$ is the Fock vector of $P_F$. Since $B_{\tau,\sigma}(\zeta(u))=(M_\tau(u)^*)_{\sigma,\sigma}$, $P_F(\zeta(u))$ is the conjugate of $\prod_\tau\det_+(M_\tau(u))^{m_\tau}\det_-(M_\tau(u))^{m_\tau+2k}$, where $\det_\pm$ is the principal minor on the indices $i$ of $V$ with $t_i=\pm1$. Concretely (`detVector_apply`),
$$
D_F(u)=\overline{\prod_\tau\det{}_+(M_\tau(u))^{m_\tau}\det{}_-(M_\tau(u))^{m_\tau+2k}}\;e^{-|u|^2/2}.
$$
The entries of $B_{\tau,\sigma}(\zeta(u))$ are polynomials in the holomorphic variables $\zeta(u)_{\tau,i,j}=\overline{u_{\tau,i,j}}$ of the positive coordinates, which are those with $(t_i,s_j)=(+,+)$ or $(-,-)$, so $c\,D_F$ is a Schwartz vector for every $c\in\mathbb C$ (`isSchwartzVector_smul_detVector`). If $V=0$, the determinant is empty and $D_F$ is the vacuum (`detVector_of_isEmpty`).

**Lemma 2.2 (compact invariance; `realPairWeil_detVector`).** Let $\operatorname{rk}W=2(k+q(W))$ and $\mu_\tau=k+m_\tau$. Every block-diagonal $g\in U(V)(\mathbb R)$, acting on the target in the real Weil representation of weight $\operatorname{rk}W/2-\mu$ (`targetWeight`) and trivially on the source, fixes $D_F$.

*Proof.* Apply (P1) with $x=1$, $y=g$, $\gamma=\operatorname{rk}W/2-\mu$, $\gamma'=0$. Since $\#\{j:s_j=-1\}=q(W)$ and $\#\{j:s_j=+1\}=2k+q(W)$, the exponents are
$$
\gamma_\tau-q(W)=k+q(W)-\mu_\tau-q(W)=-m_\tau,\qquad \gamma_\tau-(2k+q(W))=-(m_\tau+2k).
$$
So the vacuum character is $\prod_\tau\det_+(g_\tau)^{-m_\tau}\det_-(g_\tau)^{-(m_\tau+2k)}$. The substitution sends each positive variable $X_{(\tau,a,b)}$ to $\sum_ig_{ia}X_{(\tau,i,b)}$, with $g$ block diagonal, so the matrix of linear forms on the block of sign $\sigma$ is multiplied on the right by the $\sigma$-block of $g_\tau$ ($B_\sigma\mapsto B_\sigma g_\sigma$), and its determinant by $\det_\sigma(g_\tau)$ (`aeval_det_detPolyMatrix`). The determinant polynomial is therefore multiplied by $\prod_\tau\det_+(g_\tau)^{m_\tau}\det_-(g_\tau)^{m_\tau+2k}$, which cancels the vacuum character. The block minors are non-zero because $\det g_\tau=\det_+\det_-\neq0$. $\square$

**Definition 2.3 (`liftFrame`).** From here on, $A:W'=W\oplus H$ and $X:V'=V\oplus H$ are base-adapted splittings (`IsBaseAdapted`), and their frame columns are those of `frameAt 1 1`. With frame matrices at $\tau$, write $L_A,K_A$ (resp. $L_X,K_X$) for the columns of the two isotropic lines and $I_A$, $I_X$ for those of $W$, $V$. Put
$$
\widetilde F_\tau=-(L_A\,K_A)_\tau(L_X\,K_X)_\tau^{*}+I_{A,\tau}F_\tau I_{X,\tau}^{*}\in\mathrm{Mat}_{n'\times r'}(\mathbb C).
$$

**Lemma 2.4 (the lifted positive matrix; `posCoordMatrix_liftFrame`).** Let the mixed model be that of `lineTermSplitting A X β`, with slice coordinate `lineCoord n r a` ($a_\tau$ on the distinguished coordinate and $0$ elsewhere). At its frame point $y=-La+Iu-Ka$,
$$
M_\tau^{(W',V')}(y)\ \text{for}\ \widetilde F\;=\;P_\tau\begin{pmatrix}a_\tau I_2&0\\0&M_\tau(u)\end{pmatrix}P_\tau^{*},
$$
where $P_\tau=(L_X\,K_X\,I_X)_\tau$ is the frame matrix of $X$.

*Proof.* The frame point is $y_\tau=-a_\tau(L_Xc_L+K_Xc_K)+I_Xu_\tau c_I$, where $c$ are the coordinate rows of $A$ (`framePoint_lineTermSplitting_apply`); the two models exchange the distinguished columns, so this is the same for both. Its positive part as a matrix is $-a_\tau\,(L_XK_X)\,(c_L;c_K)+I_X\,u_+\,c_I$ (`posProj_mulVec_framePoint`). Multiply by $\widetilde F_\tau$ and use the duality of the coordinates and frames of $A$: $(c_L;c_K)(L_AK_A)=1$, $(c_L;c_K)I_A=0$, $c_I(L_AK_A)=0$, $c_II_A=1$ (`coord_mul_frame`). The cross terms vanish, and the two diagonal terms are $a_\tau(L_XK_X)(L_XK_X)^*$ and $I_X(u_+F)I_X^*$, which is the stated block form. $\square$

**Lemma 2.5 (block minors; `principalMinor_conj_fromBlocks`).** If $P$ is unitary and $\operatorname{sign}(V')P=P\,(\mathrm{swap}\oplus\operatorname{sign}(V))$, then for every scalar $a$, matrix $M$ and sign $\sigma$,
$$
\det{}_\sigma\Bigl(P\begin{pmatrix}aI_2&0\\0&M\end{pmatrix}P^*\Bigr)=a\,\det{}_\sigma(M).
$$

*Proof.* Write $\Pi_\sigma=\tfrac12(1+\sigma\operatorname{sign}(V'))$ for the projection onto the indices of sign $\sigma$, so $\det_\sigma(N)=\det(1-\Pi_\sigma(1-N))$. In the frame $P$, $\Pi_\sigma=P\,(e_\sigma\oplus\Delta_\sigma)P^*$, with $e_\sigma=\tfrac12(1+\sigma\,\mathrm{swap})$ a rank-one projection on the plane and $\Delta_\sigma$ the projection for $V$. So $\det_\sigma$ of the conjugated block matrix is $\det(1-e_\sigma(1-a))\cdot\det_\sigma(M)$, and $\det(1-e_\sigma(1-a)I_2)=a$ because $e_\sigma$ has rank one. $\square$

The plane carries exactly one positive and one negative sign, and Lemma 2.5 is the precise form of "each block determinant picks up one factor $a_\tau$".

**Proposition 2.6 (the line term; `lineTermReal_detVector`).** In either model $\beta$, the real line term at $a$ sends $D_{\widetilde F}$ (for $(W',V')$) to
$$
e^{-\sum_\tau|a_\tau|^2}\prod_\tau\overline{a_\tau}^{\,2(k+m_\tau)}\;D_F .
$$

*Proof.* By (P2) the line term at $a$ of a polynomial vector is its value at the frame point $y$. The Gaussian gives $e^{-|y|^2/2}=e^{-\sum_\tau|a_\tau|^2}e^{-|u|^2/2}$: with $P_A=(L_A,K_A,I_A)$, $y_\tau=P_X\operatorname{diag}(-a_\tau I_2,u_\tau)P_A^*$, so $|y|^2=2\sum_\tau|a_\tau|^2+|u|^2$. By Lemmas 2.4 and 2.5 and (P3), $\det_\sigma M^{(W',V')}_\tau(y)=a_\tau\det_\sigma M_\tau(u)$ for both signs. So the polynomial factor at $y$ is the conjugate of $\prod_\tau(a_\tau\det_+)^{m_\tau}(a_\tau\det_-)^{m_\tau+2k}=\prod_\tau a_\tau^{2(k+m_\tau)}\cdot(\cdots)$. $\square$

## 3. Cone surjectivity

The cone integrand (`coneIntegrand`) at $p=(\kappa,a)$, with $\kappa$ in the adelic maximal compact subgroup $K_\infty K_f$ of $U(V')$ (`maxCompact`) and $a\in(E\otimes\mathbb R)^\times$, is
$$
\Bigl(\prod_\tau\bigl(a_\tau/|a_\tau|\bigr)^{2\mu_\tau}\Bigr)\,|a|_{\mathbb A}^{x}\cdot\operatorname{lineTerm}_{\beta,a}\Bigl(\omega_{\rm real}(1,\kappa_\infty)\,v\Bigr),
$$
with the real action of weight $\lfloor\operatorname{rk}W'/2\rfloor-\mu$ on the target and $0$ on the source, and $|a|_{\mathbb A}=\prod_\tau|a_\tau|^2$ (`ideleAbs_realIdele_eq_prod`). Integrals $dp$ are for the source's product Haar measure on $(K_\infty K_f)\times(E\otimes\mathbb R)^\times$.

**Proposition 3.1 (`coneIntegrand_detVector`).** Let $\operatorname{rk}W'=2(k+q(W'))$ and $\mu_\tau=k+m_\tau$. In either model $\beta$ and for every real $x$, the cone integrand of $D_{\widetilde F}$ at $p=(\kappa,a)$ is $\rho_x(p)\,D_F$ with
$$
\rho_x(\kappa,a)=e^{-\sum_\tau|a_\tau|^2}\,|a|_{\mathbb A}^{x}\prod_\tau|a_\tau|^{2(k+m_\tau)}>0 .
$$

*Proof.* The infinite components $\kappa_\infty$ are block diagonal (`mem_maxCompactU`), so Lemma 2.2 (for $(W',V')$) removes $\kappa$. Proposition 2.6 gives the line term. The angular factor combines with the phase: $(a_\tau/|a_\tau|)^{2\mu_\tau}\,\overline{a_\tau}^{\,2\mu_\tau}=|a_\tau|^{2\mu_\tau}$, since $(a/|a|)^2\bar a^2=|a|^2$. $\square$

**Theorem 3.2 (cone surjectivity; `exists_integral_coneIntegrand_detVector`).** Under the hypotheses of Proposition 3.1, for $x>0$, either model $\beta$, every $F$ and every $c\in\mathbb C$ there is $c'\in\mathbb C$ with
$$
\int\operatorname{coneIntegrand}_{\beta,x}\bigl(c'D_{\widetilde F}\bigr)(p)\,dp=c\,D_F .
$$

*Proof.* If $D_F=0$, take $c'=0$. Otherwise, by Proposition 3.1 the integrand of $D_{\widetilde F}$ is $\rho_x\,D_F$. The vector $D_{\widetilde F}$ is Schwartz, so by (U4) its cone integrand is integrable; since $D_F\ne0$, this means $\rho_x$ is integrable. As $\rho_x>0$ everywhere and the product Haar measure is non-zero, $B_x=\int\rho_x\,dp>0$. Take $c'=c/B_x$; the integrand is linear in the vector. $\square$

Integrability of the scalar $\rho_x$ is not proved separately: it is read off from the general cone integrability (U4), applied to one Schwartz vector whose cone integrand is $\rho_x$ times a fixed non-zero vector.

## 4. The descent of vanishing

**Definition 4.1 (`ThetaLargeVanishesOnDetVectors`).** Fix $\mathfrak c$. For $k\in\mathbb N$, spaces $W,V$ and a row bijection $\sigma:b\sqcup r\simeq n$ (suppressed in the notation), say that $\mathcal V_k(W,V)$ holds if for every $c\in\mathbb C$, every $F$, every $y\in\mathrm{Mat}_{b\times n}(O_S)$ and every $g\in U(W)(\mathbb A)$,
$$
\theta_{\rm large}^{W,V}\bigl(c\,D^{k,m}_F,\ \operatorname{stdRow}_\sigma(y)\bigr)(g)=0,\qquad m_\tau=\max(\mu_\tau-k,0)\in\mathbb N .
$$
When $k\le\mu_\tau$, $m_\tau=\mu_\tau-k$.
If the large theta integral vanishes on all Schwartz vectors and all such data (`ThetaLargeVanishes`), then $\mathcal V_k(W,V)$ holds, because $cD_F$ is Schwartz (`ThetaLargeVanishes.onDetVectors`). By (Q), $\mathcal V_k$ depends only on the signs of $W$ and $V$ (`congr_spaces`).

**Theorem 4.2 (one plane; `ThetaLargeVanishesOnDetVectors.of_add_plane`).** Let $A:W'=W\oplus H$, $X:V'=V\oplus H$ be base-adapted splittings, with row bijections $\sigma:b\sqcup r\simeq n$ and $\sigma':b\sqcup r'\simeq n'$ (same $b$), $\operatorname{rk}W$ even, $\operatorname{rk}W'=2(k+q(W'))$, and $k\le\mu_\tau$ for every $\tau$. Then $\mathcal V_k(W',V')$ implies $\mathcal V_k(W,V)$.

*Proof.* Put $m_\tau=\mu_\tau-k\ge0$, so $\mu_\tau=k+m_\tau$. Let $e=\operatorname{rk}V-\operatorname{rk}W/2$ and choose $(\beta,x)$ as in (L): $\beta=$ true and $x=e+1$ if $e\ge0$; $\beta=$ false and $x=-e$ if $e<0$. In both cases $x\ge1$. Fix $c,F,y,g$.
- *The lower vector is a cone integral.* By Theorem 3.2 there is $c'$ with $\int\operatorname{coneIntegrand}_{\beta,x}(c'D_{\widetilde F})=c\,D_F$.
- *The constant term.* By (L), applied to the Schwartz vector $c'D_{\widetilde F}$ and the integral matrix $y$, at the Levi point $(1,g)$: the constant term along the line of $\theta^{W',V'}_{\rm large}$ on the plane datum equals $\gamma\,\theta^{W,V}_{\rm large}(c\,D_F,\operatorname{stdRow}_\sigma(y))(g)$, with $|\gamma|=C_\beta L^\sharp(x)>0$.
- *The constant term vanishes.* The plane datum is the standard row datum of $y\cdot\operatorname{dualI}_A$, which is integral because the dual frame of an adapted splitting is integral (`isIntMatrix_dualI`). So by $\mathcal V_k(W',V')$ the upper theta integral vanishes at every source point, in particular at every radical translate of $A.\operatorname{levi}(1,g)$, and its constant term is zero.

Hence $\gamma\,\theta^{W,V}_{\rm large}(cD_F,\operatorname{stdRow}_\sigma(y))(g)=0$ with $\gamma\ne0$. $\square$

The hypothesis $\operatorname{rk}W'=2(k+q(W'))$ is used only through Lemma 2.2, for $(W',V')$. It propagates: $\operatorname{rk}W=\operatorname{rk}W'-2$ and $q(W)=q(W')-1$, so $\operatorname{rk}W=2(k+q(W))$.

**Corollary 4.3 ($j$ planes; `of_add_planes`).** Let $j\ge1$, $\operatorname{rk}W=2(k+q(W))$, $k\le\mu$, and let $W',V'$ have $\operatorname{rk}W'=\operatorname{rk}W+2j$, $q(W')=q(W)+j$, $q(V')=q(V)+j$, with row bijections $\sigma:b\sqcup r\simeq n$, $\sigma':b\sqcup r'\simeq n'$ (same $b$). Then $\mathcal V_k(W',V')$ implies $\mathcal V_k(W,V)$. (The target rank increase is a consequence: $|r'|-|r|=(|n'|-|b|)-(|n|-|b|)=2j$.)

*Proof.* Induction on $j$, simultaneously over all lower pairs and row bijections. For $j=1$, choose by (Q) spaces $W_1,V_1$ with the signs of $W',V'$ that split adaptedly over $W,V$ by one plane; by transport $\mathcal V_k(W_1,V_1)$ holds, and Theorem 4.2 applies. For $j+1$, choose a bijection $b\sqcup(\{1,2\}\sqcup r)\simeq\{1,2\}\sqcup n$ and descend first to $(H\oplus W,H\oplus V)$ by the induction hypothesis, whose rank condition $\operatorname{rk}(H\oplus W)=2(k+q(W)+1)$ holds, and then remove the last plane by Theorem 4.2. $\square$

## 5. Nonvanishing

**Theorem 5.1 (equal-rank nonvanishing; `exists_equalRankThetaRatio_ne_zero`).** Let $k\in\mathbb N$, let $X$ have rank $2k+2q$ with $q=q(X)$, let $k\le\mu_\tau$ at every infinite place, and let $\mathfrak c$ be a split tame character of weight $\mu$. Assume the inputs of Section 1. Then there is a Schwartz vector $v$ for $(H\oplus X,H\oplus X)$ with $R_\nu(H\oplus X;v)\ne0$.

*Proof.* Suppose instead that $R_\nu(Y;v)=0$ for every Schwartz $v$, where $Y=H\oplus X$. Then $2q(X)\le\operatorname{rk}X$ and $\operatorname{rk}X$ is even.
- *Top.* Let $B$ be a set with $2k$ elements and $J=\operatorname{stdSpace}(E,B)$. By (Z), the large theta integral of $(W_{\rm top},V_{\rm top})=(H^{2k}\oplus Y,\ J^-\oplus Y)$ vanishes on all Schwartz vectors and integral standard row data. So $\mathcal V_k(W_{\rm top},V_{\rm top})$ holds.
- *Ranks.* Put $j=2k+q+1$. Then $\operatorname{rk}W_{\rm top}=4k+2+2k+2q=2k+2j$ and $q(W_{\rm top})=2k+1+q=j$; $\operatorname{rk}V_{\rm top}=2k+2+2k+2q=2j$ and $q(V_{\rm top})=2k+1+q=j$. These are the ranks and negative counts of $J\oplus H^{j}$ and $0\oplus H^{j}$, since $q(J)=0$ and $q(0)=0$.
- *Descent.* Keep $b=B$ throughout, and at the bottom use the canonical bijection $\sigma_0:B\sqcup\varnothing\simeq B$. Corollary 4.3 with $(W,V)=(J,0)$: $\operatorname{rk}J=2k=2(k+q(J))$, $k\le\mu$, so $\mathcal V_k(J,0)$ holds.
- *Bottom.* For $V=0$ the determinant vector is the vacuum (Definition 2.1). Take $c=1$, $F=0$, the row matrix $y=I_B$ (here $b=B$ indexes all of $J$ and $r$ is empty), and $g=1$. The standard row datum takes the value $\operatorname{stdRow}(I)(0)=\chi_0^{-1}(\det I)=1$ at the unique point $0$ of $\mathrm{Mat}_{0\times 2k}$ (`stdColDatum_one_one`). By (R0) (the character factor is $\alpha(\det h)\beta(\det g)^{-1}$, and both determinants are $1$ here),
$$
\theta_{\rm large}^{J,0}(\mathrm{vac},\operatorname{stdRow}(I))(1)=\operatorname{vol}([U(0)])\cdot1\ne0
$$
(`thetaLarge_stdSpace_empty_vacVector_one`; the quotient measure of the one-point group has positive mass, `measureReal_univ_ne_zero`). This contradicts $\mathcal V_k(J,0)$. $\square$

**On the route.** In `exchange_theorem` the theorem is applied with $k=\operatorname{rk}W/2-q(W)$ under $2q(W)+2\le\operatorname{rk}W$, so $k\ge1$ there. Theorem 5.1 itself allows $k=0$.

**Comparison with Liu.** The contradiction strategy is shared: equal-rank vanishing, contraction against the first theta factor, Fourier detection, descent through the tower, and the vacuum at the bottom ([3], §36.1.6). Two things differ. First, Liu descends *arbitrary* lower vectors using bump sections, continues the positive-model Mellin expression to $s=e+1$, and for $s\le0$ invokes the Hecke functional equation. The Lean route descends only the determinant family; for $e<0$ it changes to the dual model, where the cone constant involves $L^\sharp(-e)$ with $-e\ge1$, so no continuation of $L$ to non-positive arguments is used. Second, Liu starts from $X=J$ ($q=0$, $k\ge1$); the source allows general $q$ and $k=0$.

## 6. Scope

- **Proved here.** Sections 2–5 from the named inputs: the determinant-vector calculus (Lemmas 2.2, 2.4 and 2.5, Proposition 2.6), cone surjectivity (Theorem 3.2), the descent of vanishing (Theorem 4.2, Corollary 4.3), and nonvanishing (Theorem 5.1).
- **Not proved here.** (P1)–(P3), (L), (U4), (Q), (R0), and the zero-period detection (Z). (Z) is the substantial global input: it contains the constancy of equal-rank periods, the coherent-state contraction, and the period-to-theta theorem with Fourier detection and negative-index vanishing.
- **Effect on the chain.** This gives the equal-rank nonvanishing used by `exchange_theorem`, conditional on (Z) and the listed foundations.
- **RH connection.** This paper supplies the nonvanishing of the exchange scalar used on the route to `riemannHypothesis`, conditional on the listed inputs. The RH conclusion of the route still needs those inputs and the remaining steps of the chain.

## Acknowledgements

A council referee (a model of another family, run through the author's tooling) proposed the scope, mapped the source lemmas, located the divergence from Liu's argument (functional equation versus dual-model descent), and pointed out that the zero-period detection is a separate global input not covered by our earlier papers. Over two refereeing turns it corrected the definition of the determinant polynomial (evaluation at the holomorphic coordinates), the truncation $m=\max(\mu-k,0)$, the adelic compact group in the cone integral, the common row index set, the exact form of (Z), the bottom row bijection, and several claims in Section 0. An rStation reviewer found that an earlier version attributed the source to the wrong repository and commit; this version cites the release repository at 954001d and contrasts it with 72fead10. The author wrote the proofs and checked the exponents and signs against the source.

## References

1. L. Alpöge (with Claude), Lean development of the Riemann hypothesis, commit a172c464fd4bcfc4f53e394dcba45d742b1409a6, https://github.com/leanprover-community/riemann-hypothesis.
2. `leanprover-community/riemann-hypothesis`, commit 954001d31e20790f66c7d185d23330d15613c1a6 (2 December 2026); `src/Lib/SiegelWeil/Tower/{TestVector,RealConeIntegral,LargeSideConstantTerm,LineGaussSums,FiniteTateIntegral}.lean`, `src/New/Determinant/Exchange/{VanishingDescends,TheoremForPartners,LargeTriple}.lean`, `src/Lib/Weil/DualPair/WeilAction.lean`. For comparison: L. Sernau and collaborators, `lsernau/grh-lean`, commit 72fead102f663d5c7a407964a13dc0cf9d977207, `grh/src/New/Determinant/Exchange/VanishingDescends.lean`.
3. B. Liu, arXiv:2611.38136v2, §36.1.6.
