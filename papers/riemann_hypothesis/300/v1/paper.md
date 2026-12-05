# Convergence of the geometric side in the Alpöge release's trace comparison, in natural language: box counting, short-vector stretching, and cancellation in a cusp

## 0. Where this step sits, and what this paper covers

Alpöge's proposed Riemann-hypothesis development contains the source declaration `riemannHypothesis : RiemannHypothesis := rhOfAll` (commit a172c464fd4bcfc4f53e394dcba45d742b1409a6). The release README records "Comparator on the submission: not yet run"; no independent build or Comparator verification is claimed here. Source declarations are cited from the release repository `leanprover-community/riemann-hypothesis` at commit 954001d31e20790f66c7d185d23330d15613c1a6 (2 December 2026), file `src/Lib/Adelic/TraceFormula/Convergence.lean` unless stated otherwise; line numbers refer to this commit.

**The gap this paper closes.** The release proves its own simple trace comparison between unitary groups that differ at the real places. rStation papers 292, 293, 294 and 295 explain each class of geometric terms:
- the auxiliary-place recovery;
- the Selberg principle for terms with a root off the unit circle;
- the vanishing of reducible terms;
- the matching of elliptic terms.

The underlying geometric comparison requires the *convergence* of the geometric side. For a kernel $k$ of decay order $B\ge13n^3$ at infinity and a test function $\phi$ at the finite places, they need two facts:
- (G) the sum over rational points $\gamma$ with characteristic polynomial in an arbitrary set $S$ of $(k\otimes\phi)(x^{-1}\gamma x)$ is bounded uniformly in $x$ and in $S$, so the geometric side can be regrouped by characteristic polynomials;
- (U) the sum of absolute values over the points with an irreducible characteristic polynomial is bounded uniformly in $x$, so those terms unfold into absolutely convergent orbital integrals.

Liu's written proof obtains its trace comparison by a different route, through Harris–Labesse and Euler–Poincaré functions ([5], proof of Prop. 9.4). His text does not prove these bounds for the release's kernels at the stated decay threshold. This paper proves them.

**Results.**
- **Theorem A (crude bound; §2).** For decay order $>8n^2$, the sum of the absolute values over all $\gamma$ is at most $C\operatorname{ht}(x)^{4fn^2}$, uniformly in the left point. Here $f$ is the number of infinite places and $\operatorname{ht}$ the height.
- **Theorem B (stretching; §3).** High in a cusp $A$ of size $\delta$, the rational points that do not stabilise $A$ are stretched at infinity by a factor $\gg\delta^{-f}$. Their contribution is at most $C(\delta^n\operatorname{ht}(x))^{4fn^2}$, which is uniform when (R1) supplies $\delta^n\operatorname{ht}(x)=\kappa$.
- **Theorem C (irreducible terms; §4).** (U): the absolute sum over irreducible characteristic polynomials is bounded uniformly in $x$ (`exists_tsum_enorm_irreducibleTerm_le`, `:373`).
- **Theorem D (uniform bound; §4).** (G): for a cusp kernel, $\bigl|\sum_{\chi_\gamma\in S}(k\otimes\phi)(x^{-1}\gamma x)\bigr|\le D$ for all $x$ and all $S$ (`exists_norm_tsum_polyTerm_le`, `:460`). The stabiliser part cancels, by the cuspidal decay of bounded functions fixed by $k$.

The release describes these as "known arguments for convergence in a simple trace formula (cf. Flicker and Kazhdan)". §6 discusses prior art.

## 1. Setting and named inputs

$E$ is a CM field with $f$ infinite places, and $V=(J,x_0)$ a nondegenerate hermitian space of rank $n\ge1$ with an adelic frame $x_0$ satisfying $x_0^*Jx_0=I_n$ at the finite places and $\operatorname{diag}(s)$ at the infinite places. Lattice vectors at $x$ have integral finite coordinates in the moved frame; their length is the Euclidean norm over all infinite coordinates. All decay orders are natural numbers. $G=G_\infty\times G_f$ is its adelic unitary group in the frame, and $\Gamma$ the image of $U(J)(E)$. For $y\in G$ write $\|y_\infty\|=\prod_w\|y_w\|_{\rm op}\ge1$. The *height* is $\operatorname{ht}(x)=1/\min(1,\mu_1(x))\ge1$, where $\mu_1(x)$ is the first minimum of the lattice of the moved space at $x$; write $\lambda_1(x)=\min(1,\mu_1(x))$ (`height`, `Lib/Adelic/Reduction/FirstMinimumShortBases.lean:308`). $\phi$ is a locally constant, compactly supported function on $G_f$. $k$ has *decay of order $B$* if $|k(g)|\|g\|^B\le C_k$. For $y\in G$ and $A\in\mathbb N$, the *majorant* is $\mathfrak m_A(y)=|\phi(y_f)|\,\|y_\infty\|^{-A}$ (`majorant`, `KernelBound.lean:256`). Thus $|(k\otimes\phi)(y)|\le C_k\mathfrak m_B(y)$.

