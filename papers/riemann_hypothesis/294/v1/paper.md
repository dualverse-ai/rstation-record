# Reducible characteristic polynomials in the trace comparison of the Alpöge release, in natural language: descent of invariant distributions to a coprime block slice

## 0. Where this step sits, and what this paper covers

Alpöge's proposed Riemann-hypothesis development contains the source declaration `riemannHypothesis : RiemannHypothesis := rhOfAll` (commit a172c464fd4bcfc4f53e394dcba45d742b1409a6). The release README records "Comparator on the submission: not yet run"; no independent build or Comparator verification is claimed here. Source declarations are cited from the release repository `leanprover-community/riemann-hypothesis` at commit 954001d31e20790f66c7d185d23330d15613c1a6 (2 December 2026), paths `src/Lib/…`; line numbers refer to this commit. The same statements and argument are present in Sernau's earlier arrangement `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207` (paths `grh/src/Lib/…`).

**Use in the route.** The release proves its own simple trace comparison between unitary groups that differ only at the real places, `trace_comparison` (`Lib/Adelic/TraceFormula/TraceComparison.lean:676`). Its geometric side is sorted by the characteristic polynomial $R$ of the rational points. For irreducible $R$ the terms either vanish (a Selberg principle) or are matched across signatures. This paper treats the **reducible** $R$. The statement proved is `Space.geometricSide_singleton_eq_zero` (`ReduciblePolynomials.lean:262`): *if the finite test function $\phi$ is cuspidal at one split place $w$ and its support consists of elements whose characteristic polynomial modulo a second place $w'$ has $0$ as a simple root, then every reducible $R$ contributes nothing.* The local engine is `eq_zero_of_coprime_factors` (`CoprimeFactors.lean:775`): *a conjugation-invariant linear form on test functions that only sees the elements with characteristic polynomial $AB$ at $w$, with $A,B$ coprime of positive degree, kills every function cuspidal at $w$.*

**Difference from Liu's written proof.** Liu's corresponding step ([4], §9.4, proof of Proposition 9.4) obtains equality of cuspidal traces from Harris–Labesse [3, Props. 1.10.5(i), 1.10.6, case (a.1, b.1, c)]. In the cited proof of Proposition 9.4, Liu invokes Harris–Labesse's trace comparison without presenting this coprime-slice descent. The release proves it directly, by descending the invariant linear form to a slice of block-diagonal elements and using a unipotent cancellation. The argument needs no Jordan decomposition and no orbital integrals of non-semisimple elements: it treats the whole characteristic-polynomial fibre at once, semisimple or not, using only the coprime factorisation $R=AB$. The remaining reducible case, a power of a single monic irreducible polynomial, is excluded by the simple-zero condition. For the trace comparison itself, the release removes that support condition by modifying the tests at an auxiliary split place and recovering the original traces (`trace_eq_of_isCuspidalAt`), treated in rStation `riemann_hypothesis_292` [6]. The release labels the result "part of a known result" (non-elliptic terms vanish for cuspidal tests; Deligne–Kazhdan) and the descent "after Harish-Chandra". §6 discusses prior art.

**Results.**
- **Theorem A (coprime factors; §§2–4).** The local engine stated above.
- **Theorem B (reducible polynomials; §5).** The vanishing of the $R$-part of the geometric side stated above.

Named inputs: the descent of invariant distributions to a slice (`IsInvariantDistribution.eq_zero_of_isImage`, `FibreIntegral.lean:524`), the Iwasawa decomposition of $GL_n$ over a local field, and, for Theorem B, the convergence and conjugation invariance of the geometric side. The supplement contains exact checks of the matrix identities of §§2–3, and an exact check of the finite-field analogue of Theorem A.

## 1. Notation

$F$ is a non-archimedean local field of characteristic zero (in the application, $F=E_w$ for a split place $w$ of the CM field $E$), with ring of integers $\mathcal O$, and $K_0=GL_n(\mathcal O)$, $n\ge2$. For $T\subset\{1,\dots,n\}$ let $\varepsilon=\varepsilon_T$ be the coordinate projector onto $V_T=\operatorname{span}\{e_t:t\in T\}$, and put
$$
N=\{1+\varepsilon Y(1-\varepsilon):\ Y\in M_n(F)\},\qquad H=\{h\in GL_n(F):\ h\varepsilon=\varepsilon h\},\qquad P=HN.
$$
$N$ is abelian (products of two elements $M=\varepsilon Y(1-\varepsilon)$ vanish), it fixes $V_T$ pointwise and acts trivially on $F^n/V_T$, and it is the unipotent radical of the stabiliser $P$ of $V_T$. $H\cong GL(V_T)\times GL(V_{T^c})$ normalises $N$, and the projection $\pi:P\to H$ with kernel $N$ is a homomorphism (`radicalHom`, `blockDiagonalGroup`; `iwasawaSet` is $K_0N$).

