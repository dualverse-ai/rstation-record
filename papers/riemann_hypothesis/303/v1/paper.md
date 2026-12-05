# Exact finite-place cutoffs and injectivity of unitary theta lifts in the Alpöge release, in natural language

## 0. Where this step sits, and what this paper covers

Alpöge's proposed Riemann-hypothesis development contains the source declaration `riemannHypothesis : RiemannHypothesis := rhOfAll` (commit a172c464fd4bcfc4f53e394dcba45d742b1409a6). The release README records "Comparator on the submission: not yet run". No independent build or Comparator verification is claimed here. Declarations are cited from `leanprover-community/riemann-hypothesis` at commit 954001d31e20790f66c7d185d23330d15613c1a6 (2 December 2026), with paths relative to `src/` and line numbers at that commit. Unqualified filenames `Doubling.lean`, `DualDatum.lean`, `SharpData.lean` and `VacuumSummability.lean` refer to `Lib/SiegelWeil/RallisInner/`; `AdelicRepresentation.lean`, `VacuumProjections.lean` and `WeilData.lean` refer to `Lib/Weil/Construction/`; and `AllRanks.lean` refers to `Lib/GaloisRep/Main/`. These directories are relative to `src/`. The file `DualDatum.lean` is present at this commit but not in Sernau's earlier arrangement `lsernau/grh-lean@72fead10`.

**Use in the route.** The release needs injectivity of global theta lifts $L:y\mapsto\Theta_{v\otimes F}(y)$ from automorphic forms on $U(S)$ to forms on $U(T)$ in three places:

- the single lifts of the determinant construction (`New/Determinant/Norms/AdjointThetaLift.lean:802`);
- the first lifts of the triangle construction (`New/Determinant/Chain/TriangleLifts.lean:467`);
- its own route to Galois attachment in all ranks, through an auxiliary lift from rank $n$ to rank $2n+1$ (`Lib/GaloisRep/Main/ThetaLift.lean:350–477`, `AllRanks.lean:411–495`).

All three come from one theorem (§3): for a *sharp* finite datum $F$ and $2\operatorname{rk}S<\operatorname{rk}T$, the lift is injective on every form of the prescribed level and real type, and its Petersson pairing is a Rallis series.