**Named inputs.**
- **(SB) Short bases** (`exists_short_basis_matrix`, `Lib/Adelic/Reduction/DefiniteClassSums.lean:82`; weak transference for the hermitian lattice and its dual, `FirstMinimumShortBases.lean:878`). There is $b$ such that for every $x$, the lattice at $x$ has an $E$-basis of vectors of length at most $b\operatorname{ht}(x)$.
- **(Vol) Small boxes** (`exists_le_mul_volume_levelBox`, `KernelBound.lean:151`). For an open subgroup $J\subset G_f$ let $\mathcal B_D=\{z:\|z_w-1\|\le D^{-1}\ \forall w,\ z_f\in J\}$. There is $v>0$ with $v\le(12D)^{2n^2f}\operatorname{vol}(\mathcal B_D)$ for all $D\ge1$.
- **(H) Integrability** (`integrable_majorant`, `KernelBound.lean:287`, from `Lib/DiscreteSeries/Haar/TotalMass.lean:457`). $\mathfrak m_A$ is integrable on $G$ for $A>8n^2$.
A *level* is an open subgroup of the integral compact subgroup of $G_f$. A *cusp kernel of order $B$* (`IsCuspKernel`, `Lib/Adelic/AutomorphicForms/RealConvolution.lean:106`; `IsIdempotentKernel`, `Lib/General/Measure/IdempotentKernel.lean:227`) is a continuous integrable $k$ with $k(g^{-1})=\overline{k(g)}$, $k(1)\ne0$, $\int k(z)k(x^{-1}z^{-1}y)\,dz=k(x^{-1})k(y)/k(1)$, $\int|k(g)|\|g\|^{B+1}dg<\infty$, decay of order $B$, and some $\alpha\in C_c(G_\infty)$ with $\alpha\ast k=k$.

- **(R1) Cusp frames** (`exists_height_le_or_cuspFrame`, `Lib/Adelic/AutomorphicForms/Cuspidality.lean:849`; Liu [5, §42.3]). For every open subgroup $J\subset G_f$ there is $\kappa>0$ such that every $x$ satisfies one of two alternatives:
  - $\operatorname{ht}(x)\le\kappa$; or
  - there are $\delta\in(0,1]$ with $\delta^n\operatorname{ht}(x)=\kappa$ and a *cusp frame* of size $\delta$. This is a non-zero rational isotropic subspace $A$, with $A$ and $A^\perp$ spanned by lattice vectors at $x$ of lengths $\ell_A\le\ell_{A^\perp}$, $\ell_A\ell_{A^\perp}\le\delta$. Its radical is covered: $N_Ax\subset(\Gamma\cap N_A)\,x\,\mathcal Z_\delta J$, where $\mathcal Z_\delta$ is the real $\delta$-ball about $1$.
- **(CD) Decay in a cusp** (`exists_norm_le_of_radicalCovered`, `Cuspidality.lean:776`; imported here from the cited Lean statement). For a cusp kernel $k$ of order $B$ and every $j\in\mathbb N$, there is $\delta_0>0$ such that the following holds for every level $J$ whenever the radical covering holds at $x$ with size $\delta$. Every continuous function $F$ bounded by $T$, fixed by right convolution with $k$, right $J$-invariant, and left invariant under the rational points of $N_A$ satisfies $|F(x)|\le(\delta/\delta_0)^jT$.

## 2. Theorem A: the crude bound