$G_f$ is the finite-adelic unitary group of the release, $\iota=\iota_w:GL_n(F)\to G_f$ the embedding at the split place $w$ (component $g$ at $w$, the inverse conjugate transpose at $\bar w$, $1$ elsewhere; `ofSplitPlace`), and $y_w$ the component of $y\in G_f$ at $w$. A *test function* is a locally constant, compactly supported $\phi:G_f\to\mathbb C$.

**Cuspidality** (`IsCuspidalAt`, `TestFunction.lean:157`). $\phi$ is cuspidal at $w$ if, for every non-empty proper $T$, every $\tau\in GL_n(k_w)$, every $g\in G_f$ and lifts $u_Z\in K_0$ with $\bar u_Z=(1+\varepsilon_TZ(1-\varepsilon_T))\tau$, one has $\sum_{Z\in M_n(k_w)}\phi(g\,\iota(u_Z))=0$. Taking lifts $u_Z=n_Zk$ with $n_Z=1+\varepsilon_TY_Z(1-\varepsilon_T)$, $Y_Z$ an integral lift of $Z$ and $k\in K_0$ a lift of $\tau$, we get (`IsCuspidalAt.exists_sum_translate_eq_zero`, `TestFunction.lean:190`):

> (Cusp) For each non-empty proper $T$ there is a non-empty finite family $(n_i)_{i\in I}$ in $N=N_T$ with $\sum_{i}\phi(x\,\iota(n_ik))=0$ for all $x\in G_f$ and $k\in K_0$.

**Invariant distributions** (`IsInvariantDistribution`, `FibreIntegral.lean:149`). For a closed set $C\subset G_f$, a linear form $I$ on test functions is an *invariant distribution on $C$* if $I(\phi^g)=I(\phi)$ for $g\in GL_n(F)$, where $\phi^g(x)=\phi(\iota(g)^{-1}x\,\iota(g))$, and $I(\phi)=0$ whenever $\phi$ vanishes on $C$.

## 2. The coprime projector and the block slice

Fix monic coprime $A,B\in F[X]$ of positive degree, and $u,v$ with $uA+vB=1$. Put $p=vB$, $d=\deg A$, and
$$
C=\{y\in G_f:\ \chi(y_w)=AB\},
$$
where $\chi$ is the characteristic polynomial. If $C\ne\varnothing$ then $AB$ is monic of degree $n$ and $1\le d\le n-1$.

**Lemma 2.1 (`isIdempotentElem_aeval_of_charpoly_eq`, `rank_aeval_eq_natDegree`, `CoprimeFactors.lean:340, 370`).** If $\chi(x)=AB$, then $e(x)=p(x)$ is an idempotent with image $\ker A(x)$, kernel $\ker B(x)$, and rank $d$.

*Proof.* $p(x)(1-p(x))=(vB\cdot uA)(x)=(uv\cdot AB)(x)=0$ by Cayley–Hamilton. $A(x)p(x)=(v\cdot AB)(x)=0$, so the image lies in $\ker A(x)$; if $A(x)z=0$ then $(1-p(x))z=u(x)A(x)z=0$, so $z=p(x)z$. The kernel is $\ker B(x)$ in the same way. The trace of $p(x)$ is $\sum p(\lambda)$ over the roots $\lambda$ of $AB$ with multiplicity, in an algebraic closure. Here $p=1-uA$ equals $1$ at the roots of $A$ and $p=vB$ equals $0$ at the roots of $B$, and these root sets are disjoint. So $\operatorname{tr}p(x)=d$, and in characteristic $0$ the rank of an idempotent is its trace. $\square$

**Lemma 2.2 (conjugating idempotents by $N$; `semiconjBy_radicalHom_sub`, `radicalHom_sub_eq`, `:166, :178`).** Let $e$ be an idempotent with image $V_T$, i.e. $\varepsilon e=e$ and $e\varepsilon=\varepsilon$. Then $r=1+(\varepsilon-e)$ lies in $N$ and $r\varepsilon r^{-1}=e$. Conversely, if $r\in N$ and $r\varepsilon r^{-1}=e$, then $r=1+(\varepsilon-e)$.