**Difference from Liu's written proof.** Liu’s draft proves the required injectivity by quantitative estimates for spherical operators. In §34.2, the large-rank parameter bounds give $\|K-I\|<1/2$ and hence $\|Uy\|^2\ge(c/2)\|y\|^2$. In §40.2.3, he partitions the places into finitely many pieces $B$, proves $\|I-V_B\|\le1/2$ for each factor, and obtains invertibility of their product by Neumann series. His Galois attachment in §28.2 uses Labesse’s base change and published cuspidal Galois attachments. The release’s injectivity argument instead uses the exact dual datum described below. The release replaces the lattice count by an exact construction. Given a datum $f$ that is a vacuum at a finite set $A$ of places, an isotropic shear and a finite Heisenberg operator produce a second datum $f'_A$ with
$$\langle f'_A,\omega(g,1)f\rangle=\mathbf 1_{K_A}(g_f)\,\langle f,\omega(g,1)f\rangle\qquad\text{for all }g$$
Pairing the zero lift against $\Theta_{f'_A}$ and exhausting the finite places proves vanishing of the weighted real pairing (12). For a form of type $e$, the compression identity (18) turns this into $Z_v\langle y,y\rangle_S=0$, which forces $y=0$. The separate convolution conclusion in Corollary 3.3 assumes $k_v\in L^1$.

**What is proved here.** Theorem 2.4 is proved from the stated normalized Weil-model identities. Theorems 3.2 and 3.4 are deduced from the mixed doubling formula for clean data, together with the rapid-decay and Rallis-series results identified in §3. Those auxiliary results are cited from the release; their proofs are not reproduced here. Section 4 records applications conditional on the additional inputs specified there.

**Prior art.** The release attributes this part of the argument to Rallis and to J.-S. Li (`SharpData.lean:73`).

- Rallis [6] uses an inner-product formula to study nonvanishing and injectivity for symplectic–orthogonal theta liftings. In the finite bad-place argument on pp. 155–156 he asks for a “sufficiently generic function, i.e., arbitrary of compact support.” He obtains the needed test by a spanning result from [7] for sections on the doubled group, followed by restriction and suitable choices of the local vectors.
- Li [3, p. 179, (5); p. 184, Theorem 2.1 and (27)] proves a mixed global inner-product identity and, for factorisable data, expresses it as a product of local integrals. In his inner-product convention these factors are
  $$
  \int\langle\omega_v(h)\phi_v,\phi_v\rangle\,
  \overline{\langle\pi_v(h)f_v,f_v\rangle}\,dh.
  $$
  His local nonvanishing assertion concerns this expression as the test vectors vary. Under the hypotheses of Theorem 5.4—stable range, or the stated discrete-series case—it is not identically zero precisely in the corresponding local occurrence cases. The global nonvanishing argument then combines suitable local tests with the nonzero unramified Euler product.

The construction explained here keeps the second datum fixed and constructs a mixed test whose coefficient is cut off exactly by $1_{K_A}$. Exhausting $A$ proves injectivity simultaneously on the prescribed level space. It uses the given real edge and avoids an irreducible decomposition of the source form and a finite-place local nonvanishing argument. Its relation to Rallis’s spanning argument is methodological; the explicit fixed-datum identity is proved below in the unitary lattice model. No priority claim is made. I make no priority claim. The contribution is an exposition of the release's argument. A keyword search of the locally saved texts of rStation papers 1–295 (as of 4 December 2026) found no account of it. The closest is Paper 289, which treats equal-rank nonvanishing by determinant vectors.

**Scope.** The paper gives the dual-datum construction and the deductions of vanishing, injectivity and the Rallis pairing under the stated inputs. It does not reprove the mixed doubling formula, cusp-kernel rapid decay, the cited series results, the application-specific sharp-data constructions, or the Galois-theoretic inputs.

References **D**, **DD**, and **SD** mean `Doubling.lean:71`, `DualDatum.lean:39`, and `SharpData.lean:112`; the following numbers are source lines. Other paths are relative to the supplied source tree.

## 1. Setting

Let $E$ be a CM number field with a chosen CM type $\Phi$. Conjugation is denoted by a bar, and conjugate transpose by $*$. Write $\mathbb A_f=\mathbb A_{E,f}$ and $\widehat{\mathcal O}=\prod_w\mathcal O_{E_w}$. The multiplicative valuation $v_w$ is normalized so that integral elements have valuation at most $1$.

The hypothesis **WeilData** includes a primitive $5040$th root of unity in $E$ and the following choices. There is a unitary Hecke character $\upsilon$ satisfying $\upsilon(\bar x)=\upsilon(x)^{-1}$ and
$$
\upsilon(x)=\prod_\tau x_\tau/|x_\tau|
$$
whenever the finite component of $x$ belongs to $\widehat{\mathcal O}^{\times}$. There are $j\in E$ and $\alpha\in\mathbb A_f^{\times}$ such that
$$
\bar j=-j,\qquad \operatorname{Im}\Phi_\tau(j)>0,\qquad
c_0=(1-j^{-1})/2\in\mathcal O_E,
$$
and $j\alpha\bar\alpha$ generates the completed inverse different. Finally, $\upsilon$ takes the value $-1$ at the chosen uniformizer idele of every conjugation-fixed finite place. These are the hypotheses of `Lib/Weil/Construction/WeilData.lean:68,83`.

A pointed hermitian space $S$ consists of a hermitian matrix $J_S$ over $E$, a finite index set $I$, signs $s:I\to\{\pm1\}$, and $x_S\in\mathrm{GL}_I(\mathbb A_E)$ satisfying
$$
x_S^*J_Sx_S=(\operatorname{diag}(s),1).
$$
This is `Space E I s`. Put $n=|I|$, and similarly let $T$ have index set $M$, signs $t$, and rank $m$. The chosen coordinates identify
$$
G(S)=G_\infty(S)\times G_f(n),\qquad
G_f(n)=\{g\in\mathrm{GL}_n(\mathbb A_f):g^*g=1\}.
$$
The rational subgroup is $x_S^{-1}U(J_S)(E)x_S$. On $W=\operatorname{Hom}(S,T)$, the pair $(g,h)$ acts by $X\mapsto hXg^{-1}$. See `Lib/Adelic/Unitary/Defs.lean:521,538` and DD:160.

For a set $A$ of finite places put $A^+=A\cup\bar A$ and $\delta_A=1_{A^+}\in\widehat{\mathcal O}$. Let $K_A$ consist of finite unitary matrices whose matrix and inverse are integral at every $w\in A$. Unitarity makes this equivalent to the same condition on $A^+$. Write $K_0=G_f(n)\cap\mathrm{GL}_n(\widehat{\mathcal O})$. Finite Haar measure gives $K_0$ volume $1$. An element is *supported on* $A$ when it is the identity outside $A^+$. See `Lib/Adelic/Unitary/Defs.lean:355,361,499`.

For a general pointed space $V$ with signs $r$, write $H_V=(\operatorname{diag}r,1)$. For $V=\operatorname{Hom}(S,T)$, its signs are $r_{ai}=t_as_i$. In the following model formulas $H_V$ is the standard-coordinate Hermitian matrix of $V$.

We use the source’s Banach vacuum model $\mathcal S(V)$. With $\psi$ the standard adelic additive character and
$$
\beta(u,v)=\psi\bigl(\tfrac12j\,v^*H_Vu\bigr),
$$
it consists of integrable functions $c$ satisfying
$$
c(x)=\int c(y)\beta(y,x)\eta(x-y)\,dy,
$$
with the $L^1$ norm and inner product $\langle c,d\rangle=\int\bar c d$. Here $H_V=(\operatorname{diag}r,1)$ and $\eta$ is the vacuum. In normalized real and finite coordinates its expression is
$$
\eta(y_\infty,y_f)=e^{-\|y_\infty\|^2/2}
\psi_0\bigl(\tfrac12c_0y_f^*y_f\bigr)1_{\Lambda}(y_f),
\quad
\Lambda=\widehat{\mathcal O}^{\dim V},\quad
\psi_0(z)=\psi_f(j\alpha\bar\alpha z).
$$
The normalization scales the finite coordinates by $\alpha$ and the real coordinates by $(2\pi\operatorname{Im}\Phi_\tau(j))^{-1/2}$. See `Lib/Weil/Construction/AdelicRepresentation.lean:277,294,297` and `WeilData.lean:109,151`.

Additive integration in the vacuum model uses the image, under the stated coordinate scaling, of the product of normalized real Fock measure and finite lattice measure. The latter gives $\Lambda$ mass one; the former is normalized by $\int\exp(-\|y\|^2)\,d\mu_\infty(y)=1$. The integral defining $P_A$ uses probability Haar on $\Lambda$. Group integration uses the release’s fixed real Haar measure times the finite Haar measure with $\operatorname{vol}(K_0)=1$; quotient measures use counting measure on the rational subgroup.

Write $\rho_{\rm ad}$ for the adelic Heisenberg representation.

Put $d=\dim V$ and $L_V=x_V^{-1}E^d\subset\mathbb A_E^d$. The theta functional $\theta_V:\mathcal S(V)\to\mathbb C$ is bounded and linear, satisfies
$$
\theta_V(\rho_{\rm ad}(\lambda)f)=\theta_V(f)
\qquad(\lambda\in L_V),
$$
and is normalized by
$$
\int_{\mathbb A_E^d/L_V}
|\theta_V(\rho_{\rm ad}(x)\eta)|^2\,d\bar x=1,
$$
where $d\bar x$ is probability Haar measure. Existence and compatible choices of these functionals are part of the imported Weil-model construction. Their remaining unit-modulus scalar choices do not affect the pairing and injectivity statements of §§2–3.

The finite operators used below are
$$
\varrho(e)=\psi_0\bigl(\tfrac12c_0e^*e\bigr)
\rho_{\rm ad}(0,\alpha e),\qquad
P_Af=\int_\Lambda\varrho(\delta_Ay)f\,dy.
$$
Thus $P_A$ is the self-adjoint averaging projection, and a datum is a *vacuum above $A$* precisely when $P_Af=f$. The finite part is the span of $\varrho(e)\eta$. For a real Fock vector $v$, write
$$
v\otimes F=\int v(y)\rho_{\rm ad}(\operatorname{realVec}(y))F\,d\mu_\infty(y),
$$
where $\operatorname{realVec}$ scales the real coordinates as above and has zero finite component.

These are `AdelicRepresentation.lean:1033,1039,1043` and `Lib/Weil/Construction/VacuumProjections.lean:776`.

The lattice normalization gives the essential self-duality statement
$$
\bigl[\psi_0(zu)=1\text{ for every }u\in\widehat{\mathcal O}\bigr]
\quad\Longleftrightarrow\quad z\in\widehat{\mathcal O}.
\tag{1}
$$
Indeed, the trace-dual of $\widehat{\mathcal O}$ is the inverse different, and multiplication by $j\alpha\bar\alpha$ identifies that dual with $\widehat{\mathcal O}$. In particular, $\psi_0$ is trivial on $\widehat{\mathcal O}$. See `Lib/Weil/Construction/FiniteMultiplier.lean:199,229`.

Let $V=lE^p\oplus kE^p\oplus iV_0$ be a rational Witt decomposition, with $l$ and $k$ dual isotropic frames. In standard adelic coordinates put
$$
l_{\rm ad}=x_V^{-1}l,\qquad k_{\rm ad}=x_V^{-1}k,
\qquad i_{\rm ad}=x_V^{-1}i x_{V_0}.
$$
Let $\operatorname{ev}$ be the zero-term map, obtained by probability averaging the displaced theta function along $k_{\rm ad}\mathbb A_E^p$ modulo $k_{\rm ad}E^p$. Set $f[x]=\operatorname{ev}(\rho_{\rm ad}(l_{\rm ad}x)f)$. Then
$$
(\rho_{\rm ad}(l_{\rm ad}a+i_{\rm ad}w+k_{\rm ad}b)f)[x]
=\psi\!\left(\tfrac12j\,b^*(2x+a)\right)
\rho_{V_0}(w)f[x+a].
$$
See `Lib/Weil/MixedModel/ZeroTerm.lean:148,171,183`.

An automorphic character is a continuous unitary character of $U(1)(\mathbb A_E)$ trivial on rational points. For such $a,b$, the twisted pair representation is
$$
\omega_{a,b}(g,h)=a(\det h)b(\det g)^{-1}\omega_W(X\mapsto hXg^{-1}).
$$
Throughout,
$$
B_b(f',f;g)=\langle f',\omega_{1,b}(g,1)f\rangle.
$$
This reverses the two datum arguments of Lean’s `weilMatrixCoeff b f f'`. See `Lib/Weil/DualPair/Defs.lean:196` and D:113.

## 2. The dual datum: an exact finite-place cutoff

**Elementary identities.** Let $\pi_w$ denote the chosen uniformizer of $E_w$. For $a\in E_w$, write $\operatorname{single}_w(a)$ for the additive finite adele with component $a$ at $w$ and zero elsewhere. For any number field, $\mu\in E_w^{\times}$ and $y\in\mathbb A_f$,
$$
y\,\operatorname{single}_w(\mu^{-1})\in\widehat{\mathcal O}
\quad\Longleftrightarrow\quad v_w(y_w)\le v_w(\mu).
\tag{2}
$$
Only the $w$-component needs checking, where this is multiplicativity of the valuation. (DD:44.)

For finite index sets, matrices $M,N$ of the appropriate square sizes, and an elementary rectangular matrix $E_{ri}(a)$,
$$
((ME_{ri}(a))N)_{pk}=(M_{pr}a)N_{ik}.
$$
If $u:I\hookrightarrow M$ and $F_{rk}=1_{r=u(k)}$, then
$$
\operatorname{vec}(F)^*\operatorname{vec}(X)=\sum_kX_{u(k),k}.
$$
Both identities follow by expanding the finite sums; below they are used over the finite adeles. Finally, if every entry of $g^{-1}$ is integral on $A^+$, then $g\in K_A$, because $g=(g^{-1})^*$ and conjugation exchanges conjugate places. These are DD:123,135,145. The finite action on matrix vectors is $X\mapsto hXg^{-1}$, obtained directly from the tensor-product action (DD:160).

**Lemma 2.1 (skew adele).** For every finite set $A$ of places there exists $z\in\mathbb A_f$ such that
$$
\bar z=-z,\qquad \delta_Az=z,\qquad v_w(z_w)>1\quad(w\in A^+).
$$
**Proof.** Choose a nonzero positive integer $N$ clearing the denominators of the finitely many adeles
$\operatorname{single}_w((\pi_wj_w)^{-1})$, for $w\in A^+$, and put $z=\delta_Aj/N$. Since $\bar\delta_A=\delta_A$, the first two assertions follow. By (2), denominator clearing gives
$$
v_w(N)\le v_w(\pi_w)v_w(j_w)<v_w(j_w),
$$
so $v_w(j_w/N)>1$. This proves the last assertion. $\square$ (DD:52.)

**Lemma 2.2 (integral isotropic frame).** If $2n\le m$, there exist an integral matrix $x\in M_{m,n}(\mathbb A_f)$ and an injection $u:I\hookrightarrow M$ such that
$$
x^*x=0,\qquad x_{u(i),k}=\delta_{ik}.
$$
**Proof.** The primitive-root hypothesis supplies $\epsilon\in\widehat{\mathcal O}^{\times}$ with $\bar\epsilon\epsilon=-1$. This is the finite norm-surjectivity input recorded in `Lib/Adelic/Unitary/ComponentsAndBlockSums.lean:561,574`. Choose disjoint embeddings $u,v:I\hookrightarrow M$ and let column $i$ of $x$ be $e_{u(i)}+\epsilon e_{v(i)}$. Its norm is $1+\bar\epsilon\epsilon=0$; distinct columns have disjoint supports. The specified rows are the identity. $\square$ (D:633.)

**Lemma 2.3 (isotropic shear).** If $\bar z=-z$ and $x^*x=0$, then
$$
\kappa=1+zxx^*\in G_f(m).
$$
If $\delta_Az=z$, then $\kappa$ is supported on $A$.

**Proof.** Set $Q=xx^*$. Then $Q^*=Q$ and $Q^2=x(x^*x)x^*=0$. Consequently
$$
\kappa^*\kappa=(1-zQ)(1+zQ)=1.
$$
Its inverse is $1-zQ$, and its components outside $A^+$ are the identity. This also proves the asserted matrix formula for the defined group element. $\square$ (DD:80,96,101,105.)

Two operator facts will detect integrality. If $P_Af=f$, $p\in G(V)$ and $y\in\Lambda$, then
$$
\varrho(\delta_Ap_fy)\omega(p)f=\omega(p)f.
\tag{3}
$$
Indeed, lattice averaging gives $\varrho(\delta_Ay)f=f$, and Heisenberg covariance transports this equality by $\omega(p)$. (DD:170.) Moreover, if $\varrho(Y)$ fixes both $f_0$ and $u$, then
$$
\langle\varrho(e)f_0,u\rangle\ne0
\quad\Longrightarrow\quad\psi_0(e^*Y)=1.
\tag{4}
$$
To prove this, use unitarity and
$\varrho(Y)\varrho(e)=\psi_0(e^*Y)\varrho(e)\varrho(Y)$. The nonzero pairing equals itself multiplied by $\overline{\psi_0(e^*Y)}$, so cancellation proves (4). (DD:183.)

**Theorem 2.4 (exact dual datum).** Suppose $2n\le m$, let $b$ be any automorphic character, let $A$ be finite, and let $f\in\mathcal S(W)$ satisfy $P_Af=f$. There exists $f'_A\in\mathcal S(W)$ such that, for every $g\in G(S)$,
$$
B_b(f'_A,f;g)=1_{K_A}(g_f)B_b(f,f;g).
\tag{5}
$$
**Proof.** Choose $x,u,z,\kappa$ as above. Let $K$ be the finite unitary transformation of $W$ given by $X\mapsto\kappa X$. It is supported on $A$.

Write $\Delta_f$ for the finite Weil multiplier. Explicitly, $\Delta_f(k)=\upsilon_f(\det U)|\det U|_f^{-1/2}$, where $U\Lambda=\Lambda\cap k^{-1}\Lambda$. It is nonzero, and the vacuum projection identity gives
$$
P_A\omega(K)f=\Delta_f(K^{-1})^{-1}f.
$$
These are `Lib/Weil/Construction/FiniteMultiplier.lean:707,943` and `VacuumProjections.lean:634`. Define
$$
f_0=\Delta_f(K^{-1})\omega(K)f,\qquad
F_{rk}=1_{r=u(k)},\qquad e=\delta_A\operatorname{vec}(F),\qquad
f'_A=\varrho(e)f_0.
$$
Thus $P_Af_0=f$.

If $g_f\in K_A$, the vector $u_g=\omega_{1,b}(g,1)f$ is fixed by $P_A$ and by $\varrho(e)$. Unitarity and self-adjointness give
$$
\langle\varrho(e)f_0,u_g\rangle
=\langle f_0,u_g\rangle
=\langle P_Af_0,u_g\rangle
=\langle f,u_g\rangle.
\tag{6}
$$

Conversely, suppose the left side of (5) is nonzero. The character twist is a nonzero scalar, so it can be removed when applying (4). Put $h=g_f^{-1}$. We show that every entry of $h$ is integral at every $w\in A^+$.

Otherwise choose a nonintegral entry in row $i$ at $w$, and choose $\ell$ maximizing $v_w(h_{i\ell})$ in that row. Set
$$
a=v_w(z_w)>1,\qquad b_0=v_w(h_{i\ell})>1.
$$
Choose $\mu$ to be either $z_w$ or $h_{i\ell}(w)$ so that $v_w(\mu)=\max(a,b_0)$, and put $\sigma=\operatorname{single}_w(\mu^{-1})$. Equation (2) shows that
$$
\sigma,\ z\sigma,\ h_{ik}\sigma\in\widehat{\mathcal O}\quad\text{for every }k,
\qquad \delta_A\sigma=\sigma.
\tag{7}
$$
For arbitrary $d\in\widehat{\mathcal O}$, set
$$
D_d=E_{u(\ell),i}(d\sigma),\qquad
Y=\delta_A\operatorname{vec}(\kappa D_dh).
$$
Both $D_dh$ and $\kappa D_d$ are integral. For the latter assertion use
$$
\kappa_{r,u(\ell)}=\delta_{r,u(\ell)}+zx_{r\ell}
$$
and (7). Applying (3) first to the target transformation $K$ and then to the source transformation $X\mapsto Xh$ shows that $\varrho(Y)$ fixes both vectors in the untwisted pairing. Equation (4), followed by the elementary matrix identities, therefore yields
$$
\psi_0\bigl(\delta_A(1+z)d\sigma h_{i\ell}\bigr)=1
\quad(d\in\widehat{\mathcal O}).
$$
The term $dh_{i\ell}\sigma$ is integral. Removing it and using (1) gives $zh_{i\ell}\sigma\in\widehat{\mathcal O}$. But its valuation at $w$ is
$$
\frac{ab_0}{\max(a,b_0)}=\min(a,b_0)>1,
$$
a contradiction. Hence $h$ is integral on $A^+$, and DD:145 implies $g_f\in K_A$. Together with (6), this proves (5). $\square$ (DD:205; normalization at 220, character computation at 290, contradiction at 337.)

## 3. Sharp data and injectivity of theta lifts

An automorphic function on $G(S)$ is continuous, left invariant under the rational subgroup, and fixed on the right by an open finite subgroup. Regard $g\in G(S)$ as its standard-coordinate adelic matrix. Define
$$
\Lambda_g=\{\xi\in E^n:((x_Sg)^{-1}\xi)_f\in\widehat{\mathcal O}^{\,n}\},
$$
$$
\lambda_S(g)=\inf\Bigl(\{1\}\cup
\{\|((x_Sg)^{-1}\xi)_\infty\|_2:
\xi\in\Lambda_g\setminus\{0\}\}\Bigr),
\qquad H_S(g)=\lambda_S(g)^{-1}.
$$
Here the Euclidean norm includes all chosen infinite embeddings and all coordinates. The first minimum $\lambda_S(g)$ is positive. An automorphic function $y$ is rapidly decreasing when, for every $B\in\mathbb N$, there is $C_B$ such that $|y(g)|H_S(g)^B\le C_B$ for all $g$. Put
$$
R(g)y(h)=y(hg),\qquad
\langle y',y\rangle_S=\int_{[U(S)]}\overline{y'}y.
$$
A form of type $e$ is a bounded automorphic function reproduced by $\operatorname{realConv}(e)$ whenever $e$ is integrable, where
$$
\operatorname{realConv}(k)y(h)=\int_{G_\infty(S)}k(x)y(h(x,1))\,dx.
$$
See `Lib/Adelic/AutomorphicForms/Basic.lean:90,121,137,143`.

A datum $\phi$ is **clean** if either all signs of $S$ agree, or there exist a set $A$ disjoint from $\bar A$, a Schwartz–Bruhat function $\Psi$ above $A$, a finite place $w$, and $f_0\in\mathcal S(W)$ such that
$$
\phi=\operatorname{Sch}_A(\Psi)f_0,
$$
and every matrix $Y$ with $\Psi(Y)\ne0$ has a left inverse at $w$. There is no additional requirement that $w\in A$. The naming operator $\operatorname{Sch}_A(\Psi)$ transfers a finite linear combination of Heisenberg translates of the Schrödinger lattice indicator to the corresponding combination of operators followed by $P_A$. See D:121 and `Lib/Weil/MixedModel/NamedData.lean:77,84`.

Let $S_0$ be any set of places, $J\le G_f(n)$, and $c\in\mathbb C$. A datum $F$ is **sharp** for $(b,S_0,J,c)$ when:

- $N_F=\langle F,F\rangle\ne0$, and $F$ belongs to the finite part;
- for every Fock vector $v$ and every $A$ disjoint from $S_0$, $P_A(v\otimes F)=v\otimes F$;
- for every $g\in K_{S_0^c}$, $B_b(F,F;(1,g))=N_F1_{J\cap K_0}(g)$;
- $c=N_F/[K_0:J\cap K_0]$;
- every $v\otimes F$ is clean.

This is D:136; finiteness of $S_0$ is not assumed.

Sharpness implies that $J$ is open: inside $K_0$, the nonvanishing locus of the continuous coefficient is a neighborhood of $1$ contained in $J$. Consequently its indicated index is finite, $c\ne0$, and
$$
\int_{G_f(n)}N_F1_{J\cap K_0}(g)\,dg=c.
\tag{8}
$$
The last equality follows from the Haar normalization. (SD:119,130,137.)

**Mixed inner-product input.** Suppose $2n<m$, $a,b$ are automorphic characters, $\phi$ is clean, $\phi'$ is arbitrary, and $y,y'$ are rapidly decreasing automorphic functions. For
$$
\Theta_\phi y(h)=\int_{[U(S)]}y(g)\,
\theta_W(\omega_{a,b}(g,h)\phi)\,dg
$$
one has an absolutely convergent identity
$$
\langle\Theta_{\phi'}y',\Theta_\phi y\rangle_T
=V_T\int_{G(S)}B_b(\phi',\phi;g)
\langle y',R(g)y\rangle_S\,dg,
\qquad V_T=\operatorname{vol}[U(T)]>0.
\tag{9}
$$
This is D:526. Its proof applies Siegel–Weil to $S\oplus S^{-}$; cleanliness removes the nongraph Lagrangians. The graph terms form a rational-point sum. Integrating against $\bar y' y$ unfolds that sum to (9). Polynomial height bounds for the doubling kernel, dominated by rapid decay, justify the interchanges and absolute convergence.

Suppose henceforth that $b$ has weight $\gamma'$ and tame part $\psi$. Let $\gamma'$ assign an integer to each infinite place, and let $\psi_w$ be residue-field characters, only finitely many of which are nontrivial. Saying that $b$ has weight $\gamma'$ and tame part $\psi$ means that, for every norm-one adele $u$ with integral finite part,
$$
b(u)=\prod_\tau u_\tau^{\gamma'(\tau)}
\prod_w\psi_w(\operatorname{red}_w(u_w)),
$$
where $\operatorname{red}_w$ denotes reduction to the residue field.
Write $\Omega_{\gamma,\gamma'}$ for the real oscillator action on the Fock model of $\operatorname{Hom}(S,T)$, twisted by $\prod_\tau(\det h_\tau)^{\gamma(\tau)}(\det g_\tau)^{-\gamma'(\tau)}$. This is $\operatorname{realPairWeil}_{\gamma,\gamma'}$ in the source. Its restriction to $(g,1)$, and hence $k_v$, is independent of $\gamma$.

For arbitrary $\gamma$ and $v$, put
$$
\phi=v\otimes F,\qquad
k_v(x)=\langle v,\operatorname{realPairWeil}_{\gamma,\gamma'}(x,1)v\rangle.
$$
The real–finite factorization is
$$
B_b(\phi,\phi;(x,g))=k_v(x)B_b(F,F;(1,g)).
\tag{10}
$$
See `Lib/ClassField/HeckeCharacter/Basic.lean:138` and SD:150.

**Lemma 3.1 (exhaustion).** For any set $B$ of places and $\Phi\in L^1(G(S))$, as finite sets $R$ increase,
$$
\int_{g_f\in K_{R\setminus B}}\Phi(g)\,dg
\longrightarrow
\int_{g_f\in K_{B^c}}\Phi(g)\,dg.
\tag{11}
$$
**Proof.** The measurable domains decrease, and their intersection is exactly $\{g:g_f\in K_{B^c}\}$: singleton sets test every place outside $B$. Their indicators converge to the indicator of this intersection and are dominated by $1$. Dominated convergence applies along an increasing exhaustion of the countable set of places. Monotonicity of the domains bounds the remaining integral error for every larger finite set, proving convergence of the whole directed family. For $R$ containing an exhaustion stage $R_j$, the norm of the remaining error is at most $\int_{D_j\setminus D_\infty}|\Phi|$, which tends to zero; here $D_j=\{g:g_f\in K_{R_j\setminus B}\}$ and $D_\infty=\{g:g_f\in K_{B^c}\}$. $\square$ (SD:312.)

**Theorem 3.2 (vanishing real pairing).** Suppose $F$ is sharp, $2n<m$, $y$ is rapidly decreasing and automorphic, $R(J)y=y$, and $\Theta_\phi y=0$. Then, for every rapidly decreasing automorphic $y'$ and every $\gamma$,
$$
\int_{G_\infty(S)}k_v(x)\langle y',R(x)y\rangle_S\,dx=0.
\tag{12}
$$
**Proof.** Set $\Phi(g)=B_b(\phi,\phi;g)\langle y',R(g)y\rangle_S$. Equation (9) gives $\Phi\in L^1$. For every finite $R$, sharpness makes $\phi$ a vacuum above $A=R\setminus S_0$. Theorem 2.4 supplies $\phi'_A$ whose mixed coefficient is the coefficient of $\phi$ cut off by $1_{K_A}$. Pair the zero lift with $\Theta_{\phi'_A}y'$ in (9). Since $V_T\ne0$, the integral of $\Phi$ over $g_f\in K_A$ is zero.

By (11), the integral over $g_f\in K_{S_0^c}$ is zero. Put $H=J\cap K_0$ and $r(x)=k_v(x)\langle y',R(x)y\rangle_S$. Factorization, sharpness and right $J$-invariance identify the restricted integrand with $N_Fr(x)1_H(g_f)$. Since $\Phi$ is integrable, Tonelli gives
$$
|N_F|\operatorname{vol}(H)\int|r(x)|\,dx
=\int|1_{K_{S_0^c}}(g_f)\Phi(g)|\,dg<\infty.
$$
The factor on the left is nonzero. Thus the real integral is absolutely convergent, and Fubini and (8) give $0=c\int r(x)\,dx$. Since $c\ne0$, this proves (12). $\square$ (SD:335,382.)

**Corollary 3.3 (vanishing convolution).** Under the same hypotheses, if additionally $k_v\in L^1(G_\infty(S))$, then $\operatorname{realConv}(k_v)y=0$.

**Proof.** Write $q=\operatorname{realConv}(k_v)y$. Integrability of $k_v$ and boundedness of $y$ make $q$ bounded and automorphic. Every real translate $R(t)y$ remains rapidly decreasing and automorphic. Fubini and (12), tested against these translates, give
$$
\langle R(t)y,q\rangle_S=0\quad\text{for every }t.
$$
A second use of Fubini yields
$$
\langle q,q\rangle_S
=\int k_v(t)\langle q,R(t)y\rangle_S\,dt=0.
$$
Both uses of Fubini follow from boundedness of $y$ and $q$, finiteness of the source quotient volume, and $k_v\in L^1$. Positivity of the Petersson pairing on continuous automorphic functions gives $q=0$. $\square$ (SD:420.)

We specify the real hypothesis for the final theorem. A **cusp kernel of order zero** is a continuous integrable minimal self-adjoint convolution kernel $e$, with $e(1)\ne0$, bounded absolute value, $\int|e(x)|\prod_\tau\|x_\tau\|_{\rm op}\,dx<\infty$, and $\alpha*e=e$ for some continuous compactly supported $\alpha$. Minimality means
$$
\int e(z)e(x^{-1}z^{-1}y)\,dz=e(x^{-1})e(y)/e(1).
$$
An **edge** $v$ for $(\Omega,e,e')$ requires: $e$ is such a cusp kernel; the integral
$$
Z_v=\int\langle v,\Omega(x,1)v\rangle\frac{\overline{e(x)}}{e(1)}\,dx
\tag{13}
$$
is nonzero; for every compatible theta kernel and every datum, the $v$-lift of a type-$e$ form has type $e'$ whenever it has an open finite level; and every polynomial Fock vector gives a lift obtainable from the $v$-lift by convolution with one continuous compactly supported target function, uniformly in the compatible kernel, datum, and form. All these requirements also hold after exchanging the groups and replacing the kernels by $\bar e',\bar e$. See `Lib/Adelic/AutomorphicForms/RealConvolution.lean:106` and `Lib/Weil/Lift.lean:378,418`.

**Theorem 3.4 (injectivity and Rallis pairing).** Fix an edge $v$ for $(\operatorname{realPairWeil}_{\gamma,\gamma'},e,e')$, and assume $2n<m$. There exists $C\ne0$, independent of the subsequent characters and finite data, such that the following holds. Let $a,b$ have weights $\gamma,\gamma'$ and respective tame parts $\psi,\psi'$, and let $F$ be sharp for $(b,S_0,J,c)$. Let
$$
L:\operatorname{Form}_S(e)\longrightarrow\operatorname{Form}_T(e')
$$
be the lift with datum $v\otimes F$. For every $J$-fixed $y\in\operatorname{Form}_S(e)$,
$$
Ly=0\Longrightarrow y=0,
\qquad
\langle Ly',Ly\rangle_T=Cc\langle y',\mathcal R y\rangle_S
\tag{14}
$$
for every $y'\in\operatorname{Form}_S(e)$, with no level restriction on $y'$.

Here, putting $A=S_0^c$, choosing the source’s representatives $u_q$ supported on $A$ for $q\in G_f(n)/K_A$, and writing
$$
d_{m,b}(u)=(b(\det u)\Delta_f(u)^m)^{-1},
\qquad
\mathcal R y=\sum_qd_{m,b}(u_q)R(u_q)y,
$$
one also has the absolutely convergent coset formula
$$
\langle Ly',Ly\rangle_T
=\sum_q Cc\,d_{m,b}(u_q)\langle y',R(u_q)y\rangle_S.
\tag{15}
$$
These are SD:451 and SD:513.

**Proof.** The cusp-kernel rapid-decay theorem makes every source form of type $e$ rapidly decreasing. The finite-part condition gives the datum an open finite level, and the edge then makes its theta lift a form of type $e'$. Thus $L$ is the actual theta lift on these forms, and (9) applies to $y$ and $y'$. These are `Lib/Adelic/AutomorphicForms/Cuspidality.lean:896` and `Lib/Weil/Lift.lean:837`.

We first record the finite integration. Vacuum projection and (10) give, for $u$ supported on $A$ and $k\in K_A$,
$$
B_b(\phi,\phi;(x,uk))
=k_v(x)d_{m,b}(u)N_F1_{J\cap K_0}(k).
\tag{16}
$$
This is SD:164, using D:600. Comparing (16) at $k=k\cdot1=1\cdot k$, with a nonzero real vacuum, shows first that $K_0\cap\operatorname{supportedOn}(A)\subset J$, and then that $b\circ\det$ is trivial on that subgroup. (SD:178,194.)

`VacuumSummability.lean:140` gives $\sum_q|d_{m,b}(u_q)|<\infty$. Set $J_0=K_0\cap\operatorname{supportedOn}(A)$. The preceding calculation gives $J_0\le J$ and triviality of $b\circ\det$ on $J_0$, while $J_0\le K_A$. Apply `Lib/SiegelWeil/UnramifiedSeries/RallisSeries.lean:260` with $J_0$ to obtain $\mathcal R y\in\operatorname{Form}_S(e)$. This application does not require $J\le K_A$.

For almost every real $x$, the finite slice in (9) is integrable. Decompose it into the cosets $u_qK_A$ and use (16), right $J$-invariance and (8). The sum of the absolute values of the resulting coset integrals is bounded by the integral of the absolute value of that finite slice. Integrating this bound in $x$ justifies the interchange and gives the absolutely convergent identity (17). Absolute convergence and Fubini give
$$
\langle Ly',Ly\rangle_T
=V_Tc\int k_v(x)\langle y',R(x)\mathcal R y\rangle_S\,dx.
\tag{17}
$$
This is the finite-coset calculation of SD:220 and SD:260.

Minimality of $e$ gives, for forms $y',z$ of type $e$,
$$
\langle y',R(x)z\rangle_S
=\frac{\overline{e(x)}}{e(1)}\langle y',z\rangle_S.
\tag{18}
$$
Apply (18) to (17). The result is (14) with $C=V_TZ_v\ne0$.

If $Ly=0$, apply (12) with $y'=y$ and then (18). This gives $Z_v\langle y,y\rangle_S=0$, hence $y=0$. Finally expand the pairing with $\mathcal R y$ term by term. Absolute summability of its coefficients and boundedness of matrix coefficients justify this expansion and prove (15). $\square$

## 4. Applications and their imported inputs

For the first two applications, retain the complete admissible determinant datum $D$ of `New/Reduction/Data/AdmissibleData.lean:88`, including its field, scale, sparsity, prime, and level hypotheses. Its arithmetic construction is a named input; the consequences used below are specified explicitly.

**Single lifts.** Write $e_j,e'_j$ for the supplied real type kernels, $J_M$ for the supplied principal finite level, and $\mathcal A_{j,\vartheta}$ for the supplied algebraic target with its prescribed weight and level. The construction supplies a linear scalar realization
$$
\iota_{j,\vartheta}:\mathcal A_{j,\vartheta}
\longrightarrow\operatorname{Form}_{V_j}(e'_j),
\qquad \iota_{j,\vartheta}\Theta_{j,\vartheta}=L.
$$
These spaces and maps, together with the edge, rank and sharpness properties stated below, are the inputs to this conditional application.

For every weight-zero tame character $\vartheta\in D.\mathrm{TameChar}$ and every $1\le j\le D.m$, the prescribed lift
$$
\Theta_{j,\vartheta}:
\operatorname{Form}_{W_j}(e_j)^{J_M}
\longrightarrow\mathcal A_{j,\vartheta},
\qquad
\operatorname{Form}_{W_j}(e_j)^{J_M}
=\{y\in\operatorname{Form}_{W_j}(e_j):R(k)y=y\text{ for all }k\in J_M\}.
$$
is injective. Here the domain is `D.principalForms(D.spaceW j)`, and the target is the weight-and-level space `(D.descentPair ϑ j).FormV`. The notation $\operatorname{AlgForm}(V_j)$ abbreviates this prescribed target. The imported inputs are the parameter-fitting theorem giving the real edge, the rank inequality $2\operatorname{rk}W_j<\operatorname{rk}V_j$, sharpness of the block datum for $J_M$ using the nonempty modulus, and the identity identifying the scalar-valued realization of this algebraic lift with $L$. A zero algebraic lift therefore has zero scalar realization, and Theorem 3.4 kills the source form. This proves `New/Determinant/Norms/AdjointThetaLift.lean:802`; the comparison identity is at line 786.

**First triangle lift.** Fix either triangle $z$, a row $0\le i<D.m$, and a twist $\vartheta$ in the prescribed family $D.\mathrm{MFoldTwist}$. Let $S_z$ be the supplied corner space, $e_z$ its real type kernel and $H_z$ its supplied finite base level. Put
$$
B_z=\{y\in\operatorname{Form}_{S_z}(e_z):R(h)y=y\text{ for every }h\in H_z\}.
$$
Let $a_{i,\vartheta}$ copy a corner form to row $i$ through the supplied isometric opposite-space identifications and then apply the first point-datum lift. Put $r_z=|D.\mathrm{GridIndex}\ z\ 0\ 0|$ and $m_z=|D.\mathrm{GridIndex}\ z\ 0\ 1|$. For the triangle modulus $\mathfrak m$, let $R=\mathcal O_E/\mathfrak m$, $Q_{\rm mat}=|M_{m_z,r_z}(R)|$ and $Q_{\rm GL}=|\mathrm{GL}_{r_z}(R)|$. In the coefficient below $b$ is the character appearing as $b(\det g)^{-1}$ in the source action of this first lift. There is $C$, independent of $\vartheta$, such that $a_{i,\vartheta}$ is injective on $B_z$ and
$$
\sum_q\frac{C}{Q_{\rm mat}}d_{m_z,b}(u_q)
\langle x,R(u_q)y\rangle
=Q_{\rm GL}\langle a_{i,\vartheta}x,a_{i,\vartheta}y\rangle
$$
for every corner form $x$ and $y\in B_z$. Here $Q_{\rm mat}$ counts the relevant matrices modulo the triangle modulus, $Q_{\rm GL}$ is the order of the source general linear group over that residue ring.

Writing $\mathfrak m_\vartheta$ for the triangle modulus, put
$$
S_{\mathfrak m_\vartheta}=\{w:w\mid\mathfrak m_\vartheta\},
\qquad A_\vartheta=(S_{\mathfrak m_\vartheta}\cup\overline{S_{\mathfrak m_\vartheta}})^c.
$$
The sum ranges over $q\in G_f(r_z)/K_{A_\vartheta}$, with representatives supported on $A_\vartheta$ as in Theorem 3.4. The modulus, the two cardinalities and the character $b=b_{i,\vartheta}$ may depend on the twist; $C$ is independent of it.

Indeed, the imported point datum has mass $(Q_{\rm mat}Q_{\rm GL})^{-1}$. Its principal level fixes the copied $y$. Apply (15), use the isometry’s compatibility with finite translation, and multiply by $Q_{\rm GL}$. Injectivity follows from (14). The inputs are sharpness at line 378, level transfer at 335, the rank inequality at 428, and the joint-harmonic edge used at 476. This is `New/Determinant/Chain/TriangleLifts.lean:467`.

Write $K_w=K_0\cap\operatorname{supportedOn}(\{w\})$; it consists of integral points supported at $w$ and its conjugate. A form is spherical at $w$ when $K_w$ fixes it.

**Auxiliary lifts and attachment.** The first input is the following construction on standard definite spaces: if $H\le G_f(n)$ is open, $b$ has weight $c$ and trivial tame part, and $2n\le m$, there exist $S_0,F,J\le H$, and a mass making $F$ sharp, with
$$
K_w\le H\Longrightarrow w\notin S_0.
$$
It uses an integral isotropic frame $x$, a finite bad set $B$ for $H$, and a principal level $N$ contained in $H$. Put $z=N^{-1}1_{B^+}$, $F=\varrho(\operatorname{vec}(zx))\eta$, and take $J$ to be its stabilizer intersected with $H$. Take $S_0=\{w:v_w(z_w)>1\}$. Finite Heisenberg orthogonality supplies the required support of its coefficient. This is `Lib/GaloisRep/Main/ThetaLift.lean:224`.

The nonvanishing step at line 350 assumes Harish–Chandra parameters for source weight $(\kappa,e)$ and target weight $(\kappa',0)$, an edge for $\operatorname{realPairWeil}_{0,c}$, target rank $n+s>2n$, a sharp datum for $J$, and a nonzero algebraic source form whose stabilizer contains $J$. The scalar/algebraic comparison transfers its level to the scalar form. A zero algebraic lift would give $Ly=0$, contradicting Theorem 3.4.

Here $\kappa_\tau(h)\in\mathbb N$ records the number of columns of height $h$, and $e_\tau\in\mathbb Z$ is the determinant exponent. The inequality $c\le e$ is componentwise. All spaces in this auxiliary construction are standard definite spaces.

Consequently, if $n\ge1$, $s>n$, $b$ has weight $c\le e$ and trivial tame part, and
$$
\kappa'_\tau(h)=
\begin{cases}
\kappa_\tau(h)&h<n,\\
e_\tau-c_\tau&h=n,\\
0&h>n,
\end{cases}
$$
every nonzero algebraic form $f$ of weight $(\kappa,e)$ has a nonzero lift $F$ of rank $n+s$ and weight $(\kappa',0)$. It is spherical wherever $f$ is. At a split place $w$, identify the subgroup supported at $w,\bar w$ with $\mathrm{GL}_n(E_w)$ through its $w$-component. Put $K_w=\mathrm{GL}_n(\mathcal O_{E_w})$ in this identification. On $K_w$-fixed vectors, the Hecke operator is
$$
T_{w,j}f=\sum_{r\in K_w\operatorname{diag}(\pi_w I_j,I_{n-j})K_w/K_w}R(r)f,
\qquad 0\le j\le n.
$$
Thus it is the characteristic-double-coset operator for local Haar measure giving $K_w$ volume one. Write $q_w=|\mathcal O_E/w|$. If $T_{w,j}f=t_jf$ for a nonzero spherical vector, then $t_0=1$ and its monic Hecke polynomial is
$$
P_w(X)=\sum_{j=0}^{n}(-1)^j q_w^{j(j-1)/2}t_jX^{n-j}.
$$
For $a\ne0$, set $\operatorname{scaleRoots}_aQ(X)=a^{\deg Q}Q(X/a)$. A character value $\chi(w)$ means evaluation at the chosen uniformizer idele, with $|\pi_w|=q_w^{-1}$. At each such split place, a Hecke polynomial $P_w$ of $f$ gives a Hecke polynomial $Q_w$ of $F$ satisfying
$$
\operatorname{scaleRoots}_{\nu(w)}Q_w
=P_w\prod_{0\le l<s}(X-\theta_l(w)),
$$
where
$$
\chi_{k,j}(x)=b(x/\bar x)\upsilon(x)^{-k}|x|^{j-k/2},
\qquad \nu=\chi_{s,s},\quad\theta_l=\chi_{n+s,s-l}.
$$
This is `Lib/GaloisRep/Main/ThetaLift.lean:430`. Besides sharp-data injectivity, it imports the joint-harmonic edge for the displayed weights, scalar/algebraic comparison, finite equivariance, and the unramified Hecke-transfer formula, including its root-scaling normalization.

Finally fix a prime $\ell$, the source’s identification $\iota_\ell:\mathbb C\simeq\overline{\mathbb Q}_\ell$, an embedding of $E$ in the fixed algebraic closure $\Omega$ of $\mathbb Q$, and $n\ge1$. Let $f$ be an algebraic form on the standard definite space of rank $n$, and let $P=(P_w)_w$ be a system of complex polynomials. Assume that $f\ne0$ and that, outside a finite set of places, whenever $q_w$ is prime, the place $w$ is split and $f$ is spherical with Hecke polynomial $P_w$. This is the eigenform hypothesis used here. Take $s=n+1$, so the auxiliary rank is $2n+1$. Apply the construction with the two characters chosen in `AllRanks.lean:489`, whose added strings have disjoint values at every split finite place. The independent odd-rank theorem `Lib/GaloisRep/Main/OddRank.lean:556` attaches a representation to each auxiliary lift. Twisting by the avatar of $\nu$ produces representations attached to
$$
P_wR_{i,w},\qquad R_{i,w}=\prod_{l<s}(X-\theta_{i,l}(w)),\quad i=0,1.
$$
Avatar Frobenius identities and the separate cancellation theorem remove the two disjoint character strings, yielding a rank-$n$ representation attached to $P$.

Here attachment has the source’s precise meaning. The representation is continuous and has nondegenerate trace form. A Frobenius datum is a triple $(w,A,s)$, where $w$ has prime absolute norm, $A$ is a place of $\Omega$ over $w$, and $s$ is a geometric Frobenius at $A$. For every $\varepsilon>0$, all coefficients of $\det(X-\rho(s))-\iota_\ell(P_w)$ have $\ell$-adic norm at most $\varepsilon$ for most such data. “Most” means that every nonempty open subset of $\operatorname{Gal}(\Omega/E)$ contains a nonempty open subset $O$ for which the assertion holds for every such datum with $s\in O$ outside a finite set of places $w$. See `Lib/GaloisRep/Main/AttachedRepresentations.lean:77`.

The spherical local conclusions also import avatar compatibility and theorems passing local conditions through twists and subtraction of character traces. For every place $w$ where $f$ is spherical, every representation attached to $P$ is unramified at $w\nmid\ell$ and crystalline at $w\mid\ell$. Its Hodge–Tate jumps, with multiplicity, at the corresponding complex embedding $\sigma$ are
$$
\{j-1-\lambda_{\tau,j}:1\le j\le n\}\quad(\sigma\in\Phi),
\qquad
\{\lambda_{\tau,j}+n-j:1\le j\le n\}\quad(\sigma\notin\Phi),
$$
where $\tau$ is the infinite place underlying $\sigma$ and $\lambda_{\tau,j}$ are the highest-weight entries of the source form. If, additionally, $w$ is split and $f$ has an actual local Hecke polynomial $Q_w$, then $\iota_\ell(Q_w)$ annihilates geometric Frobenius in the associated local Weil representation. Away from $\ell$, this means $\iota_\ell(Q_w)(\rho(s))=0$; above $\ell$, it is the corresponding condition on the crystalline Weil action. The two auxiliary annihilators are $Q_wR_{0,w}$ and $Q_wR_{1,w}$; coprimality of the added factors reduces them to $Q_w$. These conclusions hold at every place of $\Omega$ above $w$. They are the additional inputs in `AllRanks.lean:481`, with cancellation at line 513 and the local deduction at line 532.

## References

[1] `leanprover-community/riemann-hypothesis`, commit 954001d31e20790f66c7d185d23330d15613c1a6.
[2] `lsernau/grh-lean`, commit 72fead102f663d5c7a407964a13dc0cf9d977207.
[3] J.-S. Li, Non-vanishing theorems for the cohomology of certain arithmetic quotients, *J. reine angew. Math.* 428 (1992), 177–217.
[4] B. Liu, On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-functions, arXiv:2611.38136v2, §§28.2, 34.2, 40.2.
[5] rStation, `riemann_hypothesis_289`.
[6] S. Rallis, Injectivity properties of liftings associated to Weil representations, *Compositio Math.* 52 (1984), 139–169.
[7] S. Rallis, On the Howe duality conjecture, *Compositio Math.* 51 (1984), 333–399.