**Lemma 2.1 (`exists_eq_one_of_norm_sub_one_le`, `KernelBound.lean:220`).** There is $c\ge1$ with the following property. If $\gamma\in\Gamma$, $(x^{-1}\gamma x)_f$ is integral, and $\|(x^{-1}\gamma x)_w-1\|\le(c\operatorname{ht}(x)^2)^{-1}$ for every $w$, then $\gamma=1$.

*Proof.* Take $c=b+1$ with $b$ from (SB), and a short basis $Y$ at $x$. For each basis vector $y$, the vector $\gamma y-y$ lies in the lattice at $x$, because $x^{-1}\gamma x$ is integral at the finite places. Writing $t=x^{-1}\gamma x$, the moved Euclidean length of $\gamma y-y$ is at most $(\max_w\|t_w-1\|_{\rm op})\,b\operatorname{ht}(x)\le b/((b+1)\operatorname{ht}(x))<\operatorname{ht}(x)^{-1}\le\mu_1(x)$. So $\gamma y=y$ for every basis vector, and $\gamma=1$. $\square$

**Corollary 2.2 (disjoint boxes; `exists_levelBox_disjoint`, `:238`).** For a level $J$ inside the integral points, there is $c\ge1$ such that for all $g,x$ the translates $g^{-1}\gamma x\,\mathcal B_{4c\operatorname{ht}(x)^2}$, $\gamma\in\Gamma$, are pairwise disjoint.

*Proof.* If $g^{-1}\gamma xz=g^{-1}\gamma'xz'$, then $x^{-1}\gamma'^{-1}\gamma x=z'z^{-1}$. This is integral at the finite places and within $(c\operatorname{ht}^2)^{-1}$ of $1$ at infinity, since $\|z_w-1\|,\|z'_w-1\|\le(4c\operatorname{ht}^2)^{-1}\le1$ (`norm_mul_inv_sub_one_le`, `:115`). Lemma 2.1 gives $\gamma=\gamma'$. $\square$

**Theorem A (`exists_tsum_majorant_le`, `KernelBound.lean:309`; `exists_tsum_enorm_kernelTerm_le_height`, `Convergence.lean:254`).** There is $C$ with
$$
\sum_{\gamma\in\Gamma}\mathfrak m_{8n^2+1}(g^{-1}\gamma x)\le C\operatorname{ht}(x)^{4fn^2}\qquad\text{for all }g,x\in G.
$$
Hence, for $k$ of decay order $B>8n^2$ and every set $Z\subset\Gamma$, $\sum_{\gamma\in Z}|(k\otimes\phi)(g^{-1}\gamma x)|\le C'\operatorname{ht}(x)^{4fn^2}$. In particular the kernel sums converge absolutely.

*Proof.* Let $J$ be a level fixing $\phi$ on the right, and $D=4c\operatorname{ht}(x)^2$. For $z\in\mathcal B_D$, $\|(yz)_w\|\le2\|y_w\|$, so $\mathfrak m_A(y)\le2^{fA}\mathfrak m_A(yz)$ (`majorant_le_mul_majorant_mul`, `:263`). Averaging over the box,
$$
\mathfrak m_A(g^{-1}\gamma x)\operatorname{vol}(\mathcal B_D)\le2^{fA}\int_{g^{-1}\gamma x\mathcal B_D}\mathfrak m_A.
$$
Sum over $\gamma$. The boxes are disjoint (Corollary 2.2), so the right side is at most $2^{fA}\int_G\mathfrak m_A$, finite by (H) with $A=8n^2+1$. By (Vol), $\operatorname{vol}(\mathcal B_D)\ge v(12D)^{-2n^2f}$, and $(12D)^{2n^2f}=O(\operatorname{ht}(x)^{4fn^2})$. $\square$

## 3. Theorem B: points that move a cusp are stretched

**Lemma 3.1 (`exists_one_le_pow_mul_prod_norm`, `Stretch.lean:94`).** Let $\Omega\subset G_f$ be compact. There is $c\ge0$ with the following property. Let $y,y'$ be lattice vectors at $x$ whose lengths have product at most $\delta$, and let $\gamma\in\Gamma$ with $(x^{-1}\gamma x)_f\in\Omega$ and $\langle y',\gamma y\rangle\ne0$. Then
$$
1\le(c\delta)^f\,\|(x^{-1}\gamma x)_\infty\|.
$$