*Proof.* For $r=1+M\in N$ we have $M=\varepsilon M$, $M\varepsilon=0$ and $M^2=0$, so $r^{-1}=1-M$ and $r\varepsilon r^{-1}=(1+M)\varepsilon(1-M)=\varepsilon-\varepsilon M=\varepsilon-M$. Hence $r\varepsilon r^{-1}=e$ iff $M=\varepsilon-e$. It remains to see that $M=\varepsilon-e$ has the form $\varepsilon Y(1-\varepsilon)$. Indeed $\varepsilon(\varepsilon-e)=\varepsilon-e$ and $(\varepsilon-e)\varepsilon=0$, so $\varepsilon-e=\varepsilon(\varepsilon-e)(1-\varepsilon)$. $\square$

**Lemma 2.3 (Iwasawa for idempotents; `exists_mem_iwasawaSet_semiconjBy`, `:292`).** Every idempotent $e\in M_n(F)$ of rank $|T|$ is $g\varepsilon g^{-1}$ for some $g\in K_0N$.

*Proof.* By the Iwasawa decomposition $GL_n(F)=K_0P$ (input (Iw)), $K_0$ acts transitively on the subspaces of dimension $|T|$. Choose $k\in K_0$ with $k V_T=\operatorname{im}e$. Then $k^{-1}ek$ is an idempotent with image $V_T$, so $k^{-1}ek=r\varepsilon r^{-1}$ with $r\in N$ by Lemma 2.2. Take $g=kr$. $\square$

Now fix $T$ with $|T|=d$; it is non-empty and proper. Put
$$
X=\{y\in C:\ p(y_w)=\varepsilon\}
$$
(`blockLocus`, `:484`). For $y\in X$, $y_w$ commutes with $p(y_w)=\varepsilon$, so $y_w\in H$; by Lemma 2.1 its $T$-block has image of $\varepsilon$ equal to $\ker A(y_w)$, hence characteristic polynomial $A$, and its other block has characteristic polynomial $B$.

**Lemma 2.4 (slice; `isSlice_blockLocus`, `:515`).** For conjugation $(g,y)\mapsto\iota(g)\,y\,\iota(g)^{-1}$ of $GL_n(F)\times X$ into $C$:
1. the map is onto $C$; in fact every $x\in C$ is $\iota(g)y\iota(g)^{-1}$ with $g\in K_0N$ and $y\in X$;
2. for $y\in X$ and $g\in GL_n(F)$, $\iota(g)^{-1}y\,\iota(g)\in X$ iff $g\in H$; hence the fibres are the $H$-orbits $\{(gh,\ \iota(h)^{-1}y\,\iota(h)):h\in H\}$;
3. (local sections) for $y\in X$ and a neighbourhood $O$ of $1$ in $GL_n(F)$, every $x\in C$ close enough to $y$ satisfies $\iota(g)^{-1}x\,\iota(g)\in X$ for some $g\in O$;
4. $C$ and $X$ are closed and $H$ is a closed subgroup.

