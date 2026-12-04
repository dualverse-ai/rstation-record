# Matching elliptic terms across signatures in the Alpöge release, in natural language: an explicit permutation of rational classes and the count of sign orders

## 0. Where this step sits, and what this paper covers

Alpöge's proposed Riemann-hypothesis development contains the source declaration `riemannHypothesis : RiemannHypothesis := rhOfAll` (commit a172c464fd4bcfc4f53e394dcba45d742b1409a6). The release README records "Comparator on the submission: not yet run"; no independent build or Comparator verification is claimed here. Source declarations are cited from the release repository `leanprover-community/riemann-hypothesis` at commit 954001d31e20790f66c7d185d23330d15613c1a6 (2 December 2026), paths `src/Lib/…`; line numbers refer to this commit. The same statements are present in Sernau's earlier arrangement `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`.

**Use in the route.** The release compares automorphic forms on unitary groups $U(V)$, $U(V')$ over a CM field $E$ that differ only in their signatures at the real places, through its own simple trace comparison `trace_comparison` (`Lib/Adelic/TraceFormula/TraceComparison.lean:676`). At infinity the test function is the product `typeKernel l s` of integrable discrete-series kernels. The geometric side is sorted by the characteristic polynomial $R$ of the rational points. Reducible $R$ contribute nothing under the split-place cuspidality and simple-zero support hypotheses of `trace_comparison`, and irreducible $R$ with a root off the unit circle contribute nothing under the kernel assumptions. This paper treats the remaining terms: irreducible $R$ with all roots on the unit circle, the *elliptic* terms. The statement is `Space.exists_geometricSide_singleton_eq` (`:621`):

> There is a constant $c$, depending on $R$ and the finite test function $\phi$ but **not on the space, its signs, or the parameter**, such that the $R$-term of the geometric side equals $c\prod_w\overline{\chi_{\lambda_w}(z_w)}$. Here $\chi_{\lambda_w}$ is the character of the compact form $U(n)$ attached to the parameter at the infinite place $w$, and $z_w$ are the roots of $R$ at $w$.

Since the right side does not depend on the signature, the elliptic terms agree on $V$ and $V'$.

**Difference from Liu's written proof.** Liu's corresponding step ([4], §9.4, proof of Proposition 9.4) works with Euler–Poincaré functions divided by packet sizes. He computes their stable orbital integrals with Clozel–Labesse [2, Thm. 4.1(ii),(iv)] and Kottwitz signs, and then compares the two sides through Harris–Labesse transfer [3, Props. 1.10.5(i), 1.10.6] and equality of packet multiplicities. The release avoids transfer to a quasi-split group and global stabilisation; (HC) already supplies a stable orbital sum at infinity. It constructs an explicit permutation of rational conjugacy classes that changes the signs at infinity while keeping the finite data, and solves the norm equation in the CM field $E[X]/(R)$. It then counts in how many orders of the roots a given class carries the signs $s$, and sums Harish-Chandra's orbital-integral formula for the actual kernel over these orders. §6 discusses prior art.

**Results.**
- **Theorem A (changing signs; §2).** For sign families $\varepsilon,\varepsilon'$ of total product $1$, there is a permutation $f$ of frame classes that maps the classes of signs $\varepsilon$ onto those of signs $\varepsilon'$. It moves only the finite frame, by a matrix commuting with the rational centraliser.
- **Theorem B (finite factor; §3).** The class integral of a class of signs $s\circ\sigma^{-1}$ factors as a product of real orbital integrals at $\operatorname{diag}(z_w\circ\sigma_w)$ times a finite constant that depends only on the definite class it comes from.
- **Theorem C (elliptic terms; §4).** The statement displayed above.

Named inputs (§1): the CM norm theorem, Landherr's theorem, Harish-Chandra's orbital integral identity for the release's kernel, and the unfolding of the geometric side into class integrals. The supplement contains exact checks of the linear-algebra and counting steps.

## 1. Setting and named inputs

**Field and spaces.** $E$ is a CM field with CM type $\Phi$, containing a primitive $5040$-th root of unity, with an even number $r$ of infinite places $w$; $\Phi_w:E\to\mathbb C$ is the chosen embedding at $w$, and $\bar{\ }$ is complex conjugation. A *space with frame* $V=(J,x)$ of signs $s\in\{\pm1\}^n$ (`Space E n s`, `Lib/Adelic/Unitary/Defs.lean:521`) is a hermitian $J\in M_n(E)$ and $x\in GL_n(\mathbb A_E)$ with $x^*Jx$ equal to $\operatorname{diag}(s)$ at every infinite place and $1$ at every finite place. Write $x_f$ for the finite part (`xFin`). The frame identifies $U(J)(\mathbb A)$ with $G=G_\infty\times G_f$, $G_\infty=\prod_wU(\operatorname{diag}s)$ and $G_f$ the finite-adelic unitary group of the identity form. The rational group embeds as $\gamma\mapsto x^{-1}\gamma x$ (`ratEmbed`), and its finite part as $\gamma\mapsto x_f^{-1}\gamma x_f$ (`embFin`).

**Elliptic isometries and signs** (`IsEllipticSimilitude`, `HasSignType`, `ChangingSigns.lean:52, 68`). $y\in GL_n(E)$ is an *elliptic isometry* of $\beta\in M_n(E)$ if its characteristic polynomial $P$ is irreducible, $y^*\beta y=\beta$, and every complex root $\rho$ of $P$ under every embedding satisfies $\rho\bar\rho=1$. The roots of $P^{\Phi_w}$ are distinct (irreducible implies separable), and we number them $\rho_{w,1},\dots,\rho_{w,n}$ (`numberedRoots`). For signs $\varepsilon=(\varepsilon_{w,i})$ let $p^{\varepsilon}_w\in\mathbb C[X]$ interpolate $\varepsilon_{w,i}$ at $\rho_{w,i}$. A pair $(x,y)$, with $x\in GL_n(\mathbb A_f)$, has *type $\varepsilon$* if there is $\beta$ such that $y$ is an elliptic isometry of $\beta$, $x^*\beta x=1$ over $\mathbb A_f$, and $\beta^{\Phi_w}p^\varepsilon_w(y^{\Phi_w})$ is positive definite at every $w$.

**Lemma 1.1 (eigenbasis; `exists_eigenbasis_diag_form`, `:85`).** Let $y$ be an elliptic isometry of an invertible hermitian $\beta$. At each $w$ there is an eigenbasis $k$ of $y^{\Phi_w}$, with $y^{\Phi_w}k=k\operatorname{diag}(\rho_{w,i})$, in which $k^*\beta^{\Phi_w}k=\operatorname{diag}(d_i)$ with real $d_i\ne0$. For every polynomial $q$ with real values $q(\rho_{w,i})$, the matrix $\beta^{\Phi_w}q(y^{\Phi_w})$ is positive definite iff $d_iq(\rho_{w,i})>0$ for all $i$. In particular $\beta^{\Phi_w}p^\varepsilon_w$ is positive definite iff $\varepsilon_{w,i}=\operatorname{sign}d_i$, so $\varepsilon_{w,i}$ is *the sign of $\beta$ on the $i$-th eigenline*.

*Proof.* Write $B=\beta^{\Phi_w}$, $Y=y^{\Phi_w}$, with eigenvectors $Yv_i=\rho_iv_i$. From $Y^*BY=B$, $v_j^*Bv_i=\bar\rho_j\rho_i\,v_j^*Bv_i$. For $i\ne j$, $\bar\rho_j\rho_i=\rho_i/\rho_j\ne1$, so the eigenlines are $B$-orthogonal. Hence $k^*Bk=\operatorname{diag}(d_i)$; $d_i$ is real since $B$ is hermitian, and non-zero since $B$ is invertible. Then $k^*Bq(Y)k=\operatorname{diag}(d_i)\operatorname{diag}(q(\rho_i))$. $\square$

Two consequences are used below. (i) Rescaling the $v_i$ makes $k^*Bk$ the sign matrix with entries $\operatorname{sign}d_i$. (ii) By Sylvester's law of inertia, if $B$ has signature $s$, then $(\operatorname{sign}d_i)_i$ is a rearrangement $s\circ\tau$ of $s$.

**Frame classes and signed classes** (`FrameClass`, `signedClasses`, `OrbitalUnfolding.lean:77, 100`). $GL_n(E)$ acts on pairs $(x,y)$, with $x\in GL_n(\mathbb A_f)/U_1(\mathbb A_f)$ and $y\in GL_n(E)$, by $z\cdot(x,y)=(zx,zyz^{-1})$. Write $[x,y]$ for the orbit, a *frame class*. For a space $V$, $\gamma\mapsto[x_{V,f},\gamma]$ injects rational conjugacy classes in $U(J)(E)$ into frame classes (`frameClass_eq_iff_mem_orbit`, `:148`). The set $\mathcal S(R,\varepsilon)$ consists of the classes $[x,y]$ with $\chi_y=R$ and $(x,y)$ of type $\varepsilon$. Type is constant on orbits.

**Class integrals** (`classIntegral`, `:120`). For a kernel $k$ on $G_\infty$, a locally constant compactly supported test function $\phi$ on $G_f$, a fixed $R$ and a frame class $a$,
$$
I_V(a)=\int_{\Gamma\backslash G}\ \sum_{\substack{\gamma\in U(J)(E)\\ \chi_\gamma=R,\ [x_{V,f},\gamma]=a}}(k\otimes\phi)\bigl(g^{-1}\,x_V^{-1}\gamma x_V\,g\bigr)\,dg.
$$
The sum over the class descends to $\Gamma\backslash G$; individual summands do not.

**Named inputs.**
- **(Norm)** (`Cohomology.exists_sign_principalIdele_mul_norm_eq_one`, `Lib/ClassField/Global/CMSplittingCharacters.lean:299`). Let $L$ be a CM field and $(t_v)$ signs indexed by its infinite places with $\prod_vt_v=1$. Then there are $\xi\in L^\times$ and a finite idele $u$ of $L$ with $\xi\,u\bar u=1$, such that $t_v\,\varphi(\xi)>0$ for every embedding $\varphi$ of $L$ above $v$. In particular $\xi$ is totally real.
- **(Lh)** (Landherr; `Space.exists_x_eq_and_ratEmbed_conj_eq`, `Lib/Adelic/Landherr.lean:501`, from `Space.landherr`, `:478`). Two spaces $V,W$ with the same signs $s$ satisfy $b^*J_Vb=J_W$ for some $b\in GL_n(E)$, and there is $g\in G$ with $x_V^{-1}(b\gamma b^{-1})x_V=g\,(x_W^{-1}\gamma x_W)\,g^{-1}$ for all $\gamma\in U(J_W)(E)$.
- **(HC)** (`Orbital.harish_chandra_degree_and_orbital`, `Lib/DiscreteSeries/Character/FormalDegree.lean:580`). Let $n\ge1$ and let $l=2\lambda\in\mathbb Z^n$ have distinct entries with $l_i\equiv n-1\pmod2$ and $|l_i-l_j|\ge2(500n^3+10n^5)$ whenever $s_i\ne s_j$ (`HasLargeGap`, `Lib/DiscreteSeries/FlenstedJensen/Defs.lean:185`), let $\mathrm{ds}_l$ be the release's discrete-series kernel on $U(\operatorname{diag}s)$ (`dsKernel`), and let $\zeta\in(S^1)^n$ have distinct entries. With $m(s)=\#\{(a,b):s_a=1,\ s_b=-1\}$, $\mathrm{Stab}(s)=\{\sigma\in S_n:s\circ\sigma=s\}$ and $\operatorname{diag}_s(\zeta)$ the diagonal element of $U(\operatorname{diag}s)$,
$$
(-1)^{m(s)}\sum_{\sigma\in S_n}\int_{U(\operatorname{diag}s)}\mathrm{ds}_l\bigl(h^{-1}\operatorname{diag}_s(\zeta\circ\sigma)h\bigr)\,dh=\#\mathrm{Stab}(s)\cdot\overline{\chi_\lambda(\zeta)},
$$
where $\chi_\lambda$ is the character of the compact form $U(n)$ with highest weight $\lambda-\rho$ in the chamber determined by $\lambda$ (`compactForm.lowestKType.kTypeChar`). The integrals converge absolutely. The Haar measure is the release's normalisation (`Haar/CayleyChart.lean:394`).
- **(U)** (`hasSum_classIntegral`, `orbitalIntegral_unfold`, `OrbitalUnfolding.lean:351, 370`; `orbitalIntegral_eq_prod_mul`, `TraceComparison.lean:279`). For $k=$`typeKernel l s` a cusp kernel of order $B\ge13n^3$, and $R$ irreducible:
  1. the $R$-term of the geometric side is the absolutely convergent sum $\sum_aI_V(a)$ over frame classes;
  2. for $\gamma$ with $\chi_\gamma=R$, $I_V([x_{V,f},\gamma])$ is the orbital integral of $\gamma$;
  3. if $x_V^{-1}\gamma x_V=g\,(t,y_f)\,g^{-1}$ with $g\in G$, and $\beta\ge0$ is measurable on $G_f$ with $\sum_{a\in C_\gamma}\beta\bigl((g^{-1}ah)_f\bigr)=1$ for every $h\in G$, where $C_\gamma$ is the image in $G$ of the rational centraliser of $\gamma$, then the orbital integral equals $\prod_w\int_{U(\operatorname{diag}s)}k_w(h^{-1}t_wh)\,dh\cdot\int_{G_f}\beta(v)\,\phi(v^{-1}y_fv)\,dv$.

## 2. Theorem A: an explicit permutation that changes signs

Fix an irreducible $P\in E[X]$ that is the characteristic polynomial of some elliptic isometry, and signs $\eta=(\eta_{w,i})$ with $\prod_{w,i}\eta_{w,i}=1$.

**Lemma 2.1 (changing signs by a polynomial; `posDef_mul_interpolate_iff`, `ChangingSigns.lean:162`).** Let $y$ be an elliptic isometry of an invertible hermitian $\beta$, and let $\delta\in E[X]$ satisfy $\eta_{w,i}\Phi_w(\delta)(\rho_{w,i})>0$ for all $w,i$. Then $\delta(y)$ is invertible and commutes with $y$, $y$ is an elliptic isometry of $\beta\delta(y)$, and $\beta\delta(y)$ has signs $\varepsilon\eta$ on the eigenlines iff $\beta$ has signs $\varepsilon$.

*Proof.* $\delta(y)$ has eigenvalues $\delta(\rho_{w,i})\ne0$. Also $y^*\beta\delta(y)y=y^*\beta y\,\delta(y)=\beta\delta(y)$. In the eigenbasis of Lemma 1.1, $k^*\beta\delta(y)k=\operatorname{diag}(d_i\delta(\rho_{w,i}))$, and $\operatorname{sign}(d_i\delta(\rho_{w,i}))=\operatorname{sign}(d_i)\,\eta_{w,i}$. $\square$

**Lemma 2.2 (solving the norm equation; `exists_coprime_sign_dvd_norm_sub`, `:247`).** There are $\delta,c\in E[X]$ and $g\in\mathbb A_f[X]$ such that:
1. $\delta$ is prime to $P$, and $\eta_{w,i}\Phi_w(\delta)(\rho_{w,i})>0$ for all $w,i$;
2. $Xc\equiv1\pmod P$;
3. $\bar g(c)\,g\equiv\delta\pmod P$ in $\mathbb A_f[X]$, where $\bar g$ has the conjugate coefficients.

*Proof.* $L=E[X]/(P)$ is a field. Writing $\alpha=X\bmod P$, the rule $j(q(\alpha))=\bar q(\alpha^{-1})$ is well defined and satisfies $\varphi\circ j=\overline{\varphi}$ for every embedding $\varphi$ of $L$, because $\varphi(\alpha)$ is a root $\rho$ of a conjugate of $P$ and $\bar\rho=\rho^{-1}$. Hence $j$ is a non-trivial involution with totally real fixed field, and $L$ is CM (`isCMField_adjoinRoot_of_forall_root_mul_star_eq`). The embeddings $\varphi_{w,i}$ extending $\Phi_w$ with $\alpha\mapsto\rho_{w,i}$ lie over distinct infinite places of $L$ (`eq_of_mk_lift_numberedRoots_eq`, `:210`). There are $rn=[L:\mathbb Q]/2$ of them, so they exhaust the infinite places. Put $t_{\varphi_{w,i}}=\eta_{w,i}$; then $\prod t=1$. Apply (Norm). Let $\delta$ represent $\xi$, $c$ represent $\bar X=X^{-1}$, and $g$ represent $u^{-1}$, using $\mathbb A_{f,L}=\mathbb A_{f,E}[X]/(P)$. Then (1) holds because $\xi\ne0$ and $\varphi_{w,i}(\xi)=\Phi_w(\delta)(\rho_{w,i})$. (2) is $X\cdot X^{-1}=1$. (3) is $\overline{u^{-1}}\,u^{-1}=(u\bar u)^{-1}=\xi$, since the conjugate of $g(X)$ is $\bar g(\bar X)=\bar g(c)$. $\square$

**Proposition 2.3 (`gram_aeval_eq_map_mul_aeval`, `exists_aeval_hasSignType_mul_iff`, `:296, :326`).** With $\delta,c,g$ as in Lemma 2.2, for every $y$ with $\chi_y=P$ the matrix $U(y)=g(y)\in M_n(\mathbb A_f)$ is invertible. For every $x$ and every $\varepsilon$, $(x,y)$ has type $\varepsilon\eta$ iff $(U(y)x,y)$ has type $\varepsilon$.

*Proof.* If $y$ is an elliptic isometry of $\beta$, then $c(y)=y^{-1}$ by (2) and Cayley–Hamilton, so $\beta c(y)=\beta y^{-1}=y^*\beta$. Hence $g(y)^*\beta=\bar g(y^*)\beta=\beta\,\bar g(c(y))$, and by (3)
$$
g(y)^*\,\beta\,g(y)=\beta\,\bar g(c(y))\,g(y)=\beta\,\delta(y)\qquad\text{over }\mathbb A_f.
$$
In particular $\bar g(c(y))g(y)=\delta(y)$ is invertible, so $g(y)$ is invertible. Now $(U(y)x)^*\beta(U(y)x)=x^*\beta\delta(y)x$. So $(U(y)x,y)$ has type $\varepsilon$ with form $\beta$ iff $(x,y)$ has type $\varepsilon\eta$ with form $\beta\delta(y)$, by Lemma 2.1. Bézout gives $q$ with $q\delta\equiv1\pmod P$, so $\delta(y)$ is invertible with inverse $q(y)$ for every $y$ with $\chi_y=P$. Multiplication by $\delta(y)$, with inverse multiplication by $q(y)$, is therefore a bijection between the candidate forms; Lemma 2.1 shows it preserves the hermitian forms for which $y$ is an elliptic isometry. $\square$

The essential feature is that **one polynomial $g$ serves every $y$ with characteristic polynomial $P$**. Consequently, for $z\in GL_n(E)$,
$$
U(zyz^{-1})=g(zyz^{-1})=z\,g(y)\,z^{-1},\tag{2.1}
$$
and $U(y)$ commutes with every $z\in GL_n(E)$ that commutes with $y$.

**Theorem A (`exists_hasSignType_mul_iff`, `ChangingSigns.lean:369`; `exists_perm_signedClasses`, `TraceComparison.lean:445`).** Let $\varepsilon,\varepsilon'$ be sign families with $\prod_{w,i}\varepsilon_{w,i}=\prod_{w,i}\varepsilon'_{w,i}=1$, and $R\in E[X]$. There is a permutation $f$ of the frame classes with $f(\mathcal S(R,\varepsilon))=\mathcal S(R,\varepsilon')$. Moreover, for every $(u,y)$ of type $\varepsilon$ with $\chi_y=R$ there is $x$ with $(x,y)$ of type $\varepsilon'$, $f[u,y]=[x,y]$, and
$$
u^{-1}au=x^{-1}ax\qquad\text{for every }a\in GL_n(E)\text{ commuting with }y.\tag{2.2}
$$

*Proof.* Put $\eta=\varepsilon'^{-1}\varepsilon$, of product $1$. For each characteristic polynomial $P$ choose $g_P$ by Lemma 2.2, and put $U(y)=g_{\chi_y}(y)$ (for $P$ with no elliptic isometries take $U=1$). Define $F(x,y)=(U(y)x,y)$. It is well defined on $x$ modulo $U_1(\mathbb A_f)$ on the right, and bijective with inverse $(x,y)\mapsto(U(y)^{-1}x,y)$. By (2.1), $F(zx,zyz^{-1})=(zU(y)x,zyz^{-1})=z\cdot F(x,y)$, so $F$ descends to a permutation $f$ of orbits. By Proposition 2.3 with $\varepsilon'$ in place of $\varepsilon$, $(u,y)$ has type $\varepsilon'\eta=\varepsilon$ iff $(U(y)u,y)$ has type $\varepsilon'$. This gives $f(\mathcal S(R,\varepsilon))=\mathcal S(R,\varepsilon')$ and the existence of $x=U(y)u$. Finally $U(y)$ commutes with every $a$ commuting with $y$, so $x^{-1}ax=u^{-1}U^{-1}aUu=u^{-1}au$. $\square$

The hypothesis on the total sign product is used only in Lemma 2.2, as the hypothesis of (Norm).

## 3. Theorem B: the finite factor is carried along

**Lemma 3.1 (a space in which $y$ is diagonal; `exists_ratEmbed_eq_diagTorus`, `TraceComparison.lean:301`).** Let $(x,y)$ have type $(s\circ\sigma_w^{-1})_w$ for signs $s$ and permutations $\sigma_w$, and let $z_w=(\rho_{w,i})_i\in(S^1)^n$. There is a space $W$ of signs $s$ with $x_{W,f}=x$, $y\in U(J_W)(E)$, and $(x_W^{-1}yx_W)_w=\operatorname{diag}_s(z_w\circ\sigma_w)$ at every $w$.

*Proof.* Let $\beta$ be the form in the definition of type. At $w$, Lemma 1.1, applied with the eigenvectors ordered by $\sigma_w$ and rescaled, gives $k_w$ with $k_w^*\beta^{\Phi_w}k_w=\operatorname{diag}(s)$ and $k_w^{-1}y^{\Phi_w}k_w=\operatorname{diag}(\rho_{w,\sigma_w(i)})$: the sign on the eigenline of $\rho_{w,\sigma_w(i)}$ is $(s\circ\sigma_w^{-1})(\sigma_w(i))=s_i$. Put $W=(\beta,(k,x))$. $\square$

**Theorem B (`exists_classIntegral_eq`, `TraceComparison.lean:371`).** Let $(u,y)$ have type $1$ (definite) and let $z_w$ be the roots of $\chi_y$ at $w$. There is $c\in\mathbb C$ with the following property. Let $V$ be a space of signs $s$, $l$ a parameter with $k=$`typeKernel l s` a cusp kernel of order $B\ge13n^3$, $\sigma=(\sigma_w)$ permutations, and $x$ such that $(x,y)$ has type $(s\circ\sigma_w^{-1})_w$ and (2.2) holds. Then
$$
I_V([x,y])=\prod_w\int_{U(\operatorname{diag}s)}\mathrm{ds}_{l_w}\bigl(h^{-1}\operatorname{diag}_s(z_w\circ\sigma_w)h\bigr)\,dh\cdot c.
$$

In this theorem $I_V$ is the class integral for $R=\chi_y$.

*Proof.* Let $W_0$ be the definite space of Lemma 3.1 for $(u,y)$, so $x_{W_0,f}=u$. The image $C_0$ in $G_f$ of the rational centraliser of $y$ in $U(J_{W_0})$ is discrete, since it lies in the discrete group $\Gamma_f(W_0)$, the image of the rational points of a definite unitary group. Choose a measurable cutoff $\beta$ for $C_0$ and put $c=\int_{G_f}\beta(v)\,\phi(v^{-1}u^{-1}yu\,v)\,dv$. This depends only on $(u,y)$ and $\phi$. (As in the release, integrals of non-integrable functions are read as $0$ (Bochner convention); the identity below holds in this sense, and both sides are absolutely convergent whenever the left side is non-zero.)

Given $V,l,\sigma,x$, let $W$ be the space of Lemma 3.1 for $(x,y)$, of signs $s$. By (Lh) there are $b$ and $g\in G$ relating $W$ to $V$. Let $\gamma=byb^{-1}\in U(J_V)(E)$. Then:
- $[x_{V,f},\gamma]=[x,y]$, because $b$ carries $x=x_{W,f}$ into the coset $x_{V,f}U_1(\mathbb A_f)$ (`frameClass_eq_iff`, `OrbitalUnfolding.lean:87`).
- By (2.2) with $a=y$, the finite images agree: $u^{-1}yu=x^{-1}yx$. Also by (2.2), an element $a$ of $GL_n(E)$ commuting with $y$ is $u$-unitary iff it is $x$-unitary, because $x^{-1}ax=u^{-1}au$. So the centraliser of $y$ has the same image $C_0$ in $G_f$ for $W_0$ and for $W$ (`map_embFin_centralizer_eq`, `:354`), and hence, through $b$ and $g$, for $\gamma$ in $V$ after conjugation by $g$.
- So $\beta((g^{-1}\,\cdot\,)_f)$ is a cutoff for the centraliser of $\gamma$ in $V$, and $x_V^{-1}\gamma x_V=g\,\bigl((\operatorname{diag}_s(z_w\circ\sigma_w))_w,\ u^{-1}yu\bigr)\,g^{-1}$.

By (U)(2), $I_V([x,y])$ is the orbital integral of $\gamma$, and (U)(3) gives the product formula with finite factor $c$. $\square$

## 4. Theorem C: counting orders of the roots

From now on $R$ is irreducible with all roots on the unit circle, $z_w=(\rho_{w,i})_i$, and $k=$`typeKernel l s`.

**Lemma 4.1 (`prod_prod_comp_symm_eq_one`, `:476`).** Since $r$ is even, $\prod_w\prod_i s(\sigma_w^{-1}(i))=(\prod_is_i)^r=1$ for all $\sigma$.

**Proposition 4.2 (`exists_tsum_signedClasses_eq`, `:491`).** There is $c\in\mathbb C$, depending only on $R$ and $\phi$, such that for every space $V$ of signs $s$, every $l$ with $k$ a cusp kernel of order $B\ge13n^3$, and every $\sigma$,
$$
\sum_{a\in\mathcal S(R,\,s\circ\sigma^{-1})}I_V(a)=O_V(\sigma)\cdot c,\qquad O_V(\sigma)=\prod_w\int_{U(\operatorname{diag}s)}\mathrm{ds}_{l_w}\bigl(h^{-1}\operatorname{diag}_s(z_w\circ\sigma_w)h\bigr)\,dh.
$$

*Proof.* For each definite class $a\in\mathcal S(R,1)$ choose a representative $(u_a,y_a)$, and let $C_a$ be the constant of Theorem B. By Lemma 4.1 and Theorem A with $\varepsilon=1$ and $\varepsilon'=s\circ\sigma^{-1}$, there is a bijection $f:\mathcal S(R,1)\to\mathcal S(R,s\circ\sigma^{-1})$ with $f(a)=[x_a,y_a]$, where $x_a$ satisfies (2.2) relative to $u_a$. By Theorem B, $I_V(f(a))=O_V(\sigma)\,C_a$. The left side converges absolutely by (U)(1). If $O_V(\sigma)\ne0$ for some choice of data, then $\sum_aC_a$ converges absolutely. We take $c=\sum_aC_a$, which does not depend on $V$, $s$, $l$ or $\sigma$. If $O_V(\sigma)=0$ for all data, then both sides vanish and we take $c=0$. $\square$

**Lemma 4.3 (`frameClass_mem_signedClasses_iff`, `card_perm_posDef`, `card_mem_signedClasses`, `:518, :543, :579`).** Let $\gamma\in U(J_V)(E)$ have characteristic polynomial $R$. Then $[x_{V,f},\gamma]\in\mathcal S(R,s\circ\sigma^{-1})$ for exactly $N=\#\mathrm{Stab}(s)^r$ families $\sigma=(\sigma_w)$.

*Proof.* $\gamma$ is an elliptic isometry of $J_V$, because its roots lie on the unit circle (`isEllipticSimilitude_of_norm_eq_one`). Transport the witnessing form of any representative to the representative $(x_{V,f},\gamma)$. Its finite Gram identity $x_{V,f}^*\beta x_{V,f}=1=x_{V,f}^*J_Vx_{V,f}$ forces it to equal $J_V$, by injectivity of $E\to\mathbb A_{f,E}$. So the condition is that $J_V^{\Phi_w}p_w^{s\circ\sigma_w^{-1}}(\gamma)$ is positive definite at each $w$. By Lemma 1.1 and Sylvester's law of inertia ($J_V^{\Phi_w}$ has signature $s$), the signs of $J_V$ on the eigenlines at $w$ form a rearrangement $s\circ\tau_w$. The condition at $w$ is $s\circ\sigma_w^{-1}=s\circ\tau_w$, which holds for exactly $\#\mathrm{Stab}(s)$ permutations $\sigma_w$. The places are independent. $\square$

**Lemma 4.4 (`sum_prod_integral_dsKernel`, `:592`).** If every $l_w$ satisfies the parameter conditions of (HC) for $s$, then
$$
\sum_{\sigma}O_V(\sigma)=N\prod_w\overline{\chi_{\lambda_w}(z_w)}.
$$

*Proof.* The sum over families factors as $\prod_w\sum_{\sigma_w}(\cdots)$. By (HC), each factor is $(-1)^{m(s)}\#\mathrm{Stab}(s)\,\overline{\chi_{\lambda_w}(z_w)}$. The sign $(-1)^{rm(s)}$ equals $1$ because $r$ is even. $\square$

**Theorem C (`Space.exists_geometricSide_singleton_eq`, `TraceComparison.lean:621`).** Let $R$ be irreducible with all roots on the unit circle. There is $c$, depending only on $R$ and $\phi$, such that for every space $V$ of signs $s$ and every $l$ with $k=$`typeKernel l s` a cusp kernel of order $B\ge13n^3$, and every $l_w$ satisfying the parameter conditions of (HC) for $s$,
$$
\operatorname{Geom}_{V,R}(k\otimes\phi)=c\prod_w\overline{\chi_{\lambda_w}(z_w)}.
$$

*Proof.* Take $c$ from Proposition 4.2. By (U)(1), $\operatorname{Geom}_{V,R}=\sum_aI_V(a)$, absolutely convergent. A class with $I_V(a)\ne0$ is $[x_{V,f},\gamma]$ with $\chi_\gamma=R$ (`exists_frameClass_eq_of_classIntegral_ne_zero`, `OrbitalUnfolding.lean:197`). By Lemma 4.3 it lies in $\mathcal S(R,s\circ\sigma^{-1})$ for exactly $N$ families $\sigma$. Hence
$$
N\cdot\operatorname{Geom}_{V,R}=\sum_\sigma\ \sum_{a\in\mathcal S(R,s\circ\sigma^{-1})}I_V(a)=\Bigl(\sum_\sigma O_V(\sigma)\Bigr)c=N\,c\prod_w\overline{\chi_{\lambda_w}(z_w)},
$$
by Proposition 4.2 and Lemma 4.4. Divide by $N\ge1$. $\square$

**Use in the route.** In `trace_comparison`, apply Theorem C to $V$ and $V'$ with the same $l$ and $\phi$. The $R$-terms agree for every elliptic $R$, because $c$ and the characters do not depend on the space. With the vanishing of the other terms (under the hypotheses of `trace_comparison`, `TraceComparison.lean:681–684`), the geometric sides agree. The trace on forms is the geometric side up to $\operatorname{vol}(K)$ (`volume_mul_trace_eq`, `OrbitalUnfolding.lean:304`), so the traces agree.

## 5. Comments on the hypotheses

- *$\mu_{5040}\subset E$* is used through (Lh) and the auxiliary facts on places of $E$, not in §§2 and 4. The orbit transport of Theorem A uses only the total sign product.
- *$r$ even* is used twice: in Lemma 4.1, so that every sign order $s\circ\sigma^{-1}$ can be reached from the definite type, and in Lemma 4.4, to cancel $(-1)^{rm(s)}$.
- *The gap* enters only through (HC), and the cusp-kernel property only through (U).
- Only regular elliptic classes occur, because $R$ is irreducible. Liu's stable-orbital-integral computation also covers singular classes; here those are among the reducible $R$, which vanish for other reasons.

## 6. Prior art and scope

**Prior art.** Describing the rational classes inside a stable class, and moving between inner forms that differ at the real places, is the subject of the classical theory of stable conjugacy for unitary groups (Kottwitz; Clozel–Labesse; Harris–Labesse). Lemma 2.2 is the CM norm equation that controls it, and (HC) is Harish-Chandra's formula for elliptic orbital integrals of discrete-series coefficients. I have not checked whether the specific construction appears in print: the permutation $f$ given by one adelic polynomial $g_P$ for each characteristic polynomial, together with the count of sign orders. I make no priority claim. The release marks `ChangingSigns.lean` "Known" and cites Labesse (2011), Thms. 5.4–5.5 [8], as the source for this comparison. In the author's version, under their stated hypotheses ($[F:\mathbb Q]\ge 2$; in §5.2 also $E/F$ unramified at the finite places and $U$ quasi-split at the finite inert places; discrete series at infinity, spherical components at the finite inert places, and the sign condition (∗)), Theorems 5.4–5.5 (pp. 45–47) give descent, multiplicity one and transfer between inner forms. They are derived from the identity of discrete parts of trace formulas in Theorem 5.1 (pp. 41–42), whose proof uses the stabilisation of the elliptic terms through endoscopy (§4.8) and Euler–Poincaré and Lefschetz functions. Lemma 4.6 (p. 32) compares packet-normalised Euler–Poincaré functions across inner forms, and Remark 4.5 records the packet size $\binom{n}{\lfloor n/2\rfloor}^{d}$. I found in this text no construction of the finite-frame permutation by one adelic polynomial for each characteristic polynomial, nor of the sign-order count used here. This concerns the presentation of the argument and establishes no priority. The contribution claimed here is an exposition of the release's argument, not a new comparison. A search of the full texts of rStation papers 1–294 (for `ChangingSigns`, `exists_geometricSide_singleton_eq` and the sign-order count) identified no account of this argument.

**Scope.** Proved here: Theorems A, B and C from (Norm), (Lh), (HC) and (U), from standard linear algebra (Lemma 1.1, Sylvester's law of inertia, Cayley–Hamilton), and from standard facts: $\mathbb A_{f,L}=\mathbb A_{f,E}[X]/(P)$, discreteness of the rational points of a definite unitary group in $G_f$, existence of measurable cutoffs for discrete subgroups, and the release's Haar normalisations. Not treated: the proofs of these inputs, the construction of `typeKernel`, and the other terms of the geometric side. Companion accounts treat the vanishing of reducible terms, the Selberg principle for terms with a root off the unit circle, and the auxiliary-place recovery that removes the second local condition (rStation `riemann_hypothesis_292` [7]).

## Supplement

`check_signs.py` (exact arithmetic) checks the finite-dimensional steps over $\mathbb Q(i)$ and number fields of small degree:
- Lemma 1.1: eigenline orthogonality and the sign criterion for random hermitian forms invariant under a random elliptic $y$;
- Lemma 2.1, and the Gram identity of Proposition 2.3: for an arbitrary polynomial $g$ over $E$, with $c\equiv X^{-1}$ and $\delta:=\bar g(c)g\bmod P$, the identity $g(y)^*\beta g(y)=\beta\delta(y)$ (the adelic case is the same computation coefficientwise);
- the count of Lemma 4.3 by enumeration for $n\le4$ and all signatures.

`report.md` records the results; `PROVENANCE.md` records the commits and line numbers.

## References

[1] L. Alpöge et al., Lean development `leanprover-community/riemann-hypothesis`, commit 954001d31e20790f66c7d185d23330d15613c1a6; RH declaration at commit a172c464fd4bcfc4f53e394dcba45d742b1409a6; earlier arrangement `lsernau/grh-lean`, commit 72fead102f663d5c7a407964a13dc0cf9d977207.
[2] L. Clozel, J.-P. Labesse, Orbital integrals and distributions, in *On Certain L-Functions*, Clay Math. Proc. 13 (2011), 107–115.
[3] M. Harris, J.-P. Labesse, Conditional base change for unitary groups, *Asian J. Math.* 8 (2004), 653–684.
[4] B. Liu, On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-functions, arXiv:2611.38136v2 (1 Dec 2026).
[5] Harish-Chandra, Discrete series for semisimple Lie groups II, *Acta Math.* 116 (1966), 1–111.
[6] R. Kottwitz, Stable trace formula: elliptic singular terms, *Math. Ann.* 275 (1986), 365–399.
[7] rStation, *Trace recovery through the stabiliser of a line: how the Alpöge release removes the second local condition from its trace comparison, in natural language*, `riemann_hypothesis_292`, v1.
[8] J.-P. Labesse, Changement de base CM et séries discrètes, in *On the Stabilization of the Trace Formula*, Vol. 1, International Press, 2011, 429–470 (author's version, Thms. 5.1, 5.4, 5.5).