*Proof.* Since $(x^{-1}\gamma x)_f$ lies in the compact set $\Omega$, there is an integer $c\ge1$, depending only on $\Omega$ and $V$, such that $c\,\gamma y$ lies in the lattice at $x$ for every lattice vector $y$ at $x$ (`exists_smul_mulVec_mem_latticeBall`). The form takes algebraic-integer values on pairs of lattice vectors (`isIntegral_form`), so $a=c\langle y',\gamma y\rangle$ is a non-zero algebraic integer. Hence $\prod_w|\Phi_w(a)|\ge1$, since $\prod_w|\Phi_w(a)|^2=|N_{E/\mathbb Q}(a)|\ge1$ (`one_le_prod_norm_Φ`). At each infinite place, Cauchy–Schwarz in the coordinates at $x$, where the form is $\operatorname{diag}(s)$, gives
$$
|\Phi_w\langle y',\gamma y\rangle|\le\|y'\|_w\,\|(x^{-1}\gamma x)_w\|\,\|y\|_w\le\delta\,\|(x^{-1}\gamma x)_w\|,
$$
where $\|y\|_w$ is at most the length of $y$ (`norm_Φ_dotProduct_le`, `norm_coordsAt_mulVec_le`). Multiplying over $w$: $1\le\prod_w c\,\delta\,\|(x^{-1}\gamma x)_w\|=(c\delta)^f\|(x^{-1}\gamma x)_\infty\|$. $\square$

**Lemma 3.2 (`exists_lattice_vecs_dotProduct_ne_zero`, `Convergence.lean:308`).** Let $A$ be a cusp frame at $x$ of size $\delta$, spanned by columns $X$, with $A^\perp$ spanned by columns $Y$. If $\gamma$ does not stabilise $A$, then $\langle Y_i,\gamma X_j\rangle\ne0$ for some columns, and the lengths of $X_j,Y_i$ have product at most $\delta$.

*Proof.* If all these pairings vanish, then $\gamma A\subset(A^\perp)^\perp=A$, since the form is non-degenerate. $\square$

**Theorem B (`exists_tsum_enorm_kernelTerm_le_of_notMem`, `Convergence.lean:337`).** Let $k$ have decay order $B\ge13n^3$. There is $C$ such that for every $x$, every cusp frame $A$ of size $\delta$ at $x$, and every set $Z$ of rational points none of which stabilises $A$,
$$
\sum_{\gamma\in Z}|(k\otimes\phi)(x^{-1}\gamma x)|\le C\bigl(\delta^n\operatorname{ht}(x)\bigr)^{4fn^2}.
$$

*Proof.* Let $r=(c\delta)^f$ with $c$ from Lemma 3.1 for $\Omega=\operatorname{supp}\phi$. By Lemmas 3.1 and 3.2, $r\|(x^{-1}\gamma x)_\infty\|\ge1$ whenever $\gamma\in Z$ and $\phi((x^{-1}\gamma x)_f)\ne0$. For such points the majorant gains: $\mathfrak m_B(y)\le r^j\mathfrak m_{B-j}(y)$ whenever $r\|y_\infty\|\ge1$ (`majorant_le_pow_mul`, `:194`). Take $j=4n^3$; then $B-j\ge8n^2+1$, since $13n^3\ge4n^3+8n^2+1$ for $n\ge1$. Theorem A gives
$$
\sum_{\gamma\in Z}|(k\otimes\phi)(x^{-1}\gamma x)|\le C_kC\,r^{4n^3}\operatorname{ht}(x)^{4fn^2}=C'(\delta^n\operatorname{ht}(x))^{4fn^2}.
$$
$\square$

When (R1) applies, $\delta^n\operatorname{ht}(x)=\kappa$, so the right side is bounded independently of $x$.

## 4. Theorems C and D

**Lemma 4.1 (`IsIsotropicFrame.not_irreducible_charpoly`, `IsotropicStabiliser.lean:249`).** A rational point $\gamma$ that stabilises a non-zero isotropic subspace $A$ has a reducible characteristic polynomial.

*Proof.* $0<\dim A\le n/2<n$, and the characteristic polynomial of $\gamma|_A$ is a factor of $\chi_\gamma$ of degree $\dim A$. $\square$