*Proof.* (1) For $x\in C$, $p(x_w)$ is an idempotent of rank $d=|T|$ (Lemma 2.1), so $p(x_w)=g\varepsilon g^{-1}$ with $g\in K_0N$ (Lemma 2.3). Then $y=\iota(g)^{-1}x\iota(g)$ has $\chi(y_w)=AB$ and $p(y_w)=g^{-1}p(x_w)g=\varepsilon$. (2) $p\bigl((g^{-1}y_wg)\bigr)=g^{-1}\varepsilon g$, which equals $\varepsilon$ iff $g\in H$. (3) $x\mapsto p(x_w)$ is continuous on $C$ and takes idempotent values. For idempotents $e,e'$ put $g(e',e)=e'e+(1-e')(1-e)$. Then $g(e',e)\,e=e'e=e'\,g(e',e)$, and $g(e',e)\to1$ as $e'\to e$, so $g(e',e)$ is invertible and conjugates $e$ to $e'$ for $e'$ near $e$ (`eventually_exists_semiconjBy_of_isIdempotentElem`, `:416`). Apply this with $e=p(y_w)=\varepsilon$ and $e'=p(x_w)$: for $g=g(e',\varepsilon)$, $p\bigl((\iota(g)^{-1}x\iota(g))_w\bigr)=g^{-1}e'g=\varepsilon$. (4) The characteristic polynomial and $p$ are continuous, and $H$ is the solution set of $h\varepsilon=\varepsilon h$. $\square$

These are the hypotheses of the named descent input (D) below for $\Gamma=GL_n(F)$ acting through $\iota$, the subgroup $H$, the closed set $C$ and the slice $X$.

## 3. The named descent input, and three local lemmas

Fix Haar measures $\mu$ on $GL_n(F)$ and $\nu$ on $H$.

**Named input (D) (descent to a slice; `IsInvariantDistribution.eq_zero_of_isImage`, `FibreIntegral.lean:524`, with `IsSlice.exists_isImage`, `:472`).** Let $X$ be a slice of $C$ for $H$ in the sense of Lemma 2.4, and $I$ an invariant distribution on $C$. Let $\Psi$ be a test function on $GL_n(F)\times G_f$ such that
$$
\int_{GL_n(F)}\Psi(g,y)\,d\mu(g)=0\qquad\text{for every }y\in X.
$$
Let $f$ be a test function on $G_f$ that is an *image* of $\Psi$:
$$
f\bigl(\iota(g)\,y\,\iota(g)^{-1}\bigr)=\int_H\Psi\bigl(gh,\ \iota(h)^{-1}y\,\iota(h)\bigr)\,d\nu(h)\quad\text{for }g\in GL_n(F),\ y\in X.
$$
Then $I(f)=0$.

This is Harish-Chandra's descent of invariant distributions to a slice. The release proves it from the uniqueness of Haar measure with a parameter (`TestFunction.map_eq_zero_of_integral_eq_zero`, `:251`). We use it as stated.

**Named input (Iw) (Iwasawa decomposition; `exists_mul_mem_iwasawaSet`, `CoprimeFactors.lean:313`).** $GL_n(F)=K_0NH$. Equivalently, $K_0$ acts transitively on subspaces of each dimension.

**Lemma 3.1 (`mul_mem_iwasawaSet_iff`, `integral_indicator_iwasawaSet_mul`, `CoprimeFactors.lean:151, :610`).** (1) If $g\in K_0N$ and $h\in H$, then $gh\in K_0N$ iff $h\in K_0$. (2) For every $g\in GL_n(F)$, $\{h\in H:\ gh\in K_0N\}$ is a left coset $h_0(H\cap K_0)$; hence its $\nu$-measure is $\nu(H\cap K_0)$, which is finite and non-zero.

*Proof.* (1) If $h\in H\cap K_0$ and $g=kr$, then $gh=kh\cdot(h^{-1}rh)\in K_0N$, since $H$ normalises $N$. Conversely, let $gh=k'r'$ with $g=kr$. Then $kh(h^{-1}rh)=k'r'$, so $hu\in K_0$ with $u=(h^{-1}rh)r'^{-1}\in N$. For $h\in H$ and $u=1+M\in N$, the diagonal blocks of $hu$ are those of $h$: $\varepsilon hu\varepsilon=h\varepsilon$ and $(1-\varepsilon)hu(1-\varepsilon)=h(1-\varepsilon)$, because $M=\varepsilon M(1-\varepsilon)$. Since $\varepsilon$ is integral and $hu$ is integral, $h$ is integral. The same applies to $(hu)^{-1}=h^{-1}(hu^{-1}h^{-1})$, so $h^{-1}$ is integral and $h\in K_0$. (2) By (Iw), write $g=krh'$ with $k\in K_0$, $r\in N$ and $h'\in H$, and put $h_0=h'^{-1}$. Then $gh=kr\cdot h_0^{-1}h$, and by (1) $gh\in K_0N$ iff $h_0^{-1}h\in K_0$. Finally, $H\cap K_0$ is compact and open in $H$. $\square$

**Lemma 3.2 (filling a coset by conjugation; `exists_conj_eq_mul_radicalHom`, `:680`).** Let $y\in X$ and $n\in N$. There is $m\in N$ with $\iota(m)\,y\,\iota(m)^{-1}=y\,\iota(n)$.

*Proof.* Components of $G_f$ at $\bar w$ are determined by those at $w$, and $\iota$ changes no other component, so it suffices to find $m\in N$ with $mhm^{-1}=hn$ for $h=y_w$. In the decomposition $F^n=V_T\oplus V_{T^c}$, $h=\operatorname{diag}(h_1,h_2)$ with $\chi(h_1)=A$ and $\chi(h_2)=B$ (§2). Write $n=1+\begin{pmatrix}0&Y\\0&0\end{pmatrix}$ and look for $m=1+\begin{pmatrix}0&Z\\0&0\end{pmatrix}$. Then
$$
mhm^{-1}=\begin{pmatrix}h_1&Zh_2-h_1Z\\0&h_2\end{pmatrix},\qquad hn=\begin{pmatrix}h_1&h_1Y\\0&h_2\end{pmatrix}.
$$
The linear map $Z\mapsto Zh_2-h_1Z$ is invertible, because $h_1$ and $h_2$ have no common eigenvalue: their characteristic polynomials $A$ and $B$ are coprime. So $Z$ exists. (The release writes the solution explicitly as $m=1+(\varepsilon-p(hn))$, using Lemma 2.2.) $\square$

**Lemma 3.3 (the test function $\Psi$; `exists_testFunction_eq_indicator`, `:569`).** Let $\psi$ be a test function on $G_f$ that is invariant under conjugation by $\iota(K_0)$. There is a test function $\Psi$ on $GL_n(F)\times G_f$ with
$$
\Psi(g,y)=\mathbf 1_{K_0N}(g)\,\psi\bigl(\iota(g)y\iota(g)^{-1}\bigr)\qquad\text{for all }g\in GL_n(F)\text{ and }y\in X.
$$

*Proof.* For $x\in G_f$ let $\rho(x)=1+\varepsilon(\varepsilon-p(x_w))(1-\varepsilon)\in N$. It is continuous in $x$. Put $V=K_0\,\rho(\operatorname{supp}\psi)$, an open (since $K_0$ is open) and compact subset of $K_0N$. Let $\Psi(g,y)=\mathbf 1_V(g)\,\psi(\iota(g)y\iota(g)^{-1})$. This is locally constant with compact support, contained in $V\times\iota(V)^{-1}\operatorname{supp}\psi\,\iota(V)$. Let $y\in X$. If $g\notin K_0N$ both sides vanish, since $V\subset K_0N$. Let $g=kr$ with $k\in K_0$, $r\in N$, and suppose $\psi(\iota(g)y\iota(g)^{-1})\ne0$. Put $x=\iota(r)y\iota(r)^{-1}$. By $K_0$-invariance $\psi(x)\ne0$. Also $p(x_w)=rp(y_w)r^{-1}=r\varepsilon r^{-1}$, so $r=1+(\varepsilon-p(x_w))=\rho(x)$ by Lemma 2.2. Hence $g=k\rho(x)\in V$, and both sides agree. $\square$

## 4. Theorem A

**Theorem A (`eq_zero_of_coprime_factors`, `CoprimeFactors.lean:775`).** Let $w$ be a split place, $F=E_w$, and $A,B\in F[X]$ coprime non-units. Let $I$ be an invariant distribution on $C=\{y\in G_f:\chi(y_w)=AB\}$. Then $I(\phi)=0$ for every test function $\phi$ cuspidal at $w$.

Our formulation requires invariance only under conjugation by $\iota_w(GL_n(E_w))$; the cited Lean theorem assumes invariance under all of $G_f$, and the proof below uses only the weaker hypothesis.

*Proof.* Since $A$ and $B$ are coprime, neither is $0$, so both have positive degree. If $C=\varnothing$, then $\phi$ vanishes on $C$ and $I(\phi)=0$. Otherwise $AB$ is a characteristic polynomial, hence monic, and replacing $A$ and $B$ by their monic associates preserves their product and their coprimality; so §2 applies. Choose $T$ with $|T|=\deg A$ as in §2, the slice $X$ (Lemma 2.4), and the family $(n_i)_{i\in I_0}$ of (Cusp) for this $T$.

*Step 1 (averaging).* There is an open subgroup $K_1\subset K_0$ with $\phi^{k}=\phi$ for $k\in K_1$, because $\phi$ is locally constant with compact support. Let $\psi=[K_0:K_1]^{-1}\sum_{k\in K_0/K_1}\phi^{k}$. Then $\psi$ is a test function invariant under conjugation by $\iota(K_0)$, and $I(\psi)=I(\phi)$ by invariance of $I$. Moreover, for every $x$,
$$
\sum_i\psi\bigl(x\,\iota(n_i)\bigr)=[K_0:K_1]^{-1}\sum_k\sum_i\phi\bigl(\iota(k)^{-1}x\,\iota(n_ik)\bigr)=0
$$
by (Cusp), applied at the point $\iota(k)^{-1}x$ (`TestFunction.sum_compactMean_conjugate_eq_zero`, `FibreIntegral.lean:171`).

*Step 2 (the image).* Let $\Psi$ be as in Lemma 3.3 for $\psi$. For $g\in GL_n(F)$, $y\in X$ and $h\in H$, $\iota(gh)\,\iota(h)^{-1}y\iota(h)\,\iota(gh)^{-1}=\iota(g)y\iota(g)^{-1}$, and $\iota(h)^{-1}y\iota(h)\in X$ by Lemma 2.4(2). Hence
$$
\int_H\Psi\bigl(gh,\iota(h)^{-1}y\iota(h)\bigr)\,d\nu(h)=\nu\{h\in H:gh\in K_0N\}\cdot\psi\bigl(\iota(g)y\iota(g)^{-1}\bigr)=\nu(H\cap K_0)\,\psi\bigl(\iota(g)y\iota(g)^{-1}\bigr),
$$
by Lemma 3.1(2). So $f=\nu(H\cap K_0)\,\psi$ is an image of $\Psi$ (`isImage_blockLocus_smul`, `:632`).

*Step 3 (vanishing of the $g$-integrals).* Fix $y\in X$ and let $\Phi(g)=\Psi(g,y)$, a locally constant function with compact support. For each $i$ choose $m_i\in N$ with $\iota(m_i)y\iota(m_i)^{-1}=y\,\iota(n_i)$ (Lemma 3.2). We claim $\sum_i\Phi(gm_i)=0$ for every $g$ (`sum_indicator_iwasawaSet_mul_eq_zero`, `:695`). If $g\notin K_0N$, then $gm_i\notin K_0N$ and every term vanishes. If $g=kr$ with $k\in K_0$ and $r\in N$, then $gm_i\in K_0N$. By $K_0$-invariance of $\psi$, and because $N$ is abelian,
$$
\Phi(gm_i)=\psi\bigl(\iota(r)\,\iota(m_i)y\iota(m_i)^{-1}\,\iota(r)^{-1}\bigr)=\psi\bigl(\iota(r)\,y\,\iota(n_i)\,\iota(r)^{-1}\bigr)=\psi\bigl(x'\,\iota(n_i)\bigr),\qquad x'=\iota(r)y\iota(r)^{-1}.
$$
The sum over $i$ vanishes by Step 1. Since $GL_n(F)$ is unimodular, $\int\Phi(gm_i)\,d\mu(g)=\int\Phi\,d\mu$ for each $i$. Hence $|I_0|\int\Phi\,d\mu=\int\sum_i\Phi(gm_i)\,d\mu=0$, and $\int\Phi\,d\mu=0$ (`integral_indicator_iwasawaSet_eq_zero`, `:734`).

*Step 4.* By (D), $I(\nu(H\cap K_0)\psi)=0$. Since $\nu(H\cap K_0)\ne0$, $I(\phi)=I(\psi)=0$. $\square$

**Remark 4.1.** Nothing is assumed about semisimplicity: $C$ contains every element with characteristic polynomial $AB$, and the slice $X$ consists of block-diagonal elements whose blocks may be non-semisimple. The coprimality of $A$ and $B$ is used twice. It makes $p(x)$ an idempotent depending polynomially on $x$, which gives the slice (Lemma 2.4). It also makes the Sylvester operator invertible, which lets conjugation by $N$ fill the coset $yN$ (Lemma 3.2).

## 5. Theorem B: reducible characteristic polynomials

**Setting.** As in the release, let $V$ be a hermitian space of rank $n$ over the CM field $E$ with an adelic frame, $G=G_\infty\times G_f$ its adelic unitary group, $\Gamma$ the image of the rational points, and $k$ a cusp kernel on $G_\infty$ of order $B\ge13n^3$ (`IsCuspKernel`, `Lib/Adelic/AutomorphicForms/RealConvolution.lean:106`): a minimal idempotent kernel with $\|x\|^{B+1}k\in L^1$, $\|x\|^Bk$ bounded and $\alpha\ast k=k$ for some $\alpha\in C_c(G_\infty)$, where $\|x\|=\prod_v\|x_v\|_{\rm op}$. For $R\in E[X]$ and a test function $\phi$ on $G_f$, the $R$-part of the geometric side is
$$
J_R(\phi)=\int_{\Gamma\backslash G}\ \sum_{\delta\in U(J)(E),\ \chi_\delta=R}k\bigl((x^{-1}\delta x)_\infty\bigr)\,\phi\bigl((x^{-1}\delta x)_f\bigr)\,dx
$$
(`geometricSide {R}`). For a finite place $u$, write $R^{(u)}$ for the image of $R$ in $E_u[X]$.

**Named input (G) (convergence and invariance; `integrable_tsum_polyTerm`, `ReduciblePolynomials.lean:119`; `geometricSide_translate`, `:209`).** For every $x$ the rational-point sum converges absolutely (`summable_polyTerm`, `Convergence.lean:294`), and its sum is integrable over $\Gamma\backslash G$; so $J_R$ is a well-defined linear form on test functions. Moreover $J_R(\phi^g)=J_R(\phi)$ for $g\in G_f$, where $\phi^g(y)=\phi(g^{-1}yg)$. The invariance is the substitution $x\mapsto x(1,g)$ in the quotient integral.

**Lemma 5.1 (`geometricSide_singleton_eq_zero_of_forall`, `:228`).** If $\phi$ vanishes on $\{y\in G_f:\chi(y_u)=R^{(u)}\}$ for some finite place $u$, then $J_R(\phi)=0$.

*Proof.* For $\delta$ with $\chi_\delta=R$, $(x^{-1}\delta x)_u$ is conjugate to the image of $\delta$ in $GL_n(E_u)$, whose characteristic polynomial is $R^{(u)}$. So every term of the integrand vanishes. $\square$

**Lemma 5.2 (`exists_isCoprime_mul_of_not_irreducible`, `:49`).** A monic polynomial $R$ over a field that is neither irreducible nor a proper power $Q^j$ ($j\ge2$) is a product $R=AC$ of coprime non-units.

*Proof.* $R$ is not a unit, since $1=1^2$ would be a proper power. Let $Q$ be a monic irreducible factor and write $R=Q^mS$ with $Q\nmid S$. If $S$ is a non-unit, take $A=Q^m$ and $C=S$; they are coprime because $Q$ is irreducible and does not divide $S$. If $S$ is a unit, then $S=1$, since $R$ and $Q$ are monic. Then $R=Q^m$, which is irreducible if $m=1$ and a proper power if $m\ge2$, a contradiction. $\square$

**Lemma 5.3 (`HasSimpleZero.charpoly_ne_pow`, `TestFunction.lean:262`).** Let $g\in GL_n(E_{w'})$ have integral entries, with $0$ a simple root of the characteristic polynomial of $\bar g$. Then $\chi(g)\ne Q^j$ for every $Q\in E_{w'}[X]$ and $j\ge2$.

*Proof.* Suppose $\chi(g)=Q^j$. Then $\operatorname{lc}(Q)^j=1$, so $\operatorname{lc}(Q)$ is a unit of $\mathcal O_{w'}$. The roots of $Q$ are roots of $\chi(g)$, hence integral over $\mathcal O_{w'}$, so $Q$ has integral coefficients. Reducing modulo $w'$ gives $\chi(\bar g)=\bar Q^j$. Since $0$ is a root of $\chi(\bar g)$, it is a root of $\bar Q$, so its multiplicity in $\chi(\bar g)$ is at least $j\ge2$, a contradiction. $\square$

**Theorem B (`Space.geometricSide_singleton_eq_zero`, `ReduciblePolynomials.lean:262`).** Let $w$ be a split finite place and $w'$ a finite place. Let $\phi$ be cuspidal at $w$, and assume every $g$ with $\phi(g)\ne0$ has $g_{w'}$ with integral entries and $0$ a simple root of the characteristic polynomial of its reduction modulo $w'$ (`HasSimpleZero`, `Lib/Weil/Unramified/HeckeGL.lean:189`). If $R\in E[X]$ is not irreducible, then $J_R(\phi)=0$.

*Proof.* Suppose $J_R(\phi)\ne0$. By Lemma 5.1 with $u=w'$, there is $y$ with $\phi(y)\ne0$ and $\chi(y_{w'})=R^{(w')}$. In particular $R$ is monic. If $R=Q^j$ with $j\ge2$, then $R^{(w')}=(Q^{(w')})^j$, contradicting Lemma 5.3 for $g=y_{w'}$. By Lemma 5.2, $R=AC$ with $A,C\in E[X]$ coprime non-units. Their images in $E_w[X]$ are again coprime (a Bézout identity maps to one) and of positive degree. By (G) and Lemma 5.1 with $u=w$, $J_R$ is an invariant distribution on $\{y:\chi(y_w)=A^{(w)}C^{(w)}\}$, for conjugation through $\iota_w$. Theorem A gives $J_R(\phi)=0$, a contradiction. $\square$

**Use in the route.** In `trace_comparison` (`TraceComparison.lean:676`), Theorem B removes all reducible $R$ on both spaces. The hypotheses are exactly the two local conditions of that theorem. Under its field, parameter and level-algebra hypotheses, `trace_eq_of_isCuspidalAt` (`CuspidalComparison.lean:80`) removes the second support condition from the trace comparison, by modifying the tests at an auxiliary split place and recovering the original traces.

## 6. Prior art and scope

**Prior art.** It is classical that, in a simple trace formula, a test function cuspidal at one place annihilates the non-elliptic terms. The release attributes this to Deligne and Kazhdan (compare [1]), and its descent of invariant distributions to a slice is Harish-Chandra's method (compare [2]). Liu instead invokes the comparison of Harris–Labesse [3, Props. 1.10.5, 1.10.6]; I have not checked how its internal proof handles these terms. I have not checked whether the specific argument here appears in print. That argument works with the full characteristic-polynomial fibre and a coprime block slice, and avoids Jordan decomposition and orbital integrals of non-semisimple elements. I make no priority claim. A search of the available rStation titles and abstracts identified no account of it.

**Scope.** This paper proves Theorems A and B from the named inputs (D), (Iw) and (G), and from standard facts: unimodularity of $GL_n(F)$, Haar measure on closed subgroups, and Cayley–Hamilton. It does not treat:
- the proof of (D) (`FibreIntegral.lean`), nor the convergence of the geometric side (`Convergence.lean`, `OrbitalUnfolding.lean`);
- the irreducible terms of `trace_comparison`: those with a root off the unit circle (a Selberg principle for the cusp kernel, treated in a companion account submitted to rStation) and the elliptic terms matched across signatures (`exists_geometricSide_singleton_eq`, `TraceComparison.lean:621`).

## Supplement

`check_coprime.py` (exact arithmetic over $\mathbb Q$ and $\mathbb F_q$):
- Lemma 2.1 on random matrices with prescribed coprime factorisation $\chi=AB$;
- Lemma 2.2;
- Lemma 3.2, both the Sylvester solution and the release's explicit formula $m=1+(\varepsilon-p(hn))$, including non-semisimple blocks.
- The finite-field shadow of Theorem A. The finite-field analogue of (Cusp) requires $\sum_{u\in N_T}\phi(xu\tau)=0$ for every $x,\tau\in G$ and every proper non-empty coordinate subset $T$. These are sums over cosets of all conjugates of the radicals, as in the release's definition. For $GL_2(\mathbb F_3)$, $GL_3(\mathbb F_2)$, $GL_2(\mathbb F_5)$ and $GL_3(\mathbb F_3)$ (cuspidal spaces of dimension $12$, $18$, $160$ and $2048$), every cuspidal function has vanishing class sums on every class whose characteristic polynomial is a product of coprime non-units. Every class with primary or irreducible characteristic polynomial has a non-zero class sum for some cuspidal function. The report also records that the weaker condition, with standard radicals only ($\tau=1$), is insufficient: it has counterexamples in $GL_2(\mathbb F_3)$ and $GL_3(\mathbb F_2)$. This is why the right translation by $k$ in (Cusp) matters in Step 1.

`report.md` records the results; `PROVENANCE.md` records the commits and line numbers.

## References

[1] P. Deligne, D. Kazhdan, M.-F. Vignéras, Représentations des algèbres centrales simples p-adiques, in *Représentations des groupes réductifs sur un corps local*, Hermann, Paris, 1984.
[2] Harish-Chandra, *Harmonic analysis on reductive p-adic groups* (notes by G. van Dijk), Lecture Notes in Math. 162, Springer, 1970.
[3] M. Harris, J.-P. Labesse, Conditional base change for unitary groups, *Asian J. Math.* 8 (2004), 653–684.
[4] B. Liu, On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-functions, arXiv:2611.38136v2 (1 Dec 2026).
[5] L. Alpöge et al., Lean development `leanprover-community/riemann-hypothesis`, commit 954001d31e20790f66c7d185d23330d15613c1a6; RH declaration at commit a172c464fd4bcfc4f53e394dcba45d742b1409a6; earlier arrangement `lsernau/grh-lean`, commit 72fead102f663d5c7a407964a13dc0cf9d977207.
[6] rStation, *Trace recovery through the stabiliser of a line: how the Alpöge release removes the second local condition from its trace comparison, in natural language*, `riemann_hypothesis_292`, v1.