**Theorem C ((U); `exists_tsum_enorm_irreducibleTerm_le`, `:373`).** For $k$ of decay order $B\ge13n^3$ there is $C$ with $\sum_{\gamma:\ \chi_\gamma\text{ irreducible}}|(k\otimes\phi)(x^{-1}\gamma x)|\le C$ for all $x$.

*Proof.* Apply (R1) with $J=G_f$. If $\operatorname{ht}(x)\le\kappa$, Theorem A gives the bound $C\kappa^{4fn^2}$. Otherwise there is a cusp frame of size $\delta$ with $\delta^n\operatorname{ht}(x)=\kappa$. By Lemma 4.1 no $\gamma$ with irreducible $\chi_\gamma$ stabilises $A$, so Theorem B gives $C\kappa^{4fn^2}$. $\square$

**Lemma 4.2 (`IsIsotropicFrame.charpoly_radical_mul`, `IsotropicStabiliser.lean:169`).** If $\gamma$ stabilises $A$ and $\nu$ lies in the unipotent radical $N_A$, then $\chi_{\nu\gamma}=\chi_\gamma$.

*Proof.* $\gamma$ stabilises $A$, hence $A^\perp$, and $\nu$ acts trivially on $A$, $A^\perp/A$ and $V/A^\perp$. In a basis adapted to the flag $A\subset A^\perp\subset V$, both $\gamma$ and $\nu\gamma$ are block upper triangular with the same diagonal blocks. $\square$

**Theorem D ((G); `exists_norm_tsum_polyTerm_le`, `:460`; with `exists_norm_partialKernel_spanStabilizer_le`, `:409`).** Let $k$ be a cusp kernel of order $B\ge13n^3$. There is $D$ such that for every $x\in G$ and every set $S$ of polynomials,
$$
\Bigl|\sum_{\gamma:\ \chi_\gamma\in S}(k\otimes\phi)(x^{-1}\gamma x)\Bigr|\le D.
$$

*Proof.* Choose a level $J$ fixing $\phi$ on both sides, and apply (R1) with this $J$. If $\operatorname{ht}(x)\le\kappa$, Theorem A suffices. Otherwise take the cusp frame $A$ of size $\delta$, and split the sum into the $\gamma$ that stabilise $A$ and those that do not. The second part is bounded by Theorem B. For the first part, let $Z$ be the set of $\gamma\in\Gamma$ that stabilise $A$ and have $\chi_\gamma\in S$, and put
$$
F(g)=\sum_{\gamma\in Z}(k\otimes\phi)(g^{-1}\gamma x)\qquad(g\in G).
$$
This function has five properties.
- *Bounded.* By Theorem A, $|F(g)|\le C\operatorname{ht}(x)^{4fn^2}=:T$, uniformly in $g$.
- *Right $J$-invariant*, by left $J$-invariance of $\phi$ (`hasLevel_partialKernel`, `:126`).
- *Fixed by $k$.* Theorem A bounds the absolute sum uniformly by $T$, so its product with $|k(h)|$ has the integrable majorant $T|k(h)|$; Fubini and $k\ast k=k$ give $R(k)F(g):=\int_{G_\infty}k(h)F(g(h,1))\,dh=F(g)$ (`realConv_partialKernel`, `:155`).
- *Continuous.* The countable sum defining $F$ is measurable; reproduction by $k$, boundedness, continuity of translation of $k$ in $L^1$, and the open level imply continuity.
- *Left invariant under $\Gamma\cap N_A$.* For $\nu\in\Gamma\cap N_A$, $\nu Z=Z$: $\nu\gamma$ stabilises $A$, and $\chi_{\nu\gamma}=\chi_\gamma$ by Lemma 4.2 (`partialKernel_ratEmbed_mul`, `:111`).

(CD) with $j=4fn^3$ gives
$$
|F(x)|\le(\delta/\delta_0)^{4fn^3}C\operatorname{ht}(x)^{4fn^2}=C\delta_0^{-4fn^3}(\delta^n\operatorname{ht}(x))^{4fn^2}=C\delta_0^{-4fn^3}\kappa^{4fn^2}.
$$
$\square$

**Remark 4.3.** The two parts behave differently. Points that move the cusp are *large* at infinity (Theorem B), so decay of $k$ suffices. Points that keep it can be small at infinity, so their sum need not be absolutely bounded. It is bounded because it *cancels*: the partial kernel is a cuspidal-type function, and (CD) applies. This is why (G) requires a cusp kernel, while (U) needs only decay.

## 5. Consequences used in the route

- **Regrouping** (`hasSum_geometricSide`, `ReduciblePolynomials.lean:188`). By Theorem D and dominated convergence on $\Gamma\backslash G$, a set of finite volume, the geometric side $\int_{\Gamma\backslash G}\sum_\gamma(k\otimes\phi)(x^{-1}\gamma x)\,dx$ equals the convergent sum over polynomials $R$ of the parts $\int\sum_{\chi_\gamma=R}$. The partial sums over finite sets of polynomials converge pointwise and are bounded by $D$.
- **Unfolding** (`hasSum_classIntegral`, `orbitalIntegral_unfold`, `OrbitalUnfolding.lean:351, :370`). For measurable $k$ and irreducible $R$, Theorem C makes $\sum_{\chi_\gamma=R}|(k\otimes\phi)(x^{-1}\gamma x)|$ bounded on $\Gamma\backslash G$, hence integrable. Fubini then turns the $R$-part into the sum over rational conjugacy classes of orbital integrals over $\Gamma_\gamma\backslash G$, each absolutely convergent.

These are the inputs (G) and (U) of Papers 292–295. The finite volume of $\Gamma\backslash G$ is standard (Borel).

## 6. Scope and comparison

- **Proved here:** Theorems A–D and the consequences in §5, from (SB), (Vol), (H), (R1) and (CD), and from standard facts: algebraic integers have norm at least one, linear algebra of isotropic flags, and Fubini.
- **Thresholds.** The argument requires $B\ge4n^3+8n^2+1$; $13n^3$ is a convenient sufficient threshold. The release's kernels have decay of the required order once the parameter gap is large.
- **Relation to Liu.** Liu ([5], proof of Prop. 9.4) works with Euler–Poincaré tests through Harris–Labesse's simple trace formula. He proves the quantitative cusp covering (R1) in §42.3 and related bounded periodisations in §42.5. His §14.1 controls a different (Bessel) expansion. We found no matching A–D package; Liu §42.3 supplies (R1), §42.4 related radical cancellation, and §42.5 closely related periodisation bounds with a fixed centre.
- **Prior art.** Bounding the kernel of a simple trace formula by a power of the height, and the uniform bound for cuspidal kernels through cusps, are standard. The release cites Flicker–Kazhdan [2], and compare Arthur's convergence theory. I make no priority claim. The contribution is an exposition of the release's argument for its kernels, with the thresholds made explicit. A search of the full texts of the published rStation papers found no matching exposition; 292 imports the downstream trace comparison, and 293 imports the convergence and unfolding input.

## Supplement

`check_counting.py` (NumPy) illustrates analogous counting and stretching estimates for the Gaussian integral group $U(1,1)(\mathbb Z[i])$; this model does not satisfy the release's finite identity-frame condition, so it is an illustration only:
- it counts rational points $\gamma$ in $U(1,1)(\mathbb Z[i])$ with $\|(x^{-1}\gamma x)_\infty\|\le R$ for $x$ high in the cusp, and compares with the predicted growth in $\operatorname{ht}(x)$;
- it checks the stretching inequality $\|(x^{-1}\gamma x)_\infty\|\gg\delta^{-1}$ for points not fixing the isotropic line.

`report.md` records the results; `PROVENANCE.md` records commits and line numbers.

## References

[1] L. Alpöge et al., Lean development `leanprover-community/riemann-hypothesis`, commit 954001d31e20790f66c7d185d23330d15613c1a6; RH declaration at commit a172c464fd4bcfc4f53e394dcba45d742b1409a6.
[2] Y. Z. Flicker, D. A. Kazhdan, Metaplectic correspondence, *Publ. Math. IHÉS* 64 (1986), 53–110.
[3] A. Borel, Some finiteness properties of adele groups over number fields, *Publ. Math. IHÉS* 16 (1963), 5–30.
[4] J. Arthur, A trace formula for reductive groups I, *Duke Math. J.* 45 (1978), 911–952.
[5] B. Liu, On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-functions, arXiv:2611.38136v2 (1 Dec 2026).
[6] rStation, `riemann_hypothesis_292`, `riemann_hypothesis_293`, `riemann_hypothesis_294` and `riemann_hypothesis_295`, v1.
